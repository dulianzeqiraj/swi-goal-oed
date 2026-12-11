function c = mg_clay(ell, Ss, Kv, K, face)
%MG_CLAY  Compartments of a diffusing clay layer (Proposition 1): the exact Markovian lift.
%
%   c = MG_CLAY(ell, Ss, Kv, K, face) returns the rates and capacities of the first K compartments of a
%   clay layer of thickness ell (m), specific storage Ss (1/m) and vertical conductivity Kv (m/yr) that is
%   in contact with the aquifer at one face. At the far face the clay is
%     'closed' (default; a basal clay, or half of an interbed drained on both faces):
%         a_j = (2j-1)^2 pi^2 D / (4 ell^2),   s_j = 8 S' / ((2j-1)^2 pi^2),   sum_j s_j = S',   c0 = 0;
%     'open' (a leaky cover whose far face is held at a fixed head):
%         a_j = j^2 pi^2 D / ell^2,            s_j = 2 S' / (j^2 pi^2),        sum_j s_j = S'/3, c0 = Kv/ell,
%   with D = Kv/Ss and S' = Ss ell; c0 is the steady leakage conductance (per unit area) to the far face.
%   The capacity that the K compartments leave out, eps_K sum_j s_j with
%     eps_K = 1 - (8/pi^2) sum_{j<=K} (2j-1)^(-2)   (closed),   eps_K = 1 - (6/pi^2) sum_{j<=K} j^(-2)   (open),
%   is returned as c.lumped: it is added to the storage of the aquifer, in instantaneous equilibrium with
%   the head. ell, Ss and Kv may be column vectors (one clay per cell); a and s are then n-by-K.
%
%   Fields: a, s (n-by-K), lumped, Sp (S'), total (sum of all capacities), c0, D, horizon (1/(2 a_1)),
%   all n-by-1, and eps, face, beta (the sine coefficients that map a legacy profile to the compartments).

    if nargin < 5, face = 'closed'; end
    ell = ell(:); Ss = Ss(:) .* ones(size(ell)); Kv = Kv(:) .* ones(size(ell));
    D = Kv ./ Ss; Sp = Ss .* ell;
    j = 1:K;
    switch face
        case 'closed'
            m = 2 * j - 1;
            c.a = (m.^2 * pi^2 / 4) .* (D ./ ell.^2);
            c.s = Sp .* (8 ./ (m.^2 * pi^2));
            c.eps = 1 - (8 / pi^2) * sum(1 ./ m.^2);
            c.total = Sp; c.c0 = zeros(size(ell));
            c.beta = 4 ./ (m * pi);
        case 'open'
            c.a = (j.^2 * pi^2) .* (D ./ ell.^2);
            c.s = Sp .* (2 ./ (j.^2 * pi^2));
            c.eps = 1 - (6 / pi^2) * sum(1 ./ j.^2);
            c.total = Sp / 3; c.c0 = Kv ./ ell;
            c.beta = 2 ./ (j * pi);
        otherwise
            error('mg_clay: face must be closed or open');
    end
    c.lumped = c.eps * c.total;
    c.Sp = Sp; c.D = D; c.face = face;
    c.horizon = 1 ./ (2 * c.a(:, 1));
end
