%YG_TABLES  Prints every numerical table of the article from res/years.json to res/tables/<name>.txt.
%   Each file holds the rows and columns of one table of the article, with the numbers rounded as the
%   article prints them. Columns are separated by ' | '; the line of dashes ends the header.
%   Run after yg_setup:
%       yg_setup; yg_tables

here = fileparts(mfilename('fullpath'));
R = jsondecode(fileread(fullfile(here, 'res', 'years.json')));
odir = fullfile(here, 'res', 'tables');
if ~exist(odir, 'dir'), mkdir(odir); end
Js = R.base.Jstar;

% ---------------------------------------------------------------------------------------- number formats
% the number formats of the article; scientific notation is written 5.2e-17
iif = @(c, a, b) [a(1:end * c), b(1:end * ~c)];              % string a if c, else string b
ex10 = @(x) floor(log10(abs(x) + (x == 0)));                 % decimal exponent (0 for zero)
fx = @(x, d) sprintf('%.*f', d, x);                          % fixed decimals
pc = @(x, d) [fx(100 * x, d), '%'];                          % fraction as a percentage
sgk = @(x, n) n - 1 - ex10(x);                               % decimals for n significant digits
sgr = @(x, k) x + (k < 0) * (round(x * 10 ^ k) / 10 ^ k - x); % rounded to tens, hundreds... when k < 0
sig = @(x, n) iif(x == 0, '0', fx(sgr(x, sgk(x, n)), max(sgk(x, n), 0)));
mant = @(x) x / 10 ^ ex10(x);                                % mantissa in [1, 10)
up = @(x, d) round(abs(mant(x)) * 10 ^ d) / 10 ^ d >= 10;    % the mantissa rounds up to 10
sci = @(x, d) iif(x == 0, '0', sprintf('%.*fe%d', d, mant(x) / 10 ^ up(x, d), ex10(x) + up(x, d)));
thou = @(x) iif(abs(x) < 9999.5, fx(x, 0), regexprep(fx(x, 0), '(\d)(?=(\d{3})+$)', '$1 '));
pct = @(x, d) iif(abs(100 * x) < 0.01, [sci(100 * x, 1), '%'], pc(x, d));          % percentages of the tables of Sections 6-9
num = @(x) iif(abs(x) < 0.01 || abs(x) >= 1000, sci(x, 1), sig(x, 2));            % other numbers of those tables
share = @(x) iif(abs(x) < 1e-12, '0', iif(abs(100 * x) < 1, [sig(100 * x, 2), '%'], pc(x, 1)));
pm = @(a, b) [a, ' +- ', b];                                 % mean +- error
lab = @(map, s) [map{strcmp(map(:, 1), s), 2}, s(1:end * ~any(strcmp(map(:, 1), s)))];   % label of a name
T = struct('key', {}, 'title', {}, 'head', {}, 'rows', {});

% ---------------------------------------------------------------------------------------- tlin
names = {'operators, optimal gain, e sd 0.1', 'careful operators, g=1, sd_e=0.1'
    'operators, 0.8 x gain, e sd 0.1', 'operators with g=0.8, sd_e=0.1'
    'operators, 0.4 x gain (timid), e sd 0.1', 'timid operators, g=0.4, sd_e=0.1'
    'optimal gain + white dither sd 0.10', 'careful operators plus white dither, sd_d=0.1'
    'optimal gain + AR(1) dither sd 0.10, phi 0.9', 'careful operators plus dither, sd_d=0.1, phi=0.9'
    'optimal gain + AR(1) dither sd 0.10, phi 0.98', 'careful operators plus dither, sd_d=0.1, phi=0.98'
    '0.8 x gain + white dither sd 0.10', 'operators with g=0.8 plus white dither, sd_d=0.1'
    '0.8 x gain + AR(1) dither sd 0.10, phi 0.98', 'operators with g=0.8 plus dither, sd_d=0.1, phi=0.98'
    'operators'' model with clay retention 0.95', 'operators whose model has clay retention 0.95'
    'plug-in rule of the model 0.9 theta*', 'optimal rule of the model 0.9 theta_0 (phys4)'};
L = R.E1.lin; if ~iscell(L), L = num2cell(L); end
rows = cell(numel(L), 5);
for i = 1:numel(L)
    x = L{i};
    rows(i, :) = {lab(names, x.name), fx(x.J, 5), fx(100 * x.excess / Js, 4), fx(100 * x.identity / Js, 4), ...
        iif(x.gap == 0, '0', sci(abs(x.gap), 1))};
end
T(end + 1) = struct('key', 'tlin', 'title', sprintf(['Excess cost of linear rules, exact (Stein equations); ' ...
    'J* = %s, excess and identity in %% of J*'], fx(Js, 5)), ...
    'head', {{'Rule', 'J(pi)', 'J(pi)-J*', 'Identity', 'Difference'}}, 'rows', {rows});

% ---------------------------------------------------------------------------------------- tnl
names = {'pump capacity: optimal rule clipped at +-1.5 sd', ...
    'pump capacity: optimal rule clipped at +-1.5 sd of its rate'
    'trigger: act only when salinity estimate > 0.5 sd', ...
    'trigger: act only when the estimated salinity exceeds 0.5 of its sd'
    'cubic operators: q = -K o - 0.3 (K o)^3', 'cubic rule q = -Ko - 0.3 (Ko)^3'
    'optimal rule + Laplace noise, sd 0.1', 'optimal rule plus Laplace noise, sd 0.1'
    'optimal rule + uniform noise, sd 0.1', 'optimal rule plus uniform noise, sd 0.1'
    'pump capacity: optimal rule clipped at +-2.5 sd', 'pump capacity: optimal rule clipped at +-2.5 sd of its rate'
    'cubic operators: q = -K o - 0.03 (K o)^3', 'cubic rule q = -Ko - 0.03 (Ko)^3'};
L = R.E1.nl; if ~iscell(L), L = num2cell(L); end
rows = cell(numel(L), 4);
for i = 1:numel(L)
    x = L{i};
    rows(i, :) = {lab(names, x.name), pm(fx(100 * x.paired_mean, 3), fx(100 * x.paired_se, 3)), ...
        pm(fx(100 * x.ident_mean, 3), fx(100 * x.ident_se, 3)), fx(x.var_ratio, 1)};
end
T(end + 1) = struct('key', 'tnl', 'title', ['Excess cost of non-linear rules (% of J*, mean +- standard error, ' ...
    '200 chains of 2400 months)'], 'head', {{'Rule', 'Paired runs', 'Identity', 'Variance ratio'}}, 'rows', {rows});

% ---------------------------------------------------------------------------------------- tyears
t = R.E2.tab; rows = cell(size(t, 1), 7);
for i = 1:size(t, 1)
    r = t(i, :);
    rows(i, :) = {fx(r(1), 1), fx(r(2), 2), fx(100 * r(3), 1), fx(r(4), 1), fx(r(5), 0), fx(r(6), 1), fx(r(7), 0)};
end
T(end + 1) = struct('key', 'tyears', 'title', 'Years of logs for a mean excess cost of 1% and 0.1% of J*', ...
    'head', {{'g', 'sd_e', 'Loss of the operators (%)', 'Years: phys4, 1%', 'phys4, 0.1%', 'phys8, 1%', ...
    'phys8, 0.1%'}}, 'rows', {rows});

% ---------------------------------------------------------------------------------------- tmc
t = R.E3.phys4.tab; rows = cell(size(t, 1), 7);
for i = 1:size(t, 1)
    r = t(i, :);                       % N, reps, converged, unstable, mean, N x mean, se, ratio, median, q90
    rows(i, :) = {fx(r(1) / 12, 0), pc(r(4), 1), pc(r(5), 2), pm(fx(r(6), 2), fx(r(7), 2)), fx(r(8), 2), ...
        fx(r(9), 2), iif(isfinite(r(10)), fx(r(10), 2), '-')};
end
lq = R.E3.phys4.lim_q;
T(end + 1) = struct('key', 'tmc', 'title', sprintf(['The likelihood learner (phys4) against the floor F = %s; ' ...
    'limit law: median %s, 90%% quantile %s'], fx(R.E2.phys4.F, 3), fx(lq(1), 3), fx(lq(2), 3)), ...
    'head', {{'Years', 'Unstable', 'Mean excess', 'N x mean', 'Ratio to F', 'Median', '90%'}}, 'rows', {rows});

% ---------------------------------------------------------------------------------------- tcover
t = R.E4.eq; rows = cell(size(t, 1), 6);
for i = 1:size(t, 1)
    r = t(i, :);
    rows(i, :) = {pc(r(1), 1), fx(r(2), 3), fx(r(3), 2), fx(r(4), 2), fx(r(5), 2), fx(r(6), 2)};
end
T(end + 1) = struct('key', 'tcover', 'title', sprintf(['Years of logs for a mean excess of 1%% (phys4) at an ' ...
    'extra cost of the operators; without extra cost: %s years'], fx(R.E4.years1, 2)), ...
    'head', {{'Extra cost', 'g', 'Years: gain factor', 'Steepest', 'White', 'phi=0.98'}}, 'rows', {rows});

% ---------------------------------------------------------------------------------------- tnet
names = {'head + sentinel chloride (baseline)', 'baseline: head and sentinel chloride'
    'sentinel chloride noise halved', 'chloride noise halved'
    'head noise 0.02', 'head noise 0.02'
    'toe reading logged (sd 0.1)', 'toe reading (sd 0.1)'
    'second sentinel seeing more clay salt', 'second sentinel, more clay salt'
    'soil-moisture probe (sd 0.1)', 'soil-moisture probe (sd 0.1)'
    'clay piezometer: salt in the clays (sd 0.05)', 'clay piezometer (sd 0.05)'};
L = R.E5.nets; if ~iscell(L), L = num2cell(L); end
nn = cellfun(@(x) x.name, L, 'UniformOutput', false); rows = cell(size(names, 1), 6);
for i = 1:size(names, 1)
    n = L{strcmp(nn, names{i, 1})};
    rows(i, :) = {names{i, 2}, fx(n.Jstar, 4), fx(n.F, 3), fx(n.years1, 1), fx(n.E120, 4), fx(n.E360, 4)};
end
T(end + 1) = struct('key', 'tnet', 'title', 'Monitoring networks judged by the floor (phys4, careful operators)', ...
    'head', {{'Network', 'J*_m', 'F_m', 'Years', 'G_120', 'G_360'}}, 'rows', {rows});

% ---------------------------------------------------------------------------------------- tcost
names = {'sentinel chloride record + pumping (logged cost)', 'logged cost, y_Cl^2 + R q^2'
    'salinity of the capture zone (X + 0.5c)^2', 'salinity of the capture zone, (X + 0.5c)^2'
    'coastal head h^2', 'coastal head, h^2'
    'pumping q^2', 'pumping rate, q^2'
    'soil moisture m^2', 'soil moisture, m^2'
    'clay salt c^2', 'clay salt, c^2'
    'toe X^2', 'toe of the wedge, X^2'};
L = R.E6.costs; if ~iscell(L), L = num2cell(L); end
rows = cell(numel(L), 3);
for i = 1:numel(L)
    rows(i, :) = {lab(names, L{i}.name), fx(L{i}.tau, 2), share(L{i}.slow_share)};
end
T(end + 1) = struct('key', 'tcost', 'title', sprintf(['Integrated autocorrelation time tau of seven costs ' ...
    '(careful operators; relaxation time %s months)'], fx(R.E6.base.trel, 1)), ...
    'head', {{'Cost', 'tau', 'Share of the slowest mode'}}, 'rows', {rows});

% ---------------------------------------------------------------------------------------- ttail
t = R.E7.tab; rows = cell(size(t, 1), 6);
for i = 1:size(t, 1)
    r = t(i, :);                       % p, z_p, tau_p, ..., model-free years, physics years, ratio
    if r(1) < 5e-4
        p = sci(r(1), 0);              % printed as a power of ten
    elseif r(1) < 0.1
        p = regexprep(fx(r(1), 3), '\.?0+$', '');
    else
        p = fx(r(1), 1);
    end
    rows(i, :) = {p, fx(r(2), 2), fx(r(3), 2), thou(r(6)), fx(r(7), 0), fx(r(8), 1)};
end
T(end + 1) = struct('key', 'ttail', 'title', ['Years of logs to learn the chloride level exceeded in a fraction ' ...
    'p of the months to +-5% (95%)'], 'head', {{'p', 'z_p', 'tau_p', 'Years: model-free', 'Physics', 'Ratio'}}, ...
    'rows', {rows});

% ---------------------------------------------------------------------------------------- twin
g = R.E8.grid; g = g(g(:, 1) == 0, :);                    % current reading: [0, n_a, n_b, J, excess, ...]
rows = cell(5, 6);
for na = 0:4
    rows{na + 1, 1} = sprintf('%d', na);
    for nb = 1:5
        v = 100 * g(g(:, 2) == na & g(:, 3) == nb, 5);
        rows{na + 1, nb + 1} = iif(abs(v) < 1e-7, '0', iif(v < 0.01, sci(v, 1), sig(v, 3)));
    end
end
T(end + 1) = struct('key', 'twin', 'title', sprintf(['Excess cost (%% of J*) of the best linear rule on n_a ' ...
    'past rates and n_b readings; without the current reading: %s'], pc((R.E8.Jdel - Js) / Js, 2)), ...
    'head', {{'n_a', 'n_b=1', 'n_b=2', 'n_b=3', 'n_b=4', 'n_b=5'}}, 'rows', {rows});

% ---------------------------------------------------------------------------------------- tland
E10 = R.E10;
lw = {'w5', 'four rates, four readings'; 'w1', 'four rates, five readings'; 'w2', 'four rates, four past readings'
    'w6', 'three rates, four readings'; 'w3', 'two rates, three readings'; 'w4', 'one rate, two readings'};
lw = lw(isfield(E10, lw(:, 1)), :);
rows = cell(size(lw, 1), 7);
for i = 1:size(lw, 1)
    w = E10.(lw{i, 1});
    cnt = w.count; lr = w.lim_rel; hm = w.hess_minmax;
    if ~isvector(hm), hm = hm(1, :); end                   % extreme eigenvalues at the best limit
    other = '-';
    if numel(cnt) > 1
        other = strjoin(arrayfun(@(k) sprintf('%d at %s', cnt(k), sig(100 * lr(k), 2)), 2:numel(cnt), ...
            'UniformOutput', false), '; ');
    end
    gap = w.ex_med(end) - lr(1);                           % median gap to the best limit after 1500 steps
    rows(i, :) = {lw{i, 2}, sprintf('%d/100', cnt(1)), iif(abs(lr(1)) < 1e-10, '0', sig(100 * lr(1), 3)), ...
        other, [num(hm(1)), '; ', num(hm(2))], num(w.pl_min), iif(gap > 1e-9, pct(gap, 1), '0')};
end
T(end + 1) = struct('key', 'tland', 'title', ['Gradient descent over linear window rules from 100 random ' ...
    'stabilising starts per window'], 'head', {{'Window', 'Best limit', 'Excess (%)', 'Other limits (%)', ...
    'Hessian eigenvalues', 'Gradient ratio', 'Gap at 1500'}}, 'rows', {rows});

% ---------------------------------------------------------------------------------------- tdeep
% E9.tab: 1 true world, 2 N, 3 rep, 4 current reading, 5 seed, 6 approximation, 7 estimation,
% 8 optimisation (world), 9 se, 10 total, 11 se, 12 total direct, 13 se direct, ...
% E9b.netw: 1 true world, 2 N, 3 seed, 4 optimisation, 5 difference, 6 R2, 7 R2 hidden, 8 R2 white, 9 R2 slow
t = R.E9.tab; nw = R.E9b.netw;
cur = t(t(:, 4) == 1, :);
truth = sortrows(cur(cur(:, 1) == 1, :), 5);
dele = t(find(t(:, 4) == 0, 1), :);
sel = truth; sel(end + 1, :) = dele;
for N = [120, 600, 2400]
    sel = [sel; sortrows(cur(cur(:, 1) == 0 & cur(:, 2) == N, :), 3)]; %#ok<AGROW>
end
rows = cell(size(sel, 1), 10);
for i = 1:size(sel, 1)
    r = sel(i, :);
    if r(1) == 1
        world = 'Aquifer'; rn = iif(r(4) == 0, 'd', sprintf('%d', r(5)));
    else
        world = sprintf('%d years', floor(r(2) / 12)); rn = sprintf('%d', r(3));
    end
    m = [];
    if r(4) == 1, m = nw(nw(:, 1) == r(1) & nw(:, 2) == r(2) & nw(:, 3) == r(5), :); end
    if isempty(m), r2 = '-'; dr2 = '-'; else, r2 = fx(m(1, 6), 3); dr2 = fx(m(1, 6) - m(1, 8), 3); end
    rows(i, :) = {world, rn, iif(abs(r(6)) < 1e-12, '0', fx(100 * r(6), 2)), ...
        iif(abs(r(7)) < 1e-12, '0', fx(100 * r(7), 2)), fx(100 * (r(8) - r(6)), 2), ...
        fx(100 * (r(10) - r(7) - r(8)), 2), pm(fx(100 * r(10), 2), fx(196 * r(11), 2)), ...
        pm(fx(100 * r(12), 2), fx(196 * r(13), 2)), r2, dr2};
end
T(end + 1) = struct('key', 'tdeep', 'title', ['The errors of deep agents (% of J*) by training world and run; ' ...
    'totals +- 1.96 standard errors; run d without the current reading'], 'head', {{'World', 'Run', ...
    'Approx.', 'Estim.', 'Optim.', 'Interact.', 'Certificate', 'Direct', 'R2', 'dR2'}}, 'rows', {rows});

% ---------------------------------------------------------------------------------------- write
for k = 1:numel(T)
    C = [T(k).head; T(k).rows];
    wd = max(cellfun(@numel, C), [], 1);
    fid = fopen(fullfile(odir, [T(k).key, '.txt']), 'w');
    fprintf(fid, 'Table %s. %s\n', T(k).key, T(k).title);
    for i = 1:size(C, 1)
        ln = strjoin(arrayfun(@(j) sprintf('%-*s', wd(j), C{i, j}), 1:size(C, 2), 'UniformOutput', false), ' | ');
        fprintf(fid, '%s\n', deblank(ln));
        if i == 1, fprintf(fid, '%s\n', repmat('-', 1, numel(deblank(ln)))); end
    end
    fclose(fid);
end
fprintf('%d tables written to %s\n', numel(T), odir);
