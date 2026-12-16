function pr_collect()
%PR_COLLECT  Gathers the results of the experiments in res/prgo.json, the file from which the text reads
%   every number: E1 (out/identities.mat), E2 and E3 (out/facies.mat) and the field study (out/fk.mat).
    here = pr_setup(); R = struct();
    X = load(fullfile(here, 'out', 'identities.mat'));
    mx = {'risk', 'tangent', 'excess', 'grad', 'saddle', 'equal', 'kl0', 'klinf', 'klgap', 'wide', 'blue', 'worst'};
    for q = 1:numel(mx), R.E1.max.(mx{q}) = max(X.(mx{q})); end
    mn = {'concave', 'klmono', 'klconc'};
    for q = 1:numel(mn), R.E1.min.(mn{q}) = min(X.(mn{q})); end
    R.E1.other = max(X.other); R.E1.nrep = X.nrep;
    R.E1.envf = [min(X.envf), median(X.envf), max(X.envf)]; R.E1.envi = [min(X.envi), median(X.envi)];
    R.E1.relax = [min(X.relax), median(X.relax), max(X.relax)]; R.E1.relgame = max(X.relgame);
    R.E1.greedy = [mean(X.greedy < 1 + 1e-8), max(X.greedy)];
    im = X.immune(~isnan(X.immune)); en = X.ends(~isnan(X.ends));
    R.E1.immune = [numel(im), max(im)]; R.E1.ends = [numel(en), min(en)]; R.E1.it = [median(X.it), max(X.it)];
    L = load(fullfile(here, 'out', 'facies.mat')); W = L.W; Y = L.X;
    R.E2 = struct('Sn', W.Sn, 'Sr', W.Sr, 'vn', W.vn, 'plug', W.plug, 'Rn', W.Rn, 'Rr', W.Rr, 'vr_nom', W.vr_nom, ...
                  'switch', W.switch, 'rho0', W.rho0, 'cCc', W.cCc, 'betmax', max(W.bet), 'opt1', W.opt(end));
    q3 = @(x) [median(x), pct(x, 0.9), max(x)];
    f = {'total', 'est', 'des', 'price', 'over', 'eig', 'single', 'env', 'envbound', 'avg', 'relax', 'greedy'};
    for q = 1:numel(f), R.E3.(f{q}) = q3(Y.(f{q})); end
    R.E3.nrep = Y.nrep; R.E3.differ = mean(Y.differ); R.E3.eigdiff = mean(Y.eigdiff); R.E3.interior = mean(Y.interior);
    R.E3.sites = [min(Y.n), max(Y.n)]; R.E3.priors = [min(Y.K), max(Y.K)]; R.E3.screen = sum(Y.nfull) / sum(Y.nsub);
    R.E3.greedyopt = mean(Y.greedy < 1 + 1e-8); R.E3.share10 = mean(Y.total > 1.1); R.E3.envopt = mean(Y.env < 1 + 1e-8);
    if exist(fullfile(here, 'out', 'fk.mat'), 'file')
        O = load(fullfile(here, 'out', 'fk.mat')); O = rmfield(O, 'map');
        R.fk = O;
    end
    pr_json(fullfile(here, 'res', 'prgo.json'), R);
    fprintf('res/prgo.json written\n');
end

function v = pct(x, p)
    x = sort(x(:)); v = x(max(1, ceil(p * numel(x))));
end
