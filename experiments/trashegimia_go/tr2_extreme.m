function X = tr2_extreme(B, nS, target, sgn, x0, opt)
%TR2_EXTREME Relic field with an extreme caused share among all fields 0 <= x <= 1 on the low-permeability zone
%   that give the same sample at the same inflow (and, optionally, the same chloride records within a tolerance):
%   sgn = +1 for the largest caused share (smallest natural counterpart Gn), sgn = -1 for the smallest.
%   Sequential linear programming on the two levers. At the current field xk the pumped lever vP linearises the
%   sample and the natural lever vN its natural counterpart:
%       min sgn vN' x   s.t.   vP' (x - xk) = target - G(xk),   records,   max(0, xk - delta) <= x <= min(1, xk + delta).
%   Every step is followed by the two full runs and accepted when the merit sgn Gn + mu (|G - target| + record
%   violations) decreases; a rejected step shrinks the trust box delta (trust-region iteration; it ends when the
%   gain of an accepted step falls below opt.tolM or delta below 0.01). The first programme (full box, at the
%   starting field) is the first-order bound (xlp, GnLin). L1-minimal corrections then restore the sample to
%   opt.tolG and the records. The field returned is evaluated by a fresh pair of full runs: it is a member of the
%   identified set, so the caused share that it reaches is an inner bound of that set.
%   opt.rec: struct array with fields n (step), ob (observed sea water fraction), tol.
%   hist rows: [step, G, Gn, 1 - Gn / G, delta, accepted].
if nargin < 6, opt = struct(); end
nit = getd(opt, 'nit', 18); mu = getd(opt, 'mu', 2); tolG = getd(opt, 'tolG', 1e-7); tolM = getd(opt, 'tolM', 2e-6);
rec = getd(opt, 'rec', struct('n', {}, 'ob', {}, 'tol', {}));
m = numel(x0); nr = numel(rec);
s = levers(B, nS, forward(B, nS, x0(:), rec, true, target, sgn, mu), rec, true);
delta = 1; hist = [0, s.G, s.Gn, 1 - s.Gn / s.G, delta, 1]; X.xlp = s.x; X.GnLin = s.Gn;
for it = 1:nit
    [A, b] = recrows(s, rec, 1, 0);
    [xn, ~, ok] = tr2_lp(sgn * s.vN, s.vP', s.vP' * s.x + target - s.G, A, b, max(0, s.x - delta), min(1, s.x + delta));
    if ok
        if it == 1, X.xlp = xn; X.GnLin = s.Gn + s.vN' * (xn - s.x); end
        t = forward(B, nS, xn, rec, true, target, sgn, mu); acc = t.merit < s.merit - 1e-9;
        hist(end + 1, :) = [it, t.G, t.Gn, 1 - t.Gn / t.G, delta, acc]; %#ok<AGROW>
        if acc
            gain = s.merit - t.merit; s = levers(B, nS, t, rec, true);
            if gain < tolM, break; end
        else
            delta = 0.4 * delta;
        end
    else
        delta = 0.4 * delta;
    end
    if delta < 0.01, break; end
end
fx = 0;
for k = 1:8
    if abs(s.G - target) <= tolG && s.viol <= 0, break; end
    [A, b] = recrows(s, rec, 0.95, m);
    A = [eye(m), -eye(m); -eye(m), -eye(m); A]; b = [s.x; -s.x; b];           % |x - xk| <= t
    [y, ~, ok] = tr2_lp([zeros(m, 1); ones(m, 1)], [s.vP', zeros(1, m)], s.vP' * s.x + target - s.G, A, b, zeros(2 * m, 1), ones(2 * m, 1));
    if ~ok, break; end
    s = levers(B, nS, forward(B, nS, min(max(y(1:m), 0), 1), rec, false, target, sgn, mu), rec, false); fx = k;
end
F = tr2_field(B, s.x, nS, true);
X.x = s.x; X.G = F.G; X.Gn = F.Gn; X.kappa = F.kappa; X.well = F.well; X.wellN = F.wellN; X.hist = hist; X.fx = fx;
X.ok = abs(F.G - target) <= tolG; X.recviol = zeros(1, 0);
for r = 1:nr, X.recviol(r) = abs(F.well(rec(r).n) - rec(r).ob) - rec(r).tol; end
end

function s = forward(B, nS, x, rec, nat, target, sgn, mu)
%FORWARD Full runs from the field x: pumped (and natural), records, violation and merit.
F = tr2_field(B, x, nS, nat); s = struct('x', x, 'F', F, 'G', F.G, 'cr', zeros(1, numel(rec)));
for r = 1:numel(rec), s.cr(r) = F.well(rec(r).n); end
s.viol = max([0, abs(s.cr - [rec.ob]) - [rec.tol]]);
if nat, s.Gn = F.Gn; s.merit = sgn * F.Gn + mu * (abs(F.G - target) + sum(max(0, abs(s.cr - [rec.ob]) - [rec.tol]))); end
end

function s = levers(B, nS, s, rec, nat)
%LEVERS Levers of the sample, of the records and (nat) of the natural counterpart at the field of s.
idx = find(B.low); g = 1 - B.cn(idx);
w = tr2_lever(B, s.F.c0, s.F.C, B.Qws, nS); s.vP = g .* w(idx); s.VR = zeros(numel(idx), numel(rec));
for r = 1:numel(rec), w = tr2_lever(B, s.F.c0, s.F.C, B.Qws, rec(r).n); s.VR(:, r) = g .* w(idx); end
if nat, w = tr2_lever(B, s.F.c0, s.F.CN, zeros(1, nS), nS); s.vN = g .* w(idx); end
end

function [A, b] = recrows(s, rec, f, pad)
%RECROWS Rows A x <= b that keep every record within f times its tolerance (pad: zero columns appended).
m = numel(s.x); A = zeros(0, m + pad); b = zeros(0, 1);
for r = 1:numel(rec)
    v = s.VR(:, r)';
    A = [A; v, zeros(1, pad); -v, zeros(1, pad)]; %#ok<AGROW>
    b = [b; rec(r).ob + f * rec(r).tol - s.cr(r) + v * s.x; -(rec(r).ob - f * rec(r).tol) + s.cr(r) - v * s.x]; %#ok<AGROW>
end
end

function v = getd(s, f, d)
if isfield(s, f), v = s.(f); else, v = d; end
end
