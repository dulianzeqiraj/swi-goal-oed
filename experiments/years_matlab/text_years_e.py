"""YEARS-GO article, part E: conclusions (Section 12), declarations, Appendix A (proofs of Theorems 1 and 2 and of
Propositions 1 and 3), Appendix B (the experiments and their scripts) and the references."""
import os

from years_common import cite, cite_t, f, sci, thou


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
    E2, E4, E6, E7, E10 = R['E2'], R['E4'], R['E6'], R['E7'], R['E10']
    y4, y8 = E2['phys4']['years1'], E2['phys8']['years1']
    eq2 = next(r for r in E4['eq'] if abs(r[0] - 0.02) < 1e-9)
    base = next(r for r in E6['sweep'] if r[0] == 1 and abs(r[1] - 0.995) < 1e-9)
    t7 = {round(r[0], 6): r for r in E7['tab']}
    w44 = next(w for w in R['E10b']['win'] if w['na'] == 4 and w['nb'] == 4)
    n44 = int(E10['w5']['count'])

    # ------------------------------------------------------------------------------------------- 12 Conclusions
    add(('h', '#. Conclusions <<s_concl>>'))
    add(('p', r'For the test aquifer, the question in the title has an exact answer. With four coefficients of the '
              r'physics unknown, a learnt pumping rule needs ' + f(y4, 1) +
              r' years of logs kept by careful operators to come within 1% of the optimum; with eight unknown, '
              r'it needs ' + f(y8, 1) + r' years. In a neighbourhood of the aquifer no learner whose '
              r'rules form a regular family can do better, and maximum likelihood '
              r'with the physics reaches this floor (Theorem 2). The floor belongs to the instance and is computed '
              r'from Stein equations (Proposition 1); it converts into years the worth of anything that adds '
              r'information, be it an experiment, a well or a physical model.'))
    add(('p', r'Five further exact results show what moves the floor and what lies beyond the reach of the logs. The '
              r'excess cost of any rule that uses the records equals the mean square distance between its actions '
              r'and those of the optimal rule on the same records (Theorem 1), which allows training to be certified '
              r'without a second run. The floor falls in proportion to the square root of what a detuning of the '
              r'operators costs, but only in proportion to the cost of a planned perturbation (Theorem 3). An extra 2% of $J^{*}$ thus '
              r'brings the years down from ' +
              f(E4['years1'], 1) + r' to ' + f(eq2[3], 1) + r' through the steepest detuning, and only to ' +
              f(eq2[4], 1) + r' through a white perturbation; coverage measures nonetheless put the most informative '
              r'logs last. Four past rates and four readings suffice to hold the filtered clay salt exactly (Theorem 6). '
              r'On this window the excess cost of a linear rule is an exact quadratic form, and its condition number, ' +
              sci(w44['cond'], 1) + r', measures what the clays cost to learn (Proposition 2). Gradient descent with a '
              r'quasi-Newton finish reached the optimum from all ' + str(n44) + r' random starts, while greedy '
              r'improvement, once deployed, leaves the class of window rules even when started from a belief rule '
              r'(Proposition 3). To value a rule to $\pm1$% from one record takes ' +
              thou(base[7]) + r' years of logs model-free and ' +
              thou(base[8]) + r' with the physics, a delay set by how strongly the cost loads on the slow modes of '
              r'the closed loop and not by the mixing time (Theorem 4). The '
              r'chloride level exceeded in 1% of the months needs ' + f(t7[0.01][5], 0) + r' years model-free for '
              r'$\pm5$%, against ' + f(t7[0.01][6], 0) + r' with the physics (Theorem 5). Finally, the errors of deep agents '
              r'can be computed exactly or certified. Agents trained in fitted models had estimation errors at the '
              r'floor and total losses that were not the sum of their parts, and an exact law for the window separated '
              r'the agents that trained well from those that stalled, by how much clay salt their rates kept.'))
    add(('p', r'Three practical lessons follow for a utility that wants a learning agent. Log the past rates together '
              r'with the readings: the rates carry the clay salt. Run the well field a little timidly while the '
              r'logs are being written, because the cost of a detuning is of second order in the drop of the floor that '
              r'it buys. And obtain values, rare levels and the risk of drought from physics constrained by data '
              r'beyond the logs; the logs alone would take centuries or millennia to supply them. The test '
              r'aquifer is linear, Gaussian and small. Extending the analysis to a real coastal aquifer calls for a '
              r'reduced model of its slow modes, calibrated on the logs of its well field; the same exact computations '
              r'then give the years needed at that site.'))

    # ------------------------------------------------------------------------------------------- declarations
    add(('h', 'CRediT authorship contribution statement'))
    add(('p', '**Dulian Zeqiraj:** Conceptualization, Methodology, Software, Formal analysis, Investigation, '
              'Visualization, Writing – original draft, Writing – review & editing.'))
    add(('h', 'Declaration of competing interest'))
    add(('p', 'The author declares that they have no known competing financial interests or personal relationships '
              'that could have appeared to influence the work reported in this paper.'))
    add(('h', 'Declaration of generative AI and AI-assisted technologies in the writing process'))
    add(('p', 'During the preparation of this work the author used ' + ai_tool() + ' in order to ==author to '
              'specify: e.g. derive and check the statements, implement and test the code, run the analyses, prepare '
              'the figures and draft the text==. After using this tool, the author reviewed and edited the content '
              'as needed and takes full responsibility for the content of the publication.'))
    add(('h', 'Data availability'))
    add(('p', 'The MATLAB code of this paper (which also runs in GNU Octave), the synthetic results and the scripts '
              'that write every number in the text are available at '
              '[https://github.com/dulianzeqiraj/years-go](https://github.com/dulianzeqiraj/years-go) ' +
              cite('code') + '. No field data were used.'))
    add(('h', 'Acknowledgements'))
    add(('p', '==Author to complete.=='))
    add(('h', 'Funding'))
    add(('p', '==Author to confirm:== This research did not receive any specific grant from funding agencies in the '
              'public, commercial, or not-for-profit sectors.'))

    # ------------------------------------------------------------------------------------------- Appendix A
    add(('h', 'Appendix A. Proofs'))
    add(('p', r'The proofs of Corollary 1, Theorems 3 to 6 and Proposition 2 follow their statements in the main text. '
              r'This appendix proves Theorems 1 and 2 and Propositions 1 and 3. Throughout, $\mathcal{F}_t$ is the '
              r'information of the records up to month $t$, the readings $y_{0:t}$ and the rates $q_{0:t-1}$, together '
              r'with the randomisation of the rule, so that $q_t$ is known given $\mathcal{F}_t$.'))
    add(('h2', 'A.1. Proof of Theorem 1'))
    add(('p', r'The rates are functions of the records and of a randomisation independent of the noise of the '
              r'aquifer, so they enter the dynamics as known inputs. The conditional law of $z_t$ given '
              r'$\mathcal{F}_t$ is therefore Gaussian, with the mean $\hat z_{t|t}$ of the Kalman filter driven by the '
              r'rates actually taken and with a covariance that does not depend on them ' +
              cite('kalman1960', 'wonham1968') + r'; started from its steady state, the covariance is $\Sigma_f$ at '
              r'every $t$. Hence'))
    add(('eq', 'A1', r'\mathbb{E}\big[\mathcal{C}_t\mid\mathcal{F}_t\big]=\hat z_{t|t}^{\top}Q\,\hat z_{t|t}+\mathrm{tr}(Q\Sigma_f)'
                     r'+Rq_t^{2}.'))
    add(('p', r'The innovation $\nu_{t+1}=y_{t+1}-C(A\hat z_{t|t}+Bq_t)$ is independent of $\mathcal{F}_t$, with mean '
              r'zero and covariance $\Sigma_n$, and $\hat z_{t+1|t+1}=A\hat z_{t|t}+Bq_t+M\nu_{t+1}$, so that'))
    add(('eq', 'A2', r'\mathbb{E}\big[\hat z_{t+1|t+1}^{\top}P\hat z_{t+1|t+1}\mid\mathcal{F}_t\big]=\big(A\hat z_{t|t}'
                     r'+Bq_t\big)^{\top}P\big(A\hat z_{t|t}+Bq_t\big)+\mathrm{tr}\big(PM\Sigma_nM^{\top}\big).'))
    add(('p', r'The control Riccati equation completes the square: for every $x$ and $q$,'))
    add(('eq', 'A3', r'x^{\top}Qx+Rq^{2}+(Ax+Bq)^{\top}P(Ax+Bq)=x^{\top}Px+W(q+Kx)^{2},'))
    add(('p', r'as the expansion of both sides shows with $WK=B^{\top}PA$ and $P=Q+A^{\top}PA-K^{\top}WK$. With '
              r'$x=\hat z_{t|t}$ and $q=q_t$, Eqs. [[A1]] to [[A3]] and the expression of $J^{*}$ in Eq. [[opt]] '
              r'give'))
    add(('eq', 'A4', r'\mathbb{E}\big[\mathcal{C}_t\mid\mathcal{F}_t\big]=J^{*}+\hat z_{t|t}^{\top}P\hat z_{t|t}-\mathbb{E}\big['
                     r'\hat z_{t+1|t+1}^{\top}P\hat z_{t+1|t+1}\mid\mathcal{F}_t\big]+W\big(q_t+K\hat z_{t|t}\big)^{2}.'))
    add(('p', r'Taking expectations and summing over $t=0,\dots,T-1$ telescopes the middle terms and gives Eq. '
              r'[[idT]]. Every term is finite, because $\mathbb{E}|\hat z_{t|t}|^{2}\le\mathbb{E}|z_t|^{2}$ for a '
              r'conditional mean. The last term of Eq. [[idT]] is at most $|P|\sup_t\mathbb{E}|z_t|^{2}/T$ in '
              r'absolute value and vanishes as $T\to\infty$, so one long-run average exists if and only if the other '
              r'does, and Eq. [[ident]] follows. For the rule $q_t=-K\hat z_{t|t}$ the square vanishes, so $J^{*}$ is '
              r'its cost, and since $W>0$ it is the least cost of all rules that use the records. $\square$'))
    add(('h2', 'A.2. Proof of Theorem 2'))
    add(('p', r'Write $\theta_h=\theta_0+h/\sqrt N$ and $\hat\pi_N=\pi_{\hat\vartheta_N}$, and fix $\varepsilon\in(0,1)$. '
              r'Because $G_U\succ0$ and the remainder of the quadratic form is uniform, there are $\delta>0$, '
              r'$\eta>0$ and a neighbourhood $V$ of $\theta_0$ such that, for $\theta\in V$, $\ell_\theta(\pi_\vartheta)'
              r'\ge(1-\varepsilon)(\vartheta-\psi(\theta))^{\top}G_U(\vartheta-\psi(\theta))$ when $|\vartheta-'
              r'\psi(\theta)|\le\delta$, and $\ell_\theta(\pi_\vartheta)\ge\eta$ otherwise. Let $L_M(u)=\min\{u^{\top}'
              r'G_Uu,M\}$. For $|h|\le c$, $N\ge M/\eta$ and $N$ so large that $\theta_h\in V$, the two cases give'))
    add(('eq', 'A5', r'\min\big\{N\,\ell_{\theta_h}(\hat\pi_N),M\big\}\;\ge\;(1-\varepsilon)\,L_M\big(\sqrt N\,'
                     r'(\hat\vartheta_N-\psi(\theta_h))\big).'))
    add(('p', r'The loss $L_M$ is continuous and bowl-shaped: its sets $\{u:L_M(u)\le a\}$ are convex and symmetric '
              r'about the origin. The local asymptotic minimax theorem, which holds for every locally asymptotically '
              r'normal sequence of experiments with non-singular information ' + cite('vandervaart1998', 'lecam2000') +
              r', bounds the error of the estimate $\hat\vartheta_N$ of the differentiable functional $\psi$:'))
    add(('eq', 'A6', r'\lim_{c\to\infty}\liminf_{N\to\infty}\sup_{|h|\le c}\mathbb{E}_{\theta_h}L_M\big(\sqrt N\,'
                     r'(\hat\vartheta_N-\psi(\theta_h))\big)\;\ge\;\mathbb{E}\,L_M(Z),\qquad Z\sim\mathcal{N}\big(0,'
                     r'\dot\psi I^{-1}\dot\psi^{\top}\big);'))
    add(('p', r'the theorem is stated with the supremum over finite sets of $h$, each of which lies in a ball '
              r'$|h|\le c$, and the left side does not decrease with $c$. With Eq. [[A5]], the left side of Eq. '
              r'[[floor]] is at least $(1-\varepsilon)\lim_{M\to\infty}\mathbb{E}\,L_M(Z)=(1-\varepsilon)\,\mathbb{E}\,'
              r'Z^{\top}G_UZ$, by monotone convergence, and $\mathbb{E}\,Z^{\top}G_UZ=\mathrm{tr}(G_U\dot\psi I^{-1}'
              r'\dot\psi^{\top})=\mathrm{tr}(GI^{-1})$. As $\varepsilon$ was arbitrary, Eq. [[floor]] follows. When '
              r'$\psi$ is twice differentiable, $G=\dot\psi^{\top}G_U\dot\psi$ is the matrix of Eq. [[Gdef]]: the '
              r'gradient of the excess vanishes at $\vartheta=\psi(\theta_0)$, so the Hessian of $\ell_{\theta_0}'
              r'(\pi_{\psi(\theta)})$ at $\theta_0$ is $2\dot\psi^{\top}G_U\dot\psi$.'))
    add(('p', r'For the maximum likelihood estimate of a stable and identifiable model class with a smooth Gaussian '
              r'likelihood, $\sqrt N(\hat\theta_N-\theta_0)$ converges in law to $\mathcal{N}(0,I^{-1})$ ' +
              cite('vandervaart1998', 'lecam2000') + r', and Proposition 1(b) gives $\ell_{\theta_0}(\pi_\theta)=('
              r'\theta-\theta_0)^{\top}G(\theta-\theta_0)+o(|\theta-\theta_0|^{2})$. So $N\ell_{\theta_0}'
              r'(\pi_{\hat\theta_N})$ converges in law to $X^{\top}GX$ with $X\sim\mathcal{N}(0,I^{-1})$. Writing '
              r'$X=I^{-1/2}\zeta$ with $\zeta$ standard normal and diagonalising $I^{-1/2}GI^{-1/2}$ gives '
              r'$\sum_i\lambda_i\chi^{2}_{1,i}$, whose mean is $\mathrm{tr}(I^{-1/2}GI^{-1/2})=F$. The Monte Carlo '
              r'runs of Section <<s_years>> check this limit at finite $N$. $\square$'))
    add(('h2', 'A.3. Proof of Proposition 1'))
    add(('p', r'(a) Given the rates, the logs are Gaussian, and the decomposition of the likelihood into the errors '
              r'of one-step prediction gives'))
    add(('eq', 'A7', r'\log p_\theta(y_{1:N}\mid q_{1:N})=-\frac{1}{2}\sum_{t=1}^{N}\Big(\varepsilon_t^{\top}'
                     r'\Sigma_n^{-1}\varepsilon_t+\log\det\Sigma_n\Big)+\mathrm{const},'))
    add(('p', r'with $\varepsilon_t=\varepsilon_t(\theta)$ the innovations of the steady Kalman predictor of the model '
              r'$\theta$ run on the logs and $\Sigma_n=\Sigma_n(\theta)$, up to a transient of the predictor that '
              r'does not change $I$. The rates enter as known inputs of the predictor, and the factor of the '
              r'likelihood for the rates given the records, the operators’ rule, does not depend on $\theta$. At '
              r'$\theta_0$ the innovation $\varepsilon_t$ is independent of the past, with covariance $\Sigma_n$, '
              r'while $\partial_j\varepsilon_t$ depends on the past only, so the increments of the score,'))
    add(('eq', 'A8', r's_{j,t}=-(\partial_j\varepsilon_t)^{\top}\Sigma_n^{-1}\varepsilon_t+\tfrac{1}{2}\,'
                     r'\varepsilon_t^{\top}\Sigma_n^{-1}\,\partial_j\Sigma_n\,\Sigma_n^{-1}\varepsilon_t-\tfrac{1}{2}\,'
                     r'\mathrm{tr}\big(\Sigma_n^{-1}\partial_j\Sigma_n\big),'))
    add(('p', r'are martingale differences, and $I_{jk}$ is the stationary mean of $s_{j,t}s_{k,t}$. Given the past, '
              r'the linear and the quadratic parts of $s_{j,t}$ are uncorrelated, since the odd moments of '
              r'$\varepsilon_t$ vanish; the linear parts give the first term of Eq. [[Iexact]], and the quadratic '
              r'parts give the second, by $\mathrm{Cov}(\varepsilon^{\top}A\varepsilon,\varepsilon^{\top}B\varepsilon)='
              r'2\,\mathrm{tr}(A\Sigma_nB\Sigma_n)$ for symmetric $A$ and $B$ ' + cite('isserlis1918', 'magnus1978') +
              r'. Differentiating the recursion of the predictor gives a linear recursion for $\partial_j'
              r'\varepsilon_t$ driven by the same records, so the aquifer, the operators’ filter, the predictor of '
              r'$\theta_0$ and its $p$ derivatives form one stable linear system driven by white noise. Its stationary '
              r'covariance solves one Stein equation ' + cite('smith1968') + r', and the first term of Eq. '
              r'[[Iexact]] is a trace against a block of it. The derivatives of the gain and of $\Sigma_n$ come from '
              r'the derivative of the filter Riccati equation, a Stein equation in $\partial_jS$ with the matrix '
              r'$A(I-MC)$.'))
    add(('p', r'(b) By Theorem 1, applied on the true aquifer to the optimal rule $\pi_\theta$ of a model $\theta$, '
              r'$\ell_{\theta_0}(\pi_\theta)=W\,\bar{\mathbb{E}}_\theta\,d_t(\theta)^{2}$, where $d_t(\theta)=q^{\theta}_t-'
              r'q^{*}_t$ is the difference between the action of $\pi_\theta$, which runs the filter of $\theta$, and '
              r'the action of the optimal rule on the same records, and $\bar{\mathbb{E}}_\theta$ is the stationary '
              r'mean along the closed loop of $\pi_\theta$. On any records $d_t(\theta_0)=0$, and $d_t(\theta)=(\theta-'
              r'\theta_0)^{\top}\xi_t+r_t$, with $\xi_t$ the derivative of Eq. [[Gexact]] computed on those records '
              r'and $\mathbb{E}\,r_t^{2}=O(|\theta-\theta_0|^{4})$. The closed loop of $\pi_\theta$ differs from the '
              r'optimal one by $O(|\theta-\theta_0|)$, and so do the second moments of $\xi_t$ along it; with the '
              r'Cauchy–Schwarz inequality for the cross term,'))
    add(('eq', 'A9', r'\ell_{\theta_0}(\pi_\theta)=W\,(\theta-\theta_0)^{\top}\,\mathbb{E}^{*}\big[\xi_t\xi_t^{\top}'
                     r'\big]\,(\theta-\theta_0)+O\big(|\theta-\theta_0|^{3}\big),'))
    add(('p', r'where $\mathbb{E}^{*}$ is the mean along the optimal closed loop. Hence $H=2G$ with $G$ of Eq. '
              r'[[Gexact]]: the change of the closed loop enters only at third order. The derivatives of $K_\theta$ '
              r'solve the derivative of the control Riccati equation, a Stein equation in $\partial_jP$ with the '
              r'matrix $A-BK$, and the derivatives of the filter of $\theta$ run on fixed records obey linear '
              r'recursions, so $G$ is again a trace against the stationary covariance of one stable linear system. '
              r'$\square$'))
    add(('h2', 'A.4. Proof of Proposition 3'))
    add(('p', r'(a) Let $q_t=-k\hat z_{t|t}$ stabilise the aquifer. By A.1, $\hat z_{t+1|t+1}=(A-Bk)\hat z_{t|t}+M'
              r'\nu_{t+1}$ with innovations independent of the past, the cost given the records is Eq. [[A1]], and the '
              r'relative value of the rule is $\hat z^{\top}P_k\hat z$, where $P_k$ solves the Lyapunov equation '
              r'$P_k=Q+k^{\top}Rk+(A-Bk)^{\top}P_k(A-Bk)$. The greedy improvement minimises over $q$ the cost of one '
              r'month given the records plus the expected value of the next belief, which by Eqs. [[A1]] and [[A2]] '
              r'is $\hat z^{\top}Q\hat z+Rq^{2}+(A\hat z+Bq)^{\top}P_k(A\hat z+Bq)$ up to terms free of $q$. Its '
              r'minimum is at $q=-(R+B^{\top}P_kB)^{-1}B^{\top}P_kA\,\hat z_{t|t}$, a belief rule. Because the '
              r'conditional law of the future given the records depends on them only through $\hat z_{t|t}$ (A.1), '
              r'no use of the records beyond the belief improves the rule further. The map from $k$ to the new gain is '
              r'the iteration of ' + cite_t('hewer1971') + r', which is Newton’s method for the control Riccati '
              r'equation: it keeps the gain stabilising and converges quadratically to $K$.'))
    add(('p', r'(b) Let the window rule be $q_t=x^{\top}w_t$, and let $\rho_t$ be its state, the past rates and '
              r'readings that its window holds. Given the records, $\rho_t$ is known and $z_t$ has the law '
              r'$\mathcal{N}(\hat z_{t|t},\Sigma_f)$ (A.1), so the relative value of the rule given the records is a '
              r'quadratic function of $(\hat z_{t|t},\rho_t)$, and the next pair $(\hat z_{t+1|t+1},\rho_{t+1})$ is '
              r'linear in $(\hat z_{t|t},\rho_t)$, in the action and in the innovation. The greedy improvement thus '
              r'minimises a quadratic function of the action whose coefficients are linear in $(\hat z_{t|t},\rho_t)$, '
              r'and its minimiser is $q^{+}_t=-k_1\hat z_{t|t}-k_2\rho_t$: the Kalman filter combined with the state '
              r'of the rule. On the records of a belief rule, $\hat z_{t|t}$ is a linear function of the window '
              r'(Theorem 6b), and so is $q^{+}_t$. Deployed, however, $q^{+}$ feeds its own rates into $\rho_t$ and '
              r'into the filter; its transfer function from the readings to the rate has the McMillan degree of the '
              r'realisation in $(\hat z_{t|t},\rho_t)$ after cancellations, which in general exceeds four, while every '
              r'rule on a window of four past rates and of readings back to $y_{t-4}$ has a common denominator of degree at most four and so a McMillan '
              r'degree of at most four. The improvement of a window rule is therefore not, in general, a rule on the '
              r'same window. $\square$'))

    # ------------------------------------------------------------------------------------------- Appendix B
    add(('h', 'Appendix B. The experiments and their scripts'))
    add(('p', r'Every number in the article is read from a single file of results, res/years.json, by the scripts that '
              r'write the text, so the two cannot drift apart. The experiments are MATLAB '
              r'functions that need no toolbox and also run in GNU Octave. The reported results were computed in GNU '
              r'Octave 8.4, with one thread per run and the seeds fixed in the scripts; the Monte Carlo results '
              r'depend on the random number generator of the platform. Table {{texp}} lists the experiments; the '
              r'function yg_collect gathers their results, and yg_figs draws the figures. The library contains '
              r'solvers for the Riccati equations by doubling ' + cite('lin2006') + r' and for the Stein equations, '
              r'routines for the exact information and curvature, and the training of the deep agents by '
              r'back-propagation through time ' + cite('werbos1990') + r' ' + cite('code') + r'.'))
    rows = [['E1', 'yg_exp_identity', 'Theorem 1, Corollary 1',
             'Both sides of the identity: exact for linear rules, by simulation for non-linear ones; certificates'],
            ['E2', 'yg_exp_floor', 'Theorem 2, Proposition 1',
             'Information and curvature, checked by finite differences; floors and years'],
            ['E3', 'yg_exp_mc', 'Theorem 2',
             'Monte Carlo of the likelihood learner, four and eight coefficients'],
            ['E4', 'yg_exp_coverage', 'Theorem 3',
             'Square-root law, comparison at equal cost, coverage of the logs'],
            ['E5', 'yg_exp_monitor', 'Section <<s_cover>>', 'Monitoring networks priced by the floor'],
            ['E6', 'yg_exp_critic', 'Theorem 4(a)',
             'Long-run variance, modal sums, years to value a rule'],
            ['E6o', 'yg_exp_omega', 'Theorem 4(b), (c)',
             'Least-squares and averaged temporal differences, basis invariance, their noise'],
            ['E7', 'yg_exp_tail', 'Theorem 5', 'Levels of the tail, clustering, the dry decade'],
            ['E8', 'yg_exp_window', 'Theorem 6(a), (c)',
             'Exact and delayed windows, shorter windows, readings only'],
            ['E8b', 'yg_exp_window2', 'Theorem 6(b)', 'The filtered state in the window, observability'],
            ['E9', 'yg_exp_deep', 'Section <<s_deep>>',
             'Deep agents: the three errors, their interaction, certificates'],
            ['E9b', 'yg_exp_r2dev', 'Section <<s_deep>>', 'The clay salt in the window of an imperfect rule'],
            ['E10', 'yg_exp_landscape', 'Proposition 2',
             'Gradient descent on six windows from 100 random starts'],
            ['E10b', 'yg_exp_hesswin', 'Proposition 2', 'The exact quadratic form and its Hessian'],
            ['E11', 'yg_exp_closure', 'Proposition 3',
             'Hewer’s iteration, improvement of window rules, projected policy iteration']]
    add(('cap', r'Table {{texp}}. The experiments: script, statements checked and quantities computed. All '
                r'scripts are in the code repository, and the library is in its folder lib.'))
    add(('table', ['Exp.', 'Script', 'Statements', 'What it computes'], rows, [1.3, 3.3, 3.6, 8.3], 9))
    add(('refs',))
    return B
