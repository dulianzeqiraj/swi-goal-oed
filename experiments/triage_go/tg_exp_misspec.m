function R = tg_exp_misspec()
%TG_EXP_MISSPEC  Experiment E8: alarms under a wrong normal model (Proposition 3).
%
%   The analyst assimilates a year of daily heads (P.spin_days) with the normal model of TG_PAR and then
%   opens a window of 60 days; the aquifer follows a different normal model. Cases: the analyst's own model
%   (a check), noise of the readings 0.025 and 0.03 m instead of 0.02 m, diffusivity 30 % lower and higher,
%   sea-level anomaly and recharge anomaly 1.5 times more variable. Four network, four piezometers.
%   M1  the covariance Sigma_* of the analyst's residual of the window, exactly: the true state and the
%       analyst's estimate form a linear system over the year of spin-up (augmented recursion), and the
%       window adds the true process and reading noise. The eigenvalues of Sigma^-1 Sigma_* bound rho^2.
%   M2  for the matched alarms of a storm, a drought and an abstraction step with onset on day 11, and for the
%       test of a storm proof against faults of P1 (Theorem 3): rho^2 = w' L^-1 Sigma_* L^-T w, the size
%       2 Phi(-1.96 / rho) of an alarm built for 5 %, against twins (10 000 per case) that run the true
%       aquifer and the analyst's filter through the year and the window; the power against an event of the
%       amplitude at which the analyst expects a power of 0.9, exactly (true signature f_* of the event)
%       and with the same twins.
%   M3  the threshold 1.96 max rho over the cases, which keeps every size at 5 % or below, and its cost in
%       power under the analyst's model.
%   Writes out/misspec.mat.

    here = tg_setup(); P = tg_par(); tic;
    lg = fopen(fullfile(here, 'out', 'log_misspec.txt'), 'w');
    say = @(varargin) fprintf_both(lg, varargin{:});
    n = P.win_days; t0 = 11; c = mg_ninv(0.975); ntw = 10000;
    cases = {'analyst model', @(Q) Q; ...
             'reading noise 0.025 m', @(Q) setfield(Q, 'sig_obs', 0.025); ...
             'reading noise 0.03 m', @(Q) setfield(Q, 'sig_obs', 0.03); ...
             'diffusivity -30%', @(Q) setfield(Q, 'T', 0.7 * Q.T); ...
             'diffusivity +30%', @(Q) setfield(Q, 'T', 1.3 * Q.T); ...
             'sea-level anomaly x1.5', @(Q) setfield(Q, 'sig_eta', 1.5 * Q.sig_eta); ...
             'recharge anomaly x1.5', @(Q) setfield(Q, 'sig_rho', 1.5 * Q.sig_rho)};
    ev = {'surge', 'drought', 'Ejump'}; labels = {'storm', 'drought', 'step', 'storm, P1 suspect'};
    % ------------------------------------------------------------------------------------ the analyst
    Za = tg_system(P); W = tg_window(Za, n, ev); m = Za.m; N = Za.N; H = Za.H;
    Ka = cell(P.spin_days, 1); C = Za.Pprior; Ra = diag(Za.sig.^2);
    for k = 1:P.spin_days
        C = Za.F * C * Za.F' + Za.Qd; C = 0.5 * (C + C');
        Ka{k} = (C * H') / (H * C * H' + Ra);
        C = C - Ka{k} * H * C; C = 0.5 * (C + C');
    end
    say('analyst: P0 after the spin-up against tg_system, largest difference %.1e\n', max(abs(C(:) - Za.P0(:))));
    jE = cellfun(@(e) find(strcmp(W.D.type, e) & W.D.tau == t0), ev);
    Uw = W.U(:, jE);
    rows1 = (0:n - 1) * m + 1;
    [Q1, ~] = qr(full(W.L \ sparse(rows1, 1:n, 1, n * m, n)), 0);
    up = Uw(:, 1) - Q1 * (Q1' * Uw(:, 1));
    Wd = [Uw, up]; Wd = Wd ./ sqrt(sum(Wd.^2, 1));                 % unit directions of the four tests
    qa = [sum(Uw.^2, 1), up' * up];                                % analyst's information of the four tests
    a90 = (c + mg_ninv(0.9)) ./ sqrt(qa);                          % amplitude of power 0.9 for the analyst (up to Phi(-2c-1.28))
    Phia = W.B.Phi;
    for s = 1:size(cases, 1)
        Pt = cases{s, 2}(P);
        Zt = tg_system(Pt); Ft = Zt.F; Qt = Zt.Qd; Rt = diag(Zt.sig.^2);
        % --------------------------------------------------------- M1: exact covariance of the residual
        M = blkdiag(Zt.Pprior, zeros(N)); I = eye(N);
        for k = 1:P.spin_days
            K = Ka{k};
            A = [Ft, zeros(N); K * H * Ft, (I - K * H) * Za.F];
            Gq = [Qt, Qt * H' * K'; K * H * Qt, K * (H * Qt * H' + Rt) * K'];
            M = A * M * A' + Gq; M = 0.5 * (M + M');
        end
        Bt = mg_batch(Ft, Qt, H, Zt.sig, zeros(N), n);
        G = [Bt.Phi, -Phia];
        Sst = G * M * G' + Bt.Sp + diag(Bt.R); Sst = 0.5 * (Sst + Sst');
        Ast = W.L \ Sst / W.L'; Ast = 0.5 * (Ast + Ast');
        lam = eig(Ast);
        rho = sqrt(sum(Wd .* (Ast * Wd), 1));
        size_th = 2 * mg_ncdf(-c ./ rho);
        % true signatures of the events, and the mean of each test under its event at the amplitude a90
        Dt = tg_dict(Zt, n, ev);
        Ft_ev = Dt.F(:, cellfun(@(e) find(strcmp(Dt.type, e) & Dt.tau == t0), ev));
        Ft4 = [Ft_ev, Ft_ev(:, 1)];
        mu = a90 .* sum(Wd .* (W.L \ Ft4), 1);
        pow_th = mg_ncdf((mu - c) ./ rho) + mg_ncdf((-mu - c) ./ rho);
        % ----------------------------------------------------------------------------- M2: twins
        randn('seed', 60 + s);
        X = mg_factor(Zt.Pprior); X = X * randn(size(X, 2), ntw); Xh = zeros(N, ntw);
        Lq = mg_factor(Qt);
        for k = 1:P.spin_days
            X = Ft * X + Lq * randn(size(Lq, 2), ntw);
            Y = H * X + Zt.sig .* randn(m, ntw);
            Xp = Za.F * Xh; Xh = Xp + Ka{k} * (Y - H * Xp);
        end
        base = Phia * Xh;
        rej = zeros(4, 4);                                         % scenario (none, storm, drought, step) x test
        jj = [Zt.j.surge, Zt.j.drought, Zt.j.E];
        for sc = 1:4
            Xs = X; Yw = zeros(n * m, ntw);
            for k = 1:n
                if sc > 1 && k == t0
                    Xs(jj(sc - 1), :) = Xs(jj(sc - 1), :) + a90(sc - 1);
                end
                Xs = Ft * Xs + Lq * randn(size(Lq, 2), ntw);
                Yw((k - 1) * m + (1:m), :) = H * Xs + Zt.sig .* randn(m, ntw);
            end
            r = W.L \ (Yw - base);
            rej(sc, :) = mean(abs(Wd' * r) > c, 2)';
        end
        % the fourth test (storm, P1 suspect) under a storm of the amplitude a90(4)
        Xs = X; Yw = zeros(n * m, ntw);
        for k = 1:n
            if k == t0, Xs(Zt.j.surge, :) = Xs(Zt.j.surge, :) + a90(4); end
            Xs = Ft * Xs + Lq * randn(size(Lq, 2), ntw);
            Yw((k - 1) * m + (1:m), :) = H * Xs + Zt.sig .* randn(m, ntw);
        end
        r = W.L \ (Yw - base); pw4 = mean(abs(Wd(:, 4)' * r) > c);
        size_mc = rej(1, :); pow_mc = [rej(2, 1), rej(3, 2), rej(4, 3), pw4];
        R.case(s) = struct('name', cases{s, 1}, 'lam', [min(lam), max(lam)], 'rho', rho, 'size_th', size_th, ...
                           'size_mc', size_mc, 'mu', mu, 'pow_th', pow_th, 'pow_mc', pow_mc, ...
                           'dSigma', max(abs(Sst(:) - W.Sigma(:))) / max(abs(W.Sigma(:))));
        say('%-24s lambda(Sigma^-1 Sigma_*) in [%.3f, %.3f] | rho %s | size: exact %s, twins %s (se %.4f) | power at a90: exact %s, twins %s | rel. change of Sigma %.1e (%.0f s)\n', ...
            cases{s, 1}, min(lam), max(lam), mat2str(rho, 4), mat2str(size_th, 3), mat2str(size_mc, 3), ...
            sqrt(0.05 * 0.95 / ntw), mat2str(pow_th, 3), mat2str(pow_mc, 3), R.case(s).dSigma, toc);
    end
    % ------------------------------------------------------------------------- M3: a robust threshold
    rmax = max(cat(1, R.case.rho), [], 1);
    crob = c * rmax;
    qn = sqrt(qa) .* a90;                                          % the analyst's mean at a90
    pnom = mg_ncdf(qn - c) + mg_ncdf(-qn - c);
    prob = mg_ncdf(qn - crob) + mg_ncdf(-qn - crob);
    % amplitude at which the robust threshold gives a power of 0.9 under the analyst's model
    a90r = (crob + mg_ninv(0.9)) ./ sqrt(qa);
    R.robust = struct('rho_max', rmax, 'c', crob, 'pow_nominal', pnom, 'pow_robust', prob, 'a90', a90, 'a90_robust', a90r);
    say('M3 robust thresholds %s (1.96 x max rho); power at a90 under the analyst model %s -> %s; amplitude for power 0.9: %s -> %s\n', ...
        mat2str(crob, 3), mat2str(pnom, 3), mat2str(prob, 3), mat2str(a90, 3), mat2str(a90r, 3));
    R.labels = labels; R.a90 = a90; R.qa = qa; R.ntw = ntw; R.c = c;
    R.seconds = toc; say('total %.0f s\n', R.seconds); fclose(lg);
    save(fullfile(here, 'out', 'misspec.mat'), 'R');
end

function fprintf_both(fid, varargin)
    fprintf(varargin{:}); fprintf(fid, varargin{:});
end
