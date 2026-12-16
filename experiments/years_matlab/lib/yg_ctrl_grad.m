function [J, g] = yg_ctrl_grad(P, F, Gc, Hc, Dc, dirs, A, B, C, V)
%YG_CTRL_GRAD  Exact average cost of the linear rule (F, Gc, Hc, Dc) on the aquifer and its derivatives along
%   the directions dirs{i} (structs with fields F, G, H, D), by the adjoint Stein equation:
%       J = tr(Mb S) + R Dc V Dc',  S = Ab S Ab' + Gb Nb Gb',  Lam = Ab' Lam Ab + Mb,
%       dJ = 2 tr(Lam dAb S Ab') + 2 tr(Lam dGb Nb Gb') + tr(dMb S) + 2 R dDc V Dc'.
    if nargin < 7, A = P.A0; B = P.B0; C = P.C; V = P.V; end
    n = size(A, 1); k = size(F, 1); ny = size(C, 1);
    Ab = [A + B * Dc * C, B * Hc; Gc * C, F];
    g = NaN(numel(dirs), 1);
    if max(abs(eig(Ab))) >= 1 - 1e-12, J = Inf; return; end
    Gb = [eye(n), B * Dc; zeros(k, n), Gc]; Nb = blkdiag(P.Sw, V);
    Lu = [Dc * C, Hc];
    Mb = blkdiag(P.Q, zeros(k)) + P.R * (Lu' * Lu);
    S = yg_stein(Ab, Gb * Nb * Gb'); S = (S + S') / 2;
    J = trace(Mb * S) + P.R * (Dc * V * Dc');
    if nargout < 2 || isempty(dirs), return; end
    Lam = yg_stein(Ab', Mb); Lam = (Lam + Lam') / 2;
    SA = S * Ab'; GN = Nb * Gb';
    for i = 1:numel(dirs)
        d = dirs{i};
        dAb = [B * d.D * C, B * d.H; d.G * C, d.F];
        dGb = [zeros(n), B * d.D; zeros(k, n), d.G];
        dLu = [d.D * C, d.H];
        dMb = P.R * (dLu' * Lu + Lu' * dLu);
        g(i) = 2 * trace(Lam * dAb * SA) + 2 * trace(Lam * dGb * GN) + ...
            sum(sum(dMb .* S)) + 2 * P.R * (d.D * V * Dc');
    end
end
