function [X0, Y, Yn] = mg_simdata(B, P0, ntw, L0, Lp)
%MG_SIMDATA  Draws ntw truths X0 ~ N(0, P0) and their data y = Phi X0 + (process noise) + e from the batch
%law B of MG_BATCH. Yn are the data without observation noise (the predictions of an ensemble member).
%   L0 and Lp (optional) are factors of P0 and of the process-noise covariance B.Sp (L L' = covariance).
    if nargin < 4 || isempty(L0), L0 = mg_factor(P0); end
    if nargin < 5 || isempty(Lp), Lp = mg_factor(B.Sp); end
    X0 = randn(ntw, size(L0, 2)) * L0';
    Yn = X0 * B.Phi' + randn(ntw, size(Lp, 2)) * Lp';
    Y = Yn + randn(size(Yn)) .* sqrt(B.R)';
end
