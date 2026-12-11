function G = yg_lqg_filter(A, C, V, Sw)
%YG_LQG_FILTER  Steady Kalman filter only: S, Kp (predictor gain), M (filtered gain), Sn, Sf.
    n = size(A, 1);
    [G.S, Kt] = yg_dare(A', C', Sw, V);
    G.Kp = Kt'; G.Sn = C * G.S * C' + V; G.M = G.S * C' / G.Sn; G.Sf = (eye(n) - G.M * C) * G.S;
end
