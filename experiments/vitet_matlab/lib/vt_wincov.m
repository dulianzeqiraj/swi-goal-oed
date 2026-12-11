function Sw = vt_wincov(x, ws, P, A, B, C, V)
%VT_WINCOV  Stationary covariance of the window w_t that the rule x reads (the policy's Fisher matrix up to
%   the exploration variance): w_t = (y_t, xi_t) if the current reading is used, xi_t otherwise, with
%   xi_t = (y_{t-1}, ..., q_{t-1}, ...) the window state of VT_WINDOW.
    if nargin < 4, A = P.A0; B = P.B0; C = P.C; V = P.V; end
    ny = size(C, 1); n = size(A, 1);
    b = [zeros(1, ny * ws.k0), x(1:ny * ws.nb)']; a = x(ny * ws.nb + 1:end)';
    [F, Gc, Hc, Dc] = vt_window(b, a, ny);
    [J, S] = vt_cost_ctrl(A, B, C, V, P.Sw, P.Q, P.R, F, Gc, Hc, Dc);
    if ~isfinite(J), Sw = []; return; end
    Szz = S(1:n, 1:n); Szx = S(1:n, n + 1:end); Sxx = S(n + 1:end, n + 1:end);
    if ws.k0 == 0
        Sw = [C * Szz * C' + V, C * Szx; Szx' * C', Sxx];
    else
        Sw = Sxx;
    end
    Sw = (Sw + Sw') / 2;
end
