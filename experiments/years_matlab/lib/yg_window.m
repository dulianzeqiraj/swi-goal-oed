function [F, Gc, Hc, Dc, Jb] = yg_window(b, a, ny)
%YG_WINDOW  State-space form of the window rule
%       q_t = sum_{k=0}^{nb-1} b_k y_{t-k} + sum_{k=1}^{na} a_k q_{t-k},
%   b: 1 x (ny nb) = [b_0, b_1, ...] (b_k is 1 x ny), a: 1 x na. Controller state
%   xi_t = (y_{t-1}, ..., y_{t-nb+1}, q_{t-1}, ..., q_{t-na}); xi' = F xi + Gc y, q = Hc xi + Dc y.
%   Jb (optional): the linear maps d(F, Gc, Hc, Dc)/d(parameter) as a cell of structs, for gradients.
    nb = numel(b) / ny; na = numel(a);
    ky = (nb - 1) * ny; k = ky + na;
    Dc = b(1:ny);
    Hc = [b(ny + 1:end), a(:)'];
    F = zeros(k); Gc = zeros(k, ny);
    if ky > 0
        Gc(1:ny, :) = eye(ny);
        F(ny + 1:ky, 1:ky - ny) = eye(ky - ny);
    end
    if na > 0
        F(ky + 1, :) = Hc; Gc(ky + 1, :) = Dc;
        if na > 1, F(ky + 2:k, ky + 1:k - 1) = eye(na - 1); end
    end
    if k == 0, F = zeros(0); Gc = zeros(0, ny); Hc = zeros(1, 0); end
    if nargout > 4
        np = numel(b) + na; Jb = cell(1, np);
        for i = 1:np
            dF = zeros(k); dG = zeros(k, ny); dH = zeros(1, k); dD = zeros(1, ny);
            if i <= ny
                dD(i) = 1; if na > 0, dG(ky + 1, i) = 1; end
            else
                j = i - ny; dH(j) = 1; if na > 0, dF(ky + 1, j) = 1; end
            end
            Jb{i} = struct('F', dF, 'G', dG, 'H', dH, 'D', dD);
        end
    end
end
