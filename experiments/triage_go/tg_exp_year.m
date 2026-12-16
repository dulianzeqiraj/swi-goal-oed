function R = tg_exp_year(net)
%TG_EXP_YEAR  Experiment E6: a stormy year read daily by four filters (Sections 4, 6 and 7 of the article).
%
%   R = TG_EXP_YEAR(net), net = 'piezo' (the four piezometers, default), 'gauge' (with a tide gauge) or
%   'design' (tide gauge and a fifth piezometer at P.x_witness, the witnesses of Section 6).
%   P.year.twins twins of TG_TRUTH (storms, a drought, an abstraction step, an offset of piezometer 1, a drift
%   of piezometer 3, spikes) are read by
%     kf        the Kalman filter of the normal model;
%     inflated  the best Gaussian stand-in for the jumps (TG_GAUSS with inflate = true);
%     clipped   the inflated filter with every whitened innovation clipped at P.year.clip (Huber);
%     triage    the triage filter (TG_TRIAGE).
%   For the goals (head 50 m from the sea, sea level, recharge anomaly, abstraction) the coverage of the
%   90 % intervals and the root mean square error, by phase: calm (before the first lasting anomaly and away
%   from storms), storm days (the first P.year.storm_days days of a storm), drought, after the abstraction
%   step, after the first sensor fault, and the whole year. For the triage filter: detection, delay and
%   class of every anomaly, and false acceptances. Theorem 5 (iii): the speed limit of the clipped filter on
%   the abstraction, c sum_k ||Lk' K_k' v||_1. Writes out/year_<net>.mat.

    if nargin < 1, net = 'piezo'; end
    here = tg_setup(); P = tg_par(); tic;
    lg = fopen(fullfile(here, 'out', ['log_year_', net, '.txt']), 'w');
    say = @(varargin) fprintf_both(lg, varargin{:});
    nd = P.year.days; ntw = P.year.twins;
    opt = struct('sensors', true, 'gauge', ~strcmp(net, 'piezo'));
    if strcmp(net, 'design'), opt.xobs = [P.xobs, P.x_witness]; end
    Z = tg_system(P, opt);
    Gk = tg_gauss(Z, P, nd, false); Gi = tg_gauss(Z, P, nd, true);
    fn = {'kf', 'inflated', 'clipped', 'triage'}; nf = numel(fn);
    ph = {'calm', 'storm', 'drought', 'Ejump', 'fault', 'all'}; np = numel(ph);
    cnt = zeros(np, 1); cov = zeros(nf, 4, np); sse = zeros(nf, 4, np);
    det = struct('type', {}, 'sensor', {}, 'amp', {}, 'found', {}, 'delay', {}, 'wrong', {});
    nfalse = 0; nspk = 0; nspk_found = 0; nacc = 0;
    rand('seed', 61); randn('seed', 61);
    for t = 1:ntw
        rand('seed', 1000 + t);      % the same anomalies in every network (common random numbers)
        T = tg_truth(Z, P);
        est = cell(nf, 1); vr = cell(nf, 1);
        est{1} = run_gauss(Z, Gk, T.Y, inf); vr{1} = Gk.var;
        est{2} = run_gauss(Z, Gi, T.Y, inf); vr{2} = Gi.var;
        est{3} = run_gauss(Z, Gi, T.Y, P.year.clip); vr{3} = Gi.var;
        o = tg_triage(Z, P, T.Y); est{4} = o.mean; vr{4} = o.var;
        M = masks(T, P, nd);
        for p = 1:np
            cnt(p) = cnt(p) + sum(M(p, :));
            for f = 1:nf
                e = est{f}(:, M(p, :)) - T.G(:, M(p, :));
                cov(f, :, p) = cov(f, :, p) + sum(abs(e) <= 1.6449 * sqrt(vr{f}(:, M(p, :))), 2)';
                sse(f, :, p) = sse(f, :, p) + sum(e.^2, 2)';
            end
        end
        [d1, nf1, ns1, nsf1] = score(T, o.acc);
        det = [det, d1]; nfalse = nfalse + nf1; nspk = nspk + ns1; nspk_found = nspk_found + nsf1; nacc = nacc + numel(o.acc);
        if t == 1
            R.example = struct('truth', T.G, 'ev', T.ev, 'spikes', T.spikes, 'Y', T.Y, 'acc', o.acc, 'post_max', o.post_max);
            for f = 1:nf, R.example.(fn{f}) = struct('mean', est{f}, 'var', vr{f}); end
        end
        if mod(t, 10) == 0, say('twin %d of %d (%.0f s)\n', t, ntw, toc); end
    end
    R.net = net; R.filters = fn; R.phases = ph; R.goals = Z.goal_names; R.count = cnt';
    R.coverage = cov ./ reshape(cnt, 1, 1, np); R.rmse = sqrt(sse ./ reshape(cnt, 1, 1, np));
    for p = 1:np
        say('%-8s (%6d days): coverage of the 90%% intervals [h50 sea rech E]\n', ph{p}, cnt(p));
        for f = 1:nf
            say('   %-9s %s   rmse %s\n', fn{f}, mat2str(squeeze(R.coverage(f, :, p)), 3), mat2str(squeeze(R.rmse(f, :, p)), 3));
        end
    end
    % detection by the triage filter
    R.det = det; R.n_false = nfalse; R.n_acc = nacc; R.n_spikes = nspk; R.n_spikes_found = nspk_found;
    types = {'surge', 'drought', 'Ejump', 'offset', 'drift'};
    for c = 1:numel(types)
        s = det(strcmp({det.type}, types{c}));
        dl = [s.delay]; fd = [s.found];
        R.detsum(c) = struct('type', types{c}, 'n', numel(s), 'found', mean(fd), 'delay_median', median(dl(fd)), ...
                             'delay_q', [quant(dl(fd), 0.25), quant(dl(fd), 0.75)], 'wrong', mean([s.wrong]));
        say('triage %-8s %4d anomalies: found %.3f, median delay %g days (quartiles %s), first taken for another kind %.3f\n', ...
            types{c}, numel(s), R.detsum(c).found, R.detsum(c).delay_median, mat2str(R.detsum(c).delay_q), R.detsum(c).wrong);
    end
    say('triage: %d acceptances, %d not matched to any anomaly (%.2f a year); spikes found %d of %d\n', nacc, nfalse, ...
        nfalse / ntw, nspk_found, nspk);
    % Theorem 5 (iii): speed limit of the clipped filter on the abstraction (an invariant goal)
    v = Z.V(:, 4); b = zeros(1, nd);
    for k = 1:nd, b(k) = P.year.clip * norm(Gi.Lk{k}' * (Gi.K{k}' * v), 1); end
    R.speed = struct('per_day', b, 'steady', b(end), 'days_200', P.year.Ejump / b(end));
    say('Theorem 5 (iii): the clipped filter moves its abstraction by at most %.2f m3/d per km a day (steady), %.0f days for a step of %g\n', ...
        b(end), P.year.Ejump / b(end), P.year.Ejump);
    R.seconds = toc; fclose(lg);
    save(fullfile(here, 'out', ['year_', net, '.mat']), 'R');
end

function est = run_gauss(Z, G, Y, c)
    nd = size(Y, 2); x = zeros(Z.N, 1); est = zeros(4, nd);
    for k = 1:nd
        x = G.F * x; nu = Y(:, k) - Z.H * x;
        if isfinite(c)
            w = G.Lk{k} \ nu; w = max(min(w, c), -c); x = x + G.K{k} * (G.Lk{k} * w);
        else
            x = x + G.K{k} * nu;
        end
        est(:, k) = Z.V' * x;
    end
end

function M = masks(T, P, nd)
    ev = T.ev; k = 1:nd; M = false(6, nd);
    st = [ev(strcmp({ev.type}, 'surge')).day];
    storm = false(1, nd);
    for s = st, storm = storm | (k >= s & k < s + P.year.storm_days); end
    dr = [ev(strcmp({ev.type}, 'drought')).day];
    if numel(dr) == 1, dr(2) = nd + 1; end
    lasting = min([ev(~strcmp({ev.type}, 'surge')).day]);
    faults = min([ev(strcmp({ev.type}, 'offset') | strcmp({ev.type}, 'drift')).day]);
    ej = [ev(strcmp({ev.type}, 'Ejump')).day];
    M(1, :) = k < lasting & ~storm;
    M(2, :) = storm;
    M(3, :) = k >= dr(1) & k < dr(2);
    M(4, :) = k >= ej;
    M(5, :) = k >= faults;
    M(6, :) = true;
end

function [det, nfalse, nspk, nspk_found] = score(T, acc)
% Match the acceptances of the triage filter to the anomalies of the twin: an anomaly is found when an
% acceptance of its kind (and sensor) with onset within 15 days of its day comes within 90 days after it;
% it is taken first for another kind when the first acceptance with onset within 15 days of its day is of
% another kind and no anomaly of that kind is near.
    ev = T.ev; det = struct('type', {}, 'sensor', {}, 'amp', {}, 'found', {}, 'delay', {}, 'wrong', {});
    used = false(1, numel(acc));
    near = @(a, e) abs(a.tau - e.day) <= 15 && a.day >= e.day;
    for e = 1:numel(ev)
        found = false; delay = NaN; wrong = false; first = true;
        for a = 1:numel(acc)
            if ~near(acc(a), ev(e)) || acc(a).day > ev(e).day + 90 || strcmp(acc(a).type, 'spike'), continue; end
            same = strcmp(acc(a).type, ev(e).type) && acc(a).sensor == ev(e).sensor;
            if same
                found = true; delay = acc(a).day - ev(e).day; used(a) = true; break;
            elseif first
                other = false;
                for e2 = 1:numel(ev)
                    if e2 ~= e && strcmp(ev(e2).type, acc(a).type) && ev(e2).sensor == acc(a).sensor && near(acc(a), ev(e2))
                        other = true;
                    end
                end
                if ~other, wrong = true; end
            end
            first = false;
        end
        det(end+1) = struct('type', ev(e).type, 'sensor', ev(e).sensor, 'amp', ev(e).amp, 'found', found, ...
                            'delay', delay, 'wrong', wrong);
    end
    nspk = sum(T.spikes(:)); nspk_found = 0;
    for a = 1:numel(acc)
        if strcmp(acc(a).type, 'spike')
            if T.spikes(acc(a).sensor, acc(a).tau), nspk_found = nspk_found + 1; used(a) = true; end
        end
    end
    % an acceptance is false when no anomaly of its kind is near it
    nfalse = 0;
    for a = find(~used)
        ok = false;
        for e = 1:numel(ev)
            if strcmp(ev(e).type, acc(a).type) && ev(e).sensor == acc(a).sensor && abs(acc(a).tau - ev(e).day) <= 15
                ok = true;
            end
        end
        if strcmp(acc(a).type, 'spike'), ok = any(T.spikes(acc(a).sensor, max(1, acc(a).tau - 1):min(end, acc(a).tau + 1))); end
        if ~ok, nfalse = nfalse + 1; end
    end
end

function v = quant(x, p)
    if isempty(x), v = NaN; return; end
    x = sort(x(:)); v = x(max(1, ceil(p * numel(x))));
end

function fprintf_both(fid, varargin)
    fprintf(varargin{:}); fprintf(fid, varargin{:});
end
