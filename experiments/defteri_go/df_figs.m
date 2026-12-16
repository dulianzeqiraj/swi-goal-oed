function df_figs(which)
%DF_FIGS Figures of the DEFTERI-GO numerical proof (synthetic coastal section, no site data) from out/df_results.mat.
%   GNU Octave without a display: octave --no-gui --eval "df_figs"
%   PNG (300 dpi) and PDF, 16 cm wide, in out/figs. Every number drawn is printed to out/figs/log_df.txt.
%   The drawing helpers (palette, newFigure, finishAxes, drawLegend, colorbarH, saveFigure, fs) are those of
%   certain-coast/figures/run_all_figures.m (same author, Apache License 2.0).
if nargin < 1, which = 1:5; end
here = fileparts(mfilename('fullpath'));
out = fullfile(here, 'out', 'figs'); if ~exist(out, 'dir'), mkdir(out); end
if exist('OCTAVE_VERSION', 'builtin') ~= 0
    warning('off', 'Octave:print:figure-too-large');
    if any(strcmp(available_graphics_toolkits(), 'qt')), graphics_toolkit('qt'); end
end
lg = fopen(fullfile(out, 'log_df.txt'), ifelse(isequal(which, 1:5), 'w', 'a'));
R = load(fullfile(here, 'out', 'df_results.mat'));
R.Cl = @(c) R.cfg.Clf + c * (R.cfg.Cls - R.cfg.Clf);
R.dC = R.cfg.Cls - R.cfg.Clf;
R.names = {'R', 'M', 'X'};
R.lab = {'HR: relic seawater in the low-K zone', 'HM: modern intrusion only', 'HX: relic and modern'};
R.short = {'HR', 'HM', 'HX'};
figs = {'df_fig1_fields', @figFields; 'df_fig2_series', @figSeries; 'df_fig3_footprint', @figFootprint; ...
        'df_fig4_cause', @figCause; 'df_fig5_verify', @figVerify};
for k = which(:)'
    try
        figs{k, 2}(R, out, figs{k, 1}, lg);
    catch err
        say(lg, 'SKIPPED %s: %s\n', figs{k, 1}, err.message);
        close all;
    end
end
fclose(lg);
end

% ---------------------------------------------------------------------------------------------------- figures
function col = hypColor(pal, k)
c = {pal.blue, pal.orange, pal.aqua}; col = c{k};
end

function drawBoxes(ax, cfg, pal)
lw = cfg.low / 1; wb = cfg.well;
plot(ax, [lw(1) lw(2) lw(2) lw(1) lw(1)] / 1000, [lw(3) lw(3) lw(4) lw(4) lw(3)], '--', 'Color', pal.ink, 'LineWidth', 0.8);
patch(ax, [wb(1) wb(2) wb(2) wb(1)] / 1000, [wb(3) wb(3) wb(4) wb(4)], 0.7 + 0.3 * pal.red, 'EdgeColor', pal.red, ...
      'LineWidth', 1.0);
end

function figFields(R, out, nm, lg)
% Chloride at mid-2001 under the three hypotheses (same pumped chloride), and where they differ most.
s = R.s; pal = palette(); cfg = R.cfg;
lev = [0 50 250 1000 2500 5000 10000 15000 19400];
cmap = sequential(pal, numel(lev) - 1);
fig = newFigure(16, 16.2);
F = cell(1, 3);
for k = 1:3, F{k} = R.Cl(R.res.(R.names{k}).cS); end
D = max(max(abs(F{1} - F{2}), abs(F{1} - F{3})), abs(F{2} - F{3}));
[dmax, iBest] = max(D);
fields = [F, {D}];
ttl = [cellfun(@(l) [l ', mid-2001'], R.lab, 'UniformOutput', false), {'largest difference between the hypotheses, mid-2001'}];
for p = 1:4
    ax = newAxes(fig, [1.6, 11.55 - (p - 1) * 3.2, 13.9, 2.55]);
    drawField(ax, s, fields{p}, lev, cmap);
    drawBoxes(ax, cfg, pal);
    if p == 4
        plot(ax, R.xs(iBest) / 1000, R.zs(iBest), 'p', 'MarkerSize', 11, 'MarkerFaceColor', pal.orange, ...
             'MarkerEdgeColor', pal.ink, 'LineWidth', 0.6);
    end
    finishAxes(ax, ifelse(p == 4, 'Distance from the shore (km)', ''), 'Depth (m)', true);
    set(ax, 'XLim', [0 s.xe(end) / 1000], 'YLim', [0 s.ze(end)], 'YDir', 'reverse', 'YTick', [0 40 80]);
    if p < 4, set(ax, 'XTickLabel', {}); end
    text(ax, s.xe(end) / 1000 - 0.08, s.ze(end) - 4, ttl{p}, 'HorizontalAlignment', 'right', ...
        'VerticalAlignment', 'bottom', 'FontSize', fs(8.5), 'Color', pal.ink, 'BackgroundColor', 'w', 'Margin', 1);
    panelLabel(ax, char('a' + p - 1), 1.3);
end
colorbarH(fig, [5.0, 14.75, 9.5, 0.3], cmap, 1:numel(lev), 1:numel(lev), 'Cl (mg/L)');
set(gca, 'XTickLabel', arrayfun(@(v) sprintf('%g', v), lev, 'UniformOutput', false));
drawLegend(fig, [1.5 0.05 14 0.45], {legendItem('line', 'low-permeability zone', pal.ink, '--', 0.8), ...
    legendItem('patch', 'well screens', 0.7 + 0.3 * pal.red, '', 0, pal.red), ...
    legendItem('marker', 'most discriminating sampling point', pal.orange, 'p', 9, pal.ink)}, 1, [4.4 3.4 6]);
for k = 1:3
    r = R.res.(R.names{k});
    say(lg, '%s: %s pumped water mid-2001 %.1f mg/L; Qin %.4f m2/d; relic fraction %.4f; field max %.0f mg/L\n', ...
        nm, R.short{k}, R.Cl(r.series(R.nS)), r.Qin, r.crelic, max(F{k}));
end
say(lg, '%s: largest pairwise difference %.0f mg/L at x = %.0f m, z = %.0f m (HR %.0f, HM %.0f, HX %.0f)\n', nm, ...
    dmax, R.xs(iBest), R.zs(iBest), F{1}(iBest), F{2}(iBest), F{3}(iBest));
saveFigure(fig, out, nm, lg);
end

function figSeries(R, out, nm, lg)
% Pumping schedule and the chloride of the pumped water, 1965-2030, under the three hypotheses.
pal = palette(); cfg = R.cfg;
fig = newFigure(16, 11.0);
ax = newAxes(fig, [2.0, 7.9, 13.6, 2.2]);
sc = [cfg.sched; cfg.t1, cfg.sched(end, 2)];
stairs(ax, sc(:, 1), sc(:, 2), '-', 'Color', pal.ink2, 'LineWidth', 1.2);
set(ax, 'XLim', [1963 2031], 'YLim', [0 2], 'XTickLabel', {}); grid(ax, 'on');
finishAxes(ax, '', 'Q_w (m^2/d)', false); panelLabel(ax, 'a', 1.7);
ax = newAxes(fig, [2.0, 1.4, 13.6, 5.9]);
ymax = 0;
for k = 1:3
    r = R.res.(R.names{k});
    y = R.Cl(r.series);
    plot(ax, r.yr, y, '-', 'Color', hypColor(pal, k), 'LineWidth', 1.6);
    ymax = max(ymax, max(y));
    say(lg, '%s: %s pumped Cl 1975 %.0f, 1990 %.0f, 2001.5 %.0f, 2010 %.0f, 2020 %.0f, 2030 %.0f mg/L\n', nm, R.short{k}, ...
        y(abs(r.yr - 1975) < 1e-6), y(abs(r.yr - 1990) < 1e-6), y(R.nS), y(abs(r.yr - 2010) < 1e-6), ...
        y(abs(r.yr - 2020) < 1e-6), y(end));
end
yl = [0, 500 * ceil(1.08 * ymax / 500)];
plot(ax, R.yS * [1 1], yl, ':', 'Color', pal.muted, 'LineWidth', 1.0);
y0 = R.Cl(R.res.R.series(R.nS));
plot(ax, R.yS, y0, 'o', 'MarkerSize', 7, 'MarkerFaceColor', 'w', 'MarkerEdgeColor', pal.ink, 'LineWidth', 1.0);
text(ax, R.yS - 0.6, yl(2) * 0.97, 'the one sample: same chloride, same ionic ratios', 'FontSize', fs(8), ...
     'Color', pal.ink2, 'VerticalAlignment', 'top', 'HorizontalAlignment', 'right');
set(ax, 'XLim', [1963 2031], 'YLim', yl); grid(ax, 'on');
finishAxes(ax, 'Year', 'Cl of the pumped water (mg/L)', false); panelLabel(ax, 'b', 1.7);
drawLegend(fig, [1.8 10.35 14 0.5], {legendItem('line', R.short{1}, hypColor(pal, 1), '-', 1.6), ...
    legendItem('line', R.short{2}, hypColor(pal, 2), '-', 1.6), legendItem('line', R.short{3}, hypColor(pal, 3), '-', 1.6), ...
    legendItem('line', 'pumping', pal.ink2, '-', 1.2)}, 1, [2.6 2.6 2.6 3]);
saveFigure(fig, out, nm, lg);
end

function figFootprint(R, out, nm, lg)
% Where the salt of the mid-2001 pumped water sat at the onset of pumping (1965), and the salt ledger.
s = R.s; pal = palette(); cfg = R.cfg;
lev = [1e-4 3e-4 1e-3 3e-3 1e-2 3e-2 1e-1 Inf];
cmap = sequential(pal, numel(lev) - 1);
fig = newFigure(16, 17.6);
for k = 1:3
    r = R.res.(R.names{k});
    ax = newAxes(fig, [1.6, 13.1 - (k - 1) * 3.2, 13.9, 2.55]);
    drawField(ax, s, r.relicByCell / r.G, lev, cmap);
    drawBoxes(ax, cfg, pal);
    finishAxes(ax, ifelse(k == 3, 'Distance from the shore (km)', ''), 'Depth (m)', true);
    set(ax, 'XLim', [0 s.xe(end) / 1000], 'YLim', [0 s.ze(end)], 'YDir', 'reverse', 'YTick', [0 40 80]);
    if k < 3, set(ax, 'XTickLabel', {}); end
    text(ax, s.xe(end) / 1000 - 0.08, s.ze(end) - 4, [R.lab{k} ': where the salt sat in 1965'], ...
        'HorizontalAlignment', 'right', 'VerticalAlignment', 'bottom', 'FontSize', fs(8.5), 'Color', pal.ink, ...
        'BackgroundColor', 'w', 'Margin', 1);
    panelLabel(ax, char('a' + k - 1), 1.3);
    [m, im] = max(r.relicByCell); xin = R.xs(r.relicByCell > 1e-4 * r.G);
    say(lg, '%s: %s footprint: largest cell %.4f of the salt at x = %.0f m, z = %.0f m; cells above 1e-4: %d, x %.0f-%.0f m\n', ...
        nm, R.short{k}, m / r.G, R.xs(im), R.zs(im), numel(xin), min(xin), max(xin));
end
colorbarH(fig, [5.6, 16.15, 9.0, 0.3], cmap, 1:numel(lev), 1:numel(lev) - 1, 'Share of the salt per cell');
set(gca, 'XTickLabel', {'10^{-4}', '3·10^{-4}', '10^{-3}', '3·10^{-3}', '10^{-2}', '3·10^{-2}', '10^{-1}'});
ax = newAxes(fig, [2.0, 1.25, 13.6, 2.6]);
cS = {pal.ink2, pal.barGray, pal.lightBlue, pal.blue, pal.darkBlue};
nS = {'in the low-K zone in 1965', 'elsewhere in the aquifer in 1965', 'sea face 1965-75', 'sea face 1975-90', ...
      'sea face 1990-2001'};
for k = 1:3
    r = R.res.(R.names{k}); yk = 4 - k; v = r.ledgerTags / r.G; x0 = 0;
    for j = 1:numel(v)
        if v(j) <= 0, continue; end
        patch(ax, 100 * [x0 x0 + v(j) x0 + v(j) x0], yk + 0.32 * [-1 -1 1 1], cS{j}, 'EdgeColor', 'w', 'LineWidth', 1);
        if v(j) > 0.07
            tc = ifelse(sum(cS{j}) < 1.4, [1 1 1], pal.ink);
            text(ax, 100 * (x0 + v(j) / 2), yk, sprintf('%.0f%%', 100 * v(j)), 'HorizontalAlignment', 'center', ...
                 'VerticalAlignment', 'middle', 'FontSize', fs(8), 'Color', tc);
        end
        x0 = x0 + v(j);
    end
    say(lg, '%s: %s salt ledger (%%):', nm, R.short{k}); say(lg, ' %.3f', 100 * v); say(lg, ' | rest %.1e\n', 1 - sum(v));
    say(lg, '%s: %s water ledger: present in 1965 %.4f, sea face %.5f, inland %.5f (total %.12f)\n', nm, R.short{k}, ...
        r.waterInit / r.waterTotal, sum(r.waterSeaByStep) / r.waterTotal, sum(r.waterInByStep) / r.waterTotal, r.waterTotal);
end
set(ax, 'XLim', [0 100], 'YLim', [0.5 3.5], 'YTick', 1:3, 'YTickLabel', fliplr(R.short));
finishAxes(ax, 'Share of the salt in the pumped water, mid-2001 (%)', '', false);
panelLabel(ax, 'd', 1.5);
drawLegend(fig, [1.8 4.5 14.2 0.9], cellfun(@(n, c) legendItem('patch', n, c, '', 0), nS, cS, ...
    'UniformOutput', false), 2, [5.9 4.2 4.1]);
saveFigure(fig, out, nm, lg);
end

function figCause(R, out, nm, lg)
% (a) The chloride of the sample: what the aquifer would hold without pumping and what the pumping caused;
% (b) by period: salt that entered the aquifer (provenance) against the effect of the pumping (causation).
pal = palette();
fig = newFigure(16, 7.8);
ax = newAxes(fig, [1.9, 1.4, 5.6, 4.9]);
for k = 1:3
    r = R.res.(R.names{k});
    nat = R.Cl(r.naturalG); eff = R.dC * r.effect;
    patch(ax, k + 0.32 * [-1 1 1 -1], [0 0 nat nat], pal.barGray, 'EdgeColor', 'w');
    patch(ax, k + 0.32 * [-1 1 1 -1], nat + [0 0 eff eff], hypColor(pal, k), 'EdgeColor', 'w');
    text(ax, k, nat + eff + 40, sprintf('%.0f%%', 100 * eff / (nat + eff)), 'HorizontalAlignment', 'center', ...
         'VerticalAlignment', 'bottom', 'FontSize', fs(8), 'Color', pal.ink);
    say(lg, '%s: %s sample %.1f mg/L = without pumping %.1f + caused by pumping %.1f (%.1f %%; closure %.1e)\n', ...
        nm, R.short{k}, nat + eff, nat, eff, 100 * eff / (nat + eff), r.effectClosure);
end
set(ax, 'XLim', [0.4 3.6], 'XTick', 1:3, 'XTickLabel', R.short, 'YLim', [0 2000]); grid(ax, 'on');
finishAxes(ax, '', 'Cl in the sample (mg/L)', false); panelLabel(ax, 'a', 1.7);
ax = newAxes(fig, [9.7, 1.4, 6.0, 4.9]);
per = {'1965-75', '1975-90', '1990-2001'}; W = 0.12;
for k = 1:3
    r = R.res.(R.names{k});
    prov = R.dC * r.ledgerTags(3:5); caus = R.dC * r.effectByPeriod;
    for j = 1:3
        xc = j + (k - 2) * 2.3 * W;
        patch(ax, xc - W + W * [0 1 1 0], [0 0 prov(j) prov(j)], hypColor(pal, k), 'EdgeColor', hypColor(pal, k));
        patch(ax, xc + W * [0 1 1 0], [0 0 caus(j) caus(j)], 'w', 'EdgeColor', hypColor(pal, k), 'LineWidth', 1.0);
    end
    say(lg, '%s: %s salt entered by period %s mg/L; effect of the pumping of the period %s mg/L\n', nm, R.short{k}, ...
        mat2str(round(10 * prov) / 10), mat2str(round(10 * caus) / 10));
end
set(ax, 'XLim', [0.5 3.5], 'XTick', 1:3, 'XTickLabel', per); grid(ax, 'on');
finishAxes(ax, 'Period of pumping or entry', 'mg/L of the sample', false); panelLabel(ax, 'b', 1.6);
drawLegend(fig, [1.6 6.85 14.4 0.85], {legendItem('patch', 'without pumping', pal.barGray, '', 0), ...
    legendItem('patch', R.short{1}, hypColor(pal, 1), '', 0), legendItem('patch', R.short{2}, hypColor(pal, 2), '', 0), ...
    legendItem('patch', R.short{3}, hypColor(pal, 3), '', 0), ...
    legendItem('patch', 'filled: salt that entered in the period', pal.ink2, '', 0), ...
    legendItem('patch', 'open: effect of the pumping of the period', 'w', '', 0, pal.ink2)}, 2, [3.4 1.6 1.6 7.6]);
saveFigure(fig, out, nm, lg);
end

function figVerify(R, out, nm, lg)
% (a) The ledger against independent forward tag runs; (b) cost of one sweep against one run per tag.
pal = palette();
fig = newFigure(16, 7.2);
ax = newAxes(fig, [1.8, 1.4, 5.6, 4.8]);
mk = {'o', 's', 'd'}; lo = Inf; hi = 0;
for k = 1:3
    r = R.res.(R.names{k});
    a = R.dC * r.ledgerTags; b = R.dC * r.tags; ok = a > 1e-3;
    plot(ax, b(ok), a(ok), mk{k}, 'MarkerSize', 6, 'MarkerFaceColor', hypColor(pal, k), 'MarkerEdgeColor', 'w');
    lo = min([lo, a(ok), b(ok)]); hi = max([hi, a(ok), b(ok)]);
    say(lg, '%s: %s ledger %s; tags %s mg/L; max rel. diff %.1e; closure %.1e; mass %.1e; step residual %.1e\n', nm, ...
        R.short{k}, mat2str(round(100 * a) / 100), mat2str(round(100 * b) / 100), r.tagErr, r.closure, r.massErr, r.stepRes);
end
lim = 10 .^ [floor(log10(lo)), ceil(log10(hi))];
plot(ax, lim, lim, '-', 'Color', pal.muted, 'LineWidth', 0.8);
set(ax, 'XScale', 'log', 'YScale', 'log', 'XLim', lim, 'YLim', lim); grid(ax, 'on');
set(ax, 'XMinorGrid', 'off', 'YMinorGrid', 'off', 'XMinorTick', 'off', 'YMinorTick', 'off');
finishAxes(ax, 'Forward tag run (mg/L)', 'DEFTERI-GO ledger (mg/L)', false); panelLabel(ax, 'a', 1.6);
ax = newAxes(fig, [9.6, 1.4, 6.1, 4.8]);
for k = 1:3
    r = R.res.(R.names{k});
    patch(ax, k - 0.3 + [0 0.28 0.28 0], [0 0 r.tLedger r.tLedger], pal.blue, 'EdgeColor', 'w');
    patch(ax, k + 0.02 + [0 0.28 0.28 0], [0 0 r.tTags r.tTags], pal.barGray, 'EdgeColor', 'w');
    say(lg, '%s: %s time: ledger (one sweep, all cells, gateways and steps) %.2f s; five tag runs %.2f s\n', nm, ...
        R.short{k}, r.tLedger, r.tTags);
end
set(ax, 'XLim', [0.5 3.5], 'XTick', 1:3, 'XTickLabel', R.short); grid(ax, 'on');
finishAxes(ax, '', 'Wall-clock time (s)', false); panelLabel(ax, 'b', 1.6);
drawLegend(fig, [1.9 6.5 5.5 0.45], {legendItem('marker', R.short{1}, hypColor(pal, 1), 'o', 6, 'w'), ...
    legendItem('marker', R.short{2}, hypColor(pal, 2), 's', 6, 'w'), legendItem('marker', R.short{3}, hypColor(pal, 3), 'd', 6, 'w')}, ...
    1, [1.8 1.8 1.8]);
drawLegend(fig, [9.2 6.5 6.6 0.45], {legendItem('patch', 'one backward sweep', pal.blue, '', 0), ...
    legendItem('patch', 'five tag runs', pal.barGray, '', 0)}, 1, [4.0 2.6]);
saveFigure(fig, out, nm, lg);
end

% ---------------------------------------------------------------------------------------------------- helpers
function F = toGrid(s, v)
F = NaN(s.nz, s.nx); F(s.act) = v;
end

function drawField(ax, s, v, lev, cmap)
F = toGrid(s, v);
k = binIndex(F, [lev(1:end - 1), Inf]);
RGB = ones(s.nz, s.nx, 3);
for c = 1:3
    ch = ones(s.nz, s.nx); ok = ~isnan(k); tmp = cmap(:, c); ch(ok) = tmp(k(ok)); RGB(:, :, c) = ch;
end
image(ax, s.xc / 1000, s.zc, RGB);
end

function tk = niceTicks(lo, hi)
% At most five round ticks covering [LO, HI] (with zero inside).
r = max(hi - lo, eps); st = 10 ^ floor(log10(r / 3));
for f = [1 2 2.5 5 10]
    if r / (f * st) <= 4, break; end
end
st = f * st;
tk = (floor(lo / st) * st):st:(ceil(hi / st) * st);
if numel(tk) < 2, tk = [tk(1) - st, tk(1)]; end
end

function v = ifelse(c, a, b)
if c, v = a; else, v = b; end
end

function pal = palette()
pal.blue = [42 120 214] / 255; pal.lightBlue = [134 182 239] / 255; pal.darkBlue = [24 79 149] / 255;
pal.orange = [235 104 52] / 255; pal.aqua = [27 175 122] / 255; pal.red = [208 59 59] / 255;
pal.ink = [11 11 11] / 255; pal.ink2 = [82 81 78] / 255; pal.muted = [137 135 129] / 255;
pal.refGray = [178 177 170] / 255; pal.barGray = [195 194 183] / 255; pal.grid = [225 224 217] / 255;
pal.alarmTint = [254 236 196] / 255;
pal.ramp = [205 226 251; 183 211 246; 158 197 244; 134 182 239; 109 167 236; 85 152 231; 57 135 229; ...
            42 120 214; 37 106 191; 28 92 171; 24 79 149; 16 66 129; 13 54 107] / 255;
end

function cmap = sequential(pal, n)
cmap = interp1(linspace(0, 1, size(pal.ramp, 1)).', pal.ramp, linspace(0, 1, n).');
end

function fig = newFigure(w, h)
fig = figure('Visible', 'off', 'Color', 'w', 'Units', 'centimeters', 'Position', [2 2 w h], ...
             'PaperUnits', 'centimeters', 'PaperSize', [w h], 'PaperPosition', [0 0 w h], ...
             'PaperPositionMode', 'manual', 'InvertHardcopy', 'off', ...
             'DefaultAxesFontName', 'Helvetica', 'DefaultAxesFontSize', fs(9), ...
             'DefaultTextFontName', 'Helvetica', 'DefaultTextFontSize', fs(9), ...
             'DefaultAxesLineWidth', 0.5, 'DefaultLineLineWidth', 1.0, 'DefaultAxesTickDir', 'out', ...
             'DefaultAxesXColor', [0.15 0.15 0.15], 'DefaultAxesYColor', [0.15 0.15 0.15], ...
             'DefaultTextColor', [0.1 0.1 0.1]);
end

function ax = newAxes(fig, pos)
ax = axes('Parent', fig, 'Units', 'centimeters', 'Position', pos);
hold(ax, 'on');
end

function finishAxes(ax, xl, yl, isMap)
pal = palette();
set(ax, 'FontName', 'Helvetica', 'FontSize', fs(9), 'TickDir', 'out', 'LineWidth', 0.5, ...
    'XColor', [0.15 0.15 0.15], 'YColor', [0.15 0.15 0.15], 'Color', 'w', 'GridColor', pal.grid, ...
    'GridAlpha', 1, 'GridLineStyle', '-', 'TickLength', [0.012 0.012]);
if isMap, set(ax, 'Box', 'on', 'Layer', 'top'); else, set(ax, 'Box', 'off', 'Layer', 'bottom'); end
if ~isempty(xl), xlabel(ax, xl, 'FontName', 'Helvetica', 'FontSize', fs(10), 'Color', [0.1 0.1 0.1]); end
if ~isempty(yl), ylabel(ax, yl, 'FontName', 'Helvetica', 'FontSize', fs(10), 'Color', [0.1 0.1 0.1]); end
end

function panelLabel(ax, s, offsetCm)
pos = get(ax, 'Position');
text('Parent', ax, 'Units', 'normalized', 'Position', [-offsetCm / pos(3), 1 + 0.1 / pos(4), 0], 'String', s, ...
     'FontName', 'Helvetica', 'FontSize', fs(10), 'FontWeight', 'bold', 'HorizontalAlignment', 'left', ...
     'VerticalAlignment', 'bottom', 'Clipping', 'off');
end

function it = legendItem(kind, label, color, style, width, edge)
if nargin < 6, edge = 'none'; end
it = struct('kind', kind, 'label', label, 'color', color, 'style', style, 'width', width);
it.edge = edge;
end

function drawLegend(fig, pos, items, nRows, colWidths)
ax = axes('Parent', fig, 'Units', 'centimeters', 'Position', pos);
hold(ax, 'on');
x0s = [0, cumsum(colWidths)];
rowH = pos(4) / nRows;
for k = 1:numel(items)
    it = items{k};
    col = floor((k - 1) / nRows) + 1; row = mod(k - 1, nRows) + 1;
    x0 = x0s(col); y0 = pos(4) - (row - 0.5) * rowH;
    switch it.kind
        case 'line'
            plot(ax, x0 + [0.05 0.75], [y0 y0], 'Color', it.color, 'LineStyle', it.style, 'LineWidth', it.width);
        case 'marker'
            plot(ax, x0 + 0.4, y0, 'LineStyle', 'none', 'Marker', it.style, 'MarkerSize', it.width, ...
                 'MarkerFaceColor', it.color, 'MarkerEdgeColor', it.edge, 'LineWidth', 0.9);
        case 'patch'
            patch('Parent', ax, 'XData', x0 + [0.1 0.7 0.7 0.1], 'YData', y0 + 0.12 * [-1 -1 1 1], ...
                  'FaceColor', it.color, 'EdgeColor', it.edge);
    end
    text(x0 + 0.9, y0, it.label, 'Parent', ax, 'FontName', 'Helvetica', 'FontSize', fs(8), ...
         'HorizontalAlignment', 'left', 'VerticalAlignment', 'middle', 'Clipping', 'off');
end
set(ax, 'XLim', [0 pos(3)], 'YLim', [0 pos(4)], 'Visible', 'off');
end

function colorbarH(fig, pos, cmap, lev, ticks, label)
ax = axes('Parent', fig, 'Units', 'centimeters', 'Position', pos);
hold(ax, 'on');
for k = 1:numel(lev) - 1
    patch('Parent', ax, 'XData', [lev(k) lev(k + 1) lev(k + 1) lev(k)], 'YData', [0 0 1 1], ...
          'FaceColor', cmap(k, :), 'EdgeColor', 'none');
end
set(ax, 'XLim', lev([1 end]), 'YLim', [0 1], 'XTick', ticks, 'YTick', [], 'XAxisLocation', 'top', ...
    'Box', 'on', 'Layer', 'top', 'TickDir', 'out', 'FontName', 'Helvetica', 'FontSize', fs(8), 'LineWidth', 0.5, ...
    'XColor', [0.15 0.15 0.15], 'YColor', [0.15 0.15 0.15], 'TickLength', [0.03 0.03]);
text('Parent', ax, 'Units', 'normalized', 'Position', [-0.03, 0.5, 0], 'String', label, 'FontName', 'Helvetica', ...
     'FontSize', fs(9), 'HorizontalAlignment', 'right', 'VerticalAlignment', 'middle', 'Clipping', 'off');
end

function saveFigure(fig, out, name, lg)
png = fullfile(out, [name, '.png']); pdf = fullfile(out, [name, '.pdf']);
print(fig, '-dpng', '-r300', png);
print(fig, '-dpdf', '-painters', pdf);
if exist('OCTAVE_VERSION', 'builtin') ~= 0
    system(sprintf('mogrify -units PixelsPerInch -density 300 "%s" 2>/dev/null', png));
end
say(lg, 'saved %s\n', png);
close(fig);
end

function say(lg, varargin)
fprintf(1, varargin{:});
if lg > 0, fprintf(lg, varargin{:}); end
end

function v = fs(n)
v = 1.08 * n;
end

function k = binIndex(x, edges)
% Bin of every element of X between consecutive EDGES (NaN outside), as discretize (missing in GNU Octave).
k = NaN(size(x));
for j = 1:numel(edges) - 1
    k(x >= edges(j) & x < edges(j + 1)) = j;
end
end
