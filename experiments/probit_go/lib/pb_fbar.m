function [f, fc, df] = pb_fbar(u, scr, w)
%PB_FBAR  Seawater fraction of a sample drawn from a dispersive mixing zone whose centre (the 50 % surface)
%lies at depth u, for the profile c(z) = Phi((z - u)/w) (depths below sea level, positive down).
%
%   [f, fc, df] = PB_FBAR(u, scr, w) returns the fraction f, its complement fc = 1 - f (computed without
%   cancellation) and the derivative df = d f / d u (< 0), for an array u and one sampling geometry scr:
%     scr.kind = 'point'  a sample at depth scr.z:              f = Phi((z - u)/w);
%     scr.kind = 'gauss'  inflow weights N(scr.z, scr.sq^2):    f = Phi((z - u)/sqrt(w^2 + sq^2));
%     scr.kind = 'box'    a screen from scr.z1 to scr.z2 with uniform inflow:
%                         f = (w/l) [G((z2 - u)/w) - G((z1 - u)/w)],  l = z2 - z1,
%   where G(v) = v Phi(v) + phi(v) is the antiderivative of Phi; G is evaluated through the scaled
%   complementary error function, and by its asymptotic series for v < -20, so that tails of the order of
%   1e-300 keep their relative precision.

    switch scr.kind
        case 'point'
            v = (scr.z - u) / w;
            f = mg_ncdf(v); fc = mg_ncdf(-v); df = -npdf(v) / w;
        case 'gauss'
            we = sqrt(w^2 + scr.sq^2); v = (scr.z - u) / we;
            f = mg_ncdf(v); fc = mg_ncdf(-v); df = -npdf(v) / we;
        case 'box'
            l = scr.z2 - scr.z1;
            if l < 1e-9 * w
                [f, fc, df] = pb_fbar(u, struct('kind', 'point', 'z', 0.5 * (scr.z1 + scr.z2)), w);
                return
            end
            a2 = (scr.z2 - u) / w; a1 = (scr.z1 - u) / w;
            f = (w / l) * (Gf(a2) - Gf(a1));
            fc = (w / l) * (Gf(-a1) - Gf(-a2));        % 1 - f = mean of Phi((u - z)/w) over the screen
            df = -(mg_ncdf(a2) - mg_ncdf(a1)) / l;
            up = a1 > 0;                                % both ends in the upper tail: difference of the
            if any(up(:))                               % two upper tails, without cancellation
                df(up) = -(mg_ncdf(-a1(up)) - mg_ncdf(-a2(up))) / l;
            end
            sm = f > fc;                                % the smaller one is exact; the other is 1 minus it
            f(sm) = 1 - fc(sm); fc(~sm) = 1 - f(~sm);
        otherwise
            error('pb_fbar: unknown kind %s', scr.kind);
    end
end

function g = Gf(v)
% G(v) = v Phi(v) + phi(v) = phi(v) (1 + v R(v)), R(v) = Phi(v)/phi(v) (lower Mills ratio).
    g = zeros(size(v));
    pos = v >= 0;
    g(pos) = v(pos) .* mg_ncdf(v(pos)) + npdf(v(pos));
    mid = ~pos & v >= -20;
    if any(mid(:))
        vm = v(mid);
        R = sqrt(pi / 2) * erfcx(-vm / sqrt(2));
        g(mid) = npdf(vm) .* (1 + vm .* R);
    end
    far = v < -20;
    if any(far(:))
        x2 = 1 ./ v(far).^2;
        g(far) = npdf(v(far)) .* x2 .* (1 - 3 * x2 .* (1 - 5 * x2 .* (1 - 7 * x2 .* (1 - 9 * x2 .* (1 - 11 * x2)))));
    end
end

function p = npdf(v)
    p = exp(-0.5 * v.^2) / sqrt(2 * pi);
end
