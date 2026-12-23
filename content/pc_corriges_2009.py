"""Physique-chimie — corrigés des épreuves de 2009 dont l'énoncé est vérifié
dans content/pc_sujets (le corrigé remplace alors le renvoi « tombé au bac »).

Énoncés : repris tels quels de content/pc_sujets/PC_<série>_2009_<session>.md
(vérifiés contre le PDF du sujet).

Corrigés, selon le fichier PC_<série>_2009_<session>_corrige.pdf servi par le site :
- fichier sans restriction d'usage : corrigé transcrit (``source="fichier"``) ;
  une partie absente est rédigée et marquée « *Complément BacUp (non officiel).* » ;
- fichier dont l'auteur interdit la modification ou l'usage commercial, ou pas de
  fichier : corrigé rédigé par BacUp selon les habitudes des correcteurs
  mauritaniens (``source="bacup"``, marqué « *Corrigé BacUp (non officiel).* ») ;
  le fichier ne sert qu'à vérifier les résultats, ses écarts vont dans ``note``.
Chaque application numérique est refaite dans CHECKS (fin de fichier).

Chargement (après simulation) :
    python scripts/load_enonces.py pc_corriges_2009 --apply
    python scripts/load_corrections.py pc_corriges_2009 --apply
"""

from pc_chapitres import AB, CIN, LAP, OND, ORG, OSC  # noqa: E402,F401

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


# ═══════════════════════════════ D 2009 — session normale ═════════════════════
# Fichier PC_D_2009_sn_corrige.pdf : « Solution » des Annales 2005-2014 de l'IPN,
# sans mention de restriction → corrigés transcrits ; la question 2 de
# l'exercice 1, absente du fichier, est corrigée par BacUp.

_add("bac-d-2009-sn-pc-ex1", r"""
**Exercice 1**

L'acide acétylsalicylique couramment appelé l'aspirine est un antiseptique très utilisé.

Pour simplifier, l'acide acétylsalicylique de formule brute $C_9H_7O_4H$ sera désigné par AH.

**1.** Cet acide est obtenu par l'action du chlorure d'acétyle sur l'acide salicylique.

On suit l'évolution de cette réaction totale permettant d'obtenir l'aspirine en fonction du temps et on obtient la courbe ci-contre :

*Figure : courbe [AH] x $10^{-5}$ (mol/L) en fonction de t(min) de 0 à 700, valeurs 1 à 3, avec une tangente*

*D'après la courbe :* $[AH]$ en $10^{-5}\ \text{mol/L}$, $t$ en min ; la courbe part de l'origine et tend vers un palier voisin de $3{,}6$ ; la tangente à $t = 150\ \text{min}$ passe par les points A ($0$ ; $1{,}7$) et B ($250$ ; $3{,}7$) (lecture approchée).

**1.1.** Donner la définition de la vitesse instantanée de formation de l'aspirine et calculer sa valeur lorsque t=150min.

**1.2.** Définir le temps de la demi réaction et déterminer sa valeur.

**2.** La réaction de l'acide acétylsalicylique AH avec l'eau est une réaction limitée conduisant à un équilibre chimique.

**2.1.** Cet acide est-il fort ou faible ? Ecrire l'équation de sa réaction avec l'eau.

**2.2.** Donner l'expression de la constante d'acidité Ka du couple $AH/A^-$ .

Calculer le rapport $\dfrac{[A^-]}{[AH]}$ . On donne pH=2,5 et $Ka=3,2.10^{-4}$.

**3.** On écrase un comprimé d' «Aspirine 500 » puis on dissout la poudre obtenue dans de l'eau distillée pour obtenir une solution S de volume $V_S$=100mL.

On prélève un volume $V_A$=10mL de la solution S que l'on dose avec une solution aqueuse d'hydroxyde de sodium de concentration molaire $C_B=2.10^{-2}$mol/L en présence d'indicateur coloré convenablement choisi.L'équivalence acido-basique est obtenue pour un volume $V_{BE}$=13,9mL d'hydroxyde de sodium.

**3.1.** Comment peut-on reconnaître l'équivalence en utilisant l'indicateur coloré ?

**3.2.** Ecrire l'équation de la réaction du dosage.

**3.3.** Calculer la concentration molaire $C_A$ de la solution S d'acide. En déduire la masse d'acide acétylsalicylique dans chaque comprimé.
""", r"""
**1.1.** La vitesse instantanée de formation de AH est la dérivée de sa concentration par rapport au temps : $V(AH) = \dfrac{d[AH]}{dt}$ ; elle correspond au coefficient directeur de la tangente à la courbe au point d'abscisse $t$.
$$V_{t = 150\ \text{min}} = \frac{C_B - C_A}{t_B - t_A} = \frac{(3{,}7 - 1{,}7) \times 10^{-5}}{250 - 0} = 8 \times 10^{-8}\ \text{mol.L}^{-1}.\text{min}^{-1}$$

**1.2.** Le temps de demi-réaction $t_{1/2}$ est la durée au bout de laquelle l'avancement atteint la moitié de sa valeur finale, ici quand $[AH] = \dfrac{[AH]_\infty}{2}$. D'après la courbe, $t_{1/2} \approx 70\ \text{min}$.

**2.1.** *Complément BacUp (question non traitée dans le fichier).* La réaction de AH avec l'eau est limitée : l'acide acétylsalicylique est un acide faible.
$$AH + H_2O \rightleftharpoons A^- + H_3O^+$$

**2.2.** *Complément BacUp.* $K_a = \dfrac{[A^-][H_3O^+]}{[AH]} \Rightarrow \dfrac{[A^-]}{[AH]} = \dfrac{K_a}{[H_3O^+]} = \dfrac{K_a}{10^{-pH}} = \dfrac{3{,}2 \times 10^{-4}}{10^{-2{,}5}} \approx 0{,}1$

**3.1.** L'équivalence correspond au changement de couleur de l'indicateur coloré (virage), dont la zone de virage contient le pH à l'équivalence.

**3.2.** L'équation de la réaction du dosage : $AH + OH^- \rightarrow A^- + H_2O$

**3.3.** À l'équivalence : $n_a = n_b \Leftrightarrow C_AV_A = C_BV_{BE} \Rightarrow C_A = \dfrac{C_BV_{BE}}{V_A} = \dfrac{2 \times 10^{-2} \times 13{,}9}{10} = 27{,}8 \times 10^{-3}\ \text{mol/L}$.

La masse d'acide dans chaque comprimé (la solution S contient tout le comprimé) : $C_A = \dfrac{n}{V_S} = \dfrac{m}{V_SM} \Rightarrow m = C_AV_SM$, avec $M(C_9H_8O_4) = 180\ \text{g/mol}$ :
$$m = 27{,}8 \times 10^{-3} \times 0{,}1 \times 180 = 0{,}5004\ \text{g} = 500{,}4\ \text{mg}$$
ce qui correspond à l'indication « Aspirine 500 ».
""", CIN, "fichier", chapitres=[AB], note="Les questions 2.1 et 2.2 ne sont pas traitées dans le fichier (sa numérotation passe de 1.2 à la question 3) : corrigé BacUp, marqué dans le texte.")

_add("bac-d-2009-sn-pc-ex2", r"""
**Exercice 2**

Le chlorure d'acide résulte de la substitution d'un atome de chlore au radical hydroxyle dans le groupe carboxyle –COOH.

**1.** Ecrire les formules semi développées des chlorures d'acide provenant des acides éthanoïque, butanoïque et benzoïque ($C_6H_5$– COOH). Donner la formule générale du chlorure d'acide. (2pt)

**2.** On prépare le chlorure d'éthanoyle par l'action du pentachlorure de phosphore ($PCl_5$) sur l'acide éthanoïque. Ecrire l'équation de la réaction sachant qu'elle donne en plus du chlorure d'éthanoyle l'oxychlorure ($POCl_3$) et le chlorure d'hydrogène (HCl).

**3.** Comme l'anhydride, le chlorure d'acide est employé pour la préparation des esters.

Ecrire l'équation de la réaction d'estérification d'un alcool par le chlorure d'acide en utilisant les formules générales. Quel est l'avantage de l'utilisation du chlorure d'acide à la place de l'acide ?

**4.** On fait réagir du chlorure d'éthanoyle sur le propan-2-ol. Ecrire l'équation de la réaction en utilisant les formules semi développées et nommer l'ester formé.
""", r"""
**1.** Les formules semi-développées des chlorures d'acide provenant de :
- l'acide éthanoïque $CH_3-COOH$ : $CH_3-COCl$ (chlorure d'éthanoyle) ;
- l'acide butanoïque $C_3H_7-COOH$ : $CH_3-CH_2-CH_2-COCl$ (chlorure de butanoyle) ;
- l'acide benzoïque $C_6H_5-COOH$ : $C_6H_5-COCl$ (chlorure de benzoyle).

La formule générale du chlorure d'acide : $R-COCl$.

**2.** L'équation de la réaction : $CH_3-COOH + PCl_5 \rightarrow CH_3-COCl + POCl_3 + HCl$

**3.** L'équation de la réaction d'estérification d'un alcool par un chlorure d'acide :
$$R-COCl + R'-OH \rightarrow R-COO-R' + HCl$$
L'avantage du chlorure d'acide est que la réaction est rapide et totale : on obtient une quantité importante d'ester.

**4.** L'équation de la réaction :
$$CH_3-COCl + CH_3-CH(OH)-CH_3 \rightarrow CH_3-COO-CH(CH_3)-CH_3 + HCl$$
L'ester formé est l'éthanoate de 1-méthyléthyle (éthanoate d'isopropyle).
""", ORG, "fichier", note="Nom de l'ester précisé (le fichier écrit « éthanoate de méthyle-éthyle »).")

_add("bac-d-2009-sn-pc-ex3", r"""
**Exercice 3**

On considère un solide supposé ponctuel de masse m fixé à l'une des extrémités d'un ressort à spires non jointives, de masse négligeable et de raideur K=40N/m, qui est enfilé sur une tige ; l'autre extrémité du ressort étant soudée en un point A. (fig 1)

*Figure : fig 1, ressort horizontal fixé en A, solide (S) de centre G en O, axe x*

**1.** On écarte le solide S de sa position d'équilibre d'une distance de 4cm et on l'abandonne sans vitesse initiale à un instant que l'on prendra pour origine des temps. Le mouvement de S sera étudié dans le repère d'axe Ox dont l'origine O coïncide avec la position du centre d'inertie G du solide à l'équilibre.

**1.1.** Etudier le mouvement du solide S et en déduire son équation différentielle.

**1.2.** L'expression de l'accélération a du solide est donnée en fonction de l'abscisse x à un instant t par la relation:

a + 400x=0.

**1.2.1.** Déduire la valeur de la pulsation du mouvement.

**1.2.2.** Calculer la masse m du solide.

**1.3.** Déterminer l'équation horaire du mouvement du solide S.

**1.4.** Calculer l'énergie cinétique maximale du solide S.

*Figure : fig 2, ressort horizontal fixé en A, solide (S), corde élastique verticale pendant sous G, points P et Q*

**2.** On attache le solide S à une longue corde élastique qui pend librement. Lorsque le solide S est animé du même mouvement rectiligne sinusoïdal précédent, une onde transversale supposée sans amortissement ni réflexion se propage le long de la corde avec une célérité $c = \dfrac{π}{2}$m/s. (fig2)

On considère les points P et Q de la corde situés respectivement à 12,5 cm et 37,5 cm du centre d'inertie G (source des ondes).

**2.1.** Calculer la longueur d'onde λ du mouvement vibratoire de la corde. (Prendre $π^2$=10)

**2.2.** Comparer les mouvements de P et de Q entre eux puis avec celui de G.

**2.3.** Déterminer les équations horaires des mouvements des points P et Q.
""", r"""
**1.1.** $\sum \vec{F} = \vec{P} + \vec{T} + \vec{R} = m\vec{a}$. En projetant suivant l'axe $Ox$ : $-T = ma \Leftrightarrow -Kx = m\ddot{x} \Rightarrow \ddot{x} + \dfrac{K}{m}x = 0$.

C'est l'équation différentielle caractérisant un mouvement rectiligne sinusoïdal de pulsation $\omega = \sqrt{\dfrac{K}{m}}$.

**1.2.1.** Par identification entre l'équation différentielle et l'équation donnée $a + 400x = 0$, on obtient $\omega^2 = 400 \Rightarrow \omega = 20\ \text{rad/s}$.

**1.2.2.** $\omega = \sqrt{\dfrac{K}{m}} \Rightarrow m = \dfrac{K}{\omega^2} = \dfrac{40}{400} = 0{,}1\ \text{kg}$

**1.3.** L'équation horaire du mouvement est de la forme $x = X_m\cos(\omega t + \varphi)$, avec $\omega = 20\ \text{rad/s}$ et $X_m = 4\ \text{cm}$ (lâché sans vitesse à 4 cm de l'équilibre, du côté positif). À $t = 0$ : $\cos\varphi = \dfrac{x_0}{X_m} = 1 \Rightarrow \varphi = 0$.

D'où l'équation horaire : $x = 4 \times 10^{-2}\cos(20t)$ (en m).

**1.4.** $E_{c\,max} = \dfrac{1}{2}mV_m^2$ avec $V_m = X_m\omega$ :
$$E_{c\,max} = \frac{1}{2}m\omega^2X_m^2 = \frac{1}{2}KX_m^2 = \frac{1}{2} \times 40 \times (4 \times 10^{-2})^2 = 3{,}2 \times 10^{-2}\ \text{J}$$

**2.1.** $\lambda = cT = \dfrac{2\pi c}{\omega} = \dfrac{2\pi \times \frac{\pi}{2}}{20} = \dfrac{\pi^2}{20} \approx 0{,}5\ \text{m}$ (avec $\pi^2 \approx 10$).

**2.2.**
- P et Q entre eux : $\dfrac{PQ}{\lambda} = \dfrac{0{,}25}{0{,}5} = 0{,}5 \Rightarrow PQ = \dfrac{\lambda}{2}$ : P et Q vibrent en opposition de phase.
- P et G : $\dfrac{GP}{\lambda} = \dfrac{0{,}125}{0{,}5} = 0{,}25 \Rightarrow GP = \dfrac{\lambda}{4}$ : P vibre en quadrature retard sur G.
- Q et G : $\dfrac{GQ}{\lambda} = \dfrac{0{,}375}{0{,}5} = 0{,}75 \Rightarrow GQ = \dfrac{3\lambda}{4}$ : Q vibre en quadrature (avance) sur G.

**2.3.** $y_P(t) = y_G(t - \theta_1)$ avec $\theta_1 = \dfrac{GP}{c}$ ; pour $t \geq \theta_1$ :
$$y_P = 4 \times 10^{-2}\cos\left(20t - \frac{2\pi GP}{\lambda}\right) \quad \text{soit} \quad y_P = 4 \times 10^{-2}\cos\left(20t - \frac{\pi}{2}\right)$$
$y_Q(t) = y_G(t - \theta_2)$ avec $\theta_2 = \dfrac{GQ}{c}$ ; pour $t \geq \theta_2$ :
$$y_Q = 4 \times 10^{-2}\cos\left(20t - \frac{2\pi GQ}{\lambda}\right) \quad \text{soit} \quad y_Q = 4 \times 10^{-2}\cos\left(20t - \frac{3\pi}{2}\right) = 4 \times 10^{-2}\cos\left(20t + \frac{\pi}{2}\right)$$
""", OSC, "fichier", chapitres=[OND], note="Précisions ajoutées en 2.2 : sens des quadratures (retard pour P, avance pour Q) ; le fichier écrit seulement « quadrature ».")

_add("bac-d-2009-sn-pc-ex4", r"""
**Exercice 4**

Un cadre carré ABCD de côté 20cm est constitué d'un fil conducteur. Il est suspendu à un dynamomètre D comme l'indique la figure.

*Figure : cadre ABCD suspendu au dynamomètre D, points M et N à mi-hauteur, côté CD plongé dans le champ $\vec{B}$ sortant*

**1.** Le côté CD du cadre est plongé dans un champ magnétique $\vec{B}$ uniforme perpendiculaire au plan.

**1.1.** Le dynamomètre D indique 2,5N lorsque le cadre n'est pas traversé par un courant. A quoi correspond cette valeur ?

**1.2.** On fait passer maintenant dans le cadre un courant d'intensité constante I=10A, le dynamomètre D indique alors 3,5N.

**1.2.1.** Faire un schéma sur lequel on représentera la force électromagnétique appliquée au côté CD et on indiquera le sens du courant qui traverse CD.

**1.2.2.** Calculer l'intensité du champ magnétique $\vec{B}$ .

**2.** On plonge le cadre qui est parcouru par l'intensité I=10A, dans le champ magnétique jusqu'aux points M et N. Montrer que l'indication du dynamomètre ne change pas.

**3.** On inverse le sens du courant sans changer sa valeur ni celle du champ magnétique.

**3.1.** Quelle est la nouvelle indication du dynamomètre ?

**3.2.** Quelle sera l'indication du dynamomètre si le champ magnétique s'annule ?
""", r"""
**1.1.** Lorsque le courant est nul, il n'y a pas de force électromagnétique : le dynamomètre indique le poids du cadre, car $\sum \vec{F} = \vec{P} + \vec{T}_0 = \vec{0} \Leftrightarrow P = T_0 = 2{,}5\ \text{N}$.

**1.2.1.** Comme $T > T_0$, la force électromagnétique $\vec{F}$ appliquée au côté CD a le même sens que le poids : elle est verticale, dirigée vers le bas, appliquée au milieu de CD. D'après la règle de la main droite ($\vec{B}$ sortant), le courant I circule de D vers C.

**1.2.2.** $\sum \vec{F} = \vec{0} \Leftrightarrow \vec{P} + \vec{T} + \vec{F} = \vec{0}$ ; par projection sur la verticale descendante : $P - T + F = 0 \Rightarrow F = T - P = 3{,}5 - 2{,}5 = 1\ \text{N}$.

Or $F = IaB$, soit $B = \dfrac{F}{aI} = \dfrac{3{,}5 - 2{,}5}{0{,}2 \times 10} = 0{,}5\ \text{T}$.

**2.** Lorsqu'on plonge le cadre jusqu'aux points M et N, il s'exerce aussi sur les côtés MD et NC deux forces électromagnétiques $\vec{F}_1$ et $\vec{F}_2$. Ces deux forces ont la même intensité, la même direction (horizontale) mais des sens opposés (les courants y circulent en sens contraires), donc $\vec{F}_1 + \vec{F}_2 = \vec{0}$ :
$$\sum \vec{F} = \vec{0} \Leftrightarrow \vec{P} + \vec{T} + \vec{F} + \underbrace{\vec{F}_1 + \vec{F}_2}_{\vec{0}} = \vec{0}$$
Par projection sur la verticale descendante : $P - T + F = 0 \Rightarrow T = F + P = 3{,}5\ \text{N}$ : l'indication du dynamomètre ne change pas.

**3.1.** Lorsqu'on inverse le sens du courant sans changer son intensité, on inverse le sens de la force sans changer son intensité : $\vec{P} + \vec{T} + \vec{F} = \vec{0}$, et par projection sur la verticale descendante $P - T - F = 0 \Rightarrow T = P - F = 2{,}5 - 1 = 1{,}5\ \text{N}$.

**3.2.** Lorsque le champ magnétique est supprimé, il n'y a plus de force électromagnétique : le dynamomètre indique seulement le poids du cadre, $T_0 = P = 2{,}5\ \text{N}$.
""", LAP, "fichier", note="Les schémas des forces, dessinés dans le fichier, sont décrits en mots.")


CHECKS = {
    "bac-d-2009-sn-pc-ex1": [
        "close((Rational(37, 10) - Rational(17, 10))*10**-5/250, 8*10**-8)",
        "abs(N(Rational(32, 10)*10**-4/10**(-Rational(25, 10))) - Rational(1, 10)) < 0.002",
        "close(2*10**-2*Rational(139, 10)/10, Rational(278, 10)*10**-3) and close(Rational(278, 10)*10**-3*Rational(1, 10)*180, Rational(5004, 10000))",
    ],
    "bac-d-2009-sn-pc-ex3": [
        "close(sqrt(400), 20) and close(Rational(40, 400), Rational(1, 10))",
        "close(Rational(1, 2)*40*(4*Rational(1, 100))**2, Rational(32, 1000))",
        "abs(N(2*pi*(pi/2)/20) - Rational(1, 2)) < 0.01 and close(Rational(25, 100)/Rational(1, 2), Rational(1, 2))",
        "close(2*pi*Rational(125, 1000)/Rational(1, 2), pi/2) and close(2*pi*Rational(375, 1000)/Rational(1, 2), 3*pi/2)",
    ],
    "bac-d-2009-sn-pc-ex4": [
        "close(Rational(35, 10) - Rational(25, 10), 1) and close(1/(Rational(2, 10)*10), Rational(1, 2)) and close(Rational(25, 10) - 1, Rational(15, 10))",
    ],
}
