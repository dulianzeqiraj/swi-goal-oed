function yg_exp_mc(part, nparts, kinds)
%YG_EXP_MC  E3. Monte Carlo of the likelihood learner: N months of logs of near-optimal operators (e sd 0.1),
%   the physical model calibrated by maximum likelihood (pumping as a forcing), its optimal rule deployed on
%   the true aquifer; exact excess cost of each deployed rule. Replications split into nparts processes.
    here = yg_setup(); P = yg_par();
    if nargin < 1, part = 1; nparts = 1; end
    if nargin < 3, kinds = 1:2; end
    G = yg_lqg(P.A0, P.B0, P.C, P.V, P.Sw, P.Q, P.R); Js = G.J;
    L = yg_logged(P, struct('g', 1, 'sd_e', 0.1));
    Ns = [120 240 360 600 1200 2400]; reps4 = 200;
    N8 = [1200 2400]; reps8 = 100;
    t0 = 24;
    tic;
    for kk = kinds
        res = struct('kind', {}, 'N', {}, 'rep', {}, 'th', {}, 'J', {}, 'it', {}, 'method', {}, 'ok', {});
        if kk == 1, NN = Ns; reps = reps4; kind = 'phys4'; th0 = 0.9 * P.th4;
        else, NN = N8; reps = reps8; kind = 'phys8'; th0 = [0.9 * P.th4; 0.85; 0.3; 0.02; 0.99]; end
        for iN = 1:numel(NN)
            N = NN(iN);
            for rep = part:nparts:reps
                seed = 1e6 * kk + 1e4 * iN + rep;
                [Y, Qp] = yg_simlog(L, N + t0, 1, seed);
                [th, info] = yg_mle(Y(:, :, 1), Qp(:, 1), P, kind, th0, P.A0, P.B0, P.C, P.V, t0);
                J = yg_plugcost(th, P, kind);
                res(end + 1) = struct('kind', kind, 'N', N, 'rep', rep, 'th', th, 'J', J, 'it', info.it, ...
                    'method', info.method, 'ok', info.ok); %#ok<AGROW>
            end
            fprintf('[part %d] %s N %d done (%.0f s)\n', part, kind, N, toc); yg_flush();
        end
        save(fullfile(here, 'out', sprintf('E3_mc_%s_part%d.mat', kind, part)), 'res', 'Js', '-v7');
    end
end
