function yg_exp_floor()
%YG_EXP_FLOOR  E2. The information floor (Theorem 2) with the exact Fisher information and cost Hessian
%   (Proposition 1): check against finite differences at several steps, the years of logs for 1% and 0.1%
%   excess, and the structure of the floor.
    here = yg_setup(); P = yg_par();
    G = yg_lqg(P.A0, P.B0, P.C, P.V, P.Sw, P.Q, P.R); Js = G.J;
    E2.Jstar = Js;
    L = yg_logged(P, struct('g', 1, 'sd_e', 0.1));
    kinds = {'phys4', 'phys8'};
    for ik = 1:2
        kind = kinds{ik};
        th = P.th4; if ik == 2, th = P.th8; end
        t0 = tic; I = yg_fisher(L, P, kind); tI = toc(t0);
        t0 = tic; [H, oh] = yg_hess(P, kind); tH = toc(t0);
        F = trace(oh.G / I);
        rel = [4e-3 2e-3 1e-3 5e-4 2.5e-4];
        fd = zeros(numel(rel), 4);
        for r = 1:numel(rel)
            h = rel(r) * max(abs(th), 0.02);
            Ifd = yg_hessfd(@(t) yg_nll_asym(t, L, P, kind), th, h);
            Hfd = yg_hessfd(@(t) yg_plugcost(t, P, kind), th, h);
            Ffd = 0.5 * trace(Hfd / Ifd);
            fd(r, :) = [rel(r), max(abs(Ifd(:) - I(:))) / max(abs(I(:))), max(abs(Hfd(:) - H(:))) / max(abs(H(:))), Ffd / (0.01 * Js) / 12];
            fprintf('%s FD step %.1e: rel err I %.2e, H %.2e, years %.3f (exact %.3f)\n', kind, fd(r, :), F / (0.01 * Js) / 12);
        end
        % structure: eigen-directions of I^{-1/2} G I^{-1/2}
        Ih = sqrtm(inv(I)); Ih = real(Ih + Ih') / 2;
        [U, Ev] = eig(Ih * oh.G * Ih); [ev, is] = sort(real(diag(Ev)), 'descend'); U = U(:, is);
        dirs = Ih * U;                                    % parameter directions (unnormalised)
        for c = 1:size(dirs, 2), dirs(:, c) = dirs(:, c) / norm(dirs(:, c)); if dirs(find(abs(dirs(:, c)) == max(abs(dirs(:, c))), 1), c) < 0, dirs(:, c) = -dirs(:, c); end, end
        Ii = inv(I);
        share = diag(oh.G) .* diag(Ii) / F;               % diagonal shares (cross terms are the rest)
        S.I = I; S.H = H; S.G = oh.G; S.F = F; S.years1 = F / (0.01 * Js) / 12; S.years01 = F / (0.001 * Js) / 12;
        S.fd = fd; S.tI = tI; S.tH = tH; S.ev = ev; S.dirs = dirs; S.share = share; S.crlb_sd10 = sqrt(diag(Ii) / 120);
        S.eigH = sort(eig(H)); S.eigI = sort(eig(I)); S.condI = cond(I);
        E2.(kind) = S;
        fprintf('%s: floor %.5f, years 1%% %.2f, 0.1%% %.1f; share of the first direction %.3f; cond(I) %.1f; times %.3f s, %.3f s\n', ...
            kind, F, S.years1, S.years01, ev(1) / sum(ev), cond(I), tI, tH);
    end
    % years for operators near-optimal and timid, three levels of unrecorded variation
    gs = [1 0.4]; sds = [0.03 0.1 0.3];
    tab = zeros(numel(gs) * numel(sds), 8);
    r = 0;
    for ig = 1:numel(gs)
        for is = 1:numel(sds)
            r = r + 1;
            Lx = yg_logged(P, struct('g', gs(ig), 'sd_e', sds(is)));
            I4 = yg_fisher(Lx, P, 'phys4'); I8 = yg_fisher(Lx, P, 'phys8');
            y4 = trace(E2.phys4.G / I4) / Js; y8 = trace(E2.phys8.G / I8) / Js;
            tab(r, :) = [gs(ig), sds(is), (Lx.J - Js) / Js, y4 / 0.01 / 12, y4 / 0.001 / 12, y8 / 0.01 / 12, y8 / 0.001 / 12, max(abs(eig(Lx.Phi)))];
            fprintf('g %.1f sd_e %.2f: operators %+.1f%%, years 1%%/0.1%%: phys4 %.1f / %.0f, phys8 %.1f / %.0f\n', tab(r, 1:7) .* [1 1 100 1 1 1 1]);
        end
    end
    E2.tab = tab;
    % pumping variance: sd of the action perturbation after N months
    E2.pump_sd = @(N) sqrt(E2.phys4.F / (N * G.W));
    E2.pump_sd_120 = sqrt(E2.phys4.F / (120 * G.W)); E2.W = G.W;
    E2 = rmfield(E2, 'pump_sd');
    save(fullfile(here, 'out', 'E2_floor.mat'), 'E2', '-v7');
end
