function D = tg_dict(Z, n, types)
%TG_DICT  Signatures of the anomalies in a window of n daily readings (Section 2 of the article).
%
%   D = TG_DICT(Z, n) for the system Z of TG_SYSTEM. The data of the window are ordered by day, then by
%   sensor (Z.m readings a day, the gauge last when there is one). An anomaly of unit amplitude that starts
%   on day tau (1 <= tau <= n) adds to the data the column of D.F:
%     surge    the sea jumps by 1 m after reading tau-1 and decays with time constant tau_s;
%     drought  the recharge steps by 1 m/yr after reading tau-1;
%     Ejump    the abstraction steps by 1 m3/d per km of coast after reading tau-1;
%     spike    reading tau of piezometer i is off by 1 m;
%     offset   piezometer i reads 1 m too high from reading tau on;
%     drift    piezometer i drifts at 1 m/yr from reading tau-1.
%   The events act through the dynamics: the response on day k >= tau is H F^(k-tau+1) e_j. Faults act on
%   one piezometer only. types (optional) restricts the dictionary to a cell array of these names.
%   Fields: F (n*m-by-J), type (1-by-J cell), sensor (0 for events), tau, kind ('event' or 'fault'),
%   R (struct of the m-by-n responses H F^d e_j of the events), names.

    if nargin < 3, types = {'surge', 'drought', 'Ejump', 'spike', 'offset', 'drift'}; end
    m = Z.m; nobs = Z.nobs; Ny = n * m; dt = Z.T.P.dt;
    ev = struct('surge', Z.j.surge, 'drought', Z.j.drought, 'Ejump', Z.j.E);
    R = struct();
    for nm = fieldnames(ev)'
        e = zeros(Z.N, 1); e(ev.(nm{1})) = 1; r = zeros(m, n);
        x = e;
        for d = 1:n
            x = Z.F * x; r(:, d) = Z.H * x;
        end
        R.(nm{1}) = r;
    end
    cols = {}; type = {}; sensor = []; tau = []; kind = {};
    for t = 1:numel(types)
        ty = types{t};
        switch ty
            case {'surge', 'drought', 'Ejump'}
                r = R.(ty);
                for k0 = 1:n
                    f = zeros(m, n); f(:, k0:n) = r(:, 1:n - k0 + 1);
                    cols{end+1} = f(:); type{end+1} = ty; sensor(end+1) = 0; tau(end+1) = k0; kind{end+1} = 'event';
                end
            case {'spike', 'offset', 'drift'}
                for i = 1:nobs
                    for k0 = 1:n
                        f = zeros(m, n);
                        switch ty
                            case 'spike', f(i, k0) = 1;
                            case 'offset', f(i, k0:n) = 1;
                            case 'drift', f(i, k0:n) = (1:n - k0 + 1) * dt;
                        end
                        cols{end+1} = f(:); type{end+1} = ty; sensor(end+1) = i; tau(end+1) = k0; kind{end+1} = 'fault';
                    end
                end
        end
    end
    D.F = cell2mat(cols); D.type = type; D.sensor = sensor; D.tau = tau; D.kind = kind; D.R = R;
    D.n = n; D.m = m; D.names = types;
end
