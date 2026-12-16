"""Teksti i rishikimit «Ge & Qian (2017) dhe 25 punimet 2020–2026» (shqip). blocks(R) kthen listën e blloqeve; çdo numër i
eksperimentit vjen nga res/poc.json (R). Konventat: $matematikë brenda rreshtit$, **i trashë**, [tekst](url) lidhje,
[[key]] numri i barazimit, {{key}} numri i figurës ose i tabelës."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from cards_neq import CARDS, THEMES, INST_ORDER  # noqa: E402


def sq(v, k=2):
    return ('%.*f' % (k, v)).replace('.', ',')


def pc(v):
    return '%d' % round(100 * v)


REFS = [
    ('G', 'Ge, H. & Qian, H. (2017). Mathematical formalism of nonequilibrium thermodynamics for nonlinear chemical reaction '
          'systems with general rate law. Journal of Statistical Physics 166, 190–209 (në internet 2016).',
     'https://doi.org/10.1007/s10955-016-1678-6'),
    ('S1', 'Barato, A. C. & Seifert, U. (2015). Thermodynamic uncertainty relation for biomolecular processes. Physical Review '
           'Letters 114, 158101.', 'https://doi.org/10.1103/physrevlett.114.158101'),
    ('S2', 'Gingrich, T. R., Horowitz, J. M., Perunov, N. & England, J. L. (2016). Dissipation bounds all steady-state current '
           'fluctuations. Physical Review Letters 116, 120601.', 'https://doi.org/10.1103/physrevlett.116.120601'),
    ('S3', 'Horowitz, J. M. & Gingrich, T. R. (2020). Thermodynamic uncertainty relations constrain non-equilibrium '
           'fluctuations. Nature Physics 16, 15–20.', 'https://doi.org/10.1038/s41567-019-0702-6'),
    ('S4', 'Di Terlizzi, I. & Baiesi, M. (2019). Kinetic uncertainty relation. Journal of Physics A: Mathematical and '
           'Theoretical 52, 02LT03.', 'https://doi.org/10.1088/1751-8121/aaee34'),
    ('S5', 'Hasegawa, Y. & Van Vu, T. (2019). Uncertainty relations in stochastic processes: an information inequality '
           'approach. Physical Review E 99, 062126.', 'https://doi.org/10.1103/physreve.99.062126'),
    ('S6', 'Dechant, A. (2019). Multidimensional thermodynamic uncertainty relations. Journal of Physics A: Mathematical and '
           'Theoretical 52, 035001.', 'https://doi.org/10.1088/1751-8121/aaf3ff'),
    ('S7', 'Vo, V. T., Van Vu, T. & Hasegawa, Y. (2022). Unified thermodynamic–kinetic uncertainty relation. Journal of '
           'Physics A: Mathematical and Theoretical 55, 405004.', 'https://doi.org/10.1088/1751-8121/ac9099'),
    ('S8', 'Kamijima, T., Ito, S., Dechant, A. & Sagawa, T. (2023). Thermodynamic uncertainty relations for steady-state '
           'thermodynamics. Physical Review E 107, L052101.', 'https://doi.org/10.1103/physreve.107.l052101'),
    ('S9', 'Alexanderian, A. (2021). Optimal experimental design for infinite-dimensional Bayesian inverse problems governed '
           'by PDEs: a review. Inverse Problems 37, 043001.', 'https://doi.org/10.1088/1361-6420/abe10c'),
    ('S10', 'Chowdhary, A., Attia, A. & Alexanderian, A. (2026). Robust optimal experimental design of infinite-dimensional '
            'Bayesian nonlinear inverse problems. SIAM Journal on Scientific Computing 48, B262–B288.',
     'https://doi.org/10.1137/24m1693921'),
    ('D1', 'Zeqiraj, D. Certified optimal experimental design (dorëshkrim; dizajni i certifikuar me kufij të sipërm '
           'algjebrikë, i përdorur në leksionin e Gjanicës).', None),
    ('D2', 'Kodi dhe rezultatet e këtij rishikimi: experiments/neq_go/ (neq_poc.py, neq_figs.py, cards_neq.py, text_neq.py, '
           'build_neq_doc.py; rezultatet në res/poc.json).', None),
]


def blocks(R):
    B = []
    A = B.append
    T = {r['F']: r for r in R['tcoed']}
    g = R['gillespie']
    fx = R['schlogl_fixed']
    ldp = R['ldp_check']
    t2 = T[2.0]

    A(('title', 'Nga Ge & Qian te kufiri i njohurisë'))
    A(('subtitle', '25 punimet më të mira 2020–2026 të Harvard, Oxford, ETH Zürich, MIT dhe Caltech mbi aparatin matematik, '
                   'kimik dhe fizik të termodinamikës jashtë ekuilibrit të reaksioneve kimike, dhe risia ÇMIMI-GO'))
    A(('byline', 'Përgatitur për Prof. Asoc. Dr. Dulian Zeqiraj · Universiteti Politeknik i Tiranës, FGJM, Departamenti i '
                 'Burimeve Energjetike · 3 dhjetor 2026'))

    # ------------------------------------------------------------------ 1
    A(('h', '1. Përgjigja shkurt'))
    A(('bbox', [
        '**Punimi bazë.** Ge & Qian (J. Stat. Phys. 166, 2017) ndërtojnë termodinamikën jashtë ekuilibrit për çdo rrjet '
        'reaksionesh me ligje shpejtësie të përgjithshme. Mjetet janë tre: procesi Markov me kërcime, kufiri Kurtz i '
        'vëllimit të madh dhe parimi i devijimeve të mëdha. Rezultati kryesor është zbërthimi $e_p=f_d+Q_{hk}$: prodhimi i '
        'entropisë ndahet në shpërndarje të energjisë së lirë $\\varphi^{ss}$ dhe në nxehtësi mirëmbajtëse.',
        '**25 punimet.** U zgjodhën nga OpenAlex me filtrin e institucioneve (Harvard 6, ETH Zürich 6, Oxford 5, MIT 5, '
        'Caltech 3; tri punime kanë bashkautorë në dy prej tyre). Të gjithë DOI-të u kontrolluan te Crossref. Punimet '
        'ndahen në pesë drejtime: grafet dhe gjendjet e qëndrueshme, ekuacioni master, devijimet e mëdha, prodhimi i '
        'entropisë me kufijtë e tij, dhe termodinamika makroskopike.',
        '**Risia: ÇMIMI-GO, çmimi termodinamik i informacionit.** Asnjë sensor që mat flukse në një sistem kimik të hapur '
        'nuk mund të mësojë për shpejtësinë e proceseve më shumë se $T\\cdot\\min(Q_{hk}/2,\\ \\mathcal{A})$, ku $Q_{hk}$ është '
        'nxehtësia mirëmbajtëse e Ge–Qian dhe $\\mathcal{A}$ është aktiviteti. Ky kufi shërben si certifikatë për dizajnin e '
        'sensorëve dhe jep kohën minimale të monitorimit.',
        '**Prova numerike.** Zbërthimi i Ge–Qian u verifikua te modeli Schlögl: $f_d\\ge 0$, $Q_{hk}\\ge 0$, dhe gabimi i '
        'parimit të devijimeve të mëdha zbret si $1/V$, nga %s në %s. Te një rrjet redoks me dy cikle, dizajni optimal i '
        'sensorëve arrin %s%% të certifikatës pranë ekuilibrit dhe %s%% larg tij. Simulimi Gillespie me %d trajektore e '
        'konfirmon teorinë brenda %s%%.' % (sq(ldp[0]['max_abs_err'], 3), sq(ldp[-1]['max_abs_err'], 3), pc(T[0.25]['eff']),
                                            pc(T[8.0]['eff']), g['M'], sq(100 * abs(g['snr_mc_best'] / g['snr_th_best'] - 1), 1)),
        '**Pse ka peshë.** Risia lidh tri fusha që deri tani punonin veças: termodinamikën stokastike (TUR/KUR), dizajnin '
        'optimal bayesian të eksperimenteve (Alexanderian; Certified OED) dhe monitorimin mjedisor. Kërkimi ynë në OpenAlex '
        '(dhjetor 2026) nuk gjeti asnjë punim që përdor këta kufij për vendosjen e sensorëve ose për kohën e ndalimit të '
        'monitorimit.']))

    # ------------------------------------------------------------------ 2
    A(('h', '2. Punimi bazë: çfarë bëjnë Ge & Qian dhe me çfarë aparati'))
    A(('p', 'Sistemi ka $N$ specie dhe $M$ reaksione të kthyeshme $\\ell$. Reaksioni $\\ell$ ka vektor stekiometrik '
            '$\\nu_\\ell$ dhe shpejtësi $R_{+\\ell}(x)$, $R_{-\\ell}(x)$ me formë të përgjithshme, jo vetëm sipas masës '
            'vepruese. Në nivelin makroskopik përqendrimet ndjekin ekuacionin'))
    A(('eq', 'ode', '\\frac{dx}{dt}=\\sum_{\\ell=1}^{M}\\nu_\\ell\\,\\big(R_{+\\ell}(x)-R_{-\\ell}(x)\\big).'))
    A(('p', '**Aparati matematik.** Në nivelin mezoskopik numri i molekulave $n$ në vëllimin $V$ është proces Markov me '
            'kërcime. Probabiliteti i tij $p_V(n,t)$ ndjek ekuacionin master kimik (CME). Kurtz-i vërteton ligjin e numrave '
            'të mëdhenj $n/V\\to x(t)$ kur $V\\to\\infty$. Ge–Qian shtojnë parimin e devijimeve të mëdha të Freidlin–Wentzell-it. '
            'Shpërndarja stacionare sillet si $\\pi_V(n)\\asymp e^{-V\\varphi^{ss}(n/V)}$, dhe funksioni i shkallës '
            '$\\varphi^{ss}$ zgjidh ekuacionin Hamilton–Jacobi'))
    A(('eq', 'hj', ['H\\big(x,\\nabla\\varphi^{ss}(x)\\big)=0,\\qquad H(x,\\theta)=\\sum_{\\ell}\\Big[R_{+\\ell}(x)\\big(e^{\\nu_\\ell\\cdot\\theta}-1\\big)'
                    '+R_{-\\ell}(x)\\big(e^{-\\nu_\\ell\\cdot\\theta}-1\\big)\\Big].']))
    A(('p', '**Aparati kimik.** Ekuilibri kimik i Gibbs-it rindërtohet nga kushti kinetik i Lewis-it për ekuilibrin e plotë '
            '(balanca e detajuar, Wegscheider–Lewis): $R_{+\\ell}=R_{-\\ell}$ për çdo $\\ell$ në ekuilibër. Kur ky kusht nuk '
            'vlen, si në sistemet e hapura të ushqyera nga burime të jashtme (kemostate), sistemi ka gjendje të qëndrueshme '
            'jashtë ekuilibrit (NESS). Atëherë $\\varphi^{ss}$ luan rolin e energjisë së lirë makroskopike.'))
    A(('p', '**Aparati fizik.** Prodhimi mezoskopik i entropisë ndahet në dy pjesë jonegative,'))
    A(('eq', 'split', 'e_p=f_d+Q_{hk},\\qquad f_d\\ge 0,\\quad Q_{hk}\\ge 0,'))
    A(('p', 'ku $f_d$ është shpërndarja e energjisë së lirë (relaksimi drejt gjendjes së qëndrueshme) dhe $Q_{hk}$ është '
            'nxehtësia mirëmbajtëse: puna që forca e jashtme bën për ta mbajtur sistemin jashtë ekuilibrit. $Q_{hk}=0$ '
            'vetëm kur vlen balanca e detajuar. Në kufirin makroskopik,'))
    A(('eq', 'macro', ['\\sigma(x)=\\sum_\\ell\\big(R_{+\\ell}-R_{-\\ell}\\big)\\ln\\frac{R_{+\\ell}}{R_{-\\ell}},\\qquad '
                       'f_d=-\\frac{d\\varphi^{ss}}{dt},\\qquad q_{hk}=\\sigma-f_d,',
                       '\\frac{d\\varphi^{ss}}{dt}=q_{hk}-\\sigma\\le 0.']))
    A(('p', 'Pra $\\varphi^{ss}$ është funksion Lyapunov: zvogëlohet gjatë çdo trajektoreje dhe ndalon në gjendjen e '
            'qëndrueshme, ku $f_d=0$ dhe $\\sigma=q_{hk}$. Së fundi, Ge–Qian japin një vërtetim rigoroz të teoremës së '
            'fluktuacion–disipimit të Keizer-it. Pranë pikës fikse të qëndrueshme $q$, kovarianca $\\Sigma=\\Xi^{-1}$ me '
            '$\\Xi=\\nabla^2\\varphi^{ss}(q)$ zgjidh ekuacionin Lyapunov'))
    A(('eq', 'fdt', 'B\\,\\Sigma+\\Sigma\\,B^{\\top}+A=0,\\qquad A=\\sum_\\ell\\big(R_{+\\ell}+R_{-\\ell}\\big)\\nu_\\ell\\nu_\\ell^{\\top},'
                    '\\quad B=\\frac{\\partial F}{\\partial x}(q).'))
    A(('p', 'Këto shtatë elemente (CME, Kurtz, devijimet e mëdha me Hamilton–Jacobi, balanca e detajuar, zbërthimi '
            '[[split]], ligji makroskopik [[macro]] dhe teorema [[fdt]]) janë boshti me të cilin u matën 25 punimet.'))

    # ------------------------------------------------------------------ 3
    A(('h', '3. Si u zgjodhën punimet'))
    A(('b', '**Burimi.** OpenAlex, i filtruar sipas identifikuesve ROR të pesë institucioneve (Harvard 03vek6s52, Oxford '
            '052gg0110, Caltech 05dxps055, ETH Zürich 05a28rw58, MIT 042nb2s44) dhe viteve 2020–2026. Kërkimi u bë me '
            'fjalë të titullit (ekuacioni master kimik, devijime të mëdha, prodhimi i entropisë, gjendje e qëndrueshme '
            'jashtë ekuilibrit, balanca e detajuar, teorema e fluktuacion–disipimit, termodinamika e rrjeteve kimike) dhe '
            'me emra autorësh nga grupet kryesore.'))
    A(('b', '**Kriteret.** (i) Punimi përdor të paktën një nga shtatë elementet e Seksionit 2. (ii) Botohet në revistë me '
            'recension. (iii) Ka ndikim (citime sipas OpenAlex, dhjetor 2026) ose është shumë i ri dhe drejtpërdrejt i '
            'lidhur. (iv) Mbulimi i pesë institucioneve dhe i pesë drejtimeve është i balancuar.'))
    A(('b', '**Verifikimi.** Çdo DOI u kontrollua te Crossref (titulli, autorët, revista, viti). Afiliacioni u mor nga '
            'OpenAlex dhe, ku ishte, nga Crossref; çdo kartelë thotë cili autor mban afiliacionin. Përmbajtja mbështetet '
            'te abstrakti. Teksti i plotë nuk u hap, sepse arXiv dhe faqet e botuesve janë të bllokuara nga ky mjedis. Tri '
            'kartela (O5, H5, E4) nuk patën as abstrakt dhe e thonë qartë.'))
    A(('b', '**Kufiri i fjalës «më të mirët».** Zgjedhja është gjykim shkencor mbi lidhjen me Ge–Qian, jo renditje '
            'objektive. Afiliacionet ndryshojnë dhe OpenAlex ndonjëherë gabon; para çdo kontakti kontrolloni pozicionin '
            'aktual të personit.'))

    # ------------------------------------------------------------------ 4
    A(('h', '4. Tabela përmbledhëse'))
    rows = []
    for t in THEMES:
        rows.append(['**' + THEMES[t] + '**', '', '', '', ''])
        for c in [c for c in CARDS if c['theme'] == t]:
            rows.append([c['id'], c['inst'], c['short'], c['venue'], '[doi](%s)' % c['url']])
    A(('table', ['Nr.', 'Institucioni', 'Punimi (përmbledhje në shqip)', 'Revista', 'Lidhja'], rows, [1.1, 2.2, 6.2, 5.9, 1.6], 8.5, False))
    A(('cap', 'Tabela {{tab_list}}. Njëzet e pesë punimet sipas drejtimit. Titujt origjinalë në anglisht dhe lidhjet janë '
              'te kartelat e Seksionit 5.'))

    # ------------------------------------------------------------------ 5
    A(('h', '5. Pesë drejtime dhe 25 kartelat'))
    A(('p', 'Çdo kartelë ka të njëjtën strukturë: titullin origjinal, autorët, revistën dhe lidhjen DOI; afiliacionin dhe '
            'nivelin e verifikimit; aparatin **matematik**, **kimik** dhe **fizik**; **lidhjen** me Ge–Qian; dhe **çfarë '
            'marrim ne** për modelimin gjeomjedisor dhe për risinë e Seksionit 7.'))
    intro = {
        'T1': 'Grafi i reaksioneve përcakton gjendjen e qëndrueshme. Teorema Matrix-Tree e jep atë si funksion racional të '
              'shpejtësive, dhe ciklet që thyejnë balancën e detajuar janë burimi i $Q_{hk}$. Ky drejtim jep formë të '
              'qartë për atë që te Ge–Qian mbetet e fshehur te $\\varphi^{ss}$.',
        'T2': 'Ekuacioni master është objekti mezoskopik i Ge–Qian. Punimet e këtij drejtimi e zgjidhin saktë '
              '(Doi–Peliti, funksione gjeneruese), e reduktojnë pa humbje (lumping), e mësojnë me rrjete neurale (DeepCME) '
              'dhe e lidhin me zhurmën e matjes.',
        'T3': 'Parimi i devijimeve të mëdha dhe funksionet Lyapunov përcaktojnë sjelljen afatgjatë. Ky drejtim çon nga '
              'sistemet e përziera mirë të Ge–Qian te PDE-të (Fehrman–Gess), që është kalimi i nevojshëm për lumin.',
        'T4': 'Si matet dhe si kufizohet prodhimi i entropisë nga të dhëna të pjesshme: kohët e pritjes, teorema topologjike '
              'dhe ajo e kohës së kalimit të parë, relacioni i pasigurisë së orës, topologjia e rrjetit. Ky drejtim jep '
              'drejtpërdrejt elementet e certifikatës së ÇMIMI-GO.',
        'T5': 'Si dalin ligjet konstitutive makroskopike dhe përgjigja ndaj perturbimeve nga fluktuacionet (GENERIC, '
              'koarsifikimi, teorema e përgjithësuar e fluktuacion–disipimit me modele gjeneruese), dhe nga ku merren '
              'konstantet termodinamike reale.'}
    for t in THEMES:
        A(('h2', '5.%s %s' % (t[1], THEMES[t])))
        A(('p', intro[t]))
        for c in [c for c in CARDS if c['theme'] == t]:
            A(('card', c))

    # ------------------------------------------------------------------ 6
    A(('h', '6. Harta e lidhjeve me Ge–Qian'))
    comp = ['CME / Kurtz', 'Devijimet e mëdha, $\\varphi^{ss}$', '$e_p=f_d+Q_{hk}$', 'Balanca e detajuar', 'FDT / përgjigja', 'Për ÇMIMI-GO']
    M = {'H1': [1, 0, 1, 1, 0, 1], 'H2': [1, 1, 1, 1, 0, 0], 'H3': [1, 0, 1, 1, 0, 1], 'C1': [0, 0, 1, 0, 1, 0], 'O5': [0, 0, 0, 1, 0, 1],
         'H5': [1, 1, 0, 0, 0, 0], 'C2': [1, 0, 0, 0, 0, 0], 'C3': [1, 0, 0, 0, 0, 1], 'O4': [1, 0, 0, 0, 0, 1], 'E3': [1, 0, 0, 0, 0, 1],
         'O1': [0, 1, 0, 0, 0, 0], 'H6': [0, 1, 0, 0, 0, 1], 'E4': [1, 1, 0, 0, 0, 0], 'H4': [0, 1, 0, 0, 0, 0],
         'M2': [0, 0, 1, 1, 0, 1], 'M3': [0, 0, 1, 1, 0, 1], 'O2': [0, 0, 1, 0, 0, 0], 'E5': [1, 0, 0, 0, 0, 1], 'M4': [0, 0, 1, 1, 0, 1],
         'O3': [0, 0, 1, 1, 0, 0], 'M1': [0, 0, 1, 0, 1, 1], 'E1': [0, 1, 0, 0, 1, 0], 'E2': [0, 1, 0, 0, 1, 0], 'M5': [0, 1, 0, 0, 1, 1],
         'E6': [0, 0, 0, 1, 0, 1]}
    rows = [[c['id'] + ' ' + c['inst']] + ['●' if v else '' for v in M[c['id']]] for c in CARDS]
    A(('table', ['Punimi'] + comp, rows, [3.2, 2.2, 2.6, 2.3, 2.2, 2.2, 2.3], 8.5, False))
    A(('cap', 'Tabela {{tab_map}}. Cili element i Ge–Qian zgjerohet nga secili punim. Kolona e fundit shënon punimet që '
              'hyjnë drejtpërdrejt te risia e Seksionit 7.'))
    A(('p', 'Dy vrima dalin nga tabela. E para: asnjë punim nuk e përdor zbërthimin $e_p=f_d+Q_{hk}$ për të vendosur se '
            'çfarë dhe sa duhet matur. Prodhimi i entropisë vlerësohet nga të dhënat (M2, M3) dhe kufizon fluktuacionet '
            '(E5, M1), por nuk përdoret si buxhet i dizajnit. E dyta: kalimi nga rrjeti i përzier mirë te sistemi hapësinor '
            '(lumi) ka bazë rigoroze vetëm në nivelin e PDE-ve (O1), jo ende në nivelin e dizajnit të matjeve. Risia e '
            'mëposhtme mbush vrimën e parë dhe hap rrugën për të dytën.'))

    # ------------------------------------------------------------------ 7
    A(('h', '7. Risia: ÇMIMI-GO, çmimi termodinamik i informacionit'))
    A(('h2', '7.1 Ideja në një fjali'))
    A(('box', '**Informacioni kushton entropi.** Në një sistem kimik të hapur në gjendje të qëndrueshme, informacioni Fisher '
              'që çdo kombinim sensorësh fluksi mund të japë për shpejtësinë e proceseve gjatë kohës $T$ nuk e kalon '
              '$T\\cdot\\min(Q_{hk}/2,\\ \\mathcal{A})$. Ky kufi termodinamik (i) certifikon sa larg optimumit është një '
              'dizajn sensorësh pa i provuar të gjithë, dhe (ii) jep kohën minimale të monitorimit që asnjë dizajn nuk e '
              'shkurton dot.'))
    A(('h2', '7.2 Formulimi'))
    A(('p', '**Modeli.** Një rrjet reaksionesh (ose kalimesh midis gjendjeve kimike) është proces Markov me kërcime në '
            'gjendje të qëndrueshme. Të gjitha shpejtësitë shumëzohen me një faktor aktiviteti $\\lambda$ që nuk dihet. '
            'Në mjedis ky faktor përfaqëson efektin e temperaturës ose aktivitetin mikrobik të biodegradimit. **Sensori** '
            'është një kombinim linear i numrave neto të kalimeve në skajet e rrjetit, $J_T=c\\cdot N(T)$, p.sh. fluksi i '
            'oksigjenit të konsumuar ose i Fe(II) të çliruar. **Dizajni** është zgjedhja e vektorit $c$ (cilat flukse dhe '
            'me çfarë peshe) dhe e kohës $T$.'))
    A(('prop', 'Propozimi 1 (certifikata termodinamike).',
            'Le të jenë $j$ rrymat mesatare në gjendje të qëndrueshme, $D$ matrica e difuzionit të tyre, $\\sigma$ prodhimi '
            'i entropisë (në gjendje të qëndrueshme $\\sigma=Q_{hk}$, sipas Ge–Qian) dhe $\\mathcal{A}$ numri mesatar i '
            'kërcimeve për njësi kohe. Për çdo dizajn $c$, informacioni Fisher për $\\ln\\lambda$ që jep $J_T$ plotëson'))
    A(('eq', 'cert', '\\lim_{T\\to\\infty}\\frac{\\mathcal{I}_c(\\ln\\lambda)}{T}=\\frac{(c\\cdot j)^2}{c^{\\top}Dc}'
                     '\\;\\le\\;\\min\\Big(\\frac{Q_{hk}}{2},\\ \\mathcal{A}\\Big).'))
    A(('proof', '(a) Shkalla kohore: nën $\\lambda$, ligji i $N(T)$ është ai i $N(\\lambda T)$ nën $\\lambda=1$. Prandaj '
                '$\\partial_{\\ln\\lambda}\\langle J_T\\rangle=\\langle J_T\\rangle=T\\,c\\cdot j$, ndërsa varianca rritet si '
                '$T\\,c^{\\top}Dc$. Informacioni i kufirit gausian është raporti në anën e majtë; termi nga varësia e variancës '
                'nga $\\lambda$ jep vetëm $O(1)$. (b) Pjesa $Q_{hk}/2$: relacioni termodinamik i pasigurisë (TUR) për rrymat në '
                'gjendje të qëndrueshme, $c^{\\top}Dc/(c\\cdot j)^2\\ge 2/\\sigma$ (Barato–Seifert 2015; Gingrich et al. 2016), '
                'me $\\sigma=Q_{hk}$ sepse $f_d=0$ në gjendjen e qëndrueshme. (c) Pjesa $\\mathcal{A}$: log-gjasa e gjithë '
                'trajektores është $K\\ln\\lambda-\\lambda\\int_0^T\\gamma(X_t)\\,dt+\\mathrm{konst.}$, ku $K$ është numri i kërcimeve; '
                'informacioni i saj për $\\ln\\lambda$ është $\\mathbb{E}K=\\mathcal{A}T$. Çdo statistikë e trajektores, pra '
                'edhe $J_T$, ka informacion më të vogël ose të barabartë (pabarazia e përpunimit të të dhënave).'))
    A(('p', '**Rrjedhimi 1 (koha minimale e monitorimit).** Për gabim standard $\\varepsilon$ te $\\ln\\lambda$, me $N$ njësi '
            'të pavarura (molekula, mikrosite ose qeliza),'))
    A(('eq', 'stop', 'T\\;\\ge\\;T_{\\min}=\\frac{1}{N\\,\\varepsilon^{2}\\,\\min\\big(Q_{hk}/2,\\ \\mathcal{A}\\big)}'
                     '\\qquad\\text{për çdo dizajn sensorësh.}'))
    A(('p', '**Rrjedhimi 2 (hendeku i certifikuar).** Dizajni më i mirë me sensorët e lejuar $S$ është '
            '$c^{*}=D_S^{-1}j_S$, me informacion $j_S^{\\top}D_S^{-1}j_S$. Hendeku'))
    A(('eq', 'gap', '\\Gamma(S)=1-\\frac{j_S^{\\top}D_S^{-1}j_S}{\\min\\big(Q_{hk}/2,\\ \\mathcal{A}\\big)}'))
    A(('p', 'tregon sa informacion mbetet ende për t\'u marrë, pa provuar asnjë dizajn tjetër. Kjo është e njëjta logjikë '
            'si te Certified OED (D1): një kufi i sipërm që e certifikon zgjidhjen. Ndryshimi është se kufiri nuk vjen nga '
            'algjebra lineare (Hadamard, Weyl, ndërthurja), por nga ligji i dytë i termodinamikës. Prech et al. (E5) '
            'japin një term kinetik më të ngushtë se $\\mathcal{A}$, të lidhur me kohën mesatare të mbetjes '
            '$\\bar\\tau_{\\mathrm{mb}}$. Në eksperiment e testojmë si $\\min(Q_{hk}/2,\\ 1/\\bar\\tau_{\\mathrm{mb}})$.'))
    A(('h2', '7.3 Algoritmi'))
    for k, s_ in enumerate([
            'Ndërto rrjetin kimik të sistemit (specie, reaksione, stekiometri) dhe kontrollo mirëpozimin dhe '
            'identifikueshmërinë (E4, O5, H4).',
            'Merr afinitetet e cikleve nga të dhëna termodinamike me pasiguri (E6) dhe llogarit gjendjen e qëndrueshme '
            '(Matrix-Tree, H1–H2; CME ose DeepCME, E3, për rrjete të mëdha).',
            'Llogarit $j$, $D$ (nga gjeneratori i anuar, Hessiani i funksionit gjenerues të kumulantëve), $Q_{hk}$, '
            '$\\mathcal{A}$ dhe $\\bar\\tau_{\\mathrm{mb}}$.',
            'Për çdo grup sensorësh të mundshëm $S$ llogarit $j_S^{\\top}D_S^{-1}j_S$ dhe hendekun $\\Gamma(S)$ [[gap]]. '
            'Zgjidh grupin me koston më të ulët që e çon hendekun nën pragun e dëshiruar.',
            'Cakto kohën e monitorimit me [[stop]] dhe kombinoje me kriterin e ndalimit optimal (SPRT) të leksionit: '
            'ndalo kur gabimi arrin $\\varepsilon$, por kurrë para $T_{\\min}$.',
            'Në terren, vlerëso $\\sigma$ nga vetë seritë e sensorëve (M2, M3) dhe rifresko certifikatën: rreth i mbyllur.']):
        A(('b', '**Hapi %d.** %s' % (k + 1, s_)))

    A(('h2', '7.4 Prova numerike'))
    A(('p', '**(A) Verifikimi i Ge–Qian te modeli Schlögl.** Modeli Schlögl ($A+2X\\rightleftarrows 3X$, '
            '$B\\rightleftarrows X$) është rrjeti jolinear më i thjeshtë me kemostate. Me $k_1a=3$, $k_2=1$, $k_3b=1{,}2$ '
            'dhe $k_4=3$, pika fikse është $x^{*}=%s$. Llogaritëm $\\sigma$, $f_d$ dhe $q_{hk}$ përgjatë dy trajektoreve, '
            'me $\\varphi^{ss\\prime}(x)=\\ln\\big(W_-(x)/W_+(x)\\big)$, ku $W_\\pm$ janë shpejtësitë totale të lindjes dhe '
            'vdekjes. Rezultati: $f_d\\ge 0$ dhe $q_{hk}\\ge %s$ kudo, $\\varphi^{ss}$ zvogëlohet monotonisht, dhe në pikën '
            'fikse $f_d\\to 0$ ndërsa $q_{hk}=\\sigma=%s$ mbetet pozitiv. Kjo është nxehtësia që kemostatet $A$ dhe $B$ '
            'paguajnë për ta mbajtur gjendjen. Parimi i devijimeve të mëdha u kontrollua drejtpërdrejt: '
            '$-\\tfrac{1}{V}\\ln\\pi_V(n)$ i afrohet $\\varphi^{ss}(n/V)$ me gabim maksimal %s, %s, %s dhe %s për '
            '$V=25,\\,100,\\,400,\\,1600$, pra si $1/V$ (Figura {{fig_gq}}).'
            % (sq(fx['xs'], 3), sq(min(r['qhk'] for r in R['schlogl_traj']), 3), sq(fx['qhk']),
               sq(ldp[0]['max_abs_err'], 3), sq(ldp[1]['max_abs_err'], 4), sq(ldp[2]['max_abs_err'], 4), sq(ldp[3]['max_abs_err'], 4))))
    A(('img', 'geqian', 17.0))
    A(('cap', 'Figura {{fig_gq}}. Zbërthimi i Ge–Qian te modeli Schlögl. (a, b) Prodhimi i entropisë $\\sigma$, shpërndarja e '
              'energjisë së lirë $f_d$ dhe nxehtësia mirëmbajtëse $q_{hk}$ gjatë relaksimit nga dy gjendje fillestare. (c) '
              'Gabimi i parimit të devijimeve të mëdha zbret si $1/V$.'))
    A(('p', '**(B) ÇMIMI-GO te një rrjet redoks me dy cikle.** Rrjeti ka katër gjendje dhe pesë skaje (Figura {{fig_net}}). '
            'Cikli I kalon nëpër skajin $e_0$, që merr forcën $F$, dhe cikli II nëpër $e_1$, që merr $0{,}6F$. Interpretimi '
            'si cikël i hekurit (oksidim nga O₂, depozitim, reduktim nga karboni organik i naftës) është vetëm '
            'ilustrues: shpejtësitë janë pa dimension. Për çdo $F$ llogaritëm saktë $j$, $D$, $\\sigma$, $\\mathcal{A}$ dhe '
            '$\\bar\\tau_{\\mathrm{mb}}$ nga gjeneratori i anuar, pastaj informacionin e çdo sensori të vetëm dhe të '
            'kombinimit optimal.'))
    A(('img', 'network', 11.0))
    A(('cap', 'Figura {{fig_net}}. Rrjeti me katër gjendje dhe dy cikle të pavarura. Çdo skaj është një sensor i mundshëm '
              'fluksi.'))
    rows = []
    for F in (0.25, 1.0, 2.0, 4.0, 8.0):
        r = T[F]
        rows.append([sq(F, 2).rstrip('0').rstrip(','), sq(r['sigma'] / 2, 3), sq(r['activity'], 2), sq(r['inv_tres'], 2),
                     sq(r['best'], 3), sq(max(r['single']), 3), sq(r['single'][4], 4), pc(r['eff']) + ' %', pc(r['eff_cur']) + ' %'])
    A(('table', ['$F$', '$\\sigma/2$', '$\\mathcal{A}$', '$1/\\bar\\tau_{\\mathrm{mb}}$', 'kombinimi optimal',
                 'sensori i vetëm më i mirë', 'sensori $e_4$', 'optimal / $\\min(\\sigma/2,\\mathcal{A})$',
                 'optimal / $\\min(\\sigma/2,1/\\bar\\tau_{\\mathrm{mb}})$'], rows, [1.1, 1.6, 1.5, 1.6, 2.0, 2.1, 1.8, 2.6, 2.7], 8.5))
    A(('cap', 'Tabela {{tab_poc}}. Informacioni Fisher për $\\ln\\lambda$ për njësi kohe dhe për molekulë, i llogaritur saktë.'))
    A(('img', 'tcoed', 17.0))
    A(('cap', 'Figura {{fig_tc}}. (a) Informacioni i sensorëve dhe kufijtë termodinamikë sipas forcës shtytëse. Rombet janë '
              'simulimet Gillespie. (b) Përqindja e certifikatës që arrin dizajni.'))
    A(('p', 'Përfundimet nga Tabela {{tab_poc}} dhe Figura {{fig_tc}} janë katër:'))
    A(('b', '**Pranë ekuilibrit kufiri është i ngushtë.** Me $F=0{,}25$ kombinimi optimal arrin %s%% të certifikatës. Kufiri '
            'bindës është $Q_{hk}/2$: informacioni kufizohet nga shpërndarja e energjisë, jo nga numri i ngjarjeve. Një '
            'lumë afër ekuilibrit kimik «tregon» pak për shpejtësitë e veta, sido që të vendosen sensorët.' % pc(T[0.25]['eff'])))
    A(('b', '**Larg ekuilibrit kufizon kinetika.** Me $F=8$ kufiri termodinamik $\\sigma/2=%s$ e kalon aktivitetin '
            '$\\mathcal{A}=%s$, dhe certifikata kalon te pjesa kinetike. Me termin e Prech et al. hendeku zvogëlohet: '
            'dizajni arrin %s%% të $\\min(\\sigma/2,1/\\bar\\tau_{\\mathrm{mb}})$, kundrejt %s%% të $\\min(\\sigma/2,\\mathcal{A})$. '
            'Asnjë dizajn nuk e kalon $1/\\bar\\tau_{\\mathrm{mb}}$ në asnjë rast.'
            % (sq(T[8.0]['sigma'] / 2), sq(T[8.0]['activity']), pc(T[8.0]['eff_cur']), pc(T[8.0]['eff']))))
    A(('b', '**Sensorët në seri janë të tepërt, kordha është e dobët.** Skajet $e_1$ dhe $e_2$ (dhe $e_0$, $e_3$) mbartin '
            'të njëjtën rrymë dhe japin të njëjtin informacion; matrica $D$ e zbulon këtë menjëherë. Sensori te kordha $e_4$ '
            'jep %s, pra rreth %s herë më pak se më i miri, me $F=2$. Kombinimi i dy sensorëve të cikleve të ndryshme jep '
            '%s, kundrejt %s të sensorit më të mirë të vetëm.'
            % (sq(t2['single'][4], 4), '%d' % round(max(t2['single']) / t2['single'][4]), sq(t2['best'], 3), sq(max(t2['single']), 3))))
    A(('b', '**Koha e monitorimit.** Me $F=2$, dizajni optimal kërkon %s%% më shumë kohë se minimumi absolut [[stop]], '
            'ndërsa sensori më i mirë i vetëm kërkon %s%% më shumë. Simulimi Gillespie ($T=%d$, %d trajektore) jep %s '
            'kundrejt %s teorike për kombinimin optimal dhe %s kundrejt %s për sensorin $e_2$.'
            % ('%d' % round(100 * (1 / t2['eff'] - 1)), '%d' % round(100 * (t2['bound'] / max(t2['single']) - 1)), g['T'], g['M'],
               sq(g['snr_mc_best'], 3), sq(g['snr_th_best'], 3), sq(g['snr_mc_edge'], 3), sq(g['snr_th_edge'], 3))))

    A(('h2', '7.5 Çfarë është e re dhe çfarë jo'))
    A(('p', 'Mosbarazimet që përdorim nuk janë të reja më vete: TUR-i (Barato–Seifert 2015; Gingrich et al. 2016; Horowitz–'
            'Gingrich 2020), KUR-i (Di Terlizzi–Baiesi 2019), lidhja e tyre me pabarazinë Cramér–Rao (Hasegawa–Van Vu '
            '2019; Dechant 2019), forma e bashkuar (Vo–Van Vu–Hasegawa 2022) dhe TUR-i me prodhimin e entropisë '
            'mirëmbajtëse (Kamijima et al. 2023) janë të njohura. Të reja janë katër gjëra.'))
    A(('b', '**Kthimi i kufirit në certifikatë dizajni.** TUR-i përdoret zakonisht për të vlerësuar $\\sigma$ nga rrymat. '
            'Këtu kahu është i kundërt: $\\sigma$ (ose $Q_{hk}$) jepet nga modeli dhe kufizon informacionin e çdo dizajni '
            'sensorësh. Kjo jep hendekun e certifikuar [[gap]] dhe kohën minimale [[stop]].'))
    A(('b', '**$Q_{hk}$ i Ge–Qian si buxhet informacioni për sistemet e hapura gjeokimike.** Në gjendje të qëndrueshme '
            '$\\sigma=Q_{hk}$. Prandaj forca e jashtme (reajrimi, ngarkesa e ndotjes) që e mban lumin jashtë ekuilibrit është '
            'njëkohësisht ajo që e bën atë të «lexueshëm» nga sensorët.'))
    A(('b', '**Vërtetim i drejtpërdrejtë i pjesës kinetike për parametrin $\\lambda$.** Pjesa $\\mathcal{A}$ del nga '
            'informacioni i gjithë trajektores dhe nga pabarazia e përpunimit të të dhënave, pa nevojë për KUR-in.'))
    A(('b', '**Bashkimi me certifikatat algjebrike.** Certifikata përfundimtare është minimumi i kufirit algjebrik të '
            'Certified OED (D1) dhe i kufirit termodinamik [[cert]]. I pari varet nga gjeometria e matjeve, i dyti nga fizika '
            'e procesit; secili mund të jetë ai që kufizon.'))
    A(('p', 'Kërkimet në OpenAlex (dhjetor 2026) për TUR ose KUR bashkë me dizajnin e eksperimenteve, vendosjen e sensorëve '
            'ose monitorimin mjedisor nuk kthyen asnjë punim përkatës. Kjo nuk e provon që ideja nuk ekziston diku tjetër, '
            'por është gjithë dëshmia që kemi. Para botimit duhet bërë një kërkim edhe në Web of Science dhe arXiv.'))

    A(('h2', '7.6 Pse ka peshë shkencore në nivel botëror'))
    A(('b', '**Një ligj i ri për dizajnin e eksperimenteve.** Deri sot dizajni optimal kufizohej nga statistika (Cramér–Rao) '
            'dhe nga gjeometria (Alexanderian, S9; ROED, S10). ÇMIMI-GO shton kufizimin e tretë, atë fizik: '
            'informacioni ka një çmim në entropi.'))
    A(('b', '**Një urë midis fushave me revista të mëdha.** Termodinamika stokastike (PRL, PRX, Nature Physics), problemet e '
            'anasjella dhe dizajni (SIAM/ASA JUQ, Inverse Problems) dhe hidrologjia (Water Resources Research). Punimet M1, '
            'M2, M3 (MIT) dhe E5 (ETH) janë partnerët natyrorë.'))
    A(('b', '**Përgjigje e testueshme.** Parashikimi «pranë ekuilibrit kufiri është i ngushtë, larg tij jo» mund të '
            'provohet në laborator me kolona sedimenti dhe dhoma bentike, ku shpejtësia e konsumit të O₂ dhe afinitetet '
            'redoks maten drejtpërdrejt.'))

    A(('h2', '7.7 Lidhja me Gjanicën dhe me punën tonë'))
    A(('p', 'Në leksionin e Gjanicës, rrjeti kimik (11 specie, 14 procese) mbahet jashtë ekuilibrit nga reajrimi (kemostati '
            'i O₂) dhe nga ngarkesa e vazhdueshme e naftës (kemostati i karbonit organik). Në gjuhën e Ge–Qian, kjo është '
            'nxehtësia mirëmbajtëse $Q_{hk}$. ÇMIMI-GO jep tri gjëra konkrete: (i) një kufi për sa mund të mësohet nga '
            'sensorët e flukseve (konsumi i O₂, prodhimi i CO₂ ose i karbonit inorganik të tretur, fluksi i Fe(II) në '
            'dhoma bentike) për aktivitetin e biodegradimit; (ii) kohën minimale të monitorimit, që plotëson kriterin '
            'e ndalimit optimal të leksionit; (iii) një hipotezë për vendosjen e sensorëve: aty ku dendësia e $q_{hk}$ është '
            'më e madhe, pra pranë shkarkimeve dhe në zonat me forcë redoks të fortë, që duhet testuar.'))
    A(('p', '**Shkalla.** Kufiri lidhet me zhurmën e brendshme molekulare. Në vëllime makroskopike $N$ është shumë i madh, '
            'kufiri bëhet shumë i gjerë dhe zhurma e matjes dominon. Kufiri ka kuptim të drejtpërdrejtë në mikrosite '
            '(biofilma, pore sedimenti, qeliza mikrobike) dhe në vëllime të vogla matjeje. Për lumin si i tërë, zgjerimi i '
            'natyrshëm është TUR-i për difuzione (procese Langevin), ku $\\sigma$ është shkalla e mosprapësimit të vetë '
            'modelit stokastik të kalibruar. Kjo është pyetje kërkimore e hapur, jo rezultat.'))

    A(('h2', '7.8 Kufijtë dhe hapat e ardhshëm'))
    A(('b', '**Një parametër.** Propozimi 1 vlen për shkallën kohore globale $\\lambda$. Për parametra të veçantë '
            '(barriera, energji) duhen kufijtë e përgjigjes (M1) dhe TUR-i shumëdimensional (S6). Ky është objektivi 1.'))
    A(('b', '**Gjendje e qëndrueshme.** Gjatë relaksimit $e_p=f_d+Q_{hk}$ dhe $f_d>0$. TUR-i për proceset jo-stacionare do '
            'të lidhte informacionin për kushtet fillestare me $f_d$, një ide që ende nuk e kemi vërtetuar. Ky është '
            'objektivi 2.'))
    A(('b', '**Hapësira.** Kalimi te reaksion–difuzion–advekcioni kërkon devijimet e mëdha të fushave (O1) dhe një '
            'certifikatë për sensorë të vendosur në hapësirë. Ky është objektivi 3, me synim botimi në Water Resources Research '
            'ose SIAM/ASA JUQ pas objektivave 1–2, të cilët synojnë PRE ose PRX.'))
    A(('b', '**Termi i kohës së mbetjes.** Forma $\\bar\\tau_{\\mathrm{mb}}=\\sum_i\\pi_i/\\gamma_i$ është leximi ynë i '
            'abstraktit të E5. Numrat e Tabelës {{tab_poc}} janë në përputhje me të, por formula duhet kontrolluar te '
            'teksti i plotë.'))
    A(('refs',))
    return B, CARDS


def all_refs():
    out = [dict(key=k, text=t, url=u) for k, t, u in REFS]
    return out
