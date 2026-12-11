function X = yg_stein(A, Q, B)
%YG_STEIN  Solution of the Stein (discrete Lyapunov) equation X = A X B' + Q, by default B = A, for stable
%   A and B: X = sum_k A^k Q (B')^k, summed by squaring (Smith, 1968): after j steps 2^j terms.
    if nargin < 3, B = A; end
    X = Q; Ak = A; Bk = B;
    for it = 1:60
        X = X + Ak * X * Bk';
        Ak = Ak * Ak; Bk = Bk * Bk;
        if max(norm(Ak, 1), norm(Bk, 1)) < 1e-17, break; end
        if ~all(isfinite(Ak(:))) || max(norm(Ak, 1), norm(Bk, 1)) > 1e100
            error('yg_stein: the matrices are not stable');
        end
    end
    if max(norm(Ak, 1), norm(Bk, 1)) >= 1e-12
        error('yg_stein: no convergence (spectral radius %.6f)', max(abs([eig(A); eig(B)])));
    end
end
