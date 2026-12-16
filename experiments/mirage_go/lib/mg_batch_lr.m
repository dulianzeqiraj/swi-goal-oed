function B = mg_batch_lr(F, Qd, H, sig, P0, nsteps, tol)
%MG_BATCH_LR  The joint Gaussian law of MG_BATCH for large state dimensions, with the process noise
%covariance factored at a relative tolerance tol (default 1e-12): Qd ~ Lq Lq' with Lq n-by-r.
%   P_j H' = sum_{l<j} F^l Lq (H F^l Lq)' is accumulated in n-by-m blocks, so no n-by-n product is formed
%   after the factorisation. Same fields as MG_BATCH, plus B.rank (r) and B.dropped (relative trace of
%   the part of Qd that the factor leaves out).
    if nargin < 7, tol = 1e-12; end
    n = size(F, 1); m = size(H, 1);
    Qd = 0.5 * (Qd + Qd'); [V, D] = eig(Qd); d = diag(D);
    keep = d > tol * max(d); Lq = V(:, keep) .* sqrt(d(keep))';
    B.rank = nnz(keep); B.dropped = sum(d(~keep & d > 0)) / sum(d(d > 0));
    Phi = zeros(m * nsteps, n); HF = cell(nsteps, 1); PH = cell(nsteps, 1);
    HFk = H;
    for k = 1:nsteps
        HF{k} = HFk;                                        % H F^(k-1)
        HFk = HFk * F;                                      % H F^k
        Phi((k-1)*m + (1:m), :) = HFk;
    end
    % P_j H' (j = 1..nsteps): P_j = F P_{j-1} F' + Qd  =>  P_j H' = sum_{l=0}^{j-1} F^l Qd (H F^l)'
    Pj = zeros(n, m); U = Lq;
    for j = 1:nsteps
        Pj = Pj + U * (H * U)';                             % adds F^(j-1) Qd (H F^(j-1))'
        PH{j} = Pj;
        U = F * U;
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
