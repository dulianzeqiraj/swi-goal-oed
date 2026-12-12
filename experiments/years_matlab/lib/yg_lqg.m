function G = yg_lqg(A, B, C, V, Sw, Q, R, g)
%YG_LQG  Records-only optimal rule (LQG) of the model (A, B) for records y = C z + v, and its pieces.
%   Control: P, K = W^{-1} B'PA, W = R + B'PB. Filter: S (prior covariance), M = S C' Sn^{-1} (filtered
%   gain), Kp = A M (predictor gain), Sn = C S C' + V (innovation covariance), Sf = (I - M C) S.
%   J  = tr(Q Sf) + tr(P M Sn M') is the optimal average cost; J2 = tr(P Sw) + tr(K'WK Sf) the same number.
%   Controller with gain factor g (default 1), state = prior estimate:
%       xi' = F xi + Gc y,  q = Hc xi + Dc y.
    if nargin < 8, g = 1; end
    n = size(A, 1); I = eye(n);
    [G.P, G.K, G.W] = yg_dare(A, B, Q, R);
    [G.S, Kt] = yg_dare(A', C', Sw, V);
    G.Kp = Kt';
    G.Sn = C * G.S * C' + V;
    G.M = G.S * C' / G.Sn;
    G.Sf = (I - G.M * C) * G.S;
    G.J = trace(Q * G.Sf) + trace(G.P * G.M * G.Sn * G.M');
    G.J2 = trace(G.P * Sw) + trace(G.K' * G.W * G.K * G.Sf);
    Kg = g * G.K;
    G.F = (A - B * Kg) * (I - G.M * C); G.Gc = (A - B * Kg) * G.M;
    G.Hc = -Kg * (I - G.M * C); G.Dc = -Kg * G.M;
    G.A = A; G.B = B; G.C = C; G.V = V;
end
