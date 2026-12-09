"""RELIC-GO article, part C2: synthetic verification of Theorems 4 to 7, Corollaries 5 and 6 and the residual
signature of Proposition 3 (Sections 4.9 to 4.13). Every number comes from res/relic_go.json."""
from math import log10
from relic_common import cite, cite_t, f, g, pc, sci, sci_up, small, pow10, MINUS


def sgn(x, d=3):
    """Signed number with d decimals and a true minus sign."""
    return ('+' if x > 0 else '') + f(x, d)


def part(R, s):
    B = []
    add = B.append
    par, cfg = R['par'], R['cfg']
    EX, RB, DC, AQ, TL = R['exch'], R['rob'], R['dec'], R['aq'], R['tail']
    ex, bad = par['ex'], par['exBad']

    # ------------------------------------------------------------------------------------------ 4.9
    add(('h2', '4.9. Sodium with a non-linear isotherm'))
    hy, hb = EX['hypo'], EX['bad']
    dNa = ex['Nas'] - ex['Naf']
    Mf, Ms = ex['Nf'] - ex['Naf'], ex['Ns'] - ex['Nas']
    lhs, rhs = ex['Naf'] / Mf, 2 * dNa / (Ms - Mf)
    Mfb = bad['Nf'] - bad['Naf']
    lhsb, rhsb = bad['Naf'] / Mfb, 2 * (bad['Nas'] - bad['Naf']) / ((bad['Ns'] - bad['Nas']) - Mfb)
    assert lhs < rhs and lhsb > rhsb and hy['minSlope'] > 0 and hy['minQu'] > 0 and hb['minSlope'] < 0
    add(('p', 'Theorem 4 and Proposition 5 were tested with sodium that exchanges against the lumped divalent '
              f"cations by the Gaines–Thomas law [[gt]] with $K={ex['K']:g}$. The fresh inflow carries "
              f"{ex['Naf']:g} meq/L of sodium among {ex['Nf']:g} meq/L of cations, seawater {ex['Nas']:g} among "
              f"{ex['Ns']:g} meq/L; the exchange capacity is {ex['cec']:g} meq per litre of pore water in the "
              f"aquifer and {par['exCecLow']:g} in the slow zone. Sodium then holds {pc(hy['betaF'], 1)} of the "
              f"exchanger in the fresh water and {pc(hy['betaS'], 0)} in seawater. Both hypotheses of the "
              f"theorem hold: the smallest slope of $q$ in $u$ found on a grid of states is {sci(hy['minQu'], 1)}, "
              r'and $\mathrm{Na}_f/\mathrm{M}_f=' + f"{g(lhs, 2)}$ lies far below the limit "
              f"{g(rhs, 2)} of [[gtcond]], so that $q^{{*}}$ rises along the whole mixing line. The slope "
              r'$1+\partial q/\partial u$, which acts as a local retardation factor, is '
              f"{f(hy['Reff'][0], 2)} in the fresh water, {f(hy['Reff'][1], 2)} at 2% of seawater and "
              f"{f(hy['Reff'][3], 2)} in seawater. No constant factor reproduces this range."))
    ID = EX['id']
    by = {i['name']: i for i in ID}
    sw, tr, rl, fo = by['seawater only'], by['truth (mixed)'], by['relic dominated'], by['freshening only']
    errmax = max(i['err'] for i in ID)
    add(('p', 'Four histories were marched with this isotherm: the three of Section 4.2, which end with the same '
              'chloride at the wells, and the natural flushing of the relic of the truth without any pumping. '
              f"Each step was solved by Newton's method in at most {max(int(i['newton']) for i in ID)} iterations. "
              'The deviation of sodium at the sample was then computed a second time, from the secant identity '
              f"[[secantadj]] with one backward sweep. The two numbers agree to a relative {sci_up(errmax)} or "
              f"better (Table {{{{exchtab}}}}), the secant slopes lie between {f(min(i['minLam'] for i in ID), 2)} "
              f"and {f(max(i['maxLam'] for i in ID), 2)}, and every adjoint weight is positive, the smallest being "
              f"{pow10(min(i['logMinAdj'] for i in ID))}."))
    add(('p', 'The table shows what the constant retardation factor of Section 4.3 misses. That linear model '
              f"overstates the deviation by a factor of {f(sw['relLinear'] / sw['rel'], 1)} for seawater alone and "
              f"of {f(rl['relLinear'] / rl['rel'], 1)} for the history dominated by the relic. For the truth the "
              'two models disagree even in sign. The identity gives the reason: the ageing steps, in which the '
              f"chloride of the slow zone falls, contribute {sgn(tr['ageing'] / tr['G'], 3)} of the seawater "
              f"sodium of the sample, the pumping steps, in which chloride rises at the wells, "
              f"{sgn(tr['pumping'] / tr['G'], 3)}, and the sum is {sgn(tr['rel'], 3)}. A sample whose relic share "
              f"is {pc(R['truth']['relic'] / R['truth']['G'], 0)} thus shows almost no sodium deviation. Sodium "
              'reads the history of chloride in the water, not the origin of the salt, and a mixed history can '
              'cancel. The sign of the deviation decides only where the history is monotone, which is the '
              'content of part (c).'))
    rows = []
    nm = {'seawater only': 'Seawater only', 'truth (mixed)': 'Relic and seawater (truth)',
          'relic dominated': 'Relic only', 'freshening only': 'Natural flushing of the relic, no pumping'}
    for i in ID:
        rows.append([nm[i['name']], f(i['G'], 5), sgn(i['rel'], 4), sci(i['err'], 0), sgn(i['ageing'] / i['G'], 4),
                     sgn(i['pumping'] / i['G'], 4), sgn(i['relLinear'], 3)])
    add(('cap', 'Table {{exchtab}}. Sodium with Gaines–Thomas exchange along four histories of the test section. '
                'Deviation of sodium from chloride at the sample, as a share of the seawater sodium of the sample: '
                'direct march, relative difference between the march and the secant identity [[secantadj]], '
                'contributions of the steps before and after the onset of pumping, and the same deviation in the '
                f"linear model with the retardation factors {par['Rf'][0]:g} and {par['Rf'][1]:g} of Section 4.3."))
    add(('table', ['History', 'Chloride of the sample', 'Deviation (march)', 'Identity, relative difference',
                   'Steps before pumping', 'Steps of the pumping period', 'Linear model'], rows,
         [4.4, 2.0, 2.0, 2.2, 1.9, 2.1, 1.7], 9))
    mo, fz = EX['mono'], EX['frozen']
    assert fz[0]['dmax'] <= 0 and fz[1]['dmin'] >= 0 and mo[0]['dmax'] <= 1e-12 and mo[1]['dmin'] >= 0
    assert fz[0]['incMin'] >= 0 and fz[1]['incMax'] < 1e-9
    add(('p', 'Part (c) was tested on histories that are monotone. With the frozen natural flow the chloride of '
              'an aquifer that starts fresh rises in every cell and every year, and that of an aquifer that '
              f"starts full of seawater never rises (largest increase {sci(fz[1]['incMax'], 0)}, round-off). After "
              f"400 years sodium is deficient in every cell in the first case, down to {f(fz[0]['dmin'], 3)}, and "
              f"in excess in every cell in the second, up to {sgn(fz[1]['dmax'], 3)}; at the wells the deviations "
              f"are {sgn(fz[0]['rel'], 2)} and {sgn(fz[1]['rel'], 2)} of the seawater sodium. With the coupled "
              'model the flow changes with the salinity and the histories are monotone only up to increments of '
              f"{sci(abs(mo[0]['incMin']), 0)} and {sci(mo[1]['incMax'], 0)}. The outcome is the same: a deficit "
              f"in every cell while seawater invades, an excess in every cell while fresh water flushes "
              f"(Fig. {{{{exchfig}}}}c, d). The budget [[budget]] holds with room, {sci(mo[0]['budget'][0], 1)} "
              f"against {sci(mo[0]['budget'][1], 1)} and {sci(mo[1]['budget'][0], 1)} against "
              f"{sci(mo[1]['budget'][1], 1)}, in units of the storage."))
    fd = EX['fade']
    it = {int(t): k for k, t in enumerate(fd['t'])}
    kmax = max(range(len(fd['t'])), key=lambda k: fd['tot'][k])
    add(('p', 'The flushing run was continued to 2000 years to follow what the exchanger keeps. The total '
              'deviation, dissolved and sorbed, which is the left side of [[budget]], grows until about '
              f"{int(fd['t'][kmax])} years and then decays slowly, because the slow zone releases its sodium "
              f"over a long time. Chloride at the wells falls much faster, to {sci(fd['G'][it[2000]], 0)} of "
              'seawater. The excess of sodium over the seawater sodium of the sample therefore grows without '
              f"limit: {f(fd['sample'][it[400]], 2)} after 400 years, {f(fd['sample'][it[800]], 1)} after 800 and "
              f"{f(fd['sample'][it[2000]], 0)} after 2000 (Fig. {{{{exchfig}}}}e). The water has become a sodium "
              'water with almost no chloride. This is the sodium bicarbonate water that closes the sequence of '
              f"water types in freshening aquifers {cite('appelo1994', 'beekman1991')}, and the theorem gives "
              'its meaning: chloride was higher there, at some time that the exchanger still records, however '
              'little chloride is left.'))
    sh = EX['sharp']
    add(('p', 'The second hypothesis cannot be dropped. For a soft, sodium-rich fresh water with '
              f"{bad['Naf']:g} meq/L of sodium among {bad['Nf']:g} meq/L of cations, "
              r'$\mathrm{Na}_f/\mathrm{M}_f=' + f"{g(lhsb, 2)}$ exceeds the limit {g(rhsb, 2)}, and $q^{{*}}$ "
              f"falls up to $c={f(hb['cTurn'], 3)}$ (Fig. {{{{exchfig}}}}a). When seawater invades an aquifer "
              f"filled with this water, sodium is in excess in {int(sh['nPos'])} of the {R['N']} cells, by up to "
              f"{pc(sh['relMax'], 0)} of the seawater sodium of the cell, although chloride rises everywhere. "
              f"The identity still holds, to {sci_up(sh['err'])}; it is the sign of its terms that has changed. "
              'Condition [[gtcond]] must therefore be checked with the analyses of a site before the sign of a '
              'sodium deviation is read.'))
    add(('img', 'exchfig', 15.5))
    add(('cap', 'Fig. {{exchfig}}. Sodium with a non-linear isotherm (Theorem 4). (a) Share of the exchanger '
                'held by sodium in equilibrium with the conservative mixture, against the seawater fraction of '
                'the mixture, for the fresh water of the test and for a sodium-rich soft water; the circle marks '
                'the minimum with which hypothesis (E2) fails. (b) Deviation of sodium at the sample, over the '
                'seawater sodium of the sample, as the secant identity builds it up step by step along the four '
                r'histories of Table {{exchtab}}. (c) Deviation $\mathbf{d}=\mathbf{u}-\mathbf{c}$ in every cell '
                'after 400 years while seawater invades a fresh aquifer and (d) while fresh water flushes a salt '
                'aquifer, coupled model; the black line is the seawater fraction 0.5, the dashed box the slow '
                'zone and the solid box the screens. (e) The flushing continued: chloride of the wells and their '
                'sodium excess, both as shares of the seawater value; the dotted line marks the state of '
                'panel (d).'))

    # ------------------------------------------------------------------------------------------ 4.10
    add(('h2', '4.10. Flows that change, and a shore that moves'))
    Q, th, ef = RB['Q'], RB['theta'], RB['efold']
    add(('p', f"Theorem 5 was tested with the natural flows of {len(Q)} inflows between {min(Q):g} and "
              f"{max(Q):g} m²/d as the family. Their yearly factors lie between {f(min(th), 4)} and "
              f"{f(max(th), 4)}, that is, e-folding times of {f(min(ef), 0)} to {f(max(ef), 0)} years. The largest "
              f"row sum of a step matrix exceeds one by {sci(max(RB['rowMax'] - 1, 1e-16), 0)} at most. The "
              'iteration of each operator of [[bellman]] gave its eigenvalue within '
              f"{sci(max(RB['gapC'], RB['gapR']), 0)}: "
              rf"$\theta_{{\mathcal{{B}}}}={f(RB['thC'], 6)}$ after {int(RB['itC'])} iterations and "
              rf"$\theta_{{\mathcal{{H}}}}={f(RB['thR'], 6)}$ after {int(RB['itR'])}. Each equals the spectral "
              'radius of the matrix that the maximising flows select, as [[robeig]] states: the matrix of selected '
              f"columns has {f(RB['evC'], 6)} and takes {pc(RB['shareC'][0], 0)} of its columns from the slowest "
              f"flow and {pc(RB['shareC'][-1], 0)} from the fastest; the matrix of selected rows has "
              f"{f(RB['evR'], 6)}. The e-folding times of the envelopes, {f(RB['efC'], 0)} and {f(RB['efR'], 0)} "
              f"years, are about three times that of the slowest flow. The joint spectral radius lies between "
              f"{f(RB['jsrLow'], 6)}, which is the factor of the slowest flow and was not exceeded by any of "
              f"{int(RB['nPer'])} periodic alternations of two flows, and {f(RB['jsrHigh'], 6)}. The bound of "
              'part (c) is thus safe and, for this family, generous in the rate.'))
    ag = [int(a) for a in RB['ages']]
    rows = []
    for k, a in enumerate(ag):
        smax = max(RB['single'][k])
        rows.append([f'{a}', small(smax, 1), small(RB['random'][k], 1), small(RB['split'][k], 1),
                     small(RB['fwd'][k], 1), small(RB['back'][k], 1)])
    add(('p', f"Table {{{{robtab}}}} compares the caps. {int(RB['nR'])} random sequences of the flows, with "
              'blocks of 1 to 200 years, were run against them. No sequence exceeded the cap [[robcap]]; the '
              f"largest ratio is {f(RB['worstSplit'], 6)}, reached at age zero. The largest cap of a single flow "
              f"was exceeded, by up to {pc(RB['worstSingle'] - 1, 1)}: the caps of the members do not bound a "
              'flow that changes. The backward envelope alone is a poor bound at young ages. It adds, cell by '
              f"cell, the weights of different flows and rises to {f(RB['backMax'], 2)} at {int(RB['backArg'])} "
              'years. The forward envelope does better there, and the minimum over the split in [[robcap]] '
              'improves on both at old ages. The cap is not monotone in the age; its largest yearly increase is '
              f"{sci(RB['monoF'], 1)}. For the relic part of the truth, {f(RB['GR'], 4)}, the single flows give "
              f"age bounds of {int(min(RB['Tsingle']))} to {int(max(RB['Tsingle']))} years and the family "
              f"{int(RB['Trob'])} years (Fig. {{{{robfig}}}}a); the oldest random sequence that still supplies "
              f"this part is {int(RB['Trand'])} years old, and the true age is {par['age']:g} years."))
    add(('cap', 'Table {{robtab}}. Caps of the relic part of the sample of mid-2001 against the age of the relic '
                f"for a family of {len(Q)} natural flows (inflows {min(Q):g} to {max(Q):g} m²/d): largest cap of "
                f"a single flow, largest relic part among {int(RB['nR'])} random sequences of the flows, cap of "
                'the family [[robcap]], and the forward and backward envelopes alone.'))
    add(('table', ['Age (y)', 'Largest single flow', 'Random sequences', 'Family cap [[robcap]]',
                   'Forward envelope', 'Backward envelope'], rows, [1.6, 2.9, 2.9, 2.9, 2.9, 2.9], 9.5))
    AS = RB['agest']
    a0, a3 = AS[0], AS[-1]
    add(('p', 'Corollary 6 was tested for a shore that moved seaward at a constant speed $w_s$, so that the cell '
              r'at the distance $x_i$ has been free of the sea for $x_i/w_s$ years. For '
              f"$w_s={a0['w']:g}$ m/y the ages run from {int(a0['ageMin'])} to {int(a0['ageMax'])} years and the "
              f"bound [[agestruct]] is {f(a0['bound'], 3)}, against {f(a0['young'], 2)} for a relic of age zero "
              f"and {f(a0['uniform'], 3)} if every cell had the median age: the young cells near the shore "
              f"carry the bound. It rises to {f(AS[1]['bound'], 2)} at {AS[1]['w']:g} m/y and "
              f"{f(AS[2]['bound'], 2)} at {AS[2]['w']:g} m/y, and at {a3['w']:g} m/y it exceeds one and says "
              'nothing. Relics emplaced progressively behind the moving shore, under random sequences of the '
              f"flows, reached at most {pc(max(a['check'] for a in AS), 0)} of their bound "
              f"(Fig. {{{{robfig}}}}d)."))
    add(('img', 'robfig', 15.5))
    add(('cap', 'Fig. {{robfig}}. Survival under a flow that changes (Theorem 5). (a) Caps of the relic part of '
                'the sample against the age: single flows, the largest relic part among the random sequences, '
                'the cap of the family and its two envelopes; the horizontal line is the relic part of the '
                f"truth, and the vertical lines are the age bounds of the slowest flow ({int(max(RB['Tsingle']))} "
                f"years) and of the family ({int(RB['Trob'])} years). (b) E-folding times of the single flows, "
                'of any sequence of the '
                'flows (between the two bounds of the joint spectral radius) and of the backward and forward '
                'envelopes. (c) Flow that the backward operator selects in every cell at its eigenvector; boxes '
                'as in Fig. {{exchfig}}. (d) Bound of Corollary 6 against the speed of the shore, with the '
                'largest relic part found among progressive emplacements; above one the bound carries no information.'))

    # ------------------------------------------------------------------------------------------ 4.11
    add(('h2', '4.11. The certificates of Theorem 6 and Proposition 6'))
    IS, IL = RB['isl'], DC['isl']
    add(('p', 'Theorem 6 was first applied to the wells of the test section. For the truth and for the history '
              f"dominated by the relic, {int(RB['islSets'])} sets around the wells or around a point of the slow "
              'zone were tried, with the border record taken from the emplacement or from the onset of pumping. '
              f"The inequality [[island]] held in every case, with a margin of at least "
              f"{sci(abs(RB['islViol']), 0)}. No certificate was issued: $G-C_{{\\partial}}$ stayed between "
              f"{f(RB['islWorst'], 2)} and {f(RB['islBest'], 3)}. This is the correct answer. The wedge passes "
              'below and seaward of the wells, every set around them has border cells that carried more '
              'chloride than the sample, and the chloride record alone cannot tell whether the salt of the '
              'sample came through that border.'))
    rows = []
    for r in IL:
        c2 = r['certPoint2']
        rows.append([f"{int(r['age'])}", f(r['point'], 4), f(r['border'], 4),
                     f(r['certPoint'], 4) if r['certPoint'] > 0 else 'none',
                     f(r['border2'], 4) if r['age'] > DC['k0'] else MINUS,
                     (f(c2, 4) if c2 > 0 else 'none') if r['age'] > DC['k0'] else MINUS])
    r1, r3, r5 = IL[0], IL[2], IL[-1]
    assert r5['certPoint'] < 0 < r5['certPoint2']
    add(('p', 'The clay layer of Section 4.8 is the opposite case. Its cells have no sea source, and its border '
              'is the gravel around it. The pore water at the centre of the layer holds '
              f"{f(r1['point'], 3)} of seawater {int(r1['age'])} years after the emplacement, the gravel at the "
              f"border never carried more than {f(r1['border'], 3)}, and the certificate [[islandcert]] attributes "
              f"at least {f(r1['certPoint'], 3)} to salt that was in the layer from the start (Table "
              f"{{{{isltab}}}}); the true value is {f(r1['pointOld'], 3)}. After {int(r3['age'])} years the "
              f"centre holds {f(r3['point'], 3)} and the certified part is {f(r3['certPoint'], 3)}. After "
              f"{int(r5['age'])} years the centre has fallen to {f(r5['point'], 4)}, below the early maximum of "
              'the border, and the record since the emplacement certifies nothing. A record that starts '
              f"{int(DC['k0'])} years after the emplacement has a maximum of {f(r5['border2'], 4)} and certifies "
              f"{f(r5['certPoint2'], 4)}. With the record started at the emplacement the salt from outside "
              'is absent from the border, so the first inequality of [[island]] is trivial in this run; with '
              f"the record started {int(DC['k0'])} years later the border carries the salt that the layer has "
              f"released, and the inequality holds with a margin of {sci(abs(DC['viol2']), 0)}. A core through a clay layer, with "
              'the chloride record of the wells around it, thus proves old salt without a flow model, and the '
              'later the record of the border starts, the more it proves about the time since then.'))
    add(('cap', 'Table {{isltab}}. Certificate of Theorem 6 for the pore water at the centre of the clay layer of '
                'Section 4.8: seawater fraction of the pore water, largest chloride met on the border of the layer '
                f"since the emplacement and since {int(DC['k0'])} years after it, and the part certified as older "
                'than the start of the record.'))
    add(('table', ['Age (y)', 'Pore water at the centre', 'Border maximum since the emplacement',
                   'Certified', f"Border maximum since {int(DC['k0'])} y", 'Certified'], rows,
         [1.6, 2.8, 3.2, 2.2, 3.2, 2.2], 9.5))

    LAY, FAM, CE = TL['lay'], TL['fam'], TL['cert']
    assert max(TL['steadyViol'], TL['violOutside'], TL['violModern'], TL['violProduct'], TL['rowViol'], FAM['viol']) <= 0
    assert TL['supRes'] >= 0 and FAM['supRes'] >= 0 and TL['decSteady'] <= 1 + 1e-9 and TL['decModern'] < 1
    assert TL['wellsInside'] == 1 and abs(TL['zeta'][1] - 1 / (1 + TL['dx'] / TL['dL'])) < 1e-3
    add(('p', 'Proposition 6 was tested on the natural flow of the test section, with the set of the '
              f"{int(TL['nI'])} cells landward of the column at {int(TL['x0'])} m. Seaward of that column lies the "
              f"circulation of the wedge, where {int(TL['nOne'])} cells have the return ratio one. In the set the "
              f"ratios lie between {f(TL['zeta'][0], 3)} and {f(TL['zeta'][2], 3)}, with the median "
              f"{f(TL['zeta'][1], 4)}, which is $(1+\\Delta x/d_L)^{{-1}}$ for columns of {int(TL['dx'])} m and "
              f"the dispersion length of {f(TL['dL'], 0)} m. The two forms of [[retfrac]] agreed to "
              f"{sci_up(TL['hGap'])}, and the return fraction falls from {f(TL['hRange'][1], 3)} beside the "
              f"border to {pow10(TL['logHmin'])} at the inland boundary (Fig. {{{{tailfig}}}}a). The flushing of "
              f"a relic of {pc(par['amp'], 0)} seawater from the slow zone was then followed for {int(TL['nY'])} "
              'years. In every cell and every year the salt that had entered the set stayed below the bound '
              '[[held]] with the return fraction, and so did the modern label; the steady wedge reaches '
              f"{pc(TL['steadyTight'], 0)} of the bound, its border not being uniform. The product [[product]] "
              'of the running maxima satisfied [[compare]] in every row and bounded the return fraction in '
              f"every cell, which reaches {pc(TL['rowTight'], 0)} of it. Landward of {int(LAY['x'])} m the flow "
              f"is layered and the ratios of the {int(LAY['n'])} slices agree to "
              f"{pc(LAY['zeta'][1] / LAY['zeta'][0] - 1, 1)}: there the return fraction equals the closed form "
              f"of [[layered]] to within {pc(LAY['eq'], 1)}, down to {pow10(LAY['logLast'], 1)} in the last "
              f"slice. The grid holds salt farther than the continuum would: its tail falls by the factor $e$ "
              f"over {f(TL['lenDisc'], 0)} m, four times the dispersion length, because upwind advection on "
              f"columns of {int(TL['dx'])} m adds numerical dispersion; the bounds computed on such a grid are "
              'therefore on the safe side. For flows that change, one comparison vector was built from the '
              f"{len(FAM['Q'])} natural flows of Section 4.10. Over {int(FAM['nSeq'])} random sequences of "
              f"{int(FAM['nK'])} yearly steps the bound [[product]] held in every cell and every step, and the "
              f"closest approach was {pc(FAM['tight'], 0)} of it."))
    assert abs(TL['lenDisc'] / TL['dL'] - 4) < 0.3
    sl = TL['storeLeft']
    add(('p', f"The ledger [[ledger]] closed to {sci_up(TL['ledSteady'])} of the landward transfer for the cuts "
              f"of the steady state and to {sci_up(max(TL['ledModern'], TL['ledRelic'], TL['ledOutside']))} along "
              'the histories of the three labels. In the steady state the seaward transfer fell from each slice '
              r"to the next by at least the factor $\zeta^{\prime}_{k,j}$, with equality to "
              f"{sci_up(1 - TL['decLay'][0])} in the {int(TL['nLay'])} slices whose cells share one ratio, and "
              r"for the modern label the quotient $W^{-}_{k,j+1}/(\zeta^{\prime}_{k,j}W^{-}_{k,j})$ stayed below "
              f"{f(TL['decModern'], 4)} in every year, in agreement with [[decayw]]. The relic exceeded the "
              f"factor by up to {f(TL['decRelic'], 0)} times. Its profile along the flow is flat where that of "
              f"the wedge thins out (Fig. {{{{tailfig}}}}b), and its store landward of the cut fell to "
              f"{pc(sl[0], 0)}, {pc(sl[1], 0)} and {pc(sl[2], 0)} of the initial value after "
              f"{int(TL['ages'][0])}, {int(TL['ages'][1])} and {int(TL['ages'][2])} years: the flat profile is "
              'the mark of a store that is being emptied.'))
    c50, c100, c300 = CE[0], CE[1], CE[2]
    assert c50['wells']['cert6'] < 0 and c300['wells']['cert6h'] < 0 < c100['wells']['cert6h']
    rows = []
    for c in (c50, c100, c300):
        w, q = c['wells'], c['screen']
        rows.append([f"{int(c['age'])}", f(w['G'], 4), f(w['inside'], 4), 'none',
                     f(w['cert6h'], 4) if w['cert6h'] > 0 else 'none', f(q['G'], 4), f(q['inside'], 4), 'none',
                     f(q['cert6h'], 4) if q['cert6h'] > 0 else 'none'])
    add(('p', 'The certificate that Theorem 6 could not issue for the wells is now issued. Before the onset of '
              f"pumping the wells lie {int(c50['wells']['x'] - TL['x0'])} m landward of the cut, where the return "
              f"fraction of their sample is {f(c50['wells']['oh'], 3)}; a screen "
              f"{int(c50['screen']['x'] - TL['x0'])} m landward of it has {sci(c50['screen']['oh'], 0)}. While "
              f"the relic drained, the border carried up to {f(c50['wells']['border'], 2)} of seawater, more "
              'than any sample, so that Theorem 6 certifies nothing at any age (Table {{tailtab}}). With the '
              f"return fraction, {f(c50['wells']['cert6h'], 3)} of the {f(c50['wells']['G'], 3)} that the wells "
              f"hold after {int(c50['age'])} years is certified as salt that was landward of the cut at the "
              f"start, where the true part is {f(c50['wells']['inside'], 3)}, and {f(c100['wells']['cert6h'], 3)} "
              f"of {f(c100['wells']['G'], 3)} after {int(c100['age'])} years. After {int(c300['age'])} years "
              f"the sample has fallen to {f(c300['wells']['G'], 4)}, below the bound "
              f"{f(c300['wells']['oh'] * c300['wells']['border'], 4)}, and nothing is certified. For the screen "
              'farther inland the certificate equals the sample to the fourth decimal at the three ages '
              f"(Fig. {{{{tailfig}}}}c)."))
    assert all(abs(c['screen']['cert6h'] - c['screen']['G']) < 5e-5 for c in (c50, c100, c300))
    add(('cap', 'Table {{tailtab}}. Certificates for a relic that drains under the natural flow of the test '
                'section: seawater fraction of the sample, its part that was landward of the cut at the start, '
                'and the part certified by Theorem 6 and by Proposition 6 with the return fraction, for the '
                f"wells {int(c50['wells']['x'] - TL['x0'])} m and for a screen "
                f"{int(c50['screen']['x'] - TL['x0'])} m landward of the cut."))
    add(('table', ['Age (y)', 'Wells: sample', 'Part from the set', 'Theorem 6', 'Proposition 6',
                   'Screen: sample', 'Part from the set', 'Theorem 6', 'Proposition 6'], rows,
         [1.3, 1.9, 1.9, 1.7, 2.0, 1.9, 1.9, 1.7, 2.0], 9.0))
    add(('img', 'tailfig', 15.5))
    add(('cap', 'Fig. {{tailfig}}. Salt held against the flow (Proposition 6), natural flow of the test section. '
                '(a) Return fraction of the slices landward of the cut: exact values, the product of the running '
                'maxima of the return ratios, the closed form for layered flow on the grid, and its limit for a '
                'fine grid. (b) Seawater fraction of the slices, weighted by the water that each cell passes seaward, for the steady wedge and for the '
                'chloride with a draining relic at three ages; the dashed line marks the cut. (c) Sample of the '
                'wells, its part that was landward of the cut at the start, and the part certified with the '
                'return fraction; Theorem 6 certifies none.'))

    # ------------------------------------------------------------------------------------------ 4.12
    add(('h2', '4.12. Layers: the rise between two sections and the chloride that remains'))
    TW = DC['two']
    R1, R2 = TW['run']
    assert R1['name'] == 'relic in the layer only' and R2['name'] == 'section filled with relic'
    assert R1['nInc'] == 0 and R2['nInc'] == 0 and R1['store0'] == 0 and abs(R2['store0'] - 1) < 1e-9
    assert max(R1['worst0'], R2['worst0'], R1['worst1'], R2['worst1'], R1['relWorst'], R2['relWorst']) < 1
    assert min(R1['limMin'], R2['limMin'], R1['faceMin']) > 1 > R2['faceMin'] and R2['faceBelow'][0] == 1
    i1k = R2['after'].index(1000)
    add(('p', 'Corollary 5 was tested on the upper gravel layer of the section of Section 4.8, between two '
              f"sections {DC['dX']:.0f} m apart. The layer carries {f(TW['Q'], 2)} m²/d, and the flow replaces the "
              f"water of the stretch in {f(TW['tab'], 1)} years. The fluxes of the relic label through the two "
              'sections, the release of the face of the clay and the store of the stretch were read from the '
              f"rows of the transport operator. They close the balance of the stretch to {sci_up(max(R1['balance'], R2['balance']))}, "
              f"and dispersion carries at most {pc(TW['advDiff'], 1)} of the flux through a section. Two initial "
              'states were run: relic in the clay layer only, and relic in the whole section, gravel included, '
              'as after a marine stage. In both the rise between the sections grows first and then falls '
              f"without a single increase. In the first run it reaches {f(R1['riseMax'], 4)} of seawater after "
              f"{int(R1['t1'])} years; in the second it reaches {f(R2['riseMax'], 2)} after {int(R2['t1'])} years, when "
              f"the water of the stretch still holds {f(R2['c1'], 2)} of seawater on average. Counted from the "
              'emplacement, the relic gained between the sections reaches at most '
              f"{pc(R1['worst0'], 0)} and {pc(R2['worst0'], 0)} of the right side of [[between]]; counted from "
              f"the largest rise, {pc(R1['worst1'], 0)} and {pc(R2['worst1'], 0)}. The release of the face alone "
              f"stays below {pc(max(R1['relWorst'], R2['relWorst']), 0)} of the half-space amount with the clock "
              'started late, as the proof requires.'))
    add(('p', 'The solved form [[gradient]], read with the present rise and with the store at the largest rise, '
              'gives a flow limit that is never below the true flow: the smallest ratio is '
              f"{f(R1['limMin'], 2)} in the first run and {f(R2['limMin'], 2)} in the second (Fig. "
              '{{layerfig}}a). The stored term is not a refinement. Without it the limit of the second run lies '
              f"below the true flow from year {int(R2['faceBelow'][0])} to year {int(R2['faceBelow'][1])} after the "
              f"largest rise, and falls to {f(R2['faceMin'], 2)} of it: while the stretch drains the relic that it "
              'held, the rise between two sections measures that store and not the release of the clay. In this '
              f"run the store is gone after {f(R2['faceBelow'][1] / TW['tab'], 1)} transit times, and from then on "
              'the release term alone would have sufficed. Nothing in the hypotheses guarantees so quick a '
              'drainage, and the corollary does not assume it. The price is a weaker limit, '
              f"{f(R2['limAt'][i1k], 1)} times the true flow after 1000 years against {f(R2['faceAt'][i1k], 1)} "
              'for the release term.'))
    RS, PB = DC['res'], DC['pub']
    k1, k2, k37 = RS['t'].index(1), RS['t'].index(2), RS['t'].index(3.7)
    add(('p', 'The residual signature [[residual]] was tested on a layer of '
              f"{DC['bL']:g} m solved in one dimension for both isotopes with "
              rf"$\varepsilon={AQ['eps']:g}$. At $t=\tau$ the chloride left at the centre is "
              f"{f(RS['Cmax'][k1], 3)} of $C_0$ and its $\\delta^{{37}}\\mathrm{{Cl}}$ is "
              f"+{f(RS['dCentre'][k1], 2)} per mil, against +{f(RS['closed'][k1], 2)} from [[residual]]; at "
              rf"$t=2\tau$ the two are +{f(RS['dCentre'][k2], 3)} and +{f(RS['closed'][k2], 3)}, and from there "
              f"on they differ by less than {sci_up(RS['errLate'])} per mil (Fig. {{{{layerfig}}}}b). The "
              'chloride that is leaving is lighter than the chloride that stays, by 2 per mil at late times, as '
              '[[delta]] states. The relation contains neither the thickness of the layer, nor its diffusion '
              'coefficient, nor the time. The ratio of the remaining to the initial concentration fixes the '
              'isotope ratio of the remaining chloride.'))
    lo, hi = PB['alphaObs']
    loA, hiA = PB['alphaObsAll']
    add(('p', 'A published profile allows a test outside the model. In the argillite of Tournemire, a marine '
              'clay rock that has been exchanging chloride with the aquifers above and below it, the largest '
              f"remaining chloride is {PB['Cmax'][1]:g} ± 0.1 g/L against {PB['C0']:g} g/L of the connate "
              rf"seawater, and $\delta^{{37}}\mathrm{{Cl}}$ rises from the borders to +{PB['obs'][0]:g} to "
              f"+{PB['obs'][1]:g} per mil at the centre of a symmetric profile {cite('legal2013')}. The "
              rf"concentration ratio corresponds to $t/\tau={f(PB['x'][1], 1)}$. With this ratio alone, "
              f"[[residual]] returns +{f(PB['delta'][0][1], 1)} per mil for a ratio of the diffusion "
              f"coefficients of {PB['alpha'][0]:g} and +{f(PB['delta'][-1][1], 1)} per mil for "
              f"{PB['alpha'][-1]:g}, the two ends of the range of values fitted to field profiles and measured in the "
              f"laboratory {cite('desaulniers1986', 'eggenkamp1994', 'groen2000', 'eggenkamp2009')}; the observed "
              f"values require a ratio between "
              f"{f(lo, 4)} and {f(hi, 4)} ({f(loA, 4)} to {f(hiA, 4)} over the uncertainty of the concentration), "
              'well inside that range (Fig. {{layerfig}}c). No thickness, age or diffusion coefficient of the '
              'rock entered the calculation. The check is one of consistency: it shows that the relation has '
              'the right size where it can be compared with measurements, not that the fractionation factor of '
              'that rock is known.'))
    add(('img', 'layerfig', 15.5))
    add(('cap', 'Fig. {{layerfig}}. Layers of low permeability. (a) Corollary 5 on the gravel above the layer: '
                'flow limit of [[gradient]] over the true flow against the time since the largest rise between '
                'the two sections, for a relic in the layer only and for a section filled with relic. The third '
                'line omits the stored term; in the grey field a limit contradicts the true flow. '
                '(b) Isotope signature of the chloride left at the centre of a layer and of the '
                'chloride being released, against the time over the time constant of the layer: numerical '
                'solution (lines) and the closed forms [[residual]] and [[delta]] (symbols). (c) The relation '
                '[[residual]] for five ratios of the diffusion coefficients against the remaining share of the '
                'initial concentration; the box is the range reported for the Tournemire argillite.'))

    # ------------------------------------------------------------------------------------------ 4.13
    add(('h2', '4.13. Which measurements decide'))
    MC, GP, PN, SG, DE = DC['mc'], DC['grp'], DC['pan'], DC['sgn'], DC['dec']
    assert MC['out'] == 0 and MC['empty'] == 0 and GP['missAbove'] == 0 and PN['rnd'] == 0
    sizes = [int(x) for x in PN['sizes']]
    add(('p', 'Theorem 7 was tested in three steps. First, '
              f"{int(MC['n'])} random cases were drawn, each with two to five origins, one to four markers, "
              'signature intervals and a true composition, and the readings were perturbed within their errors. '
              'The polytope [[polytope]] was never empty, and the true share of every group of origins lay '
              f"between the two linear programmes in every case, the smallest margin being {sci(MC['margin'], 0)}; "
              f"the median width of the interval was {f(MC['widthMedian'], 2)}. Second, for two groups and one "
              f"marker the closed form [[twogroups]] agreed with the linear programme to {sci_up(GP['err'])} in "
              f"{int(GP['n'])} cases. All {int(GP['nAbove'])} shares above the threshold [[precision]] were "
              f"detected, and {int(GP['zeroBelow'])} of the {int(GP['nBelow'])} shares below it were not: the "
              'threshold is sufficient, and below it detection depends on where the signatures happen to lie in '
              'their intervals. Third, the smallest deciding panel was sought by enumeration in '
              f"{int(PN['n'])} random tables of three to six origins and three to eight markers. "
              f"{int(PN['none'])} tables had no deciding panel, and the others needed one, two or three markers "
              f"in {sizes[0]}, {sizes[1]} and {sizes[2]} cases; the greedy rule found a panel of the smallest "
              f"size in {int(PN['greedySame'])} of {int(PN['agree'])}. With the smallest panel no wrong origin "
              f"was admitted in {int(PN['rndTot'])} readings, and with one marker fewer two origins were "
              f"admitted in all {int(PN['advTot'])} readings built for the purpose."))
    s1, s2, s3 = SG
    rr = s1['rhoR']
    d1, d2, d3, d12 = DE[0], DE[1], DE[2], DE[3]
    add(('p', 'The sample of the truth was then read as a field sample would be. The labels of Proposition 1 '
              'give each marker a signature for the relic part and one for the modern part, and the deviation of '
              f"the sample is their mixture with the relic share {f(rr, 4)}: for the retarded marker "
              f"{sgn(s1['y'], 3)} $=$ {f(rr, 4)} × ({sgn(s1['aR'], 3)}) + {f(1 - rr, 4)} × ({sgn(s1['aM'], 3)}), "
              f"and likewise for the marker with a loss, to {sci_up(max(x['gap'] for x in SG))}. If the "
              f"signatures are known only to within {pc(DC['wid'], 0)} and the readings to 2%, the relic share is "
              f"confined to [{f(d1['lo'], 2)}, {f(d1['hi'], 2)}] by the retarded marker, to "
              f"[{f(d2['lo'], 2)}, {f(d2['hi'], 2)}] by the loss and to [{f(d3['lo'], 2)}, {f(d3['hi'], 2)}] by "
              f"the isotope; the first two together give [{f(d12['lo'], 2)}, {f(d12['hi'], 2)}], and the isotope "
              f"adds nothing (Fig. {{{{decfig}}}}). The true share, {f(rr, 2)}, lies in every interval. The "
              'example shows the use of the theorem in planning: the interval that a measurement would leave '
              'can be computed before the measurement is paid for.'))
    add(('img', 'decfig', 15.5))
    add(('cap', 'Fig. {{decfig}}. What a panel of markers decides (Theorem 7). (a) Interval of the relic share of '
                'the sample of the truth left by each marker and by panels of markers, for signatures known to '
                f"within {pc(DC['wid'], 0)}; the vertical line is the true share. (b) Smallest share of a group "
                'that one marker detects [[precision]], against the reading error divided by the contrast '
                'between the two groups, for three spreads of the signatures of the other group over the same '
                'contrast; a share above one is never detected. (c) Number of markers in the smallest deciding '
                f"panel in {int(PN['n'])} random tables of origins and markers; in the last column no panel "
                'decides.'))

    # ------------------------------------------------------------------------------------------ summary (article)
    add(('dest', 'M'))
    T, st, SV, FG, KN, V, SL = R['truth'], R['structure'], R['surv'], R['forget'], R['knap'], R['vd'], AQ['slab']
    mkd = {(m['hyp'], m['marker']): m for m in R['markers']}
    hn = [h['name'] for h in R['hyp']]
    ret3 = [mkd[(h, 'retarded')] for h in hn]
    errRL = max(mkd[(h, k)]['err'] for h in hn for k in ('retarded', 'loss'))
    errI = max(mkd[(h, 'isotope')]['err'] for h in hn)
    conMax = max(abs(mkd[(h, 'conservative')]['direct']) for h in hn)
    kn100 = {int(k['age']): k for k in KN}[100]
    lpErr = max(abs(R['lp'][0] - kn100['lo']), abs(R['lp'][1] - kn100['hi']))
    errV = [v['errRelic'] for v in V]
    AS = RB['agest']
    assert FG['viol'] == 0 and SV['Tstar'][1] >= par['age'] and RB['islViol'] < 0 and RB['worstSplit'] < 1 + 1e-9
    assert min(R1['limMin'], R2['limMin']) > 1 and MC['out'] == 0 and max(a['check'] for a in AS) < 1
    assert max(abs(x['lin'] / x['nl'] - 1) for x in AQ['vd']) < 0.01 and max(abs(e) for e in [v['errRelic'] for v in V][:-1]) < 0.05
    rows = [
        ['Lemma 1', 'Properties (A1) to (A3) and the step matrices, natural and pumped flow',
         f"deviations at most {sci(max(max(x['rowErr'], x['colErr']) for x in st), 0)} m²/d", 'Table {{structure}}'],
        ['Proposition 1', 'Relic and modern labels against the chloride of the coupled model',
         f"sum agrees to {sci(T['gap'], 0)}; relic share {pc(T['share'], 0)}", 'Section 4.2'],
        ['Theorem 1, Corollaries 3 and 4', 'Identity [[contrastadj]] against direct marches of a retarded '
         'marker, a lost marker and the chlorine isotope, three histories',
         f"relative difference at most {sci(errRL, 0)}, and {sci(errI, 0)} for the isotope; adjoint weights "
         'positive', 'Section 4.3'],
        ['Corollary 1', 'Conservative marker of marine signature, three histories',
         f"deviation below {sci(conMax, 0)} of chloride", 'Section 4.3'],
        ['Corollary 2', 'Sign of the retarded marker, beyond the premises',
         f"deficit {pc(-ret3[0]['rel'], 0)} with seawater only, excess {pc(ret3[2]['rel'], 0)} with relic only, "
         'signs in every cell as stated', 'Section 4.3'],
        ['Theorem 2', r'Decay of the $\boldsymbol{\psi}$-weighted mass; age bound of the relic part of the truth',
         f"agreement to {sci(SV['errGeo'], 0)}; bound {SV['Tstar'][1]:.0f} y for a true age of "
         f"{par['age']:.0f} y", 'Section 4.4'],
        ['Theorem 3', f"Ratio of the relic parts of two samples, {FG['nR']:.0f} random relics at four ages",
         'none outside its interval; ends never move outward', 'Section 4.5'],
        ['Proposition 2', 'Sharp interval of the relic part of the later sample, against a linear programme',
         f"same ends to {sci(lpErr, 0)}; truth inside; nested in the age", 'Section 4.5'],
        ['Proposition 3', 'Release of a layer of low permeability, alone and in the section',
         f"series to {sci(SL['errSeries'], 0)}; random profiles at most {pc(SL['maxRand'], 0)} of the "
         f"half-space flux; bound [[mass]] held every year", 'Section 4.8'],
        ['Proposition 4', f"Coupled model against the frozen flow, relic strengths {V[0]['amp']:g} to "
         f"{V[-1]['amp']:g}", f"error of the relic part from {pc(errV[0])} to +{pc(errV[-1])}, growing with the "
         'strength', 'Section 4.7'],
        ['Theorem 4, Proposition 5', 'Secant identity against the Newton march, four histories; hypotheses of '
         'the isotherm', f"agreement to {sci_up(errmax)}; smallest slope of $q$ in $u$ {sci(hy['minQu'], 1)}",
         'Section 4.9'],
        ['Theorem 5', f"{int(RB['nR'])} random sequences of {len(Q)} natural flows against the cap [[robcap]]",
         'none exceeded it beyond round-off; caps of single flows exceeded', 'Section 4.10'],
        ['Corollary 6', 'Relics emplaced behind a shore that moved, random sequences of the flows',
         f"at most {pc(max(a['check'] for a in AS), 0)} of the bound", 'Section 4.10'],
        ['Theorem 6', f"{int(RB['islSets'])} sets around the wells and the slow zone",
         f"inequality [[island]] held, margin at least {sci(abs(RB['islViol']), 0)}", 'Section 4.11'],
        ['Proposition 6', 'Return fraction, product bound and ledger of a cut, steady and changing flows',
         f"two forms agree to {sci_up(TL['hGap'])}; bound held in {int(FAM['nSeq'])} random sequences, closest "
         f"{pc(FAM['tight'], 0)}; ledger closed to {sci_up(TL['ledSteady'])}", 'Section 4.11'],
        ['Corollary 5', 'Rise between two sections of a gravel layer over clay, two initial states',
         f"flow limit at least {f(min(R1['limMin'], R2['limMin']), 2)} times the true flow", 'Section 4.12'],
        ['Theorem 7', f"{int(MC['n'])} random cases of origins and markers; closed form [[twogroups]]; "
         'smallest deciding panels', f"true share inside every interval, margin at least {sci(MC['margin'], 0)}; "
         f"closed form to {sci_up(GP['err'])}", 'Section 4.13'],
    ]
    add(('p', 'Table {{vsum}} lists, for every statement, what was computed and how close the result came to '
              'the statement. Identities hold to round-off, and no bound was violated in any run. Two results '
              'set the limits of the theory. The frozen flow gives the relic part of the coupled model with an '
              f"error of a few per cent for weak relics, {pc(errV[-1], 0)} for a relic of the strength of seawater "
              'in the mobile part, and below 1% for relics in layers of low permeability; a difference of two '
              'runs, with and without the relic, is not the relic part. And the caps of single flows do not bound '
              'a flow that changes, which the cap of the family does.'))
    add(('cap', 'Table {{vsum}}. Synthetic verification of the statements of Section 3: what was computed, the '
                'result, and the section of the Supplementary Material that gives the check in full.'))
    add(('table', ['Statement', 'Computation', 'Result', 'In full'], rows, [2.6, 5.8, 5.9, 2.3], 9))
    return B
