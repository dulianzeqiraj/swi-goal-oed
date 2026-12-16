function [v, a] = pr_bayes(Q, S, lam, gneff)
%PR_BAYES  Bayes weights and risk of the goal for the mixture prior sum_k lam(k)*M_k and the sensors S.
%   [v, a] = PR_BAYES(Q, S, lam) returns the posterior variance v of the goal and the weights a of the
%   observations S (the estimate is a'*(y_S - G_S*mu0) + h*mu0). lam is 1-by-K, nonnegative, with sum 1.
%   PR_BAYES(Q, S, lam, gneff) uses the noise variances gneff in place of Q.gn(S).
    S = S(:)'; lam = lam(:);
    if nargin < 4 || isempty(gneff), gneff = Q.gn(S); end
    k = numel(S);
    A = zeros(k); 
    for j = find(lam' ~= 0), A = A + lam(j) * Q.A(S, S, j); end
    b = Q.b(S, :) * lam; s = Q.s * lam;
    a = (A + diag(gneff(:))) \ b;
    v = s - b' * a;
end
