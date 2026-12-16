function R = tg_exp_detect()
%TG_EXP_DETECT  Experiment E2: alarms (Theorem 1 and Corollary 2).
%
%   Window of 60 daily readings, anomalies with onset on day 11 at their nominal amplitudes.
%   D1  Theorem 1: (a) the innovations of the Kalman filter, each whitened by the Cholesky factor of its
%       covariance, are the whitened data L^-1 y (Sigma = L L'), so that sum_k d_k' S_k^-1 d_k = f' Sigma^-1 f
%       for every anomaly; (b) twins of the full state-space model (20 000): the daily normalized innovation
%       square NIS_k follows chi2_m without anomaly, and its mean is m + a^2 d_k' S_k^-1 d_k under a storm.
%   D2  power at a false-alarm probability of 1 % over the window, exact laws: daily NIS alarm (level 1 %/60 a
%       day, independent days), NIS summed over the window chi2_(mn)(a^2 q), matched detector with known
%       onset chi2_1(a^2 q); and, by 20 000 twins of r = a u + w, the sequential scan over unknown onsets of
%       the anomaly's own type and over the whole dictionary, with thresholds set by 20 000 twins without
%       anomaly; days from the onset to the alarm.
%   D3  Corollary 2: matched information q(n) of an offset (piezometer 2) and of a drift (piezometer 3) after
%       n days, over a year, against the white-noise ceilings n / sigma^2 and sum_k (k dt)^2 / sigma^2 (Sigma >=
%       sigma^2 I); the days needed for power 0.9 at level 1 %, never fewer than the square law and the
%       cube-root law.
%   Writes out/detect.mat.

    here = tg_setup(); P = tg_par(); tic;
    lg = fopen(fullfile(here, 'out', 'log_detect.txt'), 'w');
    say = @(varargin) fprintf_both(lg, varargin{:});
    n = P.win_days; t0 = 11; nom = tg_nominal(P); alpha = 0.01;
    Z = tg_system(P); W = tg_window(Z, n); D = W.D; m = Z.m; J = numel(D.type);
    cls = cell(1, J); for j = 1:J, cls{j} = labof(D, j); end
    ucls = unique(cls, 'stable');
    sel = zeros(1, numel(ucls));
    for c = 1:numel(ucls), sel(c) = find(strcmp(cls, ucls{c}) & D.tau == t0); end
    % ------------------------------------------------------------------------------ D1 (a): the identity
    O = tg_innov(Z, Z.P0, D.F(:, sel), n);
    qb = W.q(sel); qk = sum(O.c, 1);
    R.D1.classes = ucls; R.D1.q_batch = qb; R.D1.q_innov = qk; R.D1.rel_err = max(abs(qk - qb) ./ qb);
    R.D1.W_err = max(max(abs(O.W - W.U(:, sel)))) / max(max(abs(W.U(:, sel))));
    say('D1 sum_k d_k''S_k^-1 d_k against f''Sigma^-1 f over %d anomalies: max rel err %.1e; whitened innovation signatures against L^-1 f: %.1e\n', ...
        numel(sel), R.D1.rel_err, R.D1.W_err);
    % ------------------------------------------------------------------- D1 (b): twins through the filter
    ntw = 20000; randn('seed', 51);
    Lq = mg_factor(Z.Qd); L0 = mg_factor(Z.P0);
    for a = [0, nom.surge]
        X = L0 * randn(size(L0, 2), ntw); xh = zeros(Z.N, ntw); nis = zeros(n, ntw); Ywh = zeros(n * m, ntw); Y = Ywh;
        for k = 1:n
            if k == t0, X(Z.j.surge, :) = X(Z.j.surge, :) + a; end
            X = Z.F * X + Lq * randn(size(Lq, 2), ntw);
            y = Z.H * X + Z.sig .* randn(m, ntw);
            xh = Z.F * xh; nu = y - Z.H * xh;
            wv = O.Lk{k} \ nu; nis(k, :) = sum(wv.^2, 1);
            xh = xh + O.K{k} * nu;
            Ywh((k - 1) * m + (1:m), :) = wv; Y((k - 1) * m + (1:m), :) = y;
        end
        if a == 0
            R.D1.white_err = max(max(abs(Ywh - W.L \ Y)));
            mu = mean(nis, 2); vv = var(nis, 0, 2);
            ks = 0; xs = sort(nis(:)); Fe = (1:numel(xs))' / numel(xs); Ft = gammainc(xs / 2, m / 2);
            ks = max(abs(Fe - Ft));
            R.D1.nis_mean = [min(mu), max(mu)]; R.D1.nis_var = [min(vv), max(vv)]; R.D1.ks = ks;
            say('D1 no anomaly: KF whitened innovations against L^-1 y, max abs diff %.1e; daily NIS mean in [%.3f, %.3f] (m = %d), variance in [%.2f, %.2f] (2m = %d); KS distance to chi2_%d %.4f (%d values)\n', ...
                R.D1.white_err, min(mu), max(mu), m, min(vv), max(vv), 2 * m, m, ks, numel(xs));
        else
            js = sel(strcmp(ucls, 'surge'));
            Oc = tg_innov(Z, Z.P0, D.F(:, js), n);
            th = m + a^2 * Oc.c; mu = mean(nis, 2); se = std(nis, 0, 2) / sqrt(ntw);
            R.D1.surge_mean_mc = mu'; R.D1.surge_mean_th = th'; R.D1.surge_z = max(abs(mu - th) ./ se);
            say('D1 storm %.1f m: daily mean NIS against m + a^2 d_k''S_k^-1 d_k, largest |difference|/se %.2f over %d days; peak %.1f (theory %.1f) on day %d\n', ...
                a, R.D1.surge_z, n, max(mu), max(th), find(th == max(th), 1));
        end
    end
    % ---------------------------------------------------------------------------- D2: power of the alarms
    cd = chi2inv_local(1 - alpha / n, m); cw = chi2inv_local(1 - alpha, n * m); c1 = mg_ninv(1 - alpha / 2)^2;
    Oall = tg_innov(Z, Z.P0, D.F(:, sel), n);
    U = W.U; q = W.q; nb = 5000; ntw = 20000;
    % thresholds of the sequential scans (all onsets up to day k) without anomaly
    randn('seed', 52);
    smax_all = zeros(1, ntw); smax_type = zeros(numel(ucls), ntw);
    for b = 1:ntw / nb
        r = randn(n * m, nb);
        [sa, st] = scan(U, q, r, n, m, D, cls, ucls);
        smax_all((b - 1) * nb + (1:nb)) = max(sa, [], 1);
        smax_type(:, (b - 1) * nb + (1:nb)) = squeeze(max(st, [], 2));
    end
    h_all = quantile_local(smax_all, 1 - alpha); h_type = zeros(numel(ucls), 1);
    for c = 1:numel(ucls), h_type(c) = quantile_local(smax_type(c, :), 1 - alpha); end
    say('D2 thresholds at a false alarm of 1%% in %d days: daily NIS %.2f, window NIS %.1f, matched %.2f, scan over the dictionary %.2f\n', ...
        n, cd, cw, c1, h_all);
    randn('seed', 53);
    for c = 1:numel(ucls)
        j = sel(c); ty = D.type{j}; a = nom.(ty); lam = a^2 * Oall.c(:, c);
        p_daily = 1 - prod(tg_ncx2cdf(cd * ones(n, 1), m, lam));
        p_window = 1 - tg_ncx2cdf(cw, n * m, sum(lam));
        p_match = 1 - tg_ncx2cdf(c1, 1, sum(lam));
        da = []; dt_ = []; dn = [];
        for b = 1:ntw / nb
            r = a * U(:, j) + randn(n * m, nb);
            [sa, st] = scan(U, q, r, n, m, D, cls, ucls);
            da = [da, first_alarm(sa, h_all)]; dt_ = [dt_, first_alarm(squeeze(st(c, :, :)), h_type(c))];
            nis = zeros(n, nb);
            for k = 1:n, nis(k, :) = sum(r((k - 1) * m + (1:m), :).^2, 1); end
            dn = [dn, first_alarm(nis, cd)];
        end
        R.D2(c) = struct('class', ucls{c}, 'amp', a, 'lambda', sum(lam), 'p_daily', p_daily, 'p_window', p_window, ...
                         'p_match', p_match, 'p_scan_type', mean(isfinite(dt_)), 'p_scan_all', mean(isfinite(da)), ...
                         'p_daily_mc', mean(isfinite(dn)), 'delay_type', median_finite(dt_ - t0), ...
                         'delay_all', median_finite(da - t0), 'delay_nis', median_finite(dn - t0));
        say('D2 %-9s a %6.3g lambda %8.1f | power: daily NIS %.3f (MC %.3f), window NIS %.3f, matched %.3f, scan own type %.3f, scan dictionary %.3f | median delay (days): NIS %g, own type %g, dictionary %g\n', ...
            ucls{c}, a, sum(lam), p_daily, R.D2(c).p_daily_mc, p_window, p_match, R.D2(c).p_scan_type, R.D2(c).p_scan_all, ...
            R.D2(c).delay_nis, R.D2(c).delay_type, R.D2(c).delay_all);
    end
    % power against the amplitude of a storm (for the figure)
    amps = [0.02 0.05 0.1 0.15 0.2 0.3 0.4 0.5 0.75 1];
    c = find(strcmp(ucls, 'surge')); lam1 = Oall.c(:, c);
    for k = 1:numel(amps)
        a = amps(k); lam = a^2 * lam1;
        R.D2curve.amp(k) = a;
        R.D2curve.daily(k) = 1 - prod(tg_ncx2cdf(cd * ones(n, 1), m, lam));
        R.D2curve.window(k) = 1 - tg_ncx2cdf(cw, n * m, sum(lam));
        R.D2curve.match(k) = 1 - tg_ncx2cdf(c1, 1, sum(lam));
        r = a * U(:, sel(c)) + randn(n * m, nb);
        [sa, st] = scan(U, q, r, n, m, D, cls, ucls);
        R.D2curve.scan_type(k) = mean(any(squeeze(st(c, :, :)) > h_type(c), 1));
        R.D2curve.scan_all(k) = mean(any(sa > h_all, 1));
    end
    say('D2 storm amplitude %s m: daily NIS %s, window NIS %s, matched %s, scan own type %s, scan dictionary %s\n', ...
        mat2str(amps), mat2str(R.D2curve.daily, 3), mat2str(R.D2curve.window, 3), mat2str(R.D2curve.match, 3), ...
        mat2str(R.D2curve.scan_type, 3), mat2str(R.D2curve.scan_all, 3));
    % --------------------------------------------------------------- D3: the square and cube-root laws
    ny = 365; sig = P.sig_obs; zz = (mg_ninv(1 - alpha / 2) + mg_ninv(0.9))^2;
    f = zeros(ny * m, 2);
    f((0:ny - 1) * m + 2, 1) = 1;                         % offset of piezometer 2 from day 1
    f((0:ny - 1) * m + 3, 2) = (1:ny) * P.dt;             % drift of piezometer 3 from day 1 (1 m/yr)
    Oy = tg_innov(Z, Z.P0, f, ny);
    qn = cumsum(Oy.c, 1); nn = (1:ny)';
    qw = [nn / sig^2, cumsum(((1:ny)' * P.dt).^2) / sig^2];
    R.D3.n = nn'; R.D3.q = qn'; R.D3.q_white = qw';
    sl = zeros(1, 2);
    for v = 1:2
        idx = 30:ny; pp = polyfit(log(nn(idx)), log(qn(idx, v)), 1); sl(v) = pp(1);
    end
    R.D3.slopes = sl;
    bo = [0.01 0.02 0.03 0.05]; bd = [0.05 0.1 0.2 0.4 0.8];
    for k = 1:numel(bo)
        nm_ = find(bo(k)^2 * qn(:, 1) >= zz, 1); if isempty(nm_), nm_ = NaN; end
        R.D3.offset(k) = struct('b', bo(k), 'n_model', nm_, 'n_white', ceil(zz * sig^2 / bo(k)^2));
    end
    for k = 1:numel(bd)
        nm_ = find(bd(k)^2 * qn(:, 2) >= zz, 1); if isempty(nm_), nm_ = NaN; end
        R.D3.drift(k) = struct('b', bd(k), 'n_model', nm_, 'n_white', ceil((3 * zz * sig^2 / (bd(k) * P.dt)^2)^(1 / 3)));
    end
    say('D3 log-log slopes of q(n) after 30 days: offset %.3f, drift %.3f; q(n)/white at n = 7, 30, 365: offset %s, drift %s\n', ...
        sl(1), sl(2), mat2str(qn([7 30 365], 1)' ./ qw([7 30 365], 1)', 3), mat2str(qn([7 30 365], 2)' ./ qw([7 30 365], 2)', 3));
    say('D3 days for power 0.9 at 1%%: offset %s m -> model %s, square law %s; drift %s m/yr -> model %s, cube-root law %s\n', ...
        mat2str(bo), mat2str([R.D3.offset.n_model]), mat2str([R.D3.offset.n_white]), mat2str(bd), ...
        mat2str([R.D3.drift.n_model]), mat2str([R.D3.drift.n_white]));
    R.seconds = toc; fclose(lg);
    save(fullfile(here, 'out', 'detect.mat'), 'R');
end

function [sa, st] = scan(U, q, r, n, m, D, cls, ucls)
% Sequential scans: on day k, max over onsets tau <= k of z^2/q computed on the readings up to day k,
% over the whole dictionary (sa, n-by-nb) and over each class (st, nclass-by-n-by-nb).
    J = size(U, 2); nb = size(r, 2); z = zeros(J, nb); qk = zeros(J, 1);
    sa = zeros(n, nb); st = zeros(numel(ucls), n, nb);
    cid = zeros(1, J); for c = 1:numel(ucls), cid(strcmp(cls, ucls{c})) = c; end
    for k = 1:n
        rows = (k - 1) * m + (1:m);
        z = z + U(rows, :)' * r(rows, :); qk = qk + sum(U(rows, :).^2, 1)';
        ok = D.tau <= k & qk' > 0;
        g = zeros(J, nb); g(ok, :) = z(ok, :).^2 ./ qk(ok);
        sa(k, :) = max(g, [], 1);
        for c = 1:numel(ucls)
            st(c, k, :) = max(g(cid == c, :), [], 1);
        end
    end
end

function d = first_alarm(s, h)
    d = inf(1, size(s, 2));
    for b = 1:size(s, 2)
        k = find(s(:, b) > h, 1); if ~isempty(k), d(b) = k; end
    end
end

function v = median_finite(x)
    x = x(isfinite(x)); if isempty(x), v = NaN; else, v = median(x); end
end

function x = quantile_local(v, p)
    v = sort(v(:)); x = v(max(1, ceil(p * numel(v))));
end

function x = chi2inv_local(p, k)
% Quantile of chi2_k by bisection on gammainc.
    lo = 0; hi = k + 20 * sqrt(2 * k) + 100;
    for it = 1:200
        mid = 0.5 * (lo + hi);
        if gammainc(mid / 2, k / 2) < p, lo = mid; else, hi = mid; end
    end
    x = 0.5 * (lo + hi);
end

function s = labof(D, j)
    if D.sensor(j) == 0, s = D.type{j}; else, s = sprintf('%s P%d', D.type{j}, D.sensor(j)); end
end

function fprintf_both(fid, varargin)
    fprintf(varargin{:}); fprintf(fid, varargin{:});
end
