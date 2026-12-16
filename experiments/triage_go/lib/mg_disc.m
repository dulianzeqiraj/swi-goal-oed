function [F, Qd] = mg_disc(A, Qc, dt, doublings)
%MG_DISC  Exact discretisation over a step dt: F = e^{A dt}, Qd = int_0^dt e^{As} diag(Qc) e^{A's} ds.
%
%   Van Loan's block exponential is applied on the small step dt/2^doublings (the diffusion operator is
%   stiff) and the covariance is doubled: Qd(2t) = F(t) Qd(t) F(t)' + Qd(t).

    if nargin < 4, doublings = 10; end
    n = size(A, 1); h = dt / 2^doublings;
    M = [-A, diag(Qc); zeros(n), A'];
    E = expm(M * h);
    Fh = E(n+1:end, n+1:end)';
    Qh = Fh * E(1:n, n+1:end); Qh = 0.5 * (Qh + Qh');
    for k = 1:doublings
        Qh = Fh * Qh * Fh' + Qh;
        Fh = Fh * Fh;
    end
    F = expm(A * dt);
    Qd = 0.5 * (Qh + Qh');
end
