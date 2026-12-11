function yg_exp_r2dev()
%YG_EXP_R2DEV  E9b. How much of the filtered clay salt the window keeps when the rule departs from the belief
%   rule. On the records of the optimal rule the window of four past rates and the current and three past
%   readings carries z_{t|t} exactly (Theorem 6b). Let the rule be q_t = -K z_{t|t} + u_t, with u_t white or
%   AR(1) of coefficient rho; its excess is W E u_t^2 (Theorem 1). The share R^2 of the variance of the
%   filtered clay salt explained linearly by the window is computed exactly (yg_r2dev) on a grid of excess
%   costs, checked by Monte Carlo, and set against the deep agents of E9: on the aquifer at their measured
%   excess, and in their training world at their departure from the belief rule of that world.
    here = yg_setup(); P = yg_par();
    G = yg_lqg(P.A0, P.B0, P.C, P.V, P.Sw, P.Q, P.R); Js = G.J; e4 = [0 0 0 1];
    R.ex = logspace(-6, -1, 51); R.rho = [0 0.9 0.99];
    R.r2 = zeros(numel(R.ex), numel(R.rho));
    for j = 1:numel(R.rho)
        for i = 1:numel(R.ex)
            R.r2(i, j) = yg_r2dev(P, G, sqrt(R.ex(i) * Js / G.W), R.rho(j), e4, 4, 4);
        end
        fprintf('rho %.2f: R2 %.6f at 1e-4%%, %.4f at 0.01%%, %.4f at 0.1%%, %.4f at 1%%, %.4f at 10%% of J*\n', R.rho(j), R.r2(1, j), ...
            R.r2(21, j), R.r2(31, j), R.r2(41, j), R.r2(51, j));
    end
    % the window of the optimal rule, and the readings alone, for reference
    R.r2_opt = yg_r2dev(P, G, 0, 0, e4, 4, 4);
    % Monte Carlo check: 400 000 months, excess 0.7% of J*, white and slow departures
    T = 400000; tb = 500; R.mc = []; R.mc_T = T; R.mc_ex = 0.007;
    Lw = chol(P.Sw)'; Lv = chol(P.V)'; n = 4; ny = 2;
    for rho = [0 0.99]
        su = sqrt(R.mc_ex * Js / G.W); randn('state', 7);
        z = zeros(n, 1); zp = zeros(n, 1); u = 0; yl = zeros(ny, 3); ql = zeros(1, 4);
        X = zeros(T - tb, 13); c = zeros(T - tb, 1);
        for t = 1:T
            y = P.C * z + Lv * randn(ny, 1);
            zf = zp + G.M * (y - P.C * zp);
            u = rho * u + sqrt(1 - rho ^ 2) * su * randn;
            q = -G.K * zf + u;
            if t > tb, X(t - tb, :) = [y', reshape(yl, 1, []), ql, 1]; c(t - tb) = zf(4); end
            z = P.A0 * z + P.B0 * q + Lw * randn(n, 1); zp = P.A0 * zf + P.B0 * q;
            yl = [y, yl(:, 1:2)]; ql = [q, ql(1:3)];
        end
        b = X \ c; r = c - X * b;
        R.mc(end + 1, :) = [rho, 1 - mean(r .^ 2) / var(c, 1), yg_r2dev(P, G, su, rho, e4, 4, 4)];
        fprintf('Monte Carlo rho %.2f: R2 %.4f (exact %.4f)\n', R.mc(end, :));
    end
    % the deep agents of E9 (current reading) at their measured excess on the aquifer
    R.net = [];
    for part = 1:4
        fn = fullfile(here, 'out', sprintf('E9_deep_part%d.mat', part));
        if ~exist(fn, 'file'), continue; end
        S = load(fn);
        for k = 1:numel(S.res)
            r = S.res{k};
            if ~strcmp(r.run.win, 'cur'), continue; end
            su = sqrt(max(r.total, 0) / G.W);
            R.net(end + 1, :) = [strcmp(r.run.world, 'true'), r.run.N, r.run.seed, r.total / Js, r.r2_window, ...
                r.r2_hidden, yg_r2dev(P, G, su, 0, e4, 4, 4), yg_r2dev(P, G, su, 0.99, e4, 4, 4)];
        end
    end
    R.net = sortrows(R.net, [-1 2 3]);
    % the same in the training world of each agent: its filtered clay salt on its window, against its
    % departure from the belief rule of that world (the optimisation error); the evaluation of E9 is repeated
    % with its own seed, which reproduces the certificate of E9 exactly
    R.netw = []; np = 0;
    while exist(fullfile(here, 'out', sprintf('E9_deep_part%d.mat', np + 1)), 'file'), np = np + 1; end
    for part = 1:np
        S = load(fullfile(here, 'out', sprintf('E9_deep_part%d.mat', part)));
        for k = 1:numel(S.res)
            r = S.res{k}; i = part + np * (k - 1);                % run index of E9 (parts take every np-th run)
            if ~strcmp(r.run.win, 'cur'), continue; end
            if strcmp(r.run.world, 'true'), A = P.A0; B = P.B0; else, [A, B] = yg_model(r.th, 'phys4', P.A0, P.B0); end
            Gw = yg_lqg(A, B, P.C, P.V, P.Sw, P.Q, P.R);
            L = yg_logged(P, struct('g', 1, 'sd_e', 0.1));
            sy = sqrt(diag(L.Hy * L.Sig * L.Hy' + L.Jy * L.N * L.Jy')); sq = sqrt(L.Hq * L.Sig * L.Hq' + L.Jq * L.N * L.Jq');
            Wd = struct('A', A, 'B', B, 'C', P.C, 'V', P.V, 'Sw', P.Sw, 'Q', P.Q, 'R', P.R, 'k0', 0, 'nb', 5, 'na', 4, ...
                'sc', [repmat(sy, 5, 1); repmat(sq, 4, 1)], 'tb', 60, 'Sz0', Gw.S);
            ev = yg_mlp_eval(r.net, Wd, Wd, struct('Bc', 64, 'T', 4200, 'tb', 200, 'seed', 500 + i));
            Pw = P; Pw.A0 = A; Pw.B0 = B; su = sqrt(max(ev.ex_id, 0) / Gw.W);
            R.netw(end + 1, :) = [strcmp(r.run.world, 'true'), r.run.N, r.run.seed, ev.ex_id / Js, ...
                (ev.ex_id - r.opt_world) / Js, ev.r2_window, ev.r2_hidden, yg_r2dev(Pw, Gw, su, 0, e4, 4, 4), ...
                yg_r2dev(Pw, Gw, su, 0.99, e4, 4, 4)];
            fprintf('[%s N %4d seed %2d] optimisation %.4f%% (E9 %.4f%%); R2 in its world %.4f, white law %.4f, slow law %.4f\n', ...
                r.run.world, r.run.N, r.run.seed, 100 * ev.ex_id / Js, 100 * r.opt_world / Js, ev.r2_window, R.netw(end, 8), R.netw(end, 9));
        end
    end
    R.netw = sortrows(R.netw, [-1 2 3]);
    R.netw_cols = {'true world', 'N', 'seed', 'optimisation error / J* (training world)', 'difference from E9 / J*', ...
                   'R2 window (training world)', 'R2 window+hidden', 'R2 of a white departure of the same excess', ...
                   'R2 of a slow departure (rho 0.99)'};
    R.net_cols = {'true world', 'N', 'seed', 'excess on the aquifer / J*', 'R2 window', 'R2 window+hidden', ...
                  'R2 of a white departure of the same excess', 'R2 of a slow departure (rho 0.99)'};
    disp(R.net);
    save(fullfile(here, 'out', 'E9b_r2dev.mat'), 'R', '-v7');
end
