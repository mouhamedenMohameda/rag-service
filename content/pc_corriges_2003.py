"""Physique-chimie — corrigés des épreuves de 2003 dont l'énoncé est vérifié
dans content/pc_sujets (le corrigé remplace alors le renvoi « tombé au bac »).

Énoncés : repris tels quels de content/pc_sujets/PC_<série>_2003_<session>.md
(vérifiés contre le PDF du sujet).

Corrigés, selon le fichier PC_<série>_2003_<session>_corrige.pdf servi par le site :
- fichier sans restriction d'usage : corrigé transcrit (``source="fichier"``) ;
  une partie absente est rédigée et marquée « *Complément BacUp (non officiel).* » ;
- fichier dont l'auteur interdit la modification ou l'usage commercial, ou pas de
  fichier : corrigé rédigé par BacUp selon les habitudes des correcteurs
  mauritaniens (``source="bacup"``, marqué « *Corrigé BacUp (non officiel).* ») ;
  le fichier ne sert qu'à vérifier les résultats, ses écarts vont dans ``note``.
Chaque application numérique est refaite dans CHECKS (fin de fichier).

Chargement (après simulation) :
    python scripts/load_enonces.py pc_corriges_2003 --apply
    python scripts/load_corrections.py pc_corriges_2003 --apply
"""

from pc_chapitres import AB, CIN, IND, MCU, OND, ORG, OSC, RLC  # noqa: E402,F401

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


# ═══════════════════════════════ C 2003 — session normale ═════════════════════
# Recueil IPN « Corrigé des sujets du baccalauréat 7e C 2002-2012 »
# (PC_C_recueil_2002-2012_corrige.pdf, p. 21-27), sans restriction d'usage →
# corrigés transcrits ; erreurs du fichier corrigées et notées.

_add("bac-c-2003-sn-pc-ex1", r"""
**Exercice 1**

Un composé organique liquide nommé B a pour formule brute $C_4H_8O$ . Avec ce composé on réalise les expériences suivantes :

**1.** On introduit dans un tube à essai qui contient le composé B quelques gouttes de la 2,4- D.N.P.H. On observe alors la formation d'un précipité jaune. Déduire de ce test les formules semi- développées possibles pour B en indiquant les noms des composés correspondants. (0,75pt)

**2.** On essaie de faire réagir B avec le réactif de Schiff: le test se révèle négatif. En déduire la fonction du composé B. (0,5pt)

**3.** Le composé B étudié a été obtenu par oxydation d'un alcool A.

**3.1.** Donner le nom, la formule semi- développée et la classe de l'alcool A. (0,5pt)

**3.2.** L'alcool A a été oxydé par une solution aqueuse de dichromate de potassium acidifiée. Ecrire les deux équations électroniques. En déduire l'équation bilan de la réaction d'oxydation de l'alcool A. (0,75pt)

On donne le couple redox $Cr_2O_7^{2-}/Cr^{3+}$ .

**4.** L'alcool A a été préparé par hydratation du but-1-ène.

**4.1.** Ecrire l'équation bilan de cette réaction avec les formules brutes. (0,5pt)

**4.2.** L'alcool A est-il le seul produit attendu ? Si non indiquer le nom, la classe et la formule semi- développée de l'autre produit formé. (0,5pt)

""", r"""
**1.** Le test à la 2,4-D.N.P.H. est positif : B est un aldéhyde ou une cétone. Les formules et les noms possibles sont :
- $CH_3-CH_2-CH_2-CHO$ : butanal ;
- $CH_3-CH(CH_3)-CHO$ : 2-méthylpropanal ;
- $CH_3-CO-CH_2-CH_3$ : butanone.

**2.** Le test au réactif de Schiff est négatif : B n'est pas un aldéhyde, B est une cétone, la butanone $CH_3-CO-CH_2-CH_3$.

**3.1.** A est un alcool secondaire : $CH_3-CHOH-CH_2-CH_3$, le butan-2-ol.

**3.2.** Les demi-équations électroniques :
$$Cr_2O_7^{2-} + 14H^+ + 6e^- \rightleftharpoons 2Cr^{3+} + 7H_2O$$
$$\left(CH_3-CHOH-CH_2-CH_3 \rightleftharpoons CH_3-CO-CH_2-CH_3 + 2H^+ + 2e^-\right) \times 3$$
L'équation-bilan :
$$Cr_2O_7^{2-} + 3\,CH_3-CHOH-CH_2-CH_3 + 8H^+ \rightarrow 2Cr^{3+} + 7H_2O + 3\,CH_3-CO-CH_2-CH_3$$

**4.1.** $C_4H_8 + H_2O \rightarrow C_4H_{10}O$ (butan-2-ol).

**4.2.** Non, l'alcool A n'est pas le seul produit : le produit secondaire de la réaction d'addition est le butan-1-ol $CH_3-CH_2-CH_2-CH_2OH$ (alcool primaire).
""", ORG, "fichier")

_add("bac-c-2003-sn-pc-ex2", r"""
**Exercice 2**

On considère les solutions aqueuses suivantes à 25° C

L'acide propanoïque de $pK_{a1} = 4,9$

L'acide 2-chloro-propanoïque de $pK_{a2} = 1,5$

L'acide3-chloro-propanoïquede $pK_{a3} = 2 ,2$

L'acide 2-2 dichloro -propanoïquede $pK_{a4} = 2,7$

L'acide 2-3 dichloro - propanoïque de pKa5= 2,2

**1.** Ecrire les formules semi-devéloppées des acides précédents ainsi que les formules et les noms de leurs bases conjuguées.

**2.** On considère une solution d'acide 2-chloro-propanoïque de pH = 2,15

**2.1.** Calculer la concentration molaire volumique de cet acide.

**2.2.** On verse progressivement dans un becher contenant un volume $V_1 = 12mL$ de cet acide une solution $S_b$ d'hydroxyde de sodium. L'équivalence est obtenue lorsqu'on a versé un volume $V_{be} = 20mL$ . Le pH à l'équivalence est alors pH = 8,7.

**2.2.1.** Ecrire l'équation de la réaction du dosage. (0,25pt)

**2.2.2.** Calculer la concentration molaire volumique $C_b$ et en déduire la masse d'hydroxyde de sodium qui a été dissoute dans l'eau pour obtenir 500mL de cette solution $S_b$ . (0,5pt) On donne : Na :23g/mol ; O : 16g/mol ; H :1g/mol .

**2.3.** On considère les indicateurs colorés suivants et leurs zones de virage :

Choisir parmi ces indicateurs celui qu'il faut utiliser dans ce dosage.

| Indicateurs colorés | Zone de virage |
|---|---|
| Hélianthine | 3,1 - 4,4 |
| Bleu de bromothymol | 6 - 7,6 |
| Phénolphtalèine | 8 - 9,8 |

**3.1.** Comparer la force relative de ces acides en les classant sur une échelle de $pK_a$ croissante.

**3.2.** En utilisant le classement précédent, préciser l'influence du nombre d'atomes de chlore que contient la molécule et de leurs positions dans la molécule sur la force relative de ces acides. (0,5pt)

""", r"""
*Remarque :* les valeurs de pKa imprimées dans l'énoncé ne respectent pas l'effet des atomes de chlore étudié en 3 (l'acide 3-chloropropanoïque et l'acide 2,3-dichloropropanoïque y ont le même pKa). Le corrigé officiel utilise $pK_{a2} = 2{,}7$ (acide 2-chloropropanoïque), $pK_{a3} = 4{,}1$ (acide 3-chloropropanoïque), $pK_{a4} = 1{,}5$ (acide 2,2-dichloropropanoïque) et $pK_{a5} = 2{,}2$ (acide 2,3-dichloropropanoïque) ; on suit ces valeurs ci-dessous.

**1.** Les formules semi-développées des acides :
- $CH_3-CH_2-COOH$ : acide propanoïque ;
- $CH_3-CHCl-COOH$ : acide 2-chloropropanoïque ;
- $CH_2Cl-CH_2-COOH$ : acide 3-chloropropanoïque ;
- $CH_3-CCl_2-COOH$ : acide 2,2-dichloropropanoïque ;
- $CH_2Cl-CHCl-COOH$ : acide 2,3-dichloropropanoïque.

Les formules et les noms des bases conjuguées de ces acides :
- $CH_3-CH_2-COO^-$ : ion propanoate ;
- $CH_3-CHCl-COO^-$ : ion 2-chloropropanoate ;
- $CH_2Cl-CH_2-COO^-$ : ion 3-chloropropanoate ;
- $CH_3-CCl_2-COO^-$ : ion 2,2-dichloropropanoate ;
- $CH_2Cl-CHCl-COO^-$ : ion 2,3-dichloropropanoate.

**2.1.** Les espèces chimiques : $H_2O$, $H_3O^+$, $OH^-$, $CH_3-CHCl-COOH$, $CH_3-CHCl-COO^-$.
- $pH = 2{,}15 \Rightarrow [H_3O^+] = 10^{-2{,}15} \approx 7{,}1 \times 10^{-3}\ \text{mol/L}$ et $[OH^-] \approx 1{,}4 \times 10^{-12}\ \text{mol/L}$ ;
- électroneutralité : $[H_3O^+] = [OH^-] + [CH_3-CHCl-COO^-]$ ; or $[OH^-] \ll [H_3O^+]$, donc $[CH_3-CHCl-COO^-] \approx [H_3O^+] \approx 7{,}1 \times 10^{-3}\ \text{mol/L}$.

La relation d'Henderson : $pH = pK_{a2} + \log\dfrac{[CH_3-CHCl-COO^-]}{[CH_3-CHCl-COOH]}$, d'où $\dfrac{[CH_3-CHCl-COO^-]}{[CH_3-CHCl-COOH]} = 10^{pH - pK_{a2}} = 10^{2{,}15 - 2{,}7} \approx 0{,}28$, soit $[CH_3-CHCl-COOH] = \dfrac{7{,}1 \times 10^{-3}}{0{,}28} \approx 2{,}5 \times 10^{-2}\ \text{mol/L}$.

Conservation de la matière : $C_a = [CH_3-CHCl-COOH] + [CH_3-CHCl-COO^-] \approx 3{,}2 \times 10^{-2}\ \text{mol/L}$.

**2.2.1.** $CH_3-CHCl-COOH + (Na^+ + OH^-) \rightarrow (Na^+ + CH_3-CHCl-COO^-) + H_2O$.

**2.2.2.** À l'équivalence : $C_aV_1 = C_bV_{be} \Rightarrow C_b = \dfrac{C_aV_1}{V_{be}} = \dfrac{3{,}2 \times 10^{-2} \times 12}{20} \approx 1{,}92 \times 10^{-2}\ \text{mol/L}$.

Or $C_b = \dfrac{n}{V}$ et $n = \dfrac{m}{M}$, d'où $m = C_bMV = 1{,}92 \times 10^{-2} \times 40 \times 0{,}5 \approx 0{,}384\ \text{g}$.

**2.3.** L'indicateur coloré le plus adapté est la phénolphtaléine, parce que sa zone de virage (8 - 9,8) contient le pH à l'équivalence (8,7).

**3.1.** Plus le pKa est petit, plus l'acide est fort. Classement sur une échelle de pKa croissante :

| Acide | 2,2-dichloro | 2,3-dichloro | 2-chloro | 3-chloro | propanoïque |
|---|---|---|---|---|---|
| pKa | 1,5 | 2,2 | 2,7 | 4,1 | 4,9 |

**3.2.** La force de l'acide dépend du nombre d'atomes de chlore et de leurs positions par rapport au carbone fonctionnel : l'acide est d'autant plus fort que la molécule contient plus d'atomes de chlore et que ceux-ci sont plus proches du groupe carboxyle.

*Complément BacUp (non officiel).* Avec la valeur imprimée $pK_{a2} = 1{,}5$, on trouverait $[CH_3-CHCl-COOH] = \dfrac{7{,}1 \times 10^{-3}}{10^{0{,}65}} \approx 1{,}6 \times 10^{-3}\ \text{mol/L}$, $C_a \approx 8{,}7 \times 10^{-3}\ \text{mol/L}$, $C_b \approx 5{,}2 \times 10^{-3}\ \text{mol/L}$ et $m \approx 0{,}10\ \text{g}$.
""", AB, "fichier", chapitres=[ORG], note="L'énoncé imprime pKa2 = 1,5, pKa3 = 2,2, pKa4 = 2,7, pKa5 = 2,2 ; le corrigé du recueil prend pKa2 = 2,7, pKa3 = 4,1, pKa4 = 1,5, pKa5 = 2,2 (cohérent avec l'effet inductif) : on suit le recueil et on donne en complément les résultats avec pKa2 = 1,5. Le fichier nomme l'acide propanoïque « acide propénoïque » et l'acide 2,3-dichloropropanoïque « acide 1,3-dichloropropanoïque ».")

_add("bac-c-2003-sn-pc-ex3", r"""
**Exercice 3**

On négligera tout frottement et on prendra $g = 10m/s^2$ . Un pendule simple est constitué par un fil inextensible de masse négligeable et de longueur l = OA= 0,5m, mobile autour d'un axe A passant par son extrémité supérieure O. On fixe à son extrémité A une bille métallique ponctuelle de masse m = 20g. (fig1)

*Figure : fig 1 — pendule OA écarté de la verticale, position d'équilibre $M_0$, référence $E_p = 0$ au niveau de O ; fig 2 — pendule vertical OA, vitesse $\vec{V_0}$ horizontale en A*

**1.** Le pendule est écarté d'un angle α = 60° par rapport à sa position d'équilibre, puis lâché sans vitesse initiale.

Calculer la vitesse, l'énergie cinétique et l'énergie mécanique du système au passage par la position d'équilibre $M_0$ .

**2.** Le pendule étant dans sa position d'équilibre stable, quelle vitesse Vo minimale horizontale faudrait-il communiquer à la bille pour que celle-ci puisse effectuer un tour complet autour du point O. (fig2) (1pt)

**3.** Au passage par la position d'équilibre avec la vitesse calculée à la question 1, la bille considérée comme étant chargée se détache. Elle pénètre en M (fig3) dans un champ électrique uniforme de module $E = 4.10^4 V/m$ régnant entre deux plaques $P_1$ et $P_2$ .

*Figure : fig 3 — pendule vertical de point d'attache O, bille en $M_0$, axes x horizontal et y vertical vers le bas ; plaques horizontales $P_1$ et $P_2$ plus bas, point M à l'entrée*

**3.1.** Déterminer la nature du mouvement de la bille entre Mo et M dans le repère $(M_0, \vec{i}, \vec{j})$ .

**3.2.** Calculer la durée du mouvement de la bille entre $M_0$ et M ainsi que sa vitesse en M. On donne l'ordonnée du point M: $y_M = 20cm$ . (0,5pt)

**3.3.** Quelles sont les caractéristiques de la force électrique $\vec{F}$ s'exerçant sur la bille entre les deux plaques $P_1$ et $P_2$ pour que son mouvement soit rectiligne uniforme. Préciser le signe de $P_1$ et $P_2$ si la bille est chargée négativement. Calculer la valeur de sa charge q.

**3.4.** Déterminer l'équation de la trajectoire de la bille entre $P_1$ et $P_2$ dans le repère $(M_0, \vec{i}, \vec{j})$ .

""", r"""
**1.** Théorème de l'énergie cinétique : $\Delta E_c = \sum W(\vec{F}_{ext}) \Rightarrow \dfrac{1}{2}mV_{M_0}^2 = mg\ell(1 - \cos\alpha)$ (la tension du fil ne travaille pas), d'où $V_{M_0} = \sqrt{2g\ell(1 - \cos\alpha)}$.

Application numérique : $V_{M_0} = \sqrt{2 \times 10 \times 0{,}5 \times 0{,}5} \approx 2{,}24\ \text{m/s}$.

$E_{c\,M_0} = \dfrac{1}{2}mV_{M_0}^2 = 50 \times 10^{-3}\ \text{J}$.

$E_{m\,M_0} = E_{c\,M_0} + E_{p\,M_0}$ or $E_{p\,M_0} = -mg\ell$ (référence au niveau de O), soit $E_{m\,M_0} = E_{c\,M_0} - mg\ell = 0{,}05 - 0{,}1 = -50 \times 10^{-3}\ \text{J}$.

**2.** Soit C le point le plus élevé de la trajectoire. RFD : $\vec{P} + \vec{T}_C = m\vec{a}$ ; on projette sur la normale orientée vers le bas (vers O) : $P + T_C = ma_n$ avec $a_n = \dfrac{V_C^2}{\ell}$, soit $T_C = m\left(\dfrac{V_C^2}{\ell} - g\right)$.

Théorème de l'énergie cinétique entre $M_0$ et C : $\dfrac{1}{2}mV_C^2 - \dfrac{1}{2}mV_0^2 = -2mg\ell \Rightarrow V_C^2 = V_0^2 - 4g\ell$, d'où $T_C = m\left(\dfrac{V_0^2}{\ell} - 5g\right)$.

Le fil doit rester tendu : $T_C \ge 0 \Rightarrow V_0 \ge \sqrt{5g\ell}$, soit $V_{0\,min} = \sqrt{5g\ell} = \sqrt{5 \times 10 \times 0{,}5} = 5\ \text{m/s}$.

**3.1.** Après le détachement, la bille n'est soumise qu'à son poids : $\vec{P} = m\vec{a} \Rightarrow \vec{a} = \vec{g}$.
- Sur $M_0x$ : $a_x = 0 \Rightarrow x = V_{0x}t + x_0$ ; à t = 0, $x_0 = 0$ et $V_{0x} = V_{M_0}$, d'où $x = V_{M_0}t$ (2).
- Sur $M_0y$ : $a_y = g \Rightarrow y = 5t^2 + V_{0y}t + y_0$ ; à t = 0, $y_0 = 0$ et $V_{0y} = 0$, d'où $y = 5t^2$ (3).

De (2) on trouve $t = \dfrac{x}{V_{M_0}}$ ; on remplace t par sa valeur dans (3) : $y = 5\left(\dfrac{x}{V_{M_0}}\right)^2$, soit $y = x^2$. La trajectoire est une parabole.

**3.2.** $y_M = 5t_M^2 \Rightarrow t_M = \sqrt{\dfrac{y_M}{5}} = \sqrt{\dfrac{0{,}2}{5}} = 0{,}2\ \text{s}$.

Calcul de $V_M$ (théorème de l'énergie cinétique) : $\dfrac{1}{2}mV_M^2 - \dfrac{1}{2}mV_{M_0}^2 = mgy_M \Rightarrow V_M = \sqrt{V_{M_0}^2 + 2gy_M} = \sqrt{5 + 4} = 3\ \text{m/s}$.

**3.3.** Pour que le mouvement soit rectiligne uniforme, il faut $\vec{P} + \vec{F_e} = \vec{0}$. Les caractéristiques de $\vec{F_e}$ :
- direction : la verticale ;
- sens : vers le haut ;
- intensité : $F_e = mg = 0{,}2\ \text{N}$.

La bille étant chargée négativement, $\vec{E}$ est dirigé vers le bas : $P_1$ (plaque du haut) est la plaque positive et $P_2$ la plaque négative.

$|q|E = mg \Rightarrow |q| = \dfrac{mg}{E} = \dfrac{0{,}2}{4 \times 10^4} = 5 \times 10^{-6}\ \text{C}$, soit $q = -5 \times 10^{-6}\ \text{C}$.

**3.4.** $\sum\vec{F}_{ext} = \vec{P} + \vec{F_e} = \vec{0} \Rightarrow \vec{a} = \vec{0}$ ; on prend l'origine des dates à l'entrée en M.
- Sur $M_0x$ : $x = V_{Mx}t + x_M$ avec $V_{Mx} = V_{M_0} \approx 2{,}24\ \text{m/s}$ et $x_M = V_{M_0}t_M \approx 0{,}45\ \text{m}$, soit $x = 2{,}24t + 0{,}45$ (2) ;
- sur $M_0y$ : $y = V_{My}t + y_M$ avec $V_{My} = gt_M = 2\ \text{m/s}$ et $y_M = 0{,}2\ \text{m}$, soit $y = 2t + 0{,}2$ (3).

De (2) on trouve $t = \dfrac{x - 0{,}45}{2{,}24}$ ; on remplace dans (3) : $y \approx 0{,}9x - 0{,}2$ (x et y en m). La trajectoire est une droite.
""", MCU, "fichier", chapitres=[CIN], note="Le fichier écrit « P + T = 0 » au lieu de P + Fe = 0 en 3.4.")

_add("bac-c-2003-sn-pc-ex4", r"""
**Exercice 4**

On considère une spire de cuivre ayant la forme d'un triangle ABO équilatéral de côté a =10 cm. On fait suspendre ce triangle par un fil qui permet de le faire déplacer verticalement vers le bas avec une vitesse constante $\vec{V}$ .

A l'instant t = 0, le triangle pénètre par le point O dans un champ magnétique uniforme $\vec{B}$ horizontal et perpendiculaire au plan de la figure (voir fig4).

*Figure : fig4 — triangle ABO pointe en bas suspendu par un fil vertical, zone de champ $\vec{B}$ sortant sous la ligne AB, angle marqué en O*

**1.** Donner l'expression de la surface S de la partie immergée dans le champ magnétique $\vec{B}$ en fonction du temps t de la vitesse V et de l'angle α. (0,75pt)

**2.** Ecrire l'expression du flux magnétique en fonction de V, t, B et α .

**3.** Trouver l'expression de la f.e.m induite en fonction de V, t, B et α . En déduire l'expression de l'intensité i du courant induit si la résistance du circuit est r.

**4.** Lorsque la spire pénètre complètement dans le champ magnétique, on l'immobilise et on fait varier la valeur B du champ magnétique en fonction du temps comme l'indique la courbe suivante:

*Figure : courbe B(T) en fonction de t (ms) en dents de scie entre -0,2 T et 0,2 T ; graduations lues 0 ; 10 ; 30 ; 50 ; 70 ; 90*

*D'après le corrigé :* B vaut $-0{,}2\ T$ à t = 0, $0{,}2\ T$ à t = 20 ms, $-0{,}2\ T$ à t = 40 ms, et ainsi de suite (variations linéaires, période 40 ms).

**4.1.** Donner l'expression de la f. e. m en fonction de α et de dB/dt. (0,75pt)

**4.2.** En déduire l'expression de l'intensité i du courant induit en fonction du temps. Représenter i en fonction du temps. On donne r =2Ω.(1pt)

""", r"""
**1.** α est le demi-angle au sommet O du triangle (α = 30°). À la date t, la partie immergée est un triangle de hauteur $x = Vt$ et de base $2x\tan\alpha$ :
$$S = x^2\tan\alpha \text{ avec } x = Vt \Rightarrow S = V^2t^2\tan\alpha$$

**2.** $\Phi = BS \Rightarrow \Phi = BV^2t^2\tan\alpha$.

**3.** $e = -\dfrac{d\Phi}{dt} \Rightarrow e = -2BV^2t\tan\alpha$, et $i = \dfrac{e}{r} \Rightarrow i = -\dfrac{2BV^2t\tan\alpha}{r}$.

**4.1.** La spire est entièrement dans le champ : $\Phi = BS$ avec $S = (a\cos\alpha)^2\tan\alpha = a^2\sin\alpha\cos\alpha = \dfrac{a^2\sqrt{3}}{4}$ ; or $e = -\dfrac{d\Phi}{dt}$, d'où :
$$e = -a^2\sin\alpha\cos\alpha\,\frac{dB}{dt} = -\frac{a^2\sqrt{3}}{4}\frac{dB}{dt}$$

**4.2.** $i = \dfrac{e}{r} \Rightarrow i = -\dfrac{a^2\sqrt{3}}{4r}\dfrac{dB}{dt}$.

Représentation de i = f(t) :
- Sur $[0 ; 20\ \text{ms}]$ : B = At + C ; pour t = 0, B = −0,2 T, on trouve C = −0,2 ; pour t = 20 ms et B = 0,2 T, on trouve A = 20. D'où B = 20t − 0,2 et $\dfrac{dB}{dt} = 20\ \text{T/s}$.

Application numérique : $i = -\dfrac{10^{-2} \times \sqrt{3}}{4 \times 2} \times 20 \approx -4{,}3 \times 10^{-2}\ \text{A}$.
- Sur $[20 ; 40\ \text{ms}]$ : B = A't + C' ; pour t = 30 ms et B = 0 on trouve $0 = 30 \times 10^{-3}A' + C'$ ; pour t = 20 ms et B = 0,2 T on trouve $0{,}2 = 20 \times 10^{-3}A' + C'$, d'où C' = 0,6 et A' = −20. Et B = −20t + 0,6 ; $\dfrac{dB}{dt} = -20\ \text{T/s}$.

Application numérique : $i \approx 4{,}3 \times 10^{-2}\ \text{A}$.

Le courant est donc alternatif « en créneaux » de période 40 ms : $i = -4{,}3 \times 10^{-2}\ \text{A}$ sur $[0 ; 20\ \text{ms}]$, $[40 ; 60\ \text{ms}]$, $[80 ; 100\ \text{ms}]$ et $i = +4{,}3 \times 10^{-2}\ \text{A}$ sur $[20 ; 40\ \text{ms}]$, $[60 ; 80\ \text{ms}]$.
""", IND, "fichier", note="Le fichier arrondit i à 4.10^-2 A ; (10^-2 x racine(3)/8) x 20 = 4,3.10^-2 A. L'expression de S en fonction de α (a² sin α cos α) est ajoutée à celle du fichier (a² racine(3)/4). Le graphe i(t) est décrit en mots.")

_add("bac-c-2003-sn-pc-ex5", r"""
**Exercice 5**

On dispose d'une source de tension S sinusoïdale de valeur efficace et de fréquence réglables.

**1.** On monte en série aux bornes de la source S réglée à la fréquence N = 50Hz une résistance R = 50 Ω et une bobine b de résistance $r_1$ et d'inductance $L_1$ inconnues On branche un voltmètre respectivement aux bornes de la résistance R, de la bobine b et de la source S (fig 5).

Il indique alors les tensions efficaces : $U_R = 25V$ ; $U_b =$ 20V et U = 39V.

*Figure : fig 5 — circuit série : résistance R, bobine b, source S*

**1.1.** Calculer l'intensité efficace I qui traverse le circuit. (0,5pt)

**1.2.** En utilisant la construction de Fresnel relative au circuit de la figure 5, calculer la résistance interne $r_1$ et l'inductance $L_1$ de la bobine b. (1pt)

**2.** On branche maintenant en série aux bornes de la source S une bobine B de résistance interne r =10 Ω et d'inductance L et un condensateur de capacité C = 5μF (voir fig 6).

Pour la fréquence N = 50Hz, le voltmètre indique la même valeur de la tension efficace aux bornes de la bobine B et aux bornes de la source S.

*Figure : fig 6 — circuit série : bobine B, condensateur C, source S*

**2.1.** Calculer la valeur de l'inductance L de la bobine B. (0,5pt)

**2.2.** Sachant que $u = 40\sqrt{2}\cos100\pi t$ , donner l'expression de l'intensité instantanée i en fonction du temps t. (0,75pt)

**3.** On fait varier maintenant la fréquence aux bornes du circuit précédent et on maintient à ses bornes la tension U = 40V.

**3.1.** Pour quelle valeur $w_0$ de la pulsation w, l'intensité efficace est-elle maximale ?calculer alors sa valeur $I_0$ . (0,5pt)

**3.2.** Exprimer l'intensité efficace I en fonction de $I_0$ , $w_0$ , w et du facteur de qualité Q. Montrer qu'il existe deux pulsations $w_1$ et $w_2$ pour les quelles $I = \frac{I_0}{\sqrt{2}}$ et montrer que $w_1.w_2 = w_0^2$ .

""", r"""
**1.1.** $U_R = RI \Rightarrow I = \dfrac{U_R}{R} = \dfrac{25}{50} = 0{,}5\ \text{A}$.

**1.2.** Construction de Fresnel : les vecteurs $RI$ et $r_1I$ sont colinéaires (en phase avec i), $L_1\omega I$ leur est perpendiculaire, $\vec{U_b}$ est la somme de $r_1I$ et $L_1\omega I$, et $\vec{U}$ celle de $RI$ et $\vec{U_b}$. On en tire :
$$\left(\frac{U_b}{I}\right)^2 = r_1^2 + (L_1\omega)^2 \quad (1) \qquad \left(\frac{U}{I}\right)^2 = (R + r_1)^2 + (L_1\omega)^2 \quad (2)$$
$(2) - (1) \Rightarrow \left(\dfrac{U}{I}\right)^2 - \left(\dfrac{U_b}{I}\right)^2 = (R + r_1)^2 - r_1^2$, d'où :
$$r_1 = \frac{1}{2R}\left[\left(\frac{U}{I}\right)^2 - \left(\frac{U_b}{I}\right)^2 - R^2\right] = \frac{1}{100}\left[78^2 - 40^2 - 50^2\right] \approx 20\ \Omega$$
De la relation (1) on trouve :
$$L_1 = \frac{1}{2\pi N}\sqrt{\left(\frac{U_b}{I}\right)^2 - r_1^2} = \frac{\sqrt{40^2 - 20^2}}{100\pi} \approx 0{,}11\ \text{H}$$

**2.1.** Les tensions efficaces aux bornes de la bobine et de la source sont égales, $U_b = U$, soit $Z_b = Z$ :
$$\sqrt{r^2 + (L\omega)^2} = \sqrt{r^2 + \left(L\omega - \frac{1}{C\omega}\right)^2} \Rightarrow -L\omega = L\omega - \frac{1}{C\omega} \Rightarrow L = \frac{1}{2C\omega^2} \text{ avec } \omega = 2\pi N$$
Application numérique : $L = \dfrac{1}{2 \times 5 \times 10^{-6} \times (100\pi)^2} \approx 1\ \text{H}$.

**2.2.** $i = I_m\cos(\omega t - \varphi)$ où φ est la phase de u par rapport à i.

Comme $\dfrac{1}{C\omega} = 2L\omega$ : $L\omega - \dfrac{1}{C\omega} = -L\omega$, d'où $Z = \sqrt{r^2 + (L\omega)^2} \approx 314\ \Omega$ et $I_m = \dfrac{U_m}{Z} = \dfrac{40\sqrt{2}}{314} \approx 0{,}18\ \text{A}$.

$\tan\varphi = -\dfrac{L\omega}{r} \approx -31{,}4 \Rightarrow \varphi \approx -1{,}54\ \text{rad}$ (circuit capacitif).

D'où $i = 0{,}18\cos(100\pi t + 1{,}54)$ (i en A, t en s).

**3.1.** L'intensité efficace est maximale à la résonance : $L\omega_0 = \dfrac{1}{C\omega_0} \Rightarrow \omega_0 = \dfrac{1}{\sqrt{LC}}$.

Application numérique : $\omega_0 = \dfrac{1}{\sqrt{1 \times 5 \times 10^{-6}}} \approx 447{,}2\ \text{rad/s}$ ; $I_0 = \dfrac{U}{r} = \dfrac{40}{10} = 4\ \text{A}$.

**3.2.** $I = \dfrac{U}{\sqrt{r^2 + \left(L\omega - \dfrac{1}{C\omega}\right)^2}}$ et $I_0 = \dfrac{U}{r}$, d'où $I = \dfrac{rI_0}{\sqrt{r^2 + \left(L\omega - \dfrac{1}{C\omega}\right)^2}}$.

Avec $Q = \dfrac{L\omega_0}{r} = \dfrac{1}{rC\omega_0}$, on a $L = \dfrac{Qr}{\omega_0}$ et $C = \dfrac{1}{Qr\omega_0}$, donc :
$$I = \frac{I_0}{\sqrt{1 + Q^2\left(\dfrac{\omega}{\omega_0} - \dfrac{\omega_0}{\omega}\right)^2}}$$
$I = \dfrac{I_0}{\sqrt{2}} \Leftrightarrow 2r^2 = r^2 + \left(L\omega - \dfrac{1}{C\omega}\right)^2 \Leftrightarrow L\omega - \dfrac{1}{C\omega} = \pm r$.

Les solutions vérifient $LC\omega^2 \pm rC\omega - 1 = 0$, avec $\Delta = (rC)^2 + 4LC > 0$. Les racines positives sont :
$$\omega_1 = \frac{-rC + \sqrt{(rC)^2 + 4LC}}{2LC} \quad ; \quad \omega_2 = \frac{rC + \sqrt{(rC)^2 + 4LC}}{2LC}$$
Il existe donc deux pulsations, et $\omega_1 \cdot \omega_2 = \dfrac{(rC)^2 + 4LC - (rC)^2}{4L^2C^2} = \dfrac{1}{LC}$ ; or $\omega_0 = \dfrac{1}{\sqrt{LC}}$, d'où $\omega_1 \cdot \omega_2 = \omega_0^2$.
""", RLC, "fichier", note="Le fichier donne L1 = 0,25 H ; racine(40² - 20²)/(100π) = 0,11 H. Il donne Im = 0,12 A en divisant la valeur efficace U = 40 V par Z ; Im = 40 racine(2)/314 = 0,18 A. L = 1/(2Cω²) = 1,01 H est arrondi à 1 H comme dans le fichier.")

# ═══════════════════════════ C 2003 — session complémentaire ══════════════════
# Recueil IPN « Corrigé des sujets du baccalauréat 7e C 2002-2012 »
# (PC_C_recueil_2002-2012_corrige.pdf, p. 30-35), sans restriction d'usage →
# corrigés transcrits ; erreurs du fichier corrigées et notées.

_add("bac-c-2003-sc-pc-ex1", r"""
**Exercice 1**

**1.** Ecrire l'équation de la réaction entre l'acide éthanoïque et le butan-2-ol, en utilisant les formules semi-développées. Nommer les produits obtenus. (1pt)

**2.** On mélange 0,2mol de chacun de ces réactifs et on répartit ce mélange de façon égale dans 10 ampoules scellées et portées à 100°C. On retire successivement à différents instants t l'une des ampoules et on la refroidit rapidement.

**2.1.** Pourquoi refroidit-ton l'ampoule retirée ? (0,5pt)

**2.2.** On procède alors au dosage colorimétrique de l'acide restant dans chaque ampoule par une solution de soude concentrée, de concentration $C_b = 1mol/L$ .

**2.2.1.** Etablir la relation liant le nombre de mole $n_A$ de l'acide dans l'ampoule et le nombre de mole $n_E$ du produit organique E formé dans chaque ampoule. En déduire l'expression de $n_E$ en fonction du volume $v_b$ versé à l'équivalence. (1pt)

**2.2.2.** Sachant que le changement de couleur est obtenu quand on verse les volumes de soude $v_b$ suivants:

| t(min) | 0 | 3 | 8 | 28 | 38 | 48 | 68 |
|---|---|---|---|---|---|---|---|
| $v_b(cm^3)$ | 20 | 16 | 13,5 | 8,5 | 7,2 | 6,9 | 6,9 |
| $n_E(mol)$ |  |  |  |  |  |  |  |

*D'après le corrigé :* la tangente à la courbe $n_E = f(t)$ au point d'abscisse $t = 12\ \text{min}$ a pour coefficient directeur $3 \times 10^{-4}\ \text{mol/min}$.

Compléter le tableau et tracer la courbe $n_E = f(t)$ . Calculer la vitesse de formation du produit E à t=12min, ainsi que sa vitesse moyenne de formation entre les instants $t_1 = 3min$ et $t_2 = 48min$ . (1pt)

""", r"""
**1.** $CH_3-COOH + CH_3-CH_2-CHOH-CH_3 \rightleftharpoons CH_3-COO-CH(CH_3)-CH_2-CH_3 + H_2O$

Les produits obtenus sont l'éthanoate de 1-méthylpropyle (ester) et l'eau.

**2.1.** On refroidit les ampoules pour arrêter (bloquer) la réaction : c'est une trempe.

**2.2.1.** À partir de l'équation : $n_{A(disparu)} = n_E$ ; $n_{A(disparu)} = n_0 - n_A$ et $n_A = C_bv_b$ (dosage), d'où $n_E = n_0 - C_bv_b$ avec $n_0 = \dfrac{0{,}2}{10} = 0{,}02\ \text{mol}$ (nombre de moles initial d'acide dans une ampoule).

**2.2.2.** $n_E = 0{,}02 - 1 \times v_b$ ($v_b$ en L) :

| t (min) | 0 | 3 | 8 | 28 | 38 | 48 | 68 |
|---|---|---|---|---|---|---|---|
| $v_b$ (cm³) | 20 | 16 | 13,5 | 8,5 | 7,2 | 6,9 | 6,9 |
| $n_E$ ($10^{-3}$ mol) | 0 | 4 | 6,5 | 11,5 | 12,8 | 13,1 | 13,1 |

La courbe $n_E = f(t)$ croît de plus en plus lentement puis atteint un palier à $13{,}1 \times 10^{-3}\ \text{mol}$ (limite de l'estérification).

Vitesse de formation à t = 12 min : coefficient directeur de la tangente à la courbe en ce point, $V = \left(\dfrac{dn_E}{dt}\right)_{t = 12\ \text{min}} \approx 3 \times 10^{-4}\ \text{mol/min}$.

Vitesse moyenne entre $t_1 = 3\ \text{min}$ et $t_2 = 48\ \text{min}$ :
$$V_m = \frac{n_E(t_2) - n_E(t_1)}{t_2 - t_1} = \frac{(13{,}1 - 4) \times 10^{-3}}{45} \approx 2 \times 10^{-4}\ \text{mol/min}$$
""", CIN, "fichier", chapitres=[ORG], note="Le fichier exprime la vitesse à t = 12 min en mol/L ; c'est une vitesse de formation d'une quantité de matière, en mol/min.")

_add("bac-c-2003-sc-pc-ex2", r"""
**Exercice 2**

**1.** Le pH d'une solution S1 d'hydroxyde de sodium est 12. Combien de moles de soude a-t-on dissout dans un litre d'eau pour préparer cette solution ? (0,5pt)

**2.** L'acide éthanoïque est un acide faible de constante d'acidité $ka = 1,6.10^{-5}$ . La mesure du pH d'une solution $S_2$ de cet acide donne 3,4.

**2.1.** Ecrire l'équation de la réaction de cet acide avec l'eau. Calculer les concentrations des différentes espèces chimiques présentes dans la solution et en déduire la concentration initiale de la solution $S_2$ .

**2.2.** Calculer le coefficient d'ionisation α de cet acide. (0,5pt)

**3.** On mélange le volume $v_1 = 20cm^3$ de la solution $S_1$ avec un volume $v_2 = 40cm^3$ de la solution $S_2$ .

**3.1.** Quel est le pH de ce mélange? Comment appelle-t-on ce genre de solution? Quelle propriété remarquable possède ce mélange ? (1pt)

**3.2.** On ajoute une masse m de soude au mélange précédent le pH dévient alors 4,9

Déterminer la valeur de cette masse si on néglige la variation du volume.

On donne: Na = 23g/mol ; O = 16g/mol ; H = 1g/mol.

""", r"""
**1.** $pH = 14 + \log C_b \Rightarrow C_b = 10^{pH - 14} = 10^{-2}\ \text{mol/L}$ ; $C_b = \dfrac{n_b}{V} \Rightarrow n_b = C_bV = 10^{-2}\ \text{mol}$.

**2.1.** $CH_3-COOH + H_2O \rightleftharpoons CH_3-COO^- + H_3O^+$

Les espèces chimiques dans la solution sont : $H_3O^+$, $H_2O$, $OH^-$, $CH_3-COOH$, $CH_3-COO^-$.

Calcul des concentrations :
- $[H_3O^+] = 10^{-pH} = 10^{-3{,}4} \approx 4 \times 10^{-4}\ \text{mol/L}$ ; $[OH^-] = 2{,}5 \times 10^{-11}\ \text{mol/L}$ ;
- électroneutralité : $[H_3O^+] = [OH^-] + [CH_3-COO^-]$ ; or $[OH^-] \ll [H_3O^+]$, donc $[CH_3-COO^-] \approx [H_3O^+] = 4 \times 10^{-4}\ \text{mol/L}$ ;
- $K_a = \dfrac{[H_3O^+][CH_3-COO^-]}{[CH_3-COOH]} \Rightarrow [CH_3-COOH] = \dfrac{[H_3O^+][CH_3-COO^-]}{K_a} = \dfrac{(4 \times 10^{-4})^2}{1{,}6 \times 10^{-5}} = 10^{-2}\ \text{mol/L}$.

Conservation de la matière : $C_a = [CH_3-COOH] + [CH_3-COO^-] = 1{,}04 \times 10^{-2}\ \text{mol/L}$.

**2.2.** $\alpha = \dfrac{[CH_3-COO^-]}{C_a} = \dfrac{4 \times 10^{-4}}{1{,}04 \times 10^{-2}} \approx 3{,}8\ \%$.

**3.1.** $n_b = C_bv_1 = 10^{-2} \times 20 \times 10^{-3} = 2 \times 10^{-4}\ \text{mol}$ et $n_a = C_av_2 = 1{,}04 \times 10^{-2} \times 40 \times 10^{-3} \approx 4 \times 10^{-4}\ \text{mol}$.

Comme $C_b \approx C_a$ et $v_2 = 2v_1$ : $n_b = \dfrac{n_a}{2}$ (demi-équivalence). La solution est une solution tampon : $pH = pK_a = -\log K_a \approx 4{,}8$.

Le pH de cette solution reste sensiblement constant lorsqu'on lui ajoute une petite quantité d'acide fort ou de base forte, et lors d'une dilution modérée.

**3.2.** Les espèces chimiques dans la solution : $Na^+$, $H_3O^+$, $H_2O$, $OH^-$, $CH_3-COOH$, $CH_3-COO^-$.
- $pH = 4{,}9 \Rightarrow [H_3O^+] \approx 1{,}26 \times 10^{-5}\ \text{mol/L}$ et $[OH^-] \approx 7{,}9 \times 10^{-10}\ \text{mol/L}$ ;
- $pH = pK_a + \log\dfrac{[CH_3-COO^-]}{[CH_3-COOH]} \Rightarrow \dfrac{[CH_3-COO^-]}{[CH_3-COOH]} = 10^{pH - pK_a} \approx 1{,}27$ ;
- conservation de la matière : $\dfrac{C_av_2}{v_1 + v_2} = [CH_3-COO^-] + [CH_3-COOH] \approx 6{,}9 \times 10^{-3}\ \text{mol/L}$.

On remplace $[CH_3-COO^-]$ par son expression en fonction de $[CH_3-COOH]$ : $[CH_3-COOH] \times 2{,}27 \approx 6{,}9 \times 10^{-3}$, d'où $[CH_3-COOH] \approx 3{,}05 \times 10^{-3}\ \text{mol/L}$ et $[CH_3-COO^-] \approx 3{,}88 \times 10^{-3}\ \text{mol/L}$.

Électroneutralité : $[Na^+] + [H_3O^+] = [OH^-] + [CH_3-COO^-]$ ; or $[OH^-] \ll [H_3O^+]$, donc $[Na^+] = [CH_3-COO^-] - [H_3O^+] \approx 3{,}87 \times 10^{-3}\ \text{mol/L}$.

$[Na^+] = \dfrac{n}{v_1 + v_2} \Rightarrow n = [Na^+](v_1 + v_2) \approx 3{,}87 \times 10^{-3} \times 0{,}06 \approx 2{,}32 \times 10^{-4}\ \text{mol}$ (soude totale).

La soude apportée par $S_1$ : $n_0 = C_bv_1 = 2 \times 10^{-4}\ \text{mol}$.

Masse m ajoutée : $m = (n - n_0) \times M_{NaOH} \approx 0{,}32 \times 10^{-4} \times 40 \approx 1{,}3 \times 10^{-3}\ \text{g}$.
""", AB, "fichier", note="Le fichier calcule mT = 9,2.10^-3 g et m0 = 8.10^-3 g puis écrit m = mT - m0 = 8.10^-3 g ; la différence vaut 1,3.10^-3 g. Il écrit aussi ces masses en mol/L.")

_add("bac-c-2003-sc-pc-ex3", r"""
**Exercice 3**

On considère un plateau P de masse m = 500g fixée à l'extrémité supérieure d'un ressort constamment vertical de raideur K=50N/m et dont l'autre extrémité est fixée au sol(voir fig1).

*Figure : fig1 — plateau P sur un ressort vertical fixé au sol ; Fig.2 — axe z vertical vers le haut, solide S à la hauteur h au-dessus du plateau, référence $E_{pp} = 0$ au niveau du plateau*

**1.** Préciser l'état du ressort quand le système est à l'équilibre.

**2.** On tire le plateau vers le bas de 2 cm et on l'abandonne avec vitesse initiale $v_0 = 0,2m/s$ . Déterminer l'équation différentielle du mouvement du plateau et en déduire l'équation horaire de son mouvement.

**3.** On immobilise le plateau à nouveau. A partir d'une hauteur h au-dessus du plateau on laisse tomber un solide S de masse M = 1kg sans vitesse initiale. Le solide arrive sur le plateau et s'y encastre (voir fig 2)

**3.1.** Déterminer la vitesse du solide S juste avant le choc si h=10cm.

**3.2.** Donner l'expression de l'énergie mécanique du système (plateau, solide S, ressort, terre) quand le solide est à une position z quelconque.

**3.3.** Ce système étant conservatif ; calculer alors la valeur de son énergie mécanique totale si la vitesse juste après le choc est v = 0,94 m/s.

**3.4.** Déduire de ce qui précède les positions limites atteintes par le plateau.

**3.5.** Déterminer pour une position quelconque z l'accélération de ce système.

""", r"""
**1.** Les forces appliquées au plateau à l'équilibre sont son poids $\vec{P}$ et la force $\vec{T_0}$ exercée par le ressort. La condition d'équilibre : $\vec{P} + \vec{T_0} = \vec{0} \Rightarrow T_0 = K\Delta\ell_0 = mg$, d'où :
$$\Delta\ell_0 = \frac{mg}{K} = \frac{0{,}5 \times 10}{50} = 0{,}1\ \text{m}$$
Le ressort, placé sous le plateau, est comprimé de 10 cm.

**2.** Étude du mouvement : les forces appliquées sont $\vec{P}$ et $\vec{T}$ ; $\sum\vec{F}_{ext} = m\vec{a} \Rightarrow \vec{P} + \vec{T} = m\vec{a}$ (1).

On repère le plateau par son abscisse Z sur un axe vertical orienté vers le bas, d'origine la position d'équilibre. La projection de (1) donne $P - T = ma$ avec $T = K(\Delta\ell_0 + Z)$ ; en tenant compte de la condition d'équilibre, on trouve :
$$\ddot{Z} + \frac{K}{m}Z = 0$$
Le mouvement est rectiligne sinusoïdal de pulsation $\omega = \sqrt{\dfrac{K}{m}} = 10\ \text{rad/s}$ et d'équation $Z = Z_m\cos(\omega t + \varphi)$.

À t = 0 : $Z_0 = 2 \times 10^{-2}\ \text{m}$ et $V_0 = -0{,}2\ \text{m/s}$ (vitesse dirigée vers le haut). $Z_0 = Z_m\cos\varphi$ et $V_0 = -\omega Z_m\sin\varphi \Rightarrow \tan\varphi = \dfrac{-V_0}{Z_0\omega} = 1$, soit $\varphi = \dfrac{\pi}{4}\ \text{rad}$, et $Z_m = \dfrac{Z_0}{\cos\varphi} = 2\sqrt{2} \times 10^{-2}\ \text{m}$.

D'où l'équation : $Z = 2\sqrt{2} \times 10^{-2}\cos\left(10t + \dfrac{\pi}{4}\right)$ (Z en m, t en s).

**3.1.** En appliquant le théorème de l'énergie cinétique au solide S : $\dfrac{1}{2}MV^2 = Mgh \Rightarrow V = \sqrt{2gh} = \sqrt{2 \times 10 \times 0{,}1} \approx 1{,}4\ \text{m/s}$.

**3.2.** On repère le plateau par sa cote z sur l'axe vertical ascendant de la figure 2, d'origine la position du plateau au moment du choc ($E_{pp} = 0$ en z = 0) ; en cette position le ressort est comprimé de $\Delta\ell_0$. L'énergie mécanique du système :
$$E_m = \frac{1}{2}(m + M)\dot{z}^2 + \frac{1}{2}K(\Delta\ell_0 - z)^2 + (m + M)gz$$

**3.3.** Le système est conservatif : $E_m = E_{m0}$, valeur juste après le choc (z = 0, v = 0,94 m/s) :
$$E_m = \frac{1}{2}(m + M)v^2 + \frac{1}{2}K\Delta\ell_0^2 = \frac{1}{2} \times 1{,}5 \times 0{,}94^2 + \frac{1}{2} \times 50 \times 0{,}1^2 \approx 0{,}91\ \text{J}$$

**3.4.** Aux positions limites, $\dot{z} = 0$ : $\dfrac{1}{2}K(\Delta\ell_0 - z)^2 + (m + M)gz = E_m$.

Application numérique : $25(0{,}1 - z)^2 + 15z = 0{,}91 \Leftrightarrow 25z^2 + 10z - 0{,}66 = 0$, d'où $z_1 \approx 0{,}058\ \text{m}$ et $z_2 \approx -0{,}458\ \text{m}$.

Le plateau oscille entre 5,8 cm au-dessus et 45,8 cm au-dessous de sa position au moment du choc.

**3.5.** RFD : $(m + M)\ddot{z} = -(m + M)g + K(\Delta\ell_0 - z)$, d'où :
$$a = -\frac{K}{m + M}\left(z + 0{,}2\right) \approx -33{,}3(z + 0{,}2) \quad (a \text{ en m/s}^2,\ z \text{ en m})$$
La nouvelle position d'équilibre est z = −0,2 m : en posant $Z' = z + 0{,}2$, on retrouve $a = -\dfrac{K}{m + M}Z'$.
""", OSC, "fichier", chapitres=[CIN], note="L'énoncé ne donne pas g ; le corrigé prend g = 10 m/s². L'énoncé ne précise pas le sens de v0 ; comme le fichier, on la prend vers le haut. Le fichier mélange l'axe descendant de la question 2 et l'axe ascendant de la figure 2 en 3.2-3.4 et trouve 25Zm² - 14,5Zm - 0,65 = 0, Zm = 0,62 m et -0,042 m ; avec l'axe ascendant de la figure 2, 25z² + 10z - 0,66 = 0 donne 0,058 m et -0,458 m (vérifié par l'amplitude autour de la nouvelle position d'équilibre z = -0,2 m).")

_add("bac-c-2003-sc-pc-ex4", r"""
**Exercice 4**

Dans cet exercice le mouvement des ions se fait dans le vide et on néglige leur poids devant celui des Autres forces. On utilise le spectrographe de masse de la fig 3 pour séparer les isotopes $^{79}Br$ et $^{81}Br$

**1.** Les atomes sont d'abord ionisés dans la chambre d'ionisation 1. Les ions formés portent alors la même charge q = -e et sortent de cette chambre en un point $O_1$ avec une vitesse de valeur négligeable. Puis ils sont accélérés dans la chambre d'accélération 2 par la tension $U = V_{P1} - V_{P2}$ appliquée entre les deux plaques $P_1$ et $P_2$ et arrivent en $O_2$ avec des vitesses de même direction et de même sens mais ayant des valeurs différentes.

*Figure : Fig3 — chambre 1 (sortie $O_1$), plaques $P_1$ et $P_2$ (chambre 2, sortie $O_2$), filtre de vitesse (chambre 3, champs $\vec{E}$ et $\vec{B}$, sortie O), chambre 4 de déviation avec les trajectoires vers $A_1$ et $A_2$*

Afin de sélectionner une seule vitesse $\vec{V_0}$ en O, on impose aux ions, dans le filtre de vitesse (chambre 3) un champ magnétique $\vec{B}$ et un champ électrique $\vec{E}$ comme l'indique la figure 3

**1.1.** Montrer que l'énergie cinétique est la même pour touts les ions en $O_2$ .

**1.2.** Déterminer le sens de $\vec{E}$ pour que la force $\vec{Fe}$ , électrique, soit opposée à la force magnétique $\vec{Fm}$ .

Montrer que la vitesse $V_0$ au point O est indépendante de la charge électrique q.

Calculer $V_0$ si $E = 2.10^3 v/m$ et B = 0,05T.

**2.** Les ions ainsi sélectionnés arrivent théoriquement avec la vitesse $\vec{V_0}$ dans la chambre 4 de déviation où ils sont soumis uniquement au champ magnétique précédent.

**2.1.** Préciser le sens du vecteur $\vec{B}$ pour que les ions parviennent en $A_1$ et $A_2$ ;

**2.2.** Montrer que le mouvement des ions dans cette chambre est circulaire et uniforme. En déduire l'expression des rayons $R_1$ et$R_2$ des trajectoires en fonction de e, $V_0$ , B et $m_1$ ou $m_2$ .

**2.3.** Calculer la distance entre les points $A_1$ et $A_2$ . On précisera à quel ion correspond chaque point. (0,75 pt)

On donne : $e = 1,6.10^{-19}C$ ; $m_p = m_n = 1,6.10^{-27}kg$

""", r"""
**1.1.** Théorème de l'énergie cinétique entre $O_1$ et $O_2$ : $\Delta E_c = qU \Rightarrow E_{c\,O_2} - E_{c\,O_1} = qU$ avec $E_{c\,O_1} \approx 0$, donc $E_{c\,O_2} = qU = -eU$. Tous les ions ont la même charge : l'énergie cinétique est la même pour tous les ions au point $O_2$.

**1.2.** D'après la figure, la force magnétique $\vec{F_m}$ est verticale et ascendante ; la force électrique $\vec{F_e}$ doit lui être opposée, donc dirigée vers le bas. Comme $q < 0$, $\vec{E}$ est dirigé vers le haut.

Le mouvement des ions est rectiligne uniforme si $F_e = F_m \Rightarrow eE = eV_0B \Rightarrow V_0 = \dfrac{E}{B}$, indépendante de la charge q.

Application numérique : $V_0 = \dfrac{2 \times 10^3}{0{,}05} = 4 \times 10^4\ \text{m/s}$.

**2.1.** $\vec{B}$ est sortant (perpendiculaire au plan de la figure, vers l'avant).

**2.2.** $\sum\vec{F}_{ext} = m\vec{a} \Rightarrow \vec{F_m} = m\vec{a} \Rightarrow \vec{a} = \dfrac{\vec{F_m}}{m}$ (1).
- La projection de (1) sur la tangente donne : $a_t = 0 \Rightarrow \dfrac{dV}{dt} = 0$ : $V = V_0$, le mouvement est uniforme.
- La projection de (1) sur la normale donne : $a_n = \dfrac{F_m}{m} = \dfrac{eV_0B}{m}$ et $a_n = \dfrac{V_0^2}{R}$, donc $R = \dfrac{mV_0}{eB} = \text{cte}$ : la trajectoire est circulaire.

$R_1 = \dfrac{m_1V_0}{eB}$ et $R_2 = \dfrac{m_2V_0}{eB}$.

**2.3.** $A_1A_2 = 2(R_2 - R_1) = \dfrac{2V_0}{eB}(m_2 - m_1)$ avec $m_2 - m_1 = 2m_p = 3{,}2 \times 10^{-27}\ \text{kg}$ :
$$A_1A_2 = \frac{2 \times 4 \times 10^4 \times 3{,}2 \times 10^{-27}}{1{,}6 \times 10^{-19} \times 0{,}05} = 3{,}2 \times 10^{-2}\ \text{m} = 3{,}2\ \text{cm}$$
Le rayon est proportionnel à la masse : le point le plus proche de O ($A_1$) correspond à l'ion $^{79}Br^-$ et le plus éloigné ($A_2$) à l'ion $^{81}Br^-$.
""", MCU, "fichier", note="Le fichier trouve A1A2 = 3,34 cm ; avec m2 - m1 = 2 x 1,6.10^-27 kg, 2V0(m2 - m1)/(eB) = 3,2 cm. Les sens de E et B sont ceux que le fichier lit sur la figure 3.")

_add("bac-c-2003-sc-pc-ex5", r"""
**Exercice 5**

Une corde sans raideur parfaitement élastique est attachée par son extrémité A à un diapason D animé d'un mouvement sinusoïdal transversal de fréquence N=100Hz et d'amplitude a = 1mm. La corde est tendue à l'aide d'un poids immergé dans l'eau pour éviter tout phénomène de réflexion. La célérité des ondes est V = 20m/s.

**1.** L'origine des abscisses étant l'extrémité A de la corde, l'origine des temps étant prise quand A passe par sa position d'équilibre avec une vitesse positive. Donner l'expression de l'élongation y d'un point M de la corde d'abscisse x à l'instant t en fonction de a, N, t, x et de la longueur d'onde λ.

Calculer les élongations y1 et y2 du point M d'abscisse x = 15cm respectivement aux instants : $t_1 = 0,01s$ et $t_2 = 0,015s$ . (1pt)

**2.** On éclaire la corde en lumière stroboscopique :

**2.1.** Quelles sont les valeurs de la fréquence Ne des éclairs si l'on veut observer une corde apparemment immobile ? On précise que Ne > 20Hz. (1pt)

**2.2.** Décrire ce que l'on observe lorsque Ne = 99hz. On donnera le sens du mouvement apparent ainsi que la valeur de sa vitesse va. (1pt)

**3.** On remplace la corde précédente par une fourche. Les deux points $O_1$ et $O_2$ de la fourche distantes de d = 12cm trempent légèrement à la surface de l'eau.

Etablir l'équation du mouvement d'un point M situé à $d_1$ de $O_1$ et de $d_2$ de $O_2$ si on considère que: $y_{O_1} = y_{O_2} = a\cos\omega t$ .

Déterminer le nombre de points immobiles sachant que la célérité de propagation des ondes dans l'eau est V = 10m/s. (1pt)

""", r"""
**1.** $y_A = a\cos(2\pi Nt + \varphi)$ ; à t = 0, $y_A = 0$ et $V_A > 0 \Rightarrow \cos\varphi = 0$ et $\sin\varphi < 0 \Rightarrow \varphi = -\dfrac{\pi}{2}\ \text{rad}$.

$y_A = a\cos\left(2\pi Nt - \dfrac{\pi}{2}\right)$ ; $y_M(t) = y_A(t - \theta)$ avec $\theta = \dfrac{x}{V}$, d'où :
$$y_M = a\cos\left(2\pi Nt - \frac{2\pi x}{\lambda} - \frac{\pi}{2}\right) \text{ pour } t \ge \theta$$
avec $\lambda = \dfrac{V}{N} = \dfrac{20}{100} = 0{,}2\ \text{m}$.

Pour x = 0,15 m : $y_M = 10^{-3}\cos(200\pi t - 2\pi) = 10^{-3}\cos(200\pi t)$ (pour $t \ge 7{,}5 \times 10^{-3}\ \text{s}$).
- $t_1 = 0{,}01\ \text{s}$ : $y_1 = 10^{-3}\ \text{m}$ ;
- $t_2 = 0{,}015\ \text{s}$ : $y_2 = -10^{-3}\ \text{m}$.

**2.1.** Pour avoir une corde apparemment immobile : $N_e = \dfrac{N}{k}$ (k entier) et $N_e > 20\ \text{Hz} \Rightarrow \dfrac{N}{k} > 20 \Rightarrow k < \dfrac{N}{20} = 5$, donc $k \in \{1 ; 2 ; 3 ; 4\}$.

Les valeurs de $N_e$ sont : 100 Hz ; 50 Hz ; 33,3 Hz ; 25 Hz.

**2.2.** $N_e = 99\ \text{Hz}$ est légèrement inférieure à N : on observe un mouvement apparent ralenti, dans le sens direct (sens réel de propagation), de fréquence apparente $N - N_e = 1\ \text{Hz}$.

La vitesse apparente : $v_a = \lambda(N - N_e) = 0{,}2 \times 1 = 0{,}2\ \text{m/s}$.

**3.** $y_1 = a\cos\left(\omega t - \dfrac{2\pi d_1}{\lambda}\right)$ et $y_2 = a\cos\left(\omega t - \dfrac{2\pi d_2}{\lambda}\right)$ ; $y_M = y_1 + y_2$, soit :
$$y_M = 2a\cos\left(\frac{\pi(d_2 - d_1)}{\lambda}\right)\cos\left(2\pi Nt - \frac{\pi(d_2 + d_1)}{\lambda}\right)$$
Aux points immobiles, l'amplitude est nulle : $2a\cos\left(\dfrac{\pi(d_2 - d_1)}{\lambda}\right) = 0 \Rightarrow d_2 - d_1 = (2k + 1)\dfrac{\lambda}{2}$.

Entre $O_1$ et $O_2$ : $-d \le d_2 - d_1 \le d \Rightarrow -d \le (2k + 1)\dfrac{\lambda}{2} \le d \Rightarrow -\dfrac{d}{\lambda} - \dfrac{1}{2} \le k \le \dfrac{d}{\lambda} - \dfrac{1}{2}$.

Calcul de λ : $\lambda = \dfrac{V}{N} = \dfrac{10}{100} = 0{,}1\ \text{m}$, donc $-1{,}7 \le k \le 0{,}7$, soit k = −1 ou k = 0 : il y a deux points immobiles sur le segment $O_1O_2$ (deux lignes d'amplitude nulle à la surface de l'eau).
""", OND, "fichier", note="Le fichier prend pour la fourche la fréquence N = 100 Hz du diapason, que l'énoncé ne redonne pas. Il écrit « aux points d'amplitudes maximales » pour la condition d'amplitude nulle.")

CHECKS = {
    "bac-c-2003-sn-pc-ex1": [
        "close(-2 + 8, 3*2) and close(3*10 + 8, 14 + 3*8) and close(7 + 3, 7 + 3)",
    ],
    "bac-c-2003-sn-pc-ex2": [
        "abs(N(10**(-Rational(215, 100))) - Rational(71, 10)*10**-3) < 10**-4 and abs(N(10**(Rational(215, 100) - Rational(27, 10))) - Rational(28, 100)) < 0.005 and abs(N(10**(-Rational(215, 100))*(1 + 10**(Rational(27, 10) - Rational(215, 100)))) - Rational(32, 10)*10**-2) < 10**-3",
        "close(Rational(32, 10)*10**-2*12/20, Rational(192, 100)*10**-2) and close(Rational(192, 100)*10**-2*40*Rational(5, 10), Rational(384, 1000)) and abs(N(10**(-Rational(215, 100))*(1 + 10**(Rational(15, 10) - Rational(215, 100)))) - Rational(87, 10)*10**-3) < 10**-4",
    ],
    "bac-c-2003-sn-pc-ex3": [
        "abs(N(sqrt(2*10*Rational(5, 10)*Rational(1, 2))) - Rational(224, 100)) < 0.005 and close(Rational(1, 2)*Rational(2, 100)*5, Rational(5, 100)) and close(Rational(5, 100) - Rational(2, 100)*10*Rational(5, 10), -Rational(5, 100)) and close(sqrt(5*10*Rational(5, 10)), 5)",
        "close(sqrt(Rational(2, 10)/5), Rational(2, 10)) and close(sqrt(5 + 2*10*Rational(2, 10)), 3) and close(Rational(2, 100)*10/(4*10**4), 5*10**-6) and abs(N(sqrt(5)*Rational(2, 10)) - Rational(45, 100)) < 0.005 and abs(N(2/sqrt(5)) - Rational(9, 10)) < 0.01",
    ],
    "bac-c-2003-sn-pc-ex4": [
        "close((Rational(1, 10)*cos(pi/6))**2*tan(pi/6), Rational(1, 100)*sqrt(3)/4) and close((Rational(2, 10) + Rational(2, 10))/(20*10**-3), 20) and abs(N(Rational(1, 100)*sqrt(3)/(4*2)*20) - Rational(43, 1000)) < 5*10**-4",
    ],
    "bac-c-2003-sn-pc-ex5": [
        "close(Rational(25, 50), Rational(1, 2)) and abs(N(((39/Rational(1, 2))**2 - (20/Rational(1, 2))**2 - 50**2)/100) - 20) < 0.2 and abs(N(sqrt(40**2 - 20**2)/(100*pi)) - Rational(11, 100)) < 0.002",
        "abs(N(1/(2*5*10**-6*(100*pi)**2)) - 1) < 0.02 and abs(N(40*sqrt(2)/sqrt(100 + (100*pi)**2)) - Rational(18, 100)) < 0.002 and abs(N(atan(-100*pi/10)) + Rational(154, 100)) < 0.005 and abs(N(1/sqrt(5*10**-6)) - Rational(4472, 10)) < 0.05 and close(40/10, 4)",
    ],
    "bac-c-2003-sc-pc-ex1": [
        "close(Rational(2, 10)/10, Rational(2, 100)) and close(Rational(2, 100) - 16*10**-3, 4*10**-3) and close(Rational(2, 100) - Rational(135, 10)*10**-3, Rational(65, 10)*10**-3) and close(Rational(2, 100) - Rational(69, 10)*10**-3, Rational(131, 10)*10**-3)",
        "abs(N((Rational(131, 10) - 4)*10**-3/45) - 2*10**-4) < 10**-5 and close(Rational(2, 100) - Rational(72, 10)*10**-3, Rational(128, 10)*10**-3)",
    ],
    "bac-c-2003-sc-pc-ex2": [
        "close(10**(12 - 14), 10**-2) and abs(N(10**(-Rational(34, 10))) - 4*10**-4) < 10**-5 and close((4*10**-4)**2/(Rational(16, 10)*10**-5), 10**-2) and abs(N(4*10**-4/(Rational(104, 100)*10**-2)) - Rational(38, 1000)) < 0.001 and abs(N(-log(Rational(16, 10)*10**-5, 10)) - Rational(48, 10)) < 0.01",
        "abs(N(Rational(104, 100)*10**-2*40/60) - Rational(69, 10)*10**-3) < 10**-4 and abs(N(10**(Rational(49, 10) + log(Rational(16, 10)*10**-5, 10))) - Rational(127, 100)) < 0.01 and abs(N((Rational(104, 100)*10**-2*40/60*(1 - 1/(1 + 10**(Rational(49, 10) + log(Rational(16, 10)*10**-5, 10)))) - 10**(-Rational(49, 10)))*Rational(6, 100)*40 - 2*10**-4*40) - Rational(13, 10)*10**-3) < 10**-4",
    ],
    "bac-c-2003-sc-pc-ex3": [
        "close(Rational(5, 10)*10/50, Rational(1, 10)) and close(sqrt(50/Rational(5, 10)), 10) and close(Rational(2, 10)/(2*10**-2*10), 1) and close(2*10**-2/cos(pi/4), 2*sqrt(2)*10**-2)",
        "abs(N(sqrt(2*10*Rational(1, 10))) - Rational(14, 10)) < 0.02 and abs(N(Rational(1, 2)*Rational(15, 10)*Rational(94, 100)**2 + Rational(1, 2)*50*Rational(1, 100)) - Rational(91, 100)) < 0.005 and abs(N((-10 + sqrt(100 + 100*(Rational(91, 100) - Rational(25, 100))))/50) - Rational(58, 1000)) < 0.002 and abs(N((-10 - sqrt(100 + 100*(Rational(91, 100) - Rational(25, 100))))/50) + Rational(458, 1000)) < 0.002",
    ],
    "bac-c-2003-sc-pc-ex4": [
        "close(2*10**3/Rational(5, 100), 4*10**4) and close(2*4*10**4*2*Rational(16, 10)*10**-27/(Rational(16, 10)*10**-19*Rational(5, 100)), Rational(32, 1000))",
    ],
    "bac-c-2003-sc-pc-ex5": [
        "close(20/100*Rational(1, 1), Rational(2, 10)) and close(cos(200*pi*Rational(1, 100)), 1) and close(cos(200*pi*Rational(15, 1000)), -1) and close(cos(-2*pi*Rational(15, 100)/Rational(2, 10) - pi/2), 1)",
        "close(Rational(2, 10)*(100 - 99), Rational(2, 10)) and close(Rational(12, 100)/Rational(1, 10) - Rational(1, 2), Rational(7, 10)) and close(-Rational(12, 100)/Rational(1, 10) - Rational(1, 2), -Rational(17, 10))",
    ],
}
