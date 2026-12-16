function pr_exp_facies(nrep)
%PR_EXP_FACIES  E2 and E3: the two-facies example and a study of random facies problems (linear, exact).
%   E2: two facies of six sites, three measurements, goal in the fine facies, cross-facies correlation
%   between 0.5 and 1. Risk curves of the nominal and the robust design, the design that is optimal for each
%   assumed correlation and what betting on it costs. E3: nrep (default 300) random problems with two or
%   three facies and a class of 4 to 16 priors; the nominal and the robust design are found by enumeration.
%   Writes out/facies.mat and res/log_facies.txt.
    if nargin < 1, nrep = 300; end
    here = pr_setup(); lg = fopen(fullfile(here, 'res', 'log_facies.txt'), 'w'); t0 = tic;
    say = @(varargin) both(lg, varargin{:});
    % ------------------------------------------------------------------ E2: worked example
    T = pr_facies(); k = 3; n = numel(T.fac); Q = pr_pre(T.G, T.h, T.gn, T.M); Qn = pr_pre(T.G, T.h, T.gn, {T.Mnom});
    [Sn, vn] = pr_enum_bayes(Qn, k, 1); [~, an] = pr_bayes(Qn, Sn, 1); rn = pr_risks(Q, Sn, an);
    [Rn, ln, amn] = pr_minimax(Q, Sn, 1e-13); E = pr_enum(Q, k, Sn, 0); [Rr, lr, ar] = pr_minimax(Q, E.S, 1e-13);
    rho = (0.5:0.005:1)'; W = struct('rho', rho, 'Sn', Sn, 'Sr', E.S, 'vn', vn, 'plug', rn, 'Rn', Rn, 'Rr', Rr, 'ln', ln, 'lr', lr, ...
        'rho0', T.par.rho0, 'vr_nom', pr_bayes(Qn, E.S, 1), 'mmn', pr_risks(Q, Sn, amn), 'mmr', pr_risks(Q, E.S, ar));
    W.bayes_n = zeros(size(rho)); W.bayes_r = W.bayes_n; W.opt = W.bayes_n; W.ncoarse = W.bayes_n; W.bet = W.bayes_n; W.betmm = W.bayes_n;
    Cc = nchoosek(1:n, k);
    for i = 1:numel(rho)
        Qi = pr_pre(T.G, T.h, T.gn, {T.D + rho(i) * T.C});
        W.bayes_n(i) = pr_bayes(Qi, Sn, 1); W.bayes_r(i) = pr_bayes(Qi, E.S, 1);
        [Si, W.opt(i)] = pr_enum_bayes(Qi, k, 1); W.ncoarse(i) = sum(T.fac(Si) == 1);
        [~, ai] = pr_bayes(Qi, Si, 1); W.bet(i) = max(pr_risks(Q, Si, ai)); W.betmm(i) = pr_minimax(Q, Si, 1e-11);
    end
    j = find(diff(W.ncoarse) ~= 0); W.switch = rho(j + 1)';
    c = T.h' - T.G(E.S, :)' * ar; W.cCc = c' * T.C * c;
    say('E2 two facies: nominal design %s (rho0 = %.2f) reported variance %.4f; its estimate over the class %s; minimax estimate on it %.4f\n', mat2str(Sn), T.par.rho0, vn, mat2str(rn, 4), Rn);
    say('   robust design %s: minimax variance %.4f, variance under the nominal prior %.4f; c''Cc = %.1e\n', mat2str(E.S), Rr, W.vr_nom, W.cCc);
    say('   the optimal design changes at rho = %s; the bet on rho0 costs %.1f%% in the worst case, the robust design %.1f%% under the nominal prior\n', mat2str(W.switch, 3), 100 * (max(rn) / Rr - 1), 100 * (W.vr_nom / vn - 1));
    % ------------------------------------------------------------------ E3: random problems
    rand('seed', 4711); randn('seed', 4711); %#ok<RAND>
    z = zeros(nrep, 1);
    X = struct('K', z, 'n', z, 'k', z, 'differ', z, 'total', z, 'est', z, 'des', z, 'price', z, 'over', z, 'eig', z, 'eigdiff', z, ...
               'single', z, 'env', z, 'envbound', z, 'avg', z, 'relax', z, 'greedy', z, 'nfull', z, 'nsub', z, 'interior', z);
    for rep = 1:nrep
        nfac = 2 + (rand < 0.4); nk = 3 + floor(4 * rand(1, nfac)); k = 2 + floor(3 * rand);
        nf = sort(0.02 + rand(1, nfac) .* [0.2 * ones(1, nfac - 1), 1.2]); sd = 0.5 + rand(1, nfac);
        rw = 0.3 + 0.6 * rand; rlo = 0.2 + 0.5 * rand; rho0 = rlo + (1 - rlo) * rand;
        par = struct('nk', nk, 'nf', nf, 'sd', sd, 'rw', rw, 'rho', [rlo 1], 'rho0', rho0);
        if rand < 0.5, par.rwset = [rw, rw * (0.4 + 0.4 * rand)]; end
        if rand < 0.5, par.scale = [1, 1.2 + 0.6 * rand]; end
        if rand < 0.5, par.shift = [0, (0.3 + 0.7 * rand) * sd(nfac)]; end
        n = sum(nk);
        par.goal = n - floor(nk(nfac) * rand);                                  % a site of the last facies
        T = pr_facies(par); K = numel(T.M); Q = pr_pre(T.G, T.h, T.gn, T.M); Qn = pr_pre(T.G, T.h, T.gn, {T.Mnom});
        [Sn, vn] = pr_enum_bayes(Qn, k, 1); [~, an] = pr_bayes(Qn, Sn, 1); Wn = max(pr_risks(Q, Sn, an));
        Rn = pr_minimax(Q, Sn, 1e-11); E = pr_enum(Q, k, Sn, 0); [~, lam] = pr_minimax(Q, E.S, 1e-11);
        X.K(rep) = K; X.n(rep) = n; X.k(rep) = k; X.differ(rep) = ~isequal(sort(Sn), sort(E.S));
        X.total(rep) = Wn / E.R; X.est(rep) = Wn / Rn; X.des(rep) = Rn / E.R; X.price(rep) = pr_bayes(Qn, E.S, 1) / vn; X.over(rep) = Wn / vn;
        X.nfull(rep) = E.nfull; X.nsub(rep) = E.n; X.interior(rep) = sum(lam > 1e-6) > 1;
        % designs that judge each prior by its own Bayes estimate: max-min information gain, min-max variance
        V = zeros(E.n, K); for j = 1:K, ej = zeros(1, K); ej(j) = 1; [~, ~, V(:, j), Cs] = pr_enum_bayes(Q, k, ej); end
        [~, qe] = max(min(0.5 * log(bsxfun(@rdivide, Q.s, V)), [], 2)); [~, qs] = min(max(V, [], 2));
        X.eig(rep) = pr_minimax(Q, Cs(qe, :), 1e-10) / E.R; X.eigdiff(rep) = ~isequal(Cs(qe, :), sort(E.S)); X.single(rep) = pr_minimax(Q, Cs(qs, :), 1e-10) / E.R;
        % envelope, averaged prior, relaxation, exchange heuristic
        Qe = pr_pre(T.G, T.h, T.gn, {pr_envelope(T.M, 'fold')}); [Se, ve] = pr_enum_bayes(Qe, k, 1);
        X.env(rep) = pr_minimax(Q, Se, 1e-10) / E.R; X.envbound(rep) = ve / E.R;
        Sa = pr_enum_bayes(Q, k, ones(1, K) / K); X.avg(rep) = pr_minimax(Q, Sa, 1e-10) / E.R;
        X.relax(rep) = E.R / pr_relax(Q, k, lam, struct('tol', 1e-5, 'outer', 25));
        crit = @(S) pr_minimax(Q, S, 1e-9); [~, vg] = pr_design(crit, n, k); X.greedy(rep) = vg / E.R;
    end
    X.nrep = nrep; X.seconds = toc(t0);
    q3 = @(x) [median(x), prctile_(x, 0.9), max(x)];
    say('E3, %d random problems (%d to %d sites, %d to %d priors):\n', nrep, min(X.n), max(X.n), min(X.K), max(X.K));
    say('   robust design differs from the nominal in %.1f%%; least-favourable prior is a proper mixture in %.1f%%\n', 100 * mean(X.differ), 100 * mean(X.interior));
    say('   worst risk of the nominal design and estimate over the optimum: median %.3f, 90%% %.3f, max %.3f\n', q3(X.total));
    say('   of which estimate %s, design %s\n', mat2str(q3(X.est), 4), mat2str(q3(X.des), 4));
    say('   price of the robust design under the nominal prior: %s; worst risk over reported variance (nominal): %s\n', mat2str(q3(X.price), 4), mat2str(q3(X.over), 4));
    say('   max-min information gain design: differs in %.1f%%, its minimax risk over the optimum %s; min-max of single-prior variances %s\n', 100 * mean(X.eigdiff), mat2str(q3(X.eig), 4), mat2str(q3(X.single), 4));
    say('   envelope design %s, its bound %s; averaged-prior design %s\n', mat2str(q3(X.env), 4), mat2str(q3(X.envbound), 4), mat2str(q3(X.avg), 4));
    say('   optimum over relaxation bound %s; exchange heuristic optimal in %.1f%%, at most %.3f; screen passed %.2f%% of the subsets\n', mat2str(q3(X.relax), 4), 100 * mean(X.greedy < 1 + 1e-8), max(X.greedy), 100 * sum(X.nfull) / sum(X.nsub));
    say('done in %.0f s\n', X.seconds); fclose(lg);
    save('-v7', fullfile(here, 'out', 'facies.mat'), 'W', 'X');
end

function both(lg, varargin)
    fprintf(varargin{:}); fprintf(lg, varargin{:});
end

function v = prctile_(x, p)
    x = sort(x(:)); v = x(max(1, ceil(p * numel(x))));
end
