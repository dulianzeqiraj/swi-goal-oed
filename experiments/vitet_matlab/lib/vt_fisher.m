function [I, out] = vt_fisher(L, P, kind, th)
%VT_FISHER  Exact Fisher information per month of the logs of the logged world L about the parameters th of
%   the physical model class kind (pumping as a forcing), at th (default: the true values).
%   Innovations likelihood: eps_t = y_t - C xh_t, xh' = Lp xh + B q + Kp y; per month
%       I_jk = E[d_j eps' Sn^{-1} d_k eps] + 1/2 tr(Sn^{-1} dSn_j Sn^{-1} dSn_k),
%   d_j xh' = Lp d_j xh + dA_j xh + dB_j q + dKp_j eps, d_j eps = -C d_j xh: the expectation is read from the
%   stationary covariance of the augmented state (s, xh, d_1 xh, ..., d_p xh) (one Stein equation).
%   The operators' factor of the likelihood does not depend on th, so the information is the same whether
%   their rule is known or not.
    if nargin < 4 || isempty(th)
        th = P.th4; if strcmp(kind, 'phys8'), th = P.th8; end
    end
    [A, B, dA, dB] = vt_model(th, kind, L.A, L.B);
    C = L.C; V = L.V;
    D = vt_filtder(A, C, V, P.Sw, dA);
    n = size(A, 1); np = numel(th); ns = L.ns; nn = L.nn;
    na = ns + n + n * np;
    Phi = zeros(na); Gam = zeros(na, nn);
    Phi(1:ns, 1:ns) = L.Phi; Gam(1:ns, :) = L.Gam;
    ix = ns + (1:n);
    Phi(ix, 1:ns) = B * L.Hq + D.Kp * L.Hy; Phi(ix, ix) = D.Lp; Gam(ix, :) = B * L.Jq + D.Kp * L.Jy;
    % eps = Hy s - C xh + Jy n
    for j = 1:np
        id = ns + n + (j - 1) * n + (1:n);
        Phi(id, 1:ns) = dB{j} * L.Hq + D.dKp{j} * L.Hy;
        Phi(id, ix) = dA{j} - D.dKp{j} * C;
        Phi(id, id) = D.Lp;
        Gam(id, :) = dB{j} * L.Jq + D.dKp{j} * L.Jy;
    end
    Sa = vt_stein(Phi, Gam * L.N * Gam'); Sa = (Sa + Sa') / 2;
    I = zeros(np); Si = inv(D.Sn);
    for j = 1:np
        idj = ns + n + (j - 1) * n + (1:n);
        for k = j:np
            idk = ns + n + (k - 1) * n + (1:n);
            I(j, k) = trace(Si * C * Sa(idj, idk) * C') + 0.5 * trace(Si * D.dSn{j} * Si * D.dSn{k});
            I(k, j) = I(j, k);
        end
    end
    out.D = D; out.Sa = Sa; out.Phi = Phi; out.Gam = Gam;
end
