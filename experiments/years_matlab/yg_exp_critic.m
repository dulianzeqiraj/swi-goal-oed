function yg_exp_critic()
%YG_EXP_CRITIC  E6. The critic on one record (Theorem 4). (a) The long-run variance of the logged cost: exact
%   (Stein equation), modal decomposition, check by simulation. (b) Clay memory and operators' gain: the
%   integrated autocorrelation time against the relaxation (mixing) time; model-free and physics-based
%   evaluation of the average cost; evaluation against control. (c) Different costs on the same chain.
    here = yg_setup(); P0 = yg_par();
    P = P0;
    L = yg_logged(P, struct('g', 1, 'sd_e', 0.1));
    Hr = [L.Hy(2, :); L.Hq]; Jr = [L.Jy(2, :); L.Jq]; Om = diag([1 P.R]);
    R = yg_lrv(L, Hr, Jr, Om);
    acf = yg_acf_quad(L, Hr, Jr, Om, 240);
    % simulation check (batch means)
    T = 240000; nr = 8; B = 2400;
    [Y, Qp] = yg_simlog(L, T, nr, 11);
    cc = squeeze(Y(2, :, :)) .^ 2 + P.R * Qp .^ 2;
    nb = floor(T / B); bm = zeros(nb, nr);
    for r = 1:nr, bm(:, r) = mean(reshape(cc(1:nb * B, r), B, nb))'; end
    lrv_bm = B * var(bm(:)); lrv_bm_se = B * std(var(bm)) / sqrt(nr);
    acf_sim = zeros(61, 1); x = cc - mean(cc(:));
    for k = 0:60, acf_sim(k + 1) = mean(mean(x(1 + k:end, :) .* x(1:end - k, :))); end
    E6.base = struct('mean', R.mean, 'var', R.var, 'lrv', R.lrv, 'tau', R.tau, 'trel', R.trel, 'slow', abs(R.slow), ...
        'slow_share', R.slow_share, 'modal_check', R.modal_check, 'lrv_bm', lrv_bm, 'lrv_bm_se', lrv_bm_se, ...
        'lam', abs(R.lam), 'mode_share', R.mode_share, 'Jop', L.J);
    E6.acf = acf; E6.acf_sim = acf_sim;
    fprintf('logged cost: tau %.3f (batch means %.3f +- %.3f of lrv %.4f), relaxation time %.1f months, slow-mode share %.4f\n', ...
        R.tau, lrv_bm / R.var, lrv_bm_se / R.var, R.lrv, R.trel, R.slow_share);
    % (b) sweep over clay retention a_cc and operators' gain
    accs = [0.95 0.98 0.99 0.995 0.998 0.999]; gs = [1 0.7 0.4];
    sw = zeros(numel(gs) * numel(accs), 12); r = 0;
    for ig = 1:numel(gs)
        for ia = 1:numel(accs)
            r = r + 1;
            Px = P0; Px.A0(4, 4) = accs(ia); Px.th8(8) = accs(ia);
            Lx = yg_logged(Px, struct('g', gs(ig), 'sd_e', 0.1));
            Rx = yg_lrv(Lx, [Lx.Hy(2, :); Lx.Hq], [Lx.Jy(2, :); Lx.Jq], Om);
            Gt = yg_lqg(Px.A0, Px.B0, Px.C, Px.V, Px.Sw, Px.Q, Px.R);
            Kop = gs(ig) * Gt.K;
            gr = zeros(4, 1); h = 1e-5;
            for j = 1:4
                e = zeros(4, 1); e(j) = h;
                gr(j) = (yg_jrule(Px, Px.th4 + e, 'phys4', Kop, 0.1, Px.A0, Px.B0) - yg_jrule(Px, Px.th4 - e, 'phys4', Kop, 0.1, Px.A0, Px.B0)) / (2 * h);
            end
            I = yg_fisher(Lx, Px, 'phys4');
            vp = gr' * (I \ gr);
            [~, oh] = yg_hess(Px, 'phys4');
            F = trace(oh.G / yg_fisher(yg_logged(Px, struct('g', gs(ig), 'sd_e', 0.1)), Px, 'phys4'));
            z = 1.96; eps = 0.01;
            yfree = z ^ 2 * Rx.lrv / (eps * Lx.J) ^ 2 / 12; yphys = z ^ 2 * vp / (eps * Lx.J) ^ 2 / 12;
            yctrl = F / (eps * Gt.J) / 12;
            sw(r, :) = [gs(ig), accs(ia), 1 / (1 - accs(ia)), Rx.trel, Rx.tau, Rx.slow_share, Lx.J, yfree, yphys, yctrl, Rx.lrv, vp];
            fprintf('g %.1f clay %.3f: relaxation %6.1f mo, tau %5.2f, slow share %.3f | +-1%% evaluation: model-free %7.0f y, physics %7.0f y | 1%% control %5.1f y\n', ...
                sw(r, [1 2 4 5 6 8 9 10]));
        end
    end
    E6.sweep = sw;
    % (c) different costs on the same chain (baseline operators): same mixing time, different loading
    sig = {'sentinel chloride record + pumping (logged cost)', [L.Hy(2, :); L.Hq], [L.Jy(2, :); L.Jq], Om
           'salinity of the capture zone (X + 0.5c)^2', P.CCL * L.Hz, P.CCL * L.Jz, 1
           'coastal head h^2', L.Hz(2, :), L.Jz(2, :), 1
           'pumping q^2', L.Hq, L.Jq, 1
           'soil moisture m^2', L.Hz(1, :), L.Jz(1, :), 1
           'clay salt c^2', L.Hz(4, :), L.Jz(4, :), 1
           'toe X^2', L.Hz(3, :), L.Jz(3, :), 1};
    cs = {};
    for i = 1:size(sig, 1)
        Ri = yg_lrv(L, sig{i, 2}, sig{i, 3}, sig{i, 4});
        cs{end + 1} = struct('name', sig{i, 1}, 'tau', Ri.tau, 'slow_share', Ri.slow_share, 'trel', Ri.trel); %#ok<AGROW>
        fprintf('%-50s tau %7.2f   slow-mode share %.3f\n', sig{i, 1}, Ri.tau, Ri.slow_share);
    end
    E6.costs = cs;
    % timid operators (gain 0.4): clay salt only
    Lt = yg_logged(P, struct('g', 0.4, 'sd_e', 0.1));
    Rc = yg_lrv(Lt, Lt.Hz(4, :), Lt.Jz(4, :), 1);
    E6.timid_clay = struct('tau', Rc.tau, 'slow_share', Rc.slow_share, 'trel', Rc.trel);
    save(fullfile(here, 'out', 'E6_critic.mat'), 'E6', '-v7');
end
