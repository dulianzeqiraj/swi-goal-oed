"""RELIC-GO article, part B: the theory (Section 3). Statements and proofs; no numbers of the experiments."""
from relic_common import cite, cite_t, cite_in


def part(R, s):
    B = []
    add = B.append
    add(('h', '3. Theory'))
    add(('p', 'This section states the results and proves them. The statements that the application uses less '
              '(Theorems 3, 5 and 7, Propositions 2, 4 and 5, and Corollaries 3, 4 and 6) are given with their '
              'proofs in '
              'Section <<further>> of the Supplementary Material.'))

    # ------------------------------------------------------------------------------------------ 3.1 labels
    add(('h2', '3.1. Exact labels of relic and modern seawater'))
    add(('p', r'Let the history start at step 0 with the field $\mathbf{c}^0$, '
              r'$\mathbf{0}\le\mathbf{c}^0\le\mathbf{1}$, of which the part $\mathbf{e}$, '
              r'$\mathbf{0}\le\mathbf{e}\le\mathbf{c}^0$, is relic seawater: salt that was in place before the present '
              'circulation. Everything else is modern: the seawater of the wedge at step 0 and all the seawater that '
              'enters through the sea boundary afterwards. Two labels follow the realised flow,'))
    add(('eq', 'labels', [r'\mathbf{r}^0=\mathbf{e},\qquad \mathbf{A}_k\,\mathbf{r}^{k}=\mathbf{S}_k\,\mathbf{r}^{k-1},',
                          r'\mathbf{m}^0=\mathbf{c}^0-\mathbf{e},\qquad '
                          r'\mathbf{A}_k\,\mathbf{m}^{k}=\mathbf{S}_k\,\mathbf{m}^{k-1}+\mathbf{b}_k .']))
    add(('p', 'The relic label has no source, so relic seawater can only be diluted, displaced and discharged. The '
              'modern label takes the whole boundary source.'))
    add(('stmt', 'Proposition 1 (exact labels and their weights).',
         r'(a) $\mathbf{r}^k\ge\mathbf{0}$, $\mathbf{m}^k\ge\mathbf{0}$ and '
         r'$\mathbf{r}^k+\mathbf{m}^k=\mathbf{c}^k$ for every step and every relic field. (b) For a sample '
         r'$\mathbf{o}\ge\mathbf{0}$ let $\boldsymbol{\lambda}_n=\mathbf{A}_n^{-\top}\mathbf{o}$, '
         r'$\boldsymbol{\lambda}_{k-1}=\mathbf{A}_{k-1}^{-\top}\mathbf{S}_k\boldsymbol{\lambda}_k$ for $k=n,\dots,2$, '
         r'and $\mathbf{g}=\mathbf{S}_1\boldsymbol{\lambda}_1$. Then $\mathbf{g}\ge\mathbf{0}$, '
         r'$\mathbf{g}^{\top}\mathbf{1}\le\mathbf{o}^{\top}\mathbf{1}$, and the relic and modern parts of the sample are'))
    add(('eq', 'adjoint', r'G_R=\mathbf{o}^{\top}\mathbf{r}^{n}=\mathbf{g}^{\top}\mathbf{e},\qquad '
                          r'G_M=\mathbf{o}^{\top}\mathbf{m}^{n}=\mathbf{g}^{\top}(\mathbf{c}^0-\mathbf{e})+'
                          r'\sum_{k=1}^{n}\boldsymbol{\lambda}_k^{\top}\mathbf{b}_k .'))
    add(('stmt', '', r'(c) For $G>0$ the relic share $\rho_R=G_R/G$ lies in $[0,1]$ and is a property of the history alone: it '
                     'needs no reference scenario.'))
    add(('proof', r'(a) By Lemma 1(a), $\mathbf{A}_k^{-1}\ge 0$, so both recursions keep non-negative vectors '
                  r'non-negative. The sum $\mathbf{r}^k+\mathbf{m}^k$ obeys the recursion [[step]] of '
                  r'$\mathbf{c}^k$ with the same initial value, and $\mathbf{A}_k$ is non-singular. (b) '
                  r'$\mathbf{o}^{\top}\mathbf{r}^{n}=\boldsymbol{\lambda}_n^{\top}\mathbf{A}_n\mathbf{r}^{n}='
                  r'(\mathbf{S}_n\boldsymbol{\lambda}_n)^{\top}\mathbf{r}^{n-1}='
                  r'\boldsymbol{\lambda}_{n-1}^{\top}\mathbf{A}_{n-1}\mathbf{r}^{n-1}$, and so on down to '
                  r'$\boldsymbol{\lambda}_1^{\top}\mathbf{S}_1\mathbf{r}^0=\mathbf{g}^{\top}\mathbf{e}$. The same '
                  r'steps applied to $\mathbf{m}$ collect the term $\boldsymbol{\lambda}_k^{\top}\mathbf{b}_k$ at every '
                  r'step. In terms of the step matrices, $\mathbf{g}^{\top}=\mathbf{o}^{\top}\mathbf{M}_n\cdots'
                  r'\mathbf{M}_1$; every factor is non-negative and $\mathbf{M}_k\mathbf{1}\le\mathbf{1}$ by Lemma '
                  r'1(b), which gives the sign and the bound of $\mathbf{g}$. (c) follows from (a).'))
    add(('p', r'The entry $g_i$ is the relic part that the sample receives per unit of relic concentration placed in '
              r'cell $i$ at step 0. One backward sweep of transposed solves gives the whole vector. Three remarks fix '
              'what the proposition does and does not say. First, the common way to attribute salinity is to compare '
              'a model run with the relic and one without. In a variable-density model the difference of the two runs '
              'is not the relic part, because the relic changes the flow that carries the modern seawater; the labels '
              'are the parts of one and the same run. Second, the labels are exact for every strength of the relic, '
              r'but the operators $\mathbf{A}_k$ depend on the state and therefore on the relic, and the map from '
              r'$\mathbf{e}$ to $G_R$ is linear only when the flow does not depend on the relic. Section 3.7 states '
              'the order of this dependence. Third, what counts as relic is defined by the choice of step 0, the time '
              'at which the earlier regime ended.'))

    # ------------------------------------------------------------------------------------------ 3.2 markers
    add(('h2', '3.2. Markers: one identity and its corollaries'))
    add(('p', 'A marker is anything else that the water carries and that can be measured in the sample: another ion, '
              'an isotope, a radioactive or reactive constituent. We scale a marker by its concentration in seawater, '
              r'so that a marker that behaved exactly as chloride would equal $\mathbf{c}$. Its step has its own '
              'storage (retardation), transport (diffusion coefficient, loss) and boundary source,'))
    add(('eq', 'markerstep', r'\mathbf{A}^{u}_k\,\mathbf{u}^{k}=\mathbf{S}^{u}_k\,\mathbf{u}^{k-1}+\mathbf{b}^{u}_k,'
                             r'\qquad \mathbf{A}^{u}_k=\mathbf{S}^{u}_k+\mathbf{T}^{u}_k ,'))
    add(('p', r'and $\mathbf{d}^k=\mathbf{u}^k-\mathbf{c}^k$ is its deviation from chloride.'))
    add(('stmt', 'Theorem 1 (operator-contrast identity).', 'The deviation of a marker from chloride obeys'))
    add(('eq', 'contrast', r'\mathbf{A}^{u}_k\,\mathbf{d}^{k}=\mathbf{S}^{u}_k\,\mathbf{d}^{k-1}+'
                           r'(\mathbf{b}^{u}_k-\mathbf{b}_k)-(\mathbf{S}^{u}_k-\mathbf{S}_k)(\mathbf{c}^{k}-\mathbf{c}^{k-1})'
                           r'-(\mathbf{T}^{u}_k-\mathbf{T}_k)\,\mathbf{c}^{k} .'))
    add(('stmt', '', r'With $\boldsymbol{\mu}_n=(\mathbf{A}^{u}_n)^{-\top}\mathbf{o}$ and '
                     r'$\boldsymbol{\mu}_{k-1}=(\mathbf{A}^{u}_{k-1})^{-\top}\mathbf{S}^{u}_k\boldsymbol{\mu}_k$, its value '
                     'in the sample is'))
    add(('eq', 'contrastadj', [r'\mathbf{o}^{\top}\mathbf{d}^{n}=\boldsymbol{\mu}_1^{\top}\mathbf{S}^{u}_1\mathbf{d}^{0}+'
                               r'\sum_{k=1}^{n}\boldsymbol{\mu}_k^{\top}(\mathbf{b}^{u}_k-\mathbf{b}_k)',
                               r'-\sum_{k=1}^{n}\boldsymbol{\mu}_k^{\top}\left[(\mathbf{S}^{u}_k-\mathbf{S}_k)'
                               r'(\mathbf{c}^{k}-\mathbf{c}^{k-1})+(\mathbf{T}^{u}_k-\mathbf{T}_k)\,\mathbf{c}^{k}\right] .']))
    add(('stmt', '', r'If every $\mathbf{A}^{u}_k$ is a non-singular M-matrix and every $\mathbf{S}^{u}_k$ a '
                     r'non-negative diagonal matrix, then $\boldsymbol{\mu}_k\ge\mathbf{0}$.'))
    add(('proof', r'Subtract [[step]] from [[markerstep]] and write $\mathbf{u}=\mathbf{d}+\mathbf{c}$ on both sides: '
                  r'$\mathbf{A}^{u}_k\mathbf{d}^{k}=\mathbf{S}^{u}_k\mathbf{d}^{k-1}+(\mathbf{S}^{u}_k-\mathbf{S}_k)'
                  r'\mathbf{c}^{k-1}+(\mathbf{b}^{u}_k-\mathbf{b}_k)-(\mathbf{A}^{u}_k-\mathbf{A}_k)\mathbf{c}^{k}$. '
                  r'Since $\mathbf{A}^{u}_k-\mathbf{A}_k=(\mathbf{S}^{u}_k-\mathbf{S}_k)+(\mathbf{T}^{u}_k-\mathbf{T}_k)$, '
                  r'this is [[contrast]]. The second form follows by the backward sweep of Proposition 1(b) applied to '
                  r'the recursion of $\mathbf{d}$, and the sign of $\boldsymbol{\mu}_k$ from the non-negative inverse '
                  'of an M-matrix.'))
    add(('p', 'The identity says that a marker deviates from chloride only where and when its operators differ from '
              'those of chloride, and that each difference acts on a known quantity: a difference in storage acts on '
              'the change of chloride in time, a difference in transport on the chloride itself, and a difference in '
              'the boundary source directly. Its corollaries are the cases met in practice; two of them, for '
              'the chlorine isotopes and for a marker that is lost (Corollaries 3 and 4), are given in Section '
              '<<further>> of the Supplementary Material.'))
    add(('stmt', 'Corollary 1 (conservative markers are blind; the relic meter).',
         r'Let a marker have the operators of chloride and the signatures $u_f$ in the fresh inflow, $u_s$ in modern '
         r'seawater and $u_R$ in the relic water: $\mathbf{b}^{u}_k=u_s\mathbf{b}_k+u_f\mathbf{f}_k$ and '
         r'$\mathbf{u}^0=u_f(\mathbf{1}-\mathbf{c}^0)+u_s(\mathbf{c}^0-\mathbf{e})+u_R\mathbf{e}$. Then, for every '
         'step and every flow,'))
    add(('eq', 'cons', r'\mathbf{u}^{k}=u_f\mathbf{1}+(u_s-u_f)\,\mathbf{c}^{k}+(u_R-u_s)\,\mathbf{r}^{k} .'))
    add(('stmt', '', r'(a) If $u_R=u_s$, the marker is a function of chloride alone: it carries no information on the '
                     r'origin, whatever the flow, the dispersion and the relic field. (b) If $u_R\ne u_s$, with sample '
                     r'weights that sum to one,'))
    add(('eq', 'meter', r'G_R=\frac{\mathbf{o}^{\top}\mathbf{u}^{n}-u_f-(u_s-u_f)\,G}{u_R-u_s} .'))
    add(('proof', r'Let $\mathbf{w}^k=\mathbf{u}^k-u_f\mathbf{1}-(u_s-u_f)\mathbf{c}^k$. Using '
                  r'$\mathbf{A}_k\mathbf{1}=\mathbf{S}_k\mathbf{1}+\mathbf{b}_k+\mathbf{f}_k$ and [[step]], '
                  r'$\mathbf{A}_k\mathbf{w}^k=\mathbf{S}_k\mathbf{u}^{k-1}+u_s\mathbf{b}_k+u_f\mathbf{f}_k-'
                  r'u_f(\mathbf{S}_k\mathbf{1}+\mathbf{b}_k+\mathbf{f}_k)-(u_s-u_f)(\mathbf{S}_k\mathbf{c}^{k-1}+'
                  r'\mathbf{b}_k)=\mathbf{S}_k\mathbf{w}^{k-1}$: the boundary terms cancel. Since '
                  r'$\mathbf{w}^0=(u_R-u_s)\mathbf{e}$, $\mathbf{w}^k$ is $(u_R-u_s)$ times the relic label of '
                  '[[labels]]. Statement (b) is [[cons]] applied to the sample.'))
    add(('p', 'Part (a) is a negative result with practical weight. A sample that lies on the mixing line between '
              'fresh water and seawater, in chloride against bromide or against the stable isotopes of water, is no '
              'evidence of modern intrusion, because relic seawater of the same composition lies on the same line. Such '
              'markers separate marine from non-marine salt, not old seawater from new. Part (b) is the positive '
              'side: when the relic water differs from modern seawater in a conservative marker, for example because '
              'it was evaporated or diluted before it was trapped, that marker measures the relic part exactly, by an '
              'end-member calculation that holds in the transient variable-density model with any dispersion.'))
    add(('stmt', 'Corollary 2 (retarded marker: the sign rule).',
         r'Let the marker exchange linearly with the solid: $\mathbf{S}^{u}_k=\mathbf{R}\mathbf{S}_k$ with a diagonal '
         r'matrix $\mathbf{R}\ge\mathbf{I}$ of retardation factors, $\mathbf{T}^{u}_k=\mathbf{T}_k$, '
         r'$\mathbf{b}^{u}_k=\mathbf{b}_k$, and let the initial water carry the marker in its mixing proportion, '
         r'with the exchanger in equilibrium with it, $\mathbf{d}^0=\mathbf{0}$. Then'))
    add(('eq', 'sign', r'\mathbf{o}^{\top}\mathbf{d}^{n}=-\sum_{k=1}^{n}\boldsymbol{\mu}_k^{\top}(\mathbf{R}-\mathbf{I})\,'
                       r'\mathbf{S}_k\,(\mathbf{c}^{k}-\mathbf{c}^{k-1}),\qquad \boldsymbol{\mu}_k\ge\mathbf{0} .'))
    add(('stmt', '', r'(a) If chloride never fell in any cell, the marker shows a deficit in every cell, '
                     r'$\mathbf{d}^n\le\mathbf{0}$. (b) If chloride never rose in any cell, it shows an excess in every '
                     r'cell, $\mathbf{d}^n\ge\mathbf{0}$. (c) In general the deviation in a sample is minus a sum of the '
                     'chloride changes of the whole history with non-negative weights.'))
    add(('proof', r'In [[contrastadj]] only the storage term remains. The matrix '
                  r'$\mathbf{A}^{u}_k=\mathbf{R}\mathbf{S}_k+\mathbf{T}_k$ has the off-diagonal entries of '
                  r'$\mathbf{T}_k$ and positive row sums, so it is a non-singular M-matrix and '
                  r'$\boldsymbol{\mu}_k\ge\mathbf{0}$. For (a) and (b) take for $\mathbf{o}$ the unit vector of any '
                  'cell.'))
    add(('p', 'This is the chromatographic rule of cation exchange ' +
              cite('valocchi1981', 'appelo1994', 'stuyfzand2008') + ' in exact form for a linear isotherm: a sodium '
              'deficit where seawater displaces fresh water, a sodium excess where fresh water displaces salt water. '
              'The corollary adds two things to the rule. It predicts the result of a mixed history. A well that received '
              'a relic freshening for centuries and then modern seawater for decades shows the weighted balance of '
              'both, with computable weights, so a sodium excess does not exclude a large modern part (Section 4.3). '
              'It also shows that (a) and (b) are sufficient conditions, not necessary ones. Cation exchange is '
              'not linear. Theorem 4 (Section 3.8) shows that the rule holds for a non-linear isotherm of one '
              'exchanging pair, under a condition on the two waters that is stated there.'))
    add(('dest', 'S'))
    add(('h', '#. Further statements, with proofs <<further>>'))
    add(('p', 'This section gives, with their proofs, the statements that the article uses less. Corollaries 3 '
              'and 4 read the chlorine isotopes and a marker that is lost; Theorem 3 says '
              'how a relic forgets its shape, which fixes how much a later sample can differ; Proposition 2 gives '
              'the sharp set of values that one sample admits for another; Proposition 4 gives the order to which '
              'the theory of the frozen flow holds when the relic changes the flow; Proposition 5 states when the '
              'isotherm of Gaines and Thomas meets the hypotheses of Theorem 4; Theorem 5 and Corollary 6 extend '
              'the survival cap to flows that change in time and to relics of mixed age; and Theorem 7 states '
              'which measurements decide among given origins. Sections 4.3, 4.5 to 4.7, 4.9, 4.10 and 4.13 test '
              'them.'))
    add(('h2', '#.#. Two further markers: the chlorine isotopes and a loss'))
    add(('stmt', 'Corollary 3 (diffusion contrast: chlorine isotopes).',
         r'Let the marker be $^{37}\mathrm{Cl}$ scaled by the marine isotope ratio, with a molecular diffusion '
         r'coefficient lower than that of $^{35}\mathrm{Cl}$ by the relative amount $\varepsilon$. Let '
         r'$\mathbf{K}^{D}_k$ be the part of $\mathbf{T}_k$ that molecular diffusion contributes, including the '
         r'diffusive exchange with the sea, and $\mathbf{b}^{D}_k$ the corresponding part of $\mathbf{b}_k$. Then '
         r'$\mathbf{T}^{u}_k=\mathbf{T}_k-\varepsilon\mathbf{K}^{D}_k$, '
         r'$\mathbf{b}^{u}_k=\mathbf{b}_k-\varepsilon\mathbf{b}^{D}_k$, $\mathbf{S}^{u}_k=\mathbf{S}_k$, and for '
         r'$\mathbf{d}^0=\mathbf{0}$'))
    add(('eq', 'iso', r'\mathbf{o}^{\top}\mathbf{d}^{n}=\varepsilon\sum_{k=1}^{n}\boldsymbol{\mu}_k^{\top}'
                      r'\left(\mathbf{K}^{D}_k\mathbf{c}^{k}-\mathbf{b}^{D}_k\right),\qquad '
                      r'\delta^{37}\mathrm{Cl}=1000\,\frac{\mathbf{o}^{\top}\mathbf{d}^{n}}{\mathbf{o}^{\top}\mathbf{c}^{n}}'
                      r'\ \text{per mil} ,'))
    add(('stmt', '', r'with $\boldsymbol{\mu}_k\ge\mathbf{0}$. The vector '
                     r'$\mathbf{K}^{D}_k\mathbf{c}^{k}-\mathbf{b}^{D}_k$ is the net loss of chloride of each cell by '
                     r'molecular diffusion in step $k$.'))
    add(('proof', r'Insert the operators in [[contrastadj]]. The matrix '
                  r'$\mathbf{A}^{u}_k=\mathbf{A}_k-\varepsilon\mathbf{K}^{D}_k$ keeps non-positive off-diagonal '
                  r'entries, because the diffusive part of every entry is only reduced by the factor '
                  r'$1-\varepsilon$, and its row sums $\mathbf{s}/\Delta t_k+\mathbf{b}_k+\mathbf{f}_k-'
                  r'\varepsilon\mathbf{b}^{D}_k$ stay positive because $\mathbf{b}^{D}_k\le\mathbf{b}_k$.'))
    add(('p', 'Chloride that reached the sample by advection and mechanical dispersion alone keeps the isotope '
              r'ratio of its source, which for seawater is $\delta^{37}\mathrm{Cl}=0$ by definition of the scale ' +
              cite('kaufmann1984') + '. The heavy isotope is enriched in water whose chloride has been leaving by '
              'molecular diffusion and depleted in water whose chloride has been arriving by it. A relic held in '
              'permeable sediment and flushed by the flow therefore carries almost no isotope signal, while a relic '
              'released from clay by diffusion carries one (Proposition 3). The ratio of [[iso]] is that of the '
              'chloride above the fresh background. If the chloride of the fresh water has the marine ratio, the '
              r'value measured on the total chloride is smaller by the factor '
              r'$G/[G+\mathrm{Cl}_f/(\mathrm{Cl}_s-\mathrm{Cl}_f)]$, which is close to one unless the sample is '
              'nearly fresh. Two approximations are made: the '
              'transport of total chloride is taken as that of the light isotope, which is exact to first order in '
              r'$\varepsilon$, and mechanical dispersion is taken as non-fractionating, although diffusion between '
              'zones of different velocity below the grid scale can fractionate in either direction ' +
              cite('labolle2008') + '.'))
    add(('stmt', 'Corollary 4 (loss: a clock).',
         r'Let the marker be lost at the first-order rates $\omega_i\ge 0$ (radioactive decay, or a reaction such as '
         r'sulphate reduction), collected in $\boldsymbol{\Omega}=\mathrm{diag}(\boldsymbol{\omega})$: '
         r'$\mathbf{T}^{u}_k=\mathbf{T}_k+\boldsymbol{\Omega}\mathbf{S}$, $\mathbf{S}^{u}_k=\mathbf{S}_k$, '
         r'$\mathbf{b}^{u}_k=\mathbf{b}_k$, $\mathbf{d}^0=\mathbf{0}$. Then'))
    add(('eq', 'clock', r'\mathbf{o}^{\top}\mathbf{d}^{n}=-\sum_{k=1}^{n}\boldsymbol{\mu}_k^{\top}\boldsymbol{\Omega}\,'
                        r'\mathbf{S}\,\mathbf{c}^{k}\le 0 .'))
    add(('proof', r'Insert $\mathbf{T}^{u}_k-\mathbf{T}_k=\boldsymbol{\Omega}\mathbf{S}$ in [[contrastadj]]; adding a '
                  'non-negative diagonal to an M-matrix leaves an M-matrix.'))
    add(('p', 'The deficit is the weighted time that the sampled chloride has spent exposed to the loss. For a '
              'constituent that enters with the fresh water as well, the same identity holds with the conservative '
              r'mixture [[cons]] in the place of $\mathbf{c}^k$. Radiometric ages of saline groundwater ' +
              cite('post2013ages', 'yechieli2019') + ' are clocks of this kind; the corollary shows that they weigh '
              'the history with the same adjoint weights as the other markers.'))

    add(('dest', 'M'))
    # ------------------------------------------------------------------------------------------ 3.3 survival
    add(('h2', '3.3. How long a relic can supply a sample: the survival cap'))
    add(('p', r'Theorems 2 and 3 concern the time before a reference time $t_0$ at which the flow can be taken as '
              r'stationary, the natural flow before development. Let $\mathbf{M}=\mathbf{A}^{-1}\mathbf{S}_{\Delta}$ '
              r'be its step matrix for the step $\Delta t$, and let the relic be emplaced $m$ steps before $t_0$. '
              r'Between $t_0$ and the sample the flow may be transient. By Proposition 1 its effect is a non-negative '
              r'weight vector $\mathbf{v}\ne\mathbf{0}$ on the field at $t_0$ ($\mathbf{v}=\mathbf{g}$ of the pumping period, or '
              r'$\mathbf{v}=\mathbf{o}$ for a sample taken at $t_0$), so that $G_R=\mathbf{v}^{\top}\mathbf{M}^m'
              r'\mathbf{e}$. The relic field is unknown. What can be stated is an envelope, '
              r'$\mathbf{0}\le\mathbf{e}\le\bar{\mathbf{e}}$: for example $\bar{\mathbf{e}}=\mathbf{1}-'
              r'\mathbf{c}_{\infty}$, which admits any relic up to the strength of seawater on top of the natural '
              r'state, or the same on a zone only. Let $\mathcal{E}$ be this class. In this subsection and the next '
              r'two, the flows are those without the relic, in the ageing period and between $t_0$ and the sample, '
              r'so that $\mathbf{M}$ and $\mathbf{v}$ do not depend on $\mathbf{e}$.'))
    add(('stmt', 'Theorem 2 (survival cap).',
         r'Let $\mathbf{v}\ge\mathbf{0}$, $\mathbf{v}\ne\mathbf{0}$, '
         r'$\mathbf{g}_m=(\mathbf{M}^{\top})^m\mathbf{v}$ and '
         r'$\mathrm{cap}(m)=\mathbf{g}_m^{\top}\bar{\mathbf{e}}$. (a) No relic of the class that is $m$ steps old '
         r'supplies more than the cap, $\max_{\mathbf{e}\in\mathcal{E}}\mathbf{v}^{\top}\mathbf{M}^m\mathbf{e}='
         r'\mathrm{cap}(m)$, and for $m\ge 1$ only $\mathbf{e}=\bar{\mathbf{e}}$ supplies as much. (b) If '
         r'$\mathbf{M}\bar{\mathbf{e}}\le\bar{\mathbf{e}}$, the cap does not increase with age, '
         r'$\mathrm{cap}(m+1)\le\mathrm{cap}(m)$; the condition holds for '
         r'$\bar{\mathbf{e}}=\mathbf{1}-\mathbf{c}_{\infty}$ and for $\bar{\mathbf{e}}=\mathbf{1}$. (c) The '
         r'eigenvalue $\nu_1$ of smallest modulus of the pencil $(\mathbf{T},\mathbf{S})$ is positive and has '
         r'positive right and left vectors, $\mathbf{T}\boldsymbol{\xi}=\nu_1\mathbf{S}\boldsymbol{\xi}$ and '
         r'$\mathbf{T}^{\top}\tilde{\boldsymbol{\psi}}=\nu_1\mathbf{S}\tilde{\boldsymbol{\psi}}$. With '
         r'$\theta=1/(1+\nu_1\Delta t)$ and $\boldsymbol{\psi}=\mathbf{S}\tilde{\boldsymbol{\psi}}$, normalised by '
         r'$\boldsymbol{\psi}^{\top}\boldsymbol{\xi}=1$,'))
    add(('eq', 'perron', r'\mathbf{M}\boldsymbol{\xi}=\theta\,\boldsymbol{\xi},\qquad '
                         r'\boldsymbol{\psi}^{\top}\mathbf{M}=\theta\,\boldsymbol{\psi}^{\top},\qquad '
                         r'\boldsymbol{\psi}^{\top}\mathbf{M}^m\mathbf{e}=\theta^m\,\boldsymbol{\psi}^{\top}\mathbf{e}'
                         r'\ \ \text{for every}\ \mathbf{e},'))
    add(('stmt', '', r'and for $m\ge 1$, with $\gamma_{\max}$ and $\gamma_{\min}$ the largest and the smallest of the '
                     r'ratios $(\mathbf{M}^{\top}\mathbf{v})_i/\psi_i$,'))
    add(('eq', 'capbound', r'\gamma_{\min}\,\theta^{m-1}\,\boldsymbol{\psi}^{\top}\bar{\mathbf{e}}\ \le\ \mathrm{cap}(m)'
                           r'\ \le\ \gamma_{\max}\,\theta^{m-1}\,\boldsymbol{\psi}^{\top}\bar{\mathbf{e}},\qquad '
                           r'\mathrm{cap}(m)\,\theta^{-m}\to(\mathbf{v}^{\top}\boldsymbol{\xi})'
                           r'(\boldsymbol{\psi}^{\top}\bar{\mathbf{e}}) .'))
    add(('stmt', '', r'(d) A relic of the class that supplies the part $G_R>0$ to the sample is at most'))
    add(('eq', 'age', r'T^{*}(G_R)=\Delta t\,\max\{m:\ \mathrm{cap}(m)\ge G_R\}\ \le\ \Delta t\left[1+'
                      r'\frac{\ln\left(\gamma_{\max}\,\boldsymbol{\psi}^{\top}\bar{\mathbf{e}}/G_R\right)}'
                      r'{\ln(1/\theta)}\right]'))
    add(('stmt', '', r'old. The closed form on the right holds when $G_R\le\mathrm{cap}(1)$, that is, when the '
                     'relic can be at least one step old.'))
    add(('proof', r'(a) $\mathbf{v}^{\top}\mathbf{M}^m\mathbf{e}=\mathbf{g}_m^{\top}\mathbf{e}$ with '
                  r'$\mathbf{g}_m\ge\mathbf{0}$, so the maximum over the box is at its upper corner; for $m\ge 1$ and '
                  r'$\mathbf{v}\ne\mathbf{0}$ the vector $\mathbf{g}_m$ is positive because $\mathbf{M}$ is, and the '
                  r'maximiser is unique. (b) $\mathrm{cap}(m+1)=\mathbf{g}_m^{\top}\mathbf{M}\bar{\mathbf{e}}\le'
                  r'\mathbf{g}_m^{\top}\bar{\mathbf{e}}$; the two envelopes satisfy the condition by Lemma 1(d) and '
                  r'1(b). (c) By Lemma 1(a) the matrix $\mathbf{T}^{-1}\mathbf{S}$ is positive. Its Perron root '
                  r'$1/\nu_1$ is positive and exceeds the modulus of every other eigenvalue, with a positive '
                  r'eigenvector $\boldsymbol{\xi}$ ' + cite('berman1994') + r'. The matrix '
                  r'$\mathbf{T}^{-\top}\mathbf{S}$ is positive as well. It is the transpose of '
                  r'$\mathbf{S}\mathbf{T}^{-1}=\mathbf{S}(\mathbf{T}^{-1}\mathbf{S})\mathbf{S}^{-1}$, which is '
                  r'similar to $\mathbf{T}^{-1}\mathbf{S}$, so it has the same Perron root, with a positive '
                  r'eigenvector $\tilde{\boldsymbol{\psi}}$. From '
                  r'$\mathbf{A}\boldsymbol{\xi}=(\mathbf{S}_{\Delta}+\nu_1\mathbf{S})\boldsymbol{\xi}='
                  r'(1+\nu_1\Delta t)\mathbf{S}_{\Delta}\boldsymbol{\xi}$ follows '
                  r'$\mathbf{M}\boldsymbol{\xi}=\theta\boldsymbol{\xi}$. In the same way '
                  r'$\mathbf{A}^{\top}\tilde{\boldsymbol{\psi}}=(1+\nu_1\Delta t)\mathbf{S}_{\Delta}'
                  r'\tilde{\boldsymbol{\psi}}$, hence $\tilde{\boldsymbol{\psi}}^{\top}\mathbf{S}_{\Delta}'
                  r'\mathbf{A}^{-1}=\theta\tilde{\boldsymbol{\psi}}^{\top}$ and '
                  r'$\boldsymbol{\psi}^{\top}\mathbf{M}=\Delta t\,\tilde{\boldsymbol{\psi}}^{\top}\mathbf{S}_{\Delta}'
                  r'\mathbf{A}^{-1}\mathbf{S}_{\Delta}=\theta\boldsymbol{\psi}^{\top}$. For the bounds, '
                  r'$\gamma_{\min}\boldsymbol{\psi}\le\mathbf{M}^{\top}\mathbf{v}\le\gamma_{\max}\boldsymbol{\psi}$ '
                  r'entrywise; applying the non-negative matrix $(\mathbf{M}^{\top})^{m-1}$, for which '
                  r'$\boldsymbol{\psi}$ is an eigenvector, and then $\bar{\mathbf{e}}\ge\mathbf{0}$ gives '
                  r'[[capbound]]. The limit is the Perron-Frobenius theorem for the positive matrix $\mathbf{M}$: '
                  r'$\theta^{-m}\mathbf{M}^m\to\boldsymbol{\xi}\boldsymbol{\psi}^{\top}$. (d) By (a), '
                  r'$G_R\le\mathrm{cap}(m)$, and by (c) the set of such $m$ is finite, which gives the first form; '
                  r'for $m\ge 1$ the second follows from $G_R\le\mathrm{cap}(m)\le\gamma_{\max}\theta^{m-1}'
                  r'\boldsymbol{\psi}^{\top}\bar{\mathbf{e}}$, the upper bound of [[capbound]].'))
    add(('p', r'The vector $\boldsymbol{\psi}$ weighs salt by its chance of survival: salt at a cell with a large '
              r'$\psi_i$ is hard to flush. The relic mass weighted in this way decays exactly geometrically, at the '
              r'rate $\nu_1$ of the slowest flushing mode, whose shape is $\boldsymbol{\xi}$. The first form of '
              r'$T^{*}$ is the sharp one and costs one backward march. The closed form shows what controls it: the '
              'e-folding time of the slowest mode, multiplied by the logarithm of the ratio between what the envelope '
              'could supply and what the sample needs. Three cautions apply. The lower bound of [[capbound]] is of '
              r'little use, because $\gamma_{\min}$ is tiny when some cells hardly reach the sample. Transport '
              'operators are far from normal ' + cite('reddy1994') + ', so the asymptote of [[capbound]] is '
              'approached late and the closed form of [[age]] can overestimate the sharp bound considerably; we '
              'compute the caps directly. And the theorem holds for the flow without the relic: a relic of the '
              'strength of seawater is dense, changes the flow and can outlast the cap of the frozen flow. Sections '
              '3.7 and 4.4 quantify this, and the application also runs the coupled model from the envelope itself.'))

    # ------------------------------------------------------------------------------------------ 3.4 forgetting
    add(('dest', 'S'))
    add(('h2', '3.4. A relic forgets its shape'))
    add(('stmt', 'Theorem 3 (forgetting).',
         r'Let $\mathbf{v},\mathbf{v}^{\prime}\ge\mathbf{0}$, both different from zero, be the weights of two samples '
         r'(two times, or two wells), '
         r'$\mathbf{g}_m=(\mathbf{M}^{\top})^m\mathbf{v}$, $\mathbf{g}^{\prime}_m=(\mathbf{M}^{\top})^m'
         r'\mathbf{v}^{\prime}$ with $m\ge 1$, and for a relic $\mathbf{e}\ge\mathbf{0}$, $\mathbf{e}\ne\mathbf{0}$, '
         r'that is $m$ steps old let'))
    add(('eq', 'ratio', r'\chi_m(\mathbf{e})=\frac{\mathbf{v}^{\prime\top}\mathbf{M}^m\mathbf{e}}'
                        r'{\mathbf{v}^{\top}\mathbf{M}^m\mathbf{e}},\qquad '
                        r'\chi^{\min}_m=\min_i\frac{g^{\prime}_{m,i}}{g_{m,i}},\qquad '
                        r'\chi^{\max}_m=\max_i\frac{g^{\prime}_{m,i}}{g_{m,i}} .'))
    add(('stmt', '', r'(a) $\chi^{\min}_m\le\chi_m(\mathbf{e})\le\chi^{\max}_m$, and both ends are attained by relics '
                     r'confined to one cell. (b) The intervals are nested, $[\chi^{\min}_{m+1},\chi^{\max}_{m+1}]'
                     r'\subseteq[\chi^{\min}_m,\chi^{\max}_m]$, so the interval of $m$ holds for every relic that is at '
                     r'least $m$ steps old, whatever the distribution of its ages. (c) '
                     r'$\ln(\chi^{\max}_m/\chi^{\min}_m)$ is the projective distance $d_H(\mathbf{g}^{\prime}_m,'
                     r'\mathbf{g}_m)$ of Hilbert. Over every block of $q$ steps it contracts at least by the factor '
                     r'$\tanh(\Delta_q/4)$, where'))
    add(('eq', 'diam', r'\Delta_q=\max_{i,j,k,l}\,\ln\frac{(\mathbf{M}^q)_{ik}\,(\mathbf{M}^q)_{jl}}'
                       r'{(\mathbf{M}^q)_{jk}\,(\mathbf{M}^q)_{il}}'))
    add(('stmt', '', r'is the projective diameter of $\mathbf{M}^q$, and both ends converge to '
                     r'$\mathbf{v}^{\prime\top}\boldsymbol{\xi}/\mathbf{v}^{\top}\boldsymbol{\xi}$.'))
    add(('proof', r'(a) $\chi_m(\mathbf{e})=\sum_i w_i\,g^{\prime}_{m,i}/g_{m,i}$ with the weights '
                  r'$w_i=g_{m,i}e_i/\mathbf{g}_m^{\top}\mathbf{e}$, which are non-negative and sum to one: a weighted '
                  'mean lies between the smallest and the largest of its terms, and a relic in the extreme cell '
                  r'attains the end. (b) $\chi_{m+1}(\mathbf{e})=\chi_m(\mathbf{M}\mathbf{e})$ and '
                  r'$\mathbf{M}\mathbf{e}$ is again a non-negative field; a relic with parts of several ages, all at '
                  r'least $m$ steps, is a non-negative field $m$ steps before $t_0$ in the same way. (c) The first '
                  r'statement is the definition $d_H(\mathbf{x},\mathbf{y})=\ln[\max_i(x_i/y_i)/\min_i(x_i/y_i)]$. '
                  'The contraction is the theorem of Birkhoff for positive matrices ' +
                  cite('birkhoff1957', 'hopf1963', 'bushell1973', 'seneta2006') + r', applied to '
                  r'$\mathbf{g}_{m+q}=(\mathbf{M}^{\top})^q\mathbf{g}_m$; the diameter [[diam]] is the same for a '
                  'matrix and its transpose. The limit follows from '
                  r'$\theta^{-m}\mathbf{g}_m\to(\mathbf{v}^{\top}\boldsymbol{\xi})\boldsymbol{\psi}$.'))
    add(('p', 'A young relic can be anything. Near the wells it supplies both samples, far from them only the later '
              'one, and the ratio of the two is hardly constrained. An old relic has passed through many steps of a '
              r'positive operator, which drives every field towards the shape $\boldsymbol{\xi}$ of the slowest mode; '
              'two samples then see the same shape, and their ratio is known without knowledge of the field. Theorem '
              '3 gives the passage between the two regimes, and its interval is sharp at every age: it cannot be '
              r'narrowed without further information. Used as a prediction, with $\mathbf{v}$ the sample and '
              r'$\mathbf{v}^{\prime}$ a later sample of the same well, it states that the relic part of the later '
              r'sample is $G_R$ times a number in $[\chi^{\min}_m,\chi^{\max}_m]$. The contraction theory of positive '
              'operators ' + cite('kohlberg1982', 'lemmens2012') + ' guarantees the shrinking, but its general rate '
              'is not informative for transport operators, whose entries span many orders of magnitude (Section '
              '4.5); the intervals are computed directly by two backward marches.'))

    # ------------------------------------------------------------------------------------------ 3.5 identified sets
    add(('h2', '3.5. What a sample identifies: sharp sets'))
    add(('stmt', 'Proposition 2 (sharp identified set).',
         r'Let $\mathbf{a}>\mathbf{0}$ and $\mathbf{p}$ be weight vectors, $\bar{\mathbf{e}}\ge\mathbf{0}$ an '
         r'envelope, and let the relic part $G_R=\mathbf{a}^{\top}\mathbf{e}$ of a sample be known. (a) The values of '
         r'$\mathbf{p}^{\top}\mathbf{e}$ that the datum admits,'))
    add(('eq', 'knap', r'\left\{\mathbf{p}^{\top}\mathbf{e}:\ \mathbf{a}^{\top}\mathbf{e}=G_R,\ '
                       r'\mathbf{0}\le\mathbf{e}\le\bar{\mathbf{e}}\right\}=[V_{\min},V_{\max}],'))
    add(('stmt', '', r'form a closed interval, which is non-empty if and only if '
                     r'$0\le G_R\le\mathbf{a}^{\top}\bar{\mathbf{e}}$. (b) $V_{\max}$ is attained by a threshold field: '
                     r'$e_i=\bar{e}_i$ where $p_i/a_i>\eta$ and $e_i=0$ where $p_i/a_i<\eta$, for a threshold $\eta$ '
                     'fixed by the datum, the cells at the threshold being filled as far as the datum requires; '
                     r'$V_{\min}$ is attained by the field with the inequalities reversed. (c) $V_{\max}$ is a concave '
                     r'and $V_{\min}$ a convex piecewise linear function of $G_R$, with slope $\eta$. (d) With several '
                     'data of this kind the extremes are attained by fields in which at most as many cells as there '
                     'are data lie strictly between zero and the envelope.'))
    add(('proof', r'(a) The admissible fields form a compact convex set and $\mathbf{p}^{\top}\mathbf{e}$ is linear; '
                  r'the fields $t\bar{\mathbf{e}}$, $0\le t\le 1$, show for which $G_R$ the set is non-empty. (b) Let '
                  r'$\mathbf{e}^{*}$ be the threshold field and $\mathbf{e}$ any admissible field. Since both satisfy '
                  r'the datum, $\mathbf{p}^{\top}\mathbf{e}-\mathbf{p}^{\top}\mathbf{e}^{*}=\sum_i(p_i-\eta a_i)'
                  r'(e_i-e^{*}_i)\le 0$: where $p_i-\eta a_i>0$ the field $\mathbf{e}^{*}$ is at the envelope, where '
                  r'it is negative $\mathbf{e}^{*}$ is zero, and otherwise the term vanishes. (c) As $G_R$ grows the '
                  r'cells are filled in the order of decreasing $p_i/a_i$, and the slope is the ratio of the cell '
                  'being filled. (d) A linear function on a polytope attains its extremes at vertices, and a vertex '
                  'of a box cut by a number of equations has at most that number of coordinates off the faces of '
                  'the box.'))
    add(('p', r'With $\mathbf{a}=\mathbf{g}_m$ and $\mathbf{p}=\mathbf{g}^{\prime}_m$ the proposition sharpens Theorem '
              '3 by the datum and the envelope: a relic confined to one cell, which attains the ends in Theorem 3, '
              'may be unable to supply the observed part within the envelope, and is then excluded. The extreme '
              'fields are of bang-bang type. The relic that maximises the later sample fills to the envelope the '
              'cells whose water goes preferentially to the later sample. The structure is that of the continuous '
              'knapsack problem ' + cite('dantzig1957') + ' and of the most powerful tests of ' +
              cite_t('neyman1933') + r'. If the envelope satisfies $\mathbf{M}\bar{\mathbf{e}}\le\bar{\mathbf{e}}$, as in '
              r'Theorem 2(b), the intervals are nested in the age like those of Theorem 3. A field $\mathbf{e}$ that '
              r'is admissible at the age $m+1$ becomes after one step the field $\mathbf{M}\mathbf{e}\le'
              r'\mathbf{M}\bar{\mathbf{e}}\le\bar{\mathbf{e}}$, which is admissible at the age $m$ with the same datum '
              r'and the same value in the later sample. The interval of the age $m$ therefore holds for every relic '
              r'that lay within the envelope when it was emplaced, $m$ steps before $t_0$ or earlier.'))
    add(('p', r'The flow itself is uncertain. Let $\mathcal{Q}$ be the set of admissible flows, the parameter sets '
              r'that agree with the heads and the other data, and for $Q\in\mathcal{Q}$ let $m_S(Q)$ be the modern '
              r'part that the flow gives to the sample without a relic, and $\mathrm{cap}_Q$ its survival cap. A '
              r'relic that is at least $T_{\min}$ old can '
              r'make up the difference to the observed value $G^{*}$ only if '
              r'$0\le G^{*}-m_S(Q)\le\sup_{t\ge T_{\min}}\mathrm{cap}_Q(t)$. The relic shares that the sample admits '
              'are therefore'))
    add(('eq', 'setshare', r'\mathcal{R}(T_{\min})=\left\{1-\frac{m_S(Q)}{G^{*}}:\ Q\in\mathcal{Q},\ '
                           r'0\le G^{*}-m_S(Q)\le\sup_{t\ge T_{\min}}\mathrm{cap}_Q(t)\right\} .'))
    add(('p', 'This is a statement of partial identification ' + cite('manski2003', 'tamer2010') + ': the sample '
              'does not determine the relic share, but it determines a set, and the set shrinks as geological '
              r'information raises $T_{\min}$. Reporting the set, and not one member of it, is the honest answer to '
              'the question of the title when one chloride value is all there is. The set is built with the modern '
              'part of the flow without relic, which is the leading term in the sense of Proposition 4; Section 4.7 '
              'measures the difference.'))

    # ------------------------------------------------------------------------------------------ 3.6 low-permeability
    add(('dest', 'M'))
    add(('h2', '3.6. Relics in layers of low permeability'))
    add(('p', 'Theorem 2 concerns salt in the part of the aquifer that the flow reaches. A relic can also sit in '
              'clay and silt, which the flow does not reach, and leave by diffusion only. Exchange of this kind is '
              'known from contaminant plumes, where it is called back diffusion ' +
              cite('chapman2005', 'yang2015') + ', from solute transport in layered systems ' +
              cite('sudicky1981') + ', from the ages of water in aquifers bounded by aquitards ' +
              cite('bethke2002') + ' and from the pore-water profiles of clays ' +
              cite('hendry1999', 'mazurek2011', 'kuang2015') + '. The discrete theory covers the case, since the '
              'cells of such a layer are cells like the others (Section 4.8), but closed forms say more. Consider a '
              r'layer of thickness $h$, porosity $\varphi_c$ and pore diffusion coefficient $D_p$, with the effective '
              r'coefficient $D_e=\varphi_c D_p$, that at time 0 holds relic water of concentration $r_0(z)$, '
              r'$0\le r_0\le C_0$, and in which the relic label obeys '
              r'$\varphi_c\,\partial r/\partial t=D_e\,\partial^2 r/\partial z^2$ for $0<z<h$. Define'))
    add(('eq', 'jhalf', r'J_{1/2}(t)=\varphi_c C_0\sqrt{\frac{D_p}{\pi t}},\qquad '
                        r'N_{1/2}(t)=\int_0^t J_{1/2}\,dt^{\prime}=2\varphi_c C_0\sqrt{\frac{D_p t}{\pi}},\qquad '
                        r'\tau=\frac{h^2}{\pi^2 D_p} ,'))
    add(('p', 'the flux and the cumulative release of a half-space through its face, and the time constant of the '
              'layer.'))
    add(('stmt', 'Proposition 3 (diffusion-limited release).',
         r'(a) Fresh faces. If $r=0$ on both faces for $t>0$, the flux $J$ through each face satisfies '
         r'$J(t)\le J_{1/2}(t)$ for all $t>0$. For a uniform relic, $r_0=C_0$,'))
    add(('eq', 'series', r'J(t)=\frac{4D_eC_0}{h}\sum_{k=0}^{\infty}e^{-(2k+1)^2t/\tau}=J_{1/2}(t)\left[1+2'
                         r'\sum_{j=1}^{\infty}(-1)^j e^{-j^2h^2/(4D_pt)}\right] ,'))
    add(('stmt', '', r'so the release follows the half-space law while $t\ll\tau$ and decays as $e^{-t/\tau}$ '
                     'afterwards. (b) Any faces. If the faces carry any non-negative concentrations, varying in time '
                     'and different on the two faces, the net amount released through both faces up to time $t$ is at '
                     r'most the amount released with fresh faces, hence at most $\min\{2N_{1/2}(t),\ \varphi_c h C_0\}$. '
                     r'(c) Receiving layers. Let mobile layers with the total flow $Q_g$ per unit width, fed by fresh '
                     r'water and free of relic at time 0, exchange over the length $L$ with $n_f$ faces of such '
                     r'layers. Let the other face of each of these layers be closed, or be one of the $n_f$ faces, or '
                     r'carry relic concentrations of at most $C_0\,\mathrm{erf}(h/(2\sqrt{D_pt}))$. For any mixing '
                     r'inside the mobile layers and any history of the $n_f$ faces, the flux concentration '
                     r'$c_R$ of the relic at their outlet, which is the flux of the label through the outlet by '
                     r'advection and dispersion divided by $Q_g$, satisfies'))
    add(('eq', 'mass', r'\frac{1}{t}\int_0^t c_R\,dt^{\prime}\ \le\ \frac{n_f\,L\,N_{1/2}(t)}{Q_g\,t}='
                       r'\frac{2\,n_f\,J_{1/2}(t)\,L}{Q_g} .'))
    add(('stmt', '', r'For plug flow in one layer of thickness $B$ and porosity $\varphi_g$, with the transit time '
                     r'$t_L=L\varphi_gB/Q_g$, fresh faces and $N(t)=\int_0^tJ\,dt^{\prime}$,'))
    add(('eq', 'plug', r'c_R(t)=\frac{n_f\left[N(t)-N\left((t-t_L)^{+}\right)\right]}{\varphi_g B}\ \le\ '
                       r'\kappa(t)\,\frac{n_f\,J_{1/2}(t)\,L}{Q_g},\qquad '
                       r'\kappa(t)=\frac{2}{1+\sqrt{1-t_L/t}}\quad(t\ge t_L) ,'))
    add(('stmt', '', r'and, for a uniform relic and $t_L\ll\min\{t,\tau\}$, '
                     r'$c_R(t)=[n_fJ(t)L/Q_g]\,[1+O(t_L/\min\{t,\tau\})]$. (d) Markers '
                     r'of the release, for fresh faces and a '
                     r'uniform relic of marine composition. A marker with the retardation factor $R_u$ and the pore '
                     r'diffusion coefficient $D_u$ in the layer leaves it in the ratio $\sqrt{R_uD_u/D_p}$ to '
                     r'chloride, while $t$ is small against both time constants, $\tau$ and $R_uh^2/(\pi^2D_u)$. '
                     r'The chloride released at time $t$ has'))
    add(('eq', 'delta', r'\delta^{37}\mathrm{Cl}(t)=1000\left[(1-\varepsilon)\,'
                        r'\frac{\sum_{k\ge 0}e^{-(2k+1)^2(1-\varepsilon)t/\tau}}{\sum_{k\ge 0}e^{-(2k+1)^2t/\tau}}-1\right]'
                        r'\ \text{per mil},'))
    add(('stmt', '', r'which equals $1000(\sqrt{1-\varepsilon}-1)\approx-500\,\varepsilon$ while $t\ll\tau$, passes '
                     r'through zero near $t=\tau$ and approaches $1000[(1-\varepsilon)e^{\varepsilon t/\tau}-1]$ for '
                     r'$t\gg\tau$, which is $1000\,\varepsilon\,(t/\tau-1)$ while $\varepsilon t/\tau\ll 1$. '
                     r'The chloride that remains in the layer becomes heavy. For $t\gtrsim\tau$ its isotope ratio, '
                     r'the same at every depth, and its largest concentration $C_{\max}$ are tied by'))
    add(('eq', 'residual', r'\delta^{37}\mathrm{Cl}_{\mathrm{res}}=1000\left[\left(\frac{4\,C_0}{\pi\,C_{\max}}'
                           r'\right)^{\varepsilon}-1\right]\ \text{per mil},\qquad '
                           r'C_{\max}=\frac{4}{\pi}\,C_0\,e^{-t/\tau} ,'))
    add(('stmt', '', 'a relation between two measurable quantities that contains neither the thickness of the '
                     'layer, nor its diffusion coefficient, nor the time.'))
    add(('proof', r'(a) The function $w(z,t)=C_0\,\mathrm{erf}(z/(2\sqrt{D_pt}))$ solves the same equation on $z>0$ '
                  r'with $w=0$ at $z=0$ and $w=C_0$ at $t=0$. On the layer, $r\le w$ initially and on both faces, so '
                  r'$r\le w$ inside by the maximum principle ' + cite('protter1984') + r'; both vanish at $z=0$, '
                  r'hence $\partial r/\partial z\le\partial w/\partial z=C_0/\sqrt{\pi D_pt}$ there, and '
                  r'$J=D_e\,\partial r/\partial z\le J_{1/2}$. The two series are the classical solution of the slab '
                  'and its form by images ' + cite('carslaw1959', 'crank1975') + r'. (b) The difference between the '
                  'solution with the given faces and the solution with fresh faces has zero initial values and '
                  'non-negative boundary values, so it is non-negative: the layer with salty faces retains more, and '
                  'by the balance of mass it has released less. The fresh-face release is bounded by (a) for each '
                  r'face and by the content of the layer. (c) The mobile layers start without relic and receive '
                  r'none from upstream, so what has left through the outlet is at most what has entered through the '
                  r'$n_f$ faces. It suffices that the net release up to time $t$ is at most $N_{1/2}(t)$ per unit '
                  r'area of a face, or $2N_{1/2}(t)$ for the two faces of one layer. For a layer with both faces '
                  r'among the $n_f$ the latter is (b). A layer with a closed far face is half of a layer of twice '
                  r'the thickness with equal faces. For a far face with relic concentrations of at most $w(h,t)$, '
                  r'write $r=r_1+r_2$. The part $r_1$ has the initial values of $r$, a fresh near face and the given '
                  r'far face, so that $r_1\le w$ as in (a) and its flux through the near face is at most $J_{1/2}$. '
                  r'The part $r_2\ge 0$ has zero initial values, the given near face and a fresh far face. Its salt '
                  'can only have entered through the near face, so its net release through that face is not '
                  r'positive. Hence $Q_g\int_0^tc_R\,dt^{\prime}\le n_fLN_{1/2}(t)$. In plug flow '
                  r'the water that leaves at time $t$ entered at $t-t_L$, or was there from the start, and collected '
                  r'the release $n_fJ\,dt^{\prime}/(\varphi_gB)$ of the faces along its way; the inequality follows '
                  r'from $J\le J_{1/2}$ and $\sqrt{t}-\sqrt{t-t_L}=t_L/(\sqrt{t}+\sqrt{t-t_L})$, and the last '
                  r'statement from the mean of $J$ over the transit time, since $-J^{\prime}/J$ is of the order of '
                  r'$1/\min\{t,\tau\}$. (d) In the layer '
                  r'the retarded marker obeys $R_u\varphi_c\,\partial u/\partial t=\varphi_cD_u\,\partial^2u/'
                  r'\partial z^2$, whose half-space flux is $\varphi_cC_0\sqrt{R_uD_u/(\pi t)}$. The heavy isotope '
                  r'obeys [[series]] with $D_p(1-\varepsilon)$ in the place of $D_p$; the ratio of the two series is '
                  r'[[delta]], with the limits $\sqrt{1-\varepsilon}$ for the half-space and '
                  r'$(1-\varepsilon)e^{\varepsilon t/\tau}$ for the first term. Inside the layer the first term of '
                  r'the classical series is $(4C_0/\pi)\,e^{-t/\tau}\sin(\pi z/h)$, and the next one is smaller by the '
                  r'factor $e^{-8t/\tau}/3$ at the centre. The heavy isotope has the same profile with '
                  r'$(1-\varepsilon)t$ in the place of $t$, so the ratio of the two is $e^{\varepsilon t/\tau}$ at '
                  r'every depth, and $e^{t/\tau}=4C_0/(\pi C_{\max})$ gives [[residual]].'))
    add(('p', 'The proposition turns an observed concentration into requirements. If the relic part '
              r'$G_R$ of a sample is to come from such layers at the time $T$ after they were last filled with salt '
              r'water, then by [[plug]] the sampled layer carries, in plug flow, at most the flow '
              r'$\kappa(T)\,Q_{\max}(T)$, where'))
    add(('eq', 'qmax', r'Q_{\max}(T)=\frac{n_f\,L\,\varphi_c\,C_0}{G_R}\sqrt{\frac{D_p}{\pi T}},\qquad '
                       r'T_{\max}=\frac{(\varphi_cC_0)^2\,D_p\,(n_fL)^2}{\pi\,G_R^{2}\,Q_g^2} ,'))
    add(('p', r'and $T_{\max}$ is the age at which $Q_{\max}$ has fallen to the flow $Q_g$ of a given layer. The '
              r'factor $\kappa$ lies between 1 and 2. It is close to 1 when the transit time is short against the '
              r'age, $\kappa\approx 1+t_L/(4T)$, and $\kappa=1$ is the quasi-steady form. For any mixing, the mass '
              r'balance [[mass]] gives $Q_g\le 2\,Q_{\max}(T)$ when $G_R$ is read as the mean concentration since '
              'the layers were filled and the receiving layers held no relic at that time; relic in their own '
              'water adds its store to the balance, as in Corollary 5. A flow-weighted sample of the outlet is '
              'the flux concentration when dispersion across the outlet is small against advection. '
              r'The layers must also be thick enough not to be exhausted, $T\lesssim\tau$. A given concentration is '
              'thus compatible with a diffusion-limited supply only in layers that carry little water, and '
              '[[qmax]] states how little. The isotope statement of (d) is one-sided and independent of the '
              'geometry: early release is light by an amount fixed by the ratio of the diffusion coefficients, '
              'whereas chloride brought by the flow has the ratio of its source (Corollary 3). Laboratory and field '
              'values of that ratio are available ' + cite('desaulniers1986', 'eggenkamp1994', 'groen2000',
                                                            'eggenkamp2009') +
              r'. Finally, the supply can be measured without any assumption on age: $J=D_e\,\partial r/\partial z$ '
              'at the face, from the pore-water profile of a core through the contact.'))
    add(('stmt', 'Corollary 5 (between two sections).',
         r'Let two sections of the receiving layers, $a$ upstream and $b$ downstream, be the distance $\Delta x$ '
         r'apart, with the flow $Q_g$ through both, and let the stretch between them exchange with $n_f$ faces as '
         r'in Proposition 3(c). Let $c_a$ and $c_b$ be the flux concentrations of the relic at the two sections. '
         r'Let $t_1\ge 0$ be a time at which the layers of low permeability hold relic concentrations of at most '
         r'$C_0$, and let $\bar{c}_1$ be the mean relic concentration of the water of the stretch at that time. '
         r'Whatever the relic concentration of the water that enters the stretch, and whatever the mixing inside '
         r'it, for $T=t-t_1>0$'))
    add(('eq', 'between', r'\frac{1}{T}\int_{t_1}^{t}(c_b-c_a)\,dt^{\prime}\ \le\ \frac{2\,n_f\,J_{1/2}(T)\,'
                          r'\Delta x}{Q_g}+\bar{c}_1\,\frac{t_{ab}}{T},\qquad '
                          r't_{ab}=\frac{\varphi_g B\,\Delta x}{Q_g} ,'))
    add(('stmt', '', r'where $t_{ab}$ is the time in which the flow replaces the water of the stretch. If the '
                     r'difference $c_b-c_a$ has not increased since $t_1$, its present value obeys the same '
                     'bound.'))
    add(('proof', r'The balance of the relic label over the stretch and over the interval $[t_1,t]$ reads '
                  r'$Q_g\int_{t_1}^{t}(c_b-c_a)\,dt^{\prime}=$ net release of the faces, plus the relic in the '
                  r'water of the stretch at $t_1$, minus the relic in it at $t$. The proof of Proposition 3(c) '
                  r'does not depend on the time at which the clock is started: it uses the initial bound $C_0$, '
                  r'which holds at $t_1$, and a condition on the far faces, which the later start weakens because '
                  r'$\mathrm{erf}(h/(2\sqrt{D_pT}))\ge\mathrm{erf}(h/(2\sqrt{D_pt}))$. The first term is therefore '
                  r'at most $n_f\,\Delta x\,N_{1/2}(T)$. The second is $\varphi_gB\,\Delta x\,\bar{c}_1$, and the '
                  r'third is not negative. Division by $Q_gT$ and $N_{1/2}(T)=2TJ_{1/2}(T)$ give [[between]]. A '
                  'function that has not increased is at most its mean.'))
    add(('p', r'The corollary reads a gradient where Proposition 3 reads a concentration. It needs two wells on '
              'one flow line and no knowledge of the contact upstream of them, and it allows relic in the water '
              'that enters. What it asks for instead is the store of the stretch at the start of the count, and '
              'this term cannot be dropped. In plug flow the water that leaves the stretch entered it one '
              r'transit time earlier, so that $c_b(t)-c_a(t)$ is the release collected on the way plus the fall '
              r'of the upstream concentration during that time, $c_a(t-t_{ab})-c_a(t)$: a declining inflow alone '
              'produces a rise between two sections, without any release. The stored term bounds that second '
              r'part for any mixing. Let the rise not have increased during the last $T$ years. A rise '
              r'$\Delta c$ of the relic concentration over the distance $\Delta x$ then requires'))
    add(('eq', 'gradient', r'Q_g\ \le\ \frac{\Delta x}{\Delta c}\left[2\,n_f\,\varphi_c\,C_0\sqrt{\frac{D_p}'
                           r'{\pi T}}+\frac{\bar{c}_1\,\varphi_g B}{T}\right] .'))
    add(('p', r'The first term is the release of the faces and the second the store of the stretch $T$ years '
              r'ago. Their ratio is $\bar{c}_1\varphi_gB/[2n_f\varphi_cC_0\sqrt{D_pT/\pi}]$, the relic that the '
              'water of the stretch held over the relic that the faces can have released since; the store is '
              'the smaller term in old systems with thin receiving layers and the larger one in young systems '
              r'with thick ones. Where the store is unknown, $\bar{c}_1\le C_0$ whenever $C_0$ bounds the relic '
              'everywhere at the emplacement, by the maximum principle. For a given flow, [[gradient]] is a '
              r'quadratic inequality in $1/\sqrt{T}$ and bounds the time over which the rise can have '
              r'persisted: with $a=2n_f\varphi_cC_0\sqrt{D_p/\pi}$, $b=\bar{c}_1\varphi_gB$ and '
              r'$q=Q_g\,\Delta c/\Delta x$, $\sqrt{T}\le[a+\sqrt{a^2+4bq}]/(2q)$, which is '
              r'$T\le(4D_p/\pi)\,[n_f\varphi_cC_0\,\Delta x/(Q_g\,\Delta c)]^{2}$ for an empty store. A steep '
              'rise of chloride along the flow is therefore compatible with a diffusive supply only if the '
              'layer carries little water, or the release is young, or the stretch itself was salty not long '
              'ago. A chloride record of the upstream well over one transit time measures the last of the '
              'three.'))

    # ------------------------------------------------------------------------------------------ 3.7 variable density
    add(('dest', 'S'))
    add(('h2', '3.7. Variable density: the order of the frozen-flow theory'))
    add(('stmt', 'Proposition 4 (order of validity).',
         r'Let the relic be $\mathbf{e}=a\,\bar{\mathbf{e}}_0$ with the strength $a\ge 0$ on top of a fixed modern '
         r'field, $\mathbf{c}^0(a)=\mathbf{m}^0+a\,\bar{\mathbf{e}}_0$, and let the operators $\mathbf{A}_k(a)$ and '
         r'$\mathbf{b}_k(a)$ of the realised history be Lipschitz continuous in $a$ on an interval $[0,a_0]$. Then'))
    add(('eq', 'order', r'G_R(a)=a\,\mathbf{g}^{\circ\top}\bar{\mathbf{e}}_0+O(a^2),\qquad G_M(a)=G_M(0)+O(a) ,'))
    add(('stmt', '', r'where $\mathbf{g}^{\circ}$ are the weights of Proposition 1 for the history without relic. The '
                     'constants of the remainders depend on the history and can grow with the number of steps. The '
                     r'labels themselves are exact for every $a$.'))
    add(('proof', r'By Proposition 1, $G_R(a)=a\,\mathbf{g}(a)^{\top}\bar{\mathbf{e}}_0$ with the weights '
                  r'$\mathbf{g}(a)^{\top}=\mathbf{o}^{\top}\mathbf{M}_n(a)\cdots\mathbf{M}_1(a)$ of the flow realised '
                  r'with the relic. The row sums of $\mathbf{A}_k(a)$ are at least $\mathbf{s}/\Delta t_k$, so the '
                  r'non-negative inverses are bounded uniformly, '
                  r'$\|\mathbf{A}_k(a)^{-1}\|_{\infty}\le\Delta t_k/\min_i s_i$, and '
                  r'$\mathbf{A}_k(a)^{-1}-\mathbf{A}_k(0)^{-1}=\mathbf{A}_k(a)^{-1}[\mathbf{A}_k(0)-\mathbf{A}_k(a)]'
                  r'\mathbf{A}_k(0)^{-1}=O(a)$. The product of the $n$ step matrices, each with row sums of at most '
                  r'one, then gives $\mathbf{g}(a)=\mathbf{g}^{\circ}+O(a)$. The modern part is '
                  r'$\mathbf{g}(a)^{\top}\mathbf{m}^0+\sum_k\boldsymbol{\lambda}_k(a)^{\top}\mathbf{b}_k(a)$, a '
                  r'Lipschitz function of the same operators without the factor $a$.'))
    add(('p', 'The hypothesis concerns the realised history. In the model of Section 2.1 the fluxes are affine in '
              'the state, and the operators are Lipschitz continuous in the fluxes as long as no sea face changes '
              'between inflow and outflow, where the dispersive exchange with the sea is switched. The hypothesis '
              'then holds if the solved states depend Lipschitz continuously on the strength, which we do not '
              'prove. '
              'The first statement says that the theory of the frozen flow (Theorems 2 and 3, Proposition 2) gives '
              'the leading term of the relic part: for weak relics the caps and intervals computed with the flow '
              'without relic are those of the coupled model, with a relative error that vanishes with the strength. '
              'The second says that the modern part changes by an amount of the same order as the relic part itself, '
              'because the relic changes the flow that draws the modern seawater in. The difference between a run '
              r'with the relic and a run without it, $G(a)-G(0)=G_R(a)+[G_M(a)-G_M(0)]$, is therefore not the relic '
              r'part. Where the modern part has a derivative at $a=0$, the ratio of this difference to the relic '
              r'part tends to $1+G_M^{\prime}(0)/(\mathbf{g}^{\circ\top}\bar{\mathbf{e}}_0)$ as the relic weakens, '
              'which differs from one unless the modern part does not respond to the relic to first order. Both '
              'statements are tested numerically in Sections 4.4 and 4.7.'))

    add(('dest', 'M'))
    return B
