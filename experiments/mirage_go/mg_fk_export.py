"""Fushe-Kuqe sector of the chloride study on 1 km blocks, for the MATLAB code of MIRAGE-GO.

The coastal sector of the chloride model (chloride_fk/python/fkcl_model.py: 3545 cells of 0.25 km, 221.6 km^2,
sea contact north of y = 29.5 km) is aggregated to blocks of 1 km:
  * block area, centroid, mean conductivity of the IDW field, mean depth of the aquifer top (the cover);
  * conductance between blocks: every fine face between two blocks contributes T_h * 0.25 km / 1 km, with T_h the
    harmonic mean of the block transmissivities (T = K b, b = 30 m);
  * conductance to the sea: every sea-contact cell contributes T * 1000 m / (gap + 500 m);
  * the pilot zone of each block (majority of its cells);
  * the supply wells A and B, the wells of the workbook inside the sector (monitoring candidates) and the candidate
    sites of the earlier design studies (res_geo/mar_geo.json).
The output res_fk/fk_blocks.mat is derived from the data workbook and holds well locations: it stays out of git.

usage: python3 mg_fk_export.py
"""
import json
import os
import sys

import numpy as np
from scipy.io import savemat

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'chloride_fk', 'python'))
import fkcl_model as M  # noqa: E402

BLK = 1.0          # km
B_AQ = 30.0        # m, aquifer thickness of the companion model


def main():
    m = M.Model()
    v = np.flatnonzero(m.valid)
    bi = np.floor(m.cx / BLK).astype(int); bj = np.floor(m.cy / BLK).astype(int)
    keys = sorted(set(zip(bi[v], bj[v])))
    bid = {k: n for n, k in enumerate(keys)}
    blk = -np.ones(m.Nc, int)
    blk[v] = [bid[(bi[c], bj[c])] for c in v]
    nb = len(keys)
    cnt = np.bincount(blk[v], minlength=nb).astype(float)
    area = cnt * m.area                                            # m^2
    cx = np.bincount(blk[v], weights=m.cx[v], minlength=nb) / cnt
    cy = np.bincount(blk[v], weights=m.cy[v], minlength=nb) / cnt
    K = np.bincount(blk[v], weights=m.Kidw[v], minlength=nb) / cnt
    cover = np.bincount(blk[v], weights=m.cover[v], minlength=nb) / cnt
    T = K * B_AQ                                                   # m^2/d
    zone = np.array([np.bincount(m.zone[v][blk[v] == b]).argmax() for b in range(nb)])
    # conductances between blocks
    I, J = blk[m.fI], blk[m.fJ]
    cross = (I >= 0) & (J >= 0) & (I != J)
    a, b = np.minimum(I[cross], J[cross]), np.maximum(I[cross], J[cross])
    pairs = {}
    for p, q in zip(a, b):
        pairs[(p, q)] = pairs.get((p, q), 0) + 1
    fi = np.array([k[0] for k in pairs]); fj = np.array([k[1] for k in pairs]); nf = np.array(list(pairs.values()), float)
    Th = 2 * T[fi] * T[fj] / (T[fi] + T[fj])
    cond = Th * nf * (m.dx / BLK)                                  # m^2/d
    # conductance to the sea
    gsea = np.zeros(nb)
    gap = 1000 * m.gap_row[m.aj[m.sea_idx]]
    np.add.at(gsea, blk[m.sea_idx], T[blk[m.sea_idx]] * 1000.0 / (gap + 500.0))
    # wells of the workbook inside the sector (one per block, the first in the workbook order)
    W = m.base.Wk; ids = m.base.wellID
    wb = []
    for k in range(len(W)):
        c = np.argmin(np.hypot(m.cx - W[k, 0], m.cy - W[k, 1]))
        if m.valid[c] and np.hypot(m.cx[c] - W[k, 0], m.cy[c] - W[k, 1]) < 0.2:
            wb.append((blk[c], ids[k], W[k, 0], W[k, 1]))
    seen, wells = set(), []
    for w in wb:
        if w[0] not in seen:
            seen.add(w[0]); wells.append(w)
    mar = json.load(open(os.path.join(HERE, '..', 'prag_go_fushe_kuqe', 'res_geo', 'mar_geo.json')))
    sup = mar['supply']

    def block_of(x, y):
        c = np.argmin(np.hypot(m.cx - x, m.cy - y))
        return int(blk[c]) if m.valid[c] else -1
    supply = np.array([[block_of(sup[s]['x'], sup[s]['y']), sup[s]['x'], sup[s]['y']] for s in ('A', 'B')])
    sites = []
    for key in ('prag', 'ens', 'area'):
        for s_ in mar[key]['sites']:
            if s_['in_sector']:
                sites.append([block_of(s_['x'], s_['y']), s_['x'], s_['y']])
    sites = np.array(sites)
    dist = np.array([np.min(m.dist[v][blk[v] == b]) for b in range(nb)])          # km to the shoreline
    os.makedirs(os.path.join(HERE, 'res_fk'), exist_ok=True)
    out = os.path.join(HERE, 'res_fk', 'fk_blocks.mat')
    savemat(out, dict(nb=float(nb), area=area, cx=cx, cy=cy, K=K, T=T, cover=cover, zone=zone + 1.0, fi=fi + 1.0,
                      fj=fj + 1.0, cond=cond, gsea=gsea, dist=dist, R=float(m.base.P['R']), b=B_AQ,
                      wells_blk=np.array([w[0] for w in wells]) + 1.0, wells_xy=np.array([[w[2], w[3]] for w in wells]),
                      wells_id=np.array([w[1] for w in wells], dtype=object), supply_blk=supply[:, 0] + 1.0,
                      supply_xy=supply[:, 1:], QA=mar['pumping']['QA'], QB=mar['pumping']['QB'],
                      sites_blk=sites[:, 0] + 1.0, sites_xy=sites[:, 1:], sector_km2=float(area.sum() / 1e6)),
            do_compression=True)
    print(f'{nb} blocks, {area.sum() / 1e6:.1f} km2, {len(fi)} block faces, {int((gsea > 0).sum())} sea blocks '
          f'(conductance {gsea.sum():.0f} m2/d); T {T.min():.0f}-{T.max():.0f} m2/d; cover {cover.min():.1f}-{cover.max():.1f} m; '
          f'zones {sorted(set(zone + 1))}; {len(wells)} well blocks; supply blocks {supply[:, 0]}; {len(sites)} sites; R {m.base.P["R"]} m/d')


if __name__ == '__main__':
    main()
