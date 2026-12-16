"""Crossref records of the references of the RELIC-GO article -> res/refs_relic.json (bibliographic data only).

usage: python3 fetch_refs_relic.py
Works without a Crossref record (two books, two conference contributions, one journal article, two dissertations)
are entered by hand in relic_common.py (OTHER)."""
import json
import os
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
DOIS = {
    # coastal salinity, relic and modern seawater
    'werner2013': '10.1016/j.advwatres.2012.03.004', 'custodio2010': '10.1007/s10040-009-0496-1',
    'post2013': '10.1038/nature12858', 'kooi2000': '10.1029/2000WR900243', 'postkooi2003': '10.1007/s10040-003-0271-7',
    'delsman2014': '10.5194/hess-18-3891-2014', 'vanengelen2019': '10.5194/hess-23-5175-2019',
    'meyer2019': '10.1029/2018WR023624', 'larsen2017': '10.1038/ngeo2938', 'han2020': '10.1029/2020WR027879',
    'zheng2026': '10.1126/sciadv.ady2322', 'luwerner2013': '10.1016/j.advwatres.2013.05.005',
    'milnes2006': '10.1016/j.advwatres.2005.09.004',
    # field methods
    'davis1998': '10.1111/j.1745-6584.1998.tb01099.x', 'alcala2008': '10.1016/j.jhydrol.2008.06.028',
    'appelo1994': '10.1029/94WR01048', 'valocchi1981': '10.1029/WR017i005p01517', 'russak2010': '10.1021/es1003439',
    'yechieli2001': '10.1017/S0033822200041448', 'sivan2005': '10.1016/j.gca.2004.07.023',
    'post2013ages': '10.1016/j.advwatres.2013.03.011', 'yechieli2019': '10.1016/j.epsl.2018.11.028',
    'desaulniers1986': '10.1016/0016-7037(86)90137-7', 'eggenkamp1994': '10.1016/0009-2541(94)90022-1',
    'groen2000': '10.1016/S0022-1694(00)00235-3', 'beekman2011': '10.1016/j.apgeochem.2010.11.026',
    'eggenkamp2009': '10.1016/j.gca.2009.03.036', 'kaufmann1984': '10.1038/309338a0',
    'godon2004': '10.1016/j.chemgeo.2003.11.019', 'labolle2008': '10.1029/2006WR005264',
    'jones1999': '10.1007/978-94-017-2969-7_3', 'vengosh2014': '10.1016/B978-0-08-095975-7.00909-8',
    'mazurek2011': '10.1016/j.apgeochem.2011.03.124', 'hendry1999': '10.1029/1999WR900046',
    'kuang2015': '10.1002/hyp.10483',
    # transport theory, ages, compartments, back diffusion, partial identification
    'neupauer1999': '10.1029/1999WR900190', 'goode1996': '10.1029/95WR03401', 'varni1998': '10.1029/98WR02536',
    'cornaton2006': '10.1016/j.advwatres.2005.10.009',
    'holzer2000': '10.1175/1520-0469(2000)057<3539:TTATAD>2.0.CO;2',
    'haine2002': '10.1175/1520-0485(2002)032<1932:AGTTWM>2.0.CO;2',
    'eriksson1971': '10.1146/annurev.es.02.110171.000435', 'bolin1973': '10.1111/j.2153-3490.1973.tb01594.x',
    'jacquez1993': '10.1137/1035003', 'prather1994': '10.1029/94GL00840', 'chapman2005': '10.1029/2005WR004224',
    'yang2015': '10.1021/es5045634', 'sudicky1981': '10.1029/WR017i004p01060',
    'bethke2002': '10.1130/0091-7613(2002)030<0107:POGA>2.0.CO;2', 'manski2003': '10.1007/b97478',
    'horowitz1995': '10.2307/2951627', 'tamer2010': '10.1146/annurev.economics.050708.143401',
    'carrera2004': '10.1029/2003WR002263', 'christophersen1992': '10.1029/91WR02518',
    'marchuk1995': '10.1007/978-94-017-0621-6', 'voss1987': '10.1029/WR023i010p01851',
    # mathematics
    'berman1994': '10.1137/1.9781611971262', 'varga2000': '10.1007/978-3-642-05156-2',
    'birkhoff1957': '10.1090/S0002-9947-1957-0087058-6', 'hopf1963': '10.1512/iumj.1963.12.12046',
    'bushell1973': '10.1007/BF00247467', 'seneta2006': '10.1007/0-387-32792-4',
    'lemmens2012': '10.1017/CBO9781139026079', 'kohlberg1982': '10.1287/moor.7.2.198',
    'dantzig1957': '10.1287/opre.5.2.266', 'neyman1933': '10.1098/rsta.1933.0009',
    'protter1984': '10.1007/978-1-4612-5282-5', 'reddy1994': '10.1137/S0036139993246982',
    'eymard2000': '10.1016/S1570-8659(00)07005-8',
    # exchange isotherms and chromatography; monotone maps; families of matrices; decisions
    'gaines1953': '10.1063/1.1698996', 'appelo1987': '10.1016/0022-1694(87)90058-8',
    'beekman1991': '10.1016/0169-7722(91)90036-Z', 'pope1978': '10.2118/6771-PA',
    'charbeneau1988': '10.1029/WR024i001p00057', 'andersen2005': '10.1016/j.gca.2005.03.017',
    'rheinboldt1970': '10.1016/0022-247X(70)90298-2', 'ortega2000': '10.1137/1.9780898719468',
    'brouwer1911': '10.1007/BF01456931', 'rota1960': '10.1016/S1385-7258(60)50046-1',
    'jungers2009': '10.1007/978-3-540-95980-9', 'blondel2009': '10.1137/080723764',
    'nesterov2013': '10.1137/110850967', 'gaubert2004': '10.1090/S0002-9947-04-03470-1',
    'collatz1942': '10.1007/BF01180013', 'wielandt1950': '10.1007/BF02230720',
    'ciarlet1970': '10.1007/BF01844166', 'karp1972': '10.1007/978-1-4684-2001-2_9',
    'chvatal1979': '10.1287/moor.4.3.233', 'kooi2001': '10.1016/S0022-1694(01)00354-7',
    'legal2013': '10.1016/j.proeps.2013.03.158',
    # the site and the parameters
    'cenameri2016': '10.12681/bgsg.11772', 'cenameri2018': '10.17265/2162-5263/2018.09.001',
    'raco2022': '10.12911/22998993/151073', 'kumanova2014': '10.1007/s10040-014-1097-1',
    'zeqiraj2026': '10.1016/j.jhydrol.2026.136559', 'parkhurst2013': '10.3133/tm6A43',
    'morris1967': '10.3133/wsp1839D', 'barone1990': '10.1139/t90-021', 'eftimi2023': '10.3390/hydrology10100193',
    # hydrochemistry of salinisation and freshening, palaeowaters, seawater, offshore outlets
    'appelo2005': '10.1201/9781439833544', 'gimenez2010': '10.1111/j.1745-6584.2009.00649.x',
    'vengosh1999': '10.1029/1999WR900024', 'edmunds2001': '10.1144/GSL.SP.2001.189.01.02',
    'millero2008': '10.1016/j.dsr.2007.10.001', 'bakker2006': '10.1016/j.advwatres.2005.05.009',
    'phillips1987': '10.1016/0016-7037(87)90079-2', 'vanduijn1992': '10.1007/bf00617116',
    'martin1993': '10.1016/0016-7037(93)90489-J',
    # field-scale dispersion, permeability of clays
    'gelhar1992': '10.1029/92WR00607', 'neuzil1994': '10.1029/93WR02930',
    # exposure time and residence time, diffusion into a layer from a conduit
    'ginn1999': '10.1029/1999WR900013', 'delhez2004': '10.1016/j.ecss.2004.07.013',
    'monsen2002': '10.4319/lo.2002.47.5.1545', 'tang1981': '10.1029/WR017i003p00555',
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
        print(k, y, '|', '; '.join(a['family'] for a in au[:3]), '|', out[k]['title'][:70], '|', out[k]['journal'][:32],
              out[k]['volume'], out[k]['issue'], out[k]['page'])
    os.makedirs(os.path.join(HERE, 'res'), exist_ok=True)
    json.dump(out, open(os.path.join(HERE, 'res', 'refs_relic.json'), 'w'), indent=1, ensure_ascii=False)
    print(len(out), 'of', len(DOIS), 'records written')


if __name__ == '__main__':
    main()
