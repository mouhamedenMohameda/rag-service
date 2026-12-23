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

from pc_chapitres import AB, IND, LAP, ORG  # noqa: E402,F401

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
}
