function Z = mg_tb_system(T, names, gauge, years)
%MG_TBSYSTEM  The synthetic aquifer with the extra states names, discretised monthly, with its prior, its
%observation operator, its goals and the joint law of the initial state and of years of data.
    P = T.P;
    S = mg_build(T.G, names);
    [F, Qd] = mg_disc(S.A, S.Qc, P.dt);
    [H, sig] = T.obs(S, gauge);
    P0 = T.prior(S);
    ns = round(years / P.dt);
    B = mg_batch(F, Qd, H, sig, P0, ns);
    Z = struct('S', S, 'F', F, 'Qd', Qd, 'H', H, 'sig', sig, 'P0', P0, 'B', B, 'G', T.goals(S), 'ns', ns);
end
