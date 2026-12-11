function [H, out] = vt_hess(P, kind, o)
%VT_HESS  Exact Hessian H of the true average cost of the plug-in rule pi_th (records-only LQG rule of the
%   model th) with respect to th, at the truth, through the excess-cost identity (Theorem 1):
%       J(pi_th) - J* = E || q_t^th - q*_t ||_W^2  =>  H = 2 G,  G_jk = W E[xi_j xi_k],
%   xi_j = d/dth_j of the action of the plug-in rule along the optimal closed loop (records held fixed):
%       xi_j = -dK_j o_t - K d_j o_t,   d_j o_t = (I - M C) d_j xh_t + dM_j eps_t,
%       d_j xh_{t+1} = dA_j o_t + A d_j o_t + dB_j q_t,
%   dK_j from the derivative of the control Riccati equation (a Stein equation). Options o: A, B (truth),
%   C, V (records). out.G, out.W, out.Jstar, out.dK.
    if nargin < 3, o = struct(); end
    o.g = 1; o.sd_e = 0; o.sd_d = 0;
    L = vt_logged(P, o);
    th = P.th4; if strcmp(kind, 'phys8'), th = P.th8; end
    [A, B, dA, dB] = vt_model(th, kind, L.A, L.B);
    if norm(A - L.A, 1) + norm(B - L.B, 1) > 1e-12, error('vt_hess: the parameters do not reproduce the truth'); end
    C = L.C; V = L.V; n = size(A, 1); np = numel(th); ns = L.ns; nn = L.nn;
    Gq = vt_lqg(A, B, C, V, P.Sw, P.Q, P.R);
    K = Gq.K; W = Gq.W; Pc = Gq.P; Ac = A - B * K;
    D = vt_filtder(A, C, V, P.Sw, dA);
    M = D.M; I = eye(n);
    dK = cell(1, np);
    for j = 1:np
        E = dA{j} - dB{j} * K;
        dP = vt_stein(Ac', E' * Pc * Ac + Ac' * Pc * E); dP = (dP + dP') / 2;
        dW = dB{j}' * Pc * B + B' * dP * B + B' * Pc * dB{j};
        dK{j} = W \ (dB{j}' * Pc * A + B' * dP * A + B' * Pc * dA{j} - dW * K);
    end
    He = L.Hy - C * L.Hp; Je = L.Jy;               % innovation eps_t = y_t - C p_t
    na = ns + n * np;
    Phi = zeros(na); Gam = zeros(na, nn);
    Phi(1:ns, 1:ns) = L.Phi; Gam(1:ns, :) = L.Gam;
    Xs = zeros(np, na); Xn = zeros(np, nn);
    for j = 1:np
        id = ns + (j - 1) * n + (1:n);
        % d_j o = (I - M C) d_j xh + dM_j eps
        Phi(id, 1:ns) = A * D.dM{j} * He + dA{j} * L.Ho + dB{j} * L.Hq;
        Phi(id, id) = A * (I - M * C);
        Gam(id, :) = A * D.dM{j} * Je + dA{j} * L.Jo + dB{j} * L.Jq;
        Xs(j, 1:ns) = -dK{j} * L.Ho - K * D.dM{j} * He;
        Xs(j, id) = -K * (I - M * C);
        Xn(j, :) = -dK{j} * L.Jo - K * D.dM{j} * Je;
    end
    Sa = vt_stein(Phi, Gam * L.N * Gam'); Sa = (Sa + Sa') / 2;
    G = W * (Xs * Sa * Xs' + Xn * L.N * Xn');
    G = (G + G') / 2;
    H = 2 * G;
    out.G = G; out.W = W; out.Jstar = Gq.J; out.dK = dK; out.K = K; out.L = L; out.Sa = Sa;
    out.Xs = Xs; out.Xn = Xn; out.Phi = Phi; out.Gam = Gam;
end
