"""MBETJA-GO: the residual of the PDE is the certificate of a neural-surrogate calibration.

Synthetic confined coastal aquifer (non-dimensional, 1-D):
    -(T(x; theta) h'(x))' = R - Q delta(x - x_p),   h(0) = h_in (inland),  h(1) = 0 (sea),
    log T(x; theta) = sum_i theta_i s_i phi_i(x),   theta ~ N(0, I_d).
Truth = P1 finite elements on N elements. Surrogate = PCA + multilayer perceptron (numpy, trained with Adam).

Certificate (Proposition 1): for any surrogate u~ that satisfies the Dirichlet data, the residual r = b - A(theta) u~
and any functional c,  |c^T (u - u~)| <= sqrt(r^T P^-1 r) sqrt(c^T P^-1 c) / gamma(theta),
with P = A(theta_a) at an anchor theta_a and gamma(theta) = min_e T_e(theta) / T_e(theta_a).
No solve with A(theta) is needed: P is factorised once.
"""
import numpy as np
from scipy.linalg import solve_banded, cholesky_banded, cho_solve_banded

# ------------------------------------------------------------------ model
N = 200; n = N - 1; hgrid = 1.0 / N
X = np.linspace(0, 1, N + 1); XM = 0.5 * (X[:-1] + X[1:])           # nodes, element midpoints
D = 8
S = np.array([0.55] + [0.75 / k for k in range(1, D)])               # prior scales of the modes
PHI = np.vstack([np.ones(N)] + [np.sqrt(2) * np.cos(k * np.pi * XM) for k in range(1, D)])   # D x N
H_IN, R, Q, XP = 1.0, 1.2, 0.9, 0.80                                 # inland head, recharge, pumping, pumping-well position
IP = int(round(XP * N)) - 1                                           # interior index of the pumping node
XOBS = np.array([0.10, 0.25, 0.40, 0.55, 0.70, 0.95]); IOBS = np.round(XOBS * N).astype(int) - 1
XW = 0.88; IW = int(round(XW * N)) - 1                                # coastal supply well (goal)
SIGMA = 0.02                                                          # observation noise


def logT(theta):
    return (np.atleast_2d(theta) * S) @ PHI                           # (m, N)


def rhs():
    b = np.full(n, R * hgrid); b[IP] -= Q
    return b


B0 = rhs()


def bands(T):
    """Banded (3 x n) stiffness of the interior unknowns for element transmissivities T (length N)."""
    ab = np.zeros((3, n)); dg = (T[:-1] + T[1:]) / hgrid; off = -T[1:-1] / hgrid
    ab[1] = dg; ab[0, 1:] = off; ab[2, :-1] = off
    return ab


def load(T):
    b = B0.copy(); b[0] += T[0] / hgrid * H_IN                         # lift of the inland Dirichlet value
    return b


def solve(theta):
    T = np.exp(logT(theta)[0]); return solve_banded((1, 1), bands(T), load(T))


def matvec(ab, u):
    y = ab[1] * u; y[:-1] += ab[0, 1:] * u[1:]; y[1:] += ab[2, :-1] * u[:-1]
    return y


def residual(theta, U):
    """r = b - A(theta) u~ for each row of U (m x n), vectorised over samples."""
    T = np.exp(logT(theta)); U = np.atleast_2d(U)
    return loads(T) - matvecs(T, U)


def loads(T):
    B = np.repeat(B0[None], len(T), 0); B[:, 0] += T[:, 0] / hgrid * H_IN
    return B


def matvecs(T, U):
    """A(theta_i) u_i for every row, from element transmissivities T (m x N)."""
    dg = (T[:, :-1] + T[:, 1:]) / hgrid; off = -T[:, 1:-1] / hgrid
    Y = dg * U; Y[:, :-1] += off * U[:, 1:]; Y[:, 1:] += off * U[:, :-1]
    return Y


class Anchor:
    """P = A(theta_a), factorised once; gamma(theta) and two certificates.

    plain (Prop. 1):  |c^T e| <= ||r||_{P^-1} ||c||_{P^-1} / gamma
    dual  (Prop. 1'): with z = P^-1 c and s = c - A(theta) z,
                      c^T e = z^T r + s^T A^-1 r,  |s^T A^-1 r| <= ||s||_{P^-1} ||r||_{P^-1} / gamma
                      -> corrected output c^T u~ + z^T r with a quadratic (product) error bound.
    """
    def __init__(self, theta_a):
        self.ta = np.asarray(theta_a, float); self.Ta = np.exp(logT(self.ta)[0])
        ab = bands(self.Ta); up = np.zeros((2, n)); up[0, 1:] = ab[0, 1:]; up[1] = ab[1]
        self.cb = cholesky_banded(up)
        C = np.zeros((n, len(IOBS) + 1)); C[IOBS, np.arange(len(IOBS))] = 1; C[IW, -1] = 1
        self.C = C; self.Z = self.pinv(C)                                  # anchored adjoints, n x 7
        self.cPc = np.sqrt(np.einsum('ij,ij->j', C, self.Z))               # ||c||_{P^-1} for obs and goal
    def pinv(self, r):
        return cho_solve_banded((self.cb, False), r)
    def gamma(self, theta):
        return np.exp(np.min(logT(theta) - np.log(self.Ta), axis=1))
    def bound(self, theta, U):
        """Plain certified error bounds (m x 7) for the 6 observations and the goal, and ||r||_{P^-1}."""
        Rr = residual(theta, U); rr = np.sqrt(np.maximum(np.einsum('ij,ji->i', Rr, self.pinv(Rr.T)), 0))
        return (rr / self.gamma(theta))[:, None] * self.cPc[None, :], rr
    def polish(self, theta, U, q):
        """q steps of conjugate gradients preconditioned with the anchored factor P (no new factorisation):
        each step costs one product with A(theta) and one back-substitution with P."""
        U = np.array(np.atleast_2d(U), float)
        if q <= 0:
            return U
        T = np.exp(logT(theta)); R = loads(T) - matvecs(T, U); Z = self.pinv(R.T).T; Pd = Z.copy(); rz = np.sum(R * Z, 1)
        for _ in range(q):
            AP = matvecs(T, Pd); al = rz / np.maximum(np.sum(Pd * AP, 1), 1e-300)
            U += al[:, None] * Pd; R -= al[:, None] * AP; Z = self.pinv(R.T).T; rz2 = np.sum(R * Z, 1)
            Pd = Z + (rz2 / np.maximum(rz, 1e-300))[:, None] * Pd; rz = rz2
        return U
    def certify(self, theta, U, y=None, sigma=None):
        """Corrected outputs and their certified bounds.
        Returns G (m x 7) surrogate outputs, Gc corrected outputs, eps_plain, eps_c (bounds on |G_true - Gc|), rr, gamma,
        and, if y is given, lin = a certified bound on |sum_j a_j (G_true - Gc)_j| with a = (y - Gc_obs)/sigma^2."""
        theta = np.atleast_2d(theta); U = np.atleast_2d(U); m = len(theta); k = self.C.shape[1]
        T = np.exp(logT(theta)); Rr = loads(T) - matvecs(T, U); g = self.gamma(theta)
        PR = self.pinv(Rr.T).T; rr = np.sqrt(np.maximum(np.sum(Rr * PR, 1), 0))
        G = U @ self.C; corr = Rr @ self.Z; eps_p = (rr / g)[:, None] * self.cPc[None, :]
        # s_j = c_j - A(theta) z_j for all samples at once: (m, n, k)
        S = self.C[None] - np.stack([matvecs(T, np.repeat(self.Z[:, j][None], m, 0)) for j in range(k)], axis=2)
        PS = self.pinv(S.transpose(1, 0, 2).reshape(n, m * k)).reshape(n, m, k).transpose(1, 0, 2)
        sn = np.sqrt(np.maximum(np.einsum('mnk,mnk->mk', S, PS), 0))
        eps_d = (rr / g)[:, None] * sn
        eps_c = np.minimum(eps_d, eps_p + np.abs(corr))
        out = [G, G + corr, eps_p, eps_c, rr, g]
        if y is not None:
            a = (y[None] - (G + corr)[:, :6]) / sigma ** 2
            Sa = np.einsum('mnk,mk->mn', S[:, :, :6], a); PSa = np.einsum('mnk,mk->mn', PS[:, :, :6], a)
            out.append(np.sqrt(np.maximum(np.sum(Sa * PSa, 1), 0)) * rr / g)
        return tuple(out)


def matvec2(ab, Z):
    Y = ab[1][:, None] * Z; Y[:-1] += ab[0, 1:, None] * Z[1:]; Y[1:] += ab[2, :-1, None] * Z[:-1]
    return Y


# ------------------------------------------------------------------ surrogate: PCA + MLP
class Surrogate:
    def __init__(self, Utrain, k=16, width=64, seed=0):
        self.mu = Utrain.mean(0); _, s, Vt = np.linalg.svd(Utrain - self.mu, full_matrices=False)
        self.V = Vt[:k].T; self.sc = s[:k] / np.sqrt(len(Utrain)); rng = np.random.default_rng(seed)
        sz = [D, width, width, k]; self.W = [rng.normal(0, 1 / np.sqrt(a), (a, b)) for a, b in zip(sz[:-1], sz[1:])]
        self.b = [np.zeros(b) for b in sz[1:]]
    def coef(self, th, keep=False):
        a = th; acts = [a]
        for l in range(3):
            z = a @ self.W[l] + self.b[l]; a = np.tanh(z) if l < 2 else z; acts.append(a)
        return (a, acts) if keep else a
    def predict(self, th):
        return self.mu + (self.coef(np.atleast_2d(th)) * self.sc) @ self.V.T
    def train(self, th_lab, U_lab, th_phys=None, beta=0.0, anchor=None, epochs=3000, lr=3e-3, batch=128, seed=1, log=None):
        """Loss = mean ||u~ - u||^2 / n  (labelled)  +  beta * mean r^T P^-1 r  (label-free, certificate-aware)."""
        rng = np.random.default_rng(seed); P = [*self.W, *self.b]; m1 = [np.zeros_like(p) for p in P]; m2 = [np.zeros_like(p) for p in P]
        it = 0
        for ep in range(epochs):
            g = [np.zeros_like(p) for p in P]
            idx = rng.choice(len(th_lab), min(batch, len(th_lab)), replace=False)
            # labelled part
            a, acts = self.coef(th_lab[idx], keep=True); Up = self.mu + (a * self.sc) @ self.V.T
            dU = 2 * (Up - U_lab[idx]) / (n * len(idx))
            grads = [dU @ self.V * self.sc]
            if beta > 0:
                jdx = rng.choice(len(th_phys), batch, replace=False); a2, acts2 = self.coef(th_phys[jdx], keep=True)
                U2 = self.mu + (a2 * self.sc) @ self.V.T; Rr = residual(th_phys[jdx], U2); PR = anchor.pinv(Rr.T).T
                Ts = np.exp(logT(th_phys[jdx])); dU2 = np.empty_like(U2)
                for i, T in enumerate(Ts):
                    dU2[i] = -2 * matvec(bands(T), PR[i]) / len(jdx)
                grads2 = dU2 @ self.V * self.sc * beta
            for which, (acts_, gz) in enumerate([(acts, grads[0])] + ([(acts2, grads2)] if beta > 0 else [])):
                d = gz
                for l in (2, 1, 0):
                    g[l] += acts_[l].T @ d; g[3 + l] += d.sum(0)
                    if l > 0: d = (d @ self.W[l].T) * (1 - acts_[l] ** 2)
            it += 1; lr_t = lr * (0.5 * (1 + np.cos(np.pi * ep / epochs)) * 0.97 + 0.03)
            for i, p in enumerate(P):
                m1[i] = 0.9 * m1[i] + 0.1 * g[i]; m2[i] = 0.999 * m2[i] + 0.001 * g[i] ** 2
                p -= lr_t * (m1[i] / (1 - 0.9 ** it)) / (np.sqrt(m2[i] / (1 - 0.999 ** it)) + 1e-8)
            if log is not None and (ep % 500 == 0 or ep == epochs - 1):
                log(ep)
        return self


# ------------------------------------------------------------------ posterior quantities
def obs_goal(U):
    U = np.atleast_2d(U); return U[:, IOBS], U[:, IW]


def phi(G, y):
    return 0.5 * np.sum((y - G) ** 2, axis=-1) / SIGMA ** 2


def mcmc(logpost, d, steps, seed=0, thin=10, burn=0.3):
    """Adaptive Metropolis (Haario-type): scalar adaptation, then a proposal covariance estimated during burn-in;
    frozen after burn-in. The standard normal prior is inside logpost."""
    rng = np.random.default_rng(seed); th = np.zeros(d); lp = logpost(th); out = []; hist = []
    L = np.eye(d) * 0.3; acc = 0; nb = int(burn * steps)
    for t in range(steps):
        prop = th + L @ rng.normal(size=d); lq = logpost(prop)
        if np.log(rng.random()) < lq - lp:
            th, lp = prop, lq; acc += 1
        if t < nb:
            hist.append(th.copy())
            if t % 200 == 199:
                L *= np.exp(acc / 200 - 0.25); acc = 0
            if t in (nb // 3, 2 * nb // 3):
                H = np.array(hist[len(hist) // 3:]); L = np.linalg.cholesky(np.cov(H.T) + 1e-8 * np.eye(d)) * 2.38 / np.sqrt(d)
        elif (t - nb) % thin == 0:
            out.append(th.copy())
    return np.array(out)


def certified_interval(wlo, whi, sureA, possA):
    """Proposition 2: bounds on the self-normalised estimate P_IS = sum w_i 1_A(i) / sum w_i, given only weight bounds
    wlo_i <= w_i <= whi_i (unrefined: e^{-eta}, e^{eta}; refined: w_i exactly) and the three-way classification of A
    (sure / possible). Returns (L, U) with L <= P_IS <= U."""
    a_lo = np.sum(wlo * sureA); b_hi = np.sum(whi * (~sureA))
    a_hi = np.sum(whi * possA); b_lo = np.sum(wlo * (~possA))
    return a_lo / (a_lo + b_hi), a_hi / (a_hi + b_lo)
