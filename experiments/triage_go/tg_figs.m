function tg_figs(which)
%TG_FIGS  Figures of the TRIAGE-GO article from the result files of the synthetic experiments (out/*.mat).
%   1 what storms and droughts write into the heads (Proposition 1)   2 alarms (Theorem 1, Corollary 2)
%   3 extremes against faults (Theorem 2, Corollary 3)               4 witnesses (Theorem 3, Corollary 4)
%   5 the stormy year (experiment E6)                                 6 the cost of a wrong triage (Theorem 5)
%   7 several faulty sensors (Theorem 4, Corollary 5)                 8 a wrong normal model (Proposition 3)
%   Figures above 8 are those of the field site; they are drawn by res_fk/tg_figs_fk.m, which is not part
%   of the repository, with the helpers of this file.
%   GNU Octave without a display: xvfb-run -a octave --no-gui --eval "tg_figs"
%
%   Artwork: 190 mm wide (double column), Arial 10 pt (axis titles 11 pt, panel labels 12 pt bold), lines of
%   at least 0.5 pt, colours of Okabe and Ito doubled by line style or marker. Written to figs/ as PDF
%   (vector), PNG at 600 dpi (figs/hires) and PNG at 300 dpi. Positions are in design units: the canvas is
%   16 units wide and one unit is 190/16 mm. Every number drawn is printed to figs/log_figs.txt.
nPub = 8;
here = tg_setup(); out = fullfile(here, 'figs'); if ~exist(fullfile(out, 'hires'), 'dir'), mkdir(fullfile(out, 'hires')); end
addpath(fullfile(here, 'res_fk'));
hasFk = exist('tg_figs_fk', 'file') == 2;
if nargin < 1, which = 1:nPub; if hasFk, which = 1:nPub + tg_figs_fk(); end, end
if exist('OCTAVE_VERSION', 'builtin') ~= 0
    warning('off', 'Octave:print:figure-too-large');
    if any(strcmp(available_graphics_toolkits(), 'qt')), graphics_toolkit('qt'); end
end
lg = fopen(fullfile(out, 'log_figs.txt'), ifelse(nargin < 1, 'w', 'a'));
lgFk = -1;                                                  % numbers of the field figures stay with the field files
if hasFk, lgFk = fopen(fullfile(here, 'res_fk', 'log_figs_fk.txt'), ifelse(nargin < 1, 'w', 'a')); end
R.out = fullfile(here, 'out'); R.P = tg_par(); R.here = here;
figs = {'tg_fig1_kernels', @figKernels; 'tg_fig2_alarm', @figAlarm; 'tg_fig3_isolate', @figIsolate; ...
        'tg_fig4_witness', @figWitness; 'tg_fig5_year', @figYear; 'tg_fig6_cost', @figCost; ...
        'tg_fig7_tolerance', @figTolerance; 'tg_fig8_misspec', @figMisspec};
for k = which(:)'
    try
        if k <= nPub
            figs{k, 2}(R, out, figs{k, 1}, lg);
        elseif hasFk
            tg_figs_fk(k - nPub, R, out, lgFk, helpers());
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
function figKernels(R, out, nm, lg)
% Proposition 1: (a) the half-space kernel at three distances and its peak; (b) a surge pulse against the
% peak and energy bounds; (c) a clay cover never adds energy; (d) the drought against the closed form.
S = load(fullfile(R.out, 'kernels.mat')); K = S.R; pal = palette(); P = R.P;
Dd = K.D / 365.25; col = {pal.blue, pal.orange, pal.aqua}; mk = 'osd';
fig = newFigure(16, 11.8);
% (a) kernel K(x, t) in 1/d
ax = newAxes(fig, [1.45, 6.75, 5.9, 3.85]); t = logspace(-2, 2, 400);
for s = 1:3
    x = K.xs(s); Kx = x ./ (2 * sqrt(pi * Dd * t.^3)) .* exp(-x^2 ./ (4 * Dd * t));
    plot(ax, t, Kx, '-', 'Color', col{s}, 'LineWidth', 1.3);
    ts = x^2 / (6 * Dd); pk = K.kappa * Dd / x^2;
    plot(ax, ts, pk, mk(s), 'Color', col{s}, 'MarkerFaceColor', 'w', 'MarkerSize', 5.5, 'LineWidth', 1.0);
    say(lg, '%s: (a) x = %.1f m: t* = %.3f d, peak vartheta D/x^2 = %.4g 1/d\n', nm, x, ts, pk);
end
set(ax, 'XScale', 'log', 'YScale', 'log', 'XLim', [0.01 100], 'XTick', [0.01 0.1 1 10 100], 'YLim', [1e-3 1], 'YTick', [1e-3 1e-2 0.1 1]);
finishAxes(ax, 'Time after a unit pulse of the sea (d)', 'K(x, t) (1/d)', false); ttl(ax, 'Half-space kernel and its peak'); panelLabel(ax, 'a', 1.3);
% (b) a surge pulse: peak and energy against their bounds
ax = newAxes(fig, [9.6, 6.75, 5.9, 3.85]); K1 = K.K1; taus = unique([K1.tau_d]);
for s = 1:3
    rp = zeros(1, numel(taus)); re = rp;
    for q = 1:numel(taus)
        c = K1(q, s); if abs(c.x - K.xs(s)) > 1e-6 || abs(c.tau_d - taus(q)) > 1e-9, c = K1(s, q); end
        rp(q) = c.peak / c.peak_bound; re(q) = c.energy / c.energy_bound;
    end
    plot(ax, taus, rp, ['-' mk(s)], 'Color', col{s}, 'MarkerFaceColor', col{s}, 'MarkerSize', 4.5, 'LineWidth', 1.2);
    plot(ax, taus, re, ['--' mk(s)], 'Color', col{s}, 'MarkerFaceColor', 'w', 'MarkerSize', 4.5, 'LineWidth', 1.2);
    say(lg, '%s: (b) x = %.1f m: peak/bound %s, energy/bound %s for decay times %s d\n', nm, K.xs(s), mat2str(rp, 4), mat2str(re, 4), mat2str(taus));
end
plot(ax, [0.03 3], [1 1], ':', 'Color', pal.ink, 'LineWidth', 0.8);
set(ax, 'XScale', 'log', 'XLim', [0.03 3], 'XTick', [0.05 0.5 2], 'YLim', [0 1.08], 'YTick', 0:0.2:1);
finishAxes(ax, 'Decay time of the surge (d)', 'Ratio to the bound', false); ttl(ax, 'Surge: peak (solid), energy (dashed)'); panelLabel(ax, 'b', 1.3);
% (c) clay cover against the bare aquifer
ax = newAxes(fig, [1.45, 1.25, 5.9, 3.85]); K2 = K.K2;
plot(ax, K2.x, K2.energy_clay ./ K2.energy_bare, '-o', 'Color', pal.blue, 'MarkerFaceColor', pal.blue, 'MarkerSize', 4.5, 'LineWidth', 1.2);
plot(ax, K2.x, K2.peak_clay ./ K2.peak_bare, '--s', 'Color', pal.orange, 'MarkerFaceColor', 'w', 'MarkerSize', 4.5, 'LineWidth', 1.2);
plot(ax, [0 1400], [1 1], ':', 'Color', pal.ink, 'LineWidth', 0.8);
set(ax, 'XLim', [0 1400], 'XTick', 0:250:1250, 'YLim', [0.9 1.01], 'YTick', 0.9:0.02:1);
finishAxes(ax, 'Distance from the sea (m)', 'Clay cover / bare aquifer', false); ttl(ax, 'Response to a storm under the clay'); panelLabel(ax, 'c', 1.3);
say(lg, '%s: (c) energy ratio %s, peak ratio %s at x = %s m; max transfer ratio %s\n', nm, mat2str(K2.energy_clay ./ K2.energy_bare, 4), ...
    mat2str(K2.peak_clay ./ K2.peak_bare, 4), mat2str(K2.x), mat2str(K2.max_ratio, 4));
% (d) drought: numerical response to a unit recharge step against (1/S) int erf
ax = newAxes(fig, [9.6, 1.25, 5.9, 3.85]); K4 = K.K4; td = K4.t_d; tt = linspace(0, max(td), 200); Dy = K.D;
for s = 1:3
    hc = zeros(size(tt));
    for k = 2:numel(tt)
        u = linspace(0, tt(k) / 365.25, 801); hc(k) = trapz(u, erf(K.xs(s) ./ (2 * sqrt(Dy * max(u, 1e-12))))) / P.Sy;
    end
    plot(ax, tt, hc, '-', 'Color', col{s}, 'LineWidth', 1.3);
    plot(ax, td(2:2:end), K4.h(s, 2:2:end), mk(s), 'Color', col{s}, 'MarkerFaceColor', 'w', 'MarkerSize', 4.5, 'LineWidth', 0.9);
end
plot(ax, td, K4.far, '--', 'Color', pal.ink, 'LineWidth', 1.0);
set(ax, 'XLim', [0 400], 'XTick', 0:100:400, 'YLim', [0 11], 'YTick', 0:2:10);
finishAxes(ax, 'Days after a recharge step of 1 m/yr', 'Head (m)', false); ttl(ax, 'Drought: model (markers), closed form'); panelLabel(ax, 'd', 1.3);
say(lg, '%s: (d) relative error of the model against the closed form %s\n', nm, mat2str(K4.err, 3));
items = {legendItem('line', sprintf('x = %.0f m', K.xs(1)), pal.blue, '-', 1.3), legendItem('line', sprintf('x = %.0f m', K.xs(2)), pal.orange, '-', 1.3), ...
         legendItem('line', sprintf('x = %.0f m', K.xs(3)), pal.aqua, '-', 1.3), legendItem('line', 'Closed basin, t/S', pal.ink, '--', 1.0)};
drawLegendAuto(fig, 1.2, 11.15, items, 1);
saveFigure(fig, out, nm, lg);
end

function figAlarm(R, out, nm, lg)
% Theorem 1 and Corollary 2: (a) the daily NIS under a storm, twins against theory; (b) power of the alarms
% against the amplitude of a storm; (c) information of an offset and a drift against the white ceilings;
% (d) days to detect against the square and cube-root laws.
S = load(fullfile(R.out, 'detect.mat')); D = S.R; pal = palette();
fig = newFigure(16, 11.8);
% (a)
ax = newAxes(fig, [1.45, 6.75, 5.9, 3.85]); mu = D.D1.surge_mean_mc; th = D.D1.surge_mean_th; n = numel(mu); m = 4;
plot(ax, [1 n], [m m], ':', 'Color', pal.ink, 'LineWidth', 0.8);
plot(ax, 1:n, th, '-', 'Color', pal.blue, 'LineWidth', 1.3);
plot(ax, 1:2:n, mu(1:2:n), 'o', 'Color', pal.orange, 'MarkerFaceColor', 'w', 'MarkerSize', 4.5, 'LineWidth', 0.9);
set(ax, 'XLim', [0 n], 'XTick', 0:10:60, 'YLim', [0 16], 'YTick', 0:4:16);
finishAxes(ax, 'Day of the window (storm on day 11)', 'Mean NIS', false); ttl(ax, 'Storm of 0.5 m: twins and theory'); panelLabel(ax, 'a', 1.3);
say(lg, '%s: (a) peak mean NIS %.2f (theory %.2f), largest standardized gap %.2f\n', nm, max(mu), max(th), D.D1.surge_z);
% (b)
ax = newAxes(fig, [9.6, 6.75, 5.9, 3.85]); C = D.D2curve; a = C.amp;
plot(ax, a, C.match, '-', 'Color', pal.ink, 'LineWidth', 1.3);
plot(ax, a, C.scan_type, '-o', 'Color', pal.blue, 'MarkerFaceColor', pal.blue, 'MarkerSize', 4, 'LineWidth', 1.2);
plot(ax, a, C.scan_all, '--s', 'Color', pal.aqua, 'MarkerFaceColor', 'w', 'MarkerSize', 4.5, 'LineWidth', 1.2);
plot(ax, a, C.window, '-.', 'Color', pal.purple, 'LineWidth', 1.3);
plot(ax, a, C.daily, ':', 'Color', pal.orange, 'LineWidth', 1.6);
set(ax, 'XScale', 'log', 'XLim', [0.02 1], 'XTick', [0.02 0.05 0.1 0.2 0.5 1], 'YLim', [0 1.02], 'YTick', 0:0.2:1);
finishAxes(ax, 'Amplitude of the storm (m)', 'Power at 1 % false alarms', false); ttl(ax, 'Alarms against a storm'); panelLabel(ax, 'b', 1.3);
say(lg, '%s: (b) amplitudes %s: matched %s, own scan %s, dictionary scan %s, window NIS %s, daily NIS %s\n', nm, mat2str(a), ...
    mat2str(C.match, 3), mat2str(C.scan_type, 3), mat2str(C.scan_all, 3), mat2str(C.window, 3), mat2str(C.daily, 3));
items = {legendItem('line', 'Matched', pal.ink, '-', 1.3), lm(legendItem('linemarker', 'Scan, own type', pal.blue, '-', 1.2), 'o', pal.blue), ...
         lm(legendItem('linemarker', 'Scan, dictionary', pal.aqua, '--', 1.2), 's', 'w'), legendItem('line', 'Window NIS', pal.purple, '-.', 1.3), ...
         legendItem('line', 'Daily NIS', pal.orange, ':', 1.6)};
drawLegend(fig, [9.75, 8.65, 3.4, 1.9], items, 5, 3.4);
% (c)
ax = newAxes(fig, [1.45, 1.25, 5.9, 3.85]); nn = D.D3.n;
plot(ax, nn, D.D3.q(1, :), '-', 'Color', pal.blue, 'LineWidth', 1.4);
plot(ax, nn, D.D3.q_white(1, :), '--', 'Color', pal.blue, 'LineWidth', 1.0);
plot(ax, nn, D.D3.q(2, :), '-', 'Color', pal.orange, 'LineWidth', 1.4);
plot(ax, nn, D.D3.q_white(2, :), '--', 'Color', pal.orange, 'LineWidth', 1.0);
set(ax, 'XScale', 'log', 'YScale', 'log', 'XLim', [1 365], 'XTick', [1 10 100 365], 'YLim', [1e-2 1e7], 'YTick', [1e-2 1 1e2 1e4 1e6]);
finishAxes(ax, 'Days n after the onset', 'q(n) per unit amplitude', false); ttl(ax, 'Offset (blue), drift (vermillion)'); panelLabel(ax, 'c', 1.3);
text(ax, 2, 3e5, 'white ceilings dashed', 'FontName', fontName(), 'FontSize', fs(8), 'Color', pal.ink2);
say(lg, '%s: (c) log-log slopes after 30 days: offset %.3f, drift %.3f\n', nm, D.D3.slopes);
% (d)
ax = newAxes(fig, [9.6, 1.25, 5.9, 3.85]); Of = D.D3.offset; Dr = D.D3.drift;
plot(ax, [1 300], [1 300], ':', 'Color', pal.ink, 'LineWidth', 0.8);
plot(ax, [Of.n_white], [Of.n_model], 'o', 'Color', pal.blue, 'MarkerFaceColor', pal.blue, 'MarkerSize', 5.5);
plot(ax, [Dr.n_white], [Dr.n_model], 's', 'Color', pal.orange, 'MarkerFaceColor', 'w', 'MarkerSize', 5.5, 'LineWidth', 1.0);
lt = {'FontName', fontName(), 'FontSize', fs(8)};
[~, k1] = max([Of.n_model]); [~, k2] = min([Of.n_model]);
text(ax, Of(k1).n_white / 1.15, Of(k1).n_model, sprintf('%g m', Of(k1).b), lt{:}, 'Color', pal.blue, 'HorizontalAlignment', 'right', 'VerticalAlignment', 'middle');
text(ax, Of(k2).n_white * 1.15, Of(k2).n_model, sprintf('%g m', Of(k2).b), lt{:}, 'Color', pal.blue, 'HorizontalAlignment', 'left', 'VerticalAlignment', 'top');
[~, k1] = max([Dr.n_model]); [~, k2] = min([Dr.n_model]);
text(ax, Dr(k1).n_white, Dr(k1).n_model * 1.25, sprintf('%g m/yr', Dr(k1).b), lt{:}, 'Color', pal.orange, 'HorizontalAlignment', 'center', 'VerticalAlignment', 'bottom');
text(ax, Dr(k2).n_white * 1.15, Dr(k2).n_model / 1.1, sprintf('%g m/yr', Dr(k2).b), lt{:}, 'Color', pal.orange, 'HorizontalAlignment', 'left', 'VerticalAlignment', 'top');
set(ax, 'XScale', 'log', 'YScale', 'log', 'XLim', [2 300], 'XTick', [3 10 30 100 300], 'YLim', [2 300], 'YTick', [3 10 30 100 300]);
finishAxes(ax, 'Days by the white-noise law', 'Days in the model', false); ttl(ax, 'Square law (offset), cube-root law (drift)'); panelLabel(ax, 'd', 1.3);
say(lg, '%s: (d) offsets %s: model %s, law %s; drifts %s: model %s, law %s\n', nm, mat2str([Of.b]), mat2str([Of.n_model]), mat2str([Of.n_white]), ...
    mat2str([Dr.b]), mat2str([Dr.n_model]), mat2str([Dr.n_white]));
saveFigure(fig, out, nm, lg);
end

function figIsolate(R, out, nm, lg)
% Theorem 2 and Corollary 3: (a) misclassification of a pair, formula against twins; (b) smallest angles
% between the classes; (c) a spike and an offset after n readings; (d) the whole dictionary.
S = load(fullfile(R.out, 'isolate.mat')); I = S.R; pal = palette();
fig = newFigure(16, 13.3); deg = char([194 176]);
% (a)
ax = newAxes(fig, [1.45, 7.85, 5.9, 3.85]); I1 = I.I1; floorv = 2e-6;
plot(ax, [1e-13 1], [1e-13 1], ':', 'Color', pal.ink, 'LineWidth', 0.8);
for k = 1:numel(I1)
    if I1(k).P_mc > 0
        plot(ax, I1(k).P_formula * [1 1], max(floorv, I1(k).P_mc + [-2 2] * I1(k).se), '-', 'Color', pal.blue, 'LineWidth', 0.9);
        plot(ax, I1(k).P_formula, I1(k).P_mc, 'o', 'Color', pal.blue, 'MarkerFaceColor', pal.blue, 'MarkerSize', 4.5);
    else
        plot(ax, I1(k).P_formula, floorv, 'v', 'Color', pal.orange, 'MarkerFaceColor', 'w', 'MarkerSize', 5, 'LineWidth', 1.0);
    end
    say(lg, '%s: (a) %-8s as %-10s formula %.4g, twins %.4g (se %.2g)\n', nm, I1(k).true, I1(k).impostor, I1(k).P_formula, I1(k).P_mc, I1(k).se);
end
set(ax, 'XScale', 'log', 'YScale', 'log', 'XLim', [1e-13 1], 'XTick', [1e-12 1e-8 1e-4 1], 'YLim', [1e-6 1], 'YTick', [1e-6 1e-4 1e-2 1]);
finishAxes(ax, 'Misclassification, Theorem 2', 'Misclassification, twins', false); ttl(ax, 'Nine pairs (none in 200 000: triangles)'); panelLabel(ax, 'a', 1.3);
% (b) angle matrix with a vertical colour key
A = I.angle_deg; nc = size(A, 1); cl = I.angle_classes;
edges = [0 10 20 30 45 60 90.01]; cmap = flipud(sequential(pal, numel(edges) - 1));
ax = newAxes(fig, [10.45, 7.3, 5.0, 5.0]);
for i = 1:nc
    for j = 1:nc
        b = binIndex(A(i, j), edges); if isnan(b), b = numel(edges) - 1; end
        c = cmap(b, :); if i == j, c = [1 1 1]; end
        patch('Parent', ax, 'XData', j + [-0.5 0.5 0.5 -0.5], 'YData', i + [-0.5 -0.5 0.5 0.5], 'FaceColor', c, 'EdgeColor', [1 1 1], 'LineWidth', 0.4);
    end
end
short = regexprep(cl, 'offset P', 'o'); short = regexprep(short, 'drift P', 'd'); short = regexprep(short, 'spike P', 's');
short = regexprep(short, 'drought', 'D'); short = regexprep(short, 'surge', 'S'); short = regexprep(short, 'Ejump', 'E');
set(ax, 'XLim', [0.5 nc + 0.5], 'YLim', [0.5 nc + 0.5], 'YDir', 'reverse', 'XTick', 1:nc, 'YTick', 1:nc, 'XTickLabel', repmat({''}, 1, nc), 'YTickLabel', short, ...
    'XAxisLocation', 'top', 'TickLength', [0 0]);
finishAxes(ax, '', '', true);
for j = 1:nc, text(j, 0.3, short{j}, 'Parent', ax, 'FontName', fontName(), 'FontSize', fs(9), 'Rotation', 90, 'HorizontalAlignment', 'left', 'VerticalAlignment', 'middle', 'Clipping', 'off'); end
panelLabel(ax, 'b', 1.0);
ak = axes('Parent', fig, 'Units', 'centimeters', 'Position', [8.55, 7.85, 0.32, 3.85] * scl()); hold(ak, 'on'); nk = size(cmap, 1);
for k = 1:nk
    patch('Parent', ak, 'XData', [0 1 1 0], 'YData', [k - 1 k - 1 k k], 'FaceColor', cmap(k, :), 'EdgeColor', [0.6 0.6 0.6], 'LineWidth', 0.3);
end
for k = 2:nk
    text(-0.4, k - 1, sprintf('%g', round(edges(k))), 'Parent', ak, 'FontName', fontName(), 'FontSize', fs(8), 'HorizontalAlignment', 'right', 'VerticalAlignment', 'middle');
end
text(0.5, nk + 0.35, ['Angle (' deg ')'], 'Parent', ak, 'FontName', fontName(), 'FontSize', fs(8), 'HorizontalAlignment', 'center', 'VerticalAlignment', 'bottom', 'Clipping', 'off');
set(ak, 'XLim', [0 1], 'YLim', [0 nk], 'Visible', 'off');
[ii, jj] = find(triu(A, 1) < 15 & triu(A, 1) > 0);
for k = 1:numel(ii), say(lg, '%s: (b) small angle %s - %s %.2f deg\n', nm, cl{ii(k)}, cl{jj(k)}, A(ii(k), jj(k))); end
% (c) spike against offset
ax = newAxes(fig, [1.45, 1.75, 5.9, 4.4]); I3 = I.I3; col = {pal.blue, pal.orange, pal.aqua, pal.purple}; mk = 'osd^';
plot(ax, I3(1).n, I3(1).psi_white_deg, '--', 'Color', pal.ink, 'LineWidth', 1.1);
for s = 1:numel(I3)
    plot(ax, I3(s).n, I3(s).psi_deg, '-', 'Color', col{s}, 'LineWidth', 1.2);
    ii = [1 2 3 5 10 20 50]; ii = ii(ii <= numel(I3(s).n));
    plot(ax, I3(s).n(ii), I3(s).psi_deg(ii), mk(s), 'Color', col{s}, 'MarkerFaceColor', 'w', 'MarkerSize', 4.5, 'LineWidth', 0.9);
    say(lg, '%s: (c) P%d: angle after 1, 2, 3, 5, 10 readings %s deg; misclassification below 1%% after %d readings\n', nm, s, ...
        mat2str(I3(s).psi_deg([1 2 3 5 10]), 3), I3(s).n_1pc);
end
set(ax, 'XScale', 'log', 'XLim', [1 50], 'XTick', [1 2 5 10 20 50], 'YLim', [0 90], 'YTick', 0:15:90);
finishAxes(ax, 'Readings since the onset', ['Angle spike / offset (' deg ')'], false); ttl(ax, 'Piezometers 1 to 4; white noise dashed'); panelLabel(ax, 'c', 1.3);
% (d) dictionary
ax = newAxes(fig, [10.45, 1.75, 5.0, 4.4]); I2 = I.I2; nt = numel(I2); fl = 1e-4;
for t = 1:nt
    y = nt - t + 1;
    plot(ax, max(fl, I2(t).P_glr), y, 's', 'Color', pal.orange, 'MarkerFaceColor', 'w', 'MarkerSize', 4.5, 'LineWidth', 1.0);
    plot(ax, max(fl, I2(t).P_bayes), y, 'o', 'Color', pal.blue, 'MarkerFaceColor', pal.blue, 'MarkerSize', 4.5);
    if isfinite(I2(t).union) && I2(t).union > fl, plot(ax, min(1, I2(t).union), y, '|', 'Color', pal.ink, 'MarkerSize', 6, 'LineWidth', 1.2); end
    say(lg, '%s: (d) %-10s GLR %.4f Bayes %.4f union bound %.4g\n', nm, I2(t).true, I2(t).P_glr, I2(t).P_bayes, I2(t).union);
end
lab = regexprep({I2.true}, 'Ejump', 'abstraction step');
set(ax, 'XScale', 'log', 'XLim', [fl 1], 'XTick', [1e-4 1e-3 1e-2 0.1 1], 'YLim', [0.4 nt + 0.6], 'YTick', 1:nt, 'YTickLabel', fliplr(lab));
finishAxes(ax, 'Taken for another class', '', false); ttl(ax, 'Whole dictionary'); panelLabel(ax, 'd', 3.0);
items = {legendItem('marker', 'Largest posterior', pal.blue, 'o', 4.5, pal.blue), legendItem('marker', 'Largest likelihood ratio', pal.orange, 's', 4.5, pal.orange), ...
         legendItem('marker', 'Union bound', pal.ink, '|', 6, pal.ink)};
drawLegendAuto(fig, 4.2, 0.05, items, 1);
saveFigure(fig, out, nm, lg);
end

function figWitness(R, out, nm, lg)
% Theorem 3 and Corollary 4: (a) the share of the information that survives any fault of the suspect;
% (b) size of the naive and of the fault-proof test; (c) power against a storm hidden by a fault;
% (d) where a witness helps.
S = load(fullfile(R.out, 'witness.mat')); W = S.R; pal = palette(); P = R.P;
fig = newFigure(16, 11.9);
% (a)
ax = newAxes(fig, [1.45, 6.85, 5.9, 3.85]); W1 = W.W1; ne = size(W1, 1); ns = size(W1, 2); col = {pal.blue, pal.orange, pal.aqua};
bw = 0.24;
for e = 1:ne
    for i = 1:ns
        x = i + (e - 2) * bw * 1.05; v = W1(e, i).share;
        patch('Parent', ax, 'XData', x + bw / 2 * [-1 1 1 -1], 'YData', [1e-3 1e-3 v v], 'FaceColor', col{e}, 'EdgeColor', 'w', 'LineWidth', 0.6);
        say(lg, '%s: (a) %-7s suspect P%d share %.4f, |a| sqrt(I) %.2f -> %.2f\n', nm, W1(e, i).event, i, v, W1(e, i).z_full, W1(e, i).z_perp);
    end
end
set(ax, 'YScale', 'log', 'XLim', [0.5 ns + 0.5], 'XTick', 1:ns, 'XTickLabel', arrayfun(@(i) sprintf('P%d', i), 1:ns, 'UniformOutput', false), ...
    'YLim', [1e-2 1.05], 'YTick', [0.01 0.1 1]);
finishAxes(ax, 'Suspect piezometer', 'Share surviving its faults', false); ttl(ax, 'Information that survives a fault'); panelLabel(ax, 'a', 1.3);
items = {legendItem('patch', 'Storm', pal.blue, '-', 1, 'none'), legendItem('patch', 'Drought', pal.orange, '-', 1, 'none'), ...
         legendItem('patch', 'Abstraction step', pal.aqua, '-', 1, 'none')};
drawLegendAuto(fig, 1.6, 11.25, items, 1);
% (b)
ax = newAxes(fig, [9.6, 6.85, 5.9, 3.85]); Sz = W.W2.size; nf = numel(Sz);
for k = 1:nf
    patch('Parent', ax, 'XData', k - 0.2 + 0.17 * [-1 1 1 -1], 'YData', [0.01 0.01 Sz(k).naive Sz(k).naive], 'FaceColor', pal.orange, 'EdgeColor', 'w');
    patch('Parent', ax, 'XData', k + 0.2 + 0.17 * [-1 1 1 -1], 'YData', [0.01 0.01 Sz(k).proof Sz(k).proof], 'FaceColor', pal.blue, 'EdgeColor', 'w');
    say(lg, '%s: (b) fault %-6s size naive %.4f, fault-proof %.4f (se %.4f)\n', nm, Sz(k).fault, Sz(k).naive, Sz(k).proof, Sz(k).proof_se);
end
plot(ax, [0.4 nf + 0.6], [0.05 0.05], ':', 'Color', pal.ink, 'LineWidth', 0.9);
lab = cell(1, nf); two = struct('none', {{'no', 'fault'}}, 'mimic', {{'storm-', 'like'}}, 'walk', {{'random', 'walk'}});
for k = 1:nf, if isfield(two, Sz(k).fault), lab{k} = two.(Sz(k).fault); else, lab{k} = {Sz(k).fault}; end, end
set(ax, 'YScale', 'log', 'XLim', [0.4 nf + 0.6], 'XTick', 1:nf, 'XTickLabel', repmat({''}, 1, nf), 'YLim', [0.01 1.05], 'YTick', [0.01 0.05 0.2 1]);
finishAxes(ax, '', 'False alarms', false);
for k = 1:nf, text(k, 0.0082, lab{k}, 'Parent', ax, 'FontName', fontName(), 'FontSize', fs(9), 'HorizontalAlignment', 'center', 'VerticalAlignment', 'top', 'Clipping', 'off'); end
text(nf / 2 + 0.5, 0.0033, 'Fault of piezometer 1', 'Parent', ax, 'FontName', fontName(), 'FontSize', fs(10), 'HorizontalAlignment', 'center', 'VerticalAlignment', 'top', 'Clipping', 'off'); ttl(ax, 'Naive (vermillion) and fault-proof (blue) tests'); panelLabel(ax, 'b', 1.3);
% (c)
ax = newAxes(fig, [1.45, 1.25, 5.9, 3.85]); Pw = W.W2.power; a = [Pw.amp];
plot(ax, a, [Pw.theory], '-', 'Color', pal.blue, 'LineWidth', 1.3);
plot(ax, a, [Pw.mc], 'o', 'Color', pal.blue, 'MarkerFaceColor', 'w', 'MarkerSize', 5, 'LineWidth', 1.0);
plot(ax, a, [Pw.bound], '--', 'Color', pal.ink, 'LineWidth', 1.1);
plot(ax, a, [Pw.naive], '-s', 'Color', pal.orange, 'MarkerFaceColor', pal.orange, 'MarkerSize', 4, 'LineWidth', 1.1);
set(ax, 'XLim', [0 max(a) * 1.05], 'XTick', 0:1:max(a), 'YLim', [0 1.02], 'YTick', 0:0.2:1);
finishAxes(ax, 'Storm hidden by a fault of P1 (m)', 'Power at 5 %', false); ttl(ax, 'Fault-proof test against its bound'); panelLabel(ax, 'c', 1.3);
for k = 1:numel(Pw), say(lg, '%s: (c) storm %.2f m: twins %.4f, theory %.4f, bound %.4f, naive %.4f\n', nm, Pw(k).amp, Pw(k).mc, Pw(k).theory, Pw(k).bound, Pw(k).naive); end
items = {lm(legendItem('linemarker', 'Fault-proof: twins, law', pal.blue, '-', 1.3), 'o', 'w'), legendItem('line', 'Bound of any test', pal.ink, '--', 1.1), ...
         lm(legendItem('linemarker', 'Naive matched test', pal.orange, '-', 1.1), 's', pal.orange)};
drawLegend(fig, [3.45, 1.55, 3.9, 1.2], items, 3, 3.9);
% (d)
ax = newAxes(fig, [9.6, 1.25, 5.9, 3.85]); W4 = W.W4; col = {pal.blue, pal.aqua}; mk = 'os';
for c = 1:numel(W4)
    z = W4(c).amp * sqrt(W4(c).I_perp); x = W4(c).x / 1000;
    plot(ax, x, z, ['-' mk(c)], 'Color', col{c}, 'MarkerFaceColor', 'w', 'MarkerSize', 3.5, 'LineWidth', 1.2);
    plot(ax, [0 3], W4(c).amp * sqrt(W4(c).I_base) * [1 1], ':', 'Color', col{c}, 'LineWidth', 1.0);
    zg = W4(c).amp * sqrt(W4(c).I_gauge);
    plot(ax, 3.08, min(zg, 99), '>', 'Color', col{c}, 'MarkerFaceColor', col{c}, 'MarkerSize', 5.5, 'Clipping', 'off');
    [zm, im] = max(z);
    say(lg, '%s: (d) %s, suspect P%d: base %.3f, gauge %.3f, best added piezometer at %.0f m: %.3f\n', nm, W4(c).event, W4(c).suspect, ...
        W4(c).amp * sqrt(W4(c).I_base), zg, W4(c).x(im), zm);
end
plot(ax, P.xobs / 1000, 0.35 * ones(1, 4), '^', 'Color', pal.ink, 'MarkerFaceColor', pal.ink, 'MarkerSize', 4.5);
plot(ax, [0 3], mg_ninv(0.95) * [1 1], '--', 'Color', pal.muted, 'LineWidth', 0.8);
set(ax, 'YScale', 'log', 'XLim', [0 3], 'XTick', 0:0.5:3, 'YLim', [0.3 100], 'YTick', [0.3 1 3 10 30 100]);
finishAxes(ax, 'Added piezometer (km from the sea)', '|a| I_\perp^{1/2}', false); ttl(ax, 'Storm, P1 suspect; step, P2 suspect'); panelLabel(ax, 'd', 1.3);
text(ax, 2.95, 70, 'gauge', 'FontName', fontName(), 'FontSize', fs(8), 'HorizontalAlignment', 'right', 'Color', pal.ink2);
saveFigure(fig, out, nm, lg);
end

function figYear(R, out, nm, lg)
% Experiment E6: (a, b) the abstraction through one stormy year, piezometers alone and the design network;
% (c) coverage of the 90 % intervals of the abstraction; (d) its root mean square error, by filter and network.
nets = {'piezo', 'gauge', 'design'}; Y = cell(1, 3);
for k = 1:3, S = load(fullfile(R.out, ['year_', nets{k}, '.mat'])); Y{k} = S.R; end
pal = palette(); fcol = {pal.muted, pal.purple, pal.orange, pal.blue}; fsty = {':', '-.', '--', '-'};
fig = newFigure(16, 12.0);
for p = 1:2
    E = Y{ifelse(p == 1, 1, 3)}.example; ax = newAxes(fig, [1.45 + (p - 1) * 8.15, 6.6, 6.0, 3.85]); d = 1:size(E.truth, 2);
    m = E.triage.mean(4, :); s = sqrt(E.triage.var(4, :)) * 1.6449;
    patch('Parent', ax, 'XData', [d, fliplr(d)], 'YData', [m - s, fliplr(m + s)], 'FaceColor', pal.lightBlue, 'FaceAlpha', 0.35, 'EdgeColor', 'none');
    fn = {'kf', 'inflated', 'clipped', 'triage'};
    for f = 1:4, plot(ax, d, E.(fn{f}).mean(4, :), fsty{f}, 'Color', fcol{f}, 'LineWidth', ifelse(f == 4, 1.4, 1.1)); end
    plot(ax, d, E.truth(4, :), '-', 'Color', pal.ink, 'LineWidth', 1.0);
    ev = E.ev; acc = E.acc;
    for k = 1:numel(ev), plot(ax, ev(k).day * [1 1], [-190 -160], '-', 'Color', pal.ink2, 'LineWidth', 0.9); end
    for k = 1:numel(acc), plot(ax, acc(k).day, -125, 'v', 'Color', pal.blue, 'MarkerFaceColor', pal.blue, 'MarkerSize', 3.5); end
    set(ax, 'XLim', [0 365], 'XTick', 0:60:360, 'YLim', [-200 350], 'YTick', -200:100:300);
    finishAxes(ax, 'Day of the year', 'Abstraction (m^3/d per km)', false);
    ttl(ax, ifelse(p == 1, 'Four piezometers', 'Gauge and a witness at 1.55 km')); panelLabel(ax, char('a' + p - 1), 1.3);
    e0 = find(strcmp({ev.type}, 'Ejump'), 1);
    say(lg, '%s: (%s) %s network, example twin: abstraction step of %g on day %d; triage acceptances on days %s (%s)\n', nm, char('a' + p - 1), ...
        Y{ifelse(p == 1, 1, 3)}.net, ev(e0).amp, ev(e0).day, mat2str([acc.day]), strjoin({acc.type}, ' '));
end
items = {legendItem('line', 'Truth', pal.ink, '-', 1.0), legendItem('line', 'Kalman filter', pal.muted, ':', 1.1), legendItem('line', 'Inflated', pal.purple, '-.', 1.1), ...
         legendItem('line', 'Clipped', pal.orange, '--', 1.1), legendItem('line', 'Triage, 90 % band', pal.blue, '-', 1.4), ...
         legendItem('marker', 'Acceptance', pal.blue, 'v', 3.5, pal.blue), legendItem('marker', 'Anomaly onset', pal.ink2, '|', 7, pal.ink2)};
drawLegendAuto(fig, 1.2, 10.85, items, 2);
% (c) coverage and (d) rmse of E over the whole year and on storm days
ph = Y{1}.phases; iAll = find(strcmp(ph, 'all')); iSt = find(strcmp(ph, 'storm')); iEj = find(strcmp(ph, 'Ejump'));
mk = 'o^s';
for p = 1:2
    ax = newAxes(fig, [1.45 + (p - 1) * 8.15, 1.25, 6.0, 3.85]);
    for k = 1:3
        for f = 1:4
            x = f + (k - 2) * 0.22;
            if p == 1
                v = [Y{k}.coverage(f, 4, iAll), Y{k}.coverage(f, 4, iEj)];
                plot(ax, x, v(1), mk(k), 'Color', fcol{f}, 'MarkerFaceColor', fcol{f}, 'MarkerSize', 5);
                plot(ax, x, v(2), mk(k), 'Color', fcol{f}, 'MarkerFaceColor', 'w', 'MarkerSize', 5, 'LineWidth', 1.0);
            else
                v = [Y{k}.rmse(f, 4, iAll), Y{k}.rmse(f, 4, iSt)];
                plot(ax, x, v(1), mk(k), 'Color', fcol{f}, 'MarkerFaceColor', fcol{f}, 'MarkerSize', 5);
                plot(ax, x, v(2), mk(k), 'Color', fcol{f}, 'MarkerFaceColor', 'w', 'MarkerSize', 5, 'LineWidth', 1.0);
            end
            say(lg, '%s: (%s) %-6s %-8s %s %.4g, %s %.4g\n', nm, char('c' + p - 1), nets{k}, Y{k}.filters{f}, ...
                ifelse(p == 1, 'coverage all', 'rmse all'), v(1), ifelse(p == 1, 'after the step', 'storm days'), v(2));
        end
    end
    if p == 1
        plot(ax, [0.5 4.5], [0.9 0.9], ':', 'Color', pal.ink, 'LineWidth', 0.9);
        set(ax, 'XLim', [0.5 4.5], 'YLim', [0 1.02], 'YTick', 0:0.2:1);
        yl = 'Coverage, 90 % interval'; tt = 'Abstraction: year (filled), after the step (open)';
    else
        set(ax, 'YScale', 'log', 'XLim', [0.5 4.5], 'YLim', [20 300], 'YTick', [20 50 100 200]);
        yl = 'RMSE (m^3/d per km)'; tt = 'Abstraction: year (filled), storm days (open)';
    end
    set(ax, 'XTick', 1:4, 'XTickLabel', {'Kalman', 'Inflated', 'Clipped', 'Triage'});
    finishAxes(ax, '', yl, false); ttl(ax, tt); panelLabel(ax, char('c' + p - 1), 1.3);
end
items = {legendItem('marker', 'Four piezometers', pal.ink, 'o', 5, pal.ink), legendItem('marker', 'With a tide gauge', pal.ink, '^', 5, pal.ink), ...
         legendItem('marker', 'Gauge and witness', pal.ink, 's', 5, pal.ink)};
drawLegendAuto(fig, 4.6, 0.05, items, 1);
saveFigure(fig, out, nm, lg);
end

function figCost(R, out, nm, lg)
% Theorem 5: (a) biases of a wrong triage, formula against twins (standardized); (b) coverage of an
% ignored anomaly; (c) the speed limit of the clipped filter after an abstraction step.
S = load(fullfile(R.out, 'cost.mat')); C = S.R; pal = palette();
fig = newFigure(16, 7.0);
ax = newAxes(fig, [1.45, 1.25, 4.0, 3.85]); rc = {'ignored', 'read as', 'right'}; col = {pal.orange, pal.blue, pal.aqua}; mk = 'os^';
lim = [-60 10];
plot(ax, lim, lim, ':', 'Color', pal.ink, 'LineWidth', 0.8);
for c = 1:numel(C.case)
    cc = C.case(c); r = find(strcmp(rc, cc.rule));
    x = cc.bias ./ cc.sd_normal; y = cc.bias_mc ./ cc.sd_normal;
    plot(ax, x, y, mk(r), 'Color', col{r}, 'MarkerFaceColor', ifelse(r == 2, col{r}, 'w'), 'MarkerSize', 4.5, 'LineWidth', 1.0);
    say(lg, '%s: (a) %-9s %-7s %-10s bias/sd formula %s twins %s\n', nm, cc.true, cc.rule, cc.read, mat2str(x, 3), mat2str(y, 3));
end
set(ax, 'XLim', lim, 'YLim', lim, 'XTick', -60:20:0, 'YTick', -60:20:0);
finishAxes(ax, 'Bias / sd, Theorem 5', 'Bias / sd, twins', false); ttl(ax, 'Four goals, nine cases'); panelLabel(ax, 'a', 1.3);
items = {legendItem('marker', 'Ignored', [1 1 1], 'o', 4.5, pal.orange), legendItem('marker', 'Read as another', pal.blue, 's', 4.5, pal.blue), ...
         legendItem('marker', 'Read rightly', [1 1 1], '^', 4.5, pal.aqua)};
drawLegendAuto(fig, 1.2, 6.35, items, 1);
ax = newAxes(fig, [6.65, 1.25, 3.6, 3.85]);
plot(ax, [0 1], [0 1], ':', 'Color', pal.ink, 'LineWidth', 0.8);
for c = 1:numel(C.case)
    cc = C.case(c); if ~strcmp(cc.rule, 'ignored'), continue; end
    plot(ax, cc.cov_normal_th, cc.cov_normal_mc, 'o', 'Color', pal.orange, 'MarkerFaceColor', 'w', 'MarkerSize', 5, 'LineWidth', 1.0);
    say(lg, '%s: (b) %-9s ignored: coverage formula %s twins %s\n', nm, cc.true, mat2str(cc.cov_normal_th, 3), mat2str(cc.cov_normal_mc, 3));
end
set(ax, 'XLim', [0 1], 'YLim', [0 1], 'XTick', 0:0.25:1, 'YTick', 0:0.25:1);
finishAxes(ax, 'Coverage, Theorem 5(i)', 'Coverage, twins', false); ttl(ax, 'Ignored anomalies'); panelLabel(ax, 'b', 1.3);
% (c) speed limit, example twin of the design network
S = load(fullfile(R.out, 'year_design.mat')); Yp = S.R; E = Yp.example; ev = E.ev; e0 = find(strcmp({ev.type}, 'Ejump'), 1); d0 = ev(e0).day;
ax = newAxes(fig, [11.6, 1.25, 4.0, 3.85]); d = d0 - 20:min(365, d0 + 60);
tr = E.truth(4, d); cl = E.clipped.mean(4, d); tg = E.triage.mean(4, d);
env = E.clipped.mean(4, d0 - 1) + [zeros(1, 20), cumsum(Yp.speed.per_day(d0:d(end)))];
plot(ax, d - d0, tr, '-', 'Color', pal.ink, 'LineWidth', 1.0);
plot(ax, d - d0, env, ':', 'Color', pal.orange, 'LineWidth', 1.3);
plot(ax, d - d0, cl, '--', 'Color', pal.orange, 'LineWidth', 1.3);
plot(ax, d - d0, tg, '-', 'Color', pal.blue, 'LineWidth', 1.3);
set(ax, 'XLim', [-20 60], 'XTick', -20:20:60, 'YLim', [-100 350], 'YTick', -100:100:300);
finishAxes(ax, 'Days after the step', 'Abstraction (m^3/d per km)', false); ttl(ax, 'Speed limit of the clipped filter'); panelLabel(ax, 'c', 1.3);
nf = find(env - E.clipped.mean(4, d0 - 1) >= ev(e0).amp, 1); 
say(lg, '%s: (c) design twin, step of %g on day %d; speed limit on that day %.2f per day, step reachable after %d days at best; clipped after 60 days %.1f, triage %.1f\n', ...
    nm, ev(e0).amp, d0, Yp.speed.per_day(d0), d(nf) - d0 + 1, cl(end), tg(end));
items = {legendItem('line', 'Truth', pal.ink, '-', 1.0), legendItem('line', 'Clipped', pal.orange, '--', 1.3), ...
         legendItem('line', 'Speed limit', pal.orange, ':', 1.3), legendItem('line', 'Triage', pal.blue, '-', 1.3)};
drawLegendAuto(fig, 10.9, 6.0, items, 2, 0.42);
saveFigure(fig, out, nm, lg);
end

function figTolerance(R, out, nm, lg)
% Theorem 4 and Corollary 5: (a, b) the smallest |a| I_perp^(1/2) over the sets of k faulty sensors (k = 0 is the
% whole network), storm and abstraction step, three networks; (c) size of four tests under faults of the pair
% of sensors that hides most of a storm; (d) power of the test proof against both, its law and the bound.
S = load(fullfile(R.out, 'tolerance.mat')); T = S.R; pal = palette(); z95 = T.z95;
fig = newFigure(16, 13.2);
ncol = {pal.muted, pal.orange, pal.blue}; nsty = {':', '--', '-'}; nmk = 'sdo';
ev = [1 3]; tt = {'Storm of 0.5 m', 'Abstraction step of 200 m^3/d per km'};
pos = {[1.45, 8.1, 5.9, 3.85], [9.6, 8.1, 5.9, 3.85]};
for p = 1:2
    ax = newAxes(fig, pos{p}); e = ev(p);
    for q = 1:3
        z = T.net(q).zk(1:4, e)';
        plot(ax, (0:3) + (q - 2) * 0.07, max(z, 1.2e-4), [nsty{q} nmk(q)], 'Color', ncol{q}, 'MarkerFaceColor', 'w', 'MarkerSize', 5, 'LineWidth', 1.2);
        say(lg, '%s: (%s) %s, %s: smallest |a| I_perp^1/2 for k = 0..3: %s; k* = %d (certified %d)\n', nm, char('a' + p - 1), ...
            T.events{e}, T.net(q).name, mat2str(z, 3), T.net(q).kstar(e), T.net(q).kcert(e));
    end
    plot(ax, [-0.2 3.2], z95 * [1 1], '-', 'Color', pal.ink, 'LineWidth', 0.8);
    text(ax, 3.12, z95 * 1.6, 'z_{0.95}', 'FontName', fontName(), 'FontSize', fs(8), 'HorizontalAlignment', 'right', 'Color', pal.ink);
    set(ax, 'YScale', 'log', 'XLim', [-0.2 3.2], 'XTick', 0:3, 'YLim', [1e-4 100], 'YTick', [1e-4 1e-2 1 100]);
    finishAxes(ax, 'Faulty sensors, k', 'Smallest |a| I_\perp^{1/2}', false); ttl(ax, tt{p}); panelLabel(ax, char('a' + p - 1), 1.3);
end
items = {lm(legendItem('linemarker', 'Four piezometers', ncol{1}, nsty{1}, 1.2), nmk(1), 'w'), ...
         lm(legendItem('linemarker', 'With a tide gauge', ncol{2}, nsty{2}, 1.2), nmk(2), 'w'), ...
         lm(legendItem('linemarker', 'Gauge and witness P5', ncol{3}, nsty{3}, 1.2), nmk(3), 'w')};
drawLegendAuto(fig, 1.6, 12.55, items, 1);
% (c) size of four tests under faults of the worst pair for a storm
ax = newAxes(fig, [1.45, 1.25, 5.9, 3.85]); Sz = T.T4.size; nf = numel(Sz); pn = T.T4.names;
tests = {'naive', 'one1', 'one2', 'pair'}; tcol = {pal.orange, pal.lightBlue, pal.purple, pal.blue}; bw = 0.19;
for k = 1:nf
    for t = 1:4
        v = Sz(k).(tests{t}); x = k + (t - 2.5) * bw * 1.08;
        if v > 0
            patch('Parent', ax, 'XData', x + bw / 2 * [-1 1 1 -1], 'YData', [1e-3 1e-3 v v], 'FaceColor', tcol{t}, 'EdgeColor', 'w', 'LineWidth', 0.6);
        else
            text(x, 1.15e-3, '0', 'Parent', ax, 'FontName', fontName(), 'FontSize', fs(7), 'HorizontalAlignment', 'center', 'VerticalAlignment', 'bottom', 'Color', tcol{t});
        end
    end
    say(lg, '%s: (c) faults of %s and %s "%s": matched %.4f, proof against %s %.4f, against %s %.4f, against both %.4f (se %.4f)\n', nm, pn{1}, pn{2}, ...
        Sz(k).fault, Sz(k).naive, pn{1}, Sz(k).one1, pn{2}, Sz(k).one2, Sz(k).pair, Sz(k).se);
end
plot(ax, [0.4 nf + 0.6], [0.05 0.05], ':', 'Color', pal.ink, 'LineWidth', 0.9);
two = struct('none', {{'no', 'fault'}}, 'mimic', {{'storm-', 'like'}}, 'stuck', {{'stuck', ''}}, 'walk', {{'random', 'walk'}});
set(ax, 'YScale', 'log', 'XLim', [0.4 nf + 0.6], 'XTick', 1:nf, 'XTickLabel', repmat({''}, 1, nf), 'YLim', [1e-3 1.05], 'YTick', [1e-3 0.01 0.05 0.2 1]);
finishAxes(ax, '', 'False alarms', false);
for k = 1:nf, text(k, 8.2e-4, two.(Sz(k).fault), 'Parent', ax, 'FontName', fontName(), 'FontSize', fs(9), 'HorizontalAlignment', 'center', 'VerticalAlignment', 'top', 'Clipping', 'off'); end
text(nf / 2 + 0.5, 2.4e-4, sprintf('Faults of %s and the gauge', pn{1}), 'Parent', ax, 'FontName', fontName(), 'FontSize', fs(10), 'HorizontalAlignment', 'center', 'VerticalAlignment', 'top', 'Clipping', 'off');
ttl(ax, 'Size of four tests'); panelLabel(ax, 'c', 1.3);
% (d) power against a storm that both sensors hide
ax = newAxes(fig, [9.6, 1.25, 5.9, 3.85]); Pw = T.T4.power; a = [Pw.amp];
plot(ax, a, [Pw.theory], '-', 'Color', pal.blue, 'LineWidth', 1.3);
plot(ax, a, [Pw.mc], 'o', 'Color', pal.blue, 'MarkerFaceColor', 'w', 'MarkerSize', 5, 'LineWidth', 1.0);
plot(ax, a, [Pw.bound], '--', 'Color', pal.ink, 'LineWidth', 1.1);
set(ax, 'XLim', [0 max(a) * 1.05], 'XTick', 0:1:max(a), 'YLim', [0 1.02], 'YTick', 0:0.2:1);
finishAxes(ax, sprintf('Storm hidden by %s and the gauge (m)', pn{1}), 'Power at 5 %', false); ttl(ax, 'Test proof against both'); panelLabel(ax, 'd', 1.3);
for k = 1:numel(Pw), say(lg, '%s: (d) storm %.2f m: twins %.4f, law %.4f, bound %.4f\n', nm, Pw(k).amp, Pw(k).mc, Pw(k).theory, Pw(k).bound); end
items = {legendItem('patch', 'Matched', tcol{1}, '-', 1, 'none'), legendItem('patch', ['Proof against ' pn{1}], tcol{2}, '-', 1, 'none'), ...
         legendItem('patch', 'Proof against the gauge', tcol{3}, '-', 1, 'none'), legendItem('patch', 'Proof against both', tcol{4}, '-', 1, 'none'), ...
         lm(legendItem('linemarker', 'Power: twins, law', pal.blue, '-', 1.3), 'o', 'w'), legendItem('line', 'Bound of any test', pal.ink, '--', 1.1)};
drawLegendAuto(fig, 1.6, 6.0, items, 2);
saveFigure(fig, out, nm, lg);
end

function figMisspec(R, out, nm, lg)
% Proposition 3: (a) the excess of standard deviation rho_w of four tests under six wrong normal models, with
% the range of the square roots of the eigenvalues of Sigma^-1 Sigma_*; (b) size and (c) power, the formula
% against twins of the true aquifer and the analyst's filter.
S = load(fullfile(R.out, 'misspec.mat')); M = S.R; pal = palette(); Cs = M.case; nc = numel(Cs);
tcol = {pal.blue, pal.orange, pal.aqua, pal.purple}; tmk = 'osd^';
nice = {'Analyst model', 'Reading noise 0.025 m', 'Reading noise 0.03 m', ['Diffusivity ' minusSign() '30 %'], 'Diffusivity +30 %', ...
        'Sea level 1.5 \times more variable', 'Recharge 1.5 \times more variable'};
fig = newFigure(16, 12.2);
ax = newAxes(fig, [5.2, 6.75, 10.3, 4.2]);
plot(ax, [1 1], [0.4 nc + 0.6], ':', 'Color', pal.ink, 'LineWidth', 0.9);
for s = 1:nc
    y = nc - s + 1; lr = sqrt(Cs(s).lam);
    plot(ax, lr, [y y], '-', 'Color', pal.refGray, 'LineWidth', 4);
    for t = 1:4
        plot(ax, Cs(s).rho(t), y + (t - 2.5) * 0.16, tmk(t), 'Color', tcol{t}, 'MarkerFaceColor', tcol{t}, 'MarkerSize', 4.5);
    end
    text(ax, 0.77, y, nice{s}, 'FontName', fontName(), 'FontSize', fs(9), 'HorizontalAlignment', 'right', 'VerticalAlignment', 'middle', 'Clipping', 'off');
    say(lg, '%s: (a) %-24s rho %s, lambda^1/2 in [%.3f, %.3f]\n', nm, Cs(s).name, mat2str(Cs(s).rho, 4), lr(1), lr(2));
end
set(ax, 'XLim', [0.8 3.6], 'XTick', 1:0.5:3.5, 'YLim', [0.4 nc + 0.6], 'YTick', [], 'YColor', 'w');
finishAxes(ax, 'Excess of standard deviation \rho_w (markers); range of \lambda^{1/2} (bar)', '', false);
ttl(ax, 'Six wrong normal models and the analyst''s own'); panelLabel(ax, 'a', 4.9);
items = {legendItem('marker', 'Storm alarm', tcol{1}, tmk(1), 4.5, tcol{1}), legendItem('marker', 'Drought alarm', tcol{2}, tmk(2), 4.5, tcol{2}), ...
         legendItem('marker', 'Step alarm', tcol{3}, tmk(3), 4.5, tcol{3}), legendItem('marker', 'Storm, proof against P1', tcol{4}, tmk(4), 4.5, tcol{4}), ...
         legendItem('line', 'Range of \lambda^{1/2}', pal.refGray, '-', 4)};
drawLegendAuto(fig, 0.6, 11.55, items, 1);
% (b) size, (c) power: formula against twins, with two standard errors
ntw = M.ntw; lims = {[0.03 0.7], [0.45 1]}; fld = {'size', 'pow'}; ttls = {'Size of an alarm built for 5 %', 'Power, built for 0.9'};
xl = {'Size, Proposition 3', 'Power, Proposition 3'}; yl = {'Size, twins', 'Power, twins'};
P2 = {[1.45, 1.25, 5.9, 3.85], [9.6, 1.25, 5.9, 3.85]};
for p = 1:2
    ax = newAxes(fig, P2{p}); L = lims{p};
    plot(ax, L, L, '-', 'Color', pal.muted, 'LineWidth', 0.8);
    zmax = 0;
    for s = 1:nc
        th = Cs(s).([fld{p} '_th']); mc = Cs(s).([fld{p} '_mc']);
        for t = 1:4
            se = sqrt(th(t) * (1 - th(t)) / ntw);
            plot(ax, th(t) * [1 1], th(t) + 2 * se * [-1 1], '-', 'Color', tcol{t}, 'LineWidth', 0.8);
            plot(ax, th(t), mc(t), tmk(t), 'Color', tcol{t}, 'MarkerFaceColor', 'w', 'MarkerSize', 4.5, 'LineWidth', 1.0);
            zmax = max(zmax, abs(mc(t) - th(t)) / se);
        end
    end
    say(lg, '%s: (%s) %s: largest |twins - formula| / se %.2f over %d points\n', nm, char('b' + p - 1), fld{p}, zmax, 4 * nc);
    if p == 1
        set(ax, 'XScale', 'log', 'YScale', 'log', 'XLim', L, 'YLim', L, 'XTick', [0.05 0.1 0.2 0.5], 'YTick', [0.05 0.1 0.2 0.5]);
    else
        set(ax, 'XLim', L, 'YLim', L, 'XTick', 0.5:0.1:1, 'YTick', 0.5:0.1:1);
    end
    finishAxes(ax, xl{p}, yl{p}, false); ttl(ax, ttls{p}); panelLabel(ax, char('b' + p - 1), 1.3);
end
saveFigure(fig, out, nm, lg);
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
