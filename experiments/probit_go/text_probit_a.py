"""PROBIT-GO article, part A: front matter, introduction and setting (Sections 1 and 2). The sentences on the field
site come from the field module (s['field']) when it is present."""
from probit_common import cite, cite_t

TITLE = ('Censored, classed and screen-averaged: exact assimilation of chloride samples of the mixing zone in '
         'coastal aquifers')
HIGHLIGHTS = ('Exact posterior of a mixing zone read through censored or classed chloride samples',
              'A screen transform turns a long-screen sample into an exact linear reading',
              'A laboratory window decides when a chloride value is a reading or an event',
              'Worth of an analysis, a class or a switch for a goal in closed form (2/π law)',
              'Dropped or clipped censored samples bias the mixing zone and hide alarms')
HIGHLIGHT5 = HIGHLIGHTS[-1]
KEYWORDS = ('Keywords: seawater intrusion; mixing zone; censored data; probit; data assimilation; monitoring '
            'design')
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
    add(('p', 'The chloride of a well is the most common measurement of seawater intrusion and the least '
              'straightforward to use. Between the sea and the fresh water of a coastal aquifer lies a mixing zone '
              'whose centre moves with the heads, the recharge and the abstraction ' +
              cite('werner2013', 'michael2017') + '. A sample of a well does not report the depth of that '
              'zone. It reports the chloride of water drawn over a screen, often tens of metres long, from a '
              'zone whose concentration changes by three orders of magnitude over a few metres ' +
              cite('reilly1993', 'church1996', 'shalev2009') + '. The laboratory adds its own error and that of '
              'the two end-members, and it reports a value only between its reporting limits; outside them, it '
              'reports "less than" or "more than". Older surveys and regional maps give only classes, such as 300 '
              'to 400 mg/L. A conductivity alarm in a supply well gives a single bit: above or below a threshold. '
              'Each of these is evidence about the depth of the mixing zone, and each is a different kind of '
              'evidence.'))
    add(('p', 'Current practice turns all of them into numbers and assimilates the numbers as if they were exact. A '
              'value below a reporting limit is replaced by the limit, by half of it, or by zero; a class is '
              'replaced by its mid-point; a value of the screen is read as the value at the centre of the '
              'screen. ' + cite_t('helsel2006') + ' showed that such substitutions can make any trend or '
              'difference appear or disappear in environmental records. In ensemble data assimilation, '
              'non-Gaussian variables are transformed by Gaussian anamorphosis ' +
              cite('bertino2003', 'simon2009', 'zhou2011', 'schoniger2012') + ', and a value outside the range '
              'of the transform is clipped to its end. The Tobit Kalman filter ' + cite('allik2016') +
              ' treats censored readings of a linear system by moment matching, and the sign-of-innovation filter '
              'of ' + cite_t('ribeiro2006') + ' uses one bit per reading. Geostatistics met the same data long ago: '
              'indicator kriging ' + cite('journel1983') + ' codes values and classes as indicators of thresholds '
              'and estimates their probabilities, and kriging with inequality constraints ' +
              cite('abrahamsen2001') + ' conditions a Gaussian field on intervals; both treat the field itself, '
              'not a blend of it drawn over a screen through a known profile. None of these is exact for the mixing '
              'zone, and none says what is lost when a laboratory reports a class instead of a value, or what a '
              'reading of a long screen means.'))
    add(('p', 'Three results from statistics make an exact treatment possible. A Gaussian vector conditioned on a '
              'box is a unified skew-normal law ' + cite('arellano2006') + '; ' + cite_t('durante2019') +
              ' used this to show that the posterior of probit regression under a Gaussian prior is available in '
              'closed form, and the Tobit model ' + cite('tobin1958', 'chib1992') + ' and censored random fields ' +
              cite('deoliveira2005') + ' rest on the same structure. Probabilities of boxes under a multivariate '
              'normal law, which such posteriors need, are computed accurately by the separation of variables of ' +
              cite_t('genz1992') + ' and its refinements ' + cite('genz2009', 'botev2017') + '. And the '
              'information that a quantised Gaussian variable carries about another is the subject of the '
              'quantisation theory of ' + cite_t('max1960') + ' and ' + cite_t('lloyd1982') + '. What has been '
              'missing is the link between these results and the physics of a sample of the mixing zone: the error '
              'function profile ' + cite('volker1982', 'paster2007', 'pool2011') + ', the averaging over a screen, '
              'the end-members, the reporting limits, and the state-space models in which the mixing zone is '
              'tracked ' + cite('carrera2010', 'sanford2010') + '.'))
    add(('p', 'This article builds that link and calls it PROBIT-GO. Its central observation is that the '
              'seawater fraction of a sample, after one exact transform that depends on its screen, is a linear '
              'Gaussian reading of the depth of the mixing zone; every censored, classed or binary report is then '
              'a box for that reading, and the posterior is exact. The novelty lies in eight statements:'))
    for t in (
            r'the exact posterior of a linear Gaussian state read through linear values and through events '
            r'(censored, classed or binary) of latent Gaussian values, its evidence and the distribution of any '
            r'linear goal as a ratio of two box probabilities (Theorem 1);',
            r'a screen transform that makes the sample of any screen with any inflow weights an exact linear '
            r'Gaussian reading, and the proof that the plain probit of a screen is not linear (Lemma 1, Theorem 2);',
            r'a laboratory window, an interval of seawater fractions in which a measured value is a reading with a '
            r'transformed error below a set share of the roughness, and outside which it is an event (Lemma 2, '
            r'Proposition 1);',
            r'the expected value of one sample for a goal in closed form, for every way of reporting it, with the '
            r'bound $2/\pi$ for a switch and the Lloyd-Max bound for classes (Theorem 3, Corollary 2);',
            r'the biases of dropping and of clipping censored samples (Proposition 2);',
            r'the non-identifiability of the width of the mixing zone from samples at one depth, and the exact '
            r'evidence for the width, the roughness and the screen of a well (Theorem 4, Proposition 3);',
            r'an exact filter for monitoring over time, whose events lose their influence geometrically and can '
            r'be pruned with a bound in total variation (Theorem 5, Lemma 3);',
            r'open MATLAB code that verifies every statement on a synthetic aquifer ' + cite('code') + '.'):
        add(('b', t))
    add(('p', 'Section <<s_setting>> sets out the model of the mixing zone, of the samples and of the laboratory. '
              'Section <<s_theory>> states and proves the results. Section <<s_verif>> verifies them on a '
              'synthetic aquifer, ' + ('Section <<s_field>> applies them to the Fushë-Kuqe aquifer in Albania, ' if FT
                                       else '') +
              'and Section <<s_disc>> discusses what they mean for monitoring. Appendix A lists the notation, Appendix B '
              'follows one sample through every step of the method, Appendix C gives auxiliary derivations, and '
              'Appendix D lists the experiments and their scripts.'))

    # ------------------------------------------------------------------------------------------- 2 Setting
    add(('h', '#. The mixing zone, the samples and the laboratory <<s_setting>>'))
    add(('h2', '#. The mixing zone and what a sample takes from it'))
    add(('p', r'Depths $z$ are measured downward. At a place on the coast the seawater fraction of the pore water '
              r'is taken as the error-function profile'))
    add(('eq', 'profile', r'c(z)=\Phi\Big(\frac{z-\zeta}{w}\Big),'))
    add(('p', r'where $\Phi$ is the standard normal distribution function, $\zeta$ is the depth of the centre of the '
              r'mixing zone (where the water is half sea water) and $w$ its width, the standard deviation of the '
              r'profile. Profiles of this form follow from the boundary layer of dispersion along a sharp interface ' +
              cite('paster2007') + ', they describe the transition zones of dispersive models of intrusion ' +
              cite('volker1982', 'abarca2007') + ', and they underlie the correction of the Ghyben-Herzberg '
              r'depth for mixing ' + cite('pool2011') + r'. The width grows with dispersion, with transient flow '
              r'and with mass transfer ' + cite('lu2009') + r'. Lemma 1(d), Theorems 1 to 5 except Theorem 2(iii), and '
              r'Propositions 1 to 3 hold for any profile $c(z)=\Xi((z-\zeta)/w)$ with a bounded, continuous and '
              r'positive density $\xi$; Lemma 2 and Proposition 1 also need $\xi$ and the inflow density $q$ of '
              r'Eq. [[fbar]] to be log-concave. Lemma 1(a)' + '–' + r'(c), Theorem 2(iii) and the numbers use the '
              r'error function.'))
    add(('p', r'A sample does not see $\zeta$. The interface at the sample departs from the depth carried by the '
              r'model because of local heterogeneity, upconing during pumping and changes between the time of the '
              r'model and the time of the sample. This is written as a rigid shift: the sample sees the profile '
              r'centred at'))
    add(('eq', 'rough', r'u=\zeta+\nu,\qquad \nu\sim\mathcal{N}(0,s^{2}),'))
    add(('p', r'with the roughness $s$, independent between samples. A sample draws water over a screen with the '
              r'inflow density $q(z)\ge0$, $\int q\,\mathrm{d}z=1$, so its seawater fraction is'))
    add(('eq', 'fbar', r'f=\bar f(u)=\int q(z)\,\Xi\Big(\frac{z-u}{w}\Big)\,\mathrm{d}z .'))
    add(('p', r'Three geometries are used: a point (a port of a multilevel well at the depth $z_0$, $q=\delta_{z_0}$), '
              r'a box (a screen from $z_1$ to $z_2$ with uniform inflow, $q=1/\ell$ on $[z_1,z_2]$, $\ell=z_2-z_1$) '
              r'and Gaussian inflow weights ($q=\mathcal{N}(z_0,\sigma_q^{2})$), a smooth stand-in for a screen '
              r'that draws most of its water near its centre. Flow in a long screen mixes waters of different '
              r'depths, and the mixing is a weighted average ' + cite('reilly1993', 'church1996') + r'; a long '
              r'screen across the mixing zone samples a blend whose chloride can be far from that of any depth of '
              r'the screen ' + cite('shalev2009') + r'.'))
    add(('h2', '#. What the laboratory reports'))
    add(('p', r'Chloride is conservative, so the chloride of the sample is $C=C_f+f\,\Delta C$ with the fresh and '
              r'seawater end-members $C_f$ and $C_s$ and $\Delta C=C_s-C_f$. The laboratory measures'))
    add(('eq', 'Co', r'C_o=C+\epsilon_C,\qquad f_o=\frac{C_o-\hat C_f}{\hat C_s-\hat C_f},'))
    add(('p', r'where the error $\epsilon_C$ has a relative part (standard deviation $r_{\mathrm{rel}}C$) and an '
              r'absolute part ($r_{\mathrm{abs}}$), and the end-members used to compute $f_o$ are themselves '
              r'uncertain, with standard deviations $\sigma_{C_f}$ and $\sigma_{C_s}$. To first order the measured '
              r'fraction has the error'))
    add(('eq', 'sdf', r'\sigma_f(f)=\frac{1}{\Delta C}\big\|\big(r_{\mathrm{rel}}(C_f+f\Delta C),\;r_{\mathrm{abs}},\;'
                      r'\sigma_{C_f}(1-f),\;\sigma_{C_s}f\big)\big\|_2 ,'))
    add(('p', r'the Euclidean norm of an affine function of $f$. The laboratory reports $C_o$ only between the '
              r'reporting limits $L_1<L_2$; below $L_1$ it reports "$<L_1$" and above $L_2$ "$>L_2$". Other '
              r'sources give less: a map gives the class of the chloride between two edges, and an alarm gives the '
              r'side of one threshold. All of these are statements of the form $f\in[a,b]$, with $a$ and $b$ that '
              r'may be 0 or 1.'))
    add(('h2', '#. The state and its dynamics'))
    add(('p', r'The aquifer is described by a state $x_k\in\mathbb{R}^{n}$ at times $t_k$: heads, the anomalies of '
              r'the depths of the mixing zone at the monitored places, and any parameter that is estimated with '
              r'them. The state is linear and Gaussian,'))
    add(('eq', 'dyn', r'x_k=Fx_{k-1}+\omega_k,\quad \omega_k\sim\mathcal{N}(0,Q),\qquad '
                      r'y_k=H_kx_k+\upsilon_k,\quad \upsilon_k\sim\mathcal{N}(0,R_k),'))
    add(('p', r'with $x_0\sim\mathcal{N}(\mu_0,P_0)$ and linear readings $y_k$ such as heads. The depth of the '
              r'mixing zone at the place $j$ is $\zeta_j=\bar z_j+e_j^{\top}x$, a mean depth plus a component of '
              r'the state. A linear model of this kind follows from the Ghyben-Herzberg relation linearised about '
              r'a mean state, with the transition zone carried as a correction ' + cite('pool2011') + r', or from '
              r'the linearisation of a sharp-interface model ' + cite('strack1976') + r'. The interface responds to '
              r'heads with a lag ' + cite('lu2013') + r', which is written as a relaxation towards the depth '
              r'implied by the head; Section <<s_verif>> gives the example used here.'))
    add(('p', r'A sample $i$ taken at time $t_k$ at place $j$ defines the latent value $u_i=\bar z_j+g_i^{\top}x_k+'
              r'\nu_i$, $g_i=e_j$, and the report on that sample is either a value of $f$ or an event $f\in[a_i,b_i]$. '
              r'Section <<s_theory>> shows that every report is a linear reading of $u_i$ or an event $u_i\in'
              r'[\mathrm{lo}_i,\mathrm{hi}_i]$.'))
    add(('h2', '#. Goals'))
    add(('p', r'A goal is a quantity on which a decision rests. Two kinds are used. A linear goal $\gamma=v^{\top}x+'
              r'\varepsilon$ with independent $\varepsilon\sim\mathcal{N}(0,\sigma_\varepsilon^{2})$: the depth of the mixing zone '
              r'at a supply well, or its mean along a stretch of coast. And the probability that the next pumped '
              r'sample of a supply well exceeds a chloride limit $C_{\lim}$, here 250 mg/L. Since the screen average '
              r'$\bar f$ decreases with depth, that event is $u<T(f_{\lim})$, with $T=\bar f^{-1}$ the screen '
              r'transform of Theorem 2, $f_{\lim}=(C_{\lim}-C_f)/\Delta C$ and the next roughness $\nu$: a linear '
              r'goal with $\sigma_\varepsilon=s$.'))
    return B
