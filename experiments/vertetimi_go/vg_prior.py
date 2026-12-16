"""VERTETIMI-GO, joint samples for the transport layer.

One draw = hydraulic member (from the ensemble), places of the three solute sources (anywhere on their supports),
their totals and Br/Cl ratios, strengths and signatures of the three waters, and the measurement noise.  The draw
gives the outcome of every candidate measurement (Cl, Br, d18O, tritium at the 20 samples) and the true chloride
shares.  The transport maps (vg_transport) are fitted to these joint samples."""
import numpy as np

import vg_core as V
import vg_infer as NF

H, I = V.H, V.I
TR = ('Cl', 'Br', 'd18O', 'H3')


def sample(E, G, n, rng, members=None, target=None, min_cl=100.0, per_member=4, zones='random'):
    """n joint draws.  members: indices of the ensemble to draw from (default all).  target: if given, only the
    draws whose OBSERVED chloride at the target sample exceeds min_cl are kept ('the well is saline').
    Returns dict: obs[tracer] (n x 20), share (n x 20 x 6), member (n), S (n x 6)."""
    members = np.arange(len(E['head'])) if members is None else np.asarray(members)
    out = {t: [] for t in TR}
    share, mem, S = [], [], []
    while len(mem) < n:
        j = int(members[rng.integers(len(members))])
        R = NF.member_R(E, G, j)
        for _ in range(per_member):
            z = NF.random_zones(rng) if zones == 'random' else NF.LIB_ZONES
            tr = NF.draw_truth_geo(R, rng, z)
            if target is not None and tr['obs']['Cl'][target] <= min_cl:
                continue
            for t in TR:
                out[t].append(tr['obs'][t])
            share.append(tr['share']); mem.append(j); S.append(tr['S'])
    res = {t: np.array(out[t][:n]) for t in TR}
    res['share'] = np.array(share[:n]); res['member'] = np.array(mem[:n]); res['S'] = np.array(S[:n])
    return res


def classes_of(E, n_toe=3):
    """Hydraulic classes of the ensemble: terciles of the intrusion length (toe of the 2 % isoline) crossed with the
    lagoon (leaking or not).  Returns the class index of every member and the labels."""
    toe = E['toe02']; q = np.quantile(toe, np.linspace(0, 1, n_toe + 1)[1:-1])
    a = np.searchsorted(q, toe, side='right')
    b = (E['th_vL'] > 0).astype(int)
    lab = [f'toe {("short", "medium", "long")[i] if n_toe == 3 else i}, lagoon {("tight", "leaking")[j]}'
           for i in range(n_toe) for j in range(2)]
    return a * 2 + b, lab
