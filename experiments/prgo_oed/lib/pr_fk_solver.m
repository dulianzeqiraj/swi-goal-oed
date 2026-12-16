function V = pr_fk_solver(R, zone)
%PR_FK_SOLVER  Vectorised form of the flow operator of the published builder.
%   V = PR_FK_SOLVER(R) prepares the lists of neighbours of the active cells of the builder struct R;
%   V.solve(theta) returns the heads for the zone multipliers theta of log-conductivity and V.goal(h) the
%   intruded area (km2). The operator is the one of assemble() in src/fushe_kuqe_field_design.m: transmissivity
%   K0c.*exp(theta(zone))*b, arithmetic mean on the faces, recharge R*dx^2, head zero on the coastal cells.
%   PR_FK_SOLVER(R, zone) uses another zone vector (one zone index per active cell).
    if nargin < 2, zone = R.zone; end
    Nc = R.Nc; cst = R.coast(R.act); nb = [-1 0; 1 0; 0 -1; 0 1]; kk = []; ll = [];
    for q = 1:4
        jj = R.aj + nb(q, 1); ii = R.ai + nb(q, 2);
        ok = jj >= 1 & jj <= R.ny & ii >= 1 & ii <= R.nx & ~cst;
        l = zeros(Nc, 1); l(ok) = R.idx(sub2ind([R.ny R.nx], jj(ok), ii(ok)));
        ok = ok & l > 0;
        kk = [kk; find(ok)]; ll = [ll; l(ok)]; %#ok<AGROW>
    end
    V.kk = kk; V.ll = ll; V.cst = find(cst); V.Nc = Nc; V.zone = zone(:);
    V.K0c = R.K0c; V.b = R.P.b; V.rhs = -R.P.R * R.dxm^2 * double(~cst);
    V.area = R.area; V.hcrit = R.hcrit;
    V.solve = @(theta) solve(V, theta);
    V.goal = @(h) sum(V.area * (1 ./ (1 + exp(-(V.hcrit - h) / 0.15)))) / 1e6;
end

function h = solve(V, theta)
    theta = theta(:); T = V.K0c .* exp(theta(V.zone)) * V.b;
    Tf = 0.5 * (T(V.kk) + T(V.ll));
    A = sparse([V.kk; V.kk; V.cst], [V.ll; V.kk; V.cst], [Tf; -Tf; ones(numel(V.cst), 1)], V.Nc, V.Nc);
    h = A \ V.rhs;
end
