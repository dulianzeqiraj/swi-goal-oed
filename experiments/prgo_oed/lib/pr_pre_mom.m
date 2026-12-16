function Q = pr_pre_mom(E, yref, qref, gn, offset)
%PR_PRE_MOM  Design problem from simulated moments, for affine estimates of the goal of a non-linear model.
%   Q = PR_PRE_MOM(E, yref, qref, gn) centres the moments E of PR_FK_MOMENTS at the reference (yref, qref):
%   Q.A(:,:,k) = E_k[(y-yref)(y-yref)'], Q.b(:,k) = E_k[(y-yref)(q-qref)], Q.s(k) = E_k[(q-qref)^2].
%   The risk of the estimate qref + a'*(y_S + noise - yref_S) under prior k is then
%   a'*Gn*a + s_k - 2*a'*b_k + a'*A_k*a, exactly, whatever the model and the law of the prior.
%   PR_PRE_MOM(E, yref, qref, gn, true) adds a last candidate that is the constant 1 without noise, so that a
%   design that holds it has a free offset: Q.m = m + 1 and Q.fix = m + 1.
    if nargin < 5, offset = false; end
    [m, K] = size(E.Ey); yref = yref(:); gn = gn(:);
    mm = m + double(offset); Q.m = mm; Q.K = K; Q.gn = [gn; zeros(double(offset), 1)];
    Q.A = zeros(mm, mm, K); Q.b = zeros(mm, K); Q.s = zeros(1, K); Q.fix = [];
    for k = 1:K
        mu = E.Ey(:, k) - yref; be = E.Eq(k) - qref;
        A = E.Eyy(:, :, k) - E.Ey(:, k) * yref' - yref * E.Ey(:, k)' + yref * yref';
        b = E.Eyq(:, k) - yref * E.Eq(k) - E.Ey(:, k) * qref + yref * qref;
        s = E.Eqq(k) - 2 * qref * E.Eq(k) + qref^2;
        if offset
            A = [A mu; mu' 1]; b = [b; be]; %#ok<AGROW>
        end
        Q.A(:, :, k) = 0.5 * (A + A'); Q.b(:, k) = b; Q.s(k) = s;
    end
    if offset, Q.fix = mm; end
end
