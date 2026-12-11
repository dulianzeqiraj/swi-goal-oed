function net = pb_net(P, which)
%PB_NET  Sampling networks of the synthetic aquifer.
%
%   net = PB_NET(P, which): 'ports' - every port of the three monitoring wells (point samples at P.ports);
%   'supply' - the supply well (screen P.screen); 'all' - both. Fields: well (index into P.xz), scr (cell
%   array of geometries), name (cell array).

    if nargin < 2, which = 'all'; end
    net = struct('well', zeros(1, 0), 'scr', {{}}, 'name', {{}});
    if any(strcmp(which, {'ports', 'all'}))
        for j = 1:3
            for z = P.ports
                net.well(end + 1) = j;
                net.scr{end + 1} = struct('kind', 'point', 'z', z);
                net.name{end + 1} = sprintf('M%d-%d', j, z);
            end
        end
    end
    if any(strcmp(which, {'supply', 'all'}))
        net.well(end + 1) = 4;
        net.scr{end + 1} = struct('kind', 'box', 'z1', P.screen(1), 'z2', P.screen(2));
        net.name{end + 1} = 'S';
    end
end
