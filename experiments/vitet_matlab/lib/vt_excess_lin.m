function [D, J, out] = vt_excess_lin(P, L)
%VT_EXCESS_LIN  Both sides of the excess-cost identity (Theorem 1) for a linear logged world L, exactly:
%   J = average cost of L (Lyapunov) and D = W E[(q_t - q*_t)^2], q*_t = -K zh_{t|t}, zh the Kalman filter of
%   the TRUE aquifer run on L's records (appended to the state of L: one more Stein equation).
    A = L.A; B = L.B; C = L.C; V = L.V; n = L.n;
    G = vt_lqg(A, B, C, V, P.Sw, P.Q, P.R);
    M = G.M; K = G.K; W = G.W;
    ns = L.ns;
    % true filter prior x: x' = A (x + M (y - C x)) + B q
    Ho_x = [M * L.Hy, eye(n) - M * C];  Jo = M * L.Jy;       % zh_{t|t} on the state (s, x)
    Phi = [L.Phi, zeros(ns, n); A * M * L.Hy + B * L.Hq, A * (eye(n) - M * C)];
    Gam = [L.Gam; A * M * L.Jy + B * L.Jq];
    Sa = vt_stein(Phi, Gam * L.N * Gam'); Sa = (Sa + Sa') / 2;
    Hdq = [L.Hq, zeros(1, n)] + K * Ho_x;  Jdq = L.Jq + K * Jo;   % q - q* = q + K zh
    D = W * (Hdq * Sa * Hdq' + Jdq * L.N * Jdq');
    J = L.J;
    out.Jstar = G.J; out.W = W; out.excess = J - G.J; out.gap = (J - G.J) - D;
end
