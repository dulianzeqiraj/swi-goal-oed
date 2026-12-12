function Q = pb_post(mu, P, lin, lat, opt)
%PB_POST  The exact posterior of Theorem 1: a Gaussian state read linearly and through censored, classed or
%binary values of latent Gaussian variables.
%
%   Q = PB_POST(mu, P, lin, lat, opt) for the prior x ~ N(mu, P) (n-by-1, n-by-n), the linear readings
%   lin.y = lin.H x + e, e ~ N(0, lin.R) (lin may be empty or have zero rows), and the latent values
%   v = lat.G x + eta, eta ~ N(0, lat.T), of which only the events lat.lo <= v <= lat.hi are known (q
%   rows; an uncensored transformed value belongs in lin). opt is passed to PB_TMVN.
%   With (m, S) the Kalman posterior given lin, Sv = G S G' + T and B = S G' / Sv, the posterior is
%       x | data  =  m + B (V - G m) + W,   V ~ N(G m, Sv) truncated to [lo, hi],  W ~ N(0, S - B G S),
%   V and W independent; its mean and covariance follow from those of V, and the evidence is
%       p(data) = N(y; H mu, H P H' + R) * Pr{V in [lo, hi]}.
%   Fields: m, S (Gaussian part), mv, Sv, B, Sw (= S - B G S), Cxv (= S G', the covariance of x and V),
%   tm (output of PB_TMVN), mean, cov,
%   loglin, logp, logZ (= loglin + logp, the log evidence of the linear readings and of the events), and
%   G, lo, hi.

    if nargin < 5, opt = struct(); end
    mu = mu(:); n = numel(mu);
    m = mu; S = P; loglin = 0;
    if ~isempty(lin) && isfield(lin, 'H') && ~isempty(lin.H)
        H = lin.H; R = lin.R; y = lin.y(:);
        Sy = H * S * H' + R; Sy = 0.5 * (Sy + Sy');
        Ly = chol(Sy, 'lower');
        r = y - H * m;
        a = Ly \ r;
        loglin = -0.5 * (a' * a) - sum(log(diag(Ly))) - 0.5 * numel(y) * log(2 * pi);
        K = (S * H') / Sy;
        IKH = eye(n) - K * H;
        m = m + K * r;
        S = IKH * S * IKH' + K * R * K'; S = 0.5 * (S + S');     % Joseph form
    end
    Q.m = m; Q.S = S; Q.loglin = loglin;
    if isempty(lat) || ~isfield(lat, 'G') || isempty(lat.G)
        Q.mv = zeros(0, 1); Q.Sv = zeros(0); Q.B = zeros(n, 0); Q.Sw = S;
        Q.tm = pb_tmvn(zeros(0, 1), zeros(0), zeros(0, 1), zeros(0, 1), opt);
        Q.mean = m; Q.cov = S; Q.logp = 0; Q.logZ = loglin;
        Q.G = zeros(0, n); Q.lo = zeros(0, 1); Q.hi = zeros(0, 1); Q.Cxv = zeros(n, 0);
        return
    end
    G = lat.G;
    Sv = G * S * G' + lat.T; Sv = 0.5 * (Sv + Sv');
    B = (S * G') / Sv;
    mv = G * m;
    tm = pb_tmvn(mv, Sv, lat.lo, lat.hi, opt);
    Sw = S - B * G * S; Sw = 0.5 * (Sw + Sw');
    Q.mv = mv; Q.Sv = Sv; Q.B = B; Q.Sw = Sw; Q.tm = tm;
    if isfield(tm, 'mean')
        Q.mean = m + B * (tm.mean - mv);
        Q.cov = Sw + B * tm.cov * B'; Q.cov = 0.5 * (Q.cov + Q.cov');
    else                                                   % opt.moments = false: evidence only
        Q.mean = NaN(n, 1); Q.cov = NaN(n);
    end
    Q.logp = tm.logp; Q.logZ = loglin + tm.logp;
    Q.G = G; Q.lo = lat.lo(:); Q.hi = lat.hi(:);
    Q.Cxv = S * G';
end
