function tr_figs(which, lang)
%TR_FIGS Figures of the TRASHËGIMIA-GO numerical proof (synthetic coastal section, no site data) from
%   out/tr_results.mat. GNU Octave without a display: xvfb-run -a octave --no-gui --eval "tr_figs"
%   PNG (300 dpi) and PDF, 16 cm wide, in out/figs. Every number drawn is printed to out/figs/log_tr.txt.
%   The drawing helpers are those of experiments/defteri_go/df_figs.m (same author).
%   tr_figs(1:3, 'sq') draws the same figures with Albanian labels in out/figs_sq (no log file).
if nargin < 1, which = 1:3; end
if nargin < 2, lang = 'en'; end
here = fileparts(mfilename('fullpath'));
out = fullfile(here, 'out', ifelse(strcmp(lang, 'sq'), 'figs_sq', 'figs')); if ~exist(out, 'dir'), mkdir(out); end
if exist('OCTAVE_VERSION', 'builtin') ~= 0
    warning('off', 'Octave:print:figure-too-large');
    if any(strcmp(available_graphics_toolkits(), 'qt')), graphics_toolkit('qt'); end
end
if strcmp(lang, 'sq'), lg = -1; else, lg = fopen(fullfile(out, 'log_tr.txt'), ifelse(isequal(which, 1:3), 'w', 'a')); end
R = load(fullfile(here, 'out', 'tr_results.mat')); R.lang = lang;
R.dC = R.cfg.Cls - R.cfg.Clf; R.Cl = @(c) R.cfg.Clf + c * R.dC;
R.kf = R.target * R.dC / R.Cl(R.target);       % caused share of the chloride = kf x caused share of the seawater
figs = {'tr_fig1_footprint', @figFootprint; 'tr_fig2_manifold', @figManifold; 'tr_fig3_posterior', @figPosterior};
for k = which(:)'
    try
        figs{k, 2}(R, out, [figs{k, 1}, ifelse(strcmp(lang, 'sq'), '_sq', '')], lg);
    catch err
        say(lg, 'SKIPPED %s: %s (%s line %d)\n', figs{k, 1}, err.message, err.stack(1).name, err.stack(1).line);
        close all;
    end
end
if lg > 0, fclose(lg); end
end

function s = L(R, en, sq)
% Label in the language of the figures.
if strcmp(R.lang, 'sq'), s = sq; else, s = en; end
end

% ---------------------------------------------------------------------------------------------------- figures
function col = priorColor(pal, k)
c = {pal.blue, pal.orange, pal.aqua}; col = c{k};
end

function drawBoxes(ax, cfg, pal)
lw = cfg.low; wb = cfg.well;
plot(ax, [lw(1) lw(2) lw(2) lw(1) lw(1)] / 1000, [lw(3) lw(3) lw(4) lw(4) lw(3)], '--', 'Color', pal.ink, 'LineWidth', 0.8);
patch(ax, [wb(1) wb(2) wb(2) wb(1)] / 1000, [wb(3) wb(3) wb(4) wb(4)], 0.7 + 0.3 * pal.red, 'EdgeColor', pal.red, ...
      'LineWidth', 1.0);
end

function figFootprint(R, out, nm, lg)
% (a, b) The footprint of the mid-2001 and of the 1985 sample on the onset field; (c) full runs for random relic
% fields against the footprint; (d) the prior of the relic share implied by three priors of the relic field.
s = R.s; pal = palette(); cfg = R.cfg;
lev = [1e-4 3e-4 1e-3 3e-3 1e-2 3e-2 Inf];
cmap = sequential(pal, numel(lev) - 1);
fig = newFigure(16, 17.0);
wl = {R.wX, R.w85}; ttl = {L(R, 'footprint of the mid-2001 sample on the 1965 field', 'gjurma e mostrës së mesit të 2001 mbi fushën e 1965'), L(R, 'footprint of the 1985 sample on the 1965 field', 'gjurma e mostrës së 1985 mbi fushën e 1965')};
for k = 1:2
    ax = newAxes(fig, [1.6, 12.9 - (k - 1) * 3.2, 13.9, 2.55]);
    drawField(ax, s, wl{k}, lev, cmap);
    drawBoxes(ax, cfg, pal);
    finishAxes(ax, ifelse(k == 2, L(R, 'Distance from the shore (km)', 'Largësia nga bregu (km)'), ''), L(R, 'Depth (m)', 'Thellësia (m)'), true);
    set(ax, 'XLim', [0 s.xe(end) / 1000], 'YLim', [0 s.ze(end)], 'YDir', 'reverse', 'YTick', [0 40 80]);
    if k < 2, set(ax, 'XTickLabel', {}); end
    text(ax, s.xe(end) / 1000 - 0.08, s.ze(end) - 4, ttl{k}, 'HorizontalAlignment', 'right', ...
        'VerticalAlignment', 'bottom', 'FontSize', fs(8.5), 'Color', pal.ink, 'BackgroundColor', 'w', 'Margin', 1);
    panelLabel(ax, char('a' + k - 1), 1.3);
    low = false(size(wl{k})); low(R.BX.low) = true; [m, im] = max(wl{k});
    say(lg, '%s: %s: sum %.4f (low-K zone %.4f), largest cell %.4f at x = %.0f m, z = %.0f m, cells above 1e-3: %d\n', ...
        nm, ttl{k}, sum(wl{k}), sum(wl{k}(low)), m, R.xs(im), R.zs(im), sum(wl{k} > 1e-3));
end
say(lg, '%s: cosine of the two footprints on the relic field (low-K zone, weighted by 1 - cn): %.3f\n', nm, R.cosw);
colorbarH(fig, [5.6, 15.95, 9.0, 0.3], cmap, 1:numel(lev), 1:numel(lev) - 1, L(R, 'Weight per cell, w_i', 'Pesha për qelizë, w_i'));
set(gca, 'XTickLabel', {'10^{-4}', '3·10^{-4}', '10^{-3}', '3·10^{-3}', '10^{-2}', '3·10^{-2}'});
% (c) random relic fields
ax = newAxes(fig, [1.8, 1.3, 5.6, 4.8]);
V = R.V; d0 = R.dC * (V.Gpred - R.T.G(abs(R.T.Q - R.QX) < 1e-9)); d1 = R.dC * (V.Gfull - R.T.G(abs(R.T.Q - R.QX) < 1e-9));
G0 = R.T.G(abs(R.T.Q - R.QX) < 1e-9);
dl = R.dC * (V.Gpred - G0); df = R.dC * (V.Gfull - G0); dcor = R.dC * (V.Gcorr - G0);
lim = [min([dl df]) max([dl df])]; lim = lim + 0.06 * diff(lim) * [-1 1];
plot(ax, lim, lim, '-', 'Color', pal.muted, 'LineWidth', 0.8);
mk = {'o', 's'}; ce = {pal.blue, pal.orange}; el = [200 1000];
for j = 1:2
    i = V.ell == el(j);
    plot(ax, dl(i), df(i), mk{j}, 'MarkerSize', 6, 'MarkerFaceColor', ce{j}, 'MarkerEdgeColor', 'w');
end
plot(ax, lim, lim * R.gam, ':', 'Color', pal.ink2, 'LineWidth', 1.0);
set(ax, 'XLim', lim, 'YLim', lim); grid(ax, 'on');
finishAxes(ax, L(R, 'Footprint prediction w^T\Deltac^0 (mg/L)', 'Parashikimi me gjurmë w^T\Deltac^0 (mg/L)'), L(R, 'Full run (mg/L)', 'Ekzekutim i plotë (mg/L)'), false); panelLabel(ax, 'c', 1.6);
say(lg, '%s: random fields: change predicted by the footprint %s; full runs %s; with factor %.3f %s mg/L\n', nm, ...
    mat2str(round(dl)), mat2str(round(df)), R.gam, mat2str(round(dcor)));
say(lg, '%s: footprint error: median %.1f %%, max %.1f %%; with the factor: median %.1f %%, max %.1f %%\n', nm, ...
    100 * median(abs(dl - df) ./ abs(df)), 100 * max(abs(dl - df) ./ abs(df)), 100 * median(abs(dcor - df) ./ abs(df)), ...
    100 * max(abs(dcor - df) ./ abs(df)));
% (d) prior of the relic share
ax = newAxes(fig, [9.6, 1.3, 6.1, 4.8]);
nm3 = {'flat', 'short', 'long'}; c3 = {pal.ink2, pal.blue, pal.orange};
ed = 0:0.05:1.6; xc = ed(1:end - 1) + 0.025;
for j = 1:3
    r = R.Rmc.(nm3{j}) / R.target;
    h = histc(r, ed); h = h(1:end - 1) / (numel(r) * 0.05);
    stairs(ax, [ed(1:end - 1), ed(end)], [h, h(end)], '-', 'Color', c3{j}, 'LineWidth', 1.4);
    say(lg, '%s: relic-share prior (%s): mean %.3f, 5-95 %% [%.3f %.3f], P(>1) %.3f, P(>0.5) %.3f\n', nm, nm3{j}, ...
        mean(r), quantile(r, 0.05), quantile(r, 0.95), mean(r > 1), mean(r > 0.5));
end
yl = get(ax, 'YLim');
patch(ax, [1 1.6 1.6 1], [0 0 yl(2) yl(2)], pal.grid, 'EdgeColor', 'none', 'FaceAlpha', 0.6);
plot(ax, [1 1], [0 yl(2)], '-', 'Color', pal.ink2, 'LineWidth', 0.8);
text(ax, 1.04, 0.97 * yl(2), ifelse(strcmp(R.lang, 'sq'), {'e pamundur:', 'kripa relikte', 'kalon', 'mostrën'}, {'impossible:', 'relic salt', 'exceeds', 'the sample'}), 'FontSize', fs(7.5), ...
     'Color', pal.ink2, 'VerticalAlignment', 'top');
ch = get(ax, 'Children'); set(ax, 'Children', [ch(1:2); ch(4:end); ch(3)]);
set(ax, 'XLim', [0 1.6], 'YLim', yl); grid(ax, 'on');
finishAxes(ax, L(R, 'Relic share \rho = w^T(c^0 - c_n) / G', 'Pjesa relikte \rho = w^T(c^0 - c_n) / G'), L(R, 'Prior density', 'Dendësia apriori'), false); panelLabel(ax, 'd', 1.6);
drawLegend(fig, [1.0 6.75 8.0 0.9], {legendItem('marker', L(R, 'random field, 200 m', 'fushë e rastit, 200 m'), pal.blue, 'o', 6, 'w'), ...
    legendItem('marker', L(R, 'random field, 1000 m', 'fushë e rastit, 1000 m'), pal.orange, 's', 6, 'w'), legendItem('line', L(R, 'footprint, 1:1', 'gjurma, 1:1'), pal.muted, '-', 0.8), ...
    legendItem('line', sprintf(L(R, 'times %.3f', 'herë %.3f'), R.gam), pal.ink2, ':', 1.0)}, 2, [4.1 3.4]);
drawLegend(fig, [9.4 6.75 6.6 0.9], {legendItem('line', L(R, 'uniform shape', 'formë uniforme'), pal.ink2, '-', 1.4), ...
    legendItem('line', L(R, 'random, 200 m', 'e rastit, 200 m'), pal.blue, '-', 1.4), legendItem('line', L(R, 'random, 1000 m', 'e rastit, 1000 m'), pal.orange, '-', 1.4)}, 2, [3.3 3.3]);
saveFigure(fig, out, nm, lg);
end

function figManifold(R, out, nm, lg)
% The hypotheses that give the same mid-2001 sample, as a function of the freshwater inflow Q.
pal = palette(); T = R.T;
Qf = linspace(T.Q(1), T.Q(end), 300);
fig = newFigure(16, 12.4);
pos = {[1.8, 7.3, 5.8, 4.3], [9.7, 7.3, 5.8, 4.3], [1.8, 1.3, 5.8, 4.3], [9.7, 1.3, 5.8, 4.3]};
% (a) relic amplitude
ax = newAxes(fig, pos{1});
plot(ax, Qf, pchip(T.Q, T.a, Qf), '-', 'Color', pal.blue, 'LineWidth', 1.6);
plot(ax, T.Q, T.a, 'o', 'MarkerSize', 5, 'MarkerFaceColor', pal.blue, 'MarkerEdgeColor', 'w');
markQ(ax, R, pal); grid(ax, 'on');
finishAxes(ax, '', L(R, 'Relic amplitude a^*', 'Amplituda relikte a^*'), false); panelLabel(ax, 'a', 1.6);
% (b) shares of the sample
ax = newAxes(fig, pos{2});
plot(ax, Qf, pchip(T.Q, T.rho, Qf), '-', 'Color', pal.blue, 'LineWidth', 1.6);
plot(ax, Qf, pchip(T.Q, T.wedge, Qf), '-', 'Color', pal.ink2, 'LineWidth', 1.2);
plot(ax, Qf, R.kf * pchip(T.Q, T.kappa, Qf), '-', 'Color', pal.orange, 'LineWidth', 1.6);
markQ(ax, R, pal); set(ax, 'YLim', [0 1]); grid(ax, 'on');
finishAxes(ax, '', L(R, 'Share of the sample', 'Pjesa në mostër'), false); panelLabel(ax, 'b', 1.6);
% (c) the chloride record
ax = newAxes(fig, pos{3});
plot(ax, Qf, pchip(T.Q, T.c1975, Qf), '-', 'Color', pal.lightBlue, 'LineWidth', 1.4);
plot(ax, Qf, pchip(T.Q, T.c1985, Qf), '-', 'Color', pal.darkBlue, 'LineWidth', 1.6);
plot(ax, Qf, pchip(T.Q, T.c1990, Qf), '--', 'Color', pal.blue, 'LineWidth', 1.2);
markQ(ax, R, pal); grid(ax, 'on');
finishAxes(ax, L(R, 'Freshwater inflow Q (m^2/d)', 'Prurja e ujit të ëmbël Q (m^2/d)'), L(R, 'Pumped Cl (mg/L)', 'Cl i pompuar (mg/L)'), false); panelLabel(ax, 'c', 1.6);
% (d) footprint derivative against the full derivative
ax = newAxes(fig, pos{4});
plot(ax, T.Q, T.dGdaFoot * R.dC, 's-', 'Color', pal.ink2, 'MarkerSize', 5, 'MarkerFaceColor', pal.ink2, 'MarkerEdgeColor', 'w', 'LineWidth', 1.2);
plot(ax, T.Q, T.dGda * R.dC, 'o-', 'Color', pal.blue, 'MarkerSize', 5, 'MarkerFaceColor', pal.blue, 'MarkerEdgeColor', 'w', 'LineWidth', 1.4);
markQ(ax, R, pal); grid(ax, 'on'); yl = get(ax, 'YLim'); set(ax, 'YLim', [0 yl(2)]);
finishAxes(ax, L(R, 'Freshwater inflow Q (m^2/d)', 'Prurja e ujit të ëmbël Q (m^2/d)'), '\partialCl / \partiala (mg/L)', false); panelLabel(ax, 'd', 1.6);
drawLegend(fig, [12.3 8.7 3.2 1.5], {legendItem('line', L(R, 'relic \rho', 'relikte \rho'), pal.blue, '-', 1.6), ...
    legendItem('line', L(R, 'natural wedge', 'pyka natyrore'), pal.ink2, '-', 1.2), legendItem('line', L(R, 'caused \kappa', 'e shkaktuar \kappa'), pal.orange, '-', 1.6)}, 3, 3.2);
drawLegend(fig, [2.3 4.3 2.2 1.25], {legendItem('line', '1975', pal.lightBlue, '-', 1.4), ...
    legendItem('line', '1985', pal.darkBlue, '-', 1.6), legendItem('line', '1990', pal.blue, '--', 1.2)}, 3, 2.2);
drawLegend(fig, [11.5 4.55 4.2 0.9], {legendItem('marker', L(R, 'footprint (one sweep)', 'gjurma (një fshirje)'), pal.ink2, 's', 5, 'w'), ...
    legendItem('marker', L(R, 'full run', 'ekzekutim i plotë'), pal.blue, 'o', 5, 'w')}, 2, 4.2);
for k = 1:numel(T.Q)
    say(lg, '%s: Q %.4f: a* %.4f; relic %.3f, wedge %.3f, after onset %.4f; caused share of the Cl %.3f; Cl 1975 %.0f, 1985 %.0f, 1990 %.0f; dCl/da footprint %.0f, full %.0f mg/L (ratio %.3f); runs %d\n', ...
        nm, T.Q(k), T.a(k), T.rho(k), T.wedge(k), T.after(k), R.kf * T.kappa(k), T.c1975(k), T.c1985(k), T.c1990(k), ...
        R.dC * T.dGdaFoot(k), R.dC * T.dGda(k), T.dGda(k) / T.dGdaFoot(k), T.its(k));
end
saveFigure(fig, out, nm, lg);
end

function markQ(ax, R, pal)
yl = get(ax, 'YLim');
plot(ax, R.QX * [1 1], yl, ':', 'Color', pal.muted, 'LineWidth', 1.0);
set(ax, 'XLim', [R.T.Q(1) - 0.05, R.T.Q(end) + 0.05], 'YLim', yl);
end

function figPosterior(R, out, nm, lg)
% Posterior of the caused share of the chloride under three priors, (a) from the sample alone, (b) with the record.
pal = palette();
fig = newFigure(16, 7.9);
ttl = {L(R, 'the 2001 sample alone', 'vetëm mostra e 2001'), L(R, 'the sample and the 1985 record', 'mostra dhe regjistri i 1985')};
for r = 1:2
    ax = newAxes(fig, [1.8 + (r - 1) * 7.9, 1.4, 6.0, 4.6]);
    ymax = 0;
    for j = 1:3
        P = R.Post{j, r}; k = R.kf * P.kappa; [x, y] = kdens(k, P.p / sum(P.p));
        plot(ax, x, y, '-', 'Color', priorColor(pal, j), 'LineWidth', 1.6); ymax = max(ymax, max(y));
        say(lg, '%s: %s, %s: caused share of the Cl mean %.3f (sd %.3f), 5-95 %% [%.3f %.3f]; relic share %.3f; dE/dalpha %+.3f (%.2f sd)\n', ...
            nm, R.PRn{j}, ttl{r}, R.kf * P.mk, R.kf * P.sk, R.kf * P.k05, R.kf * P.k95, P.mr, R.kf * P.sens, P.sens / P.sk);
    end
    plot(ax, R.kf * R.truth.kappa * [1 1], [0 1.08 * ymax], '-', 'Color', pal.ink, 'LineWidth', 1.0);
    set(ax, 'XLim', [0 1], 'YLim', [0 1.08 * ymax]); grid(ax, 'on');
    finishAxes(ax, L(R, 'Caused share of the chloride \kappa', 'Pjesa e shkaktuar e klorurit \kappa'), ifelse(r == 1, L(R, 'Posterior density', 'Dendësia aposteriori'), ''), false);
    text('Parent', ax, 'Units', 'normalized', 'Position', [0.0, 1.03, 0], 'String', ttl{r}, 'FontSize', fs(8.5), ...
         'Color', pal.ink, 'VerticalAlignment', 'bottom', 'HorizontalAlignment', 'left', 'Clipping', 'off');
    panelLabel(ax, char('a' + r - 1), 1.6);
end
say(lg, '%s: truth (QX): caused share of the Cl %.3f, relic share %.3f; record 1985 %.0f +- %.0f mg/L\n', nm, ...
    R.kf * R.truth.kappa, R.truth.rho, R.rec.obs, R.rec.sd);
drawLegend(fig, [1.6 7.1 14.4 0.45], {legendItem('line', L(R, 'P1: PC prior on a', 'P1: prior PC mbi a'), priorColor(pal, 1), '-', 1.6), ...
    legendItem('line', L(R, 'P2: flat', 'P2: i sheshtë'), priorColor(pal, 2), '-', 1.6), legendItem('line', L(R, 'P3: lognormal on Q', 'P3: lognormal mbi Q'), priorColor(pal, 3), '-', 1.6), ...
    legendItem('line', L(R, 'truth', 'e vërteta'), pal.ink, '-', 1.0)}, 1, L(R, [3.6 2.4 3.9 2], [3.8 3.1 4.2 2]));
saveFigure(fig, out, nm, lg);
end

function [x, y] = kdens(k, w)
% Weighted Gaussian kernel density of the values K with weights W on [0, 1].
x = linspace(0, 1, 400); h = max(0.012, 0.6 * sqrt(sum(w .* (k - sum(w .* k)) .^ 2)) * numel(k) ^ -0.2);
y = zeros(size(x));
for i = 1:numel(k), y = y + w(i) * exp(-0.5 * ((x - k(i)) / h) .^ 2); end
y = y / (h * sqrt(2 * pi));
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
