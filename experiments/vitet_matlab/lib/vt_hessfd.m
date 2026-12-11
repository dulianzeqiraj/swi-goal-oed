function H = vt_hessfd(f, x0, h)
%VT_HESSFD  Central finite-difference Hessian of f at x0 with steps h (check of the exact formulas).
    n = numel(x0); H = zeros(n); f0 = f(x0);
    for i = 1:n
        ei = zeros(n, 1); ei(i) = h(i);
        H(i, i) = (f(x0 + ei) - 2 * f0 + f(x0 - ei)) / h(i) ^ 2;
        for j = i + 1:n
            ej = zeros(n, 1); ej(j) = h(j);
            H(i, j) = (f(x0 + ei + ej) - f(x0 + ei - ej) - f(x0 - ei + ej) + f(x0 - ei - ej)) / (4 * h(i) * h(j));
            H(j, i) = H(i, j);
        end
    end
end
