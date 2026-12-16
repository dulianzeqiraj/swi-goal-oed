function pr_figs(which)
%PR_FIGS  Figures of the PR-GO-OED article from the result files out/*.mat.
%   1 the geometry of the risk under a disputed prior (two-facies example, E2)
%   2 random facies problems (E3)
%   3 the Fushe-Kuqe aquifer, the candidate wells and the designs
%   4 risks of the designs under each prior of the class (validation sample)
%   5 number of wells, and the dial between the averaged and the minimax design
%   GNU Octave without a display: xvfb-run -a octave --no-gui --eval "pr_figs"
%
%   Artwork: 190 mm wide, Arial 10 pt (axis titles 11 pt, panel labels 12 pt bold), lines of at least 0.5 pt,
%   colours of Okabe and Ito doubled by line style or marker. Written to figs/ as PDF (vector), PNG at 600 dpi
%   (figs/hires) and PNG at 300 dpi. Positions are in design units: the canvas is 16 units wide.
here = pr_setup(); out = fullfile(here, 'figs'); if ~exist(fullfile(out, 'hires'), 'dir'), mkdir(fullfile(out, 'hires')); end
if nargin < 1, which = 1:5; end
if exist('OCTAVE_VERSION', 'builtin') ~= 0
    warning('off', 'Octave:print:figure-too-large');
    if any(strcmp(available_graphics_toolkits(), 'qt')), graphics_toolkit('qt'); end
end
lg = fopen(fullfile(out, 'log_figs.txt'), ifelse(nargin < 1, 'w', 'a'));
figs = {'pr_fig1_concept', @figConcept; 'pr_fig2_study', @figStudy; 'pr_fig3_fk_map', @figMap; ...
        'pr_fig4_fk_risk', @figRisk; 'pr_fig5_fk_budget', @figBudget};
for k = which(:)'
    figs{k, 2}(fullfile(here, 'out'), out, figs{k, 1}, lg);
end
fclose(lg);
end

% ------------------------------------------------------------------------------------------------------------
function figConcept(din, out, nm, lg)
% The Bayes risk is concave in the prior, the estimate of a bet is its tangent, the robust design is flat.
L = load(fullfile(din, 'facies.mat')); W = L.W; pal = palette();
fig = newFigure(16, 8.1);
ax = newAxes(fig, [1.45 1.15 6.0 4.5]);
rho = W.rho; r1 = W.rho([1 end]);
plot(ax, rho, W.bayes_n, '-', 'Color', pal.blue, 'LineWidth', 1.6);
plot(ax, r1, W.plug, '--', 'Color', pal.orange, 'LineWidth', 1.3);
plot(ax, r1, W.mmn, '-.', 'Color', pal.purple, 'LineWidth', 1.3);
plot(ax, r1, W.mmr, '-', 'Color', pal.aqua, 'LineWidth', 1.6);
plot(ax, W.rho0, W.vn, 'o', 'MarkerSize', 6, 'MarkerFaceColor', pal.blue, 'MarkerEdgeColor', 'w');
plot(ax, r1(1), W.plug(1), 's', 'MarkerSize', 6, 'MarkerFaceColor', pal.orange, 'MarkerEdgeColor', 'w');
set(ax, 'XLim', [0.5 1], 'YLim', [0.29 0.40], 'XTick', 0.5:0.1:1, 'YTick', 0.30:0.02:0.40, 'YGrid', 'on');
finishAxes(ax, 'Correlation between the facies, \rho', 'Variance of the goal', false); panelLabel(ax, 'a', 1.15);
drawLegend(fig, [2.3 6.05 5.2 1.72], {legendItem('line', 'nominal wells, Bayes risk', pal.blue, '-', 1.6), ...
    legendItem('line', 'nominal wells, estimate of the bet', pal.orange, '--', 1.3), ...
    legendItem('line', 'nominal wells, robust estimate', pal.purple, '-.', 1.3), ...
    legendItem('line', 'robust wells, robust estimate', pal.aqua, '-', 1.6)}, 4, 5.2);
ax = newAxes(fig, [9.45 1.15 6.0 4.5]);
plot(ax, rho, W.bet, '-', 'Color', pal.orange, 'LineWidth', 1.6);
plot(ax, rho, W.betmm, '-.', 'Color', pal.purple, 'LineWidth', 1.3);
plot(ax, r1, W.Rr * [1 1], '-', 'Color', pal.aqua, 'LineWidth', 1.6);
plot(ax, rho, W.opt, ':', 'Color', pal.ink2, 'LineWidth', 1.3);
yl = [0.29 0.46];
for q = 1:numel(W.switch), plot(ax, W.switch(q) * [1 1], yl, '-', 'Color', pal.refGray, 'LineWidth', 0.6); end
set(ax, 'XLim', [0.5 1], 'YLim', yl, 'XTick', 0.5:0.1:1, 'YTick', 0.30:0.04:0.46, 'YGrid', 'on');
edges = [0.5 W.switch 1]; nc = W.ncoarse(arrayfun(@(e) find(rho >= e, 1), 0.5 * (edges(1:end - 1) + edges(2:end))));
for q = 1:numel(nc)
    text(0.5 * (edges(q) + edges(q + 1)), 0.452, sprintf('%d', nc(q)), 'Parent', ax, 'FontName', fontName(), 'FontSize', fs(8), ...
         'HorizontalAlignment', 'center', 'Color', pal.ink2);
end
finishAxes(ax, 'Correlation on which the analyst bets', 'Largest variance over the class', false); panelLabel(ax, 'b', 1.15);
drawLegend(fig, [10.3 6.05 5.2 1.72], {legendItem('line', 'wells and estimate of the bet', pal.orange, '-', 1.6), ...
    legendItem('line', 'wells of the bet, robust estimate', pal.purple, '-.', 1.3), ...
    legendItem('line', 'robust wells, robust estimate', pal.aqua, '-', 1.6), ...
    legendItem('line', 'variance if the bet were right', pal.ink2, ':', 1.3)}, 4, 5.2);
say(lg, 'fig 1: nominal wells %s, robust wells %s, switches at %s, variance %0.4f / %0.4f / %0.4f\n', mat2str(W.Sn), mat2str(W.Sr), mat2str(W.switch, 3), W.vn, max(W.plug), W.Rr);
saveFigure(fig, out, nm, lg);
end

% ------------------------------------------------------------------------------------------------------------
function figStudy(din, out, nm, lg)
% Random facies problems: what the bet costs, and how near cheaper designs come to the optimum.
L = load(fullfile(din, 'facies.mat')); X = L.X; pal = palette(); n = X.nrep; p = ((1:n) - 0.5) / n * 100;
fig = newFigure(16, 7.9);
ax = newAxes(fig, [1.45 1.15 6.0 4.3]);
plot(ax, p, sort(X.total), '-', 'Color', pal.orange, 'LineWidth', 1.6);
plot(ax, p, sort(X.est), '--', 'Color', pal.purple, 'LineWidth', 1.3);
plot(ax, p, sort(X.des), '-.', 'Color', pal.blue, 'LineWidth', 1.3);
plot(ax, p, sort(X.price), ':', 'Color', pal.aqua, 'LineWidth', 1.6);
set(ax, 'XLim', [0 100], 'YLim', [0.98 2.2], 'XTick', 0:20:100, 'YTick', 1:0.2:2.2, 'YGrid', 'on');
finishAxes(ax, 'Problems (%), sorted', 'Ratio of variances', false); panelLabel(ax, 'a', 1.15);
drawLegend(fig, [2.3 5.85 5.2 1.72], {legendItem('line', 'bet over robust optimum, worst case', pal.orange, '-', 1.6), legendItem('line', 'of which: the estimate', pal.purple, '--', 1.3), ...
    legendItem('line', 'of which: the wells', pal.blue, '-.', 1.3), legendItem('line', 'price of the robust wells, nominal prior', pal.aqua, ':', 1.6)}, 4, 5.2);
ax = newAxes(fig, [9.45 1.15 6.0 4.3]);
plot(ax, p, sort(X.envbound), '-', 'Color', pal.ink2, 'LineWidth', 1.3);
plot(ax, p, sort(X.avg), '--', 'Color', pal.orange, 'LineWidth', 1.3);
plot(ax, p, sort(X.eig), '-.', 'Color', pal.purple, 'LineWidth', 1.3);
plot(ax, p, 1 ./ sort(X.relax, 'descend'), ':', 'Color', pal.blue, 'LineWidth', 1.6);
set(ax, 'XLim', [0 100], 'YLim', [0.9 1.3], 'XTick', 0:20:100, 'YTick', 0.9:0.1:1.3, 'YGrid', 'on');
finishAxes(ax, 'Problems (%), sorted', 'Ratio to the robust optimum', false); panelLabel(ax, 'b', 1.15);
drawLegend(fig, [10.3 5.85 5.2 1.72], {legendItem('line', 'bound of the envelope design', pal.ink2, '-', 1.3), legendItem('line', 'design for the averaged prior', pal.orange, '--', 1.3), ...
    legendItem('line', 'design of max-min information gain', pal.purple, '-.', 1.3), legendItem('line', 'lower bound of the relaxation', pal.blue, ':', 1.6)}, 4, 5.2);
say(lg, 'fig 2: %d problems; medians: total %.3f, estimate %.3f, wells %.3f, price %.3f\n', n, median(X.total), median(X.est), median(X.des), median(X.price));
saveFigure(fig, out, nm, lg);
end

% ------------------------------------------------------------------------------------------------------------
function figMap(din, out, nm, lg)
% The aquifer: facies of the zones, the area below the critical head, the candidate wells and three designs.
O = load(fullfile(din, 'fk.mat')); M = O.map; pal = palette();
Z = M.Z; C = zeros(size(Z)); in = Z > 0; C(in) = O.zfac(Z(in)); low = in & M.H0 < M.hcrit; C(low) = C(low) + 2;
cmap = [1 1 1; 0.96 0.90 0.78; 0.90 0.89 0.86; 0.62 0.77 0.96; 0.42 0.62 0.90];
fig = newFigure(16, 10.6); wmap = 4.05; hmap = wmap * (max(M.ys) - min(M.ys)) / (max(M.xs) - min(M.xs));
D = {O.ens.designs(1, :), O.ens.designs(3, :), O.ens.designs(5, :)}; ttlS = {'published wells', 'nominal design', 'robust design'};
mk = {'^', 's', 'o'}; col = {pal.ink2, pal.orange, pal.aqua};
for q = 1:3
    ax = newAxes(fig, [1.25 + (q - 1) * 4.95, 1.15, wmap, hmap]);
    image(ax, M.xs, M.ys, reshape(cmap(C + 1, :), [size(C) 3])); set(ax, 'YDir', 'normal');
    plot(ax, O.xy(:, 1), O.xy(:, 2), 'o', 'MarkerSize', 3.2, 'MarkerFaceColor', 'w', 'MarkerEdgeColor', pal.ink2, 'LineWidth', 0.5);
    S = D{q};
    plot(ax, O.xy(S, 1), O.xy(S, 2), mk{q}, 'MarkerSize', 7.5, 'MarkerFaceColor', col{q}, 'MarkerEdgeColor', pal.ink, 'LineWidth', 0.7);
    for j = 1:numel(S)
        dx = 0.9; al = 'left'; if O.xy(S(j), 1) > 0.62 * max(M.xs), dx = -0.9; al = 'right'; end
        text(O.xy(S(j), 1) + dx, O.xy(S(j), 2), O.id{S(j)}, 'Parent', ax, 'FontName', fontName(), 'FontSize', fs(8), 'HorizontalAlignment', al, ...
             'VerticalAlignment', 'middle', 'Color', pal.ink, 'BackgroundColor', 'none');
    end
    set(ax, 'XLim', [min(M.xs) max(M.xs)], 'YLim', [min(M.ys) max(M.ys)], 'XTick', 0:10:20, 'YTick', 0:10:50);
    finishAxes(ax, 'East (km)', ifelse(q == 1, 'North (km)', ''), true); panelLabel(ax, char('a' + q - 1), 0.9); ttl(ax, ['      ' ttlS{q}]);
    say(lg, 'fig 3 (%s): %s\n', ttlS{q}, strjoin(O.id(S)', ' '));
end
drawLegend(fig, [1.1 0.05 14.8 0.42], {legendItem('patch', 'coarse', cmap(2, :), '-', 1, pal.muted), legendItem('patch', 'medium', cmap(3, :), '-', 1, pal.muted), ...
    legendItem('patch', 'head below 1 m (coarse)', cmap(4, :), '-', 1, pal.muted), legendItem('patch', 'head below 1 m (medium)', cmap(5, :), '-', 1, pal.muted), ...
    legendItem('marker', 'candidate well', [1 1 1], 'o', 4, pal.ink2)}, 1, [2.1 2.2 4.1 4.3 3.0]);
saveFigure(fig, out, nm, lg);
end

% ------------------------------------------------------------------------------------------------------------
function figRisk(din, out, nm, lg)
% Standard error of the intruded area under each prior of the class, on the validation sample.
O = load(fullfile(din, 'fk.mat')); E = O.ens; pal = palette(); K = O.K; x = 1:K;
fig = newFigure(16, 9.6);
ax = newAxes(fig, [1.45 3.55 13.9 4.3]);
lin = E.linB(3, :); yl = [floor(min([E.mmB(5, :) E.plugB(3, :)]) - 0.6), ceil(max([E.plugB(3, :) E.mmB(5, :)]) + 0.6)];
plot(ax, [0.4 K + 0.6], E.rep(3) * [1 1], '--', 'Color', pal.orange, 'LineWidth', 1.0);
plot(ax, [0.4 K + 0.6], E.mmA(5) * [1 1], '-', 'Color', pal.aqua, 'LineWidth', 1.0);
plot(ax, x, E.plugB(1, :), '^', 'MarkerSize', 5.5, 'MarkerFaceColor', pal.refGray, 'MarkerEdgeColor', pal.ink2, 'LineWidth', 0.6);
plot(ax, x, E.plugB(3, :), 's', 'MarkerSize', 6.5, 'MarkerFaceColor', pal.orange, 'MarkerEdgeColor', 'w', 'LineWidth', 0.6);
plot(ax, x, E.mmB(3, :), 'd', 'MarkerSize', 6, 'MarkerFaceColor', pal.purple, 'MarkerEdgeColor', 'w', 'LineWidth', 0.6);
plot(ax, x, E.mmB(5, :), 'o', 'MarkerSize', 6.5, 'MarkerFaceColor', pal.aqua, 'MarkerEdgeColor', 'w', 'LineWidth', 0.6);
yl(2) = max(yl(2), ceil(max(E.plugB(1, :)) + 0.5));
set(ax, 'XLim', [0.4 K + 0.6], 'YLim', yl, 'XTick', x, 'XTickLabel', repmat({''}, 1, K), 'YGrid', 'on');
finishAxes(ax, '', 'Standard error of the area (km^2)', false); panelLabel(ax, 'a', 1.15);
drawLegend(fig, [1.6 8.25 14.0 0.9], {legendItem('marker', 'published wells, nominal estimate', pal.refGray, '^', 5.5, pal.ink2), ...
    legendItem('marker', 'nominal design, nominal estimate', pal.orange, 's', 6.5), legendItem('marker', 'nominal design, robust estimate', pal.purple, 'd', 6), ...
    legendItem('marker', 'robust design, robust estimate', pal.aqua, 'o', 6.5), legendItem('line', 'reported by the nominal analysis', pal.orange, '--', 1.0), ...
    legendItem('line', 'guarantee of the robust design', pal.aqua, '-', 1.0)}, 2, [5.2 4.9 4.6]);
ax2 = newAxes(fig, [1.45 1.75 13.9 1.25]);
bar(ax2, x, E.lam(5, :), 0.55, 'FaceColor', pal.aqua, 'EdgeColor', 'none');
set(ax2, 'XLim', [0.4 K + 0.6], 'YLim', [0 1], 'XTick', x, 'XTickLabel', repmat({''}, 1, K), 'YTick', [0 0.5 1], 'YGrid', 'on');
finishAxes(ax2, '', 'Weight', false); panelLabel(ax2, 'b', 1.15);
rows = {'mean', 'length (km)', 'correlation'}; yy = [-0.42 -0.78 -1.14];
for r = 1:3
    text(0.25, yy(r), rows{r}, 'Parent', ax2, 'FontName', fontName(), 'FontSize', fs(8), 'HorizontalAlignment', 'right', 'Clipping', 'off', 'Color', pal.ink2);
    for j = 1:K
        switch r
            case 1, sx = ifelse(O.zonal(j) > 0, 'zonal', 'interp.');
            case 2, sx = sprintf('%g', O.Lc(j));
            otherwise, sx = sprintf('%.1f', O.rho(j));
        end
        text(j, yy(r), sx, 'Parent', ax2, 'FontName', fontName(), 'FontSize', fs(8), 'HorizontalAlignment', 'center', 'Clipping', 'off', 'Color', pal.ink);
    end
end
say(lg, 'fig 4: reported %.2f; nominal worst %.2f; robust worst %.2f (guarantee %.2f); published worst %.2f; linearised estimate worst %.2f\n', ...
    E.rep(3), max(E.plugB(3, :)), max(E.mmB(5, :)), E.mmA(5), max(E.plugB(1, :)), max(lin));
saveFigure(fig, out, nm, lg);
end

% ------------------------------------------------------------------------------------------------------------
function figBudget(din, out, nm, lg)
% Number of wells, and the dial between the averaged and the minimax design.
O = load(fullfile(din, 'fk.mat')); B = O.bud; Dl = O.dial; pal = palette();
fig = newFigure(16, 8.1);
ax = newAxes(fig, [1.45 1.15 6.0 4.5]);
plot(ax, B.k, B.nom(:, 1), '--', 'Color', pal.orange, 'LineWidth', 1.0);
plot(ax, B.k, B.nom(:, 2), '-s', 'Color', pal.orange, 'LineWidth', 1.5, 'MarkerSize', 5, 'MarkerFaceColor', pal.orange, 'MarkerEdgeColor', 'w');
plot(ax, B.k, B.rob(:, 2), '-o', 'Color', pal.aqua, 'LineWidth', 1.5, 'MarkerSize', 5, 'MarkerFaceColor', pal.aqua, 'MarkerEdgeColor', 'w');
plot(ax, B.k, B.lb, ':', 'Color', pal.blue, 'LineWidth', 1.6);
yl = [floor(min(B.lb)) - 1, ceil(max(B.nom(:, 2))) + 1];
set(ax, 'XLim', [0.7 max(B.k) + 0.3], 'YLim', yl, 'XTick', B.k, 'YGrid', 'on');
finishAxes(ax, 'Number of wells', 'Standard error of the area (km^2)', false); panelLabel(ax, 'a', 1.15);
drawLegend(fig, [2.3 6.05 5.2 1.72], {legendItem('line', 'nominal design, reported', pal.orange, '--', 1.0), lm(legendItem('linemarker', 'nominal design, worst case', pal.orange, '-', 1.5), 's', pal.orange), ...
    lm(legendItem('linemarker', 'robust design, worst case', pal.aqua, '-', 1.5), 'o', pal.aqua), legendItem('line', 'bound for any design', pal.blue, ':', 1.6)}, 4, 5.2);
ax = newAxes(fig, [9.45 1.15 6.0 4.5]); nd = numel(Dl.delta); xx = 1:nd;
plot(ax, xx, Dl.R(1, :), '-^', 'Color', pal.ink2, 'LineWidth', 1.3, 'MarkerSize', 5, 'MarkerFaceColor', pal.ink2, 'MarkerEdgeColor', 'w');
plot(ax, xx, Dl.R(2, :), '-s', 'Color', pal.orange, 'LineWidth', 1.3, 'MarkerSize', 5, 'MarkerFaceColor', pal.orange, 'MarkerEdgeColor', 'w');
plot(ax, xx, Dl.R(3, :), '-o', 'Color', pal.aqua, 'LineWidth', 1.5, 'MarkerSize', 5, 'MarkerFaceColor', pal.aqua, 'MarkerEdgeColor', 'w');
lab = cell(1, nd); for q = 1:nd, lab{q} = sprintf('%g', Dl.delta(q)); end
yl2 = [floor(min(Dl.R(:)) * 2) / 2 - 0.25, ceil(max(Dl.R(:)) * 2) / 2 + 0.25];
set(ax, 'XLim', [0.6 nd + 0.4], 'YLim', yl2, 'XTick', xx, 'XTickLabel', lab, 'YGrid', 'on');
finishAxes(ax, 'Radius \delta of the distrust', 'Robust standard error (km^2)', false); panelLabel(ax, 'b', 1.15);
drawLegend(fig, [10.3 6.47 5.2 1.3], {lm(legendItem('linemarker', 'design for the averaged prior', pal.ink2, '-', 1.3), '^', pal.ink2), ...
    lm(legendItem('linemarker', 'nominal design', pal.orange, '-', 1.3), 's', pal.orange), lm(legendItem('linemarker', 'robust design', pal.aqua, '-', 1.5), 'o', pal.aqua)}, 3, 5.2);
say(lg, 'fig 5: wells %s; nominal worst %s; robust worst %s; bound %s\n', mat2str(B.k), mat2str(B.nom(:, 2)', 4), mat2str(B.rob(:, 2)', 4), mat2str(B.lb, 4));
saveFigure(fig, out, nm, lg);
end

% ------------------------------------------------------------------------------------------------------------
function it = lm(it, marker, face)
% Adds the marker of a 'linemarker' legend entry.
it.marker = marker; it.mface = face;
end

function drawLegendAuto(fig, x0, y0, items, nRows, rowH)
% Legend without a frame whose column widths follow the longest label of each column (design units).
if nargin < 6, rowH = 0.42; end
nCols = ceil(numel(items) / nRows); w = zeros(1, nCols);
for k = 1:numel(items)
    c = floor((k - 1) / nRows) + 1;
    lab = regexprep(items{k}.label, '\\[a-zA-Z]+', 'x'); lab = regexprep(lab, '[_^{}]', '');
    nch = sum(double(lab) < 128 | double(lab) >= 192);      % characters, not UTF-8 bytes
    w(c) = max(w(c), 1.05 + 0.148 * nch);
end
drawLegend(fig, [x0, y0, sum(w), nRows * rowH], items, nRows, w);
end

function H = helpers()
% Handles of the drawing helpers, for the figure script of the field site.
H = struct('newFigure', @newFigure, 'newAxes', @newAxes, 'finishAxes', @finishAxes, 'panelLabel', @panelLabel, 'legendItem', @legendItem, ...
           'drawLegend', @drawLegend, 'classBar', @classBar, 'ttl', @ttl, 'palette', @palette, 'sequential', @sequential, ...
           'diverging', @diverging, 'saveFigure', @saveFigure, 'say', @say, 'fs', @fs, 'endash', @endash, 'minusSign', @minusSign, ...
           'ifelse', @ifelse, 'fontName', @fontName, 'binIndex', @binIndex, 'drawLegendAuto', @drawLegendAuto, 'lm', @lm);
end

function classBar(fig, pos, cmap, labels, title, centred, above)
% Colour key with equal boxes. The labels stand under the edges between two boxes, or under the boxes (centred);
% the title stands to the left of the key, or above its left end (above).
if nargin < 6, centred = false; end
if nargin < 7, above = false; end
ax = axes('Parent', fig, 'Units', 'centimeters', 'Position', pos * scl()); hold(ax, 'on'); n = size(cmap, 1);
for k = 1:n
    patch('Parent', ax, 'XData', [k - 1, k, k, k - 1], 'YData', [0 0 1 1], 'FaceColor', cmap(k, :), 'EdgeColor', [0.6 0.6 0.6], 'LineWidth', 0.3);
end
for k = 1:numel(labels)
    text(k - 0.5 * centred, -0.3, trueMinus(labels{k}), 'Parent', ax, 'FontName', fontName(), 'FontSize', fs(8), 'HorizontalAlignment', 'center', 'VerticalAlignment', 'top', 'Clipping', 'off');
end
if above
    text(0, 1.3, title, 'Parent', ax, 'FontName', fontName(), 'FontSize', fs(8), 'HorizontalAlignment', 'left', 'VerticalAlignment', 'bottom', 'Clipping', 'off');
else
    text(-0.15, 0.5, title, 'Parent', ax, 'FontName', fontName(), 'FontSize', fs(8), 'HorizontalAlignment', 'right', 'VerticalAlignment', 'middle', 'Clipping', 'off');
end
set(ax, 'XLim', [0 n], 'YLim', [0 1], 'Visible', 'off');
end

function ttl(ax, s)
% Title of a panel, left-aligned above the axes.
pal = palette(); pos = get(ax, 'Position');
text('Parent', ax, 'Units', 'normalized', 'Position', [0.0, 1 + 0.08 * scl() / pos(4), 0], 'String', s, 'FontName', fontName(), 'FontSize', fs(8), 'Color', pal.ink, ...
     'VerticalAlignment', 'bottom', 'HorizontalAlignment', 'left', 'Clipping', 'off');
end

function v = ifelse(c, a, b)
if c, v = a; else, v = b; end
end

function pal = palette()
% Categorical colours after Okabe and Ito (blue, vermillion, bluish green, reddish purple, orange, sky blue);
% one sequential blue ramp for magnitudes; neutral inks.
pal.blue = [0 114 178] / 255; pal.orange = [213 94 0] / 255; pal.aqua = [0 158 115] / 255; pal.purple = [204 121 167] / 255;
pal.yellow = [230 159 0] / 255; pal.lightBlue = [86 180 233] / 255; pal.darkBlue = [24 79 149] / 255; pal.red = pal.orange;
pal.ink = [11 11 11] / 255; pal.ink2 = [82 81 78] / 255; pal.muted = [137 135 129] / 255;
pal.refGray = [178 177 170] / 255; pal.barGray = [195 194 183] / 255; pal.grid = [225 224 217] / 255;
pal.ramp = [205 226 251; 183 211 246; 158 197 244; 134 182 239; 109 167 236; 85 152 231; 57 135 229; ...
            42 120 214; 37 106 191; 28 92 171; 24 79 149; 16 66 129; 13 54 107] / 255;
end

function cmap = sequential(pal, n)
cmap = interp1(linspace(0, 1, size(pal.ramp, 1)).', pal.ramp, linspace(0, 1, n).');
end

function cmap = diverging()
% Nine classes: four blues (negative, strongest first), a neutral class, four vermillions (positive).
cmap = [16 66 129; 42 120 214; 134 182 239; 205 226 251; 240 240 238; 252 221 196; 244 170 115; 222 120 45; 168 70 0] / 255;
end

function v = scl()
% Centimetres per design unit: a canvas of 16 units is 190 mm wide.
v = 19 / 16;
end

function f = fontName()
f = 'Arial';
end

function m = minusSign()
m = char([226 136 146]);                                   % U+2212 in UTF-8
end

function d = endash()
d = char([226 128 147]);                                   % U+2013
end

function p = permil()
p = char([226 128 176]);                                   % U+2030
end

function s = trueMinus(s)
% Hyphens that stand for a minus sign (before a digit or a decimal point) become the minus sign.
s = regexprep(s, '-(?=[\d.])', minusSign());
end

function fig = newFigure(w, h)
w = w * scl(); h = h * scl();
fig = figure('Visible', 'off', 'Color', 'w', 'Units', 'centimeters', 'Position', [2 2 w h], ...
             'PaperUnits', 'centimeters', 'PaperSize', [w h], 'PaperPosition', [0 0 w h], ...
             'PaperPositionMode', 'manual', 'InvertHardcopy', 'off', ...
             'DefaultAxesFontName', fontName(), 'DefaultAxesFontSize', fs(9), ...
             'DefaultTextFontName', fontName(), 'DefaultTextFontSize', fs(9), ...
             'DefaultAxesLineWidth', 0.5, 'DefaultLineLineWidth', 1.0, 'DefaultAxesTickDir', 'out', ...
             'DefaultAxesXColor', [0.15 0.15 0.15], 'DefaultAxesYColor', [0.15 0.15 0.15], ...
             'DefaultTextColor', [0.1 0.1 0.1]);
end

function ax = newAxes(fig, pos)
ax = axes('Parent', fig, 'Units', 'centimeters', 'Position', pos * scl());
hold(ax, 'on');
end

function finishAxes(ax, xl, yl, isMap)
% Common style of all axes; tick labels are rebuilt with true minus signs and without exponents on the axis.
pal = palette();
set(ax, 'FontName', fontName(), 'FontSize', fs(9), 'TickDir', 'out', 'LineWidth', 0.5, ...
    'XColor', [0.15 0.15 0.15], 'YColor', [0.15 0.15 0.15], 'Color', 'w', 'GridColor', pal.grid, ...
    'GridAlpha', 1, 'GridLineStyle', '-', 'TickLength', [0.012 0.012]);
set(ax, 'Box', 'off', 'Layer', ifelse(isMap, 'top', 'bottom'));
if isMap                                                   % frame without ticks on the upper and right sides
    xb = get(ax, 'XLim'); yb = get(ax, 'YLim'); if strcmp(get(ax, 'YDir'), 'reverse'), yb = fliplr(yb); end
    plot(ax, [xb(1) xb(2) xb(2)], [yb(2) yb(2) yb(1)], '-', 'Color', [0.15 0.15 0.15], 'LineWidth', 0.5, 'Clipping', 'off');
end
for a = 'XY'
    if strcmp(get(ax, [a 'TickLabelMode']), 'manual')
        L = get(ax, [a 'TickLabel']); if ischar(L), L = cellstr(L); end
        for k = 1:numel(L), L{k} = trueMinus(L{k}); end
    else
        t = get(ax, [a 'Tick']);
        if strcmp(get(ax, [a 'Scale']), 'log'), L = logLabels(t); else, L = linLabels(t); end
    end
    set(ax, [a 'TickLabel'], L);
end
if ~isempty(xl), xlabel(ax, trueMinus(xl), 'FontName', fontName(), 'FontSize', fs(10), 'Color', [0.1 0.1 0.1]); end
if ~isempty(yl), ylabel(ax, trueMinus(yl), 'FontName', fontName(), 'FontSize', fs(10), 'Color', [0.1 0.1 0.1]); end
end

function L = linLabels(t)
% Labels of a linear axis with the smallest common number of decimals.
d = 0; while d < 6 && any(abs(t * 10 ^ d - round(t * 10 ^ d)) > 1e-6 * max(1, max(abs(t)) * 10 ^ d)), d = d + 1; end
L = cell(1, numel(t));
for k = 1:numel(t)
    v = round(t(k) * 10 ^ d) / 10 ^ d; if v == 0, v = 0; end
    L{k} = trueMinus(sprintf('%.*f', d, v));
end
end

function L = logLabels(t)
% Labels of a logarithmic axis in one notation: plain numbers while all ticks lie between 0.001 and 10000;
% otherwise every decade is written as a power of ten (1 and 10 stay plain).
L = cell(1, numel(t)); e = log10(t); dec = abs(e - round(e)) < 1e-9;
pw = any(t < 0.001 * (1 - 1e-9) | t > 10000 * (1 + 1e-9));
for k = 1:numel(t)
    if pw && dec(k) && round(e(k)) ~= 0 && round(e(k)) ~= 1, L{k} = trueMinus(sprintf('10^{%d}', round(e(k))));
    else, L{k} = trueMinus(sprintf('%g', t(k))); end
end
end

function panelLabel(ax, s, offset)
% Panel label "(a)", bold, above the upper left corner; the offset to the left is in design units.
pos = get(ax, 'Position');
text('Parent', ax, 'Units', 'normalized', 'Position', [-offset * scl() / pos(3), 1 + 0.1 * scl() / pos(4), 0], 'String', ['(' s ')'], ...
     'FontName', fontName(), 'FontSize', 12, 'FontWeight', 'bold', 'HorizontalAlignment', 'left', ...
     'VerticalAlignment', 'bottom', 'Clipping', 'off');
end

function it = legendItem(kind, label, color, style, width, edge)
if nargin < 6, edge = 'none'; end
it = struct('kind', kind, 'label', label, 'color', color, 'style', style, 'width', width);
it.edge = edge;
end

function drawLegend(fig, pos, items, nRows, colWidths)
% Legend without a frame: entries fill the columns from top to bottom; positions and widths in design units.
ax = axes('Parent', fig, 'Units', 'centimeters', 'Position', pos * scl());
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
        case 'marker'                                          % one marker, or two side by side (style 'os')
            xm = x0 + 0.4; if numel(it.style) == 2, xm = x0 + [0.22 0.58]; end
            for j = 1:numel(it.style)
                plot(ax, xm(j), y0, 'LineStyle', 'none', 'Marker', it.style(j), 'MarkerSize', it.width, ...
                     'MarkerFaceColor', it.color, 'MarkerEdgeColor', it.edge, 'LineWidth', 0.9);
            end
        case 'linemarker'                                      % a line with one marker in its middle
            plot(ax, x0 + [0.05 0.75], [y0 y0], 'Color', it.color, 'LineStyle', it.style, 'LineWidth', it.width);
            plot(ax, x0 + 0.4, y0, 'LineStyle', 'none', 'Marker', it.marker, 'MarkerSize', 5, ...
                 'MarkerFaceColor', it.mface, 'MarkerEdgeColor', it.color, 'LineWidth', 0.9);
        case 'patch'
            patch('Parent', ax, 'XData', x0 + [0.1 0.7 0.7 0.1], 'YData', y0 + 0.12 * [-1 -1 1 1], ...
                  'FaceColor', it.color, 'EdgeColor', it.edge);
    end
    text(x0 + 0.9, y0, it.label, 'Parent', ax, 'FontName', fontName(), 'FontSize', fs(8), ...
         'HorizontalAlignment', 'left', 'VerticalAlignment', 'middle', 'Clipping', 'off');
end
set(ax, 'XLim', [0 pos(3)], 'YLim', [0 pos(4)], 'Visible', 'off');
end

function saveFigure(fig, out, name, lg)
% Vector PDF with embedded fonts, PNG at 600 dpi (figs/hires) and a copy at 300 dpi for the manuscript.
png = fullfile(out, [name, '.png']); big = fullfile(out, 'hires', [name, '.png']); pdf = fullfile(out, [name, '.pdf']);
print(fig, '-dpng', '-r600', big);
print(fig, '-dpdf', '-painters', pdf);
ok = 1;
if exist('OCTAVE_VERSION', 'builtin') ~= 0
    system(sprintf('mogrify -units PixelsPerInch -density 600 "%s" 2>/dev/null', big));
    ok = system(sprintf('convert "%s" -filter Lanczos -resize 50%% -units PixelsPerInch -density 300 "%s" 2>/dev/null', big, png));
end
if ok ~= 0, print(fig, '-dpng', '-r300', png); end
say(lg, 'saved figs/%s.png\n', name);                      % relative, so that the log names no local folder
close(fig);
end

function say(lg, varargin)
fprintf(1, varargin{:});
if lg > 0, fprintf(lg, varargin{:}); end
end

function v = fs(n)
% Type sizes in points at the printed width: 11 for axis titles (called with 10), 10 for everything else.
if n >= 10, v = 11; else, v = 10; end
end

function k = binIndex(x, edges)
% Bin of every element of X between consecutive EDGES (NaN outside), as discretize (missing in GNU Octave).
k = NaN(size(x));
for j = 1:numel(edges) - 1
    k(x >= edges(j) & x < edges(j + 1)) = j;
end
end
