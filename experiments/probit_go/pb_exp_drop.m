function R = pb_exp_drop()
%PB_EXP_DROP  Experiment E5: what dropping, clipping or substituting censored samples costs (Proposition 2).
%
%   X1  One depth zeta ~ N(0, 2.5^2), one sample u = zeta + nu (s = 1 m) censored when u > t (fresher than
%       the window), t set so that 10, 25, 50, 75 or 90 % of the samples are censored. Over 1e6 twins and
%       conditionally on censoring: the mean error, the root mean square error and the coverage of the
%       90 % interval of the exact posterior (Corollary 1), of the prior (the sample dropped), of the
%       reading u = t (clipped) and of the reading u = t + 0.72 m (the value of half the lower edge of the
%       window of a port, substituted); the mean errors and the posterior variances against the formulas of
%       Proposition 2.
%   X2  The whole aquifer, one campaign of the network 'all', 2000 twins: the depth at the supply well and
%       the probability that its next sample exceeds 250 mg/L, from the exact posterior, with the events
%       dropped and with every event clipped at its bound (as a reading with noise s^2): mean error, root
%       mean square error and coverage of the 90 % interval of the depth, Brier score of the probability.
%   Writes out/drop.mat.

    here = pb_setup(); P = pb_par(); tic;
    lg = fopen(fullfile(here, 'out', 'log_drop.txt'), 'w');
    say = @(varargin) fprintf_both(lg, varargin{:});
    rand('state', 51); randn('state', 51);
    % ------------------------------------------------------------------------------------------ X1
    sg = 2.5; s = P.s; su = sqrt(sg^2 + s^2); r2 = sg^2 / su^2; d_sub = 0.72; nt = 1e6;
    pc = [0.10 0.25 0.50 0.75 0.90];
    zeta = sg * randn(1, nt); u = zeta + s * randn(1, nt);
    mname = {'exact', 'dropped', 'clipped', 'substituted'};
    X1 = struct('pc', pc, 'names', {mname}, 'bias', zeros(5, 4), 'rmse', zeros(5, 4), 'cover', zeros(5, 4), ...
                'bias_formula', zeros(5, 4), 'var', zeros(5, 4), 'var_exact', zeros(5, 1));
    say('X1  one sample censored above t; conditionally on censoring (1e6 twins): mean error / formula, rms error, coverage of 90 %%\n');
    for k = 1:numel(pc)
        a = mg_ninv(1 - pc(k)); t = a * su;
        cen = u > t; zc = zeta(cen); n = sum(cen);
        lam = npdf(a) / (1 - mg_ncdf(a));
        Eu = su * lam;                                  % E[u | u > t]
        Vu = su^2 * (1 + a * lam - lam^2);              % Var[u | u > t]
        mex = r2 * Eu; vex = sg^2 * (1 - r2) + r2^2 * Vu;
        % exact posterior interval: zeta = r2 V + W, V ~ N(0, su^2) truncated to (t, Inf), W ~ N(0, sg^2 (1 - r2))
        zz = linspace(-6 * sg, 6 * sg + t, 20001);
        cdf = cdf_exact(zz, t, su, r2, sg);
        qlo = interp1(cdf, zz, 0.05); qhi = interp1(cdf, zz, 0.95);
        m = {mex * ones(1, n), zeros(1, n), r2 * t * ones(1, n), r2 * (t + d_sub) * ones(1, n)};
        v = [vex, sg^2, sg^2 * (1 - r2), sg^2 * (1 - r2)];
        for j = 1:4
            X1.bias(k, j) = mean(m{j} - zc); X1.rmse(k, j) = sqrt(mean((m{j} - zc).^2));
            if j == 1, X1.cover(k, j) = mean(zc >= qlo & zc <= qhi);
            else, X1.cover(k, j) = mean(abs(zc - m{j}) <= 1.6449 * sqrt(v(j))); end
        end
        X1.bias_formula(k, :) = [0, -(sg^2 / su) * lam, -r2 * (Eu - t), -r2 * (Eu - t - d_sub)];
        X1.var(k, :) = v; X1.var_exact(k) = vex;
        say('    %2.0f%% censored (t = %5.2f m, n = %6d):', 100 * pc(k), t, n);
        for j = 1:4
            say('  %s %6.3f/%6.3f %5.3f %5.3f', mname{j}(1:4), X1.bias(k, j), X1.bias_formula(k, j), X1.rmse(k, j), X1.cover(k, j));
        end
        say('\n        posterior variance: exact %.4f (Monte Carlo %.4f), clipped %.4f\n', vex, var(zc - mex), sg^2 * (1 - r2));
    end
    % ------------------------------------------------------------------------------------------ X2
    Z = pb_system(P); N = Z.N; net = pb_net(P, 'all'); ns = numel(net.well);
    W = cell(1, ns); for k = 1:ns, W{k} = pb_window(net.scr{k}, P.w, P.s, P.kappa, P.err); end
    L0 = mg_factor(Z.P0); scrS = net.scr{ns};
    Tl = pb_tinv((P.Clim - P.err.Cf) / (P.err.Cs - P.err.Cf), scrS, P.w) - Z.zbar(4);
    e4 = zeros(N, 1); e4(Z.iz(4)) = 1;
    nt2 = 2000; out = zeros(nt2, 3, 3); truth = zeros(nt2, 2); qn = zeros(nt2, 1);
    for t = 1:nt2
        x = L0 * randn(size(L0, 2), 1);
        [lin, lat] = pb_campaign(x, Z, P, net, 'window', W);
        qn(t) = numel(lat.lo);
        truth(t, 1) = x(Z.iz(4)); truth(t, 2) = x(Z.iz(4)) + s * randn < Tl;
        Q = pb_post(zeros(N, 1), Z.P0, lin, lat, struct('n', 2048, 'rep', 8));
        Pal = pb_goalcdf(Q, e4, Tl, s^2, struct('n', 2048, 'rep', 8));
        out(t, 1, :) = [Q.mean(Z.iz(4)), sqrt(Q.cov(Z.iz(4), Z.iz(4))), Pal];
        Qd = pb_post(zeros(N, 1), Z.P0, lin, []);
        out(t, 2, :) = [Qd.mean(Z.iz(4)), sqrt(Qd.cov(Z.iz(4), Z.iz(4))), mg_ncdf((Tl - Qd.mean(Z.iz(4))) / sqrt(Qd.cov(Z.iz(4), Z.iz(4)) + s^2))];
        lc = lin;
        if ~isempty(lat.lo)
            bnd = lat.lo; bnd(isinf(bnd)) = lat.hi(isinf(bnd));
            lc.H = [lin.H; lat.G]; lc.y = [lin.y; bnd]; lc.R = blkdiag(lin.R, s^2 * eye(numel(bnd)));
        end
        Qc = pb_post(zeros(N, 1), Z.P0, lc, []);
        out(t, 3, :) = [Qc.mean(Z.iz(4)), sqrt(Qc.cov(Z.iz(4), Z.iz(4))), mg_ncdf((Tl - Qc.mean(Z.iz(4))) / sqrt(Qc.cov(Z.iz(4), Z.iz(4)) + s^2))];
    end
    X2 = struct('names', {{'exact', 'dropped', 'clipped'}}, 'bias', [], 'rmse', [], 'cover', [], 'brier', [], 'q', mean(qn));
    say('X2  whole aquifer, one campaign, %d twins (%.1f events per campaign on average): depth at the supply well\n', nt2, mean(qn));
    for j = 1:3
        e = out(:, j, 1) - truth(:, 1);
        X2.bias(j) = mean(e); X2.rmse(j) = sqrt(mean(e.^2));
        X2.cover(j) = mean(abs(e) <= 1.6449 * out(:, j, 2));
        X2.brier(j) = mean((out(:, j, 3) - truth(:, 2)).^2);
        say('    %-8s mean error %7.3f m  rms error %6.3f m  coverage of 90%% %5.3f  Brier %.4f\n', X2.names{j}, X2.bias(j), X2.rmse(j), X2.cover(j), X2.brier(j));
    end
    X2.base_rate = mean(truth(:, 2));
    say('    the next pumped sample exceeds 250 mg/L in %.1f %% of the twins\n', 100 * X2.base_rate);
    R = struct('X1', X1, 'X2', X2, 'time', toc);
    say('time %.0f s\n', R.time);
    fclose(lg);
    save(fullfile(here, 'out', 'drop.mat'), 'R');
end

function F = cdf_exact(z, t, su, r2, sg)
% Distribution function of zeta given u > t: zeta = r2 V + W, V ~ N(0, su^2) on (t, Inf), W ~ N(0, sg^2 (1 - r2)).
    sw = sqrt(sg^2 * (1 - r2));
    vv = linspace(t, t + 12 * su, 4001); dv = vv(2) - vv(1);
    pv = npdf(vv / su) / su; pv = pv / (trapz(vv, pv));
    F = zeros(size(z));
    for i = 1:numel(z)
        F(i) = trapz(vv, pv .* mg_ncdf((z(i) - r2 * vv) / sw));
    end
    F = F + (1:numel(F)) * 1e-15;
    if dv < 0, F = []; end
end

function p = npdf(x)
    p = exp(-0.5 * x.^2) / sqrt(2 * pi);
end

function fprintf_both(fid, varargin)
    fprintf(varargin{:}); fprintf(fid, varargin{:});
end
