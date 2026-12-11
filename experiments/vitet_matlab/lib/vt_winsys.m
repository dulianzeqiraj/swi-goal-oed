function S = vt_winsys(P, F, Gc, Hc, Dc, nlag, A, B, C, V)
%VT_WINSYS  Closed loop of the aquifer under the linear rule (F, Gc, Hc, Dc), augmented with the Kalman
%   filter run on the records and with nlag lags of the readings and of the pumping rates, so that windows
%   of any length and the filtered estimate z_{t|t} are linear in the stationary state s_t and noise n_t:
%   s_t = (z_t, xi_t, zf_{t-1}, ylag_t (y_{t-1..t-nlag}), qlag_t (q_{t-1..t-nlag})), n_t = (w_t, v_t).
%   Returns maps (H, J) for y_t, q_t, zf_t = z_{t|t} and the window blocks, Phi, Gam, N, Sig.
    if nargin < 7, A = P.A0; B = P.B0; C = P.C; V = P.V; end
    n = size(A, 1); ny = size(C, 1); k = size(F, 1);
    Gf = vt_lqg_filter(A, C, V, P.Sw); M = Gf.M; IMC = eye(n) - M * C;
    ns = n + k + n + ny * nlag + nlag; nn = n + ny;
    iz = 1:n; ix = n + (1:k); ip = n + k + (1:n); iy = n + k + n + (1:ny * nlag); iq = n + k + n + ny * nlag + (1:nlag);
    % readings and pumping at time t
    Hy = zeros(ny, ns); Hy(:, iz) = C; Jy = [zeros(ny, n), eye(ny)];
    Hq = Dc * Hy; Hq(:, ix) = Hq(:, ix) + Hc; Jq = Dc * Jy;
    % filtered estimate z_{t|t} = IMC (A zf_{t-1} + B q_{t-1}) + M y_t
    Hf = M * Hy; Hf(:, ip) = Hf(:, ip) + IMC * A; Jf = M * Jy;
    if nlag >= 1, Hf(:, iq(1)) = Hf(:, iq(1)) + IMC * B;
    else, error('vt_winsys: nlag must be at least 1'); end
    Phi = zeros(ns); Gam = zeros(ns, nn);
    Phi(iz, :) = A * [eye(n), zeros(n, ns - n)] + B * Hq; Gam(iz, :) = [eye(n), zeros(n, ny)] + B * Jq;
    Phi(ix, :) = Gc * Hy; Phi(ix, ix) = Phi(ix, ix) + F; Gam(ix, :) = Gc * Jy;
    Phi(ip, :) = Hf; Gam(ip, :) = Jf;
    Phi(iy(1:ny), :) = Hy; Gam(iy(1:ny), :) = Jy;
    for j = 2:nlag, Phi(iy((j - 1) * ny + (1:ny)), iy((j - 2) * ny + (1:ny))) = eye(ny); end
    Phi(iq(1), :) = Hq; Gam(iq(1), :) = Jq;
    for j = 2:nlag, Phi(iq(j), iq(j - 1)) = 1; end
    N = blkdiag(P.Sw, V);
    S.stable = max(abs(eig(Phi))) < 1 - 1e-12;
    S.Phi = Phi; S.Gam = Gam; S.N = N; S.Hy = Hy; S.Jy = Jy; S.Hq = Hq; S.Jq = Jq; S.Hf = Hf; S.Jf = Jf;
    S.iy = iy; S.iq = iq; S.ny = ny; S.nlag = nlag; S.ns = ns;
    if S.stable, S.Sig = vt_stein(Phi, Gam * N * Gam'); S.Sig = (S.Sig + S.Sig') / 2; end
end
