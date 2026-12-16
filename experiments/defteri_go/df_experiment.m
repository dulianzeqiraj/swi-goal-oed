%DF_EXPERIMENT DEFTERI-GO numerical proof on a synthetic coastal section (generic; no site data).
%   Three hypotheses give the same chloride in the pumped water in mid-2001: relic seawater in a low-permeability
%   zone (HR), modern intrusion only (HM, lower freshwater inflow), and a mixture (HX). For each: the provenance
%   ledgers of salt and water (one backward sweep), their check with forward tag runs, the causal split of the
%   pumping effect (BINJAKU-T), and the observations that tell the hypotheses apart.
%   Run from any directory: octave --no-gui --eval "run('experiments/defteri_go/df_experiment.m')" (about 3 min).
here = fileparts(mfilename('fullpath')); if isempty(here), here = pwd; end
addpath(fullfile(here, 'lib'));                                   % variable-density step and BINJAKU-T
addpath(fullfile(here, '..', '..', 'chloride_fk', 'matlab'));     % fkcl_vd_init (grid and parameters)
out = fullfile(here, 'out'); if ~exist(out, 'dir'), mkdir(out); end
cfg = df_cfg(); yS = 2001.5;
cl = @(f) cfg.Clf + f * (cfg.Cls - cfg.Clf);
wellAt = @(M) M.well(abs(M.yr - yS) < 1e-6);
H = struct();
H.R = df_run(cfg, true); target = wellAt(H.R);
fprintf('HR: pumped water in %.1f: %.1f mg/L\n', yS, cl(target));
% HM: no relic water; freshwater inflow lowered until the same chloride is pumped in mid-2001
f = @(Q) wellAt(df_run(setfield(cfg, 'Qin', Q), false)) - target; %#ok<SFLD>
fc = fullfile(out, 'df_calib.mat');
if exist(fc, 'file'), K = load(fc); QM = K.QM; itM = K.itM; else, [QM, itM] = df_illinois(f, 0.6, 0.8, 1e-5); end
cM = cfg; cM.Qin = QM; H.M = df_run(cM, false);
fprintf('HM: Qin %.4f m2/d (%d runs): %.1f mg/L\n', QM, itM, cl(wellAt(H.M)));
% HX: half-way inflow and relic water of tuned salinity
cX = cfg; cX.Qin = QM + 0.15;
g = @(cr) wellAt(df_run(setfield(cX, 'crelic', cr), true)) - target; %#ok<SFLD>
if exist(fc, 'file'), crX = K.crX; itX = K.itX; else, [crX, itX] = df_illinois(g, 0.0, 1.0, 1e-5); end
save('-v7', fc, 'QM', 'itM', 'crX', 'itX');
cX.crelic = crX; H.X = df_run(cX, true);
fprintf('HX: Qin %.4f, relic fraction %.4f (%d runs): %.1f mg/L\n', cX.Qin, crX, itX, cl(wellAt(H.X)));
names = {'R', 'M', 'X'};
nS = find(abs(H.R.yr - yS) < 1e-6);
res = struct();
for k = 1:3
    M = H.(names{k}); o = M.op.w;
    tic; Lg = df_ledger(M.s, M.op, M.c0, M.C, M.dts, M.Qws, o, nS); tl = toc;
    low = false(M.op.N, 1); low(M.cfg.lowCells) = true;
    r.G = Lg.G; r.closure = Lg.closure; r.massErr = Lg.massErr; r.stepRes = Lg.stepRes; r.tLedger = tl;
    r.relicLow = sum(Lg.relicByCell(low)); r.relicWedge = sum(Lg.relicByCell(~low));
    r.seaByStep = Lg.seaByStep; r.waterInit = Lg.waterInit; r.waterTotal = Lg.waterTotal;
    r.waterSeaByStep = Lg.waterSeaByStep; r.waterInByStep = Lg.waterInByStep;
    r.relicByCell = Lg.relicByCell; r.seaByCell = Lg.seaByCell;
    yrs = M.yr(1:nS) - 0.125;
    r.saltMeanEntry = (sum(Lg.seaByStep .* yrs) + (r.relicLow + r.relicWedge) * cfg.onset) / Lg.G;   % onset for salt present at onset
    r.saltShareBeforeOnset = (r.relicLow + r.relicWedge) / Lg.G;
    wAfter = Lg.waterSeaByStep + Lg.waterInByStep;
    r.waterShareBeforeOnset = Lg.waterInit / Lg.waterTotal;
    r.waterMeanEntryAfter = sum(wAfter .* yrs) / sum(wAfter);
    r.saltMeanEntryAfter = sum(Lg.seaByStep .* yrs) / max(sum(Lg.seaByStep), eps);
    % causal split (BINJAKU-T): pumped minus natural trajectory from the same initial field
    CN = vdt_march(M.s, M.op, M.c0, M.dts(1:nS), zeros(1, nS));
    A = bt_sweep(M.s, M.op, M.c0, CN, M.c0, M.C(:, 1:nS), M.dts(1:nS), M.Qws(1:nS), struct('n', nS, 'o', o), struct('nq', 4));
    per = [1965 1975; 1975 1990; 1990 yS];
    r.effect = A.true; r.effectClosure = A.closure;
    r.effectByPeriod = arrayfun(@(j) sum(A.byStep(1 + find(M.yr(1:nS) - 0.25 >= per(j, 1) - 1e-9 & M.yr(1:nS) <= per(j, 2) + 1e-9))), 1:3);
    r.naturalG = o' * CN(:, nS);
    % forward tag runs (independent check) and their cost, for every hypothesis
    tic;
    tg = zeros(1, 5);
    tg(1) = df_tag(M.s, M.op, M.c0 .* low, M.C, M.dts, M.Qws, o, nS, 'none', true(1, nS));
    tg(2) = df_tag(M.s, M.op, M.c0 .* ~low, M.C, M.dts, M.Qws, o, nS, 'none', true(1, nS));
    for j = 1:3
        mask = M.yr(1:nS) - 0.25 >= per(j, 1) - 1e-9 & M.yr(1:nS) <= per(j, 2) + 1e-9;
        tg(2 + j) = df_tag(M.s, M.op, zeros(M.op.N, 1), M.C, M.dts, M.Qws, o, nS, 'sea', mask);
    end
    r.tTags = toc;
    r.tags = tg;
    r.ledgerTags = [r.relicLow, r.relicWedge, arrayfun(@(j) sum(Lg.seaByStep(M.yr(1:nS) - 0.25 >= per(j, 1) - 1e-9 & M.yr(1:nS) <= per(j, 2) + 1e-9)), 1:3)];
    r.tagErr = max(abs(r.tags - r.ledgerTags)) / Lg.G;
    r.series = M.well; r.yr = M.yr; r.Qin = M.cfg.Qin; r.crelic = M.cfg.crelic;
    r.cS = M.C(:, nS); r.c0 = M.c0; r.cn = M.cn; r.c2025 = M.C(:, abs(M.yr - 2025) < 1e-6);
    res.(names{k}) = r;
    fprintf(['H%s: G %.5f closure %.1e (mass %.1e, step res %.1e); relic(low) %.1f%%, wedge %.1f%%, sea after onset %.1f%%; ' ...
             'tags agree to %.1e; ledger %.2f s, 5 tags %.2f s; effect %.1f mg/L (closure %.1e) by period %s; ' ...
             'salt mean entry %.1f, water share before onset %.2f, water mean entry (after onset) %.1f, salt %.1f\n'], ...
        names{k}, Lg.G, Lg.closure, Lg.massErr, Lg.stepRes, 100 * r.relicLow / Lg.G, 100 * r.relicWedge / Lg.G, ...
        100 * sum(Lg.seaByStep) / Lg.G, r.tagErr, tl, r.tTags, (cfg.Cls - cfg.Clf) * r.effect, A.closure, ...
        mat2str(round(10 * (cfg.Cls - cfg.Clf) * r.effectByPeriod) / 10), r.saltMeanEntry, r.waterShareBeforeOnset, r.waterMeanEntryAfter, r.saltMeanEntryAfter);
end
s = H.R.s; xs = s.xc(s.ii)'; zs = s.zc(s.jj);
save('-v7', fullfile(out, 'df_results.mat'), 'res', 'cfg', 'cM', 'cX', 'xs', 'zs', 'nS', 'yS', 's');
