function ev = yg_mlp_eval(net, W, Wl, o)
%YG_MLP_EVAL  Deploy the pumping network (window configuration of W) on the linear-Gaussian world Wl
%   (A, B, C, V, Sw, Q, R) and estimate its excess over the optimal rule of Wl in two ways: the identity
%   (T1, mean of W (q + K z_{t|t})^2 with the Kalman filter of Wl) and the direct mean cost minus J*.
%   Standard errors by chain means. Also the share of the filtered clay salt explained linearly by the
%   window, and by the window plus the hidden layer.
    A = Wl.A; B = Wl.B; C = Wl.C; n = size(A, 1); ny = size(C, 1);
    G = yg_lqg(A, B, C, Wl.V, Wl.Sw, Wl.Q, Wl.R);
    Lw = chol(Wl.Sw)'; Lv = chol(Wl.V)'; Lz = chol(G.S + 1e-12 * eye(n))';
    randn('state', o.seed);
    Bc = o.Bc; T = o.T; tb = o.tb;
    Ly = W.k0 + W.nb - 1; na = W.na; iyw = (ny * W.k0 + 1):(ny * (W.k0 + W.nb)); sc = W.sc(:);
    z = Lz * randn(n, Bc); xp = zeros(n, Bc); ylag = zeros(ny * Ly, Bc); qlag = zeros(na, Bc);
    s1 = zeros(1, Bc); s2 = zeros(1, Bc); cnt = 0; H = numel(net.v);
    nr = min(T - tb, 2000); Xr = zeros(ny * W.nb + na + H + 1, Bc * nr); cr = zeros(1, Bc * nr); ir = 0;
    for t = 1:T
        y = C * z + Lv * randn(ny, Bc);
        xf = xp + G.M * (y - C * xp);                               % z_{t|t}
        ys = [y; ylag]; x = [ys(iyw, :); qlag] ./ sc;
        a = tanh(net.U * x + net.beta);
        q = net.w' * x + net.c0 + net.v' * a;
        if t > tb
            u = q + G.K * xf;
            s1 = s1 + G.W * u .^ 2;
            s2 = s2 + sum(z .* (Wl.Q * z), 1) + Wl.R * q .^ 2;
            cnt = cnt + 1;
            if ir < nr, ir = ir + 1; idx = (ir - 1) * Bc + (1:Bc); Xr(:, idx) = [x; a; ones(1, Bc)]; cr(idx) = xf(4, :); end
        end
        z = A * z + B * q + Lw * randn(n, Bc);
        xp = A * xf + B * q;
        if Ly > 0, ylag = ys(1:ny * Ly, :); end
        if na > 0, qlag = [q; qlag(1:na - 1, :)]; end
    end
    e1 = s1 / cnt; e2 = s2 / cnt - G.J;
    ev.Jstar = G.J; ev.ex_id = mean(e1); ev.se_id = std(e1) / sqrt(Bc);
    ev.ex_dir = mean(e2); ev.se_dir = std(e2) / sqrt(Bc);
    dw = ny * W.nb + na; Xw = Xr([1:dw, end], :); Xa = Xr;
    vc = var(cr, 1);
    r = cr - (cr / Xw) * Xw; ev.r2_window = 1 - mean(r .^ 2) / vc;
    r = cr - (cr / Xa) * Xa; ev.r2_hidden = 1 - mean(r .^ 2) / vc;
end
