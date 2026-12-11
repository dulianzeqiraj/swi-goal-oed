function here = vt_setup()
%VT_SETUP  Adds the library of VITET-GO to the path, creates the output folders and returns the folder of
%the code.
    here = fileparts(mfilename('fullpath'));
    addpath(fullfile(here, 'lib'));
    for d = {'out', 'res', 'figs'}
        if ~exist(fullfile(here, d{1}), 'dir'), [~, ~] = mkdir(fullfile(here, d{1})); end
    end
end
