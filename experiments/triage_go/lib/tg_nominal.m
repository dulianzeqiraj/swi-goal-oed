function nom = tg_nominal(P)
%TG_NOMINAL  Nominal amplitudes of the anomalies in the experiments of the article: a storm surge of 0.5 m,
%a recharge cut of 0.25 m/yr, an abstraction step of 200 m3/d per km of coast, a spike of 0.5 m, an offset
%of 0.10 m and a drift of 0.40 m/yr.
    nom = struct('surge', P.sd_surge, 'drought', -P.year.drought_cut, 'Ejump', P.year.Ejump, ...
                 'spike', P.year.sd_spike, 'offset', P.year.offset, 'drift', P.year.drift);
end
