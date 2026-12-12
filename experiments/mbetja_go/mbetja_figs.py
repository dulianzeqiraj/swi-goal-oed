"""Figurat e rishikimit MBETJA-GO (shqip). usage: python mbetja_figs.py OUTDIR [Q]"""
import json, os, sys
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

HERE = os.path.dirname(os.path.abspath(__file__))
C = ['#2a78d6', '#eb6834', '#1baf7a', '#c43e8f', '#6250d6']
INK, MUTED, GRID = '#1f2933', '#52606d', '#d9dee4'
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 10, 'axes.edgecolor': MUTED, 'axes.labelcolor': INK,
                     'xtick.color': MUTED, 'ytick.color': MUTED, 'axes.spines.top': False, 'axes.spines.right': False,
                     'axes.grid': True, 'grid.color': GRID, 'grid.linewidth': 0.6, 'legend.frameon': False})


def fig_pipeline(out):
    fig, ax = plt.subplots(figsize=(10, 3.3)); ax.set_axis_off(); ax.set_xlim(0, 10); ax.set_ylim(0, 3.3)
    boxes = [(0.1, 'Rrjeti nervor\n$\\tilde u(\\theta)$', 'PCA + MLP; humbja =\ntë dhëna + mbetja', C[0]),
             (2.1, 'Posteriori i\nzëvendësuesit $\\nu$', 'MCMC pa asnjë\nzgjidhje të PDE-së', C[4]),
             (4.1, 'Certifikata', 'mbetja $r=b-A\\tilde u$,\nankora $P$, $\\gamma(\\theta)$,\nkorrigjimi dual', C[2]),
             (6.1, 'Intervali $[L,U]$', 'kufij deterministë për\n$P(h_w<h_{kr}\\mid y)$', C[1]),
             (8.1, 'Rafinimi lakmues', 'zgjidhje të vërteta\nvetëm aty ku duhen', C[3])]
    for x, t, sub, col in boxes:
        ax.add_patch(FancyBboxPatch((x, 0.75), 1.75, 1.95, boxstyle='round,pad=0.04,rounding_size=0.12', fc='white', ec=col, lw=1.6))
        ax.text(x + 0.875, 2.25, t, ha='center', va='center', fontsize=10.5, color=col, weight='bold')
        ax.text(x + 0.875, 1.3, sub, ha='center', va='center', fontsize=8.6, color=INK)
    for x in (1.9, 3.9, 5.9, 7.9):
        ax.annotate('', xy=(x + 0.2, 1.72), xytext=(x - 0.03, 1.72), arrowprops=dict(arrowstyle='-|>', color=MUTED, lw=1.4))
    ax.annotate('', xy=(7.0, 0.55), xytext=(9.0, 0.55), arrowprops=dict(arrowstyle='-|>', color=C[3], lw=1.2, connectionstyle='arc3,rad=0.25'))
    ax.text(8.0, 0.12, 'ngushton intervalin derisa $U-L\\leq$ toleranca', ha='center', fontsize=8.6, color=C[3])
    ax.text(5.0, 3.12, 'MBETJA-GO: mbetja e PDE-së është certifikata e kalibrimit', ha='center', fontsize=11.5, color=INK, weight='bold')
    fig.savefig(out, dpi=200, bbox_inches='tight'); plt.close(fig)


def fig_cert(A, R, out):
    fig, axs = plt.subplots(1, 2, figsize=(10, 4.1), gridspec_kw=dict(wspace=0.28))
    ax = axs[0]; k = 'C'
    err, epg, ep, errc, ec = A[f'{k}_errp'], A[f'{k}_epg'], A[f'{k}_ep'], A[f'{k}_errc'], A[f'{k}_ec']
    lo = 1e-6
    ax.loglog(np.maximum(err, lo), epg, '.', ms=2.5, color=C[4], alpha=0.5, label='i thjeshtë, ankorë globale')
    ax.loglog(np.maximum(err, lo), ep, '.', ms=2.5, color=C[0], alpha=0.5, label='i thjeshtë, 16 ankora')
    ax.loglog(np.maximum(errc, lo), ec, '.', ms=2.5, color=C[2], alpha=0.6, label='dual (me korrigjim), 16 ankora')
    xx = np.array([lo, 1]); ax.plot(xx, xx, color=INK, lw=1); ax.text(2e-5, 1e-5, 'kufi = gabim', rotation=33, fontsize=8, color=INK)
    ax.set_xlim(lo, 0.3); ax.set_ylim(lo, 3)
    ax.set_xlabel('gabimi i vërtetë në pusin e furnizimit $|h_w-\\tilde h_w|$'); ax.set_ylabel('kufiri i certifikuar $\\varepsilon$')
    ax.legend(loc='upper left', fontsize=8, markerscale=4); ax.set_title('a) Çdo pikë është mbi diagonale', fontsize=10.5, loc='left')
    ax = axs[1]; keys = ['A', 'B', 'C']; lab = ['A: 100 etiketa', 'B: 1000 etiketa', 'C: 100 + mbetja']
    qs = sorted(int(q) for q in R['surrogates']['A']['q'])
    for i, kk in enumerate(keys):
        e = [R['surrogates'][kk]['q'][str(q)]['E2']['eta_med'] for q in qs]
        ax.semilogy(qs, e, 'o-', color=C[i], lw=2, ms=6, label=lab[i])
    nn = R['surrogates']['C'].get('no_net')
    if nn:
        ax.semilogy(qs, [nn[str(q)]['E2']['eta_med'] for q in qs], 's--', color=MUTED, lw=1.5, ms=5, label='pa rrjet (nisja nga ankora)')
    ax.axhline(0.1, color=MUTED, lw=1, ls=':'); ax.text(qs[-1], 0.115, '$\\eta=0{,}1$', ha='right', fontsize=8, color=MUTED)
    ax.set_xticks(qs); ax.set_xlabel('hapa lustrimi $q$ (vetëm zëvendësime prapa me $P$)')
    ax.set_ylabel('mediana e $\\eta(\\theta)$ (kufiri i $|\\Phi-\\Phi_c|$)')
    ax.legend(fontsize=8.5, loc='upper right'); ax.set_title('b) Kufiri i log-raportit të peshave', fontsize=10.5, loc='left')
    fig.savefig(out, dpi=200, bbox_inches='tight'); plt.close(fig)


def fig_interval(A, R, q, out):
    fig, axs = plt.subplots(1, 2, figsize=(10, 4.1), gridspec_kw=dict(wspace=0.3))
    k = 'C'; s = R['surrogates'][k]
    Mg, Lg, Ug, Lr, Ur = (A[f'{k}_q{q}_{x}'] for x in ('M', 'Lg', 'Ug', 'Lr', 'Ur'))
    for ax, xmax, ylim in ((axs[0], 150, (0, 1)), (axs[1], None, (0.12, 0.28))):
        m = Mg <= (xmax or Mg.max())
        ax.axhspan(R['P_true'] - 2 * R['P_true_se'], R['P_true'] + 2 * R['P_true_se'], color=C[2], alpha=0.35, lw=0,
                   label='$P_\\mu\\pm 2$ g.s. (MCMC i vërtetë, 600 000 zgjidhje)')
        ax.fill_between(Mg[m], Lg[m], Ug[m], color=C[0], alpha=0.35, lw=0, label='$[L,U]$, rafinim lakmues')
        ax.plot(Mg[m], Lr[m], color=C[1], lw=1.3); ax.plot(Mg[m], Ur[m], color=C[1], lw=1.3, label='$L$ dhe $U$, rafinim i rastit')
        ax.axhline(s['P_IS'], color=INK, lw=1.2, label='$P_{IS}$ (të gjitha mostrat të zgjidhura)')
        ax.axhline(s['P_naive'], color=C[3], lw=1.3, ls='--', label='$P_\\nu$ e zëvendësuesit (pa certifikatë)')
        ax.set_ylim(*ylim); ax.set_xlabel('zgjidhje të vërteta $M$ (rafinime)'); ax.set_ylabel('$P(h_w<h_{kr}\\mid y)$')
    axs[0].set_xlim(0, 150); axs[0].set_title(f'a) Zëvendësuesi C, q = {q}: 150 rafinimet e para', fontsize=10.5, loc='left')
    axs[1].set_xscale('symlog', linthresh=10); axs[1].set_xlim(0, Mg.max())
    axs[1].set_title('b) Zmadhim; e gjithë rruga deri te %d mostra' % R['Ns'], fontsize=10.5, loc='left')
    axs[0].legend(fontsize=7.6, loc='upper right')
    fig.savefig(out, dpi=200, bbox_inches='tight'); plt.close(fig)


def fig_cost(R, out):
    fig, ax = plt.subplots(figsize=(10, 3.9))
    keys = ['A', 'B', 'C', 'D']; lab = ['A: vetëm të dhëna, 100 etiketa', 'B: vetëm të dhëna, 1000 etiketa',
                                        'C: 100 etiketa + mbetja (MBETJA-GO)', 'pa rrjet: nisja nga ankora']
    qs = sorted(int(q) for q in R['surrogates']['A']['q']); w = 0.2
    for i, kk in enumerate(keys):
        s = R['surrogates'][kk] if kk != 'D' else dict(R['surrogates']['C'], labels=0, q=R['surrogates']['C']['no_net'])
        tot = []
        for q in qs:
            m = s['q'][str(q)]['E2']['M_greedy_002']
            tot.append(s['labels'] + s['anchors'] + (m if m is not None else s['Ns']))
        x = np.arange(len(qs)) + (i - 1.5) * w
        b = ax.bar(x, tot, w * 0.92, color=C[i] if kk != 'D' else '#9aa5b1', label=lab[i])
        for xi, t in zip(x, tot):
            ax.text(xi, t * 1.08, f'{t}', ha='center', fontsize=7, color=INK)
    ax.set_yscale('log'); ax.set_ylim(50, 3e7)
    ax.axhline(R['truth_solves'], color=MUTED, lw=1, ls='--')
    ax.text(len(qs) - 0.5, R['truth_solves'] * 1.25, 'MCMC me modelin e vërtetë: %s zgjidhje' % format(R['truth_solves'], ',').replace(',', ' '),
            ha='right', fontsize=8.4, color=MUTED)
    ax.set_xticks(np.arange(len(qs))); ax.set_xticklabels([f'q = {q}' for q in qs])
    ax.set_ylabel('zgjidhje të vërteta gjithsej\n(etiketa + ankora + rafinime)')
    ax.set_title('Kosto deri te intervali i certifikuar me gjerësi $\\leq 0{,}02$', fontsize=10.5, loc='left')
    ax.legend(fontsize=8, loc='upper left', ncol=2)
    fig.savefig(out, dpi=200, bbox_inches='tight'); plt.close(fig)


def main(outdir, q=None):
    R = json.load(open(os.path.join(HERE, 'res', 'mbetja.json'), encoding='utf-8'))
    A = np.load(os.path.join(HERE, 'res', 'mbetja_arrays.npz'))
    q = R.get('q_main', 2) if q is None else q
    fig_pipeline(os.path.join(outdir, 'fig_pipeline.png'))
    fig_cert(A, R, os.path.join(outdir, 'fig_cert.png'))
    fig_interval(A, R, q, os.path.join(outdir, 'fig_interval.png'))
    fig_cost(R, os.path.join(outdir, 'fig_cost.png'))


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else '.', int(sys.argv[2]) if len(sys.argv) > 2 else None)
