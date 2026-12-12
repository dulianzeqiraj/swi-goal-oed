function P = tr_posterior(T, prior, sigG, rec)
%TR_POSTERIOR Posterior along the hypotheses (Q, a) that explain the sample, for a prior on (Q, a).
%   T: manifold table (fields Q, a, dGda, kappa, rho, c1985), interpolated in the inflow Q (pchip). The sample
%   G* +- sigG confines a to a band of half-width sigG / (dG/da) around a*(Q); the band is integrated against the
%   prior of a. rec (optional): chloride record, fields obs and sd (mg/L), as an extra Gaussian likelihood.
%   prior: handles pQ and pa. Returns the posterior of Q, means and 5-95 % interval of the caused share kappa and
%   of the relic share rho, and the power-scaling sensitivity dE[kappa]/dalpha = Cov(kappa, log prior) at alpha = 1.
Qf = linspace(T.Q(1), T.Q(end), 1501)'; ag = linspace(0, 1, 4001);
af = pchip(T.Q, T.a, Qf); dg = pchip(T.Q, T.dGda, Qf);
kap = pchip(T.Q, T.kappa, Qf); rho = pchip(T.Q, T.rho, Qf); c85 = pchip(T.Q, T.c1985, Qf);
m = zeros(size(Qf)); lpa = zeros(size(Qf)); pa = prior.pa(ag);
for i = 1:numel(Qf)
    m(i) = trapz(ag, pa .* exp(-0.5 * (dg(i) * (ag - af(i)) / sigG) .^ 2));
    lpa(i) = log(max(prior.pa(af(i)), realmin));
end
p = prior.pQ(Qf) .* m;
if nargin > 3 && ~isempty(rec), p = p .* exp(-0.5 * ((c85 - rec.obs) / rec.sd) .^ 2); end
p = p / trapz(Qf, p);
wq = p / sum(p);                                             % uniform grid in Q
P.Q = Qf; P.p = p; P.kappa = kap; P.rho = rho;
P.mk = sum(wq .* kap); P.sk = sqrt(sum(wq .* (kap - P.mk) .^ 2)); P.mr = sum(wq .* rho);
[ku, iu] = sort(kap); ck = cumsum(wq(iu));
P.k05 = ku(find(ck >= 0.05, 1)); P.k95 = ku(find(ck >= 0.95, 1));
lp = log(max(prior.pQ(Qf), realmin)) + lpa;
P.sens = sum(wq .* (kap - P.mk) .* (lp - sum(wq .* lp)));
end
