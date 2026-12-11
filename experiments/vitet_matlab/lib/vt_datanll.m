function [f, gr, Hgn, ok] = vt_datanll(th, Y, Qp, P, kind, A0, B0, C, V, t0)
%VT_DATANLL  Negative log-likelihood per month (constant dropped) of the records (Y: ny x T, Qp: T x 1)
%   under the model th with pumping as a forcing, steady Kalman predictor started at zero; the first t0
%   months only initialise the predictor. Gradient and the Gauss-Newton (Fisher) matrix from the exact
%   sensitivity recursion d_j xh' = Lp d_j xh + dA_j xh + dB_j q + dKp_j eps.
    [A, B, dA, dB] = vt_model(th, kind, A0, B0);
    np = numel(th); n = size(A, 1); T = size(Y, 2); ny = size(Y, 1);
    ok = true;
    try
        D = vt_filtder(A, C, V, P.Sw, dA);
    catch
        f = Inf; gr = NaN(np, 1); Hgn = NaN(np); ok = false; return;
    end
    Si = inv(D.Sn);
    x = zeros(n, 1); X = zeros(n, np);               % xh and its sensitivities
    Neff = T - t0;
    s1 = 0; g1 = zeros(np, 1); g2 = zeros(np, 1); Hm = zeros(np);
    dSi = cell(1, np);
    for j = 1:np, dSi{j} = Si * D.dSn{j} * Si; end
    Lp = D.Lp; Kp = D.Kp; dKp = D.dKp;
    for t = 1:T
        e = Y(:, t) - C * x;
        if t > t0
            de = -C * X;                               % ny x np
            Se = Si * e;
            s1 = s1 + e' * Se;
            g1 = g1 + de' * Se;
            for j = 1:np, g2(j) = g2(j) + e' * dSi{j} * e; end
            Hm = Hm + de' * Si * de;
        end
        Xn = Lp * X;
        for j = 1:np
            Xn(:, j) = Xn(:, j) + dA{j} * x + dB{j} * Qp(t) + dKp{j} * e;
        end
        X = Xn;
        x = Lp * x + B * Qp(t) + Kp * Y(:, t);
        if ~all(isfinite(x)), f = Inf; gr = NaN(np, 1); Hgn = NaN(np); ok = false; return; end
    end
    f = 0.5 * log(det(D.Sn)) + 0.5 * s1 / Neff;
    gr = zeros(np, 1); Hgn = zeros(np);
    for j = 1:np
        gr(j) = 0.5 * trace(Si * D.dSn{j}) + g1(j) / Neff - 0.5 * g2(j) / Neff;
        for k = j:np
            Hgn(j, k) = Hm(j, k) / Neff + 0.5 * trace(Si * D.dSn{j} * Si * D.dSn{k}); Hgn(k, j) = Hgn(j, k);
        end
    end
end
