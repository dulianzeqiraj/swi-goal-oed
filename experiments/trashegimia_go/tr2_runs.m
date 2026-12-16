function tr2_runs(task)
%TR2_RUNS Full-run tests of the second part of TRASHËGIMIA-GO (the tasks are independent: one process each).
%   1, 2  twelve random logit-normal relic fields at the reference inflow QX with spread 0.5 (task 1) and 1.0
%         (task 2); fields 1-6 with horizontal correlation length 200 m, 7-12 with 1000 m; every field is
%         calibrated to the same sample by full runs (tr2_shapes);
%   3     twelve fields at QM + 0.5 (1-6: spread 0.5, 200 m; 7-12: spread 1.0, 1000 m);
%   4     the fields with the largest and the smallest caused share at QX (tr2_extreme);
%   5     the same with the 1985 record of the uniform field honoured within its error sd;
%   6, 7  the extreme fields at QM + 0.05 and at QM + 0.5.
%   Writes out/tr2_pts/run_<task>.mat. Needs out/tr2_manifold.mat (tr2_manifold).
here = tr2_setup(); out = fullfile(here, 'out'); pts = fullfile(out, 'tr2_pts'); t0 = tic;
M = load(fullfile(out, 'tr2_manifold.mat')); Qg = [M.P.Q];
Qs = [M.QX, M.QX, M.QM + 0.5, M.QX, M.QX, M.QM + 0.05, M.QM + 0.5];
[~, i] = min(abs(Qg - Qs(task))); P = M.P(i); Q = P.Q; a = P.a;
cfg = df_cfg(); cfg.tS = 2001.5; cfg.Qin = Q; B = tr_base(cfg); nS = B.nT; m = nnz(B.low);
dC = cfg.Cls - cfg.Clf; kf = M.target * dC / (cfg.Clf + M.target * dC);
xs = B.xs(B.low); zs = B.zs(B.low); %#ok<NASGU>
if task <= 3
    randn('state', 100 + task); %#ok<RAND>
    Z = [tr2_gauss(B, 200, 8, 6), tr2_gauss(B, 1000, 8, 6)]; ell = [200 * ones(1, 6), 1000 * ones(1, 6)];
    if task == 1, tau = 0.5 * ones(1, 12); elseif task == 2, tau = ones(1, 12); else, tau = [0.5 * ones(1, 6), ones(1, 6)]; end
    S = tr2_shapes(B, nS, M.target, P, Z, tau);
    for j = 1:12
        fprintf(['task %d field %2d (tau %.1f, ell %4d): median saturation %.4f (from the lever %.4f, %d runs), range %.3f to %.3f; ' ...
                 'caused share %.4f, from the levers %.4f (uniform %.4f); sample reproduced: %d\n'], task, j, tau(j), ell(j), S.a(j), S.aLin(j), ...
                 S.its(j), min(S.X(:, j)), max(S.X(:, j)), kf * S.kappa(j), kf * S.kappaLin(j), kf * P.kappa, S.ok(j));
    end
    sec = toc(t0); %#ok<NASGU>
    save('-v7', fullfile(pts, sprintf('run_%d.mat', task)), 'task', 'Q', 'a', 'S', 'Z', 'tau', 'ell', 'sec', 'xs', 'zs');
else
    opt = struct();
    if task == 5
        j = find(P.yrs == 1985); ob = P.well0(P.nR(j));
        opt.rec = struct('n', P.nR(j), 'ob', ob, 'tol', sqrt((0.1 * (cfg.Clf + ob * dC)) ^ 2 + 20 ^ 2) / dC);
    end
    Xmax = tr2_extreme(B, nS, M.target, +1, a * ones(m, 1), opt);
    Xmin = tr2_extreme(B, nS, M.target, -1, a * ones(m, 1), opt);
    nm = {'largest', 'smallest'}; XX = {Xmax, Xmin};
    for k = 1:2
        X = XX{k};
        fprintf(['task %d, Q %.4f, %s caused share: %.4f reached by full runs (sample restored: %d; first linear programme predicted %.4f; ' ...
                 'uniform %.4f); cells above 0.5: %d; mean saturation %.3f; steps %d, corrections %d; record violation %.2e\n'], task, Q, nm{k}, ...
                 kf * X.kappa, X.ok, kf * (1 - X.GnLin / M.target), kf * P.kappa, nnz(X.x > 0.5), mean(X.x), size(X.hist, 1) - 1, X.fx, max([0, X.recviol]));
    end
    sec = toc(t0); %#ok<NASGU>
    save('-v7', fullfile(pts, sprintf('run_%d.mat', task)), 'task', 'Q', 'a', 'Xmax', 'Xmin', 'sec', 'xs', 'zs');
end
fprintf('task %d: %.1f min\n', task, toc(t0) / 60);
end
