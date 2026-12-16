function [dG, inh, fb, wL] = tr2_identity(B, c00, C0, c01, C1, Qws, n, o)
%TR2_IDENTITY Exact identity for the change of the goal o' c^n between two onset fields (no linearisation).
%   Along the reference trajectory (c00, C0) the fluxes q0^k are fixed and the transport step is affine in c,
%   R(c; q0^k, cold) = Jc^k c - S^k cold - b^k. With the ledger multipliers of the reference trajectory,
%   (Jc^n)' lam^n = o, (Jc^k)' lam^k = S^(k+1) lam^(k+1), wL = S^1 lam^1, a second trajectory (c01, C1) obeys
%       o' (c1^n - c0^n) = wL' (c01 - c00) + sum_k (lam^k)' d^k,    d^k = R(c1^k; q0^k, c1^(k-1)).
%   inh: the first term, the inheritance carried along the paths of the reference trajectory.
%   fb:  the second term. The second trajectory satisfies its own step, so d^k is the salt of the second
%        trajectory moved by the difference of the two flux fields: what the changed paths carry.
%   dG = inh + fb equals the true change to rounding, whatever the size of c01 - c00.
if nargin < 8, o = B.o; end
op = B.op; cL = o(:); fb = 0;
for k = n:-1:1
    if k == 1, cold0 = c00; cold1 = c01; else, cold0 = C0(:, k - 1); cold1 = C1(:, k - 1); end
    [~, q0] = vdt_flux(op, C0(:, k), Qws(k));
    [~, Jc] = vdt_res(B.s, op, C0(:, k), q0, cold0, B.dts(k), Qws(k));
    lam = Jc' \ cL;
    fb = fb + lam' * vdt_res(B.s, op, C1(:, k), q0, cold1, B.dts(k), Qws(k));
    cL = (op.store / B.dts(k)) .* lam;
end
wL = cL; inh = wL' * (c01 - c00); dG = inh + fb;
end
