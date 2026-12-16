function [S, val] = pr_design(crit, m, k, S0)
%PR_DESIGN  Sensor selection by greedy forward steps followed by pairwise exchanges.
%   [S, val] = PR_DESIGN(crit, m, k) minimises crit(S) over the subsets S of 1..m with k elements: sensors are
%   added one at a time, then one chosen sensor is exchanged for one outside the design as long as an exchange
%   lowers the criterion. crit is a function handle. PR_DESIGN(crit, m, k, S0) starts from the design S0.
%   The result is a local optimum for exchanges; PR_ENUM gives the global optimum of small problems.
    if nargin < 4, S0 = []; end
    S = S0(:)';
    while numel(S) < k
        best = inf; bj = 0;
        for j = setdiff(1:m, S)
            v = crit([S j]);
            if v < best, best = v; bj = j; end
        end
        S = [S bj]; %#ok<AGROW>
    end
    val = crit(S); improved = true;
    while improved
        improved = false; best = val; bi = 0; bj = 0;
        for i = 1:numel(S)
            for j = setdiff(1:m, S)
                T = S; T(i) = j; v = crit(T);
                if v < best * (1 - 1e-12), best = v; bi = i; bj = j; end
            end
        end
        if bi > 0, S(bi) = bj; val = best; improved = true; end
    end
    [S, o] = sort(S); %#ok<ASGLU>
end
