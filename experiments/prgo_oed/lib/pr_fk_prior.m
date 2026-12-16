function Gm = pr_fk_prior(pil, zfac, rhoF, Lc, st)
%PR_FK_PRIOR  Facies prior of the pilot-zone multipliers of log-conductivity, as in the published builder.
%   Gm = PR_FK_PRIOR(pil, zfac, rhoF, Lc, st): exponential correlation exp(-d/Lc) between the pilot points
%   pil (km), multiplied by rhoF between zones of different facies, with the standard deviation st(f) of the
%   facies f of each zone, plus 1e-9 on the diagonal. The defaults Lc = 8 km and st = [0.30 0.45 0.60] are
%   those of buildGamma in src/fushe_kuqe_field_design.m, which this function repeats term by term.
    if nargin < 4 || isempty(Lc), Lc = 8.0; end
    if nargin < 5 || isempty(st), st = [0.30 0.45 0.60]; end
    Nz = size(pil, 1); Gm = zeros(Nz);
    for a = 1:Nz
        for b = 1:Nz
            dd = hypot(pil(a, 1) - pil(b, 1), pil(a, 2) - pil(b, 2)); bs = exp(-dd / Lc);
            if zfac(a) == zfac(b), Gm(a, b) = bs; else, Gm(a, b) = rhoF * bs; end
        end
    end
    sig = st(zfac); sig = sig(:); Gm = (sig * sig') .* Gm + 1e-9 * eye(Nz);
end
