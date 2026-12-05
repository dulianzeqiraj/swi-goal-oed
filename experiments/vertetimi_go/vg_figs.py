"""Figures of the VERTETIMI-GO note (English labels; smallest text 8.4 pt at a width of 17 cm).
usage: python vg_figs.py OUT_DIR
fig_flow        the layers of the algorithm
fig_fields      the adjoint field of a target sample and two source fields that reproduce the same data
fig_validity    library class against measure class: falsification, coverage, verdicts
fig_verdict     verdict map of a bromide analysis: guaranteed interval and posterior of the transport map
fig_transport   check of the transport map against cases with a known answer
fig_roed        robust max-min design: utility by hydraulic class, comparison, convergence of the policy"""
import json
import os
import sys

import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle
from matplotlib.lines import Line2D

HERE = os.path.dirname(os.path.abspath(__file__))
INK, MUTED, GRID = '#1f2328', '#5b6672', '#e3e6ea'
FS = 8.6
plt.rcParams.update({'font.size': FS, 'axes.titlesize': 9.2, 'axes.labelsize': FS, 'xtick.labelsize': FS,
                     'ytick.labelsize': FS, 'legend.fontsize': FS, 'font.family': 'DejaVu Sans',
                     'mathtext.fontset': 'dejavusans', 'axes.edgecolor': '#8b949e', 'axes.linewidth': 0.6,
                     'xtick.color': MUTED, 'ytick.color': MUTED, 'axes.titlelocation': 'left',
                     'axes.titleweight': 'bold'})
MM = 1 / 25.4
# categorical order validated for a light surface: blue, orange, green, magenta, yellow, violet
COL = {'MS': '#2a78d6', 'AN': '#eb6834', 'FW': '#1baf7a', 'LG': '#c43e8f', 'RS': '#eda100', 'DB': '#6250d6'}
C_LIB, C_MEAS = '#8a9099', '#2a78d6'
LONG = {'AN': 'AN (anthropogenic)', 'RS': 'RS (legacy salinity)', 'DB': 'DB (deep saline water)'}


def style(ax, grid='y'):
    for sp in ('top', 'right'):
        ax.spines[sp].set_visible(False)
    if grid:
        ax.grid(axis=grid, color=GRID, lw=0.6)
    ax.set_axisbelow(True)
    ax.tick_params(length=2.5)


def num(v, k=2):
    return '%.*f' % (k, v)


def load(name):
    p = os.path.join(HERE, 'res', name)
    return json.load(open(p, encoding='utf-8')) if os.path.exists(p) else None


# ------------------------------------------------------------------------------------------------ fig_flow
def fig_flow(out):
    fig = plt.figure(figsize=(170 * MM, 90 * MM)); ax = fig.add_axes([0, 0, 1, 1]); ax.axis('off')
    ax.set_xlim(0, 170); ax.set_ylim(0, 90)
    W, Hb = 31.4, 33.0
    xs = [1.0 + n * 34.15 for n in range(5)]
    blue, green, sand = ('#eef4fb', '#9db8dc'), ('#e6f4ea', '#7fb58e'), ('#fdf3e1', '#e0b354')
    boxes = [(xs[0], 49, 'Physics', 'variable-density\nflow and transport;\n20 adjoint fields\nper member', blue),
             (xs[1], 49, 'Source as\na measure', 'any cell may be a\nsource; atoms ≥ 0:\ncell, category,\nBr/Cl end value', blue),
             (xs[2], 49, 'Linear\nprogrammes', 'column generation;\nthe reduced cost\nis the certificate\nfield', blue),
             (xs[3], 49, 'Certificate or\ncounterexample', 'a claim proven\nwith no solver, or\ntwo source fields\nthat refute it', green),
             (xs[4], 49, 'Verdict', '‘main source’,\n‘not main’ or\n‘undecided’', green),
             (xs[1], 8, 'Verdict map', 'what each outcome\nof a new analysis\nwould prove', sand),
             (xs[2], 8, 'Transport map', 'Knothe–Rosenblatt\nmap: posterior of\na share, expected\ninformation', sand),
             (xs[3], 8, 'Max–min design', 'conditional\nBernoulli policy;\nworst case over\nhydraulic classes', sand),
             (xs[4], 8, 'Next\nmeasurement', 'the analysis worth\nmost even in the\nworst case', sand)]
    texts = []
    for (x, y, t, s_, (fc, ec)) in boxes:
        ax.add_patch(FancyBboxPatch((x, y), W, Hb, boxstyle='round,pad=0.3,rounding_size=1.6', fc=fc, ec=ec, lw=0.9))
        n = t.count('\n')
        tt = ax.text(x + W / 2, y + Hb - 3.8 - 2.0 * n, t, ha='center', va='center', fontsize=8.8, fontweight='bold',
                     color=INK, linespacing=1.12)
        texts.append((tt, x, W, t))
        tx = ax.text(x + W / 2, y + (Hb - 7.5 - 3.8 * n) / 2 + 0.4, s_, ha='center', va='center', fontsize=8.4,
                     color='#3d4652', linespacing=1.18)
        texts.append((tx, x, W, t))
    arrow = dict(arrowstyle='-|>', color='#5b6672', lw=1.0, shrinkA=0, shrinkB=0, mutation_scale=9)
    for n in range(4):
        ax.annotate('', (xs[n + 1] - 0.4, 65.5), (xs[n] + W + 0.4, 65.5), arrowprops=arrow)
    for n in range(1, 4):
        ax.annotate('', (xs[n + 1] - 0.4, 24.5), (xs[n] + W + 0.4, 24.5), arrowprops=arrow)
    ax.annotate('', (xs[1] + W / 2 + 6, 41.6), (xs[2] + W / 2 - 6, 48.4), arrowprops=arrow)
    ax.annotate('', (xs[4] + W / 2, 48.4), (xs[4] + W / 2, 41.6), arrowprops=arrow)
    ax.text(85, 86.3, 'Today: what the existing data prove', ha='center', va='center', fontsize=9.0,
            color='#1F3864', fontweight='bold')
    ax.text(xs[1] + (xs[4] + W - xs[1]) / 2, 3.6, 'Tomorrow: which new measurement would settle the question',
            ha='center', va='center', fontsize=9.0, color='#8a5a00', fontweight='bold')
    fig.canvas.draw()
    inv = ax.transData.inverted()
    for tx, x, w, t in texts:                              # the text of every box must stay inside it
        bb = tx.get_window_extent().transformed(inv)
        if bb.x0 < x + 0.6 or bb.x1 > x + w - 0.6:
            print('  fig_flow: text too wide in box', t.replace('\n', ' '), round(bb.x1 - bb.x0, 1), 'of', w)
    p = os.path.join(out, 'fig_flow.png'); fig.savefig(p, dpi=300); plt.close(fig)
    return p


# ------------------------------------------------------------------------------------------------ fig_fields
def fig_fields(out):
    """Adjoint field of the sample and the two extreme source fields of an undecided pair."""
    import vg_core as V
    import vg_infer as NF
    H = V.H
    C = load('certificates.json')
    fp = os.path.join(HERE, 'res', 'certificates_fields.npz')
    if C is None or not C.get('undecided') or not os.path.exists(fp):
        return None
    Z = np.load(fp)
    u = max(C['undecided'], key=lambda d: d['width'])
    i, k = u['sample'], ['MS', 'LG', 'FW', 'AN', 'RS', 'DB'].index(u['source'])
    x0, x1 = Z[f'x0_{i}_{k}'].astype(float), Z[f'x1_{i}_{k}'].astype(float)
    E, G = NF.load_ensemble()
    g = G[u['member']][i].reshape(H.NZ, H.NX).astype(float)
    at = NF.AT
    xe = np.linspace(0, H.L / 1000, H.NX + 1); ze = np.linspace(0, H.B, H.NZ + 1)
    xc = (np.arange(H.NX) + 0.5) * H.L / H.NX / 1000; zc = (np.arange(H.NZ) + 0.5) * H.B / H.NZ
    fig = plt.figure(figsize=(170 * MM, 136 * MM))
    w = int(i) // 2; scr = H.SCREENS[int(i) % 2]

    def base(ax, title):
        ax.set_xlim(0, H.L / 1000); ax.set_ylim(H.B, 0)
        ax.set_title(title); ax.set_ylabel('depth (m)')
        for sp in ('top', 'right'):
            ax.spines[sp].set_visible(False)
        ax.tick_params(length=2.5)
        for wx in H.WELL_X:
            ax.plot([wx / 1000] * 2, [0, H.B], color='#c9ced6', lw=0.5, zorder=1)
        ax.add_patch(Rectangle((H.WELL_X[w] / 1000 - 0.06, scr[0]), 0.12, scr[1] - scr[0], fc=INK, ec='none', zorder=6))

    ax = fig.add_axes([0.075, 0.735, 0.80, 0.21])
    base(ax, 'a  Adjoint field of the target sample: chloride delivered by a unit source in each cell')
    F = np.log10(np.maximum(g, 1e-12))
    vmax = F.max(); vmin = vmax - 4
    im = ax.pcolormesh(xe, ze, np.clip(F, vmin, vmax), cmap=matplotlib.colors.LinearSegmentedColormap.from_list(
        'c', ['#ffffff', '#2a78d6']), vmin=vmin, vmax=vmax, rasterized=True, zorder=0)
    cax = fig.add_axes([0.89, 0.735, 0.014, 0.21]); cb = fig.colorbar(im, cax=cax)
    cb.set_label('log₁₀ of the response', fontsize=FS); cb.ax.tick_params(labelsize=FS, length=2); cb.outline.set_linewidth(0.4)
    ax.set_xticklabels([])
    labs = [('b  First explanation of the data: share of %s in the sample = %s' % (u['source'], num(u['hi_field']['share'])), x0),
            ('c  Second explanation of the same data: share of %s = %s' % (u['source'], num(u['lo_field']['share'])), x1)]
    big = max(float((x[at.sl(q, 0)] + x[at.sl(q, 1)]).max()) for x in (x0, x1) for q in V.CAT)
    for n, (title, x) in enumerate(labs):
        ax = fig.add_axes([0.075, 0.445 - n * 0.29, 0.80, 0.21]); base(ax, title)
        for c in V.CAT:
            m = x[at.sl(c, 0)] + x[at.sl(c, 1)]
            cells = at.cells[c]; nz = np.flatnonzero(m > 1e-6 * max(m.max(), 1e-12))
            if len(nz) == 0:
                continue
            zz, xx = np.divmod(cells[nz], H.NX)
            yy = zc[zz]
            if c == 'AN':
                yy = np.full(len(nz), 1.5)
            if c == 'DB':
                yy = np.full(len(nz), H.B - 1.5)
            ax.scatter(xc[xx], yy, s=12 + 170 * np.sqrt(m[nz] / big), color=COL[c], ec='white', lw=0.5, zorder=5,
                       clip_on=False)
        tot = [float(x[at.sl(c, 0)].sum() + x[at.sl(c, 1)].sum()) for c in V.CAT]
        fig.text(0.89, 0.445 - n * 0.29 + 0.105, 'totals,\ng/(m·d):\n' + '\n'.join(
            f'{c}  {t:.0f}' for c, t in zip(V.CAT, tot)), ha='left', va='center', fontsize=FS, color='#3d4652',
            linespacing=1.25)
        if n == 0:
            ax.set_xticklabels([])
        else:
            ax.set_xlabel('distance from the coast (km)')
    hand = [Line2D([], [], marker='o', ls='', color=COL[c], markersize=6, label=LONG[c]) for c in V.CAT]
    hand.append(Line2D([], [], marker='s', ls='', color=INK, markersize=5, label='screen of the sample'))
    fig.legend(handles=hand, loc='lower center', ncol=4, frameon=False, bbox_to_anchor=(0.48, 0.0), handletextpad=0.3,
               columnspacing=1.2)
    p = os.path.join(out, 'fig_fields.png'); fig.savefig(p, dpi=300); plt.close(fig)
    return dict(path=p, u=u)


# ------------------------------------------------------------------------------------------------ fig_validity
def fig_validity(out, R=None):
    R = load('vertetimi.json') if R is None else R
    if R is None:
        return None
    S = R['summary']
    scen = ['A  chloride at 4 wells', 'B  chloride at all wells', 'C  + Br, d18O, tritium']
    fig, axs = plt.subplots(2, 3, figsize=(170 * MM, 108 * MM))
    rows = [('lib', 'True sources inside\nthe assumed zones'), ('off', 'True sources anywhere\nin the section')]
    classes = (('lib', C_LIB, 'library class (source places assumed)'), ('meas', C_MEAS, 'measure class (source places free)'))
    for r, (kind, rt) in enumerate(rows):
        for c in range(3):
            ax = axs[r, c]; style(ax)
            top = 0.0
            for q, (cls, col, lab) in enumerate(classes):
                x = np.arange(3) + (q - 0.5) * 0.42
                for xx, name in zip(x, scen):
                    t = S[f'{kind}|{name}|{cls}']
                    wrong = t['wrong_main'] + t['wrong_not']
                    if c == 0:
                        v = 100.0 * t['falsified'] / max(t['truths'], 1); txt = f'{v:.0f}'
                    elif c == 1:
                        if not t['n']:
                            ax.text(xx, 2, '–', ha='center', va='bottom', fontsize=FS, color=MUTED); continue
                        v = 100.0 * t['cov'] / t['n']
                        txt = '' if t['cov'] == t['n'] else (f'{v:.1f}' if v > 99.0 else f'{v:.0f}')   # full bars carry no number
                    else:
                        v = float(t['main'] + t['notmain']); txt = f'{int(v)}'
                    ax.bar(xx, v, 0.38, color=col, zorder=3)
                    top = max(top, v)
                    if txt:
                        ax.text(xx, v, txt, ha='center', va='bottom', fontsize=FS - 0.4, color=INK)
                    if c == 2 and wrong:
                        ax.text(xx, v + 0.16 * 520, f'{wrong} wrong', ha='center', va='bottom', rotation=90, fontsize=FS - 0.4,
                                color='#b3261e', fontweight='bold')
            ax.set_xlim(-0.56, 2.56); ax.set_xticks(np.arange(3)); ax.set_xticklabels(['A', 'B', 'C'])
            if c < 2:
                ax.set_ylim(0, 118); ax.set_yticks([0, 25, 50, 75, 100])
                if c == 1:
                    ax.tick_params(labelleft=False)
            else:
                ax.set_ylim(0, max(top, 1.0) * 1.2)
            if r == 0:
                ax.set_title(['a  Class rejected (%)', 'b  True share covered (%)', 'c  Number of verdicts'][c])
            else:
                ax.set_xlabel('data scenario')
            if c == 0:
                ax.set_ylabel(rt, fontsize=FS)
    fig.legend(handles=[Rectangle((0, 0), 1, 1, color=col) for _, col, _ in classes], labels=[lab for _, _, lab in classes],
               loc='lower center', ncol=2, frameon=False, bbox_to_anchor=(0.5, -0.005))
    fig.tight_layout(rect=(0, 0.055, 1, 1), w_pad=1.6, h_pad=1.2)
    p = os.path.join(out, 'fig_validity.png'); fig.savefig(p, dpi=300); plt.close(fig)
    return p


# ------------------------------------------------------------------------------------------------ fig_verdict
def fig_verdict(out, name='verdict_map_lib_5.json'):
    V_ = load(name)
    if V_ is None:
        return None
    g = np.array(V_['grid']) / V_['cl'] * 1e3
    LO, HI = np.array(V_['lo']), np.array(V_['hi'])
    fig, axs = plt.subplots(1, 3, figsize=(170 * MM, 70 * MM), sharey=True)
    for n, k in enumerate(('AN', 'RS', 'DB')):
        ax = axs[n]; style(ax)
        ok = ~np.isnan(LO[:, n])
        ax.fill_between(g[ok], LO[ok, n], HI[ok, n], color=COL[k], alpha=0.22, lw=0, zorder=2,
                        label='guaranteed interval (no assumption on source places)')
        ax.plot(g[ok], LO[ok, n], color=COL[k], lw=0.8, zorder=3); ax.plot(g[ok], HI[ok, n], color=COL[k], lw=0.8, zorder=3)
        P = V_['posterior'][k]
        ax.fill_between(g, P['q05'], P['q95'], color=COL[k], alpha=0.45, lw=0, zorder=3,
                        label='posterior 5–95 % (transport map)')
        ax.plot(g, P['q50'], color=INK, lw=1.4, zorder=4, label='posterior median')
        ax.axhline(0.5, color=MUTED, lw=0.7, ls=(0, (4, 3)), zorder=1)
        bo = V_['br_obs'] / V_['cl'] * 1e3
        ax.axvline(bo, color=INK, lw=0.8, ls=':', zorder=4)
        ax.plot([bo], [V_['share_true'][3 + n]], marker='o', ms=5.5, color='white', mec=INK, mew=1.3, zorder=6,
                label='truth of this example')
        ax.set_title(f'{"abc"[n]}  Share of {k}'); ax.set_xlabel('measured Br/Cl (×10⁻³)')
        ax.set_ylim(-0.02, 1.02); ax.set_xlim(g.min(), g.max())
        if n == 0:
            ax.set_ylabel('share of the chloride of the sample')
    h, l = axs[0].get_legend_handles_labels()
    fig.legend(h, l, loc='lower center', ncol=2, frameon=False, bbox_to_anchor=(0.5, -0.01), columnspacing=1.5)
    fig.tight_layout(rect=(0, 0.13, 1, 1), w_pad=0.8)
    p = os.path.join(out, 'fig_verdict.png'); fig.savefig(p, dpi=300); plt.close(fig)
    return p


# ------------------------------------------------------------------------------------------------ fig_transport
def fig_transport(out):
    T = load('transport_check.json')
    if T is None:
        return None
    fig = plt.figure(figsize=(170 * MM, 86 * MM))
    ax = fig.add_axes([0.075, 0.34, 0.33, 0.57]); style(ax, grid='both')
    groups = [('gauss', 'exact', 'bivariate normal (exact value)', COL['MS'], 'o'),
              ('nonlinear', 'quad', 'nonlinear, one measurement (quadrature)', COL['AN'], 's'),
              ('pairs', 'nmc', 'nonlinear, two measurements (nested Monte Carlo)', COL['DB'], '^')]
    for key, ref, lab, col, mk in groups:
        ax.scatter([r[ref] for r in T[key]], [r['kr'] for r in T[key]], s=24, color=col, marker=mk, ec='white', lw=0.5,
                   zorder=4, label=lab)
    lim = [0, 4.0]; ax.plot(lim, lim, color=MUTED, lw=0.8, zorder=2)
    ax.set_xlim(lim); ax.set_ylim(lim)
    ax.set_xlabel('reference (nats)'); ax.set_ylabel('transport map (nats)')
    ax.set_title('a  Map against reference')
    ax.legend(frameon=False, loc='upper left', bbox_to_anchor=(-0.2, -0.24), fontsize=FS, handletextpad=0.2,
              borderaxespad=0.0, labelspacing=0.3)
    ax = fig.add_axes([0.56, 0.34, 0.42, 0.57]); style(ax)
    e = [r['e'] for r in T['nonlinear']]
    ax.plot(e, [r['quad'] for r in T['nonlinear']], color=INK, lw=1.6, label='quadrature (reference)', zorder=4)
    ax.plot(e, [r['kr'] for r in T['nonlinear']], color=COL['AN'], lw=1.6, marker='s', ms=4, mec='white', mew=0.5,
            label='transport map, 20 000 samples', zorder=5)
    ax.plot(e, [r['kr_small'] for r in T['nonlinear']], color=COL['RS'], lw=1.2, marker='o', ms=3.5, mec='white', mew=0.5,
            label='transport map, 2 000 samples', zorder=5)
    ax.set_xlabel('design e'); ax.set_ylabel('expected information (nats)')
    ax.set_title('b  Nonlinear test model of [2], eq. (6.1)')
    ax.legend(frameon=False, loc='upper left', bbox_to_anchor=(-0.02, -0.24), fontsize=FS, borderaxespad=0.0,
              labelspacing=0.3)
    p = os.path.join(out, 'fig_transport.png'); fig.savefig(p, dpi=300); plt.close(fig)
    return p


# ------------------------------------------------------------------------------------------------ fig_roed
TRL = {'Cl': 'Cl', 'Br': 'Br', 'd18O': 'δ¹⁸O', 'H3': '³H'}


def cand_label(c):
    """Tracer and sample: W3d = deep screen of the third well, W3s = its shallow screen."""
    t, i = c
    return f'{TRL[t]} W{i // 2 + 1}{"d" if i % 2 else "s"}'


def fig_roed(out):
    R = load('roed.json')
    if R is None:
        return None
    nb = max(int(k) for k in R['results'])
    res = R['results'][str(nb)]
    cl = [c.replace('toe ', '').replace('lagoon ', '').replace('medium', 'mid') for c in R['classes']]   # 'short, tight'
    tab = {tuple(d['design']): np.clip(np.array(d['gain']), 0.0, None).sum(axis=1) for d in R['table']}   # the utility
    idx = {tuple(c): n for n, c in enumerate(map(tuple, R['cands']))}
    key = lambda des: tuple(sorted(idx[tuple(c)] for c in des))
    top = res['top'][:8]
    M = np.array([tab[key(d['design'])] for d in top])
    fig = plt.figure(figsize=(170 * MM, 124 * MM))
    tkw = dict(fontsize=9.2, fontweight='bold', color=INK, ha='left', va='bottom')
    # a: utility of the best designs by class
    ax = fig.add_axes([0.20, 0.50, 0.415, 0.40])
    ax.imshow(M, cmap=matplotlib.colors.LinearSegmentedColormap.from_list('c', ['#f4f8fd', '#2a78d6']), aspect='auto',
              vmin=min(M.min(), 0.0), vmax=M.max())
    ax.set_yticks(range(len(top)))
    ax.set_yticklabels([' + '.join(cand_label(c) for c in d['design']) for d in top], fontsize=FS)
    ax.set_xticks(range(len(cl))); ax.set_xticklabels([c.replace(', ', '\n') for c in cl], fontsize=FS)
    ax.set_xlabel('hydraulic class: intrusion length, lagoon')
    for i_ in range(M.shape[0]):
        j_ = int(np.argmin(M[i_]))
        for j in range(M.shape[1]):
            ax.text(j, i_, num(M[i_, j]), ha='center', va='center', fontsize=FS - 0.2,
                    color='white' if M[i_, j] > 0.62 * M.max() else INK, fontweight='bold' if j == j_ else 'normal')
    ax.tick_params(length=0)
    for sp in ax.spines.values():
        sp.set_visible(False)
    fig.text(0.012, 0.925, 'a  Utility by hydraulic class (nats), %s' % {1: 'one analysis', 2: 'two analyses'}.get(nb, f'{nb} analyses'), **tkw)
    # b: worst-case utility of the robust, the average-optimal and the nominal designs
    ax = fig.add_axes([0.80, 0.50, 0.165, 0.40]); style(ax, grid='x')
    items = [('robust (max–min)', res['robust']['worst'], C_MEAS), ('best on average', res['bayes']['worst'], '#6f7782')]
    for nm in res['nominal']:
        items.append((cl[R['classes'].index(nm['cls'])], nm['worst'], '#b4bac4'))
    y = np.arange(len(items))[::-1]
    ax.barh(y, [max(v, 0.0) for _, v, _ in items], 0.62, color=[c for _, _, c in items], zorder=3)
    vm = max(v for _, v, _ in items)
    for yy, (lab, v, _) in zip(y, items):
        ax.text(max(v, 0.0) + 0.03 * vm, yy, num(v), va='center', ha='left', fontsize=FS, color=INK)
    ax.set_yticks(y); ax.set_yticklabels([lab for lab, _, _ in items], fontsize=FS)
    ax.set_xlim(0, vm * 1.42); ax.set_xlabel('nats'); ax.tick_params(axis='y', length=0)
    fig.text(0.655, 0.925, 'b  Utility in the worst class', **tkw)
    # c: policy histories
    ax = fig.add_axes([0.20, 0.10, 0.765, 0.17]); style(ax)
    n_it = len(res['policy'][0]['hist'])
    for r in res['policy']:
        ax.step(np.arange(1, n_it + 1), r['hist'], where='post', color=C_MEAS, lw=1.1, alpha=0.7, zorder=3)
    opt = res['robust']['worst']
    ax.axhline(opt, color=INK, lw=0.8, ls=(0, (4, 3)), zorder=2)
    lo = min(min(r['hist']) for r in res['policy'])
    ax.set_ylim(lo - 0.25 * (opt - lo) - 1e-3, opt + 0.45 * (opt - lo) + 1e-3); ax.set_xlim(1, n_it)
    ax.text(n_it, opt + 0.08 * (opt - lo), 'optimum by full enumeration', va='bottom', ha='right', fontsize=FS, color=INK)
    ax.set_xlabel('policy step'); ax.set_ylabel('best max–min\nso far (nats)')
    fig.text(0.012, 0.295, 'c  Conditional Bernoulli policy: five independent starts', **tkw)
    p = os.path.join(out, 'fig_roed.png'); fig.savefig(p, dpi=300); plt.close(fig)
    return p


FIGS = dict(flow=fig_flow, fields=fig_fields, validity=fig_validity, verdict=fig_verdict, transport=fig_transport,
            roed=fig_roed)


def main(out, only=None):
    os.makedirs(out, exist_ok=True)
    done = {}
    for name, f in FIGS.items():
        if only and name not in only:
            continue
        try:
            r = f(out)
            done[name] = r if not isinstance(r, dict) else r['path']
            print(f.__name__, '->', done[name])
        except Exception as e:                      # a missing result file must not stop the other figures
            print(f.__name__, 'FAILED:', repr(e))
    return done


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, 'res', 'figs'), sys.argv[2:] or None)
