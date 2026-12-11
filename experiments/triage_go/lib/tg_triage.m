function out = tg_triage(Z, P, Y)
%TG_TRIAGE  The triage filter of the article (Section 4).
%
%   out = TG_TRIAGE(Z, P, Y): Z from TG_SYSTEM with sensor states, Y the m-by-nd data.
%   A Kalman filter of the normal model keeps live candidates (kind, sensor, onset tau): surge, drought and
%   abstraction steps (jumps of their states), offsets and drift rates of every piezometer (jumps of b_i and
%   d_i) and spikes of every reading, with onsets in a sliding window (P.triage_L days; P.triage_Lslow days
%   for the drought, the abstraction step and the drifts). For a candidate g, G_k is its effect on the true
%   state on day k (zero for a spike) and J_k the response of the analysis; its innovation signature is
%   d_k = f_k - H F J_(k-1) with f_k = H G_k (plus the unit spike), J_k = F J_(k-1) + K_k d_k. The filter
%   accumulates, with S_k = Lk Lk',
%       z_g = sum_k d_k' S_k^-1 nu_k,   Q_gh = sum_k d_g,k' S_k^-1 d_h,k   (q_g = Q_gg),
%   and log B_g = -1/2 log(1 + s2 q_g) + 1/2 s2 z_g^2 / (1 + s2 q_g) (Proposition 2). Posterior odds against
%   the normal model are odds_g B_g (TG_PRIORS). A class (kind and sensor) whose posterior passes
%   P.triage_acc is accepted at its most probable candidate h, with kappa = s2_h / (1 + s2_h q_h):
%       x <- x + (G_h - J_h) kappa z_h,   C <- C + kappa (G_h - J_h)(G_h - J_h)'          (Lemma 1)
%   and every other live candidate g is conditioned on h (Lemma 1, part (ii)):
%       J_g <- J_g + (G_h - J_h) kappa Q_hg,  z_g <- z_g - kappa Q_gh z_h,  Q <- Q - kappa Q_:h Q_h:.
%   The goals are reported with the moments of the exact Gaussian-mixture posterior over "no new anomaly"
%   and the live candidates.
%   Returns out.mean, out.var (4-by-nd), out.acc (struct array: day, type, sensor, tau, amp, post),
%   out.post_max (1-by-nd largest posterior of a class), out.pany (posterior of a new anomaly).

    nd = size(Y, 2); m = Z.m; nobs = Z.nobs;
    F = Z.F; H = Z.H; R = diag(Z.sig.^2); N = Z.N; V = Z.V;
    kinds = struct('type', {}, 'sensor', {}, 'state', {});
    kinds(end+1) = struct('type', 'surge', 'sensor', 0, 'state', Z.j.surge);
    kinds(end+1) = struct('type', 'drought', 'sensor', 0, 'state', Z.j.drought);
    kinds(end+1) = struct('type', 'Ejump', 'sensor', 0, 'state', Z.j.E);
    for i = 1:nobs, kinds(end+1) = struct('type', 'spike', 'sensor', i, 'state', 0); end
    for i = 1:nobs, kinds(end+1) = struct('type', 'offset', 'sensor', i, 'state', Z.j.b(i)); end
    for i = 1:nobs, kinds(end+1) = struct('type', 'drift', 'sensor', i, 'state', Z.j.d(i)); end
    nk = numel(kinds);
    Lw = P.triage_L * ones(1, nk); Lw(ismember({kinds.type}, {'drought', 'Ejump', 'drift'})) = P.triage_Lslow;
    Dk.type = {kinds.type}; [odds, s2] = tg_priors(P, Dk);
    E0 = zeros(N, nk); spk = zeros(m, nk);
    for c = 1:nk
        if kinds(c).state > 0, E0(kinds(c).state, c) = 1; else, spk(kinds(c).sensor, c) = 1; end
    end
    FE0 = F * E0;
    x = zeros(N, 1); C = Z.P0;
    Gc = zeros(N, 0); Jc = zeros(N, 0); zc = zeros(1, 0); Qg = zeros(0); kc = zeros(1, 0); tc = zeros(1, 0);
    out.mean = zeros(4, nd); out.var = zeros(4, nd); out.post_max = zeros(1, nd); out.pany = zeros(1, nd);
    out.acc = struct('day', {}, 'type', {}, 'sensor', {}, 'tau', {}, 'amp', {}, 'post', {});
    for k = 1:nd
        % forecast
        x = F * x; C = F * C * F' + Z.Qd; C = 0.5 * (C + C');
        S = H * C * H' + R; S = 0.5 * (S + S'); K = (C * H') / S; Lk = chol(S, 'lower');
        % candidates: propagate the live ones, start the new ones (onset today)
        nc0 = numel(kc);
        Gc = [F * Gc, FE0]; Jp = [F * Jc, zeros(N, nk)];
        zc = [zc, zeros(1, nk)]; kc = [kc, 1:nk]; tc = [tc, k * ones(1, nk)];
        Qg = [Qg, zeros(nc0, nk); zeros(nk, nc0 + nk)];
        f = H * Gc; f(:, nc0 + 1:end) = f(:, nc0 + 1:end) + spk;
        d = f - H * Jp;
        Jc = Jp + K * d;
        nu = Y(:, k) - H * x;
        w = Lk \ nu; dw = Lk \ d;
        zc = zc + w' * dw; Qg = Qg + dw' * dw;
        % analysis
        x = x + K * nu; C = C - K * H * C; C = 0.5 * (C + C');
        % drop the candidates older than their window
        keep = tc > k - Lw(kc);
        Gc = Gc(:, keep); Jc = Jc(:, keep); zc = zc(keep); Qg = Qg(keep, keep); kc = kc(keep); tc = tc(keep);
        % accept the classes whose posterior passes the threshold, one at a time
        while true
            [lo, kap, pcls, pw, tot] = posterior(zc, Qg, kc, s2, odds, nk);
            [pm, cb] = max(pcls);
            if isempty(pm) || pm <= P.triage_acc, break; end
            ic = find(kc == cb); [~, ib] = max(lo(ic)); h = ic(ib);
            ah = kap(h) * zc(h); dx = Gc(:, h) - Jc(:, h);
            x = x + dx * ah; C = C + kap(h) * (dx * dx'); C = 0.5 * (C + C');
            out.acc(end+1) = struct('day', k, 'type', kinds(cb).type, 'sensor', kinds(cb).sensor, 'tau', tc(h), ...
                                    'amp', ah, 'post', pm);
            qh = Qg(:, h)';
            Jc = Jc + dx * (kap(h) * qh);
            zc = zc - kap(h) * qh * zc(h);
            Qg = Qg - kap(h) * (qh' * qh);
            g = true(1, numel(kc)); g(h) = false;
            Gc = Gc(:, g); Jc = Jc(:, g); zc = zc(g); Qg = Qg(g, g); kc = kc(g); tc = tc(g);
        end
        [lo, kap, pcls, pw, tot] = posterior(zc, Qg, kc, s2, odds, nk);
        out.post_max(k) = max([pcls, 0]); out.pany(k) = sum(pw) / tot;
        % goals: moments of the Gaussian mixture over "no new anomaly" and the live candidates
        mu0 = V' * x; v0 = sum(V .* (C * V), 1)';
        if isempty(kc)
            out.mean(:, k) = mu0; out.var(:, k) = v0;
        else
            p = pw / tot; e = V' * (Gc - Jc);                       % 4-by-nc
            sh = e .* (kap .* zc); vh = e.^2 .* kap;
            ms = sh * p'; out.mean(:, k) = mu0 + ms;
            out.var(:, k) = v0 + (vh + sh.^2) * p' - ms.^2;
        end
    end
end

function [lo, kap, pcls, pw, tot] = posterior(zc, Qg, kc, s2, odds, nk)
    if isempty(kc)
        lo = zeros(1, 0); kap = zeros(1, 0); pcls = zeros(1, nk); pw = zeros(1, 0); tot = 1; return;
    end
    qc = diag(Qg)'; s2c = s2(kc); den = 1 + s2c .* qc; kap = s2c ./ den;
    lo = log(odds(kc)) - 0.5 * log(den) + 0.5 * kap .* zc.^2;
    mx = max(0, max(lo)); pw = exp(lo - mx); p0 = exp(-mx); tot = p0 + sum(pw);
    pcls = accumarray(kc(:), pw(:), [nk, 1])' / tot;
end
