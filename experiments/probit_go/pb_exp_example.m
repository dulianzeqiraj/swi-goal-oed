function R = pb_exp_example()
%PB_EXP_EXAMPLE  Worked example of Appendix C: one sample of the supply well of the test aquifer, reported in
%five ways, with every step of Algorithm 1 written out.
%
%   The prior of the depth zeta of the mixing zone at the supply well is its marginal at time zero (PB_SYSTEM);
%   the sample is drawn over the screen from 10 to 30 m (box, uniform inflow), with the width w, the roughness s
%   and the errors of PB_PAR. The five reports are
%     R1  a laboratory value of 120 mg/L, inside the window: a reading T(f_o) with the noise s^2 + tau^2;
%     R2  a laboratory value below the reporting limit, '< 50 mg/L': the event of the rule (Proposition 1(iii));
%     R3  a class of 200-300 mg/L: the event u in [T(f(300)), T(f(200))] (Theorem 2(ii));
%     R4  a conductivity switch above 250 mg/L: the event u <= T(f(250));
%     R5  the value of R1 read by the practice: the plain probit of a point at the centre of the screen with
%         the moment-matched width (w^2 + l^2/12)^(1/2), a reading with the noise s^2.
%   For each it gives the posterior mean and standard deviation of zeta (Corollary 1 for an event) and the
%   probability that the next pumped sample exceeds 250 mg/L (Theorem 1(v)); and, before the sample, the
%   information fraction psi of three reporting schemes and the expected posterior standard deviation of zeta
%   (Theorem 3). Writes out/example.mat.

    here = pb_setup(); P = pb_par(); tic;
    lg = fopen(fullfile(here, 'out', 'log_example.txt'), 'w');
    say = @(varargin) fprintf_both(lg, varargin{:});
    Z = pb_system(P);
    m0 = P.zbar(4); sd0 = sqrt(Z.P0(Z.iz(4), Z.iz(4)));
    w = P.w; s = P.s; e = P.err; dC = e.Cs - e.Cf;
    scr = struct('kind', 'box', 'z1', P.screen(1), 'z2', P.screen(2)); l = P.screen(2) - P.screen(1);
    fof = @(C) (C - e.Cf) / dC;
    T = @(C) pb_tinv(fof(C), scr, w, 1 - fof(C));
    W = pb_window(scr, w, s, P.kappa, e);
    Tl = T(P.Clim);
    su = sqrt(sd0^2 + s^2);
    say('prior of zeta at the supply well: N(%.3f, %.3f^2); screen %g-%g m; w %g, s %g; T(f(250)) %.4f m\n', ...
        m0, sd0, P.screen, w, s, Tl);
    say('window (kappa %.2f): fractions [%.3e, %.3e], chloride [%.1f, %.1f] mg/L, depths u [%.3f, %.3f] m, min tau %.4f m\n', ...
        P.kappa, W.f, e.Cf + W.f * dC, W.u, W.taumin);
    % ------------------------------------------------------------------------------------------ the reports
    names = {'R1 value 120 mg/L', 'R2 < 50 mg/L', 'R3 class 200-300 mg/L', 'R4 switch > 250 mg/L', 'R5 plain probit 120 mg/L'};
    rep = repmat(struct('name', '', 'kind', '', 'y', NaN, 'r', NaN, 'lo', -Inf, 'hi', Inf, 'mean', NaN, 'sd', NaN, ...
                        'pex', NaN, 'pD', NaN), 1, 5);
    D1 = pb_rule(120, scr, P, W); D2 = pb_rule(30, scr, P, W);
    assert(strcmp(D1.kind, 'lin') && strcmp(D2.kind, 'box'));
    rep(1) = setr(rep(1), 'lin', D1.y, D1.r, -Inf, Inf);
    rep(2) = setr(rep(2), 'box', NaN, NaN, D2.lo, D2.hi);
    rep(3) = setr(rep(3), 'box', NaN, NaN, T(300), T(200));
    rep(4) = setr(rep(4), 'box', NaN, NaN, -Inf, Tl);
    wm = sqrt(w^2 + l^2 / 12); zc = mean(P.screen);
    ypp = zc - wm * mg_ninv(fof(120));
    rep(5) = setr(rep(5), 'lin', ypp, 0, -Inf, Inf);
    for k = 1:5
        rep(k).name = names{k};
        if strcmp(rep(k).kind, 'lin')
            v = sd0^2 + s^2 + rep(k).r;                     % predictive variance of the reading
            G = sd0^2 / v;
            rep(k).mean = m0 + G * (rep(k).y - m0); rep(k).sd = sqrt(sd0^2 * (1 - G));
            rep(k).pex = mg_ncdf((Tl - rep(k).mean) / sqrt(rep(k).sd^2 + s^2));
            rep(k).pD = exp(-0.5 * (rep(k).y - m0)^2 / v) / sqrt(2 * pi * v);
        else
            am = (rep(k).lo - m0) / su; ap = (rep(k).hi - m0) / su;
            Zp = mg_ncdf(ap) - mg_ncdf(am);
            pa = npdf(am); pb = npdf(ap);
            EV = m0 + su * (pa - pb) / Zp;
            VV = su^2 * (1 + (xphi(am) - xphi(ap)) / Zp - ((pa - pb) / Zp)^2);
            B = sd0^2 / su^2;
            rep(k).mean = m0 + B * (EV - m0); rep(k).sd = sqrt(sd0^2 - B * sd0^2 + B^2 * VV);
            sg = sqrt(sd0^2 + s^2); rho = sd0^2 / (sg * su); ts = (Tl - m0) / sg;
            fint = @(z) npdf(z) .* mg_ncdf((ts - rho * z) / sqrt(1 - rho^2));
            rep(k).pex = quadgk(fint, max(am, -40), min(ap, 40), 'AbsTol', 1e-14, 'RelTol', 1e-11) / Zp;
            rep(k).pD = Zp;
            % Monte Carlo check of the moments and of the probability
            rand('state', 7 + k); randn('state', 7 + k);
            zz = m0 + sd0 * randn(4e6, 1); uu = zz + s * randn(4e6, 1);
            ok = uu >= rep(k).lo & uu <= rep(k).hi;
            un = zz(ok) + s * randn(nnz(ok), 1);
            rep(k).mc = [mean(zz(ok)), std(zz(ok)), mean(un < Tl)];
            say('    MC check %s: mean %.4f sd %.4f pex %.4f (%d draws kept)\n', names{k}, rep(k).mc, nnz(ok));
        end
        say('%-26s %-3s y %8.3f r %.4f lo %8.3f hi %8.3f | mean %7.3f sd %6.3f Pr{>250} %.4f p(D) %.4g\n', ...
            names{k}, rep(k).kind, rep(k).y, rep(k).r, rep(k).lo, rep(k).hi, rep(k).mean, rep(k).sd, rep(k).pex, rep(k).pD);
    end
    say('plain probit: moment-matched width %.3f m, centre %.1f m; T(f_o) %.3f m against %.3f m\n', wm, zc, D1.y, ypp);
    % ------------------------------------------------------------------------------------------ worth before the sample
    zs = @(u) (u - m0) / su;
    ulo = max(W.u(1), T(P.RL(2))); uhi = min(W.u(2), T(P.RL(1)));
    cls = [500 400 300 200];                          % class edges, deepest u first is the freshest
    sch = struct('name', {'laboratory', 'five classes', 'switch at 250 mg/L'}, ...
                 'e', {[-Inf zs(ulo) zs(uhi) Inf], [-Inf zs(arrayfun(T, cls)) Inf], [-Inf zs(Tl) Inf]}, ...
                 'x', {[0 1 0], [0 0 0 0 0], [0 0]});
    beta2 = sd0^4 / su^2;
    psi = zeros(1, 3); esd = zeros(1, 3);
    for k = 1:3
        psi(k) = pb_psi(sch(k).e, sch(k).x); esd(k) = sqrt(sd0^2 - beta2 * psi(k));
        say('worth: %-20s psi %.4f  expected posterior sd of zeta %.3f m (prior %.3f, exact reading %.3f)\n', ...
            sch(k).name, psi(k), esd(k), sd0, sqrt(sd0^2 - beta2));
    end
    R = struct('m0', m0, 'sd0', sd0, 'w', w, 's', s, 'screen', P.screen, 'Tl', Tl, 'Wf', W.f, 'Wc', e.Cf + W.f * dC, ...
               'Wu', W.u, 'taumin', W.taumin, 'kappa', P.kappa, 'RL', P.RL, 'wm', wm, 'zc', zc, 'rep', rep, ...
               'psi', psi, 'esd', esd, 'esd1', sqrt(sd0^2 - beta2), 'su', su, 'fo120', fof(120), ...
               'tau120', sqrt(D1.r), 'D2f', fof(P.RL(1)), 'time', toc);
    R.schemes = {sch.name};
    say('time %.0f s\n', R.time);
    fclose(lg);
    save(fullfile(here, 'out', 'example.mat'), 'R');
end

function r = setr(r, kind, y, v, lo, hi)
    r.kind = kind; r.y = y; r.r = v; r.lo = lo; r.hi = hi;
end

function p = npdf(x)
    p = exp(-0.5 * x.^2) / sqrt(2 * pi);
end

function v = xphi(a)
    if isinf(a), v = 0; else, v = a * npdf(a); end
end

function fprintf_both(fid, varargin)
    fprintf(varargin{:}); fprintf(fid, varargin{:});
end
