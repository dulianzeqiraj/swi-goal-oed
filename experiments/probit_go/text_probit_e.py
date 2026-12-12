"""PROBIT-GO article, part E: discussion, conclusions, declarations, Appendix A (notation) and the references. The
field module, when present, adds a paragraph to the discussion and to the conclusions and replaces the data
statement."""
import os
from math import erf, sqrt

from probit_common import cite, cite_t, f, pc, sci


EN = '–'


def th(x):
    """Integer with a no-break space between thousands from 10 000 on."""
    s = f'{int(round(x)):d}'
    return s if len(s) < 5 else s[:-3] + ' ' + s[-3:]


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
    P = R['par']
    X8 = R['compare']['X']
    i8 = {n: k for k, n in enumerate(X8['names'])}
    ie, idr, ic, ik = i8['exact'], i8['dropped'], i8['clipped'], i8['EnKF']
    I4 = R['info']['X2']
    jS = I4['names'].index('S')
    t_ex, t_lab, t_sw = (I4['types'].index(k) for k in ('exact', 'laboratory', 'switch 250 mg/L'))
    S3 = R['screen']['X3']

    # ------------------------------------------------------------------------------------------- Discussion
    add(('h', '#. Discussion <<s_disc>>'))
    add(('h2', '#. What the statements add'))
    add(('p', r'The innovation of PROBIT-GO is to put the transform where the physics is. The probit has long been '
              r'used to make a fraction Gaussian, and Gaussian anamorphosis ' +
              cite('bertino2003', 'simon2009', 'zhou2011') + r' does the same with an empirical transform. Both '
              r'transform the measured value. Theorem 2 transforms the value through the screen: the function '
              r'$T=\bar f^{-1}$ depends on the length of the screen, on its inflow weights and on the width of the '
              r'mixing zone, and it makes a pumped sample an exact linear reading of the depth of the mixing zone '
              r'at the well. Without it, a sample of a supply well is either read at the centre of the screen, '
              r'which in the test aquifer put the mixing zone ' + f(-S3['bias'][1], 1) + r' m too shallow and never '
              r'covered it, or with a moment-matched width, which covered it in ' + pc(S3['cover'][2], 0) +
              r' of the cases. The error of the analysis then decides, sample by sample, whether the transformed '
              r'value is a reading or only an event (Proposition 1), and the events are kept exactly '
              r'(Theorem 1). Each step is elementary; together they remove every substitution from the '
              r'assimilation of chloride.'))
    add(('p', r'Table {{tbmethods}} sets the method beside those it builds on or replaces, as they would be applied '
              r'to chloride samples of the mixing zone. No single earlier method treats the four difficulties of '
              r'such data together: censoring, classes and switches, long screens, and the comparison of '
              r'hyperparameters and screens; and none gives the worth of a report for a goal in closed form.'))
    mrows = [
        ['Substitution or clipping ' + cite('helsel2006'), 'Biased (Prop. 2)', 'Read at a value',
         'Centre or effective width', 'No', 'No', 'Kalman filter'],
        ['Dropping the events', 'Biased (Prop. 2)', 'Lost', 'Centre or effective width', 'No', 'No',
         'Kalman filter'],
        ['Data augmentation ' + cite('chib1992', 'albert1993'), 'Exact by sampling', 'Exact by sampling',
         'Not addressed', 'Further sampling', 'No', 'Batch'],
        ['Gaussian anamorphosis ' + cite('bertino2003', 'simon2009', 'zhou2011'), 'Approximate',
         'Approximate', 'Transform of the value', 'No', 'No', 'Ensemble'],
        ['Tobit Kalman filter ' + cite('allik2016'), 'Moment matching', 'Not addressed', 'Not addressed', 'No',
         'No', 'Approximate'],
        ['Unified skew-normal probit ' + cite('durante2019'), 'Exact, binary events', 'Binary events',
         'Not addressed', 'Closed form', 'No', 'Static'],
        ['PROBIT-GO', 'Exact (Th. 1)', 'Exact (Th. 2)', 'Exact (Th. 2)', 'Exact (Prop. 3)', 'Closed form (Th. 3)',
         'Exact (Th. 5)'],
    ]
    add(('cap', r'Table {{tbmethods}}. Methods for chloride samples of the mixing zone: how each treats censored '
                r'values, classes and switches, long screens, the evidence of hyperparameters and screens, the worth '
                r'of a report for a goal, and monitoring over time. Entries describe the methods as cited and as '
                r'they would be applied here; several have extensions that are not considered.'))
    add(('table', ['Method', 'Censored', 'Classes', 'Screens', 'Evidence', 'Worth', 'Over time'], mrows,
         [3.9, 2.2, 2.0, 2.2, 1.9, 1.9, 1.9], 8.5))
    add(('p', r'Theorem 1 is the unified skew-normal structure of ' + cite_t('arellano2006') + r' and of the '
              r'probit posterior of ' + cite_t('durante2019') + r', written for a state-space model with readings '
              r'and events of different samples; the Tobit model ' + cite('tobin1958') + r' and its Bayesian '
              r'treatment by data augmentation ' + cite('chib1992', 'albert1993') + r' are special cases. What '
              r'it adds for hydrogeology is the goal: Eq. [[goalcdf]] gives the probability that a supply well '
              r'exceeds a limit as a ratio of two box probabilities, with no sampling of the state. The Tobit '
              r'Kalman filter ' + cite('allik2016') + r' approximates the same law by moment matching after every '
              r'step; Theorem 5 says when this is safe, because old events lose their influence geometrically, '
              r'and E8 found it close to the exact filter in the test aquifer, where the influence halves with '
              r'every campaign.'))
    add(('p', r'Theorem 3 brings the worth of a report into design. Criteria for linear Gaussian goals ' +
              cite('lindley1956', 'chaloner1995', 'attia2018') + r' rank a sample by $\beta^{2}$, how much its '
              r'place and time say about the goal. The factor $\Psi$ says how much of that a given report keeps. '
              r'A switch can never keep more than $2/\pi$, and only when its threshold sits at the median of the '
              r'predictive law of the sample; a conductivity alarm set at the drinking-water limit, far from the '
              r'mixing zone, keeps little: at the supply well of the test aquifer $\Psi=' +
              f(I4['psi'][jS][t_sw], 2) + r'$, so a switch reduced the standard deviation of the goal to ' +
              f(sqrt(I4['EV'][jS][t_sw]), 2) + r' m where a laboratory analysis reached ' +
              f(sqrt(I4['EV'][jS][t_lab]), 2) + r' m and an exact reading ' + f(sqrt(I4['EV'][jS][t_ex]), 2) +
              r' m. Classes follow the quantisation bounds of ' + cite_t('max1960') + r' and ' +
              cite_t('lloyd1982') + r'; Sampford\'s inequality ' + cite('sampford1953') + r' gives the bound for '
              r'one threshold. Proposition 2 and E5 show what is lost in practice: a dropped event moves the '
              r'mixing zone towards the prior by an amount that, for the censored sample, grows as censoring becomes '
              r'rare and, averaged over all samples, is largest when half are censored, and a '
              r'clipped event moves it towards the limit and claims a precision it does not have, which is what '
              + cite_t('helsel2006') + r' found for substitution in environmental records.'))
    add(('p', r'Theorem 4 explains why the width of the mixing zone is hard to estimate from supply wells. '
              r'Samples at one depth fix only the ratios $(z-\zeta)/w$ and $s/w$; the width becomes known only '
              r'through the prior of the depth, or through a second depth ' + cite('rothenberg1971') + r'. Long '
              r'multilevel records ' + cite('shalev2009', 'michael2017') + r' are therefore not a luxury: two '
              r'ports bracketing the mixing zone identify its width, and the evidence of Proposition 3 then gives '
              r'its posterior, together with that of the roughness and, when it has been lost, of the screen of a '
              r'well.'))
    if FT:
        add(('p', FT.disc(R)))
    add(('h2', '#. Limits'))
    E9 = R['profile']
    X9 = E9['X2']
    assert X9['right'][0][0] > 0.5 and X9['right'][1][0] > 0.5 and max(X9['strong'][0][2], X9['strong'][1][2]) == 0
    assert max(E9['maxin']) > P['s'] and max(abs(x) for x in E9['atlim']) < P['s']
    add(('p', r'The error-function profile is a model. The statements hold for any profile with a bounded, '
              r'continuous and positive density (Section <<s_setting>>); only Lemma 1(a)' + '–' + r'(c), '
              r'Theorem 2(iii) and the numbers use the error function. What the choice costs was measured in E9: '
              r'when the pore water follows a logistic profile with the same standard deviation and the '
              r'transform is built on the error function, the transformed depth is wrong by at most ' +
              f(E9['maxin'][0], 2) + r' m inside the window of a port and ' + f(E9['maxin'][1], 2) + r' m inside '
              r'that of the screen of the supply well, against a roughness of ' + f(P['s'], 0) + r' m, and by ' +
              f(abs(E9['atlim'][0]), 2) + r' and ' + f(abs(E9['atlim'][1]), 2) + r' m at the depth where the '
              r'sample holds 250 mg/L (Fig. {{fexample}}b). The error sits in the tails of the profile (Appendix C.7), the '
              r'region that a long saline tail from mass transfer or from an old transgression ' + cite('lu2009') +
              r' would also change; a narrower window keeps the readings where the two profiles agree, and the '
              r'shape of the profile can be put among the hyperparameters of Proposition 3 and judged by its '
              r'evidence. E9 tried this for a multilevel well with ports every 10 m from 10 to 50 m, its values '
              r'sorted by windows fixed before the data: the evidence favoured the true profile in ' +
              pc(X9['right'][0][0], 0) + r' of ' + str(int(X9['ntw'])) + r' twins drawn with the error function '
              r'and in ' + pc(X9['right'][1][0], 0) + r' of those drawn with the logistic profile, but with a Bayes '
              r'factor above 10 only in ' + pc(X9['strong'][0][0], 0) + r' and ' + pc(X9['strong'][1][0], 0) +
              r', and a single port at the centre of the zone never reached that factor. The shape is learnt '
              r'slowly, from several wells and campaigns. The roughness is a rigid shift of '
              r'the whole profile, independent between samples; upconing under a pumping well is better written '
              r'as a dependence of $u$ on the pumping rate, which stays linear if the rate is known. The inflow '
              r'weights of a screen are rarely known; Lemma 1 covers any of them, and a flowmeter log ' +
              cite('church1996') + r' fixes them, but without one they are a hyperparameter of Proposition 3. '
              r'The error of the analysis is carried to first order, which is what the window is for: outside '
              r'it, the first-order error is not trusted and the value is an event.'))
    add(('p', r'The state is linear and Gaussian. Sharp-interface and variable-density models are not ' +
              cite('strack1976', 'werner2013') + r'; their linearisation about a mean state, or an ensemble that '
              r'supplies $m$ and $S$, is what Theorem 1 needs, and the theorem then is exact for the linearised '
              r'model, not for the aquifer. The windows of Proposition 3 must not depend on the hyperparameters, '
              r'so they are fixed in fractions at a reference width and roughness; a poor reference makes the '
              r'events coarser but leaves them exact. Finally, the number of events carried by the exact filter '
              r'grows with the network: the test aquifer needed at most ' + str(int(X8['qmax'])) + r' at a time, '
              r'and Theorem 5 and Lemma 3 bound what folding and pruning cost, but a network of hundreds of '
              r'samples a campaign would need the windowed filter, whose error E7 measured.'))
    add(('h2', '#. Consequences for monitoring'))
    for t in (
            r'Report every value with its reporting limits, and keep values below and above them as events; never '
            r'substitute them. In E8, dropping events raised the root mean square error of the depth at the '
            r'supply well from ' + f(X8['rmse'][ie], 2) + r' to ' + f(X8['rmse'][idr], 2) + r' m and clipping '
            r'them lowered the coverage of the 90% interval to ' + f(X8['cover'][ic], 2) + r'.',
            r'Use the screen transform for pumped samples. The length and the inflow weights of the screen belong '
            r'to the model of the measurement, and the plain probit of a screen is not linear.',
            r'Decide per sample whether a value is a reading or an event from the window $\tau\le\kappa s$. The '
            r'window is computed once per screen and laboratory; inside it a value loses at most a share '
            r'$\kappa^{2}/(1+\kappa^{2})$ of the information of an exact reading.',
            r'Rank candidate samples by $\beta^{2}\Psi$ before a campaign: a port far from the mixing zone is worth '
            r'nothing as an analysis even when its exact reading would be valuable, and a switch should be set '
            r'near the median of the predictive chloride, not at a regulatory limit.',
            r'Sample at least two depths of a multilevel well to learn the width of the mixing zone; and when the '
            r'screen of an old well is uncertain, compare the candidates by their evidence.'):
        add(('b', t))
    XE = R['example']
    add(('p', r'Table {{tbguide}} collects these rules: for each kind of report, how it enters the posterior, the '
              r'statement that makes it exact, the share of the information of a reading that it keeps at the '
              r'supply well of the test aquifer (Appendix B), and what has to be recorded with it.'))
    gr = [['Value inside its window', r'Reading $T(f_o)$, noise $s^{2}+\tau^{2}$', 'Theorem 2(i), Prop. 1(ii)',
           f(XE['psi'][0], 2) + ' (with the limits)', 'Screen, inflow, end-members, error of the laboratory'],
          ['Value outside its window', r'Event with a margin of $2\sigma_f$', 'Prop. 1(iii)', '', 'As above'],
          ['"< L₁" or "> L₂"', 'Event at the limit', 'Prop. 1(iii)', '', 'Reporting limits'],
          ['Class of a map or profile', r'Event $T(b)\le u\le T(a)$', 'Theorem 2(ii)', f(XE['psi'][1], 2) +
           ' (five classes)', 'Edges of the classes, screen'],
          ['Switch or alarm', 'One-sided event', 'Theorem 2(ii), Cor. 2(a)', f(XE['psi'][2], 2) +
           ' (at 250 mg/L); at most 2/π', 'Threshold, time'],
          ['Analysis of a well of unknown screen', 'Reading or event under each candidate screen', 'Prop. 3', '',
           'The candidate screens']]
    add(('cap', r'Table {{tbguide}}. How each kind of report enters PROBIT-GO; Ψ is the share of the information of '
                r'an exact reading that the report keeps, for one sample of the supply well of the test aquifer.'))
    add(('table', ['Report', 'Enters as', 'Statement', 'Ψ', 'Record with it'], gr, [3.6, 3.9, 2.8, 2.6, 3.6], 9.5))

    # ------------------------------------------------------------------------------------------- Conclusions
    add(('h', '#. Conclusions <<s_concl>>'))
    add(('p', r'A chloride sample of the mixing zone of a coastal aquifer can be assimilated exactly. The screen '
              r'transform makes the seawater fraction of any screen a linear Gaussian reading of the depth of the '
              r'mixing zone; a laboratory window decides when a measured value is such a reading and when it is '
              r'only an event; and the events, whether censored values, classes or switches, enter a posterior '
              r'whose moments, evidence and goal probabilities are ratios of box probabilities of a multivariate '
              r'normal law. The worth of every kind of report for a goal has a closed form whose factor $\Psi$ is '
              r'at most $2/\pi$ for a switch. Dropping and clipping censored samples have biases that do not '
              r'average out; the width of the mixing zone needs samples at two depths; and over time the exact '
              r'filter forgets old events geometrically, which makes moment matching safe once events are a few '
              r'campaigns old. On a synthetic aquifer of ' + str(R['sys']['N']) + r' states sampled for three '
              r'years, the exact filter had a root mean square error of ' + f(X8['rmse'][ie], 2) + r' m for the '
              r'depth at the supply well, against ' + f(X8['rmse'][idr], 2) + r', ' + f(X8['rmse'][ic], 2) +
              r' and ' + f(X8['rmse'][ik], 2) + r' m for dropped events, clipped events and an ensemble Kalman '
              r'filter, and its 90% intervals covered the truth ' + pc(X8['cover'][ie], 0) + r' of the time, '
              r'against ' + pc(X8['cover'][ic], 0) + r' and ' + pc(X8['cover'][ik], 0) + r' for the last two.' +
              (' ' + FT.concl(R) if FT else '')))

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
         'The MATLAB code of this paper, the synthetic results and the scripts that write every number of the text '
         'are available at [https://github.com/dulianzeqiraj/probit-go](https://github.com/dulianzeqiraj/probit-go) ' +
         cite('code') + '. No field data were used.'))
    add(('h', 'Acknowledgements'))
    add(('p', (FT.ACK + ' ' if FT else '') + '==Author to complete.=='))
    add(('h', 'Funding'))
    add(('p', '==Author to confirm:== This research did not receive any specific grant from funding agencies in the '
              'public, commercial, or not-for-profit sectors.'))

    # ------------------------------------------------------------------------------------------- Appendix A
    add(('h', 'Appendix A. Notation'))
    add(('p', r'Depths are positive downward and in metres; chloride is in mg/L. Table {{notation}} lists the '
              r'symbols in the order in which they appear. $\Phi$ and $\phi$ are the standard normal distribution '
              r'and density functions, $\Phi_2$ the bivariate one, and $\Pi(\mathrm{lo},\mathrm{hi};\mu,\Sigma)$ '
              r'the probability of the box $[\mathrm{lo},\mathrm{hi}]$ under $\mathcal{N}(\mu,\Sigma)$.'))
    nrows = [
        [r'$z$, $\zeta$, $w$', 'Depth; depth of the centre of the mixing zone; its width', 'Eq. [[profile]]'],
        [r'$c(z)$, $\Xi$, $\xi$', 'Seawater fraction of the pore water; a general profile and its density',
         'Eq. [[profile]], Section <<s_setting>>'],
        [r'$u$, $\nu$, $s$', 'Depth of the mixing zone seen by a sample; roughness; its standard deviation',
         'Eq. [[rough]]'],
        [r'$q(z)$, $z_1$, $z_2$, $\ell$, $\sigma_q$', 'Inflow weights of a screen; its ends and length; spread of '
                                                       'Gaussian weights', 'Eq. [[fbar]]'],
        [r'$\bar f(u)$, $f$', 'Seawater fraction of the sample', 'Eq. [[fbar]]'],
        [r'$C_f$, $C_s$, $\Delta C$, $C_o$, $\epsilon_C$, $f_o$', 'End-members and their difference; measured '
                                                    'chloride, its error and the measured fraction', 'Eq. [[Co]]'],
        [r'$r_{\mathrm{rel}}$, $r_{\mathrm{abs}}$, $\sigma_{C_f}$, $\sigma_{C_s}$, $\sigma_f$',
         'Errors of the analysis and of the end-members; error of the measured fraction', 'Eq. [[sdf]]'],
        [r'$L_1$, $L_2$', 'Reporting limits of the laboratory', 'Section <<s_setting>>'],
        [r'$x_k$, $n$, $F$, $\omega_k$, $Q$', 'State and its dimension; transition; process noise and its '
                                                'covariance', 'Eq. [[dyn]]'],
        [r'$y_k$, $H_k$, $\upsilon_k$, $R_k$', 'Readings; observation matrix; observation noise and its covariance',
         'Eq. [[dyn]]'],
        [r'$\bar z_j$, $e_j$, $g_i$', 'Mean depth of the mixing zone at place $j$; its unit vector; that of '
                                      'sample $i$', 'Section <<s_setting>>'],
        [r'$\gamma$, $v$, $\sigma_\varepsilon$', 'A linear goal; its vector; its own noise',
         'Section <<s_setting>>'],
        [r'$V$, $d$, $G$, $\eta$, $T_\eta$', 'Latent values of the events and their number; their matrix; their '
                                             'noise and its covariance', 'Theorem 1'],
        [r'$\mathrm{lo}$, $\mathrm{hi}$, $D$', 'Bounds of the events; the data', 'Theorem 1'],
        [r'$m$, $S$, $\mathcal{K}$, $\Sigma_V$, $B$', 'Moments after the readings; gain; covariance of the latent '
                                                     'values; their regression on the state', 'Eq. [[kalman]]'],
        [r'$W$', 'Gaussian part of the posterior', 'Eq. [[repr]]'],
        [r'$a^{-}$, $a^{+}$, $\mathcal{Z}$, $\rho_{\gamma V}$', 'Standardised bounds of one event; its probability; '
                                                               'correlation of a goal with its latent value',
         'Corollary 1'],
        [r'$\mathcal{G}$', 'Integrated profile of a box screen', 'Eq. [[box]]'],
        [r'$T=\bar f^{-1}$, $\varrho$', 'Screen transform; plain probit of the screen average', 'Theorem 2'],
        [r'$J$, $\tau(f)$', 'Slope of the screen average at $T(f)$; transformed error of the analysis',
         'Eq. [[tau]]'],
        [r'$\kappa$, $\mathcal{W}_\kappa$', 'Share of the roughness allowed to $\tau$; window', 'Proposition 1'],
        [r'$\beta$, $\sigma_u$, $Z$, $\Psi$', 'Weight of a sample for a goal; predictive standard deviation of '
                                              '$u$; standardised latent value; share of information kept by a report',
         'Theorem 3'],
        [r'$\lambda(a)$', r'Inverse Mills ratio $\phi(a)/\Phi(-a)$', 'Corollary 2, Proposition 2'],
        [r'$\rho^{2}$, $b_{\mathrm{clip}}$', 'Share of the predictive variance due to the state; bias of '
                                             'clipping', 'Proposition 2'],
        [r'$\theta_1$, $\theta_2$', r'$(z_0-\zeta)/w$ and $s/w$', 'Theorem 4'],
        [r'$\vartheta$', 'Hyperparameters', 'Proposition 3'],
        [r'$k_i$, $d_k$, $\hat\mu_k$, $\Gamma_k$', 'Campaign of event $i$; number of events up to $t_k$; mean '
                                                   'and covariance of the state and the latent values', 'Theorem 5'],
        [r'$O$, $\bar O$, $L$, $b_O$', 'Old and recent events; age of folding in campaigns; weights of the old '
                                       'latent values', 'Theorem 5'],
        [r'$\mathcal{A}(k,k^{\prime})$, $\mathcal{K}_l$, $c_{\mathcal{A}}$, $\chi$', 'Transition of the filter; '
                                                                                   'gain; constants of its '
                                                                                   'exponential stability',
         'Theorem 5'],
        [r'$\epsilon_j$', 'Pruning thresholds', 'Lemma 3'],
        [r'$\Lambda$, $\mathbf{h}$, $\varsigma_i$, $M$, $r$', r'Cholesky factor of $\Sigma_V$; point of the unit '
                                                             'cube; standardised variable; points; shifts',
         'Section <<s_comp>>'],
    ]
    add(('cap', 'Table {{notation}}. Notation.'))
    add(('table', ['Symbol', 'Meaning', 'Defined in'], nrows, [4.6, 8.6, 3.4], 9.5))

    # ------------------------------------------------------------------------------------------- Appendix B
    X = R['example']
    rp = X['rep']
    add(('h', 'Appendix B. A worked example'))
    add(('p', r'Algorithm 1 is followed here for one sample of the supply well of the test aquifer of Section '
              r'<<s_verif>>. Before the sample, the depth of the centre of the mixing zone at the well has the '
              r'Gaussian law $\mathcal{N}(' + f(X['m0'], 1) + r',\,' + f(X['sd0'], 2) + r'^{2})$ in metres, its '
              r'marginal at time zero; the screen runs from ' + str(int(X['screen'][0])) + r' to ' +
              str(int(X['screen'][1])) + r' m with uniform inflow, $w=' + f(X['w'], 0) + r'$ m, $s=' + f(X['s'], 0) +
              r'$ m, and the laboratory has the errors of Eq. [[sdf]] with $\kappa=' + f(X['kappa'], 1) + r'$. '
              r'Step 2 gives the window: fractions from ' + sci(X['Wf'][0]) + r' to ' + f(X['Wf'][1], 2) + r', that '
              r'is, chloride from ' + f(X['Wc'][0], 0) + r' to ' + th(X['Wc'][1]) + r' mg/L, or depths of the mixing '
              r'zone seen by the sample from ' + f(X['Wu'][0], 1) + r' to ' + f(X['Wu'][1], 1) + r' m; the '
              r'transformed error is smallest, ' + f(X['taumin'], 3) + r' m, inside it. The sample holds 250 mg/L '
              r'when $u=T(f_{\lim})=' + f(X['Tl'], 2) + r'$ m. The same sample is now reported in five ways '
              r'(Table {{tbexample}}, Fig. {{fexample}}a).'))
    r1, r2, r3, r4, r5 = rp
    assert r1['kind'] == 'lin' and r5['kind'] == 'lin' and r2['kind'] == 'box'
    assert r5['y'] - r1['y'] > 1.0 and r1['pex'] > 10 * r5['pex']
    for b in (
            r'A laboratory value of 120 mg/L, $f_o=' + sci(X['fo120'], 2)[1:-1] + r'$, inside the window. Step 3 makes it the '
            r'reading $T(f_o)=' + f(r1['y'], 2) + r'$ m with the transformed error $\tau=' + f(X['tau120'], 3) +
            r'$ m, and the Kalman update of Step 4 places the mixing zone at ' + f(r1['mean'], 2) + r' m with the '
            r'standard deviation ' + f(r1['sd'], 2) + r' m; the probability that the next pumped sample exceeds '
            r'250 mg/L is ' + f(r1['pex'], 3) + r'.',
            r'A report "$<50$ mg/L". The rule of Proposition 1(iii) gives the event $u\ge T(f(50)+2\sigma_f)=' +
            f(r2['lo'], 2) + r'$ m, and Corollary 1 gives ' + f(r2['mean'], 2) + r' m, the standard deviation ' +
            f(r2['sd'], 2) + r' m and the probability ' + f(r2['pex'], 4) + r'.',
            r'A class of 200' + '–' + r'300 mg/L. Theorem 2(ii) gives the event $' + f(r3['lo'], 2) + r'\le u\le' +
            f(r3['hi'], 2) + r'$ m, and Corollary 1 gives ' + f(r3['mean'], 2) + r' m, ' + f(r3['sd'], 2) +
            r' m and ' + f(r3['pex'], 3) + r'.',
            r'A switch reporting more than 250 mg/L: the event $u\le' + f(r4['hi'], 2) + r'$ m, with ' +
            f(r4['mean'], 2) + r' m, ' + f(r4['sd'], 2) + r' m and ' + f(r4['pex'], 3) + r'.',
            r'The value of the first report read as practice reads it: the plain probit of a point at the centre '
            r'of the screen, ' + f(X['zc'], 0) + r' m, with the moment-matched width ' + f(X['wm'], 2) + r' m. It '
            r'gives the reading ' + f(r5['y'], 2) + r' m, ' + f(r5['y'] - r1['y'], 2) + r' m deeper than the screen '
            r'transform, the posterior ' + f(r5['mean'], 2) + r' m and the probability ' + f(r5['pex'], 4) + r', ' +
            f(r1['pex'] / r5['pex'], 0) + r' times smaller than that of the same analysis read exactly.'):
        add(('b', b))
    mcd = max(abs(r['mc'][0] - r['mean']) for r in rp if r['kind'] == 'box')
    mcp = max(abs(r['mc'][2] - r['pex']) for r in rp if r['kind'] == 'box')
    assert mcd < 0.01 and mcp < 0.003
    sd0, su = X['sd0'], X['su']
    p0 = 0.5 * (1 + erf((X['Tl'] - X['m0']) / sqrt(sd0 ** 2 + X['s'] ** 2) / sqrt(2)))
    add(('p', r'A Monte Carlo check with ' + th(4e6) + r' draws from the prior, kept when they satisfy the event, '
              r'reproduces the three posterior means within ' + f(mcd, 3) + r' m and the three probabilities within ' +
              f(mcp, 4) + r'. Before the sample, the prior gives the probability ' + f(p0, 3) + r' that the next '
              r'pumped sample exceeds 250 mg/L. Theorem 3 ranks the reporting schemes before the sample is taken: '
              r'with the goal $\zeta$ itself, $\beta^{2}=\sigma^{4}/\sigma_u^{2}$, $\sigma_u=' + f(su, 2) + r'$ m, '
              r'an exact reading would leave the expected posterior standard deviation ' + f(X['esd1'], 2) +
              r' m; a laboratory analysis, whose window is cut by the reporting limits, keeps $\Psi=' +
              f(X['psi'][0], 3) + r'$ and leaves ' + f(X['esd'][0], 2) + r' m; the five classes of 1999 keep $\Psi=' +
              f(X['psi'][1], 3) + r'$ and leave ' + f(X['esd'][1], 2) + r' m; and the switch at 250 mg/L keeps $\Psi=' +
              f(X['psi'][2], 3) + r'$ and leaves ' + f(X['esd'][2], 2) + r' m. The class that was reported above '
              r'happens to be narrow and informative; on average, classes are worth about half of a value.'))
    rows = [['Prior', '' + EN, '' + EN, f(X['m0'], 2), f(sd0, 2), f(p0, 3)]]
    lab = ['120 mg/L', '< 50 mg/L', 'Class 200' + EN + '300 mg/L', 'Switch > 250 mg/L', '120 mg/L, plain probit']
    for k, r in enumerate(rp):
        if r['kind'] == 'lin':
            ent, val = 'Reading', f(r['y'], 2) + ' (sd ' + f(sqrt(X['s'] ** 2 + r['r']), 2) + ')'
        else:
            lo = '' if r['lo'] is None else f(r['lo'], 2)
            hi = '' if r['hi'] is None else f(r['hi'], 2)
            ent = 'Event'
            val = ('u ≥ ' + lo) if not hi else (('u ≤ ' + hi) if not lo else (lo + ' ≤ u ≤ ' + hi))
        rows.append([lab[k], ent, val, f(r['mean'], 2), f(r['sd'], 2), f(r['pex'], 4 if r['pex'] < 0.01 else 3)])
    add(('cap', r'Table {{tbexample}}. One sample of the supply well of the test aquifer reported in five ways: how '
                r'the report enters (Algorithm 1, step 3), the reading with its standard deviation or the event '
                r'(depth $u$ in m), the posterior mean and standard deviation of the depth of the mixing zone (m), '
                r'and the probability that the next pumped sample exceeds 250 mg/L.'))
    add(('table', ['Report', 'Enters as', 'Reading or event (m)', 'Mean', 'sd', 'Pr{> 250}'], rows,
         [4.2, 1.9, 4.2, 1.6, 1.4, 2.1], 9.5))
    add(('img', 'fexample', 16.5))
    add(('cap', r'Fig. {{fexample}}. The worked example (Appendix B) and the shape of the profile (E9). (a) Prior law of the depth of the mixing zone at '
                r'the supply well and its posterior laws after one sample reported as a laboratory value of '
                r'120 mg/L, as "< 50 mg/L", as the class 200' + '–' + r'300 mg/L, as a switch above 250 mg/L, and as '
                r'the value of 120 mg/L read by the plain probit; the vertical line is the depth at which the sample '
                r'holds 250 mg/L. (b) Experiment E9: error of the transformed depth, $T(\bar f_L(u))-u$, when the '
                r'pore water follows a logistic profile with the standard deviation $w$ and $T$ is built on the '
                r'error function, for a port at 20 m and the screen of the supply well; bars: windows of '
                r'Proposition 1; shaded: within one roughness.'))

    # ------------------------------------------------------------------------------------------- Appendix C
    add(('h', 'Appendix C. Auxiliary derivations'))
    add(('p', r'C.1. The error of the measured fraction. Let the analysis be $C_o=C+\epsilon_C$ and the end-members '
              r'used for the conversion $\hat C_f=C_f+e_f$ and $\hat C_s=C_s+e_s$, with independent zero-mean errors '
              r'of variances $r_{\mathrm{rel}}^{2}C^{2}+r_{\mathrm{abs}}^{2}$, $\sigma_{C_f}^{2}$ and '
              r'$\sigma_{C_s}^{2}$. Then'))
    add(('eq', 'dfo', r'f_o=\frac{C-C_f+\epsilon_C-e_f}{\Delta C+e_s-e_f},\qquad '
                      r'\frac{\partial f_o}{\partial\epsilon_C}=\frac{1}{\Delta C},\quad '
                      r'\frac{\partial f_o}{\partial e_f}=-\frac{1-f}{\Delta C},\quad '
                      r'\frac{\partial f_o}{\partial e_s}=-\frac{f}{\Delta C},'))
    add(('p', r'with the derivatives taken at zero errors and $f=(C-C_f)/\Delta C$; the variance of the linear '
              r'term is the square of Eq. [[sdf]]. The errors $e_f$ and $e_s$ are shared by every analysis '
              r'converted with the same end-members, which is the approximation noted after Proposition 3.'))
    add(('p', r'C.2. The goal at a point of the sampler. By Theorem 1(i), given the latent values $V$ the state is '
              r'Gaussian with the mean $m+B(V-Gm)$ and the covariance $S-BGS$, so a linear goal has'))
    add(('eq', 'goalpt', r'\Pr\{\gamma\le t\mid D,V\}=\Phi\Bigg(\frac{t-v^{\top}m-v^{\top}B(V-Gm)}'
                         r'{\big(v^{\top}(S-BGS)v+\sigma_\varepsilon^{2}\big)^{1/2}}\Bigg).'))
    add(('p', r'Averaging Eq. [[goalpt]] over the weighted points of the sampler of Section <<s_comp>> gives '
              r'$\Pr\{\gamma\le t\mid D\}$ as a weighted mean of normal distribution functions, smooth in $t$, '
              r'without sampling the state; this is how the goal distributions of Section <<s_verif>> were drawn, '
              r'and Eq. [[goalcdf]] checks them.'))
    add(('p', r'C.3. The weight of the separation of variables. Write $V=Gm+\Lambda\varsigma$ with the lower '
              r'triangular $\Lambda$ and a standard normal vector $\varsigma$. The box $\mathrm{lo}\le V\le'
              r'\mathrm{hi}$ is the set of $\varsigma$ with $a_i^{-}\le\varsigma_i\le a_i^{+}$ for every $i$, where '
              r'$a_i^{-}=(\mathrm{lo}_i-o_i)/\Lambda_{ii}$, $a_i^{+}=(\mathrm{hi}_i-o_i)/\Lambda_{ii}$ and '
              r'$o_i=(Gm)_i+\sum_{j<i}\Lambda_{ij}\varsigma_j$ depend only on the earlier components. Integrating '
              r'the last component first,'))
    add(('eq', 'genzw', r'\Pi(\mathrm{lo},\mathrm{hi};Gm,\Sigma_V)=\int\prod_{i}\mathbf{1}\{a_i^{-}\le\varsigma_i'
                        r'\le a_i^{+}\}\,\phi(\varsigma_i)\,\mathrm{d}\varsigma=\mathrm{E}\Big[\prod_{i}\big('
                        r'\Phi(a_i^{+})-\Phi(a_i^{-})\big)\Big],'))
    add(('p', r'where the expectation is over $\varsigma_i$ drawn in turn from the standard normal law truncated '
              r'to $[a_i^{-},a_i^{+}]$, which is what $\varsigma_i=\Phi^{-1}(\Phi(a_i^{-})+h_i(\Phi(a_i^{+})-'
              r'\Phi(a_i^{-})))$ does for a uniform $h_i$: each inner integral equals its normalising constant '
              r'times the conditional expectation of what remains. The weight is therefore unbiased for the box '
              r'probability, and the weighted points give unbiased numerators and consistent ratios for the moments '
              r'of the truncated law; the lattice replaces the uniform draws by a randomly shifted rule, which '
              r'keeps the unbiasedness for each shift ' + cite('genz2009') + r'.'))
    add(('p', r'C.4. The value of a sample with the hyperparameters integrated. Let $\vartheta$ take the values '
              r'$\vartheta_1,\dots,\vartheta_{n_\vartheta}$ with posterior weights $\pi_g\propto p(\vartheta_g)\,'
              r'p(D\mid\vartheta_g)$ from Proposition 3, and let $\mathcal{R}$ be the report of a candidate sample. '
              r'Bayes’ rule gives the new weights'))
    add(('eq', 'prepost', r'\pi_g(\mathcal{R})\propto\pi_g\,\frac{p(D,\mathcal{R}\mid\vartheta_g)}{p(D\mid'
                          r'\vartheta_g)},\qquad \mathrm{Var}(\gamma\mid D,\mathcal{R})=\sum_g\pi_g(\mathcal{R})\,'
                          r'V_g(\mathcal{R})+\sum_g\pi_g(\mathcal{R})\big(M_g(\mathcal{R})-\bar M(\mathcal{R})\big)^{2},'))
    add(('p', r'a ratio of two evidences of Proposition 3, which needs the partition into readings and events to '
              r'be fixed for both, and the law of total variance with $M_g$ and $V_g$ the posterior mean and '
              r'variance of the goal under $\vartheta_g$ and $\bar M=\sum_g\pi_gM_g$. The expected posterior '
              r'variance $\mathrm{E}_{\mathcal{R}}\mathrm{Var}(\gamma\mid D,\mathcal{R})$ is estimated by drawing '
              r'$\vartheta$ from its weights, the state from its exact posterior under $\vartheta$, and the report '
              r'from the state. The first sum of Eq. [[prepost]] is what Theorem 3 reduces at a fixed $\vartheta$; '
              r'the second, the spread of the goal between hyperparameters, falls only when the report moves the '
              r'weights. By Theorem 4 a sample at a depth already sampled hardly moves the weight of the width, '
              r'which is why ' + (r'the design of Section <<s_field>> ranks ' if FT else r'a design ranks ') +
              r'a second depth far above a repeated one.'))

    add(('p', r'C.5. A normal law beyond a threshold. For a standard normal $Z$ and a threshold $a$, '
              r'$\mathrm{E}[Z;Z>a]=\phi(a)$ and $\mathrm{E}[Z^{2};Z>a]=\Phi(-a)+a\phi(a)$, from $\phi^{\prime}(t)='
              r'-t\phi(t)$ and an integration by parts. Hence'))
    add(('eq', 'trunc1', r'\mathrm{E}[Z\mid Z>a]=\lambda(a),\qquad \mathrm{Var}(Z\mid Z>a)=1+a\lambda(a)-\lambda(a)^{2}'
                         r'=1-\lambda^{\prime}(a),'))
    add(('p', r'with $\lambda^{\prime}=\lambda(\lambda-a)$. Sampford’s inequality $0<\lambda^{\prime}<1$ '
              r'' + cite('sampford1953') + r' is therefore the statement that the variance of a standard normal '
              r'law beyond a threshold lies strictly between 0 and 1. With $Z=(u-\mu)/\sigma_u$ and '
              r'$a=(t-\mu)/\sigma_u$, Eq. [[trunc1]] gives the moments used in Proposition 2, and with two '
              r'half-lines it gives Corollary 2(a) and (c).'))
    X1 = R['info']['X1']
    Ks = [int(k) for k in X1['K']]
    assert Ks[0] == 2 and abs(X1['lloyd'][0] - 2 / 3.141592653589793) < 1e-5
    add(('p', r'C.6. The best classes. For edges $-\infty=t_0<t_1<\dots<t_K=\infty$ that are all coarse, '
              r'Eq. [[psi]] reads'))
    add(('eq', 'lloydpsi', r'\Psi(t_1,\dots,t_{K-1})=\sum_{k=1}^{K}\frac{\big(\phi(t_{k-1})-\phi(t_k)\big)^{2}}'
                           r'{\Phi(t_k)-\Phi(t_{k-1})}=1-\sum_{k=1}^{K}\mathrm{E}\big[(Z-c_k)^{2};\,t_{k-1}<Z\le t_k\big],'))
    add(('p', r'with $c_k=\mathrm{E}[Z\mid t_{k-1}<Z\le t_k]$: one minus the mean squared error of the quantiser '
              r'that reports $c_k$. Because each $c_k$ minimises the error of its own cell, the derivative of that '
              r'error with respect to an edge is $\phi(t_k)[(t_k-c_k)^{2}-(t_k-c_{k+1})^{2}]$, and at an interior '
              r'maximum of $\Psi$ it vanishes, so $t_k=(c_k+c_{k+1})/2$: every edge lies midway between the '
              r'conditional means of its two cells, the condition of ' + cite_t('max1960') + r' and ' +
              cite_t('lloyd1982') + r'. The iteration that moves every edge to that midpoint, started at the '
              r'quantiles of the normal law, met the condition to $10^{-14}$ in E4 and gave $\Psi=' +
              r'$, $'.join(f(x, 4) for x in X1['lloyd'][:-1]) + r'$ and $' + f(X1['lloyd'][-1], 4) + r'$ for $K=' +
              r'$, $'.join(str(k) for k in Ks[:-1]) + r'$ and $' + str(Ks[-1]) + r'$; for $K=2$ the edge is 0 and '
              r'$\Psi=2/\pi$, Corollary 2(a).'))

    # C.7: the error of a logistic profile at a port, in closed form (checks E9 X1)
    from statistics import NormalDist
    from math import exp, pi
    Nd = NormalDist()
    lgs = lambda x: 1.0 / (1.0 + exp(-pi * x / sqrt(3.0)))
    gl = lambda x: x - Nd.inv_cdf(lgs(x))
    w9, z9 = P['w'], 20.0
    assert E9['names'][0].startswith('port at 20')
    g0 = 1 - pi * sqrt(2 * pi) / (4 * sqrt(3))
    a9, b9 = 0.5, 5.0
    for _ in range(80):
        m9 = 0.5 * (a9 + b9)
        a9, b9 = (m9, b9) if gl(m9) < 0 else (a9, m9)
    x0 = 0.5 * (a9 + b9)
    gmin = max(abs(gl(x0 * k / 4000)) for k in range(1, 4000))
    xw = sorted([(z9 - E9['Wu'][0][1]) / w9, (z9 - E9['Wu'][0][0]) / w9])
    ew = max(w9 * abs(gl(xw[0])), w9 * abs(gl(xw[1])))
    assert abs(g0 + 0.1366) < 1e-3 and abs(x0 - 1.7445) < 1e-3 and abs(gmin - 0.0802) < 1e-3
    assert abs(ew - E9['maxin'][0]) < 0.05 and ew >= E9['maxin'][0]
    assert abs(gl(xw[0])) > abs(gl(xw[1]))
    add(('p', r'C.7. A logistic profile at a port. Let the pore water follow a logistic profile with the '
              r'standard deviation $w$, $c(z)=\ell((z-u)/w)$ with $\ell(x)=1/(1+e^{-\pi x/\sqrt{3}})$, while the '
              r'transform is built on the error function, $T(f)=z-w\Phi^{-1}(f)$ for a port at the depth $z$. '
              r'Then, with $x=(z-u)/w$,'))
    add(('eq', 'lgport', r'T\big(f_\ell(u)\big)-u=w\,g(x),\qquad g(x)=x-\Phi^{-1}\big(\ell(x)\big).'))
    add(('p', r'Since $\ell(-x)=1-\ell(x)$ and $\Phi^{-1}(1-p)=-\Phi^{-1}(p)$, $g$ is odd. Its slope at zero is '
              r'$g^{\prime}(0)=1-\ell^{\prime}(0)/\phi(0)=1-\pi\sqrt{2\pi}/(4\sqrt{3})=' + f(g0, 3) + r'$: the '
              r'logistic profile is steeper at its centre than the error function of the same standard deviation. '
              r'On $x>0$, $g$ has one zero, at $x_0=' + f(x0, 3) + r'$, stays within $' + f(gmin, 3) + r'$ of zero '
              r'on $|x|\le x_0$ and grows without bound beyond $x_0$, because the tails of the logistic law decay '
              r'exponentially and those of the normal law as a Gaussian, so that $\Phi^{-1}(\ell(x))$ grows only '
              r'like $\sqrt{x}$ (all three facts checked on a grid of $x$ up to 12). The error of the transformed '
              r'depth is thus a fixed function of the distance between the port and the centre of the mixing '
              r'zone counted in widths, multiplied by the width: below $' + f(gmin, 3) + r'w=' + f(gmin * w9, 2) +
              r'$ m while the port lies within $' + f(x0, 2) + r'$ widths of the centre, and $w|g(x)|$ beyond. '
              r'For the port at 20 m of E9 the window of Proposition 1 spans $x\in[' + f(xw[0], 2) + r',' +
              f(xw[1], 2) + r']$, and Eq. [[lgport]] gives ' + f(ew, 2) + r' m at its fresh edge, where E9 '
              r'found ' + f(E9['maxin'][0], 2) + r' m on its grid of 0.05 m. A wrong profile therefore costs '
              r'depth in proportion to the width, and mostly through samples of nearly fresh water far from the '
              r'centre, the samples that a narrower window of Proposition 1 leaves out.'))

    # ------------------------------------------------------------------------------------------- Appendix D
    add(('h', 'Appendix D. Reproducibility'))
    add(('p', r'Every number of Sections <<s_verif>> and <<s_disc>> and of Appendix B is read by the script that writes the text from '
              r'one file of results, so that the text and the computations cannot drift apart. The experiments are '
              r'MATLAB functions that also run in GNU Octave; they were run in GNU Octave 8.4 with one thread each, '
              r'with the seeds fixed in the scripts. Table {{tbrepro}} lists them with the statements they check '
              r'and their running times; the function pb_collect gathers their results, and pb_figs draws the '
              r'figures ' + cite('code') + r'.'))
    rr = []
    for key, scr, st in (('exact', 'pb_exp_exact', 'Theorem 1, Corollary 1'),
                         ('screen', 'pb_exp_screen', 'Lemma 1, Theorem 2'),
                         ('lab', 'pb_exp_lab', 'Lemma 2, Proposition 1'),
                         ('info', 'pb_exp_info', 'Theorem 3, Corollary 2'),
                         ('drop', 'pb_exp_drop', 'Proposition 2'),
                         ('evidence', 'pb_exp_evidence', 'Theorem 4, Proposition 3'),
                         ('filter', 'pb_exp_filter', 'Theorem 5, Lemma 3'),
                         ('compare', 'pb_exp_compare', 'All'),
                         ('profile', 'pb_exp_profile', 'Section 6.2 (shape of the profile)')):
        rr.append(['E' + str(len(rr) + 1), scr, st, f(R[key]['time'], 0)])
    rr.append(['App. B', 'pb_exp_example', 'Appendix B (worked example)', f(R['example']['time'], 0)])
    add(('cap', r'Table {{tbrepro}}. Experiments of Section <<s_verif>>, E9 and the worked example: script, statements checked and running '
                r'time (s) with one thread.'))
    add(('table', ['Exp.', 'Script', 'Statements', 'Time (s)'], rr, [1.4, 4.0, 6.0, 2.4], 9.5))
    add(('refs',))
    return B
