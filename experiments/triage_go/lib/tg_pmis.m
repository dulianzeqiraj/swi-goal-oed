function [P, lo, hi] = tg_pmis(delta, psi)
%TG_PMIS  Probability that the generalized likelihood ratio picks the wrong one of two anomalies with
%rank-one signatures (Theorem 2 of the article).
%
%   [P, lo, hi] = TG_PMIS(delta, psi): delta = |a| ||u|| is the whitened size of the true anomaly and psi in
%   [0, pi/2] the angle between the whitened signatures (|cos psi| = |u'v| / (||u|| ||v||)). Then
%       P  = Phi(-delta sin(psi/2)) Phi(delta cos(psi/2)) + Phi(delta sin(psi/2)) Phi(-delta cos(psi/2)),
%   and Phi(-delta sin(psi/2)) = lo <= P <= hi = 2 Phi(-delta sin(psi/2)). Arrays broadcast.

    s = sin(psi / 2); c = cos(psi / 2);
    Ph = @(z) 0.5 * erfc(-z / sqrt(2));
    P = Ph(-delta .* s) .* Ph(delta .* c) + Ph(delta .* s) .* Ph(-delta .* c);
    lo = Ph(-delta .* s); hi = 2 * lo;
end
