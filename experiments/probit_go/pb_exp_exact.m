function R = pb_exp_exact()
%PB_EXP_EXACT  Experiment E1: the exact posterior of Theorem 1 against computations that do not use it.
%
%   X1  Two states (the interface at 1 km and at the supply well, prior from PB_SYSTEM), one reading and
%       three events (above, below and between two bounds). The density of Theorem 1(ii) is integrated on
%       a grid of 2001 x 2001 points over +-9 standard deviations (trapezoidal rule, spectrally accurate
%       for this smooth integrand); the mean, covariance, evidence and the distribution function of the
%       goal at three thresholds are compared with the representation (PB_POST, PB_GOALCDF).
%   X2  The whole aquifer (N = 208 states), one campaign of the network 'all' (15 ports and the supply
%       well) drawn from a twin: the posterior mean and standard deviation of the four depths, of two
%       heads and of the abstraction E, the probability that the next pumped sample exceeds 250 mg/L, and
%       the evidence, from PB_POST against likelihood weighting of 1e8 draws of the prior (the states
%       that the data and the goals touch are drawn from their joint prior marginal, which is exact).
%   X3  The truncated law of X2 (q events): probability, mean and covariance from the separation of
%       variables with n = 256 to 16384 lattice points per replicate, against rejection sampling of 4e7
%       draws; and the closed form for q = 1 (Corollary 1).
%   Writes out/exact.mat.

    here = pb_setup(); P = pb_par(); tic;
    lg = fopen(fullfile(here, 'out', 'log_exact.txt'), 'w');
    say = @(varargin) fprintf_both(lg, varargin{:});
    randn('state', 11); rand('state', 11);
    Z = pb_system(P); N = Z.N; s = P.s;
    flim = (P.Clim - P.err.Cf) / (P.err.Cs - P.err.Cf);
    scrS = struct('kind', 'box', 'z1', P.screen(1), 'z2', P.screen(2));
    Tlim = pb_tinv(flim, scrS, P.w);
    % ---------------------------------------------------------------------------------------- X1
    i2 = Z.iz([3 4]); P2 = Z.P0(i2, i2); mu2 = [0; 0];
    lin = struct('H', [1 0], 'y', 1.2, 'R', s^2 + 0.3^2);
    lat = struct('G', [1 0; 0 1; 0 1], 'T', s^2 * eye(3), 'lo', [-2.0; -Inf; -1.5], 'hi', [Inf; 2.5; 3.0]);
    o1 = struct('n', 65536, 'rep', 32);
    Q = pb_post(mu2, P2, lin, lat, o1);
    tq = [-1 0.5 2];
    Fr = pb_goalcdf(Q, [0 1], tq, 0, o1);
    Qk = pb_post(mu2, P2, lin, lat, struct('n', 16384, 'rep', 16, 'keep', true));
    Fp = pb_goalcdf(Qk, [0 1], tq, 0, struct('rep', 'points'));
    % grid quadrature of the density N(x; mu, P) N(y; Hx, R) prod_j [Phi((hi - g x)/s) - Phi((lo - g x)/s)]:
    % trapezoidal rule in both directions for the moments and the evidence (spectrally accurate: the
    % integrand is smooth and negligible at the edges); for Pr{b <= t} the rule in b is Simpson's on [-9 sd, t]
    sd = sqrt(diag(P2)); ng = 2001;
    a = linspace(-9 * sd(1), 9 * sd(1), ng); b = linspace(-9 * sd(2), 9 * sd(2), ng);
    ldens = @(X) logdens(X, P2, lin, lat, s);
    [Aa, Bb] = meshgrid(a, b); X = [Aa(:)'; Bb(:)'];
    lp = ldens(X);
    da = a(2) - a(1); db = b(2) - b(1);
    mx = max(lp); wq = exp(lp - mx);
    Zq = sum(wq) * da * db; logZq = mx + log(Zq);
    wq = wq / sum(wq);
    mq = X * wq'; Cq = (X - mq) .* wq * (X - mq)';
    Fq = zeros(size(tq));
    for k = 1:numel(tq)
        bb = linspace(-9 * sd(2), tq(k), ng); [Aa, Bb] = meshgrid(a, bb);
        Wk = reshape(exp(ldens([Aa(:)'; Bb(:)']) - mx), ng, ng);       % rows: b, columns: a
        mb = sum(Wk, 2) * da;                                           % marginal in b (up to exp(mx))
        hb = bb(2) - bb(1); sw = [1, repmat([4 2], 1, (ng - 3) / 2), 4, 1] * hb / 3;
        Fq(k) = sw * mb / Zq;
    end
    X1.mean = Q.mean; X1.mean_q = mq; X1.cov = Q.cov; X1.cov_q = Cq;
    X1.logZ = Q.logZ; X1.logZ_q = logZq; X1.F = Fr; X1.F_points = Fp; X1.F_q = Fq; X1.t = tq;
    X1.err_mean = max(abs(Q.mean - mq)) / max(sqrt(diag(Cq)));
    X1.err_cov = max(abs(Q.cov(:) - Cq(:))) / max(diag(Cq));
    X1.err_logZ = abs(Q.logZ - logZq);
    X1.err_F = max(abs(Fr - Fq)); X1.err_Fp = max(abs(Fp - Fq));
    X1.rse = Q.tm.rse; X1.se_mean = abs(Q.B) * Q.tm.se_mean;
    say('X1  two states, one reading, three events (grid quadrature of the density of Theorem 1(ii))\n');
    say('    mean  representation %s  grid %s\n', mat2str(Q.mean', 10), mat2str(mq', 10));
    say('    sd    representation %s  grid %s\n', mat2str(sqrt(diag(Q.cov))', 10), mat2str(sqrt(diag(Cq))', 10));
    say('    log evidence  representation %.10f  grid %.10f\n', Q.logZ, logZq);
    say('    Pr{goal <= t} at t = %s: MVN ratio %s, points %s, grid %s\n', mat2str(tq), mat2str(Fr, 8), mat2str(Fp, 8), mat2str(Fq, 8));
    say('    largest differences: mean %.1e sd, covariance %.1e, log evidence %.1e, CDF %.1e (points %.1e)\n', ...
        X1.err_mean, X1.err_cov, X1.err_logZ, X1.err_F, X1.err_Fp);
    say('    standard error of the lattice estimate of the mean: %s; relative standard error of Pr: %.1e\n', mat2str(X1.se_mean', 2), X1.rse);
    % ---------------------------------------------------------------------------------------- X2
    net = pb_net(P, 'all'); ns = numel(net.well);
    W = cell(1, ns); for k = 1:ns, W{k} = pb_window(net.scr{k}, P.w, P.s, P.kappa, P.err); end
    L0 = mg_factor(Z.P0);
    randn('state', 4); rand('state', 4);              % a twin whose supply well is close to the limit
    x = L0 * randn(size(L0, 2), 1);
    [lin, lat, info] = pb_campaign(x, Z, P, net, 'window', W);
    Q = pb_post(zeros(N, 1), Z.P0, lin, lat, struct('n', 16384, 'rep', 16));
    c1 = floor(1000 / Z.T.dx) + 1; c2 = floor(1500 / Z.T.dx) + 1; jE = Z.S.idx.E;
    sel = [Z.iz, c1, c2, jE];                          % the states that the data and the goals touch
    Vg = zeros(N, 1); Vg(Z.iz(4)) = 1;
    Pal = pb_goalcdf(Q, Vg, Tlim - Z.zbar(4), s^2, struct('n', 16384, 'rep', 16));
    ex_mean = Q.mean(sel); ex_sd = sqrt(diag(Q.cov(sel, sel)));
    % brute force: the joint prior of x(sel), likelihood weights of the readings, indicators of the events
    Ps = Z.P0(sel, sel); Ls = chol(Ps, 'lower'); ns_ = numel(sel);
    Hs = lin.H(:, sel); Gs = lat.G(:, sel); Rv = diag(lin.R); nl = numel(lin.y); nq = numel(lat.lo);
    M = 1e8; chunk = 1e6; nch = M / chunk;
    S0 = 0; S1 = zeros(ns_, 1); S2 = zeros(ns_, 1); SA = 0; SW2 = 0; S1c = zeros(ns_, nch); S0c = zeros(1, nch); SAc = zeros(1, nch);
    randn('state', 2); rand('state', 2);
    for c = 1:nch
        X = Ls * randn(ns_, chunk);
        lw = -0.5 * sum((lin.y - Hs * X).^2 ./ Rv, 1);
        U = Gs * X + s * randn(nq, chunk);
        in = all(U >= lat.lo & U <= lat.hi, 1);
        w = exp(lw) .* in;
        al = (X(4, :) + s * randn(1, chunk)) <= Tlim - Z.zbar(4);
        S0 = S0 + sum(w); S1 = S1 + X * w'; S2 = S2 + (X.^2) * w'; SA = SA + sum(w .* al); SW2 = SW2 + sum(w.^2);
        S0c(c) = sum(w); S1c(:, c) = X * w'; SAc(c) = sum(w .* al);
    end
    bf_mean = S1 / S0; bf_sd = sqrt(S2 / S0 - bf_mean.^2); bf_al = SA / S0;
    ess = S0^2 / SW2;
    % standard errors from the batch means of the chunks (ratio estimators)
    mc = S1c ./ S0c; se_mean = std(mc, 0, 2) / sqrt(nch);
    se_al = std(SAc ./ S0c) / sqrt(nch);
    lognorm = -0.5 * sum(log(2 * pi * Rv));
    bf_logZ = lognorm + log(S0 / M);
    se_logZ = std(S0c / chunk) / sqrt(nch) / (S0 / M);
    X2 = struct('nlin', nl, 'nev', nq, 'kinds', {info.kind}, 'sel', sel, 'ex_mean', ex_mean, 'ex_sd', ex_sd, ...
                'bf_mean', bf_mean, 'bf_sd', bf_sd, 'se_mean', se_mean, 'z_mean', (ex_mean - bf_mean) ./ se_mean, ...
                'ex_alarm', Pal, 'bf_alarm', bf_al, 'se_alarm', se_al, 'z_alarm', (Pal - bf_al) / se_al, ...
                'ex_logZ', Q.logZ, 'bf_logZ', bf_logZ, 'se_logZ', se_logZ, 'z_logZ', (Q.logZ - bf_logZ) / se_logZ, ...
                'ess', ess, 'M', M, 'rse', Q.tm.rse, 'truth', Z.zbar' + x(Z.iz)', 'logp', Q.logp);
    say('X2  whole aquifer (N = %d), one campaign: %d readings, %d events (kinds %s)\n', N, nl, nq, ...
        strjoin(cellfun(@(c) c(1), info.kind, 'UniformOutput', false), ''));
    names = {'zeta 0.25 km', 'zeta 0.5 km', 'zeta 1 km', 'zeta supply', 'h 1 km', 'h 1.5 km', 'E'};
    for i = 1:ns_
        say('    %-12s exact %10.5f (sd %.5f)   weighting %10.5f +- %.5f (sd %.5f)   z = %5.2f\n', names{i}, ex_mean(i), ex_sd(i), ...
            bf_mean(i), se_mean(i), bf_sd(i), X2.z_mean(i));
    end
    say('    Pr{next pumped sample > 250 mg/L}: exact %.5f   weighting %.5f +- %.5f   z = %.2f\n', Pal, bf_al, se_al, X2.z_alarm);
    say('    log evidence: exact %.5f   weighting %.5f +- %.5f   z = %.2f   (effective sample size %.0f of %.0e)\n', ...
        Q.logZ, bf_logZ, se_logZ, X2.z_logZ, ess, M);
    % ---------------------------------------------------------------------------------------- X3
    mv = Q.mv; Sv = Q.Sv; lo = lat.lo; hi = lat.hi; q = numel(mv);
    Lv = chol(Sv, 'lower'); Mr = 4e7; ck = 1e6; acc = 0; s1 = zeros(q, 1); s2 = zeros(q); randn('state', 3);
    for c = 1:Mr / ck
        V = mv + Lv * randn(q, ck); in = all(V >= lo & V <= hi, 1);
        acc = acc + sum(in); s1 = s1 + sum(V(:, in), 2); s2 = s2 + V(:, in) * V(:, in)';
    end
    pr = acc / Mr; mr = s1 / acc; cr = s2 / acc - mr * mr';
    pr_se = sqrt(pr * (1 - pr) / Mr); mr_se = sqrt(diag(cr) / acc);
    nn = [256 1024 4096 16384]; X3 = struct('n', nn, 'p', [], 'rse', [], 'dmean', [], 'dcov', [], 'time', []);
    for k = 1:numel(nn)
        rand('state', 4); t0 = tic;
        T = pb_tmvn(mv, Sv, lo, hi, struct('n', nn(k), 'rep', 16));
        X3.time(k) = toc(t0);
        X3.p(k) = T.p; X3.rse(k) = T.rse;
        X3.dmean(k) = max(abs(T.mean - mr) ./ mr_se);
        X3.dcov(k) = max(abs(T.cov(:) - cr(:))) / max(diag(cr));
    end
    X3.rej_p = pr; X3.rej_se = pr_se; X3.q = q; X3.Mr = Mr;
    % q = 1 closed form against the lattice
    T1 = pb_tmvn(0.3, 2.0, -0.5, 1.7); rand('state', 5);
    Tk = pb_tmvn(0.3, 2.0, -0.5, 1.7, struct('keep', true, 'n', 16384));
    X3.q1 = [T1.p, T1.mean, T1.cov; Tk.p, Tk.mean, Tk.cov];
    say('X3  the truncated law of X2 (q = %d): rejection with %.0e draws gives Pr = %.6f +- %.6f\n', q, Mr, pr, pr_se);
    for k = 1:numel(nn)
        say('    n = %5d x 16: Pr = %.6f (relative s.e. %.1e), largest |mean - rejection| = %.2f s.e., covariance %.1e, %.2f s\n', ...
            nn(k), X3.p(k), X3.rse(k), X3.dmean(k), X3.dcov(k), X3.time(k));
    end
    say('    q = 1: closed form p %.12f mean %.12f var %.12f; lattice p %.12f mean %.12f var %.12f\n', X3.q1');
    R = struct('X1', X1, 'X2', X2, 'X3', X3, 'Tlim', Tlim, 'time', toc);
    say('time %.0f s\n', R.time);
    fclose(lg);
    save(fullfile(here, 'out', 'exact.mat'), 'R');
end

function lp = logdens(X, P2, lin, lat, s)
% Log of the unnormalised posterior density of Theorem 1(ii) at the columns of X.
    Li = chol(P2, 'lower'); zz = Li \ X;
    lp = -0.5 * sum(zz.^2, 1) - sum(log(diag(Li))) - log(2 * pi);
    lp = lp - 0.5 * (lin.y - lin.H * X).^2 / lin.R - 0.5 * log(2 * pi * lin.R);
    for j = 1:size(lat.G, 1)
        gx = lat.G(j, :) * X;
        lp = lp + log(max(mg_ncdf((lat.hi(j) - gx) / s) - mg_ncdf((lat.lo(j) - gx) / s), realmin));
    end
end

function fprintf_both(fid, varargin)
    fprintf(varargin{:}); fprintf(fid, varargin{:});
end
