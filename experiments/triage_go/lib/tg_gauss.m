function G = tg_gauss(Z, P, nd, inflate)
%TG_GAUSS  Gains of a Gaussian filter over nd days (they do not depend on the data).
%
%   G = TG_GAUSS(Z, P, nd, inflate) for the system Z (TG_SYSTEM, with sensor states). With inflate = false
%   it is the Kalman filter of the normal model; with inflate = true, the best Gaussian stand-in for the
%   jumps: every jump of rate lambda and prior variance s^2 becomes process noise of intensity lambda s^2 on
%   its state (surge, drought, abstraction, offsets and drift rates of the piezometers), and a spike becomes
%   extra measurement variance p_spike sd_spike^2 (the variance of the mixture). Returns the forecast
%   matrices F, Q, R, the gains K{k}, the Cholesky factors Lk{k} of the innovation covariances and the
%   analysis variances of the goals (4-by-nd).
    Qd = Z.Qd; sig2 = Z.sig.^2;
    if inflate
        Qc = Z.Qc;
        Qc(Z.j.surge) = P.rate.surge * P.sd_surge^2;
        Qc(Z.j.drought) = P.rate.drought * P.sd_drought^2;
        Qc(Z.j.E) = P.rate.Ejump * P.sd_Ejump^2;
        Qc(Z.j.b) = P.rate.offset * P.sd_offset^2;
        Qc(Z.j.d) = P.rate.drift * P.sd_drift^2;
        [~, Qd] = mg_disc(Z.A, Qc, P.dt);
        sig2(1:Z.nobs) = sig2(1:Z.nobs) + P.p_spike * P.sd_spike^2;
    end
    R = diag(sig2); C = Z.P0;
    G.F = Z.F; G.Q = Qd; G.R = R; G.K = cell(nd, 1); G.Lk = cell(nd, 1); G.var = zeros(4, nd);
    for k = 1:nd
        C = Z.F * C * Z.F' + Qd; C = 0.5 * (C + C');
        S = Z.H * C * Z.H' + R; S = 0.5 * (S + S');
        K = (C * Z.H') / S;
        C = C - K * Z.H * C; C = 0.5 * (C + C');
        G.K{k} = K; G.Lk{k} = chol(S, 'lower'); G.var(:, k) = sum(Z.V .* (C * Z.V), 1)';
    end
end
