function psi = pb_psi(edges, exact)
%PB_PSI  The information fraction of a reporting scheme (Theorem 3): psi = E[(E[Z | report])^2] for a
%standard normal Z whose real line is cut into cells at the edges, each cell reported either with the value
%of Z (exact = true) or only as the cell (exact = false).
%
%   psi = PB_PSI(edges, exact) with edges = [-Inf, e_1, ..., e_{K-1}, Inf] (increasing; standardised by
%   the predictive mean and standard deviation of the latent value) and exact a logical K-vector:
%       psi = sum_{exact cells} [Phi(b) - Phi(a) + a phi(a) - b phi(b)]
%           + sum_{coarse cells} (phi(a) - phi(b))^2 / (Phi(b) - Phi(a)).
%   Examples: a full reading, psi = 1; a binary switch at a, psi = phi(a)^2 / (Phi(a) Phi(-a)) <= 2/pi;
%   a reading inside a window (a, b) and censored outside it, edges [-Inf a b Inf], exact [0 1 0].
%   The edges may be a matrix with one scheme per row (same number of cells).

    if isvector(edges), edges = edges(:)'; end
    K = size(edges, 2) - 1;
    exact = logical(exact(:)');
    psi = zeros(size(edges, 1), 1);
    for k = 1:K
        a = edges(:, k); b = edges(:, k + 1);
        pa = npdf(a); pb = npdf(b);
        if exact(k)
            ta = a .* pa; ta(~isfinite(a)) = 0;
            tb = b .* pb; tb(~isfinite(b)) = 0;
            psi = psi + pd(a, b) + ta - tb;
        else
            d = pd(a, b);
            c = (pa - pb).^2 ./ d; c(d <= 0) = 0;
            psi = psi + c;
        end
    end
end

function p = npdf(x)
    p = exp(-0.5 * x.^2) / sqrt(2 * pi); p(~isfinite(x)) = 0;
end

function d = pd(a, b)
    d = zeros(size(a)); up = a > 0;
    d(~up) = mg_ncdf(b(~up)) - mg_ncdf(a(~up));
    d(up) = mg_ncdf(-a(up)) - mg_ncdf(-b(up));
end
