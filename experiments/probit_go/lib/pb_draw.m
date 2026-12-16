function [Co, u, f] = pb_draw(zeta, scr, P)
%PB_DRAW  Draws measured chloride for samples whose mixing zone is centred at the depths zeta (the state:
%mean plus anomaly), in the synthetic world of PROBIT-GO.
%
%   [Co, u, f] = PB_DRAW(zeta, scr, P): u = zeta + nu, nu ~ N(0, P.s^2) (roughness at the sample),
%   f = fbar(u) for the geometry scr (PB_FBAR, width P.w), and
%       Co ~ N( C(f), sd_C(f)^2 ),  C(f) = Cf + f (Cs - Cf),
%       sd_C(f)^2 = (rel C(f))^2 + abs^2 + (sdCf (1 - f))^2 + (sdCs f)^2
%   (the errors of the analysis and of the end-members, P.err). scr may be a cell array with one geometry
%   per entry of zeta.

    e = P.err; dC = e.Cs - e.Cf;
    u = zeta + P.s * randn(size(zeta));
    f = zeros(size(u));
    for k = 1:numel(u)
        if iscell(scr), g = scr{k}; else, g = scr; end
        f(k) = pb_fbar(u(k), g, P.w);
    end
    C = e.Cf + f * dC;
    sd = sqrt((e.rel * C).^2 + e.abs^2 + (e.sdCf * (1 - f)).^2 + (e.sdCs * f).^2);
    Co = C + sd .* randn(size(C));
end
