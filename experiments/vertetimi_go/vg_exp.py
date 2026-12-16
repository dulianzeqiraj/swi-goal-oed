"""VERTETIMI-GO, numerical test 1: are the statements valid when the PLACES of the sources are unknown, and
what does the freedom of place cost?

Two classes on the same ensemble and with the same rules:
  library class  (HIPOTEZA-GO)   the sources sit in the zones of the library
  measure class  (VERTETIMI-GO)  every source is a free nonnegative measure on its support
Truths: fresh simulations (not in the ensemble) with the sources either in the zones of the library ('lib') or in
zones drawn anywhere ('off').  Scenarios A, B, C of hip_infer.  For every target sample (the wells of scenario A)
and source: the union interval of the share, coverage of the truth and the verdicts 'main' / 'not main'.

usage: python vg_exp.py [n_truth per kind] [workers] [n_full]      ->  res/vertetimi.json"""
import json
import os
import sys
import time
from multiprocessing import Pool

import numpy as np

import vg_core as V
import vg_infer as NF

H, I = V.H, V.I
HERE = os.path.dirname(os.path.abspath(__file__))
SCENS = ['A  chloride at 4 wells', 'B  chloride at all wells', 'C  + Br, d18O, tritium']
E = G = None


def _init():
    global E, G
    E, G = NF.load_ensemble()


def attribute_library(truth, sc, kap_res, rng, members=None, n_min=I.N_MIN, cut=2.5, kap=None):
    """The union of HIPOTEZA-GO (library with all six sources) for the target pairs, complete on both sides."""
    members = np.arange(len(E['head'])) if members is None else members
    iv = I.intervals(truth, False)
    if kap is None:
        kap = I.kappa_all(E, truth, sc, iv, I.L6, members, cut)
    kmin = float(kap.min())
    lo = np.full((V.NS, 6), np.nan); hi = np.full((V.NS, 6), np.nan)
    out = dict(kappa_min=kmin, falsified=bool(kmin > kap_res), n_nroy=0, lo=lo, hi=hi, kappa_eff=float('nan'))
    if kmin > kap_res:
        return out
    ks = np.sort(kap)
    kap_eff = float(min(max(kap_res, ks[min(n_min, len(ks)) - 1]), max(cut, kap_res)))
    nroy = members[kap <= kap_eff]
    out['n_nroy'] = int(len(nroy)); out['kappa_eff'] = kap_eff
    y, eps = I.data_of(truth, sc)
    F, lo_u, hi_u = I.fixed_part(iv, I.L6)
    sal = [int(i) for i in NF.TARGETS if truth['obs']['Cl'][i] > 100.0 and i in sc['cl']]
    pairs = [(i, k) for i in sal for k in NF.SRCS]
    run_lo = {p: 1.0 for p in pairs}; run_hi = {p: 0.0 for p in pairs}
    n_ok = 0
    for j in nroy:
        A, _, Gm = I.rows(E, j, sc)
        b = I.member_bounds(A, y, eps, kap_eff, F, lo_u, hi_u, Gm, pairs)
        if b is None:
            continue
        n_ok += 1
        for p, (l_, h_) in zip(pairs, b):
            if Gm[p[0], p[1]] <= 0.0:
                l_, h_ = 0.0, 0.0
            run_lo[p] = min(run_lo[p], l_); run_hi[p] = max(run_hi[p], h_)
    if n_ok:
        for p in pairs:
            lo[p], hi[p] = run_lo[p], run_hi[p]
    out['pairs'] = pairs; out['n_ok'] = n_ok
    return out


def loo_truth(rng):
    M = len(E['head'])
    j0 = int(rng.integers(M))
    tr = NF.draw_truth_geo(NF.member_R(E, G, j0), rng, NF.LIB_ZONES)
    return j0, tr, np.delete(np.arange(M), j0)


def job_calib(a):
    """Leave one member out: the smallest kappa of the others, in both classes (truths with the library zones)."""
    name, seed, trials = a
    rng = np.random.default_rng(seed); sc = I.SCEN[name]; out = []
    for _ in range(trials):
        j0, tr, others = loo_truth(rng)
        kl = I.kappa_all(E, tr, sc, I.intervals(tr, False), I.L6, others)
        km, _ = NF.kappa_all_measure(E, G, tr, sc, others, keep=-1.0)
        out.append((float(kl.min()), float(km.min())))
    return name, out


def miss(lo, hi, truth, pairs):
    m = 0.0
    for (i, k) in pairs:
        if np.isnan(lo[i, k]):
            continue
        s = truth['share'][i, k]
        m = max(m, lo[i, k] - s, s - hi[i, k])
    return float(m)


def job_margin(a):
    """Leave one member out: the largest amount by which a true share falls outside the union (0 when inside)."""
    name, seed, trials, kres = a
    rng = np.random.default_rng(seed); sc = I.SCEN[name]; out = []
    for _ in range(trials):
        j0, tr, others = loo_truth(rng)
        al = attribute_library(tr, sc, kres['lib'], rng, members=others)
        am = NF.attribute_measure(E, G, tr, sc, kres['meas'], rng, members=others)
        out.append((None if al['falsified'] else miss(al['lo'], al['hi'], tr, al['pairs']),
                    None if am['falsified'] else miss(am['lo'], am['hi'], tr, am['pairs'])))
    return name, out


def fresh_member(rng):
    while True:
        th = H.draw_theta(rng, 1)[0]
        R = V.member_adjoint(th)
        if R['ok']:
            return th, R


def pack(a, truth):
    """The numbers of the target pairs of one attribution."""
    if a['falsified'] or a.get('n_ok', 0) == 0:
        return dict(falsified=True, kappa_min=a['kappa_min'], n_nroy=0, pairs=[])
    rows = []
    for (i, k) in a['pairs']:
        if np.isnan(a['lo'][i, k]):
            continue
        rows.append([int(i), int(k), float(a['lo'][i, k]), float(a['hi'][i, k]), float(truth['share'][i, k]),
                     bool(a['exact'][i, k]) if 'exact' in a else True])
    return dict(falsified=False, kappa_min=a['kappa_min'], kappa_eff=a['kappa_eff'], n_nroy=a['n_nroy'], pairs=rows)


def job_truth(a):
    n, kind, seed, kres, full = a
    rng = np.random.default_rng(seed)
    t0 = time.time()
    th, R = fresh_member(rng)
    zones = NF.LIB_ZONES if kind == 'lib' else NF.random_zones(rng)
    tr = NF.draw_truth_geo(R, rng, zones)
    res = dict(n=n, kind=kind, S=tr['S'].tolist(), toe02=R['toe02'], cl=tr['true']['Cl'].tolist(),
               zones={k: list(map(float, v)) for k, v in zones.items()}, scen={})
    for name in SCENS:
        sc = I.SCEN[name]
        al = attribute_library(tr, sc, kres[name]['lib'], rng)
        am = NF.attribute_measure(E, G, tr, sc, kres[name]['meas'], rng, full=bool(full and name != SCENS[1]))
        res['scen'][name] = dict(lib=pack(al, tr), meas=pack(am, tr))
    res['seconds'] = time.time() - t0
    return res


def summarise(rows, delta):
    """Tables of E1 (verdicts and coverage) by kind, scenario and class."""
    out = {}
    for kind in ('lib', 'off'):
        for name in SCENS:
            for cls in ('lib', 'meas'):
                d = delta[name][cls]
                tot = dict(truths=0, falsified=0, n=0, cov=0, cov_raw=0, main=0, notmain=0, wrong_main=0, wrong_not=0,
                           truth_with_wrong=0, width=0.0)
                for r in rows:
                    if r['kind'] != kind:
                        continue
                    p = r['scen'][name][cls]
                    tot['truths'] += 1
                    if p['falsified']:
                        tot['falsified'] += 1
                        continue
                    wrong = 0
                    for (i, k, lo, hi, s, ex) in p['pairs']:
                        l_, h_ = max(lo - d, 0.0), min(hi + d, 1.0)
                        tot['n'] += 1
                        tot['cov'] += int(l_ - 1e-9 <= s <= h_ + 1e-9)
                        tot['cov_raw'] += int(lo - 1e-9 <= s <= hi + 1e-9)
                        tot['width'] += h_ - l_
                        if l_ > 0.5:
                            tot['main'] += 1; tot['wrong_main'] += int(s <= 0.5); wrong += int(s <= 0.5)
                        if h_ < 0.5:
                            tot['notmain'] += 1; tot['wrong_not'] += int(s >= 0.5); wrong += int(s >= 0.5)
                    tot['truth_with_wrong'] += int(wrong > 0)
                out[f'{kind}|{name}|{cls}'] = tot
    return out


def main(n_truth=40, workers=4, n_full=10):
    t0 = time.time()
    out = {}
    with Pool(workers, initializer=_init) as pool:
        # 1. tolerance factor of both classes
        jobs = [(name, 100 + 17 * b + 1000 * s, 5) for s, name in enumerate(SCENS) for b in range(6)]
        ks = {name: [] for name in SCENS}
        for name, k in pool.imap_unordered(job_calib, jobs):
            ks[name] += k
        kres = {name: dict(lib=float(max(1.0, np.quantile([v[0] for v in ks[name]], 0.9))),
                           meas=float(max(1.0, np.quantile([v[1] for v in ks[name]], 0.9)))) for name in SCENS}
        out['kappa_loo'] = ks; out['kappa_res'] = kres
        print('kappa_res', json.dumps(kres), f'{time.time() - t0:.0f}s', flush=True)
        # 2. margin of the union
        jobs = [(name, 500 + 13 * b + 1000 * s, 3, kres[name]) for s, name in enumerate(SCENS) for b in range(6)]
        ms = {name: [] for name in SCENS}
        for name, m in pool.imap_unordered(job_margin, jobs):
            ms[name] += m
        delta = {}
        for name in SCENS:
            vl = [v[0] for v in ms[name] if v[0] is not None]; vm = [v[1] for v in ms[name] if v[1] is not None]
            delta[name] = dict(lib=float(np.quantile(vl, 0.95)) if vl else 0.0,
                               meas=float(np.quantile(vm, 0.95)) if vm else 0.0)
        out['miss_loo'] = ms; out['delta'] = delta
        print('delta', json.dumps(delta), f'{time.time() - t0:.0f}s', flush=True)
        # 3. the truths
        jobs = [(n, kind, 9000 + 7 * n + (0 if kind == 'lib' else 50000), kres, kind == 'lib' and n < n_full)
                for n in range(n_truth) for kind in ('lib', 'off')]
        rows = []
        for r in pool.imap_unordered(job_truth, jobs):
            rows.append(r)
            if len(rows) % 8 == 0:
                print(f'  {len(rows)}/{len(jobs)} truths, {time.time() - t0:.0f}s', flush=True)
    rows.sort(key=lambda r: (r['kind'], r['n']))
    out['truths'] = rows
    out['summary'] = summarise(rows, delta)
    out['seconds'] = time.time() - t0
    out['M'] = int(len(np.load(os.path.join(HERE, 'res', 'ens_adj.npz'))['toe02']))
    with open(os.path.join(HERE, 'res', 'vertetimi.json'), 'w') as f:
        json.dump(out, f)
    for k, v in out['summary'].items():
        print(k, v)
    print(f'done in {out["seconds"]:.0f}s')


if __name__ == '__main__':
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 40, int(sys.argv[2]) if len(sys.argv) > 2 else 4,
         int(sys.argv[3]) if len(sys.argv) > 3 else 10)
