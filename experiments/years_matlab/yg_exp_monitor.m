function yg_exp_monitor()
%YG_EXP_MONITOR  E5. Monitoring networks judged by the floor: for each network m the optimal cost J*_m, the
%   floor tr(G_m I_m^{-1}), the years for 1% and the expected cost of the learner after N months,
%   E_N(m) = J*_m + tr(G_m I_m^{-1}) / N (the goal-oriented value of the network).
    here = yg_setup(); P = yg_par();
    nets = {
        'head + sentinel chloride (baseline)',           [0 1 0 0; 0 0 1 0.5],              [0.05 0.3]
        'sentinel chloride noise halved',                [0 1 0 0; 0 0 1 0.5],              [0.05 0.15]
        'head noise 0.02',                               [0 1 0 0; 0 0 1 0.5],              [0.02 0.3]
        'toe reading logged (sd 0.1)',                   [0 1 0 0; 0 0 1 0.5; 0 0 1 0],     [0.05 0.3 0.1]
        'second sentinel seeing more clay salt',         [0 1 0 0; 0 0 1 0.5; 0 0 1 2],     [0.05 0.3 0.3]
        'soil-moisture probe (sd 0.1)',                  [0 1 0 0; 0 0 1 0.5; 1 0 0 0],     [0.05 0.3 0.1]
        'clay piezometer: salt in the clays (sd 0.05)',  [0 1 0 0; 0 0 1 0.5; 0 0 0 1],     [0.05 0.3 0.05]
        };
    out = {};
    for i = 1:size(nets, 1)
        C = nets{i, 2}; V = diag(nets{i, 3} .^ 2);
        G = yg_lqg(P.A0, P.B0, C, V, P.Sw, P.Q, P.R);
        L = yg_logged(P, struct('C', C, 'V', V, 'g', 1, 'sd_e', 0.1));
        I = yg_fisher(L, P, 'phys4');
        [~, oh] = yg_hess(P, 'phys4', struct('C', C, 'V', V));
        F = trace(oh.G / I);
        r = struct('name', nets{i, 1}, 'Jstar', G.J, 'F', F, 'years1', F / (0.01 * G.J) / 12, ...
            'E120', G.J + F / 120, 'E360', G.J + F / 360, 'logdetI', log(det(I)), 'Jop', L.J);
        out{end + 1} = r; %#ok<AGROW>
        fprintf('%-46s J* %.4f  floor %.4f  years(1%%) %5.1f  E_120 %.4f  E_360 %.4f  logdet I %.2f\n', r.name, r.Jstar, F, r.years1, r.E120, r.E360, r.logdetI);
    end
    E5.nets = out;
    save(fullfile(here, 'out', 'E5_monitor.mat'), 'E5', '-v7');
end
