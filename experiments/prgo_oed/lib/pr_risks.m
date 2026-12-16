function r = pr_risks(Q, S, a, gneff)
%PR_RISKS  Mean-square error of the estimate with weights a on the sensors S under each prior of the class.
%   r(k) = a'*Gn*a + c'*M_k*c with c = h' - G_S'*a, written with the data-space quantities of PR_PRE:
%   r(k) = a'*Gn*a + s_k - 2*a'*b_k + a'*A_k*a.
    S = S(:)'; a = a(:);
    if nargin < 4 || isempty(gneff), gneff = Q.gn(S); end
    r = zeros(1, Q.K); nz = sum(gneff(:) .* a.^2);
    for j = 1:Q.K
        r(j) = nz + Q.s(j) - 2 * (a' * Q.b(S, j)) + a' * Q.A(S, S, j) * a;
    end
end
