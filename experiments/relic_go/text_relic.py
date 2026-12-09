"""RELIC-GO article: assembly of the text. The parts are text_relic_a.py (front matter, Sections 1 and 2),
text_relic_b.py (Section 3, theory), text_relic_c.py (Section 4, synthetic verification) and the field module
text_relic_field.py (Section 5, application to the field site; Sections 6 and 7; declarations). Every number of
the text is read from res/relic_go.json and res_fk/relic_go_fk.json (rg_collect.m).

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
import text_relic_c
try:
    import text_relic_field
except ImportError:
    text_relic_field = None

HERE = os.path.dirname(os.path.abspath(__file__))


def load():
    """Results of the synthetic test, and those of the field site when they are present."""
    with open(os.path.join(HERE, 'res', 'relic_go.json'), encoding='utf-8') as fh:
        R = json.load(fh)
    p = os.path.join(HERE, 'res_fk', 'relic_go_fk.json')
    if os.path.isfile(p):
        with open(p, encoding='utf-8') as fh:
            R.update(json.load(fh))
    return R


def field(R):
    """The field module, when it and the field results are both present; otherwise None."""
    return text_relic_field if text_relic_field is not None and 'fk' in R else None


def abstract(R, FT=None):
    return ('Chloride in a coastal well can be modern seawater, which responds to pumping, or relic seawater from an '
            'earlier marine stage, which does not. A chloride value cannot tell them apart, and the rules for reading '
            'markers have no stated range of validity. We derive what every admissible history must satisfy in the '
            'discrete variable-density transport model. Labels carried by the realised flow split a sample exactly '
            'into relic and modern parts. One operator identity gives the deviation of any marker from chloride: '
            'conservative markers of marine signature are blind to the origin, a retarded cation takes the sign of '
            'the weighted chloride history, the heavy chlorine isotope responds only to diffusion, and a decaying '
            'marker is a clock. A survival cap bounds the age of any relic still supplying a sample, sharp intervals '
            'predict a later sample without knowing the relic field, and a half-space flux bounds the release from '
            'low-permeability layers and thereby the flow of the receiving layer. All statements are verified on a '
            'synthetic section with MATLAB code.' + (FT.abstract_tail(R) if FT else ''))


def blocks(R=None):
    """All blocks of the article and the dictionary of shared strings."""
    R = R or load()
    del relic_common.CITED[:]
    FT = field(R)
    s = dict(abstract=abstract(R, FT), field=FT)
    B = []
    for mod in (text_relic_a, text_relic_b, text_relic_c) + ((FT,) if FT else ()):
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
