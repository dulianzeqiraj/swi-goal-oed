function R = mg_exp_deceive()
%MG_EXP_DECEIVE  When the estimate deceives (Theorems 3 and 4, Corollaries 2 to 4, Proposition 4).
%
%   The truth carries four closure coefficients th0..th3 (recharge-type corrections of 0.02 m/yr on hats
%   centred at 1, 2, 3 and 4 km). Three analysts read the same piezometers:
%     C (complete)  the truth has no closure error, the analyst omits it: nominal by construction;
%     M (missing)   the truth has the closure error, the analyst omits it: Theorem 3;
%     H (honest)    the analyst carries the closure coefficients as unknowns: nominal, at the price of
%                   Theorem 4.
%   D1  deception index rho, standardised bias beta and coverage of the four goals after 10 years, against
%       4000 synthetic twins (closure prior mean zero and 0.5 prior sd).
%   D2  coverage against the length of the record (1 to 30 years), twins at 3, 10 and 30 years.
%   D3  Theorem 4: principal angles between the whitened, prior-augmented signatures and the price of
%       honesty from the exact posteriors (pumping against one hat and all hats, sea offset against the hat
%       next to the sea, the pair sea offset and pumping against all hats, recharge error against closure).
%   D4  Corollary 4 with a flat prior on the pumping and the hat at 2 km as the only closure error:
%       rho^2 = cos^2(theta) SNR, 1/pi + rho^2/(1+SNR) = 1, and rho^2 grows like the record.
%   D5  perfect aliasing: recharge error estimated with a uniform closure that the analyst omits.
%   D6  Corollary 2: a meter of the pumping (sd 30 m3/d per km) dilutes the deception.
%   D7  Proposition 4 (deception spectrum): the worst goal in a 53-dimensional goal space and the immune
%       subspace of codimension at most dim(theta).
%   D8  deception-aware design: one added measurement (a fifth piezometer at any free cell, a tide gauge,
%       a meter of the pumping, or a recharge plot on one hat) ranked by the variance the reduced model
%       reports, by the true error of the reduced estimate and by the honest posterior.
%   D9  Corollary 3 (transient against persistent omissions): the analyst starts the clay in equilibrium
%       (no legacy). The deception of the pumping rises, then decays like 1/n; the omitted closure grows
%       like n. Records up to 60 years by the batch law, to 300 years by the Kalman filter.
%   Writes out/deceive.mat.

    mg_setup(); P = mg_par(); T = mg_testbed(P); tic;
    base = {'eta_ia', 'rho', 'eta0', 'E'}; hats = {'th0', 'th1', 'th2', 'th3'};
    Ymax = 30; m = numel(P.xobs);
    Zb = mg_tb_system(T, base, false, Ymax);
    Zf = mg_tb_system(T, [base, hats], false, Ymax);
    nb = Zb.S.N; ith = nb + (1:4);
    e1 = norm(Zf.B.Phi(:, 1:nb) - Zb.B.Phi, 'fro') / norm(Zb.B.Phi, 'fro');
    e2 = norm(Zf.B.Sp - Zb.B.Sp, 'fro') / norm(Zb.B.Sp, 'fro');
    fprintf('structure: reduced data map %.1e, process covariance %.1e (both must vanish)\n', e1, e2);
    Gth = Zf.B.Phi(:, ith); Cth = Zf.P0(ith, ith);
    V = Zb.G.V; Vf = Zf.G.V; nG = numel(Zb.G.names);
    mth_list = {zeros(4, 1), 0.5 * sqrt(diag(Cth))};
    % ---------------------------------------------------------------- twins (30 years; shorter records are prefixes)
    ntw = 4000;
    L0 = mg_factor(Zf.P0); Lp = mg_factor(Zf.B.Sp);
    randn('seed', 11);
    [X0, Y] = mg_simdata(Zf.B, Zf.P0, ntw, L0, Lp);           % X0 includes the closure (zero mean)
    Xb = X0(:, 1:nb);
    % ---------------------------------------------------------------- D1, D2: coverage against the record
    yrs = 1:Ymax; z90 = mg_ninv(0.95); z95 = mg_ninv(0.975);
    rho2 = zeros(nG, numel(yrs)); beta = rho2; cov90 = rho2; cov90b = rho2; sr = rho2; sh = rho2;
    twin_years = [3 10 30]; tw = struct();
    for a = 1:numel(yrs)
        nd = round(yrs(a) / P.dt) * m;
        [Cr, Kr] = mg_post(Zb.P0, Zb.B.Cxy, Zb.B.S, nd);
        [Ch, Kh] = mg_post(Zf.P0, Zf.B.Cxy, Zf.B.S, nd);
        sr(:, a) = sqrt(diag(V' * Cr * V)); sh(:, a) = sqrt(diag(Vf' * Ch * Vf));
        for g = 1:nG
            D = mg_deceive(Kr' * V(:, g), Gth(1:nd, :), Cth, sr(g, a));
            Db = mg_deceive(Kr' * V(:, g), Gth(1:nd, :), Cth, sr(g, a), mth_list{2});
            rho2(g, a) = D.rho2; beta(g, a) = Db.beta; cov90(g, a) = D.cov90; cov90b(g, a) = Db.cov90;
        end
        if any(yrs(a) == twin_years)
            yd = Y(:, 1:nd);
            estM = yd * Kr' * V; truth = Xb * V;              % reduced analyst, truth with closure
            estH = yd * Kh' * Vf;                             % honest analyst
            zM = (estM - truth) ./ sr(:, a)';
            zH = (estH - X0 * Vf) ./ sh(:, a)';
            yb = yd + (Gth(1:nd, :) * mth_list{2})';          % closure with a non-zero prior mean
            zB = (yb * Kr' * V - truth) ./ sr(:, a)';
            % C: the same twins with the closure removed from the data
            yc = yd - X0(:, ith) * Gth(1:nd, :)';
            zC = (yc * Kr' * V - truth) ./ sr(:, a)';
            key = sprintf('y%d', yrs(a));
            tw.(key) = struct('cov90_C', mean(abs(zC) <= z90), 'cov90_M', mean(abs(zM) <= z90), ...
                'cov90_Mb', mean(abs(zB) <= z90), 'cov90_H', mean(abs(zH) <= z90), ...
                'cov95_M', mean(abs(zM) <= z95), 'cov95_H', mean(abs(zH) <= z95), ...
                'rmsz_C', sqrt(mean(zC.^2)), 'rmsz_M', sqrt(mean(zM.^2)), 'rmsz_Mb', sqrt(mean(zB.^2)), ...
                'rmsz_H', sqrt(mean(zH.^2)), 'mean_zMb', mean(zB), 'se_cov90', sqrt(0.09 / ntw));
            for g = 1:nG
                D = mg_deceive(Kr' * V(:, g), Gth(1:nd, :), Cth, sr(g, a));
                Db = mg_deceive(Kr' * V(:, g), Gth(1:nd, :), Cth, sr(g, a), mth_list{2});
                tw.(key).pred_cov90(g) = D.cov90; tw.(key).pred_cov95(g) = D.cov95;
                tw.(key).pred_rmsz(g) = D.rmsz; tw.(key).pred_cov90b(g) = Db.cov90;
                tw.(key).pred_rmszb(g) = Db.rmsz; tw.(key).pred_beta(g) = Db.beta;
            end
            fprintf('D1 %2d y | rho %s | cov90 M twin %s pred %s | H twin %s | C twin %s\n', yrs(a), ...
                mat2str(sqrt(rho2(:, a))', 3), mat2str(tw.(key).cov90_M, 3), mat2str(tw.(key).pred_cov90, 3), ...
                mat2str(tw.(key).cov90_H, 3), mat2str(tw.(key).cov90_C, 3));
            fprintf('   rmsz M twin %s pred %s | beta-case cov90 twin %s pred %s, rmsz twin %s pred %s\n', ...
                mat2str(tw.(key).rmsz_M, 3), mat2str(tw.(key).pred_rmsz, 3), mat2str(tw.(key).cov90_Mb, 3), ...
                mat2str(tw.(key).pred_cov90b, 3), mat2str(tw.(key).rmsz_Mb, 3), mat2str(tw.(key).pred_rmszb, 3));
        end
    end
    R.D1 = struct('years', yrs, 'rho2', rho2, 'beta_half_sd', beta, 'cov90', cov90, 'cov90_beta', cov90b, ...
        'sd_reduced', sr, 'sd_honest', sh, 'price', (sh ./ sr).^2, 'twins', tw, 'ntw', ntw, ...
        'mth', mth_list{2}, 'goals', {Zb.G.names});
    fprintf('D2 E: rho at 1/3/10/30 y %.2f %.2f %.2f %.2f, coverage 90%% %.3f %.3f %.3f %.3f, price %.2f %.2f %.2f %.2f\n', ...
        sqrt(rho2(4, [1 3 10 30])), cov90(4, [1 3 10 30]), (sh(4, [1 3 10 30]) ./ sr(4, [1 3 10 30])).^2);
    % ---------------------------------------------------------------- D3: Theorem 4 (principal angles)
    nd = round(10 / P.dt) * m;
    Zc = mg_tb_system(T, [base, {'dR', 'cu'}], false, 10);
    cases = {
        'E | th1',          Zf, {'E'},          {'th1'};
        'E | all hats',     Zf, {'E'},          hats;
        'eta0 | th0',       Zf, {'eta0'},       {'th0'};
        '(eta0,E) | hats',  Zf, {'eta0', 'E'},  hats;
        'dR | cu',          Zc, {'dR'},         {'cu'}};
    th3 = struct('name', {}, 'cos', {}, 'gen_eig', {}, 'price_batch', {}, 'rel_err', {});
    for c = 1:size(cases, 1)
        Zx = cases{c, 2}; bn = cases{c, 3}; tn = cases{c, 4};
        ib = cellfun(@(s) Zx.S.idx.(s), bn); it = cellfun(@(s) Zx.S.idx.(s), tn);
        nx = Zx.S.N; keep = setdiff(1:nx, it);                       % the reduced model drops theta
        Sx = Zx.B.S(1:nd, 1:nd); Phx = Zx.B.Phi(1:nd, :);
        Sr = Sx - Phx(:, it) * Zx.P0(it, it) * Phx(:, it)';          % data covariance without theta
        Snu = Sr - Phx(:, ib) * Zx.P0(ib, ib) * Phx(:, ib)';         % ... and without b: the nuisance
        Ln = chol(0.5 * (Snu + Snu'), 'lower');
        Cb = Zx.P0(ib, ib); Ct = Zx.P0(it, it);
        Gb = [Ln \ Phx(:, ib); sqrtm(inv(Cb)); zeros(numel(it), numel(ib))];
        Gt = [Ln \ Phx(:, it); zeros(numel(ib), numel(it)); sqrtm(inv(Ct))];
        [Qb, ~] = qr(Gb, 0); [Qt, ~] = qr(Gt, 0);
        cs = svd(Qb' * Qt); cs = sort(cs, 'descend'); cs = cs(1:numel(ib));
        % exact posteriors of b with theta omitted (C0) and with theta unknown (Ct_)
        Cr = mg_post(Zx.P0(keep, keep), Zx.P0(keep, keep) * Phx(:, keep)', Sr, nd);
        Cf = mg_post(Zx.P0, Zx.P0 * Phx', Sx, nd);
        [~, jb] = ismember(ib, keep);
        C0 = Cr(jb, jb); C1 = Cf(ib, ib);
        ge = sort(real(eig(C1, C0)), 'descend');
        th3(c).name = cases{c, 1}; th3(c).cos = cs'; th3(c).gen_eig = ge';
        th3(c).price_batch = ge'; th3(c).one_over_sin2 = (1 ./ (1 - cs.^2))';
        th3(c).rel_err = max(abs(ge' - th3(c).one_over_sin2) ./ th3(c).one_over_sin2);
        th3(c).C0_check = max(max(abs(C0 - inv(Gb' * Gb)))) / max(abs(C0(:)));
        fprintf('D3 %-16s cos %s | 1/sin^2 %s | eig(C_theta, C_0) %s | rel err %.1e, C0 %.1e\n', th3(c).name, ...
            mat2str(cs', 4), mat2str(th3(c).one_over_sin2, 5), mat2str(ge', 5), th3(c).rel_err, th3(c).C0_check);
    end
    R.D3 = th3;
    % ---------------------------------------------------------------- D4: Corollary 4 (flat prior on b)
    ib = Zf.S.idx.E; c4 = struct();
    for a = 1:numel(yrs)
        ndk = round(yrs(a) / P.dt) * m;
        Sx = Zf.B.S(1:ndk, 1:ndk); Phx = Zf.B.Phi(1:ndk, :);
        it = Zf.S.idx.th1;
        Snu = Sx - Phx(:, ith) * Cth * Phx(:, ith)' - Phx(:, ib) * Zf.P0(ib, ib) * Phx(:, ib)';
        Ln = chol(0.5 * (Snu + Snu'), 'lower');
        u = Ln \ Phx(:, ib); w = Ln \ Phx(:, it); Ct = Zf.P0(it, it);
        cos2 = (u' * w)^2 / ((u' * u) * (w' * w)); snr = Ct * (w' * w);
        rho2f = Ct * (u' * w)^2 / (u' * u);
        vr = 1 / (u' * u); vh = 1 / (u' * u - (u' * w)^2 / (w' * w + 1 / Ct));
        pf = vh / vr;
        c4.cos2(a) = cos2; c4.snr(a) = snr; c4.rho2(a) = rho2f; c4.price(a) = pf;
        c4.rho2_formula_err(a) = abs(rho2f - cos2 * snr) / rho2f;
        c4.price_formula_err(a) = abs(pf - 1 / (1 - cos2 * snr / (1 + snr))) / pf;
        c4.identity(a) = 1 / pf + rho2f / (1 + snr) - 1;
        c4.cov90(a) = 2 * mg_ncdf(z90 / sqrt(1 + rho2f)) - 1;
    end
    pfit = polyfit(log(yrs(5:end)), log(c4.rho2(5:end)), 1);
    c4.slope_log_rho2 = pfit(1); c4.years = yrs;
    R.D4 = c4;
    fprintf('D4 cos^2 %.3f..%.3f, SNR 1y %.2f 30y %.2f, rho^2 1y %.2f 30y %.2f (slope %.3f) | max identity residual %.1e, formula errs %.1e %.1e\n', ...
        min(c4.cos2), max(c4.cos2), c4.snr(1), c4.snr(end), c4.rho2(1), c4.rho2(end), pfit(1), ...
        max(abs(c4.identity)), max(c4.rho2_formula_err), max(c4.price_formula_err));
    % ---------------------------------------------------------------- D5: perfect aliasing (dR against cu)
    Zt = mg_tb_system(T, [base, {'dR', 'cu'}], false, Ymax);
    Za = mg_tb_system(T, [base, {'dR'}], false, Ymax);
    na = Za.S.N; vdr = zeros(na, 1); vdr(Za.S.idx.dR) = 1;
    gcu = Zt.B.Phi(:, Zt.S.idx.cu); Ccu = Zt.P0(Zt.S.idx.cu, Zt.S.idx.cu);
    gdr = Zt.B.Phi(:, Zt.S.idx.dR);
    c5 = struct('years', yrs);
    for a = 1:numel(yrs)
        ndk = round(yrs(a) / P.dt) * m;
        [Cr, Kr] = mg_post(Za.P0, Za.B.Cxy, Za.B.S, ndk);
        [Cf] = mg_post(Zt.P0, Zt.B.Cxy, Zt.B.S, ndk);
        s = sqrt(vdr' * Cr * vdr);
        D = mg_deceive(Kr' * vdr, gcu(1:ndk), Ccu, s);
        c5.rho2(a) = D.rho2; c5.cov90(a) = D.cov90; c5.sd_reduced(a) = s;
        c5.sd_honest(a) = sqrt(Cf(Zt.S.idx.dR, Zt.S.idx.dR));
    end
    c5.signature_gap = norm(gcu - gdr) / norm(gdr);
    R.D5 = c5;
    fprintf('D5 signature gap %.1e | rho^2 1/10/30 y %.2f %.2f %.2f | cov90 %.3f %.3f %.3f | honest sd %.4f (prior %.4f)\n', ...
        c5.signature_gap, c5.rho2([1 10 30]), c5.cov90([1 10 30]), c5.sd_honest(30), P.sd_dR);
    % ---------------------------------------------------------------- D6: Corollary 2 (a meter of the pumping)
    sdm = 30; nd = round(10 / P.dt) * m;
    iE = Zb.S.idx.E; e = zeros(1, nb); e(iE) = 1;
    Pha = [Zb.B.Phi(1:nd, :); e];
    Sa = Pha * Zb.P0 * Pha'; Sa(1:nd, 1:nd) = Sa(1:nd, 1:nd) + Zb.B.Sp(1:nd, 1:nd);
    Sa = Sa + diag([Zb.B.R(1:nd); sdm^2]);
    [Cra, Kra] = mg_post(Zb.P0, Zb.P0 * Pha', Sa, nd + 1);
    [Cr, Kr] = mg_post(Zb.P0, Zb.B.Cxy, Zb.B.S, nd);
    vE = V(:, 4);
    s_old = sqrt(vE' * Cr * vE); s_new = sqrt(vE' * Cra * vE);
    Dold = mg_deceive(Kr' * vE, Gth(1:nd, :), Cth, s_old);
    Dnew = mg_deceive(Kra' * vE, [Gth(1:nd, :); zeros(1, 4)], Cth, s_new);
    Jold = 1 / s_old^2; Jd = 1 / sdm^2;
    pred = Dold.rho2 * Jold / (Jold + Jd);
    randn('seed', 12);
    dmeter = Xb(:, iE) + sdm * randn(ntw, 1);
    zN = ([Y(:, 1:nd), dmeter] * Kra' * vE - Xb * vE) / s_new;
    % the honest analyst with the meter
    Phf = Zf.B.Phi(1:nd, :); ef = zeros(1, Zf.S.N); ef(Zf.S.idx.E) = 1; Phf = [Phf; ef];
    Sf = Phf * Zf.P0 * Phf'; Sf(1:nd, 1:nd) = Sf(1:nd, 1:nd) + Zf.B.Sp(1:nd, 1:nd);
    Sf = Sf + diag([Zf.B.R(1:nd); sdm^2]);
    Cfa = mg_post(Zf.P0, Zf.P0 * Phf', Sf, nd + 1);
    Cfo = mg_post(Zf.P0, Zf.B.Cxy, Zf.B.S, nd);
    R.D6 = struct('sd_meter', sdm, 'rho2_old', Dold.rho2, 'rho2_new', Dnew.rho2, 'rho2_formula', pred, ...
        'rel_err', abs(Dnew.rho2 - pred) / pred, 'sd_old', s_old, 'sd_new', s_new, 'cov90_old', Dold.cov90, ...
        'cov90_new', Dnew.cov90, 'cov90_twin', mean(abs(zN) <= z90), 'rmsz_twin', sqrt(mean(zN.^2)), ...
        'rmsz_pred', Dnew.rmsz, 'sd_honest_old', sqrt(Cfo(Zf.S.idx.E, Zf.S.idx.E)), ...
        'sd_honest_new', sqrt(Cfa(Zf.S.idx.E, Zf.S.idx.E)));
    fprintf('D6 meter sd %d: rho^2 %.3f -> %.3f (formula %.3f, rel err %.1e) | cov90 %.3f -> %.3f (twins %.3f) | honest sd %.1f -> %.1f\n', ...
        sdm, Dold.rho2, Dnew.rho2, pred, R.D6.rel_err, Dold.cov90, Dnew.cov90, R.D6.cov90_twin, ...
        R.D6.sd_honest_old, R.D6.sd_honest_new);
    % ---------------------------------------------------------------- D7: Proposition 4 (deception spectrum)
    N = P.N; W = zeros(nb, N + 3);
    W(1:N, 1:N) = eye(N); W(:, N + 1) = V(:, 2); W(Zb.S.idx.eta0, N + 2) = 1; W(Zb.S.idx.E, N + 3) = 1;
    Bth = (Kr * Gth(1:nd, :)) * Cth * (Kr * Gth(1:nd, :))';       % covariance of the closure bias
    Aw = W' * Bth * W; Cw = W' * Cr * W; Aw = 0.5 * (Aw + Aw'); Cw = 0.5 * (Cw + Cw');
    Lw = chol(Cw, 'lower'); Mw = Lw \ (Lw \ Aw)'; Mw = 0.5 * (Mw + Mw');
    [Ue, De] = eig(Mw); lamd = diag(De); [lamd, o] = sort(lamd, 'descend'); Ue = Ue(:, o);
    cworst = Lw' \ Ue(:, 1); vworst = W * cworst;
    rw = (vworst' * Bth * vworst) / (vworst' * Cr * vworst);
    named = zeros(1, nG);
    for g = 1:nG
        named(g) = (V(:, g)' * Bth * V(:, g)) / (V(:, g)' * Cr * V(:, g));
    end
    % an immune goal: C_r-orthogonal to the four leading directions, otherwise random
    randn('seed', 13); cr = randn(N + 3, 1);
    Ulead = Lw' \ Ue(:, 1:4); cr = cr - Ulead * ((Ulead' * Cw * Ulead) \ (Ulead' * Cw * cr));
    vim = W * cr; rim = (vim' * Bth * vim) / (vim' * Cr * vim);
    R.D7 = struct('dim', N + 3, 'eigs', lamd', 'n_lead', sum(lamd > 1e-8 * lamd(1)), 'worst_rho2', rw, ...
        'worst_head_loading', cworst(1:N)' / norm(cworst), 'worst_other', cworst(N + (1:3))' / norm(cworst), ...
        'named_rho2', named, 'immune_rho2', rim);
    fprintf('D7 deception spectrum %s ... (%d of %d above 1e-8 of the top) | worst rho^2 %.3f, named %s, immune %.1e\n', ...
        mat2str(lamd(1:6)', 4), R.D7.n_lead, N + 3, rw, mat2str(named, 3), rim);
    % ---------------------------------------------------------------- D8: deception-aware design
    ns10 = round(10 / P.dt); nd = ns10 * m; nf = Zf.S.N;
    iEf = Zf.S.idx.E; vEf = Vf(:, 4);
    cand = setdiff(1:N, floor(P.xobs / T.dx) + 1);
    sdr = nan(1, N); rr = sdr; rms_true = sdr; sdh = sdr; cv = sdr;
    for i = cand                                                 % a fifth piezometer at cell i
        h = zeros(1, nf); h(i) = 1;
        Hf = [Zf.H; h]; sg = [Zf.sig; P.sig_obs];
        Bf = mg_batch(Zf.F, Zf.Qd, Hf, sg, Zf.P0, ns10);
        Bb = mg_batch(Zb.F, Zb.Qd, Hf(:, 1:nb), sg, Zb.P0, ns10);
        [Cr_, Kr_] = mg_post(Zb.P0, Bb.Cxy, Bb.S);
        Cf_ = mg_post(Zf.P0, Bf.Cxy, Bf.S);
        sdr(i) = sqrt(vE' * Cr_ * vE);
        D = mg_deceive(Kr_' * vE, Bf.Phi(:, ith), Cth, sdr(i));
        rr(i) = D.rho2; cv(i) = D.cov90; rms_true(i) = sdr(i) * sqrt(1 + D.rho2);
        sdh(i) = sqrt(Cf_(iEf, iEf));
    end
    R.D8.x = T.xc'; R.D8.piezo = struct('sd_reduced', sdr, 'rho2', rr, 'cov90', cv, 'rmse_true', rms_true, ...
        'sd_honest', sdh);
    % the other candidates: name, reduced row (base), truth row (full), sd; empty reduced row = invisible
    eb = @(j) full(sparse(1, j, 1, 1, nb)); ef = @(j) full(sparse(1, j, 1, 1, nf));
    oc = {'none', [], [], 0};
    oc(end + 1, :) = {'meter', eb(iE), ef(iEf), sdm};
    for k = 1:4
        oc(end + 1, :) = {sprintf('plot th%d', k - 1), [], ef(ith(k)), 0.005}; %#ok<AGROW>
    end
    [~, ibest] = min(sdr); xb = T.xc(ibest);
    nc = size(oc, 1) + 2; name = cell(1, nc); osd = zeros(1, nc); orm = osd; oh = osd; ocv = osd; orho = osd;
    for c = 1:size(oc, 1)
        name{c} = oc{c, 1};
        [osd(c), orho(c), ocv(c), orm(c), oh(c)] = extra_obs(Zb, Zf, nd, ith, Cth, vE, vEf, oc{c, 2}, oc{c, 3}, oc{c, 4});
    end
    % the tide gauge (a time series) and the best piezometer
    Zg = mg_tb_system(T, base, true, 10); Zgf = mg_tb_system(T, [base, hats], true, 10);
    [Cg, Kg] = mg_post(Zg.P0, Zg.B.Cxy, Zg.B.S); Cgf = mg_post(Zgf.P0, Zgf.B.Cxy, Zgf.B.S);
    c = size(oc, 1) + 1; name{c} = 'tide gauge';
    osd(c) = sqrt(vE' * Cg * vE);
    D = mg_deceive(Kg' * vE, Zgf.B.Phi(:, ith), Cth, osd(c));
    orho(c) = D.rho2; ocv(c) = D.cov90; orm(c) = osd(c) * sqrt(1 + D.rho2); oh(c) = sqrt(Cgf(iEf, iEf));
    c = c + 1; name{c} = sprintf('piezometer %.0f m', xb);
    osd(c) = sdr(ibest); orho(c) = rr(ibest); ocv(c) = cv(ibest); orm(c) = rms_true(ibest); oh(c) = sdh(ibest);
    [~, pick_conv] = min(osd); [~, pick_true] = min(orm); [~, pick_hon] = min(oh);
    R.D8.cands = struct('name', {name}, 'sd_reduced', osd, 'rho2', orho, 'cov90', ocv, 'rmse_true', orm, ...
        'sd_honest', oh, 'pick_conventional', name{pick_conv}, 'pick_true', name{pick_true}, ...
        'pick_honest', name{pick_hon});
    for c = 1:nc
        fprintf('D8 %-18s reported sd %6.2f | rho %6.2f cov90 %.3f true rmse %6.2f | honest sd %6.2f\n', name{c}, ...
            osd(c), sqrt(orho(c)), ocv(c), orm(c), oh(c));
    end
    fprintf('D8 picks: conventional %s, true error of the reduced analyst %s, honest %s\n', name{pick_conv}, ...
        name{pick_true}, name{pick_hon});
    % ---------------------------------------------------------------- D9: an omitted legacy (transient)
    Y9 = 60; Z9 = mg_tb_system(T, base, false, Y9);
    il = [N + (1:N), 2 * N + (1:N)];                         % compartments 1 and 2 carry the legacy
    Cl = Z9.P0(il, il) - Z9.P0(il, 1:N) / Z9.P0(1:N, 1:N) * Z9.P0(1:N, il);   % legacy covariance
    Pl = zeros(nb); Pl(il, il) = Cl;
    P0a = Z9.P0 - Pl; P0a = 0.5 * (P0a + P0a');               % the analyst: compartments in equilibrium
    Sa9 = Z9.B.Phi * P0a * Z9.B.Phi' + Z9.B.Sp + diag(Z9.B.R); Sa9 = 0.5 * (Sa9 + Sa9');
    Ca9 = P0a * Z9.B.Phi';
    yrs9 = [1 2 3 4 5 6 8 10 12 15 20 25 30 40 50 60];
    c9 = struct('years', yrs9);
    for a = 1:numel(yrs9)
        ndk = round(yrs9(a) / P.dt) * m;
        [Ca, Ka] = mg_post(P0a, Ca9, Sa9, ndk);
        for g = [1 3 4]
            s9 = sqrt(V(:, g)' * Ca * V(:, g));
            D = mg_deceive(Ka' * V(:, g), Z9.B.Phi(1:ndk, il), Cl, s9);
            c9.rho2(g, a) = D.rho2; c9.cov90(g, a) = D.cov90;
        end
    end
    % long records by the Kalman filter: the filter mean of a constant is its batch posterior mean, so the
    % bias of the pumping after n months is the filter's answer to the noise-free signature of the omission
    nY = 300; nsL = round(nY / P.dt); Rn = diag(Z9.sig.^2);
    Lcl = mg_factor(Cl); X = zeros(nb, size(Lcl, 2)); X(il, :) = Lcl;          % legacy (base truth)
    Xt = zeros(Zf.S.N, 4); Xt(ith, :) = sqrtm(Cth);                             % closure (full truth)
    Mx = zeros(nb, size(X, 2)); Mt = zeros(nb, 4); Pa = P0a; Pb = Zb.P0;
    yl = (1:nY); rl = zeros(2, nY); kk = 0;
    for k = 1:nsL
        X = Z9.F * X; Xt = Zf.F * Xt;
        Mx = Z9.F * Mx; Pa = Z9.F * Pa * Z9.F' + Z9.Qd;
        Mt = Zb.F * Mt; Pb = Zb.F * Pb * Zb.F' + Zb.Qd;
        Ka_ = (Pa * Z9.H') / (Z9.H * Pa * Z9.H' + Rn);
        Mx = Mx + Ka_ * (Z9.H * X - Z9.H * Mx); Pa = Pa - Ka_ * Z9.H * Pa; Pa = 0.5 * (Pa + Pa');
        Kb_ = (Pb * Zb.H') / (Zb.H * Pb * Zb.H' + Rn);
        Mt = Mt + Kb_ * (Zf.H * Xt - Zb.H * Mt); Pb = Pb - Kb_ * Zb.H * Pb; Pb = 0.5 * (Pb + Pb');
        if mod(k, 12) == 0
            kk = kk + 1;
            rl(1, kk) = sum(Mx(iE, :).^2) / Pa(iE, iE);
            rl(2, kk) = sum(Mt(iE, :).^2) / Pb(iE, iE);
        end
    end
    [~, ia, ib_] = intersect(yrs9, yl);
    c9.kf_check = max(abs(rl(1, ib_) - c9.rho2(4, ia)) ./ c9.rho2(4, ia));
    c9.kf_check_closure = max(abs(rl(2, [1 3 10 30]) - rho2(4, [1 3 10 30])) ./ rho2(4, [1 3 10 30]));
    c9.long_years = yl; c9.long_rho2_legacy = rl(1, :); c9.long_rho2_closure = rl(2, :);
    late = yl >= 200;
    pl = polyfit(log(yl(late)), log(rl(1, late)), 1); pc = polyfit(log(yl(late)), log(rl(2, late)), 1);
    [pk, ipk] = max(rl(1, :));
    c9.slope_legacy_late = pl(1); c9.slope_closure_late = pc(1); c9.peak_rho2_E = pk; c9.peak_year_E = yl(ipk);
    c9.horizon = T.clay.horizon;
    R.D9 = c9;
    fprintf('D9 legacy omitted: rho^2(E) %s | cov90(E) min %.3f | rho^2(h0) %s\n', mat2str(c9.rho2(4, :), 3), ...
        min(c9.cov90(4, :)), mat2str(c9.rho2(1, [1 6 10 16]), 3));
    fprintf('D9 filter to %d y (checks %.1e %.1e): legacy peak %.3f at %d y, rho^2 at 100/200/300 y %.4f %.4f %.4f, late slope %.3f | closure late slope %.3f\n', ...
        nY, c9.kf_check, c9.kf_check_closure, pk, yl(ipk), rl(1, [100 200 300]), pl(1), pc(1));
    R.seconds = toc;
    fprintf('done in %.0f s\n', R.seconds);
    save(fullfile(fileparts(mfilename('fullpath')), 'out', 'deceive.mat'), 'R');
end

function [sd, rho2, cov90, rmse, sdh] = extra_obs(Zb, Zf, nd, ith, Cth, vE, vEf, rb, rf, sdo)
% Adds one direct observation of a constant to the first nd data. rb: its row in the reduced state (empty
% when the reduced model cannot see it), rf: its row in the full state, sdo: its standard deviation.
    nb = Zb.S.N;
    if isempty(rb)
        [Cr, Kr] = mg_post(Zb.P0, Zb.B.Cxy, Zb.B.S, nd); Gt = Zf.B.Phi(1:nd, ith);
    else
        Pha = [Zb.B.Phi(1:nd, :); rb];
        Sa = Pha * Zb.P0 * Pha'; Sa(1:nd, 1:nd) = Sa(1:nd, 1:nd) + Zb.B.Sp(1:nd, 1:nd);
        Sa = Sa + diag([Zb.B.R(1:nd); sdo^2]);
        [Cr, Kr] = mg_post(Zb.P0, Zb.P0 * Pha', Sa, nd + 1);
        Gt = [Zf.B.Phi(1:nd, ith); rf(ith)];
    end
    sd = sqrt(vE' * Cr * vE);
    D = mg_deceive(Kr' * vE, Gt, Cth, sd);
    rho2 = D.rho2; cov90 = D.cov90; rmse = sd * sqrt(1 + rho2);
    if isempty(rf)
        Cf = mg_post(Zf.P0, Zf.B.Cxy, Zf.B.S, nd);
    else
        Phf = [Zf.B.Phi(1:nd, :); rf];
        Sf = Phf * Zf.P0 * Phf'; Sf(1:nd, 1:nd) = Sf(1:nd, 1:nd) + Zf.B.Sp(1:nd, 1:nd);
        Sf = Sf + diag([Zf.B.R(1:nd); sdo^2]);
        Cf = mg_post(Zf.P0, Zf.P0 * Phf', Sf, nd + 1);
    end
    sdh = sqrt(vEf' * Cf * vEf);
end
