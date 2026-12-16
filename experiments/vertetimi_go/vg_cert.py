"""VERTETIMI-GO, numerical test 2: every verdict comes with a certificate that is checked WITHOUT a solver, and every
undecided question comes with two explicit source fields that both reproduce the data.

For one synthetic truth (fresh member, sources off the library, scenario C) and the measure class:
  * a verdict 'source k is not the main source of sample i' holds when the claim 'share >= tau' is impossible in every
    member not ruled out.  For each such member the programme of the margin returns multipliers; the certificate is
    re-checked by weak duality (vg_core.check_certificate) on adjoint fields recomputed from the hydraulic parameters
    of the member (a fresh solve of the flow and transport problem, independent of the stored ensemble);
  * for an undecided pair the two extreme source fields (smallest and largest share) are stored: both reproduce all
    data within the tolerance, and they are verified by a forward transport solve.

usage: python vg_cert.py [seed] [kind]      ->  res/certificates.json, res/certificates_fields.npz"""
import json
import os
import sys
import time

import numpy as np

import vg_core as V
import vg_infer as NF

H, I = V.H, V.I
HERE = os.path.dirname(os.path.abspath(__file__))
NAMES = ['MS', 'LG', 'FW', 'AN', 'RS', 'DB']


def theta_of(E, j):
    return {k[3:]: float(E[k][j]) for k in E if k.startswith('th_')}


def forward_check(th, x, at):
    """Chloride of the samples from a forward transport solve with the source field x (original units)."""
    s = H.section_of(th)
    for (m, beta, maxit) in ((8, 0.5, 250), (20, 0.2, 300)):
        s.solve_steady(m=m, beta=beta, maxit=maxit)
        if s.dc < 1e-6:
            break
    import scipy.sparse as sp
    import scipy.sparse.linalg as spla
    A, rs, rl, re = s.tmatrix(s.qx, s.qz, s.qsea)
    b = (x[0] + x[1]) * rs + (x[2] + x[3]) * rl + (x[4] + x[5]) * re
    for k in V.CAT:
        b[at.cells[k]] += x[at.sl(k, 0)] + x[at.sl(k, 1)]
    c = spla.splu(sp.csc_matrix(A)).solve(b)
    return s.at(c, s.screens())


def main(seed=11, kind='off', scen='C  + Br, d18O, tritium', kres=1.0786, delta=0.0):
    t0 = time.time()
    E, G = NF.load_ensemble()
    rng = np.random.default_rng(seed)
    while True:
        th = H.draw_theta(rng, 1)[0]
        R0 = V.member_adjoint(th)
        if R0['ok']:
            break
    zones = NF.LIB_ZONES if kind == 'lib' else NF.random_zones(rng)
    tr = NF.draw_truth_geo(R0, rng, zones)
    sc = I.SCEN[scen]
    at = NF.AT
    a = NF.attribute_measure(E, G, tr, sc, kres, rng, full=True)
    out = dict(seed=seed, kind=kind, scen=scen, kappa_min=a['kappa_min'], kappa_eff=a['kappa_eff'], n_nroy=a['n_nroy'],
               S=tr['S'].tolist(), zones={k: list(map(float, v)) for k, v in zones.items()}, verdicts=[], undecided=[])
    if a['falsified']:
        print('class falsified for this truth'); return out
    kap_eff = a['kappa_eff']
    alive = a['members'][a['kap'] <= kap_eff]
    keys, _ = NF.split_keys(sc)
    y, eps = V.data_vec(tr, keys)
    fresh = {}                                         # member -> R recomputed from its hydraulic parameters

    def fresh_R(j):
        if j not in fresh:
            Rj = V.member_adjoint(theta_of(E, j))
            fresh[j] = Rj
        return fresh[j]

    n_cert = n_bad = n_struct = 0
    worst_gap = np.inf
    for (i, k) in a['pairs']:
        lo, hi, s = float(a['lo'][i, k]), float(a['hi'][i, k]), float(tr['share'][i, k])
        verdict = 'not main' if hi + delta < 0.5 else ('main' if lo - delta > 0.5 else None)
        if verdict is None:
            continue
        tau, sense = (0.5 - delta, +1) if verdict == 'not main' else (0.5 + delta, -1)
        tmin, cmin = np.inf, np.inf
        for j in alive:
            Rj = NF.member_R(E, G, j)
            M = V.MemberLP(at, Rj, keys, y, eps); M.add_peaks(int(i))
            num, den = V.share_vectors(at, Rj, i, k)
            t, x, cert = M.margin(num, den, tau, sense)
            # independent check on fresh adjoint fields
            Rf = fresh_R(int(j))
            numf, denf = V.share_vectors(at, Rf, i, k)
            if cert is None:
                # the claim is impossible at ANY tolerance: checked by the structural bound (no solver)
                sb = V.structural_bound(at, Rf, numf, denf, tau, sense)
                tc = np.inf if sb < 0 else -np.inf
                n_struct += 1
            else:
                tc = V.check_certificate(cert, at, Rf, y, eps, numf, denf, tau, sense)
            n_cert += 1
            ok = tc > kap_eff
            n_bad += int(not ok)
            tmin, cmin = min(tmin, t), min(cmin, tc)
        worst_gap = min(worst_gap, cmin - kap_eff)
        out['verdicts'].append(dict(sample=int(i), source=NAMES[k], verdict=verdict, lo=lo, hi=hi, truth=s,
                                    correct=bool((s < 0.5) if verdict == 'not main' else (s > 0.5)),
                                    t_min=float(min(tmin, 1e9)), certified_min=float(min(cmin, 1e9)),
                                    members=int(len(alive))))
        print(f'verdict  sample {i:2d} {NAMES[k]} {verdict:8s} [{lo:.3f}, {hi:.3f}] truth {s:.3f}  smallest margin '
              f'{tmin:.4f}, certified {cmin:.4f} (needed > {kap_eff:.4f})  {time.time() - t0:.0f}s', flush=True)
    out['n_certificates'] = n_cert; out['n_failed'] = n_bad; out['n_structural'] = n_struct
    out['adjoint_refresh_err'] = float(max(np.max(np.abs(fresh[j]['g'] - G[j])) for j in fresh)) if fresh else 0.0
    out['smallest_certified_gap'] = float(worst_gap) if np.isfinite(worst_gap) else None

    # undecided pairs: the two extreme source fields of the member that carries the widest interval
    und = [(i, k) for (i, k) in a['pairs'] if k >= 3 and a['lo'][i, k] + delta < 0.5 < a['hi'][i, k] - delta]
    fields = {}
    for (i, k) in und[:6]:
        best = None
        for j in alive[:12]:
            Rj = NF.member_R(E, G, j)
            M = V.MemberLP(at, Rj, keys, y, eps); M.add_peaks(int(i))
            num, den = V.share_vectors(at, Rj, i, k)
            w, x0, x1 = M.modulus(kap_eff, num / tr['obs']['Cl'][i], np.zeros((0, at.nx)), np.zeros(0))
            if best is None or w > best[0]:
                best = (w, int(j), x0, x1, num, den)
        w, j, x0, x1, num, den = best
        thj = theta_of(E, j)
        res = []
        for x in (x0, x1):
            xf = np.r_[x, np.zeros(6)]
            cl = forward_check(thj, xf, at)                         # forward transport solve
            A = V.design_rows(at, NF.member_R(E, G, j), keys)
            fit = float(np.max(np.abs(A[:, :at.i_d] @ x - y) / eps))
            clk = [k_ for k_ in keys if k_[0] == 'Cl']
            fwd = float(np.max(np.abs(np.array([cl[i_] for (_, i_) in clk])
                                      - np.array([A[r, :at.i_d] @ x for r, k_ in enumerate(keys) if k_[0] == 'Cl']))))
            res.append(dict(share=float(num[:at.i_d] @ x / (den[:at.i_d] @ x)), misfit=fit, forward_err=fwd,
                            atoms=int(np.sum(x[6:] > 1e-9)),
                            totals=[float(x[at.sl(c, 0)].sum() + x[at.sl(c, 1)].sum()) for c in V.CAT]))
        out['undecided'].append(dict(sample=int(i), source=NAMES[k], member=j, width=float(w), truth=float(tr['share'][i, k]),
                                     hi_field=res[0], lo_field=res[1]))
        fields[f'x0_{i}_{k}'] = x0.astype(np.float32); fields[f'x1_{i}_{k}'] = x1.astype(np.float32)
        print(f'undecided sample {i:2d} {NAMES[k]}: member {j}, shares {res[1]["share"]:.3f} .. {res[0]["share"]:.3f}; '
              f'misfit {res[0]["misfit"]:.3f}, {res[1]["misfit"]:.3f} (allowed {kap_eff:.3f}); forward error '
              f'{res[0]["forward_err"]:.2e}; atoms {res[0]["atoms"]}, {res[1]["atoms"]}', flush=True)
    out['seconds'] = time.time() - t0
    with open(os.path.join(HERE, 'res', 'certificates.json'), 'w') as f:
        json.dump(out, f, indent=1)
    np.savez_compressed(os.path.join(HERE, 'res', 'certificates_fields.npz'), **fields)
    print(f'certificates {n_cert}, failed {n_bad}; refresh error of the adjoint fields {out["adjoint_refresh_err"]:.2e}; '
          f'{out["seconds"]:.0f}s')
    return out


if __name__ == '__main__':
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 11, sys.argv[2] if len(sys.argv) > 2 else 'off')
