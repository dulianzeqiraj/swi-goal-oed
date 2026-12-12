function D = mg_deceive(Kv, Gth, Cth, sr, mth)
%MG_DECEIVE  Deception index and exact coverage of nominal intervals (Theorem 3).
%
%   D = MG_DECEIVE(Kv, Gth, Cth, sr) for a goal whose reduced-model estimate is Kv' y (Kv = K' v, the row
%   of the gain that gives the goal), the data response Gth of the omitted closure coefficients, their
%   prior covariance Cth and the posterior standard deviation sr of the reduced model. mth (optional) is
%   the prior mean of the closure coefficients.
%   Returns D.rho2 (deception index squared), D.beta (standardised bias), D.cov90, D.cov95 (coverage of
%   the nominal 90% and 95% intervals) and D.rmsz (root-mean-square standardised error).
    if nargin < 5, mth = zeros(size(Gth, 2), 1); end
    t = Gth' * Kv(:);
    D.rho2 = (t' * Cth * t) / sr^2;
    D.beta = (t' * mth) / sr;
    s = sqrt(1 + D.rho2);
    for a = [0.90 0.95]
        z = mg_ninv(0.5 + a / 2);
        c = mg_ncdf((z - D.beta) / s) - mg_ncdf((-z - D.beta) / s);
        D.(sprintf('cov%d', round(100 * a))) = c;
    end
    D.rmsz = sqrt(1 + D.rho2 + D.beta^2);
end
