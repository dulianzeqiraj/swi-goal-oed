function c = yg_bvnup(z, rho)
%YG_BVNUP  c = P(X > z, Y > z) - P(X > z)^2 for a standard bivariate normal pair with correlation rho
%   (vector), by Plackett's identity d/drho P = phi_2(z, z; rho) and the substitution rho = sin(t):
%       c = (1 / 2pi) int_0^{asin rho} exp(-z^2 / (1 + sin t)) dt   (smooth integrand; Gauss-Legendre).
    persistent xg wg
    if isempty(xg)
        n = 40; i = (1:n - 1)'; b = i ./ sqrt(4 * i .^ 2 - 1);
        [V, D] = eig(diag(b, 1) + diag(b, -1)); xg = diag(D); wg = 2 * V(1, :)' .^ 2;
    end
    c = zeros(size(rho));
    for k = 1:numel(rho)
        a = asin(max(min(rho(k), 1), -1));
        t = a / 2 * (xg + 1);
        c(k) = a / 2 * sum(wg .* exp(-z ^ 2 ./ (1 + sin(t)))) / (2 * pi);
    end
end
