function Mb = pr_envelope(Ms, mode, Mref)
%PR_ENVELOPE  A matrix that dominates every prior of the class in the Loewner order.
%   Mb = PR_ENVELOPE(Ms, 'inflate', Mref) returns tau*Mref with the smallest tau such that tau*Mref - Ms{k}
%   is positive semidefinite for all k (the reference prior inflated until it covers the class).
%   Mb = PR_ENVELOPE(Ms, 'fold') joins the matrices one after the other: for two positive definite matrices
%   A and B = L*L', with inv(L)*A*inv(L') = V*D*V', the matrix L*V*max(D, I)*V'*L' dominates both and no
%   matrix below it does.
    if nargin < 2, mode = 'fold'; end
    switch mode
        case 'inflate'
            L = chol(Mref, 'lower'); tau = 0;
            for j = 1:numel(Ms)
                C = L \ Ms{j} / L'; tau = max(tau, max(eig(0.5 * (C + C'))));
            end
            Mb = tau * Mref;
        case 'fold'
            Mb = Ms{1};
            for j = 2:numel(Ms)
                L = chol(Mb, 'lower'); C = L \ Ms{j} / L'; [V, D] = eig(0.5 * (C + C'));
                Mb = L * V * diag(max(diag(D), 1)) * V' * L'; Mb = 0.5 * (Mb + Mb');
            end
        otherwise
            error('pr_envelope: unknown mode %s', mode);
    end
end
