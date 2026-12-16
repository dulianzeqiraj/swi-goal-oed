function R = pb_exp_evidence()
%PB_EXP_EVIDENCE  Experiment E6: the width of the mixing zone, the roughness and the screen of a well from
%the exact evidence (Theorem 4 and Proposition 3).
%
%   One multilevel well whose mixing zone is centred at zeta ~ N(30, 5^2) (static), sampled in K = 4
%   campaigns; each sample has its own roughness nu ~ N(0, s^2).
%   X1  Exact fractions (no error of the analysis): the log evidence on a grid of w (49 values, 0.5 to
%       32 m) and s (31 values, 0.25 to 8 m), log-uniform priors, for samples at one depth (30 m), at two
%       depths (25 and 35 m) and at five (10 to 50 m); truth w = 4 m, s = 1 m. The posterior of (w, s) on
%       the grid is kept for Fig. 6, and over 100 twins the coverage of the 90 % interval of w (mid-rank of
%       the truth on the grid between 0.05 and 0.95) and its median width (ratio of its ends).
%   X2  With the errors of the analysis and the rule of Sect. 3.3 (window fixed in fractions, so that the
%       data mean the same thing under every w): s known, w on the grid, ports at 30 m alone and at 20, 30
%       and 40 m, truth w = 4 and 8 m, 100 twins each.
%   X3  A supply well whose screen is lost: 10-30 m (H1) or 30-50 m (H2); zeta ~ N(38, 2.5^2) and eight
%       monthly pumped samples with errors of the analysis. The Bayes factor of H1 against H2 from the exact
%       evidence, over 200 twins drawn under each hypothesis: the share of correct choices and the mean
%       posterior probability of the true screen (equal prior probabilities).
%   Writes out/evidence.mat.

    here = pb_setup(); P = pb_par(); tic;
    lg = fopen(fullfile(here, 'out', 'log_evidence.txt'), 'w');
    say = @(varargin) fprintf_both(lg, varargin{:});
    rand('state', 61); randn('state', 61);
    mu = 30; sg = 5; K = 4;
    wg = exp(linspace(log(0.5), log(32), 49)); sgr = exp(linspace(log(0.25), log(8), 31));   % 4 and 8 m are grid points of wg
    designs = {30, [25 35], [10 20 30 40 50]}; dname = {'one depth', 'two depths', 'five depths'};
    % ------------------------------------------------------------------------------------------ X1
    X1 = struct('wg', wg, 'sg', sgr, 'designs', {designs}, 'names', {dname}, 'post', [], 'cover', [], 'width', [], 'med', []);
    nt = 100; P0 = P; P0.w = 4; P0.s = 1;
    for d = 1:numel(designs)
        z = designs{d}; cov = 0; wid = zeros(nt, 1); med = zeros(nt, 1);
        for t = 1:nt
            zeta = mu + sg * randn;
            f = zeros(K, numel(z)); fc = f;
            for k = 1:K
                for j = 1:numel(z)
                    [f(k, j), fc(k, j)] = pb_fbar(zeta + P0.s * randn, struct('kind', 'point', 'z', z(j)), P0.w);
                end
            end
            LZ = zeros(numel(wg), numel(sgr));
            for a = 1:numel(wg)
                y = zeros(numel(f), 1); lj = 0; i = 0;
                for k = 1:K
                    for j = 1:numel(z)
                        i = i + 1; scr = struct('kind', 'point', 'z', z(j));
                        y(i) = pb_tinv(f(k, j), scr, wg(a), fc(k, j));
                        [~, ~, df] = pb_fbar(y(i), scr, wg(a));
                        lj = lj - log(abs(df));                % density of f: |dT/df| = 1/|f'(u)|
                    end
                end
                for b = 1:numel(sgr)
                    LZ(a, b) = gauss_evidence(y, mu, sg, sgr(b)) + lj;
                end
            end
            LP = LZ; LP = exp(LP - max(LP(:))); LP = LP / sum(LP(:));
            pw = sum(LP, 2); cw = cumsum(pw);
            lo = wg(find(cw >= 0.05, 1)); hi = wg(find(cw >= 0.95, 1)); med(t) = wg(find(cw >= 0.5, 1));
            cov = cov + covered(pw, wg, 4); wid(t) = hi / lo;
            if t == 1, X1.post(:, :, d) = LP; X1.zeta1(d) = zeta; end
        end
        X1.cover(d) = cov / nt; X1.width(d) = median(wid); X1.med(d) = median(med);
        say('X1  %-11s: 90%% interval of w covers the truth in %.2f of %d twins, median ratio hi/lo %.2f, median of the posterior median %.2f m\n', ...
            dname{d}, X1.cover(d), nt, X1.width(d), X1.med(d));
    end
    % ------------------------------------------------------------------------------------------ X2
    designs2 = {30, [20 30 40]}; wtrue = [4 8];
    X2 = struct('designs', {designs2}, 'wtrue', wtrue, 'cover', zeros(2, 2), 'width', zeros(2, 2), 'med', zeros(2, 2));
    for d = 1:2
        z = designs2{d};
        Wf = cell(1, numel(z));
        for j = 1:numel(z), Wf{j} = pb_window(struct('kind', 'point', 'z', z(j)), 4, P.s, P.kappa, P.err); end
        for v = 1:2
            Pt = P; Pt.w = wtrue(v); cov = 0; wid = zeros(nt, 1); med = zeros(nt, 1);
            for t = 1:nt
                zeta = mu + sg * randn;
                Co = zeros(K, numel(z));
                for k = 1:K
                    for j = 1:numel(z), Co(k, j) = pb_draw(zeta, struct('kind', 'point', 'z', z(j)), Pt); end
                end
                LZ = zeros(numel(wg), 1);
                for a = 1:numel(wg)
                    Pa = P; Pa.w = wg(a);
                    LZ(a) = reduced_evidence(Co, z, Wf, Pa, mu, sg);
                end
                LP = exp(LZ - max(LZ)); LP = LP / sum(LP); cw = cumsum(LP);
                lo = wg(find(cw >= 0.05, 1)); hi = wg(find(cw >= 0.95, 1)); med(t) = wg(find(cw >= 0.5, 1));
                cov = cov + covered(LP, wg, wtrue(v)); wid(t) = hi / lo;
            end
            X2.cover(d, v) = cov / nt; X2.width(d, v) = median(wid); X2.med(d, v) = median(med);
            say('X2  ports at %-10s true w = %g m: coverage %.2f, median ratio hi/lo %.2f, median of the posterior median %.2f m\n', ...
                mat2str(z), wtrue(v), X2.cover(d, v), X2.width(d, v), X2.med(d, v));
        end
    end
    % ------------------------------------------------------------------------------------------ X3
    scr = {struct('kind', 'box', 'z1', 10, 'z2', 30), struct('kind', 'box', 'z1', 30, 'z2', 50)};
    W1 = pb_window(scr{1}, P.w, P.s, P.kappa, P.err);
    mu3 = 38; sg3 = 2.5; K3 = 8; nt3 = 200;
    X3 = struct('correct', zeros(1, 2), 'ppost', zeros(1, 2), 'logBF', zeros(nt3, 2));
    for h = 1:2
        for t = 1:nt3
            zeta = mu3 + sg3 * randn;
            Co = zeros(K3, 1);
            for k = 1:K3, Co(k) = pb_draw(zeta, scr{h}, P); end
            lz = zeros(1, 2);
            for g = 1:2
                lz(g) = reduced_evidence(Co, NaN, {W1}, P, mu3, sg3, scr{g});
            end
            X3.logBF(t, h) = lz(1) - lz(2);
        end
        pr1 = 1 ./ (1 + exp(-X3.logBF(:, h)));
        if h == 1, X3.correct(h) = mean(X3.logBF(:, h) > 0); X3.ppost(h) = mean(pr1);
        else, X3.correct(h) = mean(X3.logBF(:, h) < 0); X3.ppost(h) = mean(1 - pr1); end
        say('X3  screen %g-%g m true: the Bayes factor picks it in %.3f of %d twins, mean posterior probability %.3f, median log BF %.1f\n', ...
            scr{h}.z1, scr{h}.z2, X3.correct(h), nt3, X3.ppost(h), median(X3.logBF(:, h)));
    end
    R = struct('X1', X1, 'X2', X2, 'X3', X3, 'time', toc);
    say('time %.0f s\n', R.time);
    fclose(lg);
    save(fullfile(here, 'out', 'evidence.mat'), 'R');
end

function lz = gauss_evidence(y, mu, sg, s)
% log N(y; mu 1, sg^2 1 1' + s^2 I) without forming the matrix.
    n = numel(y); r = y - mu;
    a = sg^2 / (s^2 + n * sg^2);
    q = (r' * r - a * sum(r)^2) / s^2;
    ld = 2 * n * log(s) + log(1 + n * sg^2 / s^2);
    lz = -0.5 * (q + ld + n * log(2 * pi));
end

function lz = reduced_evidence(Co, z, Wf, P, mu, sg, scr1)
% Log evidence of measured chloride Co (campaigns x depths) under width P.w and roughness P.s, for the rule
% of Sect. 3.3 with windows Wf fixed in fractions: readings inside (density of f_o, with the Jacobian of T),
% events outside. A static zeta ~ N(mu, sg^2) is read by every sample.
    e = P.err; dC = e.Cs - e.Cf;
    sdf = @(f) sqrt((e.rel * (e.Cf + f * dC)).^2 + e.abs^2 + (e.sdCf * (1 - f)).^2 + (e.sdCs * f).^2) / dC;
    y = []; r = []; lo = []; hi = []; lj = 0;
    for j = 1:size(Co, 2)
        if nargin >= 7, scr = scr1; W = Wf{1}; else, scr = struct('kind', 'point', 'z', z(j)); W = Wf{j}; end
        for k = 1:size(Co, 1)
            fo = (Co(k, j) - e.Cf) / dC;
            if fo >= W.f(1) && fo <= W.f(2)
                u = pb_tinv(fo, scr, P.w, 1 - fo); [~, ~, df] = pb_fbar(u, scr, P.w);
                y(end + 1, 1) = u; r(end + 1, 1) = P.s^2 + (sdf(fo) / df)^2; %#ok<AGROW>
                lj = lj - log(abs(df)) - log(dC);        % density of Co
            elseif fo < W.f(1)
                fu = max(fo, 0) + 2 * sdf(max(fo, 0));
                if fu < 1, lo(end + 1, 1) = pb_tinv(fu, scr, P.w, 1 - fu); hi(end + 1, 1) = Inf; end %#ok<AGROW>
            else
                fd = min(fo, 1) - 2 * sdf(min(fo, 1));
                if fd > 0, lo(end + 1, 1) = -Inf; hi(end + 1, 1) = pb_tinv(fd, scr, P.w, 1 - fd); end %#ok<AGROW>
            end
        end
    end
    lin = []; lat = [];
    if ~isempty(y), lin = struct('H', ones(numel(y), 1), 'y', y, 'R', diag(r)); end
    if ~isempty(lo), lat = struct('G', ones(numel(lo), 1), 'T', P.s^2 * eye(numel(lo)), 'lo', lo, 'hi', hi); end
    Q = pb_post(mu, sg^2, lin, lat, struct('n', 1024, 'rep', 8, 'moments', false));
    lz = Q.logZ + lj;
end

function c = covered(p, g, t)
% The truth t lies inside the central 90 % of the posterior on the grid g (masses p): its mid-rank
% F = P(w < t) + P(w = t)/2 is between 0.05 and 0.95.
    F = sum(p(g < t * (1 - 1e-9))) + 0.5 * sum(p(abs(g - t) <= 1e-9 * t));
    c = F >= 0.05 && F <= 0.95;
end

function fprintf_both(fid, varargin)
    fprintf(varargin{:}); fprintf(fid, varargin{:});
end
