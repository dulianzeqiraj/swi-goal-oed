function [a, M, w, it, hist, ok] = tr_newton(B, e, target, a0, tol)
%TR_NEWTON Relic amplitude a that gives the sample (|G - target| <= tol). The first step uses the footprint
%   derivative dG/da = w' ((1 - cn) e) (one backward sweep, no extra forward run); later steps use the secant of the
%   last two runs, which also carries the density feedback that the frozen-flux footprint leaves out.
%   hist rows: [a, G, footprint dG/da, secant dG/da]. ok = false when no a in [0, 1] gives the sample.
a = a0; hist = zeros(0, 4); ok = true;
for it = 1:10
    M = tr_march(B, tr_relic(B, a, e));
    w = tr_footprint(B, M);
    d = w' * ((1 - B.cn) .* e);
    sl = d; sec = NaN;
    if it > 1 && abs(a - hist(end, 1)) > 1e-12
        sec = (M.G - hist(end, 2)) / (a - hist(end, 1)); sl = sec;
    end
    hist(end + 1, :) = [a, M.G, d, sec]; %#ok<AGROW>
    r = M.G - target;
    if abs(r) <= tol, return; end
    an = a - r / sl;
    if (an > 1 && a >= 1) || (an < 0 && a <= 0), ok = abs(r) <= 10 * tol; return; end
    a = min(max(an, 0), 1);
end
ok = abs(r) <= 10 * tol;
end
