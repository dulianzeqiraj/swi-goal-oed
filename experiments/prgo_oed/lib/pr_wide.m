function [d2, u, vblue] = pr_wide(GS, h, gnS, M0)
%PR_WIDE  What a network cannot see of the goal, and the prior-free variance when it sees all of it.
%   [d2, u, vblue] = PR_WIDE(GS, h, gnS, M0), with GS the sensitivities of the chosen sensors:
%   d2 = min_a c'*M0*c with c = h' - GS'*a, the squared M0-distance of the goal from the span of the sensor
%   rows; u = d2/(h*M0*h'), the unseen share of the prior variance of the goal; vblue = min{a'*Gn*a :
%   GS'*a = h'}, the variance of the best linear unbiased estimate, finite only when the span holds the goal
%   (otherwise Inf). For the priors gamma*M0, v(S; gamma*M0)/gamma tends to d2 as gamma grows, and
%   v(S; gamma*M0) tends to vblue when d2 = 0.
    h = h(:); A = GS * M0 * GS'; b = GS * M0 * h; s = h' * M0 * h;
    d2 = max(s - b' * pinv(A) * b, 0); u = d2 / s;
    a = pinv(GS') * h;
    if norm(GS' * a - h) <= 1e-9 * norm(h)
        % minimum of a'*Gn*a on the affine set GS'*a = h'
        W = diag(1 ./ gnS(:)); a = W * GS * pinv(GS' * W * GS) * h; vblue = a' * diag(gnS(:)) * a;
    else
        vblue = inf;
    end
end
