function pr_exp_identities(nrep)
%PR_EXP_IDENTITIES  E1: every identity and inequality of the theory on random linear problems.
%   For nrep (default 200) random problems (4 to 16 unknowns, 6 to 14 candidates, 2 to 6 priors with random
%   covariances and shifted means, 2 to 5 sensors) the script records the largest relative error of each
%   identity and the smallest slack of each inequality. Writes out/identities.mat and res/log_identities.txt.
    if nargin < 1, nrep = 200; end
    here = pr_setup(); rand('seed', 20261); randn('seed', 20261); t0 = tic; %#ok<RAND>
    z = zeros(nrep, 1);
    X = struct('risk', z, 'tangent', z, 'excess', z, 'grad', z, 'concave', z, 'saddle', z, 'worst', z, 'equal', z, ...
               'other', z, 'kl0', z, 'klinf', z, 'klgap', z, 'klmono', z, 'klconc', z, 'envf', z, 'envi', z, ...
               'relax', z, 'relgame', z, 'wide', z, 'blue', z, 'immune', z, 'ends', z, 'greedy', z, 'it', z);
    for rep = 1:nrep
        n = 4 + floor(13 * rand); m = 6 + floor(9 * rand); K = 2 + floor(5 * rand); k = 2 + floor(4 * rand);
        G = randn(m, n); h = randn(1, n); gn = 0.05 + rand(m, 1); Ms = cell(1, K);
        for j = 1:K
            Y = randn(n, n + 2); mu = 0.5 * randn(n, 1) * (rand < 0.5);
            Ms{j} = Y * Y' / n * (0.3 + rand) + mu * mu';
        end
        Q = pr_pre(G, h, gn, Ms); p = randperm(m); S = sort(p(1:k)); hc = h(:);
        % (1) risk of a linear estimate: data-space formula against the covariance of the error
        lam = rand(1, K); lam = lam / sum(lam); [v, a] = pr_bayes(Q, S, lam); r = pr_risks(Q, S, a);
        c = hc - G(S, :)' * a; rr = zeros(1, K);
        for j = 1:K
            J = [Ms{j}, Ms{j} * G(S, :)'; G(S, :) * Ms{j}, G(S, :) * Ms{j} * G(S, :)' + diag(gn(S))];   % second moment of (theta, y)
            w = [-hc; a]; rr(j) = w' * J * w;
        end
        X.risk(rep) = max(abs(r - rr) ./ rr);
        % (2) wrong prior: true risk = reported variance + c'(M - Ma)c, the tangent of the Bayes risk
        Ma = zeros(n); for j = 1:K, Ma = Ma + lam(j) * Ms{j}; end
        tr = zeros(1, K); ex = zeros(1, K);
        for j = 1:K
            ej = zeros(1, K); ej(j) = 1; [vj, aj] = pr_bayes(Q, S, ej);
            tr(j) = abs(v + c' * (Ms{j} - Ma) * c - r(j)) / r(j);
            ex(j) = abs(vj + (a - aj)' * (Q.A(S, S, j) + diag(gn(S))) * (a - aj) - r(j)) / r(j);
        end
        X.tangent(rep) = max(tr); X.excess(rep) = max(ex);
        % (3) gradient of the Bayes risk in the mixture weights, and concavity
        d = randn(1, K); d = d - mean(d); d = d / norm(d) * 1e-5 * min(lam);
        X.grad(rep) = abs((pr_bayes(Q, S, lam + d) - pr_bayes(Q, S, lam - d)) / 2 - r * d') / abs(r * d');
        l2 = rand(1, K); l2 = l2 / sum(l2);
        X.concave(rep) = (pr_bayes(Q, S, 0.5 * (lam + l2)) - 0.5 * (v + pr_bayes(Q, S, l2))) / v;
        % (4) saddle point: bracket, worst risk of the minimax estimate, equal risks on the support
        [R, ls, as, info] = pr_minimax(Q, S, 1e-12);
        X.saddle(rep) = (info.ub - info.lb) / info.ub; X.it(rep) = info.it;
        X.worst(rep) = (max(pr_risks(Q, S, as)) - R) / R;
        sup = ls > 1e-6; X.equal(rep) = max(abs(info.risks(sup) - R)) / R;
        oth = -inf; for q = 1:30, lq = rand(1, K).^3; lq = lq / sum(lq); oth = max(oth, (pr_bayes(Q, S, lq) - R) / R); end
        X.other(rep) = oth;                                           % no mixture has a larger Bayes risk
        % (5) Kullback-Leibler ball: both ends, duality, monotone and concave in the radius
        pi0 = rand(1, K) + 0.2; pi0 = pi0 / sum(pi0);
        X.kl0(rep) = abs(pr_kl(Q, S, pi0, 0) - pr_bayes(Q, S, pi0)) / R;
        X.klinf(rep) = abs(pr_kl(Q, S, pi0, 50) - R) / R;
        de = [0.02 0.05 0.08]; Rd = zeros(1, 3); gp = zeros(1, 3);
        for q = 1:3, [Rd(q), ~, ~, nfo] = pr_kl(Q, S, pi0, de(q)); gp(q) = abs(nfo.dual - nfo.primal) / nfo.dual; end
        X.klgap(rep) = max(gp); X.klmono(rep) = min(diff(Rd)) / R; X.klconc(rep) = (Rd(2) - 0.5 * (Rd(1) + Rd(3))) / R;
        % (6) envelopes dominate: v(S; envelope) >= R*(S)
        Mf = pr_envelope(Ms, 'fold'); Mi = pr_envelope(Ms, 'inflate', Ms{1}); Qe = pr_pre(G, h, gn, {Mf, Mi});
        X.envf(rep) = pr_bayes(Qe, S, [1 0]) / R; X.envi(rep) = pr_bayes(Qe, S, [0 1]) / R;
        % (7) relaxation: lower bound of the optimum over all designs (enumeration), and value of the relaxed game
        E = pr_enum(Q, k, [], 0); [~, lopt] = pr_minimax(Q, E.S, 1e-10);
        [LB, ~, ~, ir] = pr_relax(Q, k, lopt, struct('tol', 1e-5, 'outer', 25));
        X.relax(rep) = E.R / LB; X.relgame(rep) = ir.ub / LB;
        crit = @(T) pr_minimax(Q, T, 1e-9); [~, vg] = pr_design(crit, m, k); X.greedy(rep) = vg / E.R;
        % (8) wide priors: slope d2, and the limit of the best linear unbiased estimate when the span holds the goal
        [d2, ~] = pr_wide(G(S, :), h, gn(S), Ms{1}); Qw = pr_pre(G, h, gn, {1e9 * Ms{1}});
        X.wide(rep) = abs(pr_bayes(Qw, S, 1) / 1e9 - d2) / Q.s(1);            % relative to the prior variance of the goal
        nb = min(n, m); Gb = randn(nb + 2, nb); hb = randn(1, nb); gb = 0.05 + rand(nb + 2, 1); Yb = randn(nb); Mb = Yb * Yb' / nb + 0.1 * eye(nb);
        [~, ~, vb] = pr_wide(Gb, hb, gb, Mb); Qb = pr_pre(Gb, hb, gb, {1e6 * Mb});
        X.blue(rep) = abs(pr_bayes(Qb, 1:nb + 2, 1) - vb) / vb;
        % (9) facies family D + rho*C: the least-favourable rho is an end, or the estimate is immune to rho
        nk = [2 + floor(4 * rand), 2 + floor(4 * rand)];
        T = pr_facies(struct('nk', nk, 'nf', [0.02 + 0.3 * rand, 0.2 + rand], 'rw', 0.3 + 0.6 * rand, 'rho', [0.1 + 0.4 * rand, 1], 'shift', 0));
        nn = sum(nk); Gf = randn(nn + 2, nn); hf = randn(1, nn);                       % general sensors and goal
        Qf = pr_pre(Gf, hf, 0.1 + rand(nn + 2, 1), T.M); pf = randperm(nn + 2); Sf = sort(pf(1:3));
        [~, lf, af] = pr_minimax(Qf, Sf, 1e-13); cf = hf' - Gf(Sf, :)' * af; cc = cf' * T.C * cf / (cf' * T.D * cf);
        if min(lf) > 1e-8, X.immune(rep) = abs(cc); X.ends(rep) = NaN;
        elseif lf(1) > 0.5, X.immune(rep) = NaN; X.ends(rep) = -cc;                    % low end: c'Cc <= 0
        else, X.immune(rep) = NaN; X.ends(rep) = cc;                                   % high end: c'Cc >= 0
        end
    end
    X.nrep = nrep; X.seconds = toc(t0); save('-v7', fullfile(here, 'out', 'identities.mat'), '-struct', 'X');
    lg = fopen(fullfile(here, 'res', 'log_identities.txt'), 'w');
    for f = {'risk', 'tangent', 'excess', 'grad', 'saddle', 'equal', 'kl0', 'klinf', 'klgap', 'wide', 'blue'}
        line = sprintf('%-8s largest relative error %.2e\n', f{1}, max(X.(f{1}))); fprintf('%s', line); fprintf(lg, '%s', line);
    end
    for f = {'concave', 'klmono', 'klconc'}
        line = sprintf('%-8s smallest slack %.2e (>= 0 up to rounding)\n', f{1}, min(X.(f{1}))); fprintf('%s', line); fprintf(lg, '%s', line);
    end
    line = sprintf('worst    largest excess of the worst risk of the minimax estimate over R* %.2e\nother    largest excess of a Bayes risk over R* %.2e\n', max(X.worst), max(X.other)); fprintf('%s', line); fprintf(lg, '%s', line);
    line = sprintf('envelope v(env)/R*: fold min %.4f median %.3f; inflate min %.4f median %.3f\n', min(X.envf), median(X.envf), min(X.envi), median(X.envi)); fprintf('%s', line); fprintf(lg, '%s', line);
    line = sprintf('relax    optimum/bound: min %.4f median %.3f max %.3f; relaxed game ub/lb max %.4f\n', min(X.relax), median(X.relax), max(X.relax), max(X.relgame)); fprintf('%s', line); fprintf(lg, '%s', line);
    line = sprintf('greedy   exchange/optimum: share optimal %.3f, median %.4f, max %.3f\n', mean(X.greedy < 1 + 1e-8), median(X.greedy), max(X.greedy)); fprintf('%s', line); fprintf(lg, '%s', line);
    im = X.immune(~isnan(X.immune)); en = X.ends(~isnan(X.ends));
    line = sprintf('facies   interior cases %d: largest |c''Cc|/c''Dc %.2e; end cases %d: smallest signed value %.2e\n', numel(im), max([im; 0]), numel(en), min([en; inf])); fprintf('%s', line); fprintf(lg, '%s', line);
    line = sprintf('iterations of the saddle solver: median %d, max %d; %d problems in %.0f s\n', median(X.it), max(X.it), nrep, X.seconds); fprintf('%s', line); fprintf(lg, '%s', line);
    fclose(lg);
end
