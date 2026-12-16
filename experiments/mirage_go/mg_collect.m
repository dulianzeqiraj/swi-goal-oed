function mg_collect()
%MG_COLLECT  Gathers the results of the synthetic experiments (out/*.mat) into res/mirage_go.json, the
%numbers quoted by the article, and copies the logs to res/. When the field results exist
%(res_fk/fk_results.mat), they are written to res_fk/mirage_fk.json, which stays out of git.
    here = mg_setup();
    J = struct();
    for nm = {'lift', 'learn', 'forget', 'deceive', 'residual'}
        f = fullfile(here, 'out', [nm{1}, '.mat']);
        if exist(f, 'file'), S = load(f); J.(nm{1}) = S.R; end
    end
    P = mg_par(); T = mg_testbed(P);
    J.par = P; J.clay = T.clay;
    mg_json(fullfile(here, 'res', 'mirage_go.json'), J);
    for nm = {'lift', 'learn', 'forget', 'deceive', 'residual'}
        f = fullfile(here, 'out', ['log_', nm{1}, '.txt']);
        if exist(f, 'file'), copyfile(f, fullfile(here, 'res', ['log_', nm{1}, '.txt'])); end
    end
    f = fullfile(here, 'res_fk', 'fk_results.mat');
    if exist(f, 'file')
        S = load(f); mg_json(fullfile(here, 'res_fk', 'mirage_fk.json'), S.R);
    end
    fprintf('collected into res/mirage_go.json\n');
end
