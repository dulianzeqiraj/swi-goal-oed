function R = pb_exp_profile()
%PB_EXP_PROFILE  Experiment E9: what the screen transform costs when the profile is not an error function.
%
%   The pore water follows a logistic profile with the standard deviation w of the test aquifer,
%   c(z) = 1 / (1 + exp(-(z - u)/b)), b = w sqrt(3)/pi, while the transform T is built on the error function
%   (PB_TINV). For a port at 20 m (point) and for the screen of the supply well (box from 10 to 30 m) the
%   error of the transformed depth, T(fbar_L(u)) - u, is computed over the depths u of the mixing zone, and
%   its largest absolute value is reported inside the window of Proposition 1 and at the depth where the
%   sample holds 250 mg/L.
%   X2  Can the evidence of Proposition 3 tell the two profiles apart? A multilevel well with ports every 10 m
%   from 10 to 50 m samples a mixing zone whose centre is N(30, sd_z^2); the analyses carry the errors of
%   PB_PAR and are sorted into readings and events by the windows of the error-function profile at the true
%   width and roughness, fixed before the data (Proposition 3). For twins drawn under each profile the log
%   Bayes factor of the true profile against the other is computed exactly, with all five ports, with the
%   three ports at 20, 30 and 40 m, and with the port at 30 m alone. Writes out/profile.mat.

    here = pb_setup(); P = pb_par(); tic;
    lg = fopen(fullfile(here, 'out', 'log_profile.txt'), 'w');
    say = @(varargin) fprintf_both(lg, varargin{:});
    w = P.w; s = P.s; e = P.err; dC = e.Cs - e.Cf; b = w * sqrt(3) / pi;
    geo = {struct('kind', 'point', 'z', 20), struct('kind', 'box', 'z1', P.screen(1), 'z2', P.screen(2))};
    gname = {'port at 20 m', 'screen 10-30 m'};
    sp = @(x) max(x, 0) + log1p(exp(-abs(x)));              % log(1 + e^x) without overflow
    flim = (P.Clim - e.Cf) / dC;
    R = struct('names', {gname}, 'u', [], 'bias', [], 'Wu', [], 'maxin', [], 'atlim', [], 'maxall', []);
    for g = 1:2
        scr = geo{g};
        if strcmp(scr.kind, 'point')
            fL = @(u) 1 ./ (1 + exp(-(scr.z - u) / b));
            cL = @(u) 1 ./ (1 + exp((scr.z - u) / b));
            zc = scr.z;
        else
            l = scr.z2 - scr.z1;
            fL = @(u) (b / l) * (sp((scr.z2 - u) / b) - sp((scr.z1 - u) / b));
            cL = @(u) 1 - fL(u);
            zc = 0.5 * (scr.z1 + scr.z2);
        end
        u = linspace(zc - 60, zc + 60, 2401);
        f = fL(u); fc = cL(u);
        ok = f > 1e-12 & fc > 1e-12;
        Tu = nan(size(u));
        Tu(ok) = pb_tinv(f(ok), scr, w, fc(ok));
        bias = Tu - u;
        W = pb_window(scr, w, s, P.kappa, e);
        inw = u >= W.u(1) & u <= W.u(2);
        % depth at which the logistic sample holds the limit, and the depth the transform gives for it
        ul = fzero(@(x) fL(x) - flim, zc + 10);
        R.u(g, :) = u; R.bias(g, :) = bias; R.Wu(g, :) = W.u;
        R.maxin(g) = max(abs(bias(inw))); R.atlim(g) = pb_tinv(flim, scr, w, 1 - flim) - ul;
        R.maxall(g) = max(abs(bias(ok)));
        say('%-16s window u [%.2f, %.2f] m: max |T(f_L) - u| inside %.3f m (s = %g m); at 250 mg/L %.3f m; over f in (1e-12, 1-1e-12) %.2f m\n', ...
            gname{g}, W.u, R.maxin(g), s, R.atlim(g), R.maxall(g));
    end

    % ------------------------------------------------------------------------------------------ X2 evidence
    rand('state', 91); randn('state', 91);
    ports = P.ports; m0 = 30; sd0 = P.sd_z; ntw = 2000;
    sets = {1:5, 2:4, 3};
    sdf = @(f) sqrt((e.rel * (e.Cf + f * dC)).^2 + e.abs^2 + (e.sdCf * (1 - f)).^2 + (e.sdCs * f).^2) / dC;
    Wp = cell(1, 5);
    for k = 1:5, Wp{k} = pb_window(struct('kind', 'point', 'z', ports(k)), w, s, P.kappa, e); end
    % profiles: 1 error function, 2 logistic; T, |dT/df| for a point at z
    Tf = {@(f, z) z - w * mg_ninv(f), @(f, z) z - b * log(f ./ (1 - f))};
    dT = {@(f, z) w ./ (exp(-0.5 * mg_ninv(f).^2) / sqrt(2 * pi)), @(f, z) b ./ (f .* (1 - f))};
    Fp = {@(t) mg_ncdf(t), @(t) 1 ./ (1 + exp(-t * pi / sqrt(3)))};
    LBF = zeros(ntw, 2, numel(sets)); nev = zeros(ntw, 2);
    opt = struct('moments', false);
    for tr = 1:2
        for it = 1:ntw
            zeta = m0 + sd0 * randn;
            u = zeta + s * randn(1, 5);
            f = Fp{tr}((ports - u) / w);
            C = e.Cf + f * dC;
            Co = C + sqrt((e.rel * C).^2 + e.abs^2) .* randn(1, 5);
            Cf_ = e.Cf + e.sdCf * randn(1, 5); Cs_ = e.Cs + e.sdCs * randn(1, 5);
            fo = (Co - Cf_) ./ (Cs_ - Cf_);
            inw = false(1, 5);
            for k = 1:5, inw(k) = fo(k) >= Wp{k}.f(1) && fo(k) <= Wp{k}.f(2); end
            nev(it, tr) = nnz(~inw);
            for c = 1:numel(sets)
                J = sets{c}; lz = zeros(1, 2);
                for h = 1:2
                    lin = struct('y', zeros(0, 1), 'H', zeros(0, 1), 'R', zeros(0));
                    lat = struct('G', zeros(0, 1), 'T', zeros(0), 'lo', zeros(0, 1), 'hi', zeros(0, 1));
                    ljac = 0;
                    for k = J
                        if inw(k)
                            tau = sdf(fo(k)) * dT{h}(fo(k), ports(k));
                            lin.y(end + 1, 1) = Tf{h}(fo(k), ports(k)); lin.H(end + 1, 1) = 1;
                            lin.R(end + 1, end + 1) = s^2 + tau^2;
                            ljac = ljac + log(dT{h}(fo(k), ports(k)) / dC);
                        elseif fo(k) < Wp{k}.f(1)
                            fu = max(fo(k), 0) + 2 * sdf(max(fo(k), 0));
                            lat.G(end + 1, 1) = 1; lat.T(end + 1, end + 1) = s^2;
                            lat.lo(end + 1, 1) = Tf{h}(fu, ports(k)); lat.hi(end + 1, 1) = Inf;
                        else
                            fd = min(fo(k), 1) - 2 * sdf(min(fo(k), 1));
                            lat.G(end + 1, 1) = 1; lat.T(end + 1, end + 1) = s^2;
                            lat.lo(end + 1, 1) = -Inf; lat.hi(end + 1, 1) = Tf{h}(fd, ports(k));
                        end
                    end
                    Q = pb_post(m0, sd0^2, lin, lat, opt);
                    lz(h) = Q.logZ + ljac;
                end
                LBF(it, tr, c) = lz(tr) - lz(3 - tr);
            end
        end
    end
    pname = {'error function', 'logistic'}; sname = {'five ports', 'ports at 20-40 m', 'port at 30 m'};
    R.X2 = struct('ntw', ntw, 'sets', {sname}, 'right', zeros(2, 3), 'strong', zeros(2, 3), 'med', zeros(2, 3), 'nev', mean(nev));
    for tr = 1:2
        for c = 1:3
            x = LBF(:, tr, c);
            R.X2.right(tr, c) = mean(x > 0); R.X2.strong(tr, c) = mean(x > log(10)); R.X2.med(tr, c) = median(x);
            say('X2  truth %-15s %-17s: log BF for the truth > 0 in %.3f, > log 10 in %.3f of %d twins; median %.2f\n', ...
                pname{tr}, sname{c}, R.X2.right(tr, c), R.X2.strong(tr, c), ntw, R.X2.med(tr, c));
        end
    end
    say('X2  mean number of events among the five ports: %.2f (erf), %.2f (logistic)\n', R.X2.nev);
    R.time = toc; say('time %.1f s\n', R.time);
    fclose(lg);
    save(fullfile(here, 'out', 'profile.mat'), 'R');
end

function fprintf_both(fid, varargin)
    fprintf(varargin{:}); fprintf(fid, varargin{:});
end
