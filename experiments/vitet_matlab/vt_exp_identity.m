function vt_exp_identity()
%VT_EXP_IDENTITY  E1. The excess-cost identity (Theorem 1): J(pi) - J* = E||q_t - q*_t||_W^2 for any
%   records-only rule. Part A: linear rules, both sides exact (Stein equations). Part B: non-linear and
%   non-Gaussian rules, simulation; the identity statistic against the paired difference of costs.
    here = vt_setup(); P = vt_par();
    G = vt_lqg(P.A0, P.B0, P.C, P.V, P.Sw, P.Q, P.R);
    Js = G.J; K = G.K; M = G.M; W = G.W;
    lin = {};
    add = @(name, o) {name, o};
    cases = {
        'operators, optimal gain, e sd 0.1',            struct('g', 1, 'sd_e', 0.1)
        'operators, 0.8 x gain, e sd 0.1',              struct('g', 0.8, 'sd_e', 0.1)
        'operators, 0.4 x gain (timid), e sd 0.1',      struct('g', 0.4, 'sd_e', 0.1)
        'optimal gain + white dither sd 0.10',          struct('g', 1, 'sd_e', 0.1, 'sd_d', 0.1, 'phi', 0)
        'optimal gain + AR(1) dither sd 0.10, phi 0.9', struct('g', 1, 'sd_e', 0.1, 'sd_d', 0.1, 'phi', 0.9)
        'optimal gain + AR(1) dither sd 0.10, phi 0.98',struct('g', 1, 'sd_e', 0.1, 'sd_d', 0.1, 'phi', 0.98)
        '0.8 x gain + white dither sd 0.10',            struct('g', 0.8, 'sd_e', 0.1, 'sd_d', 0.1, 'phi', 0)
        '0.8 x gain + AR(1) dither sd 0.10, phi 0.98',  struct('g', 0.8, 'sd_e', 0.1, 'sd_d', 0.1, 'phi', 0.98)
        };
    % operators with an outdated model of the clays (clay retention 0.95 instead of 0.995)
    Aold = P.A0; Aold(4, 4) = 0.95;
    cases(end + 1, :) = {'operators'' model with clay retention 0.95', struct('g', 1, 'sd_e', 0.1, 'Aop', Aold)};
    % plug-in rule of a mis-calibrated model (all four parameters 10% low)
    [Am, Bm] = vt_model(0.9 * P.th4, 'phys4', P.A0, P.B0);
    cases(end + 1, :) = {'plug-in rule of the model 0.9 theta*', struct('g', 1, 'sd_e', 0, 'Aop', Am, 'Bop', Bm)};
    for i = 1:size(cases, 1)
        L = vt_logged(P, cases{i, 2});
        [D, J, out] = vt_excess_lin(P, L);
        lin{end + 1} = struct('name', cases{i, 1}, 'J', J, 'excess', J - Js, 'identity', D, ...
            'gap', (J - Js) - D, 'rel', (J - Js) / Js); %#ok<AGROW>
        fprintf('%-48s J-J* = %.12f  identity = %.12f  gap %.1e  (%+.3f%%)\n', cases{i, 1}, J - Js, D, (J - Js) - D, 100 * (J - Js) / Js);
    end
    % colour-blindness of the dither cost at the optimal gain, and its loss away from it
    phis = [0 0.5 0.8 0.9 0.95 0.98 0.995];
    cb = zeros(numel(phis), 3);
    for i = 1:numel(phis)
        for jg = 1:2
            gg = [1 0.8]; L = vt_logged(P, struct('g', gg(jg), 'sd_e', 0.1, 'sd_d', 0.1, 'phi', phis(i)));
            L0 = vt_logged(P, struct('g', gg(jg), 'sd_e', 0.1));
            cb(i, jg) = (L.J - L0.J) / Js;
        end
        cb(i, 3) = W * 0.01 / Js;
    end
    % ---------------------------------------------------------------- Part B: non-linear rules (simulation)
    Lop = vt_logged(P, struct('g', 1, 'sd_e', 0));
    sdq = sqrt(Lop.Hq * Lop.Sig * Lop.Hq' + Lop.Jq * Lop.N * Lop.Jq');
    sdsal = sqrt(P.CCL * (Lop.Ho * Lop.Sig * Lop.Ho' + Lop.Jo * Lop.N * Lop.Jo') * P.CCL');
    rules = {};
    rules{1} = mkrule('pump capacity: optimal rule clipped at +-1.5 sd', @(o, st, t) min(max(-K * o, -1.5 * sdq), 1.5 * sdq));
    rules{2} = mkrule('trigger: act only when salinity estimate > 0.5 sd', @(o, st, t) (-K * o) .* (abs(P.CCL * o) > 0.5 * sdsal));
    rules{3} = mkrule('optimal rule + uniform noise, sd 0.1', @(o, st, t) -K * o + 0.1 * sqrt(3) * (2 * rand(1, size(o, 2)) - 1));
    rules{4} = mkrule('optimal rule + Laplace noise, sd 0.1', @(o, st, t) -K * o + 0.1 / sqrt(2) * lap(size(o, 2)));
    rules{5} = mkrule('cubic operators: q = -K o - 0.3 (K o)^3', @(o, st, t) -K * o - 0.3 * (K * o) .^ 3);
    rules{6} = mkrule('cubic operators: q = -K o - 0.03 (K o)^3', @(o, st, t) -K * o - 0.03 * (K * o) .^ 3);
    rules{7} = mkrule('pump capacity: optimal rule clipped at +-2.5 sd', @(o, st, t) min(max(-K * o, -2.5 * sdq), 2.5 * sdq));
    nl = {};
    T = 2400; nrep = 200; burn = 600;
    for i = 1:numel(rules)
        rand('state', 100 + i);
        R = vt_simrule(P, rules{i}, T, nrep, 500 + i, burn);
        d = R.Jrule - R.Jopt; e = R.ident;
        nl{end + 1} = struct('name', rules{i}.name, 'paired_mean', mean(d) / Js, 'paired_se', std(d) / sqrt(nrep) / Js, ...
            'ident_mean', mean(e) / Js, 'ident_se', std(e) / sqrt(nrep) / Js, 'var_ratio', var(d) / var(e), ...
            'plain_se', std(R.Jrule) / sqrt(nrep) / Js); %#ok<AGROW>
        fprintf('%-50s paired %.3f%% (se %.3f)  identity %.3f%% (se %.4f)  variance ratio %.0f\n', rules{i}.name, ...
            100 * mean(d) / Js, 100 * std(d) / sqrt(nrep) / Js, 100 * mean(e) / Js, 100 * std(e) / sqrt(nrep) / Js, var(d) / var(e));
    end
    E1.Jstar = Js; E1.W = W; E1.K = K; E1.lin = lin; E1.phis = phis; E1.colour = cb; E1.nl = nl;
    E1.T = T; E1.nrep = nrep; E1.sdq = sdq; E1.sdsal = sdsal;
    save(fullfile(here, 'out', 'E1_identity.mat'), 'E1', '-v7');
end

function r = mkrule(name, f)
    r.name = name;
    r.init = @(nrep) struct('x', zeros(4, nrep));
    r.act = @(st, y, t) act(st, y, t, f);
end

function [q, st] = act(st, y, t, f)
    P = vt_par(); G = getG();
    o = st.x + G.M * (y - P.C * st.x);
    q = f(o, st, t);
    st.x = P.A0 * o + P.B0 * q;
end

function G = getG()
    persistent GG
    if isempty(GG)
        P = vt_par(); GG = vt_lqg(P.A0, P.B0, P.C, P.V, P.Sw, P.Q, P.R);
    end
    G = GG;
end

function x = lap(m)
    u = rand(1, m) - 0.5;
    x = -sign(u) .* log(1 - 2 * abs(u));
end
