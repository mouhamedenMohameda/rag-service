"""Physique-chimie — corrigés des épreuves de 2008 dont l'énoncé est vérifié
dans content/pc_sujets (le corrigé remplace alors le renvoi « tombé au bac »).

Énoncés : repris tels quels de content/pc_sujets/PC_<série>_2008_<session>.md
(vérifiés contre le PDF du sujet).

Corrigés, selon le fichier PC_<série>_2008_<session>_corrige.pdf servi par le site :
- fichier sans restriction d'usage : corrigé transcrit (``source="fichier"``) ;
  une partie absente est rédigée et marquée « *Complément BacUp (non officiel).* » ;
- fichier dont l'auteur interdit la modification ou l'usage commercial, ou pas de
  fichier : corrigé rédigé par BacUp selon les habitudes des correcteurs
  mauritaniens (``source="bacup"``, marqué « *Corrigé BacUp (non officiel).* ») ;
  le fichier ne sert qu'à vérifier les résultats, ses écarts vont dans ``note``.
Chaque application numérique est refaite dans CHECKS (fin de fichier).

Chargement (après simulation) :
    python scripts/load_enonces.py pc_corriges_2008 --apply
    python scripts/load_corrections.py pc_corriges_2008 --apply
"""

from pc_chapitres import AB, GRAV, LAP, MCU, ORG  # noqa: E402,F401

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


# ═══════════════════════════════ D 2008 — session normale ═════════════════════
# Fichier PC_D_2008_sn_corrige.pdf : « Solution » des Annales 2005-2014 de l'IPN,
# sans mention de restriction → corrigés transcrits.

_add("bac-d-2008-sn-pc-ex1", r"""
**Exercice 1**

**1.** Quels alcools obtient-t-on par hydratation du but-1-ène ? On donnera leur formule semi développée, leur nom et leur classe.

**2.** En fait il ne se forme pratiquement qu'un seul alcool A lors de cette hydratation.

Cet alcool A est oxydé par l'ion dichromate en milieu acide pour donner un composé B. Ce composé B réagit avec la 2,4 dinitrophénilhydrazine (DNPH) mais est sans action sur le réactif de Schiff.

**2.1.** Dans quel but utilise-t-on la DNPH lors de l'étude d'un composé ?

Qu'observe-t-on pratiquement lorsque le test est positif.

**2.2.** Répondre aux mêmes questions pour le réactif de Schiff.

Pourquoi doit-on utiliser successivement ces deux réactifs ?

**2.3.** Que peut-on affirmer dans le cas du composé B? Quelle est alors la formule semi développée de l'alcool A ?

**3.** On a écrit, en répondant à la première question, la formule d'un autre alcool A' (qui ne se forme qu'à l'état de traces lors de l'hydratation du but-1-ène).

Quels sont les fonctions et les noms des produits organiques obtenus successivement par oxydation ménagée de ce deuxième alcool A' par l'ion dichromate en milieu acide ? Ecrire les équations bilans correspondantes. On donne : $Cr_2O_7^{2-} / Cr^{3+}$
""", r"""
**1.** Deux alcools peuvent être obtenus par hydratation du but-1-ène $CH_3-CH_2-CH=CH_2$ :
- le butan-1-ol (alcool primaire) : $CH_3-CH_2-CH_2-CH_2OH$ ;
- le butan-2-ol (alcool secondaire) : $CH_3-CH_2-CH(OH)-CH_3$.

**2.1.** La DNPH permet de mettre en évidence la présence du groupement carbonyle $>C=O$, qui se trouve dans les aldéhydes et les cétones. Lorsque le test est positif, on observe un précipité jaune.

**2.2.** Le réactif de Schiff permet de distinguer les aldéhydes des cétones : lorsque le test est positif (aldéhyde), on observe une coloration rose. On utilise successivement ces deux réactifs : d'abord la DNPH, pour mettre en évidence le groupement carbonyle ; si ce test est positif, on fait ensuite le test avec le réactif de Schiff. Si le test de Schiff est positif, on a un aldéhyde ; s'il est négatif, on a une cétone.

**2.3.** Le composé B donne un test positif avec la DNPH mais un test négatif avec le réactif de Schiff : il s'agit d'une cétone. L'alcool A qui a donné une cétone est un alcool secondaire : le butan-2-ol, de formule semi-développée $CH_3-CH_2-CH(OH)-CH_3$.

**3.** L'alcool A' est le butan-1-ol. Par oxydation ménagée, on obtient successivement le butanal (aldéhyde) puis l'acide butanoïque (acide carboxylique).
- Du butan-1-ol au butanal ; demi-équations électroniques :
$C_3H_7-CH_2OH \rightleftharpoons C_3H_7-CHO + 2H^+ + 2e^-$ et $Cr_2O_7^{2-} + 14H^+ + 6e^- \rightleftharpoons 2Cr^{3+} + 7H_2O$, d'où l'équation bilan :
$$Cr_2O_7^{2-} + 3C_3H_7-CH_2OH + 8H^+ \rightarrow 3C_3H_7-CHO + 2Cr^{3+} + 7H_2O$$
- Du butanal à l'acide butanoïque ; demi-équations électroniques :
$C_3H_7-CHO + H_2O \rightleftharpoons C_3H_7-COOH + 2H^+ + 2e^-$ et $Cr_2O_7^{2-} + 14H^+ + 6e^- \rightleftharpoons 2Cr^{3+} + 7H_2O$, d'où l'équation bilan :
$$Cr_2O_7^{2-} + 3C_3H_7-CHO + 8H^+ \rightarrow 3C_3H_7-COOH + 2Cr^{3+} + 4H_2O$$
""", ORG, "fichier")

_add("bac-d-2008-sn-pc-ex2", r"""
**Exercice 2**

On dispose de deux solutions S1 et S2 de deux acides notés respectivement A1H et A2H. Les pH des deux solutions ont la même valeur pH=3. L'un des acides est fort alors que l'autre est faible.

**1.** Calculer le nombre de mole d'ion d'hydronium contenu dans un volume de 20cm3 de chaque solution.

**2.** On dilue $20cm^3$ de chaque solution avec de l'eau pure jusqu'à obtenir $200cm^3$ de solution.

La dilution de la solution S1 donne une solution S'1 de pH1 = 3,5 et celle de S2 donne une solution S'2 de $pH_2$ = 4.

**2.1.** Calculer les nombres $n_1$ et $n_2$ de mole d'ions hydronium contenus respectivement dans les solutions $S'_1$ et $S'_2$.

**2.2.** Identifier la solution initiale correspondant à l'acide fort. En déduire la concentration molaire de cette solution d'acide fort.

**3.** Pour doser la solution initiale d'acide faible, on verse progressivement de la soude de concentration 0,1mol/L sur $20cm^3$ de cette solution jusqu'au point d'équivalence.

En ce point le volume de soude versé est de $11,5cm^3$.

**3.1.** Calculer la concentration molaire de la solution d'acide faible.

**3.2.** Déterminer la valeur du pKa correspondant à l'acide faible.

**3.3.** Calculer le coefficient d'ionisation de l'acide faible dans l'eau avant et après la dilution : les comparer.
""", r"""
**1.** Les deux solutions ayant le même pH, elles contiennent la même quantité d'ions hydronium : $n = [H_3O^+] \times V = 10^{-3} \times 20 \times 10^{-3} = 2 \times 10^{-5}\ \text{mol}$.

**2.1.** Après dilution ($V' = 200\ \text{cm}^3$) :
- $n_1 = 10^{-3{,}5} \times 200 \times 10^{-3} = 6{,}32 \times 10^{-5}\ \text{mol}$ ;
- $n_2 = 10^{-4} \times 200 \times 10^{-3} = 2 \times 10^{-5}\ \text{mol}$.

**2.2.** La quantité d'ions hydronium d'un acide fort ne change pas avec la dilution, car il est totalement dissocié : c'est le cas de l'acide $A_2H$ ($n_2 = n$). Par contre, la dilution d'un acide faible augmente la proportion d'acide ionisé : c'est le cas de l'acide $A_1H$ ($n_1 > n$). La solution d'acide fort est donc $S_2$.

Pour l'acide fort, $pH = -\log C_2 \Rightarrow C_2 = 10^{-pH} = 10^{-3}\ \text{mol/L}$.

**3.1.** À l'équivalence : $n_1 = n_b \Leftrightarrow C_1V_a = C_bV_{bE} \Rightarrow C_1 = \dfrac{C_bV_{bE}}{V_a} = \dfrac{0{,}1 \times 11{,}5}{20} = 5{,}75 \times 10^{-2}\ \text{mol/L}$.

**3.2.** $A_1H + H_2O \rightleftharpoons H_3O^+ + A_1^-$. Espèces dans la solution $S_1$ : $H_3O^+$, $OH^-$, $H_2O$, $A_1H$ et $A_1^-$.
- $[H_3O^+] = 10^{-pH} = 10^{-3}\ \text{mol/L}$ ; $[OH^-] = 10^{pH - 14} = 10^{-11}\ \text{mol/L}$.
- Électroneutralité : $[H_3O^+] = [OH^-] + [A_1^-] \Rightarrow [A_1^-] = [H_3O^+] - [OH^-] \approx 10^{-3}\ \text{mol/L}$.
- Conservation de la matière : $C_1 = [A_1H] + [A_1^-] \Rightarrow [A_1H] = C_1 - [A_1^-] \approx 5{,}65 \times 10^{-2}\ \text{mol/L}$.

La relation d'Henderson donne : $pK_a = pH - \log\dfrac{[A_1^-]}{[A_1H]} = 3 - \log\dfrac{10^{-3}}{5{,}65 \times 10^{-2}} \approx 4{,}75$.

**3.3.** D'une manière générale, $\alpha = \dfrac{[A^-]}{C}$.
- Avant la dilution : $\alpha_1 = \dfrac{[A_1^-]}{C_1} = \dfrac{10^{-pH}}{C_1} = \dfrac{10^{-3}}{5{,}75 \times 10^{-2}} \approx 1{,}74 \times 10^{-2}$.
- Après la dilution : $C'_1 = \dfrac{C_1V_1}{V'_1} = 5{,}75 \times 10^{-3}\ \text{mol/L}$, d'où $\alpha'_1 = \dfrac{10^{-pH'_1}}{C'_1} = \dfrac{10^{-3{,}5}}{5{,}75 \times 10^{-3}} \approx 5{,}5 \times 10^{-2}$.

Comparaison : $\alpha'_1 > \alpha_1$ : la dilution favorise l'ionisation de l'acide faible.
""", AB, "fichier")

_add("bac-d-2008-sn-pc-ex3", r"""
**Exercice 3**

Dans cet exercice, les mouvements étudiés sont rapportés à des repères galiléens. Les mobiles étudiés présentent une répartition à symétrie sphérique.

Donnée : $G = 6,67.10^{-11}$ S.I.

*Figure : Fig 1, mobile B(m) sur une orbite circulaire de rayon r autour de A(MA)*

**1.** Dans un repère, on étudie deux satellites A et B : On suppose que la masse $M_A$ du mobile A est très grande devant celle m du mobile B. Le mobile B tourne autour de A considéré comme étant fixe (voir fig 1).

**1.1.** Montrer que le mouvement de B autour de A est un mouvement circulaire uniforme.

**1.2.** Etablir la relation qui lie la vitesse V du centre d'inertie de B, le rayon r de l'orbite, la masse $M_A$ de A et la constante de gravitation universelle G.

**1.3.** Soit T la période de B autour de A ; Exprimer V en fonction de T et r , en déduire la relation $\dfrac{r^3}{T^2} = kM_A$ et donner l'expression de k en fonction de G.

**2.** Un satellite artificiel tourne autour de la terre (dont la masse $M_T = 5,98.10^{24}$kg) dans une orbite de rayon $r = 42,3.10^3$km.

**2.1.** Calculer la période de ce satellite artificiel. Comment appelle-t-on ce type de satellite, s'il tourne dans le plan de l'équateur et dans le même sens de rotation de la terre?

**2.2.** Tous les satellites se trouvant sur cette orbite ont-ils la même vitesse ? La même masse ? Justifier.

**3.** Sachant que la terre décrit autour du soleil en 365,25 jours une orbite de rayon $r' = 1,496.10^8$km.

Calculer la masse $M_S$ du soleil.
""", r"""
**1.1.** En appliquant la R.F.D. à B : $\sum \vec{F}_{ext} = m\vec{a} \Leftrightarrow \vec{F} = m\vec{a}$, où $\vec{F}$ est la force de gravitation, dirigée vers A.
- En projetant sur la tangente : $a_t = 0 \Rightarrow V = cste$, mouvement uniforme.
- En projetant sur la normale : $a_n = \dfrac{F}{m}$ avec $F = \dfrac{GM_Am}{r^2}$ et $a_n = \dfrac{V^2}{r}$, d'où $r = \dfrac{GM_A}{V^2} = cste$ : la trajectoire est circulaire.

Le mouvement de B est circulaire uniforme.

**1.2.** $a_n = \dfrac{V^2}{r}$ et $a_n = \dfrac{F}{m} = \dfrac{GM_A}{r^2} \Rightarrow V = \sqrt{\dfrac{GM_A}{r}}$

**1.3.** $T = \dfrac{2\pi}{\omega}$ avec $\omega = \dfrac{V}{r}$, donc $T = \dfrac{2\pi r}{V} \Rightarrow V = \dfrac{2\pi r}{T}$.

On a $T = 2\pi\dfrac{r}{V}$ avec $V = \sqrt{\dfrac{GM_A}{r}}$, donc $T = 2\pi r\sqrt{\dfrac{r}{GM_A}} \Leftrightarrow T^2 = \dfrac{4\pi^2r^3}{GM_A} \Rightarrow \dfrac{r^3}{T^2} = \dfrac{GM_A}{4\pi^2} = kM_A$, avec $k = \dfrac{G}{4\pi^2}$.

**2.1.** $T = 2\pi r\sqrt{\dfrac{r}{GM_T}} = 2\pi \times 42{,}3 \times 10^6 \times \sqrt{\dfrac{42{,}3 \times 10^6}{6{,}67 \times 10^{-11} \times 5{,}98 \times 10^{24}}} \approx 8{,}66 \times 10^4\ \text{s} \approx 24\ \text{h}$.

La période étant égale à celle de la Terre, si le satellite tourne dans le plan de l'équateur et dans le même sens de rotation que la Terre, il est dit géostationnaire.

**2.2.** Les satellites se trouvant sur cette orbite ont tous la même vitesse, car l'expression $V = \sqrt{\dfrac{GM_T}{r}}$ ne dépend que du rayon de l'orbite ; mais leurs masses peuvent être différentes, puisque la vitesse ne dépend pas de la masse du satellite.

**3.** $T' = 2\pi r'\sqrt{\dfrac{r'}{GM_S}} \Leftrightarrow T'^2 = \dfrac{4\pi^2r'^3}{GM_S} \Rightarrow M_S = \dfrac{4\pi^2r'^3}{T'^2G}$

A.N. ($T' = 365{,}25 \times 86400\ \text{s}$, $r' = 1{,}496 \times 10^{11}\ \text{m}$) : $M_S \approx 1{,}99 \times 10^{30}\ \text{kg} \approx 2 \times 10^{30}\ \text{kg}$.
""", GRAV, "fichier", note="Le fichier donne T ≈ 86 662 s ; le calcul donne 86 552 s ≈ 8,66.10^4 s (même conclusion).")

_add("bac-d-2008-sn-pc-ex4", r"""
**Exercice 4**

Des ions potassium $^{A_1}_{19}K^+$ et $^{A_2}_{19}K^+$ pénètrent par l'ouverture $O_1$ suivant l'axe $O_1x$ avec la vitesse $\vec{V_C}$ (voir fig 2).

Ils passent entre deux plaques parallèles $P_1$ et $P_2$ distante de d et qui permettent d'obtenir un champ électrique $\vec{E}$ crée par une tension $U=V_{P_1} - V_{P_2}$ .

*Figure : Fig 2, plaques P1 (−) et P2 (+), champs $\vec{B_0}$ et $\vec{E}$ entre les plaques, sortie en O vers une zone de champ $\vec{B}$ sortant*

Dans toute la région où règne le champ électrique $\vec{E}$ , on produit également un champ magnétique uniforme $\vec{B_0}$ perpendiculaire à $\vec{E}$ et à $O_1x$.

**1.** Montrer que les ions dont la vitesse est $V_C = \dfrac{E}{B_0}$ ne sont pas déviés et sortent par l'ouverture O.

Calculer $V_C$ pour $B_0 = 10^{-1}$T; d = 5cm et U = 500V.

**2.** Les ions $^{A_1}_{19}K^+$ de masse $m_1$ et de charge q sortent du trou O à l'origine des dates avec la vitesse $\vec{V_0}$ en pénétrant dans un champ magnétique uniforme $\vec{B}$ perpendiculaire au plan de la figure et d'intensité B=0,5T(voir fig 2). Le mouvement de l'ion est supposé dans le vide et sa vitesse $\vec{V_0}$ d'entrée dans le champ magnétique a pour module $V_0=10^5$ m/s.

**2.1.** Déterminer les caractéristiques de la force magnétique $\vec{F_m}$ exercée, en O sur l'ion. Comparer l'intensité $F_m$ de cette force à celle du poids de l'ion. Que peut-on conclure.

On donne : $A_1$=39 ; $e=1,6.10^{-19}$C ; $m_n = m_p = 1,67.10^{-27}$kg.

**2.2.** En appliquant la R.F.D à l'ion à une date t quelconque, montrer que le vecteur accélération est à tout instant perpendiculaire au vecteur vitesse. En déduire que le module du vecteur vitesse reste constant au cours du mouvement.

**2.3.** Exprimer, à une date t quelconque, le rayon r de la trajectoire de l'ion en fonction de m, B, $V_0$ et e. Calculer r. Que peut-on dire quant à la nature du mouvement de l'ion ?
""", r"""
**1.** Les ions sont soumis à deux forces, magnétique et électrique, de sens opposés (poids négligeable). Pour qu'ils sortent par le trou O, leur mouvement doit être rectiligne : $\sum \vec{F}_{ext} = m\vec{a}$ ; en projetant sur $Ox$, $0 = ma \Rightarrow a = 0$ (mouvement rectiligne uniforme), et sur la verticale les deux forces se compensent :
$$F_m = F_e \Leftrightarrow |q|V_CB_0 = |q|E \Rightarrow V_C = \frac{E}{B_0}$$
Calcul de $V_C$ : $V_C = \dfrac{E}{B_0} = \dfrac{U}{B_0d} = \dfrac{500}{0{,}1 \times 0{,}05} = 10^5\ \text{m/s}$.

**2.1.** Les caractéristiques de $\vec{F}_m = q\vec{V}_0 \wedge \vec{B}$ en O :
- origine : le point O ;
- direction : $\vec{F}_m \perp \vec{V}_0$ et $\vec{F}_m \perp \vec{B}$, donc $\vec{F}_m$ est verticale ;
- sens : d'après la règle de la main droite ($q > 0$, $\vec{B}$ sortant), $\vec{F}_m$ est dirigée vers le bas ;
- module : $F_m = qV_0B = 1{,}6 \times 10^{-19} \times 10^5 \times 0{,}5 = 8 \times 10^{-15}\ \text{N}$.

Comparaison entre $F_m$ et P : $\dfrac{F_m}{P} = \dfrac{8 \times 10^{-15}}{39 \times 1{,}67 \times 10^{-27} \times 10} \approx 1{,}23 \times 10^{10}$ : $F_m$ étant très grande devant le poids P, ce dernier est négligeable.

**2.2.** $\sum \vec{F}_{ext} = m\vec{a} \Leftrightarrow \vec{F}_m = m\vec{a} \Rightarrow \vec{a} = \dfrac{\vec{F}_m}{m}$ : $\vec{a}$ est colinéaire à $\vec{F}_m$, et comme $\vec{F}_m \perp \vec{V}$, alors $\vec{a} \perp \vec{V}$ à tout instant. Comme $\vec{a} \perp \vec{V}$, $a_t = \dfrac{dV}{dt} = 0 \Rightarrow V = cste$.

**2.3.** Comme $a_n = \dfrac{V^2}{r} = \dfrac{F_m}{m} = \dfrac{qVB}{m} \Rightarrow r = \dfrac{mV}{qB}$, or $q = e$, soit $r = \dfrac{mV_0}{eB}$.

A.N. : $r = \dfrac{39 \times 1{,}67 \times 10^{-27} \times 10^5}{1{,}6 \times 10^{-19} \times 0{,}5} \approx 8{,}1 \times 10^{-2}\ \text{m}$.

Comme r et V sont constants, le mouvement est circulaire uniforme.
""", MCU, "fichier", chapitres=[LAP])


CHECKS = {
    "bac-d-2008-sn-pc-ex2": [
        "close(10**-3*20*10**-3, 2*10**-5) and abs(N(10**(-Rational(35, 10))*200*10**-3) - Rational(632, 100)*10**-5) < 10**-7 and close(10**-4*200*10**-3, 2*10**-5)",
        "close(Rational(1, 10)*Rational(115, 10)/20, Rational(575, 100)*10**-2)",
        "abs(N(3 - log(10**-3/(Rational(565, 100)*10**-2), 10)) - Rational(475, 100)) < 0.01",
        "abs(N(10**-3/(Rational(575, 100)*10**-2)) - Rational(174, 100)*10**-2) < 10**-4 and abs(N(10**(-Rational(35, 10))/(Rational(575, 100)*10**-3)) - Rational(55, 10)*10**-2) < 10**-3",
    ],
    "bac-d-2008-sn-pc-ex3": [
        "abs(N(2*pi*Rational(423, 10)*10**6*sqrt(Rational(423, 10)*10**6/(Rational(667, 100)*10**-11*Rational(598, 100)*10**24))) - 86600) < 100",
        "abs(N(4*pi**2*(Rational(1496, 1000)*10**11)**3/((Rational(36525, 100)*86400)**2*Rational(667, 100)*10**-11)) - Rational(199, 100)*10**30) < 10**28",
    ],
    "bac-d-2008-sn-pc-ex4": [
        "close(500/(Rational(1, 10)*Rational(5, 100)), 10**5) and close(Rational(16, 10)*10**-19*10**5*Rational(1, 2), 8*10**-15)",
        "abs(N(8*10**-15/(39*Rational(167, 100)*10**-27*10)) - Rational(123, 100)*10**10) < 10**8",
        "abs(N(39*Rational(167, 100)*10**-27*10**5/(Rational(16, 10)*10**-19*Rational(1, 2))) - Rational(81, 1000)) < 0.001",
    ],
}
