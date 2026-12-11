function yg_exp_landscape(iw, nstart, ngd)
%YG_EXP_LANDSCAPE  E10. Landscape of the exact average cost over linear window rules (an open question:
%   does policy gradient over linear rules on the window find the global optimum?). From nstart random
%   stabilising starts: ngd steps of policy gradient (exact gradient, Armijo), then BFGS to a stationary point.
%   Records the limits, the gradient-domination ratio |g|^2 / (2 (J - J_lim)) along the descent, and the
%   Hessian at each distinct limit (central differences of the exact gradient).
    here = yg_setup(); P = yg_par();
    if nargin < 2, nstart = 100; end
    if nargin < 3, ngd = 1500; end
    W = {struct('na', 4, 'nb', 5, 'k0', 0, 'name', 'exact window: 4 rates, 5 readings'), ...
         struct('na', 4, 'nb', 4, 'k0', 1, 'name', 'delayed window: 4 rates, 4 past readings'), ...
         struct('na', 2, 'nb', 3, 'k0', 0, 'name', 'short window: 2 rates, 3 readings'), ...
         struct('na', 1, 'nb', 2, 'k0', 0, 'name', 'short window: 1 rate, 2 readings'), ...
         struct('na', 4, 'nb', 4, 'k0', 0, 'name', 'minimal exact window: 4 rates, 4 readings'), ...
         struct('na', 3, 'nb', 4, 'k0', 0, 'name', 'inexact window: 3 rates, 4 readings')};
    ws = W{iw}; ny = 2; np = ny * ws.nb + ws.na;
    G = yg_lqg(P.A0, P.B0, P.C, P.V, P.Sw, P.Q, P.R); Js = G.J;
    fun = @(x) yg_winfun(x, ws, P);
    ck = [0 10 30 100 300 1000 ngd];
    out = struct('x0', {}, 'J0', {}, 'xg', {}, 'Jg', {}, 'xf', {}, 'Jf', {}, 'gf', {}, 'flag', {}, ...
        'Jck', {}, 'pl_min', {}, 'pl_med', {}, 'nit', {});
    rand('state', 4242 + iw); randn('state', 4242 + iw); tic;
    for s = 1:nstart
        while true
            sig = 0.1 * 3 ^ (rand() * 2);                       % scale between 0.1 and 0.9
            x0 = sig * randn(np, 1);
            if isfinite(fun(x0)), break; end
        end
        [xg, Jg, ig] = yg_bfgs(fun, x0, struct('method', 'gd', 'maxit', ngd, 'gtol', 1e-12));
        [xf, Jf, iff] = yg_bfgs(fun, xg, struct('method', 'bfgs', 'maxit', 5000, 'gtol', 1e-11));
        [~, gfin] = fun(xf);
        Jh = ig.J(:); gh = ig.gn(:); Jck = NaN(1, numel(ck));
        for c = 1:numel(ck), Jck(c) = Jh(min(ck(c) + 1, numel(Jh))); end
        d = Jh - Jf; ok = d > 1e-9 * Jf;
        r = gh(ok) .^ 2 ./ (2 * d(ok));
        if isempty(r), r = NaN; end
        out(s) = struct('x0', x0, 'J0', ig.J(1), 'xg', xg, 'Jg', Jg, 'xf', xf, 'Jf', Jf, 'gf', norm(gfin), ...
            'flag', iff.flag, 'Jck', Jck, 'pl_min', min(r), 'pl_med', median(r), 'nit', ig.it + iff.it);
        if mod(s, 10) == 0
            fprintf('[%s] %d starts done (%.0f s); best %.10f, worst %.10f\n', ws.name, s, toc, min([out.Jf]), max([out.Jf]));
            yg_flush();
        end
    end
    % distinct limits
    Jf = [out.Jf]; Jbest = min(Jf); [~, ord] = sort(Jf);
    lim = []; mem = zeros(1, nstart);
    for s = ord
        found = 0;
        for c = 1:size(lim, 1)
            if abs(Jf(s) - lim(c, 1)) <= 1e-7 * lim(c, 1), found = c; break; end
        end
        if ~found, lim(end + 1, :) = [Jf(s) s]; found = size(lim, 1); end %#ok<AGROW>
        mem(s) = found;
    end
    hess = cell(size(lim, 1), 1); repol = NaN(size(lim, 1), 6);
    for c = 1:size(lim, 1)
        s0 = lim(c, 2); x = out(s0).xf;
        try
            h = 1e-6 * max(1, norm(x)); Hs = zeros(np);
            for i = 1:np, e = zeros(np, 1); e(i) = h; [~, gp] = fun(x + e); [~, gm] = fun(x - e); Hs(:, i) = (gp - gm) / (2 * h); end
            hess{c} = sort(eig((Hs + Hs') / 2));
        catch
            hess{c} = [NaN; NaN];
        end
        fprintf('limit %d: J %.10f (excess over J* %.4f%%), reached from %d starts (stop: %s, |g| %.2e); Hessian eigenvalues min %.3e max %.3e\n', ...
            c, lim(c, 1), 100 * (lim(c, 1) - Js) / Js, sum(mem == c), out(s0).flag, out(s0).gf, hess{c}(1), hess{c}(end));
        if c > 1                                       % a second limit: polish again, much longer
            [x2, J2, i2] = yg_bfgs(fun, x, struct('method', 'bfgs', 'maxit', 50000, 'gtol', 1e-13));
            [~, g2] = fun(x2);
            repol(c, :) = [lim(c, 1), out(s0).gf, J2, norm(g2), i2.it, (J2 - lim(1, 1)) / lim(1, 1)];
            fprintf('   polished again: J %.10f, |g| %.2e after %d BFGS steps (%s); gap to the best limit %.2e\n', ...
                J2, norm(g2), i2.it, i2.flag, repol(c, 6));
        end
    end
    xs = [out.xf]; spread = max(sqrt(sum((xs(:, mem == 1) - out(lim(1, 2)).xf) .^ 2, 1)));
    fprintf('coefficient spread within the best limit %.2e ; PL ratio along descent: min %.3e, median of run minima %.3e\n', ...
        spread, min([out.pl_min]), median([out.pl_min]));
    E = struct('ws', ws, 'out', out, 'lim', lim, 'mem', mem, 'hess', {hess}, 'Js', Js, 'ck', ck, 'spread', spread, 'repol', repol);
    save(fullfile(here, 'out', sprintf('E10_landscape_w%d.mat', iw)), 'E', '-v7');
end
