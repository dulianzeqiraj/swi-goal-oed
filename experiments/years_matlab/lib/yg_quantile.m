function q = yg_quantile(x, p)
%YG_QUANTILE  Quantiles by the midpoint rule, without a toolbox: the sorted values are the quantiles of the
%   levels (k - 0.5)/n, k = 1..n, with linear interpolation between them and the extreme values beyond them.
%   This is the default rule of quantile in MATLAB (Statistics and Machine Learning Toolbox) and in GNU
%   Octave. A vector gives a row of length numel(p); a matrix gives one column of quantiles per column of x.
%   Infinite values are allowed: a level that falls between a finite and an infinite value gives Inf.
    p = p(:)';
    isv = isvector(x);
    if isv, x = x(:); end
    xs = sort(x, 1);
    n = size(xs, 1);
    q = zeros(numel(p), size(xs, 2));
    for j = 1:size(xs, 2)
        for i = 1:numel(p)
            h = n * p(i) + 0.5;                          % position of the level among the sorted values
            if h <= 1
                q(i, j) = xs(1, j);
            elseif h >= n
                q(i, j) = xs(n, j);
            else
                lo = floor(h); w = h - lo; a = xs(lo, j); b = xs(lo + 1, j);
                if w == 0 || a == b, q(i, j) = a; else, q(i, j) = a + w * (b - a); end
            end
        end
    end
    if isv, q = q(:)'; end
end
