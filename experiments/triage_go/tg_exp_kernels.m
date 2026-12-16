function R = tg_exp_kernels()
%TG_EXP_KERNELS  What a storm and a drought write into the heads (Proposition 1 and Corollary 1).
%
%   K1  the half-space kernel: a fine finite-difference aquifer without clay (5 m cells), forced at the sea
%       by an exponential pulse, against the convolution of the closed-form kernel; peak time, peak and
%       energy of the impulse limit against x^2/(6D), vartheta D/x^2 and D/(pi x^2); the bounds vartheta A D/x^2
%       and A^2 D/(pi x^2) for the pulses of the article (A = amplitude times decay time).
%   K2  the clay cover only lowers the response: |H_cover(i w)| <= |H_bare(i w)| on a grid of frequencies
%       for the compartments of the article, and the energy of the response of the testbed (100 m cells,
%       three compartments) against the same testbed without clay.
%   K3  a storm as a free experiment: the Fisher information about the diffusivity D in a storm read by one
%       sensor (finite differences in D on the fine aquifer) against 3 A^2 / (4 pi x^2 D sigma^2 dt).
%   K4  the drought: response of the fine aquifer to a recharge step against
%       (1/S) int_0^t erf(x / (2 sqrt(D u))) du, and the witness radius sqrt(vartheta A D / sigma).
%   Writes out/kernels.mat.

    here = tg_setup(); P = tg_par(); tic;
    lg = fopen(fullfile(here, 'out', 'log_kernels.txt'), 'w');
    say = @(varargin) fprintf_both(lg, varargin{:});
    D = P.T / P.Sy; day = P.day; kap = 6^1.5 * exp(-1.5) / (2 * sqrt(pi));
    R.D = D; R.kappa = kap;                              % the constant vartheta of Proposition 1
    % ---------------------------------------------------------------------- K1: the fine aquifer, no clay
    dx = 5; L = 5000; n = L / dx; xc = ((1:n)' - 0.5) * dx; c = P.T / dx;
    G.n = n; G.Mh = P.Sy * dx * ones(n, 1);
    Lp = spdiags([-c * ones(n, 1), 2 * c * ones(n, 1), -c * ones(n, 1)], -1:1, n, n);
    Lp(1, 1) = c; Lp(n, n) = c;
    G.L = full(Lp); G.gsea = zeros(n, 1); G.gsea(1) = 2 * c;
    G.cs = zeros(n, 0); G.ca = zeros(n, 0);
    xs = [250 500 1000];
    ic = floor(xs / dx) + 1; xe = xc(ic)';                           % sensor cells and their centres
    R.xs = xe;
    dtf = 0.02 * day; tend = 80 * day; nt = round(tend / dtf); tt = (1:nt) * dtf;
    taus = [0.05, 0.5, 2] * day;                                      % decay times of the pulses
    for q = 1:numel(taus)
        G.ex.pulse = struct('f', G.gsea, 'kind', 'ou', 'tau', taus(q), 'sd', 0);
        S = mg_build(G, {'pulse'});
        Fd = expm(S.A * dtf);
        x = zeros(S.N, 1); x(S.idx.pulse) = 1; h = zeros(numel(ic), nt);
        for k = 1:nt, x = Fd * x; h(:, k) = x(ic); end
        A = taus(q);                                                  % impulse of a unit pulse (m yr)
        for s = 1:numel(ic)
            hc = conv_exact(xe(s), D, taus(q), tt);                   % closed-form kernel convolved
            [pk, ip] = max(h(s, :));
            E = trapz([0 tt], [0 h(s, :)].^2);
            R.K1(q, s) = struct('tau_d', taus(q) / day, 'x', xe(s), 'fd_vs_closed', max(abs(h(s, :) - hc)) / max(hc), ...
                'peak', pk, 'tpeak_d', tt(ip) / day, 'peak_bound', kap * A * D / xe(s)^2, ...
                'energy', E, 'energy_bound', A^2 * D / (pi * xe(s)^2), 'tstar_d', xe(s)^2 / (6 * D) / day);
            say('K1 tau %.2f d, x %.1f m: FD vs closed %.2e | peak %.4g at %.3f d (bound %.4g; x^2/6D %.3f d) | energy %.4g (bound %.4g)\n', ...
                taus(q) / day, xe(s), R.K1(q, s).fd_vs_closed, pk, tt(ip) / day, R.K1(q, s).peak_bound, ...
                R.K1(q, s).tstar_d, E, R.K1(q, s).energy_bound);
        end
    end
    % ------------------------------------------------------------- K2: the cover lowers the response
    T = mg_testbed(P); cl = T.clay;
    w = logspace(-3, 4, 4000);                                        % rad per year
    S0 = P.Sy + cl.lumped(1); sj = cl.s(1, :)'; aj = cl.a(1, :)';
    q = 1i * w * S0 + sum(sj .* aj .* (1i * w) ./ (1i * w + aj), 1);
    ratio = zeros(numel(xs), 1);
    for s = 1:numel(xs)
        r = exp(-xs(s) * real(sqrt(q / P.T))) ./ exp(-xs(s) * real(sqrt(1i * w * P.Sy / P.T)));
        ratio(s) = max(r);
    end
    R.K2.max_ratio = ratio';
    Gc = T.G; Gc.ex.pulse = struct('f', Gc.gsea, 'kind', 'ou', 'tau', P.tau_s, 'sd', 0);
    Gb = Gc; Gb.cs = zeros(Gc.n, 0); Gb.ca = zeros(Gc.n, 0); Gb.Mh = P.Sy * T.dx * ones(Gc.n, 1);
    xt = [250 450 650 850 1250]; it = floor(xt / T.dx) + 1; dtt = 0.05 * day; ntt = round(200 * day / dtt);
    for v = 1:2
        if v == 1, Gv = Gc; else, Gv = Gb; end
        S = mg_build(Gv, {'pulse'}); Fd = expm(S.A * dtt); x = zeros(S.N, 1); x(S.idx.pulse) = 1;
        h = zeros(numel(it), ntt);
        for k = 1:ntt, x = Fd * x; h(:, k) = x(it); end
        En(v, :) = trapz(h.^2, 2)' * dtt; Pk(v, :) = max(h, [], 2)';
    end
    R.K2.x = T.xc(it)'; R.K2.energy_clay = En(1, :); R.K2.energy_bare = En(2, :); R.K2.peak_clay = Pk(1, :);
    R.K2.peak_bare = Pk(2, :);
    say('K2 max |H_cover|/|H_bare| over %d frequencies at x = %s: %s\n', numel(w), mat2str(xs), mat2str(ratio', 6));
    say('K2 testbed energy with/without clay at x = %s: %s\n', mat2str(R.K2.x), mat2str(En(1, :) ./ En(2, :), 5));
    % ------------------------------------------------------ K3: a storm as a free experiment for D
    G.ex.pulse = struct('f', G.gsea, 'kind', 'ou', 'tau', 0.1 * day, 'sd', 0);
    rel = 1e-4; amp = 1; sigd = P.sig_obs;
    for dts = [0.25, 1] * day
        ns = round(60 * day / dts);
        for v = 1:2
            Gv = G; Gv.L = G.L * (1 + (v - 1.5) * rel); Gv.gsea = G.gsea * (1 + (v - 1.5) * rel);
            Gv.ex.pulse.f = Gv.gsea;
            S = mg_build(Gv, {'pulse'}); Fd = expm(S.A * dts); x = zeros(S.N, 1); x(S.idx.pulse) = amp;
            for k = 1:ns, x = Fd * x; hv{v}(:, k) = x(ic); end
        end
        dh = (hv{2} - hv{1}) / (rel * D);                              % d h / d D (T scaled, S fixed)
        Inum = sum(dh.^2, 2)' / sigd^2;
        A = amp * 0.1 * day;
        Icl = 3 * A^2 ./ (4 * pi * xe.^2 * D * sigd^2 * dts);
        key = sprintf('dt%g', round(dts / day * 100));
        R.K3.(key) = struct('dt_d', dts / day, 'I_num', Inum, 'I_closed', Icl, 'rel_sd_num', 1 ./ (D * sqrt(Inum)), ...
                            'rel_sd_closed', 1 ./ (D * sqrt(Icl)));
        say('K3 dt %.2f d: Fisher information about D, numerical/closed at x = %s: %s; relative sd %s\n', dts / day, ...
            mat2str(xe), mat2str(Inum ./ Icl, 4), mat2str(1 ./ (D * sqrt(Inum)), 3));
        clear hv
    end
    % design storm of the article: amplitude 0.5 m, decay 2 days
    A = P.sd_surge * P.tau_s;
    R.K3.design = struct('A', A, 'rel_sd_250', (2 * 250 * sigd / A) * sqrt(pi * day / (3 * D)), ...
                         'xw', sqrt(kap * A * D / sigd));
    say('K3 design storm (0.5 m, 2 d): CR bound of sd(D)/D at 250 m with daily data %.4f; witness radius %.1f m\n', ...
        R.K3.design.rel_sd_250, R.K3.design.xw);
    % ------------------------------------------------------------------------- K4: the drought
    G = rmfield(G, 'ex'); G.ex.dr = struct('f', dx * ones(n, 1), 'kind', 'const', 'tau', 0, 'sd', 0);
    S = mg_build(G, {'dr'}); dtd = 1 * day; nd = 400; Fd = expm(S.A * dtd);
    x = zeros(S.N, 1); x(S.idx.dr) = 1; h = zeros(numel(ic), nd);
    for k = 1:nd, x = Fd * x; h(:, k) = x(ic); end
    td = (1:nd) * dtd; hc = zeros(size(h));
    for s = 1:numel(ic)
        for k = 1:nd
            u = linspace(0, td(k), 2001); hc(s, k) = trapz(u, erf(xe(s) ./ (2 * sqrt(D * max(u, 1e-12))))) / P.Sy;
        end
    end
    R.K4.err = max(abs(h - hc), [], 2)' ./ max(abs(hc), [], 2)';
    R.K4.t_d = td(1:20:end) / day; R.K4.h = h(:, 1:20:end); R.K4.far = td(1:20:end) / P.Sy;
    say('K4 drought: FD against (1/S) int erf: relative error %s at x = %s\n', mat2str(R.K4.err, 3), mat2str(xe));
    R.seconds = toc; fclose(lg);
    save(fullfile(here, 'out', 'kernels.mat'), 'R');
end

function h = conv_exact(x, D, tau, t)
% h(t) = int_0^t exp(-(t-u)/tau) K(x,u) du with the half-space kernel K, by quadrature on a fine grid.
    h = zeros(size(t));
    for k = 1:numel(t)
        u = unique([linspace(0, t(k), 3001), linspace(max(0, t(k) - 30 * tau), t(k), 3001)]); u(1) = 1e-14;
        Ku = x ./ (2 * sqrt(pi * D * u.^3)) .* exp(-x^2 ./ (4 * D * u));
        h(k) = trapz(u, exp(-(t(k) - u) / tau) .* Ku);
    end
end

function fprintf_both(fid, varargin)
    fprintf(varargin{:}); fprintf(fid, varargin{:});
end
