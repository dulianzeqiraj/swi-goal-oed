"""MIRAGE-GO article, part C: deception, the price of honesty, design, and the procedure (Sections 6 and 7).
Statements and proofs only; the numbers of the experiments are in part D."""
from math import erf, sqrt

from mirage_common import cite, cite_t, pc

Z90 = 1.6448536269514722


def ncdf(x):
    return 0.5 * (1 + erf(x / sqrt(2)))


def coverage(rho, beta=0.0, z=Z90):
    """Coverage of the reported interval (Theorem 3)."""
    sd = sqrt(1 + rho ** 2)
    return ncdf((z - beta) / sd) - ncdf((-z - beta) / sd)


def cov(rho):
    return pc(coverage(rho), 1 if coverage(rho) > 0.8 else 0)


def part(R, s):
    B = []
    add = B.append

    # ------------------------------------------------------------------------------------------- 6 Deception
    add(('h', '#. When the estimate deceives <<deceive>>'))
    add(('h2', '#.#. The law of the standardized error'))
    add(('p', r'Split the initial state into the part $\mathbf{b}$ that an analyst carries and a part '
              r'$\boldsymbol{\theta}\in\mathbb{R}^p$ that the analyst leaves out: a closure, a legacy, an inflow. The '
              r'record is'))
    add(('eq', 'split', r'\mathbf{Y}=\mathbf{G}_b\,\mathbf{b}+\mathbf{G}_{\theta}\,\boldsymbol{\theta}+'
                        r'\boldsymbol{\xi},\qquad \mathbf{b}\sim\mathcal{N}(\mathbf{m}_b,\mathbf{C}_b),\qquad '
                        r'\boldsymbol{\theta}\sim\mathcal{N}(\mathbf{m}_{\theta},\mathbf{C}_{\theta}),'))
    add(('p', r'with $\mathbf{b}$, $\boldsymbol{\theta}$ and $\boldsymbol{\xi}$ independent. The reduced analyst '
              r'uses the model without $\boldsymbol{\theta}$ and reports'))
    add(('eq', 'gain', [r'\hat{\mathbf{b}}=\mathbf{m}_b+\mathbf{K}(\mathbf{Y}-\mathbf{G}_b\mathbf{m}_b),\qquad '
                        r'\mathbf{K}=\mathbf{C}_b\mathbf{G}_b^{\top}(\mathbf{G}_b\mathbf{C}_b\mathbf{G}_b^{\top}+'
                        r'\mathbf{S})^{-1},',
                        r'\mathbf{C}^{(0)}=\mathbf{C}_b-\mathbf{K}\mathbf{G}_b\mathbf{C}_b,\qquad '
                        r'\hat\gamma=\mathbf{v}^{\top}\hat{\mathbf{b}},\qquad \sigma_r^2=\mathbf{v}^{\top}\mathbf{C}^{(0)}'
                        r'\mathbf{v} .']))
    add(('p', r'Here $\sigma_r$ is the reported standard deviation of the goal $\gamma=\mathbf{v}^{\top}\mathbf{b}$. '
              r'Define the deception index $\rho\ge0$ and the standardized bias $\beta$ of the goal by'))
    add(('eq', 'rho', r'\rho^2=\frac{\mathbf{v}^{\top}\mathbf{K}\mathbf{G}_{\theta}\mathbf{C}_{\theta}'
                      r'\mathbf{G}_{\theta}^{\top}\mathbf{K}^{\top}\mathbf{v}}{\sigma_r^2},\qquad '
                      r'\beta=\frac{\mathbf{v}^{\top}\mathbf{K}\mathbf{G}_{\theta}\mathbf{m}_{\theta}}{\sigma_r} .'))
    add(('stmt', 'Theorem 3 (law of the standardized error).',
         r'Under the full model [[split]], the standardized error $Z=(\hat\gamma-\gamma)/\sigma_r$ of the reduced '
         r'analyst is Gaussian with mean $\beta$ and variance $1+\rho^2$. The reported interval '
         r'$\hat\gamma\pm z_{\alpha/2}\sigma_r$ contains the goal with probability'))
    add(('eq', 'cover', r'c_{\alpha}=\Phi\Big(\frac{z_{\alpha/2}-\beta}{\sqrt{1+\rho^2}}\Big)-\Phi\Big(\frac{-z_{\alpha/2}'
                        r'-\beta}{\sqrt{1+\rho^2}}\Big),\qquad \mathrm{E}\,Z^2=1+\rho^2+\beta^2 ,'))
    add(('stmt', '', r'where $\Phi$ is the standard normal distribution function and $z_{\alpha/2}$ its upper '
                     r'$\alpha/2$ quantile. The quantities $\rho$, $\beta$ and $c_{\alpha}$ depend on the design, the '
                     r'priors and the goal, and not on the data.'))
    add(('proof', r'Inserting [[split]] into [[gain]], $\hat{\mathbf{b}}-\mathbf{b}=(\mathbf{I}-\mathbf{K}\mathbf{G}_b)'
                  r'(\mathbf{m}_b-\mathbf{b})+\mathbf{K}\boldsymbol{\xi}+\mathbf{K}\mathbf{G}_{\theta}'
                  r'\boldsymbol{\theta}$. The first two terms are the error that the analyst would make if the '
                  r'reduced model were true; they are Gaussian with mean zero and covariance $(\mathbf{I}-\mathbf{K}'
                  r'\mathbf{G}_b)\mathbf{C}_b(\mathbf{I}-\mathbf{K}\mathbf{G}_b)^{\top}+\mathbf{K}\mathbf{S}'
                  r'\mathbf{K}^{\top}=\mathbf{C}^{(0)}$, the Joseph form of the covariance with the optimal gain. '
                  r'The third term is independent of them and Gaussian with mean $\mathbf{K}\mathbf{G}_{\theta}'
                  r'\mathbf{m}_{\theta}$ and covariance $\mathbf{K}\mathbf{G}_{\theta}\mathbf{C}_{\theta}'
                  r'\mathbf{G}_{\theta}^{\top}\mathbf{K}^{\top}$. Projecting on $\mathbf{v}$ and dividing by '
                  r'$\sigma_r$ gives the law of $Z$, and [[cover]] is $P(|Z|\le z_{\alpha/2})$.'))
    add(('p', r'The theorem makes the heuristic of filter divergence ' +
              cite('heffes1966', 'fitzgerald1971') + r' exact and goal-specific. The index $\rho$ is the ratio of '
              r'the spread that the omission adds to the estimate of the goal to the spread that the analyst '
              r'reports. With $\beta=0$, the nominal 90% interval still covers ' + cov(0.3) + r' at $\rho=0.3$, '
              r'but ' + cov(1) + r' at $\rho=1$, ' + cov(3) + r' at $\rho=3$ and ' + cov(10) + r' at $\rho=10$. '
              r'Since $\rho$ is known before any data, an analyst '
              r'can decide which omissions are harmless for which goal. A goal with $\mathbf{G}_{\theta}^{\top}'
              r'\mathbf{K}^{\top}\mathbf{v}=\mathbf{0}$ has $\rho=\beta=0$ and is immune to the omission, however '
              r'large it is.'))
    add(('stmt', 'Corollary 2 (dilution by a direct reading).',
         r'Add to the record a direct reading of the goal with error variance $\sigma_d^2$, independent of the '
         r'rest. The reduced analyst then has'))
    add(('eq', 'dilute', r'(\rho_{\mathrm{new}},\beta_{\mathrm{new}})=(\rho,\beta)\,\frac{\sigma_d}{\sqrt{\sigma_d^2+'
                         r'\sigma_r^2}},\qquad \sigma_{r,\mathrm{new}}^2=\frac{\sigma_r^2\sigma_d^2}{\sigma_r^2+'
                         r'\sigma_d^2},'))
    add(('stmt', '', r'so the reading brings $\rho$ below one only if $\sigma_d<\sigma_r/\sqrt{\rho^2-1}$, that is, '
                     r'roughly if it is more precise than $\sigma_r/\rho$.'))
    add(('proof', r'A reading of the goal itself changes the estimate of the goal by a scalar update: '
                  r'$\hat\gamma_{\mathrm{new}}=(\sigma_d^2\hat\gamma+\sigma_r^2\gamma_d)/(\sigma_r^2+\sigma_d^2)$. '
                  r'The part of the error that comes from $\boldsymbol{\theta}$ is multiplied by $\sigma_d^2/(\sigma_r^2+'
                  r'\sigma_d^2)$, while the reported standard deviation is multiplied by $\sigma_d/(\sigma_r^2+'
                  r'\sigma_d^2)^{1/2}$.'))
    add(('p', r'In terms of information, $\rho^2$ is multiplied by $J_r/(J_r+J_d)$, with $J=1/\sigma^2$: a deceived '
              r'goal must be measured with an information comparable to $\rho^2$ times the information the record '
              r'already holds before its interval becomes honest. A meter of unlicensed abstraction is such a '
              r'reading, and it is usually too coarse.'))
    add(('stmt', 'Proposition 4 (deception spectrum).',
         r'Let the goals range over the columns of a matrix $\mathbf{W}$, $\mathbf{v}=\mathbf{W}\mathbf{c}$, with '
         r'$\mathbf{C}_W=\mathbf{W}^{\top}\mathbf{C}^{(0)}\mathbf{W}\succ0$, and let $\mathbf{B}=\mathbf{W}^{\top}'
         r'\mathbf{K}\mathbf{G}_{\theta}\mathbf{C}_{\theta}\mathbf{G}_{\theta}^{\top}\mathbf{K}^{\top}\mathbf{W}$. '
         r'(a) $\sup_{\mathbf{c}\ne\mathbf{0}}\rho^2(\mathbf{W}\mathbf{c})$ is the largest eigenvalue of the pencil '
         r'$(\mathbf{B},\mathbf{C}_W)$ and is attained at its eigenvector. (b) The pencil has at most $p$ positive '
         r'eigenvalues, and the goals with $\mathbf{G}_{\theta}^{\top}\mathbf{K}^{\top}\mathbf{W}\mathbf{c}='
         r'\mathbf{0}$ form a subspace of codimension at most $p$ on which $\rho=\beta=0$.'))
    add(('proof', r'$\rho^2(\mathbf{W}\mathbf{c})=\mathbf{c}^{\top}\mathbf{B}\mathbf{c}/\mathbf{c}^{\top}\mathbf{C}_W'
                  r'\mathbf{c}$ is a generalized Rayleigh quotient ' + cite('horn2012') + r', which gives (a). The '
                  r'matrix $\mathbf{B}$ is a product through $\mathbb{R}^p$, so its rank is at most $p$, and its null '
                  r'space is the kernel of $\mathbf{G}_{\theta}^{\top}\mathbf{K}^{\top}\mathbf{W}$ when '
                  r'$\mathbf{C}_{\theta}\succ0$. On that kernel the numerators of $\rho$ and $\beta$ vanish.'))
    add(('p', r'The spectrum answers the question of which goal deceives most, and how many goals deceive at all: '
              r'no more independent goals than there are omitted terms. Its leading eigenvector is the worst goal. '
              r'The immune subspace is large, but goals of interest are rarely in it by chance.'))
    add(('p', r'The last statement of this subsection concerns the length of the record. Write '
              r'$\mathbf{S}=\mathbf{T}\mathbf{T}^{\top}$ with $\mathbf{T}$ block lower triangular, so that '
              r'$\mathbf{T}^{-1}\mathbf{Y}$ is the sequence of whitened innovations of the reduced model, and '
              r'split $\mathbf{u}=\mathbf{T}^{\top}\mathbf{K}^{\top}\mathbf{v}$ and $\mathbf{w}=\mathbf{T}^{-1}'
              r'\mathbf{G}_{\theta}$ into the blocks of the $n$ reading times. Then $\mathbf{v}^{\top}\mathbf{K}'
              r'\mathbf{G}_{\theta}=\sum_{k=1}^{n}\mathbf{u}_k^{\top}\mathbf{w}_k$: $\mathbf{u}_k$ is the weight '
              r'that the estimate of the goal gives to the innovation at time $k$, and $\mathbf{w}_k$ is the '
              r'innovation that the omitted term causes there. For a scalar $\theta$ with prior variance '
              r'$c_{\theta}$, $\rho^2=c_{\theta}(\sum_k\mathbf{u}_k^{\top}\mathbf{w}_k)^2/\sigma_r^2$.'))
    add(('stmt', 'Corollary 3 (transient against persistent omissions).',
         r'Suppose the weights are spread over the record, $n\|\mathbf{u}_k\|\le U$ for all $k\le n$, and the '
         r'reported variance falls no faster than $1/n$, $n\sigma_r^2\ge\underline{\sigma}^2$. (a) If the omission is '
         r'transient, $\sum_{k\ge1}\|\mathbf{w}_k\|\le W_1<\infty$, then $\rho^2\le c_{\theta}U^2W_1^2/'
         r'(\underline{\sigma}^2n)$. (b) If it is persistent, $|\sum_{k\le n}\mathbf{u}_k^{\top}\mathbf{w}_k|\ge'
         r'\mu_0>0$ for all $n$, and $\sigma_r^2\le\bar\sigma^2/n$, then $\rho^2\ge c_{\theta}\mu_0^2n/\bar\sigma^2$.'))
    add(('proof', r'(a) $|\sum_k\mathbf{u}_k^{\top}\mathbf{w}_k|\le\max_k\|\mathbf{u}_k\|\sum_k\|\mathbf{w}_k\|\le '
                  r'UW_1/n$; square and divide by $\sigma_r^2\ge\underline{\sigma}^2/n$. (b) Divide '
                  r'$c_{\theta}\mu_0^2$ by $\sigma_r^2\le\bar\sigma^2/n$.'))
    add(('p', r'The conditions hold for a constant boundary term learnt at the rate of Theorem 1(iii): its estimate '
              r'is close to an average of the record. A legacy of the clay decays geometrically, so its innovations '
              r'are summable and the deception it causes in such a goal fades like $1/n$, after a rise while the '
              r'legacy is still visible. A closure keeps acting, its innovations do not vanish, and the deception '
              r'grows like $n$: the estimate converges to a wrong value while its reported variance goes to zero. '
              r'A longer record cures the first kind of omission and worsens the second.'))

    add(('h2', '#.#. The price of honesty'))
    add(('p', r'The honest analyst carries $\boldsymbol{\theta}$ as an unknown. With invertible prior covariances '
              r'(a singular prior is handled on its range), write the record and the priors as one whitened system '
              r'with the blocks'))
    add(('eq', 'whiten', r'\hat{\mathbf{G}}_b=\begin{pmatrix}\mathbf{T}^{-1}\mathbf{G}_b\\ \mathbf{C}_b^{-1/2}\\ '
                         r'\mathbf{0}\end{pmatrix},\qquad \hat{\mathbf{G}}_{\theta}=\begin{pmatrix}\mathbf{T}^{-1}'
                         r'\mathbf{G}_{\theta}\\ \mathbf{0}\\ \mathbf{C}_{\theta}^{-1/2}\end{pmatrix},\qquad '
                         r'\mathbf{C}^{(0)}=(\hat{\mathbf{G}}_b^{\top}\hat{\mathbf{G}}_b)^{-1},\qquad '
                         r'\mathbf{C}^{(\theta)}=\big(\hat{\mathbf{G}}_b^{\top}(\mathbf{I}-\mathbf{P}_{\theta})'
                         r'\hat{\mathbf{G}}_b\big)^{-1},'))
    add(('p', r'where $\mathbf{P}_{\theta}$ is the orthogonal projector on the range of $\hat{\mathbf{G}}_{\theta}$. '
              r'The prior rows enter as data rows. $\mathbf{C}^{(0)}$ is the posterior covariance of the reduced '
              r'analyst and $\mathbf{C}^{(\theta)}$, the Schur complement of the joint precision, is the marginal '
              r'posterior covariance of $\mathbf{b}$ for the honest analyst. The price of honesty for a goal is '
              r'$\Pi(\mathbf{v})=\mathbf{v}^{\top}\mathbf{C}^{(\theta)}\mathbf{v}/\mathbf{v}^{\top}\mathbf{C}^{(0)}'
              r'\mathbf{v}$, the factor by which the honest variance exceeds the reported one.'))
    add(('stmt', 'Theorem 4 (price of honesty).',
         r'Let $0<\vartheta_1\le\dots\le\vartheta_r$, $r=\min(\dim\mathbf{b},p)$, be the principal angles between '
         r'the ranges of $\hat{\mathbf{G}}_b$ and $\hat{\mathbf{G}}_{\theta}$. The eigenvalues of the pencil '
         r'$(\mathbf{C}^{(\theta)},\mathbf{C}^{(0)})$ are $1/\sin^2\vartheta_1,\dots,1/\sin^2\vartheta_r$ and, '
         r'with the remaining multiplicity, 1. Hence'))
    add(('eq', 'price', r'1\le\Pi(\mathbf{v})\le\frac{1}{\sin^2\vartheta_1}\qquad\text{for every goal }\mathbf{v} ,'))
    add(('stmt', '', r'and the honest interval has exact coverage under the full model.'))
    add(('proof', r'Let $\hat{\mathbf{G}}_b=\mathbf{Q}_b\mathbf{R}$ and $\hat{\mathbf{G}}_{\theta}=\mathbf{Q}_{\theta}'
                  r'\mathbf{R}_{\theta}$ be thin QR factorizations; both have full column rank because of the prior '
                  r'rows. Then $\mathbf{C}^{(0)}=\mathbf{R}^{-1}\mathbf{R}^{-\top}$ and $\mathbf{C}^{(\theta)}='
                  r'\mathbf{R}^{-1}(\mathbf{I}-\mathbf{Q}_b^{\top}\mathbf{Q}_{\theta}\mathbf{Q}_{\theta}^{\top}'
                  r'\mathbf{Q}_b)^{-1}\mathbf{R}^{-\top}$. The singular values of $\mathbf{Q}_b^{\top}'
                  r'\mathbf{Q}_{\theta}$ are the cosines of the principal angles ' + cite('bjorck1973') + r', so the '
                  r'eigenvalues of $\mathbf{I}-\mathbf{Q}_b^{\top}\mathbf{Q}_{\theta}\mathbf{Q}_{\theta}^{\top}'
                  r'\mathbf{Q}_b$ are $\sin^2\vartheta_k$ and ones. The pencil $(\mathbf{C}^{(\theta)},\mathbf{C}^{(0)})$ '
                  r'is congruent to $((\mathbf{I}-\mathbf{Q}_b^{\top}\mathbf{Q}_{\theta}\mathbf{Q}_{\theta}^{\top}'
                  r'\mathbf{Q}_b)^{-1},\mathbf{I})$ through $\mathbf{R}^{-1}$, which gives the eigenvalues, and '
                  r'$\Pi(\mathbf{v})$ is its Rayleigh quotient. A vector in both ranges has a zero block '
                  r'$\mathbf{C}_b^{-1/2}\mathbf{b}$, hence $\mathbf{b}=\mathbf{0}$, so the ranges meet only at zero '
                  r'and $\vartheta_1>0$. The honest posterior is the exact posterior of the full model.'))
    add(('stmt', 'Corollary 4 (one carried and one omitted term).',
         r'Let $b$ and $\theta$ be scalars, the prior of $b$ flat and that of $\theta$ of variance $c_{\theta}$. With '
         r'the whitened signatures $\mathbf{g}_b=\mathbf{T}^{-1}\mathbf{G}_b$ and $\mathbf{g}_{\theta}='
         r'\mathbf{T}^{-1}\mathbf{G}_{\theta}$, the angle $\cos\vartheta=|\mathbf{g}_b^{\top}\mathbf{g}_{\theta}|/'
         r'(\|\mathbf{g}_b\|\|\mathbf{g}_{\theta}\|)$ and the signal-to-noise ratio $\mathrm{SNR}=c_{\theta}'
         r'\|\mathbf{g}_{\theta}\|^2$ of the omitted term,'))
    add(('eq', 'cor4', r'\rho^2=\cos^2\vartheta\;\mathrm{SNR},\qquad \Pi=\Big(1-\cos^2\vartheta\,'
                       r'\frac{\mathrm{SNR}}{1+\mathrm{SNR}}\Big)^{-1}\le\frac{1}{\sin^2\vartheta},\qquad '
                       r'\frac{1}{\Pi}+\frac{\rho^2}{1+\mathrm{SNR}}=1 .'))
    add(('proof', r'With a flat prior the reduced estimate is $\hat b=\mathbf{g}_b^{\top}\mathbf{T}^{-1}\mathbf{Y}/'
                  r'\|\mathbf{g}_b\|^2$, with $\sigma_r^2=1/\|\mathbf{g}_b\|^2$ and the error part $(\mathbf{g}_b^{\top}'
                  r'\mathbf{g}_{\theta}/\|\mathbf{g}_b\|^2)\,\theta$, which gives $\rho^2$. The honest precision of $b$ '
                  r'is $\|\mathbf{g}_b\|^2-(\mathbf{g}_b^{\top}\mathbf{g}_{\theta})^2/(\|\mathbf{g}_{\theta}\|^2+'
                  r'1/c_{\theta})$, which gives $\Pi$, and the identity follows by substitution.'))
    add(('p', r'The identity shows the trade between the two analysts. For a persistent omission the SNR grows with '
              r'the record and the angle settles, so the deception grows like $n$, while the price of honesty '
              r'saturates at $1/\sin^2\vartheta$. Carrying an omitted term whose signature is nearly parallel to '
              r'that of the goal is expensive, but leaving it out is then also the most deceptive choice. The angle '
              r'here is that of Theorem 4 for the data rows alone; with the prior row of $\theta$ the angle of '
              r'Theorem 4 satisfies $\cos^2=\cos^2\vartheta\,\mathrm{SNR}/(1+\mathrm{SNR})$, and $\Pi$ equals '
              r'its $1/\sin^2$. The last statement bounds the price by the deception in general.'))
    add(('stmt', 'Corollary 5 (honesty never costs more than the deception it removes).',
         r'Let $\sigma_h^2=\mathbf{v}^{\top}\mathbf{C}^{(\theta)}\mathbf{v}$ be the honest variance of the goal and '
         r'$\sigma_r^2(1+\rho^2+\beta^2)$ the mean squared error of the reduced estimate. Then'))
    add(('eq', 'sandwich', r'\sigma_r^2\le\sigma_h^2\le\sigma_r^2\,(1+\rho^2+\beta^2),\qquad\text{that is}\qquad '
                           r'1\le\Pi\le1+\rho^2+\beta^2 .'))
    add(('proof', r'The left inequality is Theorem 4. Under the full model the honest posterior mean is the Bayes '
                  r'estimator of $\gamma$, and its mean squared error $\sigma_h^2$ is the smallest of all estimators '
                  r'that use the record; the reduced estimate is one of them, with the mean squared error of '
                  r'Theorem 3.'))

    add(('p', r'Theorem 3 gives the deception before the data. One may ask whether the data would reveal it '
              r'afterwards, through the residuals of the reduced analyst. The next statement answers in the whitened '
              r'system of Eq. [[whiten]]. Let $\hat{\mathbf{G}}_{\theta}^{\prime}$ be $\hat{\mathbf{G}}_{\theta}$ with '
              r'its prior rows set to zero, the signature of the omitted terms in the data alone, and let '
              r'$\mathbf{P}_b$ be the orthogonal projector on the range of $\hat{\mathbf{G}}_b$. The reduced analyst '
              r'has the whitened data $\hat{\mathbf{y}}=(\mathbf{T}^{-1}\mathbf{Y},\,\mathbf{C}_b^{-1/2}\mathbf{m}_b,'
              r'\,\mathbf{0})$, the estimate $\hat{\mathbf{b}}=\mathbf{C}^{(0)}\hat{\mathbf{G}}_b^{\top}'
              r'\hat{\mathbf{y}}$ and the whitened residual $\hat{\mathbf{r}}=(\mathbf{I}-\mathbf{P}_b)'
              r'\hat{\mathbf{y}}$, which contains the misfit of the data and that of the prior.'))
    add(('stmt', 'Proposition 5 (what the residuals see).',
         r'Let the omitted terms have the law $\mathcal{N}(\mathbf{0},\mathbf{C}_{\theta})$. (a) The error of '
         r'$\hat{\mathbf{b}}$ caused by $\boldsymbol{\theta}$ is $\mathbf{C}^{(0)}\hat{\mathbf{G}}_b^{\top}'
         r'\mathbf{P}_b\hat{\mathbf{G}}_{\theta}^{\prime}\boldsymbol{\theta}$: the deception of every goal depends '
         r'on the omitted signal only through its projection on the range of $\hat{\mathbf{G}}_b$. (b) The '
         r'residual is $\hat{\mathbf{r}}=(\mathbf{I}-\mathbf{P}_b)(\hat{\mathbf{e}}+\hat{\mathbf{G}}_{\theta}^{\prime}'
         r'\boldsymbol{\theta})$, where $\hat{\mathbf{e}}$ is the whitened error of the data and of the prior: it '
         r'depends on the omitted signal only through the orthogonal part, and its expected squared norm grows '
         r'by exactly'))
    add(('eq', 'resid', r'\mathrm{E}\|\hat{\mathbf{r}}\|^2-\mathrm{E}\|\hat{\mathbf{r}}_0\|^2=\mathrm{tr}\big((\mathbf{I}-'
                        r'\mathbf{P}_b)\,\hat{\mathbf{G}}_{\theta}^{\prime}\mathbf{C}_{\theta}\hat{\mathbf{G}}_{\theta}'
                        r'^{\prime\top}\big) ,'))
    add(('stmt', '', r'where $\hat{\mathbf{r}}_0$ is the residual without the omission.'))
    add(('proof', r'Write $\hat{\mathbf{y}}=\hat{\mathbf{G}}_b\mathbf{b}+\hat{\mathbf{e}}+\hat{\mathbf{G}}_{\theta}'
                  r'^{\prime}\boldsymbol{\theta}$. The first block of $\hat{\mathbf{e}}$ is $\mathbf{T}^{-1}$ times '
                  r'the noise of the record, the second is $\mathbf{C}_b^{-1/2}(\mathbf{m}_b-\mathbf{b})$ and the third '
                  r'is zero; the first two are independent standard normal vectors, independent of '
                  r'$\boldsymbol{\theta}$. Since $\hat{\mathbf{b}}$ solves the normal equations, $\hat{\mathbf{b}}-'
                  r'\mathbf{b}=\mathbf{C}^{(0)}\hat{\mathbf{G}}_b^{\top}(\hat{\mathbf{e}}+\hat{\mathbf{G}}_{\theta}'
                  r'^{\prime}\boldsymbol{\theta})$, and $\hat{\mathbf{G}}_b^{\top}=\hat{\mathbf{G}}_b^{\top}'
                  r'\mathbf{P}_b$ gives (a). Since $(\mathbf{I}-\mathbf{P}_b)\hat{\mathbf{G}}_b=\mathbf{0}$, the '
                  r'residual is as stated. Its expected squared norm is $\mathrm{E}\|(\mathbf{I}-\mathbf{P}_b)'
                  r'\hat{\mathbf{e}}\|^2+\mathrm{tr}\big((\mathbf{I}-\mathbf{P}_b)\hat{\mathbf{G}}_{\theta}^{\prime}'
                  r'\mathbf{C}_{\theta}\hat{\mathbf{G}}_{\theta}^{\prime\top}(\mathbf{I}-\mathbf{P}_b)\big)$, the '
                  r'cross term vanishing because $\boldsymbol{\theta}$ has mean zero and is independent of '
                  r'$\hat{\mathbf{e}}$; the projector is symmetric and idempotent, which gives Eq. [[resid]].'))
    add(('p', r'The proposition separates deception from detectability. A residual test, such as a test of the '
              r'consistency of the innovations, measures the orthogonal part of the omitted signal; the deception '
              r'index measures the projected part. When the signature of the omitted terms is nearly parallel to '
              r'that of the carried ones, most of the omitted signal moves the estimate and little reaches the '
              r'residual, so the estimate can be strongly deceived while a residual test has little power. The last '
              r'statement reads the price of honesty in the same terms.'))
    add(('stmt', 'Corollary 6 (the price is confounding).',
         r'For a goal $\gamma=\mathbf{v}^{\top}\mathbf{b}$, let $R^2=\mathrm{Cov}(\gamma,\boldsymbol{\theta}\mid'
         r'\mathbf{Y})\,\mathrm{Cov}(\boldsymbol{\theta}\mid\mathbf{Y})^{-1}\mathrm{Cov}(\boldsymbol{\theta},'
         r'\gamma\mid\mathbf{Y})/\sigma_h^2$ be the share of its honest posterior variance explained by the '
         r'omitted terms. Then'))
    add(('eq', 'confound', r'\Pi(\mathbf{v})=\frac{1}{1-R^2},\qquad R^2\le\cos^2\vartheta_1 .'))
    add(('proof', r'The joint posterior of $(\mathbf{b},\boldsymbol{\theta})$ is Gaussian, and its precision block '
                  r'for $\mathbf{b}$ is $\hat{\mathbf{G}}_b^{\top}\hat{\mathbf{G}}_b$; hence $\mathbf{C}^{(0)}='
                  r'\mathrm{Cov}(\mathbf{b}\mid\mathbf{Y},\boldsymbol{\theta})$ whatever the value of '
                  r'$\boldsymbol{\theta}$, in particular for the value zero that the reduced analyst assumes. By the '
                  r'conditioning formula, $\sigma_r^2=\mathrm{Var}(\gamma\mid\mathbf{Y},\boldsymbol{\theta})='
                  r'\sigma_h^2-\mathrm{Cov}(\gamma,\boldsymbol{\theta}\mid\mathbf{Y})\,\mathrm{Cov}(\boldsymbol{\theta}'
                  r'\mid\mathbf{Y})^{-1}\mathrm{Cov}(\boldsymbol{\theta},\gamma\mid\mathbf{Y})=\sigma_h^2(1-R^2)$, '
                  r'which is the identity. The bound is Theorem 4.'))
    add(('p', r'A large price therefore means that the goal and the omitted terms are confounded in the honest '
              r'posterior; it does not mean that the data are poor. It also says what would lower the price: a '
              r'measurement that breaks the confounding, not one that only sharpens the goal or the omitted terms '
              r'one at a time.'))

    add(('h2', '#.#. Design that is not deceived <<design>>'))
    add(('p', r'A candidate measurement changes $\mathbf{K}$, $\sigma_r$, $\rho$, $\beta$ and $\sigma_h$ at once. Three '
              r'rankings of the candidates are possible: by the reported standard deviation $\sigma_r$, which is '
              r'what an analyst with the reduced model sees; by the true root mean squared error '
              r'$\sigma_r(1+\rho^2+\beta^2)^{1/2}$ of that analyst; and by the honest $\sigma_h$. By Corollary 5 the '
              r'three numbers are ordered for every candidate, but their rankings of the candidates need not agree. '
              r'A measurement can lower the reported variance and raise the true error, when it makes the estimate '
              r'lean harder on a signature that the omitted term contaminates; a measurement of a term the reduced '
              r'model ignores cannot change $\sigma_r$ at all, however much it would tell an honest analyst. '
              r'MIRAGE-GO ranks candidates by $\sigma_h$, the quantity that is both attainable and true, and reports '
              r'the other two to show what the reduced model would claim. Classical data-worth analysis ' +
              cite('dausman2010') + ' corresponds to the honest ranking when the closure is among the parameters, '
              'and to the reported ranking when it is not.'))

    # ------------------------------------------------------------------------------------------- 7 Procedure
    add(('h', '#. MIRAGE-GO: the procedure <<recipe>>'))
    add(('p', r'The statements combine into five steps, all of which use only the model, the priors, the design of '
              r'the record and the goals. None needs the data, so they can be carried out before a network is built '
              r'or a record is assimilated (Table {{recipe}}).'))
    add(('cap', 'Table {{recipe}}. The steps of MIRAGE-GO. Every quantity is computed for a goal, before any data.'))
    add(('table', ['Step', 'Question', 'Quantities', 'Statements'], [
        ['1. Lift the clay', 'How many compartments does each layer need?',
         r'$a_j$, $s_j$, $c_0$, legacy $h_j(0)-h(0)$; $K$ from $\varepsilon_K$', 'Proposition 1, Lemma 1'],
        ['2. What can be learnt', 'Which initial and boundary terms can the record learn, and when?',
         r'horizons $1/(2\lambda_j)$, record bound, information clock, steady signatures, aliased directions',
         'Corollary 1, Theorem 1'],
        ['3. Deception audit', 'Which omissions deceive which goals, and how will that change with time?',
         r'$\rho$, $\beta$, coverage $c_{\alpha}$, spectrum and immune goals, transient or persistent',
         'Theorem 3, Proposition 4, Corollary 3'],
        ['4. Price of honesty', 'What does carrying an omitted term cost?',
         r'principal angles $\vartheta_k$, $\Pi$, the bound $1+\rho^2+\beta^2$',
         'Theorem 4, Corollaries 4 and 5'],
        ['5. Design and assimilate', 'Which measurement to add, and how to assimilate?',
         r'$\sigma_h$, $\sigma_r$ and the true error of each candidate; smoother or filter',
         'Corollaries 2 and 5, Propositions 2 and 3, Theorem 2'],
    ], [3.2, 4.6, 5.4, 3.4], 9.5))
    add(('p', r'Step 1 decides the state. Step 2 tells the analyst which goals the record can serve at all: an '
              r'initial condition whose horizon has passed, or an aliased combination of boundary terms, will not be '
              r'learnt by a longer record, and its prior should be improved by other means. Step 3 lists, for each '
              r'goal, the omissions with $\rho$ above a tolerance; a tolerance of 0.3 keeps the nominal 90% interval '
              r'above 88%. Step 4 prices the alternative: an omission with large $\rho$ is carried unless its price '
              r'is unacceptable, in which case the goal itself must be changed (Proposition 4 names the immune goals '
              r'nearby) or a measurement added. Step 5 ranks measurements by the honest variance. The computational '
              r'cost of steps 2 to 5 is that of a few linear posteriors of the size of Eq. [[post]], plus a Stein '
              r'equation solved by doubling; for long records the Kalman filter gives the same quantities for the '
              r'constant terms.'))
    return B
