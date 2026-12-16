"""VERTETIMI-GO inference: the union over the members not ruled out, in the measure class.

Mirror of hip_infer.attribute (library class, known source places) for the class in which the place of every source
is free (vg_core).  The same rules are used in both classes: tolerance factor calibrated by leaving members out, a
union that never rests on fewer than N_MIN members, verdicts 'main' (lower bound above one half) and 'not main'
(upper bound below one half)."""
import os

import numpy as np

import vg_core as V

H, I = V.H, V.I
HERE = os.path.dirname(os.path.abspath(__file__))
SRCS = (0, 1, 3, 4, 5)                  # MS, LG, AN, RS, DB
TARGET_WELLS = (0, 2, 5, 8)             # the wells of scenario A
TARGETS = np.array([2 * w + s for w in TARGET_WELLS for s in (0, 1)])
AT = V.Atoms()


def load_ensemble(name='ens_adj.npz'):
    z = np.load(os.path.join(HERE, 'res', name))
    E = {k: z[k] for k in z.files if k != 'g'}
    return E, z['g']


def member_R(E, G, j):
    R = {k: E[k][j] for k in I.RESP + I.WAT + I.TRI + ['head']}
    R['g'] = G[j]
    return R


# ------------------------------------------------------------------------------------------------ truths
def random_zones(rng):
    """Source places drawn anywhere in the section (off the library)."""
    x0 = rng.uniform(2400, 9500); an = (x0, min(x0 + rng.uniform(600, 3000), H.L))
    x0 = rng.uniform(1500, 10000); z0 = rng.uniform(0, 80)
    rs = (x0, min(x0 + rng.uniform(400, 2500), H.L), z0, min(z0 + rng.uniform(10, 40), H.B))
    x0 = rng.uniform(1500, 10500); db = (x0, min(x0 + rng.uniform(400, 2500), H.L))
    return dict(AN=an, RS=rs, DB=db)


LIB_ZONES = dict(AN=H.ZONES['an'], RS=H.ZONES['rs'], DB=H.ZONES['db'])
TOTALS = dict(AN=(135.0, 900.0), RS=(525.0, 3500.0), DB=(600.0, 3000.0))     # total mass rates [g/(m d)]
P_PRESENT = dict(AN=0.7, RS=0.7, DB=0.5)


class _Grid:
    """The geometry of the section (cell centres and indices) without a solve."""
    nx, nz = H.NX, H.NZ
    xc = (np.arange(H.NX) + 0.5) * H.L / H.NX
    zc = (np.arange(H.NZ) + 0.5) * H.B / H.NZ
    idx = np.arange(H.NX * H.NZ).reshape(H.NZ, H.NX)


def draw_truth_geo(R, rng, zones):
    """One truth of a member R (with its adjoint fields): the three waters as in hip_infer.draw_truth, and solute
    sources of total mass rate TOTALS spread over the given zones.  Same output as hip_infer.draw_truth, plus the
    source field (cells and mass rates) of every category."""
    Sw = np.array([rng.uniform(*I.S_INT[0]), rng.uniform(*I.S_INT[1]), rng.uniform(*I.S_INT[2])])
    rho = rng.uniform(I.BR[:, 0], I.BR[:, 1]); d = rng.uniform(I.D18[:, 0], I.D18[:, 1])
    t = rng.uniform(I.H3[:, 0], I.H3[:, 1])
    W = np.array([R[k] for k in I.WAT]).T; Wt = np.array([R[k] for k in I.TRI]).T
    g = R['g'].astype(float)
    contrib = np.zeros((V.NS, 6)); contrib[:, :3] = W * Sw[None, :]
    S = np.r_[Sw, 0.0, 0.0, 0.0]; field = {}
    for kk, k in enumerate(V.CAT):
        if rng.uniform() > P_PRESENT[k]:
            continue
        cells = V.zone_cells(_Grid, k, zones[k])
        if len(cells) == 0:
            continue
        tot = rng.uniform(*TOTALS[k])
        contrib[:, 3 + kk] = g[:, cells].sum(axis=1) * tot / len(cells)
        S[3 + kk] = tot; field[k] = (cells, tot / len(cells))
    true = {'Cl': contrib.sum(axis=1), 'Br': contrib @ rho, 'd18O': W @ d, 'H3': Wt @ t}
    obs = {k: v + rng.standard_normal(v.shape) * I.sd_of(k, v) for k, v in true.items()}
    obs['head'] = R['head'] + rng.standard_normal(R['head'].shape) * I.SD_HEAD
    return dict(S=S, rho=rho, d=d, t=t, true=true, obs=obs, share=contrib / true['Cl'][:, None], field=field,
                zones=zones)


# ------------------------------------------------------------------------------------------------ kappa of the members
def split_keys(sc):
    keys = V.keys_of(sc)
    return [k for k in keys if k[0] in ('Cl', 'Br')], [k for k in keys if k[0] in ('d18O', 'H3')]


def kappa_cheap(E, truth, sc, members):
    """Lower bound of kappa in the measure class without a programme: the heads, and for chloride and bromide the
    amount by which the waters alone (at their smallest strengths) exceed the observation.  (The sources can only
    add, so there is no upper test.)"""
    obs = truth['obs']
    lb = np.max(np.abs(E['head'][members][:, sc['wells']] - obs['head'][sc['wells']][None, :]), axis=1) \
        / (I.K_EPS * I.SD_HEAD)
    W = np.clip(np.stack([E[k][members] for k in I.WAT], axis=2), 0.0, None)
    s_lo = I.S_INT[:3, 0]
    y = obs['Cl'][sc['cl']]; e = I.K_EPS * I.sd_of('Cl', y)
    lb = np.maximum(lb, np.max((W[:, sc['cl'], :] @ s_lo - y[None, :]) / e[None, :], axis=1))
    if 'Br' in sc['tr']:
        y = obs['Br']; e = I.K_EPS * I.sd_of('Br', y)
        lb = np.maximum(lb, np.max((W @ (I.BR[:3, 0] * s_lo) - y[None, :]) / e[None, :], axis=1))
    return np.maximum(lb, 0.0)


def kappa_all_measure(E, G, truth, sc, members, cut=2.5, drop=None, keep=None):
    """kappa of every member in the measure class; exact below `cut`, a lower bound above.  Returns the array and a
    dict member -> MemberLP for the members solved (their column pools are reused by the bounds)."""
    ks, ki = split_keys(sc)
    y, eps = V.data_vec(truth, ks)
    out = kappa_cheap(E, truth, sc, members)
    lps = {}
    for n in np.flatnonzero(out <= cut):
        j = members[n]
        R = member_R(E, G, j)
        k_iso = V.kappa_iso(R, truth, ki)
        out[n] = max(out[n], k_iso)
        if out[n] > cut:
            continue
        M = V.MemberLP(AT, R, ks, y, eps, drop=drop)
        k, _ = M.kappa()
        out[n] = max(out[n], k)
        if keep is None or out[n] <= keep:
            lps[j] = M
    return out, lps


def attribute_measure(E, G, truth, sc, kap_res, rng, members=None, n_min=I.N_MIN, cut=2.5, full=False, srcs=SRCS,
                      targets=TARGETS, drop=None, kap=None, lps=None):
    """The measure-class counterpart of hip_infer.attribute for the target samples.  Verdict mode (full=False): a side
    of a pair is followed only while it can still carry a verdict (upper bound below 1/2, lower bound above 1/2);
    a side that was abandoned is returned as no statement (0 or 1) and flagged in `exact`."""
    members = np.arange(len(E['head'])) if members is None else members
    if kap is None:
        kap, lps = kappa_all_measure(E, G, truth, sc, members, cut, drop)
    kmin = float(kap.min())
    out = dict(kappa_min=kmin, falsified=bool(kmin > kap_res), n_nroy=0, kap=kap, members=members,
               kappa_eff=float('nan'))
    lo = np.full((V.NS, 6), np.nan); hi = np.full((V.NS, 6), np.nan); exact = np.zeros((V.NS, 6), bool)
    out.update(lo=lo, hi=hi, exact=exact)
    if kmin > kap_res:
        return out
    ks_ = np.sort(kap)
    kap_eff = float(min(max(kap_res, ks_[min(n_min, len(ks_)) - 1]), max(cut, kap_res)))
    nroy = rng.permutation(members[kap <= kap_eff])
    out['n_nroy'] = int(len(nroy)); out['kappa_eff'] = kap_eff
    keys, _ = split_keys(sc)
    y, eps = V.data_vec(truth, keys)
    sal = np.array([i for i in targets if truth['obs']['Cl'][i] > 100.0 and ('Cl', int(i)) in keys], int)
    pairs = [(int(i), k) for i in sal for k in srcs if not (drop and k >= 3 and V.CAT[k - 3] in drop)]
    run_lo = {p: 1.0 for p in pairs}; run_hi = {p: 0.0 for p in pairs}
    side = {p: 'both' for p in pairs}; lost = {p: set() for p in pairs}
    n_ok = 0
    for j in nroy:
        todo = [p for p in pairs if side[p] is not None]
        if not todo:
            break
        M = lps.get(j) if lps else None
        R = member_R(E, G, j)
        if M is None:
            M = V.MemberLP(AT, R, keys, y, eps, drop=drop)
        for i in sal:
            M.add_peaks(int(i))
        pv = [V.share_vectors(AT, R, i, k) for (i, k) in todo]
        b = M.bounds(kap_eff, pv, [side[p] for p in todo])
        if b is None:
            continue
        n_ok += 1
        for p, (l_, h_) in zip(todo, b):
            if not np.isnan(l_):
                run_lo[p] = min(run_lo[p], l_)
            if not np.isnan(h_):
                run_hi[p] = max(run_hi[p], h_)
            if not full:
                need_lo = run_lo[p] > 0.5 and 'lo' not in lost[p]
                need_hi = run_hi[p] < 0.5 and 'hi' not in lost[p]
                if not need_lo:
                    lost[p].add('lo')
                if not need_hi:
                    lost[p].add('hi')
                side[p] = 'both' if (need_lo and need_hi) else ('lo' if need_lo else ('hi' if need_hi else None))
    for p in pairs:
        if n_ok == 0:
            continue
        l_ = 0.0 if 'lo' in lost[p] else run_lo[p]
        h_ = 1.0 if 'hi' in lost[p] else run_hi[p]
        lo[p], hi[p] = min(l_, h_), max(l_, h_)
        exact[p] = not lost[p]
    out['sal'] = sal; out['n_ok'] = n_ok; out['pairs'] = pairs
    return out


def metrics(lo, hi, truth, pairs, delta=0.0):
    """Coverage, width and verdicts over the pairs (sample, source) that carry numbers."""
    cov = wid = n = 0
    v_main = v_not = w_main = w_not = 0
    for (i, k) in pairs:
        if np.isnan(lo[i, k]):
            continue
        l_, h_ = max(lo[i, k] - delta, 0.0), min(hi[i, k] + delta, 1.0)
        s = truth['share'][i, k]
        n += 1; cov += int(l_ - 1e-9 <= s <= h_ + 1e-9); wid += h_ - l_
        if l_ > 0.5:
            v_main += 1; w_main += int(s <= 0.5)
        if h_ < 0.5:
            v_not += 1; w_not += int(s >= 0.5)
    return dict(n=n, cov=cov, width=wid, main=v_main, notmain=v_not, wrong_main=w_main, wrong_not=w_not)
