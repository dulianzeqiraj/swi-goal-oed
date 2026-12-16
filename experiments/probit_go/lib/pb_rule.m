function D = pb_rule(Co, scr, P, W, how)
%PB_RULE  What a chloride analysis tells about the depth u of the mixing zone at the sample (Sect. 3.3).
%
%   D = PB_RULE(Co, scr, P, W) for the measured chloride Co of a sample of geometry scr, the parameters P
%   (P.w, P.s, P.err) and the window W of that geometry (PB_WINDOW). With the measured fraction
%   f_o = (Co - Cf)/(Cs - Cf):
%     inside the window (f_lo <= f_o <= f_hi): a reading of u, D.kind = 'lin', D.y = T(f_o), D.r = tau(f_o)^2
%       (the transformed error of the analysis; the roughness s^2 is added by the caller);
%     below it: the event f <= f_o+ = max(f_o, 0) + 2 sd_f, i.e. u >= T(f_o+): D.kind = 'box',
%       D.lo = T(f_o+), D.hi = Inf;
%     above it: the event f >= f_o- = min(f_o, 1) - 2 sd_f, i.e. u <= T(f_o-): D.lo = -Inf, D.hi = T(f_o-);
%     an event that says nothing (f_o+ >= 1 or f_o- <= 0) gives D.kind = 'none'.
%   A value outside the reporting limits P.RL (if the field exists) is known only as '< RL(1)' or
%   '> RL(2)' and gives the event of the limit: f <= f(RL(1)) + 2 sd_f or f >= f(RL(2)) - 2 sd_f.
%   D = PB_RULE(Co, scr, P, W, how) with how = 'delta' transforms every value (f_o clipped to
%   [1e-6, 1 - 1e-6]) with the error tau(f_o)^2, and how = 'plain' does the same with no error of the
%   analysis (the practice that experiment E3 tests).
%   Co may be a vector; D is then a struct array.

    if nargin < 5, how = 'window'; end
    e = P.err; dC = e.Cs - e.Cf;
    sdf = @(f) sqrt((e.rel * (e.Cf + f * dC)).^2 + e.abs^2 + (e.sdCf * (1 - f)).^2 + (e.sdCs * f).^2) / dC;
    D = repmat(struct('kind', 'none', 'y', NaN, 'r', NaN, 'lo', -Inf, 'hi', Inf, 'fo', NaN), size(Co));
    RL = [-Inf Inf]; if isfield(P, 'RL'), RL = P.RL; end
    for k = 1:numel(Co)
        fo = (Co(k) - e.Cf) / dC; D(k).fo = fo;
        if strcmp(how, 'window') && (Co(k) < RL(1) || Co(k) > RL(2))
            % reported only as '< RL(1)' or '> RL(2)': the event at the limit, with the margin of the rule
            if Co(k) < RL(1)
                fl = (RL(1) - e.Cf) / dC; fu = fl + 2 * sdf(fl);
                if fu < 1, D(k).kind = 'box'; D(k).lo = pb_tinv(fu, scr, P.w, 1 - fu); D(k).hi = Inf; end
            else
                fl = (RL(2) - e.Cf) / dC; fd = fl - 2 * sdf(fl);
                if fd > 0, D(k).kind = 'box'; D(k).lo = -Inf; D(k).hi = pb_tinv(fd, scr, P.w, 1 - fd); end
            end
            continue
        end
        if ~strcmp(how, 'window')
            fc = min(max(fo, 1e-6), 1 - 1e-6);
            D(k).kind = 'lin'; D(k).y = pb_tinv(fc, scr, P.w);
            if strcmp(how, 'delta')
                [~, ~, df] = pb_fbar(D(k).y, scr, P.w);
                D(k).r = (sdf(fc) / abs(df))^2;
            else
                D(k).r = 0;
            end
            continue
        end
        if fo >= W.f(1) && fo <= W.f(2)
            D(k).kind = 'lin'; D(k).y = pb_tinv(fo, scr, P.w, 1 - fo);
            [~, ~, df] = pb_fbar(D(k).y, scr, P.w);
            D(k).r = (sdf(fo) / abs(df))^2;
        elseif fo < W.f(1)
            f0 = max(fo, 0); fu = f0 + 2 * sdf(f0);
            if fu < 1, D(k).kind = 'box'; D(k).lo = pb_tinv(fu, scr, P.w, 1 - fu); D(k).hi = Inf; end
        else
            f0 = min(fo, 1); fd = f0 - 2 * sdf(f0);
            if fd > 0, D(k).kind = 'box'; D(k).lo = -Inf; D(k).hi = pb_tinv(fd, scr, P.w, 1 - fd); end
        end
    end
end
