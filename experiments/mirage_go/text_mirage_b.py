"""MIRAGE-GO article, part B: the clay as compartments, what a record can learn, and forgetting (Sections 3 to 5).
Statements and proofs only; the numbers of the experiments are in part D."""
from mirage_common import cite, cite_t


def part(R, s):
    B = []
    add = B.append

    # ------------------------------------------------------------------------------------------- 3 Clay
    add(('h', '#. A clay layer is a set of compartments <<clay>>'))
    add(('p', r'Consider one clay layer of thickness $\ell$ in contact with the aquifer at $\zeta=0$, with vertical '
              r'conductivity $K^{\prime}$, specific storage $S_s^{\prime}$, diffusivity $D=K^{\prime}/S_s^{\prime}$ '
              r'and storage $S^{\prime}=S_s^{\prime}\ell$. Its head $u(\zeta,t)$ obeys'))
    add(('eq', 'diff', r'\frac{\partial u}{\partial t}=D\,\frac{\partial^2 u}{\partial\zeta^2},\qquad 0<\zeta<\ell,'
                       r'\qquad u(0,t)=h(t),\qquad u(\zeta,0)=u_0(\zeta),'))
    add(('p', r'where $h$ is the head of the aquifer cell. The far face is either closed, '
              r'$\partial u/\partial\zeta(\ell,t)=0$, as for a layer on an impervious base, or open, $u(\ell,t)=0$, '
              r'as for a cover whose top is held at the water table and heads are measured from it. The water that '
              r'the clay takes from the aquifer per unit area is $q(t)=-K^{\prime}\,\partial u/\partial\zeta(0,t)$. '
              r'The leakage $q$ depends on the whole past of $h$ ' + cite('hantush1960', 'herrera1973') +
              r', which is why the clay cannot be left out of the state of a filter. Let $\mu_j=(2j-1)\pi/(2\ell)$ '
              r'for a closed face and $\mu_j=j\pi/\ell$ for an open face, $j=1,2,\dots$, and define the compartment '
              r'heads and rates'))
    add(('eq', 'modes', r'h_j(t)=\mu_j\int_0^{\ell}u(\zeta,t)\,\sin(\mu_j\zeta)\,\mathrm{d}\zeta,\qquad '
                        r'a_j=D\mu_j^2 .'))
    add(('p', r'Up to the factor $\ell\mu_j/2$, $h_j$ is the coefficient of $u$ on the eigenfunction '
              r'$\sin(\mu_j\zeta)$ of the layer. The factor is chosen so that a layer in its steady profile has '
              r'$h_j=h$ for every $j$.'))
    add(('stmt', 'Proposition 1 (exact compartments).',
         r'Let $u_0\in L^2(0,\ell)$ and let $h$ be piecewise continuously differentiable. (a) For $t>0$ every '
         r'compartment obeys $\dot h_j=a_j(h-h_j)$, with $h_j(0)=\mu_j\int_0^{\ell}u_0\sin(\mu_j\zeta)\,'
         r'\mathrm{d}\zeta$, and $h_j(0)=h(0)$ for all $j$ if and only if $u_0$ is the steady profile '
         r'($u_0\equiv h(0)$ for a closed face, $u_0=h(0)(1-\zeta/\ell)$ for an open one). (b) Closed face: the '
         r'water held by the clay is $V=S_s^{\prime}\int_0^{\ell}u\,\mathrm{d}\zeta=\sum_j s_jh_j$ and, for $t>0$, '
         r'the leakage is'))
    add(('eq', 'closed', r'q=\sum_{j\ge1}s_ja_j\,(h-h_j),\qquad a_j=\frac{(2j-1)^2\pi^2D}{4\ell^2},\qquad '
                         r's_j=\frac{8S^{\prime}}{(2j-1)^2\pi^2},\qquad \sum_{j\ge1}s_j=S^{\prime} .'))
    add(('stmt', '', r'(c) Open face: for $t>0$,'))
    add(('eq', 'open', r'q=c_0h+\sum_{j\ge1}s_ja_j\,(h-h_j),\qquad c_0=\frac{K^{\prime}}{\ell},\qquad '
                       r'a_j=\frac{j^2\pi^2D}{\ell^2},\qquad s_j=\frac{2S^{\prime}}{j^2\pi^2},\qquad '
                       r'\sum_{j\ge1}s_j=\frac{S^{\prime}}{3},'))
    add(('stmt', '', r'and the cumulative leakage is $Q(t)=c_0\int_0^th\,\mathrm{d}\tau+\sum_j s_j\big(h_j(t)-h_j(0)\big)$, '
                     r'a series that converges absolutely. In both cases $s_ja_j=2K^{\prime}/\ell$. (d) Keep the first '
                     r'$K$ compartments and give the others the head of the aquifer, which adds their capacity to the '
                     r'storage of the cell. Let $\varepsilon_K=\sum_{j>K}s_j/\sum_js_j$, that is '
                     r'$\varepsilon_K=1-(8/\pi^2)\sum_{j\le K}(2j-1)^{-2}$ for a closed and '
                     r'$\varepsilon_K=1-(6/\pi^2)\sum_{j\le K}j^{-2}$ for an open face. If the layer is in equilibrium '
                     r'with the head $h(0^-)$ just before $t=0$, the error of the truncated model in the water taken '
                     r'($V$ or $Q$) satisfies'))
    add(('eq', 'trunc', r'|e(t)|\le\varepsilon_K\Big(\sum_{j\ge1}s_j\Big)\int_{[0,t]}\mathrm{e}^{-a_{K+1}(t-\tau)}\,'
                        r'|\mathrm{d}h(\tau)| ,'))
    add(('stmt', '', r'with equality at $t=0$ for a step of $h$. If instead the layer starts with a legacy, '
                     r'$h_j(0)\ne h(0)$, the truncation adds the error $\sum_{j>K}s_j\big(h(0)-h_j(0)\big)'
                     r'\mathrm{e}^{-a_jt}$, whose size is at most $\varepsilon_K(\sum_js_j)\max_{j>K}|h_j(0)-h(0)|\,'
                     r'\mathrm{e}^{-a_{K+1}t}$.'))
    add(('proof', r'(a) For $t>0$ the solution is smooth. Integrating $\mu_j\int_0^{\ell}u_t\sin(\mu_j\zeta)\,'
                  r'\mathrm{d}\zeta$ by parts twice, with $\sin(0)=0$ and, at $\zeta=\ell$, either '
                  r'$u_\zeta=0$ and $\cos(\mu_j\ell)=0$ (closed) or $u=0$ (open), leaves only the boundary term at '
                  r'$\zeta=0$: $\dot h_j=D\mu_j^2h-D\mu_j^2h_j$. A steady profile $\bar u$ has '
                  r'$\mu_j\int_0^{\ell}\bar u\sin(\mu_j\zeta)\,\mathrm{d}\zeta=h(0)$ for every $j$, because '
                  r'$\int_0^{\ell}\sin(\mu_j\zeta)\,\mathrm{d}\zeta=1/\mu_j$ in the closed case and '
                  r'$\int_0^{\ell}(1-\zeta/\ell)\sin(\mu_j\zeta)\,\mathrm{d}\zeta=1/\mu_j$ in the open case. The sines '
                  r'are complete in $L^2(0,\ell)$, so equal coefficients mean equal profiles. (b, c) The functions '
                  r'$\sin(\mu_j\zeta)$ are orthogonal with squared norm $\ell/2$, so $u=\sum_j(2h_j/(\ell\mu_j))'
                  r'\sin(\mu_j\zeta)$ in $L^2$ and $V=S_s^{\prime}\sum_j(2h_j/(\ell\mu_j))(1/\mu_j)=\sum_js_jh_j$. '
                  r'For the leakage, split the solution into the response to $h$ with $u_0=0$ and the free decay '
                  r'of $u_0$ with $h=0$. In the first part the Laplace transform gives $\hat q=K^{\prime}m\tanh(m\ell)'
                  r'\,\hat h$ (closed) or $\hat q=K^{\prime}m\coth(m\ell)\,\hat h$ (open), with $m=\sqrt{p/D}$. The '
                  r'expansions $x\tanh x=\sum_j2x^2/(x^2+(j-\frac12)^2\pi^2)$ and $x\coth x=1+\sum_j2x^2/(x^2+j^2\pi^2)$ '
                  r'' + cite('carslaw1959') + r' give $m\tanh(m\ell)=\sum_j(2/\ell)\,p/(p+a_j)$ and '
                  r'$m\coth(m\ell)=1/\ell+\sum_j(2/\ell)\,p/(p+a_j)$, and $p/(p+a_j)\,\hat h$ is the transform of '
                  r'$h-h_j$ when $h_j(0)=0$. In the second part $u=\sum_j(2h_j(0)/(\ell\mu_j))\mathrm{e}^{-a_jt}'
                  r'\sin(\mu_j\zeta)$, the series of derivatives converges absolutely for $t>0$, and '
                  r'$q=-K^{\prime}u_\zeta(0,t)=\sum_j(2K^{\prime}/\ell)(0-h_j)$. Adding the two parts gives Eqs. '
                  r'[[closed]] and [[open]]; $\sum_js_j$ follows from $\sum_j(2j-1)^{-2}=\pi^2/8$ and '
                  r'$\sum_jj^{-2}=\pi^2/6$. Integrating Eq. [[open]] with $s_ja_j(h-h_j)=s_j\dot h_j$ gives $Q$, and '
                  r'the series converges because $|h_j(t)-h_j(0)|$ is bounded by the variation of $h$ plus '
                  r'$|h_j(0)-h(0)|$, while $\sum_js_j<\infty$. (d) Solving $\dot h_j=a_j(h-h_j)$ from $h_j(0^-)='
                  r'h(0^-)$ gives $h(t)-h_j(t)=\int_{[0,t]}\mathrm{e}^{-a_j(t-\tau)}\,\mathrm{d}h(\tau)$. Replacing '
                  r'$h_j$ by $h$ for $j>K$ changes $V$ or $Q$ by $\sum_{j>K}s_j(h-h_j)$, and $a_j\ge a_{K+1}$ for '
                  r'$j>K$ gives the bound. For a unit step at $t=0$ the error at $t=0$ is $\sum_{j>K}s_j$. A legacy '
                  r'adds $(h(0)-h_j(0))\,\mathrm{e}^{-a_jt}$ to $h-h_j$.'))
    add(('p', r'The proposition turns the leakage of any number of clay layers into Eq. [[model]]: a cell with a layer '
              r'receives $K$ compartments with $a_{k,i}=a_k$ and $s_{k,i}=s_k$ of its own layer, the remaining '
              r'capacity $\varepsilon_K\sum_js_j$ is added to its storage, and an open face adds $c_0\omega_i$ to '
              r'$\mathbf{G}_t$. The compartments are those of multirate mass transfer ' +
              cite('haggerty1995', 'carrera1998') + r', with the rates and capacities fixed by the layer: no '
              r'distribution of rates has to be fitted. Three consequences matter below. The slowest compartment '
              r'has the rate $a_1=\pi^2D/(4\ell^2)$ (closed) or $\pi^2D/\ell^2$ (open), which sets the memory of the '
              r'layer. It holds most of the capacity, $s_1/\sum_js_j=8/\pi^2\approx0.81$ (closed) or '
              r'$6/\pi^2\approx0.61$ (open). And the initial heads of the compartments are the legacy of the layer: '
              r'a deficit left by past pumping is a vector $(h_j(0)-h(0))_j$, not a single number.'))

    add(('p', r'With every cell carrying its compartments, the matrix of Eq. [[compact]] is'))
    add(('eq', 'Aop', r'\boldsymbol{\mathcal{A}}=\begin{pmatrix}\tilde{\mathbf{L}}+\sum_k\mathbf{C}_k\mathbf{A}_k & '
                      r'-\mathbf{C}_1\mathbf{A}_1 & \cdots & -\mathbf{C}_K\mathbf{A}_K\\ -\mathbf{C}_1\mathbf{A}_1 & '
                      r'\mathbf{C}_1\mathbf{A}_1 & & \\ \vdots & & \ddots & \\ -\mathbf{C}_K\mathbf{A}_K & & & '
                      r'\mathbf{C}_K\mathbf{A}_K\end{pmatrix},\qquad \tilde{\mathbf{L}}=\mathbf{L}+\mathbf{G}_s+'
                      r'\mathbf{G}_t .'))
    add(('stmt', 'Lemma 1 (structure).',
         r'Suppose every connected set of cells of $\mathbf{L}$ contains a cell with a positive conductance to the '
         r'sea or to the top. Then $\boldsymbol{\mathcal{A}}$ is symmetric and positive definite, with'))
    add(('eq', 'energy', r'\mathbf{z}^{\top}\boldsymbol{\mathcal{A}}\,\mathbf{z}=\mathbf{h}^{\top}\tilde{\mathbf{L}}\,'
                         r'\mathbf{h}+\sum_{k=1}^{K}(\mathbf{h}-\mathbf{h}_k)^{\top}\mathbf{C}_k\mathbf{A}_k'
                         r'(\mathbf{h}-\mathbf{h}_k) .'))
    add(('stmt', '', r'Hence $\mathbf{A}=-\mathbf{M}_z^{-1}\boldsymbol{\mathcal{A}}$ is self-adjoint in the storage inner '
                     r'product $\langle\mathbf{u},\mathbf{w}\rangle_M=\mathbf{u}^{\top}\mathbf{M}_z\mathbf{w}$. Its '
                     r'eigenvalues $-\lambda_1\ge-\lambda_2\ge\dots$ are real and negative, its eigenvectors can be '
                     r'chosen orthonormal in that product, and $\|\mathrm{e}^{\mathbf{A}t}\|_M=\mathrm{e}^{-\lambda_1t}$ '
                     r'for $t\ge0$.'))
    add(('proof', r'The blocks of $\boldsymbol{\mathcal{A}}$ are diagonal or symmetric, so it is symmetric, and '
                  r'expanding $\mathbf{z}^{\top}\boldsymbol{\mathcal{A}}\mathbf{z}$ gives Eq. [[energy]]. Since '
                  r'$\mathbf{h}^{\top}\mathbf{L}\mathbf{h}=\sum_{i<j}|L_{ij}|(h_i-h_j)^2$, the form '
                  r'$\mathbf{h}^{\top}\tilde{\mathbf{L}}\mathbf{h}$ vanishes only if $\mathbf{h}$ is constant on every '
                  r'connected set and zero at the cells joined to the sea or the top, that is, only if '
                  r'$\mathbf{h}=\mathbf{0}$. Then $\mathbf{C}_k\mathbf{A}_k\succ0$ forces $\mathbf{h}_k=\mathbf{h}='
                  r'\mathbf{0}$. The matrix $\mathbf{M}_z^{1/2}\mathbf{A}\mathbf{M}_z^{-1/2}=-\mathbf{M}_z^{-1/2}'
                  r'\boldsymbol{\mathcal{A}}\mathbf{M}_z^{-1/2}$ is symmetric and negative definite, which gives the '
                  r'spectrum, the eigenvectors and $\|\mathrm{e}^{\mathbf{A}t}\|_M=\|\mathbf{M}_z^{1/2}'
                  r'\mathrm{e}^{\mathbf{A}t}\mathbf{M}_z^{-1/2}\|=\mathrm{e}^{-\lambda_1t}$.'))
    add(('stmt', 'Corollary 1 (one slow mode per cell).',
         r'At least $n$ eigenvalues of $\mathbf{A}$ satisfy $\lambda_j\le\max_ia_{1,i}$, however strongly the '
         r'aquifer is connected to the sea.'))
    add(('proof', r'The $\lambda_j$ are the eigenvalues of the pencil $(\boldsymbol{\mathcal{A}},\mathbf{M}_z)$. By the '
                  r'Courant–Fischer theorem ' + cite('horn2012') + r', $\lambda_n\le\max_{\mathbf{z}\in U}'
                  r'\mathbf{z}^{\top}\boldsymbol{\mathcal{A}}\mathbf{z}/\mathbf{z}^{\top}\mathbf{M}_z\mathbf{z}$ for any '
                  r'subspace $U$ of dimension $n$. Take the states with $\mathbf{h}=\mathbf{0}$, $\mathbf{h}_k='
                  r'\mathbf{0}$ for $k\ge2$ and $\mathbf{h}_1$ free. By Eq. [[energy]] the quotient is '
                  r'$\mathbf{h}_1^{\top}\mathbf{C}_1\mathbf{A}_1\mathbf{h}_1/\mathbf{h}_1^{\top}\mathbf{C}_1\mathbf{h}_1'
                  r'\le\max_ia_{1,i}$.'))
    add(('p', r'The corollary is the reason why initial conditions of the clay are hard to learn and easy to forget '
              r'wrongly: a fast aquifer above a clay layer still has as many slow modes as cells, and their rates '
              r'are those of the slowest compartments, not those of the aquifer.'))

    # ------------------------------------------------------------------------------------------- 4 Learn
    add(('h', '#. What a record can learn <<learn>>'))
    add(('p', r'Split the initial state into $\mathbf{X}_0=(\mathbf{z}_0,\mathbf{x}_0)$: initial conditions of the '
              r'aquifer and its compartments, and boundary terms. Let $\mathbf{H}_z$ and $\mathbf{H}_x$ be the columns '
              r'of $\mathbf{H}$ that act on $\mathbf{z}$ and on $\mathbf{x}$, let the prior covariance of '
              r'$\mathbf{z}_0$ be $\mathbf{C}_z=\mathbf{L}_z\mathbf{L}_z^{\top}$ with any factor $\mathbf{L}_z$ (the '
              r'covariance may be singular), and assume that $\mathbf{z}_0$ and $\mathbf{x}_0$ are independent a '
              r'priori. Two constants of the observation design enter:'))
    add(('eq', 'kappa', r'c_H=\big\|\boldsymbol{\Gamma}^{-1/2}\mathbf{H}_z\mathbf{M}_z^{-1/2}\big\|^2,\qquad '
                        r'\kappa=\frac{c_H}{\mathrm{e}^{2\lambda_1\Delta}-1} .'))
    add(('p', r'The constant $c_H$ is the largest information that one reading can carry about a unit of stored '
              r'water, and $\kappa$ sums it over an infinite record, discounted by the decay of the slowest mode. The '
              r'steady signature of a constant boundary term $x_i$ is the change of the readings that it causes once '
              r'the transients have died out,'))
    add(('eq', 'sig', r'\mathbf{g}_i=\mathbf{H}_z\boldsymbol{\mathcal{A}}^{-1}\mathbf{F}_z\mathbf{e}_i+'
                      r'\mathbf{H}_x\mathbf{e}_i .'))
    add(('stmt', 'Theorem 1 (what a record can learn).',
         r'(i) Record bound. For every length $n$ of the record,'))
    add(('eq', 'recbound', [r'\mathrm{Cov}(\mathbf{z}_0\mid\mathbf{Y})\succeq\mathbf{L}_z\big(\mathbf{I}+\mathbf{L}_z^{\top}'
                            r'\mathbf{I}_{\infty}\mathbf{L}_z\big)^{-1}\mathbf{L}_z^{\top}\succeq\mathbf{L}_z\big('
                            r'\mathbf{I}+\kappa\,\mathbf{L}_z^{\top}\mathbf{M}_z\mathbf{L}_z\big)^{-1}'
                            r'\mathbf{L}_z^{\top},',
                            r'\mathbf{I}_{\infty}=\sum_{k\ge1}\mathrm{e}^{\mathbf{A}^{\top}k\Delta}\mathbf{H}_z^{\top}'
                            r'\boldsymbol{\Gamma}^{-1}\mathbf{H}_z\mathrm{e}^{\mathbf{A}k\Delta}=\mathrm{e}^{\mathbf{A}^{\top}'
                            r'\Delta}\big(\mathbf{H}_z^{\top}\boldsymbol{\Gamma}^{-1}\mathbf{H}_z+\mathbf{I}_{\infty}\big)'
                            r'\mathrm{e}^{\mathbf{A}\Delta}\preceq\kappa\,\mathbf{M}_z .']))
    add(('stmt', '', r'(ii) Information clock. A reading at time $t$ carries about the amplitude $\alpha$ of an initial '
                     r'perturbation $\mathbf{z}_0=\alpha\mathbf{w}$ the information $\iota_{\mathbf{w}}(t)='
                     r'\|\boldsymbol{\Gamma}^{-1/2}\mathbf{H}_z\mathrm{e}^{\mathbf{A}t}\mathbf{w}\|^2\le c_H\,'
                     r'\mathrm{e}^{-2\lambda_1t}\|\mathbf{w}\|_M^2$. For an eigenvector $\boldsymbol{\varphi}_j$ of '
                     r'$\mathbf{A}$, $\iota_{\boldsymbol{\varphi}_j}(t)=\iota_{\boldsymbol{\varphi}_j}(0)\,'
                     r'\mathrm{e}^{-2\lambda_jt}$, and a record of $n$ readings collects the share '
                     r'$1-\mathrm{e}^{-2\lambda_jn\Delta}$ of the information that an infinite record would collect. '
                     r'The information horizon of the mode is $1/(2\lambda_j)$. (iii) Accumulation. Let $x_i$ be a '
                     r'constant boundary term whose steady signature is not a linear combination of the signatures of '
                     r'the other constant terms. Then there is a constant $c$, independent of $n$, with'))
    add(('eq', 'rate', r'\mathrm{Var}(x_i\mid\mathbf{y}_1,\dots,\mathbf{y}_n)\le\frac{c}{n} .'))
    add(('stmt', '', r'(iv) Aliasing. For any direction $\mathbf{w}$, $\mathrm{Var}(\mathbf{w}^{\top}\mathbf{X}_0\mid'
                     r'\mathbf{Y})=\mathbf{w}^{\top}\mathbf{P}_0\mathbf{w}$ if and only if $\mathbf{G}\mathbf{P}_0'
                     r'\mathbf{w}=\mathbf{0}$. In particular, two constant terms that are independent a priori, have '
                     r'the same prior variance, enter the model through the same column of $\mathbf{F}$ and are '
                     r'not read directly have a difference that no record learns.'))
    add(('proof', r'(i) Conditionally on $\mathbf{x}_0$ the record is $\mathbf{Y}=\mathbf{G}_z\mathbf{z}_0+'
                  r'\mathbf{G}_x\mathbf{x}_0+\boldsymbol{\xi}$, where the block $k$ of $\mathbf{G}_z$ is '
                  r'$\mathbf{H}_z\mathrm{e}^{\mathbf{A}k\Delta}$ because $\mathbf{x}$ does not depend on '
                  r'$\mathbf{z}$. Writing $\mathbf{z}_0=\mathbf{m}_z+\mathbf{L}_z\mathbf{u}$ with $\mathbf{u}\sim'
                  r'\mathcal{N}(\mathbf{0},\mathbf{I})$ gives $\mathrm{Cov}(\mathbf{z}_0\mid\mathbf{Y},\mathbf{x}_0)='
                  r'\mathbf{L}_z(\mathbf{I}+\mathbf{L}_z^{\top}\mathbf{G}_z^{\top}\mathbf{S}^{-1}\mathbf{G}_z'
                  r'\mathbf{L}_z)^{-1}\mathbf{L}_z^{\top}$. By the law of total variance, $\mathrm{Cov}(\mathbf{z}_0'
                  r'\mid\mathbf{Y})=\mathrm{Cov}(\mathbf{z}_0\mid\mathbf{Y},\mathbf{x}_0)+\mathrm{Cov}(\mathrm{E}'
                  r'[\mathbf{z}_0\mid\mathbf{Y},\mathbf{x}_0]\mid\mathbf{Y})$, and the second term is positive '
                  r'semi-definite. From $\mathbf{S}\succeq\mathrm{blockdiag}(\boldsymbol{\Gamma})$ follows '
                  r'$\mathbf{G}_z^{\top}\mathbf{S}^{-1}\mathbf{G}_z\preceq\sum_{k\le n}\mathrm{e}^{\mathbf{A}^{\top}'
                  r'k\Delta}\mathbf{H}_z^{\top}\boldsymbol{\Gamma}^{-1}\mathbf{H}_z\mathrm{e}^{\mathbf{A}k\Delta}'
                  r'\preceq\mathbf{I}_{\infty}$, and inversion reverses the order. The series for '
                  r'$\mathbf{I}_{\infty}$ converges because $\|\mathrm{e}^{\mathbf{A}t}\|_M=\mathrm{e}^{-\lambda_1t}$ '
                  r'(Lemma 1), and shifting its index gives the Stein equation, whose solution is unique since the '
                  r'spectral radius of $\mathrm{e}^{\mathbf{A}\Delta}$ is below one. Finally '
                  r'$\mathbf{w}^{\top}\mathbf{I}_{\infty}\mathbf{w}=\sum_k\iota_{\mathbf{w}}(k\Delta)\le c_H'
                  r'\|\mathbf{w}\|_M^2\sum_{k\ge1}\mathrm{e}^{-2\lambda_1k\Delta}=\kappa\|\mathbf{w}\|_M^2$ by part '
                  r'(ii). (ii) $\iota_{\mathbf{w}}(t)\le\|\boldsymbol{\Gamma}^{-1/2}\mathbf{H}_z\mathbf{M}_z^{-1/2}\|^2'
                  r'\|\mathbf{M}_z^{1/2}\mathrm{e}^{\mathbf{A}t}\mathbf{w}\|^2$ and Lemma 1 give the envelope; '
                  r'$\mathrm{e}^{\mathbf{A}t}\boldsymbol{\varphi}_j=\mathrm{e}^{-\lambda_jt}\boldsymbol{\varphi}_j$ '
                  r'gives the mode, and the share is a ratio of geometric sums. (iii) is proved in Appendix A. (iv) '
                  r'By Eq. [[post]] the variance falls short of the prior by $\mathbf{w}^{\top}\mathbf{P}_0'
                  r'\mathbf{G}^{\top}(\mathbf{G}\mathbf{P}_0\mathbf{G}^{\top}+\mathbf{S})^{-1}\mathbf{G}\mathbf{P}_0'
                  r'\mathbf{w}$, a quadratic form with a positive definite matrix in $\mathbf{G}\mathbf{P}_0\mathbf{w}$. '
                  r'Two such constants have equal columns of $\mathbf{G}$, and their difference $\mathbf{w}$ has '
                  r'$\mathbf{P}_0\mathbf{w}$ proportional to $\mathbf{w}$.'))
    add(('p', r'The theorem separates the two kinds of unknowns. Initial conditions are learnt from the readings '
              r'made before the aquifer forgets them; part (i) bounds what any record, however long, can learn, and '
              r'part (ii) dates the information. The bound uses only the errors of observation: anomalies of the '
              r'sea and of the recharge add noise that the bound ignores, so the posterior can stay well above it. '
              r'Boundary constants are learnt by the whole record at the rate $1/n$, unless their signature is '
              r'shared with other constants. Aliasing is the extreme case, and it is common: a uniform error of the '
              r'recharge and a uniform closure of the balance act on the heads through the same vector, and only '
              r'their sum can be learnt. By Corollary 1, the clay gives every cell a mode with a horizon of at least '
              r'$1/(2\max_ia_{1,i})$, so the legacy of the clay is learnt, if at all, over decades.'))

    add(('p', r'The posterior of Eq. [[post]] is exact for the linear-Gaussian model. In practice it is often '
              r'approximated by an ensemble smoother ' + cite('evensen2009', 'emerick2013') + r': members '
              r'$\mathbf{X}_0^{(i)}\sim\mathcal{N}(\mathbf{m}_0,\mathbf{P}_0)$ and $\boldsymbol{\xi}^{(i)}\sim'
              r'\mathcal{N}(\mathbf{0},\mathbf{S})$, $i=1,\dots,N$, are updated to $\mathbf{X}_a^{(i)}='
              r'\mathbf{X}_0^{(i)}+\mathbf{K}_N(\mathbf{Y}-\mathbf{G}\mathbf{X}_0^{(i)}-\boldsymbol{\xi}^{(i)})$, '
              r'where $\mathbf{K}_N=\mathbf{P}_N\mathbf{G}^{\top}(\mathbf{G}\mathbf{P}_N\mathbf{G}^{\top}+'
              r'\mathbf{S}_N)^{-1}$ is built from the sample covariances $\mathbf{P}_N$ of the members and '
              r'$\mathbf{S}_N$ of the perturbations. The next two statements justify using the ensemble for the '
              r'quantities of this paper.'))
    add(('stmt', 'Proposition 2 (the smoother converges).',
         r'As $N\to\infty$, the sample mean and the sample covariance of the updated members converge almost surely '
         r'to $\mathbf{m}$ and $\mathbf{C}$ of Eq. [[post]].'))
    add(('proof', r'By the strong law of large numbers $\mathbf{P}_N\to\mathbf{P}_0$, $\mathbf{S}_N\to\mathbf{S}$, the '
                  r'sample means of $\mathbf{X}_0^{(i)}$ and $\boldsymbol{\xi}^{(i)}$ tend to $\mathbf{m}_0$ and '
                  r'$\mathbf{0}$, and their sample cross-covariance tends to zero, almost surely. Matrix inversion is '
                  r'continuous at the positive definite $\mathbf{G}\mathbf{P}_0\mathbf{G}^{\top}+\mathbf{S}$, so '
                  r'$\mathbf{K}_N\to\mathbf{K}=\mathbf{P}_0\mathbf{G}^{\top}(\mathbf{G}\mathbf{P}_0\mathbf{G}^{\top}+'
                  r'\mathbf{S})^{-1}$. The update is affine in the members with the common gain $\mathbf{K}_N$; its '
                  r'sample mean therefore tends to $\mathbf{m}_0+\mathbf{K}(\mathbf{Y}-\mathbf{G}\mathbf{m}_0)='
                  r'\mathbf{m}$ and its sample covariance to $(\mathbf{I}-\mathbf{K}\mathbf{G})\mathbf{P}_0'
                  r'(\mathbf{I}-\mathbf{K}\mathbf{G})^{\top}+\mathbf{K}\mathbf{S}\mathbf{K}^{\top}=\mathbf{C}$. The '
                  r'argument is that of ' + cite_t('mandel2011') + ' for the filter.'))
    add(('stmt', 'Proposition 3 (constraints survive the update).',
         r'If every prior member satisfies $\mathbf{D}\mathbf{X}_0^{(i)}=\mathbf{d}$, every updated member does. '
         r'If $\mathbf{D}\mathbf{P}_0=\mathbf{0}$ and $\mathbf{D}\mathbf{m}_0=\mathbf{d}$, the exact posterior '
         r'satisfies $\mathbf{D}\mathbf{m}=\mathbf{d}$ and $\mathbf{D}\mathbf{C}=\mathbf{0}$.'))
    add(('proof', r'$\mathbf{D}(\mathbf{X}_0^{(i)}-\bar{\mathbf{X}}_0)=\mathbf{0}$ for every member, so '
                  r'$\mathbf{D}\mathbf{P}_N=\mathbf{0}$ and $\mathbf{D}\mathbf{K}_N=\mathbf{0}$; hence '
                  r'$\mathbf{D}\mathbf{X}_a^{(i)}=\mathbf{D}\mathbf{X}_0^{(i)}=\mathbf{d}$. The same steps apply to '
                  r'Eq. [[post]].'))
    add(('p', r'A compartment that starts in equilibrium with the aquifer, $\mathbf{h}_k(0)=\mathbf{h}(0)$, is such a '
              r'constraint. It is the natural prior for the fastest compartments, whose legacy has decayed, and '
              r'Proposition 3 shows that neither the exact posterior nor the ensemble breaks it.'))

    # ------------------------------------------------------------------------------------------- 5 Forget
    add(('h', '#. The filter forgets a wrong start <<forget>>'))
    add(('p', r'Long records are assimilated sequentially. Let two Kalman filters of the model share the matrices '
              r'$\boldsymbol{\Phi}$, $\mathbf{Q}$, $\mathbf{H}$ and $\boldsymbol{\Gamma}$ and the initial covariance '
              r'$\mathbf{P}_0\succ0$, but start from different means. Their covariances $\mathbf{P}_{k|k-1}$ and '
              r'$\mathbf{P}_k$ and their gains coincide, because they do not depend on the data, and the difference '
              r'$\mathbf{e}_k$ of their means obeys'))
    add(('eq', 'errrec', r'\mathbf{e}_k=(\mathbf{I}-\mathbf{K}_k\mathbf{H})\,\boldsymbol{\Phi}\,\mathbf{e}_{k-1}='
                         r'\mathbf{P}_k\mathbf{P}_{k|k-1}^{-1}\boldsymbol{\Phi}\,\mathbf{e}_{k-1},\qquad '
                         r'\mathbf{P}_{k|k-1}=\boldsymbol{\Phi}\mathbf{P}_{k-1}\boldsymbol{\Phi}^{\top}+\mathbf{Q} .'))
    add(('stmt', 'Theorem 2 (forgetting).',
         r'(i) $V_k=\mathbf{e}_k^{\top}\mathbf{P}_k^{-1}\mathbf{e}_k$ never increases. (ii) If $\mathbf{Q}\succeq q'
         r'\mathbf{I}$ and $\mathbf{P}_{k-1}\preceq\bar p\,\mathbf{I}$, then $V_k\le V_{k-1}/(1+\epsilon)$ with '
         r'$\epsilon=q/(\|\boldsymbol{\Phi}\|^2\bar p)$. (iii) If the truth carries a source $\boldsymbol{\delta}_k$ '
         r'per step that the model lacks, the extra error $\mathbf{D}_k$ of the filter mean obeys '
         r'$\mathbf{D}_k=\mathbf{P}_k\mathbf{P}_{k|k-1}^{-1}(\boldsymbol{\Phi}\mathbf{D}_{k-1}+'
         r'\boldsymbol{\delta}_k)$ and, under the conditions of (ii),'))
    add(('eq', 'supD', r'\sup_k\|\mathbf{D}_k\|_{\mathbf{P}_k^{-1}}\le\|\mathbf{D}_0\|_{\mathbf{P}_0^{-1}}+'
                       r'\frac{\sup_k\|\boldsymbol{\delta}_k\|/\sqrt{q}}{1-(1+\epsilon)^{-1/2}},\qquad '
                       r'\|\mathbf{u}\|_{\mathbf{P}^{-1}}^2=\mathbf{u}^{\top}\mathbf{P}^{-1}\mathbf{u} .'))
    add(('proof', r'The identity $\mathbf{I}-\mathbf{K}_k\mathbf{H}=\mathbf{P}_k\mathbf{P}_{k|k-1}^{-1}$ is the '
                  r'information form of the update, $\mathbf{P}_k^{-1}=\mathbf{P}_{k|k-1}^{-1}+\mathbf{H}^{\top}'
                  r'\boldsymbol{\Gamma}^{-1}\mathbf{H}$, which also shows $\mathbf{P}_k\preceq\mathbf{P}_{k|k-1}$. '
                  r'With $\mathbf{f}=\boldsymbol{\Phi}\mathbf{e}_{k-1}$, $V_k=\mathbf{f}^{\top}\mathbf{P}_{k|k-1}^{-1}'
                  r'\mathbf{P}_k\mathbf{P}_{k|k-1}^{-1}\mathbf{f}\le\mathbf{f}^{\top}\mathbf{P}_{k|k-1}^{-1}\mathbf{f}$. '
                  r'Since $\mathbf{P}_{k|k-1}\succeq\boldsymbol{\Phi}\mathbf{P}_{k-1}\boldsymbol{\Phi}^{\top}$ and '
                  r'$\boldsymbol{\Phi}$, a matrix exponential, is invertible, $\mathbf{f}^{\top}'
                  r'\mathbf{P}_{k|k-1}^{-1}\mathbf{f}\le\mathbf{e}_{k-1}^{\top}\mathbf{P}_{k-1}^{-1}\mathbf{e}_{k-1}'
                  r'=V_{k-1}$, which is (i). Under (ii), $\boldsymbol{\Phi}\mathbf{P}_{k-1}\boldsymbol{\Phi}^{\top}'
                  r'\preceq\|\boldsymbol{\Phi}\|^2\bar p\,\mathbf{I}$, so $\mathbf{P}_{k|k-1}\succeq(1+\epsilon)\,'
                  r'\boldsymbol{\Phi}\mathbf{P}_{k-1}\boldsymbol{\Phi}^{\top}$ and the last step gains the factor '
                  r'$(1+\epsilon)^{-1}$. For (iii), the same estimate gives $\|\mathbf{P}_k\mathbf{P}_{k|k-1}^{-1}'
                  r'\boldsymbol{\Phi}\mathbf{D}_{k-1}\|_{\mathbf{P}_k^{-1}}\le(1+\epsilon)^{-1/2}\|\mathbf{D}_{k-1}'
                  r'\|_{\mathbf{P}_{k-1}^{-1}}$, and $\|\mathbf{P}_k\mathbf{P}_{k|k-1}^{-1}\boldsymbol{\delta}_k'
                  r'\|_{\mathbf{P}_k^{-1}}^2\le\boldsymbol{\delta}_k^{\top}\mathbf{P}_{k|k-1}^{-1}'
                  r'\boldsymbol{\delta}_k\le\|\boldsymbol{\delta}_k\|^2/q$. The triangle inequality and a geometric '
                  r'sum give Eq. [[supD]].'))
    add(('p', r'Part (i) is a Lyapunov function in the sense of ' + cite_t('deyst1968') + r' and needs neither '
              r'detectability nor process noise; parts (ii) and (iii) need process noise, as in the classical '
              r'results ' + cite('anderson1981', 'anderson1979') + r'. The constant components of $\mathbf{x}$ '
              r'carry no process noise, so the factor $1+\epsilon$ is close to one and the forgetting of a wrong '
              r'start is only as fast as these components are learnt: by Theorem 1(iii), like $1/n$. The bound '
              r'(iii) is honest but loose. Its message is qualitative: a missing source does not make the filter '
              r'diverge. It does something less visible, which the next section quantifies: the filter stays close '
              r'to the data and moves the missing source into the unknowns it carries, with intervals that no '
              r'longer cover the truth.'))
    return B
