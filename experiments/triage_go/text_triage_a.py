"""TRIAGE-GO article, part A: front matter, introduction and setting (Sections 1 and 2). The sentences on the field
site come from the field module (s['field']) when it is present."""
from triage_common import cite, cite_t, cite_in

TITLE = ('Storm, drought or faulty sensor? Exact triage of extreme events in the data assimilation of coastal '
         'aquifers')
HIGHLIGHTS = ('Storms and droughts write closed-form kernels into heads, with sharp bounds',
              'Exact Bayes factors tell extremes from sensor faults inside the Kalman filter',
              'Misclassification is a closed-form function of one angle between signatures',
              'An event is believed only through witnesses: a test exact under any sensor fault',
              'Reading an event as a fault erases it; clipped filters obey a speed limit')
HIGHLIGHT5 = HIGHLIGHTS[-1]
KEYWORDS = ('Keywords: data assimilation; storm surge; groundwater drought; sensor faults; fault detection and '
            'isolation; coastal aquifer')
assert all(len(h) <= 85 for h in HIGHLIGHTS)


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
    for t in HIGHLIGHTS[:4] + ((FT.HIGHLIGHT,) if FT else (HIGHLIGHT5,)):
        add(('b', t))
    add(('h', 'Abstract'))
    add(('p', s['abstract']))
    add(('kw', KEYWORDS))

    # ------------------------------------------------------------------------------------------- 1 Introduction
    add(('h', '#. Introduction <<intro>>'))
    add(('p', 'Coastal aquifers are monitored by piezometers whose readings are assimilated into models to estimate '
              'the level of the sea that the aquifer feels, the recharge and the abstraction that no licence '
              'records ' + cite('werner2013') + '. Data assimilation in groundwater has grown from the ensemble '
              'Kalman filter ' + cite('evensen1994') + ' to the joint estimation of states and parameters in real '
              'time ' + cite('chen2006', 'franssen2008') + '. These filters are built for ordinary weather. A storm '
              'surge raises the sea by a metre for a day or two and drives a pulse of head into the aquifer, and of '
              'salt into its upper part ' + cite('yang2013', 'cardenas2015', 'paldor2021') + '. A drought cuts the '
              'recharge for months and lowers the heads slowly ' + cite('vanloon2015', 'bloomfield2013') + '. A new '
              'well starts pumping without a licence. And the instruments that record all this fail: a pressure '
              'transducer drifts, a logger is reinstalled a few centimetres off its datum, a reading spikes when the '
              'cable is touched ' + cite('post2013', 'rau2019') + '. In a filter each of these is a large innovation '
              'that the normal model cannot explain.'))
    add(('p', 'What the filter does with such an innovation decides whether its estimates can be trusted. A storm '
              'taken for a faulty reading is removed from the record, and with it the only direct evidence of the '
              'event that the aquifer experienced. A drifting sensor taken for a drought makes the filter lower the '
              'recharge of the whole aquifer. A drought taken for noise is absorbed slowly into the wrong unknowns. '
              'Automated screening of environmental records flags values that are unusual ' +
              cite('leigh2019') + ', but a flag does not say what happened, and a storm is unusual by '
              'definition. The question this article answers is when the data can tell an extreme event of the '
              'aquifer from a fault of the sensor that reports it, how fast, and what a wrong answer costs.'))
    add(('p', 'Control engineering has studied the detection and isolation of jumps in linear systems for fifty '
              'years. ' + cite_t('mehra1971') + ' proposed to watch the innovations of a Kalman filter, ' +
              cite_t('willsky1976') + ' estimated the time and size of a jump by a generalized likelihood ratio, '
              'and ' + cite_t('chow1984') + ' designed residuals that respond to one failure and not to another. '
              'Sequential tests of a change go back to ' + cite_t('page1954') + ' and ' + cite_t('lorden1971') +
              '; ' + cite_t('basseville1993') + ' collected the theory, and matched subspace detectors ' +
              cite('scharf1994') + ' give the tests of a signal of known shape in coloured noise. A second line of '
              'work makes the filter robust instead of diagnosing it: clipped or Huber-type updates ' +
              cite('huber1964', 'masreliez1977') + ', heavy-tailed noise ' + cite('agamennoni2012') + ', noise '
              'variances learnt online ' + cite('sarkka2009') + ', and banks of filters that switch between '
              'models ' + cite('alspach1972', 'blom1988', 'barshalom2001') + '. In hydrology these tools are used '
              'one at a time. What is missing is a theory that says, for a given aquifer and a given network, '
              'which extreme events can be told from which faults at all, and with what probability of error, '
              'before any storm arrives. Such a statement must use the physics, because the signature that a storm '
              'leaves in the heads is set by diffusion from the sea ' +
              cite('townley1995', 'jiao1999', 'li2001') + ', and the signature of a sensor fault is not.'))
    add(('p', 'This article develops that theory and calls it TRIAGE-GO (triage of extremes, goal-oriented). Its '
              'innovations are the following.'))
    for t in (
            r'Closed-form kernels of the response of the heads to a storm surge and to a drought, with sharp '
            r'bounds on their peak and energy; a clay cover only lowers the energy at every frequency. The bounds '
            r'give a witness radius $x_w=\sqrt{\vartheta AD/\sigma}$ beyond which a piezometer cannot see a storm of '
            r'impulse $A$, and show that a storm is a free experiment on the diffusivity of the aquifer '
            r'(Proposition 1, Corollary 1).',
            r'The exact posterior of the triage: Bayes factors of every extreme event and every sensor fault '
            r'against the normal model, computed by the Kalman filter itself, and an exact correction of the state '
            r'once an anomaly is accepted, which keeps the evidence for the others (Proposition 2, Lemma 1).',
            r'The laws of the alarms: the normalized innovation square follows a chi-square law exactly, an alarm '
            r'built on it dilutes the evidence of a slow event over many degrees of freedom, and the matched '
            r'detector does not; offsets and drifts cannot be found faster than a square law and a cube-root law '
            r'(Theorem 1, Corollary 2).',
            r'The probability of telling one anomaly from another is a closed-form function of one angle between '
            r'their whitened signatures and of the size of the event (Theorem 2, Corollary 3).',
            r'Witnesses: the information about an event that survives any fault of a given sensor equals the '
            r'information in the other sensors alone. A test built on it has its nominal size whatever the fault '
            r'does, no test can do better, and a sensor without witnesses cannot confirm the events it reports '
            r'(Theorem 3, Corollary 4).',
            r'Several faulty sensors: the share of the information lost to faults of a set of sensors lies between '
            r'the largest share lost to one of them and a sum bounded by the cosines between their whitened '
            r'readings, which certifies before the data how many joint faults a network tolerates (Theorem 4, '
            r'Corollary 5).',
            r'A wrong normal model: every alarm keeps its form and changes its size through one number, the excess '
            r'of variance along its direction, which is computed exactly after a spin-up with the wrong model and '
            r'gives the smallest threshold that holds the size over a set of models (Proposition 3).',
            r'The cost of a wrong triage: an ignored fault leaks into every goal through the gain, an event read '
            r'as a fault is erased from the goals, and a clipped filter cannot move a goal faster than a speed '
            r'limit computable before the data (Theorem 5).'):
        add(('b', t))
    add(('p', 'Every statement is verified numerically in MATLAB on a synthetic coastal aquifer with a clay '
              'layer, read daily by four piezometers, and the triage filter is compared with '
              'the Kalman filter, its best Gaussian stand-in and a clipped filter over a hundred stormy years. ' +
              (FT.intro_sentence(R) if FT else '') + 'The code is public ' + cite('code') + '.'))

    # ------------------------------------------------------------------------------------------- 2 Setting
    add(('h', '#. Setting: the normal model, extreme events and sensor faults <<setting>>'))
    add(('p', r'The aquifer is discretized into cells with heads $\mathbf{h}$, and every cell under a clay layer '
              r'carries the heads $h_1,\dots,h_K$ of $K$ compartments of that layer: the leakage of a diffusing '
              r'layer is $\sum_j \mu_ja_j(h-h_j)$ with $\dot h_j=a_j(h-h_j)$, where the rates $a_j$ and capacities '
              r'$\mu_j$ follow from the eigenfunctions of the layer ' + cite('carslaw1959') + r', and the first '
              r'$K$ are kept, which makes the aquifer with its clay Markovian. The state $\mathbf{x}$ collects the heads, the compartments and the unknowns of the '
              r'boundary conditions: an anomaly of the sea level $\eta$ and an anomaly of the recharge $\zeta$, both '
              r'Ornstein-Uhlenbeck processes, a constant offset $\eta_0$ of the sea level relative to the datum of '
              r'the model and a constant unlicensed abstraction $E$. Read once a day, with the exact discretization '
              r'of the linear system over a day ' + cite('vanloan1978') + r', the normal model of the analyst is'))
    add(('eq', 'normal', r'\mathbf{x}_k=\mathbf{F}\mathbf{x}_{k-1}+\boldsymbol{\xi}_k,\qquad '
                         r'\mathbf{y}_k=\mathbf{H}\mathbf{x}_k+\boldsymbol{\varepsilon}_k,\qquad '
                         r'\boldsymbol{\xi}_k\sim N(\mathbf{0},\mathbf{Q}),\qquad '
                         r'\boldsymbol{\varepsilon}_k\sim N(\mathbf{0},\mathbf{R}),'))
    add(('p', r'with $m$ readings a day, $\mathbf{R}=\mathrm{diag}(\sigma_i^2)$, and independent noises. Consider a '
              r'window of $n$ days whose state at its opening is $N(\hat{\mathbf{x}}_0,\mathbf{P}_0)$, the analysis '
              r'of the data before it. Stack the data, ordered by day and then by sensor, into '
              r'$\mathbf{y}\in\mathbb{R}^{nm}$, and subtract the forecast of the normal model; then, under the '
              r'normal model,'))
    add(('eq', 'batch', r'\mathbf{y}\sim N(\mathbf{0},\boldsymbol{\Sigma}),\qquad '
                        r'\boldsymbol{\Sigma}=\boldsymbol{\Phi}\mathbf{P}_0\boldsymbol{\Phi}^{\top}+'
                        r'\boldsymbol{\Sigma}_{\xi}+\mathbf{I}_n\otimes\mathbf{R},\qquad '
                        r'\boldsymbol{\Sigma}=\mathbf{L}\mathbf{L}^{\top},'))
    add(('p', r'where $\boldsymbol{\Phi}$ stacks $\mathbf{H}\mathbf{F}^k$, $\boldsymbol{\Sigma}_{\xi}$ is the covariance '
              r'of the part of the data due to the process noise, and $\mathbf{L}$ is the lower Cholesky factor. '
              r'The whitened data are $\mathbf{r}=\mathbf{L}^{-1}\mathbf{y}\sim N(\mathbf{0},\mathbf{I})$.'))
    add(('p', r'An anomaly is anything that adds to the data a known shape with an unknown amplitude. It has a '
              r'kind $j$, which for a sensor fault includes the sensor, an onset day $\tau$ and an amplitude $a$, and '
              r'it adds $a\,\mathbf{f}_{j,\tau}$ to $\mathbf{y}$. The kinds are of two families. An extreme event '
              r'of the aquifer is a jump of a state of the aquifer between the readings of days $\tau-1$ and '
              r'$\tau$: a storm surge is a jump of a sea level $\eta_{\mathrm{s}}$ that decays with the time constant $\tau_s$ of '
              r'the storm, a drought is a step $r$ of the recharge, and a new abstraction is a step of $E$. Its '
              r'signature on day $k$ is'))
    add(('eq', 'eventsig', r'\mathbf{f}_{j,\tau,k}=\mathbf{H}\mathbf{F}^{\,k-\tau+1}\mathbf{e}_j\quad(k\ge\tau),'
                           r'\qquad \mathbf{f}_{j,\tau,k}=\mathbf{0}\quad(k<\tau),'))
    add(('p', r'where $\mathbf{e}_j$ is the unit vector of the jumping state. A sensor fault changes the readings of '
              r'one sensor $i$ and not the aquifer: a spike adds $a$ to the reading of day $\tau$ only, an offset '
              r'adds $a$ to every reading from day $\tau$ on, and a drift adds $a\,(k-\tau+1)\Delta t$ on day '
              r'$k\ge\tau$, with $\Delta t$ one day. An offset is a jump of a datum $b_i$ that the sensor adds to '
              r'its readings, and a drift is a jump of its rate $d_i=\dot b_i$, so both can also be written as jumps '
              r'of states appended to $\mathbf{x}$; in the normal model these states, like $\eta_{\mathrm{s}}$ and $r$, are zero '
              r'with zero variance. Only the spike is not a jump of a state. The collection of all signatures '
              r'$\mathbf{f}_{j,\tau}$ in a window is the dictionary of the network. Its whitened signatures and their '
              r'information are'))
    add(('eq', 'white', r'\mathbf{u}_{j,\tau}=\mathbf{L}^{-1}\mathbf{f}_{j,\tau},\qquad '
                        r'q_{j,\tau}=\|\mathbf{u}_{j,\tau}\|^2=\mathbf{f}_{j,\tau}^{\top}\boldsymbol{\Sigma}^{-1}'
                        r'\mathbf{f}_{j,\tau},\qquad z_{j,\tau}=\mathbf{u}_{j,\tau}^{\top}\mathbf{r},\qquad '
                        r'\cos\psi=\frac{|\mathbf{u}^{\top}\mathbf{v}|}{\|\mathbf{u}\|\,\|\mathbf{v}\|},'))
    add(('p', r'and the angle $\psi\in[0,\pi/2]$ between two whitened signatures $\mathbf{u}$ and $\mathbf{v}$ '
              r'measures how alike two anomalies look once the normal variability of the aquifer is taken into '
              r'account. The prior of the triage is that anomalies of kind $j$ start as a Poisson process of rate '
              r'$\lambda_j$ a year (for each sensor in the case of faults), that a reading spikes with probability '
              r'$p_{\mathrm{sp}}$, and that the amplitude of kind $j$ is $N(0,s_j^2)$. The analyst cares about '
              r'goals, linear functionals $\gamma=\mathbf{v}^{\top}\mathbf{x}_k$ of the state: the head near the '
              r'sea, the sea level, the recharge anomaly $\zeta+r$ and the abstraction $E$.'))
    return B
