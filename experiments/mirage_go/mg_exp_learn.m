function R = mg_exp_learn()
%MG_EXP_LEARN  What the data can learn (Lemma 1, Proposition 2, Proposition 3, Theorem 1, Corollary 1).
%
%   E1  structure of the head block: real negative spectrum, self-adjointness in the storage inner product,
%       at least one mode per cell no faster than the slowest clay compartment (Corollary 1).
%   E2  posterior standard deviation of four goals against the length of the record (1 month to 30 years),
%       heads only and with a tide gauge, with the lower bound of Theorem 1(i) for the initial-state goals.
%   E3  the information clock: information per observation time about the initial head and the legacy, the
%       envelope of Theorem 1(ii), the time by which half of the attainable information has arrived.
%   E4  accumulation (Theorem 1(iii)): the posterior variance of unlicensed pumping falls like 1/n; a pair
%       whose steady signatures coincide (uniform recharge error and uniform closure) does not accumulate.
%   E5  the ensemble smoother converges to the exact posterior (Proposition 2); linear constraints survive
%       the ensemble update (Proposition 3).
%   Writes out/learn.mat.

    mg_setup(); P = mg_par(); T = mg_testbed(P); tic;
    base = {'eta_ia', 'rho', 'eta0', 'E'};
    windows = [1/12 0.25 0.5 1 2 3 5 7 10 15 20 30];
    Z = mg_tb_system(T, base, false, max(windows));
    S = Z.S; N = P.N; nh = S.nh; m = size(Z.H, 1);
    % ---------------------------------------------------------------- E1: structure
    Mz = [T.G.Mh; reshape(T.G.cs, [], 1)];                     % storage of every head state
    Ahh = S.A(1:nh, 1:nh);
    sym = norm(Mz .* Ahh - (Mz .* Ahh)', 'fro') / norm(Mz .* Ahh, 'fro');
    lam = sort(-eig(Ahh));
    R.E1 = struct('self_adjoint_rel_err', sym, 'max_imag', max(abs(imag(eig(Ahh)))), ...
        'slowest_rates', real(lam(1:6))', 'n_le_a1', sum(real(lam) <= P.a1 * (1 + 1e-12)), ...
        'n_cells', N, 'a', T.clay.a, 's', T.clay.s, 'lumped', T.clay.lumped, 'eps3', T.clay.eps);
    fprintf('E1 slowest rate %.4f /yr, %d of %d modes no faster than a_1, self-adjoint %.1e\n', ...
        lam(1), R.E1.n_le_a1, nh, sym);
    % ---------------------------------------------------------------- E2: posterior against the window
    G = Z.G; nG = numel(G.names);
    for gauge = [false true]
        if gauge, Zg = mg_tb_system(T, base, true, max(windows)); else, Zg = Z; end
        mg_ = size(Zg.H, 1);
        sdp = zeros(nG, numel(windows)); lb = nan(2, numel(windows));
        % Theorem 1(i): heads-block unknowns observed with the observation noise only
        iz = 1:nh; Cz = Zg.P0(iz, iz);
        for w = 1:numel(windows)
            nd = round(windows(w) / P.dt) * mg_;
            Cp = mg_post(Zg.P0, Zg.B.Cxy, Zg.B.S, nd);
            sdp(:, w) = sqrt(diag(G.V' * Cp * G.V));
            Ph = Zg.B.Phi(1:nd, iz);
            Sl = Ph * Cz * Ph' + diag(Zg.B.R(1:nd));
            W = chol(Sl, 'lower') \ (Ph * Cz);
            Cl = Cz - W' * W;
            lb(:, w) = sqrt(diag(G.V(iz, 1:2)' * Cl * G.V(iz, 1:2)));
        end
        key = 'heads'; if gauge, key = 'gauge'; end
        R.E2.(key) = struct('windows', windows, 'post_sd', sdp, 'lower_bound', lb, ...
            'prior_sd', sqrt(diag(G.V' * Zg.P0 * G.V))');
    end
    % infinite-record bound of Theorem 1(i): I_inf <= kappa M, kappa = c_H / (e^{2 lam_1 dt} - 1)
    Hh = Z.H(:, 1:nh); Gam = diag(Z.sig.^2);
    cH = norm((Gam^-0.5) * Hh * diag(Mz.^-0.5))^2;
    kap = cH / (exp(2 * lam(1) * P.dt) - 1);
    Ms = diag(sqrt(Mz)); Cz = Z.P0(1:nh, 1:nh);
    Wb = (Ms * Cz * Ms + eye(nh) / kap) \ (Ms * Cz);
    Cinf = Cz - Cz * Ms * Wb;
    R.E2.kappa_bound = sqrt(diag(G.V(1:nh, 1:2)' * Cinf * G.V(1:nh, 1:2)))';
    R.E2.cH = cH; R.E2.kappa = kap;
    % the exact record information I_inf = sum_k e^{A' t_k} H' Gam^-1 H e^{A t_k} (Stein equation, doubling)
    Fh = Z.F(1:nh, 1:nh); Q1 = Fh' * (Hh' * (Gam \ Hh)) * Fh; Iinf = Q1; Fp = Fh;
    for it = 1:40
        Iinf = Iinf + Fp' * Iinf * Fp; Fp = Fp * Fp;
        if norm(Fp, 1) < 1e-16, break; end
    end
    Iinf = 0.5 * (Iinf + Iinf');
    Wi = (eye(nh) + Iinf * Cz) \ Iinf;                        % (C^-1 + I)^-1 = C - C (I + I C)^-1 I C
    Cinf2 = Cz - Cz * Wi * Cz;
    R.E2.inf_bound = sqrt(diag(G.V(1:nh, 1:2)' * Cinf2 * G.V(1:nh, 1:2)))';
    fprintf('E2 initial head sd: prior %.3f, 3 months %.4f, 10 yr %.4f, 30 yr %.4f, bound(record) %.4f, bound(kappa) %.4f\n', ...
        R.E2.heads.prior_sd(1), R.E2.heads.post_sd(1, 2), R.E2.heads.post_sd(1, 9), R.E2.heads.post_sd(1, end), R.E2.inf_bound(1), R.E2.kappa_bound(1));
    fprintf('E2 legacy sd: prior %.3f, 1 yr %.4f, 10 yr %.4f, 30 yr %.4f | E: 1 yr %.2f 10 yr %.2f 30 yr %.2f\n', ...
        R.E2.heads.prior_sd(2), R.E2.heads.post_sd(2, 4), R.E2.heads.post_sd(2, 9), R.E2.heads.post_sd(2, end), ...
        R.E2.heads.post_sd(4, 4), R.E2.heads.post_sd(4, 9), R.E2.heads.post_sd(4, end));
    % ---------------------------------------------------------------- E3: the information clock
    nT = round(30 / P.dt);
    info = zeros(2, nT); tt = (1:nT) * P.dt;
    for g = 1:2
        v = G.V(:, g); w = Z.P0 * v / (v' * Z.P0 * v);          % direction of X0 that carries the goal
        x = w;
        for k = 1:nT
            x = Z.F * x;
            info(g, k) = sum((Z.H * x).^2 ./ Z.sig.^2);
        end
    end
    cum = cumsum(info, 2) ./ sum(info, 2);
    half = arrayfun(@(g) tt(find(cum(g, :) >= 0.5, 1)), 1:2);
    q90 = arrayfun(@(g) tt(find(cum(g, :) >= 0.9, 1)), 1:2);
    env = info(:, 1) .* exp(-2 * lam(1) * (tt - tt(1)));
    envr = zeros(1, 2);
    for g = 1:2
        v = G.V(:, g); w = Z.P0 * v / (v' * Z.P0 * v); wz = w(1:nh);
        envr(g) = max(info(g, :) ./ (cH * exp(-2 * lam(1) * tt) * (wz' * (Mz .* wz))));
    end
    R.E3 = struct('t', tt, 'info', info, 'cum', cum, 'half_time', half, 'time90', q90, ...
        'lambda1', lam(1), 'max_ratio_to_envelope', envr);
    % modal clock: fraction of the attainable (noise-free) information on mode j collected by t
    [Vm, Lm] = eig(-Ahh); lm = real(diag(Lm)); [lm, o] = sort(lm); Vm = Vm(:, o);
    R.E3.modal_rates = lm([1 2 3 N N+1 end])';
    R.E3.modal_horizon = 1 ./ (2 * lm([1 2 3 N N+1 end]))';
    fprintf('E3 half of the information on the initial head by %.2f yr (90%% by %.2f); legacy by %.2f yr (90%% by %.2f)\n', ...
        half(1), q90(1), half(2), q90(2));
    % ---------------------------------------------------------------- E4: accumulation
    ns_list = round([1 2 3 5 7 10 15 20 30] / P.dt);
    vE = G.V(:, 4); sdE = zeros(size(ns_list));
    for i = 1:numel(ns_list)
        Cp = mg_post(Z.P0, Z.B.Cxy, Z.B.S, ns_list(i) * m);
        sdE(i) = sqrt(vE' * Cp * vE);
    end
    pf = polyfit(log(ns_list(4:end)), log(sdE(4:end).^2), 1);
    Zc = mg_tb_system(T, [base, {'dR', 'cu'}], false, 30);
    vs = zeros(Zc.S.N, 1); vs(Zc.S.idx.dR) = 1; vs(Zc.S.idx.cu) = 1;
    vd = zeros(Zc.S.N, 1); vd(Zc.S.idx.dR) = 1; vd(Zc.S.idx.cu) = -1;
    sds = zeros(size(ns_list)); sdd = sds;
    for i = 1:numel(ns_list)
        Cp = mg_post(Zc.P0, Zc.B.Cxy, Zc.B.S, ns_list(i) * m);
        sds(i) = sqrt(vs' * Cp * vs); sdd(i) = sqrt(vd' * Cp * vd);
    end
    R.E4 = struct('years', ns_list * P.dt, 'sd_E', sdE, 'slope_var_E', pf(1), 'sd_sum', sds, 'sd_dif', sdd, ...
        'prior_sum', sqrt(vs' * Zc.P0 * vs), 'prior_dif', sqrt(vd' * Zc.P0 * vd), ...
        'n_times_var_E', (ns_list .* sdE.^2));
    fprintf('E4 sd(E) 1/10/30 yr %.2f %.2f %.2f, slope of log var %.3f | dR-cu difference sd %.4f (prior %.4f), sum %.4f\n', ...
        sdE(1), sdE(6), sdE(end), pf(1), sdd(end), R.E4.prior_dif, sds(end));
    % ---------------------------------------------------------------- E5: ensemble smoother (Proposition 2)
    Z10 = mg_tb_system(T, base, false, P.years);
    [Cp10, K10] = mg_post(Z10.P0, Z10.B.Cxy, Z10.B.S);
    sd10 = sqrt(diag(G.V' * Cp10 * G.V));
    L0 = mg_factor(Z10.P0); Lp = mg_factor(Z10.B.Sp);
    rand('seed', 1); randn('seed', 1);
    [~, yt] = mg_simdata(Z10.B, Z10.P0, 1, L0, Lp);
    mpost = G.V' * (K10 * yt');
    Ns = [25 50 100 200 400 800 1600]; reps = 20;
    em = zeros(numel(Ns), nG); es = em;
    Rd = Z10.B.R;
    for a = 1:numel(Ns)
        Ne = Ns(a); e1 = zeros(reps, nG); e2 = e1;
        for r = 1:reps
            randn('seed', 1000 + 37 * Ne + r);
            [X0, ~, Yn] = mg_simdata(Z10.B, Z10.P0, Ne, L0, Lp);
            Xa = X0 - mean(X0, 1); Ya = Yn - mean(Yn, 1);
            Cxy = Xa' * Ya / (Ne - 1); Cyy = Ya' * Ya / (Ne - 1);
            Kg = Cxy / (Cyy + diag(Rd));
            pert = yt + randn(size(Yn)) .* sqrt(Rd)';
            Xu = X0 + (pert - Yn) * Kg';
            gv = Xu * G.V;
            e1(r, :) = (mean(gv, 1) - mpost') ./ sd10';
            e2(r, :) = std(gv, 0, 1) ./ sd10' - 1;
        end
        em(a, :) = sqrt(mean(e1.^2, 1)); es(a, :) = sqrt(mean(e2.^2, 1));
        fprintf('E5 N=%d mean err %s sd err %s (%.0fs)\n', Ne, mat2str(em(a, :), 3), mat2str(es(a, :), 3), toc);
    end
    p1 = polyfit(log(Ns), log(mean(em, 2))', 1); p2 = polyfit(log(Ns), log(mean(es, 2))', 1);
    % Proposition 3: the fastest compartment starts in equilibrium with the head (a linear constraint)
    randn('seed', 77); Ne = 100;
    [X0, ~, Yn] = mg_simdata(Z10.B, Z10.P0, Ne, L0, Lp);
    Xa = X0 - mean(X0, 1); Ya = Yn - mean(Yn, 1);
    Kg = (Xa' * Ya / (Ne - 1)) / (Ya' * Ya / (Ne - 1) + diag(Rd));
    Xu = X0 + (yt + randn(size(Yn)) .* sqrt(Rd)' - Yn) * Kg';
    i3 = 3 * N + (1:N);
    R.E5 = struct('Ns', Ns, 'reps', reps, 'rms_mean_err', em, 'rms_sd_err', es, 'slope_mean', p1(1), ...
        'slope_sd', p2(1), 'exact_sd', sd10', 'constraint_prior', max(max(abs(X0(:, i3) - X0(:, 1:N)))), ...
        'constraint_post', max(max(abs(Xu(:, i3) - Xu(:, 1:N)))), 'ndata', numel(yt));
    fprintf('E5 slopes %.3f %.3f | constraint violation prior %.1e post %.1e\n', p1(1), p2(1), ...
        R.E5.constraint_prior, R.E5.constraint_post);
    R.labels = G.labels; R.seconds = toc;
    save(fullfile(fileparts(mfilename('fullpath')), 'out', 'learn.mat'), 'R');
end
