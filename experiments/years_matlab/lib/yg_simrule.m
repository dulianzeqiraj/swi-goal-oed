function R = yg_simrule(P, rule, T, nrep, seed, burn, o)
%YG_SIMRULE  Simulates the true aquifer under a (possibly non-linear, randomised) records-only rule, and in
%   parallel under the optimal rule with the same forcing and record noise (common random numbers).
%   rule.init(nrep) -> state; rule.act(state, y, t) -> [q (1 x nrep), state]. Records y = C z + v.
%   Returns per chain: mean cost of the rule, mean cost of the optimal rule (paired), and the identity
%   statistic mean W (q - q*)^2, q* = -K zh_{t|t} on the rule's own records (Theorem 1).
    if nargin < 7, o = struct(); end
    A = P.A0; B = P.B0; C = P.C; V = P.V;
    if isfield(o, 'A'), A = o.A; end
    if isfield(o, 'B'), B = o.B; end
    G = yg_lqg(A, B, C, V, P.Sw, P.Q, P.R);
    K = G.K; M = G.M; W = G.W; n = size(A, 1); ny = size(C, 1);
    rs = randn('state'); randn('state', seed);
    sw = sqrt(diag(P.Sw)); sv = sqrt(diag(V));
    % both chains start at zero; the burn-in brings them close to the stationary law
    z1 = zeros(n, nrep); z2 = z1; x1 = z1; x2 = z1;
    st = rule.init(nrep);
    cr = zeros(1, nrep); co = cr; di = cr;
    for t = 1:(burn + T)
        w = sw .* randn(n, nrep); v = sv .* randn(ny, nrep);
        y1 = C * z1 + v; y2 = C * z2 + v;
        o1 = x1 + M * (y1 - C * x1); o2 = x2 + M * (y2 - C * x2);
        [q1, st] = rule.act(st, y1, t);
        q2 = -K * o2;
        if t > burn
            cr = cr + (P.CCL * z1) .^ 2 + P.R * q1 .^ 2;
            co = co + (P.CCL * z2) .^ 2 + P.R * q2 .^ 2;
            di = di + W * (q1 + K * o1) .^ 2;
        end
        z1 = A * z1 + B * q1 + w; z2 = A * z2 + B * q2 + w;
        x1 = A * o1 + B * q1; x2 = A * o2 + B * q2;
    end
    randn('state', rs);
    R.Jrule = cr / T; R.Jopt = co / T; R.ident = di / T; R.Jstar = G.J; R.W = W; R.K = K; R.M = M;
end
