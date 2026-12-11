function [r2, ex] = vt_r2dev(P, G, su, rho, sel, L, na)
%VT_R2DEV  Share of the stationary variance of sel' z_{t|t} explained by the best linear function of the
%   window (y_t, ..., y_{t-L+1}, q_{t-1}, ..., q_{t-na}) when the rule departs from the optimal one:
%   q_t = -K z_{t|t} + u_t, u_t = rho u_{t-1} + eta_t, stationary sd su. Exact (one Stein equation).
%   ex: excess cost W E u_t^2 (Theorem 1), the same units as the cost.
%   State s_t = (z_t, p_t, y_{t-1..t-L+1}, q_{t-1..t-na}, u_{t-1}), p_t = A z_{t-1|t-1} + B q_{t-1};
%   noise n_t = (w_t, v_t, eta_t).
    A = P.A0; B = P.B0; C = P.C; n = size(A, 1); ny = size(C, 1);
    M = G.M; K = G.K; IMC = eye(n) - M * C;
    nyl = ny * max(L - 1, 0); ns = 2 * n + nyl + na + 1; nn = n + ny + 1;
    iz = 1:n; ip = n + (1:n); iy = 2 * n + (1:nyl); iq = 2 * n + nyl + (1:na); iu = ns;
    % quantities at time t as H s_t + J n_t
    Hy = zeros(ny, ns); Hy(:, iz) = C; Jy = [zeros(ny, n), eye(ny), zeros(ny, 1)];
    Hf = M * Hy; Hf(:, ip) = IMC; Jf = M * Jy;                         % z_{t|t}
    Hu = zeros(1, ns); Hu(iu) = rho; Ju = [zeros(1, n + ny), 1];       % u_t
    Hq = -K * Hf + Hu; Jq = -K * Jf + Ju;                              % q_t
    Phi = zeros(ns); Gam = zeros(ns, nn);
    Phi(iz, :) = [A, zeros(n, ns - n)] + B * Hq; Gam(iz, :) = [eye(n), zeros(n, ny + 1)] + B * Jq;
    Phi(ip, :) = A * Hf + B * Hq; Gam(ip, :) = A * Jf + B * Jq;
    if L > 1
        Phi(iy(1:ny), :) = Hy; Gam(iy(1:ny), :) = Jy;
        for j = 2:L - 1, Phi(iy((j - 1) * ny + (1:ny)), iy((j - 2) * ny + (1:ny))) = eye(ny); end
    end
    if na > 0
        Phi(iq(1), :) = Hq; Gam(iq(1), :) = Jq;
        for j = 2:na, Phi(iq(j), iq(j - 1)) = 1; end
    end
    Phi(iu, :) = Hu; Gam(iu, :) = Ju;
    N = blkdiag(P.Sw, P.V, su ^ 2 * (1 - rho ^ 2));
    Sig = vt_stein(Phi, Gam * N * Gam');
    % the window and the target
    rows = {Hy}; jr = {Jy};
    for j = 1:L - 1, R = zeros(ny, ns); R(:, iy((j - 1) * ny + (1:ny))) = eye(ny); rows{end + 1} = R; jr{end + 1} = zeros(ny, nn); end %#ok<AGROW>
    for j = 1:na, R = zeros(1, ns); R(iq(j)) = 1; rows{end + 1} = R; jr{end + 1} = zeros(1, nn); end %#ok<AGROW>
    Hw = vertcat(rows{:}); Jw = vertcat(jr{:});
    hc = sel(:)' * Hf; jc = sel(:)' * Jf;
    Sww = Hw * Sig * Hw' + Jw * N * Jw'; Swc = Hw * Sig * hc' + Jw * N * jc'; vc = hc * Sig * hc' + jc * N * jc';
    r2 = (Swc' * (pinv(Sww) * Swc)) / vc;
    ex = G.W * su ^ 2;
end
