"""MIRAGE-GO article: assembly of the text. The parts are text_mirage_a.py (front matter, Sections 1 and 2),
text_mirage_b.py (compartments, learning, forgetting), text_mirage_c.py (deception, price of honesty, design and the
procedure), text_mirage_d.py (synthetic verification), the field module text_mirage_field.py (application to the
Fushë-Kuqe aquifer) and text_mirage_e.py (discussion, conclusions, declarations, Appendix A, references). Every
number of the text is read from res/mirage_go.json (mg_collect.m) and, for the field site, from the files of res_fk.

The field module and res_fk are not part of the repository (the field results are derived from the data workbook of
the chloride study). Without them the build holds the theory and the synthetic verification.

A block is a tuple: ('title', text), ('authors', text), ('affil', text), ('h', text), ('h2', text), ('p', text),
('b', text), ('kw', text), ('stmt', label, text), ('proof', text), ('eq', key, tex or list of lines),
('table', header, rows, widths in cm, font size), ('img', key, width in cm), ('cap', text), ('refs',).
In a text, $...$ is mathematics, [[key]] the number of an equation and {{key}} the number of a figure or table."""
import json
import os

import mirage_common
from mirage_common import all_refs  # noqa: F401  (used by the builder)
import text_mirage_a
import text_mirage_b
import text_mirage_c
import text_mirage_d
import text_mirage_e
try:
    import text_mirage_field
except ImportError:
    text_mirage_field = None

HERE = os.path.dirname(os.path.abspath(__file__))


def load():
    """Results of the synthetic test, and those of the field site when they are present."""
    with open(os.path.join(HERE, 'res', 'mirage_go.json'), encoding='utf-8') as fh:
        R = json.load(fh)
    if text_mirage_field is not None:
        R.update(text_mirage_field.load(HERE))
    return R


def field(R):
    """The field module, when it and the field results are both present; otherwise None."""
    return text_mirage_field if text_mirage_field is not None and 'fk' in R else None


def abstract(R, FT=None):
    return ('Records of heads are used to estimate the initial and boundary conditions of coastal aquifers: the '
            'state that past pumping left in a clay layer, the level of the sea, the recharge and unlicensed '
            'abstraction. MIRAGE-GO states, for each goal and before any data, what a record can learn about these '
            'terms and whether the estimate deceives when some of them are omitted. A diffusing clay '
            'layer is exactly a set of compartments with closed-form rates and capacities, so the aquifer with its '
            'clay is Markovian and self-adjoint. A record bound and an information clock state how much of an '
            'initial condition any record can learn, and by when; boundary constants are learnt at the rate 1/n '
            'unless aliased. With an omitted term, the standardized error of a goal is normal, with a '
            'variance and a mean computable before the data; this deception grows like n for persistent omissions '
            'and decays like 1/n for transient ones. Carrying the omitted term costs at most the inverse squared '
            'sine of the smallest principal angle between the signatures, and never more than the deception it '
            'removes; measurements are ranked by the honest variance. MATLAB code verifies every '
            'statement on a synthetic aquifer.' + (FT.abstract_tail(R) if FT else ''))


def blocks(R=None):
    """All blocks of the article and the dictionary of shared strings."""
    R = R or load()
    del mirage_common.CITED[:]
    FT = field(R)
    s = dict(abstract=abstract(R, FT), field=FT)
    B = []
    for mod in (text_mirage_a, text_mirage_b, text_mirage_c, text_mirage_d) + ((FT,) if FT else ()) + \
            (text_mirage_e,):
        B += mod.part(R, s)
    return B, s


if __name__ == '__main__':
    BL, S = blocks()
    kinds = {}
    for b in BL:
        kinds[b[0]] = kinds.get(b[0], 0) + 1
    print(kinds, '| abstract', len(S['abstract'].split()), 'words')
