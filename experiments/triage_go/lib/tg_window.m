function W = tg_window(Z, n, types)
%TG_WINDOW  Joint law of a window of n daily readings under the normal model, its whitening, and the
%whitened signatures of the anomalies.
%
%   W = TG_WINDOW(Z, n, types) for the system Z of TG_SYSTEM: Sigma is the covariance of the data of the
%   window under the normal model (prior of the state at the opening of the window, process noise and
%   measurement noise; Eq. (5) of the article), L its Cholesky factor, D the dictionary of TG_DICT and
%   U = L \ D.F the whitened signatures. A test or a posterior that uses the data y of the window uses the
%   whitened data L \ y.

    if nargin < 3, types = {'surge', 'drought', 'Ejump', 'spike', 'offset', 'drift'}; end
    B = mg_batch(Z.F, Z.Qd, Z.H, Z.sig, Z.P0, n);
    W.Sigma = B.S; W.L = chol(B.S, 'lower'); W.B = B; W.n = n; W.m = Z.m;
    W.D = tg_dict(Z, n, types);
    W.U = W.L \ W.D.F;
    W.q = sum(W.U.^2, 1);                       % whitened energies f' Sigma^-1 f
end
