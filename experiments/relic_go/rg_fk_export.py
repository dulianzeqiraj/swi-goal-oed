"""Section A-A' of the Fushe-Kuqe chloride study for the MATLAB code of RELIC-GO.

For the three posterior members of chloride_fk/results/section_summary.json (5th, 50th and 95th percentile of the
deep-wedge area) this script rebuilds the inputs of the variable-density section (column edges, layer edges, aquifer
top and bottom, horizontal conductivity of every column, freshwater discharge to the sea) with the Python model of
the chloride study, checks them against the stored sections and writes out/fk_section_<tag>.mat together with the
stored steady state. Nothing is solved here. The .mat files are derived from the data workbook and are not committed.

usage: python3 rg_fk_export.py
"""
import json
import os
import sys

import numpy as np
from scipy.io import savemat

HERE = os.path.dirname(os.path.abspath(__file__))
FK = os.path.join(HERE, '..', '..', 'chloride_fk')
sys.path.insert(0, os.path.join(FK, 'python'))
import fkcl_model as M  # noqa: E402
import fkcl_post as P  # noqa: E402

RES = os.path.join(FK, 'results')
Y_SEC, DXS, DZS = 36.5, 100.0, 5.0


def main():
    summ = json.load(open(os.path.join(RES, 'section_summary.json')))['runs']
    m = M.Model()
    Pp, _ = P.load_posterior(2000, 5)
    os.makedirs(os.path.join(HERE, 'out'), exist_ok=True)
    for tag in ('p05', 'p50', 'p95'):
        i = summ[tag]['index']
        p = M.Model.one(Pp, i)
        j = int(round(Y_SEC / m.dx))
        o = m.run(p)
        K = m.K_field(p['theta'], p['eta'])
        rows = np.flatnonzero(m.seac & (np.abs(m.cy - Y_SEC) <= 1.0))
        sel = np.isin(m.sea_idx, rows)
        q_sea = K[m.sea_idx[sel]] * m.sea_cond[sel] * o['phi'][m.sea_idx[sel]]
        Qin = q_sea.sum() / (len(rows) * m.dxm)
        shore = m.shore_row[j]
        cells = np.flatnonzero(m.valid & (m.aj == j))
        cells = cells[np.argsort(m.cx[cells])]
        L = (m.cx[cells[-1]] + 0.5 * m.dx - shore) * 1000.0
        nx = int(round(L / DXS))
        xe = np.linspace(0.0, L, nx + 1)
        xc_km = shore + 0.5 * (xe[1:] + xe[:-1]) / 1000.0
        near = cells[np.clip(np.searchsorted(m.cx[cells] - 0.5 * m.dx, xc_km) - 1, 0, len(cells) - 1)]
        d, B = m.geometry(p)
        top, bot = d[near], d[near] + B[near]
        ze = np.arange(0.0, np.ceil(bot.max() / DZS) * DZS + 1e-9, DZS)
        Z = np.load(os.path.join(RES, f'section_{tag}.npz'))
        chk = dict(Qin=abs(Qin - summ[tag]['Qin_m2d']), L=abs(L - summ[tag]['L_m']), top=np.abs(top - Z['top']).max(),
                   bot=np.abs(bot - Z['bot']).max(), xe=np.abs(xe - Z['xe']).max(), ze=np.abs(ze - Z['ze']).max())
        assert max(chk.values()) < 1e-9, chk
        savemat(os.path.join(HERE, 'out', f'fk_section_{tag}.mat'),
                dict(xe=xe, ze=ze, top=top, bot=bot, Kcol=K[near], Qin=float(Qin), L=float(L), c=Z['c'], h=Z['h'],
                     index=float(i), eta=float(p['eta']), b_c=float(p['b_c']), R=float(p['R']), w=float(p['w']),
                     ground=float(p['ground']), Cl_s=float(p['Cl_s']), toe_vd=float(summ[tag]['toe_vd_m'])),
                do_compression=True)
        print(f"{tag}: member {i}, Qin {Qin:.4f} m2/d, L {L:.0f} m, {nx} columns, K {K[near].min():.1f}-{K[near].max():.1f} m/d,"
              f" eta {p['eta']:.3f}, ground {p['ground']:.2f} m, checks {max(chk.values()):.1e}")


if __name__ == '__main__':
    main()
