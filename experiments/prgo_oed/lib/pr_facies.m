function T = pr_facies(par)
%PR_FACIES  Synthetic test problem with facies: the setting of the poolability diagnostic of Zeqiraj (2026).
%   T = PR_FACIES(par). The unknowns are the log-conductivities at n = sum(par.nk) sites that belong to
%   numel(par.nk) facies. A candidate measurement observes one site, with the noise variance par.nf(f) of
%   its facies f; the goal is the value at site par.goal (default: the first site of the last facies).
%   Prior family: correlation par.rw between two sites of one facies and rho*par.rw between sites of
%   different facies, standard deviation par.sd(f); cov(rho) = D + rho*C, with D the within-facies part.
%   T.G = eye(n), T.h, T.gn; T.D, T.C; T.fac the facies of each site
%   T.M  the class: cov(rho) for the two ends par.rho of the interval of rho, for every within-facies
%        correlation of par.rwset, every factor par.scale on the standard deviation of the last facies and
%        every shift par.shift of its mean (second moments cov + mean*mean'); T.rho, T.rws, T.sc, T.sh the
%        values of each vertex
%   T.Mnom = cov(par.rho0) with par.rw and no shift
%   Defaults: nk = [6 6], nf = [0.05 0.8], sd = [1 1], rw = 0.7, rho = [0.5 1], rho0 = 0.8, rwset = rw,
%   scale = 1, shift = 0.
    def = struct('nk', [6 6], 'nf', [0.05 0.8], 'sd', [1 1], 'rw', 0.7, 'rho', [0.5 1], 'rho0', 0.8, ...
                 'rwset', [], 'scale', 1, 'shift', 0, 'goal', []);
    if nargin < 1, par = struct(); end
    fn = fieldnames(def);
    for q = 1:numel(fn), if ~isfield(par, fn{q}), par.(fn{q}) = def.(fn{q}); end, end
    if isempty(par.rwset), par.rwset = par.rw; end
    nk = par.nk; n = sum(nk); fac = zeros(n, 1); i0 = 0;
    for f = 1:numel(nk), fac(i0 + 1:i0 + nk(f)) = f; i0 = i0 + nk(f); end
    if isempty(par.goal), par.goal = find(fac == numel(nk), 1, 'first'); end
    T.G = eye(n); T.h = zeros(1, n); T.h(par.goal) = 1; T.gn = par.nf(fac)'; T.gn = T.gn(:); T.fac = fac; T.par = par;
    [T.D, T.C] = parts(fac, par.sd, par.rw);
    T.Mnom = T.D + par.rho0 * T.C;
    T.M = {}; T.rho = []; T.rws = []; T.sc = []; T.sh = []; nf = numel(nk);
    for sh = par.shift
        for sc = par.scale
            sd = par.sd; sd(nf) = sd(nf) * sc;
            for rw = par.rwset
                [D, C] = parts(fac, sd, rw);
                for rho = par.rho
                    mu = zeros(n, 1); mu(fac == nf) = sh;
                    T.M{end + 1} = D + rho * C + mu * mu';
                    T.rho(end + 1) = rho; T.rws(end + 1) = rw; T.sc(end + 1) = sc; T.sh(end + 1) = sh;
                end
            end
        end
    end
end

function [D, C] = parts(fac, sd, rw)
    n = numel(fac); same = bsxfun(@eq, fac, fac'); sig = sd(fac); sig = sig(:);
    D = (sig * sig') .* (rw * same + (1 - rw) * eye(n));
    C = (sig * sig') .* (rw * ~same);
end
