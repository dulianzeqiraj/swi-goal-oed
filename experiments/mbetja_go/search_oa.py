"""Kërkim në OpenAlex: artikuj 2020-2026 me autorë nga Caltech, Oxford, Harvard mbi kalibrimin e modeleve PDE me rrjete neurale."""
import json, sys, time, urllib.request, urllib.parse
ROR = {'Caltech': 'https://ror.org/05dxps055', 'Oxford': 'https://ror.org/052gg0110', 'Harvard': 'https://ror.org/03vek6s52'}
Q = ['inverse problem neural network partial differential equation', 'neural operator', 'physics-informed neural network inverse',
     'Bayesian inverse problem neural', 'ensemble Kalman inversion', 'parameter estimation partial differential equations machine learning',
     'operator learning', 'calibration emulator', 'model error learning dynamical systems', 'surrogate model Bayesian calibration PDE',
     'learning closures partial differential equations', 'data assimilation neural network', 'Gaussian process partial differential equations',
     'differentiable physics hybrid model', 'equation discovery sparse regression']
out = {}
for inst, ror in ROR.items():
    for q in Q:
        url = 'https://api.openalex.org/works?' + urllib.parse.urlencode({
            'search': q, 'filter': f'authorships.institutions.ror:{ror},publication_year:2020-2026,type:article|review',
            'sort': 'cited_by_count:desc', 'per-page': 25,
            'select': 'id,doi,title,publication_year,cited_by_count,primary_location,authorships,type'})
        for k in range(3):
            try:
                r = json.load(urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'doc-builder/1.0'}), timeout=60)); break
            except Exception as e:
                print('retry', e, file=sys.stderr); time.sleep(5)
        else: continue
        for w in r['results']:
            d = out.setdefault(w['id'], {'title': w['title'], 'year': w['publication_year'], 'doi': w['doi'], 'cit': w['cited_by_count'],
                'venue': ((w.get('primary_location') or {}).get('source') or {}).get('display_name'),
                'authors': [a['author']['display_name'] for a in w['authorships']][:8], 'n_auth': len(w['authorships']),
                'insts': sorted({i['display_name'] for a in w['authorships'] for i in a['institutions']}), 'hits': []})
            d['hits'].append(inst + ':' + q)
        time.sleep(0.3)
json.dump(out, open('res/oa_candidates.json', 'w'), ensure_ascii=False, indent=0)
print(len(out))
