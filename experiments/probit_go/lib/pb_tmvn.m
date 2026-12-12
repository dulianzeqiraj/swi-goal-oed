function T = pb_tmvn(mu, Sig, lo, hi, opt)
%PB_TMVN  Probability of a box under a multivariate normal law, and the mean and covariance of the law
%truncated to the box, by the separation of variables of Genz (1992) with randomised quasi-Monte Carlo.
%
%   T = PB_TMVN(mu, Sig, lo, hi, opt) for V ~ N(mu, Sig) (q-by-1, q-by-q) and the box lo <= V <= hi
%   (entries may be -Inf or Inf). Options: opt.n points of a Richtmyer lattice per replicate (default
%   4096), opt.rep random shifts (default 16), opt.moments (default true), opt.keep (default false: keep
%   the points and their weights for later use).
%   The variables are ordered as in Genz and Bretz (2009, Sect. 4.1.3): at each step the variable with the
%   smallest conditional probability of its interval comes first. For every point w of the unit cube the
%   factor L (L*L' = Sig in that order) gives
%       y_i = Phi^{-1}( Phi(alpha_i) + w_i (Phi(beta_i) - Phi(alpha_i)) ),
%       alpha_i = (lo_i - mu_i - L(i,1:i-1) y) / L(i,i),  beta_i likewise with hi_i,
%   and the weight f(w) = prod_i (Phi(beta_i) - Phi(alpha_i)); the mean of f over the cube is the
%   probability of the box, and V = mu + L y weighted by f is a draw of the truncated law (the importance
%   sampler of Geweke, Hajivassiliou and Keane). Differences of Phi are taken on the side of the smaller
%   tail and the weights are summed on the log scale, so that boxes of small probability do not underflow.
%   Fields: logp (log of the probability), p, se (standard error of p over the replicates), rse (relative
%   standard error), mean, cov (moments of the truncated law), se_mean (standard error of the mean), and,
%   with opt.keep, V (points, q-by-N in the original order) and wt (normalised weights, 1-by-N).

    if nargin < 5, opt = struct(); end
    if ~isfield(opt, 'n'), opt.n = 4096; end
    if ~isfield(opt, 'rep'), opt.rep = 16; end
    if ~isfield(opt, 'moments'), opt.moments = true; end
    if ~isfield(opt, 'keep'), opt.keep = false; end
    mu = mu(:); lo = lo(:); hi = hi(:); q = numel(mu);
    T = struct();
    if q == 0
        T.logp = 0; T.p = 1; T.se = 0; T.rse = 0; T.mean = zeros(0, 1); T.cov = zeros(0); T.se_mean = zeros(0, 1);
        if opt.keep, T.V = zeros(0, 1); T.wt = 1; end
        return
    end
    Sig = 0.5 * (Sig + Sig');
    a = lo - mu; b = hi - mu;
    if q == 1 && ~opt.keep                                 % closed form (Corollary 1)
        s = sqrt(Sig); al = a / s; be = b / s;
        d = pdiff(al, be);
        pa = npdf0(al); pb = npdf0(be);
        la = al * pa; lb = be * pb;
        if ~isfinite(al), la = 0; end
        if ~isfinite(be), lb = 0; end
        T.logp = log(d); T.p = d; T.se = 0; T.rse = 0;
        r = (pa - pb) / d;
        T.mean = mu + s * r;
        T.cov = Sig * (1 + (la - lb) / d - r^2);
        T.se_mean = 0;
        return
    end
    % --------------------------------------------------------------- ordering and factor (Genz and Bretz)
    perm = 1:q; L = zeros(q); yb = zeros(q, 1); C = Sig;
    for i = 1:q
        s = L(i:q, 1:i-1) * yb(1:i-1, 1);
        den = sqrt(max(diag(C(i:q, i:q)) - sum(L(i:q, 1:i-1).^2, 2), 0));
        pr = inf(q - i + 1, 1);
        ok = den > 0;
        pr(ok) = pdiff((a(i-1+find(ok)) - s(ok)) ./ den(ok), (b(i-1+find(ok)) - s(ok)) ./ den(ok));
        [~, j] = min(pr); j = j + i - 1;
        if j ~= i
            sw = [i j]; nw = [j i];
            a(sw) = a(nw); b(sw) = b(nw); perm(sw) = perm(nw);
            C(sw, :) = C(nw, :); C(:, sw) = C(:, nw);
            L(sw, :) = L(nw, :);
        end
        dii = C(i, i) - sum(L(i, 1:i-1).^2);
        if dii <= 1e-14 * C(i, i)
            error('pb_tmvn: the covariance is singular in the direction of variable %d', perm(i));
        end
        L(i, i) = sqrt(dii);
        L(i+1:q, i) = (C(i+1:q, i) - L(i+1:q, 1:i-1) * L(i, 1:i-1)') / L(i, i);
        al = (a(i) - L(i, 1:i-1) * yb(1:i-1, 1)) / L(i, i); be = (b(i) - L(i, 1:i-1) * yb(1:i-1, 1)) / L(i, i);
        yb(i) = tmean(al, be);
    end
    % ------------------------------------------------------------------------ randomised lattice rule
    pr = primes(max(30, 12 * q)); pr = pr(1:q);
    z = sqrt(pr(:));
    k = (1:opt.n);
    base = mod(z * k, 1);                                  % q-by-n Richtmyer lattice
    lp = zeros(opt.rep, 1);
    Vall = []; lwall = [];
    mrep = zeros(q, opt.rep);
    for r = 1:opt.rep
        W = mod(base + rand(q, 1), 1);
        W = abs(2 * W - 1);                                % baker's (tent) transform
        [Y, lw] = sov(L, a, b, W);
        mx = max(lw);
        lp(r) = mx + log(mean(exp(lw - mx)));
        if opt.moments || opt.keep
            V = L * Y;                                     % centred, permuted order
            wr = exp(lw - mx); wr = wr / sum(wr);
            mrep(:, r) = V * wr';
            Vall = [Vall, V]; lwall = [lwall, lw];         %#ok<AGROW>
        end
    end
    mx = max(lp);
    pr = exp(lp - mx);
    T.logp = mx + log(mean(pr));
    T.p = exp(T.logp);
    T.se = exp(mx) * std(pr) / sqrt(opt.rep);
    T.rse = std(pr) / mean(pr) / sqrt(opt.rep);
    ip = zeros(1, q); ip(perm) = 1:q;
    if opt.moments || opt.keep
        mx = max(lwall); wt = exp(lwall - mx); wt = wt / sum(wt);
        V = Vall(ip, :);
        m = V * wt';
        D = V - m;
        T.mean = mu + m;
        T.cov = (D .* wt) * D'; T.cov = 0.5 * (T.cov + T.cov');
        T.se_mean = std(mrep(ip, :), 0, 2) / sqrt(opt.rep);
        if opt.keep, T.V = mu + V; T.wt = wt; end
    end
end

function [Y, lw] = sov(L, a, b, W)
% One pass of the separation of variables over the columns of W (q-by-n).
    [q, n] = size(W);
    Y = zeros(q, n); lw = zeros(1, n);
    for i = 1:q
        s = L(i, 1:i-1) * Y(1:i-1, :);
        al = (a(i) - s) / L(i, i); be = (b(i) - s) / L(i, i);
        [Y(i, :), lpi] = tsample(al, be, W(i, :));
        lw = lw + lpi;
    end
end

function [y, lp] = tsample(al, be, w)
% y = Phi^{-1}(Phi(al) + w (Phi(be) - Phi(al))) and lp = log(Phi(be) - Phi(al)), on the side of the smaller
% tail: for al > 0 the upper tails Phi(-al) and Phi(-be) are used.
    up = al > 0;
    y = zeros(size(w)); lp = zeros(size(w));
    if any(~up)
        A = mg_ncdf(al(~up)); B = mg_ncdf(be(~up)); d = B - A;
        p = A + w(~up) .* d;
        p = min(max(p, realmin), 1 - eps / 2);
        y(~up) = mg_ninv(p); lp(~up) = log(max(d, realmin));
    end
    if any(up)
        A = mg_ncdf(-al(up)); B = mg_ncdf(-be(up)); d = A - B;
        p = A - w(up) .* d;
        p = min(max(p, realmin), 1 - eps / 2);
        y(up) = -mg_ninv(p); lp(up) = log(max(d, realmin));
    end
    y = min(max(y, al), be);
end

function d = pdiff(al, be)
% Phi(be) - Phi(al) on the side of the smaller tail.
    d = zeros(size(al));
    up = al > 0;
    d(~up) = mg_ncdf(be(~up)) - mg_ncdf(al(~up));
    d(up) = mg_ncdf(-al(up)) - mg_ncdf(-be(up));
end

function m = tmean(al, be)
% Mean of the standard normal law truncated to (al, be).
    d = pdiff(al, be);
    pa = exp(-0.5 * al^2) / sqrt(2 * pi); pb = exp(-0.5 * be^2) / sqrt(2 * pi);
    if ~isfinite(al), pa = 0; end
    if ~isfinite(be), pb = 0; end
    if d > 1e-300
        m = (pa - pb) / d;
    elseif isfinite(al) && isfinite(be)
        m = 0.5 * (al + be);
    elseif isfinite(al)
        m = al;
    else
        m = be;
    end
end

function p = npdf0(x)
    p = exp(-0.5 * x.^2) / sqrt(2 * pi);
    p(~isfinite(x)) = 0;
end
