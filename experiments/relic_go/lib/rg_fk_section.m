function B = rg_fk_section(tag, wellBox)
%RG_FK_SECTION Variable-density section A-A' of the Fushe-Kuqe chloride study for one posterior member.
%   B = RG_FK_SECTION(tag) with tag 'p05', 'p50' or 'p95' reads out/fk_section_<tag>.mat (written by
%   rg_fk_export.py), builds the masked grid (fkcl_vd_init), the operators (vdt_ops) and the steady state of the
%   member: the stored state of the chloride study, converged again by Newton's method with the transport library
%   used here. wellBox = [x0 x1 z0 z1] (m from the shore, m below ground) marks the cells of a sample or of a line
%   of wells (default: 4000-6000 m, mid-depth 40 m screen).
%   Fields: s, op, cn (steady state), Z (file contents), xs, zs (cell centres), gapStored, gapNewton.
here = fileparts(fileparts(mfilename('fullpath')));
Z = load(fullfile(here, 'out', ['fk_section_', tag, '.mat']));
C = fkcl_config();
so = struct('aniso', C.secAniso, 'eps', C.delta, 'phi', C.secPhi, 'Dm', C.secDm, 'aL', C.secAL, 'aT', C.secAT, ...
            'Qin', Z.Qin, 'mode', 'field');
s = fkcl_vd_init(Z.xe(:)', Z.ze(:), Z.top(:)', Z.bot(:)', Z.Kcol(:)', so);
xs = reshape(s.xc(s.ii), [], 1); zs = reshape(s.zc(s.jj), [], 1);
top = reshape(Z.top(s.ii), [], 1); bot = reshape(Z.bot(s.ii), [], 1);
if nargin < 2 || isempty(wellBox)
    mid = 0.5 * (top + bot);
    wc = find(xs >= 4000 & xs <= 6000 & abs(zs - mid) <= 20);
else
    wc = find(xs >= wellBox(1) & xs <= wellBox(2) & zs >= wellBox(3) & zs <= wellBox(4));
end
op = vdt_ops(s, wc);
c0 = Z.c(s.act); c0 = min(max(c0(:), 0), 1);
[~, q] = vdt_flux(op, c0, 0);
gapStored = max(abs(vdt_res(s, op, c0, q, c0, Inf, 0)));
[cn, in] = vdt_step(s, op, c0, Inf, 0, c0);
if ~in.ok, error('rg:fk', 'steady state of member %s did not converge', tag); end
B = struct('s', s, 'op', op, 'cn', cn, 'Z', Z, 'xs', xs, 'zs', zs, 'top', top, 'bot', bot, 'tag', tag, ...
           'gapStored', gapStored, 'gapNewton', in.res, 'dStored', max(abs(cn - c0)), 'o', op.w);
end
