"""YEARS-GO article, part C: the critic on one record (Section 6), the tail (Section 7), the exact window
(Section 8) and the landscape of window rules and their closure under improvement (Section 9)."""
import math

from years_common import cite, cite_in, f, pc, sci, sig, thou

COSTNAMES = {
    'sentinel chloride record + pumping (logged cost)': r'logged cost, $y_{\mathrm{Cl},t}^{2}+Rq_t^{2}$',
    'salinity of the capture zone (X + 0.5c)^2': r'salinity of the capture zone, $(X_t+0.5c_t)^{2}$',
    'coastal head h^2': r'coastal head, $h_t^{2}$',
    'pumping q^2': r'pumping rate, $q_t^{2}$',
    'soil moisture m^2': r'soil moisture, $m_t^{2}$',
    'clay salt c^2': r'clay salt, $c_t^{2}$',
    'toe X^2': r'toe of the wedge, $X_t^{2}$',
}


def pct(x, d=2):
    """A fraction as a percentage; scientific notation below 0.01%."""
    if abs(100 * x) < 0.01:
        return sci(100 * x, 1) + '%'
    return pc(x, d)


def num(x):
    """Plain digits between 0.01 and 1000, scientific notation outside."""
    return sci(x, 1) if (abs(x) < 0.01 or abs(x) >= 1000) else sig(x, 2)


def share(x):
    """A share of the long-run variance as a percentage (two significant digits below 1%)."""
    if abs(x) < 1e-12:
        return '0'
    return sig(100 * x, 2) + '%' if abs(100 * x) < 1 else pc(x, 1)


def part(R, s):
    B = []
    add = B.append
    Js = R['base']['Jstar']
    E6, E6o, E7, E8, E8b, E10, E10b, E11 = (R[k] for k in ('E6', 'E6o', 'E7', 'E8', 'E8b', 'E10', 'E10b', 'E11'))
    b6 = E6['base']
    sw = E6['sweep']
    g1 = [r for r in sw if r[0] == 1]
    g4 = [r for r in sw if r[0] == 0.4]
    base = next(r for r in g1 if abs(r[1] - 0.995) < 1e-9)

    # ------------------------------------------------------------------------------------------- 6 Critic
    add(('h', '#. Valuing a rule from one record <<s_critic>>'))
    add(('p', r'In an actor-critic agent, a critic learns the value of the current rule, the actor, from the records '
              r'that this rule produces ' + cite('konda2003') +
              r'. It uses temporal differences ' + cite('sutton1988', 'tsitsiklis1997', 'tsitsiklis1999') + r', which '
              r'move the estimated value of each month towards its observed cost combined with the estimate for the next month, '
              r'or their least-squares form ' + cite('bradtke1996', 'boyan2002') + r'. Finite-time analyses bound the error of '
              r'such a critic by the mixing time of the chain and by $\omega$, the smallest eigenvalue of the covariance '
              r'of the features ' + cite('bhandari2021', 'chen2024') + r'; instance-dependent analyses use instead the '
              r'variance of the noise in the temporal differences ' + cite('khamaru2021') + r'. The clays of a coastal '
              r'aquifer hold salt for decades, and a mixing time of years suggests that values are slow to learn. The '
              r'next theorem shows exactly how slow, and why the mixing time is the wrong measure.'))
    add(('stmt', 'Theorem 4 (the critic on one record).', r'Let the logs be the stationary Gaussian process $s_{t+1}='
              r'\Phi s_t+\Gamma n_t$ of the aquifer, the filters and a linear rule, with white noise $n_t$ of covariance '
              r'$\Sigma_n$, records $r_t=H_rs_t+J_rn_t$ and a quadratic cost $\mathcal{C}_t=r_t^{\top}\Omega r_t$. (a) $N$ '
              r'times the variance of the mean cost of $N$ months converges to'))
    add(('eq', 'lrv', [r'\sigma^{2}_{\infty}=\sum_{k=-\infty}^{\infty}\mathrm{Cov}(c_0,c_k)=2\,\mathrm{tr}(\Omega C_0\Omega '
                       r'C_0)+4\,\mathrm{tr}\big(H_r^{\top}\Omega H_rX\big),',
                       r'X=\Phi X\Phi^{\top}+D\Omega D^{\top},\qquad D=\Phi\Sigma H_r^{\top}+\Gamma\Sigma_nJ_r^{\top},']))
    add(('stmt', '', r'where $C_0$ and $\Sigma$ are the stationary covariances of $r_t$ and $s_t$. If $\Phi=U\,'
              r'\mathrm{diag}(\lambda)\,U^{-1}$, the integrated autocorrelation time of the cost is'))
    add(('eq', 'tau', r'\tau=\frac{\sigma^{2}_{\infty}}{\mathrm{Var}(\mathcal{C}_t)}=1+\sum_{i,j}\frac{w_{ij}}{1-\lambda_i\lambda_j},'
                      r'\qquad w_{ij}=\frac{4\,a_{ji}\,b_{ij}}{\mathrm{Var}(\mathcal{C}_t)},'))
    add(('stmt', '', r'with $a=U^{\top}H_r^{\top}\Omega H_rU$ and $b=U^{-1}D\Omega D^{\top}U^{-\top}$: a sum over pairs of '
              r'closed-loop modes of the load of the cost on the pair, $w_{ij}$, times the memory of the pair. (b) For '
              r'least-squares temporal differences (LSTD) with features $\phi_t$ that are functions of the records, the '
              r'estimated values are the same, at every $N$, when $\phi_t$ is replaced by $T\phi_t$ for any invertible '
              r'$T$; with steps that decrease more slowly than $1/t$, Polyak-averaged temporal differences have the '
              r'asymptotic covariance of LSTD. (c) If the value of the rule given the records is realisable in the '
              r'features, the noise $\phi_t\delta_t$ of the temporal differences at the true value is a martingale '
              r'difference, and the asymptotic covariance of LSTD has no terms from lags.'))
    add(('p', r'Part (a) follows from the fourth moments of Gaussian variables ' + cite('isserlis1918', 'magnus1978') + r': '
              r'$\mathrm{Cov}(c_0,c_k)=2\,\mathrm{tr}(\Omega C_k\Omega C_k^{\top})$ with $C_k=\mathrm{Cov}(r_{t+k},r_t)='
              r'H_r\Phi^{k-1}D$ for $k\ge1$, and the geometric sum over $\nb{k}$ is the Stein equation for $X$; diagonalising '
              r'$\Phi$ turns that sum into Eq. [[tau]]. Part (b) holds because LSTD solves $\sum_t\phi_t(\phi_t-\gamma'
              r'\phi_{t+1})^{\top}\theta=\sum_t\phi_t\mathcal{C}_t$, whose solution in the basis $T\phi$ is $T^{-\top}\theta$, with '
              r'the same values $\phi_t^{\top}\theta$; averaging attains the asymptotic covariance of the root of the '
              r'mean equation ' + cite('polyak1992', 'borkar2023') + r'. Part (c) is the Bellman equation of the rule '
              r'in its belief: $\mathbb{E}[\delta_t\mid r_0,\dots,r_t]=0$ at the true value. The modal form carries the '
              r'main message. The slowest mode of the chain enters $\tau$ only through its pairs, weighted by how strongly '
              r'the cost loads on them; a slow mode on which the cost does not load leaves $\tau$ unchanged, whatever the '
              r'mixing time.'))
    add(('h2', '#. The time to learn a value'))
    add(('p', r'The logs contain the chloride reading and the rate, so the cost they show is $\mathcal{C}_t=y_{\mathrm{Cl},t}^{2}+'
              r'Rq_t^{2}$, whose mean, ' + f(b6['mean'], 3) + r', is the cost of the operators, ' + f(b6['Jop'], 3) +
              r', plus the variance of the reading noise. Under careful operators the integrated autocorrelation time of '
              r'this cost ' + cite('geyer1992') + r', the factor by which the correlation between months inflates the '
              r'variance of a mean, is $\tau=' + f(b6['tau'], 2) + r'$ (Eq. [[tau]]; the modal sum agrees with the Stein form to ' +
              sci(b6['modal_check'], 0) + r'). Batch means over eight simulated records of ' + thou(240000) +
              r' months give ' + f(b6['lrv_bm'] / b6['var'], 2) + r' $\pm$ ' + f(b6['lrv_bm_se'] / b6['var'], 2) +
              r'. The slowest closed-loop mode, $\lambda=' + f(b6['slow'], 3) + r'$, has a relaxation time $1/(1-'
              r'\lambda)$ of ' + f(b6['trel'], 1) + r' months, yet the pairs that involve it carry only ' +
              pc(b6['slow_share'], 1) + r' of the long-run variance; the faster modes account for the rest. Lengthening '
              r'the memory of the clays from 20 to 1000 months stretches the relaxation time from ' + f(g1[0][3], 1) +
              r' to ' + f(g1[-1][3], 1) + r' months but leaves $\tau$ at ' + f(g1[0][4], 3) + r' and ' +
              f(g1[-1][4], 3) + r' (Fig. {{fcritic}}a). Under timid operators ($g=0.4$) the relaxation time grows '
              r'from ' + f(g4[0][3], 1) + r' to ' + f(g4[-1][3], 1) + r' months, while $\tau$ rises only from ' +
              f(g4[0][4], 2) + r' to ' + f(g4[-1][4], 2) + r'.'))
    cs = E6['costs']
    clay = next(c for c in cs if c['name'].startswith('clay salt'))
    head = next(c for c in cs if c['name'].startswith('coastal head'))
    add(('p', r'Table {{tcost}} keeps the chain fixed and varies the cost. At the same relaxation time of ' +
              f(b6['trel'], 1) + r' months, $\tau$ ranges from ' + f(head['tau'], 2) + r' for the squared head '
              r'to ' + f(clay['tau'], 1) + r' for the squared clay salt, ' + pc(clay['slow_share'], 0) + r' of '
              r'whose long-run variance comes from pairs with the slowest mode; in the logs of timid operators the '
              r'clay salt has $\tau=' + f(E6['timid_clay']['tau'], 1) + r'$. A bound that charges the relaxation time '
              r'instead of $\tau$ overstates the time needed to value the logged cost ' + f(b6['trel'] / b6['tau'], 0) +
              r'-fold, and it cannot distinguish that cost from the clay salt. The time to learn a value is set by how '
              r'strongly the cost loads on the slow modes, not by how slow they are.'))
    rows = [[COSTNAMES[c['name']], f(c['tau'], 2), share(c['slow_share'])] for c in cs]
    add(('cap', r'Table {{tcost}}. Integrated autocorrelation time $\tau$ (Eq. [[tau]]) of seven costs on the same '
                r'chain (careful operators; relaxation time ' + f(b6['trel'], 1) + r' months), and the share of the '
                r'long-run variance carried by the pairs of modes that include the slowest one (a negative share: '
                r'those pairs reduce the variance).'))
    add(('table', [r'Cost', r'$\tau$', r'Share of the slowest mode'], rows, [8.6, 2.6, 4.4], 10))
    add(('h2', '#. Valuing is harder than controlling'))
    add(('p', r'To value the rule of careful operators, whose cost is $J_{\mathrm{op}}$, to $\pm1$% with 95% confidence, a model-free critic needs '
              r'$1.96^{2}\sigma^{2}_{\infty}/(0.01J_{\mathrm{op}})^{2}$ months of logs: ' + thou(base[7]) + r' years. '
              r'The physics helps less than one might expect: the plug-in value, computed from the likelihood '
              r'estimate of the parameters and with variance $\nabla J_{\mathrm{op}}^{\top}I^{-1}\nabla J_{\mathrm{op}}/N$, needs ' + thou(base[8]) +
              r' years. Controlling to a mean excess of 1%, by contrast, takes ' + f(base[9], 1) + r' years of the '
              r'same logs (Theorem 2). Across clay memories from 20 to 1000 months these numbers stay within ' + thou(g1[0][7]) + r'–' +
              thou(g1[-1][7]) + r', ' + thou(g1[0][8]) + r'–' + thou(g1[-1][8]) + r' and ' + f(g1[0][9], 1) + r'–' +
              f(g1[-1][9], 1) + r' years (Fig. {{fcritic}}b). For timid operators, valuing is harder (' +
              thou(g4[0][7]) + r'–' + thou(g4[-1][7]) + r' years without a model) and controlling is easier (' +
              f(g4[0][9], 1) + r'–' + f(g4[-1][9], 1) + r' years). Theorem 1 explains the gap: the excess cost of a rule '
              r'is the mean square of its error and so of second order in the parameter error, whereas a value is '
              r'wrong to first order. An agent judged by the accuracy of its values is held to a standard that takes ' +
              f(base[7] / base[9], 0) + r' times more logs than its control requires; the certificate of Corollary '
              r'1(c) measures the second-order quantity directly.'))
    nerr = E6o['Nerr']
    chk = E6o['chk']
    last = nerr[-1]
    late = [nerr[i][0] for i, n in enumerate(chk) if n >= 6000]
    add(('h2', '#. Features, bases and the noise of temporal differences'))
    add(('p', r'Parts (b) and (c) of Theorem 4 were checked with a discounted critic ($\gamma=' + f(E6o['gam'], 2) +
              r'$) of the logged cost on twelve features: $y_{\mathrm{Cl},t}^{2}$, the ten quadratic monomials of the '
              r'operators’ filtered estimate, and a constant. The value is exactly realisable in these features, that '
              r'is, it is a linear combination of them. The critics ran on ' + str(E6o['nr']) + r' records of ' +
              thou(chk[-1]) + r' months, in the raw basis and in three bases with $\omega=1$, $10^{-2}$ and $10^{-4}$. '
              r'LSTD gave the same values in all four bases at every record length; $N$ times the mean squared error of '
              r'its values fell from ' + f(nerr[0][0], 0) + r' after '
              r'ten years to ' + f(min(late), 0) + r'–' + f(max(late), 0) + r' from 500 years onwards (Fig. '
              r'{{fcritic}}c). Averaged temporal differences, with steps $0.02(1+t/1000)^{-0.6}$ and started from the '
              r'constant value of the mean cost, had smaller errors on short records, where they hardly move from '
              r'their starting point (' + f(nerr[0][4], 0) + r' to ' + f(nerr[0][6], 0) + r' after ten years). Their errors '
              r'were nevertheless ' + thou(last[4]) + r', ' + thou(last[5]) + r' and ' + thou(last[6]) + r' after ' + thou(chk[-1]) +
              r' months for $\omega=1$, $10^{-2}$ and $10^{-4}$: ' + f(last[4] / last[0], 1) + r', ' +
              f(last[5] / last[0], 1) + r' and ' + f(last[6] / last[0], 0) + r' times those of LSTD. Both methods '
              r'share the same limit, but the transient, which lengthens as $\omega$ falls, outlasts any record of '
              r'operation. At the true value, the autocorrelations of the noise $\phi_t\delta_t$ were at most ' +
              f(E6o['acm_max'], 3) + r' in absolute value over the twelve features and the lags from 1 to 60 months, '
              r'against ' + f(E6o['acc_max'], 2) + r' for '
              r'the logged cost itself, and the median over the features of $1+2\sum_k\rho_k$ was ' +
              f(E6o['infl_b'], 3) + r', as expected for a martingale difference, a noise with zero mean given the '
              r'past. With the quadratic monomials of $y_t$, $y_{t-1}$ and $q_{t-1}$ instead, in which the value is '
              r'not realisable, the median was ' + f(E6o['infl_w'], 3) +
              r'. Features that are functions of the belief thus remove the dependence that finite-time bounds charge '
              r'to the mixing time, and a basis-invariant critic eliminates the charge to $\omega$.'))
    add(('img', 'fcritic', 16.5))
    add(('cap', r'Fig. {{fcritic}}. The critic on one record (Theorem 4). (a) Relaxation time of the logs (solid) and '
                r'integrated autocorrelation time $\tau$ of the logged cost (dashed) against the memory of the clays, '
                r'for the gain factors 1, 0.7 and 0.4. (b) Years of logs needed to value the operators’ rule to '
                r'$\pm1$% (95%), model-free and with the physics, and to control to a mean excess of 1%, for the gain '
                r'factors 1 and 0.4. (c) $N$ times the mean squared error of the values of a discounted critic: LSTD in '
                r'four bases (a single line, with a marker for each basis) and averaged temporal differences in bases with '
                r'$\omega=1$, $10^{-2}$ and $10^{-4}$.'))

    # ------------------------------------------------------------------------------------------- 7 Tail
    tab7 = E7['tab']
    t7 = {round(r[0], 6): r for r in tab7}
    pt = E7['pt']
    pmax = max(pt)
    m95 = next(i + 1 for i, v in enumerate(pt) if v >= 0.95 * pmax)
    cl = E7['cl']
    cl1 = [r for r in cl if r[0] == 1]
    cl4 = [r for r in cl if r[0] == 0.4]
    imin = min(range(len(tab7)), key=lambda i: tab7[i][5])
    add(('h', '#. The tail: rare salinity and the dry decade <<s_tail>>'))
    add(('p', r'Salinity is managed by its rare months. A distributional critic learns the distribution of the cost, '
              r'not only its mean, by fitting levels of that distribution with quantile regression ' + cite('dabney2018') + r'; here '
              r'the natural level is the chloride reading exceeded in a fraction $p$ of the months. A model-free '
              r'learner reads it off the record as an empirical quantile, while a physical learner computes it from '
              r'the fitted model. Again the question is how many years of logs each one needs.'))
    add(('stmt', 'Theorem 5 (levels of the tail).', r'Let the chloride reading $y_t$ be the output of a stable linear '
              r'system driven by Gaussian white noise, with standard deviation $\sigma_y$ and autocorrelations '
              r'$\rho_k$, and let $q_p=z_p\sigma_y$ be its level exceeded with probability $p$, measured from the mean. '
              r'(a) The empirical quantile of $N$ months obeys $\sqrt{N}(\hat q_p-q_p)\to\mathcal{N}\big(0,\,p(1-p)'
              r'\tau_p/f(q_p)^{2}\big)$, where $f$ is the density of $y_t$ and'))
    add(('eq', 'taup', r'\tau_p=1+\frac{2}{p(1-p)}\sum_{k\ge1}\int_0^{\rho_k}\frac{\exp\!\big(-z_p^{2}/(1+r)\big)}'
                       r'{2\pi\sqrt{1-r^{2}}}\,\mathrm{d}r;'))
    add(('stmt', '', r'$\tau_p\to1$ as $p\to0$. (b) The level of the fitted physical model, $\hat q_p=z_p\sigma_y('
              r'\hat\theta_N)$, has the relative standard deviation $(g^{\top}I^{-1}g/N)^{1/2}$ with $g=\nabla_\theta'
              r'\log\sigma_y$, the same for every $p$. (c) The ratio of the years of logs that the two need for the same '
              r'relative precision grows without bound as $p\to0$.'))
    add(('p', r'Part (a) rests on the Bahadur representation of sample quantiles ' + cite('bahadur1966') + r', which '
              r'holds for linear processes with summable coefficients (' + cite_in('wu2005') + r'; for mixing sequences, '
              r'' + cite_in('sen1972') + r'): the variance is the long-run variance of the indicator of exceedance '
              r'divided by the squared density. Plackett’s identity for the bivariate normal orthant probability ' +
              cite('plackett1954') + r' gives that long-run variance: the derivative of $P(y_0>q_p,y_k>q_p)$ with '
              r'respect to the correlation is the bivariate density on the diagonal, and the integral in Eq. [[taup]] '
              r'integrates it from 0 to $\rho_k$. Each term, divided by $p$, tends to zero as $z_p$ grows, '
              r'because Gaussian extremes do not cluster, and the geometric decay of $\rho_k$ gives $\tau_p\to1$. Part '
              r'(b) is the delta method, and (c) follows because the relative variance in (a), $p(1-p)\tau_p/(z_pf(q_p)'
              r'\sigma_y)^{2}$, grows like $1/(z_p^{3}f(q_p)\sigma_y)$.'))
    add(('p', r'For the sentinel well of the test aquifer under careful operators (Table {{ttail}}, Fig. {{ftail}}a), '
              r'$\tau_p$ falls from ' + f(t7[0.1][2], 2) + r' at $p=0.1$ to ' + f(t7[0.0001][2], 2) + r' at $p=10^{-4}$: '
              r'rarer exceedances cluster less. The empirical quantile needs ' + thou(t7[0.1][5]) + r' years of logs for '
              r'$\pm5$% (95%) at $p=0.1$. As $p$ decreases, the weaker clustering first lowers this to ' +
              thou(tab7[imin][5]) + r' years at $p=' + f(tab7[imin][0], 2) + r'$; then the thinning density at the '
              r'level raises it again, to ' + thou(t7[0.01][5]) + r' years at $p=0.01$ and ' + thou(t7[0.0001][5]) +
              r' at $p=10^{-4}$. The physics needs ' + f(t7[0.1][6], 0) + r' years at every $p$. Its advantage is '
              r'smallest, a factor of ' + f(min(r[7] for r in tab7), 1) + r', at $p=' + f(tab7[imin][0], 2) + r'$, and '
              r'reaches a factor of ' + f(t7[0.0001][7], 0) + r' at $p=10^{-4}$. The memory of the clays hardly matters: '
              r'as it grows from 20 to 1000 months, $\tau_{0.01}$ stays between ' + f(min(r[2] for r in cl1), 2) + r' and ' +
              f(max(r[2] for r in cl1), 2) + r' under careful operators and moves from ' + f(cl4[0][2], 2) +
              r' to ' + f(cl4[-1][2], 2) + r' under timid ones. In a Monte Carlo check with ' + str(E7['reps']) +
              r' records of ' + str(E7['Nmc']) + r' months, the empirical levels at $p=0.1$ and 0.01 had relative '
              r'standard deviations of ' +
              f(E7['mc'][0][0], 3) + r' and ' + f(E7['mc'][0][1], 3) + r', against ' + f(E7['pred'][0][0], 3) +
              r' and ' + f(E7['pred'][0][1], 3) + r' predicted, and the level of the physics had ' +
              f(E7['mc'][1][0], 3) + r' against ' + f(E7['pred'][1][0], 3) + r'. At '
              r'$p=0.01$ only six months of such a record exceed the level, and the asymptotic formula is '
              r'conservative.'))
    rows = []
    for r in tab7:
        ptxt = r'$10^{-4}$' if r[0] < 5e-4 else (f(r[0], 3).rstrip('0').rstrip('.') if r[0] < 0.1 else f(r[0], 1))
        rows.append([ptxt, f(r[1], 2), f(r[2], 2), thou(r[5]), f(r[6], 0), f(r[7], 1)])
    add(('cap', r'Table {{ttail}}. Years of logs needed to learn, to $\pm5$% with 95% confidence, the chloride level '
                r'exceeded in a fraction $p$ of the months (careful operators): the empirical quantile (model-free, Theorem '
                r'5a) and the level of the fitted physical model (phys4, Theorem 5b); $z_p$ is the level in standard '
                r'deviations and $\tau_p$ the clustering factor of Eq. [[taup]].'))
    add(('table', [r'$p$', r'$z_p$', r'$\tau_p$', r'Model-free', r'Physics', r'Ratio'], rows,
         [2.2, 2.0, 2.0, 3.0, 2.6, 2.2], 10, [('', 3), ('Years of logs', 3)]))
    add(('p', r'A dry decade is the case that matters most, and the logs cannot show it. Suppose that the mean forcing '
              r'of the soil moisture falls by one standard deviation of its monthly fluctuations for ten years, while the '
              r'operators keep their rule. The probability that the sentinel exceeds its level of the 1% months '
              r'rises from 0.01 to ' + f(pmax, 2) + r' within ' + str(m95) + r' months and stays there (Fig. '
              r'{{ftail}}b); on average the decade holds ' + f(E7['Edec'], 1) + r' such months instead of 1.2. Logs '
              r'from a normal climate contain no such decade, and no model-free learner can infer its risk from them, '
              r'however long they are. The physics can extrapolate, but its estimate of the probability in the last '
              r'month of the decade has a relative standard deviation of $' + f(E7['rel_dry'][0], 2) + r'/\sqrt{N}$ after '
              r'$N$ months of logs: $\pm10$% with 95% confidence takes ' + thou(E7['ydry'][0]) + r' years, '
              r'and ' + thou(E7['ydry'][1]) + r' years for the expected number of months above the level. The risk of a '
              r'dry decade cannot be learnt from operating logs; it has to come from physics constrained by other data.'))
    add(('img', 'ftail', 16.5))
    add(('cap', r'Fig. {{ftail}}. The tail (Theorem 5). (a) Years of logs needed to learn the chloride level exceeded in a '
                r'fraction $p$ of the months to $\pm5$% (95%): empirical quantile and plug-in estimate of the physics; the '
                r'labels give the ratio of the two. (b) Probability that the sentinel exceeds its level of the 1% months '
                r'during a decade in which the mean forcing of the soil moisture is one standard deviation below '
                r'normal.'))

    # ------------------------------------------------------------------------------------------- 8 Window
    grid = E8['grid']
    gcur = {(int(r[1]), int(r[2])): r[4] for r in grid if r[0] == 0}
    Jdel_rel = (E8['Jdel'] - Js) / Js
    r2 = E8b['r2']
    sh = E8b['short']
    fir_rel = [None if x is None else (x - Js) / Js for x in E8['fir_opt']]
    L1 = next(i + 1 for i, x in enumerate(fir_rel) if x is not None and x < 0.01)
    r2gap = max(abs(1 - r2[i][0]) for i in range(3))
    add(('h', '#. Four past rates and four readings <<s_window>>'))
    add(('p', r'A deep agent without a physical model reads a window of the records, yet the hidden state that '
              r'matters most, the salt held in the clays, is never measured. Can a window capture it? The next theorem '
              r'derives the exact window from the order of the optimal rule.'))
    add(('stmt', 'Theorem 6 (the exact window).', r'Let $\hat z_{t|t}$ be the Kalman filter of the aquifer, with gain '
              r'$M$, $A_f=(I-MC)A$, and let $k$ be a row of four gains. (a) The rule $q_t=-k\hat z_{t|t}$ is identical to '
              r'the window rule'))
    add(('eq', 'arx', r'q_t=\sum_{i=1}^{4}a_i\,q_{t-i}+\sum_{i=0}^{3}b_i^{\top}y_{t-i},'))
    add(('stmt', '', r'where $1-\sum_ia_iz^{-i}=\det\!\big(I-A_cz^{-1}\big)$ with $A_c=A_f-(I-MC)Bk$. (b) If the pair '
              r'$(A_f,k)$ is observable, then under this rule the belief $\hat z_{t|t}$, the filtered clay salt included, '
              r'is an exact linear function of the window $W_t=(q_{t-1},\dots,q_{t-4},y_t,\dots,y_{t-3})$. (c) The '
              r'optimal rule for a decision taken before the reading of the month is an exact window rule on four past '
              r'rates and the four past readings.'))
    add(('proof', r'(a) Under the rule, $\hat z_{t|t}=A_c\hat z_{t-1|t-1}+My_t$, a system of order four from the '
                  r'readings to the rate; its transfer function $-k(I-A_cz^{-1})^{-1}M$ has the denominator '
                  r'$\det(I-A_cz^{-1})$ and, by the adjugate, a numerator of degree three. (b) Since $q_{t-j}=-k\hat '
                  r'z_{t-j|t-j}$ and $\hat z_{t-4+i|t-4+i}=A_c^{i}\hat z_{t-4|t-4}+\sum_{j=1}^{i}A_c^{i-j}My_{t-4+j}$, the '
                  r'four past rates are the matrix $O_c=[k;kA_c;kA_c^{2};kA_c^{3}]$ times $\hat z_{t-4|t-4}$ plus '
                  r'readings in the window. The pair $(A_c,k)$ is observable when $(A_f,k)$ is, because $A_c$ differs '
                  r'from $A_f$ by an output injection, so $O_c$ is invertible; solving for $\hat z_{t-4|t-4}$ and '
                  r'propagating four months gives $\hat z_{t|t}$. (c) The rule is $q_t=-K\hat z_{t|t-1}$, a system of '
                  r'order four driven by the readings up to month $t-1$, and the argument of (a) applies.'))
    add(('p', r'The checks below are exact computations. In window form, the optimal rule attains the cost $J^{*}$ to a '
              r'relative ' + sci(abs(E8b['gap44']), 1) + r', and a fifth reading would receive the coefficient ' +
              sci(abs(E8b['b_last'][0]), 0) + r'. The pair $(A_f,K)$ is observable, and its observability matrix has '
              r'the condition number ' + f(E8b['condO'][0], 1) + r' (a gain factor only scales it); the share of the '
              r'variance of the filtered clay salt explained by $W_t$ is 1 to within ' + sci(r2gap, 1) + r' under '
              r'the gain factors 1, 0.8 and 0.4 (Fig. {{fwindow}}c). Deciding before the month’s reading costs ' +
              pc(Jdel_rel, 2) + r' more than the optimum, and the window rule of that decision on four past rates and '
              r'four past readings is exact (to ' + sci(abs(E8['gap44d']), 1) + r'): the reading of the month is worth '
              r'half of the optimal cost.'))
    add(('p', r'The past rates carry the memory of the clays. Without them, five readings explain ' + pc(E8['r2_y5'][0], 0) +
              r' of the variance of the filtered clay salt under the optimal rule, eight readings ' + pc(r2[0][4], 0) +
              r' and 24 readings ' + pc(r2[0][5], 0) + r'; with four past rates added, four readings explain all of it. '
              r'A past rate records the belief that set it, so the operators’ rates are the best sensor of the clays '
              r'that the logs contain. On shorter windows, the best rules come close to the optimum if '
              r'they keep rates: ' + pct(gcur[(2, 3)], 3) + r' above $J^{*}$ with two rates and three readings, '
              r'against ' + pc(gcur[(0, 5)], 2) + r' with five readings and no rate (Table {{twin}}). Readings alone '
              r'approach the optimum geometrically. From 12 to 48 readings the excess falls as $' +
              f(E8['fir_rate'], 3) + r'^{2L}$ (' + r'$' + f(E8['trunc_rate'], 3) + r'^{2L}$ for the truncated optimal '
              r'rule), and as $L$ grows the base tends to ' +
              f(max(R['base']['ctrl_poles']), 3) + r', the slowest pole of the controller; an excess below 1% needs ' +
              str(L1) + r' readings (Fig. {{fwindow}}b). Rules that are not functions of the belief lose this '
              r'exactness. Under the best rule on one rate and two readings, the window of four rates and four readings '
              r'explains ' + pc(sh[1][1], 0) + r' of the variance of the filtered clay salt, and a window of 24 of each ' +
              pc(sh[1][3], 0) + r'.'))
    rows = []
    for na in range(5):
        row = [str(na)]
        for nb in range(1, 6):
            v = 100 * gcur[(na, nb)]
            row.append('0' if abs(v) < 1e-7 else (sci(v, 1) if v < 0.01 else sig(v, 3)))
        rows.append(row)
    add(('cap', r'Table {{twin}}. Excess cost (% of $J^{*}$) of the best linear rule on $n_a$ past rates and $n_b$ '
                r'readings, the current one included, found by minimising the exact cost from ' + str(int(grid[0][5])) + r' starts; 0 marks the exact '
                r'windows of Theorem 6. Without the current reading, the best rule on four past rates and four past '
                r'readings costs ' + pc(Jdel_rel, 2) + r' more than $J^{*}$.'))
    add(('table', [r'$n_a$', r'$n_b=1$', r'$n_b=2$', r'$n_b=3$', r'$n_b=4$', r'$n_b=5$'], rows,
         [1.6, 2.4, 2.4, 2.6, 2.6, 2.6], 10))
    disc = E8['disc']
    add(('p', r'Deep agents usually discount future costs. In the long run, the rule that is optimal for the discount '
              r'factor $\gamma$ costs ' + pc(disc[0], 2) + r' more than $J^{*}$ at $\gamma=0.9$, ' + pct(disc[3], 3) +
              r' at 0.99 and ' + pct(disc[-1]) + r' at 0.999. At the factors that deep agents use, discounting is not '
              r'where they lose.'))
    add(('img', 'fwindow', 16.5))
    add(('cap', r'Fig. {{fwindow}}. The exact window (Theorem 6). (a) Excess cost of the best linear rule on past rates '
                r'and readings (Table {{twin}}). (b) Rules on readings alone: the best rule and the truncated optimal '
                r'rule against the number of readings, with the rate $' + f(E8['ctrl_poles'][-1], 3) + r'^{2L}$ of the slowest pole of the '
                r'controller. (c) Share of the variance of the filtered clay salt explained by six windows (rates + '
                r'readings), under the optimal rule and under the belief rule with $g=0.4$.'))

    # ------------------------------------------------------------------------------------------- 9 Landscape
    w1, w2, w3, w4, w5 = (E10[k] for k in ('w1', 'w2', 'w3', 'w4', 'w5'))
    w6 = E10.get('w6')
    win44, win45 = E10b['win'][0], E10b['win'][1]
    add(('h', '#. Gradient descent finds the optimum; policy iteration does not <<s_land>>'))
    add(('p', r'Policy gradient methods move the coefficients of a rule down the gradient of its cost. Over a '
              r'parametric class they find the global optimum when the class is closed under policy improvement, so '
              r'that the greedy improvement of any rule in the class stays in it, or when the gradient dominates the '
              r'excess cost, $|\nabla J|^{2}\ge\mu(J-J^{*})$ for some '
              r'$\mu>0$ ' +
              cite('bhandari2024', 'karimi2016', 'polyak1963') + r'. For state feedback in linear-quadratic control '
              r'both conditions hold ' + cite('fatkhullin2021', 'hu2023') + r'; for dynamic output feedback, by '
              r'contrast, the landscape has stationary points that are not optimal ' + cite('tang2023') + r'. Window '
              r'rules are dynamic controllers, and whether they are closed under improvement has remained open. The '
              r'two propositions below settle the question for the window of Theorem 6.'))
    add(('stmt', 'Proposition 2 (window rules: an exact quadratic excess).', r'Let the window $w_t$ contain at least '
              r'four past rates and four readings, the current one included, so that the rule with the coefficients '
              r'$x$ is $q_t=x^{\top}w_t$, and let $x^{*}$ be the coefficients of the optimal rule. For every $x$ that '
              r'stabilises the aquifer'))
    add(('eq', 'winquad', r'J(x)-J^{*}=(x-x^{*})^{\top}\,W\,\mathbb{E}_x\big[\xi_t\xi_t^{\top}\big]\,(x-x^{*}),\qquad '
                          r'\xi_t=\Delta(z)^{-1}w_t,'))
    add(('stmt', '', r'where $\Delta(z)=\det(I-A_fz^{-1})$ is the characteristic polynomial of the Kalman filter and '
              r'$\mathbb{E}_x$ is taken along the closed loop of $x$. The Hessian at $x^{*}$ is $H=2W\,\mathbb{E}^{*}'
              r'[\xi_t\xi_t^{\top}]$, and near $x^{*}$ the cost obeys $|\nabla J|^{2}\ge2\lambda_{\min}(H)(J-J^{*})'
              r'(1+o(1))$.'))
    add(('proof', r'Write the optimal rule as $A^{*}(z)q_t=B^{*}(z)y_t$ (Theorem 6a). On any records, the action '
                  r'$q^{*}_t=-K\hat z_{t|t}$ of the optimal rule satisfies $\Delta(z)(q_t-q^{*}_t)=A^{*}(z)q_t-B^{*}(z)'
                  r'y_t$, an identity of filters that follows from the matrix determinant lemma, $\Delta(z)\big(1+Kz^{-1}'
                  r'(I-A_fz^{-1})^{-1}(I-MC)B\big)=A^{*}(z)$. Along the closed loop of $x$, $A^{*}(z)q_t-B^{*}(z)y_t=(x-'
                  r'x^{*})^{\top}w_t$, so $q_t-q^{*}_t=(x-x^{*})^{\top}\xi_t$, and Theorem 1 gives Eq. [[winquad]]. The '
                  r'matrix $\mathbb{E}_x[\xi_t\xi_t^{\top}]$ is smooth in $x$, which gives the Hessian, and the gradient '
                  r'inequality holds for the quadratic form with the matrix $H$.'))
    lo = min(min(r[1] for r in w['chk']) for w in E10b['win'])
    hi = max(max(r[1] for r in w['chk']) for w in E10b['win'])
    add(('p', r'Equation [[winquad]] also holds far from the optimum. At 20 random stabilising rules for each of the two '
              r'windows, four rates with four or five readings, whose excess costs range from ' + sci(lo, 1) + r' to ' + f(hi, 0) +
              r' times $J^{*}$, its two sides agree to a relative ' + sci(max(w['maxrel'] for w in E10b['win']), 0) +
              r'. For four readings, the eigenvalues of $H$ run from ' + sci(win44['eig'][0], 3) + r' to ' +
              f(win44['eig'][-1], 0) + r', as do those of a Hessian of the exact cost computed by finite differences (' +
              sci(w5['hess_minmax'][0], 3) + r' to ' + f(w5['hess_minmax'][1], 0) + r'). The filter matters: with the '
              r'covariance of the raw window, the largest eigenvalue would be ' + f(win44['eig_raw'][-1], 2) +
              r'. The slow pole of the filter, ' + f(R['base']['filt_poles'][0], 3) + r', which is the memory of the '
              r'clay salt, amplifies the slow part of the window. The condition number of $H$, the ratio of its '
              r'largest to its smallest eigenvalue, is ' +
              sci(win44['cond'], 1) + r' (' + sci(win45['cond'], 1) + r' with five readings); it is the price of '
              r'learning the clays through a window.'))
    w6_all = w6 is not None and not isinstance(w6['count'], list) and int(w6['count']) == 100
    nshort = 'three' if w6_all else 'two'
    # windows on which a start stalled at a second limit, and the shorter window of the rule that remains
    # when the cancelled factor is removed
    names = {'w1': 'four rates and five readings', 'w6': 'three rates and four readings'}
    reduced = {'w1': ('w6', 'three rates and four readings'), 'w6': ('w3', 'two rates and three readings')}
    stalled = [k for k in ('w1', 'w6') if E10.get(k) is not None and isinstance(E10[k]['count'], list)]
    stall_txt = '' if 'w1' in stalled else (r' On the window with an extra fifth reading, all 100 starts '
                                             r'also reached $J^{*}$.')
    for k in stalled:
        wk = E10[k]; c = wk['count']; lr = wk['lim_rel']; cr = wk['common_root'][1]; rp = wk['repol'][1]
        rk, rnm = reduced[k]
        rcost = E10[rk]['lim_rel'] if not isinstance(E10[rk]['lim_rel'], list) else E10[rk]['lim_rel'][0]
        stall_txt += (r' On the window of ' + names[k] + r', ' + str(c[0]) + r' starts reached its best rule, ' +
                      pc(lr[0], 4) + r' above $J^{*}$, and ' + ('one' if c[1] == 1 else str(c[1])) + r' stopped ' +
                      pc(lr[1], 4) + r' above $J^{*}$, with a gradient of norm ' + sci(rp[1], 1) + r' that a further '
                      r'quasi-Newton run of up to ' + thou(50000) + r' steps could not reduce' +
                      (r': the run stopped without taking a single step' if int(rp[4]) == 0 else r': it stopped after ' + str(int(rp[4])) +
                       r' steps') + r'. There the polynomials of the rates and of the readings share the root ' +
                      f(cr[0], 6) + r' (to ' + sci(cr[3], 1) + r'): the rule is not minimal, and its cancelled '
                      r'factor, close to $1+z^{-1}$, lies near the unit circle, at the edge of the stable set. Its cost '
                      r'is just ' + ('below' if lr[1] < rcost else 'above') + r' that of the best rule on ' + rnm +
                      r', ' + pc(rcost, 4) + r' above $J^{*}$, which is the rule that remains when the factor is removed.')
    exact_clean = not stalled or all(k not in ('w1', 'w5') for k in stalled)
    if stalled and exact_clean:
        stall_txt += (r' Such stalls arise on windows that do not match the order of the optimal rule; no start '
                      r'stalled on the two exact windows.')
    add(('p', r'For the landscape as a whole, the evidence is numerical (Table {{tland}}, Fig. {{fland}}). For each window, 100 '
              r'random stabilising rules were first improved by 1500 steps of gradient descent with the exact gradient '
              r'and backtracking, which shortens each step until the cost falls enough. A quasi-Newton method, which '
              r'builds an approximate Hessian from successive gradients, then took over until it converged or stalled. '
              r'Every start on the smallest exact window, four rates and four readings, reached $J^{*}$. On the window '
              r'without the current reading, and on ' + nshort + r' shorter windows, every start reached the best rule '
              r'of that window. Gradient descent alone is slow: after 1500 steps the median gap on the exact window is '
              r'still ' + pc(w5['ex_med'][-1], 1) + r' of $J^{*}$, a sign of the ill-conditioning found in '
              r'Proposition 2.' + stall_txt))
    rows = []
    lw = [(w5, 'four rates, four readings'), (w1, 'four rates, five readings'), (w2, 'four rates, four past readings')]
    if w6 is not None:
        lw.append((w6, 'three rates, four readings'))
    lw += [(w3, 'two rates, three readings'), (w4, 'one rate, two readings')]
    for w, nm in lw:
        cnt = w['count'] if isinstance(w['count'], list) else [w['count']]
        lr = w['lim_rel'] if isinstance(w['lim_rel'], list) else [w['lim_rel']]
        hm = w['hess_minmax'][0] if isinstance(w['hess_minmax'][0], list) else w['hess_minmax']
        other = '–' if len(cnt) == 1 else '; '.join(f'{cnt[i]} at ' + sig(100 * lr[i], 2) for i in range(1, len(cnt)))
        gap = w['ex_med'][-1] - lr[0]                     # ex_med is (J - J*)/J*; the gap is to the best limit
        rows.append([nm, f'{cnt[0]}/100', ('0' if abs(lr[0]) < 1e-10 else sig(100 * lr[0], 3)), other,
                     num(hm[0]) + r'; ' + num(hm[1]), num(w['pl_min']), pct(gap, 1) if gap > 1e-9 else '0'])
    add(('cap', r'Table {{tland}}. Gradient descent over linear window rules from 100 random stabilising starts per '
                r'window: number of starts that reached the best limit, and its excess over $J^{*}$ (%); other limits (%); '
                r'extreme eigenvalues of the Hessian at the best limit; smallest ratio $|\nabla J|^{2}/(2(J-J_{\lim}))$ '
                r'along the descent; median gap $(J-J_{\lim})/J^{*}$ after 1500 steps, before the quasi-Newton finish.'))
    add(('table', [r'Window', r'Best limit', r'Excess (%)', r'Other limits (%)', r'Hessian eigenvalues',
                   r'Gradient ratio', r'Gap at 1500'], rows, [4.2, 1.6, 1.6, 2.1, 3.3, 1.9, 1.8], 9))
    hs = E11['hseq']
    hw = {round(r[0], 3): r for r in E11['hewer']}
    api0 = [x for x in E11['api'][0] if x is not None]
    gro = [math.log10(abs(api0[i + 1] / api0[i])) for i in range(2, len(api0) - 1)]   # orders of magnitude per step
    tabc = E11['tab']
    r2q = max(abs(1 - tabc[i][5]) for i in (1, 2))
    add(('stmt', 'Proposition 3 (closure under improvement).', r'(a) With the memory of the filter, the greedy '
              r'improvement of a belief rule $q_t=-k\hat z_{t|t}$ is the belief rule with the gain $(R+B^{\top}P_kB)^{-1}'
              r'B^{\top}P_kA$, where $P_k$ is the cost-to-go matrix of $k$: the class is closed, and the iteration '
              r'converges quadratically to $K$. (b) With the memory of a window, the greedy improvement of a window '
              r'rule, given all records, combines the Kalman filter with the state of the rule. On the records of the '
              r'old rule it coincides with a window rule when the old rule is a belief rule (Theorem 6), but, once '
              r'deployed, it is a rule of higher order, which in general is not a rule on the same window.'))
    add(('p', r'Part (a) is Hewer’s iteration ' + cite('hewer1971') + r', policy iteration for the Riccati equation, '
              r'applied to the separated problem ' +
              cite('wonham1968') + r'. Starting from the belief rule with $g=0.4$, which is the rule of timid operators '
              r'without their unplanned variation, it '
              r'reduced the excess from ' + pc(hs[0], 1) + r' to ' +
              pc(hs[1], 1) + r', ' + pc(hs[2], 2) + r', ' + pct(hs[3]) + r' and ' + pct(hs[4]) + r' in four steps; '
              r'from the belief rule with $g=0.8$ it went from ' + pc(hw[0.8][1], 2) + r' to ' + pct(hw[0.8][2], 3) +
              r' in one step. For part (b), the '
              r'improvements of the belief rules with $g=0.8$ and $0.4$ coincide with window functions on the records '
              r'of those rules (the share of variance explained is 1 to within ' + sci(r2q, 1) + r'). As rules, however, '
              r'they have McMillan degrees (the number of states of a minimal realisation) of ' +
              str(int(tabc[1][3])) + r' and ' + str(int(tabc[2][3])) + r' instead of '
              r'four, and the window rules that match them on the old records do not stabilise the aquifer. Projected '
              r'policy iteration, which improves the rule and then fits a window rule on the old records, therefore '
              r'leaves the stable set. It did so from every start (Fig. {{fland}}c), the optimum included. From the '
              r'optimum, the rounding errors, ' +
              pct(abs(api0[2])) + r' after three steps, grew by ' + f(min(gro), 1) + r' to ' + f(max(gro), 1) + r' orders of magnitude per step, to ' +
              pct(api0[4]) + r' after five steps and ' + pc(api0[6], 1) + r' after seven, and the rule of the eighth '
              r'step was unstable. The optimum is thus a repelling fixed point of projected policy iteration, but an '
              r'attracting one of gradient descent.'))
    add(('p', r'Here the two mechanisms behind modern policy optimisation meet in a setting where both can be computed '
              r'exactly. Natural and trust-region policy gradients, and the clipped objective of proximal policy '
              r'optimisation, move by small steps within the class ' + cite('amari1998') + r'. They inherit the '
              r'landscape of Proposition 2: slow where its Hessian is ill-conditioned and, on the exact window, free of '
              r'other limits in 100 starts. Soft policy iteration, the scheme behind soft actor-critic, improves greedily '
              r'and then projects back onto the class ' + cite('cen2022') + r'. Its guarantees assume a Markov state, one '
              r'that summarises all of the relevant past, and a window of the records is a sufficient state only for '
              r'the belief rules, and only on their own records (Theorem 6b): this is exactly the closure that fails in '
              r'Proposition 3. The argument concerns the mechanisms, not any particular implementation.'))
    add(('img', 'fland', 16.5))
    add(('cap', r'Fig. {{fland}}. The landscape of window rules (Propositions 2 and 3). (a) Median (solid) and 90% '
                r'quantile (dotted) of the gap $(J-J_{\lim})/J^{*}$ along gradient descent from 100 random stabilising '
                r'starts, for ' + ('six' if w6 is not None else 'five') + r' windows (past rates + readings). (b) Gap at the end of the quasi-Newton finish for '
                r'every start (p: past readings without the current one)' + ''.join(r'; one start on the window of ' + names[k] + r' stalled '
                r'near the edge of the stable set' for k in stalled) + r'. (c) Policy iteration: exact, with the memory of the filter, from the belief rule with $g=0.4$ '
                r'(filled), and projected on the window from the optimum and from the best rules on three '
                r'short windows (open); a cross marks an unstable rule.'))
    return B
