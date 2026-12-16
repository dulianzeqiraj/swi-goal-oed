function C = pr_fk_class(F)
%PR_FK_CLASS  The class of priors of the field study: what the published record leaves open.
%   C = PR_FK_CLASS(F), with F from PR_FK_MODEL, returns the nominal prior and the vertices of the class.
%   Nominal (C.nom): the prior of the published builder, cross-facies correlation rhoF = 0.6, correlation
%   length 8 km, mean of the zone multipliers zero (conductivity interpolated from the wells).
%   Vertices (C.pr{k}, k = 1..12), every combination of
%     rhoF  0.50 or 1.00   the ends of the published jackknife interval of rhoF (0.50 to 1.00)
%     Lc    4, 8 or 16 km  the published length and a factor of two either way
%     mean  'idw' or 'zonal': zero, or log(Kf/zK), the shift to one conductivity per facies (Kf is the
%           geometric mean of the conductivity of the wells of the facies, zK the interpolated zone value)
%   Each prior is a struct with the fields mean (n-by-1), cov (n-by-n), L (lower Cholesky factor), rho, Lc,
%   zonal (logical) and label. C.M{k} = cov + mean*mean' is the second moment about zero, the matrix that
%   enters the linearised theory. C.delta is the zonal shift.
    zf = F.zfac(:); zK = F.zK(:); n = numel(zf);
    Kw = F.KwAll; fw = 1 * (Kw >= 150) + 2 * (Kw >= 75 & Kw < 150) + 3 * (Kw < 75);
    Kf = zeros(3, 1); for f = 1:3, Kf(f) = exp(mean(log(Kw(fw == f)))); end
    delta = log(Kf(zf) ./ zK);
    C.delta = delta; C.Kf = Kf;
    C.nom = mk(F, 0.6, 8, zeros(n, 1), false);
    C.pr = {}; 
    for zonal = [false true]
        for Lc = [4 8 16]
            for rho = [0.5 1.0]
                if zonal, mu = delta; else, mu = zeros(n, 1); end
                C.pr{end + 1} = mk(F, rho, Lc, mu, zonal);
            end
        end
    end
    C.K = numel(C.pr); C.M = cell(1, C.K);
    for k = 1:C.K, C.M{k} = C.pr{k}.cov + C.pr{k}.mean * C.pr{k}.mean'; end
end

function p = mk(F, rho, Lc, mu, zonal)
    p.rho = rho; p.Lc = Lc; p.zonal = zonal; p.mean = mu;
    p.cov = pr_fk_prior(F.pil, F.zfac, rho, Lc); p.L = chol(p.cov, 'lower');
    if zonal, s = 'zonal'; else, s = 'interpolated'; end
    p.label = sprintf('%s, %g km, %.2f', s, Lc, rho);
end
