function B = mg_batch(F, Qd, H, sig, P0, nsteps)
%MG_BATCH  Joint Gaussian law of the initial augmented state X0 and the data y_{1:n}.
%
%   B = MG_BATCH(F, Qd, H, sig, P0, nsteps) for x_{k+1} = F x_k + xi_k (xi_k ~ N(0, Qd)), y_k = H x_k + e_k
%   (e_k ~ N(0, diag(sig.^2))), x_0 ~ N(0, P0). Returns
%     B.Phi   stacked H F^k (k = 1..nsteps): y = Phi X0 + (process noise part) + e,
%     B.Sp    covariance of the process-noise part of the data,
%     B.R     diagonal of the observation-noise covariance,
%     B.S     covariance of the data: Phi P0 Phi' + Sp + diag(R),
%     B.Cxy   Cov(X0, y) = P0 Phi'.
%   The data are ordered by time, then by sensor.

    n = size(F, 1); m = size(H, 1);
    Phi = zeros(m * nsteps, n);
    Fk = eye(n); Pp = zeros(n); PH = cell(nsteps, 1); HF = cell(nsteps, 1);
    for k = 1:nsteps
        Fk = F * Fk;
        Pp = F * Pp * F' + Qd;
        Phi((k-1)*m + (1:m), :) = H * Fk;
        PH{k} = Pp * H';
    end
    HF{1} = H;
    for d = 2:nsteps
        HF{d} = HF{d-1} * F;
    end
    Sp = zeros(m * nsteps);
    for j = 1:nsteps
        cj = (j-1)*m + (1:m);
        for i = j:nsteps
            blk = HF{i-j+1} * PH{j};
            ci = (i-1)*m + (1:m);
            Sp(ci, cj) = blk;
            if i ~= j, Sp(cj, ci) = blk'; end
        end
    end
    Sp = 0.5 * (Sp + Sp');
    B.Phi = Phi; B.Sp = Sp; B.R = repmat(sig(:).^2, nsteps, 1);
    B.S = Phi * P0 * Phi' + Sp + diag(B.R); B.S = 0.5 * (B.S + B.S');
    B.Cxy = P0 * Phi'; B.m = m; B.nsteps = nsteps;
end
