"""VERTETIMI-GO, design layer: which measurements GUARANTEE a narrower answer, whatever they show?

The question is a chloride share q(x) at a target sample (linear in the source measure x once the chloride of the
sample is measured).  For a member theta and a set xi of new measurements the worst-case width of the answer is the
modulus of the question,
    W_theta(xi) = max q(x0) - q(x1)   s.t.  x0, x1 reproduce today's data,  and some outcome v of xi is compatible
                                           with both (for a tolerance kappa K (rel v + abs) this is the pair of linear
                                           rows (1 - c) r.x0 - (1 + c) r.x1 <= 2 a and its mirror image).
It is a linear programme, so the inner minimisation of the robust design problem of Chowdhary, Attia and Alexanderian
(2025, Problem 1)
    max over designs xi with N_b measurements   of   min over uncertain theta   of   U(xi, theta) = - W_theta(xi)
is solved to global optimality over the source measure (which has thousands of unknowns), and by enumeration over
the hydraulic members theta.  The outer problem over the binary design is solved (i) by enumeration with
constraint generation over theta, (ii) by the stochastic policy of the same paper: the design is a conditional
Bernoulli random variable with exactly N_b ones, and the policy p is moved along the stochastic gradient
    grad_p E[min_theta U] = E[ (min_theta U - b) grad_p log P(xi | p, Z = N_b) ]            (their eqs 3.5-3.7).
"""
import itertools

import numpy as np

import vg_core as V

I = V.I


# ------------------------------------------------------------------------------------------------ the modulus
def modulus_rel(M, kap, qvec, Anew, c, a):
    """Worst-case width of q.x in member M after new measurements with rows Anew (original units) and tolerance
    kappa K (rel v + abs) of the observed value v:  c = kappa K rel,  a = kappa K abs  (arrays, one per row)."""
    n = M.n
    As, ys = M.As, M.ys
    Z = np.zeros_like(As); ZE = np.zeros_like(M.E)
    rows = [np.c_[As, Z], np.c_[-As, Z], np.c_[Z, As], np.c_[Z, -As], np.c_[M.E, ZE], np.c_[-M.E, ZE], np.c_[ZE, M.E],
            np.c_[ZE, -M.E]]
    rhs = [ys + kap, -(ys - kap), ys + kap, -(ys - kap), M.hi, -M.lo, M.hi, -M.lo]
    if len(Anew):
        An = Anew[:, :n] * M.cs[None, :]
        sc = 1.0 / np.maximum(a, 1e-12)
        rows += [np.c_[(1 - c)[:, None] * An, -(1 + c)[:, None] * An] * sc[:, None],
                 np.c_[-(1 + c)[:, None] * An, (1 - c)[:, None] * An] * sc[:, None]]
        rhs += [np.full(len(An), 2.0), np.full(len(An), 2.0)]
    Aub = np.vstack(rows); bub = np.concatenate(rhs)
    q = qvec[:n] * M.cs
    if not M._feasible(kap):                            # also brings a feasible point into the columns
        return np.nan, None, None
    inJ = np.r_[M.inJ, M.inJ]
    st, val, x, r = V.lp_cg(-np.r_[q, -q], Aub, bub, None, None, np.r_[M.lb, M.lb], np.r_[M.ub, M.ub], inJ,
                            stats=M.stats)
    M.inJ = inJ[:n] | inJ[n:]
    if st != 0:
        return np.nan, None, None
    return -val, x[:n] * M.cs, x[n:] * M.cs


class Problem:
    """Robust design for one truth: members (MemberLP), the question, the candidates and a cache of U(xi, theta)."""

    def __init__(self, lps, Rs, kap, qvecs, cand_keys, truth, reps=1):
        self.lps, self.Rs, self.kap = lps, Rs, kap
        self.qvecs = qvecs                              # one vector per member (the target row depends on it)
        self.cand = cand_keys
        self.nc, self.nm = len(cand_keys), len(lps)
        self.reps = reps
        self.rows = [V.design_rows(V.Atoms(), R, cand_keys) for R in Rs]
        rel = np.array([I.NOISE[t][0] for (t, _) in cand_keys]); ab = np.array([I.NOISE[t][1] for (t, _) in cand_keys])
        self.c = kap * I.K_EPS * rel / np.sqrt(reps); self.a = kap * I.K_EPS * ab / np.sqrt(reps)
        self.cache = {}
        self.n_lp = 0

    def W(self, xi, m):
        """Worst-case width in member m after the design xi (tuple of candidate indices)."""
        key = (tuple(sorted(xi)), m)
        if key not in self.cache:
            idx = list(key[0])
            w, _, _ = modulus_rel(self.lps[m], self.kap, self.qvecs[m], self.rows[m][idx], self.c[idx], self.a[idx])
            self.cache[key] = w; self.n_lp += 1
        return self.cache[key]

    def worst(self, xi, members=None):
        members = range(self.nm) if members is None else members
        vals = [self.W(xi, m) for m in members]
        j = int(np.argmax(vals))
        return float(vals[j]), list(members)[j]


def robust_enumerate_u(U, nc, nth, nb, theta0=0):
    """Exact max-min design of size nb for a utility U(xi, theta) by enumeration with constraint generation over the
    uncertain parameter: the designs are ranked on a small set of parameters; the best one is evaluated on all
    parameters; its worst parameter joins the set; stop when the worst parameter is already in the set (then the
    design is optimal for all parameters)."""
    theta = [theta0]
    designs = list(itertools.combinations(range(nc), nb))
    it = 0
    while True:
        it += 1
        vals = np.array([min(U(xi, m) for m in theta) for xi in designs])
        best = designs[int(np.argmax(vals))]
        allv = [U(best, m) for m in range(nth)]
        m = int(np.argmin(allv)); w = float(allv[m])
        if m in theta or w >= vals.max() - 1e-9:
            return dict(design=list(best), value=w, theta=theta, rounds=it)
        theta.append(m)


def robust_enumerate(P, nb):
    """The same for the guaranteed width of a Problem (utility = minus the worst-case width)."""
    w0, m0 = P.worst(())
    r = robust_enumerate_u(lambda xi, m: -P.W(xi, m), P.nc, P.nm, nb, theta0=m0)
    r['value'] = -r['value']; r['w_empty'] = float(w0)
    return r


# ------------------------------------------------------------------------------------------------ conditional Bernoulli
def esp(w, k):
    """Elementary symmetric polynomials e_0..e_k of the weights w."""
    e = np.zeros(k + 1); e[0] = 1.0
    for x in w:
        e[1:] = e[1:] + x * e[:-1]
    return e


def cb_inclusion(p, k):
    """Inclusion probabilities of the conditional Bernoulli model (exactly k ones)."""
    w = p / (1 - p)
    ek = esp(w, k)[k]
    pi = np.array([w[i] * esp(np.delete(w, i), k - 1)[k - 1] / ek for i in range(len(p))])
    return pi


def cb_sample(p, k, rng):
    """One design with exactly k ones from the conditional Bernoulli model with policy p (sequential sampling)."""
    w = p / (1 - p); n = len(p)
    # tail[i] = elementary symmetric polynomials of w[i:]
    tail = np.zeros((n + 1, k + 1)); tail[n, 0] = 1.0
    for i in range(n - 1, -1, -1):
        tail[i] = tail[i + 1]; tail[i, 1:] += w[i] * tail[i + 1, :-1]
    xi, left = [], k
    for i in range(n):
        if left == 0:
            break
        pr = w[i] * tail[i + 1, left - 1] / tail[i, left]
        if rng.random() < pr:
            xi.append(i); left -= 1
    return tuple(xi)


def cb_grad_logp(p, k, xi, pi=None):
    """Gradient of log P(xi | p, Z = k) with respect to p:  (xi_i - pi_i) / (p_i (1 - p_i))."""
    pi = cb_inclusion(p, k) if pi is None else pi
    z = np.zeros(len(p)); z[list(xi)] = 1.0
    return (z - pi) / (p * (1 - p))


def robust_policy_u(U, nc, nth, nb, rng, n_ens=10, iters=40, lr=0.15, theta0=0):
    """The probabilistic robust design of Chowdhary, Attia and Alexanderian (2025, Algorithm 3.1) for a utility
    U(xi, theta) with a finite set of uncertain parameters:
    outer step  - stochastic gradient ascent of the policy p of a conditional Bernoulli design with exactly nb ones,
                  on the current finite set of parameters:  grad = E[(min_theta U - b) grad_p log P(xi | p, Z = nb)];
    inner step  - for the best sampled design the worst parameter is found (here by enumeration, every evaluation
                  being exact) and joins the set.
    The baseline b is the mean of the sampled utilities (the paper derives the variance-optimal one)."""
    p = np.clip(np.full(nc, nb / nc), 0.05, 0.95)
    theta = [theta0]
    best, best_val, hist = None, -np.inf, []
    for it in range(iters):
        pi = cb_inclusion(p, nb)
        S = [cb_sample(p, nb, rng) for _ in range(n_ens)]
        Uv = np.array([min(U(xi, m) for m in theta) for xi in S])
        b = Uv.mean()
        g = np.mean([(u - b) * cb_grad_logp(p, nb, xi, pi) for u, xi in zip(Uv, S)], axis=0)
        gn = np.abs(g).max()
        if gn > 0:
            p = np.clip(p + lr * g / gn, 0.02, 0.98)
        xi = S[int(np.argmax(Uv))]
        allv = [U(xi, m) for m in range(nth)]            # inner step on all parameters
        m = int(np.argmin(allv)); w = float(allv[m])
        if m not in theta:
            theta.append(m)
        if w > best_val + 1e-12:
            best, best_val = xi, w
        hist.append(float(best_val))
    return dict(design=list(best), value=float(best_val), theta=theta, hist=hist, policy=p.tolist())


def robust_policy(P, nb, rng, **kw):
    """The same for the guaranteed width of a Problem (utility = minus the worst-case width)."""
    w0, m0 = P.worst(())
    r = robust_policy_u(lambda xi, m: -P.W(xi, m), P.nc, P.nm, nb, rng, theta0=m0, **kw)
    r['value'] = -r['value']; r['hist'] = [-h for h in r['hist']]; r['w_empty'] = float(w0)
    return r
