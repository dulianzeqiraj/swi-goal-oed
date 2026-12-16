function R = pb_exp_screen()
%PB_EXP_SCREEN  Experiment E2: the screen transform of Theorem 2 and the plain probit.
%
%   X1  Exactness: T(fbar(u)) - u on a grid of u for a point sample, Gaussian inflow weights (sd 3 m) and
%       screens of 5, 10, 20 and 40 m centred at 20 m, for widths w = 1, 2, 4, 8 and 16 m (every u with
%       1e-300 < fbar < 1 - 1e-16).
%   X2  The probit of a screen, q(u) = Phi^{-1}(fbar(u)), is not linear (Theorem 2(iii)): its slope at the
%       centre of the screen against sqrt(2 pi) (2 Phi(l/(2w)) - 1)/l, its slope in the tails against 1/w,
%       and the slope 1/w_e of the plain probit with the moment-matched width w_e = sqrt(w^2 + l^2/12),
%       for l/w = 0.5 to 10. The curves for w = 4 m and l = 0, 10, 20 and 40 m are kept for Fig. 2.
%   X3  What the plain probit costs at the supply well (screen 10-30 m, w = 4 m): the depth of its mixing
%       zone has the prior N(38, 2.5^2), a pumped sample has the fraction fbar(u) of u = zeta + nu
%       (nu ~ N(0, 1)), with no error of the analysis, so that only the transform differs. The reading
%       T(f) (exact), zc - w Phi^{-1}(f) (point at the centre of the screen) or zc - w_e Phi^{-1}(f)
%       (moment-matched width) with noise 1 m^2 gives a Gaussian posterior of zeta; over 20000 twins: mean
%       error, root mean square error and coverage of the 90 % interval, and the probability that the next
%       sample exceeds 250 mg/L against the exact one. The error of the reading, y(u) - u, is kept for
%       Fig. 2 on a grid of u.
%   Writes out/screen.mat.

    here = pb_setup(); P = pb_par(); tic;
    lg = fopen(fullfile(here, 'out', 'log_screen.txt'), 'w');
    say = @(varargin) fprintf_both(lg, varargin{:});
    rand('state', 21); randn('state', 21);
    % ------------------------------------------------------------------------------------------ X1
    geo = {struct('kind', 'point', 'z', 20), struct('kind', 'gauss', 'z', 20, 'sq', 3)};
    for l = [5 10 20 40], geo{end + 1} = struct('kind', 'box', 'z1', 20 - l / 2, 'z2', 20 + l / 2); end %#ok<AGROW>
    gname = {'point', 'Gaussian 3 m', 'screen 5 m', 'screen 10 m', 'screen 20 m', 'screen 40 m'};
    ws = [1 2 4 8 16];
    X1.err = zeros(numel(geo), numel(ws)); X1.npts = zeros(numel(geo), numel(ws));
    for g = 1:numel(geo)
        for k = 1:numel(ws)
            u = linspace(20 - 60 * ws(k) - 40, 20 + 60 * ws(k) + 40, 4001);
            [f, fc] = pb_fbar(u, geo{g}, ws(k));
            ok = f > 1e-300 & fc > 1e-16;
            ub = pb_tinv(f(ok), geo{g}, ws(k), fc(ok));
            X1.err(g, k) = max(abs(ub - u(ok)) ./ max(1, abs(u(ok))));
            X1.npts(g, k) = sum(ok);
        end
    end
    X1.geo = gname; X1.w = ws;
    say('X1  largest relative error of T(fbar(u)) against u (rows: geometry, columns: w = %s)\n', mat2str(ws));
    for g = 1:numel(geo), say('    %-13s %s\n', gname{g}, sprintf('%9.1e', X1.err(g, :))); end
    say('    over %d to %d values of u per case\n', min(X1.npts(:)), max(X1.npts(:)));
    % ------------------------------------------------------------------------------------------ X2
    w = 4; rat = [0.5 1 2 5 10];
    X2 = struct('ratio', rat, 'c_num', [], 'c_formula', [], 'tail_num', [], 'inv_w', 1 / w, 'inv_we', []);
    for k = 1:numel(rat)
        l = rat(k) * w; scr = struct('kind', 'box', 'z1', 20 - l / 2, 'z2', 20 + l / 2);
        h = 1e-4;
        X2.c_num(k) = -(qof(20 + h, scr, w) - qof(20 - h, scr, w)) / (2 * h);
        X2.c_formula(k) = sqrt(2 * pi) * (2 * mg_ncdf(l / (2 * w)) - 1) / l;
        ut = 20 + l / 2 + 30 * w;                      % far below the screen (fresh sample)
        X2.tail_num(k) = -(qof(ut + h, scr, w) - qof(ut - h, scr, w)) / (2 * h);
        X2.inv_we(k) = 1 / sqrt(w^2 + l^2 / 12);
    end
    say('X2  slope of -Phi^{-1}(fbar(u)) for a screen of length l (w = 4 m)\n');
    say('    l/w      centre (numeric)  centre (formula)  1/w_e      tail at 30 w   1/w\n');
    for k = 1:numel(rat)
        say('    %5.1f    %.10f      %.10f      %.6f   %.6f      %.6f\n', rat(k), X2.c_num(k), X2.c_formula(k), X2.inv_we(k), X2.tail_num(k), 1 / w);
    end
    uu = linspace(-10, 80, 361); X2.u = uu; X2.L = [0 10 20 40]; X2.q = zeros(4, numel(uu));
    for k = 1:4
        l = X2.L(k);
        if l == 0, scr = struct('kind', 'point', 'z', 20); else, scr = struct('kind', 'box', 'z1', 20 - l / 2, 'z2', 20 + l / 2); end
        X2.q(k, :) = qof(uu, scr, w);
    end
    % ------------------------------------------------------------------------------------------ X3
    scr = struct('kind', 'box', 'z1', P.screen(1), 'z2', P.screen(2)); zc = mean(P.screen); l = diff(P.screen);
    we = sqrt(w^2 + l^2 / 12); mu = 38; sg = 2.5; s = P.s; nt = 20000;
    flim = (P.Clim - P.err.Cf) / (P.err.Cs - P.err.Cf); Tl = pb_tinv(flim, scr, w);
    zeta = mu + sg * randn(1, nt); u = zeta + s * randn(1, nt);
    [f, fc] = pb_fbar(u, scr, w);
    ok = f > 1e-300 & fc > 1e-300;                         % fractions that a computer can hold
    rd = {pb_tinv(f(ok), scr, w, fc(ok)), zc - w * qinv(f(ok), fc(ok)), zc - we * qinv(f(ok), fc(ok))};
    mname = {'exact', 'point at the centre', 'moment-matched width'};
    zt = zeta(ok); unext = zt + s * randn(1, sum(ok));
    alarm_true = unext < Tl;                                % the next sample exceeds 250 mg/L
    X3 = struct('names', {mname}, 'bias', [], 'rmse', [], 'cover', [], 'brier', [], 'dP', [], 'n', sum(ok));
    k2 = sg^2 / (sg^2 + s^2); vpost = sg^2 * s^2 / (sg^2 + s^2);
    Pex = [];
    for k = 1:3
        mpost = mu + k2 * (rd{k} - mu);
        X3.bias(k) = mean(mpost - zt); X3.rmse(k) = sqrt(mean((mpost - zt).^2));
        X3.cover(k) = mean(abs(mpost - zt) <= 1.6449 * sqrt(vpost));
        Pk = mg_ncdf((Tl - mpost) / sqrt(vpost + s^2));
        if k == 1, Pex = Pk; end
        X3.brier(k) = mean((Pk - alarm_true).^2); X3.dP(k) = mean(abs(Pk - Pex)); X3.dPmax(k) = max(abs(Pk - Pex));
    end
    say('X3  supply well (screen %g-%g m, w = %g m), %d twins: posterior of the depth of its mixing zone\n', P.screen, w, X3.n);
    for k = 1:3
        say('    %-22s mean error %7.3f m  rms error %6.3f m  coverage of 90%% %5.3f  Brier %.4f  |Pr - exact| mean %.4f max %.4f\n', ...
            mname{k}, X3.bias(k), X3.rmse(k), X3.cover(k), X3.brier(k), X3.dP(k), X3.dPmax(k));
    end
    ug = linspace(10, 60, 201); [f, fc] = pb_fbar(ug, scr, w);
    X3.ug = ug; X3.err_point = zc - w * qinv(f, fc) - ug; X3.err_we = zc - we * qinv(f, fc) - ug;
    X3.Tlim = Tl;
    say('    reading error at u = 20, 30, 38, 45 m: point %s, moment-matched %s\n', ...
        mat2str(interp1(ug, X3.err_point, [20 30 38 45]), 3), mat2str(interp1(ug, X3.err_we, [20 30 38 45]), 3));
    R = struct('X1', X1, 'X2', X2, 'X3', X3, 'time', toc);
    say('time %.0f s\n', R.time);
    fclose(lg);
    save(fullfile(here, 'out', 'screen.mat'), 'R');
end

function q = qof(u, scr, w)
    [f, fc] = pb_fbar(u, scr, w); q = qinv(f, fc);
end

function q = qinv(f, fc)
    q = zeros(size(f)); lw = f <= 0.5;
    q(lw) = mg_ninv(f(lw)); q(~lw) = -mg_ninv(fc(~lw));
end

function fprintf_both(fid, varargin)
    fprintf(varargin{:}); fprintf(fid, varargin{:});
end
