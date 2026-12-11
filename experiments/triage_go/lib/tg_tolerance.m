function T = tg_tolerance(L, U, m, n, kmax, sets)
%TG_TOLERANCE  What survives faults of several sensors at once (Theorem 4 of the article).
%
%   T = TG_TOLERANCE(L, U, m, n, kmax) for the Cholesky factor L of the covariance of a window of n days
%   of m readings a day (ordered by day, then by sensor) and the whitened signatures U (n*m-by-J, columns
%   u_j = L \ f_j, amplitudes included). For every set S of at most kmax sensors whose readings may all be
%   faulty in any way, the information that survives is I_perp(S) = ||u - P_S u||^2, P_S the orthogonal
%   projection on the span V_S of the whitened readings of the sensors in S. Returns
%     T.Q       (cell) orthonormal bases of the single-sensor spaces V_i,
%     T.c       (m-by-m) cosines of the smallest principal angles, c_ij = ||Q_i' Q_j||_2,
%     T.q       (1-by-J) whole information ||u_j||^2,
%     T.loss1   (m-by-J) single losses ||P_i u_j||^2 / q_j,
%     T.kmin    (kmax-by-J) smallest I_perp(S) over the sets of k sensors, T.kset (cell) a minimizing set,
%     T.kcert   (kmax-by-J) the certified lower bound on that minimum from the single losses and the
%               cosines only: min over S of q (1 - min(1, sum_{i in S} loss_i / (1 - lambda_max(C_S)))),
%     T.sets    (cell) every set evaluated, T.Iperp (numel(sets)-by-J) its I_perp, T.lamS its
%               lambda_min(B_S' B_S), T.lower and T.upper the bounds max_i loss_i and sum_i loss_i / lamS
%               on the loss of the set, T.upper_c the same with 1 - lambda_max(C_S) for lamS.
%   With the optional cell array sets, only those sets are evaluated (kmax is then ignored for them).

    J = size(U, 2); Ny = n * m;
    T.Q = cell(1, m);
    for i = 1:m
        rows = (0:n - 1) * m + i;
        [T.Q{i}, ~] = qr(full(L \ sparse(rows, 1:n, 1, Ny, n)), 0);
    end
    T.c = zeros(m);
    for i = 1:m
        for j = i + 1:m
            T.c(i, j) = norm(T.Q{i}' * T.Q{j}); T.c(j, i) = T.c(i, j);
        end
    end
    T.q = sum(U.^2, 1);
    T.loss1 = zeros(m, J);
    for i = 1:m, T.loss1(i, :) = sum((T.Q{i}' * U).^2, 1) ./ T.q; end
    if nargin < 6 || isempty(sets)
        sets = {};
        for k = 1:min(kmax, m)
            C = nchoosek(1:m, k);
            for r = 1:size(C, 1), sets{end + 1} = C(r, :); end
        end
    end
    ns = numel(sets);
    T.sets = sets; T.Iperp = zeros(ns, J); T.lamS = zeros(ns, 1);
    T.lower = zeros(ns, J); T.upper = zeros(ns, J); T.upper_c = zeros(ns, J); T.size = zeros(ns, 1);
    for s = 1:ns
        S = sets{s}; k = numel(S); T.size(s) = k;
        B = [T.Q{S}];
        [QS, ~] = qr(B, 0);
        T.Iperp(s, :) = T.q - sum((QS' * U).^2, 1);
        if k == 1
            T.lamS(s) = 1;
        else
            T.lamS(s) = max(0, min(eig(B' * B)));
        end
        lmc = 1 - max(eig(T.c(S, S)));                          % 1 - lambda_max(C_S) <= lambda_min(B' B)
        sl = sum(T.loss1(S, :), 1);
        T.lower(s, :) = max(T.loss1(S, :), [], 1);
        T.upper(s, :) = min(1, sl / max(T.lamS(s), eps));
        if lmc > 0, T.upper_c(s, :) = min(1, sl / lmc); else, T.upper_c(s, :) = 1; end
    end
    T.Iperp = max(T.Iperp, 0);
    K = max(T.size);
    T.kmin = nan(K, J); T.kcert = nan(K, J); T.kset = cell(K, J);
    for k = 1:K
        idx = find(T.size == k);
        if isempty(idx), continue; end
        for j = 1:J
            [T.kmin(k, j), r] = min(T.Iperp(idx, j)); T.kset{k, j} = sets{idx(r)};
            T.kcert(k, j) = min(T.q(j) * (1 - T.upper_c(idx, j)));
        end
    end
end
