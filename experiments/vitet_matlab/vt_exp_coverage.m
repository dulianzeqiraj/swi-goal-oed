function vt_exp_coverage()
%VT_EXP_COVERAGE  E4. Coverage and the square-root law (Theorem 3). The operators' extra cost and the floor
%   of the logs they produce, for (i) detuning by a gain factor g, (ii) detuning along the steepest direction,
%   (iii) a white or slow recorded dither; equal-cost comparisons; the concentrability of the logs.
    here = vt_setup(); P = vt_par();
    G = vt_lqg(P.A0, P.B0, P.C, P.V, P.Sw, P.Q, P.R); Js = G.J; K = G.K; W = G.W;
    [~, oh] = vt_hess(P, 'phys4'); Gm = oh.G;
    sde = 0.1;
    L1 = vt_logged(P, struct('g', 1, 'sd_e', sde)); F1 = trace(Gm / vt_fisher(L1, P, 'phys4'));
    yr = @(F) F / (0.01 * Js) / 12;
    floorK = @(Kx) floorL(vt_logged(P, struct('K', Kx, 'sd_e', sde)), P, Gm);
    costK = @(Kx) (getJ(vt_logged(P, struct('K', Kx, 'sd_e', sde))) - L1.J) / Js;
    % (i) gain factor
    gs = [1 0.9999 0.999 0.998 0.995 0.99 0.98 0.97 0.95 0.92 0.9 0.85 0.8 0.75 0.7 0.65 0.6 0.55 0.5 0.45 0.4];
    sc = zeros(numel(gs), 3);
    for i = 1:numel(gs)
        sc(i, :) = [gs(i), costK(gs(i) * K), floorK(gs(i) * K)];
    end
    % (iii) dithers: extra cost W sd^2 exactly (colour-blind at the optimal gain)
    kap = [1e-5 3e-5 1e-4 3e-4 1e-3 3e-3 0.01 0.02 0.03 0.055 0.1 0.2];
    dw = zeros(numel(kap), 4); ds = dw;
    for i = 1:numel(kap)
        sd = sqrt(kap(i) * Js / W);
        Lw = vt_logged(P, struct('g', 1, 'sd_e', sde, 'sd_d', sd, 'phi', 0));
        Ls = vt_logged(P, struct('g', 1, 'sd_e', sde, 'sd_d', sd, 'phi', 0.98));
        dw(i, :) = [kap(i), sd, (Lw.J - L1.J) / Js, trace(Gm / vt_fisher(Lw, P, 'phys4'))];
        ds(i, :) = [kap(i), sd, (Ls.J - L1.J) / Js, trace(Gm / vt_fisher(Ls, P, 'phys4'))];
    end
    % (ii) steepest detuning direction: extra cost = Delta Mq Delta' + O(|Delta|^3), Mq = W Cov(o)
    Sigo = L1.Ho * L1.Sig * L1.Ho' + L1.Jo * L1.N * L1.Jo';
    Mq = W * Sigo; Mq = (Mq + Mq') / 2;
    h = 1e-4; gF = zeros(1, 4);
    for j = 1:4
        e = zeros(1, 4); e(j) = h;
        gF(j) = (floorK(K + e) - floorK(K - e)) / (2 * h);
    end
    dstar = -(gF / Mq); dstar = dstar / sqrt(dstar * Mq * dstar');      % unit extra cost per J* ... (see below)
    dK = -K / sqrt(K * Mq * K');
    rate_star = gF * dstar'; rate_g = gF * dK';
    % rays: Delta = sqrt(kappa J*) * d  (extra cost kappa J* to second order)
    ray = zeros(numel(kap), 5);
    for i = 1:numel(kap)
        t = sqrt(kap(i) * Js);
        ray(i, :) = [kap(i), costK(K + t * dstar), floorK(K + t * dstar), costK(K + t * dK), floorK(K + t * dK)];
    end
    % check of the second-order cost formula
    tchk = sqrt(1e-4 * Js);
    chk2 = [costK(K + tchk * dstar), 1e-4];
    % equal-cost comparisons
    budgets = [0.005 0.02 0.055];
    eq = zeros(numel(budgets), 6);
    for ib = 1:numel(budgets)
        b = budgets(ib);
        gq = bisect(@(g) costK(g * K) - b, 0.3, 1);
        tq = bisect(@(t) costK(K + t * dstar) - b, 0, 3);
        sd = sqrt(b * Js / W);
        Fw = trace(Gm / vt_fisher(vt_logged(P, struct('g', 1, 'sd_e', sde, 'sd_d', sd, 'phi', 0)), P, 'phys4'));
        Fs = trace(Gm / vt_fisher(vt_logged(P, struct('g', 1, 'sd_e', sde, 'sd_d', sd, 'phi', 0.98)), P, 'phys4'));
        eq(ib, :) = [b, gq, yr(floorK(gq * K)), yr(floorK(K + tq * dstar)), yr(Fw), yr(Fs)];
        fprintf('budget %.1f%%: gain %.3f -> %.2f y; steepest -> %.2f y; white dither -> %.2f y; slow dither -> %.2f y (none %.2f)\n', ...
            100 * b, gq, eq(ib, 3:6), yr(F1));
    end
    % coverage of the belief state: Gaussian concentrability sup d*/d_mu and KL(d* || d_mu)
    Ls = vt_logged(P, struct('g', 1, 'sd_e', 0));
    Sst = Ls.Ho * Ls.Sig * Ls.Ho' + Ls.Jo * Ls.N * Ls.Jo';
    % columns: g, concentrability, KL, smallest variance ratio v'Sg v / v'Sst v over directions v of the belief
    % (m, h, X, c), and that direction scaled to a largest entry of 1 with a positive soil-moisture entry
    cov = zeros(numel(gs), 8);
    for i = 1:numel(gs)
        Lg = vt_logged(P, struct('g', gs(i), 'sd_e', sde));
        Sg = Lg.Ho * Lg.Sig * Lg.Ho' + Lg.Jo * Lg.N * Lg.Jo';
        ev = eig(Sg - Sst);
        if min(ev) >= -1e-12, Cc = sqrt(det(Sg) / det(Sst)); else, Cc = Inf; end
        KL = 0.5 * (trace(Sg \ Sst) - 4 + log(det(Sg) / det(Sst)));
        [Vg, Dg] = eig((Sg + Sg') / 2, (Sst + Sst') / 2);
        [rmin, jm] = min(real(diag(Dg))); wv = real(Vg(:, jm)); wv = wv / max(abs(wv));
        if wv(1) < 0, wv = -wv; end
        cov(i, :) = [gs(i), Cc, KL, rmin, wv'];
    end
    E4.Jstar = Js; E4.F1 = F1; E4.years1 = yr(F1); E4.gs = gs; E4.scale = sc; E4.kap = kap; E4.dw = dw; E4.ds = ds;
    E4.Mq = Mq; E4.gradF = gF; E4.dstar = dstar; E4.dK = dK; E4.rate_star = rate_star; E4.rate_g = rate_g;
    E4.ray = ray; E4.chk2 = chk2; E4.eq = eq; E4.cov = cov; E4.W = W; E4.K = K;
    fprintf('floor rate per sqrt(extra cost): steepest %.4f, gain factor %.4f; second-order cost check %.3e vs %.3e\n', ...
        rate_star, rate_g, chk2(1), chk2(2));
    fprintf('steepest direction (unit cost) %s ; gain direction %s\n', mat2str(dstar, 4), mat2str(dK, 4));
    save(fullfile(here, 'out', 'E4_coverage.mat'), 'E4', '-v7');
end

function J = getJ(L)
    J = L.J;
end

function F = floorL(L, P, Gm)
    if ~L.stable, F = NaN; return; end
    try
        F = trace(Gm / vt_fisher(L, P, 'phys4'));
    catch
        F = NaN;
    end
end

function x = bisect(f, a, b)
    fa = f(a); fb = f(b);
    if sign(fa) == sign(fb), error('bisect: no sign change'); end
    for it = 1:80
        x = (a + b) / 2; fx = f(x);
        if sign(fx) == sign(fa), a = x; fa = fx; else, b = x; end
        if b - a < 1e-12, break; end
    end
end
