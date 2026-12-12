function [odds, s2] = tg_priors(P, D)
%TG_PRIORS  Prior odds against the normal model and prior variances of the amplitudes of the anomalies of a
%dictionary D (TG_DICT).
%
%   An event or a sensor fault of kind j starts on a given day with probability rate_j * dt (a Poisson
%   process of rate P.rate.(j) per year, per sensor for the faults); a reading spikes with probability
%   P.p_spike. Under the Poisson model the odds of "exactly this anomaly in the window" against "none" are
%   rate_j dt, whatever the other kinds (Section 4 of the article). Amplitudes are N(0, s2_j).
    J = numel(D.type); odds = zeros(1, J); s2 = zeros(1, J);
    sd = struct('surge', P.sd_surge, 'drought', P.sd_drought, 'Ejump', P.sd_Ejump, 'spike', P.sd_spike, ...
                'offset', P.sd_offset, 'drift', P.sd_drift);
    for j = 1:J
        ty = D.type{j}; s2(j) = sd.(ty)^2;
        if strcmp(ty, 'spike'), odds(j) = P.p_spike; else, odds(j) = P.rate.(ty) * P.dt; end
    end
end
