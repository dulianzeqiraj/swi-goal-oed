"""RELIC-GO as two articles, assembled from the blocks of text_relic.py.

Article I, markers: is the chloride of a well modern seawater? Labels, the operator-contrast identity and its
corollaries, the sodium sign rule for non-linear exchange, the choice of measurements; at the field site the
present wedge, pumping, the sodium and the measurements that separate the origins (Steps 1, 4 and 6).
Article II, survival and certificates: can the chloride be a relic? The survival cap and its robust form,
forgetting, sharp intervals, layers of low permeability and certificates from the border of a set; at the field
site the relic in the gravel, the relic in the clay, the certificate, a later sample and the verdict by zone
(Steps 2, 3 and 5).

A part is ('range', a, b), the blocks a to b - 1 of text_relic.blocks() without the ('dest', ...) markers, or
('new', [blocks]). An override replaces block i of one article: None drops it, a string replaces its text, a
function rewrites its text, a block or a list of blocks takes its place. The sentences on the field site come
from text_relic_two_field.py, which is not part of the repository (see text_relic_field.py)."""
import re

import text_relic

try:
    import text_relic_two_field as TF
except ImportError:
    TF = None

FILES = ('RELIC_GO_I_markers.docx', 'RELIC_GO_II_survival.docx')
SPLIT = re.compile(r'(?<=[.!?])(?<!al\.)(?<!Fig\.)(?<!Eq\.)\s+(?=[A-Z(*])')


def rng(a, b):
    return ('range', a, b)


def new(*blocks):
    return ('new', list(blocks))


def sub(*pairs):
    """A rewriting that replaces each old text, which must occur exactly once, by the new one."""
    def fn(t):
        for old, nw in zip(pairs[::2], pairs[1::2]):
            assert t.count(old) == 1, f'{t.count(old)} x: {old[:70]}'
            t = t.replace(old, nw)
        return t
    return fn


def pick(text, *idx):
    """The sentences of a text with the given indices, joined."""
    s = SPLIT.split(text)
    return ' '.join(s[i] for i in idx)


def assemble(BL, spec, ov, src=None):
    """The blocks of one article; src, if given, receives the source index of each block ('new' for new ones)."""
    out = []
    src = [] if src is None else src
    for part in spec:
        if part[0] == 'new':
            out += part[1]
            src += ['new'] * len(part[1])
            continue
        for i in range(part[1], part[2]):
            b = BL[i]
            if b[0] == 'dest':
                continue
            if i in ov:
                r = ov[i]
                if r is None:
                    continue
                if isinstance(r, list):
                    out += r
                    src += [f'{i}+'] * len(r)
                    continue
                if isinstance(r, tuple):
                    b = r
                elif callable(r):
                    b = (b[0], r(b[1]), r(b[2])) if b[0] == 'stmt' else (b[0], r(b[1])) + tuple(b[2:])
                else:
                    b = (b[0], r) + tuple(b[2:])
            out.append(b)
            src.append(i if i not in ov else f'{i}*')
    return out


def rows(table, keep):
    """The summary table with the rows whose first cell names a statement of the article."""
    k, head, body = table[0], table[1], table[2]
    return (k, head[:3] + ['Check'], [r for r in body if keep(r[0])]) + tuple(table[3:])


# ------------------------------------------------------------------------------------------------ statements
STMT_I = ('Lemma 1', 'Proposition 1', 'Theorem 1', 'Corollary 1', 'Corollary 2', 'Corollary 3', 'Corollary 4',
          'Theorem 4', 'Proposition 5', 'Theorem 3', 'Proposition 2', 'Theorem 7')


def in_I(cell):
    return any(cell.startswith(s) for s in STMT_I)


def in_II(cell):
    return cell.startswith(('Lemma 1', 'Proposition 1')) or not in_I(cell)


# ------------------------------------------------------------------------------------------------ front matter
TITLES = ('Is it modern seawater? Marker identities and a sodium sign rule for chloride in coastal aquifers',
          'How long can relic seawater feed a coastal well? Survival caps, clay release and certificates without '
          'a flow model')
HIGHLIGHTS = (('Labels split relic and modern seawater exactly in variable-density models',
               'One operator identity yields the deviation of every marker from chloride',
               'A sign rule for sodium is proved for non-linear exchange and any flow history',
               'A relic forgets its shape, which bounds a later sample from both sides'),
              ('Survival caps bound the age of a relic, also for varying flows and moving shores',
               'The release of a clay layer limits the flow of the layer that receives it',
               'A relic is certified without a flow model from the border of a set',
               'Salt held against a layered flow decays over one dispersion length'))
KEYWORDS = ('seawater intrusion; relic seawater; cation exchange; chlorine isotopes; adjoint method',
            'relic seawater; palaeo-seawater; survival time; aquitard diffusion; maximum principle')
OPEN = ('Chloride in coastal wells can be modern seawater, which responds to pumping, or relic seawater of an '
        'earlier sea, which does not. ')
ABSTRACTS = (
    OPEN + 'Chloride alone cannot tell them apart, and the markers used to separate them are read with rules whose '
    'range of validity is not stated. We derive these rules in the discrete variable-density transport model, for '
    'every flow history. Labels carried by the realised flow split a sample exactly into relic and modern parts. '
    'One operator identity governs all markers: conservative marine ratios are blind to the origin for any flow, '
    'the chlorine isotopes respond only to diffusion, and a decaying marker is a clock. With non-linear exchange, a '
    'sodium deficit records rising and an excess falling chloride, in any dimension and for any flow history, under '
    'an explicit condition on the fresh water. A relic forgets its shape, so a later sample is bounded from both '
    'sides, and the smallest panel of markers that decides among given origins solves a set-covering problem. A '
    'synthetic section, '
    'computed with MATLAB code, confirms every statement.',
    OPEN + 'Whether a relic can still supply a well is usually judged from one reconstructed history. We derive '
    'bounds that hold for every history in the discrete variable-density transport model. A survival cap bounds '
    'what a relic of a given age can still supply, for one flow, for any sequence of flows of a family and for salt '
    'left behind by a moving shore. A half-space flux bounds the release of a clay layer, so '
    'an observed concentration limits the flow of the layer that receives it. Salt more concentrated than '
    'everything that has surrounded it was already there, which certifies a relic without a flow model, and by a '
    'comparison principle salt held against a layered flow decays over one dispersion length. A synthetic section, '
    'computed with MATLAB code, confirms every statement.')


def introduction(BL, a, outline):
    """The introduction of article a from the paragraphs of the one-document text, with the gap and the innovation
    of that article."""
    t14, t15, t16, t17 = (BL[i][1] for i in (14, 15, 16, 17))
    s17 = SPLIT.split(t17)
    letters = s17[0][s17[0].index('The letters GO'):]
    assert BL[17][1].startswith('**The innovation') and s17[13].startswith('(v)')

    def drop(s):                                   # a sentence without its group number '(iv) '
        return s[s.index(') ') + 2:]
    if a == 0:
        p2 = pick(t15, 0, 1, 2, 3) + ' These ' + pick(t15, 6, 7)[4:]
        p3 = (pick(t16, 0, 1, 2, 5, 7, 8) + ' There is no proof of when an exchanging cation shows a deficit or an '
              'excess outside one-dimensional columns, no identity that states when a marker can tell relic from '
              'modern seawater at all, no sharp set of the relic shares that a sample admits, and no statement of '
              'which measurements decide among given origins, and how '
              'precise they must be, as far as a search of indexed abstracts can tell.')
        p4 = ('**The innovation of this paper is one operator-contrast identity from which the rules for reading the '
              'markers of the origin of chloride follow, each with the exact condition under which it holds, among '
              'them a sign rule for sodium under non-linear exchange in any dimension and for any flow history.** '
              'The identity belongs to a theory of bounds and identities for the origin of chloride, called '
              'RELIC-GO. ' + letters + ' ' + pick(t17, 1, 2) + ' The results form three groups. ' +
              pick(t17, 4, 5, 6, 7) + ' (iii) ' +
              pick(t17, 10).replace('A relic also forgets', 'A relic forgets') + ' ' +
              pick(t17, 16))
        p5 = ('A companion paper (Beqiraj and Zeqiraj, submitted), Paper II in what follows, takes the other half of the '
              'question: how long a relic can '
              'keep supplying a well, what a layer of low permeability can release, and how a relic is certified '
              'without a flow model.')
    else:
        p2 = (pick(t15, 0, 3, 4) + ' Both routes leave a gap for the question of relic seawater. A date or an '
              'isotope ratio describes the water of the sample, not the time over which a relic can keep supplying '
              'a well. ' + pick(t15, 8))
        p3 = (pick(t16, 0, 1, 3, 4, 6, 8) + ' There is no bound on how long a relic can keep supplying a well, '
              'for one flow or for a flow that has changed; no bound that ties the release of a low-permeability '
              'layer to the flow of the layer that receives '
              'it; and no certificate of a relic that does without a flow model, as far as a search of indexed abstracts '
              'can tell.')
        p4 = ('**The innovation of this paper is a set of bounds on how long relic seawater can keep supplying a '
              'coastal well and on what a layer of clay can release, which hold for every admissible history, '
              'together with certificates of a relic that need no flow model.** They belong to a theory of '
              'bounds and identities for the origin of chloride, called RELIC-GO. ' + letters + ' ' +
              pick(t17, 1, 2) + ' All of them rest on labels carried by the realised flow, which split the '
              'chloride of any '
              'sample exactly into a relic part and a modern part (Proposition 1). The results form three groups. '
              '(i) ' + drop(pick(t17, 8)) + ' ' + pick(t17, 9) + ' (ii) ' + drop(pick(t17, 11)) + ' ' +
              pick(t17, 12) + ' (iii) ' + pick(t17, 14, 15, 17))
        p5 = ('A companion paper (Zeqiraj, submitted), Paper I in what follows, takes the other half of the '
              'question: the identity from which '
              'the rules for every marker follow, the sign rule for sodium under non-linear exchange, the '
              'bounds on a later sample and the measurements that decide among given origins.')
    p5 += (' The two papers share the setting of Section 2, the labels of Section 3.1 and the test section of '
           'Section 4.1, and each can be read on its own.')
    return [('p', t14), ('p', p2), ('p', p3), ('p', p4), ('p', p5), ('p', outline)]


def authors_II(BL):
    """The authors of Paper II: A. Beqiraj first; D. Zeqiraj, with the affiliation and e-mail of Paper I, is the
    corresponding author. ^{...} is a superscript."""
    (_, name), (_, affil), (_, mail) = BL[1:4]
    assert name == 'Dulian Zeqiraj' and mail.startswith('E-mail:')
    return [('authors', 'Prof. Dr. Arjan Beqiraj^{a}, ' + name + '^{b,*}'),
            ('affil', '^{a}Department of Earth Sciences, Faculty of Geology and Mining, Polytechnic University of '
                      'Tirana, Tirana, Albania'),
            ('affil', '^{b}' + affil),
            ('authors', '^{*}Corresponding author. ' + mail)]


def front(BL, a, W):
    title = TITLES[a] + (TF.TITLE_TAIL if W else '')
    hl = HIGHLIGHTS[a] + ((W.highlight(a),) if W else ())
    assert all(len(h) <= 85 for h in hl)
    outline = W.outline(a) if W else ('Section 2 sets up the operators. Section 3 contains the statements and '
                                      'their proofs, and Section 4 the synthetic verification.')
    return ([('title', title)] + (list(BL[1:4]) if a == 0 else authors_II(BL)) + [('h', 'Highlights')] + [('b', h) for h in hl] +
            [('h', 'Abstract'), ('p', ABSTRACTS[a] + (W.abstract_tail(a) if W else '')),
             ('kw', 'Keywords: ' + KEYWORDS[a] + (TF.KEYWORD if W else '')), ('h', '1. Introduction')] +
            introduction(BL, a, outline))


# ------------------------------------------------------------------------------------------------ theory and checks
THEORY = ('This section states the results and proves them: the labels (Section 3.1), one identity for all markers '
          'with its corollaries (Sections 3.2 and <<further>>), the sign rule for exchange with a non-linear '
          'isotherm (Section 3.8), forgetting and sharp sets (Sections 3.4 and 3.5), the panels of measurements that '
          'decide (Section 3.11) and a procedure for a '
          'well (Section 3.12).',
          'This section states the results and proves them: the labels, which the companion paper also uses '
          '(Section 3.1), the survival cap (Section 3.3), the '
          'robust cap for flows that change and an uncertain flow (Section 3.9), the order of the frozen-flow theory '
          '(Section 3.7), '
          'layers of low permeability (Section 3.6), certificates (Section 3.10) and a procedure for a well '
          '(Section 3.12).')
VERIF = 'Section 4.1 describes the test section, the sections that follow give the checks, and Table {{vsum}} ' \
        'collects them at the end.'


def not_run(BL, a):
    t = BL[255][1]
    if a == 0:
        return (pick(t, 1, 2, 3, 4) + ' A few parts are not reached by any run and rest on their proofs: the '
                'uniqueness and the monotone dependence of Theorem 4(a), the fading of Theorem 4(e) under its exact '
                'hypotheses, Proposition 5(c), and the converse statements of Theorem 7, namely that every point of '
                '[[polytope]] is attained and that [[precision]] is necessary.')
    return ('Two parts are not reached by any run and rest on their proofs: the rate [[robdecay]], and Corollary 6 '
            'for salt older than the least age of its cell.')


def procedure(a):
    """The decision procedure; the steps whose results lie in the companion paper are given in short."""
    mine, other = ('1, 4 and 6', '2, 3 and 5') if a == 0 else ('2, 3 and 5', '1, 4 and 6')
    head = {244: 'The results of the two papers combine into a procedure for a well with an observed seawater '
                 f'fraction of unknown origin. Steps {mine} use the results of this paper, and Steps {other}, given '
                 'here in short, those of the companion paper.'}
    if a == 0:
        head.update({
            246: '**Step 2, relics in the mobile part.** Bound the age of the relic part that is needed with the '
                 'survival cap of the companion paper, for the flows that the aquifer has had, and compare it with '
                 'the time since marine conditions that the geology gives.',
            247: '**Step 3, relics in layers of low permeability.** If the mobile part is excluded, turn the needed '
                 'part into a limit on the flow of the sampled layer and on the thickness of the layers that '
                 'release it (companion paper).',
            249: '**Step 5, the certificates.** Where the salinity around the well and its history are mapped, '
                 'certify without a flow model the part of the sample that exceeds everything that has surrounded '
                 'it (companion paper).',
            248: sub('(Corollary 3 and Proposition 3)', '(Corollary 3; for a release from clay, Proposition 3)')})
    else:
        head.update({
            248: '**Step 4, markers.** Read the existing chemistry with the identities of the companion paper: '
                 'marine ratios of conservative ions are blind to the question, a sodium deficit records rising and '
                 'an excess falling chloride, the chlorine isotopes separate diffusive supply from supply by flow, '
                 'and decaying constituents date the exposure.',
            250: '**Step 6, what to measure.** For the origins that remain, the companion paper gives the smallest '
                 'panel of further markers that decides, the precision that each needs, and the interval in which '
                 'the relic part of a later sample must lie.'})
    return head


LO_SAFE = ((' $=$ ', ' = '), (r'dt^{\prime}=$ net release', r'dt^{\prime}$ is the net release'))


def lo_safe(BL):
    """An equals sign that ends a formula is drawn as an inverted question mark by LibreOffice; it is written in
    words or as plain text instead."""
    def fix(t):
        for old, nw in LO_SAFE:
            t = t.replace(old, nw)
        return t
    return [b if b[0] == 'eq' else (b[0],) + tuple(fix(x) if isinstance(x, str) else x for x in b[1:]) for b in BL]


# ------------------------------------------------------------------------------------------------ the two articles
def articles(R=None):
    R = R or text_relic.load()
    BL, s = text_relic.blocks(R)
    W = TF.Words(R, BL) if s.get('field') is not None and TF is not None else None
    common = {32: sub(' Table {{notation}} of the Supplementary Material lists the symbols.', ''),
              251: ('h', '4. Synthetic verification <<verif>>'),
              252: pick(BL[252][1], 0, 1, 2, 3) + ' ' + VERIF,
              352: sub('the section of the Supplementary Material that gives the check in full',
                       'the section that gives the check')}

    spec1 = [new(*front(BL, 0, W)), rng(19, 33), rng(38, 72), rng(74, 85), rng(149, 180), rng(97, 111),
             rng(231, 253), rng(255, 275), rng(307, 318), rng(283, 291), rng(345, 350), rng(351, 354)]
    ov1 = {**common, **procedure(0)}
    ov1.update({39: THEORY[0],
                59: sub(', are given in Section <<further>> of the Supplementary Material.',
                        ', follow in Section <<further>>.'),
                74: ('h2', '#.#. Two further markers: the chlorine isotopes and a loss <<further>>'),
                255: not_run(BL, 0), 353: rows(BL[353], in_I)})

    spec2 = [new(*front(BL, 1, W)), rng(19, 33), rng(38, 49), rng(85, 97), rng(180, 199), rng(111, 114),
             rng(142, 149), rng(115, 142), rng(199, 231), rng(243, 253), rng(255, 264), rng(266, 267),
             rng(275, 283), rng(296, 307), rng(318, 345), rng(351, 354)]
    ov2 = {**common, **procedure(1)}
    ov2.update({39: THEORY[1], 255: not_run(BL, 1), 353: rows(BL[353], in_II),
                86: sub('Theorems 2 and 3 concern', 'Theorem 2 and Theorem 3 concern'),
                147: sub('(Theorems 2 and 3, Proposition 2)', '(Theorem 2, and Theorem 3 and Proposition 2)')})

    if W:
        spec1 += W.spec1()
        ov1.update(W.ov1())
        spec2 += W.spec2()
        ov2.update(W.ov2())
    s1, s2 = [], []
    a1, a2 = (lo_safe(assemble(BL, sp, ov, sr)) for sp, ov, sr in ((spec1, ov1, s1), (spec2, ov2, s2)))
    return (a1, a2), dict(later=({}, {}), files=FILES, src=(s1, s2))
