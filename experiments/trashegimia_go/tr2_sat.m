function [x, dx] = tr2_sat(u, tau, Z)
%TR2_SAT Relic saturation of a logit-normal field, x = 1 / (1 + exp(-(u + tau Z))), always between 0 and 1:
%   level u (1 / (1 + exp(-u)) is the median saturation), spread tau, standard Gaussian field Z (tr2_gauss).
%   dx = dx/du = x (1 - x). u may hold one level per column of Z.
x = 1 ./ (1 + exp(-(u + tau .* Z))); dx = x .* (1 - x);
end
