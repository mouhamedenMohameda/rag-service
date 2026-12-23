"""Physique-chimie — corrigés des épreuves de 2021 dont l'énoncé est vérifié
dans content/pc_sujets (le corrigé remplace alors le renvoi « tombé au bac »).

Sources : les énoncés viennent tels quels de content/pc_sujets/PC_<série>_2021_<session>.md
(vérifiés contre le PDF du sujet) ; les corrigés sont transcrits du fichier
PC_<série>_2021_<session>_corrige.pdf servi par le site (corrigé d'enseignant,
pas un barème du ministère).

Règles :
- le corrigé du fichier est transcrit, sans réécriture ;
- une partie absente du fichier est rédigée par BacUp selon les habitudes des
  correcteurs mauritaniens et marquée « *Complément BacUp (non officiel).* » ;
- une erreur du fichier est corrigée dans le texte, signalée sur place
  (« *Rectification BacUp* ») et décrite dans ``note`` ;
- chaque application numérique est refaite dans CHECKS (fin de fichier).

Chargement (après simulation) :
    python scripts/load_enonces.py pc_corriges_2021 --apply
    python scripts/load_corrections.py pc_corriges_2021 --apply
"""

from pc_chapitres import AB, CIN, IND, LAP, ORG  # noqa: E402,F401

ENONCES: dict[str, dict] = {}
CORRECTIONS: dict[str, dict] = {}
COMPLEMENT = "*Complément BacUp (non officiel).*"


def _add(eid: str, enonce: str, correction: str, chapitre: str, chapitres=None, note: str = "") -> None:
    note = ("Corrigé transcrit du fichier corrigé servi par le site, calculs vérifiés. " + note).strip()
    ENONCES[eid] = {"chapitre": chapitre, "chapitres": list(chapitres or []), "enonce": enonce.strip() + "\n",
                    "note": note, "replace_ocr": True}
    CORRECTIONS[eid] = {"enonce": enonce.strip() + "\n", "correction": correction.strip() + "\n", "note": note}


# ═══════════════════════════════ D 2021 — session normale ═════════════════════
# Corrigé : PC_D_2021_sn_corrige.pdf (pages 3 à 5, « Prof : El Mokhtar Abdellahi MAHMATT »).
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
**1.1.** Deux facteurs cinétiques avec leur influence sur l'évolution d'une réaction chimique :
- La concentration : la vitesse d'évolution d'une réaction chimique croît avec la concentration initiale de ses réactifs.
- La température : en général, la vitesse d'évolution d'une réaction chimique croît avec la température. Une réaction est donc d'autant plus rapide que la température est plus élevée.

**1.2.** La vitesse d'une réaction chimique diminue au cours du temps à cause de la diminution de la concentration des réactifs.

**2.1.** Les demi-équations et l'équation bilan de cette réaction :
$$S_2O_8^{2-} + 2e^- = 2SO_4^{2-}$$
$$2I^- = I_2 + 2e^-$$
$$S_2O_8^{2-} + 2I^- \rightarrow 2SO_4^{2-} + I_2$$

**2.2.** La vitesse instantanée de disparition de l'ion peroxodisulfate à $t = 75\ \text{s}$ (pente de la tangente à la courbe (b)) :
$$V_d(t) = -\frac{d[S_2O_8^{2-}]}{dt} = -\frac{(1{,}25 - 8) \times 10^{-3}}{150} = 4{,}5 \times 10^{-5}\ \text{mol/L.s}$$
*Rectification BacUp : le fichier écrit $4{,}5 \times 10^{-3}\ \text{mol/L.s}$ ; le quotient $6{,}75 \times 10^{-3} / 150$ vaut $4{,}5 \times 10^{-5}$.*

Déduction de la vitesse de formation de l'ion $SO_4^{2-}$ à $t = 75\ \text{s}$ :
$$\frac{V_d(S_2O_8^{2-})}{1} = \frac{V_f(SO_4^{2-})}{2} \Rightarrow V_f(SO_4^{2-}) = 2 \times V_d(S_2O_8^{2-}) = 2 \times 4{,}5 \times 10^{-5} = 9 \times 10^{-5}\ \text{mol/L.s}$$
*Rectification BacUp : le fichier écrit $9 \times 10^{-3}$, suite de l'erreur précédente.*

**2.3.** Identification des courbes : comme $\theta_2 = 30\ °C$ (température plus élevée, réaction plus rapide), la courbe (a) correspond à l'expérience n°2 et, par la suite, la courbe (b) correspond à l'expérience n°1.

**2.4.** Les mesures nécessaires à l'établissement de ces courbes ont été effectuées après avoir plongé l'échantillon à doser dans l'eau glacée pour bloquer la réaction.

**2.5.** La composition du mélange à $t = 25\ \text{s}$ (courbe (a)) : on lit $[S_2O_8^{2-}]_r = 6 \times 10^{-3}\ \text{mol/L}$.
$$[S_2O_8^{2-}]_d = [S_2O_8^{2-}]_0 - [S_2O_8^{2-}]_r = 10^{-2} - 6 \times 10^{-3} = 4 \times 10^{-3}\ \text{mol/L}$$
$$[I^-]_d = 2 \times [S_2O_8^{2-}]_d = 2 \times 4 \times 10^{-3} = 8 \times 10^{-3}\ \text{mol/L}$$
$$[I^-]_r = [I^-]_0 - [I^-]_d = 4 \times 10^{-2} - 8 \times 10^{-3} = 32 \times 10^{-3}\ \text{mol/L}$$
$$[SO_4^{2-}]_f = 2 \times [S_2O_8^{2-}]_d = 2 \times 4 \times 10^{-3} = 8 \times 10^{-3}\ \text{mol/L}$$
$$[I_2]_f = [S_2O_8^{2-}]_d = 4 \times 10^{-3}\ \text{mol/L}$$
""", CIN, note="Le fichier corrigé donne 4,5.10^-3 et 9.10^-3 mol/L.s en 2.2 ; le calcul qu'il pose donne 4,5.10^-5 et 9.10^-5 : valeurs rectifiées et signalées dans le texte.")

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
**1.** Les noms systématiques des composés ainsi que leurs fonctions :
- ① $CH_3-CH(OH)-CH_3$ : propan-2-ol (alcool secondaire) ;
- ② $CH_3-CH_2-CH_2-CHO$ : butanal (aldéhyde) ;
- ③ $CH_3-CO-CH_2-CH_3$ : butanone (cétone) ;
- ④ $CH_3-COOH$ : acide éthanoïque (acide carboxylique).

**2.** Les formules semi-développées d'un isomère de position et d'un isomère de fonction du composé ① :
- isomère de position : $CH_3-CH_2-CH_2-OH$ ;
- isomère de fonction : $CH_3-O-CH_2-CH_3$.

La formule semi-développée d'un isomère de chaîne du composé ② : $CH_3-CH(CH_3)-CHO$.

**3.1.** La formule semi-développée et le nom de E : $CH_3-COO-CH(CH_3)-CH_3$ : éthanoate de méthyléthyle.

**3.2.** Les noms de deux autres composés qui peuvent réagir avec le composé ① pour obtenir le même composé E :
- chlorure d'éthanoyle ;
- anhydride éthanoïque.

**4.** L'équation bilan de la réaction :
$$(CH_3-CH(OH)-CH_3 = CH_3-CO-CH_3 + 2H^+ + 2e^-) \times 5$$
$$(MnO_4^- + 8H^+ + 5e^- = Mn^{2+} + 4H_2O) \times 2$$
$$5\,CH_3-CH(OH)-CH_3 + 2MnO_4^- + 6H^+ \rightarrow 5\,CH_3-CO-CH_3 + 2Mn^{2+} + 8H_2O$$
{COMPLEMENT} Le composé organique obtenu, $CH_3-CO-CH_3$, est la propanone ; c'est une cétone.

**5.1.** Les formules semi-développées possibles de A :
- $CH_3-CH_2-NH_2$ ;
- $CH_3-NH-CH_3$.

**5.2.** La formule semi-développée de l'amide et son nom : $CH_3-CO-NH-CH_2-CH_3$ : N-éthyléthanamide.
""".replace("{COMPLEMENT}", COMPLEMENT), ORG, note="Le fichier ne donne pas le nom ni la fonction du produit de la question 4 : complément BacUp marqué.")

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
**1.1.** La direction et le sens de $\vec{B}$ :
- direction : verticale ;
- sens : d'après la règle de la main droite, on trouve $\vec{B}$ ascendant.

**1.2.** L'intensité de la force électromagnétique : $\vec{F} = I\vec{d} \wedge \vec{B}$ or $\vec{d} \perp \vec{B} \Rightarrow F = IdB$ ; A.N : $F = 5 \times 20 \times 10^{-2} \times 0{,}5 = 0{,}5\ \text{N}$.

**2.1.** La direction et le sens de $\vec{B}$ :
- direction : horizontale ;
- sens : d'après la règle de la main droite, on trouve $\vec{B}$ entrant.

**2.2.** La valeur minimale de l'intensité du courant $I_{min}$ : d'après la R.F.D, $\vec{P} + \vec{F} + \vec{R} = m\vec{a}$.
On projette sur l'axe $\overrightarrow{y'y}$ : $-P + F = ma \Leftrightarrow a = \dfrac{F - P}{m} \geq 0 \Leftrightarrow \dfrac{IdB}{m} - g \geq 0 \Leftrightarrow I \geq \dfrac{mg}{dB}$
$$I_{min} = \frac{0{,}04 \times 10}{0{,}2 \times 0{,}5} = 4\ \text{A}$$

**2.3.** L'intensité du courant I : à l'équilibre, $\vec{P} + \vec{F} + \vec{T} + \vec{R} = \vec{0}$.
On projette sur $\overrightarrow{y'y}$ : $-P - T + F = 0 \Leftrightarrow -mg - Kx + IdB = 0 \Leftrightarrow I = \dfrac{mg + Kx}{dB}$ ; A.N : $I = \dfrac{0{,}04 \times 10 + 10 \times 0{,}01}{0{,}2 \times 0{,}5} = 5\ \text{A}$.

**3.1.** L'expression de e en fonction de V : $e = -\dfrac{d\phi}{dt}$ or $\phi = \vec{B} \cdot \vec{S} = BS\cos\theta$ avec $\theta = (\vec{B}, \vec{n}) = 0$ et $S = S_0 + xd$.
$$\phi = B(S_0 + xd) \Leftrightarrow e = -Bd\frac{dx}{dt} = -BdV$$ ; A.N : $e = -0{,}5 \times 0{,}2 \times V = -0{,}1\,V$.

L'expression de i en fonction de V : $i = \dfrac{e}{r} = -\dfrac{BdV}{r} = -0{,}05\,V$.
Comme $e < 0$, le courant induit circule dans le sens contraire à celui choisi, c'est-à-dire de N vers M.

**3.2.** La direction et le sens de $\vec{f}$ :
- direction : verticale ;
- sens : dirigée vers le haut.

Le module de cette force en fonction de V : $f = idB = \dfrac{B^2d^2V}{r}$. A.N : $f = 5 \times 10^{-3}\,V$.
""", IND, chapitres=[LAP])


CHECKS = {
    "bac-d-2021-sn-pc-ex1": [
        "close((8 - Rational(125, 100))*10**-3/150, Rational(45, 10)*10**-5)",
        "close(2*Rational(45, 10)*10**-5, 9*10**-5)",
        "close(10**-2 - 6*10**-3, 4*10**-3) and close(4*10**-2 - 8*10**-3, 32*10**-3)",
    ],
    "bac-d-2021-sn-pc-ex4": [
        "close(5*20*10**-2*Rational(1, 2), Rational(1, 2))",
        "close(Rational(4, 100)*10/(Rational(2, 10)*Rational(1, 2)), 4)",
        "close((Rational(4, 100)*10 + 10*Rational(1, 100))/(Rational(2, 10)*Rational(1, 2)), 5)",
        "close(Rational(1, 2)*Rational(2, 10), Rational(1, 10)) and close(Rational(1, 10)/2, Rational(5, 100))",
        "close(Rational(1, 2)**2*Rational(2, 10)**2/2, 5*10**-3)",
    ],
}
