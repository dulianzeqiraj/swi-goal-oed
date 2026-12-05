"""Figurat e rishikimit Ge–Qian: (1) zbërthimi Ge–Qian te modeli Schlögl dhe konvergjenca e devijimeve të mëdha;
(2) certifikata termodinamike e dizajnit (TC-OED) te rrjeti me katër gjendje; (3) skema e rrjetit.  Lexon res/poc.json."""
import json, os, sys
import numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.ticker as mt
HERE = os.path.dirname(os.path.abspath(__file__))
C = ['#2a78d6', '#eb6834', '#1baf7a', '#c43e8f', '#6250d6']
INK, MUTED, GRID = '#10242A', '#5B6F75', '#E3E9EB'
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 10.5, 'axes.edgecolor': '#9AA8AD', 'axes.linewidth': 0.8,
                     'axes.labelcolor': INK, 'text.color': INK, 'xtick.color': MUTED, 'ytick.color': MUTED, 'axes.grid': True,
                     'grid.color': GRID, 'grid.linewidth': 0.8, 'axes.spines.top': False, 'axes.spines.right': False,
                     'legend.frameon': False, 'legend.fontsize': 9.2, 'axes.titlesize': 11, 'axes.titleweight': 'bold',
                     'axes.titlelocation': 'left', 'lines.linewidth': 2.0, 'savefig.dpi': 220, 'mathtext.fontset': 'cm'})
COMMA = mt.FuncFormatter(lambda v, p: ('%g' % v).replace('.', ','))

def fig_ge_qian(R, out):
    fig, ax = plt.subplots(1, 3, figsize=(12.6, 3.9))
    for k, x0 in enumerate([0.2, 3.0]):
        rows = [r for r in R['schlogl_traj'] if r['x0'] == x0]
        t = [r['t'] for r in rows]
        a = ax[k]
        a.plot(t, [r['sigma'] for r in rows], color=C[0], label=r'$\sigma$ (prodhimi i entropisë)')
        a.plot(t, [r['fd'] for r in rows], color=C[1], label=r'$f_d=-\dot\varphi^{ss}$ (shpërndarja e energjisë së lirë)')
        a.plot(t, [r['qhk'] for r in rows], color=C[2], label=r'$Q_{hk}$ (nxehtësia mirëmbajtëse)')
        a.set_xlabel('koha (njësi pa dimension)'); a.set_title('(%s) nis nga $x_0=%s$' % ('ab'[k], ('%g' % x0).replace('.', ',')))
        a.xaxis.set_major_formatter(COMMA); a.yaxis.set_major_formatter(COMMA); a.set_ylim(bottom=0)
        if k == 0:
            H, L = a.get_legend_handles_labels()
    xs = R['schlogl_fixed']
    ax[1].annotate('në gjendjen e qëndrueshme:\n$f_d\\to 0$, $Q_{hk}=\\sigma=%s$' % ('%.2f' % xs['qhk']).replace('.', ','),
                   xy=(8.5, xs['qhk']), xytext=(4.2, 11.5), fontsize=9, color=MUTED,
                   arrowprops=dict(arrowstyle='->', color=MUTED, lw=0.8))
    V = np.array([d['V'] for d in R['ldp_check']]); e = np.array([d['max_abs_err'] for d in R['ldp_check']])
    a = ax[2]
    a.loglog(V, e, 'o-', color=C[4], ms=7, label=r'$\max|-\frac{1}{V}\ln\pi_V(n)-\varphi^{ss}(n/V)|$')
    a.loglog(V, e[0] * V[0] / V, '--', color=MUTED, lw=1.2, label=r'pjerrësia $-1$ (gabim $\propto 1/V$)')
    a.set_xlabel('vëllimi i sistemit $V$'); a.set_title('(c) parimi i devijimeve të mëdha')
    a.legend(loc='lower left')
    fig.tight_layout(rect=(0, 0.09, 1, 1)); fig.legend(H, L, loc='lower center', ncol=3, fontsize=9.6)
    fig.savefig(out, facecolor='white'); plt.close(fig)

def fig_tcoed(R, out):
    T = R['tcoed']; F = np.array([r['F'] for r in T])
    fig, ax = plt.subplots(1, 2, figsize=(12.0, 4.1))
    a = ax[0]
    a.plot(F, [r['bound'] for r in T], color=INK, lw=2.4, label=r'certifikata $\min(\sigma/2,\ \mathcal{A})$')
    a.plot(F, [r['bound_tur'] for r in T], '--', color=MUTED, lw=1.2, label=r'$\sigma/2$ (TUR)')
    a.plot(F, [r['bound_kur'] for r in T], ':', color=MUTED, lw=1.4, label=r'$\mathcal{A}$ (KUR = gjithë trajektorja)')
    a.plot(F, [r['inv_tres'] for r in T], '-.', color=C[4], lw=1.4, label=r'$1/\bar\tau_{\mathrm{mb}}$ (koha e mbetjes, Prech et al. 2025)')
    a.plot(F, [r['best'] for r in T], 'o-', color=C[0], ms=5, label='kombinimi optimal i sensorëve')
    a.plot(F, [max(r['single']) for r in T], 's-', color=C[1], ms=5, label='sensori i vetëm më i mirë')
    a.plot(F, [r['single'][4] for r in T], '^-', color=C[2], ms=5, label='sensori te kordha $e_4$')
    g = R['gillespie']
    a.plot([2.0], [g['snr_mc_best']], 'D', color=C[3], ms=8, mfc='none', mew=1.6, label='Gillespie (3000 trajektore)')
    a.plot([2.0], [g['snr_mc_edge']], 'D', color=C[3], ms=8, mfc='none', mew=1.6)
    a.set_yscale('log'); a.set_xlabel(r'forca shtytëse e ciklit $F$ ($k_BT$)'); a.set_ylabel(r'informacioni Fisher për $\ln\lambda$ / kohë')
    a.set_title('(a) sa informacion japin sensorët dhe kufiri termodinamik'); a.legend(loc='lower right', fontsize=8.6)
    a.xaxis.set_major_formatter(COMMA)
    b = ax[1]
    b.plot(F, [100 * r['eff'] for r in T], 'o-', color=C[0], ms=5, label='kombinimi optimal')
    b.plot(F, [100 * max(r['single']) / r['bound'] for r in T], 's-', color=C[1], ms=5, label='sensori i vetëm më i mirë')
    b.plot(F, [100 * r['eff_cur'] for r in T], 'o--', color=C[4], ms=4, lw=1.4, label=r'kombinimi optimal, kundrejt $\min(\sigma/2,\,1/\bar\tau_{\mathrm{mb}})$')
    b.axhline(100, color=INK, lw=1.0)
    b.set_ylim(0, 105); b.set_xlabel(r'forca shtytëse e ciklit $F$ ($k_BT$)'); b.set_ylabel('% e certifikatës termodinamike')
    b.set_title('(b) hendeku i certifikuar i dizajnit'); b.legend(loc='upper right'); b.xaxis.set_major_formatter(COMMA)
    for r in T:
        if r['F'] in (0.25, 2, 8):
            b.annotate('%d%%' % round(100 * r['eff']), (r['F'], 100 * r['eff']), textcoords='offset points', xytext=(4, 6), fontsize=8.6, color=C[0])
    fig.tight_layout(); fig.savefig(out, facecolor='white'); plt.close(fig)

def fig_network(out):
    P = {0: (0, 1), 1: (1, 1), 2: (1, 0), 3: (0, 0)}
    names = {0: 'Fe(II) i tretur', 1: 'Fe(III) oksid\n(në rrjedhë)', 2: 'Fe(III) në\nsediment', 3: 'Fe(II) i sorbuar'}
    edges = [(0, 1), (1, 2), (2, 3), (3, 0), (1, 3)]
    lab = [r'$e_0$: oksidim nga O$_2$ (+F)', r'$e_1$: depozitim (+0,6F)', r'$e_2$: reduktim nga C organik', r'$e_3$: desorbim', r'$e_4$: reduktim sipërfaqësor']
    fig, a = plt.subplots(figsize=(7.0, 4.6)); a.axis('off'); a.set_aspect('equal'); a.set_xlim(-0.95, 1.95); a.set_ylim(-0.45, 1.45)
    for k, (i, j) in enumerate(edges):
        (x0, y0), (x1, y1) = P[i], P[j]
        a.annotate('', xy=(x1 - 0.18 * (x1 - x0), y1 - 0.18 * (y1 - y0)), xytext=(x0 + 0.18 * (x1 - x0), y0 + 0.18 * (y1 - y0)),
                   arrowprops=dict(arrowstyle='<|-|>', color=C[k] if k < 5 else MUTED, lw=2.0, mutation_scale=14))
        mx, my = (x0 + x1) / 2, (y0 + y1) / 2
        off = {0: (0, 0.11), 1: (0.07, 0), 2: (0, -0.11), 3: (-0.07, 0), 4: (0.2, -0.05)}[k]
        a.text(mx + off[0], my + off[1], lab[k], fontsize=8.6, color=INK, ha={1: 'left', 3: 'right'}.get(k, 'center'), va='center')
    for n, (x, y) in P.items():
        a.add_patch(plt.Circle((x, y), 0.16, color='#E6F1F2', ec='#0E6B74', lw=1.4, zorder=3))
        a.text(x, y, str(n), ha='center', va='center', fontsize=12, weight='bold', zorder=4)
        a.text(x + (-0.2 if x == 0 else 0.2), y + (0.24 if y == 1 else -0.24), names[n], ha='right' if x == 0 else 'left', va='center', fontsize=8.8, color=MUTED)
    fig.tight_layout(); fig.savefig(out, facecolor='white'); plt.close(fig)

def main(outdir):
    R = json.load(open(os.path.join(HERE, 'res', 'poc.json')))
    fig_ge_qian(R, os.path.join(outdir, 'fig_geqian.png')); fig_tcoed(R, os.path.join(outdir, 'fig_tcoed.png')); fig_network(os.path.join(outdir, 'fig_network.png'))

if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, 'res'))
