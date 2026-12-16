"""PR-GO-OED article, part A: front matter, introduction, setting and theory (Sections 1 to 3)."""
from prgo_common import cite, cite_t, cite_in

TITLE = ('Where to drill when the prior is disputed: goal-oriented monitoring design that is robust to the choice '
         'of prior, with application to the Fushë-Kuqe aquifer, Albania')
KEYWORDS = ('Keywords: optimal experimental design; monitoring network; prior uncertainty; minimax estimation; '
            'seawater intrusion; Fushë-Kuqe aquifer')


def part(R, s):
    B = []
    add = B.append
    add(('title', TITLE))
    add(('authors', 'Dulian Zeqiraj'))
    add(('affil', 'Department of Energy Resources, Faculty of Geology and Mining, Polytechnic University of Tirana, '
                  'Tirana, Albania'))
    add(('authors', 'E-mail: dulian.zeqiraj@fgjm.edu.al'))

    add(('h', 'Highlights'))
    for t in s['highlights']:
        add(('b', t))
    add(('h', 'Abstract'))
    add(('p', s['abstract']))
    add(('kw', KEYWORDS))

    # ------------------------------------------------------------------------------------------- 1 Introduction
    add(('h', '#. Introduction <<intro>>'))
    add(('p', 'Where the next observation wells of a coastal aquifer should be drilled is decided with a model and '
              'with a prior. The model turns a candidate network into the uncertainty that would remain in a '
              'prediction, such as the area that seawater will occupy ' + cite('werner2013') + ', and the '
              'prior says how well the conductivity field is known before the wells exist. The worth of data has '
              'been computed in this way since the decision analyses of ' + cite_t('freeze1990') + ' and '
              + cite_t('james1994') + ', for parameters and for predictions '
              + cite('tiedeman2003', 'feyen2005', 'herrera2005', 'leube2012') + ', and for seawater intrusion in '
              'particular ' + cite('dausman2010', 'sreekanth2014') + '. Goal-oriented design ranks the candidates '
              'by what they tell about one prediction and not about the whole field '
              + cite('attia2018', 'wu2023') + ', and ' + cite_t('zeqiraj2026') + ' applied it to variable-density '
              'intrusion and to the Fushë-Kuqe aquifer in Albania.'))
    add(('p', 'The prior is the weak part of this chain. The mean, the variance, the correlation length and the '
              'relation between facies of a log-conductivity field are estimated from a few tens of wells, or '
              'chosen by convention, and hydrogeologists who work on one site choose them differently '
              + cite('kitanidis1986', 'demarsily2005', 'carrera2005', 'refsgaard2012', 'linde2015', 'enemark2019')
              + '. In the Fushë-Kuqe study the correlation between the facies was estimated at 0.81 with a '
              'jackknife interval from 0.50 to 1.00, and the design changes inside that interval '
              + cite('zeqiraj2026') + '. A design that is optimal for one prior carries two risks when another '
              'prior is nearer the truth: the wells may be in the wrong places, and the uncertainty that is '
              'reported with them may be too small. The second risk remains when the wells are well placed.'))
    add(('p', 'Three lines of work bear on the problem. The first averages over the prior. '
              + cite_t('diggle2006') + ' and ' + cite_t('nowak2010') + ' design sampling campaigns when the '
              'geostatistical model is itself uncertain by averaging over its parameters; the same idea underlies '
              'designs that weigh several conceptual models or try to tell them apart '
              + cite('rojas2008', 'neuman2012', 'nowak2012', 'kikuchi2015', 'pham2016') + '. Averaging needs '
              'weights for the priors, and those weights are a prior again. The second line asks for the worst '
              'case. Robust Bayesian analysis studies a conclusion over a class of priors '
              + cite('berger1985', 'berger1994') + ', and ' + cite_t('dasgupta1991') + ' designed regression '
              'experiments that stay good over such a class. For inverse problems governed by differential '
              'equations, ' + cite_t('attia2025') + ' and ' + cite_t('chowdhary2026') + ' choose sensors for the '
              'worst value of the parameters of the noise or prior covariance, and ' + cite_t('go2022')
              + ' bound the information gain over a set of priors; in groundwater, ' + cite_t('sun2007b')
              + ' designed pumping tests for the worst structure of the parameters. The reviews of '
              + cite_t('chaloner1995') + ', ' + cite_t('alexanderian2021') + ', ' + cite_t('huan2024') + ' and '
              + cite_t('rainforth2024') + ' place these works. The third line is the theory of estimates that are '
              'minimax when second moments are uncertain: the minimax linear estimate is the Bayes estimate of a '
              'least-favourable member of the class ' + cite('lauter1975', 'verdu1984', 'gaffke1989', 'eldar2004')
              + ', a result that ' + cite_t('spock2010') + ' brought to kriging with an uncertain covariance '
              'function. The error variance of a prediction whose estimate was built with another covariance than '
              'the true one is known in groundwater from ' + cite_t('moore2005') + ', and '
              + cite_t('etzioni1993') + ' studied designs when the designer and the analyst hold different priors.'))
    add(('p', 'The recent literature on priors points the same way. Priors that penalise complexity give the '
              'correlation length and the variance of a random field a readable scale '
              + cite('simpson2017', 'fuglstad2019') + ', catalytic priors draw a complex model towards a simple '
              'one with one weight ' + cite('huang2020') + ', and diagnostics measure how far a conclusion moves '
              'when the prior is rescaled or conflicts with the data ' + cite('evans2006', 'kallioinen2024')
              + '. ' + cite_t('gong2021') + ' show that updating a set of priors has no single rule, and '
              + cite_t('andrews2021') + ' argue that a result reported to an audience with different priors should '
              'be judged by its worst case. None of these works takes the step into the design of the '
              'experiment for a prediction.'))
    add(('p', 'This paper takes that step for the design of a monitoring network. It asks where to measure, and '
              'how to weigh what is measured, so that the error of one prediction is as small as possible under '
              'the least favourable prior of a class that the analyst writes down. The contributions are these.'))
    add(('b', 'The criterion is the mean-square error that the estimate of the goal has under each prior of the '
              'class, not the variance that one prior reports for itself. It depends on a prior only through the '
              'second moments of the candidate observations and of the goal, so the theory holds for a '
              'non-linear model and for any law of the parameters, as long as the estimate is affine in the data '
              '(Section <<setting>>). In the linear case the difference between true and reported variance is a '
              'quadratic form of one vector, the weight that the estimate leaves to the prior.'))
    add(('b', 'For a fixed network the known saddle point of minimax linear estimation gives the '
              'least-favourable prior, the robust estimate and a bracket of the robust risk at every step of the '
              'computation (Theorem 1). For priors of the form $\\mathbf{D}+\\rho\\mathbf{C}$, the facies family '
              'of the site, the robust estimate is either immune to $\\rho$ or the worst $\\rho$ is an end of '
              'its interval (Corollary 1).'))
    add(('b', 'For the choice of the network, one ordinary design solve with an envelope of the class bounds the '
              'robust optimum from above, and a relaxation that is convex in the design and concave in the prior '
              'bounds it from below, with a certificate that does not depend on how well the relaxation was '
              'solved (Theorems 2 and 3). To our knowledge this pair of bounds is new for a robust design.'))
    add(('b', 'When the class grows wide, the robust design tends to the network whose sensitivities best '
              'approximate the sensitivity of the goal, and the risk grows in proportion to what the network '
              'cannot see (Theorem 4). A ball of Kullback–Leibler radius $\\delta$ around nominal weights of the '
              'priors joins the averaged design ($\\delta=0$) to the minimax design (Theorem 5). The expected '
              'information gain, the usual criterion, guards against the wrong end of a class of priors '
              '(Proposition 2).'))
    add(('b', 'MATLAB code verifies every statement on random problems and applies the method to the published '
              'model of the Fushë-Kuqe aquifer, where the class holds what the published record leaves open: the '
              'correlation between facies, the correlation length and the way the mean conductivity is mapped '
              '(Section <<field>>).'))
    add(('p', 'Section <<setting>> states the problem, Section <<theory>> the results, Section <<comp>> the '
              'computation, Section <<synth>> the synthetic verification and Section <<field>> the field study. '
              'The proofs are in Appendix A.'))

    # ------------------------------------------------------------------------------------------- 2 Setting
    add(('h', '#. Setting <<setting>>'))
    add(('h2', '#.#. Model, data, goal and design'))
    add(('p', 'Let $\\boldsymbol{\\theta}\\in\\mathbb{R}^{n}$ hold the unknowns of a groundwater model, here '
              'multipliers of the logarithm of the conductivity in $n$ zones, and let $P$ denote a prior, a '
              'probability law of $\\boldsymbol{\\theta}$. There are $m$ candidate observations. Observation $i$, '
              'if it is made, returns'))
    add(('eq', 'data', r'y_i=f_i(\boldsymbol{\theta})+\varepsilon_i,\qquad i=1,\dots,m,'))
    add(('p', 'where $f_i$ is the model response, the head at candidate well $i$, and the errors '
              '$\\varepsilon_i$ have mean zero and variance $\\sigma_i^{2}$ and are independent of each other and '
              'of $\\boldsymbol{\\theta}$. The goal is one scalar prediction '
              '$q=\\varphi(\\boldsymbol{\\theta})$, in the field study the area of the aquifer in which the head '
              'is too low to hold the sea back. A design $S$ is a set of $k$ of the $m$ candidates. '
              'Neither $f_i$ nor $\\varphi$ need be linear.'))
    add(('h2', '#.#. Affine estimates and what they need from a prior'))
    add(('p', 'Fix a reference point $(\\bar{\\mathbf{y}},\\bar{q})$, for instance the means of the responses and '
              'of the goal under a nominal prior, and write '
              '$\\boldsymbol{\\eta}=\\mathbf{f}(\\boldsymbol{\\theta})-\\bar{\\mathbf{y}}$ and '
              '$\\zeta=\\varphi(\\boldsymbol{\\theta})-\\bar{q}$ for the departures from it. The estimates '
              'considered are affine in the data of the design,'))
    add(('eq', 'est', r'\hat{q}=\bar{q}+\mathbf{a}^{\top}\big(\mathbf{y}_S-\bar{\mathbf{y}}_S\big),\qquad '
                      r'\mathbf{a}\in\mathbb{R}^{k}.'))
    add(('p', 'This family holds the posterior mean of a linear Gaussian model, the kriging and cokriging '
              'predictors, the update of the ensemble Kalman filter ' + cite('evensen1994') + ' and the Bayes '
              'linear estimate ' + cite('goldstein2007') + '. A prior enters the error of such an estimate only '
              'through three second moments about the reference,'))
    add(('eq', 'moments', r'\mathbf{A}_P=\mathrm{E}_P\big[\boldsymbol{\eta}\boldsymbol{\eta}^{\top}\big],\qquad '
                          r'\mathbf{b}_P=\mathrm{E}_P\big[\boldsymbol{\eta}\,\zeta\big],\qquad '
                          r's_P=\mathrm{E}_P\big[\zeta^{2}\big],'))
    add(('p', 'because the mean-square error of [[est]] under $P$, the risk, is'))
    add(('eq', 'risk', r'r(\mathbf{a},S;P)=\mathrm{E}_P\big(\hat{q}-q\big)^{2}=\mathbf{a}^{\top}\mathbf{N}_S\mathbf{a}'
                       r'+s_P-2\,\mathbf{a}^{\top}\mathbf{b}_{P,S}+\mathbf{a}^{\top}\mathbf{A}_{P,S}\,\mathbf{a},'))
    add(('p', 'with $\\mathbf{N}_S$ the diagonal matrix of the noise variances of the design, '
              '$\\mathbf{b}_{P,S}$ the entries of $\\mathbf{b}_P$ in $S$ and $\\mathbf{A}_{P,S}$ the block of '
              '$\\mathbf{A}_P$ in $S$. The risk [[risk]] is exact for any model and any law $P$ with finite second '
              'moments; no linearisation and no Gaussian assumption enters. It is minimised by'))
    add(('eq', 'bayes', r'\mathbf{a}_P(S)=\big(\mathbf{A}_{P,S}+\mathbf{N}_S\big)^{-1}\mathbf{b}_{P,S},\qquad '
                        r'v(S;P)=s_P-\mathbf{b}_{P,S}^{\top}\big(\mathbf{A}_{P,S}+\mathbf{N}_S\big)^{-1}'
                        r'\mathbf{b}_{P,S},'))
    add(('p', 'the Bayes linear weights and the Bayes risk of the design under $P$. An analyst who holds the prior '
              '$P$ uses $\\mathbf{a}_P(S)$ and reports the variance $v(S;P)$. When the reference is not the mean '
              'under $P$, the moments [[moments]] include the squared bias. A free offset of the estimate is a '
              'further candidate that is the constant 1 without noise and belongs to every design; the formulas '
              'do not change.'))
    add(('h2', '#.#. The linear case and the weight left to the prior'))
    add(('p', 'When the model is linear about the reference, '
              '$\\boldsymbol{\\eta}=\\mathbf{G}\\boldsymbol{\\theta}$ and $\\zeta=\\mathbf{h}\\boldsymbol{\\theta}$ '
              'with the sensitivities $\\mathbf{G}$ ($m\\times n$) and $\\mathbf{h}$ ($1\\times n$), the moments '
              'are $\\mathbf{A}_P=\\mathbf{G}\\mathbf{M}_P\\mathbf{G}^{\\top}$, '
              '$\\mathbf{b}_P=\\mathbf{G}\\mathbf{M}_P\\mathbf{h}^{\\top}$ and '
              '$s_P=\\mathbf{h}\\mathbf{M}_P\\mathbf{h}^{\\top}$, where '
              '$\\mathbf{M}_P=\\boldsymbol{\\Gamma}_P+\\boldsymbol{\\mu}_P\\boldsymbol{\\mu}_P^{\\top}$ is the '
              'second moment of $\\boldsymbol{\\theta}$, its covariance plus the square of its mean. The risk '
              'becomes'))
    add(('eq', 'risklin', r'r(\mathbf{a},S;P)=\mathbf{a}^{\top}\mathbf{N}_S\mathbf{a}+\mathbf{c}^{\top}\mathbf{M}_P'
                          r'\,\mathbf{c},\qquad \mathbf{c}=\mathbf{h}^{\top}-\mathbf{G}_S^{\top}\mathbf{a}.'))
    add(('p', 'The vector $\\mathbf{c}$ is the part of the goal that the weighted observations do not reproduce. '
              'The estimate leaves it to the prior: the error is $\\mathbf{a}^{\\top}\\boldsymbol{\\varepsilon}_S'
              '-\\mathbf{c}^{\\top}\\boldsymbol{\\theta}$, a noise term that no prior touches and a term that '
              'only the prior controls. We call $\\mathbf{c}$ the weight left to the prior.'))
    add(('h2', '#.#. A class of priors and two design problems'))
    add(('p', 'The analyst writes down $K$ priors $P_1,\\dots,P_K$ that cannot be ruled out, one of them the '
              'nominal prior $P_0$ of the study. A mixture $P_\\lambda=\\sum_k\\lambda_kP_k$, with weights '
              '$\\lambda$ in the simplex $\\Delta_K$, is the prior of an analyst who gives the members the '
              'probabilities $\\lambda_k$. The moments [[moments]] of a mixture are the mixtures of the moments, '
              'so the risk [[risk]] is affine in $\\lambda$. The nominal design problem and the robust design '
              'problem are'))
    add(('eq', 'problems', r'\min_{|S|=k}v(S;P_0)\qquad\text{and}\qquad V^{*}=\min_{|S|=k}R^{*}(S),\quad '
                           r'R^{*}(S)=\min_{\mathbf{a}}\,\max_{1\le j\le K}\,r(\mathbf{a},S;P_j).'))
    add(('p', 'The robust risk $R^{*}(S)$ is the smallest mean-square error that an affine estimate can guarantee '
              'with the design $S$ whichever member of the class holds. The robust problem chooses the estimate '
              'together with the wells; the nominal problem takes the estimate from the nominal prior.'))

    # ------------------------------------------------------------------------------------------- 3 Theory
    add(('h', '#. Theory <<theory>>'))
    add(('h2', '#.#. The risk under another prior'))
    add(('stmt', 'Proposition 1 (the risk under another prior).',
         'Let $\\mathbf{a}_0=\\mathbf{a}_{P_0}(S)$ be the weights of an analyst who holds the prior $P_0$. '
         '(a) Under a prior $P$ the risk of that estimate is'))
    add(('eq', 'wrong', r'r(\mathbf{a}_0,S;P)=v(S;P_0)+(s_P-s_{P_0})-2\,\mathbf{a}_0^{\top}(\mathbf{b}_{P,S}'
                        r'-\mathbf{b}_{P_0,S})+\mathbf{a}_0^{\top}(\mathbf{A}_{P,S}-\mathbf{A}_{P_0,S})\,\mathbf{a}_0,'))
    add(('stmt', '', 'which in the linear case is $v(S;P_0)+\\mathbf{c}_0^{\\top}(\\mathbf{M}_P-\\mathbf{M}_{P_0})'
                     '\\mathbf{c}_0$ with the weight $\\mathbf{c}_0$ that the estimate leaves to the prior. '
                     '(b) For any weights $\\mathbf{a}$, '
                     '$r(\\mathbf{a},S;P)=v(S;P)+(\\mathbf{a}-\\mathbf{a}_P)^{\\top}(\\mathbf{A}_{P,S}+\\mathbf{N}_S)'
                     '(\\mathbf{a}-\\mathbf{a}_P)$. (c) The Bayes risk $\\lambda\\mapsto v(S;P_\\lambda)$ is concave '
                     'on the simplex, its derivative in the direction of the member $j$ is '
                     '$r(\\mathbf{a}_{P_\\lambda},S;P_j)-v(S;P_\\lambda)$, and the risk of the estimate built for '
                     '$P_{\\lambda_0}$ is, as a function of $\\lambda$, the tangent plane of the Bayes risk at '
                     '$\\lambda_0$.'))
    add(('p', 'Part (a) says how far the reported variance can be from the truth. In the linear case the '
              'reported variance is honest for every prior of the class exactly when '
              '$\\mathbf{c}_0^{\\top}(\\mathbf{M}_P-\\mathbf{M}_{P_0})\\mathbf{c}_0\\le0$ for all members: a '
              'design is safe when what it leaves to the prior lies in directions on which the priors agree. '
              'The identity is that of the predictive error variance of ' + cite_t('moore2005') + ', read with '
              'the prior as the uncertain element. Part (c) gives the geometry of the whole paper (Fig. '
              '{{concept}}a): the Bayes risk is a concave function of the prior, the estimate of an analyst who '
              'bets on one prior has the risk of a tangent, which lies above the curve everywhere else, and the '
              'best guarantee is the top of the curve.'))
    add(('h2', '#.#. The least-favourable prior of a network'))
    add(('stmt', 'Theorem 1 (least-favourable prior and robust estimate).',
         'Let the matrices $\\mathbf{A}_{P_j,S}+\\mathbf{N}_S$ be positive definite. For every design $S$,'))
    add(('eq', 'saddle', r'R^{*}(S)=\min_{\mathbf{a}}\,\max_{j}\,r(\mathbf{a},S;P_j)=\max_{\lambda\in\Delta_K}'
                         r'v(S;P_\lambda).'))
    add(('stmt', '', 'There are weights $\\lambda^{*}$ and a unique estimate $\\mathbf{a}^{*}$ such that '
                     '$\\mathbf{a}^{*}=\\mathbf{a}_{P_{\\lambda^{*}}}(S)$ is the Bayes linear estimate of the '
                     'least-favourable prior $P_{\\lambda^{*}}$, and '
                     '$r(\\mathbf{a}^{*},S;P_j)\\le R^{*}(S)$ for all $j$, with equality for every $j$ with '
                     '$\\lambda_j^{*}>0$. The guarantee '
                     '$\\mathrm{E}(\\hat{q}-q)^{2}\\le R^{*}(S)$ holds for every mixture of the class and for '
                     'every law of $\\boldsymbol{\\theta}$ whose moments [[moments]] are a convex combination of '
                     'those of the members. For any weights $\\lambda$ and any estimate $\\mathbf{a}$,'))
    add(('eq', 'bracket', r'v(S;P_\lambda)\;\le\;R^{*}(S)\;\le\;\max_{j}\,r(\mathbf{a},S;P_j).'))
    add(('p', 'The theorem is the saddle point of minimax linear estimation '
              + cite('lauter1975', 'verdu1984', 'gaffke1989', 'spock2010') + ' written for one goal and for the '
              'moments [[moments]], which is what lets it cover a non-linear model. Three consequences matter '
              'for design. The least-favourable prior is in general a proper mixture and not the prior of any '
              'one expert. The robust estimate equalises the risk over the members that carry weight, so the '
              'members without weight mark the disputes that do not matter for this goal and this network. And '
              'the bracket [[bracket]] turns any pair $(\\lambda,\\mathbf{a})$ into a certificate: with '
              '$\\mathbf{a}=\\mathbf{a}_{P_\\lambda}(S)$ its two sides meet at the solution.'))
    add(('stmt', 'Corollary 1 (facies family).',
         'In the linear case let the class be the family '
         '$\\mathbf{M}(\\rho)=\\mathbf{D}+\\rho\\,\\mathbf{C}$, $\\rho_1\\le\\rho\\le\\rho_2$, and let '
         '$\\mathbf{c}^{*}$ be the weight that the robust estimate leaves to the prior. Then exactly one of three '
         'cases holds: $\\mathbf{c}^{*\\top}\\mathbf{C}\\mathbf{c}^{*}=0$, and the risk of the robust estimate is '
         'the same for every $\\rho$; or the least-favourable prior is $\\mathbf{M}(\\rho_1)$ and '
         '$\\mathbf{c}^{*\\top}\\mathbf{C}\\mathbf{c}^{*}<0$; or it is $\\mathbf{M}(\\rho_2)$ and '
         '$\\mathbf{c}^{*\\top}\\mathbf{C}\\mathbf{c}^{*}>0$. If $\\mathbf{C}$ couples only different facies and '
         'the sensitivities of the chosen sensors and of the goal are confined to one facies, the first case '
         'holds for every estimate.'))
    add(('p', 'The family $\\mathbf{D}+\\rho\\mathbf{C}$ is the facies prior of ' + cite_t('zeqiraj2026')
              + ', where $\\rho$ is the correlation between facies and $\\rho=1$ pools them. That study asks on '
              'which side of a threshold $\\rho_c$ the site lies; the corollary removes the question: over an '
              'interval of $\\rho$ the robust estimate is either indifferent to it or prepared for its worst '
              'end.'))
    add(('h2', '#.#. Bounds for the design from ordinary solves'))
    add(('p', 'Collect the moments of a prior in the matrix '
              '$\\mathbf{J}_P=\\begin{pmatrix}\\mathbf{A}_P&\\mathbf{b}_P\\\\ \\mathbf{b}_P^{\\top}&s_P'
              '\\end{pmatrix}$, positive semidefinite of order $m+1$; the risk [[risk]] is '
              '$\\mathbf{a}^{\\top}\\mathbf{N}_S\\mathbf{a}+\\mathbf{u}^{\\top}\\mathbf{J}_P\\mathbf{u}$ with '
              '$\\mathbf{u}$ equal to $\\mathbf{a}$ on $S$, zero on the other candidates and $-1$ in the last '
              'place. An envelope of the class is a positive semidefinite matrix $\\bar{\\mathbf{J}}$ with '
              '$\\bar{\\mathbf{J}}-\\mathbf{J}_{P_j}$ positive semidefinite for all $j$; in the linear case '
              '$\\bar{\\mathbf{J}}$ comes from a matrix $\\bar{\\mathbf{M}}$ that dominates every '
              '$\\mathbf{M}_{P_j}$, for instance the nominal covariance inflated until it covers the class.'))
    add(('stmt', 'Theorem 2 (bounds from ordinary design solves).',
         'Let $\\bar{\\mathbf{J}}$ be an envelope of the class and $S_{\\mathrm{env}}$ a design that minimises the '
         'ordinary Bayes risk $v(S;\\bar{\\mathbf{J}})$. Then'))
    add(('eq', 'sandwich', r'\max_{j}\,\min_{S}v(S;P_j)\;\le\;\min_{S}\,\max_{j}v(S;P_j)\;\le\;V^{*}\;\le\;'
                           r'R^{*}(S_{\mathrm{env}})\;\le\;v(S_{\mathrm{env}};\bar{\mathbf{J}}).'))
    add(('p', 'The right half says that one ordinary design solve, for the envelope, yields a network with a '
              'guaranteed risk; the left half says that the best single-prior optimum bounds what any robust '
              'design can reach. The gap between the two ends is the price of not knowing the prior, and its '
              'size is computed, not assumed. The second term is the worst case of an analysis in which every '
              'prior is judged by its own estimate; it never exceeds $V^{*}$ because the robust design must '
              'commit to one estimate before the prior is known.'))
    add(('h2', '#.#. A certified lower bound from a relaxation'))
    add(('p', 'Choosing $k$ of $m$ candidates is a combinatorial problem; for one goal and one prior it is the '
              'selection of the best subset of regressors ' + cite('bertsimas2016') + '. Replace the choice by '
              'weights $\\mathbf{s}$ in the set '
              '$\\mathcal{C}_k=\\{\\mathbf{s}:0\\le s_i\\le1,\\ \\sum_is_i=k\\}$ and let a weight divide the '
              'noise variance of its candidate:'))
    add(('eq', 'relaxed', r'v(\mathbf{s};\mathbf{J})=\min_{\mathbf{a}}\Big\{\sum_{i:\,s_i>0}\frac{\sigma_i^{2}a_i^{2}}'
                          r'{s_i}+\mathbf{u}^{\top}\mathbf{J}\,\mathbf{u}\Big\},\qquad a_i=0\ \text{where}\ s_i=0.'))
    add(('stmt', 'Theorem 3 (relaxation and certificate).',
         '(a) At the indicator of a design, $v(\\mathbf{1}_S;\\mathbf{J})=v(S;\\mathbf{J})$. (b) The function '
         '$v(\\mathbf{s};\\mathbf{J})$ is convex in $\\mathbf{s}$ and concave and non-decreasing in '
         '$\\mathbf{J}$. (c) With $\\mathbf{J}_\\lambda=\\sum_j\\lambda_j\\mathbf{J}_{P_j}$, the relaxed game has '
         'a value,'))
    add(('eq', 'relgame', r'V_{\mathrm{rel}}=\min_{\mathbf{s}\in\mathcal{C}_k}\,\max_{\lambda\in\Delta_K}'
                          r'v(\mathbf{s};\mathbf{J}_\lambda)=\max_{\lambda\in\Delta_K}\,\min_{\mathbf{s}\in'
                          r'\mathcal{C}_k}v(\mathbf{s};\mathbf{J}_\lambda)\;\le\;V^{*}.'))
    add(('stmt', '', '(d) For any $\\lambda\\in\\Delta_K$ and any $\\mathbf{s}\\in\\mathcal{C}_k$ at which '
                     '$v(\\cdot;\\mathbf{J}_\\lambda)$ has the gradient $\\mathbf{g}$,'))
    add(('eq', 'cert', r'v(\mathbf{s};\mathbf{J}_\lambda)-\Big(\mathbf{g}^{\top}\mathbf{s}-\min_{\mathbf{s}^{\prime}'
                       r'\in\mathcal{C}_k}\mathbf{g}^{\top}\mathbf{s}^{\prime}\Big)\;\le\;V_{\mathrm{rel}}\;\le\;'
                       r'V^{*}\;\le\;R^{*}(S)\quad\text{for every design }S\text{ of }k\text{ sensors}.'))
    add(('p', 'The relaxation [[relaxed]] is the perspective relaxation of the subset problem '
              + cite('frangioni2006', 'gunluk2010') + ' and, for a positive definite prior of a linear model, '
              'the familiar relaxation of sensor selection in which weights multiply the information of the '
              'sensors ' + cite('joshi2009') + '. What the theorem adds is the second player. Because the '
              'relaxed risk is convex in the design and concave in the prior, the least-favourable prior and '
              'the relaxed design are found together, and by [[cert]] every pair $(\\lambda,\\mathbf{s})$, however '
              'rough, gives a number that no network of $k$ wells can beat. Together with the risk of any '
              'network found by search, it brackets the optimum.'))
    add(('h2', '#.#. Wide priors: what the network cannot see'))
    add(('stmt', 'Theorem 4 (wide priors).',
         'In the linear case let $\\mathbf{M}_0$ be positive definite, $\\mathbf{N}_S$ positive definite and '
         '$d_S^{2}=\\min_{\\mathbf{a}}\\mathbf{c}^{\\top}\\mathbf{M}_0\\mathbf{c}$ the squared distance, in the '
         'norm of $\\mathbf{M}_0$, from the sensitivity of the goal to the span of the sensitivities of the '
         'design. (a) For every $\\gamma>0$ there is a constant $\\kappa_S$ with '
         '$\\gamma\\,d_S^{2}\\le v(S;\\gamma\\mathbf{M}_0)\\le\\gamma\\,d_S^{2}+\\kappa_S$. (b) If $d_S=0$, then '
         '$v(S;\\gamma\\mathbf{M}_0)$ increases with $\\gamma$ to '
         '$v_{\\mathrm{u}}(S)=\\min\\{\\mathbf{a}^{\\top}\\mathbf{N}_S\\mathbf{a}:\\mathbf{G}_S^{\\top}\\mathbf{a}'
         '=\\mathbf{h}^{\\top}\\}$, the variance of the best linear unbiased estimate, which no prior enters. '
         '(c) If the class contains $\\gamma\\mathbf{M}_0$ for some $\\gamma$, then '
         '$V^{*}\\ge\\gamma\\min_Sd_S^{2}$.'))
    add(('p', 'The ratio $u_S=d_S^{2}/(\\mathbf{h}\\mathbf{M}_0\\mathbf{h}^{\\top})$ is the share of the prior '
              'variance of the goal that the network cannot see whatever the weights. A network with $u_S>0$ '
              'has no estimate that is free of the prior, and its guaranteed risk grows in proportion to the '
              'width of the class. As the analyst trusts the prior less, the robust design therefore moves '
              'from the network that the nominal prior prefers to the network that best approximates the goal, '
              'which is a problem of optimal recovery ' + cite('micchelli1977', 'donoho1994') + ' and, in the '
              'limit, of the classical design for one linear combination of the parameters '
              + cite('elfving1952', 'chaloner1984') + '. The number of wells at which $u_S$ can reach zero is '
              'a property of the model and of the goal, not of any prior.'))
    add(('h2', '#.#. A dial between averaging and the worst case'))
    add(('p', 'Suppose the analyst has nominal weights $\\pi$ for the members of the class, a prior over '
              'priors, and distrusts them up to a Kullback–Leibler radius $\\delta$: the weights may be any '
              '$\\mathbf{p}$ with $\\mathrm{KL}(\\mathbf{p}\\Vert\\pi)=\\sum_jp_j\\ln(p_j/\\pi_j)\\le\\delta$. '
              'The robust risk of a design is then '
              '$R_\\delta(S)=\\max\\{v(S;P_{\\mathbf{p}}):\\mathrm{KL}(\\mathbf{p}\\Vert\\pi)\\le\\delta\\}$.'))
    add(('stmt', 'Theorem 5 (the dial).',
         '(a) $R_0(S)=v(S;P_\\pi)$: for affine estimates the model-averaged design problem is the ordinary '
         'design problem of the averaged moments. (b) $R_\\delta(S)$ is non-decreasing and concave in $\\delta$ '
         'and equals $R^{*}(S)$ for $\\delta\\ge\\mathrm{KL}(\\lambda^{*}\\Vert\\pi)$, with $\\lambda^{*}$ a '
         'least-favourable mixture of Theorem 1. (c) It has the dual form'))
    add(('eq', 'dual', r'R_\delta(S)=\min_{\mathbf{a},\,t>0}\Big\{t\,\ln\sum_{j}\pi_j\exp\!\Big(\frac{r(\mathbf{a},S;'
                       r'P_j)}{t}\Big)+t\,\delta\Big\},'))
    add(('stmt', '', 'which is convex in $(\\mathbf{a},t)$, and when the minimum is attained at $t^{*}>0$ the '
                     'least-favourable weights are '
                     '$p_j^{*}\\propto\\pi_j\\exp\\{r(\\mathbf{a}^{*},S;P_j)/t^{*}\\}$.'))
    add(('p', 'Part (a) places the averaged designs of ' + cite_t('nowak2010') + ' at one end of the dial, and '
              'Theorem 1 is the other end. In between, the weights are tilted towards the priors under which '
              'the estimate errs most. The dual is the standard one of a Kullback–Leibler ball '
              + cite('hansen2001', 'bental2013', 'rahimian2022') + '; ' + cite_t('go2022') + ' place such a ball '
              'around the prior of the parameters to bound the information gain. Here the ball lies around the '
              'weights of whole priors and the criterion is the risk of the goal, so that the radius $\\delta$ '
              'has one meaning: how far the analyst lets the odds between the priors move.'))
    add(('h2', '#.#. Why the risk and not the information gain'))
    add(('stmt', 'Proposition 2 (information gain across priors).',
         'In the linear Gaussian case the expected information gain of a design about the goal is '
         '$I(S;P)=\\tfrac12\\ln\\{s_P/v(S;P)\\}$. For the priors $\\gamma\\mathbf{M}_0$, $\\gamma>0$, both '
         '$I(S;\\gamma\\mathbf{M}_0)$ and $v(S;\\gamma\\mathbf{M}_0)$ increase with $\\gamma$, and '
         '$I(S;\\gamma\\mathbf{M}_0)\\to0$ for every design as $\\gamma\\to0$. A design that maximises the '
         'smallest information gain over a class is therefore governed by the tightest prior of the class, '
         'and a design that minimises the largest risk by the widest.'))
    add(('p', 'For one prior the two criteria rank designs alike, since $s_P$ does not depend on the design. '
              'Across priors they do not: the information gain is small where there is little to learn, which '
              'is where the prediction is already safe. Robust designs against an uncertain noise level can '
              'use the information gain, because more noise is worse on both counts ' + cite('attia2025',
                                                                                           'chowdhary2026')
              + '. Against an uncertain prior the adversary of the information gain is the confident prior, and '
              'the decision maker needs protection from the opposite one.'))
    return B
