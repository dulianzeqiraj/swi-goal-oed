function [x, J, info] = vt_bfgs(fun, x0, o)
%VT_BFGS  Minimise fun (returning [J, g], J = Inf outside the domain) by plain gradient descent
%   (o.method = 'gd', Armijo backtracking with an adaptive first step: the policy gradient method) or by
%   BFGS (o.method = 'bfgs'). Records the trajectory of J and |g| in info.
    if nargin < 3, o = struct(); end
    method = gf(o, 'method', 'bfgs'); maxit = gf(o, 'maxit', 2000); gtol = gf(o, 'gtol', 1e-10);
    ftol = gf(o, 'ftol', 1e-15);
    x = x0(:); [J, g] = fun(x); n = numel(x);
    if ~isfinite(J), error('vt_bfgs: start outside the domain'); end
    Hi = eye(n); t0 = 1 / max(norm(g), 1e-12); stall = 0;
    info.J = J; info.gn = norm(g); info.it = 0; info.nf = 1; info.flag = 'maxit';
    for it = 1:maxit
        if strcmp(method, 'gd'), d = -g; t = t0; else, d = -Hi * g; t = 1;
            if g' * d >= 0, Hi = eye(n); d = -g; t = t0; end
        end
        acc = false;
        for ls = 1:60
            xn = x + t * d; [Jn, gn] = fun(xn); info.nf = info.nf + 1;
            if isfinite(Jn) && Jn <= J + 1e-4 * t * (g' * d), acc = true; break; end
            t = t / 2;
        end
        if ~acc, info.flag = 'linesearch'; break; end
        s = xn - x; yv = gn - g; dJ = J - Jn;
        x = xn; J = Jn; g = gn;
        if strcmp(method, 'gd'), t0 = 2 * t;
        elseif s' * yv > 1e-14 * norm(s) * norm(yv)
            rho = 1 / (s' * yv);
            if it == 1, Hi = (s' * yv) / (yv' * yv) * eye(n); end
            Hi = (eye(n) - rho * s * yv') * Hi * (eye(n) - rho * yv * s') + rho * (s * s');
        end
        info.J(end + 1) = J; info.gn(end + 1) = norm(g); info.it = it;
        if norm(g) < gtol, info.flag = 'gtol'; break; end
        if dJ <= ftol * max(1, abs(J)), stall = stall + 1; else, stall = 0; end
        if stall >= 20, info.flag = 'ftol'; break; end
    end
end

function v = gf(o, f, d)
    if isfield(o, f), v = o.(f); else, v = d; end
end
