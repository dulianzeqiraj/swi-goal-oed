"""Hydrochemistry of the four analyses of Cenameri and Beqiraj (2016): seawater fraction, deviations from
conservative mixing, Na/Cl, Revelle ratio, base-exchange index read against conservative mixing, gains over the
fresh well and the Cl/Br ratio predicted for a marine and for a halite origin of the chloride. Writes
results/hydrochem.json.

    f       = (Cl - Cl_f) / (Cl_sw - Cl_f)                 fresh end-member: well 193
    dX      = X_obs - [X_f + f (X_sw - X_f)]  [meq/L]      X = Na, Ca, Mg, K, SO4
    BEX     = Na + K + Mg - 1.0716 Cl         [meq/L]      Stuyfzand (2008)
    BEX_mix = BEX of the conservative mixture (same chloride as the sample)
    dBEX    = BEX - BEX_mix = dNa + dK + dMg               < 0 salinization, > 0 freshening, whatever the BEX of
                                                            the fresh end-member (well 193 has BEX = +2.45 meq/L)
    gain    = X_obs - X_f                     [meq/L]      Na and Cl gained over the fresh well, and the largest
                                                            absolute gain of Ca, Mg, K, SO4 and HCO3
    Cl/Br   predicted for the sample (by mass): marine, Br = Br_f + f (Br_sw - Br_f); halite, Br = Br_f + gain_Cl / 1000;
            Br_f from the chloride of well 193 at the Cl/Br of 100 to 200 of shallow groundwater (Davis et al., 1998)
Seawater: standard seawater (Millero et al., 2008) scaled to the southern Adriatic, S = 38.3, rho = 1.0285.
Same formulas as matlab/fkcl_hydrochem.m.
"""
import json
import os
import pandas as pd
import fkcl_model as M

SW35 = dict(Cl=19353, Na=10781, Mg=1284, Ca=412, K=399, SO4=2712, HCO3=145, Br=67.3)   # mg/kg at S = 35
S_ADR, RHO_SW = 38.3, 1.0285
MOLAR = dict(Cl=35.453, Na=22.990, Ca=40.078, Mg=24.305, K=39.098, HCO3=61.017, SO4=96.06, Br=79.904)
CHARGE = dict(Cl=1, Na=1, Ca=2, Mg=2, K=1, HCO3=1, SO4=2, Br=1)
CLBR_FRESH = (100, 200)     # Cl/Br by mass of shallow groundwater (Davis et al., 1998)
CLBR_HALITE = 1000          # lower end of Cl/Br for water affected by the dissolution of halite (Davis et al., 1998)
RES = os.path.join(os.path.dirname(__file__), '..', 'results')


def meq(ion, mg):
    return mg / MOLAR[ion] * CHARGE[ion]


def bex(na, k, mg, cl):
    """Base-exchange index of Stuyfzand (2008) from concentrations in mg/L, in meq/L."""
    return meq('Na', na) + meq('K', k) + meq('Mg', mg) - 1.0716 * meq('Cl', cl)


def main():
    sw = {k: v * S_ADR / 35 * RHO_SW for k, v in SW35.items()}
    raw = pd.read_excel(M.fk.default_xlsx(), sheet_name='5_Cenameri2016_Chemistry', header=None)
    hdr = raw.index[raw[0].astype(str).str.strip() == 'Well_no'][0]
    ch = raw.iloc[hdr + 1:].copy(); ch.columns = raw.iloc[hdr].astype(str).str.strip()
    ch = ch[pd.to_numeric(ch['Well_no'], errors='coerce').notna()]
    col = lambda ion: ch[f'{ion}_mg_L'].astype(float).to_numpy()
    well = ch['Well_no'].astype(int).astype(str).tolist()
    X = {ion: col(ion) for ion in ['Cl', 'Na', 'Ca', 'Mg', 'K', 'SO4', 'HCO3']}
    i0 = well.index('193')
    f = (X['Cl'] - X['Cl'][i0]) / (sw['Cl'] - X['Cl'][i0])
    br_f = [X['Cl'][i0] / r for r in CLBR_FRESH]                     # bromide of the fresh water, mg/L (high, low)
    out = []
    for k, w in enumerate(well):
        d = {}
        mix = {}
        for ion in ['Na', 'Ca', 'Mg', 'K', 'SO4']:
            mix[ion] = X[ion][i0] + f[k] * (sw[ion] - X[ion][i0])
            d['d' + ion] = round(float(meq(ion, X[ion][k]) - meq(ion, mix[ion])), 4)
        b_obs = bex(X['Na'][k], X['K'][k], X['Mg'][k], X['Cl'][k])
        b_mix = bex(mix['Na'], mix['K'], mix['Mg'], X['Cl'][k])
        d.update(well=w, f=round(float(f[k]), 4), Cl=float(X['Cl'][k]), Na=float(X['Na'][k]),
                 TDS=float(ch['Mp_TDS_mg_L'].astype(float).iloc[k]),
                 NaCl=round(float((X['Na'][k] / MOLAR['Na']) / (X['Cl'][k] / MOLAR['Cl'])), 4),
                 revelle=round(float(meq('Cl', X['Cl'][k]) / meq('HCO3', X['HCO3'][k])), 4),
                 BEX=round(float(b_obs), 4), BEX_mix=round(float(b_mix), 4), dBEX=round(float(b_obs - b_mix), 4),
                 gain_Na=round(float(meq('Na', X['Na'][k]) - meq('Na', X['Na'][i0])), 4),
                 gain_Cl=round(float(meq('Cl', X['Cl'][k]) - meq('Cl', X['Cl'][i0])), 4),
                 gain_other_max=round(float(max(abs(meq(i, X[i][k]) - meq(i, X[i][i0])) for i in ['Ca', 'Mg', 'K', 'SO4', 'HCO3'])), 4))
        if f[k] > 0:
            g = X['Cl'][k] - X['Cl'][i0]                                 # chloride gained over the fresh well, mg/L
            marine = [X['Cl'][k] / (b + f[k] * (sw['Br'] - b)) for b in br_f]
            d.update(ClBr_marine=[round(float(min(marine)), 1), round(float(max(marine)), 1)],
                     ClBr_halite_min=round(float(X['Cl'][k] / (g / CLBR_HALITE + max(br_f))), 1))
        if f[k] < 1e-6:
            d['state'] = 'fresh end-member'
        elif d['dBEX'] < 0:
            d['state'] = 'salinization (reverse cation exchange)'
        else:
            d['state'] = 'sodium excess: freshening or non-marine NaCl'
        out.append(d)
    pos = dict(zip(well, ch['Transect_position'].astype(str)))
    res = dict(seawater_mgL={k: round(v, 1) for k, v in sw.items()},
               seawater_BEX=round(float(bex(sw['Na'], sw['K'], sw['Mg'], sw['Cl'])), 4),
               seawater_ClBr=round(float(sw['Cl'] / sw['Br']), 1), wells=out, positions=pos)
    with open(os.path.join(RES, 'hydrochem.json'), 'w') as fh:
        json.dump(res, fh, indent=1)
    for d in out:
        s = (f"{d['well']}: f = {100 * d['f']:.2f} %, BEX = {d['BEX']:+.2f} meq/L, mixture {d['BEX_mix']:+.2f}, "
             f"difference {d['dBEX']:+.2f}; gains Na {d['gain_Na']:.2f}, Cl {d['gain_Cl']:.2f}, others at most {d['gain_other_max']:.2f} meq/L")
        if 'ClBr_marine' in d:
            s += f"; Cl/Br if marine {d['ClBr_marine'][0]:.0f} to {d['ClBr_marine'][1]:.0f}, if halite {d['ClBr_halite_min']:.0f} or more"
        print(s + f" ({d['state']})")


if __name__ == '__main__':
    main()
