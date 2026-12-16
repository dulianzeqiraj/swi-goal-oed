function c0 = tr_relic(B, a, e)
%TR_RELIC Onset field with relic seawater: c0 = cn + a (1 - cn) e, with amplitude a in [0, 1] and shape e in [0, 1]
%   (default: e = 1 in the low-permeability zone, 0 elsewhere). The field is linear in a, so dG/da = w' ((1 - cn) e)
%   holds exactly for the fluxes of the trajectory (w: footprint of the sample, tr_footprint).
if nargin < 3, e = double(B.low); end
c0 = B.cn + a * (1 - B.cn) .* e;
end
