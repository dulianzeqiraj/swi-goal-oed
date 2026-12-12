function R = pb_exp_lab()
%PB_EXP_LAB  Experiment E3: the error of the analysis and of the end-members, the window of Proposition 1
%and the rule of Sect. 3.3.
%
%   X1  Lemma 2: tau(f) = sd_f(f)/J(f) has a single local minimum (it is quasi-convex) for 2000 random
%       cases: geometry (point, or a screen of 2 to 40 m), width w from 0.5 to 30 m and an error model with
%       rel 0.5 to 10 %, abs 0.1 to 10 mg/L, sdCf 0 to 10 mg/L and sdCs 0 to 1000 mg/L (log-uniform), on
%       4001 values of Phi^{-1}(f) in [-8, 8]. The window of the port (point) and of the supply screen in
%       fractions and in chloride for kappa = 0.25, 0.5 and 1.
%   X2  One sample of a port at 30 m: the depth of the mixing zone zeta ~ N(mu, 2.5^2) with mu uniform
%       in [10, 60] m over the twins (from saturated to fresh), u = zeta + nu (s = 1 m), and the measured
%       chloride drawn from the error model of PB_DRAW. The exact posterior of zeta is computed on a grid
%       (4001 points over +-12 sd, the likelihood of the measured value convolved with the law of nu); it is compared with the rule
%       of Sect. 3.3 (a reading inside the window, an event outside; Corollary 1), with the delta method
%       applied to every value ('delta': f_o clipped to [1e-6, 1 - 1e-6], noise s^2 + tau^2) and with the
%       plain transform ('plain': the same with noise s^2). Over 10000 twins, by the class of the sample
%       (inside the window, fresher, saltier): the mean absolute difference of the posterior means from
%       the exact ones, the ratio of the posterior standard deviations, the coverage of the 90 % intervals
%       for the true zeta and the Hellinger distance to the exact posterior.
%   The laboratory reports every value here (no reporting limits). Writes out/lab.mat.

    here = pb_setup(); P = pb_par(); tic;
    P.RL = [-Inf Inf];                                   % every value reported: the window alone is tested
    lg = fopen(fullfile(here, 'out', 'log_lab.txt'), 'w');
    say = @(varargin) fprintf_both(lg, varargin{:});
    rand('state', 31); randn('state', 31);
    % ------------------------------------------------------------------------------------------ X1
    nc = 2000; nmin = zeros(nc, 1); qg = linspace(-8, 8, 4001);
    for c = 1:nc
        if rand < 0.3, scr = struct('kind', 'point', 'z', 0);
        else, l = exp(log(2) + rand * log(20)); scr = struct('kind', 'box', 'z1', -l / 2, 'z2', l / 2); end
        w = exp(log(0.5) + rand * log(60));
        e = struct('Cf', 12.92, 'Cs', 21781, 'rel', exp(log(0.005) + rand * log(20)), 'abs', exp(log(0.1) + rand * log(100)), ...
                   'sdCf', 10 * rand, 'sdCs', 1000 * rand);
        [~, tauf] = pb_window(scr, w, 1, 0.5, e);
        t = tauf(mg_ncdf(qg));
        d = sign(diff(t)); d = d(d ~= 0);
        nmin(c) = sum(d(1:end-1) < 0 & d(2:end) > 0);
    end
    X1.nmin = [sum(nmin == 0), sum(nmin == 1), sum(nmin > 1)];
    say('X1  local minima of tau over %d random cases: none %d, one %d, more %d\n', nc, X1.nmin);
    kap = [0.25 0.5 1]; geo = {struct('kind', 'point', 'z', 30), struct('kind', 'box', 'z1', P.screen(1), 'z2', P.screen(2))};
    gname = {'port (point)', 'supply screen'};
    X1.kappa = kap; X1.f = zeros(2, 3, 2); X1.C = zeros(2, 3, 2); X1.u = zeros(2, 3, 2);
    dC = P.err.Cs - P.err.Cf;
    for g = 1:2
        for k = 1:3
            Wk = pb_window(geo{g}, P.w, P.s, kap(k), P.err);
            X1.f(g, k, :) = Wk.f; X1.C(g, k, :) = P.err.Cf + Wk.f * dC; X1.u(g, k, :) = Wk.u;
            say('    %-14s kappa %.2f: f in [%.3e, %.4f], chloride %6.1f to %7.0f mg/L, u in [%.2f, %.2f] m\n', gname{g}, kap(k), ...
                Wk.f, P.err.Cf + Wk.f * dC, Wk.u);
        end
    end
    % ------------------------------------------------------------------------------------------ X2
    scr = geo{1}; W = pb_window(scr, P.w, P.s, P.kappa, P.err);
    nt = 10000; sg = 2.5; s = P.s; e = P.err;
    mname = {'rule', 'delta', 'plain'}; how = {'window', 'delta', 'plain'};
    st = struct('dmean', zeros(nt, 3), 'sdr', zeros(nt, 3), 'cover', zeros(nt, 4), 'hell', zeros(nt, 3), 'cls', zeros(nt, 1));
    zg0 = linspace(-12, 12, 4001);
    for t = 1:nt
        mu = 10 + 50 * rand;
        zeta = mu + sg * randn;
        Co = pb_draw(zeta, scr, P);
        % exact posterior on a grid of zeta: likelihood of Co given u, integrated over nu
        zg = mu + sg * zg0; dz = zg(2) - zg(1);
        nk = ceil(8 * s / dz); kern = exp(-0.5 * ((-nk:nk) * dz / s).^2) / (sqrt(2 * pi) * s);
        ug = zg(1) + (-nk:numel(zg) - 1 + nk) * dz;
        fu = pb_fbar(ug, scr, P.w); Cu = e.Cf + fu * dC;
        sdu = sqrt((e.rel * Cu).^2 + e.abs^2 + (e.sdCf * (1 - fu)).^2 + (e.sdCs * fu).^2);
        lu = exp(-0.5 * ((Co - Cu) ./ sdu).^2) ./ sdu;
        lz = (conv(lu, kern, 'valid') * dz)';
        pz = exp(-0.5 * ((zg - mu) / sg).^2)' .* lz; pz = pz / (sum(pz) * dz);
        mex = sum(zg' .* pz) * dz; sex = sqrt(sum((zg' - mex).^2 .* pz) * dz);
        cdf = cumsum(pz) * dz;
        lo = interp1(cdf + (1:numel(cdf))' * 1e-15, zg, 0.05); hi = interp1(cdf + (1:numel(cdf))' * 1e-15, zg, 0.95);
        st.cover(t, 4) = zeta >= lo && zeta <= hi;
        for k = 1:3
            D = pb_rule(Co, scr, P, W, how{k});
            switch D.kind
                case 'lin'
                    v = s^2 + D.r; kk = sg^2 / (sg^2 + v);
                    m = mu + kk * (D.y - mu); sd = sqrt(sg^2 * v / (sg^2 + v));
                    pk = exp(-0.5 * ((zg - m) / sd).^2)' / (sqrt(2 * pi) * sd);
                    ci = m + 1.6449 * sd * [-1 1];
                    if k == 1, st.cls(t) = 1; end
                case 'box'
                    sv = sqrt(sg^2 + s^2);
                    T1 = pb_tmvn(mu, sv^2, D.lo, D.hi);
                    bb = sg^2 / sv^2;
                    m = mu + bb * (T1.mean - mu); sd = sqrt(sg^2 - bb * sg^2 + bb^2 * T1.cov);
                    pv = (mg_ncdf((D.hi - zg) / s) - mg_ncdf((D.lo - zg) / s))' .* exp(-0.5 * ((zg - mu) / sg).^2)';
                    pk = pv / (sum(pv) * dz);
                    ck = cumsum(pk) * dz;
                    ci = [interp1(ck + (1:numel(ck))' * 1e-15, zg, 0.05), interp1(ck + (1:numel(ck))' * 1e-15, zg, 0.95)];
                    if k == 1, st.cls(t) = 2 + isinf(D.lo); end          % 2: fresher (u >= lo), 3: saltier
                otherwise
                    m = mu; sd = sg; pk = exp(-0.5 * ((zg - mu) / sg).^2)' / (sqrt(2 * pi) * sg); ci = mu + 1.6449 * sg * [-1 1];
                    if k == 1, st.cls(t) = 4; end
            end
            st.dmean(t, k) = abs(m - mex); st.sdr(t, k) = sd / sex;
            st.cover(t, k) = zeta >= ci(1) && zeta <= ci(2);
            st.hell(t, k) = sqrt(max(0, 1 - sum(sqrt(pk .* pz)) * dz));
        end
    end
    cname = {'inside the window', 'fresher (event)', 'saltier (event)', 'no information'};
    X2 = struct('names', {mname}, 'classes', {cname}, 'n', zeros(1, 4), 'dmean', zeros(4, 3), 'sdr', zeros(4, 3), ...
                'cover', zeros(4, 4), 'hell', zeros(4, 3));
    say('X2  one sample of a port at 30 m, %d twins (methods: rule, delta, plain; coverage also for the exact posterior)\n', nt);
    for c = 1:4
        I = st.cls == c; X2.n(c) = sum(I);
        if ~any(I), continue; end
        X2.dmean(c, :) = mean(st.dmean(I, :), 1); X2.sdr(c, :) = median(st.sdr(I, :), 1);
        X2.cover(c, :) = mean(st.cover(I, :), 1); X2.hell(c, :) = mean(st.hell(I, :), 1);
        say('    %-18s n = %5d  |mean - exact| %s m  sd/sd_exact %s  coverage %s (exact %.3f)  Hellinger %s\n', cname{c}, X2.n(c), ...
            mat2str(X2.dmean(c, :), 3), mat2str(X2.sdr(c, :), 3), mat2str(X2.cover(c, 1:3), 3), X2.cover(c, 4), mat2str(X2.hell(c, :), 3));
    end
    X2.all_cover = mean(st.cover, 1); X2.all_hell = mean(st.hell, 1); X2.all_dmean = mean(st.dmean, 1);
    say('    all twins: coverage %s (exact %.3f), Hellinger %s, |mean - exact| %s m\n', mat2str(X2.all_cover(1:3), 3), X2.all_cover(4), ...
        mat2str(X2.all_hell, 3), mat2str(X2.all_dmean, 3));
    R = struct('X1', X1, 'X2', X2, 'W', W, 'time', toc);
    say('time %.0f s\n', R.time);
    fclose(lg);
    save(fullfile(here, 'out', 'lab.mat'), 'R');
end

function fprintf_both(fid, varargin)
    fprintf(varargin{:}); fprintf(fid, varargin{:});
end
