function R = pb_exp_info()
%PB_EXP_INFO  Experiment E4: the value of a sample for a goal (Theorem 3 and Corollary 2).
%
%   X1  The information fraction psi of PB_PSI against Monte Carlo (1e7 standard normal draws) for binary
%       switches, one-sided censoring, a window and five classes; the best K classes (Lloyd's algorithm)
%       for K = 2, 3, 4 and 8.
%   X2  The goal is the depth of the mixing zone at the supply well six months after time zero. Each port
%       of the monitoring wells and the supply well is a candidate for one sample at time zero, read
%       (a) exactly (psi = 1), (b) by a laboratory analysis with the window of Proposition 1 cut by the
%       reporting limits (psi of the window), (c) by a switch at 250 mg/L, (d) by a switch at the median of the predictive law of its
%       latent value (psi = 2/pi) or (e) as one of the chloride classes of the 1999 profile (< 200,
%       200-300, 300-400, 400-500, > 500 mg/L). The expected posterior variance of the goal from Theorem 3
%       is compared, for six candidates and every type, with the mean posterior variance over 5000 twins
%       (exact posterior of the sample drawn, PB_POST). For (b) the formula is an approximation: it leaves
%       out the error of the analysis and coarsens the events of the rule to the edges of the window, two
%       effects of opposite sign; the twins apply PB_RULE to values with that error.
%   Writes out/info.mat.

    here = pb_setup(); P = pb_par(); tic;
    lg = fopen(fullfile(here, 'out', 'log_info.txt'), 'w');
    say = @(varargin) fprintf_both(lg, varargin{:});
    rand('state', 41); randn('state', 41);
    % ------------------------------------------------------------------------------------------ X1
    z = randn(1, 1e7);
    sch = {};
    for a = [-2 -1 0 1 2], sch{end + 1} = struct('name', sprintf('switch at %g', a), 'e', [-Inf a Inf], 'x', [0 0]); end %#ok<AGROW>
    for a = [-1 0 1], sch{end + 1} = struct('name', sprintf('censored below %g', a), 'e', [-Inf a Inf], 'x', [0 1]); end %#ok<AGROW>
    sch{end + 1} = struct('name', 'window (-1.5, 0.8)', 'e', [-Inf -1.5 0.8 Inf], 'x', [0 1 0]);
    sch{end + 1} = struct('name', 'five classes', 'e', [-Inf -1.2 -0.3 0.5 1.4 Inf], 'x', [0 0 0 0 0]);
    X1 = struct('names', {cellfun(@(c) c.name, sch, 'UniformOutput', false)}, 'psi', [], 'mc', [], 'se', []);
    say('X1  information fraction psi: formula against 1e7 Monte Carlo draws\n');
    for k = 1:numel(sch)
        e = sch{k}.e; x = sch{k}.x;
        c = zeros(size(z));
        for j = 1:numel(e) - 1, c(z > e(j) & z <= e(j + 1)) = j; end
        cm = accumarray(c', z', [numel(e) - 1, 1]) ./ max(accumarray(c', 1, [numel(e) - 1, 1]), 1);
        ez = cm(c)';                                       % E[Z | cell] for a coarse report
        ex = logical(x(c)); ez(ex) = z(ex);                % the value itself in an exact cell
        X1.psi(k) = pb_psi(e, x); X1.mc(k) = mean(ez.^2); X1.se(k) = std(ez.^2) / sqrt(numel(z));
        say('    %-22s psi %.6f   Monte Carlo %.6f +- %.6f\n', sch{k}.name, X1.psi(k), X1.mc(k), X1.se(k));
    end
    Ks = [2 3 4 8]; X1.K = Ks; X1.lloyd = zeros(size(Ks));
    for k = 1:numel(Ks)
        K = Ks(k); e = mg_ninv((1:K-1) / K);              % start at the quantiles
        for it = 1:2000                                    % Lloyd: edges midway between conditional means
            ee = [-Inf e Inf];
            pa = npdf(ee(1:end-1)); pb = npdf(ee(2:end));
            cm = (pa - pb) ./ (mg_ncdf(ee(2:end)) - mg_ncdf(ee(1:end-1)));
            en = 0.5 * (cm(1:end-1) + cm(2:end));
            if max(abs(en - e)) < 1e-14, e = en; break; end
            e = en;
        end
        X1.lloyd(k) = pb_psi([-Inf e Inf], zeros(1, K));
        say('    best %d classes (Lloyd): psi = %.6f, edges %s\n', K, X1.lloyd(k), mat2str(e, 4));
    end
    % ------------------------------------------------------------------------------------------ X2
    Z = pb_system(P); N = Z.N; s = P.s;
    F6 = Z.F^6; Q6 = zeros(N); for k = 1:6, Q6 = Z.F * Q6 * Z.F' + Z.Qd; end
    e4 = zeros(N, 1); e4(Z.iz(4)) = 1;
    v = F6' * e4;                                          % goal: e4' x_6 = v' x_0 + (process noise)
    var_g = v' * Z.P0 * v + e4' * Q6 * e4;
    net = pb_net(P, 'all'); ns = numel(net.well);
    dC = P.err.Cs - P.err.Cf; flim = (P.Clim - P.err.Cf) / dC;
    clsC = [200 300 400 500]; fcl = (clsC - P.err.Cf) / dC;
    types = {'exact', 'laboratory', 'switch 250 mg/L', 'switch at median', 'classes 1999'};
    EV = zeros(ns, 5); psi = zeros(ns, 5); beta2 = zeros(ns, 1);
    for k = 1:ns
        j = net.well(k); g = zeros(N, 1); g(Z.iz(j)) = 1;
        su = sqrt(g' * Z.P0 * g + s^2); mu_u = Z.zbar(j);
        beta2(k) = (v' * Z.P0 * g)^2 / su^2;
        W = pb_window(net.scr{k}, P.w, P.s, P.kappa, P.err);
        tl = pb_tinv(flim, net.scr{k}, P.w);
        tc = pb_tinv(fliplr(fcl), net.scr{k}, P.w);        % increasing u: > 500 ... < 200
        psi(k, 1) = 1;
        uw = effwin(W, P, net.scr{k});
        psi(k, 2) = pb_psi([-Inf (uw - mu_u) / su Inf], [0 1 0]);
        psi(k, 3) = pb_psi([-Inf (tl - mu_u) / su Inf], [0 0]);
        psi(k, 4) = 2 / pi;
        psi(k, 5) = pb_psi([-Inf (tc - mu_u) / su Inf], zeros(1, 5));
        EV(k, :) = var_g - beta2(k) * psi(k, :);
    end
    X2 = struct('names', {net.name}, 'types', {types}, 'var_g', var_g, 'EV', EV, 'psi', psi, 'beta2', beta2);
    say('X2  goal: depth at the supply well in six months, prior sd %.3f m; expected posterior sd (Theorem 3)\n', sqrt(var_g));
    say('    %-6s %s\n', 'sample', sprintf('%-18s', types{:}));
    for k = 1:ns
        say('    %-6s %s   (psi %s)\n', net.name{k}, sprintf('%-18.4f', sqrt(EV(k, :))), mat2str(psi(k, 2:5), 3));
    end
    % Monte Carlo for six candidates
    cand = [find(strcmp(net.name, 'M3-30')), find(strcmp(net.name, 'M3-40')), find(strcmp(net.name, 'M2-20')), ...
            find(strcmp(net.name, 'M1-10')), find(strcmp(net.name, 'M3-20')), ns];
    nt = 5000; L0 = mg_factor(Z.P0); MC = zeros(numel(cand), 5); MCse = zeros(numel(cand), 5);
    for c = 1:numel(cand)
        k = cand(c); j = net.well(k); g = zeros(1, N); g(Z.iz(j)) = 1;
        W = pb_window(net.scr{k}, P.w, P.s, P.kappa, P.err);
        tl = pb_tinv(flim, net.scr{k}, P.w); tc = pb_tinv(fliplr(fcl), net.scr{k}, P.w);
        su = sqrt(g * Z.P0 * g' + s^2); med = Z.zbar(j);
        vv = zeros(nt, 5);
        for t = 1:nt
            x = L0 * randn(size(L0, 2), 1);
            u = Z.zbar(j) + x(Z.iz(j)) + s * randn;
            for ty = 1:5
                switch ty
                    case 1, lin = struct('H', g, 'y', u - Z.zbar(j), 'R', s^2); lat = [];
                    case 2
                        f = pb_fbar(u, net.scr{k}, P.w); Cl = P.err.Cf + f * dC;
                        e = P.err; sd = sqrt((e.rel * Cl)^2 + e.abs^2 + (e.sdCf * (1 - f))^2 + (e.sdCs * f)^2);
                        D = pb_rule(Cl + sd * randn, net.scr{k}, P, W);
                        lin = []; lat = [];
                        if strcmp(D.kind, 'lin'), lin = struct('H', g, 'y', D.y - Z.zbar(j), 'R', s^2 + D.r); end
                        if strcmp(D.kind, 'box'), lat = struct('G', g, 'T', s^2, 'lo', D.lo - Z.zbar(j), 'hi', D.hi - Z.zbar(j)); end
                    case 3
                        if u < tl, b = [-Inf tl]; else, b = [tl Inf]; end
                        lin = []; lat = struct('G', g, 'T', s^2, 'lo', b(1) - Z.zbar(j), 'hi', b(2) - Z.zbar(j));
                    case 4
                        if u < med, b = [-Inf med]; else, b = [med Inf]; end
                        lin = []; lat = struct('G', g, 'T', s^2, 'lo', b(1) - Z.zbar(j), 'hi', b(2) - Z.zbar(j));
                    case 5
                        ee = [-Inf tc Inf]; i = find(u > ee(1:end-1) & u <= ee(2:end), 1);
                        lin = []; lat = struct('G', g, 'T', s^2, 'lo', ee(i) - Z.zbar(j), 'hi', ee(i + 1) - Z.zbar(j));
                end
                Q = pb_post(zeros(N, 1), Z.P0, lin, lat);
                vv(t, ty) = v' * Q.cov * v + e4' * Q6 * e4;
            end
        end
        MC(c, :) = mean(vv, 1); MCse(c, :) = std(vv, 0, 1) / sqrt(nt);
    end
    X2.cand = cand; X2.MC = MC; X2.MCse = MCse;
    say('    Monte Carlo (%d twins, exact posterior of each sample): mean posterior variance, formula in brackets\n', nt);
    for c = 1:numel(cand)
        k = cand(c);
        say('    %-6s %s\n', net.name{k}, sprintf('%8.4f (%7.4f) +-%.4f  ', [MC(c, :); EV(k, :); MCse(c, :)]));
    end
    R = struct('X1', X1, 'X2', X2, 'time', toc);
    say('time %.0f s\n', R.time);
    fclose(lg);
    save(fullfile(here, 'out', 'info.mat'), 'R');
end

function uw = effwin(W, P, scr)
% The window of the depth u where a laboratory value is a reading: the window of Proposition 1 cut by the
% reporting limits.
    dC = P.err.Cs - P.err.Cf;
    f1 = max(W.f(1), (P.RL(1) - P.err.Cf) / dC); f2 = min(W.f(2), (P.RL(2) - P.err.Cf) / dC);
    uw = [pb_tinv(f2, scr, P.w, 1 - f2), pb_tinv(f1, scr, P.w, 1 - f1)];
end

function p = npdf(x)
    p = exp(-0.5 * x.^2) / sqrt(2 * pi); p(~isfinite(x)) = 0;
end

function fprintf_both(fid, varargin)
    fprintf(varargin{:}); fprintf(fid, varargin{:});
end
