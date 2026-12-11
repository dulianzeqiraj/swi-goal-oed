function yg_exp_omega(gam, a0, t0, condT, T, nr, chk, longrun)
%YG_EXP_OMEGA  E6, part (d). Discounted critic (gamma 0.95 by default) of the logged cost with features
%   that are Markov and realisable: y_Cl^2 and the quadratic monomials of the operators' filtered estimate
%   o_t (12 features).
%   (1) The TD noise phi_t delta_t is a martingale difference: no lag terms (sample autocorrelations).
%   (2) The feature basis does not change the asymptotic error: LSTD values are identical in a whitened basis
%       (omega = 1) and in an ill-conditioned one (omega = 1e-4); Polyak-averaged TD(0) reaches the same
%       asymptote, later. (3) A short window of past records instead of the filtered estimate, in which the
%       value is not realisable: the lag terms of the noise at the projected fixed point.
    here = yg_setup(); P = yg_par();
    if nargin < 1, gam = 0.95; end
    if nargin < 2, a0 = 0.02; end
    if nargin < 3, t0 = 1000; end
    if nargin < 4, condT = [10 100]; end
    if nargin < 5, T = 200000; end
    if nargin < 6, nr = 100; end
    if nargin < 7, chk = [120 240 600 1200 2400 6000 12000 24000 60000 120000 200000]; end
    if nargin < 8, longrun = true; end
    sde = 0.1;
    L = yg_logged(P, struct('g', 1, 'sd_e', sde));
    G = yg_lqg(P.A0, P.B0, P.C, P.V, P.Sw, P.Q, P.R);
    K = G.K; M = G.M; Sn = G.Sn; A = P.A0; B = P.B0; c2 = P.C(2, :)';
    % exact value: V = y_Cl^2 + o' Pi o + kappa
    Ag = A - B * K;
    Pi = yg_stein(sqrt(gam) * Ag', P.R * (K' * K) + gam * (Ag' * (c2 * c2') * Ag));
    kap = (P.R * sde ^ 2 + gam * ((c2' * B) ^ 2 * sde ^ 2 + Sn(2, 2) + sde ^ 2 * (B' * Pi * B) + trace(M' * Pi * M * Sn))) / (1 - gam);
    % raw features psi = (y_Cl^2, monomials of o, 1); exact coefficients
    % for an off-diagonal monomial o_i o_j the coefficient is 2 Pi_ij; for a diagonal one Pi_ii
    th_raw = zeros(12, 1); th_raw(1) = 1;
    k = 0;
    for i = 1:4, for j = i:4, k = k + 1; th_raw(1 + k) = Pi(i, j) * (1 + (i ~= j)); end, end
    th_raw(12) = kap;
    % exact second moments of psi: u = (y_Cl, o) Gaussian
    Hu = [L.Hy(2, :); L.Ho]; Ju = [L.Jy(2, :); L.Jo];
    Su = Hu * L.Sig * Hu' + Ju * L.N * Ju';
    Aq = cell(1, 12); Aq{1} = zeros(5); Aq{1}(1, 1) = 1;
    k = 0; for i = 1:4, for j = i:4, k = k + 1; Ak = zeros(5); Ak(1 + i, 1 + j) = 0.5; Ak(1 + j, 1 + i) = 0.5; if i == j, Ak(1 + i, 1 + i) = 1; end, Aq{1 + k} = Ak; end, end
    Mpsi = ones(12);
    for i = 1:11
        Mpsi(i, 12) = trace(Aq{i} * Su); Mpsi(12, i) = Mpsi(i, 12);
        for j = i:11
            Mpsi(i, j) = 2 * trace(Aq{i} * Su * Aq{j} * Su) + trace(Aq{i} * Su) * trace(Aq{j} * Su); Mpsi(j, i) = Mpsi(i, j);
        end
    end
    T1 = inv(sqrtm(Mpsi)); T1 = real(T1 + T1') / 2;
    rs = randn('state'); randn('state', 4); [Uo, ~] = qr(randn(12)); randn('state', rs);
    Tb = {T1};
    for ic = 1:numel(condT)
        s = logspace(0, -log10(condT(ic)), 12)';
        Tb{end + 1} = Uo * diag(s) * Uo' * T1; %#ok<AGROW>
    end
    nb = numel(Tb); T2 = Tb{end};
    om = zeros(1, nb); lmax = om; trM = om;
    for b = 1:nb, Mb = Tb{b} * Mpsi * Tb{b}'; om(b) = min(eig((Mb + Mb') / 2)); lmax(b) = max(eig((Mb + Mb') / 2)); trM(b) = trace(Mb); end
    fprintf('omega %s, largest eigenvalue %s, E|phi|^2 %s\n', mat2str(om, 3), mat2str(lmax, 3), mat2str(trM, 3));
    % simulation
    rs = randn('state'); randn('state', 21);
    [U0, E0] = eig((L.Sig + L.Sig') / 2); R0 = U0 * diag(sqrt(max(diag(E0), 0)));
    sst = R0 * randn(L.ns, nr); sdn = sqrt(diag(L.N));
    nz = sdn .* randn(L.nn, nr);
    psi = feats(L, sst, nz, P);
    AN = zeros(12, 12, nr); bN = zeros(12, nr);
    % both bases start from the same value function: the constant mean cost / (1 - gamma) (reward centring)
    th0raw = zeros(12, 1); th0raw(12) = (trace(diag([1 P.R]) * ([L.Hy(2, :); L.Hq] * L.Sig * [L.Hy(2, :); L.Hq]' + [L.Jy(2, :); L.Jq] * L.N * [L.Jy(2, :); L.Jq]'))) / (1 - gam);
    th = cell(1, nb); for b = 1:nb, th{b} = repmat(Tb{b}' \ th0raw, 1, nr); end
    thb = th;
    err = zeros(numel(chk), 1 + 2 * nb); ic = 1;
    mart = zeros(61, 12); cbar = zeros(61, 1);       % not used; autocorrelations from the long chain below
    for t = 1:T
        c = (L.Hy(2, :) * sst + L.Jy(2, :) * nz) .^ 2 + P.R * (L.Hq * sst + L.Jq * nz) .^ 2;
        sst = L.Phi * sst + L.Gam * nz;
        nz = sdn .* randn(L.nn, nr);
        psin = feats(L, sst, nz, P);
        d = psi - gam * psin;
        AN = AN + reshape(psi, 12, 1, nr) .* reshape(d, 1, 12, nr);
        bN = bN + psi .* c;
        al = a0 / (1 + t / t0) ^ 0.6;
        for b = 1:nb
            ph = Tb{b} * psi; phn = Tb{b} * psin;
            dl = c + gam * sum(phn .* th{b}, 1) - sum(ph .* th{b}, 1);
            th{b} = th{b} + al * ph .* dl;
            thb{b} = thb{b} + (th{b} - thb{b}) / t;
        end
        psi = psin;
        if ic <= numel(chk) && t == chk(ic)
            e = zeros(1 + 2 * nb, nr);
            for r = 1:nr
                thL = AN(:, :, r) \ bN(:, r);                      % LSTD, raw basis
                e(1, r) = (thL - th_raw)' * Mpsi * (thL - th_raw);
                for b = 1:nb                                        % LSTD in basis b (value predictions identical)
                    Ab = Tb{b} * AN(:, :, r) * Tb{b}'; bb = Tb{b} * bN(:, r);
                    thLb = Ab \ bb; dv = Tb{b}' * thLb - th_raw;
                    e(1 + b, r) = dv' * Mpsi * dv;
                    dvt = Tb{b}' * thb{b}(:, r) - th_raw;           % averaged TD in basis b
                    e(1 + nb + b, r) = dvt' * Mpsi * dvt;
                end
            end
            err(ic, :) = mean(e, 2)';
            fprintf('N %6d: N x error: LSTD %s ; averaged TD %s\n', t, mat2str(t * err(ic, 1:1 + nb), 4), mat2str(t * err(ic, 2 + nb:end), 4));
            yg_flush();
            ic = ic + 1;
        end
    end
    randn('state', rs);
    E6o.gam = gam; E6o.omega = om; E6o.lmax = lmax; E6o.trM = trM; E6o.chk = chk; E6o.err = err; E6o.nr = nr; E6o.a0 = a0; E6o.t0 = t0;
    E6o.kappa = kap; E6o.Pi = Pi; E6o.cond_T2 = cond(T2 / T1); E6o.condT = condT;
    if ~longrun, return; end
    % (1) martingale check and (3) window features: one long chain
    Tl = 400000;
    [Y, Qp, S] = yg_simlog(L, Tl + 1, 1, 77);
    S = S(:, :, 1); Y = Y(:, :, 1);
    % the filtered estimate needs the reading noise: rebuild it from the readings and the prior estimate
    o = zeros(4, Tl + 1); p = S(5:8, :);
    for t = 1:Tl + 1, o(:, t) = p(:, t) + M * (Y(:, t) - P.C * p(:, t)); end
    cl = Y(2, 1:Tl + 1) .^ 2 + P.R * Qp(1:Tl + 1)' .^ 2;
    psiL = [Y(2, :) .^ 2; yg_quadfeat(o)];
    dl = cl(1:Tl) + gam * (psiL(:, 2:end)' * th_raw)' - (psiL(:, 1:Tl)' * th_raw)';
    mt = psiL(:, 1:Tl) .* dl;
    acm = acorr(mt', 60); acc = acorr(cl(1:Tl)', 60);
    % window features: quadratic monomials of (y_t, y_{t-1}, q_{t-1}) and a constant
    Wn = [Y(:, 2:end); Y(:, 1:end - 1); Qp(1:end - 1)'];        % column t corresponds to month t+1
    [psiW] = yg_quadfeat(Wn);
    cw = cl(2:end);
    nW = size(psiW, 1); TW = size(psiW, 2) - 1;
    AW = psiW(:, 1:TW) * (psiW(:, 1:TW) - gam * psiW(:, 2:TW + 1))'; bW = psiW(:, 1:TW) * cw(1:TW)';
    thW = AW \ bW;
    dW = cw(1:TW) + gam * (psiW(:, 2:TW + 1)' * thW)' - (psiW(:, 1:TW)' * thW)';
    mW = psiW(:, 1:TW) .* dW;
    acw = acorr(mW', 60);
    % inflation factor of the noise variance by the lag terms: 1 + 2 sum_k rho_k (median over components)
    infl_b = median(1 + 2 * sum(acm(2:end, :), 1)); infl_w = median(1 + 2 * sum(acw(2:end, 1:end - 1), 1));
    fprintf('martingale check: max |rho_k|, k = 1..60: belief features %.4f (band %.4f); window features %.4f; logged cost %.4f\n', ...
        max(max(abs(acm(2:end, :)))), 2 / sqrt(Tl), max(max(abs(acw(2:end, 1:end - 1)))), max(abs(acc(2:end))));
    fprintf('noise inflation by lag terms (median over features): belief %.3f, window %.3f\n', infl_b, infl_w);
    E6o.acm = acm; E6o.acc = acc; E6o.acw = acw; E6o.infl_b = infl_b; E6o.infl_w = infl_w; E6o.Tl = Tl;
    save(fullfile(here, 'out', 'E6_omega.mat'), 'E6o', '-v7');
end

function psi = feats(L, s, nz, P)
    y2 = L.Hy(2, :) * s + L.Jy(2, :) * nz;
    o = L.Ho * s + L.Jo * nz;
    psi = [y2 .^ 2; yg_quadfeat(o)];
end

function R = acorr(X, kmax)
    X = X - mean(X, 1); v = mean(X .^ 2, 1);
    R = zeros(kmax + 1, size(X, 2));
    for k = 0:kmax
        R(k + 1, :) = mean(X(1 + k:end, :) .* X(1:end - k, :), 1) ./ v;
    end
end
