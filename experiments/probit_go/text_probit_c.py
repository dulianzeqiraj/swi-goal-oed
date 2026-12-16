"""PROBIT-GO article, part C: dropping and clipping, the width of the mixing zone and the evidence, the exact filter
and the computation (Sections 3.5 to 3.8). Statements and proofs only."""
from probit_common import cite, cite_t


def part(R, s):
    B = []
    add = B.append

    # ------------------------------------------------------------------------------------------- 3.5 drop/clip
    add(('h2', '#. What dropping and clipping cost <<s_drop>>'))
    add(('p', r'Two practices remove the events from the data: dropping the censored samples, and clipping them, that '
              r'is, reading a censored sample as the value of its limit. Both can be judged in one dimension. Let '
              r'$\zeta\sim\mathcal{N}(\mu,\sigma^{2})$, $u=\zeta+\nu$, $\sigma_u^{2}=\sigma^{2}+s^{2}$ and '
              r'$\rho^{2}=\sigma^{2}/\sigma_u^{2}$, and let the sample be censored when $u>t$ (fresher than the window '
              r'or the reporting limit), with $a=(t-\mu)/\sigma_u$ and $\lambda(a)=\phi(a)/\Phi(-a)$.'))
    add(('stmt', 'Proposition 2 (dropping and clipping).',
         r'(i) Conditionally on censoring, the exact posterior mean of $\zeta$ is $\mu+(\sigma^{2}/\sigma_u)'
         r'\lambda(a)$, so dropping the sample has the bias $-(\sigma^{2}/\sigma_u)\lambda(a)$; averaged over all '
         r'samples, censored or not, the bias is $-(\sigma^{2}/\sigma_u)\phi(a)$. (ii) Conditionally on '
         r'censoring, clipping gives the mean $\mu+\rho^{2}(t-\mu)$ and the variance $\sigma^{2}(1-\rho^{2})$, so '
         r'its bias, and the exact posterior variance that it understates, are'))
    add(('eq', 'clip', r'b_{\mathrm{clip}}=-\rho^{2}\sigma_u\big(\lambda(a)-a\big),\qquad '
                       r'\mathrm{Var}(\zeta\mid u>t)=\sigma^{2}(1-\rho^{2})+\rho^{4}\sigma_u^{2}\big[1+a\lambda(a)-'
                       r'\lambda(a)^{2}\big]>\sigma^{2}(1-\rho^{2}).'))
    add(('stmt', '', r'Clipping is biased towards the limit and overconfident; its bias grows without bound as the '
                     r'censored share grows ($a\to-\infty$). The bias of dropping, given censoring, grows as '
                     r'censoring becomes rare ($a\to\infty$, where $\lambda(a)\sim a$), and its average over all '
                     r'samples is largest at $a=0$, when half of the samples are censored.'))
    add(('proof', r'$\mathrm{E}[\zeta\mid u]=\mu+\rho^{2}(u-\mu)$ and $\mathrm{Var}(\zeta\mid u)=\sigma^{2}(1-\rho^{2})$. '
                  r'The tower rule and $\mathrm{E}[u\mid u>t]=\mu+\sigma_u\lambda(a)$ give the exact mean; the prior '
                  r'mean $\mu$ is what remains after dropping. Censoring has the probability $\Phi(-a)$ and the other '
                  r'samples are read without bias, so the average bias is $\Phi(-a)\lambda(a)=\phi(a)$ '
                  r'times $-\sigma^{2}/\sigma_u$, largest at $a=0$. Clipping is the Gaussian '
                  r'update with $u=t$. The law of total variance and $\mathrm{Var}(u\mid u>t)=\sigma_u^{2}[1+a\lambda(a)'
                  r'-\lambda(a)^{2}]$, which is positive, give Eq. [[clip]]; $\lambda(a)-a>0$ and $\lambda(a)-a\sim|a|$ '
                  r'as $a\to-\infty$.'))
    add(('p', r'Neither error averages out over samples, because censoring is informative: whether a sample is '
              r'censored depends on the depth that the sample is meant to measure. The substitution of a value inside '
              r'the censored range (half the limit, say) lies between the two practices and inherits both faults ' +
              cite('helsel2006', 'shumway2002') + r'.'))

    # ------------------------------------------------------------------------------------------- 3.6 width, evidence
    add(('h2', '#. The width of the mixing zone and the evidence <<s_evid>>'))
    add(('p', r'The transform depends on the width $w$ and the readings on the roughness $s$, and neither is known '
              r'well. The structure of the data decides whether they can be learned.'))
    add(('stmt', 'Theorem 4 (width from one depth).',
         r'Let $K$ point samples at one depth $z_0$ read a static $\zeta$ with independent roughness, and let their '
         r'fractions be exact. (i) The likelihood of $(\zeta,w,s)$ depends only on $\theta_1=(z_0-\zeta)/w$ and '
         r'$\theta_2=s/w$; it is constant along every ray $\{(z_0-\theta_1w,\,w,\,\theta_2w):w>0\}$, so no number of '
         r'samples at one depth identifies $w$ or $s$. Along the ray the posterior of $w$ follows the prior of '
         r'$\zeta$: $w$ is known to within about $\sigma/|\theta_1|$ for a prior standard deviation $\sigma$ of '
         r'$\zeta$, and not at all when the samples sit at the centre of the zone. (ii) Samples at two depths '
         r'$z_a\neq z_b$ identify $(\zeta,w,s)$. (iii) With $s$ known, one depth identifies $w$.'))
    add(('proof', r'(i) $\Phi^{-1}(f_k)=(z_0-\zeta-\nu_k)/w=\theta_1-\theta_2\varsigma_k$ with independent standard '
                  r'normal $\varsigma_k$, and the map $f\mapsto\Phi^{-1}(f)$ does not involve the parameters; the law '
                  r'of the data is that of $K$ independent $\mathcal{N}(\theta_1,\theta_2^{2})$ variables. On the ray '
                  r'the prior density of $\zeta$ at $z_0-\theta_1w$ is the only factor that varies with $w$ apart from '
                  r'the priors of $w$ and $s$, and it is flat in $w$ when $\theta_1=0$. (ii) The two means '
                  r'$\theta_{1a}=(z_a-\zeta)/w$ and $\theta_{1b}=(z_b-\zeta)/w$ give $w=(z_a-z_b)/(\theta_{1a}-\theta_{1b})$, '
                  r'then $\zeta$ and $s=\theta_2w$; distinct parameters give distinct laws, which is identification '
                  r'in the sense of ' + cite_t('rothenberg1971') + r'. (iii) $w=s/\theta_2$.'))
    add(('p', r'A screen of known length breaks the scale invariance, since $\ell/w$ enters $\bar f$, but only weakly. '
              r'Multilevel wells with ports at several depths are what identifies the width; a supply well sampled '
              r'many times does not. The width and the roughness are then hyperparameters, and Theorem 1(iii) gives '
              r'their evidence.'))
    add(('stmt', 'Proposition 3 (evidence of hyperparameters and of screens).',
         r'Let $\vartheta$ collect hyperparameters ($w$, $s$, the end-members, the screen assigned to a well), let '
         r'the partition of the reports into readings and events be fixed independently of $\vartheta$, for instance '
         r'by windows fixed in fractions, and let the errors of the analyses be independent between samples. Then '
         r'the evidence of the reports is'))
    add(('eq', 'evtheta', r'p(D\mid\vartheta)=\prod_{\text{readings}}\frac{|T_\vartheta^{\prime}(f_{o,i,\vartheta})|}'
                          r'{\Delta C_\vartheta}\;\mathcal{N}\big(y_\vartheta;H\mu,\,HPH^{\top}+R_\vartheta\big)\;'
                          r'\Pi\big(\mathrm{lo}_\vartheta,\mathrm{hi}_\vartheta;Gm_\vartheta,\Sigma_{V,\vartheta}\big),'))
    add(('stmt', '', r'with $f_{o,i,\vartheta}$ the measured fraction of reading $i$ computed with the end-members of '
                     r'$\vartheta$, $\Delta C_\vartheta$ their difference, $y_{\vartheta,i}=T_\vartheta(f_{o,i,'
                     r'\vartheta})-\bar z_{j(i)}$ and $R_\vartheta=\mathrm{diag}(s^{2}+\tau_\vartheta(f_{o,i,'
                     r'\vartheta})^{2})$. It is exact for events whose edges are exact, such as classes and switches, '
                     r'and holds to first order in the error of the analysis for the readings; for a reporting limit '
                     r'or a value outside its window it is the evidence of the event that replaces the report in '
                     r'Proposition 1(iii). Posteriors of $\vartheta$ and Bayes factors between hypotheses, such as two '
                     r'screens of a well, follow by integration over the prior of $\vartheta$ ' + cite('kass1995') +
                     r'. If the partition depended on $\vartheta$, the evidences under two values would be densities '
                     r'with respect to different measures and could not be compared.'))
    add(('proof', r'A reading is a monotone function $y=T_\vartheta(f_{o,\vartheta})-\bar z_j$ of the measured value '
                  r'$C_o$, with $f_{o,\vartheta}=(C_o-C_{f,\vartheta})/\Delta C_\vartheta$; by Proposition 1(ii) and '
                  r'Theorem 1 it is, to first order, a linear Gaussian reading, so the density of $C_o$ is that of $y$ '
                  r'times $|\mathrm{d}y/\mathrm{d}C_o|=|T_\vartheta^{\prime}(f_{o,\vartheta})|/\Delta C_\vartheta$, and '
                  r'the readings are independent given the state because the roughness and the errors of the '
                  r'analyses are. A class or a switch is the event that the fraction lies between two edges, and '
                  r'Theorem 1(iii) gives its probability exactly; a reporting limit or a value outside its window '
                  r'enters through the event of Proposition 1(iii), whose probability Theorem 1(iii) gives in the '
                  r'same way. With a fixed partition, the product is a density of the reports with respect to the '
                  r'product of Lebesgue measure on the values read and counting measure on the events, a measure '
                  r'that does not depend on $\vartheta$.'))
    add(('p', r'When the end-members are not in $\vartheta$, their errors enter $\sigma_f$ through Eq. [[sdf]], and '
              r'the independence between samples is an approximation, because every analysis is converted with '
              r'the same end-members; putting the end-members in $\vartheta$, as Proposition 3 allows, removes it.'))

    # ------------------------------------------------------------------------------------------- 3.7 filter
    add(('h2', '#. Monitoring over time: the exact filter <<s_filter>>'))
    add(('p', r'In monitoring, samples arrive in campaigns, and every event of every past campaign is a constraint on '
              r'a past state. Theorem 1 applies to the whole record at once, but it would grow with every campaign. '
              r'The latent values make it recursive.'))
    add(('stmt', 'Theorem 5 (exact filter).',
         r'Let the state follow Eq. [[dyn]], and let every event $i$ be the latent value $V_i=g_i^{\top}x_{k_i}+\eta_i$, '
         r'$\eta_i\sim\mathcal{N}(0,s^{2})$, known to lie in $[\mathrm{lo}_i,\mathrm{hi}_i]$, with $k_i$ the campaign of event $i$; let $Y_k$ be the '
         r'readings (including the transformed values read inside their windows) up to $t_k$. (i) Given $Y_k$, the '
         r'vector $(x_k,V_1,\dots,V_{d_k})$, with $d_k$ the number of events up to $t_k$, is Gaussian, $\mathcal{N}(\hat\mu_k,\Gamma_k)$, computed by a Kalman filter on the '
         r'augmented vector: a prediction moves $x$ and holds the latent values, a reading uses $[H_k,0]$, and an '
         r'event appends $V=g^{\top}x+\eta$. The law of $x_k$ given $Y_k$ and every event is that of Theorem 1, with '
         r'$m$, $S$, $\Sigma_V$ and $SG^{\top}$ the blocks of $(\hat\mu_k,\Gamma_k)$. (ii) Split the events into old ones $O$ '
         r'(older than $L$ campaigns) and recent ones $\bar O$, and write the conditional mean of a goal $v^{\top}x_k$ '
         r'given all latent values as $\mathrm{const}+b_O^{\top}V_O+b_{\bar O}^{\top}V_{\bar O}$. If the filter of the readings '
         r'is exponentially stable, $\|\mathcal{A}(k,k^{\prime})\|\le c_{\mathcal{A}}\chi^{k-k^{\prime}}$, $\chi<1$, for the transition $\mathcal{A}(k,k^{\prime})=\prod_{l=k^{\prime}+1}^{k}'
         r'(I-\mathcal{K}_lH_l)F$ (later factors on the left), with $\mathcal{K}_l$ the gain of the readings at campaign $l$, also when the recent latent values are added as readings, then'))
    add(('eq', 'decay', r'\|b_O\|_2\le\frac{c_{\mathcal{A}}\,\|v\|}{s^{2}}\Big(\sum_{i\in O}\chi^{2(k-k_i)}\,\|P_{k_i}g_i\|^{2}'
                        r'\Big)^{1/2},'))
    add(('stmt', '', r'with $P_{k}$ the covariance of the state given $Y_k$: the influence of the old events decays '
                     r'geometrically with their age. (iii) If the law of $V_O$ given $V_{\bar O}$ is replaced by any other law '
                     r'$\tilde V_O$ (a Gaussian, say), coupled with $V$ so that $V_{\bar O}$ is kept, the law of the goal '
                     r'changes by at most $W_2\le\|b_O\|_2\,(\mathrm{E}\|V_O-\tilde V_O\|^{2})^{1/2}$ in the Wasserstein '
                     r'distance of order 2.'))
    add(('proof', r'(i) The latent values do not change in time, and every reading, prediction and new latent value is '
                  r'linear with independent Gaussian noise, so the augmented vector given $Y_k$ is Gaussian and the '
                  r'Kalman recursion on it is exact. The events are a box for the latent block, and Theorem 1 with no '
                  r'further readings gives the law of $x_k$. (ii) By the partitioned inverse of the covariance of the latent values, '
                  r'$b_O^{\top}=\mathrm{Cov}(v^{\top}x_k,V_O\mid V_{\bar O},Y_k)\,\mathrm{Var}(V_O\mid V_{\bar O},Y_k)^{-1}$. The '
                  r'noises $\eta_O$ are independent of the states, of the readings and of $V_{\bar O}$, so '
                  r'$\mathrm{Var}(V_O\mid V_{\bar O},Y_k)\succeq s^{2}I$ and $\|b_O\|_2\le\|\mathrm{Cov}(v^{\top}x_k,V_O\mid '
                  r'V_{\bar O},Y_k)\|_2/s^{2}$. The events of $\bar O$ are later than those of $O$, so at $k_i$, $\mathrm{Cov}(x_{k_i},'
                  r'V_i\mid Y_{k_i})=P_{k_i}g_i$. After $k_i$, the cross-covariance of the state with the unread value '
                  r'$V_i$ is multiplied by $F$ at each prediction and by $I-\mathcal{K}H$ at each reading, including the readings '
                  r'$V_{\bar O}$, because the noise of each reading is independent of $V_i$; hence it equals $\mathcal{A}(k,k_i)'
                  r'P_{k_i}g_i$, which gives Eq. [[decay]]. Exponential stability holds under uniform detectability '
                  r'and stabilisability ' + cite('anderson1981') + r', which added readings with noise variance at '
                  r'least $s^{2}$ preserve. (iii) Conditionally on the latent values, the goal is the conditional mean '
                  r'plus an independent Gaussian, so the coupling changes it by $b_O^{\top}(V_O-\tilde V_O)$, and the '
                  r'Cauchy-Schwarz inequality bounds its second moment.'))
    add(('p', r'Theorem 5 justifies two economies. Old events can be folded into the Gaussian law by moment matching '
              r'(assumed density), the step that the Tobit Kalman filter ' + cite('allik2016') + r' takes at every '
              r'reading; Eq. [[decay]] bounds the cost through the coupling of (iii), but it does not bound the effect '
              r'of folding on the dependence between old and recent events, which Section <<s_verif>> measures. And '
              r'events that the Gaussian law already satisfies can be pruned.'))
    add(('stmt', 'Lemma 3 (pruning).',
         r'Let $A$ be an event and $B_j$ finitely many events, $B=\bigcap_jB_j$, with $\Pr(A\cap B)>0$. The laws '
         r'conditioned on $A\cap B$ and on $A$ differ in total variation by $\Pr(B^{c}\mid A)\le\sum_j\Pr(B_j^{c})/'
         r'\Pr(A)$. Dropping events whose probabilities under the Gaussian law of the latent values exceed '
         r'$1-\epsilon_j$ therefore changes the exact law of the state, and of every goal, by at most '
         r'$\sum_j\epsilon_j/\Pr(A)$ in total variation, with $A$ the events kept.'))
    add(('proof', r'With $\mathbb{P}_A=\Pr(\cdot\mid A)$, the law conditioned on $A\cap B$ has the density '
                  r'$1_B/\mathbb{P}_A(B)$ with respect to $\mathbb{P}_A$, so the total variation is $\frac12\int|1_B/'
                  r'\mathbb{P}_A(B)-1|\,\mathrm{d}\mathbb{P}_A=\frac12[(1-\mathbb{P}_A(B))+\mathbb{P}_A(B^{c})]='
                  r'\mathbb{P}_A(B^{c})$, and $\mathbb{P}_A(B^{c})=\Pr(B^{c}\cap A)/\Pr(A)\le\Pr(B^{c})/\Pr(A)$, with '
                  r'$\Pr(B^{c})\le\sum_j\Pr(B_j^{c})$ by the union bound. The law of the state given the latent '
                  r'values is the Gaussian law of Theorem 1(i), a Markov kernel, and total variation does not grow '
                  r'under Markov kernels; the same holds for a goal.'))

    # ------------------------------------------------------------------------------------------- 3.8 computation
    add(('h2', '#. Computation <<s_comp>>'))
    add(('p', r'Everything above reduces to box probabilities of a multivariate normal law and to the moments of the '
              r'truncated law. They are computed by the separation of variables of ' + cite_t('genz1992') + r': '
              r'with the Cholesky factor $\Lambda$ of $\Sigma_V$, a point $\mathbf{h}$ of the unit cube gives '
              r'$\varsigma_i=\Phi^{-1}(\Phi(a_i^{-})+h_i(\Phi(a_i^{+})-\Phi(a_i^{-})))$ with $a_i^{-}$ and $a_i^{+}$ the '
              r'standardised bounds of variable $i$ given $\varsigma_1,\dots,\varsigma_{i-1}$, and the weight '
              r'$\prod_i(\Phi(a_i^{+})-\Phi(a_i^{-}))$ '
              r'has the box probability as its mean. The variables are ordered so that the one with the smallest '
              r'conditional probability comes first ' + cite('genz2009') + r', the points form a randomly shifted '
              r'Richtmyer lattice with the baker’s transform, the standard error comes from the shifts, differences '
              r'of $\Phi$ are taken on the side of the smaller tail and the weights are summed on the logarithmic '
              r'scale, so that boxes of probability $10^{-100}$ do not underflow. The points with their weights are '
              r'a weighted sample of the truncated law, the importance sampler of Geweke, Hajivassiliou and Keane ' +
              cite('hajivassiliou1996', 'keane1994') + r', which gives the moments of Theorem 1(iv) and, '
              r'conditionally on each point, the goal distribution of Theorem 1(v) in closed form. Minimax tilting ' +
              cite('botev2017') + r' would serve for very small probabilities in high dimension; it was not needed '
              r'here. One event uses Corollary 1. The cost of $r$ shifts of $M$ points is $O(rMd^{2})$, small beside '
              r'a Kalman step for the state dimensions of aquifer models.'))
    add(('p', r'The transform $T$ is closed-form for points and Gaussian weights. For a box it is found by '
              r'bracketing and a safeguarded Newton iteration on the probit scale, with $\mathcal{G}$ evaluated '
              r'through the scaled complementary error function in the lower tail and its asymptotic series beyond '
              r'$-20$, so that fractions down to $10^{-300}$ invert to round-off. The window of Proposition 1 is found '
              r'by golden-section search for the minimum of $\tau$ on the probit scale, which Lemma 2 makes unique, '
              r'and by bisection on each side.'))
    add(('p', r'The statements combine into one procedure per campaign, Algorithm 1. Its steps are exact except '
              r'for the Monte Carlo error of the box probabilities, which is reported, and for the folding and '
              r'pruning of step 6, which Theorem 5 and Lemma 3 bound.'))
    for t in (
            r'Algorithm 1, step 1 (prediction). Move the Gaussian law $\mathcal{N}(\hat\mu_k,\Gamma_k)$ of the state and of '
            r'the latent values still carried to the time of the campaign by Eq. [[dyn]]; the latent values are '
            r'held (Theorem 5(i)).',
            r'Step 2 (model of each sample). From the screen and its inflow weights form $\bar f$ (Lemma 1); from '
            r'the laboratory form $\sigma_f$, the transformed error $\tau$ and the window $\mathcal{W}_\kappa$ '
            r'(Proposition 1). When hyperparameters or screens are to be compared, fix the window in fractions at '
            r'a reference width and roughness (Proposition 3).',
            r'Step 3 (reading or event). A value inside its window becomes the reading $T(f_o)$ with the noise '
            r'variance $s^{2}+\tau(f_o)^{2}$; a value outside its window, a value beyond a reporting limit, a class '
            r'and a switch become the event $u\in[T(b),T(a)]$ of the fractions they allow, with the noise variance '
            r'$s^{2}$ (Theorem 2).',
            r'Step 4 (update). Read the readings by a Kalman step on the augmented vector and append one latent '
            r'value per event (Theorem 5(i)); the law of the state is then that of Theorem 1.',
            r'Step 5 (products). Compute the box probabilities by separation of variables, and from them the '
            r'evidence, the posterior moments and the probability that a goal exceeds a limit, Eq. [[goalcdf]].',
            r'Step 6 (economy). Prune the events whose probability under the current Gaussian law exceeds '
            r'$1-\epsilon$ (Lemma 3), and fold into the Gaussian law the events older than $L$ campaigns '
            r'(Theorem 5(ii)).',
            r'Step 7 (design). Before the next campaign, rank the candidate samples by $\beta^{2}\Psi$ '
            r'(Theorem 3) and, when the width or the roughness is uncertain, by the expected posterior variance '
            r'of the goal with the hyperparameters integrated, using the evidence of Proposition 3.'):
        add(('b', t))
    return B
