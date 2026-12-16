"""YEARS-GO article, part D: the three errors of a deep agent and the clay salt in its window (Section 10), and
the discussion (Section 11)."""
from years_common import cite, cite_t, f, pc, sci, sig, thou

NUM = ['zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten', 'eleven',
       'twelve']


def w(n):
    return NUM[n] if 0 <= n < len(NUM) else str(n)


def pp(x, d=2):
    """A fraction as a percentage without the sign (for ranges)."""
    return f(100 * x, d)


def rng_pc(a, b, d=2):
    """A range of fractions as percentages: 0.63–0.82%."""
    return f(100 * a, d) + '–' + f(100 * b, d) + '%'


def part(R, s):
    B = []
    add = B.append
    Js = R['base']['Jstar']
    E9, E9b, E2 = R['E9'], R['E9b'], R['E2']
    T = E9['tab']
    # columns of E9: 0 true world, 1 N, 2 rep, 3 current reading, 4 seed, 5 approximation, 6 estimation,
    # 7 optimisation (world, includes the approximation for the delayed window), 8 se, 9 total, 10 se,
    # 11 total direct, 12 se direct, 13 R2 window, 14 R2 window+hidden, 15 last loss, 16 J world / J*
    cur = [r for r in T if r[3] == 1]
    truth = sorted([r for r in cur if r[0] == 1], key=lambda r: r[4])
    dele = next(r for r in T if r[3] == 0)
    phys = {N: sorted([r for r in cur if r[0] == 0 and int(r[1]) == N], key=lambda r: r[2]) for N in (120, 600, 2400)}

    def eopt(r):
        return r[7] - r[5]

    def eint(r):
        return r[9] - r[6] - r[7]

    def zint(r):                                   # interaction in standard errors (independent records)
        return eint(r) / (r[8] ** 2 + r[10] ** 2) ** 0.5

    FJ = E2['phys4']['F'] / Js
    floor = {N: FJ / N for N in (120, 600, 2400)}
    mest = {N: sum(r[6] for r in phys[N]) / 3 for N in (120, 600, 2400)}
    big = [r for r in cur if eopt(r) > 0.015]
    small = [r for r in cur if eopt(r) <= 0.015]
    ratio = {(int(r[1]), int(r[4])): r[12] / r[10] for r in cur}
    hiint = sorted(cur, key=eint)[-3:]
    rest = [r for r in cur if r not in hiint]
    worst = max(cur, key=lambda r: r[9])
    cert = E9['cert']
    ct = [c for c in cert if c[0] == 0]
    cd = next(c for c in cert if c[0] == 1)
    # E9b: the law of the clay salt in the window, and the agents in their training worlds
    ex = E9b['ex']
    r2w = [row[0] for row in E9b['r2']]
    r2s = [row[-1] for row in E9b['r2']]

    def at(x):
        return min(range(len(ex)), key=lambda i: abs(ex[i] / x - 1))

    mc = E9b['mc']
    nw = E9b['netw']                               # true, N, seed, opt, diff, R2, R2 hidden, white, slow
    dgood = [min(r[5] - r[7], r[5] - r[8]) for r in nw if r[3] <= 0.015]
    dgood_hi = [max(r[5] - r[7], r[5] - r[8]) for r in nw if r[3] <= 0.015]
    dbad = [max(r[5] - r[7], r[5] - r[8]) for r in nw if r[3] > 0.015]
    dbad_lo = [min(r[5] - r[7], r[5] - r[8]) for r in nw if r[3] > 0.015]
    hid = max(max(r[6] - r[5] for r in nw), max(r[14] - r[13] for r in cur))
    condO = R['E8b']['condO'][0]
    nreproduced = sum(1 for r in nw if abs(r[4]) < 1e-12)

    # ------------------------------------------------------------------------------------------- 10 Deep agents
    add(('h', '#. Three errors of a deep agent and their interaction <<s_deep>>'))
    add(('p', r'A deep agent can miss the optimal rule for three reasons: its class of networks may not contain that '
              r'rule (approximation), its data are finite (estimation), and its training may stop short of the best '
              r'member of the class (optimisation). These sources are usually separated in words and bounded only '
              r'in order of magnitude; on the test aquifer each of them is a number. Let an agent be trained in a world '
              r'$\hat\theta$, either the aquifer itself or a model fitted to its logs, over a class $\Pi$ of rules; let '
              r'$J_\theta$ be the cost in the world $\theta$, $J=J_{\theta_0}$ the cost on the aquifer, and '
              r'$\pi^{\Pi}_{\theta}$ the best rule of the class in $\theta$. The excess of the trained rule $\hat\pi$ '
              r'on the aquifer then splits exactly into four terms,'))
    add(('eq', 'three', r'J(\hat\pi)-J^{*}=E_{\mathrm{app}}+E_{\mathrm{est}}+E_{\mathrm{opt}}+E_{\mathrm{int}},'))
    add(('stmt', '', r'with'))
    add(('eq', 'errs', [r'E_{\mathrm{app}}=J(\pi^{\Pi}_{\theta_0})-J^{*},\qquad E_{\mathrm{est}}=J(\pi^{\Pi}_{\hat\theta})-'
                        r'J(\pi^{\Pi}_{\theta_0}),\qquad E_{\mathrm{opt}}=J_{\hat\theta}(\hat\pi)-J_{\hat\theta}(\pi^{\Pi}_'
                        r'{\hat\theta}),',
                        r'E_{\mathrm{int}}=\big[J(\hat\pi)-J(\pi^{\Pi}_{\hat\theta})\big]-\big[J_{\hat\theta}(\hat\pi)-'
                        r'J_{\hat\theta}(\pi^{\Pi}_{\hat\theta})\big].']))
    add(('p', r'The first three terms are the approximation, estimation and optimisation errors. The fourth, the '
              r'interaction, is what the other three miss: how much more, or less, the agent’s departure from the '
              r'best rule of its world costs on the aquifer than in that world. It vanishes when the agent is trained '
              r'on the aquifer itself. All four terms can be computed. The approximation and estimation errors are '
              r'costs of linear rules and follow from Riccati and Stein equations. The optimisation error and the '
              r'total are excess costs of a network; Theorem 1 turns them into means of $W_\theta(q_t+K_\theta\hat z^{\theta}_{t|t})^{2}$ '
              r'along simulated records, in the training world and on the aquifer. This is the certificate of '
              r'Corollary 1(c), read with the filter and gain of the world concerned.'))
    add(('p', r'Each agent is a network with one hidden layer of 16 units and a linear skip (a linear path from '
              r'the inputs to the output that bypasses the hidden layer),'))
    add(('eq', 'net', r'q_t=w^{\top}x_t+c_0+v^{\top}\tanh(Ux_t+\beta),'))
    add(('stmt', '', r'where $x_t$ is the window of four past rates and the current and four past readings, each '
              r'divided by its standard deviation in the logs.'))
    add(('p', r'This input contains the exact window of Theorem 6, so the skip alone can represent the optimal rule '
              r'of every world in the model class, and $E_{\mathrm{app}}=0$. One further agent reads the four past rates and the four past '
              r'readings but not the current one, as for a decision taken before the reading of the month; its class contains the best rule '
              r'of this kind (Theorem 6c), and its approximation error is the ' + pc(dele[5], 2) + r' found in Section '
              r'<<s_window>>. Networks with one hidden layer can approximate any continuous rule on a compact set if '
              r'they are wide enough ' + cite('hornik1991') + r'; here it is the inputs, not the width, that set the '
              r'approximation error. Each agent started with the skip at zero and small random weights in the hidden '
              r'layer. It was trained in its world by back-propagation through time ' + cite('werbos1990') + r', '
              r'which carries the gradient of the cost backwards through the months of a simulated record. Training '
              r'took 3000 steps of adaptive moment estimation (Adam, a gradient method that adapts the step to each '
              r'weight) on the exact gradient of the mean cost of 64 simulated records of 240 months. Each record '
              r'starts from a random state with empty windows and is scored after its first 60 months; the step size '
              r'falls from $3\times10^{-3}$ to $3\times10^{-5}$ along a cosine curve, and the gradient is rescaled '
              r'whenever its norm exceeds 50. The training worlds were the aquifer itself (three seeds) and the '
              r'physical model phys4 fitted by maximum likelihood to 10, 50 and 200 years of logs of careful operators '
              r'(three independent logs for each length). Every agent was then scored on 64 records of 4200 months, '
              r'after a discarded burn-in of 200 months, in its training world and on the aquifer.'))
    zt = max(abs(zint(r)) for r in truth)
    add(('p', r'Table {{tdeep}} and Fig. {{fdeep}}a give the four terms. The three agents trained on the aquifer '
              r'itself stopped ' + rng_pc(min(r[7] for r in truth), max(r[7] for r in truth)) + r' above $J^{*}$ '
              r'according to the certificate in training, and ' + rng_pc(min(r[9] for r in truth), max(r[9] for r in truth)) +
              r' by an independent measurement on the aquifer; both estimate the same quantity with '
              r'independent noise, and they agree to within ' + f(zt, 1) + r' standard errors. Without the current reading the agent '
              r'cannot come closer than ' + pc(dele[5], 2) + r' to $J^{*}$, and training left it ' + pc(eopt(dele), 2) +
              r' above that limit. The estimation errors show the floor of Section <<s_years>> at work. Averaged over '
              r'the three logs, they were ' + pc(mest[120], 2) + r', ' + pc(mest[600], 2) + r' and ' + pc(mest[2400], 2) + r' after '
              r'10, 50 and 200 years, against ' + pc(floor[120], 2) + r', ' + pc(floor[600], 2) +
              r' and ' + pc(floor[2400], 2) + r' for $F/(NJ^{*})$, as expected for three draws '
              r'from a law as skewed as a weighted '
              r'chi-square. These errors do not come from the network: they belong to the logs, and no architecture can remove them. '
              r'The optimisation errors fell into two groups, ' + rng_pc(min(eopt(r) for r in small),
                                                                        max(eopt(r) for r in small)) +
              r' for ' + w(len(small)) + r' agents and ' + rng_pc(min(eopt(r) for r in big), max(eopt(r) for r in big)) +
              r' for the other ' + w(len(big)) + r'. The errors did not simply add. Their interaction was within the noise for '
              r'the agents trained on the aquifer, positive for all three agents whose world was fitted to ten years of logs (' +
              rng_pc(min(eint(r) for r in phys[120]), max(eint(r) for r in phys[120])) + r', at least ' +
              f(min(zint(r) for r in phys[120]), 1) + r' standard errors), and large for three of the four agents '
              r'with large optimisation errors (' + ', '.join(pc(eint(r), 2) for r in sorted(hiint, key=eint)[:-1]) +
              r' and ' + pc(eint(sorted(hiint, key=eint)[-1]), 2) + r'). The worst agent, trained in a model fitted to ' +
              str(int(worst[1]) // 12) + r' years of logs, had an estimation error of ' + pc(worst[6], 2) +
              r' and an optimisation error of ' + pc(eopt(worst), 2) + r', yet lost ' + pc(worst[9], 2) + r' on the '
              r'aquifer, ' + f(worst[9] / (worst[6] + eopt(worst)), 1) + r' times their sum: its departure from the '
              r'best rule of its world was cheap in that world but dear on the aquifer.'))
    rr = [ratio[k] for k in ratio if (k[0], k[1]) not in {(int(r[1]), int(r[4])) for r in hiint}]
    rh = [ratio[(int(r[1]), int(r[4]))] for r in hiint]
    td = truth[0]
    add(('p', r'The certificate is also the cheaper measurement. For ' + str(len(rr)) + r' of the ' + str(len(cur)) +
              r' agents with the current reading, its standard error on the aquifer was ' + f(min(rr), 0) + r'–' +
              f(max(rr), 0) + r' times smaller than that of the direct difference between the agent’s mean cost '
              r'and $J^{*}$ on the same records; to match its precision, the direct difference would need ' +
              thou(round(min(rr) ** 2, -2)) + r'–' + thou(round(max(rr) ** 2, -2)) + r' times more simulated months. '
              r'For the three agents with the largest interactions the factor was ' +
              f(min(rh), 1) + r'–' + f(max(rh), 1) + r'. For one agent trained on the aquifer, the direct difference '
              r'even had the wrong sign: ' + f(100 * td[11], 2) + r'$\pm$' + f(196 * td[12], 2) + r'% against a '
              r'certified ' + f(100 * td[9], 2) + r'$\pm$' + f(196 * td[10], 2) + r'% (95%). During training (Fig. '
              r'{{fdeep}}b) the certificate fell from ' + rng_pc(min(c[2] for c in ct), max(c[2] for c in ct), 1) +
              r' after ' + str(E9['cert_steps'][0]) + r' steps to ' + rng_pc(min(c[-1] for c in ct),
                                                                          max(c[-1] for c in ct)) +
              r' after ' + str(E9['cert_steps'][-1]) + r'; for the agent without the current reading it fell from ' +
              pc(cd[2] - dele[5], 1) + r' to ' + pc(cd[-1] - dele[5], 1) + r' above the best rule of its class. '
              r'The certificate requires a model of the world in which it is read, and a simulator provides one.'))
    rows = []
    for r in truth + [dele] + phys[120] + phys[600] + phys[2400]:
        if r[0] == 1:
            world, run = 'Aquifer', ('d' if r[3] == 0 else str(int(r[4])))
        else:
            world, run = f'{int(r[1]) // 12} years', str(int(r[2]))
        m = next((x for x in nw if int(x[0]) == int(r[0]) and int(x[1]) == int(r[1]) and int(x[2]) == int(r[4])),
                 None) if r[3] == 1 else None
        rows.append([world, run, '0' if abs(r[5]) < 1e-12 else f(100 * r[5], 2),
                     '0' if abs(r[6]) < 1e-12 else f(100 * r[6], 2), f(100 * eopt(r), 2), f(100 * eint(r), 2),
                     f(100 * r[9], 2) + ' ± ' + f(196 * r[10], 2), f(100 * r[11], 2) + ' ± ' + f(196 * r[12], 2),
                     '–' if m is None else f(m[5], 3), '–' if m is None else f(m[5] - m[7], 3)])
    add(('cap', r'Table {{tdeep}}. The errors of deep agents (% of $J^{*}$, Eq. [[three]]) by training world and '
                r'run: approximation, estimation, optimisation and interaction; the total excess on the aquifer by the '
                r'certificate and by the direct difference of costs ($\pm1.96$ standard errors); the share $R^{2}$ of '
                r'the variance of the filtered clay salt of the training world explained by the window, and its '
                r'difference $\Delta R^{2}$ from the share left by a white departure of the same excess. Run d reads the four past rates and '
                r'the four past readings, but not the current reading.'))
    add(('table', [r'World', r'Run', r'Approx.', r'Estim.', r'Optim.', r'Interact.', r'Certificate', r'Direct',
                   r'$R^{2}$', r'$\Delta R^{2}$'], rows, [1.9, 1.0, 1.4, 1.3, 1.3, 1.5, 2.3, 2.6, 1.3, 1.5], 9,
         [('', 2), ('Errors (% of $J^{*}$)', 4), ('Excess on the aquifer (%)', 2), ('Clay salt', 2)]))

    add(('h2', '#. The clay salt in the window of an imperfect rule'))
    i6, i4, i3, i2 = at(1e-6), at(1e-4), at(1e-3), at(1e-2)
    add(('p', r'Behind the optimisation error lies a question: how does a network hold the hidden clay salt? On the '
              r'records of a belief rule, the window carries the filtered clay salt exactly (Theorem 6b). How quickly '
              r'is that knowledge lost when the rule departs from a belief rule? Let $q_t=-K\hat z_{t|t}+u_t$, with $u_t$ a '
              r'stationary Gaussian departure independent of the forcing and of the noise of the readings, so that '
              r'the excess is $W\,\mathbb{E}u_t^{2}$ (Theorem 1). The share $R^{2}$ of the variance of the filtered '
              r'clay salt explained by the best linear function of the window then follows exactly from the '
              r'stationary covariance of the aquifer, the filter, the window and $u_t$, which solves one Stein equation. A Monte '
              r'Carlo check over ' + thou(E9b['mc_T']) + r' months gave ' + f(mc[0][1], 3) + r' and ' + f(mc[1][1], 3) +
              r' against the exact ' + f(mc[0][2], 3) + r' and ' + f(mc[1][2], 3) + r', at an excess of ' + pc(E9b['mc_ex'], 1) + r'. The loss '
              r'is fast. A white departure, uncorrelated from month to month, that costs one part in a million of $J^{*}$ leaves $R^{2}=' +
              f(r2w[i6], 4) + r'$; one that costs 0.01% leaves ' + f(r2w[i4], 3) + r', 0.1% leaves ' + f(r2w[i3], 3) +
              r' and 1% leaves ' + f(r2w[i2], 3) + r'. A slow departure, an autoregression with coefficient 0.99, '
              r'keeps a little more: ' + f(r2s[i6], 5) + r', ' + f(r2s[i4], 3) + r', ' + f(r2s[i3], 3) + r' and ' +
              f(r2s[i2], 3) + r'. The window recovers the clay salt by inverting the matrix $O_c$ from the '
              r'proof of Theorem 6b, and any departure of the rates passes '
              r'through the same inverse. A rule within 1% of the optimum can therefore hold ' +
              ('a quarter' if 0.22 < 1 - r2w[i2] < 0.28 else pc(1 - r2w[i2], 0)) + r' less of the clay salt in its '
              r'window than the optimal rule. What a window carries about a slow hidden state is a property of the rule '
              r'that wrote the records, not of the window itself.'))
    add(('p', r'Measured against this law, the agents split cleanly into two groups (Fig. {{fdeep}}c). The evaluation in '
              r'the training world was rerun with the seeds of the experiment, which reproduced every certificate exactly (' +
              (r'all ' + w(len(nw)) if nreproduced == len(nw) else w(nreproduced) + r' of ' + w(len(nw))) +
              r'), and the share of that world’s clay salt held in the '
              r'window was compared with the law for the same world at the same excess. Each of the ' + w(len(dgood)) +
              r' agents with small optimisation errors kept more clay salt in its window than a white or '
              r'slow departure of equal cost would leave, by ' + f(min(dgood), 3) + r' to ' + f(max(dgood_hi), 2) +
              r' in $R^{2}$; each of the ' + w(len(dbad)) + r' with large errors kept less, by ' +
              f(-max(dbad), 2) + r' to ' + f(-min(dbad_lo), 2) + r'. The hidden layer added at most ' + f(hid, 2) +
              r' to $R^{2}$, so no agent rebuilt the clay salt from its window through a non-linear feature. The agents that '
              r'trained well learnt rates that carry the clay salt, as the optimal rates do. Those that stalled '
              r'learnt rates that hide it, and their windows hold less about the slowest state of the aquifer than '
              r'chance departures of equal cost would leave. On the aquifer, ' + w(len(hiint)) + r' of these ' + w(len(dbad)) + r' agents '
              r'had the largest interactions. For two-layer networks fitted to a fixed distribution of inputs, stochastic '
              r'gradient descent in the mean-field limit, where the number of hidden units tends to infinity, follows '
              r'dynamics that reach near-optimal networks in '
              r'several problems ' + cite('mei2018') + r'. A pumping agent, by contrast, writes the records that it reads, and the '
              r'law above shows how its own departures can strip from those records the information it needs. The share of '
              r'the hidden state kept in the window, measured against such a chance departure, is a '
              r'diagnostic of training that any simulator can compute.'))
    add(('img', 'fdeep', 16.5))
    add(('cap', r'Fig. {{fdeep}}. Three errors of deep agents (Section <<s_deep>>). (a) Estimation and optimisation '
                r'errors of the agents with the current reading, trained on the aquifer (truth) or on the physical '
                r'model fitted to 10, 50 and 200 years of logs, and their excess on the aquifer measured by the '
                r'certificate (circles, 95% intervals); the gap between a circle and the top of its bar is the '
                r'interaction. (b) Certificate in the training world as training proceeds, for the three agents trained on '
                r'the aquifer and, less its approximation error of ' + pc(dele[5], 2) + r', for the agent without the '
                r'current reading. (c) Share $R^{2}$ of the variance of the filtered clay salt that each agent keeps in '
                r'its window in its training world, minus the share kept by a white (filled) or slow (open) departure '
                r'from the optimal rule with the same excess, plotted against the optimisation error (% of $J^{*}$).'))

    # ------------------------------------------------------------------------------------------- 11 Discussion
    p4, p8 = E2['phys4'], E2['phys8']
    ty = E2['tab']
    timid = next(r for r in ty if abs(r[0] - 0.4) < 1e-9 and abs(r[1] - 0.1) < 1e-9)
    nets = {n['name']: n for n in R['E5']['nets']}
    toe = nets['toe reading logged (sd 0.1)']
    piez = nets['clay piezometer: salt in the clays (sd 0.05)']
    E6, E6o, E7, E8 = R['E6'], R['E6o'], R['E7'], R['E8']
    g1 = [r for r in E6['sweep'] if r[0] == 1]
    base = next(r for r in g1 if abs(r[1] - 0.995) < 1e-9)
    last = E6o['Nerr'][-1]
    tdr = [last[k] / last[0] for k in (4, 5, 6)]
    t7 = {round(r[0], 6): r for r in E7['tab']}
    fir_rel = [None if x is None else (x - Js) / Js for x in E8['fir_opt']]
    L1 = next(i + 1 for i, x in enumerate(fir_rel) if x is not None and x < 0.01)
    p50 = phys[600]
    add(('h', '#. Discussion <<s_disc>>'))
    add(('h2', '#. What the logs can and cannot teach'))
    add(('p', r'A good rule takes decades of records to learn. Even with the physics of phys4, a learner needs ' +
              f(p4['years1'], 1) + r' years of logs written by careful operators to come within 1% of the optimum, '
              r'and ' + f(p8['years1'], 1) + r' if four further coefficients are free (Section <<s_years>>). The floor applies to every learner of a regular family. The deep agents of '
              r'Section <<s_deep>>, trained in fitted models, sat on it: their '
              r'estimation errors matched the floor, and all they lost beyond it was lost in training or through the '
              r'interaction of training with the error of the fitted model. Agents trained in a '
              r'model fitted to 50 years of logs lost ' + rng_pc(min(r[9] for r in p50), max(r[9] for r in p50)) +
              r' on the aquifer. A utility has two ways to shorten the wait: richer records, such as a well that '
              r'monitors the toe and halves the years to ' + f(toe['years1'], 1) + r' (Table {{tnet}}), and '
              r'more informative operation.'))
    eq2 = next(r for r in R['E4']['eq'] if abs(r[0] - 0.02) < 1e-9)
    add(('p', r'The cheapest experiment is to detune the operators’ gain. This lowers the floor by an amount that '
              r'scales with the square root of its cost, whereas a planned perturbation reduces it only in proportion '
              r'to what it costs (Theorem 3). Spending an extra 2% of $J^{*}$ on the steepest '
              r'detuning cuts the years from ' +
              f(R['E4']['years1'], 1) + r' to ' + f(eq2[3], 1) + r'; spending the same on a white perturbation cuts '
              r'them only to ' + f(eq2[4], 1) + r' (Table {{tcover}}). Even so, the years respond slowly: halving '
              r'them, to ' + f(timid[3], 1) + r', requires operators so timid ($g=0.4$) that they lose ' +
              pc(timid[2], 0) + r' of $J^{*}$ while they operate (Table {{tyears}}). The coverage measures of offline '
              r'learning place these very logs last (Section <<s_cover>>), because they look in the logs for the '
              r'actions of the optimal rule, while a parametric learner needs logs that expose the parameters on '
              r'which that rule depends. The same reasoning underlies '
              r'identification for control, where an experiment is judged by the cost of the controller it produces '
              + cite('gevers1986', 'hjalmarsson2005') + r', and the least costly identification '
              r'experiment ' + cite('bombois2006') + r'; Theorem 3 supplies, to leading order, the exchange rate '
              r'between cost and information for operation from records.'))
    add(('p', r'Pumping rates should be logged together with the readings. Each past rate records, in one number, '
              r'the belief that set it, so four past rates and four readings carry the filtered clay salt exactly on the records of a belief rule, and less of it '
              r'when the operators add unplanned variation (Section <<s_deep>>). Without rates, a rule needs ' +
              str(L1) + r' readings to come within 1% of the optimum (Section <<s_window>>). Logs that keep the '
              r'readings but drop the rates throw away the most informative trace of the clays that they hold.'))
    add(('p', r'Other quantities cannot be learnt from the logs in any useful time. Valuing the operators’ rule to $\pm1$% '
              r'takes ' + thou(base[7]) + r' years of logs model-free and ' + thou(base[8]) + r' with the physics '
              r'(Section <<s_critic>>), ' + f(base[7] / base[9], 0) + r' times longer than controlling to within 1%. The '
              r'chloride level exceeded in 1% of the months takes ' + f(t7[0.01][5], 0) + r' years model-free and ' +
              f(t7[0.01][6], 0) + r' with the physics (Section <<s_tail>>). The risk of a dry decade cannot be '
              r'learnt model-free from the logs of a normal climate at all; with the physics, $\pm10$% takes ' +
              thou(R['E7']['ydry'][0]) + r' years of logs. Such quantities must come from physics constrained by data '
              r'that the logs lack: pumping and tracer tests, cores and piezometers in the clays, '
              r'records of past droughts. Because independent data add to the information $I$, the floor puts a price on each '
              r'such source in the unit of this paper, the years of logs that it saves. Not every source repays its '
              r'cost. A piezometer that reads the clay salt directly saves only ' + f(base_y1(R) - piez['years1'], 1) +
              r' years (Table {{tnet}}), since such a reading adds little information on the coefficients that set the '
              r'floor: $F$ falls only from ' + f(nets['head + sentinel chloride (baseline)']['F'], 3) + r' to ' +
              f(piez['F'], 3) + r'.'))
    add(('p', r'An agent can be certified before it pumps. The certificate gives the excess of any trained rule '
              r'in the simulator used to train it. On the aquifer it was ' + f(min(rr), 0) + r'–' + f(max(rr), 0) +
              r' times more '
              r'precise than a comparison of costs for ' + str(len(rr)) + r' of the ' + str(len(cur)) + r' agents with the '
              r'current reading, and when it is read on the best available model of '
              r'the aquifer it reveals the interaction, which training itself cannot see (Section <<s_deep>>).'))
    add(('h2', '#. What the results mean for training agents'))
    add(('p', r'The slowest task for an agent is to value a rule, and the mixing time does not measure how slow it is. '
              r'The variance of a critic learnt from one record is set by the load of the cost on the slow modes '
              r'of the closed loop (Theorem 4). '
              r'Finite-time bounds for temporal-difference learning on one trajectory pay for the mixing time of the '
              r'chain ' + cite('levin2017') + r', roughly the time it needs to forget its starting state, and for the '
              r'conditioning of the features. Least-squares temporal differences '
              r'removes the second charge exactly, because it is invariant to the basis of the features, whereas averaged temporal differences '
              r'paid ' + f(tdr[0], 1) + r' to ' + f(tdr[2], 0) + r' times more (Section <<s_critic>>). The empirical '
              r'estimators on which model-free critics are built are efficient only when nothing is known about the '
              r'transitions ' + cite('greenwood1995') + r'. The physics is such knowledge, yet even with it valuing takes ' +
              thou(base[8]) + r' years: '
              r'an error in the parameters spoils a value at first order but the cost of control only at second order (Section '
              r'<<s_critic>>). For agents in slow environments, basis-invariant critics built on '
              r'features of the belief (the filtered state) are therefore requirements, not refinements.'))
    add(('p', r'An agent should be given its past rates, and no more readings than the order of the optimal rule. The exact window '
              r'holds four rates and four readings. A fifth reading adds nothing to the cost; a window that does not '
              r'match the order of the optimal rule can contain rules that are not minimal and that stall near the edge of '
              r'the stable set (Section <<s_land>>); and readings alone approach the optimum only geometrically. Choosing the '
              r'window is thus a question about the order of the optimal rule, which the '
              r'physics answers before any training starts.'))
    add(('p', r'On a window, small steps are safer than greedy improvement. In terms of the Youla parameter, which '
              r'describes all stabilising rules through one free stable transfer function, the closed loop is affine '
              r'and the cost convex ' + cite('youla1976') + r'. In terms of the coefficients of '
              r'a window neither holds, and Eq. [[winquad]] gives the exact form of the difference: a quadratic in the '
              r'coefficients whose matrix moves with the closed loop. On the exact window, gradient descent with a quasi-Newton finish reached '
              r'the optimum from every start, whereas the greedy step of policy iteration followed by a projection onto '
              r'the window left the stable set from every start (Proposition 3). Methods that move in small steps through '
              r'the space of rules inherit the first landscape; methods built on greedy improvement and projection '
              r'inherit the second.'))
    add(('p', r'Training is best judged by what it does to the slow state. The agents that stalled did more than stop early: '
              r'they learnt rates that hid the clay salt from their own windows, beyond what a chance departure of '
              r'the same cost would do (Section <<s_deep>>). Two quantities computed in the simulator, the certificate '
              r'and the share of the filtered hidden state held in the window, tell the two kinds of agent apart at no '
              r'extra cost. A training method for slow environments can be assessed by these two measures first, and '
              r'by the cost it reaches only afterwards. Trained by a model-free method ' + cite('mnih2015') + r', the same '
              r'agents would add the variance of a critic (Theorem 4) '
              r'to an optimisation error that an exact gradient through a known simulator already leaves at ' +
              rng_pc(min(r[7] for r in truth), max(r[7] for r in truth)) + r'.'))
    add(('h2', '#. Limitations'))
    add(('p', r'The results are exact for a linear, Gaussian aquifer with a quadratic cost. A real coastal aquifer is '
              r'not linear: the wedge responds non-linearly to the head, and differences in density drive the flow ' +
              cite('werner2013') + r'. For such an aquifer, Theorem 1 holds for the dynamics linearised around a regime of operation. '
              r'Theorem 2 is local by construction and holds for any locally asymptotically normal model, that is, '
              r'any model whose log-likelihood ratio near the truth is close to a quadratic; what is lost is the exact '
              r'computation of $I$ and $G$ by Stein equations, which must be replaced '
              r'by simulation. Non-Gaussian forcing changes the information but not the structure of the floor. For '
              r'autoregressive–moving-average records the Gaussian law is the least favourable for the coefficients, '
              r'in the sense that it carries the least information about them, and under conditions on the law of the '
              r'innovations, adaptive estimators reach the larger information of other laws without knowing those laws ' +
              cite('kreiss1987') + r'.'))
    add(('p', r'The floor binds learners whose rules lie in a regular family that includes the optimal rules of '
              r'nearby aquifers, drawn from a model class that contains the truth. A misspecified class, one that '
              r'excludes the true aquifer, adds a bias that no length of logs removes. This bias '
              r'is not studied here; it is the price of the physics that saves the decades. The deep agents share '
              r'one architecture and were trained with an exact gradient through a known simulator, with three seeds on the aquifer and one '
              r'seed for each of the three logs behind each fitted world. Their numbers are measurements of these agents, not bounds for other networks, '
              r'which meet the floor only through the models in which they are trained. The landscape of Section <<s_land>> is exact in its quadratic form (Proposition '
              r'2) but numerical in its global part: 100 starts per window are evidence, not proof, that gradient '
              r'descent with a quasi-Newton finish reaches the optimum from every start.'))
    add(('p', r'The test aquifer has four states, and no field records were used. The computations grow with the order '
              r'of the model through Riccati and Stein equations of that order, and so does the exact window: '
              r'a model of $n$ states needs $n$ past rates and $n$ readings. For a large model of a real aquifer the '
              r'window is long, and the slow modes of the clays decide what it must keep. The obvious extension is a '
              r'reduced model of those modes, fitted to the logs of the site.'))
    return B


def base_y1(R):
    """Years for 1% with the baseline network (head + sentinel chloride)."""
    return next(n['years1'] for n in R['E5']['nets'] if n['name'] == 'head + sentinel chloride (baseline)')
