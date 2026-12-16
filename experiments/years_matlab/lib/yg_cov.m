function Cv = yg_cov(L, Ha, Ja, Hb, Jb, k)
%YG_COV  Cov(a_{t+k}, b_t) in the stationary logged world, a = Ha s + Ja n, b = Hb s + Jb n, k >= 0.
    if k == 0
        Cv = Ha * L.Sig * Hb' + Ja * L.N * Jb';
    else
        Pk = L.Phi ^ (k - 1);
        Cv = Ha * Pk * (L.Phi * L.Sig * Hb' + L.Gam * L.N * Jb');
    end
end
