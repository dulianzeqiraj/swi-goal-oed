function out = pb_run(Z, P, net, T, W, method, opt)
%PB_RUN  Runs one method of assimilation over the data of a twin (PB_TWIN) and records, after every
%campaign, the law of the depths of the mixing zone and the probability that the next pumped sample of the
%supply well exceeds 250 mg/L.
%
%   out = PB_RUN(Z, P, net, T, W, method, opt), W the windows of the samples (PB_WINDOW), method:
%     'exact'   the filter of Theorem 5 (PB_AF), events kept until they are pruned (opt.eps, Lemma 3);
%     'window'  the same, events older than opt.L campaigns folded by assumed density (opt.L = 0: every
%               event folded right after its campaign, the moment-matching filter of the Tobit type);
%     'drop'    Kalman filter of the readings, events left out;
%     'clip'    Kalman filter, every event read as the value of its bound with noise s^2;
%     'enkf'    stochastic ensemble Kalman filter (opt.Ne members) of the transformed values, events
%               clipped as in 'clip' (the practice of Gaussian anamorphosis).
%   opt.tmvn is passed to PB_TMVN. Fields of out (one column per campaign): mean, sd (the four depths,
%   anomalies), ci (90 % interval of the depth at the supply well: quantiles of the exact marginal for
%   'exact' and 'window', mean -+ 1.645 sd otherwise), palarm, q (events carried), time (s, the whole run).

    if nargin < 7, opt = struct(); end
    if ~isfield(opt, 'eps'), opt.eps = 1e-6; end
    if ~isfield(opt, 'L'), opt.L = Inf; end
    if ~isfield(opt, 'Ne'), opt.Ne = 100; end
    if ~isfield(opt, 'tmvn'), opt.tmvn = struct('n', 2048, 'rep', 8); end
    t0 = tic;
    N = Z.N; s = P.s; ns = numel(net.well); months = size(T.yh, 2); nc = numel(T.camp);
    Rh = diag(Z.sigh.^2); e4 = zeros(N, 1); e4(Z.iz(4)) = 1; Tl = T.Tl - Z.zbar(4);
    out = struct('mean', zeros(4, nc), 'sd', zeros(4, nc), 'ci', zeros(2, nc), 'palarm', zeros(1, nc), 'q', zeros(1, nc), 'time', 0);
    if strcmp(method, 'enkf')
        Ne = opt.Ne; X = mg_factor(Z.P0) * randn(size(mg_factor(Z.P0), 2), Ne); LQ = mg_factor(Z.Qd);
    else
        A = pb_af('init', zeros(N, 1), Z.P0);
    end
    c = 0;
    for k = 1:months
        if strcmp(method, 'enkf')
            X = Z.F * X + LQ * randn(size(LQ, 2), Ne);
            X = enkf(X, Z.Hh, T.yh(:, k), Rh);
        else
            A = pb_af('predict', A, Z.F, Z.Qd);
            A = pb_af('read', A, Z.Hh, T.yh(:, k), Rh);
        end
        if ~any(T.camp == k), continue; end
        c = c + 1;
        H = zeros(0, N); y = zeros(0, 1); r = zeros(0, 1);
        for i = 1:ns
            j = net.well(i); g = zeros(1, N); g(Z.iz(j)) = 1;
            D = pb_rule(T.Co(i, c), net.scr{i}, P, W{i});
            switch D.kind
                case 'lin'
                    H = [H; g]; y = [y; D.y - Z.zbar(j)]; r = [r; s^2 + D.r]; %#ok<AGROW>
                case 'box'
                    switch method
                        case {'exact', 'window'}
                            A = pb_af('add', A, g, s^2, D.lo - Z.zbar(j), D.hi - Z.zbar(j), c, i);
                        case {'clip', 'enkf'}
                            b = D.lo; if isinf(b), b = D.hi; end
                            H = [H; g]; y = [y; b - Z.zbar(j)]; r = [r; s^2]; %#ok<AGROW>
                    end
            end
        end
        if strcmp(method, 'enkf')
            if ~isempty(y), X = enkf(X, H, y, diag(r)); end
            mx = mean(X, 2); out.mean(:, c) = mx(Z.iz); out.sd(:, c) = std(X(Z.iz, :), 0, 2);
            out.palarm(c) = mean(mg_ncdf((Tl - X(Z.iz(4), :)) / s));
            out.ci(:, c) = out.mean(4, c) + 1.6449 * out.sd(4, c) * [-1; 1];
            continue
        end
        A = pb_af('read', A, H, y, diag(r));
        if any(strcmp(method, {'exact', 'window'}))
            A = pb_af('prune', A, opt.eps);
        end
        ok = opt.tmvn; ok.keep = true;
        Q = pb_af('query', A, ok);
        out.mean(:, c) = Q.mean(Z.iz); out.sd(:, c) = sqrt(diag(Q.cov(Z.iz, Z.iz)));
        out.q(c) = numel(A.lo);
        if out.q(c) > 0                                    % quantiles of the exact marginal (Theorem 1)
            tg = out.mean(4, c) + out.sd(4, c) * linspace(-7, 7, 701);
            Fg = pb_goalcdf(Q, e4, tg, 0, struct('rep', 'points'));
            Fg = Fg + (1:numel(Fg)) * 1e-14;
            out.ci(:, c) = interp1(Fg, tg, [0.05; 0.95]);
        else
            out.ci(:, c) = out.mean(4, c) + 1.6449 * out.sd(4, c) * [-1; 1];
        end
        if out.q(c) > 0
            out.palarm(c) = pb_goalcdf(Q, e4, Tl, s^2, opt.tmvn);
        else
            out.palarm(c) = mg_ncdf((Tl - Q.mean(Z.iz(4))) / sqrt(Q.cov(Z.iz(4), Z.iz(4)) + s^2));
        end
        if strcmp(method, 'window')
            old = find(c - A.age + 1 > opt.L);
            if ~isempty(old), A = pb_af('fold', A, old(:)', opt.tmvn); end
        end
    end
    out.time = toc(t0);
end

function X = enkf(X, H, y, R)
% Stochastic ensemble Kalman update with perturbed readings.
    Ne = size(X, 2);
    A = X - mean(X, 2); HA = H * A;
    S = HA * HA' / (Ne - 1) + R;
    K = (A * HA' / (Ne - 1)) / S;
    Yp = y + chol(R, 'lower') * randn(numel(y), Ne);
    X = X + K * (Yp - H * X);
end
