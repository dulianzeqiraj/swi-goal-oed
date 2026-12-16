function here = pr_setup()
%PR_SETUP  Path and output folders of PR-GO-OED. Returns the folder of the experiment.
    here = fileparts(mfilename('fullpath'));
    addpath(fullfile(here, 'lib'));
    d = {'out', 'res', 'figs'};
    for q = 1:numel(d)
        if ~exist(fullfile(here, d{q}), 'dir'), mkdir(fullfile(here, d{q})); end
    end
end
