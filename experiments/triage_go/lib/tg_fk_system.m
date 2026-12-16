function Z = tg_fk_system(Dclay, rows, opt)
%TG_FK_SYSTEM  The Fushe-Kuqe sector of MG_FK_MODEL read daily, with the event states and the sensor faults of
%TRIAGE-GO, in the form of TG_SYSTEM (so that TG_WINDOW and TG_DICT apply).
%
%   Z = TG_FK_SYSTEM(Dclay, rows, opt): Dclay is the hydraulic diffusivity of the cover (m^2/d), rows the
%   blocks read by piezometers (one reading a day, sd 0.02 m). Options:
%     opt.gauge   true to add a tide gauge (sd 0.01 m) that reads the sea level, surge included;
%     opt.spin    days of the normal model assimilated before time zero (default 365);
%     opt.tau_s   e-folding time of a surge (years, default 2 days).
%   Normal unknowns: eta_ia, rho, eta0, E of MG_FK_MODEL (the closure of the pilot zones, a constant, is left
%   to Article A); event states: surge (sea level decaying with tau_s), drought (a step of the recharge over
%   the sector, m/yr), and the abstraction E of the well field, whose step is the abstraction event (m3/d);
%   sensor states: an offset b_i and a drift d_i (m/yr) for every piezometer.
%   Fields as TG_SYSTEM: S, N, F, Qd, H, sig, P0, m, nobs, j, T (with T.P.dt), rows, model.

    if nargin < 3, opt = struct(); end
    if ~isfield(opt, 'gauge'), opt.gauge = false; end
    if ~isfield(opt, 'spin'), opt.spin = 365; end
    if ~isfield(opt, 'tau_s'), opt.tau_s = 2 / 365.25; end
    dt = 1 / 365.25;
    M = mg_fk_model(Dclay);
    G = M.G;
    G.ex.surge = struct('f', G.gsea, 'kind', 'ou', 'tau', opt.tau_s, 'sd', 0);
    G.ex.drought = struct('f', M.area, 'kind', 'const', 'tau', 0, 'sd', 0);
    names = {'eta_ia', 'rho', 'eta0', 'E', 'surge', 'drought'};
    S = mg_build(G, names);
    Sn = S; Sn.names = {'eta_ia', 'rho', 'eta0', 'E'};
    P0n = zeros(S.N); P0n(1:S.N, 1:S.N) = M.prior(Sn, true);
    [Fn, Qn] = mg_disc(S.A, S.Qc, dt);
    rows = rows(:); nobs = numel(rows); N0 = S.N;
    % the normal model, read for opt.spin days before time zero (sensor states are zero and known)
    H0 = zeros(nobs, N0);
    for i = 1:nobs, H0(i, rows(i)) = 1; end
    sig = M.opt.sig_obs * ones(nobs, 1);
    if opt.gauge
        r = zeros(1, N0); r([S.idx.eta_ia, S.idx.eta0, S.idx.surge]) = 1;
        H0 = [H0; r]; sig = [sig; M.opt.sig_gauge];
    end
    Rn = diag(sig.^2); C = P0n;
    for k = 1:opt.spin
        C = Fn * C * Fn' + Qn; C = 0.5 * (C + C');
        K = (C * H0') / (H0 * C * H0' + Rn);
        C = C - K * H0 * C; C = 0.5 * (C + C');
    end
    % sensor states b_i (offset) and d_i (drift rate), b' = d, no noise, zero in the normal model
    N = N0 + 2 * nobs;
    j = struct('surge', S.idx.surge, 'drought', S.idx.drought, 'E', S.idx.E, 'b', N0 + (1:nobs), ...
               'd', N0 + nobs + (1:nobs));
    F = blkdiag(Fn, [eye(nobs), dt * eye(nobs); zeros(nobs), eye(nobs)]);
    Qd = blkdiag(Qn, zeros(2 * nobs));
    H = [H0, zeros(size(H0, 1), 2 * nobs)];
    for i = 1:nobs, H(i, j.b(i)) = 1; end
    P0 = blkdiag(C, zeros(2 * nobs));
    Z = struct('S', S, 'N', N, 'F', F, 'Qd', Qd, 'H', H, 'sig', sig, 'P0', P0, 'm', size(H, 1), ...
               'nobs', nobs, 'j', j, 'rows', rows', 'gauge', opt.gauge, 'model', M);
    Z.T.P.dt = dt;
end
