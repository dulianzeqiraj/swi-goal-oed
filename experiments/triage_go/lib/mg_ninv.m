function x = mg_ninv(p)
%MG_NINV  Quantile of the standard normal law (no toolbox).
    x = -sqrt(2) * erfcinv(2 * p);
end
