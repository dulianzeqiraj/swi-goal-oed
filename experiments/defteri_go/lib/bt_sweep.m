function A = bt_sweep(s, op, cI0, CI, cX0, CX, dts, Qws, goals, opt)
%BT_SWEEP BINJAKU-T: exact space-time attribution of the difference of a goal between two trajectories.
%   Reference trajectory I (block 0: steady state cI0 with no pumping; blocks n = 1..nt: implicit Euler steps
%   with steps dts and pumping Qws), trajectory X (cX0, CX) of another model or another forcing, both on the
%   active cells of section s. With the step residuals F^n of the reference equations,
%       r^n = F^n(cX^n, cX^(n-1)) - F^n(cI^n, cI^(n-1)),       F^0 the steady residual (no storage),
%   and the path-averaged (secant) Jacobians Jbar^n = Jc + Cq (B Af^-1 G + E) along cI^n -> cX^n,
%       Jbar^n e^n - S^n e^(n-1) = r^n  exactly (e = cX - cI, S^n = phi vol / dt_n).
%   For a goal G = sum_k o_k' c^(n_k), the backward sweep (Jbar^n)' lam^n = o^n + S^(n+1) lam^(n+1) gives
%       G(X) - G(I) = sum_n sum_i lam_i^n r_i^n,
%   a split of the goal difference over cells i and steps n that adds up exactly (up to the quadrature of the
%   secant). goals: struct array with fields n (step, 0..nt) and o (N x 1). opt: nq (Gauss points, default 4),
%   tangent (true: Jacobians at cI only, the local linear prediction), Qw0 (pumping of block 0, default 0).
if nargin < 10, opt = struct(); end
nq = gd(opt, 'nq', 4); if gd(opt, 'tangent', false), nq = 0; end
Qw0 = gd(opt, 'Qw0', 0);
N = op.N; nt = size(CI, 2);
cIall = [cI0, CI]; cXall = [cX0, CX];           % column n + 1 = block n
O = zeros(N, nt + 1);
for k = 1:numel(goals), O(:, goals(k).n + 1) = O(:, goals(k).n + 1) + goals(k).o; end
last = max([goals.n]);
% residual differences
Rd = zeros(N, nt + 1);
[~, q] = vdt_flux(op, cX0, Qw0); rX = vdt_res(s, op, cX0, q, cX0, Inf, Qw0);
[~, q] = vdt_flux(op, cI0, Qw0); rI = vdt_res(s, op, cI0, q, cI0, Inf, Qw0);
Rd(:, 1) = rX - rI;
for n = 1:last
    [~, q] = vdt_flux(op, cXall(:, n + 1), Qws(n)); rX = vdt_res(s, op, cXall(:, n + 1), q, cXall(:, n), dts(n), Qws(n));
    [~, q] = vdt_flux(op, cIall(:, n + 1), Qws(n)); rI = vdt_res(s, op, cIall(:, n + 1), q, cIall(:, n), dts(n), Qws(n));
    Rd(:, n + 1) = rX - rI;
end
% backward sweep
Lam = zeros(N, nt + 1); carry = zeros(N, 1); Z = sparse(N, N);
for n = last:-1:0
    if n == 0
        [Jc, Cq] = bt_secant(s, op, cI0, cX0, Inf, Qw0, nq);
    else
        [Jc, Cq] = bt_secant(s, op, cIall(:, n + 1), cXall(:, n + 1), dts(n), Qws(n), nq);
    end
    K = [Jc + Cq * op.E, Cq * op.B; -op.G, op.Af];
    z = K' \ [O(:, n + 1) + carry; zeros(N, 1)];
    Lam(:, n + 1) = z(1:N);
    if n >= 1, carry = (op.store / dts(n)) .* Lam(:, n + 1); end
end
A.Phi = Lam .* Rd;                                % contribution of cell i in block n (column n + 1)
A.Lam = Lam; A.R = Rd;
A.pred = sum(A.Phi(:));
A.true = 0;
for k = 1:numel(goals), A.true = A.true + goals(k).o' * (cXall(:, goals(k).n + 1) - cIall(:, goals(k).n + 1)); end
A.closure = (A.pred - A.true) / max(abs(A.true), eps);
A.byStep = sum(A.Phi, 1);                         % 1 x (nt + 1), block 0 first
A.byCell = sum(A.Phi, 2);                         % N x 1
A.nq = nq;
end

function v = gd(s, f, d)
if isfield(s, f), v = s.(f); else, v = d; end
end
