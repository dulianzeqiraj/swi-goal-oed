function [X, K, W] = yg_dare(A, B, Q, R)
%YG_DARE  Stabilising solution of the discrete algebraic Riccati equation
%       X = A'XA - A'XB (R + B'XB)^{-1} B'XA + Q
%   by the structure-preserving doubling algorithm (Lin & Xu, 2006): with G = B R^{-1} B',
%       A_{k+1} = A_k (I + G_k H_k)^{-1} A_k,  G_{k+1} = G_k + A_k (I + G_k H_k)^{-1} G_k A_k',
%       H_{k+1} = H_k + A_k' (I + H_k G_k)^{-1} H_k A_k,   H_k -> X (quadratic convergence).
%   K = (R + B'XB)^{-1} B'XA, W = R + B'XB. The filter equation is the dual: yg_dare(A', C', Sw, V).
    n = size(A, 1); I = eye(n);
    Ak = A; Gk = B * (R \ B'); Hk = Q;
    for it = 1:80
        M1 = (I + Gk * Hk);
        AM = Ak / M1;                                  % A_k (I + G_k H_k)^{-1}
        Gn = Gk + AM * Gk * Ak';
        Hn = Hk + Ak' * ((I + Hk * Gk) \ (Hk * Ak));
        An = AM * Ak;
        dH = norm(Hn - Hk, 1) / max(norm(Hn, 1), realmin);
        Ak = An; Gk = (Gn + Gn') / 2; Hk = (Hn + Hn') / 2;
        if dH < 1e-15 && norm(Ak, 1) < 1e-12, break; end
    end
    X = Hk;
    W = R + B' * X * B;
    K = W \ (B' * X * A);
    res = norm(A' * X * A - A' * X * B * K + Q - X, 1) / max(norm(X, 1), 1);
    if ~(res < 1e-9) || any(abs(eig(A - B * K)) >= 1)
        error('yg_dare: no stabilising solution (residual %.2e)', res);
    end
end
