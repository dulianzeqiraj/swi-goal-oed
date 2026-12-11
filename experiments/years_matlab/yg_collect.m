function yg_collect()
%YG_COLLECT  Gathers the results of the experiments E1-E11, E9b and E10b (out/*.mat) into res/years.json, the numbers the
%   article quotes, and copies the logs to res/. Long series stay in out/*.mat (the figures read them there).
    here = yg_setup(); P = yg_par(); J = struct();
    G = yg_lqg(P.A0, P.B0, P.C, P.V, P.Sw, P.Q, P.R);
    J.par = struct('A0', P.A0, 'B0', P.B0, 'C', P.C, 'V', P.V, 'Sw', P.Sw, 'Q', P.Q, 'R', P.R, 'th4', P.th4', ...
        'th8', P.th8', 'sd_e', P.sd_e);
    J.base = struct('Jstar', G.J, 'K', G.K, 'W', G.W, 'M', G.M, 'rhoA', max(abs(eig(P.A0))), ...
        'cl_poles', sort(abs(eig(P.A0 - P.B0 * G.K)), 'descend')', 'ctrl_poles', sort(abs(eig(G.F)), 'descend')', ...
        'filt_poles', sort(abs(eig(P.A0 - G.Kp * P.C)), 'descend')', 'J2', G.J2);
    f = @(n) fullfile(here, 'out', n);
    if exist(f('E1_identity.mat'), 'file'), S = load(f('E1_identity.mat')); J.E1 = S.E1; end
    if exist(f('E2_floor.mat'), 'file')
        S = load(f('E2_floor.mat')); E2 = S.E2;
        for k = {'phys4', 'phys8'}, E2.(k{1}) = rmfield(E2.(k{1}), {'dirs'}); end
        J.E2 = E2;
    end
    % E3: Monte Carlo of the likelihood learner
    for kind = {'phys4', 'phys8'}
        res = [];
        for part = 1:4
            fn = f(sprintf('E3_mc_%s_part%d.mat', kind{1}, part));
            if exist(fn, 'file'), S = load(fn); res = [res, S.res]; end %#ok<AGROW>
        end
        if isempty(res), continue; end
        Fl = J.E2.(kind{1}).F; ev = J.E2.(kind{1}).ev;
        randn('state', 5); Z = randn(numel(ev), 200000); lim = ev' * Z .^ 2;     % law of N x excess in the limit
        Ns = unique([res.N]); T = [];
        for N = Ns
            r = res([res.N] == N); x = N * ([r.J] - G.J); st = isfinite(x);
            ok = [r.ok]; q = yg_quantile(x, [0.5 0.9]); xs = x(st);  % an unstable rule counts as +Inf in the quantiles
            T(end + 1, :) = [N, numel(r), mean(ok), mean(~st), mean(xs / N / G.J), mean(xs), std(xs) / sqrt(numel(xs)), ...
                mean(xs) / Fl, q, sum(strcmp({r.method}, 'scoring')) / numel(r), mean(x(st & logical(ok)))]; %#ok<AGROW>
        end
        J.E3.(kind{1}) = struct('tab', T, 'cols', {{'N', 'reps', 'converged', 'share unstable', ...
            'mean rel excess (stabilising)', 'N x mean excess (stabilising)', 'se', 'ratio to floor', ...
            'median N x excess', 'q90 N x excess', 'share by scoring', 'N x mean excess (converged, stabilising)'}}, 'floor', Fl, ...
            'lim_q', yg_quantile(lim, [0.5 0.9]), 'lim_mean', mean(lim), 'lim_sd', std(lim));
    end
    if exist(f('E4_coverage.mat'), 'file'), S = load(f('E4_coverage.mat')); J.E4 = S.E4; end
    if exist(f('E5_monitor.mat'), 'file'), S = load(f('E5_monitor.mat')); J.E5 = S.E5; end
    if exist(f('E6_critic.mat'), 'file'), S = load(f('E6_critic.mat')); J.E6 = rmfield(S.E6, {'acf', 'acf_sim'}); end
    if exist(f('E6_omega.mat'), 'file')
        S = load(f('E6_omega.mat')); o = S.E6o;
        J.E6o = struct('gam', o.gam, 'omega', o.omega, 'trM', o.trM, 'chk', o.chk, 'Nerr', o.err .* o.chk(:), ...
            'nr', o.nr, 'a0', o.a0, 't0', o.t0, 'infl_b', o.infl_b, 'infl_w', o.infl_w, 'Tl', o.Tl, ...
            'acm_max', max(max(abs(o.acm(2:end, :)))), 'acw_max', max(max(abs(o.acw(2:end, 1:end - 1)))), ...
            'acc_max', max(abs(o.acc(2:end))), 'band', 2 / sqrt(o.Tl), 'condT', o.condT);
    end
    if exist(f('E7_tail.mat'), 'file'), S = load(f('E7_tail.mat')); J.E7 = rmfield(S.E7, {'rho'}); end
    if exist(f('E8_window.mat'), 'file'), S = load(f('E8_window.mat')); J.E8 = S.R; end
    if exist(f('E8_window2.mat'), 'file'), S = load(f('E8_window2.mat')); J.E8b = S.R; end
    % E9: deep agents
    rr = {};
    for part = 1:4
        fn = f(sprintf('E9_deep_part%d.mat', part));
        if exist(fn, 'file'), S = load(fn); rr = [rr, S.res]; end %#ok<AGROW>
    end
    if ~isempty(rr)
        T = []; names = {};
        for i = 1:numel(rr)
            r = rr{i}; ru = r.run;
            T(end + 1, :) = [strcmp(ru.world, 'true'), ru.N, ru.rep, strcmp(ru.win, 'cur'), ru.seed, r.app / G.J, ...
                r.est / G.J, r.opt_world / G.J, r.opt_world_se / G.J, r.total / G.J, r.total_se / G.J, ...
                r.total_dir / G.J, r.total_dir_se / G.J, r.r2_window, r.r2_hidden, r.hist.loss(end), r.Jw / G.J]; %#ok<AGROW>
        end
        [~, o] = sortrows(T(:, [1 2 3 5]), [-1 2 3 4]); T = T(o, :);
        J.E9 = struct('tab', T, 'cols', {{'true world', 'N', 'rep', 'current reading', 'seed', 'approximation', ...
            'estimation', 'optimisation (world)', 'se', 'total', 'se', 'total direct', 'se direct', 'R2 window', ...
            'R2 window+hidden', 'last loss', 'J world / J*'}});
        % all errors are fractions of J*: the optimisation error is the excess of the network over the optimal
        % rule of its training world, in that world (for the delayed window it includes the approximation error)
        % the certificate (identity of Theorem 1 in the training world) during training: true world, three seeds
        % with the current reading, then the delayed window; columns are the checkpoints (training steps)
        ct = []; cs = [];
        for i = 1:numel(rr)
            ru = rr{i}.run;
            if ~strcmp(ru.world, 'true'), continue; end
            c = rr{i}.hist.ck; cs = c(:, 1)';
            ct(end + 1, :) = [~strcmp(ru.win, 'cur'), ru.seed, c(:, 2)' / G.J]; %#ok<AGROW>
        end
        if ~isempty(ct), ct = sortrows(ct, [1 2]); J.E9.cert_steps = cs; J.E9.cert = ct; end
    end
    % E9b: the clay salt in the window of a rule that departs from the belief rule
    if exist(f('E9b_r2dev.mat'), 'file'), S = load(f('E9b_r2dev.mat')); J.E9b = S.R; end
    % E10: landscape
    for w = 1:6
        fn = f(sprintf('E10_landscape_w%d.mat', w));
        if ~exist(fn, 'file'), continue; end
        S = load(fn); E = S.E; o = E.out;
        if numel(o) < 50, continue; end                       % the short trial runs are not reported
        ck = reshape([o.Jck], numel(E.ck), [])';               % starts x checkpoints
        exr = (ck - E.Js) / E.Js;
        lims = [E.lim(:, 1)', NaN(1, max(0, 3 - size(E.lim, 1)))];
        cnt = arrayfun(@(c) sum(E.mem == c), 1:size(E.lim, 1));
        he = cellfun(@(h) [h(1), h(end)], E.hess, 'UniformOutput', false); he = vertcat(he{:});
        J.E10.(sprintf('w%d', w)) = struct('name', E.ws.name, 'na', E.ws.na, 'nb', E.ws.nb, 'k0', E.ws.k0, ...
            'nstart', numel(o), 'nlim', size(E.lim, 1), 'lim', E.lim(:, 1)', 'lim_rel', (E.lim(:, 1)' - E.Js) / E.Js, ...
            'count', cnt, 'hess_minmax', he, 'gmax', max([o.gf]), 'J0_med', median([o.J0]), ...
            'pl_min', min([o.pl_min]), 'pl_med', median([o.pl_min]), 'ck', E.ck, 'ex_med', median(exr, 1), ...
            'ex_q10', yg_quantile(exr, 0.1), 'ex_q90', yg_quantile(exr, 0.9), 'spread', E.spread, 'nit_med', median([o.nit]));
        if isfield(E, 'repol'), J.E10.(sprintf('w%d', w)).repol = E.repol; end
        % for each limit: the rate root closest to a root shared by every reading polynomial
        % [real, imag, modulus, largest distance to the nearest reading root]; a distance near 0 with
        % modulus near 1 marks a cancelled factor on the unit circle (edge of the stabilising set)
        cf = NaN(size(E.lim, 1), 4); nyy = 2;
        for c = 1:size(E.lim, 1)
            x = o(E.lim(c, 2)).xf; bb = reshape(x(1:nyy * E.ws.nb), nyy, E.ws.nb); aa = x(nyy * E.ws.nb + 1:end)';
            rd = roots([1, -aa]); best = [NaN NaN NaN Inf];
            for r = rd.'
                dd = 0;
                for i = 1:nyy, dd = max(dd, min(abs(roots(bb(i, :)) - r))); end
                if dd < best(4), best = [real(r), imag(r), abs(r), dd]; end
            end
            cf(c, :) = best;
        end
        J.E10.(sprintf('w%d', w)).common_root = cf;
    end
    % E10b: the excess cost of a window rule as an exact quadratic form; the Hessian at the optimum
    if exist(f('E10b_hesswin.mat'), 'file')
        S = load(f('E10b_hesswin.mat')); J.E10b = S.E10b;
    end
    % E11: closure of the window class under policy improvement
    if exist(f('E11_closure.mat'), 'file')
        S = load(f('E11_closure.mat')); E11 = S.E11; rl = E11.rules; T = []; api = [];
        for i = 1:numel(rl)
            r = rl{i};
            T(end + 1, :) = [(r.J - G.J) / G.J, (r.Jimp - G.J) / G.J, (r.Jproj - G.J) / G.J, r.deg, r.r2k, r.r2q]; %#ok<AGROW>
            api(end + 1, :) = (r.Japi - G.J) / G.J; %#ok<AGROW>
        end
        J.E11 = struct('names', {cellfun(@(r) r.name, rl, 'UniformOutput', false)}, 'tab', T, 'cols', ...
            {{'excess', 'excess of the improvement', 'excess of its projection', 'McMillan degree', 'R2 k1 z', 'R2 q'}}, ...
            'api', api, 'hewer', E11.hewer, 'hseq', E11.hseq, 'chk_opt', E11.chk_opt);
    end
    yg_json(fullfile(here, 'res', 'years.json'), J);
    d = dir(fullfile(here, 'out', '*.log'));
    for i = 1:numel(d), copyfile(fullfile(here, 'out', d(i).name), fullfile(here, 'res', ['log_', d(i).name(1:end - 4), '.txt'])); end
    fprintf('collected into res/years.json\n');
end
