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

from pc_chapitres import AB, CIN, IND, LAP, OPT, ORG  # noqa: E402,F401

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
}
