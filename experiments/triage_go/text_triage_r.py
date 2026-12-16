"""TRIAGE-GO article, part R: stress tests of the verification (Sections 8.8 to 8.10): faults of several sensors at
once (Theorem 4, Corollary 5; experiment E7), a wrong normal model (Proposition 3; experiment E8), the exact
posterior and correction (Proposition 2, Lemma 1; experiment E9) and the table of all checks. Every number is
read from res/triage_go.json, and the claims are checked against them by assertions."""
from math import sqrt

from triage_common import f, g, pc, sci, sci_up, wlist

NET = {'piezo': 'four piezometers', 'gauge': 'with a tide gauge', 'design': 'gauge and witness P5'}
EVN = ['storm', 'drought', 'abstraction step']


def _sets(net):
    """The minimizing sets of k sensors (k = 1..m) of every event, as lists of sensor names."""
    m = len(net['sensors'])
    ks = net['kset']
    out = []
    for e in range(3):
        col = ks[e * m:(e + 1) * m]
        out.append([[net['sensors'][i - 1] for i in (s if isinstance(s, list) else [s])] for s in col])
    return out


def _amp(e, x):
    if x is None:
        return '–'
    if e == 0:
        return f(x, 2) if x < 10 else '>10'
    if e == 1:
        return f(x, 3)
    return f(x, 0) if x < 5000 else '>5000'


def part(R, s):
    B = []
    add = B.append
    T, M = R['tolerance'], R['misspec']
    nets = {n['name']: n for n in T['net']}
    z95 = T['z95']

    # ------------------------------------------------------------------------------------- 8.8 several faults
    add(('h2', '#.#. Several faulty sensors'))
    nsets = [len(n['zk']) and (2 ** len(n['sensors']) - 1) for n in T['net']]
    assert all(n['viol'] == 0 for n in T['net']) and all(all(n['ok']) for n in T['net'])
    add(('p', r'Theorem 4 was checked on every set of sensors of the three networks of the stormy year, ' +
              wlist(str(x) for x in nsets) + r' sets, for a storm, a drought and an abstraction step with onset on '
              r'day 11 at the amplitudes of Table {{tbanom}}. The information that survives the faults of a set, '
              r'computed by projection, equals the information of the readings outside the set to ' +
              sci_up(max(n['rel'] for n in T['net'])) + r' of the full information $q$ (part (i)); in all ' +
              str(sum(n['npair'] for n in T['net'])) + r' pairs of a set and the same set with one sensor more, it '
              r'never grows (part (ii)); and the share lost lies between the bounds of Eq. [[sandwich]] in every '
              r'set (part (iii)). The upper bound is informative, below 1, for ' +
              pc(min(n['inf_u'] for n in T['net']), 0) + r' to ' + pc(max(n['inf_u'] for n in T['net']), 0) +
              r' of the sets of two or more sensors, where it exceeds the exact loss by a median factor of ' +
              f(min(n['ratio'][0] for n in T['net']), 1) + r' to ' + f(max(n['ratio'][0] for n in T['net']), 1) +
              r'.'))
    P_, G_, D_ = nets['piezo'], nets['gauge'], nets['design']
    sp, sg, sd = _sets(P_), _sets(G_), _sets(D_)
    # claims of the text
    assert P_['kstar'][0] == 0 and P_['kstar'][2] == 0 and sp[0][0] == ['P1'] and sp[2][0] == ['P2']
    assert G_['kstar'][0] == 1 and D_['kstar'][0] == 1 and D_['kstar'][2] == 1 and G_['kstar'][2] == 0
    assert sd[0][1] == ['P1', 'G'] and sg[0][1] == ['P1', 'G']
    assert P_['kstar'][1] == 3 and D_['kstar'][1] == 4
    iG, i1 = D_['sensors'].index('G'), D_['sensors'].index('P1')
    lG, l1 = D_['loss1'][iG][0], D_['loss1'][i1][0]
    cG1 = D_['c'][i1][iG]
    lpair = 1 - (D_['zk'][2][0] / D_['zk'][0][0]) ** 2
    assert lpair > lG + l1 and lpair <= min(1, (lG + l1) / (1 - cG1)) + 1e-9
    ncert = sum(n['kcert'][e] == n['kstar'][e] for n in T['net'] for e in range(3))
    assert all(n['kcert'][e] <= n['kstar'][e] for n in T['net'] for e in range(3))
    add(('p', r'Table {{toltab}} gives the fault tolerance of the three networks (Corollary 5). The four '
              r'piezometers tolerate no fault for a storm or an abstraction step: a fault of P1 hides the storm and '
              r'one of P2 the step, as in Section 8.5. The tide gauge raises the tolerance for a storm to one fault, '
              r'and the witness P5 that for the step; but no network tolerates two faults for either event at these '
              r'amplitudes. The worst pair for a storm is P1 and the gauge in both networks that have a gauge. Alone, '
              r'a fault of the gauge hides ' + pc(lG, 0) + r' of the information about a storm and one of P1 ' +
              pc(l1, 1) + r'; together they hide ' + pc(lpair, 1) + r', more than the sum, as Corollary 5(iii) allows '
              r'for two sensors whose whitened readings have the cosine ' + f(cG1, 2) + r'. Both read the sea, one '
              r'directly and one through a few hundred metres of aquifer, so each backs the other against its own '
              r'faults, and nothing backs either against a cause that strikes both. A storm survives any two faults '
              r'of the design network only from ' + f(D_['ak'][2][0], 2) + r' m, and any three from ' +
              f(D_['ak'][3][0], 2) + r' m. A drought is the opposite case: every piezometer sees it alike, so the '
              r'four piezometers tolerate ' + str(P_['kstar'][1]) + r' faults and the design network ' +
              str(D_['kstar'][1]) + r'. The certificate of Corollary 5(ii), which uses only the single losses and '
              r'the cosines, gives the exact tolerance in ' + str(ncert) + r' of the 9 cases, all those with a '
              r'tolerance of at most one, and a lower one for the drought (' + str(P_['kcert'][1]) + r' and ' +
              str(D_['kcert'][1]) + r' instead of ' + str(P_['kstar'][1]) + r' and ' + str(D_['kstar'][1]) + r'): '
              r'it never claims more than the exact computation, as the corollary guarantees.'))
    rows = []
    for nm in ('piezo', 'gauge', 'design'):
        n = nets[nm]
        for e in range(3):
            zk = [x for x in (r[e] for r in n['zk'][:4])]
            rows.append([NET[nm][0].upper() + NET[nm][1:] if e == 0 else '', EVN[e].capitalize(),
                         f(zk[0], 1), f(zk[1], 2), f(zk[2], 2) if zk[2] >= 0.01 else '<0.01',
                         f(zk[3], 2) if zk[3] >= 0.01 else '<0.01', str(n['kstar'][e]), str(n['kcert'][e]),
                         _amp(e, n['ak'][1][e]), _amp(e, n['ak'][2][e])])
    add(('cap', r'Table {{toltab}}. Fault tolerance of the three networks of the stormy year (Theorem 4, Corollary 5), '
                r'window of 60 days, onset on day 11, a storm of ' + f(T['amp'][0], 1) + r' m, a drought of ' +
                f(T['amp'][1], 2) + r' m/yr and an abstraction step of ' + f(T['amp'][2], 0) + r' m³/d per km. '
                r'$k=0$: $|a|\sqrt q$ of the whole network; $k=1,2,3$: the smallest $|a|\sqrt{I_\perp(S)}$ over the '
                r'sets of $k$ sensors; $k^{*}$: the fault tolerance at $z_{0.95}=' + f(z95, 3) + r'$; certified: the '
                r'tolerance that Eq. [[certify]] proves; $a_1$, $a_2$: the amplitude at which the event survives any '
                r'one or any two faults (m, m/yr, m³/d per km).'))
    add(('table', ['Network', 'Event', '$k=0$', '$k=1$', '$k=2$', '$k=3$', '$k^{*}$', 'Certified', '$a_1$', '$a_2$'],
         rows, [3.3, 2.7, 1.2, 1.2, 1.2, 1.2, 0.9, 1.5, 1.3, 1.4], 9))
    t4 = T['T4']
    sz = {c['fault']: c for c in t4['size']}
    pairs = [c['pair'] for c in t4['size']]
    others = [c[k] for c in t4['size'] if c['fault'] in ('mimic', 'walk') for k in ('naive', 'one1', 'one2')]
    pw = {p['amp']: p for p in t4['power']}
    zp = max(abs(p['mc'] - p['theory']) / sqrt(max(p['theory'] * (1 - p['theory']), 1e-12) / t4['ntw'])
             for p in t4['power'] if 0 < p['theory'] < 1)
    assert all(p['mc'] <= p['bound'] + 0.01 for p in t4['power'])
    assert sz['mimic']['naive'] > 0.99 and sz['mimic']['one1'] > 0.99 and sz['mimic']['one2'] > 0.99
    assert all(abs(x - 0.05) < 3.5 * sz['none']['se'] for x in pairs)
    add(('p', r'Theorem 4(i) was checked with ' + f(t4['ntw'], 0).replace('20000', '20 000') + r' twins of the full '
              r'model of the design network for every case, against faults of P1 and the gauge (Fig. {{tolerance}}c, '
              r'd). When both draw the trace of a storm of 0.5 m, the matched test and the tests proof against the '
              r'faults of either sensor alone raise an alarm in every twin; when both wander as random walks, in ' +
              pc(min(sz['walk'][k] for k in ('naive', 'one1', 'one2')), 0) + r' to ' +
              pc(max(sz['walk'][k] for k in ('naive', 'one1', 'one2')), 0) + r' of them. The test proof against '
              r'both keeps a size of ' + f(min(pairs), 3) + r' to ' + f(max(pairs), 3) + r' in the four cases '
              r'(standard error ' + f(sz['none']['se'], 4) + r'), whatever the faults do, including two sensors '
              r'stuck at one reading. Against a storm that both sensors hide, its power follows the noncentral law '
              r'within ' + f(zp, 1) + r' standard errors and stays below the bound of any test: ' +
              f(pw[0.5]['mc'], 2) + r' at 0.5 m, ' + f(pw[1.0]['mc'], 2) + r' at 1 m and ' + f(pw[2.0]['mc'], 2) +
              r' at 2 m. A storm hidden by both is not lost, but it must be ' +
              f(D_['ak'][2][0] / D_['ak'][1][0], 0) + r' times as high to be confirmed as one hidden by the worst '
              r'single fault ($a_2$ against $a_1$ in Table {{toltab}}).'))
    add(('img', 'tolerance', 16.5))
    add(('cap', r'Fig. {{tolerance}}. Several faulty sensors (Theorem 4, Corollary 5). (a, b) The smallest '
                r'$|a|\sqrt{I_\perp}$ over the sets of $k$ faulty sensors ($k=0$: the whole network) for a storm of '
                r'0.5 m and an abstraction step of 200 m³/d per km, three networks; the event survives the faults of '
                r'$k$ sensors above the line $z_{0.95}$. (c) False alarms of four tests of level 5% under faults of '
                r'P1 and the gauge, ' + f(t4['ntw'], 0).replace('20000', '20 000') + r' twins per case: the matched '
                r'test, the tests proof against the faults of either sensor alone, and the test proof against both. '
                r'(d) Power of the test proof against both against a storm that both sensors hide: twins (markers), '
                r'noncentral law (line) and the bound of any test of level 5% (dashed).'))

    # ------------------------------------------------------------------------------------ 8.9 a wrong normal model
    add(('h2', '#.#. A wrong normal model'))
    cs = M['case']
    ntw = M['ntw']
    by = {c['name']: c for c in cs}
    an = by['analyst model']

    def zs(c, k_th, k_mc):
        return [abs(m_ - t) / sqrt(t * (1 - t) / ntw) for t, m_ in zip(c[k_th], c[k_mc])]
    zsz = max(max(zs(c, 'size_th', 'size_mc')) for c in cs)
    zpw = max(max(zs(c, 'pow_th', 'pow_mc')) for c in cs)
    assert an['dSigma'] < 1e-10 and max(abs(r - 1) for r in an['rho']) < 1e-8
    assert zsz < 3 and zpw < 3
    n25, n30 = by['reading noise 0.025 m'], by['reading noise 0.03 m']
    dlo, dhi = by['diffusivity -30%'], by['diffusivity +30%']
    sea, rch = by['sea-level anomaly x1.5'], by['recharge anomaly x1.5']
    assert sea['rho'][0] > 1.1 and sea['rho'][3] > 1.1 and max(abs(sea['rho'][i] - 1) for i in (1, 2)) < 0.01
    assert rch['rho'][1] > 1.3 and max(abs(rch['rho'][i] - 1) for i in (0, 2, 3)) < 0.02
    assert dlo['rho'][2] > 2.5 and abs(dlo['rho'][1] - 1) < 0.02 and abs(dlo['rho'][0] - 1) < 0.03
    assert all(c['rho'][i] ** 2 <= c['lam'][1] + 1e-9 and c['rho'][i] ** 2 >= c['lam'][0] - 1e-9 for c in cs for i in range(4))
    add(('p', r'Proposition 3 was checked on six wrong normal models of the test aquifer with the four piezometers: '
              r'readings noisier than the analyst assumes (0.025 and 0.03 m instead of ' + f(R['par']['sig_obs'], 2) +
              r' m), a diffusivity 30% lower or higher, and a sea-level anomaly or a recharge anomaly 1.5 times more '
              r'variable. The analyst assimilates a year of readings with the model of Section 8.1 and opens the '
              r'window; the aquifer follows the wrong model throughout. The covariance $\boldsymbol{\Sigma}_{*}$ of '
              r'the data of the window was computed by the recursion of Appendix A; with the analyst’s own model it '
              r'reproduces $\boldsymbol{\Sigma}$ to a relative difference of ' + sci_up(an['dSigma']) + r'. For four '
              r'tests, the matched alarms of a storm, a drought and an abstraction step with onset on day 11 and the '
              r'test of a storm proof against faults of P1, Table {{mistab}} gives $\rho_{\mathbf{w}}$ and the size '
              r'of an alarm built for 5%, and Fig. {{misspec}} compares the size and the power with ' +
              f(ntw, 0).replace('10000', '10 000') + r' twins of each model, which run the true aquifer and the '
              r'analyst’s filter through the year and the window. The twins agree with Proposition 3 within ' +
              f(max(zsz, zpw), 1) + r' standard errors in all 56 comparisons, and every $\rho_{\mathbf{w}}^{2}$ lies in '
              r'the range of Eq. [[rhobound]].'))
    add(('p', r'Each wrong model strikes its own alarm. A sea 1.5 times more variable inflates the storm alarm '
              r'($\rho_{\mathbf{w}}=' + f(sea['rho'][0], 2) + r'$) and the storm test proof against P1 (' + f(sea['rho'][3], 2) +
              r') and leaves the drought and step alarms as they were (' + f(sea['rho'][1], 3) + r' and ' +
              f(sea['rho'][2], 3) + r'); a recharge 1.5 times more variable inflates the drought alarm alone (' +
              f(rch['rho'][1], 2) + r', false alarms ' + pc(rch['size_th'][1], 0) + r'). Noisier readings inflate '
              r'every alarm, the storm and the step most: at 0.025 m their false alarms double, to ' +
              pc(n25['size_th'][0], 0) + r' and ' + pc(n25['size_th'][2], 0) + r'. A diffusivity 30% lower leaves '
              r'the storm and drought alarms at their size and makes the step alarm useless ($\rho_{\mathbf{w}}=' +
              f(dlo['rho'][2], 2) + r'$, false alarms ' + pc(dlo['size_th'][2], 0) + r'), and a diffusivity 30% '
              r'higher brings it to ' + pc(dhi['size_th'][2], 0) + r'. Which alarm a wrong model strikes can thus be '
              r'read before any storm from $\rho_{\mathbf{w}}$, which needs only $\boldsymbol{\Sigma}_{*}$ and the '
              r'direction of the alarm. The eigenvalue range of Eq. [[rhobound]] is a bound '
              r'for the worst direction ($\lambda_{\max}$ up to ' + f(max(c['lam'][1] for c in cs), 1) + r') and '
              r'says little about a given alarm: the question to ask of a model is not how wrong it is, but how '
              r'wrong it is along the alarms in use. A wrong diffusivity also changes the signatures: at the '
              r'amplitude at which the analyst expects a power of 0.9, the true power of the storm alarm is ' +
              f(dlo['pow_th'][0], 2) + r' when the diffusivity is 30% lower.'))
    rb = M['robust']
    assert rb['a90_robust'][2] / rb['a90'][2] > 2 and rb['a90_robust'][0] / rb['a90'][0] < 1.3
    add(('p', r'Part (iii) gives the thresholds that hold the size at 5% for all seven models: ' +
              wlist(f(x, 2) for x in rb['c']) + r' for the four tests instead of 1.96. Under the analyst’s model they '
              r'raise the amplitude found with a power of 0.9 from ' + f(rb['a90'][0], 2) + r' to ' +
              f(rb['a90_robust'][0], 2) + r' m for a storm and from ' + f(rb['a90'][1], 3) + r' to ' +
              f(rb['a90_robust'][1], 3) + r' m/yr for a drought, a modest price, but from ' + f(rb['a90'][2], 0) +
              r' to ' + f(rb['a90_robust'][2], 0) + r' m³/d per km for an abstraction step. Storm and drought alarms '
              r'can be made robust cheaply; an abstraction alarm is worth its threshold only once the diffusivity '
              r'of the aquifer is known better than to 30%.'))
    nice = {'analyst model': 'Analyst’s model', 'reading noise 0.025 m': 'Reading noise 0.025 m',
            'reading noise 0.03 m': 'Reading noise 0.03 m', 'diffusivity -30%': 'Diffusivity −30%',
            'diffusivity +30%': 'Diffusivity +30%', 'sea-level anomaly x1.5': 'Sea-level anomaly ×1.5',
            'recharge anomaly x1.5': 'Recharge anomaly ×1.5'}
    rows = []
    for c in cs:
        rows.append([nice[c['name']], f(c['lam'][0], 2) + '–' + f(c['lam'][1], 2)] +
                    [f(r, 2) + ' (' + pc(z, 1) + ')' for r, z in zip(c['rho'], c['size_th'])])
    add(('cap', r'Table {{mistab}}. A wrong normal model (Proposition 3), four piezometers, window of 60 days after a '
                r'year of assimilation. Range of the eigenvalues of $\boldsymbol{\Sigma}^{-1}\boldsymbol{\Sigma}_{*}$; '
                r'for every test, $\rho_{\mathbf{w}}$ and, in brackets, the size of an alarm built for 5%.'))
    add(('table', ['True model', r'$\lambda$ range', 'Storm', 'Drought', 'Step', 'Storm, P1 suspect'], rows,
         [3.9, 2.2, 2.4, 2.4, 2.4, 2.7], 9))
    add(('img', 'misspec', 16.5))
    add(('cap', r'Fig. {{misspec}}. A wrong normal model (Proposition 3). (a) The excess of standard deviation '
                r'$\rho_{\mathbf{w}}$ of four tests under six wrong models and the analyst’s own, with the range of '
                r'$\lambda^{1/2}$ over the eigenvalues of $\boldsymbol{\Sigma}^{-1}\boldsymbol{\Sigma}_{*}$ (bars). '
                r'(b) Size of an alarm built for 5% and (c) power at the amplitude at which the analyst expects 0.9: '
                r'Proposition 3 against ' + f(ntw, 0).replace('10000', '10 000') + r' twins per model, with two '
                r'standard errors.'))

    # ------------------------------------------------------------------------- 8.10 exact posterior, all checks
    X = R['exact']
    nm = X['names']
    assert max(X['worst']) < 1e-10 and nm[0] == 'storm'
    add(('h2', '#.#. The exact posterior, and every check at a glance'))
    add(('p', r'Proposition 2 and Lemma 1 are the algebra on which the triage filter stands, and experiment E9 '
              r'checks them without that algebra. Six anomalies are placed in a window of ' + str(X['n']) +
              r' days of the four piezometers: ' + wlist(a + ' from day ' + str(t) for a, t in zip(nm, X['tau'])) +
              r', with the prior spreads of the dictionary, and ' + str(X['ntw']) + r' sets of data are drawn '
              r'with a storm of 0.5 m and an offset of P1 of 0.05 m. The Bayes factors and the posteriors of the '
              r'amplitudes computed by the Kalman filter, from the whitened innovations and the innovation '
              r'signatures, agree with the ratio of the two Gaussian densities of the batch law, each computed from '
              r'its own Cholesky factor, to ' + sci(X['worst'][0], 1) + r' in $\log B$. The law of the state under '
              r'each anomaly, Eq. [[correct]], agrees on every day after the onset with a Kalman filter that '
              r'carries the amplitude as one more state with the prior $N(0,s^{2})$, to ' + sci(X['worst'][2], 1) +
              r' standard deviations in the mean and in relative norm in the covariance. Finally the storm is '
              r'accepted on day ' + str(X['X3']['kh']) + r', the other five anomalies are conditioned on it by Eq. '
              r'[[condition]], and the corrected filter goes on to day ' + str(X['n']) + r': the Bayes factor of '
              r'“storm and $g$” against “storm alone” agrees with the batch densities with two anomalies to ' +
              sci(X['worst'][3], 1) + r', and the law of the state with a filter that carries both amplitudes to ' +
              sci(X['worst'][4], 1) + r'. The triage filter thus loses nothing by working with one Kalman filter '
              r'and one column of signatures per candidate.'))
    # ----- the table of all checks, every entry computed here from the results file
    K, Dt, I, Wt, Ct, T, M = (R[k] for k in ('kernels', 'detect', 'isolate', 'witness', 'cost', 'tolerance',
                                             'misspec'))
    k1 = K['K1']
    assert all(c['peak'] <= c['peak_bound'] and c['energy'] <= c['energy_bound'] for c in k1)
    fi = [a / b for d in ('dt25', 'dt100') for a, b in zip(K['K3'][d]['I_num'], K['K3'][d]['I_closed'])]
    d3 = Dt['D3']['offset'] + Dt['D3']['drift']
    assert all(o['n_model'] >= o['n_white'] for o in d3)
    pz = max(abs(c['P_formula'] - c['P_mc']) / c['se'] for c in I['I1'] if c['se'] > 0)
    assert all(c['lo'] <= c['P_formula'] * (1 + 1e-6) and c['P_formula'] <= c['hi'] for c in I['I1'])
    assert all(c['psi_deg'][0] == 0 for c in I['I3'])
    w2 = [c['proof'] for c in Wt['W2']['size']]
    w2p = max(abs(c['mc'] - c['theory']) for c in Wt['W2']['power'])
    w3 = Wt['W3']
    assert w3['I_perp'] <= w3['white'] <= w3['kernel']
    assert all(all(n['ok']) and n['viol'] == 0 for n in T['net'])
    assert all(a <= b for n in T['net'] for a, b in zip(n['kcert'], n['kstar']))
    t4 = [c['pair'] for c in T['T4']['size']]
    bz = max(abs(b - bm) / se for c in Ct['case'] for b, bm, se in zip(c['bias'], c['bias_mc'], c['se']))
    cv = max(abs(a - b) for c in Ct['case'] if c['rule'] == 'ignored'
             for a, b in zip(c['cov_normal_th'], c['cov_normal_mc']))
    ntm = M['ntw']

    def zmax(key_th, key_mc):
        return max(abs(a - b) / sqrt(a * (1 - a) / ntm) for c in M['case'] for a, b in zip(c[key_th], c[key_mc])
                   if 0 < a < 1)
    zs, zp = zmax('size_th', 'size_mc'), zmax('pow_th', 'pow_mc')
    assert bz < 3 and pz < 3 and zs < 3 and zp < 3 and cv < 0.01
    se_w = Wt['W2']['size'][0]['proof_se']
    rows = [
        ['Proposition 1', 'Storm and drought kernels in closed form against finite differences of the model; '
                          'bounds on the peak and the energy', 'E1',
         'relative ' + sci(max(c['fd_vs_closed'] for c in k1), 1) + ' (storm), ' + sci(max(K['K4']['err']), 1) +
         ' (drought); bounds hold in ' + str(len(k1)) + ' of ' + str(len(k1)) + ' cases'],
        ['', 'A clay cover lowers the energy at every frequency: largest ratio of the responses with and without '
             'cover, 4000 frequencies', 'E1', f(max(K['K2']['max_ratio']), 4)],
        ['Corollary 1', 'Fisher information about the diffusivity, from the model against the closed form', 'E1',
         'ratio ' + f(min(fi), 2) + ' to ' + f(max(fi), 2)],
        ['Proposition 2', r'$\log B$ and posterior of the amplitude, Kalman filter against batch densities', 'E9',
         sci(X['worst'][0], 1)],
        ['Lemma 1', 'Law of the state under an anomaly; after a correction, conditioned Bayes factors and state',
         'E9', sci(X['worst'][2], 1) + '; ' + sci(X['worst'][3], 1) + ', ' + sci(X['worst'][4], 1)],
        ['Theorem 1', 'Information of the innovations against the batch law; law of the NIS; NIS under a storm; '
                      'power of the daily alarm', 'E2',
         sci(Dt['D1']['rel_err'], 1) + '; KS distance ' + f(Dt['D1']['ks'], 4) + '; ' + f(Dt['D1']['surge_z'], 1) +
         ' se; ' + f(max(abs(d['p_daily'] - d['p_daily_mc']) for d in Dt['D2']), 3)],
        ['Corollary 2', 'Days to detect offsets and drifts against the square and cube-root laws', 'E2',
         'never fewer, ' + str(len(d3)) + ' of ' + str(len(d3)) + ' cases'],
        ['Proposition 3', r'$\boldsymbol{\Sigma}_{*}$ of the augmented recursion under the analyst’s model; size '
                          'and power against twins', 'E8',
         sci(M['case'][0]['dSigma'], 1) + '; ' + f(zs, 1) + ' and ' + f(zp, 1) + ' se'],
        ['Theorem 2', 'Probability of confusing two anomalies against twins; its bounds', 'E3',
         f(pz, 1) + ' se; bounds hold for ' + str(len(I['I1'])) + ' of ' + str(len(I['I1'])) + ' pairs'],
        ['Corollary 3', 'Angle of a spike and an offset on their first reading', 'E3', '0 at every sensor'],
        ['Theorem 3', r'$I_\perp$ against the information of the other sensors; size of the fault-proof test under '
                      r'five faults; power against the noncentral chi-square law', 'E4',
         sci(max(c['rel_err'] for c in Wt['W1']), 1) + '; ' + f(min(w2), 3) + ' to ' + f(max(w2), 3) + ' (se ' +
         f(se_w, 4) + '); ' + f(w2p, 3)],
        ['Corollary 4', r'$I_\perp\le\sigma^{-2}\|\mathbf{f}_O\|^{2}\le$ kernel bound', 'E4',
         f(w3['I_perp'], 2) + ' ≤ ' + f(w3['white'], 2) + ' ≤ ' + f(w3['kernel'], 1)],
        ['Theorem 4', 'Share lost against the Schur complement; the bounds of Eq. [[sandwich]]; growth with the set',
         'E7', sci(max(n['rel'] for n in T['net']), 1) + ' of $q$; hold for every set; no decrease in ' +
         str(sum(n['npair'] for n in T['net'])) + ' nested pairs'],
        ['Corollary 5', 'Certified against enumerated tolerance; size of the pair-proof test under four faults', 'E7',
         'never above; ' + f(min(t4), 3) + ' to ' + f(max(t4), 3) + ' (se ' + f(T['T4']['size'][0]['se'], 4) + ')'],
        ['Theorem 5', 'Biases of wrong and right triages against twins; coverage of an ignored anomaly', 'E5',
         f(bz, 1) + ' se; ' + f(cv, 3)],
    ]
    add(('p', r'Table {{verif}} gathers how each statement is checked and the largest difference found. The exact '
              r'identities hold to the rounding of the arithmetic; the closed forms of Proposition 1 and Corollary '
              r'1, which describe a continuous aquifer read continuously, agree with the discrete model within its '
              r'discretization; the bounds hold in every case; and the laws checked against twins differ from them '
              r'by less than three standard errors of the twins.'))
    add(('cap', r'Table {{verif}}. How every statement is verified, and the largest difference between the statement '
                r'and its check (se: standard error of the twins).'))
    add(('table', ['Statement', 'What is checked', 'Exp.', 'Largest difference or result'], rows,
         [2.6, 7.0, 1.1, 5.8], 9))
    return B
