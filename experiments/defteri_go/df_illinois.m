function [x, it] = df_illinois(f, a, b, tol)
%DF_ILLINOIS Root of f in [a, b] by the Illinois variant of regula falsi.
fa = f(a); fb = f(b); side = 0;
if sign(fa) == sign(fb), error('df:bracket', 'no sign change: f(a) %.3g f(b) %.3g', fa, fb); end
for it = 1:40
    x = (a * fb - b * fa) / (fb - fa); fx = f(x);
    if abs(fx) < tol, return; end
    if sign(fx) == sign(fb)
        b = x; fb = fx; if side == -1, fa = fa / 2; end; side = -1;
    else
        a = x; fa = fx; if side == 1, fb = fb / 2; end; side = 1;
    end
end
end
