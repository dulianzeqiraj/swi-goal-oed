"""YEARS-GO article: assembly of the text. The parts are text_years_a.py (front matter, Sections 1 and 2),
text_years_b.py (the identity, the years, the value of the logs: Sections 3 to 5), text_years_c.py (the critic,
the tail, the memory of a rule, its landscape and closure: Sections 6 to 9), text_years_d.py (the errors of deep
agents and the discussion: Sections 10 and 11) and text_years_e.py (conclusions, declarations, Appendices A and
B, references). Every number of the text is read from res/years.json (yg_collect.m).

A block is a tuple: ('title', text), ('authors', text), ('affil', text), ('h', text), ('h2', text), ('p', text),
('b', text), ('kw', text), ('stmt', label, text), ('proof', text), ('eq', key, tex or list of lines),
('table', header, rows, widths in cm, font size[, column groups]), ('img', key, width in cm), ('cap', text),
('refs',). In a text, $...$ is mathematics, [[key]] the number of an equation, {{key}} the number of a figure
or table and <<key>> the number of a section."""
import json
import os
import re

import years_common
from years_common import all_refs  # noqa: F401  (used by the builder)
import text_years_a
import text_years_b
import text_years_c
import text_years_d
import text_years_e

HERE = os.path.dirname(os.path.abspath(__file__))


def load():
    with open(os.path.join(HERE, 'res', 'years.json'), encoding='utf-8') as fh:
        return json.load(fh)


def abstract(R):
    E2, E4, E10 = R['E2'], R['E4'], R['E10']
    y4, y8 = E2['phys4']['years1'], E2['phys8']['years1']
    eq2 = next(r for r in E4['eq'] if abs(r[0] - 0.02) < 1e-9)
    base = next(r for r in R['E6']['sweep'] if r[0] == 1 and abs(r[1] - 0.995) < 1e-9)
    yv = float(f'{base[7]:.3g}')
    yv_s = f'{yv:,.0f}'.replace(',', ' ')
    n44 = int(E10['w5']['count'])
    return ('Deep reinforcement learning promises pumping rules for coastal aquifers learnt from operating '
            'records, but not how many years of them an agent needs or which teach fastest. '
            'YEARS-GO answers both for a test aquifer whose clays hide salt. The excess cost of any rule using '
            'only the records equals its mean square distance from the optimal '
            'action, which certifies training. A local minimax floor, computed exactly from the Fisher '
            'information, is the least excess any learner of a regular family can guarantee near the true '
            'aquifer: from careful operators’ logs, a rule within 1% of the optimum '
            f'needs {y4:.0f} years with a four-parameter physical model and '
            f'{y8:.0f} with eight. Lowering the operating gain reduces the floor in proportion to the square root of its '
            f'cost, a planned perturbation only linearly ({eq2[3]:.1f} against {eq2[4]:.1f} years for '
            '2% of the optimal cost), yet coverage measures of offline learning rank the logs of timid '
            'operators last. Four past rates and four readings carry the filtered clay salt exactly; over them '
            'a linear rule’s excess is an exact quadratic form, policy gradient with a quasi-Newton finish reached the '
            f'optimum from all {n44} starts, and projected policy iteration diverged even from there. '
            f'Valuing a rule to 1% from one record takes {yv_s} years of logs. Deep agents trained in fitted '
            'models reached the floor, their errors were not additive, and those that stalled kept less clay '
            'salt in their window than chance departures of equal cost. Open MATLAB/Octave code reproduces '
            'every number.')


def blocks(R=None):
    """All blocks of the article and the dictionary of shared strings."""
    R = R or load()
    del years_common.CITED[:]
    s = dict(abstract=abstract(R))
    B = []
    for mod in (text_years_a, text_years_b, text_years_c, text_years_d, text_years_e):
        B += mod.part(R, s)
    return B, s


def plain(t):
    """The text of a block without its mathematics, for counting words."""
    return re.sub(r'\$[^$]*\$', 'x', t)


if __name__ == '__main__':
    B, s = blocks()
    kinds = {}
    for b in B:
        kinds[b[0]] = kinds.get(b[0], 0) + 1
    words = 0
    for b in B:
        if b[0] in ('p', 'b', 'proof', 'cap', 'h', 'h2', 'title', 'kw'):
            words += len(plain(b[1]).split())
        elif b[0] == 'stmt':
            words += len(plain(b[2]).split())
    print(len(B), 'blocks;', kinds)
    print('words (text, statements, proofs, captions):', words)
    print('abstract words:', len(s['abstract'].split()))
    print('references cited:', len(years_common.CITED))
