"""Ensemble of the hypothesis class with the adjoint fields of every sample (res/ens_adj.npz, not committed: it is
large and is reproduced by this script in a few minutes).  usage: python vg_ensemble.py [M] [workers] [seed] [name]"""
import os
import sys
import time
from multiprocessing import Pool

import numpy as np

import vg_core as V

H = V.H
HERE = os.path.dirname(os.path.abspath(__file__))
KEYS = H.RESP_KEYS + ('head', 'sal')


def _one(th):
    return V.member_adjoint(th)


def build(M, workers, seed, name):
    rng = np.random.default_rng(seed)
    ths = H.draw_theta(rng, M)
    t0 = time.time()
    with Pool(workers) as pool:
        out = pool.map(_one, ths, chunksize=4)
    ok = np.array([r['ok'] for r in out])
    E = {k: np.array([r[k] for r in out])[ok] for k in KEYS}
    E['toe02'] = np.array([r['toe02'] for r in out])[ok]
    E['g'] = np.array([r['g'] for r in out])[ok]
    for k in H.THETA_KEYS:
        E['th_' + k] = np.array([t[k] for t in ths])[ok]
    adj = max(r['adj_err'] for r in out); gmin = min(r['gmin'] for r in out)
    os.makedirs(os.path.join(HERE, 'res'), exist_ok=True)
    np.savez(os.path.join(HERE, 'res', name), **E)
    msg = (f'{M} members in {time.time() - t0:.0f}s; converged {int(ok.sum())}; largest error of the adjoint identity '
           f'{adj:.1e}; smallest value of an adjoint field {gmin:.1e}; toe02 quantiles '
           f'{np.quantile(E["toe02"], [0.05, 0.5, 0.95]).tolist()}')
    print(msg)
    with open(os.path.join(HERE, 'res', name.replace('.npz', '_log.txt')), 'w') as f:
        f.write(msg + '\n')


if __name__ == '__main__':
    M = int(sys.argv[1]) if len(sys.argv) > 1 else 640
    workers = int(sys.argv[2]) if len(sys.argv) > 2 else 4
    seed = int(sys.argv[3]) if len(sys.argv) > 3 else 2027
    name = sys.argv[4] if len(sys.argv) > 4 else 'ens_adj.npz'
    build(M, workers, seed, name)
