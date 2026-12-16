function R = mg_exp_lift()
%MG_EXP_LIFT  Proposition 1: a diffusing clay layer is exactly a set of compartments.
%
%   A clay layer of thickness ell is solved by finite differences (400 nodes, matrix exponential) and
%   compared with (a) the full modal series of the lift (2000 compartments) and (b) its truncations to
%   K = 1, 2, 3 compartments with the rest lumped into the aquifer storage. Two cases:
%     step    the aquifer head steps from 0 to 1 m with the clay at rest (volume taken up by the clay);
%     legacy  the aquifer head stays at 0 and the clay starts with the head deficit g0 = -zeta/ell left by
%             an earlier drawdown (volume returned to the aquifer); the initial values of the compartments
%             are the projections of g0 (the legacy).
%   The truncation error is checked against the bound of Proposition 1(ii). The same checks are made for a
%   clay whose far face is held at a fixed head (an open, leaky cover): there the water taken from the
%   aquifer is a steady leakage plus compartments of total capacity S'/3. Writes out/lift.mat.

    mg_setup(); P = mg_par();
    ell = P.clay_ell; Ss = P.clay_Ss; Kv = P.clay_Kv; D = Kv / Ss; Sp = Ss * ell;
    J = 2000; c = mg_clay(ell, Ss, Kv, J);
    a = c.a(:); s = c.s(:);
    % finite differences: nodes zeta_i = i dz (i = 1..M), Dirichlet at 0, Neumann at ell (ghost node)
    M = 400; dz = ell / M;
    Lfd = (diag(-2 * ones(M, 1)) + diag(ones(M-1, 1), 1) + diag(ones(M-1, 1), -1)) / dz^2;
    Lfd(M, M-1) = 2 / dz^2;
    wq = dz * ones(M, 1); wq(M) = dz / 2;                       % trapezoid weights (node 0 carries h)
    t = [0, logspace(log10(1e-3 / P.a1), log10(4 / P.a1), 120)];
    zeta = (1:M)' * dz;
    % ---- step: g = 1 + w, w(0) = -1 in the clay
    w0 = -ones(M, 1);
    Vfd = zeros(size(t)); Vser = Vfd;
    for i = 1:numel(t)
        w = expm(D * Lfd * t(i)) * w0;
        Vfd(i) = Ss * (dz / 2 * 1 + wq' * (1 + w));               % node 0 holds g = h = 1
        Vser(i) = Sp - sum(s .* exp(-a * t(i)));
    end
    R.step.err_fd_series = max(abs(Vfd(2:end) - Vser(2:end))) / Sp;
    for K = 1:3
        VK = Sp - (s(1:K)' * exp(-a(1:K) * t));
        epsK = 1 - (8 / pi^2) * sum(1 ./ (2 * (1:K) - 1).^2);
        bound = Sp * epsK * exp(-a(K+1) * t);
        tail = s(K+1:end)' * exp(-a(K+1:end) * t);              % Vser - VK, summed without cancellation
        R.step.(sprintf('K%d', K)) = struct('eps', epsK, 'max_err', max(tail) / Sp, ...
            'max_ratio_to_bound', max(tail ./ bound));
        R.step.(sprintf('VK%d', K)) = VK / Sp;
    end
    R.step.t = t; R.step.Vfd = Vfd / Sp; R.step.Vser = Vser / Sp;
    % ---- legacy: h = 0, clay starts at g0 = -zeta/ell
    g0 = -zeta / ell;
    mu = (2 * (1:J)' - 1) * pi / (2 * ell);
    beta = 4 ./ ((2 * (1:J)' - 1) * pi);
    wj = (2 / ell) * (sin(mu * zeta') * (wq .* g0));            % projections (quadrature)
    hj_quad = wj ./ beta;
    hj = -((-1).^((1:J)' + 1)) .* 2 ./ ((2 * (1:J)' - 1) * pi);  % closed form
    R.legacy.hj_closed = hj(1:5)'; R.legacy.hj_quad = hj_quad(1:5)';
    R.legacy.V0 = sum(s .* hj) / Sp;                             % -1/2 exactly
    Vfd = zeros(size(t)); Vser = Vfd;
    for i = 1:numel(t)
        w = expm(D * Lfd * t(i)) * g0;
        Vfd(i) = Ss * (wq' * w);
        Vser(i) = sum(s .* hj .* exp(-a * t(i)));
    end
    R.legacy.err_fd_series = max(abs(Vfd - Vser)) / Sp;
    for K = 1:3
        VK = (s(1:K) .* hj(1:K))' * exp(-a(1:K) * t);
        bound = sum(s(K+1:end) .* abs(hj(K+1:end))) * exp(-a(K+1) * t);
        tail = abs((s(K+1:end) .* hj(K+1:end))' * exp(-a(K+1:end) * t));
        R.legacy.(sprintf('K%d', K)) = struct('max_err', max(tail) / Sp, ...
            'max_ratio_to_bound', max(tail ./ bound), 'share_kept', abs(VK(1) / Vser(1)));
        R.legacy.(sprintf('VK%d', K)) = VK / Sp;
    end
    R.legacy.t = t; R.legacy.Vfd = Vfd / Sp; R.legacy.Vser = Vser / Sp;
    % ---------------------------------------------------------------- open far face (a leaky cover)
    Jo = 20000;                                                 % the open series converges like 1/j^2
    co = mg_clay(ell, Ss, Kv, Jo, 'open'); ao = co.a(:); so = co.s(:); c0 = co.c0;
    Mo = 400; dzo = ell / Mo; ni = Mo - 1;                      % interior nodes 1..Mo-1, g(0) = h, g(ell) = 0
    Lo = (diag(-2 * ones(ni, 1)) + diag(ones(ni-1, 1), 1) + diag(ones(ni-1, 1), -1)) / dzo^2;
    Ao = zeros(ni + 2); Ao(1:ni, 1:ni) = D * Lo; Ao(1, ni + 2) = D / dzo^2;     % state (g, I, h)
    Ao(ni + 1, ni) = Kv / dzo;                                  % I = water leaving through the far face
    zo = (1:ni)' * dzo;
    run = @(x0) cell2mat(arrayfun(@(tt) expm(Ao * tt) * x0, t, 'UniformOutput', false));
    % step: h = 1, clay at rest; Q(t) = water taken from the aquifer = c0 t + sum_j s_j (1 - e^{-a_j t})
    X = run([zeros(ni, 1); 0; 1]);
    Qfd = Ss * dzo / 2 + Ss * dzo * sum(X(1:ni, :), 1) + X(ni + 1, :);    % node 0 holds g = h = 1
    Qfd(1) = 0;
    Qser = c0 * t + so' * (1 - exp(-ao * t));
    R.open.step_err = max(abs(Qfd - Qser)) / co.total;
    R.open.step_Qfd = (Qfd - c0 * t) / co.total; R.open.step_Qser = (Qser - c0 * t) / co.total;
    for K = 1:4
        epsK = 1 - (6 / pi^2) * sum(1 ./ (1:K).^2);
        tail = so(K+1:end)' * exp(-ao(K+1:end) * t);
        bound = co.total * epsK * exp(-ao(K+1) * t);
        R.open.(sprintf('K%d', K)) = struct('eps', epsK, 'max_err', max(tail) / co.total, ...
            'max_ratio_to_bound', max(tail ./ bound));
    end
    % legacy: h = 0, the clay starts with the deficit g0 = -(1 - zeta/ell)^2 left by an earlier drawdown;
    % compartments start at h_j(0) = -(1 - 2 (1 - (-1)^j) / (j pi)^2)
    g0 = -(1 - zo / ell).^2;
    X = run([g0; 0; 0]);
    Qfd = Ss * dzo / 2 + Ss * dzo * sum(X(1:ni, :) - g0, 1) + X(ni + 1, :);  % node 0 drops from -1 to h = 0
    Qfd(1) = 0;
    jj = (1:Jo)';
    hjo = -(1 - 2 * (1 - (-1).^jj) ./ (jj * pi).^2);
    wq_o = (2 / ell) * (sin(jj(1:5) * pi * zo' / ell) * (dzo * g0));
    Qser = so' * ((-hjo) .* (1 - exp(-ao * t)));
    R.open.legacy_err = max(abs(Qfd - Qser)) / co.total;
    R.open.hj_closed = hjo(1:5)'; R.open.hj_quad = (wq_o ./ co.beta(1:5)')';
    R.open.total = co.total / Sp; R.open.c0 = c0; R.open.a = ao(1:4)'; R.open.s = so(1:4)' / Sp;
    R.open.t = t; R.open.Qfd = Qfd / co.total; R.open.Qser = Qser / co.total;
    R.clay = struct('ell', ell, 'Ss', Ss, 'Kv', Kv, 'D', D, 'Sp', Sp, 'a', a(1:4)', 's', s(1:4)', ...
                    'horizon', 1 / (2 * a(1)), 'eps3', 1 - (8 / pi^2) * sum(1 ./ [1 3 5].^2));
    % identifiability: the kernel of three compartments and the residues of its Laplace transform
    R.kernel_rates = a(1:3)'; R.kernel_weights = (s(1:3) .* a(1:3).^2)';
    save(fullfile(fileparts(mfilename('fullpath')), 'out', 'lift.mat'), 'R');
    fprintf('lift: FD vs series step %.2e legacy %.2e | K=3 step err %.4f (ratio to bound %.3f) | legacy V0 %.4f\n', ...
        R.step.err_fd_series, R.legacy.err_fd_series, R.step.K3.max_err, R.step.K3.max_ratio_to_bound, R.legacy.V0);
    fprintf('open face: FD vs series step %.2e legacy %.2e | h_j closed %s quadrature %s\n', R.open.step_err, ...
        R.open.legacy_err, mat2str(R.open.hj_closed, 5), mat2str(R.open.hj_quad, 5));
    for K = 1:4
        fprintf('   K=%d eps %.4f max err %.4f ratio to bound %.3f\n', K, R.open.(sprintf('K%d', K)).eps, ...
            R.open.(sprintf('K%d', K)).max_err, R.open.(sprintf('K%d', K)).max_ratio_to_bound);
    end
end
