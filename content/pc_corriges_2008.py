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

from pc_chapitres import AB, CH, CIN, GRAV, LAP, MCU, OND, ORG  # noqa: E402,F401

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
}
