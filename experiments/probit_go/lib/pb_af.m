function out = pb_af(cmd, A, varargin)
%PB_AF  The exact filter of Theorem 5: a Kalman filter for the state and the latent values of the censored
%samples together, the truncation applied only when the law of the state is asked for.
%
%   A = PB_AF('init', m0, P0)                 state x ~ N(m0, P0), no latent value yet;
%   A = PB_AF('predict', A, F, Qd)            x <- F x + w, w ~ N(0, Qd); the latent values do not move;
%   A = PB_AF('read', A, H, y, R)             linear readings y = H x + e, e ~ N(0, R);
%   A = PB_AF('add', A, g, s2, lo, hi, age, tag)
%                                             a censored, classed or binary sample: the latent value
%                                             v = g x + nu, nu ~ N(0, s2), known to lie in [lo, hi];
%   Q = PB_AF('query', A, opt)                the exact law of x given every reading and event (PB_POST
%                                             fields: m, S, mv, Sv, B, Sw, Cxv, tm, mean, cov, logp, lo, hi);
%   A = PB_AF('fold', A, idx, opt)            assumed density for the latent values idx: the Gaussian law
%                                             of the state and of the other latent values is replaced by one
%                                             with the exact mean and covariance given the events of idx,
%                                             and idx leave the list (the windowed filter, Sect. 3.7);
%   A = PB_AF('prune', A, eps)                drops the events whose probability under the current Gaussian
%                                             law exceeds 1 - eps (Lemma 3: the law of x changes by at most
%                                             eps / Pr{other events} in total variation); A.npruned = number
%                                             dropped.
%   The vector carried is (x, v_1, ..., v_q): its mean A.m and covariance A.C are those of the Gaussian law
%   given the linear readings only (the events are not applied), so that every step is a Kalman step.
%   A.lo, A.hi, A.age, A.tag describe the events; A.loglin accumulates the log density of the linear
%   readings and of the folded events.

    switch cmd
        case 'init'
            m0 = A; P0 = varargin{1};
            out = struct('m', m0(:), 'C', P0, 'N', numel(m0), 'lo', zeros(0, 1), 'hi', zeros(0, 1), ...
                         'age', zeros(0, 1), 'tag', zeros(0, 1), 'loglin', 0);
        case 'predict'
            F = varargin{1}; Qd = varargin{2}; N = A.N; x = 1:N;
            A.m(x) = F * A.m(x);
            A.C(x, :) = F * A.C(x, :);
            A.C(:, x) = A.C(:, x) * F';
            A.C(x, x) = A.C(x, x) + Qd;
            A.C = 0.5 * (A.C + A.C');
            out = A;
        case 'read'
            H = varargin{1}; y = varargin{2}; R = varargin{3};
            if isempty(H), out = A; return; end
            nt = numel(A.m);
            Ha = [H, zeros(size(H, 1), nt - A.N)];
            Sy = Ha * A.C * Ha' + R; Sy = 0.5 * (Sy + Sy');
            r = y(:) - Ha * A.m;
            Ly = chol(Sy, 'lower'); a = Ly \ r;
            A.loglin = A.loglin - 0.5 * (a' * a) - sum(log(diag(Ly))) - 0.5 * numel(r) * log(2 * pi);
            K = (A.C * Ha') / Sy;
            IKH = eye(nt) - K * Ha;
            A.m = A.m + K * r;
            A.C = IKH * A.C * IKH' + K * R * K'; A.C = 0.5 * (A.C + A.C');
            out = A;
        case 'add'
            g = varargin{1}; s2 = varargin{2}; lo = varargin{3}; hi = varargin{4};
            age = varargin{5}; tag = varargin{6};
            ga = [g(:)', zeros(1, numel(A.m) - A.N)];
            c = A.C * ga';
            A.m = [A.m; ga * A.m];
            A.C = [A.C, c; c', ga * c + s2];
            A.lo = [A.lo; lo]; A.hi = [A.hi; hi]; A.age = [A.age; age]; A.tag = [A.tag; tag];
            out = A;
        case 'query'
            opt = struct(); if numel(varargin) >= 1, opt = varargin{1}; end
            N = A.N; x = 1:N; v = N + 1:numel(A.m);
            Q.m = A.m(x); Q.S = A.C(x, x);
            Q.mv = A.m(v); Q.Sv = A.C(v, v); Q.Cxv = A.C(x, v);
            Q.lo = A.lo; Q.hi = A.hi; Q.loglin = A.loglin;
            q = numel(v);
            if q == 0
                Q.B = zeros(N, 0); Q.Sw = Q.S; Q.tm = pb_tmvn(zeros(0, 1), zeros(0), zeros(0, 1), zeros(0, 1));
                Q.mean = Q.m; Q.cov = Q.S; Q.logp = 0; Q.logZ = A.loglin; out = Q; return
            end
            Q.B = Q.Cxv / Q.Sv;
            Q.Sw = Q.S - Q.B * Q.Cxv'; Q.Sw = 0.5 * (Q.Sw + Q.Sw');
            Q.tm = pb_tmvn(Q.mv, Q.Sv, Q.lo, Q.hi, opt);
            Q.mean = Q.m + Q.B * (Q.tm.mean - Q.mv);
            Q.cov = Q.Sw + Q.B * Q.tm.cov * Q.B'; Q.cov = 0.5 * (Q.cov + Q.cov');
            Q.logp = Q.tm.logp; Q.logZ = A.loglin + Q.tm.logp;
            out = Q;
        case 'fold'
            idx = varargin{1}; opt = struct(); if numel(varargin) >= 2, opt = varargin{2}; end
            if isempty(idx), out = A; return; end
            N = A.N; q = numel(A.lo);
            J = N + idx(:)'; keep = setdiff(1:numel(A.m), J);
            T = pb_tmvn(A.m(J), A.C(J, J), A.lo(idx), A.hi(idx), opt);
            Bz = A.C(keep, J) / A.C(J, J);
            mz = A.m(keep) + Bz * (T.mean - A.m(J));
            Cz = A.C(keep, keep) - Bz * A.C(J, keep) + Bz * T.cov * Bz';
            A.m = mz; A.C = 0.5 * (Cz + Cz');
            rest = setdiff(1:q, idx);
            A.lo = A.lo(rest); A.hi = A.hi(rest); A.age = A.age(rest); A.tag = A.tag(rest);
            A.loglin = A.loglin + T.logp;
            out = A;
        case 'prune'
            ep = varargin{1}; N = A.N; q = numel(A.lo);
            A.npruned = 0;
            if q == 0, out = A; return; end
            v = N + (1:q);
            sd = sqrt(diag(A.C(v, v)));
            al = (A.lo - A.m(v)) ./ sd; be = (A.hi - A.m(v)) ./ sd;
            pout = mg_ncdf(al) + mg_ncdf(-be);           % probability outside the box
            drop = pout < ep;
            keep = [1:N, N + find(~drop)'];
            A.m = A.m(keep); A.C = A.C(keep, keep);
            A.lo = A.lo(~drop); A.hi = A.hi(~drop); A.age = A.age(~drop); A.tag = A.tag(~drop);
            A.npruned = sum(drop);
            out = A;
        otherwise
            error('pb_af: unknown command %s', cmd);
    end
end
