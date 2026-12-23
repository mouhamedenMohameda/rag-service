"""Physique-chimie — corrigés des épreuves de 2016 dont l'énoncé est vérifié
dans content/pc_sujets (le corrigé remplace alors le renvoi « tombé au bac »).

Énoncés : repris tels quels de content/pc_sujets/PC_<série>_2016_<session>.md
(vérifiés contre le PDF du sujet).

Corrigés, selon le fichier PC_<série>_2016_<session>_corrige.pdf servi par le site :
- fichier sans restriction d'usage : corrigé transcrit (``source="fichier"``) ;
  une partie absente est rédigée et marquée « *Complément BacUp (non officiel).* » ;
- fichier dont l'auteur interdit la modification ou l'usage commercial, ou pas de
  fichier : corrigé rédigé par BacUp selon les habitudes des correcteurs
  mauritaniens (``source="bacup"``, marqué « *Corrigé BacUp (non officiel).* ») ;
  le fichier ne sert qu'à vérifier les résultats, ses écarts vont dans ``note``.
Chaque application numérique est refaite dans CHECKS (fin de fichier).

Chargement (après simulation) :
    python scripts/load_enonces.py pc_corriges_2016 --apply
    python scripts/load_corrections.py pc_corriges_2016 --apply
"""

from pc_chapitres import AB, CIN, IND, LAP, OND, ORG  # noqa: E402,F401

ENONCES: dict[str, dict] = {}
CORRECTIONS: dict[str, dict] = {}
BACUP = "*Corrigé BacUp (non officiel).*"
COMPLEMENT = "*Complément BacUp (non officiel).*"


def _add(eid: str, enonce: str, correction: str, chapitre: str, source: str, chapitres=None, note: str = "") -> None:
    if source == "bacup":
        note = ("Corrigé BacUp (non officiel), vérifié par calcul et comparé au fichier corrigé du site. " + note).strip()
        correction = BACUP + "\n\n" + correction.strip()
    elif source == "fichier":
        note = ("Corrigé transcrit du fichier corrigé du site (sans restriction d'usage), calculs vérifiés. " + note).strip()
    else:
        raise ValueError(source)
    ENONCES[eid] = {"chapitre": chapitre, "chapitres": list(chapitres or []), "enonce": enonce.strip() + "\n",
                    "note": note, "replace_ocr": True}
    CORRECTIONS[eid] = {"enonce": enonce.strip() + "\n", "correction": correction.strip() + "\n", "note": note}


# ═══════════════════════════════ D 2016 — session normale ═════════════════════
# Fichier PC_D_2016_sn_corrige.pdf (« Correction Bac D 2016, session normale »,
# profs Moctar Med et Ahmedou Mouslim), sans mention de restriction → corrigés
# transcrits. L'exercice 4 est dans pc_cinematique.

_add("bac-d-2016-sn-pc-ex1", r"""
**Exercice 1 (4,5pt)**

On considère une solution S d'une amine notée B.

**1.** Ecrire l'équation bilan de la réaction de cette amine B avec l'eau.

**2.** On dose un volume $V_b$=20mL de la solution S à l'aide d'une solution S' d'acide nitrique de concentration molaire volumique $C_a=5.10^{-2}mol/L$.

**2.1.** Ecrire l'équation bilan de la réaction du dosage.

**2.2.** L'équivalence acido-basique est obtenue lorsqu'on verse $V_a$=40mL de la solution S' d'acide nitrique. Calculer la concentration molaire volumique $C_b$ de la solution S.

**2.3.** Sachant que le pH de la solution S vaut 11,8, déterminer le pKa du couple acide-base.

**3.** On obtient 0,4L de la solution S en dissolvant 1,8g de cette amine. Quelle est la masse molaire de l'amine B. Donner les formules semi-développées possibles de B. Préciser leurs classes et leurs noms.

**4.** Pour préparer un volume V = 40mL d'une solution tampon S'' on mélange un volume $V_a$ de la solution S' d'acide nitrique et un volume $V_b$ de la solution basique S de l'amine B. Calculer les volumes $V_a$ et $V_b$.

**5.** La solution S' est préparée à partir d'un flacon commercial de 1L d'acide nitrique de densité 1,4 contenant 65% en masse de $HNO_3$. Quelle est la concentration C de cet acide nitrique?

On donne: C=12g/mol; H=1g/mol; O=16g/mol ; $ρ_{eau}=1g/cm^3$.
""", r"""
**1.** Réaction de l'amine avec l'eau : $B + H_2O \rightleftharpoons BH^+ + OH^-$

**2.1.** Équation de la réaction du dosage : $B + H_3O^+ \rightarrow BH^+ + H_2O$

**2.2.** À l'équivalence : $n_{aE} = n_b \Leftrightarrow C_aV_{aE} = C_bV_b \Rightarrow C_b = \dfrac{C_aV_{aE}}{V_b}$

A.N : $C_b = \dfrac{5 \times 10^{-2} \times 40}{20} = 10^{-1}\ \text{mol/L}$

**2.3.** Pour une base faible : $pH = \dfrac{1}{2}(pK_a + 14 + \log C) \Rightarrow pK_a = 2pH - 14 - \log C$

A.N : $pK_a = 2 \times 11{,}8 - 14 - \log 10^{-1} \Rightarrow pK_a = 10{,}6$

**3.** Masse molaire : $M = \dfrac{m}{CV} = \dfrac{1{,}8}{0{,}1 \times 0{,}4} \Rightarrow M = 45\ \text{g/mol}$

Formule brute : $M(C_nH_{2n+3}N) = 14n + 17 = 45 \Rightarrow n = 2$, d'où $C_2H_7N$.

Formules semi-développées, noms et classes :
- $CH_3-CH_2-NH_2$ : éthanamine, amine primaire ;
- $CH_3-NH-CH_3$ : N-méthylméthanamine, amine secondaire.

**4.** La solution tampon est obtenue avec un acide fort et une base faible à la demi-équivalence, donc $n_b = 2n_a \Rightarrow C_bV_b = 2C_aV_a$, avec $V = V_a + V_b$ :
$$V_a = \frac{C_bV}{2C_a + C_b} = 20\ \text{mL} \quad ; \quad V_b = 20\ \text{mL}$$

**5.** Calcul de la concentration :
$$C = \frac{P\,d\,\rho}{100\,M} = \frac{65 \times 1{,}4 \times 1000}{100 \times 63} = 14{,}44\ \text{mol/L}$$
""", AB, "fichier", chapitres=[ORG])

_add("bac-d-2016-sn-pc-ex2", r"""
**Exercice 2 (4,5pt)**

L'hydrolyse d'un ester E de formule $C_5H_{10}O_2$ conduit à la formation de l'acide éthanoïque et d'un composé A.

**1.** A quelle famille appartient le composé A?

**2.** Le composé A est oxydé par le permanganate de potassium en milieu acide. Il se forme un composé B.

B réagit avec la 2,4-dinitrophénylhydrazine (2,4-DNPH) et il est sans action sur la liqueur de Fehling.

**2.1.** A quelle famille appartient le composé B?

**2.2.** Donner les formules semi-développées et les noms des composés B et A.

**3.**

**3.1.** Donner la formule semi-développée et le nom de l'ester E.

**3.2.** Ecrire l'équation-bilan de la réaction d'hydrolyse de l'ester E. Préciser les caractéristiques de cette réaction.

**4.** Ecrire une équation bilan de la réaction permettant de passer de l'acide éthanoïque :

**4.1.** Au chlorure d'éthanoyle.

**4.2.** À l'anhydride éthanoïque.

**5.** Ecrire l'équation-bilan de la réaction du chlorure d'éthanoyle avec l'éthylamine. Donner la fonction et le nom du produit organique obtenu.
""", r"""
**1.** Le composé A appartient à la famille des alcools.

**2.** $A + [O] \rightarrow B$ ; B réagit avec la DNPH (+) et est sans action sur la liqueur de Fehling (−).

**2.1.** Le composé B appartient à la famille des cétones.

**2.2.** B : $CH_3-CO-CH_3$, propanone ; A : $CH_3-CHOH-CH_3$, propan-2-ol.

**3.1.** E : $CH_3-COO-CH(CH_3)-CH_3$, éthanoate de 1-méthyléthyle.

**3.2.** Équation de l'hydrolyse de E :
$$CH_3-COO-CH(CH_3)-CH_3 + H_2O \rightleftharpoons CH_3-COOH + CH_3-CHOH-CH_3$$
(acide éthanoïque et propan-2-ol). Caractéristiques : lente, limitée, athermique.

**4.1.** De $CH_3-COOH$ au $CH_3-COCl$ : $CH_3-COOH + SOCl_2 \rightarrow CH_3-COCl + SO_2 + HCl$

**4.2.** De $CH_3-COOH$ au $CH_3-CO-O-CO-CH_3$ (déshydratation intermoléculaire, par exemple avec $P_4O_{10}$) :
$$CH_3-COOH + CH_3-COOH \rightarrow CH_3-CO-O-CO-CH_3 + H_2O$$

**5.** $CH_3-COCl + CH_3-CH_2-NH_2 \rightarrow CH_3-CO-NH-CH_2-CH_3 + HCl$

Le produit est le N-éthyléthanamide, un amide monosubstitué (sur l'azote).
""", ORG, "fichier", note="Le fichier écrit « acide propanoïque » sous l'équation 3.2 ; l'acide formé est l'acide éthanoïque (énoncé).")

_add("bac-d-2016-sn-pc-ex3", r"""
**Exercice 3 (5,5pt)**

On enroule un fil conducteur sur un cadre en carton pour avoir une bobine rectangulaire ayant pour dimensions AE = a = 4cm et AC=b=10cm.

La bobine est constituée de N=1000 spires et de masse m= 120 g.

**1.** Cette bobine est suspendue à un ressort, de raideur k = 40 N/m, qui s'allonge de $Δl_0$ = 3 cm.

La bobine est placée dans un champ magnétique uniforme $\vec{B}$, de façon que sa partie horizontale supérieure AE ne baigne pas dans ce champ $\vec{B}$. Lorsqu'on fait passer un courant électrique d'intensité I = 2 A dans les spires, l'allongement du ressort à l'équilibre devient alors Δl = 5 cm (voir figure1).

*Figure : fig1, bobine AEDC suspendue au ressort, axe OO', champ $\vec{B}$*

On notera par $\vec{F}_{CD}$, $\vec{F}_{AC}$ et $\vec{F}_{DE}$ les forces respectives de Laplace s'exerçant sur les côtés CD, AC et DE de la bobine.

**1.1.** Faire une figure où on représente:

**1.1.1.** Sur l'une des spires le sens du courant parcourant la bobine AEDC. Justifier.

**1.1.2.** Les forces électromagnétiques $\vec{F}_{CD}$, $\vec{F}_{AC}$ et $\vec{F}_{DE}$ exercées sur la bobine parcourue par le courant d'intensité I à l'équilibre.

**1.2.** Écrire la condition d'équilibre de la bobine et établir l'expression de la valeur B du champ magnétique en fonction de k, Δl, m, g, a, I et N. Calculer la valeur B.

**2.** Après avoir couper le courant, on détache la bobine du ressort et on la fait entrer avec une vitesse constante $\vec{V}$ dans le champ $\vec{B}$ comme le montre la figure2:

A l'instant t=0, le coté ED du cadre pénètre tout juste dans le champ magnétique $\vec{B}$.

*Figure : fig2, cadre entrant avec la vitesse $\vec{V}$ dans la zone de champ $\vec{B}$*

**2.1.** Exprimer à un instant t la surface de la partie immergée de l'une des spires dans le champ en fonction de V, t et b.

**2.2.** Tenant compte de l'orientation choisie, donner l'expression du flux magnétique Φ en fonction de V, t, b, B et N et celle de la f.é.m. induite e en fonction de V, b, B et N.

**2.3.** Lorsque que la bobine est totalement immergée dans le champ $\vec{B}$, on l'immobilise. Puis on la fait tourner au tour d'un axe vertical passant par son milieu avec une vitesse angulaire ω=40rad/s. A une date t quelconque, la bobine a tourné de l'angle θ = ωt.

**2.3.1.** Donner les expressions du flux Φ et de la f.é.m. induite e en fonction de a, b, B, N, ω et t.

**2.3.2.** Calculer les valeurs maximales de Φ et de e.

On donne g=10m/s²
""", r"""
**1.1.1 et 1.1.2.** L'allongement du ressort augmente : le côté CD est donc soumis à une force $\vec{F}_{CD}$ dirigée vers le bas. Par conséquent (règle de la main droite, $\vec{B}$ sortant $\odot$ sur la figure), le courant circule de C vers D.

Les forces $\vec{F}_{AC}$ et $\vec{F}_{DE}$, horizontales, de même valeur et de sens opposés, se compensent ; $\vec{F}_{CD}$ est verticale vers le bas.

**1.2.** Condition d'équilibre : $\sum \vec{F}_{ex} = \vec{0} \Rightarrow \vec{F}_{CD} + \vec{F}_{DE} + \vec{F}_{AC} + \vec{T} + \vec{P} = \vec{0}$.

Projetons sur la verticale descendante : $P + F_{CD} - T = 0 \Rightarrow NIaB + mg - k\Delta l = 0$, d'où
$$B = \frac{k\Delta l - mg}{NIa} = \frac{40 \times 5 \times 10^{-2} - 120 \times 10^{-3} \times 10}{1000 \times 2 \times 4 \times 10^{-2}} \Rightarrow B = 10^{-2}\ \text{T}$$

**2.1.** $S = b\,x$ ; $x = V\,t$ (mouvement rectiligne uniforme, $V = cste$) $\Rightarrow S = bVt$.

**2.2.** $\Phi = NBS\cos\theta$ ; avec l'orientation choisie $\theta = 0 \Rightarrow \Phi = NBbVt$.
$$e = -\frac{d\Phi}{dt} \Rightarrow e = -NBbV$$

**2.3.1.** $\Phi = NBS\cos\theta$ avec $S = ab$ et $\theta = \omega t$ $\Rightarrow \Phi = NBab\cos\omega t$
$$e = -\frac{d\Phi}{dt} \Rightarrow e = NBab\,\omega\sin\omega t$$

**2.3.2.** Valeurs maximales :
$$\Phi_{max} = NBab = 1000 \times 10^{-2} \times 4 \times 10^{-2} \times 10^{-1} = 4 \times 10^{-2}\ \text{Wb}$$
$$e_{max} = NBab\,\omega = 4 \times 10^{-2} \times 40 = 1{,}6\ \text{V}$$
""", IND, "fichier", chapitres=[LAP], note="Les valeurs maximales de 2.3.2, au bas de la page du fichier (peu lisible), sont recalculées.")


# ═══════════════════════════════ D 2016 — session complémentaire ═══════════════
# Fichier PC_D_2016_sc_corrige.pdf (corrigé dactylographié, sans auteur ni mention
# de restriction) → corrigés transcrits. L'exercice 3 est dans pc_cinematique.

_add("bac-d-2016-sc-pc-ex1", r"""
**Exercice 1 (4pt)**

**1.** L'eau oxygénée $H_2O_2$ peut oxyder lentement les ions iodure $I^-$ en milieu acide. Les couples redox mis en jeux sont : $H_2O_2/H_2O$ et $I_2/I^-$

**1.1.** Ecrire les deux demi-équations relatives à l'oxydation de $I^-$ et à la réduction de $H_2O_2$. Ecrire l'équation bilan de la réaction,

**1.2.** La quantité du diiode formé à un instant t peut être déterminée à l'aide d'un dosage ; en effet $I_2$ peut être réduit par l'ion thiosulfate $S_2O_3^{2-}$ pour régénérer de nouveau $I^-$. Les couples redox mis en jeux sont $S_4O_6^{2-}/S_2O_3^{2-}$ et $I_2/I^-$. Etablir l'équation bilan de la réaction en passant par les demi-équations relatives à l'oxydation et à la réduction.

**2.** On prépare un mélange réactionnel comprenant de l'acide sulfurique, de l'iodure de potassium en excès et $n_0$=0,2mol d'eau oxygénée. A l'aide du dosage de la quantité de diiode formée à différents instants t par une solution de thiosulfate de potassium $K_2S_2O_3$ de concentration C=2,5mol/L, il a été possible de tracer la courbe représentant les variations du nombre de mole de $H_2O_2$ restant en fonction du temps (voir figure). Déduire de la courbe :

*Figure : courbe $n_{H_2O_2}$ (en mol) en fonction de t(min), graduations 0,1 et 0,2 mol ; 4, 8, 12, 16, 20, 24 min, avec une tangente tracée*

*D'après la figure :* $n_{H_2O_2}$ (mol) en fonction de $t$ (min), graduations $0{,}1$ et $0{,}2\ \text{mol}$ ; $4$, $8$, …, $24\ \text{min}$ ; la courbe décroît depuis $0{,}2\ \text{mol}$ ; on lit $0{,}1\ \text{mol}$ à $t = 10\ \text{min}$ ; la tangente tracée à $t = 10\ \text{min}$ passe par les points ($0$ ; $0{,}15\ \text{mol}$) et ($26\ \text{min}$ ; $0{,}025\ \text{mol}$) ; à $t = 24\ \text{min}$, $n_{H_2O_2} \approx 0{,}075\ \text{mol}$ (lecture approchée).

**2.1.** La vitesse moyenne de disparition de $H_2O_2$ entre les instants $t_1$=0min et $t_2$=10min.

**2.2.** La vitesse instantanée de disparition de $H_2O_2$ à l'instant $t_2$; en déduire la vitesse instantanée de disparition de l'ion $I^-$ à cet instant.

**2.3.** Le volume de la solution de thiosulfate de potassium nécessaire pour doser la quantité de diiode formé à l'instant t=24min.

**2.4.** Déterminer le temps de demi-réaction.
""", r"""
**1.1.** Les couples redox : $I_2/I^-$ et $H_2O_2/H_2O$.
- Oxydation de l'ion $I^-$ : $2I^- \rightarrow 2e^- + I_2$
- Réduction de $H_2O_2$ : $H_2O_2 + 2e^- + 2H^+ \rightarrow 2H_2O$
- Équation bilan : $2I^- + H_2O_2 + 2H^+ \rightarrow 2H_2O + I_2$

**1.2.**
- Oxydation de l'ion $S_2O_3^{2-}$ : $2S_2O_3^{2-} \rightarrow 2e^- + S_4O_6^{2-}$
- Réduction de $I_2$ : $I_2 + 2e^- \rightarrow 2I^-$
- Équation bilan : $2S_2O_3^{2-} + I_2 \rightarrow 2I^- + S_4O_6^{2-}$

**2.1.** La vitesse moyenne de disparition de $H_2O_2$ entre $t_1$ et $t_2$ est l'opposé du rapport de la variation de la quantité de $H_2O_2$ à la durée correspondante. Avec les points A ($0$ ; $0{,}2$) et B ($10$ ; $0{,}1$) de la courbe :
$$v_m = -\frac{n_2 - n_1}{t_2 - t_1} = -\frac{0{,}1 - 0{,}2}{10 - 0} = 10^{-2}\ \text{mol/min}$$

**2.2.** La vitesse instantanée de disparition de $H_2O_2$ est $v = -\dfrac{dn_{H_2O_2}}{dt}$ ; elle correspond au coefficient directeur (changé de signe) de la tangente à la courbe au point d'abscisse $t = 10\ \text{min}$. Avec les points C ($0$ ; $0{,}15$) et D ($26$ ; $0{,}025$) :
$$v = -\frac{0{,}025 - 0{,}15}{26 - 0} = 4{,}8 \times 10^{-3}\ \text{mol/min}$$
D'après l'équation bilan, $\dfrac{v(I^-)}{2} = \dfrac{v(H_2O_2)}{1} \Rightarrow v(I^-) = 2v(H_2O_2) = 9{,}6 \times 10^{-3}\ \text{mol/min}$.

**2.3.** D'après la première équation bilan : $(n_{I_2})_f = (n_{H_2O_2})_d = n_0 - (n_{H_2O_2})_r$.

D'après la deuxième équation bilan : $\dfrac{(n_{I_2})_d}{1} = \dfrac{(n_{S_2O_3^{2-}})_d}{2}$, où $(n_{I_2})_d$ est la quantité de diiode formée par la 1$^{re}$ réaction :
$$n_0 - (n_{H_2O_2})_r = \frac{CV}{2} \Rightarrow V = \frac{2}{C}\left(n_0 - (n_{H_2O_2})_r\right) = \frac{2}{2{,}5}(0{,}2 - 0{,}075) = 0{,}1\ \text{L} = 100\ \text{mL}$$

**2.4.** Le temps de demi-réaction est la date à laquelle la moitié de la quantité initiale de $H_2O_2$ a disparu (soit $0{,}1\ \text{mol}$ restant) : c'est l'abscisse du point d'ordonnée $0{,}1\ \text{mol}$, soit $t_{1/2} = 10\ \text{min}$.
""", CIN, "fichier", note="Valeurs lues sur la courbe ; la quantité restante à 24 min (0,075 mol) est celle qui conduit aux 100 mL du fichier.")

_add("bac-d-2016-sc-pc-ex2", r"""
**Exercice 1 (5pt)**

Données:

• Le vert de malachite est un indicateur coloré dont la zone de virage est délimitée par les valeurs de pH : 11,5 et 13,2. Sa teinte acide est verte ; sa teinte basique est incolore.

• Volume molaire des gaz $V_m$= 24 L/mol. La température des solutions est 25°C.

**1.** On dissout un volume $V_0$ d'ammoniac gazeux $NH_3$ dans de l'eau pure de façon à obtenir une solution $S_1$ de volume $V_1$=5L et de concentration molaire $C_1=6,3\ 10^{-4}$ mol/L.

On mesure le pH de la solution : pH = 10.

**1.1.** La solution $S_1$ est-elle acide, neutre ou basique ? Justifier.

**1.2.** Quelle est la couleur de la solution si on ajoutait quelques gouttes de vert de malachite?

**1.3.** Exprimer littéralement la quantité de matière initiale $n_0$ d'ammoniac et le volume $V_0$ en fonction de $C_1$ et $V_1$. Les calculer.

**1.4.** Ecrire l'équation de la réaction entre l'ammoniac et l'eau pure.

**1.5.** Calculer les concentrations molaires effectives de toutes les espèces chimiques (autres que l'eau) dans la solution $S_1$.

**1.6.** Exprimer littéralement puis calculer la valeur de la constante d'acidité Ka du couple ion ammonium/ammoniac.

**2.** On verse sur un volume $V_1$=20mL de la solution $S_1$ un volume $V_2$=20mL d'une solution $S_2$ d'acide chlorhydrique de concentration $C_2=2.10^{-4}$ mol/L. Le mélange obtenu a pour pH=9,6.

**2.1.** Ecrire l'équation de la réaction entre les deux solutions $S_1$ et $S_2$.

**2.2.** On ajoute au mélange précédent un volume $V'_2$ de la solution $S_2$ d'acide chlorhydrique précédente et on obtient un nouveau mélange dont le pH=pKa. Calculer la valeur du volume $V'_2$ permettant d'obtenir cette solution tampon.
""", r"""
**1.1.** Comme $pH > 7$, la solution $S_1$ est basique.

**1.2.** $pH = 10 < 11{,}5$ : la solution serait verte (teinte acide du vert de malachite) si on y ajoutait quelques gouttes de cet indicateur.

**1.3.** $n_0 = C_1V_1 = 6{,}3 \times 10^{-4} \times 5 = 31{,}5 \times 10^{-4}\ \text{mol}$ ; $n_0 = \dfrac{V_0}{V_m}$, d'où $V_0 = C_1V_1V_m = 31{,}5 \times 10^{-4} \times 24 = 75{,}6 \times 10^{-3}\ \text{L} \approx 75{,}6\ \text{mL}$.

**1.4.** $NH_3 + H_2O \rightleftharpoons NH_4^+ + HO^-$

**1.5.** Espèces présentes dans la solution : $H_3O^+$, $OH^-$, $NH_3$ et $NH_4^+$ (et l'eau).
- $[H_3O^+] = 10^{-pH} = 10^{-10}\ \text{mol/L}$ ; $[OH^-] = 10^{pH-14} = 10^{-4}\ \text{mol/L}$.
- Électroneutralité : $[H_3O^+] + [NH_4^+] = [OH^-]$ ; en négligeant $[H_3O^+]$, $[NH_4^+] = [OH^-] = 10^{-4}\ \text{mol/L}$.
- Conservation de la matière : $C_1 = [NH_3] + [NH_4^+]$, soit $[NH_3] = C_1 - [NH_4^+] = 5{,}3 \times 10^{-4}\ \text{mol/L}$.

**1.6.** $K_a = \dfrac{[H_3O^+][NH_3]}{[NH_4^+]} = \dfrac{10^{-10} \times 5{,}3 \times 10^{-4}}{10^{-4}} = 5{,}3 \times 10^{-10}$

**2.1.** $NH_3 + H_3O^+ \rightarrow NH_4^+ + H_2O$

**2.2.** La solution est tampon ($pH = pK_a$) : on est à la demi-équivalence, $n_B = 2n_A \Leftrightarrow C_1V_1 = 2C_2(V_2 + V'_2)$, d'où
$$V'_2 = \frac{C_1V_1}{2C_2} - V_2 = \frac{6{,}3 \times 10^{-4} \times 20}{2 \times 2 \times 10^{-4}} - 20 = 11{,}5\ \text{mL}$$
""", AB, "fichier")

_add("bac-d-2016-sc-pc-ex4", r"""
**Exercice 4 ([?])**

**1.** Une lame vibrante porte une pointe dont l'extrémité A est animée d'un mouvement rectilig[?] sinusoïdale de fréquence N=80Hz et d'amplitude a= 2mm.

**1.1.** En prenant pour origine des dates l'instant où A passe par sa position d'équilibre dans l[?] sens positif ; donner l'expression de son élongation en fonction du temps.

**1.2.** L'extrémité A de la pointe est liée à une corde élastique à qui elle imprime des vibration[?] transversales. La célérité de propagation le long de la corde est C=8m/s.

Donner l'expression de l'élongation d'un point B situé à 5cm de A. Quel est l'état vibratoire de [?] par rapport à A ? Quelle sera l'élongation de B à l'instant t=31,25ms.

**1.3.** Quel est l'aspect de la corde à cet instant t?

**1.4.** On éclaire la corde par un stroboscope de fréquences variables. Qu'observe-t-on si on donn[?] au stroboscope les fréquences suivantes : 160Hz, 40Hz, 82Hz et 79Hz.

**2.** On considère maintenant deux lames vibrantes portant respectivement deux pointes dont les extrémités $O_1$ et $O_2$ sont distantes de d=8cm et produisent à la surface de l'eau, des perturbations sinusoïdales de même amplitude a=2mm et de même fréquence 80Hz.

La célérité des ondes à la surface de l'eau est V=3,2m/s.

On donne $y_{O1}$= acosωt et $y_{O2}$=acos(ωt+π)

**2.1.** Montrer que l'équation horaire du mouvement d'un point M de la surface de l'eau situé à $d_1$ de $O_1$ et à $d_2$ de $O_2$ est : $y_M = 2a.\cos\left[\dfrac{π}{λ}(d_2-d_1)-\dfrac{π}{2}\right].\cos\left[\dfrac{2πt}{T}-\dfrac{π}{λ}(d_2+d_1)+\dfrac{π}{2}\right]$

Faire l'application numérique pour $d_1$=4cm et $d_2$=6,5cm.

Comparer le mouvement de M à ceux de $O_1$ et de $O_2$.

**2.2.** Quelle est le lieu des points d'amplitude maximale?

Déterminer sur le segment $[O_1,O_2]$ le nombre ces points.
""", r"""
**1.1.** Le mouvement étant sinusoïdal, son équation est de la forme $y_A = a\cos(\omega t + \varphi)$, avec $\omega = 2\pi N = 160\pi\ \text{rad/s}$ et $a = 2 \times 10^{-3}\ \text{m}$.

À $t = 0$ : $y_0 = a\cos\varphi = 0$ et $V_0 = -a\omega\sin\varphi > 0$, donc $\cos\varphi = 0$ et $\sin\varphi = -1 \Rightarrow \varphi = -\dfrac{\pi}{2}$, d'où
$$y_A = 2 \times 10^{-3}\cos\left(160\pi t - \frac{\pi}{2}\right)$$

**1.2.** $\lambda = \dfrac{C}{N} = \dfrac{8}{80} = 0{,}1\ \text{m}$. Pour B situé à $x = 5\ \text{cm}$ de A :
$$y_B = 2 \times 10^{-3}\cos\left(160\pi t - \frac{\pi}{2} - \frac{2\pi x}{\lambda}\right) = 2 \times 10^{-3}\cos\left(160\pi t - \frac{3\pi}{2}\right)$$
Déphasage : $\Delta\varphi = \varphi_B - \varphi_A = -\dfrac{3\pi}{2} + \dfrac{\pi}{2} = -\pi$ : B vibre en opposition de phase par rapport à A.

À $t = 31{,}25\ \text{ms}$ : $y_B = 2 \times 10^{-3}\cos\left(160\pi \times 31{,}25 \times 10^{-3} - \dfrac{3\pi}{2}\right) = 0$.

**1.3.** À $t = 31{,}25\ \text{ms}$ : $y = a\cos\left(160\pi \times 0{,}03125 - \dfrac{\pi}{2} - \dfrac{2\pi x}{\lambda}\right) = a\cos\left(\dfrac{\pi}{2} - \dfrac{2\pi x}{\lambda}\right)$

| $x$ | $0$ | $\lambda/4$ | $\lambda/2$ | $3\lambda/4$ | $\lambda$ |
|---|---|---|---|---|---|
| $y$ | $0$ | $a$ | $0$ | $-a$ | $0$ |

La distance parcourue par l'onde à cet instant est $x = Ct = 0{,}25\ \text{m} = 2{,}5\lambda$ : la corde a l'aspect d'une sinusoïde de période spatiale $\lambda = 10\ \text{cm}$ et d'amplitude $2\ \text{mm}$ sur $25\ \text{cm}$ à partir de A, le reste de la corde étant encore au repos.

**1.4.** Le phénomène paraît unique et immobile si $N_e = \dfrac{N}{k}$ ($k$ entier).
- $N_e = 160\ \text{Hz}$ ($N = \dfrac{N_e}{2}$) : on observe deux cordes immobiles.
- $N_e = 40\ \text{Hz}$ ($N = 2N_e$) : la corde paraît unique et immobile.
- $N_e = 82\ \text{Hz}$ ($N_e > N$) : la corde paraît en mouvement ralenti dans le sens contraire du mouvement réel.
- $N_e = 79\ \text{Hz}$ ($N_e < N$) : la corde paraît en mouvement ralenti dans le sens réel du mouvement.

**2.1.**
- Si la source $O_1$ agissait seule, l'élongation serait $y_{1M} = a\cos\left(\omega t - \dfrac{2\pi d_1}{\lambda}\right)$.
- Si la source $O_2$ agissait seule, l'élongation serait $y_{2M} = a\cos\left(\omega t + \pi - \dfrac{2\pi d_2}{\lambda}\right)$.
- Comme $O_1$ et $O_2$ agissent ensemble, $y_M = y_{1M} + y_{2M}$ :
$$y_M = 2a\cos\left[\frac{\pi}{\lambda}(d_2 - d_1) - \frac{\pi}{2}\right]\cos\left[\frac{2\pi t}{T} - \frac{\pi}{\lambda}(d_1 + d_2) + \frac{\pi}{2}\right]$$

A.N. : $\lambda = \dfrac{V}{N} = \dfrac{3{,}2}{80} = 0{,}04\ \text{m} = 4\ \text{cm}$ ; avec $d_1 = 4\ \text{cm}$ et $d_2 = 6{,}5\ \text{cm}$ :
$$\frac{\pi}{\lambda}(d_2 - d_1) - \frac{\pi}{2} = \frac{\pi}{8} \quad ; \quad -\frac{\pi}{\lambda}(d_1 + d_2) + \frac{\pi}{2} = -\frac{17\pi}{8} \equiv -\frac{\pi}{8}$$
$$y_M = 4 \times 10^{-3}\cos\frac{\pi}{8}\cos\left(160\pi t - \frac{\pi}{8}\right) \approx 3{,}7 \times 10^{-3}\cos\left(160\pi t - \frac{\pi}{8}\right)$$
M vibre avec la même fréquence que les sources ; il est en retard de phase de $\dfrac{\pi}{8}$ sur $O_1$ : il n'est ni en phase ni en opposition de phase avec $O_1$ et $O_2$.

**2.2.** Les points d'amplitude maximale sont caractérisés par la différence de marche $\delta = d_2 - d_1 = \lambda\left(k + \dfrac{1}{2}\right)$ : ils sont situés sur des hyperboles de foyers $O_1$ et $O_2$.

Le nombre de ces points sur $[O_1O_2]$ : $-d \leq d_2 - d_1 \leq d \Leftrightarrow -\dfrac{d}{\lambda} - \dfrac{1}{2} \leq k \leq \dfrac{d}{\lambda} - \dfrac{1}{2} \Leftrightarrow -2{,}5 \leq k \leq 1{,}5$, donc $k \in \{-2\ ;\ -1\ ;\ 0\ ;\ 1\}$ : il y a 4 points d'amplitude maximale.
""", OND, "fichier", note="Écart corrigé en 2.1 et 2.2 : le fichier calcule avec λ = 1 cm (y_M = 2a cos 160πt, 16 points) ; avec V = 3,2 m/s et N = 80 Hz de l'énoncé, λ = 4 cm, d'où y_M ≈ 3,7.10^-3 cos(160πt − π/8) et 4 points d'amplitude maximale.")


CHECKS = {
    "bac-d-2016-sn-pc-ex1": [
        "close(5*10**-2*40/20, 10**-1)",
        "close(2*Rational(118, 10) - 14 + 1, Rational(106, 10))",
        "close(Rational(18, 10)/(Rational(1, 10)*Rational(4, 10)), 45) and close(14*2 + 17, 45)",
        "close(Rational(1, 10)*40/(2*5*10**-2 + Rational(1, 10)), 20)",
        "abs(N(65*Rational(14, 10)*1000/(100*63)) - Rational(1444, 100)) < 0.005",
    ],
    "bac-d-2016-sn-pc-ex3": [
        "close((40*5*10**-2 - 120*10**-3*10)/(1000*2*4*10**-2), 10**-2)",
        "close(1000*10**-2*4*10**-2*10**-1, 4*10**-2) and close(4*10**-2*40, Rational(16, 10))",
    ],
    "bac-d-2016-sc-pc-ex1": [
        "close((Rational(2, 10) - Rational(1, 10))/10, 10**-2)",
        "abs(N((Rational(15, 100) - Rational(25, 1000))/26) - Rational(48, 10000)) < 0.00001",
        "close(2/Rational(25, 10)*(Rational(2, 10) - Rational(75, 1000)), Rational(1, 10))",
    ],
    "bac-d-2016-sc-pc-ex2": [
        "close(Rational(63, 10)*10**-4*5, Rational(315, 10)*10**-4) and close(Rational(315, 10)*10**-4*24, Rational(756, 10)*10**-3)",
        "close(10**-10*Rational(53, 10)*10**-4/10**-4, Rational(53, 10)*10**-10)",
        "close(Rational(63, 10)*10**-4*20/(2*2*10**-4) - 20, Rational(115, 10))",
    ],
    "bac-d-2016-sc-pc-ex4": [
        "close(Rational(8, 80), Rational(1, 10)) and close(2*pi*Rational(5, 100)/Rational(1, 10), pi)",
        "close(cos(160*pi*Rational(3125, 100000) - 3*pi/2), 0)",
        "close(8*Rational(3125, 100000), Rational(1, 4))",
        "close(pi/Rational(4, 100)*Rational(25, 1000) - pi/2, pi/8)",
        "abs(N(4*10**-3*cos(pi/8)) - Rational(37, 10)*10**-3) < 10**-5",
        "close(Rational(8, 4) - Rational(1, 2), Rational(3, 2))",
    ],
}
