function P = tg_par()
%TG_PAR  Parameters of TRIAGE-GO: the synthetic coastal aquifer of MIRAGE-GO (mg_par), read daily, with the
%extreme events and sensor faults of the article (lengths in m, time in years unless stated).
%
%   The aquifer, its clay, its four piezometers and the normal model (sea-level and recharge anomalies,
%   sea-level offset, unlicensed abstraction E) are those of mg_par. The analyst has assimilated one year
%   of daily heads before the window of the batch analyses opens (P.spin_days), so that the initial state
%   of a window is known as well as a year of data allows.

    P = mg_par();
    P.dt = 1 / 365.25;                 % one reading a day
    P.day = 1 / 365.25;
    P.spin_days = 365;                 % daily data assimilated before a window opens
    P.win_days = 60;                   % length of the window of the batch analyses
    % ------------------------------------------------------------------------------- events of the aquifer
    P.tau_s = 2 * P.day;               % e-folding time of a storm surge
    P.sd_surge = 0.5;                  % prior sd of the amplitude of a surge (m)
    P.sd_drought = 0.30;               % prior sd of a step of the recharge (m/yr)
    P.sd_Ejump = 300;                  % prior sd of a step of the abstraction (m3/d per km of coast)
    % ------------------------------------------------------------------------------------ sensor faults
    P.sd_spike = 0.5;                  % prior sd of a spike (m)
    P.sd_offset = 0.10;                % prior sd of an offset (a jump of the datum of a sensor, m)
    P.sd_drift = 0.50;                 % prior sd of the rate of a drift (m/yr)
    % ------------------------------------------------------------------- the stormy year of Section 8.6
    P.year.storm_rate = 4;             % storms per year (Poisson)
    P.year.storm_base = 0.25;          % amplitude: 0.25 m plus an exponential of mean 0.5 m
    P.year.storm_mean = 0.50;
    P.year.drought_cut = 0.25;         % recharge cut during the drought (m/yr)
    P.year.drought_days = 150;         % length of the drought
    P.year.drought_start = [120 220];  % range of the first day of the drought
    P.year.offset = 0.10;              % offset of piezometer 1 (m), on a random day
    P.year.drift = 0.40;               % drift of piezometer 3 (m/yr) from a random day
    P.year.Ejump = 200;                % step of the unlicensed abstraction (m3/d per km) on a random day
    P.year.Ejump_days = [60 300];      % range of the day of that step
    P.year.fault_days = [30 330];      % range of the first day of the offset and of the drift
    P.year.p_spike = 0.005;            % chance that a reading spikes
    P.year.sd_spike = 0.5;             % sd of a spike (m)
    P.year.clip = 2.5;                 % threshold of the clipped filter (whitened innovation)
    P.year.storm_days = 6;             % days after an onset counted as storm days
    P.year.days = 365;                 % length of the stormy year
    P.year.twins = 100;                % twins of the stormy year
    P.triage_L = 30;                   % days of the sliding window of the triage filter (surges, spikes, offsets)
    P.triage_Lslow = 90;               % ... for the slow anomalies (drought, abstraction step, drift)
    P.triage_acc = 0.99;               % posterior probability of a class that the triage filter accepts
    % ------------------------------------------------------------------- prior rates of the triage filter
    P.rate.surge = 4;                  % per year
    P.rate.drought = 2;                % onset and end of a drought, per year
    P.rate.Ejump = 1;
    P.rate.offset = 1;                 % per sensor and year
    P.rate.drift = 0.5;
    P.p_spike = 0.005;                 % per reading
    % ------------------------------------------------------------------------------- design of Section 8.5
    P.x_witness = 1550;                % the added piezometer of the design network of the stormy year (m)
end
