function E = pr_fk_moments(V, cells, priors, N, seed)
%PR_FK_MOMENTS  First and second moments of the heads at the candidate wells and of the goal, by simulation.
%   E = PR_FK_MOMENTS(V, cells, priors, N, seed) draws N standard normal vectors z (the same for every prior)
%   and runs the flow model V (PR_FK_SOLVER) for theta = priors{k}.mean + priors{k}.L*z. For each prior k:
%   E.Ey(:,k), E.Eq(k) the means of the heads at the cells and of the goal; E.Eyy(:,:,k), E.Eyq(:,k), E.Eqq(k)
%   the raw second moments. E.N is the number of draws. E.Y (m-by-N-by-K) and E.q (N-by-K) hold the draws.
    if nargin < 5, seed = 1; end
    randn('seed', seed); %#ok<RAND>
    K = numel(priors); m = numel(cells); n = size(priors{1}.L, 1);
    Z = randn(n, N);
    E.Ey = zeros(m, K); E.Eq = zeros(1, K); E.Eyy = zeros(m, m, K); E.Eyq = zeros(m, K); E.Eqq = zeros(1, K); E.N = N;
    E.Y = zeros(m, N, K); E.q = zeros(N, K);
    for k = 1:K
        Y = zeros(m, N); q = zeros(1, N);
        for i = 1:N
            hh = V.solve(priors{k}.mean + priors{k}.L * Z(:, i));
            Y(:, i) = hh(cells); q(i) = V.goal(hh);
        end
        E.Ey(:, k) = mean(Y, 2); E.Eq(k) = mean(q);
        E.Eyy(:, :, k) = Y * Y' / N; E.Eyq(:, k) = Y * q' / N; E.Eqq(k) = q * q' / N;
        E.Y(:, :, k) = Y; E.q(:, k) = q';
    end
end
