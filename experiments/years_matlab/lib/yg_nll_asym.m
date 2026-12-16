function f = yg_nll_asym(th, L, P, kind)
%YG_NLL_ASYM  Asymptotic negative log-likelihood per month (constant dropped) of the model th on the logged
%   world L: 1/2 log det Sn(th) + 1/2 tr(Sn(th)^{-1} E[eps eps']), eps the prediction errors of the model's
%   Kalman predictor run on the logs. Its Hessian at the truth is the Fisher information (finite-difference check).
    [A, B] = yg_model(th, kind, L.A, L.B);
    try
        G = yg_lqg_filter(A, L.C, L.V, P.Sw);
    catch
        f = 1e6; return;
    end
    n = size(A, 1); ns = L.ns;
    Phi = [L.Phi, zeros(ns, n); B * L.Hq + G.Kp * L.Hy, A - G.Kp * L.C];
    Gam = [L.Gam; B * L.Jq + G.Kp * L.Jy];
    if max(abs(eig(Phi))) >= 1, f = 1e6; return; end
    Sg = yg_stein(Phi, Gam * L.N * Gam');
    He = [L.Hy, -L.C];
    Se = He * Sg * He' + L.Jy * L.N * L.Jy';
    f = 0.5 * log(det(G.Sn)) + 0.5 * trace(G.Sn \ Se);
end
