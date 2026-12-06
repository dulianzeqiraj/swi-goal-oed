function F = tr2_field(B, x, nS, nat)
%TR2_FIELD Trajectories from the onset field with relic saturation x on the cells of the low-permeability zone
%   (c0 = cn + (1 - cn) x there, cn elsewhere): the pumped one to the step nS of the sample and, unless nat is
%   false, the natural one (no pumping from the onset). G, Gn: sea water fraction at the wells at the step nS.
if nargin < 4, nat = true; end
idx = find(B.low); c0 = B.cn; c0(idx) = B.cn(idx) + (1 - B.cn(idx)) .* x(:);
F.x = x(:); F.c0 = c0;
F.C = vdt_march(B.s, B.op, c0, B.dts(1:nS), B.Qws(1:nS)); F.well = B.o' * F.C; F.G = F.well(nS);
if nat
    F.CN = vdt_march(B.s, B.op, c0, B.dts(1:nS), zeros(1, nS)); F.wellN = B.o' * F.CN; F.Gn = F.wellN(nS);
    F.kappa = 1 - F.Gn / F.G;
end
end
