function [r2, out] = yg_r2win(S, sel, L, k0, na)
%YG_R2WIN  Share of the stationary variance of a linear function sel' z_{t|t} of the filtered estimate
%   explained by the best linear function of the window (y_{t-k0}, ..., y_{t-k0-L+1}, q_{t-1}, ..., q_{t-na}).
    ny = S.ny; ns = S.ns; nn = size(S.N, 1);
    rows = {}; jrows = {};
    for j = k0:k0 + L - 1
        if j == 0, rows{end + 1} = S.Hy; jrows{end + 1} = S.Jy;
        else, R = zeros(ny, ns); R(:, S.iy((j - 1) * ny + (1:ny))) = eye(ny); rows{end + 1} = R; jrows{end + 1} = zeros(ny, nn); end
    end
    for j = 1:na, R = zeros(1, ns); R(S.iq(j)) = 1; rows{end + 1} = R; jrows{end + 1} = zeros(1, nn); end
    Hw = vertcat(rows{:}); Jw = vertcat(jrows{:});
    hc = sel(:)' * S.Hf; jc = sel(:)' * S.Jf;
    Sww = Hw * S.Sig * Hw' + Jw * S.N * Jw'; Swc = Hw * S.Sig * hc' + Jw * S.N * jc';
    vc = hc * S.Sig * hc' + jc * S.N * jc';
    beta = pinv(Sww) * Swc;
    r2 = (Swc' * beta) / vc; out.beta = beta; out.vc = vc;
end
