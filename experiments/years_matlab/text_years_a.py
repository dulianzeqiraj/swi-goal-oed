"""YEARS-GO article, part A: front matter, introduction and the test aquifer (Sections 1 and 2)."""
import math

from years_common import cite, cite_t, cite_in, f, g, pc, sci, years

TITLE = ('How many years of logs does a pumping agent need? Exact limits on learning to control seawater '
         'intrusion')
KEYWORDS = ('Keywords: seawater intrusion; reinforcement learning; sample complexity; Fisher information; '
            'policy evaluation; groundwater management')


def highlights(R):
    """The five highlights (at most 85 characters each), with their numbers read from the results."""
    y1 = R['E2']['phys4']['years1']
    base = next(r for r in R['E6']['sweep'] if r[0] == 1 and abs(r[1] - 0.995) < 1e-9)
    yv = float(f'{base[7]:.3g}')
    hl = ('The excess cost of any pumping rule is an exact mean square that certifies training',
          f'A local minimax floor: a rule within 1% of the optimum needs {y1:.0f} years of logs',
          'Timid operators’ logs teach most per unit cost; coverage measures rank them last',
          'Four rates and four readings hold the clay salt; stalled agents keep less than chance',
          f'Valuing a rule to 1% takes {yv:,.0f} years of logs; controlling to 1% needs only {y1:.0f}'.replace(',', ' '))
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
    add(('p', 'Managing a coastal aquifer is a control problem with a slow and partly hidden state. Each month '
              'the operators of a well field decide how much water to abstract. Pumping lowers the head at the '
              'coast and recharge raises it again; when the head drops, the toe of the seawater wedge advances, '
              'and once it reaches the capture zone of the supply wells, they turn brackish ' +
              cite('werner2013') + '. Optimising '
              'such decisions with simulation models is an established field ' + cite('ketabchi2015') + ', and '
              'the aquifers of the Albanian coast, where abstraction for towns and irrigation meets intrusion '
              'along a low coastal plain, are a typical case ' + cite('kumanova2014', 'eftimi2023') + '. Part of '
              'the state is never measured. Salt that enters the clays while the wedge advances returns to the '
              'aquifer for decades after it has retreated, by diffusion out of these low-permeability layers ' +
              cite('chapman2005') + ' and by exchange between mobile and immobile '
              'water at many rates ' + cite('haggerty1995') + '. No well samples this store directly; a sentinel '
              'well sees it only in its chloride, mixed with the signal of the wedge itself.'))
    add(('p', 'Deep reinforcement learning offers another route: pumping rules learnt from data rather than '
              'designed from a model. Agents of this kind acquire control skills from raw observations over '
              'millions of simulated trials ' + cite('mnih2015') + '; an agent for a well field would be '
              'trained on its operating records, on a simulator calibrated to them, or on both. '
              'Before a utility could trust such an agent with its pumps, five questions need answers. How many '
              'years of records does it need before its rule comes close to the best one? Which records '
              'teach fastest: those of careful operators, of careless ones, or of operators who perturb the '
              'pumping on purpose? What must the agent remember to stand in for the hidden salt of the clays? '
              'Does its critic, the part that values the current rule from one long record, '
              'converge at a useful rate, and what sets that rate? And once it is trained, how much of its '
              'loss is due to too few records, to too small a network, or to an optimiser that stopped early? '
              'For the utility the first two are matters of practice: how long its records must be, and whether '
              'its operators should change the way they pump to make those records more informative.'))
    add(('p', 'Learning theory answers these questions only for the worst case. Take a finite Markov decision '
              'process, a controlled chain with finitely many states, and a generative model, a '
              'simulator that can be started from any state. The minimax number of samples, that needed '
              'for the hardest problem of this class, then grows like the cube of the effective horizon, the '
              'span of steps over which future costs still count ' + cite('azar2013', 'li2024q', 'li2024model') +
              ', and the regret of online learning, the extra cost paid during training, follows the same scale ' +
              cite('zhang2025') + '. For an aquifer whose '
              'clays remember salt for some 200 months, a horizon of that length multiplies every such bound by '
              'about eight million. Offline learning, from fixed data without fresh trials, needs the record '
              'to cover what the optimal rule would do ' + cite('rashidinejad2022', 'yan2023') + '. Temporal-'
              'difference learning ' + cite('sutton1988', 'tsitsiklis1997', 'tsitsiklis1999') + ', which corrects '
              'a value estimate by the gap between successive predictions, has finite-time bounds that grow with '
              'the mixing time of the chain, how long it takes to forget its starting point, and with the inverse '
              'of the smallest eigenvalue of the covariance of the features ' + cite('bhandari2021', 'chen2024') +
              ', and an analysis of the particular problem '
              'shows what part of them is real ' + cite('khamaru2021') + '. Policy-gradient methods, '
              'which improve a rule by stepping down the slope of its cost, reach a global optimum when a '
              'gradient-domination inequality holds, that is when a gradient near zero guarantees a small excess '
              'cost ' + cite('polyak1963', 'karimi2016',
                             'bhandari2024') + '. This is '
              'true for state feedback in linear-quadratic control (linear dynamics, quadratic cost), where the '
              'rule sees the whole state ' + cite('fatkhullin2021', 'hu2023') + ', but '
              'not in general for output feedback, where it sees only measurements ' + cite('tang2023') +
              ', and convergence can be slow even then '
              + cite('li2023softmax') + '. Learning the linear-quadratic regulator, the optimal controller of such '
              'a system, from data has worst-case rates '
              + cite('dean2020') + ' and local lower bounds on regret ' + cite('ziemann2025') + '. None of these '
              'results gives a number of years for a particular aquifer, and none says which operating records '
              'are the most informative.'))
    add(('p', 'Two older lines of work point the way. The local asymptotic minimax theorem of Hájek and Le Cam '
              + cite('vandervaart1998', 'lecam2000') + ' gives a limit that no estimator can beat in a small '
              'neighbourhood of the truth as the data grow, and that the maximum likelihood estimator attains: a '
              'lower bound for the instance at hand, not for the worst case. Identification for the intended use '
              'of the model '
              + cite('gevers1986', 'hjalmarsson2005', 'bombois2006') + ' designs experiments, with the feedback switched off or running, '
              'that is in open or closed loop ' + cite('forssell1999') + ', so that the model is '
              'accurate where the controller needs it. What '
              'has been missing is a link between these ideas and the questions of learning agents: a limit in '
              'years that holds for every learner of a regular family, whatever it does with the logs (the records '
              'and the pumping rates); an exact measure of the loss of any learnt rule; and '
              'answers on memory, coverage, critics and training for a physical system with a slow hidden '
              'state.'))
    add(('p', 'This article builds that link and calls it YEARS-GO: the local minimax number of years of operating '
              'records that any learner whose rules lie in a regular family needs before its '
              'pumping rule comes within a given share of the optimal cost, together with the exact results that '
              'say what shortens it. Here local minimax means the worst case over a small neighbourhood of the true '
              'aquifer rather than over all possible ones; a regular family is a set of rules that depends smoothly on '
              'finitely many parameters and contains the optimal rules of these neighbouring aquifers. The '
              'results are worked out for a test aquifer with four state variables, whose clay salt is hidden and '
              'drives a feedback that makes unmanaged intrusion unstable. To the best of the author’s knowledge, '
              'each of the following is new:'))
    for t in (
            r'an exact identity for the excess cost of any pumping rule that uses the records only, linear or not, '
            r'randomised or not: the long-run mean of the squared distance, in a known metric, between the action '
            r'taken and the one the optimal rule would take on the same records (Theorem 1); it certifies '
            r'training exactly and shows that, at the optimal gain, the cost of a planned perturbation does not '
            r'depend on its spectrum, that is on whether it varies slowly or quickly (Corollary 1);',
            r'the floor $\mathrm{tr}(GI^{-1})/N$, a lower limit on the excess cost after $N$ months of logs that '
            r'binds every learner whose rules include the optimal rules of nearby aquifers and that maximum '
            r'likelihood attains (Theorem 2); the Fisher information $I$, a measure of how much the logs reveal '
            r'about the unknown coefficients, and the curvature $G$, which says how fast the true cost '
            r'rises when the rule is optimal for a slightly wrong model, are computed exactly by '
            r'Stein equations, which are linear in the stationary covariances (Proposition 1): ' +
            f(E2['phys4']['years1'], 1) + r' years of logs for a rule '
            r'within 1% of the optimum with a four-parameter physical model and ' + f(E2['phys8']['years1'], 1) +
            r' years with eight;',
            r'a square-root law for the value of imperfect operation: detuning the operators, that is reducing '
            r'their gain, lowers the floor in proportion to the square root of its cost, whereas a planned '
            r'perturbation of the same cost does so only linearly (Theorem 3); the logs of '
            r'timid operators are the most informative of those compared, yet the coverage measures of offline '
            r'learning, which ask whether a record shows what the optimal rule does, rank them worst (Section '
            r'<<s_cover>>);',
            r'the exact variance of a critic that values a rule from one record, set by how strongly the cost '
            r'loads on the slow modes of the closed loop, the patterns of the managed aquifer that die out slowly, '
            r'and not by its mixing time, with least-squares temporal differences giving the same estimate in any '
            r'basis of the features (Theorem 4); and its counterpart for a quantile critic, which '
            r'learns the tail of the chloride rather than its mean (Theorem 5);',
            r'the exact memory of a pumping rule: four past rates, with the current and three past readings, carry '
            r'the filtered estimate of the whole state, the hidden clay salt included (Theorem 6); over this '
            r'window the excess cost of every linear rule that keeps the aquifer stable is an exact quadratic '
            r'form in the distance of its coefficients from the optimal ones, and the condition number of this '
            r'form, ' + sci(cond44, 1) + r', the ratio of its largest to its smallest curvature, is the '
            r'price of learning the clays through a window (Proposition 2); gradient descent with a quasi-Newton '
            r'finish, a final phase that builds up second derivatives from successive gradients, reached the optimum '
            r'from all ' + str(n44) + r' random starts; but a step of policy improvement, which picks the best '
            r'action against the value of the rule in use, turns a belief rule (one linear in the filtered '
            r'estimate) into another only with the memory of the filter, and, once deployed, it leaves the class '
            r'of window rules (linear rules on this window) even from a belief rule; projected '
            r'policy iteration, which improves the rule and then fits a window rule to the result, diverges even '
            r'from the optimum (Proposition 3);',
            r'the three errors of a deep agent named in the last question above (approximation, estimation, '
            r'optimisation), the first two computed exactly and the third certified by Monte Carlo simulation, '
            r'with an interaction term, so that the total is not their sum; and an exact law for the share of the '
            r'hidden clay salt that the window of an imperfect rule retains: a chance departure from the optimal '
            r'rule that costs 1% of $J^{*}$ leaves ' + pc(r2_1, 0) + r' of it, agents that trained well kept more '
            r'than such departures of the same cost, and those that stalled kept less (Section <<s_deep>>);',
            r'open MATLAB/GNU Octave code that reproduces every number of the paper, the Monte Carlo results '
            r'exactly when run under GNU Octave 8.4 ' + cite('code') + r'.'):
        add(('b', t))
    add(('p', 'Section <<s_bed>> sets out the test aquifer, the operators and the learners. Sections <<s_ident>> to '
              '<<s_deep>> state and verify the results in turn: the identity (Section <<s_ident>>), the years '
              '(Section <<s_years>>), the value of the logs and of the monitoring network (Section <<s_cover>>), '
              'the critic (Section <<s_critic>>), the tail (Section <<s_tail>>), the memory of a rule '
              '(Section <<s_window>>), its landscape and closure (Section <<s_land>>) and the errors of deep agents '
              '(Section <<s_deep>>). Section <<s_disc>> discusses what the results mean for the management of '
              'coastal aquifers and for the training of agents, and Section <<s_concl>> concludes. Appendix A '
              'gives the proofs, and Appendix B the experiments and their scripts.'))

    # ------------------------------------------------------------------------------------------- 2 Test bed
    add(('h', '#. The test aquifer, the operators and the learners <<s_bed>>'))
    add(('h2', '#. A coastal aquifer with salt hidden in the clays'))
    add(('p', r'Time is counted in months, $t=0,1,2,\ldots$. The state of the aquifer is $z_t=(m_t,h_t,X_t,c_t)^{\top}$: '
              r'the anomaly of soil moisture, which drives recharge; the head at the coast; the advance of the toe '
              r'of the seawater wedge; and the salt stored in the clays. The decision is the pumping rate $q_t$. '
              r'All quantities are scaled anomalies without units, and the dynamics are linear and Gaussian,'))
    add(('eq', 'dyn', r'z_{t+1}=Az_t+Bq_t+w_t,\qquad y_t=Cz_t+v_t,'))
    add(('p', r'with independent $w_t\sim\mathcal{N}(0,\Sigma_w)$ and $v_t\sim\mathcal{N}(0,V)$. The records '
              r'$y_t$ are the coastal head and the chloride of a sentinel well, an observation well kept to warn of '
              r'intrusion, which sees the toe and half of the '
              r'clay salt. Written out for the test aquifer, with the head reading $y_{h,t}$ and the chloride reading '
              r'$y_{\mathrm{Cl},t}$, the model is'))
    add(('eq', 'mats', [r'm_{t+1}=0.7\,m_t+w_{m,t},\qquad h_{t+1}=0.3\,m_t+0.85\,h_t-0.3\,q_t+w_{h,t},',
                        r'X_{t+1}=-0.5\,h_t+0.9\,X_t+0.1\,c_t+w_{X,t},\qquad c_{t+1}=0.02\,X_t+0.995\,c_t+w_{c,t},',
                        r'y_{h,t}=h_t+v_{h,t},\qquad y_{\mathrm{Cl},t}=X_t+0.5\,c_t+v_{\mathrm{Cl},t},',
                        r'\Sigma_w=\mathrm{diag}(0.5^{2},0.1^{2},0.1^{2},0.02^{2}),\qquad V=\mathrm{diag}(0.05^{2},0.3^{2}).']))
    add(('p', r'The noises $w_{m,t},\ldots,w_{c,t}$ are the components of $w_t$, and $v_{h,t}$ and '
              r'$v_{\mathrm{Cl},t}$ those of $v_t$; the matrices $A$, $B$ and $C$ of Eq. [[dyn]] collect the '
              r'coefficients.'))
    add(('p', r'Soil moisture persists with the factor 0.7 and feeds the head; the head, '
              r'with 0.85, falls by 0.3 per unit of pumping; the toe, with 0.9, advances by 0.5 per unit fall of '
              r'the head and by 0.1 per unit of clay salt; and the clays take up 2% of the toe each month and keep '
              r'99.5% of their salt, a memory of 200 months. The exchange between the toe and the clays is a '
              r'positive feedback: the block of $A$ that couples them has the eigenvalue ' + f(b['rhoA'], 4) +
              r', so that without management the intrusion grows by ' + pc(b['rhoA'] - 1, 1) + r' a month. The cost of a month is'))
    add(('eq', 'cost', r'\mathcal{C}_t=(\ell^{\top}z_t)^{2}+Rq_t^{2},\qquad \ell=(0,0,1,0.5)^{\top},\quad R=0.5,'))
    add(('p', r'the square of the salinity in the capture zone of the supply wells plus the deficit of supply, '
              r'with $Q=\ell\ell^{\top}$. A rule $\pi$ chooses $q_t$ from the records only, that is from $y_0,'
              r'\ldots,y_t$, the past rates $q_0,\ldots,q_{t-1}$ and, if it is randomised, independent draws of '
              r'its own. Its cost is the long-run average'))
    add(('eq', 'Jpi', r'J(\pi)=\lim_{T\to\infty}\frac{1}{T}\sum_{t=0}^{T-1}\mathbb{E}\,\mathcal{C}_t ,'))
    add(('p', r'when the limit exists; for rules with bounded second moments, the identity of Theorem 1 holds '
              r'for the average over every horizon $T$, and hence for the upper and lower limits alike.'))
    add(('h2', '#. The optimal rule'))
    add(('p', r'By the separation principle ' + cite('wonham1968') + r', estimation and control can be designed '
              r'apart, and the optimal rule is linear in the filtered estimate of the state given the records, '
              r'$\hat z_{t|t}=\mathbb{E}[z_t\mid y_{0:t},q_{0:t-1}]$. This estimate comes from the steady Kalman '
              r'filter ' + cite('kalman1960') + r', which corrects a one-step forecast with each new reading:'))
    add(('eq', 'kf', r'\hat z_{t|t}=\hat z_{t|t-1}+M\,(y_t-C\hat z_{t|t-1}),\qquad \hat z_{t+1|t}=A\hat z_{t|t}+Bq_t,'))
    add(('p', r'with the prior covariance $S$ of the forecast error, the innovation covariance '
              r'$\Sigma_n=CSC^{\top}+V$ of the unforeseen part of the readings, the filtered '
              r'gain $M=SC^{\top}\Sigma_n^{-1}$ and the filtered covariance $\Sigma_f=(I-MC)S$. The control '
              r'Riccati equation $P=Q+A^{\top}PA-A^{\top}PB\,W^{-1}B^{\top}PA$, a quadratic matrix equation whose '
              r'solution measures the cost still to come, gives the weight $W=R+B^{\top}PB$ '
              r'and the gain $K=W^{-1}B^{\top}PA$; this equation and its counterpart for the filter are solved by '
              r'the doubling algorithm of '
              + cite_t('lin2006') + r'. The optimal rule and its cost are'))
    add(('eq', 'opt', r'q^{*}_t=-K\hat z_{t|t},\qquad J^{*}=\mathrm{tr}(Q\Sigma_f)+\mathrm{tr}(PM\Sigma_nM^{\top}).'))
    add(('p', r'For the test aquifer $J^{*}=' + f(Js, 5) + r'$, $W=' + f(b['W'], 4) + r'$ and $K=(' +
              ', '.join(f(k, 3) for k in b['K']) + r')$: the optimal rule pumps less when the estimated toe or '
              r'clay salt is high and more when the head is high. Under this rule the closed loop, the managed '
              r'aquifer, has the eigenvalues ' + f(b['cl_poles'][0], 3) + r', ' + f(b['cl_poles'][1], 3) + r' and a pair at '
              + f(b['cl_poles'][2], 3) + r', and the filter has those of $(I-MC)A$, of which the slowest is '
              + f(b['filt_poles'][0], 3) + r'. The eigenvalue ' + f(b['cl_poles'][0], 3) + r', a '
              r'relaxation time of ' + f(1 / (1 - b['cl_poles'][0]), 1) + r' months, comes from the '
              r'clays: management can hold the feedback in check but cannot speed up the release of the stored salt.'))
    add(('h2', '#. The operators and their logs'))
    add(('p', r'The utility keeps logs: the records $y_t$ and the rates $q_t$ of every month. The operators who '
              r'wrote them decided from the records alone. They ran a filter on their own model of the aquifer, '
              r'whose estimate $o_t$ plays the part of $\hat z_{t|t}$, and pumped'))
    add(('eq', 'ops', r'q_t=-K_{\mathrm{op}}\,o_t+e_t+d_t,\qquad K_{\mathrm{op}}=g\,K,'))
    add(('p', r'with a gain factor $g$ ($g=1$ for careful operators, $g<1$ for timid ones), an unplanned '
              r'variation $e_t\sim\mathcal{N}(0,\sigma_e^{2})$ (pumps switched for demand, breakdowns; '
              r'$\sigma_e=0.1$ unless stated) and, in some experiments, a planned perturbation $d_t=\varphi '
              r'd_{t-1}+\eta_t$ with stationary standard deviation $\sigma_d$, a dither that the '
              r'operators add on purpose. When their own model equals the truth, careful operators lose ' + pc(op1, 2) + r' of '
              r'$J^{*}$, operators with $g=0.8$ lose ' + pc(op08, 1) + r' and timid operators with $g=0.4$ lose '
              + pc(op04, 0) + r' (Section <<s_ident>>). Every learner works from the logs of $N$ months.'))
    add(('h2', '#. Learners'))
    add(('p', r'Four kinds of learners are studied, all of them using the records only; the critics return a value, '
              r'the others a rule. A '
              r'likelihood learner fits a class of physical models to the logs by maximum likelihood, treating the '
              r'pumping as a known forcing, and deploys the optimal rule of the fitted model. The class "phys4" '
              r'leaves free the four coefficients that are hardest to pin down in practice: the effect of pumping '
              r'on the head ($\beta_q=0.3$), of the head on the toe ($a_{Xh}=0.5$), the persistence of the toe '
              r'($a_{XX}=0.9$) and the push of the clay salt on the toe ($a_{Xc}=0.1$); "phys8" adds '
              r'the persistence of the head (0.85), the effect of soil moisture on the head (0.3), the uptake of '
              r'salt by the clays (0.02) and their retention (0.995). Model-free critics, which use no model of the '
              r'aquifer, value a rule from the logs: the mean of the logged '
              r'cost, temporal-difference (TD) learning and least-squares TD (LSTD) with linear features ' +
              cite('bradtke1996', 'boyan2002') + r', and a quantile critic of the tail ' + cite('dabney2018') +
              r'. Policy-gradient learners search over linear rules on a window of past rates and readings. Deep '
              r'agents are neural networks that read such a window and are trained by back-propagation through '
              r'time ' + cite('werbos1990') + r', that is by passing the gradient of the cost back over the '
              r'months of a simulated aquifer: the true one or one calibrated on the logs.'))
    return B
