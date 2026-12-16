function [R, lam, a, info] = pr_minimax(Q, S, tol, gneff, lam0)
%PR_MINIMAX  Minimax linear estimate of the goal over the convex hull of the K priors, for the sensors S.
%   [R, lam, a, info] = PR_MINIMAX(Q, S) maximises the concave function f(lam) = v(S; sum_k lam(k)*M_k) over
%   the simplex by pairwise Frank-Wolfe steps with an exact line search. lam is the least-favourable mixture,
%   a the weights of the minimax estimate (the Bayes weights of the least-favourable prior) and R = f(lam).
%   The bracket info.lb <= minimax risk <= info.ub holds at every iterate: info.lb = f(lam) and
%   info.ub = max_k r_k(a), the worst risk of the estimate a over the class. The iteration stops when
%   info.ub - info.lb <= tol*info.ub (default tol = 1e-10) or after info.it = 5000 steps.
    if nargin < 3 || isempty(tol), tol = 1e-10; end
    if nargin < 4, gneff = []; end
    K = Q.K; S = S(:)';
    if isempty(S)
        [R, j] = max(Q.s); lam = zeros(1, K); lam(j) = 1; a = zeros(0, 1);
        info = struct('lb', R, 'ub', R, 'it', 0, 'risks', Q.s); return
    end
    if nargin >= 5 && ~isempty(lam0)
        lam = lam0(:)';
    else
        v0 = zeros(1, K);
        for j = 1:K, e = zeros(1, K); e(j) = 1; v0(j) = pr_bayes(Q, S, e, gneff); end
        [~, j] = max(v0); lam = zeros(1, K); lam(j) = 1;
    end
    it = 0;
    while true
        [f, a] = pr_bayes(Q, S, lam, gneff);
        g = pr_risks(Q, S, a, gneff);
        ub = max(g);
        if K == 1 || ub - f <= tol * max(ub, realmin) || it >= 5000, break; end
        it = it + 1;
        [~, i] = max(g);
        act = find(lam > 0); [~, q] = min(g(act)); j = act(q);
        if i == j, break; end
        tmax = lam(j);
        d = zeros(1, K); d(i) = 1; d(j) = -1;
        t = line_search(Q, S, lam, d, tmax, gneff);
        lam = lam + t * d; lam(lam < 0) = 0;
        if t >= tmax, lam(j) = 0; end
        lam = lam / sum(lam);
    end
    R = f; info = struct('lb', f, 'ub', ub, 'it', it, 'risks', g);
end

function t = line_search(Q, S, lam, d, tmax, gneff)
% Root of the decreasing derivative phi'(t) = d*grad f(lam + t*d) on [0, tmax] (false position with bisection).
    dphi = @(t) slope(Q, S, lam + t * d, d, gneff);
    f1 = dphi(tmax);
    if f1 >= 0, t = tmax; return; end
    lo = 0; hi = tmax; flo = dphi(0); fhi = f1;
    if flo <= 0, t = 0; return; end
    for q = 1:80
        t = hi - fhi * (hi - lo) / (fhi - flo);
        if ~(t > lo && t < hi) || mod(q, 3) == 0, t = 0.5 * (lo + hi); end
        ft = dphi(t);
        if ft > 0, lo = t; flo = ft; else, hi = t; fhi = ft; end
        if hi - lo <= 1e-14 * tmax || ft == 0, break; end
    end
    t = 0.5 * (lo + hi);
end

function sl = slope(Q, S, lam, d, gneff)
    [~, a] = pr_bayes(Q, S, lam, gneff);
    sl = pr_risks(Q, S, a, gneff) * d';
end
