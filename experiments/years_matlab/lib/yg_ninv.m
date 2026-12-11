function x = yg_ninv(p)
%YG_NINV  Quantile of the standard normal law (no toolbox). The value of erfcinv is refined by two Newton
%steps on Phi(x) = p, with Phi from erfc, so that quantiles far in the lower tail (p down to 1e-300) keep a
%relative precision of about 1e-15.
    x = -sqrt(2) * erfcinv(2 * p);
    ok = isfinite(x) & p >= realmin & p < 1;
    x(p > 0 & p < realmin) = -Inf;                     % denormal: beyond the range of the refinement
    for it = 1:2
        d = (0.5 * erfc(-x(ok) / sqrt(2)) - p(ok)) ./ (exp(-0.5 * x(ok).^2) / sqrt(2 * pi));
        x(ok) = x(ok) - d;
    end
end
