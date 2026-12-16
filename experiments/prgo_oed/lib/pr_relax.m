function [LB, s, lam, info] = pr_relax(Q, k, lam0, opts)
%PR_RELAX  Certified lower bound of the robust design problem from its convex-concave relaxation.
%   With weights 0 <= s <= 1 on the candidates, sum(s) = k, the relaxed risk for the mixture lam is
%       v(s; lam) = min_a  sum_i a_i^2*gn_i/s_i + s_lam - 2*a'*b_lam + a'*A_lam*a,
%   convex in s, concave in lam, and equal to v(S; lam) at the indicator of a design S. For every lam,
%       min_s v(s; lam)  <=  min_S max_lam v(S; lam),
%   so the inner minimum bounds the robust risk of every design with k sensors from below.
%   [LB, s, lam, info] = PR_RELAX(Q, k, lam0) minimises over s by projected gradients and reports
%   LB = v(s; lam) - gap, with the Frank-Wolfe gap of s (a bound whatever the accuracy of s), and improves
%   lam by exponentiated-gradient steps. info.ub = max_lam v(s; lam) at the returned s: LB <= value of the
%   relaxed game <= info.ub. Candidates listed in Q.fix (a free offset) always have weight 1 and do not
%   count in k.
    if nargin < 4, opts = struct(); end
    if ~isfield(opts, 'outer'), opts.outer = 40; end
    if ~isfield(opts, 'tol'), opts.tol = 1e-6; end
    m = Q.m; K = Q.K; fix = []; if isfield(Q, 'fix'), fix = Q.fix; end
    free = setdiff(1:m, fix);
    if nargin < 3 || isempty(lam0), lam0 = ones(1, K) / K; end
    lam = 0.9 * lam0(:)' + 0.1 / K;
    s = zeros(m, 1); s(free) = k / numel(free); s(fix) = 1;
    LB = -inf; best = struct('s', s, 'lam', lam);
    for it = 1:opts.outer
        A = zeros(m); for j = 1:K, A = A + lam(j) * Q.A(:, :, j); end
        b = Q.b * lam'; s0 = Q.s * lam';
        [s, v, gap, at] = inner(A, b, s0, Q.gn, k, s, free, opts.tol);
        if v - gap > LB, LB = v - gap; best.s = s; best.lam = lam; end
        a = sqrt(s) .* at; nz = sum(Q.gn .* at.^2);
        r = zeros(1, K); for j = 1:K, r(j) = nz + Q.s(j) - 2 * (a' * Q.b(:, j)) + a' * Q.A(:, :, j) * a; end
        if max(r) - v <= 10 * opts.tol * v, break; end
        eta = 4 / sqrt(it);
        lam = lam .* exp(eta * (r - max(r)) / max(max(r) - min(r), realmin)); lam = lam / sum(lam);
    end
    s = best.s; lam = best.lam; S = find(s > 1e-9)';
    ub = pr_minimax(Q, S, 1e-9, Q.gn(S) ./ s(S));
    info = struct('ub', ub, 'outer', it);
end

function [s, v, gap, at] = inner(A, b, s0, gn, k, s, free, tol)
% Projected gradients with backtracking on the capped simplex of the free candidates.
    [v, gr, at] = val(A, b, s0, gn, s); step = 1 / max(abs(gr(free)) + realmin);
    for it = 1:20000
        [~, o] = sort(gr(free)); lmo = s; lmo(free) = 0; lmo(free(o(1:k))) = 1;
        gap = gr(free)' * (s(free) - lmo(free));
        if gap <= tol * v, break; end
        while true
            sn = s; sn(free) = proj(s(free) - step * gr(free), k); d = sn - s;
            [vn, grn, atn] = val(A, b, s0, gn, sn);
            if vn <= v + 0.5 * (gr' * d) || step < 1e-18, break; end
            step = step / 2;
        end
        s = sn; v = vn; gr = grn; at = atn; step = step * 1.5;
    end
end

function [v, gr, at] = val(A, b, s0, gn, s)
% v(s) and its gradient -u.^2./gn, u = b - A*a the covariance of the error with the noise-free observations.
    d = sqrt(s); DAD = bsxfun(@times, d, bsxfun(@times, A, d'));
    at = (DAD + diag(gn)) \ (d .* b); a = d .* at;
    v = s0 - (d .* b)' * at; u = b - A * a;
    gr = zeros(size(s)); i = gn > 0; gr(i) = -u(i).^2 ./ gn(i);
end

function x = proj(y, k)
% Euclidean projection on {0 <= x <= 1, sum(x) = k} by bisection on the shift.
    lo = min(y) - 1; hi = max(y);
    for q = 1:100
        t = 0.5 * (lo + hi);
        if sum(min(max(y - t, 0), 1)) > k, lo = t; else, hi = t; end
    end
    x = min(max(y - 0.5 * (lo + hi), 0), 1);
end
