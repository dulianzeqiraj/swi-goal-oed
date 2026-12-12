"""PROBIT-GO article, part D: verification on a synthetic aquifer (Section 4). Every number is read from
res/probit_go.json (pb_collect.m); the claims of the text are checked against them by assertions."""
from math import log, sqrt

from probit_common import cite, f, g, pc, sci, sci_up, small


def mx(x):
    return max(abs(v) for v in x)


def part(R, s):
    B = []
    add = B.append
    P, Y = R['par'], R['sys']
    E1, E2, E3, E4, E5, E6, E7, E8 = (R['exact'], R['screen'], R['lab'], R['info'], R['drop'], R['evidence'],
                                      R['filter'], R['compare'])
    e = P['err']
    dC = e['Cs'] - e['Cf']
    palarm0 = 1 - Y['p0']

    # ------------------------------------------------------------------------------------------- 4.1 aquifer
    add(('h', '#. Verification on a synthetic aquifer <<s_verif>>'))
    add(('h2', '#. The test aquifer'))
    add(('p', r'The test aquifer is the phreatic strip of ' + cite('zeqiraj2026') + r': ' + f(P['L'] / 1000, 0) +
              r' km long, ' + str(P['N']) + r' cells of ' + f(P['L'] / P['N'], 0) + r' m, transmissivity ' +
              f(P['T'] / 365.25, 0) + r' m²/d and specific yield ' + f(P['Sy'], 2) + r', on a clay layer of ' +
              f(P['clay_ell'], 0) + r' m written as ' + str(P['Kc']) + r' compartments per cell. The sea is at '
              r'$x=0$; four piezometers read the head monthly with an error of ' + f(100 * P['sig_obs'], 0) +
              r' cm; the unknowns of the heads are the anomalies of sea level and recharge and an abstraction '
              r'at a supply well ' + f(P['xw'] / 1000, 1) + r' km from the sea. The aquifer carries the depth of '
              r'the centre of its mixing zone at four places, ' + ', '.join(f(x / 1000, 2) for x in Y['xz'][:3]) +
              r' and ' + f(Y['xz'][3] / 1000, 1) + r' km from the sea, with mean depths of ' +
              ', '.join(f(z, 0) for z in Y['zbar'][:3]) + r' and ' + f(Y['zbar'][3], 0) + r' m. Each anomaly '
              r'relaxes, with a time constant of ' + f(P['Tz'], 0) + r' years, towards the Ghyben-Herzberg depth '
              r'of the local anomaly of the head, $(h-\eta)/\delta$ with $\delta=' + f(P['delta'], 3) + r'$, and '
              r'moves on its own with a stationary standard deviation of ' + f(P['sd_z'], 1) + r' m, correlated '
              r'as $\exp(-|x-x^{\prime}|/' + f(P['ell_z'] / 1000, 0) + r'\,\mathrm{km})$. With the four depths, '
              r'the state has $N=' + str(Y['N']) + r'$ components and Eq. [[dyn]] is its monthly discretisation. '
              r'The prior at time zero is the filter after ' + f(P['spin'], 0) + r' years of head readings; the '
              r'four depths then have standard deviations of ' + f(min(Y['sd0']), 2) + r' to ' +
              f(max(Y['sd0']), 2) + r' m and correlations from ' + f(Y['corr'][0][3], 2) + r' to ' +
              f(Y['corr'][0][1], 2) + r'.'))
    add(('p', r'Three multilevel monitoring wells, at the first three places, have ports every 10 m from ' +
              f(P['ports'][0], 0) + r' to ' + f(P['ports'][-1], 0) + r' m (15 point samples), and the supply well '
              r'has a screen from ' + f(P['screen'][0], 0) + r' to ' + f(P['screen'][1], 0) + r' m. The mixing '
              r'zone has the width $w=' + f(P['w'], 0) + r'$ m and the roughness $s=' + f(P['s'], 0) + r'$ m. The '
              r'end-members are ' + f(e['Cf'], 2) + r' and ' + f(e['Cs'], 0) + r' mg/L with standard deviations '
              r'of ' + f(e['sdCf'], 0) + r' and ' + f(e['sdCs'], 0) + r' mg/L, the analysis has a relative error '
              r'of ' + pc(e['rel'], 0) + r' and an absolute one of ' + f(e['abs'], 0) + r' mg/L, and the '
              r'laboratory reports values between ' + f(P['RL'][0], 0) + r' and ' + f(P['RL'][1], 0) + r' mg/L; '
              r'outside, it reports "$<' + f(P['RL'][0], 0) + r'$" or "$>' + f(P['RL'][1], 0) + r'$". The windows '
              r'use $\kappa=' + f(P['kappa'], 1) + r'$. The supply well exceeds the drinking-water limit of ' +
              f(P['Clim'], 0) + r' mg/L when the depth at the well is shallower than $T(f_{\lim})=' +
              f(Y['Tl'], 2) + r'$ m, which has a prior probability of ' + pc(palarm0, 1) + r'. Table {{tbverif}} '
              r'lists the experiments E1 to E9; each one checks a statement against a computation that does not '
              r'use it, and E9, which tests the model rather than a statement, is discussed in Section <<s_disc>>.'))
    x1, x2, x3 = E1['X1'], E1['X2'], E1['X3']
    zmax = max(mx(x2['z_mean']), abs(x2['z_alarm']), abs(x2['z_logZ']))
    l3, w3 = E3['X1'], E3['W']
    i8 = {n: k for k, n in enumerate(E8['X']['names'])}
    X8 = E8['X']
    rows = [
        ['Theorem 1, Corollary 1', 'E1', 'Quadrature on a grid; weighting of ' + sci(x2['M'], 0) +
         ' prior draws; rejection', 'Moments to ' + sci_up(max(x1['err_mean'], x1['err_cov'])) + r'; $|z|\le ' +
         f(zmax, 2) + '$'],
        ['Lemma 1, Theorem 2', 'E2', r'$T(\bar f(u))-u$; slopes of the probit', 'Relative error below ' +
         sci_up(mx([v for r_ in E2['X1']['err'] for v in r_])) + '; slopes to ' +
         sci_up(mx([a - b for a, b in zip(E2['X2']['c_num'], E2['X2']['c_formula'])]))],
        ['Lemma 2, Proposition 1', 'E3', r'Minima of $\tau$; exact posterior on a grid',
         str(l3['nmin'][1]) + ' of ' + str(sum(l3['nmin'])) + ' cases with one minimum'],
        ['Theorem 3, Corollary 2', 'E4', r'Monte Carlo, $10^{7}$ draws and 5000 twins', 'Agreement within the '
         'Monte Carlo error (exact cells)'],
        ['Proposition 2', 'E5', r'$10^{6}$ twins', 'Biases to ' +
         f(mx([a - b for ra, rb in zip(E5['X1']['bias'], E5['X1']['bias_formula']) for a, b in zip(ra, rb)]), 3) +
         ' m'],
        ['Theorem 4, Proposition 3', 'E6', 'Evidence on a grid; Bayes factors', 'Width identified from two depths'],
        ['Theorem 5, Lemma 3', 'E7', 'Batch conditioning; windowed filter', 'Recursion to ' +
         sci_up(E7['X1']['d_mx'])],
        ['All', 'E8', str(X8['nt']) + ' twins of three years, five methods', 'Root mean square error ' +
         f(X8['rmse'][i8['exact']], 2) + ' m against ' + f(min(X8['rmse'][i8[k]] for k in ('dropped', 'clipped', 'EnKF')), 2) +
         ' to ' + f(max(X8['rmse'][i8[k]] for k in ('dropped', 'clipped', 'EnKF')), 2) + ' m'],
        ['Section 2.1, Proposition 3', 'E9', 'Logistic profile; ' + str(int(R['profile']['X2']['ntw'])) +
         ' twins per profile', 'Depth error up to ' + f(max(R['profile']['maxin']), 2) + ' m in the window'],
    ]
    add(('cap', r'Table {{tbverif}}. Experiments of the verification. Each compares a statement with a computation '
                r'that does not use it; the result column gives the largest difference or the main finding.'))
    add(('table', ['Statement', 'Exp.', 'Computation it is checked against', 'Result'], rows,
         [3.6, 1.1, 6.0, 5.6], 9))

    # ------------------------------------------------------------------------------------------- 4.2 E1, E2
    add(('h2', '#. The exact posterior and the screen transform'))
    add(('p', r'E1 checks Theorem 1 three ways. With two states (the depths at 1 km and at the supply well), '
              r'one reading and three events, the density of Theorem 1(ii) integrated on a grid of 2001 by 2001 '
              r'points gives the same mean, covariance, evidence and distribution function of the goal as the '
              r'representation, to ' + sci(x1['err_mean'], 1) + r' standard deviations for the mean, ' +
              sci(x1['err_cov'], 1) + r' for the covariance, ' + sci(x1['err_logZ'], 1) + r' for the logarithm '
              r'of the evidence and ' + sci(x1['err_F'], 1) + r' for the distribution function, all within the '
              r'error of the lattice. For the whole aquifer, one campaign of the 16 samples gave ' +
              str(x2['nlin']) + r' readings and ' + str(x2['nev']) + r' events; likelihood weighting of ' +
              sci(x2['M'], 0) + r' prior draws (effective sample size ' + sci(x2['ess'], 1) + r') reproduces the '
              r'posterior means of the four depths, of two heads and of the abstraction, the probability that the '
              r'next pumped sample exceeds ' + f(P['Clim'], 0) + r' mg/L and the evidence, with standardised '
              r'differences of at most ' + f(zmax, 2) + r' (Fig. {{fexact}}a). For the ' + str(x3['q']) +
              r'-dimensional truncated law of that campaign, rejection with ' + sci(x3['Mr'], 0) + r' draws gives '
              r'the box probability ' + f(x3['rej_p'], 4) + r' $\pm$ ' + f(x3['rej_se'], 5) + r'; the separation '
              r'of variables gives ' + f(x3['p'][-1], 6) + r' with a relative standard error of ' +
              sci(x3['rse'][-1], 1) + r' in ' + f(x3['time'][-1], 1) + r' s, and its means agree with rejection '
              r'to within ' + f(x3['dmean'][2], 1) + r' standard errors from ' + str(x3['n'][2]) + r' points per '
              r'shift on (Fig. {{fexact}}b). For one event, the closed form of Corollary 1 and the lattice agree '
              r'to ' + sci(abs(x3['q1'][0][1] - x3['q1'][1][1]), 0) + r' in the mean.'))
    assert zmax < 2 and x3['dmean'][2] < 2.5 and x1['err_mean'] < 3e-5
    add(('img', 'fexact', 16.5))
    add(('cap', r'Fig. {{fexact}}. The exact posterior (E1, Theorem 1). (a) Standardised differences between the '
                r'representation of Theorem 1 and likelihood weighting of ' + sci(x2['M'], 0) + r' prior draws for '
                r'one campaign of the whole aquifer: posterior means of the four depths of the mixing zone, of two '
                r'heads and of the abstraction, the probability of an exceedance at the supply well and the '
                r'logarithm of the evidence; the band is $\pm2$. (b) Separation of variables against rejection for '
                r'the ' + str(x3['q']) + r'-dimensional truncated law of that campaign: largest difference of the '
                r'means in standard errors and of the covariances, against the number of lattice points per '
                r'shift.'))
    s1, s2, s3 = E2['X1'], E2['X2'], E2['X3']
    errmax = mx([v for r_ in s1['err'] for v in r_])
    add(('p', r'E2 checks Lemma 1 and Theorem 2. For a point sample, a Gaussian inflow of standard deviation 3 m '
              r'and screens of 5 to 40 m, with widths of 1 to 16 m, $T(\bar f(u))$ returns $u$ to a relative '
              r'error below ' + sci_up(errmax) + r' wherever $10^{-300}<\bar f<1-10^{-16}$. The probit of a '
              r'screen is not linear (Fig. {{fscreen}}a): its slope at the centre matches Eq. [[slopec]] to ' +
              sci_up(mx([a - b for a, b in zip(s2['c_num'], s2['c_formula'])])) + r', and falls from ' +
              f(s2['c_num'][0], 3) + r' to ' + f(s2['c_num'][-1], 4) + r' m$^{-1}$ as $\ell/w$ grows from ' +
              g(s2['ratio'][0], 1) + r' to ' + f(s2['ratio'][-1], 0) + r', while in the tails it returns to '
              r'$1/w=' + f(s2['inv_w'], 2) + r'$ m$^{-1}$; the moment-matched width $w_e=\sqrt{w^{2}+\ell^{2}/12}$ '
              r'gets neither right (' + f(s2['inv_we'][-1], 4) + r' m$^{-1}$ at $\ell/w=' + f(s2['ratio'][-1], 0) +
              r'$; Fig. {{fscreen}}b). At the supply well, where the prior of the depth sits below the screen, '
              r'this matters. Over ' + str(s3['n']) + r' twins with no error of the analysis, so that only the '
              r'transform differs, the exact reading has a mean error of ' + f(s3['bias'][0], 3) + r' m, a root '
              r'mean square error of ' + f(s3['rmse'][0], 2) + r' m and a coverage of ' + f(s3['cover'][0], 3) +
              r' of its 90% intervals. Reading the sample at the centre of the screen gives a mean error of ' +
              f(s3['bias'][1], 2) + r' m and no coverage, and the moment-matched width ' + f(s3['bias'][2], 2) +
              r' m and a coverage of ' + f(s3['cover'][2], 3) + r'; the probability of an exceedance is off by ' +
              f(s3['dP'][1], 2) + r' and ' + f(s3['dP'][2], 3) + r' on average, and by up to ' +
              f(s3['dPmax'][2], 2) + r' for the moment-matched width (Fig. {{fscreen}}c).'))
    assert errmax < 1e-12 and abs(s3['cover'][0] - 0.9) < 0.01 and s3['cover'][2] < 0.5
    add(('img', 'fscreen', 16.5))
    add(('cap', r'Fig. {{fscreen}}. The screen transform (E2, Theorem 2). (a) Probit of the screen average, '
                r'$\Phi^{-1}(\bar f(u))$, for $w=' + f(P['w'], 0) + r'$ m and screens of 0 (a point), 10, 20 and 40 '
                r'm centred at 20 m, against the depth $u$ of the mixing zone. (b) Its slope at the centre of the '
                r'screen against $\ell/w$: numerical (dots), Eq. [[slopec]] (line), the moment-matched width '
                r'(dashed) and the slope $1/w$ of the tails (dotted). (c) Error of the reading of a pumped sample '
                r'of the supply well (screen ' + f(P['screen'][0], 0) + r' to ' + f(P['screen'][1], 0) + r' m) when '
                r'it is read as a point at the centre of the screen or with the moment-matched width; the exact '
                r'transform has no error.'))

    # ------------------------------------------------------------------------------------------- 4.3 E3, E4
    add(('h2', '#. The laboratory window and the worth of a report'))
    kap = l3['kappa']
    ik = kap.index(P['kappa'])
    fp, Cp, up = l3['f'][0][ik], l3['C'][0][ik], l3['u'][0][ik]
    fs, Cs_, us = l3['f'][1][ik], l3['C'][1][ik], l3['u'][1][ik]
    add(('p', r'E3 checks Lemma 2 and Proposition 1. Over ' + str(sum(l3['nmin'])) + r' random cases (points '
              r'and screens of 2 to 40 m, widths of 0.5 to 30 m, relative errors of 0.5 to 10%, absolute ones of '
              r'0.1 to 10 mg/L and end-member errors up to 10 and 1000 mg/L), $\tau$ has exactly one local minimum '
              r'on 4001 values of $\Phi^{-1}(f)$ in $[-8,8]$ in ' + str(l3['nmin'][1]) + r' cases. With the '
              r'errors of the test aquifer and $\kappa=' + f(P['kappa'], 1) + r'$, the window of a port is $f\in' +
              r'[' + sci(fp[0], 1)[1:-1] + r',\,' + f(fp[1], 3) + r']$, that is ' + f(Cp[0], 1) + r' to ' +
              f(Cp[1], 0) + r' mg/L, and for a port at 30 m it covers depths of the mixing zone from ' +
              f(up[0], 1) + r' to ' + f(up[1], 1) + r' m; that of the supply screen is ' + f(Cs_[0], 1) + r' to ' +
              f(Cs_[1], 0) + r' mg/L, or ' + f(us[0], 1) + r' to ' + f(us[1], 1) + r' m (Fig. {{fwindow}}a). For '
              r'$\kappa=' + f(kap[0], 2) + r'$ and $\kappa=' + f(kap[2], 0) + r'$ the upper end of the window of a '
              r'port moves to ' + f(l3['C'][0][0][1], 0) + r' and ' + f(l3['C'][0][2][1], 0) + r' mg/L. The '
              r'reporting limits of the test laboratory cut this window to ' + f(P['RL'][0], 0) + r' to ' +
              f(P['RL'][1], 0) + r' mg/L, so most of the information of a sample far from the mixing zone comes '
              r'from events.'))
    assert l3['nmin'][1] == sum(l3['nmin'])
    x = E3['X2']
    names3 = x['names']
    ir, idl, ip = names3.index('rule'), names3.index('delta'), names3.index('plain')
    add(('p', r'The rule decides well. For one port at 30 m, with the depth of the mixing zone drawn so that the '
              r'samples range from fully fresh to fully saline, the exact posterior of the depth is computed on a '
              r'grid from the likelihood of the measured value (Fig. {{fwindow}}b). Over ' + str(sum(x['n'])) +
              r' twins, the rule of Proposition 1 covers the true depth with ' + f(x['all_cover'][ir], 3) +
              r' of its 90% intervals (the exact posterior ' + f(x['all_cover'][3], 3) + r'), with a mean '
              r'Hellinger distance of ' + f(x['all_hell'][ir], 3) + r' from the exact posterior. Transforming '
              r'every value with the delta method gives ' + f(x['all_cover'][idl], 3) + r' and ' +
              f(x['all_hell'][idl], 3) + r', and transforming it with no error of the analysis ' +
              f(x['all_cover'][ip], 3) + r' and ' + f(x['all_hell'][ip], 3) + r'. Inside the window, where the '
              r'rule and the delta method coincide, ' + f(x['cover'][0][ir], 3) + r' of the intervals cover the '
              r'truth (exact ' + f(x['cover'][0][3], 3) + r', Hellinger distance ' + f(x['hell'][0][ir], 3) +
              r'): the first-order error costs little there, as Proposition 1 intends. Among the samples fresher '
              r'than the window, the events of the rule cover ' + f(x['cover'][1][ir], 3) + r' and the delta '
              r'method ' + f(x['cover'][1][idl], 3) + r'; among the saltier ones ' + f(x['cover'][2][ir], 3) +
              r' and ' + f(x['cover'][2][idl], 3) + r'. Outside the window, a transformed value is not a reading.'))
    assert abs(x['all_cover'][ir] - x['all_cover'][3]) < 0.02 and x['all_cover'][idl] < 0.8
    add(('img', 'fwindow', 16.5))
    add(('cap', r'Fig. {{fwindow}}. The laboratory window (E3, Lemma 2, Proposition 1). (a) The transformed error '
                r'$\tau/s$ against the chloride of the sample for a port (point) and for the supply screen, with the '
                r'errors of the test laboratory; the windows $\tau\le\kappa s$ for $\kappa=' + f(P['kappa'], 1) +
                r'$ (shaded) and the reporting limits (dotted). (b) Coverage of the 90% intervals of the depth of '
                r'the mixing zone for one sample of a port at 30 m, by the class of the sample, for the rule of '
                r'Proposition 1, the delta method applied to every value, the plain transform with no error of the '
                r'analysis, and the exact posterior.'))
    i1, i4 = E4['X1'], E4['X2']
    d1 = mx([a - b for a, b in zip(i1['psi'], i1['mc'])])
    se1 = max(i1['se'])
    nm2 = i4['names']
    jS = nm2.index('S')
    cand = [c - 1 for c in i4['cand']]
    ty = i4['types']
    t_ex, t_lab, t_sw, t_med, t_cl = (ty.index(k) for k in ('exact', 'laboratory', 'switch 250 mg/L',
                                                             'switch at median', 'classes 1999'))
    # largest standardised gap between formula and Monte Carlo over the exact-cell schemes
    zg = 0
    for c, k in enumerate(cand):
        for t in (t_ex, t_sw, t_med, t_cl):
            se = i4['MCse'][c][t]
            d = abs(i4['MC'][c][t] - i4['EV'][k][t])
            zg = max(zg, d / se if se > 1e-6 else (0 if d < 1e-9 else 99))
    lab_rel = [(i4['MC'][c][t_lab] - i4['EV'][k][t_lab]) / i4['EV'][k][t_lab] for c, k in enumerate(cand)]
    add(('p', r'E4 checks Theorem 3 and Corollary 2. For switches, one-sided censoring, a window and five classes, '
              r'$\Psi$ of Eq. [[psi]] agrees with $10^{7}$ Monte Carlo draws to ' + sci(d1, 0) + r', within the '
              r'Monte Carlo error of ' + sci(se1, 0) + r' (Fig. {{fworth}}a); a switch at the median keeps $2/\pi='
              + f(i1['psi'][2], 4) + r'$ of the information, and the best 2, 3, 4 and 8 classes keep ' +
              ', '.join(f(v, 4) for v in i1['lloyd'][:3]) + r' and ' + f(i1['lloyd'][3], 4) + r', the values of ' +
              cite('max1960', 'lloyd1982') + r'. The goal is then the depth at the supply well six months ahead, '
              r'with a prior standard deviation of ' + f(sqrt(i4['var_g']), 3) + r' m, and every port and the '
              r'supply well is a candidate for one sample at time zero (Fig. {{fworth}}b). For six candidates and '
              r'every kind of report, the expected posterior variance of Eq. [[psi]] matches the mean posterior '
              r'variance of 5000 twins, each with its exact posterior, to within ' + f(zg, 1) + r' standard '
              r'errors for the exact cells; for the laboratory, where the formula is an approximation, it is off '
              r'by ' + pc(min(lab_rel), 1) + r' to ' + pc(max(lab_rel), 1) + r'. The values say where the '
              r'information is. A sample of the supply well itself reduces the standard deviation of the goal from '
              + f(sqrt(i4['var_g']), 2) + r' to ' + f(sqrt(i4['EV'][jS][t_ex]), 2) + r' m if read exactly, to ' +
              f(sqrt(i4['EV'][jS][t_lab]), 2) + r' m by a laboratory analysis, to ' +
              f(sqrt(i4['EV'][jS][t_cl]), 2) + r' m as a class of 1999 and to ' + f(sqrt(i4['EV'][jS][t_sw]), 2) +
              r' m as a switch at ' + f(P['Clim'], 0) + r' mg/L, whose threshold sits in the tail of the predictive '
              r'law ($\Psi=' + f(i4['psi'][jS][t_sw], 3) + r'$). A port far from the mixing zone is worth nothing '
              r'as an analysis, a class or a switch at ' + f(P['Clim'], 0) + r' mg/L (the ports at 40 and 50 m of '
              r'the first well, $\Psi<10^{-13}$), '
              r'although its exact reading would be worth as much as any other port of the same well: '
              r'$\beta^{2}$ is the same for all of them and only $\Psi$ differs.'))
    assert d1 < 4 * se1 + 1e-6 and zg < 3.5
    assert max(i4['psi'][nm2.index(n)][t] for n in ('M1-40', 'M1-50') for t in (t_lab, t_sw, t_cl)) < 1e-13
    add(('img', 'fworth', 16.5))
    add(('cap', r'Fig. {{fworth}}. What a report is worth (E4, Theorem 3, Corollary 2). (a) The share $\Psi$ of the '
                r'information of an exact reading that a report keeps, against the standardised threshold $a$: '
                r'a switch, a value censored below $a$, and the best $K$ classes (dots at $K=2,3,4,8$ on the right '
                r'axis); Monte Carlo values as open circles. (b) Expected posterior standard deviation of the depth '
                r'at the supply well six months ahead after one sample, for every port and the supply well, read '
                r'exactly, by a laboratory analysis, as a class of 1999 and as a switch at 250 mg/L; the line is '
                r'the prior.'))

    # ------------------------------------------------------------------------------------------- 4.4 E5
    add(('h2', '#. Dropped and clipped events'))
    d1x = E5['X1']
    nm5 = d1x['names']
    jd, jc, js = nm5.index('dropped'), nm5.index('clipped'), nm5.index('substituted')
    bdev = mx([a - b for ra, rb in zip(d1x['bias'], d1x['bias_formula']) for a, b in zip(ra, rb)])
    add(('p', r'E5 checks Proposition 2 with one depth of standard deviation 2.5 m and $10^{6}$ twins. '
              r'Conditionally on censoring, the mean errors of dropping, clipping and substituting the value of '
              r'half the lower edge of the window agree with the formulas to ' + f(bdev, 3) + r' m '
              r'(Fig. {{fdrop}}a). When ' + pc(d1x['pc'][0], 0) + r' of the samples are censored, dropping one '
              r'misplaces the mixing zone by ' + f(-d1x['bias'][0][jd], 2) + r' m and clipping it by ' +
              f(-d1x['bias'][0][jc], 2) + r' m; when ' + pc(d1x['pc'][-1], 0) + r' are censored, by ' +
              f(-d1x['bias'][-1][jd], 2) + r' and ' + f(-d1x['bias'][-1][jc], 2) + r' m. The exact posterior '
              r'keeps its coverage (' + f(min(r_[0] for r_ in d1x['cover']), 3) + r' to ' +
              f(max(r_[0] for r_ in d1x['cover']), 3) + r'), while that of clipping falls from ' +
              f(d1x['cover'][0][jc], 3) + r' to ' + f(d1x['cover'][-1][jc], 3) + r' (Fig. {{fdrop}}b): its '
              r'variance stays at ' + f(d1x['var'][0][jc], 3) + r' m² while the exact one grows from ' +
              f(d1x['var_exact'][0], 2) + r' to ' + f(d1x['var_exact'][-1], 2) + r' m², as Eq. [[clip]] '
              r'states. Substitution sits between the two and is never right.'))
    assert bdev < 0.01 and d1x['cover'][-1][jc] < d1x['cover'][0][jc]
    d2x = E5['X2']
    nm52 = d2x['names']
    a5, b5, c5 = nm52.index('exact'), nm52.index('dropped'), nm52.index('clipped')
    add(('p', r'In the whole aquifer, one campaign of 16 samples gives ' + f(d2x['q'], 1) + r' events on average. '
              r'Over 2000 twins, the depth at the supply well has a root mean square error of ' +
              f(d2x['rmse'][a5], 2) + r' m with the exact posterior, ' + f(d2x['rmse'][b5], 2) + r' m with the '
              r'events dropped and ' + f(d2x['rmse'][c5], 2) + r' m with them clipped; the coverage of the 90% '
              r'intervals is ' + f(d2x['cover'][a5], 3) + r', ' + f(d2x['cover'][b5], 3) + r' and ' +
              f(d2x['cover'][c5], 3) + r'. Dropping biases the mean by ' + f(d2x['bias'][b5], 2) + r' m, against ' +
              f(d2x['bias'][a5], 2) + r' m for the exact posterior: as Proposition 2 says, the bias of a dropped '
              r'event does not average out over the samples.'))
    assert d2x['rmse'][a5] < min(d2x['rmse'][b5], d2x['rmse'][c5])
    add(('img', 'fdrop', 16.5))
    add(('cap', r'Fig. {{fdrop}}. Dropping and clipping (E5, Proposition 2). (a) Mean error of the depth of the '
                r'mixing zone given that the sample is censored, against the share of censored samples, for the '
                r'exact posterior, a dropped sample, a clipped one and a substituted value; lines are the '
                r'formulas, symbols $10^{6}$ twins. (b) Coverage of the 90% intervals.'))

    # ------------------------------------------------------------------------------------------- 4.5 E6
    add(('h2', '#. The width of the mixing zone and the screen of a well'))
    v1, v2, v3 = E6['X1'], E6['X2'], E6['X3']
    add(('p', r'E6 checks Theorem 4 and Proposition 3 with one multilevel well, a static mixing zone at $30\pm5$ m '
              r'and four campaigns. With exact fractions and log-uniform priors on $w$ and $s$, samples at one '
              r'depth leave $w$ open: over 100 twins the 90% interval of $w$ spans a factor of ' +
              f(v1['width'][0], 1) + r' (the ratio of its ends), and it covers the truth in ' + pc(v1['cover'][0], 0) +
              r' of the twins only because the prior of the depth of the mixing zone bounds it, as Theorem 4(i) '
              r'says. Two depths narrow it to a factor of ' + f(v1['width'][1], 2) + r', and five depths to ' +
              r'one point of the grid, whose steps are a factor of ' +
              f((v1['wg'][-1] / v1['wg'][0]) ** (1 / (len(v1['wg']) - 1)), 3) + r' (Fig. {{fevid}}a). With the errors of the '
              r'analysis, the rule and $s$ known, ports at 30 m alone give a factor of ' + f(v2['width'][0][0], 2) +
              r' for $w=4$ m and ' + f(v2['width'][0][1], 2) + r' for $w=8$ m, and three ports ' +
              f(v2['width'][1][0], 2) + r' for both, with coverages of ' + f(min(min(r_) for r_ in v2['cover']), 2) +
              r' to ' + f(max(max(r_) for r_ in v2['cover']), 2) + r': knowing $s$ makes one depth informative '
              r'(Theorem 4(iii)), and several depths are better. When the screen of a supply well is lost, eight '
              r'pumped samples choose between a screen at 10 to 30 m and one at 30 to 50 m: the Bayes factor of '
              r'Proposition 3 picks the true screen in ' + pc(v3['correct'][0], 0) + r' and ' +
              pc(v3['correct'][1], 0) + r' of 200 twins under each hypothesis, with a median logarithm of ' +
              f(sorted(r_[0] for r_ in v3['logBF'])[100], 1) + r' and ' +
              f(sorted(r_[1] for r_ in v3['logBF'])[100], 1) + r' (Fig. {{fevid}}b).'))
    assert v1['width'][0] > 4 and v1['width'][1] < 1.5 and min(v3['correct']) > 0.95
    add(('img', 'fevid', 16.5))
    add(('cap', r'Fig. {{fevid}}. Width and screen from the evidence (E6, Theorem 4, Proposition 3). (a) Posterior '
                r'of the width $w$ of the mixing zone (true value 4 m) from four campaigns of samples at one depth, '
                r'at two depths and at five depths, exact fractions, $s$ unknown. (b) Logarithm of the Bayes factor '
                r'of a screen at 10 to 30 m against one at 30 to 50 m, over 200 twins drawn under each.'))

    # ------------------------------------------------------------------------------------------- 4.6 E7
    add(('h2', '#. The exact filter'))
    f1, f2, f3 = E7['X1'], E7['X2'], E7['X3']
    L3 = f3['L']

    def col(M, j):
        return [r_[j] for r_ in M]

    def med(v):
        v = sorted(v)
        n = len(v)
        return 0.5 * (v[(n - 1) // 2] + v[n // 2])
    add(('p', r'E7 checks Theorem 5 on three years of monthly heads and quarterly campaigns of the 16 samples. '
              r'After the first year (' + str(f1['nlin']) + r' readings, ' + str(f1['nev']) + r' events), the '
              r'Gaussian law carried by the augmented recursion equals that computed in one batch from the '
              r'unconditional covariances: the means agree to ' + sci(f1['d_mx'], 1) + r' and the covariances to ' +
              sci(max(f1['d_Cxx'], f1['d_Cuu'], f1['d_Cxu']), 1) + r' relative, which is round-off. The influence '
              r'of an event on the depth at the supply well, $|b_i|$ times the standard deviation of its latent '
              r'value, falls with its age at a geometric rate of ' + f(f2['rate'], 2) + r' per campaign '
              r'(Fig. {{ffilter}}a), faster than the rate ' + f(f2['rate_tz'], 3) + r' of the dynamics alone: '
              r'the readings of later campaigns and of the piezometers take the place of old events, as '
              r'the closed-loop transition of Eq. [[decay]] says. Folding events older than $L$ campaigns into '
              r'the Gaussian law changes the mean depth by a median (over the twins) of ' +
              ', '.join(f(med(col(f3['dmean'], j)), 4) for j in range(len(L3) - 1)) + r' and ' +
              f(med(col(f3['dmean'], len(L3) - 1)), 4) + r' m for $L=' + ', '.join(str(int(v)) for v in L3[:-1]) +
              r'$ and $' + str(int(L3[-1])) + r'$, and the probability of the alarm by a median of ' +
              sci(med(col(f3['dP'], 0)), 0) + r' and at most ' + f(max(col(f3['dP'], 0)), 3) + r' for $L=0$, and '
              r'by at most ' + f(max(max(col(f3['dP'], j)) for j in range(1, len(L3))), 3) + r' for $L\ge1$ '
              r'(Fig. {{ffilter}}b). Pruning at $\epsilon=10^{-6}$ instead of $10^{-10}$ (Lemma 3) changes the '
              r'mean by a median of ' + f(med(f3['dmean_eps']), 4) + r' m and the probability by at most ' +
              f(max(f3['dP_eps']), 4) + r', differences of the order of the Monte Carlo error of the lattice; '
              r'the filter carried at most ' + str(int(max(f3['q']))) + r' events with pruning and ' +
              str(int(max(f3['q10']))) + r' without.'))
    assert f1['d_mx'] < 1e-10 and f2['rate'] < f2['rate_tz']
    add(('img', 'ffilter', 16.5))
    add(('cap', r'Fig. {{ffilter}}. The exact filter (E7, Theorem 5, Lemma 3). (a) Influence of an event on the '
                r'depth at the supply well against its age in campaigns: median and 90th percentile over 20 '
                r'twins, the fitted geometric decay and the decay of the dynamics alone. (b) Largest change of '
                r'the mean depth at the supply well and of the probability of the alarm over three years when '
                r'events older than $L$ campaigns are folded into the Gaussian law, median and largest over 40 '
                r'twins.'))

    # ------------------------------------------------------------------------------------------- 4.7 E8
    add(('h2', '#. Three years of monitoring'))
    ie, iw, idr, ic, ik_ = (i8[k] for k in ('exact', 'moment matching', 'dropped', 'clipped', 'EnKF'))
    add(('p', r'E8 compares the exact filter with the practice over ' + str(X8['nt']) + r' twins of three years. '
              r'Every three months the 15 ports and the supply well are sampled and analysed with the errors of '
              r'the test laboratory and its reporting limits; after every campaign each method gives the law of '
              r'the depth at the supply well and the probability that its next pumped sample exceeds ' +
              f(P['Clim'], 0) + r' mg/L, which happens after ' + pc(X8['base'], 1) + r' of the campaigns. The '
              r'methods are the exact filter (Theorem 5, pruning at $10^{-6}$), moment matching after every '
              r'campaign (the filter with $L=0$, of the Tobit type ' + cite('allik2016') + r'), the Kalman filter '
              r'with the events dropped, the Kalman filter with every event clipped at its bound, and a stochastic '
              r'ensemble Kalman filter of 100 members with clipped events, the practice of Gaussian anamorphosis.'))
    tb = []
    for k in (ie, iw, idr, ic, ik_):
        tb.append([X8['names'][k][0].upper() + X8['names'][k][1:], f(X8['rmse'][k], 2), f(X8['bias'][k], 2),
                   f(X8['cover'][k], 3), f(X8['width'][k], 2), f(X8['brier'][k], 4),
                   f(X8['falarm'][k], 1), f(X8['miss'][k], 1), f(X8['time'][k], 1)])
    add(('cap', r'Table {{tbcompare}}. Three years of monitoring, ' + str(X8['nt']) + r' twins of 12 campaigns: '
                r'root mean square error and mean error of the depth at the supply well (m), coverage and mean '
                r'width (m) of its 90% interval, Brier score of the probability that the next pumped sample '
                r'exceeds ' + f(P['Clim'], 0) + r' mg/L, false alarms and missed exceedances per 100 campaigns '
                r'for an alarm at a probability above ' + f(X8['pstar'], 1) + r', and the time of one run of '
                r'three years (s).'))
    add(('table', ['Method', 'RMSE', 'Bias', 'Cover', 'Width', 'Brier', 'False', 'Missed', 'Time'], tb,
         [3.6, 1.4, 1.4, 1.4, 1.4, 1.6, 1.4, 1.5, 1.4], 9))
    db = X8['dbrier']
    dse = X8['dbrier_se']
    add(('p', r'The exact filter has a root mean square error of ' + f(X8['rmse'][ie], 2) + r' m, covers the truth '
              r'with ' + f(X8['cover'][ie], 3) + r' of its intervals and has the lowest Brier score, ' +
              f(X8['brier'][ie], 4) + r' (Table {{tbcompare}}). Dropping the events raises the error to ' +
              f(X8['rmse'][idr], 2) + r' m and the Brier score by ' + f(db[idr], 4) + r' $\pm$ ' + f(dse[idr], 4) +
              r'; clipping them gives ' + f(X8['rmse'][ic], 2) + r' m, a coverage of ' + f(X8['cover'][ic], 3) +
              r' and ' + f(db[ic], 4) + r' $\pm$ ' + f(dse[ic], 4) + r'; the ensemble filter gives ' +
              f(X8['rmse'][ik_], 2) + r' m, ' + f(X8['cover'][ik_], 3) + r' and ' + f(db[ik_], 4) + r' $\pm$ ' +
              f(dse[ik_], 4) + r'. Moment matching after every campaign stays close to the exact filter (' +
              f(X8['rmse'][iw], 3) + r' m, Brier score higher by ' + small(db[iw], 1) + r' $\pm$ ' +
              small(dse[iw], 1) + r'), which is what Theorem 5(ii) leads one to expect when the old events lose '
              r'their influence within two campaigns. The Brier scores of clipping and of the ensemble filter '
              r'exceed that of the exact filter by less than two standard errors: their loss shows in the error of '
              r'the depth and in intervals that are too narrow, rather than in the forecast of the next sample. '
              r'The decisions show the two kinds of error. With an alarm at a probability above ' +
              f(X8['pstar'], 1) + r', the exact filter raises ' + f(X8['falarm'][ie], 1) + r' false alarms and '
              r'misses ' + f(X8['miss'][ie], 1) + r' exceedances per 100 campaigns. With the events dropped, the '
              r'depth is too shallow by ' + f(-X8['bias'][idr], 2) + r' m on average (Proposition 2) and the false '
              r'alarms rise to ' + f(X8['falarm'][idr], 1) + r', for ' + f(X8['miss'][idr], 1) + r' misses; with '
              r'them clipped, the intervals cover the truth ' + pc(X8['cover'][ic], 0) + r' of the time and the '
              r'misses rise to ' + f(X8['miss'][ic], 1) + r', for ' + f(X8['falarm'][ic], 1) + r' false alarms '
              r'(Fig. {{fcompare}}). The exact filter carried a median of ' + str(int(X8['qmed'])) + r' events and '
              r'never more than ' + str(int(X8['qmax'])) + r', and three years took ' + f(X8['time'][ie], 1) +
              r' s.'))
    assert X8['brier'][ie] <= min(X8['brier']) + 1e-12
    assert X8['rmse'][ie] < min(X8['rmse'][idr], X8['rmse'][ic], X8['rmse'][ik_])
    assert db[ic] < 2 * dse[ic] and db[ik_] < 2 * dse[ik_] and db[idr] > 3 * dse[idr]
    assert X8['bias'][idr] < -0.3 and X8['falarm'][idr] > X8['falarm'][ie] and X8['miss'][ic] > X8['miss'][ie]
    assert X8['cover'][ic] < 0.6 and X8['cover'][ik_] < 0.6
    add(('img', 'fcompare', 16.5))
    add(('cap', r'Fig. {{fcompare}}. Three years of monitoring (E8). (a) Root mean square error of the depth at the '
                r'supply well after each campaign, (b) coverage of its 90% interval and (c) Brier score of the '
                r'probability that the next pumped sample exceeds ' + f(P['Clim'], 0) + r' mg/L, for the exact '
                r'filter, moment matching, dropped events, clipped events and the ensemble Kalman filter, over ' +
                str(X8['nt']) + r' twins.'))
    return B
