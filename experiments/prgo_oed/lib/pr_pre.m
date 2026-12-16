function Q = pr_pre(G, h, gn, Ms)
%PR_PRE  Data-space quantities of a design problem with a class of priors.
%   Q = PR_PRE(G, h, gn, Ms)
%   G  : m-by-n sensitivities of the m candidate observations
%   h  : 1-by-n sensitivity of the scalar goal q = h*theta
%   gn : m-by-1 noise variances of the candidates
%   Ms : cell array of K second-moment matrices of the prior (n-by-n, symmetric positive semidefinite)
%   Q.A(:,:,k) = G*Ms{k}*G',  Q.b(:,k) = G*Ms{k}*h',  Q.s(k) = h*Ms{k}*h'.
%   Every risk of a linear estimate of the goal is a function of these quantities only.
    [m, n] = size(G); K = numel(Ms); h = h(:);
    assert(numel(h) == n && numel(gn) == m, 'pr_pre: sizes of G, h and gn do not agree');
    Q.m = m; Q.n = n; Q.K = K; Q.gn = gn(:);
    Q.A = zeros(m, m, K); Q.b = zeros(m, K); Q.s = zeros(1, K);
    for k = 1:K
        M = 0.5 * (Ms{k} + Ms{k}');
        GM = G * M;
        Ak = GM * G'; Q.A(:, :, k) = 0.5 * (Ak + Ak');
        Q.b(:, k) = GM * h;
        Q.s(k) = h' * M * h;
    end
end
