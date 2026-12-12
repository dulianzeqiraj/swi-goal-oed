function [w, L] = tr_footprint(B, M)
%TR_FOOTPRINT TRASHËGIMIA-GO: the weight of every cell of the onset field in the sample.
%   One backward sweep of DEFTERI-GO along the trajectory M gives w = S^1 lam^1, so that, for the fluxes of the
%   trajectory, G = w' c0 + (seawater that entered after the onset). The prior of the whole onset field acts on the
%   sample only through the scalar w' c0, and the prior of the relic water only through R = w' (c0 - cn).
L = df_ledger(B.s, B.op, M.c0, M.C, B.dts, B.Qws, B.o, B.nT);
w = (B.op.store / B.dts(1)) .* L.Lam(:, 1);
end
