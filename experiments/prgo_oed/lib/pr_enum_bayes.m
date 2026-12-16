function [S, v, vv, C] = pr_enum_bayes(Q, k, lam)
%PR_ENUM_BAYES  The design with the smallest Bayes risk for one prior (the mixture lam), by enumeration.
%   [S, v, vv, C] = PR_ENUM_BAYES(Q, k, lam) visits every subset of k free candidates (those of Q.fix are
%   added to each) and returns the best design S, its risk v, the risks vv of all subsets and the subsets C.
    m = Q.m; fix = []; if isfield(Q, 'fix'), fix = Q.fix; end
    free = setdiff(1:m, fix); C = nchoosek(free, k); n = size(C, 1);
    if ~isempty(fix), C = [C repmat(fix(:)', n, 1)]; end
    lam = lam(:); A = zeros(m);
    for j = find(lam' ~= 0), A = A + lam(j) * Q.A(:, :, j); end
    A = A + diag(Q.gn); b = Q.b * lam; s = Q.s * lam; vv = zeros(n, 1);
    for q = 1:n
        T = C(q, :); bT = b(T); vv(q) = s - bT' * (A(T, T) \ bT);
    end
    [v, qb] = min(vv); S = C(qb, :);
end
