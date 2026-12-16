"""Bold symbols for vectors and matrices in the LaTeX of every formula.

Latin vectors and matrices get \\mathbf, Greek ones \\boldsymbol. Scalars, indices, functions and the
components of a vector (w_{m,t}, y_{h,t}, G_{jk}, ...) stay in plain italic. Letters inside \\mathrm,
\\text, \\mathcal and \\mathbb groups are never touched. Only \\theta, \\vartheta, x, h and \\Delta are
set in bold inside subscripts and superscripts, where they stand for the same vectors as on the line.

Two markers in the source override the rules for a single occurrence: \\nb{...} keeps its content
plain and \\bm{...} sets it in bold.
"""
import re

TOK = re.compile(r'\\[A-Za-z]+|\\.|[A-Za-z]|[0-9]|\s+|.', re.S)
TEXTLIKE = {r'\mathrm', r'\text', r'\textrm', r'\mathcal', r'\mathbb', r'\operatorname', r'\mathsf',
            r'\mathbf', r'\boldsymbol', r'\mathit', r'\textit', r'\begin', r'\end'}
GREEK_BOLD = {r'\theta', r'\vartheta', r'\Sigma', r'\Omega', r'\Phi', r'\Gamma', r'\xi', r'\phi',
              r'\varepsilon', r'\nu', r'\ell', r'\zeta', r'\beta', r'\Delta', r'\lambda'}
LATIN = set('ABCDGHIJKMOPQSTUVXZabhknorsuvwxyz')
SCRIPT_BOLD = {r'\theta', r'\vartheta', 'x', 'h', r'\Delta'}


def _group_end(toks, i):
    """Index after the brace group that opens at toks[i]."""
    depth = 0
    for j in range(i, len(toks)):
        if toks[j] == '{':
            depth += 1
        elif toks[j] == '}':
            depth -= 1
            if depth == 0:
                return j + 1
    return len(toks)


def _sub(rest):
    """The subscript that follows a symbol ('' if none), as written."""
    m = re.match(r'_(\{(?:[^{}]|\{[^{}]*\})*\}|\\[A-Za-z]+|.)', rest)
    if not m:
        return ''
    s = m.group(1)
    return s[1:-1] if s.startswith('{') else s


def _paren(rest):
    """Content of a parenthesis that follows at once ('' if none)."""
    if not rest.startswith('('):
        return None
    depth = 0
    for j, ch in enumerate(rest):
        depth += ch == '('
        depth -= ch == ')'
        if depth == 0:
            return rest[1:j]
    return rest[1:]


def _component(sub):
    """A subscript that picks a component or an entry: w_{m,t}, G_{jk}, \\theta_j, I_{jj}."""
    return ',' in sub or re.fullmatch(r'[ijk]|[ijk][ijk]', sub) is not None


def _bold(t, ctx, prev, rest, whole):
    sub = _sub(rest)
    if ctx == 'script':
        if t not in SCRIPT_BOLD:
            return False
        if t == 'h':
            return not sub and not rest.lstrip().startswith(',')
        return not _component(sub)
    if prev == r'\hat' and t in ('m', 'h', 'X', 'c', r'\Delta'):
        return False                                    # estimated components and the excess estimate
    if t in GREEK_BOLD:
        if t in (r'\theta', r'\vartheta', r'\xi'):
            return not _component(sub)
        if t == r'\varepsilon':
            return sub.startswith('t') or r'\varepsilon^{\top}' in SRC[0]   # the innovation; else a small number
        if t == r'\nu':
            return bool(sub)
        if t in (r'\ell', r'\beta'):
            return not sub                              # the weight vector and the bias, not the loss
        if t == r'\Delta':
            return not (rest.startswith('(z)') or sub == 'T' or rest.lstrip().startswith('R^'))
        if t == r'\lambda':
            return whole.endswith(r'\mathrm{diag}(') and rest.startswith(')')
        return True
    if t not in LATIN:
        return False
    if t == 'A':
        return not rest.startswith('^{*}(z)')           # the scalar polynomial of the window rule
    if t == 'C':
        return not rest.startswith(r'(\Delta)')          # the cost of a change of the rule
    if t == 'G':
        return not (_component(sub) or sub == 'N' or sub[:1].isdigit())
    if t == 'I':
        return not _component(sub)
    if t == 'J':
        return sub == 'r'
    if t == 'M':
        return not re.match(r'\s*(\\big|\\Big)?\\\}|\s*\\to|\s*/', rest)   # the truncation level
    if t == 'O':
        return sub == 'c'
    if t == 'P':
        p = _paren(rest)
        return not (p is not None and re.search(r'[<>]', p))              # a probability
    if t == 'T':
        return rest.startswith(r'\phi') or rest.startswith(r'^{-\top}')
    if t == 'U':
        return not rest.lstrip().startswith(r'\subset')
    if t == 'V':
        return not (prev == r'\in' or whole.strip() == '' and rest.strip(' ,.;') == '')
    if t == 'X':
        return not sub
    if t == 'a':
        return rest.startswith('=U')
    if t == 'b':
        return rest.startswith('=U') or sub == 'i'
    if t == 'h':
        return not sub
    if t == 'k':
        return not (re.match(r'\s*(\\ge|\\le|=\s*[0-9])', rest) or sub == '2')
    if t == 'n':
        return sub.startswith('t')
    if t == 'o':
        return not rest.startswith('(')                 # little o
    if t == 'r':
        return bool(re.fullmatch(r't|t\+k|t\+1|0', sub)) and not re.search(r'd_t\(\\theta\)|\\mathbb\{E\}\\,r_t', SRC[0])
    if t == 's':
        return sub in ('t', 't+1')
    if t == 'u':
        return not sub
    if t in 'vw':
        return not _component(sub)
    if t == 'y':
        return not (_component(sub) or re.match(r'_\S+?\s*>', rest))
    if t == 'z':
        return not (re.match(r'\^\{?-', rest) or (prev == '(' and rest.startswith(')')) or sub == 'p')
    return True                                         # B, D, H, K, Q, S, Z, x


SRC = ['']


def boldify(tex):
    SRC[0] = tex
    toks = TOK.findall(tex)
    out = []

    def emit(i, end, ctx, force=None):
        prev = ''
        while i < end:
            t = toks[i]
            if t in (r'\nb', r'\bm'):
                j = i + 1
                k = _group_end(toks, j) if j < end and toks[j] == '{' else j + 1
                out.append('{')
                emit(j + 1 if toks[j] == '{' else j, k - 1 if toks[j] == '{' else k, ctx, t == r'\bm')
                out.append('}')
                i, prev = k, '}'
                continue
            if t in ('_', '^'):
                out.append(t)
                j = i + 1
                while j < end and toks[j].isspace():
                    out.append(toks[j]); j += 1
                if j < end and toks[j] == '{':
                    k = _group_end(toks, j)
                    out.append('{'); emit(j + 1, k - 1, 'script', force); out.append('}')
                    i = k
                elif j < end and toks[j] in TEXTLIKE:
                    k = _group_end(toks, j + 1) if j + 1 < end and toks[j + 1] == '{' else j + 2
                    out.extend(toks[j:k]); i = k
                elif j < end:
                    emit(j, j + 1, 'script', force); i = j + 1
                else:
                    i = j
                prev = t
                continue
            if t in TEXTLIKE:
                j = i + 1
                k = _group_end(toks, j) if j < end and toks[j] == '{' else j + 1
                out.extend(toks[i:k])
                i, prev = k, t
                continue
            if t == '{':
                k = _group_end(toks, i)
                out.append('{'); emit(i + 1, k - 1, ctx, force); out.append('}')
                i, prev = k, '}'
                continue
            if t.isspace():
                out.append(t); i += 1
                continue
            is_sym = t in GREEK_BOLD or (len(t) == 1 and t.isalpha()) or t in SCRIPT_BOLD
            if is_sym:
                rest = ''.join(toks[i + 1:end])
                whole = ''.join(out)
                b = force if force is not None else _bold(t, ctx, prev, rest, whole)
                if b:
                    t = (r'{\boldsymbol{%s}}' if t.startswith('\\') else r'{\mathbf{%s}}') % t
            out.append(t)
            prev = toks[i]
            i += 1

    emit(0, len(toks), 'base')
    return ''.join(out)
