function S = tr2_shapes(B, nS, target, P, Z, tau)
%TR2_SHAPES Relic fields that are not uniform and give the same sample at the same inflow, by full runs.
%   Field j: logit-normal saturation x = tr2_sat(u, tau(j), Z(:, j)) on the cells of the low-permeability zone.
%   1. With no run: the level u that keeps the sample according to the lever of the uniform field of the manifold
%      point P (vP' (x - a*) = 0), and what the levers of P then predict: natural counterpart (GnLin), caused
%      share (kappaLin), chloride records (recLin) and the water of every cell at the time of the sample (cBLin).
%   2. With full runs: Newton's method on u with the lever of the current trajectory until the sample is
%      reproduced to 1e-9, then the natural run. kappa = 1 - Gn / G (multiply by kf for the share of chloride).
%   One entry (or one row, or one column of X, cB, cBLin) per field.
idx = find(B.low); m = numel(idx); n = size(Z, 2); g = 1 - B.cn(idx); N = B.op.N;
if isscalar(tau), tau = tau * ones(1, n); end
z1 = zeros(1, n);
S = struct('a', z1, 'aLin', z1, 'its', z1, 'G', z1, 'Gn', z1, 'kappa', z1, 'kappaLin', z1, 'GnLin', z1, 'ok', false(1, n), ...
           'well', zeros(n, nS), 'recLin', zeros(n, numel(P.nR)), 'X', zeros(m, n), 'cB', zeros(N, n), 'cBLin', zeros(N, n));
a0 = min(max(P.a, 1e-6), 1 - 1e-6);
for j = 1:n
    z = Z(:, j); u = log(a0 / (1 - a0));
    for it = 1:60
        [x, dx] = tr2_sat(u, tau(j), z); f = P.vP' * (x - P.a);
        if abs(f) < 1e-14, break; end
        u = u - max(min(f / (P.vP' * dx), 1), -1);
    end
    d = x - P.a;
    S.aLin(j) = 1 / (1 + exp(-u)); S.GnLin(j) = P.Gn + P.vN' * d; S.kappaLin(j) = 1 - S.GnLin(j) / target;
    S.recLin(j, :) = P.well0(P.nR) + d' * P.VR; S.cBLin(:, j) = P.cB + P.VB' * d;
    for it = 1:12
        [x, dx] = tr2_sat(u, tau(j), z); F = tr2_field(B, x, nS, false);
        if abs(F.G - target) <= 1e-9, S.ok(j) = true; break; end
        w = tr2_lever(B, F.c0, F.C, B.Qws, nS);
        u = u - (F.G - target) / ((g .* w(idx))' * dx);
    end
    CN = vdt_march(B.s, B.op, F.c0, B.dts(1:nS), zeros(1, nS));
    S.a(j) = 1 / (1 + exp(-u)); S.its(j) = it; S.G(j) = F.G; S.Gn(j) = B.o' * CN(:, nS); S.kappa(j) = 1 - S.Gn(j) / F.G;
    S.well(j, :) = F.well; S.X(:, j) = x; S.cB(:, j) = F.C(:, nS);
end
end
