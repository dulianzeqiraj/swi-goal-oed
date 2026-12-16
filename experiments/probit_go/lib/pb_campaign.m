function [lin, lat, info] = pb_campaign(x, Z, P, net, how, W)
%PB_CAMPAIGN  One sampling campaign in the synthetic aquifer: the measured chloride of every sample of the
%network, turned into linear readings and events of the state (Theorems 1 and 2, rule of Sect. 3.3).
%
%   [lin, lat, info] = PB_CAMPAIGN(x, Z, P, net, how, W) for the true state x (N-by-1; empty to take the
%   measured values from net.Co), the system Z (PB_SYSTEM), the parameters P and the network net with
%   fields well (index into P.xz of each sample) and scr (cell array of geometries). how is passed to
%   PB_RULE ('window', 'delta' or 'plain'); W (cell array, one window per sample) may be given to save time.
%   The latent depth of sample k is u_k = zbar_j + e_j' x + nu_k with j = net.well(k), so a reading of u_k
%   is a linear reading of x with value y - zbar_j and noise s^2 + tau^2, and an event on u_k is an event
%   on the latent value v_k = e_j' x + nu_k with noise s^2.
%   lin: H, y, R (diagonal); lat: G, T, lo, hi; info: Co (measured), u (true depths), kind (cell), f.

    ns = numel(net.well); N = Z.N;
    if nargin < 6 || isempty(W)
        W = cell(1, ns);
        for k = 1:ns, W{k} = pb_window(net.scr{k}, P.w, P.s, P.kappa, P.err); end
    end
    if ~isempty(x)
        zeta = Z.zbar(net.well) + x(Z.iz(net.well));
        [Co, u, f] = pb_draw(zeta(:)', net.scr, P);
    else
        Co = net.Co; u = NaN(size(Co)); f = NaN(size(Co));
    end
    lin = struct('H', zeros(0, N), 'y', zeros(0, 1), 'R', zeros(0));
    lat = struct('G', zeros(0, N), 'T', zeros(0), 'lo', zeros(0, 1), 'hi', zeros(0, 1));
    kind = cell(1, ns); rl = []; tl = [];
    for k = 1:ns
        j = net.well(k);
        D = pb_rule(Co(k), net.scr{k}, P, W{k}, how);
        kind{k} = D.kind;
        g = zeros(1, N); g(Z.iz(j)) = 1;
        switch D.kind
            case 'lin'
                lin.H = [lin.H; g]; lin.y = [lin.y; D.y - Z.zbar(j)]; rl = [rl; P.s^2 + D.r]; %#ok<AGROW>
            case 'box'
                lat.G = [lat.G; g]; lat.lo = [lat.lo; D.lo - Z.zbar(j)]; lat.hi = [lat.hi; D.hi - Z.zbar(j)];
                tl = [tl; P.s^2]; %#ok<AGROW>
        end
    end
    lin.R = diag(rl); lat.T = diag(tl);
    if isempty(rl), lin.R = zeros(0); end
    if isempty(tl), lat.T = zeros(0); end
    info = struct('Co', Co, 'u', u, 'f', f, 'kind', {kind});
end
