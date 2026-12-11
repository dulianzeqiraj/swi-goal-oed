function Z = pb_system(P)
%PB_SYSTEM  The synthetic aquifer of PROBIT-GO as a discrete linear Gaussian system (one step = P.dt).
%
%   Z = PB_SYSTEM(P) with P from PB_PAR. States: heads and clay compartments with the anomalies of sea
%   level (eta_ia, Ornstein-Uhlenbeck, and eta0, constant), of recharge (rho) and the unknown abstraction E
%   (MG_TESTBED, MG_BUILD), followed by the anomalies zeta'_j of the depth of the mixing zone at P.xz:
%       d zeta'_j = [ (h(x_j) - eta_ia - eta0)/delta - zeta'_j ] / Tz dt + sqrt(2 sd_z^2 / Tz) dW_j,
%   the W_j correlated as exp(-|x_i - x_j|/ell_z).
%   The prior at time zero, P0, is the covariance of the Kalman filter after P.spin years of monthly
%   readings of the four piezometers (standard deviation P.sig_obs), started from the prior of MG_TESTBED
%   and from the stationary covariance sd_z^2 exp(-|x_i - x_j|/ell_z) for the interface.
%   Fields: N, F, Qd, P0, Hh (piezometers), sigh, iz (indices of the interface states), zbar, xz, A, Qc
%   (intensity matrix),
%   S (MG_BUILD output), T (testbed).

    T = mg_testbed(P);
    names = {'eta_ia', 'rho', 'eta0', 'E'};
    S = mg_build(T.G, names);
    nz = numel(P.xz); N0 = S.N; N = N0 + nz;
    A = zeros(N); A(1:N0, 1:N0) = S.A;
    Rz = exp(-abs(P.xz(:) - P.xz(:)') / P.ell_z);
    Qc = blkdiag(diag(S.Qc(:)), 2 * P.sd_z^2 / P.Tz * Rz);
    iz = N0 + (1:nz);
    for j = 1:nz
        c = floor(P.xz(j) / T.dx) + 1;
        A(iz(j), c) = 1 / (P.delta * P.Tz);
        A(iz(j), S.idx.eta_ia) = -1 / (P.delta * P.Tz);
        A(iz(j), S.idx.eta0) = -1 / (P.delta * P.Tz);
        A(iz(j), iz(j)) = -1 / P.Tz;
    end
    [F, Qd] = pb_disc(A, Qc, P.dt);
    Qd = 0.5 * (Qd + Qd');
    P00 = zeros(N); P00(1:N0, 1:N0) = T.prior(S);
    P00(iz, iz) = P.sd_z^2 * Rz;
    [Hh, sigh] = T.obs(S, false);
    Hh = [Hh, zeros(size(Hh, 1), nz)];
    R = diag(sigh.^2);
    C = P00;
    for k = 1:round(P.spin / P.dt)
        C = F * C * F' + Qd;
        K = C * Hh' / (Hh * C * Hh' + R);
        C = (eye(N) - K * Hh) * C * (eye(N) - K * Hh)' + K * R * K';
        C = 0.5 * (C + C');
    end
    Z = struct('N', N, 'F', F, 'Qd', Qd, 'P0', C, 'Hh', Hh, 'sigh', sigh(:), 'iz', iz, 'zbar', P.zbar(:), ...
               'xz', P.xz, 'A', A, 'Qc', Qc, 'S', S, 'T', T);
end
