"""Kartelat e 25 punimeve (2020–2026; Harvard, Oxford, ETH Zürich, MIT, Caltech) për rishikimin e punimit Ge & Qian (2017).
Të dhënat bibliografike: regjistri Crossref i çdo DOI-je; afiliacionet: regjistri OpenAlex i DOI-së (dhjetor 2026);
përmbajtja: abstrakti (Crossref ose OpenAlex). Për tri punime (O5, H5, E4) abstrakti nuk ishte i arritshëm nga ky mjedis:
kartelat e tyre e thonë dhe mbështeten te titulli dhe te linja e njohur e autorëve.  res/selected_papers.json mban regjistrat."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
REC = {r['doi']: r for r in json.load(open(os.path.join(HERE, 'res', 'selected_papers.json'), encoding='utf-8'))}

THEMES = {'T1': 'Grafet dhe gjendjet e qëndrueshme jashtë ekuilibrit',
          'T2': 'Ekuacioni master kimik: zgjidhje, reduktim, mësim',
          'T3': 'Devijimet e mëdha dhe sjellja afatgjatë e rrjeteve',
          'T4': 'Prodhimi i entropisë dhe kufijtë termodinamikë',
          'T5': 'Termodinamika makroskopike, përgjigja dhe koarsifikimi'}
ABS = 'abstrakti u lexua (Crossref/OpenAlex); teksti i plotë nuk u hap nga ky mjedis.'
NOABS = ('abstrakti nuk ishte i arritshëm (arXiv dhe faqet e botuesit janë të bllokuara nga ky mjedis); përshkrimi '
         'mbështetet te titulli dhe te linja e njohur e punës së autorëve dhe duhet kontrolluar te teksti.')

C = [
 # ---------------- T1 ----------------
 dict(id='H1', doi='10.1098/rsfs.2022.0013', inst='Harvard', theme='T1', short='Kuadri linear: grafi jep algjebrën dhe termodinamikën',
      ev='OpenAlex dhe Crossref: të tre autorët në Department of Systems Biology, Harvard Medical School.',
      mat='grafe të drejtuara me etiketa; Laplaciani i grafit si operator i dinamikës lineare; teoremat Matrix-Tree, që japin gjendjet e qëndrueshme si funksione racionale algjebrike të etiketave.',
      kim='kulmet janë specie ose gjendje molekulare, skajet janë reaksione; etiketat (shpejtësitë) mbartin ndërveprimet jolineare me mjedisin ose janë konstante kur mjedisi përbëhet nga rezervuarë termodinamikë.',
      fiz='me rezervuarë konstantë grafi është gjeneratori i një procesi Markov; në ekuilibër termodinamik gjendja e qëndrueshme merr formën e ekuilibrit, larg tij ajo varet globalisht nga të gjitha shpejtësitë.',
      lidhja='Është rasti linear i ekuacionit master kimik të Ge–Qian. Për këtë rast $\\varphi^{ss}$ njihet saktë dhe $Q_{hk}>0$ vetëm kur ciklet e grafit thyejnë balancën e detajuar: ky është kushti Wegscheider–Lewis i Ge–Qian, i shkruar si kusht mbi ciklet.',
      merr='Rrjeti me katër gjendje i Seksionit 7 është një graf i tillë: Matrix-Tree jep $\\pi$ analitikisht, prandaj certifikata termodinamike llogaritet pa simulim.'),
 dict(id='H2', doi='10.1103/physreve.106.064128', inst='Harvard', theme='T1', short='Gjendjet e qëndrueshme si mesatare e entropisë së shtigjeve',
      ev='OpenAlex: U. Çetiner dhe J. Gunawardena në Harvard University.',
      mat='teorema Matrix-Tree; një shpërndarje probabiliteti mbi pemët shtrirëse (shpërndarja «arboreale»); shtigjet minimale në graf.',
      kim='me shpejtësi të tipit Arrhenius, shpërndarja arboreale bëhet e ngjashme me Boltzmann-in, ku energjia e një peme është shuma e energjive të barrierave të skajeve të saj.',
      fiz='probabilitetet e gjendjes së qëndrueshme janë proporcionale me mesataren e $e^{-S(P)}$, ku $S(P)$ është entropia e prodhuar përgjatë shtegut minimal $P$; zbatim te diskriminimi i përgjithësuar i Hopfield-it (korrigjimi kinetik).',
      lidhja='Jep një formë termodinamike të qartë për gjendjen e qëndrueshme jashtë ekuilibrit, ndërsa te Ge–Qian kjo formë mbetet e fshehur te zgjidhja $\\varphi^{ss}$ e ekuacionit Hamilton–Jacobi.',
      merr='$\\varphi^{ss}$ i cikleve të vogla redoks mund të llogaritet nga pemët: prior termodinamik për inversionin dhe për dizajnin.'),
 dict(id='H3', doi='10.1146/annurev-biophys-121219-081542', inst='Harvard', theme='T1', short='Rregullimi i gjeneve brenda dhe jashtë ekuilibrit',
      ev='Crossref: F. J. Wong në MIT (Institute for Medical Engineering & Science), J. Gunawardena në Harvard Medical School.',
      mat='kuadri linear (graf → proces Markov) dhe teorema Matrix-Tree, që përfshin shumë modele të mëparshme të fushës.',
      kim='lidhja e faktorëve të transkriptimit në shumë vende të largëta; mekanizma që shpenzojnë energji (mungojnë te bakteret).',
      fiz='pyetja nëse shpenzimi i energjisë larg ekuilibrit u jep eukariotëve përpunim më të mirë të informacionit gjenetik; kufizimet e rregullimit nën supozimin e ekuilibrit.',
      lidhja='Pyetja «çfarë fiton sistemi duke shpenzuar energji» është roli fizik i nxehtësisë mirëmbajtëse $Q_{hk}$ te Ge–Qian.',
      merr='Është analogjia e drejtpërdrejtë e risisë sonë: informacioni që japin sensorët e flukseve kufizohet nga $Q_{hk}/2$. Informacioni kushton shpërndarje energjie.'),
 dict(id='C1', doi='10.1103/physrevlett.133.147101', inst='Caltech', theme='T1', short='Një gjendje e qëndrueshme jo-ekuilibër e zgjidhshme',
      ev='Crossref dhe OpenAlex: A. Kapustin në California Institute of Technology.',
      mat='model i zgjidhshëm analitikisht: grimcë klasike në potencial të rastit me çiftim disipativ me mjedisin; zgjerim kur çrregullimi dhe disipimi janë të dobëta.',
      kim='transport ngarkese (analog i transportit reaktiv).',
      fiz='përgjigja disipative jolineare varet fort nga çiftimi me mjedisin dhe ky çiftim cakton kufirin e vlefshmërisë së përgjigjes lineare (kundërshtimi i Van Kampen-it vërtetohet). Parimi i prodhimit minimal të entropisë nuk e përcakton gjendjen përtej rendit linear, ndërsa maksimizimi i entropisë dështon që në rendin linear.',
      lidhja='Mbështet qasjen e Ge–Qian: gjendja e qëndrueshme përcaktohet nga kinetika ($\\varphi^{ss}$ nga Hamilton–Jacobi), jo nga parime variacionale të entropisë.',
      merr='Paralajmërim metodologjik: në risinë tonë $\\sigma$ përdoret vetëm si kufi, kurrë si parim për të zgjedhur gjendjen.'),
 dict(id='O5', doi='10.1007/s00285-020-01477-y', inst='Oxford', theme='T1', short='Bashkimi dhe zbërthimi i rrjeteve të reaksioneve',
      ev='OpenAlex: H. A. Harrington në University of Oxford (Mathematical Institute); bashkautorët E. Gross, N. Meshkat, A. Shiu.', noabs=True,
      mat='algjebër kompjuterike (ideale të gjendjes së qëndrueshme, eliminim, algjebër diferenciale) dhe teori e rrjeteve kimike.',
      kim='si ruhen ose humbasin vetitë e një rrjeti kur dy rrjete bashkohen (ndërveprim mes rrugëve) ose kur një rrjet zbërthehet (frenim, heqje): identifikueshmëria e parametrave, invariantet e gjendjes së qëndrueshme, shumësia e gjendjeve të qëndrueshme.',
      fiz='—',
      lidhja='Ge–Qian trajtojnë një rrjet të vetëm. Kur bashkohen nënrrjete (p.sh. cikli i hekurit dhe degradimi i naftës), kushti Wegscheider–Lewis dhe $\\varphi^{ss}$ duhen rishqyrtuar, sepse janë veti globale.',
      merr='Identifikueshmëria është parakusht i dizajnit optimal: para se të vendosim sensorë, duhet të dimë cilët parametra të rrjetit të bashkuar janë të identifikueshëm.'),
 # ---------------- T2 ----------------
 dict(id='H5', doi='10.1007/s00285-021-01670-7', inst='Harvard', theme='T2', short='Zgjidhja e ekuacionit master me integrale shtigjesh Doi–Peliti',
      ev='OpenAlex: J. J. Vastola në Harvard University (afiliacioni sipas OpenAlex; Crossref nuk e jep).', noabs=True,
      mat='formalizmi Doi–Peliti (operatorë krijimi dhe asgjësimi, integrale shtigjesh, funksione gjeneruese) për të nxjerrë zgjidhjen e saktë të ekuacionit master.',
      kim='sisteme reaksionesh monomolekulare (shndërrime të rendit të parë, hyrje dhe dalje), dhe zgjerime përtej tyre.',
      fiz='—',
      lidhja='Zgjidhje e saktë e CME-së: kontroll analitik i $\\varphi^{ss}$. Për rrjetet monomolekulare $\\varphi^{ss}$ është entropia relative ndaj $x^{ss}$. Në kufirin e vëllimit të madh, Hamiltoniani i integralit të shtigjeve përputhet me $H(x,\\theta)$ të Ge–Qian (njohuri e përgjithshme, jo pohim i abstraktit).',
      merr='Test analitik për kodet tona (Gillespie, CME e prerë, gjeneratori i anuar).'),
 dict(id='C2', doi='10.1016/j.bpj.2022.02.004', inst='Caltech', theme='T2', short='Transkriptim me shpërthime dhe splicing me ekuacionin master',
      ev='OpenAlex: G. Gorin dhe L. Pachter në California Institute of Technology.',
      mat='zgjidhje të ekuacionit master për promotorë me shpërthime (bursty), të lidhur me grafe aciklike të drejtuara të splicing-ut; shpërndarje të përbashkëta në kohë për një numër arbitrar speciesh.',
      kim='transkriptimi dhe splicing-u si kaskadë reaksionesh të rendit të parë.',
      fiz='zhurmë e brendshme dhe dukuri kalimtare; kufizime sasiore mbi kompleksitetin minimal që riprodhon bashkë-shprehjen; validim me të dhëna sekuencimi me lexime të gjata.',
      lidhja='Hyrjet me shpërthime janë forca të jashtme që e mbajnë sistemin larg ekuilibrit ($Q_{hk}>0$).',
      merr='Shkarkimet episodike të naftës mund të modelohen si hyrje me shpërthime: shpërndarje të plota, jo vetëm mesatare.'),
 dict(id='C3', doi='10.1016/j.cels.2023.08.004', inst='Caltech', theme='T2', short='Biologjia stokastike e qelizës nga të dhënat gjenomike',
      ev='OpenAlex: G. Gorin dhe L. Pachter në Caltech, J. J. Vastola në Harvard University.',
      mat='funksione gjeneruese që bashkojnë stokasticitetin biologjik të molekulave të vetme me variacionin teknik të matjes.',
      kim='modele të transkriptimit të ARN-së; hapat e kapsulimit dhe të ndërtimit të bibliotekës në sekuencimin me mikrofluidikë.',
      fiz='ndarja e zhurmës së brendshme (ekuacioni master) nga zhurma e matjes.',
      lidhja='Kjo ndarje u nevojitet certifikatave: kufiri termodinamik flet për zhurmën e brendshme dhe duhet krahasuar me zhurmën e sensorit.',
      merr='Model i matjes si «kanal» mbi ekuacionin master. Në monitorimin e lumit, kampionimi, ruajtja dhe analiza laboratorike janë një kanal i tillë.'),
 dict(id='O4', doi='10.1093/bioinformatics/btab081', inst='Oxford', theme='T2', short='Reduktim i saktë dhe maksimal me grupim speciesh',
      ev='Crossref: L. Cardelli në Department of Computer Science, University of Oxford; bashkautorë nga IMT Lucca, Aalborg dhe Sant’Anna.',
      mat='metodë e saktë grupimi (lumping) e bazuar te një relacion ekuivalence mbi speciet; reduktimi maksimal.',
      kim='kinetikë e masës vepruese.',
      fiz='dinamika e çdo makro-specieje është stokastikisht ekuivalente me shumën e specieve origjinale të klasës së saj, për çdo gjendje fillestare.',
      lidhja='Statistikat e makro-specieve ruhen saktë, por prodhimi i entropisë së modelit të reduktuar është zakonisht më i vogël se ai i plotë, sepse koarsifikimi e ul. Certifikata e llogaritur mbi modelin e reduktuar duhet përdorur me kujdes.',
      merr='Reduktimi i rrjetit të Gjanicës (11 specie, 14 procese) para dizajnit të sensorëve.'),
 dict(id='E3', doi='10.1371/journal.pcbi.1009623', inst='ETH Zürich', theme='T2', short='DeepCME: mësim i thellë për statistikat e ekuacionit master',
      ev='OpenAlex: A. Gupta, C. Schwab dhe M. Khammash në ETH Zürich.',
      mat='rrjete neurale të thella për statistikat e zgjidhjes së ekuacionit master (ekuacioni përpara i Kolmogorovit), pa prerje të hapësirës së gjendjeve; sipas njohurisë sonë për tekstin, edhe ndjeshmëritë ndaj parametrave.',
      kim='rrjete biomolekulare me specie me pak kopje.',
      fiz='fluktuacione të brendshme stokastike.',
      lidhja='Mbulon rastin kur hapësira e gjendjeve është aq e madhe sa $\\varphi^{ss}$ dhe $\\pi_V$ nuk llogariten dot drejtpërdrejt.',
      merr='Ndjeshmëritë $\\partial\\langle J\\rangle/\\partial\\theta$ janë vetë hyrja e informacionit Fisher. DeepCME mund të jetë motori i certifikatës në rrjete të mëdha.'),
 # ---------------- T3 ----------------
 dict(id='O1', doi='10.1007/s00222-023-01207-3', inst='Oxford', theme='T3', short='Devijime të mëdha jo-ekuilibër dhe PDE parabolike-hiperbolike',
      ev='OpenAlex: B. Fehrman në University of Oxford; B. Gess (Bielefeld / Max Planck).',
      mat='ekuacioni «skelet»: PDE parabolike-hiperbolike e degjeneruar me drift të parregullt; zgjidhje të renormalizuara dhe forma kinetike; ekuivalenca me zgjidhjet e dobëta (zgjerim jolinear i DiPerna–Lions dhe Ambrosio); mirëpozim në hapësira energjie-kritike.',
      kim='—',
      fiz='devijimet e mëdha të sistemeve konservative të grimcave (zero-range) rreth kufirit hidrodinamik.',
      lidhja='Ge–Qian vërtetojnë parimin e devijimeve të mëdha për sisteme të përziera mirë (ekuacione diferenciale të zakonshme). Fehrman–Gess japin bazën rigoroze për analogun hapësinor, ku luhaten fushat e transportit dhe të difuzionit.',
      merr='Ky është hapi për të kaluar nga rrjeti kimik në lumë (reaksion–difuzion–advekcion): $\\varphi^{ss}$ si funksional i fushës jep probabilitetin e tejkalimeve të rralla përgjatë lumit.'),
 dict(id='H6', doi='10.1103/physrevlett.125.048102', inst='Harvard', theme='T3', short='Devijime të mëdha që lidhin linjat me rritjen e popullatës',
      ev='OpenAlex: E. Levien dhe A. Amir në Harvard University; T. GrandPre në UC Berkeley.',
      mat='parimi i devijimeve të mëdha; shkalla e rritjes së popullatës shprehet si mesatare mbi linja të izoluara.',
      kim='popullata mikrobike në rritje eksponenciale; ndryshueshmëri e kohëve të gjenerimit.',
      fiz='për shkak të strukturës së devijimeve të mëdha, numri i linjave që duhen për një vlerësim të saktë rritet eksponencialisht me kohëzgjatjen e linjave.',
      lidhja='E njëjta strukturë si $\\varphi^{ss}$: kur një madhësi makroskopike vlerësohet nga trajektore individuale, funksioni i shkallës kushtëzon koston statistikore.',
      merr='Mësim për kampionimin: kur madhësia e synuar varet nga ngjarje të rralla, numri i mostrave rritet eksponencialisht. Kjo vlen për biodegradimin mikrobik të naftës.'),
 dict(id='E4', doi='10.1016/j.spa.2020.07.012', inst='ETH Zürich', theme='T3', short='Struktura e niveleve në rrjetet fort endotaktike',
      ev='OpenAlex: D. Cappelletti në ETH Zürich; bashkautorë D. F. Anderson, J. Kim, T. D. Nguyen.', noabs=True,
      mat='struktura e «niveleve» (tiers): renditje asimptotike e monomeve të shpejtësive përgjatë trajektoreve që shkojnë drejt kufirit ose drejt pafundësisë, si mjet për funksione Lyapunov.',
      kim='rrjete fort endotaktike me kinetikë të masës vepruese.',
      fiz='sjellje afatgjatë e modeleve deterministe dhe stokastike (p.sh. persistencë, rikthim pozitiv).',
      lidhja='Ekzistenca dhe unikësia e shpërndarjes stacionare $\\pi_V$ është parakusht për $\\varphi^{ss}$ të Ge–Qian, të cilët e supozojnë.',
      merr='Kontroll i mirëpozimit të modelit kimik të lumit para se të flitet për gjendje të qëndrueshme dhe certifikata.'),
 dict(id='H4', doi='10.1371/journal.pcbi.1007681', inst='Harvard', theme='T3', short='Analizë e rrjeteve biokimike me funksione Lyapunov',
      ev='OpenAlex: E. D. Sontag në Northeastern University dhe Harvard University; M. A. Al-Radhawi dhe D. Angeli.',
      mat='kuadër kompjuterik për funksione Lyapunov të rrjeteve; sipas linjës së njohur të autorëve, funksione lineare sipas pjesëve në koordinatat e shpejtësive të reaksioneve, të ndërtuara nga grafi.',
      kim='rrjete ku forma e jolinearitetit dhe konstantet kinetike nuk dihen ose ndryshojnë me mjedisin.',
      fiz='qëndrueshmëri strukturore, e pavarur nga vlerat e parametrave.',
      lidhja='Te Ge–Qian $\\varphi^{ss}$ është funksion Lyapunov: $d\\varphi^{ss}/dt=-f_d\\le 0$. Por për ta llogaritur duhen të gjitha $R_{\\pm\\ell}$. Ky punim jep funksione Lyapunov edhe kur kinetika nuk dihet.',
      merr='Qëndrueshmëri e garantuar e modelit kimik pavarësisht parametrave të pasigurt: bazë për dizajnin e qëndrueshëm (ROED).'),
 # ---------------- T4 ----------------
 dict(id='M2', doi='10.1103/physrevlett.127.198101', inst='MIT', theme='T4', short='Prodhimi i entropisë nga shpërndarjet e kohëve të pritjes',
      ev='OpenAlex: D. J. Skinner dhe J. Dunkel në Massachusetts Institute of Technology.',
      mat='procese Markov të fshehura; statistika e kohëve të pritjes; një kufi universal që përdor vetëm këto statistika.',
      kim='shndërrimi i potencialit kimik të ATP-së në punë.',
      fiz='kufi i poshtëm i prodhimit të entropisë dhe i konsumit të energjisë së lirë nga të dhëna të pjesshme; vlen edhe kur dinamika e vëzhguar nuk e shkel dukshëm balancën e detajuar.',
      lidhja='Vlerëson $\\sigma$ ($e_p$ te Ge–Qian) nga të dhëna të pjesshme: pikërisht hyrja e certifikatës sonë $\\sigma/2$.',
      merr='$\\sigma$ mund të vlerësohet nga seritë kohore të sensorëve, p.sh. nga episodet e oksigjenit të tretur.'),
 dict(id='M3', doi='10.1073/pnas.2024300118', inst='MIT', theme='T4', short='Kufij më të mirë të prodhimit të entropisë në sistemet e gjalla',
      ev='Crossref: D. J. Skinner dhe J. Dunkel në Department of Mathematics, MIT.',
      mat='formulim si problem optimizimi; vlerësues optimal (provueshëm) i kufirit të poshtëm të $\\sigma$ nga statistika të matshme të kalimeve.',
      kim='procese qelizore me shpenzim energjie.',
      fiz='zbulon prodhim entropie jo zero edhe kur metodat e tjera nuk e kapin.',
      lidhja='Jep kufi të poshtëm të $\\sigma$, prandaj edhe kufi të poshtëm të certifikatës sonë.',
      merr='Rreth i mbyllur: me të njëjtët sensorë vlerësojmë $\\sigma$ (Skinner–Dunkel) dhe certifikojmë informacionin (ÇMIMI-GO).'),
 dict(id='O2', doi='10.1038/s41467-022-30644-6', inst='Oxford', theme='T4', short='Një teoremë topologjike e fluktuacionit',
      ev='OpenAlex: R. Golestanian në University of Oxford dhe Max Planck Institute for Dynamics and Self-Organization; B. Mahault, E. Tang.',
      mat='teorema e Stokes-it; numri i mbështjelljes rreth bërthamës së çdo vorbulle si invariant topologjik.',
      kim='—',
      fiz='teoremë fluktuacioni që varet vetëm nga numri i mbështjelljes; prodhimi i entropisë kuantizohet dhe kontrollohet nga një invariant topologjik; vlen edhe për shpërndarje jo-gausiane.',
      lidhja='$Q_{hk}\\neq 0$ lidhet me ciklet. Këtu ciklet janë gjeometrike: trajektore të mbyllura rreth vorbullave.',
      merr='Në lumë, pikat e naftës dhe sedimentet që qarkullojnë në zona të vdekura dhe meandra kryejnë cikle. Prodhimi i entropisë lidhet me mbështjelljet: ide për sensorë lundrues (Lagranzhianë).'),
 dict(id='E5', doi='10.1103/rpls-mp8z', inst='ETH Zürich', theme='T4', short='Vlerësimi optimal i kohës dhe relacioni i pasigurisë së orës',
      ev='OpenAlex dhe Crossref: R. Silva në ETH Zürich; bashkautorë nga Basel, Rochester, TU Wien, Zürich dhe Dublin/King’s College.',
      mat='vlerësim optimal i kohës për procese kërcimi Markov; kufi i ngushtë asimptotik i saktësisë së çdo vlerësimi të kohës.',
      kim='ora nanometrike biologjike.',
      fiz='kufiri kontrollohet nga koha mesatare e mbetjes (pritja deri te kërcimi i parë i vëzhguar); si rrjedhim, kufi universal për raportin sinjal/zhurmë të çdo rryme dhe vëzhgimi numërues në gjendje të qëndrueshme.',
      lidhja='Të vlerësosh kohën është e njëjta gjë si të vlerësosh shkallën kohore $\\lambda$, parametrin e risisë sonë. Kufiri i tyre është term kinetik më i ngushtë se aktiviteti $\\mathcal{A}$.',
      merr='Hyn drejtpërdrejt te certifikata: $\\min(\\sigma/2,\\,1/\\bar\\tau_{\\mathrm{mb}})$. Në eksperimentin tonë $1/\\bar\\tau_{\\mathrm{mb}}<\\mathcal{A}$ në çdo rast dhe asnjë dizajn nuk e kalon. Formula $\\bar\\tau_{\\mathrm{mb}}=\\sum_i\\pi_i/\\gamma_i$ është leximi ynë i abstraktit dhe duhet kontrolluar te teksti.'),
 dict(id='M4', doi='10.1021/acs.jpclett.6c02760', inst='MIT', theme='T4', short='Teorema e fluktuacionit për kohën e kalimit të parë',
      ev='Crossref: D. E. Piephoff dhe J. Cao në Massachusetts Institute of Technology.',
      mat='teknikë e analizës së shtigjeve; teoremë fluktuacioni për kohën e kalimit të parë; korrigjim i saktë i integruar dhe forma e përgjithshme me një lak.',
      kim='makina biomolekulare me bashkëpunim kinetik (enzima, motorë proteinikë).',
      fiz='pa rrymë të fshehur, teorema vlen për procesin e vëzhguar; shkelja e saj është shenjë e thyerjes së fshehur të balancës së detajuar; kufi termodinamik për raportin e degëzimit kinetik.',
      lidhja='Shkelja e teoremës zbulon $Q_{hk}$ të fshehur, pra një forcë të jashtme që nuk shihet.',
      merr='Test statistik nga kohët e kalimit të parë (p.sh. koha deri te tejkalimi i pragut në një sensor) për të zbuluar procese të fshehura që shpërndajnë energji, si një burim i fshehtë ndotjeje.'),
 dict(id='O3', doi='10.1103/physreve.110.034313', inst='Oxford', theme='T4', short='Balanca e detajuar e thyer dhe entropia në rrjetet e drejtuara',
      ev='OpenAlex: R. Nartallo-Kaluarachchi, A. Goriely, R. Lambiotte dhe M. L. Kringelbach në University of Oxford.',
      mat='rrjete të drejtuara dhe hierarkike; zgjidhje analitike për dy nyje; rrjete sintetike (preferential attachment, Erdős–Rényi); 97 rrjete empirike; metodë inferimi nga seri kohore shumëvariabëshe.',
      kim='—',
      fiz='sa më i drejtuar dhe hierarkik të jetë rrjeti, aq më shumë dinamika e tij e thyen balancën e detajuar dhe prodhon entropi.',
      lidhja='Te Ge–Qian $Q_{hk}=0$ vetëm me balancë të detajuar. Këtu topologjia e rrjetit parashikon sa i madh është $Q_{hk}$.',
      merr='Rrjeti hidrografik (degët e Gjanicës, kanalet e kullimit) është graf i drejtuar: mund të parashikojë ku përqendrohet prodhimi i entropisë, pra edhe informacioni i sensorëve.'),
 # ---------------- T5 ----------------
 dict(id='M1', doi='10.1103/physrevx.10.011066', inst='MIT', theme='T5', short='Kufij termodinamikë universalë të përgjigjes jashtë ekuilibrit',
      ev='OpenAlex: J. A. Owen në Massachusetts Institute of Technology; bashkautorë T. R. Gingrich dhe J. M. Horowitz.',
      mat='barazime dhe mosbarazime të vlefshme larg ekuilibrit për përgjigjen (derivatet e madhësive të gjendjes së qëndrueshme ndaj parametrave të shpejtësive), nga teoria e grafeve.',
      kim='zbatime biokimike: kërkesat energjetike të proceseve të zakonshme biokimike.',
      fiz='përgjigja kufizohet nga forca shtytëse (afiniteti).',
      lidhja='Përgjigja $\\partial\\langle O\\rangle/\\partial\\theta$ është numëruesi i informacionit Fisher. Kufijtë e saj kufizojnë sa e ndjeshme mund të jetë një matje ndaj një parametri: kufizim termodinamik i dizajnit.',
      merr='Rruga për të zgjeruar ÇMIMI-GO nga shkalla kohore globale $\\lambda$ te parametra të veçantë (barriera, energji).'),
 dict(id='E1', doi='10.1515/jnet-2020-0068', inst='ETH Zürich', theme='T5', short='Kuadër i mekanikës statistike jo-ekuilibër, I: fluktuacionet',
      ev='Crossref: H. C. Öttinger në ETH Zürich (Department of Materials); M. A. Peletier (Eindhoven), A. Montefusco (ZIB).',
      mat='procese Markov me trajektore të vazhdueshme (ekuacione diferenciale stokastike, formula Green–Kubo) dhe me kërcime (shpejtësi Kramers).',
      kim='kalime mbi barriera energjie.',
      fiz='fluktuacionet që pasurojnë ekuacionet fenomenologjike me strukturë termodinamike; receta për vetitë dinamike të materialeve (ligjet konstitutive forcë–fluks).',
      lidhja='Te Ge–Qian $\\varphi^{ss}$ është energjia e lirë makroskopike dhe teorema e fluktuacion–disipimit (Keizer) lidh fluktuacionet me disipimin. Ky është i njëjti program për çdo sistem jashtë ekuilibrit.',
      merr='Ligjet konstitutive të transportit reaktiv në lumë, me strukturë termodinamike të garantuar.'),
 dict(id='E2', doi='10.1515/jnet-2020-0069', inst='ETH Zürich', theme='T5', short='Kuadër i mekanikës statistike jo-ekuilibër, II: koarsifikimi',
      ev='Crossref: H. C. Öttinger në ETH Zürich; A. Montefusco (ZIB), M. A. Peletier (Eindhoven).',
      mat='metodë koarsifikimi për procese Markov të përgjithshme (përfshirë kërcimet), që përgjithëson teoremën klasike të fluktuacion–disipimit; demonstrim numerik për reaksionin $A\\rightleftarrows B$.',
      kim='ligji konstitutiv i reaksionit kimik.',
      fiz='struktura e ligjit konstitutiv lidhet drejtpërdrejt me shpërndarjen e fluktuacioneve të variablave të gjendjes.',
      lidhja='Ligjet konstitutive jo-kuadratike të reaksioneve vijnë nga devijimet e mëdha të kërcimeve: e njëjta strukturë si Hamiltoniani $H(x,\\theta)$ i Ge–Qian.',
      merr='Konsistencë termodinamike për modelin kimik të Gjanicës (11 specie, 14 procese).'),
 dict(id='M5', doi='10.1073/pnas.2509578122', inst='MIT', theme='T5', short='Parashikimi i përgjigjes së shpërndarjeve me FDT dhe modelim gjenerues',
      ev='Crossref: L. T. Giorgini (Department of Mathematics, MIT) dhe A. N. Souza (Department of Earth, Atmospheric and Planetary Sciences, MIT); F. Falasca (Courant, NYU).',
      mat='teorema e përgjithësuar e fluktuacion–disipimit (GFDT); modelim gjenerues me funksionin score (K-means me përzierje gausiane; denoising score matching).',
      kim='—',
      fiz='përgjigja e momenteve të larta të sistemeve stokastike jolineare ndaj perturbimeve të vogla, ku përafrimi gausian dështon.',
      lidhja='Teorema e Keizer-it te Ge–Qian është rasti linear-gausian. Këtu përgjigja e plotë merret nga score-i $-\\nabla\\ln p\\approx V\\nabla\\varphi^{ss}$.',
      merr='Score-i i mësuar nga të dhënat është gradienti i $\\varphi^{ss}$ i vlerësuar nga matjet. Kështu parashikohet përgjigja e cilësisë së ujit ndaj rimedimit pa model eksplicit.'),
 dict(id='E6', doi='10.1093/nar/gkab1106', inst='ETH Zürich', theme='T5', short='eQuilibrator 3.0: konstantet termodinamike me pasiguri',
      ev='Crossref: M. G. Gollub dhe D. Mozaffari në ETH Zürich (D-BSSE dhe SIB); A. I. Flamholz në Caltech; M. E. Beber (DTU), E. Noor dhe R. Milo (Weizmann), K. M. Shebek (Northwestern).',
      mat='matrica e kovariancës së pasigurisë midis vlerësimeve; ndërfaqe Python e shkallëzueshme.',
      kim='konstante ekuilibri dhe energji Gibbs biokimike; bazë komponimesh 100 herë më e madhe; korrigjim për Mg²⁺.',
      fiz='termodinamikë kimike.',
      lidhja='Kushti Wegscheider–Lewis dhe afinitetet e cikleve te Ge–Qian kërkojnë konstante ekuilibri. eQuilibrator i jep bashkë me pasigurinë e tyre.',
      merr='Afinitetet $F$ të cikleve redoks nga të dhëna reale me pasiguri: certifikata e qëndrueshme ndaj pasigurisë termodinamike.'),
]

def _authors(r):
    a = r.get('cr_authors') or [x[0] for x in r.get('authors', [])]
    a = [x.strip() for x in a if x.strip()]
    return ', '.join(a)

def _venue(r):
    v = (r.get('cr_container') or r.get('venue') or '').replace('Physical review. E', 'Physical Review E').replace('\n', ' ')
    v = ' '.join(v.split())
    s = v
    if r.get('cr_vol'):
        s += ' ' + str(r['cr_vol'])
    pg = r.get('cr_page')
    if pg:
        s += ', ' + str(pg).replace('-', '–')
    y = r.get('cr_year') or r.get('year')
    return s + ' (%s)' % y, y

FIX = {'10.1103/physreve.106.064128': dict(cr_container='Physical Review E', cr_vol='106', cr_page='064128', cr_year=2022,
                                           cr_authors=['Uğur Çetiner', 'Jeremy Gunawardena']),
       '10.1103/physrevlett.125.048102': dict(cr_container='Physical Review Letters', cr_vol='125', cr_page='048102', cr_year=2020,
                                              cr_authors=['Ethan Levien', 'Trevor GrandPre', 'Ariel Amir']),
       '10.1103/physreve.110.034313': dict(cr_container='Physical Review E', cr_vol='110', cr_page='034313', cr_year=2024,
                                           cr_authors=['Ramón Nartallo-Kaluarachchi', 'Malbor Asllani', 'Gustavo Deco', 'Morten L. Kringelbach', 'Alain Goriely', 'Renaud Lambiotte']),
       '10.1021/acs.jpclett.6c02760': dict(cr_container='The Journal of Physical Chemistry Letters')}

for c in C:
    r = dict(REC[c['doi']]); r.update(FIX.get(c['doi'], {}))
    c['title'] = ' '.join((r.get('cr_title') or r.get('title')).split())
    c['authors'] = _authors(r)
    c['venue'], c['year'] = _venue(r)
    c['cited'] = r.get('cited')
    c['url'] = 'https://doi.org/' + c['doi']
    c['status'] = NOABS if c.get('noabs') else ABS
CARDS = C
INST_ORDER = ['Harvard', 'Oxford', 'ETH Zürich', 'MIT', 'Caltech']
if __name__ == '__main__':
    from collections import Counter
    print(len(C), Counter(c['inst'] for c in C), Counter(c['theme'] for c in C))
    for c in C: print(c['id'], c['year'], c['cited'], '|', c['title'][:70], '|', c['venue'][:60], '|', c['authors'][:60])
