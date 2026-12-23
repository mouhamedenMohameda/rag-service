"""Physique-chimie — corrigés des épreuves de 2014 dont l'énoncé est vérifié
dans content/pc_sujets (le corrigé remplace alors le renvoi « tombé au bac »).

Énoncés : repris tels quels de content/pc_sujets/PC_<série>_2014_<session>.md
(vérifiés contre le PDF du sujet).

Corrigés, selon le fichier PC_<série>_2014_<session>_corrige.pdf servi par le site :
- fichier sans restriction d'usage : corrigé transcrit (``source="fichier"``) ;
  une partie absente est rédigée et marquée « *Complément BacUp (non officiel).* » ;
- fichier dont l'auteur interdit la modification ou l'usage commercial, ou pas de
  fichier : corrigé rédigé par BacUp selon les habitudes des correcteurs
  mauritaniens (``source="bacup"``, marqué « *Corrigé BacUp (non officiel).* ») ;
  le fichier ne sert qu'à vérifier les résultats, ses écarts vont dans ``note``.
Chaque application numérique est refaite dans CHECKS (fin de fichier).

Chargement (après simulation) :
    python scripts/load_enonces.py pc_corriges_2014 --apply
    python scripts/load_corrections.py pc_corriges_2014 --apply
"""

from pc_chapitres import AB, CH, CIN, IND, LAP, MCU, OND, OPT, ORG, RLC  # noqa: E402,F401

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


# ═══════════════════════════════ D 2014 — session normale ═════════════════════
# Fichier PC_D_2014_sn_corrige.pdf : « Solution » des Annales 2005-2014 de l'IPN
# (www.ipn.mr), sans mention de restriction → corrigés transcrits.

_add("bac-d-2014-sn-pc-ex1", r"""
**Exercice 1**

Une amine a pour formule brute $C_nH_{2n+3}N$.

**1.** On considère une amine dont la composition centésimale en masse montre qu'elle contient 31,11% d'azote.

**1.1.** Calculer la masse molaire moléculaire et déterminer la formule brute de cette amine.

**1.2.** Donner les différents isomères correspondant à cette formule brute. Préciser leurs classes et leurs noms.

**2.** A 25°C, on considère une solution S de concentration C d'un isomère de cette amine correspondant à une amine primaire de formule $R-NH_2$. Cette solution S est préparée par dilution d'un volume $V_o$ =10 mL d'une solution $S_0$ de concentration $C_0$ en lui ajoutant un volume $V_e$ = 90mL d'eau pure.

**2.1.** Etablir la relation entre C, $C_0$, $V_0$ et $V_e$.

**2.2.** Quelle est l'équation-bilan de la réaction de cette amine avec l'eau ?

**2.3.** Sachant que $\dfrac{[RNH_2]}{[RNH_3^+]} = \dfrac{C}{[OH^-]}$ montrer que pKa = 2pH - 14 - logC

**2.4.** En présence du Vert de Bromocrésol, on verse progressivement une solution d'acide chlorhydrique de concentration molaire $C_a = 2.10^{-2} mol.L^{-1}$ sur un volume $V_b$ = 5 mL de la solution S. On suit l'évolution du pH du mélange au cours de l'addition de l'acide.

Une brutale chute du pH et un changement de la couleur correspondant à l'équivalence sont observés lorsqu'on verse un volume Va = 20 mL.

**2.4.1.** Quel est le pH de la solution acide.

**2.4.2.** Ecrire l'équation-bilan de la réaction du dosage. Calculer la concentration molaire C de la solution S et en déduire la valeur de $C_0$.

**2.4.3.** Qu'est ce qu'un indicateur coloré convenable ? Sachant que le domaine de virage du Vert de Bromocrésol est [3,8 ; 5,4] , que peut-on dire du pH à l'équivalence?

**3.** On recommence l'expérience avec un volume de l'amine double du premier volume $V_b$, sur lequel on verse le même volume Va d'acide. On obtient ainsi un mélange S' dont la mesure du pH donne 10,8.

**3.1.** Calculer les quantités initiales $n_a$ d'acide et $n_b$ d'amine dans le mélange S'? Les comparer.

**3.2.** Quelle solution particulière constitue alors S'?

**3.3.** En déduire la valeur du pKa du couple correspondant à l'amine $R-NH_2$.

On donne: M(N)=14g /mol ; M(C)= 12g/mol ; M(H)=1g/mol
""", r"""
**1.1.** $\dfrac{14}{\%N} = \dfrac{M}{100} \Rightarrow M = \dfrac{1400}{31{,}11} = 45\ \text{g/mol}$. Formule générale de l'amine $C_nH_{2n+3}N$, donc $12n + 2n + 3 + 14 = 45 \Rightarrow n = 2$. D'où la formule brute de l'amine : $C_2H_7N$.

**1.2.**
- $CH_3-CH_2-NH_2$ : éthanamine (amine primaire) ;
- $CH_3-NH-CH_3$ : N-méthylméthanamine (amine secondaire).

**2.1.** La dilution conserve la quantité d'amine : $n_0 = n \Rightarrow C_0V_0 = C(V_0 + V_e)$.

**2.2.** $RNH_2 + H_2O \rightleftharpoons RNH_3^+ + OH^-$

**2.3.** $pH = pK_a + \log\dfrac{[RNH_2]}{[RNH_3^+]} \Rightarrow pH = pK_a + \log\dfrac{C}{[OH^-]}$

$pH = pK_a + \log C - \log[OH^-] \Rightarrow pH = pK_a + \log C - \log\dfrac{10^{-14}}{[H_3O^+]}$

$pH = pK_a + \log C + 14 + \log[H_3O^+] \Rightarrow pH = pK_a + \log C + 14 - pH$

D'où : $pK_a = 2pH - 14 - \log C$.

**2.4.1.** $pH = -\log C_a = -\log(2 \times 10^{-2}) \approx 1{,}7$

**2.4.2.** $H_3O^+ + RNH_2 \rightleftharpoons RNH_3^+ + H_2O$. À l'équivalence :
$$C_aV_a = CV_b \Rightarrow C = \frac{C_aV_a}{V_b} = \frac{2 \times 10^{-2} \times 20}{5} = 8 \times 10^{-2}\ \text{mol/L}$$
Or $C_0 = \dfrac{C(V_0 + V_e)}{V_0} = \dfrac{8 \times 10^{-2} \times (10 + 90)}{10} = 8 \times 10^{-1}\ \text{mol/L}$.

**2.4.3.** Un indicateur est convenable si sa zone de virage renferme le $pH_E$. On peut dire que $3{,}8 \leq pH_E \leq 5{,}4$.

**3.1.** $n_a = C_aV_a = 2 \times 10^{-2} \times 20 \times 10^{-3} = 4 \times 10^{-4}\ \text{mol}$ et $n_b = CV'_b = 8 \times 10^{-2} \times 10 \times 10^{-3} = 8 \times 10^{-4}\ \text{mol}$. Donc $n_a = \dfrac{n_b}{2}$.

**3.2.** La solution S' est une solution tampon (demi-équivalence).

**3.3.** $pH = pK_a = 10{,}8$
""", AB, "fichier", chapitres=[ORG])

_add("bac-d-2014-sn-pc-ex2", r"""
**Exercice 2 (4pt)**

Dans un ballon de verre on introduit 9,2g d'acide méthanoïque et 12g de propan-2-ol.

On ferme le ballon et on le porte à une température de 373° C.

**1.** Calculer les quantités de matière initiales de l'acide et de l'alcool.

**2.** La réaction entre l'acide méthanoïque et le propan-2-ol conduit à un équilibre chimique.

**2.1.** Ecrire l'équation bilan de la réaction qui se produit et nommer le produit organique obtenu.

**2.2.** L'augmentation de température favorise-t-elle l'estérification ? Justifier.

**3.** A l'équilibre, la masse d'acide présent dans le mélange est de 3,68g. Déterminer :

**3.1.** La composition molaire du mélange à l'équilibre.

**3.2.** La constante d'équilibre K.

**4.** On ajoute au mélange précédent, en état d'équilibre, 4,6g d'acide méthanoïque et 6g de propan-2-ol.

**4.1.** Dans quel sens se déplace l'équilibre?

**4.2.** Déterminer la nouvelle composition du mélange à l'équilibre.

**4.3.** Quel est l'intérêt de remplacer l'acide méthanoïque par l'anhydride de méthanoyle pour réaliser cette réaction ?

**5.** On donne la courbe d'estérification ci-contre représentant en moles la quantité d'ester formé en fonction du temps.

*Figure : courbe $n_E$(mol) en fonction de t(min), de 0 à 110 min, graduation 0,04 mol, avec une tangente*

*D'après la courbe :* $n_E$ (mol) en fonction de $t$ (min), graduation $0{,}04\ \text{mol}$ ; la courbe croît depuis l'origine et atteint un palier vers $0{,}12\ \text{mol}$ à partir de $60\ \text{min}$ ; la tangente tracée vers $t = 20\ \text{min}$ coupe l'axe des ordonnées vers $0{,}05\ \text{mol}$ et passe par environ $0{,}145\ \text{mol}$ à $40\ \text{min}$ ; on lit $n_E \approx 0{,}08\ \text{mol}$ à $10\ \text{min}$ et $0{,}12\ \text{mol}$ à $40\ \text{min}$ (lecture approchée).

**5.1.** Définir la vitesse instantanée de formation de l'ester et déterminer sa valeur à t=20 min.

**5.2.** Définir la vitesse moyenne de formation de l'ester et déterminer sa valeur entre les instants $t_1$ =10 min et $t_2$ =40min. On donne: M(O)=16g /mol ; M(C)= 12g/mol ; M(H)=1g/mol
""", r"""
**1.** $n_{ac}^0 = \dfrac{m_{ac}}{M_{ac}} = \dfrac{9{,}2}{46} = 0{,}2\ \text{mol}$ et $n_{al}^0 = \dfrac{m_{al}}{M_{al}} = \dfrac{12}{60} = 0{,}2\ \text{mol}$.

**2.1.** $HCOOH + CH_3CHOHCH_3 \rightleftharpoons HCOOCH(CH_3)CH_3 + H_2O$

$HCOOCH(CH_3)CH_3$ : méthanoate de 1-méthyléthyle.

**2.2.** L'augmentation de la température ne favorise pas l'estérification, car la réaction est athermique (elle n'est qu'accélérée).

**3.1.** Composition du mélange à l'équilibre :
- $n_{ac}^{eq} = \dfrac{m_{ac}}{M_{ac}} = \dfrac{3{,}68}{46} = 0{,}08\ \text{mol}$ ;
- $n_{est}^{eq} = 0{,}2 - 0{,}08 = 0{,}12\ \text{mol}$ ;
- $n_{eau}^{eq} = 0{,}12\ \text{mol}$ ;
- $n_{al}^{eq} = 0{,}08\ \text{mol}$.

**3.2.** $K = \dfrac{n_{est}^{eq}\,n_{eau}^{eq}}{n_{ac}^{eq}\,n_{al}^{eq}} = \dfrac{(0{,}12)^2}{(0{,}08)^2} = 2{,}25$

**4.1.** $HCOOH + CH_3CHOHCH_3 \underset{(2)}{\overset{(1)}{\rightleftharpoons}} HCOOCH(CH_3)CH_3 + H_2O$ : l'ajout de réactifs déplace l'équilibre dans le sens (1), celui de l'estérification.

**4.2.** On ajoute $\dfrac{4{,}6}{46} = 0{,}1\ \text{mol}$ d'acide et $\dfrac{6}{60} = 0{,}1\ \text{mol}$ d'alcool :

| | acide | alcool | ester | eau |
|---|---|---|---|---|
| $t = 0$ | $0{,}18$ | $0{,}18$ | $0{,}12$ | $0{,}12$ |
| $t_{éq}$ | $0{,}18 - x$ | $0{,}18 - x$ | $0{,}12 + x$ | $0{,}12 + x$ |

$K = \dfrac{(0{,}12 + x)^2}{(0{,}18 - x)^2}$ avec $K = 2{,}25$, ce qui conduit à l'équation $1{,}25x^2 - 1{,}05x + 0{,}0585 = 0$, qui admet comme solutions :
$$x_1 = \frac{1{,}05 + 0{,}9}{2 \times 1{,}25} = 0{,}78\ \text{mol (à rejeter)} \qquad x_2 = \frac{1{,}05 - 0{,}9}{2 \times 1{,}25} = 0{,}06\ \text{mol}$$
D'où la composition finale du mélange : $n_{ac}^{eq} = 0{,}12\ \text{mol}$ ; $n_{est}^{eq} = 0{,}18\ \text{mol}$ ; $n_{eau}^{eq} = 0{,}18\ \text{mol}$ ; $n_{al}^{eq} = 0{,}12\ \text{mol}$.

**4.3.** L'intérêt est de rendre la réaction totale et plus rapide.

**5.1.** $v = \dfrac{dn_E}{dt}$ : elle correspond à la valeur du coefficient directeur de la tangente à la courbe à l'instant considéré. Avec les points A ($0$ ; $0{,}05$) et B ($40$ ; $0{,}145$) de la tangente à $t = 20\ \text{min}$ :
$$v = \frac{0{,}145 - 0{,}05}{40 - 0} \approx 2{,}4 \times 10^{-3}\ \text{mol/min}$$

**5.2.** $v_m = \dfrac{\Delta n_E}{\Delta t}$ : elle correspond à la valeur du coefficient directeur de la sécante à la courbe aux instants considérés.
$$v_m = \frac{n_2 - n_1}{t_2 - t_1} = \frac{0{,}12 - 0{,}08}{40 - 10} \approx 1{,}3 \times 10^{-3}\ \text{mol/min}$$
""", ORG, "fichier", chapitres=[CIN], note="Écart corrigé en 5 : le fichier lit 1,04 et 1,02 mol (vitesses 2,5.10^-2 et 3,2.10^-2 mol/min), incompatibles avec le palier de 0,12 mol de la courbe ; valeurs recalculées par lecture de la courbe.")

_add("bac-d-2014-sn-pc-ex3", r"""
**Exercice 3**

On néglige les forces de frottement et le champ magnétique terrestre. L'induction électromagnétique est également négligée sauf dans la question 3.3.

Deux rails conducteurs sont disposés parallèlement suivant la ligne de plus grande pente d'un plan incliné d'un angle θ sur l'horizontale. Ils sont distants de l; leurs extrémités supérieures sont reliées entre elles par un générateur G, un rhéostat Rh et un interrupteur K. Une barre MN conductrice est posée perpendiculairement sur les deux rails précédents. Le contact électrique se fait en M et N. On crée dans la région où se trouvent les rails et la barre MN un champ magnétique uniforme $\vec{B}$ qui reste toujours perpendiculaire au plan des rails (fig1).

*Figure : fig1, rails inclinés de θ, barre MN, générateur G, interrupteur K, rhéostat Rh ; vue de droite de la barre MN*

On ferme l'interrupteur K, un courant d'intensité I circule alors dans le montage.

**1.** Représenter les forces exercées sur la barre MN pour qu'elle soit en équilibre (On utilisera la vue de droite). Déduire le sens de $\vec{B}$.

**2.** La barre MN a une masse m =20 g et pour qu'elle soit en équilibre il faut que l'intensité du courant soit égale à $I_1$=10 A. Exprimer la norme de $\vec{B}$ en fonction de $I_1$, l, m, g et θ pour que la barre reste en équilibre. Calculer B. On donne : θ= 30 ° g=10 N/kg et l=0,05 m.

**2.** Les deux rails sont maintenant dans un plan horizontal. La barre est reliée à un ressort (R) de constante de raideur K (voir figure2). Pour la même intensité B précédente, on fait varier l'intensité I du courant en utilisant le rhéostat et on mesure l'allongement x du ressort à l'équilibre. On trace alors la courbe x=f(I). (Voir la courbe).

*Figure : fig2, barre reliée à un ressort ; courbe x(mm) en fonction de I(A), droite passant par l'origine*

*D'après la courbe :* $x$ (mm) en fonction de $I$ (A) : droite passant par l'origine et par le point ($2{,}5\ \text{A}$ ; $5\ \text{mm}$).

**3.1.** Déterminer l'équation de la droite x=f(I).

**3.2.** Etablir l'expression de x en fonction de K, l, I et B. Déduire la valeur de la constante de raideur K.

**3.3.** On remplace dans la figure 2 le générateur par un conducteur ohmique et on supprime le ressort et le rhéostat. Le dispositif est totalement plongé dans le champ magnétique dont le vecteur reste perpendiculaire aux rails. On déplace la tige de la gauche vers la droite sur les rails avec une vitesse constante V=5m/s tout en restant perpendiculaire aux rails.

**3.3.1.** Indiquer sur un schéma, en le justifiant, le sens du courant induit qui traverse la tige et calculer sa valeur si la résistance totale du circuit est R = 0,2 Ω.

**3.3.2.** Déterminer les caractéristiques de la force électromagnétique qui s'exerce sur la tige.
""", r"""
**1.** La barre est soumise à son poids $\vec{P}$, à la réaction $\vec{R}$ des rails (perpendiculaire aux rails, sans frottement) et à la force de Laplace $\vec{F}$. Pour l'équilibre, $\vec{F}$ doit être parallèle aux rails et dirigée vers le haut de la ligne de plus grande pente ; le sens de $\vec{B}$ (perpendiculaire au plan des rails) s'en déduit par la règle de la main droite, connaissant le sens du courant dans MN.

**2.** À l'équilibre : $\sum \vec{F}_{app} = \vec{0} \Rightarrow \vec{P} + \vec{R} + \vec{F} = \vec{0}$ (1).

Projection de (1) sur l'axe $x'x$ parallèle aux rails : $mg\sin\theta - F = 0 \Rightarrow mg\sin\theta = I_1lB$, donc
$$B = \frac{mg\sin\theta}{I_1l} \quad ; \quad B = \frac{20 \times 10^{-3} \times 10 \times \sin 30°}{10 \times 0{,}05} = 0{,}2\ \text{T}$$

**3.1.** La courbe est une droite passant par l'origine : $x = aI$ avec $a = \dfrac{(5 - 0) \times 10^{-3}}{2{,}5 - 0} = 2 \times 10^{-3}\ \text{m/A}$, d'où $x = 2 \times 10^{-3}\,I$.

**3.2.** À l'équilibre : $\vec{P} + \vec{F} + \vec{T} + \vec{R} = \vec{0}$ (1). Projection sur $x'x$ : $-T + F = 0 \Rightarrow -Kx + IlB = 0$, donc $x = \dfrac{lB}{K}I$.

Par identification : $\dfrac{lB}{K} = a \Rightarrow K = \dfrac{lB}{a}$ ; A.N. : $K = \dfrac{0{,}05 \times 0{,}2}{2 \times 10^{-3}} = 5\ \text{N/m}$.

**3.3.1.** Le flux à travers le circuit diminue ($\varphi \searrow$) : d'après la loi de Lenz, le champ induit $\vec{B}_i$ et $\vec{B}$ sont de même sens, d'où le sens de $i$ en appliquant la règle de la main droite (voir le schéma).
$$i = \frac{Blv}{R} = \frac{0{,}2 \times 0{,}05 \times 5}{0{,}2} = 0{,}25\ \text{A}$$

**3.3.2.** Caractéristiques de $\vec{F}_i$ :
- origine : milieu de MN ;
- direction : horizontale (parallèle aux rails) ;
- sens : opposé à $\vec{v}$ ;
- norme : $F_i = ilB = 0{,}25 \times 0{,}05 \times 0{,}2 = 2{,}5 \times 10^{-3}\ \text{N}$.
""", IND, "fichier", chapitres=[LAP], note="Le sens de B et celui du courant induit, donnés sur les schémas du fichier, sont décrits en mots.")

_add("bac-d-2014-sn-pc-ex4", r"""
**Exercice 4**

Une lame d'acier est au repos en position verticale. Ses vibrations sont entretenues par un électroaimant alimenté en courant alternatif sinusoïdal de pulsation ω = 200π rd/s Son extrémité libre A décrit pratiquement un segment de droite horizontal de longueur 2a = 4cm.

*Figure : lame verticale d'extrémité A*

**1.** Déterminer l'équation horaire du mouvement de A, sachant qu'à t=0, A passe par sa position maximale ($y_A$=a).

**2.** Une corde élastique simple et fine est placée verticalement et son extrémité S est reliée en A à la lame. L'extrémité inférieure de la corde supporte une masse que l'on plonge dans un liquide. (Voir fig).

*Figure : lame, corde verticale fixée en A et S, masse plongée dans un liquide*

**2.1.** Quel est le rôle du liquide?

**2.2.** La corde éclairée par un stroboscope de même fréquence que la lame N= 100Hz a l'aspect d'une sinusoïde de période spatiale λ =10cm.

En déduire la célérité des ondes qui se propagent le long de la corde.

**3.** On considère le point M de la corde situé à 12,5cm de la source S.

**3.1.** Calculer le temps mis par l'onde pour atteindre le point M.

**3.2.** Déterminer l'équation du mouvement du point M.

**3.3.** Représenter dans le même repère les diagrammes de temps respectifs des points S et M. En déduire comment ils vibrent l'un par rapport à l'autre.
""", r"""
**1.** $y_A = a\cos(\omega t + \varphi)$ avec $a = 2 \times 10^{-2}\ \text{m}$ ; à $t = 0$, $a\cos\varphi = a \Rightarrow \cos\varphi = 1$, donc $\varphi = 0$ :
$$y_A = 2 \times 10^{-2}\cos(200\pi t)$$

**2.1.** Le liquide empêche la réflexion des ondes.

**2.2.** $\lambda = \dfrac{C}{N} \Rightarrow C = \lambda N = 0{,}1 \times 100 = 10\ \text{m/s}$.

**3.1.** $\theta = \dfrac{x}{C} = \dfrac{12{,}5 \times 10^{-2}}{10} = 0{,}0125\ \text{s} = \dfrac{5T}{4}$ (avec $T = 0{,}01\ \text{s}$).

**3.2.** Pour $t \geq \theta$ : $y_M = a\cos\left(\omega t - \dfrac{2\pi x}{\lambda}\right) \Rightarrow y_M = 2 \times 10^{-2}\cos\left(200\pi t - \dfrac{2\pi \times 12{,}5}{10}\right)$
$$y_M = 2 \times 10^{-2}\cos\left(200\pi t - \frac{\pi}{2}\right)$$

**3.3.** $y_S = 2 \times 10^{-2}\cos(200\pi t)$ :

| $t$ | $0$ | $T/4$ | $T/2$ | $3T/4$ | $T$ |
|---|---|---|---|---|---|
| $y_S$ (m) | $2 \times 10^{-2}$ | $0$ | $-2 \times 10^{-2}$ | $0$ | $2 \times 10^{-2}$ |

$y_M = 2 \times 10^{-2}\cos\left(200\pi t - \dfrac{\pi}{2}\right)$, à partir de $t = \theta = \dfrac{5T}{4}$ :

| $t$ | $5T/4$ | $3T/2$ | $7T/4$ | $2T$ | $9T/4$ |
|---|---|---|---|---|---|
| $y_M$ (m) | $2 \times 10^{-2}$ | $0$ | $-2 \times 10^{-2}$ | $0$ | $2 \times 10^{-2}$ |

Les deux diagrammes sont des sinusoïdes de même amplitude et de même période, décalées d'un quart de période : M vibre en quadrature retard de phase par rapport à S.
""", OND, "fichier", note="Les diagrammes, tracés dans le fichier, sont décrits par leurs tableaux de valeurs.")


# ═══════════════════════════════ D 2014 — session complémentaire ═══════════════
# Fichier PC_D_2014_sc_corrige.pdf : « Solution » des Annales 2005-2014 de l'IPN,
# sans mention de restriction → corrigés transcrits.

_add("bac-d-2014-sc-pc-ex1", r"""
**Exercice 1**

**1.** Les ions peroxodisulfate $S_2O_8^{2-}$ oxydent lentement les ions iodures $I^-$. Etablir l'équation de cette réaction.

On donne $E_{I_2/I^-}$ = 0,54V et $E_{S_2O_8^{2-}/SO_4^{2-}}$ = 2V

**2.** A la date t=0 et à une température constante, on mélange, un volume $V_1$=50mL d'une solution $S_1$ de peroxodisulfate d'ammonium $(NH_4)_2S_2O_8$ de concentration molaire $C_1=5.10^{-2}$mol/L et un volume $V_2$=50mL d'une solution $S_2$ d'iodure de potassium KI de concentration molaire $C_2=16.10^{-2}$mol/L.

A une date t, on prélève du mélange réactionnel un volume V=10mL qu'on lui ajoute de l'eau glacée et on dose la quantité de diiode $I_2$ formée par une solution de thiosulfate de sodium $Na_2S_2O_3$ selon la réaction rapide d'équation : $2S_2O_3^{2-} + I_2 \rightarrow S_4O_6^{2-} + 2I^-$

**2.1.** Calculer les concentrations molaires initiales $[S_2O_8^{2-}]_0$ des ions peroxodisulfate et $[I^-]_0$ des ions iodures dans le mélange réactionnel.

**2.2.** Préciser en le justifiant le réactif limitant.

**3.** Les résultats du dosage ont permis de tracer la courbe régissant les variations de la concentration des ions iodures au cours du temps.

*Figure : courbe $[I^-]$(mol/L) en fonction de t(min), de 0 à 80 min, graduation 0,01, avec une tangente*

*D'après la courbe :* $[I^-]$ (mol/L) en fonction de $t$ (min), graduation $0{,}01\ \text{mol/L}$ ; la courbe décroît depuis $[I^-]_0$ et atteint un palier à $3 \times 10^{-2}\ \text{mol/L}$ à partir de $40\ \text{min}$ ; la tangente tracée à $t = 15\ \text{min}$ passe par les points A ($0$ ; $5{,}9 \times 10^{-2}$) et B ($40\ \text{min}$ ; $1 \times 10^{-2}$) (lecture approchée).

**3.1.** Déterminer la concentration restante $[I^-]_r$ des ions iodures.

**3.2.** Définir la vitesse instantanée de disparition des ions iodures. Déterminer graphiquement sa valeur à la date t=15min. En déduire la vitesse de formation du diiode à cette date.

**4.** On refait l'expérience précédente avec une solution d'iodure de potassium de même volume $V_2$=50mL mais de concentration molaire $C'_2=18.10^{-2}$mol/L. Représenter sur le même graphe l'allure des courbes donnant les variations des concentrations des ions iodures au cours du temps dans les deux expériences. Indiquer clairement les valeurs respectives $[I^-]_{01}$ et $[I^-]_{02}$ des concentrations initiales et les valeurs $[I^-]_{r1}$ et $[I^-]_{r2}$ des concentrations restantes pour les deux expériences 1 et 2.
""", r"""
**1.** Couple $S_2O_8^{2-}/SO_4^{2-}$ : $S_2O_8^{2-} + 2e^- \rightarrow 2SO_4^{2-}$ ; couple $I_2/I^-$ : $2I^- \rightarrow I_2 + 2e^-$.

L'équation bilan est : $S_2O_8^{2-} + 2I^- \rightarrow 2SO_4^{2-} + I_2$

**2.1.** $[S_2O_8^{2-}]_0 = \dfrac{C_1V_1}{V_S} = \dfrac{5 \times 10^{-2} \times 50}{100} = 2{,}5 \times 10^{-2}\ \text{mol/L}$ ; $[I^-]_0 = \dfrac{C_2V_2}{V_S} = \dfrac{16 \times 10^{-2} \times 50}{100} = 8 \times 10^{-2}\ \text{mol/L}$.

**2.2.** $[S_2O_8^{2-}]_0 < \dfrac{[I^-]_0}{2}$ : $S_2O_8^{2-}$ est le réactif limitant.

**3.1.** $[I^-]_r = [I^-]_0 - [I^-]_d$, or $[I^-]_d = 2[S_2O_8^{2-}]_0 = 5 \times 10^{-2}\ \text{mol/L}$. Donc $[I^-]_r = 3 \times 10^{-2}\ \text{mol/L}$ (valeur du palier de la courbe).

**3.2.** $v = -\dfrac{d[I^-]}{dt}$ : elle correspond à l'opposé de la valeur du coefficient directeur de la tangente à la courbe à l'instant considéré. Avec A ($0$ ; $5{,}9 \times 10^{-2}$) et B ($40$ ; $1 \times 10^{-2}$) :
$$v = -\frac{1 \times 10^{-2} - 5{,}9 \times 10^{-2}}{40 - 0} = 1{,}22 \times 10^{-3}\ \text{mol.L}^{-1}.\text{min}^{-1}$$
D'après l'équation bilan : $\dfrac{v_{I^-}}{2} = \dfrac{v_{I_2}}{1} \Rightarrow v_{I_2} = 6{,}1 \times 10^{-4}\ \text{mol.L}^{-1}.\text{min}^{-1}$.

**4.** Expérience 1 : $[I^-]_{01} = 8 \times 10^{-2}\ \text{mol/L}$ et $[I^-]_{r1} = 3 \times 10^{-2}\ \text{mol/L}$.

Expérience 2 : $[I^-]_{02} = \dfrac{C'_2V_2}{V_S} = \dfrac{18 \times 10^{-2} \times 50}{100} = 9 \times 10^{-2}\ \text{mol/L}$ et $[I^-]_{r2} = [I^-]_{02} - 2[S_2O_8^{2-}]_0 = 9 \times 10^{-2} - 5 \times 10^{-2} = 4 \times 10^{-2}\ \text{mol/L}$.

Allure : deux courbes décroissantes ; celle de l'expérience 2 part de $9 \times 10^{-2}$ et tend vers $4 \times 10^{-2}\ \text{mol/L}$, au-dessus de celle de l'expérience 1, qui part de $8 \times 10^{-2}$ et tend vers $3 \times 10^{-2}\ \text{mol/L}$.
""", CIN, "fichier")

_add("bac-d-2014-sc-pc-ex2", r"""
**Exercice 2**

**1.** On considère les composés suivants :

A: éthanol; B: butan-2-ol; C: acide éthanoïque ; D: propanal; E: éthylamine ; F: N-éthylpropanamide; G : éthanoate d'éthyle

**1.1.** Donner les formules semi-développées de ces composés.

**1.2.** Préciser les deux composés dont la réaction permet d'obtenir G. Ecrire l'équation de cette réaction.

**1.3.** Quel composé H faut-il faire réagir avec le composé E pour obtenir F et de l'eau ? préciser la fonction de H et de F.

**2.** Etude du composé B:

**2.1.** On considère un alcène dont l'hydratation donne uniquement le composé B. donner la formule semi-développée de cet alcène ainsi que son nom.

**2.2.** Cet alcène possède deux configurations différentes. Représenter et nommer ces deux stéréoisomères.

**2.3.** L'oxydation ménagée avec du dichromate de potassium $(Cr_2O_7^{2-} + 2K^+)$ du composé B conduit à un composé organique unique X, qui donne un précipité jaune avec la 2,4-dinitrophénylhydrazine (DNPH) mais ne réagit pas avec le réactif de Schiff.

**2.3.1.** Identifier le composé X en donnant sa formule semi-développée et son nom.

**2.3.2.** Ecrire les équations électroniques correspondantes en déduire l'équation bilan.
""", r"""
**1.1.**
- A : $CH_3CH_2OH$ ; B : $CH_3CHOHCH_2CH_3$ ; C : $CH_3COOH$ ; D : $CH_3CH_2CHO$ ;
- E : $CH_3CH_2NH_2$ ; F : $CH_3CH_2CONHCH_2CH_3$ ; G : $CH_3COOCH_2CH_3$.

**1.2.** Les deux composés sont A et C :
$$CH_3COOH + CH_3CH_2OH \rightleftharpoons CH_3COOCH_2CH_3 + H_2O$$

**1.3.** H : $CH_3CH_2COOH$ (acide propanoïque), fonction acide carboxylique ; F : fonction amide.

**2.1.** $CH_3-CH=CH-CH_3$ : but-2-ène (son hydratation donne uniquement le butan-2-ol).

**2.2.** Les deux stéréoisomères :
- (Z)-but-2-ène : les deux groupes $CH_3$ sont du même côté de la double liaison ;
- (E)-but-2-ène : les deux groupes $CH_3$ sont de part et d'autre de la double liaison.

**2.3.1.** X (test positif à la DNPH, négatif au réactif de Schiff) est une cétone : $CH_3COCH_2CH_3$, la butanone.

**2.3.2.**
$$(Cr_2O_7^{2-} + 14H^+ + 6e^- \rightarrow 2Cr^{3+} + 7H_2O) \times 1$$
$$(CH_3CHOHCH_2CH_3 \rightarrow CH_3COCH_2CH_3 + 2H^+ + 2e^-) \times 3$$
L'équation bilan est :
$$Cr_2O_7^{2-} + 8H^+ + 3CH_3CHOHCH_2CH_3 \rightarrow 2Cr^{3+} + 7H_2O + 3CH_3COCH_2CH_3$$
""", ORG, "fichier", note="Formules de D, F et X corrigées (coquilles du fichier : CH3CHO, CH3CH2CH2NHCH2CH3, CH3COCHCH3) ; les stéréoisomères, dessinés dans le fichier, sont décrits en mots.")

_add("bac-d-2014-sc-pc-ex3", r"""
**Exercice 3**

**1.** Un solide S, supposé ponctuel de masse m=200g glisse le long de la ligne de plus grande pente d'un plan incliné d'un angle α par rapport à la verticale. On donne : cos [?]=0,4 ; sin α =0,91 ; g=10m/s²

On abandonne le solide S sans vitesse initiale à t= 0 au point A( voir fig ).

*Figure : plan incliné AB, piste curviligne BC, partie horizontale CO, sol, point d'impact P*

**1.1.** En supposant les frottements négligeables, calculer :

**1.1.1.** L'accélération a du solide S.

**1.1.2.** La vitesse $V_B$ du solide S au point B sachant que la distance AB=2m.

**1.1.3.** Le temps mis par le solide S pour parcourir la distance AB.

**1.2.** On considère que les frottements ne sont pas négligeables et équivalent à une force constante $\vec{f}$ parallèle à la ligne de plus grande pente et de sens contraire au déplacement. La vitesse du solide atteint au point B la valeur $V_B$=3m /s.

**1.2.1.** Calculer le travail de $\vec{f}$

**1.2.2.** Déduire l'intensité de $\vec{f}$

**1.2.3.** Calculer l'intensité de la réaction du plan incliné sur S.

**2.** Le solide S aborde la piste BCO avec une vitesse $V_B$=3m/s. (voir fig ).La portion BC est curviligne et CO est horizontale.

La différence de niveau séparant les plans horizontaux passant par B et O est h= 0,35m.

Au point O, le solide S quitte la piste pour arriver au sol au point P situé à une hauteur h'=OE=1m en dessous du plan passant par O.

**2.1.** Calculer la vitesse de S au point O sachant que les frottements sont négligeables sur la piste BCO.

**2.2.** Déterminer l'équation de la trajectoire du mouvement de chute de S dans le repère $(O;\vec{i};\vec{j})$

**2.3.** Calculer la vitesse de S à son arrivée en P.
""", r"""
**1.1.1.** $\sum \vec{F}_{app} = m\vec{a}$ (1). Projection de (1) sur AB : $mg\cos\alpha = ma \Rightarrow a = g\cos\alpha = 10 \times 0{,}4 = 4\ \text{m/s}^2$.

**1.1.2.** $v_B^2 = 2a\,AB \Rightarrow v_B = \sqrt{2a\,AB} = \sqrt{2 \times 4 \times 2} = 4\ \text{m/s}$

**1.1.3.** $v_B = a\,t_B \Rightarrow t_B = \dfrac{v_B}{a} = \dfrac{4}{4} = 1\ \text{s}$

**1.2.1.** Théorème de l'énergie cinétique entre A et B :
$$\frac{1}{2}mv_B^2 = W_{\vec{P}} + W_{\vec{R}_n} + W_{\vec{f}} = mg\,AB\cos\alpha + W_{\vec{f}} \Rightarrow W_{\vec{f}} = \frac{1}{2}mv_B^2 - mg\,AB\cos\alpha$$
A.N. : $W_{\vec{f}} = 0{,}2(0{,}5 \times 3^2 - 2 \times 10 \times 0{,}4) = -0{,}7\ \text{J}$.

**1.2.2.** $W_{\vec{f}} = -f\,AB \Rightarrow f = -\dfrac{W_{\vec{f}}}{AB} = \dfrac{0{,}7}{2} = 0{,}35\ \text{N}$

**1.2.3.** $R = \sqrt{R_n^2 + f^2}$ avec $R_n = mg\sin\alpha = 0{,}2 \times 10 \times 0{,}91 = 1{,}82\ \text{N}$. Donc $R = \sqrt{1{,}82^2 + 0{,}35^2} = 1{,}85\ \text{N}$.

**2.1.** Sans frottement, $v_O = v_C$ et le théorème de l'énergie cinétique entre B et O donne :
$$\frac{1}{2}mv_O^2 - \frac{1}{2}mv_B^2 = mgh \Rightarrow v_O = \sqrt{v_B^2 + 2gh} = \sqrt{3^2 + 2 \times 10 \times 0{,}35} = 4\ \text{m/s}$$

**2.2.** $\sum \vec{F}_{app} = m\vec{a} \Rightarrow \vec{P} = m\vec{a}$ (1).
- Projection sur $Ox$ : $0 = ma_x \Rightarrow a_x = 0$ (MRU) d'équation $x = v_Ot = 4t$ (2) ;
- projection sur $Oy$ (vers le bas) : $mg = ma_y \Rightarrow a_y = g$ (MRUV) d'équation $y = \dfrac{1}{2}gt^2 = 5t^2$ (3).

De (2) et (3) : $y = 5\left(\dfrac{x}{4}\right)^2 = 0{,}3125\,x^2$.

**2.3.** $\dfrac{1}{2}mv_P^2 - \dfrac{1}{2}mv_O^2 = mgh' \Rightarrow v_P = \sqrt{v_O^2 + 2gh'} = \sqrt{4^2 + 2 \times 10 \times 1} = 6\ \text{m/s}$
""", CH, "fichier", chapitres=[MCU], note="Le fichier écrit W = -0,75 J puis f = 0,7/2 ; le calcul donne W = -0,7 J.")

_add("bac-d-2014-sc-pc-ex4", r"""
**Exercice 4**

On réalise l'expérience d'Young à l'aide d'une fente éclairée F équidistante de deux autres fentes $F_1$ et $F_2$ parallèles à F, percées dans un écran P. La distance entre $F_1$ et $F_2$ est a=1,5mm. Un écran E parallèle à P est placé à la distance D=2,4m de P(voir fig) .

*Figure : fente F, fentes $F_1$ et $F_2$, écran E, zone d'interférence*

**1.** La fente F est d'abord éclairée par une lumière monochromatique de longueur d'onde λ=0,5µm.

**1.1.** Qu'observe-t-on sur l'écran dans la région commune aux deux faisceaux ?

**1.2.** Rappeler l'expression de la différence de marche δ au point M d'abscisse x=OM sur l'écran E. Calculer sa valeur pour x=6mm.

**1.2.** Déterminer la valeur de l'interfrange i et préciser la nature des franges dont les milieux sont situés aux points d'abscisses respectives $x_1$=3,2mm et $x_2$=4,4mm.

**2.** La fente F est maintenant éclairée en lumière blanche.

**2.1.** Qu'observe-t-on sur l'écran E dans la région commune aux deux faisceaux ?

**2.2.** Quelles sont les longueurs d'onde des radiations appartenant au spectre visible pour lesquelles une frange obscure se forme sur l'écran E à la distance x=6mm de la frange centrale brillante ?

On donne pour le spectre visible 0,4µm≤λ≤0,8µm
""", r"""
**1.1.** On observe des franges alternativement brillantes et sombres ; les franges sont équidistantes et délocalisées. La frange centrale est brillante.

**1.2.** $\delta = \dfrac{ax}{D}$ ; A.N. : $\delta = \dfrac{1{,}5 \times 6 \times 10^{-3}}{2{,}4} = 3{,}75 \times 10^{-3}\ \text{mm}$.

**1.3.** $i = \dfrac{\lambda D}{a}$ ; A.N. : $\dfrac{0{,}5 \times 10^{-6} \times 2{,}4}{1{,}5 \times 10^{-3}} = 0{,}8 \times 10^{-3}\ \text{m}$, soit $0{,}8\ \text{mm}$.

Nature des franges : $\dfrac{x_1}{i} = \dfrac{3{,}2}{0{,}8} = 4$ (entier) : frange brillante ; $\dfrac{2x_2}{i} = \dfrac{8{,}8}{0{,}8} = 11$ (impair) : frange obscure.

**2.1.** La lumière blanche est polychromatique : chaque radiation possède son système de franges. Les systèmes de franges sont décalés et on observe des franges irisées de part et d'autre de la frange centrale, qui est brillante et blanche. Loin de la frange centrale, on observe un blanc dit d'ordre supérieur.

**2.2.** Position des franges obscures : $x = (2k + 1)\dfrac{\lambda D}{2a} \Rightarrow \lambda = \dfrac{2ax}{D(2k + 1)} = \dfrac{2 \times 1{,}5 \times 6 \times 10^{-6}}{2{,}4(2k + 1)} = \dfrac{7{,}5}{2k + 1}\ \mu\text{m}$.

Or $0{,}4 \leq \lambda \leq 0{,}8\ \mu\text{m} \Rightarrow 0{,}4 \leq \dfrac{7{,}5}{2k + 1} \leq 0{,}8 \Rightarrow 4{,}18 \leq k \leq 8{,}87$, d'où $5 \leq k \leq 8$ :

| $k$ | 5 | 6 | 7 | 8 |
|---|---|---|---|---|
| $\lambda$ (µm) | 0,68 | 0,58 | 0,50 | 0,44 |
""", OPT, "fichier", note="Écarts corrigés en 2.2 : 7,5/15 = 0,50 µm et 7,5/17 = 0,44 µm (le fichier donne 0,47 et 0,41) ; la relation utilisée est celle des franges obscures.")


# ═══════════════════════════════ C 2014 — session normale ═════════════════════
# Fichier PC_C_2014_sn_corrige.pdf : « Correction Bac 2014 Série C »,
# manuscrite, avec barème, sans restriction d'usage → corrigés transcrits ;
# les passages illisibles du manuscrit sont complétés par BacUp et marqués.

_add("bac-c-2014-sn-pc-ex1", r"""
**Exercice 1 (3,5pt)**

Les solutions sont maintenues à la température de 25°C pendant toutes les expériences.

On dispose de deux solutions :

• Une solution aqueuse (A) d'acide chlorhydrique de concentration $C_A$ = 0,1 mol/L.

• Une solution aqueuse (B) d'une amine $RNH_2$ de concentration $C_B = 3,2\ 10^{-2}$ mol/L et de pH = 11,4.

**1.** Ecrire l'équation bilan de la réaction du chlorure d'hydrogène avec l'eau. Calculer la valeur du pH de la solution (A).

**2.** Ecrire l'équation bilan de la réaction de l'amine avec l'eau, en précisant est-ce que la réaction est partielle ou totale.

**3.** Pour préparer une solution tampon (S) de pH = 10,8, on mélange deux volumes des deux solutions (A) et (B).

**3.1.** Calculer les volumes $V_A$ et $V_B$ nécessaires pour obtenir un volume V = 116 mL de la solution tampon (S) de pH = 10,8.

**3.2.** Ecrire l'équation-bilan de la réaction qui se produit lors du mélange.

**3.3.** Calculer les concentrations de toutes les espèces présentes dans cette solution. Calculer le pKa du couple associé à l'amine $RNH_2$.

""", r"""
**1.** Équation-bilan : $HCl + H_2O \rightarrow H_3O^+ + Cl^-$ (réaction totale).

pH de la solution (A) : $pH = -\log C_A = 1$.

**2.** $RNH_2 + H_2O \rightleftharpoons RNH_3^+ + OH^-$ : cette réaction est partielle (si elle était totale, on aurait $pH = 14 + \log C_B \approx 12{,}5$, alors que $pH = 11{,}4$).

**3.1.** La solution tampon est obtenue à la demi-équivalence : $V_A + V_B = V$ et $2C_AV_A = C_BV_B$, d'où $V_A = 16\ \text{mL}$ et $V_B = 100\ \text{mL}$.

**3.2.** $RNH_2 + H_3O^+ \rightarrow RNH_3^+ + H_2O$

**3.3.** Calcul des concentrations des espèces :
- $[H_3O^+] = 10^{-10{,}8} \approx 1{,}58 \times 10^{-11}\ \text{mol/L}$ ;
- $[OH^-] = 10^{10{,}8 - 14} \approx 6{,}31 \times 10^{-4}\ \text{mol/L}$ ;
- $[Cl^-] = \dfrac{C_AV_A}{V} = \dfrac{0{,}1 \times 16}{116} \approx 1{,}38 \times 10^{-2}\ \text{mol/L}$ ;
- électroneutralité : $[RNH_3^+] = [Cl^-] + [OH^-] - [H_3O^+] \approx 1{,}44 \times 10^{-2}\ \text{mol/L}$ ;
- conservation de la matière : $[RNH_2] = \dfrac{C_BV_B}{V} - [RNH_3^+] \approx 2{,}76 \times 10^{-2} - 1{,}44 \times 10^{-2} = 1{,}3 \times 10^{-2}\ \text{mol/L}$.

$pK_A = pH - \log\dfrac{[RNH_2]}{[RNH_3^+]} \approx 10{,}8$. (On peut remarquer que $pH = pK_A$, en écrivant directement $[RNH_2] = [RNH_3^+]$ à la demi-équivalence.)
""", AB, "fichier", note="Le manuscrit donne les concentrations sans détail ; les relations d'électroneutralité et de conservation de la matière sont écrites en complément.")

_add("bac-c-2014-sn-pc-ex2", r"""
**Exercice 2 (3,5pt)**

Dans un ballon de verre on introduit 9,2g d'acide méthanoïque et 12g de propan-2-ol.

On ferme le ballon et on le porte à une température de 373° C.

**1.** Calculer les quantités de matière initiales de l'acide et de l'alcool.

**2.** La réaction entre l'acide méthanoïque et le propan-2-ol conduit à un équilibre chimique.

**2.1.** Ecrire l'équation bilan de la réaction qui se produit et nommer le produit organique obtenu.

**2.2.** L'augmentation de température favorise-t-elle l'estérification ? Justifier.

**3.** A l'équilibre, la masse d'acide présent dans le mélange est de 3,68g. Déterminer :

**3.1.** La composition molaire du mélange à l'équilibre.

**3.2.** La constante d'équilibre K.

**4.** On ajoute au mélange précédent, en état d'équilibre, 4,6g d'acide méthanoïque et 6g de propan-2-ol. déterminer la nouvelle composition du mélange à l'équilibre.

**5.** On donne la courbe d'estérification ci-contre représentant en moles la quantité d'ester formé en fonction du temps.

*Figure : courbe $n_E$(mol) en fonction de t(min), de 0 à 110 min, graduation 0,04 mol, avec une tangente*

**5.1.** Définir la vitesse instantanée de formation de l'ester et déterminer sa valeur à t=20 min.

**5.2.** Définir la vitesse moyenne de formation de l'ester et déterminer sa valeur entre les instants $t_1$ =10 min et $t_2$ =40min.

On donne: M(O)=16g /mol ; M(C)= 12g/mol ; M(H)=1g/mol

""", r"""
**1.** $n_1 = \dfrac{m_1}{M_1} = \dfrac{9{,}2}{46} = 0{,}2\ \text{mol}$ ; $n_2 = \dfrac{m_2}{M_2} = \dfrac{12}{60} = 0{,}2\ \text{mol}$ (mélange équimolaire).

**2.1.** $HCOOH + CH_3-CHOH-CH_3 \rightleftharpoons HCOO-CH(CH_3)-CH_3 + H_2O$ ; le produit organique est le méthanoate de 1-méthyléthyle.

**2.2.** L'estérification est athermique : la température ne la favorise pas (elle permet seulement d'atteindre plus vite l'équilibre).

**3.1.** $n_{ac} = \dfrac{3{,}68}{46} = 0{,}08\ \text{mol}$ ; $n_{al} = 0{,}08\ \text{mol}$ ; $n_E = 0{,}12\ \text{mol}$ ; $n_{eau} = 0{,}12\ \text{mol}$.

**3.2.** $K = \dfrac{0{,}12^2}{0{,}08^2} = 2{,}25$.

**4.** $n(\text{ajouté}) = \dfrac{4{,}6}{46} = 0{,}1\ \text{mol}$ d'acide et $\dfrac{6}{60} = 0{,}1\ \text{mol}$ d'alcool :

| | Acide | Alcool | Ester | Eau |
|---|---|---|---|---|
| $t_0$ | $0{,}18$ | $0{,}18$ | $0{,}12$ | $0{,}12$ |
| équilibre | $0{,}18 - x$ | $0{,}18 - x$ | $0{,}12 + x$ | $0{,}12 + x$ |

$K = \dfrac{(0{,}12 + x)^2}{(0{,}18 - x)^2} = 2{,}25 \Rightarrow x = 0{,}06\ \text{mol}$, d'où la nouvelle composition à l'équilibre : $n_{acide} = 0{,}12\ \text{mol}$ ; $n_{alcool} = 0{,}12\ \text{mol}$ ; $n_{ester} = 0{,}18\ \text{mol}$ ; $n_{eau} = 0{,}18\ \text{mol}$.

**5.1.** La vitesse instantanée de formation de l'ester est la dérivée de la quantité d'ester par rapport au temps, $v = \dfrac{dn_E}{dt}$ : c'est le coefficient directeur de la tangente à la courbe en $t = 20\ \text{min}$. On trouve $v(20) \approx 2{,}8 \times 10^{-3}\ \text{mol/min}$.

**5.2.** La vitesse moyenne de formation de l'ester entre $t_1$ et $t_2$ est $v_{moy} = \dfrac{n_E(t_2) - n_E(t_1)}{t_2 - t_1}$ ; on trouve $v_{moy} \approx 1{,}9 \times 10^{-3}\ \text{mol/min}$.
""", ORG, "fichier", chapitres=[CIN], note="Les définitions des vitesses (5.1 et 5.2) sont complétées : le manuscrit ne donne que les valeurs.")

_add("bac-c-2014-sn-pc-ex3", r"""
**Exercice 3 (4,25pt)**

On néglige les frottements sauf dans la question 3

Une piste est constituée d'une partie rectiligne inclinée d'un angle α par rapport à l'horizontale telle que la longueur BA= 6m, suivie d'une partie circulaire AC de rayon r = 0,5m.

L'ensemble de la piste est situé dans un plan vertical (voir figure 1 )

*Figure : fig1, plan incliné BA de pente α, point D, partie circulaire AC, horizontale OA*

On considère le système : {solide (S), terre}

**1.** Le solide (S), de masse 250g, supposé ponctuel, est en mouvement sur le plan incliné

**1.1.** Ecrire, en fonction de m, g, z et $E_{pp0}$, l'expression de l'énergie potentielle de pesanteur $E_{pp}$ du système ($E_{pp0}$ représente la valeur de l'énergie potentielle de pesanteur du système au niveau du plan horizontal passant par O et A).

**1.2.** L'étude de la variation de $E_{pp}$ en fonction de l'altitude z, a donné la courbe de la figure 2 qui vérifie l'équation d'une droite: $E_{pp}$= az+b ( $E_{pp}$ en J et z en m). Déduire les valeurs de a et b.

*Figure : fig2, droite $E_{pp}$(J) en fonction de z(m), graduations 1,2 ; 2,4 ; 3,6 ; 4,2 J et 1,2 m*

*D'après la figure 2 :* la droite passe par les points ($0$ ; $1{,}2\ \text{J}$) et ($1{,}2\ \text{m}$ ; $4{,}2\ \text{J}$).

**1.3.** Déduire les valeurs de l'accélération de pesanteur g, de $E_{pp0}$ et de l'altitude $z_0$ qui correspond à $E_{pp}$ = 0.

**2.** Le mobile est lâché maintenant sans vitesse d'un point D situé entre B et A tel que DA = L.

On suppose que le changement de pente en A ne provoque pas de variation de la vitesse.

**2.1.** Exprimer la norme de la vitesse $V_C$ du mobile au point C en fonction de r, α, L et g.

**2.2.** Déterminer l'expression de la réaction R exercée par la piste sur le mobile au point C en fonction de m, L, r, α et g.

**2.3.** Pour quelle valeur de L, le mobile quitte la partie circulaire de la piste en C?

On donne sinα = 0,25

**3.** Dans une nouvelle expérience, le solide est lâché sans vitesse initiale. Il passe en B avec la vitesse $V_B$. Il est soumis, le long du trajet BA, à une force de frottement de valeur constante f.

A l'aide d'un dispositif approprié, on trace le diagramme de la figure 3 correspondant à la variation de l'énergie cinétique du mobile en fonction de l'abscisse x comptée à partir du point B.

*Figure : fig3, droite Ec(J) en fonction de x(m), graduations 0,5 et 0,75 J ; 0,5 et 1 m*

**3.1.** En appliquant le théorème de l'énergie cinétique au mobile, entre la position B et une position M du plan incliné d'abscisse x quelconque, exprimer $E_C(M)$ en fonction de m, g, f, x et $E_C(B)$.

*D'après la figure 3 :* la droite passe par les points ($0$ ; $0{,}5\ \text{J}$) et ($1\ \text{m}$ ; $0{,}75\ \text{J}$).

**3.2.** En exploitant le diagramme de la figure 3, déterminer les valeurs de la force de frottement et de la vitesse au point B.

""", r"""
**1.1.** $E_{pp} = mgz + E_{pp0}$.

**1.2.** $E_{pp} = az + b$ : $a = \dfrac{\Delta E_{pp}}{\Delta z} = \dfrac{4{,}2 - 1{,}2}{1{,}2} = 2{,}5$ et $b = 1{,}2$, d'où $E_{pp} = 2{,}5z + 1{,}2$.

**1.3.** Par identification : $mg = 2{,}5 \Rightarrow g = \dfrac{2{,}5}{0{,}25} = 10\ \text{m/s}^2$ ; $E_{pp0} = 1{,}2\ \text{J}$.

$E_{pp} = 2{,}5z_0 + 1{,}2 = 0 \Rightarrow z_0 = -0{,}48\ \text{m}$.

**2.1.** Théorème de l'énergie cinétique entre D et C (le point C, au sommet de la partie circulaire, est à l'altitude 2r au-dessus de A ; la réaction ne travaille pas) :
$$\frac{1}{2}mV_C^2 - 0 = mg(L\sin\alpha - 2r) \Rightarrow V_C = \sqrt{2g(L\sin\alpha - 2r)}$$

**2.2.** Calcul de $R_C$ : en C, $\vec{P} + \vec{R}_C = m\vec{a}$ ; en projetant sur la normale (dirigée vers le centre) : $mg + R_C = \dfrac{mV_C^2}{r}$, d'où
$$R_C = \frac{mV_C^2}{r} - mg = mg\left(\frac{2L\sin\alpha}{r} - 5\right)$$

**2.3.** Le mobile quitte la piste en C si $R_C = 0 \Rightarrow L = \dfrac{5r}{2\sin\alpha} = \dfrac{5 \times 0{,}5}{2 \times 0{,}25} = 5\ \text{m}$.

**3.1.** Théorème de l'énergie cinétique entre B et M : $E_{cM} - E_{cB} = (mg\sin\alpha - f)x \Rightarrow E_{cM} = (mg\sin\alpha - f)x + E_{cB}$.

**3.2.** $E_{cM} = ax + b$ avec $a = \dfrac{\Delta E_c}{\Delta x} = 0{,}25$ et $b = 0{,}5$, soit $E_{cM} = 0{,}25x + 0{,}5$.

Par identification :
- $E_{c(B)} = 0{,}5\ \text{J} \Rightarrow V_B = \sqrt{\dfrac{2E_{cB}}{m}} = \sqrt{\dfrac{2 \times 0{,}5}{0{,}25}} = 2\ \text{m/s}$ ;
- $mg\sin\alpha - f = 0{,}25 \Rightarrow f = 0{,}25 \times 10 \times 0{,}25 - 0{,}25 = 0{,}375\ \text{N}$.
""", CH, "fichier", note="Le manuscrit est en partie illisible en 2.1, 2.2 et 3.2 (valeur de f) : les calculs sont repris à partir des résultats encadrés du manuscrit (VC, RC, L = 5 m, Ec = 0,25x + 0,5).")

_add("bac-c-2014-sn-pc-ex4", r"""
**Exercice 4 (4,75pt)**

Un générateur de basse fréquence délivre une tension alternative sinusoïdale. Il est branché en série avec un conducteur ohmique de résistance R =100Ω, une bobine d'inductance L de résistance r et un condensateur de capacité C réglable.

On se propose de visualiser la tension aux bornes du générateur et l'intensité dans le circuit à l'aide d'un oscillographe bi-courbe. Les voies ① et ② sont réglées sur 10V par division tandis que la vitesse de balayage est réglée sur 0,5ms par division.

*Figure : fig1, oscillogramme de deux sinusoïdes ① et ②*

**1.** Faire un schéma clair du montage sur lequel on précisera les branchements de l'oscillographe.

**2.** La capacité est fixée à 20µF, on obtient l'oscillogramme de la figure1 sur lequel la courbe ① correspond à la tension aux bornes du générateur.

*D'après l'oscillogramme :* une période occupe 8 divisions ; la courbe ① a une amplitude de 3 divisions, la courbe ② de 2 divisions ; les deux courbes sont en phase (lectures du corrigé).

**2.1.** Déterminer la période puis en déduire la fréquence de la tension alternative utilisée.

**2.2.** Quelles sont les tensions maximales mesurées sur les voies ① et ② ?

**2.3.** Quelles seraient les indications d'un voltmètre monté en dérivation aux bornes du générateur et d'un ampèremètre monté en série dans le circuit.

**2.4.** Quel est le phénomène observé ? Déduire les valeurs de r et de L. On prendra π² =10

**3.** En modifiant la valeur de la capacité on voudrait décaler la courbe ② d'une division vers la droite par rapport à la courbe①.

**3.1.** Quelle serait alors l'avance de phase de u sur i ?

**3.2.** Pour cela, dans quel sens doit-on modifier la valeur de la capacité sans modifier la fréquence?

**4.** Le condensateur de capacité C=2,5µF est chargé sous une tension constante U=20V.

**4.1.** Calculer sa charge Q ainsi que l'énergie emmagasinée W.

**4.2.** Les armatures de ce condensateur chargé sont reliées à une bobine d'inductance L=25mH dont on néglige la résistance. A un instant pris comme origine des temps, on ferme l'interrupteur K (voir fig2 ). L'intensité i(t) du courant est comptée positivement quand le courant circule dans le sens indiqué sur la figure. On appelle q(t) la charge de l'armature reliée au point A, et on précise qu'à l'instant t=0 cette armature est chargée positivement.

*Figure : fig2, condensateur C, interrupteur K, bobine L, point A*

**4.2.1.** Etablir l'équation différentielle de ce circuit oscillant.

**4.2.2.** Donner les expressions des fonctions q(t) et i(t). Dans ces expressions, préciser les valeurs numériques de $q_m$, $I_m$, ω et φ.

""", r"""
**1.** Schéma du montage : le générateur, le conducteur ohmique R, la bobine (L, r) et le condensateur C sont en série ; la masse de l'oscillographe est au point commun au générateur et au conducteur ohmique ; la voie ② est à l'autre borne de R ($u_R = Ri$, image de i), la voie ① à l'autre borne du générateur (tension u).

**2.1.** $T = 8 \times 0{,}5 = 4\ \text{ms}$ ; $f = \dfrac{1}{T} = 250\ \text{Hz}$.

**2.2.** $U_m = 3 \times 10 = 30\ \text{V}$ (voie ①) ; $U_{Rm} = 2 \times 10 = 20\ \text{V}$ (voie ②).

**2.3.** Le voltmètre indique $U = \dfrac{U_m}{\sqrt{2}} \approx 21\ \text{V}$ ; l'ampèremètre indique $I = \dfrac{U_{Rm}}{R\sqrt{2}} \approx 0{,}14\ \text{A}$.

**2.4.** Phénomène observé : la résonance d'intensité (u et i sont en phase).

$U = (R + r)I \Rightarrow R + r = \dfrac{U}{I} = \dfrac{U_m}{U_{Rm}}R = 150\ \Omega \Rightarrow r = 50\ \Omega$.

$LC\omega^2 = 1 \Rightarrow L = \dfrac{1}{C\omega^2} = \dfrac{1}{20 \times 10^{-6} \times 4\pi^2 \times 250^2} = 20\ \text{mH}$ (avec $\pi^2$=10).

**3.1.** Un décalage d'une division correspond à $\dfrac{T}{8}$ : $\varphi = \omega\tau = 2\pi \times \dfrac{1}{8} \Rightarrow \varphi = \dfrac{\pi}{4}\ \text{rad}$.

**3.2.** u est en avance sur i : le circuit est inductif, $L\omega > \dfrac{1}{C\omega}$ ; à fréquence fixée, il faut augmenter C.

**4.1.** $Q = CU = 2{,}5 \times 10^{-6} \times 20 = 5 \times 10^{-5}\ \text{C}$ ; $W = \dfrac{1}{2}CU^2 = 5 \times 10^{-4}\ \text{J}$.

**4.2.1.** Loi d'additivité des tensions : $\dfrac{q}{C} + L\dfrac{di}{dt} = 0$ avec $i = \dfrac{dq}{dt}$, d'où $\ddot{q} + \dfrac{1}{LC}q = 0$.

**4.2.2.** $q(t) = Q_{max}\cos(\omega t + \varphi_q)$ avec $\omega = \dfrac{1}{\sqrt{LC}} = \dfrac{1}{\sqrt{25 \times 10^{-3} \times 2{,}5 \times 10^{-6}}} = 4 \times 10^3\ \text{rad/s}$ ; à $t = 0$, $q = Q_{max} = 5 \times 10^{-5}\ \text{C}$, donc $\varphi_q = 0$ :
$$q(t) = 5 \times 10^{-5}\cos(4 \times 10^3t) \quad ; \quad i(t) = \frac{dq}{dt} = -2 \times 10^{-1}\sin(4 \times 10^3t)$$
$I_m = 2 \times 10^{-1}\ \text{A}$.
""", RLC, "fichier", note="Le schéma du montage est décrit en mots.")

_add("bac-c-2014-sn-pc-ex5", r"""
**Exercice 5 (4pt)**

Une lame d'acier est au repos en position verticale. Ses vibrations sont entretenues par un électroaimant alimenté en courant alternatif sinusoïdal de pulsation ω=200π rad/s. Son extrémité libre A décrit pratiquement un segment de droite horizontal de longueur 2a = 4cm.

*Figure : lame verticale d'extrémité A*

**1.** Déterminer l'équation horaire du mouvement de A, sachant qu'à t=0, A passe par sa position maximale ($y_A$=a).

**2.** Une corde élastique simple et fine est placée verticalement et son extrémité S est reliée en A à la lame. L'extrémité inférieure de la corde supporte une masse que l'on plonge dans un liquide. (Voir fig).

*Figure : lame, corde verticale fixée en A et S, masse plongée dans un liquide*

**2.1.** Quel est le rôle du liquide?

**2.2.** La corde éclairée par un stroboscope de même fréquence que la lame N= 100Hz a l'aspect d'une sinusoïde de période spatiale λ=10cm.

En déduire la célérité des ondes qui se propagent le long de la corde.

**3.** On considère le point M de la corde situé à 12,5cm de la source S.

**3.1.** Calculer le temps mis par l'onde pour atteindre le point M.

**3.2.** Déterminer l'équation du mouvement du point M.

**3.3.** Représenter dans le même repère les diagrammes de temps respectifs des points S et M. En déduire comment ils vibrent l'un par rapport à l'autre.

""", r"""
**1.** Équation horaire de la source : $y_S = a\cos(\omega t + \varphi)$ ; à $t = 0$, $y = a \Rightarrow \varphi = 0$, d'où $y_S = 2 \times 10^{-2}\cos(200\pi t)$ (en m).

**2.1.** Le rôle du liquide est d'empêcher le phénomène de réflexion des ondes (il amortit les ondes qui arrivent à l'extrémité de la corde).

**2.2.** $\lambda = \dfrac{c}{N} \Rightarrow c = \lambda N = 0{,}1 \times 100 = 10\ \text{m/s}$.

**3.1.** $x_M = 12{,}5\ \text{cm}$ ; $x_M = c\theta \Rightarrow \theta = \dfrac{x_M}{c} = 12{,}5 \times 10^{-3}\ \text{s}$.

**3.2.** Équation d'un point M situé à x de la source : $y_M = 2 \times 10^{-2}\cos\left(200\pi t - \dfrac{2\pi x}{\lambda}\right)$, soit $y_M = 2 \times 10^{-2}\cos\left(200\pi t - \dfrac{\pi}{2}\right)$ pour $t \geq \theta$ (et $y_M = 0$ avant).

**3.3.** Représentation : $y_S$ est une sinusoïde qui part de $+a$ à $t = 0$ ; $y_M$ est nulle jusqu'à $\theta = \dfrac{x}{V} = 1{,}25T$, puis sinusoïdale, décalée de $\dfrac{T}{4}$ par rapport à $y_S$. M et S sont en quadrature.
""", OND, "fichier", note="Le diagramme des temps (3.3) est décrit en mots.")


# ═══════════════════════════════ C 2014 — session complémentaire, ex4 ═════════
# Pas de corrigé pour la session complémentaire 2014 → corrigé BacUp. L'énoncé
# de l'annale est incomplet : la question 3 annoncée est absente, et m et l ne
# sont pas donnés.

_add("bac-c-2014-sc-pc-ex4", r"""
**Exercice 4 (4,5pts)**

On néglige le phénomène d'induction sauf dans la question 3 et les frottements

**1.** Une barre de cuivre MN homogène, de masse m et de longueur l, est posée perpendiculairement sur deux rails AC et A'C' horizontaux. Elle peut glisser sans frottement, le long de deux rails AC et A'C', parallèles, reliés aux bornes d'un générateur G. La barre reste perpendiculaire aux rails AC et A'C' et maintient avec eux un contact électrique en M et N.

La barre est parcourue par un courant électrique d'intensité I = 0,1A. Le circuit est placé dans un champ magnétique uniforme $\vec{B}$, d'intensité 1T, dont la direction est perpendiculaire au plan des rails.

*Figure : fig1, générateur G, rails AC et A'C', barre MN*

**1.1.** Préciser sur un schéma le sens du vecteur champ magnétique $\vec{B}$, pour que la barre glisse sans frottement vers G.

**1.2.** Calculer l'intensité de la force qui s'exerce sur la barre MN.

**2.** On dispose maintenant les rails verticalement comme l'indique la figure2 ci-contre.

La tige est maintenue à une position prise comme référence.

*Figure : fig2, rails verticaux, générateur G en haut, tige MN horizontale*

Quelle est maintenant la direction et le sens de $\vec{B}$ pour que la tige MN s'élève lorsqu'elle est libérée à elle-même sachant qu'elle restera en contact avec les rails au cours de son déplacement. Déterminer la valeur minimale de l'intensité I au-delà de la quelle la barre monte.

""", r"""
**1.1.** La barre glisse vers G si la force de Laplace $\vec{F} = I\overrightarrow{MN} \wedge \vec{B}$ est dirigée, parallèlement aux rails, vers G.

Avec le sens du courant imposé par le générateur, on applique la règle de la main droite (ou le trièdre direct $I\overrightarrow{MN}$, $\vec{B}$, $\vec{F}$) :
- si le courant circule de M vers N dans la barre, $\vec{B}$ doit être vertical ascendant ;
- si le courant circule de N vers M, $\vec{B}$ doit être vertical descendant.

**1.2.** La barre est perpendiculaire à $\vec{B}$ : $F = IlB\sin 90° = IlB = 0{,}1 \times l \times 1 = 0{,}1\,l$ (F en N, l en m).

La longueur l n'est pas donnée dans l'énoncé de l'annale : on ne peut pas aller plus loin dans le calcul numérique.

**2.** Pour que la tige s'élève, la force de Laplace doit être verticale et dirigée vers le haut. Elle est perpendiculaire à $\vec{B}$ et à la tige : $\vec{B}$ est donc horizontal, perpendiculaire au plan des rails, et son sens est donné par la règle de la main droite à partir du sens du courant dans MN (en inversant le courant, on inverse le sens de $\vec{B}$ nécessaire).

La tige, de poids $\vec{P}$, est soumise à $\vec{P}$ et à $\vec{F}$ (les frottements sont négligés). Elle monte si $F > P$ :
$$IlB > mg \Rightarrow I > \frac{mg}{lB} \quad ; \quad I_{min} = \frac{mg}{lB}$$
La masse m et la longueur l ne sont pas données dans l'énoncé de l'annale : $I_{min}$ reste sous forme littérale.
""", LAP, "bacup", note="Corrigé BacUp : pas de corrigé pour cette session. L'énoncé de l'annale s'arrête à la question 2 (la question 3 annoncée est absente) et ne donne ni m ni l ; le sens du courant sur la figure 1 est illisible, d'où les deux cas en 1.1.")


CHECKS = {
    "bac-d-2014-sn-pc-ex1": [
        "abs(N(1400/Rational(3111, 100)) - 45) < 0.01 and close(14*2 + 17, 45)",
        "close(2*10**-2*20/5, 8*10**-2) and close(8*10**-2*100/10, Rational(8, 10))",
        "close(2*10**-2*20*10**-3, 4*10**-4) and close(8*10**-2*10*10**-3, 8*10**-4)",
        "abs(N(-log(2*10**-2, 10)) - Rational(17, 10)) < 0.01",
    ],
    "bac-d-2014-sn-pc-ex2": [
        "close(Rational(92, 10)/46, Rational(2, 10)) and close(Rational(12, 60), Rational(2, 10)) and close(Rational(368, 100)/46, Rational(8, 100))",
        "close(Rational(12, 100)**2/Rational(8, 100)**2, Rational(9, 4))",
        "close((Rational(12, 100) + Rational(6, 100))**2/(Rational(18, 100) - Rational(6, 100))**2, Rational(9, 4))",
        "close((Rational(105, 100) - Rational(9, 10))/(2*Rational(125, 100)), Rational(6, 100))",
        "abs(N((Rational(145, 1000) - Rational(5, 100))/40) - Rational(24, 10000)) < 0.0001",
    ],
    "bac-d-2014-sn-pc-ex3": [
        "close(20*10**-3*10*sin(pi/6)/(10*Rational(5, 100)), Rational(2, 10))",
        "close(Rational(5, 100)*Rational(2, 10)/(2*10**-3), 5)",
        "close(Rational(2, 10)*Rational(5, 100)*5/Rational(2, 10), Rational(25, 100)) and close(Rational(25, 100)*Rational(5, 100)*Rational(2, 10), Rational(25, 10)*10**-3)",
    ],
    "bac-d-2014-sn-pc-ex4": [
        "close(Rational(1, 10)*100, 10) and close(Rational(125, 1000)/10, Rational(125, 10000))",
        "close(2*pi*Rational(125, 10)/10, Rational(5, 2)*pi)",
    ],
    "bac-d-2014-sc-pc-ex1": [
        "close(5*10**-2*50/100, Rational(25, 1000)) and close(16*10**-2*50/100, 8*10**-2) and close(18*10**-2*50/100, 9*10**-2)",
        "abs(N((Rational(59, 10) - 1)*10**-2/40) - Rational(122, 100)*10**-3) < 10**-5",
    ],
    "bac-d-2014-sc-pc-ex3": [
        "close(10*Rational(4, 10), 4) and close(sqrt(2*4*2), 4)",
        "close(Rational(2, 10)*(Rational(1, 2)*9 - 2*10*Rational(4, 10)), -Rational(7, 10))",
        "abs(N(sqrt(Rational(182, 100)**2 + Rational(35, 100)**2)) - Rational(185, 100)) < 0.005",
        "close(sqrt(9 + 2*10*Rational(35, 100)), 4) and close(sqrt(16 + 20), 6)",
    ],
    "bac-d-2014-sc-pc-ex4": [
        "close(Rational(15, 10)*6*10**-3/Rational(24, 10), Rational(375, 100)*10**-3)",
        "close(Rational(5, 10)*10**-6*Rational(24, 10)/(Rational(15, 10)*10**-3), Rational(8, 10)*10**-3)",
        "abs(N(Rational(75, 10)/11) - Rational(68, 100)) < 0.005 and close(Rational(75, 10)/15, Rational(1, 2)) and abs(N(Rational(75, 10)/17) - Rational(44, 100)) < 0.005",
    ],
    "bac-c-2014-sn-pc-ex1": [
        "close(Rational(1, 10)*16 + 0, Rational(32, 1000)*100/2) and close(16 + 100, 116) and abs(N(10**Rational(-108, 10)) - Rational(158, 100)*10**-11) < 10**-13 and abs(N(10**Rational(-32, 10)) - Rational(631, 100)*10**-4) < 10**-6",
        "abs(N(Rational(16, 10)/116) - Rational(138, 100)*10**-2) < 10**-4 and abs(N(Rational(16, 10)/116 + 10**Rational(-32, 10)) - Rational(144, 100)*10**-2) < 10**-4 and abs(N(Rational(32, 10)/116 - Rational(16, 10)/116 - 10**Rational(-32, 10)) - Rational(13, 10)*10**-2) < 3*10**-4",
    ],
    "bac-c-2014-sn-pc-ex2": [
        "close(Rational(92, 10)/46, Rational(2, 10)) and close(12/60, Rational(2, 10)) and close(Rational(368, 100)/46, Rational(8, 100)) and close(Rational(12, 100)**2/Rational(8, 100)**2, Rational(225, 100))",
        "close((Rational(12, 100) + Rational(6, 100))**2/(Rational(18, 100) - Rational(6, 100))**2, Rational(225, 100))",
    ],
    "bac-c-2014-sn-pc-ex3": [
        "close((Rational(42, 10) - Rational(12, 10))/Rational(12, 10), Rational(25, 10)) and close(Rational(25, 10)/Rational(25, 100), 10) and close(-Rational(12, 10)/Rational(25, 10), Rational(-48, 100))",
        "close(5*Rational(1, 2)/(2*Rational(1, 4)), 5) and close(sqrt(2*Rational(1, 2)/Rational(1, 4)), 2) and close(Rational(1, 4)*10*Rational(1, 4) - Rational(1, 4), Rational(375, 1000))",
    ],
    "bac-c-2014-sn-pc-ex4": [
        "close(8*Rational(5, 10)*10**-3, 4*10**-3) and abs(N(30/sqrt(2)) - 21) < 0.3 and abs(N(20/(100*sqrt(2))) - Rational(14, 100)) < 0.005 and close(Rational(30, 20)*100, 150)",
        "close(1/(20*10**-6*4*10*250**2), 2*10**-2) and close(Rational(25, 10)*10**-6*20, 5*10**-5) and close(Rational(1, 2)*Rational(25, 10)*10**-6*400, 5*10**-4)",
        "close(1/sqrt(25*10**-3*Rational(25, 10)*10**-6), 4000) and close(5*10**-5*4000, Rational(2, 10))",
    ],
    "bac-c-2014-sn-pc-ex5": [
        "close(Rational(1, 10)*100, 10) and close(Rational(125, 1000)/10, Rational(125, 10)*10**-3) and close(2*pi*Rational(125, 1000)/Rational(1, 10), 5*pi/2) and close(Rational(125, 10)*10**-3*100, Rational(125, 100))",
    ],
    "bac-c-2014-sc-pc-ex4": [
        "close(Rational(1, 10)*1, Rational(1, 10))",
    ],
}
