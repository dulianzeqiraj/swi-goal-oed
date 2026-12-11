function [net, hist] = vt_mlp_train(W, net, o)
%VT_MLP_TRAIN  Train the pumping network in the simulated world W by back-propagation through time and Adam.
%   o: steps, Bc (chains), T (months per chain), lr0, lr1 (cosine schedule), clip, seed. The chains start
%   from a random state of covariance W.Sz0 (E9: the prior error covariance of the world's filter) with empty
%   windows, and their first W.tb months are not scored. Every o.ck steps the excess over the world's optimal
%   rule is certified by the identity (T1) and recorded.
    [p, unpack] = vt_mlp_pack(net); np = numel(p);
    m = zeros(np, 1); s = zeros(np, 1); b1 = 0.9; b2 = 0.999; ep = 1e-8;
    n = size(W.A, 1); ny = size(W.C, 1);
    Lw = chol(W.Sw)'; Lv = chol(W.V)'; Lz = chol(W.Sz0 + 1e-12 * eye(n))';
    randn('state', o.seed); hist = NaN(o.steps, 1); ckv = [];
    if ~isfield(o, 'ck'), o.ck = 0; end
    for k = 1:o.steps
        noise.w = reshape(Lw * randn(n, o.Bc * o.T), n, o.Bc, o.T);
        noise.v = reshape(Lv * randn(ny, o.Bc * o.T), ny, o.Bc, o.T);
        W.z0 = Lz * randn(n, o.Bc);
        [Lk, g] = vt_mlp_loss(p, unpack, W, noise);
        if ~isfinite(Lk) || any(~isfinite(g)), hist(k) = Lk; continue; end
        gn = norm(g); if gn > o.clip, g = g * (o.clip / gn); end
        lr = o.lr1 + 0.5 * (o.lr0 - o.lr1) * (1 + cos(pi * (k - 1) / o.steps));
        m = b1 * m + (1 - b1) * g; s = b2 * s + (1 - b2) * g .^ 2;
        p = p - lr * (m / (1 - b1 ^ k)) ./ (sqrt(s / (1 - b2 ^ k)) + ep);
        hist(k) = Lk;
        if o.ck > 0 && mod(k, o.ck) == 0
            st = randn('state');
            ev = vt_mlp_eval(unpack(p), W, W, struct('Bc', 32, 'T', 1400, 'tb', 200, 'seed', 77));
            ckv(end + 1, :) = [k, ev.ex_id, ev.se_id]; randn('state', st);
        end
    end
    net = unpack(p); hist = struct('loss', hist, 'ck', ckv);
end
