function [J, g] = yg_winfun(x, ws, P, A, B, C, V)
%YG_WINFUN  Exact average cost and gradient of a linear window rule with free coefficients x:
%       q_t = sum_{k=k0}^{k0+nb-1} b_k y_{t-k} + sum_{k=1}^{na} a_k q_{t-k},
%   ws = struct('na', na, 'nb', nb, 'k0', k0) (k0 = 0: the current reading is used; k0 = 1: the decision
%   precedes the reading). x = [b_k0 (1 x ny), ..., b_{k0+nb-1}, a_1, ..., a_na]. J = Inf if not stabilising.
    if nargin < 4, A = P.A0; B = P.B0; C = P.C; V = P.V; end
    ny = size(C, 1); nbt = ws.k0 + ws.nb;
    b = [zeros(1, ny * ws.k0), x(1:ny * ws.nb)']; a = x(ny * ws.nb + 1:end)';
    if nargout > 1
        [F, Gc, Hc, Dc, Jb] = yg_window(b, a, ny);
        Jb = Jb([ny * ws.k0 + 1:ny * nbt, ny * nbt + 1:numel(Jb)]);
        [J, g] = yg_ctrl_grad(P, F, Gc, Hc, Dc, Jb, A, B, C, V);
    else
        [F, Gc, Hc, Dc] = yg_window(b, a, ny);
        J = yg_ctrl_grad(P, F, Gc, Hc, Dc, {}, A, B, C, V);
    end
end
