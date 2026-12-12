function R = pb_exp_compare(nt)
%PB_EXP_COMPARE  Experiment E8: the exact filter against the practice, over three years of monitoring.
%
%   200 twins of the synthetic aquifer (monthly piezometers; every three months the 15 ports and the supply
%   well, with the errors of the analysis and the reporting limits of PB_PAR). Five methods (PB_RUN):
%   exact (Theorem 5, pruning at 1e-6), moment matching after every campaign (L = 0, of the Tobit type),
%   events dropped, events clipped at their bounds, and the ensemble Kalman filter of the transformed values
%   with clipping (100 members). After every campaign: the error of the mean depth of the mixing zone at
%   the supply well, the coverage and the width of its 90 % interval, the Brier score of the probability
%   that the next pumped sample exceeds 250 mg/L, and the decisions 'alarm when that probability exceeds
%   0.2' (false alarms and missed exceedances, per 100 campaigns); the run time.
%   Writes out/compare.mat.

    here = pb_setup(); P = pb_par(); tic;
    lg = fopen(fullfile(here, 'out', 'log_compare.txt'), 'w');
    say = @(varargin) fprintf_both(lg, varargin{:});
    rand('state', 81); randn('state', 81);
    Z = pb_system(P); net = pb_net(P, 'all'); ns = numel(net.well);
    W = cell(1, ns); for k = 1:ns, W{k} = pb_window(net.scr{k}, P.w, P.s, P.kappa, P.err); end
    if nargin < 1, nt = 200; end
    months = 36; every = 3; nc = months / every; pstar = 0.2;
    mname = {'exact', 'moment matching', 'dropped', 'clipped', 'EnKF'};
    mcode = {'exact', 'window', 'drop', 'clip', 'enkf'};
    M = numel(mcode);
    err = zeros(nt, nc, M); cov = err; wid = err; br = err; fa = err; mi = err; tim = zeros(nt, M); qmax = zeros(nt, 1);
    alarm = zeros(nt, nc);
    for tw = 1:nt
        randn('state', 81000 + tw); rand('state', 81000 + tw);
        T = pb_twin(Z, P, net, months, every);
        truth = T.x(Z.iz(4), T.camp + 1);
        alarm(tw, :) = T.alarm;
        for m = 1:M
            o = struct(); if strcmp(mcode{m}, 'window'), o.L = 0; end
            randn('state', 82000 + tw); rand('state', 82000 + tw);
            r = pb_run(Z, P, net, T, W, mcode{m}, o);
            err(tw, :, m) = r.mean(4, :) - truth;
            cov(tw, :, m) = truth >= r.ci(1, :) & truth <= r.ci(2, :);
            wid(tw, :, m) = r.ci(2, :) - r.ci(1, :);
            br(tw, :, m) = (r.palarm - T.alarm).^2;
            fa(tw, :, m) = r.palarm > pstar & ~T.alarm;
            mi(tw, :, m) = r.palarm <= pstar & T.alarm;
            tim(tw, m) = r.time;
            if m == 1, qmax(tw) = max(r.q); end
        end
    end
    X = struct('names', {mname}, 'rmse', [], 'bias', [], 'cover', [], 'width', [], 'brier', [], 'falarm', [], 'miss', [], ...
               'time', mean(tim, 1), 'qmax', max(qmax), 'qmed', median(qmax), 'base', mean(alarm(:)), 'pstar', pstar, 'nt', nt);
    say('%d twins x %d campaigns; the next pumped sample exceeds 250 mg/L after %.1f %% of the campaigns\n', nt, nc, 100 * X.base);
    say('%-16s %8s %8s %8s %8s %8s %10s %8s %8s\n', 'method', 'rmse', 'bias', 'cover90', 'width', 'Brier', 'false/100', 'miss/100', 'time s');
    for m = 1:M
        e = err(:, :, m);
        X.rmse(m) = sqrt(mean(e(:).^2)); X.bias(m) = mean(e(:));
        X.cover(m) = mean(reshape(cov(:, :, m), [], 1)); X.width(m) = mean(reshape(wid(:, :, m), [], 1));
        X.brier(m) = mean(reshape(br(:, :, m), [], 1));
        X.falarm(m) = 100 * mean(reshape(fa(:, :, m), [], 1)); X.miss(m) = 100 * mean(reshape(mi(:, :, m), [], 1));
        say('%-16s %8.3f %8.3f %8.3f %8.3f %8.4f %10.2f %8.2f %8.2f\n', mname{m}, X.rmse(m), X.bias(m), X.cover(m), X.width(m), ...
            X.brier(m), X.falarm(m), X.miss(m), X.time(m));
    end
    % by campaign (for Fig. 8)
    X.rmse_c = squeeze(sqrt(mean(err.^2, 1)))'; X.cover_c = squeeze(mean(cov, 1))'; X.brier_c = squeeze(mean(br, 1))';
    % paired differences of the Brier score against the exact filter (standard errors over the twins)
    bt = squeeze(mean(br, 2));
    for m = 2:M
        d = bt(:, m) - bt(:, 1); X.dbrier(m) = mean(d); X.dbrier_se(m) = std(d) / sqrt(nt);
        say('    Brier score of %-16s minus exact: %.4f +- %.4f\n', mname{m}, X.dbrier(m), X.dbrier_se(m));
    end
    say('    events carried by the exact filter: median of the largest number per twin %d, largest %d\n', X.qmed, X.qmax);
    R = struct('X', X, 'time', toc);
    say('time %.0f s\n', R.time);
    fclose(lg);
    save(fullfile(here, 'out', 'compare.mat'), 'R');
end

function fprintf_both(fid, varargin)
    fprintf(varargin{:}); fprintf(fid, varargin{:});
end
