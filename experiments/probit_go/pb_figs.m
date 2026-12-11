function pb_figs(which)
%PB_FIGS  Figures of the PROBIT-GO article from the result files of the synthetic experiments (out/*.mat).
%   1 the exact posterior (E1, Theorem 1)            2 the screen transform (E2, Theorem 2)
%   3 the laboratory window (E3, Proposition 1)      4 the worth of a report (E4, Theorem 3)
%   5 dropping and clipping (E5, Proposition 2)      6 width and screen from the evidence (E6)
%   7 the exact filter (E7, Theorem 5)               8 three years of monitoring (E8)
%   9 the worked example and a logistic profile (Appendix B, E9)
%   Figures above 9 are those of the field site; they are drawn by res_fk/pb_figs_fk.m, which is not part
%   of the repository, with the helpers of this file.
%   GNU Octave without a display: xvfb-run -a octave --no-gui --eval "pb_figs"
%
%   Artwork: 190 mm wide (double column), Arial 10 pt (axis titles 11 pt, panel labels 12 pt bold), lines of
%   at least 0.5 pt, colours of Okabe and Ito doubled by line style or marker. Written to figs/ as PDF
%   (vector), PNG at 600 dpi (figs/hires) and PNG at 300 dpi. Positions are in design units: the canvas is
%   16 units wide and one unit is 190/16 mm. Every number drawn is printed to figs/log_figs.txt.
nPub = 9;
here = pb_setup(); out = fullfile(here, 'figs'); if ~exist(fullfile(out, 'hires'), 'dir'), mkdir(fullfile(out, 'hires')); end
addpath(fullfile(here, 'res_fk'));
hasFk = exist('pb_figs_fk', 'file') == 2;
if nargin < 1, which = 1:nPub; if hasFk, which = 1:nPub + pb_figs_fk(); end, end
if exist('OCTAVE_VERSION', 'builtin') ~= 0
    warning('off', 'Octave:print:figure-too-large');
    if any(strcmp(available_graphics_toolkits(), 'qt')), graphics_toolkit('qt'); end
end
lg = fopen(fullfile(out, 'log_figs.txt'), ifelse(nargin < 1, 'w', 'a'));
lgFk = -1;                                                  % numbers of the field figures stay with the field files
if hasFk, lgFk = fopen(fullfile(here, 'res_fk', 'log_figs_fk.txt'), ifelse(nargin < 1, 'w', 'a')); end
R.out = fullfile(here, 'out'); R.P = pb_par(); R.here = here;
figs = {'pb_fig1_exact', @figExact; 'pb_fig2_screen', @figScreen; 'pb_fig3_window', @figWindow; ...
        'pb_fig4_worth', @figWorth; 'pb_fig5_drop', @figDrop; 'pb_fig6_evidence', @figEvidence; ...
        'pb_fig7_filter', @figFilter; 'pb_fig8_compare', @figCompare; 'pb_fig11_example', @figExample};
for k = which(:)'
    try
        if k <= nPub
            figs{k, 2}(R, out, figs{k, 1}, lg);
        elseif hasFk
            pb_figs_fk(k - nPub, R, out, lgFk, helpers());
        end
    catch err
        where = '';
        if ~isempty(err.stack), where = sprintf(' (%s line %d)', err.stack(1).name, err.stack(1).line); end
        say(lg, 'SKIPPED figure %d: %s%s\n', k, err.message, where);
        close all;
    end
end
fclose(lg); if lgFk > 0, fclose(lgFk); end
end

% ---------------------------------------------------------------------------------------------------- figures

function figExample(R, out, nm, lg)
% Appendix B and E9: (a) prior and posterior laws of the depth of the mixing zone at the supply well after one
% sample reported in five ways; (b) error of the transformed depth when the profile is logistic.
S = load(fullfile(R.out, 'example.mat')); X = S.R; S = load(fullfile(R.out, 'profile.mat')); Y = S.R;
pal = palette(); s = X.s;
fig = newFigure(16, 7.4);
ax = newAxes(fig, [1.45, 1.35, 6.0, 3.75]);
z = linspace(28, 47, 1901); dz = z(2) - z(1);
prior = normpdf_((z - X.m0) / X.sd0) / X.sd0;
col = {pal.blue, pal.aqua, pal.purple, pal.orange, pal.ink}; sty = {'-', '--', '-', '-.', ':'};
plot(ax, [X.Tl X.Tl], [0 0.5], '-', 'Color', pal.refGray, 'LineWidth', 0.8);
plot(ax, z, prior, '-', 'Color', pal.muted, 'LineWidth', 1.0);
pk = zeros(1, 5);
for k = 1:5
    r = X.rep(k);
    if strcmp(r.kind, 'lin')
        p = normpdf_((z - r.mean) / r.sd) / r.sd;
    else
        lo = r.lo; hi = r.hi; if isempty(lo), lo = -Inf; end; if isempty(hi), hi = Inf; end
        p = prior .* (normcdf_((hi - z) / s) - normcdf_((lo - z) / s)); p = p / (sum(p) * dz);
        mz = sum(z .* p) * dz;
        assert(abs(mz - r.mean) < 0.01, 'example: posterior mean of report %d', k);
    end
    pk(k) = max(p);
    plot(ax, z, p, sty{k}, 'Color', col{k}, 'LineWidth', 1.3);
end
set(ax, 'XLim', [28 47], 'XTick', 28:4:44, 'YLim', [0 0.5], 'YTick', 0:0.1:0.5);
text(X.Tl - 0.3, 0.47, '250 mg/L', 'Parent', ax, 'FontName', fontName(), 'FontSize', fs(8), 'HorizontalAlignment', 'right', 'Color', pal.ink2);
finishAxes(ax, 'Depth of the mixing zone, \zeta (m)', 'Probability density (1/m)', false); ttl(ax, 'One sample, five reports'); panelLabel(ax, 'a', 1.3);
say(lg, '%s: (a) prior N(%.3f, %.3f^2); posterior means %s, sd %s, peaks %s; T(f(250)) %.3f\n', nm, X.m0, X.sd0, ...
    mat2str([X.rep.mean], 4), mat2str([X.rep.sd], 3), mat2str(pk, 3), X.Tl);
items = {legendItem('line', 'Prior', pal.muted, '-', 1.0), legendItem('line', 'Value 120 mg/L', pal.blue, '-', 1.3), ...
         legendItem('line', '< 50 mg/L', pal.aqua, '--', 1.3), legendItem('line', ['Class 200' endash() '300'], pal.purple, '-', 1.3), ...
         legendItem('line', 'Switch > 250', pal.orange, '-.', 1.3), legendItem('line', 'Plain probit', pal.ink, ':', 1.3)};
drawLegendAuto(fig, 1.2, 5.75, items, 3);
ax = newAxes(fig, [9.6, 1.35, 6.0, 3.75]);
patch('Parent', ax, 'XData', [0 60 60 0], 'YData', s * [-1 -1 1 1], 'FaceColor', [0.93 0.93 0.91], 'EdgeColor', 'none');
plot(ax, [0 60], [0 0], '-', 'Color', pal.refGray, 'LineWidth', 0.6);
cg = {pal.blue, pal.orange}; sg = {'-', '--'};
for g = 1:2
    plot(ax, Y.u(g, :), Y.bias(g, :), sg{g}, 'Color', cg{g}, 'LineWidth', 1.3);
    yb = -3.55 + 0.3 * (g - 1);
    plot(ax, Y.Wu(g, :), [yb yb], '-', 'Color', cg{g}, 'LineWidth', 3.0);
end
set(ax, 'XLim', [0 60], 'XTick', 0:10:60, 'YLim', [-4 4], 'YTick', -4:2:4);
finishAxes(ax, 'Depth of the mixing zone, u (m)', 'Depth error (m)', false);
ttl(ax, 'Logistic profile, erf transform'); panelLabel(ax, 'b', 1.3);
say(lg, '%s: (b) max |error| inside the window %s m, at 250 mg/L %s m; windows %s\n', nm, mat2str(Y.maxin, 3), mat2str(Y.atlim, 3), mat2str(Y.Wu, 4));
items = {legendItem('line', 'Port at 20 m', pal.blue, '-', 1.3), legendItem('line', ['Screen 10' endash() '30 m'], pal.orange, '--', 1.3), ...
         legendItem('patch', ['Within ' char([194 177]) 's'], [0.93 0.93 0.91], '', 1), legendItem('line', 'Window (Prop. 1)', pal.ink2, '-', 3.0)};
drawLegendAuto(fig, 9.35, 5.75, items, 3);
saveFigure(fig, out, nm, lg);
end
function figExact(R, out, nm, lg)
% Theorem 1: (a) standardised differences against likelihood weighting; (b, c) separation of variables against
% rejection for the truncated law of one campaign.
S = load(fullfile(R.out, 'exact.mat')); E = S.R; pal = palette(); X2 = E.X2; X3 = E.X3;
fig = newFigure(16, 6.0);
% (a)
ax = newAxes(fig, [1.45, 1.35, 5.2, 3.75]);
z = [X2.z_mean(:)', X2.z_alarm, X2.z_logZ]; n = numel(z);
patch('Parent', ax, 'XData', [0.4 n + 0.6 n + 0.6 0.4], 'YData', [-2 -2 2 2], 'FaceColor', [0.94 0.94 0.92], 'EdgeColor', 'none');
plot(ax, [0.4 n + 0.6], [0 0], '-', 'Color', pal.muted, 'LineWidth', 0.6);
plot(ax, 1:n, z, 'o', 'Color', pal.blue, 'MarkerFaceColor', pal.blue, 'MarkerSize', 5.5);
labs = {'\zeta_1', '\zeta_2', '\zeta_3', '\zeta_4', 'h_1', 'h_2', 'E', 'Pr', 'log p'};
set(ax, 'XLim', [0.4 n + 0.6], 'XTick', 1:n, 'XTickLabel', labs, 'YLim', [-3 3], 'YTick', -3:1:3);
finishAxes(ax, '', 'Standardised difference', false); ttl(ax, 'Theorem 1 against weighting'); panelLabel(ax, 'a', 1.3);
say(lg, '%s: (a) z = %s\n', nm, mat2str(z, 3));
% (b) means
ax = newAxes(fig, [7.6, 1.35, 3.3, 3.75]);
plot(ax, X3.n, X3.dmean, '-o', 'Color', pal.blue, 'MarkerFaceColor', pal.blue, 'MarkerSize', 5, 'LineWidth', 1.2);
plot(ax, [100 3e4], [2 2], ':', 'Color', pal.ink, 'LineWidth', 0.8);
set(ax, 'XScale', 'log', 'YScale', 'log', 'XLim', [150 3e4], 'XTick', [256 1024 4096 16384], 'YLim', [0.5 30], 'YTick', [1 2 5 10 20]);
finishAxes(ax, 'Lattice points per shift', 'Mean (standard errors)', false); ttl(ax, 'Means'); panelLabel(ax, 'b', 1.3);
% (c) covariances
ax = newAxes(fig, [12.6, 1.35, 3.3, 3.75]);
plot(ax, X3.n, X3.dcov, '-s', 'Color', pal.orange, 'MarkerFaceColor', 'w', 'MarkerSize', 5, 'LineWidth', 1.2);
set(ax, 'XScale', 'log', 'YScale', 'log', 'XLim', [150 3e4], 'XTick', [256 1024 4096 16384], 'YLim', [5e-4 0.05], 'YTick', [0.001 0.01]);
finishAxes(ax, 'Lattice points per shift', 'Covariance (largest)', false); ttl(ax, 'Covariances'); panelLabel(ax, 'c', 1.3);
say(lg, '%s: (b) means %s s.e., (c) covariances %s for n = %s\n', nm, mat2str(X3.dmean, 3), mat2str(X3.dcov, 3), mat2str(X3.n));
saveFigure(fig, out, nm, lg);
end

function figScreen(R, out, nm, lg)
% Theorem 2: (a) probit of the screen average; (b) its slope at the centre; (c) error of the plain probit at
% the supply well.
S = load(fullfile(R.out, 'screen.mat')); E = S.R; pal = palette(); X2 = E.X2; X3 = E.X3; P = R.P;
col = {pal.ink, pal.blue, pal.aqua, pal.purple}; sty = {'-', '-', '--', '-.'};
fig = newFigure(16, 7.4);
% (a)
ax = newAxes(fig, [1.35, 1.35, 3.8, 3.75]);
for k = 1:4
    plot(ax, X2.u, X2.q(k, :), sty{k}, 'Color', col{k}, 'LineWidth', 1.3);
end
set(ax, 'XLim', [-10 50], 'XTick', -10:10:50, 'YLim', [-8 8], 'YTick', -8:4:8);
finishAxes(ax, 'Depth u (m)', 'Probit of the sample', false); ttl(ax, 'Screens centred at 20 m'); panelLabel(ax, 'a', 1.2);
% (b)
ax = newAxes(fig, [6.55, 1.35, 3.8, 3.75]); r = linspace(0.2, 11, 200); w = P.w;
cf = sqrt(2 * pi) * (2 * normcdf_(r / 2) - 1) ./ (r * w);
plot(ax, r, cf, '-', 'Color', pal.blue, 'LineWidth', 1.3);
plot(ax, r, 1 ./ (w * sqrt(1 + r.^2 / 12)), '--', 'Color', pal.orange, 'LineWidth', 1.2);
plot(ax, [0 11], [1 1] / w, ':', 'Color', pal.ink, 'LineWidth', 1.0);
plot(ax, X2.ratio, X2.c_num, 'o', 'Color', pal.blue, 'MarkerFaceColor', pal.blue, 'MarkerSize', 5);
set(ax, 'XLim', [0 11], 'XTick', 0:2:10, 'YLim', [0 0.28], 'YTick', 0:0.05:0.25);
finishAxes(ax, 'Screen length / width, l/w', 'Slope at the centre (1/m)', false); ttl(ax, 'Not linear'); panelLabel(ax, 'b', 1.2);
say(lg, '%s: (b) centre slope numeric %s formula %s 1/w_e %s\n', nm, mat2str(X2.c_num, 6), mat2str(X2.c_formula, 6), mat2str(X2.inv_we, 6));
% (c)
ax = newAxes(fig, [11.75, 1.35, 3.8, 3.75]);
patch('Parent', ax, 'XData', [P.screen(1) P.screen(2) P.screen(2) P.screen(1)], 'YData', [-9 -9 9 9], 'FaceColor', [0.94 0.94 0.92], 'EdgeColor', 'none');
plot(ax, X3.ug, X3.err_point, '-', 'Color', pal.yellow, 'LineWidth', 1.5);
plot(ax, X3.ug, X3.err_we, '--', 'Color', pal.orange, 'LineWidth', 1.3);
plot(ax, [X3.ug(1) X3.ug(end)], [0 0], '-', 'Color', pal.ink, 'LineWidth', 0.8);
set(ax, 'XLim', [10 55], 'XTick', 10:10:50, 'YLim', [-9 9], 'YTick', -8:4:8);
finishAxes(ax, 'Depth u (m)', 'Error of the reading (m)', false); ttl(ax, 'Supply well, screen shaded'); panelLabel(ax, 'c', 1.2);
say(lg, '%s: (c) error at u = 20 30 38 45: point %s, moment-matched %s\n', nm, mat2str(interp1(X3.ug, X3.err_point, [20 30 38 45]), 3), ...
    mat2str(interp1(X3.ug, X3.err_we, [20 30 38 45]), 3));
items = {legendItem('line', 'Point', pal.ink, '-', 1.3), legendItem('line', 'Screen 10 m', pal.blue, '-', 1.3), ...
         legendItem('line', 'Screen 20 m', pal.aqua, '--', 1.3), legendItem('line', 'Screen 40 m', pal.purple, '-.', 1.3), ...
         lm(legendItem('linemarker', 'Centre slope: numerical, Eq.', pal.blue, '-', 1.3), 'o', pal.blue), ...
         legendItem('line', 'Moment-matched width', pal.orange, '--', 1.3), legendItem('line', 'Tail slope 1/w', pal.ink, ':', 1.0), ...
         legendItem('line', 'Point at the screen centre', pal.yellow, '-', 1.5)};
drawLegendAuto(fig, 0.9, 6.0, items, 3);
saveFigure(fig, out, nm, lg);
end

function figWindow(R, out, nm, lg)
% Lemma 2 and Proposition 1: (a) the transformed error against chloride and the windows; (b) coverage by class.
S = load(fullfile(R.out, 'lab.mat')); E = S.R; pal = palette(); P = R.P; X2 = E.X2;
fig = newFigure(16, 6.4);
% (a)
ax = newAxes(fig, [1.45, 1.35, 6.3, 3.75]); dC = P.err.Cs - P.err.Cf;
geo = {struct('kind', 'point', 'z', 30), struct('kind', 'box', 'z1', P.screen(1), 'z2', P.screen(2))};
col = {pal.blue, pal.orange}; sty = {'-', '--'};
C = logspace(0, log10(2.15e4), 600); f = (C - P.err.Cf) / dC; ok = f > 1e-7 & f < 1 - 1e-7;
for g = 1:2
    [W, tauf] = pb_window(geo{g}, P.w, P.s, P.kappa, P.err);
    Cw = P.err.Cf + W.f * dC;
    patch('Parent', ax, 'XData', [Cw(1) Cw(2) Cw(2) Cw(1)], 'YData', [0.01 0.01 0.5 0.5] * (1 + 0.4 * (g - 1)), ...
          'FaceColor', col{g}, 'FaceAlpha', 0.12, 'EdgeColor', 'none');
    t = NaN(size(C)); t(ok) = tauf(f(ok)) / P.s;
    plot(ax, C, t, sty{g}, 'Color', col{g}, 'LineWidth', 1.4);
    say(lg, '%s: (a) geometry %d: window %s mg/L, tau_min/s %.4f\n', nm, g, mat2str(Cw, 4), W.taumin / P.s);
end
plot(ax, [1 3e4], [1 1] * P.kappa, '-', 'Color', pal.ink, 'LineWidth', 0.8);
for L = P.RL, plot(ax, [L L], [0.01 100], ':', 'Color', pal.ink, 'LineWidth', 1.0); end
set(ax, 'XScale', 'log', 'YScale', 'log', 'XLim', [1 3e4], 'XTick', [1 10 100 1000 10000], 'YLim', [0.01 100], 'YTick', [0.01 0.1 1 10 100]);
finishAxes(ax, 'Chloride of the sample (mg/L)', 'Transformed error \tau/s', false); ttl(ax, 'Window \tau \leq 0.5 s, reporting limits dotted'); panelLabel(ax, 'a', 1.3);
% (b)
ax = newAxes(fig, [9.6, 1.35, 6.0, 3.75]);
cls = find(X2.n(1:3) > 0); mcol = {pal.blue, pal.orange, pal.purple, pal.ink}; mk = 'osd^'; off = [-0.24 -0.08 0.08 0.24];
plot(ax, [0.5 numel(cls) + 0.5], [0.9 0.9], ':', 'Color', pal.ink, 'LineWidth', 0.9);
for m = 1:4
    for c = 1:numel(cls)
        v = X2.cover(cls(c), m);
        plot(ax, [c c] + off(m), [0 v], '-', 'Color', mcol{m}, 'LineWidth', 1.0);
        plot(ax, c + off(m), v, mk(m), 'Color', mcol{m}, 'MarkerFaceColor', mcol{m}, 'MarkerSize', 5);
    end
end
lab = {'Inside', 'Fresher', 'Saltier'};
set(ax, 'XLim', [0.5 numel(cls) + 0.5], 'XTick', 1:numel(cls), 'XTickLabel', lab(cls), 'YLim', [0 1], 'YTick', 0:0.2:1);
finishAxes(ax, 'Class of the sample', 'Coverage of 90% intervals', false); ttl(ax, 'One port at 30 m'); panelLabel(ax, 'b', 1.3);
say(lg, '%s: (b) n %s, coverage rule/delta/plain/exact by class %s\n', nm, mat2str(X2.n), mat2str(X2.cover, 3));
items = {legendItem('line', 'Port (point)', pal.blue, '-', 1.4), legendItem('line', 'Supply screen', pal.orange, '--', 1.4), ...
         legendItem('marker', 'Rule', pal.blue, 'o', 5), legendItem('marker', 'Delta method', pal.orange, 's', 5), ...
         legendItem('marker', 'Plain', pal.purple, 'd', 5), legendItem('marker', 'Exact', pal.ink, '^', 5)};
drawLegendAuto(fig, 1.2, 5.75, items, 1);
saveFigure(fig, out, nm, lg);
end

function figWorth(R, out, nm, lg)
% Theorem 3 and Corollary 2: (a) Psi of switches, censoring and classes; (b) expected posterior sd per sample.
S = load(fullfile(R.out, 'info.mat')); E = S.R; pal = palette(); X1 = E.X1; X2 = E.X2; P = R.P;
fig = newFigure(16, 7.1);
% (a)
ax = newAxes(fig, [1.45, 1.35, 5.4, 3.75]); a = linspace(-3, 3, 400);
sw = pb_psi([-Inf(numel(a), 1), a(:), Inf(numel(a), 1)], [0 0]);
ce = pb_psi([-Inf(numel(a), 1), a(:), Inf(numel(a), 1)], [0 1]);
plot(ax, a, sw, '-', 'Color', pal.blue, 'LineWidth', 1.4);
plot(ax, a, ce, '--', 'Color', pal.orange, 'LineWidth', 1.4);
is = strncmp(X1.names, 'switch', 6); ic = strncmp(X1.names, 'censored', 8);
as = cellfun(@(s) sscanf(s, 'switch at %f'), X1.names(is)); ac = cellfun(@(s) sscanf(s, 'censored below %f'), X1.names(ic));
plot(ax, as, X1.mc(is), 'o', 'Color', pal.blue, 'MarkerFaceColor', 'w', 'MarkerSize', 5.5, 'LineWidth', 1.0);
plot(ax, ac, X1.mc(ic), 's', 'Color', pal.orange, 'MarkerFaceColor', 'w', 'MarkerSize', 5.5, 'LineWidth', 1.0);
for k = 1:numel(X1.K)
    plot(ax, [-3 3], [1 1] * X1.lloyd(k), ':', 'Color', pal.muted, 'LineWidth', 0.8);
    text(3.05, X1.lloyd(k), sprintf('K = %d', X1.K(k)), 'Parent', ax, 'FontName', fontName(), 'FontSize', fs(8), 'VerticalAlignment', 'middle');
end
set(ax, 'XLim', [-3 3], 'XTick', -3:1:3, 'YLim', [0 1], 'YTick', 0:0.2:1);
finishAxes(ax, 'Standardised threshold a', 'Share kept, \Psi', false); ttl(ax, 'Switch, censoring, best K classes'); panelLabel(ax, 'a', 1.3);
say(lg, '%s: (a) Lloyd %s, Monte Carlo %s\n', nm, mat2str(X1.lloyd, 6), mat2str(X1.mc, 4));
% (b)
ax = newAxes(fig, [9.35, 1.35, 6.45, 3.75]); ns = numel(X2.names);
ty = {'exact', 'laboratory', 'classes 1999', 'switch 250 mg/L'}; tcol = {pal.ink, pal.blue, pal.aqua, pal.orange}; tmk = 'o^sd';
plot(ax, [0.4 ns + 0.6], [1 1] * sqrt(X2.var_g), '-', 'Color', pal.muted, 'LineWidth', 0.8);
for t = 1:4
    j = find(strcmp(X2.types, ty{t}));
    plot(ax, (1:ns) + 0.12 * (t - 2.5), sqrt(X2.EV(:, j)), tmk(t), 'Color', tcol{t}, 'MarkerFaceColor', ifelse(t == 1, tcol{t}, 'w'), 'MarkerSize', 4.5, 'LineWidth', 1.0);
end
for b = [5.5 10.5 15.5], plot(ax, [b b], [1.7 2.7], ':', 'Color', pal.refGray, 'LineWidth', 0.6); end
lab = cellfun(@(s) regexprep(s, '^M\d-', ''), X2.names, 'UniformOutput', false);
set(ax, 'XLim', [0.4 ns + 0.6], 'XTick', 1:ns, 'XTickLabel', lab, 'YLim', [1.7 2.7], 'YTick', 1.8:0.2:2.6);
finishAxes(ax, 'Port depth (m) of wells 1, 2, 3; S supply', 'Posterior sd of the goal (m)', false); ttl(ax, 'Depth at the supply well in six months'); panelLabel(ax, 'b', 1.3);
say(lg, '%s: (b) prior sd %.4f; S: %s\n', nm, sqrt(X2.var_g), mat2str(sqrt(X2.EV(end, :)), 4));
items = {legendItem('line', 'Switch', pal.blue, '-', 1.4), legendItem('line', 'Censored below a', pal.orange, '--', 1.4), ...
         legendItem('marker', 'Exact reading', pal.ink, 'o', 4.5), legendItem('marker', 'Laboratory', pal.blue, '^', 4.5), ...
         legendItem('marker', 'Class of 1999', pal.aqua, 's', 4.5), legendItem('marker', 'Switch 250 mg/L', pal.orange, 'd', 4.5)};
drawLegendAuto(fig, 1.2, 6.0, items, 2);
saveFigure(fig, out, nm, lg);
end

function figDrop(R, out, nm, lg)
% Proposition 2: (a) mean error given censoring; (b) coverage.
S = load(fullfile(R.out, 'drop.mat')); E = S.R; pal = palette(); X1 = E.X1;
col = {pal.ink, pal.blue, pal.orange, pal.aqua}; mk = 'osd^'; sty = {'-', '-', '--', '-.'};
fig = newFigure(16, 6.5);
sg = 2.5; s = R.P.s; su = sqrt(sg^2 + s^2); r2 = sg^2 / su^2; pc = linspace(0.02, 0.98, 200); a = norminv_(1 - pc); lam = normpdf_(a) ./ (1 - normcdf_(a));
bf = {0 * pc, -(sg^2 / su) * lam, -r2 * su * (lam - a), []};
ax = newAxes(fig, [1.45, 1.35, 6.0, 3.75]);
for m = 1:4
    if ~isempty(bf{m}), plot(ax, 100 * pc, bf{m}, sty{m}, 'Color', col{m}, 'LineWidth', 1.3); end
    plot(ax, 100 * X1.pc, X1.bias(:, m), mk(m), 'Color', col{m}, 'MarkerFaceColor', 'w', 'MarkerSize', 5.5, 'LineWidth', 1.0);
end
set(ax, 'XLim', [0 100], 'XTick', 0:20:100, 'YLim', [-5 0.5], 'YTick', -5:1:0);
finishAxes(ax, 'Censored samples (%)', 'Mean error (m)', false); ttl(ax, 'Bias given censoring'); panelLabel(ax, 'a', 1.3);
ax = newAxes(fig, [9.6, 1.35, 6.0, 3.75]);
plot(ax, [0 100], [0.9 0.9], ':', 'Color', pal.ink, 'LineWidth', 0.9);
for m = 1:4
    plot(ax, 100 * X1.pc, X1.cover(:, m), ['-' mk(m)], 'Color', col{m}, 'MarkerFaceColor', 'w', 'MarkerSize', 5.5, 'LineWidth', 1.2);
end
set(ax, 'XLim', [0 100], 'XTick', 0:20:100, 'YLim', [0 1], 'YTick', 0:0.2:1);
finishAxes(ax, 'Censored samples (%)', 'Coverage of 90% intervals', false); ttl(ax, 'Coverage'); panelLabel(ax, 'b', 1.3);
say(lg, '%s: bias %s, formula %s, coverage %s\n', nm, mat2str(X1.bias, 3), mat2str(X1.bias_formula, 3), mat2str(X1.cover, 3));
items = {legendItem('marker', 'Exact', pal.ink, 'o', 5), legendItem('marker', 'Dropped', pal.blue, 's', 5), ...
         legendItem('marker', 'Clipped', pal.orange, 'd', 5), legendItem('marker', 'Substituted', pal.aqua, '^', 5), ...
         legendItem('line', 'Proposition 2', pal.ink, '-', 1.3)};
drawLegendAuto(fig, 1.2, 5.85, items, 1);
saveFigure(fig, out, nm, lg);
end

function figEvidence(R, out, nm, lg)
% Theorem 4 and Proposition 3: (a) posterior of the width; (b) Bayes factors of two screens.
S = load(fullfile(R.out, 'evidence.mat')); E = S.R; pal = palette(); X1 = E.X1; X3 = E.X3;
fig = newFigure(16, 6.8); col = {pal.orange, pal.blue, pal.ink}; sty = {'--', '-', '-'};
ax = newAxes(fig, [1.45, 1.35, 6.0, 3.75]);
for d = 1:3
    pw = sum(X1.post(:, :, d), 2); dl = log(X1.wg(2) / X1.wg(1));
    plot(ax, X1.wg, pw / dl, sty{d}, 'Color', col{d}, 'LineWidth', 1.3 + 0.2 * (d == 3));
    say(lg, '%s: (a) %s: posterior mass at w = 4: %.3f\n', nm, X1.names{d}, pw(abs(X1.wg - 4) < 1e-9));
end
plot(ax, [4 4], [1e-3 100], ':', 'Color', pal.muted, 'LineWidth', 0.8);
set(ax, 'XScale', 'log', 'YScale', 'log', 'XLim', [0.5 32], 'XTick', [0.5 1 2 4 8 16 32], 'YLim', [1e-3 100], 'YTick', [0.001 0.01 0.1 1 10 100]);
finishAxes(ax, 'Width w (m)', 'Posterior density of log w', false); ttl(ax, 'One twin, true w = 4 m'); panelLabel(ax, 'a', 1.3);
ax = newAxes(fig, [9.6, 1.35, 6.0, 3.75]); ed = -60:5:60;
c1 = histc(X3.logBF(:, 1), ed); c2 = histc(X3.logBF(:, 2), ed);
stairs(ax, ed, c1, '-', 'Color', pal.blue, 'LineWidth', 1.3);
stairs(ax, ed, c2, '--', 'Color', pal.orange, 'LineWidth', 1.3);
plot(ax, [0 0], [0 80], ':', 'Color', pal.ink, 'LineWidth', 0.9);
set(ax, 'XLim', [-60 60], 'XTick', -60:20:60, 'YLim', [0 80], 'YTick', 0:20:80);
finishAxes(ax, ['log Bayes factor, 10' endash() '30 m against 30' endash() '50 m'], 'Twins', false); ttl(ax, 'A lost screen'); panelLabel(ax, 'b', 1.3);
say(lg, '%s: (b) correct %s, median logBF %s\n', nm, mat2str(X3.correct, 3), mat2str(median(X3.logBF), 3));
items = {legendItem('line', 'One depth', pal.orange, '--', 1.3), legendItem('line', 'Two depths', pal.blue, '-', 1.3), ...
         legendItem('line', 'Five depths', pal.ink, '-', 1.5)};
drawLegendAuto(fig, 1.2, 5.85, items, 2);
items = {legendItem('line', ['True screen 10' endash() '30 m'], pal.blue, '-', 1.3), ...
         legendItem('line', ['True screen 30' endash() '50 m'], pal.orange, '--', 1.3)};
drawLegendAuto(fig, 9.4, 5.85, items, 2);
saveFigure(fig, out, nm, lg);
end

function figFilter(R, out, nm, lg)
% Theorem 5 and Lemma 3: (a) influence of an event against its age; (b, c) folding older events.
S = load(fullfile(R.out, 'filter.mat')); E = S.R; pal = palette(); X2 = E.X2; X3 = E.X3;
fig = newFigure(16, 6.9);
ax = newAxes(fig, [1.35, 1.35, 3.9, 3.75]); age = X2.age;
ok = X2.med > 0; okq = X2.q90 > 0;
plot(ax, age(ok), X2.med(ok), '-o', 'Color', pal.blue, 'MarkerFaceColor', pal.blue, 'MarkerSize', 4.5, 'LineWidth', 1.2);
plot(ax, age(okq), X2.q90(okq), '--s', 'Color', pal.blue, 'MarkerFaceColor', 'w', 'MarkerSize', 4.5, 'LineWidth', 1.2);
a0 = X2.q90(2);
plot(ax, age, a0 * X2.rate .^ (age - 1), '-', 'Color', pal.orange, 'LineWidth', 1.0);
plot(ax, age, a0 * X2.rate_tz .^ (age - 1), ':', 'Color', pal.ink, 'LineWidth', 1.0);
set(ax, 'YScale', 'log', 'XLim', [0 11], 'XTick', 0:2:10, 'YLim', [1e-6 0.1], 'YTick', [1e-6 1e-4 1e-2]);
finishAxes(ax, 'Age of the event (campaigns)', 'Influence (m)', false); ttl(ax, 'Old events fade'); panelLabel(ax, 'a', 1.2);
say(lg, '%s: (a) median %s, q90 %s, rate %.3f, dynamics %.3f\n', nm, mat2str(X2.med, 3), mat2str(X2.q90, 3), X2.rate, X2.rate_tz);
L = X3.L; xs = 1:numel(L);
ax = newAxes(fig, [6.8, 1.35, 3.55, 3.75]);
plot(ax, xs, median(X3.dmean), '-o', 'Color', pal.blue, 'MarkerFaceColor', pal.blue, 'MarkerSize', 4.5, 'LineWidth', 1.2);
plot(ax, xs, max(X3.dmean), '--s', 'Color', pal.blue, 'MarkerFaceColor', 'w', 'MarkerSize', 4.5, 'LineWidth', 1.2);
set(ax, 'YScale', 'log', 'XLim', [0.6 numel(L) + 0.4], 'XTick', xs, 'XTickLabel', arrayfun(@num2str, L, 'UniformOutput', false), 'YLim', [1e-3 0.2], 'YTick', [0.001 0.01 0.1]);
finishAxes(ax, 'Folded after L campaigns', 'Change of the mean (m)', false); ttl(ax, 'Mean depth'); panelLabel(ax, 'b', 1.2);
ax = newAxes(fig, [12.2, 1.35, 3.55, 3.75]);
plot(ax, xs, median(X3.dP), '-o', 'Color', pal.orange, 'MarkerFaceColor', pal.orange, 'MarkerSize', 4.5, 'LineWidth', 1.2);
plot(ax, xs, max(X3.dP), '--s', 'Color', pal.orange, 'MarkerFaceColor', 'w', 'MarkerSize', 4.5, 'LineWidth', 1.2);
set(ax, 'YScale', 'log', 'XLim', [0.6 numel(L) + 0.4], 'XTick', xs, 'XTickLabel', arrayfun(@num2str, L, 'UniformOutput', false), 'YLim', [1e-5 0.1], 'YTick', [1e-5 1e-4 1e-3 0.01 0.1]);
finishAxes(ax, 'Folded after L campaigns', 'Change of Pr(alarm)', false); ttl(ax, 'Probability of the alarm'); panelLabel(ax, 'c', 1.2);
say(lg, '%s: (b) dmean median %s max %s; (c) dP median %s max %s\n', nm, mat2str(median(X3.dmean), 3), mat2str(max(X3.dmean), 3), ...
    mat2str(median(X3.dP), 3), mat2str(max(X3.dP), 3));
items = {legendItem('line', 'Median', pal.ink, '-', 1.2), legendItem('line', '90th percentile (a), largest (b, c)', pal.ink, '--', 1.2), ...
         legendItem('line', 'Fitted geometric decay', pal.orange, '-', 1.0), legendItem('line', 'Dynamics alone', pal.ink, ':', 1.0)};
drawLegendAuto(fig, 1.0, 5.95, items, 2);
saveFigure(fig, out, nm, lg);
end

function figCompare(R, out, nm, lg)
% Experiment E8: rmse, coverage and Brier score by campaign for the five methods.
S = load(fullfile(R.out, 'compare.mat')); X = S.R.X; pal = palette();
col = {pal.ink, pal.aqua, pal.blue, pal.orange, pal.purple}; mk = 'o^sdv'; sty = {'-', '--', '-', '-.', ':'};
fig = newFigure(16, 6.6); nc = size(X.rmse_c, 2); c = 1:nc;
fld = {'rmse_c', 'cover_c', 'brier_c'}; yl = {'RMSE of the depth (m)', 'Coverage of 90% intervals', 'Brier score'};
tt = {'Error', 'Coverage', 'Exceedance forecast'}; xpos = [1.35, 6.6, 11.85];
lims = {[0 2], [0.5 1], []};
for p = 1:3
    ax = newAxes(fig, [xpos(p), 1.35, 3.9, 3.75]); Y = X.(fld{p});
    if p == 2, plot(ax, [0.5 nc + 0.5], [0.9 0.9], ':', 'Color', pal.muted, 'LineWidth', 0.8); end
    for m = 1:numel(X.names)
        plot(ax, c, Y(m, :), [sty{m} mk(m)], 'Color', col{m}, 'MarkerFaceColor', ifelse(m == 1, col{m}, 'w'), 'MarkerSize', 4, 'LineWidth', 1.1);
    end
    if isempty(lims{p}), yb = [0, ceil(max(Y(:)) * 100 + 0.5) / 100]; else, yb = lims{p}; end
    set(ax, 'XLim', [0.5 nc + 0.5], 'XTick', 2:2:nc, 'YLim', yb);
    finishAxes(ax, 'Campaign', yl{p}, false); ttl(ax, tt{p}); panelLabel(ax, char('a' + p - 1), 1.2);
    say(lg, '%s: (%s) %s by method: %s\n', nm, char('a' + p - 1), fld{p}, mat2str(mean(Y, 2)', 4));
end
items = cell(1, numel(X.names));
for m = 1:numel(X.names)
    lab = X.names{m}; lab(1) = upper(lab(1));
    items{m} = lm(legendItem('linemarker', lab, col{m}, sty{m}, 1.1), mk(m), ifelse(m == 1, col{m}, 'w'));
end
drawLegendAuto(fig, 1.0, 5.95, items, 1);
saveFigure(fig, out, nm, lg);
end

% ---------------------------------------------------------------------------------------------------- normal law
function p = normcdf_(x)
p = 0.5 * erfc(-x / sqrt(2));
end

function p = normpdf_(x)
p = exp(-0.5 * x.^2) / sqrt(2 * pi);
end

function x = norminv_(p)
x = -sqrt(2) * erfcinv(2 * p);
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
