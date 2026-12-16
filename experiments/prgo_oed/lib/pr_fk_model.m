function F = pr_fk_model()
%PR_FK_MODEL  The published field model of the Fushe-Kuqe aquifer and the candidate wells of the design.
%   F = PR_FK_MODEL() calls src/fushe_kuqe_field_design.m unchanged (confined areal flow on the polygon of
%   the aquifer, grid of 0.25 km, conductivity interpolated from the wells, pilot zones of log-conductivity,
%   goal = intruded area) and adds what the design needs:
%   F.G     m-by-n sensitivities of the head at the candidate wells to the zone multipliers (m)
%   F.h     1-by-n sensitivity of the intruded area (km2)
%   F.gn    m-by-1 noise variances of a head measurement (m2)
%   F.id    names of the candidate wells; F.xy their coordinates (km, local frame); F.cell their cells
%   F.R     the struct of the builder (grid, baseline head, zones, operator)
%   A candidate is a well of sheet 2_All_Wells whose cell is active and not on the coast; wells that share
%   a cell are counted once. In GNU Octave the workbook is read through the stand-ins of
%   experiments/prova_go/octave_compat (CSV copies of the two sheets).
    here = fileparts(mfilename('fullpath')); root = fullfile(here, '..', '..', '..');
    addpath(fullfile(root, 'src'));
    if exist('OCTAVE_VERSION', 'builtin')
        addpath(fullfile(root, 'experiments', 'prova_go', 'octave_compat'));
    end
    R = fushe_kuqe_field_design(fullfile(root, 'data', 'Fushe_Kuqe_All_Data.xlsx'), struct());
    ids = cellstr(R.wellID); nw = size(R.Wk, 1); cellOf = zeros(nw, 1);
    for w = 1:nw
        jj = round(R.Wk(w, 2) / R.dx) + 1; ii = round(R.Wk(w, 1) / R.dx) + 1;
        if jj >= 1 && jj <= R.ny && ii >= 1 && ii <= R.nx && R.idx(jj, ii) > 0 && ~R.coast(jj, ii)
            cellOf(w) = R.idx(jj, ii);
        end
    end
    ok = find(cellOf > 0); [~, iu] = unique(cellOf(ok), 'first'); ok = ok(sort(iu));
    F.R = R; F.G = R.S(cellOf(ok), :); F.h = R.Hg; F.gn = R.P.sn^2 * ones(numel(ok), 1);
    F.id = ids(ok); F.xy = R.Wk(ok, 1:2); F.Kw = R.Wk(ok, 3); F.cell = cellOf(ok);
    F.KwAll = R.Wk(:, 3); F.idAll = ids; F.xyAll = R.Wk(:, 1:2);
    F.nw = nw; F.pil = R.pil; F.zfac = R.zfac(:)'; F.zK = R.zK(:)';
    F.zfacH = 1 + (F.zK < 150) + (F.zK < 75);           % the harmonised facies rule of the builder
    F.h0w = R.h0(F.cell);
end
