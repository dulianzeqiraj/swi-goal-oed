function here = tr2_setup()
%TR2_SETUP Paths of the second part of TRASHËGIMIA-GO (ledger and lever, identified set, deciding record).
here = fileparts(mfilename('fullpath'));
dg = fullfile(here, '..', 'defteri_go');
addpath(here); addpath(dg); addpath(fullfile(dg, 'lib'));
addpath(fullfile(here, '..', '..', 'chloride_fk', 'matlab'));     % fkcl_vd_init
end
