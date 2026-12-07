"""Hydrochemistry of the four analyses of Cenameri and Beqiraj (2016): seawater fraction, deviations from
conservative mixing, Na/Cl, Revelle ratio and base-exchange index. Writes results/hydrochem.json.

    f   = (Cl - Cl_f) / (Cl_sw - Cl_f)                   fresh end-member: well 193
    dX  = X_obs - [X_f + f (X_sw - X_f)]  [meq/L]        X = Na, Ca, Mg, K, SO4
    BEX = Na + K + Mg - 1.0716 Cl         [meq/L]        Stuyfzand (2008): < 0 salinization, > 0 freshening
Seawater: standard seawater (Millero et al., 2008) scaled to the southern Adriatic, S = 38.3, rho = 1.0285.

The fresh end-member is rich in magnesium (well 193: Mg 2.02 meq/L, BEX +2.45 meq/L), so its conservative mixtures
with seawater have a positive BEX as well, and the sign of BEX alone does not show freshening here. The indices are
therefore also given for the mixture that has the chloride of the sample, and as the difference from it:

    BEX_mix      = BEX of [X_f + f (X_sw - X_f)]             the mixing line, (1 - f) BEX_f + f BEX_sw
    dBEX         = BEX - BEX_mix = dNa + dK + dMg            what the sample adds to the mixture (dCl = 0)
    BEX_noMg     = Na + K - r Cl                             r = (Na + K)/Cl of the seawater end-member (0.8778)
    BEX_noMg_mix, dBEX_noMg = dNa + dK                       the same for the index without magnesium
    gX           = X - X_f               [meq/L]             gain over well 193, X = Na, K, Mg, Ca, Cl, SO4, HCO3
    gNaCl        = gNa / gCl                                 molar ratio of the sodium and the chloride gained

dBEX and dBEX_noMg do not depend on the coefficients 1.0716 and r, because the mixture has the chloride of the
sample. Stuyfzand (2008) gives the index without magnesium for dolomitic aquifers, BEXD = Na + K - 0.8768 Cl (mean
ocean water); r is the same ratio for the end-member used here. Neither index separates freshening from NaCl of
non-marine origin: 1 meq/L of dissolved NaCl lowers BEX by 0.0716 meq/L and raises BEX_noMg by 1 - r = 0.122 meq/L.
The gain shows which salt was added: seawater brings Mg, SO4, Ca and K with the chloride, NaCl does not.
Same formulas as matlab/fkcl_hydrochem.m.
"""
import json
import os
import pandas as pd
import fkcl_model as M

SW35 = dict(Cl=19353, Na=10781, Mg=1284, Ca=412, K=399, SO4=2712, HCO3=145)     # mg/kg at S = 35
S_ADR, RHO_SW = 38.3, 1.0285
MOLAR = dict(Cl=35.453, Na=22.990, Ca=40.078, Mg=24.305, K=39.098, HCO3=61.017, SO4=96.06)
CHARGE = dict(Cl=1, Na=1, Ca=2, Mg=2, K=1, HCO3=1, SO4=2)
GAIN = ['Na', 'K', 'Mg', 'Ca', 'Cl', 'SO4', 'HCO3']                             # ions of the gain over well 193
RES = os.path.join(os.path.dirname(__file__), '..', 'results')


def meq(ion, mg):
    return mg / MOLAR[ion] * CHARGE[ion]


def compute():
    """Unrounded results: (sw, r, rows, positions). sw is the seawater end-member in mg/L, r its (Na + K)/Cl in
    meq/L, rows a list with one dict per analysis in the order of the workbook."""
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
    r = (meq('Na', sw['Na']) + meq('K', sw['K'])) / meq('Cl', sw['Cl'])
    out = []
    for k, w in enumerate(well):
        d = {}
        mix = {ion: meq(ion, X[ion][i0] + f[k] * (sw[ion] - X[ion][i0])) for ion in GAIN}      # the mixture, meq/L
        for ion in ['Na', 'Ca', 'Mg', 'K', 'SO4']:
            d['d' + ion] = float(meq(ion, X[ion][k]) - mix[ion])
        d.update(well=w, f=float(f[k]), Cl=float(X['Cl'][k]), Na=float(X['Na'][k]),
                 TDS=float(ch['Mp_TDS_mg_L'].astype(float).iloc[k]),
                 NaCl=float((X['Na'][k] / MOLAR['Na']) / (X['Cl'][k] / MOLAR['Cl'])),
                 revelle=float(meq('Cl', X['Cl'][k]) / meq('HCO3', X['HCO3'][k])),
                 BEX=float(meq('Na', X['Na'][k]) + meq('K', X['K'][k]) + meq('Mg', X['Mg'][k])
                           - 1.0716 * meq('Cl', X['Cl'][k])))
        d['BEX_mix'] = float(mix['Na'] + mix['K'] + mix['Mg'] - 1.0716 * mix['Cl'])
        d['dBEX'] = d['BEX'] - d['BEX_mix']
        d['BEX_noMg'] = float(meq('Na', X['Na'][k]) + meq('K', X['K'][k]) - r * meq('Cl', X['Cl'][k]))
        d['BEX_noMg_mix'] = float(mix['Na'] + mix['K'] - r * mix['Cl'])
        d['dBEX_noMg'] = d['BEX_noMg'] - d['BEX_noMg_mix']
        for ion in GAIN:
            d['g' + ion] = float(meq(ion, X[ion][k]) - meq(ion, X[ion][i0]))
        d['gNaCl'] = d['gNa'] / d['gCl'] if d['gCl'] != 0 else None                 # undefined for well 193
        out.append(d)
    pos = dict(zip(well, ch['Transect_position'].astype(str)))
    return sw, float(r), out, pos


def report(out, r):
    """The table that fkcl_hydrochem.m prints as well (same format)."""
    for d in out:
        print(f"{d['well']}: f = {100 * d['f']:.2f} %, BEX = {d['BEX']:+.2f} meq/L")
    print(f'indices of each analysis and of the conservative mixture with the same chloride, meq/L (r = {r:.4f})')
    print('well     BEX     mix    diff | Na+K-rCl     mix    diff')
    for d in out:
        print(f"{d['well']:<4s} {d['BEX']:+7.2f} {d['BEX_mix']:+7.2f} {d['dBEX']:+7.2f} |  {d['BEX_noMg']:+7.2f} "
              f"{d['BEX_noMg_mix']:+7.2f} {d['dBEX_noMg']:+7.2f}")
    print('gain over well 193, meq/L, and molar Na/Cl of the gain')
    print('well      Na       K      Mg      Ca      Cl     SO4    HCO3   Na/Cl')
    for d in out:
        if d['gNaCl'] is not None:
            print(f"{d['well']:<4s} " + ' '.join(f"{d['g' + ion]:+7.2f}" for ion in GAIN) + f" {d['gNaCl']:7.2f}")


def main():
    sw, r, out, pos = compute()
    rnd = [{k: (round(v, 4) if isinstance(v, float) and k not in ('Cl', 'Na', 'TDS') else v) for k, v in d.items()}
           for d in out]
    res = dict(seawater_mgL={k: round(v, 1) for k, v in sw.items()}, wells=rnd, positions=pos,
               NaK_Cl_seawater=round(r, 5))
    with open(os.path.join(RES, 'hydrochem.json'), 'w') as fh:
        json.dump(res, fh, indent=1)
    report(out, r)


if __name__ == '__main__':
    main()
