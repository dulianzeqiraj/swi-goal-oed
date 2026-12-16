function [wV, wL] = tr2_lever(B, c0, C, Qws, n, o)
%TR2_LEVER The two footprints of the goal o' c^n on the onset field c0, along the trajectory (c0, C).
%   wV, the lever: exact gradient d(o' c^n)/d c0 of the coupled variable-density model. One backward sweep with
%       the transposed Jacobian of the coupled step, K^k = [Jc + Cq E, Cq B; -G, Af] (the matrix that Newton's
%       method of vdt_step factorises):  (K^k)' [lam^k; mu^k] = [S^(k+1) lam^(k+1); 0],  wV = S^1 lam^1.
%   wL, the ledger (DEFTERI-GO): the same sweep with the fluxes frozen, (Jc^k)' lam^k = S^(k+1) lam^(k+1). It is
%       the exact provenance of the salt of the sample (wL >= 0, G = wL' c0 + inflows) but not its derivative: a
%       change of c0 also changes the density, the flow and hence the paths.
%   B: base (tr_base); Qws: pumping per step (zeros for the natural trajectory); n: step of the goal; o: weights
%   (default: the wells). o may hold several goals as columns (N x k); wV and wL then have one column per goal.
if nargin < 6, o = B.o; end
if isvector(o), o = o(:); end
N = B.op.N; op = B.op; cV = o; cL = o; Z = zeros(N, size(o, 2));
for k = n:-1:1
    if k == 1, cold = c0; else, cold = C(:, k - 1); end
    [~, q] = vdt_flux(op, C(:, k), Qws(k));
    [~, Jc, Cq] = vdt_res(B.s, op, C(:, k), q, cold, B.dts(k), Qws(k));
    St = op.store / B.dts(k);
    z = [Jc + Cq * op.E, Cq * op.B; -op.G, op.Af]' \ [cV; Z];
    cV = St .* z(1:N, :);
    if nargout > 1, cL = St .* (Jc' \ cL); end
end
wV = cV; wL = cL;
end
