"""RELIC-GO article, part A: front matter, introduction, setting (Sections 1 and 2). The sentences on the field
site come from the field module (s['field']) when it is present."""
from relic_common import cite, cite_t, cite_in, f, pc, sci

TITLE = ('Relic or modern seawater? Operator bounds and marker identities for the origin of chloride in coastal '
         'aquifers')
HIGHLIGHTS = ('Labels split relic and modern seawater exactly in variable-density models',
              'One operator identity governs every marker; conservative marine ratios are blind',
              'For a given flow, a survival cap bounds the age of any relic in a sample',
              'Sharp intervals bound the relic part of a later sample for every relic field')
KEYWORDS = 'Keywords: seawater intrusion; relic seawater; adjoint method; chlorine isotopes; partial identification'
OUTLINE = ('The theory is verified on a synthetic section with a MATLAB implementation. Section 2 sets up the '
           'operators. Section 3 contains the statements and their proofs, and Section 4 is the synthetic '
           'verification. The application to a field site, the discussion and the conclusions are not part of this '
           'build: they need the field module and the field results, which are not in the repository.')


def part(R, s):
    B = []
    add = B.append
    FT = s.get('field')                      # field module, or None
    add(('title', TITLE + (FT.TITLE_TAIL if FT else '')))
    add(('authors', 'Dulian Zeqiraj'))
    add(('affil', 'Department of Energy Resources, Faculty of Geology and Mining, Polytechnic University of Tirana, '
                  'Tirana, Albania'))
    add(('authors', 'E-mail: ==author e-mail to be inserted=='))

    add(('h', 'Highlights'))
    for t in HIGHLIGHTS + ((FT.HIGHLIGHT,) if FT else ()):
        add(('b', t))

    add(('h', 'Abstract'))
    add(('p', s['abstract']))
    add(('kw', KEYWORDS + (FT.KEYWORD if FT else '')))

    # ------------------------------------------------------------------------------------------- 1 Introduction
    add(('h', '1. Introduction'))
    add(('p', 'Chloride in the wells of a coastal aquifer has two possible marine origins. It can be modern seawater, '
              'which belongs to the present circulation: the wedge that the sea maintains under the present heads and '
              'the seawater that pumping draws inland ' + cite('werner2013', 'custodio2010') + '. It can also be relic '
              'seawater, which entered the sediments under an earlier hydrological regime, typically a marine '
              'transgression, and has not been flushed since ' + cite('kooi2000', 'postkooi2003', 'delsman2014') + '. '
              'Relic salt is common. Seawater trapped during the Holocene is still found in sediments of low '
              'permeability in deltas ' + cite('larsen2017', 'han2020') + ', and a recent study of the coast of China '
              'attributes about two thirds of the salinized areas to palaeo-salt water and one third to modern seawater '
              'intrusion ' + cite('zheng2026') + '. The two origins call for opposite decisions. Modern seawater '
              'responds to pumping and to recharge, so a well field can be protected by managing heads. Relic salt does '
              'not respond to heads in that way; it is a finite stock that the flow removes at its own pace, and '
              'restricting abstraction because of it protects nothing.'))
    add(('p', 'The origin is usually read from markers. Ratios of conservative ions such as chloride to bromide separate '
              'marine salt from evaporites and wastewater ' + cite('davis1998', 'alcala2008') + '. Cation exchange leaves '
              'a sodium deficit where salt water displaces fresh water and a sodium excess where fresh water displaces '
              'salt water ' + cite('valocchi1981', 'appelo1994', 'stuyfzand2008', 'russak2010') + '. Radiocarbon, tritium '
              'and radioactive noble gases date the saline water ' +
              cite('yechieli2001', 'sivan2005', 'post2013ages', 'yechieli2019') + ', the stable isotopes of chlorine '
              'record transport by diffusion ' + cite('desaulniers1986', 'eggenkamp1994', 'groen2000', 'beekman2011') +
              ', and other isotope systems add further constraints ' + cite('jones1999', 'vengosh2014') + '. The second '
              'route is a model of the palaeo-hydrogeology, which marches the variable-density equations through the '
              'Holocene and compares the result with the present salinity ' +
              cite('delsman2014', 'vanengelen2019', 'meyer2019') + '. Both routes have a gap. The markers are '
              'interpreted with rules whose range of validity is not stated: a sodium excess is taken as freshening '
              'and a mixing line as seawater, without a statement of what a history must look like for the rule to '
              'hold. A palaeo-model reconstructs one history, and it inherits the uncertainty of the initial salt '
              'field, which is the unknown of the question.'))
    add(('p', 'The mathematical pieces for a sharper treatment exist in neighbouring fields. Adjoint transport gives the '
              'backward location and travel-time probabilities of a sampled solute ' + cite('neupauer1999') + ' and the '
              'equations of groundwater age and residence time ' + cite('goode1996', 'varni1998', 'cornaton2006') + '. '
              'Boundary propagators split a water mass by the place and time of its last contact with a boundary ' +
              cite('holzer2000', 'haine2002') + '. Compartmental theory and the eigenvalues of the transport operator '
              'give time scales of removal ' + cite('eriksson1971', 'bolin1973', 'jacquez1993', 'prather1994') + ', and '
              'time scales of intrusion and retreat have been computed for coastal sections ' + cite('luwerner2013') +
              '. Diffusion out of layers of low permeability is known from contaminant plumes and from groundwater '
              'dating ' + cite('sudicky1981', 'bethke2002', 'chapman2005', 'yang2015') + ', and solutes have been '
              'followed by origin in transport models ' + cite('milnes2006') + '. Mixing calculations with uncertain '
              'end-members are known to be non-unique ' + cite('christophersen1992', 'carrera2004') + ', and the theory '
              'of partial identification shows how to report what the data do determine ' +
              cite('horowitz1995', 'manski2003', 'tamer2010') + '. We have found no work that assembles these pieces '
              'into bounds for the question of relic against modern seawater: no bound on how long a relic can keep '
              'supplying a well, no exact statement of when a retarded cation shows a deficit or an excess, no sharp '
              'set of the relic shares that a sample admits, and no bound that ties the release of a low-permeability '
              'layer to the flow of the layer that receives it. Our search was limited to indexed abstracts, so this '
              'is a statement about what we found.'))
    add(('p', '**The innovation of this paper is a theory of bounds and identities for the origin of chloride, called '
              'RELIC-GO.** The letters GO stand for goal-oriented: every statement concerns a sample, that is, a '
              'linear functional of the state. The theory does not reconstruct one history. It derives what every '
              'admissible history must satisfy, '
              'in the discrete variable-density transport model itself, so that each statement can be checked to '
              'round-off. There are six results. (i) Labels carried by the realised flow split the chloride of any '
              'sample exactly into a relic part and a modern part, and adjoint weights give both parts as functionals '
              'of the initial relic field (Proposition 1). (ii) One operator-contrast identity gives the deviation of '
              'any marker from chloride as a weighted sum over the history of the differences between the operators of '
              'the marker and those of chloride (Theorem 1). Four corollaries follow: conservative markers with equal '
              'signatures are blind to the origin for every flow; a retarded cation shows a deficit where chloride has '
              'risen and an excess where it has fallen, with explicit non-negative weights; the heavy chlorine isotope '
              'deviates only where chloride moves by molecular diffusion; a decaying marker is a clock. (iii) Along a '
              'given flow, a survival cap bounds the relic part that any relic of a given age can still supply to a '
              'sample, and therefore the age of a relic that supplies a given part (Theorem 2). (iv) A relic forgets '
              'its shape: the ratio of what two samples receive from it lies in a sharp interval that shrinks with '
              'age, so the relic part of a later sample is bounded from both sides without knowledge of the relic '
              'field (Theorem 3). (v) The set of values that the '
              'data admit for any linear quantity of the relic is an interval whose ends are attained by threshold '
              'fields (Proposition 2). (vi) The release of a layer of low permeability is bounded by a half-space flux, '
              'which turns an observed relic concentration into an upper limit on the flow of the layer that receives '
              'it and into an isotope signature (Proposition 3). A further statement gives the order to which the '
              'theory of frozen flows holds in the coupled model (Proposition 4).'))
    add(('p', FT.outline() if FT else OUTLINE))

    # ------------------------------------------------------------------------------------------- 2 Setting
    add(('h', '2. Setting'))
    add(('h2', '2.1. Transport along the realised flow'))
    add(('p', 'The aquifer is divided into $N$ cells with pore volumes $s_i>0$, collected in the diagonal matrix '
              r'$\mathbf{S}=\mathrm{diag}(\mathbf{s})$. Chloride is expressed as the seawater fraction '
              r'$c=(\mathrm{Cl}-\mathrm{Cl}_f)/(\mathrm{Cl}_s-\mathrm{Cl}_f)$, where $\mathrm{Cl}_f$ and '
              r'$\mathrm{Cl}_s$ are the chloride concentrations of the fresh inflow and of seawater. Flow and transport '
              'are coupled through the density ' + cite('voss1987') + '. The flow model conserves volume: the '
              'density acts through the buoyancy term only (the Oberbeck–Boussinesq approximation). The water '
              'balances below are therefore balances of volume, and one storage matrix serves all constituents. '
              'In the code used here the storage of water is neglected: at every step the equivalent freshwater '
              'head solves a linear Darcy balance whose right-hand side contains the buoyancy of the salt and the '
              'pumping, so that the fluxes of a step are an affine function of its state and of its pumping rate. '
              r'The model advances the vector $\mathbf{c}^k$ '
              r'of the cell values over the steps $k=1,\dots,n$ of lengths $\Delta t_k$ by the implicit Euler method, '
              'with upwind advection and a two-point approximation of the dispersive flux ' + cite('eymard2000') +
              '. Once a step has been solved, its fluxes are known. Along this realised flow the step is a linear '
              'relation for whatever the water carries,'))
    add(('eq', 'step', r'\mathbf{A}_k\,\mathbf{c}^{k}=\mathbf{S}_k\,\mathbf{c}^{k-1}+\mathbf{b}_k,\qquad '
                       r'\mathbf{A}_k=\mathbf{S}_k+\mathbf{T}_k,\qquad \mathbf{S}_k=\mathbf{S}/\Delta t_k .'))
    add(('p', r'Here $\mathbf{T}_k$ is the transport matrix of the step (advection by the realised fluxes, dispersion, '
              r'outflow through the sea face and to the wells) and $\mathbf{b}_k\ge 0$ is the seawater that enters '
              'through the sea boundary per unit time, by advection and by the dispersive exchange with the sea. '
              r'Equation [[step]] is exact for the coupled model: the non-linearity sits in the dependence of '
              r'$\mathbf{T}_k$ and $\mathbf{b}_k$ on the states, not in the relation itself. We use four structural '
              'properties, which an upwind two-point scheme with molecular diffusion has by construction. Section '
              '4.1 confirms the first three numerically, and with them the positivity of the step matrix, which '
              'rests on the fourth.'))
    add(('b', r'(A1) Sign. The off-diagonal entries of $\mathbf{T}_k$ are non-positive.'))
    add(('b', r'(A2) Water balance of the rows. $\mathbf{T}_k\mathbf{1}=\mathbf{b}_k+\mathbf{f}_k$, where '
              r'$\mathbf{f}_k\ge 0$ is the fresh water that enters through the boundary per unit time and $\mathbf{1}$ '
              'is the vector of ones.'))
    add(('b', r'(A3) Water balance of the columns. $\mathbf{1}^{\top}\mathbf{T}_k=\boldsymbol{\ell}_k^{\top}\ge 0$, '
              r'where $\boldsymbol{\ell}_k$ collects the water that leaves each cell through the sea face and the '
              'wells, and the dispersive conductance to the sea.'))
    add(('b', r'(A4) Connection. $\mathbf{T}_k$ is irreducible, because molecular diffusion links every pair of '
              r'neighbouring cells, and $\mathbf{b}_k+\mathbf{f}_k\ne\mathbf{0}$.'))
    add(('stmt', 'Lemma 1 (structure).',
         r'Under (A1) to (A4), for every step: (a) $\mathbf{A}_k$ and $\mathbf{T}_k$ are non-singular M-matrices with '
         r'entrywise positive inverses. (b) The step matrix $\mathbf{M}_k=\mathbf{A}_k^{-1}\mathbf{S}_k$ is positive, '
         r'$\mathbf{M}_k\mathbf{1}=\mathbf{1}-\mathbf{A}_k^{-1}(\mathbf{b}_k+\mathbf{f}_k)\le\mathbf{1}$ and '
         r'$\mathbf{s}^{\top}\mathbf{M}_k=\mathbf{s}^{\top}-\Delta t_k\,\boldsymbol{\ell}_k^{\top}\mathbf{M}_k\le'
         r'\mathbf{s}^{\top}$. (c) If $\mathbf{0}\le\mathbf{c}^{k-1}\le\mathbf{1}$ then '
         r'$\mathbf{0}\le\mathbf{c}^{k}\le\mathbf{1}$. (d) For a stationary flow with operators '
         r'$\mathbf{T},\mathbf{b},\mathbf{f}$ and step matrix $\mathbf{M}$, the steady state '
         r'$\mathbf{c}_{\infty}=\mathbf{T}^{-1}\mathbf{b}$ satisfies '
         r'$\mathbf{1}-\mathbf{c}_{\infty}=\mathbf{T}^{-1}\mathbf{f}\ge\mathbf{0}$ and '
         r'$\mathbf{M}(\mathbf{1}-\mathbf{c}_{\infty})=(\mathbf{1}-\mathbf{c}_{\infty})-\mathbf{A}^{-1}\mathbf{f}\le'
         r'\mathbf{1}-\mathbf{c}_{\infty}$.'))
    add(('proof', r'(a) The off-diagonal entries of $\mathbf{A}_k$ are those of $\mathbf{T}_k$, and its row sums are '
                  r'$\mathbf{A}_k\mathbf{1}=\mathbf{s}/\Delta t_k+\mathbf{b}_k+\mathbf{f}_k>\mathbf{0}$ by (A2). A matrix '
                  'with non-positive off-diagonal entries and positive row sums is strictly diagonally dominant with a '
                  'positive diagonal, hence a non-singular M-matrix with a non-negative inverse; irreducibility makes '
                  'the inverse positive ' + cite('berman1994', 'varga2000') + r'. The row sums of $\mathbf{T}_k$ are '
                  'non-negative and not all zero, so the irreducible matrix is irreducibly diagonally dominant and the '
                  r'same conclusion holds. (b) $\mathbf{M}_k$ is the product of a positive matrix and a positive '
                  r'diagonal matrix. Multiplying $\mathbf{A}_k\mathbf{1}=\mathbf{S}_k\mathbf{1}+\mathbf{b}_k+\mathbf{f}_k$ '
                  r'by $\mathbf{A}_k^{-1}$ gives the row statement. By (A3), '
                  r'$\mathbf{1}^{\top}\mathbf{A}_k=\mathbf{s}^{\top}/\Delta t_k+\boldsymbol{\ell}_k^{\top}$; multiplying '
                  r'from the right by $\mathbf{M}_k$ gives $\mathbf{s}^{\top}/\Delta t_k=\mathbf{s}^{\top}\mathbf{M}_k/'
                  r'\Delta t_k+\boldsymbol{\ell}_k^{\top}\mathbf{M}_k$, the column statement. (c) '
                  r'$\mathbf{c}^k=\mathbf{M}_k\mathbf{c}^{k-1}+\mathbf{A}_k^{-1}\mathbf{b}_k\ge\mathbf{0}$. Subtracting '
                  r'[[step]] from $\mathbf{A}_k\mathbf{1}=\mathbf{S}_k\mathbf{1}+\mathbf{b}_k+\mathbf{f}_k$ gives '
                  r'$\mathbf{A}_k(\mathbf{1}-\mathbf{c}^k)=\mathbf{S}_k(\mathbf{1}-\mathbf{c}^{k-1})+\mathbf{f}_k\ge'
                  r'\mathbf{0}$, so $\mathbf{1}-\mathbf{c}^k\ge\mathbf{0}$. (d) From '
                  r'$\mathbf{T}\mathbf{c}_{\infty}=\mathbf{b}$ and (A2), '
                  r'$\mathbf{T}(\mathbf{1}-\mathbf{c}_{\infty})=\mathbf{f}$. Then '
                  r'$\mathbf{A}(\mathbf{1}-\mathbf{c}_{\infty})=\mathbf{S}_{\Delta}(\mathbf{1}-\mathbf{c}_{\infty})+'
                  r'\mathbf{f}$ with $\mathbf{S}_{\Delta}=\mathbf{S}/\Delta t$, and multiplication by $\mathbf{A}^{-1}$ '
                  'gives the last statement.'))
    add(('p', 'Lemma 1 says that a step is a sub-stochastic mixing of the previous values that never creates salt: '
              'the row sums of the step matrix are at most one because some of the water of each cell is replaced by '
              'boundary water, and the salt mass weighted by the pore volumes cannot grow because the column sums '
              'account for the outflow. Part (d) is used for the monotonicity of the survival cap.'))
    add(('h2', '2.2. Samples and their weights'))
    add(('p', r'A sample is a non-negative weight vector $\mathbf{o}$ on the cells: the mean over the cells of a '
              'screen, or the weights of the water pumped by a line of wells. The sampled seawater fraction is '
              r'$G=\mathbf{o}^{\top}\mathbf{c}^{n}$. Backward recursions through the transposed steps turn a sample into '
              'weights on earlier states. They are the discrete form of the adjoint state ' + cite('marchuk1995') +
              ' and they cost one transposed solve per step. Table {{notation}} lists the symbols.'))
    add(('cap', 'Table {{notation}}. Main symbols.'))
    add(('table', ['Symbol', 'Meaning'], [
        [r'$\mathbf{c}^k$, $\mathbf{r}^k$, $\mathbf{m}^k$', 'seawater fraction after step $k$; its relic and modern parts'],
        [r'$\mathbf{S}_k$, $\mathbf{T}_k$, $\mathbf{A}_k$, $\mathbf{b}_k$, $\mathbf{f}_k$',
         'storage over the step, transport matrix, their sum, seawater source, fresh-water source'],
        [r'$\mathbf{M}=\mathbf{A}^{-1}\mathbf{S}_{\Delta}$', 'step matrix of a stationary flow with step $\\Delta t$'],
        [r'$\mathbf{e}$, $\bar{\mathbf{e}}$, $\mathcal{E}$', r'relic field, its envelope, the class $\{\mathbf{0}\le\mathbf{e}\le\bar{\mathbf{e}}\}$'],
        [r'$\mathbf{o}$, $\mathbf{v}$, $\mathbf{g}_m$', 'sample weights; weights on the state at a reference time; weights on a relic $m$ steps older'],
        ['$G$, $G_R$, $G_M$, $\\rho_R$', 'sampled seawater fraction, its relic and modern parts, the relic share $G_R/G$'],
        [r'$\boldsymbol{\lambda}_k$, $\boldsymbol{\mu}_k$', 'adjoint weights of chloride and of a marker'],
        [r'$\mathbf{u}^k$, $\mathbf{d}^k$', 'a marker scaled by its concentration in seawater; its deviation from chloride'],
        [r'$\mathbf{R}$, $\boldsymbol{\Omega}$, $\varepsilon$', 'retardation factors; first-order loss rates; relative difference between the diffusion coefficients of the two chlorine isotopes'],
        [r'$\nu_1$, $\theta$, $\boldsymbol{\xi}$, $\boldsymbol{\psi}$',
         'slowest flushing rate, its factor per step, the shape of the slowest mode, its survival weights'],
        [r'$\mathrm{cap}(m)$, $T^{*}$', 'largest relic part that a relic $m$ steps old can supply; largest age of a relic that supplies a given part'],
        [r'$\chi_m$, $\chi^{\min}_m$, $\chi^{\max}_m$', 'ratio of what two samples receive from a relic $m$ steps old; ends of its interval'],
        [r'$h$, $\varphi_c$, $D_p$, $D_e$, $\tau$', r'thickness, porosity, pore and effective diffusion coefficients and time constant of a layer of low permeability'],
        [r'$B$, $\varphi_g$, $Q_g$, $L$, $n_f$, $t_L$', 'thickness, porosity and flow of the layer that receives the release; contact length, number of releasing faces, transit time'],
        [r'$J$, $N$, $J_{1/2}$, $N_{1/2}$', 'release of a layer per unit area of a face and its time integral; the same for a half-space'],
        [r'$C_0$, $c_R$, $\kappa$', 'largest initial relic concentration of a layer; relic concentration at the outlet of the receiving layer; plug-flow factor of [[plug]]'],
        [r'$G^{*}$, $\mathcal{Q}$, $m_S$', 'observed seawater fraction; set of admissible flows; modern part of the sample for a flow without relic'],
        [r'$a$, $\mathbf{g}^{\circ}$', 'strength of a relic; weights of the history without relic'],
    ], [4.6, 11.4], 9.5))
    return B
