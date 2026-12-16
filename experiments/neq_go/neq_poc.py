"""Prova numerike: (A) zbërthimi Ge–Qian te modeli Schlögl; (B) certifikata termodinamike për dizajnin e sensorëve (TC-OED)."""
import numpy as np, json
from scipy.integrate import solve_ivp, quad
from scipy.linalg import eig
out = {}
# ---------------- (A) Schlögl: A+2X <-> 3X ; B <-> X ----------------
k1a, k2, k3b, k4 = 3.0, 1.0, 1.2, 3.0
Rp = lambda x: np.array([k1a*x**2, k3b])          # R+_l
Rm = lambda x: np.array([k2*x**3, k4*x])          # R-_l
nu = np.array([1.0, 1.0])
f = lambda t, x: [float(nu @ (Rp(x[0]) - Rm(x[0])))]
dphi = lambda x: np.log((k2*x**3 + k4*x)/(k1a*x**2 + k3b))   # phi^ss'(x) = ln(W-/W+)
xs = 1 + 0.2**(1/3)
def phi(x): return quad(dphi, xs, x)[0]
rows = []
for x0 in [0.2, 3.0]:
    sol = solve_ivp(f, [0, 10], [x0], dense_output=True, rtol=1e-10, atol=1e-12)
    for t in np.linspace(0, 10, 101):
        x = sol.sol(t)[0]; p, m = Rp(x), Rm(x)
        sig = float(np.sum((p - m)*np.log(p/m)))
        fd = float((p.sum() - m.sum())*np.log(p.sum()/m.sum()))
        rows.append(dict(x0=x0, t=float(t), x=float(x), sigma=sig, fd=fd, qhk=sig - fd, phi=phi(x)))
out['schlogl_traj'] = rows
qmin = min(r['qhk'] for r in rows); fmin = min(r['fd'] for r in rows)
# monotonic phi along trajectories
mono = all(np.all(np.diff([r['phi'] for r in rows if r['x0'] == x0]) <= 1e-12) for x0 in [0.2, 3.0])
ps, ms = Rp(xs), Rm(xs)
out['schlogl_fixed'] = dict(xs=xs, sigma=float(np.sum((ps-ms)*np.log(ps/ms))), qhk=float(np.sum((ps-ms)*np.log(ps/ms))), Jcycle=float(ps[0]-ms[0]))
# mesoscopic stationary distribution -> LDP check: -(1/V) ln pi_V(n) -> phi^ss(n/V)
ldp = []
for V in [25, 100, 400, 1600]:
    nmax = int(6*V)
    n = np.arange(nmax+1)
    Wp = k1a*n*(n-1)/V + k3b*V
    Wm = k2*n*(n-1)*(n-2)/V**2 + k4*n
    lp = np.zeros(nmax+1)
    lp[1:] = np.cumsum(np.log(Wp[:-1]) - np.log(Wm[1:]))
    lp -= lp.max(); lp -= np.log(np.exp(lp).sum())
    grid = np.array([0.5, 1.0, 2.0, 2.5])
    idx = np.round(grid*V).astype(int)
    emp = -(lp[idx] - lp[int(round(xs*V))])/V
    th = np.array([phi(g) for g in grid])
    ldp.append(dict(V=V, max_abs_err=float(np.max(np.abs(emp - th)))))
out['ldp_check'] = ldp
print('A) min f_d=%.2e  min Q_hk=%.2e  phi monotone=%s  x*=%.4f  sigma(x*)=Q_hk(x*)=%.4f' % (fmin, qmin, mono, xs, out['schlogl_fixed']['sigma']))
print('   LDP: ', [(d['V'], round(d['max_abs_err'], 4)) for d in ldp])

# ---------------- (B) TC-OED on a driven 4-state network with two cycles ----------------
# states: 0=Fe(II) i tretur, 1=Fe(III) oksid, 2=Fe(III) në sediment, 3=Fe(II) i sorbuar (ilustrim)
edges = [(0,1),(1,2),(2,3),(3,0),(1,3)]           # 5 skaje, 2 cikle të pavarura
def rates(F1, F2):
    kf = np.array([2.0, 1.0, 1.5, 1.0, 0.8]); kb = np.array([1.0, 1.2, 0.7, 1.1, 0.9])
    # forca: cikli I (0-1-3-0) merr F1 te skaji (0,1); cikli II (1-2-3-1) merr F2 te skaji (1,2)
    kf = kf.copy(); kf[0] *= np.exp(F1/2); kb[0] *= np.exp(-F1/2); kf[1] *= np.exp(F2/2); kb[1] *= np.exp(-F2/2)
    return kf, kb
def generator(kf, kb, s=None, a=0.0):
    L = np.zeros((4, 4)); s = np.zeros(5) if s is None else s
    for e, (i, j) in enumerate(edges):
        L[j, i] += kf[e]*np.exp(s[e] + a); L[i, i] -= kf[e]
        L[i, j] += kb[e]*np.exp(-s[e] + a); L[j, j] -= kb[e]
    return L
def scgf(kf, kb, s, a=0.0):
    w = np.linalg.eigvals(generator(kf, kb, s, a)); return float(np.max(w.real))
def stats(kf, kb):
    L = generator(kf, kb); w, v = eig(L); p = np.real(v[:, np.argmax(w.real)]); p /= p.sum()
    J = np.array([kf[e]*p[i] - kb[e]*p[j] for e, (i, j) in enumerate(edges)])
    A = sum(kf[e]*p[i] + kb[e]*p[j] for e, (i, j) in enumerate(edges))
    sig = sum((kf[e]*p[i] - kb[e]*p[j])*np.log(kf[e]*p[i]/(kb[e]*p[j])) for e, (i, j) in enumerate(edges))
    h = 1e-3; D = np.zeros((5, 5)); I5 = np.eye(5)
    for a in range(5):
        for b in range(5):
            D[a, b] = (scgf(kf, kb, h*(I5[a]+I5[b])) - scgf(kf, kb, h*(I5[a]-I5[b])) - scgf(kf, kb, h*(-I5[a]+I5[b])) + scgf(kf, kb, -h*(I5[a]+I5[b])))/(4*h*h)
    return p, J, A, sig, D
res = []
for F in [0.25, 0.5, 1, 2, 4, 6, 8]:
    kf, kb = rates(F, 0.6*F)
    p, J, A, sig, D = stats(kf, kb)
    # Fisher info rate on log(lambda) from current c.J: (c.J)^2/(c^T D c)  [since d<J>/dloglambda = <J>]
    single = [(J[e]**2/D[e, e]) for e in range(5)]
    Dp = np.linalg.pinv(D, rcond=1e-9); best = float(J @ Dp @ J)
    bound = min(sig/2, A)
    tres = float(np.sum(p/(-np.diag(generator(kf, kb)))))        # koha mesatare e mbetjes (Prech et al. 2025)
    res.append(dict(F=F, tres=tres, inv_tres=1/tres, eff_cur=best/min(sig/2, 1/tres), sigma=float(sig), activity=float(A), single=[float(x) for x in single], best=best, bound_tur=float(sig/2), bound_kur=float(A), bound=float(bound), eff=best/bound, best_edge=int(np.argmax(single))))
    print('B) F=%4.2f  sigma/2=%.4f  A=%.3f  best single edge e%d=%.4f  best combo=%.4f  ratio=%.3f  singles=%s' % (F, sig/2, A, int(np.argmax(single)), max(single), best, best/bound, np.round(single, 4)))
out['tcoed'] = res
# Gillespie validation for one case (finite T): N independent molecules, T window
rng = np.random.default_rng(7)
kf, kb = rates(2.0, 1.2); p, J, A, sig, D = stats(kf, kb)
def gillespie(T, x0):
    x, t, cnt = x0, 0.0, np.zeros(5)
    out_r = [(e, +1, kf[e]) for e, (i, j) in enumerate(edges) if i == x] + [(e, -1, kb[e]) for e, (i, j) in enumerate(edges) if j == x]
    while True:
        tot = sum(r[2] for r in out_r); t += rng.exponential(1/tot)
        if t > T: return cnt
        u = rng.random()*tot; acc = 0
        for e, sgn, r in out_r:
            acc += r
            if u <= acc: break
        cnt[e] += sgn; i, j = edges[e]; x = j if sgn > 0 else i
        out_r = [(e2, +1, kf[e2]) for e2, (i2, j2) in enumerate(edges) if i2 == x] + [(e2, -1, kb[e2]) for e2, (i2, j2) in enumerate(edges) if j2 == x]
T = 200.0; M = 3000
C = np.array([gillespie(T, rng.choice(4, p=p)) for _ in range(M)])
c = Dp = np.linalg.pinv(D, rcond=1e-9) @ J
Jc = C @ c
snr_mc = Jc.mean()**2/Jc.var()/T
snr_th = float(J @ np.linalg.pinv(D, rcond=1e-9) @ J)
e0 = int(np.argmax([J[e]**2/D[e, e] for e in range(5)]))
snr_mc_e = C[:, e0].mean()**2/C[:, e0].var()/T
out['gillespie'] = dict(T=T, M=M, snr_mc_best=float(snr_mc), snr_th_best=snr_th, edge=e0, snr_mc_edge=float(snr_mc_e), snr_th_edge=float(J[e0]**2/D[e0, e0]), bound=float(min(sig/2, A)))
print('Gillespie T=%g M=%d: best combo MC=%.4f theory=%.4f | edge e%d MC=%.4f theory=%.4f | bound=%.4f' % (T, M, snr_mc, snr_th, e0, snr_mc_e, J[e0]**2/D[e0, e0], min(sig/2, A)))
json.dump(out, open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), 'res', 'poc.json'), 'w'), indent=1)
