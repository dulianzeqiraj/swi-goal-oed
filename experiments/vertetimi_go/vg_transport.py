"""VERTETIMI-GO, transport layer: the last component of a Knothe-Rosenblatt map from samples.

For a pair (d, phi) -- d the outcome of a candidate measurement (or of several), phi the question (a chloride share)
-- the lower-triangular Knothe-Rosenblatt map S(d, phi) = (S_d(d), S_phi(d, phi)) that sends the joint law to a standard
normal exposes the conditional law of the question given the data:
    pi(phi | d) = rho(S_phi(d, phi)) * d S_phi / d phi          (Koval, Herzog and Scheichl 2024, eqs 3.5-3.8)
Only S_phi is needed for the expected information gain about phi and for the posterior of phi.  Koval et al. build the
map from the unnormalised density with tensor trains; here the joint law is available through samples (ensemble
members and source fields), so the component is fitted to samples by maximum likelihood, in the family
    S(d, phi) = a(d) + sum_j b_j(d) B_j(phi),     b_j(d) = softplus(beta_j . psi(d)) >= 0,   B_j increasing,
which is increasing in phi by construction (a monotone triangular map).  The margins are first sent to standard
normals by their ranks (a diagonal map), so the fitted map only has to carry the dependence.

    EIG(d -> phi) = E[ log pi(phi | d) - log pi(phi) ]  ~  mean( -S^2/2 + log dS/dphi + u_phi^2/2 )   on held-out pairs.
For any map of the family the right-hand side is, in expectation, a LOWER bound of the expected information gain
(the variational bound of Barber and Agakov), so the estimate is conservative."""
import itertools

import numpy as np
from scipy.optimize import minimize
from scipy.special import expit, ndtr, ndtri

CENTRES = np.linspace(-2.8, 2.8, 15)
BW = 0.4


def gaussianise(x, rng=None, ref=None):
    """Rank transform to a standard normal (ties broken at random).  With ref (sorted reference sample) the map of
    the reference is applied to new points (linear interpolation of the ranks)."""
    x = np.asarray(x, float)
    if ref is not None:
        n = len(ref)
        r = np.interp(x, ref, (np.arange(n) + 0.5) / n, left=0.5 / n, right=1 - 0.5 / n)
        return ndtri(r)
    rng = np.random.default_rng(0) if rng is None else rng
    order = np.lexsort((rng.random(len(x)), x))
    r = np.empty(len(x)); r[order] = (np.arange(len(x)) + 0.5) / len(x)
    return ndtri(r)


def features(U, degree=5):
    """Polynomial features of the (gaussianised) data: all monomials of total degree <= degree, damped far out."""
    U = np.atleast_2d(U)
    Uc = np.clip(U, -3.5, 3.5)
    n, p = Uc.shape
    cols = [np.ones(n)]
    for deg in range(1, degree + 1):
        for comb in itertools.combinations_with_replacement(range(p), deg):
            c = np.ones(n)
            for j in comb:
                c = c * Uc[:, j]
            cols.append(c / np.sqrt(float(np.prod(np.arange(1, deg + 1)))))
    return np.array(cols).T


def basis(u):
    """Increasing functions of the question: the identity and sigmoid steps; and their derivatives."""
    z = (u[:, None] - CENTRES[None, :]) / BW
    B = np.c_[u, ndtr(z)]
    dB = np.c_[np.ones(len(u)), np.exp(-0.5 * z ** 2) / (np.sqrt(2 * np.pi) * BW)]
    return B, dB


def softplus(x):
    return np.logaddexp(0.0, x)


class KRComponent:
    """S(d, phi): the last component of the Knothe-Rosenblatt map, fitted to samples."""

    def __init__(self, degree=5, ridge=1e-3):
        self.degree, self.ridge = degree, ridge

    def _unpack(self, w, P, J):
        return w[:P], w[P:].reshape(J, P)

    def _eval(self, w, Psi, B, dB):
        P = Psi.shape[1]; J = B.shape[1]
        al, be = self._unpack(w, P, J)
        Z = Psi @ be.T                               # n x J
        b = softplus(Z) + 1e-6
        S = Psi @ al + np.sum(b * B, axis=1)
        dS = np.sum(b * dB, axis=1)
        return S, dS, Z, b

    def _loss(self, w, Psi, B, dB):
        n = len(Psi)
        S, dS, Z, b = self._eval(w, Psi, B, dB)
        f = np.mean(0.5 * S ** 2 - np.log(dS)) + 0.5 * self.ridge * np.sum(w ** 2)
        gal = Psi.T @ S / n
        sg = expit(Z)
        Wm = (S[:, None] * B - dB / dS[:, None]) * sg
        gbe = (Wm.T @ Psi) / n
        return f, np.r_[gal, gbe.ravel()] + self.ridge * w

    def fit(self, D, phi, rng=None):
        """D: n x p outcomes, phi: n values of the question."""
        rng = np.random.default_rng(1) if rng is None else rng
        D = np.asarray(D, float).reshape(len(phi), -1)
        self.ref_d = [np.sort(D[:, j]) for j in range(D.shape[1])]
        self.ref_p = np.sort(phi)
        Ud = np.column_stack([gaussianise(D[:, j], rng) for j in range(D.shape[1])])
        up = gaussianise(phi, rng)
        Psi = features(Ud, self.degree); B, dB = basis(up)
        P, J = Psi.shape[1], B.shape[1]
        w0 = np.zeros(P + J * P)
        w0[P] = 0.5413                                # softplus(0.5413) = 1: start at the identity S = u_phi
        w0[P + P::P] = -4.0
        r = minimize(self._loss, w0, args=(Psi, B, dB), jac=True, method='L-BFGS-B', options=dict(maxiter=400))
        self.w, self.P, self.J = r.x, P, J
        return self

    def _terms(self, D, phi, rng=None, gauss=None):
        D = np.asarray(D, float).reshape(len(phi), -1)
        if gauss is None:
            Ud = np.column_stack([gaussianise(D[:, j], ref=self.ref_d[j]) for j in range(D.shape[1])])
            up = gaussianise(phi, ref=self.ref_p)
        else:
            Ud, up = gauss
        Psi = features(Ud, self.degree); B, dB = basis(up)
        S, dS, _, _ = self._eval(self.w, Psi, B, dB)
        return S, dS, up

    def eig(self, D, phi):
        """Expected information gain about phi from d, in nats, on the pairs given (use held-out pairs)."""
        S, dS, up = self._terms(D, phi)
        return float(np.mean(-0.5 * S ** 2 + np.log(dS) + 0.5 * up ** 2))

    def posterior(self, d_obs, grid=None):
        """Density of the question given an observed outcome, on a grid of values of the question (original units)."""
        d_obs = np.atleast_1d(np.asarray(d_obs, float))
        ref = self.ref_p
        if grid is None:
            grid = np.quantile(ref, np.linspace(0.002, 0.998, 400))
        up = gaussianise(grid, ref=ref)
        Ud = np.tile([float(gaussianise(np.array([d_obs[j]]), ref=self.ref_d[j])[0]) for j in range(len(d_obs))],
                     (len(grid), 1))
        Psi = features(Ud, self.degree); B, dB = basis(up)
        S, dS, _, _ = self._eval(self.w, Psi, B, dB)
        cdf = ndtr(S)                                  # conditional distribution function of the question
        return grid, cdf


def eig_from_samples(D, phi, rng, degree=5, folds=2):
    """Cross-fitted estimate of the expected information gain about phi from d (mean over the folds)."""
    n = len(phi)
    D = np.asarray(D, float).reshape(n, -1)
    perm = rng.permutation(n); out = []
    for f in range(folds):
        te = perm[f::folds]; tr = np.setdiff1d(perm, te)
        m = KRComponent(degree).fit(D[tr], phi[tr], rng)
        out.append(m.eig(D[te], phi[te]))
    return float(np.mean(out))
