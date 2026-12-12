function [logB, amean, avar] = tg_bayes(U, yw, s2)
%TG_BAYES  Exact Bayes factors of single anomalies against the normal model (Proposition 2).
%
%   [logB, amean, avar] = TG_BAYES(U, yw, s2): U (Ny-by-J) whitened signatures, yw (Ny-by-T) whitened data
%   (T sets of data), s2 (1-by-J) prior variances of the amplitudes. For anomaly j,
%       log B_j = -1/2 log(1 + s2_j q_j) + 1/2 s2_j z_j^2 / (1 + s2_j q_j),  z_j = u_j' yw,  q_j = u_j' u_j,
%   and the posterior of its amplitude is Gaussian with mean s2_j z_j / (1 + s2_j q_j) and variance
%   s2_j / (1 + s2_j q_j). Outputs are J-by-T (avar J-by-1).

    q = sum(U.^2, 1)'; s2 = s2(:);
    z = U' * yw;
    den = 1 + s2 .* q;
    logB = -0.5 * log(den) + 0.5 * (s2 ./ den) .* z.^2;
    amean = (s2 ./ den) .* z; avar = s2 ./ den;
end
