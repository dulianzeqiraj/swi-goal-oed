"""Verifikon në Crossref 25 DOI-të e zgjedhura dhe merr abstraktet nga OpenAlex."""
import json, time, urllib.request, urllib.parse
SEL = [('C1','10.1016/j.jcp.2020.109716'),('C2','10.1088/1361-6420/ac99fa'),('C3','10.1017/s0962492924000060'),('C4','10.1145/3648506'),
 ('C5','10.5802/smai-jcm.74'),('C6','10.3934/fods.2024037'),('C7','10.1137/21m1442942'),('C8','10.1016/j.jcp.2024.113157'),('C9','10.1029/2022ms003105'),
 ('C10','10.1109/tgrs.2023.3264210'),('C11','10.1090/cams/10'),
 ('O1','10.1016/j.jcp.2023.112016'),('O2','10.1016/j.jcp.2020.109811'),('O3','10.1007/s10208-022-09556-w'),('O4','10.1038/s41598-022-08745-5'),
 ('O5','10.1371/journal.pcbi.1008462'),('O6','10.1098/rsif.2020.0987'),('O7','10.1029/2021ms002521'),
 ('H1','10.1038/s41586-024-07744-y'),('H2','10.1073/pnas.2101784118'),('H3','10.1093/pnasnexus/pgae005'),('H4','10.5194/gmd-18-1661-2025'),
 ('H5','10.1038/s41467-024-53165-w'),('H6','10.1038/s41467-022-28957-7'),('H7','10.1080/00031305.2026.2669086')]
H = {'User-Agent': 'doc-builder/1.0'}
def get(u):
    for k in range(4):
        try: return json.load(urllib.request.urlopen(urllib.request.Request(u, headers=H), timeout=60))
        except Exception as e: err = e; time.sleep(4 * (k + 1))
    return {'error': str(err)}
out = []
for k, doi in SEL:
    c = get('https://api.crossref.org/works/' + doi).get('message', {})
    o = get('https://api.openalex.org/works/doi:' + doi)
    inv = o.get('abstract_inverted_index') or {}
    words = sorted(((p, w) for w, ps in inv.items() for p in ps)); ab = ' '.join(w for _, w in words)
    au = [(a.get('family', ''), a.get('given', '')) for a in c.get('author', [])]
    dp = (c.get('published-print') or c.get('published-online') or c.get('issued') or {}).get('date-parts', [[None]])[0]
    ins = sorted({i['display_name'] for a in o.get('authorships', []) for i in a['institutions']})
    out.append({'id': k, 'doi': doi, 'ok': bool(c), 'title': (c.get('title') or [''])[0], 'authors': au, 'year': dp[0],
                'journal': (c.get('container-title') or [''])[0], 'volume': c.get('volume', ''), 'issue': c.get('issue', ''),
                'page': c.get('page', c.get('article-number', '')), 'type': c.get('type'), 'abstract': ab, 'insts': ins, 'cit': o.get('cited_by_count')})
    print(k, 'OK' if c else 'FAIL', dp[0], (c.get('title') or [''])[0][:70], '|', (c.get('container-title') or [''])[0][:30], '| abs', len(ab))
    time.sleep(0.8)
json.dump(out, open('res/selected.json', 'w'), ensure_ascii=False, indent=1)
