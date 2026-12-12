function R = yg_lrv(L, Hr, Jr, Om)
%YG_LRV  Long-run variance of the quadratic signal c_t = r_t' Om r_t, r_t = Hr s_t + Jr n_t, in the
%   stationary Gaussian logged world L (Theorem 4):
%       sum_k Cov(c_0, c_k) = 2 tr(Om C0 Om C0) + 4 tr(Hr' Om Hr X),   X = Phi X Phi' + D Om D',
%   C0 = Cov(r_t), D = Phi Sig Hr' + Gam N Jr' (so that Cov(r_{t+k}, r_t) = Hr Phi^{k-1} D, k >= 1).
%   Modal form: with Phi = U diag(lam) U^{-1}, the second term is 4 sum_ij a_ji b_ij / (1 - lam_i lam_j),
%   a = U.' Hr' Om Hr U, b = U^{-1} D Om D' U^{-.'}: pairs of closed-loop modes weighted by how much the
%   signal loads on them, amplified by the memory 1/(1 - lam_i lam_j) of the pair.
    C0 = Hr * L.Sig * Hr' + Jr * L.N * Jr';
    R.mean = trace(Om * C0);
    R.var = 2 * trace(Om * C0 * Om * C0);
    D = L.Phi * L.Sig * Hr' + L.Gam * L.N * Jr';
    X = yg_stein(L.Phi, D * Om * D');
    R.lrv = R.var + 4 * trace(Hr' * Om * Hr * X);
    R.tau = R.lrv / R.var;
    [U, Lm] = eig(L.Phi); lam = diag(Lm);
    a = U.' * (Hr' * Om * Hr) * U; b = U \ (D * Om * D') / U.';
    Cp = 4 * (a.' .* b) ./ (1 - lam * lam.');          % contribution of the pair (i, j)
    R.lam = lam; R.pair = Cp; R.modal_check = abs(real(sum(Cp(:))) + R.var - R.lrv) / R.lrv;
    [~, is] = max(abs(lam));
    R.slow = lam(is);
    R.slow_share = real(sum(Cp(is, :)) + sum(Cp(:, is)) - Cp(is, is)) / R.lrv;
    R.mode_share = real(sum(Cp, 2) + sum(Cp, 1).' - diag(Cp)) / R.lrv;   % share of pairs touching each mode
    R.trel = 1 / (1 - max(abs(lam)));
end
