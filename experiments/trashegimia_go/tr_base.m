function B = tr_base(cfg)
%TR_BASE Section, natural state, steps and pumping from the onset to the sample (cfg.tS, default mid-2001).
%   Same grid, natural state and pumping schedule as df_run (DEFTERI-GO); the march stops at the sample.
if ~isfield(cfg, 'tS'), cfg.tS = 2001.5; end
[s, op, cfg] = df_section(cfg);
cn = df_natural(s, op);
nT = round((cfg.tS - cfg.onset) * 4); dts = cfg.dt * ones(1, nT);
yr = cfg.onset + (1:nT) / 4;                                 % end of each quarter
Qws = zeros(1, nT);
for k = 1:size(cfg.sched, 1), Qws(yr - 0.25 >= cfg.sched(k, 1) - 1e-9) = cfg.sched(k, 2); end
low = false(op.N, 1); low(cfg.lowCells) = true;
B = struct('s', s, 'op', op, 'cfg', cfg, 'cn', cn, 'dts', dts, 'Qws', Qws, 'yr', yr, 'nT', nT, 'low', low, ...
           'o', op.w, 'xs', reshape(s.xc(s.ii), [], 1), 'zs', reshape(s.zc(s.jj), [], 1));
end
