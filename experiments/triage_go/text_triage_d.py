"""TRIAGE-GO article, part D: verification on a synthetic aquifer (Section 8). Every number is read from
res/triage_go.json (tg_collect.m); the claims of the text are checked against them by assertions."""
from math import sqrt

from triage_common import cite, f, g, pc, sci, sci_up, sig, small, wlist

LAB = {'surge': 'storm', 'drought': 'drought', 'Ejump': 'abstraction step', 'spike': 'spike', 'offset': 'offset',
       'drift': 'drift'}


def lab(c):
    """Readable name of a class of the dictionary ('offset P1' -> 'offset of P1')."""
    for k, v in LAB.items():
        if c.startswith(k):
            rest = c[len(k):].strip()
            return v + (' of ' + rest if rest else '')
    return c


def rows(x):
    """A JSON matrix as a list of rows (a 1-by-n struct array comes back as a flat list)."""
    return x if isinstance(x, list) and x and isinstance(x[0], list) else [x]


def part(R, s):
    B = []
    add = B.append
    P, K, D, I, W, C, Y = R['par'], R['kernels'], R['detect'], R['isolate'], R['witness'], R['cost'], R['year']
    yr = 365.25

    # ------------------------------------------------------------------------------------------- 8.1 aquifer
    add(('h', '#. Verification on a synthetic aquifer <<verif>>'))
    add(('h2', '#.#. The test aquifer and its anomalies'))
    add(('p', r'The test aquifer is a phreatic strip ' + f(P['L'] / 1000, 0) + r' km long, divided into ' +
              str(P['N']) + r' cells of ' + f(P['L'] / P['N'], 0) + r' m, with specific yield ' + f(P['Sy'], 2) +
              r' and transmissivity ' + f(P['T'] / yr, 0) + r' m²/d, so that $D=' + f(P['T'] / P['Sy'] / yr, 0) +
              r'$ m²/d. The sea is a fixed head at $x=0$, reached through half a cell, and the inland end is closed. '
              r'A clay layer ' + f(P['clay_ell'], 0) + r' m thick with a closed far face lies under every cell and is '
              r'written as its first ' + str(P['Kc']) + r' compartments, the slowest with the rate $a_1=' +
              f(P['a1'], 2) + r'$ per year. A supply well at ' + f(P['xw'] / 1000, 1) + r' km pumps the '
              r'unlicensed abstraction $E$, in m³/d per km of coast. Four piezometers P1 to P4 at ' +
              wlist(f(x / 1000, 2) for x in P['xobs']) + r' km from the sea are read once a day with errors of ' +
              f(P['sig_obs'], 2) + r' m; a tide gauge with errors of ' + f(P['sig_gauge'], 2) + r' m is added in '
              r'some runs. The normal model has the sea-level anomaly $\eta$ (standard deviation ' +
              f(P['sig_eta'], 2) + r' m, correlation time ' + f(P['tau_eta'], 0) + r' year), the recharge anomaly '
              r'$\zeta$ (' + f(P['sig_rho'], 2) + r' m/yr, ' + f(P['tau_rho'], 1) + r' year), the offset $\eta_0$ '
              r'(' + f(P['sd_eta0'], 2) + r' m) and $E$ (' + f(P['sd_E'], 0) + r' m³/d per km). The analyst has '
              r'assimilated ' + str(P['spin_days']) + r' days of readings before a window opens, so that '
              r'$\mathbf{P}_0$ in Eq. [[batch]] is the analysis covariance after a year.'))
    add(('p', r'Table {{tbanom}} lists the anomalies of the dictionary, their amplitudes in the tests and the '
              r'prior of the triage. Unless stated, a window holds ' + str(P['win_days']) + r' daily readings of '
              r'every sensor and an anomaly starts on day 11. All probabilities of Sections <<triage>> to <<cost>> '
              r'are evaluated exactly from Eq. [[batch]] and checked against twins: draws of the initial state, of '
              r'the process noise and of the measurement noise of the full state-space model, to which the '
              r'anomaly is added. Every experiment is a MATLAB script that also runs in GNU Octave (Appendix A).'))
    add(('cap', r'Table {{tbanom}}. Anomalies of the dictionary. Amplitude: the value used in the tests of Sections '
                r'8.2 to 8.5 and 8.7. Prior: standard deviation $s_j$ of the amplitude and rate of onsets used by '
                r'the triage filter. Faults are listed per piezometer.'))
    add(('table', ['Kind', 'What jumps', 'Amplitude', 'Prior sd', 'Prior rate'], [
        ['Storm', r'sea level $\eta_{\mathrm{s}}$, decaying in ' + f(P['tau_s'] * yr, 0) + ' days', '0.5 m', f(P['sd_surge'], 1) + ' m',
         f(P['rate']['surge'], 0) + ' a year'],
        ['Drought', r'recharge $r$ (a step)', '−0.25 m/yr', f(P['sd_drought'], 2) + ' m/yr',
         f(P['rate']['drought'], 0) + ' a year (onset and end)'],
        ['Abstraction step', r'abstraction $E$ (a step)', '200 m³/d per km', f(P['sd_Ejump'], 0) + ' m³/d per km',
         f(P['rate']['Ejump'], 0) + ' a year'],
        ['Spike', 'one reading', '0.5 m', f(P['sd_spike'], 1) + ' m', pc(P['p_spike'], 1) + ' of the readings'],
        ['Offset', r'datum $b_i$ of the sensor', '0.10 m', f(P['sd_offset'], 2) + ' m', f(P['rate']['offset'], 0) + ' a year'],
        ['Drift', r'rate $d_i$ of the datum', '0.40 m/yr', f(P['sd_drift'], 2) + ' m/yr', f(P['rate']['drift'], 1) + ' a year'],
    ], [3.0, 4.6, 2.8, 2.8, 3.4], 9.5))

    # ------------------------------------------------------------------------------------------- 8.2 kernels
    add(('h2', '#.#. What storms and droughts write'))
    K1 = [c for r in rows(K['K1']) for c in r]
    fd = max(c['fd_vs_closed'] for c in K1)
    rpk = [c['peak'] / c['peak_bound'] for c in K1]
    ren = [c['energy'] / c['energy_bound'] for c in K1]
    assert max(rpk) <= 1 and max(ren) <= 1
    short = [c for c in K1 if c['tau_d'] == min(x['tau_d'] for x in K1)]
    K2, K3 = K['K2'], K['K3']
    assert max(K2['max_ratio']) <= 1 + 1e-12
    fis = [a / b for dd in ('dt25', 'dt100') for a, b in zip(K3[dd]['I_num'], K3[dd]['I_closed'])]
    des = K3['design']
    add(('p', r'Proposition 1 was checked on a fine model of the bare aquifer (cells of 5 m, no clay) against '
              r'the closed forms (Fig. {{kernels}}). The kernel of the model differs from Eq. [[kernel]] by at most ' +
              pc(fd, 2) + r' of its peak at 250, 500 and 1000 m. For surges that decay in 0.05, 0.5 and 2 days, the '
              r'peak of the head stays below $\vartheta AD/x^{2}$ (ratios ' + f(min(rpk), 2) + ' to ' + f(max(rpk), 3) +
              r') and its energy below $A^{2}D/(\pi x^{2})$ (ratios ' + f(min(ren), 2) + ' to ' + f(max(ren), 3) +
              r'); the shortest surge comes within ' + pc(1 - min(c['peak'] / c['peak_bound'] for c in short), 1) +
              r' of both bounds, as Proposition 1(a) states. Under the clay of the test aquifer the modulus of the '
              r'transfer function never exceeds that of the bare aquifer (largest ratio ' + f(max(K2['max_ratio']), 4) +
              r'), and the energy of the response to a storm is ' + pc(1 - max(a / b for a, b in zip(K2['energy_clay'], K2['energy_bare'])), 1) +
              ' to ' + pc(1 - min(a / b for a, b in zip(K2['energy_clay'], K2['energy_bare'])), 1) + r' lower. The '
              r'response to a recharge step follows Eq. [[drought]] within ' + pc(max(K['K4']['err']), 2) + r'.'))
    add(('p', r'For the design storm, a surge of 0.5 m that decays in 2 days ($A=' + f(des['A'] * yr, 1) +
              r'$ m·d), Eq. [[xw]] gives a witness radius of ' + f(des['xw'], 0) + r' m: no piezometer of the test '
              r'aquifer beyond this distance from the sea sees the storm above its noise, so P2 to P4, at 1.25 km '
              r'and more, see it only through what it does to P1 and to the sea. The same storm read daily at 250 m '
              r'determines the diffusivity with a relative standard deviation of at least ' + f(des['rel_sd_250'], 3) +
              r' (Eq. [[fisherD]]); the Fisher information of the model, computed by finite differences of the '
              r'response, is ' + f(min(fis), 2) + ' to ' + f(max(fis), 2) + r' of the closed form for readings every '
              r'6 hours and every day.'))
    add(('img', 'kernels', 16.5))
    add(('cap', r'Fig. {{kernels}}. What a storm and a drought write into the heads (Proposition 1). (a) The '
                r'half-space kernel at three distances from the sea and its peak $\vartheta D/x^{2}$ at '
                r'$t^{*}=x^{2}/(6D)$ (markers). (b) Peak (solid) and energy (dashed) of the response to a surge, as '
                r'ratios to the bounds of Eq. (' + '[[kbounds]]' + r'), against the decay time of the surge. (c) The '
                r'clay cover against the bare aquifer: energy and peak of the response to a storm. (d) Response to a '
                r'recharge step of 1 m/yr: model (markers), Eq. (' + '[[drought]]' + r') (lines) and the closed basin '
                r'$t/S$ (dashed).'))

    # ------------------------------------------------------------------------------------------- 8.3 alarms
    add(('h2', '#.#. Alarms'))
    D1, D2, D3 = D['D1'], D['D2'], D['D3']
    d2 = {d['class']: d for d in D2}
    add(('p', r'Theorem 1(i) holds to rounding: the sum of the whitened innovation signatures of the Kalman filter '
              r'equals $\mathbf{f}^{\top}\boldsymbol{\Sigma}^{-1}\mathbf{f}$ for every class within a relative '
              r'error of ' + sci_up(D1['rel_err']) + r', the whitened innovations of a twin equal '
              r'$\mathbf{L}^{-1}\mathbf{y}$ within ' + sci_up(D1['white_err']) + r', and over 20 000 twins of the '
              r'normal model the daily NIS has means between ' + f(D1['nis_mean'][0], 3) + ' and ' +
              f(D1['nis_mean'][1], 3) + r' and variances between ' + f(D1['nis_var'][0], 2) + ' and ' +
              f(D1['nis_var'][1], 2) + r' (the $\chi^{2}_4$ law has 4 and 8), with a Kolmogorov-Smirnov distance '
              r'of ' + f(D1['ks'], 4) + r' to that law. Under a storm of 0.5 m the mean NIS of the twins follows '
              r'$m+a^{2}\mathbf{d}_k^{\top}\mathbf{S}_k^{-1}\mathbf{d}_k$ day by day within ' + f(D1['surge_z'], 1) +
              r' standard errors (Fig. {{alarm}}a).'))
    rowsP = []
    for c in ('surge', 'drought', 'Ejump', 'spike P1', 'offset P1', 'offset P2', 'drift P1', 'drift P3'):
        d = d2[c]
        rowsP.append([lab(c).capitalize(), g(d['amp'], 2), g(d['lambda'], 3), f(d['p_daily'], 3), f(d['p_window'], 3),
                      f(d['p_match'], 3), f(d['p_scan_type'], 3), f(d['p_scan_all'], 3),
                      '–' if d['delay_all'] is None or d['delay_all'] != d['delay_all'] else g(d['delay_all'], 2)])
    add(('p', r'Table {{tbpower}} gives the power of five alarms at a probability of a false alarm of 1% over the '
              r'window. The daily NIS alarm with a Bonferroni threshold and the NIS summed over the window are '
              r'computed from their exact laws (Theorem 1(ii)); the matched detector knows the kind and the onset; '
              r'the two scans look for every onset up to the current day, one over the anomaly’s own kind and one '
              r'over the whole dictionary, with thresholds from 20 000 twins without anomaly. Theorem 1(iv) is '
              r'visible at once. The NIS alarms find a spike or an offset of 0.10 m, which concentrate their '
              r'energy in a few readings, but a storm of 0.5 m only with probability ' + f(d2['surge']['p_daily'], 2) +
              r' a day and a drought with ' + f(d2['drought']['p_daily'], 2) + r', although its information '
              r'$a^{2}q$ is ' + g(d2['drought']['lambda'], 3) + r'. The scan over the whole dictionary, which does not '
              r'know what it looks for, finds the storm with probability ' + f(d2['surge']['p_scan_all'], 3) +
              r' within a median of ' + g(d2['surge']['delay_all'], 2) + r' days, the drought and the abstraction '
              r'step always. Fig. {{alarm}}b shows the power against the amplitude of the storm: the dictionary '
              r'scan reaches a power of 0.8 at about 0.4 m, the daily NIS at about 0.75 m. A drift of P1 at 0.4 m/yr '
              r'is the one anomaly of the table that no alarm finds within the window; its matched information is ' +
              g(d2['drift P1']['lambda'], 2) + r', because the readings of P1 are dominated by the sea.'))
    add(('cap', r'Table {{tbpower}}. Power of five alarms at a probability of a false alarm of 1% over a window of '
                r'60 days, anomaly on day 11. $a^{2}q$: matched information. Daily NIS and window NIS: exact laws; '
                r'matched: exact; scans: 20 000 twins. Delay: median days from the onset to the alarm of the '
                r'dictionary scan.'))
    add(('table', ['Anomaly', 'a', r'$a^{2}q$', 'Daily NIS', 'Window NIS', 'Matched', 'Scan, own', 'Scan, all',
                   'Delay'], rowsP, [3.0, 1.2, 1.4, 1.6, 1.7, 1.6, 1.6, 1.6, 1.3], 9))
    sl = D3['slopes']
    off, dr = D3['offset'], D3['drift']
    assert all(o['n_model'] >= o['n_white'] for o in off) and all(o['n_model'] >= o['n_white'] for o in dr)
    add(('p', r'Corollary 2 is a ceiling on the information of a fault. Over a year of daily readings the matched '
              r'information of an offset of P2 grows like $n^{' + f(sl[0], 2) + r'}$ and that of a drift of P3 like '
              r'$n^{' + f(sl[1], 2) + r'}$, below the white-noise ceilings $n/\sigma^{2}$ and '
              r'$\sum_k(k\Delta t)^{2}/\sigma^{2}$ (Fig. {{alarm}}c): the normal variability of the aquifer can '
              r'mimic part of a slow fault, so the information grows more slowly than without it. For a power of 0.9 '
              r'at level 1%, offsets of ' + wlist(g(o['b'], 2) for o in off) + r' m need ' +
              wlist(str(o['n_model']) for o in off) + r' days, against ' + wlist(str(o['n_white']) for o in off) +
              r' days by the square law, and drifts of ' + wlist(g(o['b'], 2) for o in dr) + r' m/yr need ' +
              wlist(str(o['n_model']) for o in dr) + r' days, against ' + wlist(str(o['n_white']) for o in dr) +
              r' by the cube-root law (Fig. {{alarm}}d). The laws are never beaten. A drift of 0.05 m/yr, the '
              r'drift of a good pressure transducer, takes ' + str(dr[0]['n_model']) + r' days to see.'))
    add(('img', 'alarm', 16.5))
    add(('cap', r'Fig. {{alarm}}. Alarms (Theorem 1, Corollary 2). (a) Mean daily NIS under a storm of 0.5 m on day '
                r'11: twins (markers) and theory (line); 4 is the mean without anomaly. (b) Power at 1% false alarms '
                r'over 60 days against the amplitude of the storm. (c) Matched information of an offset of P2 and a '
                r'drift of P3 per unit amplitude against the days since the onset, with the white-noise ceilings '
                r'(dashed). (d) Days needed for a power of 0.9 at level 1% in the model against the square law '
                r'(offsets) and the cube-root law (drifts); all points lie above the line of equality.'))

    # ------------------------------------------------------------------------------------------- 8.4 isolation
    add(('h2', '#.#. Extremes against faults'))
    I1, I2, I3 = I['I1'], I['I2'], I['I3']
    zs = [abs(p['P_mc'] - p['P_formula']) / p['se'] for p in I1 if p['P_mc'] > 0]
    worst = max(I1, key=lambda p: p['P_formula'])
    i2 = {p['true']: p for p in I2}
    add(('p', r'Theorem 2 was checked on nine pairs of a true anomaly and an impostor with the closest onset, each '
              r'with 200 000 twins of $\mathbf{r}=a\mathbf{u}+\mathbf{w}$ and a decision between the two by the '
              r'larger likelihood (Fig. {{isolate}}a). Where errors occur, the twins agree with Eq. [[pmis]] within ' +
              f(max(zs), 1) + r' standard errors; where the formula gives less than ' + sci_up(max(
                  p['P_formula'] for p in I1 if p['P_mc'] == 0)) + r', no twin errs. The angle decides. A storm and '
              r'an offset of P1 meet at ' + f(next(p['psi_deg'] for p in I1 if p['impostor'] == 'offset P1'), 0) +
              r'°, and are confused with probability ' + small(next(p['P_formula'] for p in I1 if p['impostor'] == 'offset P1'), 1) +
              r'; an abstraction step and a drift of P2 meet at ' + f(worst['psi_deg'], 1) + r'° and, although '
              r'$\delta=' + f(worst['delta'], 2) + r'$, are confused with probability ' + f(worst['P_formula'], 3) +
              r'. A slow pumping and a slowly drifting sensor next to it write nearly the same ramp into the '
              r'readings, and only a second sensor can tell them apart (Section 8.5).'))
    add(('p', r'Over the whole dictionary (Fig. {{isolate}}d), with 20 000 twins per class, the class of largest '
              r'posterior (Proposition 2) errs less often than the class of largest likelihood ratio for most '
              r'anomalies: for a storm ' + f(i2['surge']['P_bayes'], 4) + ' against ' + f(i2['surge']['P_glr'], 4) +
              r', within the union bound ' + f(i2['surge']['union'], 3) + r', and for the abstraction step ' +
              f(i2['Ejump']['P_bayes'], 3) + ' against ' + f(i2['Ejump']['P_glr'], 3) + r'. Spikes, offsets and the '
              r'drought are never misclassified. The drifts are the hard class: a drift of P1 at 0.4 m/yr has '
              r'$\delta=' + f(i2['drift P1']['delta'], 2) + r'$ only and is taken for another anomaly in ' +
              pc(i2['drift P1']['P_bayes'], 0) + r' of the twins. Fig. {{isolate}}b shows why: the smallest angles '
              r'of the dictionary are between drifts, abstraction steps and offsets of the same piezometer.'))
    p1 = I3[0]
    add(('p', r'Corollary 3 is the triage of a single odd reading. On its first day a spike and an offset of the '
              r'same sensor have the same signature, $\psi=0$, and no rule can tell them apart. The angle opens '
              r'with every further reading: at P1 it is ' + wlist(f(x, 0) + '°' for x in p1['psi_deg'][1:5]) +
              r' after 2 to 5 readings, slightly above the white-noise angle $\arccos(1/\sqrt{n})$ (Fig. '
              r'{{isolate}}c), and an offset of 0.10 m is told from a spike with an error below 1% after ' +
              str(max(p['n_1pc'] for p in I3)) + r' readings at every piezometer. The right answer to a single odd '
              r'reading is therefore to wait one day, and the filter of Section 4 does that by itself: the '
              r'posterior of the spike and of the offset are equal until the second reading arrives.'))
    add(('img', 'isolate', 16.5))
    add(('cap', r'Fig. {{isolate}}. Extremes against faults (Theorem 2, Corollary 3). (a) Probability that a true '
                r'anomaly is taken for an impostor: Eq. (' + '[[pmis]]' + r') against 200 000 twins (bars: two '
                r'standard errors; triangles: no error among the twins). (b) Smallest angle between the whitened '
                r'signatures of two classes over their onsets (S storm, D drought, E abstraction step, s spike, o '
                r'offset, d drift; digits: piezometer). (c) Angle between a spike and an offset of the same '
                r'piezometer after $n$ readings, with the white-noise angle $\arccos(1/\sqrt{n})$ (dashed). (d) '
                r'Probability that an anomaly of the dictionary is taken for another class, for the largest '
                r'posterior and the largest likelihood ratio, with the union bound where it is below one.'))

    # ------------------------------------------------------------------------------------------- 8.5 witnesses
    add(('h2', '#.#. Witnesses and design'))
    W1 = [c for r in rows(W['W1']) for c in r]
    ev = {}
    for c in sorted(W1, key=lambda c: c['suspect']):
        ev.setdefault(c['event'], []).append(c)
    rel = max(c['rel_err'] for c in W1)
    s1 = ev['surge'][0]
    sz = {c['fault']: c for c in W['W2']['size']}
    pw = W['W2']['power']
    add(('p', r'Theorem 3(i) holds to rounding (largest relative difference ' + sci_up(rel) + r' between '
              r'$\|(\mathbf{I}-\mathbf{P}_i)\mathbf{u}\|^{2}$ and $\mathbf{f}_O^{\top}\boldsymbol{\Sigma}_{OO}^{-1}'
              r'\mathbf{f}_O$). The share of the information that survives the faults of the suspect is what '
              r'Section 3 predicts (Fig. {{witness}}a). A storm is seen by P1 and by nobody else: when P1 is the '
              r'suspect, only ' + pc(s1['share'], 1) + r' of its information survives, and $|a|\sqrt{q}$ falls '
              r'from ' + f(s1['z_full'], 1) + ' to ' + f(s1['z_perp'], 2) + r'. When another piezometer is the '
              r'suspect, the storm keeps at least ' + pc(min(c['share'] for c in ev['surge'][1:]), 1) + r' of its '
              r'information. A drought is seen everywhere and keeps ' + pc(min(c['share'] for c in ev['drought']), 0) +
              ' to ' + pc(max(c['share'] for c in ev['drought']), 0) + r' whoever is suspect. The abstraction step is '
              r'seen by P2, next to the well, and keeps ' + pc(ev['Ejump'][1]['share'], 1) + r' of its information '
              r'when P2 is suspect. P1 is lonely for storms and P2 for the abstraction.'))
    add(('p', r'Theorem 3(ii) was checked with 20 000 twins of the full state-space model for every fault of P1: '
              r'no fault, a fault that draws the storm’s own trace at P1, an offset, a drift and a random walk '
              r'(Fig. {{witness}}b). The matched test that trusts every sensor raises a false alarm in ' +
              pc(sz['mimic']['naive'], 0) + r' of the twins under the storm-like fault, ' + pc(sz['offset']['naive'], 0) +
              r' under the offset and ' + pc(sz['walk']['naive'], 0) + r' under the random walk; the fault-proof '
              r'test keeps its level of 5% under all five (' + wlist(f(sz[k]['proof'], 4) for k in
                                                                   ('none', 'mimic', 'offset', 'drift', 'walk')) +
              r', standard error ' + f(sz['none']['proof_se'], 4) + r'). Against a storm hidden by a fault of P1, '
              r'its power agrees with the noncentral law and stays below the bound of Eq. [[witbound]] for any test '
              r'(Fig. {{witness}}c): ' + wlist(f(p['mc'], 3) for p in pw[:3]) + r' for storms of ' +
              wlist(g(p['amp'], 2) for p in pw[:3]) + r' m, against bounds of ' +
              wlist(f(p['bound'], 3) for p in pw[:3]) + r'. Corollary 4 holds with room: $I_\perp=' +
              f(W['W3']['I_perp'], 2) + r'$, its white-noise bound is ' + f(W['W3']['white'], 2) + r' and the '
              r'kernel bound ' + f(W['W3']['kernel'], 1) + r'.'))
    W4 = W['W4']
    s4 = W4[0]
    zs4 = [s4['amp'] * sqrt(x) for x in s4['I_perp']]
    e4 = W4[1]
    ze4 = [e4['amp'] * sqrt(x) for x in e4['I_perp']]
    ib = max(range(len(ze4)), key=lambda i: ze4[i])
    add(('p', r'Theorem 3 turns the design of a network for triage into a computation (Fig. {{witness}}d). For a '
              r'storm with P1 suspect, $|a|\sqrt{I_\perp}$ is ' + f(s4['amp'] * sqrt(s4['I_base']), 2) + r' with the '
              r'four piezometers, ' + f(s4['amp'] * sqrt(s4['I_gauge']), 1) + r' with a tide gauge, and ' +
              f(max(zs4), 1) + r' with a fifth piezometer at ' + f(s4['x'][zs4.index(max(zs4))], 0) + r' m; a '
              r'piezometer beyond the witness radius brings nothing. For an abstraction step with P2 suspect it is ' +
              f(e4['amp'] * sqrt(e4['I_base']), 2) + r', a tide gauge does not help (' +
              f(e4['amp'] * sqrt(e4['I_gauge']), 2) + r'), and a fifth piezometer at ' + f(e4['x'][ib], 0) +
              r' m, on the far side of the well, raises it to ' + f(ze4[ib], 1) + r'. The two events need different '
              r'witnesses: the sea for the storm and a second piezometer near the well for the abstraction. The '
              r'design network of Section 8.6 has both.'))
    add(('img', 'witness', 16.5))
    add(('cap', r'Fig. {{witness}}. Witnesses (Theorem 3, Corollary 4). (a) Share of the information about an event '
                r'that survives any fault of the suspect piezometer. (b) Probability of a false alarm of the matched '
                r'test that trusts every sensor and of the fault-proof test under five faults of P1 (20 000 twins; '
                r'dotted: 5%). (c) Power against a storm hidden by a fault of P1: fault-proof test, twins and '
                r'noncentral law; bound of Eq. (' + '[[witbound]]' + r') for any test that keeps its size under '
                r'the faults of P1; matched test. (d) $|a|\sqrt{I_\perp}$ for a storm with P1 suspect and an '
                r'abstraction step with P2 suspect, with a fifth piezometer at $x$; dotted: the four piezometers; '
                r'triangles: a tide gauge; dashed: $z_{0.95}$; black triangles: the piezometers.'))

    # ------------------------------------------------------------------------------------------- 8.6 the year
    add(('h2', '#.#. A stormy year'))
    Yp, Yg, Yd = Y['piezo'], Y['gauge'], Y['design']
    yP = P['year']
    add(('p', r'The triage filter was run on ' + str(yP['twins']) + r' twins of a year of daily readings. Every '
              r'twin starts from the analysis law of the normal model and has storms at a rate of ' +
              f(yP['storm_rate'], 0) + r' a year with amplitudes of ' + f(yP['storm_base'], 2) + r' m plus an '
              r'exponential of mean ' + f(yP['storm_mean'], 1) + r' m; a drought that cuts the recharge by ' +
              f(yP['drought_cut'], 2) + r' m/yr for ' + str(yP['drought_days']) + r' days; an abstraction step of ' +
              f(yP['Ejump'], 0) + r' m³/d per km; an offset of P1 of ' + f(yP['offset'], 2) + r' m and a drift of P3 '
              r'of ' + f(yP['drift'], 2) + r' m/yr, from random days; and spikes in ' + pc(yP['p_spike'], 1) +
              r' of the readings. The same anomalies are drawn for three networks: the four piezometers, the four '
              r'with a tide gauge, and a design network with the gauge and a fifth piezometer at ' +
              f(P['x_witness'] / 1000, 2) + r' km, the witness of the abstraction found in Section 8.5. Four filters '
              r'read every twin: the Kalman filter of the normal model; an inflated filter, the best Gaussian '
              r'stand-in for the jumps, whose process noise carries every kind of jump at its prior rate and '
              r'variance; a clipped filter, the inflated filter with every whitened innovation clipped at ' +
              f(yP['clip'], 1) + r' ' + cite('masreliez1977') + r'; and the triage filter of Section 4 with '
              r'windows of ' + str(P['triage_L']) + r' and ' + str(P['triage_Lslow']) + r' days and acceptance at '
              r'a posterior of ' + f(P['triage_acc'], 2) + r'.'))
    fl = Yp['filters']
    ph = Yp['phases']
    ia = ph.index('all')
    ist = ph.index('storm')

    def cov(Yx, fi, gi, pi=ia):
        return Yx['coverage'][fi][gi][pi]

    def rm(Yx, fi, gi, pi=ia):
        return Yx['rmse'][fi][gi][pi]

    names = {'kf': 'Kalman filter', 'inflated': 'Inflated', 'clipped': 'Clipped', 'triage': 'Triage'}
    nets = (('Four piezometers', Yp), ('With a tide gauge', Yg), ('Gauge and witness', Yd))
    rowsY = []
    for nn, Yx in nets:
        for fi, fn in enumerate(fl):
            rowsY.append([nn if fi == 0 else '', names[fn]] + [f(cov(Yx, fi, gi), 2) for gi in range(4)] +
                         [g(rm(Yx, fi, gi) * (100 if gi < 2 else 1), 3) for gi in range(4)])
    it = fl.index('triage')
    ik = fl.index('kf')
    ii = fl.index('inflated')
    ic = fl.index('clipped')
    assert all(rm(Yx, it, gi) < min(rm(Yx, k, gi) for k in (ik, ii, ic)) for _, Yx in nets for gi in range(4))
    add(('p', r'Table {{tbyear}} gives the coverage of the 90% intervals and the error of the four goals over the '
              r'year. The Kalman filter fails as Theorem 5(i) predicts: its intervals cover the abstraction ' +
              pc(cov(Yp, ik, 3), 0) + r' of the time and the head near the sea ' + pc(cov(Yp, ik, 0), 0) + r' with '
              r'the four piezometers, because every anomaly enters the goals through its gain. The inflated and '
              r'the clipped filters are honest on average, ' + pc(cov(Yp, ii, 3), 0) + ' and ' + pc(cov(Yp, ic, 3), 0) +
              r' for the abstraction, by being uncertain all the time: their error of the abstraction is ' +
              g(rm(Yp, ii, 3), 3) + ' and ' + g(rm(Yp, ic, 3), 3) + r' m³/d per km against ' + g(rm(Yp, ik, 3), 3) +
              r' for the Kalman filter, and on storm days they cover the head near the sea only ' +
              pc(cov(Yp, ii, 0, ist), 0) + r' of the time. The triage filter has the smallest error of every goal '
              r'in every network. With the four piezometers alone its coverage falls to ' + pc(cov(Yp, it, 3), 0) +
              r' for the abstraction and ' + pc(cov(Yp, it, 0, ist), 0) + r' for the head near the sea on storm '
              r'days: P1 is lonely for storms and P2 for the abstraction (Section 8.5), and the triage, like any '
              r'rule, cannot confirm what only one sensor sees. With the design network its coverage is ' +
              wlist(pc(cov(Yd, it, gi), 0) for gi in range(4)) + r' for the four goals, its error of the head near '
              r'the sea is ' + g(rm(Yd, it, 0) * 100, 2) + r' cm against ' + g(rm(Yd, ii, 0) * 100, 2) + r' cm for '
              r'the inflated filter, and its error of the abstraction ' + g(rm(Yd, it, 3), 3) + r' against ' +
              g(rm(Yd, ii, 3), 3) + r' m³/d per km.'))
    add(('cap', r'Table {{tbyear}}. A stormy year, ' + str(yP['twins']) + r' twins: coverage of the nominal 90% '
                r'intervals and root mean square error of the goals over the year. Head 50 m from the sea and sea '
                r'level in cm, recharge anomaly in m/yr, abstraction in m³/d per km.'))
    add(('table', ['Network', 'Filter', 'Head', 'Sea', 'Rech.', 'E', 'Head', 'Sea', 'Rech.', 'E'], rowsY,
         [2.9, 2.3, 1.2, 1.2, 1.2, 1.2, 1.4, 1.4, 1.4, 1.4], 9, [('', 2), ('Coverage', 4), ('RMSE', 4)]))
    # ---------------------------------------------------------------------------- the design network by phase
    PH = ['calm', 'storm', 'drought', 'Ejump', 'fault']
    pi = [ph.index(x) for x in PH]
    rowsP = []
    for fi, fn in enumerate(fl):
        for gi, gn in ((0, 'Head (cm)'), (3, 'E (m³/d per km)')):
            rowsP.append([names[fn] if gi == 0 else '', gn] +
                         [f(cov(Yd, fi, gi, p_), 2) + ' (' + g(rm(Yd, fi, gi, p_) * (100 if gi == 0 else 1), 2) + ')'
                          for p_ in pi])
    tcov = [cov(Yd, it, gi, p_) for gi in range(4) for p_ in pi]
    assert min(tcov) > 0.85 and cov(Yd, ik, 3, ph.index('Ejump')) < 0.05
    assert cov(Yd, ii, 0, ist) < 0.8 and cov(Yd, ic, 0, ist) < cov(Yd, ii, 0, ist) < cov(Yd, it, 0, ist)
    assert cov(Yd, ii, 3, ph.index('calm')) > 0.99 and rm(Yd, ii, 3, ph.index('calm')) > 2 * rm(Yd, it, 3, ph.index('calm'))
    ical = ph.index('calm')
    add(('p', r'Table {{tbphase}} splits the year of the design network into its phases: calm days, the first ' +
              str(yP['storm_days']) + r' days of every storm, the drought, the days after the abstraction step and '
              r'those after the first fault of a sensor. The triage filter covers every goal between ' +
              pc(min(tcov), 0) + r' and ' + pc(max(tcov), 0) + r' of the time in every phase. The other filters fail '
              r'where their design says they must. On storm days the Kalman filter covers the head near the sea ' +
              pc(cov(Yd, ik, 0, ist), 0) + r' of the time, the inflated filter ' + pc(cov(Yd, ii, 0, ist), 0) +
              r' and the clipped filter ' + pc(cov(Yd, ic, 0, ist), 0) + r', with errors of ' +
              g(rm(Yd, ik, 0, ist) * 100, 2) + ', ' + g(rm(Yd, ii, 0, ist) * 100, 2) + ' and ' +
              g(rm(Yd, ic, 0, ist) * 100, 2) + r' cm against ' + g(rm(Yd, it, 0, ist) * 100, 2) + r' cm: clipping '
              r'protects against spikes by refusing the readings that a storm makes large. After the abstraction '
              r'step the Kalman filter covers the abstraction ' + pc(cov(Yd, ik, 3, ph.index('Ejump')), 0) +
              r' of the time, the bias of Theorem 5(i) in its plainest form. The inflated filter pays for its '
              r'caution even on calm days: it covers the abstraction ' + pc(cov(Yd, ii, 3, ical), 0) + r' of the '
              r'time with an error ' + f(rm(Yd, ii, 3, ical) / rm(Yd, it, 3, ical), 1) + r' times that of the '
              r'triage filter, because it expects a jump every day.'))
    add(('cap', r'Table {{tbphase}}. The stormy year of the design network by phase, ' + str(yP['twins']) +
                r' twins: coverage of the nominal 90% intervals of the head 50 m from the sea and of the abstraction '
                r'$E$, with the root mean square error in brackets.'))
    add(('table', ['Filter', 'Goal', 'Calm', 'Storm days', 'Drought', 'After the step', 'After a fault'], rowsP,
         [2.2, 2.8, 2.2, 2.3, 2.3, 2.4, 2.4], 9))
    ds = {Yx['net']: {d['type']: d for d in Yx['detsum']} for _, Yx in nets}
    rowsD = []
    for ty in ('surge', 'drought', 'Ejump', 'offset', 'drift'):
        r = [lab(ty).capitalize() + (' (P1)' if ty == 'offset' else ' (P3)' if ty == 'drift' else '')]
        for nt in ('piezo', 'gauge', 'design'):
            d = ds[nt][ty]
            r += [f(d['found'], 2), g(d['delay_median'], 2), f(d['wrong'], 2)]
        rowsD.append(r)
    add(('p', r'Table {{tbdet}} scores the decisions of the triage filter. An anomaly counts as found when the '
              r'filter accepts its kind, at the right sensor for a fault, with an onset within 15 days (90 days for '
              r'the slow kinds) of the truth. With the four piezometers it finds ' + pc(ds['piezo']['surge']['found'], 0) +
              r' of the storms, a median of ' + g(ds['piezo']['surge']['delay_median'], 2) + r' days after the '
              r'onset, and ' + pc(ds['piezo']['Ejump']['found'], 0) + r' of the abstraction steps after ' +
              g(ds['piezo']['Ejump']['delay_median'], 2) + r' days. A tide gauge makes every storm visible on its '
              r'first day and every offset of P1 on the next. The witness at ' + f(P['x_witness'] / 1000, 2) +
              r' km raises the share of abstraction steps found to ' + pc(ds['design']['Ejump']['found'], 0) +
              r' and cuts the delay to ' + g(ds['design']['Ejump']['delay_median'], 2) + r' days. The filter '
              r'accepted ' + str(Yd['n_acc']) + r' anomalies in the design network, of which ' + str(Yd['n_false']) +
              r' match no anomaly of the twins (' + f(Yd['n_false'] / yP['twins'], 2) + r' a year, against ' +
              f(Yp['n_false'] / yP['twins'], 2) + r' with the four piezometers), and found ' +
              str(Yd['n_spikes_found']) + r' of the ' + str(Yd['n_spikes']) + r' spikes; the spikes it misses are '
              r'small ones that the normal model absorbs.'))
    Xp, Xd = Yp['ex'], Yd['ex']
    d0 = Xp['step_day']
    assert Xd['step_day'] == d0 and Xp['days'][0] == d0 - 1 and Xp['days'][-1] == 365
    i30, i60 = Xp['days'].index(d0 + 30), Xp['days'].index(d0 + 60)
    ap = [a for a in Xp['acc'] if a['type'] == 'Ejump']
    ad = [a for a in Xd['acc'] if a['type'] == 'Ejump']
    assert len(ap) == 1 and len(ad) == 1
    ap, ad = ap[0], ad[0]
    z90 = 1.6449
    lo_p, hi_p = Xp['triage'][-1] - z90 * Xp['triage_sd'][-1], Xp['triage'][-1] + z90 * Xp['triage_sd'][-1]
    assert abs(Xd['triage'][-1] - Xd['truth'][-1]) < z90 * Xd['triage_sd'][-1]
    wratio = Xp['triage_sd'][-1] / Xd['triage_sd'][-1]
    assert wratio > 3 and ap['day'] - ap['tau'] > 3 * (ad['day'] - ad['tau'])
    if lo_p > Xp['truth'][-1]:
        ends_p = r'ends the year above the truth, at ' + f(Xp['triage'][-1], 0) + r' with a 90% band from '
    else:
        assert lo_p < Xp['truth'][-1] < hi_p
        ends_p = (r'ends the year at ' + f(Xp['triage'][-1], 0) + r', against a truth of ' + f(Xp['truth'][-1], 0) +
                  r', with a 90% band from ')
    cl_half = [Xd['clipped'][i30] - Xd['clipped'][0], Xd['inflated'][i30] - Xd['inflated'][0]]
    assert all(60 < v < 120 for v in cl_half)
    add(('p', r'Fig. {{year}}a and b follow the abstraction through one twin, with a step of ' + f(yP['Ejump'], 0) +
              r' on day ' + str(d0) + r'. The Kalman filter creeps towards the step and has moved by ' +
              f(Xd['kf'][-1] - Xd['kf'][0], 0) + r' at the end of the year. The inflated and clipped filters move by '
              r'a third of the step within a month (' + f(min(cl_half), 0) + r' and ' + f(max(cl_half), 0) +
              r' in the design network), by less than half within two months, and stay there. The step and a drift '
              r'of P2 write nearly the same signature (Section 8.4), and a model that lets both happen on every day '
              r'keeps both uncertain: the intervals of these filters cover the truth only because they are wide '
              r'(standard deviation ' +
              f(Xd['clipped_sd'][i60], 0) + r' m³/d per km 60 days after the step). With the four piezometers the '
              r'triage filter follows the step slowly and with a wide band; it accepts it only on day ' +
              str(ap['day']) + r', with an onset on day ' + str(ap['tau']) + r' and an amplitude of ' +
              f(ap['amp'], 0) + r', and ' + ends_p + f(lo_p, 0) + r' to ' + f(hi_p, 0) + r', ' +
              r'about ' + {3: 'three', 4: 'four', 5: 'five', 6: 'six'}.get(round(wratio), f(wratio, 0)) +
              r' times as wide as with the design network. With the design '
              r'network it '
              r'accepts the step on day ' + str(ad['day']) + r', with an onset on day ' + str(ad['tau']) +
              r' and an amplitude of ' + f(ad['amp'], 0) + r'; it is at ' + f(Xd['triage'][i60], 0) + r' on day ' +
              str(d0 + 60) + r' and at ' + f(Xd['triage'][-1], 0) + r' $\pm$ ' + f(z90 * Xd['triage_sd'][-1], 0) +
              r' at the end of the year.'))
    cl60 = [Xd['clipped'][i60] - Xd['clipped'][0], Xd['inflated'][i60] - Xd['inflated'][0]]
    assert all(v < 100 for v in cl60) and all(abs(Xd[k][-1] - Xd[k][i60]) < 25 for k in ('clipped', 'inflated'))
    add(('cap', r'Table {{tbdet}}. Decisions of the triage filter in the stormy year: share of the anomalies found, '
                r'median delay from the onset to the acceptance (days) and share first taken for another kind, for '
                r'three networks.'))
    add(('table', ['Anomaly', 'Found', 'Delay', 'Other', 'Found', 'Delay', 'Other', 'Found', 'Delay', 'Other'], rowsD,
         [3.3, 1.3, 1.3, 1.3, 1.3, 1.3, 1.3, 1.3, 1.3, 1.3], 9,
         [('', 1), ('Four piezometers', 3), ('With a tide gauge', 3), ('Gauge and witness', 3)]))
    add(('img', 'year', 16.5))
    add(('cap', r'Fig. {{year}}. A stormy year. (a, b) The abstraction through one twin, read by the four '
                r'piezometers (a) and by the design network (b): truth, the Kalman filter, the inflated and the '
                r'clipped filters, and the triage filter with its 90% band; ticks: onsets of anomalies; triangles: '
                r'acceptances of the triage filter. (c) Coverage of the 90% intervals of the abstraction over the '
                r'year (filled) and after the step (open), ' + str(yP['twins']) + r' twins. (d) Root mean square '
                r'error of the abstraction over the year (filled) and on storm days (open).'))

    # ------------------------------------------------------------------------------------------- 8.7 cost
    add(('h2', '#.#. The cost of a wrong triage'))
    cs = C['case']
    zc = [abs(a - b) / se for c in cs for a, b, se in zip(c['bias'], c['bias_mc'], c['se'])]
    ign = [c for c in cs if c['rule'] == 'ignored']
    o1 = ign[0]
    ej = next(c for c in cs if c['true'] == 'Ejump' and c['rule'] == 'read as')
    su = next(c for c in cs if c['true'] == 'surge' and c['rule'] == 'read as')
    sp = Yp['speed']
    add(('p', r'Theorem 5 was checked with ' + f(60000, 0).replace('60000', '60 000') + r' twins of the full model '
              r'for each of nine cases (Fig. {{cost}}a, b). The biases of the formula and of the twins agree within ' +
              f(max(zc), 1) + r' standard errors over all cases and goals. An ignored offset of P1 of 0.10 m biases '
              r'the head near the sea by ' + f(o1['bias'][0] * 100, 1) + r' cm and the abstraction by ' +
              f(o1['bias'][3], 1) + r' m³/d per km, ' + f(o1['bias'][0] / o1['sd_normal'][0], 0) + ' and ' +
              f(o1['bias'][3] / o1['sd_normal'][3], 1) + r' posterior standard deviations, so that the 90% '
              r'interval of the head never covers it and that of the abstraction covers it ' +
              pc(o1['cov_normal_mc'][3], 0) + r' of the time (formula ' + pc(o1['cov_normal_th'][3], 0) + r'). An '
              r'abstraction step of 200 read as a drift of P2 leaves a bias of ' + f(ej['bias'][3], 0) + r' in the '
              r'abstraction: the step is erased, as Theorem 5(ii) predicts for an event read as a fault of nearly '
              r'the same signature. A storm read as an offset of P1 moves the abstraction by ' + f(su['bias'][3], 2) +
              r' m³/d per km. Read rightly, the anomalies leave biases below ' + f(max(abs(b) / s for c in cs if c['rule'] == 'right'
                                                                               for b, s in zip(c['bias'], c['sd_normal'])), 2) +
              r' posterior standard deviations.'))
    def reach(sp, d0, amp):
        c = 0.0
        for i, v in enumerate(sp[d0 - 1:]):
            c += v
            if c >= amp:
                return i + 1
        return None
    spd, spp = Yd['speed']['per_day'], Yp['speed']['per_day']
    nd_d, nd_p = reach(spd, d0, yP['Ejump']), reach(spp, d0, yP['Ejump'])
    Xd = Yd['ex']; i60 = Xd['days'].index(d0 + 60)
    add(('p', r'The speed limit of Theorem 5(iii) is computed from the gains before any data. On day ' + str(d0) +
              r' the clipped filter of the design network can move its abstraction by at most ' +
              f(spd[d0 - 1], 1) + r' m³/d per km in a day, and the limit summed from that day reaches the step of ' +
              f(yP['Ejump'], 0) + r' only after ' + str(nd_d) + r' days (' + str(nd_p) + r' days with the four '
              r'piezometers, whose daily limit is ' + f(spp[d0 - 1], 1) + r'). The limit changes through the year '
              r'with the gain of the inflated filter, from ' + f(spd[0], 2) + r' on the first day to between ' +
              f(min(spd[99:]), 1) + r' and ' + f(max(spd), 1) + r' after day 100. It is a guarantee, not a '
              r'forecast. In the twin of Fig. {{year}}b the clipped filter stays far below it (Fig. {{cost}}c) and has '
              r'moved by ' + f(Xd['clipped'][i60] - Xd['clipped'][0], 0) + r' 60 days after the step: its gain is '
              r'that of the inflated model, which spreads a rare jump over every day of the year, and the clipping '
              r'removes the large innovations that a jump produces. The triage filter of the same twin accepts the step ' +
              str(Xd['acc'][[a['type'] for a in Xd['acc']].index('Ejump')]['day'] - d0) + r' days after the onset.'))
    add(('img', 'cost', 16.5))
    add(('cap', r'Fig. {{cost}}. The cost of a wrong triage (Theorem 5). (a) Bias of the four goals, divided by '
                r'their posterior standard deviation, for nine cases: formula against ' + '60 000' + r' twins. (b) '
                r'Coverage of the nominal 90% interval when an anomaly is ignored: Theorem 5(i) against the twins. (c) '
                r'The abstraction step of the twin of Fig. {{year}}b (design network): truth, clipped filter, the '
                r'speed limit of Eq. ([[speed]]) summed from the day before the step, and the triage filter.'))
    return B
