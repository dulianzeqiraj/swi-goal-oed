function L = df_ledger(s, op, c0, C, dts, Qws, o, nT)
%DF_LEDGER DEFTERI-GO: exact provenance ledgers of the salt and of the water of a sample, from one backward sweep.
%   Along the realized trajectory (c0, C) of the coupled variable-density model, the face fluxes q^n are fixed and
%   the transport step is affine in c:  Jc^n c^n = S^n c^(n-1) + b^n,  with S^n = phi vol / dt_n and b^n the
%   inflow through each gateway (sea face, lateral exchange). The goal G = o' c^nT then splits exactly as
%       G = (lam^1)' S^1 c0 + sum_n (lam^n)' b^n,   (Jc^nT)' lam^nT = o,  (Jc^n)' lam^n = S^(n+1) lam^(n+1),
%   i.e. by the cell where the salt sat at the onset and by the gateway and step at which it entered.
%   The same multipliers applied to the water inflows (tracer 1 at every gateway, inland boundary included)
%   give the entry-time distribution of the water of the sample.
N = op.N; nl = op.nl;
Lam = zeros(N, nT); carry = o(:);
Bsea = zeros(N, nT); Blat = zeros(N, nT); Win = zeros(N, nT); Wlat = zeros(N, nT); Wsea = zeros(N, nT);
massErr = zeros(1, nT); stepRes = zeros(1, nT);
ein = zeros(N, 1); ein(s.e0) = s.qin .* s.dz(s.in_j);           % inland inflow of water (m2/d per m)
for n = nT:-1:1
    if n == 1, cold = c0; else, cold = C(:, n - 1); end
    [~, q] = vdt_flux(op, C(:, n), Qws(n));
    [R, Jc] = vdt_res(s, op, C(:, n), q, cold, dts(n), Qws(n));
    stepRes(n) = max(abs(R));
    [~, ~, ~, parts] = vdt_res(s, op, zeros(N, 1), q, zeros(N, 1), dts(n), Qws(n));
    Bsea(:, n) = -parts(:, 3); Blat(:, n) = -parts(:, 4);
    % water tracer: the sea brings tracer 1 (same as salt), lateral inflow 1, inland inflow 1
    Wsea(:, n) = Bsea(:, n);
    if nl > 0
        ql = q(op.nfx + op.nfz + op.ns + 1:end); w = zeros(N, 1); w(op.lc) = max(ql, 0); Wlat(:, n) = w;
    end
    Win(:, n) = ein;
    St = op.store / dts(n);
    massErr(n) = max(abs(Jc * ones(N, 1) - St - (Wsea(:, n) + Wlat(:, n) + Win(:, n)))) / max(St);
    Lam(:, n) = Jc' \ carry;
    carry = St .* Lam(:, n);
end
L.Lam = Lam;
L.relicByCell = (op.store / dts(1)) .* Lam(:, 1) .* c0;       % salt present at the onset, by cell
L.seaByStep = sum(Lam .* Bsea, 1); L.latByStep = sum(Lam .* Blat, 1);
L.seaByCell = sum(Lam .* Bsea, 2);
L.waterInit = sum((op.store / dts(1)) .* Lam(:, 1));
L.waterSeaByStep = sum(Lam .* Wsea, 1); L.waterLatByStep = sum(Lam .* Wlat, 1); L.waterInByStep = sum(Lam .* Win, 1);
L.G = o(:)' * C(:, nT);
L.pred = sum(L.relicByCell) + sum(L.seaByStep) + sum(L.latByStep);
L.closure = (L.pred - L.G) / max(abs(L.G), eps);
L.waterTotal = L.waterInit + sum(L.waterSeaByStep + L.waterLatByStep + L.waterInByStep);
L.massErr = max(massErr); L.stepRes = max(stepRes);
end
