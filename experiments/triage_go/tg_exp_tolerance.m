function R = tg_exp_tolerance()
%TG_EXP_TOLERANCE  Experiment E7: faults of several sensors at once (Theorem 4, Corollary 5).
%
%   Window of 60 daily readings, events with onset on day 11 at their nominal amplitudes, for the three
%   networks of the stormy year: 'piezo' (four piezometers), 'gauge' (and a tide gauge), 'design' (and a
%   fifth piezometer at P.x_witness).
%   T1  Theorem 4 (i): for every set S of sensors, I_perp(S) by projection against f_O' Sigma_OO^-1 f_O
%       (the readings of the sensors outside S); Theorem 4 (ii): I_perp never grows when a sensor is added
%       to S (every pair S, S + {i}).
%   T2  Theorem 4 (iii): max_i loss_i <= loss(S) <= sum_i loss_i / lambda_min(B_S' B_S) for every set, and
%       the bound with 1 - lambda_max(C_S) (pairwise cosines only).
%   T3  Corollary 5: the smallest |a| sqrt(I_perp) over the sets of k sensors, the fault tolerance k* (the
%       largest k for which it stays at least z_0.95), the amplitude that k faults require, and the
%       tolerance that the cosines certify without any projection on a set.
%   T4  Theorem 4 (i), twins of the full state-space model (20 000 per case), design network: faults of the
%       pair of sensors that hides most of a storm. Size of the matched test, of the tests that are proof
%       against the faults of either sensor alone, and of the test proof against both, when both sensors
%       draw the storm's own trace, stick at a constant or wander; power against a storm that both hide,
%       against the noncentral chi-square law and the bound Phi(|a| sqrt(I_perp(S)) - z_0.95).
%   Writes out/tolerance.mat.

    here = tg_setup(); P = tg_par(); tic;
    lg = fopen(fullfile(here, 'out', 'log_tolerance.txt'), 'w');
    say = @(varargin) fprintf_both(lg, varargin{:});
    n = P.win_days; t0 = 11; nom = tg_nominal(P); z95 = mg_ninv(0.95); chi95 = mg_ninv(0.975)^2;
    ev = {'surge', 'drought', 'Ejump'}; nets = {'piezo', 'gauge', 'design'};
    amp = cellfun(@(e) abs(nom.(e)), ev);
    for q = 1:numel(nets)
        opt = struct('gauge', ~strcmp(nets{q}, 'piezo'));
        if strcmp(nets{q}, 'design'), opt.xobs = [P.xobs, P.x_witness]; end
        Z = tg_system(P, opt); W = tg_window(Z, n, ev); m = Z.m;
        jE = cellfun(@(e) find(strcmp(W.D.type, e) & W.D.tau == t0), ev);
        F = W.D.F(:, jE) .* amp; U = W.U(:, jE) .* amp;
        T = tg_tolerance(W.L, U, m, n, m);
        names = arrayfun(@(i) sprintf('P%d', i), 1:Z.nobs, 'UniformOutput', false);
        if Z.gauge, names{end + 1} = 'G'; end
        % ---------------------------------------------------------------- T1: identity and monotone loss
        rel = 0;                                                   % difference relative to the full information q
        for s = 1:numel(T.sets)
            rows = reshape((0:n - 1)' * m + T.sets{s}, 1, []); O = setdiff(1:n * m, rows);
            if isempty(O), continue; end
            Io = sum(F(O, :) .* (W.Sigma(O, O) \ F(O, :)), 1);
            rel = max(rel, max(abs(T.Iperp(s, :) - Io) ./ T.q));
        end
        viol = 0; npair = 0; worst = 0;
        key = cellfun(@(S) sum(2.^(S - 1)), T.sets);
        for s = 1:numel(T.sets)
            for i = setdiff(1:m, T.sets{s})
                t = find(key == key(s) + 2^(i - 1));
                if isempty(t), continue; end
                npair = npair + 1; d = T.Iperp(t, :) - T.Iperp(s, :);
                worst = max(worst, max(d ./ T.q)); viol = viol + any(d > 1e-9 * T.q);
            end
        end
        say('%s T1: %d sets; I_perp by projection against the other sensors alone: largest difference %.1e of q | %d pairs S < S+{i}: I_perp grew in %d (largest growth %.1e of q)\n', ...
            nets{q}, numel(T.sets), rel, npair, viol, worst);
        % ------------------------------------------------------------------------------- T2: sandwich
        loss = 1 - T.Iperp ./ T.q;
        okl = all(T.lower(:) <= loss(:) + 1e-9); oku = all(loss(:) <= T.upper(:) + 1e-9); okc = all(T.upper(:) <= T.upper_c(:) + 1e-9);
        multi = T.size >= 2;
        inf_u = mean(mean(T.upper(multi, :) < 1)); inf_c = mean(mean(T.upper_c(multi, :) < 1));
        ratio = T.upper(multi, :) ./ max(loss(multi, :), eps); ratio = ratio(T.upper(multi, :) < 1);
        say('%s T2: lower <= loss %d, loss <= upper %d, upper <= cosine upper %d | sets of 2 or more: upper below 1 in %.0f%%, cosine upper below 1 in %.0f%%, upper / loss median %.2f, max %.2f\n', ...
            nets{q}, okl, oku, okc, 100 * inf_u, 100 * inf_c, median(ratio), max(ratio));
        % ----------------------------------------------------------------- T3: tolerance and amplitude
        zk = [sqrt(T.q); sqrt(T.kmin)]; zc = [sqrt(T.q); sqrt(max(T.kcert, 0))];
        kstar = zeros(1, 3); kcert = zeros(1, 3); ak = nan(size(zk));
        for e = 1:3
            kstar(e) = find([zk(:, e); 0] < z95, 1) - 2;
            kcert(e) = find([zc(:, e); 0] < z95, 1) - 2;
            ak(:, e) = amp(e) * z95 ./ zk(:, e);
            wk = cellfun(@(S) strjoin(names(S), '+'), T.kset(:, e), 'UniformOutput', false);
            say('%s T3 %-7s |a| sqrt(q) %.2f; smallest |a| sqrt(I_perp) for k = 1..%d faults %s (sets %s); certified %s; k* = %d (certified %d); amplitude for k = 0..%d faults %s\n', ...
                nets{q}, ev{e}, zk(1, e), m, mat2str(zk(2:end, e)', 3), strjoin(wk', ', '), mat2str(zc(2:end, e)', 3), ...
                kstar(e), kcert(e), m - 1, mat2str(ak(1:end - 1, e)', 3));
        end
        say('%s cosines of the single-sensor spaces (%s):\n%s\n', nets{q}, strjoin(names, ' '), mat2str(T.c, 3));
        say('%s single losses (rows: sensors; storm, drought, step): %s\n', nets{q}, mat2str(T.loss1, 3));
        R.net(q) = struct('name', nets{q}, 'sensors', {names}, 'c', T.c, 'loss1', T.loss1, 'q', T.q, ...
                          'zk', zk, 'zcert', zc, 'kstar', kstar, 'kcert', kcert, 'ak', ak, 'kset', {T.kset}, ...
                          'rel', rel, 'npair', npair, 'viol', viol, 'ok', [okl oku okc], 'inf_u', inf_u, ...
                          'inf_c', inf_c, 'ratio', [median(ratio), max(ratio)]);
        if strcmp(nets{q}, 'design'), Zd = Z; Wd = W; Td = T; namesd = names; end
    end
    R.amp = amp; R.events = ev; R.z95 = z95;
    % --------------------------------------------------------------- T4: twins, faults of a pair of sensors
    Z = Zd; W = Wd; T = Td; m = Z.m; names = namesd;
    S = T.kset{2, 1}; i1 = S(1); i2 = S(2);
    jE = find(strcmp(W.D.type, 'surge') & W.D.tau == t0); u = W.U(:, jE); f = W.D.F(:, jE);
    up = @(Sx) u - orthq([T.Q{Sx}]) * (orthq([T.Q{Sx}])' * u);
    uS = up(S); u1 = up(i1); u2 = up(i2);
    IS = uS' * uS;
    r1 = (0:n - 1) * m + i1; r2 = (0:n - 1) * m + i2;
    tr1 = f(r1); tr2 = f(r2);
    ntw = 20000; randn('seed', 47);
    Lq = mg_factor(Z.Qd); L0 = mg_factor(Z.P0);
    faults = {'none', 'mimic', 'stuck', 'walk'};
    for c = 1:numel(faults)
        Y = twins(Z, L0, Lq, n, ntw, 0, t0);
        switch faults{c}
            case 'mimic'                                              % both draw the storm's own trace
                Y(r1, :) = Y(r1, :) + nom.surge * tr1; Y(r2, :) = Y(r2, :) + nom.surge * tr2;
            case 'stuck'                                              % both stick at their reading of day 12
                Y(r1, :) = repmat(Y(r1(12), :), n, 1); Y(r2, :) = repmat(Y(r2(12), :), n, 1);
            case 'walk'
                Y(r1, :) = Y(r1, :) + cumsum(0.05 * randn(n, ntw), 1); Y(r2, :) = Y(r2, :) + cumsum(0.05 * randn(n, ntw), 1);
        end
        r = W.L \ Y;
        rej = @(v) mean((v' * r).^2 / (v' * v) > chi95);
        R.T4.size(c) = struct('fault', faults{c}, 'naive', rej(u), 'one1', rej(u1), 'one2', rej(u2), 'pair', rej(uS), ...
                              'se', sqrt(0.05 * 0.95 / ntw));
        say('T4 no storm, %s and %s "%s": rejection of the matched test %.4f, proof against %s alone %.4f, against %s alone %.4f, against both %.4f (se %.4f)\n', ...
            names{i1}, names{i2}, faults{c}, R.T4.size(c).naive, names{i1}, R.T4.size(c).one1, names{i2}, R.T4.size(c).one2, ...
            R.T4.size(c).pair, R.T4.size(c).se);
    end
    amps = [0.5 1 2 3 4 6];
    for k = 1:numel(amps)
        a = amps(k);
        Y = twins(Z, L0, Lq, n, ntw, a, t0);
        Y(r1, :) = Y(r1, :) - a * tr1; Y(r2, :) = Y(r2, :) - a * tr2;   % a storm that neither sensor shows
        r = W.L \ Y;
        mc = mean((uS' * r).^2 / IS > chi95);
        th = 1 - tg_ncx2cdf(chi95, 1, a^2 * IS);
        R.T4.power(k) = struct('amp', a, 'mc', mc, 'theory', th, 'bound', mg_ncdf(a * sqrt(IS) - z95));
        say('T4 storm %.1f m hidden at %s and %s: power of the test proof against both %.4f (noncentral chi2 %.4f; bound for any 5%% test %.4f)\n', ...
            a, names{i1}, names{i2}, mc, th, R.T4.power(k).bound);
    end
    R.T4.pair = S; R.T4.names = names(S); R.T4.I_perp = IS; R.T4.I_one = [u1' * u1, u2' * u2]; R.T4.q = u' * u;
    R.T4.ntw = ntw;
    R.seconds = toc; say('total %.0f s\n', R.seconds); fclose(lg);
    save(fullfile(here, 'out', 'tolerance.mat'), 'R');
end

function Q = orthq(B)
    [Q, ~] = qr(B, 0);
end

function Y = twins(Z, L0, Lq, n, ntw, a, t0)
% Data of ntw twins of the normal model over n days; a storm surge of amplitude a enters the state after
% reading t0 - 1 (the jump of the surge state).
    X = L0 * randn(size(L0, 2), ntw); Y = zeros(n * Z.m, ntw);
    for k = 1:n
        if k == t0, X(Z.j.surge, :) = X(Z.j.surge, :) + a; end
        X = Z.F * X + Lq * randn(size(Lq, 2), ntw);
        Y((k - 1) * Z.m + (1:Z.m), :) = Z.H * X + Z.sig .* randn(Z.m, ntw);
    end
end

function fprintf_both(fid, varargin)
    fprintf(varargin{:}); fprintf(fid, varargin{:});
end
