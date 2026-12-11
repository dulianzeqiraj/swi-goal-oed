function [b, a] = vt_arx_of(F, Gc, Hc, Dc)
%VT_ARX_OF  Exact window (ARX) form of a linear rule of order n: with d(z) = det(zI - F) = z^n + d_1 z^{n-1}
%   + ... + d_n and Markov parameters h_0 = Dc, h_j = Hc F^{j-1} Gc, Cayley-Hamilton gives
%       q_t = -sum_{k=1}^n d_k q_{t-k} + sum_{k=0}^n b_k y_{t-k},  b_k = sum_{j=0}^k d_{k-j} h_j  (d_0 = 1):
%   n past rates and n + 1 observations reproduce the rule exactly (for Dc = 0, n observations suffice).
    n = size(F, 1); ny = size(Gc, 2);
    dpol = real(poly(F));                         % [1 d_1 ... d_n]
    h = zeros(n + 1, ny); h(1, :) = Dc; Fk = eye(n);
    for j = 1:n, h(j + 1, :) = Hc * Fk * Gc; Fk = F * Fk; end
    b = zeros(1, ny * (n + 1));
    for k = 0:n
        bk = zeros(1, ny);
        for j = 0:k, bk = bk + dpol(k - j + 1) * h(j + 1, :); end
        b(ny * k + (1:ny)) = bk;
    end
    a = -dpol(2:end);
end
