function An = tr2_analysis()
%TR2_ANALYSIS Second part of TRASHËGIMIA-GO: everything that follows from the manifold (tr2_manifold) and the levers
%   with no further forward run, checked against the full runs of tr2_runs.
%     1. the identified set of the caused share kappa for one sample (uniform relic field);
%     2. five priors on the manifold and what each implies for kappa, with and without a chloride record;
%        coverage and width over many truths (not one);
%     3. the record that decides: expected posterior spread of kappa for a record at any year, past or future, with
%        the pumping schedule (S0) or with the wells shut after the sample (S1);
%     4. the shape of the relic field: lever ratio, leverage index, bounds over all fields by linear programming;
%     5. the sample that can still be taken: a borehole sample today, anywhere in the section; where it says most
%        about the answer (exact along the manifold for a uniform field; closed form for the shape at a fixed
%        inflow; Monte Carlo over inflow and shape with the levers);
%     6. random shapes, posterior with shape uncertainty for records and borehole samples;
%     7. the tests with full runs: fields that are not uniform, extreme fields.
%   Prints every number it reports and saves out/tr2_analysis.mat.
here = tr2_setup(); out = fullfile(here, 'out'); pts = fullfile(out, 'tr2_pts');
M = load(fullfile(out, 'tr2_manifold.mat')); P = M.P; nP = numel(P);
dC = M.cfg.Cls - M.cfg.Clf; cl = @(f) M.cfg.Clf + f * dC; kf = M.target * dC / cl(M.target);
sdG = @(f) sqrt((0.1 * cl(f)) .^ 2 + 20 ^ 2) / dC;            % record error: 10 % and 20 mg/L, as sea water fraction
yr = M.yr; nS = P(1).nS; st = @(y) find(abs(yr - y) < 1e-6);
Qg = [P.Q]; W0 = reshape([P.well0], [], nP); W1 = reshape([P.well1], [], nP);
An = struct('kf', kf, 'Qg', Qg, 'ag', [P.a], 'kg', kf * [P.kappa], 'rg', [P.rho], 'dV', [P.dV], 'dL', [P.dL], ...
            'dFD', [P.dFD], 'its', [P.its], 'yr', yr, 'nS', nS, 'W0', W0, 'W1', W1, 'WN', reshape([P.wellN], [], nP));
fprintf('--- 1. manifold: %d inflows from QM %.4f (a = 0) to QF %.4f (a = 1); %d forward runs for the calibration (%.2f per inflow)\n', ...
    nP, M.QM, M.QF, sum(An.its), mean(An.its(An.its > 1)));
fprintf('dG/da: lever against central difference, largest relative gap %.1e; ledger over lever %.3f to %.3f\n', ...
    max(abs(An.dV - An.dFD) ./ An.dFD), min(An.dL ./ An.dV), max(An.dL ./ An.dV));
fprintf('adjoint against tangent-linear model (dot-product test), largest relative gap over the inflows: %.1e\n', max([P.dual]));
fprintf('identified set of the caused share (uniform field): [%.3f, %.3f]; relic share [%.3f, %.3f]\n', ...
    min(An.kg), max(An.kg), min(An.rg), max(An.rg));
% the manifold of the first part (10 inflows, to Q = 2.8, one-sided difference) against this one
V1 = load(fullfile(out, 'tr_results.mat'), 'T'); T1 = V1.T; f1 = Qg > T1.Q(1) & Qg < T1.Q(end) & ~ismember(round(Qg * 1e4), round(T1.Q * 1e4));
e1 = abs(kf * pchip(T1.Q, T1.kappa, Qg(f1)) - An.kg(f1)); e2 = abs(pchip(T1.Q, T1.c1985, Qg(f1)) - cl(W0(st(1985), f1)));
An.v1 = struct('Q', T1.Q, 'kappa', kf * T1.kappa, 'eK', max(e1), 'eC', max(e2), 'n', nnz(f1), 'dGda', T1.dGda, 'dGdaFoot', T1.dGdaFoot);
fprintf('first part: 10 inflows to Q = %.1f (identified set [%.3f, %.3f]); interpolated between its inflows it misses the caused share by up to %.3f and Cl 1985 by up to %.0f mg/L (%d inflows of this part in between)\n', ...
    T1.Q(end), min(An.v1.kappa), max(An.v1.kappa), An.v1.eK, An.v1.eC, An.v1.n);
fprintf('first part: its one-sided difference of dG/da against the lever at the shared inflows, largest relative gap %.1e\n', ...
    max(abs(T1.dGda(2:end) - interp1(Qg, An.dV, T1.Q(2:end))) ./ interp1(Qg, An.dV, T1.Q(2:end))));
% ---- fine grid on the manifold ---------------------------------------------------------------------------------
Qf = unique([linspace(M.QM, 1.6, 1001), linspace(1.6, M.QF, 400)])';
af = pchip(Qg, An.ag, Qf); kq = pchip(Qg, An.kg, Qf); rf = pchip(Qg, An.rg, Qf); dVf = pchip(Qg, An.dV, Qf);
C0 = pchip(Qg, W0, Qf)'; C1 = pchip(Qg, W1, Qf)';             % nQ x nT, schedule S0 and wells shut S1
dq = gradient(Qf); th = log(20) / 0.5;
pri = {th * exp(-th * af) ./ dVf, 1 ./ dVf, exp(-0.5 * ((log(Qf) - log(1.6)) / 0.2) .^ 2) ./ Qf ./ dVf, ...
       abs(gradient(kq, Qf)), th * exp(-th * rf) .* abs(gradient(rf, Qf))};
An.prn = {'P1 PC on amplitude', 'P2 flat in (Q, a)', 'P3 lognormal on Q', 'P4 flat in the answer', 'P5 PC on relic share'};
An.Qf = Qf; An.kq = kq; An.rf = rf; An.af = af; An.pri = zeros(numel(Qf), 5);
for j = 1:5, pri{j} = pri{j} / sum(pri{j} .* dq); An.pri(:, j) = pri{j}; end
iX = st(1985); QX = M.QX; kX = pchip(Qg, An.kg, QX); cX = pchip(Qg, W0(iX, :), QX);
An.QX = QX; An.kX = kX;
fprintf('reference truth: QX %.4f, caused share %.4f, relic share %.3f, Cl 1985 %.0f mg/L (error sd %.0f mg/L)\n', ...
    QX, kX, pchip(Qg, An.rg, QX), cl(cX), dC * sdG(cX));
% ---- 2. priors: sample only, and with the 1985 record at the reference truth -----------------------------------
fprintf('--- 2. five priors; caused share: mean, sd, 5-50-95 %%\n');
An.T2 = zeros(5, 5, 2);
for j = 1:5
    An.T2(j, :, 1) = stats(kq, pri{j} .* dq);
    An.T2(j, :, 2) = stats(kq, pri{j} .* dq .* like(C0(:, iX), cX, sdG));
    fprintf('%-24s sample only %.3f (sd %.3f) [%.3f %.3f %.3f] | with the 1985 record %.3f (sd %.3f) [%.3f %.3f %.3f]\n', ...
        An.prn{j}, An.T2(j, :, 1), An.T2(j, :, 2));
end
fprintf('range of the posterior mean over the five priors: sample only %.3f to %.3f (width %.3f); with the record %.3f to %.3f (width %.3f)\n', ...
    min(An.T2(:, 1, 1)), max(An.T2(:, 1, 1)), range(An.T2(:, 1, 1)), min(An.T2(:, 1, 2)), max(An.T2(:, 1, 2)), range(An.T2(:, 1, 2)));
% power-scaling sensitivity dE[kappa]/dalpha = Cov(kappa, log prior), in posterior sd (the diagnostic of the first part)
lpr = {-th * af, zeros(size(Qf)), -0.5 * ((log(Qf) - log(1.6)) / 0.2) .^ 2 - log(Qf), log(max(pri{4}, realmin)), log(max(pri{5}, realmin))};
An.sens = zeros(5, 2);
for j = 1:5
    for r = 1:2
        w = pri{j} .* dq; if r == 2, w = w .* like(C0(:, iX), cX, sdG); end
        w = w / sum(w); mk = sum(w .* kq); An.sens(j, r) = sum(w .* (kq - mk) .* (lpr{j} - sum(w .* lpr{j}))) / sqrt(sum(w .* (kq - mk) .^ 2));
    end
    fprintf('%-24s power-scaling sensitivity of the mean, in posterior sd: sample only %+.2f, with the record %+.2f\n', An.prn{j}, An.sens(j, :));
end
% coverage over truths: nine truths across the identified set. The error of the record is integrated on a fine grid
% (161 nodes over +-4 sd): the coverage is the integral of an indicator, for which a Gauss rule with few nodes is
% too coarse (with nine nodes it can only take a handful of values)
kt = [0.95 0.85 0.75 0.65 0.55 0.45 0.35 0.25 0.15]; Qt = interp1(kq, Qf, kt);
zh = linspace(-4, 4, 161)'; wh = exp(-0.5 * zh .^ 2); wh = wh / sum(wh);
An.kt = kt; An.cov = zeros(5, numel(kt), 2); An.wid = An.cov; An.err = An.cov;
for r = 1:2
    for j = 1:5
        for t = 1:numel(kt)
            ct = interp1(Qf, C0(:, iX), Qt(t)); cv = 0; wd = 0; er = 0;
            for h = 1:numel(zh)
                w = pri{j} .* dq; if r == 2, w = w .* like(C0(:, iX), ct + sdG(ct) * zh(h), sdG); end
                s = stats(kq, w);
                cv = cv + wh(h) * (kt(t) >= s(3) && kt(t) <= s(5)); wd = wd + wh(h) * (s(5) - s(3)); er = er + wh(h) * abs(s(1) - kt(t));
            end
            An.cov(j, t, r) = cv; An.wid(j, t, r) = wd; An.err(j, t, r) = er;
        end
    end
end
An.iv = zeros(5, numel(kt), 2, 3);                           % 5 %, mean, 95 % with an error-free record
for j = 1:5
    for t = 1:numel(kt)
        s = stats(kq, pri{j} .* dq); An.iv(j, t, 1, :) = s([3 1 5]);
        s = stats(kq, pri{j} .* dq .* like(C0(:, iX), interp1(Qf, C0(:, iX), Qt(t)), sdG)); An.iv(j, t, 2, :) = s([3 1 5]);
    end
end
lb = {'sample only', 'with the 1985 record'};
for r = 1:2
    for j = 1:5
        fprintf('%-24s %-20s over 9 truths: 90 %% interval covers %.2f on average (worst truth %.2f), mean width %.3f, mean |error| %.3f (worst %.3f)\n', ...
            An.prn{j}, lb{r}, mean(An.cov(j, :, r)), min(An.cov(j, :, r)), mean(An.wid(j, :, r)), mean(An.err(j, :, r)), max(An.err(j, :, r)));
    end
end
for j = 1:5
    fprintf('%-24s with the 1985 record, coverage at the truths %s: %s\n', An.prn{j}, mat2str(kt), mat2str(round(100 * An.cov(j, :, 2)) / 100));
end
% ---- 3. the record that decides ----------------------------------------------------------------------------------
fprintf('--- 3. design: expected posterior sd of the caused share for one record (truths uniform in the answer, prior P4; P2 in brackets)\n');
steps = 4:2:numel(yr); kd = linspace(min(kq) + 0.01, max(kq) - 0.01, 31); Qd = interp1(kq, Qf, kd);
[zh, wh] = gh(7);
An.dsteps = steps; An.U = zeros(numel(steps), 2, 2); An.Uk = zeros(numel(steps), numel(kd), 2);
for sc = 1:2
    if sc == 1, Cs = C0; else, Cs = C1; end
    for i = 1:numel(steps)
        if sc == 2 && steps(i) <= nS, An.U(i, :, sc) = An.U(i, :, 1); An.Uk(i, :, sc) = An.Uk(i, :, 1); continue; end
        c = Cs(:, steps(i)); u = zeros(numel(kd), 2);
        for t = 1:numel(kd)
            ct = interp1(Qf, c, Qd(t));
            for h = 1:numel(zh)
                L = like(c, ct + sdG(ct) * zh(h), sdG);
                s4 = stats(kq, pri{4} .* dq .* L); s2 = stats(kq, pri{2} .* dq .* L);
                u(t, :) = u(t, :) + wh(h) * [s4(2), s2(2)];
            end
        end
        An.U(i, :, sc) = mean(u, 1); An.Uk(i, :, sc) = u(:, 1)';
    end
end
s0 = stats(kq, pri{4} .* dq); An.U0 = s0(2);
for y = [1970 1975 1980 1985 1990 1995 2000]
    i = find(steps == st(y)); fprintf('record at %d: sd %.3f (%.3f)\n', y, An.U(i, 1, 1), An.U(i, 2, 1));
end
[~, ib] = min(An.U(steps <= nS, 1, 1)); fprintf('best past year %.1f: sd %.3f; no record: sd %.3f\n', yr(steps(ib)), An.U(ib, 1, 1), An.U0);
for y = [2004 2006.5 2009 2011.5]
    i = find(steps == st(y)); fprintf('future record at %.1f: schedule S0 sd %.3f (%.3f); wells shut S1 sd %.3f (%.3f)\n', y, An.U(i, 1, 1), An.U(i, 2, 1), An.U(i, 1, 2), An.U(i, 2, 2));
end
% ---- 4. the shape of the relic field ----------------------------------------------------------------------------
fprintf('--- 4. shape of the relic field\n');
VP = reshape([P.vP], [], nP); VN = reshape([P.vN], [], nP); m = size(VP, 1);
xs = M.xs(M.idx); zs = M.zs(M.idx); Bs = struct('low', true(m, 1), 'xs', xs, 'zs', zs);
An.cosPN = sum(VP .* VN) ./ sqrt(sum(VP .^ 2) .* sum(VN .^ 2)); An.lev = zeros(2, nP); ells = [200 1000];
for e = 1:2
    Cv = exp(-sqrt(((xs - xs') / ells(e)) .^ 2 + ((zs - zs') / 8) .^ 2));
    for i = 1:nP, An.lev(e, i) = 1 - (VN(:, i)' * Cv * VP(:, i)) ^ 2 / ((VN(:, i)' * Cv * VN(:, i)) * (VP(:, i)' * Cv * VP(:, i))); end
end
iQX = find(abs(Qg - QX) < 1e-9); An.iQX = iQX; rr = VN(:, iQX) ./ VP(:, iQX);
fprintf('at QX: sum of the levers, pumped %.4f, natural %.4f; cosine %.3f; ratio natural/pumped over the cells: 5 %% %.2f, median %.2f, 95 %% %.2f\n', ...
    sum(VP(:, iQX)), sum(VN(:, iQX)), An.cosPN(iQX), quantile(rr, 0.05), median(rr), quantile(rr, 0.95));
fprintf('leverage index of the shape prior on the answer, 1 - cos^2_C: at QX %.3f (200 m), %.3f (1000 m); along the manifold %.3f to %.3f (200 m), %.3f to %.3f (1000 m)\n', ...
    An.lev(1, iQX), An.lev(2, iQX), min(An.lev(1, :)), max(An.lev(1, :)), min(An.lev(2, :)), max(An.lev(2, :)));
% bounds over all fields 0 <= x <= 1 that give the sample (first order, linear programming), per inflow; then with
% records of the reference truth within one error sd
recsets = {[], 1985, [1975 1985 1995], [1970 1975 1980 1985 1990 1995]}; An.recsets = recsets;
An.lp = nan(nP, 2, numel(recsets));
for q = 1:numel(recsets)
    for i = 1:nP
        p = P(i); x0 = p.a * ones(m, 1); A = zeros(0, m); b = zeros(0, 1);
        for y = recsets{q}
            jr = find(p.yrs == y); v = p.VR(:, jr); c = p.well0(p.nR(jr)); ob = pchip(Qg, W0(p.nR(jr), :), QX); tl = sdG(ob);
            A = [A; v'; -v']; b = [b; ob + tl - c + v' * x0; c - v' * x0 - ob + tl]; %#ok<AGROW>
        end
        for sg = [1 -1]
            [x, ~, ok] = tr2_lp(sg * p.vN, p.vP', p.vP' * x0, A, b, zeros(m, 1), ones(m, 1));
            if ok, An.lp(i, (3 - sg) / 2, q) = kf * (1 - (p.Gn + p.vN' * (x - x0)) / M.target); end
        end
    end
    f = ~isnan(An.lp(:, 1, q));
    if any(f)
        fprintf('all fields in [0, 1], records %-32s: inflows possible %.3f to %.3f (%d of %d); caused share at QX [%.3f, %.3f]; over all inflows [%.3f, %.3f]\n', ...
            mat2str(recsets{q}), min(Qg(f)), max(Qg(f)), nnz(f), nP, An.lp(iQX, 2, q), An.lp(iQX, 1, q), min(An.lp(f, 2, q)), max(An.lp(f, 1, q)));
    end
end
% ---- common to 5 and 6: the manifold grid for the Monte Carlo over inflow and shape, random Gaussian fields --------
randn('state', 11); nJ = 3000; pars = [0.5 200; 0.5 1000; 1.0 200; 1.0 1000]; nM = size(pars, 1); %#ok<RAND>
Qm = unique([linspace(M.QM, 1.6, 110), linspace(1.6, M.QF, 51)])'; nQ = numel(Qm);
VPm = pchip(Qg, VP, Qm); VNm = pchip(Qg, VN, Qm); am = pchip(Qg, An.ag, Qm); Gnm = pchip(Qg, [P.Gn], Qm);
km = pchip(Qg, An.kg, Qm); dVm = pchip(Qg, An.dV, Qm); dqm = gradient(Qm); p4 = abs(gradient(km, Qm));
ry = P(1).yrs; nR = P(1).nR; nY = numel(ry); VRm = cell(1, nY); VR1m = VRm; cR = zeros(nQ, nY); cR1 = cR;
for j = 1:nY
    VRm{j} = pchip(Qg, reshape(cell2mat(arrayfun(@(p) p.VR(:, j), P, 'UniformOutput', false)), m, nP), Qm);
    VR1m{j} = pchip(Qg, reshape(cell2mat(arrayfun(@(p) p.VR1(:, j), P, 'UniformOutput', false)), m, nP), Qm);
    cR(:, j) = pchip(Qg, W0(nR(j), :), Qm); cR1(:, j) = pchip(Qg, W1(nR(j), :), Qm);
end
Zs = cell(1, nM); for s = 1:nM, Zs{s} = tr2_gauss(Bs, pars(s, 2), 8, nJ); end
An.Qm = Qm; An.km = km; An.pars = pars; [~, ix] = min(abs(Qm - QX)); j85 = find(ry == 1985);
% ---- 5. the sample that can still be taken: a borehole sample today -------------------------------------------
fprintf('--- 5. one more sample today (mid-2001) from a borehole anywhere in the section: expected posterior sd of the caused share\n');
N = numel(M.xs); CB = reshape([P.cB], N, nP);                   % sea water fraction of every cell at the sample time, uniform field
CBf = pchip(Qg, CB, Qf)'; bh = struct('Uu', zeros(N, 1));
for c = 1:N                                                      % 5a. uniform field, inflow unknown: as section 3
    cc = CBf(:, c); u = 0;
    for t = 1:numel(kd)
        ct = interp1(Qf, cc, Qd(t));
        for h = 1:numel(zh), s4 = stats(kq, pri{4} .* dq .* like(cc, ct + sdG(ct) * zh(h), sdG)); u = u + wh(h) * s4(2); end
    end
    bh.Uu(c) = u / numel(kd);
end
[uu, cu] = min(bh.Uu); ipast = steps <= nS;
fprintf('uniform field: best cell x %.0f m, z %.0f m: sd %.3f (no new sample %.3f; best past record %.3f; record at 2011.5 with the wells shut %.3f); cells that beat every future record at the wells: %d of %d\n', ...
    M.xs(cu), M.zs(cu), uu, An.U0, min(An.U(ipast, 1, 1)), An.U(end, 1, 2), nnz(bh.Uu < min(min(An.U(~ipast, 1, :)))), N);
% 5b. the shape at a fixed inflow (QX), linear-Gaussian: share r2 of the variance of the answer left by the sample
% that one more measurement removes (levers of the cells from the tangent-linear model)
p = P(iQX); PI = eye(m) - ones(m, 1) * p.vP' / sum(p.vP); sB = sdG(p.cB)'; sR = sdG(p.well0(p.nR));
bh.r2 = zeros(N, nM); bh.r2rec = zeros(nY, nM); bh.sdg = zeros(1, nM);
for s = 1:nM
    Cz = exp(-sqrt(((xs - xs') / pars(s, 2)) .^ 2 + ((zs - zs') / 8) .^ 2));
    Ct = (p.a * (1 - p.a) * pars(s, 1)) ^ 2 * (PI * Cz * PI'); vg = p.vN' * Ct * p.vN; bh.sdg(s) = kf * sqrt(vg) / M.target;
    T = Ct * p.VB; bh.r2(:, s) = ((p.vN' * T) .^ 2 ./ (vg * (sum(p.VB .* T, 1) + sB .^ 2)))';
    T = Ct * p.VR; bh.r2rec(:, s) = ((p.vN' * T) .^ 2 ./ (vg * (sum(p.VR .* T, 1) + sR .^ 2)))';
    [r2, c] = max(bh.r2(:, s));
    fprintf('shape at QX (spread %.1f, length %4d m), linear-Gaussian: sd of the caused share left by the sample %.3f; best cell x %.0f m, z %.0f m removes %.0f %% of its variance; the best record at the wells (%g) removes %.0f %%, the 1985 record %.0f %%\n', ...
        pars(s, 1), pars(s, 2), bh.sdg(s), M.xs(c), M.zs(c), 100 * r2, ry(bh.r2rec(:, s) == max(bh.r2rec(1:6, s))), 100 * max(bh.r2rec(1:6, s)), 100 * bh.r2rec(j85, s));
end
% 5c. inflow and shape unknown together (Monte Carlo with the levers, prior P4): one measurement, then a second
G = struct('VPm', VPm, 'VNm', VNm, 'am', am, 'Gnm', Gnm, 'cR', cR, 'cR1', cR1, 'CBm', pchip(Qg, CB, Qm), ...
           'VBm', pchip(Qg, reshape(cat(3, P.VB), m * N, nP), Qm), 'wq', p4 .* dqm / sum(p4 .* dqm), 'kf', kf, 'target', M.target, ...
           'sdG', sdG, 'Clf', M.cfg.Clf, 'dC', dC, 'm', m, 'N', N, 'nY', nY);
G.VRm = VRm; G.VR1m = VR1m; sD = 3; nJd = 1000; bh.U1 = zeros(N + 2 * nY, nM); bh.U0s = zeros(1, nM);
for s = 1:nM
    [U, bh.U0s(s)] = design_mc(G, Zs{s}(:, 1:nJd), pars(s, 1), [], 30 + s); bh.U1(:, s) = U;
    [u1, c] = min(U(1:N)); iS1 = N + nY + find(ry == 2011.5);
    fprintf('inflow and shape unknown (spread %.1f, length %4d m): no new sample %.3f; record of 1985 %.3f; record at 2011.5 with the schedule %.3f, with the wells shut %.3f; best borehole cell x %.0f m, z %.0f m: %.3f\n', ...
        pars(s, 1), pars(s, 2), bh.U0s(s), U(N + j85), U(iS1 - nY), U(iS1), M.xs(c), M.zs(c), u1);
end
[~, cA] = min(bh.U1(1:N, sD));
U2 = design_mc(G, Zs{sD}(:, 1:nJd), pars(sD, 1), [cA, N + j85], 40);
[uB, cBb] = min(U2(1:N, 2)); [uC, cC] = min(U2(1:N, 3)); bh.U2 = U2; bh.cells = [cA, cBb, cC]; bh.sD = sD;
fprintf('design for spread %.1f, length %d m: borehole A x %.0f m, z %.0f m (sd %.3f); second borehole B given A x %.0f m, z %.0f m (sd %.3f); borehole C given the 1985 record x %.0f m, z %.0f m (sd %.3f; the record alone %.3f)\n', ...
    pars(sD, 1), pars(sD, 2), M.xs(cA), M.zs(cA), bh.U1(cA, sD), M.xs(cBb), M.zs(cBb), uB, M.xs(cC), M.zs(cC), uC, bh.U1(N + j85, sD));
fprintf('the same cells for the other shape models (A; A and B need the pair design, not repeated): A alone %s\n', mat2str(round(1e3 * bh.U1(cA, :)) / 1e3));
Cz = exp(-sqrt(((xs - xs') / pars(sD, 2)) .^ 2 + ((zs - zs') / 8) .^ 2)); Ct = PI * Cz * PI'; bh.cosN = zeros(1, 3); ii = [1 4 iQX 11 13 17 nP];
for k = 1:3, v = p.VB(:, bh.cells(k)); bh.cosN(k) = (v' * Ct * p.vN) / sqrt((v' * Ct * v) * (p.vN' * Ct * p.vN)); end
fprintf('why A works: cosine of its lever with the natural lever, in the prior left by the sample at QX, %.3f (B %.3f, C %.3f); Cl at A along the manifold %s mg/L against the natural counterpart of the well sample %s mg/L (Q = %s)\n', ...
    bh.cosN, mat2str(round(cl(CB(cA, ii)))), mat2str(round(cl([P(ii).Gn]))), mat2str(round(100 * Qg(ii)) / 100));
An.bh = bh; nB = numel(bh.cells);
% ---- 6. random relic fields with the levers (no run): bands, posteriors with shape uncertainty -------------------
fprintf('--- 6. random fields and posteriors with shape uncertainty (levers, no run)\n');
An.band = zeros(nQ, 3, nM); Sh = cell(1, nM);
for s = 1:nM
    Z = Zs{s}; tau = pars(s, 1);
    K = zeros(nQ, nJ); Jc = K; Aj = K; CR = zeros(nQ, nJ, nY); CR1 = CR; CBs = zeros(nQ, nJ, nB);
    for i = 1:nQ
        vp = VPm(:, i); [X, dX, u] = keep(vp, am(i), tau, Z);
        aj = 1 ./ (1 + exp(-u)); Aj(i, :) = aj; D = X - am(i);
        K(i, :) = kf * (1 - (Gnm(i) + VNm(:, i)' * D) / M.target);
        Jc(i, :) = (vp' * dX) ./ (aj .* (1 - aj));               % dG/da at fixed Z
        for j = 1:nY, CR(i, :, j) = cR(i, j) + VRm{j}(:, i)' * D; CR1(i, :, j) = cR1(i, j) + VR1m{j}(:, i)' * D; end
        Vb = reshape(G.VBm(:, i), m, N);
        for k = 1:nB, CBs(i, :, k) = G.CBm(bh.cells(k), i) + Vb(:, bh.cells(k))' * D; end
    end
    Sh{s} = struct('K', K, 'Jc', Jc, 'A', Aj, 'CR', CR, 'CR1', CR1, 'CB', min(max(CBs, 0), 1));
    An.band(:, :, s) = quantile(K, [0.05 0.5 0.95], 2);
    fprintf('random fields (spread tau %.1f, length %4d m) at QX: caused share 5-50-95 %% [%.3f %.3f %.3f], sd %.3f (linear-Gaussian %.3f; uniform field %.3f)\n', ...
        pars(s, 1), pars(s, 2), An.band(ix, :, s), std(K(ix, :)), bh.sdg(s), kX);
end
% posterior with shape uncertainty: priors P2 and P4 on the inflow, data of the reference truth (codes: year = record
% with the schedule, -year = record with the wells shut, 5000 + k = borehole sample k of bh.cells)
sets = {[], 1985, [1975 1985 1995], [1970 1975 1980 1985 1990 1995], 2011.5, -2011.5, 5001, [5001 5002], [1985 5003]}; An.sets = sets;
An.setn = {'sample only', '1985', '1975, 1985, 1995', 'six records 1970-1995', '2011.5, schedule S0', '2011.5, wells shut S1', ...
           'borehole A', 'boreholes A and B', '1985 and borehole C'};
An.TS = zeros(numel(sets), 5, 2, nM + 1);
for s = 0:nM
    for j = 1:2
        for q = 1:numel(sets)
            if s == 0
                if j == 1, w = dqm ./ dVm; else, w = p4 .* dqm; end
                for y = sets{q}
                    c = pick(y, ry, cR, cR1, G.CBm(bh.cells, :)'); w = w .* like(c, pchip(Qm, c, QX), sdG);
                end
                An.TS(q, :, j, 1) = stats(km, w);
            else
                S = Sh{s};
                if j == 1, w = dqm ./ S.Jc; else, w = (p4 .* dqm) .* ones(1, nJ); end   % P2: flat in (Q, a), Jacobian 1 / (dG/da)
                for y = sets{q}
                    ob = pchip(Qm, pick(y, ry, cR, cR1, G.CBm(bh.cells, :)'), QX); c = pick(y, ry, S.CR, S.CR1, S.CB);
                    sd = sdG(max(c, 0)); w = w .* exp(-0.5 * ((ob - c) ./ sd) .^ 2) ./ sd;
                end
                An.TS(q, :, j, s + 1) = stats(S.K(:), w(:));
            end
        end
    end
end
for s = 0:nM
    if s == 0, nm = 'uniform field'; else, nm = sprintf('tau %.1f, %4d m', pars(s, 1), pars(s, 2)); end
    for q = 1:numel(sets)
        fprintf('%-16s %-24s P2: %.3f (sd %.3f) [%.3f %.3f] | P4: %.3f (sd %.3f) [%.3f %.3f]\n', nm, An.setn{q}, ...
            An.TS(q, [1 2 3 5], 1, s + 1), An.TS(q, [1 2 3 5], 2, s + 1));
    end
end
% ---- 7. full runs: random fields and extreme fields ----------------------------------------------------------------
fprintf('--- 7. tests with full runs\n');
fr = @(k) fullfile(pts, sprintf('run_%d.mat', k));
if exist(fr(1), 'file') && exist(fr(2), 'file') && exist(fr(3), 'file')
    R1 = load(fr(1)); R2 = load(fr(2)); R3 = load(fr(3)); S = cat_s(cat_s(R1.S, R2.S), R3.S);
    tau = [R1.tau, R2.tau, R3.tau]; ell = [R1.ell, R2.ell, R3.ell]; Qt = [R1.Q * ones(1, 12), R2.Q * ones(1, 12), R3.Q * ones(1, 12)];
    kF = kf * S.kappa; kL = kf * S.kappaLin; kU = pchip(Qg, An.kg, Qt);
    An.shapes = struct('kF', kF, 'kL', kL, 'kU', kU, 'tau', tau, 'ell', ell, 'Q', Qt, 'a', S.a, 'aLin', S.aLin, 'its', S.its, 'ok', S.ok, ...
        'c85', S.well(:, iX)', 'c85Lin', S.recLin(:, j85)', 'xmin', min(S.X), 'xmax', max(S.X), 'cB', S.cB(bh.cells, :), 'cBLin', S.cBLin(bh.cells, :));
    for g = 1:2
        if g == 1, f = Qt == R1.Q; else, f = Qt == R3.Q; end
        fprintf('%d random fields at Q %.4f, full runs (all reproduce the sample: %d): caused share %.3f to %.3f (uniform %.3f); from the two levers with no run: error median %.3f, max %.3f; Cl 1985 from the lever: error median %.1f %%, max %.1f %%; runs per field %.1f; saturation between %.3f and %.3f\n', ...
            nnz(f), Qt(find(f, 1)), all(S.ok(f)), min(kF(f)), max(kF(f)), kU(find(f, 1)), median(abs(kL(f) - kF(f))), max(abs(kL(f) - kF(f))), ...
            100 * median(abs(An.shapes.c85Lin(f) - An.shapes.c85(f)) ./ An.shapes.c85(f)), 100 * max(abs(An.shapes.c85Lin(f) - An.shapes.c85(f)) ./ An.shapes.c85(f)), mean(S.its(f)), min(An.shapes.xmin(f)), max(An.shapes.xmax(f)));
        for t = [0.5 1.0], h = f & tau == t; if any(h), fprintf('   tau %.1f: full runs %.3f to %.3f; lever error median %.3f, max %.3f\n', t, min(kF(h)), max(kF(h)), median(abs(kL(h) - kF(h))), max(abs(kL(h) - kF(h)))); end, end
    end
    eB = dC * abs(An.shapes.cBLin - An.shapes.cB); eA = dC * abs(S.cBLin - S.cB);
    fprintf('water of the cells at the sample time from the levers against the full runs, %d fields: boreholes A, B, C median error %.0f, %.0f, %.0f mg/L (max %.0f, %.0f, %.0f; values %.0f to %.0f mg/L); all cells: median %.1f mg/L, 95 %% %.0f mg/L\n', ...
        numel(kF), median(eB, 2), max(eB, [], 2), cl(min(An.shapes.cB(:))), cl(max(An.shapes.cB(:))), median(eA(:)), quantile(eA(:), 0.95));
    f = Qt == R1.Q; r1 = corrcoef(S.Gn(f), S.cB(bh.cells(1), f)); r3 = corrcoef(S.Gn(f), S.cB(bh.cells(3), f)); An.shapes.corrGn = [r1(1, 2), r3(1, 2)];
    fprintf('%d full-run fields at QX: correlation of the natural counterpart of the well sample with the water at A %.3f, at C %.3f\n', nnz(f), An.shapes.corrGn);
    % truths that are not uniform, each with its own data: uniform-field analysis against shape-aware (prior P4)
    dsets = {1985, [1985 5003], [5001 5002]}; An.dsetn = {'own 1985 record', 'own 1985 record and borehole C', 'own boreholes A and B'};
    nt = numel(kF); An.mis2 = zeros(nt, 5, nM + 1, numel(dsets));
    for d = 1:numel(dsets)
        for i = 1:nt
            w0 = p4 .* dqm; ws = cell(1, nM); for s = 1:nM, ws{s} = w0 .* ones(1, nJ); end
            for y = dsets{d}
                if y > 5000, ob = S.cB(bh.cells(y - 5000), i); else, ob = S.well(i, st(y)); end
                w0 = w0 .* like(pick(y, ry, cR, cR1, G.CBm(bh.cells, :)'), ob, sdG);
                for s = 1:nM
                    c = pick(y, ry, Sh{s}.CR, Sh{s}.CR1, Sh{s}.CB); sd = sdG(max(c, 0)); ws{s} = ws{s} .* exp(-0.5 * ((ob - c) ./ sd) .^ 2) ./ sd;
                end
            end
            An.mis2(i, :, 1, d) = stats(km, w0);
            for s = 1:nM, An.mis2(i, :, s + 1, d) = stats(Sh{s}.K(:), ws{s}(:)); end
        end
        for s = 0:nM
            if s == 0, nm = 'uniform-field analysis'; else, nm = sprintf('shape-aware, tau %.1f, %4d m', pars(s, 1), pars(s, 2)); end
            cv = kF' >= An.mis2(:, 3, s + 1, d) & kF' <= An.mis2(:, 5, s + 1, d); er = abs(An.mis2(:, 1, s + 1, d) - kF');
            fprintf('%d non-uniform truths, %-30s, %-30s: 90 %% interval covers %2d (tau 0.5: %d of %d; tau 1.0: %d of %d); mean width %.3f; mean |error| %.3f, max %.3f\n', ...
                nt, An.dsetn{d}, nm, nnz(cv), nnz(cv' & tau == 0.5), nnz(tau == 0.5), nnz(cv' & tau == 1), nnz(tau == 1), ...
                mean(An.mis2(:, 5, s + 1, d) - An.mis2(:, 3, s + 1, d)), mean(er), max(er));
        end
    end
    An.mis = An.mis2(:, :, :, 1);
end
An.ext = struct('task', {}, 'Q', {}, 'kmax', {}, 'kmin', {}, 'lpmax', {}, 'lpmin', {}, 'xmax', {}, 'xmin', {}, 'ok', {}, 'viol', {}, 'wmax', {}, 'wmin', {});
for k = 4:7
    if ~exist(fr(k), 'file'), continue; end
    X = load(fr(k));
    An.ext(end + 1) = struct('task', k, 'Q', X.Q, 'kmax', kf * X.Xmax.kappa, 'kmin', kf * X.Xmin.kappa, 'lpmax', kf * (1 - X.Xmax.GnLin / M.target), ...
        'lpmin', kf * (1 - X.Xmin.GnLin / M.target), 'xmax', X.Xmax.x, 'xmin', X.Xmin.x, 'ok', [X.Xmax.ok, X.Xmin.ok], ...
        'viol', [max([0, X.Xmax.recviol]), max([0, X.Xmin.recviol])], 'wmax', X.Xmax.well, 'wmin', X.Xmin.well);
    fprintf('extreme fields, task %d, Q %.4f: caused share reached by full runs [%.3f, %.3f] (first linear programme [%.3f, %.3f]); sample restored %d %d; record violation %.1e %.1e\n', ...
        k, X.Q, An.ext(end).kmin, An.ext(end).kmax, An.ext(end).lpmin, An.ext(end).lpmax, An.ext(end).ok, An.ext(end).viol);
end
An.VP = VP; An.VN = VN; An.cR = cR; An.cR1 = cR1; An.ry = ry; An.xs = xs; An.zs = zs; An.target = M.target; An.QM = M.QM; An.QF = M.QF; An.dC = dC; An.Clf = M.cfg.Clf;
save('-v7', fullfile(out, 'tr2_analysis.mat'), '-struct', 'An');
end

function c = pick(y, ry, cR, cR1, cB)
%PICK Model values of one datum: record with the schedule (y a year), with the wells shut (-y), borehole 5000 + k.
if y > 5000, c = sl(cB, y - 5000); elseif y > 0, c = sl(cR, find(ry == y)); else, c = sl(cR1, find(ry == -y)); end
end

function c = sl(A, k)
%SL Slice k along the last dimension of a 2-D (columns) or 3-D array.
if ndims(A) == 3, c = A(:, :, k); else, c = A(:, k); end
end

function [X, dX, u] = keep(vp, a, tau, Z)
%KEEP Logit-normal fields x = tr2_sat(u, tau, Z) with the level u (one per column of Z) that keeps the sample to
%   first order, vp' (x - a) = 0, by a vectorised Newton iteration.
ai = min(max(a, 1e-6), 1 - 1e-6); u = log(ai / (1 - ai)) * ones(1, size(Z, 2));
for it = 1:40
    [X, dX] = tr2_sat(u, tau, Z); f = vp' * X - a * sum(vp);
    if max(abs(f)) < 1e-13, break; end
    u = u - max(min(f ./ (vp' * dX), 1), -1);
end
end

function [U, U0] = design_mc(G, Z, tau, first, seed)
%DESIGN_MC Expected posterior sd of the caused share for one more measurement, with inflow and shape unknown.
%   Ensemble: the inflows of the manifold grid with the weights G.wq (prior flat in the answer) times the random
%   fields Z, each kept on the sample with the pumped lever. Candidates: a borehole sample in every cell at the
%   time of the well sample (1..N), chloride records at the wells with the schedule (N + 1..N + nY) and with the
%   wells shut (N + nY + 1..N + 2 nY). Their values follow from the levers; measurement noise is added; the
%   posterior sd is the sd of the answer within classes of the noisy value (5 % wide in chloride), averaged over
%   the classes. first: candidates already measured; column 1 + f of U is the design of a second measurement
%   given first(f) (classes 10 % wide for both). U0: sd with no new measurement.
randn('state', seed); %#ok<RAND>
m = G.m; N = G.N; nY = G.nY; nc = N + 2 * nY; nJ = size(Z, 2); nQ = numel(G.am); nf = numel(first);
nb = 160; nb2 = 82; bin = @(y, w, n) min(max(1 + floor(log(max(G.Clf + y * G.dC, 10) / 10) / w), 1), n);
W = zeros(nc * nb, 1); A1 = W; A2 = W; W2 = zeros(nc * nb2 * nb2, nf); B1 = W2; B2 = W2; s0 = zeros(1, 3);
for i = 1:nQ
    X = keep(G.VPm(:, i), G.am(i), tau, Z); D = X - G.am(i);
    kap = G.kf * (1 - (G.Gnm(i) + G.VNm(:, i)' * D) / G.target);
    VR = zeros(m, nY); VR1 = VR; for j = 1:nY, VR(:, j) = G.VRm{j}(:, i); VR1(:, j) = G.VR1m{j}(:, i); end
    Y = [G.CBm(:, i) + reshape(G.VBm(:, i), m, N)' * D; G.cR(i, :)' + VR' * D; G.cR1(i, :)' + VR1' * D];
    Y = min(max(Y, 0), 1); Y = Y + G.sdG(Y) .* randn(nc, nJ);
    w = G.wq(i) / nJ; kk = repmat(kap, nc, 1); s0 = s0 + w * [nJ, sum(kap), sum(kap .^ 2)];
    lin = (1:nc)' + (bin(Y, 0.05, nb) - 1) * nc;
    W = W + accumarray(lin(:), w, [nc * nb, 1]); A1 = A1 + accumarray(lin(:), w * kk(:), [nc * nb, 1]); A2 = A2 + accumarray(lin(:), w * kk(:) .^ 2, [nc * nb, 1]);
    if nf > 0
        bc = bin(Y, 0.10, nb2);
        for f = 1:nf
            lin = (1:nc)' + (bc - 1 + (bc(first(f), :) - 1) * nb2) * nc;
            W2(:, f) = W2(:, f) + accumarray(lin(:), w, [nc * nb2 * nb2, 1]);
            B1(:, f) = B1(:, f) + accumarray(lin(:), w * kk(:), [nc * nb2 * nb2, 1]); B2(:, f) = B2(:, f) + accumarray(lin(:), w * kk(:) .^ 2, [nc * nb2 * nb2, 1]);
        end
    end
end
U0 = sqrt(s0(3) / s0(1) - (s0(2) / s0(1)) ^ 2); U = zeros(nc, 1 + nf);
U(:, 1) = esd(reshape(W, nc, nb), reshape(A1, nc, nb), reshape(A2, nc, nb));
for f = 1:nf, U(:, 1 + f) = esd(reshape(W2(:, f), nc, []), reshape(B1(:, f), nc, []), reshape(B2(:, f), nc, [])); end
end

function u = esd(W, A1, A2)
%ESD Expected sd within classes: weights W, first and second moments A1, A2 (one row per candidate).
v = max(A2 ./ max(W, realmin) - (A1 ./ max(W, realmin)) .^ 2, 0); u = sum(W .* sqrt(v), 2) ./ sum(W, 2);
end

function s = stats(k, w)
%STATS Mean, sd and 5-50-95 % quantiles of k under the weights w.
k = k(:); w = w(:); f = w > 0 & isfinite(k); k = k(f); w = w(f) / sum(w(f));
mu = sum(w .* k); [ks, i] = sort(k); cw = cumsum(w(i));
qq = @(p) ks(find(cw >= p, 1));
s = [mu, sqrt(sum(w .* (k - mu) .^ 2)), qq(0.05), qq(0.5), qq(0.95)];
end

function L = like(c, obs, sdG)
%LIKE Likelihood of one record: observed sea water fraction obs, model c, error sd sdG(c).
s = sdG(c); L = exp(-0.5 * ((obs - c) ./ s) .^ 2) ./ s;
end

function [z, w] = gh(n)
%GH Nodes and weights of the Gauss-Hermite rule for a standard normal variable (Golub-Welsch).
J = diag(sqrt(1:n - 1), 1); J = J + J'; [V, D] = eig(J); z = diag(D); w = V(1, :)' .^ 2;
end

function S = cat_s(A, B)
%CAT_S Joins two result structures of tr2_shapes: one entry or one row per field; X, cB and cBLin are columns.
f = fieldnames(A); S = A;
for i = 1:numel(f)
    if size(A.(f{i}), 1) == 1 || any(strcmp(f{i}, {'X', 'cB', 'cBLin'})), S.(f{i}) = [A.(f{i}), B.(f{i})]; else, S.(f{i}) = [A.(f{i}); B.(f{i})]; end
end
end
