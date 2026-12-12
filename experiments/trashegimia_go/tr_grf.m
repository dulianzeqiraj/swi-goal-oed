function [E, idx] = tr_grf(B, ell, ellz, n)
%TR_GRF n random shapes e = Phi(Z) in (0, 1) on the low-permeability zone (cells idx), Z a standard Gaussian field
%   with exponential covariance and correlation lengths ell (horizontal) and ellz (vertical), in m. E: numel(idx) x n.
idx = find(B.low); X = B.xs(idx); Z = B.zs(idx);
Cv = exp(-sqrt(((X - X') / ell) .^ 2 + ((Z - Z') / ellz) .^ 2));
Lc = chol(Cv + 1e-8 * eye(numel(idx)), 'lower');
E = 0.5 * erfc(-(Lc * randn(numel(idx), n)) / sqrt(2));
end
