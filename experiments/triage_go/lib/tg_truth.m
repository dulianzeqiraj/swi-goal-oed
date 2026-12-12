function T = tg_truth(Z, P)
%TG_TRUTH  One twin of the stormy year (Section 8.6 of the article) on the system Z of TG_SYSTEM with
%sensor states (opt.sensors = true).
%
%   The initial state is drawn from the analysis law N(0, Z.P0) of the normal model; the state then follows
%   x_k = F x_(k-1) + xi_k, and the anomalies enter as jumps of x_(k-1) before the step to day k (the
%   convention of TG_DICT):
%     storms     Poisson onsets (P.year.storm_rate a year), amplitude storm_base + exponential(storm_mean),
%                a jump of the surge state;
%     drought    the recharge is cut by drought_cut for drought_days from a day in drought_start
%                (a jump of the drought state at the start and the opposite jump at the end);
%     abstraction a step of P.year.Ejump on a day in Ejump_days (a jump of E);
%     offset     piezometer 1 reads P.year.offset too high from a day in fault_days (a jump of b_1);
%     drift      piezometer 3 drifts at P.year.drift from a day in fault_days (a jump of d_3);
%     spikes     every reading of a piezometer spikes with probability p_spike, N(0, sd_spike^2).
%   Returns T.Y (m-by-days), T.G (4-by-days, the goals V' x_k), T.ev (struct array: type, sensor, day, amp),
%   T.spikes (logical nobs-by-days).

    Y = P.year; nd = Y.days; m = Z.m; nobs = Z.nobs;
    ev = struct('type', {}, 'sensor', {}, 'day', {}, 'amp', {});
    ns = poissrnd_local(Y.storm_rate * nd / 365.25);
    for s = 1:ns
        ev(end+1) = struct('type', 'surge', 'sensor', 0, 'day', randi_local(1, nd), ...
                           'amp', Y.storm_base - Y.storm_mean * log(rand()));
    end
    d0 = randi_local(Y.drought_start(1), Y.drought_start(2));
    ev(end+1) = struct('type', 'drought', 'sensor', 0, 'day', d0, 'amp', -Y.drought_cut);
    if d0 + Y.drought_days <= nd
        ev(end+1) = struct('type', 'drought', 'sensor', 0, 'day', d0 + Y.drought_days, 'amp', Y.drought_cut);
    end
    ev(end+1) = struct('type', 'Ejump', 'sensor', 0, 'day', randi_local(Y.Ejump_days(1), Y.Ejump_days(2)), 'amp', Y.Ejump);
    ev(end+1) = struct('type', 'offset', 'sensor', 1, 'day', randi_local(Y.fault_days(1), Y.fault_days(2)), 'amp', Y.offset);
    ev(end+1) = struct('type', 'drift', 'sensor', 3, 'day', randi_local(Y.fault_days(1), Y.fault_days(2)), 'amp', Y.drift);
    [~, o] = sort([ev.day]); ev = ev(o);
    L0 = mg_factor(Z.P0); Lq = mg_factor(Z.Qd);
    x = L0 * randn(size(L0, 2), 1);
    T.Y = zeros(m, nd); T.G = zeros(4, nd); T.spikes = false(nobs, nd);
    for k = 1:nd
        for e = find([ev.day] == k)
            switch ev(e).type
                case 'surge', j = Z.j.surge;
                case 'drought', j = Z.j.drought;
                case 'Ejump', j = Z.j.E;
                case 'offset', j = Z.j.b(ev(e).sensor);
                case 'drift', j = Z.j.d(ev(e).sensor);
            end
            x(j) = x(j) + ev(e).amp;
        end
        x = Z.F * x + Lq * randn(size(Lq, 2), 1);
        y = Z.H * x + Z.sig .* randn(m, 1);
        sp = rand(nobs, 1) < Y.p_spike;
        y(1:nobs) = y(1:nobs) + sp .* (Y.sd_spike * randn(nobs, 1));
        T.Y(:, k) = y; T.G(:, k) = Z.V' * x; T.spikes(:, k) = sp;
    end
    T.ev = ev;
end

function k = poissrnd_local(lam)
    k = 0; p = exp(-lam); s = p; u = rand();
    while u > s, k = k + 1; p = p * lam / k; s = s + p; end
end

function k = randi_local(a, b)
    k = a + floor(rand() * (b - a + 1));
end
