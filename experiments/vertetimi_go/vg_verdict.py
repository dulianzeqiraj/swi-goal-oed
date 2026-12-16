"""VERTETIMI-GO, numerical test 3: what would a bromide analysis of the saline well PROVE, outcome by outcome?

One synthetic truth with chloride at all wells (scenario B).  Target: a saline sample.  Candidate: bromide at the
target.  Two answers are computed with the measure class (source places free):
  * the guaranteed width: the worst case over all outcomes of the width of the share interval after the analysis
    (the modulus of the question; vg_design.modulus_rel).  If it does not fall, no outcome-independent promise can be
    made, and the two source fields that realise it are an explicit proof of this;
  * the verdict map: for every possible outcome v the sharp interval of the share of every source (union over the
    members still alive).  It tells which outcomes are decisive.
The posterior of the same shares from the transport map (prior of vg_prior, data: chloride and bromide of the target)
is evaluated on the same grid of outcomes, to set the probable answer beside the guaranteed one.

usage: python vg_verdict.py [seed] [kind] [target]      ->  res/verdict_map_<kind>_<seed>.json"""
import json
import os
import sys
import time

import numpy as np

import vg_core as V
import vg_design as D
import vg_infer as NF
import vg_prior as P
import vg_transport as T

H, I = V.H, V.I
HERE = os.path.dirname(os.path.abspath(__file__))
NAMES = ['MS', 'LG', 'FW', 'AN', 'RS', 'DB']
SRC = (3, 4, 5)


def main(seed=5, kind='lib', target=None, n_grid=25, n_prior=24000):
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
    sc = I.SCEN['B  chloride at all wells']
    at = NF.AT
    members = np.arange(len(E['head']))
    kap, lps = NF.kappa_all_measure(E, G, tr, sc, members)
    ks = np.sort(kap); kap_eff = float(min(max(1.0, ks[I.N_MIN - 1]), 2.5))
    alive = members[kap <= kap_eff]
    if target is None:                                 # the saline deep sample with the largest solute share
        cand = [i for i in range(V.NS) if tr['obs']['Cl'][i] > 250.0]
        target = int(max(cand, key=lambda i: tr['share'][i, 3:].sum() - 1e-3 * abs(i - 11)))
    i = int(target)
    cl_i = float(tr['obs']['Cl'][i])
    print(f'truth: S {np.round(tr["S"], 0)}; target sample {i}, Cl {cl_i:.0f} mg/L, true shares '
          f'{np.round(tr["share"][i], 3)}; alive {len(alive)} at kappa {kap_eff:.3f}; {time.time() - t0:.0f}s', flush=True)
    rel, ab = I.NOISE['Br']
    out = dict(seed=seed, kind=kind, target=i, cl=cl_i, kappa_eff=kap_eff, n_alive=int(len(alive)),
               share_true=tr['share'][i].tolist(), br_true=float(tr['true']['Br'][i]), br_obs=float(tr['obs']['Br'][i]),
               S=tr['S'].tolist())

    # ---- present intervals, range of the outcome, guaranteed width
    Rs = {int(j): NF.member_R(E, G, j) for j in alive}
    pv = {int(j): [V.share_vectors(at, Rs[int(j)], i, k) for k in SRC] for j in alive}
    lo0 = np.ones(3); hi0 = np.zeros(3); vmin, vmax = np.inf, -np.inf
    guar = {name: np.zeros(3) for name in ('none', 'Br', 'Br x4', 'Br exact')}
    pairs_field = {}
    for j in alive:
        j = int(j); M = lps[j]; M.add_peaks(i)
        b = M.bounds(kap_eff, pv[j])
        if b is None:
            continue
        lo0 = np.minimum(lo0, b[:, 0]); hi0 = np.maximum(hi0, b[:, 1])
        row = V.design_rows(at, Rs[j], [('Br', i)])
        r = M.linear_range(kap_eff, row[0])
        vmin, vmax = min(vmin, r[0]), max(vmax, r[1])
        for kk in range(3):
            q = pv[j][kk][0] / cl_i
            for name, reps, exact in (('none', None, False), ('Br', 1, False), ('Br x4', 4, False), ('Br exact', 1, True)):
                if reps is None:
                    w, x0, x1 = D.modulus_rel(M, kap_eff, q, row[:0], np.zeros(0), np.zeros(0))
                else:
                    c = np.array([0.0 if exact else kap_eff * I.K_EPS * rel / np.sqrt(reps)])
                    a = np.array([1e-6 if exact else kap_eff * I.K_EPS * ab / np.sqrt(reps)])
                    w, x0, x1 = D.modulus_rel(M, kap_eff, q, row, c, a)
                if w > guar[name][kk]:
                    guar[name][kk] = w
                    if name == 'Br':
                        pairs_field[kk] = (j, x0, x1, float(row[0, :at.i_d] @ x0), float(row[0, :at.i_d] @ x1))
    out['present'] = dict(lo=lo0.tolist(), hi=hi0.tolist())
    out['outcome_range'] = [float(vmin), float(vmax)]
    out['guaranteed_width'] = {k: v.tolist() for k, v in guar.items()}
    print('present intervals   ', [f'{NAMES[k]} [{lo0[n]:.3f}, {hi0[n]:.3f}]' for n, k in enumerate(SRC)])
    print('guaranteed widths   ', {k: np.round(v, 3).tolist() for k, v in guar.items()}, f'{time.time() - t0:.0f}s',
          flush=True)
    out['indistinguishable'] = [dict(source=NAMES[SRC[kk]], member=v[0], br0=v[3], br1=v[4],
                                     share0=float(pv[v[0]][kk][0][:at.i_d] @ v[1] / (pv[v[0]][kk][1][:at.i_d] @ v[1])),
                                     share1=float(pv[v[0]][kk][0][:at.i_d] @ v[2] / (pv[v[0]][kk][1][:at.i_d] @ v[2])))
                            for kk, v in pairs_field.items()]

    # ---- verdict map: bounds for every outcome
    grid = np.linspace(vmin, vmax, n_grid)
    LO = np.full((n_grid, 3), np.nan); HI = np.full((n_grid, 3), np.nan); NA = np.zeros(n_grid, int)
    for g_, v in enumerate(grid):
        lo = np.ones(3); hi = np.zeros(3); n_ok = 0
        for j in alive:
            j = int(j)
            M2 = lps[j].with_data([('Br', i)], [v], [I.K_EPS * (rel * abs(v) + ab)])
            b = M2.bounds(kap_eff, pv[j])
            if b is None:
                continue
            n_ok += 1
            lo = np.minimum(lo, b[:, 0]); hi = np.maximum(hi, b[:, 1])
        NA[g_] = n_ok
        if n_ok:
            LO[g_], HI[g_] = lo, hi
        print(f'  Br {v:7.3f} mg/L (Br/Cl {1e3 * v / cl_i:5.2f} e-3): alive {n_ok:3d}  ' + '  '.join(
            f'{NAMES[k]} [{lo[n]:.2f}, {hi[n]:.2f}]' for n, k in enumerate(SRC)) + f'  {time.time() - t0:.0f}s', flush=True)
    out['grid'] = grid.tolist(); out['lo'] = LO.tolist(); out['hi'] = HI.tolist(); out['alive'] = NA.tolist()

    # ---- the probable answer: posterior of the shares given (Cl, Br) of the target, from the transport map
    S = P.sample(E, G, n_prior, rng, target=i)
    c = np.log(S['Cl'][:, i]); br = S['Br'][:, i]
    post = {}
    for n, k in enumerate(SRC):
        phi = S['share'][:, i, k]
        m = T.KRComponent(3).fit(np.c_[c, br], phi, rng)
        qs = np.zeros((n_grid, 3)); pmain = np.zeros(n_grid)
        fine = np.linspace(0.0, 1.0, 201)
        for g_, v in enumerate(grid):
            gr, cdf = m.posterior([np.log(cl_i), v], fine)
            cdf = np.maximum.accumulate(cdf)
            qs[g_] = [float(gr[min(np.searchsorted(cdf, p_), len(gr) - 1)]) for p_ in (0.05, 0.5, 0.95)]
            pmain[g_] = 1.0 - float(np.interp(0.5, gr, cdf))
        # reference from the samples themselves: draws whose (Cl, Br) fall near the grid point
        ref = np.full(n_grid, np.nan)
        for g_, v in enumerate(grid):
            near = (np.abs(c - np.log(cl_i)) < 0.25) & (np.abs(br - v) < 0.06 * max(v, 0.2))
            if near.sum() >= 40:
                ref[g_] = float(np.mean(phi[near] > 0.5))
        post[NAMES[k]] = dict(q05=qs[:, 0].tolist(), q50=qs[:, 1].tolist(), q95=qs[:, 2].tolist(),
                              p_main=pmain.tolist(), p_main_ref=ref.tolist())
        print(f'  posterior {NAMES[k]}: P(main) on the grid {np.round(pmain, 2).tolist()}')
        print(f'            reference        {np.round(ref, 2).tolist()}', flush=True)
    out['posterior'] = post
    out['seconds'] = time.time() - t0
    with open(os.path.join(HERE, 'res', f'verdict_map_{kind}_{seed}.json'), 'w') as f:
        json.dump(out, f)
    print(f'done in {out["seconds"]:.0f}s')


if __name__ == '__main__':
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 5, sys.argv[2] if len(sys.argv) > 2 else 'lib',
         int(sys.argv[3]) if len(sys.argv) > 3 else None)
