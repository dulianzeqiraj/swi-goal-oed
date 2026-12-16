function yg_figs(which)
%YG_FIGS  Figures of the YEARS-GO article from the result files of the experiments (out/*.mat).
%   1 the excess cost is a distance (E1, Theorem 1)      2 the years: Monte Carlo of the floor (E2, E3, Theorem 2)
%   3 coverage against information (E4, E5, Theorem 3)   4 the critic of one record (E6, Theorem 4)
%   5 the tail of a dry decade (E7, Theorem 5)            6 the exact window (E8, Theorem 6)
%   7 landscape and closure (E10, E11, Propositions 2-3) 8 deep agents: three errors (E9)
%   GNU Octave without a display: xvfb-run -a octave --no-gui --eval "yg_figs"
%
%   Artwork: 190 mm wide (double column), Arial 10 pt (axis titles 11 pt, panel labels 12 pt bold), lines of
%   at least 0.5 pt, colours of Okabe and Ito doubled by line style or marker. Positions are in design units:
%   the canvas is 16 units wide and one unit is 190/16 mm. Every legend stays within the width of its panel
%   (as many rows as needed); the panel labels stand on one line above the tallest legend, and the height of
%   the canvas follows. Written to figs/ as PDF (vector), PNG at 600 dpi (figs/hires) and PNG at 300 dpi.
%   Every number drawn is printed to figs/log_figs.txt.
nPub = 8;
here = yg_setup(); out = fullfile(here, 'figs'); if ~exist(fullfile(out, 'hires'), 'dir'), mkdir(fullfile(out, 'hires')); end
if nargin < 1, which = 1:nPub; end
if exist('OCTAVE_VERSION', 'builtin') ~= 0
    warning('off', 'Octave:print:figure-too-large');
    if any(strcmp(available_graphics_toolkits(), 'qt')), graphics_toolkit('qt'); end
end
lg = fopen(fullfile(out, 'log_figs.txt'), ifelse(nargin < 1, 'w', 'a'));
R.out = fullfile(here, 'out'); R.P = yg_par(); R.here = here;
G = yg_lqg(R.P.A0, R.P.B0, R.P.C, R.P.V, R.P.Sw, R.P.Q, R.P.R); R.Js = G.J; R.G = G;
figs = {'yg_fig1_identity', @figIdentity; 'yg_fig2_years', @figYears; 'yg_fig3_coverage', @figCoverage; ...
        'yg_fig4_critic', @figCritic; 'yg_fig5_tail', @figTail; 'yg_fig6_window', @figWindow; ...
        'yg_fig7_landscape', @figLandscape; 'yg_fig8_deep', @figDeep};
for k = which(:)'
    try
        figs{k, 2}(R, out, figs{k, 1}, lg);
    catch err
        where = '';
        if ~isempty(err.stack), where = sprintf(' (%s line %d)', err.stack(1).name, err.stack(1).line); end
        say(lg, 'SKIPPED figure %d: %s%s\n', k, err.message, where);
        close all;
    end
end
fclose(lg);
end

% ---------------------------------------------------------------------------------------------------- figures

function figIdentity(R, out, nm, lg)
% Theorem 1: (a) excess cost of non-linear rules, paired simulation against the identity; (b) variance ratio;
% (c) the extra cost of a recorded dither against its colour.
S = load(fullfile(R.out, 'E1_identity.mat')); E = S.E1; pal = palette();
nl = E.nl; n = numel(nl);
lab = {'clipped at \pm1.5 sd', 'trigger at 0.5 sd', 'uniform noise, sd 0.1', 'Laplace noise, sd 0.1', ...
       'cubic, 0.3', 'cubic, 0.03', 'clipped at \pm2.5 sd'};
pm = cellfun(@(r) r.paired_mean, nl); ps = cellfun(@(r) r.paired_se, nl);
im = cellfun(@(r) r.ident_mean, nl); is = cellfun(@(r) r.ident_se, nl); vr = cellfun(@(r) r.var_ratio, nl);
[~, o] = sort(im, 'descend'); y = n:-1:1;
fig = newFigure(16, 7); top = 5.15; yb = top + 0.12; nr = [];
% (a)
ax = newAxes(fig, [3.55, 1.25, 4.5, 3.9]);
for j = 1:n
    k = o(j);
    plot(ax, 100 * (pm(k) + 1.96 * [-1 1] * ps(k)), y(j) + 0.17 * [1 1], '-', 'Color', pal.orange, 'LineWidth', 1.0);
    plot(ax, 100 * pm(k), y(j) + 0.17, 'o', 'MarkerSize', 5, 'MarkerFaceColor', 'w', 'MarkerEdgeColor', pal.orange, 'LineWidth', 1.0);
    plot(ax, 100 * (im(k) + 1.96 * [-1 1] * is(k)), y(j) - 0.17 * [1 1], '-', 'Color', pal.blue, 'LineWidth', 1.0);
    plot(ax, 100 * im(k), y(j) - 0.17, 'd', 'MarkerSize', 5, 'MarkerFaceColor', pal.blue, 'MarkerEdgeColor', pal.blue);
    text(0.25, y(j), lab{k}, 'Parent', ax, 'FontName', fontName(), 'FontSize', fs(8), 'HorizontalAlignment', 'right', 'VerticalAlignment', 'middle', 'Clipping', 'off');
    say(lg, 'fig1a %-28s paired %.4f%% +- %.4f, identity %.4f%% +- %.4f, variance ratio %.2f\n', lab{k}, 100 * pm(k), 196 * ps(k), 100 * im(k), 196 * is(k), vr(k));
end
set(ax, 'XScale', 'log', 'XLim', [0.3 50], 'YLim', [0.4 n + 0.6], 'YTick', [], 'XTick', [1 10]);
set(ax, 'YColor', 'none');
finishAxes(ax, 'Excess cost (% of J^*)', '', false);
nr(end + 1) = legendAbove(fig, 3.55, yb, {lm(legendItem('linemarker', 'paired runs', pal.orange, '-', 1.0), 'o', 'w'), ...
    lm(legendItem('linemarker', 'identity (Theorem 1)', pal.blue, '-', 1.0), 'd', pal.blue)}, 8.6 - 3.55 - 0.15);
% (b)
ax = newAxes(fig, [8.75, 1.25, 2.35, 3.9]);
for j = 1:n
    k = o(j);
    patch('Parent', ax, 'XData', [1 vr(k) vr(k) 1], 'YData', y(j) + 0.28 * [-1 -1 1 1], 'FaceColor', pal.lightBlue, 'EdgeColor', 'none');
    text(vr(k) * 1.15, y(j), sprintf(ifelse(vr(k) < 10, '%.1f', '%.0f'), vr(k)), 'Parent', ax, 'FontName', fontName(), 'FontSize', fs(8), 'VerticalAlignment', 'middle');
end
set(ax, 'XScale', 'log', 'XLim', [1 1000], 'YLim', [0.4 n + 0.6], 'YTick', [], 'XTick', [1 10 100 1000]);
set(ax, 'YColor', 'none');
finishAxes(ax, 'Variance ratio', '', false);
% (c)
ax = newAxes(fig, [12.45, 1.25, 3.1, 3.9]);
ph = E.phis; cb = E.colour;
plot(ax, [0 1], 100 * cb(1, 3) * [1 1], '--', 'Color', pal.muted, 'LineWidth', 0.8);
plot(ax, ph, 100 * cb(:, 1), '-o', 'Color', pal.blue, 'MarkerSize', 4, 'MarkerFaceColor', pal.blue);
plot(ax, ph, 100 * cb(:, 2), '-s', 'Color', pal.orange, 'MarkerSize', 4, 'MarkerFaceColor', 'w');
text(0.03, 100 * cb(1, 3) - 0.07, 'W\sigma_d^2/J^*', 'Parent', ax, 'FontName', fontName(), 'FontSize', fs(8), 'Color', pal.ink2, 'VerticalAlignment', 'top');
set(ax, 'XLim', [0 1], 'YLim', [1.6 3.2], 'XTick', 0:0.5:1, 'YTick', 1.6:0.4:3.2);
finishAxes(ax, 'Memory of the dither \phi', 'Extra cost (% of J^*)', false);
nr(end + 1) = legendAbove(fig, 12.45, yb, {lm(legendItem('linemarker', 'optimal gain', pal.blue, '-', 1.0), 'o', pal.blue), ...
    lm(legendItem('linemarker', '0.8 \times gain', pal.orange, '-', 1.0), 's', 'w')}, 15.9 - 12.45);
say(lg, 'fig1c dither sd 0.1: optimal gain %s ; 0.8 x gain %s (percent of J*)\n', mat2str(100 * cb(:, 1)', 5), mat2str(100 * cb(:, 2)', 4));
finishCanvas(fig, top, nr, {0.12, 'a'; 8.6, 'b'; 11.2, 'c'});
saveFigure(fig, out, nm, lg);
end


function figYears(R, out, nm, lg)
% Theorem 2: (a) N times the mean excess of the likelihood learner against the floor; (b) its law at 200 years
% against the limit law; (c) the years for 1% against the operators' noise and gain.
pal = palette(); S = load(fullfile(R.out, 'E2_floor.mat')); E2 = S.E2; Js = R.Js;
fig = newFigure(16, 7); top = 5.15; yb = top + 0.12; nr = [];
ax = newAxes(fig, [1.35, 1.25, 4.7, 3.9]);
kinds = {'phys4', 'phys8'}; col = {pal.blue, pal.orange}; mk = {'o', 's'};
for kk = 1:2
    res = [];
    for part = 1:4
        fn = fullfile(R.out, sprintf('E3_mc_%s_part%d.mat', kinds{kk}, part));
        if exist(fn, 'file'), T = load(fn); res = [res, T.res]; end %#ok<AGROW>
    end
    Fl = E2.(kinds{kk}).F;
    plot(ax, [5 300], Fl * [1 1], '--', 'Color', col{kk}, 'LineWidth', 0.8);
    if isempty(res), continue; end
    Ns = unique([res.N]); mu = NaN(size(Ns)); se = mu; md = mu; us = mu;
    for i = 1:numel(Ns)
        r = res([res.N] == Ns(i)); x = Ns(i) * ([r.J] - Js); st = isfinite(x);
        mu(i) = mean(x(st)); se(i) = std(x(st)) / sqrt(sum(st)); md(i) = median(x); us(i) = mean(~st);
    end
    yr = Ns / 12;
    for i = 1:numel(Ns)
        plot(ax, yr(i) * [1 1], max(mu(i) + 1.96 * se(i) * [-1 1], 0.3), '-', 'Color', col{kk}, 'LineWidth', 0.9);
    end
    plot(ax, yr, mu, ['-' mk{kk}], 'Color', col{kk}, 'MarkerSize', 4.5, 'MarkerFaceColor', col{kk});
    plot(ax, yr, md, [':' mk{kk}], 'Color', col{kk}, 'MarkerSize', 4.5, 'MarkerFaceColor', 'w');
    say(lg, 'fig2a %s: N %s | N x mean excess %s (se %s) | median %s | unstable share %s | floor %.4f\n', kinds{kk}, ...
        mat2str(Ns), mat2str(mu, 4), mat2str(se, 3), mat2str(md, 4), mat2str(us, 3), Fl);
end
set(ax, 'XScale', 'log', 'YScale', 'log', 'XLim', [8 260], 'YLim', [0.5 20], 'XTick', [10 20 50 100 200], 'YTick', [0.5 1 2 5 10 20]);
finishAxes(ax, 'Years of logs N/12', 'N \times excess cost', false);
nr(end + 1) = legendAbove(fig, 1.35, yb, {lm(legendItem('linemarker', '4 parameters', pal.blue, '-', 1.0), 'o', pal.blue), ...
    lm(legendItem('linemarker', '8 parameters', pal.orange, '-', 1.0), 's', pal.orange), ...
    lm(legendItem('linemarker', 'mean', pal.ink2, '-', 1.0), 'o', pal.ink2), ...
    lm(legendItem('linemarker', 'median', pal.ink2, ':', 1.0), 'o', 'w'), ...
    legendItem('line', 'floor', pal.ink2, '--', 0.8)}, 6.15 - 1.35 - 0.1);
% (b) law at the longest record
ax = newAxes(fig, [7.35, 1.25, 3.4, 3.9]);
ev = E2.phys4.ev(:); randn('state', 5); Z = randn(numel(ev), 200000); lim = sort(ev' * Z .^ 2);
res = [];
for part = 1:4
    fn = fullfile(R.out, sprintf('E3_mc_phys4_part%d.mat', part));
    if exist(fn, 'file'), T = load(fn); res = [res, T.res]; end %#ok<AGROW>
end
if ~isempty(res)
    Nm = max([res.N]); r = res([res.N] == Nm); x = sort(Nm * ([r.J] - Js));
    stairs(ax, [0, x], (0:numel(x)) / numel(x), '-', 'Color', pal.blue, 'LineWidth', 1.0);
    say(lg, 'fig2b N = %d (%d runs): empirical quantiles 0.5/0.9 %.3f %.3f; limit law %.3f %.3f\n', Nm, numel(x), yg_quantile(x, 0.5), yg_quantile(x, 0.9), ...
        yg_quantile(lim, 0.5), yg_quantile(lim, 0.9));
end
plot(ax, lim(1:200:end), (1:200:numel(lim)) / numel(lim), '--', 'Color', pal.ink, 'LineWidth', 1.0);
set(ax, 'XLim', [0 6], 'YLim', [0 1], 'XTick', 0:2:6, 'YTick', 0:0.25:1);
finishAxes(ax, 'N \times excess cost', 'Cumulative probability', false);
nr(end + 1) = legendAbove(fig, 7.35, yb, {legendItem('line', 'Monte Carlo', pal.blue, '-', 1.0), ...
    legendItem('line', 'limit law', pal.ink, '--', 1.0)}, 12.1 - 1.2 - 7.35 - 0.1);
% (c) years for 1 % against the operators' noise and gain
ax = newAxes(fig, [12.1, 1.25, 3.45, 3.9]);
T = E2.tab; sds = unique(T(:, 2))'; xs = 1:numel(sds);
st = {{1, 4, pal.blue, 'o', pal.blue}, {0.4, 4, pal.blue, 'o', 'w'}, {1, 6, pal.orange, 's', pal.orange}, {0.4, 6, pal.orange, 's', 'w'}};
for j = 1:4
    s = st{j}; rows = T(:, 1) == s{1};
    plot(ax, xs, T(rows, s{2}), '-', 'Color', s{3}, 'Marker', s{4}, 'MarkerSize', 4.5, 'MarkerFaceColor', s{5});
end
set(ax, 'XLim', [0.6 3.4], 'XTick', xs, 'XTickLabel', arrayfun(@(v) sprintf('%g', v), sds, 'UniformOutput', false), ...
    'YScale', 'log', 'YLim', [5 60], 'YTick', [5 10 20 50]);
finishAxes(ax, 'Unplanned variation \sigma_e', 'Years for 1% excess', false);
nr(end + 1) = legendAbove(fig, 12.1, yb, {lm(legendItem('linemarker', 'gain 1', pal.ink2, '-', 1.0), 'o', pal.ink2), ...
    lm(legendItem('linemarker', 'gain 0.4', pal.ink2, '-', 1.0), 'o', 'w')}, 15.9 - 12.1);
say(lg, 'fig2c rows (gain, sd_e, F4, years4(1%%), years4(0.1%%), F8...): %s\n', mat2str(T, 4));
finishCanvas(fig, top, nr, {0.1, 'a'; 6.15, 'b'; 10.9, 'c'});
saveFigure(fig, out, nm, lg);
end


function figCoverage(R, out, nm, lg)
% Theorem 3: (a) years for 1 % against the operators' extra cost for four ways of paying it; (b) coverage of the
% optimal belief distribution against information; (c) monitoring networks by the expected cost G_N.
pal = palette(); S = load(fullfile(R.out, 'E4_coverage.mat')); E = S.E4; Js = E.Jstar;
yr = @(F) F / (0.01 * Js) / 12;
fig = newFigure(16, 7); top = 5.15; yb = top + 0.12; nr = [];
ax = newAxes(fig, [1.35, 1.25, 4.2, 3.9]);
sc = E.scale(2:end, :); ry = E.ray; dw = E.dw; ds = E.ds;
plot(ax, [1e-4 100], yr(E.F1) * [1 1], ':', 'Color', pal.muted, 'LineWidth', 0.8);
plot(ax, 100 * ry(:, 2), yr(ry(:, 3)), '-o', 'Color', pal.blue, 'MarkerSize', 4, 'MarkerFaceColor', pal.blue);
plot(ax, 100 * sc(:, 2), yr(sc(:, 3)), '-^', 'Color', pal.aqua, 'MarkerSize', 4, 'MarkerFaceColor', 'w');
plot(ax, 100 * ds(:, 3), yr(ds(:, 4)), '-s', 'Color', pal.purple, 'MarkerSize', 4, 'MarkerFaceColor', pal.purple);
plot(ax, 100 * dw(:, 3), yr(dw(:, 4)), '-d', 'Color', pal.orange, 'MarkerSize', 4, 'MarkerFaceColor', 'w');
set(ax, 'XScale', 'log', 'XLim', [1e-3 30], 'YLim', [0 23], 'XTick', [1e-3 1e-2 0.1 1 10], 'YTick', 0:5:20);
finishAxes(ax, 'Extra cost of the operators (% of J^*)', 'Years for 1% excess', false);
it = {lm(legendItem('linemarker', 'steepest detuning', pal.blue, '-', 1.0), 'o', pal.blue), ...
      lm(legendItem('linemarker', 'gain factor', pal.aqua, '-', 1.0), '^', 'w'), ...
      lm(legendItem('linemarker', 'dither, \phi = 0.98', pal.purple, '-', 1.0), 's', pal.purple), ...
      lm(legendItem('linemarker', 'white dither', pal.orange, '-', 1.0), 'd', 'w')};
w = legendWidths(it, 4); drawLegend(fig, [1.5, 1.4, sum(w), 4 * 0.40], it, 4, w);      % inside, lower left (empty)
say(lg, 'fig3a years: steepest %s at cost %s; gain %s; slow dither %s; white dither %s\n', mat2str(yr(ry(:, 3))', 4), ...
    mat2str(100 * ry(:, 2)', 3), mat2str(yr(sc(:, 3))', 4), mat2str(yr(ds(:, 4))', 4), mat2str(yr(dw(:, 4))', 4));
% (b) coverage against information
ax = newAxes(fig, [6.75, 1.25, 3.25, 3.9]);
cv = E.cov; gs = cv(:, 1); kl = cv(:, 3); y4 = yr(E.scale(:, 3));
plot(ax, kl, y4, '-', 'Color', pal.blue, 'LineWidth', 1.0);
pick = find(any(abs(gs(:) - [1 0.95 0.9 0.8 0.7 0.6 0.5 0.4]) < 1e-9, 2))';
plot(ax, kl(pick), y4(pick), 'o', 'MarkerSize', 4.5, 'MarkerFaceColor', pal.blue, 'MarkerEdgeColor', pal.blue);
for i = pick
    if gs(i) >= 0.55
        text(kl(i) * 1.15, y4(i) + 0.45, sprintf('%g', gs(i)), 'Parent', ax, 'FontName', fontName(), 'FontSize', fs(8), 'Color', pal.ink2);
    elseif gs(i) >= 0.45                                       % 0.5: below, to the left
        text(kl(i) / 1.15, y4(i) - 0.75, sprintf('%g', gs(i)), 'Parent', ax, 'FontName', fontName(), 'FontSize', fs(8), 'Color', pal.ink2, 'HorizontalAlignment', 'right');
    else                                                       % 0.4: to the right
        text(kl(i) * 1.15, y4(i) - 0.25, sprintf('%g', gs(i)), 'Parent', ax, 'FontName', fontName(), 'FontSize', fs(8), 'Color', pal.ink2);
    end
end
text(0.012, 9.0, 'labels: gain factor', 'Parent', ax, 'FontName', fontName(), 'FontSize', fs(8), 'Color', pal.ink2);
set(ax, 'XScale', 'log', 'XLim', [0.01 5], 'YLim', [8 23], 'XTick', [0.01 0.1 1], 'YTick', 10:5:20);
finishAxes(ax, 'KL(d^* || d_{logs})', 'Years for 1% excess', false);
say(lg, 'fig3b gain %s ; KL %s ; years %s\n', mat2str(gs', 3), mat2str(kl', 3), mat2str(y4', 4));
% (c) monitoring networks: expected cost G_N against the horizon
S = load(fullfile(R.out, 'E5_monitor.mat')); nets = S.E5.nets; m = numel(nets);
ax = newAxes(fig, [13.05, 1.25, 2.45, 3.9]);
short = {'baseline', 'chloride noise / 2', 'head noise 0.02', 'toe reading', 'second sentinel', 'soil-moisture probe', 'clay piezometer'};
G5 = cellfun(@(r) r.Jstar + r.F / 120, nets); Ginf = cellfun(@(r) r.Jstar, nets); G20 = cellfun(@(r) r.Jstar + r.F / 360, nets);
[~, o] = sort(G5); yv = m:-1:1;
for j = 1:m
    k = o(j);
    plot(ax, [Ginf(k) G5(k)], yv(j) * [1 1], '-', 'Color', pal.barGray, 'LineWidth', 2.0);
    plot(ax, G5(k), yv(j), 'o', 'MarkerSize', 4.5, 'MarkerFaceColor', pal.orange, 'MarkerEdgeColor', pal.orange);
    plot(ax, G20(k), yv(j), 's', 'MarkerSize', 4.5, 'MarkerFaceColor', 'w', 'MarkerEdgeColor', pal.blue);
    plot(ax, Ginf(k), yv(j), 'd', 'MarkerSize', 4.5, 'MarkerFaceColor', pal.ink, 'MarkerEdgeColor', pal.ink);
    text(0.292, yv(j), short{k}, 'Parent', ax, 'FontName', fontName(), 'FontSize', fs(8), 'HorizontalAlignment', 'right', 'VerticalAlignment', 'middle', 'Clipping', 'off');
    say(lg, 'fig3c %-22s J* %.4f  G_120 %.4f  G_360 %.4f  years(1%%) %.1f\n', short{k}, Ginf(k), G5(k), G20(k), nets{k}.years1);
end
set(ax, 'XLim', [0.30 0.46], 'YLim', [0.4 m + 0.6], 'YTick', [], 'XTick', [0.30 0.38 0.46]);
set(ax, 'YColor', 'none');
finishAxes(ax, 'Expected cost G_N', '', false);
nr(end + 1) = legendAbove(fig, 11.0, yb, {lm(legendItem('linemarker', '10 years', pal.orange, 'none', 1.0), 'o', pal.orange), ...
    lm(legendItem('linemarker', '30 years', pal.blue, 'none', 1.0), 's', 'w'), ...
    lm(legendItem('linemarker', 'unlimited', pal.ink, 'none', 1.0), 'd', pal.ink)}, 15.9 - 11.0);
finishCanvas(fig, top, nr, {0.1, 'a'; 5.55, 'b'; 10.2, 'c'});
saveFigure(fig, out, nm, lg);
end


function figCritic(R, out, nm, lg)
% Theorem 4: (a) relaxation time against the integrated autocorrelation time of the logged cost; (b) years for
% +-1 % evaluation and for 1 % control; (c) N times the error of LSTD and of averaged TD against omega.
% The colour is the gain of the operators in (a) and (b).
pal = palette(); S = load(fullfile(R.out, 'E6_critic.mat')); E = S.E6; sw = E.sweep;
fig = newFigure(16, 7); top = 5.15; yb = top + 0.12;
ax = newAxes(fig, [1.35, 1.25, 3.9, 3.9]);
gs = [1 0.7 0.4]; col = {pal.blue, pal.aqua, pal.orange}; mk = {'o', '^', 's'};
for i = 1:3
    r = sw(sw(:, 1) == gs(i), :);
    plot(ax, r(:, 3), r(:, 4), '-', 'Color', col{i}, 'Marker', mk{i}, 'MarkerSize', 4, 'MarkerFaceColor', col{i});
    plot(ax, r(:, 3), r(:, 5), '--', 'Color', col{i}, 'Marker', mk{i}, 'MarkerSize', 4, 'MarkerFaceColor', 'w');
    say(lg, 'fig4a gain %.1f: memory %s relaxation %s tau %s\n', gs(i), mat2str(r(:, 3)', 4), mat2str(r(:, 4)', 4), mat2str(r(:, 5)', 4));
end
text(20, 150, 'relaxation time', 'Parent', ax, 'FontName', fontName(), 'FontSize', fs(8), 'Color', pal.ink2);
text(20, 1.9, '\tau of the logged cost (dashed)', 'Parent', ax, 'FontName', fontName(), 'FontSize', fs(8), 'Color', pal.ink2);
set(ax, 'XScale', 'log', 'YScale', 'log', 'XLim', [15 1300], 'YLim', [1 300], 'XTick', [20 50 100 200 500 1000], 'YTick', [1 3 10 30 100 300]);
finishAxes(ax, ['Clay memory 1/(1 ', minusSign(), ' a_{cc}) (months)'], 'Months', false);
legendAbove(fig, 1.35, yb, {lm(legendItem('linemarker', 'gain 1', pal.blue, '-', 1), 'o', pal.blue), ...
    lm(legendItem('linemarker', 'gain 0.7', pal.aqua, '-', 1), '^', pal.aqua), ...
    lm(legendItem('linemarker', 'gain 0.4', pal.orange, '-', 1), 's', pal.orange)}, 10.6 - 1.35 - 0.1);
% (b) years
ax = newAxes(fig, [6.55, 1.25, 3.9, 3.9]);
for i = [1 3]
    r = sw(sw(:, 1) == gs(i), :); c = col{i};
    plot(ax, r(:, 3), r(:, 8), '-', 'Color', c, 'Marker', 's', 'MarkerSize', 4, 'MarkerFaceColor', 'w');
    plot(ax, r(:, 3), r(:, 9), '--', 'Color', c, 'Marker', 'o', 'MarkerSize', 4, 'MarkerFaceColor', c);
    plot(ax, r(:, 3), r(:, 10), ':', 'Color', c, 'Marker', '^', 'MarkerSize', 4, 'MarkerFaceColor', c, 'LineWidth', 1.2);
    say(lg, 'fig4b gain %.1f: years model-free %s physics %s control %s\n', gs(i), mat2str(r(:, 8)', 5), mat2str(r(:, 9)', 5), mat2str(r(:, 10)', 4));
end
set(ax, 'XScale', 'log', 'YScale', 'log', 'XLim', [15 1300], 'YLim', [5 2e5], 'XTick', [20 50 100 200 500 1000], 'YTick', [10 100 1000 1e4 1e5]);
finishAxes(ax, ['Clay memory 1/(1 ', minusSign(), ' a_{cc}) (months)'], 'Years', false);
it = {lm(legendItem('linemarker', 'value, model-free', pal.ink2, '-', 1), 's', 'w'), ...
      lm(legendItem('linemarker', 'value, physics', pal.ink2, '--', 1), 'o', pal.ink2), ...
      lm(legendItem('linemarker', 'control to 1%', pal.ink2, ':', 1.2), '^', pal.ink2)};
w = legendWidths(it, 3); drawLegend(fig, [6.7, 2.45, sum(w), 3 * 0.40], it, 3, w);     % inside, the empty band
% (c) LSTD and TD
S = load(fullfile(R.out, 'E6_omega.mat')); o = S.E6o; Ne = o.err .* o.chk(:);
ax = newAxes(fig, [11.85, 1.25, 3.7, 3.9]);
plot(ax, o.chk, Ne(:, 1), '-', 'Color', pal.ink, 'LineWidth', 1.4);
mkL = {'o', 's', '^', 'd'};
for j = 1:4, plot(ax, o.chk(j:4:end), Ne(j:4:end, j), mkL{j}, 'MarkerSize', 4, 'MarkerEdgeColor', pal.ink, 'MarkerFaceColor', 'w'); end
cT = {pal.purple, pal.yellow, pal.darkBlue}; sT = {'-', '--', '-.'};
for j = 1:3, plot(ax, o.chk, Ne(:, 4 + j), sT{j}, 'Color', cT{j}, 'LineWidth', 1.2); end
set(ax, 'XScale', 'log', 'YScale', 'log', 'XLim', [100 3e5], 'YLim', [80 1e6], 'XTick', [1e2 1e3 1e4 1e5], 'YTick', [1e2 1e3 1e4 1e5 1e6]);
finishAxes(ax, 'Months of record N', 'N \times squared error', false);
it = {legendItem('line', 'LSTD, four bases', pal.ink, '-', 1.4), legendItem('line', 'TD, \omega = 1', pal.purple, '-', 1.2), ...
      legendItem('line', 'TD, \omega = 10^{-2}', pal.yellow, '--', 1.2), legendItem('line', 'TD, \omega = 10^{-4}', pal.darkBlue, '-.', 1.2)};
w = legendWidths(it, 4); drawLegend(fig, [11.95, 3.5, sum(w), 4 * 0.40], it, 4, w);   % inside, upper left
say(lg, 'fig4c N %s\n  LSTD %s\n  TD %s\n', mat2str(o.chk), mat2str(Ne(:, 1)', 4), mat2str(Ne(:, 5:7), 4));
finishCanvas(fig, top, 2, {0.1, 'a'; 5.3, 'b'; 10.6, 'c'});        % one row of legend, the labels above it
saveFigure(fig, out, nm, lg);
end


function figTail(R, out, nm, lg)
% Theorem 5: (a) years for +-5 % of an exceedance probability, model-free against physics; (b) the dry decade.
pal = palette(); S = load(fullfile(R.out, 'E7_tail.mat')); E = S.E7;
fig = newFigure(16, 7); top = 5.15; yb = top + 0.12; nr = [];
ax = newAxes(fig, [1.8, 1.25, 5.2, 3.9]);
T = E.tab;
plot(ax, T(:, 1), T(:, 6), '-s', 'Color', pal.orange, 'MarkerSize', 4.5, 'MarkerFaceColor', pal.orange);
plot(ax, T(:, 1), T(:, 7), '-o', 'Color', pal.blue, 'MarkerSize', 4.5, 'MarkerFaceColor', pal.blue);
for i = 1:size(T, 1)
    text(T(i, 1), T(i, 6) * 1.4, sprintf('%.0f\\times', T(i, 8)), 'Parent', ax, 'FontName', fontName(), 'FontSize', fs(8), 'Color', pal.ink2, 'HorizontalAlignment', 'center');
end
set(ax, 'XScale', 'log', 'YScale', 'log', 'XLim', [6e-5 0.15], 'YLim', [50 3e4], 'XTick', [1e-4 1e-3 1e-2 0.1], 'YTick', [100 1000 1e4]);
set(ax, 'XDir', 'reverse');
finishAxes(ax, 'Exceedance probability p', 'Years for \pm5% (95%)', false);
nr(end + 1) = legendAbove(fig, 1.8, yb, {lm(legendItem('linemarker', 'empirical quantile (model-free)', pal.orange, '-', 1), 's', pal.orange), ...
    lm(legendItem('linemarker', 'plug-in of the physics', pal.blue, '-', 1), 'o', pal.blue)}, 7.5 - 1.8 - 0.1);
say(lg, 'fig5a p %s years model-free %s physics %s ratio %s\n', mat2str(T(:, 1)'), mat2str(T(:, 6)', 4), mat2str(T(:, 7)', 4), mat2str(T(:, 8)', 3));
% (b) dry decade
ax = newAxes(fig, [8.75, 1.25, 6.8, 3.9]);
pt = E.pt(:)'; t = 0:numel(pt) - 1;
plot(ax, [0 t(end)], 0.01 * [1 1], '--', 'Color', pal.muted, 'LineWidth', 0.8);
plot(ax, t, pt, '-', 'Color', pal.orange, 'LineWidth', 1.4);
set(ax, 'XLim', [0 120], 'YLim', [0 0.32], 'XTick', 0:24:120, 'YTick', 0:0.1:0.3);
finishAxes(ax, 'Month of the dry decade', 'Exceedance probability', false);
text(118, 0.252, 'expected months above the level:', 'Parent', ax, 'FontName', fontName(), 'FontSize', fs(8), 'Color', pal.ink2, 'HorizontalAlignment', 'right');
text(118, 0.226, sprintf('%.1f of 120 (normal climate: %.1f)', E.Edec, 1.2), 'Parent', ax, 'FontName', fontName(), 'FontSize', fs(8), 'Color', pal.ink2, 'HorizontalAlignment', 'right');
text(118, 0.032, 'normal climate: 0.01 every month', 'Parent', ax, 'FontName', fontName(), 'FontSize', fs(8), 'Color', pal.ink2, 'HorizontalAlignment', 'right');
say(lg, 'fig5b dry decade: p at months 12, 24, 60, 120: %.4f %.4f %.4f %.4f; expected months %.2f\n', pt(13), pt(25), pt(61), pt(min(121, end)), E.Edec);
finishCanvas(fig, top, nr, {0.1, 'a'; 7.5, 'b'});
saveFigure(fig, out, nm, lg);
end


function figWindow(R, out, nm, lg)
% Theorem 6: (a) best excess on windows of na rates and nb readings; (b) windows of readings only; (c) share of
% the filtered clay salt explained by windows.
pal = palette(); S = load(fullfile(R.out, 'E8_window.mat')); E = S.R; S2 = load(fullfile(R.out, 'E8_window2.mat')); E2 = S2.R;
fig = newFigure(16, 7); top = 5.15; yb = top + 0.12; nr = [];
ax = newAxes(fig, [1.35, 1.25, 4.5, 3.9]);
gr = E.grid(E.grid(:, 1) == 0, :);
edges = [-Inf 1e-6 1e-4 1e-3 1e-2 0.1 Inf]; cmap = flipud(sequential(pal, 6));   % darkest for the exact windows
for i = 1:size(gr, 1)
    na = gr(i, 2); nb = gr(i, 3); v = gr(i, 5);
    c = binIndex(v, edges); if isnan(c), c = 1; end
    patch('Parent', ax, 'XData', nb + 0.5 * [-1 1 1 -1], 'YData', na + 0.5 * [-1 -1 1 1], 'FaceColor', cmap(c, :), 'EdgeColor', 'w', 'LineWidth', 1.5);
    if abs(v) < 1e-9, s = 'exact'; elseif v < 1e-4, s = '<0.01'; elseif v < 1e-3, s = sprintf('%.3f', 100 * v); elseif v < 0.01, s = sprintf('%.2f', 100 * v); else, s = sprintf('%.1f', 100 * v); end
    tc = ifelse(c <= 3, [1 1 1], pal.ink);                     % white on the three dark classes
    text(nb, na, s, 'Parent', ax, 'FontName', fontName(), 'FontSize', fs(8), 'HorizontalAlignment', 'center', 'Color', tc);
end
set(ax, 'XLim', [0.5 5.5], 'YLim', [-0.5 4.5], 'XTick', 1:5, 'YTick', 0:4);
finishAxes(ax, 'Readings in the window', 'Past rates in the window', false);
ttl(ax, 'best excess cost (% of J^*)');
say(lg, 'fig6a grid (na nb excess%%): %s\n', mat2str([gr(:, 2:3), 100 * gr(:, 5)], 4));
% (b) readings only
ax = newAxes(fig, [7.25, 1.25, 3.15, 3.9]);
L = E.L(:)'; fo = E.fir_opt(:)'; ft = E.fir_trunc(:)'; ok = isfinite(fo) & L >= 4;
plot(ax, L(ok), 100 * (ft(ok) - E.Js) / E.Js, '--', 'Color', pal.orange, 'LineWidth', 1.2);
plot(ax, L(ok), 100 * (fo(ok) - E.Js) / E.Js, '-', 'Color', pal.blue, 'LineWidth', 1.4);
Lr = [12 48]; e12 = (fo(12) - E.Js) / E.Js;
plot(ax, Lr, 100 * e12 * (E.ctrl_poles(end) .^ (2 * (Lr - 12))), ':', 'Color', pal.ink, 'LineWidth', 1.0);
set(ax, 'YScale', 'log', 'XLim', [0 50], 'YLim', [0.05 1000], 'XTick', 0:12:48, 'YTick', [0.1 1 10 100 1000]);
finishAxes(ax, 'Readings in the window L', 'Excess cost (% of J^*)', false);
nr(end + 1) = legendAbove(fig, 7.25, yb, {legendItem('line', 'best rule', pal.blue, '-', 1.4), ...
    legendItem('line', 'truncated optimum', pal.orange, '--', 1.2), legendItem('line', sprintf('\\propto %.3f^{2L}', E.ctrl_poles(end)), pal.ink, ':', 1.0)}, 10.75 - 7.25 - 0.1);
say(lg, 'fig6b L %s optimised %s truncated %s\n', mat2str(L(ok)), mat2str(100 * (fo(ok) - E.Js) / E.Js, 4), mat2str(100 * (ft(ok) - E.Js) / E.Js, 4));
% (c) R2 of the filtered clay salt
ax = newAxes(fig, [13.05, 1.25, 2.5, 3.9]);
lab = {'4 + 4', '4 + 4 past', '3 + 4', '4 + 3', '0 + 8', '0 + 24'};
cols = [1 4 2 3 5 6]; r2 = E2.r2; nrw = numel(cols); yv = nrw:-1:1;
for j = 1:nrw
    for gi = [1 3]
        dy = ifelse(gi == 1, 0.18, -0.18); cc = ifelse(gi == 1, pal.blue, pal.orange);
        patch('Parent', ax, 'XData', [0 r2(gi, cols(j)) r2(gi, cols(j)) 0], 'YData', yv(j) + dy + 0.16 * [-1 -1 1 1], 'FaceColor', cc, 'EdgeColor', 'none');
    end
end
set(ax, 'XLim', [0 1], 'YLim', [0.4 nrw + 0.6], 'YTick', 1:nrw, 'YTickLabel', lab(end:-1:1), 'XTick', [0 0.5 1]);
finishAxes(ax, 'R^2, filtered clay salt', 'Rates + readings', false);
nr(end + 1) = legendAbove(fig, 11.55, yb, {legendItem('patch', 'gain 1', pal.blue, '-', 1), legendItem('patch', 'gain 0.4', pal.orange, '-', 1)}, 15.9 - 11.55);
say(lg, 'fig6c R2 rows gain 1, 0.8, 0.4; columns %s: %s\n', strjoin(E2.r2_cols, ' | '), mat2str(r2, 6));
finishCanvas(fig, top, nr, {0.1, 'a'; 6.0, 'b'; 10.75, 'c'});
saveFigure(fig, out, nm, lg);
end


function figLandscape(R, out, nm, lg)
% Proposition 2 and 3: (a) policy gradient from 100 random starts on six windows; (b) the limits; (c) exact
% and projected policy iteration.
pal = palette(); Js = R.Js;
fig = newFigure(16, 7); top = 5.15; yb = top + 0.12; nr = [];
ax = newAxes(fig, [1.35, 1.25, 4.1, 3.9]); ax2 = newAxes(fig, [6.75, 1.25, 4.4, 3.9]);
cols = {pal.blue, pal.aqua, pal.orange, pal.lightBlue, pal.purple, pal.ink2}; mk = {'o', '^', 's', '>', 'd', 'v'}; items = {};
nms = {'4 + 5', '4 + 4p', '2 + 3', '1 + 2', '4 + 4', '3 + 4'};
order = [1 5 2 6 3 4]; tl = {}; stall = zeros(0, 2);
for jj = 1:numel(order)
    w = order(jj);
    fn = fullfile(R.out, sprintf('E10_landscape_w%d.mat', w));
    if ~exist(fn, 'file'), continue; end
    S = load(fn); E = S.E; o = E.out; if numel(o) < 50, continue; end
    Jl = E.lim(1, 1); ck = reshape([o.Jck], numel(E.ck), [])'; Jf = [o.Jf];
    gap = (ck - Jl) / Js; gap(gap < 1e-16) = 1e-16;
    md = median(gap, 1); q9 = yg_quantile(gap, 0.9); x = E.ck + 1;
    plot(ax, x, md, '-', 'Color', cols{jj}, 'Marker', mk{jj}, 'MarkerSize', 4, 'MarkerFaceColor', cols{jj});
    plot(ax, x, q9, ':', 'Color', cols{jj}, 'LineWidth', 0.8);
    fg = (Jf - Jl) / Js; fg(fg < 1e-15) = 1e-15;
    rand('state', w); xj = jj + 0.5 * (rand(size(fg)) - 0.5);
    plot(ax2, xj, fg, mk{jj}, 'MarkerSize', 3, 'MarkerEdgeColor', cols{jj}, 'MarkerFaceColor', 'none', 'LineWidth', 0.5);
    items{end + 1} = lm(legendItem('linemarker', nms{w}, cols{jj}, '-', 1.0), mk{jj}, cols{jj}); %#ok<AGROW>
    tl{end + 1} = strrep(nms{w}, ' ', ''); %#ok<AGROW>
    if size(E.lim, 1) > 1, stall(end + 1, :) = [jj, max((E.lim(2:end, 1) - Jl) / Js)]; end %#ok<AGROW>
    say(lg, 'fig7 %s: limit %.10f (excess %.5f%%), %d starts, median gap at checkpoints %s; final gaps max %.2e\n', nms{w}, Jl, ...
        100 * (Jl - Js) / Js, numel(o), mat2str(md, 3), max((Jf - Jl) / Js));
end
set(ax, 'XScale', 'log', 'YScale', 'log', 'XLim', [1 2000], 'YLim', [1e-8 100], 'XTick', [1 10 100 1000], 'YTick', [1e-8 1e-6 1e-4 1e-2 1 100]);
finishAxes(ax, 'Gradient steps + 1', ['(J ', minusSign(), ' J_{lim}) / J^*'], false);
if ~isempty(items), nr(end + 1) = legendAbove(fig, 1.35, yb, items, 4.3); end
set(ax2, 'YScale', 'log', 'XLim', [0.4 numel(order) + 0.6], 'YLim', [1e-15 1e-3], 'XTick', 1:numel(tl), 'XTickLabel', tl, 'YTick', [1e-15 1e-12 1e-9 1e-6 1e-3]);
finishAxes(ax2, 'Window (rates + readings)', ['Final (J ', minusSign(), ' J_{lim}) / J^*'], false);
for s = 1:size(stall, 1)                                   % starts that stalled near the edge of the stable set
    text(stall(s, 1) - 0.3, stall(s, 2), {'stalled near the', 'stability edge'}, 'Parent', ax2, 'FontName', fontName(), ...
        'FontSize', fs(8), 'Color', pal.ink2, 'HorizontalAlignment', 'right', 'VerticalAlignment', 'middle');
end
% (c) policy iteration
S = load(fullfile(R.out, 'E11_closure.mat')); E = S.E11;
ax = newAxes(fig, [12.45, 1.25, 3.4, 3.9]);
h = E.hseq; it = 0:numel(h) - 1; h(h <= 0) = 1e-16;
plot(ax, it, 100 * h, '-o', 'Color', pal.blue, 'MarkerSize', 4.5, 'MarkerFaceColor', pal.blue);
rl = E.rules; pk = {'s', 'd', '^', 'v'}; ii = 0;
for i = [4 5 6 1]
    ii = ii + 1; a = (rl{i}.Japi - Js) / Js; a0 = (rl{i}.J - Js) / Js;
    seq = [a0, a]; fin = isfinite(seq) & ~isnan(seq); kfin = find(fin); seq(seq <= 0) = 1e-16;
    plot(ax, kfin - 1, 100 * seq(kfin), '--', 'Color', pal.orange, 'Marker', pk{ii}, 'MarkerSize', 4, 'MarkerFaceColor', 'w');
    kinf = find(~fin, 1);
    if ~isempty(kinf), plot(ax, kinf - 1, 3e4, 'x', 'MarkerSize', 7, 'Color', pal.orange, 'LineWidth', 1.2); end
    say(lg, 'fig7c projected PI from %s (marker %s): %s\n', rl{i}.name, pk{ii}, mat2str(100 * seq, 4));
end
plot(ax, [-0.5 9], 1e4 * [1 1], ':', 'Color', pal.muted, 'LineWidth', 0.6);
text(5.6, 3e4, 'unstable', 'Parent', ax, 'FontName', fontName(), 'FontSize', fs(8), 'Color', pal.ink2, 'HorizontalAlignment', 'center', 'VerticalAlignment', 'middle');
set(ax, 'YScale', 'log', 'XLim', [-0.5 9], 'YLim', [1e-14 1e5], 'XTick', 0:2:8, 'YTick', [1e-12 1e-8 1e-4 1 1e4]);
finishAxes(ax, 'Improvement steps', 'Excess cost (% of J^*)', false);
nr(end + 1) = legendAbove(fig, 12.45, yb, {lm(legendItem('linemarker', 'exact (filter)', pal.blue, '-', 1), 'o', pal.blue), ...
    lm(legendItem('linemarker', 'projected (window)', pal.orange, '--', 1), 's', 'w')}, 15.9 - 12.45);
say(lg, 'fig7c exact policy iteration from gain 0.4: %s\n', mat2str(100 * E.hseq, 4));
finishCanvas(fig, top, nr, {0.1, 'a'; 5.55, 'b'; 11.25, 'c'});
saveFigure(fig, out, nm, lg);
end


function figDeep(R, out, nm, lg)
% The three errors of deep agents (E9): (a) estimation and optimisation errors and the total; (b) certificate
% during training; (c) the filtered clay salt in the window, beyond a random departure of the same excess (E9b).
pal = palette(); rr = {};
for part = 1:4
    fn = fullfile(R.out, sprintf('E9_deep_part%d.mat', part));
    if exist(fn, 'file'), S = load(fn); rr = [rr, S.res]; end %#ok<AGROW>
end
Js = R.Js; n = numel(rr); key = zeros(n, 4);
for i = 1:n, ru = rr{i}.run; key(i, :) = [~strcmp(ru.world, 'true'), ru.N, ~strcmp(ru.win, 'cur'), ru.seed]; end
[~, o] = sortrows(key); rr = rr(o); key = key(o, :);
cur = find(key(:, 3) == 0)';
fig = newFigure(16, 7); top = 5.15; yb = top + 0.12; nr = [];
xa = [1.35, 6.75]; xb = [7.95, 10.75]; xc = [12.35, 15.85];
ax = newAxes(fig, [xa(1), 1.35, xa(2) - xa(1), 3.8]);
x = 0; xg = []; xl = {}; prev = [-1 -1]; grp = [];
for i = cur
    r = rr{i}; g = key(i, 1:2);
    if any(g ~= prev)
        if ~isempty(grp), xg(end + 1) = mean(grp); end %#ok<AGROW>
        x = x + 0.6; prev = g; grp = [];
        xl{end + 1} = ifelse(g(1) == 0, 'truth', sprintf('%d years', g(2) / 12)); %#ok<AGROW>
    end
    x = x + 1; grp(end + 1) = x; %#ok<AGROW>
    es = max(r.est, 0) / Js; op = r.opt_world / Js; tt = r.total / Js;
    patch('Parent', ax, 'XData', x + 0.35 * [-1 1 1 -1], 'YData', 100 * [0 0 es es], 'FaceColor', pal.lightBlue, 'EdgeColor', 'none');
    patch('Parent', ax, 'XData', x + 0.35 * [-1 1 1 -1], 'YData', 100 * (es + [0 0 op op]), 'FaceColor', pal.orange, 'EdgeColor', 'none');
    plot(ax, x * [1 1], 100 * (tt + 1.96 * r.total_se / Js * [-1 1]), '-', 'Color', pal.ink, 'LineWidth', 0.9);
    plot(ax, x, 100 * tt, 'o', 'MarkerSize', 4.5, 'MarkerFaceColor', 'w', 'MarkerEdgeColor', pal.ink, 'LineWidth', 0.9);
    say(lg, 'fig8a %s N %d seed %d: estimation %.4f%% optimisation %.4f%% total %.4f%% +- %.4f\n', ifelse(g(1) == 0, 'true', 'phys4'), ...
        r.run.N, r.run.seed, 100 * es, 100 * op, 100 * tt, 196 * r.total_se / Js);
end
xg(end + 1) = mean(grp);
set(ax, 'XLim', [0.5 x + 0.7], 'YLim', [0 6], 'XTick', xg, 'XTickLabel', xl, 'YTick', 0:1:6);
finishAxes(ax, 'Training world (truth, or years of logs)', 'Excess cost (% of J^*)', false);
nr(end + 1) = legendAbove(fig, xa(1), yb, {legendItem('patch', 'estimation', pal.lightBlue, '-', 1), legendItem('patch', 'optimisation', pal.orange, '-', 1), ...
    lm(legendItem('linemarker', 'measured total', pal.ink, 'none', 1), 'o', 'w')}, xa(2) - xa(1) + 0.3);
% (b) certificate during training (the delayed window: less its approximation error)
ax = newAxes(fig, [xb(1), 1.35, xb(2) - xb(1), 3.8]);
for i = cur
    if key(i, 1) ~= 0, continue; end
    c = rr{i}.hist.ck;
    plot(ax, c(:, 1), 100 * c(:, 2) / Js, '-', 'Color', pal.blue, 'LineWidth', 1.1);
end
idl = find(key(:, 3) == 1, 1);
if ~isempty(idl)
    c = rr{idl}.hist.ck; plot(ax, c(:, 1), 100 * (c(:, 2) - rr{idl}.app) / Js, '--', 'Color', pal.orange, 'LineWidth', 1.1);
    say(lg, 'fig8b delayed: certificate less approximation %.3f%% -> %.3f%%\n', 100 * (c([1 end], 2) - rr{idl}.app) / Js);
end
set(ax, 'YScale', 'log', 'XLim', [0 3000], 'YLim', [0.3 30], 'XTick', 0:1000:3000, 'YTick', [0.3 1 3 10 30]);
finishAxes(ax, 'Training steps', 'Certificate (% of J^*)', false);
nr(end + 1) = legendAbove(fig, xb(1), yb, {legendItem('line', 'three seeds', pal.blue, '-', 1.1), legendItem('line', 'delayed window', pal.orange, '--', 1.1)}, xb(2) - xb(1) + 0.3);
% (c) the clay salt that each agent keeps in its window, beyond a random departure of the same excess (E9b)
ax = newAxes(fig, [xc(1), 1.35, xc(2) - xc(1), 3.8]);
S = load(fullfile(R.out, 'E9b_r2dev.mat')); T = S.R.netw;
plot(ax, [0 3], [0 0], '-', 'Color', pal.refGray, 'LineWidth', 0.8);
for i = 1:size(T, 1)
    x = 100 * T(i, 4); dw = T(i, 6) - T(i, 8); ds = T(i, 6) - T(i, 9);
    plot(ax, x * [1 1], [dw ds], '-', 'Color', pal.barGray, 'LineWidth', 0.9);
    plot(ax, x, dw, 'o', 'MarkerSize', 4.5, 'MarkerFaceColor', pal.blue, 'MarkerEdgeColor', pal.blue);
    plot(ax, x, ds, 'o', 'MarkerSize', 4.5, 'MarkerFaceColor', 'w', 'MarkerEdgeColor', pal.orange, 'LineWidth', 0.9);
    say(lg, 'fig8c N %d seed %d: optimisation %.4f%%, R2 %.4f, white law %.4f, slow law %.4f\n', T(i, 2), T(i, 3), 100 * T(i, 4), T(i, 6), T(i, 8), T(i, 9));
end
set(ax, 'XLim', [0 3], 'YLim', [-0.2 0.1], 'XTick', 0:1:3, 'YTick', -0.2:0.1:0.1);
finishAxes(ax, 'Optimisation error (%)', '\DeltaR^2 of the clay salt', false);
nr(end + 1) = legendAbove(fig, xc(1), yb, {lm(legendItem('linemarker', 'vs white departure', pal.blue, 'none', 1), 'o', pal.blue), ...
    lm(legendItem('linemarker', 'vs slow departure', pal.orange, 'none', 1), 'o', 'w')}, xc(2) - xc(1) + 0.1);
finishCanvas(fig, top, nr, {0.1, 'a'; xb(1) - 1.05, 'b'; xc(1) - 1.05, 'c'});
saveFigure(fig, out, nm, lg);
end

% ---------------------------------------------------------------------------------------------------- layout
function w = legendWidths(items, nRows)
% Column widths (design units) of a legend whose columns are filled from top to bottom: the symbol and the
% longest label of each column (0.135 units per character of Arial at 10 pt).
nCols = ceil(numel(items) / nRows); w = zeros(1, nCols);
for k = 1:numel(items)
    c = floor((k - 1) / nRows) + 1;
    lab = regexprep(items{k}.label, '\\[a-zA-Z]+', 'x'); lab = regexprep(lab, '[_^{}]', '');
    nch = sum(double(lab) < 128 | double(lab) >= 192);      % characters, not UTF-8 bytes
    w(c) = max(w(c), 1.1 + 0.135 * nch);
end
end

function nr = legendAbove(fig, x0, yb, items, maxW, rowH)
% Legend without a frame with its bottom at YB and its left end at X0, in the fewest rows whose columns fit
% into MAXW design units (the width of the panel). Returns the number of rows.
if nargin < 6, rowH = 0.40; end
for nr = 1:numel(items)
    w = legendWidths(items, nr);
    if sum(w) <= maxW, break; end
end
drawLegend(fig, [x0, yb, sum(w), nr * rowH], items, nr, w);
end

function finishCanvas(fig, axTop, nr, labels)
% Height of the canvas from the tallest legend above the panels (NR rows); the panel labels {x, 'a'} stand on
% one line at the top, to the left of the legends.
rowH = 0.40; nr = max([nr(:); 0]);
yTop = axTop + ifelse(nr > 0, 0.12 + nr * rowH + 0.02, 0.55);
H = yTop + 0.1; w = 16 * scl(); h = H * scl();
set(fig, 'Position', [2 2 w h], 'PaperSize', [w h], 'PaperPosition', [0 0 w h]);
ax = axes('Parent', fig, 'Units', 'centimeters', 'Position', [0 0 w h], 'Visible', 'off', 'XLim', [0 16], 'YLim', [0 H]);
for k = 1:size(labels, 1)
    text(labels{k, 1}, yTop, ['(' labels{k, 2} ')'], 'Parent', ax, 'FontName', fontName(), 'FontSize', 12, 'FontWeight', 'bold', ...
         'HorizontalAlignment', 'left', 'VerticalAlignment', 'top', 'Clipping', 'off');
end
end

% ---------------------------------------------------------------------------------------------------- helpers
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
