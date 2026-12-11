function J = vt_jrule(P, th, kind, Kop, sd_e, A0, B0)
%VT_JRULE  Average cost of a FIXED operators' rule (true filter of (A0, B0), gain Kop, unrecorded variation
%   sd_e) when the aquifer is the model th: the quantity a physics-based critic estimates by plug-in.
    [A, B] = vt_model(th, kind, A0, B0);
    L = vt_logged(P, struct('A', A, 'B', B, 'Aop', A0, 'Bop', B0, 'K', Kop, 'sd_e', sd_e));
    J = L.J;
end
