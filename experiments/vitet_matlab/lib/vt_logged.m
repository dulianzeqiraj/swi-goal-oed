function L = vt_logged(P, o)
%VT_LOGGED  The logged world: aquifer + operators who use the records only.
%   Options (struct o, all optional):
%     A, B        true aquifer (default P.A0, P.B0); C, V record network (default P.C, P.V)
%     Aop, Bop    the operators' model (default: the true aquifer)
%     K           the operators' gain on their filtered estimate (default: g x the optimal gain of their model)
%     g           gain factor (default 1); sd_e unrecorded variation (default P.sd_e)
%     sd_d, phi   recorded dither d_t = phi d_{t-1} + eta_t, stationary sd sd_d (default 0)
%   Operators: o_t = p_t + M (y_t - C p_t) (filtered estimate), q_t = -K o_t + e_t + d_t,
%              p_{t+1} = Aop o_t + Bop q_t. State s = (z, p[, d_{t-1}]), noise n = (w, v, e, eta).
%   Linear maps a_t = Ha s_t + Ja n_t for a in {z, y, q, o (filtered), p, d}; s' = Phi s + Gam n.
    if nargin < 2, o = struct(); end
    A = gf(o, 'A', P.A0); B = gf(o, 'B', P.B0); C = gf(o, 'C', P.C); V = gf(o, 'V', P.V);
    Aop = gf(o, 'Aop', A); Bop = gf(o, 'Bop', B);
    g = gf(o, 'g', 1); sd_e = gf(o, 'sd_e', P.sd_e); sd_d = gf(o, 'sd_d', 0); phi = gf(o, 'phi', 0);
    Gop = vt_lqg(Aop, Bop, C, V, P.Sw, P.Q, P.R);
    K = gf(o, 'K', g * Gop.K);
    M = Gop.M;
    n = size(A, 1); ny = size(C, 1);
    ar = sd_d > 0 && phi ~= 0;
    ns = 2 * n + ar; nn = n + ny + 2;
    Iw = 1:n; Iv = n + (1:ny); Ie = n + ny + 1; Ieta = n + ny + 2;
    Nd = [diag(P.Sw); diag(V); sd_e ^ 2; sd_d ^ 2 * (1 - phi ^ 2)];
    if any(abs(P.Sw - diag(diag(P.Sw))) > 0), error('vt_logged: Sw must be diagonal'); end
    L.N = diag(Nd);
    Hz = [eye(n), zeros(n, n + ar)]; Jz = zeros(n, nn);
    Hp = [zeros(n), eye(n), zeros(n, ar)]; Jp = zeros(n, nn);
    Hy = C * Hz; Jy = zeros(ny, nn); Jy(:, Iv) = eye(ny);
    Ho = Hp + M * (Hy - C * Hp); Jo = M * Jy;
    Hd = zeros(1, ns); if ar, Hd(ns) = phi; end
    Jd = zeros(1, nn); Jd(Ieta) = 1;
    Je = zeros(1, nn); Je(Ie) = 1;
    Hq = -K * Ho + Hd; Jq = -K * Jo + Je + Jd;
    Jw = zeros(n, nn); Jw(:, Iw) = eye(n);
    Phi = zeros(ns); Gam = zeros(ns, nn);
    Phi(1:n, :) = A * Hz + B * Hq;         Gam(1:n, :) = B * Jq + Jw;
    Phi(n + (1:n), :) = Aop * Ho + Bop * Hq; Gam(n + (1:n), :) = Aop * Jo + Bop * Jq;
    if ar
        Phi(ns, ns) = phi; Gam(ns, :) = Jd;
    end
    L.Phi = Phi; L.Gam = Gam;
    L.rho = max(abs(eig(Phi)));
    if L.rho >= 1
        L.J = Inf; L.Sig = []; L.stable = false;
    else
        S = vt_stein(Phi, Gam * L.N * Gam'); L.Sig = (S + S') / 2; L.stable = true;
        L.J = trace(P.Q * L.Sig(1:n, 1:n)) + P.R * (Hq * L.Sig * Hq' + Jq * L.N * Jq');
    end
    L.Hz = Hz; L.Jz = Jz; L.Hp = Hp; L.Jp = Jp; L.Hy = Hy; L.Jy = Jy; L.Ho = Ho; L.Jo = Jo;
    L.Hq = Hq; L.Jq = Jq; L.Hd = Hd; L.Jd = Jd;
    L.A = A; L.B = B; L.C = C; L.V = V; L.Aop = Aop; L.Bop = Bop; L.K = K; L.M = M;
    L.sd_e = sd_e; L.sd_d = sd_d; L.phi = phi; L.g = g; L.ns = ns; L.nn = nn; L.ny = ny; L.n = n;
end

function v = gf(o, f, d)
    if isfield(o, f) && ~isempty(o.(f)), v = o.(f); else, v = d; end
end
