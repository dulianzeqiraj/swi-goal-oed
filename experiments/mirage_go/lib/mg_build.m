function S = mg_build(G, names)
%MG_BUILD  Augmented linear system of the head block: aquifer heads, clay compartments and the unknowns
%of the boundary conditions and of the closure, dX = A X dt + dW with W of intensity diag(Qc).
%
%   S = MG_BUILD(G, names) assembles, for the model G and the list of extra states names (a cell array of
%   keys of G.ex), the matrices of
%       M_h dh/dt  = -(L + diag(g_sea + g_top)) h - sum_k diag(s_k a_k) (h - h_k) + sum_e f_e x_e,
%       dh_k/dt    =  a_k (h - h_k),
%       dx_e/dt    =  0 (constant unknowns) or -x_e/tau_e + noise (Ornstein-Uhlenbeck anomalies).
%   G fields: n (cells), Mh (storage of each cell, n-by-1), L (conductance Laplacian, n-by-n),
%   gsea (conductance to the sea, n-by-1), gtop (optional: steady leakage conductance of an open clay to its
%   far face, n-by-1), cs, ca (capacities and rates of the K compartments, n-by-K),
%   ex (struct: one field per extra state with f (n-by-1 forcing per unit value), kind ('const' or
%   'ou'), tau (years), sd (prior or stationary standard deviation)).
%   Returns S.A, S.Qc, S.N, S.nh (number of head states), S.idx (struct of state indices of the extras),
%   S.names.

    n = G.n; K = size(G.cs, 2); nh = n * (K + 1); p = numel(names);
    N = nh + p;
    A = zeros(N, N); Qc = zeros(N, 1);
    Lt = full(G.L) + diag(G.gsea);
    if isfield(G, 'gtop'), Lt = Lt + diag(G.gtop); end    % steady leakage to the far face of an open clay
    sa = G.cs .* G.ca;                                  % n-by-K exchange coefficients
    A(1:n, 1:n) = -(Lt + diag(sum(sa, 2))) ./ G.Mh;
    for k = 1:K
        r = n * k + (1:n);
        A(1:n, r) = diag(sa(:, k) ./ G.Mh);
        A(r, r) = -diag(G.ca(:, k));
        A(r, 1:n) = diag(G.ca(:, k));
    end
    idx = struct();
    for e = 1:p
        nm = names{e}; x = G.ex.(nm); j = nh + e;
        idx.(nm) = j;
        A(1:n, j) = x.f(:) ./ G.Mh;
        if strcmp(x.kind, 'ou')
            A(j, j) = -1 / x.tau; Qc(j) = 2 * x.sd^2 / x.tau;
        end
    end
    S.A = A; S.Qc = Qc; S.N = N; S.nh = nh; S.n = n; S.K = K; S.idx = idx; S.names = names;
end
