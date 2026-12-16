function p = yg_ncdf(x)
%YG_NCDF  Standard normal distribution function (no toolbox).
    p = 0.5 * erfc(-x / sqrt(2));
end
