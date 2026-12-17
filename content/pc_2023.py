"""Physique-chimie — sujets du Bac 2023 (séries C et D), exercice par exercice.

Sources : sujets et corrigés officiels servis par le site (PC_C_2023_sc_*,
PC_D_2023_sn_*, PC_D_2023_sc_*). La session normale C 2023 n'a pas de corrigé
officiel sur le site : elle n'est pas reprise ici.

Méthode (la même pour chaque sujet) :
- énoncé retranscrit depuis le PDF du sujet ; toute donnée lisible seulement sur
  une figure est écrite dans l'énoncé (« D'après la figure : … ») ;
- correction rédigée puis comparée, question par question, au corrigé officiel ;
- chaque application numérique refaite dans CHECKS (fin de fichier) ;
- tout écart avec le corrigé officiel, toute coquille ou hypothèse implicite du
  sujet est écrit dans ``note``, jamais corrigé en silence.

Numérotation : celle des cases de la base, vérifiée sujet par sujet sur le thème
de chaque case. Le QCM est l'exercice 1, sauf en D session complémentaire où la
base ne le compte pas : il y est rangé en -ex5 (case créée au déploiement).
Exercices déjà rédigés ailleurs (pc_cinematique) : bac-d-2023-sn-pc-ex4 et
bac-d-2023-sc-pc-ex3.

Chargement (après simulation) :
    python scripts/load_enonces.py pc_2023 --apply
    python scripts/load_corrections.py pc_2023 --apply
"""

from pc_chapitres import AB, CH, CIN, GRAV, IND, LAP, MCU, NUC, OND, OPT, ORG, OSC, PHOTO, RLC  # noqa: E402,F401

ENONCES: dict[str, dict] = {}
CORRECTIONS: dict[str, dict] = {}


def _add(eid: str, enonce: str, correction: str, chapitres=None, note: str = "", chapitre: str = CH) -> None:
    note = ("Comparé au corrigé officiel, calculs vérifiés. " + note).strip()
    ENONCES[eid] = {"chapitre": chapitre, "chapitres": list(chapitres or []), "enonce": enonce.strip() + "\n",
                    "note": note, "replace_ocr": True}
    CORRECTIONS[eid] = {"enonce": enonce.strip() + "\n", "correction": correction.strip() + "\n", "note": note}


# ═══════════════════════════ C 2023 — session complémentaire ══════════════════

_add("bac-c-2023-sc-pc-ex1", r"""
**QCM (2,5 points)**

Indiquer pour chaque numéro de question la ou les réponse(s) exacte(s).

**1.** Lors d'une réaction totale : (A) le réactif limitant est entièrement consommé ; (B) le réactif limitant est consommé à moitié ; (C) l'avancement au temps de demi-réaction est $x = \dfrac{x_m}{2}$.

**2.** Un catalyseur : (A) accélère la réaction ; (B) est un réactif ; (C) diminue le temps de demi-réaction.

**3.** Un satellite est en orbite autour de la Terre. Il effectue une révolution de rayon $r$ avec une période $T$. La troisième loi de Kepler s'écrit : (A) $\dfrac{T^3}{r^2} = \text{cte}$ ; (B) $\dfrac{r^3}{T^2} = \text{cte}$ ; (C) $\dfrac{T^2}{r^3} = \text{cte}$.

**4.** La longueur d'onde d'un photon émis par l'atome d'hydrogène pour que l'électron passe du niveau $n$ vers un niveau inférieur $p$ est : (A) $\lambda_{n,p} = \dfrac{1}{R_H\left(\dfrac{1}{p^2} - \dfrac{1}{n^2}\right)}$ ; (B) $\lambda = \dfrac{N}{c}$ ; (C) $\lambda_{n,p} = \dfrac{h}{R_H\left(\dfrac{1}{p^2} - \dfrac{1}{n^2}\right)}$.

**5.** Une particule de masse $m$ et de charge $q$ positive se déplace à une vitesse $\vec{V}$ dans un champ magnétique $\vec{B}$ perpendiculaire à la vitesse et décrit alors un cercle de rayon $r$. On double aussi bien la valeur de la vitesse de la charge que l'intensité du champ magnétique ; le rayon du cercle : (A) sera divisé par 2 ; (B) reste le même ; (C) sera quadruplé.
""", r"""
**1. Réponses A et C.** Dans une réaction totale, le réactif limitant disparaît entièrement et l'avancement final est l'avancement maximal : $x_f = x_m$. Le temps de demi-réaction est la date où $x = \dfrac{x_f}{2} = \dfrac{x_m}{2}$.

**2. Réponses A et C.** Un catalyseur accélère la réaction, donc diminue le temps de demi-réaction. Il est régénéré en fin de réaction : ce n'est pas un réactif.

**3. Réponses B et C.** La troisième loi de Kepler dit que $\dfrac{T^2}{r^3}$ est constant pour tous les satellites d'un même astre ; son inverse $\dfrac{r^3}{T^2}$ l'est donc aussi. $\dfrac{T^3}{r^2}$ n'est pas constant.

**4. Réponse A.** D'après la formule de Ritz, $\dfrac{1}{\lambda_{n,p}} = R_H\left(\dfrac{1}{p^2} - \dfrac{1}{n^2}\right)$ avec $n > p$. La réponse B est fausse ($\lambda = \dfrac{c}{N}$) et la réponse C ajoute à tort la constante de Planck.

**5. Réponse B.** Le rayon est $r = \dfrac{mV}{|q|B}$. Si $V$ et $B$ sont tous deux doublés, le rapport $\dfrac{V}{B}$ ne change pas : le rayon reste le même.
""", [ORG, GRAV, OPT, MCU], chapitre=CIN)

_add("bac-c-2023-sc-pc-ex2", r"""
**Exercice 1 (3 points)**

**1.** Un ester $E$ contient, en masse, $62\ \%$ de carbone. Montrer que la formule de $E$ est $C_6H_{12}O_2$. On donne : $C = 12\ \text{g/mol}$ ; $H = 1\ \text{g/mol}$ et $O = 16\ \text{g/mol}$. (0,25 pt)

**2.** L'hydrolyse de l'ester $E$ par action de l'eau produit deux corps $A$ et $B$ dont l'étude permet de préciser la structure de $E$.

**2.1.** Étude de $A$. Le corps $A$ peut être obtenu par hydratation d'un alcène $C$ à chaîne linéaire et à 4 atomes de carbone. Écrire à l'aide des formules brutes l'équation-bilan de la réaction d'hydratation. Sachant qu'un seul isomère est obtenu, donner les formules semi-développées de $A$ et de $C$. (0,75 pt)

**2.2.** Étude de $B$.

**2.2.1.** Le composé $B$ est obtenu à partir d'un alcool $D$ à la fin des réactions suivantes :
$$D \xrightarrow{\text{oxydation}} F \xrightarrow{\text{oxydation}} B$$
Préciser les fonctions de $F$ et de $B$. Préciser une expérience qui permet d'identifier la fonction de $F$. (0,75 pt)

**2.2.2.** Le composé $B$ réagit avec le chlorure de thionyle $SOCl_2$ selon la réaction suivante :
$$B + SOCl_2 \rightarrow G + SO_2 + HCl$$
D'autre part, en présence d'un déshydratant comme $P_4O_{10}$ : $B + B \rightarrow Q + H_2O$.
Préciser les fonctions respectives de $G$ et de $Q$. (0,5 pt)

**2.3.** Synthèse de $E$. L'ester $E$ peut s'obtenir de différentes manières :
$A + B \rightleftharpoons E + H_2O$ ① ou bien $A + G \rightarrow E + HCl$ ② ou bien $A + Q \rightarrow E + B$ ③.
Préciser les formules semi-développées des composés $G$, $Q$ et $E$. (0,75 pt)
""", r"""
**1.** Un ester saturé a pour formule $C_nH_{2n}O_2$, de masse molaire $M = 14n + 32$. Le pourcentage massique de carbone donne
$\dfrac{12n}{14n + 32} = \dfrac{62}{100} \Rightarrow 1200n = 62(14n + 32) \Rightarrow 332n = 1984 \Rightarrow n \approx 6$.
La formule brute de $E$ est $C_6H_{12}O_2$ (vérification : $\dfrac{72}{116} \approx 62\ \%$).

**2.1.** Hydratation de l'alcène : $C_4H_8 + H_2O \rightarrow C_4H_{10}O$.
L'alcène linéaire à 4 carbones qui ne donne qu'un seul alcool est symétrique : c'est le but-2-ène, $C$ : $CH_3-CH=CH-CH_3$ (le but-1-ène donnerait deux alcools).
$A$ est le butan-2-ol : $CH_3-CH(OH)-CH_2-CH_3$.

**2.2.1.** $A$ possède 4 carbones et $E$ en possède 6 : $B$ est un acide carboxylique à 2 carbones.
$D$ est un alcool primaire ; sa première oxydation donne un **aldéhyde** $F$, la seconde un **acide carboxylique** $B$ :
$CH_3-CH_2OH \rightarrow CH_3-CHO \rightarrow CH_3-COOH$ (éthanol, éthanal, acide éthanoïque).
On identifie la fonction aldéhyde de $F$ par la liqueur de Fehling (précipité rouge brique à chaud) ou par le réactif de Tollens (dépôt d'argent) ; la DNPH (précipité jaune) montre seulement que $F$ est un composé carbonylé.

**2.2.2.** $G$ est un **chlorure d'acyle** (chlorure d'éthanoyle) et $Q$ un **anhydride d'acide** (anhydride éthanoïque).

**2.3.** $G$ : $CH_3-COCl$ ; $Q$ : $CH_3-CO-O-CO-CH_3$ ;
$E$ : $CH_3-COO-CH(CH_3)-CH_2-CH_3$, éthanoate de 1-méthylpropyle.
""", [], chapitre=ORG)

_add("bac-c-2023-sc-pc-ex3", r"""
**Exercice 2 (3 points)**

*Toutes les solutions sont maintenues à $25\ ^\circ\text{C}$ où le produit ionique de l'eau est $K_e = 10^{-14}$. On donne : masses molaires $M(O) = 16\ \text{g/mol}$ ; $M(C) = 12\ \text{g/mol}$ ; $M(H) = 1\ \text{g/mol}$ ; $pK_a(C_2H_5COOH/C_2H_5COO^-) = 4{,}9$ ; zone de virage du bleu de bromothymol : $6 - 7{,}6$.*

On dissout $1{,}11\ \text{g}$ d'acide propanoïque ($C_2H_5COOH$) dans $150\ \text{mL}$ d'eau distillée. La solution $S_0$ ainsi obtenue a un $pH = 2{,}45$.

**1.** Montrer que l'acide propanoïque est un acide faible. (0,25 pt)

**2.** On prépare une solution $S$ en ajoutant à $100\ \text{mL}$ de $S_0$ un volume $V_e$ d'eau distillée. Le pH de la solution $S$ obtenue est égal à 3.

**2.1.** Déterminer les concentrations des espèces chimiques présentes dans la solution $S$. (0,75 pt)

**2.2.** En déduire la concentration $C$ de la solution $S$ et calculer $V_e$. (0,5 pt)

**3.** Un volume $V = 100\ \text{mL}$ de la solution $S$ est dosé par une solution de soude de concentration $C_b = 2 \times 10^{-1}\ \text{mol/L}$ en présence de quelques gouttes de bleu de bromothymol.

**3.1.** Quelle est la nature de la solution obtenue à l'équivalence (acide, basique ou neutre) ? Déterminer la concentration molaire $C'$ de cette solution. (0,5 pt)

**3.2.** Calculer la valeur du pH de la solution à l'équivalence en utilisant une relation entre le pH, le $pK_a$ et la concentration $C'$. (0,5 pt)

**3.3.** Le bleu de bromothymol est-il un indicateur approprié pour ce dosage ? Justifier. (0,5 pt)
""", r"""
**1.** $M(C_2H_5COOH) = 3 \times 12 + 6 \times 1 + 2 \times 16 = 74\ \text{g/mol}$, donc
$C_0 = \dfrac{m}{M V_0} = \dfrac{1{,}11}{74 \times 0{,}150} = 0{,}1\ \text{mol/L}$, soit $-\log C_0 = 1$.
Comme $pH = 2{,}45 > -\log C_0$, l'acide n'est pas totalement dissocié : c'est un acide faible.
$C_2H_5COOH + H_2O \rightleftharpoons C_2H_5COO^- + H_3O^+$

**2.1.** Espèces présentes : $H_3O^+$, $OH^-$, $C_2H_5COOH$, $C_2H_5COO^-$ (et l'eau).
$[H_3O^+] = 10^{-3}\ \text{mol/L}$ ; $[OH^-] = \dfrac{K_e}{[H_3O^+]} = 10^{-11}\ \text{mol/L}$.
Électroneutralité ($[OH^-]$ négligeable) : $[C_2H_5COO^-] \approx [H_3O^+] = 10^{-3}\ \text{mol/L}$.
D'après $K_a$ : $[C_2H_5COOH] = \dfrac{[H_3O^+][C_2H_5COO^-]}{K_a} = \dfrac{10^{-3} \times 10^{-3}}{10^{-4{,}9}} = 10^{-1{,}1} \approx 7{,}94 \times 10^{-2}\ \text{mol/L}$.

**2.2.** Conservation de la matière : $C = [C_2H_5COOH] + [C_2H_5COO^-] \approx 7{,}94 \times 10^{-2} + 10^{-3} \approx 8 \times 10^{-2}\ \text{mol/L}$.
Dilution : $C_0V_0 = C(V_0 + V_e)$, d'où $V_e = V_0\left(\dfrac{C_0}{C} - 1\right) = 100 \times \left(\dfrac{0{,}1}{0{,}08} - 1\right) = 25\ \text{mL}$
(avec la valeur non arrondie $C \approx 8{,}04 \times 10^{-2}\ \text{mol/L}$, on trouve $V_e \approx 24\ \text{mL}$).

**3.1.** À l'équivalence du dosage d'un acide faible par une base forte, la solution contient la base conjuguée $C_2H_5COO^-$ : elle est **basique**.
Volume équivalent : $V_{bE} = \dfrac{CV}{C_b} = \dfrac{8 \times 10^{-2} \times 100}{0{,}2} = 40\ \text{mL}$.
$C' = [C_2H_5COO^-] = \dfrac{CV}{V + V_{bE}} = \dfrac{8 \times 10^{-3}}{0{,}140} \approx 5{,}7 \times 10^{-2}\ \text{mol/L}$.

**3.2.** Pour une base faible de concentration $C'$ :
$pH_E = \dfrac{1}{2}(pK_a + pK_e + \log C') = \dfrac{1}{2}(4{,}9 + 14 + \log 5{,}7 \times 10^{-2}) \approx 8{,}83$.

**3.3.** Le $pH$ à l'équivalence ($\approx 8{,}8$) n'est pas dans la zone de virage du bleu de bromothymol ($6 - 7{,}6$) : cet indicateur n'est pas approprié. Il faut un indicateur dont la zone de virage contient $8{,}8$, comme la phénolphtaléine ($8{,}2 - 10$).
""", [], chapitre=AB,
     note="Les données du sujet ne sont pas tout à fait cohérentes : avec C0 = 0,1 mol/L et pH = 2,45, on trouverait pKa ≈ 3,9 et non 4,9 ; la correction suit le sujet (pKa = 4,9) pour S, comme le corrigé officiel. "
          "2.2 : Ve = 25 mL avec C arrondie à 8.10^-2 mol/L (corrigé), 24 mL sans arrondi. 3.3 : la phénolphtaléine est proposée en plus.")

_add("bac-c-2023-sc-pc-ex4", r"""
**Exercice 3 (4 points)**

*Dans cet exercice l'induction est négligée sauf dans la 4ᵉ question et on donne $g = 10\ \text{m/s}^2$.*

Deux rails conducteurs rectilignes et parallèles $AB$ et $A'B'$ sont disposés horizontalement et reliés (en $A$ et $A'$) aux bornes d'un générateur de courant d'intensité $I = 1\ \text{A}$ (fig. 1). Ces rails sont distants de $\ell = 10\ \text{cm}$. Une tige $MN$ de cuivre cylindrique de masse $m = 30\ \text{g}$ est libre de glisser sans frottement sur les deux rails et assure entre eux le contact électrique. La résistance du circuit ainsi constitué est négligeable.

**1.** Cette tige est placée dans l'entrefer d'un aimant en U qui crée un champ magnétique $\vec{B}$ uniforme et vertical, dans la région limitée par les rails $AB$ et $A'B'$, de valeur $B = 1\ \text{T}$. Représenter la force de Laplace $\vec{F}$ exercée sur $MN$. Calculer sa valeur. (0,5 pt)
*D'après la figure 1 :* $\vec{B}$ est vertical vers le bas ; d'après le corrigé officiel, la force de Laplace est horizontale, perpendiculaire à la tige et dirigée vers le côté du générateur ($AA'$).

**2.** Pour bloquer la tige on réalise le montage de la figure 2 en conservant les valeurs de $I$ et de $B$.
*D'après la figure 2 :* un fil horizontal, parallèle aux rails, attaché au milieu de la tige, passe sur une poulie placée du côté $BB'$ et porte un poids marqué de masse $M$.
Après avoir fait le bilan des forces exercées sur la tige $MN$, exprimer la valeur de la masse $M$ du poids marqué suspendu au fil pour bloquer la tige en fonction de $I$, $\ell$, $B$ et $g$. Calculer $M$. (1 pt)

**3.** On supprime le poids marqué et le fil, puis on incline à présent les rails d'un angle $\alpha = 25^\circ$ par rapport à l'horizontale comme l'indique la figure 3 (le générateur, en $AA'$, est en haut des rails ; $\vec{B}$ reste vertical). Déterminer la nature du mouvement de la tige sur les rails. (1 pt)

**4.** *Dans cette question le phénomène d'induction n'est plus négligé.* On conserve le circuit précédemment incliné et on remplace le générateur par un fil conducteur de résistance $r$. La tige est abandonnée sans vitesse pour se déplacer en restant perpendiculaire aux rails.
*D'après la figure 4 :* le circuit est orienté par une flèche $\oplus$.

**4.1.** Déterminer l'expression de la force électromotrice induite en fonction de $B$, $\ell$, $\alpha$ et la vitesse $V$ à un instant $t$ quelconque. (1 pt)

**4.2.** Déterminer l'expression de l'intensité du courant induit et préciser son sens. (0,5 pt)
""", r"""
**1.** La force de Laplace $\vec{F} = I\,\overrightarrow{MN} \wedge \vec{B}$ est horizontale, perpendiculaire à la tige (donc parallèle aux rails) et, avec le sens du courant de la figure, dirigée vers le générateur. Sa valeur :
$F = I\ell B = 1 \times 0{,}1 \times 1 = 0{,}1\ \text{N}$.

**2.** Forces sur la tige : son poids $\vec{P}$, la réaction $\vec{R}$ des rails, la tension $\vec{T}$ du fil et la force de Laplace $\vec{F}$.
À l'équilibre, $\vec{P} + \vec{R} + \vec{T} + \vec{F} = \vec{0}$ ; $\vec{P}$ et $\vec{R}$ sont verticales et se compensent, donc $T = F$. Le poids marqué est aussi en équilibre : $T = Mg$. D'où
$Mg = I\ell B \Rightarrow M = \dfrac{I\ell B}{g} = \dfrac{1 \times 0{,}1 \times 1}{10} = 0{,}01\ \text{kg} = 10\ \text{g}$.

**3.** Forces : $\vec{P}$, $\vec{R}$ (perpendiculaire aux rails, pas de frottement) et $\vec{F}$, toujours horizontale et dirigée vers le haut de la pente. Deuxième loi de Newton : $\vec{P} + \vec{R} + \vec{F} = m\vec{a}$.
Projection sur l'axe des rails orienté vers le bas de la pente :
$mg\sin\alpha - F\cos\alpha = ma \Rightarrow a = \dfrac{mg\sin\alpha - I\ell B\cos\alpha}{m}$.
$a = \dfrac{0{,}03 \times 10 \times \sin 25^\circ - 0{,}1 \times \cos 25^\circ}{0{,}03} = \dfrac{0{,}1268 - 0{,}0906}{0{,}03} \approx 1{,}2\ \text{m/s}^2$.
$a$ est constante et positive : la tige descend d'un **mouvement rectiligne uniformément accéléré**.

**4.1.** Le plan des rails fait l'angle $\alpha$ avec l'horizontale, donc sa normale fait l'angle $\alpha$ avec $\vec{B}$ vertical. Quand la tige a parcouru la distance $x$ vers le bas, la surface du circuit a varié de $\ell x$ et le flux de $\vec{B}$ à travers le circuit vaut $\Phi = BS\cos\alpha$ avec $S = S_0 + \ell x$. D'après la loi de Faraday, avec l'orientation de la figure 4 (comme le corrigé officiel) :
$$e = -\frac{d\Phi}{dt} = B\ell V\cos\alpha$$

**4.2.** La résistance du circuit est celle du fil, $r$ :
$$i = \frac{e}{r} = \frac{B\ell V\cos\alpha}{r}$$
$i > 0$ : le courant circule dans le sens positif choisi, c'est-à-dire dans la tige de $M$ vers $N$.
""", [IND, CH], chapitre=LAP,
     note="3 : le corrigé officiel trouve a = 11,67 m/s², valeur fausse ; avec ses propres expressions on obtient a = (mg sin α − F cos α)/m ≈ 1,2 m/s². "
          "4.2 : le corrigé officiel divise par R ; le sujet appelle r la résistance du fil. "
          "Les directions de la force de Laplace et du courant induit sont celles du corrigé officiel (figures peu lisibles).")

_add("bac-c-2023-sc-pc-ex5", r"""
**Exercice 4 (3,5 points)**

La formation d'un noyau d'hélium $^{A}_{Z}He$ à partir du deutérium $^{2}_{1}H$ et du tritium $^{3}_{1}H$, qui sont deux isotopes de l'hydrogène, est une réaction de fusion nucléaire spontanée qui se produit continuellement au cœur des étoiles. L'homme essaie sans cesse de reproduire cette réaction au laboratoire afin d'utiliser de façon contrôlée son énorme énergie libérée. On modélise cette réaction nucléaire par l'équation suivante :
$$^{2}_{1}H + {}^{3}_{1}H \rightarrow {}^{A}_{Z}He + {}^{1}_{0}n$$

**1.** Déterminer les nombres $A$ et $Z$ du noyau d'hélium. (0,5 pt)

**2.** Calculer, en MeV, l'énergie libérée $E_{lib}$ lors de cette réaction nucléaire. (1 pt)

**3.** On suppose que toute l'énergie libérée s'est transformée en rayonnement électromagnétique. Déterminer la longueur d'onde $\lambda$ associée à ce rayonnement. (1 pt)

**4.** Un échantillon de sol contient du tritium radioactif. À la date $t_0 = 0$, l'activité de cet échantillon est $A_0 = 2 \times 10^{6}\ \text{Bq}$. À l'instant de date $t_1 = 4\ \text{ans}$, cette activité devient $A_1 = 1{,}6 \times 10^{6}\ \text{Bq}$. Déterminer l'activité $A_2$ de cet échantillon à l'instant de date $t_2 = 12{,}4\ \text{ans}$. (1 pt)

*Données :*

| Particule | Deutérium | Tritium | Hélium | Neutron |
|---|---|---|---|---|
| Masse (u) | 2,01355 | 3,01550 | 4,00150 | 1,00866 |

*Célérité de la lumière dans le vide : $c = 3 \times 10^{8}\ \text{m/s}$ ; constante de Planck : $h = 6{,}62 \times 10^{-34}\ \text{J}\cdot\text{s}$ ; $1\ \text{u} = 931{,}5\ \text{MeV}/c^2$ ; $1\ \text{MeV} = 1{,}6 \times 10^{-13}\ \text{J}$.*
""", r"""
**1.** Conservation du nombre de masse : $2 + 3 = A + 1 \Rightarrow A = 4$.
Conservation du nombre de charge : $1 + 1 = Z + 0 \Rightarrow Z = 2$. Le noyau formé est $^{4}_{2}He$.

**2.** Défaut de masse : $\Delta m = m(^{2}_{1}H) + m(^{3}_{1}H) - m(^{4}_{2}He) - m(n)$
$\Delta m = 2{,}01355 + 3{,}01550 - 4{,}00150 - 1{,}00866 = 0{,}01889\ \text{u}$.
$E_{lib} = \Delta m\,c^2 = 0{,}01889 \times 931{,}5 \approx 17{,}6\ \text{MeV}$.

**3.** $E_{lib} = \dfrac{hc}{\lambda}$, d'où
$\lambda = \dfrac{hc}{E_{lib}} = \dfrac{6{,}62 \times 10^{-34} \times 3 \times 10^{8}}{17{,}6 \times 1{,}6 \times 10^{-13}} \approx 7{,}1 \times 10^{-14}\ \text{m}$ (rayonnement $\gamma$).

**4.** Loi de décroissance : $A_1 = A_0 e^{-\lambda' t_1}$, d'où la constante radioactive
$\lambda' = \dfrac{1}{t_1}\ln\dfrac{A_0}{A_1} = \dfrac{1}{4}\ln\dfrac{2}{1{,}6} \approx 5{,}58 \times 10^{-2}\ \text{an}^{-1}$
(soit une période $T = \dfrac{\ln 2}{\lambda'} \approx 12{,}4\ \text{ans}$).
$A_2 = A_0 e^{-\lambda' t_2} = 2 \times 10^{6} \times e^{-5{,}58 \times 10^{-2} \times 12{,}4} \approx 1 \times 10^{6}\ \text{Bq}$.
C'est attendu : $t_2$ est égal à la période $T$, et l'activité a été divisée par 2.
""", [OPT], chapitre=NUC,
     note="Le corrigé officiel écrit l'énergie libérée -17,6 MeV (variation d'énergie du système) ; on donne sa valeur positive, 17,6 MeV.")

_add("bac-c-2023-sc-pc-ex6", r"""
**Exercice 5 (4 points)**

On dispose : d'un condensateur de capacité $C$ ; d'un conducteur ohmique de résistance $R = 100\ \Omega$ ; d'une bobine d'inductance $L$ et de résistance $r$ ; d'un générateur basse fréquence délivrant une tension sinusoïdale de fréquence $N$ variable ; d'un oscilloscope à deux voies.

**1.** Proposer le schéma d'un montage comprenant, en série, le conducteur ohmique, la bobine, le condensateur et le générateur. Préciser le branchement de l'oscilloscope permettant de visualiser en voie $A$ la tension aux bornes du générateur et en voie $B$ une grandeur proportionnelle à l'intensité du courant. (0,5 pt)

**2.** On règle la fréquence du générateur BF pour que les deux courbes observées soient en phase. Les réglages de l'oscilloscope, pour l'ensemble de la manipulation, sont : sensibilité verticale voies $A$ et $B$ : $0{,}2\ \text{V/cm}$ ; balayage horizontal : $0{,}2\ \text{ms/cm}$. On observe alors les deux courbes de la figure 1.
*D'après la figure 1 :* les courbes I et II sont en phase ; la courbe I mesure $5{,}4\ \text{cm}$ et la courbe II $5\ \text{cm}$ crête à crête ; une période occupe $8\ \text{cm}$ ; au point $O$, au centre de l'écran, les deux courbes passent par zéro en décroissant.

**2.1.** Identifier les courbes en justifiant la réponse. Déterminer les équations $u_A = f(t)$ et $u_B = f(t)$. On prendra comme origine le point $O$. (1 pt)

**2.2.** Calculer la résistance $r$ de la bobine. (0,5 pt)

**2.3.** Calculer $L$ sachant que $C = 1{,}1\ \mu\text{F}$. (0,5 pt)

**3.** Dans une deuxième expérience on modifie la fréquence, qui devient $N'$. Le balayage horizontal de l'oscilloscope reste le même.
*D'après la figure 2 :* une période occupe 10 divisions de $1\ \text{cm}$ ; la courbe III a la plus grande amplitude ; la courbe IV passe par ses maximums et par zéro avant la courbe III, avec un décalage d'environ 1,25 division aux passages par zéro.

**3.1.** Sur l'oscillogramme de la figure 2, identifier $u_A$ et $u_B$. Préciser la tension qui est en avance par rapport à l'autre. (0,5 pt)

**3.2.** Déduire de l'oscillogramme le déphasage de $u_A$ par rapport à $u_B$, en valeur et en signe. (0,5 pt)

**3.3.** Vérifier ce dernier résultat par le calcul. (0,5 pt)
""", r"""
**1.** Le générateur, le conducteur ohmique $R$, la bobine $(L, r)$ et le condensateur $C$ sont en série. La masse de l'oscilloscope est reliée au point commun du générateur et du conducteur ohmique ; la voie $A$ est reliée à l'autre borne du générateur ($u_A$ = tension du générateur) et la voie $B$ à l'autre borne de $R$ ($u_B = u_R = Ri$, proportionnelle à $i$).

**2.1.** La tension du générateur est la tension totale, $U_m = Z I_m$, et $u_R$ n'en est qu'une partie, $U_{Rm} = R I_m$ avec $R < Z$ : la courbe I, de plus grande amplitude, est $u_A(t)$ ; la courbe II est $u_B(t) = u_R(t)$.
Amplitudes : $U_{Am} = 2{,}7 \times 0{,}2 = 0{,}54\ \text{V}$ ; $U_{Bm} = 2{,}5 \times 0{,}2 = 0{,}5\ \text{V}$.
Période : $T = 8 \times 0{,}2 = 1{,}6\ \text{ms}$, d'où $\omega = \dfrac{2\pi}{T} = 1250\pi\ \text{rad/s}$ (fréquence $625\ \text{Hz}$).
On écrit $u_A = U_{Am}\cos(\omega t + \varphi)$. À $t = 0$, $u_A = 0$ et $u_A$ décroît : $\cos\varphi = 0$ et $\sin\varphi > 0$, donc $\varphi = \dfrac{\pi}{2}$.
$$u_A(t) = 0{,}54\cos\left(1250\pi t + \frac{\pi}{2}\right)\ \text{(V)} \qquad u_B(t) = 0{,}5\cos\left(1250\pi t + \frac{\pi}{2}\right)\ \text{(V)}$$
(les deux tensions sont en phase).

**2.2.** Les courbes en phase indiquent la résonance d'intensité : $Z = R + r$.
$\dfrac{U_{Am}}{I_m} = R + r$ avec $I_m = \dfrac{U_{Bm}}{R}$, d'où $r = R\left(\dfrac{U_{Am}}{U_{Bm}} - 1\right) = 100 \times \left(\dfrac{0{,}54}{0{,}5} - 1\right) = 8\ \Omega$.

**2.3.** À la résonance, $L\omega = \dfrac{1}{C\omega}$, donc
$L = \dfrac{1}{C\omega^2} = \dfrac{1}{1{,}1 \times 10^{-6} \times (1250\pi)^2} \approx 5{,}9 \times 10^{-2}\ \text{H}$.

**3.1.** La tension du générateur a la plus grande amplitude : la courbe III est $u_A$ et la courbe IV est $u_B$ (image de $i$).
La courbe IV passe par ses maximums avant la courbe III : $u_B$, donc l'intensité $i$, est en avance sur $u_A$.

**3.2.** Période $T' = 10 \times 0{,}2 = 2\ \text{ms}$ et décalage $\Delta t \approx 1{,}25 \times 0{,}2 = 0{,}25\ \text{ms}$.
$|\Delta\varphi| = 2\pi\dfrac{\Delta t}{T'} = 2\pi \times \dfrac{1{,}25}{10} = \dfrac{\pi}{4}$.
$u_A$ est en retard sur $u_B$ : le déphasage de $u_A$ par rapport à $u_B$ est négatif, $\varphi \approx -\dfrac{\pi}{4}\ \text{rad}$ (effet capacitif).

**3.3.** $N' = \dfrac{1}{T'} = 500\ \text{Hz}$ et $\omega' = 1000\pi\ \text{rad/s}$.
$\tan\varphi = \dfrac{L\omega' - \dfrac{1}{C\omega'}}{R + r} = \dfrac{5{,}9 \times 10^{-2} \times 1000\pi - \dfrac{1}{1{,}1 \times 10^{-6} \times 1000\pi}}{108} \approx \dfrac{185 - 289}{108} \approx -0{,}96$,
d'où $\varphi \approx -0{,}77\ \text{rad} \approx -0{,}24\pi$, en accord avec la lecture $-\dfrac{\pi}{4}$.
""", [OSC], chapitre=RLC,
     note="2.3 : le corrigé officiel donne L = 5,82.10^-2 H en prenant π² ≈ 10 ; sans arrondi, L ≈ 5,9.10^-2 H. "
          "3.2-3.3 : le corrigé officiel lit un décalage de 1,5 division (−0,3π) et sa vérification numérique ne donne pas réellement −0,3π ; "
          "le calcul avec les valeurs de l'exercice donne φ ≈ −0,24π, ce qui correspond au décalage de 1,25 division lu aux passages par zéro.")



# ═══════════════════════════ D 2023 — session normale ═════════════════════════
# Le 3ᵉ exercice (particule dans un condensateur, désintégration de l'uranium 232)
# est déjà rédigé dans pc_cinematique (bac-d-2023-sn-pc-ex4).

_add("bac-d-2023-sn-pc-ex1", r"""
**QCM (4 points)**

Indiquer pour chaque numéro de question la ou les réponse(s) exacte(s).

**1.** L'expression de la constante d'acidité $K_a$ associée à l'équation $NH_4^+ + H_2O \rightleftharpoons NH_3 + H_3O^+$ est : (A) $K_a = \dfrac{[H_3O^+][NH_4^+]}{[NH_3][H_2O]}$ ; (B) $K_a = \dfrac{[H_3O^+][NH_4^+]}{[NH_3]}$ ; (C) $K_a = \dfrac{[H_3O^+][NH_3]}{[NH_4^+]}$.

**2.** Le réactif de Tollens donne un test positif avec : (A) les cétones ; (B) les aldéhydes ; (C) les alcools.

**3.** On dit qu'il y a effet photoélectrique si : (A) un électron est émis ; (B) un photon est émis ; (C) un photon et un électron sont absorbés.

**4.** L'expression de l'interfrange $i$ est : (A) $i = \dfrac{ax}{D}$ ; (B) $i = \dfrac{aD}{\lambda}$ ; (C) $i = \dfrac{\lambda D}{a}$.
""", r"""
**1. Réponse C.** $K_a = \dfrac{[NH_3][H_3O^+]}{[NH_4^+]}$ : la base conjuguée et $H_3O^+$ au numérateur, l'acide au dénominateur ; l'eau, solvant, n'apparaît pas.

**2. Réponse B.** Le réactif de Tollens (nitrate d'argent ammoniacal) donne un dépôt d'argent avec les aldéhydes, qui sont réducteurs ; les cétones et les alcools ne réagissent pas.

**3. Réponse A.** L'effet photoélectrique est l'émission d'électrons par un métal éclairé par une radiation de fréquence suffisante (le photon est absorbé, l'électron est émis).

**4. Réponse C.** Dans l'expérience des fentes de Young, l'interfrange vaut $i = \dfrac{\lambda D}{a}$ ($a$ : distance entre les fentes, $D$ : distance des fentes à l'écran).
""", [ORG, PHOTO, OPT], chapitre=AB)

_add("bac-d-2023-sn-pc-ex2", r"""
**Exercice 1 (3,5 points)**

**1.** Les ions peroxodisulfate $S_2O_8^{2-}$ oxydent lentement les ions iodure $I^-$. Établir l'équation-bilan de cette réaction. On donne les couples : $S_2O_8^{2-}/SO_4^{2-}$ et $I_2/I^-$. (0,25 pt)

**2.** À la date $t = 0$, et à une température constante, on réalise un mélange de volume total $V = 40\ \text{mL}$ en versant dans un erlenmeyer un volume $V_1$ d'une solution aqueuse de peroxodisulfate d'ammonium $(NH_4)_2S_2O_8$ de concentration molaire $C_1$, un volume $V_2 = V_1$ d'une solution aqueuse d'iodure de potassium $KI$ de concentration molaire $C_2 = 3C_1$ et quelques gouttes d'une solution d'empois d'amidon. (On rappelle que l'empois d'amidon colore en bleu une solution contenant du diiode $I_2$, même en faible quantité.)

**2.1.** Exprimer les concentrations molaires initiales $[S_2O_8^{2-}]_0$ des ions peroxodisulfate et $[I^-]_0$ des ions iodure en fonction de $C_1$ dans le mélange réactionnel. Préciser le réactif limitant. (0,75 pt)

**2.2.** Dresser le tableau d'avancement volumique de la réaction. (0,25 pt)

**3.** À différentes dates $t$, on prélève, du mélange réactionnel, un volume $V_0$ auquel on ajoute de l'eau glacée et on dose la quantité de diiode $I_2$ formée par une solution de thiosulfate de sodium $Na_2S_2O_3$ selon une réaction rapide et totale. Les résultats des dosages ont permis de tracer la courbe d'avancement volumique $y = f(t)$.
*D'après la figure :* $y$ en $\text{mmol/L}$, $t$ en $\text{min}$ ; la courbe croît et tend vers le palier $y_f = 20\ \text{mmol/L}$ ; la tangente à la courbe au point d'abscisse $t = 20\ \text{min}$ passe par les points $(0\ ;\ 5\ \text{mmol/L})$ et $(40\ \text{min}\ ;\ 20\ \text{mmol/L})$.

**3.1.** Préciser comment on peut reconnaître expérimentalement le point d'équivalence. (0,25 pt)

**3.2.** Déterminer, à partir de la courbe, la valeur de la concentration $[S_2O_8^{2-}]_0$ et déduire les valeurs de $C_1$ et $C_2$. (0,75 pt)

**3.3.** Définir la vitesse volumique d'une réaction chimique. Déterminer graphiquement sa valeur à la date $t = 20\ \text{min}$. Déduire à cette date la vitesse instantanée de la réaction et celle de disparition de $I^-$. (1,25 pt)
""", r"""
**1.** Demi-équations : $S_2O_8^{2-} + 2e^- \rightarrow 2SO_4^{2-}$ et $2I^- \rightarrow I_2 + 2e^-$.
Équation-bilan : $S_2O_8^{2-} + 2I^- \rightarrow 2SO_4^{2-} + I_2$.

**2.1.** Le mélange a un volume $V = V_1 + V_2 = 2V_1$ :
$[S_2O_8^{2-}]_0 = \dfrac{C_1V_1}{2V_1} = \dfrac{C_1}{2}$ et $[I^-]_0 = \dfrac{C_2V_1}{2V_1} = \dfrac{3C_1}{2}$.
Réactif limitant : on compare $\dfrac{[S_2O_8^{2-}]_0}{1} = \dfrac{C_1}{2}$ et $\dfrac{[I^-]_0}{2} = \dfrac{3C_1}{4}$. Comme $\dfrac{C_1}{2} < \dfrac{3C_1}{4}$, le réactif limitant est $S_2O_8^{2-}$.

**2.2.** Tableau d'avancement volumique ($y = \dfrac{x}{V}$) :

| État | Avancement | $S_2O_8^{2-}$ | $2I^-$ | $2SO_4^{2-}$ | $I_2$ |
|---|---|---|---|---|---|
| Initial | $0$ | $\dfrac{C_1}{2}$ | $\dfrac{3C_1}{2}$ | $0$ | $0$ |
| En cours | $y$ | $\dfrac{C_1}{2} - y$ | $\dfrac{3C_1}{2} - 2y$ | $2y$ | $y$ |
| Final | $y_f$ | $\dfrac{C_1}{2} - y_f$ | $\dfrac{3C_1}{2} - 2y_f$ | $2y_f$ | $y_f$ |

**3.1.** On repère l'équivalence par la disparition de la teinte bleue due à l'empois d'amidon : tout le diiode du prélèvement a été réduit.

**3.2.** D'après la courbe, $y_f = 20\ \text{mmol/L} = 2 \times 10^{-2}\ \text{mol/L}$.
$S_2O_8^{2-}$ est limitant : $[S_2O_8^{2-}]_0 - y_f = 0$, donc $[S_2O_8^{2-}]_0 = y_f = 2 \times 10^{-2}\ \text{mol/L}$.
$C_1 = 2[S_2O_8^{2-}]_0 = 4 \times 10^{-2}\ \text{mol/L}$ et $C_2 = 3C_1 = 1{,}2 \times 10^{-1}\ \text{mol/L}$.

**3.3.** La vitesse volumique est la dérivée de l'avancement volumique par rapport au temps : $v_v = \dfrac{dy}{dt}$. Elle est égale au coefficient directeur de la tangente à la courbe $y(t)$ à la date considérée.
À $t = 20\ \text{min}$ : $v_v = \dfrac{20 - 5}{40 - 0} \times 10^{-3} = 3{,}75 \times 10^{-4}\ \text{mol}\cdot\text{L}^{-1}\cdot\text{min}^{-1}$.
Vitesse de la réaction : $v = \dfrac{dx}{dt} = V\,v_v = 0{,}040 \times 3{,}75 \times 10^{-4} = 1{,}5 \times 10^{-5}\ \text{mol/min}$.
Vitesse de disparition des ions iodure : $n(I^-) = n_0(I^-) - 2x$, donc $v_{I^-} = -\dfrac{dn(I^-)}{dt} = 2v = 3 \times 10^{-5}\ \text{mol/min}$.
""", [], chapitre=CIN,
     note="Les deux points de la tangente sont ceux du corrigé officiel.")

_add("bac-d-2023-sn-pc-ex3", r"""
**Exercice 2 (3,5 points)**

**1.** Dans un ballon, on mélange, à la température ordinaire, une mole d'acide éthanoïque et une mole de propan-2-ol en présence d'acide sulfurique pur.

**1.1.** Écrire l'équation-bilan de la réaction entre l'acide éthanoïque et le propan-2-ol et donner le nom du produit organique obtenu. (0,5 pt)

**1.2.** Donner le nom de cette réaction et préciser ses caractéristiques. (0,5 pt)

**1.3.** L'acide éthanoïque réagit avec le chlorure de thionyle $SOCl_2$ pour donner un composé organique $B$. En déduire la formule semi-développée (f.s.d.) et le nom du composé $B$. (0,5 pt)

**1.4.** On prépare un amide monosubstitué $E$ de formule $C_4H_9ON$ en faisant réagir le composé $B$ avec une amine $D$.

**1.4.1.** Quelle est la classe de l'amine $D$ ? (0,25 pt)

**1.4.2.** Donner les noms et les f.s.d. des composés $D$ et $E$. (0,75 pt)

**2.** On dispose d'une solution d'acide éthanoïque de concentration molaire $0{,}1\ \text{mol/L}$. Le pH de la solution est $2{,}9$.

**2.1.** Montrer que cet acide est un acide faible et écrire l'équation de sa réaction avec l'eau. (0,5 pt)

**2.2.** Calculer le coefficient d'ionisation $\alpha$ de l'acide éthanoïque. (0,25 pt)

**2.3.** Déterminer la valeur du $pK_a$ du couple acide éthanoïque / ion éthanoate. (0,25 pt)
""", r"""
**1.1.** $CH_3-COOH + CH_3-CH(OH)-CH_3 \rightleftharpoons CH_3-COO-CH(CH_3)-CH_3 + H_2O$
Le produit organique est l'éthanoate de 1-méthyléthyle (éthanoate d'isopropyle).

**1.2.** C'est une estérification : réaction lente, limitée (réversible) et athermique.

**1.3.** $CH_3-COOH + SOCl_2 \rightarrow CH_3-COCl + SO_2 + HCl$
$B$ : $CH_3-COCl$, le chlorure d'éthanoyle.

**1.4.1.** $E$ est un amide monosubstitué (un seul groupe carboné sur l'azote) : il provient d'une amine **primaire** $D$, de formule $R-NH_2$.

**1.4.2.** $E$ s'écrit $CH_3-CO-NH-R$ ; sa formule $C_4H_9ON$ impose $R = C_2H_5$.
$D$ : $CH_3-CH_2-NH_2$, l'éthanamine (éthylamine).
$E$ : $CH_3-CO-NH-CH_2-CH_3$, le N-éthyléthanamide.
$CH_3-COCl + 2\,CH_3-CH_2-NH_2 \rightarrow CH_3-CO-NH-CH_2-CH_3 + CH_3-CH_2-NH_3^+ + Cl^-$

**2.1.** $-\log C = -\log 0{,}1 = 1$. Comme $pH = 2{,}9 > -\log C$, l'acide n'est pas totalement dissocié : c'est un acide faible.
$CH_3-COOH + H_2O \rightleftharpoons CH_3-COO^- + H_3O^+$

**2.2.** $[H_3O^+] = 10^{-2{,}9} \approx 1{,}26 \times 10^{-3}\ \text{mol/L}$ et $[CH_3COO^-] \approx [H_3O^+]$ (les ions $OH^-$ sont négligeables).
$\alpha = \dfrac{[CH_3COO^-]}{C} = \dfrac{1{,}26 \times 10^{-3}}{0{,}1} = 1{,}26 \times 10^{-2}$, soit $1{,}26\ \%$.

**2.3.** $[CH_3COOH] = C - [CH_3COO^-] \approx 9{,}87 \times 10^{-2}\ \text{mol/L}$.
$pK_a = pH - \log\dfrac{[CH_3COO^-]}{[CH_3COOH]} = 2{,}9 - \log\dfrac{1{,}26 \times 10^{-3}}{9{,}87 \times 10^{-2}} \approx 4{,}8$.
(L'acide étant peu dissocié, on retrouve la même valeur avec $pK_a \approx 2pH + \log C = 5{,}8 - 1 = 4{,}8$.)
""", [AB], chapitre=ORG,
     note="1.4 : le corrigé officiel ne donne pas la réponse ; la correction (amine primaire, éthanamine, N-éthyléthanamide) découle de la formule C4H9ON.")

_add("bac-d-2023-sn-pc-ex5", r"""
**Exercice 4 (5 points)**

*Les deux questions 1 et 2 de l'exercice sont indépendantes.*

**1.** On place à l'intérieur d'une bobine longue une spire carrée de côté $a = 10\ \text{cm}$.
*D'après la figure :* le plan de la spire est perpendiculaire à l'axe de la bobine, donc à $\vec{B}$ ; la spire est orientée par une flèche $\oplus$.

**1.1.** La bobine est traversée par un courant d'intensité constante qui crée un champ magnétique $B = 2\ \text{T}$. Exprimer le flux magnétique $\Phi$ à travers la spire en fonction de $B$ et de $a$ et calculer sa valeur. (0,75 pt)

**1.2.** La bobine est maintenant traversée par un courant dont l'intensité crée un champ magnétique $B$ variant comme l'indique la courbe.
*D'après la figure :* $B$ (en T) décroît linéairement de $3\ \text{T}$ à $t = 0$ jusqu'à $0$ à $t = 6\ \text{s}$, croît linéairement jusqu'à $3\ \text{T}$ à $t = 8\ \text{s}$, puis décroît linéairement jusqu'à $0$ à $t = 12\ \text{s}$.

**1.2.1.** Quel phénomène apparaît dans la spire ? Justifier la réponse. (0,5 pt)

**1.2.2.** Exprimer les valeurs de $B$ puis de la force électromotrice induite qui apparaît dans la spire dans les différents intervalles de temps. (1,25 pt)

**2.** Un vibreur est formé d'une lame vibrante attirée par un électro-aimant alimenté par un courant sinusoïdal. La lame vibre avec une fréquence $N = 100\ \text{Hz}$. On fixe à la lame du vibreur l'extrémité supérieure $O$ d'une corde élastique placée verticalement. L'extrémité inférieure de la corde porte un solide immergé dans l'eau pour empêcher la réflexion des ondes. Le vibreur impose au point $O$ un mouvement sinusoïdal d'amplitude $a = 2\ \text{mm}$. La célérité des ondes le long de la corde est $C = 40\ \text{m/s}$.

**2.1.** Écrire l'équation horaire du mouvement du point $O$ en supposant qu'il passe par sa position d'équilibre dans le sens des élongations positives à l'instant $t = 0$. (0,5 pt)

**2.2.** Écrire l'équation du mouvement d'un point $M$ situé à $x = 30\ \text{cm}$ de $O$ et calculer sa vitesse maximale. (0,75 pt)

**2.3.** Comparer les mouvements du point $M$ et d'un point $N$ situé à $50\ \text{cm}$ de $O$. (0,5 pt)

**2.4.** La corde est éclairée par un stroboscope. Qu'observe-t-on si la fréquence $N_e$ du stroboscope prend les valeurs : $N_e = 200\ \text{Hz}$, $N_e = 99\ \text{Hz}$ et $N_e = 50\ \text{Hz}$ ? (0,75 pt)
""", r"""
**1.1.** $\Phi = BS\cos\theta$ avec $S = a^2$ et $\theta = (\vec{B}, \vec{n}) = 0$ :
$\Phi = Ba^2 = 2 \times (0{,}1)^2 = 2 \times 10^{-2}\ \text{Wb}$.

**1.2.1.** Le champ $B$, donc le flux à travers la spire, varie au cours du temps : la spire est le siège d'un phénomène d'induction électromagnétique (une f.é.m. induite apparaît).

**1.2.2.** Sur chaque intervalle, $B = \alpha t + \beta$ (droite) et $e = -\dfrac{d\Phi}{dt} = -a^2\dfrac{dB}{dt}$.
- Sur $[0\ ;\ 6\ \text{s}]$ : $\dfrac{dB}{dt} = \dfrac{0 - 3}{6} = -\dfrac{1}{2}\ \text{T/s}$, $B = -\dfrac{1}{2}t + 3$ ; $e = -10^{-2} \times \left(-\dfrac{1}{2}\right) = 5 \times 10^{-3}\ \text{V}$.
- Sur $[6\ ;\ 8\ \text{s}]$ : $\dfrac{dB}{dt} = \dfrac{3 - 0}{8 - 6} = \dfrac{3}{2}\ \text{T/s}$, $B = \dfrac{3}{2}t - 9$ ; $e = -10^{-2} \times \dfrac{3}{2} = -1{,}5 \times 10^{-2}\ \text{V}$.
- Sur $[8\ ;\ 12\ \text{s}]$ : $\dfrac{dB}{dt} = \dfrac{0 - 3}{12 - 8} = -\dfrac{3}{4}\ \text{T/s}$, $B = -\dfrac{3}{4}t + 9$ ; $e = -10^{-2} \times \left(-\dfrac{3}{4}\right) = 7{,}5 \times 10^{-3}\ \text{V}$.

**2.1.** $y_O(t) = a\cos(\omega t + \varphi)$ avec $\omega = 2\pi N = 200\pi\ \text{rad/s}$ et $a = 2 \times 10^{-3}\ \text{m}$.
À $t = 0$ : $y_O = 0 \Rightarrow \cos\varphi = 0$, et la vitesse est positive $\Rightarrow \sin\varphi < 0$, donc $\varphi = -\dfrac{\pi}{2}$.
$$y_O(t) = 2 \times 10^{-3}\cos\left(200\pi t - \frac{\pi}{2}\right)\ \text{(m)}$$

**2.2.** Longueur d'onde : $\lambda = \dfrac{C}{N} = \dfrac{40}{100} = 0{,}4\ \text{m}$. Le point $M$ reproduit le mouvement de $O$ avec le retard $\theta = \dfrac{x}{C}$ :
$y_M(t) = y_O(t - \theta) = 2 \times 10^{-3}\cos\left(200\pi t - \dfrac{\pi}{2} - \dfrac{2\pi x}{\lambda}\right)$ pour $t \ge \theta$.
Avec $x = 0{,}3\ \text{m}$ : $\dfrac{2\pi x}{\lambda} = \dfrac{3\pi}{2}$, d'où $y_M(t) = 2 \times 10^{-3}\cos(200\pi t - 2\pi) = 2 \times 10^{-3}\cos(200\pi t)$ pour $t \ge 7{,}5 \times 10^{-3}\ \text{s}$.
Vitesse maximale : $V_{max} = a\omega = 2 \times 10^{-3} \times 200\pi = 0{,}4\pi \approx 1{,}26\ \text{m/s}$.

**2.3.** $x_N - x_M = 0{,}5 - 0{,}3 = 0{,}2\ \text{m} = \dfrac{\lambda}{2}$ : le déphasage vaut $\Delta\varphi = \dfrac{2\pi(x_N - x_M)}{\lambda} = \pi$. $M$ et $N$ vibrent en opposition de phase.

**2.4.**
- $N_e = 200\ \text{Hz} = 2N$ : entre deux éclairs, la corde fait une demi-période ; on observe deux cordes immobiles (deux sinusoïdes symétriques).
- $N_e = 99\ \text{Hz}$, légèrement inférieure à $N$ : on observe un mouvement ralenti de la corde, dans le sens réel de propagation, à la fréquence apparente $N - N_e = 1\ \text{Hz}$.
- $N_e = 50\ \text{Hz} = \dfrac{N}{2}$ : entre deux éclairs, la corde fait exactement deux périodes ; on observe une seule corde immobile.
""", [OND], chapitre=IND,
     note="Les valeurs de B lues sur la courbe (3 T à 0 s, 0 à 6 s, 3 T à 8 s, 0 à 12 s) sont celles du corrigé officiel.")


# ═══════════════════════════ D 2023 — session complémentaire ══════════════════
# Exercice 1 : même exercice que C 2023 sc ex3 (acide propanoïque), notes différentes.
# Le 3ᵉ exercice (piste ABCM) est déjà rédigé dans pc_cinematique (bac-d-2023-sc-pc-ex3).
# La base ne compte pas le QCM parmi les cases du sujet : il est rangé en -ex5.

def _d_sc_ex1_enonce() -> str:
    t = ENONCES["bac-c-2023-sc-pc-ex3"]["enonce"]
    t = t.replace("**Exercice 2 (3 points)**", "**Exercice 1 (3,75 points)**")
    t = t.replace("est un acide faible. (0,25 pt)", "est un acide faible. (0,5 pt)")
    t = t.replace("présentes dans la solution $S$. (0,75 pt)", "présentes dans la solution $S$. (1 pt)")
    t = t.replace("la concentration $C'$. (0,5 pt)", "la concentration $C'$. (0,75 pt)")
    return t


_add("bac-d-2023-sc-pc-ex1", _d_sc_ex1_enonce(), CORRECTIONS["bac-c-2023-sc-pc-ex3"]["correction"], [],
     chapitre=AB,
     note="Même exercice que la série C (session complémentaire, acide propanoïque), seules les notes changent. "
          + ENONCES["bac-c-2023-sc-pc-ex3"]["note"].replace("Comparé au corrigé officiel, calculs vérifiés. ", ""))

_add("bac-d-2023-sc-pc-ex2", r"""
**Exercice 2 (4,25 points)**

L'oxydation des ions iodure $I^-$ par l'eau oxygénée $H_2O_2$ est une réaction lente d'équation
$$H_2O_2 + 2I^- + 2H_3O^+ \rightarrow I_2 + 4H_2O$$
À l'instant $t = 0$, on prépare un système chimique $S$ en mélangeant dans un bécher un volume $V_1 = 40\ \text{mL}$ d'une solution aqueuse de peroxyde d'hydrogène (ou eau oxygénée) $H_2O_2$ de concentration molaire $C_1 = 0{,}5\ \text{mol/L}$ avec un volume $V_2 = 75\ \text{mL}$ d'une solution aqueuse d'iodure de potassium $KI$ de concentration molaire $C_2$ et un excès d'acide sulfurique de volume négligeable. Par une méthode convenable, on suit l'avancement de la réaction au cours du temps.
*D'après la figure :* $x$ en $10^{-2}\ \text{mol}$, $t$ en $\text{min}$ ; la courbe croît en s'incurvant ; à $t = 6\ \text{min}$, $x = 0{,}75 \times 10^{-2}\ \text{mol}$ ; la tangente $(T)$ tracée vers $t = 10\ \text{min}$ passe par les points $(5\ \text{min}\ ;\ 0{,}80 \times 10^{-2}\ \text{mol})$ et $(15\ \text{min}\ ;\ 1{,}35 \times 10^{-2}\ \text{mol})$.

**1.** Dresser le tableau descriptif d'évolution du système chimique réalisé. (0,5 pt)

**2.** À un instant de date $t_1 = 6\ \text{min}$, le mélange réactionnel présente $n_1 = 1{,}5 \times 10^{-2}\ \text{mol}$ d'ions $I^-$.

**2.1.** Déterminer à cette date l'avancement $x_1$ de la réaction étudiée. En déduire la valeur de la concentration molaire $C_2$. (0,75 pt)

**2.2.** Montrer que l'ion iodure $I^-$ est le réactif limitant. (0,5 pt)

**2.3.** Déterminer l'avancement final $x_f$. En déduire en quantité de matière la composition du système à l'état final. (1,25 pt)

**3.** Définir la vitesse de réaction et calculer sa valeur à la date $t = 10\ \text{min}$. Comment varie cette vitesse au cours du temps ? (0,75 pt)

**4.** On réalise à nouveau le système chimique $S$, sans changement de volume mais en augmentant la température. La réaction d'oxydation des ions iodure par l'eau oxygénée dans le système chimique $S$ avance d'une quantité $x = 0{,}015\ \text{mol}$ à la date $t = 10\ \text{min}$. Vérifier que la réaction est terminée à $t = 10\ \text{min}$. En déduire le rôle que joue l'augmentation de la température. (0,5 pt)
""", r"""
**1.** Tableau d'évolution (quantités de matière ; $H_3O^+$ en excès) :

| État | Avancement | $H_2O_2$ | $2I^-$ | $I_2$ |
|---|---|---|---|---|
| Initial | $0$ | $C_1V_1$ | $C_2V_2$ | $0$ |
| En cours | $x$ | $C_1V_1 - x$ | $C_2V_2 - 2x$ | $x$ |
| Final | $x_f$ | $C_1V_1 - x_f$ | $C_2V_2 - 2x_f$ | $x_f$ |

**2.1.** Sur la courbe, à $t_1 = 6\ \text{min}$ : $x_1 = 0{,}75 \times 10^{-2}\ \text{mol}$.
$n_1(I^-) = C_2V_2 - 2x_1 \Rightarrow C_2 = \dfrac{n_1 + 2x_1}{V_2} = \dfrac{1{,}5 \times 10^{-2} + 1{,}5 \times 10^{-2}}{0{,}075} = 0{,}4\ \text{mol/L}$.

**2.2.** $n_0(H_2O_2) = C_1V_1 = 0{,}5 \times 0{,}040 = 2 \times 10^{-2}\ \text{mol}$ et $n_0(I^-) = C_2V_2 = 0{,}4 \times 0{,}075 = 3 \times 10^{-2}\ \text{mol}$.
$\dfrac{n_0(I^-)}{2} = 1{,}5 \times 10^{-2}\ \text{mol} < \dfrac{n_0(H_2O_2)}{1} = 2 \times 10^{-2}\ \text{mol}$ : l'ion iodure est le réactif limitant.

**2.3.** $C_2V_2 - 2x_f = 0 \Rightarrow x_f = \dfrac{C_2V_2}{2} = 1{,}5 \times 10^{-2}\ \text{mol}$.
Composition finale :
- $n(I^-) = 0$ ;
- $n(I_2) = x_f = 1{,}5 \times 10^{-2}\ \text{mol}$ ;
- $n(H_2O_2) = C_1V_1 - x_f = 2 \times 10^{-2} - 1{,}5 \times 10^{-2} = 0{,}5 \times 10^{-2}\ \text{mol}$ ;
- $H_3O^+$ en excès ; l'eau formée vaut $4x_f = 6 \times 10^{-2}\ \text{mol}$ (en plus de l'eau solvant).

**3.** La vitesse de la réaction est la dérivée de l'avancement par rapport au temps : $v = \dfrac{dx}{dt}$. C'est le coefficient directeur de la tangente à la courbe $x(t)$ à la date considérée.
À $t = 10\ \text{min}$ : $v = \dfrac{1{,}35 - 0{,}80}{15 - 5} \times 10^{-2} = 5{,}5 \times 10^{-4}\ \text{mol/min}$.
La courbe s'incurve : la pente des tangentes diminue, donc la vitesse diminue au cours du temps, parce que les concentrations des réactifs diminuent.

**4.** $x = 0{,}015\ \text{mol} = x_f$ : à $t = 10\ \text{min}$, l'avancement a atteint sa valeur finale, la réaction est terminée (à la température initiale, elle ne l'est pas encore à cette date : $x \approx 1{,}0 \times 10^{-2}\ \text{mol}$).
L'augmentation de la température accélère la réaction : la température est un facteur cinétique.
""", [], chapitre=CIN,
     note="3 : le corrigé officiel écrit « à t = 20 min » alors que la question porte sur t = 10 min ; la valeur 5,5.10^-4 mol/min est celle de sa tangente (5 min ; 0,80.10^-2 mol) – (15 min ; 1,35.10^-2 mol). "
          "La variation de la vitesse au cours du temps, absente du corrigé officiel, est ajoutée.")

_add("bac-d-2023-sc-pc-ex4", r"""
**Exercice 4 (4 points)**

Un dispositif permet d'éclairer séparément la cathode d'une cellule photoélectrique avec deux radiations monochromatiques de longueurs d'onde respectives $\lambda_1 = 0{,}49\ \mu\text{m}$ et $\lambda_2 = 0{,}4\ \mu\text{m}$. La cathode peut être recouverte par l'un des métaux suivants : le potassium ou le strontium, d'énergies d'extraction respectives $W_{01} = 2{,}26\ \text{eV}$ et $W_{02} = 2{,}06\ \text{eV}$.

**1.** Déterminer en joule :

**1.1.** l'énergie des photons correspondant respectivement à la radiation de longueur d'onde $\lambda_1$ et à la radiation de longueur d'onde $\lambda_2$ ; (1 pt)

**1.2.** le travail d'extraction du potassium et du strontium. (1 pt)

**2.** Confirmer ou infirmer, en justifiant, les affirmations suivantes :

**2.1.** Les deux radiations utilisées permettent toutes deux d'extraire des électrons de la cathode recouverte de potassium. (0,5 pt)

**2.2.** La cathode étant recouverte de strontium, la valeur du potentiel d'arrêt $U_0$ est plus grande en valeur absolue quand on éclaire la cathode avec la radiation de longueur d'onde $\lambda_1$ qu'avec celle de longueur d'onde $\lambda_2$. (0,5 pt)

**3.** Calculer la vitesse d'émission des électrons émis par la cathode recouverte de strontium quand elle est éclairée avec la radiation de longueur d'onde $\lambda_1$. (0,5 pt)

**4.** Déterminer la valeur de la tension $U_{AC}$ qui permet aux électrons d'arriver à l'anode avec une vitesse $V_A = 1500\ \text{km/s}$. (0,5 pt)

*Données : célérité de la lumière dans le vide : $c = 3 \times 10^{8}\ \text{m/s}$ ; constante de Planck : $h = 6{,}62 \times 10^{-34}\ \text{J}\cdot\text{s}$ ; $1\ \text{eV} = 1{,}6 \times 10^{-19}\ \text{J}$.*
""", r"""
**1.1.** $W_1 = \dfrac{hc}{\lambda_1} = \dfrac{6{,}62 \times 10^{-34} \times 3 \times 10^{8}}{0{,}49 \times 10^{-6}} \approx 4{,}05 \times 10^{-19}\ \text{J}$ ;
$W_2 = \dfrac{hc}{\lambda_2} = \dfrac{6{,}62 \times 10^{-34} \times 3 \times 10^{8}}{0{,}4 \times 10^{-6}} \approx 4{,}97 \times 10^{-19}\ \text{J}$.

**1.2.** Potassium : $W_{01} = 2{,}26 \times 1{,}6 \times 10^{-19} \approx 3{,}62 \times 10^{-19}\ \text{J}$ ;
strontium : $W_{02} = 2{,}06 \times 1{,}6 \times 10^{-19} \approx 3{,}30 \times 10^{-19}\ \text{J}$.

**2.1.** **Exacte** : $W_{01} < W_1$ et $W_{01} < W_2$, donc chacune des deux radiations apporte assez d'énergie pour extraire des électrons du potassium.

**2.2.** **Fausse** : pour le strontium, $e|U_{01}| = W_1 - W_{02}$ et $e|U_{02}| = W_2 - W_{02}$, d'où $|U_{02}| - |U_{01}| = \dfrac{W_2 - W_1}{e} > 0$ puisque $W_2 > W_1$. Le potentiel d'arrêt est plus grand en valeur absolue avec $\lambda_2$.

**3.** Relation d'Einstein : $\dfrac{1}{2}mV_C^2 = W_1 - W_{02}$, d'où, avec $m = 9{,}1 \times 10^{-31}\ \text{kg}$ :
$V_C = \sqrt{\dfrac{2(W_1 - W_{02})}{m}} = \sqrt{\dfrac{2 \times (4{,}05 - 3{,}30) \times 10^{-19}}{9{,}1 \times 10^{-31}}} \approx 4{,}1 \times 10^{5}\ \text{m/s}$.

**4.** Théorème de l'énergie cinétique pour l'électron entre la cathode $C$ et l'anode $A$ (force électrique de travail $W = -e\,U_{CA} = e\,U_{AC}$) :
$\dfrac{1}{2}mV_A^2 - \dfrac{1}{2}mV_C^2 = eU_{AC} \Rightarrow U_{AC} = \dfrac{m}{2e}(V_A^2 - V_C^2)$
$U_{AC} = \dfrac{9{,}1 \times 10^{-31}}{2 \times 1{,}6 \times 10^{-19}} \times \left((1{,}5 \times 10^{6})^2 - (4{,}08 \times 10^{5})^2\right) \approx 5{,}9\ \text{V}$.
""", [], chapitre=PHOTO,
     note="La masse de l'électron (9,1.10^-31 kg) n'est pas donnée dans le sujet ; le corrigé officiel l'utilise. "
          "4 : on suppose, comme le corrigé, la cathode de strontium éclairée par λ1 (situation de la question 3).")

_add("bac-d-2023-sc-pc-ex5", r"""
**QCM (2,5 points)**

Indiquer pour chaque numéro de question la ou les réponse(s) exacte(s).

**1.** La déshydratation d'un alcool peut être : (A) intermoléculaire ; (B) ménagée ; (C) intramoléculaire.

**2.** Les aldéhydes possèdent un groupement : (A) carbonyle $C=O$ ; (B) hydroxyle $OH$ ; (C) carboxyle $COOH$.

**3.** Un satellite est en orbite autour de la Terre. Il effectue une révolution de rayon $r$ avec une période $T$. La troisième loi de Kepler s'écrit : (A) $\dfrac{T^3}{r^2} = \text{cte}$ ; (B) $\dfrac{r^3}{T^2} = \text{cte}$ ; (C) $\dfrac{T^2}{r^3} = \text{cte}$.

**4.** La longueur d'onde d'un photon émis par l'atome d'hydrogène pour que l'électron passe du niveau $n$ vers un niveau inférieur $p$ est : (A) $\lambda_{n,p} = \dfrac{1}{R_H\left(\dfrac{1}{p^2} - \dfrac{1}{n^2}\right)}$ ; (B) $\lambda = \dfrac{N}{c}$ ; (C) $\lambda_{n,p} = \dfrac{h}{R_H\left(\dfrac{1}{p^2} - \dfrac{1}{n^2}\right)}$.

**5.** Une particule de masse $m$ et de charge $q$ positive se déplace à une vitesse $\vec{V}$ dans un champ magnétique $\vec{B}$ perpendiculaire à la vitesse et décrit alors un cercle de rayon $r$. On double aussi bien la valeur de la vitesse de la charge que l'intensité du champ magnétique ; le rayon du cercle : (A) sera divisé par 2 ; (B) reste le même ; (C) sera quadruplé.
""", r"""
**1. Réponses A et C.** La déshydratation intramoléculaire (vers $170\ ^\circ\text{C}$) donne un alcène ; la déshydratation intermoléculaire (vers $140\ ^\circ\text{C}$) donne un éther-oxyde. « Ménagée » qualifie une oxydation, pas une déshydratation.

**2. Réponse A.** Les aldéhydes $R-CHO$ possèdent le groupement carbonyle $C=O$ (porté par un carbone en bout de chaîne).

**3. Réponses B et C.** La troisième loi de Kepler dit que $\dfrac{T^2}{r^3}$ est constant pour tous les satellites d'un même astre ; son inverse $\dfrac{r^3}{T^2}$ l'est donc aussi.

**4. Réponse A.** D'après la formule de Ritz, $\dfrac{1}{\lambda_{n,p}} = R_H\left(\dfrac{1}{p^2} - \dfrac{1}{n^2}\right)$ avec $n > p$.

**5. Réponse B.** $r = \dfrac{mV}{|q|B}$ : si $V$ et $B$ sont tous deux doublés, le rayon ne change pas.
""", [GRAV, OPT, MCU], chapitre=ORG,
     note="La base ne compte pas le QCM parmi les cases de ce sujet : il est rangé en -ex5, case créée au déploiement.")


CHECKS: dict[str, list[str]] = {
    "bac-c-2023-sc-pc-ex2": [
        "abs(N(72/Rational(116)) - Rational(62, 100)) < 0.005",
        "abs(N(Rational(1984, 332)) - 6) < 0.03",
    ],
    "bac-c-2023-sc-pc-ex3": [
        "close(3*12 + 6 + 32, 74)",
        "close(Rational(111, 100)/(74*Rational(15, 100)), Rational(1, 10))",
        "abs(N(10**-6/10**(-Rational(49, 10))) - 7.94e-2) < 0.005e-2",
        "close(100*(Rational(1, 10)/Rational(8, 100) - 1), 25)",
        "abs(N(100*(Rational(1, 10)/(10**(-Rational(11, 10)) + 10**-3) - 1)) - 24.4) < 0.1",
        "close(Rational(8, 100)*100/Rational(2, 10), 40)",
        "abs(N(Rational(8, 1000)/Rational(140, 1000)) - 5.7e-2) < 0.0005",
        "abs(N((Rational(49, 10) + 14 + log(Rational(8, 140), 10))/2) - 8.83) < 0.01",
    ],
    "bac-c-2023-sc-pc-ex4": [
        "close(1*Rational(1, 10)*1, Rational(1, 10))",
        "close(Rational(1, 10)/10*1000, 10)",
        "abs(N((Rational(3, 100)*10*sin(25*pi/180) - Rational(1, 10)*cos(25*pi/180))/Rational(3, 100)) - 1.2) < 0.02",
    ],
    "bac-c-2023-sc-pc-ex5": [
        "close(Rational(201355, 100000) + Rational(301550, 100000) - Rational(400150, 100000) - Rational(100866, 100000), Rational(1889, 100000))",
        "abs(N(Rational(1889, 100000)*Rational(9315, 10)) - 17.6) < 0.01",
        # longueur d'onde en 10^-14 m
        "abs(N(Rational(662, 100)*10**-34*3*10**8/(Rational(176, 10)*Rational(16, 10)*10**-13)*10**14) - 7.05) < 0.01",
        "abs(N(log(Rational(2, 1)/Rational(16, 10))/4) - 5.58e-2) < 0.005e-2",
        "abs(N(log(2)/(log(Rational(2, 1)/Rational(16, 10))/4)) - 12.4) < 0.05",
        # activité en 10^6 Bq
        "abs(N(2*exp(-log(Rational(2, 1)/Rational(16, 10))/4*Rational(124, 10))) - 1) < 0.01",
    ],
    "bac-c-2023-sc-pc-ex6": [
        "close(Rational(27, 10)*Rational(2, 10), Rational(54, 100))",
        "close(2*pi/(8*Rational(2, 10)*10**-3), 1250*pi)",
        "close(100*(Rational(54, 100)/Rational(5, 10) - 1), 8)",
        # inductance en mH
        "abs(N(1/(Rational(11, 10)*10**-6*(1250*pi)**2)*1000) - 59) < 0.5",
        "abs(N(1/(Rational(11, 10)*10**-6*1250**2*10)*1000) - 58.2) < 0.05",
        "close(2*pi*Rational(125, 100)/10, pi/4)",
        "abs(N((Rational(59, 1000)*1000*pi - 1/(Rational(11, 10)*10**-6*1000*pi))/108) + 0.97) < 0.01",
        "abs(N(atan((Rational(59, 1000)*1000*pi - 1/(Rational(11, 10)*10**-6*1000*pi))/108)/pi) + 0.24) < 0.01",
    ],
    "bac-d-2023-sn-pc-ex2": [
        "close(20*Rational(1, 1000)*2, Rational(4, 100))",
        "close(3*Rational(4, 100), Rational(12, 100))",
        # vitesse volumique en 10^-4 mol/L/min
        "close((20 - 5)/Rational(40)*10, Rational(375, 100))",
        "close(Rational(4, 100)*Rational(375, 1000000)*10**5, Rational(15, 10))",
        "close(2*Rational(15, 10), 3)",
    ],
    "bac-d-2023-sn-pc-ex3": [
        "abs(N(10**(-Rational(29, 10))) - 1.26e-3) < 0.005e-3",
        "abs(N(10**(-Rational(29, 10))/Rational(1, 10)*100) - 1.26) < 0.005",
        "abs(N(Rational(29, 10) - log(10**(-Rational(29, 10))/(Rational(1, 10) - 10**(-Rational(29, 10))), 10)) - 4.8) < 0.02",
        "close(2*Rational(29, 10) + log(Rational(1, 10), 10), Rational(48, 10))",
    ],
    "bac-d-2023-sn-pc-ex5": [
        "close(2*Rational(1, 10)**2, Rational(2, 100))",
        # f.é.m. en mV
        "close(-Rational(1, 100)*(0 - 3)/Rational(6)*1000, 5)",
        "close(-Rational(1, 100)*(3 - 0)/Rational(2)*1000, -15)",
        "close(-Rational(1, 100)*(0 - 3)/Rational(4)*1000, Rational(75, 10))",
        "close(Rational(40)/100, Rational(4, 10))",
        "close(2*pi*Rational(3, 10)/Rational(4, 10), 3*pi/2)",
        "close(2*Rational(1, 1000)*200*pi, Rational(4, 10)*pi)",
        "close((Rational(5, 10) - Rational(3, 10))/Rational(4, 10), Rational(1, 2))",
        "close(Rational(3, 10)/40*1000, Rational(75, 10))",
    ],
    "bac-d-2023-sc-pc-ex1": [
        "close(100*(Rational(1, 10)/Rational(8, 100) - 1), 25)",
        "abs(N((Rational(49, 10) + 14 + log(Rational(8, 140), 10))/2) - 8.83) < 0.01",
    ],
    "bac-d-2023-sc-pc-ex2": [
        "close((Rational(15, 1000) + 2*Rational(75, 10000))/Rational(75, 1000), Rational(4, 10))",
        "close(Rational(5, 10)*Rational(40, 1000), Rational(2, 100))",
        "close(Rational(4, 10)*Rational(75, 1000)/2, Rational(15, 1000))",
        "close(Rational(2, 100) - Rational(15, 1000), Rational(5, 1000))",
        "close(4*Rational(15, 1000), Rational(6, 100))",
        # vitesse en 10^-4 mol/min
        "close((Rational(135, 100) - Rational(80, 100))/(15 - 5)*100, Rational(55, 10))",
    ],
    "bac-d-2023-sc-pc-ex4": [
        # énergies en 10^-19 J
        "abs(N(Rational(662, 100)*3/Rational(49, 100)/10) - 4.05) < 0.01",
        "abs(N(Rational(662, 100)*3/Rational(4, 10)/10) - 4.97) < 0.01",
        "close(Rational(226, 100)*Rational(16, 10), Rational(3616, 1000))",
        "close(Rational(206, 100)*Rational(16, 10), Rational(3296, 1000))",
        # vitesse en 10^5 m/s
        "abs(N(sqrt(2*(Rational(662, 100)*3/Rational(49, 100)/10 - Rational(3296, 1000))*10**-19/(Rational(91, 10)*10**-31))/10**5) - 4.08) < 0.02",
        "abs(N(Rational(91, 10)*10**-31/(2*Rational(16, 10)*10**-19)*((15*10**5)**2 - 2*(Rational(662, 100)*3/Rational(49, 100)/10 - Rational(3296, 1000))*10**-19/(Rational(91, 10)*10**-31))) - 5.92) < 0.02",
    ],
}
