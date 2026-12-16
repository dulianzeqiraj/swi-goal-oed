function R = tg_exp_fk()
%TG_EXP_FK  Fushe-Kuqe: can the monitoring network tell a storm, a drought or a new abstraction from a faulty
%piezometer? The sector of MG_FK_MODEL read daily (TG_FK_SYSTEM) by the 17 blocks of the workbook wells,
%for three diffusivities of the cover (0.01, 0.1 and 1 m^2/d).
%
%   FK1  responses: the head at every well after a unit surge (peak and day of the peak), after a drought
%        and after an abstraction step (head after 60 days).
%   FK2  witnesses (Theorem 3): window of 60 days, events on day 11 at the design amplitudes (a surge of
%        0.5 m, a drought that halves the recharge, a step of 2000 m3/d in the well field). For every well i,
%        the information of its own readings, the information that survives any fault of well i,
%        I_perp = f_O' Sigma_OO^-1 f_O, the power bound Phi(|a| sqrt(I_perp) - z_0.95) of any test that
%        keeps its size under faults of well i, and the bound 2 Phi(-|a| sqrt(I_perp) / 2) on taking the
%        event for any fault of well i. A well reports an event when |a| sqrt(own information) >= 3; it is
%        lonely for the event when, in addition, |a| sqrt(I_perp) < z_0.95 (no test of level 5 % that is
%        immune to its faults reaches a power of one half).
%   FK3  design (cover 0.1 m^2/d): a tide gauge, or one piezometer at one of the candidate blocks (the nine
%        candidate sites and the two supply wells), read daily; the spin-up is redone for every network.
%        Lonely wells and the smallest |a| sqrt(I_perp) over the suspects, by event.
%   FK4  sensor faults (cover 0.1 m^2/d): days for the matched test (level 1 % two-sided, power 0.9, as E2) to
%        detect an offset of 0.05 m and a drift of 0.2 m/yr at every well, from q(n) of the model
%        (Corollary 2), against the white-noise laws.
%   FK5  several faulty wells (Theorem 4, Corollary 5; cover 0.1 m^2/d): the smallest |a| sqrt(I_perp) over the
%        sets of up to three wells, with and without a tide gauge, the fault tolerance and its certificate.
%   Writes res_fk/fk_triage.mat and res_fk/log_fk_triage.txt (derived from the data workbook; not in git).

    here = tg_setup(); outd = fullfile(here, 'res_fk');
    lg = fopen(fullfile(outd, 'log_fk_triage.txt'), 'w'); T0 = tic;
    say = @(varargin) fprintf_both(lg, varargin{:});
    Ds = [0.01 0.1 1]; n = 60; t0 = 11; yr = 365.25;
    z95 = mg_ninv(0.95); lam = (mg_ninv(0.995) + mg_ninv(0.9))^2;
    M = mg_fk_model(0.1); wells = double(M.blk.wells_blk(:)); nw = numel(wells);
    Rch = M.blk.R * yr;                                          % recharge (m/yr)
    amp = struct('surge', 0.5, 'drought', -0.5 * Rch, 'Ejump', 2000);
    ev = {'surge', 'drought', 'Ejump'};
    say('design amplitudes: surge %.2f m, drought %.4f m/yr (half the recharge), abstraction step %.0f m3/d\n', ...
        amp.surge, amp.drought, amp.Ejump);
    for sc = 1:numel(Ds)
        key = strrep(sprintf('D%g', Ds(sc)), '.', 'p');
        Z = tg_fk_system(Ds(sc), wells);
        % ------------------------------------------------------------------------------- FK1 responses
        D = tg_dict(Z, n, ev);
        for e = 1:numel(ev)
            r = D.R.(ev{e})(1:nw, :) * amp.(ev{e});
            [pk, ipk] = max(abs(r), [], 2);
            r1.(ev{e}) = struct('peak', pk', 'day_peak', ipk', 'end', r(:, end)');
        end
        say('%s FK1 surge peak at the wells (m): min %.3g median %.3g max %.3g, day of the peak median %g | drought after %d d: median %.3g m | step after %d d: median %.3g m\n', ...
            key, min(r1.surge.peak), median(r1.surge.peak), max(r1.surge.peak), median(r1.surge.day_peak), ...
            n, median(r1.drought.end), n, median(r1.Ejump.end));
        % ------------------------------------------------------------------------------- FK2 witnesses
        W = witness(Z, n, t0, ev, amp, z95);
        for e = 1:numel(ev)
            w = W.(ev{e});
            [zm, im] = min(w.z_perp);
            say('%s FK2 %-7s full |a|sqrt(q) %.1f | wells reporting %d, lonely %d | |a|sqrt(I_perp): min %.2f (well %d, share %.3f), median %.2f | confirmable from %.3g\n', ...
                key, ev{e}, w.z_full, sum(w.reports), sum(w.lonely), zm, im, w.share(im), median(w.z_perp), ...
                abs(amp.(ev{e})) * z95 / zm);
        end
        R.(key) = struct('D', Ds(sc), 'resp', r1, 'wit', W);
        say('   (%.0f s)\n', toc(T0));
    end
    % ------------------------------------------------------------------------------- FK3 design (0.1 m^2/d)
    cand = [double(M.blk.sites_blk(:)); double(M.blk.supply_blk(:))];
    cand = unique(cand(~ismember(cand, wells)), 'stable');
    opts = [{'none', 'tide gauge'}, arrayfun(@(b) sprintf('piezometer block %d', b), cand', 'UniformOutput', false)];
    des = struct('name', {}, 'block', {}, 'lonely', {}, 'zmin', {}, 'zfull', {}, 'reports', {});
    for c = 1:numel(opts)
        rows = wells; g = false; blk = 0;
        if c == 2, g = true; end
        if c >= 3, blk = cand(c - 2); rows = [wells; blk]; end
        Zc = tg_fk_system(0.1, rows, struct('gauge', g));
        Wc = witness(Zc, n, t0, ev, amp, z95);
        lon = zeros(1, 3); zm = zeros(1, 3); rep = zeros(1, 3); zf = zeros(1, 3);
        for e = 1:numel(ev)
            w = Wc.(ev{e}); lon(e) = sum(w.lonely); rep(e) = sum(w.reports);
            zm(e) = min(w.z_perp); zf(e) = w.z_full;
        end
        des(c) = struct('name', opts{c}, 'block', blk, 'lonely', lon, 'zmin', zm, 'zfull', zf, 'reports', rep);
        if c == 2, R.gauge_wit = Wc; end
        say('FK3 %-22s lonely wells [surge drought step] %s | reporting %s | min over suspects |a|sqrt(I_perp) %s | full %s (%.0f s)\n', ...
            opts{c}, mat2str(lon), mat2str(rep), mat2str(zm, 3), mat2str(zf, 3), toc(T0));
    end
    R.design = des; R.cand = cand';
    % ------------------------------------------------------------------------------- FK4 sensor faults
    Z = tg_fk_system(0.1, wells); nl = 120;
    B = mg_batch(Z.F, Z.Qd, Z.H, Z.sig, Z.P0, nl); L = chol(B.S, 'lower');
    bo = 0.05; bd = 0.2; dt = 1 / yr; m = Z.m;
    days_off = zeros(1, nw); days_dr = zeros(1, nw); q_off = zeros(nw, nl); q_dr = zeros(nw, nl);
    for i = 1:nw
        f = zeros(m, nl); f(i, :) = bo; u = L \ f(:); q_off(i, :) = cumsum(sum(reshape(u.^2, m, nl), 1));
        f = zeros(m, nl); f(i, :) = bd * (1:nl) * dt; u = L \ f(:); q_dr(i, :) = cumsum(sum(reshape(u.^2, m, nl), 1));
        days_off(i) = first_or_nan(q_off(i, :) >= lam); days_dr(i) = first_or_nan(q_dr(i, :) >= lam);
    end
    law_off = ceil(lam * Z.sig(1)^2 / bo^2); law_dr = (3 * lam * Z.sig(1)^2 / (bd * dt)^2)^(1/3);
    R.faults = struct('offset', bo, 'drift', bd, 'days_offset', days_off, 'days_drift', days_dr, ...
                      'law_offset', law_off, 'law_drift', law_dr, 'q_offset', q_off, 'q_drift', q_dr, 'lambda', lam);
    say('FK4 offset %.2f m: days to detect at the wells min %g median %g max %g (white law %g) | drift %.2f m/yr: min %g median %g max %g (white law %.1f)\n', ...
        bo, min(days_off), median(days_off), max(days_off), law_off, bd, min(days_dr), median(days_dr), max(days_dr), law_dr);
    % ------------------------------------------------------------------------------- FK5 several faulty wells
    kmax = 3; tol = struct('name', {}, 'sensors', {}, 'zk', {}, 'zcert', {}, 'kstar', {}, 'kcert', {}, 'ak', {}, ...
                           'kset', {}, 'c', {}, 'loss1', {}, 'cmax', {}, 'cpair', {});
    for g = [false true]
        Z = tg_fk_system(0.1, wells, struct('gauge', g)); m = Z.m;
        B = mg_batch(Z.F, Z.Qd, Z.H, Z.sig, Z.P0, n); L = chol(B.S, 'lower');
        D = tg_dict(Z, n, ev);
        jE = cellfun(@(e) find(strcmp(D.type, e) & D.tau == t0), ev);
        U = L \ (D.F(:, jE) .* cellfun(@(e) abs(amp.(e)), ev));
        T = tg_tolerance(L, U, m, n, kmax);
        zk = [sqrt(T.q); sqrt(T.kmin)]; zc = [sqrt(T.q); sqrt(max(T.kcert, 0))];
        ks = zeros(1, 3); kc = zeros(1, 3);
        for e = 1:3
            ks(e) = find([zk(:, e); 0] < z95, 1) - 2; kc(e) = find([zc(:, e); 0] < z95, 1) - 2;
        end
        names = M.blk.wells_id(:)'; if g, names{end + 1} = 'G'; end
        [cm, ic] = max(T.c(:)); [ci, cj] = ind2sub(size(T.c), ic);
        nm = 'wells'; if g, nm = 'wells and gauge'; end
        tol(end + 1) = struct('name', nm, 'sensors', {names}, 'zk', zk, 'zcert', zc, 'kstar', ks, 'kcert', kc, ...
                              'ak', abs(cellfun(@(e) amp.(e), ev)) * z95 ./ zk, 'kset', {T.kset}, 'c', T.c, ...
                              'loss1', T.loss1, 'cmax', cm, 'cpair', [ci cj]);
        for e = 1:3
            say('FK5 %-15s %-7s |a| sqrt(q) %.1f; smallest |a| sqrt(I_perp) for k = 1..%d faulty wells %s (sets %s); k* >= %d (k* = %d if below %d; certified %d)\n', ...
                nm, ev{e}, zk(1, e), kmax, mat2str(zk(2:end, e)', 3), ...
                strjoin(cellfun(@(S) strjoin(names(S), '+'), T.kset(:, e)', 'UniformOutput', false), ', '), ks(e), ks(e), kmax, kc(e));
        end
        say('FK5 %-15s largest cosine %.3f (%s and %s) (%.0f s)\n', nm, cm, names{ci}, names{cj}, toc(T0));
    end
    R.tol = tol;
    R.Ds = Ds; R.amp = amp; R.events = ev; R.wells = wells'; R.n = n; R.t0 = t0; R.recharge = Rch;
    R.xy = M.xy; R.area = M.area; R.cover = M.blk.cover(:)'; R.dist = M.blk.dist(:)';
    R.sites = double(M.blk.sites_blk(:))'; R.supply = double(M.blk.supply_blk(:))'; R.wf = M.wf';
    R.seconds = toc(T0);
    say('total %.0f s\n', R.seconds); fclose(lg);
    save(fullfile(outd, 'fk_triage.mat'), 'R');
end

function W = witness(Z, n, t0, ev, amp, z95)
% information of every well about every event, and what survives the faults of that well (Theorem 3)
    Bt = mg_batch(Z.F, Z.Qd, Z.H, Z.sig, Z.P0, n); S = Bt.S; m = Z.m; nobs = Z.nobs;
    D = tg_dict(Z, n, ev); L = chol(S, 'lower');
    for e = 1:numel(ev)
        k = find(strcmp(D.type, ev{e}) & D.tau == t0); f = D.F(:, k) * amp.(ev{e});
        u = L \ f; W.(ev{e}).z_full = sqrt(u' * u);
        W.(ev{e}).own = zeros(1, nobs); W.(ev{e}).z_perp = zeros(1, nobs);
    end
    for i = 1:nobs
        ri = (0:n - 1) * m + i; O = setdiff(1:n * m, ri);
        Li = chol(S(ri, ri), 'lower'); Lo = chol(S(O, O), 'lower');
        for e = 1:numel(ev)
            k = find(strcmp(D.type, ev{e}) & D.tau == t0); f = D.F(:, k) * amp.(ev{e});
            W.(ev{e}).own(i) = norm(Li \ f(ri)); W.(ev{e}).z_perp(i) = norm(Lo \ f(O));
        end
    end
    for e = 1:numel(ev)
        w = W.(ev{e});
        w.reports = w.own >= 3; w.lonely = w.reports & (w.z_perp < z95); w.share = (w.z_perp / w.z_full).^2;
        w.power_bound = arrayfun(@(z) mg_ncdf(z - z95), w.z_perp);
        w.sep_bound = min(1, 2 * arrayfun(@(z) mg_ncdf(-z / 2), w.z_perp));
        W.(ev{e}) = w;
    end
end

function v = min_or_nan(x)
    if isempty(x), v = NaN; else, v = min(x); end
end

function v = median_or_nan(x)
    if isempty(x), v = NaN; else, v = median(x); end
end

function k = first_or_nan(t)
    k = find(t, 1); if isempty(k), k = NaN; end
end

function fprintf_both(fid, varargin)
    fprintf(varargin{:}); fprintf(fid, varargin{:});
end
