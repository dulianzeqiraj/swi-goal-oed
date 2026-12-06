function G = tr_modern(cfg, Q)
%TR_MODERN Sample under modern intrusion only (no relic water) for the freshwater inflow Q.
cfg.Qin = Q; B = tr_base(cfg); M = tr_march(B, B.cn); G = M.G;
end
