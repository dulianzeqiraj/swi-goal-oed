function vt_exp_window()
%VT_EXP_WINDOW  E8. Windows of past pumping rates and readings. (a) Cayley-Hamilton exactness of the
%   optimal rule (n rates, n+1 readings) and of the optimal delayed rule (n rates, n past readings); value of
%   the current reading. (b) Best rules on shorter windows (multi-start BFGS on the exact cost). (c) Reading-only
%   windows of length L: optimised and truncated impulse responses. (d) Share of the filtered clay salt that a
%   window explains under different operating rules. (e) Excess of the discounted optimal rule.
    here = vt_setup(); P = vt_par(); n = 4; ny = 2;
    G = vt_lqg(P.A0, P.B0, P.C, P.V, P.Sw, P.Q, P.R); Js = G.J;
    R = struct();
    % (a) exactness
    [b, a] = vt_arx_of(G.F, G.Gc, G.Hc, G.Dc); xs = [b a]';
    ws45 = struct('na', 4, 'nb', 5, 'k0', 0);
    R.J45 = vt_winfun(xs, ws45, P); R.gap45 = (R.J45 - Js) / Js;
    Fp = P.A0 - P.B0 * G.K - G.Kp * P.C; Gp = G.Kp; Hp = -G.K; Dp = zeros(1, ny);
    R.Jdel = vt_cost_ctrl(P.A0, P.B0, P.C, P.V, P.Sw, P.Q, P.R, Fp, Gp, Hp, Dp);
    [bp, ap] = vt_arx_of(Fp, Gp, Hp, Dp); xd = [bp(ny + 1:end) ap]';
    ws44d = struct('na', 4, 'nb', 4, 'k0', 1);
    R.J44d = vt_winfun(xd, ws44d, P); R.gap44d = (R.J44d - R.Jdel) / R.Jdel;
    R.value_current = (R.Jdel - Js) / Js;
    R.xs = xs; R.xd = xd; R.ctrl_poles = abs(eig(G.F)); R.del_poles = abs(eig(Fp));
    fprintf('(a) ARX(4,5) optimum: J %.10f, gap to J* %.1e; delayed optimum %.6f (+%.2f%%), its ARX(4,4) gap %.1e\n', ...
        R.J45, R.gap45, R.Jdel, 100 * R.value_current, R.gap44d); vt_flush();
    % (b) shorter windows: best rule by multi-start BFGS (starts: truncated exact rule, random stabilising)
    grid = [];
    for k0 = 0:1
        for na = 0:4
            for nb = 1:(5 - k0)
                ws = struct('na', na, 'nb', nb, 'k0', k0);
                if k0 == 0, xt = [xs(1:ny * nb); xs(ny * 5 + (1:na))];
                else, xt = [xd(1:ny * nb); xd(ny * 4 + (1:na))]; end
                fun = @(x) vt_winfun(x, ws, P);
                starts = {};
                if isfinite(fun(xt)), starts{end + 1} = xt; end
                randn('state', 100 * k0 + 10 * na + nb); tries = 0;
                while numel(starts) < 6 && tries < 20000
                    tries = tries + 1; x0 = 0.3 * randn(numel(xt), 1);
                    if isfinite(fun(x0)), starts{end + 1} = x0; end
                end
                best = Inf; xb = [];
                for s = 1:numel(starts)
                    [x1, J1] = vt_bfgs(fun, starts{s}, struct('method', 'bfgs', 'maxit', 4000));
                    if J1 < best, best = J1; xb = x1; end
                end
                grid(end + 1, :) = [k0 na nb best (best - Js) / Js numel(starts)]; %#ok<AGROW>
                fprintf('(b) k0 %d na %d nb %d: best excess %8.4f%% (%d starts)\n', k0, na, nb, 100 * (best - Js) / Js, numel(starts));
                vt_flush();
            end
        end
    end
    R.grid = grid;
    % (c) reading-only windows y_t..y_{t-L+1}: optimised (warm start from L-1) and truncated impulse response
    Lmax = 48; R.L = (1:Lmax)'; R.fir_opt = NaN(Lmax, 1); R.fir_trunc = NaN(Lmax, 1);
    h = zeros(Lmax, ny); h(1, :) = G.Dc; Fk = eye(n);
    for j = 2:Lmax, h(j, :) = G.Hc * Fk * G.Gc; Fk = G.F * Fk; end
    xprev = [];
    for L = 1:Lmax
        ws = struct('na', 0, 'nb', L, 'k0', 0); fun = @(x) vt_winfun(x, ws, P);
        xt = reshape(h(1:L, :)', [], 1);
        R.fir_trunc(L) = fun(xt);
        st = {};
        if ~isempty(xprev), st{end + 1} = [xprev; zeros(ny, 1)]; end
        if isfinite(R.fir_trunc(L)), st{end + 1} = xt; end
        best = Inf;
        for s = 1:numel(st)
            if ~isfinite(fun(st{s})), continue; end
            [x1, J1] = vt_bfgs(fun, st{s}, struct('method', 'bfgs', 'maxit', 3000));
            if J1 < best, best = J1; xb = x1; end
        end
        R.fir_opt(L) = best; xprev = xb;
        if any(L == [1 2 3 4 6 8 12 16 24 36 48])
            fprintf('(c) L %2d: optimised %.4f%%, truncated %.4f%%\n', L, 100 * (best - Js) / Js, 100 * (R.fir_trunc(L) - Js) / Js);
            vt_flush();
        end
    end
    ex = (R.fir_opt - Js) / Js; sel = R.L >= 12 & ex > 0;
    pf = polyfit(R.L(sel), log(ex(sel)), 1); R.fir_rate = exp(pf(1) / 2);
    ex2 = (R.fir_trunc - Js) / Js; sel2 = R.L >= 12 & isfinite(ex2) & ex2 > 0;
    pf2 = polyfit(R.L(sel2), log(ex2(sel2)), 1); R.trunc_rate = exp(pf2(1) / 2);
    fprintf('(c) decay per month of sqrt(excess): optimised %.4f, truncated %.4f; slowest controller pole %.4f\n', ...
        R.fir_rate, R.trunc_rate, max(R.ctrl_poles)); vt_flush();
    % (d) how much of the filtered clay salt a window explains, under several rules
    e4 = [0 0 0 1]; rules = {'optimal', 'delayed optimal', 'operators g 0.8', 'operators g 0.4'};
    gs = [1 1 0.8 0.4]; R.r2_rules = rules; R.r2_45 = NaN(4, 1); R.r2_y5 = NaN(4, 1); R.r2_44d = NaN(4, 1);
    for r = 1:4
        if r == 2, F = Fp; Gc = Gp; Hc = Hp; Dc = Dp;
        else, Gr = vt_lqg(P.A0, P.B0, P.C, P.V, P.Sw, P.Q, P.R, gs(r)); F = Gr.F; Gc = Gr.Gc; Hc = Gr.Hc; Dc = Gr.Dc; end
        S = vt_winsys(P, F, Gc, Hc, Dc, 48);
        R.r2_45(r) = vt_r2win(S, e4, 5, 0, 4); R.r2_y5(r) = vt_r2win(S, e4, 5, 0, 0);
        R.r2_44d(r) = vt_r2win(S, e4, 4, 1, 4);
        fprintf('(d) %-16s: share of filtered clay salt explained: 4 rates + 5 readings %.10f ; 5 readings %.4f ; 4 rates + 4 past readings %.4f\n', ...
            rules{r}, R.r2_45(r), R.r2_y5(r), R.r2_44d(r)); vt_flush();
    end
    S = vt_winsys(P, G.F, G.Gc, G.Hc, G.Dc, 48); R.r2_L = NaN(Lmax, 1);
    for L = 1:Lmax, R.r2_L(L) = vt_r2win(S, e4, L, 0, 0); end
    fprintf('(d) readings only, optimal rule: L 1 %.4f, 4 %.4f, 12 %.4f, 24 %.4f, 48 %.4f\n', R.r2_L([1 4 12 24 48])); vt_flush();
    % (e) the discounted optimal rule on the average-cost aquifer
    gams = [0.9 0.95 0.98 0.99 0.995 0.999]; R.gams = gams; R.disc = NaN(size(gams));
    for i = 1:numel(gams)
        [~, Kg] = vt_dare(sqrt(gams(i)) * P.A0, sqrt(gams(i)) * P.B0, P.Q, P.R);
        F = (P.A0 - P.B0 * Kg) * (eye(n) - G.M * P.C); Gc = (P.A0 - P.B0 * Kg) * G.M; Hc = -Kg * (eye(n) - G.M * P.C); Dc = -Kg * G.M;
        Jg = vt_cost_ctrl(P.A0, P.B0, P.C, P.V, P.Sw, P.Q, P.R, F, Gc, Hc, Dc); R.disc(i) = (Jg - Js) / Js;
        fprintf('(e) gamma %.3f (horizon %5.0f months): excess of the discounted rule %.4f%%\n', gams(i), 1 / (1 - gams(i)), 100 * R.disc(i));
    end
    R.Js = Js;
    save(fullfile(here, 'out', 'E8_window.mat'), 'R', '-v7');
end
