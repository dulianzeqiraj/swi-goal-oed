function vt_exp_tail()
%VT_EXP_TAIL  E7. The tail (Theorem 5): the level of the sentinel chloride exceeded in a fraction p of the
%   months, learned model-free (empirical quantile, as a quantile critic does) or by the physics (plug-in);
%   exceedance clustering tau_p by Plackett's identity; Monte Carlo check; the dry decade.
    here = vt_setup(); P = vt_par();
    L = vt_logged(P, struct('g', 1, 'sd_e', 0.1));
    G = vt_lqg(P.A0, P.B0, P.C, P.V, P.Sw, P.Q, P.R); Kop = G.K;
    sy = sqrt(vt_cov(L, L.Hy(2, :), L.Jy(2, :), L.Hy(2, :), L.Jy(2, :), 0));
    kmax = 4000; rho = zeros(kmax, 1);
    for k = 1:kmax, rho(k) = vt_cov(L, L.Hy(2, :), L.Jy(2, :), L.Hy(2, :), L.Jy(2, :), k) / sy ^ 2; end
    I = vt_fisher(L, P, 'phys4');
    lsig = @(th) 0.5 * log(sigy(P, th, Kop));
    g = zeros(4, 1); h = 1e-5;
    for j = 1:4, e = zeros(4, 1); e(j) = h; g(j) = (lsig(P.th4 + e) - lsig(P.th4 - e)) / (2 * h); end
    rel_phys = sqrt(g' * (I \ g));                        % relative sd of the plug-in level, per sqrt(month)
    ps = [0.1 0.03 0.01 0.003 0.001 1e-4];
    tab = zeros(numel(ps), 8);
    for i = 1:numel(ps)
        p = ps(i); z = vt_ninv(1 - p);
        c = vt_bvnup(z, rho);
        taup = 1 + 2 * sum(c) / (p * (1 - p));
        fz = exp(-z ^ 2 / 2) / sqrt(2 * pi);
        rel_free = sqrt(p * (1 - p) * taup) / (fz * z);
        yfree = (1.96 / 0.05) ^ 2 * rel_free ^ 2 / 12; yphys = (1.96 / 0.05) ^ 2 * rel_phys ^ 2 / 12;
        tab(i, :) = [p, z, taup, rel_free, rel_phys, yfree, yphys, yfree / yphys];
        fprintf('p %.4f (z %.2f): tau_p %.3f; relative sd per sqrt(month): empirical %.3f, physics %.4f; years for +-5%%: %8.1f vs %6.1f (ratio %.0f)\n', tab(i, :));
    end
    tau_y = 1 + 2 * sum(rho);
    % clay memory and operators: tau_p at p = 0.01
    accs = [0.95 0.99 0.995 0.999]; gs = [1 0.4];
    cl = zeros(numel(gs) * numel(accs), 5); r = 0;
    for ig = 1:numel(gs)
        for ia = 1:numel(accs)
            r = r + 1;
            Px = P; Px.A0(4, 4) = accs(ia);
            Lx = vt_logged(Px, struct('g', gs(ig), 'sd_e', 0.1));
            s2 = vt_cov(Lx, Lx.Hy(2, :), Lx.Jy(2, :), Lx.Hy(2, :), Lx.Jy(2, :), 0);
            rr = zeros(kmax, 1); Pk = eye(Lx.ns); D = Lx.Phi * Lx.Sig * Lx.Hy(2, :)' + Lx.Gam * Lx.N * Lx.Jy(2, :)';
            for k = 1:kmax, rr(k) = Lx.Hy(2, :) * Pk * D / s2; Pk = Lx.Phi * Pk; end
            z = vt_ninv(0.99);
            cl(r, :) = [gs(ig), accs(ia), 1 + 2 * sum(vt_bvnup(z, rr)) / (0.01 * 0.99), 1 + 2 * sum(rr), 1 / (1 - max(abs(eig(Lx.Phi))))];
            fprintf('g %.1f clay %.3f: tau_0.01 %.2f, tau of the chloride %.2f, relaxation %.0f months\n', cl(r, :));
        end
    end
    % Monte Carlo: N = 600 months; empirical quantile and plug-in quantile (likelihood on the same record)
    N = 600; reps = 200; t0 = 24;
    [Y, Qp] = vt_simlog(L, N + t0, reps, 909);
    qe = zeros(reps, 2); qp = zeros(reps, 2); zz = vt_ninv(1 - [0.1 0.01]);
    for r = 1:reps
        yy = sort(Y(2, t0 + 1:end, r));
        qe(r, :) = yy(ceil((1 - [0.1 0.01]) * N));
        th = vt_mle(Y(:, :, r), Qp(:, r), P, 'phys4', 0.9 * P.th4, P.A0, P.B0, P.C, P.V, t0);
        qp(r, :) = zz * sqrt(sigy(P, th, Kop));
    end
    mc = [std(qe) ./ (zz * sy); std(qp) ./ (zz * sy)];
    pred = [sqrt(tab(1, 4) ^ 2 / N), sqrt(tab(3, 4) ^ 2 / N); rel_phys / sqrt(N), rel_phys / sqrt(N)];
    fprintf('Monte Carlo, %d months: relative sd of the 10%% and 1%% levels: empirical %.3f %.3f (predicted %.3f %.3f); plug-in %.4f %.4f (predicted %.4f)\n', ...
        N, mc(1, :), pred(1, :), mc(2, :), pred(2, 1));
    % the dry decade: mean recharge deficit of one standard deviation of the forcing of the soil moisture
    dm = -0.5; ell = vt_ninv(0.99) * sy;
    [pt, Edec] = drydecade(L, dm, ell, sy);
    fp = @(th) drymodel(P, th, Kop, dm, ell);
    gp = zeros(4, 2);
    for j = 1:4, e = zeros(4, 1); e(j) = 1e-5; gp(j, :) = (fp(P.th4 + e) - fp(P.th4 - e)) / 2e-5; end
    v0 = fp(P.th4);
    rel_dry = sqrt(diag(gp' * (I \ gp)))' ./ v0;
    ydry = (1.96 / 0.1) ^ 2 * rel_dry .^ 2 / 12;
    fprintf('dry decade (recharge deficit 0.5): exceedance of the 1%% level in month 120: %.3f; expected months above in the decade %.1f (normal climate %.1f); physics years for +-10%%: %.2f, %.2f\n', ...
        pt(end), Edec, 1.2, ydry);
    E7.sy = sy; E7.tau_y = tau_y; E7.tab = tab; E7.rel_phys = rel_phys; E7.cl = cl; E7.mc = mc; E7.pred = pred; E7.Nmc = N; E7.reps = reps;
    E7.pt = pt; E7.Edec = Edec; E7.ydry = ydry; E7.rel_dry = rel_dry; E7.dm = dm; E7.rho = rho(1:600);
    save(fullfile(here, 'out', 'E7_tail.mat'), 'E7', '-v7');
end

function v = sigy(P, th, Kop)
    [A, B] = vt_model(th, 'phys4', P.A0, P.B0);
    L = vt_logged(P, struct('A', A, 'B', B, 'Aop', P.A0, 'Bop', P.B0, 'K', Kop, 'sd_e', 0.1));
    v = vt_cov(L, L.Hy(2, :), L.Jy(2, :), L.Hy(2, :), L.Jy(2, :), 0);
end

function [pt, Edec] = drydecade(L, dm, ell, sy)
    mu = zeros(L.ns, 1); pt = zeros(120, 1);
    for t = 1:120
        mu = L.Phi * mu + L.Gam(:, 1) * dm;               % mean forcing of the soil moisture
        pt(t) = 1 - vt_ncdf((ell - L.Hy(2, :) * mu) / sy);
    end
    Edec = sum(pt);
end

function v = drymodel(P, th, Kop, dm, ell)
    [A, B] = vt_model(th, 'phys4', P.A0, P.B0);
    L = vt_logged(P, struct('A', A, 'B', B, 'Aop', P.A0, 'Bop', P.B0, 'K', Kop, 'sd_e', 0.1));
    sy = sqrt(vt_cov(L, L.Hy(2, :), L.Jy(2, :), L.Hy(2, :), L.Jy(2, :), 0));
    [pt, Edec] = drydecade(L, dm, ell, sy);
    v = [pt(end), Edec];
end
