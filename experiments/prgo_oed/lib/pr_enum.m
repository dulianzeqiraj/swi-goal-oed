function E = pr_enum(Q, k, Sinc, slack, tol)
%PR_ENUM  Global optimum of the robust design by enumeration with a screen.
%   E = PR_ENUM(Q, k, Sinc) visits every subset S of k of the Q.m candidates. The screen uses
%   max_k v(S; M_k) <= R*(S): a subset whose largest single-prior risk exceeds (1+slack)*best is discarded
%   without the minimax solve, where best is the smallest robust risk found so far (start: the risk of the
%   known design Sinc, or Inf when Sinc is empty). The subsets that pass are solved with PR_MINIMAX.
%   E.S, E.R       the optimal design and its minimax risk
%   E.n, E.nfull   subsets visited and subsets solved in full
%   E.list, E.listR  all solved designs with R*(S) <= (1+slack)*E.R, sorted (slack default 0.05)
%   Candidates listed in Q.fix (a free offset) belong to every design and do not count in k.
    if nargin < 3, Sinc = []; end
    if nargin < 4 || isempty(slack), slack = 0.05; end
    if nargin < 5 || isempty(tol), tol = 1e-9; end
    m = Q.m; K = Q.K; fix = []; if isfield(Q, 'fix'), fix = Q.fix; end
    free = setdiff(1:m, fix); C = nchoosek(free, k); n = size(C, 1); nf = numel(fix);
    if nf > 0, C = [C repmat(fix(:)', n, 1)]; end
    Ak = cell(1, K); for j = 1:K, Ak{j} = Q.A(:, :, j); end
    best = inf; bestS = []; L = zeros(0, k + nf); LR = zeros(0, 1); nfull = 0;
    if ~isempty(Sinc), bestS = [sort(setdiff(Sinc(:)', fix)), fix(:)']; best = pr_minimax(Q, bestS, tol); end
    % order of the priors in the screen: the prior with the largest goal variance first
    [~, ord] = sort(Q.s, 'descend');
    for q = 1:n
        S = C(q, :); N = diag(Q.gn(S)); cut = (1 + slack) * best; pass = true;
        for j = ord
            bS = Q.b(S, j);
            if Q.s(j) - bS' * ((Ak{j}(S, S) + N) \ bS) > cut, pass = false; break; end
        end
        if ~pass, continue; end
        nfull = nfull + 1;
        R = pr_minimax(Q, S, tol);
        if R <= cut
            L(end + 1, :) = S; LR(end + 1, 1) = R; %#ok<AGROW>
            if R < best, best = R; bestS = S; end
        end
    end
    keep = LR <= (1 + slack) * best; L = L(keep, :); LR = LR(keep);
    [LR, o] = sort(LR); L = L(o, :);
    E = struct('S', bestS, 'R', best, 'n', n, 'nfull', nfull, 'list', L, 'listR', LR);
end
