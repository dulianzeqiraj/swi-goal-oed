function u = pb_tinv(f, scr, w, fc)
%PB_TINV  The screen transform T: the depth u of the centre of the mixing zone at which the sample of
%geometry scr has the seawater fraction f, i.e. the inverse of the strictly decreasing map u -> f(u) of
%PB_FBAR (Theorem 2).
%
%   u = PB_TINV(f, scr, w) for an array f in (0, 1); u = PB_TINV(f, scr, w, fc) with fc = 1 - f given
%   separately keeps the precision of fractions close to one. For a point sample u = z - w Phi^{-1}(f) and
%   for Gaussian inflow weights u = z - sqrt(w^2 + sq^2) Phi^{-1}(f); for a screen the equation
%   Phi^{-1}(f(u)) = Phi^{-1}(f) is solved by Newton's method on the probit scale inside a bracket that is
%   kept by bisection, to a relative tolerance of 1e-13. f = 0 gives +Inf and f = 1 gives -Inf.

    if nargin < 4, fc = 1 - f; end
    qs = probit(f, fc);
    switch scr.kind
        case 'point'
            u = scr.z - w * qs; return
        case 'gauss'
            u = scr.z - sqrt(w^2 + scr.sq^2) * qs; return
    end
    l = scr.z2 - scr.z1; zc = 0.5 * (scr.z1 + scr.z2); we = sqrt(w^2 + l^2 / 12);
    u = zc - we * qs;
    fin = isfinite(qs);
    u(~fin & qs > 0) = -Inf; u(~fin & qs < 0) = Inf;
    if ~any(fin(:)), return; end
    U = u(fin); Q = qs(fin);
    % bracket: q(u) decreases with u; lo has q >= Q, hi has q <= Q
    lo = U - 1; hi = U + 1;
    for it = 1:200
        bad = qof(lo, scr, w) < Q; if ~any(bad), break; end
        lo(bad) = lo(bad) - 2^it * we;
    end
    for it = 1:200
        bad = qof(hi, scr, w) > Q; if ~any(bad), break; end
        hi(bad) = hi(bad) + 2^it * we;
    end
    U = min(max(U, lo), hi);
    for it = 1:300
        [qq, dq] = qof(U, scr, w);
        r = qq - Q;
        lo(r > 0) = U(r > 0); hi(r < 0) = U(r < 0);
        Un = U - r ./ dq;
        out = ~(Un > lo & Un < hi) | ~isfinite(Un);
        Un(out) = 0.5 * (lo(out) + hi(out));
        done = (abs(Un - U) <= 1e-13 * (1 + abs(U)) & abs(r) <= 1e-11 * (1 + abs(Q))) | (hi - lo) <= 1e-13 * (1 + abs(U));
        U = Un;
        if all(done), break; end
    end
    u(fin) = U;
end

function q = probit(f, fc)
% Phi^{-1}(f) on the side of the smaller tail; fractions below realmin (denormal) count as 0 or 1.
    q = zeros(size(f));
    lw = f <= 0.5;
    q(lw) = mg_ninv(f(lw));
    q(~lw) = -mg_ninv(fc(~lw));
    q(f < realmin) = -Inf; q(fc < realmin) = Inf;
end

function [q, dq] = qof(u, scr, w)
% q(u) = Phi^{-1}(f(u)) and its derivative f'(u)/phi(q).
    [f, fc, df] = pb_fbar(u, scr, w);
    q = probit(f, fc);
    dq = df ./ (exp(-0.5 * q.^2) / sqrt(2 * pi));
end
