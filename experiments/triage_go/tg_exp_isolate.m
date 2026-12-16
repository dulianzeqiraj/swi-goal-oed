function R = tg_exp_isolate()
%TG_EXP_ISOLATE  Experiment E3: can a storm, a drought or a step of abstraction be told from a faulty sensor
%(Theorem 2, Corollary 3, and the dictionary of Section 2).
%
%   Window of 60 daily readings of the four piezometers, normal model with the analysis covariance after a
%   year of daily data at its opening (tg_system). Every anomaly of the dictionary has the whitened signature
%   u = L^-1 f, Sigma = L L' (tg_window).
%   I1  Theorem 2: for pairs (true anomaly E at its nominal amplitude with onset on day 11, impostor F at the
%       onset that brings it closest to E), the probability that the generalized likelihood ratio between
%       the two picks F, against 200 000 twins of the whole data vector r = a u_E + w; the bounds
%       Phi(-delta sin(psi/2)) <= P <= 2 Phi(-delta sin(psi/2)).
%   I2  the whole dictionary (900 signatures): for every anomaly with onset on day 11 at its nominal
%       amplitude, the misclassification of the triage over the dictionary by the generalized likelihood
%       ratio and by the Bayes factors of Proposition 2 (20 000 twins), the closest impostor, its angle,
%       and the union bound sum_F 2 Phi(-delta sin(psi_F/2)) over the signatures of the other anomalies.
%   I3  Corollary 3: spike against offset of a piezometer that start on the same reading: angle against the
%       number n of readings from the onset, the white-noise value arccos(n^-1/2), and the readings needed
%       for a misclassification below 1 % for an offset of 0.10 m.
%   Writes out/isolate.mat.

    here = tg_setup(); P = tg_par(); tic;
    lg = fopen(fullfile(here, 'out', 'log_isolate.txt'), 'w');
    say = @(varargin) fprintf_both(lg, varargin{:});
    n = P.win_days; t0 = 11;
    Z = tg_system(P); W = tg_window(Z, n);
    D = W.D; U = W.U; q = W.q; J = numel(D.type);
    nom = tg_nominal(P);
    [odds, s2] = tg_priors(P, D);
    lab = arrayfun(@(j) labof(D, j), 1:J, 'UniformOutput', false);
    cls = classes(D);                                   % class (type and sensor) of every signature
    Un = U ./ sqrt(q);                                  % unit whitened signatures
    R.n = n; R.t0 = t0;
    % --------------------------------------------------------------------------------- I1: pairs, Theorem 2
    pairs = {'surge', 0, 'spike', 1; 'surge', 0, 'offset', 1; 'surge', 0, 'drift', 1; ...
             'drought', 0, 'Ejump', 0; 'drought', 0, 'drift', 3; 'Ejump', 0, 'offset', 2; ...
             'Ejump', 0, 'drift', 2; 'offset', 1, 'spike', 1; 'drift', 3, 'offset', 3};
    randn('seed', 31); ntw = 200000; nb = 20000;
    for p = 1:size(pairs, 1)
        jE = find(strcmp(D.type, pairs{p, 1}) & D.sensor == pairs{p, 2} & D.tau == t0);
        cand = find(strcmp(D.type, pairs{p, 3}) & D.sensor == pairs{p, 4});
        c = abs(Un(:, jE)' * Un(:, cand)); [cmax, ib] = max(c); jF = cand(ib);
        psi = acos(min(cmax, 1)); a = nom.(pairs{p, 1}); delta = abs(a) * sqrt(q(jE));
        [Pf, lo, hi] = tg_pmis(delta, psi);
        wrong = 0;
        for b = 1:ntw / nb
            r = a * U(:, jE) + randn(size(U, 1), nb);
            wrong = wrong + sum(abs(Un(:, jF)' * r) > abs(Un(:, jE)' * r));
        end
        Pmc = wrong / ntw; se = sqrt(Pf * (1 - Pf) / ntw);
        R.I1(p) = struct('true', lab{jE}, 'impostor', lab{jF}, 'tau_imp', D.tau(jF), 'amp', a, 'delta', delta, ...
                         'psi_deg', psi * 180 / pi, 'P_formula', Pf, 'P_mc', Pmc, 'se', se, 'lo', lo, 'hi', hi);
        say('I1 %-9s vs %-10s (onset %2d): delta %7.2f, psi %6.2f deg, P %.4g, MC %.4g (se %.1g), bounds [%.3g, %.3g]\n', ...
            lab{jE}, lab{jF}, D.tau(jF), delta, psi * 180 / pi, Pf, Pmc, se, lo, hi);
    end
    % ------------------------------------------------------------------------------ I2: the whole dictionary
    truth = {'surge', 0; 'drought', 0; 'Ejump', 0};
    for i = 1:Z.nobs, truth(end+1, :) = {'spike', i}; end
    for i = 1:Z.nobs, truth(end+1, :) = {'offset', i}; end
    for i = 1:Z.nobs, truth(end+1, :) = {'drift', i}; end
    ntw = 20000; nb = 5000; randn('seed', 32);
    ucl = unique(cls); ncl = numel(ucl);
    M = zeros(ncl, J); for c = 1:ncl, M(c, strcmp(cls, ucl{c})) = 1; end
    for t = 1:size(truth, 1)
        jE = find(strcmp(D.type, truth{t, 1}) & D.sensor == truth{t, 2} & D.tau == t0);
        a = nom.(truth{t, 1}); delta = abs(a) * sqrt(q(jE));
        other = ~strcmp(cls, cls{jE});
        c = abs(Un(:, jE)' * Un(:, other)); psi = acos(min(c, 1));
        [~, ~, hiF] = tg_pmis(delta, psi);
        [cmax, ib] = max(c); io = find(other); jF = io(ib);
        Pclose = tg_pmis(delta, acos(min(cmax, 1)));
        wg = 0; wb = 0; miss = 0;
        for b = 1:ntw / nb
            r = a * U(:, jE) + randn(size(U, 1), nb);
            z = U' * r;
            [~, jg] = max(z.^2 ./ q', [], 1);
            wg = wg + sum(~strcmp(cls(jg), cls{jE}));
            lB = -0.5 * log(1 + s2' .* q') + 0.5 * (s2' ./ (1 + s2' .* q')) .* z.^2 + log(odds');
            mx = max(lB, [], 1); pc = M * exp(lB - mx);                % posterior mass of each class (unnormalized)
            [~, cb] = max(pc, [], 1);
            wb = wb + sum(~strcmp(ucl(cb), cls{jE}));
        end
        R.I2(t) = struct('true', lab{jE}, 'amp', a, 'delta', delta, 'closest', lab{jF}, 'tau_closest', D.tau(jF), ...
                         'psi_deg', acos(min(cmax, 1)) * 180 / pi, 'P_closest', Pclose, 'union', min(1, sum(hiF)), ...
                         'P_glr', wg / ntw, 'P_bayes', wb / ntw);
        say('I2 %-9s a %7.3g delta %7.2f | closest %-10s (onset %2d) psi %6.2f deg P_pair %.3g | union %.3g | GLR %.4f Bayes %.4f\n', ...
            lab{jE}, a, delta, lab{jF}, D.tau(jF), R.I2(t).psi_deg, Pclose, R.I2(t).union, R.I2(t).P_glr, R.I2(t).P_bayes);
    end
    % ------------------------------------------------------------------------ I3: spike or onset, Corollary 3
    nn = 1:n - t0 + 1;
    for i = 1:Z.nobs
        js = find(strcmp(D.type, 'spike') & D.sensor == i & D.tau == t0);
        jo = find(strcmp(D.type, 'offset') & D.sensor == i & D.tau == t0);
        psi = zeros(size(nn)); qo = zeros(size(nn));
        for k = nn
            rows = 1:(t0 + k - 1) * Z.m;                         % readings up to day t0 + k - 1
            us = U(rows, js); uo = U(rows, jo);                  % leading block of L whitens the leading data
            psi(k) = acos(min(abs(us' * uo) / sqrt((us' * us) * (uo' * uo)), 1)); qo(k) = uo' * uo;
        end
        Pm = tg_pmis(nom.offset * sqrt(qo), psi);
        k1 = find(Pm < 0.01, 1);
        R.I3(i) = struct('sensor', i, 'n', nn, 'psi_deg', psi * 180 / pi, 'psi_white_deg', acos(1 ./ sqrt(nn)) * 180 / pi, ...
                         'P_mis', Pm, 'n_1pc', k1);
        say('I3 P%d: psi after 1, 2, 3, 5, 10 readings %s deg (white noise %s); offset 0.10 m told from a spike (P < 1%%) after %d readings\n', ...
            i, mat2str(psi([1 2 3 5 10]) * 180 / pi, 3), mat2str(acos(1 ./ sqrt([1 2 3 5 10])) * 180 / pi, 3), k1);
    end
    % ------------------------------------------------------------------ the angles between the classes
    ucls = unique(cls, 'stable'); A = zeros(numel(ucls));
    for c1 = 1:numel(ucls)
        j1 = find(strcmp(cls, ucls{c1}) & D.tau == t0);
        for c2 = 1:numel(ucls)
            j2 = find(strcmp(cls, ucls{c2}));
            A(c1, c2) = acos(min(max(abs(Un(:, j1)' * Un(:, j2))), 1)) * 180 / pi;
        end
    end
    R.angle_classes = ucls; R.angle_deg = A;
    R.seconds = toc; fclose(lg);
    save(fullfile(here, 'out', 'isolate.mat'), 'R');
end

function s = labof(D, j)
    if D.sensor(j) == 0, s = D.type{j}; else, s = sprintf('%s P%d', D.type{j}, D.sensor(j)); end
end

function c = classes(D)
    c = cell(1, numel(D.type));
    for j = 1:numel(D.type), c{j} = labof(D, j); end
end

function fprintf_both(fid, varargin)
    fprintf(varargin{:}); fprintf(fid, varargin{:});
end
