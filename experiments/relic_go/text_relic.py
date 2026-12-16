"""RELIC-GO article: assembly of the text. The parts are text_relic_a.py (front matter, Sections 1 and 2),
text_relic_b.py and text_relic_b2.py (Section 3, theory), text_relic_c.py and text_relic_c2.py (Section 4, synthetic
verification) and the field module
text_relic_field.py (Section 5, application to the field site; Sections 6 and 7; declarations). Every number of
the text is read from res/relic_go.json (rg_collect.m) and, for the field site, from the files of res_fk.

The field module and res_fk are not part of the repository (the results are derived from the workbook of the
chloride study, whose owners gave permission for that study). Without them the build holds Sections 1 to 4.

A block is a tuple: ('title', text), ('authors', text), ('affil', text), ('h', text), ('h2', text), ('p', text),
('b', text), ('kw', text), ('stmt', label, text), ('proof', text), ('eq', key, tex or list of lines),
('table', header, rows, widths in cm, font size), ('img', key, width in cm), ('cap', text), ('refs',).
In a text, $...$ is mathematics, [[key]] the number of an equation and {{key}} the number of a figure or table."""
import json
import os

import relic_common
from relic_common import all_refs, pc, f  # noqa: F401  (all_refs is used by the builder)
import text_relic_a
import text_relic_b
import text_relic_b2
import text_relic_c
import text_relic_c2
try:
    import text_relic_field
except ImportError:
    text_relic_field = None

HERE = os.path.dirname(os.path.abspath(__file__))


def load():
    """Results of the synthetic test, and those of the field site when they are present."""
    with open(os.path.join(HERE, 'res', 'relic_go.json'), encoding='utf-8') as fh:
        R = json.load(fh)
    with open(os.path.join(HERE, 'res', 'text_values.json'), encoding='utf-8') as fh:
        R['textv'] = json.load(fh)                              # values derived by rg_text_values.m
    if text_relic_field is not None:
        R.update(text_relic_field.load(HERE))
    return R


def field(R):
    """The field module, when it and the field results are both present; otherwise None."""
    return text_relic_field if text_relic_field is not None and 'fk' in R else None


def abstract(R, FT=None):
    return ('Chloride in coastal wells can be modern seawater, which responds to pumping, or relic seawater of an '
            'earlier sea, which does not. Chloride alone cannot tell them apart. We derive what every history '
            'must satisfy in the discrete variable-density model. Labels carried by the realised flow split a '
            'sample exactly into relic and modern parts. One operator identity governs all markers. Conservative '
            'marine ratios are blind to the origin, and chlorine isotopes respond only to diffusion. With '
            'non-linear exchange, a sodium deficit records rising and an excess falling chloride for any flow '
            'history, under an explicit condition. Survival caps bound the age of a relic for one flow, for '
            'families of flows and for a moving shore. A half-space flux bounds the release of clay and the flow '
            'of the receiving layer. By a comparison principle, salt held against a layered flow decays over one '
            'dispersion length. A decision theorem states which markers separate given origins. A synthetic '
            'section (MATLAB code) confirms the statements.' +
            (FT.abstract_tail(R) if FT else ''))


def blocks(R=None):
    """All blocks of the article and the dictionary of shared strings."""
    R = R or load()
    del relic_common.CITED[:]
    FT = field(R)
    s = dict(abstract=abstract(R, FT), field=FT)
    B = []
    for mod in (text_relic_a, text_relic_b, text_relic_b2, text_relic_c, text_relic_c2) + ((FT,) if FT else ()):
        B += mod.part(R, s)
    if not FT:
        B.append(('refs',))
    return B, s


if __name__ == '__main__':
    BL, S = blocks()
    kinds = {}
    for b in BL:
        kinds[b[0]] = kinds.get(b[0], 0) + 1
    print(kinds)
    print('abstract:', len(S['abstract'].split()), 'words')
    for b in BL:
        if b[0] == 'b' and len(b[1]) < 100:
            print(len(b[1]), b[1])
    print(len(all_refs()), 'references')
