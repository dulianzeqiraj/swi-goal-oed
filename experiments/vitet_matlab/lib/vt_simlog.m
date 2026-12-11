function [Y, Qp, S] = vt_simlog(L, T, nrep, seed)
%VT_SIMLOG  Simulates nrep independent stationary records of T months of the linear logged world L.
%   Y: ny x T x nrep records, Qp: T x nrep pumping, S: ns x T x nrep states (if requested).
%   The first state is drawn from the stationary law.
    rs = randn('state'); randn('state', seed);
    ns = L.ns; nn = L.nn;
    [U, E] = eig((L.Sig + L.Sig') / 2); R0 = U * diag(sqrt(max(diag(E), 0)));
    s = R0 * randn(ns, nrep);
    sdn = sqrt(diag(L.N));
    Y = zeros(L.ny, T, nrep); Qp = zeros(T, nrep);
    keepS = nargout > 2;
    if keepS, S = zeros(ns, T, nrep); end
    for t = 1:T
        nz = sdn .* randn(nn, nrep);
        Y(:, t, :) = reshape(L.Hy * s + L.Jy * nz, L.ny, 1, nrep);
        Qp(t, :) = L.Hq * s + L.Jq * nz;
        if keepS, S(:, t, :) = reshape(s, ns, 1, nrep); end
        s = L.Phi * s + L.Gam * nz;
    end
    randn('state', rs);
end
