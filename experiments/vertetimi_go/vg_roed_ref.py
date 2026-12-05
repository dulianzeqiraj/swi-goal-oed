"""VERTETIMI-GO, check of numerical test 5 with an independent estimator of the information.

The whole table of utilities of vg_roed.py (designs x hydraulic classes x questions) is recomputed with the
nearest-neighbour estimator of mutual information of Kraskov, Stoegbauer and Grassberger (2004) in place of the
transport map, on the same joint samples, and the max-min design is taken again.  The transport-map value is a lower
bound of the information; the nearest-neighbour value is consistent but not a bound.  The check answers one
question: does the choice of the design depend on the estimator?

usage: python vg_roed_ref.py [n per class] [workers]     ->  res/roed_ref.json   (needs res/roed.json)"""
import itertools
import json
import os
import sys
import time
from multiprocessing import Pool

import numpy as np
from scipy.stats import spearmanr

import vg_roed as RD
import vg_transport as T

HERE = os.path.dirname(os.path.abspath(__file__))
SAMP = None


def _init(samples):
    global SAMP
    SAMP = samples


def job(xi):
    out = []
    for s in SAMP:
        Dm = np.c_[s['uc'], s['uX'][:, list(xi)]] if len(xi) else s['uc'][:, None]
        out.append([RD.ksg(Dm, s['uphi'][:, k]) for k in range(len(RD.QN))])
    return xi, out


def main(n=3000, workers=2, seed=7):
    t0 = time.time()
    KR = json.load(open(os.path.join(HERE, 'res', 'roed.json')))
    assert KR['n'] == n, 'use the sample size of res/roed.json'
    samples, lab, sizes = RD.build_samples(n, seed)                 # the joint samples of vg_roed.py (same seed)
    rng = np.random.default_rng(seed + 2)
    for s in samples:                                               # normal scores, ties broken at random
        s['uc'] = T.gaussianise(s['c'], rng)
        s['uX'] = np.column_stack([T.gaussianise(s['X'][:, j], rng) for j in range(s['X'].shape[1])])
        s['uphi'] = np.column_stack([T.gaussianise(s['phi'][:, k], rng) for k in range(s['phi'].shape[1])])
    kr_gain = {tuple(d['design']): np.array(d['gain']) for d in KR['table']}
    kr_base = np.array(KR['base'])
    designs = [()] + sorted(kr_gain, key=lambda x: (len(x), x))
    tab = {}
    with Pool(workers, initializer=_init, initargs=(samples,)) as pool:
        for m, (xi, v) in enumerate(pool.imap_unordered(job, designs, chunksize=4)):
            tab[xi] = np.array(v)
            if (m + 1) % 40 == 0:
                print(f'  {m + 1}/{len(designs)} designs, {time.time() - t0:.0f}s', flush=True)
    base = tab[()]
    out = dict(n=n, classes=lab, questions=RD.QN, base=base.tolist())
    info_kr = np.array([kr_gain[xi] + kr_base for xi in designs[1:]])       # designs x classes x questions
    info_nn = np.array([tab[xi] for xi in designs[1:]])
    gain_kr = np.array([kr_gain[xi] for xi in designs[1:]]); gain_nn = info_nn - base
    out['gain'] = dict(n=int(gain_kr.size), kr_negative=int(np.sum(gain_kr < 0)), kr_min=float(gain_kr.min()),
                       nn_negative=int(np.sum(gain_nn < 0)), nn_min=float(gain_nn.min()))
    out['info'] = dict(n=int(info_kr.size), kr_below=int(np.sum(info_kr <= info_nn)),
                       mean_diff=float(np.mean(info_nn - info_kr)), max_diff=float(np.max(info_nn - info_kr)),
                       spearman=float(spearmanr(info_kr.ravel(), info_nn.ravel()).correlation))
    print('gains before the positive part:', out['gain'], flush=True)
    print(f'information values: {out["info"]["kr_below"]} of {out["info"]["n"]} transport-map values lie below the '
          f'nearest-neighbour value; mean difference {out["info"]["mean_diff"]:.3f} nats; rank correlation '
          f'{out["info"]["spearman"]:.3f}', flush=True)
    name = lambda xi: [list(RD.CANDS[i]) for i in xi]
    for key, rule in (('results', RD.utility), ('results_raw', lambda g: np.asarray(g, float).sum(axis=1))):
        # 'results': the utility of the note (positive parts); 'results_raw': the plain sum of the gains, for comparison
        for nb in sorted({len(x) for x in kr_gain}):
            ds = [xi for xi in designs[1:] if len(xi) == nb]
            U_nn = np.array([rule(tab[xi] - base) for xi in ds])              # designs x classes
            U_kr = np.array([rule(kr_gain[xi]) for xi in ds])
            w_nn, w_kr = U_nn.min(axis=1), U_kr.min(axis=1)
            i_nn, i_kr = int(np.argmax(w_nn)), int(np.argmax(w_kr))
            nominal = []
            for c_ in range(len(lab)):                                        # the design that is best for one assumed class
                j_kr, j_nn = int(np.argmax(U_kr[:, c_])), int(np.argmax(U_nn[:, c_]))
                nominal.append(dict(cls=lab[c_], design_kr=name(ds[j_kr]), worst_kr=float(w_kr[j_kr]), worst_nn=float(w_nn[j_kr]),
                                    design_nn=name(ds[j_nn]), nn_worst_nn=float(w_nn[j_nn]), nn_worst_kr=float(w_kr[j_nn])))
            out.setdefault(key, {})[nb] = dict(
                robust_nn=dict(design=name(ds[i_nn]), worst=float(w_nn[i_nn]), by_class=U_nn[i_nn].tolist(),
                               worst_kr=float(w_kr[i_nn]), rank_kr=int(1 + np.sum(w_kr > w_kr[i_nn]))),
                robust_kr=dict(design=name(ds[i_kr]), worst=float(w_kr[i_kr]), worst_nn=float(w_nn[i_kr]),
                               by_class_nn=U_nn[i_kr].tolist(), rank_nn=int(1 + np.sum(w_nn > w_nn[i_kr]))),
                same=bool(i_nn == i_kr), n_designs=len(ds), nominal=nominal,
                spearman_worst=float(spearmanr(w_nn, w_kr).correlation),
                spearman_all=float(spearmanr(U_nn.ravel(), U_kr.ravel()).correlation),
                top_nn=[dict(design=name(ds[j]), worst=float(w_nn[j]), worst_kr=float(w_kr[j])) for j in np.argsort(-w_nn)[:8]],
                top_kr=[dict(design=name(ds[j]), worst=float(w_kr[j]), worst_nn=float(w_nn[j])) for j in np.argsort(-w_kr)[:8]])
            r = out[key][nb]
            print(f'[{key}] N_b = {nb}: nearest-neighbour robust design {r["robust_nn"]["design"]} worst '
                  f'{r["robust_nn"]["worst"]:.3f} (rank {r["robust_nn"]["rank_kr"]} of {len(ds)} by the transport map) | '
                  f'transport-map robust design {r["robust_kr"]["design"]}: worst {r["robust_kr"]["worst_nn"]:.3f} by nearest '
                  f'neighbours, rank {r["robust_kr"]["rank_nn"]} | rank correlation of the worst-class utilities '
                  f'{r["spearman_worst"]:.3f}', flush=True)
            for t in r['top_nn'][:5]:
                print(f'    {t["design"]}: nearest neighbours {t["worst"]:.3f}, transport map {t["worst_kr"]:.3f}')
            for t in nominal:
                print(f'    nominal [{t["cls"]}]: map {t["design_kr"]} worst {t["worst_kr"]:.3f} (nn {t["worst_nn"]:.3f}) | '
                      f'nn {t["design_nn"]} worst {t["nn_worst_nn"]:.3f} (map {t["nn_worst_kr"]:.3f})')
    out['table_nn'] = [dict(design=list(xi), gain=(tab[xi] - base).tolist()) for xi in designs[1:]]
    out['seconds'] = time.time() - t0
    with open(os.path.join(HERE, 'res', 'roed_ref.json'), 'w') as f:
        json.dump(out, f)
    print(f'done in {out["seconds"]:.0f}s')


if __name__ == '__main__':
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 3000, int(sys.argv[2]) if len(sys.argv) > 2 else 2)
