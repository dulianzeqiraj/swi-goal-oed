function P = yg_par()
%YG_PAR  The test aquifer of YEARS-GO (monthly step) and the defaults of the experiments.
%   State z = (m, h, X, c): soil moisture, coastal head, advance of the toe of the wedge, salt stored in the
%   clays. Records y = (h, X + 0.5 c) + v: coastal head and the chloride of a sentinel well. Pumping q enters
%   the head. Cost per month (X + 0.5 c)^2 + R q^2: the salinity of the capture zone of the supply wells and
%   the deficit of pumping. All quantities are dimensionless (scaled anomalies).
    P.A0 = [0.7 0 0 0; 0.3 0.85 0 0; 0 -0.5 0.9 0.1; 0 0 0.02 0.995];
    P.B0 = [0; -0.3; 0; 0];
    P.Sw = diag([0.5 0.1 0.1 0.02] .^ 2);      % covariance of the monthly forcing of the state
    P.C  = [0 1 0 0; 0 0 1 0.5];               % records: head, sentinel chloride
    P.V  = diag([0.05 0.3] .^ 2);              % covariance of the record noise
    P.CCL = [0 0 1 0.5];                       % salinity of the capture zone of the supply wells
    P.Q  = P.CCL' * P.CCL;
    P.R  = 0.5;
    P.th4 = [0.3; 0.5; 0.9; 0.1];              % beta_q, a_Xh, a_XX, a_Xc
    P.th8 = [P.th4; 0.85; 0.3; 0.02; 0.995];   % + a_hh, a_hm, a_cX, a_cc
    P.names4 = {'pumping -> head', 'head -> toe', 'toe retention', 'clay -> toe'};
    P.names8 = [P.names4, {'head retention', 'recharge -> head', 'toe -> clay', 'clay retention'}];
    P.sd_e = 0.1;                              % unrecorded variation of the operators' pumping
    P.nx = 4;
end
