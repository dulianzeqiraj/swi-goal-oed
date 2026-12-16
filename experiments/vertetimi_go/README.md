# VËRTETIMI-GO: can the origin of chloride be proven?

A certified inverse-source algorithm for the origin of chloride in a coastal aquifer. The places and shapes of the
solute sources are not assumed: each source is an unknown nonnegative measure on its admissible support. A statement
«source k is (is not) the main source of the chloride of well i» is either proven, with a certificate that can be
checked without an optimisation solver, or left open together with two explicit source fields that fit the same data
and give opposite answers. For a measurement that has not been made yet the code computes what each outcome would
prove, and a design of the next analyses that is optimal in the worst hydraulic case.

Synthetic data only. All numbers below come from a synthetic vertical section (12 km × 100 m, 120 × 20 cells, ten
wells with two screens, 607 hydraulic members). Field data and field results are not part of this repository
(`DATA_POLICY.md`).

## Layers

| Layer | What it does | File |
|---|---|---|
| Physics | variable-density flow and transport; one adjoint solve per sample and member gives the response to every possible source | `vg_core.py` (physics of `../hipoteza_go/`) |
| Source as a measure | atoms = cell × category × end of the Br/Cl interval (5 286 unknowns); exact lifting of the bilinear bromide term | `vg_core.py` |
| Linear programmes | tolerance factor of a member, sharp bounds of a share (Charnes–Cooper), column generation | `vg_infer.py` |
| Certificate or counterexample | margin programme, check by weak duality, closed-formula certificate, extreme source fields verified forward | `vg_cert.py` |
| New measurement | guaranteed width over all outcomes (one linear programme for relative errors), verdict map | `vg_design.py`, `vg_verdict.py` |
| Probable answer | prior samples; last component of a Knothe–Rosenblatt map fitted by maximum likelihood; information gain as a lower bound | `vg_prior.py`, `vg_transport.py` |
| Robust design | max–min over six hydraulic classes with a conditional Bernoulli policy, checked by enumeration and by a nearest-neighbour estimator | `vg_roed.py`, `vg_roed_ref.py` |

## Reproduce

```
python vg_ensemble.py 640 4 2027     # ensemble with adjoint fields -> res/ens_adj.npz (607 of 640 members converge; about 115 MB, not stored)
python vg_exp.py 30 3 6              # test 1: validity, library class against measure class -> res/vertetimi.json (about 1 h on 3 cores)
python vg_cert.py 11 off             # test 2: certificates and counterexamples -> res/certificates.json
python vg_verdict.py 5 lib           # test 3: guaranteed width and verdict map -> res/verdict_map_lib_5.json
python vg_transport_check.py         # test 4: the transport-map estimate on cases with a known answer -> res/transport_check.json
python vg_roed.py 3000 3 2           # test 5: robust design -> res/roed.json (about 25 min)
python vg_roed_ref.py 3000 3         # test 5 again with a nearest-neighbour estimator -> res/roed_ref.json
python vg_figs.py res/figs           # figures
python build_vg_doc.py VERTETIMI-GO.docx     # the note (Word, OMML equations); needs pandoc
```

Each script prints its usage in the docstring; the arguments above are those of the stored results.

## Results (synthetic)

- **Validity (60 hidden truths, three data scenarios).** The measure class gave 2 159 verdicts and none was wrong; its
  intervals missed the true share in 4 of 5 390 cases, by at most 0.013. With the true sources away from the assumed
  zones, the class with assumed places was rejected in 85 of 90 cases and gave 2 wrong verdicts of 98 in the others.
- **Price of leaving the places free.** With the true sources inside the assumed zones, a verdict is reached for 76 %
  of the pairs (assumed places) against 41 % (free places); mean interval width 0.22 against 0.63.
- **False rejections.** The measure class was rejected in 9 of 180 cases although every truth belongs to it (the
  tolerance factor is set at the 90 % quantile of leave-one-out trials).
- **Certificates.** 819 certificates re-checked on recomputed adjoint fields, none failed; 781 of them are of the
  closed-formula kind (decided by the physics and the caps), 38 are data certificates. Six open questions, each with
  two source fields of 7 to 15 point sources verified by forward solves (errors of at most 5.1e-5 mg/L).
- **Bromide before it is measured.** One analysis does not reduce the guaranteed width of any of the three solute
  sources, and the two indistinguishable fields are returned; the verdict map still shows the outcomes that decide.
- **Robust design.** By both estimators, bromide in the deep screen of the target is part of the five best pairs, and
  a design made for one assumed hydraulic class loses about a third in its worst class (0.72 against 1.02 nats by the
  transport map, 0.68 against 1.10 by nearest neighbours). The order among the leading designs is not resolved: the
  two estimators differ by 0.17 nats on average, which is the size of the differences between those designs.

## Limits

Vertical section in steady state; solute sources do not change the flow; the caps on the total mass rates are an
assumption and decide most of the exclusions; the hydraulic uncertainty is a finite ensemble of one conceptual model;
the Br/Cl intervals of the sources are literature values; the information estimates are lower bounds with a fitting
error. The tests show that the statements are valid when the model class contains the truth, not that a real aquifer
is inside the class.

## References of the two design layers

Chowdhary, Attia & Alexanderian, Robust optimal experimental design of infinite-dimensional Bayesian nonlinear inverse
problems, SIAM J. Sci. Comput. 48(2), 2026, https://doi.org/10.1137/24m1693921. Koval, Herzog & Scheichl, Tractable
optimal experimental design using transport maps, Inverse Problems 40(12), 2024,
https://doi.org/10.1088/1361-6420/ad8260. The full list is in `text_vg.py`.
