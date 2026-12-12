function P = pb_par()
%PB_PAR  Parameters of the synthetic coastal aquifer of PROBIT-GO (lengths in m, time in years, chloride in
%mg/L).
%
%   The aquifer of MIRAGE-GO (MG_PAR: a 5 km strip of 50 cells on a clay layer, sea at x = 0, a supply well
%   at 1.5 km, four piezometers) carries, at four places, the depth of the centre of its mixing zone:
%   three multilevel monitoring wells (0.25, 0.5 and 1 km from the sea, sampling ports every 10 m from 10 to
%   50 m below sea level) and the supply well (1.5 km, screen from 10 to 30 m). Each depth is a mean (zbar)
%   plus an anomaly that relaxes to the Ghyben-Herzberg depth of the local head anomaly, (h - sea)/delta,
%   with time constant Tz, and moves on its own (Ornstein-Uhlenbeck, stationary standard deviation sd_z,
%   correlation exp(-|x_i - x_j|/ell_z) between places).
%   A sample has the seawater fraction of the error-function profile of width w around its own depth,
%   which differs from the state by a roughness of standard deviation s; the analysis and the end-members
%   carry the errors of err (PB_WINDOW), and the laboratory reports values outside RL only as '< RL(1)'
%   or '> RL(2)'.

    P = mg_par();
    P.delta = 0.025;                     % (rho_s - rho_f)/rho_f
    P.w = 4;                             % width of the mixing zone (standard deviation of the profile)
    P.s = 1.0;                           % roughness of the interface at a sample
    P.xz = [250 500 1000 1500];          % places of the interface states (the last one is the supply well)
    P.zbar = [14 20 30 38];              % mean depths of the centre of the mixing zone
    P.Tz = 2;                            % time constant of the interface
    P.sd_z = 2.5;                        % stationary standard deviation of its own motion
    P.ell_z = 1000;                      % correlation length of that motion along the coast-normal
    P.ports = [10 20 30 40 50];          % depths of the sampling ports of the monitoring wells
    P.screen = [10 30];                  % screen of the supply well
    P.err = struct('Cf', 12.92, 'Cs', 21781, 'sdCf', 3, 'sdCs', 300, 'rel', 0.03, 'abs', 1);
    P.RL = [50 5000];                    % reporting limits of the laboratory: '< 50' and '> 5000' mg/L
    P.Clim = 250;                        % chloride limit of drinking water
    P.kappa = 0.5;                       % window: transformed error at most kappa * s
    P.dt = 1 / 12;                       % step: one month (heads read monthly)
    P.spin = 5;                          % years of monthly head readings before time zero
    P.years = 3;                         % length of the monitoring period
    P.every = 3;                         % months between two sampling campaigns
end
