function g = df_tag(s, op, c0tag, C, dts, Qws, o, nT, gate, stepMask)
%DF_TAG Forward run of one tag along the realized fluxes (independent check of the ledger): the tag starts from
%   c0tag and receives the inflow of gateway gate ('sea' or 'lat' or 'none') only in the steps where stepMask is true.
N = op.N; c = c0tag(:);
for n = 1:nT
    if n == 1, cold = C(:, 1) * 0 + c0tag(:) * 0; end %#ok<NASGU>
    [~, q] = vdt_flux(op, C(:, n), Qws(n));
    [~, Jc] = vdt_res(s, op, C(:, n), q, c, dts(n), Qws(n));
    [~, ~, ~, parts] = vdt_res(s, op, zeros(N, 1), q, zeros(N, 1), dts(n), Qws(n));
    b = zeros(N, 1);
    if stepMask(n)
        switch gate
            case 'sea', b = -parts(:, 3);
            case 'lat', b = -parts(:, 4);
        end
    end
    c = Jc \ ((op.store / dts(n)) .* c + b);
end
g = o(:)' * c;
end
