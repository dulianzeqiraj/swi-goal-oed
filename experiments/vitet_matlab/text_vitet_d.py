"""VITET-GO article, part D: the three errors of a deep agent and the clay salt in its window (Section 10), and
the discussion (Section 11)."""
from vitet_common import cite, cite_t, f, pc, sci, sig, thou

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
    add(('p', r'A deep agent is wrong for three reasons: its class of networks may not contain the right rule '
              r'(approximation), its data are finite (estimation), and its training stops short of the best rule '
              r'in the class (optimisation). The three are usually told apart in words and bounded in orders of '
              r'magnitude. On the test aquifer each of them is a number. Let an agent be trained in a world '
              r'$\hat\theta$, the aquifer itself or a model fitted to its logs, over a class $\Pi$ of rules; let '
              r'$J_\theta$ be the cost in the world $\theta$, $J=J_{\theta_0}$ the cost on the aquifer, and '
              r'$\pi^{\Pi}_{\theta}$ the best rule of the class in $\theta$. The excess of the trained rule $\hat\pi$ '
              r'on the aquifer splits exactly into four terms,'))
    add(('eq', 'three', r'J(\hat\pi)-J^{*}=E_{\mathrm{app}}+E_{\mathrm{est}}+E_{\mathrm{opt}}+E_{\mathrm{int}},'))
    add(('stmt', '', r'with'))
    add(('eq', 'errs', [r'E_{\mathrm{app}}=J(\pi^{\Pi}_{\theta_0})-J^{*},\qquad E_{\mathrm{est}}=J(\pi^{\Pi}_{\hat\theta})-'
                        r'J(\pi^{\Pi}_{\theta_0}),\qquad E_{\mathrm{opt}}=J_{\hat\theta}(\hat\pi)-J_{\hat\theta}(\pi^{\Pi}_'
                        r'{\hat\theta}),',
                        r'E_{\mathrm{int}}=\big[J(\hat\pi)-J(\pi^{\Pi}_{\hat\theta})\big]-\big[J_{\hat\theta}(\hat\pi)-'
                        r'J_{\hat\theta}(\pi^{\Pi}_{\hat\theta})\big].']))
    add(('p', r'The first three are the approximation, estimation and optimisation errors. The fourth, the '
              r'interaction, is what they leave out: how much more, or less, the departure of the agent from the best '
              r'rule of its world costs on the aquifer than in that world. It vanishes for an agent trained on the '
              r'aquifer itself. Every term can be computed. The approximation and estimation errors are costs of '
              r'linear rules, given by Riccati and Stein equations. The optimisation error and the total are excess '
              r'costs of a network, which Theorem 1 turns into means of $W_\theta(q_t+K_\theta\hat z^{\theta}_{t|t})^{2}$ '
              r'along simulated records, in the training world and on the aquifer: the certificate of Corollary 1(c), '
              r'read with the filter and the gain of the world in question.'))
    add(('p', r'Each agent is a network with one hidden layer of 16 units and a linear skip,'))
    add(('eq', 'net', r'q_t=w^{\top}x_t+c_0+v^{\top}\tanh(Ux_t+\beta),'))
    add(('stmt', '', r'where $x_t$ is the window of four past rates and the current and four past readings, each '
              r'divided by its standard deviation in the logs.'))
    add(('p', r'The window contains the exact window of Theorem 6, so the skip alone can represent the optimal rule '
              r'of every world of the model class, and $E_{\mathrm{app}}=0$. One more agent reads the four past rates and the four past '
              r'readings, without the current one, a decision taken before the reading of the month; its class contains the best such '
              r'rule (Theorem 6c), and its approximation error is the ' + pc(dele[5], 2) + r' of Section '
              r'<<s_window>>. Networks with one hidden layer approximate any continuous rule on a compact set if '
              r'they are wide enough ' + cite('hornik1991') + r'; here the inputs, not the width, decide the '
              r'approximation error. Each agent started with the skip at zero and small random weights in the hidden '
              r'layer, and was trained in its world by back-propagation through time ' + cite('werbos1990') + r': '
              r'3000 steps of adaptive moment estimation (Adam) on the exact gradient of the mean cost of 64 '
              r'simulated records of 240 months, which start from a random state with empty windows and are scored '
              r'after their first 60 months, with a step size that falls from $3\times10^{-3}$ to $3\times10^{-5}$ on '
              r'a cosine schedule and the gradient clipped at the norm 50. The worlds were the aquifer itself (three '
              r'seeds) and the physical model phys4 fitted by maximum likelihood to 10, 50 and 200 years of logs of '
              r'careful operators (three independent logs each). Every agent was scored on 64 records of 4200 months, '
              r'after 200 months of burn-in, in its training world and on the aquifer.'))
    zt = max(abs(zint(r)) for r in truth)
    add(('p', r'Table {{tdeep}} and Fig. {{fdeep}}a give the four terms. Trained on the aquifer itself, the three '
              r'agents stopped ' + rng_pc(min(r[7] for r in truth), max(r[7] for r in truth)) + r' above $J^{*}$ by '
              r'the certificate in training and ' + rng_pc(min(r[9] for r in truth), max(r[9] for r in truth)) +
              r' by the independent measurement on the aquifer; the two estimate the same number with independent '
              r'noise and agree to within ' + f(zt, 1) + r' standard errors. Without the current reading the agent '
              r'cannot come closer than ' + pc(dele[5], 2) + r' to $J^{*}$, and it stopped ' + pc(eopt(dele), 2) +
              r' above that. The estimation errors are the floor of Section <<s_years>> at work: their means over the '
              r'three logs, ' + pc(mest[120], 2) + r', ' + pc(mest[600], 2) + r' and ' + pc(mest[2400], 2) + r' after '
              r'10, 50 and 200 years, compare with ' + pc(floor[120], 2) + r', ' + pc(floor[600], 2) +
              r' and ' + pc(floor[2400], 2) + r' for $F/(NJ^{*})$, as they should for three draws from a law as '
              r'skewed as a weighted '
              r'chi-square. They are not the network’s: they belong to the logs, and no architecture removes them. '
              r'The optimisation errors fell into two groups, ' + rng_pc(min(eopt(r) for r in small),
                                                                        max(eopt(r) for r in small)) +
              r' for ' + w(len(small)) + r' agents and ' + rng_pc(min(eopt(r) for r in big), max(eopt(r) for r in big)) +
              r' for ' + w(len(big)) + r'. The errors did not add. The interaction was within the noise for the '
              r'agents trained on the aquifer, positive in all three agents trained on ten years of logs (' +
              rng_pc(min(eint(r) for r in phys[120]), max(eint(r) for r in phys[120])) + r', at least ' +
              f(min(zint(r) for r in phys[120]), 1) + r' standard errors), and large in three of the four agents '
              r'with the large optimisation errors (' + ', '.join(pc(eint(r), 2) for r in sorted(hiint, key=eint)[:-1]) +
              r' and ' + pc(eint(sorted(hiint, key=eint)[-1]), 2) + r'). The worst agent, trained on ' +
              str(int(worst[1]) // 12) + r' years of logs, had an estimation error of ' + pc(worst[6], 2) +
              r' and an optimisation error of ' + pc(eopt(worst), 2) + r', yet lost ' + pc(worst[9], 2) + r' on the '
              r'aquifer, ' + f(worst[9] / (worst[6] + eopt(worst)), 1) + r' times their sum: its departure from the '
              r'best rule of its world, cheap in that world, was dear on the aquifer.'))
    rr = [ratio[k] for k in ratio if (k[0], k[1]) not in {(int(r[1]), int(r[4])) for r in hiint}]
    rh = [ratio[(int(r[1]), int(r[4]))] for r in hiint]
    td = truth[0]
    add(('p', r'The certificate is also the cheaper measurement. For ' + str(len(rr)) + r' of the ' + str(len(cur)) +
              r' agents with the current reading, its standard error on the aquifer was ' + f(min(rr), 0) + r'–' +
              f(max(rr), 0) + r' times smaller than that of the direct difference between the mean cost of the agent '
              r'and $J^{*}$ on the same records, so that the direct difference would need ' +
              thou(round(min(rr) ** 2, -2)) + r'–' + thou(round(max(rr) ** 2, -2)) + r' times more simulated months '
              r'for the same precision; for the three agents with the largest interactions the factor was ' +
              f(min(rh), 1) + r'–' + f(max(rh), 1) + r'. For one agent trained on the aquifer the direct difference '
              r'even had the wrong sign, ' + f(100 * td[11], 2) + r'$\pm$' + f(196 * td[12], 2) + r'% against a '
              r'certified ' + f(100 * td[9], 2) + r'$\pm$' + f(196 * td[10], 2) + r'% (95%). During training (Fig. '
              r'{{fdeep}}b) the certificate fell from ' + rng_pc(min(c[2] for c in ct), max(c[2] for c in ct), 1) +
              r' after ' + str(E9['cert_steps'][0]) + r' steps to ' + rng_pc(min(c[-1] for c in ct),
                                                                          max(c[-1] for c in ct)) +
              r' after ' + str(E9['cert_steps'][-1]) + r', and for the delayed window from ' +
              pc(cd[2] - dele[5], 1) + r' to ' + pc(cd[-1] - dele[5], 1) + r' above the best rule of its class. '
              r'The certificate needs the model of the world in which it is read, which a simulator has.'))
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
                r'difference $\Delta R^{2}$ from a white departure of the same excess. Run d reads the four past rates and '
                r'readings, without the current reading.'))
    add(('table', [r'World', r'Run', r'Approx.', r'Estim.', r'Optim.', r'Interact.', r'Certificate', r'Direct',
                   r'$R^{2}$', r'$\Delta R^{2}$'], rows, [1.9, 1.0, 1.4, 1.3, 1.3, 1.5, 2.3, 2.6, 1.3, 1.5], 9,
         [('', 2), ('Errors (% of $J^{*}$)', 4), ('Excess on the aquifer (%)', 2), ('Clay salt', 2)]))

    add(('h2', '#. The clay salt in the window of an imperfect rule'))
    i6, i4, i3, i2 = at(1e-6), at(1e-4), at(1e-3), at(1e-2)
    add(('p', r'How a network holds the hidden clay salt is the question behind its optimisation error. On the '
              r'records of a belief rule the window carries the filtered clay salt exactly (Theorem 6b); how fast is '
              r'this lost when the rule departs from a belief rule? Let $q_t=-K\hat z_{t|t}+u_t$, with $u_t$ a '
              r'stationary Gaussian departure independent of the forcing and of the noise of the readings, so that '
              r'the excess is $W\,\mathbb{E}u_t^{2}$ (Theorem 1). The share $R^{2}$ of the variance of the filtered '
              r'clay salt that the best linear function of the window explains then follows exactly from the '
              r'stationary covariance of the aquifer, the filter, the window and $u_t$, one Stein equation; a Monte '
              r'Carlo check over ' + thou(400000) + r' months gave ' + f(mc[0][1], 3) + r' and ' + f(mc[1][1], 3) +
              r' against the exact ' + f(mc[0][2], 3) + r' and ' + f(mc[1][2], 3) + r' at an excess of 0.7%. The loss '
              r'is fast. A white departure that costs one part in a million of $J^{*}$ leaves $R^{2}=' +
              f(r2w[i6], 4) + r'$; one that costs 0.01% leaves ' + f(r2w[i4], 3) + r', 0.1% leaves ' + f(r2w[i3], 3) +
              r' and 1% leaves ' + f(r2w[i2], 3) + r'. A slow departure, an autoregression with the coefficient 0.99, '
              r'keeps a little more: ' + f(r2s[i6], 5) + r', ' + f(r2s[i4], 3) + r', ' + f(r2s[i3], 3) + r' and ' +
              f(r2s[i2], 3) + r'. The window recovers the clay salt by inverting the matrix $O_c$ of the '
              r'proof of Theorem 6b, and a departure of the rates passes '
              r'through the same inverse. A rule within 1% of the optimum can thus hold ' +
              ('a quarter' if 0.22 < 1 - r2w[i2] < 0.28 else pc(1 - r2w[i2], 0)) + r' less of the clay salt in its '
              r'window than the optimal rule: what a window carries about a slow hidden state is a property of the rule '
              r'that wrote the records, not of the window.'))
    add(('p', r'Against this law the agents split cleanly (Fig. {{fdeep}}c). The evaluation in the training world '
              r'was repeated with the seeds of the experiment, which reproduced every certificate exactly (' +
              (r'all ' + w(len(nw)) if nreproduced == len(nw) else w(nreproduced) + r' of ' + w(len(nw))) +
              r'), and the share of the clay salt of that world in the '
              r'window was set against the law of that world at the same excess. Each of the ' + w(len(dgood)) +
              r' agents with the small optimisation errors kept more of the clay salt in its window than a white or a '
              r'slow departure of the same cost would leave, by ' + f(min(dgood), 3) + r' to ' + f(max(dgood_hi), 2) +
              r' in $R^{2}$; each of the ' + w(len(dbad)) + r' agents with the large errors kept less, by ' +
              f(-max(dbad), 2) + r' to ' + f(-min(dbad_lo), 2) + r'. The hidden layer added at most ' + f(hid, 2) +
              r' to $R^{2}$: no agent rebuilt the clay salt from its window by a non-linear feature. The agents that '
              r'trained well learnt rates that carry the clay salt, as the optimal rates do; the agents that stalled '
              r'learnt rates that hide it, and their windows hold less about the slowest state of the aquifer than '
              r'chance departures of the same cost would leave. On the aquifer, ' + w(len(hiint)) + r' of these ' + w(len(dbad)) + r' agents '
              r'had the largest interactions. For two-layer networks fitted to a fixed distribution of inputs, stochastic '
              r'gradient descent in the mean-field limit follows a dynamics that reaches near-optimal networks in '
              r'several problems ' + cite('mei2018') + r'. A pumping agent writes the records that it reads, and the '
              r'law above shows how its own departures can remove from them the information it needs. The share of '
              r'the hidden state kept in the window, against a chance departure of the same cost, is a diagnostic of '
              r'training that any simulator can compute.'))
    add(('img', 'fdeep', 16.5))
    add(('cap', r'Fig. {{fdeep}}. Three errors of deep agents (Section <<s_deep>>). (a) Estimation and optimisation '
                r'errors of the agents with the current reading, trained on the aquifer (truth) or on the physical '
                r'model fitted to 10, 50 and 200 years of logs, and their excess on the aquifer measured by the '
                r'certificate (circles, 95% intervals); the gap between a circle and the top of its bar is the '
                r'interaction. (b) Certificate in the training world during training, for the three agents trained on '
                r'the aquifer and, less its approximation error of ' + pc(dele[5], 2) + r', for the agent without the '
                r'current reading. (c) Share $R^{2}$ of the variance of the filtered clay salt that each agent keeps in '
                r'its window in its training world, minus the share kept by a white (filled) or slow (open) departure '
                r'from the optimal rule of the same excess, against the optimisation error (% of $J^{*}$).'))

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
    add(('p', r'Learning a good rule from the logs takes decades. With the physics of phys4, a learner needs ' +
              f(p4['years1'], 1) + r' years of logs of careful operators for a rule within 1% of the optimum, and ' +
              f(p8['years1'], 1) + r' when four more coefficients are free (Section <<s_years>>). The floor binds '
              r'every learner of a regular family, and the deep agents of Section <<s_deep>>, trained in fitted '
              r'models, sat on it: their '
              r'estimation errors were the floor, and what they lost above it was lost in training and in its '
              r'interaction with the error of the fitted model. Trained in a '
              r'model fitted to 50 years of logs, they lost ' + rng_pc(min(r[9] for r in p50), max(r[9] for r in p50)) +
              r' on the aquifer. A utility can shorten the years in two ways: richer records, of which a well that '
              r'logs the toe halves them, to ' + f(toe['years1'], 1) + r' (Table {{tnet}}), and more informative '
              r'operation.'))
    eq2 = next(r for r in R['E4']['eq'] if abs(r[0] - 0.02) < 1e-9)
    add(('p', r'The cheapest experiment is a detuning of the operators’ gain. It lowers the floor in proportion to '
              r'the square root of its cost, a planned perturbation only in proportion to its cost (Theorem 3): '
              r'for an extra cost of 2% of $J^{*}$, the steepest detuning shortens the years from ' +
              f(R['E4']['years1'], 1) + r' to ' + f(eq2[3], 1) + r' and a white perturbation of the same cost only '
              r'to ' + f(eq2[4], 1) + r' (Table {{tcover}}). The years still fall slowly with the cost: to halve '
              r'them, to ' + f(timid[3], 1) + r', the operators must be so timid ($g=0.4$) that they lose ' +
              pc(timid[2], 0) + r' of $J^{*}$ while they operate (Table {{tyears}}). The coverage measures of offline '
              r'learning rank the same logs as the worst (Section <<s_cover>>). They ask whether the logs show what the '
              r'optimal rule does; a parametric learner needs logs that reveal what decides it. This is the logic of '
              r'identification for control, where the experiment is judged by the cost of the controller it leads '
              r'to ' + cite('gevers1986', 'hjalmarsson2005') + r', and of the least costly identification '
              r'experiment ' + cite('bombois2006') + r'; Theorem 3 gives its exchange rate, to leading order, for operation from '
              r'records.'))
    add(('p', r'The rates belong in the logs with the readings. A past rate is a reading of the belief that set it, '
              r'and four of them with four readings carry the filtered clay salt exactly on the records of a belief rule, and less of it '
              r'when the operators add unplanned variation (Section <<s_deep>>); readings alone need ' +
              str(L1) + r' for a rule within 1% of the optimum (Section <<s_window>>). Logs that keep the readings '
              r'and lose the rates lose the best sensor of the clays that they contain.'))
    add(('p', r'Some quantities the logs cannot teach in any useful time. Valuing the operators’ rule to $\pm1$% '
              r'takes ' + thou(base[7]) + r' years of logs model-free and ' + thou(base[8]) + r' with the physics '
              r'(Section <<s_critic>>), ' + f(base[7] / base[9], 0) + r' times longer than controlling to 1%; the '
              r'chloride level of the 1% months takes ' + f(t7[0.01][5], 0) + r' years model-free and ' +
              f(t7[0.01][6], 0) + r' with the physics (Section <<s_tail>>); and the risk of a dry decade cannot be '
              r'learnt model-free from the logs of a normal climate at all, and with the physics it takes ' +
              thou(R['E7']['ydry'][0]) + r' years of logs for $\pm10$%. These have to come from physics constrained by data '
              r'that the logs do not contain: pumping and tracer tests, cores and piezometers in the clays, the '
              r'records of past droughts. Since independent data add to the information $I$, the floor prices each '
              r'such source in the unit of this paper, the years of logs that it saves. Not every source is worth its '
              r'price: a piezometer that reads the clay salt itself saves only ' + f(base_y1(R) - piez['years1'], 1) +
              r' years (Table {{tnet}}), because a reading of the clay salt adds little information on the coefficients that carry the '
              r'floor: $F$ falls only from ' + f(nets['head + sentinel chloride (baseline)']['F'], 3) + r' to ' +
              f(piez['F'], 3) + r'.'))
    add(('p', r'An agent can be certified before it pumps. The certificate measures the excess of any trained rule '
              r'in the simulator in which it was trained; on the aquifer it was ' + f(min(rr), 0) + r'–' + f(max(rr), 0) +
              r' times more '
              r'precise than a comparison of costs for ' + str(len(rr)) + r' of the ' + str(len(cur)) + r' agents with the '
              r'current reading, and read on the best available model of '
              r'the aquifer it gives the interaction that training cannot see (Section <<s_deep>>).'))
    add(('h2', '#. What the results mean for training agents'))
    add(('p', r'Valuing is the bottleneck, and the mixing time is the wrong measure of it. The variance of a critic '
              r'learnt from one record is set by how the cost loads on the slow modes of the closed loop (Theorem 4). '
              r'Finite-time bounds for temporal differences on one trajectory charge the mixing time of the chain '
              + cite('levin2017') + r' and the conditioning of the features; least-squares temporal differences '
              r'removes the second charge exactly, by its invariance to the basis, while averaged temporal differences '
              r'paid ' + f(tdr[0], 1) + r' to ' + f(tdr[2], 0) + r' times more (Section <<s_critic>>). The empirical '
              r'estimators that model-free critics build on are efficient only when nothing is known of the '
              r'transitions ' + cite('greenwood1995') + r'; the physics is such knowledge, yet even with it valuing takes ' +
              thou(base[8]) + r' years, '
              r'because the excess cost is second order in the error of the parameters and a value first order (Section '
              r'<<s_critic>>). For agents in slow environments, '
              r'basis-invariant critics on features of the belief are conditions, not refinements.'))
    add(('p', r'Give the agent its rates, and no more readings than the order of the optimal rule. The exact window '
              r'is four rates and four readings; a fifth reading adds nothing to the cost, a window that does not '
              r'match the order of the optimal rule can hold rules that are not minimal and stall near the edge of '
              r'the stable set (Section <<s_land>>), and readings alone converge only geometrically. The design of the window is a question about the order of the optimal rule, which the '
              r'physics answers before any training.'))
    add(('p', r'Prefer small steps to greedy improvement on a window. Over the Youla parameter of all stabilising '
              r'rules the closed loop is affine and the cost convex ' + cite('youla1976') + r'; over the coefficients of '
              r'a window it is not, and Eq. [[winquad]] gives the exact form of the difference, a quadratic in the '
              r'coefficients whose matrix moves with the closed loop. On the exact window, gradient descent with a quasi-Newton finish reached '
              r'the optimum from every start, while the greedy step of policy iteration followed by a projection on '
              r'the window left the stable set from every start (Proposition 3). Methods that move by small steps in '
              r'the space of rules inherit the first landscape; methods built on greedy improvement and projection '
              r'inherit the second.'))
    add(('p', r'Judge training by what it does to the slow state. The agents that stalled did not just stop early: '
              r'they learnt rates that hide the clay salt from their own windows, beyond what a chance departure of '
              r'the same cost would do (Section <<s_deep>>). The certificate and the share of the filtered hidden '
              r'state in the window, both computed in the simulator, separate the two kinds of agents at no extra '
              r'cost, and a training method for slow environments can be judged by them before it is judged by its '
              r'cost. The same agents trained by a model-free method ' + cite('mnih2015') + r' would add the variance of a '
              r'critic, Theorem 4, '
              r'to an optimisation error that an exact gradient through a known simulator already leaves at ' +
              rng_pc(min(r[7] for r in truth), max(r[7] for r in truth)) + r'.'))
    add(('h2', '#. Limitations'))
    add(('p', r'The results are exact for a linear-Gaussian aquifer with a quadratic cost. A real coastal aquifer is '
              r'not linear: the wedge responds non-linearly to the head, and density drives the flow ' +
              cite('werner2013') + r'. Theorem 1 then holds for the linearised dynamics around a regime of operation. '
              r'Theorem 2 is local by construction and holds for any locally asymptotically normal model; what does '
              r'not carry over is the exact computation of $I$ and $G$ by Stein equations, which has to be replaced '
              r'by simulation. Non-Gaussian forcing changes the information but not the structure of the floor; for '
              r'autoregressive–moving-average records the Gaussian law is the least favourable for the coefficients, '
              r'and under conditions on the law of the innovations adaptive estimators attain the larger information '
              r'of other laws without knowing them ' + cite('kreiss1987') + r'.'))
    add(('p', r'The floor binds learners whose rules lie in a regular family that contains the optimal rules of '
              r'the nearby aquifers of a model class that contains the truth. A misspecified class adds a bias that '
              r'no length of logs removes; it '
              r'is not studied here, and it is the price of the physics that buys the decades. The deep agents are '
              r'one architecture, trained with an exact gradient through a known simulator, with three seeds on the aquifer and one '
              r'seed for each of the three logs behind each fitted world; their numbers are measurements of these agents, not bounds for other networks, '
              r'which meet the floor only through the models they are trained in. The landscape of Section <<s_land>> is exact in its quadratic form (Proposition '
              r'2) but numerical in its global part: 100 starts per window are evidence, not proof, that gradient '
              r'descent with a quasi-Newton finish reaches the optimum from every start.'))
    add(('p', r'The test aquifer has four states and no field records were used. The methods scale with the order '
              r'of the model through Riccati and Stein equations of that order, and the exact window grows with it: '
              r'a model of $n$ states needs $n$ past rates and $n$ readings. For a large model of a real aquifer the '
              r'window is long, and the slow modes of the clays decide what it must keep; a reduced model of those '
              r'modes, calibrated on the logs of the site, is the natural next step.'))
    return B


def base_y1(R):
    """Years for 1% with the baseline network (head + sentinel chloride)."""
    return next(n['years1'] for n in R['E5']['nets'] if n['name'] == 'head + sentinel chloride (baseline)')
