function yg_exp_hesswin()
%YG_EXP_HESSWIN  E10b. The excess cost of a linear window rule as an exact quadratic form (Proposition 2):
%   J(x) - J* = (x - x*)' W E_x[xi xi'] (x - x*), xi = Delta(z)^{-1} w. (i) Check of the identity at random
%   stabilising rules far from and near the optimum; (ii) the Hessian 2 W E*[xi xi'] at the optimum for the
%   windows 4 + 4 and 4 + 5, against the finite-difference Hessians of E10; (iii) the same with the raw window
%   (no filtering), which is not the Hessian.
    here = yg_setup(); P = yg_par();
    W = {struct('na', 4, 'nb', 4, 'k0', 0, 'name', '4 rates, 4 readings'), ...
         struct('na', 4, 'nb', 5, 'k0', 0, 'name', '4 rates, 5 readings')};
    E.win = {}; randn('state', 515);
    for iw = 1:2
        ws = W{iw};
        [M, o] = yg_hesswin(P, ws);
        ev = sort(eig(2 * M));
        % the raw window, unfiltered: E*[w w'] (not the Hessian)
        Gq = yg_lqg(P.A0, P.B0, P.C, P.V, P.Sw, P.Q, P.R);
        [Fc, Gc, Hc, Dc] = yg_window(o.xs(1:2 * ws.nb)', o.xs(2 * ws.nb + 1:end)', 2);
        S = yg_winsys(P, Fc, Gc, Hc, Dc, max(ws.nb, ws.na));
        Hw = window_map(S, ws); Cw = Hw.H * S.Sig * Hw.H' + Hw.J * S.N * Hw.J';
        evraw = sort(eig(2 * Gq.W * (Cw + Cw') / 2));
        % identity at random stabilising rules: relative perturbations of size s
        sc = [1e-3 1e-2 0.03 0.1 0.3]; chk = NaN(numel(sc) * 4, 4); r = 0;
        for s = sc
            got = 0; tries = 0;
            while got < 4 && tries < 400
                tries = tries + 1;
                x = o.xs + s * max(abs(o.xs), 0.05) .* randn(size(o.xs));
                [~, oo] = yg_hesswin(P, ws, x);
                if ~isfinite(oo.J), continue; end
                got = got + 1; r = r + 1;
                chk(r, :) = [s, (oo.J - oo.Js) / oo.Js, oo.quad / oo.Js, abs(oo.gap) / max(oo.J - oo.Js, eps)];
            end
        end
        chk = chk(1:r, :);
        E.win{iw} = struct('name', ws.name, 'na', ws.na, 'nb', ws.nb, 'eig', ev', 'cond', ev(end) / ev(1), ...
            'eig_raw', evraw', 'chk', chk, 'maxrel', max(chk(:, 4)));
        fprintf('%s: Hessian 2W E[xi xi''] eigenvalues %.5e ... %.5e (cond %.3e); raw window %.3e ... %.3e\n', ...
            ws.name, ev(1), ev(end), ev(end) / ev(1), evraw(1), evraw(end));
        fprintf('   identity at %d random stabilising rules (excess %.2e to %.2e of J*): largest relative gap %.2e\n', ...
            r, min(chk(:, 2)), max(chk(:, 2)), max(chk(:, 4)));
    end
    E10b = E; %#ok<NASGU>
    save(fullfile(here, 'out', 'E10b_hesswin.mat'), 'E10b', '-v7');
end

function o = window_map(S, ws)
    ny = S.ny; nn = size(S.N, 1); rows = {}; jrows = {};
    for j = 0:ws.nb - 1
        if j == 0, rows{end + 1} = S.Hy; jrows{end + 1} = S.Jy; %#ok<AGROW>
        else
            Rj = zeros(ny, S.ns); Rj(:, S.iy((j - 1) * ny + (1:ny))) = eye(ny);
            rows{end + 1} = Rj; jrows{end + 1} = zeros(ny, nn); %#ok<AGROW>
        end
    end
    for j = 1:ws.na
        Rj = zeros(1, S.ns); Rj(S.iq(j)) = 1; rows{end + 1} = Rj; jrows{end + 1} = zeros(1, nn); %#ok<AGROW>
    end
    o.H = vertcat(rows{:}); o.J = vertcat(jrows{:});
end
