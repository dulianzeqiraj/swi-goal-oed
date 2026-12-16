%TR2_EXPERIMENT Second part of TRASHËGIMIA-GO on the synthetic section of DEFTERI-GO (generic; no site data).
%   The first part (tr_experiment) reduced the prior of the onset field to the footprint of the sample. This part
%   asks what that footprint is, what one sample can and cannot say, and what then decides the answer:
%     1. two footprints, the ledger (provenance, frozen fluxes) and the lever (exact gradient of the coupled model,
%        tr2_lever), and an exact identity for finite changes of the onset field (tr2_identity, tr2_audit);
%     2. the manifold of the sample from "no relic water" to "the zone full of sea water" (tr2_manifold), i.e. the
%        identified set of the caused share for one sample;
%     3. the shape of the relic field: the caused share reads the field through two levers (pumped and natural);
%        bounds over all fields by linear programming on the levers, random fields, full runs as tests (tr2_runs);
%     4. five priors over many truths, the record that decides (past or future, wells shut), the sample that can
%        still be taken today from a borehole (levers of every cell from the tangent-linear model, tr2_tangent),
%        and the posterior with shape uncertainty (tr2_analysis). Figures: tr2_figs.
%   Run from the repository root, after tr_experiment:
%       octave --no-gui --eval "run('experiments/trashegimia_go/tr2_experiment.m')"
%   About 1 h 50 min in one process (sum of the pieces of the run reported in the README). The manifold and the
%   full-run tests are independent pieces that can run side by side, e.g. tr2_manifold(k, 4) for k = 1..4 and
%   tr2_runs(k) for k = 1..7 in separate processes; this script then only assembles what it finds.
here = fileparts(mfilename('fullpath')); if isempty(here), here = pwd; end
addpath(here); tr2_setup(); out = fullfile(here, 'out'); T0 = tic;
if ~exist(fullfile(out, 'tr2_manifold.mat'), 'file'), tr2_manifold(); end
dC = 19320;
A = tr2_audit(); er = @(k) abs(A.out(:, k) - A.out(:, 1)) ./ abs(A.out(:, 1));
fprintf('--- 0. the twelve random fields of the first part at QX (same fields: largest difference of the sample %.1e)\n', A.same);
fprintf('dG/da at QX: ledger %.6f, lever %.6f\n', A.dLda, A.dVda);
for k = 1:12
    fprintf('field %2d (%4d m, amplitude %.3f): change of the sample %+7.1f mg/L; ledger %+7.1f, ledger x %.3f %+7.1f, lever %+7.1f; identity %+7.1f = inheritance %+7.1f + changed paths %+6.1f\n', ...
        k, A.ell(k), A.amp(k), dC * A.out(k, 1), dC * A.out(k, 2), A.gam, dC * A.out(k, 3), dC * A.out(k, 4), dC * A.out(k, 5), dC * A.out(k, 6), dC * A.out(k, 7));
end
fprintf('prediction error of the change: ledger median %.2f %% (max %.1f %%, %.1f mg/L); ledger x factor median %.2f %% (max %.1f %%, %.1f mg/L); lever median %.2f %% (max %.1f %%, %.1f mg/L)\n', ...
    100 * median(er(2)), 100 * max(er(2)), dC * max(abs(A.out(:, 2) - A.out(:, 1))), 100 * median(er(3)), 100 * max(er(3)), dC * max(abs(A.out(:, 3) - A.out(:, 1))), ...
    100 * median(er(4)), 100 * max(er(4)), dC * max(abs(A.out(:, 4) - A.out(:, 1))));
fprintf('exact identity: largest relative closure error %.1e; changed paths carry %.1f to %.1f %% of the inheritance term, with the opposite sign\n', ...
    max(er(5)), 100 * min(-A.out(:, 7) ./ A.out(:, 6)), 100 * max(-A.out(:, 7) ./ A.out(:, 6)));
V1 = load(fullfile(out, 'tr_results.mat'), 'itN', 'itI');
fprintf('calibration at QX from a = 0.5: Newton with the lever reaches 1e-5 in %d runs and 1e-9 in %d runs (first part: %d runs with the ledger and secants, %d with regula falsi, to 1e-5); errors of the sample %s\n', ...
    A.runs5, A.runs9, V1.itN, V1.itI + 2, mat2str(A.newton(:, 2)', 3));
save('-v7', fullfile(out, 'tr2_audit.mat'), '-struct', 'A');
for k = 1:7
    if ~exist(fullfile(out, 'tr2_pts', sprintf('run_%d.mat', k)), 'file'), tr2_runs(k); end
end
An = tr2_analysis();
fprintf('total %.1f min (audit and analysis; add the manifold and the full-run tests when they were not found)\n', toc(T0) / 60);
