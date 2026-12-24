"""Physique-chimie — corrigés des épreuves de 2021 dont l'énoncé est vérifié
dans content/pc_sujets (le corrigé remplace alors le renvoi « tombé au bac »).

Énoncés : repris tels quels de content/pc_sujets/PC_<série>_2021_<session>.md
(vérifiés contre le PDF du sujet).

Corrigés, selon le fichier PC_<série>_2021_<session>_corrige.pdf servi par le site :
- fichier sans restriction d'usage : corrigé transcrit (``source="fichier"``) ;
  une partie absente est rédigée et marquée « *Complément BacUp (non officiel).* » ;
- fichier dont l'auteur interdit la modification ou l'usage commercial, ou pas de
  fichier : corrigé rédigé par BacUp selon les habitudes des correcteurs
  mauritaniens (``source="bacup"``, marqué « *Corrigé BacUp (non officiel).* ») ;
  le fichier ne sert qu'à vérifier les résultats, ses écarts vont dans ``note``.
Chaque application numérique est refaite dans CHECKS (fin de fichier).

Chargement (après simulation) :
    python scripts/load_enonces.py pc_corriges_2021 --apply
    python scripts/load_corrections.py pc_corriges_2021 --apply
"""

from pc_chapitres import AB, CIN, IND, LAP, MCU, OPT, ORG, OSC, RLC  # noqa: E402,F401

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


# ═══════════════════════════════ D 2021 — session normale ═════════════════════
# Fichier PC_D_2021_sn_corrige.pdf : corrigé d'enseignant dont l'auteur interdit la
# modification et l'usage commercial → corrigés BacUp, vérifiés contre ce fichier.
# L'exercice 3 est déjà rédigé dans pc_cinematique (bac-d-2021-sn-pc-ex3).

_add("bac-d-2021-sn-pc-ex1", r"""
**Exercice 1 (4pts)**

**1.**

**1.1.** Citer deux facteurs cinétiques et préciser leur influence sur l'évolution d'une réaction chimique.

**1.2.** Généralement la vitesse d'une réaction chimique diminue au cours du temps. Dire pourquoi.

**2.** On étudie expérimentalement la cinétique de la réaction d'oxydation de l'ion iodure $I^-$ par l'ion peroxodisulfate $S_2O_8^{2-}$.

On donne : $E^0_{S_2O_8^{2-}/SO_4^{2-}} = 2{,}1\ V$ et $E^0_{I_2/I^-} = 0{,}6\ V$

| Expérience n° | 1 | 2 |
|---|---|---|
| $[S_2O_8^{2-}]$ | $10^{-2}$ mol/L | $10^{-2}$ mol/L |
| $[I^-]_0$ | $4.10^{-2}$ mol/L | $4.10^{-2}$ mol/L |
| température | 20°C | 30°C |

*D'après la figure :* $[S_2O_8^{2-}]$ en $10^{-3}\ \text{mol/L}$ (un carreau = $1 \times 10^{-3}\ \text{mol/L}$), $t$ en s (un carreau = $25\ \text{s}$) ; les deux courbes partent de $10 \times 10^{-3}\ \text{mol/L}$ et décroissent, la courbe (a) plus vite que la courbe (b) ; une tangente est tracée sur la courbe (b).

**2.1.** Ecrire les demi-équations et l'équation bilan de cette réaction.

**2.2.** Le dosage du diode formé lors de deux expériences, dont les conditions initiales sont consignées dans le tableau, a permis de tracer les courbes de la figure. En utilisant la courbe (b), calculer la vitesse instantanée de disparition de l'ion peroxodisulfate à t=75s. Déduire la vitesse de formation de l'ion $SO_4^{2-}$ à cet instant.

**2.3.** Identifier la courbe correspondante à chaque expérience.

**2.4.** Les mesures nécessaires à l'établissement de ses courbes ont été effectuées après avoir plongé l'échantillon à doser dans de l'eau glacée. Expliquer.

**2.5.** Déterminer la composition du mélange à t=25s pour la courbe (a).
""", r"""
**1.1.** Deux facteurs cinétiques :
- la température : quand elle augmente, la réaction est plus rapide ;
- la concentration initiale des réactifs : plus elle est grande, plus la réaction est rapide.

**1.2.** Les réactifs sont consommés au fur et à mesure : leurs concentrations diminuent, les chocs efficaces entre réactifs deviennent moins fréquents et la vitesse de la réaction diminue.

**2.1.** $E^0(S_2O_8^{2-}/SO_4^{2-}) > E^0(I_2/I^-)$ : l'ion peroxodisulfate oxyde l'ion iodure.
- Réduction : $S_2O_8^{2-} + 2e^- \rightarrow 2SO_4^{2-}$
- Oxydation : $2I^- \rightarrow I_2 + 2e^-$
- Bilan : $S_2O_8^{2-} + 2I^- \rightarrow 2SO_4^{2-} + I_2$

**2.2.** La vitesse de disparition de $S_2O_8^{2-}$ à $t = 75\ \text{s}$ est l'opposé du coefficient directeur de la tangente à la courbe (b) en ce point. La tangente passe, d'après la figure, par les points $(0\ ;\ 8 \times 10^{-3}\ \text{mol/L})$ et $(150\ \text{s}\ ;\ 1{,}25 \times 10^{-3}\ \text{mol/L})$ :
$$v_d(S_2O_8^{2-}) = -\frac{d[S_2O_8^{2-}]}{dt} = -\frac{(1{,}25 - 8) \times 10^{-3}}{150 - 0} = 4{,}5 \times 10^{-5}\ \text{mol.L}^{-1}.\text{s}^{-1}$$
(valeur approchée : lecture graphique).

D'après l'équation bilan, il se forme deux ions $SO_4^{2-}$ quand un ion $S_2O_8^{2-}$ disparaît :
$$v_f(SO_4^{2-}) = 2\,v_d(S_2O_8^{2-}) = 9 \times 10^{-5}\ \text{mol.L}^{-1}.\text{s}^{-1}$$

**2.3.** Les deux expériences ne diffèrent que par la température. La réaction est plus rapide à $30\ °C$ : la concentration de $S_2O_8^{2-}$ y diminue plus vite. La courbe (a), qui décroît le plus vite, correspond donc à l'expérience 2 ($30\ °C$) et la courbe (b) à l'expérience 1 ($20\ °C$).

**2.4.** Le refroidissement brutal dans l'eau glacée (trempe) arrête pratiquement la réaction : la composition du prélèvement ne change plus pendant le dosage, qui donne donc la composition du mélange à l'instant du prélèvement.

**2.5.** À $t = 25\ \text{s}$, la courbe (a) donne $[S_2O_8^{2-}] = 6 \times 10^{-3}\ \text{mol/L}$. La concentration d'ions $S_2O_8^{2-}$ qui ont réagi est donc $10^{-2} - 6 \times 10^{-3} = 4 \times 10^{-3}\ \text{mol/L}$, d'où, avec l'équation bilan :
- $[S_2O_8^{2-}] = 6 \times 10^{-3}\ \text{mol/L}$ ;
- $[I^-] = 4 \times 10^{-2} - 2 \times 4 \times 10^{-3} = 3{,}2 \times 10^{-2}\ \text{mol/L}$ ;
- $[SO_4^{2-}] = 2 \times 4 \times 10^{-3} = 8 \times 10^{-3}\ \text{mol/L}$ ;
- $[I_2] = 4 \times 10^{-3}\ \text{mol/L}$.
""", CIN, "bacup", note="Le fichier corrigé du site écrit 4,5.10^-3 et 9.10^-3 mol/L.s en 2.2 alors que son propre calcul donne 4,5.10^-5 et 9.10^-5 ; les autres résultats concordent.")

_add("bac-d-2021-sn-pc-ex2", r"""
**Exercice 2 (5pts)**

**1.** Donner les noms systématiques des composés de formules semi-développées suivantes ainsi que leurs fonctions:

① $CH_3-CH(OH)-CH_3$ ; ② $CH_3-CH_2-CH_2-CHO$ ; ③ $CH_3-CO-CH_2-CH_3$ ; ④ $CH_3-COOH$

**2.** Donner les formules semi-développées d'un isomère de position et d'un isomère de fonction du composé ① puis d'un isomère de chaine du composé ②.

**3.** On fait réagir le composé ① avec le composé ④ pour obtenir un composé organique E.

**3.1.** Déterminer la formule semi-développée et le nom du composé E.

**3.2.** Donner les noms de deux autres composés qui peuvent réagir avec le composé ① pour obtenir le même composé E.

**4.** On fait l'oxydation ménagée du composé ① à l'aide d'une solution de permanganate de potassium $(K^+ + MnO_4^-)$. Ecrire l'équation bilan de la réaction et donner le nom et la fonction du composé organique obtenu.

**5.** On fait réagir le composé ④ avec une amine A. En chauffant fortement le corps obtenu il se forme de l'eau et un amide de formule brute $C_4H_9ON$.

**5.1.** Quelles sont les formules semi-développées possibles de A?

**5.2.** Sachant que A est une amine primaire, écrire la formule semi-développée de l'amide et donner son nom.
""", r"""
**1.**
- ① $CH_3-CH(OH)-CH_3$ : propan-2-ol, alcool secondaire ;
- ② $CH_3-CH_2-CH_2-CHO$ : butanal, aldéhyde ;
- ③ $CH_3-CO-CH_2-CH_3$ : butanone, cétone ;
- ④ $CH_3-COOH$ : acide éthanoïque, acide carboxylique.

**2.**
- Isomère de position de ① (même chaîne, groupe $OH$ déplacé) : $CH_3-CH_2-CH_2-OH$, propan-1-ol.
- Isomère de fonction de ① (même formule brute $C_3H_8O$, autre fonction) : $CH_3-O-CH_2-CH_3$, méthoxyéthane (étheroxyde).
- Isomère de chaîne de ② (chaîne ramifiée) : $CH_3-CH(CH_3)-CHO$, 2-méthylpropanal.

**3.1.** C'est une estérification :
$$CH_3-COOH + CH_3-CH(OH)-CH_3 \rightleftharpoons CH_3-COO-CH(CH_3)-CH_3 + H_2O$$
E : $CH_3-COO-CH(CH_3)-CH_3$, éthanoate de 1-méthyléthyle.

**3.2.** On obtient le même ester, par une réaction rapide et totale, avec un dérivé de l'acide éthanoïque :
- le chlorure d'éthanoyle $CH_3-COCl$ ;
- l'anhydride éthanoïque $(CH_3-CO)_2O$.

**4.** Le propan-2-ol, alcool secondaire, s'oxyde en cétone.
$$(CH_3-CH(OH)-CH_3 \rightarrow CH_3-CO-CH_3 + 2H^+ + 2e^-) \times 5$$
$$(MnO_4^- + 8H^+ + 5e^- \rightarrow Mn^{2+} + 4H_2O) \times 2$$
$$5\,CH_3-CH(OH)-CH_3 + 2MnO_4^- + 6H^+ \rightarrow 5\,CH_3-CO-CH_3 + 2Mn^{2+} + 8H_2O$$
Le composé obtenu est la propanone $CH_3-CO-CH_3$ ; c'est une cétone.

**5.1.** L'acide éthanoïque apporte le groupe $CH_3-CO-$ (deux atomes de carbone). L'amide $C_4H_9ON$ en compte quatre : l'amine A contient donc deux atomes de carbone, $C_2H_7N$. Formules possibles :
- $CH_3-CH_2-NH_2$ (éthanamine, amine primaire) ;
- $CH_3-NH-CH_3$ (N-méthylméthanamine, amine secondaire).

**5.2.** Avec l'amine primaire $CH_3-CH_2-NH_2$, on forme d'abord l'éthanoate d'éthylammonium, qui perd une molécule d'eau quand on le chauffe :
$$CH_3-COO^-\,CH_3-CH_2-NH_3^+ \rightarrow CH_3-CO-NH-CH_2-CH_3 + H_2O$$
L'amide est $CH_3-CO-NH-CH_2-CH_3$ : N-éthyléthanamide.
""", ORG, "bacup", note="Résultats conformes au fichier corrigé du site ; celui-ci ne nomme pas le produit de la question 4.")

_add("bac-d-2021-sn-pc-ex4", r"""
**Exercice 4 (5pts)**

On néglige le phénomène d'induction dans les questions 1 et 2

On dispose d'une barre de cuivre MN homogène, de masse m = 40g, de deux rails également de cuivre distant de d=20cm et d'un générateur G.

**1.** Les rails sont disposés horizontalement comme le montre la figure 1. La barre qui peut glisser sans frottement, le long des deux rails reste perpendiculaire aux rails et maintient avec eux un contact électrique en M et N.

Le circuit ainsi constitué est placé dans un champ magnétique uniforme $\vec{B}$, dont la direction reste toujours perpendiculaire au plan des rails et de valeur constante B= 0,5T.

L'intensité I du courant électrique qui parcourt le circuit peut varier.

**1.1.** Quelle est la direction et le sens de $\vec{B}$ pour que la barre s'éloigne du générateur G.

**1.2.** Calculer l'intensité de la force électromagnétique qui s'exerce sur la barre MN si I=5A.

**2.** On dispose maintenant les rails verticalement comme l'indique la figure 2 ci-contre. La barre est munie de deux crochets qui s'adaptent sur les rails permettant le glissement.

**2.1.** Quelle est maintenant la direction et le sens de $\vec{B}$ pour que la barre MN glisse sans frottement vers G.

**2.2.** Déterminer la valeur minimale de l'intensité du courant I à partir de la quelle la barre commence à monter.

**2.3.** La barre est maintenant reliée à l'extrémité supérieure d'un ressort parfaitement élastique de raideur K=10N/m dont l'autre extrémité est fixe comme le montre la figure 3.

La barre s'équilibre lorsque le ressort s'allonge de 1cm ; calculer alors l'intensité du courant.

**3.** On remplace dans la figure 3 le générateur par un fil conducteur et on supprime le ressort. On constante que la barre commence à ce déplacer vers le bas. La résistance totale du circuit ainsi constitué est r = 2Ω.

**3.1.** Exprimer en fonction de la vitesse V de la barre, la force électromotrice e induite dans le circuit et l'intensité i du courant induit qui le parcourt, en précisant le sens de ce courant dans la barre.

**3.2.** Déterminer la direction et le sens de la force électromagnétique $\vec{f}$ qui agit sur la barre MN animée de la vitesse V. Exprimer le module de cette force en fonction de V.
""", r"""
**1.1.** La barre parcourue par le courant est soumise à la force de Laplace $\vec{F} = I\,\vec{MN} \wedge \vec{B}$. Pour que $\vec{F}$ soit horizontale et éloigne la barre du générateur, $\vec{B}$ doit être perpendiculaire au plan horizontal des rails : $\vec{B}$ est vertical, et la règle de la main droite appliquée au sens du courant de la figure 1 donne $\vec{B}$ dirigé vers le haut.

**1.2.** $\vec{B}$ est perpendiculaire à la barre : $F = I\,d\,B = 5 \times 0{,}20 \times 0{,}5 = 0{,}5\ \text{N}$.

**2.1.** Pour que la barre glisse le long des rails verticaux, $\vec{F}$ doit être verticale : $\vec{B}$ est horizontal, perpendiculaire au plan des rails, et la règle de la main droite appliquée au sens du courant de la figure 2 donne $\vec{B}$ entrant dans le plan de la figure.

**2.2.** Forces sur la barre : son poids $\vec{P}$ (vers le bas), la force de Laplace $\vec{F}$ (vers le haut) et les réactions des rails, horizontales. La barre commence à monter quand $F \geq P$ :
$$I\,d\,B \geq m\,g \Rightarrow I \geq \frac{m\,g}{d\,B} = \frac{0{,}040 \times 10}{0{,}20 \times 0{,}5} = 4\ \text{A}$$
L'intensité minimale est $I_{min} = 4\ \text{A}$.

**2.3.** À l'équilibre, le ressort allongé de $x = 1\ \text{cm}$ tire la barre vers le bas avec une tension $T = Kx$. Sur la verticale : $F - P - T = 0$, soit $I\,d\,B = m\,g + K\,x$ :
$$I = \frac{m\,g + K\,x}{d\,B} = \frac{0{,}040 \times 10 + 10 \times 0{,}01}{0{,}20 \times 0{,}5} = 5\ \text{A}$$

**3.1.** Quand la barre descend de $x$, la surface du circuit traversée par $\vec{B}$ augmente : $S = S_0 + d\,x$ et $\phi = B\,(S_0 + d\,x)$ (normale orientée dans le sens de $\vec{B}$).
$$e = -\frac{d\phi}{dt} = -B\,d\,\frac{dx}{dt} = -B\,d\,V = -0{,}5 \times 0{,}20 \times V = -0{,}1\,V$$
$$i = \frac{e}{r} = -\frac{B\,d\,V}{r} = -0{,}05\,V$$
$e$ et $i$ sont négatifs : le courant induit circule dans le sens opposé au sens choisi pour orienter le circuit, c'est-à-dire de N vers M dans la barre.

**3.2.** D'après la loi de Lenz, la force de Laplace due au courant induit s'oppose au mouvement qui lui donne naissance : $\vec{f}$ est verticale et dirigée vers le haut. Son module :
$$f = |i|\,d\,B = \frac{B^2d^2V}{r} = \frac{0{,}5^2 \times 0{,}20^2}{2}\,V = 5 \times 10^{-3}\,V$$
""", IND, "bacup", chapitres=[LAP], note="Les sens de B (questions 1.1 et 2.1) et du courant induit (3.1) dépendent des figures du sujet ; ils concordent avec le fichier corrigé du site. Valeurs numériques identiques à celles du fichier.")



# ═══════════════════════════════ D 2021 — session complémentaire ═══════════════
# Fichier PC_D_2021_sc_corrige.pdf : même enseignant, même interdiction de modifier
# → corrigés BacUp, vérifiés contre ce fichier. L'exercice 3 est dans pc_cinematique.

_add("bac-d-2021-sc-pc-ex1", r"""
**Exercice 1 (4pts)**

On réalise pour différentes expériences la même réaction d'hydrolyse d'un même ester le méthanoate d'éthyle de formule brute $C_3H_6O_2$ dans deux ballons (A) et (B) dans des conditions différentes.

On étudie l'équilibre chimique hydrolyse-estérification.

**1.** Ecrire l'équation chimique en remplaçant les différents composés organiques par leurs formules semi-développées et en indiquant leurs noms.

**2.** Les conditions initiales des expériences dans les deux ballons sont décrites ci-dessous.

| Expérience dans (A) | Température : $T_1=60°$ | Catalyseur : ion $H^+$ | $n_i(ester)=0{,}6mol$ | $n_i(eau)=0{,}6mol$ |
|---|---|---|---|---|
| Expérience dans (B) | Température : $T_2=80°$ | Catalyseur : ion $H^+$ | $n_i(ester)=0{,}3mol$ | $n_i(eau)=0{,}6mol$ |

On suit par la suite l'évolution du système chimique dans les deux ballons en dosant l'acide formé à différents instants puis on déduit le nombre de moles d'alcool formé. Sur la figure ci-contre on a tracé les courbes de variation du nombre de moles d'alcool formé au cours du temps et ceci pour les deux expériences ainsi réalisées.

*D'après la figure :* $n(\text{alcool})$ en $10^{-2}\ \text{mol}$, $t$ en min (graduations 0 à 100) ; les deux courbes croissent puis atteignent un palier : $20 \times 10^{-2}\ \text{mol}$ pour (A), $13{,}72 \times 10^{-2}\ \text{mol}$ pour (B).

Montrer, en exploitant les deux courbes, que ces expériences montrent que les réactions inverses hydrolyse et estérification sont lentes et limitées.

**3.**

**3.1.** Déterminer la composition molaire du système chimique dans chacun des deux ballons à l'équilibre chimique.

**3.2.** En déduire la constante d'équilibre pour les deux systèmes chimiques dans (A) et (B).

**3.3.** Que peut-on conclure à propos du caractère énergétique des réactions d'hydrolyse et d'estérification?

**4.** Dans une deuxième expérience on prépare un mélange initial formé de 2 mol d'ester ; 4 mol d'eau ; 3mol d'alcool et 2 mol d'acide. A une date ultérieure t, on dose l'acide restant et on trouve à cette date t un nombre de moles, n(acide)=1,8mol. Quel est le sens d'évolution spontanée de la réaction à cette date t ?
""", r"""
**1.** Hydrolyse de l'ester (réaction inverse : estérification) :
$$HCOO-CH_2-CH_3 + H_2O \rightleftharpoons HCOOH + CH_3-CH_2-OH$$
méthanoate d'éthyle + eau $\rightleftharpoons$ acide méthanoïque + éthanol.

**2.**
- Le nombre de moles d'alcool augmente progressivement pendant plusieurs dizaines de minutes avant d'atteindre son palier : la réaction est lente.
- Au palier, l'alcool formé ($0{,}20\ \text{mol}$ dans (A), $0{,}137\ \text{mol}$ dans (B)) reste inférieur à ce que donnerait une réaction totale ($0{,}6\ \text{mol}$ dans (A), $0{,}3\ \text{mol}$ dans (B)) : la réaction est limitée par la réaction inverse, l'estérification.

Hydrolyse et estérification, réactions inverses l'une de l'autre, sont donc lentes et limitées.

**3.1.** À l'équilibre, $n(\text{acide}) = n(\text{alcool}) = x_{eq}$, $n(\text{ester}) = n_i(\text{ester}) - x_{eq}$ et $n(\text{eau}) = n_i(\text{eau}) - x_{eq}$.
- Ballon (A), $x_{eq} = 0{,}20\ \text{mol}$ : alcool $0{,}20\ \text{mol}$ ; acide $0{,}20\ \text{mol}$ ; ester $0{,}6 - 0{,}2 = 0{,}40\ \text{mol}$ ; eau $0{,}6 - 0{,}2 = 0{,}40\ \text{mol}$.
- Ballon (B), $x_{eq} = 0{,}1372\ \text{mol}$ : alcool $0{,}1372\ \text{mol}$ ; acide $0{,}1372\ \text{mol}$ ; ester $0{,}3 - 0{,}1372 = 0{,}1628\ \text{mol}$ ; eau $0{,}6 - 0{,}1372 = 0{,}4628\ \text{mol}$.

**3.2.** Constante d'équilibre de l'hydrolyse (le volume se simplifie) :
$$K = \frac{n(\text{acide})\,n(\text{alcool})}{n(\text{ester})\,n(\text{eau})}$$
- (A) : $K = \dfrac{0{,}2 \times 0{,}2}{0{,}4 \times 0{,}4} = 0{,}25$
- (B) : $K = \dfrac{0{,}1372^2}{0{,}1628 \times 0{,}4628} \approx 0{,}25$

**3.3.** La constante d'équilibre est la même à $60°$ et à $80°$ : elle ne dépend pas de la température. L'hydrolyse et l'estérification sont athermiques.

**4.** Quotient de réaction initial de l'hydrolyse :
$$Q_{r,i} = \frac{n(\text{acide})\,n(\text{alcool})}{n(\text{ester})\,n(\text{eau})} = \frac{2 \times 3}{2 \times 4} = 0{,}75 > K = 0{,}25$$
Le système évolue dans le sens inverse de l'hydrolyse, c'est-à-dire dans le sens de l'estérification. Le dosage le confirme : l'acide passe de $2\ \text{mol}$ à $1{,}8\ \text{mol}$, il est consommé.
""", ORG, "bacup", chapitres=[CIN], note="Résultats conformes au fichier corrigé du site.")

_add("bac-d-2021-sc-pc-ex2", r"""
**Exercice 2 (5pts)**

On considère deux solutions acides de même concentration $C=10^{-2}mol/L$.

$S_1$ est une solution d'acide chlorhydrique de pH=2 et $S_2$ est une solution d'acide méthanoïque de pH=2,9.

**1.** En déterminant les concentrations en ions $H_3O^+$ de $S_1$ et $S_2$, montrer que l'une est une solution d'acide fort et l'autre une solution d'acide faible.

Écrire les équations-bilans des réactions de ces acides avec l'eau.

**2.** On considère la solution de l'acide faible.

**2.1.** Vérifier que la constante pKa du couple correspondant à cet acide faible est égale à 3,74.

**2.2.** Etablir l'expression de son pH en fonction de C et pKa du couple acide-base correspondant. (On supposera que cet acide est très faiblement ionisé).

**2.3.** Calculer le coefficient de dissociation $\alpha$.

**2.4.** On dilue cette solution 10 fois pour obtenir une nouvelle solution de concentration molaire C'. Calculer la concentration molaire C' et la valeur du pH de la solution diluée.

**3.** Soit $V_1$ le volume d'eau à ajouter à un volume $V=10^{-2}L$ de la solution $S_1$ pour obtenir une solution $S'_1$ de volume $V'_1$ et de pH=3,4. Déterminer $V_1$.
""", r"""
**1.**
- $S_1$ : $[H_3O^+] = 10^{-pH} = 10^{-2}\ \text{mol/L} = C$ : l'acide est totalement ionisé, c'est un acide fort.
$$HCl + H_2O \rightarrow H_3O^+ + Cl^-$$
- $S_2$ : $[H_3O^+] = 10^{-2{,}9} = 1{,}26 \times 10^{-3}\ \text{mol/L} < C$ : l'acide n'est que partiellement ionisé, c'est un acide faible.
$$HCOOH + H_2O \rightleftharpoons HCOO^- + H_3O^+$$

**2.1.** Dans $S_2$, $[OH^-] \ll [H_3O^+]$ ; l'électroneutralité donne $[HCOO^-] = [H_3O^+] = 1{,}26 \times 10^{-3}\ \text{mol/L}$ et la conservation de la matière $[HCOOH] = C - [HCOO^-] = 8{,}74 \times 10^{-3}\ \text{mol/L}$.
$$pK_a = pH - \log\frac{[HCOO^-]}{[HCOOH]} = 2{,}9 - \log\frac{1{,}26 \times 10^{-3}}{8{,}74 \times 10^{-3}} = 3{,}74$$

**2.2.** Acide très faiblement ionisé : $[HCOOH] \approx C$ et $[HCOO^-] = [H_3O^+]$, d'où
$$K_a = \frac{[H_3O^+]^2}{C} \Rightarrow -\log K_a = -2\log[H_3O^+] + \log C \Rightarrow pH = \frac{1}{2}(pK_a - \log C)$$

**2.3.** $\alpha = \dfrac{[HCOO^-]}{C} = \dfrac{10^{-2{,}9}}{10^{-2}} = 10^{-0{,}9} \approx 0{,}126$, soit environ $12{,}6\ \%$.

**2.4.** $C' = \dfrac{C}{10} = 10^{-3}\ \text{mol/L}$ et $pH' = \dfrac{1}{2}(pK_a - \log C') = \dfrac{1}{2}(3{,}74 + 3) = 3{,}37$.

**3.** $S_1$ est une solution d'acide fort : $[H_3O^+] = C$. La dilution conserve la quantité d'ions $H_3O^+$ : $C\,V = C'_1\,V'_1$ avec $C'_1 = 10^{-3{,}4}\ \text{mol/L}$.
$$V'_1 = \frac{C\,V}{10^{-3{,}4}} = \frac{10^{-2} \times 10^{-2}}{10^{-3{,}4}} \approx 0{,}251\ \text{L}$$
$$V_1 = V'_1 - V = 0{,}251 - 0{,}010 \approx 0{,}24\ \text{L}$$
""", AB, "bacup", note="Résultats conformes au fichier corrigé du site (qui arrondit α à 12,5 %).")

_add("bac-d-2021-sc-pc-ex4", r"""
**Exercice 4 (6pts)**

Un dispositif interférentiel comporte deux sources lumineuses $S_1$ et $S_2$ ponctuelles émettant en concordance de phase une radiation monochromatique de longueur d'onde $\lambda$.

La distance entre $S_1$ et $S_2$ est a.

On place un écran E parallèle au plan formé par $S_1$ et $S_2$ à une distance D=1,5m de ce dernier.

**1.** Pour $a=a_1$ (mm) l'interfrange du système d'interférences obtenu est $i_1=0{,}36mm$.

L'interfrange devient $i_2=0{,}3mm$ pour $a_2=a_1+\varepsilon$ (avec $a_1$ toujours exprimé en mm et $\varepsilon=0{,}6mm$).

**1.1.** Rappeler la définition de l'interfrange.

**1.2.** Déduire des données la valeur de $a_1$ et celle de $\lambda$.

Dans la suite de l'exercice on prendra a=3mm.

**2.** Les faisceaux issus de $S_1$ et $S_2$ ont chacun pour angle d'ouverture $\alpha=0{,}006rad$ et les bords des faisceaux sont parallèles deux à deux.

**2.1.** Représenter les faisceaux émis et hachurer le champ d'interférences. Déterminer la largeur $l$ du champ d'interférences.

**2.2.** Déterminer le nombre de franges brillantes et celui de franges sombres sur l'écran.

**3.** La source S émet à présent deux radiations de longueur d'onde respective $\lambda_1=0{,}48\mu m$ et $\lambda_2=0{,}54\mu m$.

**3.1.** Qu'observe-t-on sur l'écran E ?

**3.2.** A quelle distance de la frange centrale observe-t-on la première coïncidence entre franges brillantes ?

**4.** Les sources $S_1$ et $S_2$ sont maintenant éclairées en lumière blanche.

Quelles sont les longueurs d'onde des radiations appartenant au spectre visible pour lesquelles une frange obscure se forme sur l'écran E à la distance x=2mm de la frange centrale brillante?

On rappelle que le domaine du spectre visible est $0{,}4\mu m \le \lambda \le 0{,}8\mu m$
""", r"""
**1.1.** L'interfrange $i$ est la distance entre les milieux de deux franges brillantes (ou de deux franges sombres) consécutives.

**1.2.** $i = \dfrac{\lambda D}{a}$, donc $i\,a = \lambda D$ ne dépend pas de $a$ : $i_1\,a_1 = i_2\,a_2 = i_2\,(a_1 + \varepsilon)$.
$$a_1 = \frac{i_2\,\varepsilon}{i_1 - i_2} = \frac{0{,}3 \times 0{,}6}{0{,}36 - 0{,}3} = 3\ \text{mm}$$
$$\lambda = \frac{i_1\,a_1}{D} = \frac{0{,}36 \times 10^{-3} \times 3 \times 10^{-3}}{1{,}5} = 7{,}2 \times 10^{-7}\ \text{m} = 0{,}72\ \mu\text{m}$$

**2.1.** Les deux faisceaux, de même ouverture $\alpha$ et à bords parallèles deux à deux, se recouvrent à partir de la distance $d$ des sources telle que $\tan\dfrac{\alpha}{2} \approx \dfrac{\alpha}{2} = \dfrac{a/2}{d}$, soit $d = \dfrac{a}{\alpha}$. Sur l'écran, le champ d'interférences (zone commune aux deux faisceaux, à hachurer sur le schéma) a pour largeur
$$l = \alpha\,(D - d) = \alpha D - a = 0{,}006 \times 1{,}5 - 3 \times 10^{-3} = 6 \times 10^{-3}\ \text{m} = 6\ \text{mm}$$

**2.2.** Avec $a = 3\ \text{mm}$ : $i = \dfrac{\lambda D}{a} = 0{,}36\ \text{mm}$ et le champ s'étend de $-3\ \text{mm}$ à $3\ \text{mm}$ autour de la frange centrale.
- Franges brillantes : $x = k\,i$ avec $|k\,i| \leq 3\ \text{mm}$, soit $|k| \leq 8{,}33$ : $k = -8, \dots, 8$, donc 17 franges brillantes.
- Franges sombres : $x = \left(k + \frac{1}{2}\right) i$ avec $\left|k + \frac{1}{2}\right| \leq 8{,}33$ : $k = -8, \dots, 7$, donc 16 franges sombres.

**3.1.** On observe deux systèmes de franges superposés, d'interfranges différents. Leurs franges centrales coïncident en O ; de part et d'autre, d'autres coïncidences de franges brillantes peuvent apparaître.

**3.2.** Coïncidence de franges brillantes : $k_1\dfrac{\lambda_1 D}{a} = k_2\dfrac{\lambda_2 D}{a}$, soit $\dfrac{k_1}{k_2} = \dfrac{\lambda_2}{\lambda_1} = \dfrac{0{,}54}{0{,}48} = \dfrac{9}{8}$. La première coïncidence a lieu pour $k_1 = 9$ et $k_2 = 8$ :
$$x = \frac{9\,\lambda_1 D}{a} = \frac{9 \times 0{,}48 \times 10^{-6} \times 1{,}5}{3 \times 10^{-3}} = 2{,}16 \times 10^{-3}\ \text{m} = 2{,}16\ \text{mm}$$

**4.** Frange obscure en $x$ : $x = \left(k + \frac{1}{2}\right)\dfrac{\lambda D}{a}$, d'où
$$\lambda = \frac{a\,x}{\left(k + \frac{1}{2}\right) D} = \frac{3 \times 10^{-3} \times 2 \times 10^{-3}}{1{,}5\left(k + \frac{1}{2}\right)} = \frac{8}{2k + 1}\ \mu\text{m}$$
$0{,}4 \leq \lambda \leq 0{,}8\ \mu\text{m}$ donne $5 \leq k \leq 9{,}5$, soit $k = 5, 6, 7, 8, 9$ :

| $k$ | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|
| $\lambda$ (µm) | 0,727 | 0,615 | 0,533 | 0,471 | 0,421 |
""", OPT, "bacup", note="Résultats conformes au fichier corrigé du site.")

# ═══════════════════════════════ C 2021 — session normale ═════════════════════
# Fichier PC_C_2021_sn_corrige.pdf : « projet de corrigé » officiel avec barème,
# sans restriction d'auteur → corrigés transcrits, erreurs corrigées en note.

_add("bac-c-2021-sn-pc-ex1", r"""
**Exercice 1 (4pts)**

**1.**

**1.1.** Citer deux facteurs cinétiques et préciser leur influence sur l'évolution d'une réaction chimique.

**1.2.** Généralement la vitesse d'une réaction chimique diminue au cours du temps. Dire pourquoi.

**2.** On étudie expérimentalement la cinétique de la réaction d'oxydation de l'ion iodure $I^-$ par l'ion peroxodisulfate $S_2O_8^{2-}$

On donne $E^0_{S_2O_8^{2-}/SO_4^{2-}} = 2{,}1V$ et $E^0_{I_2/I^-} = 0{,}6V$

| Expérience n° | 1 | 2 |
|---|---|---|
| $[S_2O_8^{2-}]$ | $10^{-2}mol/L$ | $10^{-2}mol/L$ |
| $[I^-]_0$ | $4.10^{-2}mol/L$ | $4.10^{-2}mol/L$ |
| température | 20°C | 30°C |

*D'après la figure :* $[S_2O_8^{2-}]$ en $10^{-3}\ \text{mol/L}$ en fonction de $t$ (s) ; les deux courbes partent de $10$ ; la courbe (a) décroît plus vite que la courbe (b) ; sur la courbe (a), $[S_2O_8^{2-}] \approx 6$ à $t = 25\ \text{s}$ ; la tangente à la courbe (b) à $t = 75\ \text{s}$ passe par les points ($0$ ; $8$) et ($175$ ; $0$) (lecture approchée).

**2.1.** Ecrire les demi-équations et l'équation bilan de cette réaction.

**2.2.** Le dosage du diode formé lors de deux expériences, dont les conditions initiales sont consignées dans le tableau, a permis de tracer les courbes de la figure. En utilisant la courbe (b), calculer la vitesse instantanée de disparition de l'ion peroxodisulfate à t=75s. Déduire la vitesse de formation de l'ion $SO_4^{2-}$ à cet instant.

**2.3.** Identifier la courbe correspondante à chaque expérience.

2.4.. Les mesures nécessaires à l'établissement de ses courbes ont été effectuées après avoir plongé l'échantillon à doser dans de l'eau glacée. Expliquer.

**2.5.** Déterminer la composition du mélange à t=25s pour la courbe (a).

""", r"""
**1.1.** Deux facteurs cinétiques : la température et la concentration des réactifs (on peut citer aussi le catalyseur). Une augmentation de la température ou de la concentration augmente la vitesse de la réaction, une diminution la diminue ; un catalyseur accélère la réaction.

**1.2.** La vitesse diminue au cours du temps à cause de la diminution des concentrations des réactifs.

**2.1.** Les demi-équations : $2I^- \rightarrow 2e^- + I_2$ et $S_2O_8^{2-} + 2e^- \rightarrow 2SO_4^{2-}$.

L'équation bilan : $2I^- + S_2O_8^{2-} \rightarrow 2SO_4^{2-} + I_2$

**2.2.** La vitesse de disparition correspond à l'opposé du coefficient directeur de la tangente à la courbe (b) au point d'abscisse $t = 75\ \text{s}$ :
$$V_d(S_2O_8^{2-}) = -\frac{[S_2O_8^{2-}]_2 - [S_2O_8^{2-}]_1}{t_2 - t_1} = -\frac{0 - 8 \times 10^{-3}}{175 - 0} \approx 4{,}6 \times 10^{-5}\ \text{mol.L}^{-1}.\text{s}^{-1}$$
Vitesse de formation de $SO_4^{2-}$ : $\dfrac{V_d(S_2O_8^{2-})}{1} = \dfrac{V_f(SO_4^{2-})}{2} \Rightarrow V_f(SO_4^{2-}) = 2V_d(S_2O_8^{2-}) \approx 9{,}2 \times 10^{-5}\ \text{mol.L}^{-1}.\text{s}^{-1}$.

**2.3.** La courbe (a) correspond à l'expérience 2, où la température est plus élevée (réaction plus rapide) ; la courbe (b) correspond à l'expérience 1, où la température est plus basse.

**2.4.** On plonge l'échantillon à doser dans de l'eau glacée pour stopper (bloquer) la réaction : la température est un facteur cinétique.

**2.5.** D'après le graphe, à $t = 25\ \text{s}$ (courbe a) : $[S_2O_8^{2-}]_r = 6 \times 10^{-3}\ \text{mol/L}$, donc $[S_2O_8^{2-}]_d = [S_2O_8^{2-}]_0 - [S_2O_8^{2-}]_r = 4 \times 10^{-3}\ \text{mol/L}$.
- $\dfrac{[S_2O_8^{2-}]_d}{1} = \dfrac{[I^-]_d}{2} \Rightarrow [I^-]_d = 8 \times 10^{-3}\ \text{mol/L}$, d'où $[I^-]_r = [I^-]_0 - [I^-]_d = 3{,}2 \times 10^{-2}\ \text{mol/L}$ ;
- $[SO_4^{2-}]_f = 2[S_2O_8^{2-}]_d = 8 \times 10^{-3}\ \text{mol/L}$ ;
- $[I_2]_f = [S_2O_8^{2-}]_d = 4 \times 10^{-3}\ \text{mol/L}$.

Composition à $t = 25\ \text{s}$ : $[S_2O_8^{2-}] = 6 \times 10^{-3}$, $[I^-] = 3{,}2 \times 10^{-2}$, $[SO_4^{2-}] = 8 \times 10^{-3}$ et $[I_2] = 4 \times 10^{-3}\ \text{mol/L}$.
""", CIN, "fichier")

_add("bac-c-2021-sn-pc-ex2", r"""
**Exercice 2 (3pts)**

Les résultats du dosage de 3 solutions basiques A, B et C par une solution d'acide chlorhydrique de concentration molaire $C_A = 10^{-2}$ mol/L ; sont consignés dans le tableau suivant :

| Volume d'acide versé | 0 | 5 | 9,5 | 10 | 10,5 | 15 |
|---|---|---|---|---|---|---|
| pH de la solution A | 12 | 11,5 | 10,4 | 7 | 3,6 | 2,7 |
| pH de la solution B | 10,6 | 9,2 | 7,4 | 5,75 | 3,6 | 2,7 |
| pH de la solution C | 11,3 | 10,6 | 9,6 | 6,4 | 3,6 | 2,7 |

Données :

- A, B et C sont respectivement des solutions de soude, d'ammoniac et de méthylamine de même concentration $C_B=10^{-2}mol/L$.

- Le volume dosé pour chacune des 3 solutions basiques est de $10cm^3$.

**1.** La comparaison des valeurs initiales des pH des solutions basiques permet-elle de comparer la force relative des bases étudiées ? Justifier la réponse.

**2.1.** Définir l'équivalence acido-basique. Préciser le volume d'acide chlorhydrique versé dans chacune des 3 solutions basiques à l'équivalence?

**2.2.** La comparaison des valeurs des pH aux points d'équivalence dans les 3 dosages confirme-t-elle la réponse à la $1^{ère}$ question ? Justifier.

**2.3.** Comparer les valeurs des pH des 3 mélanges après l'équivalence et à volume égal versé. Expliquer ce résultat.

**2.4.** Déterminer à partir du tableau les valeurs des pKa des couples acide/base: $NH_4^+/NH_3$ et $CH_3NH_3^+/CH_3NH_2$

""", r"""
**1.** Oui : pour des solutions basiques de même concentration, la plus basique est celle dont le pH est le plus élevé. Donc la solution A est la plus basique, puis la solution C et enfin la solution B.

**2.1.** L'équivalence acido-basique correspond à la disparition du dosé, c'est-à-dire $n_A = n_B \Leftrightarrow C_AV_{Aéq} = C_BV_B$, soit $V_{Aéq} = \dfrac{C_BV_B}{C_A} = 10\ \text{cm}^3$ pour les trois solutions.

**2.2.** Oui. Lors du dosage d'une base forte par un acide fort, $pH_{éq} = 7$, alors qu'à l'équivalence lors du dosage d'une base faible par un acide fort, le milieu est acide ($pH_{éq} < 7$). Or pour des solutions acides de même concentration, l'acide le plus fort est celui dont le pH est le moins élevé, et l'acide faible le plus fort correspond à la base conjuguée la plus faible : $pH_{éqB} < pH_{éqC}$. D'où la solution A est la plus basique, puis la solution C et enfin la solution B.

**2.3.** Après l'équivalence, les pH sont les mêmes, car le pH est fixé par l'excès d'acide fort :
$$pH = -\log\left(\frac{C_AV_A - C_AV_{AE}}{V_A + V_B}\right)$$
et $V_A$, $V_B$ et $V_{AE}$ sont les mêmes pour les trois expériences.

**2.4.** Le pKa est égal au pH à la demi-équivalence ($V_A = 5\ \text{cm}^3$), d'où : $pK_a(NH_4^+/NH_3) = 9{,}2$ et $pK_a(CH_3NH_3^+/CH_3NH_2) = 10{,}6$.
""", AB, "fichier")

_add("bac-c-2021-sn-pc-ex3", r"""
**Exercice 3 (4pts)**

On donne $g=10m/s^2$

On suspend à l'extrémité inferieure d'un ressort de masse négligeable à spires non jointives et de coefficient de raideur K un solide S de masse m=100g (voir fig1).

A l'équilibre le ressort est allongé de 10cm.

**1.** Calculer la raideur K du ressort.

**2.** Le pendule élastique précédant est maintenant placé sur un plan horizontal et la masse peut se déplacer sans frottement le long de l'axe horizontal X'X (fig2).

A la date t=0, le solide S étant en position d'équilibre, on lui communique une vitesse $\vec{V}_0$ de valeur $V_0= 0{,}4m/s$ dirigée suivant l'axe du ressort comme l'indique la figure.

**2.1.** Etablir l'équation différentielle du mouvement du centre d'inertie G du solide S.

**2.2.** Déterminer l'équation horaire du mouvement de G.

**3.** On prendra l'énergie potentielle de pesanteur du système nulle sur le plan horizontal passant par G. Exprimer, à la date t, l'énergie mécanique totale E du système (ressort ; solide ; terre) en fonction de K, m, x et V puis en fonction de K et de l'élongation maximale $x_m$.

**4.** La figure 3, représente les courbes $C_1$ et $C_2$ des variat[?]s des énergies cinétique $E_C$ et potentielle $E_P$ en fonction du temps.

*D'après la figure 3 :* énergies en $10^{-3}\ \text{J}$ ; les courbes $C_1$ et $C_2$ oscillent entre $0$ et $8$ ; à $t = 0$, $C_1$ vaut $0$ et $C_2$ vaut $8$ ; graduation de l'axe des temps : $\dfrac{\pi}{20}\ \text{s}$.

**4.1.** Identifier la courbe représentative de chaque énergie.

**4.2.** En utilisant les courbes de la figure 3, retrouver les valeurs de la constante de raideur K du ressort utilisé et de la masse m du solide S.

""", r"""
**1.** $\sum \vec{F} = \vec{0} \Leftrightarrow \vec{P} + \vec{T} = \vec{0}$ ; en projetant suivant la verticale : $P - T = 0 \Leftrightarrow K\Delta l = mg$, donc $K = \dfrac{mg}{\Delta l} = \dfrac{0{,}1 \times 10}{0{,}1} = 10\ \text{N/m}$.

**2.1.** $\sum \vec{F} = m\vec{a} \Leftrightarrow \vec{P} + \vec{T} + \vec{R} = m\vec{a}$ ; en projetant suivant l'axe $Ox$ : $-T = ma \Leftrightarrow -Kx = ma$, d'où
$$\frac{d^2x}{dt^2} + \frac{K}{m}x = 0$$
C'est l'équation différentielle caractérisant un mouvement rectiligne sinusoïdal de pulsation $\omega = \sqrt{\dfrac{K}{m}}$.

**2.2.** L'équation horaire du mouvement : $x = x_m\cos(\omega t + \varphi)$, avec $\omega = \sqrt{\dfrac{K}{m}} = \sqrt{\dfrac{10}{0{,}1}} = 10\ \text{rad/s}$.

Conditions initiales : $x_0 = x_m\cos\varphi$ (1) et $V_0 = -x_m\omega\sin\varphi$ (2). Avec $V_0^2 = \omega^2(x_m^2 - x_0^2)$ et $x_0 = 0$ : $x_m = \left|\dfrac{V_0}{\omega}\right| = 4 \times 10^{-2}\ \text{m}$.

D'après (1), $\cos\varphi = \dfrac{x_0}{x_m} = 0$ ; $\vec{V}_0$ étant orienté dans le sens négatif de l'axe (figure), $V_0 < 0$, d'où $\varphi = \dfrac{\pi}{2}$.

L'équation horaire : $x = 4 \times 10^{-2}\cos\left(10t + \dfrac{\pi}{2}\right)$ (en m).

**3.** $E_m = E_c + E_{pp} + E_{pe}$ ; or $E_{pp} = 0$, $E_c = \dfrac{1}{2}mV^2$ et $E_{pe} = \dfrac{1}{2}Kx^2$, soit $E_m = \dfrac{1}{2}mV^2 + \dfrac{1}{2}Kx^2$.

En fonction de K et $x_m$ : avec $x = x_m\cos(\omega t + \varphi)$, $V = -x_m\omega\sin(\omega t + \varphi)$ et $m\omega^2 = K$,
$$E_m = \frac{1}{2}Kx_m^2[\cos^2(\omega t + \varphi) + \sin^2(\omega t + \varphi)] = \frac{1}{2}Kx_m^2$$

**4.1.** À $t = 0$, $x_0 = 0 \Rightarrow E_p = 0$ et $V_0 \neq 0$ : la courbe $C_1$ (nulle à $t = 0$) correspond à $E_p$ et la courbe $C_2$ à $E_c$.

**4.2.** $E_{Pmax} = \dfrac{1}{2}Kx_m^2 \Rightarrow K = \dfrac{2E_{Pmax}}{x_m^2} = \dfrac{2 \times 8 \times 10^{-3}}{(4 \times 10^{-2})^2} = 10\ \text{N/m}$

$E_{Cmax} = \dfrac{1}{2}mV_m^2 \Rightarrow m = \dfrac{2E_{Cmax}}{V_m^2} = \dfrac{2 \times 8 \times 10^{-3}}{0{,}4^2} = 0{,}1\ \text{kg}$
""", OSC, "fichier", note="Le sens de V0, dessiné sur la figure, est repris du fichier (V0 < 0).")

_add("bac-c-2021-sn-pc-ex4", r"""
**Exercice 4 (4,5pts)**

**1.** On considère une bobine (B) dont les caractéristiques sont : rayon de la spire r=20 cm; longueur de la bobine $l$=53cm; nombre de spires N=200 spires.

Etablir la formule donnant l'inductance L de cette bobine en fonction de $\mu_0$, r, $l$, et N puis calculer sa valeur. On prendra $\pi^2$=10 et $\mu_0= 4\pi.10^{-7}$ S.I.

**2.** On veut déterminer expérimentalement les valeurs de l'inductance L et de la résistance r de la bobine (B). Pour cela on réalise un circuit électrique comportant, montés en série la bobine (B), un conducteur ohmique de résistance $R = 110\Omega$, un générateur idéal de tension continue E = 6 V et un interrupteur K. (voir figure 1)

A l'instant t = 0, on ferme l'interrupteur K et à l'aide d'un dispositif approprié, on enregistre l'évolution au cours du temps de l'intensité i(t) du courant électrique traversant le circuit.

La courbe obtenue est représentée sur la figure 2.

**2.1.** Donner les expressions des tensions $u_R(t)$ et $u_B(t)$, respectivement aux bornes du conducteur ohmique et aux bornes de la bobine, en fonction de R, r, L et $i(t)$.

**2.2.** En appliquant la loi des mailles, montrer que l'équation différentielle régissant l'évolution de l'intensité $i(t)$, s'écrit sous la forme : $\dfrac{di(t)}{dt}+\dfrac{\alpha}{L}i(t)=\dfrac{E}{L}$ ; où $\alpha$ est une constante positive que l'on exprimera en fonction de R et r.

**2.3.** Sachant que l'équation différentielle précédente admet une solution de la forme : $i(t)=I_0(1-e^{-\frac{t}{\tau}})$, montrer que : $I_0=\dfrac{E}{R+r}$ et $\tau=\dfrac{L}{R+r}$.

**3.** Exploitation de la courbe

*D'après la figure 2 :* $i$ en $10^{-2}\ \text{A}$, $t$ en ms ; la courbe part de $0$, croît sans saut et tend vers $5$ ; la tangente à l'origine coupe l'asymptote à $t = 0{,}1\ \text{ms}$.

**3.1.** Préciser, en le justifiant, si l'établissement du courant électrique dans le circuit est instantané.

**3.2.** Déterminer graphiquement les valeurs de $I_0$ et de $\tau$. En déduire alors les valeurs de r et L.

""", r"""
**1.** $L = \dfrac{\Phi}{i} = \dfrac{NSB}{i} = \dfrac{NS\mu_0\frac{N}{l}i}{i} = \dfrac{N^2S\mu_0}{l}$ avec $S = \pi r^2$ :
$$L = \frac{200^2 \times \pi \times 0{,}2^2 \times 4\pi \times 10^{-7}}{0{,}53} \approx 1{,}2 \times 10^{-2}\ \text{H}$$

**2.1.** $u_R(t) = Ri(t)$ et $u_B(t) = ri(t) + L\dfrac{di(t)}{dt}$.

**2.2.** Loi des mailles : $u_R(t) + u_B(t) = E \Rightarrow (R + r)i(t) + L\dfrac{di(t)}{dt} = E$, d'où
$$\frac{di(t)}{dt} + \frac{R + r}{L}i(t) = \frac{E}{L} \quad \text{avec} \quad \alpha = R + r$$

**2.3.** Avec $i(t) = I_0(1 - e^{-t/\tau})$ : $\dfrac{di}{dt} = \dfrac{I_0}{\tau}e^{-t/\tau}$. En remplaçant :
$$\frac{I_0}{\tau}e^{-t/\tau} + \frac{R + r}{L}I_0(1 - e^{-t/\tau}) = \frac{E}{L} \Leftrightarrow I_0e^{-t/\tau}\left(\frac{1}{\tau} - \frac{R + r}{L}\right) + I_0\frac{R + r}{L} = \frac{E}{L}$$
Cette égalité est vraie quel que soit t, donc $\dfrac{1}{\tau} - \dfrac{R + r}{L} = 0 \Rightarrow \tau = \dfrac{L}{R + r}$, et $I_0\dfrac{R + r}{L} = \dfrac{E}{L} \Rightarrow I_0 = \dfrac{E}{R + r}$.

**3.1.** Non : l'établissement du courant n'est pas instantané, la bobine tend à s'opposer à l'établissement du courant (la courbe croît progressivement).

**3.2.** Graphiquement, $I_0 = 5 \times 10^{-2}\ \text{A}$ et $\tau = 10^{-4}\ \text{s}$.

Déduction de r et L : $I_0 = \dfrac{E}{R + r} \Rightarrow r = \dfrac{E}{I_0} - R = \dfrac{6}{5 \times 10^{-2}} - 110 = 10\ \Omega$ ; $\tau = \dfrac{L}{R + r} \Rightarrow L = \tau(R + r) = 10^{-4} \times 120 = 0{,}012\ \text{H}$.
""", IND, "fichier", chapitres=[RLC])

_add("bac-c-2021-sn-pc-ex5", r"""
**Exercice 5 (4,5pts)**

On monte en série, un résistor de résistance $R_1=10\Omega$, une bobine d'inductance L= 0,6 H et de résistance R et un condensateur de capacité C.

On applique entre les bornes A et M du dipôle ainsi obtenu une tension alternative sinusoïdale $u(t) = U_m \sin(2\pi Nt)$ de fréquence N réglable.

On relie la voie I, la voie II et la masse d'un oscilloscope bicourbe respectivement aux points A, B et M du circuit (fig1).

Pour une fréquence $N=N_1$ de la tension d'alimentation, on obtient sur l'écran de l'oscilloscope les deux courbes I et II de la fig2.

Echelle :

1cm sur l'axe des abscisses représente $10^{-3}$s.

1cm sur l'axe des ordonnées représente 2V pour la courbe I.

1cm sur l'axe des ordonnées représente 1V pour la courbe II.

**1.** Déduire à partir des courbes de la figure 2.

*D'après la figure 2 :* une période occupe $6\ \text{cm}$ ; la courbe I a une amplitude de $2\ \text{cm}$, la courbe II une amplitude de $1\ \text{cm}$ ; la courbe II (voie II) est en avance de $1\ \text{cm}$ sur la courbe I.

**1.1.** La fréquence $N_1$ de la tension d'alimentation.

**1.2.** Les valeurs maximales $U_m$ et $U_{BMm}$ respectivement des tensions de l'alimentation et aux bornes du résistor.

**1.3.** Le déphasage $\varphi$ de la tension instantanée $u_{BM}(t)$ par rapport à la tension d'alimentation.

**2.** Déterminer l'intensité instantanée i(t) du courant qui circule dans le circuit, en précisant sa valeur maximale, sa fréquence et sa phase.

**3.** Déterminer les valeurs de la résistance R et de la capacité C.

**4.** On ajuste la fréquence N à une nouvelle valeur $N_2$ et on relève la tension maximale :

entre A et B :$U_{ABm}=2V$, entre B et M :$U_{BMm}=2V$ et entre A et M :$U_{AMm}=4V$.

**4.1.** Montrer que dans ses conditions le circuit est en résonance d'intensité. Calculer alors l'intensité efficace $I_0$ du courant.

**4.2.** Déterminer la fréquence $N_2$ de la tension excitatrice.

**4.3.** Calculer le coefficient de surtension du circuit.

""", r"""
**1.1.** D'après le graphe, $T = 6 \times 10^{-3}\ \text{s}$, d'où $N_1 = \dfrac{1}{T} = \dfrac{10^3}{6} \approx 166{,}7\ \text{Hz}$.

**1.2.** $U_m = 2 \times 2\ \text{V} = 4\ \text{V}$ et $U_{BMm} = 1 \times 1\ \text{V} = 1\ \text{V}$.

**1.3.** Le décalage horaire entre les deux courbes est $\Delta t = 10^{-3}\ \text{s}$ : $\varphi = \omega\Delta t = \dfrac{2\pi\Delta t}{T} = \dfrac{\pi}{3}$ ; $u_{BM}$ (donc l'intensité) est en avance sur la tension d'alimentation.

**2.** $i(t) = I_m\sin(2\pi N_1t + \varphi)$ avec $I_m = \dfrac{U_{BMm}}{R_1} = 10^{-1}\ \text{A}$ :
$$i(t) = 10^{-1}\sin\left(\frac{10^3\pi}{3}t + \frac{\pi}{3}\right)$$
L'intensité a pour valeur maximale $0{,}1\ \text{A}$, pour fréquence $N_1 \approx 166{,}7\ \text{Hz}$ et pour phase $\dfrac{\pi}{3}$.

**3.** Calcul de R : $\cos\varphi = \dfrac{R + R_1}{Z}$ avec $Z = \dfrac{U_m}{I_m} = 40\ \Omega$, d'où $R = \dfrac{U_m\cos\varphi}{I_m} - R_1 = 40 \times 0{,}5 - 10 = 10\ \Omega$.

Calcul de C : $Z = \sqrt{(R + R_1)^2 + \left(L\omega - \dfrac{1}{C\omega}\right)^2}$. L'intensité étant en avance sur la tension, le circuit est capacitif ($\dfrac{1}{C\omega} > L\omega$) :
$$\frac{1}{C\omega} = L\omega + \sqrt{Z^2 - (R + R_1)^2} \Rightarrow C = \frac{1}{\omega\left(L\omega + \sqrt{Z^2 - (R + R_1)^2}\right)}$$
A.N. : $\omega = \dfrac{10^3\pi}{3} \approx 1047\ \text{rad/s}$, $L\omega \approx 628{,}3\ \Omega$, $\sqrt{40^2 - 20^2} \approx 34{,}6\ \Omega$, d'où $C \approx 1{,}44 \times 10^{-6}\ \text{F}$.

**4.1.** $\vec{U}_{AMm} = \vec{U}_{ABm} + \vec{U}_{BMm}$, donc $U_{AMm}^2 = U_{ABm}^2 + U_{BMm}^2 + 2U_{ABm}U_{BMm}\cos\varphi$, d'où
$$\cos\varphi = \frac{U_{AMm}^2 - U_{ABm}^2 - U_{BMm}^2}{2U_{ABm}U_{BMm}} = \frac{16 - 4 - 4}{8} = 1 \Rightarrow \varphi = 0$$
Les tensions sont en phase : c'est la résonance d'intensité. Calcul de $I_0$ : $I_0 = \dfrac{U_{AMm}}{\sqrt{2}(R + R_1)} = \dfrac{4}{\sqrt{2} \times 20} \approx 0{,}14\ \text{A}$.

**4.2.** $N_2 = \dfrac{1}{2\pi\sqrt{LC}} = \dfrac{1}{2\pi\sqrt{0{,}6 \times 1{,}44 \times 10^{-6}}} \approx 171\ \text{Hz}$

**4.3.** Le coefficient de surtension : $Q = \dfrac{L\omega_0}{R + R_1} = \dfrac{1}{R + R_1}\sqrt{\dfrac{L}{C}} \approx 32$.
""", RLC, "fichier", note="Écart corrigé en 3 : avec 1/(Cω) = Lω + √(Z² − (R + R1)²), formule du fichier, on trouve C ≈ 1,44.10^-6 F (le fichier donne 1,6.10^-6 F), d'où N2 ≈ 171 Hz et Q ≈ 32 (le fichier : 162,5 Hz et 30,6).")


# ═══════════════════════════════ C 2021 — session complémentaire ═══════════════
# Fichier PC_C_2021_sc_corrige.pdf : corrigé manuscrit d'un enseignant (mention
# « Bac C sujets »), sans restriction d'usage → corrigés transcrits.

_add("bac-c-2021-sc-pc-ex1", r"""
**Exercice 1 (3,5pts)**

Données :

| Le composé organique | La masse molaire | La masse volumique |
|---|---|---|
| L'acide A | 88g/mol | 0,956 g/mL |
| L'alcool B | 88g/mol | 0,810 g/mL |
| L'anhydride AN | 158g/mol | 0,966 g/mL |

On mélange dans une fiole un volume $V_A=11mL$ d'un acide à chaine linéaire A de formule $C_3H_7COOH$ et 0,12mol d'un alcool B de formule semi-développée $CH_3-CH(CH_3)-CH_2-CH_2OH$

On ajoute au mélange quelques gouttes d'acide sulfurique concentré.

Après chauffage du mélange, il se forme un composé organique E de masse molaire M(E)=158g/mol.

La courbe donne le graphe x=f(t) de l'avancement x de la réaction en fonction du temps.

*D'après la courbe :* $x$ en mmol, $t$ en min ; la courbe part de l'origine et atteint un palier $x_f = 80\ \text{mmol}$ vers $t = 40\ \text{min}$ ; $x = 40\ \text{mmol}$ à $t \approx 7{,}5\ \text{min}$ ; la tangente à l'origine passe par le point ($10\ \text{min}$ ; $80\ \text{mmol}$) (lecture approchée).

**1.1.** Définir le temps de la demi-réaction et déterminer sa valeur.

**1.2.** Calculer la vitesse initiale de la réaction et en déduire sa vitesse volumique.

**2.**

**2.1.** Ecrire l'équation de la réaction entre A et B qui donne E et donner les noms des composés A, B et E.

**2.2.** Calculer la quantité initiale de l'acide A.

**2.3.** Calculer la constante d'équilibre K.

**3.** On mélange un volume $V_B=13mL$ de l'alcool B et un volume $V_{AN}=14mL$ d'anhydride butanoïque et on obtient une masse m(E) du composé E.

Ecrire l'équation de la réaction et calculer m(E).

""", r"""
**1.1.** Le temps de demi-réaction $t_{1/2}$ est la durée nécessaire pour que l'avancement atteigne la moitié de sa valeur finale : $x(t_{1/2}) = \dfrac{x_f}{2}$. Ici $x_f = 80\ \text{mmol}$, donc $x(t_{1/2}) = 40\ \text{mmol}$, qui correspond à $t_{1/2} = 7{,}5\ \text{min}$.

**1.2.** La vitesse initiale est le coefficient directeur de la tangente à l'origine, qui passe par $(0\ ;\ 0)$ et $(10\ \text{min}\ ;\ 80\ \text{mmol})$ :
$$V_0 = \frac{80 - 0}{10 - 0} = 8\ \text{mmol/min} = 8 \times 10^{-3}\ \text{mol/min}$$
La vitesse volumique : $V_v = \dfrac{V_0}{V_S}$ avec $V_S = V_A + V_B$. Le volume de l'alcool : $V_B = \dfrac{nM}{\rho} = \dfrac{0{,}12 \times 88}{0{,}810} \approx 13\ \text{mL}$, d'où $V_S = 11 + 13 = 24\ \text{mL}$ et
$$V_v = \frac{8 \times 10^{-3}}{24 \times 10^{-3}} \approx 0{,}33\ \text{mol.L}^{-1}.\text{min}^{-1}$$

**2.1.** $CH_3-CH_2-CH_2-COOH + CH_3-CH(CH_3)-CH_2-CH_2OH \rightleftharpoons CH_3-CH_2-CH_2-COO-CH_2-CH_2-CH(CH_3)-CH_3 + H_2O$
- A : acide butanoïque ;
- B : 3-méthylbutan-1-ol ;
- E : butanoate de 3-méthylbutyle.

**2.2.** $n(A) = \dfrac{m}{M}$ et $\rho = \dfrac{m}{V} \Rightarrow m = \rho V$, donc $n(A) = \dfrac{\rho V}{M} = \dfrac{0{,}956 \times 11}{88} \approx 0{,}12\ \text{mol}$.

**2.3.** À l'équilibre, $x_f = 80 \times 10^{-3}\ \text{mol}$ et $n(A) = n(B) = 0{,}12\ \text{mol}$ :
$$K = \frac{x_f^2}{(n(A) - x_f)(n(B) - x_f)} = \frac{(80 \times 10^{-3})^2}{(0{,}12 - 80 \times 10^{-3})^2} = 4$$

**3.** $B + AN \rightarrow E + \text{acide}$ :
$$CH_3-CH(CH_3)-CH_2-CH_2OH + (CH_3-CH_2-CH_2-CO)_2O \rightarrow CH_3-CH_2-CH_2-COO-CH_2-CH_2-CH(CH_3)-CH_3 + CH_3-CH_2-CH_2-COOH$$
$m(AN) = \rho_{AN}V_{AN} = 0{,}966 \times 14 = 13{,}524\ \text{g}$, d'où $n(AN) = \dfrac{13{,}524}{158} \approx 0{,}0856\ \text{mol}$ ; $n(B) = \dfrac{\rho_BV_B}{M} = \dfrac{13 \times 0{,}810}{88} \approx 0{,}12\ \text{mol}$.

$n(B) > n(AN)$ : l'anhydride est le réactif limitant, et la réaction est totale, donc $n_E = n(AN) \approx 0{,}0856\ \text{mol}$ et
$$m_E = n_E \times M(E) = 0{,}0856 \times 158 \approx 13{,}5\ \text{g}$$
""", ORG, "fichier", chapitres=[CIN], note="Le fichier arrondit n(AN) à 0,085 mol et trouve 13,43 g ; avec 0,0856 mol, mE ≈ 13,5 g. Le volume du mélange en 1.2 (VA + VB = 24 mL) est explicité.")

_add("bac-c-2021-sc-pc-ex2", r"""
**Exercice 2 (3,5pts)**

On considère deux solutions acides de même concentration $C=10^{-2}mol/L$.

$S_1$ est une solution d'acide chlorhydrique de pH=2 et $S_2$ est une solution d'acide méthanoïque de pH=2,9.

**1.** En déterminant les concentrations en ions $H_3O^+$ de $S_1$ et de $S_2$, montrer que l'une des solutions est une solution d'acide fort et l'autre une solution d'acide faible.

Écrire les équations-bilans des réactions de ces acides avec l'eau.

2.On considère la solution d'acide faible.

**2.1.** Vérifier que la constante pKa du couple correspondant à cet acide faible est égale à 3,74.

**2.2.** Calculer son coefficient de dissociation $\alpha$.

**3.** Soit $V_1$ le volume d'eau à ajouter à un volume $V=10^{-2}L$ de $S_1$ pour obtenir une solution $S'_1$ de volume $V'_1$ et de pH=3,4. Déterminer $V_1$.

""", r"""
**1.** $[H_3O^+]_1 = 10^{-pH_1} = 10^{-2}\ \text{mol/L} = C$ : $S_1$ est une solution d'acide fort.

$[H_3O^+]_2 = 10^{-pH_2} = 10^{-2{,}9} \approx 1{,}26 \times 10^{-3}\ \text{mol/L} \neq C$ : $S_2$ est une solution d'acide faible.

Les équations-bilans des réactions des acides avec l'eau :
- $S_1$, acide chlorhydrique : $HCl + H_2O \rightarrow Cl^- + H_3O^+$ ;
- $S_2$, acide méthanoïque : $H-COOH + H_2O \rightleftharpoons HCOO^- + H_3O^+$.

**2.1.** $pK_a = -\log K_a = -\log\left(\dfrac{[H_3O^+][HCOO^-]}{[HCOOH]}\right)$. Bilan des espèces : $H_3O^+$, $OH^-$, $H_2O$, $HCOO^-$, $HCOOH$.
- Électroneutralité : $[H_3O^+] = [OH^-] + [HCOO^-]$ avec $[OH^-] \ll [H_3O^+]$ (solution acide), donc $[H_3O^+] = [HCOO^-] = 1{,}26 \times 10^{-3}\ \text{mol/L}$.
- Conservation de la matière : $C = [HCOOH] + [HCOO^-] \Rightarrow [HCOOH] = C - [HCOO^-] = 8{,}74 \times 10^{-3}\ \text{mol/L}$.

D'où $pK_a = -\log\left(\dfrac{[H_3O^+]^2}{[HCOOH]}\right) = -\log\left(\dfrac{(1{,}26 \times 10^{-3})^2}{8{,}74 \times 10^{-3}}\right) \approx 3{,}74$.

**2.2.** Coefficient de dissociation : $\alpha = \dfrac{[H_3O^+]}{C} = \dfrac{1{,}26 \times 10^{-3}}{10^{-2}} = 0{,}126$, soit $\alpha = 12{,}6\ \%$.

**3.** $V'_1 = V_1 + V \Rightarrow V_1 = V'_1 - V$. Loi de la dilution (acide fort) : $[H_3O^+]V = [H_3O^+]'V'_1 \Rightarrow V'_1 = \dfrac{[H_3O^+]V}{[H_3O^+]'}$.

A.N. : $V'_1 = \dfrac{10^{-2} \times 10^{-2}}{10^{-3{,}4}} \approx 0{,}25\ \text{L}$, d'où $V_1 = 0{,}25 - 10^{-2} = 0{,}24\ \text{L} = 240\ \text{mL}$.
""", AB, "fichier")

_add("bac-c-2021-sc-pc-ex3", r"""
**Exercice 3 (4,5pts)**

Deux particules chargées $Li^+$ et $X^{2+}$ sont introduites en un point O, avec la même vitesse initiale $\vec{V}$, dans un espace où règne un champ magnétique uniforme $\vec{B}$ perpendiculaire au vecteur $\vec{V}$.

Données :

- La vitesse initiale : $V=3.10^5 m.s^{-1}$ ;

- La charge élémentaire: $e=1{,}6.10^{-19}$ C;

- La masse de $Li^+$: $m_{Li}=10^{-26}kg$; la masse de proton est $mp=1{,}67.10^{-27}$ kg

- La figure représente les trajectoires des deux particules dans le champ $\vec{B}$

- $q_X$ et $m_X$ sont respectivement la charge électrique et la masse de la particule $X^{2+}$.

On considère que $Li^+$ et $X^{2+}$ sont soumises seulement à la force de Lorentz.

*D'après la figure 1 :* axe vertical gradué en cm ; la trajectoire de $Li^+$ (demi-cercle en pointillés) recoupe l'axe à $3\ \text{cm}$ de O, celle de $X^{2+}$ à $6\ \text{cm}$ de O ; $\vec{V}$ est horizontal en O, vers la droite, et les deux ions sont déviés vers le bas.

**1.** Préciser le sens du vecteur $\vec{B}$.

**2.** Donner les caractéristiques de la force de Lorentz exercée sur la particule $Li^+$au point O.

**3.** Montrer que le mouvement de l'ion $Li^+$ est uniforme et que sa trajectoire est circulaire.

**4.** Calculer la valeur de B.

**5.** En exploitant les données de la figure 1, déterminer le rapport $\dfrac{r_{X^{2+}}}{r_{Li^+}}$ ; avec $r_{X^{2+}}$ le rayon de la trajectoire de la particule $X^{2+}$ et $r_{Li^+}$ le rayon de la trajectoire de la particule $Li^+$ :

**6.** Sachant que la particule $X^{2+}$ se trouve parmi les trois ions proposés dans le tableau ci-dessous, identifier $X^{2+}$ en justifiant la réponse.

| Ion | $^{24}_{12}Mg^{2+}$ | $^{26}_{12}Mg^{2+}$ | $^{40}_{20}Ca^{2+}$ |
|---|---|---|---|

""", r"""
**1.** On applique la R.F.D. : $\vec{F}_m = m\vec{a}$ ; $\vec{F}_m$ est dirigée vers le centre de la trajectoire, car $\vec{F}_m$ et $\vec{a}$ sont colinéaires. D'après la règle de la main droite, le trièdre $(q\vec{V}\ ;\ \vec{F}_m\ ;\ \vec{B})$ est direct : $\vec{B}$ est sortant.

**2.** Les caractéristiques de $\vec{F}_m$ en O :
- point d'application : le point O ;
- direction : perpendiculaire à $\vec{V}$ ;
- sens : vers le centre de la trajectoire (vers le bas sur la figure) ;
- intensité : $F_m = qVB$.

**3.** R.F.D. : $\vec{F}_m = m\vec{a}$.
- Projection sur la tangente : $ma_t = 0 \Rightarrow a_t = 0 \Rightarrow V = V_0 = 3 \times 10^5\ \text{m/s} = cste$ : le mouvement est uniforme.
- Projection sur la normale : $F_m = ma_n$ avec $a_n = \dfrac{V^2}{r}$, d'où $qVB = m\dfrac{V^2}{r} \Rightarrow r = \dfrac{mV}{qB} = cste$ : la trajectoire est circulaire.

**4.** Pour $Li^+$ : $m_{Li^+} = 10^{-26}\ \text{kg}$, $V = 3 \times 10^5\ \text{m/s}$, $q = e = 1{,}6 \times 10^{-19}\ \text{C}$ et, d'après la figure, $r_{Li^+} = 1{,}5 \times 10^{-2}\ \text{m}$ (demi-cercle de diamètre 3 cm).
$$r_{Li^+} = \frac{m_{Li^+}V}{q_{Li^+}B} \Rightarrow B = \frac{m_{Li^+}V}{r_{Li^+}q_{Li^+}} = \frac{10^{-26} \times 3 \times 10^5}{1{,}5 \times 10^{-2} \times 1{,}6 \times 10^{-19}} = 1{,}25\ \text{T}$$

**5.** D'après la figure, $r_{X^{2+}} = \dfrac{6}{2} \times 10^{-2} = 3 \times 10^{-2}\ \text{m}$ et $r_{Li^+} = 1{,}5 \times 10^{-2}\ \text{m}$, donc $\dfrac{r_{X^{2+}}}{r_{Li^+}} = \dfrac{3 \times 10^{-2}}{1{,}5 \times 10^{-2}} = 2$.

**6.** $r_{X^{2+}} = \dfrac{m_XV}{q_XB}$ et $r_{Li^+} = \dfrac{m_{Li}V}{q_{Li}B}$, d'où
$$\frac{r_{X^{2+}}}{r_{Li^+}} = \frac{m_X}{2e} \times \frac{e}{m_{Li}} = \frac{m_X}{2m_{Li}} = 2 \Rightarrow m_X = 4 \times 10^{-26}\ \text{kg}$$
$\dfrac{m_X}{m_p} = \dfrac{4 \times 10^{-26}}{1{,}67 \times 10^{-27}} \approx 24 \Rightarrow m_X \approx 24m_p$ : $X^{2+}$ est l'ion $^{24}_{12}Mg^{2+}$.
""", MCU, "fichier", chapitres=[LAP])

_add("bac-c-2021-sc-pc-ex4", r"""
**Exercice 4 (4pts)**

Le montage de la figure 1 comporte un générateur de tension de f.é.m. E, un condensateur de capacité C initialement déchargé, un conducteur ohmique de résistance R et un interrupteur K.

On ferme K à un instant de date t=0, puis on l'ouvre à un instant de date $t=t_1$.

Un oscilloscope permet d'enregistrer l'évolution au cours du temps des tensions $u_{AM}$ et $u_{MB}$.

**1.** Reproduire le schéma de la figure1 et faire les connexions de l'oscilloscope afin de visualiser la tension $u_{AM}$ sur la voie X et la tension $u_{MB}$ sur la voie Y.

**2.1.** Montrer que la tension $u_{AM}(t)$ est régie par l'équation différentielle : $\dfrac{du_{AM}(t)}{dt}+\dfrac{1}{RC}u_{AM}(t)=\dfrac{E}{RC}$

**2.2.** En admettant que la solution de l'équation différentielle est de la forme : $u_{AM}(t)=U_P(1-e^{-\frac{t}{\tau}})$

Préciser les expressions de $U_P$ et de $\tau$.

**3.** Les courbes $(C_1)$ et $(C_2)$ de la figure2 représentent l'évolution au cours du temps des tensions $u_{AM}$ et $u_{MB}$.

*D'après la figure 2 :* tensions en V ; la courbe $(C_1)$ croît depuis $0$, la courbe $(C_2)$ décroît depuis $12\ \text{V}$ ; à l'instant $t_1$, $(C_1)$ vaut environ $11\ \text{V}$ et $(C_2)$ environ $1\ \text{V}$.

**3.1.** En justifiant la réponse, faire correspondre chacune des courbes $(C_1)$ et $(C_2)$ à la tension qu'elle représente.

**3.2.** En déduire la valeur de la f.é.m. E du générateur.

**3.3.** Justifier qu'à l'instant $t_1$, le phénomène de charge n'a pas encore atteint le régime permanent.

""", r"""
**1.** Connexions de l'oscilloscope : la masse de l'oscilloscope est reliée au point M ; la voie X est reliée au point A (elle visualise $u_{AM}$) et la voie Y au point B ; elle visualise alors $u_{BM} = -u_{MB}$, et on appuie sur la touche d'inversion de la voie Y pour obtenir $u_{MB}$.

**2.1.** Loi d'additivité des tensions : $u_{AM}(t) + u_{MB}(t) = E$, avec $u_{MB}(t) = Ri(t)$ et $i(t) = \dfrac{dq}{dt}$ ; or $q = Cu_{AM}(t)$, donc $i(t) = C\dfrac{du_{AM}(t)}{dt}$.

D'où $u_{AM}(t) + RC\dfrac{du_{AM}(t)}{dt} = E$, soit
$$\frac{du_{AM}(t)}{dt} + \frac{1}{RC}u_{AM}(t) = \frac{E}{RC}$$

**2.2.** $u_{AM}(t) = U_P(1 - e^{-t/\tau}) \Rightarrow \dfrac{du_{AM}(t)}{dt} = \dfrac{U_P}{\tau}e^{-t/\tau}$. On remplace dans l'équation différentielle :
$$\frac{U_P}{\tau}e^{-t/\tau} + \frac{U_P}{RC}(1 - e^{-t/\tau}) = \frac{E}{RC}$$
- Lorsque $t \to +\infty$ : $\dfrac{U_P}{RC} = \dfrac{E}{RC} \Rightarrow U_P = E$.
- À $t = 0$ : $\dfrac{U_P}{\tau} = \dfrac{E}{RC}$, avec $U_P = E$, d'où $\tau = RC$.

**3.1.** $u_{AM}(t) + u_{MB}(t) = E$. Le condensateur est initialement déchargé, donc $u_{AM}(0) = 0$ et $u_{AM}(t)$ est croissante ; comme $u_{AM}(t) + u_{MB}(t) = E = cste$, $u_{MB}(t)$ est décroissante. Donc $(C_1)$ représente $u_{AM}$ et $(C_2)$ représente $u_{MB}$.

**3.2.** À $t = 0$ : $u_{AM}(0) + u_{MB}(0) = E$, avec $u_{AM}(0) = 0$ et $u_{MB}(0) = 12\ \text{V}$, d'où $E = 12\ \text{V}$.

**3.3.** À $t = t_1$, $u_{AM} = 11\ \text{V} < E = 12\ \text{V}$ : le phénomène de charge n'a pas encore atteint le régime permanent, où l'on aurait $u_{AM} = E = 12\ \text{V}$.
""", RLC, "fichier", note="Le schéma des connexions, dessiné dans le fichier, est décrit en mots (avec l'inversion de la voie Y).")

_add("bac-c-2021-sc-pc-ex5", r"""
**Exercice 1 (4,5pts)**

Un dispositif interférentiel comporte deux sources lumineuses $S_1$ et $S_2$ ponctuelles émettant en concordance de phase une radiation monochromatique de longueur d'onde $\lambda$.

La distance entre $S_1$ et $S_2$ est a.

On place un écran E parallèle au plan formé par $S_1$ et $S_2$ à une distance D=1,5m de ce dernier.

**1.** Pour $a=a_1$(en mm) l'interfrange du système d'interférences obtenu est $i_1=0{,}36mm$.

L'interfrange devient $i_2=0{,}3mm$ pour $a_2=a_1+\varepsilon$ (avec $a_1$ toujours exprimé en mm et $\varepsilon=0{,}6mm$).

**1.1.** Rappeler la définition de l'interfrange.

**1.2.** Déduire des données la valeur de $a_1$ et celle de $\lambda$.

Dans la suite de l'exercice on prendra a=3mm.

**2.** Les faisceaux issus de $S_1$ et $S_2$ ont chacun pour angle d'ouverture $\alpha=0{,}006rad$ et les bords des faisceaux sont parallèles deux à deux.

**2.1.** Représenter les faisceaux émis et hachurer le champ d'interférences. Déterminer la largeur $l$ du champ d'interférences.

**2.2.** Déterminer le nombre de franges brillantes et celui de franges sombres sur l'écran.

**3.** Les sources $S_1$ et $S_2$ sont maintenant éclairées en lumière blanche.

Quelles sont les longueurs d'onde des radiations appartenant au spectre visible pour lesquelles une frange obscure se forme sur l'écran E à la distance x=2mm de la frange centrale brillante?

On rappelle que le domaine du spectre visible est $0{,}4\mu m \le \lambda \le 0{,}8\mu m$

""", r"""
**1.1.** L'interfrange est la distance qui sépare deux franges consécutives de même nature : $i = \dfrac{\lambda D}{a}$.

**1.2.** On a $i_1 = \dfrac{\lambda D}{a_1}$ et $i_2 = \dfrac{\lambda D}{a_2}$, d'où $\lambda = \dfrac{i_1a_1}{D}$ (1) et $\lambda = \dfrac{i_2a_2}{D}$ (2). (1) et (2) sont égales :
$$i_1a_1 = i_2a_2 \text{ avec } a_2 = a_1 + \varepsilon \Rightarrow (i_1 - i_2)a_1 = i_2\varepsilon \Rightarrow a_1 = \frac{i_2\varepsilon}{i_1 - i_2} = \frac{0{,}3 \times 0{,}6}{0{,}36 - 0{,}3} = 3\ \text{mm}$$
$\lambda = \dfrac{i_1a_1}{D} = \dfrac{0{,}36 \times 10^{-3} \times 3 \times 10^{-3}}{1{,}5} = 0{,}72 \times 10^{-6}\ \text{m} = 0{,}72\ \mu\text{m}$.

**2.1.** Les deux faisceaux se recouvrent à partir du point O', à la distance $OO'$ du plan des sources : $\tan\dfrac{\alpha}{2} = \dfrac{a/2}{OO'} \Rightarrow OO' = \dfrac{a}{2\tan\frac{\alpha}{2}}$. Comme $\dfrac{\alpha}{2} = 0{,}003\ \text{rad}$ est très petit, $\tan\dfrac{\alpha}{2} \approx \dfrac{\alpha}{2}$, donc $OO' = \dfrac{a}{\alpha}$. De même, $O'I = \dfrac{l}{\alpha}$. Avec $D = OO' + O'I$ :
$$D = \frac{a}{\alpha} + \frac{l}{\alpha} \Rightarrow l = \alpha D - a = 0{,}006 \times 1{,}5 - 3 \times 10^{-3} = 6 \times 10^{-3}\ \text{m} = 6\ \text{mm}$$

**2.2.** Avec $a = 3\ \text{mm}$ : $i = \dfrac{\lambda D}{a} = 0{,}36\ \text{mm}$.
- Franges brillantes : $x = pi$ avec $-\dfrac{l}{2} \leq pi \leq \dfrac{l}{2}$, soit $-3 \leq 0{,}36\,p \leq 3$, $-8{,}3 \leq p \leq 8{,}3$ : il y a 17 franges brillantes (frange centrale $p = 0$ comprise).
- Franges sombres : $x = \left(p + \dfrac{1}{2}\right)i$ avec $-3 \leq 0{,}36\left(p + \dfrac{1}{2}\right) \leq 3$, soit $-8{,}8 \leq p \leq 7{,}8$ : il y a 16 franges sombres.

**3.** Les franges obscures vérifient $x = \left(k + \dfrac{1}{2}\right)\dfrac{\lambda D}{a}$ ($k$ entier), d'où $\lambda = \dfrac{ax}{D\left(k + \frac{1}{2}\right)}$ avec $\dfrac{ax}{D} = \dfrac{3 \times 10^{-3} \times 2 \times 10^{-3}}{1{,}5} = 4 \times 10^{-6}\ \text{m}$.
$$0{,}4 \times 10^{-6} \leq \frac{4 \times 10^{-6}}{k + \frac{1}{2}} \leq 0{,}8 \times 10^{-6} \Rightarrow 5 \leq k + \frac{1}{2} \leq 10 \Rightarrow 4{,}5 \leq k \leq 9{,}5$$
donc $k \in \{5, 6, 7, 8, 9\}$, soit $k + \dfrac{1}{2} \in \{5{,}5\ ;\ 6{,}5\ ;\ 7{,}5\ ;\ 8{,}5\ ;\ 9{,}5\}$ :
$\lambda = \dfrac{4}{5{,}5} \approx 0{,}73\ \mu\text{m}$ ; $\dfrac{4}{6{,}5} \approx 0{,}62\ \mu\text{m}$ ; $\dfrac{4}{7{,}5} \approx 0{,}53\ \mu\text{m}$ ; $\dfrac{4}{8{,}5} \approx 0{,}47\ \mu\text{m}$ ; $\dfrac{4}{9{,}5} \approx 0{,}42\ \mu\text{m}$.
""", OPT, "fichier", note="Écart corrigé en 3 : k étant entier, k + 1/2 prend les valeurs 5,5 à 9,5 ; le fichier prend k + 1/2 entier (5 à 10) et trouve 0,8 ; 0,66 ; 0,57 ; 0,5 ; 0,44 et 0,4 µm. Les cinq longueurs d'onde correctes sont 0,73 ; 0,62 ; 0,53 ; 0,47 et 0,42 µm.")


CHECKS = {
    "bac-d-2021-sn-pc-ex1": [
        "close((8 - Rational(125, 100))*10**-3/150, Rational(45, 10)*10**-5)",
        "close(2*Rational(45, 10)*10**-5, 9*10**-5)",
        "close(10**-2 - 6*10**-3, 4*10**-3) and close(4*10**-2 - 8*10**-3, Rational(32, 10)*10**-2)",
    ],
    "bac-d-2021-sn-pc-ex4": [
        "close(5*20*10**-2*Rational(1, 2), Rational(1, 2))",
        "close(Rational(4, 100)*10/(Rational(2, 10)*Rational(1, 2)), 4)",
        "close((Rational(4, 100)*10 + 10*Rational(1, 100))/(Rational(2, 10)*Rational(1, 2)), 5)",
        "close(Rational(1, 2)*Rational(2, 10), Rational(1, 10)) and close(Rational(1, 10)/2, Rational(5, 100))",
        "close(Rational(1, 2)**2*Rational(2, 10)**2/2, 5*10**-3)",
    ],
    "bac-d-2021-sc-pc-ex1": [
        "abs(N(Rational(1372, 10000)**2/(Rational(1628, 10000)*Rational(4628, 10000))) - Rational(1, 4)) < 0.001",
        "close(Rational(2, 10)**2/Rational(4, 10)**2, Rational(1, 4)) and close(Rational(2*3, 2*4), Rational(3, 4))",
        "abs(N(-Rational(9, 10) + sqrt(Rational(81, 100) + 4*3*Rational(18, 100)))/6 - Rational(1372, 10000)) < 0.0005",
    ],
    "bac-d-2021-sc-pc-ex2": [
        "abs(N(Rational(29, 10) - log(10**Rational(-29, 10)/(10**-2 - 10**Rational(-29, 10)), 10)) - Rational(374, 100)) < 0.005",
        "abs(N(10**Rational(-9, 10)) - Rational(126, 1000)) < 0.0005",
        "close((Rational(374, 100) + 3)/2, Rational(337, 100))",
        "abs(N(10**-4/10**Rational(-34, 10) - Rational(1, 100)) - Rational(24, 100)) < 0.005",
    ],
    "bac-d-2021-sc-pc-ex4": [
        "close(Rational(3, 10)*Rational(6, 10)/(Rational(36, 100) - Rational(3, 10)), 3)",
        "close(Rational(36, 100)*10**-3*3*10**-3/Rational(3, 2), Rational(72, 100)*10**-6)",
        "close(Rational(6, 1000)*Rational(3, 2) - 3*10**-3, 6*10**-3)",
        "close(Rational(72, 100)*10**-6*Rational(3, 2)/(3*10**-3), Rational(36, 100)*10**-3)",
        "close(9*Rational(48, 100)*10**-6*Rational(3, 2)/(3*10**-3), Rational(216, 100)*10**-3)",
        "abs(N(Rational(8, 11)) - Rational(727, 1000)) < 0.0005 and abs(N(Rational(8, 19)) - Rational(421, 1000)) < 0.0005",
    ],
    "bac-c-2021-sn-pc-ex1": [
        "abs(N(8*10**-3/175) - Rational(46, 10)*10**-6*10) < 10**-6 and abs(N(2*8*10**-3/175) - Rational(92, 10)*10**-5) < 10**-6",
        "close(10**-2 - 6*10**-3, 4*10**-3) and close(4*10**-2 - 2*4*10**-3, Rational(32, 10)*10**-2)",
    ],
    "bac-c-2021-sn-pc-ex3": [
        "close(Rational(1, 10)*10/Rational(1, 10), 10) and close(sqrt(10/Rational(1, 10)), 10) and close(Rational(4, 10)/10, 4*10**-2)",
        "close(2*8*10**-3/(4*10**-2)**2, 10) and close(2*8*10**-3/Rational(4, 10)**2, Rational(1, 10))",
    ],
    "bac-c-2021-sn-pc-ex4": [
        "abs(N(200**2*pi*Rational(2, 10)**2*4*pi*10**-7/Rational(53, 100)) - Rational(12, 1000)) < 0.0003",
        "close(6/(5*10**-2) - 110, 10) and close(10**-4*120, Rational(12, 1000))",
    ],
    "bac-c-2021-sn-pc-ex5": [
        "abs(N(Rational(1000, 6)) - Rational(1667, 10)) < 0.05 and close(2*pi*Rational(1, 6), pi/3) and close(40*Rational(1, 2) - 10, 10)",
        "abs(N(1/((1000*pi/3)*(Rational(6, 10)*1000*pi/3 + sqrt(1200)))) - Rational(144, 100)*10**-6) < 10**-8",
        "close(Rational(16 - 4 - 4, 8), 1) and abs(N(4/(sqrt(2)*20)) - Rational(14, 100)) < 0.002",
        "abs(N(1/(2*pi*sqrt(Rational(6, 10)*Rational(144, 100)*10**-6))) - 171) < 1 and abs(N(sqrt(Rational(6, 10)/(Rational(144, 100)*10**-6))/20) - 32) < 0.5",
    ],
    "bac-c-2021-sc-pc-ex1": [
        "close(Rational(80, 10), 8) and abs(N(Rational(12, 100)*88/Rational(81, 100)) - 13) < 0.1 and abs(N(8*10**-3/(24*10**-3)) - Rational(33, 100)) < 0.005",
        "abs(N(Rational(956, 1000)*11/88) - Rational(12, 100)) < 0.001 and close((80*10**-3)**2/(Rational(12, 100) - 80*10**-3)**2, 4)",
        "abs(N(Rational(966, 1000)*14/158) - Rational(856, 10000)) < 0.0001 and abs(N(Rational(966, 1000)*14/158*158) - Rational(135, 10)) < 0.05",
    ],
    "bac-c-2021-sc-pc-ex2": [
        "abs(N(10**(-Rational(29, 10))) - Rational(126, 100)*10**-3) < 10**-5 and abs(N(-log((Rational(126, 100)*10**-3)**2/(Rational(874, 100)*10**-3), 10)) - Rational(374, 100)) < 0.01",
        "abs(N(10**-4/10**(-Rational(34, 10))) - Rational(25, 100)) < 0.005 and abs(N(10**-4/10**(-Rational(34, 10)) - Rational(1, 100)) - Rational(24, 100)) < 0.005",
    ],
    "bac-c-2021-sc-pc-ex3": [
        "close(10**-26*3*10**5/(Rational(15, 10)*10**-2*Rational(16, 10)*10**-19), Rational(125, 100)) and close(2*2*10**-26, 4*10**-26) and abs(N(4*10**-26/(Rational(167, 100)*10**-27)) - 24) < 0.1",
    ],
    "bac-c-2021-sc-pc-ex5": [
        "close(Rational(3, 10)*Rational(6, 10)/(Rational(36, 100) - Rational(3, 10)), 3) and close(Rational(36, 100)*10**-3*3*10**-3/Rational(3, 2), Rational(72, 100)*10**-6)",
        "close(Rational(6, 1000)*Rational(3, 2) - 3*10**-3, 6*10**-3) and abs(N(3/Rational(36, 100)) - Rational(83, 10)) < 0.05",
        "close(3*10**-3*2*10**-3/Rational(3, 2), 4*10**-6) and abs(N(4/Rational(55, 10)) - Rational(73, 100)) < 0.005 and abs(N(4/Rational(95, 10)) - Rational(42, 100)) < 0.005",
    ],
}
