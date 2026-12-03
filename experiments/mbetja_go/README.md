# MBETJA-GO: mbetja e PDE-së si certifikatë e kalibrimit me rrjete nervore

Rishikimi «Kalibrimi i saktë i modeleve PDE me rrjete nervore» (25 punime 2020–2026, Caltech, Oxford, Harvard) dhe prova
numerike e risisë MBETJA-GO në një akuifer bregdetar sintetik 1-D (vetëm të dhëna sintetike).

| Skedari | Roli |
|---|---|
| `search_oa.py`, `title_lookup.py`, `fetch_sel.py` | kërkimi në OpenAlex (filtër ROR) dhe verifikimi i DOI-ve te Crossref → `res/selected.json` |
| `mbetja.py` | modeli (elemente të fundme P1), zëvendësuesi PCA + MLP (numpy, Adam), ankorat, certifikatat (Propozimet 1–3), lustrimi PCG, MCMC adaptiv, intervali $[L,U]$ |
| `run_mbetja.py` | eksperimentet E1–E3 → `res/mbetja.json`, `res/mbetja_arrays.npz` (rreth 2 min, 4 CPU) |
| `mbetja_figs.py` | figurat |
| `cards_kalib.py`, `text_kalib.py`, `build_kalib_doc.py` | kartelat, teksti dhe ndërtimi i dokumentit Word (OMML) |

Rindërtimi: `python run_mbetja.py && python build_kalib_doc.py KALIBRIMI_PDE_25_ARTIKUJT_DHE_MBETJA_GO.docx`
