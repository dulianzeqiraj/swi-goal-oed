function O = tg_innov(Z, P0, Fsig, n)
%TG_INNOV  Kalman filter of the normal model over n days and the innovation signatures of anomalies
%(Theorem 1 of the article).
%
%   O = TG_INNOV(Z, P0, Fsig, n): Z from TG_SYSTEM, P0 the covariance of the state at the opening of the
%   window, Fsig (n*m-by-J) data signatures of J anomalies (columns of TG_DICT, ordered by day then sensor).
%   An anomaly of unit amplitude changes the innovation of day k by d_k = f_k - H F J_(k-1), where J_k is
%   the response of the analysis, J_k = F J_(k-1) + K_k d_k, J_0 = 0. Returns
%     O.Lk    (cell) Cholesky factors of the innovation covariances S_k (lower),
%     O.K     (cell) gains, O.Pa (cell) analysis covariances,
%     O.W     (n*m-by-J) whitened innovation signatures Lk^-1 d_k stacked by day,
%     O.c     (n-by-J) daily contributions d_k' S_k^-1 d_k.
    m = Z.m; J = size(Fsig, 2); R = diag(Z.sig.^2);
    C = P0; Jr = zeros(Z.N, J); O.W = zeros(n * m, J); O.c = zeros(n, J);
    O.Lk = cell(n, 1); O.K = cell(n, 1); O.Pa = cell(n, 1);
    for k = 1:n
        C = Z.F * C * Z.F' + Z.Qd; C = 0.5 * (C + C');
        S = Z.H * C * Z.H' + R; S = 0.5 * (S + S');
        K = (C * Z.H') / S;
        rows = (k - 1) * m + (1:m);
        Jp = Z.F * Jr;
        d = Fsig(rows, :) - Z.H * Jp;
        Jr = Jp + K * d;
        Lk = chol(S, 'lower');
        w = Lk \ d;
        O.W(rows, :) = w; O.c(k, :) = sum(w.^2, 1);
        C = C - K * Z.H * C; C = 0.5 * (C + C');
        O.Lk{k} = Lk; O.K{k} = K; O.Pa{k} = C;
    end
end
