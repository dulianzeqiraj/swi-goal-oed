function [means, covs, fcovs] = mg_kf(m0, C0, Y, F, Qd, H, sig, src)
%MG_KF  Kalman filter of x_{k+1} = F x_k + xi_k, y_k = H x_k + e_k; Y is m-by-nsteps.
%   Returns the analysis means (n-by-nsteps), and, when asked, the analysis covariances and the forecast
%   covariances (cell arrays). src (optional, n-by-1) is a known deterministic increment of every step.
    if nargin < 8, src = zeros(size(m0)); end
    [m, ns] = size(Y); n = numel(m0);
    R = diag(sig(:).^2);
    mm = m0(:); CC = C0;
    means = zeros(n, ns);
    keep = nargout > 1;
    if keep, covs = cell(ns, 1); fcovs = cell(ns, 1); end
    for k = 1:ns
        mm = F * mm + src; CC = F * CC * F' + Qd; CC = 0.5 * (CC + CC');
        if keep, fcovs{k} = CC; end
        Sk = H * CC * H' + R;
        Kk = (CC * H') / Sk;
        mm = mm + Kk * (Y(:, k) - H * mm);
        CC = CC - Kk * H * CC; CC = 0.5 * (CC + CC');
        means(:, k) = mm;
        if keep, covs{k} = CC; end
    end
end
