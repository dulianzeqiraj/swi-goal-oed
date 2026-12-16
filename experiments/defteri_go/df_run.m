function M = df_run(cfg, relic)
%DF_RUN Natural state, initial field (with or without relic water in the low-K zone) and the pumped march.
[s, op, cfg] = df_section(cfg);
cn = df_natural(s, op);
c0 = cn;
if relic, c0(cfg.lowCells) = max(c0(cfg.lowCells), cfg.crelic); end
nT = round((cfg.t1 - cfg.onset) * 4); dts = cfg.dt * ones(1, nT);
yr = cfg.onset + (1:nT) / 4;                                 % end of each quarter
Qws = zeros(1, nT);
for k = 1:size(cfg.sched, 1), Qws(yr - 0.25 >= cfg.sched(k, 1) - 1e-9) = cfg.sched(k, 2); end
[C, H] = vdt_march(s, op, c0, dts, Qws);
M = struct('s', s, 'op', op, 'cfg', cfg, 'cn', cn, 'c0', c0, 'C', C, 'H', H, 'dts', dts, 'Qws', Qws, 'yr', yr, 'nT', nT);
M.well = op.w' * C;                                          % seawater fraction of the pumped water, per quarter
end
