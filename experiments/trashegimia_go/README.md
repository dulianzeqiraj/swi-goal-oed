# TRASHËGIMIA-GO: the prior of the inheritance, reduced to the footprint of the sample

*Trashëgimia* is Albanian for the inheritance: the salt that was already in the aquifer when pumping began. This
experiment builds on DEFTERI-GO (`experiments/defteri_go`), the exact salt and water ledger of one sample.

**Two parts.** This file has two parts. The first part is the experiment as it was first run (Proposition 3, files
`tr_*.m`). The second part (Propositions 4 to 9, files `tr2_*.m`) audits the first and goes further. The first part
is kept as it was written; where the two differ, the second part holds, and the table "What became of the statements
of the first part" says how.

**The question.** A sample with high chloride can come from relic seawater left in the aquifer before pumping, or
from modern intrusion caused by the pumping. By Proposition 2 of DEFTERI-GO, no conservative ratio can tell the two
apart. The answer then rests on a prior over the onset field c0 (hundreds or thousands of cell values) and over
the parameters (here the freshwater inflow Q). Which part of such a prior does the sample actually see?

**The idea.** Take a variable-density model whose time steps have converged. Along that trajectory the transport
step is affine, and one backward sweep of DEFTERI-GO gives the footprint of the sample, w = S^1 lam^1 >= 0. For
the fluxes of the trajectory:

    G = w' c0 + (seawater that entered after the onset)

* **Proposition 3 (reduction of the prior).** For given fluxes, the sample depends on the onset field only through
  the scalar R = w' (c0 - cn), where cn is the natural state.
  * Any prior pi(c0) on the whole field acts on the sample only through the prior it implies on the relic share
    rho = w' (c0 - cn) / G.
  * That one-dimensional prior can be checked by Monte Carlo before any inference, with no extra model run.
  * Directions with w' dc0 = 0 are invisible to the sample.
* **Corollary (derivative and Jacobian).** For a family c0(a) = cn + a (1 - cn) e, the footprint also gives
  dG/da = w' ((1 - cn) e). Along the hypotheses that reproduce the sample, p(Q | G*) ∝ pi_Q(Q) pi_a(a*(Q)) / |dG/da|.
  The prior sensitivity follows from power scaling as dE[kappa]/dalpha = Cov_post(kappa, log pi).

Under density coupling the fluxes themselves depend on c0, so Proposition 3 is exact for the frozen fluxes and
approximate for the full model. The experiment measures how good the approximation is.

## Numerical proof (synthetic section of DEFTERI-GO, no site data)

* **Setting.** Same section, wells and pumping schedule as DEFTERI-GO. The one sample is the pumped water in mid-2001
  under the relic hypothesis HR: 1746.4 mg/L of chloride.
* **Hypotheses.** Relic water of amplitude a in the low-permeability zone, c0 = cn + a (1 - cn) on those cells, and a
  freshwater inflow Q from 0.71 to 2.8 m²/d.
* **Truth.** The test case is Q = 0.86 m²/d (the HX inflow of DEFTERI-GO), which needs a* = 0.173.
* **Run.** Logged in `out/run_log.txt` and `out/figs/log_tr.txt` (GNU Octave 8.4, one core, 9.3 min).
* **Caused share kappa.** Pumped minus natural trajectory from the same onset field, as a share of the chloride of
  the sample (the same measure as the 12 / 98 / 54 % of DEFTERI-GO).

**Every inflow from 0.71 to 2.8 m²/d explains the same sample**

| Q (m²/d) | 0.71 | 0.78 | 0.86 | 1.0 | 1.2 | 1.4 | 2.0 | 2.8 |
|---|---|---|---|---|---|---|---|---|
| relic amplitude a* | 0 | 0.097 | 0.173 | 0.264 | 0.335 | 0.375 | 0.500 | 0.711 |
| relic share rho | 0 | 0.34 | 0.63 | 0.89 | 0.99 | 1.00 | 1.00 | 1.00 |
| caused share of the chloride kappa | 0.98 | 0.75 | 0.56 | 0.34 | 0.18 | 0.14 | 0.12 | 0.10 |
| pumped Cl in 1985 (mg/L) | 92 | 454 | 724 | 1087 | 1429 | 1650 | 2240 | 2773 |
| dCl/da, footprint / full run | 1.07 | 1.10 | 1.13 | 1.17 | 1.15 | 1.11 | 1.07 | 1.05 |

**The footprint against full runs**

* **Derivative.** The footprint derivative exceeds the full one by 5-17 %, because the extra salt makes the water
  denser and changes the flow.
* **Calibration.** From the same start, footprint plus secant steps need 5 runs and Illinois regula falsi needs 6.
  The footprint is not useful for speed.
* **Random relic fields.** Twelve Gaussian fields were tested, with correlation lengths of 200 m and 1000 m.
  * They change the sample by 33 to 975 mg/L.
  * The prediction G0 + w' dc0 has a median error of 8.2 % and a largest error of 67 mg/L.
  * Multiplied by the feedback factor measured along the hypothesis family (0.917), the median error is 1.0 % and
    the largest is 28 mg/L, which is 1.6 % of the sample.
  * Fields with the same w' dc0 give nearly the same sample, whatever their shape.
* **Footprints of two samples.** The mid-2001 sample draws on 336 cells with weight above 1e-3, and 33 % of its
  weight lies in the low-K zone. The 1985 sample has 21 % of its weight there. The cosine between the two footprints
  on the relic field is 0.57, so the record sees the inheritance from a different direction.

**The prior that field priors imply (20 000 draws, no model runs)**

| prior on the relic field (amplitude uniform on 0-0.4) | mean rho | 5-95 % | P(rho > 1): impossible |
|---|---|---|---|
| uniform shape in the low-K zone | 0.72 | 0.08-1.37 | 0.31 |
| random shape, 200 m correlation | 0.36 | 0.04-0.76 | 0.002 |
| random shape, 1000 m correlation | 0.36 | 0.03-0.82 | 0.009 |

* A prior that looks harmless at the level of the field puts 31 % of its mass on relic shares the sample excludes.
* The choice of shape halves the prior mean of the relic share. The correlation length matters much less.

**Posterior of the caused share (truth 0.563)**

| prior on (Q, a) | sample alone: mean | 5-95 % | power-scaling (sd) | with the 1985 record: mean | 5-95 % |
|---|---|---|---|---|---|
| P1: PC prior on a, P(a > 0.5) = 0.05 | 0.370 | 0.111-0.914 | 0.98 | 0.567 | 0.489-0.649 |
| P2: flat in Q and a | 0.173 | 0.105-0.530 | 0.00 | 0.562 | 0.484-0.642 |
| P3: lognormal on Q (median 1.6, sd 0.2) | 0.140 | 0.114-0.194 | -0.15 | 0.542 | 0.464-0.620 |

**What the numbers show**

* **The sample alone leaves the answer to the prior.** The three priors give a caused share between 0.14 and 0.37.
  P3 is confident and wrong: its 90 % interval excludes the truth.
* **A flat prior is not neutral.** The relic hypotheses occupy most of the inflow range, and the sample is less
  sensitive to a there, which raises the Jacobian 1/|dG/da|. A flat prior on (Q, a) therefore votes for relic water.
* **Power scaling alone does not catch it.** It flags P1 (0.98 posterior sd) but not P3 (-0.15 sd), and a flat prior
  cannot be power-scaled at all. Comparing priors along the manifold catches all three, and the footprint makes that
  comparison cheap: three or four runs per inflow and one backward sweep.
* **The record decides.** With the 1985 chloride (724 ± 72 mg/L), all three priors agree to within 0.03 and cover
  the truth.

## Files

| file | content |
|---|---|
| `tr_base.m` | section, natural state, steps and pumping up to the sample (reuses DEFTERI-GO) |
| `tr_relic.m` | onset field cn + a (1 - cn) e (relic water of amplitude a and shape e) |
| `tr_march.m` | pumped march of the coupled variable-density model to the sample |
| `tr_footprint.m` | **TRASHËGIMIA-GO**: footprint w = S^1 lam^1 of the sample (one backward sweep of DEFTERI-GO) |
| `tr_newton.m` | relic amplitude that gives the sample (footprint derivative, then secant) |
| `tr_modern.m` | sample under modern intrusion only (used when the DEFTERI-GO calibration cache is absent) |
| `tr_grf.m` | random relic shapes Phi(Z), Z a Gaussian field with exponential covariance |
| `tr_posterior.m` | posterior along the manifold, interval of kappa, power-scaling sensitivity |
| `tr_experiment.m` | the numerical proof; writes `out/tr_results.mat` |
| `tr_figs.m` | three figures (PNG 300 dpi and PDF) in `out/figs` and `out/figs/log_tr.txt` with every number drawn |
| `out/run_log.txt`, `out/figs/log_tr.txt` | logs of the run reported here (`.mat`, `.png` and `.pdf` are not tracked) |

## Run

From the repository root, in GNU Octave 8 or MATLAB:

    octave --no-gui --eval "run('experiments/trashegimia_go/tr_experiment.m')"   % about 10 min
    xvfb-run -a octave --no-gui --eval "cd('experiments/trashegimia_go'); tr_figs"

The experiment adds `experiments/defteri_go`, its `lib` and `chloride_fk/matlab` to the path. It reads the
calibration cache `experiments/defteri_go/out/df_calib.mat` when present and computes the calibration otherwise.

## Second part: ledger, lever and the identified set of the caused share

The first part reduced the prior of the onset field to the footprint of one sample. The second part (files
`tr2_*.m`) audits that result and asks three further questions. What exactly is that footprint? What can one sample
say about the caused share? Which measurement takes the answer away from the prior? In the documents of the
project the first part is called version 1 of the innovation and the second part version 2.

**Notation.** G = o' c^n is the sample (sea water fraction of the pumped water in mid-2001, G* = 0.08884, 1746.4 mg/L);
c0 = cn + (1 - cn) x is the onset field, with x the relic saturation of the 200 cells of the low-K zone (x = a
uniform in the first part); G_N is the natural counterpart of the sample (same onset field, no pumping); the caused
share of the chloride is kappa = kf (1 - G_N / G) with kf = 0.983, and the relic share is rho = w_L' (c0 - cn) / G.

### Propositions 4 to 9

Statements in short; `PROOFS.md` gives them in full, with proofs and with the numerical test of each. The same text
is Section 8 of the document on the choice of the prior (English edition).

* **Proposition 4 (ledger and lever).**
  * The ledger w_L = S lam_L^1 (transport adjoint on the frozen fluxes, `tr_footprint.m`) is an exact account of the
    sample, G = w_L' c0 + sum_k (lam_L^k)' b(q^k), with w_L >= 0.
  * The lever w_V = S lam^1 (adjoint of the coupled flow-and-transport step, `tr2_lever.m`) is the exact gradient
    dG/dc0.
  * The two coincide only when the fluxes do not depend on the salt.
* **Proposition 5 (inheritance and changed paths).** For two onset fields at any distance,
  G1 - G0 = w_L0' (c1^0 - c0^0) + sum_k (lam_0^k)' d^k, with d^k = [A(q0^k) - A(q1^k)] c1^k - [b(q0^k) - b(q1^k)].
  Nothing is linearized (`tr2_identity.m`).
* **Proposition 6 (what one sample identifies).**
  * The sample does not update the prior along its level sets.
  * For an exact sample the posterior on the manifold is prior / |grad G|; for (Q, a) it is
    p(Q | G*) ∝ pi(Q, a*(Q)) / |dG/da|.
  * Over all positive continuous priors the posterior means of kappa fill the open interval between its extremes
    on the manifold.
  * The power-scaling sensitivity Cov(kappa, log prior) is zero for every prior that is constant on the manifold.
* **Proposition 7 (two levers).** At a fixed inflow, with d = x - xbar and the levers v_P = dG/dx and v_N = dG_N/dx:
  * to first order every field that reproduces the sample has v_P' d = 0 and kappa(x) = kappa(xbar) - (kf / G*) v_N' d;
  * for a Gaussian prior with covariance C the variance of kappa given the sample carries the leverage index
    1 - (v_N' C v_P)² / ((v_N' C v_N) (v_P' C v_P)), a number between 0 and 1;
  * relic salt in a cell raises kappa when its ratio v_N / v_P is below the ratio of the sums, and lowers it above.
* **Proposition 8 (extreme fields).** The first-order extremes of kappa over all fields 0 <= x <= 1 that reproduce the
  sample solve a linear program (a continuous knapsack, `tr2_lp.m`): at most one cell strictly between 0 and 1,
  and one more for each further datum. `tr2_extreme.m` refines them with full runs (trust-region sequence of linear
  programs).
* **Proposition 9 (the measurement that decides).** For a candidate measurement y_j with lever v_j,
  Var(kappa | y_j) = Var(kappa) (1 - r_j²), with r_j the correlation of y_j with the natural counterpart under what
  the sample leaves open. The best measurement is a natural control.

### Numerical proof of the second part (same synthetic section, no site data)

Logged in `out/run_log2.txt`, `out/figs2/log_tr2.txt` and `out/bridge_log.txt` (GNU Octave 8.4).

**Audit of the first part**

* **Re-run.** The first part was run again: every line of `out/run_log.txt` is reproduced, apart from the run times.
* **Derivative.** dG/da at the truth is 0.3205 by the ledger and 0.2854 by the lever, which equals the central
  difference of two extra runs.
  * Over the 24 inflows the ledger exceeds the lever by 2.2-16.0 %.
  * Lever and central differences agree to 1.6e-4; lever and tangent-linear model to 7.9e-15 (dot-product test).
* **Identity.** On the twelve random fields of the first part the identity closes to 6.7e-14. The changed paths
  carry 4.8-28.3 % of the inheritance term, with the opposite sign.
* **Prediction of a distant field.** Median error of the predicted change of the sample: ledger 8.2 %, lever 4.9 %,
  ledger times the factor 0.917 of the first part 0.95 %. The exact derivative is the right tool for calibration and
  design; it is not a surrogate for a change of half the sample.
* **Calibration.** Newton with the lever needs 4 runs to 1e-5 and 5 to 1e-9 (first part: 5 and 6 runs to 1e-5). The
  manifold of 24 inflows costs 61 runs.

**What became of the statements of the first part**

|  | statement of the first part | status | evidence in the second part |
|---|---|---|---|
| 1 | For frozen fluxes the sample depends on the onset field only through one scalar (Proposition 3). | Confirmed | It is part (a) of Proposition 4, the ledger. The ledger weights are non-negative and sum to 0.999. |
| 2 | The footprint gives the derivative of the sample; the full model differs by 5 to 17 %. | Made exact | The lever is the exact derivative (Proposition 4b). The ledger exceeds it by 2.2 to 16.0 % over 24 inflows, and Proposition 5 accounts for the difference exactly (closure 6.7 × 10⁻¹⁴). |
| 3 | A factor of 0.917 repairs the footprint prediction for random fields (median error 1.0 %). | Kept as an observation | On the same twelve fields the exact lever has a median error of 4.9 %. The factor is not a derivative: the local ratio at the truth is 0.890. The response is curved. |
| 4 | The footprint is not useful for speed (5 runs against 6). | Changed | The lever is: 4 runs to 10⁻⁵, 5 to 10⁻⁹, and 61 runs for the 24 hypotheses. |
| 5 | Every inflow from 0.71 to 2.8 m²/d explains the sample. | Confirmed and extended | The ten points of the first part lie on the curve of the second part to within 0.0007 in the caused share. The curve continues to 3.77 m²/d, where the zone is full of seawater. |
| 6 | Fields with the same footprint product give nearly the same sample, whatever their shape. | True for the sample, not for the answer | Fields that reproduce the sample exactly have caused shares from −0.052 to 0.961 at the true inflow (full runs). The answer reads the field through a second lever (Proposition 7). |
| 7 | A field prior puts 31 % of its mass on relic shares that the sample excludes. | Withdrawn as a general statement | It was computed with the footprint of the true inflow only. The second part replaces it by the identified set and the conditional prior on it (Proposition 6). |
| 8 | The sample alone leaves the answer to the prior (0.14 to 0.37 for three priors). | Confirmed and sharpened | Every value inside the identified set is the posterior mean of some prior (Proposition 6c). Five priors give 0.137 to 0.870. |
| 9 | A flat prior is not neutral. | Confirmed and explained | Flat in the unknowns gives 0.137 and flat in the answer 0.535. The lever falls from 5514 to 1680 mg/L per unit of saturation along the manifold, which weights the relic end. |
| 10 | Power scaling does not catch it; a flat prior cannot be power-scaled. | Confirmed and proved | The sensitivity is exactly zero for any prior that is constant on the manifold (Proposition 6d). |
| 11 | The record decides: with the 1985 chloride the three priors agree to within 0.03. | Holds for uniform fields only | For uniform fields the five priors agree to within 0.058. Under a prior on the shape the standard deviation doubles (0.053 to 0.106). Over all shapes, fields that reproduce the sample and the record still span −0.047 to 0.924. |

**The manifold of the sample: every column reproduces 1746.4 mg/L**

| Q (m²/d) | 0.71 | 0.76 | 0.86 | 1.01 | 1.21 | 1.51 | 1.96 | 2.81 | 3.77 |
|---|---|---|---|---|---|---|---|---|---|
| relic saturation a*(Q) | 0.000 | 0.073 | 0.173 | 0.268 | 0.337 | 0.392 | 0.490 | 0.713 | 1.000 |
| relic share ρ | 0.00 | 0.26 | 0.63 | 0.90 | 0.99 | 1.00 | 1.00 | 1.00 | 1.00 |
| **caused share κ** | **0.980** | **0.807** | **0.563** | **0.328** | **0.181** | **0.138** | **0.123** | **0.103** | **0.088** |
| natural counterpart of the sample (mg/L) | 35 | 336 | 762 | 1174 | 1430 | 1505 | 1532 | 1567 | 1593 |
| pumped Cl in 1985 (mg/L) | 92 | 366 | 724 | 1108 | 1440 | 1749 | 2202 | 2777 | 3050 |
| Cl in 2011.5, schedule continues (mg/L) | 2573 | 2498 | 2301 | 2053 | 1764 | 1527 | 1428 | 1369 | 1285 |
| Cl in 2011.5, wells shut in 2001.5 (mg/L) | 434 | 696 | 1030 | 1287 | 1377 | 1318 | 1269 | 1250 | 1191 |
| ∂Cl/∂a, ledger over lever | 1.063 | 1.082 | 1.123 | 1.158 | 1.140 | 1.096 | 1.068 | 1.051 | 1.022 |
| leverage index Λ (200 m) | 0.435 | 0.456 | 0.445 | 0.307 | 0.144 | 0.043 | 0.018 | 0.009 | 0.005 |

The identified set of the caused share for a uniform relic field is 0.088 to 0.980.

**Five priors on the manifold (truth 0.563)**

| prior on the manifold | sample alone: mean (sd) | 5–95 % | with the 1985 record: mean (sd) | 5–95 % | power scaling (sd units): sample / record |
|---|---|---|---|---|---|
| P1: PC prior on the amplitude a, P(a > 0.5) = 0.05 | 0.357 (0.288) | [0.102, 0.915] | 0.557 (0.053) | [0.463, 0.634] | +1.09 / +0.13 |
| P2: flat in (Q, a) | 0.137 (0.116) | [0.089, 0.330] | 0.550 (0.055) | [0.453, 0.630] | 0.00 / 0.00 |
| P3: lognormal on Q (median 1.6, log-sd 0.2) | 0.140 (0.037) | [0.114, 0.193] | 0.521 (0.063) | [0.408, 0.612] | −0.12 / −0.53 |
| P4: flat in the answer κ | 0.535 (0.258) | [0.133, 0.938] | 0.555 (0.053) | [0.462, 0.634] | +0.97 / +0.09 |
| P5: PC prior on the relic share ρ, P(ρ > 0.5) = 0.05 | 0.870 (0.108) | [0.655, 0.976] | 0.579 (0.047) | [0.496, 0.651] | +1.15 / +0.53 |

* **The sample alone leaves the answer to the prior.** The posterior means run from 0.137 to 0.870.
* **Two priors called uninformative give opposite answers.** Flat in (Q, a) says 0.137; flat in the answer says 0.535.
* **Power scaling is blind to P2,** by Proposition 6.

**Five priors over nine truths (caused share 0.15 to 0.95)**

| prior | sample alone: truths covered (of 9) | mean width | mean \|error\| (worst) | with the record: coverage (worst truth) | mean width | mean \|error\| (worst) |
|---|---|---|---|---|---|---|
| P1 | 8 | 0.813 | 0.264 (0.593) | 0.90 (0.89) | 0.135 | 0.033 (0.050) |
| P2 | 2 | 0.240 | 0.413 (0.813) | 0.89 (0.88) | 0.137 | 0.034 (0.052) |
| P3 | 1 | 0.079 | 0.410 (0.810) | 0.84 (0.76) | 0.146 | 0.042 (0.071) |
| P4 | 8 | 0.805 | 0.224 (0.415) | 0.90 (0.81) | 0.134 | 0.033 (0.045) |
| P5 | 3 | 0.321 | 0.338 (0.720) | 0.85 (0.57) | 0.126 | 0.036 (0.051) |

* **Sample alone.** The nine truths give the same sample, so each prior returns one interval for all of them. P4
  (flat in the answer) has the smallest mean error and the smallest worst error.
* **With the record.** The broad priors keep their coverage. The informative priors P3 and P5 lose it at truths
  that they hold to be unlikely (0.76 and 0.57).
* **Quadrature.** The error of the record is integrated on 161 nodes: coverage is the integral of an indicator, for
  which a Gauss rule with few nodes is too coarse.

**The shape of the relic field**

* **Two levers at the truth.** Sums 0.285 (pumped) and 0.214 (natural); neutral ratio 0.749; cosine 0.692.
  * 65 % of the natural lever lies 2-3 km from the shore, against 29 % of the pumped lever.
  * 26 % of the pumped lever lies seaward of the wells, against 2.5 % of the natural lever.
* **Leverage index.** 0.445 for a correlation length of 200 m and 0.188 for 1000 m at the truth; 0.005 at the far
  end of the manifold, where the shape stops mattering.

First-order range of the caused share over all relic fields in [0, 1] that reproduce the data (linear programs):

| data that every field must reproduce | inflows that remain possible (m²/d) | caused share at QX | caused share over all inflows |
|---|---|---|---|
| the sample alone | 0.71 to 3.77 (24 of 24) | [−0.003, 0.951] | [−0.245, 0.980] |
| and the 1985 record | 0.73 to 1.71 (14 of 24) | [0.009, 0.940] | [−0.223, 0.959] |
| and three records (1975, 1985, 1995) | 0.76 to 1.21 (10 of 24) | [0.037, 0.939] | [−0.151, 0.959] |
| and six records (1970 to 1995) | 0.76 to 1.21 (10 of 24) | [0.065, 0.919] | [−0.050, 0.947] |

Extreme fields found with full runs (attained values, inner bounds of the identified set):

| inflow Q (m²/d) | data | uniform field | first linear program | extreme fields, full runs |
|---|---|---|---|---|
| 0.76 | sample | 0.807 | [0.506, 0.978] | **[0.511, 0.981]** |
| 0.86 | sample | 0.563 | [−0.003, 0.951] | **[−0.052, 0.961]** |
| 0.86 | sample and 1985 record | 0.563 | [0.009, 0.940] | **[−0.047, 0.924]** |
| 1.21 | sample | 0.181 | [−0.219, 0.679] | **[−0.350, 0.608]** |

* **Over all shapes neither one record nor six identify the caused share.**
* **The first-order envelope is an estimate, not a bound.** At Q = 1.21 m²/d the full search went 0.131 below the
  minimum of the linear program.
* **A negative caused share is not an error.** For such a field the place of the wells would hold more chloride
  without pumping than the wells pump.

**The measurement that decides: expected posterior sd of the caused share (prior P4)**

| one more measurement | uniform field | shape unknown: 0.5, 200 m | 0.5, 1000 m | 1.0, 200 m | 1.0, 1000 m |
|---|---|---|---|---|---|
| none (the 2001 sample alone) | 0.258 | 0.265 | 0.265 | 0.270 | 0.271 |
| chloride record of 1985 at the wells | 0.040 | 0.056 | 0.054 | 0.080 | 0.076 |
| record of the best past year (1977.5) | 0.038 | – | – | – | – |
| record in 2011.5, schedule continues | 0.157 | 0.168 | 0.166 | 0.178 | 0.178 |
| record in 2011.5, wells shut in 2001.5 | 0.093 | 0.095 | 0.096 | 0.100 | 0.104 |
| borehole sample today, best cell of each column | 0.038 | 0.051 | 0.053 | 0.055 | 0.053 |
| borehole A (1550 m, 2 m) | 0.053 | 0.053 | 0.053 | 0.055 | 0.053 |
| boreholes A and B (1750 m, 42 m) | – | – | – | 0.040 | – |
| 1985 record and borehole C (1650 m, 2 m) | – | – | – | 0.038 | – |

* **Archive.** A record from 1970-1990 gives 0.038-0.044 for a uniform field; a record of 2000 gives 0.232.
* **Shut-in test.** Ten years with the wells shut give 0.093; with the pumping continued, 0.157.
* **Borehole today.** A shallow sample above the screens (A) and one at the top of the zone (B) give 0.040 with the
  shape unknown, against 0.080 for the 1985 record. Under what the sample leaves open, the lever of the water at A
  has a cosine of 0.977 with the natural lever. The place of A is a property of this section; the rule of
  Proposition 9 is general.

**Tests with full runs**

* **Random fields.** 36 fields that are not uniform were calibrated with full runs (3.0 runs per field). The two
  levers predict their caused share with a median error of 0.002-0.003 and a largest error of 0.020.
* **Truths that are not uniform,** each analyzed with its own noise-free data under prior P4:

| data of each truth | analysis | truths inside the 90 % interval (of 36) | of the 18 with spread 1.0 | mean width | mean \|error\| | largest \|error\| |
|---|---|---|---|---|---|---|
| own 1985 record | uniform field assumed | 23 | 6 | 0.151 | 0.070 | 0.197 |
| own 1985 record | shape-aware, spread 0.5, 200 m | 31 | 13 | 0.216 | 0.070 | 0.192 |
| own 1985 record | shape-aware, spread 1.0, 200 m | 33 | 15 | 0.318 | 0.071 | 0.181 |
| own 1985 record and borehole C | uniform field assumed | 30 | 12 | 0.112 | 0.031 | 0.138 |
| own 1985 record and borehole C | shape-aware, spread 0.5, 200 m | 35 | 17 | 0.131 | 0.022 | 0.111 |
| own 1985 record and borehole C | shape-aware, spread 1.0, 200 m | 35 | 17 | 0.150 | 0.016 | 0.085 |
| own boreholes A and B (no archive) | uniform field assumed | 35 | 17 | 0.138 | 0.023 | 0.101 |
| own boreholes A and B (no archive) | shape-aware, spread 0.5, 200 m | 35 | 17 | 0.144 | 0.022 | 0.096 |
| own boreholes A and B (no archive) | shape-aware, spread 1.0, 200 m | 35 | 17 | 0.155 | 0.019 | 0.083 |

* The shape-aware analysis does not estimate better from a record; it states its uncertainty honestly.
* With boreholes A and B even the uniform-field analysis contains 35 of 36 truths.

**From the first part to the second, one change at a time (`tr2_bridge.m`)**

Posterior mean of the caused share. Step 0 reproduces the saved first part exactly and step 4 the saved second
part to 2.7e-15.

| step | P1, sample alone | P2, sample alone | P3, sample alone | P1, with the 1985 record | P2, with the 1985 record | P3, with the 1985 record |
|---|---|---|---|---|---|---|
| 0 first part as run | 0.370 | 0.173 | 0.140 | 0.567 | 0.562 | 0.542 |
| 1 manifold of the second part (24 inflows, lever), cut at 2.8 m²/d | 0.369 | 0.172 | 0.140 | 0.566 | 0.561 | 0.541 |
| 2 whole range of the inflow, to 3.77 m²/d | 0.354 | 0.138 | 0.140 | 0.566 | 0.561 | 0.541 |
| 3 exact sample | 0.357 | 0.137 | 0.140 | 0.566 | 0.561 | 0.541 |
| 4 record error of the second part (= second part) | 0.357 | 0.137 | 0.140 | 0.557 | 0.550 | 0.521 |

* **Numerics.** The finer manifold and the exact Jacobian move no posterior mean by more than 0.001.
* **Range.** Cutting the inflow at 2.8 m²/d raised the mean of the flat prior by 0.035.
* **Error model.** The record error of the second part (10 % of the value of the hypothesis and 20 mg/L, instead of
  10 % of the observed value) lowers the means with the record by 0.010-0.020. This is a choice of model, not a
  correction.

### Limits of the second part

* One synthetic section in two dimensions; conductivities, dispersivities, porosity and pumping history are taken
  as known, and the relic water is confined to a known zone.
* The 2001 sample is treated as exact.
* The design and the bounds over shapes rest on first-order levers; only values reached by full runs are reported
  as bounds, and they are inner bounds from a local search.
* Four logit-normal models of the shape; nine and 36 truths; noise-free data in the last test.

### Files of the second part

| file | content |
|---|---|
| `tr2_setup.m` | paths |
| `tr2_point.m` | one hypothesis: calibration with the lever, ledger, levers, natural counterpart, records |
| `tr2_lever.m` | **the lever**: adjoint of the coupled flow-and-transport step (exact gradient of a sample) |
| `tr2_tangent.m` | tangent-linear model: levers of the water of every cell at the time of the sample |
| `tr2_identity.m` | exact identity for a change of the onset field of any size |
| `tr2_manifold.m` | the manifold of the sample at 24 inflows (can run in several processes) |
| `tr2_audit.m` | audit of the first part: twelve random fields, Newton with the lever |
| `tr2_field.m`, `tr2_gauss.m`, `tr2_sat.m` | random relic fields with saturation in [0, 1] |
| `tr2_lp.m`, `tr2_extreme.m` | extreme fields: linear program and its refinement with full runs |
| `tr2_shapes.m`, `tr2_runs.m` | full-run tests: fields that are not uniform, extreme fields (seven tasks) |
| `tr2_analysis.m` | priors, nine truths, design of a record and of a borehole, shape-aware posterior, tests |
| `tr2_experiment.m` | runs or assembles all of the above; its output is `out/run_log2.txt` |
| `tr2_bridge.m` | from the first part to the second, one change at a time; `out/bridge_log.txt` |
| `tr2_figs.m` | eight figures (PNG 300 dpi and PDF) in `out/figs2`, and `out/figs2/log_tr2.txt` with every number drawn |
| `PROOFS.md` | Propositions 4 to 9 with proofs and the numerical test of each |
| `out/run_log2.txt`, `out/figs2/log_tr2.txt`, `out/bridge_log.txt` | logs of the run reported here |
| `out/run_times2.txt` | wall-clock times of the pieces of that run |

### Figures of the second part

| file in `out/figs2` | content | in the documents |
|---|---|---|
| `tr2_fig1_ledger_lever` | ledger, lever and their difference on the section; derivative of the sample along the 24 inflows | Figure 8.1 |
| `tr2_fig2_identity` | twelve random fields: error of four predictions; the exact identity term by term | Figure 8.2 |
| `tr2_fig3_identified` | caused share along the manifold with bands, envelope and full runs; posterior under five priors | Figure 8.3 |
| `tr2_fig4_two_levers` | pumped lever, natural lever, their ratio; the two extreme fields found with full runs | Figure 8.4 |
| `tr2_fig5_record` | chloride through time for five hypotheses; expected posterior sd against the year of a record | Figure 8.5 |
| `tr2_fig6_borehole` | expected posterior sd after a borehole sample in each cell; seven sets of data at the truth | Figure 8.6 |
| `tr2_fig7_coverage` | 90 % intervals over nine uniform truths and over 36 truths that are not uniform | Figure 8.7 |
| `tr2_fig8_bridge` | first part against second part: manifold and posteriors | Figure 1 of the comparison note |

`tr2_figs(1:8, 'sq')` writes the same figures with Albanian labels to `out/figs2_sq`.

### Run of the second part

From the repository root, after `tr_experiment`:

    octave --no-gui --eval "run('experiments/trashegimia_go/tr2_experiment.m')"      % about 1 h 50 min in one process
    octave --no-gui --eval "cd('experiments/trashegimia_go'); tr2_bridge"            % a few seconds
    xvfb-run -a octave --no-gui --eval "cd('experiments/trashegimia_go'); tr2_figs"

The manifold and the full-run tests are independent pieces: `tr2_manifold(k, 4)` for k = 1..4 and `tr2_runs(k)` for
k = 1..7 can run in separate processes (one BLAS thread each), and `tr2_experiment` then assembles what it finds.
The run reported here was made in this way on four cores: the two ends of the manifold 1.6 min, its 24 points
7 min (about 70 s a point), each full-run task 7.4 to 10.9 min, audit and analysis 7.5 min. Added up, the pieces
take about 1 h 50 min (`out/run_times2.txt`).

## Data

The section of both parts is synthetic, with typical values for a confined coastal sand aquifer. The code
contains no site data, well locations or results for an individual asset.
