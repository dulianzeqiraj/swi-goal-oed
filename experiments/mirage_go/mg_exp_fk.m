function R = mg_exp_fk()
%MG_EXP_FK  Fushe-Kuqe: what a monitoring network can learn about the initial and boundary conditions of
%the confined gravels, and when its estimates deceive. Three diffusivities of the cover (0.01, 0.1 and
%1 m^2/d); the network is the 17 blocks of the workbook wells, read monthly (sd 0.02 m).
%
%   FK1  information horizons of the cover (Proposition 1(b), Corollary 1): map of 1/(2 a_1), slowest modes.
%   FK2  posterior sd of the four goals against the record (1 to 20 years), honest model.
%   FK3  deception: (R1) the analyst omits the recharge closure of the seven zones; (R2) the analyst starts
%        the cover in equilibrium (omits the legacy deficit, mean 0 or 1 m in the well field). Deception
%        index of each goal against the record, maps of the deception of the local initial head after
%        10 years, the legacy deception to 60 years by the Kalman filter (Corollary 3).
%   FK4  design after 10 years: one added measurement (a piezometer at one of the eleven candidate blocks,
%        a tide gauge, a meter of the abstraction with sd 1000 m3/d, a chloride-mass-balance recharge of
%        one zone with sd 0.1 R) ranked by the reported sd, the true error and the honest sd of E.
%   Writes res_fk/fk_results.mat and res_fk/log_fk.txt (derived from the data workbook; not in git).

    mg_setup(); here = fileparts(mfilename('fullpath')); outd = fullfile(here, 'res_fk');
    lg = fopen(fullfile(outd, 'log_fk.txt'), 'w'); T0 = tic;
    say = @(varargin) fprintf_both(lg, varargin{:});
    Ds = [0.01 0.1 1]; yrs = [1 2 3 5 7 10 15 20]; nG = 4;
    base = {'eta_ia', 'rho', 'eta0', 'E'};
    for sc = 1:numel(Ds)
        T = mg_fk_model(Ds(sc)); n = T.n; o = T.opt;
        fulln = [base, T.thnames];
        Sf = mg_build(T.G, fulln); Sb = mg_build(T.G, base);
        [Ff, Qf] = mg_disc(Sf.A, Sf.Qc, o.dt);
        nb = Sb.N; ith = nb + (1:numel(T.thnames)); nh = Sb.nh;
        chk = max([norm(Ff(ith, 1:nb), 'fro'), norm(Ff(ith, ith) - eye(numel(ith)), 'fro'), norm(Qf(ith, :), 'fro')]);
        Fb = Ff(1:nb, 1:nb); Qb = Qf(1:nb, 1:nb);
        wells = double(T.blk.wells_blk(:)); m = numel(wells);
        [Hf, sg] = T.obs(Sf, wells, false); Hb = Hf(:, 1:nb);
        P0f = T.prior(Sf, true); P0b = P0f(1:nb, 1:nb); P0a = T.prior(Sb, false);
        Gf = T.goals(Sf); Vf = Gf.V; V = Vf(1:nb, :);
        Dd = hypot(T.xy(:, 1) - T.xy(:, 1)', T.xy(:, 2) - T.xy(:, 2)');
        Cl = o.sd_leg^2 * exp(-Dd / o.ell_leg);
        Ll = [zeros(n); kron(T.kappa(:), eye(n))];               % legacy deficit -> head states
        lag = norm(P0b(1:nh, 1:nh) - P0a(1:nh, 1:nh) - Ll * Cl * Ll', 'fro') / norm(P0b(1:nh, 1:nh), 'fro');
        key = sprintf('D%g', Ds(sc)); key = strrep(key, '.', 'p');
        % ------------------------------------------------------------ FK1: horizons and slow modes
        hz = T.horizon;
        lam = sort(real(eig(-Sb.A(1:nh, 1:nh))));
        r.horizon = hz'; r.horizon_stats = [min(hz), median(hz), max(hz)];
        r.frac_area_horizon_gt10 = sum(T.area(hz > 10)) / sum(T.area);
        r.slowest_rates = lam(1:5)'; r.n_le_a1max = sum(lam <= max(T.clay.a(:, 1)) * (1 + 1e-12));
        say('%s: D %.2f m2/d | structure %.1e legacy split %.1e | horizon min/median/max %.2f %.2f %.2f yr, share of area above 10 yr %.2f | slowest modes %s /yr, %d of %d no faster than max a_1\n', ...
            key, Ds(sc), chk, lag, r.horizon_stats, r.frac_area_horizon_gt10, mat2str(lam(1:3)', 3), r.n_le_a1max, nh);
        % ------------------------------------------------------------ batch law over 20 years
        ns = round(max(yrs) / o.dt);
        Bf = mg_batch_lr(Ff, Qf, Hf, sg, P0f, ns);
        Phb = Bf.Phi(:, 1:nb); Gth = Bf.Phi(:, ith); Cth = P0f(ith, ith);
        Gleg = Phb(:, 1:nh) * Ll;
        Sbase = Phb * P0b * Phb' + Bf.Sp + diag(Bf.R); Sbase = 0.5 * (Sbase + Sbase');
        Sana = Phb * P0a * Phb' + Bf.Sp + diag(Bf.R); Sana = 0.5 * (Sana + Sana');
        mleg = zeros(n, 1); mleg(T.wf) = 1;                       % a mean deficit of 1 m in the well field
        nY = numel(yrs);
        sdH = zeros(nG, nY); sd1 = sdH; sd2 = sdH; rho1 = sdH; rho2l = sdH; rho2t = sdH; beta2 = sdH;
        cov1 = sdH; cov2 = sdH; cov2b = sdH;
        for a = 1:nY
            nd = round(yrs(a) / o.dt) * m;
            Cf = mg_post(P0f, Bf.Cxy, Bf.S, nd); sdH(:, a) = sqrt(diag(Vf' * Cf * Vf));
            [C1, K1] = mg_post(P0b, P0b * Phb', Sbase, nd); sd1(:, a) = sqrt(diag(V' * C1 * V));
            [C2, K2] = mg_post(P0a, P0a * Phb', Sana, nd); sd2(:, a) = sqrt(diag(V' * C2 * V));
            for g = 1:nG
                D1 = mg_deceive(K1' * V(:, g), Gth(1:nd, :), Cth, sd1(g, a));
                rho1(g, a) = D1.rho2; cov1(g, a) = D1.cov90;
                if g == 2, continue; end                          % the deficit is not in the R2 model
                Dl = mg_deceive(K2' * V(:, g), Gleg(1:nd, :), Cl, sd2(g, a), mleg);
                Dt = mg_deceive(K2' * V(:, g), Gth(1:nd, :), Cth, sd2(g, a));
                rho2l(g, a) = Dl.rho2; rho2t(g, a) = Dt.rho2; beta2(g, a) = Dl.beta;
                s = sqrt(1 + Dl.rho2 + Dt.rho2); z = mg_ninv(0.95);
                cov2(g, a) = 2 * mg_ncdf(z / s) - 1;
                cov2b(g, a) = mg_ncdf((z - Dl.beta) / s) - mg_ncdf((-z - Dl.beta) / s);
            end
            if yrs(a) == 10
                % deception maps of the local initial head (closure omitted; legacy omitted)
                KG1 = K1(1:n, :) * Gth(1:nd, :); KG2 = K2(1:n, :) * Gleg(1:nd, :);
                r.map_rho2_closure = (sum((KG1 * sqrtm(Cth)).^2, 2) ./ diag(C1(1:n, 1:n)))';
                r.map_rho2_legacy = (sum((KG2 * mg_factor(Cl)).^2, 2) ./ diag(C2(1:n, 1:n)))';
                % deception spectrum of the closure on the initial-head field (Proposition 4)
                Aw = KG1 * Cth * KG1'; Cw = C1(1:n, 1:n);
                Lw = chol(0.5 * (Cw + Cw'), 'lower'); Mw = Lw \ (Lw \ Aw)'; Mw = 0.5 * (Mw + Mw');
                [Ue, De] = eig(Mw); [ev, oo] = sort(diag(De), 'descend'); Ue = Ue(:, oo);
                r.spectrum = ev(1:10)'; r.worst_goal = (Lw' \ Ue(:, 1))';
                r.worst_goal = r.worst_goal / max(abs(r.worst_goal));
                K1_10 = K1; C1_10 = C1; nd10 = nd;
            end
        end
        r.years = yrs; r.sd_honest = sdH; r.sd_R1 = sd1; r.sd_R2 = sd2; r.rho2_R1 = rho1; r.cov90_R1 = cov1;
        r.rho2_R2_legacy = rho2l; r.rho2_R2_closure = rho2t; r.beta_R2 = beta2; r.cov90_R2 = cov2;
        r.cov90_R2_mean = cov2b; r.prior_sd = sqrt(diag(Vf' * P0f * Vf))'; r.price = (sdH ./ sd1).^2;
        say('   prior sd %s\n', mat2str(r.prior_sd, 3));
        for g = 1:nG
            say('   %-5s honest sd %s | R1 sd %s rho %s | R2 sd %s rho(leg) %s rho(clos) %s beta %s\n', Gf.names{g}, ...
                mat2str(sdH(g, [1 4 6 8]), 3), mat2str(sd1(g, [1 4 6 8]), 3), mat2str(sqrt(rho1(g, [1 4 6 8])), 3), ...
                mat2str(sd2(g, [1 4 6 8]), 3), mat2str(sqrt(rho2l(g, [1 4 6 8])), 3), mat2str(sqrt(rho2t(g, [1 4 6 8])), 3), ...
                mat2str(beta2(g, [1 4 6 8]), 3));
        end
        say('   coverage of 90%% for E: R1 %s | R2 %s, with a 1 m mean deficit %s | price of honesty for E %s\n', ...
            mat2str(cov1(4, [1 4 6 8]), 3), mat2str(cov2(4, [1 4 6 8]), 3), mat2str(cov2b(4, [1 4 6 8]), 3), ...
            mat2str(r.price(4, [1 4 6 8]), 3));
        say('   deception spectrum of the closure on the initial heads %s | local initial head rho^2 (closure) max %.3f, (legacy) max %.3f\n', ...
            mat2str(r.spectrum(1:8), 3), max(r.map_rho2_closure), max(r.map_rho2_legacy));
        % ------------------------------------------------------------ information clock of the deficit
        nT = round(40 / o.dt); info = zeros(1, nT); v = V(:, 2);
        x = P0b * v / (v' * P0b * v);
        for k = 1:nT
            x = Fb * x; info(k) = sum((Hb * x).^2 ./ sg.^2);
        end
        cum = cumsum(info) / sum(info); tt = (1:nT) * o.dt;
        r.leg_half_time = tt(find(cum >= 0.5, 1)); r.leg_t90 = tt(find(cum >= 0.9, 1));
        say('   information on the deficit of the well field: half by %.2f yr, 90%% by %.2f yr\n', r.leg_half_time, r.leg_t90);
        % ------------------------------------------------------------ legacy deception to 60 years (filter)
        if sc == 1
            nL = round(60 / o.dt); Rn = diag(sg.^2); iE = Sb.idx.E;
            Lc = mg_factor(Cl); X = Ll * Lc; X = [X; zeros(nb - nh, size(X, 2))];
            Xt = zeros(Sf.N, numel(ith)); Xt(ith, :) = sqrtm(Cth);
            Mx = zeros(nb, size(X, 2)); Mt = zeros(nb, numel(ith)); Pa = P0a; Pb = P0b;
            rl = zeros(2, 60); kk = 0;
            for k = 1:nL
                X = Fb * X; Xt = Ff * Xt;
                Mx = Fb * Mx; Pa = Fb * Pa * Fb' + Qb; Mt = Fb * Mt; Pb = Fb * Pb * Fb' + Qb;
                Ka = (Pa * Hb') / (Hb * Pa * Hb' + Rn);
                Mx = Mx + Ka * (Hb * X - Hb * Mx); Pa = Pa - Ka * Hb * Pa; Pa = 0.5 * (Pa + Pa');
                Kb = (Pb * Hb') / (Hb * Pb * Hb' + Rn);
                Mt = Mt + Kb * (Hf * Xt - Hb * Mt); Pb = Pb - Kb * Hb * Pb; Pb = 0.5 * (Pb + Pb');
                if mod(k, 12) == 0
                    kk = kk + 1; rl(1, kk) = sum(Mx(iE, :).^2) / Pa(iE, iE); rl(2, kk) = sum(Mt(iE, :).^2) / Pb(iE, iE);
                end
            end
            r.long_years = 1:60; r.long_rho2_legacy = rl(1, :); r.long_rho2_closure = rl(2, :);
            r.long_check = max(abs(rl(1, yrs) - rho2l(4, :)) ./ rho2l(4, :));
            [pk, ipk] = max(rl(1, :));
            say('   filter to 60 yr (check %.1e): legacy rho^2(E) peak %.3f at %d yr, at 20/40/60 yr %.3f %.3f %.3f; closure %.1f %.1f %.1f\n', ...
                r.long_check, pk, ipk, rl(1, [20 40 60]), rl(2, [20 40 60]));
        end
        % ------------------------------------------------------------ FK4: one added measurement (10 years)
        cand = [double(T.blk.sites_blk(:)); double(T.blk.supply_blk(:))];
        cand = unique(cand(~ismember(cand, wells)), 'stable');
        nc = numel(cand); rows = [wells; cand];
        [He, se] = T.obs(Sf, rows, true);                      % wells, candidate blocks, tide gauge
        me = size(He, 1); ns10 = round(10 / o.dt);
        Be = mg_batch_lr(Ff, Qf, He, se, P0f, ns10);
        Phe = Be.Phi(:, 1:nb); Gte = Be.Phi(:, ith);
        vE = V(:, 4); vEf = Vf(:, 4); iEf = Sf.idx.E; iEb = Sb.idx.E;
        names = {}; rep = []; tru = []; hon = []; rr = []; cv = [];
        opts = [{'none'}, arrayfun(@(b) sprintf('piezometer block %d', b), cand', 'UniformOutput', false), ...
                {'tide gauge', 'meter of E'}, arrayfun(@(k) sprintf('CMB recharge zone %d', T.zones(k)), 1:numel(ith), 'UniformOutput', false)];
        for c = 1:numel(opts)
            sel = 1:m; extra_b = zeros(0, nb); extra_f = zeros(0, Sf.N); sde = [];
            if c >= 2 && c <= nc + 1, sel = [1:m, m + c - 1]; end
            if strcmp(opts{c}, 'tide gauge'), sel = [1:m, me]; end
            if strcmp(opts{c}, 'meter of E')
                extra_b = full(sparse(1, iEb, 1, 1, nb)); extra_f = full(sparse(1, iEf, 1, 1, Sf.N)); sde = 1000;
            end
            if strncmp(opts{c}, 'CMB', 3)
                k = c - (nc + 3); extra_f = full(sparse(1, ith(k), 1, 1, Sf.N)); sde = 0.1 * 5e-4 * 365.25;
                extra_b = [];                                      % invisible to the reduced model
            end
            idx = reshape((0:ns10 - 1) * me + sel(:), [], 1);
            % reduced analyst (closure omitted)
            Phr = Phe(idx, :); Gtr = Gte(idx, :); Rr = Be.R(idx); Spr = Be.Sp(idx, idx);
            if ~isempty(extra_b)
                Phr = [Phr; extra_b]; Gtr = [Gtr; zeros(1, numel(ith))]; Rr = [Rr; sde^2]; Spr = blkdiag(Spr, 0);
            end
            Sr = Phr * P0b * Phr' + Spr + diag(Rr); Sr = 0.5 * (Sr + Sr');
            [Cr, Kr] = mg_post(P0b, P0b * Phr', Sr);
            s1 = sqrt(vE' * Cr * vE); D = mg_deceive(Kr' * vE, Gtr, Cth, s1);
            % honest analyst
            Phh = Be.Phi(idx, :); Rh = Be.R(idx); Sph = Be.Sp(idx, idx);
            if ~isempty(extra_f)
                Phh = [Phh; extra_f]; Rh = [Rh; sde^2]; Sph = blkdiag(Sph, 0);
            end
            Sh = Phh * P0f * Phh' + Sph + diag(Rh); Sh = 0.5 * (Sh + Sh');
            Ch = mg_post(P0f, P0f * Phh', Sh);
            names{end + 1} = opts{c}; rep(end + 1) = s1; rr(end + 1) = D.rho2; cv(end + 1) = D.cov90; %#ok<AGROW>
            tru(end + 1) = s1 * sqrt(1 + D.rho2); hon(end + 1) = sqrt(vEf' * Ch * vEf); %#ok<AGROW>
        end
        [~, p1] = min(rep); [~, p2] = min(tru); [~, p3] = min(hon);
        r.design = struct('names', {names}, 'reported_sd', rep, 'rho2', rr, 'cov90', cv, 'true_rmse', tru, ...
            'honest_sd', hon, 'cand_blocks', cand', 'pick_reported', names{p1}, 'pick_true', names{p2}, ...
            'pick_honest', names{p3});
        for c = 1:numel(names)
            say('   FK4 %-24s reported sd %7.1f | rho %6.2f cov90 %.3f true rmse %7.1f | honest sd %7.1f\n', names{c}, ...
                rep(c), sqrt(rr(c)), cv(c), tru(c), hon(c));
        end
        say('   FK4 picks: reported %s | true error %s | honest %s\n', names{p1}, names{p2}, names{p3});
        r.wells = wells'; r.wf = T.wf'; r.D = Ds(sc);
        R.(key) = r; clear r;
        say('   (%.0f s)\n', toc(T0));
    end
    R.Ds = Ds; R.goal_names = Gf.names; R.goal_labels = Gf.labels;
    R.xy = T.xy; R.area = T.area; R.cover = T.blk.cover(:)'; R.zone = double(T.blk.zone(:))';
    R.sites = double(T.blk.sites_blk(:))'; R.supply = double(T.blk.supply_blk(:))';
    fclose(lg);
    save(fullfile(outd, 'fk_results.mat'), 'R');
end

function fprintf_both(fid, varargin)
    fprintf(varargin{:}); fprintf(fid, varargin{:});
end
