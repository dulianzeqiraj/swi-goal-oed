"""YEARS-GO article, part B: the excess identity (Section 3), the years of logs (Section 4) and the value of the
logs and of the monitoring network (Section 5)."""
from years_common import cite, f, pc, sci, sci_up, sig, thou, wlist


NLNAMES = {
    'trigger: act only when salinity estimate > 0.5 sd': 'trigger: act only when the estimated salinity exceeds 0.5 sd',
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
    add(('p', r'How far is a learnt rule from the best one? The weights of a trained network give no answer. The usual '
              r'approach is to run the learnt rule and the optimal rule side by side in a simulator and compare '
              r'their average costs, a difference of two noisy means of about the same size. '
              r'The identity below replaces that difference with a mean of squares computed from the records of '
              r'the learnt rule alone.'))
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
              r'over time. The same argument proves the optimality of the certainty-equivalent rule, which applies '
              r'the optimal state feedback to the filtered estimate ' + cite('wonham1968') + r'; what is new is its '
              r'use as an exact measure of any learnt rule. Three features matter. First, nothing is assumed about '
              r'the form of the rule: it may be non-linear, randomised or time-varying, a neural network or a '
              r'person, and the result is exact, not a limit in a small parameter. Second, $q^{*}_t$ is the action '
              r'that the optimal rule would take given the records that $\pi$ produced, not its action along the '
              r'optimal closed loop; the right-hand side thus needs only the records of $\pi$ and the model, with '
              r'no second run. Third, each summand is the regret of one month: the advantage of the action $q_t$ in '
              r'the belief $\hat z_{t|t}$, that is, the extra cost of taking it now and acting optimally afterwards, '
              r'is exactly $W(q_t+K\hat z_{t|t})^{2}$. Theorem 1 is therefore the belief-space form of the '
              r'performance-difference identity on which the global guarantees of policy-gradient methods rest ' +
              cite('bhandari2024') + r', and of the cost-difference lemma for linear-quadratic state feedback ' +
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
    add(('p', r'For linear rules both sides of Theorem 1 can be computed exactly. The aquifer, the operators’ '
              r'filter, the true filter and the dither together form a linear Gaussian system. Its stationary '
              r'covariance satisfies one Stein equation, a linear matrix equation which says that one month of '
              r'dynamics and noise leaves it unchanged; this equation is solved by repeated squaring ' +
              cite('smith1968') + r'. Table {{tlin}} lists ten cases. The two sides differ by less than ' + gap_s +
              r' in absolute value, the rounding error of double precision. Careful operators lose '
              + pc(lin['operators, optimal gain, e sd 0.1']['rel'], 2) + r' of $J^{*}$, which is $W\sigma_e^{2}/'
              r'J^{*}$. A dither of standard deviation 0.1 doubles this loss to ' +
              pc(lin['optimal gain + white dither sd 0.10']['rel'], 2) + r', whether it is white or has '
              r'the memory 0.9 or 0.98, as Corollary 1(a) predicts. At $g=0.8$ the same dither costs ' +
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
    add(('p', r'For non-linear rules the identity is checked by simulation. Each of 200 independent chains of 2400 '
              r'months is run under the rule and, with the same forcing and record noise, under the optimal rule, '
              r'so that the paired difference of costs is a fair competitor. Table {{tnl}} and Fig. {{fident}}a '
              r'show seven rules: a pump capacity that clips the optimal action, a trigger that acts only when the '
              r'estimated salinity is high, cubic rules, and the optimal rule with non-Gaussian noise. The two '
              r'estimates agree within two standard errors in every case. The identity is the more precise, with '
              r'a variance smaller by a factor of up to ' + f(max(x['var_ratio'] for x in nl), 0) + r' (Fig. '
              r'{{fident}}b). For the optimal rule with uniform noise the exact excess is known, $W\sigma^{2}$, or ' +
              pc(lin['operators, optimal gain, e sd 0.1']['rel'], 3) + r' of $J^{*}$: the identity gives ' +
              f(100 * unif['ident_mean'], 4) + r'% $\pm$ ' + f(100 * unif['ident_se'], 4) + r'%, the paired runs ' +
              f(100 * unif['paired_mean'], 3) + r'% $\pm$ ' + f(100 * unif['paired_se'], 3) + r'%. A learner '
              r'without common random numbers, that is, without shared forcing and noise, would compare two '
              r'independent runs; against that comparison the variance falls by a factor of about ' +
              thou(float(sig((unif['plain_se'] / unif['ident_se']) ** 2, 2))) +
              r'. The gain is largest where it matters most: for rules close to the optimum, whose excess is '
              r'small compared with the noise in the cost.'))
    rows = []
    for x in nl:
        rows.append([NLNAMES[x['name']], f(100 * x['paired_mean'], 3) + r' $\pm$ ' + f(100 * x['paired_se'], 3),
                     f(100 * x['ident_mean'], 3) + r' $\pm$ ' + f(100 * x['ident_se'], 3), f(x['var_ratio'], 1)])
    add(('cap', r'Table {{tnl}}. Excess cost of non-linear rules (% of $J^{*}$, mean $\pm$ standard error over 200 '
                r'chains of 2400 months): paired runs with common random numbers, and the identity of Theorem 1 on '
                r'the records of the rule alone; the last column gives the ratio of the two variances.'))
    add(('table', [r'Rule', r'Paired runs', r'Identity', r'Variance ratio'], rows, [7.8, 3.2, 3.2, 2.4], 10))
    add(('img', 'fident', 16.5))
    add(('cap', r'Fig. {{fident}}. The excess identity (Theorem 1). (a) Excess cost of seven non-linear or '
                r'non-Gaussian rules, estimated from paired runs with the optimal rule (open circles) and from the '
                r'identity applied to the records of each rule alone (filled diamonds), with 95% intervals; 200 '
                r'chains of 2400 months. (b) Ratio of the variances of the two estimates. (c) Extra cost of a dither of '
                r'standard deviation 0.1 against its memory $\varphi$, for careful operators ($g=1$) and for '
                r'operators with $g=0.8$; at $g=1$ it equals $W\sigma_d^{2}/J^{*}$ for every $\varphi$.'))

    # ------------------------------------------------------------------------------------------- 4 Years
    add(('h', '#. How many years of logs <<s_years>>'))
    add(('p', r'Suppose the learner knows a class of physical models $\{\theta\in\Theta\subset\mathbb{R}^{p}\}$ '
              r'that contains the true aquifer $\theta_0$, and sees the logs of $N$ months. Write $\pi_\theta$ for '
              r'the optimal rule of the model $\theta$ and $\hat\pi_N$ for the rule that the learner outputs. The '
              r'loss of that rule is its excess cost on the true aquifer, $\ell_\theta(\hat\pi_N)=J_\theta(\hat\pi_N)-'
              r'J^{*}_\theta$, which by Theorem 1 is a mean square. Two matrices decide how fast this loss can '
              r'fall. The first is the Fisher information of the logs per month, a measure of how sharply they '
              r'constrain $\theta$,'))
    add(('eq', 'fisher', r'I=\lim_{N\to\infty}\frac{1}{N}\,\mathrm{Cov}\big(\nabla_\theta\log p_\theta(y_{1:N}\mid '
                         r'q_{1:N})\big),'))
    add(('p', r'that is, the information in the records given the rates. The likelihood of the logs also contains '
              r'a factor for the rates given the records, namely the operators’ rule, but that factor does not '
              r'depend on $\theta$; $I$ is therefore the same whether or not the learner knows this rule. The '
              r'second matrix is the curvature of the true cost of the optimal rules of nearby models,'))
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
    add(('p', r'Local asymptotic normality means that, for long logs, the log-likelihood near $\theta_0$ is close '
              r'to a quadratic, as it would be for a Gaussian observation of the parameters. The floor binds every '
              r'learner whose rules lie in such a regular family, whatever it does with the logs: maximum '
              r'likelihood, model-free fitting of a value function, or a policy search over the linear rules on a '
              r'window of the records, a family that contains these optimal rules exactly (Section <<s_window>>). '
              r'A deep agent trained in a model fitted to the logs meets the floor through that model (Section '
              r'<<s_deep>>). The theorem concerns this instance (the aquifer, its logs and the model class), '
              r'not the worst case. Expressed in years, the floor gives the number after which this '
              r'paper is named:'))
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
    add(('p', r'Part (b) is Theorem 1 read to second order. With $\bar{\mathbb{E}}$ the stationary mean, the excess of $\pi_\theta$ is $W\bar{\mathbb{E}}'
              r'(q^{\theta}_t-q^{*}_t)^{2}$, and $q^{\theta}_t-q^{*}_t=(\theta-\theta_0)^{\top}\xi_t+O(|\theta-'
              r'\theta_0|^{2})$, while the change of the closed loop enters only at third order. The quantity '
              r'$\tfrac{1}{2}\mathrm{tr}(HI^{-1})$, which appears in discussions of the cost of certainty '
              r'equivalence (acting on estimated parameters as if they were true), is therefore the same number as the floor $\mathrm{tr}(GI^{-1})$. Both matrices are '
              r'computed in a few milliseconds (' + f(1e3 * p4['tI'], 1) + r' ms for $I$ and ' + f(1e3 * p4['tH'], 1) + r' ms for $H$ '
              r'in phys4). Finite-difference Hessians of the asymptotic negative log-likelihood and of the true '
              r'cost of the plug-in rule agree with them, with relative errors that fall as the square of the step, '
              r'from ' + sci(p4['fd'][0][1], 1) + r' to ' + sci(p4['fd'][-1][1], 1) + r' for $I$ and from ' +
              sci(p4['fd'][0][2], 1) + r' to ' + sci(p4['fd'][-1][2], 1) + r' for $H$; the years computed from '
              r'them converge to the exact value, ' + f(p4['years1'], 3) + r'.'))
    add(('h2', '#. The years of the test aquifer'))
    t = E2['tab']
    add(('p', r'With the logs of careful operators ($g=1$, $\sigma_e=0.1$), the floor of phys4 is $F=' +
              f(p4['F'], 4) + r'$: a learner needs ' + f(p4['years1'], 1) + r' years of logs to reach a mean '
              r'excess of 1% of $J^{*}$, and ' + f(p4['years01'], 0) + r' years to reach 0.1%. Freeing four more '
              r'coefficients (phys8) raises the floor to ' + f(p8['F'], 3) + r', or ' + f(p8['years1'], 1) +
              r' years for 1%; what the learner knows about the physics is thus worth ' +
              f(p8['years1'] - p4['years1'], 1) + r' years of logs. Table {{tyears}} covers three levels of '
              r'unplanned variation, for both careful and timid operators. More unplanned variation helps a '
              r'little: the time needed for 1% falls from ' + f(t[0][3], 1) + r' to ' + f(t[2][3], 1) +
              r' years when $\sigma_e$ grows tenfold. Timid operators halve it, to ' + f(t[4][3], 1) +
              r' years, at the price of a loss of ' + pc(t[4][2], 0) + r' of $J^{*}$ while they operate '
              r'(Section <<s_cover>>).'))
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
    add(('p', r'The floor is not shared evenly among the parameters. For phys4 the eigenvalues of $I^{-1/2}GI^{-1/2}$ '
              r'are ' + ', '.join(f(x, 3) for x in ev) + r': the largest carries ' + pc(ev[0] / sum(ev), 0) +
              r' of the floor and the smallest ' + pc(ev[-1] / sum(ev), 0) + r'. The coefficient that couples the '
              r'clay salt to the toe is by far the least known. After ten years of logs its Cramér–Rao standard '
              r'deviation, the smallest that an unbiased estimate can achieve, is ' + f(cr[3], 3) + r', or ' +
              pc(cr[3] / 0.1, 0) + r' of its value, against ' + pc(cr[2] / 0.9, 1) + r' for the persistence of '
              r'the toe. Yet the diagonal terms $G_{jj}(I^{-1})_{jj}$ of these two coefficients are almost equal, ' +
              pc(sh[3], 0) + r' and ' + pc(sh[2], 0) + r' of $F$, because the cost is far more sensitive to the '
              r'persistence, which sets how fast an uncontrolled toe advances. Taken one at a time, a relative '
              r'error of 1% in the persistence costs as much as one of ' + f(rel_eq, 0) + r'% in the coupling. '
              r'The floor weighs ignorance by what it costs, not by its size.'))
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
                 r'; ' + wlist([str(n) for n in nok]) + r' of the fits passed the convergence test, while the '
                 r'others stopped at the iteration cap of the Levenberg–Marquardt continuation and were kept, '
                 r'which changes $N$ times the mean by at most ' + f(dmx, 2))
        mc8 = (r' With the eight coefficients of phys8 (floor ' + f(p8['F'], 3) + r'; ' + str(int(T8[0][1])) +
               r' records of each length' + conv8 + r'), $N$ times the mean excess of the stabilising rules was ' +
               wlist([f(r[5], 2) + r' at ' + f(r[0] / 12, 0) + r' years (' + f(r[7], 2) + r' times the floor)'
                      for r in T8], 'and') + r', and $N$ times the median ' + wlist([f(r[8], 2) for r in T8]) +
               ('' if lq8 is None else r' against ' + f(lq8[0], 2) + r' for the limit law') + r'; ' +
               ('no fitted model gave an unstable rule.' if all(r[3] == 0 for r in T8) else
                r'the share of unstable rules was ' + wlist([pc(r[3], 0) for r in T8]) + r'.'))
    add(('p', r'A floor is a limit; in practice the question is how close a learner comes to it with logs of '
              r'realistic length. The likelihood learner was run 200 times for each of six record lengths, from 10 '
              r'to 200 years of logs of careful operators. Each time, the four coefficients of phys4 were fitted by '
              r'maximum likelihood (Fisher scoring with backtracking; ' + conv + r'), the '
              r'optimal rule of the fitted model was deployed on the true aquifer, and its excess cost was computed '
              r'exactly. Table {{tmc}} and Fig. {{fyears}}a give the results. With ten years of logs, ' +
              pc(tx[120][3], 0) + r' of the fitted models gave rules that do not stabilise the true aquifer, '
              r'leaving the feedback of the clays uncontrolled. The stabilising rules had a mean excess of ' +
              pc(tx[120][4], 1) + r' of $J^{*}$, ' + f(tx[120][7], 1) + r' times the floor. As the logs grew, this '
              r'mean fell towards the floor: the ratio was ' + f(tx[600][7], 2) + r' at 50 years and ' +
              f(tx[2400][7], 2) + r' at 200 years, and no unstable rule occurred from 50 years on. The median, '
              r'however, was near its asymptotic value from the start: $N$ times the median excess was ' + f(tx[120][8], 2) +
              r' at ten years and ' + f(tx[2400][8], 2) + r' at 200 years, against ' + f(lq[0], 2) + r' for the '
              r'limit law. At 200 years the whole distribution is close to the limit law of Theorem 2 (Fig. '
              r'{{fyears}}b), with a heavier upper tail: its 90% quantile is ' + f(tx[2400][9], 2) + r', against ' +
              f(lq[1], 2) + r'. The remaining gap comes from the cubic terms of the excess cost and the skewness of '
              r'the estimate, both of relative order $N^{-1/2}$. From ten years on, the limit law describes the '
              r'typical record; the mean of short logs, by contrast, is dominated by a few fitted models that are '
              r'nearly unstable, a risk that no average-case analysis reveals.' + mc8))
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
                r'learner: mean with 95% interval and median over ' + str(int(T4[0][1])) + r' records (phys4) and ' + str(int(E3['phys8']['tab'][0][1])) + r' (phys8), against the floors of phys4 and '
                r'phys8 (dashed). (b) Distribution of $N$ times the excess at 200 years against the limit law '
                r'$\sum_i\lambda_i\chi^{2}_{1,i}$. (c) Years of logs for a mean excess of 1% against the unplanned '
                r'variation, for careful ($g=1$, filled) and timid ($g=0.4$, open) operators, with phys4 (blue) and '
                r'phys8 (orange).'))

    # ------------------------------------------------------------------------------------------- 5 Coverage
    add(('h', '#. Which logs teach fastest <<s_cover>>'))
    add(('p', r'Operators can make their logs more informative in two ways: by altering their rule, and with it the '
              r'closed loop that the logs record, or by adding a planned perturbation to the rate. Both raise the '
              r'operating cost while they last. The question is which saves more years for the same expense.'))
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
              r'$J^{*}$ thus buys a floor ' + pc(drop_s, 2) + r' lower; a white perturbation of the same cost '
              r'buys ' + pc(drop_w, 4) + r', ' + f(drop_s / drop_w, 0) + r' times less. Making the operators '
              r'uniformly timid, $K_{\mathrm{op}}=gK$, is nearly as good: its rate is $' +
              f(-rg, 2) + r'\sqrt{\kappa}$, ' + pc(E4['rate_g'] / E4['rate_star'], 0) + r' of the maximum. '
              r'The steepest detuning, too, makes the operators timid in every state, but unevenly. Per unit of '
              r'the optimal gain, it cuts the gain on the clay salt ' + f(cut[3] / cut[0], 0) + r' times as much as '
              r'that on the soil moisture, and the gains on the toe and the head ' + f(cut[2] / cut[0], 0) +
              r' and ' + f(cut[1] / cut[0], 0) + r' times as much. Control is thus withheld most from the slow '
              r'states, whose response the logs must reveal. Table {{tcover}} compares the four options at equal '
              r'cost (Fig. {{fcover}}a). '
              r'With a budget of 2% of $J^{*}$, a detuning shortens the years from ' + f(E4['years1'], 1) + r' to '
              + f(E4['eq'][1][3], 1) + r', a white perturbation only to ' + f(E4['eq'][1][4], 1) + r', and a slow '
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
    add(('p', r'Offline reinforcement learning judges a record by its coverage: whether the record visits the states '
              r'that the optimal rule visits. Bounds on the loss of a pessimistic learner, one that distrusts what '
              r'the record rarely shows, grow with the concentrability coefficient: the largest ratio between the '
              r'density of states under the optimal rule and their density in the record ' +
              cite('rashidinejad2022', 'yan2023') + r'. For the beliefs of the test aquifer both distributions are '
              r'Gaussian, and the coefficient is finite only if the covariance of the logged beliefs dominates that '
              r'of the optimal rule in every direction. It is ' + f(cg[1][1], 3) + r' for careful operators and '
              r'infinite for every gain factor below 1. In the logs of timid operators every state except the soil moisture, which pumping cannot change, varies more; '
              r'yet one combination varies less: the head against the soil moisture. The optimal rule pumps harder '
              r'after recharge and holds the head down while the soil is wet. Timid operators let the head follow '
              r'the recharge, so their logs seldom show the wet soil and low head that the optimal rule produces. '
              r'Along the combination $' + comb(cg[0.8][4:8]) + r'$ the variance of the logged beliefs at $g=0.8$ is ' + f(cg[0.8][3], 2) +
              r' times that under the optimal rule; at $g=0.4$ the smallest ratio, ' + f(cg[0.4][3], 2) +
              r', lies along $' + comb(cg[0.4][4:8]) + r'$. '
              r'The Kullback–Leibler divergence measures how far one probability law lies from another and is zero '
              r'only when the two coincide. Between the distributions of the beliefs under the optimal rule, '
              r'$d^{*}$, and in the logs, $d_{\mathrm{logs}}$, the divergence $\mathrm{KL}(d^{*}\,\|\,d_{\mathrm{logs}})$ grows from ' +
              f(cg[1][2], 3) + r' at $g=1$ to ' + f(cg[0.8][2], 2) + r' at $g=0.8$ and ' + f(cg[0.4][2], 2) +
              r' at $g=0.4$. Judged by coverage, the logs of timid operators are the worst; judged by the floor, '
              r'they are the best, as the years fall from ' +
              f(yr(sc[1][2]), 1) + r' to ' + f(yr(sc[0.8][2]), 1) + r' and ' + f(yr(sc[0.4][2]), 1) +
              r' (Fig. {{fcover}}b). The two measures answer different questions. Coverage asks whether the logs '
              r'show what the optimal rule does; the floor asks whether they reveal the parameters that decide what '
              r'it should do. A physical model extrapolates from the second to the first. This is why a parametric '
              r'learner does not need coverage and even gains from the excursions that coverage penalises.'))
    add(('h2', '#. The worth of a monitoring network'))
    nets = E5['nets']
    nm = {n['name']: n for n in nets}
    base = nm['head + sentinel chloride (baseline)']
    toe = nm['toe reading logged (sd 0.1)']
    soil = nm['soil-moisture probe (sd 0.1)']
    add(('p', r'The floor also prices what a monitoring network contributes to learning. A network $m$ '
              r'changes both the optimal cost $J^{*}_m$, which better records lower, and the floor $F_m$, which '
              r'they usually lower as well. To first order, the expected cost of the likelihood learner after $N$ '
              r'months is $G_N(m)=J^{*}_m+F_m/N$, a goal-oriented value of the network that combines the two. '
              r'Table {{tnet}} compares six changes to the baseline network of a head gauge and a sentinel '
              r'well. A well that logs the toe halves the years, to ' + f(toe['years1'], 1) + r'. A '
              r'soil-moisture probe lengthens them to ' + f(soil['years1'], 1) + r', because it lowers $J^{*}$ by ' +
              pc(1 - soil['Jstar'] / base['Jstar'], 0) + r' (the rule can anticipate recharge) and 1% of a smaller '
              r'cost is a harder target. Yet the probe gives the lowest expected cost at every horizon: ' +
              f(soil['E120'], 4) + r' after ten years, against ' + f(base['E120'], 4) + r' for the baseline (Fig. '
              r'{{fcover}}c). The network that teaches fastest is not the one worth most; the floor and the '
              r'optimum have to be read together.'))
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
                r'Kullback–Leibler divergence of the logged beliefs from those of the optimal rule, as the gain factor (labels) '
                r'falls. (c) Expected cost $G_N$ of the likelihood learner after 10 and 30 years of logs and with '
                r'unlimited logs ($J^{*}_m$), for seven monitoring networks.'))
    return B
