function D = tr2_tangent(B, c0, C, Qws, n, cells)
%TR2_TANGENT Tangent-linear model of the coupled march along the trajectory (c0, C): D = d c^n / d c0(cells),
%   N x numel(cells). One forward sweep with the Jacobian of the coupled step for all the columns at once,
%       K^k [dc^k; dh^k] = [S^k dc^(k-1); 0],    K^k = [Jc + Cq E, Cq B; -G, Af].
%   It is the transpose of the backward sweep of tr2_lever, so o' D = wV(cells)' to rounding (the dot-product
%   test of the adjoint), and row j of D is the lever of the water in cell j at step n: what a sample taken
%   there would say about the onset field.
N = B.op.N; op = B.op; m = numel(cells);
D = full(sparse(cells, 1:m, 1, N, m)); Z = zeros(N, m);
for k = 1:n
    if k == 1, cold = c0; else, cold = C(:, k - 1); end
    [~, q] = vdt_flux(op, C(:, k), Qws(k));
    [~, Jc, Cq] = vdt_res(B.s, op, C(:, k), q, cold, B.dts(k), Qws(k));
    z = [Jc + Cq * op.E, Cq * op.B; -op.G, op.Af] \ [(op.store / B.dts(k)) .* D; Z];
    D = z(1:N, :);
end
end
