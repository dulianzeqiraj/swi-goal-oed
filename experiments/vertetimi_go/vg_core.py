"""VERTETIMI-GO core: the chloride source as an unknown nonnegative measure.

HIPOTEZA-GO (../hipoteza_go) takes the PLACES of the solute sources as known zones.  Here the source of every
category is a free nonnegative measure on its admissible support:
    AN  anthropogenic chloride   any cell of the top row     (flux through the top)
    RS  legacy salinity          any cell of the section     (release inside the aquifer)
    DB  deep saline water        any cell of the bottom row  (flux through the base)
For hydraulic parameters theta (one ensemble member) the transport operator A is fixed and the chloride of sample i is
    Cl_i = sum_w C_w W_w,i + sum_k sum_j g_i[j] s_k[j],      A^T g_i = o_i   (o_i: the average over the screen),
so the response of sample i to a unit mass rate in cell j is the ADJOINT field g_i evaluated at j (g_i >= 0 because A
is an M-matrix).  Twenty adjoint solves per member give the response to every possible source geometry.

Bromide: every point of a source carries its own Br/Cl ratio inside the interval of its category.  Writing the mass
rate of cell j as a + b with a, b >= 0 and its bromide as rho^- a + rho^+ b is exact (the two extreme ratios), so the
unknowns are nonnegative 'atoms' (cell, category, extreme ratio) and all data are linear in them.  The chloride of
the three waters is split in the same way.  Totals per category are capped (the library of HIPOTEZA-GO, with its zones
filled at the largest intensity, lies inside the caps), so the measure class CONTAINS the library class.

The module gives, for one member: the minimum tolerance inflation kappa (elastic linear programme), sharp bounds of
the chloride shares (Charnes-Cooper), the margin of a claim 'share >= tau' with its dual certificate, and the
worst-case width of a share after a set of new measurements (the modulus of the question).
Units: m, d, g/m3 (= mg/L); mass rates in g/(m d) per metre of width."""
import os
import sys

import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spla
from scipy.optimize import linprog

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'hipoteza_go'))
import hip_core as H          # noqa: E402
import hip_infer as I         # noqa: E402

NS = I.NS
CAT = ['AN', 'RS', 'DB']                    # solute categories; index in the six sources: 3, 4, 5
TRACERS = ['Cl', 'Br', 'd18O', 'H3']


def zone_cells(s, kind, spec):
    """Cells of a zone.  kind 'AN'/'DB': spec = (x0, x1) on the top / bottom row; 'RS': spec = (x0, x1, z0, z1)."""
    xm = (s.xc >= spec[0]) & (s.xc <= spec[1])
    if kind == 'AN':
        return s.idx[0, xm]
    if kind == 'DB':
        return s.idx[-1, xm]
    zm = (s.zc >= spec[2]) & (s.zc <= spec[3])
    return s.idx[np.ix_(zm, xm)].ravel()


# total-mass caps per category [g/(m d)]: the zones of the library filled at the largest intensity of hip_infer.S_INT
def caps():
    dx, vol = H.L / H.NX, (H.L / H.NX) * (H.B / H.NZ)
    z = H.ZONES
    n_an = round((z['an'][1] - z['an'][0]) / dx); n_db = round((z['db'][1] - z['db'][0]) / dx) + 1
    n_rs = round((z['rs'][1] - z['rs'][0]) / dx) * round((z['rs'][3] - z['rs'][2]) / (H.B / H.NZ))
    return np.array([I.S_INT[3, 1] * dx * (n_an + 1), I.S_INT[4, 1] * vol * (n_rs + 12), I.S_INT[5, 1] * dx * n_db])


CAPS = caps()


def member_adjoint(th, Kfield=None, keep_section=False):
    """One member: coupled steady state, the responses of the library (as hip_core.member) and the adjoint fields
    g_i (NS x N, float32) of every sample.  Also the largest error of the adjoint identity <g_i, b> = (A^-1 b)_i."""
    s = H.section_of(th, Kfield)
    for (m, beta, maxit) in ((8, 0.5, 250), (20, 0.2, 300)):
        s.solve_steady(m=m, beta=beta, maxit=maxit)
        if s.dc < 1e-6:
            break
    tg = s.tagged()
    cells = s.screens()
    R = {k: s.at(tg[k], cells) for k in H.RESP_KEYS}
    R['head'] = s.at(s.h, cells)[0::2]
    R['toe02'] = s.toe(0.02); R['ok'] = bool(s.dc < 1e-6); R['sal'] = s.at(s.c, cells)
    A, rs, rl, re = s.tmatrix(s.qx, s.qz, s.qsea)
    lut = spla.splu(sp.csc_matrix(A.T))
    O = np.zeros((s.N, len(cells)))
    for i, c in enumerate(cells):
        O[c, i] = 1.0 / len(c)
    g = lut.solve(O).T                                           # NS x N
    # adjoint identity for the three waters and the three library sources
    b_an = np.zeros(s.N); b_an[s.an_cells] = s.dx
    b_rs = np.zeros(s.N); b_rs[s.rs_cells] = s.vol
    b_db = np.zeros(s.N); b_db[s.db_cells] = s.dx
    err = max(np.max(np.abs(g @ rs - R['W_MS'])), np.max(np.abs(g @ rl - R['W_LG'])),
              np.max(np.abs(g @ b_an - R['G_AN']) / (np.abs(R['G_AN']) + 1e-9)),
              np.max(np.abs(g @ b_rs - R['G_RS']) / (np.abs(R['G_RS']) + 1e-9)),
              np.max(np.abs(g @ b_db - R['G_DB']) / (np.abs(R['G_DB']) + 1e-9)))
    R['adj_err'] = float(err); R['gmin'] = float(g.min())
    R['g'] = g.astype(np.float32)
    if keep_section:
        R['section'] = s
    return R


# ------------------------------------------------------------------------------------------------ the atoms
class Atoms:
    """Index sets of the measure class on the grid of the section."""

    def __init__(self, nx=H.NX, nz=H.NZ, coarse=1):
        idx = np.arange(nx * nz).reshape(nz, nx)
        self.cells = {'AN': idx[0], 'RS': idx.ravel(), 'DB': idx[-1]}
        self.n = {k: len(v) for k, v in self.cells.items()}
        # layout of the unknown vector x >= 0:
        #   water atoms (3 x 2: low and high Br/Cl), source atoms (category, cell, low/high), d (3), t (3)
        self.off = {}
        p = 6
        for k in CAT:
            self.off[k] = p; p += 2 * self.n[k]
        self.i_d = p; self.i_t = p + 3
        self.nx = p + 6

    def sl(self, k, part):
        """Slice of the atoms of category k with the low (0) or the high (1) ratio."""
        a = self.off[k] + part * self.n[k]
        return slice(a, a + self.n[k])


def design_rows(at, R, sc_keys, drop=None):
    """Data rows of one member in the measure class: matrix (m x nx) for the keys (tracer, sample).
    R: dict of the member (W_*, T_*, g).  drop: categories excluded (their atoms get zero columns)."""
    g = R['g']
    W = np.array([R[k] for k in I.WAT]).T; Wt = np.array([R[k] for k in I.TRI]).T
    W = np.where(np.abs(W) < I.TINY, 0.0, W); Wt = np.where(np.abs(Wt) < I.TINY, 0.0, Wt)
    A = np.zeros((len(sc_keys), at.nx))
    for r, (t, i) in enumerate(sc_keys):
        if t in ('Cl', 'Br'):
            for w in range(3):
                lo, hi = (1.0, 1.0) if t == 'Cl' else (I.BR[w, 0], I.BR[w, 1])
                A[r, 2 * w] = W[i, w] * lo; A[r, 2 * w + 1] = W[i, w] * hi
            for kk, k in enumerate(CAT):
                if drop and k in drop:
                    continue
                gi = g[i, at.cells[k]]
                lo, hi = (1.0, 1.0) if t == 'Cl' else (I.BR[3 + kk, 0], I.BR[3 + kk, 1])
                A[r, at.sl(k, 0)] = gi * lo; A[r, at.sl(k, 1)] = gi * hi
        elif t == 'd18O':
            A[r, at.i_d:at.i_d + 3] = W[i]
        else:
            A[r, at.i_t:at.i_t + 3] = Wt[i]
    return A


def struct_rows(at, iv=None, drop=None):
    """Structural rows lo <= E x <= hi: chloride of the three waters (sum of the two atoms) and the total caps."""
    S, Rb, D, T = iv if iv is not None else (I.S_INT, I.BR, I.D18, I.H3)
    E = np.zeros((6, at.nx)); lo = np.zeros(6); hi = np.zeros(6)
    for w in range(3):
        E[w, 2 * w] = E[w, 2 * w + 1] = 1.0; lo[w], hi[w] = S[w]
    for kk, k in enumerate(CAT):
        E[3 + kk, at.sl(k, 0)] = 1.0; E[3 + kk, at.sl(k, 1)] = 1.0
        hi[3 + kk] = 0.0 if (drop and k in drop) else CAPS[kk]
    xlo = np.zeros(at.nx); xhi = np.full(at.nx, np.inf)
    xlo[at.i_d:at.i_d + 3], xhi[at.i_d:at.i_d + 3] = D[:, 0], D[:, 1]
    xlo[at.i_t:at.i_t + 3], xhi[at.i_t:at.i_t + 3] = T[:, 0], T[:, 1]
    return E, lo, hi, xlo, xhi


def share_vectors(at, R, i, src):
    """Numerator (chloride of source `src` in sample i; src in 0..5) and denominator (all chloride) as vectors."""
    den = design_rows(at, R, [('Cl', i)])[0]
    num = np.zeros(at.nx)
    if src < 3:
        num[2 * src:2 * src + 2] = den[2 * src:2 * src + 2]
    else:
        k = CAT[src - 3]
        num[at.sl(k, 0)] = den[at.sl(k, 0)]; num[at.sl(k, 1)] = den[at.sl(k, 1)]
    return num, den


def keys_of(sc):
    keys = [('Cl', int(i)) for i in sc['cl']]
    for t in sc['tr']:
        keys += [(t, i) for i in range(NS)]
    return keys


def data_vec(truth, keys):
    y = np.array([truth['obs'][t][i] for (t, i) in keys])
    e = np.array([I.K_EPS * I.sd_of(t, truth['obs'][t][i]) for (t, i) in keys])
    return y, e


# ------------------------------------------------------------------------------------------------ programmes
XS = 1.0e3      # internal unit of the source atoms: kg/(m d), so that totals are O(1-10) (pricing tolerance)
OPT = {'primal_feasibility_tolerance': 1e-9, 'dual_feasibility_tolerance': 1e-9}
PRICE_TOL = 1e-8


def _solve(c, Aub, bub, Aeq, beq, bounds):
    """One linear programme with HiGHS: dual simplex first; on a status other than optimal or infeasible, the
    interior-point and the automatic choice are tried."""
    r = None
    for method in ('highs-ds', 'highs-ipm', 'highs'):
        r = linprog(c, A_ub=Aub, b_ub=bub, A_eq=Aeq, b_eq=beq, bounds=bounds, method=method, options=OPT)
        if r.status in (0, 2):
            break
    return r


def lp_cg(c, Aub, bub, Aeq, beq, lb, ub, inJ, add=120, max_rounds=60, stats=None):
    """min c.x  s.t.  Aub x <= bub, Aeq x = beq, lb <= x <= ub  by COLUMN GENERATION (exchange algorithm):
    solve on the columns inJ, price every other column with the multipliers (the reduced cost of an atom is the
    certificate field at its cell), add the columns with a negative reduced cost, repeat.  On return every column
    has a nonnegative reduced cost, so the value is that of the full programme and the multipliers are a dual
    solution of the full programme.  Columns outside inJ must have lb = 0 (they sit at zero).
    NOTE: a restricted programme can be infeasible while the full one is feasible; the callers make sure that the
    columns of a feasible point are in inJ (MemberLP.kappa is always feasible and is solved first).
    Returns status, value, x (full length), result of the last restricted programme.  inJ is updated in place."""
    n = len(c)
    r = None; done = False
    for it in range(max_rounds + 1):
        if it == max_rounds:
            inJ[:] = True                                       # not converged: the full programme
        J = np.flatnonzero(inJ)
        r = _solve(c[J], Aub[:, J], bub, None if Aeq is None else Aeq[:, J], beq, np.c_[lb[J], ub[J]])
        if r.status != 0:
            return r.status, np.inf, None, r
        red = c - Aub.T @ r.ineqlin.marginals
        if Aeq is not None:
            red = red - Aeq.T @ r.eqlin.marginals
        red[inJ] = 0.0
        bad = np.flatnonzero(red < -PRICE_TOL)
        if len(bad) == 0:
            done = True
            break
        inJ[bad[np.argsort(red[bad])[:add]]] = True
    x = np.zeros(n); x[J] = r.x
    if stats is not None:
        stats.append((it + 1, len(J)))
    return 0, float(r.fun), x, r


class MemberLP:
    """The linear programmes of one member in the measure class, for data on chloride and bromide.
    (d18O and tritium involve only the waters: they constrain the member, see kappa_iso, and not the split.)"""

    def __init__(self, at, R, keys, y, eps, iv=None, drop=None, lattice=(6, 4)):
        self.at, self.R = at, R
        n = at.i_d
        self.n = n
        self.keys = list(keys)
        A = design_rows(at, R, keys, drop)[:, :n]
        self.cs = np.ones(n); self.cs[6:] = XS                     # column scaling of the source atoms
        self.A = A * self.cs[None, :]
        E, lo, hi, _, _ = struct_rows(at, iv, drop)
        self.E = E[:, :n] * self.cs[None, :]; self.lo, self.hi = lo.copy(), hi.copy()
        self.As, self.ys = self.A / eps[:, None], y / eps
        self.y, self.eps = y, eps
        self.drop = drop
        # starting columns: the waters, a lattice of cells, and the cells with the largest response for every sample
        inJ = np.zeros(n, bool); inJ[:6] = True
        g = R['g']
        samples = sorted({i for (_, i) in keys})
        nz, nx = H.NZ, H.NX
        lat = np.zeros((nz, nx), bool); lat[lattice[1] // 2::lattice[1], lattice[0] // 2::lattice[0]] = True
        lat[0, ::4] = True; lat[-1, ::4] = True
        for k in CAT:
            if drop and k in drop:
                continue
            cells = at.cells[k]
            pick = lat.ravel()[cells].copy()
            for i in samples:
                pick[np.argsort(g[i, cells])[-2:]] = True
            for part in (0, 1):
                idx = np.arange(at.sl(k, part).start, at.sl(k, part).stop)
                inJ[idx[pick]] = True
        self.inJ = inJ
        self.stats = []
        self.lb = np.zeros(n); self.ub = np.full(n, np.inf)

    def _expand(self, x):
        return None if x is None else x * self.cs

    def _feasible(self, kap):
        """Is the member's set at tolerance kap non-empty?  (Solves the elastic programme, whose columns then
        contain a feasible point.)"""
        if getattr(self, '_kap', None) is None:
            self.kappa()
        return bool(self._kap <= kap + 1e-9)

    def add_peaks(self, i):
        """Make sure the cells with the largest response for sample i are among the starting columns."""
        g = self.R['g']
        for k in CAT:
            if self.drop and k in self.drop:
                continue
            cells = self.at.cells[k]; top = np.argsort(g[i, cells])[-3:]
            for part in (0, 1):
                self.inJ[self.at.sl(k, part).start + top] = True

    # ---- minimum inflation of the tolerance
    def kappa(self):
        m, n = self.As.shape
        one = np.ones((m, 1)); z = np.zeros((len(self.E), 1))
        Aub = np.vstack([np.c_[self.As, -one], np.c_[-self.As, -one], np.c_[self.E, z], np.c_[-self.E, z]])
        bub = np.r_[self.ys, -self.ys, self.hi, -self.lo]
        c = np.zeros(n + 1); c[-1] = 1.0
        inJ = np.r_[self.inJ, True]
        st, val, x, r = lp_cg(c, Aub, bub, None, None, np.r_[self.lb, 0.0], np.r_[self.ub, np.inf], inJ, stats=self.stats)
        self.inJ = inJ[:-1]
        self._kap = val if st == 0 else np.inf
        if st != 0:
            return np.inf, None
        return val, self._expand(x[:n])

    # ---- sharp bounds of shares (Charnes-Cooper)
    def bounds(self, kap, pairs_vec, sides=None):
        """pairs_vec: list of (num, den) in ORIGINAL units (length >= n).  sides: list of 'lo', 'hi' or 'both'.
        Returns array (len, 2) with nan where a side was not asked, or None if the member is ruled out at kap."""
        n = self.n
        As, ys = self.As, self.ys
        blocks = [np.c_[As, -(ys + kap)], np.c_[-As, (ys - kap)], np.c_[self.E, -self.hi], np.c_[-self.E, self.lo]]
        Aub = np.vstack(blocks); bub = np.zeros(len(Aub))
        lb = np.r_[self.lb, 0.0]; ub = np.r_[self.ub, np.inf]
        out = np.full((len(pairs_vec), 2), np.nan)
        for p, (num, den) in enumerate(pairs_vec):
            nu, de = num[:n] * self.cs, den[:n] * self.cs
            Aeq = np.r_[de, 0.0][None, :]
            want = 'both' if sides is None else sides[p]
            for s_, sg in ((0, 1.0), (1, -1.0)):
                if want != 'both' and want != ('lo', 'hi')[s_]:
                    continue
                inJ = np.r_[self.inJ, True]
                st, val, x, r = lp_cg(sg * np.r_[nu, 0.0], Aub, bub, Aeq, [1.0], lb, ub, inJ, stats=self.stats)
                self.inJ = inJ[:-1]
                if st == 2:
                    # infeasible on the present columns: decide with the elastic programme (always feasible),
                    # which brings in the columns of a feasible point when there is one
                    if not self._feasible(kap):
                        return None
                    inJ = np.r_[self.inJ, True]
                    st, val, x, r = lp_cg(sg * np.r_[nu, 0.0], Aub, bub, Aeq, [1.0], lb, ub, inJ, stats=self.stats)
                    self.inJ = inJ[:-1]
                    if st == 2:
                        return None
                out[p, s_] = sg * val if st == 0 else (0.0 if s_ == 0 else 1.0)
        return np.clip(out, 0.0, 1.0)

    # ---- range of a linear quantity (e.g. the outcome of a measurement not yet made)
    def linear_range(self, kap, vec):
        """Smallest and largest value of vec.x over the member's set at tolerance kap (vec in ORIGINAL units)."""
        As, ys = self.As, self.ys
        Aub = np.vstack([As, -As, self.E, -self.E]); bub = np.r_[ys + kap, -(ys - kap), self.hi, -self.lo]
        v = vec[:self.n] * self.cs
        out = []
        if not self._feasible(kap):
            return None
        for sg in (1.0, -1.0):
            st, val, x, r = lp_cg(sg * v, Aub, bub, None, None, self.lb, self.ub, self.inJ, stats=self.stats)
            if st != 0:
                return None
            out.append(sg * val)
        return out[0], out[1]

    def with_data(self, keys_new, y_new, eps_new):
        """A copy of the programme with further data rows (keys (tracer, sample), values, tolerances); the pool of
        columns is carried over."""
        M = MemberLP(self.at, self.R, self.keys + list(keys_new), np.r_[self.y, y_new], np.r_[self.eps, eps_new],
                     drop=self.drop)
        M.inJ |= self.inJ
        return M

    # ---- margin of a claim and its certificate
    def margin(self, num, den, tau, sense=+1):
        """t* = min t  s.t.  |A x - y| <= t eps,  structure,  sense (num - tau den).x >= 0.
        Returns t*, the minimiser (original units; a counterexample when t* is below the working tolerance) and the
        multipliers (the certificate when t* is above it)."""
        m, n = self.As.shape
        one = np.ones((m, 1)); z = np.zeros((len(self.E), 1))
        q = -sense * (num[:n] - tau * den[:n]) * self.cs
        qs = np.abs(q).max() + 1e-300
        Aub = np.vstack([np.c_[self.As, -one], np.c_[-self.As, -one], np.c_[self.E, z], np.c_[-self.E, z],
                         np.r_[q / qs, 0.0][None, :]])
        bub = np.r_[self.ys, -self.ys, self.hi, -self.lo, 0.0]
        c = np.zeros(n + 1); c[-1] = 1.0
        inJ = np.r_[self.inJ, True]
        st, val, x, r = lp_cg(c, Aub, bub, None, None, np.r_[self.lb, 0.0], np.r_[self.ub, np.inf], inJ, stats=self.stats)
        self.inJ = inJ[:-1]
        if st != 0:
            return np.inf, None, None
        mu = -r.ineqlin.marginals
        ne = len(self.E)
        cert = dict(up=mu[:m].copy(), dn=mu[m:2 * m].copy(), e_hi=mu[2 * m:2 * m + ne].copy(),
                    e_lo=mu[2 * m + ne:2 * m + 2 * ne].copy(), claim=float(mu[-1]) / qs, keys=self.keys)
        return val, self._expand(x[:n]), cert

    # ---- worst-case width of a linear question after new measurements
    def modulus(self, kap, qvec, Anew, enew):
        """W = max q.(x0 - x1)  s.t.  x0, x1 in the member's set at tolerance kap,  |Anew (x0 - x1)| <= 2 enew.
        Anew in ORIGINAL units (rows x >= n), enew the working tolerances of the new measurements."""
        n = self.n
        As, ys = self.As, self.ys
        Z = np.zeros_like(As); ZE = np.zeros_like(self.E)
        rows = [np.c_[As, Z], np.c_[-As, Z], np.c_[Z, As], np.c_[Z, -As], np.c_[self.E, ZE], np.c_[-self.E, ZE],
                np.c_[ZE, self.E], np.c_[ZE, -self.E]]
        rhs = [ys + kap, -(ys - kap), ys + kap, -(ys - kap), self.hi, -self.lo, self.hi, -self.lo]
        if len(Anew):
            An = Anew[:, :n] * self.cs[None, :] / enew[:, None]
            rows += [np.c_[An, -An], np.c_[-An, An]]; rhs += [np.full(len(An), 2.0), np.full(len(An), 2.0)]
        Aub = np.vstack(rows); bub = np.concatenate(rhs)
        q = qvec[:n] * self.cs
        if not self._feasible(kap):
            return np.nan, None, None
        inJ = np.r_[self.inJ, self.inJ]
        st, val, x, r = lp_cg(-np.r_[q, -q], Aub, bub, None, None, np.r_[self.lb, self.lb], np.r_[self.ub, self.ub],
                              inJ, stats=self.stats)
        self.inJ = inJ[:n] | inJ[n:]
        if st != 0:
            return np.nan, None, None
        return -val, self._expand(x[:n]), self._expand(x[n:])


def check_certificate(cert, at, R, y, eps, num, den, tau, sense=+1, iv=None, drop=None):
    """Independent check of a certificate by weak duality, with no solver.  Multiply every row of the programme of
    MemberLP.margin by its multiplier and add:   r.x - t * w <= rhs   for every feasible (x, t), with
        r = A_s^T (up - dn) + E^T (e_hi - e_lo) + claim * q,     w = sum(up + dn).
    The part A_s^T (up - dn) is, on the source atoms, the adjoint field  sum_i lambda_i g_i  (one adjoint solve per
    solute tracer).  Every feasible x is nonnegative, with sum over a category <= its cap and the chloride of a
    water <= its upper value, hence  r.x >= sum_k cap_k min(0, min_j r_j) + ... =: L,  and  t >= (L - rhs) / w.
    Returns the certified margin: a lower bound of the inflation at which the claim becomes possible."""
    n = at.i_d
    A = design_rows(at, R, cert['keys'], drop)[:, :n]
    E, lo, hi, _, _ = struct_rows(at, iv, drop); E = E[:, :n]
    up, dn = np.maximum(cert['up'], 0.0), np.maximum(cert['dn'], 0.0)
    ehi, elo, cl = np.maximum(cert['e_hi'], 0.0), np.maximum(cert['e_lo'], 0.0), max(cert['claim'], 0.0)
    As, ys = A / eps[:, None], y / eps
    q = -sense * (num[:n] - tau * den[:n])
    # the multipliers of E refer to the scaled columns of MemberLP: undo the scaling (E is 0/1 in original units
    # times XS for the atoms), i.e. the row was  (E * cs) x_s <= hi  ==  E x <= hi  in original units.
    r = As.T @ (up - dn) + E.T @ (ehi - elo) + cl * q
    rhs = float(up @ ys - dn @ ys + ehi @ hi - elo @ lo)
    L = 0.0
    for w in range(3):
        L += hi[w] * min(0.0, r[2 * w], r[2 * w + 1])
    for kk, k in enumerate(CAT):
        if drop and k in drop:
            continue
        L += CAPS[kk] * min(0.0, float(r[at.sl(k, 0)].min()), float(r[at.sl(k, 1)].min()))
    wsum = float(np.sum(up + dn))
    return (L - rhs) / wsum if wsum > 0 else -np.inf


def structural_bound(at, R, num, den, tau, sense=+1, iv=None, drop=None):
    """Largest value of  sense (num - tau den).x  over ALL admissible sources, whatever the data: x >= 0, the chloride
    of every water inside its interval, the total of every category below its cap.  A negative value proves that the
    claim  sense (share - tau) >= 0  is impossible at any tolerance (no solver is involved)."""
    n = at.i_d
    S = (iv[0] if iv is not None else I.S_INT)
    c = sense * (num[:n] - tau * den[:n])
    out = 0.0
    for w in range(3):
        cw = max(c[2 * w], c[2 * w + 1])
        out += cw * (S[w, 1] if cw > 0 else S[w, 0])
    for kk, k in enumerate(CAT):
        if drop and k in drop:
            continue
        out += CAPS[kk] * max(0.0, float(c[at.sl(k, 0)].max()), float(c[at.sl(k, 1)].max()))
    return float(out)


def kappa_iso(R, truth, keys_iso, iv=None):
    """Smallest inflation at which the waters of the member reproduce the water isotopes (d18O, tritium): a small
    programme in the six signatures of the waters."""
    if not keys_iso:
        return 0.0
    S, Rb, D, T = iv if iv is not None else (I.S_INT, I.BR, I.D18, I.H3)
    W = np.array([R[k] for k in I.WAT]).T; Wt = np.array([R[k] for k in I.TRI]).T
    A = np.zeros((len(keys_iso), 6))
    for r_, (t, i) in enumerate(keys_iso):
        if t == 'd18O':
            A[r_, 0:3] = W[i]
        else:
            A[r_, 3:6] = Wt[i]
    y, e = data_vec(truth, keys_iso)
    As, ys = A / e[:, None], y / e
    one = np.ones((len(y), 1))
    c = np.zeros(7); c[-1] = 1.0
    bounds = [tuple(D[w]) for w in range(3)] + [tuple(T[w]) for w in range(3)] + [(0, None)]
    r = linprog(c, A_ub=np.vstack([np.c_[As, -one], np.c_[-As, -one]]), b_ub=np.r_[ys, -ys], bounds=bounds,
                method='highs')
    return float(r.fun) if r.status == 0 else np.inf
