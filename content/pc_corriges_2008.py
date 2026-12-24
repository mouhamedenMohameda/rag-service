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


# ═══════════════════════════════ D 2008 — session complémentaire ═══════════════
# Fichier PC_D_2008_sc_corrige.pdf : « Solution » des Annales 2005-2014 de l'IPN,
# sans mention de restriction → corrigés transcrits.

_add("bac-d-2008-sc-pc-ex1", r"""
**Exercice 1**

L'oxydation des ions iodure $I^-$ par l'eau oxygénée $H_2O_2$ est une réaction lente.

On donne les potentiels standards des couples redox: $E_{I_2/I^-} = 0,55V$ et $E_{H_2O_2/H_2O} = 1,77V$ .

A l'instant t=0, on mélange 3mLd'acide sulfurique de concentration 2mol/L avec 9mLd'une solution d'iodure de potassium de concentration $10^{-1}$mol/L et 3ml d'eau oxygénée de concentration $1,25.10^{-1}$mol/L.

A différents instants, on mesure les concentrations du diiode formé pour représenter la courbe $[I_2] = f(t)$.

*Figure : courbe $[I_2]$ (mmol/L) en fonction de t(min) de 0 à 400, valeurs 5 à 25, asymptote à 25 mmol/L*

**1.** Ecrire l'équation bilan de la réaction.

**2.1.** Calculer à t=0, les concentrations initiales $[I^-]_0$ des ions iodure et $[H_2O_2]_0$ de l'eau oxygénée. Préciser le réactif limitant.

*D'après la courbe :* $[I_2]$ en mmol/L, $t$ en min ; la courbe part de l'origine et tend vers l'asymptote $[I_2] = 25\ \text{mmol/L}$, atteinte vers $t = 300\ \text{min}$ ; la tangente à $t = 200\ \text{min}$ passe par les points A ($0$ ; $14$) et B ($300$ ; $27$) (lecture approchée).

**2.2.** Définir la vitesse instantanée de formation du diiode. La calculer à l'instant t=200min.

Comment varie la vitesse et quel est le facteur cinétique agissant ?

**3.** Déterminer la concentration du diiode après un temps infini. On la représentera par $[I_2]_∞$.

Ce résultat est-il en accord avec la courbe ?

**4.** Déterminer le temps de demi réaction $t_{1/2}$.
""", r"""
**1.** Les demi-équations électroniques : $2I^- \rightleftharpoons I_2 + 2e^-$ et $H_2O_2 + 2e^- + 2H^+ \rightleftharpoons 2H_2O$ ($H_2O_2$, de potentiel plus élevé, oxyde $I^-$).

L'équation bilan : $2I^- + H_2O_2 + 2H^+ \rightarrow I_2 + 2H_2O$

**2.1.** Calcul des concentrations initiales (volume total $V_1 + V_2 + V_3 = 15\ \text{mL}$) :
- $[I^-]_0 = \dfrac{C_2V_2}{V_1 + V_2 + V_3} = \dfrac{10^{-1} \times 9}{15} = 6 \times 10^{-2}\ \text{mol/L}$ ;
- $[H_2O_2]_0 = \dfrac{C_3V_3}{V_1 + V_2 + V_3} = \dfrac{1{,}25 \times 10^{-1} \times 3}{15} = 2{,}5 \times 10^{-2}\ \text{mol/L}$.

Détermination du réactif limitant : $\dfrac{[H_2O_2]_0}{1} = 2{,}5 \times 10^{-2} < \dfrac{[I^-]_0}{2} = 3 \times 10^{-2}$ : le réactif limitant est l'eau oxygénée $H_2O_2$ (l'acide est en large excès).

**2.2.** La vitesse instantanée de formation de $I_2$ est la dérivée de sa concentration par rapport au temps : $V(I_2) = \dfrac{d[I_2]}{dt}$ ; elle correspond au coefficient directeur de la tangente à la courbe au point d'abscisse $t$. À $t = 200\ \text{min}$ :
$$V = \frac{[I_2]_B - [I_2]_A}{t_B - t_A} = \frac{(27 - 14) \times 10^{-3}}{300} \approx 4{,}3 \times 10^{-5}\ \text{mol.L}^{-1}.\text{min}^{-1}$$
La vitesse de formation de $I_2$ diminue au cours du temps ; le facteur cinétique agissant est la concentration des réactifs, qui diminue.

**3.** La concentration de $I_2$ à l'infini correspond à la disparition totale du réactif limitant : $[I_2]_\infty = [H_2O_2]_0 = 2{,}5 \times 10^{-2}\ \text{mol/L}$. Ce résultat est en accord avec la courbe, qui admet une asymptote horizontale d'ordonnée 25 mmol/L.

**4.** Le temps de demi-réaction est la durée au bout de laquelle $[I_2] = \dfrac{[I_2]_\infty}{2} = 12{,}5\ \text{mmol/L}$ ; d'après le graphe, $t_{1/2} \approx 75\ \text{min}$.
""", CIN, "fichier")

_add("bac-d-2008-sc-pc-ex2", r"""
**Exercice 2**

On prendra $Ke=10^{-14}$ à 25°C.

Soit S une solution d'acide méthanoïque HCOOH de concentration molaire volumique $C_a$=0,1mol/L.

**1.** Ecrire l'équation de la réaction qui accompagne la mise en solution de cet acide dans l'eau pure.

**2.** Un volume $V_a$=30mL de la solution S est dosé à l'aide d'une solution d'hydroxyde de sodium de concentration $C_b$=0,1mol/L. Lors de l'addition de la solution basique au contenu du Becher, a lieu la réaction d'équation : $HCOOH + OH^- \rightarrow HCOO^- + H_2O$

Il a été possible de tracer la courbe de variation du pH du mélange réactionnel au cours du dosage en fonction du volume $V_b$ de la solution basique ajouté. On porte dans le tableau suivant les résultats des mesures relatives seulement à deux points de la courbe.

| Volume de la solution basique ajoutée | pH du mélange réactionnel | Nature du point |
|---|---|---|
| 30 | 8,25 | Point d'équivalence |
| 15 | 3,8 | Point de demi équivalence |

**2.1.** Définir l'équivalence acido-basique. En déduire la valeur $V_{béq}$ (volume de la base à l'équivalence).

**2.2.** Montrer qu'à la demi-équivalence, le pH du mélange est égal au pKa du couple $HCOOH/HCOO^-$. En déduire la valeur du pKa de ce couple.

**2.3.** Pour permettre une bonne immersion de l'électrode du pH-mètre dans le mélange réactionnel, on ajoute 40mL d'eau pure sur 30mL de la solution acide contenue dans le Becher et on refait les mesures effectuées au cours du dosage.

Préciser en le justifiant si, à la suite de cette dilution ; le volume de la solution basique ajoutée pour atteindre l'équivalence et le pH du mélange réactionnel à la demi-équivalence, restent inchangés, subissent une augmentation ou une diminution.

**3.** A 10mL de la solution initiale S, on ajoute maintenant une solution de méthanoate de sodium HCOONa de concentration molaire volumique C=1mol/L jusqu'à obtenir un pH du mélange réactionnel égal à 6. Le volume ajouté est alors 158mL.

**3.1.** Calculer les concentrations des espèces chimiques, autres que l'eau, présentes dans le mélange réactionnel.

**3.2.** Retrouver la valeur du pKa du couple $HCOOH/HCOO^-$ .
""", r"""
**1.** L'équation de dissolution de HCOOH dans l'eau pure : $HCOOH + H_2O \rightleftharpoons HCOO^- + H_3O^+$

**2.1.** L'équivalence acido-basique est atteinte lorsque les réactifs ont été mélangés dans les proportions stœchiométriques : la quantité d'ions $OH^-$ versée est égale à la quantité d'acide initiale ($C_aV_a = C_bV_{béq}$). D'après le tableau, $V_{béq} = 30\ \text{mL}$.

**2.2.** À la demi-équivalence, $pH = 3{,}8$ et $V' = \dfrac{V_{béq}}{2} = 15\ \text{mL}$ ($V_s = 45\ \text{mL}$). Espèces dans le mélange : $H_3O^+$, $OH^-$, $H_2O$, $Na^+$, $HCOOH$ et $HCOO^-$.
- $[H_3O^+] = 10^{-3{,}8} = 1{,}6 \times 10^{-4}\ \text{mol/L}$ ; $[OH^-] = 10^{3{,}8 - 14} = 6{,}3 \times 10^{-11}\ \text{mol/L}$ ; $[Na^+] = \dfrac{C_bV'}{V_s} = \dfrac{0{,}1 \times 15}{45} = 3{,}3 \times 10^{-2}\ \text{mol/L}$.
- Électroneutralité : $[H_3O^+] + [Na^+] = [OH^-] + [HCOO^-]$ ; or $[OH^-] \ll [H_3O^+] \ll [Na^+]$, donc $[HCOO^-] \approx [Na^+] = 3{,}3 \times 10^{-2}\ \text{mol/L}$.
- Conservation de la matière : $\dfrac{C_aV_a}{V_s} = [HCOOH] + [HCOO^-] \Rightarrow [HCOOH] = \dfrac{0{,}1 \times 30}{45} - 3{,}3 \times 10^{-2} = 3{,}3 \times 10^{-2}\ \text{mol/L}$.

Comme $[HCOO^-] = [HCOOH]$, $pH = pK_a + \log\dfrac{[HCOO^-]}{[HCOOH]} = pK_a$, d'où $pK_a = 3{,}8$.

**2.3.**
- Le volume de base versé à l'équivalence ne change pas : après dilution, $C'_aV'_a = C_aV_a$ (la quantité d'acide est la même), donc $C_aV_a = C_bV'_{béq}$ ; en comparant avec $C_aV_a = C_bV_{béq}$ avant la dilution, $V'_{béq} = V_{béq}$.
- Le pH à la demi-équivalence ne change pas : il reste égal au pKa, qui ne dépend que de la température.

**3.1.** Volume du mélange : $V_s = 10 + 158 = 168\ \text{mL}$. Espèces : $H_3O^+$, $OH^-$, $Na^+$, $HCOOH$ et $HCOO^-$.
- $[H_3O^+] = 10^{-pH} = 10^{-6}\ \text{mol/L}$ ; $[OH^-] = 10^{pH - 14} = 10^{-8}\ \text{mol/L}$ ;
- $[Na^+] = \dfrac{CV_b}{V_s} = \dfrac{1 \times 158}{168} = 9{,}4 \times 10^{-1}\ \text{mol/L}$ ;
- électroneutralité, en négligeant $[H_3O^+]$ et $[OH^-]$ : $[HCOO^-] = [Na^+] = 9{,}4 \times 10^{-1}\ \text{mol/L}$ ;
- conservation de la matière : $\dfrac{C_aV_a + CV_b}{V_s} = [HCOOH] + [HCOO^-] \Rightarrow [HCOOH] = \dfrac{C_aV_a}{V_s} = \dfrac{0{,}1 \times 10}{168} \approx 6 \times 10^{-3}\ \text{mol/L}$.

**3.2.** La relation d'Henderson donne : $pK_a = pH - \log\dfrac{[HCOO^-]}{[HCOOH]} = 6 - \log\dfrac{0{,}94}{6 \times 10^{-3}} \approx 3{,}8$.
""", AB, "fichier", note="Écart corrigé en 3.1 : [OH-] = 10^(6−14) = 10^-8 mol/L (le fichier écrit 10^-10 mol/L). Définition de l'équivalence complétée.")

_add("bac-d-2008-sc-pc-ex3", r"""
**Exercice 3**

Un mobile de masse m=200g est lâché sans vitesse initiale au point A sur une table inclinée d'un angle α = 20° par rapport au plan horizontal. On suppose que le mobile est soumis au cours du mouvement à une force de frottement constante $\vec{f}$ s'opposant à ce dernier et parallèle à la trajectoire.

*Figure : plan incliné AB d'angle α, axe horizontal Bx, axe vertical By vers le bas, sol à la hauteur h sous B, point P au sol*

**1.1.** Etablir l'expression littérale de l'accélération $a_1$ du centre d'inertie du mobile. En déduire la nature de son mouvement.

**1.2.** En déduire l'expression littérale de l'accélération $a_2$ si le frottement est négligeable. Calculer sa valeur numérique dans ce cas.

**2.** On a relevé les distances parcourues par le centre d'inertie du mobile au cours du temps, à partir de l'instant initial t=0.

| t(s) | 0,05 | 0,12 | 0,18 | 0,24 | 0,30 | 0,36 |
|---|---|---|---|---|---|---|
| d(cm) | 0,3 | 1,1 | 2,5 | 4,45 | 6,95 | 10 |

**2.1.** La représentation $d=f(t^2)$ donne une droite. Calculer la valeur numérique de l'accélération $a_1$ du mouvement. L'expérience met-elle en évidence l'existence d'une force de frottement ? si oui calculer son intensité f.

**2.2.** Calculer la distance d=AB si la durée du mouvement entre A et B est t=0,42s.

**3.** Au point B le mobile quitte le plan incliné et tombe au sol situé à la distance h=2m en dessous du plan horizontal passant par B.

**3.1.** Déterminer les équations horaires du mouvement du mobile suivant les axes Bx et By.

**3.2.** Calculer la durée de chute.
""", r"""
**1.1.** $\sum \vec{F}_{ext} = m\vec{a}_1 \Leftrightarrow \vec{P} + \vec{R} + \vec{f} = m\vec{a}_1$. Par projection sur $\vec{AB}$ : $-f + P\sin\alpha = ma_1 \Rightarrow a_1 = g\sin\alpha - \dfrac{f}{m} = cste$ : le mouvement est rectiligne uniformément varié (accéléré).

**1.2.** Si $f = 0$, l'expression devient $a_2 = g\sin\alpha = 10 \times \sin 20° = 3{,}4\ \text{m/s}^2$.

**2.1.** Le mobile part sans vitesse : $d = \dfrac{1}{2}a_1t^2$, et la droite $d = f(t^2)$ a pour coefficient directeur $\dfrac{a_1}{2}$. Avec les valeurs du tableau (par exemple $t = 0{,}30\ \text{s}$, $d = 6{,}95\ \text{cm}$) :
$$a_1 = \frac{2d}{t^2} = \frac{2 \times 6{,}95 \times 10^{-2}}{0{,}30^2} \approx 1{,}54\ \text{m/s}^2$$
Comme $a_1 < a_2$, il y a des frottements : $a_1 = g\sin\alpha - \dfrac{f}{m} \Rightarrow f = m(g\sin\alpha - a_1) = 0{,}2 \times (3{,}42 - 1{,}54) \approx 0{,}38\ \text{N}$.

**2.2.** $AB = \dfrac{1}{2}a_1t^2 = \dfrac{1}{2} \times 1{,}54 \times 0{,}42^2 \approx 0{,}136\ \text{m} = 13{,}6\ \text{cm}$.

**3.1.** Au point B, $V_B = a_1t = 1{,}54 \times 0{,}42 \approx 0{,}65\ \text{m/s}$, dirigée suivant AB (angle $\alpha$ au-dessous de l'horizontale). Conditions initiales : $x_0 = 0$, $y_0 = 0$, $V_{Bx} = V_B\cos\alpha$, $V_{By} = V_B\sin\alpha$ (axe $By$ orienté vers le bas).

En appliquant la R.F.D. : $\sum \vec{F}_{ext} = m\vec{a} \Leftrightarrow \vec{P} = m\vec{a}$, d'où $a_x = 0$ et $a_y = g$ :
$$x = V_B\cos\alpha\,t = 0{,}61\,t \quad (1) \qquad y = \frac{1}{2}gt^2 + V_B\sin\alpha\,t = 5t^2 + 0{,}22\,t \quad (2)$$

**3.2.** Au sol, $y_P = h = 2\ \text{m}$ : $5t^2 + 0{,}22\,t - 2 = 0$, d'où (racine positive) $t \approx 0{,}61\ \text{s}$.
""", CH, "fichier", chapitres=[MCU], note="Écart corrigé en 2 : le tableau donne a1 = 2d/t² ≈ 1,54 m/s² (le fichier écrit 1,67 m/s²), d'où f ≈ 0,38 N (au lieu de 0,35 N), AB ≈ 13,6 cm et VB ≈ 0,65 m/s (au lieu de 0,7 m/s) ; la durée de chute reste 0,61 s. On prend g = 10 m/s² comme le fichier.")

_add("bac-d-2008-sc-pc-ex4", r"""
**Exercice 4**

On relie l'extrémité O d'une lame vibrante à une corde tendue de longueur OO'=2m. La lame vibrante subit des oscillations sinusoïdales verticales de fréquence N=100Hz et d'amplitude a=3mm. Ces vibrations se propagent le long de la corde sans amortissement ni réflexion avec une célérité c = 20m/s.

**1.** Calculer la longueur de l'onde λ.

**2.** Décrire le phénomène observé au moment où la corde est éclairée par un stroboscope dont les fréquences prennent les valeurs: Ne = 200 Hz ; Ne = 25 Hz ; Ne = 50 Hz et Ne = 102 Hz.

**3.** En considérant l'origine des temps l'instant où O passe par sa position d'équilibre dans le sens positif ; écrire l'équation horaire $y_O$ du mouvement de la source O et donner l'élongation $y_M$ d'un point M situé à la distance x de la source O.

**4.** Déterminer l'expression des abscisses des points qui vibrent en phase avec la source O, préciser leur nombre et la valeur de l'abscisse du point le plus proche de O.

**5.** Mêmes questions pour les points qui vibrent en opposition de phase avec O.

**6.** Représenter l'aspect de la corde à l'instant t = 0,03s.
""", r"""
**1.** $\lambda = \dfrac{c}{N} = \dfrac{20}{100} = 0{,}2\ \text{m}$

**2.** La corde paraît unique et immobile si $N = kN_e$ ($k$ entier).
- $N_e = 200\ \text{Hz}$ ($N = \dfrac{N_e}{2}$) : on observe deux cordes immobiles (aspect dédoublé).
- $N_e = 25\ \text{Hz}$ ($N = 4N_e$) : la corde paraît unique et immobile.
- $N_e = 50\ \text{Hz}$ ($N = 2N_e$) : la corde paraît unique et immobile.
- $N_e = 102\ \text{Hz}$ ($N_e$ légèrement supérieure à N) : la corde paraît unique, en mouvement ralenti dans le sens contraire du mouvement réel.

**3.** Le mouvement étant sinusoïdal : $y_O = a\cos(\omega t + \varphi)$, avec $\omega = 2\pi N = 200\pi\ \text{rad/s}$ et $a = 3 \times 10^{-3}\ \text{m}$. À $t = 0$ : $y_0 = a\cos\varphi = 0$ et $V_0 = -a\omega\sin\varphi > 0$, donc $\cos\varphi = 0$, $\sin\varphi = -1$ et $\varphi = -\dfrac{\pi}{2}$ :
$$y_O = 3 \times 10^{-3}\cos\left(200\pi t - \frac{\pi}{2}\right)$$
Pour un point M situé à la distance $x$ de O (pour $t \geq \dfrac{x}{c}$) :
$$y_M = 3 \times 10^{-3}\cos\left(200\pi t - \frac{\pi}{2} - \frac{2\pi x}{\lambda}\right)$$

**4.** Points vibrant en phase avec O : $\Delta\varphi = \varphi_O - \varphi_M = \dfrac{2\pi x}{\lambda} = 2k\pi \Leftrightarrow x = k\lambda$. Le point le plus proche de O correspond à $k = 1$ : $x = \lambda = 0{,}2\ \text{m}$.

Nombre de points : $0 < x \leq OO' \Leftrightarrow 0 < k\lambda \leq 2 \Leftrightarrow 0 < k \leq 10$, soit 10 points.

**5.** Points vibrant en opposition de phase avec O : $\dfrac{2\pi x}{\lambda} = (2k + 1)\pi \Leftrightarrow x = (2k + 1)\dfrac{\lambda}{2}$. Le point le plus proche de O correspond à $k = 0$ : $x = \dfrac{\lambda}{2} = 0{,}1\ \text{m}$.

Nombre de points : $0 < (2k + 1)\dfrac{\lambda}{2} \leq 2 \Leftrightarrow 0 \leq k \leq 9{,}5$, donc $k \in \{0, 1, \ldots, 9\}$ : 10 points.

**6.** À $t_1 = 0{,}03\ \text{s}$, l'onde a parcouru $x = ct_1 = 0{,}6\ \text{m} = 3\lambda$. Pour $0 \leq x \leq 0{,}6\ \text{m}$ :
$$y = a\cos\left(200\pi \times 0{,}03 - \frac{\pi}{2} - \frac{2\pi x}{\lambda}\right) = a\cos\left(\frac{2\pi x}{\lambda} + \frac{\pi}{2}\right)$$

| x | 0 | λ/4 | λ/2 | 3λ/4 | λ |
|---|---|---|---|---|---|
| y | 0 | −a | 0 | +a | 0 |

L'aspect de la corde est une sinusoïde d'amplitude 3 mm et de période spatiale 20 cm sur trois longueurs d'onde (de O à $x = 0{,}6\ \text{m}$) ; au-delà, la corde est encore au repos.
""", OND, "fichier", note="Écart corrigé en 5 : k va de 0 à 9, soit 10 points en opposition de phase (le fichier en compte 9). La courbe du fichier est décrite par son tableau de valeurs.")


# ═══════════════════════════════ C 2008 — session normale ═════════════════════
# Recueil IPN « Corrigé des sujets du baccalauréat 7e C 2002-2012 »
# (PC_C_recueil_2002-2012_corrige.pdf, p. 103-109), sans restriction d'usage →
# corrigés transcrits.

_add("bac-c-2008-sn-pc-ex1", r"""
**Exercice 1**

**1.** Quels alcools obtient-t-on par hydratation du but-1-ène ? On donnera leur formule semi développée, leur nom et leur classe.

**2.** En fait il ne se forme pratiquement qu'un seul alcool A lors de cette hydratation.

Cet alcool A est oxydé par l'ion dichromate en milieu acide pour donner un composé B. Ce composé B réagit avec la 2,4 dinitrophénilhydrazine (DNPH) mais est sans action sur le réactif de Schiff.

**2.1.** Dans quel but utilise-t-on la DNPH lors de l'étude d'un composé ?

Qu'observe-t-on pratiquement lorsque le test est positif.

**2.2.** Répondre aux mêmes questions pour le réactif de Schiff.

Pourquoi doit-on utiliser successivement ces deux réactifs ?

**2.3.** Que peut-on affirmer dans le cas du composé B? Quelle est alors la formule semi développée de l'alcool A ?

""", r"""
**1.** Deux alcools peuvent être obtenus par hydratation du but-1-ène $CH_3-CH_2-CH=CH_2$ :
- le butan-1-ol (alcool primaire) : $CH_3-CH_2-CH_2-CH_2OH$ ;
- le butan-2-ol (alcool secondaire) : $CH_3-CH_2-CH(OH)-CH_3$.

**2.1.** L'utilisation de la DNPH lors de l'étude d'un composé permet de mettre en évidence la présence du groupement carbonyle $C=O$, qui se trouve dans les aldéhydes et les cétones. Lorsque le test est positif, on observe un précipité jaune.

**2.2.** Le réactif de Schiff permet de distinguer les aldéhydes des cétones : lorsque ce test est positif (aldéhyde), on observe une coloration rose.

On utilise successivement ces deux réactifs : d'abord la DNPH, pour mettre en évidence le groupement carbonyle ; si ce test est positif, on fait ensuite le test avec le réactif de Schiff. S'il est positif, on a un aldéhyde ; s'il est négatif, on a une cétone.

**2.3.** Le composé B donne un test positif avec la DNPH mais un test négatif avec le réactif de Schiff : il s'agit d'une cétone.

L'alcool A qui a donné une cétone est un alcool secondaire : il s'agit du butan-2-ol, $CH_3-CH_2-CH(OH)-CH_3$.
""", ORG, "fichier")

_add("bac-c-2008-sn-pc-ex2", r"""
**Exercice 2**

**1.** L'acide nitrique $HNO_3$ est un acide fort.

**1.1.** Ecrire l'équation bilan de la réaction de dissolution de l'acide nitrique dans l'eau.

**1.2.** Un flacon commercial de 1L d'acide nitrique de densité 1,2 contient en masse 76% de $HNO_3$.

Quelle est la concentration C de l'acide nitrique?

**1.3.** On veut préparer deux litres de solution d'acide nitrique de pH=1,5. Quel volume de solution commerciale faut-il utiliser pour cela?'

**2.** On dissout 2,46g de cristaux d'éthanoate de sodium $CH_3COONa$ dans 0,3L d'eau distillée.

**2.1.** Calculer la concentration de la solution ainsi obtenue.

**2.2.** Le pH de cette solution vaut 8,9 à 25°C, l'éthanoate de sodium est-il une base faible ou forte ? Justifier la réponse.

**2.3.** Ecrire l'équation de la réaction entre l'éthanoate de sodium et l'eau. Préciser les couples acide-base mis en jeu dans la réaction.

Données : H : 1g/mol ; O : 16g/mol ; N : 14g/mol ; $ρ_{eau}$ =1g/$cm^3$ ; Na :23g/mol.

""", r"""
**1.1.** $HNO_3 + H_2O \rightarrow H_3O^+ + NO_3^-$

**1.2.** $C = \dfrac{n}{V} = \dfrac{m_e}{MV}$ avec $m_e = \dfrac{76}{100}\rho V = \dfrac{76}{100}Vd\rho_{eau}$, soit $C = \dfrac{76\,d\rho_{eau}}{100M} = \dfrac{76 \times 1{,}2 \times 1000}{100 \times 63} \approx 14{,}5\ \text{mol/L}$.

**1.3.** Dilution : $CV_i = C_fV_f \Rightarrow V_i = \dfrac{C_fV_f}{C}$ avec $C_f = 10^{-pH} = 10^{-1{,}5}\ \text{mol/L}$ (acide fort) et $V_f = 2\ \text{L}$ :
$$V_i = \frac{10^{-1{,}5} \times 2}{14{,}5} \approx 4{,}36 \times 10^{-3}\ \text{L}$$

**2.1.** $C_b = \dfrac{n}{V}$ or $n = \dfrac{m}{M} \Rightarrow C_b = \dfrac{m}{MV}$ avec $M = 82\ \text{g/mol}$ : $C_b = \dfrac{2{,}46}{82 \times 0{,}3} = 10^{-1}\ \text{mol/L}$.

**2.2.** Pour une base forte, on aurait $pH = 14 + \log C_b = 13$. Ici $pH = 8{,}9 \neq 13$ : l'ion éthanoate est une base faible.

**2.3.** $CH_3COONa \xrightarrow{H_2O} CH_3COO^- + Na^+$, puis $CH_3COO^- + H_2O \rightleftharpoons CH_3COOH + OH^-$.

Les couples mis en jeu sont : $CH_3COOH/CH_3COO^-$ et $H_2O/OH^-$.
""", AB, "fichier")

_add("bac-c-2008-sn-pc-ex3", r"""
**Exercice 3 (4pt)**

Dans cet exercice, les mouvements étudiés sont rapportés à des repères galiléens. Les mobiles étudiés présentent une répartition à symétrie sphérique.

On prendra $G = 6,67.10^{-11}$ S.I.

*Figure : fig1, mobile B(m) sur une orbite circulaire de rayon r autour de A(MA)*

**1.** On considère deux mobiles A et B : On suppose que la masse $M_A$ du mobile A est très grande devant celle de la masse m du mobile B. Le mobile B tourne autour de A considéré comme étant fixe (voir fig 1).

**1.1.** Montrer que le mouvement de B autour de A est un mouvement circulaire uniforme.

**1.2.** Etablir la relation qui lie la vitesse V du centre d'inertie de B, le rayon r de l'orbite, la masse $M_A$ de A et la constante de gravitation universelle G.(0,75pt)

**1.3.** Soit T la période de B autour de A ; Exprimer V en fonction de T et r, en déduire la relation $\dfrac{r^3}{T^2} = kM_A$ ou k est une constante dont il faut déterminer l'expression.

**2.** Un satellite artificiel tourne autour de la terre, dont la masse $M_T = 5,98.10^{24}$kg, dans une orbite de rayon $r = 42,3.10^3$km.

**2.1.** Calculer la période de ce satellite artificiel. Comment appelle-t-on ce type de satellites artificiels, s'il tourne dans le plan de l'équateur et dans le même sens de rotation de la terre?

**2.2.** Tous les satellites se trouvant sur cette orbite ont-ils la même vitesse ? La même masse ? Justifier.

""", r"""
**1.1.** En appliquant la RFD : $\sum \vec{F}_{ext} = m\vec{a} \Leftrightarrow \vec{F} = m\vec{a}$, où $\vec{F}$ est la force de gravitation exercée par A, dirigée vers A.
- En projetant sur la tangente : $a_t = 0 \Rightarrow v = \text{cte}$ : mouvement uniforme.
- En projetant sur la normale : $a_n = \dfrac{F}{m}$ avec $F = \dfrac{GM_Am}{r^2}$ et $a_n = \dfrac{v^2}{r}$, donc $r = \dfrac{GM_A}{v^2} = \text{cte}$ : la trajectoire est circulaire.

Le mouvement est circulaire uniforme.

**1.2.** $a_n = \dfrac{v^2}{r}$ et $a_n = \dfrac{F}{m} = \dfrac{GM_A}{r^2} \Rightarrow V = \sqrt{\dfrac{GM_A}{r}}$.

**1.3.** $T = \dfrac{2\pi}{\omega}$ avec $\omega = \dfrac{V}{r} \Rightarrow T = 2\pi\dfrac{r}{V} \Rightarrow V = \dfrac{2\pi r}{T}$.

On a $T = 2\pi\dfrac{r}{V}$ et $V = \sqrt{\dfrac{GM_A}{r}}$, donc $T = 2\pi r\sqrt{\dfrac{r}{GM_A}} \Leftrightarrow T^2 = \dfrac{4\pi^2r^3}{GM_A} \Rightarrow \dfrac{r^3}{T^2} = \dfrac{GM_A}{4\pi^2} = kM_A$ avec $k = \dfrac{G}{4\pi^2}$.

**2.1.** $T = 2\pi r\sqrt{\dfrac{r}{GM_T}}$ avec $r = 42{,}3 \times 10^6\ \text{m}$ : $T \approx 8{,}66 \times 10^4\ \text{s} \approx 24\ \text{h}$.

La période étant égale à celle de la rotation de la Terre, si le satellite tourne dans le plan de l'équateur et dans le même sens que la Terre, il est dit géostationnaire.

**2.2.** Les satellites se trouvant sur cette orbite ont la même vitesse, mais leurs masses peuvent être différentes : l'expression $V = \sqrt{\dfrac{GM_T}{r}}$ montre que la vitesse ne dépend que du rayon de l'orbite, pas de la masse du satellite.
""", GRAV, "fichier", note="Le fichier donne T ≈ 86 662 s ; le calcul avec les données donne environ 86 550 s, soit toujours 24 h.")

_add("bac-c-2008-sn-pc-ex4", r"""
**Exercice 4**

**1.** Un solénoïde comprend N=500 spires de section moyenne S= $15cm^2$, réparties régulièrement sur une longueur l=40cm.

**1.1.** Un courant continu d'intensité I=0,01A parcourt le fil conducteur. Donner les caractéristiques (direction, sens, valeur) du vecteur champ magnétique crée à l'intérieur de la bobine. Faire un schéma sur lequel on précisera le sens du courant et du champ magnétique. On donne $μ_0 = 4π.10^{-7}$ u.S.I.

**1.2.** Calculer le coefficient d'auto inductance de la bobine.

**2.** L'intensité du courant dévient nulle pendant Δt=0,05s.

**2.1.** Quelle est la variation du flux à travers le solénoïde, pendant cet intervalle de temps? (0,5pt)

**2.2.** Quelle est pendant la rupture du courant, la valeur moyenne de la force électromotrice induite? (0,5pt)

*Figure : fig 2, i(mA) en fonction de t(ms) : de 0 à 10 mA entre 0 et 4 ms, palier jusqu'à 8 ms, descente jusqu'à -10 mA à 16 ms, palier jusqu'à 20 ms, remontée à 0 à 24 ms*

**3.** Les variations de l'intensité du courant en fonction du temps sont maintenant conformes aux indications du graphe (figure2).

Déterminer les diverses valeurs prises par la force électromotrice d'auto-induction et représenter graphiquement ces variations en fonction du temps.

""", r"""
**1.1.** Caractéristiques du champ $\vec{B}$ à l'intérieur du solénoïde :
- Direction : l'axe Δ du solénoïde ;
- Sens : donné par la règle de la main droite (il sort par la face Nord) ;
- Intensité : $B = \mu_0nI = \mu_0\dfrac{N}{\ell}I = 4\pi \times 10^{-7} \times \dfrac{500}{0{,}4} \times 0{,}01 \approx 1{,}57 \times 10^{-5}\ \text{T}$.

**1.2.** $L = \dfrac{N^2S\mu_0}{\ell} = \dfrac{500^2 \times 15 \times 10^{-4} \times 4\pi \times 10^{-7}}{0{,}4} \approx 0{,}12 \times 10^{-2}\ \text{H}$.

**2.1.** $\Delta\Phi = \Phi_2 - \Phi_1 = -\Phi_1 = -LI_1 \approx -12 \times 10^{-6}\ \text{Wb}$.

**2.2.** $e_m = -\dfrac{\Delta\Phi}{\Delta t} = \dfrac{12 \times 10^{-6}}{0{,}05} \approx 2{,}4 \times 10^{-4}\ \text{V}$.

**3.** La f.é.m d'auto-induction est $e = -L\dfrac{di}{dt}$.
- Sur $[0 ; 4\ \text{ms}]$ : $i_1 = at + b$ avec $a = \dfrac{\Delta i}{\Delta t} = \dfrac{10^{-2}}{4 \times 10^{-3}} = 2{,}5\ \text{A/s}$ et $b = 0$, donc $i_1 = 2{,}5t$ et $e_1 = -L\dfrac{di_1}{dt} \approx -3 \times 10^{-3}\ \text{V}$.
- Sur $[4 ; 8\ \text{ms}]$ : $i_2 = 10^{-2}\ \text{A}$, donc $e_2 = 0$.
- Sur $[8 ; 16\ \text{ms}]$ : $i_3 = a't + b'$ avec $a' = -2{,}5\ \text{A/s}$ et $b' = 0{,}03\ \text{A}$, donc $e_3 = -L\dfrac{di_3}{dt} \approx 3 \times 10^{-3}\ \text{V}$.
- Sur $[16 ; 20\ \text{ms}]$ : $i_4 = -10^{-2}\ \text{A}$, donc $e_4 = 0$.
- Sur $[20 ; 24\ \text{ms}]$ : $i_5 = a''t + b''$ avec $a'' = 2{,}5\ \text{A/s}$ et $b'' = -0{,}06\ \text{A}$, donc $e_5 = -L\dfrac{di_5}{dt} \approx -3 \times 10^{-3}\ \text{V}$.

Représentation de e = f(t) : des paliers successifs de −3 mV (0 à 4 ms), 0 (4 à 8 ms), +3 mV (8 à 16 ms), 0 (16 à 20 ms) et −3 mV (20 à 24 ms).
""", IND, "fichier", chapitres=[LAP], note="Le fichier numérote 2.3 la réponse à la question 2.2 et attribue deux fois l'intervalle [16 ms ; 20 ms] ; le dernier segment est [20 ms ; 24 ms]. Le schéma du solénoïde et le graphe de e(t) sont décrits en mots.")

_add("bac-c-2008-sn-pc-ex5", r"""
**Exercice 5**

On réalise un circuit série comprenant une bobine d'inductance L et de résistance négligeable, un condensateur de capacité C et un résistor de résistance R variable. On alimente ce circuit à l'aide d'un générateur délivrant une tension sinusoïdale de valeur, efficace U maintenue constante lors de toutes les expériences.

On trace la courbe de résonance du circuit pour deux valeurs de la résistance R (figure 3).

• Pour R=$R_1$, on obtient la courbe 1.

• Pour R=$R_2$, on obtient la courbe 2.

*Figure : fig3, courbes de résonance I(A) en fonction de N(Hz) de 0 à 140 : courbe 1 de maximum 0,6 A, courbe 2 de maximum 0,3 A, vers 100 Hz*

*D'après le corrigé :* les deux maximums sont à $N_0 = 100\ \text{Hz}$ ; sur la figure 4, le décalage entre les deux courbes vaut le sixième de la période, la courbe $C_2$ étant en avance.

**1.** Déterminer la fréquence $N_o$ à la résonance d'intensité. En déduire l'inductance L de la bobine si la valeur de la capacité est 10μF. ( 1pt)

**2.** Quelle est la courbe qui correspond à une résonance aiguë? A une résonance floue ?

**3.** Déterminer le rapport $\dfrac{R_1}{R_2}$

**4.** On fixe maintenant la fréquence du générateur à la valeur $N_1$=72Hz et la résistance du résistor à la valeur de $R_1$. On branche, ensuite, aux bornes du circuit un oscilloscope bicourbe de manière à visualiser :

• Sur la voie A : la tension $u_G$ aux bornes du générateur.

• Sur la voie B : la tension $u_R$ aux bornes du résistor de résistance $R_1$. Les deux voies sont réglées avec les mêmes sensibilités horizontale et verticale. On observe alors les courbes $C_1$ et $C_2$ de la figure 4.

*Figure : fig4, deux sinusoïdes C1 et C2 de même période et d'amplitudes différentes, décalées*

**4.1.** Quelle est la nature du circuit? Laquelle des deux courbes correspond à $u_{R1}$? Justifier. (1pt)

**4.2.** Calculer le facteur de puissance du circuit.(0.5pt)

**4.3.** Déterminer les valeurs de $R_1$, de $R_2$ et de U.

**4.4.** Calculer le facteur de qualité à la résonance d'intensité.

""", r"""
**1.** À la résonance, l'intensité efficace est maximale : d'après les courbes, $N_0 = 100\ \text{Hz}$.

À la résonance : $LC\omega_0^2 = 1 \Rightarrow L = \dfrac{1}{4\pi^2N_0^2C} = \dfrac{1}{4\pi^2 \times 100^2 \times 10^{-5}} \approx 0{,}25\ \text{H}$.

**2.** La courbe 1 (pic étroit et haut) correspond à une résonance aiguë ; la courbe 2 correspond à une résonance floue.

**3.** À la résonance, l'impédance se réduit à la résistance : $U = R_1I_{01} = R_2I_{02} \Rightarrow \dfrac{R_1}{R_2} = \dfrac{I_{02}}{I_{01}} = \dfrac{0{,}3}{0{,}6} = \dfrac{1}{2}$.

**4.1.** $L\omega_1 = 0{,}25 \times 2\pi \times 72 = 36\pi \approx 114\ \Omega$ et $\dfrac{1}{C\omega_1} = \dfrac{1}{10^{-5} \times 2\pi \times 72} \approx 221\ \Omega$ : le circuit est capacitif car $L\omega_1 < \dfrac{1}{C\omega_1}$.

Donc le courant, et avec lui $u_{R_1}$, est en avance de phase sur la tension u du générateur : la courbe $C_2$ correspond à $u_{R_1}$.

**4.2.** D'après les courbes : $|\varphi| = 2\pi\dfrac{\Delta t}{T} = 2\pi \times \dfrac{1}{6} = \dfrac{\pi}{3}$, d'où $\cos\varphi = \dfrac{1}{2}$.

**4.3.** $\tan\varphi = \dfrac{L\omega_1 - \dfrac{1}{C\omega_1}}{R_1} \Rightarrow R_1 = \dfrac{L\omega_1 - \dfrac{1}{C\omega_1}}{\tan\varphi}$ avec $\varphi = -\dfrac{\pi}{3}$ :
$$R_1 = \frac{114{,}6 - 221}{-\sqrt{3}} \approx 61\ \Omega$$
$\dfrac{R_1}{R_2} = \dfrac{1}{2} \Rightarrow R_2 = 2R_1 \approx 122\ \Omega$.

La tension U : $U = R_1I_{01} = 61 \times 0{,}6 \approx 36{,}6\ \text{V}$.

**4.4.** Le facteur de surtension (facteur de qualité) : $Q = \dfrac{L\omega_0}{R_1} = \dfrac{0{,}253 \times 2\pi \times 100}{61} \approx 2{,}6$.
""", RLC, "fichier", note="Le fichier écrit 1/(Cω1) ≈ 69,44π ; la valeur est 1/(10^-5 × 144π) ≈ 221 Ω, soit environ 70,4π, ce qui ne change pas R1 ≈ 61 Ω (calculé avec L = 0,253 H). La description de la figure 3 de l'énoncé est corrigée : les maximums sont vers 100 Hz.")

# ═══════════════════════════════ C 2008 — session complémentaire ══════════════
# Recueil IPN « Corrigé des sujets du baccalauréat 7e C 2002-2012 »
# (PC_C_recueil_2002-2012_corrige.pdf, p. 110-117), sans restriction d'usage →
# corrigés transcrits ; erreurs du fichier corrigées et notées.

_add("bac-c-2008-sc-pc-ex1", r"""
**Exercice 1**

L'oxydation des ions iodure $I^-$ par l'eau oxygénée $H_2O_2$ est une réaction lente.

On donne les potentiels standards des couples redox: $E_{I_2/I^-} = 0,55V$ et $E_{H_2O_2/H_2O} = 1,77V$ .

A l'instant t=0, on mélange 3mL d'acide sulfurique de concentration 2mol/L avec 9mL d'une solution d'iodure de potassium de concentration $10^{-1}$mol/L et 3mL d'eau oxygénée de concentration $1,25.10^{-1}$mol/L.

A différents instants, on mesure les concentrations du diiode formé pour représenter la courbe $[I_2] = f(t)$.

*Figure : courbe $[I_2]$ (mmol/L) en fonction de t(min) de 0 à 400, valeurs 5 à 25, asymptote à 25 mmol/L*

**1.** Ecrire l'équation bilan de la réaction.

**2.1.** Calculer à t=0, les concentrations initiales $[I^-]_0$ des ions iodure et $[H_2O_2]_0$ de l'eau oxygénée. Préciser le réactif limitant.

*D'après le corrigé :* la tangente à la courbe au point d'abscisse $t = 200\ \text{min}$ passe par les points $A(0 ; 14\ \text{mmol/L})$ et $B(300\ \text{min} ; 27\ \text{mmol/L})$.

**2.2.** Définir la vitesse instantanée de formation du diiode. La calculer à l'instant t=200min. Comment varie la vitesse et quel est le facteur cinétique agissant ?

**3.** Déterminer la concentration du diiode après un temps infini. On la représentera par $[I_2]_∞$ .

Ce résultat est-il en accord avec la courbe ?

**4.** Déterminer le temps de demi réaction $t_{1/2}$.

""", r"""
**1.** Les demi-équations électroniques sont :
$$H_2O_2 + 2H^+ + 2e^- \rightarrow 2H_2O \quad ; \quad 2I^- \rightarrow I_2 + 2e^-$$
L'équation-bilan : $2I^- + H_2O_2 + 2H^+ \rightarrow 2H_2O + I_2$.

**2.1.** Le volume total est $V_1 + V_2 + V_3 = 3 + 9 + 3 = 15\ \text{mL}$ :
$$[I^-]_0 = \frac{C_2V_2}{V_1 + V_2 + V_3} = \frac{10^{-1} \times 9}{15} = 6 \times 10^{-2}\ \text{mol/L} \quad ; \quad [H_2O_2]_0 = \frac{C_3V_3}{V_1 + V_2 + V_3} = \frac{1{,}25 \times 10^{-1} \times 3}{15} = 2{,}5 \times 10^{-2}\ \text{mol/L}$$
$\dfrac{[H_2O_2]_0}{1} < \dfrac{[I^-]_0}{2}$ : le réactif limitant est l'eau oxygénée $H_2O_2$ (les ions $H^+$ sont en excès).

**2.2.** La vitesse de formation de $I_2$ est la dérivée de sa concentration par rapport au temps, $V(I_2) = \dfrac{d[I_2]}{dt}$ ; elle correspond au coefficient directeur de la tangente à la courbe au point d'abscisse t.

À $t = 200\ \text{min}$ : $V = \dfrac{[I_2]_B - [I_2]_A}{t_B - t_A} = \dfrac{(27 - 14) \times 10^{-3}}{300} \approx 4{,}3 \times 10^{-5}\ \text{mol/L/min}$.

La vitesse de formation de $I_2$ diminue au cours du temps ; le facteur cinétique agissant est la concentration des réactifs, qui diminue.

**3.** La concentration de $I_2$ à l'infini correspond à la disparition totale du réactif limitant : $[I_2]_\infty = [H_2O_2]_0 = 2{,}5 \times 10^{-2}\ \text{mol/L}$.

Ce résultat est bien en accord avec la courbe, qui admet une asymptote horizontale d'ordonnée 25 mmol/L.

**4.** Le temps de demi-réaction est la durée au bout de laquelle $[I_2] = \dfrac{[I_2]_\infty}{2} = 12{,}5\ \text{mmol/L}$ : d'après le graphe, $t_{1/2} \approx 75\ \text{min}$.
""", CIN, "fichier", note="Le fichier note la vitesse « V(t = 8 min) » au lieu de V(t = 200 min).")

_add("bac-c-2008-sc-pc-ex2", r"""
**Exercice 2 Toutes les solutions sont prises à 25°C et le $pK_e$=14**

En dissolvant chacune des trois bases B1, B2 et $B_3$ dans de l'eau pure, on prépare respectivement trois solutions $S_1$, $S_2$ et $S_3$ de concentrations initiales identiques $C_1=C_2=C_3$. On oublie de coller une étiquette portant le nom de la solution sur chaque flacon. Seule l'une des bases correspond à une base forte (l'hydroxyde de sodium NaOH), chacune des deux autres étant une base faible.

Pour identifier chaque solution, on mesure son pH et on porte les résultats dans le tableau ci-contre :

| Solution | $S_1$ | $S_2$ | $S_3$ |
|---|---|---|---|
| pH | 11,1 | 13 | 10,6 |

**1.1.** Classer les bases $B_1$, $B_2$ et $B_3$ par ordre de force croissant, justifier le choix adopté.

**1.2.** En déduire celle des trois bases qui correspond à NaOH. Déterminer la valeur de la concentration de sa solution.

**2.1.** Exprimer le pKa d'une solution de base faible B en fonction de son pH, de sa concentration initiale C et du pKe. B étant l'une des bases faibles utilisées dans l'expérience décrite ci-dessus. On supposera que suite à la dissolution la concentration de base restante est pratiquement égale à C.

**2.2.** Calculer le pKa de chacune des deux bases faibles.

**2.3.** Identifier chacune des deux bases faibles en utilisant la liste des valeurs de pKa de quelques bases consignées dans le tableau ci-contre :

| Base | Morphine | Ammoniac | Ethylamine |
|---|---|---|---|
| pKa | 8,2 | 9,22 | 10,7 |

""", r"""
**1.1.** Les bases ont les mêmes concentrations initiales : la plus forte est celle dont la solution a le pH le plus grand. Par ordre de force croissante : $B_3$ (pH = 10,6), $B_1$ (pH = 11,1), $B_2$ (pH = 13).

**1.2.** La base la plus forte est celle dont le pH est le plus grand : $B_2$ (solution $S_2$) est l'hydroxyde de sodium.

Pour une base forte : $C_2 = [OH^-] = 10^{pH - 14} = 10^{-1}\ \text{mol/L}$, donc $C_1 = C_2 = C_3 = 10^{-1}\ \text{mol/L}$.

**2.1.** $pH = pK_a + \log\dfrac{[B]}{[BH^+]}$.
- Électroneutralité : $[H_3O^+] + [BH^+] = [OH^-]$ ; $[H_3O^+]$ est négligeable devant $[OH^-]$, il vient $[BH^+] = [OH^-]$.
- Conservation de la matière : $C = [BH^+] + [B]$ ; d'après l'énoncé, $[B] \approx C$.

Donc $pH = pK_a + \log\dfrac{C}{[OH^-]} = pK_a + \log C - \log\dfrac{K_e}{[H_3O^+]} = pK_a + \log C + pK_e - pH$, d'où :
$$pH = \frac{1}{2}(pK_a + \log C + pK_e) \Leftrightarrow pK_a = 2pH - \log C - pK_e$$

**2.2.** Pour $S_1$ : $pK_a = 2 \times 11{,}1 - 14 + 1 = 9{,}2$.

Pour $S_3$ : $pK_a = 2 \times 10{,}6 - 14 + 1 = 8{,}2$.

**2.3.** D'après le tableau, la base de $pK_a \approx 9{,}2$ est l'ammoniac : la solution $S_1$ est la solution d'ammoniac. La base de $pK_a = 8{,}2$ est la morphine : la solution $S_3$ est la solution de morphine.
""", AB, "fichier")

_add("bac-c-2008-sc-pc-ex3", r"""
**Exercice 3**

Un mobile de masse m=0,8kg se trouvant sur une table horizontale est soumis à une force $\vec{F}$ constante et parallèle au support de valeur F=1N.

*Figure : mobile sur une table horizontale, force $\vec{F}$ dans le sens du mouvement*

Les forces de frottements équivalent à une force constante $\vec{f}$ parallèle à la vitesse et de sens opposé.

On enregistre les positions successives du mobile toutes les 60ms (voir l'enregistrement).

**1.** Déterminer la vitesse du mobile aux points : $A_1$ ; $A_2$ ; $A_3$ ; $A_4$ ; $A_5$ et $A_6$. Donner les résultats sous forme d'un tableau.

*Figure : enregistrement sur l'axe x'x, abscisses en mm à partir de A0 : A1 = 9 ; A2 = 21,6 ; A3 = 37,8 ; A4 = 57,6 ; A5 = 81 ; A6 = 108 ; A7 = 138,6*

**2.** On choisit comme origine des temps l'instant de passage du mobile par le point $A_0$. Représenter graphiquement la vitesse en fonction du temps.

On donne l'échelle : 1cm→60ms et 1cm→0.12m/s

**3.** Déterminer la valeur de la force $\vec{f}$ en utilisant la relation fondamentale de la dynamique.

**4.** Déterminer la valeur de cette force $\vec{f}$ en utilisant le théorème de l'énergie mécanique entre les points $A_1$ et $A_6$. (1pt)

""", r"""
**1.** La vitesse en un point est assimilée à la vitesse moyenne entre le point qui le précède et celui qui le suit : $V_i = \dfrac{A_{i-1}A_{i+1}}{t_{i+1} - t_{i-1}}$ avec $t_{i+1} - t_{i-1} = 2\tau = 120\ \text{ms}$.
$$V_{A_1} = \frac{21{,}6 - 0}{120} = 0{,}18\ \text{m/s} \quad ; \quad V_{A_2} = \frac{37{,}8 - 9}{120} = 0{,}24\ \text{m/s} \quad ; \quad V_{A_3} = \frac{57{,}6 - 21{,}6}{120} = 0{,}30\ \text{m/s}$$
$$V_{A_4} = \frac{81 - 37{,}8}{120} = 0{,}36\ \text{m/s} \quad ; \quad V_{A_5} = \frac{108 - 57{,}6}{120} = 0{,}42\ \text{m/s} \quad ; \quad V_{A_6} = \frac{138{,}6 - 81}{120} = 0{,}48\ \text{m/s}$$
(distances en mm, durées en ms).

| t (ms) | 60 | 120 | 180 | 240 | 300 | 360 |
|---|---|---|---|---|---|---|
| V (m/s) | 0,18 | 0,24 | 0,30 | 0,36 | 0,42 | 0,48 |

**2.** La représentation de $V = f(t)$ est une droite (croissante) : le mouvement est rectiligne uniformément accéléré.

**3.** RFD : $\sum \vec{F}_{ext} = m\vec{a} \Leftrightarrow \vec{P} + \vec{R_n} + \vec{F} + \vec{f} = m\vec{a}$.

Par projection sur l'axe du mouvement : $F - f = ma \Rightarrow f = F - ma$, avec $a = \dfrac{\Delta V}{\Delta t} = \dfrac{0{,}48 - 0{,}18}{0{,}3} = 1\ \text{m/s}^2$.

Soit $f = 1 - 0{,}8 \times 1 = 0{,}2\ \text{N}$.

**4.** Théorème de l'énergie mécanique entre $A_1$ et $A_6$ (le mouvement est horizontal, l'énergie potentielle ne varie pas) :
$$\frac{1}{2}mV_{A_6}^2 - \frac{1}{2}mV_{A_1}^2 = W_{\vec{F}} + W_{\vec{f}} \Leftrightarrow \frac{1}{2}m(V_{A_6}^2 - V_{A_1}^2) = (F - f)A_1A_6$$
$$\Rightarrow f = F - \frac{m}{2A_1A_6}(V_{A_6}^2 - V_{A_1}^2) = 1 - \frac{0{,}8 \times (0{,}48^2 - 0{,}18^2)}{2 \times 0{,}099} = 0{,}2\ \text{N}$$
""", CIN, "fichier", chapitres=[CH], note="Le fichier écrit 0,06 s au dénominateur de V(A1) au lieu de 0,12 s ; le résultat 0,18 m/s est juste. Le graphe V = f(t) est décrit en mots.")

_add("bac-c-2008-sc-pc-ex4", r"""
**Exercice 4**

Des particules pénètrent dans un champ magnétique après avoir été accélérées par un champ électrique à partir d'une vitesse négligeable. Dans le carré PQRS de 5cm de coté, le champ magnétique $\vec{B}$ orthogonal au plan du carré est constant d'intensité 2,5T. A la sortie du champ électrique, les particules entrent en P dans le champ magnétique avec une vitesse $\vec{V_0}$ colinéaire à PQ (voir fig).

*Figure : carré PQRS, vitesse $\vec{V_0}$ en P suivant PQ, champ $\vec{B}$ orthogonal au plan*

**1.** les particules sont des noyaux d'hélium $He^{2+}$.

**1.1.** Préciser le sens de $\vec{B}$ pour que les particules parviennent en R. Déterminer la nature de la trajectoire des particules entre P et R.

**1.2.** Déterminer la valeur du vecteur vitesse $\vec{V_0}$ d'injection des particules en P dans le champ magnétique et préciser les caractéristiques de leur vecteur vitesse au point R. Calculer la valeur de la tension accélératrice U nécessaire pour obtenir $\vec{V_0}$. On donne : $m_{He^{2+}} = 6,64.10^{-27}$kg

*Figure : plaques P1 et P2 accélératrices, entrée en O avec $\vec{V}$ ou $\vec{V'}$, champ $\vec{B'}$ sortant, zone de réception entre M et A*

**2.** Les particules sont des noyaux de lithium $Li^+$ mélange d'isotopes $^6Li^+$ et $^7Li^+$ de masses respectives m et m'. Les ions entrent en P avec les vitesses respectives $\vec{V}$ et $\vec{V'}$. La tension accélératrice est $U' = V_{P1} - V_{P2}$ régnant entre deux plaques $P_1$ et $P_2$. (voir fig).

**2.1.** Etablir la relation $\dfrac{V}{V'} = \sqrt{\dfrac{m'}{m}}$ (1pt)

**2.2.** Les ions $Li^+$ pénètrent en P dans un champ magnétique uniforme $\vec{B'}$ orthogonal au plan du schéma et parviennent dans la zone de réception indiquée sur la fig. Exprimer la distance MA entre les traces des deux types d'ions à leur arrivée dans la zone de réception en fonction de B', m, m', U' et de la charge élémentaire e. Calculer MA.

Données : $U' = 10^4$V ; $B' = 0,2$T ; $m = 6\times1,67.10^{-27}$kg ; $m' = 7\times1,67.10^{-27}$kg et $e = 1,6.10^{-19}$C

""", r"""
**1.1.** Pour que les ions sortent par R, la force magnétique doit être dirigée vers le bas en P ; comme $q > 0$, il faut que $\vec{B}$ soit sortant.

Nature du mouvement : la seule force qui s'exerce est la force de Lorentz $\vec{F} = 2e\vec{v} \wedge \vec{B}$ (le poids est négligeable). La RFD donne $\vec{a} = \dfrac{2e\vec{v} \wedge \vec{B}}{m}$ : à tout instant $\vec{a} \perp \vec{v}$.
- L'accélération tangentielle est nulle : $a_t = \dfrac{dV}{dt} = 0 \Rightarrow V = \text{cte}$, le mouvement est uniforme.
- En projetant sur la normale : $qVB = \dfrac{mV^2}{r} \Rightarrow r = \dfrac{mV}{qB} = \text{cte}$, le mouvement est circulaire.

Le mouvement est circulaire uniforme : la trajectoire de P à R est un quart de cercle de centre S et de rayon $r = PS = 5\ \text{cm}$.

**1.2.** $r = \dfrac{mV_0}{qB} \Rightarrow V_0 = \dfrac{rqB}{m} = \dfrac{2erB}{m} = \dfrac{2 \times 1{,}6 \times 10^{-19} \times 0{,}05 \times 2{,}5}{6{,}64 \times 10^{-27}} \approx 6 \times 10^6\ \text{m/s}$.

Caractéristiques de $\vec{V_R}$ :
- origine : le point R ;
- direction : tangente à la trajectoire, c'est-à-dire la droite QR ;
- sens : du haut vers le bas (de Q vers R) ;
- module : $V_R = V_0 \approx 6 \times 10^6\ \text{m/s}$, car le mouvement est uniforme.

Calcul de U : à la sortie du champ électrique, $\Delta E_c = \sum W_{\vec{F}} \Leftrightarrow \dfrac{1}{2}mV_0^2 = qU \Rightarrow U = \dfrac{mV_0^2}{2q}$.
$$U = \frac{6{,}64 \times 10^{-27} \times (6{,}02 \times 10^6)^2}{2 \times 2 \times 1{,}6 \times 10^{-19}} \approx 3{,}8 \times 10^5\ \text{V}$$

**2.1.** À la sortie du champ électrique : $\dfrac{1}{2}mV^2 = qU'$ et $\dfrac{1}{2}m'V'^2 = qU'$, donc $mV^2 = m'V'^2 \Leftrightarrow \dfrac{V^2}{V'^2} = \dfrac{m'}{m} \Rightarrow \dfrac{V}{V'} = \sqrt{\dfrac{m'}{m}}$.

**2.2.** Chaque ion décrit un demi-cercle avant d'atteindre la zone de réception : $MA = OA - OM = 2r' - 2r = 2(r' - r)$ avec $r = \dfrac{mV}{qB'}$ et $r' = \dfrac{m'V'}{qB'}$.

Or $V = \sqrt{\dfrac{2qU'}{m}}$ et $V' = \sqrt{\dfrac{2qU'}{m'}}$, et $q = e$ :
$$MA = \frac{2}{B'}\sqrt{\frac{2U'}{e}}\left(\sqrt{m'} - \sqrt{m}\right) = \frac{2}{B'}\sqrt{\frac{2U'm_p}{e}}\left(\sqrt{A'} - \sqrt{A}\right)$$
où $m_p$ est la masse du proton, A = 6 et A' = 7.

Application numérique : $MA = \dfrac{2}{0{,}2}\sqrt{\dfrac{2 \times 10^4 \times 1{,}67 \times 10^{-27}}{1{,}6 \times 10^{-19}}}\left(\sqrt{7} - \sqrt{6}\right) \approx 28{,}4 \times 10^{-3}\ \text{m}$.
""", MCU, "fichier", chapitres=[CH], note="Le fichier donne U ≈ 1200 V ; avec V0 ≈ 6,02.10^6 m/s, m = 6,64.10^-27 kg et q = 2e, U = mV0²/(2q) ≈ 3,8.10^5 V. Il écrit en 2.1 « ½mV² = ½mV'² » (lire m'V'²) et trouve MA = 28,8 mm ; le calcul donne 28,4 mm. Les schémas sont décrits en mots.")

_add("bac-c-2008-sc-pc-ex5", r"""
**Exercice 5**

On relie l'extrémité O d'une lame vibrante à une corde tendue de longueur OO'=2m. La lame vibrante subit des oscillations sinusoïdales verticales de fréquence N=100Hz et d'amplitude a=3mm.

Ces vibrations se propagent le long de la corde avec une célérité c = 20m/s.

**1.** Calculer la longueur de l'onde λ.

**2.** Décrire le phénomène observé au moment où la corde est éclairée par un stroboscope dont les fréquences prennent les valeurs: Ne = 200 Hz ; Ne = 25 Hz ; Ne = 50 Hz et Ne = 102 Hz.

**3.** En considérant l'origine des temps l'instant où O passe par sa position d'équilibre dans le sens positif ; écrire l'équation horaire $y_O$ du mouvement de la source O et donner l'élongation $y_M$ d'un point M situé à la distance x de la source O.

**4.** Déterminer l'expression des abscisses des points qui vibrent en phase avec la source O, préciser leur nombre et la valeur de l'abscisse du point le plus proche de O.

**5.** Mêmes questions pour les points qui vibrent en opposition de phase avec O.

**6.** Représenter l'aspect de la corde à l'instant t = 0,03s.

""", r"""
**1.** $\lambda = \dfrac{c}{N} = \dfrac{20}{100} = 0{,}2\ \text{m}$.

**2.** La corde paraît unique et immobile lorsque $N_e = \dfrac{N}{k}$ (k entier).
- $N_e = 200\ \text{Hz}$ ($N = \dfrac{N_e}{2}$) : on observe deux cordes immobiles (deux aspects en opposition de phase).
- $N_e = 25\ \text{Hz}$ ($N = 4N_e$) : la corde paraît unique et immobile.
- $N_e = 50\ \text{Hz}$ ($N = 2N_e$) : la corde paraît unique et immobile.
- $N_e = 102\ \text{Hz}$ ($N_e$ légèrement supérieure à N) : la corde paraît en mouvement ralenti dans le sens contraire du mouvement réel.

**3.** Le mouvement de O est sinusoïdal : $y_O = a\cos(\omega t + \varphi)$ avec $\omega = 2\pi N = 200\pi\ \text{rad/s}$ et $a = 3 \times 10^{-3}\ \text{m}$.

À $t = 0$ : $y_0 = a\cos\varphi = 0$ et $V_0 = -\omega a\sin\varphi > 0 \Rightarrow \cos\varphi = 0$ et $\sin\varphi = -1$, d'où $\varphi = -\dfrac{\pi}{2}$ et $y_O = 3 \times 10^{-3}\cos\left(200\pi t - \dfrac{\pi}{2}\right)$.

Le point M, situé à la distance x de O, reproduit le mouvement de O avec le retard $\theta = \dfrac{x}{c}$ :
$$y_M = 3 \times 10^{-3}\cos\left(200\pi t - \frac{\pi}{2} - \frac{2\pi x}{\lambda}\right) \quad \text{pour } t \geq \frac{x}{c}$$

**4.** Points qui vibrent en phase avec O : $\Delta\varphi = \varphi_O - \varphi_M = \dfrac{2\pi x}{\lambda} = 2k\pi \Leftrightarrow x = k\lambda$.

Le point le plus proche de O correspond à $k = 1$ : $x = \lambda = 0{,}2\ \text{m}$.

Nombre de points : $0 < k\lambda \leq OO' \Leftrightarrow 0 < k \leq \dfrac{OO'}{\lambda} = 10$, soit 10 points.

**5.** Points qui vibrent en opposition de phase avec O : $\dfrac{2\pi x}{\lambda} = (2k + 1)\pi \Leftrightarrow x = (2k + 1)\dfrac{\lambda}{2}$.

Le point le plus proche de O correspond à $k = 0$ : $x = \dfrac{\lambda}{2} = 0{,}1\ \text{m}$.

Nombre de points : $0 < (2k + 1)\dfrac{\lambda}{2} \leq OO' \Leftrightarrow 0 \leq k \leq \dfrac{OO'}{\lambda} - \dfrac{1}{2} = 9{,}5$, soit $k = 0, 1, \ldots, 9$ : 10 points.

**6.** À $t = 0{,}03\ \text{s} = 3T$, le front de l'onde a parcouru $x = ct = 0{,}6\ \text{m} = 3\lambda$ ; au-delà, la corde est encore au repos.

Pour $0 \leq x \leq 3\lambda$ : $y = a\cos\left(200\pi \times 0{,}03 - \dfrac{\pi}{2} - \dfrac{2\pi x}{\lambda}\right) = a\cos\left(\dfrac{2\pi x}{\lambda} + \dfrac{\pi}{2}\right) = -a\sin\dfrac{2\pi x}{\lambda}$.

| x | 0 | λ/4 | λ/2 | 3λ/4 | λ |
|---|---|---|---|---|---|
| y | 0 | −a | 0 | a | 0 |

L'aspect de la corde est une sinusoïde de période spatiale λ = 0,2 m et d'amplitude 3 mm, sur trois longueurs d'onde (de x = 0 à x = 0,6 m), puis la corde est rectiligne de 0,6 m à 2 m.
""", OND, "fichier", note="Le fichier compte 9 points en opposition de phase alors que k va de 0 à 9 (10 points). Pour l'aspect de la corde, il écrit 200π × 0,04 au lieu de 0,03 et donne y(λ/4) = +a ; avec y = a cos(2πx/λ + π/2), y(λ/4) = −a : le tableau et la courbe sont corrigés (la courbe est décrite en mots).")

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
    "bac-d-2008-sc-pc-ex1": [
        "close(Rational(1, 10)*9/15, 6*10**-2) and close(Rational(125, 1000)*3/15, Rational(25, 1000)) and Rational(25, 1000) < 6*10**-2/2",
        "abs(N((27 - 14)*10**-3/Rational(300, 1)) - Rational(43, 10)*10**-5) < 10**-6",
    ],
    "bac-d-2008-sc-pc-ex2": [
        "abs(N(10**(-Rational(38, 10))) - Rational(16, 10)*10**-4) < 10**-5 and abs(N(Rational(1, 10)*15/45) - Rational(33, 10)*10**-2) < 10**-3",
        "abs(N(Rational(1, 10)*30/45 - Rational(1, 30)) - Rational(33, 10)*10**-2) < 10**-3",
        "abs(N(Rational(158, 168)) - Rational(94, 100)) < 0.001 and abs(N(Rational(1, 10)*10/168) - 6*10**-3) < 10**-4",
        "abs(N(6 - log(Rational(94, 100)/(6*Rational(1, 1000)), 10)) - Rational(38, 10)) < 0.02",
    ],
    "bac-d-2008-sc-pc-ex3": [
        "abs(N(10*sin(pi/9)) - Rational(342, 100)) < 0.005 and abs(N(2*Rational(695, 10000)/Rational(9, 100)) - Rational(154, 100)) < 0.005",
        "abs(N(Rational(2, 10)*(10*sin(pi/9) - Rational(154, 100))) - Rational(38, 100)) < 0.005",
        "abs(N(Rational(1, 2)*Rational(154, 100)*Rational(42, 100)**2) - Rational(136, 1000)) < 0.001 and abs(N(Rational(154, 100)*Rational(42, 100)) - Rational(65, 100)) < 0.005",
        "abs(N((-Rational(22, 100) + sqrt(Rational(22, 100)**2 + 40))/10) - Rational(61, 100)) < 0.005",
    ],
    "bac-d-2008-sc-pc-ex4": [
        "close(Rational(20, 100), Rational(1, 5)) and close(20*Rational(3, 100), 3*Rational(1, 5))",
        "close(Rational(2, 1)/Rational(1, 5), 10) and close(2*9 + 1, 19) and (2*10 + 1)*Rational(1, 10) > 2",
    ],
    "bac-c-2008-sn-pc-ex2": [
        "abs(N(76*Rational(12, 10)*1000/(100*63)) - Rational(145, 10)) < 0.05 and abs(N(10**Rational(-15, 10)*2/Rational(145, 10)) - Rational(436, 100)*10**-3) < 2*10**-5 and close(Rational(246, 100)/(82*Rational(3, 10)), Rational(1, 10)) and close(14 + log(Rational(1, 10), 10), 13)",
    ],
    "bac-c-2008-sn-pc-ex3": [
        "abs(N(2*pi*Rational(423, 10)*10**6*sqrt(Rational(423, 10)*10**6/(Rational(667, 100)*10**-11*Rational(598, 100)*10**24))) - Rational(866, 100)*10**4) < 100",
    ],
    "bac-c-2008-sn-pc-ex4": [
        "abs(N(4*pi*10**-7*500/Rational(4, 10)*Rational(1, 100)) - Rational(157, 100)*10**-5) < 10**-7 and abs(N(500**2*15*10**-4*4*pi*10**-7/Rational(4, 10)) - Rational(12, 100)*10**-2) < 3*10**-5",
        "abs(N(500**2*15*10**-4*4*pi*10**-7/Rational(4, 10)*Rational(1, 100)/Rational(5, 100)) - Rational(24, 10)*10**-4) < 10**-5 and abs(N(500**2*15*10**-4*4*pi*10**-7/Rational(4, 10)*Rational(25, 10)) - 3*10**-3) < 10**-4",
    ],
    "bac-c-2008-sn-pc-ex5": [
        "abs(N(1/(4*pi**2*100**2*10**-5)) - Rational(25, 100)) < 0.005 and close(Rational(3, 10)/Rational(6, 10), Rational(1, 2)) and abs(N(1/(10**-5*2*pi*72)) - 221) < 0.5",
        "abs(N((1/(10**-5*2*pi*72) - 1/(4*pi**2*100**2*10**-5)*2*pi*72)/sqrt(3)) - 61) < 1 and close(2*61, 122) and abs(N(61*Rational(6, 10)) - Rational(366, 10)) < 0.01",
        "abs(N(1/(4*pi**2*100**2*10**-5)*2*pi*100/61) - Rational(26, 10)) < 0.02",
    ],
    "bac-c-2008-sc-pc-ex1": [
        "close(Rational(1, 10)*9/15, 6*Rational(1, 100)) and close(Rational(125, 1000)*3/15, Rational(25, 1000)) and abs(N((27 - 14)*10**-3/300) - Rational(43, 10)*10**-5) < 10**-6",
    ],
    "bac-c-2008-sc-pc-ex2": [
        "close(10**(13 - 14), Rational(1, 10)) and close(2*Rational(111, 10) - 14 + 1, Rational(92, 10)) and close(2*Rational(106, 10) - 14 + 1, Rational(82, 10))",
    ],
    "bac-c-2008-sc-pc-ex3": [
        "close(Rational(216, 10)/120, Rational(18, 100)) and close((Rational(378, 10) - 9)/120, Rational(24, 100)) and close((Rational(576, 10) - Rational(216, 10))/120, Rational(3, 10)) and close((81 - Rational(378, 10))/120, Rational(36, 100)) and close((108 - Rational(576, 10))/120, Rational(42, 100)) and close((Rational(1386, 10) - 81)/120, Rational(48, 100))",
        "close((Rational(48, 100) - Rational(18, 100))/Rational(3, 10), 1) and close(1 - Rational(8, 10), Rational(2, 10)) and close(1 - Rational(8, 10)*(Rational(48, 100)**2 - Rational(18, 100)**2)/(2*Rational(99, 1000)), Rational(2, 10))",
    ],
    "bac-c-2008-sc-pc-ex4": [
        "abs(N(2*Rational(16, 10)*10**-19*Rational(5, 100)*Rational(5, 2)/(Rational(664, 100)*10**-27)) - 6*10**6) < 5*10**4 and abs(N(Rational(664, 100)*10**-27*(2*Rational(16, 10)*10**-19*Rational(5, 100)*Rational(5, 2)/(Rational(664, 100)*10**-27))**2/(4*Rational(16, 10)*10**-19)) - Rational(38, 10)*10**5) < 10**4",
        "abs(N(2/Rational(2, 10)*sqrt(2*10**4*Rational(167, 100)*10**-27/(Rational(16, 10)*10**-19))*(sqrt(7) - sqrt(6))) - Rational(284, 10)*10**-3) < 10**-4",
    ],
    "bac-c-2008-sc-pc-ex5": [
        "close(Rational(20, 100), Rational(1, 5)) and close(2*pi*100, 200*pi) and close(2/Rational(2, 10), 10) and close(2/Rational(2, 10) - Rational(1, 2), Rational(95, 10)) and close(20*Rational(3, 100), Rational(6, 10))",
        "close(cos(200*pi*Rational(3, 100) - pi/2 - pi/2), -1)",
    ],
}
