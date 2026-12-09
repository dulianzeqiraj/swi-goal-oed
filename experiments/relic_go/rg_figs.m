function rg_figs(which)
%RG_FIGS Figures of the RELIC-GO article from the result files of the experiments (out/rg_*.mat).
%   1 labels of the synthetic truth      2 markers (Theorem 1)          3 survival cap (Theorem 2)
%   4 forgetting and identified sets     5 low-permeability layer        6 Fushe-Kuqe sections
%   7 Fushe-Kuqe: survival in the gravels 8 Fushe-Kuqe: pumping           9 Fushe-Kuqe: silt-clay layers
%   GNU Octave without a display: xvfb-run -a octave --no-gui --eval "rg_figs"
%   PNG (300 dpi) and PDF, 16 cm wide, in figs/. Every number drawn is printed to figs/log_figs.txt.
%   The drawing helpers are those of the LEGACY-GO figures (tr2_figs.m).
if nargin < 1, which = 1:9; end
here = rg_setup(); out = fullfile(here, 'figs'); if ~exist(out, 'dir'), mkdir(out); end
if exist('OCTAVE_VERSION', 'builtin') ~= 0
    warning('off', 'Octave:print:figure-too-large');
    if any(strcmp(available_graphics_toolkits(), 'qt')), graphics_toolkit('qt'); end
end
lg = fopen(fullfile(out, 'log_figs.txt'), ifelse(isequal(which, 1:9), 'w', 'a'));
R.out = fullfile(here, 'out'); R.P = rg_par();
figs = {'rg_fig1_labels', @figLabels; 'rg_fig2_markers', @figMarkers; 'rg_fig3_survival', @figSurvival; ...
        'rg_fig4_identified', @figIdentified; 'rg_fig5_layer', @figLayer; 'rg_fig6_fk_section', @figFkSection; ...
        'rg_fig7_fk_survival', @figFkSurvival; 'rg_fig8_fk_pumping', @figFkPumping; 'rg_fig9_fk_clay', @figFkClay};
for k = which(:)'
    try
        figs{k, 2}(R, out, figs{k, 1}, lg);
    catch err
        say(lg, 'SKIPPED %s: %s (%s line %d)\n', figs{k, 1}, err.message, err.stack(1).name, err.stack(1).line);
        close all;
    end
end
fclose(lg);
end

% ---------------------------------------------------------------------------------------------------- figures
function figLabels(R, out, nm, lg)
% The synthetic truth: (a) the relic when it was emplaced, (b) what is left of it in mid-2001, (c) the modern
% seawater of mid-2001 (natural wedge and seawater drawn in since), all as seawater fractions.
T = load(fullfile(R.out, 'rg_truth.mat')); pal = palette(); s = boxGrid(T.cfg);
lev = [0 0.001 0.003 0.01 0.03 0.1 0.3 1]; cmap = [1 1 1; sequential(pal, numel(lev) - 2)];
fig = newFigure(16, 13.1);
F = {T.e0, T.rtruth, T.wtruth + T.newtruth};
tl = {sprintf('relic when emplaced, %d years before 1965', T.nAge), 'what is left of the relic in mid-2001 (label r)', 'modern seawater in mid-2001 (label m: natural wedge and seawater drawn in since 1965)'};
for k = 1:3
    ax = newAxes(fig, [1.6, 9.35 - (k - 1) * 3.55, 13.9, 2.55]);
    drawField(ax, s, F{k}, lev, cmap); drawBoxes(ax, T.cfg, pal);
    set(ax, 'YDir', 'reverse', 'XLim', [0 T.cfg.L / 1000], 'YLim', [0 T.cfg.D], 'YTick', 0:20:80);
    if k < 3, set(ax, 'XTickLabel', {}); end
    finishAxes(ax, ifelse(k == 3, 'Distance from the shore (km)', ''), 'Depth (m)', true); ttl(ax, tl{k}); panelLabel(ax, char('a' + k - 1), 1.4);
    say(lg, '%s: panel %s: largest value %.4f, sample of the wells %.5f\n', nm, char('a' + k - 1), max(F{k}), mean(F{k}(T.cfg.wellCells)));
end
classBar(fig, [4.2 0.55 9.6 0.32], cmap, {'0.001', '0.003', '0.01', '0.03', '0.1', '0.3'}, 'Seawater fraction');
drawLegend(fig, [1.6 12.5 13.9 0.4], {legendItem('line', 'slow zone (3 m/d)', pal.ink, '--', 0.8), legendItem('line', 'screens of the wells', pal.red, '-', 1.2)}, 1, [5.0 5.0]);
saveFigure(fig, out, nm, lg);
end

function figMarkers(R, out, nm, lg)
% Theorem 1: (a) the deviation of the retarded marker from chloride at the sample, built up step by step along
% three histories that give the same chloride; (b) the deviations of two markers at the sample, as shares of chloride.
T = load(fullfile(R.out, 'rg_truth.mat')); pal = palette(); col = {pal.blue, pal.ink, pal.orange}; sty = {'-', '-', '-'};
fig = newFigure(16, 8.6);
ax = newAxes(fig, [1.7, 1.5, 8.6, 5.8]);
plot(ax, [1650 2010], [0 0], '-', 'Color', pal.muted, 'LineWidth', 0.6);
plot(ax, [1965 1965], [-1.2 2.4], ':', 'Color', pal.muted, 'LineWidth', 0.8);
for h = 1:3
    m = T.markers{h, 2}; nA = T.hyp(h).age; n = numel(m.cum);
    t = [1965 - nA + (1:nA), T.yr(1:n - nA)]; y = m.cum(:)' / T.hyp(h).G;
    plot(ax, [t(1) - 1, t], [0, y], 'LineStyle', sty{h}, 'Color', col{h}, 'LineWidth', 1.6);
    say(lg, '%s: %s, retarded marker: deviation over chloride %.4f (ageing %.4f, pumping %.4f); identity against march %.1e\n', nm, T.hyp(h).name, m.rel, ...
        m.ageing / T.hyp(h).G, m.pumping / T.hyp(h).G, m.err);
end
set(ax, 'XLim', [1660 2005], 'YLim', [-1.2 2.4], 'XTick', 1700:50:2000, 'YTick', -1:0.5:2); grid(ax, 'on');
text(1968, 2.2, 'pumping', 'Parent', ax, 'FontSize', fs(8), 'Color', pal.ink2, 'HorizontalAlignment', 'left');
finishAxes(ax, 'Year', 'Deviation of the marker / chloride', false); panelLabel(ax, 'a', 1.5);
ax = newAxes(fig, [11.6, 1.5, 4.1, 5.8]); w = 0.24; names = {'retarded', 'loss'};
plot(ax, [0.4 2.6], [0 0], '-', 'Color', pal.muted, 'LineWidth', 0.6);
for j = 1:2
    for h = 1:3
        v = T.markers{h, j + 1}.rel; x0 = j + (h - 2) * (w + 0.03);
        patch('Parent', ax, 'XData', x0 + w / 2 * [-1 1 1 -1], 'YData', [0 0 v v], 'FaceColor', col{h}, 'EdgeColor', 'none');
        say(lg, '%s: %s, %s marker: deviation over chloride %+.4f\n', nm, T.hyp(h).name, names{j}, v);
    end
end
set(ax, 'XLim', [0.4 2.6], 'YLim', [-1.2 2.4], 'XTick', 1:2, 'XTickLabel', {'retarded', 'first-order loss'}, 'YTick', -1:0.5:2); grid(ax, 'on'); set(ax, 'XGrid', 'off');
finishAxes(ax, '', '', false); panelLabel(ax, 'b', 1.0);
drawLegend(fig, [1.7 7.85 14.0 0.45], {legendItem('line', 'seawater only', col{1}, '-', 1.6), legendItem('line', 'relic and seawater (truth)', col{2}, '-', 1.6), ...
    legendItem('line', 'relic only', col{3}, '-', 1.6)}, 1, [3.6 5.4 3.6]);
saveFigure(fig, out, nm, lg);
end

function figSurvival(R, out, nm, lg)
% Theorem 2: (a) the cap of the relic part against the age of the relic, its asymptote and the coupled model;
% (b, c) the weight of every cell of a relic emplaced 100 and 300 years before the pumping on the sample of mid-2001.
S = load(fullfile(R.out, 'rg_survival.mat')); pal = palette(); s = boxGrid(S.cfg);
fig = newFigure(16, 15.4);
ax = newAxes(fig, [1.8, 9.9, 13.7, 4.9]); a = S.ages(:)';
plot(ax, a, S.cap(:, 1, 1)', '-', 'Color', pal.aqua, 'LineWidth', 1.5);
plot(ax, a, S.cap(:, 2, 1)', '-', 'Color', pal.blue, 'LineWidth', 1.8);
plot(ax, a, S.cap(:, 2, 2)', '--', 'Color', pal.blue, 'LineWidth', 1.5);
plot(ax, a, S.asy(:, 2, 1)', ':', 'Color', pal.ink2, 'LineWidth', 1.2);
plot(ax, [0 1000], S.GR * [1 1], '-', 'Color', pal.orange, 'LineWidth', 1.0);
for c = 1:2, plot(ax, S.Tstar(c) * [1 1], [1e-6 S.GR], '-', 'Color', pal.orange, 'LineWidth', 0.8); end
vd = S.vd; am = [vd.amp];
k1 = find(am == 1); plot(ax, [vd(k1).age], [vd(k1).nl], 'o', 'MarkerSize', 5.5, 'MarkerFaceColor', pal.ink, 'MarkerEdgeColor', 'w');
k2 = find(am == 0.1); plot(ax, [vd(k2).age], [vd(k2).nl] / 0.1, 's', 'MarkerSize', 5.5, 'MarkerFaceColor', 'w', 'MarkerEdgeColor', pal.ink, 'LineWidth', 0.9);
set(ax, 'YScale', 'log', 'XLim', [0 1000], 'YLim', [1e-5 1.5], 'YTick', 10 .^ (-5:0), 'XTick', 0:100:1000, 'YMinorGrid', 'off'); grid(ax, 'on'); set(ax, 'YMinorGrid', 'off', 'XMinorGrid', 'off');
text(S.Tstar(1) + 8, 2.2e-5, sprintf('%d y', S.Tstar(1)), 'Parent', ax, 'FontSize', fs(8), 'Color', pal.orange);
text(S.Tstar(2) - 8, 2.2e-5, sprintf('%d y', S.Tstar(2)), 'Parent', ax, 'FontSize', fs(8), 'Color', pal.orange, 'HorizontalAlignment', 'right');
finishAxes(ax, 'Age of the relic at the onset of pumping (years)', 'Largest relic part of the sample', false); panelLabel(ax, 'a', 1.6);
drawLegend(fig, [1.8 6.75 13.7 1.6], {legendItem('line', 'cap, sample of mid-2001, relic anywhere', pal.blue, '-', 1.8), ...
    legendItem('line', 'cap, the same, relic in the slow zone only', pal.blue, '--', 1.5), legendItem('line', 'cap, wells before pumping, relic anywhere', pal.aqua, '-', 1.5), ...
    legendItem('line', 'asymptote of the cap of the sample (Theorem 2c)', pal.ink2, ':', 1.2), legendItem('line', 'relic part of the truth and its age bounds', pal.orange, '-', 1.0), ...
    legendItem('marker', 'coupled model, seawater in the slow zone', pal.ink, 'o', 5, 'w'), legendItem('marker', 'coupled model, 10 % seawater (times 10)', 'w', 's', 5, pal.ink)}, 4, [7.0 6.7]);
say(lg, '%s: caps of the sample at 0, 100, 300, 600, 1000 y: anywhere %s, slow zone %s; age bounds %d and %d y\n', nm, mat2str(S.cap([1 101 301 601 1001], 2, 1)', 4), ...
    mat2str(S.cap([1 101 301 601 1001], 2, 2)', 4), S.Tstar(1), S.Tstar(2));
lev = [0 1e-5 1e-4 1e-3 1e-2 1e-1 1]; cmap = [1 1 1; sequential(pal, numel(lev) - 2)];
G = {S.gS100, S.gS300}; tl = {'relic emplaced 100 years before 1965', 'relic emplaced 300 years before 1965'};
for k = 1:2
    ax = newAxes(fig, [1.8 + (k - 1) * 7.2, 2.3, 6.5, 3.4]);
    w = G{k} / max(G{k});
    drawField(ax, s, w, lev, cmap); drawBoxes(ax, S.cfg, pal);
    set(ax, 'YDir', 'reverse', 'XLim', [0 S.cfg.L / 1000], 'YLim', [0 S.cfg.D], 'YTick', 0:20:80);
    if k == 2, set(ax, 'YTickLabel', {}); end
    finishAxes(ax, 'Distance from the shore (km)', ifelse(k == 1, 'Depth (m)', ''), true); ttl(ax, tl{k}); panelLabel(ax, char('a' + k), ifelse(k == 1, 1.4, 0.45));
    say(lg, '%s: weights of the sample, panel %s: largest %.3e, share of the weight in the slow zone %.3f\n', nm, char('a' + k), max(G{k}), sum(G{k}(S.low > 0)) / sum(G{k}));
end
classBar(fig, [5.6 0.6 8.4 0.32], cmap, {'10^{-5}', '10^{-4}', '10^{-3}', '10^{-2}', '10^{-1}'}, 'Weight / largest weight');
saveFigure(fig, out, nm, lg);
end

function figIdentified(R, out, nm, lg)
% Theorem 3 and Proposition 2: (a) the ratio of the relic part of mid-2026 to that of mid-2001 for every relic of a
% given age (sharp range), with the bounds that use the sample and the cap; (b) the identified set of the relic
% share against the least age of the relic, over the family of inflows.
S = load(fullfile(R.out, 'rg_survival.mat')); F = load(fullfile(R.out, 'rg_family.mat')); T = load(fullfile(R.out, 'rg_truth.mat')); pal = palette();
fig = newFigure(16, 9.4);
ax = newAxes(fig, [1.7, 1.5, 6.0, 5.3]); a = S.ages(:)'; k = 2:numel(a);
patch('Parent', ax, 'XData', [a(k), fliplr(a(k))], 'YData', [S.hi(k, 1)', fliplr(S.lo(k, 1)')], 'FaceColor', pal.ramp(2, :), 'EdgeColor', 'none');
plot(ax, [0 1000], S.limFS * [1 1], '-', 'Color', pal.ink2, 'LineWidth', 0.9);
kn = S.kn;
for i = 1:numel(kn)
    plot(ax, kn(i).age * [1 1], [kn(i).lo kn(i).hi] / S.GR, '-', 'Color', pal.darkBlue, 'LineWidth', 2.2);
end
plot(ax, R.P.age, S.fut.relicF / S.fut.relicS, 'o', 'MarkerSize', 6, 'MarkerFaceColor', pal.orange, 'MarkerEdgeColor', 'w');
set(ax, 'YScale', 'log', 'XLim', [0 1000], 'YLim', [0.05 20], 'YTick', [0.05 0.1 0.2 0.5 1 2 5 10 20], 'YTickLabel', {'0.05', '0.1', '0.2', '0.5', '1', '2', '5', '10', '20'}, 'XTick', 0:200:1000);
grid(ax, 'on'); set(ax, 'YMinorGrid', 'off', 'XMinorGrid', 'off');
finishAxes(ax, 'Age of the relic in 1965 (years)', 'Relic part, 2026 / 2001', false); panelLabel(ax, 'a', 1.5);
say(lg, '%s: ratio range at 100, 300, 500, 1000 y: [%.3f %.3f] [%.3f %.3f] [%.3f %.3f] [%.3f %.3f]; limit %.4f; truth %.4f\n', nm, S.lo(101, 1), S.hi(101, 1), S.lo(301, 1), S.hi(301, 1), ...
    S.lo(501, 1), S.hi(501, 1), S.lo(1001, 1), S.hi(1001, 1), S.limFS, S.fut.relicF / S.fut.relicS);
ax = newAxes(fig, [9.7, 1.5, 5.9, 5.3]); m = R.P.minAges(:)';
stairsBand(ax, m, F.setS(:, 2, 1)', pal.ramp(2, :)); stairsBand(ax, m, F.setS(:, 2, 2)', pal.ramp(6, :));
plot(ax, R.P.age, T.truth.share, 'o', 'MarkerSize', 6, 'MarkerFaceColor', pal.orange, 'MarkerEdgeColor', 'w');
set(ax, 'XLim', [0 1000], 'YLim', [0 1.02], 'XTick', 0:200:1000, 'YTick', 0:0.2:1); grid(ax, 'on');
finishAxes(ax, 'Least age of the relic (years)', 'Relic share of the sample', false); panelLabel(ax, 'b', 1.5);
say(lg, '%s: identified upper end of the relic share at least ages %s: anywhere %s, slow zone %s; truth %.4f\n', nm, mat2str(m), mat2str(F.setS(:, 2, 1)', 3), mat2str(F.setS(:, 2, 2)', 3), T.truth.share);
drawLegend(fig, [1.7 7.35 6.0 1.6], {legendItem('patch', 'every relic of that age (Theorem 3)', pal.ramp(2, :), '-', 1), legendItem('line', 'with the sample and the cap (Proposition 2)', pal.darkBlue, '-', 2.2), ...
    legendItem('line', 'limit of old relics', pal.ink2, '-', 0.9), legendItem('marker', 'truth of the test', pal.orange, 'o', 5.5, 'w')}, 4, 6.0);
drawLegend(fig, [9.7 7.35 5.9 1.2], {legendItem('patch', 'identified set, relic anywhere', pal.ramp(2, :), '-', 1), legendItem('patch', 'identified set, relic in the slow zone', pal.ramp(6, :), '-', 1), ...
    legendItem('marker', 'truth of the test', pal.orange, 'o', 5.5, 'w')}, 3, 5.9);
saveFigure(fig, out, nm, lg);
end

function figLayer(R, out, nm, lg)
% Proposition 3: (a) release of a layer through one face against the series and the half-space bound; (b) relic in
% the water of the gravel above the layer in the section against the closed forms; (c) delta 37Cl of that water.
A = load(fullfile(R.out, 'rg_aquitard.mat')); pal = palette(); y = 365.25;
fig = newFigure(16, 13.2);
ax = newAxes(fig, [1.8, 7.8, 5.9, 4.6]);
plot(ax, A.tJ, A.Js * 1e6, '-', 'Color', pal.lightBlue, 'LineWidth', 3.2);
plot(ax, A.tJ, A.J1 * 1e6, '-', 'Color', pal.ink, 'LineWidth', 0.9);
plot(ax, A.tJ, A.Jb * 1e6, '--', 'Color', pal.orange, 'LineWidth', 1.4);
set(ax, 'XScale', 'log', 'YScale', 'log', 'XLim', [1 3000], 'YLim', [0.03 100], 'XTick', [1 10 100 1000], 'XTickLabel', {'1', '10', '100', '1000'}, 'YTick', [0.1 1 10 100], 'YTickLabel', {'0.1', '1', '10', '100'});
grid(ax, 'on'); set(ax, 'YMinorGrid', 'off', 'XMinorGrid', 'off');
finishAxes(ax, 'Time with fresh faces (years)', 'Release per face (10^{-6} m/d)', false); panelLabel(ax, 'a', 1.6);
drawLegend(fig, [2.0 8.0 4.6 1.2], {legendItem('line', 'numerical (cells of 5 cm)', pal.ink, '-', 0.9), legendItem('line', 'series of the layer', pal.lightBlue, '-', 3.2), legendItem('line', 'half-space bound', pal.orange, '--', 1.4)}, 3, 4.6);
% (b) section
ax = newAxes(fig, [9.7, 7.8, 5.9, 4.6]);
bL = A.opt.low(4) - A.opt.low(3); De = A.cfg.phi * A.cfg.Dm; Bg = A.opt.low(3); tL = A.tLy * y; af = logspace(log10(20), log10(3000), 240) * y;
Sa = rg_slab(af, bL, De, A.cfg.phi); Sb = rg_slab(max(af - tL, 1e-9), bL, De, A.cfg.phi); Sb.cum(af <= tL) = 0; Sb.cumHalf(af <= tL) = 0;
plot(ax, af / y, (Sa.cumHalf - Sb.cumHalf) / (A.cfg.phi * Bg), '--', 'Color', pal.orange, 'LineWidth', 1.4);
plot(ax, af / y, (Sa.cum - Sb.cum) / (A.cfg.phi * Bg), '-', 'Color', pal.blue, 'LineWidth', 1.6);
plot(ax, af / y, Sa.J * A.Lup / A.Qup, ':', 'Color', pal.ink2, 'LineWidth', 1.2);
plot(ax, A.agesA(2:end), A.capq(2:end), 'o', 'MarkerSize', 5.5, 'MarkerFaceColor', pal.ink, 'MarkerEdgeColor', 'w');
set(ax, 'XScale', 'log', 'YScale', 'log', 'XLim', [20 3000], 'YLim', [1e-5 0.1], 'XTick', [30 100 300 1000 3000], 'XTickLabel', {'30', '100', '300', '1000', '3000'}, 'YTick', [1e-5 1e-4 1e-3 1e-2 1e-1], ...
    'YTickLabel', {'10^{-5}', '10^{-4}', '0.001', '0.01', '0.1'});
grid(ax, 'on'); set(ax, 'YMinorGrid', 'off', 'XMinorGrid', 'off');
finishAxes(ax, 'Age of the relic (years)', 'Relic in the gravel water', false); panelLabel(ax, 'b', 1.7);
drawLegend(fig, [9.9 7.95 5.2 1.45], {legendItem('marker', 'section (operator powers)', pal.ink, 'o', 5, 'w'), legendItem('line', 'plug-flow closed form', pal.blue, '-', 1.6), ...
    legendItem('line', 'quasi-steady closed form', pal.ink2, ':', 1.2), legendItem('line', 'half-space bound', pal.orange, '--', 1.4)}, 4, 5.2);
say(lg, '%s: section, ages %s: operator %s, plug flow %s\n', nm, mat2str(A.agesA(2:end)), mat2str(A.capq(2:end)', 3), mat2str(A.closed(2:end)', 3));
% (c) isotopes
ax = newAxes(fig, [1.8, 1.5, 13.8, 4.6]);
plot(ax, [10 3000], [0 0], '-', 'Color', pal.muted, 'LineWidth', 0.6);
plot(ax, [10 3000], A.slab.deltaEarly * [1 1], '--', 'Color', pal.orange, 'LineWidth', 1.2);
tt = logspace(log10(200), log10(3000), 100); plot(ax, tt, 1000 * (-A.ep + A.ep * tt / A.tauSec), ':', 'Color', pal.ink2, 'LineWidth', 1.2);
plot(ax, A.tJ, A.dJ, '-', 'Color', pal.blue, 'LineWidth', 1.6);
plot(ax, A.agesA(2:end), A.dl(2:end), 'o', 'MarkerSize', 5.5, 'MarkerFaceColor', pal.ink, 'MarkerEdgeColor', 'w');
plot(ax, A.tauSec * [1 1], [-2 7], '-', 'Color', pal.muted, 'LineWidth', 0.6);
text(A.tauSec * 1.04, 6.3, 'time constant of the layer', 'Parent', ax, 'FontSize', fs(8), 'Color', pal.ink2);
set(ax, 'XScale', 'log', 'XLim', [10 3000], 'YLim', [-2 7], 'XTick', [10 30 100 300 1000 3000], 'XTickLabel', {'10', '30', '100', '300', '1000', '3000'}, 'YTick', -2:1:7);
grid(ax, 'on'); set(ax, 'YMinorGrid', 'off', 'XMinorGrid', 'off');
finishAxes(ax, 'Age of the relic (years)', '\delta^{37}Cl (per mil)', false); panelLabel(ax, 'c', 1.6);
drawLegend(fig, [2.1 3.9 6.6 2.1], {legendItem('line', 'layer alone: chloride leaving a face', pal.blue, '-', 1.6), legendItem('marker', 'section: water of the gravel above the layer', pal.ink, 'o', 5, 'w'), ...
    legendItem('line', 'early value 1000 (sqrt(1 - \epsilon) - 1)', pal.orange, '--', 1.2), legendItem('line', 'late line 1000 \epsilon (t/\tau - 1)', pal.ink2, ':', 1.2)}, 4, 6.6);
say(lg, '%s: delta 37Cl, section %s; early value %.3f\n', nm, mat2str(A.dl(2:end)', 3), A.slab.deltaEarly);
saveFigure(fig, out, nm, lg);
end

function figFkSection(R, out, nm, lg)
% The three posterior members of section A-A': steady seawater fraction and the band of the central well.
pal = palette(); tags = {'p05', 'p50', 'p95'}; nmM = {'member of low intrusion (5 % toe)', 'median member', 'member of high intrusion (95 % toe)'};
lev = [0 0.001 0.01 0.0186 0.1 0.5 1]; cmap = [1 1 1; sequential(pal, numel(lev) - 2)];
fig = newFigure(16, 15.2);
for k = 1:3
    Z = load(fullfile(R.out, ['rg_fk_', tags{k}, '.mat'])); s = fkGrid(Z);
    ax = newAxes(fig, [1.7, 10.8 - (k - 1) * 4.1, 13.8, 3.1]);
    patch('Parent', ax, 'XData', [0 max(Z.xe) max(Z.xe) 0] / 1000, 'YData', [0 0 220 220], 'FaceColor', [0.955 0.95 0.935], 'EdgeColor', 'none');
    drawField(ax, s, Z.cn, lev, cmap);
    plot(ax, [3 3], [0 220], '--', 'Color', pal.ink, 'LineWidth', 0.8); plot(ax, [6 6], [0 220], '--', 'Color', pal.ink, 'LineWidth', 0.8);
    xc = 0.5 * (Z.xe(1:end - 1) + Z.xe(2:end)) / 1000;
    plot(ax, xc, Z.top, '-', 'Color', pal.ink2, 'LineWidth', 0.8); plot(ax, xc, Z.bot, '-', 'Color', pal.ink2, 'LineWidth', 0.8);
    set(ax, 'YDir', 'reverse', 'XLim', [0 max(Z.xe) / 1000], 'YLim', [0 220], 'YTick', 0:50:200, 'XTick', 0:1:8);
    if k < 3, set(ax, 'XTickLabel', {}); end
    finishAxes(ax, ifelse(k == 3, 'Distance from the shore (km)', ''), 'Depth (m)', true);
    ttl(ax, sprintf('%s: inflow %.2f m^2/d, K %.0f-%.0f m/d', nmM{k}, Z.Qin, min(Z.Kcol), max(Z.Kcol))); panelLabel(ax, char('a' + k - 1), 1.4);
    toe = max(Z.xs(Z.cn >= 0.0186)) / 1000;
    say(lg, '%s: %s: inflow %.4f, farthest cell with 1.86 %% seawater %.2f km, largest value from 4 km inland %.2e\n', nm, tags{k}, Z.Qin, toe, max(Z.cn(Z.xs >= 4000)));
end
classBar(fig, [4.4 0.6 9.2 0.32], cmap, {'0.001', '0.01', '0.0186', '0.1', '0.5'}, 'Seawater fraction');
drawLegend(fig, [1.7 14.55 13.8 0.4], {legendItem('line', 'band of the central well (3 to 6 km)', pal.ink, '--', 0.8), legendItem('patch', 'silt-clay cover and base (not modelled)', [0.955 0.95 0.935], '-', 1, pal.muted)}, 1, [6.4 7.0]);
saveFigure(fig, out, nm, lg);
end

function figFkSurvival(R, out, nm, lg)
% (a) Largest relic part of the water of the line of wells against the age of a relic hosted by the gravels:
% powers of the natural step operator (any relic up to seawater) and the coupled model for an aquifer filled with
% seawater; (b) the age at which the screens fall below the observed fraction, against their distance from the shore.
pal = palette(); tags = {'p05', 'p50', 'p95'}; col = {pal.orange, pal.blue, pal.aqua}; nmM = {'low intrusion', 'median', 'high intrusion'};
fig = newFigure(16, 9.2);
ax1 = newAxes(fig, [1.8, 1.5, 6.3, 5.4]); ax2 = newAxes(fig, [9.8, 1.5, 5.8, 5.4]);
for k = 1:3
    Z = load(fullfile(R.out, ['rg_fk_', tags{k}, '.mat']));
    plot(ax1, Z.agesS, max(Z.capS(:, 16), 1e-12), '-', 'Color', col{k}, 'LineWidth', 1.6);
    f = Z.fl(1); plot(ax1, f.t, max(f.c(16, :), 1e-12), '--', 'Color', col{k}, 'LineWidth', 1.4);
    Tf = reshape(Z.Tstar(1:15), 3, 5); Tn = reshape(f.Tstar(1:15), 3, 5); dx = (k - 2) * 0.12;
    for i = 1:5
        a = Tf(:, i); b = Tn(:, i);
        if all(isfinite(a)), plot(ax2, Z.xk(i) + dx - 0.04 + [0 0], [min(a) max(a)], '-', 'Color', col{k}, 'LineWidth', 1.0); plot(ax2, Z.xk(i) + dx - 0.04, a(2), 'o', 'MarkerSize', 5, 'MarkerFaceColor', col{k}, 'MarkerEdgeColor', 'w'); end
        if all(isfinite(b)), plot(ax2, Z.xk(i) + dx + 0.04 + [0 0], [min(b) max(b)], '-', 'Color', col{k}, 'LineWidth', 1.0); plot(ax2, Z.xk(i) + dx + 0.04, b(2), 's', 'MarkerSize', 5, 'MarkerFaceColor', 'w', 'MarkerEdgeColor', col{k}, 'LineWidth', 0.9); end
    end
    say(lg, '%s: %s: line of wells: frozen flow %g y, coupled model %g y; screens frozen %s; coupled %s\n', nm, tags{k}, Z.Tstar(16), f.Tstar(16), mat2str(Tf), mat2str(Tn));
end
plot(ax1, [0 400], 0.0186 * [1 1], '-', 'Color', pal.ink, 'LineWidth', 0.9);
text(396, 0.0186 * 1.5, 'observed 0.0186', 'Parent', ax1, 'FontSize', fs(8), 'Color', pal.ink, 'HorizontalAlignment', 'right');
set(ax1, 'YScale', 'log', 'XLim', [0 400], 'YLim', [1e-4 1.5], 'YTick', 10 .^ (-4:0), 'YTickLabel', {'0.0001', '0.001', '0.01', '0.1', '1'}, 'XTick', 0:100:400); grid(ax1, 'on'); set(ax1, 'YMinorGrid', 'off', 'XMinorGrid', 'off');
finishAxes(ax1, 'Age of the relic (years)', 'Largest relic part of the water', false); panelLabel(ax1, 'a', 1.6);
set(ax2, 'XLim', [2.5 7.5], 'YLim', [0 360], 'XTick', 3:7, 'YTick', 0:60:360); grid(ax2, 'on');
finishAxes(ax2, 'Distance from the shore (km)', 'Largest age of a relic (years)', false); panelLabel(ax2, 'b', 1.6);
drawLegend(fig, [1.8 7.45 14.0 1.2], {legendItem('line', [nmM{1}, ' member'], col{1}, '-', 1.6), legendItem('line', [nmM{2}, ' member'], col{2}, '-', 1.6), legendItem('line', [nmM{3}, ' member'], col{3}, '-', 1.6), ...
    legendItem('line', 'step operator, any relic (a)', pal.ink2, '-', 1.4), legendItem('line', 'coupled model, full of seawater (a)', pal.ink2, '--', 1.4), legendItem('none', '', pal.ink2, '-', 1), ...
    legendItem('marker', 'step operator, any relic (b)', pal.ink2, 'o', 5, 'w'), legendItem('marker', 'coupled model, full of seawater (b)', 'w', 's', 5, pal.ink2)}, 3, [3.9 5.1 5.0]);
saveFigure(fig, out, nm, lg);
end

function figFkPumping(R, out, nm, lg)
% Seawater drawn in by 36 years of pumping at the line of wells: (a) seawater fraction of 2001 at the most favourable
% screen from 4 km inland and in the pumped water; (b) head at the top of the well field.
pal = palette(); tags = {'p05', 'p50', 'p95'}; col = {pal.orange, pal.blue, pal.aqua};
fig = newFigure(16, 9.3);
ax1 = newAxes(fig, [1.8, 1.5, 6.1, 5.6]); ax2 = newAxes(fig, [9.7, 1.5, 5.9, 5.6]);
plot(ax1, [0.2 4.2], 0.0186 * [1 1], '-', 'Color', pal.ink, 'LineWidth', 0.9);
plot(ax2, [0 4.2], [0 0], '-', 'Color', pal.muted, 'LineWidth', 0.6); hd = zeros(1, 3);
for k = 1:3, Z = load(fullfile(R.out, ['rg_fk_', tags{k}, '.mat'])); hd(k) = Z.pm.ground + 1.5; end
patch('Parent', ax2, 'XData', [0 4.2 4.2 0], 'YData', [min(hd) min(hd) max(hd) max(hd)], 'FaceColor', pal.barGray, 'EdgeColor', 'none');
text(4.05, max(hd) + 0.55, 'lowest documented head (ground + 1.5 m)', 'Parent', ax2, 'FontSize', fs(8), 'Color', pal.ink2, 'HorizontalAlignment', 'right');
for k = 1:3
    Z = load(fullfile(R.out, ['rg_fk_', tags{k}, '.mat'])); p = Z.pm;
    plot(ax1, p.mult, max(p.best, 1e-9), '-o', 'Color', col{k}, 'LineWidth', 1.5, 'MarkerSize', 3.5, 'MarkerFaceColor', col{k}, 'MarkerEdgeColor', col{k});
    plot(ax1, p.mult, max(p.sample, 1e-9), '--', 'Color', col{k}, 'LineWidth', 1.3);
    plot(ax2, [0 p.mult], [p.h0 p.head], '-o', 'Color', col{k}, 'LineWidth', 1.5, 'MarkerSize', 3.5, 'MarkerFaceColor', col{k}, 'MarkerEdgeColor', col{k});
    plot(ax2, p.multBest, p.headBest, 'd', 'MarkerSize', 8, 'MarkerFaceColor', 'w', 'MarkerEdgeColor', col{k}, 'LineWidth', 1.4);
    say(lg, '%s: %s: pumping for 1.86 %%: best screen %.3f of the inflow (head %.2f m), pumped water %.3f (head %.2f m); head without pumping %.2f m; ground + 1.5 m = %.2f m\n', nm, tags{k}, ...
        p.multBest, p.headBest, p.multSample, p.headSample, p.h0, p.ground + 1.5);
end
set(ax1, 'YScale', 'log', 'XLim', [0.2 4.1], 'YLim', [1e-6 1.5], 'YTick', 10 .^ (-6:0), 'XTick', 0:0.5:4); grid(ax1, 'on'); set(ax1, 'YMinorGrid', 'off', 'XMinorGrid', 'off');
text(4.05, 0.0186 * 0.45, 'observed 0.0186', 'Parent', ax1, 'FontSize', fs(8), 'Color', pal.ink, 'HorizontalAlignment', 'right');
finishAxes(ax1, 'Pumping / freshwater inflow', 'Seawater fraction in 2001', false); panelLabel(ax1, 'a', 1.6);
set(ax2, 'XLim', [0 4.1], 'YLim', [-8 8], 'XTick', 0:0.5:4, 'YTick', -8:2:8); grid(ax2, 'on');
finishAxes(ax2, 'Pumping / freshwater inflow', 'Head at the well field (m a.s.l.)', false); panelLabel(ax2, 'b', 1.6);
drawLegend(fig, [1.8 7.6 14.0 1.2], {legendItem('line', 'low intrusion member', col{1}, '-', 1.5), legendItem('line', 'median member', col{2}, '-', 1.5), legendItem('line', 'high intrusion member', col{3}, '-', 1.5), ...
    legendItem('line', 'most favourable screen (a)', pal.ink2, '-', 1.4), legendItem('line', 'pumped water (a)', pal.ink2, '--', 1.3), legendItem('none', '', pal.ink2, '-', 1), ...
    legendItem('marker', 'pumping that gives 0.0186 (b)', 'w', 'd', 6.5, pal.ink2)}, 3, [3.9 4.6 5.5]);
saveFigure(fig, out, nm, lg);
end

function figFkClay(R, out, nm, lg)
% Proposition 3 at Fushe-Kuqe: (a) the seawater fraction that diffusion out of silt-clay can keep in a gravel layer,
% against the time since the marine conditions ended, for the share of the inflow that the layer carries;
% (b) the release of layers of several thicknesses relative to the half-space bound.
pal = palette(); y = 365.25; Z = load(fullfile(R.out, 'rg_fk_p50.mat')); Q = Z.Qin;
phic = R.P.clayPhi; Dp = R.P.clayDp; nfL = 2 * 4000; t = logspace(2, 4, 120);   % cases: low, central, generous
fig = newFigure(16, 8.0);
ax = newAxes(fig, [1.8, 1.5, 6.1, 5.3]); sh = [1 0.1 0.03]; col = {pal.ramp(4, :), pal.ramp(8, :), pal.ramp(12, :)};
for i = 1:3
    lo = nfL * phic(1) * sqrt(Dp(1) ./ (pi * t * y)) / (sh(i) * Q); hi = nfL * phic(3) * sqrt(Dp(3) ./ (pi * t * y)) / (sh(i) * Q);
    patch('Parent', ax, 'XData', [t, fliplr(t)], 'YData', [lo, fliplr(hi)], 'FaceColor', col{i}, 'EdgeColor', 'none', 'FaceAlpha', 0.45);
    mid = nfL * phic(2) * sqrt(Dp(2) ./ (pi * t * y)) / (sh(i) * Q); plot(ax, t, mid, '-', 'Color', col{i}, 'LineWidth', 1.5);
    say(lg, '%s: layer with %.0f %% of the inflow of the median member: seawater fraction at 2000 and 6000 y: %.4f and %.4f (central diffusion coefficient)\n', nm, 100 * sh(i), ...
        nfL * phic(2) * sqrt(Dp(2) / (pi * 2000 * y)) / (sh(i) * Q), nfL * phic(2) * sqrt(Dp(2) / (pi * 6000 * y)) / (sh(i) * Q));
end
plot(ax, [100 10000], 0.0186 * [1 1], '-', 'Color', pal.ink, 'LineWidth', 0.9);
text(105, 0.0186 * 1.35, 'observed 0.0186', 'Parent', ax, 'FontSize', fs(8), 'Color', pal.ink);
set(ax, 'XScale', 'log', 'YScale', 'log', 'XLim', [100 10000], 'YLim', [1e-4 1], 'XTick', [100 300 1000 3000 10000], 'XTickLabel', {'100', '300', '1000', '3000', '10000'}, ...
    'YTick', 10 .^ (-4:0), 'YTickLabel', {'0.0001', '0.001', '0.01', '0.1', '1'}); grid(ax, 'on'); set(ax, 'YMinorGrid', 'off', 'XMinorGrid', 'off');
finishAxes(ax, 'Years since marine conditions', 'Largest relic fraction', false); panelLabel(ax, 'a', 1.6);
ax = newAxes(fig, [9.7, 1.5, 5.3, 5.3]); bs = [5 10 20 35 70]; cb = {pal.ramp(3, :), pal.ramp(5, :), pal.ramp(8, :), pal.ramp(10, :), pal.ramp(13, :)};
for i = 1:numel(bs)
    S = rg_slab(t * y, bs(i), phic(2) * Dp(2), phic(2)); plot(ax, t, max(S.J ./ S.Jhalf, 1e-6), '-', 'Color', cb{i}, 'LineWidth', 1.6);
    k = find(S.J ./ S.Jhalf > 2e-3, 1, 'last'); lp = {[], [], [10700 0.092], [10700 0.64], [10700 1.14]};
    if isempty(lp{i}), text(t(k) * 0.93, 2.6e-3, sprintf('%d m', bs(i)), 'Parent', ax, 'FontSize', fs(8), 'Color', pal.ink, 'HorizontalAlignment', 'right');
    else, text(lp{i}(1), lp{i}(2), sprintf('%d m', bs(i)), 'Parent', ax, 'FontSize', fs(8), 'Color', pal.ink, 'HorizontalAlignment', 'left', 'Clipping', 'off'); end
    say(lg, '%s: layer of %d m: time constant %.0f y; release over the half-space bound at 2000 and 6000 y: %.3f and %.3f\n', nm, bs(i), S.tau / y, ...
        interp1(t, S.J ./ S.Jhalf, 2000), interp1(t, S.J ./ S.Jhalf, 6000));
end
set(ax, 'XScale', 'log', 'YScale', 'log', 'XLim', [100 10000], 'YLim', [1e-3 1.5], 'XTick', [100 300 1000 3000 10000], 'XTickLabel', {'100', '300', '1000', '3000', '10000'}, ...
    'YTick', [1e-3 1e-2 1e-1 1], 'YTickLabel', {'0.001', '0.01', '0.1', '1'}); grid(ax, 'on'); set(ax, 'YMinorGrid', 'off', 'XMinorGrid', 'off');
finishAxes(ax, 'Years since marine conditions', 'Release / half-space bound', false); panelLabel(ax, 'b', 1.6);
drawLegend(fig, [1.8 7.25 14.0 0.4], {legendItem('patch', 'layer carries the whole inflow', col{1}, '-', 1), legendItem('patch', 'a tenth of the inflow', col{2}, '-', 1), legendItem('patch', '3 % of the inflow', col{3}, '-', 1)}, 1, [5.4 4.2 4.0]);
saveFigure(fig, out, nm, lg);
end

% ---------------------------------------------------------------------------------------------------- helpers
function s = boxGrid(cfg)
% Grid description of the rectangular synthetic section for the map helpers.
s.nx = round(cfg.L / cfg.dx); s.nz = round(cfg.D / cfg.dz); s.act = true(s.nz, s.nx);
s.xc = ((1:s.nx) - 0.5) * cfg.dx; s.zc = ((1:s.nz)' - 0.5) * cfg.dz;
end

function s = fkGrid(Z)
% Grid description of a Fushe-Kuqe section (masked between the top and the base of the gravels).
xe = Z.xe(:)'; ze = Z.ze(:); s.xc = 0.5 * (xe(1:end - 1) + xe(2:end)); s.zc = 0.5 * (ze(1:end - 1) + ze(2:end));
s.nx = numel(s.xc); s.nz = numel(s.zc); s.act = (s.zc >= Z.top(:)') & (s.zc <= Z.bot(:)');
end

function stairsBand(ax, m, hi, color)
% Filled region between zero and a non-increasing step function of the least age (constant up to the next age).
x = []; yv = [];
for k = 1:numel(m) - 1, x = [x, m(k), m(k + 1)]; yv = [yv, hi(k), hi(k)]; end %#ok<AGROW>
patch('Parent', ax, 'XData', [x, m(end), m(1)], 'YData', [yv, 0, 0], 'FaceColor', color, 'EdgeColor', 'none');
plot(ax, x, yv, '-', 'Color', [24 79 149] / 255, 'LineWidth', 1.0);
end

function drawBoxes(ax, cfg, pal)
lw = cfg.low; wb = cfg.well;
plot(ax, [lw(1) lw(2) lw(2) lw(1) lw(1)] / 1000, [lw(3) lw(3) lw(4) lw(4) lw(3)], '--', 'Color', pal.ink, 'LineWidth', 0.8);
plot(ax, [wb(1) wb(2) wb(2) wb(1) wb(1)] / 1000, [wb(3) wb(3) wb(4) wb(4) wb(3)], '-', 'Color', pal.red, 'LineWidth', 1.2);
end

function classBar(fig, pos, cmap, labels, title)
% Colour key with equal boxes and a label under every edge between two boxes.
ax = axes('Parent', fig, 'Units', 'centimeters', 'Position', pos); hold(ax, 'on'); n = size(cmap, 1);
for k = 1:n
    patch('Parent', ax, 'XData', [k - 1, k, k, k - 1], 'YData', [0 0 1 1], 'FaceColor', cmap(k, :), 'EdgeColor', [0.6 0.6 0.6], 'LineWidth', 0.3);
end
for k = 1:numel(labels)
    text(k, -0.25, labels{k}, 'Parent', ax, 'FontName', 'Helvetica', 'FontSize', fs(7.5), 'HorizontalAlignment', 'center', 'VerticalAlignment', 'top', 'Clipping', 'off');
end
text(-0.15, 0.5, title, 'Parent', ax, 'FontName', 'Helvetica', 'FontSize', fs(8.5), 'HorizontalAlignment', 'right', 'VerticalAlignment', 'middle', 'Clipping', 'off');
set(ax, 'XLim', [0 n], 'YLim', [0 1], 'Visible', 'off');
end

function ttl(ax, s)
pal = palette();
text('Parent', ax, 'Units', 'normalized', 'Position', [0.0, 1.05, 0], 'String', s, 'FontSize', fs(8.5), 'Color', pal.ink, ...
     'VerticalAlignment', 'bottom', 'HorizontalAlignment', 'left', 'Clipping', 'off');
end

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
if any(~s.act(:))
    for c = 1:3, ch = RGB(:, :, c); bg = [0.955 0.95 0.935]; ch(~s.act) = bg(c); RGB(:, :, c) = ch; end
end
image(ax, s.xc / 1000, s.zc, RGB);
end

function v = ifelse(c, a, b)
if c, v = a; else, v = b; end
end

function pal = palette()
pal.blue = [42 120 214] / 255; pal.lightBlue = [134 182 239] / 255; pal.darkBlue = [24 79 149] / 255;
pal.orange = [235 104 52] / 255; pal.aqua = [27 175 122] / 255; pal.red = [208 59 59] / 255;
pal.ink = [11 11 11] / 255; pal.ink2 = [82 81 78] / 255; pal.muted = [137 135 129] / 255;
pal.refGray = [178 177 170] / 255; pal.barGray = [195 194 183] / 255; pal.grid = [225 224 217] / 255;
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
    if strcmp(it.kind, 'none'), continue; end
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
v = 0.9 * n;
end

function k = binIndex(x, edges)
% Bin of every element of X between consecutive EDGES (NaN outside), as discretize (missing in GNU Octave).
k = NaN(size(x));
for j = 1:numel(edges) - 1
    k(x >= edges(j) & x < edges(j + 1)) = j;
end
end
