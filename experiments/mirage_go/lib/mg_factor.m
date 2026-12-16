function L = mg_factor(C)
%MG_FACTOR  A factor L with L*L' = C of a symmetric positive semidefinite matrix (eigenvalues below zero
%from round-off are set to zero; zero columns are dropped).
    C = 0.5 * (C + C');
    [V, D] = eig(C); d = diag(D);
    keep = d > max(d) * 1e-14;
    L = V(:, keep) .* sqrt(d(keep))';
end
