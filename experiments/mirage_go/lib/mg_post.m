function [Cp, K] = mg_post(P0, Cxy, S, ns)
%MG_POST  Exact Gaussian posterior covariance of X0 given the first ns data (all data when ns is omitted).
%   Returns the posterior covariance Cp and the gain K (posterior mean = K y for a zero prior mean).
    if nargin < 4, ns = size(S, 1); end
    Ss = S(1:ns, 1:ns); C = Cxy(:, 1:ns);
    Lc = chol(Ss, 'lower');
    W = Lc \ C';                                       % ns-by-n
    Cp = P0 - W' * W; Cp = 0.5 * (Cp + Cp');
    if nargout > 1
        K = (Lc' \ W)';
    end
end
