function here = rg_setup()
%RG_SETUP Paths of RELIC-GO (relic or modern seawater: operator bounds for the origin of chloride).
%   The transport library is that of LEDGER-GO (experiments/defteri_go/lib), the synthetic section that of
%   LEDGER-GO and LEGACY-GO (df_cfg, df_section, df_natural, tr_base), the grid that of the chloride study
%   (chloride_fk/matlab/fkcl_vd_init).
here = fileparts(mfilename('fullpath'));
ex = fileparts(here);
addpath(here); addpath(fullfile(here, 'lib'));
addpath(fullfile(ex, 'defteri_go')); addpath(fullfile(ex, 'defteri_go', 'lib'));
addpath(fullfile(ex, 'trashegimia_go'));
addpath(fullfile(fileparts(ex), 'chloride_fk', 'matlab'));
if exist('OCTAVE_VERSION', 'builtin') ~= 0
    warning('off', 'Octave:shadowed-function');
end
end
