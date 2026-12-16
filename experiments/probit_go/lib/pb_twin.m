function T = pb_twin(Z, P, net, months, every)
%PB_TWIN  A twin of the synthetic aquifer and its data: monthly readings of the four piezometers and, every
%`every` months, the measured chloride of every sample of the network.
%
%   T = PB_TWIN(Z, P, net, months, every): x_0 ~ N(0, Z.P0), x_k = F x_(k-1) + w_k, w_k ~ N(0, Qd).
%   Fields: x (N-by-(months+1), column k+1 is month k), yh (readings of the piezometers, 4-by-months),
%   camp (months of the campaigns), Co (samples-by-campaigns, measured chloride), u (true depths of the
%   samples), unext (depth of the next pumped sample of the supply well after each campaign: the goal of
%   the alarm), alarm (unext below the depth at which the pumped chloride reaches 250 mg/L).

    N = Z.N; L0 = mg_factor(Z.P0); LQ = mg_factor(Z.Qd);
    x = zeros(N, months + 1);
    x(:, 1) = L0 * randn(size(L0, 2), 1);
    for k = 1:months
        x(:, k + 1) = Z.F * x(:, k) + LQ * randn(size(LQ, 2), 1);
    end
    yh = Z.Hh * x(:, 2:end) + Z.sigh .* randn(numel(Z.sigh), months);
    camp = every:every:months; nc = numel(camp); ns = numel(net.well);
    Co = zeros(ns, nc); u = zeros(ns, nc); unext = zeros(1, nc);
    for c = 1:nc
        xc = x(:, camp(c) + 1);
        zeta = Z.zbar(net.well)' + xc(Z.iz(net.well))';
        [Co(:, c), u(:, c)] = pb_draw(zeta(:), net.scr, P);
        unext(c) = Z.zbar(4) + xc(Z.iz(4)) + P.s * randn;
    end
    flim = (P.Clim - P.err.Cf) / (P.err.Cs - P.err.Cf);
    Tl = pb_tinv(flim, struct('kind', 'box', 'z1', P.screen(1), 'z2', P.screen(2)), P.w);
    T = struct('x', x, 'yh', yh, 'camp', camp, 'Co', Co, 'u', u, 'unext', unext, 'alarm', unext < Tl, 'Tl', Tl);
end
