# TRASHËGIMIA-GO: Propositions 4 to 9, with proofs and numerical tests

The second part of the experiment rests on six propositions. This file states and proves them, and names for each the
code that tests it and the result of the test. The numbers are those of `out/run_log2.txt` and
`out/figs2/log_tr2.txt`; `README.md` gives the full results. Propositions 1 and 2 are in
`experiments/defteri_go/README.md` and Proposition 3 in `README.md`.

## Setting and notation

**Model.** Flow and transport are coupled through the density. The state of step $`k`$ is the seawater fraction
$`c^k`$ of every cell (0 fresh, 1 seawater) and the heads $`h^k`$. One implicit Euler step of a quarter of a year
solves the flow equation and the transport equation together by Newton iterations:

```math
F(h^k, c^k) = 0, \qquad R(c^k;\, q^k, c^{k-1}) = A(q^k)\, c^k - S\, c^{k-1} - b(q^k) = 0, \qquad q^k = q(h^k, c^k).
```

Here $`q^k`$ are the face fluxes, $`S`$ is the diagonal storage matrix, $`A(q)`$ collects storage, upwind advection,
dispersion and the sinks, and $`b(q)`$ is the seawater that enters through the open boundaries. For given fluxes the
transport residual $`R`$ is affine in $`(c^k, c^{k-1})`$; the fluxes themselves depend on $`c^k`$ because salt water
is denser.

**Sample.** The sample is the pumped water in mid-2001 (step $`n = 146`$), $`G = o^{\top} c^{n}`$, with weights
$`o \ge 0`$ on the screened cells. Its chloride is $`\mathrm{Cl} = \mathrm{Cl}_f + \Delta C\, G`$ with
$`\mathrm{Cl}_f = 30`$ and $`\Delta C = 19\,320`$ mg/L. The observed value is $`G^{*} = 0.08884`$, that is 1746.4
mg/L.

**Unknowns.** The freshwater inflow from the land, $`Q`$, and the relic seawater saturation $`x`$ of the 200 cells of
the low-permeability zone at the onset, $`c^0 = c^{\mathrm{nat}} + (1 - c^{\mathrm{nat}}) \odot x`$, where
$`c^{\mathrm{nat}}(Q)`$ is the natural steady state. The first part took $`x`$ uniform, $`x = a`$; here $`x`$ is any
field with values in [0, 1].

**Two questions, two numbers.** The relic share ρ is the share of the salt of the sample that was relic salt at the
onset; it answers the question of provenance. The caused share κ compares the sample with its natural counterpart
$`G_N`$, the water at the same place and time in a run that starts from the same onset field and never pumps; it
answers the question of responsibility:

```math
\rho = \frac{w_L^{\top}\,(c^0 - c^{\mathrm{nat}})}{G}, \qquad \kappa = \frac{\mathrm{Cl}(G) - \mathrm{Cl}(G_N)}{\mathrm{Cl}(G)} = k_f \left(1 - \frac{G_N}{G}\right), \qquad k_f = \frac{\Delta C\, G}{\mathrm{Cl}(G)} = 0.983 .
```

## Proposition 4 (ledger and lever)

Let $`(c^k, h^k)`$, $`k = 1,\dots,n`$, be the converged trajectory from $`c^0`$, with $`A_k = A(q^k)`$ and $`K_k`$ the
Jacobian of the coupled step with respect to $`(c^k, h^k)`$.

* (a) Ledger. With $`A_n^{\top}\lambda_L^{n} = o`$, $`A_k^{\top}\lambda_L^{k} = S\lambda_L^{k+1}`$ for $`k < n`$,
  and $`w_L = S\lambda_L^{1}`$, the identity

  ```math
  G = w_L^{\top}c^0 + \sum_{k=1}^{n} (\lambda_L^{k})^{\top}\,b(q^k)
  ```

  holds exactly, and $`w_L \ge 0`$ when every $`A_k`$ is an M-matrix.

* (b) Lever. With $`K_n^{\top}(\lambda^{n}, \mu^{n}) = (o, 0)`$,
  $`K_k^{\top}(\lambda^{k}, \mu^{k}) = (S\lambda^{k+1}, 0)`$ for $`k < n`$, and $`w_V = S\lambda^{1}`$, the gradient
  of the sample is $`\partial G / \partial c^0 = w_V`$.

* (c) Difference. With $`C_k = \partial R / \partial q`$ on the trajectory,

  ```math
  w_V - w_L = -\sum_{k=1}^{n} \left(\frac{\partial q^k}{\partial c^0}\right)^{\top} C_k^{\top}\,\lambda_L^{k}.
  ```

  The two coincide when the fluxes do not depend on the concentrations.

**Proof.** (a) is Proposition 1 of DEFTERI-GO: multiply the transport equation of step $`k`$ by $`\lambda_L^{k}`$ and
sum; the terms telescope, and the inverse of an M-matrix is non-negative. (b) A change of the onset field changes step
$`k`$ by $`K_k\,(\delta c^k, \delta h^k) = (S\,\delta c^{k-1}, 0)`$, since the previous state enters only through the
storage term. Hence

```math
o^{\top}\delta c^n = (\lambda^n, \mu^n)^{\top} K_n\,(\delta c^n, \delta h^n) = (S\lambda^{n})^{\top}\delta c^{n-1},
```

and repeating the step down to $`k = 1`$ gives $`\delta G = (S\lambda^{1})^{\top}\delta c^0`$. (c) Differentiate
$`R(c^k; q^k, c^{k-1}) = 0`$: $`A_k\,\delta c^k + C_k\,\delta q^k - S\,\delta c^{k-1} = 0`$. Multiplying by
$`\lambda_L^{k}`$ and summing as in (a) gives

```math
\delta G = w_L^{\top}\delta c^0 - \sum_{k=1}^{n} (\lambda_L^{k})^{\top} C_k\,\delta q^k,
```

and $`\delta q^k = (\partial q^k / \partial c^0)\,\delta c^0`$. ∎

**Reading.** The ledger is a distribution: its weights are non-negative and, together with the seawater that entered
later, they add up to the sample. It is exact, and it says nothing about what would happen under another onset field.
The lever is a derivative: it can be negative, it is exact only to first order, and it is the object that calibration,
Jacobians and design need.

**Numerical test.**

* **Files.** `tr_footprint.m` (ledger), `tr2_lever.m` (lever), `tr2_tangent.m` (tangent-linear model),
  `tr2_point.m`.
* **Ledger.** At the truth of the test case its weights sum to 0.9993, and no cell of 1000 is negative.
* **Lever.** Over the 24 inflows it agrees with central differences of two extra runs to 1.6e-4, and with the
  tangent-linear model to 7.9e-15 (dot-product test).
* **Difference.** The ledger exceeds the lever by 2.2 to 16.0 % in the derivative of the sample with respect to a
  uniform relic saturation.

## Proposition 5 (inheritance and changed paths)

Let two onset fields $`c_0^0`$ and $`c_1^0`$ have converged trajectories $`(c_0^k, q_0^k)`$ and $`(c_1^k, q_1^k)`$,
and let $`\lambda_0^{k}`$ and $`w_{L,0}`$ be the ledger multipliers and the ledger of the first. Then, for a change of
any size,

```math
G_1 - G_0 = w_{L,0}^{\top}(c_1^0 - c_0^0) + \sum_{k=1}^{n} (\lambda_0^{k})^{\top} d^k,
```

where

```math
d^k = R(c_1^k;\, q_0^k, c_1^{k-1}) = [A(q_0^k) - A(q_1^k)]\,c_1^k - [b(q_0^k) - b(q_1^k)].
```

To first order the second term is $`(w_V - w_L)^{\top}(c_1^0 - c_0^0)`$.

**Proof.** The first trajectory satisfies $`A(q_0^k) c_0^k = S c_0^{k-1} + b(q_0^k)`$. By the definition of $`d^k`$
the second satisfies $`A(q_0^k) c_1^k = S c_1^{k-1} + b(q_0^k) + d^k`$. Subtract, multiply by $`\lambda_0^{k}`$ and
sum over $`k`$; the terms telescope as in Proposition 4. The second form of $`d^k`$ follows from
$`R(c_1^k; q_1^k, c_1^{k-1}) = 0`$. ∎

**Reading.** The first term is the inheritance: the change of the onset salt carried to the sample along the paths of
the reference trajectory. The vector $`d^k`$ is the salt of the second trajectory that the change of the flow field
moves in step $`k`$, and the second term carries it to the sample along the same reference paths. Nothing is
linearized.

**Numerical test.**

* **Files.** `tr2_identity.m`, `tr2_audit.m`.
* **Closure.** On the twelve random fields of the first part, which change the sample by 33 to 975 mg/L, the
  identity closes to 6.7e-14.
* **Size of the second term.** The changed paths carry 4.8 to 28.3 % of the inheritance term, with the opposite
  sign.

## Proposition 6 (what one sample identifies)

Let θ be the unknowns with a continuous prior density π, let the likelihood of the sample depend on θ only through
$`G(\theta)`$, and let $`M = \{\theta : G(\theta) = G^{*}\}`$ be compact with $`\nabla G \neq 0`$ on it.

* (a) For every value $`g`$, the conditional prior of θ given $`G(\theta) = g`$ is not changed by the sample.

* (b) As the error of the sample tends to zero, the posterior tends to the distribution on $`M`$ with density
  proportional to $`\pi / |\nabla G|`$ with respect to the surface measure of $`M`$. For two unknowns $`(Q, a)`$ and
  $`M`$ the graph of $`a^{*}(Q)`$ this is

  ```math
  p(Q \mid G^{*}) \;\propto\; \frac{\pi(Q, a^{*}(Q))}{|\partial G / \partial a|}.
  ```

* (c) Let κ be continuous and not constant on $`M`$, with infimum $`\kappa_{\mathrm{min}}`$ and supremum
  $`\kappa_{\mathrm{max}}`$. Over all priors with a continuous positive density, the posterior means of κ in (b)
  fill exactly the open interval $`(\kappa_{\mathrm{min}}, \kappa_{\mathrm{max}})`$.

* (d) For the family $`\pi_{\alpha} \propto \pi^{\alpha}`$, with π positive on $`M`$,

  ```math
  \frac{d}{d\alpha}\,E_{\alpha}[\kappa] = \mathrm{Cov}_{\alpha}(\kappa, \log \pi),
  ```

  where the mean and the covariance are those of the posterior of (b) under $`\pi_{\alpha}`$. The derivative is zero
  for every α when π is constant on $`M`$.

**Proof.** (a) Take coordinates $`(g, \psi)`$ with $`g = G(\theta)`$ and ψ along the level sets. The joint density of
the unknowns and the data $`y`$ is $`\pi(g)\,\pi(\psi \mid g)\,f(y \mid g)`$, so the posterior is
$`p(g \mid y)\,\pi(\psi \mid g)`$: the second factor is the prior one [T1]. (b) By the co-area formula, for a
continuous φ and an error density $`f_{\sigma}`$,

```math
\int \varphi\,\pi\,f_{\sigma}(G - G^{*})\,d\theta = \int f_{\sigma}(g - G^{*}) \left[\,\int_{\{G = g\}} \frac{\varphi\,\pi}{|\nabla G|}\,dH\right] dg,
```

and the bracket is continuous in $`g`$ near $`G^{*}`$; let $`f_{\sigma}`$ concentrate at zero. On the graph,
$`dH = \sqrt{1 + (da^{*}/dQ)^2}\,dQ`$ and $`|\nabla G| = |\partial G / \partial a|\,\sqrt{1 + (da^{*}/dQ)^2}`$,
because $`da^{*}/dQ = -(\partial G / \partial Q) / (\partial G / \partial a)`$. (c) The posterior of (b) has a
positive density on $`M`$ and κ is not constant, so its mean lies strictly inside the interval. Conversely, priors
concentrated near a point of $`M`$ give posterior means as close as wanted to the value of κ at that point. For two
priors with means $`m_1 < m_2`$ the posterior of the mixture $`\lambda \pi_1 + (1 - \lambda)\pi_2`$ is a mixture of
the two posteriors, with a weight that is continuous in λ and runs from 0 to 1; its mean takes every value between
$`m_1`$ and $`m_2`$. (d) Under $`\pi_{\alpha}`$ the posterior mean of (b) is

```math
E_{\alpha}[\kappa] = \frac{\int_M \kappa\,\pi^{\alpha}\,|\nabla G|^{-1}\,dH}{\int_M \pi^{\alpha}\,|\nabla G|^{-1}\,dH},
```

and $`\partial \pi^{\alpha} / \partial \alpha = \pi^{\alpha} \log \pi`$; differentiate the ratio. ∎

**Reading.** The data stop at the manifold. Along it the prior is not updated, so a prior on the unknowns is a prior
on the answer, and any answer inside the identified set can be obtained from some reasonable-looking prior. Parts (a)
to (c) are the known theory of partially identified models [T1] [T2] [T3] [T4], written here for the attribution of
salinity; with an error on the sample they hold level set by level set [T3]. What the code adds is the means to
compute the objects involved: the lever gives the manifold in two to three runs per inflow and the Jacobian at no
extra cost.

**Numerical test.**

* **Files.** `tr2_manifold.m` (the manifold at 24 inflows), `tr2_analysis.m` (posterior on the manifold, power
  scaling).
* **Identified set.** For a uniform relic field the caused share takes every value from 0.088 to 0.980.
* **Part (c).** Five priors give posterior means from 0.137 to 0.870 from the same sample.
* **Part (d).** The power-scaling sensitivity of the prior that is flat in the unknowns is 0.00, with the sample
  alone and with a record.

## Proposition 7 (two levers)

Fix the inflow. Let $`x`$ be the relic field, $`\bar{x}`$ the uniform field of the manifold, $`\delta = x - \bar{x}`$,
and let $`v_P = \partial G / \partial x`$ and $`v_N = \partial G_N / \partial x`$ at $`\bar{x}`$ be the levers of the
sample and of its natural counterpart. To first order:

* (a) every field that reproduces the sample has $`v_P^{\top}\delta = 0`$ and

  ```math
  \kappa(x) = \kappa(\bar{x}) - \frac{k_f}{G^{*}}\,v_N^{\top}\delta.
  ```

* (b) If $`v_N`$ is parallel to $`v_P`$, the shape of the field has no effect on the caused share.

* (c) If δ is Gaussian with mean zero and covariance $`C`$, then given the sample

  ```math
  \mathrm{Var}(\kappa) = \left(\frac{k_f}{G^{*}}\right)^{2} v_N^{\top} C\,v_N\;\Lambda_C, \qquad \Lambda_C = 1 - \frac{(v_N^{\top} C\,v_P)^2}{(v_N^{\top} C\,v_N)\,(v_P^{\top} C\,v_P)},
  ```

  where the leverage index $`\Lambda_C`$ is a number between 0 and 1. If the level of the field is also unknown,
  with a flat prior, then given the sample δ is Gaussian with covariance $`\tilde{C} = \Pi C \Pi^{\top}`$,
  $`\Pi = I - \mathbf{1} v_P^{\top} / (v_P^{\top}\mathbf{1})`$, and
  $`\mathrm{Var}(\kappa) = (k_f / G^{*})^2\,v_N^{\top}\tilde{C} v_N`$.

* (d) Let $`r_i = v_{N,i} / v_{P,i}`$ and $`\bar{r} = \sum_i v_{N,i} / \sum_i v_{P,i}`$. Adding relic salt to a
  cell with $`v_{P,i} > 0`$, while the level of the whole field is lowered so that the sample is kept, changes the
  caused share with the sign of $`\bar{r} - r_i`$.

**Proof.** (a) $`G(x) = G^{*}`$ gives $`v_P^{\top}\delta = 0`$ to first order. On the fields that reproduce the
sample, $`\kappa = k_f (1 - G_N / G^{*})`$ with $`k_f`$ and $`G^{*}`$ fixed, and
$`G_N(x) = G_N(\bar{x}) + v_N^{\top}\delta`$. (b) follows from (a). (c) The first statement is the variance of the
Gaussian variable $`v_N^{\top}\delta`$ given $`v_P^{\top}\delta = 0`$, and $`0 \le \Lambda_C \le 1`$ by the
Cauchy–Schwarz inequality. For the second, write $`\delta = \alpha\mathbf{1} + \eta`$ with η Gaussian with covariance
$`C`$ and α free; the sample gives $`\alpha = -v_P^{\top}\eta / (v_P^{\top}\mathbf{1})`$, hence $`\delta = \Pi\eta`$.
(d) Take $`\delta = \epsilon\,e_i - \epsilon\,(v_{P,i} / \sum_j v_{P,j})\,\mathbf{1}`$. Then $`v_P^{\top}\delta = 0`$
and $`v_N^{\top}\delta = \epsilon\,v_{P,i}\,(r_i - \bar{r})`$; use (a). ∎

**Reading.** The sample reads the relic field through one weight and the answer reads it through another. If the two
weights were proportional, every field that reproduces the sample would give the same answer. They are not, and the
reason is physical: the natural flow is toward the sea, so the natural counterpart of the well water receives relic
salt from the landward part of the zone, while pumping draws water from both sides.

**Numerical test.**

* **Files.** `tr2_analysis.m`, `tr2_field.m`, `tr2_shapes.m`, `tr2_runs.m` (tasks 1 to 3).
* **Levers against full runs.** 36 random fields that are not uniform were calibrated to the sample with full runs.
  The two levers predict their caused share with a median error of 0.002 to 0.003 and a largest error of 0.020.
* **Part (c).** For fields of spread 0.5 and 1.0 (200 m) the closed form gives a standard deviation of 0.048 and
  0.095; 3000 sampled fields, which are bounded between 0 and 1 and so not Gaussian, give 0.047 and 0.082 with the
  same levers.
* **Leverage index.** 0.445 at the truth of the test case for a correlation length of 200 m, falling to 0.005 at the
  far end of the manifold.

## Proposition 8 (extreme fields)

At a fixed inflow, the first-order extremes of the caused share over all fields with $`0 \le x \le 1`$ that reproduce
the sample solve the linear program

```math
\min_{x}\ \ \text{or}\ \ \max_{x}\quad v_N^{\top}x \qquad \text{subject to} \qquad v_P^{\top}(x - \bar{x}) = 0, \quad 0 \le x \le 1.
```

When $`v_P > 0`$ an optimal field has the value 1 in the cells with the smallest (largest) ratios $`r_i`$, the value 0
in the others, and a value in between in at most one cell. Each further datum that the field must reproduce within a
tolerance adds two linear inequalities and at most one more cell with a value in between.

**Proof.** With $`y_i = v_{P,i}\,x_i`$ the program minimizes $`\sum_i r_i y_i`$ with $`\sum_i y_i`$ fixed and
$`0 \le y_i \le v_{P,i}`$: a continuous knapsack. Moving weight from a cell with a larger ratio to a cell with a
smaller one lowers the objective, so an optimum fills the cells in the order of their ratios. In general, a basic
optimal solution of a linear program with bounded variables has at most as many variables strictly between their
bounds as it has active constraints other than bounds: one for the sample, and at most one for each datum, since the
two inequalities of one datum cannot both be active. ∎

**Reading.** The linear program is a first-order statement, and far from the uniform field the first order is not
enough. Each extreme field is therefore refined with the full model by a trust-region sequence of linear programs, and
a last correction restores the sample. The caused shares reached in this way are attained values: inner bounds of the
identified set at that inflow.

**Numerical test.**

* **Files.** `tr2_lp.m` (linear program), `tr2_extreme.m` (refinement with full runs), `tr2_runs.m` (tasks 4 to 7).
* **First order against full runs.** At the true inflow the program gives [-0.003, 0.951] and the full search
  reaches [-0.052, 0.961]. At 1.21 m²/d the program gives [-0.219, 0.679] and the full search [-0.350, 0.608]. The
  first-order envelope is therefore an estimate and not a bound; the values reached by full runs are attained.

## Proposition 9 (the measurement that decides)

Fix the inflow and let $`\delta = x - \bar{x}`$ have the Gaussian distribution left by the sample, with covariance
$`\tilde{C}`$ of Proposition 7(c). Let a candidate measurement be $`y_j = v_j^{\top}\delta + \varepsilon_j`$, with
lever $`v_j`$ and error variance $`\sigma_j^2`$. Then

```math
\mathrm{Var}(\kappa \mid y_j) = \mathrm{Var}(\kappa)\,(1 - r_j^2), \qquad r_j^2 = \frac{(v_N^{\top}\tilde{C}\,v_j)^2}{(v_N^{\top}\tilde{C}\,v_N)\,(v_j^{\top}\tilde{C}\,v_j + \sigma_j^2)}.
```

The best single measurement is the one whose value is most correlated, under what the sample leaves open, with the
natural counterpart of the sample.

**Proof.** By Proposition 7(a), $`\kappa - \kappa(\bar{x}) = -(k_f / G^{*})\,v_N^{\top}\delta`$. The pair
$`(v_N^{\top}\delta,\,y_j)`$ is Gaussian, and the variance of one Gaussian variable given another is its variance
times one minus their squared correlation, which is $`r_j^2`$. ∎

**Reading.** The caused share compares the sample with a counterfactual: the water at the wells, had they never
pumped. No measurement can observe a counterfactual. Proposition 9 says what to observe instead: a water whose
chloride responds to the unknown relic field in the same way as the counterfactual does. Such a water plays the part
of the control in an experiment. The rule is a goal-oriented design criterion [T5] [T6] [T7] [T8] in which the goal is
a causal quantity.

**Numerical test.**

* **Files.** `tr2_analysis.m` (design of a record and of a borehole sample), `tr2_tangent.m`.
* **Natural control.** Under what the sample leaves open, the lever of the water at borehole A (1550 m from the
  shore, 2 m depth) has a cosine of 0.977 with the natural lever.
* **Test with full runs.** With their own samples at boreholes A and B, 35 of 36 truths that are not uniform lie
  inside the 90 % interval of an analysis that assumes a uniform field (mean error 0.023); with their own 1985
  record, 23 of 36 (mean error 0.070).

## References

* [T1] Poirier, D. J. (1998). Revising beliefs in nonidentified models. *Econometric Theory*, 14(4), 483–509.
  https://doi.org/10.1017/S0266466698144043
* [T2] Moon, H. R. & Schorfheide, F. (2012). Bayesian and frequentist inference in partially identified models.
  *Econometrica*, 80(2), 755–782. https://doi.org/10.3982/ECTA8360
* [T3] Giacomini, R. & Kitagawa, T. (2021). Robust Bayesian inference for set-identified models. *Econometrica*,
  89(4), 1519–1556. https://doi.org/10.3982/ECTA16773
* [T4] Manski, C. F. (2003). *Partial Identification of Probability Distributions*. Springer Series in Statistics,
  Springer. https://doi.org/10.1007/b97478
* [T5] Lieberman, C. & Willcox, K. (2013). Goal-oriented inference: Approach, linear theory, and application to
  advection diffusion. *SIAM Review*, 55(3), 493–519. https://doi.org/10.1137/130913110
* [T6] Spantini, A., Cui, T., Willcox, K., Tenorio, L. & Marzouk, Y. (2017). Goal-oriented optimal approximations of
  Bayesian linear inverse problems. *SIAM Journal on Scientific Computing*, 39(5), S167–S196.
  https://doi.org/10.1137/16M1082123
* [T7] Attia, A., Alexanderian, A. & Saibaba, A. K. (2018). Goal-oriented optimal design of experiments for
  large-scale Bayesian linear inverse problems. *Inverse Problems*, 34(9), 095009.
  https://doi.org/10.1088/1361-6420/aad210
* [T8] Chaloner, K. & Verdinelli, I. (1995). Bayesian experimental design: A review. *Statistical Science*, 10(3),
  273–304. https://doi.org/10.1214/ss/1177009939
