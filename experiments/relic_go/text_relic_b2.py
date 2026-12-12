"""RELIC-GO article, part B2: the second half of the theory (Sections 3.8 to 3.12). The idealisations of the first
half are removed one by one: the linear isotherm (Theorem 4, Proposition 5), the stationary flow (Theorem 5,
Corollary 6) and the need for a flow model (Theorem 6); Theorem 7 states what a panel of markers identifies.
Statements and proofs; no numbers of the experiments."""
from relic_common import cite, cite_t, cite_in


def part(R, s):
    B = []
    add = B.append

    # ------------------------------------------------------------------------------------------ 3.8 non-linear exchange
    add(('h2', '3.8. Exchange as it is: a non-linear isotherm'))
    add(('p', 'Corollary 2 assumed a linear isotherm. Cation exchange is not linear. The exchanger prefers the '
              'divalent cations in dilute water and sodium in salt water, and the composition of the water that '
              'competes for it changes with the mixing ' + cite('appelo1994', 'andersen2005') + '. The theory of '
              'chromatography treats the non-linear problem in one dimension, for a uniform flow and a step change '
              'at the inlet, by the method of characteristics ' +
              cite('pope1978', 'valocchi1981', 'appelo1987', 'charbeneau1988', 'beekman1991') + '. The next theorem '
              'gives the sign rule for a non-linear isotherm in the discrete model itself: any dimension, transient '
              'variable-density flow, dispersion, and any history of chloride.'))
    add(('p', r'Let $\mathbf{u}$ be the dissolved marker in the scaling of Section 3.2, and let the solid of cell $i$ '
              r'hold, in equilibrium with the water of the cell, the amount $q_i(u;c)$ of the marker per unit pore '
              'volume, in the same scaling. The second argument is the seawater fraction of the cell, because the '
              'composition of the water, and with it the competition for the exchanger, follows the mixing. '
              'Transport and boundary source are those of chloride. The step is'))
    add(('eq', 'nlstep', r'\mathbf{S}_k\left[\mathbf{u}^{k}+\mathbf{q}(\mathbf{u}^{k};\mathbf{c}^{k})\right]+'
                         r'\mathbf{T}_k\,\mathbf{u}^{k}=\mathbf{S}_k\left[\mathbf{u}^{k-1}+'
                         r'\mathbf{q}(\mathbf{u}^{k-1};\mathbf{c}^{k-1})\right]+\mathbf{b}_k ,'))
    add(('p', r'where $\mathbf{q}(\mathbf{u};\mathbf{c})$ is the vector of the $q_i(u_i;c_i)$. We call '
              r'$q^{*}_i(c)=q_i(c;c)$ the equilibrium loading on the mixing line: what the solid holds in '
              'equilibrium with a conservative mixture of fresh water and seawater. Two hypotheses are made for '
              'every cell.'))
    add(('b', r'(E1) For every $c\in[0,1]$, the function $u\mapsto q_i(u;c)$ is continuous, non-decreasing and '
              'bounded on the real line. An isotherm that is defined on an interval of admissible values is '
              'continued by constants outside it.'))
    add(('b', r'(E2) The equilibrium loading $q^{*}_i$ is non-decreasing on $[0,1]$.'))
    add(('p', '(E1) says that more of the marker in the water means more of it on the solid. (E2) says that the '
              'solid holds more of the marker in a saltier mixture.'))
    add(('stmt', 'Theorem 4 (sign rule for a non-linear isotherm).',
         r'Let (A1) to (A4) and (E1) hold. (a) Well-posedness. The step [[nlstep]] has exactly one solution '
         r'$\mathbf{u}^k$, and a larger right-hand side gives a solution that is at least as large in every cell. '
         r'(b) Secant identity. Let $\boldsymbol{\Lambda}_k$ be the diagonal matrix of the secant slopes of the '
         r'isotherm between the state and the mixing line, and $\boldsymbol{\Pi}_k$ that of the secant slopes of '
         'the equilibrium loading over the step,'))
    add(('eq', 'slopes', r'\Lambda_{k,i}=\frac{q_i(u^{k}_i;c^{k}_i)-q^{*}_i(c^{k}_i)}{u^{k}_i-c^{k}_i},\qquad '
                         r'\Pi_{k,i}=\frac{q^{*}_i(c^{k}_i)-q^{*}_i(c^{k-1}_i)}{c^{k}_i-c^{k-1}_i} ,'))
    add(('stmt', '', r'each set to zero where its denominator vanishes; any other non-negative value serves as '
                     r'well, because the slope then multiplies zero. Then $\boldsymbol{\Lambda}_k\ge 0$, and the '
                     r'deviation $\mathbf{d}^k=\mathbf{u}^k-\mathbf{c}^k$ obeys'))
    add(('eq', 'secant', r'\left[\mathbf{S}_k(\mathbf{I}+\boldsymbol{\Lambda}_k)+\mathbf{T}_k\right]\mathbf{d}^{k}='
                         r'\mathbf{S}_k(\mathbf{I}+\boldsymbol{\Lambda}_{k-1})\,\mathbf{d}^{k-1}-'
                         r'\mathbf{S}_k\boldsymbol{\Pi}_k\,(\mathbf{c}^{k}-\mathbf{c}^{k-1}) .'))
    add(('stmt', '', r'With $\mathbf{A}^{u}_k=\mathbf{S}_k(\mathbf{I}+\boldsymbol{\Lambda}_k)+\mathbf{T}_k$, '
                     r'$\boldsymbol{\mu}_n=(\mathbf{A}^{u}_n)^{-\top}\mathbf{o}$, '
                     r'$\boldsymbol{\mu}_{k-1}=(\mathbf{A}^{u}_{k-1})^{-\top}\mathbf{S}_k(\mathbf{I}+'
                     r'\boldsymbol{\Lambda}_{k-1})\boldsymbol{\mu}_k$ and $\mathbf{d}^0=\mathbf{0}$, its value in a '
                     'sample is'))
    add(('eq', 'secantadj', r'\mathbf{o}^{\top}\mathbf{d}^{n}=-\sum_{k=1}^{n}\boldsymbol{\mu}_k^{\top}\,\mathbf{S}_k\,'
                            r'\boldsymbol{\Pi}_k\,(\mathbf{c}^{k}-\mathbf{c}^{k-1}),\qquad '
                            r'\boldsymbol{\mu}_k\ge\mathbf{0} .'))
    add(('stmt', '', r'(c) Sign rule. Under (E2), $\boldsymbol{\Pi}_k\ge 0$, and statements (a), (b) and (c) of '
                     'Corollary 2 hold as they stand: chloride that never fell gives a deficit in every cell, '
                     'chloride that never rose gives an excess in every cell, and in general the deviation in a '
                     'sample is minus a sum of the chloride changes of the whole history with non-negative weights. '
                     r'(d) Budget. Let $\mathbf{w}^k=(\mathbf{I}+\boldsymbol{\Lambda}_k)\mathbf{d}^k$ be the '
                     'deviation of the total marker, dissolved and held, from its value on the mixing line. For '
                     r'$\mathbf{d}^0=\mathbf{0}$, with or without (E2),'))
    add(('eq', 'budget', r'\mathbf{s}^{\top}\left|\mathbf{w}^{n}\right|\ \le\ \sum_{k=1}^{n}\mathbf{s}^{\top}'
                         r'\left|\mathbf{q}^{*}(\mathbf{c}^{k})-\mathbf{q}^{*}(\mathbf{c}^{k-1})\right| ,'))
    add(('stmt', '', r'with the absolute values taken entry by entry, and over steps in which chloride does not '
                     r'change $\mathbf{s}^{\top}|\mathbf{w}^k|$ does not increase. (e) Fading. For a stationary '
                     r'flow with stationary chloride and an isotherm that is Lipschitz continuous in $u$, there is '
                     r'a number $\vartheta<1$ with $\mathbf{s}^{\top}|\mathbf{w}^{k}|\le\vartheta\,'
                     r'\mathbf{s}^{\top}|\mathbf{w}^{k-1}|$ for every step.'))
    add(('proof', r'(a) Let $F_k(\mathbf{v})=\mathbf{S}_k[\mathbf{v}+\mathbf{q}(\mathbf{v};\mathbf{c}^k)]+'
                  r'\mathbf{T}_k\mathbf{v}$. For two vectors, $F_k(\mathbf{x})-F_k(\mathbf{y})=[\mathbf{S}_k'
                  r'(\mathbf{I}+\boldsymbol{\Lambda}(\mathbf{x},\mathbf{y}))+\mathbf{T}_k](\mathbf{x}-\mathbf{y})$, '
                  r'where $\boldsymbol{\Lambda}(\mathbf{x},\mathbf{y})$ is the diagonal matrix of the secant slopes '
                  r'of $q_i(\cdot\,;c^k_i)$ between $x_i$ and $y_i$, non-negative by (E1). The matrix in brackets '
                  r'has the off-diagonal entries of $\mathbf{T}_k$ and, by (A2), row sums of at least '
                  r'$s_i/\Delta t_k$; as in Lemma 1(a) it is a non-singular M-matrix with a non-negative inverse. '
                  r'Hence $F_k(\mathbf{x})\le F_k(\mathbf{y})$ implies $\mathbf{x}\le\mathbf{y}$, which gives '
                  r'uniqueness and the monotone dependence on the right-hand side; maps of this kind are the '
                  'M-functions of ' + cite_t('rheinboldt1970') + ' ' + cite('ortega2000') + r'. For existence '
                  r'write the step with right-hand side $\mathbf{y}$ as $\mathbf{v}=\Phi(\mathbf{v})$, '
                  r'$\Phi(\mathbf{v})=\mathbf{A}_k^{-1}[\mathbf{y}-\mathbf{S}_k\mathbf{q}(\mathbf{v};\mathbf{c}^k)]$. '
                  r'The map $\Phi$ is continuous and, since $\mathbf{q}$ is bounded, its range is bounded; it maps '
                  'the closed convex hull of its range into itself and has a fixed point by the theorem of ' +
                  cite_t('brouwer1911') + r'. (b) Subtracting [[step]] from [[nlstep]] gives '
                  r'$\mathbf{S}_k[\mathbf{d}^k+\mathbf{q}(\mathbf{u}^k;\mathbf{c}^k)]+\mathbf{T}_k\mathbf{d}^k='
                  r'\mathbf{S}_k[\mathbf{d}^{k-1}+\mathbf{q}(\mathbf{u}^{k-1};\mathbf{c}^{k-1})]$. By the '
                  r'definition [[slopes]], $\mathbf{q}(\mathbf{u}^k;\mathbf{c}^k)=\mathbf{q}^{*}(\mathbf{c}^k)+'
                  r'\boldsymbol{\Lambda}_k\mathbf{d}^k$ at both steps and $\mathbf{q}^{*}(\mathbf{c}^k)-'
                  r'\mathbf{q}^{*}(\mathbf{c}^{k-1})=\boldsymbol{\Pi}_k(\mathbf{c}^k-\mathbf{c}^{k-1})$, which is '
                  r'[[secant]]; $\boldsymbol{\Lambda}_k\ge 0$ by (E1). The matrix $\mathbf{A}^{u}_k$ is a '
                  r'non-singular M-matrix as in (a) and $\mathbf{S}_k(\mathbf{I}+\boldsymbol{\Lambda}_{k-1})$ is a '
                  r'non-negative diagonal matrix, so $\boldsymbol{\mu}_k\ge\mathbf{0}$, and the backward sweep of '
                  r'Proposition 1(b) gives [[secantadj]]. (c) Under (E2) every factor of [[secantadj]] except the '
                  r'change of chloride is non-negative; for the statements on every cell take for $\mathbf{o}$ the '
                  r'unit vectors. (d) With $\mathbf{d}^k=(\mathbf{I}+\boldsymbol{\Lambda}_k)^{-1}\mathbf{w}^k$, '
                  r'[[secant]] reads $\mathbf{C}_k\mathbf{w}^k=\mathbf{S}_k[\mathbf{w}^{k-1}-\boldsymbol{\Pi}_k'
                  r'(\mathbf{c}^k-\mathbf{c}^{k-1})]$ with $\mathbf{C}_k=\mathbf{S}_k+\mathbf{T}_k(\mathbf{I}+'
                  r'\boldsymbol{\Lambda}_k)^{-1}$. The off-diagonal entries of $\mathbf{C}_k$ are non-positive and, '
                  r'by (A3), its column sums are $\mathbf{1}^{\top}\mathbf{C}_k=\mathbf{s}^{\top}/\Delta t_k+'
                  r'\boldsymbol{\ell}_k^{\top}(\mathbf{I}+\boldsymbol{\Lambda}_k)^{-1}\ge\mathbf{s}^{\top}/'
                  r'\Delta t_k$, so its transpose is strictly diagonally dominant and '
                  r'$\mathbf{C}_k^{-1}\ge 0$. Multiplying the column sums from the right by '
                  r'$\mathbf{C}_k^{-1}\mathbf{S}_k$ gives $\mathbf{s}^{\top}\mathbf{C}_k^{-1}\mathbf{S}_k\le'
                  r'\mathbf{s}^{\top}$. Therefore $|\mathbf{w}^k|\le\mathbf{C}_k^{-1}\mathbf{S}_k[|\mathbf{w}^{k-1}|+'
                  r'|\boldsymbol{\Pi}_k(\mathbf{c}^k-\mathbf{c}^{k-1})|]$, whatever the sign of '
                  r'$\boldsymbol{\Pi}_k$, and $\mathbf{s}^{\top}|\mathbf{w}^k|\le'
                  r'\mathbf{s}^{\top}|\mathbf{w}^{k-1}|+\mathbf{s}^{\top}|\mathbf{q}^{*}(\mathbf{c}^k)-'
                  r'\mathbf{q}^{*}(\mathbf{c}^{k-1})|$; summation gives [[budget]]. (e) For a stationary flow '
                  r'and unchanged chloride, $\mathbf{s}^{\top}|\mathbf{w}^k|\le\mathbf{s}^{\top}\mathbf{C}^{-1}'
                  r'\mathbf{S}_{\Delta}|\mathbf{w}^{k-1}|$ and $\mathbf{s}^{\top}\mathbf{C}^{-1}\mathbf{S}_{\Delta}='
                  r'\mathbf{s}^{\top}-\Delta t\,\boldsymbol{\ell}^{\top}(\mathbf{I}+\boldsymbol{\Lambda})^{-1}'
                  r'\mathbf{C}^{-1}\mathbf{S}_{\Delta}$. The matrix $\mathbf{C}$ is irreducible with '
                  r'$\mathbf{T}$, so $\mathbf{C}^{-1}$ is positive, and $\boldsymbol{\ell}\ge\mathbf{0}$ is not '
                  r'zero because $\boldsymbol{\ell}^{\top}\mathbf{1}=\mathbf{1}^{\top}(\mathbf{b}+\mathbf{f})>0$: '
                  r'every entry of $\mathbf{s}^{\top}\mathbf{C}^{-1}\mathbf{S}_{\Delta}$ is smaller than the '
                  r'corresponding $s_i$. With the Lipschitz constant $L_q$ the diagonal entries of '
                  r'$(\mathbf{I}+\boldsymbol{\Lambda})^{-1}$ lie in the compact interval $[1/(1+L_q),1]$, on which '
                  r'the largest of the ratios $(\mathbf{s}^{\top}\mathbf{C}^{-1}\mathbf{S}_{\Delta})_i/s_i$ is a '
                  r'continuous function that stays below one; its maximum is $\vartheta$.'))
    add(('p', 'The identity [[secant]] has the form of [[contrast]]. The non-linear exchanger acts as a linear one '
              r'whose retardation factor $\mathbf{I}+\boldsymbol{\Lambda}_k$ varies in space and time with the '
              r'state, and the factor $\mathbf{R}-\mathbf{I}$ in front of the chloride change is replaced by the '
              r'slope $\boldsymbol{\Pi}_k$ of the equilibrium loading; for a linear isotherm '
              r'$\boldsymbol{\Lambda}_k=\boldsymbol{\Pi}_k=\mathbf{R}-\mathbf{I}$ and Corollary 2 is recovered. '
              'What is known in advance and what only afterwards should be kept apart. The signs are known in '
              'advance: they hold for every history, without solving anything. The weights depend on the solution '
              'through the secant slopes. Part (d) is a budget. The exchanger cannot give or take more than the '
              'change of what it holds in equilibrium, summed over the history. Part (e) says that a wedge that '
              'stands still keeps no exchange signature. A sodium deficit is therefore evidence that chloride has '
              'been rising along the path of the water within the memory of the exchanger, and an excess that it '
              'has been falling; the memory is long where the capacity is large, and the excess can outlive the '
              'chloride that caused it (Section 4.9).'))
    add(('p', 'Three limits apply. The theorem covers one exchanging pair. With three or more cations that exchange '
              'independently the solid has two or more degrees of freedom, the step is no longer order-preserving '
              'in general, and we do not claim the rule. The marker has the transport operators of chloride, as in '
              'Corollary 2. The composition of the water is also assumed to follow the mixing, which excludes '
              'reactions that add or remove the competing ions. Proposition 5 shows that the usual isotherm '
              'of sodium against the divalent cations satisfies the hypotheses, and states exactly when (E2) '
              'fails.'))
    add(('dest', 'S'))
    add(('h2', '#.#. The isotherm of Gaines and Thomas'))
    add(('stmt', 'Proposition 5 (the isotherm of Gaines and Thomas).',
         'Let sodium exchange against a divalent cation, calcium and magnesium taken together, by the convention '
         'of ' + cite_t('gaines1953') + r': with $\beta$ the equivalent fraction of sodium on the exchanger, '
         r'$[\mathrm{Na}]$ and $[\mathrm{M}]$ the molar concentrations in the water and $K$ the selectivity '
         'coefficient,'))
    add(('eq', 'gt', r'\frac{\beta}{\sqrt{1-\beta}}=K\,\frac{[\mathrm{Na}]}{\sqrt{[\mathrm{M}]}}=a,\qquad '
                     r'\beta=\frac{2a}{a+\sqrt{a^{2}+4}} .'))
    add(('stmt', '', r'Let the sum of the cations, in equivalents, follow the mixing, $Z(c)=Z_f+c\,(Z_s-Z_f)$, as it '
                     r'does when the anions are conservative. Let $\mathrm{Na}=\mathrm{Na}_f+u\,\Delta\mathrm{Na}$ '
                     r'with $\Delta\mathrm{Na}=\mathrm{Na}_s-\mathrm{Na}_f>0$, let the divalent cations be '
                     r'$Z(c)-\mathrm{Na}$, with the values $\mathrm{M}_f$ and $\mathrm{M}_s$ in the two end-members '
                     r'and $\Delta\mathrm{M}=\mathrm{M}_s-\mathrm{M}_f>0$, and let the exchanger hold $X$ '
                     r'equivalents per unit pore volume, so that $q(u;c)=X\beta/\Delta\mathrm{Na}$ for '
                     r'$0\le\mathrm{Na}\le Z(c)$, continued by its end values. (a) (E1) holds for all waters. '
                     '(b) (E2) holds if and only if'))
    add(('eq', 'gtcond', r'\frac{\mathrm{Na}_f}{\mathrm{M}_f}\ \le\ \frac{2\,\Delta\mathrm{Na}}{\Delta\mathrm{M}} ;'))
    add(('stmt', '', r'if the condition fails, $q^{*}$ decreases on $[0,\min\{c^{\circ},1\}]$ and increases '
                     'afterwards, with '
                     r'$c^{\circ}=(\mathrm{Na}_f\,\Delta\mathrm{M}-2\,\mathrm{M}_f\,\Delta\mathrm{Na})/'
                     r'(\Delta\mathrm{Na}\,\Delta\mathrm{M})$. (c) If the initial state is admissible, '
                     r'$0\le\mathrm{Na}\le Z(c)$ in every cell, so is every later state: the continuation of the '
                     'isotherm is never used.'))
    add(('proof', r'(a) At a fixed $c$ the ratio $a$ increases with $\mathrm{Na}$, because its numerator increases '
                  r'and $[\mathrm{M}]$ decreases, and $d\beta/da=8/[\sqrt{a^2+4}\,(a+\sqrt{a^2+4})^2]>0$; $\beta$ '
                  r'tends to 0 and to 1 at the two ends of the admissible interval. (b) On the mixing line $a$ is '
                  r'proportional to $\mathrm{Na}/\sqrt{\mathrm{M}}$ with $\mathrm{Na}=\mathrm{Na}_f+c\,\Delta'
                  r'\mathrm{Na}$ and $\mathrm{M}=\mathrm{M}_f+c\,\Delta\mathrm{M}$, whose derivative has the sign '
                  r'of $\Delta\mathrm{Na}\,\mathrm{M}-\tfrac12\Delta\mathrm{M}\,\mathrm{Na}=\Delta\mathrm{Na}\,'
                  r'\mathrm{M}_f-\tfrac12\Delta\mathrm{M}\,\mathrm{Na}_f+\tfrac12 c\,\Delta\mathrm{Na}\,\Delta'
                  r'\mathrm{M}$. This expression increases with $c$, so it is non-negative on $[0,1]$ if and only '
                  r'if it is so at $c=0$, and otherwise it changes sign at $c^{\circ}$. (c) By Theorem 4(a) it '
                  r'suffices to compare with two vectors. The constant vector $u_0\mathbf{1}$ with '
                  r'$u_0=-\mathrm{Na}_f/\Delta\mathrm{Na}\le 0$, which is $\mathrm{Na}=0$, holds nothing on the '
                  r'solid, and $F_k(u_0\mathbf{1})=\mathbf{S}_ku_0\mathbf{1}+u_0(\mathbf{b}_k+\mathbf{f}_k)\le'
                  r'\mathbf{S}_ku_0\mathbf{1}+\mathbf{b}_k$, which is at most the right-hand side of [[nlstep]] '
                  r'when $\mathbf{u}^{k-1}\ge u_0\mathbf{1}$; hence $\mathbf{u}^k\ge u_0\mathbf{1}$. The vector '
                  r'$\bar{\mathbf{u}}^k=\alpha\mathbf{1}+\gamma\mathbf{c}^k$ with $\alpha=\mathrm{M}_f/\Delta'
                  r'\mathrm{Na}$ and $\gamma=(Z_s-Z_f)/\Delta\mathrm{Na}$ is $\mathrm{Na}=Z(c)$, where the solid '
                  r'holds $X/\Delta\mathrm{Na}$. By [[step]], $F_k(\bar{\mathbf{u}}^k)=\mathbf{S}_k[\bar{\mathbf{u}}'
                  r'^{k-1}+(X/\Delta\mathrm{Na})\mathbf{1}]+(\alpha+\gamma)\mathbf{b}_k+\alpha\mathbf{f}_k$, and '
                  r'$\alpha+\gamma=1+\mathrm{M}_s/\Delta\mathrm{Na}\ge 1$, so $F_k(\bar{\mathbf{u}}^k)$ is at least '
                  r'the right-hand side of [[nlstep]] when $\mathbf{u}^{k-1}\le\bar{\mathbf{u}}^{k-1}$; hence '
                  r'$\mathbf{u}^k\le\bar{\mathbf{u}}^k$.'))
    add(('dest', 'M'))
    add(('p', 'Condition [[gtcond]] compares the ratio of sodium to the divalent cations in the fresh water with '
              'twice the ratio of their differences between the end-members, which for seawater is about seven. '
              'It holds for every fresh water of the calcium or magnesium bicarbonate type. It fails for soft '
              'sodium bicarbonate water, which is itself a product of freshening. Seawater that enters such water '
              'can show a sodium excess at small seawater fractions, and the sign rule cannot be extended to it '
              '(Section 4.9). Activity coefficients depend on the mixing through the ionic strength; they leave '
              r'(E1) untouched and enter (E2) through the ratio $a$ on the mixing line. The coefficients of the '
              'common databases are about 0.4 for calcium and 0.5 for magnesium against sodium ' +
              cite('parkhurst2013') + ', close enough to treat the two as one.'))

    # ------------------------------------------------------------------------------------------ 3.9 robust cap
    add(('dest', 'S'))
    add(('h2', '3.9. Flows that change in time: the robust cap'))
    add(('p', 'Theorem 2 assumed one stationary flow before the reference time. Over the centuries since a relic '
              'was emplaced the recharge has varied, the sea level has risen and the coast has moved; the natural '
              'flow was not one flow. Suppose that it is known only that at every step the flow was a member of a '
              r'family: let $\mathcal{F}=\{\mathbf{M}_a\}$ be a compact set of step matrices of flows that obey '
              'Lemma 1, with the same pore volumes and the same step. The order in which the members occurred is '
              r'unknown. A relic $\mathbf{e}$ that was emplaced $m$ steps before $t_0$ then supplies '
              r'$G_R=\mathbf{v}^{\top}\mathbf{M}_{a_m}\cdots\mathbf{M}_{a_1}\mathbf{e}$ for some sequence '
              r'$a_1,\dots,a_m$. Define two operators on non-negative vectors and their iterates,'))
    add(('eq', 'bellman', [r'\mathcal{B}(\mathbf{g})=\max_{a}\,\mathbf{M}_a^{\top}\mathbf{g},\qquad '
                           r'\mathcal{H}(\mathbf{e})=\max_{a}\,\mathbf{M}_a\,\mathbf{e},',
                           r'\bar{\mathbf{g}}_0=\mathbf{v},\quad \bar{\mathbf{g}}_j=\mathcal{B}(\bar{\mathbf{g}}_{j-1}),'
                           r'\qquad \bar{\mathbf{e}}_0=\bar{\mathbf{e}},\quad '
                           r'\bar{\mathbf{e}}_j=\mathcal{H}(\bar{\mathbf{e}}_{j-1}) ,']))
    add(('p', 'where the maxima are taken entry by entry. The first operator is the envelope of the weights when '
              'the flow of each step is chosen by an adversary, cell by cell; the second is the same for the relic '
              'field. They are the operators of dynamic programming for the worst sequence.'))
    add(('stmt', 'Theorem 5 (robust survival cap).',
         r'(a) For every sequence of flows of the family and every relic of the class $\mathcal{E}$ that is $m$ '
         'steps old,'))
    add(('eq', 'robcap', r'G_R\ \le\ \overline{\mathrm{cap}}(m)=\min_{0\le j\le m}\ \bar{\mathbf{g}}_j^{\top}\,'
                         r'\bar{\mathbf{e}}_{m-j} .'))
    add(('stmt', '', r'(b) Each operator has a positive eigenvector, $\mathcal{B}(\bar{\boldsymbol{\psi}})='
                     r'\theta_{\mathcal{B}}\bar{\boldsymbol{\psi}}$ and $\mathcal{H}(\bar{\boldsymbol{\xi}})='
                     r'\theta_{\mathcal{H}}\bar{\boldsymbol{\xi}}$, and its eigenvalue is a largest spectral radius,'))
    add(('eq', 'robeig', [r'\theta_{\mathcal{B}}=\max_{\sigma}\,\varrho\left(\mathbf{M}^{\mathrm{col}}_{\sigma}'
                          r'\right)<1,\qquad \theta_{\mathcal{H}}=\max_{\sigma}\,\varrho\left('
                          r'\mathbf{M}^{\mathrm{row}}_{\sigma}\right)<1,',
                          r'\min_i\frac{\mathcal{B}(\mathbf{g})_i}{g_i}\ \le\ \theta_{\mathcal{B}}\ \le\ '
                          r'\max_i\frac{\mathcal{B}(\mathbf{g})_i}{g_i}\quad\text{for every}\ \mathbf{g}>\mathbf{0} ,']))
    add(('stmt', '', r'where $\sigma$ assigns a member of the family to every cell, '
                     r'$\mathbf{M}^{\mathrm{col}}_{\sigma}$ takes its column $i$ and '
                     r'$\mathbf{M}^{\mathrm{row}}_{\sigma}$ its row $i$ from $\mathbf{M}_{\sigma(i)}$, and '
                     r'$\varrho$ is the spectral radius. The brackets hold for $\mathcal{H}$ in the same way, and '
                     r'along the iteration $\mathbf{g}\leftarrow\mathcal{B}(\mathbf{g})$ the lower one does not '
                     r'decrease and the upper one does not increase. (c) For $m\ge 1$, with $\bar{\gamma}$ the '
                     r'largest of the ratios $\mathcal{B}(\mathbf{v})_i/\bar{\psi}_i$ and $\bar{\gamma}^{\prime}$ '
                     r'the largest of the ratios $\mathcal{H}(\bar{\mathbf{e}})_i/\bar{\xi}_i$,'))
    add(('eq', 'robdecay', r'\overline{\mathrm{cap}}(m)\ \le\ \min\left\{\bar{\gamma}\,\theta_{\mathcal{B}}^{\,m-1}\,'
                           r'\bar{\boldsymbol{\psi}}^{\top}\bar{\mathbf{e}},\ \ \bar{\gamma}^{\prime}\,'
                           r'\theta_{\mathcal{H}}^{\,m-1}\,\mathbf{v}^{\top}\bar{\boldsymbol{\xi}}\right\} ,'))
    add(('stmt', '', r'so that a relic of the class that supplies the part $G_R>0$ is at most '
                     r'$\bar{T}^{*}(G_R)=\Delta t\,\max\{m:\ \overline{\mathrm{cap}}(m)\ge G_R\}$ old, whatever the '
                     r'sequence of flows. (d) The joint spectral radius $\hat{\varrho}(\mathcal{F})$ of the family, '
                     'the exact asymptotic rate of its worst sequence, satisfies '
                     r'$\max_a\varrho(\mathbf{M}_a)\le\hat{\varrho}(\mathcal{F})\le\min\{\theta_{\mathcal{B}},'
                     r'\theta_{\mathcal{H}}\}$. For a family of one member all the statements reduce to those of '
                     'Theorem 2.'))
    add(('proof', r'(a) Every $\mathbf{M}_a$ is non-negative, so $\mathcal{B}$ and $\mathcal{H}$ are monotone, and '
                  r'$\mathbf{M}_a^{\top}\mathbf{g}\le\mathcal{B}(\mathbf{g})$, $\mathbf{M}_a\mathbf{e}\le'
                  r'\mathcal{H}(\mathbf{e})$ for non-negative vectors. By induction, '
                  r'$(\mathbf{M}_{a_m}\cdots\mathbf{M}_{a_{m-j+1}})^{\top}\mathbf{v}\le\bar{\mathbf{g}}_j$ and '
                  r'$\mathbf{M}_{a_{m-j}}\cdots\mathbf{M}_{a_1}\mathbf{e}\le\bar{\mathbf{e}}_{m-j}$ for '
                  r'$\mathbf{0}\le\mathbf{e}\le\bar{\mathbf{e}}$. Splitting the product after its first $m-j$ '
                  r'factors writes $G_R$ as the scalar product of these two non-negative vectors, which is at most '
                  r'$\bar{\mathbf{g}}_j^{\top}\bar{\mathbf{e}}_{m-j}$, for every $j$. (b) Every '
                  r'$\mathbf{M}_a^{\top}$ is positive, so $\mathcal{B}$ maps non-negative vectors other than zero '
                  r'to positive ones, and $\mathbf{g}\mapsto\mathcal{B}(\mathbf{g})/\mathbf{1}^{\top}\mathcal{B}'
                  r'(\mathbf{g})$ is a continuous map of the simplex $\{\mathbf{g}\ge\mathbf{0},\ \mathbf{1}^{\top}'
                  r'\mathbf{g}=1\}$ into itself. Its fixed point ' + cite('brouwer1911') + r' is a positive '
                  r'eigenvector $\bar{\boldsymbol{\psi}}$ with $\theta_{\mathcal{B}}=\mathbf{1}^{\top}\mathcal{B}'
                  r'(\bar{\boldsymbol{\psi}})>0$. For the brackets let $\mathbf{g}>\mathbf{0}$ and let $t$ be the '
                  r'largest of the ratios $\bar{\psi}_i/g_i$, attained at $i_0$. Then '
                  r'$\bar{\boldsymbol{\psi}}\le t\mathbf{g}$, and monotonicity and homogeneity give '
                  r'$\theta_{\mathcal{B}}\bar{\boldsymbol{\psi}}=\mathcal{B}(\bar{\boldsymbol{\psi}})\le t\,'
                  r'\mathcal{B}(\mathbf{g})$; at $i_0$ this reads $\theta_{\mathcal{B}}\,g_{i_0}\le\mathcal{B}'
                  r'(\mathbf{g})_{i_0}$, the upper bracket. The lower one follows with the smallest ratio, and '
                  'the two together show that the eigenvalue is unique. The same two properties give the monotone '
                  r'behaviour along the iteration: if $\mathcal{B}(\mathbf{g})\ge\lambda\mathbf{g}$ then '
                  r'$\mathcal{B}(\mathcal{B}(\mathbf{g}))\ge\lambda\mathcal{B}(\mathbf{g})$. These are the '
                  'inclusion bounds of ' + cite_t('collatz1942') + ' and ' + cite_t('wielandt1950') + ' for one '
                  'matrix, in the form that holds for monotone homogeneous maps ' +
                  cite('gaubert2004', 'lemmens2012') + r'. For the spectral radius, note that entry $i$ of '
                  r'$(\mathbf{M}^{\mathrm{col}}_{\sigma})^{\top}\mathbf{g}$ is entry $i$ of '
                  r'$\mathbf{M}_{\sigma(i)}^{\top}\mathbf{g}$. Hence $(\mathbf{M}^{\mathrm{col}}_{\sigma})^{\top}'
                  r'\bar{\boldsymbol{\psi}}\le\theta_{\mathcal{B}}\bar{\boldsymbol{\psi}}$ for every $\sigma$, '
                  r'which gives $\varrho(\mathbf{M}^{\mathrm{col}}_{\sigma})\le\theta_{\mathcal{B}}$, with '
                  r'equality for the selection that attains the maximum in every cell, because a positive '
                  'eigenvector of a non-negative matrix belongs to its spectral radius ' + cite('berman1994') +
                  r'. By Lemma 1(b), $\mathbf{s}^{\top}\mathbf{M}_a=\mathbf{s}^{\top}-\Delta t\,'
                  r'\boldsymbol{\ell}_a^{\top}\mathbf{M}_a<\mathbf{s}^{\top}$ in every entry, so '
                  r'$\mathbf{s}^{\top}\mathbf{M}^{\mathrm{col}}_{\sigma}<\mathbf{s}^{\top}$ and the spectral '
                  r'radius is below one; for $\mathcal{H}$ the same argument uses the rows and '
                  r'$\mathbf{M}_a\mathbf{1}<\mathbf{1}$. (c) $\bar{\mathbf{g}}_1\le\bar{\gamma}\bar{\boldsymbol{\psi}}$ '
                  r'gives $\bar{\mathbf{g}}_m\le\bar{\gamma}\theta_{\mathcal{B}}^{m-1}\bar{\boldsymbol{\psi}}$, the '
                  r'term $j=m$ of [[robcap]]; the term $j=0$ is bounded in the same way. (d) Constant sequences '
                  r'give the lower bound. For any product $\mathbf{P}$ of $m$ members, '
                  r'$\mathbf{P}^{\top}\bar{\boldsymbol{\psi}}\le\theta_{\mathcal{B}}^{m}\bar{\boldsymbol{\psi}}$ and '
                  r'$\mathbf{P}\bar{\boldsymbol{\xi}}\le\theta_{\mathcal{H}}^{m}\bar{\boldsymbol{\xi}}$, which '
                  'bound its norm in the weighted maximum norms and hence the joint spectral radius ' +
                  cite('rota1960', 'jungers2009') + '.'))
    add(('p', 'Three remarks. First, the robust cap is not the cap of the slowest member. A sequence can keep a '
              'relic longer than any single flow of the family, because a change of flow moves salt into zones '
              'that the new flow flushes slowly; the test of Section 4.10 shows such sequences. Second, the '
              'envelopes are conservative. Their adversary chooses a flow for each cell separately, which no '
              'single sequence can do; the selection matrices of [[robeig]] are a device and not flows. Families '
              'in which the columns can be chosen independently have a joint spectral radius equal to the '
              'largest spectral radius of a member ' + cite('blondel2009', 'nesterov2013') + ', so that '
              r'$\theta_{\mathcal{B}}$ is the joint spectral radius of the smallest such family that contains '
              r'$\mathcal{F}$. The true rate lies between the two ends of statement (d), and computing it '
              'exactly is hard in general ' + cite('jungers2009') + '. Third, the cap is not monotone in the age, '
              r'and neither is that of Theorem 2 unless $\mathbf{M}\bar{\mathbf{e}}\le\bar{\mathbf{e}}$; the age '
              'bound is therefore the largest age at which the cap reaches the observed part, and [[robdecay]] '
              'guarantees that this age is finite.'))
    add(('stmt', 'Corollary 6 (relics of mixed age; a shore that moved).',
         r'Let the relic be a sum of fields $\mathbf{e}^{(m)}\ge\mathbf{0}$ that were emplaced $m$ steps before '
         r'$t_0$, $m=0,1,\dots$, and let the salt of cell $i$ be at least $m_i$ steps old and at most $\bar{e}_i$ '
         r'in total: $e^{(m)}_i=0$ for $m<m_i$ and $\sum_m e^{(m)}_i\le\bar{e}_i$. Then for every sequence of '
         'flows of the family'))
    add(('eq', 'agestruct', r'G_R\ \le\ \sum_i\ \bar{e}_i\ \sup_{m\ge m_i}\ \bar{g}_{m,i} .'))
    add(('stmt', '', r'For a shore that moved seaward across a plain at the speed $w_s$, $m_i=x_i/(w_s\Delta t)$ with '
                     r'$x_i$ the distance of cell $i$ from the present shore.'))
    add(('proof', r'The part of age $m$ supplies at most $\bar{\mathbf{g}}_m^{\top}\mathbf{e}^{(m)}$ by the proof '
                  r'of Theorem 5(a). Summing over the ages and exchanging the sums, $G_R\le\sum_i\sum_{m\ge m_i}'
                  r'\bar{g}_{m,i}\,e^{(m)}_i\le\sum_i\sup_{m\ge m_i}\bar{g}_{m,i}\sum_m e^{(m)}_i$.'))
    add(('p', 'The corollary replaces the single age of a relic by what geology usually provides: a time since '
              'the sea left each place. Salt near the present shore may be young and salt far inland must be old, '
              'and each cell enters the bound with the largest weight that salt of at least its own age can have. '
              'The ages are those of salt that the sea emplaced where it stood. The wedge of that time reached '
              r'farther inland than its shore; where it is to be included, $x_i$ is reduced by its reach.'))

    # ------------------------------------------------------------------------------------------ 3.10 island
    add(('dest', 'M'))
    add(('h2', '3.10. Certificates from the border of a set'))
    add(('p', 'Every statement so far needs the operators of a flow model. One statement does not. It uses only '
              'the signs and the water balance of the rows, (A1) and (A2), which any transport by flow and mixing '
              r'has. Let $I$ be a set of cells without sea source during the steps $k_0<k\le n$, that is, '
              r'$b_{k,i}=0$ for $i\in I$, and let its border $\partial I$ be the set of cells outside $I$ that are '
              r'linked to a cell of $I$ by a non-zero entry of some $\mathbf{T}_k$. Let $\mathbf{z}^k$ label the '
              r'salt that was outside $I$ at step $k_0$ or has entered through the sea boundary since: '
              r'$z^{k_0}_i=c^{k_0}_i$ outside $I$ and $z^{k_0}_i=0$ inside, and '
              r'$\mathbf{A}_k\mathbf{z}^k=\mathbf{S}_k\mathbf{z}^{k-1}+\mathbf{b}_k$. The remainder '
              r'$\mathbf{c}^k-\mathbf{z}^k\ge\mathbf{0}$ is the salt that was inside $I$ at step $k_0$.'))
    add(('stmt', 'Theorem 6 (island certificate).',
         'Under (A1) and (A2), (a) the salt that has entered the set is nowhere more concentrated than it has been '
         'on the border,'))
    add(('eq', 'island', r'\max_{i\in I}\,z^{n}_i\ \le\ \max_{k_0<k\le n}\ \max_{j\in\partial I}\,z^{k}_j\ \le\ '
                         r'C_{\partial}=\max_{k_0<k\le n}\ \max_{j\in\partial I}\,c^{k}_j .'))
    add(('stmt', '', r'(b) For a sample whose weights vanish outside $I$ and sum to one, the part that was inside '
                     r'$I$ at step $k_0$ is at least'))
    add(('eq', 'islandcert', r'\mathbf{o}^{\top}(\mathbf{c}^{n}-\mathbf{z}^{n})\ \ge\ G-C_{\partial} .'))
    add(('stmt', '', r'(c) If step $k_0$ is the end of the marine stage and the salt inside $I$ at that step '
                     r'was relic, then $G_R\ge G-C_{\partial}$. For any $k_0$, the seawater that has reached the '
                     r'sample from outside $I$ since step $k_0$ is at most $C_{\partial}$.'))
    add(('proof', r'(a) In row $i\in I$ of the step, (A1) and (A2) with $b_{k,i}=0$ give the diagonal entry '
                  r'$T_{k,ii}=f_{k,i}+\sum_{j\ne i}|T_{k,ij}|$, so that $(s_i/\Delta t_k+f_{k,i}+\sum_{j\ne i}'
                  r'|T_{k,ij}|)\,z^k_i=(s_i/\Delta t_k)\,z^{k-1}_i+\sum_{j\ne i}|T_{k,ij}|\,z^k_j$: the new value '
                  'is a mean, with weights that sum to at most one, of the old value of the cell and of the new '
                  r'values of the cells linked to it. Let $Z_k$ be the larger of $\max_{I}z^{k-1}$ and '
                  r'$\max_{\partial I}z^{k}$, and suppose that the largest value of $\mathbf{z}^k$ on $I$, '
                  r'attained in the cell $i^{*}$, exceeded $Z_k$. Replacing in the row of $i^{*}$ the values of '
                  r'the linked cells inside $I$ by $z^k_{i^{*}}$ and all the other values by $Z_k$ gives '
                  r'$(s_{i^{*}}/\Delta t_k+f_{k,i^{*}}+\sum_{j\in\partial I}|T_{k,i^{*}j}|)\,z^k_{i^{*}}\le'
                  r'(s_{i^{*}}/\Delta t_k+\sum_{j\in\partial I}|T_{k,i^{*}j}|)\,Z_k$, a contradiction. Hence '
                  r'$\max_I z^k\le\max\{\max_I z^{k-1},\max_{\partial I}z^k\}$, and induction from '
                  r'$\mathbf{z}^{k_0}=\mathbf{0}$ on $I$ gives the first inequality. The second holds because '
                  r'$\mathbf{c}^k-\mathbf{z}^k$ obeys the recursion without source from non-negative values. (b) '
                  r'$G=\mathbf{o}^{\top}\mathbf{z}^n+\mathbf{o}^{\top}(\mathbf{c}^n-\mathbf{z}^n)$ and '
                  r'$\mathbf{o}^{\top}\mathbf{z}^n\le\max_I z^n$. (c) If the salt inside $I$ at step $k_0$ was '
                  r'relic, the part of (b) is relic; the second statement is (a).'))
    add(('p', 'In words: salt does not jump. Whatever enters a region must cross its border, and mixing can only '
              'lower its concentration on the way. A sample that is saltier than everything around it has been '
              'since a given time therefore holds salt that was already there at that time. This is the discrete '
              'maximum principle ' + cite('ciarlet1970', 'protter1984') + ' applied to a label, and it turns a '
              'familiar field argument, that an inland maximum of salinity cannot be active intrusion, into a '
              'statement with hypotheses. The hypotheses are the price. The border must be closed in three '
              'dimensions, also from below. Its history since step $k_0$ must be known, because salt may have '
              'crossed it at a higher concentration than it has now. And no source other than the sea may act '
              'inside the set. Read the other way, the theorem is a rule for monitoring: modern seawater that '
              r'supplies the part $G_M$ of a well has left, on every closed surface between the sea and the '
              r'well, a concentration of at least $G_M$ at some time. Section 4.11 shows both outcomes, a '
              'certificate for the pore water of a clay layer and none for the wells of the test section.'))

    add(('p', 'Theorem 6 uses no property of the flow, and it certifies nothing for a sample that is fresher '
              'than its surroundings have been. The direction of the flow supplies what is missing. Salt that '
              'stands landward of a section through an aquifer whose water moves towards the sea is held there '
              'by dispersion against the flow, and what dispersion can hold falls with the distance from the '
              'section. The next statement measures this, first for any flow by a comparison vector, then in '
              'closed form from the water that each cell receives from its two sides, and it ends with the '
              r'balance of a cut. Let the cells of $I$ be arranged in slices $I_1,I_2,\dots$, numbered from the '
              r'border, which is slice zero, such that the matrices $\mathbf{T}_k$ link only cells of one slice '
              'or of neighbouring slices. The columns of a grid landward of one of them are an example, and so '
              'are, on any grid, the sets of cells at one, two and more links from the border. Write $j(i)$ for '
              r'the slice of cell $i$. A cell of slice $j$ receives water, by flow and by dispersion, from the '
              'slices on its seaward and on its landward side at the rates'))
    add(('eq', 'sides', r'T^{-}_{k,i}=\sum_{l\in I_{j-1}}|T_{k,il}|,\qquad T^{+}_{k,i}=\sum_{l\in I_{j+1}}'
                        r'|T_{k,il}| ,'))
    add(('p', r'and its return ratio $\zeta_{k,i}$ is the smaller root of'))
    add(('eq', 'retratio', r'T^{+}_{k,i}\,\zeta^{2}-\left(f_{k,i}+T^{+}_{k,i}+T^{-}_{k,i}\right)\zeta+'
                           r'T^{-}_{k,i}=0 ,'))
    add(('p', r'the only root where $T^{+}_{k,i}=0$, and zero where $T^{-}_{k,i}=0$. Where no fresh water '
              r'enters the cell it is the smaller of $T^{-}_{k,i}/T^{+}_{k,i}$ and one: the water that the cell '
              'receives from its seaward side over the water that it receives from its landward side. '
              r'$\mathbf{T}_{k,II}$ denotes the block of $\mathbf{T}_k$ with rows and columns in $I$, and '
              r'$|\mathbf{T}_{k,I\partial I}|$ the block with rows in $I$ and columns in the border, without its '
              r'signs. For the balance, let $L_j$ be the cells of $I$ landward of slice $j$, and let '
              r'$W^{-}_{k,j}(\mathbf{z})$ and $W^{+}_{k,j}(\mathbf{z})$ be the salt that slice $j$ passes per '
              r'unit time to the slice on its seaward and on its landward side, '
              r'$W^{\mp}_{k,j}(\mathbf{z})=\sum_{i\in I_j}\sum_{l\in I_{j\mp 1}}|T_{k,li}|\,z_i$.'))
    add(('stmt', 'Proposition 6 (salt held against the flow).',
         r'Let the set $I$, its border, the label $\mathbf{z}^k$ and $C_{\partial}$ be those of Theorem 6, under '
         r'(A1) and (A2). (a) Comparison. Let the vector $\bar{\mathbf{z}}\ge\mathbf{0}$ on $I$ satisfy'))
    add(('eq', 'compare', r'\mathbf{T}_{k,II}\,\bar{\mathbf{z}}\ \ge\ |\mathbf{T}_{k,I\partial I}|\,\mathbf{1}'
                          r'\qquad\text{for}\quad k_0<k\le n .'))
    add(('stmt', '', 'Then, for every cell of the set and for a sample as in Theorem 6(b),'))
    add(('eq', 'held', r'z^{n}_i\ \le\ \bar{z}_i\,C_{\partial},\qquad \mathbf{o}^{\top}(\mathbf{c}^{n}-'
                       r'\mathbf{z}^{n})\ \ge\ G-(\mathbf{o}^{\top}\bar{\mathbf{z}})\,C_{\partial} .'))
    add(('stmt', '', r'The vector of ones satisfies [[compare]], which is Theorem 6. For a stationary flow under '
                     r'(A4), the smallest vector that satisfies it is the return fraction'))
    add(('eq', 'retfrac', r'\mathbf{z}_{\infty}=\mathbf{T}_{II}^{-1}\,|\mathbf{T}_{I\partial I}|\,\mathbf{1}='
                          r'\mathbf{1}-\mathbf{T}_{II}^{-1}\,\mathbf{f}_{I} ,'))
    add(('stmt', '', r'and $C_{\partial}\,\mathbf{z}_{\infty}$ is the state that the label approaches when the '
                     r'border is held at $C_{\partial}$, so that the bound cannot be improved. (b) Slices. '
                     r'Every return ratio lies in $[0,1]$. Let $\hat{\zeta}_j$ be the largest return ratio over '
                     r'the steps $k_0<k\le n$ and over the cells of slice $j$ and of the slices landward of it. '
                     r'Then $\bar{z}_i=\hat{\zeta}_1\hat{\zeta}_2\cdots\hat{\zeta}_{j(i)}$ satisfies [[compare]], '
                     'so that'))
    add(('eq', 'product', r'z^{n}_i\ \le\ \hat{\zeta}_1\,\hat{\zeta}_2\cdots\hat{\zeta}_{j(i)}\ C_{\partial} .'))
    add(('stmt', '', r'For a flow in layers towards the border, on slices of the width $\Delta x$ and with '
                     r'upwind advection, the return ratio of a cell is $(1+\Delta x/d_L)^{-1}$, where the '
                     r'dispersion length $d_L$ is the longitudinal dispersion coefficient of its layer, molecular '
                     'diffusion included, divided by the velocity of its water. With the largest dispersion '
                     r'length of the layers and the distance $x_i=j(i)\,\Delta x$ from the border,'))
    add(('eq', 'layered', r'z^{n}_i\ \le\ \left(1+\frac{\Delta x}{d_L}\right)^{-j(i)}C_{\partial}\ '
                          r'\longrightarrow\ e^{-x_i/d_L}\,C_{\partial}\qquad(\Delta x\to 0) ,'))
    add(('stmt', '', r'and when all layers have the same dispersion length the first bound is the return '
                     r'fraction itself. (c) Ledger of a cut. Under (A3), for a label without source in $L_j$,'))
    add(('eq', 'ledger', r'W^{+}_{k,j}(\mathbf{z}^{k})=W^{-}_{k,j+1}(\mathbf{z}^{k})+\sum_{i\in L_j}\ell_{k,i}\,'
                         r'z^{k}_i+\sum_{i\in L_j}\frac{s_i}{\Delta t_k}\left(z^{k}_i-z^{k-1}_i\right) .'))
    add(('stmt', '', r'The store of the label landward of slice $j$ therefore falls during step $k$, per unit '
                     r'time, by at least $W^{-}_{k,j+1}(\mathbf{z}^{k})-W^{+}_{k,j}(\mathbf{z}^{k})$. While that '
                     'store does not fall, as in a steady state and for the modern label of a stationary flow at '
                     'every step,'))
    add(('eq', 'decayw', r'W^{-}_{k,j+1}(\mathbf{z}^{k})\ \le\ W^{+}_{k,j}(\mathbf{z}^{k})\ \le\ '
                         r'\zeta^{\prime}_{k,j}\,W^{-}_{k,j}(\mathbf{z}^{k}) ,'))
    add(('stmt', '', r'where $\zeta^{\prime}_{k,j}$ is the largest ratio, over the cells of slice $j$, of the '
                     'water that a cell passes to its landward side to the water that it passes to its seaward '
                     'side.'))
    add(('proof', r'(a) With $b_{k,i}=0$ on $I$, the rows of the step that belong to $I$ read '
                  r'$(\mathbf{S}_k+\mathbf{T}_{k,II})\,\mathbf{z}^{k}_I=\mathbf{S}_k\mathbf{z}^{k-1}_I+'
                  r'|\mathbf{T}_{k,I\partial I}|\,\mathbf{z}^{k}_{\partial I}$, with $\mathbf{S}_k$ restricted to '
                  r'$I$. Let $\mathbf{y}^{k}=C_{\partial}\bar{\mathbf{z}}-\mathbf{z}^{k}_I$. By [[compare]], '
                  r'$(\mathbf{S}_k+\mathbf{T}_{k,II})\,\mathbf{y}^{k}\ge\mathbf{S}_k\mathbf{y}^{k-1}+'
                  r'|\mathbf{T}_{k,I\partial I}|\,(C_{\partial}\mathbf{1}-\mathbf{z}^{k}_{\partial I})\ge'
                  r'\mathbf{S}_k\mathbf{y}^{k-1}$. The matrix $\mathbf{S}_k+\mathbf{T}_{k,II}$ has non-positive '
                  r'off-diagonal entries and, by (A2), the positive row sums $s_i/\Delta t_k+f_{k,i}+'
                  r'\sum_{l\in\partial I}|T_{k,il}|$; it is a non-singular M-matrix with a non-negative inverse. '
                  r'Induction from $\mathbf{y}^{k_0}=C_{\partial}\bar{\mathbf{z}}\ge\mathbf{0}$ gives '
                  r'$\mathbf{y}^{n}\ge\mathbf{0}$, and the statement for a sample follows as in Theorem 6(b). By '
                  r'(A2) the rows of $I$ sum to $\mathbf{T}_{II}\mathbf{1}-|\mathbf{T}_{I\partial I}|\mathbf{1}='
                  r'\mathbf{f}_I\ge\mathbf{0}$: the vector of ones satisfies [[compare]], and the two forms of '
                  r'[[retfrac]] agree. Under (A4) every connected part of $I$ is linked to the border, so that '
                  r'$\mathbf{T}_{II}$ is a non-singular M-matrix; if $\bar{\mathbf{z}}$ satisfies [[compare]], '
                  r'$\mathbf{T}_{II}(\bar{\mathbf{z}}-\mathbf{z}_{\infty})\ge\mathbf{0}$ and hence '
                  r'$\bar{\mathbf{z}}\ge\mathbf{z}_{\infty}$. With the border held at $C_{\partial}$, '
                  r'$\mathbf{y}^{k}=C_{\partial}\mathbf{z}_{\infty}-\mathbf{z}^{k}_I$ obeys '
                  r'$(\mathbf{S}_{\Delta}+\mathbf{T}_{II})\,\mathbf{y}^{k}=\mathbf{S}_{\Delta}\mathbf{y}^{k-1}$ '
                  'and tends to zero. (b) Let $g(\\zeta)$ be the left side of [[retratio]]. '
                  r'$g(0)=T^{-}_{k,i}\ge 0$ and $g(1)=-f_{k,i}\le 0$, and $g$ is convex, or linear where '
                  r'$T^{+}_{k,i}=0$: the smaller root lies in $[0,1]$ and $g\le 0$ between it and one. Let '
                  r'$\pi_j=\hat{\zeta}_1\cdots\hat{\zeta}_j$ and $\pi_0=1$. For a cell of slice $j$, (A1) and '
                  r'(A2) give the diagonal entry $f_{k,i}+T^{-}_{k,i}+T^{+}_{k,i}$ plus the links within the '
                  r'slice, which cancel because $\bar{\mathbf{z}}$ is constant on a slice. Row $i$ of '
                  r'$\mathbf{T}_{k,II}\bar{\mathbf{z}}-|\mathbf{T}_{k,I\partial I}|\mathbf{1}$ is therefore '
                  r'$\pi_{j-1}[(f_{k,i}+T^{-}_{k,i}+T^{+}_{k,i})\,\hat{\zeta}_j-T^{+}_{k,i}\,\hat{\zeta}_j'
                  r'\hat{\zeta}_{j+1}-T^{-}_{k,i}]\ge-\pi_{j-1}\,g(\hat{\zeta}_j)\ge 0$, because '
                  r'$\hat{\zeta}_{j+1}\le\hat{\zeta}_j$ and $\zeta_{k,i}\le\hat{\zeta}_j\le 1$. In a layer the '
                  r'cell receives the dispersive exchange $E$ from its seaward side and $E+Q$ from its landward '
                  r'side, where $Q$ is the flow through it, or $E$ and the fresh inflow $Q$ in the last slice. '
                  r'In both cases the smaller root is $E/(E+Q)$, and $E/Q=d_L/\Delta x$. For one common ratio, '
                  r'$g$ vanishes in every row: [[compare]] holds with equality and $\bar{\mathbf{z}}='
                  r'\mathbf{z}_{\infty}$. The limit follows from $\ln(1+u)\le u$, which also shows that the '
                  r'bound of the grid exceeds its limit. (c) Summing the rows of $L_j$ gives '
                  r'$\sum_{i\in L_j}(s_i/\Delta t_k)(z^{k}_i-z^{k-1}_i)+\sum_{l}z^{k}_l\sum_{i\in L_j}T_{k,il}=0$. '
                  r'For $l\in L_j$, (A3) turns the inner sum into $\ell_{k,l}$ plus what cell $l$ passes to '
                  r'cells outside $L_j$, which is non-zero only in slice $j+1$. For $l$ in slice $j$ the inner '
                  r'sum is minus what the cell passes to slice $j+1$, and for all other cells it vanishes. This '
                  r'is [[ledger]]. The bound on the fall of the store uses $\boldsymbol{\ell}_k\ge\mathbf{0}$ '
                  r'and $\mathbf{z}^k\ge\mathbf{0}$. In a steady state the store is constant. For a stationary '
                  r'flow the modern label grows in every cell, since $\mathbf{m}^{k+1}-\mathbf{m}^{k}=\mathbf{M}'
                  r'(\mathbf{m}^{k}-\mathbf{m}^{k-1})$ and $\mathbf{m}^{1}-\mathbf{m}^{0}=\mathbf{A}^{-1}'
                  r'\mathbf{b}\ge\mathbf{0}$. The second inequality of [[decayw]] is the definition of '
                  r'$\zeta^{\prime}_{k,j}$.'))
    add(('p', 'Part (a) orders the certificates by what is known of the flow. With no knowledge the comparison '
              'vector is one and the certificate is that of Theorem 6. With a flow model it is the return '
              'fraction, at the cost of one linear solve, and no bound from the border is better. Part (b) lies '
              'between the two: it asks, for each cell, only for the water that it receives from its two sides, '
              'and for a flow in layers only for the dispersion length. Its content is [[layered]]. Against a '
              'flow, salt is held over a few dispersion lengths and no farther. A sample with the seawater '
              r'fraction $G$ at the distance $x$ landward of a section on which the fraction has not exceeded '
              r'$C_{\partial}$ can consist of salt from that section only if $x/d_L\le\ln(C_{\partial}/G)$. The '
              'left side is the Péclet number of the stretch, and the condition is that of the fine grid; a '
              'coarse grid with upwind advection holds salt farther than the aquifer does, by its numerical '
              'dispersion. Part (c) is the balance behind this. What the flow carries seaward across a cut, '
              'less what dispersion returns across it, is taken from the store landward of the cut. A steady '
              r'wedge and an advancing one therefore thin out landward at least as fast as the ratios '
              r'$\zeta^{\prime}_{k,j}$ prescribe. A profile that is flatter than this identifies a store that is '
              'being emptied: a relic in the water, whose chloride must then fall, or the pore water of layers '
              'of low permeability, whose release Proposition 3 and Corollary 5 bound. The shape of a salinity '
              'profile along the flow thus carries information on the origin that a single sample does not. '
              'The hypotheses are those of Theorem 6. The bounds of (b) are as good as the ratios, and a well '
              'landward of the border raises them to one, because it draws water from its seaward side; '
              'pumping is then a separate alternative, to be tested with the history of abstraction. Section '
              '4.11 verifies the three parts.'))

    # ------------------------------------------------------------------------------------------ 3.11 decisions
    add(('dest', 'S'))
    add(('h2', '3.11. Which measurements decide'))
    add(('p', 'The statements of Section 3 and of this section give, for each candidate origin of the sampled '
              r'chloride, what a marker would show. Let there be $J$ origins with the shares $\rho_j\ge 0$, '
              r'$\sum_j\rho_j=1$, of the sampled '
              r'seawater fraction, and $K$ markers. Along a realised history every marker of Sections 3.2 and 3.8 '
              'is linear in the chloride of each origin, so its value per unit of sampled chloride is '
              r'$y_k=\sum_j\rho_j\,a_{kj}$, where the signature $a_{kj}$ is the value that the chloride of '
              r'origin $j$ carries: the isotope ratio, the deviation of sodium relative to the sodium of '
              'seawater, the loss of a decaying constituent. A signature depends on the history and is rarely '
              r'known exactly. What the theory provides is an interval $[a^{-}_{kj},a^{+}_{kj}]$; a sign rule is '
              r'an interval with one end at zero. The reading $\hat{y}_k$ has an error of at most $\sigma_k$. '
              'Two conditions are understood. For the exchange of Section 3.8 the weights of an origin are those '
              'of the realised history of all origins together, so its interval must hold for every admissible '
              'mixture, as the sign rules do. Last, the signatures are taken to vary over their intervals '
              'independently of each other; where they are tied, for instance two markers through one history, '
              'the sets below are outer bounds and the conditions of parts (b) and (c) remain sufficient.'))
    add(('stmt', 'Theorem 7 (what a panel of markers identifies).',
         '(a) The shares that the readings admit are exactly the polytope'))
    add(('eq', 'polytope', r'\mathcal{R}=\left\{\boldsymbol{\rho}\ge\mathbf{0},\ \mathbf{1}^{\top}\boldsymbol{\rho}=1:'
                           r'\ \ \sum_j\rho_j\,a^{-}_{kj}-\sigma_k\ \le\ \hat{y}_k\ \le\ \sum_j\rho_j\,a^{+}_{kj}+'
                           r'\sigma_k,\ \ k=1,\dots,K\right\} ,'))
    add(('stmt', '', 'and the values that they admit for any linear function of the shares form an interval whose '
                     'ends are given by two linear programmes. (b) Two groups. Let the signatures of one marker '
                     r'fill $[\alpha^{-},\alpha^{+}]$ over the origins of a group $\mathcal{A}$ and '
                     r'$[\beta^{-},\beta^{+}]$ over those of the complementary group $\mathcal{B}$, with '
                     r'$\beta^{-}>\alpha^{+}$. The share of $\mathcal{B}$ that one reading admits is exactly'))
    add(('eq', 'twogroups', r'\max\left\{0,\ \frac{\hat{y}-\sigma-\alpha^{+}}{\beta^{+}-\alpha^{+}}\right\}\ \le\ '
                            r'\rho_{\mathcal{B}}\ \le\ \min\left\{1,\ \frac{\hat{y}+\sigma-\alpha^{-}}'
                            r'{\beta^{-}-\alpha^{-}}\right\} ,'))
    add(('stmt', '', r'and a share $\rho_{\mathcal{B}}$ is detected for all admissible signatures and errors, '
                     'that is, the lower end is positive, if and only if'))
    add(('eq', 'precision', r'\rho_{\mathcal{B}}>\frac{2\sigma+\alpha^{+}-\alpha^{-}}{\beta^{-}-\alpha^{-}},'
                            r'\qquad\text{equivalently}\qquad \sigma<\tfrac12\left[\rho_{\mathcal{B}}\,(\beta^{-}-'
                            r'\alpha^{-})-(\alpha^{+}-\alpha^{-})\right] .'))
    add(('stmt', '', r'(c) Pure origins. Call two origins separated by marker $k$ if their intervals are more '
                     r'than $2\sigma_k$ apart. A panel of markers decides among the pure origins, for every truth, '
                     'every admissible signature and every admissible error, if and only if every pair of origins '
                     'is separated by at least one marker of the panel.'))
    add(('proof', r'(a) If shares, signatures in their intervals and errors within their bounds produce the '
                  r'readings, then $\boldsymbol{\rho}\ge\mathbf{0}$ gives $\sum_j\rho_ja^{-}_{kj}\le y_k\le\sum_j'
                  r'\rho_ja^{+}_{kj}$, and $|\hat{y}_k-y_k|\le\sigma_k$ gives the inequalities of [[polytope]]. '
                  r'Conversely, if $\boldsymbol{\rho}$ satisfies them, the interval $[\sum_j\rho_ja^{-}_{kj},'
                  r'\sum_j\rho_ja^{+}_{kj}]$ meets $[\hat{y}_k-\sigma_k,\hat{y}_k+\sigma_k]$; the signatures '
                  r'$a^{-}_{kj}+t\,(a^{+}_{kj}-a^{-}_{kj})$, $0\le t\le 1$, sweep the first interval, and one value '
                  r'of $t$ gives a marker value within $\sigma_k$ of the reading. A linear function takes an '
                  r'interval of values on a polytope. (b) At a given $\rho_{\mathcal{B}}$ every division of the '
                  r'two shares among the origins of the groups gives a pair, the lower value $\sum_j\rho_ja^{-}_j$ '
                  r'and the upper value $\sum_j\rho_ja^{+}_j$ of the marker. The pairs form a convex set, and in '
                  r'each the lower value does not exceed the upper one. The smallest lower value is '
                  r'$(1-\rho_{\mathcal{B}})\alpha^{-}+\rho_{\mathcal{B}}\beta^{-}$ and the largest upper value '
                  r'$(1-\rho_{\mathcal{B}})\alpha^{+}+\rho_{\mathcal{B}}\beta^{+}$, each taken when the groups are '
                  r'concentrated on the origins with the extreme ends. By [[polytope]] the share is admitted only '
                  r'if the first is at most $\hat{y}+\sigma$ and the second at least $\hat{y}-\sigma$, and these '
                  r'two conditions are the two ends of [[twogroups]]. Conversely, let both hold. If neither of '
                  r'the two extreme divisions satisfies both inequalities of [[polytope]], the upper value passes '
                  r'through $\hat{y}-\sigma$ on the segment between them, and at that point the lower value, which '
                  r'does not exceed it, is below $\hat{y}+\sigma$. The smallest reading that a share '
                  r'$\rho_{\mathcal{B}}$ can produce is the smallest lower value minus $\sigma$, and the lower end '
                  r'of [[twogroups]] is positive for it if and only if it exceeds $\alpha^{+}+\sigma$, which is '
                  r'[[precision]]. (c) Let origin $j$ be the truth. If a '
                  r'marker $k$ of the panel separates $j$ from $j^{\prime}$, the reading lies within $\sigma_k$ of '
                  r'the interval of $j$, hence more than $\sigma_k$ from that of $j^{\prime}$, which is not '
                  r'admitted. If no marker of the panel separates the pair, there are for every $k$ of the panel '
                  r'values $a_k$ and $a^{\prime}_k$ in the two intervals with $|a_k-a^{\prime}_k|\le 2\sigma_k$, '
                  r'and the readings $(a_k+a^{\prime}_k)/2$ are admitted by both origins.'))
    add(('p', 'The theorem turns the bounds of the previous sections into requirements on the measurements. Part '
              '(a) is the partial identification of ' + cite_t('manski2003') + ' for mixing with uncertain '
              'end-members: it reports the set of shares that the chemistry admits, without choosing one. The '
              'relic meter of Corollary 1 is the case of two origins with exact signatures. Condition '
              '[[precision]] gives the precision that a marker needs to reveal a given share, and it shows when no '
              r'precision suffices: when the spread of the signatures within the group, $\alpha^{+}-\alpha^{-}$, '
              r'exceeds $\rho_{\mathcal{B}}(\beta^{-}-\alpha^{-})$. By part (c) the smallest panel that decides '
              'is a smallest set of markers that separates every pair of origins. This is the set-covering '
              'problem ' + cite('karp1972') + ', for which the greedy choice is within a logarithmic factor of '
              'the optimum ' + cite('chvatal1979') + '; for the handful of markers of hydrochemistry all panels '
              'can be enumerated, also with unequal costs.'))

    # ------------------------------------------------------------------------------------------ 3.12 procedure
    add(('dest', 'M'))
    add(('h2', '3.12. A decision procedure'))
    add(('p', 'The results combine into a procedure for a well with an observed seawater fraction of unknown origin.'))
    add(('b', '**Step 1, the modern part.** For the admissible flows, compute the modern part that the present wedge '
              'and the pumping history can give to the sample, at the position and the depth of its screen. The '
              'difference to the observed value is the relic part that is needed.'))
    add(('b', '**Step 2, relics in the mobile part.** Compute the survival cap of the sample and the age bound '
              r'$T^{*}$ of the needed part (Theorem 2), with the coupled model for strong relics; where the natural '
              'flow has varied or the shore has moved, use the robust cap and the bound for relics of mixed age '
              '(Theorem 5, Corollary 6). Compare with the time since marine conditions that the geology gives.'))
    add(('b', '**Step 3, relics in layers of low permeability.** If the mobile part is excluded, Proposition 3 '
              'gives the flow that the sampled layer may carry, the thickness that the releasing layers need and '
              'the transit time implied, and Corollary 5 reads the rise of chloride between two wells on one flow '
              'line in the same way, once the relic that the water between them held at the start of the count '
              'is bounded.'))
    add(('b', '**Step 4, markers.** Read the existing chemistry with the corollaries of Theorem 1 and with Theorem '
              '4: marine ratios of conservative ions are blind to the question (Corollary 1), the deviation of '
              'sodium has the sign opposite to the weighted change of chloride, also for the real isotherm '
              '(Theorem 4, Proposition 5), the chlorine isotopes separate diffusive supply from supply by flow '
              '(Corollary 3 and Proposition 3), and decaying constituents date the exposure (Corollary 4).'))
    add(('b', '**Step 5, the certificates.** Where the distribution of salinity around the well and its history are '
              'mapped, Theorem 6 certifies, without a flow model, the part of the sample that exceeds everything '
              'that has surrounded it. Where the direction of the natural flow is known as well, Proposition 6 '
              'sharpens the certificate by the return fraction of the sample, bounds the distance over which '
              'salt is held against the flow, and reads a profile along the flow that thins out too slowly as '
              'a store that is being emptied.'))
    add(('b', '**Step 6, what to measure.** For the origins that remain, Theorem 7 gives the shares that the '
              'existing readings admit, the smallest panel of further markers that decides, and the precision that '
              'each needs. Theorem 3 and Proposition 2 give the interval in which the relic part of a later sample '
              'must lie, so that origins whose intervals do not overlap are separated by one repeated analysis.'))
    return B
