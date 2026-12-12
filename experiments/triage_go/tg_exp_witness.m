function R = tg_exp_witness()
%TG_EXP_WITNESS  Experiment E4: what other sensors must see for an event to be believed when one
%sensor may be faulty (Theorem 3, Corollary 4), and where to put a witness.
%
%   Window of 60 daily readings, events with onset on day 11 at their nominal amplitudes.
%   W1  Theorem 3 (i): for every event and every suspect piezometer i, the information about the amplitude
%       that survives any fault of piezometer i in the window, ||(I - P_Ui) u||^2 (projection on the whitened
%       readings of piezometer i), against f_O' Sigma_OO^-1 f_O (the readings of the other sensors alone);
%       and the share of the whole information f' Sigma^-1 f that survives.
%   W2  Theorem 3 (ii): twins of the full state-space model (initial state, process noise, measurement noise),
%       20 000 for every fault of piezometer 1: the fault-proof test t = (u_perp' r)^2 / ||u_perp||^2 keeps its
%       size 5 % under a fault that draws the storm's own trace, an offset, a drift and a random walk, while
%       the matched test that trusts every sensor does not; power against a storm hidden at piezometer 1 by
%       its fault, against the noncentral chi-square law and the bound Phi(|a| sqrt(I_perp) - z_0.95) of
%       Theorem 3 (iii) for any test of level 5 %.
%   W3  Corollary 4: I_perp <= sigma^-2 ||f_O||^2 <= sum_l [A^2 D / (pi sigma^2 dt x_l^2) + kappa^2 A^2 D^2 / (sigma^2 x_l^4)]
%       over the witnesses l.
%   W4  design: I_perp of a storm when piezometer 1 is suspect, and of an abstraction step when
%       piezometer 2 is suspect, with one piezometer added at x (every cell centre to 2950 m) or a tide gauge;
%       the uniform bound 2 Phi(-|a| sqrt(I_perp) / 2) on confusing the event with any fault of the suspect.
%   Writes out/witness.mat.

    here = tg_setup(); P = tg_par(); tic;
    lg = fopen(fullfile(here, 'out', 'log_witness.txt'), 'w');
    say = @(varargin) fprintf_both(lg, varargin{:});
    n = P.win_days; t0 = 11; nom = tg_nominal(P); z95 = mg_ninv(0.95); chi95 = mg_ninv(0.975)^2;
    Z = tg_system(P); W = tg_window(Z, n); m = Z.m;
    ev = {'surge', 'drought', 'Ejump'};
    % ------------------------------------------------------------------------------- W1: the identity
    for e = 1:numel(ev)
        jE = find(strcmp(W.D.type, ev{e}) & W.D.tau == t0); f = W.D.F(:, jE); u = W.U(:, jE);
        Ifull = u' * u;
        for i = 1:Z.nobs
            [Ip, Io] = witness_info(W, f, u, i, m, n);
            R.W1(e, i) = struct('event', ev{e}, 'suspect', i, 'I_full', Ifull, 'I_perp', Ip, 'I_other', Io, ...
                                'rel_err', abs(Ip - Io) / Io, 'share', Ip / Ifull, ...
                                'z_full', abs(nom.(ev{e})) * sqrt(Ifull), 'z_perp', abs(nom.(ev{e})) * sqrt(Ip));
            say('W1 %-7s suspect P%d: I_full %.4g, I_perp %.4g (other sensors %.4g, rel diff %.1e), share %.3f, |a| sqrt(I) %.2f -> %.2f\n', ...
                ev{e}, i, Ifull, Ip, Io, R.W1(e, i).rel_err, Ip / Ifull, R.W1(e, i).z_full, R.W1(e, i).z_perp);
        end
    end
    % ------------------------------------------------------------------ W2: the fault-proof test, full twins
    jE = find(strcmp(W.D.type, 'surge') & W.D.tau == t0); u = W.U(:, jE); f = W.D.F(:, jE);
    rows1 = (0:n - 1) * m + 1;                                       % readings of piezometer 1
    Ui = W.L \ sparse(rows1, 1:n, 1, n * m, n); [Qi, ~] = qr(full(Ui), 0);
    up = u - Qi * (Qi' * u); Ip = up' * up;
    ntw = 20000; randn('seed', 41);
    Lq = mg_factor(Z.Qd); L0 = mg_factor(Z.P0);
    trace1 = zeros(1, n); trace1(:) = f(rows1);                     % the storm's own trace at piezometer 1
    faults = {'none', 'mimic', 'offset', 'drift', 'walk'};
    for c = 1:numel(faults)
        [Y, ~] = twins(Z, L0, Lq, n, ntw, 0, t0);
        g = fault_shape(faults{c}, trace1, n, ntw, nom, P);
        Y(rows1, :) = Y(rows1, :) + g;
        r = W.L \ Y;
        t_naive = (u' * r).^2 / (u' * u); t_proof = (up' * r).^2 / Ip;
        R.W2.size(c) = struct('fault', faults{c}, 'naive', mean(t_naive > chi95), 'proof', mean(t_proof > chi95), ...
                              'proof_se', sqrt(0.05 * 0.95 / ntw));
        say('W2 no storm, fault of P1 "%s": rejection of the matched test %.4f, of the fault-proof test %.4f (se %.4f)\n', ...
            faults{c}, R.W2.size(c).naive, R.W2.size(c).proof, R.W2.size(c).proof_se);
    end
    amps = [0.5 1 2 3 4 6];
    for k = 1:numel(amps)
        a = amps(k);
        [Y, ~] = twins(Z, L0, Lq, n, ntw, a, t0);                    % a storm of amplitude a
        Y(rows1, :) = Y(rows1, :) - a * trace1(:);                    % ... that piezometer 1 does not show
        r = W.L \ Y;
        t_proof = (up' * r).^2 / Ip;
        lam = a^2 * Ip;
        pw_th = 1 - tg_ncx2cdf(chi95, 1, lam);
        R.W2.power(k) = struct('amp', a, 'mc', mean(t_proof > chi95), 'theory', pw_th, ...
                               'bound', mg_ncdf(a * sqrt(Ip) - z95), 'naive', mean((u' * r).^2 / (u' * u) > chi95));
        say('W2 storm %.1f m hidden at P1: power of the fault-proof test %.4f (noncentral chi2 %.4f; bound for any 5%% test %.4f); matched test %.4f\n', ...
            a, R.W2.power(k).mc, pw_th, R.W2.power(k).bound, R.W2.power(k).naive);
    end
    R.W2.I_perp = Ip;
    % ------------------------------------------------------------------ W3: Corollary 4, the lonely sensor
    sig = P.sig_obs; Dd = P.T / P.Sy; kap = 6^1.5 * exp(-1.5) / (2 * sqrt(pi)); A = 1 * P.tau_s;
    O = setdiff(1:n * m, rows1); fO = f(O);
    xl = Z.xobs(2:end);
    kb = sum(A^2 * Dd ./ (pi * sig^2 * P.dt * xl.^2) + kap^2 * A^2 * Dd^2 ./ (sig^2 * xl.^4));
    R.W3 = struct('I_perp', Ip, 'white', fO' * fO / sig^2, 'kernel', kb);
    say('W3 unit storm, P1 suspect: I_perp %.4g <= sigma^-2 ||f_O||^2 %.4g <= kernel bound %.4g\n', Ip, R.W3.white, kb);
    % ---------------------------------------------------------------------------------- W4: the design
    xs = (0:29) * 100 + 50;
    cases = {'surge', 1; 'Ejump', 2};
    for c = 1:size(cases, 1)
        I = zeros(size(xs));
        for k = 1:numel(xs)
            Zk = tg_system(P, struct('xobs', [P.xobs, xs(k)]));
            I(k) = layout_info(Zk, P, n, t0, cases{c, 1}, cases{c, 2});
        end
        I0 = layout_info(Z, P, n, t0, cases{c, 1}, cases{c, 2});
        Zg = tg_system(P, struct('gauge', true));
        Ig = layout_info(Zg, P, n, t0, cases{c, 1}, cases{c, 2});
        a = abs(nom.(cases{c, 1}));
        R.W4(c) = struct('event', cases{c, 1}, 'suspect', cases{c, 2}, 'x', xs, 'I_perp', I, 'I_base', I0, 'I_gauge', Ig, ...
                         'amp', a, 'bound', 2 * mg_ncdf(-a * sqrt(I) / 2), 'bound_base', 2 * mg_ncdf(-a * sqrt(I0) / 2), ...
                         'bound_gauge', 2 * mg_ncdf(-a * sqrt(Ig) / 2));
        [~, ib] = max(I);
        say('W4 %s, P%d suspect: |a| sqrt(I_perp) %.2f with the four piezometers, %.2f with a tide gauge; added piezometer: best at %d m (%.2f), at %s m: %s\n', ...
            cases{c, 1}, cases{c, 2}, a * sqrt(I0), a * sqrt(Ig), xs(ib), a * sqrt(I(ib)), mat2str(xs([1 3 5 7 9 11 13 16 21])), ...
            mat2str(a * sqrt(I([1 3 5 7 9 11 13 16 21])), 3));
    end
    R.seconds = toc; fclose(lg);
    save(fullfile(here, 'out', 'witness.mat'), 'R');
end

function [Ip, Io] = witness_info(W, f, u, i, m, n)
% Information about the amplitude that survives any fault of sensor i: by projection, and by the Schur
% complement (readings of the other sensors only).
    rows = (0:n - 1) * m + i; Ny = n * m;
    Ui = W.L \ sparse(rows, 1:n, 1, Ny, n); [Qi, ~] = qr(full(Ui), 0);
    up = u - Qi * (Qi' * u); Ip = up' * up;
    O = setdiff(1:Ny, rows); Io = f(O)' * (W.Sigma(O, O) \ f(O));
end

function I = layout_info(Z, P, n, t0, ev, i)
    W = tg_window(Z, n, {ev});
    jE = find(W.D.tau == t0);
    [I, ~] = witness_info(W, W.D.F(:, jE), W.U(:, jE), i, Z.m, n);
end

function [Y, X] = twins(Z, L0, Lq, n, ntw, a, t0)
% Data of ntw twins of the normal model over n days; a storm surge of amplitude a enters the state after
% reading t0 - 1 (the jump of the surge state).
    X = L0 * randn(size(L0, 2), ntw); Y = zeros(n * Z.m, ntw);
    for k = 1:n
        if k == t0, X(Z.j.surge, :) = X(Z.j.surge, :) + a; end
        X = Z.F * X + Lq * randn(size(Lq, 2), ntw);
        Y((k - 1) * Z.m + (1:Z.m), :) = Z.H * X + Z.sig .* randn(Z.m, ntw);
    end
end

function g = fault_shape(kind, trace1, n, ntw, nom, P)
    switch kind
        case 'none', g = zeros(n, ntw);
        case 'mimic', g = repmat(nom.surge * trace1(:), 1, ntw);       % piezometer 1 draws a storm
        case 'offset', g = repmat([zeros(19, 1); 0.3 * ones(n - 19, 1)], 1, ntw);
        case 'drift', g = repmat(max((1:n)' - 4, 0) * P.dt * 2, 1, ntw);
        case 'walk', g = cumsum(0.05 * randn(n, ntw), 1);
    end
end

function fprintf_both(fid, varargin)
    fprintf(varargin{:}); fprintf(fid, varargin{:});
end
