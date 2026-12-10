"""MIRAGE-GO article, part A: front matter, introduction and setting (Sections 1 and 2). The sentences on the field
site come from the field module (s['field']) when it is present."""
from mirage_common import cite, cite_t, cite_in

TITLE = ('What head records can learn about the initial and boundary conditions of coastal aquifers, and when the '
         'estimate deceives')
HIGHLIGHTS = ('A diffusing clay layer is exactly a set of compartments with known rates and sizes',
              'A record bound caps what any record can learn about initial heads and clay states',
              'A deception index computed before any data predicts the coverage of intervals',
              'Carrying an uncertain term costs at most 1/sin² of a principal angle')
HIGHLIGHT5 = 'Persistent omissions deceive more with time, transient ones less, at known rates'
KEYWORDS = ('Keywords: data assimilation; initial conditions; boundary conditions; aquitard storage; model error; '
            'coastal aquifer')
assert all(len(h) <= 85 for h in HIGHLIGHTS + (HIGHLIGHT5,))


def part(R, s):
    B = []
    add = B.append
    FT = s.get('field')
    add(('title', TITLE))
    add(('authors', 'Dulian Zeqiraj'))
    add(('affil', 'Department of Energy Resources, Faculty of Geology and Mining, Polytechnic University of Tirana, '
                  'Tirana, Albania'))
    add(('authors', 'E-mail: dulian.zeqiraj@fgjm.edu.al'))

    add(('h', 'Highlights'))
    for t in HIGHLIGHTS + ((FT.HIGHLIGHT,) if FT else (HIGHLIGHT5,)):
        add(('b', t))
    add(('h', 'Abstract'))
    add(('p', s['abstract']))
    add(('kw', KEYWORDS))

    # ------------------------------------------------------------------------------------------- 1 Introduction
    add(('h', '#. Introduction <<intro>>'))
    add(('p', 'A model of a coastal aquifer is run forward from initial heads and driven by boundary terms, and '
              'neither is known well. Initial heads come from sparse surveys, often made in another season or '
              'another year. Clay and silt layers above or within the aquifer carry the memory of decades of pumping '
              'as a head deficit that drains slowly ' + cite('neuman1969', 'konikow2007') + '. The boundary terms '
              'include the level of the sea relative to the datum of the model, recharge, leakage through the cover '
              'and abstraction that no licence records ' + cite('werner2013') + '. In practice these terms are '
              'estimated from head records by data assimilation. The ensemble Kalman filter and its smoothers '
              'estimate states and parameters together ' +
              cite('evensen1994', 'evensen2009', 'emerick2013') + ', and they have been applied to groundwater flow '
              'for two decades ' + cite('chen2006', 'franssen2008', 'erdal2016', 'white2018') + '; the same ideas '
              'recur in hydrology at large ' + cite('moradkhani2005', 'liu2007') + '.'))
    add(('p', 'Two questions decide whether such an estimate can be used, and both can be answered before the data '
              'arrive. The first is what a record of a given length can learn at all. The aquifer forgets its '
              'initial heads, so information about them can only come from observations made before they are '
              'forgotten, and a longer record adds nothing once that time has passed. A constant boundary term keeps '
              'acting and should be learnt ever more precisely, unless another term acts on the heads in the same '
              'way. The second question is whether the posterior still describes its own error when the model leaves '
              'out a process: a recharge correction of one zone, a lateral inflow, the legacy deficit of the clay. '
              'Posterior intervals are computed with the model that was assimilated. An omitted process can '
              'therefore produce an interval that is narrow, stable as the record grows, and wrong.'))
    add(('p', 'The effect of an erroneous model on the Kalman filter was examined early. ' + cite_t('heffes1966') +
              ' derived the actual error covariance of a filter built on a wrong model, ' + cite_t('fitzgerald1971') +
              ' showed how such a filter diverges, and ' + cite_t('friedland1969') + ' separated the estimation of a '
              'constant bias from that of the state. Forecast bias is treated in atmospheric data assimilation by ' +
              cite_t('dee1998') + ' and ' + cite_t('dee2005') + '. That the filter forgets its initial condition '
              'follows from detectability and stabilizability ' + cite('deyst1968', 'anderson1981', 'anderson1979') +
              '. In the calibration of computer models, a discrepancy term ' + cite('kennedy2001') + ' is confounded '
              'with the physical parameters unless the prior on the discrepancy is informative ' +
              cite('brynjarsdottir2014') + '. In groundwater calibration the same issue appears as structural noise ' +
              cite('doherty2010') + ', as the predictive consequence of model error in linear subspace analysis ' +
              cite('white2014') + ', as bias in the observations ' + cite('oliver2018') + ', and as model error in '
              'iterative ensemble smoothers ' + cite('evensen2019') + '. The worth of data for reducing the '
              'uncertainty of a prediction is computed in the same linear framework ' + cite('dausman2010') + ', '
              'which rests on Bayesian inverse theory ' + cite('tarantola2005', 'stuart2010') + '.'))
    add(('p', 'These results describe the effect of a wrong model on the filter as a whole, through matrices of '
              'error covariance. They do not give a scalar for a single goal that predicts the coverage of its '
              'reported interval and can be computed before any data, nor a sharp bound on what it costs to carry the '
              'uncertain term instead, nor the law by which the deception changes as the record grows. They also do '
              'not separate what a record learns about initial conditions from what it learns about boundary '
              'conditions. In aquifers with clay layers a further obstacle comes first. The leakage from a diffusing '
              'aquitard depends on the whole history of the aquifer head ' +
              cite('hantush1960', 'herrera1973') + ', so the heads of the aquifer alone are not a Markovian state, '
              'and a filter needs one. Multirate mass transfer replaces diffusion into blocks by a set of first-order '
              'exchanges ' + cite('haggerty1995', 'carrera1998') + '; for a slab, such a set follows from the '
              'expansion of the diffusion equation in eigenfunctions ' + cite('carslaw1959') + '.'))
    add(('p', 'This paper answers the two questions for linear-Gaussian models of heads with clay layers, and calls '
              'the result MIRAGE-GO. A mirage is an image that looks sharp and is not there, as is an interval that is '
              'narrow and does not contain the truth. GO stands for goal-oriented: every quantity is computed for the '
              'goal that a decision needs, not for the model as a whole, in the spirit of the goal-oriented design of '
              'an earlier study ' + cite('zeqiraj2026') + '. The new results are the following.'))
    add(('b', 'A diffusing clay layer with a closed or an open far face is exactly a countable set of compartments '
              'with known rates and capacities, and the first few compartments carry the memory of the layer with an '
              'explicit truncation bound (Proposition 1). The model of heads and compartments is self-adjoint in its '
              'storage inner product and has at least one slow mode per cell (Lemma 1, Corollary 1).'))
    add(('b', 'A record bound limits what any record, however long, can learn about initial heads and clay states; '
              'an information clock states when the information arrives; constant boundary terms with distinct '
              'steady signatures are learnt with variance of order 1/n, and aliased combinations are not learnt at '
              'all (Theorem 1). The filter forgets a wrong start monotonically (Theorem 2).'))
    add(('b', 'When a term is omitted, the standardized error of a goal is Gaussian with variance $1+\\rho^2$ and mean '
              '$\\beta$. The deception index $\\rho$ and the standardized bias $\\beta$ are computed before any data '
              'and give the coverage of every reported interval (Theorem 3). Carrying the term costs a variance '
              'factor bounded by $1/\\sin^2\\vartheta$, with $\\vartheta$ the smallest principal angle between the '
              'signatures of the carried and the omitted terms (Theorem 4), the deception and the price obey an '
              'exact identity (Corollary 4), and honesty never costs more than the deception it removes '
              '(Corollary 5).'))
    add(('b', 'A direct measurement of the goal dilutes the deception only when it is more precise than the reported '
              'standard deviation divided by $\\rho$ (Corollary 2); every goal space has a subspace of immune goals '
              'of codimension at most the number of omitted terms (Proposition 4); the deception of a transient '
              'omission decays like $1/n$ and that of a persistent one grows like $n$ (Corollary 3).'))
    add(('b', 'The omitted signal splits into a part that moves the estimate of the goal and leaves no trace in '
              'the residuals and a part that shows in the residuals and moves nothing (Proposition 5); the price of '
              'honesty is the confounding of the goal with the omitted terms, $\\Pi=1/(1-R^2)$ (Corollary 6), so a '
              'residual check cannot certify a goal and a goal that is badly deceived can be cheap to protect.'))
    add(('p', 'Section <<setting>> sets up the model, the records and the goals. Section <<clay>> lifts the clay '
              'into compartments. Section <<learn>> states what a record can learn and Section <<forget>> how the '
              'filter forgets. Section <<deceive>> treats deception and the price of honesty, and Section <<recipe>> '
              'collects the results into the steps of MIRAGE-GO. Section <<synth>> verifies every statement on a '
              'synthetic aquifer with the MATLAB code of the paper ' + cite('code') + '.' +
              (FT.OUTLINE if FT else ' Sections <<disc>> and <<concl>> discuss the results and conclude.') +
              ' The proofs that are longer than a few lines are in Appendix A.'))

    # ------------------------------------------------------------------------------------------- 2 Setting
    add(('h', '#. Setting <<setting>>'))
    add(('h2', '#.#. Heads and clay compartments'))
    add(('p', r'The aquifer is divided into $n$ cells with areas $\omega_i$. Its heads $\mathbf{h}(t)\in\mathbb{R}^n$ '
              r'are measured from a common datum, time is in years and lengths in metres. The diagonal matrix '
              r'$\mathbf{M}$ holds the storage of the cells (storage coefficient times area), $\mathbf{L}$ is the '
              r'symmetric matrix of the conductances between cells, with $\mathbf{L}\mathbf{1}=\mathbf{0}$ and '
              r'non-positive off-diagonal entries, and the diagonal matrices $\mathbf{G}_s$ and $\mathbf{G}_t$ hold the '
              r'conductances to the sea and to a fixed head above an open cover. Below or above every cell lies a clay '
              r'layer, which Section <<clay>> replaces by $K$ compartments with heads '
              r'$\mathbf{h}_k(t)\in\mathbb{R}^n$, rates $\mathbf{A}_k=\mathrm{diag}(a_{k,i})$ and capacities '
              r'$\mathbf{C}_k=\mathrm{diag}(s_{k,i}\,\omega_i)$. The heads obey'))
    add(('eq', 'model', [r'\mathbf{M}\,\dot{\mathbf{h}}=-(\mathbf{L}+\mathbf{G}_s+\mathbf{G}_t)\,\mathbf{h}'
                         r'-\sum_{k=1}^{K}\mathbf{C}_k\mathbf{A}_k(\mathbf{h}-\mathbf{h}_k)+\mathbf{F}\mathbf{x},',
                         r'\dot{\mathbf{h}}_k=\mathbf{A}_k(\mathbf{h}-\mathbf{h}_k),\qquad k=1,\dots,K .']))
    add(('p', r'The vector $\mathbf{x}(t)\in\mathbb{R}^p$ collects the boundary terms and the matrix $\mathbf{F}$ maps '
              r'them to sources in the cells. A term $x_e$ is either a constant, $\dot x_e=0$, or a stationary '
              r'Ornstein–Uhlenbeck anomaly with standard deviation $\sigma_e$ and correlation time $\tau_e$,'))
    add(('eq', 'ou', r'\mathrm{d}x_e=-\frac{x_e}{\tau_e}\,\mathrm{d}t+\sigma_e\sqrt{2/\tau_e}\;\mathrm{d}W_e .'))
    add(('p', r'With $\mathbf{z}=(\mathbf{h},\mathbf{h}_1,\dots,\mathbf{h}_K)$ and the storage matrix '
              r'$\mathbf{M}_z=\mathrm{blockdiag}(\mathbf{M},\mathbf{C}_1,\dots,\mathbf{C}_K)$, Eq. [[model]] reads'))
    add(('eq', 'compact', r'\mathbf{M}_z\,\dot{\mathbf{z}}=-\boldsymbol{\mathcal{A}}\,\mathbf{z}+\mathbf{F}_z\,\mathbf{x},'
                          r'\qquad \mathbf{A}=-\mathbf{M}_z^{-1}\boldsymbol{\mathcal{A}},'))
    add(('p', r'where $\mathbf{F}_z=(\mathbf{F};\mathbf{0})$ and the matrix $\boldsymbol{\mathcal{A}}$ is given in '
              r'Lemma 1. The state of the whole system is $\mathbf{X}=(\mathbf{z},\mathbf{x})$. It obeys a linear '
              r'stochastic differential equation, and over a time step $\Delta$ it moves as '
              r'$\mathbf{X}_k=\boldsymbol{\Phi}\mathbf{X}_{k-1}+\mathbf{w}_k$, with the transition matrix '
              r'$\boldsymbol{\Phi}$ and the covariance $\mathbf{Q}$ of $\mathbf{w}_k$ computed exactly by the block '
              r'exponential of ' + cite_t('vanloan1978') + '. Because $\\mathbf{x}$ does not depend on '
              r'$\mathbf{z}$, $\boldsymbol{\Phi}$ is block triangular and its block for $\mathbf{z}$ is '
              r'$\mathrm{e}^{\mathbf{A}\Delta}$.'))

    add(('h2', '#.#. Initial and boundary conditions'))
    add(('p', r'The unknowns of this paper are the components of $\mathbf{X}_0=\mathbf{X}(0)$. The initial '
              r'conditions are the initial heads $\mathbf{h}(0)$ and the initial heads of the compartments, written '
              r'as $\mathbf{h}_k(0)=\mathbf{h}(0)+\boldsymbol{\ell}_k$. The legacy $\boldsymbol{\ell}_k$ is the '
              r'departure of compartment $k$ from equilibrium with the aquifer: a deficit left by past pumping makes it '
              r'negative. The boundary terms are the constant components of $\mathbf{x}$, such as an offset '
              r'$\eta_0$ of the sea level from the datum of the model, a uniform error $\delta R$ of the recharge, an '
              r'unlicensed abstraction $E$ and the closure $\boldsymbol{\theta}$ (the part of the water balance that '
              r'a model does not resolve, here written as recharge corrections of a few zones), and their '
              r'anomalies: the anomaly $\eta(t)$ of the sea level and the anomaly $r(t)$ of the recharge. An anomaly '
              r'enters $\mathbf{X}_0$ through its value at time zero; its later values are driven by the noise of '
              r'Eq. [[ou]]. A goal is a linear functional of the initial state,'))
    add(('eq', 'goal', r'\gamma=\mathbf{v}^{\top}\mathbf{X}_0 ,'))
    add(('p', r'for instance the mean initial head of a well field, the mean legacy of a compartment, the offset '
              r'$\eta_0$ or the abstraction $E$. Goals of the state at a later time are linear in $\mathbf{X}_0$ and '
              r'the noise and are treated in the same way.'))

    add(('h2', '#.#. Records and posterior'))
    add(('p', r'Heads are read at times $t_k=k\Delta$, $k=1,\dots,n$, as $\mathbf{y}_k=\mathbf{H}\mathbf{X}(t_k)+'
              r'\boldsymbol{\varepsilon}_k$ with independent errors $\boldsymbol{\varepsilon}_k\sim\mathcal{N}'
              r'(\mathbf{0},\boldsymbol{\Gamma})$. A tide gauge reads $\eta+\eta_0$ and is a row of $\mathbf{H}$ that '
              r'acts on $\mathbf{x}$. Stacking the record gives the batch form'))
    add(('eq', 'batch', r'\mathbf{Y}=\mathbf{G}\,\mathbf{X}_0+\boldsymbol{\xi},\qquad '
                        r'\boldsymbol{\xi}\sim\mathcal{N}(\mathbf{0},\mathbf{S}),\qquad '
                        r'\mathbf{G}=\begin{pmatrix}\mathbf{H}\boldsymbol{\Phi}\\ \vdots\\ '
                        r'\mathbf{H}\boldsymbol{\Phi}^{n}\end{pmatrix},'))
    add(('p', r'where $\boldsymbol{\xi}$ collects the errors of observation and the effect of the process noise, so '
              r'that $\mathbf{S}\succeq\mathrm{blockdiag}(\boldsymbol{\Gamma},\dots,\boldsymbol{\Gamma})\succeq'
              r'\sigma_{\min}^2\mathbf{I}$, with $\sigma_{\min}^2$ the smallest error variance and $\succeq$ the '
              r'order of symmetric matrices. With the prior $\mathbf{X}_0\sim\mathcal{N}(\mathbf{m}_0,\mathbf{P}_0)$ '
              r'the posterior is Gaussian with'))
    add(('eq', 'post', [r'\mathbf{m}=\mathbf{m}_0+\mathbf{P}_0\mathbf{G}^{\top}(\mathbf{G}\mathbf{P}_0\mathbf{G}^{\top}+'
                        r'\mathbf{S})^{-1}(\mathbf{Y}-\mathbf{G}\mathbf{m}_0),',
                        r'\mathbf{C}=\mathbf{P}_0-\mathbf{P}_0\mathbf{G}^{\top}(\mathbf{G}\mathbf{P}_0\mathbf{G}^{\top}+'
                        r'\mathbf{S})^{-1}\mathbf{G}\mathbf{P}_0 ,']))
    add(('p', r'and the goal has the posterior mean $\mathbf{v}^{\top}\mathbf{m}$ and variance '
              r'$\mathbf{v}^{\top}\mathbf{C}\mathbf{v}$. The posterior of the initial state is that of the smoother' +
              cite_rts() + r'; the Kalman filter gives the same answer for the constant components and is used for '
              r'long records. The prior covariance may be singular: a constraint such as a compartment that starts '
              r'in equilibrium is a direction with zero prior variance. Norms without index are Euclidean; '
              r'$\|\mathbf{u}\|_{M}^2=\mathbf{u}^{\top}\mathbf{M}_z\mathbf{u}$ is the storage norm. Table '
              r'{{notation}} lists the main symbols.'))
    add(('cap', 'Table {{notation}}. Main symbols.'))
    add(('table', ['Symbol', 'Meaning'], [
        [r'$\mathbf{h}$, $\mathbf{h}_k$', 'heads of the aquifer cells and of compartment $k$ (m)'],
        [r'$\mathbf{M}$, $\mathbf{C}_k$, $\omega_i$', 'storage of the cells and capacity of compartment $k$ (m²); '
         'area of cell $i$'],
        [r'$\mathbf{L}$, $\mathbf{G}_s$, $\mathbf{G}_t$', 'conductances between cells, to the sea and to the top'],
        [r'$\mathbf{A}_k$, $a_j$, $s_j$', 'rates of compartment $k$; rate and capacity of compartment $j$ of a layer'],
        [r'$\ell$, $K^{\prime}$, $S_s^{\prime}$, $D^{\prime}$, $S^{\prime}$', 'thickness, vertical conductivity, '
         r'specific storage, diffusivity $K^{\prime}/S_s^{\prime}$ and storage $S_s^{\prime}\ell$ of a clay layer'],
        [r'$\boldsymbol{\ell}_k$', 'legacy: departure of compartment $k$ from equilibrium at time zero'],
        [r'$\mathbf{x}$, $\mathbf{F}$', 'boundary terms and their map to sources in the cells'],
        [r'$\mathbf{z}$, $\mathbf{M}_z$, $\boldsymbol{\mathcal{A}}$, $\mathbf{A}$', 'heads and compartments, their '
         r'storage, the operator of Lemma 1 and $\mathbf{A}=-\mathbf{M}_z^{-1}\boldsymbol{\mathcal{A}}$'],
        [r'$\lambda_j$, $\boldsymbol{\varphi}_j$', r'decay rates and eigenvectors of $-\mathbf{A}$; '
         r'horizon $1/(2\lambda_j)$'],
        [r'$\mathbf{X}$, $\boldsymbol{\Phi}$, $\mathbf{Q}$, $\Delta$', r'full state $(\mathbf{z},\mathbf{x})$, '
         r'transition matrix and noise covariance over the step $\Delta$'],
        [r'$\mathbf{y}_k$, $\mathbf{H}$, $\boldsymbol{\Gamma}$', 'readings, observation matrix, error covariance'],
        [r'$\mathbf{Y}$, $\mathbf{G}$, $\mathbf{S}$', r'record of $n$ readings, its map from $\mathbf{X}_0$ and '
         'the covariance of its noise (Eq. [[batch]])'],
        [r'$\gamma=\mathbf{v}^{\top}\mathbf{X}_0$', 'goal'],
        [r'$c_H$, $\kappa$, $\mathbf{I}_{\infty}$, $\mathbf{g}_i$', 'constants and information of the record bound; '
         'steady signature of a boundary constant (Section <<learn>>)'],
        [r'$\mathbf{b}$, $\boldsymbol{\theta}$', 'unknowns carried and omitted by the reduced analyst'],
        [r'$\mathbf{K}$, $\sigma_r$, $\sigma_h$', 'gain of the reduced analyst; reported and honest standard '
         'deviations of a goal'],
        [r'$Z$, $\rho$, $\beta$', 'standardized error, deception index, standardized bias (Theorem 3)'],
        [r'$\Pi$, $\vartheta_k$, $R^2$', 'price of honesty, principal angles, share of the honest variance '
         r'explained by $\boldsymbol{\theta}$'],
        [r'$\eta$, $\eta_0$, $r$, $\delta R$, $c_u$, $E$', 'sea-level anomaly and offset, recharge anomaly, uniform '
         'recharge error, uniform closure, unlicensed abstraction'],
    ], [4.4, 12.2], 10))
    return B


def cite_rts():
    return ' ' + cite('rauch1965')
