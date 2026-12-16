function [th, info] = yg_mle(Y, Qp, P, kind, th0, A0, B0, C, V, t0)
%YG_MLE  Maximum likelihood (pumping as a forcing) by Fisher scoring with backtracking; Levenberg-Marquardt
%   continuation when scoring stalls. Returns the estimate and convergence information.
    th = th0(:); np = numel(th);
    [f, gr, Hg, ok] = yg_datanll(th, Y, Qp, P, kind, A0, B0, C, V, t0);
    info.it = 0; info.method = 'scoring'; info.ok = ok;
    if ~ok, info.ok = false; return; end
    for it = 1:200
        step = -(Hg + 1e-10 * eye(np)) \ gr;
        lam = 1; acc = false;
        for ls = 1:40
            tn = th + lam * step;
            [fn, gn, Hn, okn] = yg_datanll(tn, Y, Qp, P, kind, A0, B0, C, V, t0);
            if okn && fn <= f + 1e-4 * lam * (gr' * step)
                acc = true; break;
            end
            lam = lam / 2;
        end
        if ~acc, break; end
        dth = norm(tn - th, inf);
        th = tn; f = fn; gr = gn; Hg = Hn;
        info.it = it;
        if dth < 1e-10 || norm(gr, inf) < 1e-12, break; end
    end
    info.f = f; info.grad = norm(gr, inf); info.ok = all(isfinite(th)) && info.grad < 1e-6;
    if ~info.ok
        % Levenberg-Marquardt continuation on the Gauss-Newton matrix (no derivative-free fallback)
        mu = 1e-3 * max(1, max(abs(diag(Hg))));
        for it2 = 1:300
            step = -(Hg + mu * diag(max(diag(Hg), 1e-12))) \ gr;
            tn = th + step;
            [fn, gn, Hn, okn] = yg_datanll(tn, Y, Qp, P, kind, A0, B0, C, V, t0);
            if okn && fn < f
                th = tn; f = fn; gr = gn; Hg = Hn; mu = max(mu / 3, 1e-12);
                if norm(gr, inf) < 1e-9, break; end
            else
                mu = mu * 4; if mu > 1e12, break; end
            end
        end
        info.method = 'levenberg-marquardt'; info.it = info.it + it2; info.f = f; info.grad = norm(gr, inf);
        info.ok = all(isfinite(th)) && info.grad < 1e-6;
    end
end
