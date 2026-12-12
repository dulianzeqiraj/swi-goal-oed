import json, sys, time, urllib.request, urllib.parse, re
T = sys.argv[1:]
for t in T:
    url = 'https://api.openalex.org/works?' + urllib.parse.urlencode({'filter': 'title.search:' + t, 'per-page': 3,
          'select': 'doi,title,publication_year,cited_by_count,primary_location,authorships'})
    try: r = json.load(urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'doc-builder/1.0'}), timeout=60))
    except Exception as e: print('ERR', t, e); continue
    for w in r['results'][:2]:
        ins = sorted({i['display_name'] for a in w['authorships'] for i in a['institutions'] if re.search('Caltech|California Institute|Oxford|Harvard', i['display_name'])})
        print(w['publication_year'], w['cited_by_count'], (w['title'] or '')[:90], '|', ((w.get('primary_location') or {}).get('source') or {}).get('display_name'), '|', w['doi'], '|', ', '.join(a['author']['display_name'] for a in w['authorships'][:5]), '|', ins)
    time.sleep(0.25)
