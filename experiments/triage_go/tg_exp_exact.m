function R = tg_exp_exact()
%TG_EXP_EXACT  Experiment E9: the exact posterior and the exact correction (Proposition 2 and Lemma 1).
%
%   The test aquifer with the states of the sensor faults (four piezometers), read daily for n = 30 days;
%   six anomalies: a storm with onset on day 6 (h), a drought (day 4), an abstraction step (day 8), an
%   offset of P1 (day 10), a drift of P3 (day 5) and a spike of P2 (day 12), with the prior variances of
%   TG_PRIORS. An event or a fault with a state jumps after reading tau - 1, so that its effect on the
%   state is G_tau = F e and G_k = F G_(k-1); a spike changes reading tau only. 200 sets of data are drawn
%   from the batch law with a storm of 0.5 m and an offset of P1 of 0.05 m added.
%   X1  Proposition 2: log B and the posterior mean and variance of the amplitude of every anomaly, from
%       the Kalman filter (z and q accumulated from whitened innovations and innovation signatures), against
%       the ratio of the two Gaussian densities of the batch law, each computed from its own Cholesky factor
%       (no determinant lemma, no Sherman-Morrison formula).
%   X2  Lemma 1(i): the law of the state on every day k >= tau given the readings up to day k under each
%       anomaly, from Eq. (correct), against a Kalman filter that carries the amplitude as an extra state
%       with prior N(0, s^2) and reads it through the signature f_k.
%   X3  Lemma 1(ii): the filter is corrected for the storm h on day k_h = 15, every other anomaly g is
%       conditioned by Eq. (condition), and the filter goes on to day n with the corrected state and
%       covariance. The Bayes factor of "h and g" against "h alone" and the law of the state on day n under
%       "h and g" are compared with the batch densities with two anomalies and with a Kalman filter that
%       carries both amplitudes as states.
%   Writes out/exact.mat.

    here = tg_setup(); P = tg_par(); tic;
    lg = fopen(fullfile(here, 'out', 'log_exact.txt'), 'w');
    say = @(varargin) fprintf_both(lg, varargin{:});
    randn('seed', 90);
    Z = tg_system(P, struct('sensors', true));
    F = Z.F; H = Z.H; Qd = Z.Qd; Rn = diag(Z.sig.^2); N = Z.N; m = Z.m; P0 = Z.P0;
    n = 30; kh = 15; ntw = 200;
    % ------------------------------------------------------------------------------------------- anomalies
    an = struct('name', {'storm', 'drought', 'step', 'offset P1', 'drift P3', 'spike P2'}, ...
                'type', {'surge', 'drought', 'Ejump', 'offset', 'drift', 'spike'}, ...
                'state', {Z.j.surge, Z.j.drought, Z.j.E, Z.j.b(1), Z.j.d(3), 0}, ...
                'sensor', {0, 0, 0, 1, 3, 2}, 'tau', {6, 4, 8, 10, 5, 12});
    J = numel(an); Dk.type = {an.type}; [~, s2] = tg_priors(P, Dk);
    E = zeros(N, J); spk = zeros(m, J);
    for j = 1:J
        if an(j).state > 0, E(an(j).state, j) = 1; else, spk(an(j).sensor, j) = 1; end
    end
    tau = [an.tau];
    % state signatures G (N-by-J-by-n) and data signatures f (n*m-by-J)
    G = zeros(N, J, n); f = zeros(n * m, J); g = zeros(N, J);
    for k = 1:n
        g = F * g; g(:, tau == k) = F * E(:, tau == k);
        G(:, :, k) = g;
        fk = H * g; fk(:, tau == k) = fk(:, tau == k) + spk(:, tau == k);
        f((k - 1) * m + (1:m), :) = fk;
    end
    B = mg_batch(F, Qd, H, Z.sig, P0, n); Sig = 0.5 * (B.S + B.S'); L = chol(Sig, 'lower');
    a_true = zeros(J, 1); a_true(1) = 0.5; a_true(4) = 0.05;
    Y = L * randn(n * m, ntw) + f * a_true;
    % ------------------------------------------------------------------------------- X1: Proposition 2
    lB_kf = zeros(J, ntw); mu_kf = zeros(J, ntw); va_kf = zeros(J, 1);
    lB_b = zeros(J, ntw); mu_b = zeros(J, ntw); va_b = zeros(J, 1);
    for t = 1:ntw
        K1 = kfrun(Y(:, t), n);
        den = 1 + s2(:) .* K1.q(:);
        lB_kf(:, t) = -0.5 * log(den) + 0.5 * (s2(:) ./ den) .* K1.z(:).^2;
        mu_kf(:, t) = (s2(:) ./ den) .* K1.z(:); va_kf = s2(:) ./ den;
    end
    ld0 = 2 * sum(log(diag(L))); r0 = L \ Y; qf0 = sum(r0.^2, 1);
    for j = 1:J
        Sj = Sig + s2(j) * f(:, j) * f(:, j)'; Lj = chol(0.5 * (Sj + Sj'), 'lower');
        rj = Lj \ Y; uj = Lj \ f(:, j);
        lB_b(j, :) = -0.5 * (2 * sum(log(diag(Lj))) - ld0) - 0.5 * (sum(rj.^2, 1) - qf0);
        mu_b(j, :) = s2(j) * (uj' * rj); va_b(j) = s2(j) - s2(j)^2 * (uj' * uj);
    end
    R.X1.logB_err = max(abs(lB_kf - lB_b), [], 2)';
    R.X1.logB_range = [min(lB_b, [], 2), max(lB_b, [], 2)];
    R.X1.mean_err = (max(abs(mu_kf - mu_b), [], 2) ./ sqrt(va_b))';
    R.X1.var_err = (abs(va_kf - va_b) ./ va_b)';
    for j = 1:J
        say('X1 %-10s s %.3g: log B in [%.3g, %.3g]; filter against batch densities: |d log B| %.1e, |d mean|/sd %.1e, d var/var %.1e\n', ...
            an(j).name, sqrt(s2(j)), R.X1.logB_range(j, 1), R.X1.logB_range(j, 2), R.X1.logB_err(j), ...
            R.X1.mean_err(j), R.X1.var_err(j));
    end
    % ------------------------------------------------------------------------------- X2: Lemma 1(i)
    nt2 = 20; em = zeros(1, J); ec = zeros(1, J);
    for t = 1:nt2
        K1 = kfrun(Y(:, t), n);
        for j = 1:J
            A = kfaug(Y(:, t), n, j);
            for k = tau(j):n
                kap = s2(j) / (1 + s2(j) * K1.qk(k, j));
                dG = G(:, j, k) - K1.Jk(:, j, k);
                mL = K1.xk(:, k) + dG * kap * K1.zk(k, j);
                CL = K1.Ck(:, :, k) + kap * (dG * dG');
                T = [eye(N), G(:, j, k)];
                mA = T * A.xk(:, k); CA = T * A.Ck(:, :, k) * T';
                sd = sqrt(max(diag(CA), 1e-300)); act = diag(CA) > 1e-12 * max(diag(CA));
                em(j) = max(em(j), max(abs(mL(act) - mA(act)) ./ sd(act)));
                ec(j) = max(ec(j), norm(CL - CA, 'fro') / norm(CA, 'fro'));
            end
        end
    end
    R.X2.mean_err = em; R.X2.cov_err = ec; R.X2.nt = nt2;
    for j = 1:J
        say('X2 %-10s days %d to %d, %d data sets: state law of Eq. (correct) against the filter with the amplitude as a state: |d mean|/sd %.1e, ||d C||/||C|| %.1e\n', ...
            an(j).name, tau(j), n, nt2, em(j), ec(j));
    end
    % ------------------------------------------------------------------------------- X3: Lemma 1(ii)
    h = 1; oth = 2:J;
    eB = zeros(1, J); emx = zeros(1, J); ecx = zeros(1, J); lB2 = zeros(J, ntw);
    Sh = Sig + s2(h) * f(:, h) * f(:, h)'; Lh = chol(0.5 * (Sh + Sh'), 'lower'); ldh = 2 * sum(log(diag(Lh)));
    rh = Lh \ Y; qfh = sum(rh.^2, 1);
    for t = 1:ntw
        C3 = kfcorr(Y(:, t), n, h, kh);
        for j = oth
            den = 1 + s2(j) * C3.q(j);
            lB2(j, t) = -0.5 * log(den) + 0.5 * s2(j) * C3.z(j)^2 / den;
        end
        if t <= nt2
            for j = oth
                A = kfaug(Y(:, t), n, [h j]);
                kap = s2(j) / (1 + s2(j) * C3.q(j));
                dG = G(:, j, n) - C3.J(:, j);
                mL = C3.x + dG * kap * C3.z(j); CL = C3.C + kap * (dG * dG');
                T = [eye(N), G(:, h, n), G(:, j, n)];
                mA = T * A.xk(:, n); CA = T * A.Ck(:, :, n) * T';
                sd = sqrt(max(diag(CA), 1e-300)); act = diag(CA) > 1e-12 * max(diag(CA));
                emx(j) = max(emx(j), max(abs(mL(act) - mA(act)) ./ sd(act)));
                ecx(j) = max(ecx(j), norm(CL - CA, 'fro') / norm(CA, 'fro'));
            end
        end
    end
    for j = oth
        S2 = Sh + s2(j) * f(:, j) * f(:, j)'; L2 = chol(0.5 * (S2 + S2'), 'lower');
        r2 = L2 \ Y;
        lb = -0.5 * (2 * sum(log(diag(L2))) - ldh) - 0.5 * (sum(r2.^2, 1) - qfh);
        eB(j) = max(abs(lB2(j, :) - lb));
    end
    R.X3.logB_err = eB(oth); R.X3.mean_err = emx(oth); R.X3.cov_err = ecx(oth); R.X3.kh = kh;
    for j = oth
        say('X3 storm accepted on day %d, then %-10s: Bayes factor of both against the storm alone |d log B| %.1e; state on day %d |d mean|/sd %.1e, ||d C||/||C|| %.1e\n', ...
            kh, an(j).name, eB(j), n, emx(j), ecx(j));
    end
    R.names = {an.name}; R.tau = tau; R.s = sqrt(s2); R.n = n; R.ntw = ntw;
    R.worst = [max(R.X1.logB_err), max([R.X1.mean_err, R.X1.var_err]), max([R.X2.mean_err, R.X2.cov_err]), ...
               max(R.X3.logB_err), max([R.X3.mean_err, R.X3.cov_err])];
    R.seconds = toc; say('largest differences: X1 log B %.1e, moments %.1e | X2 %.1e | X3 log B %.1e, state %.1e | total %.0f s\n', ...
                         R.worst, R.seconds); fclose(lg);
    save(fullfile(here, 'out', 'exact.mat'), 'R');

    % ---------------------------------------------------------------------------------------- filters
    function K1 = kfrun(y, nd)
        % Kalman filter of the normal model with the innovation signatures of the anomalies (Eq. innovsig)
        x = zeros(N, 1); C = P0; Jr = zeros(N, J); z = zeros(1, J); Q = zeros(J);
        K1.xk = zeros(N, nd); K1.Ck = zeros(N, N, nd); K1.Jk = zeros(N, J, nd); K1.zk = zeros(nd, J); K1.qk = zeros(nd, J);
        for k = 1:nd
            x = F * x; C = F * C * F' + Qd; C = 0.5 * (C + C');
            S = H * C * H' + Rn; S = 0.5 * (S + S'); K = (C * H') / S; Lk = chol(S, 'lower');
            rows = (k - 1) * m + (1:m);
            Jp = F * Jr; d = f(rows, :) - H * Jp; Jr = Jp + K * d;
            nu = y(rows) - H * x; w = Lk \ nu; dw = Lk \ d;
            z = z + w' * dw; Q = Q + dw' * dw;
            x = x + K * nu; C = C - K * H * C; C = 0.5 * (C + C');
            K1.xk(:, k) = x; K1.Ck(:, :, k) = C; K1.Jk(:, :, k) = Jr; K1.zk(k, :) = z; K1.qk(k, :) = diag(Q)';
        end
        K1.z = z; K1.q = diag(Q)'; K1.Q = Q;
    end

    function A = kfaug(y, nd, js)
        % Kalman filter of the state of the normal model and the amplitudes js, read through f
        na = numel(js); Fa = blkdiag(F, eye(na)); Qa = blkdiag(Qd, zeros(na));
        x = zeros(N + na, 1); C = blkdiag(P0, diag(s2(js)));
        A.xk = zeros(N + na, nd); A.Ck = zeros(N + na, N + na, nd);
        for k = 1:nd
            rows = (k - 1) * m + (1:m);
            Ha = [H, f(rows, js)];
            x = Fa * x; C = Fa * C * Fa' + Qa; C = 0.5 * (C + C');
            S = Ha * C * Ha' + Rn; S = 0.5 * (S + S'); K = (C * Ha') / S;
            x = x + K * (y(rows) - Ha * x); C = C - K * Ha * C; C = 0.5 * (C + C');
            A.xk(:, k) = x; A.Ck(:, :, k) = C;
        end
    end

    function C3 = kfcorr(y, nd, hh, kacc)
        % the filter of kfrun, corrected for hh on day kacc by Lemma 1(i), the other anomalies conditioned
        % on hh by Lemma 1(ii), and continued with the corrected state and covariance
        x = zeros(N, 1); C = P0; Jr = zeros(N, J); z = zeros(1, J); Q = zeros(J); live = true(1, J);
        for k = 1:nd
            x = F * x; C = F * C * F' + Qd; C = 0.5 * (C + C');
            S = H * C * H' + Rn; S = 0.5 * (S + S'); K = (C * H') / S; Lk = chol(S, 'lower');
            rows = (k - 1) * m + (1:m);
            Jp = F * Jr; d = f(rows, :) - H * Jp; Jr = Jp + K * d;
            nu = y(rows) - H * x; w = Lk \ nu; dw = Lk \ d;
            z = z + w' * dw; Q = Q + dw' * dw;
            x = x + K * nu; C = C - K * H * C; C = 0.5 * (C + C');
            if k == kacc
                kap = s2(hh) / (1 + s2(hh) * Q(hh, hh));
                dG = G(:, hh, k) - Jr(:, hh);
                x = x + dG * kap * z(hh); C = C + kap * (dG * dG');
                o = find(live & (1:J) ~= hh);
                Jr(:, o) = Jr(:, o) + dG * kap * Q(hh, o);
                z(o) = z(o) - kap * Q(o, hh)' * z(hh);
                Q(o, o) = Q(o, o) - kap * Q(o, hh) * Q(hh, o);
                live(hh) = false; Jr(:, hh) = 0; z(hh) = 0; Q(hh, :) = 0; Q(:, hh) = 0;
            end
        end
        C3.x = x; C3.C = C; C3.J = Jr; C3.z = z; C3.q = diag(Q)';
    end
end

function fprintf_both(fid, varargin)
    fprintf(varargin{:}); fprintf(fid, varargin{:});
end
