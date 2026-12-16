"""PROBIT-GO article, part B: the exact posterior, the screen transform, the laboratory window and the worth of a
sample (Sections 3.1 to 3.4). Statements and proofs only; the numbers of the experiments are in part D."""
from probit_common import cite, cite_t


def part(R, s):
    B = []
    add = B.append
    add(('h', '#. Theory <<s_theory>>'))
    add(('p', r'Throughout, $\phi$ and $\Phi$ are the standard normal density and distribution function, '
              r'$\mathcal{N}(x;m,S)$ is the normal density, and $\Pi(a,b;m,\Sigma)$ is the probability of the box '
              r'$a\le V\le b$ (componentwise, entries of $a$ and $b$ may be infinite) for $V\sim\mathcal{N}(m,\Sigma)$. '
              r'$\mathcal{TN}(m,\Sigma;a,b)$ is the law of $V$ conditioned on that box.'))

    # ------------------------------------------------------------------------------------------- 3.1 posterior
    add(('h2', '#. The exact posterior <<s_post>>'))
    add(('stmt', 'Theorem 1 (exact posterior).',
         r'Let $x\sim\mathcal{N}(\mu,P)$ in $\mathbb{R}^{n}$, let $y=Hx+\upsilon$ with $\upsilon\sim\mathcal{N}(0,R)$ be linear '
         r'readings, and let $V=Gx+\eta$ with $\eta\sim\mathcal{N}(0,T_\eta)$, $G\in\mathbb{R}^{d\times n}$, be '
         r'latent values of which only the $d$ events $\mathrm{lo}\le V\le\mathrm{hi}$ are known; $x$, $\upsilon$ and $\eta$ '
         r'are independent. Write $D$ for the readings and the events, and let'))
    add(('eq', 'kalman', r'm=\mu+\mathcal{K}(y-H\mu),\quad S=(I-\mathcal{K}H)P,\quad \mathcal{K}=PH^{\top}(HPH^{\top}+R)^{-1},\qquad '
                         r'\Sigma_V=GSG^{\top}+T_\eta,\quad B=SG^{\top}\Sigma_V^{-1}.'))
    add(('stmt', '', r'(i) The posterior law of the state is'))
    add(('eq', 'repr', r'x\mid D\;\overset{d}{=}\;m+B\,(V-Gm)+W,\qquad V\sim\mathcal{TN}(Gm,\Sigma_V;\mathrm{lo},'
                       r'\mathrm{hi}),\quad W\sim\mathcal{N}(0,\,S-BGS),'))
    add(('stmt', '', r'with $V$ and $W$ independent. (ii) Its density is'))
    add(('eq', 'dens', r'p(x\mid D)=\frac{\mathcal{N}(x;m,S)\,\Pr\{\mathrm{lo}\le Gx+\eta\le\mathrm{hi}\mid x\}}'
                       r'{\Pi(\mathrm{lo},\mathrm{hi};Gm,\Sigma_V)},'))
    add(('stmt', '', r'and for diagonal $T_\eta=\mathrm{diag}(s_i^{2})$ the numerator holds the product '
                     r'$\prod_i[\Phi((\mathrm{hi}_i-g_i^{\top}x)/s_i)-\Phi((\mathrm{lo}_i-g_i^{\top}x)/s_i)]$. '
                     r'(iii) The evidence of the data is'))
    add(('eq', 'evid', r'p(D)=\mathcal{N}\big(y;H\mu,\,HPH^{\top}+R\big)\;\Pi(\mathrm{lo},\mathrm{hi};Gm,\Sigma_V).'))
    add(('stmt', '', r'(iv) The posterior mean and covariance are $m+B(\mathrm{E}V-Gm)$ and $S-BGS+B\,\mathrm{Cov}(V)'
                     r'\,B^{\top}$, with the moments of the truncated law of $V$. (v) For a goal $\gamma=v^{\top}x+'
                     r'\varepsilon$, $\varepsilon\sim\mathcal{N}(0,\sigma_\varepsilon^{2})$ independent of the rest,'))
    add(('eq', 'goalcdf', r'\Pr\{\gamma\le t\mid D\}=\frac{\Pi\big((-\infty,\mathrm{lo}),\,(t,\mathrm{hi});\,'
                          r'(v^{\top}m,Gm),\,\Sigma_{\gamma V}\big)}{\Pi(\mathrm{lo},\mathrm{hi};Gm,\Sigma_V)},\qquad '
                          r'\Sigma_{\gamma V}=\begin{pmatrix}v^{\top}Sv+\sigma_\varepsilon^{2} & v^{\top}SG^{\top}\\ GSv & '
                          r'\Sigma_V\end{pmatrix},'))
    add(('stmt', '', r'a ratio of two box probabilities of dimensions $d+1$ and $d$.'))
    add(('proof', r'Given $y$, $x\sim\mathcal{N}(m,S)$ by the Kalman update ' + cite('kalman1960') + r'. Since '
                  r'$\eta$ is independent of $(x,\upsilon)$, the pair $(x,V)$ with $V=Gx+\eta$ is jointly Gaussian given '
                  r'$y$, with means $m$ and $Gm$, covariances $S$ and $\Sigma_V$ and cross-covariance $SG^{\top}$. '
                  r'Conditioning on $V$ gives $x\mid y,V\sim\mathcal{N}(m+B(V-Gm),\,S-BGS)$, the Schur complement. '
                  r'The events are the set $\{V\in[\mathrm{lo},\mathrm{hi}]\}$, a function of $V$ alone, so for '
                  r'every Borel set $A$, $\Pr\{x\in A\mid y,V\in[\mathrm{lo},\mathrm{hi}]\}=\mathrm{E}[\Pr\{x\in A\mid y,V\}'
                  r'\mid y,V\in[\mathrm{lo},\mathrm{hi}]]$: the law of $x$ is the mixture of the Gaussian laws of the '
                  r'Schur complement over the truncated law of $V$, which is (i). Bayes’ rule with $\Pr\{V\in'
                  r'[\mathrm{lo},\mathrm{hi}]\mid x,y\}=\Pr\{\mathrm{lo}\le Gx+\eta\le\mathrm{hi}\mid x\}$ gives (ii), '
                  r'and the product form follows from the independence of the components of $\eta$. The density of '
                  r'$y$ times $\Pr\{V\in[\mathrm{lo},\mathrm{hi}]\mid y\}$ is (iii). The tower rule and the law of '
                  r'total covariance applied to (i) give (iv). Given $y$, $(\gamma,V)$ is jointly Gaussian with mean '
                  r'$(v^{\top}m,Gm)$ and covariance $\Sigma_{\gamma V}$, and $\Pr\{\gamma\le t\mid D\}=\Pr\{\gamma\le t,'
                  r'V\in[\mathrm{lo},\mathrm{hi}]\mid y\}/\Pr\{V\in[\mathrm{lo},\mathrm{hi}]\mid y\}$ is (v).'))
    add(('p', r'The law (i) is a unified skew-normal law ' + cite('arellano2006') + r', the class that ' +
              cite_t('durante2019') + r' found to be conjugate to probit regression. Theorem 1 carries that '
              r'structure to a state that is read both linearly and through events, and adds what monitoring needs: '
              r'the evidence, which compares hypotheses (Section <<s_evid>>), and the distribution of any linear '
              r'goal, which needs one more dimension and no sampling of the state. The moments of the truncated '
              r'law were given by ' + cite_t('tallis1961') + r'. For a single event they are elementary.'))
    add(('stmt', 'Corollary 1 (one event).',
         r'Let $d=1$, $\sigma_V^{2}=\Sigma_V$, $a^{-}=(\mathrm{lo}-Gm)/\sigma_V$, $a^{+}=(\mathrm{hi}-Gm)/'
         r'\sigma_V$ and $\mathcal{Z}=\Phi(a^{+})-\Phi(a^{-})$. Then $p(D)=\mathcal{N}(y;H\mu,HPH^{\top}+R)\,'
         r'\mathcal{Z}$,'))
    add(('eq', 'tn1', r'\mathrm{E}V=Gm+\sigma_V\frac{\phi(a^{-})-\phi(a^{+})}{\mathcal{Z}},\qquad '
                      r'\mathrm{Var}\,V=\sigma_V^{2}\Big[1+\frac{a^{-}\phi(a^{-})-a^{+}\phi(a^{+})}{\mathcal{Z}}-'
                      r'\Big(\frac{\phi(a^{-})-\phi(a^{+})}{\mathcal{Z}}\Big)^{2}\Big],'))
    add(('stmt', '', r'with $a^{-}\phi(a^{-})=0$ for $a^{-}=-\infty$ and $a^{+}\phi(a^{+})=0$ for $a^{+}=\infty$, '
                     r'and the posterior mean and covariance of the state follow from Theorem 1(iv) in closed form. '
                     r'The distribution of a goal is $[\Phi_2(t^{*},a^{+};\rho_{\gamma V})-\Phi_2(t^{*},a^{-};'
                     r'\rho_{\gamma V})]/\mathcal{Z}$ with $t^{*}=(t-v^{\top}m)/\sigma_\gamma$, $\sigma_\gamma^{2}='
                     r'v^{\top}Sv+\sigma_\varepsilon^{2}$, the correlation $\rho_{\gamma V}=v^{\top}SG^{\top}/'
                     r'(\sigma_\gamma\sigma_V)$ and the bivariate normal distribution function $\Phi_2$.'))
    add(('proof', r'The moments of a univariate truncated normal law follow from $\int_{a^{-}}^{a^{+}}t\phi(t)\,'
                  r'\mathrm{d}t=\phi(a^{-})-\phi(a^{+})$ and $\int_{a^{-}}^{a^{+}}t^{2}\phi(t)\,\mathrm{d}t='
                  r'\mathcal{Z}+a^{-}\phi(a^{-})-a^{+}\phi(a^{+})$ ' + cite('tobin1958') + r'; the rest is Theorem 1 '
                  r'with $d=1$.'))

    # ------------------------------------------------------------------------------------------- 3.2 screen
    add(('h2', '#. The screen transform <<s_screen>>'))
    add(('stmt', 'Lemma 1 (screen average).',
         r'(a) A point at $z_0$ has $\bar f(u)=\Phi((z_0-u)/w)$. (b) Gaussian inflow weights '
         r'$q=\mathcal{N}(z_0,\sigma_q^{2})$ give $\bar f(u)=\Phi((z_0-u)/w_e)$ with $w_e=(w^{2}+\sigma_q^{2})^{1/2}$. '
         r'(c) A box screen from $z_1$ to $z_2$, $\ell=z_2-z_1$, gives'))
    add(('eq', 'box', r'\bar f(u)=\frac{w}{\ell}\Big[\mathcal{G}\Big(\frac{z_2-u}{w}\Big)-\mathcal{G}\Big(\frac{z_1-u}'
                      r'{w}\Big)\Big],\qquad \bar f^{\prime}(u)=-\frac{1}{\ell}\Big[\Phi\Big(\frac{z_2-u}{w}\Big)-'
                      r'\Phi\Big(\frac{z_1-u}{w}\Big)\Big],\qquad \mathcal{G}(a)=a\Phi(a)+\phi(a).'))
    add(('stmt', '', r'(d) For any inflow density $q$ and any profile $\Xi$ with a bounded, continuous and positive '
                     r'density $\xi$, $\bar f$ is continuously differentiable and strictly decreasing from 1 at '
                     r'$u=-\infty$ to 0 at $u=\infty$, and $-\bar f^{\prime}(u)=w^{-1}\int q(z)\,\xi((z-u)/w)\,'
                     r'\mathrm{d}z$ is a probability density in $u$. If $q$ and $\xi$ are log-concave, so is '
                     r'$-\bar f^{\prime}$.'))
    add(('proof', r'(a) is the profile itself. (b) With $Z_q\sim\mathcal{N}(z_0,\sigma_q^{2})$ and an independent '
                  r'standard normal $Z$, $\bar f(u)=\Pr\{Z\le(Z_q-u)/w\}=\Pr\{wZ-Z_q\le-u\}=\Phi((z_0-u)/w_e)$. '
                  r'(c) $\mathcal{G}^{\prime}=\Phi$, so $\int_{z_1}^{z_2}\Phi((z-u)/w)\,\mathrm{d}z/\ell$ is the '
                  r'stated difference, and its derivative in $u$ follows. (d) The integrand of Eq. [[fbar]] has the '
                  r'derivative $-w^{-1}q(z)\xi((z-u)/w)$, bounded by $q(z)\sup\xi/w$, so differentiation under '
                  r'the integral is allowed; the derivative is negative because $\xi>0$, and dominated convergence '
                  r'gives the limits. Its integral over $u$ is $\bar f(-\infty)-\bar f(\infty)=1$. As a function of '
                  r'$u$ it is the convolution of $q$ with the reflected and scaled density $\xi$, and convolution '
                  r'preserves log-concavity (Prékopa’s theorem; ' + cite_t('saumard2014') + r', Sect. 3).'))
    add(('stmt', 'Theorem 2 (screen transform).',
         r'Under Lemma 1(d) let $T=\bar f^{-1}:(0,1)\to\mathbb{R}$, extended by $T(0)=\infty$ and $T(1)=-\infty$. '
         r'(i) A sample of place $j$ whose seawater fraction $f$ is known gives the reading'))
    add(('eq', 'Tread', r'T(f)-\bar z_j=g^{\top}x+\nu,\qquad \nu\sim\mathcal{N}(0,s^{2}),'))
    add(('stmt', '', r'exactly linear and Gaussian, whatever the screen and its inflow weights. (ii) The event '
                     r'$f\in[a,b]$, $0\le a<b\le1$, is the event $u\in[T(b),T(a)]$, an event of Theorem 1 with '
                     r'$\mathrm{lo}=T(b)-\bar z_j$, $\mathrm{hi}=T(a)-\bar z_j$ and noise variance $s^{2}$. (iii) For the '
                     r'error-function profile and a box screen of length $\ell>0$, the plain probit '
                     r'$\varrho(u)=\Phi^{-1}(\bar f(u))$ is not affine: at the centre $u_c=(z_1+z_2)/2$ of the screen'))
    add(('eq', 'slopec', r'\varrho(u_c)=0,\qquad \varrho^{\prime}(u_c)=-\frac{\sqrt{2\pi}}{\ell}\Big[2\Phi\Big('
                         r'\frac{\ell}{2w}\Big)-1\Big],'))
    add(('stmt', '', r'while $\varrho(u)-(z_2-u)/w\to0$ and $\varrho^{\prime}(u)\to-1/w$ as $u\to\infty$, and '
                     r'$\varrho(u)-(z_1-u)/w\to0$ as $u\to-\infty$. A deep mixing zone is seen as by a point at the '
                     r'bottom of the screen, a shallow one as by a point at its top, and no single width (in particular '
                     r'not the moment-matched width $(w^{2}+\ell^{2}/12)^{1/2}$) reproduces both.'))
    add(('proof', r'By Lemma 1(d), $T$ exists, is strictly decreasing and continuously differentiable. (i) $f=\bar f(u)$ '
                  r'with $u=\bar z_j+g^{\top}x+\nu$, so $T(f)=u$. (ii) $\bar f$ is decreasing, so $a\le\bar f(u)\le b$ '
                  r'if and only if $T(b)\le u\le T(a)$. (iii) The box and the profile are symmetric about $u_c$, and '
                  r'$\Phi(t)+\Phi(-t)=1$ gives $\bar f(u_c)=1/2$; then $\varrho^{\prime}(u_c)=\bar f^{\prime}(u_c)/'
                  r'\phi(0)$ with $\bar f^{\prime}(u_c)$ from Eq. [[box]]. For the tail let $a_i=(z_i-u)/w\to-\infty$. '
                  r'The expansion $\Phi(a)=\phi(a)|a|^{-1}(1-a^{-2}+O(a^{-4}))$ gives $\mathcal{G}(a)=\phi(a)'
                  r'(a^{-2}+O(a^{-4}))$, and $\mathcal{G}(a_1)/\mathcal{G}(a_2)\to0$ because $a_1=a_2-\ell/w$; hence '
                  r'$\bar f(u)\sim(w/\ell)\phi(a_2)a_2^{-2}$. Writing $\varrho=a_2+\delta$ and taking logarithms of '
                  r'$\Phi(\varrho)=\bar f$ gives $a_2\delta=\log(\ell|a_2|/w)+o(1)$, so $\delta\to0$, and '
                  r'$\varrho^{\prime}=\bar f^{\prime}/\phi(\varrho)$ with $\bar f^{\prime}\sim-\phi(a_2)/(\ell|a_2|)$ '
                  r'and $\phi(\varrho)\sim\phi(a_2)\,w/(\ell|a_2|)$ tends to $-1/w$. The upper tail follows from '
                  r'$1-\bar f(u)$ by the same argument with $z_1$. An affine $\varrho$ would need the same slope and '
                  r'the same offset at both ends, which requires $z_1=z_2$.'))
    add(('p', r'Theorem 2 is the reason for the name of the method: the probit of a point sample is a linear reading '
              r'(Lemma 1(a)), and the screen transform is the generalisation that remains exact for every screen. '
              r'Gaussian inflow weights are the one case where a plain probit with an effective width is exact '
              r'(Lemma 1(b)); a uniform screen is not. Section <<s_verif>> measures what the plain probit costs.'))

    # ------------------------------------------------------------------------------------------- 3.3 window
    add(('h2', '#. When a value is a reading: the laboratory window <<s_window>>'))
    add(('p', r'A measured value carries the error $\sigma_f$ of Eq. [[sdf]], and the transform magnifies it where '
              r'$\bar f$ is flat: near $f=0$ and $f=1$, a small error of the fraction is a large error of the depth. '
              r'To first order the transformed value $T(f_o)$ has the error'))
    add(('eq', 'tau', r'\tau(f)=\frac{\sigma_f(f)}{J(f)},\qquad J(f)=\big|\bar f^{\prime}(T(f))\big|,'))
    add(('p', r'the ratio of the error of the fraction to the sensitivity of the fraction to depth.'))
    add(('stmt', 'Lemma 2 (shape of the transformed error).',
         r'If $-\bar f^{\prime}$ is log-concave (Lemma 1(d)), then $J$ is concave on $(0,1)$ and tends to 0 at both '
         r'ends; $\sigma_f$ is convex and positive when $r_{\mathrm{abs}}>0$; hence $\tau$ is quasi-convex and tends '
         r'to infinity at both ends.'))
    add(('proof', r'Let $g=-\bar f^{\prime}>0$, so $J=g\circ T$ and $T^{\prime}=-1/(g\circ T)$. Then $J^{\prime}(f)='
                  r'g^{\prime}(T(f))\,T^{\prime}(f)=-g^{\prime}(T(f))/g(T(f))$, with one-sided derivatives where $g$ has a '
                  r'kink. Log-concavity makes $g^{\prime}/g$ non-increasing, and $T$ is decreasing, so '
                  r'$g^{\prime}(T(f))/g(T(f))$ is non-decreasing in $f$ and $J^{\prime}$ '
                  r'is non-increasing: $J$ is concave. A log-concave density tends to 0 at infinity and $T(f)\to\pm\infty$ '
                  r'at the ends, so $J\to0$ there. $\sigma_f$ is the norm of an affine function, hence convex, and it is '
                  r'at least $r_{\mathrm{abs}}/\Delta C$. For $c>0$, $\{\tau\le c\}=\{\sigma_f-cJ\le0\}$ is a sublevel '
                  r'set of a convex function, hence an interval, which is quasi-convexity; $\tau\ge(r_{\mathrm{abs}}/'
                  r'\Delta C)/J\to\infty$ at the ends.'))
    add(('p', r'For a point sample $J(f)=\phi(\Phi^{-1}(f))/w$, the Gaussian isoperimetric function, and Lemma 2 '
              r'reduces to its concavity. The lemma turns a choice into a rule.'))
    add(('stmt', 'Proposition 1 (laboratory window).',
         r'For $\kappa>0$ let $\mathcal{W}_\kappa=\{f\in(0,1):\tau(f)\le\kappa s\}$. (i) $\mathcal{W}_\kappa$ is a '
         r'closed interval $[f_{\mathrm{lo}},f_{\mathrm{hi}}]\subset(0,1)$, possibly empty, increasing with '
         r'$\kappa$. (ii) For $f_o\in\mathcal{W}_\kappa$ the transformed value is, to first order in the error of the '
         r'analysis, a reading'))
    add(('eq', 'readwin', r'T(f_o)-\bar z_j=g^{\top}x+\nu+\delta,\qquad \delta\sim\mathcal{N}(0,\tau(f_o)^{2}),\qquad '
                          r's^{2}+\tau(f_o)^{2}\le(1+\kappa^{2})\,s^{2},'))
    add(('stmt', '', r'so the analysis adds at most the share $\kappa^{2}/(1+\kappa^{2})$ to the variance of the '
                     r'reading. (iii) Outside the window, the value is used as the event that it supports with a margin '
                     r'of two standard deviations: for $f_o<f_{\mathrm{lo}}$, with $f_o^{+}=\max(f_o,0)$,'))
    add(('eq', 'rule', r'u\ge T\big(f_o^{+}+2\sigma_f(f_o^{+})\big);\qquad\text{for }f_o>f_{\mathrm{hi}},\ '
                       r'f_o^{-}=\min(f_o,1):\quad u\le T\big(f_o^{-}-2\sigma_f(f_o^{-})\big),'))
    add(('stmt', '', r'and a report "$<L_1$" or "$>L_2$" gives the same events with $f_o$ replaced by the fraction '
                     r'of the limit. Every report is thus a reading or an event of Theorem 1.'))
    add(('proof', r'(i) By Lemma 2, $\mathcal{W}_\kappa$ is a sublevel set of a quasi-convex continuous function that '
                  r'tends to infinity at both ends, hence a closed interval inside $(0,1)$; sublevel sets grow with '
                  r'the level. (ii) A first-order expansion gives $T(f_o)=T(f)+T^{\prime}(f)(f_o-f)+o(|f_o-f|)$ with '
                  r'$|T^{\prime}|=1/J$, and $f_o-f$ has the standard deviation $\sigma_f$; with Theorem 2(i), '
                  r'$T(f)-\bar z_j=g^{\top}x+\nu$. The bound is the definition of the window. (iii) Under the same '
                  r'first-order Gaussian error, $f\le f_o^{+}+2\sigma_f$ holds with probability about 0.977, and '
                  r'Theorem 2(ii) maps the event on $f$ to the event on $u$.'))
    add(('p', r'The window is a property of the geometry, the width, the roughness and the laboratory, not of the '
              r'data. It can therefore be computed once for each well and fixed before any sample is taken, which '
              r'matters for the evidence of Section <<s_evid>>. Inside it, a value is worth almost a perfect reading; '
              r'outside it, a value is worth what a reporting limit would say, and the rule takes no more from '
              r'it.'))

    # ------------------------------------------------------------------------------------------- 3.4 worth
    add(('h2', '#. What a sample is worth for a goal <<s_worth>>'))
    add(('p', r'Before a sample is taken, the question is how much it will tell about the goal, and how much is lost '
              r'when the laboratory reports a class or a switch instead of a value. Let the current law be '
              r'$x\sim\mathcal{N}(m,S)$, the goal $\gamma=v^{\top}x$ and the new sample $u=\bar z_j+g^{\top}x+\nu$. '
              r'Standardise the latent value, $Z=(u-\bar z_j-g^{\top}m)/\sigma_u$ with $\sigma_u^{2}=g^{\top}Sg+s^{2}$, '
              r'and let a report cut the real line of $Z$ into cells $(a_k,b_k)$, each of which is either exact '
              r'(the report gives $Z$) or coarse (the report gives only the cell).'))
    add(('stmt', 'Theorem 3 (worth of a report).',
         r'With $\beta=v^{\top}Sg/\sigma_u$, the expected posterior variance of the goal after the report $\mathcal{R}$ '
         r'is'))
    add(('eq', 'psi', r'\mathrm{E}\,\mathrm{Var}(\gamma\mid\mathcal{R})=\mathrm{Var}\,\gamma-\beta^{2}\Psi,\qquad '
                      r'\Psi=\sum_{\text{exact}}\big[\Phi(b_k)-\Phi(a_k)+a_k\phi(a_k)-b_k\phi(b_k)\big]+'
                      r'\sum_{\text{coarse}}\frac{(\phi(a_k)-\phi(b_k))^{2}}{\Phi(b_k)-\Phi(a_k)} ,'))
    add(('stmt', '', r'where $\Psi=\mathrm{E}[(\mathrm{E}[Z\mid\mathcal{R}])^{2}]\in[0,1]$ is the information fraction '
                     r'of the report: 1 for an exact reading, 0 for no report.'))
    add(('proof', r'$(\gamma,Z)$ is jointly Gaussian with $\mathrm{Cov}(\gamma,Z)=\beta$, so $\gamma=v^{\top}m+\beta Z+\gamma^{\perp}$ '
                  r'with $\gamma^{\perp}$ Gaussian and uncorrelated with, hence independent of, $Z$. The report is a function of '
                  r'$Z$, so $\gamma^{\perp}$ is independent of $\mathcal{R}$ and of $Z$ given $\mathcal{R}$, and '
                  r'$\mathrm{Var}(\gamma\mid\mathcal{R})=\beta^{2}\mathrm{Var}(Z\mid\mathcal{R})+\mathrm{Var}\,\gamma^{\perp}$. '
                  r'Taking expectations, $\mathrm{E}\,\mathrm{Var}(Z\mid\mathcal{R})=1-\mathrm{E}[(\mathrm{E}[Z\mid'
                  r'\mathcal{R}])^{2}]$ and $\mathrm{Var}\,\gamma=\beta^{2}+\mathrm{Var}\,\gamma^{\perp}$ give Eq. [[psi]]. An '
                  r'exact cell contributes $\mathrm{E}[Z^{2};a_k<Z<b_k]$ and a coarse cell $\Pr\{a_k<Z<b_k\}'
                  r'(\mathrm{E}[Z\mid a_k<Z<b_k])^{2}$; both follow from the integrals of Corollary 1.'))
    add(('p', r'Theorem 3 is exact for the Gaussian law $\mathcal{N}(m,S)$ although the posterior after a coarse report '
              r'is not Gaussian. It separates two factors: $\beta^{2}$, how much the place and time of the sample '
              r'say about the goal, which is the same for every report, and $\Psi$, how much of that the report '
              r'keeps, which depends only on where the thresholds of the report sit in the predictive law of the '
              r'sample. Design criteria for linear Gaussian goals ' + cite('lindley1956', 'chaloner1995',
                                                                          'attia2018') +
              r' see only $\beta^{2}$. For a laboratory analysis, Eq. [[psi]] with the window as its exact cell is '
              r'an approximation with two errors of opposite sign: it leaves out the error of the analysis inside '
              r'the window, which overstates the information, and it coarsens the events of the rule of '
              r'Proposition 1, which are sharper than the edges of the window, to those edges, which understates '
              r'it. Section <<s_verif>> measures both.'))
    add(('stmt', 'Corollary 2 (switches, classes, windows).',
         r'(a) A switch at the standardised threshold $a$ has $\Psi=\lambda(a)\lambda(-a)$ with $\lambda(a)='
         r'\phi(a)/\Phi(-a)$, which is largest at the predictive median, where $\Psi=2/\pi$. (b) Among reports whose '
         r'$K$ cells are all coarse (no exact cell), $\Psi\le1-D_K^{*}$, where $D_K^{*}$ is the smallest mean squared error of a '
         r'$K$-level quantiser of the standard normal law, attained by the quantiser of Lloyd and Max; '
         r'$1-D_K^{*}=0.6366$, $0.8098$, $0.8825$ and $0.9655$ for $K=2$, 3, 4 and 8. (c) A value censored below '
         r'$a$ (Tobit) has $\Psi=\Phi(-a)+a\phi(a)+\phi(a)^{2}/\Phi(a)$, and a value read inside the window '
         r'$(a,b)$ and censored outside it has'))
    add(('eq', 'psiwin', r'\Psi=\Phi(b)-\Phi(a)+a\phi(a)-b\phi(b)+\frac{\phi(a)^{2}}{\Phi(a)}+\frac{\phi(b)^{2}}'
                         r'{\Phi(-b)} .'))
    add(('proof', r'(a) Eq. [[psi]] with two coarse cells gives $\phi(a)^{2}/(\Phi(a)\Phi(-a))=\lambda(a)\lambda(-a)$. '
                  r'With $\lambda^{\prime}=\lambda(\lambda-a)$, the derivative of $\log\Psi$ at $a$ is $\lambda(a)-\lambda(-a)-2a$. '
                  r'The derivative of the inverse Mills ratio lies in $(0,1)$ ' + cite('sampford1953') + r', so by '
                  r'the mean value theorem $\lambda(a)-\lambda(-a)<2a$ for $a>0$, and the reverse for $a<0$: $\Psi$ '
                  r'increases up to $a=0$ and decreases after it, with $\Psi(0)=\phi(0)^{2}/(1/4)=2/\pi$. (b) For coarse '
                  r'cells $\Psi=1-\mathrm{E}\,\mathrm{Var}(Z\mid\text{cell})$, one minus the mean squared error of '
                  r'the quantiser that maps each cell to its conditional mean; the smallest such error over '
                  r'$K$-cell partitions is $D_K^{*}$ ' + cite('max1960', 'lloyd1982') + r', and the numbers are those '
                  r'of the Lloyd algorithm (Section <<s_verif>>). (c) Eq. [[psi]] with one exact and one or two coarse '
                  r'cells.'))
    add(('p', r'Corollary 2(a) is the factor $2/\pi$ of the sign-of-innovation filter ' + cite('ribeiro2006') +
              r', obtained here as the best case of a family: a conductivity alarm set at 250 mg/L sits at the '
              r'predictive median only by chance, and its worth falls fast away from it. A map with four classes '
              r'keeps at most 88% of what a value keeps; a laboratory value whose window covers the predictive law '
              r'keeps almost all.'))
    return B
