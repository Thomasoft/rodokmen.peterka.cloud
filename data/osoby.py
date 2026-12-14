# Přímí předci podle Kekulého čísel: 1 = výchozí osoba (ten, pro koho rodokmen děláme),
# otec osoby n má číslo 2n, matka 2n+1. Tedy 2 = otec, 3 = matka, 4–7 prarodiče, 8–15 pradědečci a prababičky…
#
# Každá osoba:  číslo: dict(n="Jméno Příjmení", y="1850–1910", st="doc", f=[...], r=[...], note="...")
#   n    jméno; ženy rodným příjmením („Anna Dvořáková“), u nejistého čtení otazník („Marie Špalková (?)“)
#   y    roky života pro přehledy: "* 1931" (žije / úmrtí neznámé), "1850–1910", "asi 1720–1785", "1680 – před 1740"
#   st   stav doložení:  doc  = doloženo matrikou (čteno přímo ze snímku)
#                        prob = pravděpodobné (shoda údajů, ale ne přímý doklad)
#                        fam  = údaj od rodiny / z rodinného dokumentu
#                        mh   = jen z cizího rodokmenu na internetu (MyHeritage, Geni…) – neověřeno
#                        unk  = neznámé (jen místo v rodokmenu)
#   f    fakta jako krátké věty: "* 12. 3. 1873 Hořice čp. 477", "kovář", "× 28. 1. 1897 Hořice, Anna Stejskalová", "† 14. 5. 1902"
#        (* narození, × sňatek, † úmrtí – podle těchto značek web pozná sňatky a místa pro mapu;
#        doplněk za místem vždy za čárkou: "× datum místo, partner", "† datum místo, příčina: cholera")
#   r    klíče zápisů z data/zaznamy.json, které osobu dokládají
#   note poznámka: proč je údaj nejistý, rozpory, odkud se vzal
#   sex  jen u osoby 1: "M" nebo "F" (u ostatních plyne z čísla)
# Žijící lidé: jen jméno a rok narození (soukromí), note="Žijící – údaje jen základní."
# Neznámý otec nemanželského dítěte: dict(n="otec neuveden", st="unk", f=[], note="…")

P = {
    1: dict(n="Tomáš Peterka", y="* 1990", st="fam", sex="M", f=[], r=[],
            note="Žijící – údaje jen základní."),
    2: dict(n="Stanislav Peterka", y="* 1954", st="fam", f=[], r=[],
            note="Žijící – údaje jen základní."),
    3: dict(n="Jana Češková", y="* 1955", st="fam", f=[], r=[],
            note="Žijící – údaje jen základní."),
    4: dict(n="Stanislav Peterka", y="1927–2026", st="fam",
            f=["* 25. 7. 1927 Úsilné", "bydlel s rodinou v Olešníku",
               "† 24. 7. 2026 České Budějovice, v nemocnici"], r=[],
            note="Narození a úmrtí podle úmrtního listu (matriční úřad České Budějovice, 2026; foto v dokumentech "
                 "od Tomáše) – zemřel den před 99. narozeninami jako vdovec. Úmrtní list rodiče neuvádí. Bydliště "
                 "v Olešníku a úmrtí v nemocnici podle vnuka Tomáše."),
    5: dict(n="Marie Boudová", y="1930–2024", st="fam",
            f=["* 2. 3. 1930 Dříteň", "bydlela s rodinou v Olešníku", "† 18. 10. 2024 Olešník, doma"], r=[],
            note="Narození (Dříteň u Českých Budějovic), rodné příjmení Boudová a úmrtí podle úmrtního listu "
                 "(matriční úřad Dříteň, 2024; foto v dokumentech od Tomáše) – Tomáš si pamatoval rok 1929. "
                 "Úmrtní list rodiče neuvádí."),
    8: dict(n="Josef Peterka", y="* 1899", st="doc",
            f=["* 2. 11. 1899 Oselno čp. 21", "žil s rodiči v Oselně čp. 21 (1900, 1910 – žák)",
               "v únoru 1921 už u rodičů nebydlel", "dělník, bydlel v Oselně čp. 21 (1924)",
               "× 1. 3. 1924 České Budějovice, Anna Viktorová",
               "žil v Úsilném (syn Stanislav se tam narodil 1927)"],
            r=["usilne_scitani_peterka_1900", "usilne_scitani_peterka_1910", "usilne_scitani_peterka_1921",
               "budejovice_snatek_josef_peterka_anna_viktorova_1924"],
            note="Otec dědy Stanislava Peterky (č. 4) – jméno napsal Tomášův otec Stanislav (2. 12. 2026). "
                 "Sčítání lidu 1900 a 1910 zapsala v Oselně (dnešním Úsilném) čp. 21 Josefa Peterku, syna "
                 "stejnojmenného otce, narozeného 2. 11. 1899. V roce 1921 to byla jediná domácnost Peterků ve vsi "
                 "(prošli jsme soupis všech domů; uvádí ale jen hlavy domácností). 1. 3. 1924 se tento Josef "
                 "(stejné datum narození, rodiče Josef Peterka a Rosina Kubalová) oženil v Českých Budějovicích "
                 "v církvi československé s Annou Viktorovou z Oselna – rodina přestoupila do nové církve v roce 1922. "
                 "Údaje o něm jsou přečtené přímo ze snímků (sčítání, sňatek). Že je otcem dědy Stanislava, potvrdila "
                 "rodina: Tomášův otec Stanislav (3. 12. 2026) si pamatuje jména rodičů dědy i dům – rodina dědy "
                 "pocházela z Úsilného čp. 21. To sedí s prameny: Josef se tam 2. 11. 1899 narodil, v roce 1924 tam "
                 "bydlel s Annou Viktorovou (č. 9), dům od roku 1910 vlastnil jeho otec Josef (č. 16; sčítání 1910 "
                 "a 1921) a matka Rosálie (č. 17) tam zemřela v roce 1949. Matrikou doložená vazba na dědu zatím "
                 "chybí – rodný list dědy (zápis narození na matričním úřadě v Českých Budějovicích) hledá táta "
                 "v rodinných papírech."),
    9: dict(n="Anna Viktorová", y="* 1901", st="doc",
            f=["* 6. 5. 1901 Oselno čp. 28", "domácí dělnice, bydlela v Oselně čp. 21 (1924)",
               "× 1. 3. 1924 České Budějovice, Josef Peterka"],
            r=["budejovice_snatek_josef_peterka_anna_viktorova_1924"],
            note="Manželka Josefa Peterky (č. 8) a matka dědy Stanislava. Údaje jsou ze zápisu sňatku v knize "
                 "oddaných církve československé v Českých Budějovicích (1924), přečteného přímo ze snímku: dcera "
                 "Františka Viktory, dělníka v Oselně, a Anny roz. Lišákové; vyznání československé, křestní list "
                 "jí vydala fara v Libníči. Za svědka jí šel bratr Jan Viktora, tesař z Nemanic. Při sňatku 1924 "
                 "bydlela s Josefem v Oselně (Úsilném) čp. 21, v domě jeho rodičů (č. 16, 17). Že je maminkou dědy "
                 "Stanislava, potvrdila rodina: Tomášův otec Stanislav (3. 12. 2026) si pamatuje jména rodičů dědy "
                 "i dům čp. 21. Matrikou doloženo to zatím není – rodný list dědy hledá táta."),
    16: dict(n="Josef Peterka", y="* 1858", st="doc",
             f=["* 25. 11. 1858 Přestavlky čp. 16, pokřtěn 28. 11. v Prčici", "nájemník v Borku u Českých Budějovic (Bídě) čp. 21 (1883)",
                "× 8. 5. 1883 Libníč, Rosálie Kubalová", "v Oselně od roku 1884 (podle sčítání 1921)",
                "nájemník v Oselně čp. 31 (1886, 1909) a čp. 4 (?) (1904)",
                "dělník v cihelně J. Pillmanna (?) v Budějovicích (1900)",
                "vlastník domku v Oselně čp. 21 (1910, 1921), choval kozu (1910)",
                "hlídač v cihelně v Českých Budějovicích (1914, 1921)",
                "postavení: chudší – nájemník a dělník v cihelně, od roku 1910 vlastní domek Oselno čp. 21"],
             r=["usilne_snatek_josef_peterka_rosalie_kubalova_1883", "usilne_snatek_jan_poncar_marie_peterkova_1904",
                "usilne_snatek_frantisek_novotny_anna_peterkova_1909", "usilne_scitani_peterka_1900",
                "usilne_scitani_peterka_1910", "usilne_scitani_peterka_1921", "prcice_krest_josef_peterka_1858"],
             note="Otec Josefa (č. 8), děd dědy Stanislava. Narodil se v Přestavlkách u Sedlce-Prčice, asi 60 km "
                  "severně od Úsilného – datum shodně ve sčítání 1900 a 1910 i v prčické matrice: narozen 25. 11. 1858 "
                  "v Přestavlkách čp. 16, pokřtěn 28. 11. (Prčice N kn. 10, sn. 278), otec František, čeledín u koní "
                  "na přestavlckém dvoře, matka Barbora Pešková z Chyšek. V roce 1883 bydlel v Borku u Českých Budějovic, kde byl jeho otec František hospodským (?), "
                  "a po svatbě se usadil v nevěstině vsi Oselně (dnes Úsilné). Bydlel v nájmu, v roce 1900 už v čp. 21, "
                  "které mu v roce 1910 patřilo. Celý život pracoval v budějovických cihelnách, nakonec jako hlídač. "
                  "Že je předkem dědy Stanislava, stojí na synovi Josefovi (č. 8) – tuto vazbu potvrdila rodina "
                  "(3. 12. 2026: rodina dědy pocházela z domu čp. 21)."),
    17: dict(n="Rosálie Kubalová", y="1861–1949", st="doc",
             f=["* 10. 3. 1861 Oselno čp. 31", "z Oselna čp. 32 (1883)", "× 8. 5. 1883 Libníč, Josef Peterka",
                "vedla domácnost v Oselně čp. 21 (1900–1921)", "postavení: chudší – žena dělníka, od roku 1910 vlastní domek", "přestoupila k církvi československé (1922)",
                "† 21. 9. 1949 Úsilné čp. 21 (?)"],
             r=["usilne_snatek_josef_peterka_rosalie_kubalova_1883", "usilne_snatek_jan_poncar_marie_peterkova_1904",
                "usilne_snatek_frantisek_novotny_anna_peterkova_1909", "usilne_scitani_peterka_1900",
                "usilne_scitani_peterka_1910", "usilne_scitani_peterka_1921", "usilne_krest_rosalie_kubalova_1861"],
             note="Matka Josefa (č. 8). V zápisech také Rosalie, Rozálie, Rosa nebo Rosina. Narodila se 10. 3. 1861 "
                  "v Oselně čp. 31 jako dvojče s bratrem Josefem a druhý den byli pokřtěni (kniha narozených Libníč) – "
                  "stejně píšou sčítání 1900 a 1910, sčítání 1921 má omylem 20. 3. Ve 22 letech se vdávala jako "
                  "nezletilá (plnoletost tehdy 24 let), otec Jakub podepsal souhlas. Poznámky na okraji jejího křtu: "
                  "podle oznámení okresní politické správy v Českých Budějovicích z 13. 5. (?) 1922 přestoupila "
                  "k církvi československé a zemřela 21. 9. 1949 v Úsilném čp. 21 (?)."),
    32: dict(n="František Peterka", y="* 1830", st="doc",
             f=["* 29. 1. 1830 Přestavlky čp. 20, pokřtěn 30. 1. v Prčici; syn Jana Peterky, hospodáře na chalupě",
                "mladší bratr Jakub (* 1832)",
                "čeledín při koních na panském dvoře v Přestavlkách (1856)",
                "× 11. 11. 1856 Chyšky, Barbora Davídková roz. Pešková (nevěsta se vdávala podruhé)",
                "hospodský (?) v Borku u Českých Budějovic (Bídě) čp. 21 (1883)", "nádeník v Borku čp. 27 (1884)",
                "postavení: chudší – čeledín, později nádeník"],
             r=["chysky_snatek_frantisek_peterka_barbora_davidkova_1856",
                "usilne_snatek_josef_peterka_rosalie_kubalova_1883", "hosin_krest_marie_peterkova_1884", "prcice_krest_frantisek_peterka_1830", "prcice_krest_josef_peterka_1858"],
             note="Otec Josefa Peterky (č. 16). Narodil se 29. 1. 1830 v Přestavlkách čp. 20 jako syn chalupníka "
                  "Jana Peterky a Františky Janouchové z Mrákotic (Prčice N kn. 9, sn. 212; věk 25 při sňatku sedí). "
                  "V roce 1856 sloužil jako "
                  "čeledín u koní na panském dvoře v Přestavlkách a 11. 11. 1856 si v Chyškách u Milevska vzal "
                  "třiadvacetiletou vdovu Barboru Davídkovou, rozenou Peškovou. O dva roky později se jim "
                  "v Přestavlkách narodil syn Josef. Podle sňatku syna 1883 byl hospodský (?) v Borku čp. 21, podle "
                  "křtu vnučky Marie 1884 nádeník v Borku čp. 27 – v jednom domě se synovou rodinou; kdy se "
                  "přestěhovali k Českým Budějovicím, zatím nevíme. Borek patří k faře Hosín; zápisy o úmrtí tam od "
                  "roku 1880 zatím nejsou digitalizované."),
    33: dict(n="Barbora Pešková", y="* 1832", st="doc",
             f=["* 15. 12. 1832 Chyšky čp. 12 (tehdy Malá Chyška, u Milevska), dcera sedláka Jana Peška",
                "vdova po Janu Davídkovi z Bratřkovic (?) čp. 4, ovdověla 27. 3. 1854",
                "× 11. 11. 1856 Chyšky, František Peterka (nevěsta vdova, 2. sňatek)",
                "postavení: ze selské rodiny, vdaná za čeledína"],
             r=["chysky_krest_barbora_peskova_1832", "chysky_snatek_frantisek_peterka_barbora_davidkova_1856",
                "usilne_snatek_josef_peterka_rosalie_kubalova_1883", "hosin_krest_marie_peterkova_1884", "prcice_krest_josef_peterka_1858"],
             note="Matka Josefa Peterky (č. 16). Narodila se v Chyškách u Milevska, kterým se dřív říkalo Malá Chyška "
                  "(odtud „Barbora rodem Pěšek z Malé Chyšky“ při křtu vnučky 1884), v selském domě čp. 12. Poprvé "
                  "se vdala za Jana Davídka z Bratřkovic (?) a už ve 21 letech ovdověla; podruhé se vdala 11. 11. 1856 "
                  "v Chyškách za čeledína Františka Peterku z Přestavlk."),
    34: dict(n="Jakub Kubal", y="* 1825", st="doc",
             f=["* 19. 12. 1825 Oselno čp. 11 (den narození nejistý)", "× 1. 2. 1847 Libníč, Marie Trostová",
                "podruh v Oselně čp. 11 (1848–1856)", "podruh v Oselně čp. 31 (1861)",
                "domkář v Oselně čp. 32 (1868, 1871, 1883)", "postavení: chudší – podruh, od 60. let domkář v Oselně čp. 32",
                "gramotnost: podpis – 1883 vlastní rukou podepsal souhlas se sňatkem dcery Rosálie"],
             r=["usilne_krest_jakub_kubal_1825", "usilne_snatek_jakub_kubal_marie_trostova_1847",
                "usilne_snatek_josef_peterka_rosalie_kubalova_1883", "usilne_krest_rosalie_kubalova_1861",
                "usilne_krest_katerina_kubalova_1848", "usilne_krest_marie_kubalova_1850", "usilne_krest_jan_kubal_1853",
                "usilne_krest_jakub_kubal_1856", "usilne_krest_matej_kubal_1868", "usilne_krest_jan_kubal_1871"],
             note="Otec Rosálie Kubalové (č. 17); podle jejího křtu 1861 a sňatku 1883 – souhlas se sňatkem dcery "
                  "podepsal vlastní rukou. Pokřtěn 1825 v Oselně čp. 11 jako Jakub Elias (Eliáš), nad jménem připsáno "
                  "Kubal – rodina měla dvojí příjmení (Kubal neb Eliáš) a postupně zůstalo Kubal. Den 19. je jistý, měsíc "
                  "(nejspíš prosinec) čteme nejistě. Syn Vojtěcha Kubala, podruha z Oselna čp. 11, a Kateřiny "
                  "roz. Nídlové z Oselna čp. 13. Oženil se ve 21 letech 1. 2. 1847 s vrstevnicí Marií Trostovou, "
                  "dcerou vesnického kováře. Prvních deset let bydleli jako podruzi v rodném domě „u Eliášů“ čp. 11 "
                  "(tam se narodily děti 1848–1856), v roce 1861 v čp. 31 a od roku 1868 už jako domkáři ve vlastním "
                  "domku čp. 32. Známe sedm jeho dětí (Kateřina 1848, Marie 1850, Jan 1853, Jakub 1856, dvojčata "
                  "Rosálie a Josef 1861, Matěj 1868). Kubalové žili v Oselně i později (1921 v čp. 20, 32 a 55)."),
    35: dict(n="Marie Trostová", y="* 1825", st="doc",
             f=["* 17. 6. 1825 Oselno čp. 15", "× 1. 2. 1847 Libníč, Jakub Kubal", "postavení: chudší – žena podruha, později domkáře"],
             r=["usilne_krest_marie_trostova_1825", "usilne_snatek_jakub_kubal_marie_trostova_1847",
                "usilne_snatek_josef_peterka_rosalie_kubalova_1883", "usilne_krest_rosalie_kubalova_1861",
                "usilne_krest_matej_kubal_1868", "usilne_krest_jan_kubal_1871"],
             note="Matka Rosálie Kubalové (č. 17). Narodila se 17. 6. 1825 v Oselně čp. 15, v domě obecní kovárny, "
                  "pokřtěna druhý den. Dcera Jakuba Trosta, obecního kováře, a Rosiny roz. Kukačkové z Hrdějic "
                  "čp. 5. Dům čp. 15 patřil Trostům ještě v roce 1921 (Jakub Trost)."),
    18: dict(n="František Viktora", y="* 1865", st="doc",
             f=["* 17. 4. 1865", "čeledín v Oselně čp. 12 (1889)", "postavení: chudší – čeledín, později dělník", "× 6. 8. 1889 Libníč, Anna Lišáková",
                "dělník v Oselně (1922, 1924)"],
             r=["usilne_snatek_frantisek_viktora_anna_lisakova_1889",
                "budejovice_snatek_josef_peterka_anna_viktorova_1924", "budejovice_snatek_jan_viktora_katerina_kantorova_1922"],
             note="Otec Anny Viktorové (č. 9). Podle zápisu sňatku 1889 se narodil 17. 4. 1865 jako nemanželský syn "
                  "Anny Viktorové, dcery domkáře Jakuba Viktory ve Štěpánově (?) čp. 79; křestní list mu vydala fara "
                  "ve Štěpánovicích (?) – kterou obec písař myslel, jsme zatím neověřili. V 23 letech sloužil jako "
                  "čeledín v Oselně čp. 12 a oženil se s Annou Lišákovou; svědkem mu byl František Viktora, domkář "
                  "ze stejného domu čp. 79 – nejspíš strýc. Syn Jan se narodil v roce 1896 v Oselně čp. 20, dcera "
                  "Anna 1901 v čp. 28 – rodina se tedy po vsi stěhovala, nejspíš bydlela v nájmu. Ve sčítání 1921 "
                  "jako majitel bytu v Oselně nefiguruje (čp. 28 tehdy patřilo Matěji Očenáškovi)."),
    64: dict(n="Jan Peterka", y="1800 – 1861", st="doc",
             f=["* 27. 6. 1800 Přestavlky čp. 19 (Jan Křtitel), syn sedláka Jakuba Peterky a Magdaleny Pobiškové z Rohova",
                "× 20. 11. 1821 Mrákotice čp. 8 (fara Prčice), Františka Janouchová; ženichovi 22 let, nevěstě 18",
                "hospodář na chalupě v Přestavlkách čp. 20 (1830), chalupník tamtéž (1832, 1856), panství Mitrovice",
                "výminkář v Přestavlkách čp. 20 (1861)",
                "† 27. 11. 1861 Přestavlky čp. 20, pohřben 29. 11. v Prčici; 65 (?) let, na ochrnutí plic",
                "postavení: střední – chalupník s vlastní chalupou"],
             r=["chysky_snatek_frantisek_peterka_barbora_davidkova_1856", "prcice_krest_jan_peterka_1800", "prcice_snatek_jan_peterka_frantiska_janouchova_1821", "prcice_krest_frantisek_peterka_1830", "prcice_krest_jakub_peterka_1832", "prcice_krest_josef_peterka_1858", "prcice_umrti_jan_peterka_1861"],
             note="Otec Františka Peterky (č. 32). Narodil se 27. 6. 1800 v Přestavlkách čp. 19 jako syn sedláka "
                  "Jakuba Peterky a Magdaleny Pobiškové z Rohova (Prčice N kn. 7, sn. 52). 20. 11. 1821 se oženil "
                  "s osmnáctiletou Františkou Janouchovou z Mrákotic čp. 8 (Prčice O kn. 11, sn. 42) a hospodařil "
                  "na chalupě čp. 20 v Přestavlkách – křty synů Františka (1830) a Jakuba (1832) o něm píšou "
                  "„narozený z No 20“, ačkoli křest 1800 má čp. 19 (viz nejasnosti). Při sňatku syna 1856: „Jan "
                  "Peterka, chalupník z Přestavlk č. d. 20, bývalé panství Mitrovice, okres Sedlec, kraj Tábor“; "
                  "při křtu vnuka 1858 je uveden bez křížku. Zemřel 27. 11. 1861 v čp. 20 jako výminkář – chalupu "
                  "tedy už předal (Prčice Z kn. 1847–1865, sn. 153; věk 65 je o čtyři roky nadsazený). Jiný Jan "
                  "Peterka, cestář z čp. 4, zemřel 1862 v 85 letech. V zemřelých se objevují i děti „Jana Peterky, "
                  "chalupníka“ z čp. 20 – Marie (?) 1837 a Vojtěch (?) 1839 (Z kn. 1831–1846, sn. 68 a 69, "
                  "podrobně nečteno)."),
    65: dict(n="Františka Janouchová", y="* asi 1803", st="doc",
             f=["* asi 1803 Mrákotice čp. 8 (18 let při sňatku 1821), dcera Václava Janoucha a Doroty Nevařilové (?)",
                "× 20. 11. 1821 Mrákotice (fara Prčice), Jan Peterka z Přestavlk",
                "žena chalupníka v Přestavlkách čp. 20 (1830, 1832)",
                "dcera Václava Janoucha, výminkáře v Mrákoticích čp. 2, panství Prčice (1856)"],
             r=["chysky_snatek_frantisek_peterka_barbora_davidkova_1856", "prcice_snatek_jan_peterka_frantiska_janouchova_1821", "prcice_krest_frantisek_peterka_1830", "prcice_krest_jakub_peterka_1832", "prcice_krest_josef_peterka_1858", "prcice_krest_frantisek_janouch_1801", "prcice_krest_jan_nepomuk_janouch_1797", "prcice_krest_frantiska_janouchova_1802"],
             note="Matka Františka Peterky (č. 32). Narodila se v Mrákoticích čp. 8 asi v roce 1803 (při sňatku "
                  "20. 11. 1821 jí bylo 18; Prčice O kn. 11, sn. 42). Křest v oddílu Mrákotice knihy N 1790–1812 "
                  "(sn. 46–47, roky 1796 – II/1808) není – jsou tam bratři Jan Nepomuk (* 16. 5. 1797) a František "
                  "(* 8. 4. 1801), oba v čp. 8; v letech 1803 a 1806 už v čp. 8 křtí sedlák Josef … (?). Hledat "
                  "v jiných oddílech knihy (Prčice, Rohov) nebo před rokem 1796. Ze sňatku syna 1856 "
                  "(„matky Františky, dcery Václava Janoucha, výminkáře z Mrákotic č. d. 2, bývalé panství Prčice“). "
                  "Mrákotice jsou dnes část Sedlce-Prčice. **Město Prčice 1801 – I/1805 (N kn. 7, sn. 15–19, kolo 199):** "
                  "Františka Václava Janoucha tam není; jen **Františka * 3. 4. 1802 v Prčici čp. 19, dcera Jana "
                  "Janoucha (?), domkáře, a Marie** – spíš příbuzná (Janouchovi v čp. 19 roku 1798) než ona. Ani v oddílu "
                  "Přestavlky s Mitrovicemi IV/1802 – VII/1804 (sn. 53) není. Není ani v Rohově 1795 – VII/1806 (sn. 60–61) a ve městě "
                  "Prčici IX/1798 – IV/1800 (sn. 11–12); zápis 8. 4. 1801 je opravdu chlapec František (kolo 202). Matce Dorotě "
                  "(* 1755) bylo 1801 už 46 let, takže Františka se spíš narodila 1797–1800 a věk 18 při sňatku je podhodnocený; "
                  "oddíl Mrákotice v N kn. 7 nemá rok 1799 vůbec. Kolo 216: není ani v Divišovicích 1794–1801 a Chotěticích (?) "
                  "1793–1804, ani na samotách (mlýn, Mitrovice ?) a rok 1799 není dopsán ani na konci oddílu Mrákotice → nejspíš "
                  "se narodila 1799 a zápis v knize chybí (zbývá duplikát matriky)."),
    66: dict(n="Jan Pešek", y="* asi 1783", st="doc",
             f=["* asi 1783 (při sňatku 1824 41 let)",
                "× před 1808, Rozárie Hrubalová (?) (1. sňatek; z Ra…dešic (?), zemřela před 1824)",
                "sedlák (rolník) v Malé Chyšce (Chyšky u Milevska) čp. 12 (1824, 1831, 1832)",
                "× 3. 2. 1824 Chyšky, Anna Jirsová (ženich vdovec, 2. sňatek)",
                "postavení: zámožný – sedlák v Chyškách čp. 12",
                "gramotnost: křížky – 16. 5. 1831 podepsal souhlas se sňatkem dcery Magdaleny třemi křížky",
                "zemřel před listopadem 1856"],
             r=["chysky_snatek_jan_pesek_anna_jirsova_1824", "chysky_snatek_martin_pesek_rozarie_fialova_1831",
                "chysky_snatek_frantisek_ry_magdalena_peskova_1831", "chysky_krest_barbora_peskova_1832",
                "chysky_snatek_frantisek_peterka_barbora_davidkova_1856"],
             note="Otec Barbory Peškové (č. 33), syn Václava Peška, šafáře na panském dvoře v Kvašťově (č. 132), "
                  "a Doroty (č. 133) – tak to stojí při křtu Barbory 1832 i při sňatku Janova bratra Martina, "
                  "vysloužilého vojáka, 14. 2. 1831 v Janově statku čp. 12. Při sňatku s Annou Jirsovou 3. 2. 1824 už "
                  "byl vdovec: první žena se jmenovala Rozárie (Hrubalová (?)) – uvádí ji sňatek jejich dcery "
                  "Magdaleny 16. 5. 1831, kde Jan jako „sedlák z Malé Chyšky, otec svolující“ podepsal třemi křížky "
                  "(neuměl psát, jako většina tehdejších sedláků). Při druhém sňatku dcery Barbory 1856 už nežil – "
                  "v rejstřících zemřelých fary Chyšky 1832–1856 ho ale nenacházíme. Statek čp. 12 držel v roce 1852 "
                  "Matěj Pešek, nejspíš Janův syn z prvního manželství („sedlákův syn“ 1831), Jan tedy mohl dožít "
                  "na výměnku jinde."),
    67: dict(n="Anna Jirsová", y="* 1797", st="doc",
             f=["* 22. 9. 1797 Chyšky čp. 30 (Malá Chyška)", "bydlela v Malé Chyšce čp. 6 (1824)",
                "× 3. 2. 1824 Chyšky, Jan Pešek, sedlák z čp. 12 (ženich se ženil podruhé)"],
             r=["chysky_krest_anna_jirsova_1797",
                "chysky_snatek_jan_pesek_anna_jirsova_1824",
                "chysky_krest_barbora_peskova_1832", "chysky_snatek_frantisek_peterka_barbora_davidkova_1856"],
             note="Matka Barbory Peškové (č. 33). Pokřtěna 22. 9. 1797 jako dcera Jana Jirsy, krejčího (?) z Chyšky, "
                  "a Kateřiny; při sňatku 1824 26 let, „vlastní dcera Jana (?) Jirsy, domkáře a kostelníka (?) z Chyšky, "
                  "a Kateřiny rozené Kraucké (?)“. Při křtu dcery 1832 ji písař uvádí jako „dceru † Šimona Jirsy“ a při "
                  "sňatku dcery 1856 jako „Rosalii, rozenou Jirsovou (?) z Malé Chyšky č. d. 6“ – příjmení a dům čp. 6 "
                  "se shodují, křestní jména písaři popletli (častá chyba). Sourozenci: starší sestra Kateřina, "
                  "bratři Prokop (* 1800), Jan (1805–1809) a Matěj (* 1808). Pětidenní holčička Anna, která zemřela "
                  "18. 4. 1812 v čp. 3, byla podle křtu nemanželská dcera sestry Kateřiny (v zápisu úmrtí písař "
                  "matku omylem nazval Annou)."),
    68: dict(n="Vojtěch Kubal", y="asi 1776–1849", st="doc",
             f=["* asi 1776 (při úmrtí 1849 73 let)", "vojna: vysloužilý voják (kapitulant) (1825)", "podruh v Oselně čp. 11 (1825)", "× 10. 1. 1825 Libníč, Kateřina Nídlová",
                "podruh v Oselně čp. 11 (1847)", "† 16. 6. 1849 Oselno čp. 11, 73 let, příčina: rakem (?) (rakovina; čteno nejistě)",
                "postavení: chudší – podruh v Oselně čp. 11, bez vlastního domu", "význam: vysloužilý voják (kapitulant)"],
             r=["usilne_snatek_vojtech_kubal_katerina_nidlova_1825", "usilne_krest_jakub_kubal_1825",
                "usilne_snatek_jakub_kubal_marie_trostova_1847", "usilne_krest_rosalie_kubalova_1861", "usilne_umrti_vojtech_kubal_1849",
                "usilne_krest_mariana_kubalova_1827", "usilne_krest_katerina_kubalova_1833"],
             note="Otec Jakuba Kubala (č. 34). V zápisech Vojtěch Kubal neb Eliáš – syn Josefa Kubala neb Eliáše, "
                  "chalupníka z Oselna čp. 11 (při křtech dcer 1827 a 1833 „z Hůr (?) čp. 12“), a Kateřiny roz. "
                  "Novákové z Jelma (?) čp. 4. S Kateřinou Nídlovou měl kromě Jakuba ještě dcery Marianu (1827, "
                  "zemřela malá) a Kateřinu (1833). Chalupu čp. 11 držel v roce 1840 Jan Novotný, syn jeho sestry "
                  "Terezie – Vojtěch v ní dožil jako podruh u synovce. (Přezdívku jsme v kurentu nejdřív "
                  "četli jako „Klier“; latinkou psaný zápis o úmrtí vdovy 1864 má jasně „vulgo Eliášová“.) Když se "
                  "10. 1. 1825 ženil, byl to „vysloužilý kapitulant“ – voják, který si odsloužil celou tehdy "
                  "mnohaletou vojenskou službu – a bylo mu podle zápisu 47 let (ověřeno ve zvětšení). Nevěstě bylo 25. "
                  "Syn Jakub se narodil koncem téhož roku. Zemřel jako podruh v Oselně čp. 11 dne 16. 6. 1849 ve věku "
                  "73 let (narodil se tedy kolem roku 1776). Ve stejném domě zemřela v březnu 1849 77letá vdova "
                  "Terezie (?), dcera Josefa Eliáše a Kateřiny Novákové – nejspíš jeho starší sestra (vdaná 1803 "
                  "za knížecího šafáře Josefa Novotného). Narodil se ještě před založením fary v Libníči – "
                  "Oselno se do března 1787 zapisovalo v Českých Budějovicích, tam bude i jeho křest."),
    69: dict(n="Kateřina Nídlová", y="asi 1798–1864", st="doc",
             f=["* asi 1798 (při úmrtí 1864 66 let)", "z Oselna čp. 13", "× 10. 1. 1825 Libníč, Vojtěch Kubal",
                "† 3. 2. 1864 Oselno čp. 11, 66 let, příčina: souchotiny (tuberkulóza)",
                "postavení: chudší – podruhyně v Oselně čp. 11"],
             r=["usilne_snatek_vojtech_kubal_katerina_nidlova_1825", "usilne_krest_jakub_kubal_1825",
                "usilne_snatek_jakub_kubal_marie_trostova_1847", "usilne_krest_rosalie_kubalova_1861", "usilne_umrti_katerina_kubalova_1864",
                "usilne_krest_mariana_kubalova_1827", "usilne_krest_katerina_kubalova_1833"],
             note="Matka Jakuba Kubala (č. 34). Při sňatku 1825 jí bylo 25 let (narodila se tedy kolem roku 1800). "
                  "Křest syna i její sňatek uvádějí jen matku Veroniku Nídlovou, podruhyni z Oselna čp. 13 – "
                  "otec zapsán není, nejspíš byla nemanželská. Křty jejích dcer 1827 a 1833 jdou o generaci dál: "
                  "Veronika byla dcerou sedláka Jiřího Nídla z Oselna čp. 13 a Magdaleny z Hluboké, takže Kateřina "
                  "vyrůstala v selském statku svého děda (v roce 1853 ji písař nazval „selskou dcerou z čp. 13“). "
                  "Nídlové byli v Oselně čp. 13 i později (sedláci Martin a Jakub Nídl 1853). Ovdověla v roce 1849 a zemřela jako podruhyně v Oselně čp. 11 na souchotiny "
                  "3. 2. 1864 – podle zápisu ve věku 66 let (sňatek 1825 by dával spíš 64)."),
    70: dict(n="Jakub Trost", y="asi 1786–1835", st="doc",
             f=["* asi 1786 (při úmrtí 1835 49 let)", "obecní kovář v Oselně čp. 15 (1825–1835)", "† 10. 12. 1835 Oselno čp. 15, 49 let, příčina: vodnatelnost (?) (otoky při selhání srdce či ledvin; čteno nejistě)",
                "postavení: střední – obecní kovář, kovárna Oselno čp. 15"],
             r=["usilne_krest_marie_trostova_1825", "usilne_snatek_jakub_kubal_marie_trostova_1847",
                "usilne_krest_rosalie_kubalova_1861", "usilne_umrti_jakub_trost_1835", "usilne_krest_matej_trost_1828",
                "usilne_krest_vaclav_trost_1831", "usilne_umrti_katerina_trostova_1839"],
             note="Otec Marie Trostové (č. 35); obecní kovář v Oselně čp. 15 jako už jeho otec Matěj. Zemřel "
                  "10. 12. 1835 ve věku 49 let, ještě před narozením nejmladší dcery Kateřiny. Kovárnu po něm převzal "
                  "syn Jan (kovář v čp. 15 v letech 1849–1854), druhý syn Matěj (* 1828) byl kovářským mistrem v čp. 31. "
                  "Dům čp. 15 patřil Trostům ještě v roce 1921."),
    71: dict(n="Rosina Kukačková", y="* 1800", st="doc",
             f=["* 7. 6. 1800 Hrdějovice čp. 13", "postavení: střední – žena obecního kováře v Oselně (sama ze statku Hrdějovice čp. 13)"],
             r=["hosin_krest_rozalie_kukackova_1800", "usilne_krest_marie_trostova_1825",
                "usilne_snatek_jakub_kubal_marie_trostova_1847",
                "usilne_krest_rosalie_kubalova_1861", "usilne_krest_matej_trost_1828", "usilne_krest_vaclav_trost_1831",
                "usilne_krest_matej_kubal_1868", "usilne_krest_jan_trost_1854"],
             note="Matka Marie Trostové (č. 35); pokřtěna jako Rozálie, později psaná Rosina. Narodila se 7. 6. 1800 na "
                  "statku čp. 13 v Hrdějovicích (písaři v Oselně psali „Hrdějice“) jako dcera sedláka Vavřince "
                  "Kukačky a jeho první ženy Mariany, dcery kováře Josefa Lenze z Oselna. Měla nejméně devět "
                  "sourozenců (1787–1802). Matka zemřela, když jí byly asi tři roky, a otec se v roce 1804 podruhé "
                  "oženil s Marií Annou Krejčovou – proto křest Rosininy dcery 1825 jmenuje jako babičku macechu "
                  "Krejčovou, kdežto křty 1828 a 1831 vlastní matku Lenzovou. Později „z Hrdějic čp. 5“ (1847, 1854, "
                  "1861), jinde „čp. 13“ (1835, 1868). V prosinci 1835 ovdověla a o pár měsíců později porodila "
                  "dceru Kateřinu."),
    19: dict(n="Anna Lišáková", y="* 1869", st="doc",
             f=["* 13. 6. 1869 Oselno čp. 5", "z Oselna čp. 13 (1889)", "postavení: chudší – dcera podruha, žena čeledína", "× 6. 8. 1889 Libníč, František Viktora"],
             r=["usilne_krest_anna_lisakova_1869", "usilne_snatek_frantisek_viktora_anna_lisakova_1889",
                "budejovice_snatek_josef_peterka_anna_viktorova_1924", "budejovice_snatek_jan_viktora_katerina_kantorova_1922", "usilne_snatek_matej_nimbursky_anna_lisakova_1858"],
             note="Matka Anny Viktorové (č. 9). Narodila se 13. 6. 1869 v Oselně čp. 5 jako nemanželská dcera "
                  "Marie Lišákové; kmotry jí byli podruh Matěj Nimburský a jeho žena Anna roz. Lišáková – "
                  "teta, Mariina starší sestra (sňatek 1858) – z téhož domu. Ve 20 letech se vdala za čeledína Františka Viktoru – i on byl nemanželské "
                  "dítě. Sňatek syna Jana (1922) píše „Anna Lišáková, dcera podruha z Voselna“."),
    36: dict(n="otec neuveden", st="unk", f=[], note="František Viktora (č. 18) byl nemanželský – otec není uveden."),
    37: dict(n="Anna Viktorová", y="", st="doc",
             f=[], r=["usilne_snatek_frantisek_viktora_anna_lisakova_1889"],
             note="Matka Františka Viktory (č. 18), svobodná matka; podle jeho sňatku 1889 „Anna, dcera Jakuba "
                  "Viktory, domkáře ve Štěpánově (?) č. 79, a Anny rod. Kátrové (?)“. Nezaměňovat s pravnučkou "
                  "Annou Viktorovou (č. 9, * 1901)."),
    74: dict(n="Jakub Viktora", y="", st="doc",
             f=["domkář (1889)", "postavení: chudší – domkář ve Štěpánově (?) čp. 79"], r=["usilne_snatek_frantisek_viktora_anna_lisakova_1889"],
             note="Dědeček Františka Viktory (č. 18); podle jeho sňatku 1889 domkář ve Štěpánově (?) čp. 79. "
                  "Obec jsme neověřili – snad Štěpánovice u Lišova, odkud byl Františkův křestní list."),
    75: dict(n="Anna Kátrová (?)", y="", st="doc",
             f=[], r=["usilne_snatek_frantisek_viktora_anna_lisakova_1889"],
             note="Babička Františka Viktory (č. 18); podle jeho sňatku 1889 „Anny rod. Kátrové (?) tamtéž č. 24“. "
                  "Příjmení čteno nejistě."),
    38: dict(n="otec neuveden", st="unk", f=[], note="Anna Lišáková (č. 19) byla nemanželská – otec není uveden."),
    39: dict(n="Marie Lišáková", y="* 1851", st="doc",
             f=["* 18. 8. 1851 Oselno čp. 5", "žila v Oselně čp. 5 (1869)"],
             r=["usilne_krest_marie_lisakova_1851", "usilne_krest_anna_lisakova_1869",
                "usilne_snatek_frantisek_viktora_anna_lisakova_1889"],
             note="Matka Anny Lišákové (č. 19), svobodná matka – dceru měla v 17 letech. Narodila se v rodině podruha "
                  "Tomáše Lišáka v Oselně čp. 5. Datum narození 18. 8. 1851 je připsané tužkou i u křtu dcery."),
    78: dict(n="Tomáš Lišák", y="* 1803", st="doc",
             f=["* 21. 12. 1803 Hrdějovice čp. 9 (fara Hosín), pokřtěn týž den", "podruh v Oselně čp. 2 (1837)", "× 7. 11. 1837 Oselno (fara Libníč), Terezie Šandová; ženichovi zapsáno 37 let (podle křtu mu bylo necelých 34)",
                "podruh v Oselně čp. 5 (1851, 1858, 1869)", "postavení: chudší – podruh v Oselně, bez vlastního domu",
                "9. 11. 1858 svolil k sňatku dcery Anny",
                "gramotnost: křížky – 9. 11. 1858 podepsal souhlas se sňatkem dcery Anny třemi křížky"],
             r=["usilne_krest_marie_lisakova_1851", "usilne_krest_anna_lisakova_1869",
                "usilne_snatek_frantisek_viktora_anna_lisakova_1889", "usilne_snatek_tomas_lisak_terezie_sandova_1837", "usilne_snatek_matej_nimbursky_anna_lisakova_1858",
                "hosin_krest_tomas_lisak_1803"],
             note="Otec Marie Lišákové (č. 39); podruh – bez vlastního domu, bydlel a pracoval u sedláků. Syn Šimona "
                  "Lišáka, podruha z Hrdějic, a Marie Pistrové z Lipnice (?). Narodil se 21. 12. 1803 v Hrdějovicích "
                  "čp. 9, kde rodiče bydleli jako podruzi; kmotry mu byli sedlák Jiří Novotný a jeho žena Kateřina, "
                  "stejně jako o rok a půl staršímu bratru Janovi, který zemřel jako kojenec. Při sňatku 7. 11. 1837 "
                  "v Oselně mu písař zapsal 37 let, ve skutečnosti mu bylo necelých 34 – proto jsme křest dlouho hledali "
                  "kolem roku 1800."),
    79: dict(n="Terezie Šandová", y="* 1816", st="doc",
             f=["* 10. 4. 1816 Hůry čp. 20, pokřtěna týž den (fara Libníč)", "bytem v Oselně čp. 5 (1837)", "postavení: chudší – žena podruha (sama ze selského statku Hůry čp. 20)",
                "× 7. 11. 1837 Oselno, Tomáš Lišák; nevěstě zapsáno 22 let"],
             r=["usilne_krest_marie_lisakova_1851", "usilne_krest_anna_lisakova_1869",
                "usilne_snatek_frantisek_viktora_anna_lisakova_1889", "usilne_snatek_tomas_lisak_terezie_sandova_1837", "usilne_snatek_matej_nimbursky_anna_lisakova_1858", "hury_krest_terezie_sandova_1816"],
             note="Matka Marie Lišákové (č. 39); dcera sedláka Jakuba Šandy z Hůr čp. 20 a Rosiny Pelantové (?) "
                  "z Hůr (křest 1816, křty dětí 1848 a 1851). Narodila se 10. 4. 1816 na statku čp. 20, kterému se "
                  "říkalo u Lokabauerů – v křtu stojí „Terezie Šandová neb Lokabauerová“. Selská dcera se provdala za "
                  "podruha. Při sňatku 1837 jí bylo 21 let (zapsáno 22), otec už nežil a jako nezletilá potřebovala "
                  "povolení poručenského úřadu. Zápis sňatku jako matku uvádí Kateřinu roz. Frau…erovou (?) neb "
                  "Nýdovou (?) – nejspíš chyba písaře, viz nejasnosti. Otce Jakuba jí zabil blesk 2. 8. 1820, když "
                  "jí byly čtyři roky. Starší bratr Jan Křtitel (* 1814) si v listopadu 1838 vyzvedl křestní list "
                  "k sňatku."),
    128: dict(n="Jakub Peterka", y="1765 (?) – 1833", st="doc",
              f=["* 20. 7. 1765 Přestavlky (?), syn Jana Peterky a Alžběty – křest pravděpodobný, podle věku při "
                 "sňatku (30) i úmrtí (72) spíš * asi 1761–1762",
                 "× 11. 11. 1792 Přestavlky (fara Prčice), Magdalena Pobišková; ženichovi 30 let, nevěstě 24",
                 "sedlák v Přestavlkách, poddaný panství Mitrovice (1800); syn Jan se narodil v čp. 19",
                 "chalupník (1821, 1832) – Přestavlky čp. 20 (?)",
                 "výminkář (?) v Přestavlkách čp. 20 (1833)",
                 "† 15. (?) 10. 1833 Přestavlky čp. 20, pohřben 17. 10.; 72 (?) let, stářím (?)",
                 "postavení: střední – sedlák, později chalupník"],
              r=["prcice_krest_jakub_peterka_1765", "prcice_snatek_jakub_peterka_magdalena_pobiskova_1792", "prcice_krest_jan_peterka_1800", "prcice_snatek_jan_peterka_frantiska_janouchova_1821", "prcice_krest_frantisek_peterka_1830", "prcice_krest_jakub_peterka_1832", "prcice_umrti_jakub_peterka_1833", "prcice_krest_marie_magdalena_peterkova_1760", "prcice_umrti_jan_peterka_alzbeta_1772"],
              note="Otec Jana Peterky (č. 64). Oženil se 11. 11. 1792 v Prčici s Magdalenou Pobiškovou (Prčice O kn. 11, "
                   "sn. 45; ženich 30 let, nevěsta 24). Při křtu syna Jana 1800 „Peterka Jakub, sedlák, poddaný "
                   "mitrowský“, při Janově sňatku 1821 a křtu vnuka 1832 chalupník. Křest: v Přestavlkách je v letech "
                   "XII/1760 – VII/1765 jediný Jakub Peterka, pokřtěný 20. 7. 1765 jako syn Jana Peterky a Alžběty "
                   "(Prčice N kn. 5, sn. 53) – ztotožnění je pravděpodobné, ne jisté, protože věk 30 při sňatku "
                   "ukazuje spíš na rok 1762 (viz nejasnosti). Roky 1759 – XI/1760 (sn. 27–32) jsme prošli – žádný "
                   "Jakub Peterka tam není, takže v Přestavlkách 1759–1765 zůstává jediný Jakub z roku 1765. Další "
                   "děti Jana a Alžběty: Marie Magdalena (* 9. 6. 1760, sn. 30), Anna (* 24. 5. 1763, sn. 42) "
                   "a Martin (* 28. 10. 1768, sn. 67). Zemřel 15. (?) 10. 1833 v Přestavlkách čp. 20 – na chalupě "
                   "syna Jana – jako výminkář (?), podle zápisu 72 let (Prčice Z kn. 1831–1846, sn. 66). I tento věk "
                   "ukazuje na narození asi 1761; pokud je správný, narodil se snad jinde a křest z roku 1765 patří "
                   "jinému Jakubovi."),
    129: dict(n="Magdalena Pobišková", y="1763 (?) – 1843", st="doc",
              f=["* 13. 8. 1763 (?) Rohov, pokřtěna 14. 8. v Sedlci – dcera Františka Pobiška (?) a Marie Anny "
                 "(pravděpodobný křest; 24 let při sňatku 1792, při úmrtí zapsáno 90 let)", "z Rohova (fara Prčice, 1800)",
                 "× 11. 11. 1792 Přestavlky (fara Prčice), Jakub Peterka",
                 "v křtech vnuků 1830 a 1832 i při úmrtí 1843 zapsaná jako Marie – nejspíš Marie Magdalena",
                 "† 19. 8. 1843 Přestavlky čp. 20, pohřbena 21. 8., vdova po chalupníkovi Jakubu Peterkovi; stářím"],
              r=["prcice_snatek_jakub_peterka_magdalena_pobiskova_1792", "prcice_krest_jan_peterka_1800", "prcice_krest_frantisek_peterka_1830", "prcice_krest_jakub_peterka_1832", "prcice_umrti_marie_peterkova_1843", "prcice_krest_magdalena_pobiskova_1763"],
              note="Matka Jana Peterky (č. 64). Sňatek 1792 a křest syna Jana 1800 („Magdalena rozená Pobiškowa "
                   "z Rohowa“) ji jmenují Magdalena, křty vnuků Františka 1830 a Jakuba 1832 Marie – nejspíš omyl "
                   "pozdějšího písaře (viz nejasnosti). Rohov je ves u Sedlce-Prčice, dnes část Sedlce-Prčice. "
                   "Zemřela 19. 8. 1843 v Přestavlkách čp. 20 jako „Marye, zůstalá wdowa po † Jakubowi Peterkowi, "
                   "chalupníkowi“ (Prčice Z kn. 1831–1846, sn. 75) – i úmrtní zápis ji jmenuje Marie, takže to "
                   "nejspíš byla Marie Magdalena. Věk 90 je proti sňatku 1792 silně nadsazený. Křest v Rohově "
                   "VIII/1765 – VIII/1770 (Prčice N kn. 5, sn. 54–71) nenalezen; jediný Pobišek (?) tam je František "
                   "s Marianou – syn Josef pokřtěn 27. 6. 1767 (sn. 61), příjmení se dá číst i Sobíšek. Týmž rodičům "
                   "(„Franciscus Pobissek et uxor Maria Anna ex pago Rohow“) se 13. 8. 1763 narodila Magdalena, "
                   "pokřtěná 14. 8. v Sedlci (sn. 43) – nejspíš ona; věk při sňatku (24) i při úmrtí (90) je pak "
                   "nepřesný, ale rok 1763 leží mezi nimi. Jméno Marie dostala až v pozdějších zápisech."),
    130: dict(n="Václav Janouch", y="asi 1763 – 1843", st="doc",
              f=["z Mrákotic čp. 8 – tam se narodila dcera Františka (zápis jejího sňatku 1821 má také čp. 8)",
                 "sedlák v Mrákoticích čp. 8 (1797, 1801)",
                 "děti: Jan Nepomuk (* 16. 5. 1797), František (* 8. 4. 1801), Františka (* asi 1803)",
                 "výminkář (?) (1830), sedlák (?) (1832)",
                 "výminkář v Mrákoticích čp. 2, panství Prčice (1856)", "postavení: na výměnku – bývalý hospodář",
                 "† 19. 1. 1843 Mrákotice čp. 2, pohřben 22. 1. v Prčici; sedlák na výminku, 80 let",
                 "na grunt čp. 8 se přiženil – vdova Dorota po sedlákovi Jakubu Wistrkovském († 3. 1. 1795)",
                 "× mezi 1795 a 1797, Dorota Nevařilová (?), vdova Wistrkovská"],
              r=["chysky_snatek_frantisek_peterka_barbora_davidkova_1856", "prcice_snatek_jan_peterka_frantiska_janouchova_1821", "prcice_krest_frantisek_peterka_1830", "prcice_krest_jakub_peterka_1832", "prcice_krest_frantisek_janouch_1801", "prcice_krest_jan_nepomuk_janouch_1797", "prcice_umrti_jakub_wistrkovsky_1795", "prcice_umrti_vaclav_janouch_1843", "prcice_umrti_katerina_janouchova_1760", "prcice_umrti_tomas_janouch_1763"],
              note="Otec Františky Janouchové (č. 65), děd Františka Peterky. Zápis sňatku dcery 20. 11. 1821 "
                   "uvádí Mrákotice čp. 8, kde se Františka podle křtů vnuků 1830 a 1832 i narodila. Výminkář = "
                   "hospodář, který už předal statek a žil na výměnku – v roce 1856 v Mrákoticích čp. 2. Jako sedlák "
                   "v čp. 8 ho uvádějí křty synů Jana Nepomuka 1797 a Františka 1801 (Prčice N kn. 7, sn. 46). Grunt čp. 8 "
                   "předtím držel Jakub Wistrkovský († 3. 1. 1795), první muž Doroty. Sňatek Václava s vdovou 1795–1797 "
                   "v Prčice O kn. 11 (13066) není: oddíl Mrákotice má mezeru II/1792 – XI/1801 a ostatní oddíly farnosti "
                   "(Prčice, Chotětice, Divišovice, Kvašťov, Přestavlky, Rohov) ho za 1794–1797 nemají – snad se oddávali "
                   "jinde (ve farnosti ženicha?). Odkud Václav pocházel, zatím nevíme – podle věku 80 při úmrtí 1843 * asi 1763. "
                   "V Prčici (městě) čp. 19 žil 1798 Jan Janouch s manželkou Magdalenou roz. Schleiferovou (?) (křest syna "
                   "Václava 14. 9. 1798, N kn. 7 sn. 11) – snad příbuzný. Křest Václava v Prčici X/1758 – XII/1770 není "
                   "(N kn. 5, 13060, prošlé celé, 1762–1765 dvakrát). V Mrákoticích ale žila už 1759 rodina Tomáše Janoucha "
                   "(„Janauch“) a Doroty – dcera Kateřina pokřtěna 9. 4. 1759 (sn. 28), další děti Tomáš 1760 a František 1765 "
                   "už z města Prčice (sn. 33, 53), vždy s týmiž kmotry. Václav mohl být jejich syn narozený před 1759 nebo "
                   "jinde; jejich sňatek v Prčici 1752–1759 není. Zemřelí 1759–1770 (sn. 111–133, prošlé celé): z Janouchů "
                   "jen Kateřina († asi 6. 3. 1760 Mrákotice, ¾ roku, „Januach“) a Tomáš ml. († 22. 12. 1763 Prčice, 3 roky, "
                   "„in casa Dominicali“ – rodina bydlela v panském domku); Tomáš st. ani Dorota do konce 1770 v Prčici "
                   "nezemřeli, takže jejich věk a původ z úmrtí zatím nevíme. Dále 23. 1. 1763 Přestavlky † Marie Anna "
                   "„Janauschkowa“, hospodyně, 81 let (sn. 117) a 5.–6. 2. 1767 Prčice † Josef (1½ r.) a Anna (4 týdny), "
                   "děti „Antonii Janaut (?)“ (sn. 127; čtení J/D nejisté, Anna v prčických křtech I/1767 není) – souvislost nejistá."),
    131: dict(n="Dorota Nevařilová", y="1755 – 1831", st="doc",
              f=["* 1/1755 Durdice u Heřmaniček (fara Arnoštovice), pokřtěna 13. 1. 1755; dcera Tomáše Nevařila, sedláka z Durdic čp. 5, a Anny (č. 263); kmotra Dorota Spalenková z Durdic",
                 "1. manžel Jakub Wistrkovský z Mrákotic – oddáni 16. 7. 1776 (Arnoštovice, Durdice čp. 5); sedlák v Mrákoticích čp. 8 († 3. 1. 1795, 42 let); děti mj. Marie, Jan (* 6. 1792, † 22. 12. 1794) a Dorota (* 26. 12. 1794)",
                 "× mezi 1795 a 1797, Václav Janouch – jako vdova; přivdal se na grunt čp. 8 v Mrákoticích",
                 "děti: Jan Nepomuk (* 1797), František (* 1801), Františka (* asi 1803)",
                 "† 19. 7. 1831 Mrákotice čp. 8, pohřbena 21. 7. v Prčici; hospodyně na výminku (?), zapsáno 80 let (podle křtu 76)"],
              r=["prcice_snatek_jan_peterka_frantiska_janouchova_1821", "prcice_krest_frantisek_peterka_1830", "prcice_krest_jakub_peterka_1832", "prcice_krest_frantisek_janouch_1801", "prcice_krest_jan_nepomuk_janouch_1797", "prcice_krest_dorota_wistrkovska_1794", "prcice_umrti_jakub_wistrkovsky_1795", "prcice_umrti_dorota_janouchova_1831", "arnostovice_snatek_jakub_wistrkovsky_dorota_nevarilova_1776", "arnostovice_krest_dorota_nevarilova_1755"],
              note="Matka Františky Janouchové (č. 65). **Sňatek 16. 7. 1776** v oddací knize fary Arnoštovice "
                   "(O kn. 10, fol. 6v, sn. 8; rejstřík sn. 23): Jakub Wistrkovský, sedlák z Mrákotic, a Dorota, dcera "
                   "Tomáše Nevařila, sedláka z Durdic, oba poddaní panství Prčice, místo Durdice čp. 5. Ves „D… / "
                   "Durdiz / Dürdig“ z prčických zápisů jsou tedy Durdice (dnes část Heřmaniček, okr. Benešov), farou "
                   "k Arnoštovicím. Při sňatku dcery 1821 jen „Dorota z Mrákotic“, při křtech "
                   "vnuků Františka 1830 a Jakuba 1832 „Doroty Newařilowy (?) z Mrákotic“. Příjmení potvrzuje křest "
                   "syna Františka 8. 4. 1801: „Dorothea, dcera Jana Newařila (?), sedláka z …“ (odkud, nečteno). "
                   "Křest staršího syna Jana Nepomuka 1797 ji píše „rozená Wistrkowa (?)“ – to je příjmení jejího "
                   "prvního muže: křest dcery Doroty 26. 12. 1794 v Mrákoticích čp. 8 uvádí otce Jakuba Wistrkovského, "
                   "sedláka, a matku „Dorotu Newařilowu z D… (?)“; Jakub zemřel 3. 1. 1795 ve 42 letech (Prčice Z kn. 13, "
                   "sn. 43). Sňatek s Václavem (1795–1797) v O kn. 11 farnosti Prčice není (mezera v oddílu Mrákotice), "
                   "v Arnoštovicích (O kn. 11, oddíl Durdice, 1785–1792) také ne. Křest z roku 1801 jí dává otce „Jana“ "
                   "Nevařila – sňatek 1776 má Tomáše; Jan byl snad bratr, který v Durdicích hospodařil po otci. "
                   "**Křest nalezen:** 13. 1. 1755 (Arnoštovice N kn. 4, sn. 80 vpravo): „Pokřtěno jest dítě Dorota, "
                   "otec Tomáš Newařil, m[atka] Anna, podd[aní] smilkovští“, z Durdic; kmotra Dorota Spalenková "
                   "z Durdic, křtil kaplan František Duchek. Je nejstarším nalezeným dítětem Tomáše a Anny. Při sňatku "
                   "1776 jí bylo 21 let, při úmrtí 1831 76 (zapsáno 80). Syny Jana Nepomuka (1797) a Františka (1801) "
                   "rodila ve 42 a 46 letech – Františka (* asi 1803, tj. ve 48) je proto jako její dcera sporná "
                   "(viz nejasnosti); spíš se narodila dřív, než udává odhad."),
    132: dict(n="Václav Pešek", y="", st="doc",
              f=["šafář na panském dvoře v Kvašťově (fara Chyšky)", "zemřel před únorem 1831",
                 "postavení: střední – panský šafář (správce dvora)"],
              r=["chysky_snatek_martin_pesek_rozarie_fialova_1831", "chysky_krest_barbora_peskova_1832"],
              note="Otec Jana Peška (č. 66) a jeho bratra Martina. Při Martinově sňatku 14. 2. 1831 „† Václav Pešek, "
                   "šafář kvašťovského dvora“, při křtu vnučky Barbory 1832 „† Václav Pešek … ze dvora kvašťovského“. "
                   "Šafář řídil práci na panském dvoře (velkostatku vrchnosti) – čeleď, robotníky a hospodářství; "
                   "Kvašťov je malá ves asi 3 km jihovýchodně od Chyšek (dnes část obce Chyšky). Křest, sňatek "
                   "ani úmrtí zatím nehledány."),
    133: dict(n="Dorota Kolumbová (?)", y="", st="doc",
              f=["× Václav Pešek, šafář v Kvašťově"],
              r=["chysky_snatek_martin_pesek_rozarie_fialova_1831", "chysky_krest_barbora_peskova_1832"],
              note="Matka Jana Peška (č. 66) a Martina Peška. Příjmení čteme při Martinově sňatku 1831 jako "
                   "„Dorota Kolumba (?)“ (nejisté), při křtu vnučky Barbory 1832 je nečitelné."),
    134: dict(n="Jan Jirsa", y="asi 1768–1831", st="doc",
              f=["* asi 1768 Vilasova Lhota (při sňatku 1788 20 let, při úmrtí 1831 65 let)", "zvaný též Kaubík (1788)",
                 "× 3. 2. 1788 Chyšky, Kateřina Mau…ová (?)",
                 "krejčí v Malé Chyšce (Chyšky u Milevska) čp. 30 (1788, 1797, 1800, 1805)",
                 "krejčí, domkář v Malé Chyšce čp. 3 (1808, 1809, 1812)",
                 "děti: Kateřina (* před 1797), Anna (* 1797), Prokop (* 1800), Jan (1805–1809), Matěj (* 1808)",
                 "domkář, krejčí a kostelník v Malé Chyšce čp. 6 (1824, 1830, 1831)",
                 "† 24. 9. 1831 Chyšky (Malá Chyška) čp. 6, 65 let, příčina: otok (?) (čteno nejistě)",
                 "postavení: chudší – vesnický krejčí, domkář a kostelník"],
              r=["chysky_snatek_jan_jirsa_katerina_1788", "chysky_krest_anna_jirsova_1797",
                 "chysky_krest_prokop_jirsa_1800", "chysky_krest_jan_jirsa_1805", "chysky_krest_matej_jirsa_1808",
                 "chysky_krest_anna_novakova_1812",
                 "chysky_umrti_jan_jirsa_1809", "chysky_umrti_anna_jirsova_1812",
                 "chysky_snatek_jan_pesek_anna_jirsova_1824", "chysky_umrti_katerina_jirsova_1830",
                 "chysky_umrti_jan_jirsa_1831", "chysky_krest_barbora_peskova_1832"],
              note="Otec Anny Jirsové (č. 67). Oženil se 3. 2. 1788 ve dvaceti letech jako „Jan Girsa neb Kaubík "
                   "z Vilasovy Lhoty, krejčí“ (Vilasova Lhota je asi 5 km severozápadně od Chyšek); „Kaubík“ bylo "
                   "nejspíš jméno chalupy, odkud pocházel. Při křtu dcery Anny 22. 9. 1797 „Jan Girsa, krejčí z Chyšky“ "
                   "v čp. 30, při jejím sňatku 1824 „Jan (?) Jirsa, domkář a kostelník (?) z Chyšky“. Zemřel "
                   "24. 9. 1831 v Malé Chyšce čp. 6 jako „domkář, krejčí a kostelník“, devět měsíců po ženě Kateřině; "
                   "při křtu vnučky Barbory 1832 ho písař omylem jmenuje „Šimon“."),
    135: dict(n="Kateřina Mau…ová (?)", y="asi 1768–1830", st="doc",
              f=["* asi 1768 (při sňatku 1788 20 let, při úmrtí 1830 63 let)",
                 "z Hory (?) Vladkovy (?) (1788, čteno nejistě)",
                 "× 3. 2. 1788 Chyšky, Jan Jirsa, krejčí",
                 "† 17. 12. 1830 Chyšky (Malá Chyška) čp. 6, 63 let, příčina čtena nejistě (snad vodnatelnost)"],
              r=["chysky_snatek_jan_jirsa_katerina_1788", "chysky_krest_anna_jirsova_1797",
                 "chysky_krest_prokop_jirsa_1800", "chysky_krest_jan_jirsa_1805", "chysky_krest_matej_jirsa_1808",
                 "chysky_snatek_jan_pesek_anna_jirsova_1824", "chysky_umrti_katerina_jirsova_1830",
                 "chysky_krest_barbora_peskova_1832"],
              note="Matka Anny Jirsové (č. 67), žena Jana Jirsy (č. 134). Rodné příjmení čteme pokaždé trochu jinak: při "
                   "sňatku 1788 „Katerzina Mau[ž]owka (?)“, při křtu dcery 1797 „Catharyna Mauč[k]a (?)“, při sňatku "
                   "dcery 1824 „Kateřiny rozený Krau[c]ký (?)“, při křtu vnučky 1832 „Kateřiny Kaucký (?)“, při "
                   "křtech synů 1800, 1805 a 1808 „Naüzrzka / Naüzrtka (?)“ – nejspíš tedy Maucká, Maušková nebo "
                   "podobně; jisté to není."),
    136: dict(n="Josef Kubal", y="", st="doc",
              f=["chalupník v Oselně čp. 11 (1825)", "postavení: střední – chalupník v Oselně čp. 11"],
              r=["usilne_snatek_vojtech_kubal_katerina_nidlova_1825", "usilne_krest_jakub_kubal_1825",
                 "usilne_krest_mariana_kubalova_1827", "usilne_krest_katerina_kubalova_1833"],
              note="Otec Vojtěcha Kubala (č. 68); v zápisech Josef Kubal neb Eliáš (dříve chybně čteno Klier), "
                   "chalupník v Oselně čp. 11. Při křtech vnuček 1827 a 1833 je zapsán jako zesnulý sedlák (?) "
                   "či podruh (?) „z Hůr (?) čp. 12“ – buď v Hůrách nějaký čas hospodařil, nebo jde o chybu písaře. "
                   "Dcera Terezie se 18. 9. 1803 vdala za knížecího šafáře Josefa Novotného z Oselna čp. 11 – ten zápis "
                   "ale jmenuje jejího otce „Jan Kubal, chalupník (výměnkář ?) z Oselna“ (viz Otevřené otázky). "
                   "Terezie zemřela jako vdova v Oselně čp. 11 dne 10. 3. 1849 ve věku 77 let (při sňatku jí bylo 23, "
                   "věky si odporují). Chalupu čp. 11 pak držel její syn Jan Novotný."),
    137: dict(n="Kateřina Nováková", y="", st="doc",
              f=["z Jelma čp. 4"],
              r=["usilne_snatek_vojtech_kubal_katerina_nidlova_1825", "usilne_krest_jakub_kubal_1825",
                 "usilne_krest_mariana_kubalova_1827", "usilne_krest_katerina_kubalova_1833"],
              note="Matka Vojtěcha Kubala (č. 68); „Kateřina rozená Nováková, dcera sedláka (?)“. Odkud byla: sňatek "
                   "syna 1825 píše „z Gelma čp. 4, panství Hluboká“ (ve staré češtině se J psalo jako G – tedy Jelmo), "
                   "křty vnuček 1827 a 1833 shodně „z Jelma čp. 4“; jen křest vnuka 1825 má „z Chlumu (?) čp. 3“. "
                   "Jelmo je ves u Hluboké nad Vltavou, kousek od Libníče."),
    138: dict(n="otec neuveden", st="unk", f=[],
              note="U Kateřiny Nídlové (č. 69) zápisy uvádějí jen matku – otec není znám."),
    139: dict(n="Veronika Nídlová", y="", st="doc",
              f=["podruhyně v Oselně čp. 13 (1825)", "postavení: chudší – podruhyně (na otcově statku Oselno čp. 13)"],
              r=["usilne_snatek_vojtech_kubal_katerina_nidlova_1825", "usilne_krest_jakub_kubal_1825",
                 "usilne_krest_mariana_kubalova_1827", "usilne_krest_katerina_kubalova_1833"],
              note="Matka Kateřiny Nídlové (č. 69); svobodná matka. Dcera sedláka Jiřího Nídla z Oselna čp. 13 "
                   "a Magdaleny z Hluboké (křty vnuček 1827 a 1833) – jméno Veronika je ve čtyřech zápisech."),
    140: dict(n="Matěj Trost", y="asi 1755–1825", st="doc",
              f=["* asi 1755 (při úmrtí 1825 70 let)", "mistr kovářský v Oselně čp. 15", "† 15. 4. 1825 Oselno čp. 15, 70 let, příčina: zapálení (zánět)",
                "postavení: střední – kovářský mistr, kovárna Oselno čp. 15"],
              r=["usilne_krest_marie_trostova_1825", "usilne_umrti_matej_trost_1825", "usilne_krest_rozalie_trostova_1818",
                 "usilne_krest_matej_trost_1828"],
              note="Otec Jakuba Trosta (č. 70); kovářský mistr v Oselně čp. 15, poddaný panství Hluboká. Zemřel "
                   "15. 4. 1825 ve věku 70 let „na zapálení“ – dva měsíce před narozením vnučky Marie, při jejímž křtu "
                   "je už zapsán jako „kovář bývalý“. Měl i dcery Alžbětu (dcera Rozálie 1818) a Kateřinu (asi 1789, "
                   "vdaná 1833 za Františka Kindlmanna z Hosína) – podle jejího sňatku byl kolem roku 1789 kovářem "
                   "„v Chlumu (?) čp. 10“."),
    141: dict(n="Kateřina Schmidtmayerová", y="", st="doc",
              f=["z Českých Budějovic"],
              r=["usilne_krest_marie_trostova_1825", "usilne_krest_rozalie_trostova_1818", "usilne_krest_matej_trost_1828",
                 "usilne_umrti_jakub_trost_1835"],
              note="Matka Jakuba Trosta (č. 70); německé příjmení Schmidtmayer (Schmiedmayer). Křest vnučky Rozálie "
                   "1818 píše jasně „z Českých Budějovic“ a kmotry tam byli budějovičtí měšťané Fidelmannovi; zápis "
                   "o úmrtí syna 1835 má „z Českého Krumlova (?)“ – to čteme nejistě."),
    142: dict(n="Vavřinec Kukačka", y="asi 1757–1822", st="doc",
              f=["* 13. 8. 1757 (tužková poznámka)", "× 1786, Mariana Lenzová z Oselna (1. sňatek; rok podle tužkové poznámky)",
                 "sedlák v Hrdějovicích čp. 13", "× 15. 5. 1804 Libníč, Marie Anna Krejčová (ženich vdovec, 2. sňatek)",
                 "výminkář – statek předal synovi Martinovi (nejpozději 1815)",
                 "† 19. 6. 1822 Hrdějovice čp. 23, 68 (?) let, příčina: zamačkání (?) v kamenném lomu (úraz – neštěstí v lomu)",
                "postavení: zámožný – sedlák, vlastní statek Hrdějovice čp. 13"],
              r=["hosin_krest_martin_kukacka_1787", "hosin_krest_rozalie_kukackova_1800", "hosin_krest_tomas_kukacka_1802",
                 "usilne_snatek_vavrinec_kukacka_marie_anna_krejcova_1804",
                 "usilne_krest_marie_trostova_1825", "usilne_krest_matej_trost_1828", "usilne_krest_vaclav_trost_1831", "hosin_umrti_mariana_kukackova_1804",
                 "hosin_umrti_jakub_kukacka_1810", "hosin_umrti_mariana_kukackova_1815", "hosin_umrti_vavrinec_kukacka_1822",
                 "hosin_krest_marie_anna_kukackova_1805", "hosin_krest_frantiska_romana_kukackova_1806",
                 "hosin_krest_anna_kukackova_1811", "hosin_krest_marianna_kukackova_1813",
                 "hosin_krest_marianna_kukackova_1815", "hosin_krest_matej_kukacka_1818",
                 "hosin_krest_katerina_kukackova_1820"],
              note="Otec Rosiny Kukačkové (č. 71); sedlák v Hrdějovicích čp. 13 (písaři psali „Hrdějice“), fara Hosín. "
                   "Křest dcery Anny 1811 jmenuje jeho otce Jan Čapek (?) a vnuk Matěj je 1818 zapsán jako syn Martina "
                   "„Kukačky vel Čapka“ – rodina tedy nesla dvě jména, Čapek a Kukačka (to nejspíš po statku). "
                   "S druhou ženou Marií Annou Krejčovou měl aspoň tři dcery: Marii Annu (1805), Františku Romanu (1806) "
                   "a Annu (1811). "
                   "S první ženou Marianou, dcerou kováře Josefa Lenze z Oselna, měl v letech 1787–1804 nejméně jedenáct "
                   "dětí: Martina, Jakuba, Matěje, Marianu, Marii Annu, Vojtěcha, Annu, Kateřinu, Rozálii (Rosinu), "
                   "Tomáše († 1803) a Františku († 1804). Kmotry jim byli sousedé Jakub a Mariana Voukovi. Jen v roce "
                   "1794 je zapsán jako „Paupr“ (chudý) v čp. 10. Jaro 1804 bylo pro rodinu kruté: 20. dubna zemřela "
                   "žena Mariana (35 let, souchotiny), 10. května tři týdny stará Františka – a 15. května se Vavřinec "
                   "(45 let, vdovec) v Libníči znovu oženil s Marií Annou Krejčovou z Oselna. Někdo (asi dřívější badatel) k zápisu sňatku připsal tužkou datum narození "
                   "13. 8. 1757, „syn Jana Čapka z Hůr“ a první sňatek 1786 s Marií Lencovou – rok sňatku sedí "
                   "s narozením prvního syna 1787, narození jsme zatím sami neověřili. V prosinci 1810 mu zemřel "
                   "dvacetiletý syn Jakub, voják doma na dovolené. Nejpozději v roce 1815 předal statek čp. 13 nejstaršímu "
                   "synovi Martinovi a odešel na výměnek. Zemřel 19. 6. 1822 jako výminkář v Hrdějovicích čp. 23 – "
                   "zápis má jako příčinu nejspíš „od zamačkání v kamenném lomu“, tedy neštěstí v lomu (čtení nejisté). "
                   "Zápis neuvádí rodiče ani manželku; ztotožňujeme podle jména, vsi, výměnku a věku. Křest vnučky "
                   "1825 ho proto uvádí jen jako „výměnkáře“, křty 1828 a 1831 jako zemřelého."),
    143: dict(n="Mariana Lenzová", y="asi 1769–1804", st="doc",
              f=["* asi 1769 (při úmrtí 1804 35 let)", "z Oselna čp. 8", "× 1786 (?), Vavřinec Kukačka", "† 20. 4. 1804 Hrdějovice čp. 13, 35 let, příčina: souchotiny (tuberkulóza)",
                "postavení: zámožný – selka, žena sedláka na statku Hrdějovice čp. 13"],
              r=["hosin_krest_vojtech_kukacka_1794", "hosin_krest_anna_kukackova_1796", "hosin_krest_rozalie_kukackova_1800",
                 "hosin_krest_tomas_kukacka_1802", "usilne_krest_matej_trost_1828", "usilne_krest_vaclav_trost_1831", "hosin_umrti_mariana_kukackova_1804",
                 "hosin_krest_marianna_kukackova_1813", "hosin_krest_marianna_kukackova_1815",
                 "hosin_krest_matej_kukacka_1818", "hosin_krest_katerina_kukackova_1820"],
              note="Matka Rosiny Kukačkové (č. 71) – podle jejího křtu 1800 „Mariana, dcera Josefa Lenze, kováře "
                   "z Oselna“, podle křtů vnuků 1828 a 1831 „Marianna Lenzová z Oselna čp. 8“. První žena sedláka "
                   "Vavřince Kukačky z Hrdějovic čp. 13 (sňatek asi 1786); porodila mu nejméně jedenáct dětí "
                   "(1787–1804). Zemřela 20. 4. 1804 ve 35 letech na souchotiny, pět dní po křtu nejmladší dcery "
                   "Františky, která ji přežila jen o tři týdny. Vavřinec se 15. 5. 1804 oženil s Marií Annou "
                   "Krejčovou, Rosininou macechou; dřív jsme tu měli Krejčovou jako Rosininu matku podle křtu z roku 1825. "
                   "Křty vnoučat 1813–1820 (děti syna Martina) ji jmenují „Marianna rozená Lenzová z Oselna“, jednou "
                   "„z kovářovské chalupy čp. 8“ – tím je jisté, že Martin byl Rosinin vlastní bratr."),
    286: dict(n="Josef Lenz", y="", st="doc",
              f=["kovář v Oselně čp. 8", "postavení: střední – kovář, kovárna Oselno čp. 8"],
              r=["hosin_krest_anna_kukackova_1796", "hosin_krest_rozalie_kukackova_1800", "hosin_krest_tomas_kukacka_1802", "usilne_krest_matej_trost_1828"],
              note="Otec Mariany Lenzové (č. 143); kovář v Oselně – křty vnoučat v Hrdějovicích 1796–1802 ho uvádějí "
                   "jako „Josefa Lenze, kováře z Oselna“. Čp. 8 podle sňatku jeho syna Jana 1786 (Libníč O kn. 14, sn. 2: "
                   "„Jan Lenz, 24, syn Josefa Lenze, kováře z Oselna čp. 8“) a podle křtů pravnoučat 1828 a 1831. "
                   "Kovárna v Oselně tak byla v rodině dvakrát: u Lenzů v čp. 8 a později u Trostů v čp. 15."),
    278: dict(n="Jiří Nídl", y="", st="doc",
              f=["sedlák v Oselně čp. 13", "postavení: zámožný – sedlák, statek Oselno čp. 13"],
              r=["usilne_krest_mariana_kubalova_1827", "usilne_krest_katerina_kubalova_1833"],
              note="Otec Veroniky Nídlové (č. 139), děd Kateřiny Nídlové (č. 69); sedlák v Oselně čp. 13, v roce 1827 "
                   "už nežil. Známe ho jen z křtů pravnuček 1827 a 1833."),
    279: dict(n="Magdalena (příjmení neuvedeno)", y="", st="doc",
              f=["z Hluboké (?)"],
              r=["usilne_krest_mariana_kubalova_1827", "usilne_krest_katerina_kubalova_1833"],
              note="Matka Veroniky Nídlové (č. 139), manželka sedláka Jiřího Nídla; „Magdalena N. z Hluboké“ – písař "
                   "příjmení nevěděl (N. = neznámé). V roce 1827 už nežila."),
    156: dict(n="Šimon Lišák", y="asi 1775–1825", st="doc",
              f=["* asi 1775 (při úmrtí 1825 50 let)", "podruh v Hrdějovicích čp. 9 (1802–1803)", "podruh v Hrdějovicích čp. 13 (1807–1809)", "podruh v Hrdějovicích čp. 17 (1812)",
                 "podruh v Hrdějovicích čp. 31 (1815–1818)", "„podruh z Hrdějic čp. 34“ (křest vnučky 1851)",
                 "† 8. 1. 1825 Hrdějovice čp. 33 (?), 50 let, příčina: nervová horečka – „Nervenfieber“ (tyfus)",
                "postavení: chudší – podruh, bez vlastního domu (stěhoval se po Hrdějovicích)"],
              r=["usilne_krest_marie_lisakova_1851", "hosin_krest_josef_lisak_1807", "hosin_krest_marianna_lisakova_1809",
                 "hosin_krest_vaclav_lisak_1812", "hosin_krest_katerina_lisakova_1815", "hosin_krest_anna_lisakova_1818",
                 "hosin_umrti_simon_lisak_1825", "hosin_umrti_marianna_lisakova_1832", "hosin_umrti_martin_lisak_1851", "usilne_snatek_tomas_lisak_terezie_sandova_1837",
                 "hosin_krest_jan_lisak_1802", "hosin_umrti_jan_lisak_1802", "hosin_krest_tomas_lisak_1803"],
              note="Otec Tomáše Lišáka (č. 78); celý život podruh v Hrdějovicích (Hrdějice, fara Hosín) – bez vlastního "
                   "domu, bydlel u sedláků a stěhoval se: 1802–1803 v čp. 9 (tam se narodil Tomáš), 1807–1809 na Kukačkově statku čp. 13 (o generace dřív, než se "
                   "Lišákové a Kukačkové spojili sňatkem pravnoučat), 1812 v čp. 17, 1815–1818 v čp. 31. Zemřel "
                   "8. 1. 1825 v padesáti letech na „Nervenfieber“ (tyfus). Příjmení psali kurentem „Lißák“, rejstřík "
                   "knihy zemřelých ho proto opisuje jako „Lipšák“. Číslo domu 34 v křtu vnučky 1851 je jen údaj "
                   "o původu rodiny – Šimon tehdy už 26 let nežil (úmrtí vnuka Martina 1851: „dcery † Šimona Lišáka“). "
                   "Syn Martina Lišáka, podruha z Křenovic (?) na Krumlovském panství, a Marianny Pandlové (?). "
                   "V Hrdějovicích se mu narodili Jan Křtitel (21. 6. 1802, † 2. 9. 1802), Tomáš, náš předek "
                   "(21. 12. 1803), Josef (1807), Marianna (1809), Václav (1812), Kateřina (1815) a Anna (1818). "
                   "Sňatek s Mariannou Pistrovou byl tedy nejpozději 1801 – v Hosíně 1785–1824 není."),
    157: dict(n="Marie Pistrová", y="† 1832", st="doc",
              f=["z Lipnice (?) čp. 8", "† 23. 11. 1832 Hrdějovice čp. 7, vdova po podruhovi, příčina: zapálení střev (?) (zánět střev)",
                "postavení: chudší – žena podruha, bez vlastního domu"],
              r=["usilne_krest_marie_lisakova_1851", "hosin_krest_josef_lisak_1807", "hosin_krest_marianna_lisakova_1809",
                 "hosin_krest_vaclav_lisak_1812", "hosin_krest_katerina_lisakova_1815", "hosin_krest_anna_lisakova_1818",
                 "hosin_umrti_marianna_lisakova_1832", "usilne_snatek_tomas_lisak_terezie_sandova_1837",
                 "hosin_krest_jan_lisak_1802", "hosin_krest_tomas_lisak_1803"],
              note="Matka Tomáše Lišáka (č. 78); v Hrdějovicích „Marianna, dcera Vojtěcha Pistra“ (1802–1818), 1851 "
                   "„Marye Pistrů z Lipnice (?)“. Příjmení Pistr je teď jisté, ves Lipnice čteme pořád nejistě. "
                   "Dcera Vojtěcha Pistra, bývalého sedláka z čp. 8, a Doroty Wilhelmové (?). Ovdověla v lednu 1825 "
                   "a zemřela 23. 11. 1832 v Hrdějovicích čp. 7 jako „vdova po † Šimonu Lišákovi, bývalém podruhu“; "
                   "věk je zapsán „20“, což je zjevně chyba – bylo jí asi kolem padesáti."),
    312: dict(n="Martin Lišák", y="† před 1819", st="doc",
              f=["podruh v Hrdějovicích (1800)", "postavení: chudší – podruh, bez vlastního domu",
                 "1. žena Marianna † 11. 10. 1806 Hrdějovice, 69 let",
                 "× 7. 7. 1807 Hosín, Marianna Zoubková, dcera † Václava Zoubka, podruha z Hrdějovic čp. 7; ženich vdovec (2. sňatek), podruh v Hrdějovicích čp. 21",
                 "podruh z Krumenic (?) (1812; ves nejistá)",
                 "† asi 1816–1818, ne v Hrdějovicích ani v Křenovicích – 20. 1. 1819 „† Martin Lišák, bývalý podruh ze vsi K…ic (?)“"],
              r=["hosin_krest_vaclav_lisak_1812", "hosin_krest_katerina_lisakova_1815", "hosin_krest_matej_lisak_1800",
                 "hosin_snatek_martin_lisak_marianna_zoubkova_1807", "hosin_umrti_marianna_lisakova_1806",
                 "hosin_umrti_katerina_lisakova_1819"],
              note="Otec Šimona Lišáka (č. 156); známe ho z křtů vnoučat v Hrdějovicích od roku 1812 (farář tehdy "
                   "začal psát prarodiče) a z křtu nemanželského vnuka Matěje 1800, kde je „podruh z Hrdějic“ – v "
                   "Hrdějovicích tedy žil už roku 1800. Jeho první žena Marianna zemřela 11. 10. 1806 v 69 letech. "
                   "7. 7. 1807 se jako vdovec, podruh z čp. 21, znovu oženil s osmadvacetiletou Mariannou Zoubkovou; "
                   "jeho věk čteme 45 (?), ale první číslice je nejistá – k otci Šimona (* asi 1775) a k věku první "
                   "ženy líp sedí 65 (* asi 1742). Z druhého manželství měl dceru Kateřinu (* asi 1816), která zemřela "
                   "20. 1. 1819 v Hrdějovicích jako „dcera po † Martinovi Lišákovi, bývalém podruhu ze vsi K…ic (?)“ – "
                   "Martin tedy zemřel mezi asi 1816 a lednem 1819, a to mimo Hrdějovice (kniha zemřelých Hrdějovic "
                   "1807–1824 ho nemá). Původ: ve křtech vnoučat 1812 a 1815 „podruh z Křenovic (?), panství "
                   "Krumlovské“, 1819 ves čteme dřív Komařic (?) či Krumanic (?), při novém čtení také Křenovic (?). "
                   "V Křenovicích (fara Dubné) ale Lišákové nejsou ani v knize narozených 1784–1819, ani v knize "
                   "zemřelých 1784–1879 (zápisy 1815–1819 i rejstřík, prošlo 6. 12. 2026) – Martin tedy zemřel jinde. "
                   "Nové čtení 7. 12. 2026 ve zvětšení: křest 1812 „Martina Lišáka, podruha z Kr-umenic (?)“, křest 1818 "
                   "„bývalého podruha ze vsi Kr(e)ma-nic (?)“, úmrtí 1819 „ze vsi Krumanic (?)“ – slovo nemá dlouhé "
                   "ž/ř, takže Křenovice ani Komařice to nejspíš nejsou; ves s takovým jménem jsme zatím nenašli. "
                   "„Panství Krumlovské“ v obou křtech patří spíš k rodišti jeho první ženy Marianny (1818 „rozené ze "
                   "vsi Svinin (?), Krumlovského panství“)."),
    313: dict(n="Marianna Pandlová (?)", y="asi 1737–1806", st="doc",
              f=["* asi 1737 (při úmrtí 1806 69 let) – ztotožnění s úmrtím pravděpodobné", "ze Svin… (?), Krumlovské panství",
                 "† 11. 10. 1806 Hrdějovice čp. 30 (?), 69 let, příčina: krvotok (krvácení) – „Marianna, manželka Martina Lišáka, podruha z Hrdějic“"],
              r=["hosin_krest_vaclav_lisak_1812", "hosin_krest_katerina_lisakova_1815", "hosin_umrti_marianna_lisakova_1806"],
              note="Matka Šimona Lišáka (č. 156); „Marianna rozená Pandlová (Pántlová ?)“ – příjmení i ves čteme "
                   "nejistě (Svin… – možná Svinná, nebo Trhové Sviny). 11. 10. 1806 zemřela v Hrdějovicích Marianna, "
                   "manželka podruha Martina Lišáka, v 69 letech na krvácení; Martin se pak 1807 oženil jako vdovec. "
                   "Rodné příjmení zápis neuvádí, ale jiná Martinova žena před rokem 1807 známá není, proto ji s ním "
                   "spojujeme (pravděpodobné)."),
    314: dict(n="Vojtěch Pistr", y="", st="doc",
              f=["bývalý sedlák čp. 8, Lipnice (?) (1812)", "postavení: zámožný – sedlák čp. 8 v Lipnici (?), roku 1812 už „bývalý“"],
              r=["hosin_krest_josef_lisak_1807", "hosin_krest_vaclav_lisak_1812", "hosin_krest_katerina_lisakova_1815",
                 "hosin_krest_anna_lisakova_1818", "hosin_krest_jan_lisak_1802", "hosin_krest_tomas_lisak_1803"],
              note="Otec Marie Pistrové (č. 157); v roce 1812 „bývalý sedlák“ z čp. 8 – statek už tedy nedržel (předal ho, "
                   "nebo o něj přišel). Ve křtech vnuků 1802 a 1803 je u jeho jména značka, kterou čteme jako „†“ (?) – "
                   "„bývalý“ by pak znamenalo „zesnulý“. Příjmení tam písař psal „Pfistr“ (?). Ves čteme jako Lipnice "
                   "(Lipnin ?), jistá není."),
    315: dict(n="Dorota Wilhelmová (?)", y="", st="doc",
              f=["ze Zaloge (?), Krumlovské panství"],
              r=["hosin_krest_vaclav_lisak_1812", "hosin_krest_katerina_lisakova_1815"],
              note="Matka Marie Pistrové (č. 157); „Dorota rozená Wilhelmová (?) ze Zaloge (?)“ – příjmení i ves čteme "
                   "nejistě. Stopa: v únoru 1817 zemřela v Křenovicích čp. 1 (fara Dubné) „Dorothea Wilhelmin“, 80 let "
                   "(* asi 1737) – manžel v zápisu není, proto ji s naší Dorotou zatím nespojujeme."),
    158: dict(n="Jakub Šanda", y="1797–1820", st="doc",
              f=["* 2. 5. 1797 Hůry čp. 28 (fara Libníč), syn sedláka Martina Šandy a Terezie Kašparové (?)",
                 "× 1. 3. 1813 Hůry, Rosina Pelantová; ženichovi 16 let (ve skutečnosti 15 let a 10 měsíců)",
                 "sedlák v Hůrách čp. 20 (statek „u Lokabauerů“, 1814, 1816)",
                 "postavení: zámožný – sedlák, statek „u Lokabauerů“ Hůry čp. 20",
                 "† 2. 8. 1820 Hůry čp. 20, 24 let, zabit bleskem (zapsán jako „Jakub Lokabauer, sedlák“, „recte Ssanda“)"],
              r=["usilne_krest_marie_lisakova_1851", "usilne_snatek_tomas_lisak_terezie_sandova_1837", "hury_krest_terezie_sandova_1816",
                 "hury_krest_jakub_sanda_1797", "hury_snatek_jakub_sanda_rozina_pelantova_1813",
                 "hury_krest_jan_krtitel_sanda_1814", "hury_umrti_jakub_sanda_1820",
                 "hury_krest_anna_sandova_1818", "hury_krest_marie_sandova_1821"],
              note="Otec Terezie Šandové (č. 79). Narodil se 2. 5. 1797 v Hůrách čp. 28 sedlákovi Martinu Šandovi; "
                   "oženil se 1. 3. 1813 jako šestnáctiletý (přesně 15 let a 10 měsíců) s Rozinou Pelantovou z Hůr "
                   "čp. 9, o několik let starší. Nejpozději v červnu 1814 už hospodařil jako sedlák na statku čp. 20, "
                   "kterému se říkalo u Lokabauerů – proto ho farář psal „Jakub Šanda neb Lokabauer“ a při úmrtí jen "
                   "„Jakub Lokabauer“ s poznámkou „recte Ssanda“ (správně Šanda); otec Martin s ním žil jako výminkář "
                   "a zemřel 1814. Děti: Jan Křtitel (* 5. 6. 1814), Terezie (* 10. 4. 1816), Anna (* 25. 7. 1818) "
                   "a Marie (* 10. 1. 1821, pět měsíců po jeho smrti). 2. 8. 1820 ho ve 23 letech zabil blesk – týž den a ve stejném domě zahynul bleskem i "
                   "šestiletý Jan, syn Marianny Lokabauerové, selky. Měsíc úmrtí je v kurentu nejistý, tužkový "
                   "přípisek u křtu píše 2/VIII."),
    316: dict(n="Martin Šanda", y="asi 1767 – 1814", st="doc",
              f=["* asi 1767 (při úmrtí 1814 47 let; při sňatku 1794 zapsáno 25 let)", "syn Melichara Šandy z Hůr (č. 632)",
                 "× 3. 3. 1794 Hůry, Terezie Kašparová (č. 317); ženichovi 25 let, dům čp. 28",
                 "sedlák v Hůrách čp. 28 (1797, 1813)",
                 "výminkář v Hůrách čp. 20 u syna Jakuba (červen 1814)",
                 "† 19. 6. 1814 Hůry čp. 20, výminkář, 47 let"],
              r=["hury_krest_terezie_sandova_1816", "hury_krest_jakub_sanda_1797", "hury_snatek_jakub_sanda_rozina_pelantova_1813",
                 "hury_krest_jan_krtitel_sanda_1814", "hury_umrti_martin_sanda_1814",
                 "hury_snatek_martin_sanda_terezie_kasparova_1794", "hury_krest_anna_sandova_1818"],
              note="Otec Jakuba Šandy (č. 158). Oženil se 3. 3. 1794 v Hůrách jako „syn Melichara Šandy z Hůry“ "
                   "(25 let) s dvacetiletou Terezií, dcerou Františka Kašpara; svědkem byl mj. Jakub Lokabauer. "
                   "V roce 1797 sedlák v Hůrách čp. 28, kde se mu narodil syn Jakub; "
                   "ještě při Jakubově sňatku 1. 3. 1813 „sedlák ze vsi Hůr“. V červnu 1814 už žil jako výminkář "
                   "u syna na statku čp. 20 („u Lokabauerů“) a 19. 6. 1814 tam zemřel, 47 let (→ * asi 1767); nemoc "
                   "čteme nejistě. Na statku čp. 20 zemřel 9. 2. 1814 „Jakub Lokabauer (?), sedlák“, 56 let – "
                   "snad předchozí hospodář, po němž statek převzali Šandovi (stopa)."),
    317: dict(n="Terezie Kašparová", y="* asi 1774", st="doc",
              f=["* asi 1774 (20 let při sňatku 1794)", "dcera Františka Kašpara z Hůr čp. 7, panství Hlubocké (sňatek 1794, křest syna Jakuba 1797)",
                 "× 3. 3. 1794 Hůry, Martin Šanda; nevěstě 20 let",
                 "manželka sedláka Martina Šandy (č. 316)"],
              r=["hury_krest_jakub_sanda_1797", "hury_snatek_jakub_sanda_rozina_pelantova_1813",
                 "hury_snatek_martin_sanda_terezie_kasparova_1794", "hury_krest_anna_sandova_1818"],
              note="Matka Jakuba Šandy (č. 158). Sňatek 3. 3. 1794: „Terezie, dcera Františka Kašpara z Hůry“, "
                   "20 let; křest syna 1797: „Terezie, dcera Františka Kašpara z Hůr N. 7“; sňatek syna 1813: „matky "
                   "Terezie rozené Kašparové ze vsi Hůr“. Křest vnučky Anny 1818 píše „Terezie rozené Za…rové (?) "
                   "z Hůr No. 7“ – dům sedí, příjmení nejspíš špatně čtené nebo zapsané. Kdy zemřela, zatím nevíme."),
    632: dict(n="Melichar Šanda", y="† 1817", st="doc",
              f=["z Hůr (fara Libníč), panství Hlubocké", "otec Martina Šandy (sňatek 1794)",
                 "† 27. 8. 1817 Hůry čp. 28, výminkář; zapsáno 105 let (→ * asi 1712, věk nejspíš nadsazený)"],
              r=["hury_snatek_martin_sanda_terezie_kasparova_1794", "hury_umrti_melichar_sanda_1817"],
              note="Otec Martina Šandy (č. 316) – sňatek syna 3. 3. 1794: „Martin, syn Melychara Šandy z Hůry“. Zemřel "
                   "27. 8. 1817 na výměnku v Hůrách čp. 28, v domě, kde hospodařil syn Martin a kde se 1797 narodil "
                   "vnuk Jakub. Syna Martina († 1814) přežil o tři roky. Farář mu zapsal 105 let; u velmi starých lidí "
                   "se věk často jen odhadoval, ale i tak se dožil vysokého věku."),
    634: dict(n="František Kašpar", y="", st="doc",
              f=["z Hůr čp. 7, panství Hlubocké (1797)", "otec Terezie Kašparové (sňatek 1794)"],
              r=["hury_snatek_martin_sanda_terezie_kasparova_1794", "hury_krest_jakub_sanda_1797"],
              note="Otec Terezie Kašparové (č. 317); ze sňatku dcery 1794 („dcera Františka Kašpara z Hůry“) a křtu "
                   "vnuka Jakuba 1797 („z Hůr N. 7“)."),
    318: dict(n="Matouš Pelanta (?)", y="", st="doc",
              f=["sedlák z Hůr, s přízviskem statku „Langen…bauer“ (?)", "dcera Rozina se 1813 vdávala z Hůr čp. 9",
                 "sedlák z Hůr čp. 3 (sňatek dcery 1836, už nežil)"],
              r=["hury_krest_terezie_sandova_1816", "hury_snatek_jakub_sanda_rozina_pelantova_1813",
                 "hury_krest_jan_krtitel_sanda_1814", "hury_krest_anna_sandova_1818", "hury_krest_marie_sandova_1821",
                 "hury_snatek_antonin_simonek_rozina_sandova_1836"],
              note="Otec Rosiny Pelantové (č. 159). Křestní jméno je jisté – „Matauš“, starým pravopisem Matouš (všechny "
                   "zápisy kromě křtu 1816, kde stojí Matěj). Příjmení se v zápisech liší: sňatek 1813 (znovu čteno ve "
                   "zvětšení) „Matauše Pe-lanty Langen…bauera (?)“, křty 1814 a 1816 „Pelanty (?)“, křest 1818 "
                   "„Matauše Fau-zara (?), sedláka z Hůr No. 1 (?)“, křest 1821 přeškrtnuté slovo a „…bauer“, sňatek "
                   "1836 „† Mattauše Pubaly (?) Welanty (?), sedláka z Hůr No. 3“. V hůrském rejstříku křtů 1785–1829 "
                   "žádný Pelanta není, zato velká rodina Pauzarů (= Fauzar) a Walentů; 1868 zemřela vdova po „Martinu "
                   "Pouzarovi vulgo Valentovi“. Nejspíš tedy Matouš Pouzar řečený Valenta (dvě jména – příjmení a jméno "
                   "statku, jako Šandovi „neb Lokabauer“) a „Pelanta“ je špatně čtené „Walenta“ – zatím neověřeno, "
                   "viz nejasnosti."),
    319: dict(n="Marianna Novotná (?)", y="", st="doc",
              f=["z Libníče (?) („ze vsi Libnice“), panství Hlubocké (1813, 1814)", "zemřela před listopadem 1836"],
              r=["hury_krest_terezie_sandova_1816", "hury_snatek_jakub_sanda_rozina_pelantova_1813",
                 "hury_krest_jan_krtitel_sanda_1814", "hury_krest_anna_sandova_1818", "hury_krest_marie_sandova_1821",
                 "hury_snatek_antonin_simonek_rozina_sandova_1836"],
              note="Matka Rosiny Pelantové (č. 159). Sňatek dcery 1813 „Marianny Anny rozené Novotné ze vsi Libnice“ "
                   "(znovu čteno ve zvětšení), křest vnuka 1814 „Mariany rozené Novotny ze vsi Libnice“ – „Libnice“ "
                   "je nejspíš Libníč. Jiné zápisy ji jmenují jinak: 1816 „Ulow…ová (?)“, 1818 „Marie rozená "
                   "Walentová (?) z Hůr No. 3“, 1821 „L…ová (?)“, 1836 „† Marianna rozená Zelenka (?) z Hůr No. 3 (?)“. "
                   "Novotná stojí ve dvou nejpodrobnějších zápisech, proto ji vedeme; jisté to není (viz nejasnosti)."),
    159: dict(n="Rosina Pelantová", y="asi 1791 – 1868", st="doc",
              f=["* asi 1791 (22 let při sňatku 1813; tužkou připsáno * 19. 1. 1788 – v hůrské knize křtů ten den nikdo takový není)",
                 "z Hůr čp. 9 (1813); rodný dům otce Hůry čp. 3 (1836, 1848, 1851)",
                 "dcera Matouše (?) Pelanty z Hůr a Marianny Novotné (?)",
                 "× 1. 3. 1813 Hůry, Jakub Šanda; nevěstě 22 let",
                 "postavení: zámožný – selka, žena sedláka Jakuba Šandy (Hůry čp. 20)",
                 "ovdověla 2. 8. 1820 (muže zabil blesk), dcera Marie se narodila 10. 1. 1821 po otcově smrti",
                 "× 7. 11. 1836 Hůry, Řehoř Šimeček, vdovec z Lipí čp. 23, 53 let; nevěsta vdova (2. sňatek), 45 let",
                 "† 7. 9. 1868 Hůry, čp. 6, jako „Rozálie, výminkářka na chalupě Šandově, vdova po Řehořovi Šimečkovi“, "
                 "76 let, souchotiny; pohřbena v Libníči"],
              r=["usilne_krest_marie_lisakova_1851", "usilne_krest_jakub_lisak_1848", "hury_krest_terezie_sandova_1816",
                 "hury_snatek_jakub_sanda_rozina_pelantova_1813", "hury_krest_jan_krtitel_sanda_1814", "hury_umrti_jakub_sanda_1820",
                 "hury_krest_anna_sandova_1818", "hury_krest_marie_sandova_1821", "hury_snatek_antonin_simonek_rozina_sandova_1836",
                 "hury_umrti_rozalie_simeckova_1868"],
              note="Matka Terezie Šandové (č. 79). Vdávala se 1. 3. 1813 z Hůr čp. 9 za šestnáctiletého Jakuba Šandu; "
                   "zapsáno 22 let, při druhém sňatku 1836 45 let → narozena asi 1790/91 (tužkové datum 19. 1. 1788 "
                   "v knize křtů Hůr nesedí). S Jakubem měla nejméně čtyři děti na statku čp. 20 „u Lokabauerů“: Jana "
                   "Křtitele (1814), Terezii (1816), Annu (1818) a Marii (1821). 2. 8. 1820 jí blesk zabil muže; "
                   "nejmladší dcera Marie se narodila až pět měsíců po jeho smrti. Hospodařila jako vdova a 7. 11. 1836 "
                   "se ve 45 letech znovu vdala za třiapadesátiletého vdovce Řehoře Šimečka z Lipí (jméno zprvu čteno "
                   "„Antonín Šimonek“), který přišel na její statek čp. 20 a později žil jako podruh v čp. 31. Křty "
                   "vnoučat 1848 a 1851 ji jmenují „Rosina Pelantová z Hůr čp. 3“. Zemřela jako vdova po Řehořovi "
                   "7. 9. 1868 v Hůrách čp. 6 na souchotiny, 76 let – „výminkářka na chalupě Šandově“, tedy dožila "
                   "u někoho ze svých dětí Šandových. Zápis ji jmenuje Rozálie; Rozina je domácí podoba téhož jména. "
                   "Příjmení jejích rodičů se v zápisech liší (Pelanta / Fauzar, Novotná / Walentová / Zelenka) – viz "
                   "nejasnosti. Sňatek Terezie 1837 jmenuje jako matku Kateřinu – nejspíš chyba písaře."),
    10: dict(n="Tomáš Bouda", y="* 1905", st="doc",
             f=["* 12. 12. 1905 Velice čp. 39", "pokřtěn 18. 12. 1905 v Nákří", "zedník ve Velici čp. 39 (1928)",
                "× 29. 10. 1928 Zahájí, Anna Ježková",
                "žil ve Velici / Dřítni (dcera Marie se narodila 1930 v Dřítni)"],
             r=["nakri_krest_tomas_bouda_1905", "zahaji_snatek_tomas_bouda_anna_jezkova_1928"],
             note="Otec babičky Marie Boudové (č. 5) – jméno napsal Tomášův otec Stanislav (2. 12. 2026), Tomáš si "
                  "pamatoval, že se možná narodil ve Velici, a jméno manželky Anna Ježková. Všechno potvrdil křest "
                  "v matrice Nákří: narozen ve Velici čp. 39 (dnes část obce Dříteň), poznámka pod jménem: oddán "
                  "29. 10. 1928 s Annou Ježkovou v Zahájí. Zápis sňatku v Zahájí uvádí narození 17. 12. 1905 – platí "
                  "datum z knihy narozených (12. 12.). Že je to otec babičky Marie, stojí na rodinném podání – "
                  "jméno, Velice i manželka sedí; přímý doklad bude zápis narození babičky (MÚ Dříteň)."),
    11: dict(n="Anna Ježková", y="* 1903", st="doc",
             f=["* 27. 2. 1903 Olešník čp. 23", "bydlela v Olešníku čp. 30 (1928)",
                "× 29. 10. 1928 Zahájí, Tomáš Bouda", "zemřela v padesáti a něco letech (podle rodiny)"],
             r=["zahaji_snatek_tomas_bouda_anna_jezkova_1928", "nakri_krest_tomas_bouda_1905"],
             note="Matka babičky Marie Boudové (č. 5) – Tomáš (2. 12. 2026): „možná Anna Ježková, umřela poměrně "
                  "mladá, 5x let, pokud si dobře pamatuji“. Potvrdil to zápis sňatku 29. 10. 1928 v Zahájí: Anna, "
                  "25 let, z Olešníku čp. 30, narozená 27. 2. 1903 v Olešníku čp. 23, dcera dělníka Františka Ježka "
                  "a Marie Kadlecové. Vlastní křest je v knize narozených fary Zahájí od roku 1903 (MÚ Zliv). Věk "
                  "při úmrtí jen podle rodiny."),
    6: dict(n="Jiří Češka", y="1928–2002", st="fam",
            f=["* 17. 5. 1928 Sochovice", "bydlel ve Svučicích, pak v Sochovicích, nakonec v Mirovicích",
               "† 7. 8. 2002 Mirovice"], r=[],
            note="Údaje z rodinného zápisu „Jana Peterková – rodová linie“ (dokumenty/eae25d99-….JPG). "
                 "Rok úmrtí opravil vnuk Tomáš (4. 12. 2026) na 2002 – rodinný zápis má 2001."),
    7: dict(n="Marta Češková", y="1933–2021", st="fam",
            f=["* 15. 12. 1933 Svučice", "† 13. 7. 2021 Volyně"], r=[],
            note="Za svobodna i po sňatku Češková – manžel byl také Češka; podle vnuka Tomáše spolu nebyli příbuzní. "
                 "Údaje z rodinného zápisu dcery Jany. Rozpor: Tomáš ji v rozhovoru nazval Marie a datum úmrtí uvedl "
                 "23. 7. („myslím“) – zápis rodiny má Marta a 13. 7. 2021."),
    12: dict(n="Josef Češka", y="1888 – 60. léta 20. st.", st="doc",
             f=["* 24. 4. 1888 Slavkovice čp. 12", "obuvník (švec) ve Slavkovicích čp. 12 (1912)",
                "× 15. 2. 1912 Mirovice, Anna Krákorová", "9. 11. 1926 přestoupil k církvi československé",
                "bydlel v Sochovicích", "† v 60. letech 20. století"],
             r=["mirovice_krest_anna_krakorova_1892", "mirovice_snatek_josef_ceska_anna_krakorova_1912", "pohori_krest_josef_ceska_1888"],
             note="Křest v matrice Pohoří (Slavkovice čp. 12, nar. 24. 4., pokřtěn 25. 4. 1888), řemeslo podle sňatku 1912. "
                  "Z rodinného zápisu Jany Peterkové, nadpis „Pra .. rodiče "
                  "táty: Sochovice“ – podle roků a místa čteno jako rodiče Jiřího Češky (č. 6); potvrdí až zápis "
                  "narození Jiřího (MÚ Mirovice). Bydliště v Sochovicích a úmrtí v 60. letech jen podle rodiny."),
    13: dict(n="Anna Krákorová", y="1892 – 60. léta 20. st.", st="doc",
             f=["* 22. 4. 1892 Dolní Nerestce čp. 24", "× 15. 2. 1912 Mirovice, Josef Češka",
                "1926 přestoupila k církvi československé", "bydlela v Sochovicích", "† v 60. letech 20. století"],
             r=["mirovice_krest_anna_krakorova_1892", "mirovice_snatek_josef_ceska_anna_krakorova_1912"],
             note="Křest v matrice Mirovice (Dolní Nerestce čp. 24, nar. 22. 4. 1892). Rodinný zápis uvádí 20. 4. 1892 "
                  "a příjmení „Krákorová ?“ – příjmení matrika potvrdila, den narození je podle matriky 22. 4. "
                  "Při sňatku 1912 uvedeno bydliště i místo narození Dolní Nerestce čp. 21 (křest 1892: čp. 24). "
                  "Úmrtí v 60. letech a bydliště Sochovice jen podle rodiny."),
    14: dict(n="Jan Češka", y="1903–1975", st="doc",
             f=["* 30. 4. 1903 Svučice čp. 33", "× 7. 8. 1928 Pohoří, Růžena Balíková", "bydlel ve Svučicích",
                "† 1975 Mirovice"], r=["pohori_snatek_jan_ceska_ruzena_balikova_1928", "pohori_krest_ruzena_balikova_1901"],
             note="Narození a rodiče podle zápisu sňatku 1928 (vlastní křest je v knize narozených 1902–1939 na MÚ "
                  "Mirovice). Úmrtí 1975 v Mirovicích podle rodinného zápisu Jany Peterkové."),
    15: dict(n="Růžena Balíková", y="1901–1970", st="doc",
             f=["* 1. 3. 1901 Svučice čp. 24", "× 7. 8. 1928 Pohoří, Jan Češka", "bydlela ve Svučicích", "† 1970"], r=["pohori_snatek_jan_ceska_ruzena_balikova_1928", "pohori_krest_ruzena_balikova_1901"],
             note="Pokřtěna jako Růžena Anežka. Úmrtí 1970 jen podle rodinného zápisu Jany Peterkové "
                  "(„Růžena Češková, roz. Balíková 1901 – 1970“)."),
    20: dict(n="Josef Bouda", y="1877–1950", st="doc",
             f=["* 8. 3. 1877 Knín čp. 23", "pokřtěn 9. 3. 1877 v Křtěnově", "domkář ve Velici čp. 39 (1905)", "postavení: chudší – domkář ve Velici čp. 39",
                "× 11. 7. 1905 Nákří, Marie Kadlecová", "† 1. 8. 1950 Praha",
                "starší bratr Vojtěch (* 15. 4. 1876 Knín čp. 23, † 12. 6. 1876)"],
             r=["nakri_krest_tomas_bouda_1905", "nakri_snatek_josef_bouda_marie_kadlecova_1905", "krtenov_krest_josef_bouda_1877", "zahaji_snatek_tomas_bouda_anna_jezkova_1928", "krtenov_krest_vojtech_bouda_1876"],
             note="Otec pradědečka Tomáše Boudy (č. 10). Narozen v Kníně čp. 23 (fara Křtěnov u Temelína, tehdy okres "
                  "Týn nad Vltavou); křest v matrice Křtěnov potvrzuje datum ze sňatku 1905. Po otci převzal "
                  "domek ve Velici čp. 39. Úmrtí 1. 8. 1950 v Praze II farář připsal ke křtu podle oznámení "
                  "obvodního národního výboru – proč byl v Praze, zatím nevíme."),
    21: dict(n="Marie Kadlecová", y="* 1879", st="doc",
             f=["* 15. 12. 1879 Zbudov čp. 29", "pokřtěna týž den (fara Nákří)", "× 11. 7. 1905 Nákří, Josef Bouda"],
             r=["nakri_krest_marie_kadlecova_1879", "nakri_krest_tomas_bouda_1905", "nakri_snatek_josef_bouda_marie_kadlecova_1905", "zahaji_snatek_tomas_bouda_anna_jezkova_1928"],
             note="Matka pradědečka Tomáše Boudy (č. 10). Křest 15. 12. 1879 je v knize narozených Nákří kn. 6 na "
                  "fol. 476 (poznámka u sňatku 1905 uváděla list 426). Narodila se ve Zbudově čp. 29, kde otec "
                  "Jakub sloužil jako obecní sluha; po ní tam přišli na svět sourozenci Jakub (1881) a Anna (1883). Starší bratr "
                  "Josef (* 22. 3. 1878 Dívčice) zemřel v srpnu 1879, čtyři měsíce před jejím narozením."),
    22: dict(n="František Ježek", y="* 1877", st="doc",
             f=["* 10. 2. 1877 Olešník čp. 4", "pokřtěn 11. 2. 1877 v Zahájí", "čeledín v Olešníku čp. 14 (1900)", "postavení: chudší – čeledín, později dělník",
                "× 6. 11. 1900 Zahájí, Marie Kadlecová", "dělník v Olešníku čp. 30 (1928)"],
             r=["zahaji_krest_frantisek_jezek_1877", "zahaji_snatek_frantisek_jezek_marie_kadlecova_1900",
                "zahaji_snatek_tomas_bouda_anna_jezkova_1928"],
             note="Otec prababičky Anny Ježkové (č. 11). Narodil se jako nemanželský syn Terezie Ježkové (č. 45) – "
                  "příjmení má po matce, otec v zápisu křtu není. Při sňatku 1900 mu bylo 23, a protože plnoletost "
                  "začínala ve 24 letech, potřeboval povolení okresního soudu v Hluboké (sňatek uvádí narození "
                  "11. 2. – to je den křtu). V roce 1910 mu zemřel syn František (kniha zemřelých Zahájí kn. 13, sn. 181 – tehdy dělník v Olešníku čp. 17)."),
    23: dict(n="Marie Kadlecová", y="* 1878", st="doc",
             f=["* 2. 12. 1878 Dub čp. 47 (okres Volyně)", "pokřtěna týž den v Dubu", "× 6. 11. 1900 Zahájí, František Ježek",
                "rodem z Dubu čp. 47 u Volyně (1910, 1928)"],
             r=["dub_krest_marie_kadlecova_1878", "zahaji_snatek_frantisek_jezek_marie_kadlecova_1900", "zahaji_snatek_tomas_bouda_anna_jezkova_1928"],
             note="Matka prababičky Anny Ježkové (č. 11). Narodila se 2. 12. 1878 v Dubu čp. 47 u Volyně (dnes okres "
                  "Prachatice) v rodině tesaře Vojtěcha Kadlece; křestní list si farář vydal 3. 10. 1900, měsíc před "
                  "její svatbou v Zahájí. S matkou pradědečka Tomáše Boudy (č. 21) má stejné jméno i rok narození, "
                  "ale jde o jinou rodinu – ta byla ze Zbudova."),
    24: dict(n="Václav Češka", y="1828 – po 1888", st="doc",
             f=["* 21. 9. 1828 Svučice čp. 40", "syn Josefa Češky, domkáře ze Svučic čp. 40, a Anny Sedláčkové z Hošovic (křest 1828)",
                "domkář ve Slavkovicích čp. 12 (1857–1888, 1912)", "postavení: chudší – domkář ve Slavkovicích čp. 12",
                "první manželka Barbora Tuháčková z Uzeniček čp. 7, zemřela 24. 3. 1870 na souchotiny",
                "druhá manželka Marie Heverová ze Svučic čp. 23 (sňatek po 1870, zatím nenalezen)"],
             r=["mirovice_snatek_josef_ceska_anna_krakorova_1912", "pohori_krest_josef_ceska_1888",
                "pohori_krest_vaclav_ceska_1857", "pohori_umrti_barbora_ceskova_1870",
                "pohori_snatek_vaclav_ceska_marie_klimova_1888", "pohori_krest_maria_ceskova_1859", "pohori_krest_vaclav_ceska_1862", "pohori_krest_frantisek_ceska_1867", "pohori_krest_vaclav_ceska_1828"],
             note="Otec Josefa Češky (č. 12). Ve Slavkovicích čp. 12 doložen už v roce 1857 (křest syna Václava), kdy "
                  "byl ženatý s Barborou Tuháčkovou (* asi 1827); ta zemřela 1870. Zápis z roku 1857 uvádí stejné "
                  "rodiče jako křest Josefa 1888 – jde o téhož muže. S druhou ženou Marií Heverovou (č. 25) měl syna "
                  "Josefa 1888, kdy mu bylo 59 let. Sňatek s Marií v Pohoří od dubna 1870 do "
                  "listopadu 1888 není (deník ř. 19 a 23). Ve sňatku syna Václava 1888 je před jeho jménem kaňka "
                  "podobná křížku, ale v rejstříku zemřelých fary Pohoří 1859–1901 není (deník ř. 20). "
                  "Křest nalezen v kole 93: narodil se 21. 9. 1828 ve Svučicích čp. 40 (Pohoří N kn. 6, fol. 107, "
                  "snímek 111); sourozenci Marie (* 1826), Anna (* 1831), Josef (* 1821), Jan (č. 56, * 1838) "
                  "a Tomáš."),
    25: dict(n="Marie Heverová", y="", st="doc",
             f=["ze Svučic čp. 23"], r=["mirovice_snatek_josef_ceska_anna_krakorova_1912", "pohori_krest_josef_ceska_1888"],
             note="Matka Josefa Češky; údaje z křtu syna 1888 a jeho sňatku 1912 (v matrikách „Svůdčice“; ve sňatku "
                  "1912 nejdřív čteno „Srudláč“). Dcera Martina Hevery a Marie Štěpánové (sňatek 1837). V rejstříku "
                  "narozených fary Pohoří 1836–1872 není (je tam jen sestra Františka 1852) – narodila se nejspíš "
                  "jinde, snad v Drahenicích odkud byl otec (SOA Praha), nebo ji rejstřík vynechal. Otec Martin "
                  "zemřel 6. 5. 1856 ve Svučicích čp. 44, takže se narodila nejpozději roku 1857."),
    26: dict(n="Václav Krákora", y="* asi 1847", st="doc",
             f=["* asi 1847 (31 let při sňatku 1878)", "× 4. 3. 1878 Mirovice, Anna Vojčková",
                "nádeník v Dolních Nerestcích čp. 20 (1878)",
                "dělník v Dolních Nerestcích čp. 24 (1892)", "domkář v Dolních Nerestcích čp. 21 (1912)",
                "gramotnost: podpis – 1912 vlastnoručně připsal souhlas se sňatkem nezletilé dcery Anny", "postavení: chudší – nádeník, dělník, později domkář"],
             r=["mirovice_snatek_vaclav_krakora_anna_vojckova_1878", "mirovice_krest_anna_krakorova_1892", "mirovice_snatek_josef_ceska_anna_krakorova_1912"],
             note="Otec Anny Krákorové; údaje z jeho sňatku 1878, jejího křtu 1892 a sňatku 1912 (k sňatku nezletilé "
                  "dcery připsal vlastnoruční souhlas). Podle rejstříku fary Mirovice (kn. 23) se v Dolních "
                  "Nerestcích narodili 1880 Jan Krákora (čp. 4 – dům, odkud byla nevěsta), 1881 František a 1885 "
                  "Josef Matěj (oba čp. 24) – nejspíš Annini sourozenci, křty zatím nečteny. Křest samotného Václava "
                  "v rejstříku Mirovic 1845–1848 není (orientačně) – narodil se asi jinde, snad v okolí Kosové "
                  "Hory, odkud byla matka."),
    27: dict(n="Anna Vojčková", y="* asi 1859", st="doc",
             f=["* asi 1859 (18 let při sňatku 1878)", "× 4. 3. 1878 Mirovice, Václav Krákora", "bydlela v Dolních Nerestcích čp. 4 (1878)",
                "dcera † Vojtěcha Vojčka, pobřežného ve Voslově", "z Voslova čp. 1 (1912)"],
             r=["mirovice_snatek_vaclav_krakora_anna_vojckova_1878", "mirovice_krest_anna_krakorova_1892", "mirovice_snatek_josef_ceska_anna_krakorova_1912"],
             note="Matka Anny Krákorové; příjmení a obec potvrdil zápis sňatku dcery 1912 („Anny, rozené Vojčkové "
                  "z Voslova č. 1“) i její vlastní sňatek 1878. Křest 1892 uvádí u jejího otce Voslov čp. 4 (?). "
                  "V Dolních Nerestcích 1858 – 6/1861 se nenarodila (s dokladem) – nejspíš ve Voslově, kde otec "
                  "sloužil jako pobřežný. Voslov je asi Oslov u Vltavy (okres Písek) – zatím neověřeno."),
    28: dict(n="Václav Češka", y="* 1865", st="doc",
             f=["* 29. 4. 1865 Uzeničky čp. 12", "služebný ve dvoře Ostrov čp. 5 (1889)", "vojna: záložník 11. pěšího pluku (1889)",
                "× 28. 10. 1889 Pohoří, Marie Procházková", "domkář ve Svučicích čp. 33 (1928)", "postavení: chudší – služebný na panském dvoře, později domkář"],
             r=["cernivsko_krest_vaclav_ceska_1865", "pohori_snatek_vaclav_ceska_marie_prochazkova_1889", "pohori_snatek_jan_ceska_ruzena_balikova_1928"],
             note="Otec Jana Češky ze Svučic (č. 14). Narodil se 29. 4. 1865 v Uzeničkách (fara Černívsko, okres "
                  "Březnice), kde jeho otec Jan sloužil; matka Marie byla dcerou ševce Matěje Maňásky z Uzeniček čp. 19. "
                  "Při sňatku 1889 mu bylo 24 let; sloužil na panském dvoře Ostrov (okres Blatná) jako jeho otec Jan, "
                  "který měl domovské právo ve Svučicích čp. 40 – v domě Josefa Češky (č. 48) z druhé větve. Za svědka "
                  "mu šel Tomáš Češka z Vejšic, syn tohoto Josefa. Jan se podle křtu 1838 narodil Josefovi a Anně "
                  "Sedláčkové v čp. 40 – obě větve Češků jsou tedy příbuzné (Jan a Václav, č. 24, byli bratři). Po "
                  "svatbě se usadil v nevěstině domě čp. 33."),
    29: dict(n="Marie Procházková", y="* asi 1863", st="doc",
             f=["* asi 1863 (při sňatku 1889 26 let, čteno nejistě)", "ze Svučic čp. 33", "× 28. 10. 1889 Pohoří, Václav Češka"],
             r=["pohori_snatek_vaclav_ceska_marie_prochazkova_1889", "pohori_snatek_jan_ceska_ruzena_balikova_1928"],
             note="Matka Jana Češky (č. 14). Dcera domkáře Josefa Procházky ze Svučic čp. 33 a Marie roz. "
                  "Šatavové (?) z Rástel, která v roce 1889 už nežila. Při sňatku jí bylo 26 let (čteno nejistě); "
                  "křestní list jí vydala fara v Hrašticích (?) – název fary čteme nejistě."),
    56: dict(n="Jan Češka", y="* 1838", st="doc",
             f=["* 3. 11. 1838 Svučice čp. 40",
                "syn Josefa Češky, domkáře ve Svučicích čp. 40, a Anny Sedláčkové z Černívska (křest 1838)",
                "× 1. 2. 1864 Černívsko, Marie Maňásková z Uzeniček čp. 19 (ženichovi zapsáno 31 let, správně 25)",
                "služebný v Uzeničkách čp. 6 (1864, 1865)", "služebný ve dvoře Ostrov čp. 5 (1889), domovské právo ve Svučicích čp. 40",
                "postavení: chudší – služebný na panském dvoře"],
             r=["pohori_krest_jan_ceska_1838", "cernivsko_krest_vaclav_ceska_1865", "pohori_snatek_vaclav_ceska_marie_prochazkova_1889", "cernivsko_snatek_jan_ceska_marie_manaskova_1864"],
             note="Otec Václava Češky (č. 28). Narodil se 3. 11. 1838 ve Svučicích čp. 40 Josefu Češkovi a Anně, "
                  "dceři Doroty Sedláčkové z Černívska – tedy stejným rodičům jako Václav Češka (č. 24) z druhé větve, "
                  "takže Jan je jeho bratr a Josef s Annou (č. 48 a 49) jsou v rodokmenu dvakrát. Do čp. 40 měl domovské "
                  "právo ještě v roce 1889. Při křtu syna Václava 1865 v Uzeničkách farář jako Janovu matku zapsal "
                  "„Dorotu roz. Sedláčkovou z Černívska čp. 4“ – nejspíš zaměnil Annu s její matkou Dorotou. Stejně ji "
                  "týž farář (Jakub Wenzl) zapsal už při Janově sňatku s Marií Maňáskovou 1. 2. 1864 v Černívsku "
                  "(O kn. 7, fol. 38, oddíl Uzeničky) – ženich tam byl „služebný v Uzeničkách čp. 6“ a zapsali mu "
                  "31 let místo 25. K sňatku dal povolení c. k. úřad v Březnici."),
    57: dict(n="Marie Maňásková", y="1837", st="doc",
             f=["* 5. 10. 1837 Uzeničky čp. 19 (starší sestra Marie * 8. 1. 1836 zemřela 12. 1. 1836; při sňatku 1864 zapsáno 27 let)", "z Uzeniček čp. 19",
                "× 1. 2. 1864 Černívsko, Jan Češka, služebný v Uzeničkách čp. 6",
                "dcera Matěje Maňásky, obuvníka z Uzeniček čp. 19, a Kateřiny roz. Řeznohové (křty 1837, 1862, 1863; 1864 čteno Řynoha (?), 1865 „Řyno…pa“)",
                "děti před sňatkem (nemanželské, otec nezapsán): Anna (* 13. 7. 1862, † 19. 8. 1862) a Vojtěch (* 28. 12. 1863, † 19. 4. 1864), oba v Uzeničkách čp. 19"],
             r=["cernivsko_krest_vaclav_ceska_1865", "pohori_snatek_vaclav_ceska_marie_prochazkova_1889", "cernivsko_snatek_jan_ceska_marie_manaskova_1864", "cernivsko_krest_marie_manaskova_1837", "cernivsko_krest_anna_manaskova_1862", "cernivsko_umrti_anna_manaskova_1862", "cernivsko_krest_vojtech_manasek_1863", "cernivsko_umrti_vojtech_manasek_1864"],
             note="Matka Václava Češky (č. 28); podle jeho křtu 1865 a sňatku 1889. Její otec Matěj Maňásek byl "
                  "obuvníkem (ševcem) v Uzeničkách čp. 19; rodné příjmení matky Kateřiny se nedá spolehlivě přečíst. "
                  "Za kmotru synovi šla Anna Maňásková, žena krejčího (?) Vojtěcha Maňásky z Uzeniček čp. 2 – nejspíš příbuzná. "
                  "Křest: Matěj a Kateřina měli dvě dcery Marie – 8. 1. 1836 a 5. 10. 1837 (N kn. 3, fol. 36 a 64); "
                  "starší Marie zemřela 12. 1. 1836 jako pětidenní (Z kn. 10, fol. 45), takže č. 57 je jistě ta "
                  "mladší (1864 jí bylo 26, zapsáno 27; deník ř. 95–96). Před svatbou měla dvě děti, které obě zemřely "
                  "jako kojenci na psotník: Annu (1862) a Vojtěcha, narozeného 28. 12. 1863 – jen pět týdnů před "
                  "sňatkem s Janem Češkou. Otec není zapsán ani u jednoho; zda byl Vojtěchovým otcem Jan, matrika "
                  "neříká. Ve Vojtěchově zápisu úmrtí 1864 je jako Mariina matka omylem uvedena „Marie roz. Zavadil "
                  "ze Škvořetic“ – patří k sousednímu křtu v knize narozených."),
    58: dict(n="Josef Procházka", y="", st="doc",
             f=["domkář ve Svučicích čp. 33 (1889)", "postavení: chudší – domkář ve Svučicích čp. 33"], r=["pohori_snatek_vaclav_ceska_marie_prochazkova_1889"],
             note="Otec Marie Procházkové (č. 29); podle jejího sňatku 1889. Z jeho domu čp. 33 pak byli Češkové "
                  "(Václav 1928, Jan * 1903)."),
    59: dict(n="Marie Šatavová (?)", y="", st="doc",
             f=["selská dcera z Rástel čp. 10"], r=["pohori_snatek_vaclav_ceska_marie_prochazkova_1889"],
             note="Matka Marie Procházkové (č. 29); v roce 1889 už nežila. Příjmení („rodem Šatava“) čteme nejistě. "
                  "„Rástely“ jsou snad Ráztely u Mirovic – nejisté, viz otevřené otázky."),
    30: dict(n="Petr Balík", y="1868 – 1941", st="doc",
             f=["* 29. 6. 1868 Svučice čp. 24", "× 7. 2. 1898 Čimelice, Anna Varhaníková; ženichovi 29 let",
                "chalupník ve Svučicích čp. 24 (1898, 1901, 1928)", "rolník ve Svučicích čp. 24 (1941)",
                "postavení: střední – chalupník ve Svučicích čp. 24",
                "† 21. 8. 1941 Svučice čp. 24, 73 let, příčina: kornatění tepen a stáří (arteriosclerosis, marasmus senilis)",
                "význam: celý život na rodné chalupě ve Svučicích čp. 24, kde byl chalupníkem už jeho otec Tomáš"],
             r=["pohori_snatek_jan_ceska_ruzena_balikova_1928", "pohori_krest_ruzena_balikova_1901",
                "pohori_krest_petr_balik_1868", "cimelice_snatek_petr_balik_anna_varhanikova_1898", "pohori_umrti_petr_balik_1941"],
             note="Otec Růženy Balíkové (č. 15). Narodil se 29. 6. 1868 na chalupě ve Svučicích čp. 24 (Pohoří N kn. 7, "
                  "sn. 311; rejstřík „Balík Petr 311“). 7. 2. 1898 se oženil v Čimelicích, farnosti nevěsty, s Annou "
                  "Varhaníkovou z Rakovic čp. 7; svědkem mu byl Jan Sýkora, rolník ze Svučic čp. 4, odkud pocházela "
                  "jeho babička Kateřina. Zemřel 21. 8. 1941 jako rolník na téže chalupě, 73 let (Pohoří Z kn. 14A, "
                  "sn. 181); datum souhlasí s tužkovým přípiskem u jeho křtu."),
    31: dict(n="Anna Varhaníková", y="* 1877", st="doc",
             f=["* 18. 4. 1877 Rakovice čp. 7 (pokřtěna 19. 4. v Čimelicích)", "z Rakovic čp. 7",
                "× 7. 2. 1898 Čimelice, Petr Balík; nevěstě 20 let"],
             r=["pohori_snatek_jan_ceska_ruzena_balikova_1928", "pohori_krest_ruzena_balikova_1901",
                "cimelice_krest_anna_varhanikova_1877", "cimelice_snatek_petr_balik_anna_varhanikova_1898",
                "pohori_umrti_petr_balik_1941"],
             note="Matka Růženy Balíkové (č. 15). Narodila se 18. 4. 1877 na chalupě v Rakovicích čp. 7, fara Čimelice "
                  "(N kn. 11, sn. 93). Za Petra Balíka se vdávala ve 20 letech, ještě nezletilá – otec Jan k sňatku "
                  "písemně svolil. V srpnu 1941 ovdověla; její úmrtí zatím nehledáno (Pohoří Z kn. 14A končí 1944)."),
    40: dict(n="Tomáš Bouda", y="* 1838", st="doc",
             f=["* 17. 10. 1838 Knín čp. 24 (fara Křtěnov)", "pokřtěn 18. 10. 1838",
                "nájemník v Kníně čp. 23 (1876, 1877)", "sedník a domkář ve Velici čp. 39 (1905)", "postavení: chudší – nájemník, později domkář",
                "v prosinci 1905 výměnkář ve Velici čp. 39"],
             r=["krtenov_krest_tomas_bouda_1838", "nakri_krest_tomas_bouda_1905", "nakri_snatek_josef_bouda_marie_kadlecova_1905", "krtenov_krest_josef_bouda_1877", "krtenov_krest_vojtech_bouda_1876"],
             note="Děd pradědečka Tomáše Boudy – vnuk dostal jméno po něm. Narodil se 17. 10. 1838 v Kníně čp. 24 "
                  "jako syn podruha Václava Boudy a Rozálie rozené Žemličkové (Knín měl do roku 1847 vlastní knihu, "
                  "fara Křtěnov kn. 7). Syn Josef se mu narodil 1877 v Kníně, kde byl Tomáš nájemníkem (bydlel v cizím "
                  "domě) v čp. 23 jako už jeho otec Václav. V roce 1905 rodina žila ve Velici čp. 39, kde měl Tomáš "
                  "vlastní domek a předal ho synovi. Kolo 172: první známé dítě s Kateřinou Marhounovou je syn Vojtěch "
                  "(* 15. 4. 1876 Knín čp. 23, † 12. 6. 1876) – zapsaný jako manželský a bez poznámky o legitimaci, "
                  "takže sňatek byl před dubnem 1876 (v Kočíně 1870–1880 ani podle rejstříku Křtěnova není)."),
    41: dict(n="Kateřina Marhounová", y="* 1846", st="doc",
             f=["* 15. 3. 1846 Kočín čp. 21 (fara Bílá Hůrka)", "pokřtěna 16. 3. 1846",
                "z Kočína čp. 18 (okres Týn nad Vltavou)", "dcera Jana Marhouna, nájemníka v Kočíně čp. 18",
                "sestra Rosina (* 1848 Kočín čp. 21)",
                "sestra Magdalena (* 9. 12. 1850 Kočín čp. 21, † týž den, půl dne stará, na psotník)",
                "bratr Vojtěch (* 20. 4. 1852 Kočín čp. 20)",
                "1905 kmotra vnuka Tomáše", "gramotnost: křížky – 1905 jako kmotra vnuka Tomáše; psát neuměla, podepsala se křížky"],
             r=["bila_hurka_krest_katerina_marhounova_1846",
                "nakri_krest_tomas_bouda_1905", "nakri_snatek_josef_bouda_marie_kadlecova_1905", "krtenov_krest_josef_bouda_1877", "bila_hurka_krest_vojtech_marhoun_1852", "krtenov_krest_vojtech_bouda_1876", "bila_hurka_umrti_magdalena_marhounova_1850"],
             note="Babička pradědečka Tomáše Boudy; v matrikách „Kateřina rozená Marhoun z Kočína č. 18“. Narodila se "
                  "1846 v Kočíně v rodině obecního sluhy (?) – stejně jako její budoucí snacha Marie Kadlecová, vnučka "
                  "obecního sluhy z Malešic. Křestní list si někdo vyžádal 25. 11. 1941 (nejspíš doklad o původu)."),
    42: dict(n="Jakub Kadlec", y="* 1839", st="doc",
             f=["* 20. 7. 1839 Malešice čp. 17 (fara Bílá Hůrka)", "pokřtěn týž den",
                "× 25. 2. 1878 Nákří, Marie Souchová",
                "sluha ve Zbudově čp. 29 (1878, 1879, 1881, 1883), čp. 24 (III/1878, křest syna Josefa), obecní sluha (1905)", "postavení: chudší – obecní sluha",
                "syn Matouše Kadlece, obecního sluhy (1839) a pastýře (1878) v Malešicích čp. 17, a Marie Anny "
                "Ouhledové z Malešic čp. 10",
                "děti: Josef (1878–1879), Marie (* 1879), Jakub (* 1881), Anna (* 1883)"],
             r=["bila_hurka_krest_jakub_kadlec_1839", "nakri_snatek_jakub_kadlec_marie_souchova_1878",
                "nakri_krest_marie_kadlecova_1879", "nakri_krest_jakub_kadlec_1881", "nakri_krest_anna_kadlecova_1883",
                "nakri_krest_tomas_bouda_1905", "nakri_snatek_josef_bouda_marie_kadlecova_1905", "nakri_krest_josef_kadlec_1878", "nakri_umrti_josef_kadlec_1879", "nakri_umrti_marie_kadlecova_1879", "nakri_umrti_matous_kadlec_1868"],
             note="Otec Marie Kadlecové (č. 21). Narodil se 20. 7. 1839 v Malešicích čp. 17 (fara Bílá Hůrka) v rodině "
                  "obecního sluhy – obecními sluhy v Malešicích byli jeho otec Matouš i dědeček Šimon a později jím "
                  "byl i on ve Zbudově, takže služba obci se v rodině držela tři generace. Oženil se až v 38 letech: "
                  "25. 2. 1878 si v Nákří vzal o sedm let mladší Marii Souchovou, kovářovu dceru z Dívčic; v oddacím "
                  "zápisu je jako rok narození uveden 1838 a věk 39 let, farní matrika Bílé Hůrky i její rejstřík ho "
                  "ale mají pod rokem 1839. Ke křtu je připsáno, že si jeho křestní list v letech 1940, 1942 a 1944 "
                  "vyžádali znovu – nejspíš potomci, kteří za protektorátu dokládali svůj původ. Otec Matouš zemřel už "
                  "1868 (nejspíš v Dubenci čp. 4), matka Marie žila u Jakuba ve Zbudově čp. 24 a zemřela tam 13. 2. 1879. "
                  "Prvorozený syn Josef se narodil 22. 3. 1878 v Dívčicích čp. 10 u matčiných rodičů, necelý měsíc po svatbě, "
                  "a zemřel ve Zbudově 19. 8. 1879 na psotník – o čtyři měsíce později se narodila Marie (č. 21)."),
    43: dict(n="Marie Souchová", y="* 1846", st="doc",
             f=["* 2. 10. 1846 Dívčice čp. 7 (fara Nákří)", "pokřtěna týž den",
                "× 25. 2. 1878 Nákří, Jakub Kadlec",
                "z Dívčic čp. 11 (II/1878), čp. 10 (III/1878, 1879–1883)",
                "dcera Václava Souchy, kováře v Dívčicích, a Anny Lakynové (?) z Radomilic"],
             r=["nakri_krest_marie_souchova_1846", "nakri_snatek_jakub_kadlec_marie_souchova_1878",
                "nakri_krest_marie_kadlecova_1879", "nakri_krest_jakub_kadlec_1881", "nakri_krest_anna_kadlecova_1883",
                "nakri_krest_tomas_bouda_1905", "nakri_snatek_josef_bouda_marie_kadlecova_1905", "nakri_krest_josef_kadlec_1878", "nakri_umrti_josef_kadlec_1879"],
             note="Matka Marie Kadlecové (č. 21); v matrikách „Marie rozená Soucha z Dívčic č. 10“. Byla dcerou "
                  "kováře – kovárna v Dívčicích čp. 10 (podle křtů jejích dětí 1879–1883). Prvního syna Josefa porodila "
                  "22. 3. 1878 v rodném domě v Dívčicích čp. 10, necelý měsíc po svatbě; zemřel 19. 8. 1879 (kolo 190)."),
    45: dict(n="Terezie Ježková", y="", st="doc",
             f=["z Olešníku čp. 4", "dcera Johanny Ježkové, podruhyně v Olešníku čp. 4",
                "služka v Olešníku čp. 4 (1875)",
                "děti: Anna (* 1873), Václav (1875), František (* 1877) – všechny v Olešníku čp. 4"],
             r=["zahaji_krest_anna_jezkova_1873", "zahaji_krest_vaclav_jezek_1875", "zahaji_umrti_vaclav_jezek_1875",
                "zahaji_krest_frantisek_jezek_1877", "zahaji_snatek_frantisek_jezek_marie_kadlecova_1900"],
             note="Matka Františka Ježka (č. 22). Byla svobodná služka a otce jejích dětí matrika neuvádí. V domku "
                  "čp. 4 se jí narodily tři děti: Anna 21. 6. 1873 (1897 se vdala za Antonína Ježka), Václav 4. 10. 1875 "
                  "(zemřel jako tříměsíční na psotník) a František 10. 2. 1877. Kmotrou i porodní bábou byla pokaždé "
                  "Terezie Svobodová, vdova po učiteli ze Zahájí. Kdy se Terezie narodila (asi 1845–1855) a kdy "
                  "zemřela, zatím nevíme – v rejstříku zemřelých fary Zahájí 1860–1922 pod jménem Ježková není "
                  "(snad se později vdala nebo odešla jinam)."),
    46: dict(n="Vojtěch Kadlec", y="* 1839", st="doc",
             f=["* 20. 4. 1839 Zvěrkovice čp. 17 (fara Týn nad Vltavou)", "pokřtěn 21. 4. 1839",
                "oddán 26. 7. 1871 (?) – podle poznámky u křtu, místo sňatku neznámé",
                "tesař v Dubu čp. 13 (1873, 1875), v Dubu čp. 47 (1878), tesař v Dubu (1900)",
                "syn Jakuba Kadlece, tesaře ve Zvěrkovicích čp. 17 (1844), později nájemníka z „Vltavo-Týna“ čp. 17, "
                "a Kateřiny Maršíkové ze Zvěrkovic čp. 17"],
             r=["tyn_krest_vojtech_kadlec_1839", "dub_krest_josef_kadlec_1873", "dub_krest_josefa_kadlecova_1875", "dub_krest_marie_kadlecova_1878",
                "zahaji_snatek_frantisek_jezek_marie_kadlecova_1900"],
             note="Otec Marie Kadlecové (č. 23); podle jejího křtu 1878 a sňatku 1900 – nezletilé dceři dal k sňatku "
                  "svolení. Jeho rodiče žili podle křtů dětí v „Vltavo-Týně“ čp. 17 – snad Týn nad Vltavou, čtení "
                  "nejisté. Do Dubu se přiženil (manželka byla dcerou domkáře z Dubu čp. 30). V Dubu se mu narodily "
                  "tři děti: Josef 22. 1. 1873 a Josefa 17. 8. 1875 v čp. 13, Marie 2. 12. 1878 v čp. 47; po roce 1878 "
                  "už v rejstříku fary Dub (do V/1893) další Kadlecovy děti nejsou. Svatbu s Terezií jsme v Dubu "
                  "nenašli (rejstřík oddaných 1784–1887 ani kniha oddaných XI/1869 – II/1873 ji nemají) a není ani "
                  "v rejstříku oddaných fary Týn nad Vltavou 1869–1873. Narodil se 20. 4. 1839 ve Zvěrkovicích čp. 17 "
                  "(dnes část Temelína) v domě dědečka, tesaře Václava Maršíka; „Vltavo-Týn“ a „Jarkovice“ v dubských "
                  "zápisech jsou nejspíš týnská fara a Zvěrkovice. Kmotrem mu byl dědeček Vojtěch Kadlec, půlsedlák "
                  "z Bohunic čp. 19. Pod jménem v křtu je pozdější poznámka „Cop. 18 26/7 71“ (?) – oddán 26. 7. 1871 "
                  "(den a měsíc čteny nejistě). Sňatek ale není v Dubu ani v Týně (kniha oddaných 1869–1896), takže "
                  "se brali jinde – nejspíš tam, kde Terezie nebo Vojtěch tehdy sloužili či pracovali. Syn Josef "
                  "(leden 1873) je zapsán jako manželský."),
    47: dict(n="Terezie Valhodová", y="* 1848", st="doc",
             f=["* 16. 1. 1848 Dub čp. 30", "pokřtěna týž den v Dubu",
                "dcera Jakuba Valhody, zedníka (?) z Chotovin, později domkáře v Dubu čp. 30, a Marie Květoňové z Dubu čp. 30"],
             r=["dub_krest_terezie_valhodova_1848", "dub_krest_josef_kadlec_1873", "dub_krest_josefa_kadlecova_1875",
                "dub_krest_marie_kadlecova_1878", "zahaji_snatek_frantisek_jezek_marie_kadlecova_1900"],
             note="Matka Marie Kadlecové (č. 23). Narodila se 16. 1. 1848 v Dubu čp. 30 – v domě, který patřil jejímu "
                  "dědečkovi Štěpánovi (?) Květoňovi; otec Jakub Valhoda sem přišel z Chotovin u Tábora. Rodné příjmení "
                  "Valhodová je zřetelně v křtech dětí 1873–1878; ve sňatku dcery 1900 bylo čteno nejistě „Valvodová“. "
                  "S tesařem Vojtěchem Kadlecem měla v Dubu děti Josefa (1873), Josefu (1875) a Marii (1878); podle "
                  "poznámky u Vojtěchova křtu se brali asi 26. 7. 1871, svatbu jsme ale v Dubu ani v Týně nenašli. V rejstříku narozených fary jsou další Valhodovi – z Dubu čp. 30 Jan "
                  "Křtitel (14. 6. 1836), Rozálie (2. 5. 1838) a František (16. 8. 1846), z Dubu bez čísla Josefa "
                  "(25. 4. 1841), Martin (10. 11. 1850), Václav (1852) a Václav (1859) – nejspíš její sourozenci, "
                  "zápisy jsme zatím nečetli (Václav 1859 by byl už z otcova druhého manželství, pokud je jeho). "
                  "Matka jí zemřela na tyfus 9. 3. 1852, když jí byly čtyři roky; otec se 1853 znovu oženil "
                  "a rodina se přestěhovala do domku čp. 13, kde pak bydlela i Terezie s Vojtěchem Kadlecem."),
    80: dict(n="Václav Bouda", y="", st="doc",
             f=["domkář (?) v Kníně čp. 24 (1831)", "podruh v Kníně čp. 24 (1838)",
                "nájemník v Kníně čp. 23 (1876, 1877)", "postavení: chudší – podruh",
                "syn Matěje Boudy, chalupníka z Knína, a Anny rozené Černé (?) z Týna",
                "děti v Kníně čp. 24: Kateřina (* 10. 10. 1831), Antonín (* 11. 8. 1834), Jakub (* 17. 7. 1837), "
                "Tomáš (* 17. 10. 1838)"],
             r=["krtenov_krest_tomas_bouda_1838", "krtenov_krest_josef_bouda_1877", "krtenov_krest_katerina_boudova_1831", "krtenov_krest_antonin_bouda_1834", "krtenov_krest_vojtech_bouda_1876"],
             note="Otec Tomáše Boudy (č. 40); podle křtu syna Tomáše 1838 a vnuka Josefa 1877. Byl podruh – bydlel "
                  "v cizím domě (Knín čp. 24, později čp. 23) a živil se prací pro druhé. Jeho otec Matěj byl "
                  "chalupník v Kníně. Děti mu podle rejstříku fary Křtěnov přicházely na svět od roku 1831, sňatek "
                  "s Rozálií Žemličkovou tedy bude asi z let 1829–1831 – v knize oddaných Knína 1824–1837 není "
                  "(ani v rejstříku oddaných fary Křtěnov 1788–1857) a není ani v rejstříku ženichů Týna nad "
                  "Vltavou 1818–1840, kam patřily nevěstiny Koloděje (kolodějský oddíl let 1828 – II/1832 "
                  "prošlý i přímo, zápis po zápisu). Jeho úmrtí ani Rozáliino není v Kníně v letech 1848–1875 "
                  "(rejstřík zemřelých fary Křtěnov) – zemřeli tedy nejspíš po roce 1875 a ta kniha zemřelých "
                  "zatím online není. Narodil se asi 1800–1810 mimo Knín "
                  "(rejstřík narozených fary Křtěnov 1787–1817 žádné Boudy v Kníně nemá); jeho matka byla "
                  "z Týna, takže první tip je fara Týn nad Vltavou."),
    81: dict(n="Rosalie Žemličková", y="* 1797", st="doc",
             f=["* 9. 10. 1797 v Novinách u Doubravy (?) čp. 33 (?), fara Chrášťany (u Týna nad Vltavou), pokřtěna 10. 10. 1797",
                "z Kaladdy (1831) / Kaludy (1838) čp. 13 – nejspíš Koloděje nad Lužnicí (?), fara Týn nad Vltavou",
                "z Cabrova (1876) / z Labrova (?) (1877) – nejspíš „z Zabrova“, osada u Novin a Doubravy ve faře Chrášťany (?)",
                "dcera Františka Žemličky, chalupníka (1831) / domkáře (1838), a Kateřiny rozené Hajné"],
             r=["krtenov_krest_tomas_bouda_1838", "krtenov_krest_josef_bouda_1877", "krtenov_krest_katerina_boudova_1831", "krtenov_krest_antonin_bouda_1834", "chrastany_krest_rozalie_zemlickova_1797", "krtenov_krest_vojtech_bouda_1876"],
             note="Matka Tomáše Boudy (č. 40); podle křtu dcery Kateřiny 1831, syna Tomáše 1838 a vnuka Josefa "
                  "1877 – oba křty jejích dětí shodně jmenují rodiče Františka Žemličku a Kateřinu rozenou Hajnou. "
                  "Obec se v nich píše „Kaladdy“ (1831) a „Kaludy“ (1838): nejspíš Koloděje nad Lužnicí, které "
                  "týnský farář psal „Kalladey“ (rodina Boudů měla k Týnu vazby, v Kolodějích žilo kolem roku 1800 "
                  "několik rodin Žemličků). Jistota to ale není. Její křest v Kolodějích není v letech 1794–1819 "
                  "(Týn N kn. 6, 7 a 8) – narodila se tedy jinde a rodina do Kolodějí přišla později. Napovídá "
                  "tomu i „z Labrova“ ve křtu vnuka 1877: v Týně je roku 1817 zapsána jiná žena „z Zabrowa“ (?), "
                  "taková ves tedy v okolí nejspíš byla – zatím ji nemám ztotožněnou. Pozor na jmenovkyni: "
                  "25. 10. 1831 se v Kolodějích vdávala jiná Rozálie Žemličková, 21letá dcera † Jakuba z čp. 10, "
                  "za Jakuba Kohouta (Týn O kn. 25, DigiArchiv 8120 sn. 170) – to není ona, naše Rozálie "
                  "měla s Václavem Boudou dceru už 10. 10. 1831. Křest syna Antonína 1834 uvádí její matku "
                  "„z Netěchowitz“ (?) – a opravdu: 14. 6. 1800 se jejím rodičům v Netěchovicích čp. 20 narodila "
                  "dcera Barbora, Rozáliina starší sestra (Týn N kn. 6, 8101 sn. 178). Rozálie sama tam v letech "
                  "1794–1812 pokřtěná není. Kolo 166: křest nalezen – 9. 10. 1797 se narodila a 10. 10. byla "
                  "pokřtěna „Žemličkowa Rosalia“, dcera Františka Žemličky, chalupníka (casarius), a Kateřiny "
                  "„Hagnowé“ (Hajné), „ex Novin“ (Noviny u Doubravy ?) čp. 33 (?) – v hlavní knize narozených "
                  "fary Chrášťany (N kn. 3, DigiArchiv 4127 sn. 173, pag. 334); kmotra Marie Anna Syrovátková, "
                  "selka z Doubravky (Malé Doubravy). Rodiče i číslo domu 33 sedí na sňatek v Bechyni 1795. "
                  "Velká a Malá Doubrava patřily k panství Koloděje („subditi Kaladegenses“) – odtud nejspíš "
                  "„z Kaladdy“ v křtech jejích dětí. V téže knize se roku 1795 objevuje kmotr „z Zabrowa“ – "
                  "„z Labrova“ (1877) je tedy nejspíš „z Zabrova“, osada u Novin a Doubravy; přesně zatím "
                  "neztotožněno. Měla nejspíš starší nevlastní sestru Alžbětu (* 25. 4. 1793 Velká Doubrava čp. 32, "
                  "z prvního manželství otce) a vlastní sestru Barboru (* 1800 Netěchovice). Kolo 167: sňatek "
                  "s Václavem Boudou není v hlavní knize oddaných fary Chrášťany (O kn. 12, DigiArchiv 4136) "
                  "IX/1819 – VIII/1831 (orientačně, všichni ženiši přečteni). Osada „Zabrov“ je v téže knize "
                  "doložená i roku 1826 (matka nevěsty „ex Zabrov“, panství Bechyně ?). Kolo 172: při křtu vnuka Vojtěcha "
                  "16. 4. 1876 (Křtěnov N kn. 10, str. 494) zřetelně „Rosalie rodem Žemlička-ovy z Cabrova“ – třetí podoba "
                  "téhož jména (Zabrov / Cabrov / Labrov); manžel Václav tu je bez křížku, oba tedy nejspíš ještě žili."),
    82: dict(n="Jan Marhoun", y="", st="doc",
             f=["obecní sluha v Kočíně čp. 21 (1846, 1848, 1850)",
                "domkář (?) v Kočíně čp. 20 (1852)",
                "nájemník v Kočíně čp. 18 (1877)", "postavení: chudší – nájemník, bez vlastního domu",
                "syn † Matouše (?) Marhouna z Kočína čp. 21 a Kateřiny rozené Hrádkové (?) z Plané (?) – podle křtů 1846 a 1852"],
             r=["bila_hurka_krest_katerina_marhounova_1846", "bila_hurka_krest_vojtech_marhoun_1852", "krtenov_krest_josef_bouda_1877", "krtenov_krest_vojtech_bouda_1876", "bila_hurka_umrti_magdalena_marhounova_1850"],
             note="Otec Kateřiny Marhounové (č. 41); podle jejího křtu 1846 a křtu vnuka Josefa 1877. Kmotrem dcery "
                  "Kateřiny byl Matěj Marhoun, také obecní sluha (?) – nejspíš jeho bratr. Jména Janových rodičů jsou "
                  "psána drobně a zatím je nečtu jistě, proto nejsou zapsaní jako samostatné osoby. "
                  "Kolo 171: křest syna Vojtěcha 20. 4. 1852 (Kočín čp. 20, sn. 197) je psán čitelněji – „Jan Marhaun "
                  "Hauſer (domkář ?), syn † Ma-touše Marhauna … z Kočína čís. 21, Matky Kateřiny rozené Hrádkowy (?) "
                  "z Plany (?)“. Stejné rodiče má o řádek výš Josef Marhoun při křtu dcery M. Anny 15. 2. 1852 (Kočín "
                  "čp. 25) – Josef je tedy Janův bratr. Proto jsou Janovi rodiče zapsáni jako č. 164 a 165 (jména s otazníkem). "
                  "„Matěj (?)“ z křtu 1846 bylo nejspíš špatné čtení. Kmotrem Vojtěcha byl opět Matěj Marhoun, domkář (?) "
                  "z Kočína – nejspíš další bratr. Kolo 173: v zápisu o úmrtí dcery Magdaleny 9. 12. 1850 (Z Bílá Hůrka kn. 9, "
                  "sn. 151) je Jan čitelně „obecní slauha“ v Kočíně čp. 21 – „obecní sluha (?)“ z křtů 1846 a 1848 tím potvrzeno. "
                  "Kolo 175: v Kočíně 1874 – I/1897 nezemřel (Z kn. 9, sn. 158–168, každý zápis přečten). Čp. 21 byl nejspíš obecní "
                  "domek pro obecního sluhu – v letech 1874–1892 v něm žil obecní sluha Tomáš Kučera. "
                  "Kolo 191 (stopa, ne doklad): Janovi bratři se usadili ve Velici (fara Nákří) – Josef tam byl obecním sluhou, "
                  "Matěj Marhoun tam zemřel 6. 11. 1870. Ve Velici zemřel 23. 8. 1872 také „Jan Marhoun, nádeník ve Velici č. 43“, "
                  "66 let (Z Nákří kn. 8, sn. 221, pag. 230). Zápis neuvádí rodinu, takže není jisté, že jde o našeho Jana – "
                  "v křtech vnuků v Kníně 1876 a 1877 je Jan uveden jako nájemník z Kočína čp. 18 bez křížku. Jinak v rejstříku "
                  "zemřelých Nákří 1860–1907 Jan ani jeho žena Marie nejsou."),
    83: dict(n="Marie Trnková", y="", st="doc",
             f=["z Malého Zablatí", "dcera Vavřince Trnky, podruha v Malém Záblatí, a Marie Anny … (?)",
                "v Kočíně čp. 21 (1846, 1848)", "v Kočíně čp. 20 (1852)"],
             r=["bila_hurka_krest_katerina_marhounova_1846", "bila_hurka_krest_vojtech_marhoun_1852", "krtenov_krest_josef_bouda_1877", "krtenov_krest_vojtech_bouda_1876"],
             note="Matka Kateřiny Marhounové (č. 41); podle jejího křtu 1846 a křtu vnuka Josefa 1877 („Marie rozená "
                  "Trnková z Malého Zablatí“). Při křtu dcery Rosiny 1848 zapsána jako „M. Anna“ – nejspíš Marie Anna. "
                  "Kolo 175: v Kočíně 1874 – I/1897 nezemřela (Z Bílá Hůrka kn. 9, sn. 158–168). Kolo 191: ani ve farnosti Nákří "
                  "1860–1907 (rejstřík zemřelých, jen orientačně) – Marie Marhounová † 1899 ve Velici byla žena Josefa Marhouna."),
    84: dict(n="Matouš Kadlec", y="asi 1801 – 1868", st="doc",
             f=["* asi 1800–1803 (při sňatku 13. 1. 1824 21 let, při úmrtí 1868 67 let), nejspíš mimo farnost Bílá Hůrka",
                "pastýř v Malešicích čp. 16 (1826), obecní sluha v Malešicích čp. 17 (1827, 1831–1847), sluha v Dubenci čp. 4 (1868), pastýř (1878), sluha (1879)", "postavení: chudší – obecní sluha",
                "syn † Šimona Kalina (psáno „Kalin“), obecního sluhy, a Alžběty Kovářové (?) z B…šlav (?)",
                "× 13. 1. 1824 Malešice, Marie Anna Ouhledová z Malešic čp. 10 (O Bílá Hůrka kn. 7, sn. 199)",
                "† 13. 1. 1868 Dubenec čp. 4, 67 let, sešlost věkem (velmi pravděpodobně – zápis neuvádí rodiče; shoduje se manželka Marie, povolání sluhy a věk)"],
             r=["bila_hurka_krest_jakub_kadlec_1839", "nakri_snatek_jakub_kadlec_marie_souchova_1878",
                "nakri_krest_marie_kadlecova_1879", "nakri_krest_jakub_kadlec_1881", "nakri_krest_anna_kadlecova_1883", "bila_hurka_krest_frantisek_kadlec_1842", "bila_hurka_umrti_frantisek_kadlec_1847", "bila_hurka_krest_marie_anna_kalinova_1831", "bila_hurka_krest_matej_kadlec_1836", "bila_hurka_snatek_matous_kadlec_marie_anna_ouhledova_1824", "bila_hurka_krest_jiri_kadlec_1827", "bila_hurka_umrti_bartolomej_kadlec_1826", "nakri_umrti_matous_kadlec_1868", "nakri_umrti_marie_kadlecova_1879", "nakri_krest_josef_kadlec_1878"],
             note="Otec Jakuba Kadlece (č. 42); podle Jakubova křtu 1839 („Matauš Kadlec, obecní sluha z Malessic“), "
                  "jeho sňatku 1878 („pastýře z Malešic č. 17“) a křtů vnoučat ve Zbudově 1879–1883. Obecním sluhou "
                  "v Malešicích byl už jeho otec Šimon a později i syn Jakub ve Zbudově. Obecní sluha (pastýř) "
                  "hlídal obecní stádo a vykonával drobné služby pro ves, bydlel často v obecní pastoušce. "
                  "Kolo 176: v Malešicích IV/1863 – II/1878 nezemřel (Z Bílá Hůrka kn. 9, sn. 234–239, každý zápis přečten; "
                  "1859–1863 orientačně) – zemřel nejspíš jinde. Kolo 187: ani v Malešicích 1837 – III/1863 nezemřel (Z kn. 9, "
                  "sn. 229–233, každý zápis ve zvětšení) – v Malešicích tedy 1837 – II/1878 není. Syn František * 20. 11. 1842 "
                  "(N kn. 4, sn. 282) † 3. 5. 1847 v čp. 17. Dědeček Šimon je při křtu Františka zapsán jako „Kalin“, otec při Františkově úmrtí 1847 jako „Matouš Kalin (?)“. "
                  "Kolo 188: další děti – M. Anna „Kalinová“ * 5. 5. 1831 (N kn. 4, sn. 274) a Matěj Kadlec * 10. 2. 1836 "
                  "(sn. 279, pozdější poznámka † 29. 11. 1914). Ve všech čtyřech křtech dětí (1831, 1836, 1839, 1842) je "
                  "dědeček zapsán jako „Šimon Kalin“ – dřívější čtení „Šimona Kadlece“ (1839) bylo chybné. Rodina tedy "
                  "užívala dvě jména, Kadlec i Kalin (Kalina). Sňatek Matouše s Marií Annou není v Malešicích X/1829 – "
                  "VII/1839 (O Bílá Hůrka kn. 7, sn. 201–204; 1832–1834 jen orientačně). Kolo 189: vzali se dřív – 13. 1. 1824 "
                  "v Malešicích (sn. 199): ženich „Matauš, Syn Šimona Kal… (?)“ z čp. 17, 21 let, nevěsta M. Anna, dcera "
                  "Matěje Ouhledy, 24 let. Další děti: Bartoloměj † 30. 5. 1826 v čp. 16, asi měsíční („Syn Matauše Kalün (?), "
                  "Pastýře“, Z kn. 9 sn. 225; jeho křest v Malešicích 1826 není), a Jiří * 26. 7. 1827 v čp. 17 (N kn. 4, sn. 271). "
                  "Matoušův křest v rejstříku K 1800–1803 (2218 sn. 81) není – narodil se nejspíš mimo farnost, odkud přišel otec Šimon. "
                  "Kolo 190: z Malešic odešel za synem k Nákří – zemřel 13. 1. 1868 v Dubenci čp. 4 jako „Matauš Kadlec, sluha "
                  "v Dubenci č. 4, manžel pozůstalé vdovy Marie“, 67 let, sešlostí věkem (Z Nákří kn. 8, sn. 45 = fol. 44; rejstřík "
                  "5771 sn. 209). Rodiče zápis neuvádí, ztotožnění proto jen velmi pravděpodobné: vdova Marie zemřela 1879 ve Zbudově "
                  "jako „vdova po † Matoušovi, sluhovi“, rozená Ouhledová z Malešic."),
    85: dict(n="Marie Anna Ouhledová", y="asi 1796 – 1879", st="doc",
             f=["z Malešic čp. 10 (čp. 11 podle zápisu o úmrtí)", "* asi 1795–1800 (při sňatku 1824 24 let, při úmrtí 1879 83 let)", "dcera Matěje Ouhledy, podruha v Malešicích čp. 10, a Anny Kmílové (?)",
                "× 13. 1. 1824 Malešice, Matouš (Kadlec), syn Šimona Kal… (?)",
                "† 13. 2. 1879 Zbudov čp. 24, 83 let, sešlost věkem (jako vdova po Matoušovi, sluhovi)"],
             r=["bila_hurka_krest_jakub_kadlec_1839", "nakri_snatek_jakub_kadlec_marie_souchova_1878",
                "nakri_krest_marie_kadlecova_1879", "nakri_krest_jakub_kadlec_1881", "nakri_krest_anna_kadlecova_1883", "bila_hurka_krest_frantisek_kadlec_1842", "bila_hurka_umrti_frantisek_kadlec_1847", "bila_hurka_krest_marie_anna_kalinova_1831", "bila_hurka_krest_matej_kadlec_1836", "bila_hurka_snatek_matous_kadlec_marie_anna_ouhledova_1824", "bila_hurka_krest_jiri_kadlec_1827", "nakri_umrti_marie_kadlecova_1879", "nakri_umrti_matous_kadlec_1868", "nakri_krest_josef_kadlec_1878"],
             note="Matka Jakuba Kadlece (č. 42), žena Matouše Kadlece (č. 84). Při křtu syna 1839 je zapsána jako "
                  "„M Anna, dcera Matiege Auhledy, podruha z Malessic No 10“, při jeho sňatku 1878 „Marie rozená "
                  "Ouhleda z Malešic č. 10“ – tím se potvrdilo dřív nejisté čtení příjmení z křtů vnoučat. "
                  "Kolo 176: v Malešicích IV/1863 – II/1878 nezemřela (Z Bílá Hůrka kn. 9, sn. 234–239). Kolo 187: ani 1837 – III/1863 "
                  "(sn. 229–233). Při křtu syna Františka 1842 je zapsána jako „M. Anna, dcera † (?) Matěje Auhledy, podruha "
                  "z Malešic No 10, Matky Anny rozené Kmálové (?)“ – otec Matěj tedy možná už nežil. "
                  "Kolo 190: dožila u syna Jakuba ve Zbudově – zemřela tam 13. 2. 1879 v čp. 24 („Maria Kadlec, slouhová a vdova "
                  "po † Matoušovi, sluhy ze Zbudova č. 24, roz. Ouhledová z Malešic č. 11“), 83 let, sešlostí věkem (Z Nákří kn. 9, "
                  "sn. 139). Při sňatku syna v únoru 1878 tedy ještě žila; v čp. 24 bydlel v březnu 1878 i Jakub. "
                  "Dočkala se vnuka Josefa (* 22. 3. 1878), vnučku Marii (č. 21, * prosinec 1879) už ne."),
    86: dict(n="Václav Soucha", y="", st="doc",
             f=["kovář v Dívčicích čp. 7 (1846), čp. 11 (1878), čp. 10 (1879, 1881, 1883)", "postavení: řemeslník – kovář",
                "syn Jakuba (?) Souchy, kováře (?) – čtení nejisté"],
             r=["nakri_krest_marie_souchova_1846", "nakri_snatek_jakub_kadlec_marie_souchova_1878",
                "nakri_krest_marie_kadlecova_1879", "nakri_krest_jakub_kadlec_1881", "nakri_krest_anna_kadlecova_1883", "nakri_krest_josef_kadlec_1878"],
             note="Otec Marie Souchové (č. 43); podle jejího sňatku 1878 a křtů vnoučat ve Zbudově 1879–1883. Při "
                  "nich ještě žil (bez křížku). Číslo domu kovárny se liší (1878 č. 11, potom č. 10)."),
    87: dict(n="Anna Lakynová (?)", y="", st="doc",
             f=["z Radomilic (čp. 7 podle křtů vnoučat; okres Netolice)",
                "dcera Matěje Lakyny (?), sedláka (?) z Radomilic – podle křtu dcery 1846, čtení nejisté"],
             r=["nakri_krest_marie_souchova_1846", "nakri_snatek_jakub_kadlec_marie_souchova_1878",
                "nakri_krest_marie_kadlecova_1879", "nakri_krest_jakub_kadlec_1881", "nakri_krest_anna_kadlecova_1883", "nakri_krest_josef_kadlec_1878"],
             note="Matka Marie Souchové (č. 43), žena kováře Václava Souchy (č. 86); podle sňatku dcery 1878 a křtů "
                  "vnoučat 1879–1883. Rodné příjmení čteno nejistě („Lakynová“ ?)."),
    160: dict(n="Matěj Bouda", y="asi 1771–1836", st="doc",
              f=["* asi 1771–1773 (při úmrtí 1836 65 let, při sňatku 1824 51 let)",
                 "chalupník v Kníně, od 20. let výměnkář v čp. 8",
                 "postavení: střední – chalupník (malá usedlost)",
                 "× Anna Černá (?) z Týna (?) čp. 71", "3. 2. 1824 se v Kníně jako vdovec znovu oženil s Marií (32 let)",
                 "† 17. 9. 1836 Knín čp. 8, výměnkář, 65 let, horkost (horečka)"],
              r=["krtenov_krest_tomas_bouda_1838", "krtenov_snatek_matej_bouda_1824", "krtenov_umrti_matej_bouda_1836",
                 "krtenov_umrti_anna_boudova_1823", "krtenov_krest_antonin_bouda_1834"],
              note="Otec Václava Boudy (č. 80); podle křtu vnuka Tomáše 1838 („syn Matiege Baudy, Chalupnjka "
                   "z Kmjna“). Že je to tentýž „Mathias Bauda“, výměnkář z Knína čp. 8, který se 3. 2. 1824 ženil "
                   "podruhé jako 51letý vdovec a 17. 9. 1836 tam zemřel v 65 letech, je velmi pravděpodobné (jiný "
                   "Matěj Bouda v Kníně není; křest vnuka 1838 ho uvádí bez křížku, což písaři často vynechávali), "
                   "ale ne výslovně doložené. V čp. 8 žil 1823 i Martin Bouda (nejspíš Matějův syn, který chalupu převzal) "
                   "a také Matěj Blaha († 17. 1. 1825, 64 let) – jiný člověk. V rejstříku narozených fary "
                   "Křtěnov 1787–1817 žádní Boudové v Kníně nejsou – Matěj s rodinou přišel do Knína asi až kolem "
                   "1820, Václav se tedy narodil jinde. První sňatek Matěje s Annou není v knize oddaných Týna "
                   "nad Vltavou 1793–1806 (Týn město a Malá Strana; 1805–1806 jen orientačně). Kolo 168 (stopa): Boudové žili "
                   "ve faře Chrášťany v Hostech – 25. 7. 1775 se oženil Josef Bouda, syn Františka Boudy, sedláka z Host, "
                   "s Annou, dcerou † Václava Selníčka (?) z Host (O kn. 12, DigiArchiv 4136 sn. 12, pag. 20), a 26. 2. 1781 "
                   "František Bouda, syn † Františka Boudy, chalupníka z Host (?), s Alžbětou, vdovou z Chrášťan (sn. 22, "
                   "pag. 40). Matěj (* asi 1771–1773) mohl pocházet odtud – jeho křest hledat v Chrášťanech N kn. 3 "
                   "(DigiArchiv 4127, 1771–1823) nebo NOZ kn. 2 (1761–1771). Kolo 169: ve faře Chrášťany se I/1770 – IV/1774 "
                   "žádný Matěj Bouda nenarodil (N kn. 3, 4127 sn. 3–18, I/1771 – IV/1774, přečten otec u každého dítěte – "
                   "Boudové tam v těch letech nemají vůbec žádné dítě; NOZ kn. 2, 4126 sn. 101–111, I–XII/1770, prošlí všichni "
                   "Matějové; vše orientačně). Jediný Matěj z Doubravy 1770 je syn Vojtěcha Bubly. Matěj se tedy narodil "
                   "nejspíš jinde (Týn, Knín – fara Křtěnov, nebo jiná okolní fara)."),
    161: dict(n="Anna Černá (?)", y="", st="doc",
              f=["z Týna (1831, 1834, 1838; čp. 71 ?)", "× Matěj Bouda, chalupník z Knína",
                 "možná † 8. 6. 1823 Knín čp. 8, 52 let, dušnost – nejisté (viz poznámka)"],
              r=["krtenov_krest_tomas_bouda_1838", "krtenov_umrti_anna_boudova_1823", "krtenov_krest_katerina_boudova_1831", "krtenov_krest_antonin_bouda_1834"],
              note="Matka Václava Boudy (č. 80), žena Matěje Boudy (č. 160); podle křtu vnuka Tomáše 1838. "
                   "Příjmení i obec jsou čteny nejistě („rozš. Černy z Teyne N. 71“ ?). Křest vnučky Kateřiny 1831 "
                   "ji uvádí také „z Teyna“, jméno je tam ale psané rychle a spíš začíná „Roz…“ než „Anna“ – "
                   "rozpor rozhodl křest vnuka Antonína 1834, kde je zřetelně „Anny rozš. Černé z Teyna“. "
                   "Možná je to Anna, žena "
                   "chalupníka Matěje z Knína čp. 8, která tam zemřela 8. 6. 1823 ve věku 52 let – manželovo "
                   "příjmení je tam ale psané nezvykle („W…bůrky“ ?), ona jako rozená Šimanová (?) z Dyhořic (?), "
                   "panství Týn (?), a v témž domě žil i Matěj Blaha († 1825, 64 let). Ztotožnění je proto nejisté."),
    162: dict(n="František Žemlička", y="", st="doc",
              f=["* X/1744 Velká Doubrava (fara Chrášťany), syn Václava Žemličky, chalupníka, a Voršily – nejspíš (den ve hřbetu knihy nečitelný)",
                 "syn † Václava Žemličky, tkadlce z Velké Doubravy (1774) – nejspíš, viz poznámka",
                 "nejspíš × 1. 29. 1. 1774 Velká Doubrava (fara Chrášťany), Kateřina, dcera † Tomáše Vrchotického (?), sedláka z Doubravy (viz poznámka)",
                 "nejspíš chalupník ve Velké Doubravě (1793) – křest dcery Alžběty s Kateřinou „Vrbštickou“ (?), zápis nepřepsaný",
                 "chalupník v Novinách u Doubravy (?) čp. 33 (?), fara Chrášťany (1795, 1797)",
                 "chalupník v Netěchovicích čp. 20 (1800)",
                 "chalupník (1831, 1834), domkář (1838) v Kaladdy / Kaladay / Kaludy čp. 13 – nejspíš Koloděje nad Lužnicí (?)",
                 "postavení: chudší – domkář", "× Kateřina Hajná (z Nuzic)",
                 "nejspíš × 10. 2. 1795 fara Bechyně (Hvožďany), tehdy chalupník z Chrášťan (?) čp. 33 (?), 50 let, vdovec – velmi pravděpodobné (viz poznámka)",
                 "děti: Alžběta (* 25. 4. 1793 Velká Doubrava, z 1. manželství – nejspíš), Rozálie (* 9. 10. 1797 Noviny ?), Barbora (* 14. 6. 1800 Netěchovice)"],
              r=["krtenov_krest_tomas_bouda_1838", "krtenov_krest_katerina_boudova_1831", "krtenov_krest_antonin_bouda_1834", "tyn_krest_barbora_zemlickova_1800", "bechyne_snatek_frantisek_zemlicka_katerina_hajna_1795", "chrastany_krest_rozalie_zemlickova_1797", "chrastany_snatek_frantisek_zemlicka_katerina_vrchoticka_1774", "chrastany_krest_frantisek_zemlicka_1744"],
              note="Otec Rozálie Žemličkové (č. 81); podle křtů jejích dětí v Kníně 1831, 1834 a 1838 („Frantiska "
                   "Žemličky, chalupnjka z Kaladdy“, „domkáře z Kaludy N. 13“). Nejstarší doklad: 14. 6. 1800 mu "
                   "s Kateřinou, dcerou † Václava Hajného z Nuzic, byla v Netěchovicích čp. 20 pokřtěna dcera "
                   "Barbora (Týn N kn. 6, DigiArchiv 8101 sn. 178) – tehdy byl chalupník v Netěchovicích. "
                   "Rozálie v netěchovické kapitole křtů 1794–1812 není (v letech 1794–1804 tam není ani jiné "
                   "Františkovo dítě) a v kolodějské 1794–1819 František jako otec není – kde rodina žila mezi "
                   "lety 1801 a 1831 a kde se Rozálie narodila, zatím nevím. "
                   "Žemličkové žili kolem roku 1800 v Netěchovicích (chalupník František v čp. 12, jehož 29letá "
                   "dcera Rozálie se vdávala 26. 11. 1805 – snad otec nebo příbuzný našeho Františka; sedlák Václav, "
                   "chalupník Josef v čp. 4, Matěj) i v Kolodějích (rychtář Jan 1793–1797, Jakub, Josef, Anna). "
                   "Sňatek s Kateřinou Hajnou není v Netěchovicích ani v Kolodějích 1793–1806. "
                   "Kolo 165: Nuzice patřily k faře Bechyně a v bechyňské knize oddaných 1784–1800 (O kn. 18, "
                   "DigiArchiv 2072) je podle rejstříku jediný sňatek Žemličky: 10. 2. 1795 (oddíl Hvožďany, pag. 99) "
                   "„Frantissek Žemlička, Chalup. z Chrasstian (?)“, čp. 33 (?), 50 let, vdovec, × „Katerzina Hagny (?)“, "
                   "podruhyně (?) z Hvožďan, 30 let, vdova. Nejspíš jsou to naši: jména sedí, Kateřina Hajná "
                   "z Nuzic, dcera Václava, se narodila 7. 8. 1765 (věk 30 sedí) a kmotři Barbory 1800 byli "
                   "z Malé Doubravy, která patří k faře Chrášťany, odkud byl ženich. Jisté to ale není: nevěsta je "
                   "tu vdova z Hvožďan a příjmení je psané nezřetelně. Pokud ano, narodil se František kolem 1745 "
                   "a Kateřina bylo jeho druhé manželství (mohl to být i chalupník František z Netěchovic čp. 12 "
                   "s dcerou Rozálií * asi 1776). V Chrášťanech (N kn. 6, 4130, oddíl Chrášťany sn. 8–10 = 1798 – "
                   "1801, orientačně) Žemlička jako otec není. Jan František Xaver Žemlička * 24. 11. 1823 v Kolodějích "
                   "čp. 61 (syn zednického tovaryše Františka a Kateřiny Lhotákové (?), Týn N kn. 9, 8104 sn. 249) "
                   "patří nejspíš k jiné rodině. Kolo 166 (fara Chrášťany, DigiArchiv): 9. 10. 1797 se mu "
                   "s Kateřinou „Hagnowou“ narodila Rozálie, „ex Novin“ (Noviny u Doubravy ?) čp. 33 (?), on "
                   "chalupník (N kn. 3, 4127 sn. 173) – stejné číslo domu jako při sňatku 1795, takže sňatek "
                   "v Bechyni patří téměř jistě jim. Nejspíš jemu (stejné jméno, chalupník ve stejné faře; 1795 byl vdovec) se 25. 4. 1793 ve Velké Doubravě čp. 32 "
                   "se ženou Kateřinou Vrbštickou (?) (první manželka, zemřela asi 1793–1795) narodila dcera Alžběta (N kn. 5, "
                   "4129 sn. 28; čtení příjmení nejisté). V Doubravě žili i další Žemličkové: Bartoloměj (čp. 17 "
                   "a 36, děti 1788–1794), později Jakub (čp. 17, děti 1804–1813) a Václav (čp. 34, děti 1808, "
                   "1811) – nejspíš příbuzní. Doubrava patřila k panství Koloděje, odtud možná pozdější „Kaladdy“. "
                   "Kolo 167 (Chrášťany O kn. 12, DigiArchiv 4136): Františkův první sňatek tam není XI/1784 – IX/1792 "
                   "(orientačně, sn. 28–42). Stopy: 13. 2. 1787 si Matěj Sypal z Doubravy vzal Marii Magdalenu, dceru "
                   "Matěje Žemličky z Velké Doubravy (sn. 32, pag. 61) – Matěj může být Františkův otec nebo bratr; "
                   "v XI/1828 se ve Velké Doubravě ženil Jan Žemlička, syn † Jakuba Žemličky, chalupníka "
                   "„z Kalladay“, a Anny Suchanové (?) z Hvožďan (sn. 106, pag. 205). "
                  "Kolo 168 (Chrášťany O kn. 12, 4136, I/1771 – XI/1784, orientačně): nejspíš jeho první sňatek – "
                  "29. 1. 1774 si „Franciscus † Wenceslai Žemlička textoris ex Daubrava filius“ vzal Kateřinu, dceru "
                  "† Tomáše Vrchotického (?), sedláka z Doubravy; Velká Doubrava, číslo 18 (sn. 9, pag. 15). Jméno nevěsty "
                  "sedí na matku Alžběty 1793 („Vrbštická“ ? – nejspíš tatáž Vrchotická) a v roce 1795 byl František vdovec, "
                  "takže je to téměř jistě on. Jeho otcem byl tedy nejspíš Václav Žemlička, tkadlec z Velké Doubravy "
                  "(č. 324), který v roce 1774 už nežil. Další Žemličkové v knize: 2. 6. 1772 Matěj, vdovec, tkadlec "
                  "z Velké Doubravy × Marie Magdalena, dcera Tomáše Marka, sedláka z Velké Doubravy (číslo 17; sn. 5, "
                  "pag. 6); 13. 5. 1781 Jakub, vdovec, podruh z Doubravy × Anna, dcera † Václava Šimka (?) (číslo 14; "
                  "sn. 22, pag. 40); 22. 10. 1782 Bartoloměj, syn † Václava Žemličky z Doubravy × Veronika, dcera "
                  "† Jana Pro…hatky (?) z Milkovic (?) (sn. 24, pag. 45) – nejspíš Františkův bratr."),
    163: dict(n="Kateřina Hajná", y="* 1765", st="doc",
              f=["* 7. 8. 1765 Nuzice, pokřtěna 8. 8. 1765 v Bechyni – dcera Václava Hajného a Anny, poddaných panství Bechyně",
                 "dcera † Václava Hajného z Nuzic u Týna nad Vltavou (1800)",
                 "z Netěchovic (?) (1834) / z Nůzů (?) čp. 7, panství Protivín (?) (1838)",
                 "× František Žemlička, chalupník, domkář",
                 "nejspíš × 10. 2. 1795 fara Bechyně jako „Katerzina Hagny“ (?), podruhyně (?) z Hvožďan, 30 let, vdova – velmi pravděpodobné (viz poznámka)",
                 "v Novinách u Doubravy (?) čp. 33 (?), fara Chrášťany (1797)",
                 "možná 1. sňatek 4. 11. 1792 (?) fara Bechyně (oddíl Hvožďany) s Martinem Šiškou, 32 let – nevěsta „… Hagna“ z Nuzic (?), 23 let; nejisté (viz poznámka)"],
              r=["krtenov_krest_tomas_bouda_1838", "krtenov_krest_katerina_boudova_1831", "krtenov_krest_antonin_bouda_1834", "tyn_krest_barbora_zemlickova_1800", "bechyne_snatek_frantisek_zemlicka_katerina_hajna_1795", "bechyne_krest_katerina_hajna_1765", "chrastany_krest_rozalie_zemlickova_1797", "bechyne_snatek_martin_siska_hajna_1792"],
              note="Matka Rozálie Žemličkové (č. 81), žena Františka Žemličky (č. 162). Křest dcery Barbory "
                   "14. 6. 1800 v Netěchovicích ji zřetelně jmenuje „Katařina dcera po † Wáclawowi Haynym z Nužic“ "
                   "(Týn N kn. 6, DigiArchiv 8101 sn. 178) – Nuzice jsou ves u Týna nad Vltavou, dnes jeho část; "
                   "to vysvětluje „z Nůzů“ ve křtu vnuka Tomáše 1838. Příjmení Hajná potvrzují i křty vnoučat "
                   "1831 a 1834 (1834 „z Netěchowitz“ – tam žila po svatbě). Kolo 165: nejspíš její sňatek – "
                   "10. 2. 1795 v bechyňské faře (O kn. 18, DigiArchiv 2072 sn. 24, oddíl Hvožďany) si František "
                   "Žemlička, chalupník z Chrášťan (?), 50 let, vdovec, vzal „Katerzinu Hagny“ (?), podruhyni (?) "
                   "z Hvožďan, 30 let (* asi 1765), vdovu. Její křest se našel: 8. 8. 1765 v Bechyni Kateřina, "
                   "* 7. 8. 1765 v Nuzicích, dcera Václava Hajného („Haynet“ ?) a Anny (Bechyně NZ kn. 4, "
                   "DigiArchiv 2058, snímek 84 = adresa /2058/349, pag. 164; rejstřík „Hagna Kateřina 164“) – otec "
                   "i věk sedí na zápis z roku 1800 i na nevěstu z roku 1795, Hajná je tedy její rodné příjmení. "
                   "Nevěsta 1795 je ale zapsaná jako vdova – Kateřina byla nejspíš už jednou vdaná a písař ji "
                   "zapsal rodným příjmením (první sňatek asi 1784–1794, nehledán). Sňatek 1795 proto vedu jako "
                   "pravděpodobný, ne jistý. Kolo 166: křest dcery Rozálie 10. 10. 1797 ve faře Chrášťany ji "
                   "jmenuje „Mater Catharina Hagnowa“ u Františka Žemličky, chalupníka, „ex Novin“ čp. 33 (?) – "
                   "stejné číslo domu jako u ženicha 1795, sňatek je tedy téměř jistě její. Kolo 179: první sňatek – "
                   "v oddílech Nuzice (DigiArchiv 2072 sn. 28–29, 1784 – IX/1795) a Hvožďany (sn. 22–23, 1784 – I/1795) "
                   "je mezi nevěstami jen jedna další Hajná: 4. 11. 1792 (?) si Martin Šiška (příjmení podle rejstříku "
                   "ženichů), 32 let, vzal „… Hagnu“ (?) z Nuzic (?), 23 let, svobodnou, snad dceru sedláka Václava (?); "
                   "svědkem byl Matěj Hajný z Nuzic (sn. 23, pag. 98, jiná neobratná ruka, křestní jméno nevěsty "
                   "nečitelné). Může to být Kateřina (věk nesedí – bylo jí 27), nebo její sestra. Úmrtí Martina Šišky "
                   "XI/1792 – III/1795 není ve Hvožďanech, v Nuzicích ani v Haškovcově Lhotě (II/1793 – 1795) – "
                   "Bechyně Z kn. 23 (2077); zbývá Bechyně město, Radětice, Senožaty, Hodonice (v knize chybí). "
                   "V Nuzicích se 24. 11. 1786 vdávala Marina Hajná, 23 let (2072 sn. 28, pag. 169) – snad sestra."),
    324: dict(n="Václav Žemlička", y="1708 – 1756 (?)", st="prob",
              f=["* 6. 9. 1708 Velká Doubrava (křest, fara Týn nad Vltavou), syn Matěje Žemličky a Anny",
                 "tkadlec z Velké Doubravy, fara Chrášťany (u Týna nad Vltavou), poddaný panství Koloděje",
                 "syn † Matěje Žemličky z Doubravy (1735)",
                 "× 13. 2. 1735 Velká Doubrava (fara Chrášťany), Voršila, dcera Václava Würglera (?), pastýře z Doubravy",
                 "manželka Voršila (Ursula), přežila ho (1756)",
                 "† 31. 3. 1756 Velká Doubrava, pohřben v Chrášťanech u sv. Bartoloměje (nejspíš on – zápis je bez věku a řemesla, viz poznámka)"],
              r=["chrastany_snatek_frantisek_zemlicka_katerina_vrchoticka_1774", "chrastany_umrti_vaclav_zemlicka_1756", "chrastany_krest_frantisek_zemlicka_1744", "chrastany_snatek_vaclav_zemlicka_vorsila_1735", "tyn_krest_vaclav_zemlicka_1708"],
              note="Otec Františka Žemličky (č. 162) – nejspíš. Sňatek 29. 1. 1774 ve faře Chrášťany jmenuje ženicha "
                   "„Franciscus † Wenceslai Žemlička textoris ex Daubrava filius“ (O kn. 12, DigiArchiv 4136 sn. 9, pag. 15). "
                   "Že je ženich náš František, je velmi pravděpodobné, ne jisté: nevěsta Kateřina, dcera † Tomáše "
                   "Vrchotického (?), odpovídá matce Alžběty (* 1793 Velká Doubrava, „Vrbštická“ ?) a František se 1795 "
                   "ženil podruhé jako padesátiletý vdovec. Tkadlec byl i Matěj Žemlička z Velké Doubravy, vdovec, který "
                   "se 2. 6. 1772 oženil s Marií Magdalenou, dcerou Tomáše Marka, sedláka z Velké Doubravy (sn. 5, pag. 6) – "
                   "snad Václavův syn nebo bratr. Syn † Václava Žemličky z Doubravy byl i Bartoloměj, ženil se 22. 10. 1782 "
                   "(sn. 24, pag. 45) – nejspíš Františkův bratr. Dál: Václavovo úmrtí (Chrášťany NOZ kn. 1 a 2, 1724–1771, "
                   "nebo Z kn. 12 1771–1774) a Františkův křest asi 1740–1750 (NOZ kn. 1, DigiArchiv 4125, bez rejstříku). "
                   "Kolo 169: v Chrášťanech Z kn. 12 (4136 sn. 125–137, I/1771 – I/1772, orientačně) jeho úmrtí není; "
                   "1771–1772 byl hladomor a zemřelých je velmi mnoho (leden 1772 zabírá tři snímky). Zbývá II/1772 – I/1774 "
                   "(od sn. 137) a NOZ kn. 2 (DigiArchiv 4126: narození sn. 1–113, oddaní 114–148, zemřelí 149–230, "
                   "1761–1771)."
                   " Kolo 181: ve 4136 sn. 138–153 (II/1772 – II/1774, každý zápis z Doubravy ve zvětšení) jeho úmrtí není → zemřel nejspíš před 1771 (4126). Tkadlec Matěj Žemlička z Velké Doubravy čp. 17 přišel za hladomoru o ženu Kateřinu (28 let, † 12. 2. 1772, sn. 139) a dcery Rozálii (18. 4. 1772) a Barboru (26. 4. 1772, obě sn. 145); 2. 6. 1772 se znovu oženil."
                   " Kolo 183: ani v 4126 zemřelí VII/1769 – I/1771 (sn. 220–228, po okrajích) není → 1761 – VI/1769 nebo dřív."
                   " Kola 200, 201, 208, 210: zemřelí Chrášťan prošlí s dokladem IV/1756 – II/1774 (4125 sn. 417–437, 4126 sn. 149–228, "
                   "4136 sn. 125–153) – jediný Václav Žemlička je 31. 3. 1756: „Obiit in Dno Wenceslaus Zemlička maritus Ursulae adhuc "
                   "superstitis“, obec Doubrava (4125 sn. 417, pag. 1473). Věk ani řemeslo zápis nemá, proto zůstává `prob`; sedí ale "
                   "jméno, obec, „†“ u synů v letech 1774 a 1782 a věk Františka (* asi 1745). Ověřit lze křtem Františka (asi 1740–1750, "
                   "4125, matka Voršila?) nebo sňatkem Václava s Voršilou."
                   " Kolo 212: nalezen křest Františka X/1744 – „Franciscus, patris Wenceslai Zemlička gazarii ex Daubrava, matris "
                   "Ursulae“ (4125 sn. 97, pag. 197). Tentýž pár Václav + Voršila jako v úmrtí 1756 a František narozený kolem 1745 jako "
                   "padesátiletý vdovec 1795 – ztotožnění úmrtí 1756 s naším Václavem je tím velmi silné. V roce 1744 chalupník "
                   "(gazarius), 1774 uveden jako tkadlec."),
    325: dict(n="Voršila Würglerová (?)", y="† po 1756", st="prob",
              f=["z Velké Doubravy, fara Chrášťany, poddaná panství Koloděje",
                 "dcera Václava Würglera (?), pastýře z Doubravy",
                 "× 13. 2. 1735 Velká Doubrava, Václav Žemlička",
                 "přežila manžela († 31. 3. 1756)"],
              r=["chrastany_snatek_vaclav_zemlicka_vorsila_1735", "chrastany_krest_frantisek_zemlicka_1744", "chrastany_umrti_vaclav_zemlicka_1756"],
              note="Manželka Václava Žemličky (č. 324), matka Františka (č. 162, pokřtěn X/1744 „matris Ursulae“, 4125 sn. 97). "
                   "Sňatek 13. 2. 1735 v Chrášťanech (4125 sn. 257, pag. 913): „honesta Ancilla Ursula Wenceslai Würgler (?) pastoris "
                   "ex Daubrava legitima filia“ – příjmení čteno nejistě. Při úmrtí manžela 1756 ještě žila („Ursulae adhuc superstitis“). "
                   "Stav `prob` jako u manžela – vazba na naši linii stojí na ztotožnění Václava. Nalezla pomocná session (kola 212–213). "
                   "Dál: její křest asi 1710–1717 (4125, otec Václav, pastýř) a úmrtí po 1756."),
    326: dict(n="Václav Hajný", y="† před 1800", st="doc",
              f=["z Nuzic u Týna nad Vltavou", "poddaný panství Bechyně (1765)", "× Anna (1765)", "† před 14. 6. 1800"],
              r=["tyn_krest_barbora_zemlickova_1800", "bechyne_krest_katerina_hajna_1765"],
              note="Otec Kateřiny Hajné (č. 163); podle křtu vnučky Barbory Žemličkové 14. 6. 1800 v Netěchovicích "
                   "(„dcera po † Wáclawowi Haynym z Nužic“). Tehdy už nežil. Nuzice patřily k faře Bechyně "
                   "(SOA Třeboň, DigiArchiv: NZ kn. 4 1752–1784, N kn. 7 1784–1802, O kn. 3 1738–1784 a kn. 18 "
                   "1784–1800, Z kn. 23 1784–1802). Kolo 165: křest dcery Kateřiny 8. 8. 1765 v Bechyni ho jmenuje "
                   "s manželkou Annou (č. 327) jako poddané panství Bechyně z Nuzic. Hajní žili v Nuzicích i jinde: "
                   "1766 je kmotrou v Nuzicích Anna Hajná, 1798 v Chrášťanech kmotr Josef Hajný. Dál: jeho úmrtí "
                   "před 1800 (Bechyně Z kn. 4 / kn. 23), sňatek s Annou před 1765 (Bechyně O kn. 3) a další děti "
                   "(rejstřík N kn. 4: Hagný Anna pag. 105, Jan 113, František 143 – ověřit rodiče). "
                   "Kolo 179: v Nuzicích **nezemřel I/1785 – VIII/1799** (Bechyně Z kn. 23, DigiArchiv 2077, adresa "
                   "sn. 76–82, pag. 187–193, každé jméno přečteno; oddíl Nuzice v té knize končí VIII/1799) ani ve "
                   "Hvožďanech V/1792 – VII/1800 → zemřel nejspíš před 1785 (Bechyně NZ kn. 4, bez rejstříku "
                   "zemřelých), mezi IX/1799 a VI/1800 (další kniha), nebo jinde. Sedlácký dům Hajných v Nuzicích "
                   "byl **čp. 23**: tam zemřeli Jan Hajný 12. 3. 1785 (3 roky ?), Václav, syn sedláka, 26. 10. 1790 "
                   "(14 let), Rozálie, dcera sedláka, 25. 1. 1792 (1 rok), Jan, syn sedláka, 29. 4. 1794 (několik dní), "
                   "Anna Hajná, selka, 16. 1. 1798 (38 let, hlavnice) a Josef, syn sedláka, 15. 12. 1798 (18 let, "
                   "hlavnice). Selka Anna (* asi 1760) je na matku Kateřiny (* 1765) mladá – sedlákem v čp. 23 byl "
                   "kolem 1790 nejspíš už Václavův syn (Matěj Hajný z Nuzic, svědek 1792 ?), nebo měl Václav druhou "
                   "ženu. Sňatek Václava s Annou není v Bechyni 1738–1784 (O kn. 3, DigiArchiv 2057, rejstřík H sn. 136): "
                   "Hajný Václav je tam jen 15. 10. 1742 (sn. 16, pag. 29 – mládenec Václav Hajný × Dorota, dcera "
                   "† Mikoláše Ševce (?), čtení vsí nejisté) a 5. 2. 1771 (sn. 98, pag. 188 – Václav, syn Jakuba Hajného, "
                   "z Hodonic (?) × Anna) – druhý je jiný Václav, první snad jiný, nebo náš v prvním manželství. "
                   "Sňatek s Annou proto hledat ve farnosti nevěsty."
                   " Kolo 180: ani v další knize zemřelých (Bechyně Z kn. 24, DigiArchiv 2078, 1800–1814, chronologicky za celou faru) **I – 16. VI/1800 není**; rejstřík zemřelých kn. 23 má Hajné jen v oddílu Nuzice (prošlý) a první strany kn. 23 (V–IX/1784, všechny obce) ho nemají → zemřel nejspíš před V/1784 (NZ kn. 4, DigiArchiv 2058), případně X–XII/1784 nebo IX–XII/1799."),
    327: dict(n="Anna", y="", st="doc",
              f=["žena Václava Hajného z Nuzic, poddaná panství Bechyně (1765)"],
              r=["bechyne_krest_katerina_hajna_1765"],
              note="Matka Kateřiny Hajné (č. 163), žena Václava Hajného (č. 326); podle křtu dcery Kateřiny "
                   "8. 8. 1765 v Bechyni („uxoris ejus Annae“). Rodné příjmení zápis neuvádí – zjistí se ze sňatku "
                   "s Václavem (před 1765, Bechyně O kn. 3 1738–1784) nebo z jejího úmrtí. Kolo 179: v rejstříku "
                   "oddaných Bechyně 1738–1784 sňatek Václava Hajného s Annou není (jen 1742 s Dorotou a 1771 jiný "
                   "Václav s jinou Annou) – svatba byla nejspíš ve farnosti nevěsty. „Anna Hajná, selka“ † 16. 1. 1798 "
                   "Nuzice čp. 23 ve věku 38 let je na Kateřininu matku příliš mladá."),
    164: dict(n="Matouš Marhoun", y="† před 1852", st="doc",
              f=["z Kočína čp. 21 (fara Bílá Hůrka, panství Hluboká)",
                 "obecní sluha (?) nebo domkář (?) v Kočíně – čtení nejisté",
                 "× Kateřina Hrádková (?) z Plané (?)",
                 "† před 15. 2. 1852 (křest vnučky M. Anny)"],
              r=["bila_hurka_krest_katerina_marhounova_1846", "bila_hurka_krest_vojtech_marhoun_1852", "bila_hurka_krest_marie_anna_marhounova_1852"],
              note="Otec Jana Marhouna (č. 82), dědeček Kateřiny Marhounové (č. 41). Jméno podle dvou křtů vnoučat "
                   "z 1852 v Kočíně (sn. 197): „syn † Ma-touše Marhauna“ (Vojtěch, syn Jana) a „syn † Matauše "
                   "Marhauna“ (M. Anna, dcera Josefa – Janova bratra). Při křtu vnučky Kateřiny 1846 jsem jméno četl "
                   "nejistě jako „Matiege“ (Matěj). Povolání je jednou nejspíš „obecní …“ (sluha ?), podruhé „Hauſ…“ "
                   "(domkář ?). Synové Jan a Josef, nejspíš i Matěj (kmotr 1846 a 1852) žili v Kočíně. "
                   "Kolo 174: v knize zemřelých Bílé Hůrky (Z kn. 9) jsem jeho úmrtí v Kočíně 1833–1850 nenašel (jen orientačně); "
                   "rejstřík fary úmrtí po roce 1830 neznačí. Zemřel nejspíš jinde, nebo 1831–1832."),
    165: dict(n="Kateřina Hrádková (?)", y="", st="doc",
              f=["z Plané (?) – čtení nejisté", "× Matouš Marhoun z Kočína"],
              r=["bila_hurka_krest_katerina_marhounova_1846", "bila_hurka_krest_vojtech_marhoun_1852", "bila_hurka_krest_marie_anna_marhounova_1852"],
              note="Matka Jana Marhouna (č. 82), babička Kateřiny Marhounové (č. 41). Ve dvou křtech vnoučat 1852 "
                   "„Matky Kateřiny rozené Hrádkowy (?) z Plany (?)“ – první písmeno příjmení vypadá v této ruce "
                   "stejně jako H ve slově Hluboká; při křtu 1846 „Kateřiny rozený … (?) z Planý (?) No 5 (?)“. "
                   "V roce 1852 je zapsaná bez křížku – snad ještě žila."),
    166: dict(n="Vavřinec Trnka", y="", st="doc",
              f=["podruh v Malém Záblatí čp. 37 (?) (1846)", "podruh v Dubném (?) čp. 7 (?) (1848)",
                 "podruh z Kočína (?) čp. 21 (?) (1852)",
                 "postavení: chudší – podruh", "× Marie Anna … (?) z Malého Záblatí",
                 "† před 20. 4. 1852 (?) – při křtu vnuka Vojtěcha s křížkem, čtení nejisté"],
              r=["bila_hurka_krest_katerina_marhounova_1846", "bila_hurka_krest_vojtech_marhoun_1852"],
              note="Otec Marie Trnkové (č. 83); podle křtu vnučky Kateřiny 1846 („dcera Lauricze Trnky, Podruha "
                   "z Malého Záblatj“) a stejně při křtu vnučky Rosiny 1848. Laurenc = Vavřinec."),
    167: dict(n="Marie Anna (rodné příjmení nečtené)", y="", st="doc",
              f=["z Malého Záblatí", "× Vavřinec Trnka, podruh",
                 "rozená Čermáková (?) z Chval…ovic (?) – jen podle křtu vnuka Vojtěcha 1852, čtení nejisté",
                 "† před 20. 4. 1852 (?) – při křtu vnuka Vojtěcha s křížkem, čtení nejisté"],
              r=["bila_hurka_krest_katerina_marhounova_1846", "bila_hurka_krest_vojtech_marhoun_1852"],
              note="Matka Marie Trnkové (č. 83); podle křtů vnuček Kateřiny 1846 a Rosiny 1848 („Matky M. Anny "
                   "rozený … z Malého Záblatj“). Rodné příjmení je v obou zápisech psáno drobně a zatím ho nečtu. "
                   "Kolo 171: při křtu vnuka Vojtěcha 1852 „Matky † (?) M. Anny rozené Čermákowy (?) z Chwal-…owic (?)“ "
                   "(snad Chvalešovice u Dřítně) – jediné a nejisté čtení, které se s „z Malého Záblatí“ z let 1846 a 1848 "
                   "neshoduje; proto zatím jen fakt s otazníkem."),
    168: dict(n="Šimon Kalin (Kadlec)", y="† 1827–1831", st="doc",
              f=["obecní sluha (1824: „w H…šlaw… (?)“, 1827 a 1831: „z …šlaw (?)“, 1839: „z Malessic“); syn Matouš bydlel 1824 v Malešicích čp. 17", "postavení: chudší – obecní sluha",
                 "× Alžběta Kovářová (?) z B…šlav (?)", "žil ještě 26. 7. 1827 (křest vnuka Jiřího bez křížku)",
                 "† mezi 26. 7. 1827 a 5. 5. 1831 – ne v Malešicích (Z kn. 9, VIII/1827 – IV/1831, orientačně)"],
              r=["bila_hurka_krest_jakub_kadlec_1839", "bila_hurka_krest_marie_anna_kalinova_1831", "bila_hurka_krest_matej_kadlec_1836", "bila_hurka_krest_frantisek_kadlec_1842", "bila_hurka_snatek_matous_kadlec_marie_anna_ouhledova_1824", "bila_hurka_krest_jiri_kadlec_1827"],
              note="Otec Matouše Kadlece (č. 84); podle křtů vnoučat 1831–1842 („Syn † Šimona Kalin, Obecnjho "
                   "Slauhy“). Ve všech čtyřech zápisech má příjmení „Kalin“, jeho syn Matouš „Kadlec“ – kolo 188 tím "
                   "opravilo dřívější čtení „Šimona Kadlece“ (1839). Snad šlo o dvojí jméno rodiny (Kalina / Kadlec). "
                   "První ze tří generací obecních sluhů – po něm Matouš v Malešicích a Jakub ve Zbudově. Kolo 189: při sňatku syna 1824 "
                   "„Šimona Kal… (?), obecního sluhy (?) w H…šlaw… (?)“, matka tam „Alžběta rozená Frontlíková (?)“ – čtení nejisté "
                   "a s pozdějším „Kovářová (?)“ nesouhlasí."),
    169: dict(n="Alžběta Kovářová (?)", y="", st="doc",
              f=["z B…šlav (? – jméno vsi nepřečteno)", "v roce 1839 nejspíš už po smrti (křížek čten nejistě)"],
              r=["bila_hurka_krest_jakub_kadlec_1839", "bila_hurka_krest_marie_anna_kalinova_1831", "bila_hurka_snatek_matous_kadlec_marie_anna_ouhledova_1824"],
              note="Matka Matouše Kadlece (č. 84), žena Šimona Kalina (Kadlece, č. 168); podle křtu vnuka Jakuba 1839 a vnučky M. Anny 1831. "
                   "Rodné příjmení i ves jsou v zápisu špatně čitelné („rozený Kowařowý (?) z B…šlaw (?)“)."),
    170: dict(n="Matěj Ouhleda", y="", st="doc",
              f=["podruh v Malešicích čp. 10 (1824, 1839)", "postavení: chudší – podruh",
                 "† mezi 13. 1. 1824 (sňatek dcery, bez křížku) a 26. 7. 1827 (křest vnuka Jiřího, s křížkem)"],
              r=["bila_hurka_krest_jakub_kadlec_1839", "bila_hurka_snatek_matous_kadlec_marie_anna_ouhledova_1824", "bila_hurka_krest_jiri_kadlec_1827"],
              note="Otec Marie Anny Ouhledové (č. 85); podle křtu vnuka Jakuba Kadlece 1839 („Matiege Auhledy, "
                   "Podruha z Malessic No 10“). Podruh bydlel v cizím domě a živil se prací pro druhé."),
    171: dict(n="Anna Kmílová (?)", y="", st="doc",
              f=["z Malešic"],
              r=["bila_hurka_krest_jakub_kadlec_1839", "bila_hurka_snatek_matous_kadlec_marie_anna_ouhledova_1824"],
              note="Matka Marie Anny Ouhledové (č. 85), žena Matěje Ouhledy (č. 170); podle křtu vnuka Jakuba "
                   "Kadlece 1839. Rodné příjmení je špatně čitelné („Kmílowý“ ?)."),
    91: dict(n="Johanna Ježková", y="asi 1820–1876", st="doc",
             f=["* asi 1820 (při úmrtí 1876 56 let)", "svobodná, podruhyně v Olešníku čp. 4 (1873, 1875) a čp. 32 (1874)",
                "postavení: chudší – podruhyně", "dcera Matouše Ježka, podruha v Olešníku",
                "† 19. 11. 1876 Olešník čp. 36, 56 let, příčina: dušnost"],
             r=["zahaji_krest_anna_jezkova_1873", "zahaji_krest_matej_jezek_1874", "zahaji_krest_vaclav_jezek_1875",
                "zahaji_umrti_vaclav_jezek_1875", "zahaji_umrti_johanna_jezkova_1876",
                "zahaji_krest_frantisek_jezek_1877", "zahaji_snatek_frantisek_jezek_marie_kadlecova_1900"],
             note="Matka Terezie Ježkové (č. 45) a ještě jedné dcery Anny. Byla svobodná podruhyně – bydlela "
                  "v podnájmu v různých domcích Olešníka (čp. 4, 32, 36). Zemřela 19. 11. 1876 ve věku 56 let na "
                  "dušnost, tři měsíce před narozením vnuka Františka (č. 22); den před smrtí ji zaopatřil kaplan "
                  "Josef Bartoš. Úmrtní zápis uvádí jejího otce Matouše jako „podruha ze Zlivě“."),
    92: dict(n="Jakub Kadlec", y="* asi 1815", st="doc",
             f=["* asi 1815 (23 let při sňatku 1838), z Bohunic (?) u Týna nad Vltavou",
                "× 6. 11. 1838 Týn nad Vltavou, Kateřina Maršíková", "tesařský tovaryš (1838)",
                "tesař ve Zvěrkovicích čp. 17 (fara Týn nad Vltavou) (1844)",
                "nájemník ve „Vltavo-Týně“ čp. 17 (1873, 1878) – Týn nad Vltavou (?)", "postavení: chudší – nájemník",
                "syn Vojtěcha Kadlece, chalupníka (později půlsedláka) z Bohunic čp. 19, a Anny Michalové z Bohunic "
                "(† 1829; ve sňatku 1838 a křtu syna 1844 je jako matka zapsaná nevlastní matka Marie Petrůšková / "
                "Petrýšková (?) z Temelína (?), druhá žena Vojtěcha)"],
             r=["tyn_krest_jan_kadlec_1844", "dub_krest_marie_kadlecova_1878", "tyn_snatek_jakub_kadlec_katerina_marsikova_1838", "tyn_krest_vojtech_kadlec_1839", "tyn_krest_jakub_kadlec_1815", "tyn_umrti_anna_kadlecova_1829"],
             note="Otec Vojtěcha Kadlece (č. 46); podle křtu vnučky Marie v Dubu 1878 („manželský syn Jakuba Kadlece, "
                  "nájemníka z Vltavo-Týna čís. 17“). Při křtu syna Jana 1844 tesař ve Zvěrkovicích (dnes část "
                  "Temelína), bydlel v domě tchána Václava Maršíka čp. 17. Podle rejstříků narozených fary Týn měl "
                  "s Kateřinou ve Zvěrkovicích dalších dětí: Anna 9. 7. 1842, Jan 11. 5. 1844, Kateřina 25. 9. 1846, "
                  "František 23. 8. 1849 a Matěj 31. 1. 1852 (čp. 17); kromě Jana zápisy nečteny. Jeho otec Vojtěch "
                  "byl půlsedlákem v Bohunicích (u Týna); v Bohunicích čp. 19 žil v 50. letech Martin Kadlec, snad "
                  "Jakubův bratr. Oženil se 6. 11. 1838 jako třiadvacetiletý tesařský tovaryš – otec Vojtěch k tomu "
                  "dal svolení, protože Jakub ještě nebyl plnoletý (24 let); první známé dítě Vojtěch se narodilo "
                  "za půl roku. Matka je ve sňatku zapsána jako „Marie Petrůšk[ová] (?) z Temelín[ce] (?)“. "
                  "Téměř jistě je to Jakub narozený 31. 7. 1815 v Bohunicích čp. 19 chalupníkovi Vojtěchu Kadlecovi "
                  "(N Týn kn. 8, sn. 95) – ten zápis jako matku uvádí Annu, dceru Matěje Michala z Bohunic. "
                  "Stejnou matku mají všichni jeho sourozenci narození v čp. 19 – Matěj 1820, Marianna 1822, Anna 1825 "
                  "a Václav 1827; jiný Jakub se Vojtěchovi v letech 1808–1815 ani 1819–1831 nenarodil a úmrtí malého "
                  "Jakuba v Bohunicích 1815 – IV/1816 ani 1817–1829 není. Anna Michalová zemřela 5. 9. 1829, Marie "
                  "z Temelína tedy byla Vojtěchova druhá žena a Jakubova nevlastní matka. Pozor: s Jakubem Kadlecem ze Zbudova (č. 42) jde o jiného člověka – ten byl synem "
                  "Matouše z Malešic."),
    93: dict(n="Kateřina Maršíková", y="* asi 1814", st="doc",
             f=["* asi 1814 (24 let při sňatku 1838)",
                "× 6. 11. 1838 Týn nad Vltavou, Jakub Kadlec",
                "ze Zvěrkovic čp. 17 (v Dubu zapsáno „z Jarkovic čp. 17“)",
                "dcera Václava Maršíka, tesaře ze Zvěrkovic čp. 17, a Marianny Lambuškové (?) z Hněvkovic"],
             r=["tyn_krest_jan_kadlec_1844", "dub_krest_marie_kadlecova_1878", "tyn_snatek_jakub_kadlec_katerina_marsikova_1838", "tyn_krest_vojtech_kadlec_1839"],
             note="Matka Vojtěcha Kadlece (č. 46), žena Jakuba Kadlece (č. 92); podle křtu vnučky Marie 1878 a křtu "
                  "syna Jana 1844. Ve křtech vnoučat v Dubu (1873, 1878) je „z Jarkovic čís. 17“ – podle křtu syna "
                  "1844 jde o Zvěrkovice čp. 17, dům jejího otce, tesaře Václava Maršíka. Při sňatku 1838 už její "
                  "matka nežila (v zápisu jen „a + N.“), přesto ji křest syna Jana 1844 jmenuje jako Mariannu, "
                  "selskou dceru z Hněvkovic."),
    94: dict(n="Jakub Valhoda", y="1801 – 1869", st="doc",
             f=["* 18. 7. 1801 Radkov čp. 16 (panství Chotoviny, fara Borotín)", "pokřtěn týž den",
                "zedník (?) v Dubu čp. 30 (1848), domkář v Dubu čp. 30, od 1853 v Dubu čp. 13",
                "postavení: chudší – domkář",
                "syn Jana Valhody, sluhy v Radkově čp. 16 (1801), a Magdaleny rozené Falatové",
                "× 12. 4. 1853 Dub, Marianna Kroupová (?) (ženich vdovec, 2. sňatek)",
                "† 5. 12. 1869 Dub čp. 13, 68 let, příčina: sešlost věkem (marasmus senilis)"],
             r=["borotin_krest_jakub_valhoda_1801", "dub_krest_terezie_valhodova_1848", "dub_umrti_marie_valhodova_1852",
                "dub_snatek_jakub_valhoda_marianna_kroupova_1853", "dub_umrti_josef_valhoda_1869",
                "dub_umrti_jakub_valhoda_1869", "dub_krest_josef_kadlec_1873", "dub_krest_marie_kadlecova_1878"],
             note="Otec Terezie Valhodové (č. 47). Narodil se 18. 7. 1801 v Radkově čp. 16 u Tábora, synem sluhy "
                  "Jana Valhody; Radkov patřil k panství Chotoviny, ale do fary Borotín – proto ho pozdější zápisy "
                  "uvádějí jako rodáka „z Chotovin“ (asi 70 km od Dubu). Do Dubu se přiženil do domku čp. 30, "
                  "který patřil otci jeho ženy, domkáři Štěpánovi (?) Květoňovi. "
                  "Při křtu dcery 1848 zapsán jako zedník (?). Žena Marie zemřela 9. 3. 1852 na tyfus; 12. 4. 1853 "
                  "se jako 52letý vdovec znovu oženil s 50letou Mariannou, dcerou zemřelého sedláka Matěje Kroupy (?) "
                  "z Dubu čp. 5, a bydlel pak v domku čp. 13. Tam zemřel 5. 12. 1869 sešlostí věkem; v témže domě se "
                  "1873 a 1875 narodila vnoučata Josef a Josefa Kadlecovi. Ve sňatku 1853 jsou jeho rodiče zapsáni "
                  "stejně jako v jeho křtu 1801 – otec Jan, sluha z Radkova čp. 16, matka Magdalena rozená Falatová "
                  "(tam „z Červeného Záhoří (?) čp. 15“); při křtu dcery 1848 byl otec zapsán „z Chotovin čp. 20“ "
                  "a matka „Lavičková (?) z Moravče“ (čteno nejistě). Jeho první svatbu (asi 1834–1835) jsme v Dubu "
                  "nenašli – mohla být v Borotíně nebo v Chotovinách. Stopa: "
                  "v červenci 1852 zemřelo v Dubu čp. 41 dítě Kateřiny rozené Valhodové „z Dubu čp. 30“ – snad "
                  "Jakubova příbuzná, zatím nevíme."),
    95: dict(n="Marie Květoňová", y="asi 1802 – 1852", st="doc",
             f=["* asi 1802 (při úmrtí 1852 50 let)",
                "z Dubu čp. 30 (1848); v křtech vnoučat 1873–1878 „z Oujezdce“ (Újezdec u Dubu)",
                "dcera Štěpána (?) Květoně, domkáře z Dubu čp. 30, a Anny Vypatové (?) z Újezdce čp. 19",
                "† 9. 3. 1852 Dub čp. 30, 50 let, příčina: tyfus"],
             r=["dub_krest_terezie_valhodova_1848", "dub_umrti_marie_valhodova_1852", "dub_krest_josef_kadlec_1873",
                "dub_krest_marie_kadlecova_1878"],
             note="Matka Terezie Valhodové (č. 47), žena Jakuba Valhody (č. 94). Podle křtu dcery Terezie 1848 byla "
                  "dcerou domkáře Štěpána (?) Květoně z Dubu čp. 30 a Anny rozené Vypatové (?) z Újezdce čp. 19 – obojí "
                  "statek Dub. V křtech vnoučat 1873–1878 se o ní píše „rozená Květoň z Oujezdce“: Újezdec je ves fary "
                  "Dub asi 3 km od Dubu, odkud byla její matka (snad se tam i narodila). Zemřela 9. 3. 1852 v Dubu "
                  "čp. 30 na tyfus, bylo jí 50 let; dceři Terezii byly čtyři roky. V zápisu o úmrtí vnuka Josefa 1869 "
                  "ji písař zapsal jako „Marii rozenou Výšatovou (?) z Oujezdce“ – nejspíš zaměnil příjmení její "
                  "matky (Vypatová ?)."),
    184: dict(n="Vojtěch Kadlec", y="* 1781", st="doc",
              f=["* 13. 4. 1781 Bohunice čp. 19 (fara Týn nad Vltavou; při sňatku 1808 zapsáno 24 let, ve skutečnosti 27)",
                 "sourozenci Anna (* 1784) a Matěj (* 1787), oba Bohunice čp. 19",
                 "∞ 7. 6. 1808 Týn nad Vltavou (Bohunice čp. 19) – Anna Michalová, 20 let",
                 "chalupník v Bohunicích čp. 19 u Týna nad Vltavou (1808–1827)",
                 "půlsedlák v Bohunicích čp. 19 (1839, 1844)", "postavení: střední – půlsedlák",
                 "syn Jakuba Kadlece, chalupníka z Bohunic († 1814), a Marianny Bodlákové (?) ze Smilovic († 1822)",
                 "manželka Anna Michalová z Bohunic († 5. 9. 1829), po její smrti Marie Petrůšková (?) z Temelína (?) "
                 "(jako manželka 1838–1844)",
                 "děti v čp. 19: Matěj (1811–1815), Tomáš (1813–1814), Jakub (1815), Marianna (1818–1819), Matěj (1820)"
                 ", Marianna (1822), Anna (1825–1828), Václav (1827)"],
              r=["tyn_snatek_vojtech_kadlec_anna_michalova_1808", "tyn_krest_matej_kadlec_1811", "tyn_krest_tomas_kadlec_1813",
                 "tyn_krest_jan_kadlec_1844", "tyn_krest_vojtech_kadlec_1839", "tyn_snatek_jakub_kadlec_katerina_marsikova_1838", "tyn_krest_jakub_kadlec_1815",
                 "tyn_krest_matej_kadlec_1820", "tyn_krest_marianna_kadlecova_1822", "tyn_krest_anna_kadlecova_1825",
                 "tyn_krest_vaclav_kadlec_1827", "tyn_umrti_anna_kadlecova_1829", "tyn_umrti_anna_kadlecova_1828", "tyn_umrti_marie_anna_kadlecova_1819", "tyn_umrti_tomas_kadlec_1814", "tyn_umrti_matej_kadlec_1815", "tyn_umrti_jakub_kadlec_1814", "tyn_umrti_marianna_kadlecova_1822", "tyn_krest_marianna_kadlecova_1818", "tyn_krest_anna_kadlecova_1784", "tyn_krest_matej_kadlec_1787", "tyn_krest_vojtech_kadlec_1781"],
              note="Otec Jakuba Kadlece (č. 92); podle křtu vnuka Jana 1844 („syn Wojtěcha Kadlece půlsedláka "
                   "z Bohunic“ – název obce čten nejistě). Kmotrem téhož Jana byl „Vojtěch Kadlec, půlsedlák z Bohunic "
                   "čp. 19“ – nejspíš on sám, nebo stejnojmenný syn. Po něm měl jméno vnuk Vojtěch (č. 46); i u jeho "
                   "křtu 1839 byl kmotrem „Wojtěch Kadlec pulsedl. z Bohunic N. 19 a Marie manželka“ a otec Jakub je "
                   "tu zapsán jako syn Vojtěcha z Bohunic čp. 19. Oženil se 7. 6. 1808 v Týně nad Vltavou (24 let, "
                   "chalupník z Bohunic čp. 19, syn Jakuba z Bohunic a Marianny „Lodákové (?)“ ze Smilovic) s Annou, "
                   "20letou dcerou chalupníka Matěje Michala z Bohunic. První děti: Matěj 20. 3. 1811 a Tomáš "
                   "26. 11. 1813 (celé Bohunice VI/1808 – XII/1813 prošlé, jiné dítě v čp. 19 není). V roce 1815 (křest "
                   "syna Jakuba, pravděpodobně č. 92) byl Vojtěch v Bohunicích čp. 19 chalupníkem a manželkou mu byla Anna, "
                   "dcera Matěje Michala z Bohunic čp. 44. Křty dalších dětí v čp. 19 (Matěj 1820, Marianna 1822, Anna 1825, "
                   "Václav 1827 – celé Bohunice 1819–1831 prošlé) jmenují vždy tutéž matku Annu a Vojtěcha jako syna "
                   "† Jakuba, chalupníka z Bohunic, a Marianny Bodlákové (?) ze Smilovic (příjmení čteno nejistě: "
                   "„Lodakowý“, „Bodlák“; 1825 už zemřelé). Otec Jakub zemřel 16. 12. 1814 jako výminkář v čp. 19 "
                   "(80 let), matka nejspíš 29. 10. 1822 tamtéž (80 let). Ze dětí zemřeli malí Tomáš 1814, Matěj 1815, "
                   "Marianna 1819 (narozená 5. 3. 1818) a Anna 1828. Žena Anna zemřela 5. 9. 1829 ve 40 letech. Od roku 1838 je jeho ženou "
                   "Marie Petrůšková (?) z Temelína (?) – kmotrou vnuků 1839 a 1844 jako „Marie manželka“; Vojtěch se "
                   "tedy oženil podruhé mezi zářím 1829 a rokem 1838. Druhý sňatek v Týně 1818–1840 není (rejstřík "
                   "ženichů K čten celý) – snad ve faře nevěsty (Temelín). Porodní bábou při křtu 1815 byla Marianna Kadlecová "
                   "z Bohunic. Stopa: matkou Václava Dvořáka z Bohunic čp. 52 (syna † Jana, chalupníka z čp. 10) je "
                   "v zápisech 1823–1830 také „Marianna Bodlák ze Smilovic“ – snad tatáž žena (dvakrát vdaná) nebo "
                   "příbuzná. Jeho křest je v knize narozených Týn 1769–1792 (sn. 91): narodil se a byl pokřtěn "
                   "13. 4. 1781 v Bohunicích čp. 19 jako syn Jakuba Kadlece, chalupníka, „(děd Tomáš)“, a Marianny, "
                   "dcery Vojtěcha Bodláka; svědkem byl rychtář Jiří Kadlec. Při sňatku 1808 mu tedy bylo 27 let, "
                   "ne 24. Mladší sourozenci Anna (1784) a Matěj (1787) se narodili v témže domě."),
    185: dict(n="Anna Michalová", y="asi 1788 – 1829", st="doc",
              f=["* asi 1788 Bohunice u Týna nad Vltavou (při sňatku 1808 20 let, při úmrtí 1829 40 let)",
                 "dcera Matěje Michala, chalupníka (později výminkáře) z Bohunic čp. 44, a Johanny Dvořákové (?) z Bohunic",
                 "∞ 7. 6. 1808 Týn nad Vltavou – Vojtěch Kadlec, chalupník v Bohunicích čp. 19",
                 "děti: Matěj (1811–1815), Tomáš (1813–1814), Jakub (1815), Marianna (1818–1819), Matěj (1820), "
                 "Marianna (1822), Anna (1825–1828), Václav (1827)",
                 "† 5. 9. 1829 Bohunice čp. 19, 40 let, příčina zapálení střev (?)"],
              r=["tyn_snatek_vojtech_kadlec_anna_michalova_1808", "tyn_krest_matej_kadlec_1811", "tyn_krest_tomas_kadlec_1813",
                 "tyn_krest_jakub_kadlec_1815", "tyn_krest_matej_kadlec_1820", "tyn_krest_marianna_kadlecova_1822",
                 "tyn_krest_anna_kadlecova_1825", "tyn_krest_vaclav_kadlec_1827", "tyn_umrti_anna_kadlecova_1829", "tyn_umrti_anna_kadlecova_1828", "tyn_umrti_marie_anna_kadlecova_1819", "tyn_umrti_tomas_kadlec_1814", "tyn_umrti_matej_kadlec_1815", "tyn_krest_marianna_kadlecova_1818"],
              note="Matka Jakuba Kadlece (č. 92), žena Vojtěcha Kadlece (č. 184). Vzali se 7. 6. 1808 v Týně nad "
                   "Vltavou (O Týn kn. 24): Anna, 20 let, dcera chalupníka Matěje Michala z Bohunic a Johanny rozené "
                   "Dvořákové (?). V Bohunicích čp. 19 se jim narodilo nejméně osm dětí – Matěj 1811, Tomáš 1813, "
                   "Jakub 31. 7. 1815 (ve křtu „Anna, dcera Matěje Michálka (?)“), Marianna 5. 3. 1818, Matěj 1820, "
                   "Marianna 1822, Anna 1825 a Václav 1827 (1827 „z Bohunic čp. 44“). Čtyři z nich zemřely malé: "
                   "Tomáš 1814 (½ roku), Matěj 1815 (4 roky – necelý týden po narození Jakuba), Marianna 1819 "
                   "(10 měsíců) a Anna 1828 (2½ roku; v zápisu „dcera Vojtěcha Kadlce a Anny Michalové rozené "
                   "z Bohunic“). Anna zemřela 5. 9. 1829 v Bohunicích čp. 19, bylo jí 40 let (Z Týn kn. 32). "
                   "Sňatek Jakuba 1838 a křty jeho synů 1839 a 1844 jako jeho matku uvádějí Marii Petrůškovou / "
                   "Petrýškovou (?) z Temelína (?) – to byla Vojtěchova druhá žena, s níž se oženil až po Annině smrti, "
                   "tedy Jakubova nevlastní matka (farář zapsal tu, která tehdy byla Vojtěchovou ženou). Její bratr "
                   "Václav Michal byl chalupníkem v Bohunicích čp. 44 (děti 1820, 1825, 1828)."),
    186: dict(n="Václav Maršík", y="", st="doc",
              f=["tesař ve Zvěrkovicích čp. 17 (1844)", "postavení: řemeslník – tesař"],
              r=["tyn_krest_jan_kadlec_1844", "tyn_krest_vojtech_kadlec_1839", "tyn_snatek_jakub_kadlec_katerina_marsikova_1838"],
              note="Otec Kateřiny Maršíkové (č. 93); podle křtu vnuka Jana 1844 („Kateřina dcera Wáclawa Maršíka "
                   "tesaře ze Zwěrkowic na Tejnsku N. 17“). V jeho domě čp. 17 se rodily děti dcery Kateřiny a zetě "
                   "Jakuba Kadlece, také tesaře; tesařem byl i vnuk Vojtěch (č. 46)."),
    187: dict(n="Marianna Lambušková (?)", y="† před 1838", st="doc",
              f=["selská dcera z Hněvkovic (u Týna nad Vltavou)"],
              r=["tyn_krest_jan_kadlec_1844", "tyn_krest_vojtech_kadlec_1839", "tyn_snatek_jakub_kadlec_katerina_marsikova_1838"],
              note="Matka Kateřiny Maršíkové (č. 93), žena Václava Maršíka (č. 186); podle křtu vnuka Jana 1844 "
                   "(„Marianny sedlské dcery N. Lambušky z Hněwkowic“ – příjmení čteno nejistě, otec bez jména). "
                   "Při sňatku dcery 6. 11. 1838 už nežila („a + N.“). "
                   "Ve křtu vnuka Vojtěcha 1839 je zapsána jako „Marie“ s příjmením špatně čitelným (Pau-/Laušků ?)."),
    648: dict(n="Matěj Žemlička", y="† 1732", st="prob",
              f=["z Velké Doubravy, fara Chrášťany, panství Koloděje", "šenkýř (caupo) v Doubravě (1732)",
                 "† II/1732 Velká Doubrava, pohřben v Chrášťanech u sv. Bartoloměje (den ve hřbetu knihy, věk neuveden)"],
              r=["chrastany_snatek_vaclav_zemlicka_vorsila_1735", "chrastany_umrti_matej_zemlicka_1732", "tyn_krest_vaclav_zemlicka_1708"],
              note="Otec Václava Žemličky (č. 324): při sňatku 13. 2. 1735 je ženich „Wenceslaus defuncti Mathiae Zemlička ex Daubrava "
                   "legitimus filius“ (Chrášťany 4125 sn. 257, pag. 913). Svědkem byl mj. Pavel Žemlička – snad příbuzný. Stav `prob` "
                   "jako u syna. Kolo 214: úmrtí nalezeno – II/1732 „Mathias Zemlička Caupo ex Daubrava“ (4125 sn. 332, pag. 1303); "
                   "zemřelí IV/1731 – IV/1735 prošlí s dokladem, jiný dospělý Matěj Žemlička tam není. Kolo 217: Václavův křest "
                   "6. 9. 1708 „Z Welké Daubrawy … Parens Matiej Ziemlička, Mater Anna“ (Týn 8097 sn. 298) → manželka Anna (č. 649). "
                   "V Doubravě žil i Pavel Žemlička s ženou Annou (syn Jan * 26. 5. 1712, 8097 sn. 344) – snad Matějův bratr. "
                   "Dál: Matějův sňatek s Annou (asi 1695–1708, Týn 8097 oddaní od sn. ~475) a další děti (křty Týn 8097)."),
    649: dict(n="Anna", y="", st="prob",
              f=["manželka Matěje Žemličky z Velké Doubravy (1708)"],
              r=["tyn_krest_vaclav_zemlicka_1708"],
              note="Matka Václava Žemličky (č. 324): při jeho křtu 6. 9. 1708 „Parens Matiej Ziemlička, Mater Anna“ (Týn 8097 sn. 298). "
                   "Rodné příjmení zatím neznámé – najde se v zápisu sňatku s Matějem (Týn 8097 oddaní, asi 1695–1708)."),
    650: dict(n="Václav Würgler (?)", y="", st="prob",
              f=["pastýř ve Velké Doubravě (1735)"],
              r=["chrastany_snatek_vaclav_zemlicka_vorsila_1735"],
              note="Otec Voršily (č. 325): při jejím sňatku 13. 2. 1735 „Wenceslai Würgler (?) pastoris ex Daubrava“ (Chrášťany 4125 "
                   "sn. 257, pag. 913). Příjmení čteno nejistě; pastýři se často stěhovali, takže v Doubravě nemusel žít dlouho."),
    368: dict(n="Jakub Kadlec", y="1740 – 1814", st="doc",
              f=["* 2? (mezi 22. a 26.) 7. 1740 Bohunice u Týna nad Vltavou – křest „Jacobus, syn Tomáše "
                 "Buchtela (= Kadlece), sedláka z Bohunic, a Ludmily“ (při úmrtí 1814 uvedeno 80 let → asi 1734)",
                 "chalupník („gazarius“) v Bohunicích čp. 19 u Týna nad Vltavou (1781)",
                 "půlsedlák („½ rustici“) v Bohunicích čp. 19 u Týna nad Vltavou (1784)",
                 "chalupník v Bohunicích u Týna nad Vltavou (1808), pak výminkář v Bohunicích čp. 19",
                 "postavení: střední – chalupník v Bohunicích",
                 "∞ 13. 11. 1768 Týn nad Vltavou – Marie Anna (Marianna) Bodláková ze Smilovic, dcera † Vojtěcha",
                 "manželka Marianna Bodláková (sňatek 1768, křty dětí 1781–1787)",
                 "děti v čp. 19: Vojtěch (* 13. 4. 1781), Anna (* 1. 5. 1784), Matěj (* 18. 1. 1787)",
                 "syn Tomáše Kadlece z Bohunic (sňatek 1768: „Jacobus filius Thomae Kadlec“; křty 1781 a 1787)",
                 "sourozenci Marie Anna (∞ 1766) a Tomáš (∞ 1770)",
                 "† 16. 12. 1814 Bohunice čp. 19, 80 let, výminkář"],
              r=["tyn_krest_jakub_kadlec_1815", "tyn_krest_matej_kadlec_1820", "tyn_krest_marianna_kadlecova_1822",
                 "tyn_krest_anna_kadlecova_1825", "tyn_krest_vaclav_kadlec_1827", "tyn_snatek_vojtech_kadlec_anna_michalova_1808", "tyn_krest_matej_kadlec_1811", "tyn_krest_tomas_kadlec_1813", "tyn_umrti_jakub_kadlec_1814", "tyn_umrti_marianna_kadlecova_1822", "tyn_krest_marianna_kadlecova_1818", "tyn_krest_anna_kadlecova_1784", "tyn_krest_matej_kadlec_1787", "tyn_krest_vojtech_kadlec_1781", "tyn_snatek_jakub_kadlec_marianna_bodlakova_1768", "tyn_snatek_josef_skopec_dorota_bodlakova_1780", "tyn_krest_jakub_buchtel_1740"],
              note="Otec Vojtěcha Kadlece (č. 184), dědeček Jakuba (č. 92). Známe ho ze sňatku syna Vojtěcha 1808 "
                   "(„syn Jakuba chalupníka z Bohunic“, bez křížku – tehdy žil) a ze křtů vnoučat v Bohunicích čp. 19: "
                   "1811, 1813 a 1815 jako Jakub (bez zmínky o úmrtí), od 1820 vždy „† Jakub, chalupník z Bohunic“. "
                   "Zemřel 16. 12. 1814 v Bohunicích čp. 19 jako výminkář, bylo mu 80 let (Z Týn kn. 31) – narodil se "
                   "tedy kolem roku 1734 a synovi Vojtěchovi bylo asi 50. V čp. 19 hospodařil před synem Vojtěchem "
                   "a na stáří tu žil na výminku. Porodní bábou u vnoučat 1811–1815 byla Marianna Kadlecová "
                   "z Bohunic – snad jeho žena (č. 369), která v témže domě zemřela 1822 jako vdova a výminkářka. "
                   "V knize narozených Týn 1769–1792 je v Bohunicích čp. 19 už v roce 1781 jako chalupník („gazarius“): "
                   "13. 4. 1781 se mu s manželkou Mariannou, dcerou Vojtěcha Bodláka, narodil syn Vojtěch (č. 184), "
                   "1. 5. 1784 (to už „půlsedlák“) dcera Anna a 18. 1. 1787 syn Matěj. S Mariannou se oženil už "
                   "13. 11. 1768 v Týně (NOZ Týn kn. 4, sn. 327): „Jakub, syn Tomáše Kadlece, rodem z Bohunic“ "
                   "a „Marie Anna, dcera zemřelého Vojtěcha Bodláka, rodem ze Smilovic“, svědkem byl Jiří Kadlec. "
                   "Starší děti než Vojtěch se tedy nejspíš rodily 1769–1780 (zatím nehledané). Jeho otcem byl Tomáš "
                   "Kadlec (č. 736) – vedle sňatku to uvádějí i křty Vojtěcha 1781 („děd Tomáš“) a Matěje 1787 („syn "
                   "Tomáše“). Jen křest Anny 1784 má „(děd Jiří)“ a svědka „Jiří Kadlec, děd (?)“ – chyba písaře. "
                   "Tomášovy další děti: Marie Anna (sňatek 23. 11. 1766) a Tomáš (sňatek 12. 6. 1770). "
                   "25. 1. 1780 byl Jakub svědkem na svatbě švagrové Doroty Bodlákové s Josefem Skopcem, kteří pak "
                   "bydleli u něj v čp. 19. "
                   "Jiří Kadlec byl v těch letech bohunický rychtář („Pagi Judex“ 1781, „Judex“ 1781, „Juratus“ 1781, "
                   "„Scabinus“ 1782, „Rychtář“ 1787) a se ženou Rosinou častý kmotr v Bohunicích – snad Jakubův strýc "
                   "nebo bratr. Sám Jakub byl 29. 6. 1781 svědkem při křtu v Bohunicích čp. 12. Věk: při úmrtí 1814 "
                   "„80 let“ (* asi 1734) – se sňatkem 1768 to sedí, jen manželce bylo při posledních porodech přes 40. "
                   "Křest: v týnských křtech XII/1733 – VII/1740 (NOZ Týn kn. 3, sn. 101–173, čteno s dokladem) je "
                   "jediný Jakub, syn Tomáše, z Bohunic – pokřtěný v červenci 1740 (sn. 173, den „2?“, mezi 22. a 26. 7.) "
                   "jako syn „Tomáše Buchtela, sedláka z Bohunic, a Ludmily“. Tomáš Kadlec („Karlec“) se 1. 2. 1733 oženil "
                   "s Ludmilou, dcerou Matěje Buchtela, a ve křtech dětí ho farář psal po ženině gruntu (Tomáš 1735, "
                   "Václav 1738, Jakub 1740; u Tomáše i Jakuba stejní svědci Václav Brom a Anna Masařová). Že „Tomáš "
                   "Buchtel“ je Tomáš Kadlec, potvrdila úmrtí rodičů 1771 v Bohunicích čp. 19 (Tomáš jako „Thomas "
                   "Buchtele“, Ludmila jako „vdova po † Tomáši Kadlecovi“, Z Týn kn. 29) – je to tedy Jakubův křest "
                   "a při úmrtí mu přidali asi šest let, což je u starých lidí v matrikách běžné."),
    369: dict(n="Marianna Bodláková", y="1744 – 1822", st="doc",
              f=["ze Smilovic u Týna nad Vltavou (ves týnské fary)",
                 "dcera † Vojtěcha Bodláka ze Smilovic (sňatek 1768: „filia post defunctum Adalbertum Bodlak“; "
                 "křest syna Vojtěcha 1781)",
                 "* 1? (asi 13.). 1. 1744 Smilovice – křest „Mariana, dcera Vojtěcha Bodláka, sedláka ze Smilovic, "
                 "a Alžběty“ (při úmrtí 1822 uvedeno 80 let → asi 1742)",
                 "∞ 13. 11. 1768 Týn nad Vltavou – Jakub Kadlec z Bohunic, syn Tomáše",
                 "sestry Dorota (∞ 1780 Josef Skopec, Bohunice čp. 19) a nejspíš Veronika (∞ 1777 Jan Brom alias "
                 "Dvořák z Bohunic)",
                 "† 29. 10. 1822 Bohunice čp. 19, 80 let, vdova a výminkářka, příčina souchotiny (?) – zapsaná "
                 "jako „Marye Kadlčová“, nejspíš ona"],
              r=["tyn_krest_jakub_kadlec_1815", "tyn_krest_matej_kadlec_1820", "tyn_krest_marianna_kadlecova_1822",
                 "tyn_krest_anna_kadlecova_1825", "tyn_krest_vaclav_kadlec_1827", "tyn_snatek_vojtech_kadlec_anna_michalova_1808", "tyn_krest_tomas_kadlec_1813", "tyn_umrti_marianna_kadlecova_1822", "tyn_umrti_jakub_kadlec_1814", "tyn_krest_marianna_kadlecova_1818", "tyn_krest_anna_kadlecova_1784", "tyn_krest_matej_kadlec_1787", "tyn_krest_vojtech_kadlec_1781", "tyn_snatek_jakub_kadlec_marianna_bodlakova_1768", "tyn_snatek_josef_skopec_dorota_bodlakova_1780", "tyn_krest_marianna_bodlakova_1744"],
              note="Matka Vojtěcha Kadlece (č. 184), žena Jakuba Kadlece (č. 368). Rodné příjmení je v knihách "
                   "po roce 1800 psané různě a čtené nejistě: "
                   "1808 (sňatek syna) „rozené Lodák (?) ze Smilowic“, 1813 „Bodlák (?) z Smilowic“, "
                   "1815 „Marianny Kadlcových (?) ze Smilowic“, 1820 „Lodakowý (?)“, 1825 a 1827 „Bodlák (?) ze "
                   "Smilowic“; ve křtu 1825 už s křížkem (zemřelá), 1822 snad také. Nejspíš je to „Marye Kadlčová, "
                   "vdova výminkářka“, která zemřela 29. 10. 1822 v Bohunicích čp. 19 ve věku 80 let (Z Týn kn. 32) – "
                   "dům i postavení sedí s manželem Jakubem († 1814 tamtéž jako výminkář), jen křestní jméno je "
                   "zapsané jako Marie. Podle věku by se narodila kolem roku 1742; křest se našel v lednu 1744 "
                   "(NOZ Týn kn. 3, sn. 205: „Mariana, dcera Vojtěcha Bodláka, sedláka ze Smilovic, a Alžběty“, den "
                   "„1?“, mezi 10. a 15. 1.) – věk při úmrtí byl o dva roky nadsazený. Stejně („Marianna Bodlák ze "
                   "Smilovic“) je v letech 1823–1830 zapsaná matka Václava Dvořáka, chalupníka v Bohunicích čp. 52, "
                   "syna † Jana Dvořáka z čp. 10 – nejspíš záměna za její sestru Veroniku: Jan Dvořák alias Brom "
                   "z Bohunic čp. 10 si 19. 10. 1777 vzal Veroniku, dceru Vojtěcha Bodláka ze Smilovic (O Týn kn. 22, "
                   "sn. 19). "
                   "Rodné příjmení „Bodlak“ je čitelně zapsané ve křtech jejích dětí Anny (1. 5. 1784) a Matěje "
                   "(18. 1. 1787) v Bohunicích čp. 19 („uxoris ejus Mariana Bodlak“, „Mariana Bodlak“). Ve stejném domě "
                   "čp. 19 bydlel tehdy podruh Josef Skopec s manželkou Dorotou, dcerou Vojtěcha Bodláka ze Smilovic "
                   "(sňatek 25. 1. 1780, svědek Jakub Kadlec; křty dětí 15. 8. 1783 a 29. 12. 1786) – Mariannina "
                   "sestra; tato „Dorota, vdova po Josefu S…“ zemřela "
                   "v čp. 19 dne 7. 2. 1819 ve věku 68 let. Otcem Marianny byl Vojtěch Bodlák (č. 738) – výslovně to "
                   "uvádí křest syna Vojtěcha 13. 4. 1781 („uxoris ejus Marianae nata Adalberto Bodlak“), syn dostal "
                   "jméno po dědečkovi. Smilovice („Smilowitz“) jsou podle sloupce místa v knize 1769–1792 vsí týnské "
                   "fary. V Bohunicích čp. 10 žila 1781 další Bodláková – Veronika, manželka Jana Broma (křest dcery "
                   "Kateřiny 6. 12. 1781). S Jakubem Kadlecem se Marianna vdala 13. 11. 1768 v Týně (NOZ Týn kn. 4, "
                   "sn. 327) jako „Marie Anna, dcera zemřelého Vojtěcha Bodláka, rodem ze Smilovic“; ještě 27. 11. 1764 "
                   "byla jako svobodná „Maria Anna, dcera Vojtěcha Bodláka“ svědkyní na svatbě v Týně (sn. 315). "
                   "Při sňatku jí tedy bylo asi 26 let, věk při úmrtí sedí."),
    370: dict(n="Matěj Michal", y="", st="doc",
              f=["chalupník v Bohunicích čp. 44 (1815–1825), později výminkář (1827–1828)",
                 "postavení: střední – chalupník v Bohunicích čp. 44"],
              r=["tyn_krest_jakub_kadlec_1815", "tyn_krest_anna_kadlecova_1825", "tyn_krest_vaclav_kadlec_1827", "tyn_krest_matej_kadlec_1820", "tyn_krest_marianna_kadlecova_1822", "tyn_snatek_vojtech_kadlec_anna_michalova_1808", "tyn_krest_matej_kadlec_1811", "tyn_krest_tomas_kadlec_1813", "tyn_krest_marianna_kadlecova_1818"],
              note="Otec Anny Michalové (č. 185). Ve křtech vnoučat v Bohunicích čp. 19 je „Matěj Michal (1815 "
                   "Michálek ?), chalupník z Bohunic“, 1827 „z Bohunic čp. 44“. Hospodářství v čp. 44 pak převzal syn "
                   "Václav Michal (děti 1820, 1825, 1828), u jehož dětí je Matěj zapsán jako výminkář. Jako otce nevěsty "
                   "ho jmenuje i sňatek dcery Anny s Vojtěchem Kadlecem 7. 6. 1808 („Matěj Michal, chalupník "
                   "z Bohunic“)."),
    371: dict(n="Johanna Dvořáková (?)", y="", st="doc",
              f=["z Bohunic u Týna nad Vltavou"],
              r=["tyn_krest_jakub_kadlec_1815", "tyn_krest_anna_kadlecova_1825", "tyn_krest_vaclav_kadlec_1827", "tyn_krest_matej_kadlec_1820", "tyn_krest_marianna_kadlecova_1822", "tyn_snatek_vojtech_kadlec_anna_michalova_1808", "tyn_krest_tomas_kadlec_1813", "tyn_krest_marianna_kadlecova_1818"],
              note="Matka Anny Michalové (č. 185), žena Matěje Michala (č. 370). Rodné příjmení čteno nejistě "
                   "(1808 při sňatku dcery „Johanny roz. Dworžáky (?)“, 1825 „Dworáky“ ?, jinde nečitelné); kmotrem Kadlecových dětí byl 1827 Matěj Dvořák, chalupník "
                   "z Bohunic čp. 35, a 1825 Anna Dvořáková (?) – snad její příbuzní."),
    736: dict(n="Tomáš Kadlec", y="1707 – 1771", st="doc",
              f=["* 9. 12. 1707 Bohunice (křest v Týně nad Vltavou; při úmrtí 1771 zapsáno 60 let)",
                 "z Bohunic u Týna nad Vltavou",
                 "chalupník v Bohunicích čp. 19 (1771)",
                 "† 3. 2. 1771 Bohunice čp. 19, 60 let (zapsán po gruntu jako „Thomas Buchtele, gazarius“)",
                 "syn † Pavla Kadlece („Karlec“) z Bohunic (sňatek 1733)",
                 "syn Pavla Kadlece a Alžběty z Bohunic (křest 9. 12. 1707)",
                 "sourozenci: Marianna (* 8. 12. 1705), Johana (* 6. 4. 1710), Veronika (* 9. 1. 1713), Rozina (* 19. 2. 1715)",
                 "∞ 1. 2. 1733 Týn nad Vltavou – Ludmila, dcera Matěje Buchtela („Thomas defuncti Pauli Karlec "
                 "e Bohonitz“)",
                 "ve křtech dětí 1735–1747 psán po ženině gruntu „Thomas Buchtel“ – chalupník (1735), sedlák "
                 "(1738–1744), chalupník (1747) v Bohunicích",
                 "otec Jakuba Kadlece (sňatek 13. 11. 1768: „Jacobus filius Thomae Kadlec oriundus e Bohonitz“; "
                 "křty vnuků v Bohunicích čp. 19 1781 a 1787)",
                 "děti: Tomáš (* 15. 12. 1735), Václav (* 7. 1. 1738), Jakub (* 2?. 7. 1740), Josef (* 20. 3. 1743), "
                 "Magdalena (* 1. 6. 1744), Kateřina (* 8. 2. 1747)",
                 "21. 10. 1743 svědek při křtu v Bohunicích („Thomas Buchtele e Bohonitz“, s Kateřinou Buchtelovou)",
                 "11. 7. 1748 svědek při křtu v Bohunicích („Thomas Buchtela casarius“ – chalupník)",
                 "další děti: Marie Anna (∞ 23. 11. 1766 Tomáš Mayer (?) z Koloměřic (?)), Tomáš (∞ 12. 6. 1770 "
                 "Marie Magdalena, vdova po Benešovi)"],
              r=["tyn_krest_vojtech_kadlec_1781", "tyn_krest_matej_kadlec_1787", "tyn_snatek_jakub_kadlec_marianna_bodlakova_1768", "tyn_snatek_marie_anna_kadlecova_1766", "tyn_snatek_tomas_kadlec_1770", "tyn_snatek_tomas_karlec_ludmila_buchtelova_1733", "tyn_krest_tomas_buchtel_1735", "tyn_krest_vaclav_buchtel_1738", "tyn_krest_jakub_buchtel_1740", "tyn_krest_josef_buchtel_1743", "tyn_krest_magdalena_buchtelova_1744", "tyn_krest_katerina_buchtelova_1747", "tyn_umrti_tomas_kadlec_1771", "tyn_umrti_ludmila_kadlecova_1771", "tyn_krest_tomas_kadlec_1707"],
              note="Otec Jakuba Kadlece (č. 368). Doložený sňatkem syna 13. 11. 1768 v Týně (NOZ Týn kn. 4, sn. 327: "
                   "„Jacobus filius Thomae Kadlec oriundus e Bohonitz“) a dvěma křty vnuků v Bohunicích čp. 19: Vojtěch "
                   "13. 4. 1781 („Kadlecz Jacobi gazarij (: avo Thoma :)“) a Matěj 18. 1. 1787 („Jacobus Kadlec "
                   "Thomae filius“). Křest vnučky Anny 1784 sice uvádí „(: avo Georgio :)“ – dědečka Jiřího –, ale to "
                   "je chyba písaře: Jiří Kadlec byl tehdy bohunický rychtář a svědek u křtů. V Týně se vdávala i jeho "
                   "dcera Marie Anna (23. 11. 1766, za Tomáše Mayera (?) z Koloměřic (?)) a ženil syn Tomáš (12. 6. 1770, "
                   "s vdovou Marií Magdalenou po Benešovi) – oba zapsaní jako děti „Tomáše Kadlece z Bohunic“. "
                   "Zemřel 3. 2. 1771 v Bohunicích čp. 19, 60 let (Z Týn kn. 29, sn. 21) – zapsaný jako „Thomas Buchtele "
                   "gazarius“; „Thomas Kadley e Bohonitz“, svědek na svatbě 9. 11. 1773, byl tedy syn Tomáš. "
                   "Starší stopy (NOZ Týn kn. 3, 1724–1751): 1. 2. 1733 se v Týně oženil „Tomáš, syn zemřelého Pavla "
                   "Karlce z Bohunic“ s Ludmilou, dcerou Matěje Buchtela (sn. 268). „Karlec/Karley“ je v této knize "
                   "jen jiný zápis jména Kadlec – Václav Kadlec a Dorota z Bohunic jsou 1736 „Karley“, 1738 a 1740 "
                   "„Kadlez“, pokaždé se stejným kmotrem Řehořem Podlešákem ze Slavětic. Ve křtech pak v Bohunicích "
                   "vystupuje „Tomáš Buchtel“ s manželkou Ludmilou – zřejmě Tomáš, který se přiženil na Buchtelův grunt "
                   "a dostal jeho jméno, jak bylo zvykem: syn Tomáš 15. 12. 1735 (otec chalupník), Václav 7. 1. 1738 "
                   "a Jakub v červenci 1740 (otec sedlák). Jména Tomáš a Jakub sedí na děti Tomáše Kadlece známé ze "
                   "sňatků 1768 a 1770 a u obou křtů stáli titíž svědci (Václav Brom z Týna, Anna Masařová). Jiný Tomáš "
                   "s dětmi v Bohunicích v letech 1734–1740 není. Jistotu daly až zápisy úmrtí (Z Týn kn. 29): 3. 2. 1771 "
                   "zemřel v Bohunicích čp. 19 „Thomas Buchtele, gazarius“, 60 let (sn. 21), a 6. 12. 1771 v témže domě "
                   "„Ludmilla vidua post † Thomam Kadlec oeconoma“, 64 let (sn. 25) – vdova po Tomáši Kadlecovi. V čp. 19 "
                   "pak hospodařil syn Jakub. „Tomáš Buchtel“ a Tomáš Kadlec jsou tedy jeden člověk. Mathias Karlec, sedlák z Bohunic "
                   "(syn Pavel 29. 6. 1734), a Václav Kadlec (děti 1736–1743) mohli být jeho bratři. Další syn Josef 20. 3. 1743 "
                   "(sn. 196, kmotr Vojtěch Gemin ze Semenec – nejspíš i u Jakuba); 21. 10. 1743 byli „Catharina Buchtelowa“ "
                   "a „Thomas Buchtele e Bohonitz“ svědky při křtu v Bohunicích (sn. 202) – Tomáš tehdy žil. "
                   "Další děti „Tomáše Buchtela“ a Ludmily: Magdalena 1. 6. 1744 (sn. 210, otec sedlák) a Kateřina "
                   "8. 2. 1747 (sn. 234, otec chalupník); kmotři u všech dětí od 1740 jsou Anna a Vojtěch ze Semenec "
                   "(děkan je psal „Gemin“, kaplan 1747 „Mašek“ – Vojtěch Gemin seděl na gruntu „u Mašků“, v roce 1750 je "
                   "kmotra zapsána „Anna Uxor Adalberti Gemin od Mašků“; i v Semenci se tedy psalo po gruntu, stejně "
                   "jako u Tomáše). 11. 7. 1748 byl „Thomas Buchtela casarius“ svědkem při křtu v Bohunicích (sn. 331) – "
                   "tehdy ještě žil. Dceru Marii Annu (∞ 1766) jsme v týnských křtech XII/1733 – V/1751 (NOZ Týn kn. 3 "
                   "a 4, čteno s dokladem) nenašli – ani jako dceru Buchtela, ani Kadlece; mohla být pokřtěna jinde. "
                   "V Bohunicích žil v té době i Jiří Kadlec s manželkou Rozinou (syn Vavřinec 29. 7. 1750, NOZ Týn kn. 4, "
                   "sn. 15) – pozdější bohunický rychtář, snad Tomášův příbuzný. Dorota, vdova po Václavu Kadlecovi "
                   "(děti 1736–1743, snad Tomášův bratr), zemřela v Bohunicích 26. 12. 1770, 70 let (Z Týn kn. 29, sn. 21). "
                   "Křest: 9. 12. 1707 v Týně (NOZ Týn kn. 2, sn. 286: „Z Bohonic … Infans Tomass. Parens Pawel "
                   "Kadlez. Mater Alžbieta“; kmotr Václav Švec (?), svědci Jakub Kříž a Anna Křesťanová). Otec i ves "
                   "sedí se sňatkem 1733; podle křtu mu při úmrtí bylo 63, ne 60 let. Jiný Tomáš Pavla Kadlece "
                   "se v letech 1703–1712 neobjevil (prohlíženo podle poznámek s příjmeními na snímcích). Sourozenci: "
                   "Marianna 8. 12. 1705 (sn. 252), Johana 6. 4. 1710 (sn. 319), Veronika 9. 1. 1713 (sn. 351) a "
                   "Rozina 19. 2. 1715 (sn. 373), u všech stejní kmotři Křesťanovi, Kříž a Švec. Jiní Kadlecové fary: Jan × Marianna v Hostech, Václav × Marianna v Dražíči a Tomáš "
                   "× Marianna v Albrechcích (?)."),
    737: dict(n="Ludmila Buchtelová", y="1707 – 1771", st="doc",
              f=["* 16. 9. 1707 Bohunice (křest v Týně nad Vltavou)",
                 "dcera Matěje Buchtela a Anny z Bohunic u Týna nad Vltavou",
                 "sourozenci nejspíš Uršula (* 22. 9. (?) 1709, matka Alžběta) a Tomáš František (* 15. 12. 1711, "
                 "matka Anna)",
                 "† 6. 12. 1771 Bohunice čp. 19, 64 let – „vdova po † Tomáši Kadlecovi, hospodyně“",
                 "∞ 1. 2. 1733 Týn nad Vltavou – Tomáš, syn † Pavla Karlce (Kadlece) z Bohunic",
                 "děti: Tomáš (* 15. 12. 1735), Václav (* 7. 1. 1738), Jakub (* 2?. 7. 1740), Josef (* 20. 3. 1743), "
                 "Magdalena (* 1. 6. 1744), Kateřina (* 8. 2. 1747)",
                 "11. 6. 1741 kmotra při křtu v Bohunicích („Ludmilla Buchtelowa e Bohonitz“)"],
              r=["tyn_snatek_tomas_karlec_ludmila_buchtelova_1733", "tyn_krest_tomas_buchtel_1735",
                 "tyn_krest_vaclav_buchtel_1738", "tyn_krest_jakub_buchtel_1740", "tyn_krest_josef_buchtel_1743", "tyn_krest_magdalena_buchtelova_1744", "tyn_krest_katerina_buchtelova_1747", "tyn_umrti_ludmila_kadlecova_1771", "tyn_umrti_tomas_kadlec_1771", "tyn_krest_ludmila_buchtelova_1707"],
              note="Matka Jakuba Kadlece (č. 368). 1. 2. 1733 se v Týně provdala za Tomáše, syna zemřelého "
                   "Pavla „Karlce“ (= Kadlece) z Bohunic; manžel byl pak ve křtech dětí psán po jejím otci „Tomáš "
                   "Buchtel“ – asi se přiženil na Buchtelův grunt v Bohunicích. Jako matka „Ludmila“ stojí u křtů "
                   "Tomáše 1735, Václava 1738, Jakuba 1740, Josefa 1743, Magdaleny 1744 a Kateřiny 1747; 11. 6. 1741 byla sama kmotrou v Bohunicích "
                   "jako „Ludmilla Buchtelowa e Bohonitz“. Zemřela 6. 12. 1771 v Bohunicích čp. 19 jako „Ludmilla vidua "
                   "post † Thomam Kadlec oeconoma“, 64 let (Z Týn kn. 29, sn. 25); manžel zemřel v témže domě 3. 2. 1771, "
                   "zapsaný jako „Thomas Buchtele“ (sn. 21). Tím je spojení jmen Kadlec a Buchtel doložené – a protože "
                   "v čp. 19 pak hospodařil Jakub, je jisté i to, že byla jeho matkou. "
                   "Křest: 16. 9. 1707 v Týně (NOZ Týn kn. 2, sn. 282: „Z Bohonic … Infans Lydmilla. Parens Mateg "
                   "Buchtele. Mater Anna“) – věk 64 let při úmrtí přesně sedí. Matka se tedy jmenovala Anna. "
                   "Matěj Buchtel z Bohunic dal později pokřtít ještě Uršulu 22. 9. (?) 1709 – tam je matka zapsána "
                   "jako Alžběta (sn. 312) – a Tomáše Františka 15. 12. 1711, opět s matkou Annou (sn. 337). "
                   "„Alžběta“ u Uršuly je tedy nejspíš chyba písaře."),
    738: dict(n="Vojtěch Bodlák", y="", st="doc",
              f=["ze Smilovic u Týna nad Vltavou (ves týnské fary)",
                 "† před 13. 11. 1768 (sňatek dcery: „filia post defunctum Adalbertum Bodlak“)",
                 "dcery: Marianna (∞ 1768 Jakub Kadlec), Dorota (∞ 1780 Josef Skopec), Anna (* 24. 7. 1748), "
                 "Veronika (* 13. 5. 1751, nejspíš ∞ 1777 Jan Brom alias Dvořák)",
                 "∞ 18. 10. 1735 Týn nad Vltavou – Alžběta Barešová (?), dcera kováře Jiřího Bareše",
                 "sedlák (rusticus) ve Smilovicích, manželka Alžběta (křest dcery Marianny I/1744)",
                 "1746 podruh (inquilinus) – křest syna Jakuba 29. 4. 1746 ve Smilovicích",
                 "1748 chalupník (gazarius) – křest dcery Anny 25. 7. 1748 ve Smilovicích",
                 "křest dcery Veroniky 13. 5. 1751 ve Smilovicích (matka Alžběta)",
                 "nejspíš syn † Matěje Bodláka ze Smilovic (podle sňatku 1735) a Doroty (křty bratrů Jana IV/1696 a Víta 5. 6. 1711)"],
              r=["tyn_krest_vojtech_kadlec_1781", "tyn_snatek_jakub_kadlec_marianna_bodlakova_1768", "tyn_snatek_josef_skopec_dorota_bodlakova_1780", "tyn_snatek_vojtech_bodlak_alzbeta_baresova_1735", "tyn_krest_marianna_bodlakova_1744", "tyn_krest_jakub_bodlak_1746", "tyn_krest_anna_bodlakova_1748", "tyn_krest_veronika_bodlakova_1751"],
              note="Otec Marianny Bodlákové (č. 369). Jmenuje ho křest vnuka Vojtěcha Kadlece 13. 4. 1781 "
                   "v Bohunicích čp. 19 („uxoris ejus Marianae nata Adalberto Bodlak“) – vnuk dostal jméno po něm. "
                   "Sňatek dcery 13. 11. 1768 v Týně (NOZ Týn kn. 4, sn. 327) ho uvádí už jako zemřelého: „Maria Anna "
                   "filia post defunctum Adalbertum Bodlak oriunda e Smilowitz“ – zemřel tedy před listopadem 1768. "
                   "Smilovice jsou ves týnské fary. Další dcera Dorota („filia Adalberti Bodlak ex Smilowitz“) se "
                   "25. 1. 1780 vdala za Josefa Skopce, syna podruha, s bydlištěm Bohunice čp. 19 – v domě Jakuba "
                   "Kadlece, který jí šel za svědka (křty dětí 15. 8. 1783 a 29. 12. 1786); zemřela v čp. 19 dne "
                   "7. 2. 1819 (68 let). Nejspíš dcerou byla i Veronika, která si 19. 10. 1777 vzala Jana Broma alias "
                   "Dvořáka z Bohunic čp. 10 („filia † (?) Adalberti Bodlák Smilowic.“). "
                   "Sňatek: 18. 10. 1735 se v Týně oženil „Adalbertus defuncti Mathiae Bodlák Smilowicensis filius“ "
                   "s Alžbětou, dcerou kováře Jiřího Bareše od (?) Smilovic (NOZ Týn kn. 3, sn. 277). Že je to on, "
                   "zápis přímo neříká, ale sedí místo, jméno i doba (Marianna * asi 1742, Dorota * asi 1751) a jiný "
                   "Vojtěch Bodlák ze Smilovic se v týnských matrikách 1724–1768 neobjevil – proto vedeme Alžbětu "
                   "(č. 739) a Matěje Bodláka (č. 1476) jako pravděpodobné. Narodil se tedy nejspíš kolem 1710 – ve "
                   "křtech NOZ Týn kn. 2 z let 1703–1712 ale není (prohlíženo podle poznámek s příjmeními na "
                   "snímcích, jediný Bodlák je bratr Vít 1711) ani z let 1713 – XI/1715 (sn. 351–381, tamtéž; asi 15 "
                   "zápisů má v poznámkách jen „?“), ani z let 1695–1702 (sn. 115–211, tamtéž; rodiče se brali "
                   "26. 1. 1695, v dubnu 1696 pokřtili syna Jana). Zbývá XII/1715–1723 (sn. 382 a dál), zápisy "
                   "s „?“ v poznámkách, nebo se narodil jinde. "
                   "Křest Marianny v lednu 1744 (NOZ Týn kn. 3, sn. 205: „Mariana, Patris Adalberti Bodlák Rustici "
                   "Subditi e Smilowitz, Matris Elisabethae“) potvrdil, že Vojtěch byl sedlák ve Smilovicích a jeho "
                   "žena se jmenovala Alžběta; kmotrem byl Jiří Michalec ze Smilovic, svědek už na svatbě 1735. "
                   "Ztotožnění se sňatkem 1735 je tím skoro jisté. "
                   "29. 4. 1746 dal pokřtít syna Jakuba („Patris Adalberti Bodlák Inquilini … Matris Elisabethae“, "
                   "sn. 228) – kmotr opět Jiří Michalec ze Smilovic; Vojtěch je tu ale psán jako podruh, ne sedlák. "
                   "Další děti: Anna, narozená 24. 7. a pokřtěná 25. 7. 1748 (sn. 332, otec chalupník, kmotra Marie Anna "
                   "Michalcová), a Veronika 13. 5. 1751 (NOZ Týn kn. 4, sn. 21, „filia Adalberti Bodlák ex Smilowitz, "
                   "Matris Elisabethae“) – ta se nejspíš 1777 vdala za Jana Broma. U obou byl svědkem smilovický "
                   "pastýř Tomáš Herrmánek. Vojtěch tedy v roce 1750 ještě žil."),
    739: dict(n="Alžběta Barešová (?)", y="", st="doc",
              f=["dcera kováře Jiřího Bareše od (?) Smilovic u Týna nad Vltavou",
                 "∞ 18. 10. 1735 Týn nad Vltavou – Vojtěch Bodlák ze Smilovic",
                 "matka Marianny (* I/1744 Smilovice: „Matris Elisabethae“)",
                 "matka Jakuba (* 29. 4. 1746 Smilovice)",
                 "matka Veroniky (* 13. 5. 1751 Smilovice: „Matris Elisabethae“)"],
              r=["tyn_snatek_vojtech_bodlak_alzbeta_baresova_1735", "tyn_krest_marianna_bodlakova_1744", "tyn_krest_jakub_bodlak_1746", "tyn_krest_veronika_bodlakova_1751"],
              note="Matka Marianny Bodlákové (č. 369): křest Marianny v lednu 1744 ve Smilovicích (NOZ Týn kn. 3, "
                   "sn. 205) uvádí rodiče „Adalberti Bodlák Rustici … e Smilowitz, Matris Elisabethae“. Marianniny "
                   "pozdější zápisy (sňatek 1768, křty dětí 1781–1787) jmenují jen otce. Vojtěch, syn zemřelého Matěje "
                   "Bodláka ze Smilovic, se 18. 10. 1735 v Týně oženil s Alžbětou, dcerou kováře Jiřího Bareše (NOZ Týn "
                   "kn. 3, sn. 277; příjmení i slovo před „Smilowitz“ čteno nejistě) – svědkem byl Jiří Michalec, "
                   "kterého v roce 1744 najdeme jako kmotra Marianny. Rodné příjmení Barešová proto považujeme za "
                   "skoro jisté, jen samotné čtení jména je nejisté (?)."),
    1472: dict(n="Pavel Kadlec", y="", st="doc",
               f=["z Bohunic u Týna nad Vltavou",
                  "manželka Alžběta (1705–1715)",
                  "děti: Marianna (* 8. 12. 1705), Tomáš (* 9. 12. 1707), Johana (* 6. 4. 1710), Veronika (* 9. 1. 1713), Rozina (* 19. 2. 1715), vše Bohunice",
                  "† před 1. 2. 1733 (sňatek syna Tomáše: „Thomas defuncti Pauli Karlec e Bohonitz“)"],
               r=["tyn_snatek_tomas_karlec_ludmila_buchtelova_1733", "tyn_krest_johana_kadlecova_1710",
                  "tyn_krest_tomas_kadlec_1707", "tyn_krest_marianna_kadlecova_1705", "tyn_krest_veronika_kadlecova_1713", "tyn_krest_rozina_kadlecova_1715"],
               note="Otec Tomáše Kadlece (č. 736) podle sňatku 1. 2. 1733 v Týně (NOZ Týn kn. 3, sn. 268), kde je "
                    "příjmení psáno „Karlec“ – v této knize obvyklá podoba jména Kadlec. Že je ženich z roku 1733 Tomáš "
                    "Kadlec, potvrdila úmrtí manželů 1771 v Bohunicích čp. 19 (Tomáš jako „Buchtele“, Ludmila jako vdova "
                    "po Tomáši Kadlecovi, viz č. 736). Zemřel před únorem 1733. "
                    "Sedlák Matěj Karlec z Bohunic dal 1734 synovi jméno Pavel – snad po něm (další syn?). "
                    "6. 4. 1710 dal v Týně pokřtít dceru Johanu, matka Alžběta (NOZ Týn kn. 2, sn. 319: „Z Bohonic … "
                    "Infans Joanna. Parens Pawel Kadlec. Mater Alžbieta“). Dřív s Alžbětou křtil Mariannu 8. 12. 1705 "
                    "(sn. 252) a Tomáše 9. 12. 1707 (sn. 286). Žádné jeho dítě v letech 1703 – XI/1705 (podle poznámek "
                    "na snímcích) – Marianna byla nejspíš první, svatba tedy asi 1704–1705. V týnských oddaných "
                    "1694 – VII/1707 ale Pavel Kadlec není (orientačně, sn. 496–563; neověřen jen zápis „Kalecz – "
                    "Marschik“ 1697 na sn. 511) – nejspíš se ženil ve farnosti nevěsty."),
    1473: dict(n="Alžběta", y="", st="doc",
               f=["manželka Pavla Kadlece z Bohunic u Týna nad Vltavou (1705–1715)",
                  "děti: Marianna (* 8. 12. 1705), Tomáš (* 9. 12. 1707), Johana (* 6. 4. 1710), Veronika (* 9. 1. 1713), Rozina (* 19. 2. 1715), vše Bohunice"],
               r=["tyn_krest_tomas_kadlec_1707", "tyn_krest_marianna_kadlecova_1705", "tyn_krest_johana_kadlecova_1710", "tyn_krest_veronika_kadlecova_1713", "tyn_krest_rozina_kadlecova_1715"],
               note="Matka Tomáše Kadlece (č. 736) – jeho křest 9. 12. 1707 v Týně (NOZ Týn kn. 2, sn. 286: „Parens "
                    "Pawel Kadlez. Mater Alžbieta“, z Bohunic). Jako matka stojí i u Marianny 8. 12. 1705 (sn. 252) "
                    "a Johany 6. 4. 1710 (sn. 319). Rodné příjmení neznáme – sňatek s Pavlem byl nejspíš kolem "
                    "1704–1705, ale v týnských oddaných 1702 – VII/1707 není (orientačně podle poznámek na snímcích, "
                    "sn. 532–563) – nejspíš se brali ve farnosti nevěsty."),
    1474: dict(n="Matěj Buchtel", y="", st="doc",
               f=["z Bohunic u Týna nad Vltavou (Buchtelův grunt; křty dětí 1707–1711)",
                  "manželka Anna (1707, 1711 a 1714; v IX/1709 zapsána Alžběta)",
                  "děti: Ludmila (* 16. 9. 1707), Uršula (* 22. 9. (?) 1709), Tomáš František (* 15. 12. 1711), Marianna (* 29. 8. 1714)",
                  "dcera Ludmila ∞ 1. 2. 1733 Tomáš Karlec (Kadlec) z Bohunic"],
               r=["tyn_snatek_tomas_karlec_ludmila_buchtelova_1733", "tyn_krest_ursula_buchtelova_1709",
                  "tyn_krest_tomas_frantisek_buchtel_1711", "tyn_krest_ludmila_buchtelova_1707", "tyn_krest_marianna_buchtelova_1714"],
               note="Otec Ludmily (č. 737) podle sňatku 1. 2. 1733 v Týně („Ludmilla Mathiae Buchtele filia“; bez "
                    "zmínky, že by byl zemřelý). Zeť Tomáš byl pak v Bohunicích psán „Tomáš Buchtel“ – grunt nesl "
                    "jméno po něm. 3. 3. 1739 byl kmotrem v Horách „Mathias Buchtel (?) venator“ (myslivec) – snad "
                    "příbuzný. Ztotožnění Ludmily potvrdila její smrt 6. 12. 1771 v Bohunicích čp. 19 jako vdovy po "
                    "Tomáši Kadlecovi (viz č. 737). Svědkem na svatbě vnučky Marie Anny 1766 byl „Jakub Buchtele (?)“ "
                    "z Bohunic – snad Ludmilin bratr. Ve starší knize (NOZ Týn kn. 2) dal Matěj Buchtel z Bohunic "
                    "pokřtít Uršulu 22. 9. (?) 1709 (sn. 312, „Parens Mateg Buchtel. Mater Alžbieta“) a Tomáše "
                    "Františka 15. 12. 1711 (sn. 337, „Parens Matieg Buchtele. Mater Anna“). Ludmilin vlastní křest "
                    "16. 9. 1707 (sn. 282) uvádí matku Annu – „Alžběta“ u Uršuly je tedy nejspíš chyba písaře. Jiné "
                    "Buchtelovo dítě v letech 1703–1706 (podle poznámek na snímcích) není, Ludmila byla nejspíš první. "
                    "Sňatek Matěje Buchtela v týnských oddaných 1694 – VII/1707 není (orientačně, sn. 496–563; ženili "
                    "se tam jen Vít Buchtel z jiné vsi 1695 a Šimon Buchtel z Bohunic 7. 9. 1698, sn. 500 a 517). Stopa: "
                    "na podzim 1706 se vdaly dvě dcery Martina Buchtela z Bohunic – Anna (19. 10., za Matěje Haudka) a "
                    "Marianna (2. 11., za Matěje Mo(r)haubu ?) (sn. 559); Martin mohl být Matějův otec, nebo se Matěj "
                    "Haudek na grunt přiženil (viz nejasnosti)."),
    1475: dict(n="Anna", y="", st="doc",
               f=["manželka Matěje Buchtela z Bohunic u Týna nad Vltavou (1707, 1711 a 1714)",
                  "děti: Ludmila (* 16. 9. 1707), Tomáš František (* 15. 12. 1711), Marianna (* 29. 8. 1714), nejspíš "
                  "i Uršula (* 22. 9. (?) 1709, tam matka zapsána Alžběta)"],
               r=["tyn_krest_ludmila_buchtelova_1707", "tyn_krest_tomas_frantisek_buchtel_1711", "tyn_krest_marianna_buchtelova_1714"],
               note="Matka Ludmily Buchtelové (č. 737) – její křest 16. 9. 1707 v Týně (NOZ Týn kn. 2, sn. 282: „Z "
                    "Bohonic … Infans Lydmilla. Parens Mateg Buchtele. Mater Anna“). Jako matka stojí i u syna Tomáše "
                    "Františka 15. 12. 1711 (sn. 337). U dcery Uršuly 22. 9. (?) 1709 je matka zapsána jako Alžběta "
                    "(sn. 312) – nejspíš omyl písaře. Rodné příjmení neznáme – možná je to Anna, dcera Martina Buchtela "
                    "z Bohunic, která se 19. 10. 1706 vdala za Matěje Haudka (sn. 559; viz nejasnosti)."),
    1476: dict(n="Matěj Bodlák", y="", st="prob",
               f=["syn Jana Bodláka z Březnice (?)",
                  "∞ 26. 1. 1695 Týn nad Vltavou – Dorota Hladečková (?), dcera Ondřeje Hladečka (?) ze Smilovic",
                  "ve Smilovicích u Týna nad Vltavou (přiženil se)", "manželka Dorota (1696, 1711)",
                  "děti: Jan (* IV/1696), Vít (* 5. 6. 1711), oba Smilovice",
                  "† před 18. 10. 1735 (sňatek syna: „defuncti Mathiae Bodlák“)"],
               r=["tyn_snatek_vojtech_bodlak_alzbeta_baresova_1735", "tyn_krest_vit_bodlak_1711",
                  "tyn_snatek_matej_bodlak_dorota_hladeckova_1695", "tyn_krest_jan_bodlak_1696"],
               note="Otec Vojtěcha Bodláka (č. 738) podle sňatku 18. 10. 1735 v Týně (NOZ Týn kn. 3, sn. 277: "
                    "„Adalbertus defuncti Mathiae Bodlák Smilowicensis filius“). Pravděpodobné jen proto, že není "
                    "jisté, že ženich z roku 1735 je náš Vojtěch (viz č. 738). Zemřel před říjnem 1735. "
                    "5. 6. 1711 dal v Týně pokřtít syna Víta, matka Dorota (NOZ Týn kn. 2, sn. 332: „Ze Smilowic … "
                    "Infans Wit. Parens Matieg Bodlak. Mater Dorota“). "
                    "Svatba: 26. 1. 1695 se v Týně oženil „Matieg wlastnj Syn Jana Bodlaka z Brzeznic (?)“ s Dorotou, "
                    "dcerou Ondřeje Hladečka (?) ze Smilovic (NOZ Týn kn. 2, oddaní, sn. 498; svědek Pavel Zmrhal ze "
                    "Smilovic) – Matěj tedy pocházel odjinud a do Smilovic se přiženil. Jejich první dítě byl nejspíš "
                    "Jan, pokřtěný v dubnu 1696 (sn. 132: „Ze Smilowic … Infans Jan. Parens Matieg Bodlak. Mater "
                    "Dorota“). Další Bodlák ze Smilovic ve křtech 1695–1702 není (orientačně podle poznámek na "
                    "snímcích; jiný Jakub Bodlák s Annou křtil ve Velké Doubravě (?) 1695–1702)."),
    1477: dict(n="Dorota Hladečková (?)", y="", st="prob",
               f=["dcera Ondřeje Hladečka (?) ze Smilovic u Týna nad Vltavou",
                  "∞ 26. 1. 1695 Týn nad Vltavou – Matěj Bodlák, syn Jana Bodláka z Březnice (?)",
                  "manželka Matěje Bodláka ze Smilovic (1696, 1711)",
                  "děti: Jan (* IV/1696), Vít (* 5. 6. 1711), oba Smilovice"],
               r=["tyn_krest_vit_bodlak_1711", "tyn_snatek_matej_bodlak_dorota_hladeckova_1695", "tyn_krest_jan_bodlak_1696"],
               note="Nejspíš matka Vojtěcha Bodláka (č. 738). Jako matka stojí u křtu syna Víta 5. 6. 1711 v Týně (NOZ "
                    "Týn kn. 2, sn. 332: „Parens Matieg Bodlak. Mater Dorota“, ze Smilovic) a syna Jana v dubnu 1696 "
                    "(sn. 132). Svatba 26. 1. 1695 v Týně (sn. 498): „Matieg … s Dorotau wlastnj dcerau Ondržege "
                    "Hladečka (?) ze Smilowic“ – rodné příjmení čteno nejistě (poznámka uživatele na snímku: "
                    "„Hladeczek“). Byla ze Smilovic, Matěj se k ní přiženil. Vojtěchův vlastní křest zatím nemáme (ve "
                    "křtech 1695–1715 podle poznámek na snímcích není), proto jen pravděpodobné."),
    1478: dict(n="Jiří Bareš (?)", y="", st="prob",
               f=["kovář u (?) Smilovic (1735)"],
               r=["tyn_snatek_vojtech_bodlak_alzbeta_baresova_1735"],
               note="Otec Alžběty (č. 739) podle sňatku 18. 10. 1735 v Týně (NOZ Týn kn. 3, sn. 277: „Elisabetha "
                    "Georgii Bareš (?) fabri … Smilowitz filia“) – kovář, nejspíš v kovárně u Smilovic. Příjmení "
                    "čteno nejistě; pravděpodobný stejně jako jeho dcera."),
    2952: dict(n="Jan Bodlák", y="", st="prob",
               f=["z Březnice (?)", "syn Matěj ∞ 26. 1. 1695 Týn nad Vltavou (Dorota Hladečková (?) ze Smilovic)"],
               r=["tyn_snatek_matej_bodlak_dorota_hladeckova_1695"],
               note="Otec Matěje Bodláka (č. 1476) podle jeho sňatku 26. 1. 1695 v Týně (NOZ Týn kn. 2, oddaní, sn. 498: "
                    "„Matieg wlastnj Syn Jana Bodlaka z Brzeznic (?)“). Ves čtena nejistě – mohla by to být Březnice "
                    "u Bechyně, nebo jiná ves; zápis neříká, že by Jan už nežil. Pravděpodobný stejně jako jeho syn "
                    "(viz č. 738)."),
    2954: dict(n="Ondřej Hladeček (?)", y="", st="prob",
               f=["ze Smilovic u Týna nad Vltavou",
                  "dcera Dorota ∞ 26. 1. 1695 Týn nad Vltavou (Matěj Bodlák)"],
               r=["tyn_snatek_matej_bodlak_dorota_hladeckova_1695"],
               note="Otec Doroty (č. 1477) podle jejího sňatku 26. 1. 1695 v Týně (NOZ Týn kn. 2, oddaní, sn. 498: "
                    "„Dorotau wlastnj dcerau Ondržege Hladečka (?) ze Smilowic“). Příjmení čteno nejistě. Ve křtech "
                    "1698–1702 se objevují další Hladečkové (snímky 159, 162, 186, 201, 204 – nečteno), snad příbuzní. "
                    "Pravděpodobný stejně jako jeho dcera."),
    188: dict(n="Jan Valhoda", y="", st="doc",
              f=["sluha v Radkově čp. 16 (panství Chotoviny, fara Borotín) (1801)", "postavení: chudší – sluha",
                 "v Chotovinách čp. 20 (podle křtu vnučky 1848)"],
              r=["borotin_krest_jakub_valhoda_1801", "dub_krest_terezie_valhodova_1848",
                 "dub_snatek_jakub_valhoda_marianna_kroupova_1853"],
              note="Otec Jakuba Valhody (č. 94). Při křtu syna 18. 7. 1801 v Radkově čp. 16 zapsán jako sluha "
                   "(„Joannes Walhoda Slouha“); stejně i ve sňatku syna 1853. Při křtu vnučky Terezie v Dubu 1848 "
                   "uveden „z Chotowin N 20 pstwj Chotowin“ – Radkov i Chotoviny patřily k témuž panství."),
    189: dict(n="Magdalena Falatová", y="", st="doc",
              f=["z Červeného Záhoří (?) čp. 15 (podle sňatku syna 1853)"],
              r=["borotin_krest_jakub_valhoda_1801", "dub_krest_terezie_valhodova_1848",
                 "dub_snatek_jakub_valhoda_marianna_kroupova_1853"],
              note="Matka Jakuba Valhody (č. 94), žena Jana Valhody (č. 188). Rodné příjmení Falatová je ve křtu syna "
                   "1801 („Magdalena Rozen. Falatowa“) i ve sňatku syna 1853. Při křtu vnučky Terezie 1848 bylo "
                   "čteno nejistě „Lawičkowé z Morawec N 13“ – nejspíš špatné čtení nebo omyl písaře."),
    190: dict(n="Štěpán (?) Květoň", y="", st="doc",
              f=["domkář v Dubu čp. 30 (statek Dub)", "postavení: chudší – domkář"],
              r=["dub_krest_terezie_valhodova_1848"],
              note="Otec Marie Květoňové (č. 95); podle křtu vnučky Terezie 1848 („Marye, dcera Štěpána Kwětoně "
                   "domkáře z Duba N 30“). Křestní jméno čteno nejistě. Jeho domek čp. 30 pak držel zeť Jakub Valhoda."),
    191: dict(n="Anna Vypatová (?)", y="", st="doc",
              f=["z Újezdce čp. 19 (statek Dub)"],
              r=["dub_krest_terezie_valhodova_1848"],
              note="Matka Marie Květoňové (č. 95), žena Štěpána (?) Květoně (č. 190); podle křtu vnučky Terezie 1848. "
                   "Rodné příjmení je špatně čitelné – v Újezdci žil rod Vypatů (Wypata), který se v rejstříku "
                   "narozených fary Dub objevuje často."),
    182: dict(n="Matouš Ježek", y="", st="doc",
              f=["podruh v Olešníku (1873–1877: čp. 32)", "„podruh ze Zlivě“ (1876)",
                 "postavení: chudší – podruh, bez vlastního domu"],
              r=["zahaji_krest_frantisek_jezek_1877", "zahaji_umrti_johanna_jezkova_1876",
                 "zahaji_snatek_frantisek_jezek_marie_kadlecova_1900"],
              note="Otec Johanny Ježkové (č. 91) – podle něj nese rod Ježků příjmení. Podruh = člověk bez vlastního "
                   "domu, bydlel u někoho v podnájmu a pracoval za mzdu. Údaje z křtu pravnuka Františka 1877."),
    183: dict(n="Anna Hovorková", y="", st="doc",
              f=["z Olešníku čp. 4"],
              r=["zahaji_krest_frantisek_jezek_1877", "zahaji_snatek_frantisek_jezek_marie_kadlecova_1900"],
              note="Manželka Matouše Ježka (č. 182), matka Johanny (č. 91); podle křtu pravnuka Františka 1877."),
    48: dict(n="Josef Češka", y="asi 1796 – 1856", st="doc",
             f=["* asi 1796 (29 let při sňatku 1825)",
                "× 11. 10. 1825 Černívsko, Anna Sedláčková z Hošovic čp. 29 (svatba ve faře nevěsty)",
                "vojna: voják c. k. pluku (?) (1821, 1825) – ke sňatku měl svolení c. k. pěšího pluku (?) z 27. 7. 1825, č. 6199",
                "1821 se před svědky přihlásil jako otec nemanželského syna Josefa (* 1. 4. 1821 Hošovice čp. 29)",
                "gramotnost: nejisté – 1821 se k synovi přihlásil „vlastní rukou před svědky“; zda psal sám, zatím neověřeno",
                "domkář ve Svučicích čp. 40", "postavení: chudší – domkář ve Svučicích čp. 40",
                "1826 a 1828 u jména zkratka „… kn. mysliv…“ (?) – snad služba u knížecích myslivců; 1831 a 1838 domkář",
                "děti: Josef (* 1821, před svatbou), Marie (* 1826), Václav (* 1828), Anna (* 1831), Jan (* 1838), Tomáš",
                "žil ještě 31. 1. 1854 (sňatek syna Josefa)",
                "† 12. 5. 1856 Svučice čp. 40, 60 let, dušnost (šest dní po Martinu Heverovi z čp. 44)"],
             r=["pohori_krest_josef_ceska_1888", "pohori_krest_vaclav_ceska_1857",
                "pohori_snatek_tomas_ceska_anna_brozakova_1871", "pohori_snatek_josef_ceska_katerina_balikova_1854", "pohori_krest_maria_ceskova_1859", "pohori_krest_jan_ceska_1853",
                "pohori_krest_jan_ceska_1838", "cernivsko_krest_vaclav_ceska_1865", "pohori_snatek_vaclav_ceska_marie_prochazkova_1889", "pohori_krest_marie_ceskova_1826", "pohori_krest_vaclav_ceska_1828", "pohori_krest_anna_ceskova_1831", "cernivsko_snatek_josef_ceska_anna_sedlackova_1825", "cernivsko_snatek_jan_ceska_marie_manaskova_1864", "cernivsko_krest_josef_ceska_1821",
                "pohori_umrti_josef_ceska_1856"],
             note="Děd Josefa Češky (č. 12) z otcovy strany a zároveň praděd Václava Češky (č. 28) – v rodokmenu je "
                  "dvakrát (také jako č. 112), protože jeho synové Václav (č. 24) a Jan (č. 56, * 1838) jsou předky "
                  "dědečka Jiřího i babičky Marty. Byl synem † Martina Češky, domkáře ze Svučic, a † Anny (křest syna "
                  "Jana 1838). Při sňatku syna Josefa 31. 1. 1854 ještě žil; zemřel "
                  "12. 5. 1856 ve Svučicích čp. 40, 60 let, na dušnost (Z kn. 13, pag. 157) – šest dní po Martinu Heverovi "
                  "(č. 50), otci budoucí snachy Marie, a čtyři měsíce po bratru Vojtěchovi. Žena Anna zemřela nejspíš "
                  "už 9. 5. 1852 (č. 49). Synové: "
                  "Josef (* 1821, voják, × 1854 Kateřina Balíková), Václav (č. 24), Jan (č. 56) a Tomáš (1871 do Vejšic). "
                  "Josef Češka, domkář ve Svučicích čp. 40, se ženou Kateřinou Balíkovou z let 1879–1888 je tedy "
                  "jeho syn Josef (sňatek 1854). Sňatek s Annou Sedláčkovou byl ve faře nevěsty: 11. 10. 1825 v Černívsku "
                  "(O kn. 7, oddíl Hošovice) – proto v Pohoří chyběl (deník ř. 69, 94). Josef tehdy sloužil u vojska "
                  "a ke sňatku potřeboval svolení pluku. Vojákem byl už 1. 4. 1821, kdy se Anně v Hošovicích čp. 29 "
                  "narodil syn Josef – jako otec se k němu přihlásil „vlastní rukou před svědky“ a svatbou 1825 se "
                  "Josef mladší stal manželským synem (N kn. 2 Černívsko, fol. 73; deník ř. 95). "
                  "Stopa k původu: Anna Češková (asi 1794–1856), žena Josefa Balíka ze Svučic, byla dcerou † Antonína "
                  "Češky, sedláka z Drahenic čp. 16 (sňatek jejího syna Matěje 1862) – vztah k Josefovi nezjištěn."),
    49: dict(n="Anna Sedláčková", y="1801 – asi 1852", st="doc",
             f=["* 4. 11. 1801 Černívsko čp. 1, nemanželská dcera Doroty rozené Sedláčkové (při sňatku 1825 zapsáno 21 let)",
                "narodila se nejspíš ve mlýně: čp. 1 byl mlýn Sedláčků (dědeček Václav † 1800, strýc Matěj mlynářem 1805–1808)",
                "× 11. 10. 1825 Černívsko, Josef Češka ze Svučic čp. 40 (nevěsta z Hošovic čp. 29, sňatek povolila matka)",
                "z Černívska, panství Drahenice (1838), z Hošovic, okres blatenský (1826, 1828, 1857; 1888 „Hošovice čp. 29“)",
                "bratr nejspíš Jan Kilián (* 9. 12. 1796 Černívsko, × 1824 z Hošovic čp. 29, rovněž nemanželský syn Doroty Sedláčkové)",
                "nemanželská dcera Doroty Sedláčkové („dcera z levého lože“, křest dcery Marie 1826); otec v žádném zápisu neuveden, ani při jejím křtu 1801",
                "1. 4. 1821 se jí v Hošovicích čp. 29 narodil syn Josef (otec voják Josef Češka, sňatek až 1825)",
                "dcera † Doroty Sedláčkové z Černívska (křest syna Jana 1838)", "zemřela před 31. 1. 1854",
                "† nejspíš 9. 5. 1852 Svučice čp. 39 – „Anna Češková, domkářka“, 48 let (stejný věk jako 21 let při svatbě 1825); "
                "manžela zápis neuvádí a dům je o číslo vedle, proto jen pravděpodobné",
                "jméno: Anna (zápisy 1838, 1853, 1854, 1857, 1859, 1871, 1888), jednou omylem Dorota (křest vnuka Václava 1865)"],
             r=["pohori_krest_josef_ceska_1888", "pohori_krest_vaclav_ceska_1857",
                "pohori_snatek_tomas_ceska_anna_brozakova_1871", "pohori_snatek_josef_ceska_katerina_balikova_1854", "pohori_krest_maria_ceskova_1859", "pohori_krest_jan_ceska_1853",
                "pohori_krest_jan_ceska_1838", "cernivsko_krest_vaclav_ceska_1865", "pohori_krest_marie_ceskova_1826", "pohori_krest_vaclav_ceska_1828", "pohori_krest_anna_ceskova_1831", "cernivsko_snatek_josef_ceska_anna_sedlackova_1825", "cernivsko_snatek_jan_ceska_marie_manaskova_1864", "cernivsko_krest_josef_ceska_1821", "cernivsko_krest_anna_sedlackova_1801",
                "pohori_umrti_anna_ceskova_1852"],
             note="Babička Josefa Češky (č. 12) z otcovy strany a zároveň prababička Václava Češky (č. 28) – v rodokmenu "
                  "je dvakrát (také jako č. 113). Dvě podoby jména: všechny zápisy z fary Pohoří ji jmenují Anna – křest "
                  "syna Jana 1838 („Anna, dcera po † Dorotě Sedláčkové z Černíska, panství Drahenického“), křty vnuků "
                  "1853, 1857 a 1859, sňatky synů 1854 a 1871 i křest pravnuka Josefa 1888. Jen křest vnuka Václava "
                  "1865 v Uzeničkách (fara Černívsko) píše „Dorota roz. Sedláček z Černíska č. 4“ – farář tam nejspíš "
                  "zapsal jméno její matky Doroty. Původ: Černívsko a sousední Hošovice (stejná fara); sňatek syna "
                  "Tomáše 1871 uvádí „z Černíška (?) č. 1“. Jméno jejího otce neuvádí žádný zápis – křest dcery "
                  "Marie 1826 vysvětluje proč: „Anna, dcera z levého lože Doroty rozené Sedláčkovy z Hošovic“, "
                  "tedy dítě narozené mimo manželství. Při křtech Václava 1828 a Anny 1831 je Dorota „domkářka "
                  "z Hošovic“. V roce 1854 už nežila. Křest: 4. 11. 1801 v Černívsku čp. 1, matka „Dorothe rozená "
                  "Sedláčková z Černíska, panství Drahenic“, otec neuveden (N kn. 1, fol. 240). Jiná Anna s matkou "
                  "Dorotou v Černívsku 1795–1807 není (Anny 1805 a 1807 mají jiné matky, Marii a Josefu, a zapsané "
                  "otce Matěje (?) a Martina Sedláčka) a čp. 1 sedí na „Černíšek č. 1“ ze sňatku syna Tomáše 1871 "
                  "(deník ř. 95)."),
    50: dict(n="Martin Hevera", y="1799 – 1856", st="doc",
             f=["* 30. 10. 1799 Draheničky čp. 4 (fara Drahenice), syn chalupníka Vojtěcha Hevery a Anny",
                "rodem z Draheniček (v zápisech 1837 a 1852 „Drahenice č. 4, panství Březnice“)",
                "sourozenci: Jan Nepomuk (* 1795), Josef (* 1796); nevlastní bratr Matěj (* 1808, z otcova druhého manželství)",
                "matka Anna zemřela v květnu 1802, když mu byly dva a půl roku",
                "ze Svučic čp. 4 (?) (1837)", "× 9. 2. 1837 Pohoří, Marie Štěpánová; ženichovi 36 let",
                "domkář ve Svučicích čp. 44 (1852, 1856) – v domku tchána Jana Štěpána († 1852)",
                "křest vnuka 1888 ho uvádí jako domkáře ze Svučic čp. 23 (tehdy už 32 let po smrti)",
                "postavení: chudší – domkář ve Svučicích čp. 44",
                "† 6. 5. 1856 Svučice čp. 44, 58 let, dušnost"],
             r=["pohori_krest_josef_ceska_1888", "pohori_snatek_martin_hevera_marie_stepanova_1837",
                "pohori_krest_frantiska_heverova_1852", "pohori_umrti_martin_hevera_1856", "drahenice_krest_martin_hevera_1799", "drahenice_umrti_anna_heverova_1802"],
             note="Děd Josefa Češky (č. 12) z matčiny strany; v křtu 1888 jméno nad řádkem opraveno z „Matěje“ na "
                  "„Martina“. Narodil se 30. 10. 1799 v Draheničkách čp. 4 (Drahenice N kn. 1, sn. 94) – Draheničky "
                  "jsou malá ves fary Drahenice hned u Svučic, kam se Martin přiženil; pozdější zápisy píšou "
                  "zjednodušeně „Drahenice“. Věk při sňatku 1837 (36) i při úmrtí 1856 (58) s rokem 1799 zhruba "
                  "souhlasí. Starší bratři Jan Nepomuk (* 14. 5. 1795, ještě v čp. 1) a Josef (* 1. 8. 1796, N kn. 1, "
                  "sn. 89 a 91). Matka Anna zemřela v květnu 1802 ve 27 letech (Z kn. 3, sn. 79); otec se znovu oženil "
                  "s Magdalenou ze Vševil (?) a 1808 se mu narodil syn Matěj – snad ten Matěj Hevera, který se 1844 "
                  "ženil v Pohoří (viz níže). Sňatek 9. 2. 1837 "
                  "v Pohoří. Podle čitelného křtu dcery Františky "
                  "1852 byl synem † Vojtěcha Hevery, chalupníka z Drahenic čp. 4, a † Anny roz. Kudějové (?); "
                  "v roce 1852 bydlel v domku tchána Jana Štěpána, Svučice čp. 44. V rejstříku narozených Pohoří "
                  "1836–1872 je z Heverů jen Františka 1852 (a Josef 1869/70 – vnuk, nemanželský syn dcery Anny, "
                  "† 27. 1. 1870 v čp. 44) – kde se narodily ostatní "
                  "děti včetně prababičky Marie (č. 25), zatím nevíme. V rejstříku oddaných je ještě Matěj Hevera "
                  "1844 (fol. 55, nečteno) – snad bratr. Zemřel 6. 5. 1856 v čp. 44 na dušnost (58 let); šest dní "
                  "po něm zemřel v čp. 40 Josef Češka (č. 48), otec Václava, za kterého se Martinova dcera Marie "
                  "později provdala. Vdova Marie ho přežila o 36 let († 1892)."),
    51: dict(n="Marie Štěpánová", y="1811–1892", st="doc",
             f=["* 24. 11. 1811 Svučice čp. 44", "ze Svučic čp. 44 (1837, 1852)",
                "× 9. 2. 1837 Pohoří, Martin Hevera; nevěstě 24 let", "ze Svučic čp. 42 (1888)",
                "vdova od 6. 5. 1856", "9. 11. 1891 dostala 10 zl. z nadace pro slepé (přípisek u křtu) – na stáří nejspíš oslepla",
                "† 18. 4. 1892 Svučice čp. 44, 81 let, stářím – farář ji zapsal jako žebračku, vdovu po Martinu Heverovi"],
             r=["pohori_krest_josef_ceska_1888", "pohori_snatek_martin_hevera_marie_stepanova_1837",
                "pohori_krest_frantiska_heverova_1852", "pohori_krest_marie_stepanova_1811",
                "pohori_umrti_marie_heverova_1892"],
             note="Babička Josefa Češky (č. 12) z matčiny strany; v křtu 1888 jméno nad řádkem opraveno z „Anny“ na "
                  "„Marie“. Dcera domkáře Jana Štěpána ze Svučic; při sňatku 1837 24 let. Křest nalezen v kole 103: "
                  "24. 11. 1811 ve Svučicích čp. 44 (N kn. 6, sn. 25) – potvrzuje tužkovou poznámku u sňatku. V témž "
                  "domku dožila: zemřela 18. 4. 1892 jako „žebračka“ a vdova, 36 let po manželovi."),
    60: dict(n="Tomáš Balík", y="1824 – 1907", st="doc",
             f=["* 7. 12. 1824 Svučice čp. 24",
                "× 7. 2. 1853 Pohoří, Marie Zajíčková; ženichovi 27 let",
                "chalupník ve Svučicích čp. 24", "postavení: střední – chalupník ve Svučicích čp. 24",
                "chalupnický výminkář ve Svučicích čp. 24 (1907)",
                "† 6. 10. 1907 Svučice, 82 let, příčina: sešlost věkem",
                "význam: celý život na rodné chalupě ve Svučicích čp. 24; s manželkou Marií spolu 54 let"],
             r=["pohori_krest_ruzena_balikova_1901", "pohori_snatek_tomas_balik_marie_zajickova_1853",
                "pohori_snatek_josef_ceska_katerina_balikova_1854", "pohori_umrti_marie_balikova_1920", "pohori_umrti_tomas_balik_1907", "pohori_umrti_jan_balik_1896", "pohori_krest_tomas_balik_1824", "pohori_umrti_vaclav_balik_1858", "pohori_krest_petr_balik_1868", "cimelice_snatek_petr_balik_anna_varhanikova_1898", "pohori_krest_anna_balikova_1854", "pohori_krest_jan_balik_1856", "pohori_krest_vaclav_balik_1858", "pohori_krest_marie_balikova_1859", "pohori_krest_barbora_balikova_1862", "pohori_krest_vaclav_balik_1865", "pohori_krest_frantisek_balik_1871"],
             note="Děd Růženy Balíkové (č. 15) z otcovy strany; křest 1901. Sňatek 7. 2. 1853 v Pohoří, chalupu "
                  "čp. 24 převzal po otci Tomášovi. Zemřel 6. 10. 1907 jako výminkář na chalupě čp. 24, kde se podle "
                  "zápisu i narodil (Z kn. 14A, sn. 71). Křest 7. 12. 1824 Svučice čp. 24 (N kn. 6, sn. 90) s přípiskem "
                  "„† 6/10 1907“ – sedí s věkem 82 let 10 měsíců (ke sňatku 1853 uvedeno 27 let, o rok méně). Kmotrem "
                  "byl Jan Zajíček, sedlák z Mišovic – nejspíš děd jeho pozdější ženy Marie (č. 244). "
                  "Jeho sestra Kateřina se 1854 vdala za Josefa Češku, bratra prapraděda Václava (č. 24). "
                  "Děti s Marií (všechny ve Svučicích čp. 24, Pohoří N kn. 7): Anna 1854, Jan 1856, Václav 1858 "
                  "(zemřel malý), Marie 1859, Barbora 1862, Václav 1865 (odešel do Hainburgu v Rakousku), Petr 1868 "
                  "(č. 30) a František 1871 (zemřel malý)."),
    61: dict(n="Marie Zajíčková", y="1833 – 1920", st="doc",
             f=["* 17. 2. 1833 Mišovice čp. 12 (pokřtěna 25. 2. v Pohoří)", "bytem ve Svučicích čp. 29 (1853)",
                "× 7. 2. 1853 Pohoří, Tomáš Balík; nevěstě 19 let",
                "výminkářka ve Svučicích čp. 24, vdova (1920)",
                "† 26. 1. 1920 Svučice, 86 let, příčina: marasmus (sešlost věkem)",
                "význam: dožila se 86 let, z toho 67 let na chalupě ve Svučicích čp. 24"],
             r=["pohori_krest_ruzena_balikova_1901", "pohori_snatek_tomas_balik_marie_zajickova_1853",
                "pohori_krest_marie_zajickova_1833", "pohori_umrti_marie_balikova_1920", "pohori_umrti_tomas_balik_1907", "pohori_umrti_jan_balik_1896", "pohori_umrti_vaclav_balik_1858", "pohori_krest_petr_balik_1868", "cimelice_snatek_petr_balik_anna_varhanikova_1898", "pohori_krest_anna_balikova_1854", "pohori_krest_jan_balik_1856", "pohori_krest_vaclav_balik_1858", "pohori_krest_marie_balikova_1859", "pohori_krest_barbora_balikova_1862", "pohori_krest_vaclav_balik_1865", "pohori_krest_frantisek_balik_1871"],
             note="Babička Růženy Balíkové (č. 15) z otcovy strany; křest 1901. Dcera sedláka Františka Zajíčka "
                  "z Mišovic čp. 12; při sňatku 1853 jí bylo 19 a oba rodiče už nežili. Křest 1833 našel rejstřík "
                  "narozených (index kn. 17, sn. 34: „Zajíčkowa Marye, pag. 8“). Zemřela 26. 1. 1920 jako vdova "
                  "a výminkářka na chalupě ve Svučicích čp. 24, pohřbena 29. 1. v Pohoří (Z kn. 14A, sn. 118) – "
                  "potvrzuje přípisek „† 26/1 1920“ u křtu. Manžel Tomáš (č. 60) zemřel 6. 10. 1907 – vdovou "
                  "byla dvanáct let. Mezi lety 1854 a 1871 porodila osm dětí (výčet u manžela); kmotry jim byli "
                  "hlavně příbuzní její matky Štvánové ze Svučic a sousedé Šandovi z rodných Mišovic."),
    62: dict(n="Jan Varhaník", y="", st="doc",
             f=["chalupník v Rakovicích čp. 7 (1877, 1898, 1901)", "postavení: střední – chalupník v Rakovicích čp. 7",
                "syn † Martina Varhaníka, chalupníka z Rakovic čp. 7",
                "gramotnost: podpis – v únoru 1898 podpisem svolil k sňatku nezletilé dcery Anny"],
             r=["pohori_krest_ruzena_balikova_1901", "cimelice_krest_anna_varhanikova_1877",
                "cimelice_snatek_petr_balik_anna_varhanikova_1898"],
             note="Děd Růženy Balíkové (č. 15) z matčiny strany. Chalupu v Rakovicích čp. 7 (fara Čimelice) měl po otci "
                  "Martinovi (křest dcery Anny 1877). V únoru 1898 ještě žil – podpisem svolil k sňatku nezletilé "
                  "dcery. Jeho sňatek s Marií Bočkovou zatím nenacházíme: není v Pohoří 1858–1875 (rejstřík B i V), "
                  "v Čimelicích 1849–1879 (rejstřík ženichů W/V) ani v Mirotících, kam Boudy farností patří "
                  "(rejstřík oddaných W 1837–1876, kniha oddaných – Boudy 9/1876–1877)."),
    63: dict(n="Marie Bočková", y="* 1844", st="doc",
             f=["* 11. 4. 1844 Boudy čp. 15", "z Boud čp. 15 (v zápisech „z Bud“)",
                "dcera Františka Bočka, sedláka z Boud čp. 15, a Marie roz. Šimsové ze Střížovic"],
             r=["mirotice_krest_marie_bockova_1844", "pohori_krest_ruzena_balikova_1901",
                "cimelice_krest_anna_varhanikova_1877", "cimelice_snatek_petr_balik_anna_varhanikova_1898"],
             note="Babička Růženy Balíkové (č. 15) z matčiny strany. Narodila se 11. 4. 1844 na statku v Boudách "
                  "čp. 15 (Mirotice N kn. 9, sn. 183, p. 193) jako první dítě rodičů, kteří se vzali v dubnu 1842 "
                  "v Blatné; kmotry jí byli dědeček a babička Šimsovi ze Střížovic. Příjmení a dům potvrdily i křest "
                  "dcery Anny 1877 a její sňatek 1898 („Marie, rozená Bočkova z Bud č. 15“). Boudy (v matrikách "
                  "„Buda“) patřily k faře Mirotice. Mladší sourozenci z čp. 15: František Xaver 1845, Václav 1847 "
                  "a František 1857."),
    100: dict(n="Vojtěch Hevera", y="asi 1760 – 1833", st="doc",
              f=["* asi 1760 (73 let při úmrtí)",
                 "chalupník v Draheničkách čp. 1 (1795), od 1796 v čp. 4, fara Drahenice (1796, 1799, 1808, 1833; v zápisu 1852 „Drahenice č. 4, panství Březnice“)",
                 "postavení: střední – chalupník",
                 "× asi 1794, Anna, dcera Bartoloměje … z Dožic (?) (1. manželství) – sňatek v Draheničkách 1789–1795 není, nejspíš ve faře nevěsty",
                 "děti s Annou: Jan Nepomuk (* 14. 5. 1795, čp. 1), Josef (* 1. 8. 1796) a Martin (* 30. 10. 1799, čp. 4)",
                 "vdovec od května 1802 (Anna † ve 27 letech, snad při porodu)",
                 "× asi 1803, Magdalena, dcera Josefa Hvězdy (?) ze Vševil (?) (2. manželství, mezi V/1802 a 1808) – syn Matěj * 3. 7. 1808 Draheničky čp. 4",
                 "† 12. 9. 1833 Draheničky čp. 4, 73 let, úbytě (?); pohřben 14. 9."],
              r=["pohori_snatek_martin_hevera_marie_stepanova_1837", "pohori_krest_frantiska_heverova_1852", "drahenice_krest_martin_hevera_1799", "drahenice_umrti_vojtech_hevera_1833", "drahenice_krest_jan_hevera_1795", "drahenice_krest_josef_hevera_1796", "drahenice_umrti_anna_heverova_1802", "drahenice_krest_matej_hevera_1808", "drahenice_snatek_jan_barbora_heverova_1795"],
              note="Otec Martina Hevery (č. 50). Kurentový sňatek 1837 jsme četli „po † Matějovi (?)“, čitelný křest "
                   "vnučky Františky 1852 ale jasně píše „syn † Vojtěcha Hevery, chalupníka z Drahenic č. 4, kraje "
                   "plzeňského, panství březnického“. V matrikách fary Drahenice (SOA Praha) je rodina zapsaná "
                   "v Draheničkách čp. 4: křest syna Martina 1799 a Vojtěchovo úmrtí 12. 9. 1833 v 73 letech "
                   "(Drahenice Z kn. 3, sn. 89). Snad jeho otcem byl Pavel Hevera, chalupník v Draheničkách čp. 4, "
                   "† 10. 4. 1816 v 88 letech (Z kn. 3, sn. 83) – domněnku podporuje sňatek Pavlovy dcery Barbory "
                   "8. 11. 1795 právě v domě čp. 4 (O kn. 2, sn. 58), kam se Vojtěch o rok později přestěhoval z čp. 1. "
                   "Kolo 143: nejstarší dítě s Annou je Jan Nepomuk 1795, sňatek tedy asi 1794 – v Draheničkách "
                   "1789–1834 ho není, nejspíš byl ve faře nevěsty. Anna zemřela v květnu 1802 ve 27 letech; "
                   "s druhou ženou Magdalenou měl syna Matěje 1808 (a snad už Matěje 5. 2. 1805, kde je otec čten "
                   "nejistě). Druhý sňatek v Draheničkách 1802–1816 také není."),
    101: dict(n="Anna Kudějová (?)", y="asi 1775 – 1802", st="doc",
              f=["* asi 1775 (27 let při úmrtí)",
                 "„vlastní dcera Bartoloměje, pastýře (?) z Dožic“ (křty synů Jana 1795 a Josefa 1796, čteno ve zvětšení – kolo 220)",
                 "z Dožic (?) (1852)", "„rozená Marauzová (?) z Po…žic (= Dožic ?)“ (křest syna Martina 1799) – nejspíš dcera Bartoloměje Marauše, obecního pastýře v Dožicích († 1810)",
                 "× asi 1794, Vojtěch Hevera, chalupník v Draheničkách čp. 1, od 1796 čp. 4",
                 "děti: Jan Nepomuk (* 1795), Josef (* 1796), Martin (* 1799)",
                 "† 2. (?) 5. 1802 Draheničky čp. 4, 27 let, snad při porodu"],
              r=["pohori_snatek_martin_hevera_marie_stepanova_1837", "pohori_krest_frantiska_heverova_1852", "drahenice_krest_martin_hevera_1799", "drahenice_krest_jan_hevera_1795", "drahenice_krest_josef_hevera_1796", "drahenice_umrti_anna_heverova_1802"],
              note="Matka Martina Hevery (č. 50); rodné příjmení a obec podle křtu vnučky 1852 („Anny roz. Kudějove "
                   "z Dožic“ ?), v kurentovém sňatku 1837 nepřečteny. Křest syna Martina 1799 má „Anna rozená "
                   "…zová (?) z Po…žic (?)“ – ani jedno čtení není jisté (viz nejasnosti). Kmotrem 1799 byl Josef "
                   "Pudig (?) z Drahenic – kdyby šlo o Kuděje, podpořilo by to čtení z roku 1852. Kolo 143: křty synů "
                   "Jana 1795 a Josefa 1796 ji jmenují „Anna, vlastní dcera Bartoloměje … z Dožic (?)“ – obec Dožice "
                   "(u Mladého Smolivce, asi 20 km západně) se tak opakuje ve čtyřech zápisech, příjmení otce čteme "
                   "jednou „Kašpar“ (?), jindy vůbec. Kudějové přitom v Draheničkách žili (čp. 9 v roce 1834, kmotra "
                   "Magdalena Kudějová 1805). Zemřela mladá: v květnu 1802 v čp. 4, 27 let, snad při porodu (Z kn. 3, "
                   "sn. 79) – Martinovi byly dva a půl roku. Kolo 162 (Porta fontium, fara Čížkov, kam Dožice patří): "
                   "sňatek s Vojtěchem v Dožicích 1789–1798 není a její křest ve faře 1770–1778 nenalezen. Stopa: "
                   "v Dožicích žil Bartoloměj Marauš, obecní pastýř (děti 1773, 1775, 1777; † 1810 v 78 letech) – "
                   "„Kašpar (?)“ z roku 1795 může být „pastýře“ a „…zová“ z roku 1799 „Maraušová“; ověřit čtením "
                   "zápisů 1795–1799 v plném rozlišení (deník ř. 162)."
                   " Kolo 220 (zvětšené snímky eBadatelny): 1795 i 1796 stojí „Bartoloměje Pa(s)týře (?) z Dožic“ (žádný Kašpar, 1796 zřetelně „z Do-žic“), 1799 „rozena ?arowa-zowa“ – nejspíš Marauzová/Maraušová. Otcem tedy velmi pravděpodobně byl Bartoloměj Marauš, pastýř v Dožicích (× 1771 Marie Anna, † 1810 v 78 letech); Anna se mu ale v Čížkově 1772 – VIII/1781 nenarodila – snad dcera z dřívějšího manželství nebo narozená jinde, kde pásl. Příjmení „Kudějová“ z roku 1852 bude omyl."),
    102: dict(n="Jan Štěpán", y="asi 1782 – 1852", st="doc",
              f=["* asi 1782 (při úmrtí 1852 70 let)", "domkář ve Svučicích čp. 44 (1811, 1837)", "postavení: chudší – domkář ve Svučicích čp. 44",
                 "manželka Josefka Kubátová (?) (křest dcery Marie 1811; sňatek zatím nenalezen)",
                 "† 17. 3. 1852 Svučice čp. 44, 70 let, stářím (měsíc čten z kurentu nejistě)"],
              r=["pohori_snatek_martin_hevera_marie_stepanova_1837", "pohori_krest_frantiska_heverova_1852",
                 "pohori_krest_marie_stepanova_1811", "pohori_umrti_jan_stepan_1852"],
              note="Otec Marie Štěpánové (č. 51) podle jejího křtu 1811, sňatku 1837 a křtu vnučky 1852 (už zesnulý). "
                   "Zemřel 17. 3. 1852 v čp. 44, 70 let (→ * asi 1782); pohřbil ho farář Jan Štěpán. Jmenovec "
                   "farář Jan Štěpán, který v Pohoří křtil (1833, 1852), příbuzný není; „Jan Štěpán“ u sňatku 1854 "
                   "je nejspíš on. Jeho žena Josefa ho přežila jen o necelých sedm měsíců († 8. 10. 1852 v čp. 44). "
                   "Stopa: v 1856 žil ve Svučicích čp. 14 jiný Jan Štěpán, chalupník (× Marie Krahulcová) – možná syn."),
    103: dict(n="Josefa Kubátová (?)", y="asi 1792 – 1852", st="doc",
              f=["* asi 1792 (při úmrtí 1852 60 let)", "z Vohar…ně (?)", "z Vohar… (?), panství orlického (křest dcery Marie 1811: „Josefka roz. Kubátová“)",
                 "domkářka ve Svučicích čp. 44 (1852)",
                 "† 8. 10. 1852 Svučice čp. 44, 60 let"],
              r=["pohori_snatek_martin_hevera_marie_stepanova_1837", "pohori_krest_frantiska_heverova_1852",
                 "pohori_krest_marie_stepanova_1811", "pohori_umrti_josefa_stepanova_1852"],
              note="Matka Marie Štěpánové (č. 51). Sňatek 1837 (kurent) čteme „Jozefy (?) roz. Kubákowy (?) z Bezdědic "
                   "(?)“, křest vnučky 1852 „Josefy roz. Kubátové z Vohar-ně (?)“ – příjmení i obec zůstávají nejisté. "
                   "Zemřela 8. 10. 1852 ve Svučicích čp. 44 jako „Josefa Štěpánová, domkářka“, 60 let (→ * asi 1792), "
                   "necelých sedm měsíců po muži Janovi; ve křtu vnučky Františky 10. 8. 1852 ještě žila. Ve stejném "
                   "roce tak v domě čp. 44 zemřeli oba Štěpánovi a narodila se jejich vnučka."),
    120: dict(n="Tomáš Balík", y="asi 1790 – 1854", st="doc",
              f=["* asi 1790 (21 let při sňatku 1812, 63 při úmrtí 1854)", "× 10. 5. 1812 Pohoří, Kateřina Sýkorová; ženichovi 21 let",
                 "chalupník ve Svučicích čp. 4 (1812)", "chalupník ve Svučicích čp. 24 (1824, 1853)",
                 "postavení: střední – chalupník ve Svučicích čp. 24",
                 "† 19. 1. 1854 Svučice čp. 24, 63 let, příčina: zápal plic"],
              r=["pohori_snatek_tomas_balik_marie_zajickova_1853", "pohori_snatek_josef_ceska_katerina_balikova_1854", "pohori_krest_tomas_balik_1824", "pohori_snatek_tomas_balik_katerina_sykorova_1812",
                 "pohori_umrti_tomas_balik_1854", "pohori_umrti_katerina_balikova_1829", "pohori_krest_katerina_balikova_1830", "pohori_krest_matej_balik_1813", "pohori_krest_jan_balik_1814", "pohori_krest_marie_balikova_1817", "pohori_krest_barbora_balikova_1819", "pohori_krest_anna_balikova_1822", "pohori_krest_katerina_balikova_1827", "pohori_krest_frantiska_balikova_1832", "pohori_umrti_martin_balik_1836", "pohori_umrti_frantiska_balikova_1837", "pohori_krest_martin_balik_1836", "pohori_snatek_jan_balik_josefa_klimova_1852", "pohori_krest_petr_balik_1868", "pohori_krest_barbora_balikova_1853", "pohori_krest_jan_ceska_1853", "pohori_krest_anna_balikova_1854", "pohori_krest_jan_balik_1856", "pohori_krest_vaclav_balik_1858", "pohori_krest_vaclav_balik_1865"],
              note="Otec Tomáše Balíka (č. 60). Oženil se 10. 5. 1812 v Pohoří, už jako chalupník ze Svučic (zapsán "
                   "dům čp. 4; svědkem Jan Balík, chalupník ze Svučic – příbuzný, nejspíš bratr; otec Jan zemřel už 14. 4. 1811). Chalupník ve "
                   "Svučicích čp. 24 při synově křtu 1824. Při sňatcích synů Jana 7. 9. 1852 a Tomáše 7. 2. 1853 žil (bez křížku); zemřel "
                   "19. 1. 1854 na zápal plic, 63 let (Pohoří Z kn. 13, sn. 75, pag. 145) – dvanáct dní před svatbou "
                   "dcery Kateřiny. Chalupa Svučice čp. 24 zůstala Balíkům do 20. století. Rodiče jmenuje až křest "
                   "dcery Kateřiny 29. 1. 1830: „syn po † Janu Balíkovi, chalupníku ze Swudčic, a † Lidmily roz. "
                   "Šálkowy (?) ze Swudčic“. Jeho starší bratr Josef Balík (asi 1782 – 1856) byl vysloužilý voják "
                   "(patentální invalida) ve Svučicích čp. 48 a 50. Děti (všechny Svučice čp. 24, kmotři skoro vždy "
                   "Matěj Šperda nebo Marie Šperdová ze Svučic a Jan nebo Marie Zajíčkovi z Mišovic): Matěj "
                   "(17. 1. 1813), Jan (24. 1. 1815 – dřív chybně 1814; voják, × 1852 do Minic), "
                   "Marie (2. 3. 1817), Barbora (11. 12. 1819), Anna (1/1822), Tomáš (7. 12. 1824), Kateřina "
                   "(30. 7. 1827 – 17. 9. 1829), Kateřina (29. 1. 1830), Františka (28. 9. 1832 – 13. 1. 1837) a Martin "
                   "(13. 11. 1836 – 20. 12. 1836). Ostatní Balíkové v rejstříku narozených 1823–1836 (Ignác, Václav, "
                   "Matěj, Antonín, Anna) jsou děti bratra Josefa z čp. 50. Číslo domu 4 v oddacím zápisu 1812 je dům "
                   "nevěsty – statek jejího otce Matěje Sýkory († 1818 v čp. 4); v roce 1815 tam hospodařil "
                   "Jan Sýkora, sedlák (N kn. 6 sn. 40)."),
    240: dict(n="Jan Balík", y="asi 1751 – 1811 (?)", st="doc",
              f=["* asi 1751 (?) (při pravděpodobném úmrtí 1811 60 (?) let)", "chalupník ve Svučicích", "postavení: střední – chalupník ve Svučicích čp. 24",
                 "† nejspíš 14. 4. 1811 Svučice čp. 24, 60 (?) let"],
              r=["pohori_krest_katerina_balikova_1830", "pohori_krest_frantisek_balik_1830", "pohori_umrti_jan_balik_1811", "pohori_krest_katerina_balikova_1827", "pohori_krest_frantiska_balikova_1832", "pohori_krest_ignac_balik_1826", "pohori_krest_vaclav_balik_1827", "pohori_krest_matej_balik_1831", "pohori_krest_antonin_balik_1833", "pohori_krest_anna_balikova_1836", "pohori_krest_martin_balik_1836"],
              note="Otec Tomáše Balíka (č. 120, asi 1790) a Josefa Balíka (patentálního invalidy, asi 1782) podle křtů vnoučat "
                   "z ledna 1830 (N kn. 6, sn. 119) – „po † Janu Balíkovi, chalupníku ze Swudčic“. Úmrtí: 14. 4. 1811 "
                   "zemřel „Jan Balík, chalupník z Swudčic“, dům čp. 24, asi 60 let (Z kn. 13, sn. 8, pag. 12) – "
                   "stejný dům, na kterém pak hospodařil Tomáš, proto ho ztotožňujeme (bez výslovného dokladu "
                   "příbuzenství). Svědek „Jan Balík, chalupník ze Svučic“ na Tomášově svatbě 10. 5. 1812 byl tedy "
                   "jiný Jan – nejspíš starší syn, který chalupu převzal první."),
    241: dict(n="Lidmila Šálková (?)", y="† před 1827", st="doc",
              f=["ze Svučic", "† před 30. 7. 1827"],
              r=["pohori_krest_katerina_balikova_1830", "pohori_krest_frantisek_balik_1830", "pohori_krest_katerina_balikova_1827", "pohori_krest_frantiska_balikova_1832", "pohori_krest_ignac_balik_1826", "pohori_krest_vaclav_balik_1827", "pohori_krest_matej_balik_1831", "pohori_krest_antonin_balik_1833", "pohori_krest_anna_balikova_1836", "pohori_krest_martin_balik_1836"],
              note="Matka Tomáše Balíka (č. 120). Rodné příjmení se v zápisech dělí podle synů: křty Tomášových dětí "
                   "(1827, 1830, 1832, 1836) píšou shodně „Lidmily roz. Šálkowy (?) ze Swudčic“, křty dětí jeho bratra Josefa "
                   "(1826, 1827, 1830, 1831, 1833, 1836) „Myškowy“ – v roce 1827 nejzřetelněji „Myškowy ze Swudčic“, 1826 snad "
                   "„z Kožli“. Buď písař jedno jméno četl dvojím způsobem, nebo byli Tomáš a Josef nevlastní bratři "
                   "(dvě Lidmily; Josef byl asi o osm let starší) – rozhodl by sňatek Jana Balíka (asi 1780–1790, kniha bez rejstříku). Při křtu "
                   "Ignáce 6/1826 zapsána bez křížku, od 7/1827 už „†“. Její úmrtí ale rejstřík zemřelých B 1808–1836 "
                   "neuvádí a v Z kn. 13 (sn. 30–31, 1826–1827) není – chybějící křížek 1826 byl nejspíš opomenutí "
                   "a zemřela před rokem 1808 nebo mimo farnost."),
    121: dict(n="Kateřina Sýkorová", y="asi 1793 – 1846", st="doc",
              f=["ze Svučic čp. 4", "dcera Matěje Sýkory, sedláka ze Svučic, a Marie Zajíčkové z Mišovic",
                 "* asi 1793 (19 let při sňatku 1812, 52 při úmrtí 1846)", "× 10. 5. 1812 Pohoří, Tomáš Balík; nevěstě 19 let",
                 "chalupnice ve Svučicích čp. 24",
                 "† 7. 3. 1846 Svučice čp. 24, 52 let, příčina: úbytě (?)"],
              r=["pohori_snatek_tomas_balik_marie_zajickova_1853", "pohori_snatek_josef_ceska_katerina_balikova_1854", "pohori_krest_tomas_balik_1824", "pohori_snatek_tomas_balik_katerina_sykorova_1812",
                 "pohori_umrti_katerina_balikova_1846", "pohori_umrti_katerina_balikova_1829", "pohori_krest_katerina_balikova_1830", "pohori_krest_matej_balik_1813", "pohori_krest_jan_balik_1814", "pohori_krest_marie_balikova_1817", "pohori_krest_barbora_balikova_1819", "pohori_krest_anna_balikova_1822", "pohori_krest_katerina_balikova_1827", "pohori_krest_frantiska_balikova_1832", "pohori_umrti_martin_balik_1836", "pohori_umrti_frantiska_balikova_1837", "pohori_krest_martin_balik_1836", "pohori_snatek_jan_balik_josefa_klimova_1852", "pohori_krest_petr_balik_1868", "pohori_krest_barbora_balikova_1853", "pohori_krest_jan_ceska_1853", "pohori_krest_anna_balikova_1854", "pohori_krest_jan_balik_1856", "pohori_krest_vaclav_balik_1865"],
              note="Matka Tomáše Balíka (č. 60) a Kateřiny Balíkové. Příjmení ve čtyřech zápisech: vlastní sňatek "
                   "1812 „Kateřina Sykorowa, wlastní dcera Matěge Sykory, sedláka z Swudic“, křest syna 1824, sňatky "
                   "dětí 1853 a 1854 („Šýko-rowé“). Dřív jsme ho v kurentu mylně četli jako Šimonová (opraveno "
                   "po přečtení jejího sňatku). Sedlácká dcera ze Svučic, vdala se na chalupu. Zemřela 7. 3. 1846 jako chalupnice "
                   "ve Svučicích čp. 24, 52 let, nejspíš na souchotiny („úbytě“ ?) – Pohoří Z kn. 13, sn. 60, pag. 116; "
                   "věk sedí se sňatkem 1812. Manžel Tomáš ji přežil o osm let. Rodný dům potvrzuje sňatek syna Jana "
                   "7. 9. 1852: „† Kateřiny rozené Sýkorové ze Swučic č. 4“ – statek jejího otce Matěje († 1818)."),
    242: dict(n="Matěj Sýkora", y="asi 1748 – 1818", st="doc",
              f=["* asi 1748 (při úmrtí 1818 70 let)", "sedlák ve Svučicích čp. 4", "postavení: zámožný – sedlák ve Svučicích",
                 "† 30. 5. 1818 Svučice čp. 4, 70 let, příčina: stáří"],
              r=["pohori_krest_tomas_balik_1824", "pohori_snatek_tomas_balik_katerina_sykorova_1812", "pohori_krest_katerina_balikova_1830", "pohori_krest_marie_balikova_1817", "pohori_krest_barbora_balikova_1819", "pohori_krest_anna_balikova_1822", "pohori_krest_katerina_balikova_1827", "pohori_krest_frantiska_balikova_1832", "pohori_umrti_matej_sykora_1818", "pohori_krest_martin_balik_1836"],
              note="Otec Kateřiny Sýkorové (č. 121): při jejím sňatku 10. 5. 1812 „Matěj Sýkora, sedlák ze Svučic“ "
                   "(bez křížku), při křtu vnuka Tomáše 7. 12. 1824 už „† Matěj Sýkora, sedlák ze Swudic“. Zemřel "
                   "30. 5. 1818 jako sedlák ve Svučicích čp. 4, 70 let, stářím (Z kn. 13, sn. 19; rejstřík „Sýkora "
                   "Matěj, pag. 33, 1818“) – čp. 4 je dům zapsaný u ženicha při sňatku dcery 1812 a vnuk Jan 1852 "
                   "uvádí matku „ze Swučic č. 4“. Ve křtu vnučky Barbory 12/1819 je ještě bez křížku (písař ho "
                   "vynechal), od 1824 „†“. V roce 1815 hospodařil na čp. 4 „Jan Sýkora, sedlák ze Svučic“ s ženou "
                   "Kateřinou (křest dcery Anny 14. 4. 1815, N kn. 6 sn. 40) – nejspíš Matějův syn, který statek "
                   "převzal; doloženo to není."),
    243: dict(n="Marie Zajíčková", y="† před 1824", st="doc",
              f=["z Mišovic", "† před 7. 12. 1824"],
              r=["pohori_krest_tomas_balik_1824", "pohori_krest_katerina_balikova_1830", "pohori_krest_barbora_balikova_1819", "pohori_krest_anna_balikova_1822", "pohori_krest_katerina_balikova_1827", "pohori_krest_frantiska_balikova_1832", "pohori_krest_martin_balik_1836"],
              note="Matka Kateřiny Sýkorové (č. 121). Křest vnučky Barbory 1819 ji jmenuje „matka Marye Zajíčkowa“; "
                   "křty vnoučat 1827, 1830 a 1832 shodně „† Marye roz. Zajíčkowy z Myššowic“ – pocházela tedy "
                   "z Mišovic (jen křest Tomáše 1824 píše „z Minic“, nejspíš omyl). Kmotry Balíkových dětí byli "
                   "1813–1832 pravidelně Jan Zajíček, sedlák z Mišovic, a Marie Zajíčková, selka z Mišovic – "
                   "nejspíš č. 244 a 245. Je proto možné, že Marie byla sestra Jana Zajíčka (č. 244); pak by "
                   "Tomáš Balík (č. 60) a Marie Zajíčková (č. 61), kteří se vzali 1853, byli bratranec a sestřenice "
                   "z druhého kolena. Doložené to není – rozhodl by křest Marie (asi 1765–1775, Mišovice). "
                   "Mezi zemřelými Sýkorovými v Pohoří 1808–1824 není (rejstřík zemřelých, zápisy 1810, 1813 a 1814 "
                   "jsou děti) – zemřela nejspíš před rokem 1808."),
    122: dict(n="František Zajíček", y="1797 (?) – 1841", st="doc",
              f=["sedlák v Mišovicích čp. 12 (1833–1841)", "postavení: zámožný – sedlák, statek Mišovice čp. 12",
                 "syn Jana Zajíčka, sedláka z Mišovic",
                 "× 15. 10. 1822 Pohoří, Marie Štvánová; ženichovi 22 let",
                 "† 14. 12. 1841 Mišovice, 44 let, příčina: mrtvice (?)",
                 "význam: zemřel šest týdnů před narozením syna Františka; statek zůstal vdově s malými dětmi"],
              r=["pohori_snatek_tomas_balik_marie_zajickova_1853", "pohori_krest_marie_zajickova_1833",
                 "pohori_krest_augustin_zajicek_1837", "pohori_krest_terezie_zajickova_1839",
                 "pohori_krest_frantisek_zajicek_1842", "pohori_umrti_frantisek_zajicek_1841",
                 "pohori_umrti_frantisek_zajicek_1843", "pohori_snatek_frantisek_zajicek_marie_skvarova_1822",
                 "pohori_krest_terezie_zajickova_1824", "pohori_krest_jakub_zajicek_1826",
                 "pohori_umrti_jan_zajicek_1834", "pohori_umrti_marie_zajickova_1834", "pohori_krest_josef_zajicek_1829", "pohori_krest_petr_balik_1868", "pohori_krest_anna_balikova_1854", "pohori_krest_jan_balik_1856", "pohori_krest_vaclav_balik_1858", "pohori_krest_marie_balikova_1859", "pohori_krest_barbora_balikova_1862", "pohori_krest_vaclav_balik_1865", "pohori_krest_frantisek_balik_1871"],
              note="Otec Marie Zajíčkové (č. 61) – sedlák, tedy majitel celého statku Mišovice čp. 12. Křty dětí "
                   "jmenují jeho rodiče Jana Zajíčka a Marii roz. Hrůzovou (?); oba zemřeli roku 1834 (leden a "
                   "30. 3.), pak statek převzal František. Děti v Pohoří: Terezie 21. 2. 1824, Jakub 2. 5. 1826, "
                   "Josef 2. 11. 1829, Marie 1833, Augustin 1837 (zemřel), Terezie 1839, František 27. 1. 1842 "
                   "(† 4. 3. 1843). Zemřel 14. 12. 1841 ve 44 "
                   "letech (Pohoří Z kn. 13, sn. 53, pag. 102) – v zápisu úmrtí je dům čp. 11, jinde všude čp. 12. "
                   "Oženil se 15. 10. 1822 (O kn. 10, sn. 21) ve 22 letech – podle toho narozen asi 1800, podle věku "
                   "při úmrtí asi 1797. "
                   "Zajíčkovi z Mišovic čp. 4 (Václav) a domkáři Zajíčkovi z čp. 15 a 24 jsou jiné rodiny."),
    123: dict(n="Marie Štvánová", y="* asi 1806 – † před 1853", st="doc",
              f=["ze Svučic čp. 10", "dcera sedláka Jana Štvána ze Svučic",
                 "* asi 1806 (16 let při sňatku 1822)", "× 15. 10. 1822 Pohoří, František Zajíček; nevěstě 16 let", "† před 7. 2. 1853"],
              r=["pohori_snatek_tomas_balik_marie_zajickova_1853", "pohori_krest_marie_zajickova_1833",
                 "pohori_krest_augustin_zajicek_1837", "pohori_snatek_frantisek_zajicek_marie_skvarova_1822",
                 "pohori_krest_terezie_zajickova_1824", "pohori_krest_jakub_zajicek_1826", "pohori_krest_josef_zajicek_1829", "pohori_krest_petr_balik_1868", "pohori_krest_anna_balikova_1854", "pohori_krest_jan_balik_1856", "pohori_krest_vaclav_balik_1858", "pohori_krest_marie_balikova_1859", "pohori_krest_barbora_balikova_1862", "pohori_krest_vaclav_balik_1865", "pohori_krest_frantisek_balik_1871"],
              note="Matka Marie Zajíčkové (č. 61). Rodné příjmení je Štvánová: křty vnoučat 1854–1871 ho píšou "
                   "zřetelně („Marie rozené Štvánové ze Svučic“, 1862 a 1865 „rozené Štván ze Svučic č. 10“, 1871 "
                   "„Štvánovy ze Svučic č. 10“) a kmotry dětí byli Jan Štván, selský syn a pak chalupník ze Svučic, "
                   "a Marie Štvánová, chalupnice ze Svučic čp. 29 – v tom domě bydlela její dcera Marie před svatbou 1853. "
                   "Ve starších zápisech v kurentu (1822–1837) jsme jméno četli Škvárová nebo Švárová a v křtu 1868 "
                   "Švárová (?); u křtu Václava 1858 písař zapsal kmotru „Barbora Švanová (Štvánová)“, obě podoby "
                   "tedy patří jedné rodině. Otec byl sedlák ve Svučicích a při její svatbě 1822 už nežil. Vdávala se "
                   "v 16 letech; děti: Terezie 1824, Jakub 1826, Josef 1829, Marie 1833, Augustin 1837, Terezie 1839, "
                   "František 1842. Úmrtí v rejstříku zemřelých Z 1847–1855 není."),
    124: dict(n="Martin Varhaník", y="† před 1877", st="doc",
              f=["chalupník v Rakovicích čp. 7", "postavení: střední – chalupník v Rakovicích čp. 7", "† před 18. 4. 1877"],
              r=["cimelice_krest_anna_varhanikova_1877"],
              note="Otec Jana Varhaníka (č. 62) podle křtu vnučky Anny 1877 (fara Čimelice), už zesnulý. Chalupa "
                   "v Rakovicích čp. 7 zůstala v rodině – hospodařil na ní syn Jan (1877, 1898); jeho dcera Anna se "
                   "odtud v roce 1898 provdala za Petra Balíka do Svučic."),
    125: dict(n="Marie Pragerová (?)", y="† před 1877", st="doc",
              f=["z Horních Nerestec čp. 7", "† před 18. 4. 1877"],
              r=["cimelice_krest_anna_varhanikova_1877"],
              note="Matka Jana Varhaníka (č. 62) podle křtu vnučky Anny 1877 („† Marie rodem Prager (?) z Horních "
                   "Nerestec č. 7“), už zesnulá; příjmení čteno nejistě. Horní Nerestce sousedí s Dolními Nerestcemi, "
                   "odkud byla Anna Krákorová (č. 13)."),
    126: dict(n="František Boček", y="asi 1816 – po 1877", st="doc",
              f=["* asi 1816 (26 let při sňatku 1842)", "× 26. 4. 1842 Blatná, Marie Šimsová",
                 "sedlák v Boudách čp. 15 (1842, 1844, 1857, 1877), v letech 1845–1847 psán „dominikalista“",
                 "postavení: zámožný – sedlák, statek Boudy čp. 15",
                 "syn Františka Bočka, sedláka v Boudách čp. 15, a Magdaleny roz. Čvejšové (?) z Boud"],
              r=["blatna_snatek_frantisek_bocek_marie_simsova_1842", "mirotice_krest_marie_bockova_1844",
                 "mirotice_krest_frantisek_bocek_1845", "mirotice_krest_vaclav_bocek_1847",
                 "cimelice_krest_anna_varhanikova_1877", "mirotice_krest_frantisek_bocek_1857"],
              note="Otec Marie Bočkové (č. 63). Oženil se 26. 4. 1842 v Blatné (O kn. 21, sn. 82), ve farnosti "
                   "nevěsty, jako 26letý „vlastní syn Františka Bočka, sedláka z Bud č. 15“ – proto sňatek nebyl "
                   "v rejstříku Mirotic. S Marií hospodařili na otcově statku v Boudách čp. 15; tam se jim narodily "
                   "děti Marie (1844), František Xaver (1845), Václav (1847) a František (1857) – v Boudách 8/1842 "
                   "až 6/1848 a 10/1848 až 1/1861 jiné děti na čp. 15 nejsou. V letech 1845–1847 jsou on i jeho otec "
                   "psáni „dominikalista“ (držitel vrchnostenské půdy), jinak sedlák. V roce 1877 ještě žil (bez "
                   "křížku); kmotrem vnučky Anny byl „Franz B…k (?), gruntovník z Bud č. 15“, nejspíš on sám. "
                   "Sourozenci: Václav, chalupník v Boudách čp. 29, a Barbora, provdaná Uhlířová v Boudách čp. 27. "
                   "V rejstříku oddaných Pohoří jsou dva jiné sňatky Františků Bočků (1859 s Barborou Vaňáčovou, "
                   "1871 s Marií Bidlovou) – vztah k němu nezjištěn."),
    127: dict(n="Marie Šimsová", y="* 1827", st="doc",
              f=["* 24. 6. 1827 Střížovice čp. 3", "× 26. 4. 1842 Blatná, František Boček",
                 "dcera Jana Šimsy, sedláka ze Střížovic čp. 3, a Kateřiny roz. Antonové",
                 "selka v Boudách čp. 15 (1857, 1859)"],
              r=["blatna_krest_marie_simsova_1827", "blatna_snatek_frantisek_bocek_marie_simsova_1842",
                 "mirotice_krest_marie_bockova_1844", "mirotice_krest_frantisek_bocek_1845",
                 "mirotice_krest_vaclav_bocek_1847", "cimelice_krest_anna_varhanikova_1877",
                 "mirotice_krest_frantisek_bocek_1857", "pohori_krest_vojtech_zeman_1859"],
              note="Matka Marie Bočkové (č. 63). Narodila se 24. 6. 1827 ve Střížovicích čp. 3 (Blatná N kn. 11, "
                   "str. 216). Vdávala se 26. 4. 1842 v Blatné – oddací matrika jí píše 16 let, podle křtu jí ale "
                   "bylo 14 let a 10 měsíců. Jiná Marie Šimsová ze Střížovic (* 8. 9. 1828, čp. 7, otec Jan Šimsa, "
                   "kolář) se 1849 vdala za Jana Koubka – to není ona. Křest vnučky Anny 1877 píše „Marie rodem "
                   "Šimsa ze Střížovic č. 3, okres Blatná“. Kmotry jejích dětí byli její rodiče (1844, 1845), "
                   "u Václava 1847 Jan Šimsa a Kateřina Šimsová, selka z Dobšic (?), u Františka 1857 Jan Šimsa, "
                   "chalupník z Dobšic (?), a Kateřina Šimsová, selka ze Střížovic. V roce 1859 šla jako „Marie "
                   "Boček, sedlka z Bud“ za kmotru synovi Anny Zemanové z Vejšic, která byla dcerou týchž rodičů – "
                   "tedy její sestře."),
    252: dict(n="František Boček", y="† před 1857", st="doc",
              f=["sedlák v Boudách čp. 15 (1842, 1844, 1857)", "v letech 1845–1847 psán „dominikalista“",
                 "postavení: zámožný – sedlák, statek Boudy čp. 15", "† před 17. 12. 1857"],
              r=["blatna_snatek_frantisek_bocek_marie_simsova_1842", "mirotice_krest_marie_bockova_1844",
                 "mirotice_krest_marie_josefa_bockova_1844", "mirotice_krest_frantisek_bocek_1845",
                 "mirotice_krest_anna_uhlirova_1847", "mirotice_krest_vaclav_bocek_1847",
                 "mirotice_krest_frantisek_bocek_1857"],
              note="Otec Františka Bočka (č. 126). Při synově svatbě 1842 a v křtech vnoučat 1844–1847 je zapsán bez "
                   "křížku jako sedlák, v letech 1845–1847 „dominikalista“ (držitel vrchnostenské půdy) v Boudách – "
                   "v únoru 1847 tedy nejspíš ještě žil. Křest vnuka Františka 17. 12. 1857 (Mirotice N kn. 10, "
                   "sn. 187) už píše „† Františka Bočka, sedláka z Bud N 15“. Děti: František (č. 126, statek čp. 15), "
                   "Václav, chalupník čp. 29, a Barbora, provdaná Uhlířová na čp. 27."),
    253: dict(n="Magdalena Čvejšová (?)", y="† před 1857", st="doc",
              f=["z Boud", "† před 17. 12. 1857"],
              r=["mirotice_krest_marie_bockova_1844", "mirotice_krest_marie_josefa_bockova_1844",
                 "mirotice_krest_frantisek_bocek_1845", "mirotice_krest_anna_uhlirova_1847",
                 "mirotice_krest_vaclav_bocek_1847", "mirotice_krest_frantisek_bocek_1857"],
              note="Matka Františka Bočka (č. 126), Václava a Barbory podle křtů jejich dětí 1844–1847 a 1857 "
                   "(„Magdaleny roz. Čvejš (?) z Bud“). Příjmení je v kurentu nejisté – jednou se čte spíš Švejš; "
                   "stejně psaná rodina bydlela v Boudách čp. 26 a 28 (Vojtěch, chalupník čp. 26, a jeho syn Jan, "
                   "domkář čp. 28) a odtud byla i Terezie, matka Vojtěcha Uhlíře. V roce 1857 už nežila."),
    254: dict(n="Jan Šimsa", y="", st="doc",
              f=["sedlák ve Střížovicích čp. 3 (panství Blatná)", "× Kateřina Antonová, mlynářova dcera z Blatné"],
              r=["blatna_krest_marie_simsova_1827", "blatna_snatek_frantisek_bocek_marie_simsova_1842",
                 "mirotice_krest_marie_bockova_1844", "mirotice_krest_frantisek_bocek_1845",
                 "mirotice_krest_vaclav_bocek_1847", "mirotice_krest_frantisek_bocek_1857",
                 "pohori_krest_vojtech_zeman_1859"],
              note="Otec Marie Šimsové (č. 127), sedlák ve Střížovicích čp. 3 (fara Blatná) – tak ho jmenuje křest "
                   "dcery 1827 i její sňatek 1842. Šel za kmotra vnoučatům Marii (1844), Františku Xaverovi (1845) "
                   "a Václavovi (1847) do Boud. Otec i Anny Zemanové z Vejšic podle křtu jejího syna Vojtěcha 1859; "
                   "v roce 1859 ještě žil. Kmotrem v Mirotících 1857 byl jiný Jan Šimsa, chalupník z Dobšic (?), "
                   "nejspíš jeho syn (v rejstříku Blatné je Jan Šimsa ze Střížovic narozený 1823). Jeho vlastní "
                   "sňatek (asi 1820–1822) ani křest zatím hledány nebyly."),
    255: dict(n="Kateřina Antonová", y="", st="doc",
              f=["dcera Jana Antoní (Anton), mlynáře z Blatné", "selka ve Střížovicích čp. 3"],
              r=["blatna_krest_marie_simsova_1827", "blatna_snatek_frantisek_bocek_marie_simsova_1842",
                 "mirotice_krest_marie_bockova_1844", "mirotice_krest_frantisek_bocek_1845",
                 "mirotice_krest_vaclav_bocek_1847", "mirotice_krest_frantisek_bocek_1857",
                 "pohori_krest_vojtech_zeman_1859"],
              note="Matka Marie Šimsové (č. 127). Křest dcery 1827 ji jmenuje „Kateřina, dcera Jana Antoní, mlynáře "
                   "z Blatné“ – pocházela tedy z mlynářské rodiny. Pozdější zápisy píší „z Blatné“, „z … mlýna“ "
                   "a „z Čermáku (?)“ – snad jméno mlýna. Za kmotru šla vnoučatům Marii (1844) a Františku Xaverovi "
                   "(1845); kmotrou v roce 1857 byla „Kateřina Šimsová, selka ze Střížovic“ – nejspíš ona sama."),
    256: dict(n="Jan Peterka", y="1727 – 1772", st="prob",
              f=["* 4. 9. 1727 Přestavlky (pokřtěn Jan Matouš), syn Jakuba Petrky a Kateřiny",
                 "syn Jakuba Peterky („Petrka“), hospodáře v Přestavlkách († 1752)",
                 "× 22. 11. 1750 Prčice, Alžběta, dcera Jana Dvořáka; oba poddaní panství Mitrovice",
                 "ze vsi Přestavlky, poddaný panství Mitrovice (1750–1765)", "manželka Alžběta",
                 "děti v Přestavlkách: Dorota (* 12/1751), Dorota (* 1/1755), Tomáš (* 29. 11. 1757), "
                 "Marie Magdalena (* 1760), Anna (* 1763), Jakub (* 1765), Martin (* 1768)",
                 "sedlák (rusticus) v Přestavlkách čp. 8",
                 "† 12. 3. 1772 Přestavlky čp. 8 (hladomor), zapsán 40 let; týž den pohřbena manželka Alžběta"],
              r=["prcice_krest_jakub_peterka_1765", "prcice_krest_marie_magdalena_peterkova_1760",
                 "prcice_snatek_jan_peterka_alzbeta_dvorakova_1750", "prcice_umrti_jakub_peterka_1752",
                 "prcice_krest_dorota_peterkova_1751", "prcice_krest_dorota_peterkova_1755",
                 "prcice_krest_tomas_peterka_1757", "prcice_umrti_martin_peterka_1761", "prcice_umrti_katerina_peterkova_1766", "prcice_umrti_katerina_peterkova_1770",
                 "prcice_krest_jan_matous_petrka_1727", "prcice_umrti_jakub_petrka_1726", "prcice_krest_matous_petrka_1730", "prcice_umrti_jan_peterka_alzbeta_1772", "prcice_umrti_peterkove_1772"],
              note="Otec Jakuba Peterky (č. 128), pokud je Jakubův křest 20. 7. 1765 (Prčice N kn. 5, sn. 53) ten "
                   "správný – proto jen pravděpodobný. **Narodil se nejspíš 4. 9. 1727 v Přestavlkách**: toho dne byl "
                   "v Prčici pokřtěn „Jan Matouš z otce Jakuba Petrky, Kateřiny manželky jeho, poddaných k statku "
                   "Mitrovickému“ (Prčice N kn. 3, sn. 16) – věk sedí na 23 let při sňatku 1750. Sourozenci z téže "
                   "knihy: Jakub (* asi 1724, † 12. 7. 1726, sn. 67) a Matouš (* 27. 8. 1730, matka zapsána "
                   "„Mariana“, sn. 34 – omyl, Jakubova žena Mariana zemřela 1723; nejspíš pozdější Matěj) a mladší bratr **Jakub Daniel * 20. 7. 1738, † 26. 8. 1738** a sestra Ludmila † 17. 10. 1733 v 7 týdnech (Prčice N kn. 4, sn. 27; Z sn. 73, 78; "
                   "kolo 186). Další Jakubovy děti doložené sňatky (kolo 196): **Martin × 1743** Kateřina Sladká (nejspíš "
                   "nevlastní bratr * 1713), **Magdalena × 1744** Jan Bořík (?) vel Richter a **Mariana** (svědkyně "
                   "1743) – matky neznámé. Nevlastní "
                   "sourozenci z otcových dřívějších manželství zemřeli malí: Anna 1717, Václav/„Jan“ 1719 (kolo 182; Pavel † 1709 byl syn Jakuba Šišky, kolo 185); z 2. manželství dále Marie * 31. 8. 1712 a syn * 7. 7. 1713 (jméno nezapsáno, kolo 185), z 3. Anna * VI/1720 a Jiřík * III/1723 – jejich osud neznámý (kolo 184). "
                   "**Oženil se 22. 11. 1750 v Prčici** jako „Joannes fil. leg. "
                   "Jacobi Petrka“ s Alžbětou, dcerou Jana Dvořáka (sn. 78); v zápisech 1749–1758 se příjmení píše "
                   "„Petrka“. Otec Jakub, hospodář v Přestavlkách, zemřel v dubnu 1752 ve věku 65 let (sn. 107). "
                   "Děti v Přestavlkách: Dorota (27. 12. 1751, sn. 10), druhá Dorota (6. 1. 1755, sn. 17), Tomáš "
                   "(29. 11. 1757, sn. 24), Marie Magdalena (10. 6. 1760, sn. 30; poddaní hraběnky Vratislavové), "
                   "Anna (1763), Jakub (1765) a Martin (1768). U dětí 1751–1760 jsou vždy tíž kmotři: Marie Magdalena "
                   "Charvátová, pekařka z Prčice, barvíř Jakub Just nebo jeho žena Kateřina a krejčí Václav Křepelka "
                   "z Přestavlk. Křty 1749–1770 jsou prošlé celé a jiný Jakub, syn Jana a Alžběty, v nich není – "
                   "Jakub (č. 128), kterému podle věku při sňatku a úmrtí vychází narození asi 1761–1762, se tedy "
                   "v Prčici nekřtil, pokud není ten z roku 1765. V Přestavlkách žily ještě rodiny Matěje Peterky "
                   "(podruh, syn Vojtěch † 1749; asi XI/1755 se oženil jako „honestus Mathias fil. leg. superstes "
                   "def. Jacobi Peterka“ – bez „viduus“, takže buď šlo o dva Matěje, nebo farář vdovectví nezapsal – "
                   "s Annou, dcerou Václava Šobíška (?), ševce – sn. 83; děti Dorota 1757, Jan 1760, Magdalena 1765, "
                   "Vojtěch 1768) a Pavla Petrky s Marií Magdalenou (děti Adam 1749, Dorota 1752, Vít 1754 † 1754, "
                   "Václav 1755, Alžběta 1758) – nejspíš Janovi bratři. Jan žil ještě v květnu 1769: 4. 5. 1769 zemřela "
                   "náhle „in domo Joannis Peterka“ v Přestavlkách žebračka Anna, 22 let (sn. 131) – hospodář „Jan“ "
                   "bez příjmení † 20. 4. 1764 v Přestavlkách (40 let, sn. 120) tedy není on. Zemřelí 1759–1770 dále: "
                   "Martin Peterka, podruh, † 11. 12. 1761 v Prčici, 50 let, v domě švagra (sn. 114; vdova Kateřina "
                   "† 29. 5. 1770 Přestavlky, 50, sn. 133) – snad další bratr; Kateřina Peterková, hospodyně, "
                   "† 6. 2. 1766 Přestavlky, 70 let (sn. 123) – snad matka; Anna Petrková, hospodyně, † 21. 4. 1768 "
                   "Přestavlky, 45 let, „in praedio Kejval (?)“ (sn. 130) – nejasné čí. Matěj je 1769 „casarius“ "
                   "(chalupník); jeho děti Mariana († 1765), František († 1765) a Vojtěch († 1769), Pavlovi Adam "
                   "a Václav († 1763). **Kolo 207 (Prčice 06, 13061):** **Jan zemřel 12. 3. 1772 v hladomoru** jako sedlák "
                   "v Přestavlkách čp. 8 („Peterka Joannes rusticus“, 40 let – ve skutečnosti 44), týž den i manželka "
                   "Alžběta (40); z domu zemřeli i Tomáš (17, 15. 2.), Anna (6 ?, 26. 2.) a Dorota (18, 22. 4.). Jakub "
                   "(č. 128) přežil jako asi sedmiletý sirotek. V hladomoru zemřeli i Janovi bratři Matěj (30. 3., čp. 10, "
                   "42 let) a snad Pavel (29. 2., čp. 14, 80 ? let) s manželkou Marií Magdalenou (10. 1.)."),
    257: dict(n="Alžběta Dvořáková", y="", st="prob",
              f=["dcera Jana Dvořáka, poddaná panství Mitrovice",
                 "× 22. 11. 1750 Prčice, Jan Peterka z Přestavlk",
                 "manželka Jana Peterky z Přestavlk (1750–1772)",
                 "† 12. 3. 1772 Přestavlky čp. 8 (hladomor), 40 let, týž den jako manžel"],
              r=["prcice_krest_jakub_peterka_1765", "prcice_krest_marie_magdalena_peterkova_1760",
                 "prcice_snatek_jan_peterka_alzbeta_dvorakova_1750", "prcice_krest_dorota_peterkova_1751",
                 "prcice_krest_dorota_peterkova_1755", "prcice_krest_tomas_peterka_1757", "prcice_umrti_jan_peterka_alzbeta_1772"],
              note="Matka Jakuba Peterky (č. 128) podle pravděpodobného křtu 1765. Rodné příjmení je ze sňatku "
                   "22. 11. 1750 v Prčici („Elisabetha fil. leg. Joannis Dworžak honesta puella“, sn. 78): oba "
                   "snoubenci byli farníci prčičtí a poddaní Mitrovic; odkud Dvořákovi byli, zápis neuvádí. "
                   "Roku 1754 je v Rohově svědkyní „Elisabetha Petrková“ a 1761 kmotrou „Elisabetha Peterková ex "
                   "Přestawlk“ – nejspíš ona."),
    512: dict(n="Jakub Peterka", y="asi 1687 – 1752", st="prob",
              f=["* asi 1687 (při úmrtí 65 let), syn Jakuba Peterky st. z Přestavlk († 12. 5. 1704); v křtech Prčice 1688–1689 není (kolo 223) → narozen nejspíš před 1688; ani sourozenci v křtech III/1688 – IV/1705 (kola 224, 228, 229, 230, 231); v Přestavlkách tehdy jen Jiřík Peterka × Alžběta (děti 1688, 1693) – podle kola 234 nejspíš Jiřík Kramlíček (?), který si 2. 2. 1684 vzal Alžbětu, vdovu po † Václavu Peterkovi (kandidát na děda); v Prčice 01 (13056) křty X/1685 – IV/1688 Jakub není, ale je tam mezera 28. 6. – 15. 9. 1687; 22. 6. 1677 pohřben v Přestavlkách Matěj starý Peterka (kolo 235); **otec Jakub st. se oženil 15. 8. 1677 v Přestavlkách s Annou, dcerou Petra Lonky (?)** (kolo 237) – Anna je nejspíš Jakubova matka (neověřeno); v křtech IX/1677 – IV/1688 žádné dítě Jakuba st. a Anny, Jakubův křest snad v mezeře VII–IX/1687 (kola 238–241); strýcové (?) Vít Peterka, kovář (× 1679 Lidmila, dcera Anna 1684) a Jiřík Peterka (× Mariana, děti 1681, 1684)",
                 "× 3. 8. 1707 Prčice, Kateřina, dcera Martina Duška (?) († asi 1708–1711?; děti nenalezeny)",
                 "× nejpozději 1711 (ne v Prčici) Anna, selka, † 25. 7. 1716, 25 let; děti Marie * 31. 8. 1712, syn (jméno nezapsáno) * 7. 7. 1713, Anna * 1. 4. 1715 († 20. 1. 1717)",
                 "× IX/1717 Prčice (jako vdovec), Mariana, dcera † Jakuba … z Dvorců (?), † 7. 4. 1723, 35 let; děti Václav * 23. 9. 1718 († 1719 jako „Jan“?), Anna * VI/1720, Jiřík * III/1723",
                 "× asi 1723–1724, Kateřina (č. 513) – matka Jana (č. 256), Ludmily (* asi VIII/1733, † 17. 10. 1733) "
                 "a Jakuba Daniela (* 20. 7. 1738, † 26. 8. 1738)",
                 "další děti doložené sňatky: Martin (× 1743), Magdalena (× 1744 Jan Bořík), Mariana (svědkyně 1743)",
                 "sestra Alžběta (× 4. 10. 1722 Prčice), bratr nejspíš Martin († 1724, × Eva, dcera Marie * 10. 7. 1710)",
                 "hospodář (oeconomus) v Přestavlkách, fara Prčice, panství Mitrovice",
                 "† 4/1752 Přestavlky (den asi 21.), 65 let, zaopatřen svátostmi"],
              r=["prcice_umrti_jakub_peterka_1752", "prcice_snatek_jan_peterka_alzbeta_dvorakova_1750", "prcice_umrti_katerina_peterkova_1766", "prcice_umrti_martin_peterka_1761",
                 "prcice_krest_jan_matous_petrka_1727", "prcice_umrti_jakub_petrka_1726", "prcice_krest_matous_petrka_1730",
                 "prcice_umrti_martin_peterka_1724", "prcice_snatek_matej_petrak_1731", "prcice_krest_barbora_petrkova_1731",
                 "prcice_snatek_jakub_peterka_katerina_1707", "prcice_snatek_jakub_peterka_mariana_1717", "prcice_umrti_jakub_peterka_st_1704", "prcice_krest_marie_peterkova_1712", "prcice_krest_syn_petrka_1713", "prcice_umrti_anna_peterkova_1716", "prcice_krest_anna_peterkova_1715", "prcice_umrti_anna_peterkova_1717", "prcice_krest_vaclav_peterka_1718", "prcice_umrti_jan_peterka_1719", "prcice_krest_anna_peterkova_1720", "prcice_krest_jirik_petrka_1723", "prcice_krest_katerina_petrkova_1716", "prcice_umrti_anna_peterkova_1721", "prcice_snatek_alzbeta_petrkova_1722", "prcice_umrti_mariana_petrkova_1723", "prcice_krest_marie_peterkova_1710",
                 "prcice_krest_jakub_daniel_petrka_1738", "prcice_snatek_vaclav_karasek_dorota_1736",
                 "prcice_snatek_jakub_sroyda_alzbeta_1740", "prcice_snatek_martin_peterka_katerina_1743",
                 "prcice_snatek_magdalena_petrkova_1744", "prcice_snatek_vaclav_petrka_anna_1742", "prcice_snatek_pavel_peterka_1744",
                 "prcice_umrti_ludmila_peterkova_1733", "prcice_umrti_jakub_daniel_peterka_1738", "prcice_umrti_anna_borikova_1744",
                 "prcice_umrti_katerina_rosalie_petrkova_1745", "prcice_umrti_veronika_peterkova_1747", "prcice_umrti_magdalena_petrikova_1742",
                 "prcice_krest_marie_magdalena_peterkova_1736", "prcice_krest_lucie_otilie_petrkova_1737", "prcice_krest_justina_petrkova_1744", "prcice_krest_katerina_petrkova_1744", "prcice_krest_katerina_rosalie_petrkova_1745", "prcice_krest_veronika_petrkova_1746", "prcice_krest_adam_eva_petrkovi_1747", "prcice_krest_marie_magdalena_petrkova_1748", "prcice_krest_jan_petrka_1748", "prcice_snatek_matej_peterka_anna_sobiskova_1755", "prcice_krest_jan_nepomuk_peterka_1760", "prcice_krest_frantisek_peterka_1762", "prcice_umrti_peterkove_1772"],
              note="Otec Jana Peterky (č. 256) podle jeho sňatku 22. 11. 1750 („Joannes fil. leg. Jacobi Petrka“, "
                   "Prčice N kn. 5, sn. 78) – pravděpodobný jako celá tato větev (č. 128 → 256). Zemřel v dubnu 1752 "
                   "jako „Jacobus Petrka oeconomus“, 65 let (sn. 107), * tedy asi 1687 – nejstarší známý Peterka. "
                   "Nejspíš i otec Matěje, který se asi XI/1755 ženil jako „syn zemřelého Jakuba Peterky“ (sn. 83), "
                   "a snad i Pavla Petrky z Přestavlk. Manželka zatím neznámá; jeho sňatek a křty dětí jsou před "
                   "rokem 1749 – v knihách fary Prčice před N kn. 5 (eBadatelna, starší svazky zatím neprošlé). "
                   "Manželkou mohla být Kateřina Peterková, hospodyně v Přestavlkách, † 6. 2. 1766 ve věku 70 let "
                   "(* asi 1696, sn. 123) – manžela zápis neuvádí. Synem snad i Martin Peterka (* asi 1711, † 1761 "
                   "v Prčici, sn. 114). **Kniha 1724–1732 (Prčice N kn. 3, kolo 174):** manželka Kateřina je potvrzena "
                   "křtem syna Jana Matouše 4. 9. 1727 (sn. 16, → č. 256, 513); syn Jakub (* asi 1724) zemřel 12. 7. 1726 "
                   "(sn. 67); u syna Matouše 27. 8. 1730 (sn. 34, tíž kmotři) je matka zapsána „Mariana“ – Jakub se "
                   "v Prčici 1724–1732 neženil a Kateřina tu nezemřela, takže spíš omyl (Mariana se jmenovala žena "
                   "Pavla Petrky). Ve vsi žili i: Martin Peterka † 29. 11. 1724, 39 let (* asi 1685, sn. 64 – nejspíš "
                   "bratr), Pavel Petrka s Marianou (dcera Barbora * 29. 11. 1731, sn. 41) a Matěj, „syn po neb. "
                   "Matějovi Petrákovi z Přestavlk“, který se 30. 10. 1731 oženil s vdovou Kateřinou (sn. 60; syn "
                   "Tomáš 1732, dcera Anna † 1732). **Kniha 1688–1723 (Prčice N kn. 2, kolo 178):** Jakub se poprvé "
                   "oženil 3. 8. 1707 jako „poctivý mládenec Jakub Peterka“ s Kateřinou, dcerou Martina Dušeho (Duška?) "
                   "(sn. 114), a podruhé v září 1717 jako „viduus Jacobus Peterka, filius defuncti Jacobi Peterka ex "
                   "pago Přestawlk“ s pannou Marianou, dcerou zemřelého Jakuba … z Dvorců (?) (sn. 122). **Jeho otcem "
                   "tedy byl Jakub Peterka st., zemřelý před zářím 1717** (ne Matěj Petrák – ten patří k jiné větvi). "
                   "Martin Peterka († 1724, * asi 1685) byl nejspíš Jakubův bratr. **Zemřelí 1689–1723 a oddaní "
                   "1719–1723 (Prčice N kn. 2, kolo 182):** otec **Jakub Petrka st. pohřben 12. 5. 1704** z Přestavlk "
                   "(sn. 180, věk na ořezaném okraji „4…“); matkou snad **Anna Peterková, „senex rustica“, † 17. 10. "
                   "1721, asi 68 let** (sn. 193); **sestra Alžběta**, „dcera po neb. Jakubovi Petrkovi z Přestavlk“, "
                   "se vdala 4. 10. 1722 (sn. 171, ženich nečitelný). Jakubovy ženy a děti: 1) Kateřina (× 1707) – "
                   "děti nenalezeny (Pavel † 5. 3. 1709, sn. 181, byl podle kola 185 syn Jakuba **Šišky**); její úmrtí "
                   "nenalezeno (pohřby 1708 a 1710–1711 místy vybledlé); "
                   "2) **Anna Peterková, selka, † 25. 7. 1716 ve 25 letech** (náhlé blouznění, sn. 187) – potvrzeno "
                   "křtem **1. 4. 1715 dcery Anny „otce Jakuba Peterky, matky Anny“** (sn. 145, kolo 184) – "
                   "dcera **Anna, 2 roky, † 20. 1. 1717** „progenita a Jacobo Peterka rustico Přestavlensi“ (sn. 188); "
                   "sňatek s ní v Prčici 1707–1719 zapsán není (nejpozději 1711 – dcera **Marie * 31. 8. 1712**, sn. 136, a syn "
                   "bez zapsaného jména * 7. 7. 1713, sn. 139, kolo 185); 3) Mariana (× IX/1717) – syn **Jan, 1 rok, † 2. 10. "
                   "1719** (sn. 191); **Mariana † 7. 4. 1723, 35 let** („Marjána manželka Jakuba Petrky z Přestawlk“, "
                   "sn. 171); 4) **Kateřina (č. 513)** – matka Jakuba (* asi 1724), Jana (1727) a Matouše (1730, kde "
                   "je „Mariana“ omylem). Čtvrtý sňatek (IV/1723 – asi 1724) v Prčici zapsán není (kniha 2 končí "
                   "1723, kniha 3 začíná IX/1724) – nejspíš v nevěstině faře. Jiný Peterka v Přestavlkách 1689–1703 "
                   "nezemřel; rod tam tedy asi přišel až s Jakubem st. kolem 1700, nebo dřív nezanechal stopu. "
                   "**Křty I/1714 – IV/1723 (sn. 140–169, kolo 184):** Anna * 1. 4. 1715 (matka Anna); s Marianou "
                   "**Václav * 23. 9. 1718** (sn. 156 – roční dítě pohřbené 2. 10. 1719 jako „Jan“ je nejspíš on, křest "
                   "Jana tu není), **Anna * VI/1720** (sn. 160) a **Jiřík * III/1723** (sn. 169) – Mariana zemřela 7. 4. "
                   "1723 asi po tomto porodu; Anna 1720 a Jiřík v zemřelých do IV/1723 nejsou. Křty IV–VI/1722 v knize "
                   "chybí (sn. 164). V Přestavlkách žil i **Matěj Petrka, chalupník, × Eva** – dcera Kateřina IX/1716 "
                   "(sn. 151); nejspíš Matěj Petrák st., otec Matěje (× 1731), snad Jakubův bratr. "
                   "**Křty XII/1707 – XII/1713 (sn. 91–95, 127–139, kolo 185):** s Kateřinou žádné dítě (III–VII/1708 "
                   "v knize chybí, 1711 je vybledlý, sn. 131–132 zčásti opakují rok 1710) – zemřela asi 1708–1711, "
                   "pokud nešlo o tutéž ženu pod dvojím jménem; s Annou **Marie * 31. 8. 1712** (sn. 136) a **syn "
                   "* 7. 7. 1713**, jehož jméno písař nevyplnil (sn. 139) – mohl to být Martin, podruh, † 1761 „50 let“. "
                   "Bratr **Martin Peterka × Eva** – dcera **Marie * 10. 7. 1710** (sn. 129); „Matěj Petrka × Eva“ 1716 "
                   "je možná tentýž Martin. V Přestavlkách žil i **Jakub Šiška × Anna** (Pavel * 12. 1. 1709, † 5. 3. "
                   "1709; dcera 11. 2. 1710; dítě 19. 3. 1712) – pozor na záměnu, „ſiſſky“ se snadno přečte jako "
                   "„Petrky“. Nejisté: 19. 8. 1709 Bartoloměj „z otce Vojtěcha Petr…(?), z matky Kateřiny“ (sn. 94). "
                   "**Prčice N kn. 4 (13059), křty XI/1732 – V/1741 a oddaní 1733 – VII/1739 (kolo 186):** s Kateřinou "
                   "syn **Jakub Daniel * 20. 7. 1738** (sn. 27); jiné Jakubovo dítě v těch letech není. Asi v srpnu 1736 "
                   "byl Jakub svědkem na svatbě Václava Karáska v Přestavlkách (sn. 58). Ve vsi dále Pavel Peterka × "
                   "Marie Magdalena (dcera Marie Magdalena * 28. 8. 1736, sn. 18) a Matěj Petrka „na Dušovém“ × Kateřina "
                   "(dcera Lucie Otilie * XII/1737, sn. 24) – „na Dušovém“ = grunt po Duškových, odkud byla Jakubova "
                   "1. žena. Přestavlky patřily k panství Mitrovice (hrabě Josef Vratislav z Mitrovic); 1734 je v Prčici "
                   "kmotrem hraběcí štolmistr „Joannes Peterka (?)“ (sn. 9–10) – čtení nejisté. "
                   "**Oddaní Prčice O kn. 4 VIII/1739 – XI/1748 (sn. 61–71, kolo 196):** syn **Martin × 19. 11. 1743** "
                   "Kateřina, dcera Jakuba Sladkého (sn. 67; svědkyně **Mariana, dcera Jakuba Peterky**) – nejspíš syn "
                   "* 7. 7. 1713 bez jména, pozdější podruh † 1761; dcera **Magdalena** svědkyní 13. 11. 1740 (sn. 63) a "
                   "**× 7. 7. 1744** vdovec Jan Bořík (?) vel Richter (sn. 68). Jakub byl 1743 naživu (bez křížku). "
                   "V Přestavlkách žil i **Jan Petrka** – jeho syn **Václav × 15. 7. 1742** Anna Filipová z Rohova "
                   "(sn. 64; svědek Martin Petrka) – snad Jakubův bratr. **Pavel Peterka** se 28. 1. 1744 ženil "
                   "podruhé jako vdovec (sn. 67). "
                   "**Zemřelí Prčice Z kn. 4, I/1733 – XI/1748 (sn. 72–89, kolo 197):** dcera **Ludmila † 17. 10. 1733** "
                   "v 7 týdnech (sn. 73; křest nenalezen) a syn **Jakub Daniel † 26. 8. 1738** ve 4 týdnech (sn. 78). "
                   "Magdalenin muž Jan Bořík ovdověl v V/1744 (Anna, 28 let, sn. 85); šafář Jan Bořík † V/1742 (sn. 83) "
                   "byl nejspíš jeho otec. Martinova dcera **Kateřina Rosalie † koncem VIII/1745** jako novorozeně (sn. 86) a Pavlova dcera "
                   "**Veronika † 17. 8. 1747** (1 r. 3 m., otec „inquilinus“ = podruh, sn. 88). Asi III/1742 zemřela "
                   "**Magdalena Petriková, 57 let** (* asi 1685, sn. 82) – čí žena, neuvedeno (Jana Petrky?). "
                   "**Křty Prčice N kn. 4, VI/1741 – XI/1748 (sn. 37–51, 90–99, kolo 198):** Martinovy dcery "
                   "**Justina * 14. 5. 1744** (sn. 46), **Kateřina Rosalie * 19. 8. 1745** (sn. 51, † za několik dní) a "
                   "**Marie Magdalena * 21. 1. 1748** (sn. 96) – kmotři mlynáři Kašičkovi z Nahlíku (?) a ovčačka Ludmila "
                   "Richterová. Pavlovy děti z 2. manželství (matka „Mariana“, 1746 a 1749–1758 „Marie Magdalena“): **Kateřina * 14. 11. "
                   "1744** (sn. 49), **Veronika * 26. 5. 1746** (sn. 92, † 1747) a **Jan * 13. 5. (?) 1748** (sn. 97). "
                   "Václav, syn Jana Petrky, žil v Rohově – dvojčata **Adam a Eva * 23. 3. 1747** (sn. 94). Jakubovy vlastní "
                   "děti po 1738 ani děti Magdaleny a Jana Boříka 1744–1748 nenalezeny (Jan Bořík × Anna měl ještě "
                   "Františka Josefa * 2. 5. 1744, sn. 46; Jan Bořík × Mariana – Matěj 1746 Přestavlky, Mariana 1748, "
                   "asi sládek – je spíš jiný). V Prčici-městě žil ponocný Martin Petrák × Johana (Matěj 30. 12. 1744, "
                   "Marie Magdalena 1747) – jiná rodina, stejně jako notář Martin Petrák (Dorota 1743). **Kolo 205:** 18. 11. 1755 se v Prčici oženil **Matěj (Mathias ?), "
                   "pozůstalý syn † Jakuba Peterky**, s Annou, dcerou ševce Václava Sobíška (?); oba mitroviční poddaní, "
                   "na okraji Přestavlky (13060 sn. 83) – nejspíš Jakubův syn Matouš * 1730 (Mathias/Matthaeus se "
                   "zaměňují). **Kolo 206:** nové děti synů: **Jan Nepomuk * 15. 5. 1760 v Rohově**, syn "
                   "Martina Peterky, pastýře (?), a Kateřiny (13060 sn. 30 – Martin tedy žil před smrtí 1761 v Rohově), a **František "
                   "* 14. 8. 1762** Přestavlky, syn Matěje a Anny (sn. 39). Alžběta Peterková (žena Jana, č. 256) byla 21. 10. 1761 "
                   "kmotrou v Rohově (sn. 36). **Kolo 207:** v hladomoru 1772 zemřeli synové **Jan (12. 3., čp. 8, i se ženou)** "
                   "a **Matěj, chalupník, 30. 3., čp. 10, 42 let** (→ * asi 1730, tedy opravdu Matouš * 27. 8. 1730), "
                   "jeho dcera Veronika (6. 5., 1 rok) a Pavel Peterka, chalupník, čp. 14, 80 (?) let (29. 2.) s ženou "
                   "Marií Magdalenou (10. 1., 40 let) – Pavel spíš Jakubův bratr než syn."),
    513: dict(n="Kateřina", y="", st="prob",
              f=["čtvrtá manželka Jakuba Petrky z Přestavlk (č. 512), sňatek asi 1723–1724 (ne v Prčici)",
                 "matka Jakuba (* asi 1724, † 1726), Jana Matouše (* 1727, č. 256), Matouše (* 1730), nejspíš Ludmily "
                 "(* asi VIII/1733, † 17. 10. 1733) a Jakuba Daniela (* 20. 7. 1738, † 26. 8. 1738)",
                 "nejspíš † 6. 2. 1766 Přestavlky jako Kateřina Peterková, hospodyně, 70 let (* asi 1696)"],
              r=["prcice_krest_jan_matous_petrka_1727", "prcice_umrti_katerina_peterkova_1766",
                 "prcice_snatek_jakub_peterka_mariana_1717", "prcice_umrti_mariana_petrkova_1723",
                 "prcice_krest_jakub_daniel_petrka_1738", "prcice_umrti_jakub_daniel_peterka_1738",
                 "prcice_umrti_ludmila_peterkova_1733"],
              note="Matka Jana Peterky (č. 256) podle jeho pravděpodobného křtu 4. 9. 1727 v Prčici („z otce Jakuba "
                   "Petrky, Kateřiny manželky jeho“, Prčice N kn. 3, sn. 16); rodné příjmení zápis neuvádí. Nejspíš "
                   "táž Kateřina Peterková, hospodyně ve vlastní chalupě v Přestavlkách, † 6. 2. 1766 ve věku 70 let "
                   "(sn. 123 v N kn. 5) – manžela ten zápis neuvádí. **Rozhodnuto v kole 182:** Jakubova předchozí "
                   "žena Mariana (× IX/1717) zemřela 7. 4. 1723 ve 35 letech („Marjána manželka Jakuba Petrky "
                   "z Přestawlk“, Prčice N kn. 2, sn. 171), takže „Kateřina“ u Janova křtu 1727 je správně a "
                   "„Mariana“ u Matouše 1730 je omyl. Kateřina byla Jakubova čtvrtá žena (1. Kateřina × 1707, "
                   "2. nejspíš Anna † 1716, 3. Mariana † 1723). Sňatek s ní (IV/1723 – asi 1724) v Prčici není – "
                   "kniha 2 končí 1723 bez něj a kniha 3 začíná IX/1724; byl nejspíš v nevěstině faře, odkud zjistit "
                   "i rodné příjmení. První Jakubova žena Kateřina (× 1707, dcera Martina Duška?) to není – "
                   "zemřela asi 1708–1711 (kolo 185). **Kolo 186:** v křtech Prčice N kn. 4 (XI/1732 – V/1741) má "
                   "s Jakubem jen syna Jakuba Daniela * 20. 7. 1738 (sn. 27) – bylo jí asi 42 let. **Kolo 197:** "
                   "Jakub Daniel zemřel 26. 8. 1738 (sn. 78); 17. 10. 1733 pohřbena Jakubova dcera Ludmila, 7 týdnů "
                   "(sn. 73) – její křest v knize není, matkou byla nejspíš Kateřina. **Kolo 204:** ani ve faře Sedlec "
                   "(Sedlec-BN 04, oddaní II/1723 – I/1725) sňatek není."),
    514: dict(n="Jan Dvořák", y="", st="prob",
              f=["otec Alžběty, provdané 1750 za Jana Peterku z Přestavlk"],
              r=["prcice_snatek_jan_peterka_alzbeta_dvorakova_1750"],
              note="Otec Alžběty Dvořákové (č. 257) podle jejího sňatku 22. 11. 1750 v Prčici (sn. 78). Bydliště "
                   "ani zaměstnání zápis neuvádí, jen že nevěsta byla farnice prčická a poddaná Mitrovic. "
                   "V Mrákoticích zemřel 15. 9. 1750 podruh Jakub Dvořák (53 let) – snad příbuzný. Kandidát z knihy "
                   "1724–1732 (Prčice N kn. 3): Jan Dvořák, soused prčický, se 27. 1. 1728 oženil s Johanou, dcerou "
                   "Jana Burýška (?) z Prčice (sn. 55–56); děti Václav (VIII/1729, sn. 28) a Kateřina (27. 9. 1732, "
                   "sn. 46) – Alžběta mezi nimi není, takže by byla z let po 1732 (Prčice 04). Byli ale poddaní statku "
                   "Prčického, kdežto Alžběta 1750 Mitrovic. Ještě dřív měl v Prčici děti „Jan Dvořák“ (syn Jakub "
                   "† 13. 12. 1724, sn. 64); 4. 4. 1730 zemřel Václav Dvořák, bývalý šafář (?) prčický, asi 75 let (sn. 72)."),
    258: dict(n="František Pobišek (?)", y="", st="prob",
              f=["ze vsi Rohov, poddaný panství Mitrovice (1763)", "manželka Marie Anna (Mariana)",
                 "děti v Rohově: Magdalena (* 13. 8. 1763), Josef (* 1767)"],
              r=["prcice_krest_magdalena_pobiskova_1763", "prcice_krest_jakub_sobisek_1771"],
              note="Otec Magdaleny Pobiškové (č. 129), pokud je její křest 14. 8. 1763 (Prčice N kn. 5, sn. 43) ten "
                   "správný – proto jen pravděpodobný. Příjmení se v obou zápisech (1763, 1767) dá číst Pobišek i Sobíšek. "
                   "Sňatek s Marií Annou v Prčici IX/1758 – II/1763 není (kolo 203). V Prčici svědčili **Petr Sobíšek z městečka "
                   "Sedlce** (29. 6. 1760) a **František Wonišek (?) ze Sedlce** (25. 5. 1762) – rodina snad ze Sedlce, kde byla "
                   "Magdalena 1763 pokřtěna. **Kolo 204:** v Sedlci (Sedlec-BN 04) oddaní X/1755 – I/1763 sňatek také není; Petr "
                   "Sobíšek byl sedlecký kostelník (aedituus), proto svědčil – stopa Sobíškové slábne. Sedlecká kniha "
                   "Magdalenin křest neobsahuje (Rohov patřil k Prčici). **Kolo 205:** ani v Prčici XI/1751 – VI/1758 sňatek není; "
                   "18. 11. 1755 se tam ale vdala Anna, dcera ševce Václava Sobíška (?), mitrovického poddaného, za Matěje "
                   "Peterku z Přestavlk – Sobíškové tedy žili i v okolí Přestavlk a Rohova, což čtení Sobíšek podporuje. **Kolo 206:** v Rohově II/1760 – VII/1763 "
                   "Pobiškovi děti nemají (Magdalena nejspíš první); jediný nejasný zápis 18. 5. 1762 (křest v Sedlci, jména přepsaná, "
                   "matka snad Mariana, 13060 sn. 38). V Prčici byla Kateřina Sobíčková ženou kostelníka a žil tam Matěj Sobíšek "
                   "× Anna (dcera Anna 1762, sn. 37) – Sobíškové jako rodina kostelníků (Prčice, Sedlec). **Kola 207–208:** v Rohově 1771 – IX/1779 "
                   "nezemřel ani on, ani Marie Anna (Prčice 06, 13061). **Sobíškové byli ševci v Přestavlkách:** Jiří Sobíšek, švec, "
                   "čp. 11 (žena Veronika † 6. 6. 1772, 50 let; dcera Marie Magdalena † 4. 8. 1779, sn. 86), a Václav, švec (dcera Anna "
                   "× 1755 Matěj Peterka) – František mohl být jejich příbuzný, což by vysvětlilo i sňatek Magdaleny do Přestavlk. **26. 4. 1771 Rohov čp. 2: křest Jakuba, syna "
                   "„Sobíšek Franciscus Sartor (?)“ a Magdaleny** (13061 sn. 4) – v Rohově tedy žil František **Sobíšek**; příjmení "
                   "„Pobišek“ je nejspíš špatné čtení. Matka Magdalena místo Marie Anny – druhá žena, nebo omyl."
                   " Kolo 215: druhý sňatek Františka v Prčici (VIII/1767 – XI/1770) ani v Sedlci (VII/1767 – X/1770) není a Mariana v Prčici "
                   "nezemřela (IV/1767 – X/1784) → „Magdalena“ 1771 je nejspíš omyl písaře. Jiné dítě v Rohově I/1771 – V/1784 nemají ani tam "
                   "nezemřeli – rodina se nejspíš po 1771 odstěhovala (Magdalena se 1792 vdávala z Rohova – snad sloužila)."),
    259: dict(n="Marie Anna", y="", st="prob",
              f=["manželka Františka Pobiška (?) z Rohova (1763, 1767)"],
              r=["prcice_krest_magdalena_pobiskova_1763"],
              note="Matka Magdaleny Pobiškové (č. 129) podle pravděpodobného křtu 1763; rodné příjmení zápis neuvádí."),
    262: dict(n="Tomáš Nevařil", y="", st="doc",
              f=["sedlák v Durdicích čp. 5 u Heřmaniček (fara Arnoštovice; 1764 a 1771 panství Smilkov, 1776 Prčice)",
                 "× před 1754, Anna (č. 263, † 1797)",
                 "děti v Arnoštovicích: Dorota (č. 131, * 1/1755), Jan (* 16. 5. 1757, † 1758), Matěj (* 11. 2. 1759, † 1759 ?), Václav (* 17. 8. 1760), Kateřina (* 24. 11. 1761, † 1764), František (?) (* 25. 5. 1764), Magdalena (1766), Anna (* 28. 6. 1769), Kateřina (* 22. 10. 1771)",
                 "postavení: sedlák"],
              r=["arnostovice_snatek_jakub_wistrkovsky_dorota_nevarilova_1776", "prcice_krest_frantisek_janouch_1801", "prcice_krest_dorota_wistrkovska_1794", "arnostovice_umrti_petr_nevaril_1756", "arnostovice_umrti_katerina_nevarilova_1764", "arnostovice_umrti_anna_nevarilova_1797", "arnostovice_krest_frantisek_nevaril_1764", "arnostovice_krest_katerina_nevarilova_1771", "arnostovice_krest_matej_nevaril_1759", "arnostovice_krest_vaclav_nevaril_1760", "arnostovice_krest_katerina_nevarilova_1761", "arnostovice_krest_jan_nevaril_1757", "arnostovice_krest_dorota_nevarilova_1755"],
              note="Otec Doroty Nevařilové (č. 131) podle jejího sňatku 16. 7. 1776 (Arnoštovice O kn. 10, sn. 8): "
                   "„Dorothea filia Nevařil Thomae rustici ex Durditz“, oba snoubenci poddaní panství Prčice, Durdice "
                   "čp. 5. Křest vnuka Františka Janoucha 8. 4. 1801 ale píše „Dorothea, dcera "
                   "Jana Newařila, sedláka z …“) – Jan byl snad Tomášův syn a nástupce na gruntu, nebo farář jméno "
                   "spletl. Křest vnučky Doroty 1794 má u matky „z Dürdig“, v prčické matrice 1763 „Durdiz“ – vše jsou "
                   "Durdice (dnes část Heřmaniček, okr. Benešov). Roku 1809 šel v Mrákoticích čp. 8 za kmotra "
                   "František Nevařil (?), sedlák z Di…/Du… – snad z Durdic, Dorotin bratr nebo synovec. V Durdicích "
                   "zemřel 30. 12. 1756 hospodář Petr Nevařil, 63 let (* asi 1693), a 24. 7. 1764 jeho vdova Kateřina, "
                   "60 let (* asi 1704) – pravděpodobně Tomášovi rodiče, přímý doklad ale chybí. V křestní knize "
                   "Arnoštovic 1719 – I/1745 (N kn. 3, id 3728, prošlá celá) Tomášův křest není a v Durdicích tam "
                   "nekřtí žádný Nevařil; rodina se objevuje až jako kmotři – 22. 4. 1737 „Kateřina Nawařilka "
                   "z Durdic“ (sn. 164) a 5. 7. 1740 „Petr Newařil z Durdic“ (sn. 186). Do Durdic tedy přišli "
                   "nejpozději 1737 a Tomáš se narodil jinde. Rejstřík zemřelých "
                   "Durdic 1753–1784 má i děti Nevařilovy Jana († 1758, 1 rok), Martina († 1759, 1 rok) a Kateřinu "
                   "(† 1764, 2 roky) – jsou to Tomášovi synové Jan (* 16. 5. 1757) a Matěj (* 11. 2. 1759; v rejstříku "
                   "čteno „Martin“) a dcera Kateřina (* 24. 11. 1761). Sám Tomáš do V/1784 v Arnoštovicích nezemřel a nezemřel "
                   "v Durdicích ani 1784–1833 (Z kn. 16, pag. 29–31 prošlé). Manželka **Anna** (č. 263) je doložena "
                   "křty dětí v N kn. 4 (1745–1762): Dorota 13. 1. 1755 (sn. 80), Jan 1757 (sn. 93), Matěj 1759 "
                   "(sn. 98), Václav 17. 8. 1760 (sn. 103) a Kateřina 1761 (sn. 111) – kmotry byli Spalenkovi "
                   "z Durdic; od 1760 se uvádí vrchnost hrabě Jan Jindřich z Bissingenu. Sňatek byl tedy před dubnem "
                   "1754, v oddací knize Arnoštovic (O kn. 9, XI/1749 – XI/1758) ale není – snad ve farnosti nevěsty. "
                   "Další křty v N kn. 5 (rejstřík sn. 118): syn František (?) 25. 5. 1764, Magdalena "
                   "1766, Anna 28. 6. 1769 a Kateřina 22. 10. 1771 („Thomas Nevařil rusticus ex Durditz, Anna uxor "
                   "nata Bastiana (?)“, čp. 5, poddaní panství Smilkov). Anna zemřela 27. 3. 1797 v čp. 5 jako selka, "
                   "62 let. Grunt pak držel další sedlák Nevařil, otec malých dětí † 1789–1806 (1799 snad „Pavel“) "
                   "– asi Tomášův syn. Tomáš mohl dožít jinde (na výměnku u dětí), nebo je „Jan“ z křtu 1801 opravdu "
                   "jiný člověk."),
    263: dict(n="Anna Baštová (?)", y="asi 1735 – 1797", st="doc",
              f=["* asi 1735",
                 "× před 1754, Tomáš Nevařil, sedlák v Durdicích čp. 5 (fara Arnoštovice, panství Smilkov)",
                 "děti v Arnoštovicích: Dorota (č. 131, * 1/1755), Jan (1757, † 1758), Matěj (1759), Václav (1760), Kateřina (1761, † 1764), František (?) (* 25. 5. 1764), Magdalena (1766), Anna (28. 6. 1769), Kateřina (22. 10. 1771)",
                 "† 27. 3. 1797 Durdice čp. 5, selka, 62 let, příčina: souchotiny"],
              r=["arnostovice_krest_frantisek_nevaril_1764", "arnostovice_krest_katerina_nevarilova_1771", "arnostovice_umrti_anna_nevarilova_1797", "arnostovice_krest_matej_nevaril_1759", "arnostovice_krest_vaclav_nevaril_1760", "arnostovice_krest_katerina_nevarilova_1761", "arnostovice_krest_jan_nevaril_1757", "arnostovice_krest_dorota_nevarilova_1755"],
              note="Manželka Tomáše Nevařila (č. 262): křest syna 25. 5. 1764 píše „Thomae Newařil et uxoris ejus "
                   "Annae, parentum ex Pago Durditz“, křest dcery Kateřiny 22. 10. 1771 „Anna uxor nata Bas-tiana (?)“ "
                   "– latinská podoba rodného příjmení, snad Baštová (čtení nejisté). Zemřela 27. 3. 1797 v Durdicích "
                   "čp. 5 jako selka, 62 let (Arnoštovice Z kn. 16). **Je matkou Doroty** (č. 131) – Dorotin křest "
                   "13. 1. 1755 (Arnoštovice N kn. 4, sn. 80) uvádí „otec Tomáš Newařil, m[atka] Anna, podd[aní] "
                   "smilkovští“; Anně bylo asi 20 let. Další děti v N kn. 4: Jan 16. 5. 1757 († 1758), Matěj "
                   "11. 2. 1759, Václav 17. 8. 1760 a Kateřina 24. 11. 1761 († 1764). Sňatek proto před dubnem 1754; "
                   "v oddací knize Arnoštovic (O kn. 9) za XI/1749 – XI/1758 není – nejspíš se brali ve farnosti "
                   "nevěsty. Rodné příjmení „Bastiana (?)“ zatím jen z jednoho zápisu (1771). Možná stopa: "
                   "v Durdicích byla 1737–1744 opakovaně kmotrou (u Hrubých, 1740 spolu s Petrem Nevařilem) "
                   "„Anna Bartová / Bartička z Heřmanic“ (N kn. 3, id 3728, sn. 164, 186, 199, 215). Zápis 1771 ale "
                   "na konci řádku má zřetelně dlouhé „ſ“ („Baſ-tiana“), čtení „Bartiana“ je proto málo "
                   "pravděpodobné – Bartovi z Heřmanic zůstávají jen slabou stopou."),
    510: dict(n="Jan Antoní", y="", st="doc",
              f=["mlynář v Blatné (1827)"],
              r=["blatna_krest_marie_simsova_1827"],
              note="Otec Kateřiny Antonové (č. 255) podle křtu vnučky Marie Šimsové 1827 (Blatná N kn. 11, str. 216): "
                   "„Jana Antoní, mlynáře z Blatné“. Který blatenský mlýn měl, zatím nevíme – pozdější zápisy píší "
                   "u Kateřiny „z Čermáku (?)“."),
    511: dict(n="Kateřina Augustinová (?)", y="", st="doc",
              f=["z Mračova (?) (obec čtena nejistě)"],
              r=["blatna_krest_marie_simsova_1827"],
              note="Matka Kateřiny Antonové (č. 255) podle křtu vnučky Marie Šimsové 1827. Rodné příjmení i obec jsou "
                   "v kurentu čteny nejistě."),
    244: dict(n="Jan Zajíček", y="asi 1761 – 1834", st="doc",
              f=["* asi 1761 (při úmrtí 1834 73 let)", "sedlák v Mišovicích čp. 12", "postavení: zámožný – sedlák v Mišovicích",
                 "† 1/1834 Mišovice čp. 12, 73 let, příčina: stáří"],
              r=["pohori_krest_marie_zajickova_1833", "pohori_krest_augustin_zajicek_1837", "pohori_krest_terezie_zajickova_1839", "pohori_krest_frantisek_zajicek_1842",
                 "pohori_snatek_frantisek_zajicek_marie_skvarova_1822", "pohori_krest_jakub_zajicek_1826",
                 "pohori_umrti_jan_zajicek_1834", "pohori_krest_josef_zajicek_1829"],
              note="Otec Františka Zajíčka (č. 122) podle sňatku syna 1822 a křtů vnoučat 1826–1842. Zemřel v lednu "
                   "1834 (Pohoří Z kn. 13, sn. 40, pag. 76; den je skrytý ve hřbetu knihy) ve věku 73 let, "
                   "manželka Marie ho přežila jen o necelé tři měsíce. V křtu 1824 kmotrem vnuka Tomáše Balíka "
                   "(č. 60) byl „Jan Zajíček, sedlák z Mišovic“ – nejspíš on."),
    245: dict(n="Marie Hrůzová (?)", y="asi 1766 – 1834", st="doc",
              f=["* asi 1766 (při úmrtí 1834 68 let)", "selka v Mišovicích čp. 12", "† 30. 3. 1834 Mišovice čp. 12, 68 let, příčina: stáří"],
              r=["pohori_krest_marie_zajickova_1833", "pohori_krest_augustin_zajicek_1837", "pohori_krest_terezie_zajickova_1839", "pohori_krest_frantisek_zajicek_1842",
                 "pohori_krest_jakub_zajicek_1826", "pohori_umrti_marie_zajickova_1834", "pohori_krest_josef_zajicek_1829"],
              note="Matka Františka Zajíčka (č. 122) podle křtů vnoučat 1826, 1833 a 1837; rodné příjmení i obec "
                   "(„z L…ů“ ?) čteme v kurentu nejistě. Zemřela 30. 3. 1834 jako selka z Mišovic čp. 12, 68 let "
                   "(Pohoří Z kn. 13, sn. 41, pag. 77; zápis úmrtí rodné příjmení neuvádí)."),
    246: dict(n="Jan Štván", y="† před 1822", st="doc",
              f=["sedlák ve Svučicích", "postavení: zámožný – sedlák ve Svučicích", "† před 15. 10. 1822"],
              r=["pohori_krest_marie_zajickova_1833", "pohori_krest_augustin_zajicek_1837",
                 "pohori_snatek_frantisek_zajicek_marie_skvarova_1822", "pohori_krest_terezie_zajickova_1824",
                 "pohori_krest_jakub_zajicek_1826", "pohori_krest_josef_zajicek_1829"],
              note="Otec Marie Štvánové (č. 123) podle jejího sňatku 1822 a křtů vnoučat 1824–1837 („po † Janu "
                   "Škwárowi (?), sedláku ze Swůdčic“; v křtu 1826 spíš „Šwárowi“). Příjmení je Štván – tak ho "
                   "zřetelně píšou křty pravnoučat 1854–1871 (viz č. 123); kurentové „Šwáro…/Škwáro…“ je nejspíš "
                   "tatáž podoba jména (Švan/Štván). Dům podle sňatku dcery 1822 Svučice čp. 10."),
    247: dict(n="Eleonora L…ová (?)", y="", st="doc",
              f=["z Drahenic (?)"],
              r=["pohori_krest_marie_zajickova_1833", "pohori_krest_augustin_zajicek_1837",
                 "pohori_snatek_frantisek_zajicek_marie_skvarova_1822", "pohori_krest_terezie_zajickova_1824",
                 "pohori_krest_jakub_zajicek_1826", "pohori_krest_josef_zajicek_1829"],
              note="Matka Marie Štvánové (č. 123) podle sňatku dcery 1822 a křtů vnoučat 1824–1837. Křestní jméno "
                   "Eleonora je nejzřetelnější v křtu Jakuba 1826; rodné příjmení začíná L… (dříve čteno Lam…ová, "
                   "v letech 1824 a 1826 spíš L…ková, v křtu Josefa 1829 „Lenkowy“ ? – tedy asi Lenková). "
                   "Obec „Drahe-nic“ (1824, 1826, 1829) – "
                   "nejspíš Drahenice u Březnice, ne Drahonice."),
    52: dict(n="Petr Krákora", y="? – před 1892", st="doc",
             f=["vojna: invalida (vysloužilý voják ?) na Smíchově u Prahy (1878)", "knížecí hlídač na Smíchově (?) (1892)", "† mezi 1878 a 1892"],
             r=["mirovice_snatek_vaclav_krakora_anna_vojckova_1878", "mirovice_krest_anna_krakorova_1892"],
             note="Děd Anny Krákorové; při sňatku syna Václava 1878 žil jako invalida (vysloužilec) na Smíchově "
                  "u Prahy, podle křtu vnučky 1892 už zesnulý."),
    53: dict(n="Magdalena Neužilová", y="? – před 1892", st="doc",
             f=["z Kosové Hory (okres Sedlčany)", "† před 1892"],
             r=["mirovice_snatek_vaclav_krakora_anna_vojckova_1878", "mirovice_krest_anna_krakorova_1892"],
             note="Babička Anny Krákorové; rodné příjmení a obec uvádí i sňatek syna Václava 1878 (Neužil…, "
                  "konec čten nejistě). Podle křtu vnučky 1892 už zesnulá."),
    54: dict(n="Vojtěch Vojček", y="? – před 1878", st="doc",
             f=["domkář v Dolních Nerestcích čp. 24 (1856)", "pobřežný (hlídač na řece) ve Voslově",
                "knížecí zaměstnanec (?) z Voslova čp. 4 (?) (1892)", "† před březnem 1878"],
             r=["mirovice_krest_vojtech_vojcek_1856", "mirovice_snatek_vaclav_krakora_anna_vojckova_1878", "mirovice_krest_anna_krakorova_1892"],
             note="Děd Anny Krákorové z matčiny strany. V prosinci 1856 domkář v Dolních Nerestcích čp. 24 "
                  "(v domě svého otce Josefa), kde se mu narodila dvojčata; později pobřežný ve Voslově (asi Oslov "
                  "u Vltavy). Při sňatku dcery Anny v březnu 1878 už nežil. Sňatek s Annou Kulasovou v Mirovicích "
                  "v oddílu Horosedel 1852 – 2/1856 a 10/1857 – 9/1858 není (s dokladem)."),
    55: dict(n="Anna Kulasová", y="", st="doc",
             f=["z Horosedel čp. 18", "dcera chalupníka Matěje Kulase"],
             r=["mirovice_krest_vojtech_vojcek_1856", "mirovice_snatek_vaclav_krakora_anna_vojckova_1878", "mirovice_krest_anna_krakorova_1892"],
             note="Babička Anny Krákorové z matčiny strany (křest 1892); rodiče uvádí křest jejích dvojčat 1856."),
    108: dict(n="Josef Vojček", y="", st="doc",
              f=["domkář v Dolních Nerestcích čp. 24 (1856)"], r=["mirovice_krest_vojtech_vojcek_1856"],
              note="Otec Vojtěcha Vojčka (č. 54) a pradědeček Anny Krákorové; podle křtu vnuků-dvojčat 1856. "
                   "Dům čp. 24 v Dolních Nerestcích, kde pak 1881–1892 bydleli Krákorovi."),
    109: dict(n="Josefa Hývová (?)", y="† před 1856", st="doc",
              f=["z Dolních Nerestec čp. 2", "† před prosincem 1856"], r=["mirovice_krest_vojtech_vojcek_1856"],
              note="Matka Vojtěcha Vojčka (č. 54); podle křtu vnuků 1856 už zesnulá. Příjmení čteno nejistě "
                   "(Hývová ?)."),
    110: dict(n="Matěj Kulas", y="", st="doc",
              f=["chalupník v Horosedlech čp. 18 (1856)"], r=["mirovice_krest_vojtech_vojcek_1856"],
              note="Otec Anny Kulasové (č. 55); podle křtu vnuků-dvojčat 1856."),
    111: dict(n="Marie Málková (?)", y="", st="doc",
              f=["z Mirovic (?)"], r=["mirovice_krest_vojtech_vojcek_1856"],
              note="Matka Anny Kulasové (č. 55); podle křtu vnuků 1856, příjmení i obec čteny nejistě."),
    114: dict(n="Matěj Maňásek", y="1801 – 1872", st="doc",
              f=["* 25. 11. 1801 Uzeničky čp. 19 (Černívsko N kn. 1, fol. 178)",
                 "domkář a mistr ševcovský v Uzeničkách čp. 19 (1836, 1837)", "obuvník v Uzeničkách čp. 19 (1864, 1865)",
                 "syn Josefa Maňáska, domkáře a ševcovského mistra z Uzeniček, a Barbory roz. Vejlupkové (psáno Waylupková / Waylužková) z Myštic, panství Blatná",
                 "druhé z devíti známých dětí, nejstarší z těch, které přežily dětství: sestra Barbora (* 15. 11. 1799, † 5. 1800), sourozenci Kateřina (* 1803, † 1827), Josef (* 1805), Martin (* 1807, × 16. 7. 1833 Marie Prokopová), Anna (* 1809), Marie (* 1812), Jan Nepomuk (* 1814), František (* 1817)",
                 "× 18. 11. 1828 Černívsko, Kateřina Řeznohová z Uzeniček čp. 17 (č. 115; ženichovi 26 let, nevěstě 23)",
                 "děti: Marie (* 8. 1. 1836, † 12. 1. 1836), Marie (* 5. 10. 1837, č. 57), Josef († 30. 1. 1843 hned po narození)",
                 "žil ještě 1. 2. 1864 (sňatek dcery Marie, bez křížku) a v dubnu 1864 (úmrtí vnuka Vojtěcha: „domkář z Uzeniček čp. 19“)",
                 "od 12. 3. 1869 vdovec",
                 "† 17. 5. 1872 Uzeničky čp. 19, domkář, vdovec, 72 let, stářím („věkem sešlý“); pohřben 20. 5. v Černívsku"], r=["cernivsko_krest_vaclav_ceska_1865", "cernivsko_snatek_jan_ceska_marie_manaskova_1864", "cernivsko_krest_marie_manaskova_1836", "cernivsko_krest_marie_manaskova_1837", "cernivsko_umrti_marie_manaskova_1836", "cernivsko_umrti_josef_manasek_1843", "cernivsko_krest_anna_manaskova_1862", "cernivsko_umrti_anna_manaskova_1862", "cernivsko_krest_vojtech_manasek_1863", "cernivsko_umrti_vojtech_manasek_1864", "cernivsko_krest_matej_manasek_1801", "cernivsko_snatek_matej_manasek_katerina_reznohova_1828", "cernivsko_umrti_katerina_manaskova_1869", "cernivsko_umrti_matej_manasek_1872"],
              note="Otec Marie Maňáskové (č. 57) a pradědeček Václava Češky (č. 28); podle křtu vnuka 1865 a křtů "
                   "dcer 1836 a 1837 (N kn. 3 Černívsko, fol. 36 a 64), které jmenují i jeho rodiče a tchána s tchyní. "
                   "Vlastní křest 25. 11. 1801 v čp. 19 našel rejstřík kn. 12 a kniha narozených N kn. 1; rodiče měli "
                   "do roku 1817 nejméně osm dětí, všechny v čp. 19 (deník ř. 97). "
                   "Švec jako jeho otec Josef; bratr Martin se 1833 ženil rovněž z čp. 19. S Kateřinou Řeznohovou se "
                   "oženil 18. 11. 1828 (O kn. 7, fol. 27 – dřív jsme hledali jen v letech 1829–1836, deník ř. 95, 98). "
                   "V Uzeničkách čp. 2 žil tehdy krejčí (?) Vojtěch Maňásek, "
                   "v Uzenicích čp. 18 František Maňásek – příbuzenství nezjištěno. Kniha zemřelých Z kn. 10 (oddíl "
                   "Uzeničky 1836–1866) zaznamenala v čp. 19 úmrtí jeho dcery Marie 1836, syna Josefa 1843, otce Josefa "
                   "1847, nevlastní matky Anny 1862 a dvou nemanželských dětí dcery Marie (1862, 1864). Žena Kateřina "
                   "zemřela 12. 3. 1869 a Matěj jako vdovec 17. 5. 1872, oba v čp. 19 (Z kn. 11, deník ř. 98)."),
    115: dict(n="Kateřina Řeznohová", y="1805 – 1869", st="doc",
              f=["* v lednu 1805 Uzeničky čp. 2 (den snad 12.; Černívsko N kn. 1, fol. 183), nemanželská – otec Vojtěch Řeznoha se k ní přihlásil, rodiče se vzali 5. 2. 1805, asi tři týdny po jejím narození",
                 "× 18. 11. 1828 Černívsko, Matěj Maňásek z Uzeniček čp. 19 (č. 114; nevěstě 23 let, z Uzeniček čp. 17)",
                 "† 12. 3. 1869 Uzeničky čp. 19, 64 let, souchotiny; v zápisu chybně „rozená Havlíčka z Uzeniček“, „vdaná 40 let“",
                 "z Uzeniček (1862: „z Uzeniček čp. 17“)", "dcera Vojtěcha Řeznohy, domkáře a zedníka (?), později obecního sluhy v Uzeničkách, a Kateřiny roz. Trušové (?), dcery hajného Josefa Truše z Uzeniček (křty dcer 1836, 1837 a vlastní křest 1805)",
                 "sourozenci: Tomáš (* 1806), Anna (* 1808, † 1809), Václav (* 1810), Marie (* 1812), nejspíš i Anna (* 1819)",
                 "rodné příjmení: 1836 a 1837 „Řeznohá / Řeznohy“ (?), 1843, 1862 a 1863 jasně „Řeznohová“, 1864 čteno Řynoha (?), 1865 „Řyno…pa“ (?)",
                 "děti: Marie (* a † 1836), Marie (* 1837, č. 57), Josef († 30. 1. 1843 hned po narození)"], r=["cernivsko_krest_vaclav_ceska_1865", "cernivsko_snatek_jan_ceska_marie_manaskova_1864", "cernivsko_krest_marie_manaskova_1836", "cernivsko_krest_marie_manaskova_1837", "cernivsko_umrti_josef_manasek_1843", "cernivsko_krest_anna_manaskova_1862", "cernivsko_krest_vojtech_manasek_1863", "cernivsko_krest_katerina_reznohova_1805", "cernivsko_snatek_vojtech_reznoha_katerina_trusova_1805", "cernivsko_snatek_matej_manasek_katerina_reznohova_1828", "cernivsko_umrti_katerina_manaskova_1869"],
              note="Matka Marie Maňáskové (č. 57); podle křtu vnuka Václava 1865 a křtů dcer Marie 1836 a 1837. "
                   "Rodné příjmení bylo v prvních zápisech špatně čitelné, čitelněji psané zápisy z let 1843, 1862 a "
                   "1863 a úmrtí její matky 1839 („Kateřina Řeznohová, manželka sluhy Woytěcha Řeznohy“) ho potvrzují: "
                   "Řeznohová. Otec Vojtěch Řeznoha (dřív chybně čteno „Mikuláš“), obecní sluha z Uzeniček (1836 "
                   "opraveno z „domkáře“), matka Kateřina rozená „Truž“ (?) z Uzeniček čp. 2 – podle křtů sourozenců "
                   "dcera hajného Josefa Truše. Vlastní křest: leden 1805, Uzeničky čp. 2, nemanželská, otec Vojtěch "
                   "Řeznoha se k ní přihlásil; rodiče se vzali 5. 2. 1805 (O kn. 6, deník ř. 97, 98). Sňatek s Matějem "
                   "Maňáskem 18. 11. 1828 ji jmenuje „Kateřina, dcera Wogtěcha Řeznohy, domkáře z Uzeniček“. Zemřela "
                   "12. 3. 1869 v čp. 19; farář ji zapsal jako „rozenou Havlíčkovou“ – podle věku (64), délky manželství "
                   "(40 let) a manžela Matěje je to ale ona; Havlíčková byla nejspíš žena Matějova bratra Josefa "
                   "(deník ř. 98)."),
    228: dict(n="Josef Maňásek", y="asi 1771 – 1847", st="doc",
              f=["* asi 1771 (při úmrtí 76 let; při sňatku 1799 ale zapsán 20 let, tj. * asi 1778)",
                 "syn Prokopa Maňáska, ševce v Uzeničkách (č. 456)",
                 "× 29. 1. 1799 Pohoří, Barbora Vejlupková z Myštic čp. 13 (č. 229; ženichovi 20 let, nevěstě 24)",
                 "švec (1801–1812), domkář a mistr ševcovský (obuvník) v Uzeničkách čp. 19, panství Drahenice (1817, 1833, 1836, 1837)",
                 "1. manželka Barbora roz. Vejlupková z Myštic (č. 229) – děti 1801–1817",
                 "† 13. 6. 1847 Uzeničky čp. 19, domkář, 76 let, stářím",
                 "2. manželka Anna roz. Karoch (?) z Drahenic († 11. 1. 1862 v čp. 19 jako jeho vdova, 75 let)",
                 "děti (všechny v čp. 19): Barbora (* 15. 11. 1799, † 5. 1800), Matěj (* 25. 11. 1801, č. 114), Kateřina (* 3. 11. 1803, † 1827), Josef (* 27. ? 10. 1805), Martin (* 6. 11. 1807, × 1833), Anna (* 18. 12. 1809), Marie (* 3. 2. 1812), Jan Nepomuk (* 6. 3. 1814), František (* 17. 9. 1817)"],
              r=["cernivsko_krest_marie_manaskova_1836", "cernivsko_krest_marie_manaskova_1837",
                 "cernivsko_snatek_martin_manasek_marie_prokopova_1833", "cernivsko_umrti_josef_manasek_1847", "cernivsko_umrti_anna_manaskova_vdova_1862", "cernivsko_umrti_katerina_manaskova_1827",
                 "cernivsko_krest_matej_manasek_1801", "cernivsko_krest_katerina_manaskova_1803", "cernivsko_krest_josef_manasek_1805", "cernivsko_krest_martin_manasek_1807",
                 "cernivsko_krest_anna_manaskova_1809", "cernivsko_krest_marie_manaskova_1812", "cernivsko_krest_jan_manasek_1814", "cernivsko_krest_frantisek_manasek_1817", "cernivsko_snatek_matej_manasek_katerina_reznohova_1828",
                 "pohori_snatek_josef_manasek_barbora_vejlupkova_1799", "cernivsko_krest_barbora_manaskova_1799", "cernivsko_umrti_barbora_manaskova_1800"],
              note="Otec Matěje Maňáska (č. 114); podle křtů vnuček Marie 1836 a 1837 a sňatku syna Martina 1833 "
                   "(„obuwnický mistr z Uzeniček“). Švec byl i syn Matěj. S první ženou Barborou měl v letech "
                   "1801–1817 nejméně osm dětí, všechny pokřtěné v Černívsku z Uzeniček čp. 19 (N kn. 1 a 2, deník "
                   "ř. 97); kmotrem byl opakovaně Matěj Prokopec (?), mlynář z Kostratí (?). Syn Josef (* 1805) je "
                   "nejspíš ten Josef Maňásek, „syn Josefa Maňáska a Barbory“, jemuž se 9. 12. 1838 v Uzeničkách "
                   "čp. 21 narodil syn Josef (čteno jen orientačně, N kn. 3 sn. 40); to dítě zemřelo v dubnu 1839 "
                   "(Z kn. 10 sn. 45). Josef starší zemřel 13. 6. 1847 v čp. 19 ve věku 76 let; jeho vdova Anna, "
                   "rozená Karoch (?) z Drahenic, zemřela tamtéž 1862 v 75 letech – byla to jeho druhá žena, první "
                   "žena Barbora (č. 229) zemřela před 18. 11. 1828 (sňatek syna Matěje ji uvádí s křížkem). "
                   "Svatbu s Barborou jsme našli ve faře nevěsty: 29. 1. 1799 v Pohoří, oddíl Myštice (O kn. 9, "
                   "fol. 59) – „Jozef Maniaſka, syn Prokopa Maniaſky, ševce v Uzeničkách“, 20 let. Ten věk nesedí "
                   "s věkem při úmrtí (76 let → * asi 1771); vlastní křest v rejstříku Pohoří 1754–1781 není. Josef "
                   "pokřtěný 15. 1. 1774 a Vojtěch 1776 jsou děti jiného Maňáska – podruha Václava ze Svobodky čp. 3; "
                   "Prokopovi se v Uzeničkách čp. 19 v lednu 1779 narodil syn Matěj, Josefův bratr (deník ř. 99)."),
    229: dict(n="Barbora Vejlupková", y="asi 1775 – před 1828", st="doc",
              f=["* asi 1774–1775 (při sňatku v lednu 1799 24 let); křest v rejstříku Pohoří 1754–1781 není",
                 "z Myštic čp. 13, panství Blatná (fara Pohoří); dcera Václava Vejlupka, tkadlce a domkáře v Myšticích (č. 458)",
                 "příjmení psáno Weylužková (1799, 1817), Waylupková (1801–1807, 1833), Waylušková / Waylužková (1809–1814, 1836, 1837) – dřív chybně čteno „Kylíčková“",
                 "× 29. 1. 1799 Pohoří, Josef Maňásek, syn ševce Prokopa Maňáska z Uzeniček (č. 228; ženichovi 20 let, nevěstě 24)",
                 "sestra Anna (* asi 1777) se ze stejného domu vdala 12. 11. 1799 za Matěje Lišku",
                 "děti 1799–1817: Barbora († 1800), Matěj (č. 114), Kateřina, Josef, Martin, Anna, Marie, Jan Nepomuk, František",
                 "† před 18. 11. 1828",
                 "sňatky synů Matěje (1828) a Martina (1833) ji uvádějí s křížkem jako zemřelou, křty vnuček 1836 a 1837 bez něj",
                 "v knize zemřelých Uzeniček 1810–1866 není (prošlo orientačně podle čísel domů)"],
              r=["cernivsko_krest_marie_manaskova_1836", "cernivsko_krest_marie_manaskova_1837",
                 "cernivsko_snatek_martin_manasek_marie_prokopova_1833",
                 "cernivsko_krest_matej_manasek_1801", "cernivsko_krest_katerina_manaskova_1803", "cernivsko_krest_josef_manasek_1805", "cernivsko_krest_martin_manasek_1807",
                 "cernivsko_krest_anna_manaskova_1809", "cernivsko_krest_marie_manaskova_1812", "cernivsko_krest_jan_manasek_1814", "cernivsko_krest_frantisek_manasek_1817", "cernivsko_snatek_matej_manasek_katerina_reznohova_1828",
                 "pohori_snatek_josef_manasek_barbora_vejlupkova_1799", "pohori_snatek_matej_liska_anna_vejlupkova_1799", "cernivsko_krest_barbora_manaskova_1799"],
              note="Matka Matěje Maňáska (č. 114), žena Josefa Maňáska (č. 228). Rodné příjmení bylo v zápisech "
                   "1833–1837 špatně čitelné (dřív čteno „Kylíček“); osm křtů jejích dětí 1801–1817 ho píše zřetelně: "
                   "Waylupková / Waylužková – dnešním pravopisem Vejlupková. Křty 1809–1817 jmenují i jejího otce "
                   "Václava, tkadlce (psáno „kadlce“) a domkáře z Myštic na panství Blatná (Myštice u Bělčic). "
                   "Josef byl při smrti 1847 ženatý podruhé (vdova Anna roz. Karoch (?) † 1862), Barbora tedy "
                   "zemřela dřív – podle křížku u jejího jména ve sňatku syna Matěje už před 18. 11. 1828. V oddílu "
                   "Uzeničky knihy zemřelých 1810–1866 její zápis není (prošlo orientačně podle čísel domů); 96letá "
                   "Barbora Maňásková, která zemřela v čp. 19 11. 10. 1832, je jiná – nejspíš Josefova matka (č. 457). "
                   "Kde a kdy Barbora zemřela, zůstává otevřené (deník ř. 96–98). Sňatek se konal ve faře nevěsty – "
                   "Myštice patřily tehdy k faře Pohoří: 29. 1. 1799, dům nevěsty Myštice čp. 13, „Barbora "
                   "Weylužkowa, dcera Wáclawa Weylužka, kadlce“, 24 let (O kn. 9, fol. 59). Ze stejného domu se "
                   "12. 11. 1799 vdávala i její sestra Anna, 22 let. Barbořin křest v rejstříku narozených Pohoří "
                   "1754–1781 není (z Vejlupků je tam jen Kateřina 1764 a Mariana 1769) – narodila se asi jinde "
                   "(deník ř. 99)."),
    230: dict(n="Vojtěch Řeznoha", y="asi 1782 – 1852", st="doc",
              f=["* asi 1782 (při úmrtí 70 let)",
                 "domkář (1806) a zedník (?) (1808–1812) v Uzeničkách čp. 2, 1819 v čp. 1",
                 "syn Vojtěcha Řeznohy, … (?) z Lažan (?) (č. 460)",
                 "leden 1805: přihlásil se k otcovství nemanželské dcery Kateřiny (č. 115)",
                 "× 5. 2. 1805 Černívsko, Kateřina Trušová, dcera domkáře Josefa Truše (č. 231; asi tři týdny po narození dcery, oba zapsáni jako 19letí a svobodní)",
                 "obecní sluha v Uzeničkách (1836, 1837, 1839; v roce 1836 opraveno z „domkáře“)",
                 "postavení: chudší – domkář, později obecní sluha a podruh",
                 "16. 4. 1839 mu v Uzeničkách čp. 17 zemřela manželka Kateřina („manželka sluhy Woytěcha Řeznohy“)",
                 "† 13. 8. 1852 Uzeničky čp. 1, podruh, 70 let, souchotiny",
                 "děti: Kateřina (* 1805, č. 115), Tomáš (* 1806), Anna (* 1808, † 1809), Václav (* 1810), Marie (* 1812), nejspíš i Anna (* 1819)"],
              r=["cernivsko_krest_marie_manaskova_1836", "cernivsko_krest_marie_manaskova_1837", "cernivsko_umrti_katerina_reznohova_1839",
                 "cernivsko_krest_katerina_reznohova_1805", "cernivsko_krest_tomas_reznoha_1806", "cernivsko_krest_anna_reznohova_1808", "cernivsko_krest_vaclav_reznoha_1810",
                 "cernivsko_krest_marie_reznohova_1812", "cernivsko_krest_anna_reznohova_1819", "cernivsko_umrti_vojtech_reznoha_1852", "cernivsko_snatek_vojtech_reznoha_katerina_trusova_1805", "cernivsko_snatek_matej_manasek_katerina_reznohova_1828", "cernivsko_umrti_anna_reznohova_1809"],
              note="Otec Kateřiny (č. 115); podle křtů vnuček Marie 1836 a 1837 („dcera Woytěcha Řeznohy, obecního "
                   "sluhy“ – dřív chybně čteno „Mikuláš“) a úmrtí manželky 1839. Křty jeho dětí 1805–1819 ho píší "
                   "„Wogtěch Řeznoha“, domkáře a zedníka (?) v čp. 2, později v čp. 1. Úmrtí 13. 8. 1852 v čp. 1 "
                   "(„Řeznoha Wogtěch, podruh z Uzeniček N. 1“, 70 let) mu přisuzujeme podle jména, obce a čísla "
                   "domu – jiný Vojtěch Řeznoha v Uzeničkách není. Obecní sluha byl zaměstnanec obce (posel, "
                   "hlídač) – obvykle bez vlastního hospodářství. Stopa: v dubnu 1844 zemřela v čp. 6 Dorota "
                   "Řeznohová (?), 70 let (Z kn. 10 sn. 48) – snad sestra, příbuzenství nezjištěno. S Kateřinou "
                   "Trušovou se oženil 5. 2. 1805 (O kn. 6, oddíl Uzeničky, sn. 27) – zápis ho jmenuje „Wogtěch, syn "
                   "Wogtěcha Řeznohy … z … (Lažan ?)“, 19 let; věk nesedí s věkem při úmrtí (70 let v roce 1852), "
                   "obec otce je čtena nejistě (deník ř. 98)."),
    231: dict(n="Kateřina Trušová (?)", y="asi 1779 – 1839", st="doc",
              f=["* asi 1779 (při úmrtí 60 let)", "z Uzeniček čp. 2; dcera Josefa Truše (?), domkáře a hajného v Uzeničkách (č. 462)",
                 "příjmení psáno „Truſſe“ (otec, 1805–1812), „Twaruž / Tmuž / Truž“ (?) (1836, 1837) – dřív čteno „Tvaruž“",
                 "× 5. 2. 1805 Černívsko, Vojtěch Řeznoha (č. 230; nevěstě zapsáno 19 let)",
                 "děti s Vojtěchem Řeznohou: Kateřina (* 1805, před svatbou, č. 115), Tomáš (* 1806), Anna (* 1808, † 1809), Václav (* 1810), Marie (* 1812), nejspíš i Anna (* 1819)",
                 "† 16. 4. 1839 Uzeničky čp. 17, 60 let, chřadnutí („Kateřina Řeznohová, manželka sluhy Woytěcha Řeznohy“)"],
              r=["cernivsko_krest_marie_manaskova_1836", "cernivsko_krest_marie_manaskova_1837", "cernivsko_umrti_katerina_reznohova_1839",
                 "cernivsko_krest_katerina_reznohova_1805", "cernivsko_krest_tomas_reznoha_1806", "cernivsko_krest_anna_reznohova_1808", "cernivsko_krest_vaclav_reznoha_1810",
                 "cernivsko_krest_marie_reznohova_1812", "cernivsko_krest_anna_reznohova_1819", "cernivsko_snatek_vojtech_reznoha_katerina_trusova_1805", "cernivsko_snatek_matej_manasek_katerina_reznohova_1828", "cernivsko_umrti_anna_reznohova_1809"],
              note="Matka Kateřiny (č. 115), žena Vojtěcha Řeznohy (č. 230); podle křtů vnuček Marie 1836 a 1837 "
                   "(„Kateřiny rozené Truž (?) z Uzeniček No 2“) a křtů jejích dětí 1805–1812, kde je „Kateřina, "
                   "dcera Jozefa Truſſe, hajného z Uzeniček“. Rodné příjmení je tedy nejspíš Trušová (Truš, Truše), "
                   "ne „Tvaruž“, jak jsme ho četli dřív. Podle věku při úmrtí se narodila asi 1779 – při narození "
                   "dcery Kateřiny 1805 jí bylo asi 26. V čp. 2 žil v roce 1865 krejčí (?) Vojtěch Maňásek."),
    456: dict(n="Prokop Maňásek", y="asi 1735 – 1809", st="doc",
              f=["* asi 1735 (při úmrtí 74 let)",
                 "švec (sutor) v Uzeničkách čp. 19, poddaný panství Drahenice (1779, 1799, 1809)",
                 "příjmení psáno Maniarzka (1779), Maniaſka (1799, 1809)",
                 "manželka Barbora roz. Prokopcová (?) (1779, č. 457)",
                 "děti: Josef (č. 228, × 1799), Matěj (* 1. 1779); nejspíš i Marie (× 11. 1799 v Černívsku, čteno orientačně)",
                 "† 17. 9. 1809 Uzeničky čp. 19, švec, 74 let, dušnost („na duchnotu“)"],
              r=["pohori_snatek_josef_manasek_barbora_vejlupkova_1799", "pohori_krest_matej_manasek_1779", "cernivsko_umrti_barbora_manaskova_1832",
                 "cernivsko_umrti_prokop_manasek_1809"],
              note="Otec Josefa Maňáska (č. 228); podle Josefova sňatku 29. 1. 1799 v Pohoří („Jozef Maniaſka, syn "
                   "Prokopa Maniaſky, ševce v Uzeničkách“). V lednu 1779 se mu v Uzeničkách čp. 19 – ve stejném "
                   "domku, kde pak ševcovali syn Josef a vnuk Matěj – narodil syn Matěj („Maniarzka Procopius sutor, "
                   "uxor Barbara Prokopeczin“; kniha Pohoří kn. 4, fol. 328). Ševcovské řemeslo v čp. 19 tak známe "
                   "přes tři generace. Jeho vlastní původ zatím neznáme: v rejstříku Pohoří 1754–1781 je 1760 "
                   "„Maniaš Prokop“, ale „Maniaš“ je tam jiná rodina (z Kožlí); Václav Maňásek, podruh ve Svobodce "
                   "čp. 3 (děti Josef 1774, Vojtěch 1776), mohl být jeho bratr – nedoloženo. Ve sňatku dcery Marie "
                   "v listopadu 1799 v Černívsku (O kn. 6, sn. 24, čteno orientačně) je „Maria, dcera Prokopa "
                   "Maniſky“ (deník ř. 98, 99). Zemřel 17. 9. 1809 v čp. 19 jako „Prokop Maniaſka, ševc z Uzeniček“, "
                   "74 let, na dušnost (Černívsko Z kn. 10, sn. 30 – snímek, který jsme v kole 96 vynechali); narodil "
                   "se tedy asi 1735, stejně stará jako jeho žena Barbora (* asi 1736). Při křtu syna Matěje 1779 mu "
                   "bylo asi 44 let. Za jeho života se v čp. 19 narodila i první vnučka Barbora (1799, † 1800) "
                   "(deník ř. 100)."),
    457: dict(n="Barbora Prokopcová (?)", y="asi 1736 – 1832 (?)", st="prob",
              f=["manželka ševce Prokopa Maňáska (č. 456) v Uzeničkách čp. 19 (1779)",
                 "rodné příjmení psáno „Prokopeczin“ (?) – tedy nejspíš Prokopcová; čteno nejistě",
                 "syn Matěj (* 1. 1779)",
                 "nejspíš ona: † 11. 10. 1832 Uzeničky čp. 19, vdova po ševci Prokopovi (?) Maňáskovi, 96 let (* tedy asi 1736)"],
              r=["pohori_krest_matej_manasek_1779", "cernivsko_umrti_barbora_manaskova_1832"],
              note="Nejspíš matka Josefa Maňáska (č. 228) – doložená je jen jako žena Prokopa Maňáska při křtu syna "
                   "Matěje v lednu 1779; Josefův křest jsme nenašli, takže to, že byla i jeho matkou (a ne např. "
                   "druhou ženou Prokopa), je odhad. Podporuje ho, že kmotrem Josefových dětí 1801–1817 byl opakovaně "
                   "Matěj Prokopec (?), mlynář z Kostratí (?) – nejspíš příbuzný z její strany. 96letá „Barbora "
                   "Maniaſková, vdova po … Prokopovi (?) Maniaſkovi, ševci z Uzeniček“, která zemřela 11. 10. 1832 "
                   "v čp. 19, je podle jména, domu a řemesla nejspíš ona; při křtu Matěje by jí bylo asi 43 let "
                   "(deník ř. 96, 99). Sedí to i s tím, že Prokop zemřel už 17. 9. 1809 (74 let, deník ř. 100) – "
                   "Barbora by pak byla vdovou 23 let."),
    458: dict(n="Václav Vejlupek", y="", st="doc",
              f=["tkadlec (psáno „kadlec“) a domkář v Myšticích, panství Blatná (1799 při sňatcích dcer; křty vnoučat 1809–1817)",
                 "příjmení psáno Weylužek (1799), Waylušek / Waylužka / Weylužka",
                 "dcery Barbora (č. 229, × 29. 1. 1799 Josef Maňásek) a Anna (× 12. 11. 1799 Matěj Liška), obě z Myštic čp. 13"],
              r=["cernivsko_krest_anna_manaskova_1809", "cernivsko_krest_marie_manaskova_1812", "cernivsko_krest_jan_manasek_1814", "cernivsko_krest_frantisek_manasek_1817",
                 "pohori_snatek_josef_manasek_barbora_vejlupkova_1799", "pohori_snatek_matej_liska_anna_vejlupkova_1799"],
              note="Otec Barbory Vejlupkové (č. 229); podle křtů jejích dětí Anny 1809, Marie 1812, Jana Nepomuka 1814 "
                   "a Františka 1817 v Černívsku („Barbora dcera Wáclawa Wayluška, kadlce z Myſſtic P. Blatna“). "
                   "Už v křtu nejstaršího vnuka Matěje 1801 je Barbora „kadlcowá“ (?) – z rodiny tkadlce. Myštice "
                   "dnes patří k Bělčicím, ale v 18. století patřily k faře Pohoří. Tam se v roce 1799 z domu Myštice "
                   "čp. 13 vdávaly obě jeho dcery – Barbora v lednu za Josefa Maňáska, Anna v listopadu za Matěje "
                   "Lišku (O kn. 9, fol. 59; deník ř. 99). Jeho manželku zatím neznáme; v rejstříku narozených Pohoří "
                   "1754–1781 jsou z Vejlupků dcery Kateřina 1764 a Mariana 1769 (rodiče nečteni) a „Anna 1778, "
                   "str. 320“ – na té straně je ale jen syn Antonín Jana Vejlupka z Myštic, Anna ne (chyba rejstříku). "
                   "Barbora v rejstříku není."),
    460: dict(n="Vojtěch Řeznoha", y="", st="doc",
              f=["z Lažan (?) – obec i zaměstnání (?) čteny nejistě",
                 "syn Vojtěch (č. 230) se 5. 2. 1805 oženil v Černívsku s Kateřinou Trušovou"],
              r=["cernivsko_snatek_vojtech_reznoha_katerina_trusova_1805"],
              note="Otec Vojtěcha Řeznohy (č. 230); podle sňatku syna 5. 2. 1805 v Černívsku („Wogtěch Syn Wogtěcha "
                   "Řeznohy … z … (Lažan ?)“). Slovo za jménem (zaměstnání nebo stav) a obec jsou špatně čitelné – "
                   "Lažany je několik (u Blatné, u Mirotic); ověřit podle křtu syna kolem roku 1782."),
    462: dict(n="Josef Truš (?)", y="", st="doc",
              f=["domkář v Uzeničkách (1805 při sňatku dcery, 1806), hajný v Uzeničkách, panství Drahenice (1808, 1810, 1812)",
                 "příjmení psáno „Truſſe“ (Truše) – čteno nejistě",
                 "dcera Kateřina (č. 231), provdaná za Vojtěcha Řeznohu"],
              r=["cernivsko_krest_katerina_reznohova_1805", "cernivsko_krest_tomas_reznoha_1806", "cernivsko_krest_anna_reznohova_1808",
                 "cernivsko_krest_vaclav_reznoha_1810", "cernivsko_krest_marie_reznohova_1812", "cernivsko_snatek_vojtech_reznoha_katerina_trusova_1805"],
              note="Otec Kateřiny Trušové (?) (č. 231); podle křtů jejích dětí 1805–1812 v Černívsku („Kateřina "
                   "dcera Jozefa Truſſe, hagného z Uzeniček Panſt. Drahenitz“). Hajný hlídal panský les. Ve stejné "
                   "knize se 13. 9. 1818 v čp. 2 objevuje i Josef Tw… / Tmaž (?), tovaryš – nejspíš syn nebo "
                   "příbuzný (stopa, čteno orientačně)."),
    96: dict(n="Martin Češka", y="† před 1831", st="doc",
             f=["domkář ve Svučicích, panství drahenické",
                "11. 10. 1825 povolil synu Josefovi sňatek (Černívsko)",
                "žil ještě 21. 9. 1828 (křest vnuka Václava)",
                "† mezi zářím 1828 a podzimem 1830 (křest vnuka Martina, syna Vojtěcha, Pohoří N kn. 6, fol. 120)"],
             r=["pohori_krest_jan_ceska_1838", "pohori_krest_marie_ceskova_1826", "pohori_krest_vaclav_ceska_1828", "pohori_krest_anna_ceskova_1831", "cernivsko_snatek_josef_ceska_anna_sedlackova_1825"],
             note="Otec Josefa Češky (č. 48); podle křtu vnuka Jana 1838 („syn po † Martinovi Češkovi, domkáři ze "
                  "Svučic“). Stejné rodiče uvádí i křest Jana, syna Vojtěcha Češky ze Svučic čp. 38, z 18. 11. 1834 – "
                  "Vojtěch byl tedy Josefův bratr. Martin je společný předek obou větví Češků (dědečka Jiřího "
                  "i babičky Marty). Ve vnukových křtech 1826 a 1828 ještě bez křížku, ve křtu vnuka Martina "
                  "(syn Vojtěcha, Svučice čp. 38, podzim 1830, https://digi.ceskearchivy.cz/6551/124/1513/1717/110/0) "
                  "a vnučky Anny 1831 už s křížkem."),
    97: dict(n="Anna", y="† před 1828", st="doc",
             f=["ze Svučic", "žila ještě na jaře 1826 (křest vnučky Marie)", "† před 21. 9. 1828 (křest vnuka Václava)"],
             r=["pohori_krest_jan_ceska_1838", "pohori_krest_marie_ceskova_1826", "pohori_krest_vaclav_ceska_1828", "pohori_krest_anna_ceskova_1831", "cernivsko_snatek_josef_ceska_anna_sedlackova_1825"],
             note="Matka Josefa Češky (č. 48), žena Martina Češky (č. 96); podle křtů vnoučat 1826–1838. Rodné příjmení "
                  "je ve všech zápisech špatně čitelné – začíná na „Šr…“ (1828 snad „Šrámovy“); jednou (1827, křest "
                  "vnuka Františka Xavera) snad omylem „Dorota“. Ve sňatku syna Josefa 1825 ji snad jmenuje pozdější "
                  "vpisek přes zápis („a matky … Anny rozené Šr…“ ?) – čtení nejisté."),
    99: dict(n="Dorota Sedláčková", y="1771 (?) – 1829", st="doc",
             f=["* 26. 2. 1771 Černívsko (křest v Pohoří), dcera mlynáře Václava Sedláčka a Doroty roz. Kochové (č. 198, 199)",
                "rozená Sedláčková z Černívska, panství Drahenice (křest dcery Anny 1801)",
                "domkářka v Hošovicích, nejspíš čp. 29 (1824, 1825, 1826, 1828)",
                "matka nemanželské dcery Anny (č. 49) – „dcera z levého lože“ (1826)",
                "děti (obě nemanželské): Jan Kilián (* 9. 12. 1796 Černívsko, otec Josef … ; nejspíš × 26. 10. 1824 Kateřina z Chobotu), Anna (* 4. 11. 1801 Černívsko čp. 1, č. 49)",
                "1. 4. 1821 se dceři Anně v Hošovicích čp. 29 narodil syn Josef (otec Josef Češka)",
                "povolila sňatek synu Janovi (1824) i dceři Anně (11. 10. 1825)",
                "žila ještě 21. 9. 1828 (křest vnuka Václava)",
                "† 26. 10. 1829 Hošovice čp. 29, 60 let, dušnost; zapsána jako „dcera Martina Sedláčka, mlynáře z Černíska“ (Martin byl nejspíš její bratr)"],
             r=["pohori_krest_jan_ceska_1838", "cernivsko_krest_vaclav_ceska_1865", "pohori_krest_marie_ceskova_1826", "pohori_krest_vaclav_ceska_1828", "pohori_krest_anna_ceskova_1831", "cernivsko_snatek_josef_ceska_anna_sedlackova_1825", "cernivsko_snatek_jan_sedlacek_1824", "cernivsko_snatek_jan_ceska_marie_manaskova_1864", "cernivsko_krest_josef_ceska_1821", "cernivsko_krest_anna_sedlackova_1801", "cernivsko_krest_jan_kilian_1796",
                "cernivsko_umrti_dorota_sedlackova_1829", "pohori_krest_dorota_sedlackova_1771"],
             note="Matka Anny Sedláčkové (č. 49); podle křtu vnuka Jana 1838 („Anna, dcera po † Dorotě Sedláčkové "
                  "z Černíska, panství Drahenického“). Otce Anny žádný zápis neuvádí, protože se Anna narodila mimo "
                  "manželství: křest vnučky Marie 1826 píše „Anna, dcera z levého lože Doroty rozené Sedláčkovy "
                  "z Hošovic“. V letech 1824–1828 žila jako domkářka v Hošovicích (sousední ves Černívska, stejná "
                  "fara), z domku čp. 29 se 1824 ženil syn Jan (otec rovněž neuveden) a 1825 vdávala dcera Anna; "
                  "oběma dávala svolení jen matka. Zemřela 26. 10. 1829 v Hošovicích čp. 29 v 60 letech na dušnost "
                  "(Černívsko Z kn. 10, sn. 63). Její jméno se omylem objevilo i při křtu pravnuka Václava 1865, kde "
                  "je zapsána jako Janova matka. Obě děti se narodily v Černívsku: Jan Kilián 9. 12. 1796 (otec zapsán "
                  "Josef … z Černívska, příjmení nečteme) a Anna 4. 11. 1801 v čp. 1 (otec neuveden); kmotry byli "
                  "u obou nejspíš tíž Jakub a Anna. Úmrtní zápis 1829 ji nazývá „dcerou Martina Sedláčka, mlynáře "
                  "z Černíska“. V rejstříku narozených Pohoří 1754–1781 je ale z Černívska jediná Dorota Sedláčková: "
                  "26. 2. 1771, dcera mlynáře Václava Sedláčka a Doroty (č. 198, 199). Martin Sedláček se týmž rodičům "
                  "narodil 1766 – byl tedy nejspíš Dorotin starší bratr (možná šrotýř v Černívsku čp. 4, † 1844); mlýn ale "
                  "po otci vedl bratr Matěj, takže písař roku 1829 nejspíš spletl otce s bratrem. Věk sedí přibližně "
                  "(při úmrtí zapsáno 60 let, podle křtu 58). Rodiče zemřeli ve mlýně čp. 1 – otec 1800, matka 1810 – "
                  "a právě v čp. 1 porodila Dorota 1801 dceru Annu. Žádný zápis sice nespojuje Dorotu s Václavem "
                  "výslovně, souhra křtu 1771 a mlýna čp. 1 je ale dost silná – Tomáš schválil (4. 12. 2026) vést "
                  "rodiče č. 198 a 199 jako jisté (deník ř. 95, 101, 102)."),
    198: dict(n="Václav Sedláček", y="asi 1729–1800", st="doc",
              f=["mlynář v Černívsku („z Černiska, mlynář“, „Molitor ex Černisko“), poddaný panství Drahenice (křty dětí 1755–1773)",
                 "mlýn Černívsko čp. 7 (křest dcery Ludmily 1773), později čp. 1 (1800) – nejspíš týž dům, jinak číslovaný",
                 "manželka Dorota roz. Kochová (č. 199)",
                 "děti (Pohoří kn. 4): Kateřina (* 26. 5. 1755), Alžběta (* 19. 11. 1763), Martin (* 2. 11. 1766), Matěj (* 24. 2. 1769), Dorota (* 26. 2. 1771, č. 99), Ludmila (* 29. 6. 1773); podle rejstříku nejspíš i Daniel (1757), Marie Magdalena (1759) a Barbora (1761) – neověřeno",
                 "19. 1. 1768 svědkem při křtu v Hošovicích („Václav Sedláček z Černíska“)",
                 "† 27. 3. 1800 Černívsko čp. 1, „Wáclaw Sedlaček Mlinař“, 71 let, souchotiny",
                 "mlýn po něm vedl syn Matěj (1805, 1808)"],
              r=["pohori_krest_katerina_sedlackova_1755", "pohori_krest_alzbeta_sedlackova_1763", "pohori_krest_martin_sedlacek_1766",
                 "pohori_krest_matej_sedlacek_1769", "pohori_krest_dorota_sedlackova_1771", "pohori_krest_ludmila_sedlackova_1773",
                 "cernivsko_umrti_vaclav_sedlacek_1800"],
              note="Otec Doroty Sedláčkové (č. 99) – doloženo jejím křtem 1771 (jediná Dorota Sedláčková z Černívska "
                   "v rejstříku) a narozením její dcery Anny 1801 ve mlýně čp. 1; Tomáš 4. 12. 2026 schválil vést jako "
                   "jisté. Dorotin úmrtní zápis 1829 sice jmenuje "
                   "jako otce Martina Sedláčka, mlynáře z Černíska, ale Martin byl podle křtu 1766 Václavův syn (farář "
                   "nejspíš zaměnil bratra s otcem). Václav "
                   "mlel v Černívsku nejméně od roku 1755, kdy se mu narodila dcera Kateřina; kmotry dětí 1763–1773 "
                   "byli stále tíž sousedé – Magdalena Zajíčková z Uzenic, Prokopcovi z Nového Mlýna a Jiří Patta "
                   "z Pohoří, sám mlynář. Při křtu Ludmily 1773 farář zapsal i číslo domu (Černívsko čp. 7) a rodné "
                   "jméno manželky. Zemřel 27. 3. 1800 ve mlýně čp. 1 v 71 letech na souchotiny (narodil se tedy asi "
                   "1729); sňatek (asi 1754) by byl v knize Pohoří kn. 3 (1721–1770). Mlýn po něm vedl syn Matěj – "
                   "1805 a 1808 tam zemřely jeho děti, zapsané jako děti „Matěje Sedláčka, mlynáře“ – ne Martin, jak "
                   "naznačoval Dorotin úmrtní zápis. Ve mlýně čp. 1 se 1801 narodila i vnučka Anna (č. 49), Dorotina "
                   "dcera; to je další doklad, že Dorota (č. 99) patří do této rodiny (deník ř. 95, 101, 102)."),
    199: dict(n="Dorota Kochová", y="asi 1730–1810", st="doc",
              f=["rozená Kochová („Dorothea uxor nata Koch“, křest dcery Ludmily 1773)",
                 "manželka mlynáře Václava Sedláčka v Černívsku (č. 198), poddaná panství Drahenice",
                 "děti 1755–1773 (u č. 198), mezi nimi Dorota (č. 99, * 1771)",
                 "† 2. 11. 1810 Černívsko čp. 1 (mlýn), „Dorota Sedláčkowa mlynářka (?)“, 80 let, stářím"],
              r=["pohori_krest_katerina_sedlackova_1755", "pohori_krest_alzbeta_sedlackova_1763", "pohori_krest_martin_sedlacek_1766",
                 "pohori_krest_matej_sedlacek_1769", "pohori_krest_dorota_sedlackova_1771", "pohori_krest_ludmila_sedlackova_1773",
                 "cernivsko_umrti_dorota_sedlackova_1810"],
              note="Matka Doroty Sedláčkové (č. 99) – doloženo jejím křtem 1771, ze stejných důvodů jako u manžela "
                   "(č. 198) vedeno jako jisté (Tomáš 4. 12. 2026). "
                   "Ve všech křtech je jen „Dorota“, rodné jméno Kochová uvádí jediný zápis (Ludmila 1773). Jako vdova "
                   "dožila ve mlýně čp. 1, kde mlel syn Matěj, a zemřela tam 2. 11. 1810 v 80 letech stářím (narodila se "
                   "tedy asi 1730). Úmrtní zápis neuvádí rodné jméno ani manžela, věk, mlýn i slovo „mlynářka“ ale sedí "
                   "(deník ř. 101, 102)."),
}

# Rody = osm větví podle pradědečků a prababiček (čísla 8–15). Doplňte, jakmile je znáte:
# 8: ("Novákové", "Jedna věta, kdo to byli a odkud – ukáže se na webu u rodu."),
LINES = {
    8: ("Peterkové z Úsilného", "Rod dědečka Stanislava Peterky – Úsilné (do 1924 Oselno) u Českých Budějovic, kam se "
                                "1883 přiženil Josef Peterka z Přestavlk u Sedlce-Prčice; dělníci a hlídači "
                                "v budějovických cihelnách, od roku 1910 s vlastním domkem. Starší generace: "
                                "sedláci a chalupníci v Přestavlkách (fara Prčice, panství Mitrovice) – Jakub Peterka "
                                "(× 1792 Magdalena Pobišková z Rohova), jeho syn Jan, chalupník v čp. 20, a vnuk "
                                "František, čeledín u koní, který se 1856 oženil s Barborou Peškovou z Chyšek "
                                "u Milevska."),
    9: ("Viktorovi z Úsilného", "Rod prababičky Anny Viktorové – čeledíni, dělníci a podruzi v Oselně (dnes Úsilné); "
                                "děd František Viktora přišel jako čeledín odjinud (Štěpánov ?), babička byla "
                                "z podruhovské rodiny Lišáků. Anna se 1924 provdala za Josefa Peterku ze sousedství."),
    10: ("Boudové z Velice", "Rod babičky Marie Boudové – domkáři ve Velici čp. 39 (fara Nákří, dnes část Dřítně); "
                             "předtím z Knína a Kočína u Temelína."),
    11: ("Ježkovi z Olešníku", "Rod prababičky Anny Ježkové – podruzi, čeledíni a dělníci v Olešníku u Hluboké "
                               "(fara Zahájí); Annin tatínek nesl příjmení po mamince."),
    12: ("Češkové ze Slavkovic", "Rod dědečka Jiřího Češky – domkáři ze Svučic a Slavkovic (fara Pohoří), "
                                 "od 20. století v Sochovicích u Mirovic; mezi nimi i švec."),
    13: ("Krákorovi", "Rod prababičky Anny Krákorové z Dolních Nerestec u Mirovic; domkáři, dělníci a knížecí hlídači."),
    14: ("Češkové ze Svučic", "Rod babičky Marty – domkáři ve Svučicích čp. 33 (fara Pohoří); podle rodiny s Češky "
                              "ze Sochovic nepříbuzní, oba rody ale vycházejí ze Svučic."),
    15: ("Balíkovi", "Rod prababičky Růženy Balíkové – chalupníci ve Svučicích čp. 24 aspoň od poloviny 19. století."),
}

# Příbuzní mimo přímou linii (sourozenci, strýcové…): k = číslo předka, ke kterému patří.
# dict(k=16, n="Josef Novák (1865–1920)", t="Bratr Jana. Kovář v …", r=["klic_zapisu"])
# Volitelně sourozenec="otec" / "matka" (nevlastní – společný jen ten rodič) nebo "ne" (není sourozenec, např.
# manželka); bez pole = vlastní sourozenec. Web podle toho skládá seznam „Děti“ na stránkách rodičů.
SIDE = [
    dict(k=1, n="Tereza Zdeňková, roz. Peterková (* 1981)", t="Sestra Tomáše. Žijící – údaje jen základní.", r=[]),
    dict(k=2, n="Míra Peterka", t="Mladší bratr Tomášova otce Stanislava, vyrůstal v Olešníku. Žijící – údaje jen základní.", r=[]),
    dict(k=3, n="Marta Hájková, roz. Češková", t="Mladší sestra Tomášovy mámy Jany. Žijící – údaje jen základní.", r=[]),
    dict(k=3, n="Irena Severová, roz. Češková", t="Mladší sestra Tomášovy mámy Jany. Žijící – údaje jen základní.", r=[]),
    dict(k=8, n="Marie Peterková, provdaná Poncarová (* 1884)",
         t="Starší sestra Josefa – narozena 2. 2. 1884 v Borku čp. 27 u Českých Budějovic, pokřtěna druhý den "
           "v Hosíně; kmotry jí byli dědeček a babička Kubalovi z Oselna. 9. 6. 1904 se v Libníči vdala za zedníka "
           "Jana Poncara z Hůr. Jan Poncar vlastnil v roce 1921 dům v Úsilném čp. 56. V roce 1921 přestoupila "
           "k církvi československé.",
         r=["usilne_snatek_jan_poncar_marie_peterkova_1904", "usilne_scitani_peterka_1900", "hosin_krest_marie_peterkova_1884"]),
    dict(k=8, n="Anna Peterková, provdaná Novotná (* 1886)",
         t="Starší sestra Josefa – narozena 9. 5. 1886 v Oselně čp. 31; ve čtrnácti letech (1900) už sloužila jako "
           "služka u mlékaře N. Lukeše v Budějovicích. 9. 1. 1909 se v Libníči vdala za Františka Novotného z Kolného, "
           "topiče na dráze v Českých Budějovicích.",
         r=["usilne_snatek_frantisek_novotny_anna_peterkova_1909", "usilne_scitani_peterka_1900"]),
    dict(k=9, n="Jan Viktora (* 1896)",
         t="Starší bratr prababičky Anny – narozen 10. 5. 1896 v Oselně čp. 20, tesař. 1. 7. 1922 se v Českých "
           "Budějovicích (církev československá) oženil s Kateřinou Kantorovou z Borku a v roce 1924 bydlel "
           "v Nemanicích čp. 50; sestře Anně šel za svědka na svatbu.",
         r=["budejovice_snatek_jan_viktora_katerina_kantorova_1922", "budejovice_snatek_josef_peterka_anna_viktorova_1924"]),
    dict(k=21, n="Josef Kadlec (1878–1879)",
         t="Starší bratr Marie – narozen 22. 3. 1878 v Dívčicích čp. 10 u matčiných rodičů, necelý měsíc po svatbě rodičů, "
           "pokřtěn druhý den v Nákří; kmotři Šimon (?) Dvořák (?), zedník z Malého Záblatí, a jeho žena Marie. Zemřel "
           "19. 8. 1879 ve Zbudově čp. 29 ve věku asi půldruhého roku na psotník (křeče malých dětí), čtyři měsíce před "
           "Mariiným narozením.",
         r=["nakri_krest_josef_kadlec_1878", "nakri_umrti_josef_kadlec_1879"]),
    dict(k=21, n="Jakub Kadlec (* 1881)",
         t="Mladší bratr Marie – narozen a pokřtěn 1. 6. 1881 ve Zbudově čp. 29, syn obecního sluhy Jakuba Kadlece "
           "a Marie Souchové. Další osud zatím neznáme.",
         r=["nakri_krest_jakub_kadlec_1881"]),
    dict(k=21, n="Anna Kadlecová (* 1883)",
         t="Mladší sestra Marie – narozena a pokřtěna 26. 3. 1883 ve Zbudově čp. 29. Na okraji zápisu je pozdější "
           "poznámka, snad o jejím úmrtí 19. 6. 1940 (čteno nejistě).",
         r=["nakri_krest_anna_kadlecova_1883"]),
    dict(k=23, n="Josef Kadlec (* 1873)",
         t="Starší bratr Marie – narozen 22. 1. 1873 v Dubu čp. 13, pokřtěn druhý den; syn tesaře Vojtěcha Kadlece "
           "a Terezie Valhodové. Kmotrem byl nádeník Josef Lužina z Dubu. V lednu 1903 si fara vydala jeho křestní "
           "list (snad ke svatbě). Další osud zatím neznáme.",
         r=["dub_krest_josef_kadlec_1873"]),
    dict(k=23, n="Josefa Kadlecová (* 1875)",
         t="Starší sestra Marie – narozena a pokřtěna 17. 8. 1875 v Dubu čp. 13. Další osud zatím neznáme.",
         r=["dub_krest_josefa_kadlecova_1875"]),
    dict(k=46, n="Jan Kadlec (* 1844)",
         t="Mladší bratr Vojtěcha – narozen 11. 5. 1844 ve Zvěrkovicích čp. 17, pokřtěn v Týně nad Vltavou; kmotrem "
           "byl Vojtěch Kadlec, půlsedlák z Bohunic čp. 19. Podle rejstříků narozených fary Týn měl Vojtěch ještě "
           "sourozence Annu (9. 7. 1842), Kateřinu (25. 9. 1846), Františka (23. 8. 1849) a Matěje (31. 1. 1852) – "
           "jejich zápisy jsme zatím nečetli.",
         r=["tyn_krest_jan_kadlec_1844"]),
    dict(k=92, n="Matěj Kadlec (* 1811)",
         t="Nejstarší známý bratr Jakuba – narozen 20. 3. 1811 v Bohunicích čp. 19, necelé tři roky po svatbě rodičů "
           "(7. 6. 1808). Porodní bábou byla Marianna Kadlecová, nejspíš babička. Zemřel 6. 8. 1815 ve čtyřech "
           "letech, necelý týden poté, co se narodil bratr Jakub; o pět let později dostal jeho jméno další bratr.",
         r=["tyn_krest_matej_kadlec_1811", "tyn_umrti_matej_kadlec_1815"]),
    dict(k=92, n="Tomáš Kadlec (* 1813)",
         t="Starší bratr Jakuba – narozen 26. 11. 1813 v Bohunicích čp. 19 (den čten 26, snad 25). V zápisu je jako "
           "babička z otcovy strany „Marianna Bodlák (?) ze Smilovic“. Zemřel 8. 7. 1814, půl roku starý.",
         r=["tyn_krest_tomas_kadlec_1813", "tyn_umrti_tomas_kadlec_1814"]),
    dict(k=92, n="Marianna Kadlecová (* 1818)",
         t="Mladší sestra Jakuba – narozena 5. 3. 1818 v Bohunicích čp. 19. Zemřela 5. 2. 1819, v zápisu o úmrtí "
           "jako „Marie Anna“, 10 měsíců (správně necelých 11). Další sestra narozená 1822 dostala znovu jméno "
           "Marianna.",
         r=["tyn_krest_marianna_kadlecova_1818", "tyn_umrti_marie_anna_kadlecova_1819"]),
    dict(k=92, n="Matěj Kadlec (* 1820)",
         t="Mladší bratr Jakuba – narozen a pokřtěn 20. 1. 1820 v Bohunicích čp. 19, syn chalupníka Vojtěcha Kadlece "
           "a Anny, dcery Matěje Michala z Bohunic.",
         r=["tyn_krest_matej_kadlec_1820"]),
    dict(k=92, n="Marianna Kadlecová (* 1822)",
         t="Mladší sestra Jakuba – narozena 23. 12. 1822 v Bohunicích čp. 19, pokřtěna na Štědrý den. U jejího zápisu "
           "je pozdější poznámka „ad emigrat.“ – nejspíš si kolem roku 1858 vyzvedla doklady k vystěhování (snad do "
           "Ameriky, jako několik dalších Bohuničáků té doby).",
         r=["tyn_krest_marianna_kadlecova_1822"]),
    dict(k=92, n="Anna Kadlecová (* 1825)",
         t="Mladší sestra Jakuba – narozena 5. 6. 1825 v Bohunicích čp. 19, pokřtěna druhý den. Zemřela "
           "26. 1. 1828, dva a půl roku stará.",
         r=["tyn_krest_anna_kadlecova_1825", "tyn_umrti_anna_kadlecova_1828"]),
    dict(k=92, n="Václav Kadlec (* 1827)",
         t="Nejmladší známý bratr Jakuba – narozen 14. 9. 1827 v Bohunicích čp. 19, pokřtěn druhý den; kmotrem byl "
           "Matěj Dvořák, chalupník z Bohunic čp. 35. V letech 1828–1831 se už Vojtěchovi v Bohunicích další děti "
           "nenarodily.",
         r=["tyn_krest_vaclav_kadlec_1827"]),
    dict(k=184, n="Marie Petrůšková (?) z Temelína (?)",
         t="Druhá žena Vojtěcha Kadlece (č. 184) a nevlastní matka Jakuba (č. 92) – Vojtěchova první žena Anna "
           "Michalová zemřela 5. 9. 1829, takže se s Marií oženil mezi lety 1829 a 1838. Ve sňatku Jakuba 1838 je "
           "zapsána jako jeho matka „Marie Petrůšk[ová] (?) z Temelín[ce] (?)“, ve křtu vnuka Jana 1844 „Marie "
           "roz. dcery N. Petrýška ze Temelína“; při křtech vnuků 1839 a 1844 byla s Vojtěchem kmotrou („Marie "
           "manželka“). Všechny Vojtěchovy děti narozené 1811–1827 ale mají matku Annu Michalovou. Sňatek Vojtěcha "
           "s Marií v Týně 1818–1840 není – snad v Temelíně.",
         r=["tyn_snatek_jakub_kadlec_katerina_marsikova_1838", "tyn_krest_vojtech_kadlec_1839", "tyn_krest_jan_kadlec_1844",
            "tyn_umrti_anna_kadlecova_1829"]),
    dict(k=184, n="Anna Kadlecová (* 1784)",
         t="Mladší sestra Vojtěcha – narozena 1. 5. 1784 v Bohunicích čp. 19, pokřtěna druhý den. Otec Jakub Kadlec, "
           "půlsedlák, matka Marianna Bodláková; svědkem byl Jiří Kadlec, snad dědeček. Další osud zatím neznáme.",
         r=["tyn_krest_anna_kadlecova_1784"]),
    dict(k=184, n="Matěj Kadlec (* 1787)",
         t="Mladší bratr Vojtěcha – pokřtěn 18. 1. 1787 v Bohunicích čp. 19, otec Jakub Kadlec („syn Tomáše“ ?), "
           "matka Marianna Bodláková; kmotrem byl Jiří Kadlec, bohunický rychtář (?). Další osud zatím neznáme.",
         r=["tyn_krest_matej_kadlec_1787"]),
    dict(k=368, n="Marie Anna Kadlecová (∞ 1766)",
         t="Sestra Jakuba Kadlece (č. 368) – „Marie Anna, dcera Tomáše Kadlece, rodem z Bohunic“. 23. 11. 1766 se "
           "v Týně nad Vltavou vdala za Tomáše, syna zemřelého Václava Mayera (?) z Koloměřic (?); svědky byli "
           "sousedé z Bohunic. Další osud zatím neznáme.",
         r=["tyn_snatek_marie_anna_kadlecova_1766"]),
    dict(k=368, n="Tomáš Kadlec (∞ 1770)",
         t="Bratr Jakuba Kadlece (č. 368) – „Tomáš, syn Tomáše Kadlece ze vsi Bohunice“. 12. 6. 1770 se v Týně "
           "nad Vltavou oženil s vdovou Marií Magdalenou po … Benešovi z „Flusárny“ (?) u Nového Dvora (?). "
           "Další osud zatím neznáme.",
         r=["tyn_snatek_tomas_kadlec_1770"]),
    dict(k=369, n="Dorota Bodláková (∞ 1780)",
         t="Sestra Marianny Bodlákové (č. 369) – „Dorota, dcera Vojtěcha Bodláka ze Smilovic“. 25. 1. 1780 se v Týně "
           "vdala za Josefa Skopce, syna podruha; svědkem byl švagr Jakub Kadlec a novomanželé bydleli u něj "
           "v Bohunicích čp. 19 (děti 1783 a 1786). Zemřela tamtéž 7. 2. 1819 jako vdova, 68 let.",
         r=["tyn_snatek_josef_skopec_dorota_bodlakova_1780"]),
    dict(k=736, n="Marianna Kadlecová (* 1705)",
         t="Starší sestra Tomáše Kadlece (č. 736) – pokřtěna 8. 12. 1705 v Týně nad Vltavou, otec Pavel Kadlec, "
           "matka Alžběta, z Bohunic. Kmotrou byla Anna Křesťanová. Nejspíš první dítě Pavla a Alžběty. Další osud "
           "zatím neznáme.",
         r=["tyn_krest_marianna_kadlecova_1705"]),
    dict(k=736, n="Johana Kadlecová (* 1710)",
         t="Mladší sestra Tomáše Kadlece (č. 736) – pokřtěna 6. 4. 1710 v Týně nad Vltavou, otec Pavel Kadlec, "
           "matka Alžběta, z Bohunic. Kmotrou byla Ludmila Křesťanová. Další osud zatím neznáme.",
         r=["tyn_krest_johana_kadlecova_1710"]),
    dict(k=736, n="Veronika Kadlecová (* 1713)",
         t="Mladší sestra Tomáše Kadlece (č. 736) – pokřtěna 9. 1. 1713 v Týně nad Vltavou, otec Pavel Kadlec, "
           "matka Alžběta, z Bohunic. Kmotrou byla Anna Křesťanová. Další osud zatím neznáme.",
         r=["tyn_krest_veronika_kadlecova_1713"]),
    dict(k=736, n="Rozina Kadlecová (* 1715)",
         t="Mladší sestra Tomáše Kadlece (č. 736) – pokřtěna 19. 2. 1715 v Týně nad Vltavou, otec Pavel Kadlec "
           "z Bohunic, matka Alžběta. Kmotrou byla Ludmila Křesťanová. Další osud zatím neznáme.",
         r=["tyn_krest_rozina_kadlecova_1715"]),
    dict(k=737, n="Marianna Buchtelová (* 1714)",
         t="Mladší sestra Ludmily Buchtelové (č. 737) – pokřtěna 29. 8. 1714 v Týně nad Vltavou jako Mařena, otec "
           "Matěj Buchtel, matka Anna, z Bohunic. Další osud zatím neznáme.",
         r=["tyn_krest_marianna_buchtelova_1714"]),
    dict(k=737, n="Uršula Buchtelová (* 1709)",
         t="Nejspíš mladší sestra Ludmily Buchtelové (č. 737) – pokřtěna 22. 9. (?) 1709 v Týně nad Vltavou, otec "
           "Matěj Buchtel, matka zapsána jako Alžběta (u Ludmily 1707 i Tomáše Františka 1711 Anna), z Bohunic. "
           "Další osud zatím neznáme.",
         r=["tyn_krest_ursula_buchtelova_1709"]),
    dict(k=737, n="Tomáš František Buchtel (* 1711)",
         t="Mladší bratr Ludmily Buchtelové (č. 737) – pokřtěn 15. 12. 1711 v Týně nad Vltavou, otec Matěj "
           "Buchtel, matka Anna (stejně jako u Ludmily 1707), z Bohunic. Další osud zatím neznáme.",
         r=["tyn_krest_tomas_frantisek_buchtel_1711"]),
    dict(k=738, n="Jan Bodlák (* 1696)",
         t="Nejspíš starší bratr Vojtěcha Bodláka (č. 738) a první dítě rodičů – pokřtěn v dubnu 1696 (nejspíš "
           "22. 4.) v Týně nad Vltavou, otec Matěj Bodlák, matka Dorota, ze Smilovic. Další osud zatím neznáme.",
         r=["tyn_krest_jan_bodlak_1696"]),
    dict(k=738, n="Vít Bodlák (* 1711)",
         t="Nejspíš bratr Vojtěcha Bodláka (č. 738) – pokřtěn 5. 6. 1711 v Týně nad Vltavou, otec Matěj Bodlák, "
           "matka Dorota, ze Smilovic. Další osud zatím neznáme.",
         r=["tyn_krest_vit_bodlak_1711"]),
    dict(k=47, n="Rozálie Valhodová (* 1838)",
         t="Starší sestra Terezie – podle rejstříku narozených fary Dub narozena 2. 5. 1838 v Dubu čp. 30 (zápis "
           "jsme zatím nečetli). V domku otce Jakuba v Dubu čp. 13 se jí narodil nemanželský syn Josef, který "
           "3. 4. 1869 zemřel ve věku 21 dní na křeče.",
         r=["dub_umrti_josef_valhoda_1869"]),
    dict(k=67, n="Kateřina Jirsová (* před 1797)",
         t="Starší sestra Anny (narozená mezi svatbou rodičů 1788 a rokem 1797, její křest jsme zatím nehledali). "
           "13. 4. 1812 se jí v domku rodičů v Malé Chyšce čp. 3 narodila nemanželská dcera Anna; za otce je zapsán "
           "Jan Novák, voják (pluk čten nejistě). Holčička zemřela po pěti dnech, 18. 4. 1812, na psotník; v zápisu "
           "úmrtí písař matku omylem jmenuje Anna.",
         r=["chysky_krest_anna_novakova_1812", "chysky_umrti_anna_jirsova_1812"]),
    dict(k=67, n="Prokop Jirsa (* 1800)",
         t="Mladší bratr Anny – narozen 24. 8. 1800 v Malé Chyšce čp. 30, syn krejčího Jana Jirsy a Kateřiny. Kmotry "
           "byli hajný Matěj Novák a Ludmila Žalanská (?) z Chyšky. V chyšských knihách zemřelých do roku 1838 není – "
           "nejspíš se dožil dospělosti, další osud zatím neznáme.",
         r=["chysky_krest_prokop_jirsa_1800"]),
    dict(k=67, n="Jan Jirsa (1805–1809)",
         t="Mladší bratr Anny – narozen 25. 11. 1805 v Malé Chyšce čp. 30, zemřel 12. 5. 1809 v čp. 3 ve věku tří "
           "a půl roku (příčina čtena nejistě, snad kašel).",
         r=["chysky_krest_jan_jirsa_1805", "chysky_umrti_jan_jirsa_1809"]),
    dict(k=67, n="Matěj Jirsa (* 1808)",
         t="Nejmladší známý bratr Anny – narozen 21. 5. 1808 v Malé Chyšce čp. 3 a druhý den pokřtěn. Kmotry byli "
           "hajný Matěj Novák a Anna Randlová (?) z Branišova (?). V chyšských knihách zemřelých do roku 1838 není.",
         r=["chysky_krest_matej_jirsa_1808"]),
    dict(k=32, n="Jakub Peterka (* 1832)",
         t="Mladší bratr Františka – narozen 10. 8. 1832 v Přestavlkách čp. 20, pokřtěn 11. 8. v Prčici; rodiče "
           "Jan Peterka, chalupník, a Františka Janouchová z Mrákotic. Další osud zatím nehledán.",
         r=["prcice_krest_jakub_peterka_1832"]),
    dict(k=50, n="Jan Nepomuk Hevera (* 1795)",
         t="Nejstarší známý bratr Martina – narozen 14. 5. 1795 v Draheničkách čp. 1, kde rodina bydlela, než se "
           "přestěhovala do čp. 4. Matka Anna je tu „vlastní dcera Bartoloměje Kašpara (?) z Dožic (?)“. Další osud "
           "zatím nehledán.",
         r=["drahenice_krest_jan_hevera_1795"]),
    dict(k=50, n="Josef Hevera (* 1796)",
         t="Starší bratr Martina – narozen 1. 8. 1796 v Draheničkách čp. 4; pokřtil ho lokalista Ferdinand Pezold. "
           "Další osud zatím nehledán.",
         r=["drahenice_krest_josef_hevera_1796"]),
    dict(k=50, n="Matěj Hevera (* 1808)", sourozenec="otec",
         t="Nevlastní bratr Martina z otcova druhého manželství s Magdalenou, dcerou Josefa Hvězdy (?) ze Vševil (?) – "
           "narozen 3. 7. 1808 v Draheničkách čp. 4. Snad je to Matěj Hevera, který se 1844 ženil v Pohoří; "
           "v rejstříku zemřelých fary Drahenice je ale i Matěj Hevera 1822 (nečteno).",
         r=["drahenice_krest_matej_hevera_1808"]),
    dict(k=100, n="Barbora Heverová (* asi 1778)",
         t="Dcera Pavla Hevery z Draheniček – 8. 11. 1795 se v domě čp. 4 vdala za Jana, syna Jana Lom… (?) "
           "z H… (?); nevěstě 17 (?) let. Byla-li Pavel Vojtěchův otec, je Barbora jeho mladší sestra – zatím "
           "jen domněnka.",
         r=["drahenice_snatek_jan_barbora_heverova_1795"]),
    dict(k=33, n="Magdalena Pešková (* asi 1808)", sourozenec="otec",
         t="Nevlastní sestra Barbory – dcera Jana Peška z prvního manželství s Rozárií Hrubalovou (?), narozená asi "
           "1808. 16. 5. 1831 se z otcova statku v Malé Chyšce čp. 12 vdala za Františka Ry…(?) ze Kvašťova; otec dal "
           "souhlas a podepsal se třemi křížky.",
         r=["chysky_snatek_frantisek_ry_magdalena_peskova_1831"]),
    dict(k=66, n="Martin Pešek (* asi 1794)",
         t="Mladší bratr Jana Peška, syn šafáře Václava Peška. Vysloužilý voják; 14. 2. 1831 se ve 37 letech oženil "
           "v bratrově statku v Malé Chyšce čp. 12 s Rozárií Fialovou (?), dcerou zemřelého sedláka. Týž rok je "
           "„Martin Pešek, rychtář malochyšský“ svědkem na svatbě neteře Magdaleny – nejspíš tentýž muž.",
         r=["chysky_snatek_martin_pesek_rozarie_fialova_1831", "chysky_snatek_frantisek_ry_magdalena_peskova_1831"]),
    dict(k=17, n="Josef Kubal (* 1861)",
         t="Dvojče Rosálie Kubalové – narozen spolu s ní 10. 3. 1861 v Oselně čp. 31, pokřtěni byli druhý den.",
         r=["usilne_krest_rosalie_kubalova_1861"]),
    dict(k=17, n="Kateřina Kubalová, provdaná Remtová (* 1848)",
         t="Nejstarší sestra Rosálie – narozena 8. 10. 1848 v Oselně čp. 11. Syna Jana porodila 4. 5. 1871 ještě "
           "svobodná v domku rodičů čp. 32; otcovství před svědky přiznal čeledín Martin Remta a 21. 10. 1872 se vzali.",
         r=["usilne_krest_katerina_kubalova_1848", "usilne_krest_jan_kubal_1871"]),
    dict(k=17, n="Marie Kubalová (* 1850)",
         t="Sestra Rosálie – narozena 8. 9. 1850 v Oselně čp. 11; 27. 4. 1875 se vdala za Jana Johánka (?).",
         r=["usilne_krest_marie_kubalova_1850"]),
    dict(k=17, n="Jan Kubal (* 1853)",
         t="Bratr Rosálie – narozen 11. 8. 1853 v Oselně čp. 11.", r=["usilne_krest_jan_kubal_1853"]),
    dict(k=17, n="Jakub Kubal (* 1856)",
         t="Bratr Rosálie – narozen 18. 6. 1856 „u Eliášů“ v Oselně čp. 11; podle poznámky na okraji se oženil "
           "s Marií Ježkovou (?).", r=["usilne_krest_jakub_kubal_1856"]),
    dict(k=17, n="Matěj Kubal (* 1868)",
         t="Nejmladší bratr Rosálie – narozen 22. 1. 1868 už v domku čp. 32, který rodiče mezitím získali; "
           "14. 5. 1895 se oženil s Annou Vondráškovou (?).", r=["usilne_krest_matej_kubal_1868"]),
    dict(k=34, n="Mariana Kubalová (* 1827)",
         t="Sestra Jakuba Kubala – narozena v červnu (?) 1827 v Oselně čp. 11; u jména je v matrice křížek, "
           "zemřela nejspíš jako malá.", r=["usilne_krest_mariana_kubalova_1827"]),
    dict(k=34, n="Kateřina Kubalová (* 1833)",
         t="Sestra Jakuba Kubala – narozena 28. 1. 1833 v Oselně čp. 11. Zůstala svobodná a v rodném domě čp. 11 se "
           "jí narodily tři děti: Marie (1. 7. 1854, později provdaná za Ondřeje (?) Adámka z Dobřejovic), Martin "
           "(10. 11. 1859) a Kateřina (4. 4. 1865, zemřela týž rok).",
         r=["usilne_krest_katerina_kubalova_1833", "usilne_krest_marie_kubalova_1854", "usilne_krest_martin_kubal_1859",
            "usilne_krest_katerina_kubalova_1865"]),
    dict(k=68, n="Terezie Novotná, roz. Eliášová (asi 1772–1849)",
         t="Nejspíš starší sestra Vojtěcha Kubala – dcera Josefa Eliáše a Kateřiny Novákové. 18. 9. 1803 se ve 23 "
           "letech vdala za Josefa Novotného, knížecího šafáře z Oselna čp. 11 (ten zápis jmenuje jejího otce Jan "
           "Kubal); zemřela jako vdova v Oselně čp. 11 dne 10. 3. 1849, podle zápisu 77letá. Chalupu čp. 11 "
           "držel v roce 1840 její syn Jan Novotný – Vojtěch tak dožil jako podruh u synovce.",
         r=["usilne_umrti_vojtech_kubal_1849", "usilne_krest_anna_novotna_1840",
            "usilne_snatek_josef_novotny_terezie_kubalova_1803"]),
    dict(k=35, n="Jan Trost, kovář",
         t="Bratr Marie Trostové – po otci převzal obecní kovárnu v Oselně čp. 15 (kovář 1849–1854). Při křtu syna "
           "Jana 1854 je výslovně zapsán jako syn kováře Jakuba Trosta a Rozy Kukačkové; jeho žena Kateřina byla "
           "selská dcera z Hrdějic.", r=["usilne_krest_jan_trost_1854"]),
    dict(k=35, n="Matěj Trost (* 1828)",
         t="Bratr Marie Trostové – narozen 3. 3. 1828 v Oselně čp. 15; 1. 2. 1859 se oženil s Rozálií Nídlovou "
           "z čp. 13 a v roce 1867 byl domkářem a kovářským mistrem v Oselně čp. 31.",
         r=["usilne_krest_matej_trost_1828"]),
    dict(k=35, n="Václav Trost (* 1831)",
         t="Bratr Marie Trostové – narozen v létě 1831 v Oselně čp. 15; u jména je křížek, zemřel jako dítě.",
         r=["usilne_krest_vaclav_trost_1831"]),
    dict(k=35, n="Kateřina Trostová (1836–1839)",
         t="Nejmladší sestra Marie Trostové – narodila se v roce 1836 už po smrti otce Jakuba (zemřel 10. 12. 1835) "
           "a zemřela 24. 4. 1839 ve věku dvou a půl roku.", r=["usilne_umrti_katerina_trostova_1839"]),
    dict(k=70, n="Alžběta Trostová",
         t="Sestra Jakuba Trosta – dcera kováře Matěje Trosta a Kateřiny Schmidtmayerové z Českých Budějovic. "
           "4. 9. 1818 se jí v kovárně čp. 15 narodila dcera Rozálie; otec, podruh Vít Zahuda (?), byl připsán "
           "dodatečně a dítě se stalo manželským pozdějším sňatkem rodičů. Kmotry byli budějovičtí měšťané.",
         r=["usilne_krest_rozalie_trostova_1818"]),
    dict(k=70, n="Kateřina Trostová, provdaná Kindlmannová (asi 1789)",
         t="Sestra Jakuba Trosta – dcera kováře Matěje Trosta (podle zápisu tehdy „v Chlumu (?) čp. 10“). Zůstala "
           "dlouho svobodná v rodné kovárně v Oselně čp. 15; 27. 8. 1833 se ve 44 letech vdala za vdovce Františka "
           "Kindlmanna z Hosína čp. 22.",
         r=["usilne_snatek_frantisek_kindlmann_katerina_trostova_1833"]),
    dict(k=142, sourozenec="ne", n="Marie Anna Krejčová (asi 1773–1859), druhá žena Vavřince Kukačky",
         t="Rosinina macecha – dcera † Kašpara Krejčího, chalupníka z Oselna, a Doroty (?) z Oselna čp. 1; bydlela "
           "v čp. 3. 15. 5. 1804 se ve 28 letech vdala za vdovce Vavřince Kukačku z Hrdějovic a měla s ním aspoň tři "
           "dcery (1805, 1806, 1811). Křest Rosininy dcery Marie 1825 ji omylem jmenuje jako Rosininu matku "
           "(„Marie Anna rozená Kreyčowá z Oselna čp. 3“). Manžela přežila o 37 let: zemřela jako výminkářka "
           "na statku čp. 13 17. 7. 1859, zapsána 86 let, po „polámání následkem pádu z vozu“ (Hosín Z kn. 21, sn. 90).",
         r=["usilne_snatek_vavrinec_kukacka_marie_anna_krejcova_1804", "usilne_krest_marie_trostova_1825",
            "hosin_krest_marie_anna_kukackova_1805", "hosin_krest_frantiska_romana_kukackova_1806",
            "hosin_krest_anna_kukackova_1811", "hosin_umrti_marie_kukackova_1859"]),
    dict(k=143, n="Jan Lenz (asi 1762)",
         t="Bratr Mariany Lenzové – syn kováře Josefa Lenze z Oselna čp. 8. Roku 1786 se ve 24 letech v Libníči oženil "
           "s dvacetiletou Mariannou Kukačkovou, dcerou Tomáše Kukačky z Hrdějovic (O kn. 14, sn. 2). Lenzové "
           "a Kukačkové se tak téhož roku spojili dvakrát.", r=[]),
    dict(k=71, n="Martin Kukačka (1787–1876)",
         t="Nejstarší bratr Rosiny – pokřtěn 16. 10. 1787 v Hrdějovicích čp. 13. Asi v roce 1812 se oženil s Annou "
           "Šimkovou, dcerou Vavřince Šimka, sedláka z Oselna (Úsilného) čp. 3 (v křtech dětí čteno čp. 2), a nejpozději "
           "v roce 1815 po otci převzal statek čp. 13 jako sedlák. Farář ho 1818 zapsal jako „Martin Kukačka vel Čapek“, "
           "1876 s přídomkem „Fencl (?)“. Děti: Marianna (* 1813), Marianna (* 4. 9. 1815), Matěj (* 1818), Kateřina "
           "(* 1820) a Jakub. Zemřely mu nejméně tři z nich: Marianna 23. 8. 1815 (2 roky), druhá Marianna 2. 2. 1819 "
           "(3½ roku) a Jakub 14. 11. 1822 (nemluvně) – Hosín Z kn. 20, sn. 77, 80 a 83. Žena Anna zemřela náhle "
           "26. 8. 1852 v 58 letech, po 40 letech manželství. Martin zemřel na výměnku na statku čp. 13 18. 3. 1876 "
           "ve věku 88½ roku „sešlostí věkem“, tedy stářím.",
         r=["hosin_krest_martin_kukacka_1787", "hosin_umrti_mariana_kukackova_1815", "hosin_krest_marianna_kukackova_1813",
            "hosin_krest_marianna_kukackova_1815", "hosin_krest_matej_kukacka_1818", "hosin_krest_katerina_kukackova_1820",
            "hosin_umrti_anna_kukackova_1852", "hosin_umrti_martin_kukacka_1876"]),
    dict(k=71, n="Jakub Kukačka (1789–1810)",
         t="Bratr Rosiny – pokřtěn 29. 3. 1789 v Hrdějovicích čp. 13. Sloužil jako voják (mušketýr); zemřel doma "
           "na dovolené 16. 12. 1810, zapsán jako dvacetiletý.",
         r=["hosin_krest_jakub_kukacka_1789", "hosin_umrti_jakub_kukacka_1810"]),
    dict(k=71, n="Matěj Kukačka (* 1791)",
         t="Bratr Rosiny – pokřtěn 10. 1. 1791 v Hrdějovicích čp. 13.", r=["hosin_krest_matej_kukacka_1791"]),
    dict(k=71, n="Mariana Kukačková (* 1792)",
         t="Sestra Rosiny – pokřtěna 5. 2. 1792 v Hrdějovicích čp. 13. O rok později dostala stejné jméno další "
           "sestra, Mariana možná zemřela malá (nehledali jsme).", r=["hosin_krest_mariana_kukackova_1792"]),
    dict(k=71, n="Maria Anna Kukačková (* 1793)",
         t="Sestra Rosiny – pokřtěna 15. 2. 1793 v Hrdějovicích čp. 13 (zápis dopsán jinou rukou).",
         r=["hosin_krest_maria_anna_kukackova_1793"]),
    dict(k=71, n="Vojtěch Kukačka (* 1794)",
         t="Bratr Rosiny – pokřtěn 8. 4. 1794; otec tehdy zapsán jako „Paupr“ v Hrdějovicích čp. 10, matka „rozená "
           "Lenzová“.", r=["hosin_krest_vojtech_kukacka_1794"]),
    dict(k=71, n="Anna Kukačková (* 1796)",
         t="Sestra Rosiny – pokřtěna 6. 6. 1796 v Hrdějovicích čp. 13.", r=["hosin_krest_anna_kukackova_1796"]),
    dict(k=71, n="Kateřina Kukačková (* 1797)",
         t="Sestra Rosiny – pokřtěna 10. 6. 1797 v Hrdějovicích čp. 13.", r=["hosin_krest_katerina_kukackova_1797"]),
    dict(k=71, n="Františka Kukačková (1804)",
         t="Nejmladší sestra Rosiny – pokřtěna 15. 4. 1804 v Hrdějovicích čp. 13; matka zemřela o pět dní později "
           "a Františka 10. 5. 1804, tři týdny stará.",
         r=["hosin_krest_frantiska_kukackova_1804", "hosin_umrti_frantiska_kukackova_1804"]),
    dict(k=71, n="Tomáš Kukačka (1802–1803)",
         t="Bratr Rosiny – pokřtěn 12. 11. 1802 v Hrdějovicích čp. 13, zemřel 20. 4. 1803 půl roku starý.",
         r=["hosin_krest_tomas_kukacka_1802", "hosin_umrti_tomas_kukacka_1803"]),
    dict(k=71, sourozenec="otec", n="Marie Anna Kukačková (* 1805)",
         t="Nevlastní sestra Rosiny – první dítě otce Vavřince s druhou ženou Marií Annou Krejčovou, pokřtěna "
           "4. 7. 1805 v Hrdějovicích čp. 13.", r=["hosin_krest_marie_anna_kukackova_1805"]),
    dict(k=71, sourozenec="otec", n="Františka Romana Kukačková (* 1806)",
         t="Nevlastní sestra Rosiny – dcera Vavřince a Marie Anny Krejčové, pokřtěna 22. 11. 1806 v Hrdějovicích čp. 13.",
         r=["hosin_krest_frantiska_romana_kukackova_1806"]),
    dict(k=71, sourozenec="otec", n="Anna Kukačková (* 1811)",
         t="Nevlastní sestra Rosiny – dcera Vavřince a Marie Anny Krejčové, pokřtěna 27. 6. 1811 v Hrdějovicích čp. 13. "
           "Její křest jako první jmenuje Vavřincova otce: Jan Čapek (?).", r=["hosin_krest_anna_kukackova_1811"]),
    dict(k=78, n="Jan Křtitel Lišák (1802)",
         t="Starší bratr Tomáše Lišáka – narozen 21. 6. 1802 v Hrdějovicích čp. 9, zemřel tamtéž 2. 9. 1802, čtvrt roku "
           "starý, na psotník (křeče kojenců). Nejstarší známé dítě Šimona Lišáka a Marianny Pistrové.",
         r=["hosin_krest_jan_lisak_1802", "hosin_umrti_jan_lisak_1802"]),
    dict(k=78, n="Josef Lišák (* 1807)",
         t="Bratr Tomáše Lišáka – narozen 13. 3. 1807 v Hrdějovicích čp. 13, kde rodiče bydleli jako podruzi "
           "na Kukačkově statku.", r=["hosin_krest_josef_lisak_1807"]),
    dict(k=78, n="Marianna Lišáková (* 1809)",
         t="Sestra Tomáše Lišáka – narozena 5. 9. 1809 v Hrdějovicích čp. 13.", r=["hosin_krest_marianna_lisakova_1809"]),
    dict(k=78, n="Václav Lišák (* 1812)",
         t="Bratr Tomáše Lišáka – narozen 19. 9. 1812 v Hrdějovicích čp. 17; jeho křest jmenuje prarodiče Lišáky "
           "z Krumlovského panství a Pistrovy.", r=["hosin_krest_vaclav_lisak_1812"]),
    dict(k=78, n="Kateřina Lišáková (* 1815)",
         t="Sestra Tomáše Lišáka – narozena 27./28. 9. 1815 v Hrdějovicích čp. 31.", r=["hosin_krest_katerina_lisakova_1815"]),
    dict(k=78, n="Anna Lišáková (* 1818)",
         t="Sestra Tomáše Lišáka – narozena v listopadu 1818 v Hrdějovicích čp. 31. Zůstala v Hrdějovicích; její "
           "nemanželský syn Martin zemřel 25. 3. 1851 v čp. 9, rok a pět měsíců starý.",
         r=["hosin_krest_anna_lisakova_1818", "hosin_umrti_martin_lisak_1851"]),
    dict(k=79, n="Jan Křtitel Šanda (* 1814)",
         t="Starší bratr Terezie Šandové – narozen a pokřtěn 5. 6. 1814 na statku Hůry čp. 20 („u Lokabauerů“), "
           "dva týdny před smrtí dědečka Martina. 21. 11. 1838 si vyzvedl křestní list k sňatku; s kým a kde se "
           "oženil, zatím nevíme.", r=["hury_krest_jan_krtitel_sanda_1814"]),
    dict(k=79, n="Anna Šandová (* 1818)",
         t="Mladší sestra Terezie – narozena 25. 7. 1818 na statku Hůry čp. 20, kmotry jí byli sedlák Matěj Fauzar "
           "(Pauzar) s manželkou Františkou. Podle přípisku se 24. (?) 10. 1853 vdala za Mat. K… (?) z Hůr čp. 36.",
         r=["hury_krest_anna_sandova_1818"]),
    dict(k=79, n="Marie Šandová (* 1821)",
         t="Nejmladší sestra Terezie – narodila se 10. 1. 1821 v Hůrách čp. 20, pět měsíců po smrti otce Jakuba, "
           "kterého zabil blesk.", r=["hury_krest_marie_sandova_1821"]),
    dict(k=156, n="Marianna Lišáková (sestra Šimona ?)",
         t="Dcera Martina Lišáka, podruha z Hrdějic – nejspíš sestra Šimona Lišáka, tedy teta Tomáše. 21. 2. 1800 se jí "
           "v Hrdějovicích čp. 9 narodil nemanželský syn Matěj.",
         r=["hosin_krest_matej_lisak_1800"]),
    dict(k=156, n="Kateřina Lišáková (asi 1816–1819), nevlastní sestra Šimona",
         t="Dcera Martina Lišáka z jeho druhého manželství (s Mariannou Zoubkovou, 1807). Zemřela 20. 1. 1819 "
           "v Hrdějovicích, dvouletá, na otok po spále; farář ji zapsal jako „dceru po † Martinovi Lišákovi, bývalém "
           "podruhu ze vsi K…ic (?)“ – otec už tedy nežil.",
         r=["hosin_umrti_katerina_lisakova_1819"]),
    dict(k=39, n="Anna Lišáková (* 1840)",
         t="Starší sestra Marie Lišákové – narozena 18. 2. (?) 1840. Dne 9. 11. 1858, v osmnácti "
           "letech, se vdala za Matěje Nimburského, podruha z Oselna čp. 2; otec Tomáš k sňatku nezletilé dcery svolil "
           "třemi křížky. Manželé pak bydleli jako podruzi v Oselně čp. 5 a v roce 1869 šli za kmotry Anně, dceři "
           "sestry Marie.",
         r=["usilne_snatek_matej_nimbursky_anna_lisakova_1858", "usilne_krest_anna_lisakova_1869"]),
    dict(k=39, n="Jakub Lišák (1848–1884)",
         t="Mladší bratr Marie Lišákové – narozen 17. 7. 1848 v Oselně čp. 5. V únoru 1875 (?) se oženil s Veronikou "
           "Hrubou z Oselna čp. 12; v roce 1877 se jim narodilo mrtvé dítě. Byl nájemníkem v Oselně čp. 5 a zemřel "
           "11. 9. 1884 ve 37 letech na tyfus („horká nemoc“).",
         r=["usilne_krest_jakub_lisak_1848", "usilne_umrti_jakub_lisak_1884"]),
    dict(k=39, n="Tomáš Lišák (1838)",
         t="Starší bratr Marie Lišákové – zemřel 5. 12. 1838, když mu bylo devět dní.",
         r=["usilne_umrti_tomas_lisak_1838"]),
    dict(k=12, sourozenec="otec", n="Václav Češka (1857–1858)",
         t="Nevlastní bratr pradědečka Josefa – syn Václava Češky a jeho první manželky Barbory Tuháčkové; narozen "
           "22. 9. 1857 ve Slavkovicích čp. 12, zemřel 30. 7. 1858.", r=["pohori_krest_vaclav_ceska_1857"]),
    dict(k=12, sourozenec="otec", n="Marie Češková (* 1859)",
         t="Nevlastní sestra pradědečka Josefa – dcera Václava Češky a Barbory Tuháčkové, narozená 4. 7. 1859 ve "
           "Slavkovicích čp. 12. Zápis jmenuje i babičku Barboru, rozenou Hladkou (?) z Hošovic čp. 18; za kmotry šli "
           "sousedé z Hošovic. Další osud zatím neznáme.", r=["pohori_krest_maria_ceskova_1859"]),
    dict(k=12, sourozenec="otec", n="František Češka (1867–1869)",
         t="Nevlastní bratr pradědečka Josefa – syn Václava Češky a Barbory Tuháčkové ze Slavkovic čp. 12, narozen "
           "14. 10. 1867; zemřel 2. 5. 1869, necelé dva roky starý (kniha zemřelých Pohoří, sn. 22).",
         r=["pohori_krest_frantisek_ceska_1867"]),
    dict(k=12, sourozenec="otec", n="Václav Češka (* 1862)",
         t="Nevlastní bratr pradědečka Josefa z otcova prvního manželství – narozen 2. 8. 1862 ve Slavkovicích čp. 12 "
           "(dostal jméno po bratrovi, který zemřel 1858). Jako služebný v Kožlí čp. 1 se 20. 11. 1888 v Pohoří "
           "oženil s Marií Klímovou z Mištic čp. 12. Podle přípisku u křtu zemřel 25. 1. 1943 (?).",
         r=["pohori_snatek_vaclav_ceska_marie_klimova_1888", "pohori_krest_vaclav_ceska_1862"]),
    dict(k=48, n="Vojtěch Češka",
         t="Bratr Josefa Češky (č. 48) – domkář ve Svučicích čp. 38, syn † Martina Češky, domkáře ze Svučic, "
           "a † Anny ze Svučic. S ženou Barborou ze Svučic měl syna Jana, narozeného 18. 11. (?) 1834 (Pohoří N kn. 7, "
           "fol. 14, deník ř. 92). Tento Jan není Jan Češka (č. 56) – ten se narodil 1838 Josefovi. Starší děti "
           "ze Svučic čp. 38 (Pohoří N kn. 6, deník ř. 93): Kateřina * 12. 10. (?) 1824 (fol. 85, snímek 89; "
           "rejstřík píše 1826), František Xaver * 1827 (fol. 98, snímek 102; matka tu snad „Eva“, dcera † Jakuba "
           "…mana, domkáře ze Svučic, a Barbory roz. Řížkové (?) z Malkova) a Martin * podzim 1830 (fol. 120, "
           "snímek 124). Zemřel 19. 1. 1856 jako „bývalý domkář ze Svučic č. 38“, 56 let, na dušnost (Pohoří Z kn. 13, "
           "pag. 154, snímek 79 vpravo) – čtyři měsíce před bratrem Josefem.", r=[]),
    dict(k=20, n="Vojtěch Bouda (1876)",
         t="Starší bratr Josefa Boudy – narozen 15. 4. 1876 v Kníně čp. 23, pokřtěn 16. 4. (v rejstříku fary "
           "Křtěnov chybně 10. 4.); kmotry byli Vojtěch Řezanka, rolník z Kočína, a jeho žena Kateřina. Zemřel "
           "12. 6. 1876, necelé dva měsíce starý.", r=["krtenov_krest_vojtech_bouda_1876"]),
    dict(k=40, n="Kateřina Boudová (* 1831)",
         t="Starší sestra Tomáše Boudy – narozena a pokřtěna 10. 10. 1831 v Kníně čp. 24 jako dcera Václava Boudy "
           "a Rozálie rozené Žemličkové; nejstarší známé dítě rodičů. Kmotři stejní jako u Tomáše 1838.",
         r=["krtenov_krest_katerina_boudova_1831"]),
    dict(k=40, n="Antonín Bouda (* 1834)",
         t="Starší bratr Tomáše Boudy – narozen 11. 8. 1834 v Kníně čp. 24, pokřtěn druhý den; otec Václav Bouda, "
           "podruh, matka Rozálie rozená Žemličková. Kmotři Matěj Zimmer (?) a Johanna Stojtová (?) z Libějovic (?).",
         r=["krtenov_krest_antonin_bouda_1834"]),
    dict(k=81, n="Barbora Žemličková (* 1800)",
         t="Starší sestra Rozálie Žemličkové – narozena a pokřtěna 14. 6. 1800 v Netěchovicích čp. 20, dcera "
           "Františka Žemličky, chalupníka, a Kateřiny, dcery † Václava Hajného z Nuzic.",
         r=["tyn_krest_barbora_zemlickova_1800"]),
    dict(k=162, n="Kateřina Vrchotická (?)",
         t="Nejspíš první manželka Františka Žemličky – dcera † Tomáše Vrchotického (?), sedláka z Doubravy; oddáni "
           "29. 1. 1774 ve faře Chrášťany. 25. 4. 1793 se Františkovi a Kateřině „Vrbštické“ (?) ve Velké Doubravě "
           "narodila dcera Alžběta. Zemřela nejspíš 1793–1795 (úmrtí nehledáno). Rozáliina matka to není – tou byla "
           "Františkova druhá žena Kateřina Hajná.",
         r=["chrastany_snatek_frantisek_zemlicka_katerina_vrchoticka_1774"]),
    dict(k=162, n="Bartoloměj Žemlička",
         t="Nejspíš bratr Františka Žemličky – také syn † Václava Žemličky z Doubravy. 22. 10. 1782 se ve faře "
           "Chrášťany oženil s Veronikou, dcerou † Jana Pro…hatky (?) z Milkovic (?), oba poddaní panství Koloděje "
           "(O kn. 12, DigiArchiv 4136 sn. 24, pag. 45). Děti se mu narodily ve Velké Doubravě (1788–1794).",
         r=[]),
    dict(k=41, n="Vojtěch Marhoun (* 1852)",
         t="Mladší bratr Kateřiny Marhounové – narozen 20. 4. 1852 v Kočíně čp. 20, kmotrem byl Matěj Marhoun, "
           "domkář (?) z Kočína (N Bílá Hůrka kn. 5, sn. 197).",
         r=["bila_hurka_krest_vojtech_marhoun_1852"]),
    dict(k=82, n="Josef Marhoun",
         t="Bratr Jana Marhouna – při křtu dcery M. Anny 15. 2. 1852 v Kočíně čp. 25 zapsán jako syn † Matouše "
           "Marhouna a Kateřiny Hrádkové (?), nádeník (?); manželka M. Anna, dcera Ignáce (?) Kujaly (?), podruha "
           "z Malešic. Později obecní sluha ve Velici (fara Nákří): 6. 4. 1863 mu v Dívčicích čp. 16 zemřel syn Josef "
           "(podle rejstříku) a 2. 3. 1899 zemřela ve Velici čp. 10 jeho žena „Maria, rozená Cypal (?) z Malešic č. 6, "
           "manželka Josefa Marhouna, obecního sluhy na výminku ve Velici č. 10“ (Z Nákří kn. 9, sn. 126) – rodné "
           "příjmení zřejmě totéž jako „Kujala (?)“ z roku 1852, čtení obou nejisté. Josef tehdy ještě žil.",
         r=["bila_hurka_krest_marie_anna_marhounova_1852"]),
    dict(k=42, n="František Kadlec (1842–1847)",
         t="Mladší bratr Jakuba Kadlece – narozen 20. 11. 1842 v Malešicích čp. 17, kde otec Matouš sloužil jako obecní "
           "sluha; kmotři Jiří … (?), sedlák z Malešic, a Eva … (?) (N Bílá Hůrka kn. 4, sn. 282). Zemřel 3. 5. 1847 ve "
           "čtyřech letech a byl pohřben na Bílé Hůrce (Z kn. 9, sn. 230); otec je tam zapsán jako „Matouš Kalin (?)“, obecní sluha.",
         r=["bila_hurka_krest_frantisek_kadlec_1842", "bila_hurka_umrti_frantisek_kadlec_1847"]),
    dict(k=42, n="Marie Anna Kalinová (Kadlecová) (1831)",
         t="Starší sestra Jakuba Kadlece, nejstarší známé dítě Matouše a Marie Anny – narozena 5. 5. 1831 v Malešicích "
           "čp. 17 a pokřtěna druhý den; zapsána jako „M. Anna Kalinowá“ (N Bílá Hůrka kn. 4, sn. 274). Kmotři Jiří … (?), "
           "sedlák z Malešic, a Eva … (?).",
         r=["bila_hurka_krest_marie_anna_kalinova_1831"]),
    dict(k=42, n="Matěj Kadlec (1836–1914)",
         t="Starší bratr Jakuba Kadlece – narozen a pokřtěn 10. 2. 1836 v Malešicích čp. 17 (N Bílá Hůrka kn. 4, sn. 279); "
           "u jména je pozdější poznámka „† 1914. 29/11.“, zemřel tedy nejspíš 29. 11. 1914 (místo neuvedeno).",
         r=["bila_hurka_krest_matej_kadlec_1836"]),
    dict(k=42, n="Bartoloměj Kadlec (1826)",
         t="Nejstarší známý sourozenec Jakuba Kadlece – zemřel 30. 5. 1826 v Malešicích čp. 16, asi měsíc starý, zapsán jako "
           "„Bartolomaj, Syn Matauše Kalün (?), Pastýře“ (Z Bílá Hůrka kn. 9, sn. 225). Křest v Malešicích 1826 není.",
         r=["bila_hurka_umrti_bartolomej_kadlec_1826"]),
    dict(k=42, n="Jiří Kadlec (1827)",
         t="Starší bratr Jakuba Kadlece – narozen a pokřtěn 26. 7. 1827 v Malešicích čp. 17, otec Matouš už obecní sluha; "
           "kmotr Jiří … (?), sedlák z Malešic, porodní bába Anna Ouhledová (snad babička) (N Bílá Hůrka kn. 4, sn. 271).",
         r=["bila_hurka_krest_jiri_kadlec_1827"]),
    dict(k=40, n="Jakub Bouda (1837)",
         t="Starší bratr Tomáše Boudy – podle rejstříku fary Křtěnov narozen 17. 7. 1837 v Kníně čp. 24, otec "
           "Václav Bouda (křest zatím nečten). Zemřel už 2. 8. 1837 na psotník (křeče kojenců), asi dva týdny starý.",
         r=["krtenov_umrti_jakub_bouda_1837"]),
    dict(k=10, n="Josef Bouda (* 1908)",
         t="Mladší bratr pradědečka Tomáše – narozen 17. 1. 1908 ve Velici čp. 39, otec Josef (zatím jen podle "
           "rejstříku fary Nákří; zápis je v knize narozených na MÚ Dříteň).", r=[]),
    dict(k=10, n="František Bouda (* 1910)",
         t="Mladší bratr pradědečka Tomáše – narozen v říjnu 1910 ve Velici čp. 39, otec Josef (podle rejstříku).", r=[]),
    dict(k=10, n="Jan Bouda (* 1912)",
         t="Mladší bratr pradědečka Tomáše – narozen 29. 6. 1912 ve Velici čp. 39, otec Josef; v rejstříku má "
           "křížek, zemřel tedy nejspíš malý.", r=[]),
    dict(k=11, n="František Ježek († 1910)",
         t="Bratr prababičky Anny – syn Františka Ježka, dělníka v Olešníku čp. 17, a Marie roz. Kadlecové z Dubu "
           "čp. 47; zemřel v roce 1910 v Olešníku (kniha zemřelých Zahájí kn. 13, sn. 181; věk zatím nečten).", r=[]),
    dict(k=22, n="Anna Ježková, provdaná Ježková (* 1873)",
         t="Starší sestra Františka Ježka – narozena 21. 6. 1873 v Olešníku čp. 4, také nemanželská dcera Terezie "
           "Ježkové. 15. 11. 1897 se v Zahájí vdala za Antonína Ježka (podle rejstříku oddaných), syna zedníka ze "
           "Sudoměřic v okrese Týn nad Vltavou; Antonín byl čeledínem v Olešníku. Jejich dcera, sestřenice "
           "prababičky Anny, se jmenovala také Anna (* 18. 6. 1900 Olešník čp. 19, kniha narozených Zahájí kn. 6, "
           "sn. 184); syn František (* asi 1. 2. 1905) zemřel 19. 3. 1906 v Olešníku čp. 15 na psotník.",
         r=["zahaji_krest_anna_jezkova_1873", "zahaji_umrti_frantisek_jezek_1906"]),
    dict(k=22, n="Václav Ježek (1875)",
         t="Starší bratr Františka Ježka – narozen 4. 10. 1875 v Olešníku čp. 4, zemřel 19. 12. 1875 ve věku necelých "
           "tří měsíců na psotník (křeče).",
         r=["zahaji_krest_vaclav_jezek_1875", "zahaji_umrti_vaclav_jezek_1875"]),
    dict(k=45, n="Anna Ježková (dcera Johanny)",
         t="Sestra Terezie – také dcera svobodné podruhyně Johanny Ježkové. 8. 2. 1874 se jí v Olešníku čp. 32 narodil "
           "syn Matěj, který zemřel 11. 2. 1874, tři dny po narození.",
         r=["zahaji_krest_matej_jezek_1874"]),
    dict(k=24, n="Marie Češková (* 1826)",
         t="Sestra prapradědečka Václava – narozená na jaře 1826 (7. dne, nejspíš v dubnu) ve Svučicích čp. 40, "
           "dcera Josefa Češky a Anny Sedláčkové. Její křest prozradil, že maminka Anna byla „dcera z levého lože“ "
           "Doroty Sedláčkové z Hošovic. Další osud nezjištěn.",
         r=["pohori_krest_marie_ceskova_1826"]),
    dict(k=24, n="Anna Češková (* 1831)",
         t="Sestra prapradědečka Václava – narozená na jaře 1831 (17. dne, nejspíš v dubnu) ve Svučicích čp. 40. "
           "Podle pozdějšího přípisku u křtu zemřela 17. 10. (?) 1918, tedy v 87 letech. Kde žila a zda se vdala, "
           "zatím nevíme.",
         r=["pohori_krest_anna_ceskova_1831"]),
    dict(k=24, n="Tomáš Češka",
         t="Bratr prapradědečka Václava – syn Josefa Češky ze Svučic čp. 40 a Anny Sedláčkové. 14. 2. 1871 se oženil "
           "s Annou Brožákovou z Vejšic čp. 33 a usadil se tam. Nejspíš on šel v roce 1912 za svědka na svatbu "
           "synovce Josefa Češky („Tomáš Češka, domkář z Vejšic čp. 33“).",
         r=["pohori_snatek_tomas_ceska_anna_brozakova_1871"]),
    dict(k=24, n="Josef Češka (* 1821)",
         t="Bratr prapradědečka Václava – syn Josefa Češky, domkáře ze Svučic čp. 40, a † Anny Sedláčkové z Hošovic. "
           "Narodil se 1. 4. 1821 v Hošovicích čp. 29 ještě před svatbou rodičů: otec, tehdy voják, se k němu "
           "před svědky přihlásil a sňatkem rodičů 11. 10. 1825 se Josef stal manželským synem. Sloužil u vojska (snad u vozatajstva) a k sňatku potřeboval svolení velitelství ve Vídni. 31. 1. 1854 si "
           "ve 32 letech vzal Kateřinu Balíkovou (31) ze Svučic čp. 24, sestru praprapradědečka Tomáše Balíka (č. 60). "
           "Rok před svatbou, 2. 7. 1853, se Kateřině narodil syn Jan; Josef se k němu jako otec před svědky "
           "přihlásil a svatbou se Jan stal manželským synem s příjmením Češka (podle přípisku † 23. 1. 1928). "
           "V letech 1879–1888 se objevuje jako domkář ve Svučicích čp. 40 se ženou Kateřinou Balíkovou; tužková "
           "poznámka u sňatku zmiňuje řízení o prohlášení za mrtvého z roku 1889.",
         r=["pohori_snatek_josef_ceska_katerina_balikova_1854", "pohori_krest_jan_ceska_1853", "cernivsko_krest_josef_ceska_1821"]),
    dict(k=49, n="Jan Kilián (* 1796 ?)",
         t="Nejspíš starší bratr prapraprababičky Anny Sedláčkové – „vlastní syn Doroty Sedláčkové, domkářky "
           "z Hošovic“, otec v zápisu neuveden. 26. 10. 1824 se ve 25 letech oženil v Černívsku s Kateřinou "
           "z Chobotu čp. 2; svolení dávala matka. Bydlel v Hošovicích čp. 29 – ve stejném domku, ze kterého se "
           "o rok později vdávala Anna. Příjmení v zápisu výslovně není, další osud nezjištěn. Jeho křest je "
           "nejspíš 9. 12. 1796 v Černívsku: Jan Kilián, nemanželský syn Doroty Sedláčkové, otec zapsán Josef … "
           "z Černívska (příjmení nečteme), kmotři tíž jako u Anny 1801. Podle věku 25 let ve sňatku by se ale "
           "narodil až asi 1799 – ztotožnění je pravděpodobné, ne jisté.",
         r=["cernivsko_snatek_jan_sedlacek_1824", "cernivsko_krest_jan_kilian_1796"]),
    dict(k=99, n="Kateřina Sedláčková (* 1755)",
         t="Nejstarší známá sestra praprapraprababičky Doroty Sedláčkové – narodila se 26. 5. 1755 v Černívsku "
           "mlynáři Václavu Sedláčkovi a Dorotě, o 16 let dřív než Dorota. Další osud nezjištěn.",
         r=["pohori_krest_katerina_sedlackova_1755"]),
    dict(k=99, n="Alžběta Sedláčková (* 1763)",
         t="Starší sestra praprapraprababičky Doroty Sedláčkové – narodila se 19. 11. 1763 v Černívsku mlynáři Václavu "
           "Sedláčkovi a Dorotě. Další osud nezjištěn.",
         r=["pohori_krest_alzbeta_sedlackova_1763"]),
    dict(k=99, n="Martin Sedláček (* 1766)",
         t="Starší bratr praprapraprababičky Doroty Sedláčkové – narodil se 2. 11. 1766 v Černívsku mlynáři Václavu "
           "Sedláčkovi a Dorotě. Nejspíš je to pozdější Martin Sedláček z Černívska (syn Jan 1793 s Dorotou "
           "Kůnovou (?), dcera Anna 1807 s Josefou). Možná také šrotýř (?) Martin Sedláček z Černívska čp. 4, "
           "který tam zemřel 17. 3. 1844 – zapsaných 69 let by ale ukazovalo na narození asi 1775; jeho vdova "
           "Josefa zemřela v čp. 4 roku 1850 ve věku 82 let. Když Dorota 1829 zemřela, farář ji zapsal jako „dceru "
           "Martina Sedláčka, mlynáře z Černíska“ – nejspíš spletl otce s bratrem; mlýn po otci vedl bratr Matěj.",
         r=["pohori_krest_martin_sedlacek_1766", "cernivsko_umrti_martin_sedlacek_1844", "cernivsko_umrti_josefa_sedlackova_1850"]),
    dict(k=99, n="Matěj Sedláček (* 1769)",
         t="Starší bratr praprapraprababičky Doroty Sedláčkové – narodil se 24. 2. 1769 (?) v Černívsku mlynáři "
           "Václavu Sedláčkovi a Dorotě, pokřtěn 25. 2. v Pohoří. Po otcově smrti (1800) vedl mlýn v Černívsku "
           "čp. 1: v letech 1805, 1808 a 1819 tam zemřely jeho malé děti Marianna a dva Františkové, zapsané jako "
           "děti „Matěje Sedláčka, mlynáře z Černiska“. Manželka nejspíš Marie (křest dcery Anny 1805). Od roku "
           "1831 je mlynářem v čp. 1 Josef Sedláček, nejspíš jeho syn. Kdy Matěj zemřel, zatím nevíme (v Černívsku "
           "do 1850 ne).",
         r=["pohori_krest_matej_sedlacek_1769", "cernivsko_umrti_frantisek_sedlacek_1808"]),
    dict(k=99, n="Ludmila Sedláčková (* 1773)",
         t="Mladší sestra praprapraprababičky Doroty Sedláčkové – narodila se v červnu 1773 v Černívsku čp. 7, "
           "pokřtěna 29. 6. 1773 v Pohoří. Při jejím křtu farář jako jediný zapsal rodné jméno matky: Dorota rozená "
           "Kochová. Další osud nezjištěn.",
         r=["pohori_krest_ludmila_sedlackova_1773"]),
    dict(k=57, n="Marie Maňásková (* 1836)",
         t="Starší sestra prapraprababičky Marie Maňáskové – narodila se 8. 1. 1836 v Uzeničkách čp. 19 ševci "
           "Matěji Maňáskovi a Kateřině. Zemřela už 12. 1. 1836, pět dní stará, na psotník (křeče malých dětí). "
           "Když se rodičům 5. 10. 1837 narodila další dcera, dostala opět jméno Marie.",
         r=["cernivsko_krest_marie_manaskova_1836", "cernivsko_umrti_marie_manaskova_1836"]),
    dict(k=57, n="Josef Maňásek († 1843)",
         t="Mladší bratr prapraprababičky Marie Maňáskové – syn ševce Matěje Maňáska z Uzeniček čp. 19 a Kateřiny "
           "Řeznohové. Zemřel hned po narození a 30. 1. 1843 byl pohřben (věk zapsán nulou).",
         r=["cernivsko_umrti_josef_manasek_1843"]),
    dict(k=28, n="Anna Maňásková (* 1862)", sourozenec="matka",
         t="Nevlastní sestra prapradědečka Václava Češky – nemanželská dcera Marie Maňáskové, narozená 13. 7. 1862 "
           "v Uzeničkách čp. 19 v domku dědečka Matěje Maňáska; otec není zapsán. Zemřela 19. 8. 1862, měsíc stará, "
           "na psotník.",
         r=["cernivsko_krest_anna_manaskova_1862", "cernivsko_umrti_anna_manaskova_1862"]),
    dict(k=28, n="Vojtěch Maňásek (* 1863)", sourozenec="matka",
         t="Nevlastní (nebo vlastní – otec není zapsán) bratr prapradědečka Václava Češky – nemanželský syn Marie "
           "Maňáskové, narozený 28. 12. 1863 v Uzeničkách čp. 19, pět týdnů před sňatkem Marie s Janem Češkou. "
           "Zemřel 19. 4. 1864, čtyři měsíce starý, na psotník.",
         r=["cernivsko_krest_vojtech_manasek_1863", "cernivsko_umrti_vojtech_manasek_1864"]),
    dict(k=114, n="Barbora Maňásková (1799–1800)",
         t="Starší sestra Matěje Maňáska a první známé dítě Josefa Maňáska a Barbory Vejlupkové – narodila se "
           "15. 11. 1799 v Uzeničkách čp. 19, necelý rok po svatbě rodičů. Zemřela v květnu 1800 v půl roce, "
           "nejspíš na neštovice, které tehdy v Uzeničkách braly více malých dětí.",
         r=["cernivsko_krest_barbora_manaskova_1799", "cernivsko_umrti_barbora_manaskova_1800"]),
    dict(k=114, n="Kateřina Maňásková (1803–1827)",
         t="Sestra Matěje Maňáska – dcera Josefa Maňáska, ševce z Uzeniček čp. 19, a Barbory Vejlupkové (?) "
           "z Myštic; narozena 3. 11. 1803 v čp. 19. Zemřela svobodná 15. 4. 1827 ve 23 letech, nejspíš na "
           "souchotiny (čteno nejistě).",
         r=["cernivsko_umrti_katerina_manaskova_1827", "cernivsko_krest_katerina_manaskova_1803"]),
    dict(k=114, n="Josef Maňásek (* 1805)",
         t="Bratr Matěje Maňáska – narozen asi 27. 10. 1805 v Uzeničkách čp. 19, kmotrem byl mlynář Matěj Prokopec (?) "
           "z Kostratí (?). Nejspíš je to Josef, „syn Josefa Maňáska a Barbory“, jemuž se 9. 12. 1838 v Uzeničkách "
           "čp. 21 s Marií Havlíčkovou narodil syn Josef († 1839) – čteno orientačně.",
         r=["cernivsko_krest_josef_manasek_1805"]),
    dict(k=228, n="Matěj Maňásek (* 1779)",
         t="Bratr Josefa Maňáska – syn ševce Prokopa Maňáska a Barbory rozené Prokopcové (?), pokřtěný v lednu 1779 "
           "ve faře Pohoří, Uzeničky čp. 19; kmotrem byl rychtář Antonín Formánek. Další osud neznáme.",
         r=["pohori_krest_matej_manasek_1779"]),
    dict(k=228, n="Marie Maňásková (× 1799)",
         t="Nejspíš sestra Josefa Maňáska – „Maria, dcera Prokopa Maniſky“ se v listopadu 1799 vdávala v Uzeničkách "
           "(Černívsko O kn. 6, sn. 24) za Josefa Hr… (?), syna Vojtěcha, chalupníka, 28 let. Čteno jen orientačně, "
           "zápis zatím nepřepsán.",
         r=[]),
    dict(k=229, n="Anna Vejlupková (× 1799)",
         t="Sestra Barbory Vejlupkové – dcera tkadlce Václava Vejlupka z Myštic čp. 13. 12. 11. 1799 se v Pohoří "
           "provdala (22 let) za devatenáctiletého Matěje Lišku, syna zemřelého domkáře Jakuba Lišky z … (Mirotic ?).",
         r=["pohori_snatek_matej_liska_anna_vejlupkova_1799"]),
    dict(k=114, n="Martin Maňásek (* 1807)",
         t="Bratr Matěje Maňáska – syn ševcovského mistra Josefa Maňáska z Uzeniček a Barbory Vejlupkové (?) "
           "z Myštic; narozen 6. 11. 1807 v Uzeničkách čp. 19. 16. 7. 1833 se oženil v Černívsku (zapsán 24 let) "
           "s dvacetiletou Marií, dcerou podruha Josefa Prokopa z Uzeniček čp. 5; ženil se z rodného čp. 19. V dubnu "
           "1836 se jim v Uzeničkách čp. 5 narodila dcera Marie (N kn. 3, fol. 40, čteno orientačně).",
         r=["cernivsko_snatek_martin_manasek_marie_prokopova_1833", "cernivsko_krest_martin_manasek_1807"]),
    dict(k=114, n="Anna Maňásková (* 1809)",
         t="Sestra Matěje Maňáska – narozena 18. 12. 1809 v Uzeničkách čp. 19. Její křest jako první jmenuje "
           "dědečka Václava, tkadlce z Myštic (č. 458).",
         r=["cernivsko_krest_anna_manaskova_1809"]),
    dict(k=114, n="Marie Maňásková (* 1812)",
         t="Sestra Matěje Maňáska – narozena 3. 2. 1812 v Uzeničkách čp. 19.",
         r=["cernivsko_krest_marie_manaskova_1812"]),
    dict(k=114, n="Jan Nepomuk Maňásek (* 1814)",
         t="Bratr Matěje Maňáska – narozen 6. 3. 1814 v Uzeničkách čp. 19.",
         r=["cernivsko_krest_jan_manasek_1814"]),
    dict(k=114, n="František Maňásek (* 1817)",
         t="Nejmladší známý bratr Matěje Maňáska – narozen 17. 9. 1817 v Uzeničkách čp. 19; otec je v zápisu "
           "„mistr ševcovský“.",
         r=["cernivsko_krest_frantisek_manasek_1817"]),
    dict(k=115, n="Tomáš Řeznoha (* 1806)",
         t="Bratr Kateřiny Řeznohové – narozen 23. 12. 1806 v Uzeničkách čp. 2 jako manželský syn domkáře Vojtěcha "
           "Řeznohy a Kateřiny, dcery Josefa Truše; rodiče se tedy vzali mezi lednem 1805 a prosincem 1806.",
         r=["cernivsko_krest_tomas_reznoha_1806"]),
    dict(k=115, n="Anna Řeznohová (* 1808)",
         t="Sestra Kateřiny Řeznohové – narozena 10. 1. 1808 v Uzeničkách čp. 2; otec Vojtěch Řeznoha, zedník (?), "
           "matka Kateřina, dcera hajného Josefa Truše. Zemřela 3. 2. 1809 v čp. 2 ve věku jednoho roku na psotník.",
         r=["cernivsko_krest_anna_reznohova_1808", "cernivsko_umrti_anna_reznohova_1809"]),
    dict(k=115, n="Václav Řeznoha (* 1810)",
         t="Bratr Kateřiny Řeznohové – narozen 12. 1. 1810 v Uzeničkách čp. 2.",
         r=["cernivsko_krest_vaclav_reznoha_1810"]),
    dict(k=115, n="Marie Řeznohová (* 1812)",
         t="Sestra Kateřiny Řeznohové – narozena 5. 8. 1812 v Uzeničkách čp. 2.",
         r=["cernivsko_krest_marie_reznohova_1812"]),
    dict(k=115, n="Anna Řeznohová (* 1819)",
         t="Nejspíš sestra Kateřiny Řeznohové – narozena 14. … 1819 (měsíc špatně čitelný) v Uzeničkách čp. 1, otec "
           "Vojtěch Řeznoha, zedník (?); jméno matky je v zápisu špatně čitelné. Starší Anna (* 1808) zemřela "
           "3. 2. 1809, takže jméno dostala další dcera.",
         r=["cernivsko_krest_anna_reznohova_1819"]),
    dict(k=60, n="Kateřina Balíková (* 1830)",
         t="Sestra praprapradědečka Tomáše Balíka – dcera chalupníka Tomáše Balíka ze Svučic čp. 24 a Kateřiny "
           "Sýkorové, narozená 29. 1. 1830 (jméno dostala po sestře, která zemřela v září 1829). 31. 1. 1854 se "
           "v Pohoří provdala za vojáka Josefa Češku ze Svučic čp. 40, bratra prapradědečka Václava Češky (č. 24) – "
           "Češkové a Balíkové byli sešvagření už 74 let před svatbou pradědečka Jana Češky s Růženou Balíkovou "
           "(1928). Zápis sňatku jí přisuzuje 31 let, jiná Kateřina Balíková, která by v roce 1854 žila, se ale "
           "v Pohoří v letech 1808–1832 nenarodila (rejstřík narozených B; starší sestra Kateřina * 1827 zemřela "
           "1829) – nevěsta je tedy nejspíš tahle a věk ve sňatku je nepřesný. Potvrzuje to i křest jejího syna "
           "Jana 2. 7. 1853 na rodné chalupě čp. 24: matka „Kateřina, dcera Tomáše Balíka, chalupníka ze Svučic, "
           "a † Kateřiny roz. Šikorové“, otcem se tam přihlásil Josef Češka a svatbou rodičů byl syn uznán za "
           "manželského. Kmotrou byla Marie Balíková, chalupnice ze Svučic – nejspíš švagrová Marie, rozená "
           "Zajíčková.",
         r=["pohori_snatek_josef_ceska_katerina_balikova_1854", "pohori_krest_katerina_balikova_1830", "pohori_krest_jan_ceska_1853"]),
    dict(k=60, n="Matěj Balík (* 1813)",
         t="Nejstarší bratr praprapradědečka Tomáše Balíka – narozen 17. 1. 1813 ve Svučicích čp. 24, osm měsíců "
           "po svatbě rodičů. Mezi zemřelými farnosti do roku 1836 není; další osud neznáme.",
         r=["pohori_krest_matej_balik_1813"]),
    dict(k=60, n="Jan Balík (* 1815)",
         t="Bratr praprapradědečka Tomáše Balíka – narozen 24. 1. 1815 (dřív chybně 1814) ve Svučicích čp. 24. "
           "Sloužil u vojska; 7. 9. 1852 se jako „c. k. invalida“ (37 let) oženil s Josefou Klímovou (32), dcerou "
           "† domkáře Františka Klímy z Minic čp. 2, a žil tam jako domkář. Děti v Minicích čp. 2: Barbora "
           "* 15. 2. 1853 (kmotr Tomáš Balík, chalupník ze Svučic; podle přípisku † 24. 6. 1921), František "
           "(† 12. 2. 1856 šest dní po narození; kmotrem při jeho křtu byl Jan Zajíček, sedlák z Mišovic) a Josef "
           "* 5. 2. 1860. Úmrtí Jana zatím nenalezeno (v rejstříku zemřelých do 1859 jako Balík Jan není).",
         r=["pohori_krest_jan_balik_1814", "pohori_snatek_jan_balik_josefa_klimova_1852", "pohori_umrti_frantisek_balik_1856", "pohori_krest_barbora_balikova_1853", "pohori_krest_josef_balik_1860"]),
    dict(k=60, n="Marie Balíková (* 1817)",
         t="Sestra praprapradědečka Tomáše Balíka – narozena 2. 3. 1817 ve Svučicích čp. 24. Mezi zemřelými "
           "farnosti do roku 1836 není.",
         r=["pohori_krest_marie_balikova_1817"]),
    dict(k=60, n="Barbora Balíková (* 1819)",
         t="Sestra praprapradědečka Tomáše Balíka – narozena 11. 12. 1819 ve Svučicích čp. 24. Mezi zemřelými "
           "farnosti do roku 1836 není.",
         r=["pohori_krest_barbora_balikova_1819"]),
    dict(k=60, n="Anna Balíková (* 1822)",
         t="Sestra praprapradědečka Tomáše Balíka – narozena v lednu 1822 ve Svučicích čp. 24. Mezi zemřelými "
           "farnosti do roku 1836 není.",
         r=["pohori_krest_anna_balikova_1822"]),
    dict(k=60, n="Kateřina Balíková (1827–1829)",
         t="Sestra praprapradědečka Tomáše Balíka – dcera chalupníka Tomáše Balíka ze Svučic čp. 24, narozená "
           "30. 7. 1827. Zemřela 17. 9. 1829 dvouletá; v lednu 1830 se rodičům narodila další dcera, která "
           "dostala stejné jméno.",
         r=["pohori_umrti_katerina_balikova_1829", "pohori_krest_katerina_balikova_1827"]),
    dict(k=60, n="Františka Balíková (1832–1837)",
         t="Sestra praprapradědečka Tomáše Balíka – narozena 28. 9. 1832 ve Svučicích čp. 24, zemřela 13. 1. 1837 "
           "ve čtyřech letech (příčina snad „psí kašel“), tři týdny po malém bratru Martinovi.",
         r=["pohori_krest_frantiska_balikova_1832", "pohori_umrti_frantiska_balikova_1837"]),
    dict(k=60, n="Martin Balík (1836)",
         t="Nejmladší známý bratr praprapradědečka Tomáše Balíka – narodil se 13. 11. 1836 ve Svučicích čp. 24 "
           "a zemřel 20. 12. 1836 ve věku pěti týdnů. Matce Kateřině bylo tehdy asi 43 let. Kmotrem byl nejspíš "
           "soused Matěj Šperda, který sám zemřel o deset dní později.",
         r=["pohori_umrti_martin_balik_1836", "pohori_krest_martin_balik_1836"]),
    dict(k=120, n="Josef Balík (vysloužilý voják)",
         t="Bratr prapraprapradědečka Tomáše Balíka – syn † Jana Balíka, chalupníka ze Svučic, a † Lidmily; podle "
           "věku při úmrtí narozen asi 1782, tedy o osm let starší než Tomáš. Sloužil u vojska a vrátil se jako "
           "„patentální invalida“; bydlel ve Svučicích čp. 48 (1824) a čp. 50 (1826–1856), na stáří jako domkář. "
           "Zemřel 21. 3. 1856 ve Svučicích čp. 50, 74 let („slabota“). Žena Anna, rozená Češková z Drahenic čp. 16, "
           "dcera † Antonína Češky, sedláka (ve starších zápisech čteno i Šupková nebo Dušková; jasně až sňatek "
           "syna Matěje 1862), zemřela 5. 8. 1856 na dušnost, 62 let. Děti: Josef (* asi 1818, × 1843 na Svobodku "
           "čp. 14), Jan (* 9. 2. 1819 Slavětín, fara Bělčice; vysloužilý voják, × 1854 Marie ze Svučic čp. 5 "
           "a 1867 Kateřina Bílová (?), † 5. 6. 1884), František († 11. 6. 1824), Ignác (* 6/1826), Václav "
           "(* 7/1827), František (* a † leden 1830), Matěj (* 1831, × 18. 11. 1862 Barbora Převrátilová, "
           "† 28. 6. 1912), Antonín (* 14. 1. 1833) a Anna (* 14. 6. 1836, † 19. 1. 1916 ?). V křtech jeho dětí "
           "je matka Lidmila zapsaná jako „roz. Myšková“, u Tomášových dětí jako „Šálková“ (?).",
         r=["pohori_krest_frantisek_balik_1830", "pohori_krest_ignac_balik_1826", "pohori_krest_vaclav_balik_1827", "pohori_krest_matej_balik_1831",
            "pohori_krest_antonin_balik_1833", "pohori_krest_anna_balikova_1836", "pohori_snatek_josef_balik_katerina_1843",
            "pohori_snatek_jan_balik_marie_sounova_1854", "pohori_snatek_matej_balik_barbora_prevratilova_1862",
            "pohori_umrti_josef_balik_1856", "pohori_umrti_anna_balikova_1856"]),
    dict(k=25, n="Františka Heverová (* 1852)",
         t="Sestra praprababičky Marie Heverové – narozena 10. 8. 1852 ve Svučicích čp. 44, v domku dědečka Jana "
           "Štěpána, dcera domkáře Martina Hevery a Marie Štěpánové. Z jejího křtu víme, že Heverové pocházeli "
           "z Drahenic u Březnice.",
         r=["pohori_krest_frantiska_heverova_1852"]),
    dict(k=25, n="Anna Heverová",
         t="Sestra praprababičky Marie Heverové, „dcera Martina Hevery, domkáře ze Svučic č. 44“; křest jejího syna "
           "výslovně jmenuje i matku „Marii rozenou Štěpánovou ze Svučic č. 44“. 9. 11. 1869 se jí v čp. 44 "
           "narodil nemanželský syn Josef (otec nezapsán), který zemřel 27. 1. 1870 na psotník. Kdy a kde se "
           "sama narodila, zatím nevíme.",
         r=["pohori_krest_josef_hevera_1869", "pohori_umrti_josef_hevera_1870"]),
    dict(k=61, n="Terezie Zajíčková (* 1824)",
         t="Nejstarší sestra prapraprababičky Marie Zajíčkové – narozena 21. 2. 1824 na statku v Mišovicích čp. 12, "
           "první známé dítě Františka a Marie Zajíčkových. Další dcera dostala roku 1839 opět jméno Terezie, takže "
           "tahle nejspíš zemřela jako dítě.",
         r=["pohori_krest_terezie_zajickova_1824"]),
    dict(k=61, n="Jakub Zajíček (* 1826)",
         t="Starší bratr prapraprababičky Marie Zajíčkové – narozen 2. 5. 1826 na statku v Mišovicích čp. 12. "
           "Jeho další osud zatím neznáme.",
         r=["pohori_krest_jakub_zajicek_1826"]),
    dict(k=61, n="Josef Zajíček (* 1829)",
         t="Starší bratr prapraprababičky Marie Zajíčkové – narozen 2. 11. 1829 na statku v Mišovicích čp. 12. "
           "Jeho další osud zatím neznáme.",
         r=["pohori_krest_josef_zajicek_1829"]),
    dict(k=61, n="Augustin Zajíček (1837)",
         t="Mladší bratr prapraprababičky Marie Zajíčkové – narozen v lednu 1837 na statku v Mišovicích čp. 12. Křížek "
           "u jména v křestní knize znamená, že zemřel, nejspíš jako malé dítě.",
         r=["pohori_krest_augustin_zajicek_1837"]),
    dict(k=61, n="Terezie Zajíčková (* 1839)",
         t="Mladší sestra prapraprababičky Marie Zajíčkové – narozena v únoru 1839 na statku v Mišovicích čp. 12.",
         r=["pohori_krest_terezie_zajickova_1839"]),
    dict(k=61, n="František Zajíček (1842)",
         t="Nejmladší bratr prapraprababičky Marie Zajíčkové – narodil se 27. 1. 1842, šest týdnů po smrti otce, "
           "sedláka Františka, a dostal jméno po něm. Zemřel 4. 3. 1843, ve 13 měsících.",
         r=["pohori_krest_frantisek_zajicek_1842", "pohori_umrti_frantisek_zajicek_1843"]),
    dict(k=30, n="Anna Balíková (1854–1931)",
         t="Nejstarší sestra prapradědečka Petra Balíka – první dítě Tomáše Balíka a Marie rozené Zajíčkové, "
           "narozená 9. (?) 7. 1854 na chalupě ve Svučicích čp. 24, rok a půl po svatbě rodičů. Za kmotra jí šel "
           "Jan Štván ze Svučic z babiččiny rodiny. Podle přípisku v křestní knize zemřela 17. 9. 1931.",
         r=["pohori_krest_anna_balikova_1854"]),
    dict(k=30, n="Jan Balík (1856–1896)",
         t="Bratr prapradědečka Petra Balíka – syn Tomáše Balíka a Marie rozené Zajíčkové, narozený 15. 5. "
           "1856 na chalupě ve Svučicích čp. 24. Zůstal svobodný a zemřel tamtéž 31. 8. 1896 ve 40 letech; podle "
           "zápisu si vzal život ve stavu nepříčetnosti (úřední šetření okresního soudu v Březnici). Pohřben 3. 9. "
           "1896 v Pohoří.",
         r=["pohori_umrti_jan_balik_1896", "pohori_krest_jan_balik_1856"]),
    dict(k=30, n="Václav Balík (1858)",
         t="Bratr prapradědečka Petra Balíka – syn Tomáše Balíka a Marie rozené Zajíčkové, narozený 12. 4. 1858 "
           "ve Svučicích čp. 24. Zemřel na psotník ve dvou měsících – kniha zemřelých uvádí 11. 7. 1858, přípisek "
           "u křtu 11. 6. 1858; věk dva měsíce sedí spíš na červen. U jeho křtu je kmotra zapsaná „Barbora Švanová "
           "(Štvánová)“ – klíč k rodnému jménu babičky Marie Štvánové.",
         r=["pohori_umrti_vaclav_balik_1858", "pohori_krest_vaclav_balik_1858"]),
    dict(k=30, n="Marie Balíková (* 1859)",
         t="Sestra prapradědečka Petra Balíka – narozena 30. 4. 1859 ve Svučicích čp. 24. Přípisek „K sňatku "
           "7/10 1889“ u jejího křtu ukazuje, že se na podzim 1889 vdávala (sňatek zatím nečten).",
         r=["pohori_krest_marie_balikova_1859"]),
    dict(k=30, n="Barbora Balíková (* 1862)",
         t="Sestra prapradědečka Petra Balíka – narozena 27. 6. 1862 ve Svučicích čp. 24. Další osud zatím neznáme.",
         r=["pohori_krest_barbora_balikova_1862"]),
    dict(k=30, n="Václav Balík (1865–1939 ?)",
         t="Bratr prapradědečka Petra Balíka – narozen 28. 9. 1865 ve Svučicích čp. 24, dostal jméno po bratrovi, "
           "který zemřel jako malý. Kmotry mu byli Václav Šanda (?), sedlák z Mišovic čp. 19, a Marie Štvánová, "
           "chalupnice ze Svučic čp. 29. Podle přípisku u křtu šel jeho křestní list 22. 10. 1892 „do Hainburka“ "
           "– nejspíš Hainburg an der Donau v Dolních Rakousích – a „tam“ také 8. 1. 1939 (?) zemřel. Odešel tedy "
           "za prací do Rakouska.",
         r=["pohori_krest_vaclav_balik_1865"]),
    dict(k=30, n="František Balík (1871–1872)",
         t="Nejmladší známý bratr prapradědečka Petra Balíka – narozen 25. 4. 1871 ve Svučicích čp. 24, kdy bylo "
           "matce 38 let; kmotrou byla Marie Štvánová, chalupnice ze Svučic čp. 29. Podle přípisku zemřel v únoru "
           "1872, necelý rok starý.",
         r=["pohori_krest_frantisek_balik_1871"]),
    dict(k=63, n="František Xaver Boček (* 1845)",
         t="Bratr Marie Bočkové (babičky Růženy Balíkové) – narozen a pokřtěn 8. 12. 1845 na statku v Boudách čp. 15. Kmotry mu byli "
           "dědeček a babička Jan a Kateřina Šimsovi ze Střížovic. Protože rodiče v roce 1857 dali jméno František "
           "dalšímu synovi, nejspíš zemřel jako malý – zápis o úmrtí jsme zatím nehledali.",
         r=["mirotice_krest_frantisek_bocek_1845"]),
    dict(k=63, n="Václav Boček (* 1847)",
         t="Bratr Marie Bočkové (babičky Růženy Balíkové) – narozen 9. 3. 1847 v Boudách čp. 15, pokřtěn o dva dny později "
           "v Mirotících. Kmotry byli dědeček Jan Šimsa ze Střížovic a Kateřina Šimsová, selka z Dobšic (?). "
           "Další osud zatím neznáme.",
         r=["mirotice_krest_vaclav_bocek_1847"]),
    dict(k=63, n="František Boček (* 1857)",
         t="Nejmladší známý bratr Marie Bočkové (babičky Růženy Balíkové) – narozen 17. 12. 1857 na statku v Boudách čp. 15, "
           "pokřtěn v Mirotících. Kmotry mu byli matčini příbuzní Jan Šimsa, chalupník z Dobšic (?), a Kateřina "
           "Šimsová, selka ze Střížovic. V letech 1848–1861 je to jediné dítě, které se na čp. 15 narodilo.",
         r=["mirotice_krest_frantisek_bocek_1857"]),
    dict(k=126, n="Václav Boček, chalupník v Boudách čp. 29",
         t="Bratr Františka Bočka ze statku čp. 15 (pradědečka Růženy Balíkové) – syn Františka Bočka a Magdaleny "
           "z Boud. Hospodařil na chalupě "
           "čp. 29 v Boudách, manželka Veronika byla dcerou Jana Gottfrieda (?), sedláka ze Lhoty na varvažovském "
           "panství. Dcery Marie Josefa (* 27. 10. 1844) a Anna (* 14. 6. 1846; u ní je přečten jen otec).",
         r=["mirotice_krest_marie_josefa_bockova_1844"]),
    dict(k=126, n="Barbora Bočková, provdaná Uhlířová",
         t="Sestra Františka Bočka ze statku čp. 15 (pradědečka Růženy Balíkové) – dcera Františka Bočka a Magdaleny z Boud. Vdala se do sousedství "
           "za Vojtěcha Uhlíře, dominikalistu v Boudách čp. 27; jejich dcera Anna se narodila 25. 2. 1847.",
         r=["mirotice_krest_anna_uhlirova_1847"]),
    dict(k=127, n="Anna Šimsová, provdaná Zemanová",
         t="Sestra Marie Šimsové – dcera Jana Šimsy, sedláka ze Střížovic, a Kateřiny roz. Antonové. Provdala se "
           "za Tomáše Zemana do Vejšic čp. 15 (fara Pohoří); při křtu jejího syna Vojtěcha v roce 1859 byla "
           "kmotrou „Marie Boček, sedlka z Bud“ – její sestra.",
         r=["pohori_krest_vojtech_zeman_1859"]),
    dict(k=27, n="Vojtěch Vojček (* 1856) a jeho dvojče",
         t="Starší bratři Anny Vojčkové (maminky prababičky Anny Krákorové) – dvojčata narozená 7. 12. 1856 "
           "v Dolních Nerestcích čp. 24. Vojtěcha pokřtili druhý den, jeho bratr se narodil mrtvý. Rejstřík fary "
           "Mirovice odkazuje u obou i do knihy zemřelých, Vojtěch tedy nejspíš zemřel jako malý (zápis zatím "
           "nečten).",
         r=["mirovice_krest_vojtech_vojcek_1856"]),
    dict(k=13, n="František Krákora (* 1881)",
         t="Nejspíš starší bratr prababičky Anny Krákorové – podle rejstříku fary Mirovice narozen v dubnu 1881 "
           "v Dolních Nerestcích čp. 24, kde Krákorovi bydleli ještě 1892 (zápis křtu zatím nečten).", r=[]),
    dict(k=13, n="Josef Matěj Krákora (* 1885)",
         t="Nejspíš starší bratr prababičky Anny Krákorové – podle rejstříku fary Mirovice narozen 19. 2. 1885 "
           "v Dolních Nerestcích čp. 24 (zápis křtu zatím nečten).", r=[]),
    dict(k=65, n="Jan Nepomuk Janouch (* 1797)", t="Bratr Františky. Narozen 16. 5. 1797 v Mrákoticích čp. 8.",
         r=["prcice_krest_jan_nepomuk_janouch_1797"]),
    dict(k=65, n="František Janouch (* 1801)", t="Bratr Františky. Narozen 8. 4. 1801 v Mrákoticích čp. 8.",
         r=["prcice_krest_frantisek_janouch_1801"]),
    dict(k=65, n="Marie Wistrkovská", sourozenec="matka", t="Nevlastní sestra Františky – dcera Doroty a jejího "
         "prvního muže Jakuba Wistrkovského. Roku 1809 už vdaná za Josefa K… (?), sedláka v Mrákoticích čp. 8.", r=[]),
    dict(k=65, n="Jan Wistrkovský (1792–1794)", sourozenec="matka", t="Nevlastní bratr Františky; narozen 6. 1792 "
         "v Mrákoticích čp. 8, zemřel 22. 12. 1794 ve 2½ letech.", r=["prcice_umrti_jakub_wistrkovsky_1795"]),
    dict(k=65, n="Dorota Wistrkovská (* 1794)", sourozenec="matka", t="Nevlastní sestra Františky; narozena "
         "26. 12. 1794 v Mrákoticích čp. 8, týden před smrtí otce Jakuba.", r=["prcice_krest_dorota_wistrkovska_1794"]),
    dict(k=131, n="Jakub Wistrkovský († 1795)", sourozenec="ne", t="První manžel Doroty, sedlák v Mrákoticích čp. 8; "
         "zemřel 3. 1. 1795 ve 42 letech.", r=["prcice_umrti_jakub_wistrkovsky_1795"]),
]

# Rozpory a otevřené otázky (na web do „Co hledáme“) jako dvojice (otázka, odpověď). Odpověď začněte
# „Vyřešeno: …“ (na webu se skryje), „Hypotéza: …“ nebo „Otevřené: …“. Jde na web – nic citlivého.
# ("Kdy se narodil Jan Novák?", "Otevřené: rodina říká 1850, v Holicích 1848–1852 nenalezen.")
ISSUES = [
    ("Jmenovali se Kadlecovi z Malešic také Kalinovi?",
     "Hypotéza: dědeček Šimon (č. 168) je ve všech čtyřech křtech vnoučat 1831–1842 zapsán jako „Šimon Kalin“, "
     "jeho syn Matouš (č. 84) jako „Kadlec“, ale při úmrtí syna Františka 1847 jako „Kalin (?)“ a dcera 1831 jako "
     "„Kalinová“. Rodina obecních sluhů zřejmě užívala dvě jména – Kalina (snad rodné) a Kadlec. Při sňatku 1824 "
     "je Matouš zapsán jen křestním jménem jako „syn Šimona Kal… (?)“ a 1826 jako „Matauš Kalün (?), pastýř“. "
     "Rozhodl by Matoušův křest (asi 1802–1803, mimo farnost Bílá Hůrka – ves „…šlav“ zatím neurčena)."),
    ("Kdo byli rodiče Jana Peška z Malé Chyšky (č. 66)?",
     "Vyřešeno: Václav Pešek, šafář kvašťovského panského dvora (č. 132), a Dorota Kolumbová (?) (č. 133) – "
     "jmenuje je křest Barbory 1832 i sňatek Janova bratra Martina 14. 2. 1831 (Chyšky O kn. 14, str. 10 = sn. 9). "
     "Janova první žena byla Rozárie Hrubalová (?) (ze sňatku dcery Magdaleny 16. 5. 1831). Otevřené zůstává, "
     "kde a kdy Jan zemřel (v rejstřících zemřelých Chyšek 1832–1856 dospělý Jan Pešek není) a jeho křest kolem "
     "1783 (asi Kvašťov, Chyšky N kn. 1–4)."),
    ("Jak se jmenoval otec Anny Jirsové (č. 134) – Šimon, nebo Jan?",
     "Vyřešeno: Jan. Křest Anny 22. 9. 1797 (Chyšky N kn. 6, sn. 3) i její sňatek 1824 jmenují Jana Jirsu, matka "
     "je ve všech zápisech Kateřina; „Šimon“ při křtu vnučky Barbory 1832 je chyba písaře."),
    ("Kolik let bylo Martinu Lišákovi (č. 312) při druhém sňatku 1807 – 45, nebo 65?",
     "V zápisu z 7. 7. 1807 (Hosín O kn. 15, sn. 37) je první číslice věku nejistá. 45 (→ * asi 1762) se špatně "
     "snáší se synem Šimonem (* asi 1775) a vnukem 1800; 65 (→ * asi 1742) sedí líp. Kolo 123 (Hosín Z kn. 20, "
     "Hrdějovice 1799–1824 celé): jeho první žena Marianna zemřela 11. 10. 1806 v 69 letech (→ * asi 1737), což "
     "podporuje 65. Proti tomu: 20. 1. 1819 zemřela jeho dvouletá dcera Kateřina (* asi 1816, z druhého manželství "
     "s 37letou ženou) – Martinovi by tehdy bylo asi 74, neobvyklé, ale možné. Jeho vlastní úmrtí v Hrdějovicích "
     "není (1819 „bývalý podruh ze vsi K…ic“), zemřel asi 1816–1818 jinde. Zatím nerozhodnuto, přikláníme se k 65."),
    ("Kdo byl otec Jakuba Kadlece (č. 368) z Bohunic – Jiří, nebo Tomáš?",
     "Vyřešeno: Tomáš. Kolo 128 našlo Jakubův sňatek 13. 11. 1768 v Týně (NOZ Týn kn. 4, sn. 327): „Jacobus filius "
     "Thomae Kadlec oriundus e Bohonitz“ × „Maria Anna filia post defunctum Adalbertum Bodlak oriunda e Smilowitz“, "
     "svědek Jiří Kadlec. Tomáš Kadlec (č. 736) je proto doložený. Původní úvaha: "
     "Dva zápisy v knize narozených Týn 1769–1792 si odporují. Ve křtu dcery Anny 1. 5. 1784 (sn. 114) je u otce "
     "„Kadlecz Jacobi ½ Rustici (: avo Georgio :)“ – tedy s dědečkem Jiřím – a svědkem „Georgius Kadlecz av[us] (?)“. "
     "Ve křtu syna Matěje 18. 1. 1787 (sn. 146) je otec zapsán „Jacobus Kadlec Thomae filius (?)“ a kmotrem „Gyřj "
     "Kadlec Rychtář (?) Bohonický“. Buď se jeden z písařů spletl, nebo „avus“ v roce 1784 znamená dědečka dítěte "
     "z jiné strany či jen staršího příbuzného, a Jakubovým otcem byl Tomáš; Jiří Kadlec, sedlák a rychtář (žena "
     "Rosina, kmotři v Bohunicích 1781–1785), by pak byl strýc nebo bratr. Kolo 127 našlo třetí zápis – křest "
     "syna Vojtěcha 13. 4. 1781 (sn. 91): „Kadlecz Jacobi gazarij (: avo Thoma :)“, svědek „Georgius Kadlecz "
     "Judex“. Dva zápisy ze tří tedy jmenují Tomáše a Jiří je v obou křtech (1781, 1784) svědkem jako rychtář – "
     "„avo Georgio“ v roce 1784 je nejspíš chyba písaře, který znal rychtáře jako staršího Kadlece. Proto je "
     "Tomáš Kadlec zapsán jako otec Jakuba (č. 736, stav pravděpodobný). Jisté to bude se sňatkem Jakuba "
     "s Mariannou Bodlákovou (před 1781, Týn O; v knize sňatků bývá jméno ženichova otce) nebo s Jakubovým křtem."),
    ("Kdo byla matka Jakuba Kadlece (č. 92) – Marie Petrůšková z Temelína, nebo Anna Michalová z Bohunic?",
     "Vyřešeno: Anna Michalová. Kolo 125 našlo v týnské knize zemřelých (Z Týn kn. 32, sn. 226) úmrtí „Anny, "
     "manželky Vojtěcha Kadlce“ 5. 9. 1829 v Bohunicích čp. 19 (40 let) a půl roku předtím úmrtí dcery Anny "
     "(26. 1. 1828) s matkou „Annou Michalovou rozenou z Bohunic“. Marie Petrůšková byla tedy druhá žena Vojtěcha "
     "(sňatek 1829–1838) a Jakubova nevlastní matka. Dřívější podklady: "
     "Sňatek Jakuba 6. 11. 1838 a křty jeho synů 1839 a 1844 (vše fara Týn nad Vltavou) jmenují jeho matku Marii "
     "Petrůškovou / Petrýškovou (?) z Temelína (?). Jediný Jakub, který se Vojtěchu Kadlecovi v Bohunicích čp. 19 "
     "narodil, je ale z 31. 7. 1815 (N Týn kn. 8, sn. 95) a jeho matkou je Anna, dcera Matěje Michala z Bohunic. "
     "Kolo 122 prošlo celé Bohunice 1819–1831 (N Týn kn. 9, sn. 202–221): Vojtěchovi se tam narodili Matěj 1820, "
     "Marianna 1822, Anna 1825 a Václav 1827, vždy s matkou Annou Michalovou z čp. 44, pak už žádné dítě. Přikláníme "
     "se proto k tomu, že Anna je vlastní matka a Marie (od 1838 Vojtěchova žena, kmotra vnuků 1839 a 1844) druhá "
     "žena a nevlastní matka – tak je to teď zapsané (č. 185 Anna, pravděpodobná; Marie mezi příbuznými č. 184). "
     "Kolo 124 to podpořilo: Vojtěch se 7. 6. 1808 oženil s Annou Michalovou (O Týn kn. 24, sn. 39) a v Bohunicích "
     "VI/1808 – XII/1813 se jim narodili Matěj 1811 a Tomáš 1813 (N Týn kn. 7) – Anna byla Vojtěchovou ženou "
     "nepřetržitě od 1808 do 1827, jiná žena v té době nepřipadá v úvahu. "
     "Úplně by to rozhodlo úmrtí Anny Kadlecové v Bohunicích 1827–1838 (Týn Z kn. 32, bez rejstříku pro ty roky) "
     "nebo sňatek Vojtěcha s Marií (v Týně 1818–1840 není; hledat ve faře Temelín)."),
    ("Kde ležel „Voslov“, odkud byla Anna Vojčková (maminka prababičky Anny Krákorové)?",
     "Hypotéza: nejspíš Oslov u Vltavy (okres Písek) – její otec Vojtěch Vojček tam byl „pobřežným“, tedy "
     "hlídačem na řece, a jinou obec toho jména neznáme. V matrikách zatím neověřeno."),
    ("Kde se narodil Václav Krákora (asi 1847), otec prababičky Anny Krákorové?",
     "Otevřené: v rejstříku fary Mirovice 1845–1848 není. Jeho otec Petr byl 1878 invalidou na Smíchově, "
     "matka Magdalena Neužilová pocházela z Kosové Hory."),
    ("Odkud pocházel pradědeček Josef Češka (nar. 1888)?",
     "Vyřešeno: ze Slavkovic čp. 12 (fara Pohoří) – podle zápisu sňatku 15. 2. 1912 v Mirovicích."),
    ("Kdy se Josef Češka a Anna Krákorová vzali – 13., nebo 15. února 1912?",
     "Vyřešeno: podle knihy oddaných 15. 2. 1912 (poznámka na okraji křtu Anny se dala číst i jako 13/2)."),
    ("Jsou Češkové ze Slavkovic (Sochovic) a ze Svučic příbuzní?",
     "Vyřešeno: ano – Václav Češka ze Slavkovic (č. 24) a Jan Češka ze Svučic (č. 56, * 1838) byli bratři, synové "
     "Josefa Češky a Anny Sedláčkové ze Svučic čp. 40 (křest Jana 1838, deník ř. 92)."),
    ("Odkud byla Marie Heverová, matka Josefa Češky – „Srudláč“?",
     "Vyřešeno: ze Svučic čp. 23 – křest syna 1888 píše „Svůdčice“, stejně je to i ve sňatku 1912."),
    ("Kdy se narodila Anna Krákorová – 20., nebo 22. dubna 1892?",
     "Vyřešeno: podle matriky 22. 4. 1892 (rodinný zápis uváděl 20. 4.)."),
    ("Kdy a kde se prapradědeček Václav Češka oženil podruhé, s Marií Heverovou?",
     "Otevřené: v Pohoří mezi úmrtím jeho první ženy Barbory (24. 3. 1870) a listopadem 1888 sňatek není – "
     "zkusit sousední farnosti (Mirovice, Blatná, Čížová)."),
    ("Zemřel Václav Češka už v roce 1888?",
     "Hypotéza: spíš ne – ve sňatku syna Václava (20. 11. 1888) je před jeho jménem kaňka podobná křížku, ale "
     "v knize ani v rejstříku zemřelých fary Pohoří 1859–1901 není a v dubnu 1888 je zapsán jako žijící otec Josefa."),
    ("Kdo byl Josef Češka ze Svučic čp. 40 v letech 1879–1888?",
     "Hypotéza: nejspíš syn (nebo jiný příbuzný) děda Josefa (č. 48), který zemřel už před rokem 1857. Tento mladší "
     "Josef měl za ženu Kateřinu Balíkovou a syna Jana (sňatek 1879); Kateřina Češková ze Svučic čp. 40 zemřela "
     "7. 11. 1890 ve věku 60 let."),
    ("Jsou obě větve Češků (dědeček Jiří a babička Marta) příbuzné?",
     "Vyřešeno: ano. Jan Češka (č. 56), praděd babičky Marty, se narodil 3. 11. 1838 ve Svučicích čp. 40 Josefu "
     "Češkovi a Anně Sedláčkové (č. 48 a 49) – stejným rodičům jako Václav Češka (č. 24), děd dědečka Jiřího. "
     "Jiří a Marta tedy měli společné předky Josefa a Annu (pro Tomáše praprapradědeček a prapraprababička),"
     "v rodokmenu jsou dvakrát (č. 48 = 112, 49 = 113). Dosvědčuje to i domovské právo Jana v čp. 40 (1889) "
     "a svědek Tomáš Češka z Vejšic, Josefův syn, na svatbě Janova syna Václava. Rodina o příbuzenství nevěděla. "
     "Janův sňatek s Marií Maňáskovou: 1. 2. 1864 v Černívsku (O kn. 7, fol. 38; i tam farář zapsal matku "
     "jako Dorotu). Sňatek Josefa a Anny: 11. 10. 1825 v Černívsku (deník ř. 94)."),
    ("Je Dorota Sedláčková (matka Jana Češky podle křtu 1865) táž osoba jako Anna Sedláčková (č. 49)?",
     "Vyřešeno (Tomáš 3. 12. 2026: „spoj to, pokud to bude pravda“): Janova matka je Anna – křest Jana 1838 ji "
     "zapisuje jako „Annu, dceru po † Dorotě Sedláčkové z Černíska“. Dorota byla tedy Annina matka (č. 99) "
     "a farář v Uzeničkách 1865 jména zaměnil. Spojeno přes SAME (112 → 48, 113 → 49)."),
    ("Narodil se Josef Češka mladší před svatbou rodičů?",
     "Vyřešeno: ano. Křest 1. 4. 1821 v Hošovicích čp. 29 (N kn. 2 Černívsko, fol. 73) – nemanželský syn Anny, "
     "dcery Doroty; otec Josef Češka, voják, se k němu „vlastní rukou před svědky“ přihlásil. Sňatkem rodičů "
     "11. 10. 1825 se stal manželským synem; věk 32 let při sňatku 1854 byl správně (deník ř. 95)."),
    ("Kde jsou „Rástely“, odkud byla Marie Šatavová (?) (č. 59)?",
     "Hypotéza: Ráztely u Mirovic (fara Mirovice) – ale sňatek 1889 píše „vše politický okres Blatná“, kdežto "
     "Ráztely patřily asi k Písku. V knize oddaných Mirovice 1836–1879 jsme oddíl Ráztely zatím nenašli (deník ř. 91)."),
    ("Kdo byli rodiče dědy Stanislava Peterky (* 1927)?",
     "Vyřešeno (podle rodiny): Josef Peterka narozený 2. 11. 1899 v Úsilném (tehdy Oselno) čp. 21 Josefu "
     "Peterkovi a Rozálii roz. Kubalové a Anna Viktorová z Oselna (* 1901), oddaní 1. 3. 1924. Prameny je spojily "
     "jménem, vsí a dobou; Tomášův otec Stanislav to 3. 12. 2026 potvrdil – pamatuje si jména i dům čp. 21. Na 100 % "
     "to doloží rodný list dědy, který táta hledá v rodinných papírech."),
    ("Koho si vzal Josef Peterka (* 1899)?",
     "Vyřešeno: Annu Viktorovou (* 6. 5. 1901 Oselno čp. 28), dceru dělníka Františka Viktory a Anny roz. "
     "Lišákové – oddáni 1. 3. 1924 v Českých Budějovicích v církvi československé (kniha oddaných 1922–1926, "
     "sn. 81)."),
    ("Kde byl Josef Peterka (* 1899) v únoru 1921?",
     "Otevřené: s rodiči v Oselně čp. 21 nebydlel a žádnou jinou domácnost v Oselně nevedl. Ve 21 letech mohl "
     "být na vojně – ukázal by to jeho vojenský kmenový list (Vojenský ústřední archiv)."),
    ("Odkud byl František Viktora (* 17. 4. 1865)?",
     "Otevřené: zápis sňatku 1889 píše, že jeho dědeček Jakub Viktora byl domkář „ve Štěpánově (?) č. 79“ a křestní "
     "list vydala fara „Štěpánovická (?)“ – snad Štěpánovice u Lišova. Ověřit v knize narozených té fary (1865) – "
     "dá i jméno a datum narození jeho matky Anny Viktorové."),
    ("Kde leží „Hrdějice“ ze zápisů Oselna?",
     "Vyřešeno: jsou to Hrdějovice u Českých Budějovic (fara Hosín). V knize narozených Hosín 1784–1820 je oddíl "
     "Hrdějovice, kde písař sám píše „Hrdějice“, a v čp. 13 tam bydlel sedlák Vavřinec Kukačka s rodinou."),
    ("Narodila se Rozálie Kubalová 10., nebo 20. března 1861?",
     "Vyřešeno: 10. 3. 1861 – kniha narozených fary Libníč (pokřtěna 11. 3.); sčítání 1921 má omylem 20. 3."),
    ("Měli Josef a Rozálie Peterkovi další děti mezi lety 1886 a 1899?",
     "Otevřené: mezi Annou (1886) a Josefem (1899) je třináct let. Další děti mohly zemřít malé nebo v roce 1900 "
     "sloužit mimo domov – ukáže kniha narozených Libníč (matriční úřad České Budějovice) nebo sčítání lidu 1890."),
    ("Kdo byla manželka Tomáše Boudy, matka babičky Marie (* 1930 Dříteň)?",
     "Vyřešeno: Anna Ježková – Tomáš si to pamatoval a potvrdila to poznámka u křtu Tomáše Boudy (* 1905 Velice): "
     "oddán 29. 10. 1928 v Zahájí s Annou Ježkovou. Zápis sňatku se pak našel v knize oddaných Zahájí."),
    ("Odkud byla prababička Anna Ježková?",
     "Vyřešeno: z Olešníku u Hluboké – narodila se 27. 2. 1903 v Olešníku čp. 23 jako dcera dělníka Františka "
     "Ježka a Marie Kadlecové z Dubu u Volyně (zápis sňatku 29. 10. 1928 v Zahájí)."),
    ("Narodil se pradědeček Tomáš Bouda 12., nebo 17. prosince 1905?",
     "Vyřešeno: podle knihy narozených v Nákří 12. 12. 1905 (pokřtěn 18. 12.); zápis sňatku 1928 uvádí 17. 12. – "
     "nejspíš chyba při opisu."),
    ("Odkud pocházel pradědeček Tomáš Bouda?",
     "Vyřešeno: narodil se 12. 12. 1905 ve Velici čp. 39 (fara Nákří, dnes část obce Dříteň) – proto v matrikách "
     "Dřítně (fara Bílá Hůrka) nebyl."),
    ("Narodila se babička Marie (* 2. 3. 1930 „Dříteň“) ve Velici?",
     "Hypotéza: spíš ano – Velice je dnes část obce Dříteň a rodina Boudů tam žila v čp. 39. Zápis je v knize "
     "narozených Nákří 1907–1949 na MÚ Dříteň."),
    ("Byla matkou Rosiny Kukačkové první, nebo druhá žena Vavřince Kukačky?",
     "Vyřešeno: první žena Mariana Lenzová. Rosina (pokřtěná Rozálie) se narodila 7. 6. 1800 v Hrdějovicích čp. 13 "
     "a její křest jmenuje matku „Marianu, dceru Josefa Lenze, kováře z Oselna“ (Hosín N kn. 9, sn. 109). Marie Anna "
     "Krejčová, kterou Vavřinec pojal 1804, byla její macecha – křest Rosininy dcery 1825 ji uvedl omylem."),
    ("Byl Josef Kubal (Eliáš) chalupník v Oselně čp. 11, nebo sedlák v Hůrách čp. 12?",
     "Otevřené: sňatek syna Vojtěcha 1825 píše „chalupník z Oselna čp. 11“, křty vnuček 1827 a 1833 „z Hůr (?) čp. 12“. "
     "Čp. 11 v Oselně bylo prokazatelně rodinné (1840 ho držel vnuk Jan Novotný). Pomohl by jeho zápis o úmrtí "
     "(před rokem 1825) v Z Libníč kn. 15. K tomu: sňatek dcery Terezie 1803 jmenuje otce „Jan Kubal, chalupník "
     "(výměnkář ?) z Oselna“ – buď se písař spletl ve jméně, nebo měl Jan a Josef v čp. 11 nějaký vztah, který "
     "zatím neznáme."),
    ("Je Vojtěch Kubal ten Vojtěch (Adalbert), pokřtěný 14. 4. 1787 v Oselně čp. 7?",
     "Spíš ne: ten byl synem podruha Josefa Kubala a Kateřiny (sňatek 12. 11. 1786, Josef syn † Antonína Kubala, "
     "sedláka v Oselně, Kateřina dcera † Matěje Flo…(?) z Hůr ?). Náš Vojtěch měl ale při sňatku 1825 47 let "
     "(ověřeno ve zvětšení) a při úmrtí 1849 73 let – narodil se tedy kolem 1776–1778, a jeho sestra Terezie už "
     "kolem roku 1772–1780; matka Kateřina byla rozená Nováková z Jelma. Před březnem 1787 se Oselno zapisovalo "
     "v Českých Budějovicích – tam bude jeho křest i sňatek rodičů."),
    ("Byla Kateřina Schmidtmayerová z Českých Budějovic, nebo z Českého Krumlova?",
     "Hypotéza: spíš z Budějovic – křest vnučky 1818 to píše čitelně a kmotry byli budějovičtí měšťané; „Krumlov“ "
     "v zápisu o úmrtí syna 1835 čteme nejistě."),
    ("Kdo byla matka Terezie Šandové – Rosina Pelantová, nebo Kateřina Frau…erová (Nýdová)?",
     "Vyřešeno: Rosina (Rozina) Pelantová – tak to píše Tereziin křest 10. 4. 1816 (Hůry čp. 20: „Rozina, dcera "
     "Matěje Pelanty z Hůr“) i křty jejích dětí 1848 a 1851. Sňatek 7. 11. 1837 jmenuje „Kateřinu rozenou "
     "Frau…erovou (?) neb Nýdovou (?) z Hůr“ (ověřeno znovu ve zvětšení – opravdu Kateřina). Jakub Šanda se ale "
     "oženil s Rozinou 1. 3. 1813 a zemřel 2. 8. 1820 jako její muž (kolo 107), takže macecha – druhá žena "
     "Jakuba – to být nemůže. Rozina žila a 7. 11. 1836 se podruhé vdala za Řehoře Šimečka (kola 108–109), "
     "jméno Nýdová tomu neodpovídá. Nejspíš chyba písaře; „Frau…erová“ může být zkomolené Fauzarová/Pauzarová – "
     "tak křest Anny 1818 jmenuje Rozinina otce (viz další nejasnost)."),
    ("Jak se jmenovali rodiče Rosiny Pelantové (č. 318, 319)?",
     "Otec je ve všech zápisech Matouš („Matauš“), sedlák z Hůr, matka Marianna (Marie, Marianna Anna). Příjmení "
     "se ale liší podle písaře: sňatek 1813 „Matauše Pe-lanty Langen…bauera (?)“ a „Marianny Anny rozené Novotné "
     "ze vsi Libnice“; křest 1814 „Pelanty (?)“ a „Novotny ze vsi Libnice“; křest 1816 „Matěje Pelanty (?) "
     "[…]bauera (?)“ a „Ulow…ové (?) z Libnice (?)“; křest 1818 „Matauše Fau-zara (?), sedláka z Hůr No. 1 (?)“ "
     "a „Marie rozené Walentové (?) z Hůr No. 3“; křest 1821 přeškrtnuté příjmení a „…bauer“, matka „L…ová (?)“; "
     "sňatek 1836 „† Mattauše Pubaly (?) Welanty (?), sedláka z Hůr No. 3“ a „† Marianny rozené Zelenka (?)“; "
     "křty vnoučat 1848 a 1851 „Rosina Pelantová z Hůr čp. 3“. V hůrské knize křtů 1785–1829 (rejstřík P) není "
     "žádný Pelanta, zato velká rodina Pauzarů (Fauzar = kmotr Rosininých dětí) a rodina Walentů (pod W, 1787–1826). "
     "Úmrtí 1868 (kolo 109) jmenuje „Martina Pouzara vulgo Valentu, rolníka v Hůrách čp. 43“ – Pouzarovi tedy měli "
     "přízvisko Valenta. „Pelanta“ tak může být špatně čtené „Walenta/Welanta“ (kurentové W a P) a Rosinin otec "
     "Matouš Pouzar řečený Valenta – to by vysvětlilo Fauzar 1818 i „…Welanty“ 1836; ověřit. Vedeme Pelantu a Novotnou "
     "(nejvíc a nejpodrobnějších zápisů); rozhodl by Rosinin křest kolem 1790/91 – v Hůrách pod P ani v lednu "
     "1788 není, zkusit Libníč N kn. 1 (id 5218, bez rejstříku) a úmrtí Matouše a Marianny v Hůrách (Z kn. 12)."),
    ("Je „Tomáš Buchtel“ z Bohunic (křty dětí 1735–1747) opravdu Tomáš Kadlec (č. 736), otec Jakuba (č. 368)?",
     "Vyřešeno: ano. 3. 2. 1771 zemřel v Bohunicích čp. 19 „Thomas Buchtele, gazarius“, 60 let, a 6. 12. 1771 "
     "v témže domě „Ludmilla vidua post † Thomam Kadlec“, 64 let (Z Týn kn. 29, sn. 21 a 25); v čp. 19 pak "
     "hospodařil Jakub Kadlec. Původní úvaha: 1. 2. 1733 se v Týně oženil „Thomas defuncti Pauli Karlec e Bohonitz“ "
     "s Ludmilou, dcerou Matěje Buchtela (NOZ Týn kn. 3, sn. 268); „Karlec/Karley“ je v této knize jiný zápis jména "
     "Kadlec (Václav × Dorota z Bohunic 1736 „Karley“, 1738 a 1740 „Kadlez“, stejný kmotr). Pak se v Bohunicích "
     "křtí děti „Tomáše Buchtela“ a Ludmily: Tomáš 15. 12. 1735 (sn. 123), Václav 7. 1. 1738 (sn. 149), Jakub "
     "v červenci 1740 (sn. 173), Josef 20. 3. 1743 (sn. 196), Magdalena 1. 6. 1744 (sn. 210) a Kateřina 8. 2. 1747 "
     "(sn. 234) – Jakub je jediný Jakub, syn Tomáše, v bohunických křtech XII/1733 – IV/1748 (sn. 101–244, čteno "
     "s dokladem). „Thomas Buchtela casarius“ byl ještě 11. 7. 1748 svědkem v Bohunicích (sn. 331). Proti: Jakubovi "
     "bylo při úmrtí 1814 napsáno 80 let (→ asi 1734), podle křtu by měl 74. Dcera Marie Anna (∞ 1766) v týnských "
     "křtech XII/1733 – V/1751 (NOZ Týn kn. 3 a 4) není – ani jako dcera Buchtela, ani Kadlece; mohla být pokřtěna "
     "jinde. Potvrdit by šlo úmrtím Tomáše nebo Ludmily (zemřelí NOZ Týn kn. 4 asi od sn. 182, od 1769 Z Týn), "
     "případně pozemkovou knihou Bohunic (kdo měl Buchtelův grunt)."),
    ("Byl Matěj Buchtel (č. 1474) ve skutečnosti přiženěný Matěj Haudek?",
     "Stopa z týnských oddaných (NOZ Týn kn. 2, id 8097, sn. 559): 19. 10. 1706 se oženil Matěj, syn Matěje Haudka "
     "z Hroznějovic (?), s Annou, dcerou Martina Buchtela z Bohunic; 2. 11. 1706 Matěj, syn Václava Mo(r)hauby (?) "
     "ze Zahájí (?), s Mariannou, dcerou téhož Martina Buchtela. Ludmila, dcera „Matěje Buchtela a Anny“, se narodila "
     "16. 9. 1707 – jedenáct měsíců po první svatbě – a jiný sňatek Matěje Buchtela v Týně 1694 – VII/1707 není "
     "(orientačně podle poznámek na snímcích; z Bohunic se v té době ženil jen Šimon Buchtel 7. 9. 1698, sn. 517). "
     "Příjmení Haudek ve křtech 1707–1715 (podle týchž poznámek) vůbec není. Je tedy možné, že se Matěj Haudek přiženil na Buchtelův grunt a říkali "
     "mu podle něj Buchtel (jako později Tomáši Kadlecovi). Zatím jen hypotéza: Matěj může být i syn Martina Buchtela, "
     "který se oženil jinde. Potvrdit by šlo úmrtím Matěje nebo Anny (např. „Haudek alias Buchtel“) nebo křtem "
     "Matěje Haudka v Hroznějovicích (?)."),
    ("Je Jakub Peterka pokřtěný 20. 7. 1765 opravdu ženich z roku 1792 (č. 128)?",
     "Pravděpodobně ano, jisté to není. Při sňatku 11. 11. 1792 (Prčice O kn. 11, sn. 45) mu bylo podle zápisu 30 let "
     "(→ * asi 1762) a při úmrtí 15. (?) 10. 1833 72 let (→ * asi 1761; Z kn. 1831–1846, sn. 66) – oba věky se shodují. "
     "V Přestavlkách je ale v letech 1759 – VII/1765 (N kn. 5, sn. 27–53, prošlo se celé) jediný Jakub Peterka – syn "
     "Jana a Alžběty, pokřtěný 20. 7. 1765 (sn. 53). Buď byl Jakub o tři až čtyři roky mladší, než písaři psali, nebo "
     "se narodil jinde (jiná ves fary, jiná fara). Otce Jana (č. 256) a matku Alžbětu (č. 257) proto vedeme jako "
     "pravděpodobné."),
    ("Jmenovala se manželka Jakuba Peterky (č. 129) Magdalena, nebo Marie?",
     "Nejspíš obojí – Marie Magdalena. Sňatek 1792 a křest syna Jana 1800 („Magdalena rozená Pobiškowa z Rohowa“) "
     "píšou Magdalena, křty vnuků 1830 a 1832 („Marye Pobiškowy z Rohowa“) i její úmrtí 19. 8. 1843 v Přestavlkách "
     "čp. 20 („Marye, zůstalá wdowa po † Jakubowi Peterkowi, chalupníkowi“, Z kn. 1831–1846, sn. 75) Marie. Křest "
     "v Rohově VIII/1765 – VIII/1770 (N kn. 5, sn. 54–71) jsme nenašli; v Rohově je jen František Pobišek (?) "
     "s Marianou (syn Josef 1767)."),
    ("Narodil se Jan Peterka (č. 64) v Přestavlkách čp. 19, nebo čp. 20?",
     "Křest 27. 6. 1800 (Prčice N kn. 7, sn. 52) píše čp. 19, křty jeho synů 1830 a 1832 „narozený z No 20“. Buď se "
     "rodina mezi lety 1800 a 1821 přestěhovala ze statku čp. 19 (otec Jakub byl 1800 sedlák) na chalupu čp. 20 "
     "a pozdější písař napsal dům, kde Jan žil, nebo se domy přečíslovaly. Na totožnosti to nic nemění – otec Jakub "
     "a matka Pobišková z Rohova sedí."),
    ("Jak se jmenoval otec Anny, matky Barbory Peškové (č. 33) – Jan Jirsa, nebo Jan Melis (?)?",
     "Křest Anny 1797 i její sňatek 1824 (Chyšky) jmenují Jana Jirsu. Křest vnuka Josefa Peterky 25. 11. 1858 "
     "(Prčice N kn. 10, sn. 278) píše „Anny – dcery Jána Melis-a (?) chalupníka z Chišek“ – čtení nejisté; může jít "
     "o chybu prčického písaře, který rodinu z Chyšek neznal, nebo o chalupnické přízvisko. Platí Jirsa."),
    ("Pocházeli Heverové (č. 50, 100) z Drahenic, nebo z Draheniček?",
     "Vyřešeno: z Draheniček čp. 4 – malé vsi fary Drahenice hned u Svučic. Tam je křest Martina 30. 10. 1799 "
     "(Drahenice N kn. 1, sn. 94) i úmrtí Vojtěcha 12. 9. 1833 (Z kn. 3, sn. 89). Zápisy z Pohoří 1837 a 1852 "
     "psaly zjednodušeně „Drahenice č. 4, panství Březnice“; v rejstříku narozených obce Drahenice Heverové nejsou."),
    ("Jak se rodem jmenovala Anna, matka Martina Hevery (č. 101)?",
     "Otevřené, ale zúžené. Obec se opakuje: „z Dožic“ (?) čteme v křtu vnučky 1852 i v křtech synů Jana 1795 a "
     "Josefa 1796 („Anna, vlastní dcera Bartoloměje … z Dožic“), 1799 snad „z Do…žic“. Příjmení: 1852 „Kudějová“ (?), "
     "1795 „dcera Bartoloměje Kašpara“ (?), 1796 nečitelné, 1799 „…zová“ (?). Kudějové v Draheničkách žili (Josef "
     "Kuděj z čp. 9 × 1834, kmotra Magdalena Kudějová 1805; kmotr 1799 „Josef Pudig“ bude Kudieg). Sňatek Vojtěcha "
     "s Annou (asi 1794) v Draheničkách 1789–1834 není a Annino úmrtí 1802 (27 let) příjmení neuvádí. Rozhodne "
     "nejspíš křest Anny asi 1775 nebo sňatek asi 1794 ve faře, kam patřily Dožice u Mladého Smolivce (SOA Plzeň)."),
    ("Je Františka Janouchová (č. 65) opravdu dcera Václava Janoucha a Doroty, nebo jejich vnučka?",
     "Otevřené. Sňatek 1821 („Františka, dcera Wáclawa Janoucha a Doroty z Mrákotic, 18 let“), křty synů 1830 a 1832 "
     "i sňatek syna 1856 ji shodně jmenují dcerou Václava Janoucha. Její křest ale v Mrákoticích 1790–1812 (N kn. 7) "
     "ani v Divišovicích 1801–1804 není. V Mrákoticích čp. 8 je naopak 5. 2. 1806 pokřtěna Františka, dcera sedláka "
     "Josefa Kreuzigera (?) a Marie, dcery Jakuba Wistrkovského – tedy Dorotina vnučka z prvního manželství (kmotr "
     "František Nevařil). Ta by ale roku 1821 měla jen 15 let, ne 18, a rodiče by v zápisech byli jiní. Zatím platí "
     "zápisy (dcera Václava a Doroty); rozhodlo by úmrtí Františky (Přestavlky, věk) nebo křest jinde. V Přestavlkách "
     "1858 – IX/1865 (Z kn. 15, sn. 150–154 a 160–162) zemřelá není. Pro vnučku nově mluví i Dorotin věk: podle křtu "
     "13. 1. 1755 (Arnoštovice N kn. 4, sn. 80) jí v roce 1803 bylo 48 let (syny rodila 1797 ve 42 a 1801 ve 46). Rejstřík zemřelých fary 1838–1951 (Prčice 16, sn. 75–77, "
     "písmeno P) má po roce 1865 dvě Františky Peterkové: † 4. 7. 1879 (Tom X, s. 71, sl. „Nro“ 1 = snad Prčice) a "
     "† 4. 10. 1880 (Tom X, s. 391, „Nro“ 5 = snad Mrákotice, kde se 1871–1882 rodí Peterkovi); třetí † 25. 3. 1875 "
     "(s. 386) je batole * 1. 1. 1875. Kniha Z „Tom X“ (od 1866) v eBadatelně není (Prčice končí sv. 16), takže věk "
     "zatím ověřit nejde."),
    ("Narodil se Jakub Kadlec (č. 42) roku 1838, nebo 1839?",
     "Platí matrika: 1839. Oddací zápis z Nákří 25. 2. 1878 uvádí „nar. 20/7 1838“ a věk 39 let, nejspíš podle křestního "
     "listu. V knize narozených Bílé Hůrky (N kn. 4, sn. 280) je ale jeho křest 20. 7. zapsán až pod nadpisem „Anno "
     "Domini 1839“ (zápisy z ledna až července 1839 před ním) a rejstřík fary (NOZ kn. 10, sn. 91) ho má také u roku "
     "1839; u roku 1838 v něm Jakub Kadlec není."),
]

# Hypotézy o původu rodu nad rámec doložené linie (zobrazí se na stránce rodu):
# dict(rod=8, nadpis="Hypotéza: Novákové z Lhoty", text="…", polozky=[("Jan Novák", "kmotr 1681…")], zaznamy=["klic"])
HYPOTEZY = [
    dict(rod=8, nadpis="Jak jsme našli rodiče dědy Stanislava",
         text="Rodina ví, že děda Stanislav Peterka se narodil 25. 7. 1927 v Úsilném a jeho otec se jmenoval Josef. "
              "Zápis dědova narození je ale na archiv příliš mladý – leží na matričním úřadě v Českých "
              "Budějovicích. Proto jsme prošli sčítání lidu Úsilného (do roku 1924 Oselno) z let 1900, 1910 a 1921: "
              "v domě čp. 21 žil cihlář Josef Peterka s manželkou Rozálií a synem Josefem, narozeným 2. 11. 1899. "
              "V roce 1921 to byla jediná rodina Peterků ve vsi. Rodina v roce 1922 přestoupila do církve "
              "československé – a v její knize oddaných v Českých Budějovicích je 1. 3. 1924 sňatek právě tohoto "
              "Josefa (stejné datum narození, stejní rodiče) s Annou Viktorovou z Oselna. Jméno, ves, věk (při "
              "narození dědy mu bylo 27 let) i sňatek tři roky před dědovým narozením sedí. Tomášův otec Stanislav "
              "to v prosinci 2026 potvrdil: pamatuje si jména dědových rodičů i dům – rodina dědy pocházela "
              "právě z Úsilného čp. 21.",
         polozky=[("Josef Peterka (* 2. 11. 1899 Oselno)",
                   "syn Josefa a Rozálie Peterkových; 1900 a 1910 doma v čp. 21 (1910 žák), v únoru 1921 už u rodičů "
                   "nebydlel, 1924 dělník v čp. 21"),
                  ("Anna Viktorová (* 6. 5. 1901 Oselno)",
                   "dcera dělníka Františka Viktory; 1. 3. 1924 se za Josefa provdala – dědova maminka"),
                  ("Co to potvrdí na 100 %",
                   "rodný list dědy Stanislava (1927) se jmény rodičů – hledá ho táta v rodinných papírech; zápis "
                   "je i na matričním úřadě v Českých Budějovicích")],
         zaznamy=["usilne_scitani_peterka_1900", "usilne_scitani_peterka_1910", "usilne_scitani_peterka_1921",
                  "budejovice_snatek_josef_peterka_anna_viktorova_1924"]),
]

# Předek v rodokmenu vícekrát (příbuzní rodiče): {alias: hlavní číslo}, např. {350: 140}
SAME = {
    112: 48,   # Josef Češka – otec Jana (č. 56) i Václava (č. 24); doloženo křtem Jana 1838 (deník ř. 92)
    113: 49,   # Anna Sedláčková – matka Jana (č. 56) i Václava (č. 24)
}
