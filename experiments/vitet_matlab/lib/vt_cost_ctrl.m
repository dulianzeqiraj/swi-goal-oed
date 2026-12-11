function [J, Sig, stable] = vt_cost_ctrl(A, B, C, V, Sw, Q, R, F, Gc, Hc, Dc)
%VT_COST_CTRL  Exact average cost of the aquifer (A, B; records C, V; forcing Sw) under the linear rule
%   xi' = F xi + Gc y, q = Hc xi + Dc y. Returns Inf when the closed loop is not stable.
    n = size(A, 1); k = size(F, 1); ny = size(C, 1);
    Acl = [A + B * Dc * C, B * Hc; Gc * C, F];
    if max(abs(eig(Acl))) >= 1 - 1e-12
        J = Inf; Sig = []; stable = false; return;
    end
    Gn = [eye(n), B * Dc; zeros(k, n), Gc];
    Nz = blkdiag(Sw, V);
    Sig = vt_stein(Acl, Gn * Nz * Gn');
    Sig = (Sig + Sig') / 2;
    Lu = [Dc * C, Hc];
    J = trace(Q * Sig(1:n, 1:n)) + R * (Lu * Sig * Lu' + Dc * V * Dc');
    stable = true;
end
