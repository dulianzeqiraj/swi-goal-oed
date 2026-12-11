function D = vt_filtder(A, C, V, Sw, dA)
%VT_FILTDER  Steady Kalman filter of the model (A, C, V, Sw) and its derivatives along the directions dA{j}.
%   Prior covariance S solves S = A Sf A' + Sw, Sf = (I - M C) S, M = S C' Sn^{-1}, Sn = C S C' + V.
%   Differentiating: dS = Lp dS Lp' + dA Sf A' + A Sf dA'  (Lp = A - Kp C, Kp = A M), a Stein equation;
%   dSn = C dS C', dM = (I - M C) dS C' Sn^{-1}, dKp = dA M + A dM.
    n = size(A, 1); I = eye(n);
    [S, Kt] = vt_dare(A', C', Sw, V);
    D.S = S; D.Kp = Kt'; D.Sn = C * S * C' + V; D.M = S * C' / D.Sn; D.Sf = (I - D.M * C) * S;
    D.Lp = A - D.Kp * C;
    np = numel(dA);
    D.dS = cell(1, np); D.dSn = D.dS; D.dM = D.dS; D.dKp = D.dS;
    for j = 1:np
        Qj = dA{j} * D.Sf * A' + A * D.Sf * dA{j}';
        dS = vt_stein(D.Lp, Qj); dS = (dS + dS') / 2;
        D.dS{j} = dS;
        D.dSn{j} = C * dS * C';
        D.dM{j} = (I - D.M * C) * dS * C' / D.Sn;
        D.dKp{j} = dA{j} * D.M + A * D.dM{j};
    end
end
