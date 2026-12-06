function Z = tr2_gauss(B, ell, ellz, n)
%TR2_GAUSS n standard Gaussian fields on the cells of the low-permeability zone (B.low), as columns of Z, with
%   exponential covariance and correlation lengths ell (horizontal) and ellz (vertical), in m.
idx = find(B.low); X = B.xs(idx); Zc = B.zs(idx);
Cv = exp(-sqrt(((X - X') / ell) .^ 2 + ((Zc - Zc') / ellz) .^ 2));
Z = chol(Cv + 1e-8 * eye(numel(idx)), 'lower') * randn(numel(idx), n);
end
