function P = tr2_point(Q, a0, target, opt)
%TR2_POINT One hypothesis on the manifold of the sample: the inflow Q with the uniform relic amplitude a*(Q) that
%   gives the sample, and everything the analysis needs at this inflow, so that no forward run is needed later:
%     - calibration by Newton's method with the exact derivative (the lever, tr2_lever);
%     - dG/da three ways: ledger (frozen fluxes), lever (coupled adjoint), central difference (two more runs);
%     - the series at the wells to the end of 2011: pumped with the schedule (S0), pumped with the wells shut after
%       the sample (S1), and natural (no pumping from the onset, same onset field);
%     - on the cells of the low-permeability zone, the levers of the sample (vP), of its natural counterpart (vN)
%       and of chloride records at the years opt.yrs under S0 (VR) and S1 (VR1), all with respect to the relic
%       saturation x (c0 = cn + (1 - cn) x), and the ledgers vL, vLN of the two trajectories;
%     - the levers VB of the water in every cell of the section at the time of the sample (column j: what a
%       borehole sample in cell j would say about the relic saturation x), from one forward sweep of the
%       tangent-linear model (tr2_tangent), the sea water fraction cB there, and the dot-product test of the
%       adjoint against the tangent (dual, relative).
%   P.ok = false when no amplitude in [0, 1] gives the sample to opt.tol.
if nargin < 4, opt = struct(); end
if ~isfield(opt, 'tol'), opt.tol = 1e-9; end
if ~isfield(opt, 'yrs'), opt.yrs = [1970 1975 1980 1985 1990 1995 2004 2006.5 2009 2011.5]; end
if ~isfield(opt, 'h'), opt.h = 1e-3; end
t0 = tic;
cfg = df_cfg(); cfg.tS = 2011.5; cfg.Qin = Q; B = tr_base(cfg);
nS = find(abs(B.yr - 2001.5) < 1e-6); nT = B.nT;
e = double(B.low); idx = find(B.low); g = 1 - B.cn(idx); ge = (1 - B.cn) .* e;
fwd = @(aa) vdt_march(B.s, B.op, tr_relic(B, aa, e), B.dts(1:nS), B.Qws(1:nS));
a = a0; hist = zeros(0, 4); ok = false;
for it = 1:12
    c0 = tr_relic(B, a, e); C = fwd(a); G = B.o' * C(:, nS);
    [wV, wL] = tr2_lever(B, c0, C, B.Qws, nS);
    hist(end + 1, :) = [a, G, wL' * ge, wV' * ge]; %#ok<AGROW>
    if abs(G - target) <= opt.tol, ok = true; break; end
    an = a - (G - target) / hist(end, 4);
    if (an > 1 && a >= 1) || (an < 0 && a <= 0), break; end
    a = min(max(an, 0), 1);
end
P = struct('Q', Q, 'ok', ok, 'a', a, 'G', G, 'hist', hist, 'its', size(hist, 1), 'dL', hist(end, 3), 'dV', hist(end, 4));
if ~ok && abs(G - target) > 1e-6, P.sec = toc(t0); return; end
P.ok = true;
Cp = fwd(a + opt.h); Cm = fwd(a - opt.h);
P.dFD = B.o' * (Cp(:, nS) - Cm(:, nS)) / (2 * opt.h);
zq = zeros(1, nT - nS); Q1 = [B.Qws(1:nS), zq];
CS0 = [C, vdt_march(B.s, B.op, C(:, nS), B.dts(nS + 1:nT), B.Qws(nS + 1:nT))];
CS1 = [C, vdt_march(B.s, B.op, C(:, nS), B.dts(nS + 1:nT), zq)];
CN = vdt_march(B.s, B.op, c0, B.dts, zeros(1, nT));
[wN, wLN] = tr2_lever(B, c0, CN, zeros(1, nT), nS);
P.well0 = B.o' * CS0; P.well1 = B.o' * CS1; P.wellN = B.o' * CN; P.Gn = P.wellN(nS); P.kappa = 1 - P.Gn / G;
P.rho = wL' * (c0 - B.cn) / G; P.wedge = wL' * B.cn / G; P.after = 1 - wL' * c0 / G;
P.rhoN = wLN' * (c0 - B.cn) / P.Gn;
P.wV = wV; P.wL = wL; P.wN = wN; P.wLN = wLN;
P.vP = g .* wV(idx); P.vL = g .* wL(idx); P.vN = g .* wN(idx); P.vLN = g .* wLN(idx);
ny = numel(opt.yrs); P.VR = zeros(numel(idx), ny); P.VR1 = P.VR; P.nR = zeros(1, ny);
for j = 1:ny
    n = find(abs(B.yr - opt.yrs(j)) < 1e-6); P.nR(j) = n;
    w = tr2_lever(B, c0, CS0, B.Qws, n); P.VR(:, j) = g .* w(idx);
    if n > nS, w = tr2_lever(B, c0, CS1, Q1, n); end
    P.VR1(:, j) = g .* w(idx);
end
D = tr2_tangent(B, c0, C, B.Qws, nS, idx);                  % N x m: d c^nS / d c0 on the cells of the zone
P.VB = g .* D'; P.cB = C(:, nS); P.dual = max(abs(B.o' * D - wV(idx)')) / max(abs(wV(idx)));
P.yrs = opt.yrs; P.nS = nS; P.yr = B.yr; P.sec = toc(t0);
end
