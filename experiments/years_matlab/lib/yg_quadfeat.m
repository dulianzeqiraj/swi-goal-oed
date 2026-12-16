function [Phi, A] = yg_quadfeat(U)
%YG_QUADFEAT  Quadratic monomials of the columns of U (d x m): rows u_i u_j, i <= j, then a row of ones.
%   A{k} is the symmetric matrix with u' A{k} u = k-th monomial (empty for the constant).
    [d, m] = size(U); nf = d * (d + 1) / 2;
    Phi = ones(nf + 1, m); A = cell(1, nf + 1); k = 0;
    for i = 1:d
        for j = i:d
            k = k + 1; Phi(k, :) = U(i, :) .* U(j, :);
            Ak = zeros(d); if i == j, Ak(i, i) = 1; else, Ak(i, j) = 0.5; Ak(j, i) = 0.5; end
            A{k} = Ak;
        end
    end
    A{nf + 1} = [];
end
