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

from pc_chapitres import AB, CH, CIN, GRAV, IND, LAP, MCU, OND, ORG, RLC  # noqa: E402,F401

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


# ═══════════════════════════════ C 2016 — session normale ═════════════════════
# Fichier PC_C_2016_sn_corrige.pdf : « Correction Bac C 2016 Session normale »
# de deux professeurs, avec barème, sans restriction d'usage → corrigés
# transcrits, erreurs du fichier corrigées et notées.

_add("bac-c-2016-sn-pc-ex1", r"""
**Exercice 1 (3,5pts)**

On considère une solution S d'une amine notée B.

**1.** Ecrire l'équation bilan de la réaction de cette amine B avec l'eau.

**2.** On dose un volume $V_b$=20mL de la solution S à l'aide d'une solution S' d'acide nitrique de concentration molaire volumique $C_a=5.10^{-2}mol/L$.

**2.1.** Ecrire l'équation de la réaction de dosage.

**2.2.** L'équivalence acido-basique est obtenue lorsqu'on verse $V_a$=40mL de la solution S' d'acide nitrique. Calculer la concentration molaire volumique $C_b$ de la solution S.

**2.3.** Sachant que le pH de la solution S vaut 11,8, déterminer le pKa du couple acide-base.

**3.** On obtient 0,4L de la solution S en dissolvant 1,8g de cette amine. Quelle est la masse molaire de l'amine B. Donner les formules semi-développées possibles de B. Préciser leurs classes et leurs noms.

**4.** La solution S' est préparée à partir d'un flacon commercial de 1L d'acide nitrique de densité 1,4 contenant 65% en masse de $HNO_3$. Quelle est la concentration C de cet acide nitrique?

On donne: C=12g/mol; H=1g/mol; O=16g/mol. $ρ_{eau}=1g/cm^3$

""", r"""
**1.** Réaction de l'amine avec l'eau : $B + H_2O \rightleftharpoons BH^+ + OH^-$

**2.1.** Équation de la réaction de dosage : $B + H_3O^+ \rightarrow BH^+ + H_2O$

**2.2.** À l'équivalence : $n_{aE} = n_b \Leftrightarrow C_aV_{aE} = C_bV_b \Rightarrow C_b = \dfrac{C_aV_{aE}}{V_b}$.

Application numérique : $C_b = \dfrac{5 \times 10^{-2} \times 40}{20} = 10^{-1}\ \text{mol/L}$.

**2.3.** Détermination du $pK_A$ d'une base faible : $pH = \dfrac{1}{2}(pK_A + 14 + \log C) \Rightarrow pK_A = 2pH - 14 - \log C$.

Application numérique : $pK_A = 2 \times 11{,}8 - 14 - \log 10^{-1} = 10{,}6$.

**3.** Calcul de la masse molaire : $M = \dfrac{m}{CV} = \dfrac{1{,}8}{0{,}1 \times 0{,}4} \Rightarrow M = 45\ \text{g/mol}$.

Détermination de la formule brute et des formules semi-développées : $M(C_nH_{2n+3}N) = 14n + 17 = 45 \Rightarrow n = 2$. La formule brute de B est $C_2H_7N$.
- $CH_3-CH_2-NH_2$ : éthanamine, amine primaire ;
- $CH_3-NH-CH_3$ : N-méthylméthanamine, amine secondaire.

**4.** Calcul de la concentration : $C = \dfrac{P \cdot d \cdot \rho_{eau}}{100M} = \dfrac{65 \times 1{,}4 \times 1000}{100 \times 63} \approx 14{,}44\ \text{mol/L}$.
""", AB, "fichier", chapitres=[ORG], note="Le fichier écrit Cb = 5.10^-2 × 40/10 ; le volume dosé est Vb = 20 mL, ce qui donne bien 10^-1 mol/L.")

_add("bac-c-2016-sn-pc-ex2", r"""
**Exercice 2 (3,5pts)**

Dans un récipient on introduit 3,6g d'eau pure et 20,4g d'éthanoate de méthyléthyle

On ferme le récipient et on porte le mélange à la température de 100° C.

**1.** Calculer les quantités de matière d'eau et d'ester utilisées.

**2.** La réaction entre l'ester et l'eau conduit à un équilibre chimique.

**2.1.** Ecrire l'équation bilan de la réaction qui se produit entre l'eau et l'ester et nommer les produits obtenus.

**2.2.** L'augmentation de température du mélange chimique favorise-t-elle l'hydrolyse ? L'estérification ? Justifier la réponse.

**3.** A l'équilibre, la masse d'ester présent dans le mélange est de 12,24g. Déterminer :

**3.1.** La composition molaire du mélange à l'équilibre.

**3.2.** La constante d'équilibre K.

**3.3.** Le rendement ρ de la réaction.

**4.** On ajoute au mélange précédent, en état d'équilibre, une masse m d'eau.

**4.1.** Dans quel sens se déplace l'équilibre?

**4.2.** Déterminer m sachant que la nouvelle valeur du rendement est ρ' = 60%

On donne: C=12g/mol; H=1g/mol; O=16g/mol.

""", r"""
**1.** Calcul des quantités : $n_{eau} = \dfrac{3{,}6}{18} = 0{,}2\ \text{mol}$ ; $n_{ester} = \dfrac{20{,}4}{102} = 0{,}2\ \text{mol}$.

**2.1.** Équation de l'hydrolyse :
$$CH_3-COO-CH(CH_3)-CH_3 + H_2O \rightleftharpoons CH_3-COOH + CH_3-CHOH-CH_3$$
Les produits sont l'acide éthanoïque et le propan-2-ol.

**2.2.** L'augmentation de la température ne favorise ni l'hydrolyse ni l'estérification, car les deux réactions sont athermiques : elle permet seulement d'atteindre plus vite l'équilibre.

**3.** $n_{(ester)éq} = \dfrac{12{,}24}{102} = 0{,}12\ \text{mol}$.

**3.1.** Composition du mélange à l'équilibre :

| | Avancement | Ester | Eau | Acide carboxylique | Alcool |
|---|---|---|---|---|---|
| $n_0$ | 0 | $0{,}2$ | $0{,}2$ | 0 | 0 |
| $n_t$ | $x$ | $0{,}2 - x$ | $0{,}2 - x$ | $x$ | $x$ |
| $n_f$ | $x_f = 0{,}08$ | $0{,}12$ | $0{,}12$ | $0{,}08$ | $0{,}08$ |

**3.2.** Constante d'équilibre : $K = \dfrac{(0{,}08)^2}{(0{,}12)^2} = \dfrac{4}{9} \approx 0{,}44$.

**3.3.** Le rendement de la réaction : $\rho = \dfrac{n_{(al)éq}}{n_{(ester)_0}} = \dfrac{0{,}08}{0{,}2} = 0{,}4 \Rightarrow \rho = 40\ \%$.

**4.1.** Si on ajoute au mélange précédent en état d'équilibre une masse d'eau, l'équilibre se déplace dans le sens de l'hydrolyse.

**4.2.** Détermination de la masse d'eau ajoutée : $n_{(al)éq} = \rho' \cdot n_{(ester)_0} = 0{,}6 \times 0{,}2 = 0{,}12\ \text{mol}$. Il reste alors $0{,}08\ \text{mol}$ d'ester et $0{,}08 + n_{eau\,aj}$ mol d'eau :
$$K = \frac{(0{,}12)^2}{0{,}08(0{,}08 + n_{eau\,aj})} = \frac{4}{9} \Rightarrow n_{eau\,aj} = \frac{9(0{,}12)^2}{4(0{,}08)} - 0{,}08 = 0{,}325\ \text{mol}$$
$(m_{eau})_{ajoutée} = 0{,}325 \times 18 \approx 5{,}85\ \text{g}$.
""", ORG, "fichier")

_add("bac-c-2016-sn-pc-ex3", r"""
**Exercice 3 (4,5pts)**

On donne g=10m/s²

On enroule un fil conducteur sur un cadre en carton pour avoir une bobine rectangulaire ayant pour dimensions AE = a = 4cm et AC=b=10cm.

La bobine de masse m= 120 g est constituée de N=1000 spires.

**1.** Cette bobine est suspendue à un ressort, de raideur k = 40 N/m, qui s'allonge de $Δl_0$ = 3 cm.

La bobine est placée dans un champ magnétique uniforme $\vec{B}$, de façon que sa partie horizontale supérieure AE ne baigne pas dans ce champ $\vec{B}$. Lorsqu'on fait passer un courant électrique d'intensité I = 2 A dans les spires, l'allongement du ressort à l'équilibre devient alors Δl = 5 cm (voir figure 1)

*Figure : fig1, bobine AEDC suspendue au ressort, axe OO', champ $\vec{B}$*

On notera par $\vec{F}_{CD}$, $\vec{F}_{AC}$ et $\vec{F}_{DE}$ les forces respectives de Laplace s'exerçant sur les côtés CD, AC et DE de la bobine.

**1.1.** Faire une figure où on représente:

**1.1.1.** Sur l'une des spires le sens du courant parcourant la bobine AEDC. Justifier.

**1.1.2.** Les forces électromagnétiques $\vec{F}_{CD}$, $\vec{F}_{AC}$ et $\vec{F}_{DE}$ exercées sur la bobine parcourue par le courant d'intensité I à l'équilibre.

**1.2.** Écrire la condition d'équilibre de la bobine et établir l'expression de la valeur B du champ magnétique en fonction de k, Δl, m, g, a, I et N. Calculer la valeur B.

**2.** Après avoir coupé le courant, on détache la bobine du ressort et on la fait entrer avec une vitesse constante $\vec{V}$ dans le champ $\vec{B}$ comme le montre la figure2:

A l'instant t=0, le coté ED du cadre pénètre tout juste dans le champ magnétique $\vec{B}$.

*Figure : fig2, cadre entrant avec la vitesse $\vec{V}$ dans la zone de champ $\vec{B}$*

**2.1.** Exprimer à un instant t la surface de la partie immergée de l'une des spires dans le champ en fonction de V, t et b.

**2.2.** Tenant compte de l'orientation choisie, donner l'expression du flux magnétique Φ en fonction de V, t, b, B et N et celle de la f.é.m. induite e en fonction de V, b, B et N.

**2.3.** Lorsque que la bobine est totalement immergée dans le champ $\vec{B}$, on l'immobilise. Puis on la fait tourner au tour d'un axe vertical passant par son milieu avec une vitesse angulaire ω=40rad/s. A une date t quelconque, la bobine a tourné de l'angle θ = ωt.

**2.3.1.** Donner les expressions du flux Φ et de la f.é.m. induite e en fonction de a, b, B, N, ω et t.

**2.3.2.** Calculer les valeurs maximales de Φ et de e.

**2.3.3.** Donner l'allure de la courbe représentative de la fonction e=f(t)

""", r"""
**1.1.1.** L'allongement du ressort augmente : le côté CD est donc soumis à une force $\vec{F}_{CD}$ dirigée vers le bas. Par conséquence, d'après la règle de la main droite, le courant circule de C vers D dans ce côté.

**1.1.2.** Sur la figure : $\vec{F}_{CD}$ verticale vers le bas, appliquée au milieu de CD ; $\vec{F}_{AC}$ et $\vec{F}_{DE}$ horizontales, de sens opposés (vers l'extérieur du cadre), appliquées aux parties de AC et DE plongées dans le champ ; elles se compensent.

**1.2.** Condition d'équilibre : $\sum \vec{F}_{ext} = \vec{0} \Leftrightarrow \vec{F}_{CD} + \vec{F}_{DE} + \vec{F}_{AC} + \vec{T} + \vec{P} = \vec{0}$.

Projetons sur la verticale descendante : $P + F_{CD} - T = 0 \Rightarrow NIaB + mg - k\Delta l = 0$, d'où
$$B = \frac{k\Delta l - mg}{NIa} = \frac{40 \times 5 \times 10^{-2} - 120 \times 10^{-3} \times 10}{1000 \times 2 \times 4 \times 10^{-2}} = 10^{-2}\ \text{T}$$

**2.1.** $S = bx$ ; $x = Vt$ car le mouvement est rectiligne uniforme ($V = cte$), donc $S = bVt$.

**2.2.** $\Phi = NBS\cos\theta$ ; $\theta = 0 \Rightarrow \Phi = NBbVt$ ; $e = -\dfrac{d\Phi}{dt} \Rightarrow e = -NBbV$.

**2.3.1.** $\Phi = NBS\cos\theta$ ; $\theta = \omega t \Rightarrow \Phi = NBab\cos\omega t$ ; $e = -\dfrac{d\Phi}{dt} \Rightarrow e = NBab\omega\sin\omega t$.

**2.3.2.** Valeurs maximales : $\Phi_{max} = NBab = 1000 \times 10^{-2} \times 0{,}04 \times 0{,}1 = 4 \times 10^{-2}\ \text{Wb}$ ; $e_{max} = \Phi_{max}\omega = 4 \times 10^{-2} \times 40 = 1{,}6\ \text{V}$.

**2.3.3.** L'allure de la courbe e = f(t) : $e = NBab\omega\sin\omega t \Rightarrow e = 1{,}6\sin\dfrac{2\pi}{T}t$ (en V), une sinusoïde de période $T = \dfrac{2\pi}{\omega} \approx 0{,}157\ \text{s}$ :

| t (s) | 0 | T/4 | T/2 | 3T/4 | T |
|---|---|---|---|---|---|
| e (V) | 0 | 1,6 | 0 | −1,6 | 0 |
""", LAP, "fichier", chapitres=[IND], note="Les figures (sens du courant et forces en 1.1, courbe e = f(t) en 2.3.3) sont décrites en mots ou par un tableau.")

_add("bac-c-2016-sn-pc-ex4", r"""
**Exercice 4 (4,25pts)**

On considère un solide de masse m=5kg en mouvement sur une piste inclinée d'un angle θ=60° par rapport à la verticale.

Sous l'action d'une force motrice $\vec{F}$ supposée constante et parallèle à la ligne de plus grande pente, le solide quitte la position A avec une vitesse nulle pour atteindre la position B telle que AB =8m avec une vitesse $V_B$.

Le solide est soumis constamment lors de son mouvement sur AC à une force de frottement de module f=5N.

*Figure : piste AC, points A, B, C, origine O, sol (Epp=0), axes x et y*

**1.** En appliquant le théorème de l'énergie cinétique, établir l'expression de l'énergie cinétique $E_C$ en un point d'abscisse x situé entre A et B en fonction de l'abscisse x, des forces F et f, de l'angle θ, de la masse m et de g.

**2.** Le diagramme de la variation de l'énergie cinétique est donné par la courbe $E_C$ = f(x).

*Figure : droite $E_C$(J) en fonction de x(m), passant par (0,4 ; 8)*

**2.1.** Déterminer la valeur de la force motrice F.

**2.2.** Etablir en fonction de x, l'expression de l'énergie potentielle de pesanteur $E_P(x)$ et celle de l'énergie mécanique $E_m(x)$ du solide lorsque ce dernier occupe une position d'abscisse x entre A et B.

**2.3.** Compléter la figure en traçant les diagrammes correspondants à $E_P(x)$ et $E_m(x)$.

**3.** Calculer la valeur de la vitesse au point B.

**4.** Lorsque le solide passe en B la force motrice est supprimée. Il continue alors son mouvement pour atteindre le point C avec une vitesse $V_C$. Montrer que le système {solide + Terre} n'est pas conservatif. En déduire la distance BC si la valeur de la vitesse au point C est $V_C$ =4m/s.

**5.** Arrivé en C, le solide quitte le plan incliné avec la vitesse $\vec{V_C}$.

**5.1.** Représenter le vecteur $\vec{V_C}$ puis établir dans le repère(O, x, y), l'expression de l'équation de la [?] trajectoire du solide si l'origine des instants est l'instant d'arrivée au point C. Conclure.

**5.2.** Le solide S arrive au point I sur le sol. Calculer la valeur de la vitesse $\vec{V_I}$ d'arrivée au point I ainsi que l'angle β qu'elle fait avec l'axe des abscisses.

""", r"""
**1.** Théorème de l'énergie cinétique entre A et le point d'abscisse x : $E_{CX} - E_{CA} = W_{\vec{P}} + W_{\vec{R}_n} + W_{\vec{f}} + W_{\vec{F}}$, avec $E_{CA} = 0$ et $W_{\vec{R}_n} = 0$ :
$$E_C = Fx - fx - mgx\cos\theta \Rightarrow E_C = (F - f - mg\cos\theta)x$$

**2.1.** Graphiquement, $E_C = ax$ avec $a = \dfrac{8 - 0}{0{,}4 - 0} = 20$, soit $E_C = 20x$ (en J).

Par identification : $F - f - mg\cos\theta = 20 \Rightarrow F = 20 + f + mg\cos\theta$ ; Application numérique : $F = 20 + 5 + 5 \times 10 \times 0{,}5 = 50\ \text{N}$.

**2.2.** Expression de $E_P$ et de $E_m$ (le point A est au niveau du sol, où $E_P = 0$) :
- énergie potentielle : $E_P = mgx\cos\theta \Rightarrow E_P = 25x$ (en J) ;
- énergie mécanique : $E_m = E_C + E_P = 20x + 25x \Rightarrow E_m = 45x$ (en J).

**2.3.** Représentation graphique : sur le même repère que $E_C = 20x$, on trace les droites passant par l'origine $E_P = 25x$ (passant par le point $(0{,}4 ;\ 10)$) et $E_m = 45x$ (passant par le point $(0{,}4 ;\ 18)$).

**3.** $E_C = \dfrac{1}{2}mV^2 \Rightarrow V_B = \sqrt{\dfrac{2E_{CB}}{m}}$, avec $E_{CB} = 20 \times 8 = 160\ \text{J}$ ; Application numérique : $V_B = 8\ \text{m/s}$.

**4.** Le système {solide + Terre} n'est pas conservatif, car les forces extérieures qui travaillent ne sont pas toutes conservatives : la force de frottement est une force dissipative, son travail est résistant et l'énergie mécanique diminue.

Théorème de l'énergie cinétique entre B et C : $\dfrac{1}{2}m(V_C^2 - V_B^2) = -mgBC\cos\theta - f \cdot BC$, d'où
$$BC = \frac{m(V_B^2 - V_C^2)}{2(mg\cos\theta + f)} = \frac{5 \times (64 - 16)}{2 \times (25 + 5)} = 4\ \text{m}$$

**5.1.** À $t = 0$ : $x_C = 0$ ; $y_C = -AC\cos\theta = -12 \times 0{,}5 = -6\ \text{m}$ (axe Oy orienté vers le bas, O au sol à la verticale de C) ; $V_{Cx} = V_C\sin\theta \approx 3{,}46\ \text{m/s}$ ; $V_{Cy} = -V_C\cos\theta = -2\ \text{m/s}$. Le vecteur $\vec{V}_C$ est dirigé suivant la piste, vers le haut, faisant l'angle θ avec la verticale.

R.F.D. : $\sum \vec{F}_{ext} = m\vec{a} \Rightarrow \vec{P} = m\vec{a}$.
- Projetons sur Ox : $ma_x = 0$ ; $m \neq 0 \Rightarrow a_x = 0$ : mouvement rectiligne uniforme, d'équation $x = V_{Cx}t \Rightarrow x = 3{,}46t$ ;
- Projetons sur Oy : $ma_y = mg \Rightarrow a_y = g = cte$ : mouvement rectiligne uniformément varié, d'équation $y = \dfrac{1}{2}gt^2 + V_{Cy}t + y_C \Rightarrow y = 5t^2 - 2t - 6$.

$t = \dfrac{x}{3{,}46} \Rightarrow y \approx 0{,}42x^2 - 0{,}58x - 6$ : la trajectoire est parabolique.

**5.2.** Théorème de l'énergie cinétique entre C et I (chute de 6 m) : $V_I = \sqrt{V_C^2 + 2gh} = \sqrt{4^2 + 2 \times 10 \times 6} \approx 11{,}7\ \text{m/s}$.

$\cos\beta = \dfrac{V_x}{V_I} = \dfrac{3{,}46}{11{,}66} \approx 0{,}297 \Rightarrow \beta \approx 72{,}7°$.
""", CH, "fichier", chapitres=[MCU], note="Le fichier prend une hauteur de chute de 6,3 m (au lieu de yC = −6 m qu'il a lui-même calculé) et trouve VI = 11,9 m/s, puis écrit cos β = 0,221 (pour 3,46/11,9 = 0,291) et β = 73° ; avec h = 6 m, VI ≈ 11,7 m/s et β ≈ 72,7°. Le tracé des diagrammes (2.3) est décrit en mots.")

_add("bac-c-2016-sn-pc-ex5", r"""
**Exercice 5 (4,25pt)**

On dispose de 3 dipôles : un condensateur de capacité C, une bobine d'inductance L et de résistance interne r et un résistor de résistance R.

**1.** On réalise le circuit de la fig1 comprenant la bobine et le résistor en série alimentés par un générateur de tension continue constante. L'intensité du courant est I=61,8mA et la tension aux bornes du générateur U=6V. Calculer la résistance totale R' du circuit.

*Figure : fig1, générateur E=6V, résistor R et bobine (L, r) en série*

**2.** Le circuit contenant les 3 dipôles est alimenté par un générateur BF qui délivre entre ses bornes une tension sinusoïdale.

Un oscilloscope bicourbe est branché comme l'indique la figure 2 et permet de suivre les variations des deux tensions.

*Figure : fig2, oscilloscope, courbes $C_1$ et $C_2$, balayage $2.10^{-3}$ s/Div, sensibilités 2V/div, circuit GBF, R, C, (L, r), voies A et B*

*D'après l'oscillogramme :* une courbe d'amplitude $3$ div et une courbe d'amplitude $4{,}5$ div ; une période occupe $10$ div ; la courbe de plus petite amplitude est en avance d'une division sur l'autre (lectures du corrigé).

**2.1.** Quelle tension observe-t-on sur chaque voie ? Justifier. Préciser la valeur maximale pour chaque tension.

**2.2.** Quelle est la période T des tensions visualisées.

**2.3.1.** Quelle est des deux tensions celle qui est en avance de phase sur l'autre ? Déterminer le déphase Δφ de l'intensité i par rapport à la tension d'alimentation u. En déduire la valeur du facteur de puissance.

**2.3.2.** Déterminer la valeur efficace de l'intensité du courant puis déduire les valeurs de R et r.

**2.4.** Sur le document de la fig3 on donne la construction de Fresnel incomplète relative aux impédances.

$Z_b$ désigne l'impédance de la bobine. La mesure des longueurs des vecteurs représentant r et $Z_b$ donne r→1,8cm et $Z_b$→3,6cm.

*Figure : fig3, construction de Fresnel incomplète : vecteurs R et r alignés, vecteur Lω*

**2.4.1.** Compléter la construction de Fresnel.

**2.4.2.** En déduire les valeurs de Z[?], de L et de C.

""", r"""
**1.** Calcul de R' : $R' = \dfrac{U}{I} = \dfrac{6}{61{,}8 \times 10^{-3}} \Rightarrow R' \approx 97\ \Omega$.

**2.1.** La masse est commune au résistor et au générateur. Donc on observe sur :
- la voie A : la tension aux bornes du résistor $U_R$ ;
- la voie B : la tension aux bornes du générateur $U_G$.

$U_{Rmax} = 3 \times 2 = 6\ \text{V}$ ; $U_{Gmax} = 4{,}5 \times 2 = 9\ \text{V}$.

**2.2.** La période : $T = 10 \times 2 \times 10^{-3} = 20 \times 10^{-3}\ \text{s}$, $T = 20\ \text{ms}$.

**2.3.1.** La tension $U_R$ (image de i) est en avance sur $U_G$.

Le déphasage est $\Delta\varphi = \omega\Delta t = \dfrac{2\pi}{T} \cdot \dfrac{T}{10} = \dfrac{\pi}{5}$ ; i est en avance de $\dfrac{\pi}{5}$ sur u.

Facteur de puissance : $\cos\varphi = \cos\dfrac{\pi}{5} \approx 0{,}81$.

**2.3.2.** Valeur de l'intensité efficace : $\cos\varphi = \dfrac{R'}{Z}$ avec $Z = \dfrac{U_{Gmax}}{I_{max}}$, donc $\cos\varphi = \dfrac{R'I_{max}}{U_{Gmax}} \Rightarrow I_{max} = \dfrac{U_{Gmax}\cos\varphi}{R'}$ et
$$I_{eff} = \frac{I_{max}}{\sqrt{2}} = \frac{U_{Gmax}\cos\varphi}{R'\sqrt{2}} = \frac{9 \times 0{,}81}{97\sqrt{2}} \approx 53\ \text{mA}$$
Valeurs de R et r : $U_{Rm} = RI_{max} \Rightarrow R = \dfrac{U_{Rm}}{I_{max}} = \dfrac{6}{0{,}053\sqrt{2}} \approx 80\ \Omega$ ; $r = R' - R \approx 97 - 80 = 17\ \Omega$.

**2.4.1.** Construction de Fresnel : à partir de O, on porte R puis r sur l'axe des phases (de A à A') ; de A', on porte verticalement vers le haut $L\omega$ (jusqu'à B), puis verticalement vers le bas $\dfrac{1}{C\omega}$ (jusqu'à C). Le vecteur AB représente $Z_b$ et le vecteur OC l'impédance totale.

**2.4.2.** Déduction des valeurs, graphiquement : r est représenté par 1,8 cm et $Z_b$ par 3,6 cm, donc $Z_b = \dfrac{17 \times 3{,}6}{1{,}8} \Rightarrow Z_b = 34\ \Omega$.

$BA' = \sqrt{AB^2 - AA'^2} = \sqrt{3{,}6^2 - 1{,}8^2} \approx 3{,}12\ \text{cm}$ ; $L\omega$ est représenté par 3,12 cm, donc $L\omega = \dfrac{17 \times 3{,}12}{1{,}8}$ et $L = \dfrac{17 \times 3{,}12}{1{,}8 \times 100\pi} \approx 93{,}8\ \text{mH}$.

$\tan\dfrac{\pi}{5} = \dfrac{\frac{1}{C\omega} - L\omega}{R'} \Rightarrow C = \dfrac{1}{L\omega^2 + \omega R'\tan\frac{\pi}{5}} \approx 32\ \mu\text{F}$.
""", RLC, "fichier", note="L'énoncé de 2.4.2 porte un caractère illisible (Z[?]) ; le corrigé calcule Zb. La construction de Fresnel est décrite en mots.")


# ═══════════════════════════════ C 2016 — session complémentaire ══════════════
# Fichier PC_C_2016_sc_corrige.pdf : « Correction Bac C 2016 Session
# complémentaire », sans restriction d'usage → corrigés transcrits ; une erreur
# du fichier (ex4 2.2) corrigée et notée.

_add("bac-c-2016-sc-pc-ex1", r"""
**Exercice 1 (3,5pts)**

**1.** L'eau oxygénée $H_2O_2$ peut oxyder lentement les ions iodure $I^-$ en milieu acide. Les couples redox mis en jeux sont : $H_2O_2/H_2O$ et $I_2/I^-$

**1.1.** Ecrire les deux demi-équations relatives à l'oxydation de $I^-$ et à la réduction de $H_2O_2$. En déduire l'équation bilan de la réaction.

**1.2.** La quantité du diiode formé à un instant t peut être déterminée à l'aide d'un dosage. En effet $I_2$ peut être réduit par l'ion thiosulfate $S_2O_3^{2-}$ pour régénérer de nouveau $I^-$. Les couples redox mis en jeux sont $S_4O_6^{2-}/S_2O_3^{2-}$ et $I_2/I^-$. Etablir l'équation bilan de la réaction en passant par les demi-équations relatives à l'oxydation et à la réduction.

**2.** On prépare un mélange réactionnel comprenant de l'acide sulfurique, de l'iodure de potassium en excès et $n_0$=0,2mol d'eau oxygénée. A l'aide du dosage de la quantité de diiode formée à différents instants t par une solution de thiosulfate de potassium $K_2S_2O_3$ de concentration C=2,5mol/L, il a été possible de tracer la courbe représentant les variations du nombre de mole de $H_2O_2$ restant en fonction du temps (voir figure). Déduire de la courbe:

*Figure : courbe $n_{H_2O_2}$ (en mol) en fonction de t(min), graduations 0,1 et 0,2 mol ; 4, 8, 12, 16, 20, 24 min, avec une tangente tracée*

*D'après la courbe :* $n_{H_2O_2} = 0{,}2\ \text{mol}$ à $t = 0$ ; $0{,}1\ \text{mol}$ à $t = 10\ \text{min}$ ; $0{,}075\ \text{mol}$ à $t = 24\ \text{min}$ ; la tangente tracée au point d'abscisse $t = 10\ \text{min}$ a pour coefficient directeur $-5 \times 10^{-3}\ \text{mol/min}$ (lectures du corrigé).

**2.1.** La vitesse moyenne de disparition de $H_2O_2$ entre les instants $t_1$=0min et $t_2$=10min.

**2.2.** La vitesse instantanée de disparition de $H_2O_2$ à $t_2$; en déduire la vitesse instantanée de disparition de l'ion $I^-$ à cet instant

**2.3.** Le volume de la solution de thiosulfate de potassium nécessaire pour doser la quantité de diiode formé à l'instant t=24min.

""", r"""
**1.1.** Les deux demi-équations et l'équation-bilan :
- oxydation de $I^-$ : $2I^- \rightarrow I_2 + 2e^-$ ;
- réduction de $H_2O_2$ : $H_2O_2 + 2H^+ + 2e^- \rightarrow 2H_2O$ ;
- équation-bilan : $2I^- + H_2O_2 + 2H_3O^+ \rightarrow I_2 + 4H_2O$.

**1.2.** Les deux demi-équations et l'équation-bilan :
- oxydation de $S_2O_3^{2-}$ : $2S_2O_3^{2-} \rightarrow S_4O_6^{2-} + 2e^-$ ;
- réduction de $I_2$ : $I_2 + 2e^- \rightarrow 2I^-$ ;
- équation-bilan : $2S_2O_3^{2-} + I_2 \rightarrow S_4O_6^{2-} + 2I^-$.

**2.1.** Déduction de la vitesse moyenne : $V_{moy}(H_2O_2) = -\dfrac{\Delta n}{\Delta t} = -\dfrac{0{,}1 - 0{,}2}{10 - 0} = 10^{-2}\ \text{mol/min}$.

**2.2.** Déduction de la vitesse instantanée (opposé du coefficient directeur de la tangente en $t_2$) : $V_t(H_2O_2) = -\dfrac{dn}{dt} = 5 \times 10^{-3}\ \text{mol/min}$.

D'après l'équation : $V_t(I^-) = 2V_t(H_2O_2) = 10 \times 10^{-3}\ \text{mol/min}$.

**2.3.** Déduction du volume de thiosulfate à $t = 24\ \text{min}$ : à $t = 24\ \text{min}$, $n(H_2O_2)_r = 0{,}075\ \text{mol}$.

D'après les équations : $2n(H_2O_2)_d = n(S_2O_3^{2-}) \Rightarrow 2(n(H_2O_2)_0 - n(H_2O_2)_r) = CV$, d'où
$$V = \frac{2(0{,}2 - 0{,}075)}{2{,}5} = 0{,}1\ \text{L} \Rightarrow V(S_2O_3^{2-}) = 100\ \text{mL}$$
""", CIN, "fichier")

_add("bac-c-2016-sc-pc-ex2", r"""
**Exercice 2 (3,5pts)**

**1.** On dispose de deux monoalcools saturés (A) et (B) de même masse molaire 74 $g.mol^{-1}$.

Déterminer la formule brute des alcools (A) et (B).

**2.** Par oxydation ménagée, l'alcool (A) donne un produit $(A_1)$ et l'alcool (B) donne un produit $(B_1)$.

Les composés $(A_1)$ et $(B_1)$ donnent un précipité jaune avec la 2,4 dinitrophénylhydrazine. Seul le composé $(A_1)$ réagit avec le réactif de Schiff. Déterminer les classes des alcools (A) et (B).

**3.** Ecrire les formules semi-développées possibles pour ces alcools et donner leurs noms.

**4.** En déduire les formules semi-développées possibles des composés $(A_1)$ et $(B_1)$ et donner leurs noms.

**5.** La déshydratation intramoléculaire de l'alcool (A) conduit au but-1-ène.

**5.1.** Ecrire l'équation de la réaction de déshydratation et identifier l'alcool (A).

**5.2.** Ecrire la formule semi-développée et le nom de l'alcool (C) isomère de (A) et qui résiste à l'oxydation ménagée. On donne: M(O) =16 $g.mol^{-1}$; M(H) = 1$g.mol^{-1}$ ; M(C) =12$g.mol^{-1}$.

""", r"""
**1.** Détermination de la formule brute des alcools : $M(C_nH_{2n+2}O) = 74 \Rightarrow 14n + 18 = 74 \Rightarrow n = 4$, formule brute $C_4H_{10}O$.

**2.** $A_1$ et $B_1$ donnent un précipité jaune avec la DNPH : ce sont des composés carbonylés. Seul $A_1$ réagit avec le réactif de Schiff : $A_1$ est un aldéhyde et $B_1$ une cétone. Donc A est un alcool primaire et B un alcool secondaire.

**3.** A (deux isomères possibles) : $CH_3-CH_2-CH_2-CH_2OH$, butan-1-ol ; $CH_3-CH(CH_3)-CH_2OH$, 2-méthylpropan-1-ol.

B : $CH_3-CH_2-CHOH-CH_3$, butan-2-ol.

**4.** $A_1$ : $CH_3-CH_2-CH_2-CHO$, butanal ; ou $CH_3-CH(CH_3)-CHO$, méthylpropanal.

$B_1$ : $CH_3-CH_2-CO-CH_3$, butanone.

**5.1.** Déshydratation intramoléculaire : $CH_3-CH_2-CH_2-CH_2OH \rightarrow CH_3-CH_2-CH=CH_2 + H_2O$. L'alcool A est le butan-1-ol ; on obtient le but-1-ène.

**5.2.** C est un alcool tertiaire : $(CH_3)_3C-OH$, 2-méthylpropan-2-ol.
""", ORG, "fichier")

_add("bac-c-2016-sc-pc-ex3", r"""
**Exercice 3 (4pts)**

On considère le mouvement de la Terre autour du Soleil dans le référentiel héliocentrique considéré comme galiléen. On suppose que la trajectoire est circulaire, de rayon r = 1,5. $10^{11}$ m.

On néglige l'action de tout autre astre et on s'aidera du schéma suivant :

*Figure : Soleil, Terre et vecteur unitaire $\vec{u}$ dirigé de la Terre vers le Soleil*

**1.** Donner les caractéristiques de la force subie par la Terre et la représenter.

**2.** Appliquer la R.F.D à la Terre et montrer que son mouvement est uniforme.

**3.** En déduire l'expression du vecteur accélération de la terre en fonction de la constante de gravitation universelle G, de la masse du Soleil $M_s$ du rayon r de la trajectoire et du vecteur unitaire $\vec{u}$ ; le représenter sans considération d'échelle sur le schéma.

**4.** Quelle relation peut-on alors écrire entre l'accélération a et la vitesse V du centre d'inertie de la Terre?

**5.** Donner l'expression de la vitesse V en fonction de la constante de gravitation universelle G, la masse du Soleil $M_s$ et le rayon r de la trajectoire. Calculer la valeur de cette vitesse.

**6.** Donner l'expression de la période de rotation T de la Terre autour du Soleil en fonction de la vitesse V et du rayon r de sa trajectoire. Montrer alors qu'on peut écrire que $T=2πr\sqrt{\dfrac{r}{GM_S}}$, puis calculer sa valeur.

On donne :G=6,67.$10^{-11}$ S.I $M_S$=2.$10^{30}$kg

""", r"""
**1.** Représentation et caractéristiques de $\vec{F}$ :
- point d'application : centre de la Terre ;
- direction : la normale (la droite Terre-Soleil) ;
- sens : centripète (vers le Soleil) ;
- norme : $F = G\dfrac{m_TM_S}{r^2}$.

**2.** R.F.D. : $\sum \vec{F}_{ex} = m\vec{a}$. Projetons suivant la tangente : $ma_T = 0$ ; $m \neq 0 \Rightarrow a_T = 0 \Rightarrow V = cte$ : mouvement uniforme.

**3.** Comme $a_T = 0$, $\vec{a} = \vec{a}_n \Rightarrow \vec{a} = \dfrac{GM_S}{r^2}\vec{u}$ ; il est représenté au centre de la Terre, dirigé vers le Soleil.

**4.** Relation entre a et V : $a_n = \dfrac{V^2}{r}$.

**5.** De (3) et (4) : $\dfrac{V^2}{r} = \dfrac{GM_S}{r^2} \Rightarrow V = \sqrt{\dfrac{GM_S}{r}}$ ; A.N. : $V = \sqrt{\dfrac{6{,}67 \times 10^{-11} \times 2 \times 10^{30}}{1{,}5 \times 10^{11}}} \approx 3 \times 10^4\ \text{m/s}$.

**6.** $T = \dfrac{2\pi}{\omega}$ avec $\omega = \dfrac{V}{r}$ et $V = \sqrt{\dfrac{GM_S}{r}}$ :
$$T = \frac{2\pi r}{V} = 2\pi r\sqrt{\frac{r}{GM_S}} \Leftrightarrow T = 2\pi\sqrt{\frac{r^3}{GM_S}} \ (\text{relation de Kepler})$$
A.N. : $T \approx 3{,}16 \times 10^7\ \text{s}$.
""", GRAV, "fichier", note="Les représentations demandées (force, accélération) sont décrites en mots.")

_add("bac-c-2016-sc-pc-ex4", r"""
**Exercice 4 (4pts)**

**1.** Une lame vibrante porte une pointe dont l'extrémité A est animée d'un mouvement rectiligne sinusoïdale de fréquence N=80Hz et d'amplitude a= 2mm.

**1.1.** En prenant pour origine des dates l'instant où A passe par sa position d'équilibre dans le sens positif : donner l'expression de son élongation en fonction du temps.

**1.2.** L'extrémité A de la pointe est liée à une corde élastique à qui elle imprime des vibrations transversales. La célérité de propagation le long de la corde est C=8m/s.

Donner l'expression de l'élongation d'un point B situé à 5cm de A. Quel est l'état vibratoire de B par rapport à A ? Calculer l'élongation de B à l'instant t=31,25ms.

**1.3.** Quel est l'aspect de la corde à cet instant t?

**2.** On considère maintenant deux lames vibrantes portant respectivement deux pointes dont les extrémités $O_1$ et $O_2$ sont distantes de d=8cm et produisent à la surface de l'eau, des perturbations sinusoïdales de même amplitude a=2mm et de même fréquence 80Hz. La célérité des ondes à la surface de l'eau est V=3,2m/s.

On donne $y_{O1}$= acosωt et $y_{O2}$=acos(ωt+π)

**2.1.** Etablir l'équation horaire du mouvement d'un point M de la surface de l'eau situé à $d_1$ de $O_1$ et à $d_2$ de $O_2$. Faire l'application numérique pour $d_1$=4cm et $d_2$=6cm.

Comparer le mouvement de M à ceux de $O_1$ et de $O_2$.

**2.2.** Quelle est le lieu des points d'amplitude maximale? Déterminer sur le segment $[O_1,O_2]$ le nombre ces points.

""", r"""
**1.1.** $y_A = a\cos(\omega t + \varphi)$ ; à $t = 0$, $y = 0 \Rightarrow a\cos\varphi = 0$ ; comme $a \neq 0$, $\cos\varphi = 0 \Leftrightarrow \varphi = \pm\dfrac{\pi}{2}\ \text{rad}$.

Comme $V > 0$, $\varphi = -\dfrac{\pi}{2}\ \text{rad}$. Donc : $y_A = 2 \times 10^{-3}\cos\left(160\pi t - \dfrac{\pi}{2}\right)$ (en m).

**1.2.** $y_B = 2 \times 10^{-3}\cos\left(160\pi t - \dfrac{\pi}{2} - \dfrac{2\pi x}{\lambda}\right)$, avec $\lambda = \dfrac{C}{N} = \dfrac{8}{80} \Rightarrow \lambda = 10\ \text{cm}$.
- $y_B = 2 \times 10^{-3}\cos\left(160\pi t - \dfrac{3\pi}{2}\right)$ (pour $t \geq \dfrac{x}{C} = 6{,}25\ \text{ms}$) ;
- $\Delta\varphi = |\varphi_2 - \varphi_1| = \left|-\dfrac{3\pi}{2} + \dfrac{\pi}{2}\right| = \pi$ : A et B vibrent en opposition de phase ;
- élongation de B à $t = 31{,}25\ \text{ms}$ : $y_B = 2 \times 10^{-3}\cos\left(160\pi \times 31{,}25 \times 10^{-3} - \dfrac{3\pi}{2}\right) = 0$.

**1.3.** L'aspect à $t = 31{,}25\ \text{ms}$ : $y = a\cos\left(\omega t - \dfrac{\pi}{2} - \dfrac{2\pi x}{\lambda}\right) = a\sin\dfrac{2\pi x}{\lambda}$.

On a : $n = \dfrac{t}{T} = Nt = 80 \times 31{,}25 \times 10^{-3} = 2{,}5$ : l'onde a parcouru $2{,}5\lambda = 25\ \text{cm}$. La corde a l'aspect d'une sinusoïde $y = a\sin\dfrac{2\pi x}{\lambda}$ entre $x = 0$ et $x = 2{,}5\lambda$ ; au-delà, elle est au repos.

**2.1.** On calcule d'abord : $\lambda = \dfrac{V}{N} = \dfrac{3{,}2}{80} \Rightarrow \lambda = 4\ \text{cm}$.
$$y_1 = a\cos\left(\omega t - \frac{2\pi d_1}{\lambda}\right) \quad \text{et} \quad y_2 = a\cos\left(\omega t + \pi - \frac{2\pi d_2}{\lambda}\right)$$
$y_M = y_1 + y_2 = a\left\{\cos\left(\omega t - \dfrac{2\pi d_1}{\lambda}\right) + \cos\left(\omega t + \pi - \dfrac{2\pi d_2}{\lambda}\right)\right\}$.

On a : $\cos p + \cos q = 2\cos\dfrac{p - q}{2}\cos\dfrac{p + q}{2}$, d'où
$$y_M = 2a\cos\left(\frac{\pi}{\lambda}(d_2 - d_1) - \frac{\pi}{2}\right)\cos\left(\omega t - \frac{\pi}{\lambda}(d_2 + d_1) + \frac{\pi}{2}\right)$$
Avec $d_1 = 4\ \text{cm}$ et $d_2 = 6\ \text{cm}$ : $y_M = 4 \times 10^{-3}\cos 0 \cdot \cos(\omega t - 2\pi)$, soit $y_M = 4 \times 10^{-3}\cos(\omega t - 2\pi)$ (en m).

$\Delta\varphi = |\varphi_M - \varphi_{O1}| = |-2\pi - 0| = 2\pi$ : M et $O_1$ vibrent en phase.

$\Delta\varphi = |\varphi_M - \varphi_{O2}| = |-2\pi - \pi| = 3\pi$ : M et $O_2$ vibrent en opposition de phase.

**2.2.** Les points d'amplitude maximale vérifient $\left|\cos\left(\dfrac{\pi}{\lambda}(d_2 - d_1) - \dfrac{\pi}{2}\right)\right| = 1$, soit
$$\frac{\pi}{\lambda}(d_2 - d_1) - \frac{\pi}{2} = k\pi \Rightarrow d_2 - d_1 = \left(k + \frac{1}{2}\right)\lambda$$
Leur lieu est une famille d'hyperboles de foyers $O_1$ et $O_2$ (la médiatrice de $O_1O_2$, où $d_2 - d_1 = 0$, est une ligne d'amplitude nulle, car les sources sont en opposition de phase).

Sur le segment $[O_1O_2]$ : $-d < d_2 - d_1 < d \Rightarrow -\dfrac{d}{\lambda} < k + \dfrac{1}{2} < \dfrac{d}{\lambda} \Rightarrow -2{,}5 < k < 1{,}5$, soit $k \in \{-2 ; -1 ; 0 ; 1\}$ : quatre points.
""", OND, "fichier", note="En 2.2, le fichier écrit d2 − d1 = kλ et trouve cinq points ; c'est la condition pour des sources en phase. Ici les sources sont en opposition de phase (yO2 = a cos(ωt + π)), et son propre résultat de 2.1 (amplitude maximale en M, où d2 − d1 = λ/2) le montre : la condition est d2 − d1 = (k + 1/2)λ, d'où quatre points. L'aspect de la corde (1.3) est décrit en mots.")

_add("bac-c-2016-sc-pc-ex5", r"""
**Exercice 5 (5pts)**

Le potassium naturel est un mélange de deux isotopes: $^{39}K$ et $^{A}K$.

Un échantillon de potassium est vaporisé et ionisé. Les ions $^{39}K^+$ et $^{A}K^+$ ainsi produits sont accélérés, sous vide entre C et O dans la zone ② par un champ électrique $\vec{E}$ uniforme. Ils entrent en suite dans une chambre ③ de déviation où règne un champ magnétique $\vec{B}$.

Un écran luminescent permet de repérer l'impact des ions.

*Figure : chambre d'ionisation ①, chambre d'accélération ② entre C et O avec le point P, chambre de déviation ③ avec le point N, champ $\vec{B}$, impacts I et I'*

Les masses des ions $^{39}K^+$ et $^{A}K^+$ sont respectivement m = 39 u et m'=A.u avec u= 1,67.$10^{-27}$ kg et la charge élémentaire e = 1,6 .$10^{-19}$ C.

Le poids d'un ion est négligeable devant la force électrique et la force magnétique.

**1.** Dans la chambre d'accélération ② où règne le champ électrique uniforme $\vec{E}$, les ions pénètrent en C avec une vitesse pratiquement nulle et ressortent en O avec une vitesse colinéaire à $\overrightarrow{CO}$.

**1.1.** Représenter en P la force électrique exercée sur un ion se trouvant en P. En déduire le sens du champ électrique $\vec{E}$ ainsi que le signe de la tension $U=U_{CO}=V_C - V_O$

**1.2.** Justifier sans calcul numérique

• Les deux types d'ions sont-ils soumis à la même force électrique ?

• Les deux types d'ions subissent-ils la même accélération ?

• Les deux types d'ions ont-ils la même énergie cinétique à leur passage en O?

• Les deux types d'ions ont-ils la même vitesse à leur passage en O ?

**1.3.** Etablir l'expression de la vitesse V des ions $^{39}K^+$ à leur passage en O en fonction de e, U et u.

En déduire sans nouveau calcul l'expression de la vitesse V' des ions $^{A}K^+$ à leur passage en O en fonction de e, U, A et u.

**2.** Les ions issus de O pénètrent dans la chambre ③ où ils décrivent des trajectoires circulaires.

**2.1.** En un point N de l'une des trajectoires, représenter le vecteur vitesse d'un ion ainsi que la force magnétique $\vec{F}_m$ exercée sur cet ion. En déduire le sens de $\vec{B}$ (compléter la figure).

**2.2.** Montrer que les ions sont animés de mouvement uniforme. Représenter le vecteur accélération en N.

**2.3.** Montrer que le rayon de la trajectoire des ions $^{39}K^+$ a pour expression $r=\dfrac{1}{B}\sqrt{\dfrac{78uU}{e}}$

En déduire l'expression du rayon r' de la trajectoire des isotopes $^{A}K^+$.

**2.4.** Calculer numériquement la distance D entre O et le point d'impact des ions $^{39}K^+$ dans le cas où $U = 10^3$ V et B =0, 1T.

**3.** Sur l'écran luminescent on observe deux taches I et I'. La tache I correspond à l'isotope $^{39}K^+$.

**3.1.** L'isotope $^{A}K^+$ est-il plus lourd ou plus léger que l'isotope $^{39}K^+$? Justifier.

**3.2.** Exprimer IO et I'O en fonction des rayons des trajectoires et montrer que $\dfrac{I'O}{IO}=\sqrt{\dfrac{A}{39}}$

**3.3.** On ajuste les valeurs de U et B de telle sorte que IO=60cm et I'I=1,5cm. Déduire la valeur de A.

""", r"""
**1.1.** Représentation : l'ion se déplace de C vers O, donc $\vec{F}$ est dirigée de C vers O. Comme $q > 0$, $\vec{F}$ et $\vec{E}$ ont le même sens : $\vec{E}$ est dirigé de C vers O. Donc $V_C > V_O$ et $U = V_C - V_O > 0$.

**1.2.** Les deux types d'ions :
- sont soumis à la même force électrique, car celle-ci ne dépend que de q et de E : $F = eE$ ;
- ne subissent pas la même accélération, parce qu'ils ont des masses différentes : $a = \dfrac{eE}{m}$ ;
- ont la même énergie cinétique à leur passage en O, car $\Delta E_c = E_{cO} = eU$ ;
- n'ont pas la même vitesse, parce qu'ils ont des masses différentes (et donc des accélérations différentes).

**1.3.** Théorème de l'énergie cinétique entre C et O : $E_{cO} - E_{cC} = eU \Rightarrow V = \sqrt{\dfrac{2eU}{m}} \Leftrightarrow V = \sqrt{\dfrac{2eU}{39u}}$.

Déduction : $V' = \sqrt{\dfrac{2eU}{Au}}$.

**2.1.** En N, $\vec{V}$ est tangent à la trajectoire et $\vec{F}_m$ est dirigée vers le centre de la trajectoire. D'après la règle de la main droite, $\vec{B}$ est sortant (perpendiculaire au plan de la figure, vers l'avant).

**2.2.** R.F.D. : $\sum \vec{F}_{ex} = m\vec{a} \Rightarrow \vec{F} = m\vec{a}$. Projetons suivant la tangente : $ma_T = 0$ ; $m \neq 0 \Rightarrow a_T = 0 \Rightarrow V = cte$ : mouvement uniforme. Le vecteur accélération en N est dirigé vers le centre de la trajectoire (centripète).

**2.3.** Projetons suivant la normale : $ma_n = F \Rightarrow a_n = \dfrac{eVB}{m} \Rightarrow \dfrac{V^2}{r} = \dfrac{eVB}{39u} \Rightarrow r = \dfrac{39u}{eB}V$ avec $V = \sqrt{\dfrac{2eU}{39u}}$, donc
$$r = \frac{39u}{eB}\sqrt{\frac{2eU}{39u}} \Rightarrow r = \frac{1}{B}\sqrt{\frac{78uU}{e}}$$
Déduction : $r' = \dfrac{1}{B}\sqrt{\dfrac{2AuU}{e}}$.

**2.4.** $D = OI = 2r = \dfrac{2}{B}\sqrt{\dfrac{78uU}{e}} = \dfrac{2}{0{,}1}\sqrt{\dfrac{78 \times 1{,}67 \times 10^{-27} \times 10^3}{1{,}6 \times 10^{-19}}} \approx 0{,}57\ \text{m} = 57\ \text{cm}$.

**3.1.** La tache I' est plus loin de O que I : $r' > r \Rightarrow \dfrac{1}{B}\sqrt{\dfrac{2m'U}{e}} > \dfrac{1}{B}\sqrt{\dfrac{2mU}{e}} \Rightarrow m' > m$ ; donc l'isotope $^AK^+$ est plus lourd que l'isotope $^{39}K^+$ (la distance est proportionnelle à la racine carrée de la masse).

**3.2.** $OI = 2r = \dfrac{2}{B}\sqrt{\dfrac{78uU}{e}}$ ; $OI' = 2r' = \dfrac{2}{B}\sqrt{\dfrac{2AuU}{e}}$, d'où
$$\frac{OI'}{OI} = \frac{2}{B}\sqrt{\frac{2AuU}{e}} \times \frac{B}{2}\sqrt{\frac{e}{78uU}} \Rightarrow \frac{OI'}{OI} = \sqrt{\frac{A}{39}}$$

**3.3.** $OI' = OI + I'I = 61{,}5\ \text{cm}$ ; $A = 39\left(\dfrac{OI'}{OI}\right)^2 = 39\left(\dfrac{61{,}5}{60}\right)^2 \Rightarrow A = 41$.
""", MCU, "fichier", chapitres=[LAP], note="Le fichier écrit « r = 57 cm » ; c'est la distance D = OI = 2r qui vaut 57 cm. Les représentations demandées sont décrites en mots ; le sens de B est celui du schéma du fichier.")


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
    "bac-c-2016-sn-pc-ex1": [
        "close(5*10**-2*40/20, Rational(1, 10)) and close(2*Rational(118, 10) - 14 - log(Rational(1, 10), 10), Rational(106, 10)) and close(Rational(18, 10)/(Rational(1, 10)*Rational(4, 10)), 45)",
        "close((45 - 17)/14, 2) and abs(N(65*Rational(14, 10)*1000/(100*63)) - Rational(1444, 100)) < 0.005",
    ],
    "bac-c-2016-sn-pc-ex2": [
        "close(Rational(36, 10)/18, Rational(2, 10)) and close(Rational(204, 10)/102, Rational(2, 10)) and close(Rational(1224, 100)/102, Rational(12, 100)) and close(Rational(8, 100)**2/Rational(12, 100)**2, Rational(4, 9))",
        "close(9*Rational(12, 100)**2/(4*Rational(8, 100)) - Rational(8, 100), Rational(325, 1000)) and close(Rational(325, 1000)*18, Rational(585, 100))",
    ],
    "bac-c-2016-sn-pc-ex3": [
        "close((40*5*10**-2 - 120*10**-3*10)/(1000*2*4*10**-2), 10**-2) and close(1000*10**-2*Rational(4, 100)*Rational(1, 10), 4*10**-2) and close(4*10**-2*40, Rational(16, 10))",
    ],
    "bac-c-2016-sn-pc-ex4": [
        "close(8/Rational(4, 10), 20) and close(20 + 5 + 5*10*Rational(1, 2), 50) and close(sqrt(2*20*8/5), 8) and close(5*(64 - 16)/(2*(25 + 5)), 4)",
        "abs(N(4*sin(pi/3)) - Rational(346, 100)) < 0.005 and abs(N(5/(4*sin(pi/3))**2) - Rational(42, 100)) < 0.005 and abs(N(sqrt(16 + 120)) - Rational(117, 10)) < 0.05 and abs(N(acos(4*sin(pi/3)/sqrt(136))*180/pi) - Rational(727, 10)) < 0.05",
    ],
    "bac-c-2016-sn-pc-ex5": [
        "abs(N(6/(Rational(618, 10)*10**-3)) - 97) < 0.2 and close(3*2, 6) and close(Rational(45, 10)*2, 9) and close(10*2*10**-3, 2*10**-2) and abs(N(cos(pi/5)) - Rational(81, 100)) < 0.005",
        "abs(N(9*cos(pi/5)/(97*sqrt(2))) - Rational(53, 1000)) < 0.001 and abs(N(6/(9*cos(pi/5)/97)) - 80) < 0.5 and close(17*Rational(36, 10)/Rational(18, 10), 34)",
        "abs(N(17*sqrt(Rational(36, 10)**2 - Rational(18, 10)**2)/(Rational(18, 10)*100*pi)) - Rational(938, 10000)) < 0.0005 and abs(N(1/(100*pi*(17*sqrt(Rational(36, 10)**2 - Rational(18, 10)**2)/Rational(18, 10) + 97*tan(pi/5)))) - 32*10**-6) < 10**-6",
    ],
    "bac-c-2016-sc-pc-ex1": [
        "close(-(Rational(1, 10) - Rational(2, 10))/10, 10**-2) and close(2*5*10**-3, 10**-2) and close(2*(Rational(2, 10) - Rational(75, 1000))/Rational(25, 10), Rational(1, 10))",
    ],
    "bac-c-2016-sc-pc-ex2": [
        "close((74 - 18)/14, 4)",
    ],
    "bac-c-2016-sc-pc-ex3": [
        "abs(N(sqrt(Rational(667, 100)*10**-11*2*10**30/(Rational(15, 10)*10**11))) - 3*10**4) < 300 and abs(N(2*pi*sqrt((Rational(15, 10)*10**11)**3/(Rational(667, 100)*10**-11*2*10**30))) - Rational(316, 100)*10**7) < 10**5",
    ],
    "bac-c-2016-sc-pc-ex4": [
        "close(Rational(8, 80), Rational(1, 10)) and abs(N(cos(160*pi*Rational(3125, 100000) - 3*pi/2))) < 10**-9 and close(80*Rational(3125, 100000), Rational(25, 10)) and close(Rational(32, 10)/80, Rational(4, 100))",
        "close(pi/Rational(4, 100)*Rational(2, 100) - pi/2, 0) and close(Rational(8, 4) + Rational(1, 2), Rational(5, 2))",
    ],
    "bac-c-2016-sc-pc-ex5": [
        "abs(N(2/Rational(1, 10)*sqrt(78*Rational(167, 100)*10**-27*10**3/(Rational(16, 10)*10**-19))) - Rational(57, 100)) < 0.005 and abs(N(39*(Rational(615, 10)/60)**2) - 41) < 0.05",
    ],
}
