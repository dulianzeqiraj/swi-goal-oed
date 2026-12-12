"""TRIAGE-GO article, part C: witnesses and the cost of a wrong triage (Sections 6 and 7). Statements and proofs only;
the numbers of the experiments are in part D."""
from triage_common import cite, cite_t


def part(R, s):
    B = []
    add = B.append

    # ------------------------------------------------------------------------------------------- 6 Witnesses
    add(('h', '#. Witnesses <<witness>>'))
    add(('p', r'A storm reported by one piezometer is also what a faulty piezometer would report if its fault had '
              r'the shape of a storm. The data can rule this out only through other sensors, which cannot share the '
              r'fault. Let $\mathbf{E}_i$ select the $n$ readings of sensor $i$ in the window, so that a fault of '
              r'any shape adds $\mathbf{E}_i\mathbf{g}$ to the data with $\mathbf{g}\in\mathbb{R}^{n}$, let '
              r'$\mathbf{U}_i=\mathbf{L}^{-1}\mathbf{E}_i$, and let $O$ be the other readings of the window. A '
              r'witness of an event for sensor $i$ is a sensor in $O$ that sees the event.'))
    add(('stmt', 'Theorem 3 (witnesses).',
         r'Let an event have the signature $\mathbf{f}$, $\mathbf{u}=\mathbf{L}^{-1}\mathbf{f}$ and '
         r'$\mathbf{u}_{\perp}=(\mathbf{I}-\mathbf{P}_i)\mathbf{u}$, with $\mathbf{P}_i$ the orthogonal projector on '
         r'the range of $\mathbf{U}_i$. (i) The information about the amplitude that survives every fault of '
         r'sensor $i$ is the information of the other readings alone:'))
    add(('eq', 'wit', r'I_{\perp}=\|\mathbf{u}_{\perp}\|^{2}=\mathbf{f}_O^{\top}\boldsymbol{\Sigma}_{OO}^{-1}'
                      r'\mathbf{f}_O\le q .'))
    add(('stmt', '', r'(ii) The fault-proof statistic $t=(\mathbf{u}_{\perp}^{\top}\mathbf{r})^{2}/I_{\perp}='
                     r'(\mathbf{f}_O^{\top}\boldsymbol{\Sigma}_{OO}^{-1}\mathbf{y}_O)^{2}/I_{\perp}$ follows '
                     r'$\chi^{2}_1$ without the event and $\chi^{2}_1(a^{2}I_{\perp})$ with it, for every fault '
                     r'$\mathbf{g}$ of sensor $i$, fixed or random and independent of the noise of the model; a test '
                     r'on $t$ has its nominal size whatever the fault does. (iii) Every test whose size is at most '
                     r'$\alpha$ under every fault of sensor $i$ has, against the event of amplitude $a$ and for some '
                     r'fault, a power of at most'))
    add(('eq', 'witbound', r'\Phi\big(|a|\sqrt{I_{\perp}}-z_{1-\alpha}\big).'))
    add(('stmt', '', r'(iv) For every fault of sensor $i$, of any shape, the angle $\psi$ between $\mathbf{u}$ and its '
                     r'whitened signature satisfies $\sin\psi\ge\sqrt{I_{\perp}/q}$, so the event is taken for that '
                     r'fault (Theorem 2) with probability at most $2\Phi(-|a|\sqrt{I_{\perp}}/2)$.'))
    add(('proof', r'(i) $\|\mathbf{u}_{\perp}\|^{2}=\min_{\mathbf{c}}\|\mathbf{u}-\mathbf{U}_i\mathbf{c}\|^{2}='
                  r'\min_{\mathbf{c}}(\mathbf{f}-\mathbf{E}_i\mathbf{c})^{\top}\boldsymbol{\Sigma}^{-1}'
                  r'(\mathbf{f}-\mathbf{E}_i\mathbf{c})$, and $\mathbf{c}$ moves the readings of sensor $i$ freely. '
                  r'The minimum of $\mathbf{w}^{\top}\boldsymbol{\Sigma}^{-1}\mathbf{w}$ over the components of '
                  r'$\mathbf{w}$ in sensor $i$, with $\mathbf{w}_O=\mathbf{f}_O$ fixed, is '
                  r'$\mathbf{f}_O^{\top}\boldsymbol{\Sigma}_{OO}^{-1}\mathbf{f}_O$, the precision of a marginal of a '
                  r'Gaussian law. (ii) At the minimizer $\mathbf{c}^{*}$ the gradient condition '
                  r'$\mathbf{E}_i^{\top}\boldsymbol{\Sigma}^{-1}(\mathbf{f}-\mathbf{E}_i\mathbf{c}^{*})=\mathbf{0}$ '
                  r'says that $\boldsymbol{\omega}=\boldsymbol{\Sigma}^{-1}(\mathbf{f}-\mathbf{E}_i\mathbf{c}^{*})$ '
                  r'vanishes on sensor $i$; its rows in $O$ give $\boldsymbol{\omega}_O=\boldsymbol{\Sigma}_{OO}^{-1}'
                  r'\mathbf{f}_O$, so $\mathbf{u}_{\perp}^{\top}\mathbf{r}=\boldsymbol{\omega}^{\top}\mathbf{y}='
                  r'\mathbf{f}_O^{\top}\boldsymbol{\Sigma}_{OO}^{-1}\mathbf{y}_O$. With a fault, '
                  r'$\mathbf{r}=a\mathbf{u}+\mathbf{U}_i\mathbf{g}+\mathbf{w}$ and $\mathbf{u}_{\perp}\perp'
                  r'\mathbf{U}_i\mathbf{g}$, so $\mathbf{u}_{\perp}^{\top}\mathbf{r}=aI_{\perp}+\mathbf{u}_{\perp}^{\top}'
                  r'\mathbf{w}\sim N(aI_{\perp},I_{\perp})$, whatever $\mathbf{g}$. (iii) Let the fault be random, '
                  r'$\mathbf{g}\sim N(\mathbf{0},\theta^{2}\mathbf{I})$. A test of size at most $\alpha$ under every '
                  r'fault has size at most $\alpha$ under this mixture, and its power under the mixture is an '
                  r'average of its powers over faults, hence at least their infimum. Under the mixture the data are '
                  r'$N(\mathbf{0},\boldsymbol{\Sigma}_\theta)$ and $N(a\mathbf{f},\boldsymbol{\Sigma}_\theta)$ with '
                  r'$\boldsymbol{\Sigma}_\theta=\boldsymbol{\Sigma}+\theta^{2}\mathbf{E}_i\mathbf{E}_i^{\top}$, for '
                  r'which the Neyman-Pearson test has the power $\Phi(|a|\sqrt{I_\theta}-z_{1-\alpha})$ with '
                  r'$I_\theta=\mathbf{f}^{\top}\boldsymbol{\Sigma}_\theta^{-1}\mathbf{f}$. As $\theta\to\infty$, '
                  r'$I_\theta$ decreases to $\|\mathbf{u}_\perp\|^{2}$, because $\boldsymbol{\Sigma}_\theta^{-1}=\mathbf{L}^{-\top}'
                  r'(\mathbf{I}+\theta^{2}\mathbf{U}_i\mathbf{U}_i^{\top})^{-1}\mathbf{L}^{-1}$ and '
                  r'$(\mathbf{I}+\theta^{2}\mathbf{U}_i\mathbf{U}_i^{\top})^{-1}\to\mathbf{I}-\mathbf{P}_i$. (iv) The '
                  r'distance from $\mathbf{u}$ to the line of a whitened fault $\mathbf{U}_i\mathbf{g}$, '
                  r'$\|\mathbf{u}\|\sin\psi$, is at least its distance $\|\mathbf{u}_\perp\|$ to the range of '
                  r'$\mathbf{U}_i$. Then $\delta\sin(\psi/2)\ge\delta\sin(\psi)/2\ge|a|\sqrt{I_\perp}/2$ in Theorem 2.'))
    add(('p', r'The theorem turns a qualitative rule of monitoring, “confirm with another instrument”, '
              r'into a number. Part (iii) says that no cleverness of the filter can replace a witness: if '
              r'$I_\perp$ is small, every test that keeps its size under faults of sensor $i$ is blind to the '
              r'event. Part (iv) says that a witness also protects against confusing the event with every fault '
              r'of the suspect sensor at once, whatever its shape. The matched test that trusts every sensor has '
              r'no such protection: a fault with the shape of the event passes for the event. The information that '
              r'other sensors can bring is limited by the physics of Section <<kernels>>.'))
    add(('stmt', 'Corollary 4 (lonely sensor).',
         r'$I_\perp\le\sum_{l\ne i}\|\mathbf{f}_l\|^{2}/\sigma_l^{2}$, with $\mathbf{f}_l$ the readings of sensor $l$ '
         r'in the signature. For a unit storm of log-concave shape in the bare aquifer of Proposition 1, read '
         r'every $\Delta t$ by sensors at the distances $x_l$ from the sea,'))
    add(('eq', 'lonely', r'I_\perp\le\sum_{l\ne i}\frac{1}{\sigma_l^{2}}\Big(\frac{A^{2}D}{\pi x_l^{2}\Delta t}+'
                         r'\frac{\vartheta^{2}A^{2}D^{2}}{x_l^{4}}\Big),'))
    add(('stmt', '', r'with $A=\tau_s$ the impulse of the unit surge. A sensor is lonely for an event when this bound '
                     r'is small: whatever the filter, it cannot confirm the event against its own faults.'))
    add(('proof', r'$\boldsymbol{\Sigma}_{OO}\succeq\mathbf{R}_O$, the noise of the readings in $O$, so '
                  r'$\mathbf{f}_O^{\top}\boldsymbol{\Sigma}_{OO}^{-1}\mathbf{f}_O\le\mathbf{f}_O^{\top}\mathbf{R}_O^{-1}'
                  r'\mathbf{f}_O$. Corollary 1(i) bounds the sampled energy of each sensor.'))
    add(('p', r'A tide gauge escapes the bound, because it reads the sea itself and not its diffusion into the '
              r'aquifer: a surge of height $a$ and time constant $\tau_s$ gives a gauge read daily with the noise '
              r'$\sigma_g$ the information $a^{2}\sum_{k\ge1}\mathrm{e}^{-2k\Delta t/\tau_s}/\sigma_g^{2}$, whatever '
              r'the piezometers do. Theorem 3 also gives a design criterion that can be evaluated before any '
              r'storm: for every kind of event and every sensor that sees it, the witness information $I_\perp$ '
              r'of a candidate network, and the guaranteed separation $2\Phi(-|a|\sqrt{I_\perp}/2)$ from every '
              r'fault of that sensor. A network is fit for triage when no sensor that reports an event is lonely '
              r'for it. Section <<verif>> evaluates the criterion for a piezometer added at every distance from '
              r'the sea and for a tide gauge.'))

    # ------------------------------------------------------------------------------- several faulty sensors
    add(('p', r'A storm can put several sensors out of order at once: it floods the tide gauge and the piezometers '
              r'near the shore together, cuts the power of a whole network, or follows a visit in which every '
              r'well of a field was serviced on the same day. Let $S$ be a set of sensors any of which may be '
              r'faulty in any way, $\mathbf{E}_S$ select their readings, $\mathbf{P}_S$ be the orthogonal projector '
              r'on the range of $\mathbf{U}_S=\mathbf{L}^{-1}\mathbf{E}_S$, $I_\perp(S)=\|(\mathbf{I}-\mathbf{P}_S)'
              r'\mathbf{u}\|^{2}$ the information that survives the faults of $S$, and $\ell(S)=\|\mathbf{P}_S'
              r'\mathbf{u}\|^{2}/q$ the share lost, with $\ell_i=\ell(\{i\})$. Let $\mathbf{Q}_i$ be an orthonormal '
              r'basis of the range of $\mathbf{U}_i$, $c_{ij}=\|\mathbf{Q}_i^{\top}\mathbf{Q}_j\|_2$ the cosine of '
              r'the smallest angle between the whitened readings of sensors $i$ and $j$, $\mathbf{C}_S$ the '
              r'symmetric matrix of the $c_{ij}$ with $i\ne j$ in $S$ and zeros on its diagonal, '
              r'$\mathbf{B}_S=[\mathbf{Q}_i]_{i\in S}$, and $\lambda_S$ the smallest eigenvalue of '
              r'$\mathbf{B}_S^{\top}\mathbf{B}_S$.'))
    add(('stmt', 'Theorem 4 (several faulty sensors).',
         r'(i) Theorem 3(i) to (iii) hold with $S$ in place of $i$: $I_\perp(S)=\mathbf{f}_O^{\top}'
         r'\boldsymbol{\Sigma}_{OO}^{-1}\mathbf{f}_O$ with $O$ the readings of the sensors outside $S$; the '
         r'statistic $t_S=\big((\mathbf{I}-\mathbf{P}_S)\mathbf{u}\big)^{\top}\mathbf{r}$, squared and divided by '
         r'$I_\perp(S)$, follows $\chi^{2}_1$ without the event and $\chi^{2}_1(a^{2}I_\perp(S))$ with it, '
         r'whatever the faults of the sensors in $S$; and every test whose size is at most $\alpha$ under all '
         r'their faults has, against the event and for some faults, a power of at most '
         r'$\Phi(|a|\sqrt{I_\perp(S)}-z_{1-\alpha})$. (ii) If $S\subseteq S^{\prime}$, then '
         r'$I_\perp(S^{\prime})\le I_\perp(S)$. (iii) The share lost to the faults of $S$ is bounded by the shares '
         r'lost to its members and by their cosines:'))
    add(('eq', 'sandwich', r'\max_{i\in S}\ell_i\le\ell(S)\le\min\Big(1,\frac{1}{\lambda_S}\sum_{i\in S}\ell_i\Big),'
                           r'\qquad\lambda_S\ge1-\lambda_{\max}(\mathbf{C}_S)\ge1-\max_{i\in S}\sum_{j\in S,\,j\ne i}'
                           r'c_{ij},'))
    add(('stmt', '', r'where the upper bound is read as 1 when $\lambda_S=0$; for two sensors, '
                     r'$\lambda_{\{i,j\}}=1-c_{ij}$.'))
    add(('proof', r'(i) The proof of Theorem 3 uses only that a fault moves the readings of sensor $i$ freely, and it '
                  r'holds word for word for the readings of $S$, with $\mathbf{E}_S$ in place of $\mathbf{E}_i$. (ii) '
                  r'The range of $\mathbf{U}_S$ lies in that of $\mathbf{U}_{S^{\prime}}$, and the distance from '
                  r'$\mathbf{u}$ to a subspace is at most its distance to a subspace of it. (iii) The lower bound is '
                  r'(ii) applied to $\{i\}\subseteq S$. For the upper bound let $\mathbf{p}=\mathbf{P}_S\mathbf{u}$; '
                  r'it lies in the range of $\mathbf{B}_S$, so $\mathbf{p}=\mathbf{B}_S\mathbf{w}=\sum_{i\in S}'
                  r'\mathbf{Q}_i\mathbf{w}_i$ for some $\mathbf{w}$. Then $\|\mathbf{p}\|^{2}=\mathbf{w}^{\top}'
                  r'\mathbf{B}_S^{\top}\mathbf{B}_S\mathbf{w}\ge\lambda_S\sum_i\|\mathbf{w}_i\|^{2}$. As $\mathbf{p}$ is '
                  r'the projection of $\mathbf{u}$, $\|\mathbf{p}\|^{2}=\mathbf{p}^{\top}\mathbf{u}=\sum_i'
                  r'\mathbf{w}_i^{\top}\mathbf{Q}_i^{\top}\mathbf{u}$, which by the Cauchy-Schwarz inequality is at most '
                  r'$(\sum_i\|\mathbf{w}_i\|^{2})^{1/2}(\sum_i\|\mathbf{Q}_i^{\top}\mathbf{u}\|^{2})^{1/2}$, and '
                  r'$\|\mathbf{Q}_i^{\top}\mathbf{u}\|^{2}=q\ell_i$. The two inequalities give '
                  r'$\|\mathbf{p}\|^{4}\le\lambda_S^{-1}\|\mathbf{p}\|^{2}q\sum_i\ell_i$, which is the bound, and '
                  r'$\ell(S)\le1$ always. For a unit vector $\mathbf{w}$, $\mathbf{w}^{\top}\mathbf{B}_S^{\top}'
                  r'\mathbf{B}_S\mathbf{w}=1+\sum_{i\ne j}\mathbf{w}_i^{\top}\mathbf{Q}_i^{\top}\mathbf{Q}_j\mathbf{w}_j'
                  r'\ge1-\boldsymbol{\nu}^{\top}\mathbf{C}_S\boldsymbol{\nu}$ with $\nu_i=\|\mathbf{w}_i\|$, a unit '
                  r'vector, so $\lambda_S\ge1-\lambda_{\max}(\mathbf{C}_S)$; the largest eigenvalue of a nonnegative '
                  r'matrix is at most its largest row sum. For two sensors $\mathbf{B}^{\top}\mathbf{B}$ has identity '
                  r'blocks on its diagonal and $\mathbf{M}=\mathbf{Q}_i^{\top}\mathbf{Q}_j$ and its transpose off it, '
                  r'so its eigenvalues are 1 plus and minus the singular values of $\mathbf{M}$.'))
    add(('p', r'Theorem 4 says how many faults a network tolerates. An event of amplitude $a$ survives the faults of '
              r'$k$ sensors when $|a|\sqrt{I_\perp(S)}\ge z_{1-\alpha}$ for every set $S$ of $k$ sensors: then the '
              r'test of part (i) for that set has a power of one half or more, and otherwise, for some set, no test '
              r'of level $\alpha$ that keeps its size under their faults has. The fault tolerance $k^{*}(a)$ of the '
              r'network for the event is the largest such $k$.'))
    add(('stmt', 'Corollary 5 (fault tolerance).',
         r'(i) If an event survives the faults of every set of $k$ sensors, it survives those of every smaller '
         r'set, and the amplitude $a_k=z_{1-\alpha}/\min_{|S|=k}\sqrt{I_\perp(S)}$ that the faults of $k$ sensors '
         r'demand never decreases with $k$. (ii) $k^{*}(a)\ge k$ if every set $S$ of $k$ sensors has '
         r'$\lambda_{\max}(\mathbf{C}_S)<1$ and'))
    add(('eq', 'certify', r'\sum_{i\in S}\ell_i\le\big(1-\lambda_{\max}(\mathbf{C}_S)\big)\Big(1-'
                          r'\frac{z_{1-\alpha}^{2}}{a^{2}q}\Big),'))
    add(('stmt', '', r'so the single losses and the pairwise cosines certify a tolerance without a projection on any '
                     r'set. (iii) For two sensors, $\ell(\{i,j\})\le(\ell_i+\ell_j)/(1-c_{ij})$: the faults of two '
                     r'sensors hide at most $1/(1-c_{ij})$ times what their faults hide one at a time, and exactly '
                     r'that sum when their whitened readings are orthogonal.'))
    add(('proof', r'(i) Every set of $k-1$ sensors lies in a set of $k$ sensors, so by Theorem 4(ii) the smallest '
                  r'$I_\perp$ over the sets of $k-1$ is at least that over the sets of $k$. (ii) By Theorem 4(iii), '
                  r'$I_\perp(S)=q(1-\ell(S))\ge q\big(1-\sum_{i\in S}\ell_i/(1-\lambda_{\max}(\mathbf{C}_S))\big)$, '
                  r'which Eq. [[certify]] makes at least $z_{1-\alpha}^{2}/a^{2}$. (iii) Theorem 4(iii) with '
                  r'$\lambda_{\{i,j\}}=1-c_{ij}$; if $c_{ij}=0$ the two ranges are orthogonal and '
                  r'$\mathbf{P}_{\{i,j\}}=\mathbf{P}_i+\mathbf{P}_j$.'))
    add(('p', r'The corollary grades a network for storms in two ways. The exact tolerance needs one projection for '
              r'every set of $k$ sensors; the certificate of part (ii) needs only the single losses and the '
              r'cosines, but it is conservative, and it fails exactly where it should. Two sensors that see the sea '
              r'alike, such as a tide gauge and a piezometer at the shore, have a cosine close to 1, and part (iii) '
              r'then allows the pair to hide nearly all of a storm although either alone leaves enough of it to '
              r'confirm. A second sensor of the same kind protects against the fault of one, not against a cause '
              r'that strikes both. Section <<verif>> computes the tolerance of the three networks of the stormy '
              r'year' + (r', and Section <<field>> that of the wells of Fushë-Kuqe' if 'fk' in R else '') + '.'))

    # ------------------------------------------------------------------------------------------- 7 Cost
    add(('h', '#. The cost of a wrong triage <<cost>>'))
    add(('p', r'A triage can fail in three ways: it can ignore an anomaly, read it as another, or cut it down. Let '
              r'$\gamma=\mathbf{v}^{\top}\mathbf{x}_n$ be a goal at the end of the window, '
              r'$\mathbf{k}_\gamma=\mathrm{Cov}(\gamma,\mathbf{y})\boldsymbol{\Sigma}^{-1}$ its gain under the normal '
              r'model, $s_\gamma^{2}$ its posterior variance there, and $g_A$ the effect of a unit anomaly $A$ on '
              r'$\gamma$, which is zero for a sensor fault.'))
    add(('stmt', 'Theorem 5 (cost of a wrong triage).',
         r'(i) If an anomaly $A$ of amplitude $a$ is ignored, the estimate $\mathbf{k}_\gamma\mathbf{y}$ has the error '
         r'$N(b,s_\gamma^{2})$ with $b=a(\mathbf{k}_\gamma\mathbf{f}_A-g_A)$, and its nominal interval '
         r'$\pm z\,s_\gamma$ covers $\gamma$ with probability $\Phi(z-b/s_\gamma)-\Phi(-z-b/s_\gamma)$. A fault '
         r'leaks into every goal through the gain. (ii) If $A$ is read as $B$, the posterior mean of $\gamma$ under '
         r'$B$, $\mathbf{k}_\gamma\mathbf{y}+(g_B-\mathbf{k}_\gamma\mathbf{f}_B)\kappa_B\mathbf{f}_B^{\top}'
         r'\boldsymbol{\Sigma}^{-1}\mathbf{y}$, has the bias'))
    add(('eq', 'wrongbias', r'b_{A\to B}=a\big[(\mathbf{k}_\gamma\mathbf{f}_A-g_A)+(g_B-\mathbf{k}_\gamma\mathbf{f}_B)\,'
                            r'\kappa_B\,\mathbf{f}_B^{\top}\boldsymbol{\Sigma}^{-1}\mathbf{f}_A\big].'))
    add(('stmt', '', r'If $\mathbf{f}_A=c\,\mathbf{f}_B$ and $\kappa_Bq_B\to1$, the bias tends to $a(cg_B-g_A)$: an '
                     r'event read as a fault is erased from every goal. Read rightly ($B=A$), the bias is '
                     r'$a(\mathbf{k}_\gamma\mathbf{f}_A-g_A)/(1+s_A^{2}q_A)$, which vanishes as the information grows. '
                     r'(iii) A clipped filter, $\mathbf{x}^{+}_k=\mathbf{x}^{-}_k+\mathbf{K}_k\mathbf{L}_k\,'
                     r'\psi_c(\mathbf{L}_k^{-1}\boldsymbol{\nu}_k)$ with $\psi_c$ clipping every component at $\pm c$, '
                     r'moves a goal by at most $c\,\|\mathbf{L}_k^{\top}\mathbf{K}_k^{\top}\mathbf{v}\|_1$ on day $k$. If '
                     r'the goal is invariant ($\mathbf{F}^{\top}\mathbf{v}=\mathbf{v}$ and $\mathbf{v}^{\top}'
                     r'\boldsymbol{\xi}_k=0$) and the truth jumps by $\Delta$ after day 0, the error after $n$ days is'))
    add(('eq', 'speed', r'|e_n|\ge|\Delta|-|e_0|-c\sum_{k=1}^{n}\|\mathbf{L}_k^{\top}\mathbf{K}_k^{\top}\mathbf{v}\|_1 .'))
    add(('proof', r'(i) $\mathbf{k}_\gamma\mathbf{y}-\gamma=(\mathbf{k}_\gamma\mathbf{y}^{0}-\gamma^{0})+'
                  r'a(\mathbf{k}_\gamma\mathbf{f}_A-g_A)$, and the first term is $N(0,s_\gamma^{2})$. (ii) Under $B$ '
                  r'the data have the covariance $\boldsymbol{\Sigma}+s_B^{2}\mathbf{f}_B\mathbf{f}_B^{\top}$ and '
                  r'$\mathrm{Cov}(\gamma,\mathbf{y})$ gains $s_B^{2}g_B\mathbf{f}_B^{\top}$; the Sherman-Morrison '
                  r'formula gives the posterior mean stated, and taking its expectation under $A$ gives Eq. '
                  r'[[wrongbias]]. With $\mathbf{f}_A=c\mathbf{f}_B$, $\mathbf{f}_B^{\top}\boldsymbol{\Sigma}^{-1}'
                  r'\mathbf{f}_A=cq_B$ and the bracket tends to $\mathbf{k}_\gamma\mathbf{f}_A-g_A+cg_B-'
                  r'\mathbf{k}_\gamma\mathbf{f}_A$. For $B=A$ the bracket is $(\mathbf{k}_\gamma\mathbf{f}_A-g_A)'
                  r'(1-\kappa_Aq_A)$. (iii) By Hölder’s inequality, $|\mathbf{v}^{\top}\mathbf{K}_k\mathbf{L}_k'
                  r'\boldsymbol{\psi}|\le\|\mathbf{L}_k^{\top}\mathbf{K}_k^{\top}\mathbf{v}\|_1\|\boldsymbol{\psi}\|_\infty$. '
                  r'An invariant goal is not moved by the forecast, $\mathbf{v}^{\top}\mathbf{F}\mathbf{x}^{+}_k='
                  r'\mathbf{v}^{\top}\mathbf{x}^{+}_k$, nor by the dynamics of the truth after the jump, so its error '
                  r'changes only by the updates.'))
    add(('p', r'The three parts describe three filters in use. The first is the Kalman filter of the normal model, '
              r'which treats every anomaly as normal variability: a fault of one sensor moves every goal by its '
              r'gain, and the interval does not widen. The second is a screening that removes the readings it '
              r'finds suspicious: when a storm or a new well has a signature close to that of a fault, it removes '
              r'the event from the goals, and the more confident it is ($\kappa_Bq_B\to1$), the more completely. The '
              r'third is the robust filter of ' + cite_t('masreliez1977') + r', which limits the influence of '
              r'every innovation: it is protected against spikes, but a true jump of a constant unknown is followed '
              r'at a bounded speed set before any data. The triage filter avoids the first failure by its alarms, the '
              r'second by its witnesses and the third by its exact correction.'))
    return B
