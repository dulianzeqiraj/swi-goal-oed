function R = mg_exp_residual()
%MG_EXP_RESIDUAL  What the residuals of the reduced analyst can see (Proposition 5) and the price of honesty
%as confounding (Corollary 6), after ten years of monthly heads at the four piezometers of the synthetic aquifer.
%
%   The goal is the abstraction E; the four closure coefficients th0..th3 are omitted. In the whitened,
%   prior-augmented system of Eq. (25) (nuisance states integrated into the whitening), the signal of the
%   omitted terms is split by the projector P_b on the range of the carried signature:
%     R1  the error of the reduced estimate computed from P_b s alone equals the deception index of the
%         reduced posterior (mg_deceive), so the aligned part carries all the deception;
%     R2  the expected squared norm of the whitened residual grows by tr((I - P_b) S_th) with the omission,
%         checked against 4000 Monte Carlo twins; compared with the standard deviation sqrt(2 N) of that
%         norm without the omission, this is what any residual test can see;
%     R3  Corollary 6: Pi = 1/(1 - R^2), R^2 the share of the honest posterior variance of E explained by
%         the omitted terms, and R^2 <= cos^2 of the smallest principal angle.
%   The same twins give the standardized error of the reduced estimate against the residual statistic
%   (Fig. 9 of the article). Writes out/residual.mat and the twins to out/residual_twins.mat.

    mg_setup(); P = mg_par(); T = mg_testbed(P); tic;
    here = fileparts(mfilename('fullpath'));
    lg = fopen(fullfile(here, 'out', 'log_residual.txt'), 'w');
    say = @(varargin) fprintf_both(lg, varargin{:});
    base = {'eta_ia', 'rho', 'eta0', 'E'}; hats = {'th0', 'th1', 'th2', 'th3'};
    m = numel(P.xobs); yrs = 10; nd = round(yrs / P.dt) * m;
    Zf = mg_tb_system(T, [base, hats], false, yrs);
    Zb = mg_tb_system(T, base, false, yrs);
    ib = Zf.S.idx.E; it = cellfun(@(s) Zf.S.idx.(s), hats); nx = Zf.S.N; keep = setdiff(1:nx, it);
    Sx = Zf.B.S(1:nd, 1:nd); Phx = Zf.B.Phi(1:nd, :);
    Sr = Sx - Phx(:, it) * Zf.P0(it, it) * Phx(:, it)';            % data covariance without theta
    Snu = Sr - Phx(:, ib) * Zf.P0(ib, ib) * Phx(:, ib)';           % ... and without b: the nuisance
    Ln = chol(0.5 * (Snu + Snu'), 'lower');
    Cb = Zf.P0(ib, ib); Ct = Zf.P0(it, it); p = numel(it);
    Gb = [Ln \ Phx(:, ib); sqrtm(inv(Cb))];                        % carried: data rows and prior row of b
    Gs = [Ln \ Phx(:, it); zeros(1, p)];                           % omitted signal (no prior row of theta)
    [Qb, Rb] = qr(Gb, 0);
    Pb = @(X) Qb * (Qb' * X);
    % ------------------------------------------------------------------------- R1: the aligned part deceives
    Wb = Rb \ Qb';                                                  % (Gb'Gb)^{-1} Gb'
    sr2 = 1 / (Rb' * Rb);                                           % reported variance of E
    e_al = Wb * Pb(Gs); e_full = Wb * Gs;
    rho2_al = (e_al * Ct * e_al') / sr2; rho2_full = (e_full * Ct * e_full') / sr2;
    [Cr, Kr] = mg_post(Zb.P0, Zb.B.Cxy, Zb.B.S, nd);
    vE = Zb.G.V(:, strcmp(Zb.G.names, 'E'));
    D = mg_deceive(Kr' * vE, Zf.B.Phi(1:nd, it), Ct, sqrt(vE' * Cr * vE));
    R.rho2_aligned = rho2_al; R.rho2_full = rho2_full; R.rho2_post = D.rho2;
    R.rho2_err = max(abs([rho2_al, rho2_full] - D.rho2)) / D.rho2;
    R.sr_check = abs(sqrt(sr2) - sqrt(vE' * Cr * vE)) / sqrt(sr2);
    say('R1 E after %d yr: rho^2 from P_b s %.6g, from s %.6g, from the reduced posterior %.6g (rel err %.1e); sd check %.1e\n', ...
        yrs, rho2_al, rho2_full, D.rho2, R.rho2_err, R.sr_check);
    % ------------------------------------------------------------------------- R2: what the residual sees
    St = Gs * Ct * Gs'; tot = trace(St);
    vis = tot - trace(Qb' * St * Qb);                               % tr((I - P_b) S_th)
    N = nd; sd_chi = sqrt(2 * N);
    R.signal_energy = tot; R.visible_energy = vis; R.visible_share = vis / tot; R.ndata = N; R.sd_chi2 = sd_chi;
    R.excess_over_sd = vis / sd_chi;
    % Monte Carlo: whitened residual of the reduced analyst with and without the omitted terms
    ntw = 4000; randn('seed', 21);
    Lc = mg_factor(Ct);
    E0 = randn(N + 1, ntw); TH = Lc * randn(size(Lc, 2), ntw);
    r0 = E0 - Pb(E0); r1 = r0 + (Gs * TH - Pb(Gs * TH));
    q0 = sum(r0.^2, 1); q1 = sum(r1.^2, 1);
    R.mc_mean_without = mean(q0); R.mc_mean_with = mean(q1); R.mc_excess = mean(q1) - mean(q0);
    R.mc_excess_se = std(q1 - q0) / sqrt(ntw);
    crit = N + mg_ninv(0.95) * sd_chi;                              % one-sided 5% chi-square test (normal approx.)
    R.power_mc = mean(q1 > crit); R.size_mc = mean(q0 > crit);
    say('R2 signal energy %.4g, visible %.4g (%.2f%%), %d data: sd of |r|^2 %.1f, excess/sd %.3f | MC: excess %.4g +- %.2g, size %.3f, power %.3f\n', ...
        tot, vis, 100 * R.visible_share, N, sd_chi, R.excess_over_sd, R.mc_excess, R.mc_excess_se, R.size_mc, R.power_mc);
    % the same twins: standardized error of the reduced estimate of E against the residual test
    Z0 = (Wb * E0) / sqrt(sr2); Z1 = (Wb * (E0 + Gs * TH)) / sqrt(sr2); z90 = mg_ninv(0.95);
    pass = q1 <= crit; miss = abs(Z1) > z90;
    R.var_Z_mc = var(Z1); R.var_Z0_mc = var(Z0); R.cov90_mc = mean(~miss); R.cov90_null_mc = mean(abs(Z0) <= z90);
    R.pass_share = mean(pass); R.pass_and_miss = mean(pass & miss);
    R.miss_given_pass = sum(pass & miss) / max(1, sum(pass)); R.miss_given_reject = sum(~pass & miss) / max(1, sum(~pass));
    cc = corrcoef(Z1.^2, q1); R.corr_Z2_q = cc(1, 2); R.max_absZ_pass = max(abs(Z1(pass)));
    R.median_absZ_pass = median(abs(Z1(pass))); R.median_absZ_reject = median(abs(Z1(~pass)));
    say(['R2b twins: var Z %.4g (1 + rho^2 = %.4g), var Z without omission %.4f; coverage of the 90%% interval %.4f ', ...
         '(without omission %.4f); test passed by %.3f; interval missed among passed %.4f, among rejected %.4f; ', ...
         'corr(Z^2, |r|^2) %.3f; max |Z| among passed %.1f; median |Z| passed %.2f, rejected %.2f\n'], R.var_Z_mc, ...
        1 + rho2_full, R.var_Z0_mc, R.cov90_mc, R.cov90_null_mc, R.pass_share, R.miss_given_pass, R.miss_given_reject, ...
        R.corr_Z2_q, R.max_absZ_pass, R.median_absZ_pass, R.median_absZ_reject);
    tw.Z0 = Z0; tw.Z1 = Z1; tw.q0 = q0; tw.q1 = q1; tw.crit = crit; tw.N = N; tw.sd_chi = sd_chi; tw.z90 = z90;
    save(fullfile(here, 'out', 'residual_twins.mat'), 'tw');
    % ------------------------------------------------------------------------- R3: Corollary 6
    Cf = mg_post(Zf.P0, Zf.P0 * Phx', Sx, nd);
    C1 = Cf(ib, ib); Cbt = Cf(ib, it); Ctt = Cf(it, it);
    R2 = (Cbt / Ctt * Cbt') / C1;
    Cred = mg_post(Zf.P0(keep, keep), Zf.P0(keep, keep) * Phx(:, keep)', Sr, nd);
    [~, jb] = ismember(ib, keep); price = C1 / Cred(jb, jb);
    Gt3 = [Gs; sqrtm(inv(Ct))]; Gb3 = [Gb; zeros(p, 1)];
    [Qb3, ~] = qr(Gb3, 0); [Qt3, ~] = qr(Gt3, 0); c1 = max(svd(Qb3' * Qt3));
    R.R2 = R2; R.price = price; R.price_identity_err = abs(price - 1 / (1 - R2)) / price; R.cos2_1 = c1^2;
    say('R3 R^2 %.6f, 1/(1-R^2) %.6f, price %.6f (rel err %.1e), cos^2(theta_1) %.6f\n', ...
        R2, 1 / (1 - R2), price, R.price_identity_err, c1^2);
    R.years = yrs; R.seconds = toc; fclose(lg);
    save(fullfile(here, 'out', 'residual.mat'), 'R');
end

function fprintf_both(fid, varargin)
    fprintf(varargin{:}); fprintf(fid, varargin{:});
end
