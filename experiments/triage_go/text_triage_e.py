"""TRIAGE-GO article, part E: discussion, conclusions, declarations, Appendix A (computation) and the references.
The field module, when present, adds a paragraph to the discussion and to the conclusions and replaces the data
statement."""
import os

from triage_common import cite, cite_t, f, pc, sci


def ai_tool():
    """Name of the AI tool for the declaration, from the local file ai_tool.txt (not in the repository)."""
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ai_tool.txt')
    if os.path.exists(p):
        with open(p, encoding='utf-8') as fh:
            return fh.read().strip()
    return '==name of the tool (provider)=='


def part(R, s):
    B = []
    add = B.append
    FT = s.get('field')
    Y = R['year']
    yd, yp = Y['design'], Y['piezo']
    fl = yp['filters']
    it, ii = fl.index('triage'), fl.index('inflated')
    ia = yp['phases'].index('all')

    # ------------------------------------------------------------------------------------------- Discussion
    add(('h', '#. Discussion <<disc>>'))
    add(('h2', '#.#. What the statements add'))
    add(('p', r'The detection and isolation of jumps in a Kalman filter is classical ' +
              cite('mehra1971', 'willsky1976', 'basseville1993') + r'. The generalized likelihood ratio of ' +
              cite_t('willsky1976') + r' estimates the onset and size of a jump; Proposition 2 is its Bayesian '
              r'counterpart, exact for a Gaussian amplitude, and contains it as the limit of a flat prior. What the '
              r'limit loses is visible in Section 8.4: the prior odds of the kinds and the penalty of the factor '
              r'$(1+s^{2}q)^{-1/2}$ for a class that could explain anything make the posterior err less often than '
              r'the likelihood ratio for most anomalies. Analytical redundancy ' + cite('chow1984') + r' designs '
              r'residuals that respond to one failure and not to another; Theorem 3 says how much information such a '
              r'residual can keep, that it is exactly the information of the other sensors, and that no other test '
              r'can do better against a fault of unknown shape. The fault-proof statistic is a matched subspace '
              r'detector ' + cite('scharf1994') + r' with the readings of the suspect as the interference subspace; '
              r'what is new is the proof that its power is the best possible uniformly over the faults, and its '
              r'link to the physics of the aquifer through the kernels of Proposition 1, which tell before any storm '
              r'which sensor can be a witness of which event.'))
    add(('p', r'Banks of filters that switch between models ' + cite('alspach1972', 'blom1988', 'barshalom2001') +
              r' and filters robust to outliers ' + cite('masreliez1977', 'agamennoni2012') + r' are the two '
              r'practical answers to anomalies in a filter. The triage filter is a bank of hypotheses with a common '
              r'Kalman filter: every candidate costs one column of innovation signatures (Eq. [[innovsig]]), and an '
              r'accepted anomaly is removed exactly by Lemma 1, so that the bank never grows with the number of '
              r'anomalies already found. Theorem 5(iii) states the price of robustness without diagnosis: a filter '
              r'that clips its innovations is protected against spikes but cannot follow a true change of a constant '
              r'faster than a limit fixed by its gains, and the stormy year shows that this limit is days to weeks '
              r'for a realistic abstraction step. The inflated filter is the opposite compromise. It is honest on '
              r'average because it expects jumps all the time, and pays with an error of the abstraction ' +
              pc(yp['rmse'][ii][3][ia] / yp['rmse'][it][3][ia] - 1, 0) + r' above that of the triage filter with '
              r'the four piezometers and ' + pc(yd['rmse'][ii][3][ia] / yd['rmse'][it][3][ia] - 1, 0) + r' above it '
              r'with the design network.'))
    TD = {n['name']: n for n in R['tolerance']['net']}['design']
    CS = {c['name']: c for c in R['misspec']['case']}
    dlow = CS['diffusivity -30%']
    NUM = ['no', 'one', 'two', 'three', 'four', 'five', 'six']
    iP1, iG = TD['sensors'].index('P1'), TD['sensors'].index('G')
    assert TD['kstar'] == [1, 4, 1] and dlow['rho'][2] > 2.5 and dlow['size_th'][2] > 0.4
    assert TD['kset'][1] == [iP1 + 1, iG + 1] and TD['zk'][2][0] < R['tolerance']['z95'] < TD['zk'][1][0]
    add(('p', r'Theorem 4 and Proposition 3 remove two assumptions on which the other statements rest. The '
              r'theory of analytical redundancy ' + cite('chow1984') + r' asks which failures can be isolated, '
              r'usually one at a time. Sensors that share a logger, a cable, a power supply or a well head that '
              r'the storm floods fail together, and Theorem 4 bounds the information that such a common cause '
              r'removes by the cosines between the whitened readings of the sensors, which are known before the '
              r'data. In the design network every event survives the fault of any one sensor and the drought that '
              r'of any ' + NUM[TD['kstar'][1]] + r', but the storm is lost to a joint fault of the tide gauge and '
              r'the nearest piezometer, whose cosine is ' + f(TD['c'][iP1][iG], 2) + r'. The two are '
              r'nearly one sensor for a storm, and should not share a logger. Proposition 3 drops the assumption '
              r'that the normal model is right. A size of 5% is a property of the model, not of the alarm: with a '
              r'diffusivity 30% lower than the analyst’s, the alarm of an abstraction step rings in ' +
              pc(dlow['size_th'][2], 0) + r' of the quiet windows. The proposition turns this into one number per alarm that '
              r'can be computed, and bounded over a range of models, before the storm season.'))
    add(('p', r'In hydrology, the response of aquifers to the sea has been written for tides ' +
              cite('townley1995', 'jiao1999', 'li2001') + r' and simulated for storm surges, where the interest is '
              r'in the salt that the surge brings ' + cite('yang2013', 'cardenas2015', 'paldor2021') + r'. '
              r'Proposition 1 and Corollary 1 give the part that matters for data assimilation: how far from the '
              r'sea a storm is visible at all, how much it says about the diffusivity, and that a clay cover never '
              r'makes it more visible. Groundwater droughts are usually described by indices ' +
              cite('bloomfield2013', 'vanloon2015') + r'; Eq. [[drought]] is the signature that a drought writes '
              r'into heads near the sea, where the fixed sea level pins the head and the drought is felt only '
              r'inland. The errors of head measurements are well documented ' + cite('post2013', 'rau2019') + r', '
              r'and screening of high-frequency environmental records is automated ' + cite('leigh2019') + r'; '
              r'Corollary 2 adds how long a drift of a given rate takes to become visible in a network, and Theorem '
              r'2 the probability that it is confused with a real change. Goal-oriented design of networks has '
              r'so far been aimed at the uncertainty of the goals ' + cite('zeqiraj2026') + r'; Theorem 3 adds a '
              r'second criterion, the ability of the network to confirm the events it reports.'))
    add(('h2', '#.#. Limits'))
    add(('p', r'The statements are exact for the linear-Gaussian model with jumps. Confined flow and the clay are '
              r'linear; a phreatic aquifer whose saturated thickness changes much during a drought is not, and a '
              r'surge that floods the land surface changes the boundary itself. The dictionary must contain the '
              r'shape of the anomalies: a storm that decays in five days is not the storm of two days of the '
              r'dictionary, and its residual after acceptance is a second, smaller anomaly. The remedy is to add a '
              r'few decay times to the dictionary, at the cost of more candidates; Theorem 3 needs no shape for '
              r'faults, because it removes every fault of the suspect. The amplitudes have Gaussian priors, which '
              r'give closed-form Bayes factors; heavier tails would change the factors but not the angles and '
              r'information that decide the error rates. The triage filter accepts one anomaly at a time and does '
              r'not revise an acceptance later; with a posterior threshold of ' + f(R['par']['triage_acc'], 2) +
              r' it accepted ' + str(yd['n_false']) + r' false anomalies in ' + str(R['par']['year']['twins']) +
              r' years in the design network, but a rule that also retracts acceptances would be needed where '
              r'anomalies are dense. Finally, the sea level, the recharge and the abstraction are lumped; a drought '
              r'that is stronger in one part of the aquifer, or several new wells, are other signatures with the '
              r'same theory. The upper bound of Theorem 4 is informative, below one, for ' +
              pc(min(n['inf_u'] for n in R['tolerance']['net']), 0) + r' to ' +
              pc(max(n['inf_u'] for n in R['tolerance']['net']), 0) + r' of the sets of two or more sensors of '
              r'the three networks, and the certificate of Corollary 5 can be far below the true tolerance (one '
              r'against ' + NUM[TD['kstar'][1]] + r' faulty sensors for the drought in the design network), so '
              r'the tolerance itself should be computed by enumeration where the network is small enough. '
              r'Proposition 3 holds the size of an alarm over a set of models, but the set is the analyst’s '
              r'choice; the cases of Section 8.9 change one property at a time, and a joint range can only raise '
              r'the threshold.'))
    add(('h2', '#.#. Consequences for monitoring'))
    add(('p', r'Six rules follow. First, every sensor that may report an event needs a witness for it, and '
              r'whether it has one is computed before the network is built: the information $I_\perp$ of Theorem 3 '
              r'for every event and every suspect. A sensor that is lonely for an event cannot confirm it, by any '
              r'method. Second, the witness of a storm is the sea itself: a tide gauge, or failing that a piezometer '
              r'within the witness radius of Eq. [[xw]], which is hundreds of metres in a phreatic aquifer. The '
              r'witness of an abstraction is a second piezometer near the well. Third, a single odd reading should '
              r'not be judged on its day: a spike and an offset are the same until the next reading (Corollary 3). '
              r'Fourth, a filter should not clip the innovations that inform constant unknowns, and should not '
              r'remove an event as a fault without a witness: the first is slowed by Theorem 5(iii), the second '
              r'erases the event from every goal by Theorem 5(ii). Fifth, the time to see a drift follows the cube '
              r'root of the noise variance over the squared rate, so a slow drift is best caught by a witness that '
              r'shares no fault with the logger: a manual dip reading, even monthly, is such a witness, and Theorem '
              r'3 applies to it unchanged. Sixth, sensors that may fail together are one sensor for the purpose of '
              r'witnessing: the cosines of Theorem 4 show which pairs must not share a logger, a cable or a well '
              r'head, and the thresholds of the alarms should be raised by Proposition 3(iii) to cover the range of '
              r'the diffusivity and of the noise of the sensors that the analyst cannot exclude.'))
    if FT:
        add(('p', FT.disc(R)))

    # ------------------------------------------------------------------------------------------- Conclusions
    add(('h', '#. Conclusions <<concl>>'))
    add(('p', r'TRIAGE-GO asks, for an aquifer and its network, which extreme events can be told from which sensor '
              r'faults, how fast, and what a wrong answer costs, and answers before any storm arrives.'))
    for t in (
            r'A storm writes into the heads a kernel whose peak and energy are bounded in closed form; beyond the '
            r'witness radius $\sqrt{\vartheta AD/\sigma}$ a piezometer does not see it, and a clay cover only lowers '
            r'its energy.',
            r'The Bayes factors of every event and every fault are computed by the Kalman filter itself, and an '
            r'accepted anomaly is removed exactly, without losing the evidence for the others.',
            r'Alarms on the normalized innovation square dilute slow events; matched scans over the dictionary do '
            r'not. Offsets and drifts cannot be found faster than a square law and a cube-root law.',
            r'The probability of confusing two anomalies is a closed-form function of one angle and one size, '
            r'and a spike and an offset are the same until the second reading.',
            r'The information about an event that survives every fault of a sensor is the information of the '
            r'other sensors; a test built on it keeps its level under any fault and no test does better. A lonely '
            r'sensor cannot confirm the events it reports.',
            r'Faults of several sensors at once lose a share of that information which lies between the largest '
            r'single share and a sum bounded by the cosines of the sensors; the number of joint faults that a '
            r'network tolerates is certified before the data.',
            r'Under a wrong normal model every alarm changes its size through one excess of variance, exact after '
            r'a spin-up with the wrong model; the largest excess over a set of models gives the threshold that '
            r'holds the size over the set.',
            r'An ignored fault leaks into every goal, an event read as a fault is erased, and a clipped filter '
            r'follows a change no faster than a speed limit known before the data.'):
        add(('b', t))
    dd = {d['type']: d for d in yd['detsum']}
    assert dd['surge']['found'] == 1 and dd['surge']['delay_median'] == 0
    assert dd['offset']['found'] == 1 and dd['offset']['delay_median'] <= 1
    add(('p', r'Over ' + str(R['par']['year']['twins']) + r' stormy years of a synthetic aquifer, the triage filter '
              r'had the smallest error of every goal; with a tide gauge and one witness piezometer it found every '
              r'storm on its first day, every offset of a piezometer by the next, and ' +
              pc(dd['Ejump']['found'], 0) + r' of the abstraction steps a median of ' +
              f(dd['Ejump']['delay_median'], 0) + r' days after the step, with intervals close to their nominal '
              r'coverage.' + (' ' + FT.concl(R) if FT else '')))

    # ------------------------------------------------------------------------------------------- declarations
    add(('h', 'CRediT authorship contribution statement'))
    add(('p', '**Dulian Zeqiraj:** Conceptualization, Methodology, Software, Formal analysis, Investigation, Data '
              'curation, Visualization, Writing – original draft, Writing – review & editing.'))
    add(('h', 'Declaration of competing interest'))
    add(('p', 'The author declares that they have no known competing financial interests or personal relationships '
              'that could have appeared to influence the work reported in this paper.'))
    add(('h', 'Declaration of generative AI and AI-assisted technologies in the writing process'))
    add(('p', 'During the preparation of this work the author used ' + ai_tool() + ' in order to ==author to '
              'specify: e.g. derive and check the statements, implement and test the code, run the analyses, prepare '
              'the figures and draft the text==. After using this tool, the author reviewed and edited the content '
              'as needed and takes full responsibility for the content of the publication.'))
    add(('h', 'Data availability'))
    add(('p', FT.data() if FT else
         'The MATLAB code of this paper, the synthetic results and the script that writes every number of the text '
         'are available at [https://github.com/dulianzeqiraj/triage-go](https://github.com/dulianzeqiraj/triage-go) ' +
         cite('code') + '. No field data were used.'))
    add(('h', 'Acknowledgements'))
    add(('p', (FT.ACK + ' ' if FT else '') + '==Author to complete.=='))
    add(('h', 'Funding'))
    add(('p', '==Author to confirm:== This research did not receive any specific grant from funding agencies in the '
              'public, commercial, or not-for-profit sectors.'))

    # ------------------------------------------------------------------------------------------- Appendix A
    add(('h', 'Appendix A. Computation'))
    add(('p', r'The transition matrix $\mathbf{F}$ and the process noise $\mathbf{Q}$ of one day are computed by the '
              r'block exponential of ' + cite_t('vanloan1978') + r'. The batch law of Eq. [[batch]] is accumulated '
              r'day by day: the rows $\mathbf{H}\mathbf{F}^{k}$, and the covariance of the process-noise part of the '
              r'data, whose blocks are $\mathbf{H}\mathbf{F}^{i-j}\mathbf{P}^{\xi}_{j}\mathbf{H}^{\top}$ with '
              r'$\mathbf{P}^{\xi}_{j}$ the accumulated process noise. Every probability of Sections <<triage>> to '
              r'<<cost>> uses only the Cholesky factor $\mathbf{L}$ of $\boldsymbol{\Sigma}$ and the whitened '
              r'signatures $\mathbf{L}^{-1}\mathbf{f}$; because $\mathbf{L}$ is lower triangular and the data are '
              r'ordered by day, the information after $n$ days is a partial sum of squares of one whitened '
              r'signature, so all window lengths are served by one factor. The noncentral chi-square laws are '
              r'evaluated as Poisson mixtures of incomplete gamma functions.'))
    add(('p', r'The triage filter runs the Kalman filter of the normal model ' + cite('kalman1960',
                                                                                         'anderson1979') +
              r' and, alongside it, the candidates of the dictionary. A candidate is a kind, a sensor for a fault, '
              r'and an onset within the last $L$ days ($L=' + str(R['par']['triage_L']) + r'$ for storms, spikes and '
              r'offsets, $' + str(R['par']['triage_Lslow']) + r'$ for droughts, abstraction steps and drifts). For '
              r'each candidate the filter carries the jump of the state $\mathbf{g}$ propagated to the current day, '
              r'its innovation signature $\mathbf{J}$ of Eq. [[innovsig]], the matched statistic $z$ and the '
              r'information $q$, and the inner products $\mathbf{Q}$ of the whitened signatures of all candidates. '
              r'Every day it (1) forecasts the state and the candidates and opens the candidates of the new day; '
              r'(2) adds the whitened innovation to $z$ and the outer products of the whitened innovation signatures '
              r'to $\mathbf{Q}$; (3) updates the state and the signatures with the gain; (4) computes the Bayes '
              r'factors of Proposition 2 and the posterior of every class, the sum over its candidates; (5) while '
              r'the largest posterior of a class exceeds ' + f(R['par']['triage_acc'], 2) + r', accepts the '
              r'candidate of largest posterior in that class, corrects the state and its covariance by Lemma 1(i), '
              r'and conditions the remaining candidates on it by Lemma 1(ii); (6) reports the goals with the '
              r'moments of the mixture of the normal model and the candidates. The cost per day is that of the '
              r'Kalman filter plus a number of operations proportional to the number of candidates times the size '
              r'of the state, and to the square of the number of candidates for $\mathbf{Q}$.'))
    MS = R['misspec']
    add(('p', r'Proposition 3(iv) needs the law of the residual of the window when the analyst has assimilated the '
              r'readings of the spin-up with a wrong normal model. Let the aquifer follow $\mathbf{F}_{*}$, '
              r'$\mathbf{Q}_{*}$ and $\mathbf{R}_{*}$, with the prior covariance $\mathbf{P}_{*}^{0}$, while the '
              r'analyst runs the Kalman filter of $\mathbf{F}$, $\mathbf{Q}$ and $\mathbf{R}$ with the gains '
              r'$\mathbf{K}_k$. The analysis $\hat{\mathbf{x}}_{k+1}=(\mathbf{I}-\mathbf{K}_k\mathbf{H})\mathbf{F}'
              r'\hat{\mathbf{x}}_k+\mathbf{K}_k\mathbf{y}_{k+1}$ is linear in the readings, which are linear in the '
              r'true state, so the pair $(\mathbf{x}_k,\hat{\mathbf{x}}_k)$ is Gaussian with mean zero and a '
              r'covariance $\boldsymbol{\Pi}_k$ that obeys'))
    add(('eq', 'augment', r'\boldsymbol{\Pi}_{k+1}=\mathbf{A}_k\boldsymbol{\Pi}_k\mathbf{A}_k^{\top}+\boldsymbol{\Xi}_k,\qquad '
                          r'\mathbf{A}_k=\begin{pmatrix}\mathbf{F}_{*}&\mathbf{0}\\ \mathbf{K}_k\mathbf{H}\mathbf{F}_{*}'
                          r'&(\mathbf{I}-\mathbf{K}_k\mathbf{H})\mathbf{F}\end{pmatrix},\qquad '
                          r'\boldsymbol{\Xi}_k=\begin{pmatrix}\mathbf{Q}_{*}&\mathbf{Q}_{*}\mathbf{H}^{\top}\mathbf{K}_k^{\top}\\ '
                          r'\mathbf{K}_k\mathbf{H}\mathbf{Q}_{*}&\mathbf{K}_k(\mathbf{H}\mathbf{Q}_{*}\mathbf{H}^{\top}'
                          r'+\mathbf{R}_{*})\mathbf{K}_k^{\top}\end{pmatrix},'))
    add(('p', r'from $\boldsymbol{\Pi}_0=\mathrm{diag}(\mathbf{P}_{*}^{0},\mathbf{0})$, because the true state moves by '
              r'$\mathbf{x}_{k+1}=\mathbf{F}_{*}\mathbf{x}_k+\boldsymbol{\xi}_k$ and the analysis by '
              r'$\hat{\mathbf{x}}_{k+1}=\mathbf{K}_k\mathbf{H}\mathbf{F}_{*}\mathbf{x}_k+(\mathbf{I}-\mathbf{K}_k'
              r'\mathbf{H})\mathbf{F}\hat{\mathbf{x}}_k+\mathbf{K}_k(\mathbf{H}\boldsymbol{\xi}_k+'
              r'\boldsymbol{\varepsilon}_{k+1})$, with independent noises of covariances $\mathbf{Q}_{*}$ and '
              r'$\mathbf{R}_{*}$. At the end of the spin-up the residual of the window is '
              r'$\boldsymbol{\Phi}_{*}\mathbf{x}-\boldsymbol{\Phi}\hat{\mathbf{x}}$ plus the true process and '
              r'reading noise of the window, so that $\boldsymbol{\Sigma}_{*}=[\boldsymbol{\Phi}_{*},-\boldsymbol{\Phi}]'
              r'\boldsymbol{\Pi}[\boldsymbol{\Phi}_{*},-\boldsymbol{\Phi}]^{\top}+\boldsymbol{\Sigma}_{\xi*}+\mathbf{I}_n'
              r'\otimes\mathbf{R}_{*}$, where $\boldsymbol{\Phi}_{*}$ and $\boldsymbol{\Sigma}_{\xi*}$ are those of '
              r'Eq. [[batch]] for the true model. When the true model is that of the analyst, the error '
              r'$\mathbf{x}-\hat{\mathbf{x}}$ has the covariance $\mathbf{P}_0$ of the filter and '
              r'$\boldsymbol{\Sigma}_{*}=\boldsymbol{\Sigma}$; the code reproduces $\boldsymbol{\Sigma}$ in this way '
              r'to a relative difference of ' + sci(MS['case'][0]['dSigma'], 1) + r'. The recursion costs one '
              r'product of matrices of order $2N$ per day of the spin-up.'))
    sec = [R[k]['seconds'] for k in ('kernels', 'detect', 'isolate', 'witness', 'cost', 'tolerance', 'misspec', 'exact')]
    yrs = [Y[k].get('seconds') for k in ('piezo', 'gauge', 'design')]
    add(('p', r'In GNU Octave 8.4 on one processor core, experiments E1 to E5 and E7 to E9 take ' +
              ', '.join(f(x, 0) for x in sec) + r' s, and a stormy year of the design network takes ' +
              (f(yrs[2] / R['par']['year']['twins'], 1) if yrs[2] else '==s==') + r' s for the four filters' +
              (FT.COST if FT else '') + r'. The code runs in MATLAB R2016b or later and in GNU Octave 7 or later and '
              r'needs no toolbox; every number of the text is written by the code into one results file, from '
              r'which the text is built.'))
    rows = [['tg_system', 'the daily system: normal model, event states, sensor states, spin-up analysis',
             'Section <<setting>>'],
            ['tg_dict, tg_window', r'signatures, batch law, whitened signatures', 'Eqs. [[eventsig]] to [[white]]'],
            ['tg_bayes, tg_priors', r'Bayes factors and posterior of the amplitude', 'Proposition 2'],
            ['tg_innov', 'Kalman filter with innovation signatures and daily NIS', 'Eq. [[innovsig]], Theorem 1'],
            ['tg_pmis, tg_ncx2cdf', 'misclassification of a pair; noncentral chi-square law', 'Theorems 1 and 2'],
            ['tg_triage', 'the triage filter', 'Section <<triage>>, Lemma 1'],
            ['tg_gauss, tg_truth', 'Kalman, inflated and clipped filters; twins of the stormy year', 'Theorem 5'],
            ['tg_exp_kernels', 'E1: kernels, bounds, cover, drought, Fisher information',
             'Proposition 1, Corollary 1, Fig. {{kernels}}'],
            ['tg_exp_detect', 'E2: identity, NIS laws, power, square and cube-root laws',
             'Theorem 1, Corollary 2, Fig. {{alarm}}'],
            ['tg_exp_isolate', 'E3: pairs, dictionary, spike against offset, angles',
             'Theorem 2, Corollary 3, Fig. {{isolate}}'],
            ['tg_exp_witness', 'E4: identity, fault-proof test, bound, design',
             'Theorem 3, Corollary 4, Fig. {{witness}}'],
            ['tg_exp_cost', 'E5: biases and coverage of wrong triages', 'Theorem 5, Fig. {{cost}}'],
            ['tg_exp_year', 'E6: the stormy year, four filters, three networks', 'Fig. {{year}}'],
            ['tg_tolerance, tg_exp_tolerance', 'E7: shares lost to several faulty sensors, sandwich, '
             'fault tolerance, twins', 'Theorem 4, Corollary 5, Fig. {{tolerance}}'],
            ['tg_exp_misspec', 'E8: wrong normal models: augmented recursion, sizes and powers, twins',
             'Proposition 3, Fig. {{misspec}}'],
            ['tg_exp_exact', 'E9: Bayes factors and the corrected filter against batch densities and augmented '
             'filters', 'Proposition 2, Lemma 1, Table {{verif}}'],
            ['tg_collect, tg_figs', 'results file of the text; figures', '']]
    if FT:
        rows.insert(-1, ['tg_fk_system, tg_exp_fk', 'the Fushë-Kuqe application (needs the field files)',
                         'Section <<field>>, Figs. {{fkmap}} and {{fkdesign}}'])
    add(('cap', 'Table {{code}}. Functions of the MATLAB code and the statements they compute or verify.'))
    add(('table', ['Function', 'Computes', 'Statements'], rows, [3.6, 7.6, 5.4], 9.5))

    # ------------------------------------------------------------------------------------------- Appendix B
    add(('h', 'Appendix B. Notation'))
    add(('p', r'Bold lower-case letters are vectors and bold capitals matrices; a subscript $k$ counts days and '
              r'$i$ sensors. Table {{notation}} lists the symbols in the order in which they appear. Two letters '
              r'keep their customary meaning in two places: $S$ is the storage coefficient in Section 3 and a set of '
              r'sensors from Section 6 on, and $\lambda$ with a kind $j$ is a rate of anomalies, with a day $k$ a '
              r'noncentrality, and with a set $S$ or as $\lambda_{\min}$, $\lambda_{\max}$ an eigenvalue.'))
    nrows = [
        [r'$\mathbf{x}_k$, $\mathbf{F}$, $\mathbf{Q}$', 'State on day $k$; transition and process noise over a day',
         'Eq. [[normal]]'],
        [r'$\mathbf{y}_k$, $\mathbf{H}$, $\mathbf{R}=\mathrm{diag}(\sigma_i^{2})$',
         'Readings of day $k$; observation matrix; noise of the readings', 'Eq. [[normal]]'],
        [r'$m$, $n$, $\Delta t$', 'Readings a day; days in a window; one day', 'Section 2'],
        [r'$\eta$, $\zeta$, $\eta_0$, $E$', 'Anomalies of the sea level and of the recharge; offset of the sea '
                                           'level; unlicensed abstraction', 'Section 2'],
        [r'$\eta_{\mathrm{s}}$, $r$, $b_i$, $d_i$', 'Storm surge; recharge step; datum and drift rate of sensor '
                                                    '$i$ (zero in the normal model)', 'Section 2'],
        [r'$\mathbf{y}$, $\boldsymbol{\Sigma}$, $\mathbf{L}$, $\mathbf{r}$', 'Residuals of a window; their '
         'covariance; its Cholesky factor; whitened residuals', 'Eq. [[batch]]'],
        [r'$\mathbf{f}_{j,\tau}$, $\mathbf{e}_j$', r'Signature of anomaly $j$ with onset $\tau$; unit vector of '
                                                    r'the state that jumps', 'Eq. [[eventsig]]'],
        [r'$a$, $s_j^{2}$, $\lambda_j$, $p_{\mathrm{sp}}$', r'Amplitude; its prior variance; rate of kind $j$ a '
                                                            r'year; probability of a spike', 'Section 2'],
        [r'$\mathbf{u}$, $q$, $z$, $\psi$', 'Whitened signature; information; matched statistic; angle between '
                                            'two anomalies', 'Eq. [[white]]'],
        [r'$\gamma=\mathbf{v}^{\top}\mathbf{x}_k$', 'A goal', 'Section 2'],
        [r'$T$, $S$, $D$, $K(x,t)$', 'Transmissivity; storage coefficient; diffusivity; half-space kernel',
         'Eq. [[kernel]]'],
        [r'$A$, $\tau_s$, $\vartheta$, $t^{*}$', 'Impulse of a storm; its decay time; constant and time of the '
                                                 'peak of the kernel', 'Proposition 1'],
        [r'$\mu_j$, $a_j$, $c_0$', 'Capacities and rates of the clay compartments; leakage of the far face',
         'Proposition 1'],
        [r'$x_w$', 'Witness radius', 'Eq. [[xw]]'],
        [r'$o_{j,\tau}$, $B_{j,\tau}$, $\kappa_{j,\tau}$', 'Prior odds; Bayes factor; posterior variance of the '
                                                           'amplitude', 'Proposition 2'],
        [r'$\boldsymbol{\nu}_k$, $\mathbf{S}_k$, $\mathbf{K}_k$', 'Innovation of day $k$; its covariance; gain',
         'Section 4'],
        [r'$\mathbf{d}_k$, $\mathbf{G}_k$, $\mathbf{J}_k$', 'Innovation signature; effect of a unit anomaly on '
                                                             'the state; response of the analysis',
         'Eq. [[innovsig]], Lemma 1'],
        [r'$\epsilon_k$, $\lambda^{*}$', 'Normalized innovation square of day $k$; noncentrality for a given '
                                         'power', 'Theorem 1, Corollary 2'],
        [r'$\delta$, $P_{\mathrm{mis}}$', 'Size of the event in standard deviations; probability of confusing two '
                                          'anomalies', 'Theorem 2'],
        [r'$\mathbf{U}_i$, $\mathbf{P}_i$, $\mathbf{u}_{\perp}$, $I_{\perp}$', r'Whitened readings of sensor $i$; '
         r'projector on their range; the part of $\mathbf{u}$ and the information that survive its faults',
         'Theorem 3'],
        [r'$\mathbf{f}_O$, $\boldsymbol{\Sigma}_{OO}$', 'Signature and covariance of the other readings',
         'Eq. [[wit]]'],
        [r'$\ell(S)$, $\ell_i$', r'Share of $q$ lost to the faults of a set $S$ and of sensor $i$', 'Theorem 4'],
        [r'$c_{ij}$, $\mathbf{C}_S$, $\lambda_S$', r'Cosine between the readings of sensors $i$ and $j$; their '
                                                   r'matrix; smallest eigenvalue of $\mathbf{B}_S^{\top}\mathbf{B}_S$',
         'Theorem 4'],
        [r'$k^{*}$', 'Fault tolerance', 'Corollary 5'],
        [r'$\boldsymbol{\Sigma}_{*}$, $\mathbf{w}$, $\rho_{\mathbf{w}}$', 'True covariance of the residuals; '
         'direction of an alarm; excess of its standard deviation', 'Proposition 3'],
        [r'$\mathbf{k}_\gamma$, $g_A$', r'Gain of a goal; effect of a unit anomaly $A$ on the goal', 'Theorem 5'],
        [r'$\boldsymbol{\Pi}_k$, $\mathbf{A}_k$, $\boldsymbol{\Xi}_k$', 'Covariance, transition and noise of the '
         'true state and its estimate under a wrong model', 'Eq. [[augment]]'],
        [r'$\alpha$, $\beta$', 'Probabilities of a false alarm and of a miss', 'Theorem 1, Corollary 2'],
        [r'$z_{p}$, $\Phi$', r'Quantile $p$ of the standard normal law (as in $z_{1-\alpha}$) and its distribution '
                              r'function', ''],
    ]
    add(('cap', 'Table {{notation}}. Notation.'))
    add(('table', ['Symbol', 'Meaning', 'Defined in'], nrows, [4.4, 8.6, 3.6], 9.5))
    add(('refs',))
    return B
