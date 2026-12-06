function [Jc, Cq] = bt_secant(s, op, cA, cB, dt, Qw, nq)
%BT_SECANT Path averages of dR/dc (fixed q) and dR/dq (fixed c) of one step along c(t) = cA + t (cB - cA),
%   t in [0, 1], by nq-point Gauss-Legendre quadrature (nq = 1 at t = 0 gives the tangent at cA when called
%   with nq = 0). The step Jacobian of the coupled problem is linear in (Jc, Cq) for the fixed map P, so the
%   path average of the full Jacobian is Jc + Cq P with these averages.
if nq == 0
    t = 0; w = 1;
else
    [t, w] = gauss01(nq);
end
Jc = sparse(op.N, op.N); Cq = sparse(op.N, op.nq);
for k = 1:numel(t)
    c = cA + t(k) * (cB - cA);
    [~, q] = vdt_flux(op, c, Qw);
    [~, J1, C1] = vdt_res(s, op, c, q, c, dt, Qw);
    Jc = Jc + w(k) * J1; Cq = Cq + w(k) * C1;
end
end

function [x, w] = gauss01(n)
% Gauss-Legendre nodes and weights on [0, 1] (Golub-Welsch).
b = (1:n - 1) ./ sqrt(4 * (1:n - 1).^2 - 1);
[V, D] = eig(diag(b, 1) + diag(b, -1));
x = (diag(D) + 1) / 2; w = V(1, :)'.^2;
[x, o] = sort(x); w = w(o);
end
