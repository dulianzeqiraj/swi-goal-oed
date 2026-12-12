"""TRIAGE-GO article: assembly of the text. The parts are text_triage_a.py (front matter, Sections 1 and 2),
text_triage_b.py (kernels, the exact triage and its alarms, extremes against faults), text_triage_c.py (witnesses,
the cost of a wrong triage), text_triage_d.py (synthetic verification), text_triage_r.py (several faulty sensors, a wrong
normal model), the field module text_triage_field.py
(application to the Fushë-Kuqe aquifer) and text_triage_e.py (discussion, conclusions, declarations, Appendix A,
references). Every number of the text is read from res/triage_go.json (tg_collect.m) and, for the field site,
from the files of res_fk.

The field module and res_fk are not part of the repository (the field results are derived from the data workbook of
the chloride study). Without them the build holds the theory and the synthetic verification.

A block is a tuple: ('title', text), ('authors', text), ('affil', text), ('h', text), ('h2', text), ('p', text),
('b', text), ('kw', text), ('stmt', label, text), ('proof', text), ('eq', key, tex or list of lines),
('table', header, rows, widths in cm, font size[, column groups]), ('img', key, width in cm), ('cap', text),
('refs',). In a text, $...$ is mathematics, [[key]] the number of an equation and {{key}} the number of a figure
or table."""
import json
import os

import triage_common
from triage_common import all_refs  # noqa: F401  (used by the builder)
import text_triage_a
import text_triage_b
import text_triage_c
import text_triage_d
import text_triage_r
import text_triage_e
try:
    import text_triage_field
except ImportError:
    text_triage_field = None

HERE = os.path.dirname(os.path.abspath(__file__))


def load():
    """Results of the synthetic test, and those of the field site when they are present."""
    with open(os.path.join(HERE, 'res', 'triage_go.json'), encoding='utf-8') as fh:
        R = json.load(fh)
    if text_triage_field is not None:
        R.update(text_triage_field.load(HERE))
    return R


def field(R):
    """The field module, when it and the field results are both present; otherwise None."""
    return text_triage_field if text_triage_field is not None and 'fk' in R else None


def abstract(R, FT=None):
    yd = R['year']['design']
    fl = yd['filters']
    ia = yd['phases'].index('all')
    it, ii = fl.index('triage'), fl.index('inflated')
    return ('A storm surge, a drought, a new well and a faulty sensor all reach the data assimilation of a '
            'coastal aquifer as innovations the normal model cannot explain. TRIAGE-GO states, before any '
            'storm, which extreme events a given network can tell from which sensor faults, how fast, and at what '
            'cost. Closed-form kernels bound the peak and energy that storms and droughts write into the heads and '
            'give the radius beyond which a piezometer cannot see a storm. The Kalman filter itself computes the '
            'exact posterior over every event and fault. Offsets and drifts obey square and cube-root laws, and the probability of confusing two anomalies depends on one angle between their whitened '
            'signatures. The information about an event that survives any fault of one sensor equals that of the '
            'others, and a test built on it keeps its level under every fault; joint faults lose a share '
            'bounded by the cosines between sensors, and a wrong normal model rescales an alarm by one ratio of '
            'variances. MATLAB code verifies every statement on a synthetic aquifer: over 100 stormy years, '
            'the triage filter with a tide gauge and one witness piezometer covers the abstraction '
            + f'{100 * yd["coverage"][it][3][ia]:.0f}' + '% of the time with an error '
            + f'{yd["rmse"][ii][3][ia] / yd["rmse"][it][3][ia]:.1f}' + ' times smaller than an inflated filter.'
            + (FT.abstract_tail(R) if FT else ''))


def blocks(R=None):
    """All blocks of the article and the dictionary of shared strings."""
    R = R or load()
    del triage_common.CITED[:]
    FT = field(R)
    s = dict(abstract=abstract(R, FT), field=FT)
    B = []
    for mod in (text_triage_a, text_triage_b, text_triage_c, text_triage_d, text_triage_r) + ((FT,) if FT else ()) + \
            (text_triage_e,):
        B += mod.part(R, s)
    return B, s


if __name__ == '__main__':
    BL, S = blocks()
    kinds = {}
    for b in BL:
        kinds[b[0]] = kinds.get(b[0], 0) + 1
    print(kinds, '| abstract', len(S['abstract'].split()), 'words')
