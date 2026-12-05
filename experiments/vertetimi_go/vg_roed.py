"""VERTETIMI-GO, numerical test 5: robust (max-min) design of the next analyses, with a transport-map utility.

Setting.  A well is saline (its chloride is known).  Which N_b further analyses, of this well or of its neighbours,
tell the most about WHERE its chloride comes from?
  question     phi_k = share of the chloride of the target sample that comes from source k (sea, AN, RS, DB)
  utility      U(xi, theta) = sum_k [ I(c, d_xi ; phi_k | theta) - I(c ; phi_k | theta) ]_+     (nats)
               c: chloride of the target, d_xi: the outcomes of the analyses of the design xi; the information is the
               transport-map estimate of vg_transport (last component of a Knothe-Rosenblatt map; a lower bound).
               The positive part is taken because the map that ignores d_xi is admissible for the pair (c, d_xi):
               the larger of the two estimates is still a lower bound of I(c, d_xi ; phi_k)
  uncertain    theta = hydraulic class of the aquifer (intrusion length x lagoon), which is not inferred
  design       max over xi with exactly N_b analyses of  min over theta of U(xi, theta)
               (Problem 1 of Chowdhary, Attia and Alexanderian 2025), solved by their stochastic policy with a
               conditional Bernoulli model and checked by enumeration.

usage: python vg_roed.py [n per class] [workers] [N_b max]     ->  res/roed.json
       python vg_roed.py post                                  designs again from the stored table of res/roed.json"""
import itertools
import json
import os
import sys
import time
from multiprocessing import Pool

import numpy as np
from scipy.spatial import cKDTree
from scipy.special import digamma

import vg_design as D
import vg_infer as NF
import vg_prior as P
import vg_transport as T

HERE = os.path.dirname(os.path.abspath(__file__))
TARGET = 5                                              # deep screen of the well at x = 2500 m: within reach of
#                                                         the seawater wedge in some hydraulic classes only
CANDS = [('Br', 5), ('d18O', 5), ('H3', 5), ('Cl', 4), ('Br', 4), ('d18O', 4), ('H3', 4), ('Cl', 3), ('Br', 3),
         ('d18O', 3), ('Cl', 7), ('Br', 7), ('d18O', 7), ('Cl', 2), ('Cl', 6)]
QN = ('SEA', 'AN', 'RS', 'DB')                          # sea = modern seawater + lagoon water
DEG = {1: 3, 2: 3, 3: 2, 4: 2}                          # polynomial degree of the map by the number of data
SAMP = None


def build_samples(n, seed):
    E, G = NF.load_ensemble()
    cls, lab = P.classes_of(E)
    rng = np.random.default_rng(seed)
    out = []
    for c in range(len(lab)):
        S = P.sample(E, G, n, rng, members=np.flatnonzero(cls == c), target=TARGET)
        X = np.column_stack([S[t][:, i] for (t, i) in CANDS])
        sh = S['share'][:, TARGET, :]
        out.append(dict(c=np.log(S['Cl'][:, TARGET]), X=X, phi=np.c_[sh[:, 0] + sh[:, 1], sh[:, 3], sh[:, 4], sh[:, 5]]))
    return out, lab, np.bincount(cls).tolist()


def eig_split(Dm, phi, degree, seed=0):
    """Information about phi from the columns of Dm: map fitted on the first half, evaluated on the second half."""
    n = len(phi); h = n // 2
    m = T.KRComponent(degree).fit(Dm[:h], phi[:h], np.random.default_rng(seed))
    return m.eig(Dm[h:], phi[h:])


def _init(samples):
    global SAMP
    SAMP = samples


def job_base(c):
    s = SAMP[c]
    return c, [eig_split(s['c'][:, None], s['phi'][:, k], DEG[1]) for k in range(len(QN))]


def job_design(a):
    """Information of one design in every class and for every question (before subtracting the base)."""
    xi = a
    out = []
    for s in SAMP:
        Dm = np.c_[s['c'], s['X'][:, list(xi)]]
        out.append([eig_split(Dm, s['phi'][:, k], DEG[Dm.shape[1]]) for k in range(len(QN))])
    return xi, out


def ksg(x, y, k=5):
    """Mutual information of (x, y) by the nearest-neighbour estimator of Kraskov, Stoegbauer and Grassberger (2004),
    algorithm 1, maximum norm.  Used as an independent reference for the transport-map estimate."""
    x = np.asarray(x, float).reshape(len(y), -1); y = np.asarray(y, float).reshape(len(y), -1)
    z = np.c_[x, y]; n = len(z)
    d = cKDTree(z).query(z, k + 1, p=np.inf)[0][:, -1] - 1e-12
    nx = cKDTree(x).query_ball_point(x, d, p=np.inf, return_length=True) - 1
    ny = cKDTree(y).query_ball_point(y, d, p=np.inf, return_length=True) - 1
    return float(digamma(k) + digamma(n) - np.mean(digamma(nx + 1) + digamma(ny + 1)))


def reference_check(samples, designs, rng):
    """Transport-map information against the nearest-neighbour estimate, pooled over the classes, for a few designs
    (all variables are sent to normal scores first, ties broken at random, which leaves the information unchanged)."""
    c = np.concatenate([s['c'] for s in samples]); X = np.vstack([s['X'] for s in samples])
    phi = np.vstack([s['phi'] for s in samples])
    perm = rng.permutation(len(c)); c, X, phi = c[perm], X[perm], phi[perm]
    out = []
    for xi in designs:
        Dm = np.c_[c, X[:, list(xi)]] if len(xi) else c[:, None]
        U = np.column_stack([T.gaussianise(Dm[:, j], rng) for j in range(Dm.shape[1])])
        for k in range(len(QN)):
            kr = eig_split(Dm, phi[:, k], DEG[Dm.shape[1]])
            ref = ksg(U, T.gaussianise(phi[:, k], rng))
            out.append(dict(design=[list(CANDS[i]) for i in xi], question=QN[k], kr=kr, ksg=ref))
            print(f'  reference  {[CANDS[i] for i in xi]} {QN[k]}: transport {kr:.3f}, nearest neighbours {ref:.3f}',
                  flush=True)
    return out


def utility(gain):
    """Utility of a design in every class from its table of gains (classes x questions): sum of the positive parts."""
    return np.clip(np.asarray(gain, float), 0.0, None).sum(axis=1)


def design_results(table, lab, nc, nb_max):
    """Max-min, average-optimal and nominal designs by enumeration, and the stochastic policy, for N_b = 1..nb_max.
    table: design (tuple of candidate indices) -> gains (classes x questions)."""
    nth = len(lab)
    Ut = {xi: utility(g) for xi, g in table.items()}

    def U(xi, th):
        return float(Ut[tuple(sorted(xi))][th])

    res = {}
    for nb in range(1, nb_max + 1):
        ds = sorted(xi for xi in table if len(xi) == nb)
        Um = np.array([Ut[xi] for xi in ds])                                      # designs x classes
        worst = Um.min(axis=1); mean = Um.mean(axis=1)
        i_rob = int(np.argmax(worst)); i_bay = int(np.argmax(mean))
        nominal = []
        for th in range(nth):
            i_n = int(np.argmax(Um[:, th]))
            nominal.append(dict(cls=lab[th], design=[list(CANDS[i]) for i in ds[i_n]], own=float(Um[i_n, th]),
                                worst=float(worst[i_n]), worst_class=lab[int(np.argmin(Um[i_n]))]))
        # the stochastic policy of the paper, on the same utility (counting the distinct evaluations it asks for)
        runs = []
        for rep in range(5):
            asked = set()

            def Uc(xi, th, asked=asked):
                asked.add((tuple(sorted(xi)), th)); return U(xi, th)
            r = D.robust_policy_u(Uc, nc, nth, nb, np.random.default_rng(100 + rep))
            runs.append(dict(design=[list(CANDS[i]) for i in r['design']], value=r['value'], evaluations=len(asked),
                             theta=r['theta'], hist=r['hist']))
        res[nb] = dict(robust=dict(design=[list(CANDS[i]) for i in ds[i_rob]], worst=float(worst[i_rob]),
                                   mean=float(mean[i_rob]), by_class=Um[i_rob].tolist()),
                       bayes=dict(design=[list(CANDS[i]) for i in ds[i_bay]], worst=float(worst[i_bay]),
                                  mean=float(mean[i_bay]), by_class=Um[i_bay].tolist()),
                       nominal=nominal, n_designs=len(ds), n_pairs=len(ds) * nth, policy=runs,
                       top=[dict(design=[list(CANDS[i]) for i in ds[j]], worst=float(worst[j]), mean=float(mean[j]))
                            for j in np.argsort(-worst)[:8]])
        print(f'N_b = {nb}: robust {res[nb]["robust"]["design"]} worst {worst[i_rob]:.3f} | average-optimal '
              f'{res[nb]["bayes"]["design"]} worst {worst[i_bay]:.3f}', flush=True)
        for nm in nominal:
            print(f'    nominal for [{nm["cls"]}]: {nm["design"]} own {nm["own"]:.3f}, worst {nm["worst"]:.3f}')
        for r in runs:
            print(f'    policy: {r["design"]} value {r["value"]:.3f} with {r["evaluations"]} of {len(ds) * nth} '
                  f'evaluations')
    return res


def post():
    """Designs again from the stored table (no new fit of the maps)."""
    path = os.path.join(HERE, 'res', 'roed.json')
    out = json.load(open(path))
    table = {tuple(d['design']): np.array(d['gain']) for d in out['table']}
    nb_max = max(len(xi) for xi in table)
    out['results'] = design_results(table, out['classes'], len(out['cands']), nb_max)
    with open(path, 'w') as f:
        json.dump(out, f)
    print('rewritten', path)


def main(n=4000, workers=3, nb_max=2, seed=7):
    t0 = time.time()
    samples, lab, sizes = build_samples(n, seed)
    print(f'samples: {len(samples)} classes x {n}, {time.time() - t0:.0f}s', flush=True)
    nc, nth = len(CANDS), len(samples)
    out = dict(cands=[list(c) for c in CANDS], classes=lab, class_sizes=sizes, n=n, target=TARGET, questions=QN)
    table = {}
    with Pool(workers, initializer=_init, initargs=(samples,)) as pool:
        base = np.zeros((nth, len(QN)))
        for c, b in pool.imap_unordered(job_base, range(nth)):
            base[c] = b
        out['base'] = base.tolist()
        print('information from the chloride of the target alone, by class and question:\n', np.round(base, 3), flush=True)
        designs = [xi for nb in range(1, nb_max + 1) for xi in itertools.combinations(range(nc), nb)]
        for n_done, (xi, v) in enumerate(pool.imap_unordered(job_design, designs, chunksize=2)):
            table[xi] = np.array(v) - base
            if (n_done + 1) % 40 == 0:
                print(f'  {n_done + 1}/{len(designs)} designs, {time.time() - t0:.0f}s', flush=True)
    out['table'] = [dict(design=list(xi), gain=table[xi].tolist()) for xi in designs]
    out['results'] = design_results(table, lab, nc, nb_max)
    rng = np.random.default_rng(seed + 1)
    best2 = tuple(sorted(CANDS.index(tuple(c)) for c in out['results'][min(2, nb_max)]['robust']['design']))
    out['reference'] = reference_check(samples, [(), (0,), (1,), best2], rng)
    out['seconds'] = time.time() - t0
    with open(os.path.join(HERE, 'res', 'roed.json'), 'w') as f:
        json.dump(out, f)
    print(f'done in {out["seconds"]:.0f}s')


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'post':
        post()
    else:
        main(int(sys.argv[1]) if len(sys.argv) > 1 else 4000, int(sys.argv[2]) if len(sys.argv) > 2 else 3,
             int(sys.argv[3]) if len(sys.argv) > 3 else 2)
