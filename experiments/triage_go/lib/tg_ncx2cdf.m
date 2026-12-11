function p = tg_ncx2cdf(x, k, lam)
%TG_NCX2CDF  Distribution function of the noncentral chi-square law with k degrees of freedom and
%noncentrality lam, as the Poisson mixture of central laws: sum_j e^(-lam/2) (lam/2)^j / j! P(chi2_(k+2j) <= x).
%   x and lam may be arrays of the same size (or scalars).

    if isscalar(x) && ~isscalar(lam), x = x * ones(size(lam)); end
    if isscalar(lam) && ~isscalar(x), lam = lam * ones(size(x)); end
    p = zeros(size(x));
    for i = 1:numel(x)
        L = lam(i) / 2; J = max(60, ceil(L + 12 * sqrt(L + 1) + 30));
        j = 0:J;
        w = exp(-L + j * log(max(L, realmin)) - gammaln(j + 1));
        if L == 0, w = [1, zeros(1, J)]; end
        c = gammainc(x(i) / 2, (k + 2 * j) / 2);
        p(i) = sum(w .* c);
    end
    p = min(max(p, 0), 1);
end
