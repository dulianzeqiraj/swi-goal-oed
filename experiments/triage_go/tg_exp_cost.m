function R = tg_exp_cost()
%TG_EXP_COST  Experiment E5: what a wrong triage costs the goals (Theorem 5 (i) and (ii)).
%
%   Window of 60 daily readings, anomaly with onset on day 11 at its nominal amplitude, goals at the end of
%   the window (head 50 m from the sea, sea level, recharge anomaly, abstraction). With the gain of a goal
%   k_g = Cov(gamma, y) Sigma^-1, the effect g_A of a unit anomaly A on the goal (zero for a fault) and
%   kappa_B = s2_B / (1 + s2_B q_B):
%     ignored     the normal estimate k_g y has the bias a k_g f_A and keeps its reported variance; the
%                 coverage of its 90 % interval is Phi(z - b/s) - Phi(-z - b/s);
%     read as B   the estimate under the anomaly B, k_g y + (g_B - k_g f_B) kappa_B f_B' Sigma^-1 y, has the bias
%                 a [(k_g f_A - g_A) + (g_B - k_g f_B) kappa_B f_B' Sigma^-1 f_A];
%     right       B = A: the bias a (k_g f_A - g_A) / (1 + s2_A q_A) vanishes as the information grows.
%   Each case is checked against 60 000 twins of the full state-space model. Writes out/cost.mat.

    here = tg_setup(); P = tg_par(); tic;
    lg = fopen(fullfile(here, 'out', 'log_cost.txt'), 'w');
    say = @(varargin) fprintf_both(lg, varargin{:});
    n = P.win_days; t0 = 11; nom = tg_nominal(P); z90 = mg_ninv(0.95);
    Z = tg_system(P, struct('sensors', true)); W = tg_window(Z, n); D = W.D; m = Z.m; V = Z.V;
    [odds, s2] = tg_priors(P, D); %#ok<ASGLU>
    % gains of the goals at the end of the window: Cov(gamma, y_k) = V' F^(n-k) Pi_k H'
    Pi = cell(n, 1); C = Z.P0;
    for k = 1:n, C = Z.F * C * Z.F' + Z.Qd; Pi{k} = C; end
    Cgy = zeros(4, n * m); Fp = eye(Z.N);
    for k = n:-1:1
        Cgy(:, (k - 1) * m + (1:m)) = (V' * Fp) * Pi{k} * Z.H';
        Fp = Fp * Z.F;
    end
    Kg = Cgy / W.Sigma; vg = diag(V' * Pi{n} * V)' - sum(Kg .* Cgy, 2)';      % normal posterior variance
    sd0 = sqrt(vg);
    col = @(ty, i) find(strcmp(D.type, ty) & D.sensor == i & D.tau == t0);
    effect = @(ty) goal_effect(Z, ty, n, t0);
    cases = {'offset', 1, '', 0; 'drift', 3, '', 0; 'spike', 1, '', 0; ...
             'surge', 0, 'offset', 1; 'Ejump', 0, 'drift', 2; 'drought', 0, 'drift', 3; ...
             'surge', 0, 'surge', 0; 'Ejump', 0, 'Ejump', 0; 'drought', 0, 'drought', 0};
    Lq = mg_factor(Z.Qd); L0 = mg_factor(Z.P0); ntw = 60000;
    for c = 1:size(cases, 1)
        tyA = cases{c, 1}; iA = cases{c, 2}; tyB = cases{c, 3}; iB = cases{c, 4};
        jA = col(tyA, iA); fA = D.F(:, jA); a = nom.(tyA); gA = effect(tyA);
        if isempty(tyB)
            bias = a * (Kg * fA)'; lab = 'ignored'; kB = []; gB = zeros(4, 1); fB = [];
        else
            jB = col(tyB, iB); fB = D.F(:, jB); gB = effect(tyB);
            kapB = s2(jB) / (1 + s2(jB) * W.q(jB)); kB = kapB * (W.Sigma \ fB);
            bias = a * ((Kg * fA - gA) + (gB - Kg * fB) * (kB' * fA))';
            if strcmp(tyA, tyB), lab = 'right'; else, lab = 'read as'; end
        end
        % twins of the full model
        randn('seed', 70 + c);
        [Y, G] = twins(Z, L0, Lq, n, ntw, tyA, iA, a, t0, V);
        est = Kg * Y;
        if ~isempty(tyB), est = est + (gB - Kg * fB) * (kB' * Y); end
        err = est - G; bmc = mean(err, 2)'; se = std(err, 0, 2)' / sqrt(ntw);
        cov_th = mg_ncdf(z90 - bias ./ sd0) - mg_ncdf(-z90 - bias ./ sd0);
        cov_mc = mean(abs(err) <= z90 * sd0', 2)';
        R.case(c) = struct('true', lab_of(tyA, iA), 'rule', lab, 'read', lab_of(tyB, iB), 'amp', a, ...
                           'bias', bias, 'bias_mc', bmc, 'se', se, 'sd_normal', sd0, 'effect', gA', ...
                           'cov_normal_th', cov_th, 'cov_normal_mc', cov_mc);
        say('E5 %-9s %-7s %-9s: bias [h50 sea rech E] %s, twins %s (se %s); effect of the anomaly %s; normal sd %s\n', ...
            lab_of(tyA, iA), lab, lab_of(tyB, iB), mat2str(bias, 4), mat2str(bmc, 4), mat2str(se, 2), mat2str(gA', 4), mat2str(sd0, 3));
        if isempty(tyB)
            say('      coverage of the normal 90%% interval: theory %s, twins %s\n', mat2str(cov_th, 3), mat2str(cov_mc, 3));
        end
    end
    R.sd_normal = sd0; R.seconds = toc; fclose(lg);
    save(fullfile(here, 'out', 'cost.mat'), 'R');
end

function g = goal_effect(Z, ty, n, t0)
% Effect on the goals at the end of the window of a unit anomaly with onset t0 (zero for a sensor fault).
    g = zeros(4, 1);
    switch ty
        case 'surge', j = Z.j.surge;
        case 'drought', j = Z.j.drought;
        case 'Ejump', j = Z.j.E;
        otherwise, return;
    end
    e = zeros(Z.N, 1); e(j) = 1;
    for k = t0:n, e = Z.F * e; end
    g = Z.V' * e;
end

function [Y, G] = twins(Z, L0, Lq, n, ntw, ty, i, a, t0, V)
    X = L0 * randn(size(L0, 2), ntw); Y = zeros(n * Z.m, ntw);
    for k = 1:n
        if k == t0
            switch ty
                case 'surge', X(Z.j.surge, :) = X(Z.j.surge, :) + a;
                case 'drought', X(Z.j.drought, :) = X(Z.j.drought, :) + a;
                case 'Ejump', X(Z.j.E, :) = X(Z.j.E, :) + a;
                case 'offset', X(Z.j.b(i), :) = X(Z.j.b(i), :) + a;
                case 'drift', X(Z.j.d(i), :) = X(Z.j.d(i), :) + a;
            end
        end
        X = Z.F * X + Lq * randn(size(Lq, 2), ntw);
        y = Z.H * X + Z.sig .* randn(Z.m, ntw);
        if strcmp(ty, 'spike') && k == t0, y(i, :) = y(i, :) + a; end
        Y((k - 1) * Z.m + (1:Z.m), :) = y;
    end
    G = V' * X;
end

function s = lab_of(ty, i)
    if isempty(ty), s = '-'; elseif i == 0, s = ty; else, s = sprintf('%s P%d', ty, i); end
end

function fprintf_both(fid, varargin)
    fprintf(varargin{:}); fprintf(fid, varargin{:});
end
