"""PROBIT-GO article: assembly of the text. The parts are text_probit_a.py (front matter, Sections 1 and 2),
text_probit_b.py (the exact posterior, the screen transform, the laboratory window, the worth of a report),
text_probit_c.py (dropping and clipping, the width and the evidence, the exact filter, computation),
text_probit_d.py (synthetic verification), the field module text_probit_field.py (application to the Fushë-Kuqe
aquifer) and text_probit_e.py (discussion, conclusions, declarations, Appendix A, references). Every number of the
text is read from res/probit_go.json (pb_collect.m) and, for the field site, from the files of res_fk.

The field module and res_fk are not part of the repository (the field results are derived from the data workbook of
the chloride study). Without them the build holds the theory and the synthetic verification.

A block is a tuple: ('title', text), ('authors', text), ('affil', text), ('h', text), ('h2', text), ('p', text),
('b', text), ('kw', text), ('stmt', label, text), ('proof', text), ('eq', key, tex or list of lines),
('table', header, rows, widths in cm, font size[, column groups]), ('img', key, width in cm), ('cap', text),
('refs',). In a text, $...$ is mathematics, [[key]] the number of an equation, {{key}} the number of a figure
or table and <<key>> the number of a section."""
import json
import os

import probit_common
from probit_common import all_refs  # noqa: F401  (used by the builder)
import text_probit_a
import text_probit_b
import text_probit_c
import text_probit_d
import text_probit_e
try:
    import text_probit_field
except ImportError:
    text_probit_field = None

HERE = os.path.dirname(os.path.abspath(__file__))


def load():
    """Results of the synthetic test, and those of the field site when they are present."""
    with open(os.path.join(HERE, 'res', 'probit_go.json'), encoding='utf-8') as fh:
        R = json.load(fh)
    if text_probit_field is not None:
        R.update(text_probit_field.load(HERE))
    return R


def field(R):
    """The field module, when it and the field results are both present; otherwise None."""
    return text_probit_field if text_probit_field is not None and 'fk' in R else None


def abstract(R, FT=None):
    X = R['compare']['X']
    i = {n: k for k, n in enumerate(X['names'])}
    ie, idr, ic = i['exact'], i['dropped'], i['clipped']
    S3 = R['screen']['X3']
    return ('Chloride samples of the mixing zone of coastal aquifers come as analyses, values beyond reporting '
            'limits, classes of old maps and alarms, drawn over screens tens of metres long. PROBIT-GO assimilates all of them exactly. A screen transform, the inverse of the '
            'screen-averaged error-function profile, makes the seawater fraction of any screen an exact linear '
            'Gaussian reading of the depth of the mixing zone, which the plain probit of a screen is not. A '
            'laboratory window decides whether a measured value is such a reading or only an event, and every '
            'event enters a posterior whose moments, evidence and exceedance probabilities are ratios of '
            'multivariate normal box probabilities. The worth of a report for a goal has a closed form, and a '
            'switch keeps at most 2/π of the information of a reading. Dropping or clipping censored samples '
            'biases the mixing zone, one sampling depth cannot identify its width, and an exact filter forgets old '
            'events geometrically. Open MATLAB code verifies every statement on a synthetic aquifer: over three '
            'years of quarterly campaigns the exact filter had a root mean square error of '
            + f'{X["rmse"][ie]:.2f}' + ' m for the depth at a supply well, against ' + f'{X["rmse"][idr]:.2f}'
            + ' m with censored samples dropped and ' + f'{X["rmse"][ic]:.2f}' + ' m with them clipped.'
            + (FT.abstract_tail(R) if FT else ''))


def blocks(R=None):
    """All blocks of the article and the dictionary of shared strings."""
    R = R or load()
    del probit_common.CITED[:]
    FT = field(R)
    s = dict(abstract=abstract(R, FT), field=FT)
    B = []
    for mod in (text_probit_a, text_probit_b, text_probit_c, text_probit_d) + ((FT,) if FT else ()) + \
            (text_probit_e,):
        B += mod.part(R, s)
    return B, s


if __name__ == '__main__':
    BL, S = blocks()
    kinds = {}
    for b in BL:
        kinds[b[0]] = kinds.get(b[0], 0) + 1
    words = sum(len(str(x).split()) for b in BL for x in b[1:] if isinstance(x, str))
    print(kinds, '| abstract', len(S['abstract'].split()), 'words | text', words, 'words')
