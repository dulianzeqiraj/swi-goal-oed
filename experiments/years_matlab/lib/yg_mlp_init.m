function net = yg_mlp_init(d, H, seed, sw)
%YG_MLP_INIT  Pumping network on the window: q = w'x + c0 + v' tanh(U x + beta), x the scaled window.
%   sw: initial scale of the hidden layer (the linear skip starts at zero: tabula rasa).
    randn('state', seed);
    net.U = randn(H, d) / sqrt(d); net.beta = 0.1 * randn(H, 1);
    net.v = sw * randn(H, 1) / sqrt(H); net.w = zeros(d, 1); net.c0 = 0;
end
