function c = yg_acf_quad(L, Hr, Jr, Om, kmax)
%YG_ACF_QUAD  Autocovariances Cov(c_0, c_k), k = 0..kmax, of c_t = r_t' Om r_t (Gaussian, Isserlis).
    C0 = Hr * L.Sig * Hr' + Jr * L.N * Jr';
    D = L.Phi * L.Sig * Hr' + L.Gam * L.N * Jr';
    c = zeros(kmax + 1, 1); c(1) = 2 * trace(Om * C0 * Om * C0);
    Pk = eye(size(L.Phi, 1));
    for k = 1:kmax
        Ck = Hr * Pk * D; c(k + 1) = 2 * trace(Om * Ck * Om * Ck'); Pk = L.Phi * Pk;
    end
end
