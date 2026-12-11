function J = yg_plugcost(th, P, kind, o)
%YG_PLUGCOST  True average cost of the plug-in rule of the model th (records-only LQG of th) deployed on the
%   true aquifer (options o: A, B, C, V as in yg_logged). Inf if the model has no stabilising rule.
    if nargin < 4, o = struct(); end
    A0 = gf(o, 'A', P.A0); B0 = gf(o, 'B', P.B0); C = gf(o, 'C', P.C); V = gf(o, 'V', P.V);
    [A, B] = yg_model(th, kind, A0, B0);
    try
        G = yg_lqg(A, B, C, V, P.Sw, P.Q, P.R);
    catch
        J = Inf; return;
    end
    J = yg_cost_ctrl(A0, B0, C, V, P.Sw, P.Q, P.R, G.F, G.Gc, G.Hc, G.Dc);
end

function v = gf(o, f, d)
    if isfield(o, f) && ~isempty(o.(f)), v = o.(f); else, v = d; end
end
