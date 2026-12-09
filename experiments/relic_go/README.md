# RELIC-GO: relic or modern seawater?

Code and text of the article *Relic or modern seawater? Operator bounds and marker identities for the origin of
chloride in coastal aquifers* (9 December 2026, English), with the MATLAB code of its synthetic verification and of
its application to a field site.

**The question.** Chloride in a coastal well can be modern seawater, which belongs to the present circulation (the
wedge, seawater drawn in by pumping), or relic seawater from an earlier marine stage. The two call for opposite
decisions, and a chloride value cannot tell them apart.

**The innovation.** A theory of bounds and identities for the origin of chloride. It does not reconstruct one history:
it derives what every admissible history must satisfy, in the discrete variable-density transport model itself, so
that every statement can be checked to round-off.

1. *Exact labels* (Proposition 1). Two labels carried by the realised flow split the chloride of any sample into a
   relic part and a modern part; adjoint weights give both parts for every initial relic field.
2. *One operator-contrast identity* (Theorem 1) for the deviation of any marker from chloride, with four corollaries:
   conservative markers of marine signature are blind to the origin for every flow; a retarded cation shows a deficit
   where chloride has risen and an excess where it has fallen; the heavy chlorine isotope deviates only where
   chloride moves by molecular diffusion; a decaying marker is a clock.
3. *Survival cap* (Theorem 2). Along a given flow, the relic part that any relic of a given age can still supply to
   a sample is bounded, and so is the age of a relic that supplies a given part; the cap decays in the end at the
   rate of the slowest flushing mode.
4. *Forgetting* (Theorem 3). The ratio of what two samples receive from a relic lies in a sharp interval that
   shrinks with the age (projective metric of Hilbert, contraction theorem of Birkhoff), so the relic part of a
   later sample is bounded from both sides without knowledge of the relic field.
5. *Sharp identified sets* (Proposition 2). The values that the data admit for any linear quantity of the relic form
   an interval whose ends are attained by threshold fields (continuous knapsack).
6. *Diffusion-limited release* (Proposition 3). A relic in a layer of low permeability supplies at most the
   half-space flux, which turns an observed concentration into an upper limit on the flow of the layer that receives
   it, and gives the chlorine-isotope signature of the released chloride.

Proposition 4 gives the order to which the statements for a frozen flow hold in the coupled model.

## Files

| file | what it does |
|---|---|
| `rg_setup.m`, `rg_par.m` | paths and the parameters shared by the experiments. The transport library is that of LEDGER-GO (`../defteri_go/lib`), the synthetic section that of LEDGER-GO and LEGACY-GO (`../trashegimia_go`), the grid that of the chloride study (`../../chloride_fk/matlab`) |
| `lib/rg_base.m`, `rg_frozen.m`, `rg_history.m`, `rg_pumped.m`, `rg_age_nl.m` | synthetic section, the step operator along a realised flow, coupled histories with exact labels and adjoint weights |
| `lib/rg_marker.m`, `rg_moldiff.m` | a non-conservative marker along a history and the identity of Theorem 1; the molecular-diffusion part of the operator |
| `lib/rg_principal.m`, `rg_aged.m` | slowest flushing mode (right and left vectors); survival weights by powers of the step operator |
| `lib/rg_hilbert.m`, `rg_birkhoff.m` | projective distance of Hilbert, projective diameter and contraction coefficient of Birkhoff |
| `lib/rg_knap.m` | sharp bound of a linear target over bounded fields that reproduce one datum |
| `lib/rg_slab.m` | series solution of the release of a layer with fresh faces, and the half-space flux |
| `rg_exp_truth.m` | structure of the operators (Lemma 1), labels, three histories with the same chloride, the markers along them, relic strengths 0.02 to 1 in the coupled model → `out/rg_truth.mat` |
| `rg_exp_survival.m` | slowest mode, survival cap against the age, forgetting, the later sample, checks with the coupled model → `out/rg_survival.mat` |
| `rg_exp_family.m` | the inflow is not known: a family of 14 inflows and the identified set of the relic share → `out/rg_family.mat` |
| `rg_exp_aquitard.m` | a relic in a layer of very low permeability: one-dimensional check and the section with a 16 m layer → `out/rg_aquitard.mat` |
| `rg_fk_export.py`, `lib/rg_fk_section.m`, `rg_exp_fk.m` | field site: the three sections of the chloride study (`../../chloride_fk/results`) as inputs of the MATLAB code; structure, survival caps, the later sample, coupled flushing, pumping → `out/rg_fk_<member>.mat` |
| `rg_collect.m` | every number of the article → `res/relic_go.json` (synthetic test) and `res_fk/relic_go_fk.json` (field site) |
| `rg_figs.m` | the nine figures (PNG and PDF in `figs/`) |
| `text_relic.py`, `text_relic_a.py`, `text_relic_b.py`, `text_relic_c.py`, `relic_common.py` | the text of Sections 1 to 4 and the helpers for numbers and references |
| `fetch_refs_relic.py` | Crossref records of the references → `res/refs_relic.json` |
| `build_relic_doc.py` | the Word file: every formula as native Word mathematics, single line spacing; `--line-numbers` and `--spacing X` for journals that ask for them (uses `../garancia_go/build_gar_doc.py`, `../word_tools` and `../ml_paradigms/word/omml.py`; needs python-docx, lxml and pandoc) |
| `res/log_*.txt` | logs of the four synthetic runs behind `res/relic_go.json` |

## Run

GNU Octave 8 or MATLAB, from this folder (times on one core of a 4-core machine):

```
octave --no-gui --eval "addpath(pwd); rg_exp_truth"                # 11 min
octave --no-gui --eval "addpath(pwd); rg_exp_survival"             # 5 min
octave --no-gui --eval "addpath(pwd); rg_exp_family(1, 3)"         # parts 1, 2 and 3 side by side, 4 min each
octave --no-gui --eval "addpath(pwd); rg_exp_family('collect')"
octave --no-gui --eval "addpath(pwd); rg_exp_aquitard"             # 5 min
python3 rg_fk_export.py                                            # field site, inputs of the three sections
octave --no-gui --eval "addpath(pwd); rg_exp_fk('p50')"            # also 'p05' and 'p95'; 8 to 18 min each
octave --no-gui --eval "addpath(pwd); rg_collect"
xvfb-run -a octave --no-gui --eval "addpath(pwd); rg_figs(1:9)"    # rg_figs(1:5) without the field runs
python3 build_relic_doc.py OUT.docx
```

A PDF for reading is made from a second build, in which long inline formulas are cut at their relation signs because
the converter turns formulas into pictures:

```
python3 build_relic_doc.py OUT_reading.docx --reading
python3 ../word_tools/omml_render.py OUT_reading.docx OUT_render.docx --pdf DIR --display-pt 12
```

## The synthetic test

A vertical section of 5 km by 80 m (1000 cells) with a slow zone, a well field that pumps from 1965 and a sample in
mid-2001. The truth is a relic of 30% seawater left in the slow zone 300 years before 1965, at an inflow of
0.86 m²/d.

- Structure (Lemma 1): no positive off-diagonal entry, row and column sums equal to the boundary flows to 3 × 10⁻¹³.
- Labels: the sample of 0.0540 of seawater (1074 mg/L) is 0.0238 relic and 0.0303 modern; the labels add up to the
  chloride to 4 × 10⁻¹⁴. Two other histories, seawater only and relic only, give the same chloride.
- Markers: the identity of Theorem 1 reproduces the marched deviation to round-off. The conservative marker is blind
  in all three histories; the retarded marker deviates by −0.914, +0.293 and +1.835 of the chloride. In the truth
  the excess is the sum of +0.980 from the flushing before 1965 and −0.687 from the pumping period: a sample whose
  chloride is 56% modern seawater has an excess.
- Survival: the slowest mode has an e-folding time of 92 y. A relic that supplies the relic part of the truth is at
  most 620 y old (475 y in the slow zone); its true age is 300 y.
- Forgetting: the sharp interval of the ratio of the later to the earlier sample shrinks from [0.065, 9 × 10⁴] at age
  zero to [0.46, 0.95] at 300 y and [0.493, 0.515] at 1000 y; 2000 random relics never leave it.
- Identified set: with the inflow unknown (14 inflows), the relic share is at most about 0.97 for a relic at least
  300 y old (between 0.91 and 0.98, the shares of the last inflow that admits the age and of the next one), about
  0.65 (0.49 to 0.66) for 500 y and below 0.18 for 1000 y. The lower end is zero throughout.
- Relic strength: the frozen-flow weights give the relic part within −0.4% to +9.4% for relics of 2% to 100% of
  seawater. The difference of a run with the relic and a run without it underestimates the relic part by 20% to 29%
  at every strength: its ratio to the relic part settles near 0.72 as the relic weakens, and not at one.
- Layer of low permeability: the release stays below the half-space flux; the cap of the water that leaves the
  gravel follows the plug-flow closed form within 0.5% to 4.5% from 100 y on and exceeds its half-space form by up
  to 8%, because dispersion smooths the plug-flow peak; the mass-balance bound holds in every year.

## Field site

The article applies the theory to section A–A′ of the Fushë-Kuqe aquifer (Albania), with three members of the
posterior of the chloride study. The code of this part is here. Its results (`res_fk/`), the figures and the text of
the field sections (`text_relic_field.py`: Sections 5 to 7 and the sentences on the site in the front matter) are
not in the repository: they are derived from the workbook `data/Fushe_Kuqe_All_Data.xlsx`, whose owners (the
Albanian Geological Survey and A. Beqiraj) gave permission for the chloride study. Without them `build_relic_doc.py`
writes Sections 1 to 4.

## Limits

- The statements hold for the discrete model with the properties (A1) to (A4) of the article, which upwind
  two-point schemes have. They say nothing about the discretisation error.
- Theorems 2 and 3 and Proposition 2 hold for a flow that does not depend on the relic. They give the leading term
  for weak relics (Proposition 4); a dense relic in the mobile part changes the flow, and the coupled model has to
  be run.
- The ageing uses a stationary natural flow and a fixed shoreline.
- The closed form of the age bound in Theorem 2(d) holds when the relic can be at least one step old; the caps are
  computed directly, because the asymptote is approached late.
- The plug-flow form of Proposition 3(c) is a statement about a model and not a bound for a dispersive layer; the
  mass-balance form holds for any mixing.
- Proposition 4 assumes that the operators of the realised history depend Lipschitz continuously on the strength of
  the relic. This is not proved; the two orders are tested numerically.
- The sign rule for a retarded cation is exact for linear exchange and a guide for real cation exchange. Mechanical
  dispersion is taken as non-fractionating for the chlorine isotopes.
- The novelty statement rests on a search of indexed abstracts.

## Verification of the references

Every reference with a DOI was checked on Crossref (`res/refs_relic.json`). The following statements of the article
were taken from abstracts, records or search summaries and are to be checked against the full texts before
submission: the sentences of Kumanova et al. (2014) on the age and the origin of the brackish water; the ratios of
the diffusion coefficients of the chlorine isotopes of Desaulniers et al. (1986), Eggenkamp et al. (1994), Groen et
al. (2000) and Eggenkamp and Coleman (2009); the reproducibility of the chlorine-isotope measurement of Godon et al.
(2004); and the decline of the artesian head and the salinities of the two aquifers, which are quoted from the
chloride study.
