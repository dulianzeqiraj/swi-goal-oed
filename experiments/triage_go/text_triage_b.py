"""TRIAGE-GO article, part B: what storms and droughts write into the heads, the exact triage and the alarms, and
the separation of extremes from faults (Sections 3 to 5). Statements and proofs only; the numbers of the
experiments are in part D."""
from triage_common import cite, cite_t


def part(R, s):
    B = []
    add = B.append

    # ------------------------------------------------------------------------------------------- 3 Kernels
    add(('h', '#. What storms and droughts write into the heads <<kernels>>'))
    add(('p', r'The signature of an event is computed by the model, but its size and shape are set by diffusion '
              r'from the sea, and closed forms make them visible. Consider a homogeneous aquifer on $x>0$ with '
              r'transmissivity $T$, storage coefficient $S$ and diffusivity $D=T/S$, at rest at $t=0$, with the sea '
              r'at $x=0$. A storm sets the sea level to $\eta(t)$, a pulse of impulse $A=\int_0^{\infty}|\eta|\,'
              r'\mathrm{d}t$; for a surge of height $a$ that decays with the time constant $\tau_s$, $A=a\tau_s$. '
              r'The half-space kernel is'))
    add(('eq', 'kernel', r'K(x,t)=\frac{x}{2\sqrt{\pi Dt^{3}}}\exp\!\Big(-\frac{x^{2}}{4Dt}\Big),\qquad '
                         r'\vartheta=\frac{(6/\mathrm{e})^{3/2}}{2\sqrt{\pi}}\approx0.925 .'))
    add(('stmt', 'Proposition 1 (what a storm and a drought write).',
         r'(a) The sea level $\eta$ gives $h(x,t)=\int_0^tK(x,t-u)\,\eta(u)\,\mathrm{d}u$. The kernel is '
         r'positive, integrates to one, increases up to $t^{*}=x^{2}/(6D)$ and decreases after it, with '
         r'$K(x,t^{*})=\vartheta D/x^{2}$ and $\int_0^{\infty}K^{2}\,\mathrm{d}t=D/(\pi x^{2})$. For every pulse '
         r'of impulse $A$,'))
    add(('eq', 'kbounds', r'\sup_{t\ge0}|h(x,t)|\le\frac{\vartheta AD}{x^{2}},\qquad '
                          r'\int_0^{\infty}h(x,t)^{2}\,\mathrm{d}t\le\frac{A^{2}D}{\pi x^{2}},'))
    add(('stmt', '', r'and both bounds are approached by a pulse much shorter than $x^{2}/D$. (b) Let the aquifer lie '
                     r'under a clay layer written as compartments with capacities $\mu_j$ and rates $a_j$, whose far '
                     r'face leaks with the conductance $c_0\ge0$ per unit area. The Laplace transform of the response '
                     r'is $\hat h(x,p)=\hat\eta(p)\exp(-x\sqrt{q(p)/T})$ with'))
    add(('eq', 'qcover', r'q(p)=Sp+c_0+\sum_{j}\mu_ja_j\,\frac{p}{p+a_j},\qquad '
                         r'\big|\mathrm{e}^{-x\sqrt{q(\mathrm{i}\omega)/T}}\big|\le'
                         r'\big|\mathrm{e}^{-x\sqrt{\mathrm{i}\omega S/T}}\big|\quad\text{for every }\omega,'))
    add(('stmt', '', r'so the energy of the response to any sea level is at most that of the bare aquifer, and the '
                     r'energy bound of Eq. [[kbounds]] holds under the cover. Without compartments, the kernel of a '
                     r'leaky cover is $K(x,t)\,\mathrm{e}^{-c_0t/S}$. (c) A drought that lowers the recharge by '
                     r'$\Delta R$ from $t=0$, with the sea held, gives'))
    add(('eq', 'drought', r'h(x,t)=-\frac{\Delta R}{S}\int_0^t\mathrm{erf}\Big(\frac{x}{2\sqrt{Du}}\Big)\,'
                          r'\mathrm{d}u ,'))
    add(('stmt', '', r'which vanishes at the sea and tends to the fall $-\Delta R\,t/S$ of a closed basin far from it.'))
    add(('proof', r'(a) The kernel is the derivative of $\mathrm{erfc}(x/(2\sqrt{Dt}))$, the response to a unit step '
                  r'of the sea ' + cite('carslaw1959') + r', so it is positive and integrates to one. Its logarithmic '
                  r'derivative $-3/(2t)+x^{2}/(4Dt^{2})$ vanishes only at $t^{*}=x^{2}/(6D)$, and inserting $t^{*}$ gives '
                  r'$\vartheta D/x^{2}$. With $w=x^{2}/(2Dt)$, $\int_0^{\infty}K^{2}\,\mathrm{d}t=(D/(\pi x^{2}))'
                  r'\int_0^{\infty}w\,\mathrm{e}^{-w}\,\mathrm{d}w=D/(\pi x^{2})$. The peak bound follows from '
                  r'$|h|\le\sup K\int|\eta|$ and the energy bound from Young’s inequality '
                  r'$\|K*\eta\|_2\le\|K\|_2\|\eta\|_1$. A pulse $\eta_\epsilon=A\delta_\epsilon$ with '
                  r'$\epsilon\to0$ gives $h\to AK$, which attains both. (b) With the compartments, '
                  r'$S\partial_th=T\partial_{xx}h-c_0h-\sum_j\mu_ja_j(h-h_j)$ and $\dot h_j=a_j(h-h_j)$; the transform '
                  r'from rest gives $q(p)\hat h=T\partial_{xx}\hat h$, whose bounded solution is the one stated. On '
                  r'$p=\mathrm{i}\omega$ with $\omega>0$, $q=c_0+\sum_j\mu_ja_j\omega^{2}/(a_j^{2}+\omega^{2})+'
                  r'\mathrm{i}\big(\omega S+\sum_j\mu_ja_j^{2}\omega/(a_j^{2}+\omega^{2})\big)$, so $\mathrm{Re}\,q\ge0$ '
                  r'and $|q|\ge\mathrm{Im}\,q\ge\omega S$. For $\mathrm{Re}\,z\ge0$ the principal root satisfies '
                  r'$\mathrm{Re}\sqrt z=\sqrt{(|z|+\mathrm{Re}\,z)/2}\ge\sqrt{|z|/2}$, hence '
                  r'$\mathrm{Re}\sqrt{q}\ge\sqrt{\omega S/2}=\mathrm{Re}\sqrt{\mathrm{i}\omega S}$; negative $\omega$ '
                  r'follow by conjugation. Parseval’s identity turns the pointwise bound on the transfer '
                  r'function into the bound on the energy. Without compartments, $\sqrt{(Sp+c_0)/T}=\sqrt{(p+c_0/S)/D}$ '
                  r'and the shift theorem gives the leaky kernel. (c) With the sea held, the response to a unit '
                  r'source per unit storage is $\mathrm{erf}(x/(2\sqrt{Dt}))$, the complement of the step response, '
                  r'and Duhamel’s principle for the source $-\Delta R/S$ gives Eq. [[drought]]; the integrand '
                  r'tends to one far from the sea.'))
    add(('p', r'Two consequences matter for triage. A sensor sees a storm only if it is close to the sea, and a storm '
              r'carries information about the aquifer that ordinary tides of small amplitude carry slowly '
              r'' + cite('townley1995') + r'.'))
    add(('stmt', 'Corollary 1 (witness radius; a storm as an experiment).',
         r'Let a sensor at the distance $x$ from the sea read the head every $\Delta t$ with the noise $\sigma$. (i) '
         r'If $x>x_w$ with'))
    add(('eq', 'xw', r'x_w=\sqrt{\frac{\vartheta AD}{\sigma}},'))
    add(('stmt', '', r'no storm of impulse at most $A$ moves the head of the bare aquifer by more than $\sigma$. If the '
                     r'pulse $\eta\ge0$ has a log-concave shape (a decaying exponential, a rectangle, a triangle), the '
                     r'response is unimodal in time and the readings at any times $t_k=t_0+k\Delta t$ hold the energy '
                     r'$\sum_kh(x,t_k)^{2}\le A^{2}D/(\pi x^{2}\Delta t)+\vartheta^{2}A^{2}D^{2}/x^{4}$. (ii) In the bare '
                     r'aquifer, $\int_0^{\infty}(\partial K/\partial D)^{2}\,\mathrm{d}t=3/(4\pi x^{2}D)$. Hence, for a '
                     r'pulse much shorter than $x^{2}/D$ and readings much closer than $x^{2}/D$, the Fisher information '
                     r'about $D$ in the readings of one storm is'))
    add(('eq', 'fisherD', r'I_D\approx\frac{3A^{2}}{4\pi x^{2}D\sigma^{2}\Delta t},\qquad '
                          r'\frac{\mathrm{sd}(\hat D)}{D}\ge\frac{2x\sigma}{A}\sqrt{\frac{\pi\Delta t}{3D}},'))
    add(('stmt', '', r'the second inequality being the Cramér-Rao bound for any unbiased estimator when the rest of '
                     r'the model is known.'))
    add(('proof', r'(i) The first part is the peak bound of Proposition 1 with $\vartheta AD/x^{2}<\sigma$. The kernel is '
                  r'unimodal and the convolution of a unimodal density with a log-concave one is unimodal ' +
                  cite('ibragimov1956') + r', so $h\ge0$ and $h^{2}$ are unimodal in $t$. For a non-negative '
                  r'unimodal function $g$ with maximum $M$, the samples satisfy $\Delta t\sum_kg(t_k)\le\int g\,'
                  r'\mathrm{d}t+M\Delta t$, since each sample before the last one ahead of the peak is at most the mean of $g$ over the '
                  r'following interval, each after the first one past the peak at most its mean over the preceding '
                  r'interval, and the two samples around the peak sum to at most the mean over the interval between '
                  r'them plus $M$. Proposition 1 bounds the integral and $M$. (ii) $\partial K/\partial D='
                  r'K\,(w-1)/(2D)$ with $w=x^{2}/(2Dt)$, and the substitution of Proposition 1 gives '
                  r'$(4\pi x^{2}D)^{-1}\int_0^{\infty}w(w-1)^{2}\mathrm{e}^{-w}\,\mathrm{d}w=3/(4\pi x^{2}D)$. For a '
                  r'short pulse $h\approx AK$, the Fisher information of Gaussian readings is '
                  r'$\sigma^{-2}\sum_k(\partial h/\partial D)^{2}$, and the sum is a Riemann sum of the integral '
                  r'divided by $\Delta t$.'))
    add(('p', r'The radius grows with the square root of the impulse of the storm: a fourfold stronger storm is seen '
              r'twice as far. A drought acts differently: Eq. [[drought]] reaches every sensor, more strongly far from '
              r'the sea, and grows with time, so it is a slow event with many witnesses, whereas a storm is a fast '
              r'event with few.'))

    # ------------------------------------------------------------------------------------------- 4 Triage
    add(('h', '#. Exact triage and its alarms <<triage>>'))
    add(('p', r'Within a window, the triage asks which of the hypotheses “no anomaly” and “anomaly '
              r'$(j,\tau)$” explains the data. Under the Poisson prior, the odds of exactly one anomaly '
              r'$(j,\tau)$ in the window against none are $o_{j,\tau}=\lambda_j\Delta t$ (or $p_{\mathrm{sp}}$ for a '
              r'spike), whatever the rates of the other kinds, because the probability that nothing else happens '
              r'cancels from the ratio.'))
    add(('stmt', 'Proposition 2 (exact posterior of the triage).',
         r'Under the normal model plus at most one anomaly in the window, with amplitude $a\sim N(0,s_j^{2})$, the '
         r'Bayes factor of $(j,\tau)$ against no anomaly and the posterior of its amplitude are'))
    add(('eq', 'bayes', r'B_{j,\tau}=\frac{1}{\sqrt{1+s_j^{2}q_{j,\tau}}}\exp\!\Big(\frac{s_j^{2}\,z_{j,\tau}^{2}}'
                        r'{2(1+s_j^{2}q_{j,\tau})}\Big),\qquad a\mid\mathbf{y},(j,\tau)\sim N(\kappa_{j,\tau}z_{j,\tau},'
                        r'\kappa_{j,\tau}),\qquad \kappa_{j,\tau}=\frac{s_j^{2}}{1+s_j^{2}q_{j,\tau}},'))
    add(('stmt', '', r'and the posterior probability of $(j,\tau)$ is $o_{j,\tau}B_{j,\tau}/(1+\sum_{j\prime,\tau\prime}'
                     r'o_{j\prime,\tau\prime}B_{j\prime,\tau\prime})$. The posterior of the state is the mixture of '
                     r'the Gaussian laws of Lemma 1 with these weights. As $s_j\to\infty$, $2\log B_{j,\tau}+'
                     r'\log(s_j^{2}q_{j,\tau})\to z_{j,\tau}^{2}/q_{j,\tau}$, the generalized likelihood ratio of ' +
                     cite_t('willsky1976') + r'.'))
    add(('proof', r'Under $(j,\tau)$ the data are $N(\mathbf{0},\boldsymbol{\Sigma}+s_j^{2}\mathbf{f}\mathbf{f}^{\top})$. '
                  r'The determinant lemma gives $\det(\boldsymbol{\Sigma}+s^{2}\mathbf{f}\mathbf{f}^{\top})='
                  r'\det\boldsymbol{\Sigma}\,(1+s^{2}q)$, and the Sherman-Morrison formula gives '
                  r'$\mathbf{y}^{\top}(\boldsymbol{\Sigma}+s^{2}\mathbf{f}\mathbf{f}^{\top})^{-1}\mathbf{y}='
                  r'\mathbf{y}^{\top}\boldsymbol{\Sigma}^{-1}\mathbf{y}-\kappa z^{2}$; the ratio of the two Gaussian '
                  r'densities is $B$. Given the anomaly, $(a,\mathbf{y})$ is Gaussian with '
                  r'$\mathrm{Cov}(a,\mathbf{y})=s^{2}\mathbf{f}^{\top}$, which gives the posterior of $a$. The '
                  r'posterior probabilities follow from Bayes’ rule, and the limit from $\kappa z^{2}\to z^{2}/q$.'))
    add(('p', r'The statistics $z$ and $q$ need not be computed from the batch: the Kalman filter of the normal model '
              r'produces them, and once an anomaly is accepted the filter can be corrected without losing the '
              r'evidence for the others. Let $\hat{\mathbf{x}}_k$, $\mathbf{C}_k$ and $\mathbf{K}_k$ be the analysis, '
              r'its covariance and the gain of day $k$, $\boldsymbol{\nu}_k$ the innovation and '
              r'$\mathbf{S}_k=\mathbf{L}_k\mathbf{L}_k^{\top}$ its covariance. For a candidate $g=(j,\tau)$ let '
              r'$\mathbf{G}_k$ be its effect on the state on day $k$ ($\mathbf{F}^{k-\tau+1}\mathbf{e}_j$ for a '
              r'jump, zero for a spike) and $\mathbf{J}_k$ the response of the analysis to it, with'))
    add(('eq', 'innovsig', r'\mathbf{d}_k=\mathbf{f}_k-\mathbf{H}\mathbf{F}\mathbf{J}_{k-1},\qquad '
                           r'\mathbf{J}_k=\mathbf{F}\mathbf{J}_{k-1}+\mathbf{K}_k\mathbf{d}_k,\qquad '
                           r'z_g=\sum_{k}\mathbf{d}_{k}^{\top}\mathbf{S}_k^{-1}\boldsymbol{\nu}_k,\qquad '
                           r'Q_{gh}=\sum_{k}\mathbf{d}_{g,k}^{\top}\mathbf{S}_k^{-1}\mathbf{d}_{h,k},'))
    add(('p', r'where $\mathbf{J}_{\tau-1}=\mathbf{0}$, $\mathbf{d}_k$ is the innovation signature of the candidate '
              r'and $q_g=Q_{gg}$.'))
    add(('stmt', 'Lemma 1 (exact correction).',
         r'(i) Under the candidate $g$ with amplitude $N(0,s^{2})$ and the data up to day $k$, the state is '
         r'Gaussian with'))
    add(('eq', 'correct', r'\mathbf{x}_k\mid\mathbf{y}_{1:k}\sim N\big(\hat{\mathbf{x}}_k+(\mathbf{G}_k-\mathbf{J}_k)'
                          r'\kappa_gz_g,\;\mathbf{C}_k+\kappa_g(\mathbf{G}_k-\mathbf{J}_k)(\mathbf{G}_k-\mathbf{J}_k)^{\top}'
                          r'\big),\qquad \kappa_g=\frac{s^{2}}{1+s^{2}q_g}.'))
    add(('stmt', '', r'(ii) After the filter is corrected by Eq. [[correct]] for an accepted anomaly $h$, every other '
                     r'candidate $g$ is conditioned on $h$ by'))
    add(('eq', 'condition', r'z_g\leftarrow z_g-\kappa_hQ_{gh}z_h,\qquad Q_{gg\prime}\leftarrow Q_{gg\prime}-'
                            r'\kappa_hQ_{gh}Q_{hg\prime},\qquad \mathbf{J}_g\leftarrow\mathbf{J}_g+(\mathbf{G}_h-'
                            r'\mathbf{J}_h)\,\kappa_hQ_{hg},'))
    add(('stmt', '', r'and the recursion of Eq. [[innovsig]], continued with the corrected filter, gives the exact '
                     r'Bayes factor of “$h$ and $g$” against “$h$ alone”.'))
    add(('proof', r'(i) Write $\mathbf{x}_k=\mathbf{x}^{0}_k+a\mathbf{G}_k$ and $\mathbf{y}=\mathbf{y}^{0}+a\mathbf{f}$, '
                  r'where the superscript marks the normal model. The analysis is linear in the data, so '
                  r'$\hat{\mathbf{x}}_k(\mathbf{y})=\hat{\mathbf{x}}_k(\mathbf{y}^{0})+a\mathbf{J}_k$, and the '
                  r'innovations are $\boldsymbol{\nu}_k^{0}+a\mathbf{d}_k$. The error '
                  r'$\mathbf{e}=\mathbf{x}^{0}_k-\hat{\mathbf{x}}_k(\mathbf{y}^{0})$ is $N(\mathbf{0},\mathbf{C}_k)$ and '
                  r'uncorrelated with $\mathbf{y}^{0}_{1:k}$, hence independent of it, and $a$ is independent of both. '
                  r'Then $\mathbf{x}_k-\hat{\mathbf{x}}_k(\mathbf{y})=\mathbf{e}+a(\mathbf{G}_k-\mathbf{J}_k)$, where '
                  r'$\mathbf{e}$ is independent of $(\mathbf{y},a)$ and $a\mid\mathbf{y}\sim N(\kappa z,\kappa)$ by '
                  r'Proposition 2, with $z$ and $q$ of Eq. [[innovsig]] by Theorem 1(i) below. (ii) In whitened '
                  r'coordinates the data are $\mathbf{r}=a_h\mathbf{u}_h+a_g\mathbf{u}_g+\mathbf{w}$. Under “$h$ '
                  r'alone” their covariance is $\mathbf{I}+s_h^{2}\mathbf{u}_h\mathbf{u}_h^{\top}$, with inverse '
                  r'$\mathbf{I}-\kappa_h\mathbf{u}_h\mathbf{u}_h^{\top}$, and Proposition 2 applied with this covariance '
                  r'gives the first two updates. The corrected filter is the exact filter of “$h$ alone” by '
                  r'(i), so its later innovations are independent of the earlier data under that hypothesis, and the '
                  r'statistics of the two parts add. Under “$h$ and $g$” the corrected estimate responds to '
                  r'$a_g$ through $\mathbf{J}_g$ and through $\kappa_hz_h$, whose response is $\kappa_hQ_{hg}$, which '
                  r'is the third update.'))
    add(('p', r'This gives the triage filter. Every day it (1) runs the forecast and the analysis of the normal '
              r'model; (2) starts one candidate of every kind with onset on that day and updates $\mathbf{J}$, '
              r'$z$ and $Q$ of all live candidates by Eq. [[innovsig]]; (3) drops the candidates whose onset left '
              r'the window; (4) computes the posterior of Proposition 2 and, while a class (a kind and its sensor) has '
              r'a posterior above the threshold $p_{\mathrm{acc}}$, accepts its most probable candidate, corrects the '
              r'state by Eq. [[correct]] and conditions the other candidates by Eq. [[condition]]; and (5) reports '
              r'each goal with the mean and variance of the Gaussian mixture over “no new anomaly” and the '
              r'live candidates. The filter is exact for the accepted anomalies and the single anomaly allowed in '
              r'the window; it approximates only by the length of the window and the threshold. It differs from the '
              r'bank of filters of the multiple-model methods ' + cite('blom1988', 'barshalom2001') + r', which '
              r'merges hypotheses at every step, and from the generalized likelihood ratio of ' +
              cite_t('willsky1976') + r', which restarts after a detection and estimates the amplitude without a '
              r'prior.'))
    add(('stmt', 'Theorem 1 (alarms).',
         r'(i) The innovations of the normal filter, whitened by the Cholesky factors of their covariances, are '
         r'the whitened data: $(\mathbf{L}_k^{-1}\boldsymbol{\nu}_k)_{k=1}^{n}=\mathbf{L}^{-1}\mathbf{y}$, with '
         r'$\mathbf{L}$ the Cholesky factor of Eq. [[batch]] for data ordered by day. Hence, for every anomaly, '
         r'$\sum_k\mathbf{d}_k^{\top}\mathbf{S}_k^{-1}\mathbf{d}_k=\mathbf{f}^{\top}\boldsymbol{\Sigma}^{-1}\mathbf{f}=q$. '
         r'(ii) Under the normal model the normalized innovation squares '
         r'$\epsilon_k=\boldsymbol{\nu}_k^{\top}\mathbf{S}_k^{-1}\boldsymbol{\nu}_k$ are independent and '
         r'$\chi^{2}_m$; under an anomaly of amplitude $a$ they are independent and noncentral, '
         r'$\epsilon_k\sim\chi^{2}_m(\lambda_k)$ with $\lambda_k=a^{2}\mathbf{d}_k^{\top}\mathbf{S}_k^{-1}'
         r'\mathbf{d}_k$ and $\sum_k\lambda_k=a^{2}q$. (iii) For a known onset, the matched test that rejects '
         r'when $z^{2}/q>\chi^{2}_{1,1-\alpha}$ is uniformly most powerful among unbiased tests of level $\alpha$, '
         r'with power $P(\chi^{2}_1(a^{2}q)>\chi^{2}_{1,1-\alpha})$, and no test of level $\alpha$ has a power above '
         r'$\Phi(|a|\sqrt q-z_{1-\alpha})$. (iv) The alarm on the window sum $\sum_k\epsilon_k\sim\chi^{2}_{nm}'
         r'(a^{2}q)$ is diluted: its power tends to $\alpha$ as $nm\to\infty$ whenever $a^{2}q/\sqrt{nm}\to0$.'))
    add(('proof', r'(i) The innovations are the Gram-Schmidt orthogonalization of the data in the order of time ' +
                  cite('kailath1968') + r': $\boldsymbol{\nu}_k=\mathbf{y}_k-E(\mathbf{y}_k\mid\mathbf{y}_{1:k-1})$, so '
                  r'$\mathbf{y}=\mathbf{M}\boldsymbol{\nu}$ with $\mathbf{M}$ block lower triangular with identity '
                  r'blocks on its diagonal, and $\boldsymbol{\Sigma}=\mathbf{M}\,\mathrm{diag}(\mathbf{S}_k)\,'
                  r'\mathbf{M}^{\top}$. Then $\mathbf{M}\,\mathrm{diag}(\mathbf{L}_k)$ is lower triangular with a '
                  r'positive diagonal and factors $\boldsymbol{\Sigma}$, so it is $\mathbf{L}$ by the uniqueness of '
                  r'the Cholesky factor. The same map takes $\mathbf{f}$ to the stacked $\mathbf{L}_k^{-1}\mathbf{d}_k$, '
                  r'because the innovation signature is the innovation of the noise-free data $\mathbf{f}$. (ii) '
                  r'Whitened innovations are independent $N(\mathbf{0},\mathbf{I}_m)$ under the normal model and are '
                  r'shifted by $a\mathbf{L}_k^{-1}\mathbf{d}_k$ under the anomaly. (iii) In $\mathbf{r}=a\mathbf{u}+'
                  r'\mathbf{w}$ the statistic $\hat{\mathbf{u}}^{\top}\mathbf{r}\sim N(a\sqrt q,1)$ is sufficient for $a$ '
                  r'once the component of $\mathbf{r}$ orthogonal to $\mathbf{u}$, whose law does not depend on $a$, is '
                  r'set aside, and the two-sided test on a normal mean is uniformly most powerful unbiased ' +
                  cite('lehmann2005') + r'. The bound is the power of the Neyman-Pearson test against the single '
                  r'alternative $a$. (iv) $\chi^{2}_{nm}(\lambda)$ has mean $nm+\lambda$ and variance $2nm+4\lambda$, '
                  r'its threshold is $nm+z_{1-\alpha}\sqrt{2nm}+o(\sqrt{nm})$, and the central limit theorem gives a '
                  r'power of $\Phi\big(\lambda/\sqrt{2nm}-z_{1-\alpha}\big)+o(1)\to\alpha$.'))
    add(('p', r'Part (iv) is why alarms on the normalized innovation fail for slow events. A drought or a drift '
              r'spreads its information over many days, so each daily $\epsilon_k$ moves little, and summing them '
              r'adds the noise of all $nm$ degrees of freedom to a fixed signal. The matched statistic collects the '
              r'same signal in one degree of freedom. When the onset is not known, the scan over onsets that the '
              r'triage filter performs pays a modest price for the search ' + cite('basseville1993') + r', which '
              r'Section <<verif>> measures. How fast can a fault be found at best? The noise of the readings is '
              r'part of $\boldsymbol{\Sigma}$, so $\boldsymbol{\Sigma}\succeq\mathbf{I}_n\otimes\mathbf{R}$ and the '
              r'information of a fault of sensor $i$ is at most $\|\mathbf{f}\|^{2}/\sigma_i^{2}$.'))
    add(('stmt', 'Corollary 2 (square and cube-root laws).',
         r'Let $\lambda^{*}$ be the noncentrality at which the matched test of level $\alpha$ has the power '
         r'$1-\beta$; $\lambda^{*}=(z_{1-\alpha/2}+z_{1-\beta})^{2}$ up to $\Phi(-2z_{1-\alpha/2}-z_{1-\beta})$. '
         r'An offset $b$ of sensor $i$ is found with this power after $n$ readings only if '
         r'$n\ge\lambda^{*}\sigma_i^{2}/b^{2}$, and a drift of rate $b$ only if $\sum_{k=1}^{n}k^{2}\ge'
         r'\lambda^{*}\sigma_i^{2}/(b\Delta t)^{2}$, that is $n\gtrsim(3\lambda^{*}\sigma_i^{2}/(b\Delta t)^{2})^{1/3}$.'))
    add(('proof', r'The power of the matched test increases with $a^{2}q$, and $q\le\sigma_i^{-2}\sum_kf_k^{2}$ with '
                  r'$f_k=1$ for an offset and $f_k=k\Delta t$ for a drift.'))
    add(('p', r'The laws are limits that no network or filter can beat: an offset is found in a number of days that '
              r'grows like the inverse square of its size, a drift in a number that grows only like the inverse '
              r'two-thirds power of its rate. The normal variability of the aquifer can only lengthen these times, '
              r'and does so most for the sensors near the sea, where a slow change of the sea level looks like an '
              r'offset.'))

    add(('p', r'Every probability so far assumes that the normal model is right, and in extreme weather it seldom '
              r'is: in a stormy season the sea varies more than the model says, in a drought year the recharge '
              r'does, the diffusivity of an aquifer is rarely known to better than some tens of per cent, and an '
              r'ageing sensor is noisier than its data sheet. Suppose that, without anomaly, the data of the window '
              r'follow $N(\mathbf{0},\boldsymbol{\Sigma}_{*})$ while the analyst whitens them with $\mathbf{L}$. '
              r'Every alarm of this paper is a linear statistic of the whitened data along a unit vector '
              r'$\mathbf{w}$: $\mathbf{w}=\mathbf{u}/\|\mathbf{u}\|$ for the matched alarm of an anomaly, and '
              r'$\mathbf{w}=\mathbf{u}_\perp/\|\mathbf{u}_\perp\|$ for the fault-proof tests of Theorems 3 and 4 '
              r'below.'))
    add(('stmt', 'Proposition 3 (a wrong normal model).',
         r'Let $t=\mathbf{w}^{\top}\mathbf{L}^{-1}\mathbf{y}$ with $\|\mathbf{w}\|=1$ and '
         r'$\rho_{\mathbf{w}}^{2}=\mathbf{w}^{\top}\mathbf{L}^{-1}\boldsymbol{\Sigma}_{*}\mathbf{L}^{-\top}\mathbf{w}$. '
         r'(i) Without anomaly $t\sim N(0,\rho_{\mathbf{w}}^{2})$, and the alarm $|t|>z_{1-\alpha/2}$, built for '
         r'the size $\alpha$, has the size $2\Phi(-z_{1-\alpha/2}/\rho_{\mathbf{w}})$; under an anomaly of '
         r'amplitude $a$ whose true signature is $\mathbf{f}_{*}$, $t\sim N(a\,\mathbf{w}^{\top}\mathbf{L}^{-1}'
         r'\mathbf{f}_{*},\rho_{\mathbf{w}}^{2})$. (ii) For every unit vector $\mathbf{w}$,'))
    add(('eq', 'rhobound', r'\lambda_{\min}\big(\boldsymbol{\Sigma}^{-1}\boldsymbol{\Sigma}_{*}\big)\le'
                           r'\rho_{\mathbf{w}}^{2}\le\lambda_{\max}\big(\boldsymbol{\Sigma}^{-1}\boldsymbol{\Sigma}_{*}\big).'))
    add(('stmt', '', r'(iii) If the true law is only known to lie in a set $\mathcal{S}$, the threshold '
                     r'$z_{1-\alpha/2}\sup_{\boldsymbol{\Sigma}_{*}\in\mathcal{S}}\rho_{\mathbf{w}}$ is the smallest '
                     r'that keeps the size of the alarm at most $\alpha$ for every member of $\mathcal{S}$. (iv) If the '
                     r'analyst has assimilated the earlier readings with the wrong model, $\boldsymbol{\Sigma}_{*}$ is '
                     r'given exactly by the joint law of the true state and its estimate (Appendix A).'))
    add(('proof', r'(i) $t$ is a linear function of a Gaussian vector, with the variance $\rho_{\mathbf{w}}^{2}$, and '
                  r'$P(|t|>c)=2\Phi(-c/\rho_{\mathbf{w}})$; an anomaly adds $a\mathbf{f}_{*}$ to $\mathbf{y}$. (ii) '
                  r'$\rho_{\mathbf{w}}^{2}$ is the Rayleigh quotient of the symmetric matrix $\mathbf{A}=\mathbf{L}^{-1}'
                  r'\boldsymbol{\Sigma}_{*}\mathbf{L}^{-\top}$, so it lies between the extreme eigenvalues of '
                  r'$\mathbf{A}$; and $\mathbf{A}=\mathbf{L}^{-1}(\boldsymbol{\Sigma}_{*}\boldsymbol{\Sigma}^{-1})'
                  r'\mathbf{L}$, because $\boldsymbol{\Sigma}^{-1}\mathbf{L}=\mathbf{L}^{-\top}$, has the eigenvalues '
                  r'of $\boldsymbol{\Sigma}_{*}\boldsymbol{\Sigma}^{-1}$, which are those of $\boldsymbol{\Sigma}^{-1}'
                  r'\boldsymbol{\Sigma}_{*}$. (iii) The size $2\Phi(-c/\rho_{\mathbf{w}})$ is at most $\alpha$ if and '
                  r'only if $c\ge z_{1-\alpha/2}\rho_{\mathbf{w}}$. (iv) Appendix A.'))
    add(('p', r'The proposition separates two questions that are often mixed. How wrong is the model? The '
              r'eigenvalues of $\boldsymbol{\Sigma}^{-1}\boldsymbol{\Sigma}_{*}$ answer it for every direction at '
              r'once. How wrong is an alarm? Only $\rho_{\mathbf{w}}$, the excess of variance along the direction '
              r'of that alarm, answers it, and a model can be badly wrong in directions that no alarm uses. Part '
              r'(iii) gives an analyst who knows only a range for the sea, the recharge, the diffusivity and the '
              r'noise of the sensors a threshold that holds its size over the whole range; Section <<verif>> '
              r'computes it and its cost in power.'))

    # ------------------------------------------------------------------------------------------- 5 Isolation
    add(('h', '#. Telling an extreme event from a faulty sensor <<isolate>>'))
    add(('p', r'Detection says that something happened; isolation says what. Consider two anomalies with whitened '
              r'signatures $\mathbf{u}$ and $\mathbf{v}$ and unknown amplitudes, and the rule that chooses the one '
              r'with the larger generalized likelihood ratio, $|\hat{\mathbf{u}}^{\top}\mathbf{r}|$ against '
              r'$|\hat{\mathbf{v}}^{\top}\mathbf{r}|$, with $\hat{\mathbf{u}}=\mathbf{u}/\|\mathbf{u}\|$.'))
    add(('stmt', 'Theorem 2 (isolation).',
         r'Let the truth be the anomaly $\mathbf{u}$ with amplitude $a$, let $\delta=|a|\,\|\mathbf{u}\|$ and let '
         r'$\psi\in[0,\pi/2]$ be the angle of Eq. [[white]]. The probability that the rule chooses $\mathbf{v}$ is'))
    add(('eq', 'pmis', r'P_{\mathrm{mis}}=\Phi\big(-\delta\sin\tfrac{\psi}{2}\big)\,\Phi\big(\delta\cos\tfrac{\psi}{2}\big)+'
                       r'\Phi\big(\delta\sin\tfrac{\psi}{2}\big)\,\Phi\big(-\delta\cos\tfrac{\psi}{2}\big),\qquad '
                       r'\Phi\big(-\delta\sin\tfrac{\psi}{2}\big)\le P_{\mathrm{mis}}\le2\,\Phi\big(-\delta\sin\tfrac{\psi}{2}\big).'))
    add(('stmt', '', r'For a dictionary, the rule that chooses the largest ratio over all signatures errs in the class of '
                     r'$\mathbf{u}$ with probability at most $\sum_{\mathbf{v}}2\Phi(-\delta\sin(\psi_{\mathbf{uv}}/2))$, '
                     r'the sum running over the signatures of the other classes.'))
    add(('proof', r'Take $a>0$ and the sign of $\mathbf{v}$ such that $\hat{\mathbf{u}}^{\top}\hat{\mathbf{v}}=\cos\psi\ge0$; '
                  r'the rule depends on absolute values only. Then $s=\hat{\mathbf{u}}^{\top}\mathbf{r}$ and '
                  r'$t=\hat{\mathbf{v}}^{\top}\mathbf{r}$ are jointly normal with unit variances, correlation '
                  r'$\cos\psi$ and means $\delta$ and $\delta\cos\psi$. The rule errs when $|t|>|s|$, that is when '
                  r'$(s-t)(s+t)<0$. Now $\mathrm{Cov}(s-t,s+t)=\mathrm{Var}\,s-\mathrm{Var}\,t=0$, so $s-t$ and $s+t$ are '
                  r'independent, with means $2\delta\sin^{2}(\psi/2)$ and $2\delta\cos^{2}(\psi/2)$ and standard '
                  r'deviations $2\sin(\psi/2)$ and $2\cos(\psi/2)$. The probability that their signs differ is Eq. '
                  r'[[pmis]]. With $\alpha_1=\delta\sin(\psi/2)\le\alpha_2=\delta\cos(\psi/2)$, '
                  r'$P_{\mathrm{mis}}=\Phi(-\alpha_1)+\Phi(-\alpha_2)\big(\Phi(\alpha_1)-\Phi(-\alpha_1)\big)$, which '
                  r'lies between $\Phi(-\alpha_1)$ and $\Phi(-\alpha_1)+\Phi(-\alpha_2)\le2\Phi(-\alpha_1)$. For a '
                  r'dictionary, an error requires that some signature of another class beats $\mathbf{u}$ itself, and '
                  r'the union bound applies.'))
    add(('p', r'The theorem reduces isolation to one number, the separability $\delta\sin(\psi/2)$: the whitened size '
              r'of the event times the sine of half the angle to its closest impostor. Two anomalies that look '
              r'alike ($\psi$ small) can be told apart only if the event is large, and two anomalies with the same '
              r'signature ($\psi=0$) cannot be told apart at all, however large. A first consequence concerns the '
              r'commonest confusion, a spike and the onset of an offset of the same sensor. On the reading where '
              r'both start their signatures coincide; every later reading separates them.'))
    add(('stmt', 'Corollary 3 (spike or onset).',
         r'A spike and an offset of the same sensor that start on the same reading have $\psi=0$ on that reading, '
         r'so no rule tells them apart better than their priors. If the noise of the sensor were white and the '
         r'aquifer did not vary, after $n$ readings $\cos\psi=1/\sqrt n$ and an offset $b$ has '
         r'$\delta=|b|\sqrt n/\sigma$, so that $P_{\mathrm{mis}}\le2\Phi\big(-(|b|\sqrt n/\sigma)'
         r'\sqrt{(1-n^{-1/2})/2}\big)$.'))
    add(('proof', r'The signatures are $\mathbf{e}_\tau$ and $\sum_{k\ge\tau}\mathbf{e}_k$ restricted to the readings '
                  r'seen; with $\boldsymbol{\Sigma}=\sigma^{2}\mathbf{I}$ their inner product is $\sigma^{-2}$ and their '
                  r'norms are $\sigma^{-1}$ and $\sqrt n\,\sigma^{-1}$. Theorem 2 and $\sin^{2}(\psi/2)=(1-\cos\psi)/2$ '
                  r'give the bound.'))
    add(('p', r'For an offset five times the noise, two readings already give $P_{\mathrm{mis}}<1\%$. The '
              r'practical lesson is that a filter must not decide on the reading where a jump appears: one more day '
              r'turns an undecidable question into an easy one. Section <<verif>> shows that the correlated noise of '
              r'the aquifer changes the angles little.'))
    return B
