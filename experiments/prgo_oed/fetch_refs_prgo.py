"""Crossref records of the references of the PR-GO-OED article -> res/refs_prgo.json (bibliographic data only).

usage: python3 fetch_refs_prgo.py
Books without a Crossref record are entered by hand in prgo_common.py (OTHER)."""
import json
import os
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
DOIS = {
    'berger1994': '10.1007/bf02562676',
    'berger1985': '10.1007/978-1-4757-4286-2',
    'dasgupta1991': '10.1214/aos/1176348247',
    'chaloner1995': '10.1214/ss/1177009939',
    'verdu1984': '10.1109/tit.1984.1056876',
    'eldar2004': '10.1109/tsp.2004.828931',
    'donoho1994': '10.1214/aos/1176325367',
    'sion1958': '10.2140/pjm.1958.8.171',
    'lauter1975': '10.1080/02331887508801248',
    'gaffke1989': '10.1080/02331888908802199',
    'spock2010': '10.1007/s00477-009-0334-y',
    'etzioni1993': '10.1080/01621459.1993.10476425',
    'micchelli1977': '10.1007/978-1-4684-2388-4_1',
    'bental2013': '10.1287/mnsc.1120.1641',
    'rahimian2022': '10.5802/ojmo.15',
    'alexanderian2021': '10.1088/1361-6420/abe10c',
    'attia2018': '10.1088/1361-6420/aad210',
    'wu2023': '10.1137/21m1466542',
    'attia2025': '10.1137/24m1667543',
    'chowdhary2026': '10.1137/24m1693921',
    'huan2024': '10.1017/s0962492924000023',
    'rainforth2024': '10.1214/23-sts915',
    'joshi2009': '10.1109/tsp.2008.2007095',
    'bertsimas2016': '10.1214/15-aos1388',
    'frangioni2006': '10.1007/s10107-005-0594-3',
    'gunluk2010': '10.1007/s10107-010-0360-z',
    'pukelsheim2006': '10.1137/1.9780898719109',
    'boyd2004': '10.1017/cbo9780511804441',
    'elfving1952': '10.1214/aoms/1177729442',
    'chaloner1984': '10.1214/aos/1176346407',
    'huang2020': '10.1073/pnas.1920913117',
    'simpson2017': '10.1214/16-sts576',
    'fuglstad2019': '10.1080/01621459.2017.1415907',
    'andrews2021': '10.3982/ecta18155',
    'gong2021': '10.1214/19-sts765',
    'kallioinen2024': '10.1007/s11222-023-10366-5',
    'evans2006': '10.1214/06-ba129',
    'kitanidis1986': '10.1029/wr022i004p00499',
    'kitanidis1995': '10.1029/95wr01945',
    'nowak2010': '10.1029/2009wr008312',
    'leube2012': '10.1029/2010wr010137',
    'nowak2012': '10.1029/2011wr011016',
    'neuman2012': '10.1016/j.advwatres.2011.02.007',
    'diggle2006': '10.1111/j.1467-9469.2005.00469.x',
    'feyen2005': '10.1029/2003wr002901',
    'freeze1990': '10.1111/j.1745-6584.1990.tb01989.x',
    'james1994': '10.1029/94wr01972',
    'herrera2005': '10.1029/2004wr003626',
    'tiedeman2003': '10.1029/2001wr001255',
    'dausman2010': '10.1111/j.1745-6584.2010.00679.x',
    'kikuchi2015': '10.1002/2014wr016795',
    'pham2016': '10.1002/2015wr017474',
    'refsgaard2012': '10.1016/j.advwatres.2011.04.006',
    'enemark2019': '10.1016/j.jhydrol.2018.12.007',
    'linde2015': '10.1016/j.advwatres.2015.09.019',
    'carrera2005': '10.1007/s10040-004-0404-7',
    'rojas2008': '10.1029/2008wr006908',
    'werner2013': '10.1016/j.advwatres.2012.03.004',
    'strack1976': '10.1029/wr012i006p01165',
    'sreekanth2014': '10.1061/(asce)wr.1943-5452.0000406',
    'moore2005': '10.1029/2004wr003501',
    'demarsily2005': '10.1007/s10040-004-0432-3',
    'sun2007b': '10.1029/2006wr004888',
    'armstrong2018': '10.3982/ecta14434',
    'wiens2005b': '10.1002/env.701',
    'hansen2001': '10.1257/aer.91.2.60',
    'zeqiraj2026': '10.1016/j.jhydrol.2026.136559',
    'eftimi2023': '10.3390/hydrology10100193',
    'kumanova2014': '10.1007/s10040-014-1097-1',
    'cenameri2016': '10.12681/bgsg.11772',
    'goldstein2007': '10.1002/9780470065662',
    'evensen1994': '10.1029/94JC00572',
}


def main():
    out = {}
    for k, d in DOIS.items():
        req = urllib.request.Request('https://api.crossref.org/works/' + urllib.request.quote(d, safe='/()<>:;.-_'),
                                     headers={'User-Agent': 'doc-builder/1.0'})
        m, err = None, ''
        for _ in range(4):
            try:
                m = json.load(urllib.request.urlopen(req, timeout=40))['message']
                break
            except Exception as e:  # noqa: BLE001
                err = str(e)
                time.sleep(2.0)
        if m is None:
            print('NOT FOUND', k, d, err)
            continue
        au = [dict(given=a.get('given', ''), family=a.get('family', a.get('name', ''))) for a in m.get('author', [])] or \
             [dict(given=a.get('given', ''), family=a.get('family', a.get('name', ''))) for a in m.get('editor', [])]
        y = (m.get('published-print') or m.get('published-online') or m.get('issued'))['date-parts'][0][0]
        out[k] = dict(doi=d, title=(m.get('title') or [''])[0], authors=au, year=y,
                      journal=(m.get('container-title') or [''])[0], volume=m.get('volume'), issue=m.get('issue'),
                      page=m.get('page') or m.get('article-number'), publisher=m.get('publisher'), type=m.get('type'))
        print(k, y, '|', '; '.join(a['family'] for a in au[:3]), '|', out[k]['title'][:80], '|', out[k]['journal'][:32],
              out[k]['volume'], out[k]['issue'], out[k]['page'])
    os.makedirs(os.path.join(HERE, 'res'), exist_ok=True)
    json.dump(out, open(os.path.join(HERE, 'res', 'refs_prgo.json'), 'w'), indent=1, ensure_ascii=False)
    print(len(out), 'of', len(DOIS), 'records written')


if __name__ == '__main__':
    main()
