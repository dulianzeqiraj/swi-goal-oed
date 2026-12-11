function p = vt_ncdf(x)
%VT_NCDF  Standard normal distribution function (no toolbox).
    p = 0.5 * erfc(-x / sqrt(2));
end
