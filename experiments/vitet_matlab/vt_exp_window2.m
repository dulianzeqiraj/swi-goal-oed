function vt_exp_window2()
%VT_EXP_WINDOW2  E8, second part. The minimal exact window: any linear rule on the filtered belief,
%   q_t = -k z_{t|t}, is a window rule on the current and n-1 past readings and n past rates, and when
%   ((I - MC)A, k) is observable the filtered belief itself (the hidden clay salt included) is an exact linear
%   function of that window. Checks: the coefficients and cost of the optimal rule on 4 rates + 4 readings;
%   the share of the filtered clay salt explained by windows under belief rules and under window rules that are
%   not functions of the belief.
    here = vt_setup(); P = vt_par(); n = 4;
    G = vt_lqg(P.A0, P.B0, P.C, P.V, P.Sw, P.Q, P.R); Js = G.J; R = struct();
    [b, a] = vt_arx_of(G.F, G.Gc, G.Hc, G.Dc);
    R.b_last = b(9:10); R.x44 = [b(1:8) a]';
    R.J44 = vt_winfun(R.x44, struct('na', 4, 'nb', 4, 'k0', 0), P); R.gap44 = (R.J44 - Js) / Js;
    At = (eye(n) - G.M * P.C) * P.A0;
    e4 = [0 0 0 1]; gs = [1 0.8 0.4];
    R.gains = gs; R.condO = NaN(1, 3); R.r2 = NaN(3, 6);
    R.r2_cols = {'4 rates + 4 readings', '3 rates + 4 readings', '4 rates + 3 readings', ...
        '4 rates + 4 past readings', '8 readings', '24 readings'};
    for i = 1:3
        Gr = vt_lqg(P.A0, P.B0, P.C, P.V, P.Sw, P.Q, P.R, gs(i)); k = gs(i) * G.K;
        R.condO(i) = cond([k; k * At; k * At ^ 2; k * At ^ 3]);
        S = vt_winsys(P, Gr.F, Gr.Gc, Gr.Hc, Gr.Dc, 24);
        R.r2(i, :) = [vt_r2win(S, e4, 4, 0, 4), vt_r2win(S, e4, 4, 0, 3), vt_r2win(S, e4, 3, 0, 4), ...
            vt_r2win(S, e4, 4, 1, 4), vt_r2win(S, e4, 8, 0, 0), vt_r2win(S, e4, 24, 0, 0)];
        fprintf('belief rule, gain %.1f (cond of observability matrix %.1f): R2 %s\n', gs(i), R.condO(i), mat2str(R.r2(i, :), 8));
    end
    % window rules that are not functions of the belief: best rules on short windows
    W = {struct('na', 2, 'nb', 3, 'k0', 0), struct('na', 1, 'nb', 2, 'k0', 0), struct('na', 0, 'nb', 8, 'k0', 0)};
    R.short = NaN(numel(W), 4);
    for i = 1:numel(W)
        ws = W{i}; np = 2 * ws.nb + ws.na; fun = @(x) vt_winfun(x, ws, P);
        randn('state', 31 + i); best = Inf;
        for s = 1:8
            while true, x0 = 0.3 * randn(np, 1); if isfinite(fun(x0)), break; end, end
            [x1, J1] = vt_bfgs(fun, x0, struct('maxit', 4000)); if J1 < best, best = J1; xb = x1; end
        end
        bb = xb(1:2 * ws.nb)'; aa = xb(2 * ws.nb + 1:end)';
        [F, Gc, Hc, Dc] = vt_window(bb, aa, 2); S = vt_winsys(P, F, Gc, Hc, Dc, 24);
        R.short(i, :) = [(best - Js) / Js, vt_r2win(S, e4, 4, 0, 4), vt_r2win(S, e4, 8, 0, 8), vt_r2win(S, e4, 24, 0, 24)];
        fprintf('best rule on %d rates + %d readings (excess %.4f%%): R2 on 4+4 %.4f, 8+8 %.4f, 24+24 %.4f\n', ws.na, ws.nb, ...
            100 * R.short(i, 1), R.short(i, 2:4));
    end
    save(fullfile(here, 'out', 'E8_window2.mat'), 'R', '-v7');
end
