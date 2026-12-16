function pr_exp_fk()
%PR_EXP_FK  Field study (Fushe-Kuqe aquifer): designs of five head wells for the intruded area when the
%   prior of the conductivity field is disputed. Needs out/fk_moments.mat (PR_EXP_FK_MOMENTS).
%   Part 1 uses the linearised model of the published study; Part 2 the moments of the non-linear model,
%   with the design sample A for every choice and the validation sample B for every reported risk.
%   Writes out/fk.mat and res/log_fk.txt.
    here = pr_setup(); lg = fopen(fullfile(here, 'res', 'log_fk.txt'), 'w'); t0 = tic;
    say = @(varargin) both(lg, varargin{:});
    F = pr_fk_model(); C = pr_fk_class(F); L = load(fullfile(here, 'out', 'fk_moments.mat')); EA = L.EA; EB = L.EB;
    m = numel(F.id); n = size(F.G, 2); K = C.K + 1; k = 5; O = struct();
    labels = [{['nominal: ' C.nom.label]}, cellfun(@(p) p.label, C.pr, 'UniformOutput', false)];
    O.labels = labels; O.id = F.id; O.xy = F.xy; O.m = m; O.n = n; O.K = K; O.k = k; O.N = EA.N;
    O.rho = [C.nom.rho, cellfun(@(p) p.rho, C.pr)]; O.Lc = [C.nom.Lc, cellfun(@(p) p.Lc, C.pr)];
    O.zonal = [false, cellfun(@(p) p.zonal, C.pr)]; O.delta = C.delta'; O.Kf = C.Kf';
    O.zK = F.zK; O.zfac = F.zfac; O.pil = F.pil; O.base = F.R.baseArea; O.Nc = F.R.Nc; O.sn = F.R.P.sn;
    say('Fushe-Kuqe: %d candidate wells of %d, %d zones, %d cells, baseline intruded area %.2f km2\n', m, F.nw, n, F.R.Nc, O.base);
    Rr = F.R; H0 = nan(Rr.ny, Rr.nx); H0(Rr.act) = Rr.h0; Zg = zeros(Rr.ny, Rr.nx); Zg(Rr.act) = Rr.zone;
    O.map = struct('Bk', Rr.Bk, 'xs', Rr.xs, 'ys', Rr.ys, 'H0', H0, 'Z', Zg, 'xyAll', F.xyAll, 'hcrit', Rr.hcrit);
    O.idAll = F.idAll; O.area = Rr.Nc * Rr.area / 1e6;
    say('prior of the builder reproduced: max difference %.1e\n', max(max(abs(C.nom.cov - F.R.GamF))));
    say('zonal shift of the mean: %s\n', mat2str(C.delta', 3));
    e1 = zeros(1, K); e1(1) = 1;
    pub = {'P21', 'A12', 'A13', 'A21', 'A10'}; [~, Sp] = ismember(pub, F.id); Sp = sort(Sp);

    % ---------------------------------------------------------------- Part 1: linearised model
    Ml = [{C.nom.cov}, C.M]; Ql = pr_pre(F.G, F.h, F.gn, Ml);
    [Snl, vnl] = pr_enum_bayes(Ql, k, e1);
    [~, anl] = pr_bayes(Ql, Snl, e1); rnl = pr_risks(Ql, Snl, anl);
    Rnl = pr_minimax(Ql, Snl, 1e-10);
    El = pr_enum(Ql, k, Snl, 0.05, 1e-10); [Rrl, lrl, arl, irl] = pr_minimax(Ql, El.S, 1e-12);
    [LBl, ~, ~, il] = pr_relax(Ql, k, lrl);
    O.lin = struct('priorsd', sqrt(Ql.s), 'Sn', Snl, 'sdn', sqrt(vnl), 'plug', sqrt(rnl), 'mmn', sqrt(Rnl), ...
        'Sr', El.S, 'sdr', sqrt(Rrl), 'lam', lrl, 'risks', sqrt(irl.risks), 'sdr_nom', sqrt(pr_bayes(Ql, El.S, e1)), ...
        'n', El.n, 'nfull', El.nfull, 'near', numel(El.listR), 'lb', sqrt(LBl), 'relub', sqrt(il.ub), ...
        'pub_nom', sqrt(pr_bayes(Ql, Sp, e1)), 'pub_mm', sqrt(pr_minimax(Ql, Sp, 1e-10)));
    say('\nPart 1, linearised model\nprior sd of the goal (km2): %s\n', mat2str(sqrt(Ql.s), 3));
    say('nominal design %s: reported sd %.3f, worst sd of its estimate %.3f, minimax sd %.3f\n', names(F, Snl), sqrt(vnl), sqrt(max(rnl)), sqrt(Rnl));
    say('robust design %s: minimax sd %.3f (sd under the nominal prior %.3f); %d subsets, %d solved in full\n', names(F, El.S), sqrt(Rrl), O.lin.sdr_nom, El.n, El.nfull);
    say('least-favourable weights: %s\n', mat2str(lrl, 3));
    say('relaxation: lower bound sd %.3f (variance ratio optimum/bound %.3f)\n', sqrt(LBl), Rrl / LBl);
    say('published wells %s: sd %.3f nominal, %.3f minimax\n', names(F, Sp), O.lin.pub_nom, O.lin.pub_mm);
    % what the network cannot see, and the path of wide priors
    gam = [1 2 4 8 16 64 256]; O.wide.gam = gam; O.wide.un = zeros(1, 2); O.wide.Sg = zeros(numel(gam), k); O.wide.vg = zeros(numel(gam), 3);
    [~, O.wide.un(1)] = pr_wide(F.G(Snl, :), F.h, F.gn(Snl), C.nom.cov);
    [~, O.wide.un(2)] = pr_wide(F.G(El.S, :), F.h, F.gn(El.S), C.nom.cov);
    for q = 1:numel(gam)
        Qg = pr_pre(F.G, F.h, F.gn, {gam(q) * C.nom.cov}); [Sg, vg] = pr_enum_bayes(Qg, k, 1);
        O.wide.Sg(q, :) = Sg; O.wide.vg(q, :) = [vg, pr_bayes(Qg, Snl, 1), gam(q) * pr_wide(F.G(Sg, :), F.h, F.gn(Sg), C.nom.cov)];
    end
    Cc = nchoosek(1:m, k); d2 = zeros(size(Cc, 1), 1);
    for q = 1:size(Cc, 1), d2(q) = pr_wide(F.G(Cc(q, :), :), F.h, F.gn(Cc(q, :)), C.nom.cov); end
    [dmin, qb] = min(d2); O.wide.Sinf = Cc(qb, :); O.wide.uinf = dmin / (F.h * C.nom.cov * F.h');
    say('unseen share of the goal: nominal design %.4f, robust %.4f, best possible with %d wells %.4f (%s)\n', O.wide.un(1), O.wide.un(2), k, O.wide.uinf, names(F, O.wide.Sinf));

    % ---------------------------------------------------------------- Part 2: non-linear model, moments
    yref = EA.Ey(:, 1); qref = EA.Eq(1);
    QA = pr_pre_mom(EA, yref, qref, F.gn, true); QB = pr_pre_mom(EB, yref, qref, F.gn, true); off = QA.fix;
    QB0 = pr_pre_mom(EB, F.h0w, O.base, F.gn, false);
    O.ens.mean = EA.Eq; O.ens.sd = sqrt(EA.Eqq - EA.Eq.^2); O.ens.meanB = EB.Eq; O.ens.sdB = sqrt(EB.Eqq - EB.Eq.^2);
    say('\nPart 2, non-linear model (N = %d draws per prior and sample)\n', EA.N);
    say('goal under each prior, mean (km2): %s\n', mat2str(EA.Eq, 4)); say('goal, sd (km2): %s\n', mat2str(O.ens.sd, 3));
    [Sne, vne] = pr_enum_bayes(QA, k, e1);
    Rne = pr_minimax(QA, Sne, 1e-10);
    Ee = pr_enum(QA, k, Sne, 0.05, 1e-10);
    piu = ones(1, K) / K; [Sav, vav] = pr_enum_bayes(QA, k, piu);
    D = {[Sp off], [Snl off], Sne, [El.S off], Ee.S, Sav}; dn = {'published', 'nominal, linearised', 'nominal', 'robust, linearised', 'robust', 'averaged'};
    O.ens.designs = zeros(numel(D), k); O.ens.dn = dn; nb = 20;
    O.ens.rep = zeros(1, numel(D)); O.ens.plugB = zeros(numel(D), K); O.ens.mmA = zeros(1, numel(D)); O.ens.mmB = zeros(numel(D), K);
    O.ens.lam = zeros(numel(D), K); O.ens.linB = zeros(numel(D), K); O.ens.seplug = zeros(numel(D), K); O.ens.semm = zeros(numel(D), K);
    O.ens.aplug = zeros(numel(D), k + 1); O.ens.amm = zeros(numel(D), k + 1);
    for d = 1:numel(D)
        S = D{d}; O.ens.designs(d, :) = S(1:k);
        [v, an] = pr_bayes(QA, S, e1); O.ens.rep(d) = sqrt(v); O.ens.plugB(d, :) = sqrt(pr_risks(QB, S, an));
        [R, lam, ar] = pr_minimax(QA, S, 1e-12); O.ens.mmA(d) = sqrt(R); O.ens.lam(d, :) = lam; O.ens.mmB(d, :) = sqrt(pr_risks(QB, S, ar));
        [~, al] = pr_bayes(Ql, S(1:k), e1); O.ens.linB(d, :) = sqrt(pr_risks(QB0, S(1:k), al));
        O.ens.aplug(d, :) = an'; O.ens.amm(d, :) = ar';
        [~, O.ens.seplug(d, :)] = sample_risk(EB, S(1:k), an, yref, qref, F.gn);
        [~, O.ens.semm(d, :)] = sample_risk(EB, S(1:k), ar, yref, qref, F.gn);
        say('%-20s %s: reported sd %.2f | validation: estimate of the nominal prior, worst sd %.2f; minimax estimate, worst sd %.2f (design sample %.2f); linearised estimate, worst %.2f\n', ...
            dn{d}, names(F, S(1:k)), O.ens.rep(d), max(O.ens.plugB(d, :)), max(O.ens.mmB(d, :)), O.ens.mmA(d), max(O.ens.linB(d, :)));
    end
    O.ens.Ee = struct('n', Ee.n, 'nfull', Ee.nfull, 'near', numel(Ee.listR), 'list', Ee.list(:, 1:k), 'listR', sqrt(Ee.listR));
    say('robust design: %d subsets, %d solved in full, %d within 5%% of the optimum in variance\n', Ee.n, Ee.nfull, numel(Ee.listR));
    say('least-favourable weights of the robust design: %s\n', mat2str(O.ens.lam(5, :), 3));
    say('risks (sd) of the robust estimate on the validation sample: %s\n', mat2str(O.ens.mmB(5, :), 4));
    say('risks (sd) of the nominal estimate on the validation sample: %s\n', mat2str(O.ens.plugB(3, :), 4));
    % paired comparison on the validation sample: nominal design and estimate against robust design and estimate
    [e2n] = sample_err2(EB, D{3}(1:k), O.ens.aplug(3, :)', yref, qref, F.gn); [e2r] = sample_err2(EB, D{5}(1:k), O.ens.amm(5, :)', yref, qref, F.gn);
    dd = e2n - e2r; O.ens.pair_mean = mean(dd, 1); O.ens.pair_se = std(dd, 0, 1) / sqrt(size(dd, 1));
    say('paired difference of squared errors, nominal minus robust, by prior (z): %s\n', mat2str(O.ens.pair_mean ./ O.ens.pair_se, 3));
    [LBe, ~, ~, ie] = pr_relax(QA, k, O.ens.lam(5, :)); O.ens.lb = sqrt(LBe); O.ens.relub = sqrt(ie.ub);
    say('relaxation: lower bound sd %.3f, relaxed game at most %.3f (variance ratio optimum/bound %.3f)\n', sqrt(LBe), sqrt(ie.ub), O.ens.mmA(5)^2 / LBe);
    % envelope: one ordinary design solve
    Aenv = cell(1, K); for j = 1:K, Aenv{j} = [QA.A(:, :, j) QA.b(:, j); QA.b(:, j)' QA.s(j)] + 1e-9 * eye(QA.m + 1); end
    Menv = pr_envelope(Aenv, 'fold'); Qenv = struct('m', QA.m, 'K', 1, 'gn', QA.gn, 'A', Menv(1:end - 1, 1:end - 1), 'b', Menv(1:end - 1, end), 's', Menv(end, end), 'fix', off);
    [Sen, ven] = pr_enum_bayes(Qenv, k, 1); Ren = pr_minimax(QA, Sen, 1e-10);
    O.ens.env = struct('S', Sen(1:k), 'bound', sqrt(ven), 'mm', sqrt(Ren));
    say('envelope design %s: bound sd %.2f, its minimax sd %.2f (optimum %.2f)\n', names(F, Sen(1:k)), sqrt(ven), sqrt(Ren), O.ens.mmA(5));
    % coverage of the intervals on the validation sample
    z = 1.959963984540054; randn('seed', 7); %#ok<RAND>
    O.ens.cov_plug = coverage(EB, D{3}(1:k), O.ens.aplug(3, :)', yref, qref, F.gn, z * O.ens.rep(3));
    O.ens.cov_mm = coverage(EB, D{5}(1:k), O.ens.amm(5, :)', yref, qref, F.gn, z * O.ens.mmA(5));
    say('coverage of the 95%% interval: nominal design with its reported sd %s\n', mat2str(O.ens.cov_plug, 3));
    say('coverage of the 95%% interval: robust design with the minimax sd %s\n', mat2str(O.ens.cov_mm, 3));
    % which dispute is worth settling: the optimum of the class restricted to one value of each factor
    fac = {'rho', O.rho, [0.5 1]; 'Lc', O.Lc, [4 8 16]; 'zonal', double(O.zonal), [0 1]}; O.ens.settle = struct('name', {}, 'value', {}, 'sd', {}, 'S', {});
    for f = 1:size(fac, 1)
        for val = fac{f, 3}
            keep = find(fac{f, 2} == val); if f == 1, keep = find(O.rho == val); end
            Qs = sub(QA, keep); Es = pr_enum(Qs, k, Ee.S, 0, 1e-9);
            O.ens.settle(end + 1) = struct('name', fac{f, 1}, 'value', val, 'sd', sqrt(Es.R), 'S', Es.S(1:k));
            say('settled %s = %g: optimum sd %.3f with %s\n', fac{f, 1}, val, sqrt(Es.R), names(F, Es.S(1:k)));
        end
    end
    % the dial between the averaged prior and the minimax design
    del = [0 0.003 0.01 0.03 0.1 0.3 1 3]; O.dial.delta = del; O.dial.R = zeros(3, numel(del)); O.dial.p = zeros(numel(del), K); O.dial.gap = zeros(1, numel(del));
    Sd = {Sav, Sne, Ee.S};
    for q = 1:numel(del)
        for d = 1:3
            [Rd, p, ~, nfo] = pr_kl(QA, Sd{d}, piu, del(q)); O.dial.R(d, q) = sqrt(Rd);
            if d == 3, O.dial.p(q, :) = p; O.dial.gap(q) = abs(nfo.dual - nfo.primal) / nfo.dual; end
        end
    end
    O.dial.Sav = Sav(1:k); O.dial.klmax = sum(O.ens.lam(5, O.ens.lam(5, :) > 0) .* log(O.ens.lam(5, O.ens.lam(5, :) > 0) * K));
    say('dial (sd): averaged design %s | nominal %s | robust %s; duality gaps up to %.1e\n', mat2str(O.dial.R(1, :), 4), mat2str(O.dial.R(2, :), 4), mat2str(O.dial.R(3, :), 4), max(O.dial.gap));
    % budget: one to seven wells
    kk = 1:7; O.bud.k = kk; O.bud.nom = zeros(numel(kk), 3); O.bud.rob = zeros(numel(kk), 3); O.bud.lb = zeros(1, numel(kk));
    O.bud.Sn = zeros(numel(kk), max(kk)); O.bud.Sr = zeros(numel(kk), max(kk)); O.bud.nfull = zeros(1, numel(kk));
    for q = 1:numel(kk)
        kq = kk(q); [Sq, vq] = pr_enum_bayes(QA, kq, e1); [~, aq] = pr_bayes(QA, Sq, e1);
        Rq = pr_minimax(QA, Sq, 1e-9); Eq = pr_enum(QA, kq, Sq, 0, 1e-9); [~, lq, arq] = pr_minimax(QA, Eq.S, 1e-11);
        O.bud.nom(q, :) = [sqrt(vq), sqrt(max(pr_risks(QB, Sq, aq))), sqrt(Rq)];
        O.bud.rob(q, :) = [sqrt(pr_bayes(QA, Eq.S, e1)), sqrt(max(pr_risks(QB, Eq.S, arq))), sqrt(Eq.R)];
        O.bud.lb(q) = sqrt(pr_relax(QA, kq, lq)); O.bud.Sn(q, 1:kq) = Sq(1:kq); O.bud.Sr(q, 1:kq) = Eq.S(1:kq); O.bud.nfull(q) = Eq.nfull;
        say('%d wells: nominal %s reported %.2f, worst (validation) %.2f | robust %s minimax %.2f, worst (validation) %.2f | bound %.2f (%.0f s)\n', ...
            kq, names(F, Sq(1:kq)), O.bud.nom(q, 1), O.bud.nom(q, 2), names(F, Eq.S(1:kq)), O.bud.rob(q, 3), O.bud.rob(q, 2), O.bud.lb(q), toc(t0));
    end
    O.seconds = toc(t0); save('-v7', fullfile(here, 'out', 'fk.mat'), '-struct', 'O');
    say('done in %.0f s\n', O.seconds); fclose(lg);
end

function both(lg, varargin)
    fprintf(varargin{:}); fprintf(lg, varargin{:});
end

function s = names(F, S)
    s = strjoin(F.id(S)', ' ');
end

function Qs = sub(Q, keep)
    Qs = Q; Qs.K = numel(keep); Qs.A = Q.A(:, :, keep); Qs.b = Q.b(:, keep); Qs.s = Q.s(keep);
end

function e2 = sample_err2(E, S, a, yref, qref, gn)
% Squared errors of the estimate on the draws of the sample, with the noise variance added in expectation.
    K = size(E.q, 2); N = size(E.q, 1); e2 = zeros(N, K); k = numel(S);
    nz = sum(gn(S) .* a(1:k).^2); off = 0; if numel(a) > k, off = a(k + 1); end
    for j = 1:K
        Y = E.Y(S, :, j); e = (a(1:k)' * bsxfun(@minus, Y, yref(S)))' + off + qref - E.q(:, j);
        e2(:, j) = e.^2 + nz;
    end
end

function [r, se] = sample_risk(E, S, a, yref, qref, gn)
    e2 = sample_err2(E, S, a, yref, qref, gn); r = sqrt(mean(e2, 1)); se = std(e2, 0, 1) / sqrt(size(e2, 1)) ./ (2 * r);
end

function c = coverage(E, S, a, yref, qref, gn, half)
% Share of the draws whose error, with a fresh noise draw, lies within +-half.
    K = size(E.q, 2); N = size(E.q, 1); c = zeros(1, K); k = numel(S);
    off = 0; if numel(a) > k, off = a(k + 1); end
    for j = 1:K
        Y = E.Y(S, :, j) + bsxfun(@times, sqrt(gn(S)), randn(k, N));
        e = (a(1:k)' * bsxfun(@minus, Y, yref(S)))' + off + qref - E.q(:, j);
        c(j) = mean(abs(e) <= half);
    end
end
