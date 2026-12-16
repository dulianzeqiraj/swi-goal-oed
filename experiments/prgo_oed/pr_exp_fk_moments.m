function pr_exp_fk_moments(N)
%PR_EXP_FK_MOMENTS  Field study, step 1: moments of heads and goal under every prior of the class.
%   Runs the non-linear flow model N times (default 4000) for the nominal prior and for each of the 12
%   vertices of the class, once with the seed of the design sample and once with the seed of the validation
%   sample. Writes out/fk_moments.mat (EA: design sample, EB: validation sample, order: nominal, vertices).
    if nargin < 1, N = 4000; end
    here = pr_setup(); t0 = tic;
    F = pr_fk_model(); V = pr_fk_solver(F.R); C = pr_fk_class(F);
    pri = [{C.nom}, C.pr];
    EA = pr_fk_moments(V, F.cell, pri, N, 101); fprintf('design sample: %.0f s\n', toc(t0));
    EB = pr_fk_moments(V, F.cell, pri, N, 202); fprintf('validation sample: %.0f s\n', toc(t0));
    save('-v7', fullfile(here, 'out', 'fk_moments.mat'), 'EA', 'EB', 'N');
end
