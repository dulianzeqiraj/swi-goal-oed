"""Adds a nested outline (bookmarks) to the PDF of the article: one entry per section, with its subsections
under it, and one per unnumbered heading and appendix, so that a PDF viewer lists them in its side panel.

    python3 tools/pdf_outline.py in.pdf out.pdf

The headings and their numbers are taken from the text blocks of the article (text_probit.blocks), numbered as
the Word builder numbers them; each heading is found in the text of the PDF, page after page, in order."""
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)


def headings():
    from text_probit import blocks
    BL, _ = blocks()
    out, n1, n2 = [], 0, 0
    for b in BL:
        if b[0] not in ('h', 'h2'):
            continue
        t = re.sub(r'\s*<<[^>]*>>', '', b[1]).strip()
        if b[0] == 'h':
            if t.startswith('#.'):
                n1 += 1
                n2 = 0
                t = f'{n1}. ' + t[2:].strip()
            out.append((1, t))
        else:
            if t.startswith('#.'):
                n2 += 1
                t = f'{n1}.{n2}. ' + t[2:].strip()
            out.append((2, t))
    have = {t for _, t in out}
    front = [(1, t) for t in ('Highlights', 'Abstract') if t not in have]
    back = [(1, 'References')] if 'References' not in have else []
    return front + out + back


def norm(s):
    s = s.replace('’', "'").replace('–', '-').replace('—', '-')
    return re.sub(r'\s+', ' ', s).strip().lower()


def page_texts(pdf):
    n = int(re.search(r'Pages:\s+(\d+)', subprocess.run(['pdfinfo', pdf], capture_output=True, text=True).stdout).group(1))
    pages = []
    for p in range(1, n + 1):
        t = subprocess.run(['pdftotext', '-f', str(p), '-l', str(p), '-layout', pdf, '-'], capture_output=True,
                           text=True).stdout
        pages.append([norm(x) for x in t.splitlines()])
    return pages


def main(src, dst):
    from pypdf import PdfReader, PdfWriter
    H = headings()
    pages = page_texts(src)
    rd = PdfReader(src)
    wr = PdfWriter()
    wr.append(rd)
    parent, p0, missing = None, 0, []
    for lev, t in H:
        key = norm(t)[:48]
        hit = None
        for p in range(p0, len(pages)):
            if any(line.startswith(key) for line in pages[p]):
                hit = p
                break
        if hit is None:
            missing.append(t)
            continue
        p0 = hit
        if lev == 1:
            parent = wr.add_outline_item(t, hit)
        else:
            wr.add_outline_item(t, hit, parent=parent)
    wr.page_mode = '/UseOutlines'
    with open(dst, 'wb') as fh:
        wr.write(fh)
    print(f'outline: {len(H) - len(missing)} of {len(H)} headings -> {dst}')
    for t in missing:
        print('  not found:', t)
    return missing


if __name__ == '__main__':
    sys.exit(1 if main(sys.argv[1], sys.argv[2]) else 0)
