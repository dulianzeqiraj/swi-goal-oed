function T = mg_testbed(P)
%MG_TESTBED  The synthetic coastal aquifer as a model struct for MG_BUILD, with its prior, observation
%operator and goals (functions of the built system).
%
%   T = MG_TESTBED(P) with P from MG_PAR. Fields: G (model), clay (compartments from MG_CLAY), xc (cell
%   centres), iw (well cell), and the function handles prior(S), obs(S, gauge), goals(S).

    N = P.N; dx = P.L / N; xc = ((1:N)' - 0.5) * dx;
    clay = mg_clay(P.clay_ell, P.clay_Ss, P.clay_Kv, P.Kc);
    G.n = N;
    G.Mh = (P.Sy + clay.lumped) * dx * ones(N, 1);
    c = P.T / dx;
    L = zeros(N);
    for i = 1:N-1
        L(i, i) = L(i, i) + c; L(i+1, i+1) = L(i+1, i+1) + c;
        L(i, i+1) = -c; L(i+1, i) = -c;
    end
    G.L = L;
    G.gsea = zeros(N, 1); G.gsea(1) = 2 * c;               % Dirichlet sea face through half a cell
    G.cs = repmat(clay.s * dx, N, 1); G.ca = repmat(clay.a, N, 1);
    iw = floor(P.xw / dx) + 1;
    hatf = @(cc) max(1 - abs(xc - cc) / P.hw, 0);
    ex.eta_ia = struct('f', G.gsea, 'kind', 'ou', 'tau', P.tau_eta, 'sd', P.sig_eta);
    ex.eta0   = struct('f', G.gsea, 'kind', 'const', 'tau', 0, 'sd', P.sd_eta0);
    ex.rho    = struct('f', dx * ones(N, 1), 'kind', 'ou', 'tau', P.tau_rho, 'sd', P.sig_rho);
    ex.dR     = struct('f', dx * ones(N, 1), 'kind', 'const', 'tau', 0, 'sd', P.sd_dR);
    ex.cu     = struct('f', dx * ones(N, 1), 'kind', 'const', 'tau', 0, 'sd', P.sd_dR);
    fE = zeros(N, 1); fE(iw) = -P.E_unit;
    ex.E      = struct('f', fE, 'kind', 'const', 'tau', 0, 'sd', P.sd_E);
    for j = 1:numel(P.hats)
        ex.(sprintf('th%d', j - 1)) = struct('f', dx * hatf(P.hats(j)), 'kind', 'const', 'tau', 0, 'sd', P.sd_th);
    end
    G.ex = ex;
    T.G = G; T.clay = clay; T.xc = xc; T.iw = iw; T.dx = dx; T.P = P;
    T.prior = @(S) tb_prior(S, T);
    T.obs = @(S, gauge) tb_obs(S, T, gauge);
    T.goals = @(S) tb_goals(S, T);
end

function P0 = tb_prior(S, T)
% Initial head: exponential covariance; the two slow compartments start at h(0) plus a legacy (its own
% exponential field); the fastest compartment starts in equilibrium with the head (a linear constraint).
    P = T.P; N = T.G.n; xc = T.xc;
    D = abs(xc - xc');
    Ch = P.sd_h0^2 * exp(-D / P.ell); Cl = P.sd_leg^2 * exp(-D / P.ell);
    K = S.K;
    Lmap = zeros(S.nh, N * K);                         % (h, h_1..h_K) = Lmap (h0, leg_1, leg_2, ...)
    for k = 0:K
        Lmap(k*N + (1:N), 1:N) = eye(N);
    end
    nleg = min(2, K);
    Cb = zeros(N * (nleg + 1));
    Cb(1:N, 1:N) = Ch;
    for k = 1:nleg
        Lmap(k*N + (1:N), k*N + (1:N)) = eye(N);
        Cb(k*N + (1:N), k*N + (1:N)) = Cl;
    end
    Lmap = Lmap(:, 1:N * (nleg + 1));
    P0 = zeros(S.N);
    P0(1:S.nh, 1:S.nh) = Lmap * Cb * Lmap';
    for e = 1:numel(S.names)
        j = S.idx.(S.names{e});
        P0(j, j) = T.G.ex.(S.names{e}).sd^2;
    end
end

function [H, sig] = tb_obs(S, T, gauge)
    P = T.P; m = numel(P.xobs);
    H = zeros(m, S.N);
    for i = 1:m
        H(i, floor(P.xobs(i) / T.dx) + 1) = 1;
    end
    sig = P.sig_obs * ones(m, 1);
    if gauge
        r = zeros(1, S.N);
        for nm = {'eta_ia', 'eta0'}
            if isfield(S.idx, nm{1}), r(S.idx.(nm{1})) = 1; end
        end
        H = [H; r]; sig = [sig; P.sig_gauge];
    end
end

function G = tb_goals(S, T)
% Linear goals of the initial augmented state: mean initial head of the first km, mean legacy of the
% slowest compartment (its initial head minus the initial aquifer head), sea-level offset, unlicensed pumping.
    N = T.G.n;
    G.names = {'h0', 'leg', 'eta0', 'E'};
    G.labels = {'Initial head, first km (m)', 'Clay legacy, slowest compartment (m)', ...
                'Sea-level offset (m)', 'Unlicensed pumping (m3/d per km)'};
    V = zeros(S.N, 4);
    V(1:10, 1) = 0.1;
    V(N + (1:N), 2) = 1 / N; V(1:N, 2) = V(1:N, 2) - 1 / N;
    if isfield(S.idx, 'eta0'), V(S.idx.eta0, 3) = 1; end
    if isfield(S.idx, 'E'), V(S.idx.E, 4) = 1; end
    G.V = V;
end
