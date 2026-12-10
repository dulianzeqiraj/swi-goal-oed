"""MIRAGE-GO article, part E: discussion, conclusions, declarations, Appendix A (proof of Theorem 1(iii)) and the
references. The field module, when present, adds a paragraph to the discussion and to the conclusions and
replaces the data statement."""
import os

from mirage_common import cite, cite_t, f, pc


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
    D8 = R['deceive']['D8']['cands']
    k = {n_: i for i, n_ in enumerate(D8['name'])}

    # ------------------------------------------------------------------------------------------- Discussion
    add(('h', '#. Discussion <<disc>>'))
    add(('h2', '#.#. What the statements add'))
    add(('p', r'The memory of a clay layer is classically written as a convolution: the leaky-aquifer theory of ' +
              cite_t('hantush1960') + r' and the integrodifferential equations of ' + cite_t('herrera1973') +
              r' give the leakage as an integral over the past heads, and the multi-rate models of solute '
              r'transport ' + cite('haggerty1995', 'carrera1998') + r' replace such a kernel by a set of first-order '
              r'exchanges. Proposition 1 makes the second picture exact for the diffusing clay: the rates and '
              r'capacities are known in closed form, their products are all equal to $2K^{\prime}/\ell$, and the '
              r'error of a truncation is bounded explicitly, including a term for the legacy of past pumping. The '
              r'kernel becomes a Markov state that a filter can carry, and the deficit left in a clay by decades of '
              r'drawdown ' + cite('konikow2007') + r' becomes an initial condition with a known information horizon.'))
    add(('p', r'Observability and detectability ' + cite('kalman1960', 'deyst1968', 'anderson1981') + r' say whether '
              r'an initial condition can be recovered; Theorem 1 says how much a record of a given length can learn, '
              r'in units of time that a hydrogeologist can read: the horizon $1/(2\lambda_j)$ of each mode, the '
              r'share of its information that a record of $n$ readings collects, and the bound of part (i) that no '
              r'record exceeds. The rate $1/n$ of the boundary constants and its failure by aliasing are classical '
              r'for regression; the contribution is the condition on the steady signatures, which can be checked '
              r'from the model before any reading is taken.'))
    add(('p', r'Model error has been treated by adding a discrepancy term ' + cite('kennedy2001',
              'brynjarsdottir2014') + r', by describing the residuals that a structural defect leaves ' +
              cite('doherty2010') + r', by subspace analysis of how calibrated parameters compensate for a defect '
              r'and so bias a prediction ' + cite('white2014') + r', and, in data assimilation, by estimating a bias '
              r'together with the state ' + cite('friedland1969', 'dee1998', 'dee2005') + r' or by inflating the '
              r'model error ' + cite('oliver2018', 'evensen2019') + r'. The divergence of a filter with an erroneous '
              r'model is known since ' + cite_t('fitzgerald1971') + r' and ' + cite_t('heffes1966') + r'. Theorem 3 '
              r'adds the exact law of the standardized error of a goal, computable before any data from the gain '
              r'and the signatures of the omitted terms, and Corollary 3 its rate in the length of the record; '
              r'Proposition 5 explains why residual checks cannot replace it, and Theorem 4 and Corollaries 5 and 6 '
              r'price the cure. To our knowledge, a pre-data index of deception tied to '
              r'a goal, with a matching bound on the cost of honesty and a design rule built on both, has not been '
              r'given before; it is the innovation of MIRAGE-GO.'))

    Rs = R['residual']
    D1 = R['deceive']['D1']
    assert Rs['power_mc'] < 0.5 and 1 - D1['cov90'][3][D1['years'].index(10)] > 0.9
    add(('h2', '#.#. Why the data do not reveal the deception that matters'))
    assert Rs['miss_given_pass'] > 0.9 and Rs['corr_Z2_q'] < 0.3
    assert abs(Rs['var_Z_mc'] - (1 + Rs['rho2_full'])) < 3 * (1 + Rs['rho2_full']) * (2 / 4000) ** 0.5
    add(('p', r'A natural objection is that a deceived analyst would see the deception in the residuals and repair '
              r'the model. Proposition 5 shows why this fails for the goals that matter: the omitted signal splits '
              r'into a part that moves the estimate and leaves no trace in the residual and a part that shows in the '
              r'residual and moves nothing, and the deception index is large exactly when the first part dominates. '
              r'In the synthetic aquifer only ' + pc(Rs['visible_share'], 0) + r' of the omitted signal reaches '
              r'the residual of the abstraction analysis (Fig. {{residfig}}a): the expected squared norm of the '
              r'whitened residual of the ' + str(Rs['ndata']) + r' readings grows by ' + f(Rs['visible_energy'], 1)
              + r', ' + f(Rs['excess_over_sd'], 1) + r' standard deviations of its law without the omission, and a '
              r'one-sided $\chi^2$ test at the 5% level detects the omission in ' + pc(Rs['power_mc'], 0) +
              r' of ' + f'{4000:,}'.replace(',', ' ') + r' twins.'))
    add(('p', r'Passing the test is no reassurance (Fig. {{residfig}}b). Of the twins that pass it, ' +
              pc(Rs['miss_given_pass'], 1) + r' have the true abstraction outside the reported 90% interval, '
              r'against ' + pc(Rs['miss_given_reject'], 1) + r' of those that fail it; the median standardized '
              r'error is ' + f(Rs['median_absZ_pass'], 1) + r' among the twins that pass and ' +
              f(Rs['median_absZ_reject'], 1) + r' among those that fail, and the largest among those that pass is '
              + f(Rs['max_absZ_pass'], 0) + r'. The squared error and the residual statistic have a correlation of '
              r'only ' + f(Rs['corr_Z2_q'], 2) + r'. The variance of the standardized error over the twins is ' +
              f(Rs['var_Z_mc'], 0) + r', against $1+\rho^2=' + f(1 + Rs['rho2_full'], 1) + r'$ from Theorem 3. '
              r'The test sorts the twins by what the residual sees; the error comes from what it does not see. '
              r'Residual checks remain useful, but they are not a test of the goal. Deception is measured against a '
              r'named alternative before the data, or not at all; Corollary 6 then tells what honesty costs, and the '
              r'cost is the confounding of the goal with what was omitted.'))
    add(('img', 'residfig', 16.5))
    add(('cap', r'Fig. {{residfig}}. What the residuals of the reduced analyst see (Proposition 5): the abstraction '
                r'$E$ after ten years of monthly heads at the four piezometers of the synthetic aquifer, with the '
                r'closure omitted; ' + f'{4000:,}'.replace(',', ' ') + r' twins. (a) Law of the residual statistic '
                r'$(\|\hat{\mathbf{r}}\|^2-N)/(2N)^{1/2}$ of the $N=' + str(Rs['ndata']) + r'$ whitened readings '
                r'when the omitted terms are zero (black) and when they are drawn from their prior (orange); the '
                r'dotted line is the critical value of the one-sided 5% test. (b) Standardized error '
                r'$(\hat{E}-E)/\sigma_r$ of the reduced estimate against the same statistic, for one twin in four '
                r'with the omitted terms drawn: circles pass the test, squares fail it, and the grey band is the '
                r'nominal 90% interval. About 1% of the twins lie beyond 16 and are not drawn.'))

    add(('h2', '#.#. Limits'))
    add(('p', r'The statements are exact for the linear-Gaussian model. Confined flow is linear; unconfined flow and '
              r'variable density are not, and for them the statements hold for the linearization about the prior '
              r'mean, as in goal-oriented design for seawater intrusion ' + cite('zeqiraj2026') + r'. With an '
              r'ensemble the gain is estimated, and Proposition 2 makes the ensemble statements exact only in the '
              r'limit of a large ensemble. The deception index is relative to an alternative that must be named, '
              r'with a prior; an omission that nobody names cannot be audited. Proposition 4 reduces this '
              r'dependence: a goal in the immune subspace is not deceived by an omitted term whatever its prior, '
              r'because the condition $\mathbf{v}^{\top}\mathbf{K}\mathbf{G}_{\theta}=\mathbf{0}$ involves the '
              r'signatures only. Proposition 1 assumes one-dimensional diffusion in a uniform layer; a layered clay '
              r'has compartments from the eigenfunctions of the corresponding Sturm–Liouville problem, but the closed '
              r'forms are then lost, and horizontal flow in the clay is neglected.'))

    add(('h2', '#.#. Consequences for monitoring'))
    add(('p', r'Three practical rules follow. First, an estimate of an initial or boundary condition should be '
              r'reported with its deception index against the omissions that are plausible at the site, as '
              r'routinely as with its standard deviation. Second, a deception that grows with the record signals a '
              r'persistent omission: a longer record will make it worse, and the term must be carried. Third, '
              r'measurements are ranked by the honest standard deviation. In the synthetic aquifer the tide gauge '
              r'lowers the reported standard deviation of the abstraction from ' + f(D8['sd_reduced'][0], 2) +
              r' to ' + f(D8['sd_reduced'][k['tide gauge']], 2) + r' m³/d per km and raises the true error from ' +
              f(D8['rmse_true'][0], 1) + r' to ' + f(D8['rmse_true'][k['tide gauge']], 1) + r': a network chosen '
              r'by the reported variance would buy a mirage.'))
    if FT:
        add(('p', FT.disc(R)))

    # ------------------------------------------------------------------------------------------- Conclusions
    add(('h', '#. Conclusions <<concl>>'))
    add(('p', r'MIRAGE-GO asks, for every goal and before any data, what a record can learn about the initial and '
              r'boundary conditions of a coastal aquifer and whether the estimate will deceive. The answers are '
              r'exact for the linear-Gaussian model:'))
    add(('b', r'A diffusing clay layer is a set of compartments with closed-form rates and capacities; the aquifer '
              r'with its compartments is Markovian and self-adjoint, and has at least one slow mode per cell.'))
    add(('b', r'A record learns an initial condition only before the information horizon of its modes and never '
              r'more than the record bound; it learns a boundary constant at the rate $1/n$ unless the constant is '
              r'aliased with another.'))
    add(('b', r'An omitted term turns the standardized error of a goal into a normal variable with variance '
              r'$1+\rho^2$ and mean $\beta$, both computable before the data; the deception of a transient omission '
              r'decays like $1/n$ and that of a persistent one grows like $n$.'))
    add(('b', r'Carrying the omitted term costs a factor of at most $1/\sin^2\vartheta_1$ in variance and never more '
              r'than the deception it removes; measurements ranked by the reported variance can be the worst by '
              r'the true error, so they are ranked by the honest variance.'))
    add(('p', r'The MATLAB code verifies each statement on a synthetic aquifer to round-off or to the Monte Carlo '
              r'error.' + (' ' + FT.concl(R) if FT else '')))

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
         'are available at [https://github.com/dulianzeqiraj/mirage-go](https://github.com/dulianzeqiraj/mirage-go) ' +
         cite('code') + '. No field data were used.'))
    add(('h', 'Acknowledgements'))
    add(('p', (FT.ACK + ' ' if FT else '') + '==Author to complete.=='))
    add(('h', 'Funding'))
    add(('p', '==Author to confirm:== This research did not receive any specific grant from funding agencies in the '
              'public, commercial, or not-for-profit sectors.'))

    # ------------------------------------------------------------------------------------------- Appendix A
    add(('h', 'Appendix A. Proof of Theorem 1(iii)'))
    add(('p', r'Split the boundary terms into the constants $\mathbf{x}_c$ and the Ornstein–Uhlenbeck anomalies '
              r'$\mathbf{x}_a$ of Eq. [[ou]], with the corresponding columns $\mathbf{F}_{z,c}$, $\mathbf{F}_{z,a}$ '
              r'of $\mathbf{F}_z$ and $\mathbf{H}_{x,a}$ of $\mathbf{H}_x$. By Eq. [[compact]], '
              r'$\mathbf{z}(t)=\mathrm{e}^{\mathbf{A}t}\mathbf{z}_0+\int_0^t\mathrm{e}^{\mathbf{A}(t-s)}'
              r'\mathbf{M}_z^{-1}\mathbf{F}_z\mathbf{x}(s)\,\mathrm{d}s$. The matrix $\mathbf{A}$ is invertible '
              r'(Lemma 1) and $-\mathbf{A}^{-1}\mathbf{M}_z^{-1}=\boldsymbol{\mathcal{A}}^{-1}$, so the constants '
              r'contribute $(\mathbf{I}-\mathrm{e}^{\mathbf{A}t})\boldsymbol{\mathcal{A}}^{-1}\mathbf{F}_{z,c}'
              r'\mathbf{x}_c$. With the signatures of Eq. [[sig]], a reading is therefore'))
    add(('eq', 'Ay', [r'\mathbf{y}_k=\sum_j\mathbf{g}_jx_{c,j}+\mathbf{H}_z\mathrm{e}^{\mathbf{A}t_k}\mathbf{d}+'
                      r'\mathbf{u}(t_k)+\boldsymbol{\varepsilon}_k,\qquad \mathbf{d}=\mathbf{z}_0-'
                      r'\boldsymbol{\mathcal{A}}^{-1}\mathbf{F}_{z,c}\mathbf{x}_c,',
                      r'\mathbf{u}(t)=\mathbf{H}_z\mathbf{z}_a(t)+\mathbf{H}_{x,a}\mathbf{x}_a(t),\qquad '
                      r'\mathbf{z}_a(t)=\int_0^t\mathrm{e}^{\mathbf{A}(t-s)}\mathbf{M}_z^{-1}\mathbf{F}_{z,a}'
                      r'\mathbf{x}_a(s)\,\mathrm{d}s .']))
    add(('stmt', 'Lemma A1 (memory of the anomalies).',
         r'There are constants $c_u$ and $\mu>0$ such that $\|\mathrm{Cov}(\mathbf{u}(t),\mathbf{u}(s))\|\le c_u\,'
         r'\mathrm{e}^{-\mu|t-s|}$ for all $t,s\ge0$.'))
    add(('proof', r'The pair $\boldsymbol{\zeta}=(\mathbf{z}_a,\mathbf{x}_a)$ obeys $\mathrm{d}\boldsymbol{\zeta}='
                  r'\mathbf{B}\boldsymbol{\zeta}\,\mathrm{d}t+\mathrm{d}\tilde{\mathbf{W}}$ with the block triangular '
                  r'matrix $\mathbf{B}$ whose diagonal blocks are $\mathbf{A}$ and $-\mathrm{diag}(1/\tau_e)$ and whose '
                  r'upper block is $\mathbf{M}_z^{-1}\mathbf{F}_{z,a}$. Its eigenvalues are $-\lambda_j$ and '
                  r'$-1/\tau_e$, all negative, so for any $\mu$ below the smallest of $\lambda_1$ and $1/\tau_e$ there '
                  r'is $c_0$ with $\|\mathrm{e}^{\mathbf{B}\tau}\|\le c_0\mathrm{e}^{-\mu\tau}$ for $\tau\ge0$ ' +
                  cite('horn2012') + r'. The covariance $\mathbf{P}_{\zeta}(t)=\mathrm{e}^{\mathbf{B}t}\mathbf{P}_'
                  r'{\zeta}(0)\mathrm{e}^{\mathbf{B}^{\top}t}+\int_0^t\mathrm{e}^{\mathbf{B}r}\tilde{\mathbf{Q}}'
                  r'\mathrm{e}^{\mathbf{B}^{\top}r}\mathrm{d}r$ is then bounded by $\bar p=c_0^2(\|\mathbf{P}_{\zeta}(0)'
                  r'\|+\|\tilde{\mathbf{Q}}\|/(2\mu))$. For $t\ge s$, $\boldsymbol{\zeta}(t)=\mathrm{e}^{\mathbf{B}(t-s)}'
                  r'\boldsymbol{\zeta}(s)$ plus a term built from the increments of $\tilde{\mathbf{W}}$ after $s$, '
                  r'which is independent of $\boldsymbol{\zeta}(s)$; hence $\mathrm{Cov}(\boldsymbol{\zeta}(t),'
                  r'\boldsymbol{\zeta}(s))=\mathrm{e}^{\mathbf{B}(t-s)}\mathbf{P}_{\zeta}(s)$, and $c_u=\|(\mathbf{H}_z,'
                  r'\mathbf{H}_{x,a})\|^2c_0\bar p$.'))
    add(('p', r'The lemma is the only ingredient of part (iii) beyond Lemma 1.'))
    add(('proof', r'(Theorem 1(iii)) Since $\mathbf{g}_i$ is not a linear combination of the signatures '
              r'$\mathbf{g}_j$ of the other constants, the component of $\mathbf{g}_i$ orthogonal to their span is '
              r'non-zero; dividing it by its squared norm gives a vector $\boldsymbol{\psi}$ with '
              r'$\boldsymbol{\psi}^{\top}\mathbf{g}_i=1$ and $\boldsymbol{\psi}^{\top}\mathbf{g}_j=0$ for $j\ne i$. '
              r'Let $\hat x_i=\frac{1}{n}\sum_{k=1}^{n}\boldsymbol{\psi}^{\top}\mathbf{y}_k$. By Eq. [[Ay]],'))
    add(('eq', 'Aerr', r'\hat x_i-x_{c,i}=\frac{1}{n}\sum_{k=1}^{n}\boldsymbol{\psi}^{\top}\mathbf{H}_z'
                       r'\mathrm{e}^{\mathbf{A}t_k}\mathbf{d}+\frac{1}{n}\sum_{k=1}^{n}\boldsymbol{\psi}^{\top}'
                       r'\mathbf{u}(t_k)+\frac{1}{n}\sum_{k=1}^{n}\boldsymbol{\psi}^{\top}\boldsymbol{\varepsilon}_k .'))
    add(('p', r'By Lemma 1, $|\boldsymbol{\psi}^{\top}\mathbf{H}_z\mathrm{e}^{\mathbf{A}t}\mathbf{d}|\le'
              r'\|\boldsymbol{\psi}^{\top}\mathbf{H}_z\mathbf{M}_z^{-1/2}\|\,\mathrm{e}^{-\lambda_1t}\|\mathbf{d}\|_M$, '
              r'so the first term has a mean square of at most $\|\boldsymbol{\psi}^{\top}\mathbf{H}_z'
              r'\mathbf{M}_z^{-1/2}\|^2\,\mathrm{E}\|\mathbf{d}\|_M^2/\big(n^2(\mathrm{e}^{\lambda_1\Delta}-1)^2\big)$, '
              r'finite because the prior is Gaussian. The second term has mean zero and, by Lemma A1, a variance of '
              r'at most $n^{-2}\|\boldsymbol{\psi}\|^2c_u\sum_{k,l}\mathrm{e}^{-\mu\Delta|k-l|}\le\|\boldsymbol{\psi}'
              r'\|^2c_u\coth(\mu\Delta/2)/n$. The third has the variance $\boldsymbol{\psi}^{\top}\boldsymbol{\Gamma}'
              r'\boldsymbol{\psi}/n$. With $(a+b+c)^2\le3(a^2+b^2+c^2)$ the mean squared error of $\hat x_i$ is at '
              r'most $c/n$ with $c$ independent of $n$. Under the Gaussian model the posterior variance does not '
              r'depend on the data and equals the smallest mean squared error of all estimators that use '
              r'$\mathbf{y}_1,\dots,\mathbf{y}_n$, of which $\hat x_i$ is one. $\square$'))
    # ------------------------------------------------------------------------------------------- Appendix B
    add(('h', 'Appendix B. Computation'))
    add(('p', r'Every quantity of MIRAGE-GO is computed from the joint Gaussian law of the initial state and the '
              r'record, in the order of the steps of Table {{recipe}}; Table {{code}} lists the functions of the '
              r'MATLAB code ' + cite('code') + r'. The compartments are computed from Eq. [[closed]] or Eq. [[open]], '
              r'and the capacity of the compartments beyond the $K$ kept is added to the storage of the cells. The '
              r'operator $\boldsymbol{\mathcal{A}}$, the storage $\mathbf{M}_z$ and the generator of the full state, '
              r'with its constant and Ornstein–Uhlenbeck terms, are assembled once. The transition matrix '
              r'$\boldsymbol{\Phi}$ and the noise covariance $\mathbf{Q}$ of one step are computed by the block '
              r'exponential of ' + cite_t('vanloan1978') + r' on the step $\Delta/2^d$ and then doubled $d$ times, '
              r'$\mathbf{Q}(2t)=\boldsymbol{\Phi}(t)\mathbf{Q}(t)\boldsymbol{\Phi}(t)^{\top}+\mathbf{Q}(t)$, '
              r'because the operator of the heads is stiff: its fastest modes decay within hours and its slowest '
              r'over decades.'))
    add(('p', r'The batch law of Eq. [[batch]] is accumulated step by step: the rows $\mathbf{H}\boldsymbol{\Phi}^k$ of '
              r'$\mathbf{G}$, the covariance of $\mathbf{X}_0$ with the record, and the covariance $\mathbf{S}$ of the '
              r'noise, whose blocks are sums of $\mathbf{H}\boldsymbol{\Phi}^{l}\mathbf{Q}\boldsymbol{\Phi}^{l\top}'
              r'\mathbf{H}^{\top}$. For large states the process covariance is factored once, $\mathbf{Q}\approx'
              r'\mathbf{L}_q\mathbf{L}_q^{\top}$ to a relative tolerance of $10^{-12}$, so that no product of two '
              r'state-sized matrices is formed afterwards. The posterior of Eq. [[post]] is computed with a Cholesky '
              r'factor $\mathbf{S}=\mathbf{L}_S\mathbf{L}_S^{\top}$: with $\mathbf{W}=\mathbf{L}_S^{-1}\mathrm{Cov}'
              r'(\mathbf{Y},\mathbf{X}_0)$, $\mathbf{C}=\mathbf{P}_0-\mathbf{W}^{\top}\mathbf{W}$ and the gain is '
              r'$\mathbf{W}^{\top}\mathbf{L}_S^{-1}$. A shorter record is the leading block of a longer one, '
              r'so all records up to the longest are served by one batch law. The deception index and the bias '
              r'(Theorem 3) need only the row $\mathbf{v}^{\top}\mathbf{K}$ of the gain and the signatures '
              r'$\mathbf{G}_{\theta}$ of the omitted terms; the coverage is Eq. [[cover]]. The principal angles '
              r'are the singular values of $\mathbf{Q}_b^{\top}\mathbf{Q}_{\theta}$ from thin QR factorizations of '
              r'the whitened blocks ' + cite('bjorck1973') + r', and the spectrum of Proposition 4 is that of a '
              r'symmetric matrix of the size of the goal space. Long records are served by the Kalman filter, which '
              r'reproduces the batch law for the constant terms.'))
    add(('p', r'The cost is dominated by the Cholesky factor of $\mathbf{S}$, of order $N_y^3/3$ for $N_y$ readings. '
              r'In GNU Octave 8.4 on one processor core, the learning experiment of Section <<synth>> takes '
              + f(R['learn']['seconds'], 0) + r' s, the deception experiment ' + f(R['deceive']['seconds'], 0)
              + r' s and the residual experiment ' + f(R['residual']['seconds'], 1) + r' s'
              + (FT.COST if FT else '') + r'. The code runs in MATLAB R2016b or later '
              r'and in GNU Octave 7 or later and needs no toolbox; every number of the text is written by the code '
              r'into one results file, from which the text is built.'))
    rows = [['mg_clay', 'rates, capacities and lumped remainder of the compartments; horizon $1/(2a_1)$',
             'Proposition 1'],
            ['mg_build', r'operator $\boldsymbol{\mathcal{A}}$, storage $\mathbf{M}_z$, generator of the full state',
             'Eq. [[compact]], Lemma 1'],
            ['mg_disc', r'$\boldsymbol{\Phi}$ and $\mathbf{Q}$ by block exponential and doubling', 'Section <<setting>>'],
            ['mg_batch, mg_batch_lr', r'$\mathbf{G}$, $\mathrm{Cov}(\mathbf{X}_0,\mathbf{Y})$ and $\mathbf{S}$ of the '
             'batch law; factored process noise', 'Eq. [[batch]]'],
            ['mg_post', 'posterior covariance and gain', 'Eq. [[post]]'],
            ['mg_deceive', r'$\rho$, $\beta$ and the coverage of nominal intervals', 'Theorem 3'],
            ['mg_kf, mg_simdata', 'Kalman filter; twins drawn from the batch law', 'Theorem 2, Corollary 3'],
            ['mg_exp_lift', 'compartments against a finite-difference solution of the layer', 'Fig. {{lift}}'],
            ['mg_exp_learn', 'structure, learning, ensemble smoother, constraints',
             'Lemma 1, Theorem 1, Propositions 2 and 3, Fig. {{learn}}'],
            ['mg_exp_forget', 'forgetting, a missing source, inflation', 'Theorem 2, Fig. {{forget}}'],
            ['mg_exp_deceive', 'coverage, twins, angles, dilution, spectrum, design, transient omissions',
             'Theorems 3 and 4, Corollaries 2 to 5, Proposition 4, Figs. {{deceive}} to {{design}}'],
            ['mg_exp_residual', 'what the residuals see; the price as confounding',
             'Proposition 5, Corollary 6, Fig. {{residfig}}'],
            ['mg_collect, mg_figs', 'results file of the text; figures', '']]
    if FT:
        rows.insert(-1, ['mg_exp_fk', 'the Fushë-Kuqe application (needs the field files)',
                         'Section <<field>>, Figs. {{fkmaps}} and {{fkgoals}}'])
    add(('cap', 'Table {{code}}. Functions of the MATLAB code and the statements they compute or verify.'))
    add(('table', ['Function', 'Computes', 'Statements'], rows, [3.6, 7.6, 5.4], 9.5))
    add(('refs',))
    return B
