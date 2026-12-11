function L = mg_factor(C)
%MG_FACTOR  A factor L with L*L' = C of a symmetric positive semidefinite matrix (eigenvalues below zero
%from round-off are set to zero; zero columns are dropped). The sign of every eigenvector is fixed so that
%its entry of largest magnitude is positive: LAPACK may return either sign, depending on the BLAS and its
%number of threads, and the twins drawn as L*randn would then differ from one computer to another.
    C = 0.5 * (C + C');
    [V, D] = eig(C); d = diag(D);
    keep = d > max(d) * 1e-14;
    V = V(:, keep);
    [~, imax] = max(abs(V), [], 1);
    s = sign(V(sub2ind(size(V), imax, 1:size(V, 2)))); s(s == 0) = 1;
    L = (V .* s) .* sqrt(d(keep))';
end
