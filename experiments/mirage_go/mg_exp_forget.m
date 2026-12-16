function R = mg_exp_forget()
%MG_EXP_FORGET  Theorem 2: the filter forgets a wrong start and keeps a missing source bounded.
%
%   F1  two Kalman filters of the augmented model started 0.5 m apart in every head state: the Lyapunov
%       function V_n = d_n' P_n^{-1} d_n never increases (part i); the head gap vanishes, the gap of the
%       constant parameters only as fast as they are learnt.
%   F2  the filter started with a prior covariance ten times too large.
%   F3  a source of 0.08 m/yr on a hat at 3 km that the model lacks: drift of the free model, error of the
%       filter, and the unlicensed pumping that absorbs part of it.
%   F4  parts (ii) and (iii) with additive inflation q I in coordinates scaled by the prior standard
%       deviations: the contraction factor and the bound on the deterministic error.
%   Writes out/forget.mat.

    mg_setup(); P = mg_par(); T = mg_testbed(P);
    base = {'eta_ia', 'rho', 'eta0', 'E'};
    Z = mg_tb_system(T, base, false, P.years);
    S = Z.S; N = P.N; nh = S.nh; ns = Z.ns; m = size(Z.H, 1);
    L0 = mg_factor(Z.P0); Lp = mg_factor(Z.B.Sp);
    randn('seed', 3);
    [~, y] = mg_simdata(Z.B, Z.P0, 1, L0, Lp);
    Y = reshape(y, m, ns);
    % ---------------------------------------------------------------- F1, F2
    m0a = zeros(S.N, 1); m0b = m0a; m0b(1:nh) = 0.5;
    [ma, ca] = mg_kf(m0a, Z.P0, Y, Z.F, Z.Qd, Z.H, Z.sig);
    mb = mg_kf(m0b, Z.P0, Y, Z.F, Z.Qd, Z.H, Z.sig);
    [mc, cc] = mg_kf(m0a, 10 * Z.P0, Y, Z.F, Z.Qd, Z.H, Z.sig);
    V = zeros(1, ns); dh = V; gapE = V; sdE = V; dP = V;
    for k = 1:ns
        d = ma(:, k) - mb(:, k);
        dh(k) = max(abs(d(1:N)));
        gapE(k) = abs(d(S.idx.E)); sdE(k) = sqrt(ca{k}(S.idx.E, S.idx.E));
        dP(k) = norm(ca{k}(1:N, 1:N) - cc{k}(1:N, 1:N), 'fro') / norm(ca{k}(1:N, 1:N), 'fro');
    end
    % Part (i) needs P_n invertible. The prior is singular (equilibrium constraint) and the constants carry
    % no process noise, so P_n has eigenvalues down to 1e-21 of its largest. V_n is therefore evaluated in
    % coordinates scaled by the prior sd with a floor q0 = 1e-9 on the scaled process noise and prior; the
    % floor moves no head mean by more than the 'floor_shift' reported below.
    Dg0 = sqrt(diag(Z.P0)); Dg0(Dg0 == 0) = 1; q0 = 1e-9;
    Fs = Z.F .* (1 ./ Dg0) .* Dg0'; Hs = Z.H .* Dg0';
    Qs = Z.Qd ./ (Dg0 * Dg0') + q0 * eye(S.N); P0s = Z.P0 ./ (Dg0 * Dg0') + q0 * eye(S.N);
    [sa, csa] = mg_kf(m0a ./ Dg0, P0s, Y, Fs, Qs, Hs, Z.sig);
    sb = mg_kf(m0b ./ Dg0, P0s, Y, Fs, Qs, Hs, Z.sig);
    d0 = (m0a - m0b) ./ Dg0; V0 = d0' * (P0s \ d0); condP = zeros(1, ns);
    for k = 1:ns
        dk = sa(:, k) - sb(:, k); V(k) = dk' * (csa{k} \ dk); condP(k) = cond(csa{k});
    end
    shift = max(max(abs(sa(1:N, :) .* Dg0(1:N) - ma(1:N, :))));
    rat = [V(1) / V0, V(2:end) ./ V(1:end-1)];
    mono = all(rat <= 1 + 1e-9);
    R.F1 = struct('V0', V0, 'V', V, 'monotone', mono, 'max_ratio', max(rat), 'max_cond', max(condP), ...
        'q0', q0, 'floor_shift', shift, 'head_gap', dh, 'gapE_over_sd', gapE ./ sdE);
    R.F2 = struct('cov_gap', dP);
    fprintf('F1 V0 %.2f V(1y) %.3f V(10y) %.3f monotone %d (max ratio %.8f, cond %.1e, floor shift %.1e m) | head gap 1y %.1e 10y %.1e | E gap/sd 10y %.4f | F2 cov gap 10y %.4f\n', ...
        V0, V(12), V(end), mono, max(rat), max(condP), shift, dh(12), dh(end), gapE(end) / sdE(end), dP(end));
    % ---------------------------------------------------------------- F3: a missing source
    xc = T.xc; src = zeros(S.N, 1);
    src(1:N) = 0.08 * max(1 - abs(xc - 3000) / 1000, 0) * T.dx ./ T.G.Mh;      % m/yr on the hat -> dh/dt
    Mb = [S.A, src; zeros(1, S.N + 1)]; Eb = expm(Mb * P.dt); fsrc = Eb(1:S.N, end);
    randn('seed', 4);
    x = L0 * randn(size(L0, 2), 1); Lq = mg_factor(Z.Qd);
    truth = zeros(S.N, ns); Y4 = zeros(m, ns);
    for k = 1:ns
        x = Z.F * x + Lq * randn(size(Lq, 2), 1) + fsrc;
        truth(:, k) = x; Y4(:, k) = Z.H * x + Z.sig .* randn(m, 1);
    end
    [mf, cf] = mg_kf(zeros(S.N, 1), Z.P0, Y4, Z.F, Z.Qd, Z.H, Z.sig);
    err = max(abs(mf(1:N, :) - truth(1:N, :)), [], 1);
    xfree = zeros(S.N, 1); free = zeros(1, ns);
    for k = 1:ns
        xfree = Z.F * xfree + fsrc; free(k) = max(abs(xfree(1:N)));
    end
    zE = (mf(S.idx.E, :) - truth(S.idx.E, :)) ./ sqrt(cellfun(@(C) C(S.idx.E, S.idx.E), cf))';
    R.F3 = struct('filter_err', err, 'free_drift', free, 'zE', zE);
    fprintf('F3 free drift 10y %.3f m, filter head error max %.4f m, standardised error of E at 10 y %.2f\n', ...
        free(end), max(err), zE(end));
    % ---------------------------------------------------------------- F4: parts (ii) and (iii)
    Dg = sqrt(diag(Z.P0)); Dg(Dg == 0) = 1;
    Ft = Z.F .* (1 ./ Dg) .* Dg'; Ht = Z.H .* Dg';
    q = 1e-4;
    Qt = Z.Qd ./ (Dg * Dg') + q * eye(S.N);
    P0t = Z.P0 ./ (Dg * Dg') + q * eye(S.N);
    [~, ct, ft] = mg_kf(zeros(S.N, 1), P0t, Y4, Ft, Qt, Ht, Z.sig);
    pbar = max(cellfun(@(C) max(eig(C)), ct));
    epsv = q / (norm(Ft)^2 * pbar);
    del = fsrc ./ Dg;                                       % the missing increment in scaled coordinates
    Dn = zeros(S.N, 1); nD = zeros(1, ns); nd = nD; Vr = nD;
    for k = 1:ns
        Kk = (ft{k} * Ht') / (Ht * ft{k} * Ht' + diag(Z.sig.^2));
        Dn = (eye(S.N) - Kk * Ht) * (Ft * Dn - del);
        nD(k) = sqrt(Dn' * (ct{k} \ Dn)); nd(k) = sqrt(del' * (ft{k} \ del));
    end
    bound = max(nd) / (1 - (1 + epsv)^(-0.5));
    % geometric forgetting of the inflated filter: two starts 0.5 m apart in the heads
    mta = zeros(S.N, 1); mtb = mta; mtb(1:nh) = 0.5 ./ Dg(1:nh);
    Vt = zeros(1, ns); dprev = mta - mtb; Vprev = dprev' * (P0t \ dprev); rat = Vt;
    for k = 1:ns
        Kk = (ft{k} * Ht') / (Ht * ft{k} * Ht' + diag(Z.sig.^2));
        dprev = (eye(S.N) - Kk * Ht) * Ft * dprev;
        Vt(k) = dprev' * (ct{k} \ dprev); rat(k) = Vt(k) / Vprev; Vprev = Vt(k);
    end
    R.F4 = struct('q', q, 'eps', epsv, 'pbar', pbar, 'normF', norm(Ft), 'sup_D', max(nD), 'bound', bound, ...
        'max_ratio_V', max(rat), 'factor', 1 / (1 + epsv));
    fprintf('F4 eps %.2e: sup ||D|| %.3f <= bound %.3f | max V_n/V_{n-1} %.6f <= %.6f\n', epsv, max(nD), bound, ...
        max(rat), 1 / (1 + epsv));
    save(fullfile(fileparts(mfilename('fullpath')), 'out', 'forget.mat'), 'R');
end
