function P = mg_par()
%MG_PAR  Parameters of the synthetic coastal aquifer of MIRAGE-GO (lengths in m, time in years).
%
%   A phreatic aquifer 5 km long (50 cells) on a clay layer, sea at x = 0 (a Dirichlet face reached through
%   half a cell), no flow at 5 km, a supply well at 1.5 km, four piezometers. The clay (thickness 10 m,
%   specific storage 4e-3 1/m) is written as the first three compartments of its exact Markovian lift
%   (Proposition 1, mg_clay); its vertical conductivity is chosen so that the slowest compartment has the
%   rate 0.05 per year (information horizon 1/(2 a_1) = 10 years).

    P.L = 5000; P.N = 50; P.T = 1000 * 365.25; P.Sy = 0.10;
    P.clay_ell = 10; P.clay_Ss = 4e-3; P.a1 = 0.05; P.Kc = 3;
    P.clay_Kv = P.a1 * 4 * P.clay_ell^2 / pi^2 * P.clay_Ss;      % m/yr, so that a_1 = 0.05 /yr
    P.xw = 1500; P.xobs = [250 1250 2750 4250]; P.sig_obs = 0.02; P.sig_gauge = 0.01;
    P.dt = 1 / 12; P.years = 10;
    P.sd_h0 = 0.20; P.ell = 1000; P.sd_leg = 0.30;
    P.sig_eta = 0.06; P.tau_eta = 1.0; P.sig_rho = 0.05; P.tau_rho = 0.5;
    P.sd_eta0 = 0.05; P.sd_E = 150; P.sd_dR = 0.02; P.sd_th = 0.02;
    P.hats = [1000 2000 3000 4000]; P.hw = 1000;
    P.E_unit = 365.25 / 1000;          % m3/d per km of coast -> m2/yr per m of coast
end
