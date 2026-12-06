function [x, fval, ok] = tr2_lp(c, Aeq, beq, A, b, lb, ub)
%TR2_LP Linear programme  min c' x  subject to  Aeq x = beq,  A x <= b,  lb <= x <= ub  (A, b may be empty).
%   GNU Octave: glpk (simplex). MATLAB: linprog (Optimization Toolbox). ok = false when no optimum was found.
c = c(:); n = numel(c);
if isempty(A), A = zeros(0, n); b = zeros(0, 1); end
if isempty(Aeq), Aeq = zeros(0, n); beq = zeros(0, 1); end
if exist('OCTAVE_VERSION', 'builtin') ~= 0
    ct = [repmat('S', 1, size(Aeq, 1)), repmat('U', 1, size(A, 1))];
    par.msglev = 0; par.presol = 1;
    [x, fval, err, extra] = glpk(c, [Aeq; A], [beq(:); b(:)], lb(:), ub(:), ct, repmat('C', 1, n), 1, par);
    ok = err == 0 && extra.status == 5;
else
    [x, fval, flag] = linprog(c, A, b, Aeq, beq, lb, ub, optimoptions('linprog', 'Display', 'off'));
    ok = flag == 1;
end
if ~ok, x = NaN(n, 1); fval = NaN; end
end
