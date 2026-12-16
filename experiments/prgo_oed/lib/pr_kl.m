function [Rd, p, a, info] = pr_kl(Q, S, pi0, delta)
%PR_KL  Robust risk of the sensors S when the weights of the K priors lie in a Kullback-Leibler ball.
%   [Rd, p, a, info] = PR_KL(Q, S, pi0, delta) returns
%       Rd = max { v(S; sum_k p(k)*M_k) : KL(p || pi0) <= delta },
%   computed from the dual  min_{a, t>0}  t*log(sum_k pi0(k)*exp(r_k(a)/t)) + t*delta,  which is convex in (a, t).
%   p is the least-favourable weight vector, p(k) proportional to pi0(k)*exp(r_k(a)/t), and a the weights of
%   the robust estimate. delta = 0 gives the Bayes design value for the averaged prior; when delta is at
%   least KL(lam* || pi0), with lam* the least-favourable mixture of PR_MINIMAX, the result is the minimax risk.
%   info.dual and info.primal are the two values (equal at the optimum), info.kl = KL(p || pi0), info.t = t.
    S = S(:)'; pi0 = pi0(:)' / sum(pi0); K = Q.K;
    if delta <= 0
        p = pi0; [Rd, a] = pr_bayes(Q, S, p);
        info = struct('dual', Rd, 'primal', Rd, 'kl', 0, 't', inf); return
    end
    [Rm, lm, am] = pr_minimax(Q, S, 1e-12);
    klm = kl(lm, pi0);
    if klm <= delta
        Rd = Rm; p = lm; a = am; info = struct('dual', Rm, 'primal', Rm, 'kl', klm, 't', 0); return
    end
    [~, a0] = pr_bayes(Q, S, pi0); r0 = pr_risks(Q, S, a0);
    sc = max(max(r0) - min(r0), 1e-12 * max(r0));
    lo = log(1e-6); hi = log(1e6); gr = (sqrt(5) - 1) / 2;
    x1 = hi - gr * (hi - lo); x2 = lo + gr * (hi - lo);
    [f1, a1] = dualval(Q, S, pi0, delta, exp(x1) * sc, a0); [f2, a2] = dualval(Q, S, pi0, delta, exp(x2) * sc, a0);
    for q = 1:90
        if f1 < f2
            hi = x2; x2 = x1; f2 = f1; a2 = a1; x1 = hi - gr * (hi - lo);
            [f1, a1] = dualval(Q, S, pi0, delta, exp(x1) * sc, a1);
        else
            lo = x1; x1 = x2; f1 = f2; a1 = a2; x2 = lo + gr * (hi - lo);
            [f2, a2] = dualval(Q, S, pi0, delta, exp(x2) * sc, a2);
        end
    end
    t = exp(0.5 * (lo + hi)) * sc; [fd, a] = dualval(Q, S, pi0, delta, t, a1);
    r = pr_risks(Q, S, a); z = log(pi0) + r / t; z = z - max(z); p = exp(z); p = p / sum(p);
    Rd = pr_bayes(Q, S, p);
    info = struct('dual', fd, 'primal', Rd, 'kl', kl(p, pi0), 't', t);
end

function d = kl(p, q)
    i = p > 0; d = sum(p(i) .* log(p(i) ./ q(i)));
end

function [f, a] = dualval(Q, S, pi0, delta, t, a)
% min over a of t*log(sum_k pi0(k)*exp(r_k(a)/t)) + t*delta by damped Newton steps.
    k = numel(S); K = Q.K; N = diag(Q.gn(S));
    f = obj(Q, S, pi0, delta, t, a);
    for it = 1:200
        r = pr_risks(Q, S, a); z = log(pi0) + r / t; z = z - max(z); w = exp(z); w = w / sum(w);
        g = zeros(k, 1); H = zeros(k); Gk = zeros(k, K);
        for j = 1:K
            Hj = 2 * (N + Q.A(S, S, j)); gj = Hj * a - 2 * Q.b(S, j);
            Gk(:, j) = gj; g = g + w(j) * gj; H = H + w(j) * Hj;
        end
        D = bsxfun(@minus, Gk, g); H = H + (D .* repmat(w, k, 1)) * D' / t;
        d = -H \ g; dec = -g' * d;
        if dec <= 1e-28 * max(abs(f), realmin), break; end
        st = 1;
        while true
            an = a + st * d; fn = obj(Q, S, pi0, delta, t, an);
            if fn <= f - 1e-4 * st * dec || st < 1e-12, break; end
            st = st / 2;
        end
        if fn >= f, break; end
        a = an; f = fn;
    end
end

function f = obj(Q, S, pi0, delta, t, a)
    r = pr_risks(Q, S, a); z = log(pi0) + r / t; zm = max(z);
    f = t * (zm + log(sum(exp(z - zm)))) + t * delta;
end
