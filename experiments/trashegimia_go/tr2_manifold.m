function tr2_manifold(part, nparts)
%TR2_MANIFOLD The manifold of the sample: every inflow Q with the uniform relic amplitude a*(Q) that gives the
%   mid-2001 sample, from "no relic water" (a = 0, Q = QM) to "the zone full of sea water" (a = 1, Q = QF).
%   tr2_manifold()        the ends, the 24 inflows and the assembly, in one process;
%   tr2_manifold(k, n)    the inflows k, k + n, k + 2 n, ... only (n processes side by side, k = 1..n);
%   tr2_manifold(0, 0)    assembly of out/tr2_manifold.mat from the points found in out/tr2_pts.
%   The ends are found by regula falsi on the inflow (df_illinois) to 5e-10 in the sea water fraction; every
%   other point is calibrated by Newton's method with the lever (tr2_point). Needs out/tr_results.mat of the
%   first part (the sample, the reference inflow QX and a first guess of a*).
if nargin < 1, part = -1; nparts = 1; end
here = tr2_setup(); out = fullfile(here, 'out'); pts = fullfile(out, 'tr2_pts');
if ~exist(pts, 'dir'), mkdir(pts); end
V1 = load(fullfile(out, 'tr_results.mat'), 'target', 'QX', 'T'); target = V1.target; QX = V1.QX; T = V1.T;
fe = fullfile(pts, 'ends.mat');
if ~exist(fe, 'file')
    t0 = tic;
    [QM, itM] = df_illinois(@(Q) endG(Q, 0) - target, T.Q(1) - 0.002, T.Q(1) + 0.002, 5e-10);
    [QF, itF] = df_illinois(@(Q) endG(Q, 1) - target, 3.5, 4.1, 5e-10);
    save('-v7', fe, 'QM', 'QF', 'itM', 'itF');
    fprintf('ends of the manifold: QM %.6f (a = 0, %d runs), QF %.6f (a = 1, %d runs), %.0f s\n', QM, itM + 2, QF, itF + 2, toc(t0));
end
E = load(fe); QM = E.QM; QF = E.QF;
Qg = unique([QM + [0 0.01 0.025 0.05 0.075 0.10 0.125 0.20 0.25 0.30 0.40 0.50 0.65 0.80 1.0 1.25 1.5 1.8 2.1], QX, ...
             QM + 2.1 + (QF - QM - 2.1) * [0.25 0.5 0.75], QF]);
nQ = numel(Qg);
if ~(part == 0 && nparts == 0)
    if part < 0, todo = 1:nQ; else, todo = part:nparts:nQ; end
    for i = todo
        fp = fullfile(pts, sprintf('pt_%02d.mat', i));
        if exist(fp, 'file'), continue; end
        if i == 1, a0 = 0; elseif i == nQ, a0 = 1; else, a0 = min(max(pchip([T.Q, QF], [T.a, 1], Qg(i)), 0), 1); end
        P = tr2_point(Qg(i), a0, target);
        save('-v7', fp, 'P');
        fprintf(['point %2d of %d: Q %.4f, a* %.5f (%d runs, ok %d), dG/da ledger %.5f, lever %.5f, central difference %.5f; ' ...
                 'caused share %.4f; tangent against adjoint %.1e; %.0f s\n'], i, nQ, P.Q, P.a, P.its, P.ok, P.dL, P.dV, P.dFD, P.kappa, P.dual, P.sec);
    end
    if part >= 0, return; end
end
P = [];
for i = 1:nQ
    L = load(fullfile(pts, sprintf('pt_%02d.mat', i)));
    if ~L.P.ok, error('tr2:manifold', 'point %d (Q %.4f) does not give the sample', i, Qg(i)); end
    if isempty(P), P = L.P; else, P(end + 1) = L.P; end %#ok<AGROW>
end
cfg = df_cfg(); cfg.tS = 2011.5; cfg.Qin = QX; B = tr_base(cfg);
idx = find(B.low); xs = B.xs; zs = B.zs; s = B.s; cfg = B.cfg; yr = B.yr; Qws = B.Qws; %#ok<NASGU>
save('-v7', fullfile(out, 'tr2_manifold.mat'), 'QM', 'QF', 'target', 'QX', 'P', 'idx', 'xs', 'zs', 's', 'cfg', 'yr', 'Qws');
fprintf('manifold assembled: %d inflows from %.6f to %.6f, %d calibration runs, %.0f s of computing\n', nQ, QM, QF, sum([P.its]), sum([P.sec]));
end

function G = endG(Q, a)
%ENDG Sea water fraction of the mid-2001 sample for the inflow Q and the uniform relic amplitude a.
cfg = df_cfg(); cfg.tS = 2001.5; cfg.Qin = Q; B = tr_base(cfg);
C = vdt_march(B.s, B.op, tr_relic(B, a), B.dts, B.Qws); G = B.o' * C(:, end);
end
