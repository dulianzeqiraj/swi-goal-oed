function Z = tg_system(P, opt)
%TG_SYSTEM  The synthetic aquifer of TRIAGE-GO, read daily: the normal model of the analyst, the states that
%carry the extreme events, and, on request, the states of sensor faults.
%
%   Z = TG_SYSTEM(P, opt) with P from TG_PAR and the options
%     opt.gauge    true to add a tide gauge (sd P.sig_gauge) that reads the sea level, surge included;
%     opt.xobs     positions of the piezometers (m), default P.xobs;
%     opt.sensors  true to append, for every piezometer i, an offset b_i and a drift rate d_i (b_i' = d_i),
%                  read with the head of that piezometer;
%     opt.spin     days of data assimilated before time zero (default P.spin_days): Z.P0 is then the
%                  analysis covariance of the normal model after that many daily readings.
%   States: heads and clay compartments (MG_BUILD), the normal unknowns eta_ia (sea-level anomaly,
%   Ornstein-Uhlenbeck), rho (recharge anomaly, Ornstein-Uhlenbeck), eta0 (sea-level offset), E (unlicensed
%   abstraction), and the event states surge (sea level that decays with time constant P.tau_s, no noise)
%   and drought (a step of the recharge). In the normal model the event and sensor states are zero with zero
%   variance; an event or a fault is a jump of one of them (Section 2 of the article).
%   Fields: S (MG_BUILD), N, A, Qc (continuous system), F, Qd, H, sig, P0 (prior at time zero), m (readings per day), nobs (piezometers),
%   j (indices: surge, drought, E, b(1:nobs), d(1:nobs)), V (goals: head at 50 m, sea level, recharge
%   anomaly, E), goal_names, xobs, cells.

    if nargin < 2, opt = struct(); end
    if ~isfield(opt, 'gauge'), opt.gauge = false; end
    if ~isfield(opt, 'xobs'), opt.xobs = P.xobs; end
    if ~isfield(opt, 'sensors'), opt.sensors = false; end
    if ~isfield(opt, 'spin'), opt.spin = P.spin_days; end
    P.xobs = opt.xobs;
    T = mg_testbed(P); G = T.G; dx = T.dx;
    G.ex.surge = struct('f', G.gsea, 'kind', 'ou', 'tau', P.tau_s, 'sd', 0);
    G.ex.drought = struct('f', dx * ones(G.n, 1), 'kind', 'const', 'tau', 0, 'sd', 0);
    names = {'eta_ia', 'rho', 'eta0', 'E', 'surge', 'drought'};
    S = mg_build(G, names);
    A = S.A; Qc = S.Qc; N = S.N; nobs = numel(opt.xobs);
    j.surge = S.idx.surge; j.drought = S.idx.drought; j.E = S.idx.E;
    j.b = []; j.d = [];
    if opt.sensors
        j.b = N + (1:nobs); j.d = N + nobs + (1:nobs);
        A = blkdiag(A, [zeros(nobs), eye(nobs); zeros(nobs, 2 * nobs)]);
        Qc = [Qc; zeros(2 * nobs, 1)];
        N = N + 2 * nobs;
    end
    [F, Qd] = mg_disc(A, Qc, P.dt);
    cells = floor(opt.xobs(:) / dx) + 1;
    H = zeros(nobs, N);
    for i = 1:nobs
        H(i, cells(i)) = 1;
        if opt.sensors, H(i, j.b(i)) = 1; end
    end
    sig = P.sig_obs * ones(nobs, 1);
    if opt.gauge
        r = zeros(1, N); r([S.idx.eta_ia, S.idx.eta0, S.idx.surge]) = 1;
        H = [H; r]; sig = [sig; P.sig_gauge];
    end
    Sn = S; Sn.names = {'eta_ia', 'rho', 'eta0', 'E'};          % event states start at zero, variance zero
    P0 = zeros(N); P0(1:S.N, 1:S.N) = T.prior(Sn);
    % the analyst has read the normal model for opt.spin days before time zero
    R = diag(sig.^2); C = P0;
    for k = 1:opt.spin
        C = F * C * F' + Qd; C = 0.5 * (C + C');
        K = (C * H') / (H * C * H' + R);
        C = C - K * H * C; C = 0.5 * (C + C');
    end
    V = zeros(N, 4);
    V(1, 1) = 1;                                                 % head of the first cell (50 m from the sea)
    V([S.idx.eta_ia, S.idx.eta0, S.idx.surge], 2) = 1;          % sea level
    V([S.idx.rho, S.idx.drought], 3) = 1;                        % recharge anomaly
    V(S.idx.E, 4) = 1;                                           % unlicensed abstraction
    Z = struct('S', S, 'N', N, 'A', A, 'Qc', Qc, 'F', F, 'Qd', Qd, 'H', H, 'sig', sig, 'P0', C, 'Pprior', P0, ...
               'm', size(H, 1), 'nobs', nobs, 'j', j, 'V', V, 'xobs', opt.xobs(:)', 'cells', cells', ...
               'gauge', opt.gauge, 'dx', dx, 'T', T);
    Z.goal_names = {'h50', 'sea', 'rech', 'E'};
    Z.goal_labels = {'Head 50 m from the sea (m)', 'Sea level (m)', 'Recharge anomaly (m/yr)', ...
                     'Unlicensed abstraction (m3/d per km)'};
end
