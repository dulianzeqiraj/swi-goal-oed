function M = tr_march(B, c0)
%TR_MARCH Pumped march of the coupled variable-density model from the onset field c0 to the sample.
C = vdt_march(B.s, B.op, c0, B.dts, B.Qws);
M = struct('c0', c0, 'C', C, 'well', B.o' * C);
M.G = M.well(end);                                           % seawater fraction of the sample
end
