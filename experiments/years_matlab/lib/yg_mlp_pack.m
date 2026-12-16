function [p, unpack] = yg_mlp_pack(net)
%YG_MLP_PACK  Flatten the network parameters into a vector; unpack maps a vector back to a network.
    [H, d] = size(net.U);
    p = [net.U(:); net.beta; net.v; net.w; net.c0];
    unpack = @(p) struct('U', reshape(p(1:H * d), H, d), 'beta', p(H * d + (1:H)), ...
        'v', p(H * d + H + (1:H)), 'w', p(H * d + 2 * H + (1:d)), 'c0', p(end));
end
