function B = tr2_bridge()
%TR2_BRIDGE From the first part of TRASHËGIMIA-GO to the second, one change at a time (generic; no site data).
%   The posterior of the caused share along the manifold differs between the two parts because four things changed:
%     1. the manifold: 10 inflows with a one-sided Jacobian -> 24 inflows with the lever (here still cut at the
%        largest inflow of the first part, 2.8 m2/d);
%     2. the range of the inflow: up to 2.8 m2/d -> up to QF, where the zone is full of sea water;
%     3. the sample: a 2 % error band (cut at a = 0 and a = 1) -> exact (the limit of Proposition 6b);
%     4. the error of a record: 10 % of the observed value -> 10 % of the value of the hypothesis and 20 mg/L.
%   Step 0 is the first part as it was run (tr_posterior on its own table) and step 4 is the second part
%   (tr2_analysis); both ends are checked against the saved results. For the priors P1 to P3 the function prints
%   mean, sd and the 5-95 % interval of the caused share of the chloride, with the 2001 sample alone and with the
%   1985 record of the reference truth.
%   Saves out/tr2_bridge.mat (figure 8 of tr2_figs). Run after tr_experiment and tr2_experiment:
%       octave --no-gui --eval "cd('experiments/trashegimia_go'); tr2_bridge"        (a few seconds)
here = tr2_setup(); out = fullfile(here, 'out');
V = load(fullfile(out, 'tr_results.mat'), 'T', 'Post', 'rec', 'sigG', 'th', 'QX', 'target');
M = load(fullfile(out, 'tr2_manifold.mat'), 'P', 'QM', 'QF', 'QX', 'cfg', 'yr', 'target');
A = load(fullfile(out, 'tr2_analysis.mat'), 'T2', 'Qf', 'kq', 'pri', 'kf', 'Qg');
P = M.P; dC = M.cfg.Cls - M.cfg.Clf; cl = @(f) M.cfg.Clf + f * dC; kf = A.kf; th = V.th; QX = M.QX;
i85 = find(abs(M.yr - 1985) < 1e-6);
PR = struct();
PR(1).name = 'P1 PC on amplitude'; PR(1).pQ = @(Q) ones(size(Q)); PR(1).pa = @(x) th * exp(-th * x) / (1 - exp(-th));
PR(2).name = 'P2 flat in (Q, a)'; PR(2).pQ = @(Q) ones(size(Q)); PR(2).pa = @(x) ones(size(x));
PR(3).name = 'P3 lognormal on Q'; PR(3).pQ = @(Q) exp(-0.5 * ((log(Q) - log(1.6)) / 0.2) .^ 2) ./ Q; PR(3).pa = @(x) ones(size(x));
% the table of the second part in the form that tr_posterior reads (kappa as a share of the sea water fraction)
W0 = reshape([P.well0], [], numel(P));
T2 = struct('Q', [P.Q], 'a', [P.a], 'dGda', [P.dV], 'kappa', [P.kappa], 'rho', [P.rho], 'c1985', cl(W0(i85, :)));
Qc = V.T.Q(end); k = T2.Q < Qc; f = fieldnames(T2); T1 = T2;
for i = 1:numel(f), T1.(f{i}) = [T2.(f{i})(k), pchip(T2.Q, T2.(f{i}), Qc)]; end
steps = {'0 first part as run: 10 inflows to 2.8, one-sided Jacobian, sample +-2 %, record sd 10 % of its value', ...
         '1 manifold of the second part (lever), cut at 2.8', ...
         '2 whole range of the inflow, to QF', ...
         '3 exact sample (Proposition 6b)', ...
         '4 record error of the second part: 10 % of the value of the hypothesis and 20 mg/L (second part)'};
B = zeros(5, 3, 2, 4);                                        % step, prior, data (sample, + record), [mean sd 5 % 95 %]
Tabs = {V.T, T1, T2};
for s = 1:3
    T = Tabs{s}; rec.obs = pchip(T.Q, T.c1985, QX); rec.sd = 0.1 * rec.obs;
    for j = 1:3
        for r = 1:2
            if r == 1, p = tr_posterior(T, PR(j), V.sigG); else, p = tr_posterior(T, PR(j), V.sigG, rec); end
            B(s, j, r, :) = kf * [p.mk, p.sk, p.k05, p.k95];
        end
    end
    obs(s) = rec.obs; sdv(s) = rec.sd; %#ok<AGROW>
end
% steps 3 and 4 on the grid of the second part: prior times 1 / |dG/da| (the columns of A.pri hold both)
Qf = A.Qf; dq = gradient(Qf); c85 = pchip(A.Qg, cl(W0(i85, :)), Qf')'; cX = pchip(A.Qg, cl(W0(i85, :)), QX);
sd2 = @(c) sqrt((0.1 * c) .^ 2 + 20 ^ 2);
for j = 1:3
    w = A.pri(:, j) .* dq;
    B(4, j, 1, :) = stats4(A.kq, w); B(5, j, 1, :) = B(4, j, 1, :);
    B(4, j, 2, :) = stats4(A.kq, w .* exp(-0.5 * ((c85 - cX) / (0.1 * cX)) .^ 2));
    B(5, j, 2, :) = stats4(A.kq, w .* exp(-0.5 * ((cX - c85) ./ sd2(c85)) .^ 2) ./ sd2(c85));
end
obs(4:5) = cX; sdv(4) = 0.1 * cX; sdv(5) = sd2(cX);
dn = {'sample alone', 'with the 1985 record'};
for s = 1:5
    fprintf('--- step %s (record %.0f mg/L, sd %.0f at the truth)\n', steps{s}, obs(s), sdv(s));
    for j = 1:3
        fprintf('%-20s', PR(j).name);
        for r = 1:2, fprintf(' | %s: mean %.3f (sd %.3f) [%.3f %.3f]', dn{r}, B(s, j, r, :)); end
        fprintf('\n');
    end
end
% the two ends against the saved results of the two parts
e0 = 0; e4 = 0;
for j = 1:3
    for r = 1:2
        p = V.Post{j, r}; e0 = max(e0, max(abs(squeeze(B(1, j, r, :))' - kf * [p.mk, p.sk, p.k05, p.k95])));
        e4 = max(e4, max(abs(squeeze(B(5, j, r, :))' - A.T2(j, [1 2 3 5], r))));
    end
end
fprintf('check: step 0 against the saved first part, largest difference %.1e; step 4 against the saved second part, %.1e\n', e0, e4);
% which change moved the posterior mean most
for r = 1:2
    for j = 1:3
        d = diff(squeeze(B(:, j, r, 1)))';
        fprintf('%-20s %-20s: change of the mean by step 1 to 4: %s; in all %+.3f\n', PR(j).name, dn{r}, mat2str(round(d * 1000) / 1000), sum(d));
    end
end
fprintf('largest inflow of the first part %.2f m2/d (caused share %.3f); of the second part %.4f m2/d (caused share %.3f)\n', ...
    Qc, kf * V.T.kappa(end), M.QF, kf * T2.kappa(end));
Q1 = V.T.Q; k1 = kf * V.T.kappa; names = {PR.name};
save('-v7', fullfile(out, 'tr2_bridge.mat'), 'B', 'steps', 'names', 'Q1', 'k1', 'obs', 'sdv');
end

function s = stats4(k, w)
%STATS4 Mean, sd and 5 and 95 % quantiles of k under the weights w (as stats of tr2_analysis).
k = k(:); w = w(:); f = w > 0 & isfinite(k); k = k(f); w = w(f) / sum(w(f));
mu = sum(w .* k); [ks, i] = sort(k); cw = cumsum(w(i));
s = [mu, sqrt(sum(w .* (k - mu) .^ 2)), ks(find(cw >= 0.05, 1)), ks(find(cw >= 0.95, 1))];
end
