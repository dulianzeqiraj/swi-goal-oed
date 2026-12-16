function tg_collect()
%TG_COLLECT  Gathers the results of the synthetic experiments (out/*.mat) into res/triage_go.json, the numbers
%quoted by the article, and copies the logs to res/. The long series of the stormy year (the example twin)
%stay in out/year_<net>.mat, which the figures read. When the field results exist (res_fk/fk_triage.mat),
%they are written to res_fk/triage_fk.json, which stays out of git.
    here = tg_setup();
    J = struct();
    for nm = {'kernels', 'detect', 'isolate', 'witness', 'cost', 'tolerance', 'misspec', 'exact'}
        f = fullfile(here, 'out', [nm{1}, '.mat']);
        if exist(f, 'file'), S = load(f); J.(nm{1}) = S.R; end
    end
    for nm = {'piezo', 'gauge', 'design'}
        f = fullfile(here, 'out', ['year_', nm{1}, '.mat']);
        if exist(f, 'file')
            S = load(f); R = S.R;
            if isfield(R, 'example'), R.ex = example_summary(R.example); R = rmfield(R, 'example'); end
            if isfield(R, 'det'), R = rmfield(R, 'det'); end
            J.year.(nm{1}) = R;
        end
    end
    P = tg_par(); J.par = P;
    Z = tg_system(P, struct('sensors', true));
    J.sys = struct('N', Z.N, 'n', size(Z.F, 1), 'dx', Z.dx, 'xobs', Z.xobs, 'sig', Z.sig(:)', ...
                   'goal_names', {Z.goal_names});
    mg_json(fullfile(here, 'res', 'triage_go.json'), J);
    for nm = {'kernels', 'detect', 'isolate', 'witness', 'cost', 'tolerance', 'misspec', 'exact', 'year_piezo', 'year_gauge', 'year_design'}
        f = fullfile(here, 'out', ['log_', nm{1}, '.txt']);
        if exist(f, 'file'), copyfile(f, fullfile(here, 'res', ['log_', nm{1}, '.txt'])); end
    end
    f = fullfile(here, 'res_fk', 'fk_triage.mat');
    if exist(f, 'file')
        S = load(f); mg_json(fullfile(here, 'res_fk', 'triage_fk.json'), S.R);
    end
    fprintf('collected into res/triage_go.json\n');
end

function X = example_summary(E)
% The anomalies and acceptances of the example twin, and the abstraction of the four filters on a few days
% after its step (what the text says about Fig. 5 and Fig. 6c).
    ev = E.ev; e0 = find(strcmp({ev.type}, 'Ejump'), 1); d0 = ev(e0).day; nd = size(E.truth, 2);
    days = unique(min(nd, [d0 - 1, d0 + 10, d0 + 30, d0 + 60, nd]));
    X.ev = struct('type', {ev.type}, 'day', {ev.day}, 'amp', {ev.amp}, 'sensor', {ev.sensor});
    a = E.acc; X.acc = struct('type', {a.type}, 'day', {a.day}, 'sensor', {a.sensor}, 'tau', {a.tau}, 'amp', {a.amp}, 'post', {a.post});
    X.step_day = d0; X.days = days; X.truth = E.truth(4, days);
    for f = {'kf', 'inflated', 'clipped', 'triage'}
        X.(f{1}) = E.(f{1}).mean(4, days); X.([f{1} '_sd']) = sqrt(E.(f{1}).var(4, days));
    end
end

