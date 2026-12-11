function [M, out] = vt_hesswin(P, ws, x)
%VT_HESSWIN  Exact quadratic form of the excess cost over linear window rules (Proposition 2).
%   For a window family that contains the optimal rule (current reading used, k0 = 0, at least 4 past rates and
%   4 readings) and coefficients x that stabilise the aquifer,
%       J(x) - J* = (x - x*)' M(x) (x - x*),   M(x) = W E_x[xi_t xi_t'],   xi_t = Delta(z)^{-1} w_t,
%   where w_t = (y_t, ..., y_{t-nb+1}, q_{t-1}, ..., q_{t-na}) is the window along the closed loop of x,
%   Delta(z) = det(I - F z^{-1}) is the characteristic polynomial of the Kalman filter F = (I - MC)A and x* is
%   the window form of the optimal rule (Cayley-Hamilton, padded with zeros). The Hessian at x* is 2 M(x*).
%   out: x*, the exact costs J(x) and J*, and the gap between the two sides of the identity.
    ny = size(P.C, 1);
    if ws.k0 ~= 0 || ws.na < 4 || ws.nb < 4
        error('vt_hesswin: the window must contain the optimal rule (k0 = 0, na >= 4, nb >= 4)');
    end
    G = vt_lqg(P.A0, P.B0, P.C, P.V, P.Sw, P.Q, P.R);
    [b, a] = vt_arx_of(G.F, G.Gc, G.Hc, G.Dc);            % 4 rates and 5 readings; the fifth is zero
    bs = zeros(1, ny * ws.nb); m5 = min(ws.nb, 5); bs(1:ny * m5) = b(1:ny * m5);
    as = zeros(1, ws.na); as(1:4) = a;
    xs = [bs, as]';
    if nargin < 3, x = xs; end
    x = x(:);
    [Fc, Gc, Hc, Dc] = vt_window(x(1:ny * ws.nb)', x(ny * ws.nb + 1:end)', ny);
    S = vt_winsys(P, Fc, Gc, Hc, Dc, max(ws.nb, ws.na));
    if ~S.stable, M = NaN; out = struct('xs', xs, 'J', Inf, 'Js', G.J, 'gap', NaN); return; end
    % window maps
    nn = size(S.N, 1); rows = {}; jrows = {};
    for j = 0:ws.nb - 1
        if j == 0
            rows{end + 1} = S.Hy; jrows{end + 1} = S.Jy; %#ok<AGROW>
        else
            Rj = zeros(ny, S.ns); Rj(:, S.iy((j - 1) * ny + (1:ny))) = eye(ny);
            rows{end + 1} = Rj; jrows{end + 1} = zeros(ny, nn); %#ok<AGROW>
        end
    end
    for j = 1:ws.na
        Rj = zeros(1, S.ns); Rj(S.iq(j)) = 1; rows{end + 1} = Rj; jrows{end + 1} = zeros(1, nn); %#ok<AGROW>
    end
    Hw = vertcat(rows{:}); Jw = vertcat(jrows{:}); m = size(Hw, 1);
    % xi_t = w_t - sum_i d_i xi_{t-i}, with Delta(z) = 1 + sum_i d_i z^{-i}; state (s_t, xi_{t-1}, ..., xi_{t-4})
    Gf = vt_lqg_filter(P.A0, P.C, P.V, P.Sw); Ff = (eye(4) - Gf.M * P.C) * P.A0;
    d = real(poly(Ff)); d = d(2:end); nd = numel(d);
    ns = S.ns; nX = ns + nd * m;
    Hxi = [Hw, -kron(d, eye(m))]; Jxi = Jw;
    PhiX = zeros(nX); GamX = zeros(nX, nn);
    PhiX(1:ns, 1:ns) = S.Phi; GamX(1:ns, :) = S.Gam;
    PhiX(ns + (1:m), :) = Hxi; GamX(ns + (1:m), :) = Jxi;
    for j = 2:nd, PhiX(ns + (j - 1) * m + (1:m), ns + (j - 2) * m + (1:m)) = eye(m); end
    SX = vt_stein(PhiX, GamX * S.N * GamX'); SX = (SX + SX') / 2;
    Cxi = Hxi * SX * Hxi' + Jxi * S.N * Jxi'; Cxi = (Cxi + Cxi') / 2;
    M = G.W * Cxi;
    out.xs = xs; out.Js = G.J; out.J = vt_winfun(x, ws, P);
    dx = x - xs; out.quad = dx' * M * dx; out.gap = (out.J - G.J) - out.quad;
end
