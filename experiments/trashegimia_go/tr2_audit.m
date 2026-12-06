function A = tr2_audit()
%TR2_AUDIT Audit of the first part of TRASHËGIMIA-GO with the tools of the second, at the reference inflow QX.
%   The twelve random relic fields of tr_experiment are generated again (same seeds, same order of calls) and
%   the change of the sample that each one causes is compared with three first-order predictions and with the
%   exact identity. Columns of A.out, as sea water fraction:
%     1 true change (full run)            2 ledger w_L' dc0 (the prediction of the first part)
%     3 ledger times the factor of the first part (gam)   4 lever w_V' dc0 (exact gradient)
%     5 exact identity (tr2_identity)     6 its inheritance term     7 its changed-paths term
%   A.newton: Newton's method with the lever from a = 0.5 to 1e-9; rows [a, G - target, dG/da].
here = tr2_setup(); out = fullfile(here, 'out');
V1 = load(fullfile(out, 'tr_results.mat'), 'aX', 'QX', 'target', 'V', 'gam');
cfg = df_cfg(); cfg.tS = 2001.5; cfg.Qin = V1.QX; BX = tr_base(cfg); nS = BX.nT;
e = double(BX.low); ge = (1 - BX.cn) .* e; c00 = tr_relic(BX, V1.aX, e);
C0 = vdt_march(BX.s, BX.op, c00, BX.dts, BX.Qws); G0 = BX.o' * C0(:, nS);
[wV, wL] = tr2_lever(BX, c00, C0, BX.Qws, nS);
A = struct('gam', V1.gam, 'G0', G0, 'dLda', wL' * ge, 'dVda', wV' * ge, 'wV', wV, 'wL', wL, 'out', zeros(12, 7), ...
           'amp', zeros(1, 12), 'ell', zeros(1, 12), 'Gfull', zeros(1, 12));
randn('state', 42); rand('state', 42); %#ok<RAND>
ells = [200 1000]; nV = 6; k = 0;
for j = 1:2
    [E, idx] = tr_grf(BX, ells(j), 8, nV);
    for i = 1:nV
        amp = 0.4 * rand; c01 = BX.cn; c01(idx) = BX.cn(idx) + amp * (1 - BX.cn(idx)) .* E(:, i);
        C1 = vdt_march(BX.s, BX.op, c01, BX.dts, BX.Qws); G1 = BX.o' * C1(:, nS);
        [dG, inh, fb] = tr2_identity(BX, c00, C0, c01, C1, BX.Qws, nS);
        k = k + 1; dL = wL' * (c01 - c00);
        A.out(k, :) = [G1 - G0, dL, V1.gam * dL, wV' * (c01 - c00), dG, inh, fb];
        A.amp(k) = amp; A.ell(k) = ells(j); A.Gfull(k) = G1;
    end
end
A.same = max(abs(A.Gfull - V1.V.Gfull));
a = 0.5; A.newton = zeros(0, 3);
for it = 1:12
    c0 = tr_relic(BX, a, e); C = vdt_march(BX.s, BX.op, c0, BX.dts, BX.Qws); r = BX.o' * C(:, nS) - V1.target;
    if abs(r) <= 1e-9, A.newton(end + 1, :) = [a, r, NaN]; break; end %#ok<AGROW>
    w = tr2_lever(BX, c0, C, BX.Qws, nS); d = w' * ge;
    A.newton(end + 1, :) = [a, r, d]; %#ok<AGROW>
    a = min(max(a - r / d, 0), 1);
end
A.runs9 = size(A.newton, 1); A.runs5 = find(abs(A.newton(:, 2)) <= 1e-5, 1);
end
