"""VITET-GO article, part B: the excess identity (Section 3), the years of logs (Section 4) and the value of the
logs and of the monitoring network (Section 5)."""
from vitet_common import cite, f, pc, sci, sci_up, sig, thou, wlist


NLNAMES = {
    'trigger: act only when salinity estimate > 0.5 sd': 'trigger: act only when the estimated salinity exceeds 0.5 of its sd',
    'pump capacity: optimal rule clipped at +-1.5 sd': r'pump capacity: optimal rule clipped at $\pm1.5$ sd of its rate',
    'cubic operators: q = -K o - 0.3 (K o)^3': r'cubic rule $q=-Ko-0.3(Ko)^{3}$',
    'optimal rule + Laplace noise, sd 0.1': 'optimal rule plus Laplace noise, sd 0.1',
    'optimal rule + uniform noise, sd 0.1': 'optimal rule plus uniform noise, sd 0.1',
    'pump capacity: optimal rule clipped at +-2.5 sd': r'pump capacity: optimal rule clipped at $\pm2.5$ sd of its rate',
    'cubic operators: q = -K o - 0.03 (K o)^3': r'cubic rule $q=-Ko-0.03(Ko)^{3}$',
}
LINNAMES = {
    'operators, optimal gain, e sd 0.1': r'careful operators, $g=1$, $\sigma_e=0.1$',
    'operators, 0.8 x gain, e sd 0.1': r'operators with $g=0.8$, $\sigma_e=0.1$',
    'operators, 0.4 x gain (timid), e sd 0.1': r'timid operators, $g=0.4$, $\sigma_e=0.1$',
    'optimal gain + white dither sd 0.10': r'careful operators plus white dither, $\sigma_d=0.1$',
    'optimal gain + AR(1) dither sd 0.10, phi 0.9': r'careful operators plus dither, $\sigma_d=0.1$, $\varphi=0.9$',
    'optimal gain + AR(1) dither sd 0.10, phi 0.98': r'careful operators plus dither, $\sigma_d=0.1$, $\varphi=0.98$',
    '0.8 x gain + white dither sd 0.10': r'operators with $g=0.8$ plus white dither, $\sigma_d=0.1$',
    '0.8 x gain + AR(1) dither sd 0.10, phi 0.98': r'operators with $g=0.8$ plus dither, $\sigma_d=0.1$, $\varphi=0.98$',
    "operators' model with clay retention 0.95": r'operators whose model has clay retention 0.95',
    'plug-in rule of the model 0.9 theta*': r'optimal rule of the model $0.9\,\theta_0$ (phys4)',
}


def part(R, s):
    B = []
    add = B.append
    b = R['base']
    Js, W = b['Jstar'], b['W']
    E1, E2, E3, E4, E5 = R['E1'], R['E2'], R['E3'], R['E4'], R['E5']
    lin = {x['name']: x for x in E1['lin']}
    nl = E1['nl']
    unif = next(x for x in nl if 'uniform' in x['name'])
    gapmax = max(abs(x['gap']) for x in E1['lin'])
    gap_s = sci_up(gapmax) if gapmax > 0 else r'$10^{-16}$'
    colour = E1['colour']
    p4, p8 = E2['phys4'], E2['phys8']

    # ------------------------------------------------------------------------------------------- 3 Identity
    add(('h', '#. The exact excess cost of any pumping rule <<s_ident>>'))
    add(('p', r'How far is a learnt rule from the best one? Nothing in the weights of a network answers this. The '
              r'usual answer is to run the rule and the optimal rule side by side in a simulator and to compare '
              r'their average costs, a difference of two noisy means of the same size. The following identity '
              r'replaces that difference by a mean of squares that needs only the records of the rule itself.'))
    add(('stmt', 'Theorem 1 (excess identity).', r'Let $\pi$ be a rule that uses the records only: its rate $q_t$ '
              r'is a function of the readings $y_{0:t}$, of the past rates $q_{0:t-1}$ and of a randomisation '
              r'independent of the noise of the aquifer. Let $\sup_t\mathbb{E}(|z_t|^{2}+q_t^{2})<\infty$ under '
              r'$\pi$, and let $\hat z_{t|t}$ be the steady Kalman filter of the true aquifer run on the records '
              r'that $\pi$ produces, started from its steady state, with $z_0$ drawn from the steady prediction of the '
              r'filter, independently of the noise. Then for every horizon $T$'))
    add(('eq', 'idT', [r'\frac{1}{T}\sum_{t=0}^{T-1}\mathbb{E}\,\mathcal{C}_t=J^{*}+\frac{1}{T}\sum_{t=0}^{T-1}W\,\mathbb{E}'
                       r'\big(q_t+K\hat z_{t|t}\big)^{2}',
                       r'+\frac{1}{T}\Big(\mathbb{E}\,\hat z_{0|0}^{\top}P\hat z_{0|0}-\mathbb{E}\,\hat z_{T|T}^{\top}'
                       r'P\hat z_{T|T}\Big),']))
    add(('stmt', '', r'and therefore'))
    add(('eq', 'ident', r'J(\pi)-J^{*}=\lim_{T\to\infty}\frac{1}{T}\sum_{t=0}^{T-1}W\,\mathbb{E}\big(q_t-q^{*}_t'
                        r'\big)^{2},\qquad q^{*}_t=-K\hat z_{t|t},'))
    add(('stmt', '', r'whenever either side exists.'))
    add(('p', r'The proof (Appendix A) completes the square in the one-step Bellman equation of the belief and sums '
              r'over time, the argument by which the optimality of the certainty-equivalent rule is proved ' +
              cite('wonham1968') + r'; what is new is its use as an exact measure of any learnt rule. Three '
              r'features of the identity matter. First, nothing is assumed about the form of the '
              r'rule: it may be non-linear, randomised or time-varying, a neural network or a person, and the '
              r'identity is exact, not a limit in a small parameter. Second, $q^{*}_t$ is the action that the '
              r'optimal rule would take given the records that $\pi$ produced, not the action along the optimal '
              r'closed loop, so the identity needs the records of $\pi$ and the model, and no second run. Third, '
              r'the summand is the regret of one month: the advantage of the action $q_t$ in the belief '
              r'$\hat z_{t|t}$ is exactly $W(q_t+K\hat z_{t|t})^{2}$. The identity is thus the belief-space form of '
              r'the performance-difference identity on which the global guarantees of policy gradient rest ' +
              cite('bhandari2024') + r', and of the cost-difference lemma of linear-quadratic state feedback ' +
              cite('hu2023') + r', extended here to every rule that uses the records only.'))
    add(('stmt', 'Corollary 1 (operators, dithers and certificates).', r'(a) Operators with $g=1$ whose model is '
              r'true lose exactly $W(\sigma_e^{2}+\sigma_d^{2})$, whatever the spectra of $e_t$ and $d_t$, if the two '
              r'are independent of each other and of the noise. (b) For $g\neq1$ their loss depends on the spectrum '
              r'of $d_t$. (c) In a simulated aquifer, the mean $\hat\Delta_T=T^{-1}\sum_{t<T}W(q_t+K\hat z_{t|t})^{2}$ '
              r'along a stationary simulation of $\pi$ is an unbiased, non-negative estimate of $J(\pi)-J^{*}$ whose '
              r'variance does not contain the variance of the cost.'))
    add(('proof', r'(a) With their model true, the operators’ filter is $o_t=\hat z_{t|t}$, so $q_t+K\hat z_{t|t}='
                  r'e_t+d_t$ and Theorem 1 gives $W\,\mathbb{E}(e_t+d_t)^{2}$. (b) With $g\neq1$, $q_t+K\hat z_{t|t}=(1-g)'
                  r'K\hat z_{t|t}+e_t+d_t$, and $\hat z_{t|t}$ depends on the past of $d$ through the aquifer, so the '
                  r'second moments depend on the autocovariances of $d$. (c) In stationarity every summand of '
                  r'Eq. [[ident]] has the same mean.'))
    add(('h2', '#. Verification'))
    add(('p', r'For linear rules both sides of Theorem 1 are computed exactly: the joint state of the aquifer, the '
              r'operators’ filter, the true filter and the dither is a linear Gaussian system, whose stationary '
              r'covariance solves one Stein equation, summed by squaring ' + cite('smith1968') + r'. Table '
              r'{{tlin}} lists ten cases. The two sides differ by less than ' + gap_s + r' in absolute value, the '
              r'rounding of double precision. The careful operators lose '
              + pc(lin['operators, optimal gain, e sd 0.1']['rel'], 2) + r' of $J^{*}$, which is $W\sigma_e^{2}/'
              r'J^{*}$; adding a dither of standard deviation 0.1 doubles this to ' +
              pc(lin['optimal gain + white dither sd 0.10']['rel'], 2) + r' whether the dither is white or has '
              r'the memory 0.9 or 0.98, as Corollary 1(a) says. At $g=0.8$ the same dither costs ' +
              pc(colour[0][1], 2) + r' of $J^{*}$ when white and ' + pc(colour[-1][1], 2) + r' with the memory '
              r'0.995 (Fig. {{fident}}c): away from the optimal gain, a slow dither costs more.'))
    rows = []
    for x in E1['lin']:
        rows.append([LINNAMES[x['name']], f(x['J'], 5), f(100 * x['excess'] / Js, 4), f(100 * x['identity'] / Js, 4),
                     '0' if x['gap'] == 0 else sci(abs(x['gap']), 1)])
    add(('cap', r'Table {{tlin}}. Excess cost of linear rules, computed exactly from Stein equations: the average '
                r'cost $J(\pi)$; its excess over $J^{*}=' + f(Js, 5) + r'$ (% of $J^{*}$); the right-hand side of '
                r'Eq. [[ident]] on the records of the rule (% of $J^{*}$); and the absolute difference of the two.'))
    add(('table', [r'Rule', r'$J(\pi)$', r'$J(\pi)-J^{*}$', r'Identity', r'Difference'], rows,
         [7.4, 2.0, 2.3, 2.3, 2.6], 10))
    add(('p', r'For non-linear rules the identity is checked by simulation: 200 independent chains of 2400 months, '
              r'each run under the rule and, with the same forcing and record noise, under the optimal rule, so '
              r'that the paired difference of costs is a fair competitor. Table {{tnl}} and Fig. {{fident}}a show '
              r'seven rules: a pump capacity that clips the optimal action, a trigger that acts only when the '
              r'estimated salinity is high, cubic rules, and the optimal rule with non-Gaussian noise. The two '
              r'estimates agree within two standard errors in every case, and the identity is the more precise '
              r'one, by a factor of up to ' + f(max(x['var_ratio'] for x in nl), 0) + r' in variance (Fig. '
              r'{{fident}}b). For the optimal rule with uniform noise the exact excess is known, $W\sigma^{2}$, or ' +
              pc(lin['operators, optimal gain, e sd 0.1']['rel'], 3) + r' of $J^{*}$: the identity gives ' +
              f(100 * unif['ident_mean'], 4) + r'% $\pm$ ' + f(100 * unif['ident_se'], 4) + r'%, the paired runs ' +
              f(100 * unif['paired_mean'], 3) + r'% $\pm$ ' + f(100 * unif['paired_se'], 3) + r'%. Against two '
              r'independent runs, which a learner without common random numbers would compare, the variance falls '
              r'by a factor of about ' + thou(float(sig((unif['plain_se'] / unif['ident_se']) ** 2, 2))) +
              r'. The gain is largest where it matters: for rules close to the optimum, whose excess is small '
              r'against the noise of the cost.'))
    rows = []
    for x in nl:
        rows.append([NLNAMES[x['name']], f(100 * x['paired_mean'], 3) + r' $\pm$ ' + f(100 * x['paired_se'], 3),
                     f(100 * x['ident_mean'], 3) + r' $\pm$ ' + f(100 * x['ident_se'], 3), f(x['var_ratio'], 1)])
    add(('cap', r'Table {{tnl}}. Excess cost of non-linear rules (% of $J^{*}$, mean $\pm$ standard error over 200 '
                r'chains of 2400 months): paired runs with common random numbers, and the identity of Theorem 1 on '
                r'the records of the rule alone; last column, the ratio of the two variances.'))
    add(('table', [r'Rule', r'Paired runs', r'Identity', r'Variance ratio'], rows, [7.8, 3.2, 3.2, 2.4], 10))
    add(('img', 'fident', 16.5))
    add(('cap', r'Fig. {{fident}}. The excess identity (Theorem 1). (a) Excess cost of seven non-linear or '
                r'non-Gaussian rules from paired runs of the rule and of the optimal rule (open circles) and from '
                r'the identity on the records of the rule alone (filled diamonds), with 95% intervals; 200 chains of '
                r'2400 months. (b) Ratio of the variances of the two estimates. (c) Extra cost of a dither of '
                r'standard deviation 0.1 against its memory $\varphi$, for careful operators ($g=1$) and for '
                r'operators with $g=0.8$; at $g=1$ it equals $W\sigma_d^{2}/J^{*}$ for every $\varphi$.'))

    # ------------------------------------------------------------------------------------------- 4 Years
    add(('h', '#. How many years of logs <<s_years>>'))
    add(('p', r'Let the learner know a class of physical models $\{\theta\in\Theta\subset\mathbb{R}^{p}\}$ that '
              r'contains the true aquifer $\theta_0$, and let it see the logs of $N$ months. Write $\pi_\theta$ for '
              r'the optimal rule of the model $\theta$ and $\hat\pi_N$ for the rule that a learner outputs. Its '
              r'loss is the excess cost on the true aquifer, $\ell_\theta(\hat\pi_N)=J_\theta(\hat\pi_N)-'
              r'J^{*}_\theta$, a mean square by Theorem 1. Two matrices decide how fast it can fall. The first is '
              r'the Fisher information of the logs per month,'))
    add(('eq', 'fisher', r'I=\lim_{N\to\infty}\frac{1}{N}\,\mathrm{Cov}\big(\nabla_\theta\log p_\theta(y_{1:N}\mid '
                         r'q_{1:N})\big),'))
    add(('p', r'the information of the records given the rates. The likelihood of the logs also has a factor for '
              r'the rates given the records, the operators’ rule, but that factor does not depend on $\theta$; so '
              r'$I$ is the same whether the learner knows the operators’ rule or not. The second is the curvature '
              r'of the true cost of the optimal rules of nearby models,'))
    add(('eq', 'Gdef', r'G=\tfrac{1}{2}\,\nabla^{2}_{\theta}\,J_{\theta_0}(\pi_{\theta})\big|_{\theta=\theta_0}.'))
    add(('stmt', 'Theorem 2 (the floor of the years).', r'Let the logs be locally asymptotically normal at '
              r'$\theta_0$ with the information $I\succ0$, and let the rules of the learner lie in a family '
              r'$\{\pi_\vartheta:\vartheta\in U\subset\mathbb{R}^{r}\}$ that contains the optimal rules '
              r'$\pi_{\psi(\theta)}$ of the models near $\theta_0$, with $\psi$ differentiable and the excess cost '
              r'locally quadratic, $\ell_\theta(\pi_\vartheta)=(\vartheta-\psi(\theta))^{\top}G_U(\vartheta-'
              r'\psi(\theta))+o(|\vartheta-\psi(\theta)|^{2})$ with $G_U\succ0$, uniformly for $\theta$ near '
              r'$\theta_0$, and bounded '
              r'away from zero outside every neighbourhood of $\psi(\theta)$. Then every learner whose rules lie in '
              r'the family obeys'))
    add(('eq', 'floor', r'\lim_{M\to\infty}\lim_{c\to\infty}\liminf_{N\to\infty}\sup_{|\theta-\theta_0|\le c/\sqrt{N}}'
                        r'\mathbb{E}_\theta\min\big\{N\,\ell_\theta(\hat\pi_N),M\big\}\;\ge\;F=\mathrm{tr}\big(G\,I^{-1}'
                        r'\big),'))
    add(('stmt', '', r'with $G=\dot\psi^{\top}G_U\dot\psi$ as in Eq. [[Gdef]]. The optimal rule of the maximum '
              r'likelihood estimate attains the floor: $N\,\ell_{\theta_0}(\pi_{\hat\theta_N})$ converges in law to '
              r'$\sum_i\lambda_i\chi^{2}_{1,i}$, where $\lambda_i$ are the eigenvalues of $I^{-1/2}GI^{-1/2}$ and '
              r'the $\chi^{2}_{1,i}$ are independent, a law with mean $F$.'))
    add(('p', r'The floor binds every learner whose rules lie in such a regular family, '
              r'whatever it does with the logs: maximum likelihood, model-free fitting of a value function, or a '
              r'policy search over the linear rules on a window of the records, which contain these rules exactly '
              r'(Section <<s_window>>). A deep agent trained in a model fitted to the logs meets the floor through its '
              r'model (Section <<s_deep>>). '
              r'It is a statement about the instance, the aquifer, its logs and the model class, not about the '
              r'worst case. Reading it as years gives the number this paper is named after:'))
    add(('eq', 'years', r'Y_\varepsilon=\frac{F}{12\,\varepsilon J^{*}}\quad\text{years of logs for a mean excess cost '
                        r'of }\varepsilon J^{*}.'))
    add(('stmt', 'Proposition 1 (exact information and curvature).', r'(a) Let $\varepsilon_t$ be the innovations '
              r'of the Kalman predictor of the model $\theta$ run on the logs, with covariance $\Sigma_n(\theta)$. '
              r'Then'))
    add(('eq', 'Iexact', r'I_{jk}=\mathbb{E}\big[(\partial_j\varepsilon_t)^{\top}\Sigma_n^{-1}\partial_k\varepsilon_t\big]'
                         r'+\tfrac{1}{2}\,\mathrm{tr}\big(\Sigma_n^{-1}\partial_j\Sigma_n\,\Sigma_n^{-1}\partial_k'
                         r'\Sigma_n\big),'))
    add(('stmt', '', r'where the expectation is read from the stationary covariance of the joint state of the '
              r'aquifer, the operators’ filter, the predictor and its $p$ derivatives, which solves one Stein '
              r'equation. (b) The Hessian of the true cost of the optimal rules of nearby models is $H=2G$ with'))
    add(('eq', 'Gexact', r'G_{jk}=W\,\mathbb{E}\big[\xi_{j,t}\,\xi_{k,t}\big],\qquad \xi_{j,t}=\partial_{\theta_j}\big(-K_'
                         r'\theta\,\hat z^{\theta}_{t|t}\big)\big|_{\theta_0},'))
    add(('stmt', '', r'the derivative of the action of the optimal rule of $\theta$ along the optimal closed loop with '
              r'the records held fixed; the derivatives of $K_\theta$ and of the filter solve Stein equations.'))
    add(('p', r'Part (b) is a second-order reading of Theorem 1: the excess of $\pi_\theta$ is, with $\bar{\mathbb{E}}$ the stationary mean, $W\bar{\mathbb{E}}'
              r'(q^{\theta}_t-q^{*}_t)^{2}$, and $q^{\theta}_t-q^{*}_t=(\theta-\theta_0)^{\top}\xi_t+O(|\theta-'
              r'\theta_0|^{2})$, while the change of the closed loop enters only at third order. The quantity '
              r'$\tfrac{1}{2}\mathrm{tr}(HI^{-1})$ that appears in discussions of the cost of certainty equivalence '
              r'is therefore the same number as the floor $\mathrm{tr}(GI^{-1})$. Both matrices take less than a '
              r'second to compute (' + f(p4['tI'], 2) + r' s for $I$, ' + f(p4['tH'], 2) + r' s for $H$ in phys4). '
              r'Finite-difference Hessians of the asymptotic negative log-likelihood and of the plug-in cost agree '
              r'with them to relative errors that fall with the step as the square of the step, from ' +
              sci(p4['fd'][0][1], 1) + r' to ' + sci(p4['fd'][-1][1], 1) + r' for $I$ and from ' +
              sci(p4['fd'][0][2], 1) + r' to ' + sci(p4['fd'][-1][2], 1) + r' for $H$; the years they give '
              r'converge to the exact ' + f(p4['years1'], 3) + r'.'))
    add(('h2', '#. The years of the test aquifer'))
    t = E2['tab']
    add(('p', r'With the logs of careful operators ($g=1$, $\sigma_e=0.1$), the floor of phys4 is $F=' +
              f(p4['F'], 4) + r'$: a learner needs ' + f(p4['years1'], 1) + r' years of logs for a mean excess '
              r'of 1% of $J^{*}$ and ' + f(p4['years01'], 0) + r' years for 0.1%. Freeing four more coefficients '
              r'(phys8) raises the floor to ' + f(p8['F'], 3) + r', or ' + f(p8['years1'], 1) + r' years for 1%: '
              r'what a learner knows about the physics is worth ' + f(p8['years1'] - p4['years1'], 1) +
              r' years of logs. Table {{tyears}} gives the years for three levels of unplanned variation and for '
              r'careful and timid operators. More unplanned variation shortens the years a little, from ' +
              f(t[0][3], 1) + r' to ' + f(t[2][3], 1) + r' when $\sigma_e$ grows tenfold; timid operators halve '
              r'them, to ' + f(t[4][3], 1) + r' years, at the price of a loss of ' + pc(t[4][2], 0) + r' of $J^{*}$ '
              r'while they operate (Section <<s_cover>>).'))
    rows = []
    for r in t:
        rows.append([f(r[0], 1), f(r[1], 2), f(100 * r[2], 1), f(r[3], 1), f(r[4], 0), f(r[5], 1), f(r[6], 0)])
    add(('cap', r'Table {{tyears}}. Years of logs for a mean excess cost of 1% and 0.1% of $J^{*}$ (Eq. [[years]]), '
                r'for operators with the gain factor $g$ and the unplanned variation $\sigma_e$; the third column '
                r'is the loss of the operators themselves.'))
    add(('table', [r'$g$', r'$\sigma_e$', r'Loss of the operators (%)', r'phys4, 1%', r'phys4, 0.1%', r'phys8, 1%',
                   r'phys8, 0.1%'], rows, [1.3, 1.3, 3.2, 2.3, 2.5, 2.3, 2.5], 10, [('', 3), ('Years of logs', 4)]))
    ev = p4['ev']
    sh, cr = p4['share'], p4['crlb_sd10']
    th0 = [0.3, 0.5, 0.9, 0.1]                                  # phys4: beta_q, a_Xh, a_XX, a_Xc
    rel_eq = (p4['G'][2][2] * th0[2] ** 2 / (p4['G'][3][3] * th0[3] ** 2)) ** 0.5
    add(('p', r'The floor is spread unevenly over the parameters. The eigenvalues of $I^{-1/2}GI^{-1/2}$ for phys4 '
              r'are ' + ', '.join(f(x, 3) for x in ev) + r': the largest carries ' + pc(ev[0] / sum(ev), 0) +
              r' of the floor and the smallest ' + pc(ev[-1] / sum(ev), 0) + r'. The coefficient that couples the '
              r'clay salt to the toe is by far the least known: after ten years of logs its Cramér–Rao standard '
              r'deviation is ' + f(cr[3], 3) + r', ' + pc(cr[3] / 0.1, 0) + r' of its value, against ' +
              pc(cr[2] / 0.9, 1) + r' for the persistence of the toe. Yet the diagonal terms $G_{jj}(I^{-1})_{jj}$ '
              r'of the two are almost equal, ' + pc(sh[3], 0) + r' and ' + pc(sh[2], 0) + r' of $F$, because the '
              r'cost is far more sensitive to the persistence of the toe, which sets how fast an uncontrolled toe '
              r'advances: taken one at a time, a relative error of 1% in the persistence costs as much as one of ' +
              f(rel_eq, 0) + r'% in the coupling. The floor weighs ignorance by what it costs, not by how large it '
              r'is.'))
    add(('h2', '#. A Monte Carlo check of the floor'))
    T4 = E3['phys4']['tab']
    lq = E3['phys4']['lim_q']
    tx = {int(r[0]): r for r in T4}
    has8 = 'phys8' in E3
    nconv = min(r[2] for r in T4)
    conv = ('every fit converged without the Levenberg\u2013Marquardt fallback' if min(r[10] for r in T4) == 1 else
            'a Levenberg\u2013Marquardt continuation took over where scoring stalled')
    assert nconv == 1, 'some maximum likelihood fits did not converge'
    mc8 = ''
    if has8:
        T8 = sorted(E3['phys8']['tab'], key=lambda r: r[0])
        lq8 = E3['phys8'].get('lim_q')
        nok = [int(round(r[2] * r[1])) for r in T8]
        dmx = max(abs(r[5] - r[11]) for r in T8)
        conv8 = ('' if min(nok) == int(T8[0][1]) else
                 r'; ' + wlist([str(n) for n in nok]) + r' of the fits passed the convergence test, the others '
                 r'stopped at the iteration cap of the Levenberg–Marquardt continuation and are kept, which '
                 r'changes $N$ times the mean by at most ' + f(dmx, 2))
        mc8 = (r' With the eight coefficients of phys8 (floor ' + f(p8['F'], 3) + r'; ' + str(int(T8[0][1])) +
               r' records of each length' + conv8 + r'), $N$ times the mean excess of the stabilising rules was ' +
               wlist([f(r[5], 2) + r' at ' + f(r[0] / 12, 0) + r' years (' + f(r[7], 2) + r' times the floor)'
                      for r in T8], 'and') + r', and $N$ times the median ' + wlist([f(r[8], 2) for r in T8]) +
               ('' if lq8 is None else r' against ' + f(lq8[0], 2) + r' for the limit law') + r'; ' +
               ('no fitted model gave an unstable rule.' if all(r[3] == 0 for r in T8) else
                r'the share of unstable rules was ' + wlist([pc(r[3], 0) for r in T8]) + r'.'))
    add(('p', r'A floor is a limit; the question for practice is how close a learner gets to it with logs of a '
              r'realistic length. The likelihood learner was run 200 times for each of six record lengths, from 10 '
              r'to 200 years of logs of careful operators: each time the four coefficients of phys4 were fitted by '
              r'maximum likelihood (Fisher scoring with backtracking; ' + conv + r'), the '
              r'optimal rule of the fitted model was deployed on the true aquifer, and its excess cost was computed '
              r'exactly. Table {{tmc}} and Fig. {{fyears}}a give the result. With ten years of logs, ' +
              pc(tx[120][3], 0) + r' of the fitted models gave rules that do not stabilise the true aquifer: the '
              r'feedback of the clays is then left uncontrolled. The stabilising rules had a mean excess of ' +
              pc(tx[120][4], 1) + r' of $J^{*}$, ' + f(tx[120][7], 1) + r' times the floor. The mean fell towards '
              r'the floor as the logs grew, to ' + f(tx[600][7], 2) + r' times at 50 years and ' +
              f(tx[2400][7], 2) + r' at 200 years, and no unstable rule occurred from 50 years on. The median, '
              r'however, was close to that of the limit law from the start: $N$ times the median excess was ' + f(tx[120][8], 2) +
              r' at ten years and ' + f(tx[2400][8], 2) + r' at 200 years, against ' + f(lq[0], 2) + r' for the '
              r'limit law. At 200 years the distribution is close to the limit law of Theorem 2 (Fig. {{fyears}}b), '
              r'with a heavier upper tail: its 90% quantile is ' + f(tx[2400][9], 2) + r' against ' + f(lq[1], 2) +
              r'. The remaining gap comes from the cubic terms of the excess cost and the skewness of the estimate, '
              r'both of relative order $N^{-1/2}$. The limit law describes the typical record from ten years on; the '
              r'mean of short logs is dominated by a few fitted models that are nearly unstable, a risk that no '
              r'average-case analysis shows.' + mc8))
    rows = []
    for r in T4:
        rows.append([f(r[0] / 12, 0), pc(r[3], 1), pc(r[4], 2), f(r[5], 2) + r' $\pm$ ' + f(r[6], 2), f(r[7], 2),
                     f(r[8], 2), '–' if r[9] is None else f(r[9], 2)])
    add(('cap', r'Table {{tmc}}. The likelihood learner (phys4) against the floor $F=' + f(p4['F'], 3) + r'$: 200 '
                r'records for each length. Share of fitted models whose optimal rule does not stabilise the true '
                r'aquifer; mean excess cost of the stabilising rules; $N$ times that mean (with its standard '
                r'error) and its ratio to the floor; median and 90% quantile of $N$ times the excess (an unstable '
                r'rule counts as infinite; – where more than 10% are unstable). Limit law: median ' + f(lq[0], 3) +
                r', 90% quantile ' + f(lq[1], 3) + r'.'))
    add(('table', [r'Years', r'Unstable', r'Mean excess', r'$N\times$mean', r'Ratio to $F$', r'Median', r'90%'],
         rows, [1.5, 2.0, 2.4, 3.2, 2.4, 2.0, 1.8], 10))
    add(('img', 'fyears', 16.5))
    add(('cap', r'Fig. {{fyears}}. The years of logs (Theorem 2). (a) $N$ times the excess cost of the likelihood '
                r'learner: mean with 95% interval and median over 200 records, against the floors of phys4 and '
                r'phys8 (dashed). (b) Distribution of $N$ times the excess at 200 years against the limit law '
                r'$\sum_i\lambda_i\chi^{2}_{1,i}$. (c) Years of logs for a mean excess of 1% against the unplanned '
                r'variation of the operators, for careful ($g=1$, filled) and timid ($g=0.4$, open) operators, with '
                r'phys4 (blue) and phys8 (orange).'))

    # ------------------------------------------------------------------------------------------- 5 Coverage
    add(('h', '#. Which logs teach fastest <<s_cover>>'))
    add(('p', r'Operators can make their logs more informative in two ways: by changing their rule, which changes '
              r'the closed loop the logs record, or by adding a planned perturbation to the rate. Both cost money '
              r'while they last. The question is which saves more years for the same cost.'))
    add(('stmt', 'Theorem 3 (square-root law).', r'Let the operators use the gain $K+\Delta$ with their model true, '
              r'an unplanned variation $\sigma_e\ge0$ and logs whose information is positive definite at '
              r'$\Delta=0$; let $C(\Delta)$ be their extra cost against $\Delta=0$ and $F(\Delta)$ the floor of '
              r'their logs. Then (i) $C(\Delta)=\Delta M_q\Delta^{\top}+O(|\Delta|^{3})$ with $M_q=W\,\mathrm{Cov}'
              r'(\hat z_{t|t})$ under the rule with $\Delta=0$; (ii) $F(\Delta)=F(0)+\nabla F\,\Delta^{\top}+O(|\Delta|^{2})$; '
              r'(iii) if $\nabla F\neq0$, the detuning of extra cost $\kappa$ along'))
    add(('eq', 'dstar', r'\Delta^{*}=-\sqrt{\kappa}\;\frac{\nabla F\,M_q^{-1}}{\big(\nabla F\,M_q^{-1}\nabla F^{\top}\big)'
                        r'^{1/2}}\quad\text{lowers the floor by}\quad\sqrt{\kappa\,\nabla F\,M_q^{-1}\nabla F^{\top}}'
                        r'+O(\kappa),'))
    add(('stmt', '', r'while a planned perturbation of the same cost, $\sigma_d^{2}=\kappa/W$, lowers it by '
              r'$O(\kappa)$, whatever its spectrum.'))
    add(('proof', r'(i) By Theorem 1 with $o_t=\hat z_{t|t}$, $q_t+K\hat z_{t|t}=-\Delta\hat z_{t|t}+e_t$, and $e_t$ is '
                  r'independent of $\hat z_{t|t}$, so $C(\Delta)=W\,\mathbb{E}_\Delta(\Delta\hat z_{t|t})^{2}$ under the '
                  r'detuned loop, whose covariance differs from that of the optimal loop by $O(|\Delta|)$. (ii) The '
                  r'stationary covariance of the joint state is smooth in $\Delta$ near 0, so is $I(\Delta)$, and so '
                  r'is its inverse, since $I(0)\succ0$. (iii) Maximising $-\nabla F\,\Delta^{\top}$ under $\Delta M_q'
                  r'\Delta^{\top}=\kappa$ gives $\Delta^{*}$. A perturbation enters the joint state as an independent '
                  r'input, so the stationary covariance, and with it $I$, is affine in $\sigma_d^{2}$, and $F$ changes '
                  r'by $O(\sigma_d^{2})=O(\kappa)$.'))
    rate = E4['rate_star'] * Js ** 0.5 / E4['F1']
    rg = E4['rate_g'] * Js ** 0.5 / E4['F1']
    ray = {round(r[0], 6): r for r in E4['ray']}
    dw = {round(r[0], 6): r for r in E4['dw']}
    F1 = E4['F1']
    cut = [-d / k for d, k in zip(E4['dstar'], E4['K'])]          # relative cut of each gain along the steepest
    assert all(c > 0 for c in cut), 'the steepest detuning is not timid in every state'
    drop_s = (F1 - ray[0.0001][2]) / F1
    drop_w = (F1 - dw[0.0001][3]) / F1
    add(('p', r'For the test aquifer the steepest detuning lowers the floor by the share $' + f(-rate, 2) +
              r'\sqrt{\kappa}$ for an extra cost of $\kappa J^{*}$ (the second-order cost formula is accurate to ' +
              pc(E4['chk2'][0] / E4['chk2'][1] - 1, 1) + r' at $\kappa=10^{-4}$). An extra cost of 0.01% of '
              r'$J^{*}$ thus buys a floor ' + pc(drop_s, 2) + r' lower, while a white perturbation of the same cost '
              r'buys ' + pc(drop_w, 4) + r', ' + f(drop_s / drop_w, 0) + r' times less. Making the operators '
              r'uniformly timid, $K_{\mathrm{op}}=gK$, is nearly as good as the steepest detuning: its rate is $' +
              f(-rg, 2) + r'\sqrt{\kappa}$, ' + pc(E4['rate_g'] / E4['rate_star'], 0) + r' of the steepest. The '
              r'steepest detuning also makes the operators timid in every state, but unevenly: per unit of the '
              r'optimal gain it cuts the gain on the clay salt ' + f(cut[3] / cut[0], 0) + r' times as much as that '
              r'on the soil moisture, and the gains on the toe and the head ' + f(cut[2] / cut[0], 0) + r' and ' +
              f(cut[1] / cut[0], 0) + r' times as much. It withholds control most from the slow states, whose '
              r'response the logs must reveal. Table {{tcover}} compares the four ways at equal cost (Fig. '
              r'{{fcover}}a). '
              r'At a budget of 2% of $J^{*}$, a detuning shortens the years from ' + f(E4['years1'], 1) + r' to '
              + f(E4['eq'][1][3], 1) + r', a white perturbation only to ' + f(E4['eq'][1][4], 1) + r' and a slow '
              r'one with the memory 0.98 to ' + f(E4['eq'][1][5], 1) + r'. A slow perturbation is worth more than '
              r'a white one of the same cost, because it excites the slow states, but less than a detuning.'))
    rows = []
    for r in E4['eq']:
        rows.append([pc(r[0], 1), f(r[1], 3), f(r[2], 2), f(r[3], 2), f(r[4], 2), f(r[5], 2)])
    add(('cap', r'Table {{tcover}}. Years of logs for a mean excess of 1% (phys4) when the operators spend an extra '
                r'cost, as a share of $J^{*}$, on a gain factor, on the steepest detuning of Theorem 3, or on a '
                r'planned perturbation, white or with the memory $\varphi=0.98$. Without extra cost: ' +
                f(E4['years1'], 2) + r' years.'))
    add(('table', [r'Extra cost', r'$g$', r'Gain factor', r'Steepest', r'White', r'$\varphi=0.98$'],
         rows, [2.2, 2.8, 2.6, 2.6, 2.4, 2.6], 10, [('', 2), ('Years of logs', 4)]))
    cov = E4['cov']
    cg = {round(r[0], 4): r for r in cov}

    def comb(dv):                                     # a direction of the beliefs, as a combination
        s = ''
        for v, n in zip(dv, (r'\hat m', r'\hat h', r'\hat X', r'\hat c')):
            a = abs(v)
            s += ('-' if v < 0 else ('+' if s else '')) + ('' if abs(a - 1) < 5e-3 else f(a, 2) + r'\,') + n
        return s

    sc = {round(r[0], 4): r for r in E4['scale']}
    yr = lambda F: F / (0.01 * Js) / 12  # noqa: E731
    dv = cg[0.8][4:8] if len(cg[0.8]) >= 8 else None
    dir_s = '' if dv is None else (r' $' + f(dv[0], 2) + r'\,\hat m-\hat h+' + f(dv[2], 2) + r'\,\hat X+' +
                                   f(dv[3], 2) + r'\,\hat c$')
    add(('h2', '#. The coverage paradox'))
    add(('p', r'Offline reinforcement learning judges a record by its coverage: whether the states that the optimal '
              r'rule visits are visited in the record. Bounds on the loss of a pessimistic learner grow with the '
              r'concentrability coefficient, the largest ratio of the two distributions of states ' +
              cite('rashidinejad2022', 'yan2023') + r'. For the beliefs of the test aquifer both distributions are '
              r'Gaussian, and the coefficient is finite only if the covariance of the logged beliefs dominates that '
              r'of the optimal rule in every direction. For careful operators it is ' + f(cg[1][1], 3) + r'; for '
              r'every gain factor below 1 it is infinite. Every state but the soil moisture, which pumping cannot change, varies more in the logs of timid operators, '
              r'yet one combination varies less: the head against the soil moisture. The optimal rule pumps harder '
              r'after recharge and holds the head down while the soil is wet; timid operators let the head follow '
              r'the recharge, so their logs rarely show the wet soil and low head that the optimal rule produces. '
              r'Along the combination $' + comb(cg[0.8][4:8]) + r'$ the variance of the logged beliefs is ' + f(cg[0.8][3], 2) +
              r' times that under the optimal rule at $g=0.8$; at $g=0.4$ the least ratio, ' + f(cg[0.4][3], 2) +
              r', lies along $' + comb(cg[0.4][4:8]) + r'$. '
              r'The divergence $\mathrm{KL}(d^{*}\,\|\,d_{\mathrm{logs}})$ between the distributions of the beliefs under the '
              r'optimal rule, $d^{*}$, and in the logs, $d_{\mathrm{logs}}$, grows from ' + f(cg[1][2], 3) + r' at '
              r'$g=1$ to ' + f(cg[0.8][2], 2) + r' at $g=0.8$ and ' + f(cg[0.4][2], 2) + r' at $g=0.4$. By coverage, '
              r'the logs of timid operators are the worst; by the floor they are the best: the years fall from ' +
              f(yr(sc[1][2]), 1) + r' to ' + f(yr(sc[0.8][2]), 1) + r' and ' + f(yr(sc[0.4][2]), 1) +
              r' (Fig. {{fcover}}b). The two measures answer different questions. Coverage asks whether the logs '
              r'show what the optimal rule does; the floor asks whether they reveal the parameters that decide what '
              r'it should do. A physical model extrapolates from the second to the first, which is why a parametric '
              r'learner does not need coverage and gains from the very excursions that coverage penalises.'))
    add(('h2', '#. The worth of a monitoring network'))
    nets = E5['nets']
    nm = {n['name']: n for n in nets}
    base = nm['head + sentinel chloride (baseline)']
    toe = nm['toe reading logged (sd 0.1)']
    soil = nm['soil-moisture probe (sd 0.1)']
    add(('p', r'The floor also prices a monitoring network for learning. A network $m$ changes the optimal cost '
              r'$J^{*}_m$, which better records lower, and the floor $F_m$, which better records usually lower too. '
              r'The expected cost of the likelihood learner after $N$ months is $G_N(m)=J^{*}_m+F_m/N$ to first '
              r'order, a goal-oriented value of the network that combines the two. Table {{tnet}} compares six '
              r'changes of the baseline network of a head gauge and a sentinel well. A well that logs the toe '
              r'halves the years, to ' + f(toe['years1'], 1) + r'. A probe of soil moisture lengthens them to ' +
              f(soil['years1'], 1) + r', because it lowers $J^{*}$ by ' + pc(1 - soil['Jstar'] / base['Jstar'], 0) +
              r' (the rule can anticipate recharge) and 1% of a smaller cost is a harder target; yet it gives the '
              r'lowest expected cost at every horizon, ' + f(soil['E120'], 4) + r' after ten years against ' +
              f(base['E120'], 4) + r' for the baseline (Fig. {{fcover}}c). The network that teaches fastest is not '
              r'the network worth most; the floor and the optimum have to be read together.'))
    rows = []
    order = ['head + sentinel chloride (baseline)', 'sentinel chloride noise halved', 'head noise 0.02',
             'toe reading logged (sd 0.1)', 'second sentinel seeing more clay salt', 'soil-moisture probe (sd 0.1)',
             'clay piezometer: salt in the clays (sd 0.05)']
    names = ['baseline: head and sentinel chloride', 'chloride noise halved', 'head noise 0.02',
             'toe reading (sd 0.1)', 'second sentinel, more clay salt', 'soil-moisture probe (sd 0.1)',
             'clay piezometer (sd 0.05)']
    for k, nmx in zip(order, names):
        n = nm[k]
        rows.append([nmx, f(n['Jstar'], 4), f(n['F'], 3), f(n['years1'], 1), f(n['E120'], 4), f(n['E360'], 4)])
    add(('cap', r'Table {{tnet}}. Monitoring networks judged by the floor: optimal cost $J^{*}_m$, floor $F_m$ '
                r'(phys4, careful operators), years of logs for 1%, and the expected cost $G_N=J^{*}_m+F_m/N$ of the '
                r'likelihood learner after 10 and 30 years of logs.'))
    add(('table', [r'Network', r'$J^{*}_m$', r'$F_m$', r'Years', r'$G_{120}$', r'$G_{360}$'], rows,
         [6.0, 2.0, 1.8, 1.6, 2.1, 2.1], 10))
    add(('img', 'fcover', 16.5))
    add(('cap', r'Fig. {{fcover}}. Which logs teach fastest (Theorem 3). (a) Years of logs for a mean excess of 1% '
                r'against the extra cost of the operators, for the steepest detuning, a gain factor, and a planned '
                r'perturbation, white or with the memory 0.98. (b) The coverage paradox: years against the '
                r'divergence of the logged beliefs from those of the optimal rule, as the gain factor (labels) '
                r'falls. (c) Expected cost $G_N$ of the likelihood learner after 10 and 30 years of logs and with '
                r'unlimited logs ($J^{*}_m$), for seven monitoring networks.'))
    return B
