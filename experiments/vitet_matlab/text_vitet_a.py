"""VITET-GO article, part A: front matter, introduction and the test aquifer (Sections 1 and 2)."""
import math

from vitet_common import cite, cite_t, cite_in, f, g, pc, sci, years

TITLE = ('How many years of logs does a pumping agent need? Exact limits on learning to control seawater '
         'intrusion')
KEYWORDS = ('Keywords: seawater intrusion; reinforcement learning; sample complexity; Fisher information; '
            'policy evaluation; groundwater management')


def highlights(R):
    """The five highlights (at most 85 characters each), with their numbers read from the results."""
    y1 = R['E2']['phys4']['years1']
    base = next(r for r in R['E6']['sweep'] if r[0] == 1 and abs(r[1] - 0.995) < 1e-9)
    yv = float(f'{base[7]:.3g}')
    hl = ('The excess cost of any pumping rule is an exact mean square: a training certificate',
          f'A rule within 1% of the optimum takes {y1:.0f} years of logs: a local minimax floor',
          'Timid operators teach most per unit cost; coverage measures rank their logs last',
          'Four rates and four readings hold the clay salt; badly trained agents\u2019 rates hide it',
          f'Valuing a rule to 1% takes {yv:,.0f} years of logs; controlling to 1% takes {y1:.0f}'.replace(',', ' '))
    assert all(len(h) <= 85 for h in hl), [len(h) for h in hl]
    return hl


def part(R, s):
    B = []
    add = B.append
    P, b = R['par'], R['base']
    E1, E2, E4 = R['E1'], R['E2'], R['E4']
    lin = {x['name']: x for x in E1['lin']}
    op1 = lin['operators, optimal gain, e sd 0.1']['rel']
    op08 = lin['operators, 0.8 x gain, e sd 0.1']['rel']
    op04 = lin['operators, 0.4 x gain (timid), e sd 0.1']['rel']
    w44 = next(w for w in R['E10b']['win'] if w['na'] == 4 and w['nb'] == 4)
    cond44, n44 = w44['cond'], int(R['E10']['w5']['count'])
    E9b = R['E9b']
    i1 = min(range(len(E9b['ex'])), key=lambda i: abs(math.log10(E9b['ex'][i]) + 2))
    assert abs(E9b['ex'][i1] - 0.01) < 1e-9 and E9b['rho'][0] == 0
    r2_1 = E9b['r2'][i1][0]
    Js = b['Jstar']
    add(('title', TITLE))
    add(('authors', 'Dulian Zeqiraj'))
    add(('affil', 'Department of Energy Resources, Faculty of Geology and Mining, Polytechnic University of Tirana, '
                  'Tirana, Albania'))
    add(('authors', 'E-mail: dulian.zeqiraj@fgjm.edu.al'))
    add(('h', 'Highlights'))
    for t in highlights(R):
        add(('b', t))
    add(('h', 'Abstract'))
    add(('p', s['abstract']))
    add(('kw', KEYWORDS))

    # ------------------------------------------------------------------------------------------- 1 Introduction
    add(('h', '#. Introduction <<intro>>'))
    add(('p', 'The pumping of a coastal aquifer is a control problem with a slow and partly hidden state. Each month '
              'the operators of a well field choose how much to pump; the head at the coast falls with the pumping '
              'and rises with recharge, the toe of the seawater wedge advances when the head falls, and the supply '
              'wells turn brackish when the toe reaches their capture zone ' + cite('werner2013') + '. Optimising '
              'such decisions with simulation models is an established field ' + cite('ketabchi2015') + ', and '
              'the aquifers of the Albanian coast, where pumping for towns and irrigation meets intrusion along a '
              'low coastal plain, are typical of the need ' + cite('kumanova2014', 'eftimi2023') + '. Part of the '
              'state is not measured at all. Salt that enters the clay layers during an advance of the wedge is '
              'released back into the aquifer for decades after the wedge has retreated, by diffusion out of the '
              'low-permeability layers ' + cite('chapman2005') + ' and by exchange between mobile and immobile '
              'water at many rates ' + cite('haggerty1995') + '. This store of salt has no well of its own; it is '
              'seen only through the chloride of a sentinel well, mixed with the wedge itself.'))
    add(('p', 'Deep reinforcement learning promises pumping rules learnt from data instead of designed from a '
              'model. Agents of this kind learn control from raw observations after millions of trials in a '
              'simulator ' + cite('mnih2015') + '; an agent for a well field would learn from the operating records '
              'of the utility, from a simulator calibrated on them, or from both. Five questions decide whether '
              'this can work. How many years of records does a learning agent need before its rule is close to '
              'the best one? Which records teach fastest: those of careful operators, of careless ones, or of '
              'operators who add a deliberate perturbation? What must the agent remember to stand in for the '
              'hidden salt of the clays? Does the critic of an agent, which values its rule from one long record, '
              'converge at a useful rate, and what sets that rate? And when an agent is trained, how much of its '
              'loss is due to too few records, to too small a network, or to an optimiser that stopped early?'))
    add(('p', 'The theory of reinforcement learning answers these questions only in the worst case. For a finite '
              'Markov decision process with a generative model, the minimax number of samples grows like the '
              'third power of the effective horizon ' + cite('azar2013', 'li2024q', 'li2024model') + ', and the '
              'regret of online learning follows the same scale ' + cite('zhang2025') + '. For an aquifer whose '
              'clays remember salt for some 200 months, a horizon of that length multiplies every such bound by '
              'about eight million. Offline learning from a fixed record needs the record to cover what the '
              'optimal rule would do ' + cite('rashidinejad2022', 'yan2023') + '. Temporal-difference learning '
              + cite('sutton1988', 'tsitsiklis1997', 'tsitsiklis1999') + ' has finite-time bounds that grow with '
              'the mixing time of the chain and with the inverse of the smallest eigenvalue of the covariance of '
              'the features ' + cite('bhandari2021', 'chen2024') + ', and an instance-dependent analysis shows '
              'what part of these bounds is real ' + cite('khamaru2021') + '. Policy-gradient methods reach a '
              'global optimum when a gradient-domination inequality holds ' + cite('polyak1963', 'karimi2016',
                                                                                   'bhandari2024') + ', which is '
              'true for state feedback in linear-quadratic control ' + cite('fatkhullin2021', 'hu2023') + ' but '
              'not in general for output feedback ' + cite('tang2023') + ', and can be slow even when it holds '
              + cite('li2023softmax') + '. Learning the linear-quadratic regulator from data has worst-case rates '
              + cite('dean2020') + ' and local lower bounds on regret ' + cite('ziemann2025') + '. None of these '
              'results gives a number of years for a particular aquifer, and none says which operating records '
              'teach fastest.'))
    add(('p', 'Two older bodies of work point the way. The local asymptotic minimax theorem of Hájek and Le Cam '
              + cite('vandervaart1998', 'lecam2000') + ' gives a limit that no estimator can beat in a '
              'neighbourhood of the truth, and that the maximum likelihood estimator attains: a lower bound for the '
              'instance at hand, not for the worst case. And identification for the intended use of the model '
              + cite('gevers1986', 'hjalmarsson2005', 'bombois2006') + ' designs experiments, in open or closed '
              'loop ' + cite('forssell1999') + ', so that the model is good where the controller needs it. What '
              'has been missing is the link between these ideas and the questions of learning agents: a limit in '
              'years that binds every learner of a regular family, whatever it does with the logs; an exact measure of the loss of any learnt rule; and '
              'answers to the questions of memory, coverage, criticism and training for a physical system with a '
              'hidden slow state.'))
    add(('p', 'This article builds that link and calls it VITET-GO, from the Albanian word for "the years". VITET-GO '
              'is the local minimax number of years of operating records that any learner whose rules lie in a regular family needs before its '
              'pumping rule is within a given share of the optimal cost, together with the exact results that '
              'tell what shortens it. It is worked out for a test aquifer of four states whose clay salt is '
              'hidden and drives a feedback that makes the unmanaged intrusion unstable. Each of the following is, '
              'to the best of the author’s knowledge, new:'))
    for t in (
            r'an exact identity for the excess cost of any pumping rule that uses the records only, linear or not, '
            r'randomised or not: the long-run mean of the squared distance, in a known metric, between the action '
            r'taken and the action of the optimal rule given the same records (Theorem 1); it gives an exact '
            r'certificate of training and shows that the cost of a planned perturbation does not depend on its '
            r'spectrum at the optimal gain (Corollary 1);',
            r'the floor $\mathrm{tr}(GI^{-1})/N$ on the excess cost after $N$ months of logs, binding for every '
            r'learner whose rules include the optimal rules of nearby aquifers and attained by maximum likelihood '
            r'(Theorem 2), with the Fisher information $I$ and the curvature $G$ of the cost computed exactly by '
            r'Stein equations (Proposition 1): ' + f(E2['phys4']['years1'], 1) + r' years of logs for a rule '
            r'within 1% of the optimum with a four-parameter physical model and ' + f(E2['phys8']['years1'], 1) +
            r' years with eight;',
            r'a square-root law for the value of imperfect operation: a detuning of the operators buys a drop of '
            r'the floor proportional to the square root of its cost, against a linear drop for a planned '
            r'perturbation of the same cost (Theorem 3); the logs of timid operators, the most informative of those '
            r'compared, are those that the coverage measures of offline learning rank worst (Section <<s_cover>>);',
            r'the exact variance of a critic that values a rule from one record, set by how the cost loads on the '
            r'slow modes of the closed loop and not by its mixing time, with least-squares temporal differences '
            r'invariant to the basis of the features (Theorem 4), and its counterpart for the tail of the chloride '
            r'that a quantile critic learns (Theorem 5);',
            r'the exact memory of a pumping rule: four past rates and the current and three past readings carry '
            r'the filtered estimate of the whole state, the hidden clay salt included (Theorem 6); over this '
            r'window the excess cost of every stabilising linear rule is an exact quadratic form in the distance '
            r'of its coefficients from the optimal ones, whose condition number, ' + sci(cond44, 1) + r', is the '
            r'price of learning the clays through a window (Proposition 2); gradient descent with a quasi-Newton finish reached the optimum '
            r'from all ' + str(n44) + r' random starts, but a step of policy improvement keeps the class of belief rules only with the memory '
            r'of the filter and, deployed, leaves the class of window rules even from a belief rule, and projected '
            r'policy iteration diverges even from '
            r'the optimum (Proposition 3);',
            r'the three errors of a deep agent (approximation, estimation, optimisation), the first two computed exactly and the third certified by '
            r'Monte Carlo, with an interaction term by which they do not add, and an exact law for the share of the '
            r'hidden clay salt that the window of an imperfect rule keeps: a chance departure from the optimal '
            r'rule that costs 1% of $J^{*}$ leaves ' + pc(r2_1, 0) + r' of it, agents that trained well kept more '
            r'than such departures of the same cost, and agents that stalled kept less (Section <<s_deep>>);',
            r'open MATLAB/GNU Octave code that reproduces every number of the paper, the Monte Carlo results exactly '
            r'under GNU Octave 8.4 ' + cite('code') + r'.'):
        add(('b', t))
    add(('p', 'Section <<s_bed>> sets out the test aquifer, the operators and the learners. Sections <<s_ident>> to '
              '<<s_deep>> state and verify the results: the identity (Section <<s_ident>>), the years '
              '(Section <<s_years>>), the value of the logs and of the monitoring network (Section <<s_cover>>), '
              'the critic (Section <<s_critic>>), the tail (Section <<s_tail>>), the memory of a rule '
              '(Section <<s_window>>), its landscape and closure (Section <<s_land>>) and the errors of deep agents '
              '(Section <<s_deep>>). Section <<s_disc>> discusses what the results mean for the management of '
              'coastal aquifers and for the training of agents, and Section <<s_concl>> concludes. Appendix A '
              'gives the proofs and Appendix B the experiments and their scripts.'))

    # ------------------------------------------------------------------------------------------- 2 Test bed
    add(('h', '#. The test aquifer, the operators and the learners <<s_bed>>'))
    add(('h2', '#. A coastal aquifer with salt hidden in the clays'))
    add(('p', r'Time runs in months, $t=0,1,2,\ldots$. The state of the aquifer is $z_t=(m_t,h_t,X_t,c_t)^{\top}$: '
              r'the anomaly of soil moisture, which drives recharge; the head at the coast; the advance of the toe '
              r'of the seawater wedge; and the salt stored in the clays. The pumping rate $q_t$ is the decision. '
              r'All quantities are scaled anomalies without units, and the dynamics are linear and Gaussian,'))
    add(('eq', 'dyn', r'z_{t+1}=Az_t+Bq_t+w_t,\qquad y_t=Cz_t+v_t,'))
    add(('p', r'with independent $w_t\sim\mathcal{N}(0,\Sigma_w)$ and $v_t\sim\mathcal{N}(0,V)$. The records '
              r'$y_t$ are the coastal head and the chloride of a sentinel well, which sees the toe and half of the '
              r'clay salt. The matrices of the test aquifer are'))
    add(('eq', 'mats', [r'A=\begin{pmatrix}0.7&0&0&0\\0.3&0.85&0&0\\0&-0.5&0.9&0.1\\0&0&0.02&0.995\end{pmatrix},\quad '
                        r'B=\begin{pmatrix}0\\-0.3\\0\\0\end{pmatrix},\quad '
                        r'C=\begin{pmatrix}0&1&0&0\\0&0&1&0.5\end{pmatrix},',
                        r'\Sigma_w=\mathrm{diag}(0.5^{2},0.1^{2},0.1^{2},0.02^{2}),\qquad V=\mathrm{diag}(0.05^{2},0.3^{2}).']))
    add(('p', r'Soil moisture persists with the factor 0.7 and feeds the head; the head persists with 0.85 and '
              r'falls by 0.3 per unit of pumping; the toe persists with 0.9, advances by 0.5 per unit fall of the '
              r'head and by 0.1 per unit of clay salt; and the clays take up 2% of the toe each month and keep '
              r'99.5% of their salt, a memory of 200 months. The exchange between the toe and the clays is a '
              r'positive feedback: the block of $A$ that couples them has the eigenvalue ' + f(b['rhoA'], 4) +
              r', so without management the intrusion grows by 1.3% a month. The cost of a month is'))
    add(('eq', 'cost', r'\mathcal{C}_t=(\ell^{\top}z_t)^{2}+Rq_t^{2},\qquad \ell=(0,0,1,0.5)^{\top},\quad R=0.5,'))
    add(('p', r'the square of the salinity of the capture zone of the supply wells plus the deficit of supply, '
              r'with $Q=\ell\ell^{\top}$. A rule $\pi$ chooses $q_t$ from the records only, that is from $y_0,'
              r'\ldots,y_t$, the past rates $q_0,\ldots,q_{t-1}$ and, if it is randomised, an independent source '
              r'of randomness. Its cost is the long-run average'))
    add(('eq', 'Jpi', r'J(\pi)=\lim_{T\to\infty}\frac{1}{T}\sum_{t=0}^{T-1}\mathbb{E}\,\mathcal{C}_t ,'))
    add(('p', r'whenever the limit exists; for rules with bounded second moments, the identity of Theorem 1 holds '
              r'for the averages over every horizon $T$ and so for the upper and lower limits alike.'))
    add(('h2', '#. The optimal rule'))
    add(('p', r'By the separation principle ' + cite('wonham1968') + r', the optimal rule is linear in the filtered '
              r'estimate of the state given the records, $\hat z_{t|t}=\mathbb{E}[z_t\mid y_{0:t},q_{0:t-1}]$, '
              r'which the steady Kalman filter ' + cite('kalman1960') + r' computes:'))
    add(('eq', 'kf', r'\hat z_{t|t}=\hat z_{t|t-1}+M\,(y_t-C\hat z_{t|t-1}),\qquad \hat z_{t+1|t}=A\hat z_{t|t}+Bq_t,'))
    add(('p', r'with the prior covariance $S$, the innovation covariance $\Sigma_n=CSC^{\top}+V$, the filtered '
              r'gain $M=SC^{\top}\Sigma_n^{-1}$ and the filtered covariance $\Sigma_f=(I-MC)S$. The control '
              r'Riccati equation $P=Q+A^{\top}PA-A^{\top}PB\,W^{-1}B^{\top}PA$ gives the weight $W=R+B^{\top}PB$ '
              r'and the gain $K=W^{-1}B^{\top}PA$; both Riccati equations are solved by the doubling algorithm of '
              + cite_t('lin2006') + r'. The optimal rule and its cost are'))
    add(('eq', 'opt', r'q^{*}_t=-K\hat z_{t|t},\qquad J^{*}=\mathrm{tr}(Q\Sigma_f)+\mathrm{tr}(PM\Sigma_nM^{\top}).'))
    add(('p', r'For the test aquifer $J^{*}=' + f(Js, 5) + r'$, $W=' + f(b['W'], 4) + r'$ and $K=(' +
              ', '.join(f(k, 3) for k in b['K']) + r')$: the optimal rule pumps less when the estimated toe or '
              r'clay salt is high and more when the head is high. The closed loop under the optimal rule has '
              r'the eigenvalues ' + f(b['cl_poles'][0], 3) + r', ' + f(b['cl_poles'][1], 3) + r' and a pair at '
              + f(b['cl_poles'][2], 3) + r', and the filter those of $(I-MC)A$, of which the slowest is '
              + f(b['filt_poles'][0], 3) + r'. The slow eigenvalue ' + f(b['cl_poles'][0], 3) + r' of the closed '
              r'loop, a relaxation time of ' + f(1 / (1 - b['cl_poles'][0]), 1) + r' months, comes from the '
              r'clays: management can hold the feedback but not speed up the release of the stored salt.'))
    add(('h2', '#. The operators and their logs'))
    add(('p', r'The utility keeps logs: the records $y_t$ and the rates $q_t$ of every month. The operators who '
              r'wrote them used the records only. They ran a filter of their own model, $o_t$, the analogue of '
              r'$\hat z_{t|t}$, and pumped'))
    add(('eq', 'ops', r'q_t=-K_{\mathrm{op}}\,o_t+e_t+d_t,\qquad K_{\mathrm{op}}=g\,K,'))
    add(('p', r'with a gain factor $g$ ($g=1$ for careful operators, $g<1$ for timid ones), an unplanned '
              r'variation $e_t\sim\mathcal{N}(0,\sigma_e^{2})$ (pumps switched for demand, breakdowns; '
              r'$\sigma_e=0.1$ unless stated) and, in some experiments, a planned perturbation $d_t=\varphi '
              r'd_{t-1}+\eta_t$ with stationary standard deviation $\sigma_d$, a dither that the operators add on '
              r'purpose. With their own model equal to the truth, careful operators lose ' + pc(op1, 2) + r' of '
              r'$J^{*}$, operators with $g=0.8$ lose ' + pc(op08, 1) + r' and timid operators with $g=0.4$ lose '
              + pc(op04, 0) + r' (Section <<s_ident>>). The logs of $N$ months are the data of every learner.'))
    add(('h2', '#. Learners'))
    add(('p', r'Four kinds of learners are studied, all of which use the records only; the critics end with a value, the others with a rule. A '
              r'likelihood learner fits a physical model class to the logs by maximum likelihood, with the pumping '
              r'as a known forcing, and deploys the optimal rule of the fitted model. The class "phys4" frees the '
              r'four coefficients that are hardest to know in practice: the effect of pumping on the head '
              r'($\beta_q=0.3$), of the head on the toe ($a_{Xh}=0.5$), the persistence of the toe ($a_{XX}=0.9$) '
              r'and the push of the clay salt on the toe ($a_{Xc}=0.1$); "phys8" also frees the persistence of the '
              r'head (0.85), the effect of soil moisture on the head (0.3), the uptake of salt by the clays (0.02) '
              r'and their retention (0.995). Model-free critics value a rule from the logs: the mean of the logged '
              r'cost, temporal-difference (TD) learning and least-squares TD (LSTD) with linear features ' +
              cite('bradtke1996', 'boyan2002') + r', and a quantile critic of the tail ' + cite('dabney2018') +
              r'. Policy-gradient learners search over linear rules on a window of past rates and readings. Deep '
              r'agents are neural networks that read such a window and are trained by back-propagation through '
              r'time ' + cite('werbos1990') + r' in a simulated aquifer, the true one or one calibrated on the '
              r'logs.'))
    return B
