function [Lval, gp] = vt_mlp_loss(p, unpack, W, noise)
%VT_MLP_LOSS  Average cost of the pumping network on a batch of simulated chains of the world W and its exact
%   gradient by back-propagation through time. W: A, B, C, Q, R, k0, nb, na, sc (window scale), z0, tb
%   (burn-in months excluded from the loss). noise: w (n x B x T), v (ny x B x T) fixed draws.
    net = unpack(p);
    A = W.A; B = W.B; C = W.C; n = size(A, 1); ny = size(C, 1);
    [~, Bc, T] = size(noise.w);
    Ly = W.k0 + W.nb - 1; na = W.na; d = ny * W.nb + na; H = numel(net.v);
    iyw = (ny * W.k0 + 1):(ny * (W.k0 + W.nb));                 % window rows of the stacked readings
    z = W.z0; ylag = zeros(ny * Ly, Bc); qlag = zeros(na, Bc);
    Z = zeros(n, Bc, T); X = zeros(d, Bc, T); Ah = zeros(H, Bc, T); Qv = zeros(1, Bc, T);
    sc = W.sc(:); alpha = 1 / (Bc * (T - W.tb)); Lval = 0;
    for t = 1:T
        y = C * z + noise.v(:, :, t);
        ys = [y; ylag];
        x = [ys(iyw, :); qlag] ./ sc;
        a = tanh(net.U * x + net.beta);
        q = net.w' * x + net.c0 + net.v' * a;
        Z(:, :, t) = z; X(:, :, t) = x; Ah(:, :, t) = a; Qv(1, :, t) = q;
        if t > W.tb, Lval = Lval + alpha * (sum(sum(z .* (W.Q * z))) + W.R * sum(q .^ 2)); end
        z = A * z + B * q + noise.w(:, :, t);
        if Ly > 0, ylag = ys(1:ny * Ly, :); end
        if na > 0, qlag = [q; qlag(1:na - 1, :)]; end
    end
    if nargout < 2, return; end
    gU = zeros(size(net.U)); gb = zeros(H, 1); gv = zeros(H, 1); gw = zeros(d, 1); gc = 0;
    gz = zeros(n, Bc); gyl = zeros(ny * Ly, Bc); gql = zeros(na, Bc);
    for t = T:-1:1
        z = Z(:, :, t); x = X(:, :, t); a = Ah(:, :, t); q = Qv(1, :, t);
        at = alpha * (t > W.tb);
        gq = 2 * W.R * at * q + B' * gz;
        if na > 0, gq = gq + gql(1, :); end
        gw = gw + x * gq'; gc = gc + sum(gq); gv = gv + a * gq';
        gpre = (net.v * gq) .* (1 - a .^ 2);
        gU = gU + gpre * x'; gb = gb + sum(gpre, 2);
        gx = (net.w * gq + net.U' * gpre) ./ sc;
        gys = zeros(ny * (Ly + 1), Bc); gys(iyw, :) = gx(1:ny * W.nb, :);
        if Ly > 0, gys(1:ny * Ly, :) = gys(1:ny * Ly, :) + gyl; end   % ylag_{t+1} = ys(1:ny Ly)
        gy = gys(1:ny, :);
        gyl_new = gys(ny + 1:end, :);
        gqln = zeros(na, Bc);
        if na > 0, gqln = gx(ny * W.nb + (1:na), :); if na > 1, gqln(1:na - 1, :) = gqln(1:na - 1, :) + gql(2:na, :); end, end
        gz = 2 * at * (W.Q * z) + A' * gz + C' * gy;
        gyl = gyl_new; gql = gqln;
    end
    gp = [gU(:); gb; gv; gw; gc];
end
