function mg_figs(which)
%MG_FIGS  Figures of the MIRAGE-GO article from the result files of the synthetic experiments (out/*.mat).
%   1 the clay as compartments (Proposition 1)          2 what the data learn (Theorem 1)
%   3 forgetting and a missing source (Theorem 2)       4 coverage of the reduced analyst (Theorem 3)
%   5 angles, price, identity, transient omissions      6 deception spectrum and design
%   7 what the residuals see (Proposition 5), drawn to the file mg_fig9_residual: in the article it follows
%     the two figures of the field site.
%   Figures above 7 are those of the field site; they are drawn by res_fk/mg_figs_fk.m, which is not part
%   of the repository, with the helpers of this file.
%   GNU Octave without a display: xvfb-run -a octave --no-gui --eval "mg_figs"
%
%   Artwork: 190 mm wide (double column), Arial 10 pt (axis titles 11 pt, panel labels 12 pt bold), lines of
%   at least 0.5 pt, colours of Okabe and Ito doubled by line style or marker. Written to figs/ as PDF
%   (vector), PNG at 600 dpi (figs/hires) and PNG at 300 dpi. Positions are in design units: the canvas is
%   16 units wide and one unit is 190/16 mm. Every number drawn is printed to figs/log_figs.txt.
nPub = 7;
here = mg_setup(); out = fullfile(here, 'figs'); if ~exist(fullfile(out, 'hires'), 'dir'), mkdir(fullfile(out, 'hires')); end
addpath(fullfile(here, 'res_fk'));
hasFk = exist('mg_figs_fk', 'file') == 2;
if nargin < 1, which = 1:nPub; if hasFk, which = 1:nPub + mg_figs_fk(); end, end
if exist('OCTAVE_VERSION', 'builtin') ~= 0
    warning('off', 'Octave:print:figure-too-large');
    if any(strcmp(available_graphics_toolkits(), 'qt')), graphics_toolkit('qt'); end
end
lg = fopen(fullfile(out, 'log_figs.txt'), ifelse(nargin < 1, 'w', 'a'));
lgFk = -1;                                                  % numbers of the field figures stay with the field files
if hasFk, lgFk = fopen(fullfile(here, 'res_fk', 'log_figs_fk.txt'), ifelse(nargin < 1, 'w', 'a')); end
R.out = fullfile(here, 'out'); R.P = mg_par(); R.here = here;
figs = {'mg_fig1_lift', @figLift; 'mg_fig2_learn', @figLearn; 'mg_fig3_forget', @figForget; ...
        'mg_fig4_deceive', @figDeceive; 'mg_fig5_angles', @figAngles; 'mg_fig6_design', @figDesign; ...
        'mg_fig9_residual', @figResidual};
for k = which(:)'
    try
        if k <= nPub
            figs{k, 2}(R, out, figs{k, 1}, lg);
        elseif hasFk
            mg_figs_fk(k - nPub, R, out, lgFk, helpers());
        end
    catch err
        say(lg, 'SKIPPED figure %d: %s (%s line %d)\n', k, err.message, err.stack(1).name, err.stack(1).line);
        close all;
    end
end
fclose(lg); if lgFk > 0, fclose(lgFk); end
end

% ---------------------------------------------------------------------------------------------------- figures
function figLift(R, out, nm, lg)
% Proposition 1: (a) water taken by a clay closed at its far face after a unit step of the aquifer head:
% finite differences, the exact series and its truncations; (b) the same for a clay open at its far face
% (steady leakage plus compartments), step and legacy; (c) truncation error against the bound.
S = load(fullfile(R.out, 'lift.mat')); L = S.R; pal = palette(); P = R.P;
col = {pal.orange, pal.aqua, pal.purple};
fig = newFigure(16, 7.45);
% (a)
ax = newAxes(fig, [1.25, 1.45, 4.0, 4.1]); t = L.step.t(2:end);
for K = 1:3
    plot(ax, t, L.step.(sprintf('VK%d', K))(2:end), '--', 'Color', col{K}, 'LineWidth', 1.1);
end
plot(ax, t, L.step.Vser(2:end), '-', 'Color', pal.ink, 'LineWidth', 1.3);
ii = 2:8:numel(t);
plot(ax, t(ii), L.step.Vfd(ii + 1), 'o', 'Color', pal.blue, 'MarkerSize', 4.5, 'LineWidth', 0.9);
set(ax, 'XScale', 'log', 'XLim', [0.02 80], 'XTick', [0.1 1 10], 'YLim', [0 1.02], 'YTick', 0:0.2:1);
finishAxes(ax, 'Time after the step (yr)', 'Water taken / S''', false); ttl(ax, 'Closed far face, head step'); panelLabel(ax, 'a', 1.15);
say(lg, '%s: (a) FD against series %.2e; truncation errors K=1..3: %.4f %.4f %.4f (ratios to bound %.3f %.3f %.3f)\n', nm, ...
    L.step.err_fd_series, L.step.K1.max_err, L.step.K2.max_err, L.step.K3.max_err, L.step.K1.max_ratio_to_bound, ...
    L.step.K2.max_ratio_to_bound, L.step.K3.max_ratio_to_bound);
% (b)
ax = newAxes(fig, [6.55, 1.45, 4.0, 4.1]); t = L.open.t(2:end); ii = 2:8:numel(t);
plot(ax, t, L.open.step_Qser(2:end), '-', 'Color', pal.ink, 'LineWidth', 1.3);
plot(ax, t(ii), L.open.step_Qfd(ii + 1), 'o', 'Color', pal.blue, 'MarkerSize', 4.5, 'LineWidth', 0.9);
plot(ax, t, L.open.Qser(2:end), '-', 'Color', pal.orange, 'LineWidth', 1.3);
plot(ax, t(ii), L.open.Qfd(ii + 1), 'o', 'Color', pal.blue, 'MarkerSize', 4.5, 'LineWidth', 0.9);
set(ax, 'XScale', 'log', 'XLim', [0.02 80], 'XTick', [0.1 1 10], 'YLim', [0 1.02], 'YTick', 0:0.2:1);
finishAxes(ax, 'Time (yr)', 'Storage taken / (S''/3)', false); ttl(ax, 'Open far face: step, legacy'); panelLabel(ax, 'b', 1.15);
text(ax, 0.9, 0.86, 'step', 'FontName', fontName(), 'FontSize', fs(8), 'Color', pal.ink);
text(ax, 6, 0.55, 'legacy', 'FontName', fontName(), 'FontSize', fs(8), 'Color', pal.orange);
say(lg, '%s: (b) open face, FD against series: step %.2e, legacy %.2e\n', nm, L.open.step_err, L.open.legacy_err);
% (c)
ax = newAxes(fig, [11.85, 1.45, 4.0, 4.1]); t = logspace(log10(0.02), log10(80), 200);
cc = mg_clay(P.clay_ell, P.clay_Ss, P.clay_Kv, 2000); a = cc.a(:); s = cc.s(:);
for K = 1:3
    tail = s(K+1:end)' * exp(-a(K+1:end) * t) / cc.Sp;
    epsK = 1 - (8 / pi^2) * sum(1 ./ (2 * (1:K) - 1).^2);
    plot(ax, t, epsK * exp(-a(K+1) * t), ':', 'Color', col{K}, 'LineWidth', 1.2);
    plot(ax, t, tail, '-', 'Color', col{K}, 'LineWidth', 1.2);
end
set(ax, 'XScale', 'log', 'YScale', 'log', 'XLim', [0.02 80], 'XTick', [0.1 1 10], 'YLim', [1e-6 0.3], 'YTick', [1e-6 1e-4 1e-2]);
finishAxes(ax, 'Time after the step (yr)', 'Truncation error / S''', false); ttl(ax, 'Error and bound, K = 1, 2, 3'); panelLabel(ax, 'c', 1.15);
items = {legendItem('line', 'Exact series', pal.ink, '-', 1.3), legendItem('marker', 'Finite differences', 'none', 'o', 4.5, pal.blue), ...
         legendItem('line', 'Legacy, open face', pal.orange, '-', 1.3), legendItem('line', 'K = 1 compartment', col{1}, '--', 1.1), ...
         legendItem('line', 'K = 2 compartments', col{2}, '--', 1.1), legendItem('line', 'K = 3 compartments', col{3}, '--', 1.1), ...
         legendItem('line', 'Error (solid), bound (dotted)', pal.muted, ':', 1.2)};
drawLegendAuto(fig, 1.0, 6.0, items, 3);
saveFigure(fig, out, nm, lg);
end

function figLearn(R, out, nm, lg)
% Theorem 1: (a) posterior sd of the four goals over the prior sd against the record, heads only and with a
% tide gauge, with the record bound for the initial-state goals; (b) the information clock; (c) accumulation.
S = load(fullfile(R.out, 'learn.mat')); L = S.R; pal = palette();
col = {pal.blue, pal.orange, pal.aqua, pal.purple}; mk = 'osd^';
fig = newFigure(16, 7.9);
ax = newAxes(fig, [1.25, 1.45, 4.0, 4.1]); w = L.E2.heads.windows;
for g = 1:4
    p0 = L.E2.heads.prior_sd(g);
    plot(ax, w, L.E2.heads.post_sd(g, :) / p0, '-', 'Color', col{g}, 'Marker', mk(g), 'MarkerSize', 3.5, 'MarkerFaceColor', col{g}, 'LineWidth', 1.1);
    plot(ax, w, L.E2.gauge.post_sd(g, :) / L.E2.gauge.prior_sd(g), '--', 'Color', col{g}, 'LineWidth', 1.0);
end
for g = 1:2
    plot(ax, [w(1) w(end)], L.E2.inf_bound(g) / L.E2.heads.prior_sd(g) * [1 1], ':', 'Color', col{g}, 'LineWidth', 1.2);
end
set(ax, 'XScale', 'log', 'YScale', 'log', 'XLim', [1/12 30], 'XTick', [0.1 1 10], 'YLim', [5e-3 1.3], 'YTick', [0.01 0.1 1]);
finishAxes(ax, 'Record (yr)', 'Posterior sd / prior sd', false); ttl(ax, 'What the record teaches'); panelLabel(ax, 'a', 1.15);
say(lg, '%s: (a) sd/prior at 10 yr: %s; record bounds h0 %.4f leg %.4f\n', nm, mat2str(L.E2.heads.post_sd(:, 9)' ./ L.E2.heads.prior_sd, 3), ...
    L.E2.inf_bound(1) / L.E2.heads.prior_sd(1), L.E2.inf_bound(2) / L.E2.heads.prior_sd(2));
ax = newAxes(fig, [6.55, 1.45, 4.0, 4.1]); t = L.E3.t;
for g = 1:2
    plot(ax, t, L.E3.cum(g, :), '-', 'Color', col{g}, 'LineWidth', 1.3);
    plot(ax, L.E3.half_time(g), 0.5, mk(g), 'Color', col{g}, 'MarkerFaceColor', col{g}, 'MarkerSize', 4.5);
end
a1 = R.P.a1;
plot(ax, t, 1 - exp(-2 * a1 * t), '--', 'Color', pal.ink, 'LineWidth', 1.0);
plot(ax, [0.01 30], [0.5 0.5], ':', 'Color', pal.muted, 'LineWidth', 0.8);
set(ax, 'XScale', 'log', 'XLim', [1/12 30], 'XTick', [0.1 1 10], 'YLim', [0 1], 'YTick', 0:0.25:1);
finishAxes(ax, 'Time of the observation (yr)', 'Share of information', false); ttl(ax, 'Information clock'); panelLabel(ax, 'b', 1.15);
say(lg, '%s: (b) half times %s yr, 90%% times %s yr; modal half time of the slowest clay compartment %.2f yr\n', nm, ...
    mat2str(L.E3.half_time, 3), mat2str(L.E3.time90, 3), log(2) / (2 * a1));
ax = newAxes(fig, [11.85, 1.45, 4.0, 4.1]); y = L.E4.years;
nv = L.E4.n_times_var_E / L.E4.n_times_var_E(end);
plot(ax, y, nv, '-', 'Color', col{4}, 'Marker', '^', 'MarkerFaceColor', col{4}, 'MarkerSize', 3.5, 'LineWidth', 1.1);
plot(ax, y, L.E4.sd_dif / L.E4.prior_dif, '-', 'Color', pal.ink, 'Marker', 'o', 'MarkerSize', 3.5, 'LineWidth', 1.1);
plot(ax, y, L.E4.sd_sum / L.E4.prior_sum, '--', 'Color', pal.ink2, 'Marker', 's', 'MarkerSize', 3.5, 'LineWidth', 1.0);
set(ax, 'XScale', 'log', 'YScale', 'log', 'XLim', [1 30], 'XTick', [1 3 10 30], 'YLim', [0.05 3], 'YTick', [0.1 0.3 1 3]);
finishAxes(ax, 'Record (yr)', 'Relative value', false); ttl(ax, 'Accumulation and its failure'); panelLabel(ax, 'c', 1.15);
say(lg, '%s: (c) slope of log var(E) %.3f; difference sd over prior %.4f; sum %.4f at 30 yr\n', nm, L.E4.slope_var_E, ...
    L.E4.sd_dif(end) / L.E4.prior_dif, L.E4.sd_sum(end) / L.E4.prior_sum);
items = {legendItem('line', 'Initial head', col{1}, '-', 1.1), legendItem('line', 'Clay legacy', col{2}, '-', 1.1), ...
         legendItem('line', 'Sea offset', col{3}, '-', 1.1), legendItem('line', 'Pumping E', col{4}, '-', 1.1), ...
         legendItem('line', 'With tide gauge', pal.ink, '--', 1.0), legendItem('line', 'Record bound', pal.ink, ':', 1.2), ...
         legendItem('line', ['Slowest compartment, 1 ' minusSign() ' exp(' minusSign() '2a_1t)'], pal.ink, '--', 1.0), legendItem('line', 'n var(E), normalised', col{4}, '-', 1.1), ...
         legendItem('line', ['sd(\deltaR ' minusSign() ' c_u) / prior'], pal.ink, '-', 1.1), legendItem('line', 'sd(\deltaR + c_u) / prior', pal.ink2, '--', 1.0)};
drawLegendAuto(fig, 1.0, 6.05, items, 4);
saveFigure(fig, out, nm, lg);
end

function figForget(R, out, nm, lg)
% Theorem 2: (a) the Lyapunov function of two filters started 0.5 m apart; (b) the gaps; (c) a source the
% model lacks: drift of the free model against the error of the filter; (d) standardised error of E.
S = load(fullfile(R.out, 'forget.mat')); F = S.R; pal = palette(); dt = R.P.dt;
t = (1:numel(F.F1.V)) * dt;
fig = newFigure(16, 11.0);
ax = newAxes(fig, [1.3, 6.15, 6.0, 3.3]);
plot(ax, [0 t], [F.F1.V0, F.F1.V] / F.F1.V0, '-', 'Color', pal.blue, 'LineWidth', 1.3);
set(ax, 'YScale', 'log', 'XLim', [0 10], 'XTick', 0:2:10, 'YLim', [0.03 1.2], 'YTick', [0.03 0.1 0.3 1]);
finishAxes(ax, 'Time (yr)', 'V_n / V_0', false); ttl(ax, 'Lyapunov function'); panelLabel(ax, 'a', 1.2);
say(lg, '%s: (a) V0 %.2f, V(1 yr)/V0 %.4f, V(10 yr)/V0 %.4f, largest ratio %.6f\n', nm, F.F1.V0, F.F1.V(12) / F.F1.V0, F.F1.V(end) / F.F1.V0, F.F1.max_ratio);
ax = newAxes(fig, [9.6, 6.15, 6.0, 3.3]);
plot(ax, t, F.F1.head_gap, '-', 'Color', pal.blue, 'LineWidth', 1.3);
plot(ax, t, F.F1.gapE_over_sd, '--', 'Color', pal.purple, 'LineWidth', 1.3);
set(ax, 'YScale', 'log', 'XLim', [0 10], 'XTick', 0:2:10, 'YLim', [1e-5 1], 'YTick', [1e-4 1e-2 1]);
finishAxes(ax, 'Time (yr)', 'Gap', false); ttl(ax, 'Two starts 0.5 m apart'); panelLabel(ax, 'b', 1.2);
say(lg, '%s: (b) head gap at 1 and 10 yr %.2e %.2e; E gap/sd at 10 yr %.4f\n', nm, F.F1.head_gap(12), F.F1.head_gap(end), F.F1.gapE_over_sd(end));
ax = newAxes(fig, [1.3, 1.25, 6.0, 3.3]);
plot(ax, t, F.F3.free_drift, '-', 'Color', pal.orange, 'LineWidth', 1.3);
plot(ax, t, F.F3.filter_err, '-', 'Color', pal.blue, 'LineWidth', 1.0);
set(ax, 'XLim', [0 10], 'XTick', 0:2:10, 'YLim', [0 0.7], 'YTick', 0:0.1:0.7);
finishAxes(ax, 'Time (yr)', 'Largest head error (m)', false); ttl(ax, 'A source the model lacks'); panelLabel(ax, 'c', 1.2);
say(lg, '%s: (c) free drift at 10 yr %.3f m, largest filter error %.4f m\n', nm, F.F3.free_drift(end), max(F.F3.filter_err));
ax = newAxes(fig, [9.6, 1.25, 6.0, 3.3]);
patch('Parent', ax, 'XData', [0 10 10 0], 'YData', [-1.645 -1.645 1.645 1.645], 'FaceColor', [0.93 0.93 0.91], 'EdgeColor', 'none');
plot(ax, t, F.F3.zE, '-', 'Color', pal.purple, 'LineWidth', 1.1);
set(ax, 'XLim', [0 10], 'XTick', 0:2:10, 'YLim', [-4 4], 'YTick', -4:2:4);
finishAxes(ax, 'Time (yr)', 'Standardised error of E', false); ttl(ax, 'E absorbs it'); panelLabel(ax, 'd', 1.2);
say(lg, '%s: (d) standardised error of E at 10 yr %.2f; share of months outside the 90%% band %.3f\n', nm, F.F3.zE(end), mean(abs(F.F3.zE) > 1.645));
items = {legendItem('line', 'Initial heads: largest gap (m)', pal.blue, '-', 1.3), legendItem('line', 'E: gap / posterior sd', pal.purple, '--', 1.3), ...
         legendItem('line', 'Free model', pal.orange, '-', 1.3), legendItem('line', 'Filter', pal.blue, '-', 1.0), ...
         legendItem('patch', 'Nominal 90% band', [0.93 0.93 0.91], '-', 1)};
drawLegendAuto(fig, 1.0, 10.1, items, 2);
saveFigure(fig, out, nm, lg);
end

function figDeceive(R, out, nm, lg)
% Theorem 3: (a) coverage of the nominal 90% intervals of the reduced analyst against the record: predicted
% (lines), twins (filled markers), honest twins (open markers); (b) the deception index; (c) reported sd,
% true error and honest sd of E.
S = load(fullfile(R.out, 'deceive.mat')); D = S.R.D1; pal = palette();
col = {pal.blue, pal.orange, pal.aqua, pal.purple}; mk = 'osd^'; y = D.years; ty = [3 10 30];
fig = newFigure(16, 7.1);
ax = newAxes(fig, [1.25, 1.45, 4.0, 4.1]);
plot(ax, [1 30], [0.9 0.9], ':', 'Color', pal.muted, 'LineWidth', 0.8);
for g = 1:4
    plot(ax, y, D.cov90(g, :), '-', 'Color', col{g}, 'LineWidth', 1.2);
    for k = 1:3
        tw = D.twins.(sprintf('y%d', ty(k)));
        plot(ax, ty(k), tw.cov90_M(g), mk(g), 'Color', col{g}, 'MarkerFaceColor', col{g}, 'MarkerSize', 4.5);
        plot(ax, ty(k), tw.cov90_H(g), mk(g), 'Color', col{g}, 'MarkerFaceColor', 'w', 'MarkerSize', 4.5, 'LineWidth', 0.9);
    end
end
set(ax, 'XScale', 'log', 'XLim', [1 30], 'XTick', [1 3 10 30], 'YLim', [0 1], 'YTick', 0:0.2:1);
finishAxes(ax, 'Record (yr)', 'Coverage', false); ttl(ax, 'Coverage of the 90% interval'); panelLabel(ax, 'a', 1.15);
tw = D.twins.y10;
say(lg, '%s: (a) 10 yr: predicted %s, twins %s, honest twins %s, complete twins %s (n = %d, se %.4f)\n', nm, mat2str(tw.pred_cov90, 3), ...
    mat2str(tw.cov90_M, 3), mat2str(tw.cov90_H, 3), mat2str(tw.cov90_C, 3), D.ntw, tw.se_cov90);
ax = newAxes(fig, [6.55, 1.45, 4.0, 4.1]);
for g = 1:4
    plot(ax, y, sqrt(D.rho2(g, :)), '-', 'Color', col{g}, 'Marker', mk(g), 'MarkerSize', 3, 'MarkerFaceColor', col{g}, 'LineWidth', 1.1);
end
plot(ax, [1 30], [1 1], ':', 'Color', pal.muted, 'LineWidth', 0.8);
set(ax, 'XScale', 'log', 'YScale', 'log', 'XLim', [1 30], 'XTick', [1 3 10 30], 'YLim', [0.03 50], 'YTick', [0.1 1 10]);
finishAxes(ax, 'Record (yr)', 'Deception index \rho', false); ttl(ax, 'Deception index'); panelLabel(ax, 'b', 1.15);
say(lg, '%s: (b) rho at 1, 10, 30 yr: %s | %s | %s\n', nm, mat2str(sqrt(D.rho2(:, 1))', 3), mat2str(sqrt(D.rho2(:, 10))', 3), mat2str(sqrt(D.rho2(:, 30))', 3));
ax = newAxes(fig, [11.85, 1.45, 4.0, 4.1]);
plot(ax, y, D.sd_reduced(4, :), '-', 'Color', pal.purple, 'LineWidth', 1.3);
plot(ax, y, D.sd_reduced(4, :) .* sqrt(1 + D.rho2(4, :)), '--', 'Color', pal.orange, 'LineWidth', 1.3);
plot(ax, y, D.sd_honest(4, :), '-.', 'Color', pal.ink, 'LineWidth', 1.3);
plot(ax, [1 30], 150 * [1 1], ':', 'Color', pal.muted, 'LineWidth', 0.8);
set(ax, 'XScale', 'log', 'YScale', 'log', 'XLim', [1 30], 'XTick', [1 3 10 30], 'YLim', [1 300], 'YTick', [1 10 100]);
finishAxes(ax, 'Record (yr)', 'E (m^3/d per km of coast)', false); ttl(ax, 'Unlicensed pumping E'); panelLabel(ax, 'c', 1.15);
say(lg, '%s: (c) E at 10 yr: reported sd %.2f, true rmse %.2f, honest sd %.2f, price %.1f\n', nm, D.sd_reduced(4, 10), ...
    D.sd_reduced(4, 10) * sqrt(1 + D.rho2(4, 10)), D.sd_honest(4, 10), D.price(4, 10));
items = {legendItem('line', 'Initial head', col{1}, '-', 1.2), legendItem('line', 'Clay legacy', col{2}, '-', 1.2), ...
         legendItem('line', 'Sea offset', col{3}, '-', 1.2), legendItem('line', 'Pumping E', col{4}, '-', 1.2), ...
         legendItem('marker', 'Twins, reduced analyst', pal.ink, 'o', 4.5, pal.ink), legendItem('marker', 'Twins, honest analyst', 'w', 'o', 4.5, pal.ink), ...
         legendItem('line', 'Reported sd', pal.purple, '-', 1.3), legendItem('line', 'True error', pal.orange, '--', 1.3), ...
         legendItem('line', 'Honest sd', pal.ink, '-.', 1.3), legendItem('line', 'Prior sd', pal.muted, ':', 0.8)};
drawLegendAuto(fig, 1.0, 6.05, items, 2);
saveFigure(fig, out, nm, lg);
end

function figAngles(R, out, nm, lg)
% Theorem 4 and Corollaries 3 and 4: (a) pumping against the hat at 2 km with a flat prior: deception grows
% like the record, the price stays below 1/sin^2; (b) principal angles against the exact price; (c) an
% omitted legacy deceives for a while, an omitted closure for ever.
S = load(fullfile(R.out, 'deceive.mat')); D = S.R; pal = palette(); c4 = D.D4;
fig = newFigure(16, 7.55);
ax = newAxes(fig, [1.25, 1.45, 4.0, 4.1]); y = c4.years;
plot(ax, y, c4.cos2 .* c4.snr, '-', 'Color', pal.orange, 'LineWidth', 1.3);
plot(ax, y(1:3:end), c4.rho2(1:3:end), 'o', 'Color', pal.orange, 'MarkerSize', 4.5, 'LineWidth', 0.9);
plot(ax, y, c4.price, '-', 'Color', pal.blue, 'LineWidth', 1.3);
plot(ax, y, 1 ./ (1 - c4.cos2), '--', 'Color', pal.blue, 'LineWidth', 1.1);
set(ax, 'XScale', 'log', 'YScale', 'log', 'XLim', [1 30], 'XTick', [1 3 10 30], 'YLim', [1 400], 'YTick', [1 10 100]);
finishAxes(ax, 'Record (yr)', 'Value', false); ttl(ax, 'Deception against price'); panelLabel(ax, 'a', 1.15);
say(lg, '%s: (a) rho^2 at 1/30 yr %.2f %.2f (slope %.3f); price %.3f %.3f; 1/sin^2 %.3f %.3f; identity residual %.1e\n', nm, c4.rho2(1), ...
    c4.rho2(end), c4.slope_log_rho2, c4.price(1), c4.price(end), 1 / (1 - c4.cos2(1)), 1 / (1 - c4.cos2(end)), max(abs(c4.identity)));
ax = newAxes(fig, [6.55, 1.45, 4.0, 4.1]); mk = 'osd^v'; cols = {pal.blue, pal.purple, pal.aqua, pal.orange, pal.ink};
plot(ax, [1 300], [1 300], '-', 'Color', pal.muted, 'LineWidth', 0.8);
for c = 1:numel(D.D3)
    x = D.D3(c).one_over_sin2; yv = D.D3(c).gen_eig;
    plot(ax, x, yv, mk(c), 'Color', cols{c}, 'MarkerFaceColor', cols{c}, 'MarkerSize', 5);
    say(lg, '%s: (b) %s: 1/sin^2 %s, eig %s, rel err %.1e\n', nm, D.D3(c).name, mat2str(x, 5), mat2str(yv, 5), D.D3(c).rel_err);
end
set(ax, 'XScale', 'log', 'YScale', 'log', 'XLim', [0.9 300], 'YLim', [0.9 300], 'XTick', [1 10 100], 'YTick', [1 10 100]);
finishAxes(ax, '1 / sin^2\vartheta (principal angles)', 'Price (exact posteriors)', false); ttl(ax, 'Price of honesty'); panelLabel(ax, 'b', 1.15);
ax = newAxes(fig, [11.85, 1.45, 4.0, 4.1]); c9 = D.D9;
plot(ax, c9.long_years, c9.long_rho2_legacy, '-', 'Color', pal.aqua, 'LineWidth', 1.3);
plot(ax, c9.long_years, c9.long_rho2_closure, '-', 'Color', pal.purple, 'LineWidth', 1.3);
plot(ax, c9.years, c9.rho2(4, :), 'o', 'Color', pal.aqua, 'MarkerSize', 4, 'LineWidth', 0.9);
plot(ax, [100 300], c9.long_rho2_legacy(100) * [1 1/3], ':', 'Color', pal.ink, 'LineWidth', 1.0);
plot(ax, [100 300], c9.long_rho2_closure(100) * [1 3], ':', 'Color', pal.ink, 'LineWidth', 1.0);
set(ax, 'XScale', 'log', 'YScale', 'log', 'XLim', [1 300], 'XTick', [1 10 100], 'YLim', [0.01 3e3], 'YTick', [0.01 1 100]);
finishAxes(ax, 'Record (yr)', '\rho^2 of the pumping E', false); ttl(ax, 'Transient against persistent'); panelLabel(ax, 'c', 1.15);
text(ax, 150, c9.long_rho2_legacy(150) * 2.2, 'n^{-1}', 'FontName', fontName(), 'FontSize', fs(8));
text(ax, 150, c9.long_rho2_closure(150) * 0.25, 'n', 'FontName', fontName(), 'FontSize', fs(8));
say(lg, '%s: (c) legacy peak %.3f at %d yr, late slope %.3f; closure late slope %.3f; filter against batch %.1e\n', nm, ...
    c9.peak_rho2_E, c9.peak_year_E, c9.slope_legacy_late, c9.slope_closure_late, c9.kf_check);
items = {legendItem('line', '\rho^2 = cos^2\vartheta SNR', pal.orange, '-', 1.3), legendItem('marker', '\rho^2 exact', 'w', 'o', 4.5, pal.orange), ...
         legendItem('line', 'Price \Pi', pal.blue, '-', 1.3), legendItem('line', '1/sin^2\vartheta', pal.blue, '--', 1.1), ...
         legendItem('marker', 'E | hat 2 km', pal.blue, 'o', 5, pal.blue), legendItem('marker', 'E | all hats', pal.purple, 's', 5, pal.purple), ...
         legendItem('marker', 'Sea offset | hat 1 km', pal.aqua, 'd', 5, pal.aqua), legendItem('marker', '(Sea offset, E) | hats', pal.orange, '^', 5, pal.orange), ...
         legendItem('marker', '\deltaR | c_u', pal.ink, 'v', 5, pal.ink), legendItem('line', 'Legacy omitted', pal.aqua, '-', 1.3), ...
         legendItem('line', 'Closure omitted', pal.purple, '-', 1.3), legendItem('marker', 'Batch law', 'w', 'o', 4, pal.aqua)};
drawLegendAuto(fig, 1.0, 6.05, items, 3);
saveFigure(fig, out, nm, lg);
end

function figDesign(R, out, nm, lg)
% Proposition 4 and the design: (a) deception spectrum of the closure on 53 goals; (b) the worst goal on the
% initial heads; (c) a fifth piezometer along the aquifer; (d) other single measurements.
S = load(fullfile(R.out, 'deceive.mat')); D = S.R; pal = palette(); P = R.P;
fig = newFigure(16, 11.0);
ax = newAxes(fig, [1.45, 6.05, 3.8, 3.6]); ev = D.D7.eigs(1:8);
for k = 1:8
    v = max(ev(k), 1e-17);
    plot(ax, [k k], [1e-17 v], '-', 'Color', ifelse(k <= 4, pal.blue, pal.muted), 'LineWidth', 1.4);
    plot(ax, k, v, 'o', 'Color', ifelse(k <= 4, pal.blue, pal.muted), 'MarkerFaceColor', ifelse(k <= 4, pal.blue, pal.muted), 'MarkerSize', 4.5);
end
set(ax, 'YScale', 'log', 'XLim', [0.3 8.7], 'XTick', 1:8, 'YLim', [1e-17 1e4], 'YTick', [1e-16 1e-8 1 1e4]);
finishAxes(ax, 'Index', '\rho^2', false); ttl(ax, 'Spectrum, 53 goals'); panelLabel(ax, 'a', 1.15);
say(lg, '%s: (a) eigenvalues %s; above 1e-8 of the top %d; immune goal %.1e\n', nm, mat2str(ev, 4), sum(D.D7.eigs > 1e-8 * D.D7.eigs(1)), D.D7.immune_rho2);
ax = newAxes(fig, [6.55, 6.05, 4.0, 3.6]); xc = ((1:P.N) - 0.5) * P.L / P.N / 1000;
wl = D.D7.worst_head_loading; wl = wl / max(abs(wl));
plot(ax, [0 5], [0 0], '-', 'Color', pal.muted, 'LineWidth', 0.5);
stem(ax, xc, wl, 'Color', pal.blue, 'Marker', 'none', 'LineWidth', 1.0);
plot(ax, P.xobs / 1000, -1.15 * ones(1, 4), '^', 'Color', pal.ink, 'MarkerFaceColor', pal.ink, 'MarkerSize', 4.5);
plot(ax, P.xw / 1000, -1.15, 'v', 'Color', pal.orange, 'MarkerFaceColor', pal.orange, 'MarkerSize', 5);
set(ax, 'XLim', [0 5], 'XTick', 0:1:5, 'YLim', [-1.25 1.1], 'YTick', -1:0.5:1);
finishAxes(ax, 'Distance from the sea (km)', 'Loading (scaled)', false); ttl(ax, 'Worst goal: initial-head part'); panelLabel(ax, 'b', 1.15);
say(lg, '%s: (b) worst goal rho^2 %.3f; loadings on legacy, sea offset, E (of the unit vector) %s\n', nm, D.D7.worst_rho2, mat2str(D.D7.worst_other, 3));
ax = newAxes(fig, [11.85, 6.05, 4.0, 3.6]); d8 = D.D8; pz = d8.piezo; x = d8.x / 1000;
ok = ~isnan(pz.sd_reduced);
plot(ax, x(ok), pz.sd_reduced(ok), '-', 'Color', pal.purple, 'LineWidth', 1.3);
plot(ax, x(ok), pz.rmse_true(ok), '--', 'Color', pal.orange, 'LineWidth', 1.3);
plot(ax, x(ok), pz.sd_honest(ok), '-.', 'Color', pal.ink, 'LineWidth', 1.3);
plot(ax, P.xobs / 1000, 1.2 * ones(1, 4), '^', 'Color', pal.ink, 'MarkerFaceColor', pal.ink, 'MarkerSize', 4.5);
plot(ax, P.xw / 1000, 1.2, 'v', 'Color', pal.orange, 'MarkerFaceColor', pal.orange, 'MarkerSize', 5);
set(ax, 'YScale', 'log', 'XLim', [0 5], 'XTick', 0:1:5, 'YLim', [1 200], 'YTick', [1 10 100]);
finishAxes(ax, 'Fifth piezometer (km)', 'E (m^3/d per km)', false); ttl(ax, 'A fifth piezometer'); panelLabel(ax, 'c', 1.15);
[~, i1] = min(pz.sd_reduced); [~, i2] = min(pz.rmse_true); [~, i3] = min(pz.sd_honest);
say(lg, '%s: (c) best reported at %.2f km (%.2f), best true at %.2f km (%.2f), best honest at %.2f km (%.2f)\n', nm, x(i1), pz.sd_reduced(i1), x(i2), pz.rmse_true(i2), x(i3), pz.sd_honest(i3));
ax = newAxes(fig, [4.3, 1.25, 11.55, 3.55]); C = d8.cands; nc = numel(C.name);
map = {'none', 'Nothing added'; 'meter', 'Meter of E (sd 30)'; 'plot th0', 'Recharge plot, hat at 1 km'; ...
       'plot th1', 'Recharge plot, hat at 2 km'; 'plot th2', 'Recharge plot, hat at 3 km'; 'plot th3', 'Recharge plot, hat at 4 km'; ...
       'tide gauge', 'Tide gauge'};
lab = C.name;
for c = 1:nc
    j = find(strcmp(map(:, 1), lab{c}));
    if ~isempty(j), lab{c} = map{j, 2}; else, lab{c} = regexprep(lab{c}, 'piezometer (\d+) m', 'Piezometer at $1 m'); end
end
for c = 1:nc
    yy = nc - c + 1;
    plot(ax, [C.sd_reduced(c) C.rmse_true(c)], [yy yy], '-', 'Color', pal.grid, 'LineWidth', 1.0);
    plot(ax, C.sd_reduced(c), yy, 'o', 'Color', pal.purple, 'MarkerFaceColor', pal.purple, 'MarkerSize', 5);
    plot(ax, C.rmse_true(c), yy, 's', 'Color', pal.orange, 'MarkerFaceColor', pal.orange, 'MarkerSize', 5);
    plot(ax, C.sd_honest(c), yy, 'd', 'Color', pal.ink, 'MarkerFaceColor', 'w', 'MarkerSize', 5, 'LineWidth', 1.0);
    text(ax, 0.8, yy, lab{c}, 'FontName', fontName(), 'FontSize', fs(8), 'HorizontalAlignment', 'right', 'VerticalAlignment', 'middle');
    say(lg, '%s: (d) %-20s reported %.2f, true %.2f, honest %.2f\n', nm, C.name{c}, C.sd_reduced(c), C.rmse_true(c), C.sd_honest(c));
end
set(ax, 'XScale', 'log', 'XLim', [1 200], 'XTick', [1 10 100], 'YLim', [0.4 nc + 0.6], 'YTick', [], 'YColor', 'w');
finishAxes(ax, 'E after 10 years (m^3/d per km of coast)', '', false); ttl(ax, 'One added measurement'); panelLabel(ax, 'd', 4.1);
items = {lm(legendItem('linemarker', 'Reported sd, reduced analyst', pal.purple, '-', 1.3), 'o', pal.purple), ...
         lm(legendItem('linemarker', 'True error, reduced analyst', pal.orange, '--', 1.3), 's', pal.orange), ...
         lm(legendItem('linemarker', 'Honest sd', pal.ink, '-.', 1.3), 'd', 'w'), ...
         legendItem('marker', 'Piezometers', pal.ink, '^', 4.5, pal.ink), legendItem('marker', 'Supply well', pal.orange, 'v', 5, pal.orange)};
drawLegendAuto(fig, 1.0, 10.15, items, 2);
saveFigure(fig, out, nm, lg);
end

function figResidual(R, out, nm, lg)
% Proposition 5: (a) the residual statistic of the reduced analyst for E after ten years, without and with
% the omitted closure, standardized by its null mean and standard deviation; (b) the standardized error of
% the reduced estimate of E against the same statistic, twin by twin.
S = load(fullfile(R.out, 'residual_twins.mat')); T = S.tw; pal = palette();
S = load(fullfile(R.out, 'residual.mat')); Rr = S.R;
u0 = (T.q0 - T.N) / T.sd_chi; u1 = (T.q1 - T.N) / T.sd_chi; uc = (T.crit - T.N) / T.sd_chi;
fig = newFigure(16, 7.3);
ax = newAxes(fig, [1.25, 1.45, 6.3, 4.1]);
ed = -4:0.5:16; c0 = histc(u0, ed) / numel(u0) / 0.5; c1 = histc(u1, ed) / numel(u1) / 0.5;
stairs(ax, ed, c0, '-', 'Color', pal.ink, 'LineWidth', 1.2);
stairs(ax, ed, c1, '-', 'Color', pal.orange, 'LineWidth', 1.3);
plot(ax, uc * [1 1], [0 0.45], ':', 'Color', pal.blue, 'LineWidth', 1.2);
set(ax, 'XLim', [-4 16], 'XTick', -4:4:16, 'YLim', [0 0.45], 'YTick', 0:0.1:0.4);
xl = ['Residual statistic (|r|^2 ', minusSign(), ' N) / (2N)^{1/2}'];
finishAxes(ax, xl, 'Density', false); ttl(ax, 'What the residuals see');
panelLabel(ax, 'a', 1.15);
say(lg, '%s: (a) mean statistic without %.3f, with %.3f (predicted %.3f); size %.3f, power %.3f; share beyond 16: %.4f\n', nm, mean(u0), mean(u1), ...
    Rr.excess_over_sd, Rr.size_mc, Rr.power_mc, mean(u1 > 16));
ax = newAxes(fig, [9.25, 1.45, 6.3, 4.1]);
patch('Parent', ax, 'XData', [-4 16 16 -4], 'YData', T.z90 * [-1 -1 1 1], 'FaceColor', pal.grid, 'EdgeColor', 'none');
k = 1:4:numel(u1); ps = T.q1(k) <= T.crit;
plot(ax, u1(k(ps)), T.Z1(k(ps)), 'o', 'Color', pal.blue, 'MarkerSize', 3, 'LineWidth', 0.6);
plot(ax, u1(k(~ps)), T.Z1(k(~ps)), 's', 'Color', pal.orange, 'MarkerSize', 3, 'LineWidth', 0.6);
plot(ax, uc * [1 1], [-60 60], ':', 'Color', pal.blue, 'LineWidth', 1.2);
set(ax, 'XLim', [-4 16], 'XTick', -4:4:16, 'YLim', [-60 60], 'YTick', -60:20:60);
finishAxes(ax, xl, 'Standardized error of E', false); ttl(ax, 'Error against residual');
panelLabel(ax, 'b', 1.15);
say(lg, '%s: (b) %d of %d twins drawn; passed %.3f; missed among passed %.4f, among rejected %.4f; corr %.3f; max |Z| passed %.1f\n', ...
    nm, numel(k), numel(u1), Rr.pass_share, Rr.miss_given_pass, Rr.miss_given_reject, Rr.corr_Z2_q, Rr.max_absZ_pass);
items = {legendItem('line', 'Truth without the omitted terms', pal.ink, '-', 1.2), legendItem('line', 'Truth with the omitted terms', pal.orange, '-', 1.3), ...
         legendItem('line', 'Critical value of the 5% test', pal.blue, ':', 1.2), legendItem('marker', 'Twin passes the test', 'w', 'o', 4, pal.blue), ...
         legendItem('marker', 'Twin fails the test', 'w', 's', 4, pal.orange), legendItem('patch', 'Nominal 90% interval', pal.grid, '', 0, 'none')};
drawLegendAuto(fig, 1.0, 6.05, items, 2);
saveFigure(fig, out, nm, lg);
end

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
say(lg, 'saved %s\n', png);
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
