function vt_exp_deep(part, nparts)
%VT_EXP_DEEP  E9. Three errors of a deep pumping agent, measured exactly. A tanh network with a linear skip
%   reads the window of four past rates and five readings (or four past readings when the decision precedes
%   the reading) and is trained by back-propagation through time in a simulated world: the true aquifer, or
%   the physical model calibrated by maximum likelihood on N months of the operators' logs. Approximation
%   error: exact (Riccati); estimation error: exact cost of the world's optimal rule on the aquifer;
%   optimisation error: identity T1 in the training world (a certificate) and on the aquifer.
    here = vt_setup(); P = vt_par();
    if nargin < 1, part = 1; nparts = 1; end
    G = vt_lqg(P.A0, P.B0, P.C, P.V, P.Sw, P.Q, P.R); Js = G.J;
    L = vt_logged(P, struct('g', 1, 'sd_e', 0.1));
    sy = sqrt(diag(L.Hy * L.Sig * L.Hy' + L.Jy * L.N * L.Jy')); sq = sqrt(L.Hq * L.Sig * L.Hq' + L.Jq * L.N * L.Jq');
    Fp = P.A0 - P.B0 * G.K - G.Kp * P.C;
    Jdel = vt_cost_ctrl(P.A0, P.B0, P.C, P.V, P.Sw, P.Q, P.R, Fp, G.Kp, -G.K, zeros(1, 2));
    runs = {};
    for s = 1:3, runs{end + 1} = struct('world', 'true', 'N', 0, 'rep', 0, 'win', 'cur', 'seed', s); end
    runs{end + 1} = struct('world', 'true', 'N', 0, 'rep', 0, 'win', 'del', 'seed', 1);
    for N = [120 600 2400], for r = 1:3, runs{end + 1} = struct('world', 'phys4', 'N', N, 'rep', r, 'win', 'cur', 'seed', 10 + r); end, end
    o = struct('steps', 3000, 'Bc', 64, 'T', 240, 'lr0', 3e-3, 'lr1', 3e-5, 'clip', 50, 'ck', 250);
    res = {}; tic;
    for i = part:nparts:numel(runs)
        r = runs{i};
        if strcmp(r.win, 'cur'), k0 = 0; nb = 5; else, k0 = 1; nb = 4; end
        sc = [repmat(sy, nb, 1); repmat(sq, 4, 1)];
        if strcmp(r.world, 'true'), A = P.A0; B = P.B0; th = P.th4;
        else
            [Y, Qp] = vt_simlog(L, r.N + 24, 1, 9e6 + 1e3 * r.N + r.rep);
            [th, info] = vt_mle(Y(:, :, 1), Qp(:, 1), P, 'phys4', 0.9 * P.th4, P.A0, P.B0, P.C, P.V, 24);
            [A, B] = vt_model(th, 'phys4', P.A0, P.B0);
        end
        Gw = vt_lqg(A, B, P.C, P.V, P.Sw, P.Q, P.R);
        Wd = struct('A', A, 'B', B, 'C', P.C, 'V', P.V, 'Sw', P.Sw, 'Q', P.Q, 'R', P.R, 'k0', k0, 'nb', nb, 'na', 4, ...
            'sc', sc, 'tb', 60, 'Sz0', Gw.S);
        Wt = Wd; Wt.A = P.A0; Wt.B = P.B0;
        est = vt_cost_ctrl(P.A0, P.B0, P.C, P.V, P.Sw, P.Q, P.R, Gw.F, Gw.Gc, Gw.Hc, Gw.Dc) - Js;
        net = vt_mlp_init(2 * nb + 4, 16, r.seed, 0.1);
        o.seed = 100 + r.seed;
        [net, hist] = vt_mlp_train(Wd, net, o);
        evw = vt_mlp_eval(net, Wd, Wd, struct('Bc', 64, 'T', 4200, 'tb', 200, 'seed', 500 + i));
        evt = vt_mlp_eval(net, Wd, Wt, struct('Bc', 64, 'T', 4200, 'tb', 200, 'seed', 900 + i));
        if strcmp(r.win, 'cur'), app = 0; else, app = Jdel - Js; end
        res{end + 1} = struct('run', r, 'th', th, 'Jw', Gw.J, 'app', app, 'est', est, 'opt_world', evw.ex_id, ...
            'opt_world_se', evw.se_id, 'total', evt.ex_id, 'total_se', evt.se_id, 'total_dir', evt.ex_dir, ...
            'total_dir_se', evt.se_dir, 'r2_window', evt.r2_window, 'r2_hidden', evt.r2_hidden, 'hist', hist, 'net', net); %#ok<AGROW>
        fprintf('[%s N %4d rep %d win %s seed %d] app %.3f%% est %.4f%% opt(world) %.4f%% +- %.4f; total %.4f%% +- %.4f (direct %.3f +- %.3f); R2 %.3f/%.3f (%.0f s)\n', ...
            r.world, r.N, r.rep, r.win, r.seed, 100 * app / Js, 100 * est / Js, 100 * evw.ex_id / Gw.J, 100 * evw.se_id / Gw.J, ...
            100 * evt.ex_id / Js, 100 * evt.se_id / Js, 100 * evt.ex_dir / Js, 100 * evt.se_dir / Js, evt.r2_window, evt.r2_hidden, toc);
        vt_flush();
    end
    save(fullfile(here, 'out', sprintf('E9_deep_part%d.mat', part)), 'res', 'Js', 'Jdel', '-v7');
end
