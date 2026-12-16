"""MIRAGE-GO article, part D: verification on the synthetic aquifer (Section 8). Every number is read from
res/mirage_go.json (mg_collect.m)."""
from math import log10, pi, sqrt

from mirage_common import cite, f, g, pc, sci, sci_up, sig


def part(R, s):
    B = []
    add = B.append
    P, L, Ln, Fo, D = R['par'], R['lift'], R['learn'], R['forget'], R['deceive']
    E2, E3, E4, E5 = Ln['E2'], Ln['E3'], Ln['E4'], Ln['E5']
    cl = R['clay']
    w = E2['heads']['windows']
    iw = {round(x, 3): i for i, x in enumerate(w)}

    def ps(goal, yr, key='heads'):
        return E2[key]['post_sd'][goal][iw[round(yr, 3)]]

    # ------------------------------------------------------------------------------------------- 8.1 aquifer
    add(('h', '#. Verification on a synthetic aquifer <<synth>>'))
    add(('h2', '#.#. The test aquifer'))
    Kv_md = P['clay_Kv'] / 365.25
    add(('p', r'The test aquifer is a phreatic strip ' + f(P['L'] / 1000, 0) + r' km long, divided into ' +
              str(P['N']) + r' cells of ' + f(P['L'] / P['N'], 0) + r' m, with specific yield ' + f(P['Sy'], 2) +
              r' and transmissivity ' + f(P['T'] / 365.25, 0) + r' m²/d. The sea is a fixed head at $x=0$, reached '
              r'through half a cell, and the inland end is closed. A clay layer ' + f(cl['Sp'] / P['clay_Ss'], 0) +
              r' m thick, with specific storage ' + f(P['clay_Ss'] * 1000, 0) + r'$\times10^{-3}$ m⁻¹ and a closed '
              r'far face, lies under every cell; its vertical conductivity, ' + sci(Kv_md, 1) + r' m/d, is chosen '
              r'so that the slowest compartment has the rate $a_1=' + f(P['a1'], 2) + r'$ per year and the horizon '
              r'$1/(2a_1)=' + f(cl['horizon'], 0) + r'$ years. The layer is represented by its first three '
              r'compartments (Proposition 1(b)), with rates ' + ', '.join(f(a, 2) for a in cl['a']) +
              r' per year and capacities ' + ', '.join(f(x, 4) for x in cl['s']) + r'; the remainder, ' +
              f(cl['lumped'], 4) + r' or ' + pc(cl['eps'], 1) + r' of $S^{\prime}$, is added to the storage of '
              r'the cells. A supply well at ' + f(P['xw'] / 1000, 1) + r' km pumps the unlicensed abstraction $E$. '
              r'Four piezometers at ' + ', '.join(f(x / 1000, 2) for x in P['xobs']) + r' km are read monthly with '
              r'errors of ' + f(P['sig_obs'], 2) + r' m; a tide gauge with errors of ' + f(P['sig_gauge'], 2) +
              r' m is added in some runs. Table {{tbpar}} lists the unknowns and their priors, and the four goals: '
              r'the mean initial head of the first kilometre, the mean legacy of the slowest compartment over the '
              r'strip, the offset of the sea and the abstraction.'))
    add(('cap', 'Table {{tbpar}}. Unknowns of the synthetic aquifer and their priors. Fields have exponential '
                'covariances with the correlation length given. Abstraction is in m³/d per km of coast.'))
    add(('table', ['Unknown', 'Kind', 'Prior'], [
        [r'Initial head $\mathbf{h}(0)$', 'initial condition', f'sd {f(P["sd_h0"], 2)} m, length {f(P["ell"] / 1000, 0)} km'],
        [r'Legacy of compartments 1 and 2, $\boldsymbol{\ell}_1$, $\boldsymbol{\ell}_2$', 'initial condition',
         f'sd {f(P["sd_leg"], 2)} m each, length {f(P["ell"] / 1000, 0)} km'],
        [r'Legacy of compartment 3', 'initial condition', 'zero: starts in equilibrium (Proposition 3)'],
        [r'Sea-level anomaly $\eta(t)$', 'boundary, anomaly',
         f'Ornstein–Uhlenbeck, sd {f(P["sig_eta"], 2)} m, {f(P["tau_eta"], 0)} yr'],
        [r'Sea-level offset $\eta_0$', 'boundary, constant', f'sd {f(P["sd_eta0"], 2)} m'],
        [r'Recharge anomaly $r(t)$', 'boundary, anomaly',
         f'Ornstein–Uhlenbeck, sd {f(P["sig_rho"], 2)} m/yr, {f(P["tau_rho"], 1)} yr'],
        [r'Unlicensed abstraction $E$ at 1.5 km', 'boundary, constant', f'sd {f(P["sd_E"], 0)}'],
        [r'Uniform recharge error $\delta R$ and uniform closure $c_u$', 'boundary, constant (aliased pair)',
         f'sd {f(P["sd_dR"], 2)} m/yr each'],
        [r'Closure $\theta_1,\dots,\theta_4$ on hats at 1, 2, 3, 4 km', 'boundary, constant (omitted)',
         f'sd {f(P["sd_th"], 2)} m/yr each, half width {f(P["hw"] / 1000, 0)} km'],
    ], [6.6, 4.4, 5.6], 9.5))
    add(('p', r'All posteriors are computed exactly: the batch law of Eq. [[batch]] with the transition and the '
              r'process noise of the block exponential ' + cite('vanloan1978') + r', the posterior of Eq. [[post]] '
              r'by Cholesky factors, and the Kalman filter for records longer than 30 years. Synthetic twins are '
              r'drawn from the full prior and simulated with the same discrete model, so that Monte Carlo error is '
              r'the only difference between a prediction and its check.'))

    # ------------------------------------------------------------------------------------------- 8.2 lift
    st, lg, op = L['step'], L['legacy'], L['open']
    add(('h2', '#.#. Compartments'))
    add(('p', r'Fig. {{lift}} compares the compartments of Proposition 1 with a finite-difference solution of '
              r'Eq. [[diff]] (400 nodes, matrix exponential). For the closed face, the exact series of 2000 '
              r'compartments matches the finite differences to ' + sci(st['err_fd_series'], 1) + r' of $S^{\prime}$ '
              r'after a step of the aquifer head and to ' + sci(lg['err_fd_series'], 1) + r' while a legacy '
              r'$u_0=-\lambda\zeta/\ell$ recovers. For that legacy, $h_j(0)-h(0)=-\lambda(-1)^{j+1}\,2/((2j-1)\pi)$; '
              r'the closed form agrees with quadrature and gives the volume $V_0=-S^{\prime}/2$ per unit '
              r'$\lambda$ to ' + sci_up(abs(lg['V0'] + 0.5)) + r'. The truncation errors after a step, ' +
              ', '.join(f(st[f'K{k}']['max_err'], 3) for k in (1, 2, 3)) + r' of $S^{\prime}$ for $K=1,2,3$, are '
              r'attained at $t=0$ and equal $\varepsilon_K$ to three digits (ratios to the bound ' +
              ', '.join(f(st[f'K{k}']['max_ratio_to_bound'], 3) for k in (1, 2, 3)) + r'). With the legacy the '
              r'errors are ' + ', '.join(f(lg[f'K{k}']['max_err'], 4) for k in (1, 2, 3)) + r', below the bound '
              r'by the factors ' + ', '.join(f(lg[f'K{k}']['max_ratio_to_bound'], 2) for k in (1, 2, 3)) + r'. For '
              r'the open face the series matches the finite differences to ' + sci(op['step_err'], 1) + r' of '
              r'$S^{\prime}/3$ after a step and to ' + sci(op['legacy_err'], 1) + r' for the legacy '
              r'$u_0=-\lambda(1-\zeta/\ell)^2$, whose compartments start at $h_j(0)-h(0)=-\lambda\big(1-2(1-(-1)^j)/'
              r'(j\pi)^2\big)$. The truncation fractions of the open face, ' +
              ', '.join(f(op[f'K{k}']['eps'], 3) for k in (1, 2, 3, 4)) + r' for $K=1$ to 4, decrease more slowly '
              r'than those of the closed face, because the capacities fall like $j^{-2}$ rather than '
              r'$(2j-1)^{-2}$; the bound is again attained (largest ratio ' +
              f(max(op[f'K{k}']['max_ratio_to_bound'] for k in (1, 2, 3, 4)), 4) + r').'))
    add(('img', 'lift', 16.5))
    add(('cap', r'Fig. {{lift}}. Exact compartments of a clay layer (Proposition 1). (a) Water taken by a layer with '
                r'a closed far face after a unit step of the aquifer head, in units of $S^{\prime}$: finite '
                r'differences (circles), the exact series (black) and its truncations to $K=1,2,3$ compartments '
                r'with the remainder added to the aquifer storage (dashed). (b) Open far face: water taken into '
                r'storage, $Q(t)-c_0\int_0^th\,\mathrm{d}\tau$, after a unit step (black) and while the legacy '
                r'$-(1-\zeta/\ell)^2$ recovers (orange), in units of $S^{\prime}/3$. (c) Truncation error of panel '
                r'(a) (solid) and the bound of Eq. [[trunc]] (dotted).'))

    # ------------------------------------------------------------------------------------------- 8.3 learn
    E1 = Ln['E1']
    add(('h2', '#.#. What the record learns'))
    nst = P['N'] * (P['Kc'] + 1)
    add(('p', r'The matrix $\mathbf{A}$ of the test aquifer is self-adjoint in the storage product to round-off, '
              r'and its eigenvalues are real. Its slowest rate, $\lambda_1=' + f(E1['slowest_rates'][0], 4) +
              r'$ per year, lies just below $a_1$, and exactly ' + str(E1['n_le_a1']) + r' of the ' + str(nst) +
              r' eigenvalues are not faster than $a_1$, the least number that Corollary 1 allows. The aquifer, '
              r'whose own modes decay in months, therefore keeps ' + str(E1['n_le_a1']) + r' modes with horizons '
              r'of about ' + f(E3['modal_horizon'][0], 1) + r' years.'))
    add(('p', r'Fig. {{learn}}a shows the posterior standard deviation of the four goals against the length of the '
              r'record. The initial head of the first kilometre falls from the prior ' + f(E2['heads']['prior_sd'][0], 3) +
              r' m to ' + f(ps(0, 1 / 12), 3) + r' m after one month and ' + f(ps(0, 0.25), 4) + r' m after three '
              r'months, and then stops: after 30 years it is ' + f(ps(0, 30), 4) + r' m. The record bound of Theorem '
              r'1(i), computed from the Stein equation, is ' + f(E2['inf_bound'][0], 4) + r' m; the simpler bound '
              r'with $\kappa$ is ' + sci(E2['kappa_bound'][0], 1) + r' m, valid but weak because $c_H=' +
              f(E2['cH'], 0) + r'$ is large. A tide gauge lowers the plateau to ' + f(ps(0, 30, 'gauge'), 4) +
              r' m. The legacy of the slowest compartment is not learnt at all: its standard deviation is ' +
              f(ps(1, 30), 4) + r' m after 30 years against the prior ' + f(E2['heads']['prior_sd'][1], 4) +
              r' m, although the bound with observation errors alone would allow ' + f(E2['heads']['lower_bound'][1][-1], 3) +
              r' m. The difference is the process noise: the anomalies of the sea and of the recharge move the '
              r'heads by more than the slow release of the clay, and the bound of Theorem 1(i) ignores them. The '
              r'offset of the sea, a constant boundary term, falls from ' + f(E2['heads']['prior_sd'][2], 3) +
              r' m to ' + f(ps(2, 1), 4) + r' m after one year and ' + f(ps(2, 30), 4) + r' m after 30 years. The '
              r'abstraction falls from ' + f(E2['heads']['prior_sd'][3], 0) + r' to ' + f(ps(3, 1), 1) + r', ' +
              f(ps(3, 10), 2) + r' and ' + f(ps(3, 30), 2) + r' m³/d per km after 1, 10 and 30 years; the slope of '
              r'$\log\mathrm{Var}(E\mid\mathbf{Y})$ against $\log n$ is ' + f(E4['slope_var_E'], 3) + r', the rate '
              r'of Theorem 1(iii).'))
    add(('p', r'Fig. {{learn}}b is the information clock of Theorem 1(ii) for the directions of the initial state '
              r'that carry the two initial goals. Half of the information that 30 years hold about the initial head '
              r'arrives within ' + f(E3['half_time'][0] * 12, 0) + r' months and 90% within ' +
              f(E3['time90'][0], 1) + r' years. For the legacy the half arrives after ' + f(E3['half_time'][1], 1) +
              r' years and 90% after ' + f(E3['time90'][1], 1) + r' years, slower than the single mode '
              r'$1-\mathrm{e}^{-2a_1t}$ (dashed) because the legacy direction mixes the slow modes with faster ones '
              r'that cancel in the early readings. The information of every reading stays below the envelope '
              r'$c_H\mathrm{e}^{-2\lambda_1t}\|\mathbf{w}\|_M^2$; the largest ratios are ' +
              f(E3['max_ratio_to_envelope'][0], 3) + ' and ' + sci(E3['max_ratio_to_envelope'][1], 1) + '.'))
    add(('p', r'Fig. {{learn}}c tests parts (iii) and (iv). The product $n\,\mathrm{Var}(E\mid\mathbf{Y})$ settles '
              r'to about ' + sig(E4['n_times_var_E'][-1], 2) + r' after five years. The uniform recharge error '
              r'$\delta R$ and the uniform closure $c_u$ enter through the same vector: the standard deviation of '
              r'their sum falls from ' + f(E4['sd_sum'][0], 4) + r' to ' + f(E4['sd_sum'][-1], 4) + r' m/yr in 30 '
              r'years, while that of their difference stays at the prior, ' + f(E4['sd_dif'][-1], 4) + r' m/yr, '
              r'for every length of the record.'))
    add(('img', 'learn', 16.5))
    add(('cap', r'Fig. {{learn}}. What the record learns (Theorem 1). (a) Posterior standard deviation of the four '
                r'goals over their prior against the length of the record, with heads alone (solid) and with a tide '
                r'gauge (dashed); dotted: the record bound for the initial head and for the legacy. (b) Information '
                r'clock: share of the information of a 30-year record that has arrived by the time of the '
                r'observation, for the initial head and the legacy; dashed: one mode with the rate $a_1$. (c) '
                r'Accumulation: $n\,\mathrm{Var}(E)$ normalised by its value at 30 years, and the standard deviations '
                r'of the difference and the sum of the aliased pair $\delta R$, $c_u$ over their priors.'))
    add(('p', r'The ensemble smoother was run with ' + str(E5['Ns'][0]) + r' to ' + str(E5['Ns'][-1]) + r' members '
              r'and ' + str(E5['reps']) + r' repetitions on a ten-year record of ' + str(E5['ndata']) + r' readings; '
              r'every member carries its own process noise and the observations are perturbed. The root mean '
              r'squared error of the ensemble mean, in units of the exact posterior standard deviation, falls '
              r'from ' + f(sum(E5['rms_mean_err'][0]) / 4, 2) + r' to ' + f(sum(E5['rms_mean_err'][-1]) / 4, 2) +
              r' (average of the four goals), with slope ' + f(E5['slope_mean'], 2) + r' in $\log N$, and the '
              r'relative error of the ensemble standard deviation falls from ' + f(sum(E5['rms_sd_err'][0]) / 4, 2) +
              r' to ' + f(sum(E5['rms_sd_err'][-1]) / 4, 3) + r', with slope ' + f(E5['slope_sd'], 2) + r' '
              r'(Proposition 2). Small ensembles are far from the exact posterior here because ' +
              str(E5['ndata']) + r' readings are assimilated at once. The constraint that the fastest compartment '
              r'starts in equilibrium holds to ' + sci_up(E5['constraint_prior']) + r' in the prior members and to ' +
              sci_up(E5['constraint_post']) + r' after the update (Proposition 3).'))

    # ------------------------------------------------------------------------------------------- 8.4 forget
    F1, F2, F3, F4 = Fo['F1'], Fo['F2'], Fo['F3'], Fo['F4']
    nout = sum(abs(z) > 1.6448536 for z in F3['zE'])
    add(('h2', '#.#. Forgetting'))
    add(('p', r'Two Kalman filters were started 0.5 m apart in every head and compartment state and run over the '
              r'same ten-year record (Fig. {{forget}}a, b). The prior is singular because of the equilibrium '
              r'constraint, so $V_k$ is evaluated in coordinates scaled by the prior standard deviations, with a '
              r'floor of $10^{-9}$ on the scaled covariances; the floor moves no head by more than ' +
              sci_up(F1['floor_shift']) + r' m. $V_k$ never increased (largest ratio $V_k/V_{k-1}=' +
              f(F1['max_ratio'], 5) + r'$) and fell from ' + f(F1['V0'], 1) + r' to ' + f(F1['V'][-1], 2) +
              r' in ten years. The largest gap between the two filters in the heads fell from ' +
              f(F1['head_gap'][0], 4) + r' m after the first month to ' + sci(F1['head_gap'][-1], 1) + r' m, while the '
              r'gap in $E$, in units of its posterior standard deviation, fell from ' + f(F1['gapE_over_sd'][0], 2) +
              r' to ' + f(F1['gapE_over_sd'][-1], 3) + r': the constant terms forget the wrong start only as fast '
              r'as they are learnt. A filter started with a prior covariance ten times too large had a head '
              r'covariance within ' + pc(F2['cov_gap'][11], 1) + r' of the correct one after a year and within ' +
              pc(F2['cov_gap'][-1], 1) + r' after ten.'))
    add(('p', r'A source of 0.08 m/yr on the hat at 3 km, absent from the model, makes the free model drift by ' +
              f(F3['free_drift'][-1], 2) + r' m in ten years, while the filter keeps the largest head error below ' +
              f(max(F3['filter_err']), 3) + r' m (Fig. {{forget}}c), as Theorem 2(iii) promises. The price is paid '
              r'elsewhere (Fig. {{forget}}d): the filter explains the missing water by the abstraction, whose '
              r'standardized error reaches ' + f(F3['zE'][-1], 2) + r' after ten years and lies outside the nominal '
              r'90% band in ' + str(nout) + r' of the ' + str(len(F3['zE'])) + r' months. With inflation '
              r'$\mathbf{Q}\succeq q\mathbf{I}$, $q=' + sci(F4['q'], 0)[1:-1] + r'$, in scaled coordinates, '
              r'$\epsilon=' + sci(F4['eps'], 1)[1:-1] + r'$; the largest ratio $V_k/V_{k-1}$ was ' +
              f(F4['max_ratio_V'], 4) + r', below the factor $(1+\epsilon)^{-1}$, and the largest error caused by '
              r'the missing source, ' + f(F4['sup_D'], 1) + r' in the norm of Eq. [[supD]], lay below the bound ' +
              sci(F4['bound'], 1) + r'.'))
    add(('img', 'forget', 16.5))
    add(('cap', r'Fig. {{forget}}. Forgetting (Theorem 2). (a) The Lyapunov function $V_k$ of two filters started '
                r'0.5 m apart, over its initial value. (b) Their largest gap in the initial heads (m) and their gap '
                r'in $E$ over its posterior standard deviation. (c) Largest head error of the free model and of the '
                r'filter when the truth has a source of 0.08 m/yr at 3 km that the model lacks. (d) Standardized '
                r'error of $E$ in that run, with the nominal 90% band.'))

    # ------------------------------------------------------------------------------------------- 8.5 deception
    D1, D3, D4, D5, D6, D7, D8, D9 = (D['D1'], D['D3'], D['D4'], D['D5'], D['D6'], D['D7'], D['D8'], D['D9'])
    yrs = D1['years']
    i1, i3, i10, i30 = (yrs.index(t) for t in (1, 3, 10, 30))
    rhoE = [sqrt(D1['rho2'][3][i]) for i in (i1, i3, i10, i30)]
    add(('h2', '#.#. Deception'))
    add(('p', r'In the deception tests the truth carries the closure $\theta_1,\dots,\theta_4$ and three analysts read '
              r'the same four piezometers. The complete analyst faces a truth without closure and omits it; the '
              r'reduced analyst omits a closure that is there; the honest analyst carries it. For each analyst, '
              + f'{D1["ntw"]:,}'.replace(',', ' ') + r' twins were drawn from the full prior, first with a closure of '
              r'mean zero and then with a mean of half its prior standard deviation. Table {{twins}} compares the '
              r'coverage of the nominal 90% interval and the root mean square of the standardized error with the '
              r'predictions of Theorem 3; the standard error of a coverage from the twins is ' +
              f(D1['twins']['y10']['se_cov90'], 4) + r'.'))
    rows = []
    gl = ['Initial head', 'Legacy', r'Offset $\eta_0$', r'Abstraction $E$']
    for gi, gn in enumerate(gl):
        for key, yr in (('y10', 10), ('y30', 30)):
            T = D1['twins'][key]
            rows.append([gn if key == 'y10' else '', f'{yr}', f(sqrt(D1['rho2'][gi][yrs.index(yr)]), 2),
                         f(T['pred_cov90'][gi], 3), f(T['cov90_M'][gi], 3), f(T['pred_cov90b'][gi], 3),
                         f(T['cov90_Mb'][gi], 3), f(T['cov90_H'][gi], 3), f(T['cov90_C'][gi], 3),
                         f(T['pred_rmsz'][gi], 2), f(T['rmsz_M'][gi], 2)])
    add(('cap', r'Table {{twins}}. Coverage of the nominal 90% interval after 10 and 30 years. Reduced analyst: '
                r'Theorem 3 against the twins, for a closure of mean zero and for a mean of half a prior standard '
                r'deviation ($\beta\ne0$). Honest and complete analysts: twins. Last columns: root mean square of '
                r'the standardized error $Z$ of the reduced analyst (mean zero).'))
    add(('table', ['Goal', 'Years', r'$\rho$', 'Reduced, Theorem 3', 'Reduced, twins',
                   r'Reduced, $\beta\ne0$, Theorem 3', r'Reduced, $\beta\ne0$, twins', 'Honest, twins',
                   'Complete, twins', r'RMS $Z$, Theorem 3', r'RMS $Z$, twins'],
          rows, [2.2, 1.1, 1.2, 1.55, 1.35, 1.65, 1.5, 1.35, 1.45, 1.4, 1.25], 8.5))
    add(('p', r'Predicted and observed coverages agree within the Monte Carlo error for every goal, record and '
              r'analyst. The honest and the complete analysts are nominal. The reduced analyst is nominal for the '
              r'initial head, whose estimate rests on the first months, and is slightly deceived for the legacy and '
              r'the offset of the sea. For the abstraction the deception index is ' +
              ', '.join(f(r, 1) for r in rhoE[:3]) + r' and ' + f(rhoE[3], 1) + r' after 1, 3, 10 and 30 years '
              r'(Fig. {{deceive}}): the nominal 90% interval covers the truth ' +
              wl([pc(D1['cov90'][3][i], 0) for i in (i1, i3, i10, i30)]) + r' of the time. After ten years the '
              r'reduced analyst reports a standard deviation of ' + f(D1['sd_reduced'][3][i10], 2) + r' m³/d per km, '
              r'the true error is ' + f(D8['cands']['rmse_true'][0], 1) + r' and the honest analyst reports ' +
              f(D1['sd_honest'][3][i10], 1) + r'. The order of Corollary 5 holds, and the price of honesty, ' +
              f(D1['price'][3][i10], 0) + r', is far below the inflation of the squared error, $1+\rho^2=' +
              f(1 + D1['rho2'][3][i10], 0) + r'$.'))
    add(('img', 'deceive', 16.5))
    add(('cap', r'Fig. {{deceive}}. Deception of the reduced analyst, who omits the closure (Theorem 3). (a) Coverage '
                r'of the nominal 90% interval for the four goals against the length of the record: Theorem 3 '
                r'(lines) and twins of the reduced (filled) and honest (open) analysts. (b) Deception index $\rho$. '
                r'(c) Abstraction $E$: the standard deviation reported by the reduced analyst, the true error of its '
                r'estimate, the honest standard deviation and the prior standard deviation.'))

    # angles table
    rowsA = []
    names = {'E | th1': r'$E$ against $\theta_2$ (hat at 2 km)', 'E | all hats': r'$E$ against $\theta_1,\dots,\theta_4$',
             'eta0 | th0': r'$\eta_0$ against $\theta_1$ (hat at 1 km)',
             '(eta0,E) | hats': r'$(\eta_0,E)$ against $\theta_1,\dots,\theta_4$', 'dR | cu': r'$\delta R$ against $c_u$'}
    maxrel = 0
    for d in D3:
        cs = d['cos'] if isinstance(d['cos'], list) else [d['cos']]
        ge = d['gen_eig'] if isinstance(d['gen_eig'], list) else [d['gen_eig']]
        oo = d['one_over_sin2'] if isinstance(d['one_over_sin2'], list) else [d['one_over_sin2']]
        rowsA.append([names[d['name']], ', '.join(f(c, 4) for c in cs), ', '.join(g(x, 4) for x in oo),
                      ', '.join(g(x, 4) for x in ge), sci(d['rel_err'], 0)])
        maxrel = max(maxrel, d['rel_err'])
    add(('p', r'Table {{tangles}} checks Theorem 4. For five pairs of carried and omitted terms the cosines of the '
              r'principal angles were computed from the whitened, prior-augmented signatures of Eq. [[whiten]], and '
              r'the eigenvalues of the pencil $(\mathbf{C}^{(\theta)},\mathbf{C}^{(0)})$ from the exact posteriors. '
              r'They agree to ' + sci_up(maxrel) + r'. Carrying one hat costs the abstraction little, a factor of ' +
              f(D3[0]['gen_eig'], 2) + r'; carrying all four costs ' + f(D3[1]['gen_eig'], 0) + r', because the '
              r'four hats together span a signature nearly parallel to that of the well (cosine ' +
              f(D3[1]['cos'], 4) + r'). The offset of the sea is nearly immune to the hat next to the sea.'))
    add(('cap', r'Table {{tangles}}. Price of honesty after ten years (Theorem 4): cosines of the principal angles, '
                r'$1/\sin^2\vartheta$, and the eigenvalues of the pencil of the exact posteriors.'))
    add(('table', ['Carried against omitted', r'$\cos\vartheta_k$', r'$1/\sin^2\vartheta_k$',
                   r'Eigenvalues of $(\mathbf{C}^{(\theta)},\mathbf{C}^{(0)})$', 'Relative difference'],
          rowsA, [5.6, 2.6, 2.9, 3.3, 2.2], 9.5))
    add(('p', r'Corollary 4 was tested with a flat prior on the abstraction and the hat at 2 km as the only '
              r'omission (Fig. {{angles}}a). Over records of 1 to 30 years $\cos^2\vartheta$ settles between ' +
              f(D4['cos2'][0], 3) + r' and ' + f(D4['cos2'][-1], 3) + r', the SNR grows from ' + f(D4['snr'][0], 2) +
              r' to ' + f(D4['snr'][-1], 0) + r', and $\rho^2$ grows from ' + f(D4['rho2'][0], 2) + r' to ' +
              f(D4['rho2'][-1], 0) + r' with slope ' + f(D4['slope_log_rho2'], 3) + r' in log–log scale, while '
              r'$\Pi$ rises from ' + f(D4['price'][0], 2) + r' to ' + f(D4['price'][-1], 2) + r' and stays below '
              r'$1/\sin^2\vartheta=' + f(1 / (1 - D4['cos2'][-1]), 2) + r'$. The identity $1/\Pi+\rho^2/(1+\mathrm{SNR})'
              r'=1$ holds to ' + sci_up(max(abs(x) for x in D4['identity']) or 1e-16) + r'. Aliasing gives the '
              r'extreme case: when $\delta R$ is estimated and the uniform closure $c_u$ is omitted, the signatures '
              r'coincide (difference ' + sci(D5['signature_gap'], 0) + r'), and $\rho^2$ grows from ' +
              f(D5['rho2'][0], 3) + r' after one year to ' + f(D5['rho2'][9], 2) + r' and ' + f(D5['rho2'][29], 2) +
              r' after 10 and 30 years, with coverages of ' + wl([pc(D5['cov90'][i], 0) for i in (0, 9, 29)]) + r'.'))
    add(('p', r'A meter of the abstraction with a standard deviation of ' + f(D6['sd_meter'], 0) + r' m³/d per km '
              r'(Corollary 2) changes $\rho^2$ from ' + f(D6['rho2_old'], 1) + r' to ' + f(D6['rho2_new'], 2) +
              r', as Eq. [[dilute]] predicts to ' + sci_up(D6['rel_err']) + r'. To bring $\rho$ below one it would '
              r'need a standard deviation below $\sigma_r/\sqrt{\rho^2-1}=' +
              f(D6['sd_old'] / sqrt(D6['rho2_old'] - 1), 2) + r'$. For the honest analyst the same meter lowers the '
              r'standard deviation of $E$ from ' + f(D6['sd_honest_old'], 1) + r' to ' + f(D6['sd_honest_new'], 1) +
              r'. The deception spectrum over the ' + str(D7['dim']) + r' goals spanned by the initial heads of '
              r'the cells, the legacy, $\eta_0$ and $E$ has ' + str(D7['n_lead']) + r' positive eigenvalues, ' +
              ', '.join(g(x, 3) for x in D7['eigs'][:4]) + r', as many as there are omitted hats; the rest are '
              r'below ' + sci_up(max(abs(x) for x in D7['eigs'][4:])) + r' (Fig. {{design}}a). The worst goal '
              r'reaches $\rho^2=' + f(D7['worst_rho2'], 1) + r'$, a little more than the abstraction alone, ' +
              f(D7['named_rho2'][3], 1) + r', by adding to it a contrast between the initial heads of the first '
              r'three kilometres and those inland (Fig. {{design}}b). A random goal projected on the immune '
              r'subspace has $\rho^2=' + (r'0$ to round-off' if abs(D7['immune_rho2']) < 1e-12 else sci(D7['immune_rho2'], 0) + r'$') +
              r': for such goals the reduced analyst is honest whatever the hats do.'))
    lr = D9['long_rho2_legacy']
    add(('p', r'Corollary 3 was tested by an analyst who starts the clay in equilibrium, that is, omits the legacy '
              r'(Fig. {{angles}}c). The deception of the abstraction rises while the legacy is visible, peaks at '
              r'$\rho^2=' + f(D9['peak_rho2_E'], 3) + r'$ after ' + str(D9['peak_year_E']) + r' years and then decays '
              r'with slope ' + f(D9['slope_legacy_late'], 3) + r' in log–log scale, to ' + f(lr[299], 3) + r' after '
              r'300 years (Kalman filter, which reproduces the batch law to ' + sci_up(D9['kf_check']) + r'). The '
              r'omitted closure, persistent, makes $\rho^2$ grow with slope ' + f(D9['slope_closure_late'], 3) +
              r'. A longer record cures the first omission and worsens the second.'))
    add(('img', 'angles', 16.5))
    add(('cap', r'Fig. {{angles}}. Deception against price. (a) Corollary 4 for the abstraction with the hat at 2 km '
                r'omitted: $\rho^2=\cos^2\vartheta\,\mathrm{SNR}$ against its exact value, the price $\Pi$ and the '
                r'bound $1/\sin^2\vartheta$. (b) Theorem 4: price of honesty from the exact posteriors against '
                r'$1/\sin^2\vartheta$ for the five pairs of Table {{tangles}}. (c) Corollary 3: $\rho^2$ of the '
                r'abstraction when the legacy (transient) or the closure (persistent) is omitted; circles: batch '
                r'law, lines to 300 years: Kalman filter; black lines: slopes $n^{-1}$ and $n$.'))

    Rs = R['residual']
    assert abs(Rs['mc_excess'] - Rs['visible_energy']) < 3 * Rs['mc_excess_se']
    add(('p', r'Proposition 5 and Corollary 6 were checked for the abstraction after ten years, with the four hats '
              r'omitted (script mg_exp_residual.m). The deception index computed from the projected signal '
              r'$\mathbf{P}_b\hat{\mathbf{G}}_{\theta}^{\prime}\boldsymbol{\theta}$ alone, $\rho^2=' +
              f(Rs['rho2_aligned'], 1) + r'$, equals that of the reduced posterior to ' + sci_up(Rs['rho2_err']) +
              r'. Of the expected energy of the omitted signal in the whitened system, ' + f(Rs['signal_energy'], 1) +
              r', only ' + f(Rs['visible_energy'], 1) + r' (' + pc(Rs['visible_share'], 1) + r') reaches the '
              r'residual, as Eq. [[resid]] states; ' + f'{4000:,}'.replace(',', ' ') + r' twins give ' +
              f(Rs['mc_excess'], 1) + r' $\pm$ ' + f(Rs['mc_excess_se'], 1) + r'. Without the omission the squared '
              r'norm of the residual of the ' + str(Rs['ndata']) + r' readings has the standard deviation ' +
              f(Rs['sd_chi2'], 1) + r', so a one-sided $\chi^2$ test at the 5% level (rejection rate ' +
              pc(Rs['size_mc'], 1) + r' without the omission) detects the omission in ' + pc(Rs['power_mc'], 1) +
              r' of the twins, while the reported 90% interval of the abstraction covers the truth in only ' +
              pc(D1['cov90'][3][i10], 1) + r' of them. The honest posterior gives $R^2=' + f(Rs['R2'], 4) +
              r'=\cos^2\vartheta_1$ and $1/(1-R^2)=' + f(1 / (1 - Rs['R2']), 1) + r'$, the price of Table '
              r'{{tangles}}, to ' + sci_up(Rs['price_identity_err']) + r'.'))

    # ------------------------------------------------------------------------------------------- 8.6 design
    c = D8['cands']
    nm = c['name']
    k = {n_: i for i, n_ in enumerate(nm)}
    pz = [n_ for n_ in nm if n_.startswith('piezometer')][0]
    xb = float(pz.split()[1])
    hs = [x for x in D8['piezo']['sd_honest'] if x is not None]
    rs = [x for x in D8['piezo']['sd_reduced'] if x is not None]
    add(('h2', '#.#. Design'))
    add(('p', r'Eight candidate additions to the ten-year record were ranked (Fig. {{design}}c, d): nothing, a meter '
              r'of the abstraction, a recharge plot on one of the four hats (a direct reading of one $\theta_k$ with '
              r'a standard deviation of 0.005 m/yr), a tide gauge, and the best fifth piezometer. The reduced '
              r'analyst cannot see the recharge plots, so they leave its reported standard deviation of $E$ at ' +
              f(c['sd_reduced'][0], 2) + r' and its true error at ' + f(c['rmse_true'][0], 1) + r'; for the '
              r'honest analyst they lower the standard deviation to ' +
              wl([f(c['sd_honest'][k[f'plot th{j}']], 1) for j in range(4)]) + r'. The tide gauge lowers the '
              r'reported standard deviation to ' + f(c['sd_reduced'][k['tide gauge']], 2) + r' and raises the true '
              r'error to ' + f(c['rmse_true'][k['tide gauge']], 1) + r': by fixing the sea, it makes the estimate '
              r'of $E$ lean harder on the heads that the closure contaminates. The reported ranking puts the gauge '
              r'second of eight, the true error puts it last. A fifth piezometer at ' + f(xb, 0) + r' m, next to the '
              r'well, is the best addition by all three rankings here (reported ' + f(c['sd_reduced'][k[pz]], 2) +
              r', true ' + f(c['rmse_true'][k[pz]], 1) + r', honest ' + f(c['sd_honest'][k[pz]], 1) + r'), and the '
              r'meter is a close second for the honest analyst (' + f(c['sd_honest'][k['meter']], 1) + r') although '
              r'it is useless to the reduced one. Along the strip (Fig. {{design}}c), the honest standard deviation '
              r'varies from ' + f(min(hs), 1) + r' to ' + f(max(hs), 1) + r' with the position of the fifth piezometer, '
              r'a factor of ' + f(max(hs) / min(hs), 1) + r', the reported one only from ' + f(min(rs), 2) + r' to ' +
              f(max(rs), 2) + r'.'))
    add(('img', 'design', 16.5))
    add(('cap', r'Fig. {{design}}. Deception spectrum and design (Proposition 4, Section <<design>>). (a) Eigenvalues '
                r'of the deception pencil over 53 goals: four are positive, as many as the omitted hats. (b) '
                r'Initial-head part of the worst goal. (c) A fifth piezometer anywhere on the strip: reported '
                r'standard deviation of $E$, true error of the reduced estimate and honest standard deviation after '
                r'ten years. (d) The same three numbers for eight candidate additions.'))
    return B


def wl(xs):
    xs = list(xs)
    return ', '.join(xs[:-1]) + ' and ' + xs[-1]
