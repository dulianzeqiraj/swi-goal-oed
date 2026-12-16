function [F, se] = pb_goalcdf(Q, v, t, tau2, opt)
%PB_GOALCDF  Distribution function of a goal gamma = v'x + e, e ~ N(0, tau2) independent of the data, under
%the exact posterior Q of PB_POST (Theorem 1(iv)).
%
%   [F, se] = PB_GOALCDF(Q, v, t) returns Pr{gamma <= t | data} for every entry of t, as the ratio of two
%   box probabilities of the Gaussian pair (gamma, V) given the linear readings:
%       Pr{gamma <= t | data} = Pr{gamma <= t, lo <= V <= hi} / Pr{lo <= V <= hi},
%   the numerator of dimension q + 1 (PB_TMVN), and se its standard error from the replicates of the
%   numerator. With opt.rep = 'points' and Q.tm computed with opt.keep, the representation of Theorem 1 is
%   used instead: F = sum_k wt_k Phi((t - v'm - v'B (V_k - G m)) / sqrt(v' Sw v + tau2)).

    if nargin < 4 || isempty(tau2), tau2 = 0; end
    if nargin < 5, opt = struct(); end
    v = v(:); m = Q.m; S = Q.S;
    mg = v' * m; sg2 = v' * S * v + tau2;
    q = numel(Q.mv);
    F = zeros(size(t)); se = zeros(size(t));
    if q == 0
        F = mg_ncdf((t - mg) / sqrt(sg2)); return
    end
    if isfield(opt, 'rep') && ischar(opt.rep) && strcmp(opt.rep, 'points')
        c = v' * Q.B; sw = sqrt(v' * Q.Sw * v + tau2);
        sh = c * (Q.tm.V - Q.mv);
        for k = 1:numel(t)
            F(k) = mg_ncdf((t(k) - mg - sh) / sw) * Q.tm.wt';
        end
        return
    end
    cg = v' * Q.Cxv;
    Sj = [sg2, cg; cg', Q.Sv];
    mj = [mg; Q.mv];
    o = opt; o.moments = false;
    for k = 1:numel(t)
        N = pb_tmvn(mj, Sj, [-Inf; Q.lo], [t(k); Q.hi], o);
        F(k) = exp(N.logp - Q.logp);
        se(k) = N.se / exp(Q.logp);
    end
end
