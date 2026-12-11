function pb_collect()
%PB_COLLECT  Gathers the results of the synthetic experiments (out/*.mat) into res/probit_go.json, the numbers
%quoted by the article, and copies the logs to res/. When the field results exist (res_fk/fk_probit.mat),
%they are written to res_fk/probit_fk.json, which stays out of git.
    here = pb_setup();
    J = struct();
    names = {'exact', 'screen', 'lab', 'info', 'drop', 'evidence', 'filter', 'compare', 'example', 'profile'};
    for nm = names
        f = fullfile(here, 'out', [nm{1}, '.mat']);
        if exist(f, 'file'), S = load(f); J.(nm{1}) = strip(S.R); end
    end
    P = pb_par(); J.par = P;
    Z = pb_system(P);
    flim = (P.Clim - P.err.Cf) / (P.err.Cs - P.err.Cf);
    Tl = pb_tinv(flim, struct('kind', 'box', 'z1', P.screen(1), 'z2', P.screen(2)), P.w);
    sd = sqrt(diag(Z.P0(Z.iz, Z.iz)))';
    J.sys = struct('N', Z.N, 'zbar', Z.zbar(:)', 'xz', Z.xz(:)', 'sd0', sd, 'flim', flim, 'Tl', Tl, ...
                   'p0', 1 - mg_ncdf((Tl - Z.zbar(4)) / sqrt(sd(4)^2 + P.s^2)), 'corr', corrz(Z.P0(Z.iz, Z.iz)));
    mg_json(fullfile(here, 'res', 'probit_go.json'), J);
    for nm = names
        f = fullfile(here, 'out', ['log_', nm{1}, '.txt']);
        if exist(f, 'file'), copyfile(f, fullfile(here, 'res', ['log_', nm{1}, '.txt'])); end
    end
    f = fullfile(here, 'res_fk', 'fk_probit.mat');
    if exist(f, 'file')
        S = load(f); mg_json(fullfile(here, 'res_fk', 'probit_fk.json'), strip(S.R));
    end
    fprintf('collected into res/probit_go.json\n');
end

function R = strip(R)
% Drops the long series that only the figures read (they stay in out/*.mat).
    if ~isstruct(R), return; end
    for f = fieldnames(R)'
        v = R.(f{1});
        if isstruct(v) && isscalar(v)
            R.(f{1}) = strip(v);
        elseif isnumeric(v) && numel(v) > 4000
            R = rmfield(R, f{1});
        end
    end
end

function C = corrz(S)
    d = sqrt(diag(S)); C = S ./ (d * d');
end
