"""PR-GO-OED article: assembly of the text. The parts are text_prgo_a.py (front matter, introduction, setting,
theory), text_prgo_b.py (computation, synthetic verification), text_prgo_c.py (field study, discussion,
conclusions, declarations, references) and text_prgo_p.py (Appendix A, proofs). Every number of the text is read
from res/prgo.json (pr_collect.m).

A block is a tuple: ('title', text), ('authors', text), ('affil', text), ('h', text), ('h2', text), ('p', text),
('b', text), ('kw', text), ('stmt', label, text), ('proof', text), ('eq', key, tex or list of lines),
('table', header, rows, widths in cm, font size[, column groups]), ('img', key, width in cm), ('cap', text),
('refs',). In a text, $...$ is mathematics, [[key]] the number of an equation and {{key}} the number of a figure
or table."""
import json
import os

import prgo_common
from prgo_common import all_refs, f, pc  # noqa: F401  (all_refs is used by the builder)
import text_prgo_a
import text_prgo_b
import text_prgo_c
import text_prgo_p

HERE = os.path.dirname(os.path.abspath(__file__))


def load():
    with open(os.path.join(HERE, 'res', 'prgo.json'), encoding='utf-8') as fh:
        return json.load(fh)


def blocks(R=None):
    """All blocks of the article and the dictionary of shared strings."""
    R = R or load()
    del prgo_common.CITED[:]
    s = dict(abstract=text_prgo_c.abstract(R), highlights=text_prgo_c.highlights(R))
    B = []
    for mod in (text_prgo_a, text_prgo_b):
        B += mod.part(R, s)
    B += text_prgo_c.part(R, s, text_prgo_p)
    return B, s


if __name__ == '__main__':
    BL, S = blocks()
    kinds = {}
    for b in BL:
        kinds[b[0]] = kinds.get(b[0], 0) + 1
    print(kinds, '| abstract', len(S['abstract'].split()), 'words')
    for h in S['highlights']:
        print(len(h), h)
