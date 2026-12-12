function T = mg_fk_model(Dclay, opt)
%MG_FK_MODEL  The Fushe-Kuqe sector on 1 km blocks (res_fk/fk_blocks.mat, written by mg_fk_export.py of
%MIRAGE-GO) as a model struct for MG_BUILD, with its prior, observation operator and goals. Lengths in m,
%time in years.
%
%   T = MG_FK_MODEL(Dclay, opt): Dclay is the hydraulic diffusivity of the cover (m^2/d). The confined
%   gravels (storage coefficient opt.S, default 1e-3) lie under a clay-silt cover whose thickness is the
%   aquifer-top depth of the chloride study; the top of the cover is held at the water table (an open
%   face, Proposition 1(b)) and its specific storage is opt.Ss (default 1e-3 1/m). Unknowns:
%     eta_ia, eta0   sea-level anomaly (Ornstein-Uhlenbeck, sd 0.06 m, 1 yr) and offset (sd 0.05 m);
%     rho            recharge anomaly over the sector (Ornstein-Uhlenbeck, sd 0.05 m/yr, 0.5 yr);
%     E              unlicensed abstraction in the well field (blocks within 2 km of the supply wells A and
%                    B), m3/d, prior sd 5000 m3/d;
%     th1..th7       recharge closure of the seven pilot zones (sd 0.2 R = 0.0365 m/yr each);
%     legacy         deficit amplitude lambda(x) left in the cover by the past drawdown (sd 1 m, 3 km),
%                    entering the compartments as h_j(0) = h(0) + kappa_j lambda (legacy profile
%                    -(1 - zeta/ell)^2, Proposition 1(b)); opt.leg_mean is a prior mean of lambda in the well
%                    field (default 0).
%   Fields as MG_TESTBED, plus blk (the exported blocks), wf (well-field blocks), kappa, horizon.
    if nargin < 2, opt = struct(); end
    def = struct('S', 1e-3, 'Ss', 1e-3, 'K', 3, 'sd_h0', 0.5, 'ell_h0', 3000, 'sd_leg', 1.0, 'ell_leg', 3000, ...
        'leg_mean', 0, 'sd_E', 5000, 'sd_th', 0.2 * 5e-4 * 365.25, 'sig_obs', 0.02, 'sig_gauge', 0.01, ...
        'dt', 1 / 12, 'wf_radius', 2.0);
    f = fieldnames(def);
    for i = 1:numel(f), if ~isfield(opt, f{i}), opt.(f{i}) = def.(f{i}); end, end
    here = fileparts(fileparts(mfilename('fullpath')));
    B = load(fullfile(here, 'res_fk', 'fk_blocks.mat'));
    n = double(B.nb); yr = 365.25;
    area = B.area(:); xy = [B.cx(:), B.cy(:)] * 1000;                    % m
    D = Dclay * yr; Kv = D * opt.Ss;                                      % m^2/yr, m/yr
    clay = mg_clay(B.cover(:), opt.Ss, Kv, opt.K, 'open');
    G.n = n;
    G.Mh = (opt.S + clay.lumped) .* area;
    fi = double(B.fi(:)); fj = double(B.fj(:)); c = B.cond(:) * yr;
    L = zeros(n);
    for k = 1:numel(fi)
        L(fi(k), fi(k)) = L(fi(k), fi(k)) + c(k); L(fj(k), fj(k)) = L(fj(k), fj(k)) + c(k);
        L(fi(k), fj(k)) = L(fi(k), fj(k)) - c(k); L(fj(k), fi(k)) = L(fj(k), fi(k)) - c(k);
    end
    G.L = L; G.gsea = B.gsea(:) * yr; G.gtop = clay.c0 .* area;
    G.cs = clay.s .* area; G.ca = clay.a;
    sup = B.supply_xy * 1000;
    dsup = min(hypot(xy(:, 1) - sup(:, 1)', xy(:, 2) - sup(:, 2)'), [], 2);
    wf = find(dsup <= opt.wf_radius * 1000);
    w = zeros(n, 1); w(wf) = area(wf) / sum(area(wf));
    ex.eta_ia = struct('f', G.gsea, 'kind', 'ou', 'tau', 1.0, 'sd', 0.06);
    ex.eta0   = struct('f', G.gsea, 'kind', 'const', 'tau', 0, 'sd', 0.05);
    ex.rho    = struct('f', area, 'kind', 'ou', 'tau', 0.5, 'sd', 0.05);
    ex.E      = struct('f', -yr * w, 'kind', 'const', 'tau', 0, 'sd', opt.sd_E);
    zone = double(B.zone(:)); zs = unique(zone);
    for k = 1:numel(zs)
        ex.(sprintf('th%d', k)) = struct('f', area .* (zone == zs(k)), 'kind', 'const', 'tau', 0, 'sd', opt.sd_th);
    end
    G.ex = ex;
    j = (1:opt.K);
    kappa = -(1 - 2 * (1 - (-1).^j) ./ (j * pi).^2);                   % h_j(0) - h(0) per unit deficit
    T.G = G; T.clay = clay; T.xy = xy; T.area = area; T.blk = B; T.wf = wf; T.wfw = w; T.kappa = kappa;
    T.opt = opt; T.zones = zs; T.horizon = clay.horizon; T.n = n;
    T.thnames = arrayfun(@(k) sprintf('th%d', k), 1:numel(zs), 'UniformOutput', false);
    T.prior = @(S, withleg) fk_prior(S, T, withleg);
    T.legmean = @(S) fk_legmean(S, T);
    T.obs = @(S, rows, gauge) fk_obs(S, T, rows, gauge);
    T.goals = @(S) fk_goals(S, T);
end

function P0 = fk_prior(S, T, withleg)
    n = T.n; K = S.K; o = T.opt;
    Dd = hypot(T.xy(:, 1) - T.xy(:, 1)', T.xy(:, 2) - T.xy(:, 2)');
    Ch = o.sd_h0^2 * exp(-Dd / o.ell_h0); Cl = o.sd_leg^2 * exp(-Dd / o.ell_leg);
    Lh = repmat(eye(n), K + 1, 1);
    Ll = [zeros(n); kron(T.kappa(:), eye(n))];
    P0 = zeros(S.N);
    P0(1:S.nh, 1:S.nh) = Lh * Ch * Lh';
    if withleg, P0(1:S.nh, 1:S.nh) = P0(1:S.nh, 1:S.nh) + Ll * Cl * Ll'; end
    for e = 1:numel(S.names)
        jj = S.idx.(S.names{e}); P0(jj, jj) = T.G.ex.(S.names{e}).sd^2;
    end
    P0 = 0.5 * (P0 + P0');
end

function m0 = fk_legmean(S, T)
% prior mean of the initial state when the deficit has the mean opt.leg_mean in the well field
    n = T.n; m0 = zeros(S.N, 1); lam = zeros(n, 1); lam(T.wf) = T.opt.leg_mean;
    for k = 1:S.K, m0(k * n + (1:n)) = T.kappa(k) * lam; end
end

function [H, sig] = fk_obs(S, T, rows, gauge)
% heads at the blocks rows, optionally a tide gauge (sea-level anomaly plus offset)
    H = zeros(numel(rows), S.N);
    for i = 1:numel(rows), H(i, rows(i)) = 1; end
    sig = T.opt.sig_obs * ones(numel(rows), 1);
    if gauge
        r = zeros(1, S.N); r(S.idx.eta_ia) = 1; r(S.idx.eta0) = 1;
        H = [H; r]; sig = [sig; T.opt.sig_gauge];
    end
end

function G = fk_goals(S, T)
    n = T.n; w = T.wfw;
    G.names = {'h0', 'leg', 'eta0', 'E'};
    G.labels = {'Initial head, well field (m)', 'Deficit in the cover, well field (m)', 'Sea-level offset (m)', ...
                'Unlicensed abstraction (m3/d)'};
    V = zeros(S.N, 4);
    V(1:n, 1) = w;
    V(1:n, 2) = w; V(2 * n + (1:n), 2) = -w;                % lambda = h(0) - h_2(0) (kappa_2 = -1)
    V(S.idx.eta0, 3) = 1; V(S.idx.E, 4) = 1;
    G.V = V;
end
