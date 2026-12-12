function tr2_figs(which, lang)
%TR2_FIGS Figures of the second part of TRASHËGIMIA-GO (ledger and lever, exact identity, identified set, two levers,
%   the record that decides, the sample that can still be taken, tests over many truths) from out/tr2_manifold.mat,
%   out/tr2_audit.mat and out/tr2_analysis.mat. The figures are numbered in the order in which the text shows them.
%   Figure 8 compares the first part with the second (out/tr_results.mat and out/tr2_bridge.mat of tr2_bridge).
%   GNU Octave without a display: xvfb-run -a octave --no-gui --eval "tr2_figs"
%   PNG (300 dpi) and PDF, 16 cm wide, in out/figs2. Every number drawn is printed to out/figs2/log_tr2.txt.
%   tr2_figs(1:8, 'sq') draws the same figures with Albanian labels in out/figs2_sq (no log file).
%   The drawing helpers are those of tr_figs.m.
if nargin < 1, which = 1:8; end
if nargin < 2, lang = 'en'; end
here = fileparts(mfilename('fullpath'));
out = fullfile(here, 'out', ifelse(strcmp(lang, 'sq'), 'figs2_sq', 'figs2')); if ~exist(out, 'dir'), mkdir(out); end
if exist('OCTAVE_VERSION', 'builtin') ~= 0
    warning('off', 'Octave:print:figure-too-large');
    if any(strcmp(available_graphics_toolkits(), 'qt')), graphics_toolkit('qt'); end
end
if strcmp(lang, 'sq'), lg = -1; else, lg = fopen(fullfile(out, 'log_tr2.txt'), ifelse(isequal(which, 1:8), 'w', 'a')); end
R = load(fullfile(here, 'out', 'tr2_analysis.mat')); R.M = load(fullfile(here, 'out', 'tr2_manifold.mat'));
R.A = load(fullfile(here, 'out', 'tr2_audit.mat')); R.lang = lang; R.cfg = R.M.cfg; R.s = R.M.s;
R.Cl = @(c) R.Clf + c * R.dC;
figs = {'tr2_fig1_ledger_lever', @figLedgerLever; 'tr2_fig2_identity', @figIdentity; 'tr2_fig3_identified', @figIdentified; ...
        'tr2_fig4_two_levers', @figTwoLevers; 'tr2_fig5_record', @figRecord; 'tr2_fig6_borehole', @figBorehole; ...
        'tr2_fig7_coverage', @figCoverage; 'tr2_fig8_bridge', @figBridge};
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

function c = priorColor(k)
% Five priors: blue, orange, aqua, violet, magenta (checked for colour-vision deficiencies; line styles differ too).
C = [42 120 214; 235 104 52; 27 175 122; 126 87 194; 194 71 138] / 255; c = C(k, :);
end

function st = priorStyle(k)
S = {'-', '-', '-', '--', '-.'}; st = S{k};
end

function drawBoxes(ax, cfg, pal)
lw = cfg.low; wb = cfg.well;
plot(ax, [lw(1) lw(2) lw(2) lw(1) lw(1)] / 1000, [lw(3) lw(3) lw(4) lw(4) lw(3)], '--', 'Color', pal.ink, 'LineWidth', 0.8);
plot(ax, [wb(1) wb(2) wb(2) wb(1) wb(1)] / 1000, [wb(3) wb(3) wb(4) wb(4) wb(3)], '-', 'Color', pal.red, 'LineWidth', 1.2);
end

function cmap = diverging(n)
% Orange - light grey - blue, n classes on each side and the grey class in the middle.
o = [163 62 22; 235 104 52; 246 178 148] / 255; b = [158 197 244; 42 120 214; 16 66 129] / 255; g = [0.93 0.93 0.92];
cmap = [interp1([0 0.5 1]', o, linspace(0, 1, n)'); g; interp1([0 0.5 1]', b, linspace(0, 1, n)')];
end

function drawClasses(ax, s, v, edges, cmap)
% Field in classes between EDGES (first edge -Inf and last edge Inf allowed), NaN white.
F = toGrid(s, v); k = binIndex(F, edges);
RGB = ones(s.nz, s.nx, 3);
for c = 1:3
    ch = ones(s.nz, s.nx); ok = ~isnan(k); tmp = cmap(:, c); ch(ok) = tmp(k(ok)); RGB(:, :, c) = ch;
end
image(ax, s.xc / 1000, s.zc, RGB);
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
text('Parent', ax, 'Units', 'normalized', 'Position', [0.0, 1.03, 0], 'String', s, 'FontSize', fs(8.5), 'Color', pal.ink, ...
     'VerticalAlignment', 'bottom', 'HorizontalAlignment', 'left', 'Clipping', 'off');
end

% ---------------------------------------------------------------------------------------------------- figures
function figLedgerLever(R, out, nm, lg)
% (a) the ledger and (b) the lever of the mid-2001 sample on the 1965 field at QX, (c) their difference (what the
% changed paths carry), (d) dCl/da along the manifold: ledger, lever and central difference.
s = R.s; pal = palette(); cfg = R.cfg; P = R.M.P(R.iQX);
lev = [1e-4 3e-4 1e-3 3e-3 1e-2 3e-2 Inf]; cmap = sequential(pal, numel(lev) - 1);
fig = newFigure(16, 19.6);
wl = {P.wL, P.wV, P.wV - P.wL};
tt = {L(R, 'ledger w_L: where the salt of the sample was in 1965', 'defteri w_L: ku ndodhej në 1965 kripa e mostrës'), ...
      L(R, 'lever w_V: how the sample answers to the 1965 field', 'leva w_V: si i përgjigjet mostra fushës së 1965'), ...
      L(R, 'lever minus ledger: what the changed paths carry', 'leva minus defteri: çfarë bartin shtigjet e ndryshuara')};
ed = [-Inf -3e-3 -1e-3 -3e-4 -1e-4 1e-4 3e-4 1e-3 3e-3 Inf]; cd = diverging(4);
for k = 1:3
    ax = newAxes(fig, [1.6, 15.2 - (k - 1) * 3.15 - (k == 3) * 0.2, 13.9, 2.45]);
    if k < 3, drawField(ax, s, wl{k}, lev, cmap); else, drawClasses(ax, s, wl{k}, ed, cd); end
    drawBoxes(ax, cfg, pal);
    finishAxes(ax, ifelse(k == 3, L(R, 'Distance from the shore (km)', 'Largësia nga bregu (km)'), ''), L(R, 'Depth (m)', 'Thellësia (m)'), true);
    set(ax, 'XLim', [0 s.xe(end) / 1000], 'YLim', [0 s.ze(end)], 'YDir', 'reverse', 'YTick', [0 40 80]);
    if k < 3, set(ax, 'XTickLabel', {}); end
    text(ax, s.xe(end) / 1000 - 0.08, s.ze(end) - 4, tt{k}, 'HorizontalAlignment', 'right', ...
        'VerticalAlignment', 'bottom', 'FontSize', fs(8.5), 'Color', pal.ink, 'BackgroundColor', 'w', 'Margin', 1);
    panelLabel(ax, char('a' + k - 1), 1.3);
    low = false(size(wl{k})); low(R.M.idx) = true;
    say(lg, '%s: %s: sum %.4f (low-K zone %.4f), smallest %.2e, largest %.4f, cells above 1e-3: %d, cells below -1e-4: %d, cells below 0: %d, cells beyond 1e-4 in size: %d\n', ...
        nm, tt{k}, sum(wl{k}), sum(wl{k}(low)), min(wl{k}), max(wl{k}), sum(wl{k} > 1e-3), sum(wl{k} < -1e-4), sum(wl{k} < 0), sum(abs(wl{k}) > 1e-4));
end
colorbarH(fig, [5.6, 18.2, 9.0, 0.3], cmap, 1:numel(lev), 1:numel(lev) - 1, L(R, 'Weight per cell', 'Pesha për qelizë'));
set(gca, 'XTickLabel', {'10^{-4}', '3·10^{-4}', '10^{-3}', '3·10^{-3}', '10^{-2}', '3·10^{-2}'});
classBar(fig, [5.6, 6.85, 9.0, 0.3], cd, {'-3·10^{-3}', '-10^{-3}', '-3·10^{-4}', '-10^{-4}', '10^{-4}', '3·10^{-4}', '10^{-3}', '3·10^{-3}'}, L(R, 'w_V - w_L', 'w_V - w_L'));
ax = newAxes(fig, [1.8, 1.3, 13.6, 4.6]);
plot(ax, R.Qg, R.dC * R.dL, 's-', 'Color', pal.ink2, 'MarkerSize', 4.5, 'MarkerFaceColor', pal.ink2, 'MarkerEdgeColor', 'w', 'LineWidth', 1.2);
plot(ax, R.Qg, R.dC * R.dV, '-', 'Color', pal.blue, 'LineWidth', 1.6);
plot(ax, R.Qg, R.dC * R.dFD, 'o', 'MarkerSize', 5, 'MarkerFaceColor', 'w', 'MarkerEdgeColor', pal.darkBlue, 'LineWidth', 1.0);
plot(ax, R.v1.Q, R.dC * R.v1.dGda, 'x', 'MarkerSize', 6, 'Color', pal.orange, 'LineWidth', 1.2);
logQ(ax); set(ax, 'YLim', [0 6800]);
finishAxes(ax, L(R, 'Freshwater inflow Q (m^2/d)', 'Prurja e ujit të ëmbël Q (m^2/d)'), '\partialCl / \partiala (mg/L)', false); panelLabel(ax, 'd', 1.6);
drawLegend(fig, [8.4 4.3 6.9 1.5], {legendItem('marker', L(R, 'ledger (frozen fluxes)', 'defteri (flukse të ngrira)'), pal.ink2, 's', 4.5, 'w'), ...
    legendItem('line', L(R, 'lever (coupled adjoint)', 'leva (adjoint i çiftuar)'), pal.blue, '-', 1.6), ...
    legendItem('marker', L(R, 'central difference (two runs)', 'diferencë qendrore (dy ekzekutime)'), 'w', 'o', 5, pal.darkBlue), ...
    legendItem('marker', L(R, 'first part (one-sided, h = 0.02)', 'pjesa e parë (e njëanshme, h = 0.02)'), pal.orange, 'x', 6, pal.orange)}, 4, 6.9);
for k = 1:numel(R.Qg)
    say(lg, '%s: Q %.4f: a* %.5f (%d runs); dCl/da ledger %.1f, lever %.1f, central difference %.1f mg/L (lever gap %.1e, ledger over lever %.3f); caused share %.4f, relic share %.3f\n', ...
        nm, R.Qg(k), R.ag(k), R.its(k), R.dC * R.dL(k), R.dC * R.dV(k), R.dC * R.dFD(k), abs(R.dV(k) - R.dFD(k)) / R.dFD(k), R.dL(k) / R.dV(k), R.kg(k), R.rg(k));
end
i85 = find(abs(R.yr - 1985) < 1e-6); i11 = find(abs(R.yr - 2011.5) < 1e-6);
say(lg, '%s: the sample is the pumped water of step %d (year %.1f), %.1f mg/L (sea water fraction %.5f); factor kf %.5f\n', nm, R.nS, R.yr(R.nS), R.Cl(R.target), R.target, R.kf);
for k = 1:numel(R.Qg)
    say(lg, '%s: Q %.4f (%.2f): natural counterpart of the sample %.0f mg/L; pumped Cl in 1985 %.0f mg/L; Cl in 2011.5 with the schedule %.0f, with the wells shut %.0f mg/L; leverage index %.3f (200 m), %.3f (1000 m)\n', ...
        nm, R.Qg(k), R.Qg(k), R.Cl(R.WN(R.nS, k)), R.Cl(R.W0(i85, k)), R.Cl(R.W0(i11, k)), R.Cl(R.W1(i11, k)), R.lev(1, k), R.lev(2, k));
end
saveFigure(fig, out, nm, lg);
end

function figIdentity(R, out, nm, lg)
% The twelve random fields of the first part: (a) error of three first-order predictions of the change of the sample,
% (b) the exact identity: inheritance along the reference paths plus what the changed paths carry.
pal = palette(); A = R.A; d = R.dC * A.out; [~, o] = sort(d(:, 1));
fig = newFigure(16, 8.6);
ax = newAxes(fig, [1.9, 1.4, 5.7, 5.3]);
plot(ax, [-1050 50], [0 0], '-', 'Color', pal.muted, 'LineWidth', 0.8);
plot(ax, d(:, 1), d(:, 2) - d(:, 1), 's', 'MarkerSize', 5.5, 'MarkerFaceColor', pal.ink2, 'MarkerEdgeColor', 'w');
plot(ax, d(:, 1), d(:, 3) - d(:, 1), 'd', 'MarkerSize', 5.5, 'MarkerFaceColor', pal.aqua, 'MarkerEdgeColor', 'w');
plot(ax, d(:, 1), d(:, 4) - d(:, 1), 'o', 'MarkerSize', 5.5, 'MarkerFaceColor', pal.blue, 'MarkerEdgeColor', 'w');
plot(ax, d(:, 1), d(:, 5) - d(:, 1), '+', 'MarkerSize', 5, 'Color', pal.ink, 'LineWidth', 1.0);
set(ax, 'XLim', [-1050 50], 'YLim', [-75 60]); grid(ax, 'on');
finishAxes(ax, L(R, 'True change of the sample (mg/L)', 'Ndryshimi i vërtetë i mostrës (mg/L)'), L(R, 'Prediction minus truth (mg/L)', 'Parashikimi minus e vërteta (mg/L)'), false); panelLabel(ax, 'a', 1.7);
ax = newAxes(fig, [9.7, 1.4, 5.9, 5.3]);
for i = 1:12
    k = o(i);
    patch('Parent', ax, 'XData', [0 d(k, 6) d(k, 6) 0], 'YData', i + 0.3 * [-1 -1 1 1], 'FaceColor', pal.blue, 'EdgeColor', 'none');
    patch('Parent', ax, 'XData', d(k, 6) + [0 d(k, 7) d(k, 7) 0], 'YData', i + 0.3 * [-1 -1 1 1], 'FaceColor', pal.orange, 'EdgeColor', 'w', 'LineWidth', 0.6);
    plot(ax, d(k, 1) * [1 1], i + 0.42 * [-1 1], '-', 'Color', pal.ink, 'LineWidth', 1.6);
end
set(ax, 'XLim', [-1100 30], 'YLim', [0.3 12.7], 'YTick', 1:12, 'YTickLabel', {}); grid(ax, 'on');
finishAxes(ax, L(R, 'Change of the sample (mg/L)', 'Ndryshimi i mostrës (mg/L)'), L(R, 'Twelve random fields', 'Dymbëdhjetë fusha të rastit'), false); panelLabel(ax, 'b', 1.0);
drawLegend(fig, [1.7 7.25 7.2 1.0], {legendItem('marker', L(R, 'ledger', 'defteri'), pal.ink2, 's', 5.5, 'w'), ...
    legendItem('marker', sprintf(L(R, 'ledger x %.3f', 'defteri x %.3f'), A.gam), pal.aqua, 'd', 5.5, 'w'), ...
    legendItem('marker', L(R, 'lever', 'leva'), pal.blue, 'o', 5.5, 'w'), legendItem('marker', L(R, 'identity', 'identiteti'), pal.ink, '+', 5, pal.ink)}, 2, [3.6 3.6]);
drawLegend(fig, [9.85 5.32 3.9 1.3], {legendItem('patch', L(R, 'old paths', 'shtigjet e vjetra'), pal.blue, '-', 1), ...
    legendItem('patch', L(R, 'changed paths', 'shtigjet e ndryshuara'), pal.orange, '-', 1), legendItem('line', L(R, 'true change', 'ndryshimi i vërtetë'), pal.ink, '-', 1.6)}, 3, 3.9);
er = @(k) abs(d(:, k) - d(:, 1)) ./ abs(d(:, 1));
say(lg, '%s: true change %s mg/L\n', nm, mat2str(round(10 * d(:, 1)') / 10));
say(lg, '%s: ledger %s; ledger x %.3f %s; lever %s mg/L\n', nm, mat2str(round(10 * d(:, 2)') / 10), A.gam, mat2str(round(10 * d(:, 3)') / 10), mat2str(round(10 * d(:, 4)') / 10));
say(lg, '%s: inheritance %s; changed paths %s mg/L\n', nm, mat2str(round(10 * d(:, 6)') / 10), mat2str(round(10 * d(:, 7)') / 10));
rt = d(:, 1) ./ d(:, 2); in = rt >= 0.91 & rt <= 0.955;
say(lg, '%s: true change over ledger change %s (%d of %d between 0.91 and 0.955); at the reference the lever over the ledger is %.3f, the factor of the first part %.3f\n', nm, ...
    mat2str(round(1e3 * rt') / 1e3), nnz(in), numel(rt), A.dVda / A.dLda, A.gam);
say(lg, '%s: error median (max): ledger %.2f %% (%.1f %%, %.1f mg/L); ledger x factor %.2f %% (%.1f %%, %.1f mg/L); lever %.2f %% (%.1f %%, %.1f mg/L); identity closure %.1e\n', nm, ...
    100 * median(er(2)), 100 * max(er(2)), max(abs(d(:, 2) - d(:, 1))), 100 * median(er(3)), 100 * max(er(3)), max(abs(d(:, 3) - d(:, 1))), ...
    100 * median(er(4)), 100 * max(er(4)), max(abs(d(:, 4) - d(:, 1))), max(er(5)));
saveFigure(fig, out, nm, lg);
end

function figIdentified(R, out, nm, lg)
% (a) the caused share along the manifold: uniform field, random fields (levers), all fields (linear programme),
% full runs; (b, c) what five priors make of it, from the sample alone and with the 1985 record.
pal = palette(); fig = newFigure(16, 15.2);
ax = newAxes(fig, [1.8, 9.2, 13.7, 5.5]);
f = ~isnan(R.lp(:, 1, 1))';
patch('Parent', ax, 'XData', [R.Qg(f), fliplr(R.Qg(f))], 'YData', [R.lp(f, 2, 1)', fliplr(R.lp(f, 1, 1)')], 'FaceColor', [0.95 0.95 0.94], 'EdgeColor', pal.muted, 'LineStyle', '--', 'LineWidth', 0.8);
b = R.band(:, :, 4); g = all(isfinite(b), 2)';
patch('Parent', ax, 'XData', [R.Qm(g)', fliplr(R.Qm(g)')], 'YData', [b(g, 1)', fliplr(b(g, 3)')], 'FaceColor', pal.ramp(1, :), 'EdgeColor', 'none');
b = R.band(:, :, 2); g = all(isfinite(b), 2)';
patch('Parent', ax, 'XData', [R.Qm(g)', fliplr(R.Qm(g)')], 'YData', [b(g, 1)', fliplr(b(g, 3)')], 'FaceColor', pal.ramp(4, :), 'EdgeColor', 'none');
plot(ax, R.Qf, R.kq, '-', 'Color', pal.darkBlue, 'LineWidth', 1.8);
if isfield(R, 'shapes')
    plot(ax, R.shapes.Q, R.shapes.kF, 'o', 'MarkerSize', 3.6, 'MarkerFaceColor', pal.orange, 'MarkerEdgeColor', 'w', 'LineWidth', 0.4);
end
for k = 1:numel(R.ext)
    if R.ext(k).task == 5, continue; end
    plot(ax, R.ext(k).Q, R.ext(k).kmax, '^', 'MarkerSize', 6, 'MarkerFaceColor', pal.ink, 'MarkerEdgeColor', 'w');
    plot(ax, R.ext(k).Q, R.ext(k).kmin, 'v', 'MarkerSize', 6, 'MarkerFaceColor', pal.ink, 'MarkerEdgeColor', 'w');
end
plot(ax, [0.68 3.95], [0 0], '-', 'Color', pal.muted, 'LineWidth', 0.6);
logQ(ax); set(ax, 'YLim', [-0.42 1.02], 'YTick', -0.4:0.2:1);
finishAxes(ax, L(R, 'Freshwater inflow Q (m^2/d)', 'Prurja e ujit të ëmbël Q (m^2/d)'), L(R, 'Caused share \kappa', 'Pjesa e shkaktuar \kappa'), false); panelLabel(ax, 'a', 1.6);
drawLegend(fig, [8.3 12.4 7.3 2.25], {legendItem('line', L(R, 'uniform relic field', 'fushë relikte uniforme'), pal.darkBlue, '-', 1.8), ...
    legendItem('patch', L(R, 'random fields, spread 0.5 (90 %)', 'fusha të rastit, shpërhapje 0.5 (90 %)'), pal.ramp(4, :), '-', 1), ...
    legendItem('patch', L(R, 'random fields, spread 1.0 (90 %)', 'fusha të rastit, shpërhapje 1.0 (90 %)'), pal.ramp(1, :), '-', 1), ...
    legendItem('patch', L(R, 'all fields in [0, 1] (levers)', 'të gjitha fushat në [0, 1] (levat)'), [0.95 0.95 0.94], '-', 1, pal.muted), ...
    legendItem('marker', L(R, 'full runs, random fields', 'ekzekutime të plota, fusha të rastit'), pal.orange, 'o', 4, 'w'), ...
    legendItem('marker', L(R, 'full runs, extreme fields', 'ekzekutime të plota, fusha ekstreme'), pal.ink, '^', 5.5, 'w')}, 6, 7.3);
i85 = find(abs(R.yr - 1985) < 1e-6); c85 = pchip(R.Qg, R.W0(i85, :), R.Qf); cX = pchip(R.Qg, R.W0(i85, :), R.QX);
sd = sqrt((0.1 * R.Cl(c85)) .^ 2 + 400) / R.dC; like = exp(-0.5 * ((cX - c85) ./ sd) .^ 2) ./ sd; dq = gradient(R.Qf);
tl = {L(R, 'the 2001 sample alone', 'vetëm mostra e 2001'), L(R, 'the sample and the 1985 record', 'mostra dhe regjistri i 1985')};
for r = 1:2
    ax = newAxes(fig, [1.8 + (r - 1) * 7.8, 1.4, 5.9, 4.3]); ymax = 0;
    for j = 1:5
        w = R.pri(:, j) .* dq; if r == 2, w = w .* like; end
        [x, y] = kdens(R.kq, w / sum(w));
        plot(ax, x, y, 'LineStyle', priorStyle(j), 'Color', priorColor(j), 'LineWidth', 1.5); ymax = max(ymax, max(y));
        say(lg, '%s: %s, %s: caused share mean %.3f (sd %.3f), 5-50-95 %% [%.3f %.3f %.3f]; power-scaling %+.2f sd\n', nm, R.prn{j}, tl{r}, R.T2(j, :, r), R.sens(j, r));
    end
    ymax = min(ymax, ifelse(r == 1, 9, 12));
    plot(ax, R.kX * [1 1], [0 1.08 * ymax], '-', 'Color', pal.ink, 'LineWidth', 1.0);
    set(ax, 'XLim', [0 1], 'YLim', [0 1.08 * ymax]); grid(ax, 'on');
    finishAxes(ax, L(R, 'Caused share \kappa', 'Pjesa e shkaktuar \kappa'), ifelse(r == 1, L(R, 'Density', 'Dendësia'), ''), false);
    ttl(ax, tl{r}); panelLabel(ax, char('a' + r), 1.6);
end
drawLegend(fig, [1.7 6.45 14.0 0.95], {legendItem('line', L(R, 'P1: PC on the amplitude a', 'P1: PC mbi amplitudën a'), priorColor(1), priorStyle(1), 1.5), ...
    legendItem('line', L(R, 'P2: flat in (Q, a)', 'P2: i sheshtë në (Q, a)'), priorColor(2), priorStyle(2), 1.5), legendItem('line', L(R, 'P3: lognormal on Q', 'P3: lognormal mbi Q'), priorColor(3), priorStyle(3), 1.5), ...
    legendItem('line', L(R, 'P4: flat in the answer \kappa', 'P4: i sheshtë në përgjigjen \kappa'), priorColor(4), priorStyle(4), 1.5), legendItem('line', L(R, 'P5: PC on the relic share \rho', 'P5: PC mbi pjesën relikte \rho'), priorColor(5), priorStyle(5), 1.5), ...
    legendItem('line', L(R, 'truth of the test case', 'e vërteta e rastit të provës'), pal.ink, '-', 1.0)}, 2, [4.6 4.9 4.5]);
say(lg, '%s: identified set, uniform field [%.3f, %.3f]; all fields (levers, per inflow) [%.3f, %.3f]\n', nm, min(R.kg), max(R.kg), min(R.lp(:, 2, 1)), max(R.lp(:, 1, 1)));
for k = 1:numel(R.ext)
    say(lg, '%s: extreme fields at Q %.4f (task %d): full runs [%.3f, %.3f], first linear programme [%.3f, %.3f]\n', nm, R.ext(k).Q, R.ext(k).task, R.ext(k).kmin, R.ext(k).kmax, R.ext(k).lpmin, R.ext(k).lpmax);
end
saveFigure(fig, out, nm, lg);
end

function figTwoLevers(R, out, nm, lg)
% The two levers on the relic zone at QX, their ratio, and the two fields that give the largest and the smallest
% caused share with the same sample and the same inflow.
s = R.s; pal = palette(); cfg = R.cfg; N = numel(R.M.xs); i0 = R.iQX;
put = @(v) subsasgn(NaN(N, 1), struct('type', '()', 'subs', {{R.M.idx}}), v);
lev = [1e-5 1e-4 3e-4 1e-3 3e-3 1e-2 Inf]; cmap = sequential(pal, numel(lev) - 1);
rb = sum(R.VN(:, i0)) / sum(R.VP(:, i0)); ed = [-Inf 0.15 0.35 0.55 0.70 0.80 0.95 1.25 1.55 Inf]; cd = diverging(4);
lx = [0 0.2 0.4 0.6 0.8 Inf]; cx = sequential(pal, 5);
ex = []; for k = 1:numel(R.ext), if R.ext(k).task == 4, ex = R.ext(k); end, end
fig = newFigure(16, 15.5);
pos = {[1.6 10.4 6.2 2.6], [9.4 10.4 6.2 2.6], [1.6 5.9 6.2 2.6], [1.6 1.3 6.2 2.6], [9.4 1.3 6.2 2.6]};
tt = {L(R, 'pumped lever v_P', 'leva e pompuar v_P'), L(R, 'natural lever v_N', 'leva natyrore v_N'), L(R, 'ratio v_N / v_P', 'raporti v_N / v_P'), ...
      L(R, 'largest caused share', 'pjesa e shkaktuar më e madhe'), L(R, 'smallest caused share', 'pjesa e shkaktuar më e vogël')};
for k = 1:5
    if k > 3 && isempty(ex), continue; end
    ax = newAxes(fig, pos{k});
    switch k
        case 1, drawField(ax, s, put(R.VP(:, i0)), lev, cmap);
        case 2, drawField(ax, s, put(R.VN(:, i0)), lev, cmap);
        case 3, drawClasses(ax, s, put(R.VN(:, i0) ./ R.VP(:, i0)), ed, cd);
        case 4, drawClasses(ax, s, put(max(ex.xmax, 0)), lx, cx);
        case 5, drawClasses(ax, s, put(max(ex.xmin, 0)), lx, cx);
    end
    drawBoxes(ax, cfg, pal);
    finishAxes(ax, ifelse(k >= 3, L(R, 'Distance from the shore (km)', 'Largësia nga bregu (km)'), ''), ifelse(any(k == [1 3 4]), L(R, 'Depth (m)', 'Thellësia (m)'), ''), true);
    set(ax, 'XLim', [0.7 3.3], 'YLim', [0 s.ze(end)], 'YDir', 'reverse', 'YTick', [0 40 80]);
    ttl(ax, tt{k}); panelLabel(ax, char('a' + k - 1), 1.3);
end
colorbarH(fig, [3.6, 14.0, 9.6, 0.3], cmap, 1:numel(lev), 1:numel(lev) - 1, L(R, 'Lever per cell', 'Leva për qelizë'));
set(gca, 'XTickLabel', {'10^{-5}', '10^{-4}', '3·10^{-4}', '10^{-3}', '3·10^{-3}', '10^{-2}'});
classBar(fig, [9.3, 7.6, 6.2, 0.3], cd, {'0.15', '0.35', '0.55', '0.70', '0.80', '0.95', '1.25', '1.55'}, '');
text('Parent', gca, 'Units', 'normalized', 'Position', [0, 1.7, 0], 'String', {sprintf(L(R, 'ratio v_N / v_P: salt in a cell below %.2f', 'raporti v_N / v_P: kripa në një qelizë nën %.2f'), rb), L(R, 'raises \kappa, above it lowers \kappa', 'e rrit \kappa, mbi të e ul \kappa')}, ...
     'FontSize', fs(8), 'HorizontalAlignment', 'left', 'VerticalAlignment', 'bottom', 'Clipping', 'off');
classBar(fig, [10.9, 5.9, 4.0, 0.3], cx, {'0.2', '0.4', '0.6', '0.8'}, L(R, 'saturation x', 'ngopja x'));
r = R.VN(:, i0) ./ R.VP(:, i0);
say(lg, '%s: QX: sum v_P %.4f, sum v_N %.4f, neutral ratio %.3f; ratio over the cells: min %.2f, 5 %% %.2f, median %.2f, 95 %% %.2f, max %.2f; cosine %.3f; leverage index %.3f (200 m), %.3f (1000 m)\n', ...
    nm, sum(R.VP(:, i0)), sum(R.VN(:, i0)), rb, min(r), quantile(r, 0.05), median(r), quantile(r, 0.95), max(r), R.cosPN(i0), R.lev(1, i0), R.lev(2, i0));
xz = R.M.xs(R.M.idx); xz = xz(:); bd = [1000 1400; 1400 1600; 1600 2000; 2000 3000];
sh = @(v) arrayfun(@(k) sum(v(xz >= bd(k, 1) & xz <= bd(k, 2))) / sum(v), 1:size(bd, 1));
say(lg, '%s: QX: cells with a ratio below the neutral ratio %d, above %d (of %d); cells with v_P <= 0: %d (smallest %.1e), with v_N < 0: %d\n', nm, ...
    nnz(r < rb), nnz(r > rb), numel(r), nnz(R.VP(:, i0) <= 0), min(R.VP(:, i0)), nnz(R.VN(:, i0) < 0));
say(lg, '%s: QX: share of the lever in the zone cells 1.0-1.4 km (seaward of the wells), 1.4-1.6 km (below the wells), 1.6-2.0 km, 2.0-3.0 km from the shore: v_P %s; v_N %s; ratio of the sums %s\n', nm, ...
    mat2str(round(1e3 * sh(R.VP(:, i0))) / 1e3), mat2str(round(1e3 * sh(R.VN(:, i0))) / 1e3), ...
    mat2str(round(1e3 * (sh(R.VN(:, i0)) * sum(R.VN(:, i0))) ./ (sh(R.VP(:, i0)) * sum(R.VP(:, i0)))) / 1e3));
if ~isempty(ex)
    say(lg, '%s: extreme fields at QX: caused share %.3f with %d cells above 0.5 (mean saturation %.3f); %.3f with %d cells above 0.5 (mean saturation %.3f); uniform field %.3f with saturation %.3f\n', ...
        nm, ex.kmax, nnz(ex.xmax > 0.5), mean(ex.xmax), ex.kmin, nnz(ex.xmin > 0.5), mean(ex.xmin), R.kX, R.ag(i0));
    say(lg, '%s: extreme fields at QX: mean distance of the relic salt from the shore %.0f m for the largest caused share, %.0f m for the smallest (zone 1000 to 3000 m, wells 1400 to 1600 m)\n', nm, ...
        sum(ex.xmax(:) .* xz) / sum(ex.xmax), sum(ex.xmin(:) .* xz) / sum(ex.xmin));
end
here = fileparts(mfilename('fullpath'));
for k = 4:7
    f = fullfile(here, 'out', 'tr2_pts', sprintf('run_%d.mat', k)); if ~exist(f, 'file'), continue; end
    X = load(f); xl = {X.Xmax.xlp, X.Xmin.xlp}; tn = {'largest', 'smallest'};
    for j = 1:2
        say(lg, '%s: first linear programme, task %d (Q %.4f), %s caused share: %d cells at saturation 1, %d cells strictly between 0 and 1, %d cells at 0\n', nm, k, X.Q, tn{j}, ...
            nnz(xl{j} >= 1 - 1e-9), nnz(xl{j} > 1e-9 & xl{j} < 1 - 1e-9), nnz(xl{j} <= 1e-9));
    end
end
saveFigure(fig, out, nm, lg);
end

function figRecord(R, out, nm, lg)
% (a) chloride at the wells for five hypotheses that give the same 2001 sample, with the schedule and with the wells
% shut after the sample; (b) expected posterior spread of the caused share for one record at any year.
pal = palette(); fig = newFigure(16, 8.5);
ax = newAxes(fig, [1.9, 1.4, 6.3, 5.6]);
ks = [0.95 0.75 0.56 0.35 0.15]; col = sequential(pal, 7); col = col(7:-1:3, :); nS = R.nS;
for k = 1:5
    Qk = interp1(R.kq, R.Qf, ks(k)); c0 = R.Cl(pchip(R.Qg, R.W0, Qk)); c1 = R.Cl(pchip(R.Qg, R.W1, Qk));
    plot(ax, R.yr, c0, '-', 'Color', col(k, :), 'LineWidth', 1.4);
    plot(ax, R.yr(nS:end), c1(nS:end), '--', 'Color', col(k, :), 'LineWidth', 1.2);
    i85 = find(abs(R.yr - 1985) < 1e-6);
    say(lg, '%s: caused share %.2f (Q %.4f): Cl 1975 %.0f, 1985 %.0f, 1995 %.0f, 2011.5 with the schedule %.0f, with the wells shut %.0f mg/L\n', nm, ks(k), Qk, ...
        c0(abs(R.yr - 1975) < 1e-6), c0(i85), c0(abs(R.yr - 1995) < 1e-6), c0(end), c1(end));
end
plot(ax, R.yr(nS), R.Cl(R.target), 'o', 'MarkerSize', 6.5, 'MarkerFaceColor', pal.ink, 'MarkerEdgeColor', 'w');
set(ax, 'XLim', [1965 2012], 'YLim', [0 3600], 'XTick', 1970:10:2010); grid(ax, 'on');
finishAxes(ax, L(R, 'Year', 'Viti'), L(R, 'Pumped Cl (mg/L)', 'Cl i pompuar (mg/L)'), false); panelLabel(ax, 'a', 1.7);
it = cell(1, 5); for k = 1:5, it{k} = legendItem('line', sprintf('\\kappa = %.2f', ks(k)), col(k, :), '-', 1.4); end
drawLegend(fig, [2.2 4.7 2.4 2.2], it, 5, 2.4);
ax = newAxes(fig, [10.2, 1.4, 5.5, 5.6]);
t = R.yr(R.dsteps); p = R.dsteps <= nS; f = R.dsteps >= nS;
plot(ax, [1965 2012], R.U0 * [1 1], '-', 'Color', pal.muted, 'LineWidth', 0.9);
plot(ax, t(p), R.U(p, 1, 1), '-', 'Color', pal.blue, 'LineWidth', 1.6);
plot(ax, t(f), R.U(f, 1, 1), '-', 'Color', pal.blue, 'LineWidth', 1.6);
plot(ax, t(f), R.U(f, 1, 2), '--', 'Color', pal.orange, 'LineWidth', 1.6);
plot(ax, R.yr(nS) * [1 1], [0 0.3], ':', 'Color', pal.ink2, 'LineWidth', 0.9);
set(ax, 'XLim', [1965 2012], 'YLim', [0 0.3], 'XTick', 1970:10:2010); grid(ax, 'on');
finishAxes(ax, L(R, 'Year of the record', 'Viti i regjistrit'), L(R, 'Expected posterior sd of \kappa', 'Sd aposteriori e pritur e \kappa'), false); panelLabel(ax, 'b', 1.7);
drawLegend(fig, [1.5 7.75 14.2 0.42], {legendItem('line', L(R, 'pumping schedule', 'orari i pompimit'), pal.blue, '-', 1.6), ...
    legendItem('line', L(R, 'wells shut after the sample', 'puset e mbyllura pas mostrës'), pal.orange, '--', 1.6), ...
    legendItem('line', L(R, 'no record', 'pa regjistër'), pal.muted, '-', 0.9), legendItem('marker', L(R, 'the 2001 sample', 'mostra e 2001'), pal.ink, 'o', 6, 'w')}, 1, L(R, [3.5 5.1 2.3 2.9], [3.3 5.4 2.5 2.6]));
[u, i] = min(R.U(p, 1, 1)); tp = t(p);
say(lg, '%s: no record: sd %.3f; best past year %.1f: sd %.3f\n', nm, R.U0, tp(i), u);
for y = [1970 1975 1980 1985 1990 1995 2000 2004 2006.5 2009 2011.5]
    i = find(abs(t - y) < 1e-6); say(lg, '%s: record at %.1f: expected sd with the schedule %.3f (prior P2 %.3f); with the wells shut %.3f (%.3f)\n', nm, y, R.U(i, 1, 1), R.U(i, 2, 1), R.U(i, 1, 2), R.U(i, 2, 2));
end
saveFigure(fig, out, nm, lg);
end

function figCoverage(R, out, nm, lg)
% (a) nine truths: 90 % interval of the caused share under the flat prior P2 and the answer-flat prior P4, from the
% sample alone and with the 1985 record; (b) truths that are not uniform: uniform-field analysis against shape-aware.
pal = palette(); fig = newFigure(16, 8.3);
ax = newAxes(fig, [1.9, 1.4, 6.0, 5.6]);
plot(ax, [0 1], [0 1], '-', 'Color', pal.muted, 'LineWidth', 0.8);
jj = [2 4]; off = [-0.022 -0.008 0.008 0.022]; n = 0;
for r = 1:2
    for a = 1:2
        j = jj(a); n = n + 1; c = priorColor(j); if r == 1, c = 0.55 + 0.45 * c; end
        for t = 1:numel(R.kt)
            plot(ax, R.kt(t) + off(n) * [1 1], squeeze(R.iv(j, t, r, [1 3])), '-', 'Color', c, 'LineWidth', ifelse(r == 1, 2.2, 1.6));
            if r == 2, plot(ax, R.kt(t) + off(n), R.iv(j, t, r, 2), 'o', 'MarkerSize', 3, 'MarkerFaceColor', c, 'MarkerEdgeColor', c); end
        end
    end
end
set(ax, 'XLim', [0.05 1], 'YLim', [0 1], 'XTick', 0.15:0.2:0.95); grid(ax, 'on');
finishAxes(ax, L(R, 'True caused share', 'Pjesa e shkaktuar e vërtetë'), L(R, '90 % interval of \kappa', 'Intervali 90 % i \kappa'), false); panelLabel(ax, 'a', 1.7);
for r = 1:2
    for j = 1:5
        say(lg, '%s: %s, %s: coverage over nine truths %.2f (worst %.2f), mean width %.3f, mean |error| %.3f (worst %.3f)\n', nm, R.prn{j}, ...
            ifelse(r == 1, 'sample only', 'with the 1985 record'), mean(R.cov(j, :, r)), min(R.cov(j, :, r)), mean(R.wid(j, :, r)), mean(R.err(j, :, r)), max(R.err(j, :, r)));
    end
end
ax = newAxes(fig, [9.9, 1.4, 5.8, 5.6]);
if isfield(R, 'mis')
    [kt, o] = sort(R.shapes.kF); nt = numel(kt); sa = 1 + R.bh.sD;
    for i = 1:nt
        k = o(i);
        plot(ax, i - 0.17 * [1 1], squeeze(R.mis(k, [3 5], 1)), '-', 'Color', pal.ink2, 'LineWidth', 1.5);
        plot(ax, i + 0.17 * [1 1], squeeze(R.mis(k, [3 5], sa)), '-', 'Color', pal.blue, 'LineWidth', 1.5);
    end
    plot(ax, 1:nt, kt, 'o', 'MarkerSize', 3.6, 'MarkerFaceColor', pal.orange, 'MarkerEdgeColor', 'w', 'LineWidth', 0.4);
    set(ax, 'XLim', [0 nt + 1], 'YLim', [0 1], 'XTick', []); grid(ax, 'on');
    for s = 1:size(R.mis, 3)
        cv = R.shapes.kF' >= R.mis(:, 3, s) & R.shapes.kF' <= R.mis(:, 5, s);
        say(lg, '%s: %d non-uniform truths, analysis %d (1 uniform field; then spread/length %s): 90 %% interval covers %d; mean width %.3f; mean |error| %.3f\n', nm, nt, s, ...
            mat2str(R.pars'), nnz(cv), mean(R.mis(:, 5, s) - R.mis(:, 3, s)), mean(abs(R.mis(:, 1, s) - R.shapes.kF')));
    end
end
finishAxes(ax, L(R, 'Truths that are not uniform, sorted', 'Të vërteta jouniforme, të renditura'), '', false); panelLabel(ax, 'b', 1.0);
drawLegend(fig, [1.7 7.3 7.0 0.9], {legendItem('line', L(R, 'P2, sample only', 'P2, vetëm mostra'), 0.55 + 0.45 * priorColor(2), '-', 2.2), ...
    legendItem('line', L(R, 'P4, sample only', 'P4, vetëm mostra'), 0.55 + 0.45 * priorColor(4), '-', 2.2), ...
    legendItem('line', L(R, 'P2, with record', 'P2, me regjistër'), priorColor(2), '-', 1.6), legendItem('line', L(R, 'P4, with record', 'P4, me regjistër'), priorColor(4), '-', 1.6)}, 2, [3.5 3.5]);
drawLegend(fig, [9.7 7.3 6.3 0.9], {legendItem('line', L(R, 'uniform-field analysis', 'analizë me fushë uniforme'), pal.ink2, '-', 1.5), ...
    legendItem('line', L(R, 'shape-aware analysis', 'analizë që njeh formën'), pal.blue, '-', 1.5)}, 2, 6.3);
drawLegend(fig, [13.2 1.6 2.4 0.42], {legendItem('marker', L(R, 'truth', 'e vërteta'), pal.orange, 'o', 4, 'w')}, 1, 2.4);
saveFigure(fig, out, nm, lg);
end

function figBorehole(R, out, nm, lg)
% One more sample today from a borehole anywhere in the section: expected posterior sd of the caused share with
% (a) a uniform relic field and (b) the shape unknown too; (c) the share of the shape variance of the answer that
% the sample removes at the reference inflow (closed form); (d) posterior sd at the reference truth for data sets.
s = R.s; pal = palette(); cfg = R.cfg; bh = R.bh; N = numel(R.M.xs); sD = bh.sD; xs = R.M.xs; zs = R.M.zs;
ed = [-Inf 0.05 0.08 0.11 0.14 0.17 0.20 0.23 Inf]; cm = flipud(sequential(pal, numel(ed) - 1));
e2 = [-Inf 0.05 0.15 0.30 0.45 0.60 Inf]; c2 = sequential(pal, numel(e2) - 1);
fig = newFigure(16, 19.9);
v = {bh.Uu, bh.U1(1:N, sD), bh.r2(:, sD)};
tt = {L(R, 'uniform relic field, inflow unknown', 'fushë relikte uniforme, prurja e panjohur'), ...
      sprintf(L(R, 'inflow and shape unknown (spread %.1f, length %d m)', 'prurja dhe forma të panjohura (shpërhapje %.1f, gjatësi %d m)'), R.pars(sD, :)), ...
      L(R, 'share of the shape variance of \kappa removed, at Q_X', 'pjesa e variancës së formës të \kappa që hiqet, në Q_X')};
nmB = 'ABC';
for k = 1:3
    ax = newAxes(fig, [1.6, 15.5 - (k - 1) * 3.15 - (k == 3) * 0.95, 13.9, 2.45]);
    if k < 3, drawClasses(ax, s, v{k}, ed, cm); else, drawClasses(ax, s, v{k}, e2, c2); end
    drawBoxes(ax, cfg, pal);
    for b = 1:numel(bh.cells)
        c = bh.cells(b);
        plot(ax, xs(c) / 1000, zs(c), 'o', 'MarkerSize', 6.5, 'MarkerFaceColor', 'w', 'MarkerEdgeColor', pal.ink, 'LineWidth', 1.1);
        sg = 1 - 2 * (b == 1 && abs(xs(c) - xs(bh.cells(3))) < 250);        % A and C are neighbours: A is labelled on its left
        text(ax, xs(c) / 1000 + sg * 0.07, zs(c) + 2 * (zs(c) < 4), nmB(b), 'FontSize', fs(8.5), 'FontWeight', 'bold', 'Color', pal.ink, 'BackgroundColor', 'w', 'Margin', 0.5, ...
            'VerticalAlignment', 'middle', 'HorizontalAlignment', ifelse(sg > 0, 'left', 'right'));
    end
    finishAxes(ax, ifelse(k == 3, L(R, 'Distance from the shore (km)', 'Largësia nga bregu (km)'), ''), L(R, 'Depth (m)', 'Thellësia (m)'), true);
    set(ax, 'XLim', [0 s.xe(end) / 1000], 'YLim', [0 s.ze(end)], 'YDir', 'reverse', 'YTick', [0 40 80]);
    if k < 3, set(ax, 'XTickLabel', {}); end
    text(ax, s.xe(end) / 1000 - 0.08, s.ze(end) - 4, tt{k}, 'HorizontalAlignment', 'right', ...
        'VerticalAlignment', 'bottom', 'FontSize', fs(8.5), 'Color', pal.ink, 'BackgroundColor', 'w', 'Margin', 1);
    panelLabel(ax, char('a' + k - 1), 1.3);
    [vb, cb] = min(v{k}); if k == 3, [vb, cb] = max(v{k}); end
    say(lg, '%s: %s: best cell x %.0f m, z %.0f m: %.3f; median over the cells %.3f; cells in the first class of the key: %d\n', nm, tt{k}, xs(cb), zs(cb), vb, median(v{k}), ...
        ifelse(k < 3, nnz(v{k} < ed(2)), nnz(v{k} >= e2(end - 1))));
end
classBar(fig, [6.4, 18.75, 8.6, 0.3], cm, {'0.05', '0.08', '0.11', '0.14', '0.17', '0.20', '0.23'}, L(R, 'Expected posterior sd of \kappa', 'Sd aposteriori e pritur e \kappa'));
classBar(fig, [7.4, 11.5, 7.2, 0.3], c2, {'0.05', '0.15', '0.30', '0.45', '0.60'}, L(R, 'Share removed', 'Pjesa e hequr'));
q = [1 2 4 6 7 8 9];
lb = {L(R, 'the 2001 sample alone', 'vetëm mostra e 2001'), L(R, 'and the 1985 record', 'dhe regjistri i 1985'), L(R, 'and six records 1970-1995', 'dhe gjashtë regjistra 1970-1995'), ...
      L(R, 'and a record in 2011.5, wells shut', 'dhe një regjistër në 2011.5, puset mbyllur'), L(R, 'and borehole A today', 'dhe shpimi A sot'), L(R, 'and boreholes A and B today', 'dhe shpimet A e B sot'), ...
      L(R, 'and the 1985 record with borehole C', 'dhe regjistri i 1985 me shpimin C')};
ax = newAxes(fig, [7.2, 1.3, 8.4, 4.6]); nq = numel(q);
for i = 1:nq
    y = nq + 1 - i; u = R.TS(q(i), 2, 2, 1); w = R.TS(q(i), 2, 2, 1 + sD);
    plot(ax, [u w], [y y], '-', 'Color', pal.refGray, 'LineWidth', 1.0);
    plot(ax, u, y, 's', 'MarkerSize', 6, 'MarkerFaceColor', pal.ink2, 'MarkerEdgeColor', 'w');
    plot(ax, w, y, 'o', 'MarkerSize', 6.5, 'MarkerFaceColor', pal.blue, 'MarkerEdgeColor', 'w');
    text(-0.012, y, lb{i}, 'Parent', ax, 'FontSize', fs(8.5), 'HorizontalAlignment', 'right', 'VerticalAlignment', 'middle', 'Clipping', 'off');
    say(lg, '%s: reference truth, %s: posterior sd of the caused share, uniform field %.3f (mean %.3f); shape unknown %.3f (mean %.3f)\n', nm, lb{i}, u, R.TS(q(i), 1, 2, 1), w, R.TS(q(i), 1, 2, 1 + sD));
end
set(ax, 'XLim', [0 0.3], 'YLim', [0.4 nq + 0.6], 'YTick', 1:nq, 'YTickLabel', {}); grid(ax, 'on');
finishAxes(ax, L(R, 'Posterior sd of \kappa at the reference truth', 'Sd aposteriori e \kappa në të vërtetën e referencës'), '', false); panelLabel(ax, 'd', 6.2);
drawLegend(fig, [7.3 6.1 8.3 0.42], {legendItem('marker', L(R, 'uniform field assumed', 'fushë uniforme e supozuar'), pal.ink2, 's', 6, 'w'), ...
    legendItem('marker', L(R, 'shape unknown', 'forma e panjohur'), pal.blue, 'o', 6.5, 'w')}, 1, [4.6 3.7]);
for b = 1:numel(bh.cells)
    c = bh.cells(b); say(lg, '%s: borehole %s: x %.0f m, z %.0f m, inside the low-K zone: %d; Cl there at the reference truth %.0f mg/L\n', nm, nmB(b), xs(c), zs(c), any(R.M.idx == c), R.Cl(R.M.P(R.iQX).cB(c)));
end
pX = R.M.P(R.iQX); xz = xs(R.M.idx); xz = xz(:); far = xz >= 2000;
say(lg, '%s: reference truth: natural counterpart of the well sample %.0f mg/L; share of the lever that lies in the zone cells 2.0-3.0 km from the shore: natural lever %.3f, pumped lever %.3f, water at A %.3f, at B %.3f, at C %.3f\n', nm, ...
    R.Cl(pX.Gn), sum(pX.vN(far)) / sum(pX.vN), sum(pX.vP(far)) / sum(pX.vP), sum(pX.VB(far, bh.cells(1))) / sum(pX.VB(:, bh.cells(1))), ...
    sum(pX.VB(far, bh.cells(2))) / sum(pX.VB(:, bh.cells(2))), sum(pX.VB(far, bh.cells(3))) / sum(pX.VB(:, bh.cells(3))));
saveFigure(fig, out, nm, lg);
end

function figBridge(R, out, nm, lg)
% From the first part (version 1) to the second (version 2): (a) the manifold of the sample in the two parts;
% (b) mean and 5-95 % interval of the caused share under the priors P1 to P3 in the two parts, with the 2001 sample
% alone and with the 1985 record (steps 0 and 4 of tr2_bridge).
pal = palette(); fig = newFigure(16, 8.6); Br = load(fullfile(fileparts(out), 'tr2_bridge.mat'));
c1 = pal.ink2; c2 = pal.blue;
ax = newAxes(fig, [1.9, 1.4, 6.3, 5.6]);
plot(ax, 2.8 * [1 1], [0 1], ':', 'Color', pal.muted, 'LineWidth', 0.9);
plot(ax, R.Qg, R.kg, '-', 'Color', c2, 'LineWidth', 1.5);
plot(ax, R.Qg, R.kg, 'o', 'MarkerSize', 3.4, 'MarkerFaceColor', c2, 'MarkerEdgeColor', 'w', 'LineWidth', 0.4);
plot(ax, Br.Q1, Br.k1, 's', 'MarkerSize', 7.5, 'MarkerFaceColor', 'none', 'MarkerEdgeColor', c1, 'LineWidth', 1.1);
logQ(ax); set(ax, 'YLim', [0 1]);
text(2.72, 0.93, L(R, 'version 1 ends', 'versioni 1 mbaron'), 'Parent', ax, 'FontName', 'Helvetica', 'FontSize', fs(8), 'Color', pal.ink2, ...
     'HorizontalAlignment', 'right', 'VerticalAlignment', 'middle');
finishAxes(ax, L(R, 'Freshwater inflow Q (m^2/d)', 'Prurja e ujit të ëmbël Q (m^2/d)'), L(R, 'Caused share \kappa', 'Pjesa e shkaktuar \kappa'), false); panelLabel(ax, 'a', 1.7);
say(lg, '%s: manifold of version 1: %d inflows from %.4f to %.4f m2/d, caused share %.3f to %.3f; version 2: %d inflows from %.4f to %.4f m2/d, caused share %.3f to %.3f\n', nm, ...
    numel(Br.Q1), Br.Q1(1), Br.Q1(end), Br.k1(1), Br.k1(end), numel(R.Qg), R.Qg(1), R.Qg(end), R.kg(1), R.kg(end));
say(lg, '%s: largest difference between the caused share of version 1 at its inflows and the curve of version 2: %.4f\n', nm, max(abs(Br.k1 - pchip(R.Qg, R.kg, Br.Q1))));
ax = newAxes(fig, [10.1, 1.4, 5.6, 5.6]);
plot(ax, R.kX * [1 1], [3.55 6.5], '-', 'Color', pal.muted, 'LineWidth', 0.9);
plot(ax, R.kX * [1 1], [-0.2 2.65], '-', 'Color', pal.muted, 'LineWidth', 0.9);
y0 = [6.0 5.0 4.0; 2.3 1.3 0.3]; dn = {'sample alone', 'with the 1985 record'};
for r = 1:2
    for j = 1:3
        for v = 1:2
            s = ifelse(v == 1, 1, 5); c = ifelse(v == 1, c1, c2); y = y0(r, j) + ifelse(v == 1, 0.17, -0.17); b = squeeze(Br.B(s, j, r, :));
            plot(ax, b([3 4]), [y y], '-', 'Color', c, 'LineWidth', 1.8);
            if v == 1
                plot(ax, b(1), y, 's', 'MarkerSize', 5.5, 'MarkerFaceColor', 'w', 'MarkerEdgeColor', c, 'LineWidth', 1.1);
            else
                plot(ax, b(1), y, 'o', 'MarkerSize', 5.5, 'MarkerFaceColor', c, 'MarkerEdgeColor', 'w', 'LineWidth', 0.6);
            end
            say(lg, '%s: %s, %s, version %d: mean %.3f (sd %.3f), 5-95 %% [%.3f %.3f]\n', nm, Br.names{j}, dn{r}, v, b(1), b(2), b(3), b(4));
        end
    end
end
set(ax, 'XLim', [0 1], 'YLim', [-0.2 7.3], 'YTick', fliplr(reshape(y0', 1, [])), 'YTickLabel', {'P3', 'P2', 'P1', 'P3', 'P2', 'P1'}, 'XTick', 0:0.2:1);
set(ax, 'XGrid', 'on', 'YGrid', 'off');
text(0.985, 6.85, L(R, 'the 2001 sample alone', 'vetëm mostra e 2001'), 'Parent', ax, 'FontName', 'Helvetica', 'FontSize', fs(8), 'Color', pal.ink2, 'HorizontalAlignment', 'right');
text(0.985, 3.15, L(R, 'with the 1985 record', 'me regjistrin e 1985'), 'Parent', ax, 'FontName', 'Helvetica', 'FontSize', fs(8), 'Color', pal.ink2, 'HorizontalAlignment', 'right');
finishAxes(ax, L(R, 'Caused share \kappa', 'Pjesa e shkaktuar \kappa'), '', false); panelLabel(ax, 'b', 1.0);
drawLegend(fig, [1.7 7.85 14.2 0.42], {legendItem('marker', L(R, 'version 1: 10 inflows', 'versioni 1: 10 prurje'), 'w', 's', 6, c1), ...
    legendItem('marker', L(R, 'version 2: 24 inflows', 'versioni 2: 24 prurje'), c2, 'o', 6, 'w'), ...
    legendItem('line', L(R, 'truth of the test case', 'e vërteta e rastit'), pal.muted, '-', 0.9)}, 1, [4.2 4.2 4.2]);
saveFigure(fig, out, nm, lg);
end

function logQ(ax)
% Logarithmic axis of the freshwater inflow with plain tick labels.
t = [0.7 0.85 1 1.25 1.5 2 2.5 3 3.8];
set(ax, 'XScale', 'log', 'XLim', [0.68 3.95], 'XTick', t, 'XTickLabel', arrayfun(@(v) sprintf('%g', v), t, 'UniformOutput', false), ...
    'XMinorTick', 'off', 'XMinorGrid', 'off', 'YMinorGrid', 'off'); grid(ax, 'on'); set(ax, 'XMinorGrid', 'off', 'YMinorGrid', 'off');
end

function [x, y] = kdens(k, w)
% Weighted Gaussian kernel density of the values K with weights W on [0, 1].
x = linspace(0, 1, 400); k = k(:)'; w = w(:)';
h = max(0.012, 0.6 * sqrt(sum(w .* (k - sum(w .* k)) .^ 2)) * numel(k) ^ -0.2);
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
