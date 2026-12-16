"""MBETJA-GO experiments E1-E3 on the synthetic coastal aquifer (see mbetja.py).

E1  validity and sharpness of the certificates (plain-global, plain-anchored, dual-anchored) on surrogate-posterior samples
E2  certified interval [L, U] for P(h(x_w) < h_crit | y) versus the number M of true solves, greedy versus random
E3  three surrogates: data-only (100 labels), data-only (1000 labels), certificate-aware (100 labels + label-free residual)
Cost is counted in factorisations of A(theta) at new theta ("true solves").
"""
import json, time, sys
import numpy as np
from scipy.cluster.vq import kmeans2
from scipy.special import logsumexp, expit
import mbetja as M

T0 = time.time()
def log(*a):
    print(f'[{time.time() - T0:6.0f}s]', *a, flush=True)

# ------------------------------------------------------------------ synthetic truth and data
rng = np.random.default_rng(2026)
th_true = rng.normal(size=M.D); u_true = M.solve(th_true)
y = u_true[M.IOBS] + M.SIGMA * rng.normal(size=len(M.IOBS))


def lp_true(th):
    u = M.solve(th); return -M.phi(u[M.IOBS], y) - 0.5 * th @ th


log('truth MCMC')
CH, STEPS = 4, 150000
chains = [M.mcmc(lp_true, M.D, STEPS, seed=10 + c, thin=10) for c in range(CH)]
HW = [np.array([M.solve(t)[M.IW] for t in ch]) for ch in chains]
allhw = np.concatenate(HW)
H_CRIT = float(np.round(np.quantile(allhw, 0.20), 3))
p_ch = np.array([np.mean(h < H_CRIT) for h in HW])
P_TRUE = float(np.mean(allhw < H_CRIT)); P_TRUE_SE = float(p_ch.std(ddof=1) / np.sqrt(CH))
TRUTH_SOLVES = CH * STEPS
log(f'h_crit={H_CRIT}  P_true={P_TRUE:.4f} +- {P_TRUE_SE:.4f}  (truth solves {TRUTH_SOLVES})')

# ------------------------------------------------------------------ surrogates
rngL = np.random.default_rng(1)
thL = rngL.normal(size=(1000, M.D)); UL = np.array([M.solve(t) for t in thL])
thP = rngL.normal(size=(4000, M.D))
A0 = M.Anchor(np.zeros(M.D))
K_PCA, WIDTH = 32, 128


def surrogate_lp(s):
    def lp(th):
        G = s.predict(th)[0][M.IOBS]; return -M.phi(G, y) - 0.5 * th @ th
    return lp


def sample_nu(s, steps=60000, seed=3, keep=2000):
    S = M.mcmc(surrogate_lp(s), M.D, steps, seed=seed, thin=1)
    idx = np.linspace(0, len(S) - 1, keep).astype(int); return S[idx]


surr = {}
log('surrogate A: data-only, 100 labels')
surr['A'] = dict(name='vetëm të dhëna, 100 etiketa', labels=100,
                 s=M.Surrogate(UL[:100], K_PCA, WIDTH, seed=0).train(thL[:100], UL[:100], epochs=6000, lr=3e-3))
log('surrogate B: data-only, 1000 labels')
surr['B'] = dict(name='vetëm të dhëna, 1000 etiketa', labels=1000,
                 s=M.Surrogate(UL, K_PCA, WIDTH, seed=0).train(thL, UL, epochs=6000, lr=3e-3))
log('surrogate C: certificate-aware, 100 labels + residual (prior stage)')
sC = M.Surrogate(UL[:100], K_PCA, WIDTH, seed=0).train(thL[:100], UL[:100], th_phys=thP, beta=0.3, anchor=A0, epochs=3000, lr=3e-3)
for rnd in range(2):
    nu1 = sample_nu(sC, steps=40000, seed=4 + rnd)
    rj = np.random.default_rng(7 + rnd); cov1 = np.cov(nu1.T)
    phys2 = np.r_[nu1, nu1 + 0.5 * rj.multivariate_normal(np.zeros(M.D), cov1, len(nu1))]
    log(f'surrogate C: label-free fine-tuning on the surrogate-posterior region, round {rnd + 1}')
    sC.train(thL[:100], UL[:100], th_phys=phys2, beta=1.0, anchor=M.Anchor(nu1.mean(0)), epochs=5000, lr=2e-3 if rnd == 0 else 1e-3, seed=2 + rnd)
surr['C'] = dict(name='i ndërgjegjshëm për certifikatën, 100 etiketa + mbetja', labels=100, s=sC)


# ------------------------------------------------------------------ certification machinery
def anchors_for(S, K=8, seed=0):
    cent, _ = kmeans2(S, K, seed=seed, minit='++')
    return [M.Anchor(c) for c in cent], M.logT(cent)


def nearest(S, Lc):
    return np.argmin(np.max(np.abs(M.logT(S)[:, None, :] - Lc[None]), axis=2), axis=1)


def certify_all(S, U, anchors, Lc, q=0):
    """Polish with q anchored PCG steps, then certify. Returns G, Gc, eps_plain, eps_c, gamma, lin, Uq."""
    idx = nearest(S, Lc); Uq = np.array(U, float)
    G = np.zeros((len(S), 7)); Gc = G.copy(); ep = G.copy(); ec = G.copy(); gam = np.zeros(len(S)); lin = np.zeros(len(S))
    for k, a in enumerate(anchors):
        m = idx == k
        if m.any():
            Uq[m] = a.polish(S[m], U[m], q)
            G[m], Gc[m], ep[m], ec[m], _, gam[m], lin[m] = a.certify(S[m], Uq[m], y=y, sigma=M.SIGMA)
    return G, Gc, ep, ec, gam, lin, Uq


def eta_bound(Gc, ec, lin=None):
    """|Phi(G) - Phi(Gc)| <= eta for every admissible G: componentwise bound, and the joint (dual) bound on the linear term."""
    e1 = np.sum(np.abs(y - Gc[:, :6]) * ec[:, :6] + 0.5 * ec[:, :6] ** 2, axis=1) / M.SIGMA ** 2
    if lin is None:
        return e1
    return np.minimum(e1, lin + 0.5 * np.sum(ec[:, :6] ** 2, axis=1) / M.SIGMA ** 2)


def interval_from_logs(lw, eta, sure, poss):
    """Certified interval in log space (no underflow): weights w_i in [exp(lw_i - eta_i), exp(lw_i + eta_i)]."""
    lo, hi = lw - eta, lw + eta
    def lse(v, m):
        return logsumexp(v[m]) if m.any() else -np.inf
    la_lo, lb_hi = lse(lo, sure), lse(hi, ~sure); la_hi, lb_lo = lse(hi, poss), lse(lo, ~poss)
    L = 0.0 if la_lo == -np.inf else (1.0 if lb_hi == -np.inf else float(expit(la_lo - lb_hi)))
    U = 0.0 if la_hi == -np.inf else (1.0 if lb_lo == -np.inf else float(expit(la_hi - lb_lo)))
    return L, U


def interval_curve(state, order, steps):
    """state: dict with log-weight centre lw (= -Delta), eta, sureA, possA, and exact lw_true, A_true.
    order: refinement order. Returns arrays M, L, U."""
    lw, eta, sure, poss = state['lw'].copy(), state['eta'].copy(), state['sure'].copy(), state['poss'].copy()
    out = []; done = 0
    for Mk in steps:
        if Mk > done:
            j = order[done:Mk]; lw[j] = state['lw_true'][j]; eta[j] = 0; sure[j] = state['A_true'][j]; poss[j] = state['A_true'][j]
            done = Mk
        out.append(interval_from_logs(lw, eta, sure, poss))
    out = np.array(out); return np.array(steps), out[:, 0], out[:, 1]


def greedy_order(state, nmax, batch=5):
    """Refine first the samples with the largest weight uncertainty (whi - wlo) plus the ambiguous ones (whi)."""
    lw, eta, sure, poss = state['lw'].copy(), state['eta'].copy(), state['sure'].copy(), state['poss'].copy()
    refined = np.zeros(len(lw), bool); order = []
    while len(order) < nmax:
        c = np.max(lw + eta); wlo = np.exp(lw - eta - c); whi = np.exp(lw + eta - c)
        score = (whi - wlo) + whi * (poss & ~sure); score[refined] = -1
        j = np.argsort(-score)[:batch]
        for i in j:
            refined[i] = True; order.append(i); lw[i] = state['lw_true'][i]; eta[i] = 0
            sure[i] = state['A_true'][i]; poss[i] = state['A_true'][i]
    return np.array(order[:nmax])


NS = 4000
RES = dict(h_crit=H_CRIT, P_true=P_TRUE, P_true_se=P_TRUE_SE, truth_solves=TRUTH_SOLVES, sigma=M.SIGMA, q_main=2,
           theta_true=th_true.tolist(), y=y.tolist(), N=M.N, D=M.D, Ns=NS, surrogates={})
ARR = {}
STEPS_M = list(range(0, 200, 2)) + list(range(200, NS + 1, 10))
QS = (0, 1, 2, 3); KANCH = 16


def first(Mg, Wd, tol):
    i = np.where(Wd <= tol)[0]; return int(Mg[i[0]]) if len(i) else None


def run_q(key, S, Uinit, q, anchors, Lc, Gt, phit, lw_true, A_true, P_IS, labels, store=True):
    G, Gc, ep, ec, gam, lin, Uq = certify_all(S, Uinit, anchors, Lc, q)
    errp = np.abs(G - Gt); errc = np.abs(Gc - Gt); Ns = len(S)
    e1 = dict(cov_plain=float(np.mean(errp <= ep * (1 + 1e-12) + 1e-15)), cov_dual=float(np.mean(errc <= ec * (1 + 1e-12) + 1e-15)),
              eff_plain=float(np.median(ep[:, -1] / errp[:, -1])), eff_dual=float(np.median(ec[:, -1] / errc[:, -1])),
              eps_plain_goal=float(np.median(ep[:, -1])), eps_dual_goal=float(np.median(ec[:, -1])), eps_dual_obs=float(np.median(ec[:, :6])),
              err_goal=float(np.median(errp[:, -1])), err_goal_corr=float(np.median(errc[:, -1])), err_obs=float(np.median(errp[:, :6])),
              gamma_med=float(np.median(gam)))
    lw = -(M.phi(Gc[:, :6], y) - phit); eta = eta_bound(Gc, ec, lin); eta_sep = eta_bound(Gc, ec)
    dPhi = np.abs(M.phi(Gt[:, :6], y) - M.phi(Gc[:, :6], y))
    sure = Gc[:, -1] + ec[:, -1] < H_CRIT; poss = Gc[:, -1] - ec[:, -1] < H_CRIT
    state = dict(lw=lw, eta=eta, sure=sure, poss=poss, lw_true=lw_true, A_true=A_true)
    og = greedy_order(state, Ns); orr = np.random.default_rng(99).permutation(Ns)
    Mg, Lg, Ug = interval_curve(state, og, STEPS_M); _, Lr, Ur = interval_curve(state, orr, STEPS_M)
    tol = 1e-12
    valid = bool(np.all(Lg <= P_IS + tol) and np.all(Ug >= P_IS - tol) and np.all(Lr <= P_IS + tol) and np.all(Ur >= P_IS - tol))
    e2 = dict(L0=float(Lg[0]), U0=float(Ug[0]), valid_all_M=valid, eta_valid=bool(np.all(dPhi <= eta * (1 + 1e-12) + 1e-12)),
              member_valid=bool(np.all(A_true[sure]) and not np.any(A_true[~poss])),
              M_greedy_002=first(Mg, Ug - Lg, 0.02), M_greedy_005=first(Mg, Ug - Lg, 0.05),
              M_random_002=first(Mg, Ur - Lr, 0.02), M_random_005=first(Mg, Ur - Lr, 0.05),
              eta_med=float(np.median(eta)), eta_sep_med=float(np.median(eta_sep)), eta_q90=float(np.quantile(eta, 0.9)),
              eta_eff=float(np.median(eta / np.maximum(dPhi, 1e-300))), frac_amb=float(np.mean(poss & ~sure)),
              backsub_per_sample=q + 9)
    m2 = e2['M_greedy_002']
    e2['true_solves_total'] = None if m2 is None else labels + KANCH + m2
    if store:
        ARR.update({f'{key}_q{q}_M': Mg, f'{key}_q{q}_Lg': Lg, f'{key}_q{q}_Ug': Ug, f'{key}_q{q}_Lr': Lr, f'{key}_q{q}_Ur': Ur,
                    f'{key}_q{q}_eta': eta, f'{key}_q{q}_ec': ec[:, -1], f'{key}_q{q}_errc': errc[:, -1]})
        if q == 0:
            epg, _ = A0.bound(S, Uinit)
            e1.update(cov_global=float(np.mean(errp <= epg * (1 + 1e-12) + 1e-15)), eff_global=float(np.median(epg[:, -1] / errp[:, -1])),
                      eps_global_goal=float(np.median(epg[:, -1])))
            ARR.update({f'{key}_errp': errp[:, -1], f'{key}_epg': epg[:, -1], f'{key}_ep': ep[:, -1], f'{key}_errc': errc[:, -1],
                        f'{key}_ec': ec[:, -1]})
    return dict(E1=e1, E2=e2)


for key, d in surr.items():
    s = d['s']; log(f'surrogate {key}: posterior sampling and certification')
    S = sample_nu(s, steps=120000, seed=21, keep=NS); Ns = len(S)
    Up = s.predict(S); Ut = np.array([M.solve(t) for t in S])           # Ut only for validation and as refinement oracle
    Gt = Ut[:, np.r_[M.IOBS, M.IW]]
    anchors, Lc = anchors_for(S, K=KANCH)
    G0 = Up[:, np.r_[M.IOBS, M.IW]]
    phit = M.phi(G0[:, :6], y)                                          # nu ∝ exp(-Phi~) prior, with the raw network outputs
    lw_true = -(M.phi(Gt[:, :6], y) - phit); A_true = Gt[:, -1] < H_CRIT
    w = np.exp(lw_true - lw_true.max()); P_IS = float(np.sum(w * A_true) / np.sum(w)); ESS = float(w.sum() ** 2 / np.sum(w ** 2))
    P_naive = float(np.mean(G0[:, -1] < H_CRIT))
    rec = dict(name=d['name'], labels=d['labels'], P_naive=P_naive, P_IS=P_IS, ESS=ESS, P_IS_se=float(np.sqrt(P_IS * (1 - P_IS) / ESS)),
               anchors=KANCH, Ns=Ns, q={})
    ARR[f'{key}_hw_nu'] = G0[:, -1]
    for q in QS:
        rec['q'][str(q)] = run_q(key, S, Up, q, anchors, Lc, Gt, phit, lw_true, A_true, P_IS, d['labels'])
        log(key, 'q', q, json.dumps(rec['q'][str(q)]))
    if key == 'C':
        # baseline without the network: start every sample from the solution at its nearest anchor (no labels needed)
        idx = nearest(S, Lc); Ua = np.array([M.solve(a.ta) for a in anchors])[idx]
        rec['no_net'] = {}
        for q in QS:
            rec['no_net'][str(q)] = run_q('D', S, Ua, q, anchors, Lc, Gt, phit, lw_true, A_true, P_IS, 0, store=False)
            log('no-net q', q, json.dumps(rec['no_net'][str(q)]))
    log(key, json.dumps({k: v for k, v in rec.items() if k not in ('q', 'no_net')}))
    RES['surrogates'][key] = rec

ARR['truth_hw'] = allhw
RES['runtime_s'] = time.time() - T0
json.dump(RES, open('res/mbetja.json', 'w'), indent=1, ensure_ascii=False)
np.savez_compressed('res/mbetja_arrays.npz', **ARR)
log('done')
