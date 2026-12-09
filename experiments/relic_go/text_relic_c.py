"""RELIC-GO article, part C: synthetic verification (Section 4). Every number comes from res/relic_go.json."""
from math import erf, exp, sqrt
from relic_common import cite, cite_t, f, g, pc, sci, small, years, pow10, rng


def part(R, s):
    B = []
    add = B.append
    cfg, par = R['cfg'], R['par']
    T, H, MK, SV, FG, KN, FM, AQ = R['truth'], R['hyp'], R['markers'], R['surv'], R['forget'], R['knap'], R['family'], R['aq']
    mk = {(m['hyp'], m['marker']): m for m in MK}
    hn = [h['name'] for h in H]                       # seawater only, truth (mixed), relic dominated
    col = ['Seawater only', 'Relic and seawater (truth)', 'Relic only']

    add(('h', '4. Synthetic verification'))
    add(('p', 'The statements of Section 3 are checked on a synthetic section whose history is known. The checks are '
              'of two kinds. Identities are compared with direct computations and must agree to round-off. Bounds are '
              'compared with the quantities that they bound, and the statements that hold for the frozen flow are '
              'compared with the coupled model. The test section is a confined coastal aquifer in vertical section, '
              f"{cfg['L'] / 1000:.0f} km long and {cfg['D']:.0f} m thick, with a slow zone in its lower half and a "
              f"line of wells pumped from {cfg['onset']:.0f}; in the history that we call the truth, the slow zone "
              f"held relic water {par['age']:.0f} years before the onset of pumping. All computations use the MATLAB "
              'code of the repository ' + cite('code') + ', run under GNU Octave. Table {{vsum}} collects the '
              'results; Section <<verif>> of the Supplementary Material describes the test section and gives each '
              'check with its tables and figures.'))

    # ------------------------------------------------------------------------------------------ 4.1
    add(('dest', 'S'))
    add(('h', '#. Synthetic verification in full <<verif>>'))
    add(('p', 'This section gives the checks that Table {{vsum}} of the article summarises. Two statements are not '
              'run on their own. The relic meter [[meter]] '
              'is the identity [[cons]] read for the sample: with a relic signature of its own, the deviation of a '
              'conservative marker obeys the recursion of the relic label, which Section 4.2 checks. Parts (a) and '
              '(b) of Corollary 2 are tested beyond their premises, because no history of the section is strictly '
              'monotone (Section 4.3). Sections 4.2 to 4.8 test the statements on labels, markers, the survival cap, '
              'forgetting, identified sets, the strength of the relic and layers of low permeability, and Sections '
              '4.9 to 4.13 those on exchange, flows that change, certificates, layers between two sections and the '
              'choice of measurements. A few parts are not '
              'reached by any run and rest on their proofs: the uniqueness and the monotone dependence of '
              'Theorem 4(a), the fading of Theorem 4(e) under its exact hypotheses, Proposition 5(c), the rate '
              '[[robdecay]], the converse statements of Theorem 7, namely that every point of [[polytope]] is '
              'attained and that [[precision]] is necessary, and Corollary 6 for salt older than the least age '
              'of its cell.'))
    add(('h2', '4.1. Test section, code and structure of the operators'))
    sch = cfg['sched']
    add(('p', f"The test section is a confined coastal aquifer in vertical section, {cfg['L'] / 1000:.0f} km long and "
              f"{cfg['D']:.0f} m thick, with {R['N']} cells of {cfg['dx']:.0f} m by {cfg['dz']:.0f} m. The hydraulic "
              f"conductivity is {cfg['K']:.0f} m/d, with a slow zone of {cfg['Klow']:.0f} m/d between "
              f"{cfg['low'][0] / 1000:.0f} and {cfg['low'][1] / 1000:.0f} km from the shore in the lower half of the "
              f"aquifer. The vertical conductivity is {cfg['aniso']:g} of the horizontal one, the porosity is "
              f"{cfg['phi']:g}, the relative density difference between seawater and fresh water is {cfg['eps']:g}, "
              f"the molecular diffusion coefficient is {sci(cfg['Dm'], 0)} m²/d ({sci(cfg['Dm'] / 86400, 1)} m²/s) "
              f"and the dispersivities are {cfg['aL']:.0f} m and {cfg['aT']:.0f} m. Fresh water enters at the "
              f"landward end at {par['Q']:g} m²/d, that is, {par['Q']:g} m³/d per metre of shoreline, with "
              f"{cfg['Clf']:.0f} mg/L of chloride; the seaward end is open to the sea, which has {cfg['Cls']:.0f} "
              'mg/L. A line of wells between '
              f"{cfg['well'][0] / 1000:g} and {cfg['well'][1] / 1000:g} km from the shore, screened from "
              f"{cfg['well'][2]:.0f} to {cfg['well'][3]:.0f} m depth, pumps {sch[0][1]:g} m²/d from {sch[0][0]:.0f}, "
              f"{sch[1][1]:g} from {sch[1][0]:.0f}, {sch[2][1]:g} from {sch[2][0]:.0f} and {sch[3][1]:g} from "
              f"{sch[3][0]:.0f}. The steps are quarters of a year. The sample is the pumped water of mid-2001, and "
              'the pumped water of mid-2026 serves as a later sample. In the history that we call the truth, the '
              f"slow zone held relic water {par['age']:.0f} years before {cfg['onset']:.0f}: the relic field is "
              r'$\mathbf{e}=a(\mathbf{1}-\mathbf{c}_{\infty})$ in the slow zone, with the strength ' +
              f"$a={par['amp']:g}$, and zero elsewhere. The coupled model flushes it under the natural flow in yearly "
              'steps and then runs the pumping history.'))
    st = R['structure']
    add(('p', 'All computations use the MATLAB code of the repository ' + cite('code') + ', run under GNU Octave. '
              'The coupled flow and transport are solved by fully implicit steps with the method of Newton, and the '
              'operators of Section 2 are assembled at the fluxes of each solved step.'))
    add(('p', 'Table {{structure}} confirms '
              'the properties (A1) to (A3) and the statements of Lemma 1 for the natural flow and for the pumped flow '
              'at the time of the sample. The differences are at the level of round-off. The last row shows the role '
              r'of the flow in Lemma 1(d): the vector $\mathbf{1}-\mathbf{c}_{\infty}$ is not increased by the step of '
              r'the flow whose steady state is $\mathbf{c}_{\infty}$, and it is increased by the step of the pumped '
              'flow.'))
    add(('cap', 'Table {{structure}}. Structure of the operators in the synthetic section: largest deviations from '
                'the properties (A1) to (A3) and from Lemma 1.'))
    add(('table', ['Property', 'Natural flow, step of one year', 'Pumped flow of mid-2001, step of one quarter'], [
        [r'(A1) largest off-diagonal entry of $\mathbf{T}$', small(st[0]['maxOff']), small(st[1]['maxOff'])],
        [r'(A2) row sums of $\mathbf{T}$ against the boundary inflow (m²/d)', sci(st[0]['rowErr']), sci(st[1]['rowErr'])],
        [r'(A3) column sums of $\mathbf{T}$ against the boundary outflow (m²/d)', sci(st[0]['colErr']), sci(st[1]['colErr'])],
        [r'Lemma 1(b): smallest entry of $\mathbf{M}$', pow10(st[0]['logMinM']), pow10(st[1]['logMinM'])],
        [r'Lemma 1(b): largest row sum of $\mathbf{M}$, minus one', sci(st[0]['maxRowM'] - 1), sci(st[1]['maxRowM'] - 1)],
        [r'Lemma 1(b): largest entry of $\mathbf{s}^{\top}\mathbf{M}$ over $\mathbf{s}^{\top}$, minus one',
         sci(st[0]['maxMass'] - 1), sci(st[1]['maxMass'] - 1)],
        [r'Lemma 1(d): largest entry of $\mathbf{M}(\mathbf{1}-\mathbf{c}_{\infty})-(\mathbf{1}-\mathbf{c}_{\infty})$',
         sci(st[0]['inv']), f(st[1]['inv'], 4)],
    ], [8.0, 4.0, 4.0], 9.5))

    # ------------------------------------------------------------------------------------------ 4.2
    add(('h2', '4.2. Labels, and three histories with the same chloride'))
    add(('p', f"In the truth the pumped water of mid-2001 has the seawater fraction $G={f(T['G'], 4)}$, which is "
              f"{T['Cl']:.0f} mg/L of chloride. The labels of Proposition 1 split it into a relic part of "
              f"{f(T['relic'], 4)} and a modern part of {f(T['wedge'] + T['new'], 4)}: the relic share is "
              f"{pc(T['share'])} (Fig. {{{{labels}}}}). The two labels add up to the chloride of the coupled model to "
              f"{sci(T['gap'])}, and the chloride satisfies its linear step [[step]] to {sci(T['linres'])}. Of the "
              f"relic mass that was emplaced, {pc(T['massLeft'])} is still in the section in mid-2001."))
    add(('img', 'labels', 15.5))
    add(('cap', 'Fig. {{labels}}. Labels of the truth in the synthetic section. (a) The relic when it was emplaced, '
                f"{par['age']:.0f} years before the onset of pumping in {cfg['onset']:.0f}. (b) What is left of the "
                r'relic in mid-2001 (label $\mathbf{r}$). (c) Modern seawater in mid-2001 (label $\mathbf{m}$): the '
                'natural wedge and the seawater drawn in since the onset of pumping. Dashed box: slow zone; red box: '
                'screens of the wells. The colour classes are logarithmic.'))
    add(('p', 'The same chloride value is obtained from two other histories (Table {{histories}}). Without any '
              f"relic, a freshwater inflow of {f(H[0]['Q'], 3)} m²/d, {pc(1 - H[0]['Q'] / H[1]['Q'], 0)} less than in "
              'the truth, lets pumping alone bring the same value to the wells. With an inflow of '
              f"{H[2]['Q']:g} m²/d, at which pumping brings no seawater to the wells, a relic of strength "
              f"$a={f(H[2]['amp'], 2)}$ emplaced {H[2]['age']:.0f} years before {cfg['onset']:.0f} gives the same value "
              'with a relic share of one. One chloride value cannot identify the origin. This is the non-uniqueness '
              'that the theory is built to quantify.'))

    # ------------------------------------------------------------------------------------------ 4.3
    add(('h2', '4.3. Markers along the three histories'))
    ret = [mk[(h, 'retarded')] for h in hn]
    los = [mk[(h, 'loss')] for h in hn]
    iso = [mk[(h, 'isotope')] for h in hn]
    con = [mk[(h, 'conservative')] for h in hn]
    errRL = max(m['err'] for m in ret + los)
    errI = max(m['err'] for m in iso)
    add(('p', 'Four markers were carried along the three histories, each by a direct march of its own equation and '
              'by the identity [[contrastadj]]: a conservative marker with the marine signature, a retarded marker '
              f"with $R={par['Rf'][0]:g}$ in the aquifer and $R={par['Rf'][1]:g}$ in the slow zone, a marker lost in "
              f"the slow zone with a half-life of {par['halfLoss']:.0f} years, and the heavy chlorine isotope with "
              rf"$\varepsilon={par['eps37']:g}$. All markers start in equilibrium with the initial water. Table "
              '{{histories}} gives the deviations from chloride in the sample, divided by the sampled chloride. The '
              f"identity reproduces the direct march to a relative difference of at most {sci(errRL)} for the "
              f"retarded and the lost marker, and to {sci(errI, 0)} for the isotope, whose deviation is itself of the "
              f"order of {sci(max(abs(m['direct']) for m in iso), 0)}. The adjoint weights are positive in every "
              'case.'))
    add(('p', f"The conservative marker deviates by less than {sci(max(abs(m['direct']) for m in con), 0)} in the "
              'sample of all three histories. It is blind, as Corollary 1 states. The retarded marker separates the '
              f"histories (Fig. {{{{markers}}}}). With seawater only it shows a deficit of {pc(-ret[0]['rel'])} of "
              f"its marine proportion, and with the relic only an excess of {pc(ret[2]['rel'])}. In the truth it "
              f"shows an excess of {pc(ret[1]['rel'])}, which is the sum of "
              f"+{pc(ret[1]['ageing'] / T['G'])} from the three centuries of flushing before {cfg['onset']:.0f} and "
              f"{pc(ret[1]['pumping'] / T['G'])} from the pumping period. This is what the corollary adds to the "
              f"rule of thumb: a sample whose chloride is {pc(1 - T['share'], 0)} modern seawater has a sodium "
              'excess. An excess shows that the weighted history of chloride contains a decline. It does not show '
              'that modern seawater is absent.'))
    add(('p', 'Neither pure history is strictly monotone, so the two sign statements of Corollary 2 are tested as '
              f"sufficient conditions. With seawater only, chloride fell in some cells at some steps (changes per "
              f"step between {f(H[0]['incMin'], 4)} and +{f(H[0]['incMax'], 4)}), and the marker still shows a deficit "
              f"in every cell (deviations between {f(ret[0]['dmin'], 2)} and {sci(ret[0]['dmax'], 0)}). When the relic "
              'of the truth is flushed by the natural flow without any pumping, chloride rises for a time in the '
              f"cells that the relic passes (largest rise per step {f(R['fresh']['incMax'], 3)}), and after "
              f"{par['age']:.0f} years the marker shows an excess in every cell (between 0 and "
              f"{f(R['fresh']['dmax'], 2)}). The marker lost in the slow zone has deficits of "
              f"{pc(-los[0]['rel'])}, {pc(-los[1]['rel'])} and {pc(-los[2]['rel'])}; the deficit is largest in the "
              'truth, whose relic spent three centuries in the zone of loss. The isotope deviates by '
              f"{f(1000 * iso[0]['rel'], 3)}, +{f(1000 * iso[1]['rel'], 3)} and {f(1000 * iso[2]['rel'], 3)} per mil. "
              'In all three histories the chloride reaches the wells by advection and dispersion, and the signal is '
              'far below the reproducibility of the measurement, which is of the order of 0.1 per mil ' +
              cite('godon2004') + '. A relic that sits in permeable sediment is invisible to the chlorine '
              'isotopes.'))
    add(('cap', 'Table {{histories}}. Three histories that give the same chloride in the pumped water of mid-2001, '
                'and their markers. Marker deviations are relative to the sampled chloride.'))
    rows = [
        ['Freshwater inflow (m²/d)'] + [f(h['Q'], 3) for h in H],
        [f"Relic in the slow zone: strength $a$; years before {cfg['onset']:.0f}",
         'none', f"{f(H[1]['amp'], 2)}; {H[1]['age']:.0f}", f"{f(H[2]['amp'], 2)}; {H[2]['age']:.0f}"],
        ['Sampled seawater fraction $G$'] + [f(h['G'], 4) for h in H],
        ['Relic part $G_R$'] + [f(h['relic'], 4) for h in H],
        ['Modern part $G_M$'] + [f(h['wedge'] + h['new'], 4) for h in H],
        [r'Relic share $\rho_R$'] + [f(h['relic'] / h['G'], 3) for h in H],
        ['Conservative marker, marine signature'] + ['0' for _ in H],
        [f"Retarded marker ($R={par['Rf'][0]:g}$; ${par['Rf'][1]:g}$ in the slow zone)"] +
        [('+' if m['rel'] > 0 else '') + f(m['rel'], 3) for m in ret],
        [f"   part from the time before {cfg['onset']:.0f}"] +
        [('+' if m['ageing'] > 0 else '') + f(m['ageing'] / h['G'], 3) for m, h in zip(ret, H)],
        [f"   part from the time since {cfg['onset']:.0f}"] +
        [('+' if m['pumping'] > 0 else '') + f(m['pumping'] / h['G'], 3) for m, h in zip(ret, H)],
        [f"Marker lost in the slow zone (half-life {par['halfLoss']:.0f} y)"] + [f(m['rel'], 3) for m in los],
        [r'$\delta^{37}\mathrm{Cl}$ (per mil), $\varepsilon=' + f"{par['eps37']:g}$"] +
        [('+' if m['rel'] > 0 else '') + f(1000 * m['rel'], 3) for m in iso],
    ]
    add(('table', ['Quantity'] + col, rows, [7.0, 2.8, 3.4, 2.8], 9.5))
    add(('img', 'markers', 15.5))
    add(('cap', 'Fig. {{markers}}. Markers along three histories that give the same chloride in the sample. (a) '
                'Running sum over the steps of the terms of identity [[sign]] for the retarded marker, divided by the '
                'sampled chloride; the dotted line marks the onset of pumping. (b) Final deviation over chloride of '
                'the retarded marker and of the marker lost in the slow zone.'))

    # ------------------------------------------------------------------------------------------ 4.4
    add(('h2', '4.4. Survival cap'))
    ages = [int(a) for a in SV['ages']]
    cap = SV['cap']
    ia = {a: i for i, a in enumerate(ages)}
    ef = SV['efolds']
    add(('p', f"The slowest flushing mode of the natural flow has the e-folding time {f(SV['efold'], 1)} y, which is "
              rf"the factor $\theta={f(SV['theta'], 5)}$ per year; the next modes have {f(ef[1], 1)}, {f(ef[2], 1)} "
              f"and {f(ef[3], 1)} y. Of the salt of the slowest shape $\\boldsymbol{{\\xi}}$, {pc(SV['phiSlow'], 0)} "
              r'lies in the slow zone. The relic mass weighted by $\boldsymbol{\psi}$ follows $\theta^m$ to '
              f"{sci(SV['errGeo'])} over 50 years, as [[perron]] states, and the cap of the envelope "
              r'$\bar{\mathbf{e}}=\mathbf{1}-\mathbf{c}_{\infty}$ does not increase from any year to the next.'))
    v300 = [x for x in SV['vd'] if x['amp'] == 1 and x['age'] == 300][0]
    add(('p', 'Table {{caps}} and Fig. {{survival}}a give the caps for a relic anywhere in the section and for a '
              f"relic in the slow zone. A relic that is 300 years old in {cfg['onset']:.0f} supplies at most "
              f"{f(cap[ia[300]][1][0], 3)} to the sample of mid-2001 if it may sit anywhere, and at most "
              f"{f(cap[ia[300]][1][1], 3)} if it sits in the slow zone. The relic part of the truth, "
              f"{f(SV['GR'], 4)}, cannot come from a relic older than {SV['Tstar'][0]:.0f} y anywhere, or "
              f"{SV['Tstar'][1]:.0f} y in the slow zone; its true age is {par['age']:.0f} y. The closed form of "
              f"[[age]] gives {SV['Tclosed'][0]:.0f} y and {SV['Tclosed'][1]:.0f} y. It is valid and weaker, because "
              'the asymptote of [[capbound]] is approached late: the ratio of the asymptote to the cap of the sample '
              f"is {f(SV['asyOverCap'][ia[300]][1][0], 1)} at 300 y, {f(SV['asyOverCap'][ia[600]][1][0], 1)} at 600 y "
              f"and {f(SV['asyOverCap'][ia[1000]][1][0], 2)} at 1000 y. For the sample, "
              rf"$\gamma_{{\max}}={f(SV['gamma'][0][1], 2)}$ and $\gamma_{{\min}}$ is of the order of "
              f"{pow10(SV['logGamma'][1][1])}, so the lower bound of [[capbound]] is vacuous. The weights "
              r'$\mathbf{g}_m$ show why a relic survives where it does (Fig. {{survival}}b, c): after three centuries '
              'the sample weighs the slow zone and little else.'))
    vd = {(x['amp'], int(x['age'])): x for x in SV['vd']}
    a_w = sorted({x['amp'] for x in SV['vd']})[0]
    wk = [vd[(a_w, a)] for a in (50, 100, 200, 300, 400)]
    ov_w, age_w = max((x['nl'] / x['lin'] - 1, int(x['age'])) for x in wk)
    assert ov_w > 0 and wk[0]['nl'] < wk[0]['lin']
    add(('p', 'The caps are those of the frozen natural flow. The coupled model was run from two envelopes in the '
              f"slow zone (Table {{{{caps}}}}). For a relic of strength {a_w:g} the relic part of the coupled model "
              f"stays within {pc(max(abs(x['nl'] / x['lin'] - 1) for x in wk), 0)} of the frozen-flow value at all "
              f"ages: it is lower at the young ages and higher by {pc(ov_w, 0)} at {age_w} y. "
              'For a relic of the strength of seawater the coupled model gives less than the cap up to 300 y '
              f"and more at 400 y ({f(vd[(1, 400)]['nl'], 4)} against {f(vd[(1, 400)]['lin'], 4)}); at the wells "
              f"before pumping it exceeds the cap from 200 y on ({f(vd[(1, 200)]['nat'], 4)} against "
              f"{f(vd[(1, 200)]['natLin'], 4)} at 200 y, {f(vd[(1, 400)]['nat'], 4)} against "
              f"{f(vd[(1, 400)]['natLin'], 4)} at 400 y). A dense relic stays at the base of the aquifer and is "
              'flushed more slowly than the frozen flow predicts. The cap is a bound for the frozen flow and not for '
              'the coupled model. It is the leading term for weak relics, with an error of a few per cent at the '
              f"strength {a_w:g}, and an estimate for strong ones, in line with Proposition 4. Where a strong relic is "
              'in question, the coupled model has to be run from the envelope itself, which is done in Section 5.'))
    rows = []
    for a in ages:
        i = ia[a]
        cp = vd.get((1, a))
        cw = vd.get((a_w, a))
        rows.append([f'{a}', small(cap[i][0][0]), small(cap[i][0][1]), small(cap[i][1][0]), small(cap[i][1][1]),
                     f(cp['nl'], 4) if cp else 'n.c.', f(cw['nl'] / a_w, 4) if cw else 'n.c.'])
    add(('cap', 'Table {{caps}}. Survival caps: the largest relic part that a relic of the given age at the onset '
                'of pumping can supply, for the envelope of seawater strength anywhere and in the slow zone only. The '
                'last two columns are the coupled model started from the envelope of the slow zone, for a relic of '
                f"seawater strength and for a relic of strength {a_w:g} (its result divided by {a_w:g}); n.c., not "
                'computed.'))
    add(('table', ['Age (y)', 'Wells before pumping, anywhere', 'Wells before pumping, slow zone',
                   'Sample of mid-2001, anywhere', 'Sample of mid-2001, slow zone',
                   'Coupled, seawater strength', f'Coupled, strength {a_w:g}'], rows,
         [1.5, 2.5, 2.5, 2.5, 2.5, 2.3, 2.2], 9.5))
    add(('img', 'survival', 15.5))
    add(('cap', 'Fig. {{survival}}. Survival of a relic in the synthetic section. (a) Caps against the age of the '
                'relic at the onset of pumping: sample of mid-2001 for a relic anywhere and in the slow zone only, '
                'wells before pumping, the asymptote of Theorem 2(c), the relic part of the truth with its age '
                'bounds, and the coupled model started from the envelope of the slow zone. (b), (c) Weights '
                r'$\mathbf{g}_m$ of the sample on a relic emplaced 100 and 300 years before the onset of pumping, '
                'relative to the largest weight.'))

    # ------------------------------------------------------------------------------------------ 4.5
    add(('h2', '4.5. Forgetting, and the later sample'))
    lo, hi = FG['lo'], FG['hi']
    fa = {int(a): i for i, a in enumerate(FG['ages'])}
    kn = {int(k['age']): k for k in KN}
    assert all(b['lo'] >= a['lo'] and b['hi'] <= a['hi'] for a, b in zip(KN, KN[1:])), 'Proposition 2 intervals not nested'
    FU = R['future']
    ratio = FU['relicF'] / FU['relicS']
    add(('p', 'Theorem 3 was evaluated for the sample of mid-2001 and the later sample of mid-2026 (Table '
              '{{forget}}, Fig. {{identified}}a). For a relic of age zero the ratio of the two relic parts can be '
              f"anything between {f(lo[fa[0]][0], 3)} and {sci(hi[fa[0]][0], 0)}. At 100 y the interval is "
              f"{rng(lo[fa[100]][0], hi[fa[100]][0], 2)}, at 300 y {rng(lo[fa[300]][0], hi[fa[300]][0], 2)} and at "
              f"1000 y {rng(lo[fa[1000]][0], hi[fa[1000]][0], 3)}; the limit is {f(FG['limFS'], 3)}. The truth has "
              f"the ratio {f(ratio, 3)}. Among {FG['nR']:.0f} random relic fields at four ages, "
              f"{'none gave' if FG['viol'] == 0 else str(int(FG['viol'])) + ' gave'} a ratio outside its interval, "
              'and no end of an interval moves outward from one year to the next.'))
    add(('p', f"Proposition 2 sharpens the intervals with the datum $G_R={f(SV['GR'], 4)}$ and the envelope. At 300 y "
              f"the relic part of the later sample lies in {rng(kn[300]['lo'], kn[300]['hi'], 4)}, which is the "
              f"ratio interval {rng(kn[300]['lo'] / SV['GR'], kn[300]['hi'] / SV['GR'], 3)} against "
              f"{rng(lo[fa[300]][0], hi[fa[300]][0], 3)} from Theorem 3; the truth is {f(FU['relicF'], 4)}. Each "
              'extreme field has one cell between zero and the envelope, as the proposition states, and a linear '
              f"programme gives the same ends at 100 y ({rng(R['lp'][0], R['lp'][1], 5)}). The intervals are nested "
              f"in the age, as the remark after the proposition states: from {KN[0]['age']:.0f} to "
              f"{KN[-1]['age']:.0f} y, in steps of {KN[1]['age'] - KN[0]['age']:.0f} y, no end moves outward."))
    bk = FG['birkhoff']
    add(('p', r'The projective diameter [[diam]] of $\mathbf{M}^q$ is ' + f"{f(bk[0][1], 0)} for a block of {bk[0][0]:.0f} "
              f"years and {f(bk[-1][1], 0)} for a block of {bk[-1][0]:.0f} years, so the Birkhoff coefficient "
              r'$\tanh(\Delta_q/4)$ differs from one by ' + f"{sci(2 / (exp(bk[-1][1] / 2) + 1), 0)} for the longest "
              'block. The general theorem guarantees the contraction and gives no useful rate. The measured '
              f"contraction of the logarithmic width between 700 and 1000 y is {f(FG['rate'], 4)} per year, slower "
              f"than the ratio {f(SV['gapRatio'], 4)} of the two leading factors, which is its asymptotic value: "
              'even after a thousand years the widths are not in the asymptotic regime. This is why the intervals '
              'are computed and not estimated from the spectrum.'))
    rows = []
    for a in (0, 50, 100, 200, 300, 400, 600, 1000):
        i = fa[a]
        k = kn.get(a)
        rows.append([f'{a}', rng(lo[i][0], hi[i][0], 3, big=True), rng(lo[i][1], hi[i][1], 3, big=True),
                     rng(k['lo'], k['hi'], 4) if k else 'n.c.',
                     rng(k['lo'] / SV['GR'], k['hi'] / SV['GR'], 3) if k else 'n.c.'])
    add(('cap', 'Table {{forget}}. Ratio of the relic part of the later sample (mid-2026) to that of the sample '
                '(mid-2001) against the age of the relic at the onset of pumping: sharp interval of Theorem 3 for any '
                'relic and for relics in the slow zone, and the interval of Proposition 2 for the relic part of the '
                f"later sample when the sample has $G_R={f(SV['GR'], 4)}$ and the relic may sit anywhere. The truth "
                f"(age {par['age']:.0f} y) has the relic part {f(FU['relicF'], 4)} and the ratio {f(ratio, 3)}; n.c., "
                'not computed.'))
    add(('table', ['Age (y)', 'Theorem 3, any relic', 'Theorem 3, slow zone', 'Proposition 2, relic part',
                   'Proposition 2, ratio'], rows, [1.6, 3.9, 3.5, 3.6, 3.4], 9.5))
    add(('img', 'identified', 15.5))
    add(('cap', 'Fig. {{identified}}. What the sample identifies. (a) Ratio of the relic part of mid-2026 to that of '
                'mid-2001 against the age of the relic at the onset of pumping: interval of Theorem 3 for every relic '
                'of that age (band), interval of Proposition 2 with the datum and the envelope (bars), the limit for '
                'old relics and the truth. (b) Identified set [[setshare]] of the relic share of the sample against '
                'the least age of the relic, for a relic anywhere and in the slow zone, with the truth. The steps '
                'are those of the inflows of the family; for a continuum of inflows the upper end lies between a '
                'step and the next.'))

    # ------------------------------------------------------------------------------------------ 4.6
    add(('h2', '4.6. Uncertain flow: the identified set of the relic share'))
    Q, mod, efo, need, Tm, shr = FM['Q'], FM['modern'], FM['efold'], FM['need'], FM['Tmax'], FM['share']
    ma = {int(a): i for i, a in enumerate(FM['minAges'])}
    ss = FM['setShare']
    iq = min(range(len(Q)), key=lambda i: abs(Q[i] - par['Q']))
    ft = FM['future']
    fi = {int(a): i for i, a in enumerate(FM['futAges'])}
    add(('p', f"The set [[setshare]] was computed for a family of {len(Q)} inflows between {Q[0]:g} and {Q[-1]:g} "
              'm²/d, to which the inflow of the history with seawater only is added (Table {{family}}, Fig. '
              '{{identified}}b). For each inflow the model without relic gives the modern part, from '
              f"{pc(mod[0] / FM['G'], 0)} of the sample at {Q[0]:g} m²/d to nothing from {Q[9]:g} m²/d on, and the "
              'survival cap of that flow gives the largest age at which a relic can make up the difference. The '
              f"e-folding time of the slowest mode falls from {f(efo[0], 0)} y to {f(efo[-1], 0)} y across the "
              'family: a high inflow needs a large relic and flushes it fast.'))
    amax = max(int(a) for a in FM['minAges'])           # the ages were computed up to this value
    assert all(a < b for a, b in zip(shr, shr[1:])) and all(a[0] >= b[0] and a[1] >= b[1] for a, b in zip(Tm, Tm[1:]))

    def upper(tmin, col):
        """Upper end of the set for a continuum of inflows: share of the last inflow of the family that admits a
        relic of the age tmin, share of the next inflow, and the value interpolated linearly in the largest age."""
        adm = [i for i in range(len(Q)) if Tm[i][col] >= tmin]
        i1 = len(adm)                                           # first inflow that does not admit the age
        lo = shr[adm[-1]] if adm else 0.0
        hi = shr[i1] if i1 < len(Q) else 1.0
        assert abs(lo - ss[ma[tmin]][1][col]) < 1e-12, 'upper end differs from the collected set'
        mid = None
        if adm and i1 < len(Q) and Tm[adm[-1]][col] < amax:
            mid = lo + (Tm[adm[-1]][col] - tmin) / (Tm[adm[-1]][col] - Tm[i1][col]) * (hi - lo)
        return lo, hi, mid

    def ends(tmin, col):
        lo, hi, mid = upper(tmin, col)
        return f"{f(mid, 2)} (between {f(lo, 2)} and {f(hi, 2)})" if mid is not None else f"below {f(hi, 2)}"

    add(('p', 'If nothing is known about the age of the relic, the sample admits every relic share between zero and '
              'one. A bound on the age limits the share from above. The family is finite, so the upper end for a '
              'continuum of inflows lies between the share of the last inflow that admits the age and the share of '
              'the next one; we give these two values and the value interpolated linearly in the largest age. If '
              f"the relic is at least 300 years old, the share is at most about {ends(300, 0)}, or {ends(300, 1)} for "
              f"a relic in the slow zone. For at least 500 y the limits are {ends(500, 0)} and {ends(500, 1)}, and "
              f"for at least 1000 y the share is {ends(1000, 0)}, or {ends(1000, 1)} in the slow zone. The truth, with "
              f"the share {f(T['share'], 2)} and the age {par['age']:.0f} y, lies in every set that its age allows. Two "
              'cautions belong here. The lower end of every set is zero, because the family contains a flow that '
              'explains the sample without any relic: chloride and a bound on the age can limit the relic share '
              'from above and never from below. And the modern part of each member is that of the flow without '
              f"relic. At the true inflow the family gives the share {f(shr[iq], 2)} against {f(T['share'], 2)} in "
              'the truth, because the relic of the truth displaces part of the modern seawater (Section 4.7). The '
              'chloride of the later sample is predicted by the family as '
              f"{rng(ft[fi[300]][0], ft[fi[300]][1], 3)} for a relic at least 300 y old, against "
              f"{rng(ft[fi[0]][0], ft[fi[0]][1], 3)} for a relic of any age; the truth is {f(FU['GF'], 3)}."))
    def tmx(x):
        return f'≥{amax}' if x >= amax else f'{x:.0f}'

    rows = []
    for i in range(len(Q)):
        rows.append([f(Q[i], 2), f(mod[i], 4), f(need[i], 4), f(efo[i], 0), tmx(Tm[i][0]), tmx(Tm[i][1]),
                     f(shr[i], 3)])
    add(('cap', 'Table {{family}}. Family of freshwater inflows for the sample of the truth '
                f"($G={f(FM['G'], 4)}$): modern part of the flow without relic, relic part needed, e-folding time of "
                'the slowest flushing mode, largest age of a relic that can supply the needed part (anywhere; in the '
                f"slow zone), and the relic share. The ages were computed up to {amax} y."))
    add(('table', ['Inflow (m²/d)', 'Modern part', 'Relic part needed', 'E-folding time (y)',
                   'Largest age, anywhere (y)', 'Largest age, slow zone (y)', 'Relic share'], rows,
         [1.9, 2.1, 2.4, 2.3, 2.6, 2.6, 2.1], 9.5))

    # ------------------------------------------------------------------------------------------ 4.7
    add(('h2', '4.7. Strength of the relic'))
    V = R['vd']
    dif = [(v['G'] - v['modernLin']) / v['relic'] for v in V]
    add(('p', 'Proposition 4 was tested by repeating the truth with the relic strengths '
              f"{', '.join(f'{v['amp']:g}' for v in V[:-1])} and {V[-1]['amp']:g} (Table {{{{strength}}}}). The "
              'frozen-flow weights give the relic part with errors of '
              f"{', '.join(pc(v['errRelic']) for v in V[:-1])} and +{pc(V[-1]['errRelic'])}: the relative error "
              'grows with the strength, as the proposition states, and stays below 10% up to the strength of '
              f"seawater at this age. The modern part falls from {f(V[0]['modernLin'], 4)} without relic to "
              f"{f(V[-1]['modern'], 4)} with the strongest relic, because the relic displaces modern seawater. The "
              'difference between the run with the relic and the run without it is '
              f"{', '.join(pc(d, 0) for d in dif[:-1])} and {pc(dif[-1], 0)} of the relic part. It does not approach "
              f"the relic part as the relic weakens: the ratio settles near {f(dif[0], 2)}, the limit of the remark "
              'after Proposition 4. In this section a difference of two runs underestimates the '
              f"relic part by {pc(1 - max(dif), 0)} to {pc(1 - min(dif), 0)}, at every strength."))
    rows = []
    for v, d in zip(V, dif):
        rows.append([f"{v['amp']:g}", f(v['G'], 4), f(v['relic'], 5), f(v['relicLin'], 5),
                     ('+' if v['errRelic'] > 0 else '') + pc(v['errRelic']), f(v['modern'], 4), f(v['share'], 3),
                     f(d, 2)])
    add(('cap', 'Table {{strength}}. Effect of the strength $a$ of the relic of the truth on the sample of mid-2001: '
                'coupled model with exact labels against the frozen-flow value of the relic part, and the difference '
                f"of two runs. The modern part without relic is {f(V[0]['modernLin'], 4)}."))
    add(('table', ['$a$', '$G$', '$G_R$, coupled', '$G_R$, frozen flow', 'Error', '$G_M$, coupled',
                   r'$\rho_R$', '$[G(a)-G(0)]/G_R$'], rows, [1.1, 1.8, 2.2, 2.4, 1.7, 2.2, 1.6, 3.0], 9.5))

    # ------------------------------------------------------------------------------------------ 4.8
    add(('h2', '4.8. A layer of low permeability'))
    SL = AQ['slab']
    add(('p', 'Proposition 3 was checked in two steps. First, a layer of '
              f"{AQ['low'][3] - AQ['low'][2]:.0f} m with $D_p={sci(cfg['Dm'], 0)[1:-1]}$ m²/d "
              f"({sci(cfg['Dm'] / 86400, 1)} m²/s), for which "
              rf"$\tau={f(SL['tau'], 0)}$ y, was solved in one dimension with cells of 5 cm (Fig. {{{{layer}}}}a). "
              f"With fresh faces the numerical flux follows the series [[series]] to {sci(SL['errSeries'], 0)} and "
              'stays below the half-space flux up to the discretisation error, which is '
              f"{pc(SL['maxOverBound'] - 1)} after ten years. A random initial profile below $C_0$ releases at most "
              f"{pc(SL['maxRand'], 0)} of the half-space flux. With faces held at unequal concentrations that vary "
              f"in time between 0 and 0.3 $C_0$, the cumulative release through both faces is at most "
              f"{pc(SL['cumWorstFresh'], 0)} of the release with fresh faces, in line with part (b). A marker with "
              f"$R_u=3$ leaves the layer in the ratio {f(SL['ratioR'][0], 3)} to chloride at early times, which is "
              r'$\sqrt{3}$, and in a growing ratio later ' + f"({f(SL['ratioR'][3], 1)} at $t=\\tau$). For "
              rf"$\varepsilon={AQ['eps']:g}$ the released chloride has $\delta^{{37}}\mathrm{{Cl}}="
              f"{f(SL['delta'][0], 3)}$ per mil at early times, {f(SL['delta'][3], 3)} per mil at $t=\\tau$ and "
              f"+{f(SL['delta'][4], 1)} per mil at {SL['t'][4]:.0f} y."))
    ag = [int(a) for a in AQ['ages']]
    ja = {a: i for i, a in enumerate(ag)}
    up, cl, bd, dl = AQ['upper'], AQ['closed'], AQ['bound'], AQ['delta']
    late = [a for a in ag if a >= 100]
    r_lo = min(up[ja[a]] / cl[ja[a]] for a in late)
    r_hi = max(up[ja[a]] / cl[ja[a]] for a in late)
    vq = AQ['vd']
    far = erf((AQ['low'][3] - AQ['low'][2]) / (2 * sqrt(cfg['Dm'] * 365.25 * ag[-1])))     # limit of part (c) at the last age
    assert max(AQ['lower']) < 0.1 * far
    add(('p', 'Second, the layer was placed in the section. A layer with a hydraulic conductivity of '
              f"{sci(AQ['Klow'], 0)} m/d lies between {AQ['low'][2]:.0f} and {AQ['low'][3]:.0f} m depth from "
              f"{AQ['low'][0] / 1000:g} to {AQ['low'][1] / 1000:g} km, between two gravel layers that carry "
              f"{f(AQ['Qup'], 1)} m²/d each; the cells are {AQ['dz']:g} m thick ({AQ['N']:.0f} cells), and the layer "
              'exchanges with the gravel by molecular diffusion. For the discrete theory such a relic is nothing '
              'special. Its cells are cells of the operator, and the cap of the water that leaves the upper gravel '
              'layer, for the envelope of a layer filled with seawater, is computed by the powers of the step '
              f"operator as in Section 4.4. Table {{{{layertab}}}} compares it with the closed forms, with $n_f=1$, "
              f"$L={AQ['L'] / 1000:g}$ km and $t_L={f(AQ['tL'], 1)}$ y (Fig. {{{{layer}}}}b). The lower face of the "
              'layer is not counted. It lies against the other gravel layer, whose water carries a relic fraction of '
              f"at most {f(max(AQ['lower']), 2)} at its outlet, far below the limit that part (c) sets for such a face "
              f"({f(far, 2)} of $C_0$ at {ag[-1]} y). From 100 y on the cap "
              f"follows the plug-flow form of [[plug]] within {pc(r_lo - 1)} to {pc(r_hi - 1)}. It exceeds the "
              f"right side of [[plug]] by up to {pc(AQ['plugWorst'] - 1, 0)}, because dispersion along the gravel "
              r'smooths the peak that plug flow has at $t=t_L$: the plug-flow inequality is a statement about a '
              'model and not a bound for a dispersive layer. The bound [[mass]] holds in every year; the time '
              f"average of the outlet concentration reaches at most {pc(AQ['avgWorst'], 0)} of it. The "
              r'$\delta^{37}\mathrm{Cl}$ of the gravel water, taken on its chloride above the fresh background as '
              'in [[iso]], follows the closed form of the layer ' +
              f"(Fig. {{{{layer}}}}c): {f(dl[ja[25]], 2)} per mil at 25 y, {f(dl[ja[300]], 2)} at 300 y, "
              f"{f(dl[ja[710]], 2)} at {ag[ja[710]]} y and +{f(dl[ja[3000]], 1)} at 3000 y. Finally, the frozen-flow "
              f"value agrees with the coupled model to {pc(max(abs(x['lin'] / x['nl'] - 1) for x in vq))} even for "
              'a layer filled with seawater. The water of the gravel stays nearly fresh, the flow is hardly '
              'changed, and the theory of Section 3 applies to relics in low-permeability layers without the '
              'reservation that Section 4.4 made for dense relics in the mobile part.'))
    rows = []
    for a in ag[1:]:
        i = ja[a]
        rows.append([f'{a}', f(up[i], 5), f(cl[i], 5), f(bd[i], 5), f(AQ['avg'][i] / AQ['mass'][i], 2),
                     ('+' if dl[i] > 0 else '') + f(dl[i], 2)])
    add(('cap', 'Table {{layertab}}. Relic in the water that leaves the gravel layer above a layer of low permeability '
                'filled with seawater, against the age of the relic: section (powers of the step operator), '
                'plug-flow closed form of [[plug]] with the release of the layer [[series]], the same with the '
                r'half-space release $N_{1/2}$ in the place of $N$ (from $t=t_L$ on this is the right side of '
                '[[plug]]), time average of the outlet concentration over the bound [[mass]], and '
                r'$\delta^{37}\mathrm{Cl}$ of the chloride of the gravel water above the fresh background for '
                r'$\varepsilon=' + f"{AQ['eps']:g}$."))
    add(('table', ['Age (y)', 'Section', 'Plug flow, release of the layer', 'Plug flow, half-space release',
                   'Time average over [[mass]]', r'$\delta^{37}\mathrm{Cl}$ (per mil)'], rows,
         [1.6, 2.6, 3.0, 3.0, 3.0, 2.8], 9.5))
    add(('img', 'layer', 15.5))
    add(('cap', 'Fig. {{layer}}. A relic in a layer of low permeability. (a) Release per face of a layer of '
                f"{AQ['low'][3] - AQ['low'][2]:.0f} m with fresh faces: numerical solution, series [[series]] and "
                'half-space flux. (b) Relic in the water of the gravel layer above the layer against the age: section '
                '(powers of the step operator), plug-flow closed form, quasi-steady form and the plug-flow form with '
                r'the half-space release (labelled half-space bound), which is the right side of [[plug]] from '
                r'$t=t_L$ on. (c) $\delta^{37}\mathrm{Cl}$ of the chloride that leaves a face '
                'of the layer alone and of the gravel water in the section, with the early value, the late line and '
                'the time constant of the layer.'))
    return B
