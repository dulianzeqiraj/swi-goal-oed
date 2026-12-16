"""PR-GO-OED article, part B: computation and synthetic verification (Sections 4 and 5)."""
from prgo_common import cite, cite_t, f, g, pc, sci


def part(R, s):
    B = []
    add = B.append
    E1, E2, E3 = R['E1'], R['E2'], R['E3']
    # ------------------------------------------------------------------------------------------- 4 Computation
    add(('h', '#. Computation <<comp>>'))
    add(('p', '**Moments.** For a linearised model the moments [[moments]] follow from the sensitivities and the '
              'second moment of each prior. For the non-linear model they are estimated by simulation: $N$ '
              'parameter vectors are drawn from each prior, the model is run for each, and the sample moments '
              'of the heads at the candidate wells and of the goal are stored. The same standard normal vectors '
              'are used for every prior, so that differences between priors are not blurred by sampling. This '
              'costs $KN$ model runs, once; no further run is needed for any design, estimate or bound. A second, '
              'independent sample of the same size serves only to validate: every risk reported for the field '
              'site is computed on draws that played no part in the choice of the wells or of the weights.'))
    add(('p', '**Robust risk of a network.** By Theorem 1 the robust risk is the maximum of the concave function '
              '$v(S;P_\\lambda)$ over the simplex. Its gradient is the vector of the risks '
              '$r(\\mathbf{a}_{P_\\lambda},S;P_j)$ (Proposition 1c), so each step moves weight from the member of '
              'the support with the smallest risk to the member with the largest, by an exact line search. '
              'The bracket [[bracket]] is available at every step and the iteration stops when its relative '
              'width falls below $10^{-10}$. A step costs $K$ solves of systems of order $k$.'))
    add(('p', '**The design.** For the sizes of a monitoring network, tens of candidates and a handful of wells, '
              'all designs can be visited. The left inequality of [[bracket]] with the weight on one member '
              'gives a screen: a network whose largest single-prior Bayes risk already exceeds the smallest '
              'robust risk found so far cannot be optimal and is discarded without solving its saddle point. '
              'For larger problems the network is built greedily and improved by exchanges of one well, and '
              'the relaxation of Theorem 3 is solved by projected gradients in $\\mathbf{s}$ and multiplicative '
              'updates of $\\lambda$; the certificate [[cert]] then states how far the network can be from the '
              'optimum. The dual [[dual]] of the dial is minimised by Newton steps in $\\mathbf{a}$ and a '
              'golden-section search in $\\ln t$. An envelope is obtained by joining the moment matrices one '
              'after another: for positive definite $\\mathbf{J}_1$ and '
              '$\\mathbf{J}_2=\\mathbf{L}\\mathbf{L}^{\\top}$ with '
              '$\\mathbf{L}^{-1}\\mathbf{J}_1\\mathbf{L}^{-\\top}=\\mathbf{V}\\boldsymbol{\\Lambda}\\mathbf{V}^{\\top}$, '
              'the matrix $\\mathbf{L}\\mathbf{V}\\max(\\boldsymbol{\\Lambda},\\mathbf{I})\\mathbf{V}^{\\top}'
              '\\mathbf{L}^{\\top}$ dominates both and no matrix below it does.'))
    add(('p', 'All computations are in MATLAB without toolboxes and run unchanged in GNU Octave '
              + cite('code') + '. Every number of this paper is read from the result file that the code writes.'))

    # ------------------------------------------------------------------------------------------- 5 Synthetic
    add(('h', '#. Synthetic verification <<synth>>'))
    add(('h2', '#.#. The statements on random problems'))
    add(('p', f'The statements of Section <<theory>> were checked on {E1["nrep"]} random linear problems with 4 to '
              '16 unknowns, 6 to 14 candidates, 2 to 6 priors with random covariances, half of them with shifted '
              'means, and designs of 2 to 5 sensors. Table {{tbident}} lists the largest error of every identity '
              'and the smallest slack of every inequality. The identities hold to rounding, the saddle point '
              'closes to the tolerance of its solver, and no inequality is violated. Two rows describe how '
              'tight the bounds are on problems without structure: the envelope overstates the robust risk by a '
              f'median factor of {g(E1["envf"][1], 3)}, and the robust optimum lies a median factor of '
              f'{g(E1["relax"][1], 3)} above the lower bound of the relaxation, at most {g(E1["relax"][2], 3)}. '
              'On such problems greedy selection with exchanges found the optimum in '
              f'{pc(E1["greedy"][0], 0)} of the cases and was up to {g(E1["greedy"][1], 3)} times worse, which is '
              'why the field study enumerates.'))
    add(('cap', 'Table {{tbident}}. Verification of the statements on ' + str(E1['nrep']) + ' random linear '
                'problems (experiment E1). Errors are relative; a slack is the amount by which an inequality '
                'holds, relative to the robust risk.'))
    rows = [
        ['Proposition 1(a)', 'risk formula against the covariance of the error; identity [[wrong]]',
         f'{sci(E1["max"]["risk"])}; {sci(E1["max"]["tangent"])}'],
        ['Proposition 1(b)', 'excess risk of other weights', sci(E1['max']['excess'])],
        ['Proposition 1(c)', 'derivative against central differences; smallest slack of concavity',
         f'{sci(E1["max"]["grad"])}; {sci(E1["min"]["concave"])}'],
        ['Theorem 1', 'width of the bracket [[bracket]] at the solution', sci(E1['max']['saddle'])],
        ['Theorem 1', 'equal risks on the support of the least-favourable prior', sci(E1['max']['equal'])],
        ['Theorem 1', 'largest Bayes risk of 30 random mixtures over $R^{*}$, minus one',
         sci(E1['other']) if E1['other'] > 0 else '$<0$'],
        ['Corollary 1', f'{int(E1["immune"][0])} interior cases: '
                        '$|\\mathbf{c}^{*\\top}\\mathbf{C}\\mathbf{c}^{*}|/\\mathbf{c}^{*\\top}\\mathbf{D}\\mathbf{c}^{*}$; '
                        f'{int(E1["ends"][0])} end cases: sign as stated',
         f'{sci(E1["immune"][1])}; all'],
        ['Theorem 2', 'envelope bound over $R^{*}$: smallest, median', f'{g(E1["envf"][0], 4)}; {g(E1["envf"][1], 3)}'],
        ['Theorem 3', 'optimum over certified bound: smallest, median, largest',
         f'{g(E1["relax"][0], 4)}; {g(E1["relax"][1], 3)}; {g(E1["relax"][2], 3)}'],
        ['Theorem 3', 'two sides of the relaxed game [[relgame]], largest ratio', g(E1['relgame'], 4)],
        ['Theorem 4', 'slope $d_S^{2}$ at $\\gamma=10^{9}$; unbiased limit at $\\gamma=10^{6}$',
         f'{sci(E1["max"]["wide"])}; {sci(E1["max"]["blue"])}'],
        ['Theorem 5', 'ends $\\delta=0$ and $\\delta$ large; duality gap',
         f'{sci(E1["max"]["kl0"])}; {sci(E1["max"]["klinf"])}; {sci(E1["max"]["klgap"])}'],
        ['Theorem 5', 'smallest slack: monotone, concave in $\\delta$',
         f'{sci(E1["min"]["klmono"])}; {sci(E1["min"]["klconc"])}'],
    ]
    add(('table', ['Statement', 'Quantity', 'Result'], rows, [3.0, 9.2, 4.4], 9.5))

    add(('h2', '#.#. Two facies: the geometry of a bet'))
    add(('p', 'The second test is the setting in which ' + cite_t('zeqiraj2026') + ' defined the poolability of '
              'facies. Twelve sites lie in two facies of six; a measurement observes the log-conductivity of one '
              'site, precisely in the coarse facies (noise variance 0.05) and poorly in the fine one (0.8); the '
              'goal is the value at one fine site, which controls the intruded length. Two sites of one facies '
              'are correlated by 0.7 and two sites of different facies by $0.7\\rho$, so the prior is '
              '$\\mathbf{D}+\\rho\\mathbf{C}$, and the class is $0.5\\le\\rho\\le1$, the interval of the field '
              'estimate. Three measurements are allowed.'))
    add(('p', f'An analyst who bets on $\\rho={f(E2["rho0"], 1)}$ measures the goal site, a second fine site and one '
              f'coarse site, and reports the variance {f(E2["vn"], 3)}. Fig. {{concept}}a shows what the bet is '
              'worth. The Bayes risk of these wells is a concave curve in $\\rho$; the estimate of the bet has '
              f'the risk of its tangent, which reaches {f(E2["plug"][0], 3)} at $\\rho=0.5$, '
              f'{pc(E2["plug"][0] / E2["vn"] - 1, 0)} above the reported value. Weighing the same three wells '
              f'with the robust estimate lowers the guarantee to {f(E2["Rn"], 3)}. The robust design moves the '
              'coarse measurement into the fine facies. Its sensors and its goal then lie in one facies, the '
              f'case of Corollary 1 in which the estimate is immune to $\\rho$: the variance is {f(E2["Rr"], 3)} '
              f'whatever the correlation, {pc(E2["plug"][0] / E2["Rr"] - 1, 0)} below the worst case of the bet, '
              f'at a price of {pc(E2["vr_nom"] / E2["vn"] - 1, 1)} if the bet was right. Fig. {{concept}}b '
              'repeats the comparison for every correlation on which an analyst could bet. The optimal design '
              f'changes at $\\rho={f(E2["switch"][0], 3)}$ and $\\rho={f(E2["switch"][1], 3)}$, thresholds of the '
              'kind that the earlier study calls the poolability boundary; each coarse measurement that the '
              'bet adds raises the largest variance over the class, while the variance promised by the bet '
              'falls. The robust design needs no estimate of $\\rho$ and no threshold.'))
    add(('img', 'concept', 16.5))
    add(('cap', 'Fig. {{concept}}. Two facies, three measurements, goal in the fine facies (experiment E2). '
                '(a) Variance of the goal against the correlation between the facies: Bayes risk of the wells '
                'that are optimal for $\\rho=0.8$ (curve, with the reported variance as a dot), risk of the '
                'estimate built for $\\rho=0.8$ (its tangent; the square marks the worst case), risk of the '
                'robust estimate on the same wells, and the robust design. (b) Largest variance over the class '
                'when the analyst bets on the correlation of the horizontal axis; the numbers at the top give '
                'the coarse sites in the design of the bet.'))

    add(('h2', '#.#. Random facies problems: what the bet costs'))
    add(('p', f'The third test repeats the comparison on {E3["nrep"]} random problems with two or three facies, '
              f'{int(E3["sites"][0])} to {int(E3["sites"][1])} sites and two to four measurements. The classes '
              f'have {int(E3["priors"][0])} to {int(E3["priors"][1])} members: the two ends of an interval of the '
              'correlation between facies and, each in half of the problems, a second within-facies correlation, '
              'a larger standard deviation of the facies of the goal and a shifted mean. The nominal prior is a '
              'random point of the interval. Nominal and robust designs are exact, found by enumeration; the '
              f'screen of Section <<comp>> passed {pc(E3["screen"], 1)} of the subsets to the saddle-point '
              'solver.'))
    add(('p', f'The robust design differs from the nominal one in {pc(E3["differ"], 0)} of the problems '
              '(Table {{tbstudy}}, Fig. {{study}}a). The worst-case variance of the nominal design with the '
              f'nominal estimate exceeds the robust optimum by a median factor of {f(E3["total"][0], 2)} and by '
              f'more than 10% in {pc(E3["share10"], 0)} of the problems. Most of that loss is the estimate and '
              'not the wells: keeping the nominal wells and replacing only the weights by the robust ones '
              f'leaves a median factor of {f(E3["des"][0], 2)} and a ninth decile of {f(E3["des"][1], 2)}. The '
              'reported variance is the more serious matter: the true variance of the nominal estimate under '
              f'the worst member is a median {f(E3["over"][0], 2)} times the variance that the analyst reports, '
              f'and {f(E3["over"][1], 2)} times in the worst tenth. Robustness is cheap when the nominal prior '
              f'holds: the robust wells cost a median factor of {f(E3["price"][0], 2)} and '
              f'{f(E3["price"][1], 2)} at the ninth decile.'))
    add(('p', 'In this family the certificates are tight (Fig. {{study}}b). The design of the envelope is the '
              f'robust optimum in {pc(E3["envopt"], 0)} of the problems, and its bound overstates the optimum '
              f'by a median {pc(E3["envbound"][0] - 1, 1)}; the lower bound of the relaxation lies a median '
              f'{pc(1 - 1 / E3["relax"][0], 1)} and at most {pc(1 - 1 / E3["relax"][2], 1)} below the optimum; '
              'greedy selection with exchanges found the optimum in '
              f'{pc(E3["greedyopt"], 0)} of the problems. The design for the averaged prior loses at most '
              f'{pc(E3["avg"][2] - 1, 0)}. The design that maximises the smallest information gain differs from '
              f'the robust one in {pc(E3["eigdiff"], 0)} of the problems and loses up to {pc(E3["eig"][2] - 1, 0)}, '
              'as Proposition 2 predicts when the class holds priors of different width. The least-favourable '
              'prior was a single member in all these problems; in the unstructured problems of Table '
              '{{tbident}} and at the field site it is a proper mixture.'))
    add(('cap', 'Table {{tbstudy}}. Random facies problems (experiment E3, ' + str(E3['nrep']) + ' problems): '
                'ratios of variances. The robust optimum is the minimax risk of the best design.'))
    rw = lambda name, k: [name] + [f(x, 3) for x in E3[k]]
    add(('table', ['Ratio', 'Median', 'Ninth decile', 'Largest'], [
        rw('Worst case of the nominal design and estimate, over the robust optimum', 'total'),
        rw('  of which the estimate (same wells, robust weights)', 'est'),
        rw('  of which the wells', 'des'),
        rw('Worst-case variance of the nominal estimate over its reported variance', 'over'),
        rw('Robust wells under the nominal prior, over the nominal optimum', 'price'),
        rw('Bound of the envelope design over the robust optimum', 'envbound'),
        rw('Design for the averaged prior, minimax risk over the optimum', 'avg'),
        rw('Design of max-min information gain, minimax risk over the optimum', 'eig'),
        rw('Robust optimum over the bound of the relaxation', 'relax'),
    ], [9.6, 2.2, 2.6, 2.2], 9.5))
    add(('img', 'study', 16.5))
    add(('cap', 'Fig. {{study}}. Random facies problems (experiment E3), sorted by each ratio. (a) Worst-case '
                'variance of the nominal design with its own estimate over the robust optimum, split into the '
                'part of the estimate and the part of the wells, and the price of the robust wells when the '
                'nominal prior holds. (b) Cheaper substitutes and bounds, as ratios to the robust optimum.'))
    return B
