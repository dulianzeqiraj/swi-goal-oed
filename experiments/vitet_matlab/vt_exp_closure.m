function vt_exp_closure(napi)
%VT_EXP_CLOSURE  E11. Is the class of linear rules on the exact window (4 past rates, the current and 3 past
%   readings) closed under policy improvement? For a linear rule pi with controller state xi
%   (xi' = F0 xi + G0 y + Eq q, q = Hc xi + Dc y), the relative value of pi on (z, xi) is quadratic,
%   h = x' Pi x with Pi = Phi' Pi Phi + M, and the greedy rule given all records is
%       q'_t = -k1 z_{t|t} - k2 (F0 xi_t + G0 y_t),   [k1 k2] = (R + b'Pi b)^{-1} b'Pi diag(A, I), b = (B; Eq).
%   The improved rule is a window rule exactly when k1 z_{t|t} is a linear function of the window. Reported for
%   belief rules (gain 1, 0.8, 0.4, realised on the window) and for the best rules of three windows that are not
%   functions of the belief: R2 of k1 z_{t|t} and of q'_t on the window, cost of pi, of the improvement pi' and
%   of the projection of pi' on the window; then napi steps of projected policy iteration from each rule.
    if nargin < 1, napi = 12; end
    here = vt_setup(); P = vt_par(); n = 4; ny = 2;
    G = vt_lqg(P.A0, P.B0, P.C, P.V, P.Sw, P.Q, P.R); Js = G.J;
    w44 = struct('na', 4, 'nb', 4, 'k0', 0);
    rules = {};
    % belief rules on the window (Theorem 6): ARX form of the controller with gain g
    for g = [1 0.8 0.4]
        Gr = vt_lqg(P.A0, P.B0, P.C, P.V, P.Sw, P.Q, P.R, g);
        [b, a] = vt_arx_of(Gr.F, Gr.Gc, Gr.Hc, Gr.Dc);
        fprintf('gain %.1f: norm of b_4 (Cayley-Hamilton) %.2e\n', g, norm(b(9:10)));
        rules{end + 1} = struct('name', sprintf('belief rule, gain %.1f (window form)', g), 'b', b(1:8), 'a', a); %#ok<AGROW>
    end
    % best rules on short windows (not functions of the belief), as in E8b
    W = {struct('na', 2, 'nb', 3, 'k0', 0), struct('na', 1, 'nb', 2, 'k0', 0), struct('na', 0, 'nb', 8, 'k0', 0)};
    for i = 1:numel(W)
        ws = W{i}; np = 2 * ws.nb + ws.na; fun = @(x) vt_winfun(x, ws, P);
        randn('state', 31 + i); best = Inf;
        for s = 1:8
            while true, x0 = 0.3 * randn(np, 1); if isfinite(fun(x0)), break; end, end
            [x1, J1] = vt_bfgs(fun, x0, struct('maxit', 4000)); if J1 < best, best = J1; xb = x1; end
        end
        rules{end + 1} = struct('name', sprintf('best rule on %d rates + %d readings', ws.na, ws.nb), ...
            'b', xb(1:2 * ws.nb)', 'a', xb(2 * ws.nb + 1:end)'); %#ok<AGROW>
    end
    out = {};
    for i = 1:numel(rules)
        r = rules{i};
        [Jpi, Jimp, Jproj, r2k, r2q, xproj, chk, deg] = improve(P, r.b, r.a, G);
        % projected policy iteration: improve, project on the window under the current rule, repeat
        Japi = NaN(1, napi); x = xproj;
        for it = 1:napi
            Jx = vt_winfun(x, w44, P); Japi(it) = Jx;
            if ~isfinite(Jx), break; end
            [~, ~, ~, ~, ~, x] = improve(P, x(1:8)', x(9:12)', G);
        end
        o = struct('name', r.name, 'J', Jpi, 'Jimp', Jimp, 'Jproj', Jproj, 'r2k', r2k, 'r2q', r2q, ...
            'Japi', Japi, 'deg', deg);
        out{end + 1} = o; %#ok<AGROW>
        fprintf(['%-44s excess %8.4f%% | improved %8.4f%% (McMillan degree %d) | projected %9.4f%% | R2 under pi: ' ...
            'k1*z %.10f, q'' %.10f\n'], r.name, 100 * (Jpi - Js) / Js, 100 * (Jimp - Js) / Js, deg, ...
            100 * (Jproj - Js) / Js, r2k, r2q);
        fprintf('   projected policy iteration (excess %%): %s\n', mat2str(100 * (Japi - Js) / Js, 5));
    end
    % belief rules improved with their filter memory (Hewer step): again belief rules, of degree 4
    hew = NaN(3, 4); gs = [1 0.8 0.4];
    for i = 1:3
        Gr = vt_lqg(P.A0, P.B0, P.C, P.V, P.Sw, P.Q, P.R, gs(i));
        [Jpi, Jimp, ~, ~, ~, ~, c0, deg] = improve(P, [], [], G, Gr);
        hew(i, :) = [gs(i), (Jpi - Js) / Js, (Jimp - Js) / Js, deg];
        fprintf('belief rule gain %.1f, filter memory: excess %.4f%% -> improved %.4f%% (degree %d)\n', gs(i), ...
            100 * hew(i, 2), 100 * hew(i, 3), deg);
    end
    % exact policy iteration with the filter memory from the timid rule (gain 0.4): Hewer's iteration
    Gr = vt_lqg(P.A0, P.B0, P.C, P.V, P.Sw, P.Q, P.R, 0.4); kk = 0.4 * G.K; hseq = NaN(1, 6);
    for it = 1:6
        Gk = gainctrl(P, G, kk);
        hseq(it) = (vt_ctrl_grad(P, Gk.F, Gk.Gc, Gk.Hc, Gk.Dc, {}) - Js) / Js;
        kk = vt_hewer(P, Gk);
    end
    fprintf('exact policy iteration with filter memory from gain 0.4 (excess %%): %s\n', mat2str(100 * hseq, 5));
    E11.hseq = hseq;
    % check: the improvement of the optimal rule in its filter form is the optimal rule
    [~, ~, ~, ~, ~, ~, c0] = improve(P, [], [], G, G);
    fprintf('check: improvement of the optimal rule (filter form) = optimal gain, |k - K| = %.2e\n', c0);
    E11.Jstar = Js; E11.rules = out; E11.chk_opt = c0; E11.napi = napi; E11.hewer = hew; E11.hseq = hseq;
    save(fullfile(here, 'out', 'E11_closure.mat'), 'E11', '-v7');
end


function [Jpi, Jimp, Jproj, r2k, r2q, xproj, chk, deg] = improve(P, b, a, G, Gf)
%IMPROVE  One policy-improvement step for the linear rule given by its window coefficients (b, a) or, when Gf
%   is given, by the filter form of an LQG controller.
    A = P.A0; B = P.B0; C = P.C; Q = P.Q; R = P.R; n = 4; ny = 2;
    if nargin < 5                                   % window form: xi = (y_{t-1..}, q_{t-1..})
        [F, Gc, Hc, Dc] = vt_window(b, a, ny);
        k = size(F, 1); Eq = zeros(k, 1);
        if numel(a) > 0, Eq((numel(b) / ny - 1) * ny + 1) = 1; end
    else                                            % filter form: xi = prior estimate z_{t|t-1}
        F = Gf.F; Gc = Gf.Gc; Hc = Gf.Hc; Dc = Gf.Dc; k = n; Eq = B;
    end
    F0 = F - Eq * Hc; G0 = Gc - Eq * Dc;
    % relative value of pi on x = (z, xi), before the reading of the month
    Phi = [A + B * Dc * C, B * Hc; Gc * C, F];
    Lq = [Dc * C, Hc];
    M = blkdiag(Q, zeros(k)) + R * (Lq' * Lq);
    Pi = vt_stein(Phi', M); Pi = (Pi + Pi') / 2;
    bb = [B; Eq]; w = R + bb' * Pi * bb;
    k1 = (bb' * Pi(:, 1:n)) * A / w; k2 = (bb' * Pi(:, n + 1:end)) / w;
    Gk = vt_lqg_filter(A, C, P.V, P.Sw); Mk = Gk.M; IMC = eye(n) - Mk * C;
    chk = NaN;
    if nargin >= 5                                  % filter form: q' = -(k1 + k2 A) z_{t|t}
        chk = norm(k1 + k2 * A - vt_hewer(P, Gf));
    end
    % the improved rule as a controller from the readings to the rate: state c = (z_{t-1|t-1}, q_{t-1}, xi)
    Hc2 = [-k1 * IMC * A, -k1 * IMC * B, -k2 * F0]; Dc2 = -k1 * Mk - k2 * G0;
    F2 = [[IMC * A, IMC * B, zeros(n, k)]; Hc2; [zeros(k, n + 1), F0] + Eq * Hc2];
    G2 = [Mk; Dc2; G0 + Eq * Dc2];
    deg = mcmillan(F2, G2, Hc2);
    % cost of pi and of the improved rule (closed loop with the filter): s = (z, xi, f = z_{t-1|t-1}, p = q_{t-1})
    Jpi = trace(M * vt_stein(Phi, blkdiag(P.Sw, zeros(k)) + [B * Dc; Gc] * P.V * [B * Dc; Gc]')) + R * Dc * P.V * Dc';
    Lz = [Mk * C, zeros(n, k), IMC * A, IMC * B]; lz = Mk;
    Lq2 = -k1 * Lz - k2 * [G0 * C, F0, zeros(k, n), zeros(k, 1)]; lq2 = -k1 * lz - k2 * G0;
    ns = n + k + n + 1;
    Ph2 = [[A, zeros(n, k + n + 1)] + B * Lq2; [G0 * C, F0, zeros(k, n + 1)] + Eq * Lq2; Lz; Lq2];
    Gm2 = [[eye(n); zeros(k + n + 1, n)], [B * lq2; G0 + Eq * lq2; lz; lq2]];
    if max(abs(eig(Ph2))) < 1
        S2 = vt_stein(Ph2, Gm2 * blkdiag(P.Sw, P.V) * Gm2');
        Jimp = trace(Q * S2(1:n, 1:n)) + R * (Lq2 * S2 * Lq2' + lq2 * P.V * lq2');
    else
        Jimp = Inf;
    end
    Jproj = NaN; r2k = NaN; r2q = NaN; xproj = NaN(12, 1);
    if nargin >= 5, return; end
    % projection of the improved rule on the window (4 readings incl. the current one, 4 rates) under pi
    S = vt_winsys(P, F, Gc, Hc, Dc, 24);
    Ex = zeros(k, S.ns); Ex(:, n + (1:k)) = eye(k);
    hq = -k1 * S.Hf - k2 * (F0 * Ex + G0 * S.Hy); jq = -k1 * S.Jf - k2 * G0 * S.Jy;
    hk = k1 * S.Hf; jk = k1 * S.Jf;
    [Hw, Jw] = winrows(S, 4, 4);
    [r2q, beta] = r2of(S, Hw, Jw, hq, jq);
    r2k = r2of(S, Hw, Jw, hk, jk);
    xproj = beta;
    Jproj = vt_winfun(xproj, struct('na', 4, 'nb', 4, 'k0', 0), P);
end


function [Hw, Jw] = winrows(S, L, na)
    ny = S.ny; ns = S.ns; nn = size(S.N, 1); rows = {}; jrows = {};
    for j = 0:L - 1
        if j == 0, rows{end + 1} = S.Hy; jrows{end + 1} = S.Jy; %#ok<AGROW>
        else, Rr = zeros(ny, ns); Rr(:, S.iy((j - 1) * ny + (1:ny))) = eye(ny); rows{end + 1} = Rr; jrows{end + 1} = zeros(ny, nn); end %#ok<AGROW>
    end
    for j = 1:na, Rr = zeros(1, ns); Rr(S.iq(j)) = 1; rows{end + 1} = Rr; jrows{end + 1} = zeros(1, nn); end %#ok<AGROW>
    Hw = vertcat(rows{:}); Jw = vertcat(jrows{:});
end


function [r2, beta] = r2of(S, Hw, Jw, hc, jc)
    Sww = Hw * S.Sig * Hw' + Jw * S.N * Jw'; Swc = Hw * S.Sig * hc' + Jw * S.N * jc';
    vc = hc * S.Sig * hc' + jc * S.N * jc';
    beta = pinv(Sww) * Swc; r2 = (Swc' * beta) / vc;
end


function k = vt_hewer(P, Gf)
%VT_HEWER  Gain of one policy-improvement step (Hewer, 1971) for the belief rule q = -k0 z_{t|t} of the LQG
%   controller Gf: k = W_k^{-1} B' P_k A with P_k = (A - B k0)' P_k (A - B k0) + Q + k0' R k0.
    A = P.A0; B = P.B0;
    k0 = -Gf.Hc / (eye(4) - Gf.M * P.C);
    Ak = A - B * k0;
    Pk = vt_stein(Ak', P.Q + P.R * (k0' * k0));
    k = (P.R + B' * Pk * B) \ (B' * Pk * A);
end


function d = mcmillan(F, G, H)
%MCMILLAN  Numerical McMillan degree of the strictly proper part H (zI - F)^{-1} G: rank of the block Hankel
%   matrix of its Markov parameters (relative tolerance 1e-9), on a balanced scale when F is unstable.
    m = 12; ny = size(G, 2); sc = max(1, 1.05 * max(abs(eig(F))));
    Fs = F / sc; hk = cell(1, 2 * m); Fk = eye(size(F));
    for j = 1:2 * m, hk{j} = H * Fk * G / sc; Fk = Fs * Fk; end
    Hk = zeros(m, ny * m);
    for i = 1:m, for j = 1:m, Hk(i, (j - 1) * ny + (1:ny)) = hk{i + j - 1}; end, end
    s = svd(Hk); d = sum(s > 1e-9 * s(1));
end


function Gk = gainctrl(P, G, k)
%GAINCTRL  LQG controller (filter form) of the belief rule q = -k z_{t|t} for any gain k.
    I = eye(4); A = P.A0; B = P.B0;
    Gk.M = G.M; Gk.F = (A - B * k) * (I - G.M * P.C); Gk.Gc = (A - B * k) * G.M;
    Gk.Hc = -k * (I - G.M * P.C); Gk.Dc = -k * G.M;
end
