function [W, tauf, sdf] = pb_window(scr, w, s, kappa, err)
%PB_WINDOW  The window of Proposition 1: the seawater fractions of a sample for which the error of the
%analysis and of the end-members, carried through the screen transform, has a standard deviation of at
%most kappa * s.
%
%   [W, tauf, sdf] = PB_WINDOW(scr, w, s, kappa, err) for the sampling geometry scr (PB_FBAR), the width w,
%   the roughness s of the interface and the error model err (fields Cf, Cs: end-members [mg/L]; sdCf, sdCs:
%   their standard deviations; rel, abs: relative and absolute standard deviations of the analysis). To
%   first order the measured fraction f_o = (C_o - Cf)/(Cs - Cf) has the error
%       sd_f(f) = || [rel (Cf + f dC); abs; sdCf (1 - f); sdCs f] || / dC,   dC = Cs - Cf,
%   the norm of an affine function of f (convex), and the transformed value T(f_o) has the error
%       tau(f) = sd_f(f) / J(f),   J(f) = |f'(T(f))|,
%   where J is concave because -f' is log-concave (Lemma 2). The window W = [f_lo, f_hi] = {f : tau(f) <=
%   kappa s} is therefore an interval; it is found by golden-section search for the minimum of tau on the
%   probit scale and by bisection on each side. W is empty ([NaN NaN]) when the minimum exceeds kappa s.
%   Also returned: the function handles tauf(f) and sdf(f). W.f = [f_lo f_hi], W.u = [T(f_hi) T(f_lo)]
%   (the window of the latent depth u), W.taumin.

    dC = err.Cs - err.Cf;
    sdf = @(f) sqrt((err.rel * (err.Cf + f * dC)).^2 + err.abs^2 + (err.sdCf * (1 - f)).^2 + (err.sdCs * f).^2) / dC;
    tauf = @(f) sdf(f) ./ Jf(f, scr, w);
    lim = kappa * s;
    g = @(q) tauf(mg_ncdf(q));                          % on the probit scale
    a = -12; b = 12; r = (sqrt(5) - 1) / 2;
    c = b - r * (b - a); d = a + r * (b - a); gc = g(c); gd = g(d);
    for it = 1:200
        if gc < gd, b = d; d = c; gd = gc; c = b - r * (b - a); gc = g(c);
        else, a = c; c = d; gc = gd; d = a + r * (b - a); gd = g(d); end
        if b - a < 1e-12, break; end
    end
    qm = 0.5 * (a + b); W.taumin = g(qm); W.fmin = mg_ncdf(qm);
    if W.taumin > lim
        W.f = [NaN NaN]; W.u = [NaN NaN]; W.q = [NaN NaN]; return
    end
    qlo = bisect(@(q) g(q) - lim, -12, qm);
    qhi = bisect(@(q) lim - g(q), qm, 12);
    W.q = [qlo qhi];
    W.f = mg_ncdf(W.q);
    W.u = [pb_tinv(W.f(2), scr, w, mg_ncdf(-qhi)), pb_tinv(W.f(1), scr, w, mg_ncdf(-qlo))];
end

function J = Jf(f, scr, w)
% |f'(T(f))|: the slope of the fraction against the depth of the interface, at the depth that gives f.
    u = pb_tinv(f, scr, w);
    [~, ~, df] = pb_fbar(u, scr, w);
    J = abs(df);
end

function x = bisect(h, a, b)
% Root of h on [a, b] with h(a) >= 0 >= h(b) (h decreasing) or h(a) <= 0 <= h(b); returns an end if no
% sign change.
    ha = h(a); hb = h(b);
    if sign(ha) == sign(hb), if abs(ha) < abs(hb), x = a; else, x = b; end, return, end
    for it = 1:200
        x = 0.5 * (a + b); hx = h(x);
        if sign(hx) == sign(ha), a = x; ha = hx; else, b = x; end
        if b - a < 1e-13, break; end
    end
    x = 0.5 * (a + b);
end
