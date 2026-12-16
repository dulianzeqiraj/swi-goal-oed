function here = pb_setup()
%PB_SETUP  Adds the library of PROBIT-GO to the path, creates the output folders and returns the folder of
%the code.
    here = fileparts(mfilename('fullpath'));
    addpath(fullfile(here, 'lib'));
    for d = {'out', 'res', 'figs'}
        if ~exist(fullfile(here, d{1}), 'dir'), [~, ~] = mkdir(fullfile(here, d{1})); end   % no error if a parallel run made it
    end
end
