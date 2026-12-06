%TR_EXPERIMENT TRASHËGIMIA-GO numerical proof on the synthetic section of DEFTERI-GO (generic; no site data).
%   The prior of the onset field (the "inheritance": salt already in the aquifer when pumping began) acts on one
%   sample only through its footprint w = S^1 lam^1, one backward sweep of DEFTERI-GO. The experiment
%     1. maps the hypotheses (inflow Q, relic amplitude a) that give the same mid-2001 sample, with footprint
%        derivatives, relic share, caused share and the chloride record they imply;
%     2. checks how well G = G0 + w' (c0 - c00) predicts full variable-density runs for random relic fields;
%     3. shows the prior on the relic share that common field priors imply (Monte Carlo, no extra runs);
%     4. compares three priors on (Q, a): posterior of the caused share, with and without the 1985 record, and
%        the power-scaling sensitivity of each.
%   Run from the repository root: octave --no-gui --eval "run('experiments/trashegimia_go/tr_experiment.m')"
%   (about 10 min). Reuses DEFTERI-GO (experiments/defteri_go) and its calibration cache when present.
here = fileparts(mfilename('fullpath')); if isempty(here), here = pwd; end
dg = fullfile(here, '..', 'defteri_go');
addpath(here); addpath(dg); addpath(fullfile(dg, 'lib'));
addpath(fullfile(here, '..', '..', 'chloride_fk', 'matlab'));     % fkcl_vd_init
out = fullfile(here, 'out'); if ~exist(out, 'dir'), mkdir(out); end
cfg = df_cfg(); cfg.tS = 2001.5; tol = 1e-5;
dC = cfg.Cls - cfg.Clf; cl = @(f) cfg.Clf + f * dC;
T0 = tic;
% ---- the sample: relic hypothesis HR of DEFTERI-GO, mid-2001 --------------------------------------------------
BR = tr_base(cfg); c0R = BR.cn; c0R(BR.low) = max(c0R(BR.low), cfg.crelic);
MR = tr_march(BR, c0R); target = MR.G;
fprintf('sample (HR, mid-2001): G %.6f, %.1f mg/L\n', target, cl(target));
fc = fullfile(dg, 'out', 'df_calib.mat');
if exist(fc, 'file'), K = load(fc); QM = K.QM; else
    f = @(Q) tr_modern(cfg, Q) - target; QM = df_illinois(f, 0.6, 0.8, tol); end
QX = QM + 0.15;
fprintf('modern intrusion only gives the sample at Q = %.4f m2/d\n', QM);
% ---- 1. the manifold of hypotheses that give the sample ------------------------------------------------------
Qg = [QM, 0.78, QX, 1.0, 1.2, 1.4, 1.7, 2.0, 2.4, 2.8];
yr85 = find(abs(BR.yr - 1985) < 1e-6); yr75 = find(abs(BR.yr - 1975) < 1e-6); yr90 = find(abs(BR.yr - 1990) < 1e-6);
T = struct('Q', [], 'a', [], 'G', [], 'dGda', [], 'dGdaFoot', [], 'its', [], 'rho', [], 'wedge', [], 'after', [], ...
           'kappa', [], 'Gnat', [], 'c1975', [], 'c1985', [], 'c1990', []);
W = {}; hists = {}; a = 0;
for k = 1:numel(Qg)
    c = cfg; c.Qin = Qg(k); B = tr_base(c); e = double(B.low);
    [a, M, w, it, hist, ok] = tr_newton(B, e, target, a, tol);
    if ~ok, fprintf('Q %.4f: no relic amplitude in [0, 1] gives the sample; the family ends here\n', Qg(k)); break; end
    dF = w' * ((1 - B.cn) .* e);
    h = 0.02 * (1 - 2 * (a > 0.9));                           % true derivative (density feedback included)
    Mh = tr_march(B, tr_relic(B, a + h, e)); dT = (Mh.G - M.G) / h;
    CN = vdt_march(B.s, B.op, M.c0, B.dts, zeros(1, B.nT)); Gn = B.o' * CN(:, end);
    T.Q(end + 1) = Qg(k); T.a(end + 1) = a; T.G(end + 1) = M.G; T.dGda(end + 1) = dT; T.dGdaFoot(end + 1) = dF;
    T.its(end + 1) = it; T.rho(end + 1) = w' * (M.c0 - B.cn) / M.G; T.wedge(end + 1) = w' * B.cn / M.G;
    T.after(end + 1) = 1 - w' * M.c0 / M.G; T.Gnat(end + 1) = Gn; T.kappa(end + 1) = (M.G - Gn) / M.G;
    T.c1975(end + 1) = cl(M.well(yr75)); T.c1985(end + 1) = cl(M.well(yr85)); T.c1990(end + 1) = cl(M.well(yr90));
    W{end + 1} = w; hists{end + 1} = hist; %#ok<SAGROW>
    fprintf(['Q %.4f: a* %.4f (%d runs), G %.6f; dG/da footprint %.4f, true %.4f (ratio %.3f); relic share %.3f, ' ...
             'wedge %.3f, sea after onset %.4f; caused share %.3f; Cl 1975 %.0f, 1985 %.0f, 1990 %.0f mg/L\n'], ...
        Qg(k), a, it, M.G, dF, dT, dT / dF, T.rho(end), T.wedge(end), T.after(end), T.kappa(end), ...
        T.c1975(end), T.c1985(end), T.c1990(end));
    if Qg(k) == QX, BX = B; MX = M; wX = w; aX = a; histX = hist; end
end
fprintf('manifold: %.1f s\n', toc(T0));
% ---- footprint derivative versus Illinois regula falsi at QX -------------------------------------------------
eX = double(BX.low);
fI = @(aa) tr_march(BX, tr_relic(BX, aa, eX)).G - target;
tic; [aI, itI] = df_illinois(fI, 0.0, 1.0, tol); tI = toc;
tic; [aN, ~, ~, itN] = tr_newton(BX, eX, target, 0.5, tol); tN = toc;
fprintf('calibration at QX from the same start: footprint-secant %d runs (%.1f s, a %.5f), Illinois %d runs (%.1f s, a %.5f)\n', ...
    itN, tN, aN, itI + 2, tI, aI);
% footprint of the 1985 sample at QX: the record looks at the onset field from another direction
L85 = df_ledger(BX.s, BX.op, MX.c0, MX.C, BX.dts, BX.Qws, BX.o, yr85);
w85 = (BX.op.store / BX.dts(1)) .* L85.Lam(:, 1);
u01 = wX .* (1 - BX.cn) .* BX.low; u85 = w85 .* (1 - BX.cn) .* BX.low;
cosw = (u01' * u85) / (norm(u01) * norm(u85));
fprintf('footprints in the low-K zone: 2001 sum %.4f, 1985 sum %.4f, cosine %.3f\n', sum(u01), sum(u85), cosw);
% ---- 2. random relic fields at QX: full runs versus the footprint ------------------------------------------
randn('state', 42); rand('state', 42); %#ok<RAND>
ells = [200 1000]; nV = 6; V = struct('ell', [], 'amp', [], 'R', [], 'Gfull', [], 'Gpred', []);
for j = 1:2
    [E, idx] = tr_grf(BX, ells(j), 8, nV);
    for i = 1:nV
        amp = 0.4 * rand; c0 = BX.cn; c0(idx) = BX.cn(idx) + amp * (1 - BX.cn(idx)) .* E(:, i);
        Mi = tr_march(BX, c0);
        V.ell(end + 1) = ells(j); V.amp(end + 1) = amp; V.R(end + 1) = wX' * (c0 - BX.cn);
        V.Gfull(end + 1) = Mi.G; V.Gpred(end + 1) = MX.G + wX' * (c0 - MX.c0);
    end
end
gam = median(T.dGda ./ T.dGdaFoot);                       % density feedback factor along the family
V.Gcorr = MX.G + gam * (V.Gpred - MX.G);
eL = abs(V.Gpred - V.Gfull) ./ abs(V.Gfull - MX.G); eC = abs(V.Gcorr - V.Gfull) ./ abs(V.Gfull - MX.G);
fprintf(['random relic fields (%d): change of the sample %.0f to %.0f mg/L; footprint prediction error %.1f %% median ' ...
         '(max %.1f %%), %.1f mg/L max; with the family feedback factor %.3f: %.1f %% median (max %.1f %%), %.1f mg/L max\n'], ...
    numel(V.R), dC * min(V.Gfull - MX.G), dC * max(V.Gfull - MX.G), 100 * median(eL), 100 * max(eL), ...
    dC * max(abs(V.Gpred - V.Gfull)), gam, 100 * median(eC), 100 * max(eC), dC * max(abs(V.Gcorr - V.Gfull)));
% ---- 3. the prior on the relic share that field priors imply (no extra runs) ---------------------------------
nMC = 20000; idx = find(BX.low); dl = wX(idx) .* (1 - BX.cn(idx));
amp = 0.4 * rand(1, nMC);
Rmc.flat = amp * sum(dl);                                      % uniform shape, uniform amplitude
[E1, ~] = tr_grf(BX, 200, 8, nMC); Rmc.short = amp .* (dl' * E1); clear E1
[E2, ~] = tr_grf(BX, 1000, 8, nMC); Rmc.long = amp .* (dl' * E2); clear E2
nm = {'flat', 'short', 'long'};
for j = 1:3
    r = Rmc.(nm{j}) / target;
    fprintf('field prior %-5s: relic share mean %.3f, 5-95 %% [%.3f %.3f], P(share > 1, impossible) %.3f, P(share > 0.5) %.3f\n', ...
        nm{j}, mean(r), quantile(r, 0.05), quantile(r, 0.95), mean(r > 1), mean(r > 0.5));
end
% ---- 4. posteriors along the manifold ---------------------------------------------------------------------------
th = log(20) / 0.5; sigG = 0.02 * target;
PR = struct();
PR(1).name = 'P1 PC prior on a'; PR(1).pQ = @(Q) ones(size(Q)); PR(1).pa = @(x) th * exp(-th * x) / (1 - exp(-th));
PR(2).name = 'P2 flat'; PR(2).pQ = @(Q) ones(size(Q)); PR(2).pa = @(x) ones(size(x));
PR(3).name = 'P3 lognormal on Q'; PR(3).pQ = @(Q) exp(-0.5 * ((log(Q) - log(1.6)) / 0.2) .^ 2) ./ Q; PR(3).pa = @(x) ones(size(x));
rec.obs = pchip(T.Q, T.c1985, QX); rec.sd = 0.1 * rec.obs;
truth.kappa = pchip(T.Q, T.kappa, QX); truth.rho = pchip(T.Q, T.rho, QX);
fprintf('truth for the record (QX): caused share %.3f, relic share %.3f, Cl 1985 %.0f mg/L (record sd %.0f)\n', ...
    truth.kappa, truth.rho, rec.obs, rec.sd);
Post = cell(3, 2); lbl = {'sample only', '+ 1985'};
for j = 1:3
    for r = 1:2
        if r == 1, P = tr_posterior(T, PR(j), sigG); else, P = tr_posterior(T, PR(j), sigG, rec); end
        Post{j, r} = P;
        fprintf('%-18s %-12s caused share %.3f (sd %.3f, 5-95 %% [%.3f %.3f]), relic share %.3f; power-scaling dE/dalpha %+.3f (%.2f sd)\n', ...
            PR(j).name, lbl{r}, P.mk, P.sk, P.k05, P.k95, P.mr, P.sens, P.sens / max(P.sk, eps));
    end
end
xs = BX.xs; zs = BX.zs; s = BX.s; tTotal = toc(T0);
fprintf('total %.1f min\n', tTotal / 60);
PRn = {PR.name};
save('-v7', fullfile(out, 'tr_results.mat'), 'T', 'W', 'hists', 'wX', 'w85', 'u01', 'u85', 'cosw', 'V', 'gam', 'Rmc', ...
     'Post', 'PRn', 'rec', 'truth', 'target', 'QM', 'QX', 'aX', 'histX', 'itN', 'itI', 'tN', 'tI', 'xs', 'zs', 's', ...
     'cfg', 'sigG', 'th', 'tTotal', 'BX');

