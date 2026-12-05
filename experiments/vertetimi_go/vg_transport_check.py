"""Check of the transport layer against cases with a known answer (res/transport_check.json):
  1. bivariate normal: EIG = -log(1 - rho^2) / 2;
  2. the nonlinear model of Koval, Herzog and Scheichl (2024, eq. 6.1; from Huan and Marzouk 2013):
        d = e^2 m^3 + m exp(-|0.2 - e|) + eta,   m ~ U(0, 1),  eta ~ N(0, 1e-4),
     EIG(e) by quadrature in (m, d);
  3. two outcomes at once (a pair of designs of the same model) against nested Monte Carlo."""
import json
import os
import time

import numpy as np
from scipy.special import logsumexp

import vg_transport as T

HERE = os.path.dirname(os.path.abspath(__file__))
SD = 1e-2


def g(e, m):
    return e ** 2 * m ** 3 + m * np.exp(-abs(0.2 - e))


def eig_quad(e, nm=4001, nd=6001):
    """EIG by quadrature: E log p(d|m) - E log p(d)."""
    m = (np.arange(nm) + 0.5) / nm
    mu = g(e, m)
    d = np.linspace(mu.min() - 6 * SD, mu.max() + 6 * SD, nd)
    logp = -0.5 * ((d[None, :] - mu[:, None]) / SD) ** 2 - np.log(SD * np.sqrt(2 * np.pi))     # nm x nd
    pd = np.exp(logp).mean(axis=0)
    hd = -np.trapezoid(pd * np.log(np.maximum(pd, 1e-300)), d)
    return float(hd - 0.5 * np.log(2 * np.pi * np.e * SD ** 2))


def eig_nmc(es, n, rng):
    """Nested Monte Carlo for several designs observed together (the prior samples are reused in the inner loop)."""
    m = rng.random(n)
    mu = np.array([g(e, m) for e in es]).T                                   # n x p
    d = mu + SD * rng.standard_normal(mu.shape)
    ll = -0.5 * np.sum(((d[:, None, :] - mu[None, :, :]) / SD) ** 2, axis=2)  # outer i, inner j
    return float(np.mean(np.diag(ll) - (logsumexp(ll, axis=1) - np.log(n))))


def main():
    rng = np.random.default_rng(7)
    out = {}
    t0 = time.time()
    # 1. bivariate normal
    rows = []
    for rho in (0.3, 0.6, 0.9, 0.99):
        z = rng.standard_normal((20000, 2)); d = z[:, 0]; phi = rho * z[:, 0] + np.sqrt(1 - rho ** 2) * z[:, 1]
        rows.append(dict(rho=rho, exact=float(-0.5 * np.log(1 - rho ** 2)), kr=T.eig_from_samples(d, phi, rng)))
    out['gauss'] = rows
    # 2. the nonlinear model, one design
    rows = []
    for e in np.linspace(0.0, 1.0, 11):
        m = rng.random(20000); d = g(e, m) + SD * rng.standard_normal(len(m))
        rows.append(dict(e=float(e), quad=eig_quad(e), kr=T.eig_from_samples(d, m, rng),
                         kr_small=T.eig_from_samples(d[:2000], m[:2000], rng)))
    out['nonlinear'] = rows
    # 3. two designs observed together
    rows = []
    for es in ((0.2, 1.0), (0.0, 0.5), (0.5, 1.0), (0.0, 0.1)):
        m = rng.random(20000); d = np.array([g(e, m) for e in es]).T + SD * rng.standard_normal((len(m), 2))
        rows.append(dict(e=list(es), nmc=eig_nmc(es, 4000, rng), kr=T.eig_from_samples(d, m, rng)))
    out['pairs'] = rows
    out['seconds'] = time.time() - t0
    with open(os.path.join(HERE, 'res', 'transport_check.json'), 'w') as f:
        json.dump(out, f, indent=1)
    for k in ('gauss', 'nonlinear', 'pairs'):
        for r in out[k]:
            print(k, {a: (round(b, 3) if isinstance(b, float) else b) for a, b in r.items()})
    print('seconds', round(out['seconds'], 1))


if __name__ == '__main__':
    main()
