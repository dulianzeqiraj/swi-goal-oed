function R = pb_exp_filter()
%PB_EXP_FILTER  Experiment E7: the exact filter of Theorem 5.
%
%   The synthetic aquifer read monthly at the four piezometers and sampled every three months (network
%   'all': 15 ports and the supply well), with the reporting limits of PB_PAR.
%   X1  Theorem 5(i): after the first year (four campaigns) the Gaussian law of the state and of the latent
%       values of every event, carried by the recursion (PB_AF), against the same law computed in one
%       batch: the covariance of every reading and latent value with every other one and with the state at
%       month 12 is built from the unconditional covariances of the states (Sigma_t = F Sigma_(t-1) F' + Qd,
%       Cov(x_t, x_s) = F^(t-s) Sigma_s) and conditioned on the readings at once.
%   X2  Theorem 5(ii): over 20 twins of three years with every event kept, the influence of an event on
%       the depth at the supply well, |B(supply, j)| sd(V_j) (metres per standard deviation of the latent
%       value), against the number of campaigns since the event; the geometric rate from a least-squares
%       fit of its logarithm.
%   X3  The windowed filter: over 40 twins, events older than L = 0, 1, 2 or 4 campaigns are folded by
%       assumed density, and the depth at the supply well (mean, standard deviation, 90 % interval) and the
%       probability of the alarm are compared after every campaign with the exact filter; the pruning of
%       Lemma 3 at eps = 1e-6 against eps = 1e-10.
%   Writes out/filter.mat.

    here = pb_setup(); P = pb_par(); tic;
    lg = fopen(fullfile(here, 'out', 'log_filter.txt'), 'w');
    say = @(varargin) fprintf_both(lg, varargin{:});
    rand('state', 71); randn('state', 71);
    Z = pb_system(P); N = Z.N; s = P.s; net = pb_net(P, 'all'); ns = numel(net.well);
    W = cell(1, ns); for k = 1:ns, W{k} = pb_window(net.scr{k}, P.w, P.s, P.kappa, P.err); end
    % ------------------------------------------------------------------------------------------ X1
    months = 12; T = pb_twin(Z, P, net, 36, 3);
    A = pb_af('init', zeros(N, 1), Z.P0);
    it = struct('t', {}, 'h', {}, 'n', {}, 'y', {}, 'lin', {});
    c = 0;
    for k = 1:months
        A = pb_af('predict', A, Z.F, Z.Qd);
        A = pb_af('read', A, Z.Hh, T.yh(:, k), diag(Z.sigh.^2));
        for i = 1:numel(Z.sigh)
            it(end + 1) = struct('t', k, 'h', Z.Hh(i, :), 'n', Z.sigh(i)^2, 'y', T.yh(i, k), 'lin', true); %#ok<AGROW>
        end
        if ~any(T.camp == k), continue; end
        c = c + 1; H = zeros(0, N); y = zeros(0, 1); r = zeros(0, 1);
        for i = 1:ns
            j = net.well(i); g = zeros(1, N); g(Z.iz(j)) = 1;
            D = pb_rule(T.Co(i, c), net.scr{i}, P, W{i});
            if strcmp(D.kind, 'lin')
                H = [H; g]; y = [y; D.y - Z.zbar(j)]; r = [r; s^2 + D.r]; %#ok<AGROW>
                it(end + 1) = struct('t', k, 'h', g, 'n', s^2 + D.r, 'y', D.y - Z.zbar(j), 'lin', true); %#ok<AGROW>
            elseif strcmp(D.kind, 'box')
                A = pb_af('add', A, g, s^2, D.lo - Z.zbar(j), D.hi - Z.zbar(j), c, i);
                it(end + 1) = struct('t', k, 'h', g, 'n', s^2, 'y', NaN, 'lin', false); %#ok<AGROW>
            end
        end
        A = pb_af('read', A, H, y, diag(r));
    end
    % batch: covariances of the items and of x_12
    ni = numel(it); Sig = cell(1, months + 1); Sig{1} = Z.P0;
    for k = 1:months, Sig{k + 1} = Z.F * Sig{k} * Z.F' + Z.Qd; end
    C = zeros(ni); Cx = zeros(N, ni);
    tt = [it.t];
    for i = 1:ni
        v = Sig{tt(i) + 1} * it(i).h';                     % Cov(x_t, item i) for t = t_i
        tcur = tt(i);
        for j = 1:ni
            if tt(j) < tt(i) || (tt(j) == tt(i) && j < i), continue; end
            while tcur < tt(j), v = Z.F * v; tcur = tcur + 1; end
            C(i, j) = it(j).h * v; C(j, i) = C(i, j);
        end
        while tcur < months, v = Z.F * v; tcur = tcur + 1; end
        Cx(:, i) = v;
    end
    C = C + diag([it.n]);
    L = find([it.lin]); U = find(~[it.lin]); yl = [it(L).y]';
    K = C(U, L) / C(L, L); Kx = Cx(:, L) / C(L, L);
    bm_u = K * yl; bm_x = Kx * yl;
    bC_uu = C(U, U) - K * C(L, U); bC_xx = Sig{months + 1} - Kx * Cx(:, L)'; bC_xu = Cx(:, U) - Kx * C(L, U);
    x = 1:N; u = N + 1:numel(A.m);
    X1.d_mx = max(abs(A.m(x) - bm_x)); X1.d_mu = max(abs(A.m(u) - bm_u));
    X1.d_Cxx = maxabs(A.C(x, x) - bC_xx) / max(diag(bC_xx));
    X1.d_Cuu = maxabs(A.C(u, u) - bC_uu) / max(diag(bC_uu));
    X1.d_Cxu = maxabs(A.C(x, u) - bC_xu) / max(diag(bC_xx));
    X1.nlin = numel(L); X1.nev = numel(U);
    say('X1  recursion against batch after %d months: %d readings, %d events\n', months, X1.nlin, X1.nev);
    say('    largest differences: mean of x %.1e, mean of the latent values %.1e; covariances (relative) x %.1e, latent %.1e, cross %.1e\n', ...
        X1.d_mx, X1.d_mu, X1.d_Cxx, X1.d_Cuu, X1.d_Cxu);
    % ------------------------------------------------------------------------------------------ X2
    nt = 20; ages = []; infl = [];
    for tw = 1:nt
        T = pb_twin(Z, P, net, 36, 3);
        A = pb_af('init', zeros(N, 1), Z.P0); c = 0;
        for k = 1:36
            A = pb_af('predict', A, Z.F, Z.Qd);
            A = pb_af('read', A, Z.Hh, T.yh(:, k), diag(Z.sigh.^2));
            if ~any(T.camp == k), continue; end
            c = c + 1; H = zeros(0, N); y = zeros(0, 1); r = zeros(0, 1);
            for i = 1:ns
                j = net.well(i); g = zeros(1, N); g(Z.iz(j)) = 1;
                D = pb_rule(T.Co(i, c), net.scr{i}, P, W{i});
                if strcmp(D.kind, 'lin'), H = [H; g]; y = [y; D.y - Z.zbar(j)]; r = [r; s^2 + D.r]; %#ok<AGROW>
                elseif strcmp(D.kind, 'box'), A = pb_af('add', A, g, s^2, D.lo - Z.zbar(j), D.hi - Z.zbar(j), c, i); end
            end
            A = pb_af('read', A, H, y, diag(r));
            uu = N + 1:numel(A.m);
            if isempty(uu), continue; end
            B = A.C(1:N, uu) / A.C(uu, uu);
            ages = [ages; c - A.age]; infl = [infl; abs(B(Z.iz(4), :))' .* sqrt(diag(A.C(uu, uu)))]; %#ok<AGROW>
        end
    end
    X2.age = 0:11; X2.med = zeros(1, 12); X2.q90 = zeros(1, 12);
    for a = 0:11
        I = ages == a;
        if any(I), X2.med(a + 1) = median(infl(I)); X2.q90(a + 1) = quantile(infl(I), 0.9); end
    end
    ok = X2.med > 0 & X2.age >= 1;
    pf = polyfit(X2.age(ok), log(X2.med(ok)), 1); X2.rate = exp(pf(1));
    X2.rate_tz = exp(-3 * P.dt / P.Tz);
    say('X2  influence |B(supply, j)| sd(V_j) of an event on the depth at the supply well (m), %d twins\n', nt);
    say('    age (campaigns) %s\n    median          %s\n    90th percentile %s\n', sprintf('%8d', X2.age), sprintf('%8.4f', X2.med), sprintf('%8.4f', X2.q90));
    say('    geometric rate per campaign %.3f (fit over ages 1-11); exp(-3 months/Tz) = %.3f\n', X2.rate, X2.rate_tz);
    % ------------------------------------------------------------------------------------------ X3
    nt = 40; Ls = [0 1 2 4];
    X3 = struct('L', Ls, 'dmean', zeros(nt, numel(Ls)), 'dsd', zeros(nt, numel(Ls)), 'dci', zeros(nt, numel(Ls)), ...
                'dP', zeros(nt, numel(Ls)), 'dmean_eps', zeros(nt, 1), 'dP_eps', zeros(nt, 1), 'q', zeros(nt, 1), 'q10', zeros(nt, 1));
    for tw = 1:nt
        T = pb_twin(Z, P, net, 36, 3);
        rand('state', 1000 + tw); ex = pb_run(Z, P, net, T, W, 'exact', struct('eps', 1e-6));
        rand('state', 1000 + tw); e10 = pb_run(Z, P, net, T, W, 'exact', struct('eps', 1e-10));
        X3.dmean_eps(tw) = max(abs(ex.mean(4, :) - e10.mean(4, :))); X3.dP_eps(tw) = max(abs(ex.palarm - e10.palarm));
        X3.q(tw) = max(ex.q); X3.q10(tw) = max(e10.q);
        for l = 1:numel(Ls)
            rand('state', 1000 + tw); wl = pb_run(Z, P, net, T, W, 'window', struct('L', Ls(l)));
            X3.dmean(tw, l) = max(abs(wl.mean(4, :) - e10.mean(4, :)));
            X3.dsd(tw, l) = max(abs(wl.sd(4, :) ./ e10.sd(4, :) - 1));
            X3.dci(tw, l) = max(abs(wl.ci(:) - e10.ci(:)));
            X3.dP(tw, l) = max(abs(wl.palarm - e10.palarm));
        end
    end
    say('X3  windowed filter against the exact one (eps = 1e-10), %d twins of three years; largest difference over the campaigns, median and largest over the twins\n', nt);
    for l = 1:numel(Ls)
        say('    L = %d: mean %.4f / %.4f m, sd (relative) %.4f / %.4f, 90%% interval %.4f / %.4f m, Pr{alarm} %.4f / %.4f\n', Ls(l), ...
            median(X3.dmean(:, l)), max(X3.dmean(:, l)), median(X3.dsd(:, l)), max(X3.dsd(:, l)), median(X3.dci(:, l)), max(X3.dci(:, l)), ...
            median(X3.dP(:, l)), max(X3.dP(:, l)));
    end
    say('    pruning at eps = 1e-6 against 1e-10: mean %.1e m, Pr{alarm} %.1e (largest); events carried at most %d (1e-6) and %d (1e-10)\n', ...
        max(X3.dmean_eps), max(X3.dP_eps), max(X3.q), max(X3.q10));
    R = struct('X1', X1, 'X2', X2, 'X3', X3, 'time', toc);
    say('time %.0f s\n', R.time);
    fclose(lg);
    save(fullfile(here, 'out', 'filter.mat'), 'R');
end

function fprintf_both(fid, varargin)
    fprintf(varargin{:}); fprintf(fid, varargin{:});
end

function v = maxabs(M)
    v = max(abs(M(:)));
end
