"""Physique-chimie — corrigés des épreuves de 2017 dont l'énoncé est vérifié
dans content/pc_sujets (le corrigé remplace alors le renvoi « tombé au bac »).

Énoncés : repris tels quels de content/pc_sujets/PC_<série>_2017_<session>.md
(vérifiés contre le PDF du sujet).

Corrigés, selon le fichier PC_<série>_2017_<session>_corrige.pdf servi par le site :
- fichier sans restriction d'usage : corrigé transcrit (``source="fichier"``) ;
  une partie absente est rédigée et marquée « *Complément BacUp (non officiel).* » ;
- fichier dont l'auteur interdit la modification ou l'usage commercial, ou pas de
  fichier : corrigé rédigé par BacUp selon les habitudes des correcteurs
  mauritaniens (``source="bacup"``, marqué « *Corrigé BacUp (non officiel).* ») ;
  le fichier ne sert qu'à vérifier les résultats, ses écarts vont dans ``note``.
Chaque application numérique est refaite dans CHECKS (fin de fichier).

Chargement (après simulation) :
    python scripts/load_enonces.py pc_corriges_2017 --apply
    python scripts/load_corrections.py pc_corriges_2017 --apply
"""

from pc_chapitres import AB, CH, CIN, IND, LAP, MCU, OPT, ORG, OSC, RLC  # noqa: E402,F401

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


# ═══════════════════════════════ D 2017 — session normale ═════════════════════
# Fichier PC_D_2017_sn_corrige.pdf (« Correction Bac D 2017, session normale »,
# profs Moctar Med et Ahmedou Mouslim), sans mention de restriction → corrigés
# transcrits. L'exercice 3 est dans pc_cinematique.

_add("bac-d-2017-sn-pc-ex1", r"""
**Exercice 1 (4pts)**

On donne l'échelle de potentiel standard ci-contre:

*Figure : échelle des potentiels E°(V) : 2,01 pour $S_2O_8^{2-}/SO_4^{2-}$ ; 0,54 pour $I_2/I^-$ ; 0,08 pour $S_4O_6^{2-}/S_2O_3^{2-}$*

**1.** On mélange dans un bécher $100cm^3$ d'une solution de concentration molaire 0,1mol/L d'iodure de potassium (KI) et $100cm^3$ d'une solution de concentration molaire 0,05mol/L de peroxodisulfate de potassium ($K_2S_2O_8$).

La solution devient jaunâtre par suite de l'apparition progressive du diiode.

**1.1.** Ecrire les demi-équations d'oxydoréduction et l'équation-bilan après mélange des deux solutions.

**1.2.** Calculer les concentrations initiales $[I^-]_0$ et $[S_2O_8^{2-}]_0$ dans le mélange réactionnel.

**2.** On se propose d'étudier la vitesse de formation du diiode en fonction du temps. Pour cela, on opère des prélèvements de $10cm^3$ du milieu réactionnel à différentes dates t. La réaction de formation du diiode dans les prélèvements est arrêtée par dilution avec l'eau distillée glacée. On dose alors le diiode présent dans les prélèvements au moyen d'une solution titrée de thiosulfate de sodium $N_2S_2O_3$ de concentration molaire 0,01mol/L.

*Figure : courbe $[I_2]$ ($10^{-3}$ mol.L$^{-1}$) en fonction de t (min), de 0 à 60 min, avec une tangente tracée*

**2.1.** Ecrire les demi-équations et l'équation-bilan de la réaction de dosage du diiode après mélange des deux solutions.

**2.2.** Calculer la concentration du diiode à l'instant t où le volume versé de thiosulfate de sodium est $V'=40cm^3$.

*D'après la figure :* $[I_2]$ en $10^{-3}\ \text{mol/L}$ (graduations 0 à 5), $t$ en min (graduations 0 à 60) ; la courbe croît et s'infléchit vers $5 \times 10^{-3}\ \text{mol/L}$ ; la tangente tracée au point d'abscisse $20\ \text{min}$ passe par les points ($0$ ; $1{,}5$) et ($40\ \text{min}$ ; $5$) ; on lit $[I_2] \approx 3{,}75$ à $25\ \text{min}$ et $4{,}5$ à $40\ \text{min}$ (lecture approchée, en $10^{-3}\ \text{mol/L}$).

**2.3.** On obtient la courbe $[I_2]=f(t)$ (voir la courbe).

Déterminer graphiquement la vitesse de formation du diiode à la date t=20min.

**2.4.** Calculer la vitesse moyenne de formation du diiode entre $t_1$=25min et $t_2$=40min.

**2.5.1.** Y a-t-il un réactif limitant ? Si oui lequel?

**2.5.2.** Calculer la concentration molaire du diiode obtenu au bout d'un temps infini.
""", r"""
**1.1.** Les deux demi-équations et l'équation-bilan :
- oxydation de $I^-$ : $2I^- \rightarrow I_2 + 2e^-$ ;
- réduction de $S_2O_8^{2-}$ : $S_2O_8^{2-} + 2e^- \rightarrow 2SO_4^{2-}$ ;
- équation-bilan : $2I^- + S_2O_8^{2-} \rightarrow I_2 + 2SO_4^{2-}$ (1).

**1.2.** Concentrations initiales (volume total $200\ \text{cm}^3$) :
$$[I^-]_0 = \frac{0{,}1 \times 100}{200} = 5 \times 10^{-2}\ \text{mol/L} \qquad [S_2O_8^{2-}]_0 = \frac{0{,}05 \times 100}{200} = 2{,}5 \times 10^{-2}\ \text{mol/L}$$

**2.1.** Les deux demi-équations et l'équation-bilan :
- oxydation de $S_2O_3^{2-}$ : $2S_2O_3^{2-} \rightarrow S_4O_6^{2-} + 2e^-$ ;
- réduction de $I_2$ : $I_2 + 2e^- \rightarrow 2I^-$ ;
- équation-bilan : $2S_2O_3^{2-} + I_2 \rightarrow S_4O_6^{2-} + 2I^-$ (2).

**2.2.** D'après l'équation (2) : $\dfrac{n(I_2)_d}{1} = \dfrac{n(S_2O_3^{2-})_d}{2} \Rightarrow C_0V_0 = \dfrac{C'V'}{2}$, d'où
$$[I_2] = \frac{C'V'}{2V_0} = \frac{0{,}01 \times 40}{20} = 2 \times 10^{-2}\ \text{mol/L}$$

**2.3.** La vitesse instantanée est le coefficient directeur de la tangente à la courbe à $t = 20\ \text{min}$ :
$$v_{20}(I_2) = \frac{(5 - 1{,}5) \times 10^{-3}}{40 - 0} = 8{,}75 \times 10^{-5}\ \text{mol.L}^{-1}.\text{min}^{-1}$$

**2.4.** $v_{moy}(I_2) = \dfrac{(4{,}5 - 3{,}75) \times 10^{-3}}{40 - 25} = 5 \times 10^{-5}\ \text{mol.L}^{-1}.\text{min}^{-1}$

**2.5.1.** $\dfrac{[I^-]_0}{2} = \dfrac{5 \times 10^{-2}}{2} = 2{,}5 \times 10^{-2}\ \text{mol/L}$ et $\dfrac{[S_2O_8^{2-}]_0}{1} = 2{,}5 \times 10^{-2}\ \text{mol/L}$ : il n'y a pas de réactif limitant, car la réaction est dans les conditions stœchiométriques.

**2.5.2.** D'après l'équation (1) : $[I_2]_\infty = [S_2O_8^{2-}]_0 = 2{,}5 \times 10^{-2}\ \text{mol/L}$.
""", CIN, "fichier", note="Données de l'énoncé incohérentes entre elles : la courbe plafonne vers 5.10^-3 mol/L alors que les calculs (2.2 et 2.5.2) donnent des concentrations de l'ordre de 10^-2 mol/L ; corrigé transcrit tel quel.")

_add("bac-d-2017-sn-pc-ex2", r"""
**Exercice 2 (5pts)**

On veut étudier deux composés organiques A et B qui sont formés des mêmes éléments carbone, oxygène et hydrogène, et leurs chaines carbonées ne contiennent pas de liaison multiple. Ils ont la même masse molaire mais leurs formules brutes sont différentes.

**1.** L'oxydation ménagée de A par le dichromate de potassium en milieu acide conduit à un nouveau composé organique C. Le composé C est isolé et soumis à deux tests : il réagit positivement avec la D.N.P.H et négativement avec la liqueur de Fehling.

**1.1.** Qu'observe-t-on lors de la réaction entre C et la D.N.P.H?

**1.2.** Quels renseignements sur C et A peut-on déduire de ces expériences?

**2.** Le composé A réagit avec le composé B en donnant un ester D de masse molaire moléculaire M=130g/mol et de l'eau.

**2.1.** Quelle est la fonction du composé B?

**2.2.** Montrer que la molécule de A contient 4 carbones et que celle de B en contient 3.

**2.3.** Déterminer la formule semi-développée et le nom de chacun des composés A, B et C. En déduire la formule semi-développée de D.

**3.** Le composé A est obtenu par hydratation d'un alcène A'. Donner la formule semi-développée et le nom de l'alcène A'.

**4.** On pèse une masse du composé B que l'on introduit dans un bécher contenant de l'eau distillée. Après quelques minutes d'agitation, on obtient une solution de concentration $C_1$. On introduit dans un Becher un volume $V_1$ =10 mL de cette solution ; on y ajoute quelques gouttes de rouge de crésol (indicateur coloré) et on dose par une solution d'hydroxyde de sodium (soude) de concentration $C_2=2,5.10^{-1} mol.L^{-1}$. Le rouge de crésol change de couleur pour un volume versé de 20mL.

**4.1.** Ecrire l'équation-bilan de la réaction de dosage.

**4.2.** Déterminer la concentration $C_1$ de la solution du composé B et en déduire la masse m du composé B contenue dans le volume $V_1$.
""", r"""
**1.1.** Lors de la réaction entre C et la DNPH, on observe un précipité jaune.

**1.2.** C est une cétone (test positif à la DNPH, négatif à la liqueur de Fehling) et A, dont l'oxydation ménagée donne une cétone, est un alcool secondaire.

**2.1.** A réagit avec B en donnant un ester et de l'eau : B est un acide carboxylique.

**2.2.** $A + B \rightleftharpoons D + \text{eau}$.

$M_D = 14n_D + 32 = 130 \Rightarrow n_D = 7$ : formule brute de D $C_7H_{14}O_2$, donc $n + n' = 7$ (1), où $n$ est le nombre d'atomes de carbone de A et $n'$ celui de B.

$M_A = 14n + 18$ ; $M_B = 14n' + 32$ ; $M_A = M_B \Rightarrow 14n + 18 = 14n' + 32 \Rightarrow n - n' = 1$ (2).

$$\begin{cases} n + n' = 7 \\ n - n' = 1 \end{cases} \Rightarrow \begin{cases} n = 4 \\ n' = 3 \end{cases}$$
Donc les formules brutes : A : $C_nH_{2n+2}O$, soit $C_4H_{10}O$ ; B : $C_{n'}H_{2n'}O_2$, soit $C_3H_6O_2$.

**2.3.**

| | Formule semi-développée | Nom |
|---|---|---|
| A | $CH_3-CH_2-CHOH-CH_3$ | butan-2-ol |
| B | $CH_3-CH_2-COOH$ | acide propanoïque |
| C | $CH_3-CH_2-CO-CH_3$ | butan-2-one |
| D | $CH_3-CH_2-COO-CH(CH_3)-CH_2-CH_3$ | propanoate de 1-méthylpropyle |

**3.** A' : $CH_3-CH=CH-CH_3$, le but-2-ène.

**4.1.** Équation du dosage : $CH_3-CH_2-COOH + OH^- \rightarrow CH_3-CH_2-COO^- + H_2O$

**4.2.** À l'équivalence : $C_1V_1 = C_bV_{bE} \Rightarrow C_1 = \dfrac{C_bV_{bE}}{V_1} = \dfrac{2{,}5 \times 10^{-1} \times 20}{10} = 0{,}5\ \text{mol/L}$

$m = C_1V_1M = 0{,}5 \times 10 \times 10^{-3} \times 74 = 0{,}37\ \text{g} = 370\ \text{mg}$
""", ORG, "fichier", chapitres=[AB])

_add("bac-d-2017-sn-pc-ex4", r"""
**Exercice 4 (5pts)**

On considère le dispositif de Young représenté ci-contre :

$S_1$ et $S_2$ sont deux sources lumineuses ponctuelles distantes de a = 2,5 mm. Le plan (P) de l'écran d'observation parallèle à $S_1S_2$ est situé à la distance D = 1,5 m du milieu I du segment $S_1S_2$ ; le point O est la projection orthogonale de I sur (P).

Sur la droite perpendiculaire à IO au point O et parallèle à $S_1S_2$, un point M est repéré par sa distance x du point O (x est l'abscisse de M sur un axe orienté colinéaire à cette droite).

*Figure : source S, fentes $S_1$ et $S_2$ distantes de a, milieu I, écran (P) à la distance D, point M d'abscisse x*

**1.** La source S émet une radiation monochromatique de longueur d'onde λ.

**1.1.** Décrire ce que l'on observe sur l'écran dans la zone d'interférence.

**1.2.** Etablir, en fonction de a, x et D, l'expression de la différence de marche δ au point M

NB : x et a étant petits devant D on supposera que $S_1M + S_2M = 2D$.

**1.3.** Donner l'expression de l'interfrange i en fonction de a, D et λ. Calculer la longueur d'onde λ sachant que i = 0,3 mm.

**1.4.** Quelle est la nature des franges dont les milieux sont respectivement situés à $x_1$=1,05mm et à $x_2$=1,2mm du milieu O de la frange centrale.

**2.** La source S émet maintenant deux radiations verte et rouge de longueur d'onde respective $λ_1$= 0,5µm et $λ_2$ = 0,75µm.

**2.1.** A quelle distance de la frange centrale observe-t-on la première coïncidence entre franges brillantes.

**2.2.** Quelle est la nature des franges qui coïncident au point $M_1$ tel que : $OM_1$ = 1,8 mm.
""", r"""
**1.1.** Si la source S émet une radiation monochromatique, on observe sur l'écran une zone d'interférence dont la frange centrale est brillante, avec alternativement des franges obscures et brillantes.

**1.2.** Dans le repère de la figure, $S_1$ et $S_2$ sont à $\mp\dfrac{a}{2}$ de l'axe :
$$d_2^2 = D^2 + \left(x + \frac{a}{2}\right)^2 \quad ; \quad d_1^2 = D^2 + \left(x - \frac{a}{2}\right)^2$$
$$d_2^2 - d_1^2 = \left(x + \frac{a}{2}\right)^2 - \left(x - \frac{a}{2}\right)^2 \Rightarrow (d_2 + d_1)(d_2 - d_1) = 2ax$$
Avec $d_2 + d_1 = 2D$ : $\delta = d_2 - d_1 = \dfrac{ax}{D}$.

**1.3.** L'interfrange : $i = \dfrac{\lambda D}{a} \Rightarrow \lambda = \dfrac{i\,a}{D} = \dfrac{0{,}3 \times 10^{-3} \times 2{,}5 \times 10^{-3}}{1{,}5} = 0{,}5\ \mu\text{m}$

**1.4.** Pour les franges brillantes, $x = k\,i \Rightarrow k = \dfrac{x}{i}$ entier :
- $x_1 = 1{,}05\ \text{mm} \Rightarrow \dfrac{x_1}{i} = \dfrac{1{,}05}{0{,}3} = 3{,}5$ (demi-entier) : la frange de milieu $x_1$ est sombre ;
- $x_2 = 1{,}2\ \text{mm} \Rightarrow \dfrac{x_2}{i} = \dfrac{1{,}2}{0{,}3} = 4$ : la frange de milieu $x_2$ est brillante.

**2.1.** Coïncidence : $x_1 = x_2 \Rightarrow k_1\lambda_1 = k_2\lambda_2 \Rightarrow \dfrac{k_1}{k_2} = \dfrac{\lambda_2}{\lambda_1} = \dfrac{0{,}75}{0{,}5} = \dfrac{3}{2}$.

La 1$^{re}$ coïncidence entre les franges brillantes est observée pour $k_1 = 3$ (pour $\lambda_1$) et $k_2 = 2$ (pour $\lambda_2$). Sa distance à la frange centrale :
$$x = \frac{3 \times 0{,}5 \times 10^{-6} \times 1{,}5}{2{,}5 \times 10^{-3}} \Rightarrow x = 0{,}9\ \text{mm}$$

**2.2.** $x = 1{,}8\ \text{mm} = 2 \times 0{,}9\ \text{mm}$ : ce point correspond à la 2$^e$ coïncidence entre les franges brillantes ($k_1 = 6$, $k_2 = 4$).
""", OPT, "fichier", note="Le fichier inverse x1 et x2 en 1.4 (il prend x1 = 1,2 mm) ; on garde les notations de l'énoncé : x1 = 1,05 mm sombre, x2 = 1,2 mm brillante.")


# ═══════════════════════════════ D 2017 — session complémentaire ═══════════════
# Fichier PC_D_2017_sc_corrige.pdf (corrigé manuscrit avec barème, sans mention de
# restriction) → corrigés transcrits et mis au propre.

_add("bac-d-2017-sc-pc-ex1", r"""
**Exercice 1 (5pts)**

**1.** Reproduire sur votre copie le tableau suivant et compléter le.

| Formules semi-développées | Noms | Fonctions |
|---|---|---|
| (A) | Propanoate de 1-méthyl-propyle |  |
| (B) $CH_3-CH_2-CH_2-CO-O-CO-CH_2-CH_2-CH_3$ |  |  |
| (C) $CH_3-CH(CH_3)-CH_2-CO-Cl$ |  |  |
| (D) $CH_3-CO-NH-CH_2-CH_3$ | ; |  |

**2.** Donner les noms et les fonctions des composés organiques qui ont permis d'obtenir les composés B et C.

**3.** Ecrire les équations des réactions permettant d'obtenir les composés A, B et C.

**4.** L'une des molécules des composés organiques qui ont permis d'obtenir les composés A, B,C et D est une molécule chirale. La quelle ? Donner ses deux énantiomères.
""", r"""
**1.**

| | Formule semi-développée | Nom | Fonction |
|---|---|---|---|
| (A) | $CH_3-CH_2-COO-CH(CH_3)-CH_2-CH_3$ | propanoate de 1-méthylpropyle | ester |
| (B) | $CH_3-CH_2-CH_2-CO-O-CO-CH_2-CH_2-CH_3$ | anhydride butanoïque | anhydride d'acide |
| (C) | $CH_3-CH(CH_3)-CH_2-CO-Cl$ | chlorure de 3-méthylbutanoyle | chlorure d'acyle |
| (D) | $CH_3-CO-NH-CH_2-CH_3$ | N-éthyléthanamide | amide |

**2.**
- Le composé B est obtenu à partir de l'acide butanoïque $CH_3-CH_2-CH_2-COOH$ : c'est un acide carboxylique.
- Le composé C est obtenu à partir de l'acide 3-méthylbutanoïque $CH_3-CH(CH_3)-CH_2-COOH$ : c'est un acide carboxylique.

**3.**
- (A) : $CH_3-CH_2-COOH + CH_3-CH(OH)-CH_2-CH_3 \rightleftharpoons CH_3-CH_2-COO-CH(CH_3)-CH_2-CH_3 + H_2O$
- (B) : $2\,CH_3-CH_2-CH_2-COOH \xrightarrow{P_4O_{10}} CH_3-CH_2-CH_2-CO-O-CO-CH_2-CH_2-CH_3 + H_2O$
- (C) : $CH_3-CH(CH_3)-CH_2-COOH + SOCl_2 \rightarrow CH_3-CH(CH_3)-CH_2-COCl + SO_2 + HCl$

**4.** La molécule chirale est le butan-2-ol $CH_3-CH(OH)-CH_2-CH_3$, qui a permis d'obtenir A : son carbone n° 2 est asymétrique (il porte $H$, $OH$, $CH_3$ et $C_2H_5$). Ses deux énantiomères sont les deux dispositions de ces quatre groupes dans l'espace, images l'une de l'autre dans un miroir et non superposables.
""", ORG, "fichier", note="Le fichier nomme B « anhydride propanoïque » alors que sa formule (et l'acide butanoïque cité en 2) correspond à l'anhydride butanoïque ; les énantiomères, dessinés en perspective, sont décrits en mots.")

_add("bac-d-2017-sc-pc-ex2", r"""
**Exercice 2 (4pts)**

Toutes les expériences sont réalisées à 25°C.

On considère les acides $A_1H$, $A_2H$ et $A_3H$ dont les solutions aqueuses sont respectivement $S_1$, $S_2$ et $S_3$. On dose, séparément, un volume Va = 20 mL, de chacune de ces solutions avec la même solution aqueuse d'hydroxyde de sodium de concentration molaire $C_B$. Le volume de la base ajoutée à l'équivalence est noté $V_{BE}$.

Les données et les résultats des mesures effectuées sont consignés dans le tableau suivant:

| Solution | S1 | S2 | S3 |
|---|---|---|---|
| Concentration molaire | $C_1$ | $C_2 = 2C_3$ | $C_3$ |
| pH initial | 3,4 | 2,0 | 2,0 |
| $V_{BE}$ en mL | 10 | 20 | 10 |

**1.** Ecrire l'équation bilan de la réaction d'un acide AH avec l'hydroxyde de sodium.

**2.1.** Trouver la relation entre les concentrations $C_1$ et $C_2$ d'une part et les concentrations $C_1$ et $C_3$ d'autre part.

**2.2.** Déduire que $A_3H$ est l'acide le plus fort.

**3.** On procède à la dilution au dixième des solutions $S_1$, $S_2$ et $S_3$ de façon à obtenir respectivement les solutions $S_1'$, $S_2'$ et $S_3'$. Les résultats de la mesure du pH des solutions obtenues sont consignés dans le tableau ci-contre:

| Solution | $S_1'$ | $S_2'$ | $S_3'$ |
|---|---|---|---|
| pH | 3,9 | 2,5 | 3,0 |

**3.1.** Montrer que la variation du pH d'une solution d'un acide fort dilué au dixième est égale à 1. En déduire que $A_3H$ est un acide fort.

**3.2.** Justifier que les acides $A_1H$ et $A_2H$ sont des acides faibles.

**3.3.** Calculer les concentrations molaires $C_3$ et $C_B$. En déduire les valeurs de $C_1$ et de $C_2$.
""", r"""
**1.** $AH + OH^- \rightarrow A^- + H_2O$

**2.1.** À l'équivalence : $C_1V_a = C_bV_{BE1}$ ① et $C_2V_a = C_bV_{BE2}$ ②.

① / ② : $\dfrac{C_1}{C_2} = \dfrac{V_{BE1}}{V_{BE2}} = \dfrac{10}{20} = \dfrac{1}{2}$, d'où $C_2 = 2C_1$.

De même $C_3V_a = C_bV_{BE3}$, d'où $\dfrac{C_1}{C_3} = \dfrac{10}{10}$ : $C_1 = C_3$.

**2.2.** $S_3$ et $S_2$ ont le même pH alors que $C_3 < C_2$, et $S_3$ a un pH plus petit que $S_1$ de même concentration : $A_3H$ est l'acide le plus fort.

**3.1.** Lors de la dilution au dixième : $CV = C'V'$ et $C' = \dfrac{C}{10}$.

Pour un acide fort $pH = -\log C$ ; pour la solution diluée $pH' = -\log C' = -\log\dfrac{C}{10} = -\log C + \log 10 = pH + 1$, soit $pH' - pH = 1$.

Pour $S_3$ : $pH'_3 - pH_3 = 3 - 2 = 1$, d'où $A_3H$ est un acide fort.

**3.2.** $pH'_2 - pH_2 = 0{,}5 \neq 1$, donc $A_2H$ est un acide faible ; $pH'_1 - pH_1 = 0{,}5 \neq 1$, donc $A_1H$ est un acide faible.

**3.3.** $A_3H$ est fort : $C_3 = 10^{-pH_3} = 10^{-2}\ \text{mol/L}$.

À l'équivalence $C_3V_a = C_bV_{BE3} \Rightarrow C_b = \dfrac{C_3V_a}{V_{BE3}} = \dfrac{10^{-2} \times 20}{10} = 2 \times 10^{-2}\ \text{mol/L}$.

On a $C_1 = C_3 = 10^{-2}\ \text{mol/L}$ et $C_2 = 2C_3 = 2 \times 10^{-2}\ \text{mol/L}$.
""", AB, "fichier")

_add("bac-d-2017-sc-pc-ex3", r"""
**Exercice 3 (6pts)**

Un faisceau homocinétique de particules de charge positive q, de masse m, pénètre dans une chambre à vide par un petit trou O avec la vitesse $\vec{V_0}$ (voir figure).

*Figure : plaques $P_1$ et $P_2$ de longueur l, repère $(O, \vec{i}, \vec{j}, \vec{k})$, vitesse $\vec{V_0}$ suivant $\vec{i}$*

**1.** Dans une première expérience on crée dans la chambre un champ électrique uniforme $\vec{E} = E\vec{j}$

**1.1.** Etablir l'équation de la trajectoire. Représenter son allure.

**1.2.** Soit $\vec{V_1}$ La vitesse des particules à la sortie du champ $\vec{E}$.

Déterminer les coordonnées de $\vec{V_1}$. En déduire l'expression de $tanα_1$ en fonction de q, m, E, l et $V_0$ ($α_1$ étant la déviation angulaire subie par les particules).

**1.3.** Exprimer le quotient $\dfrac{q}{mV_0^2}$ en fonction de E, l et $α_1$ ($α_1$ petit).

**2.** Dans une deuxième expérience on crée dans la chambre un champ magnétique uniforme d'intensité B tel que $\vec{B} = B\vec{k}$

**2.1.** Montrer que chaque particule décrit un arc de cercle $s=\widehat{OM}$ de rayon r selon un mouvement uniforme. Représenter l'allure de la trajectoire.

**2.2.** La déviation angulaire $α_2$ est suffisamment petite pour dire que s=l.

Exprimer alors le quotient $\dfrac{q}{mV_0}$ en fonction de $α_2$, B et l.

**3.** Calculer $V_0$ puis la charge massique $\dfrac{q}{m}$ d'une particule.

Données : $E=10^4V/m$ ; $B=2.10^{-2}T$ ; $α_1=α_2$=0,096rad ; l=0,2m.
""", r"""
**1.1.** Conditions initiales : $O\,(x_0 = 0\ ;\ y_0 = 0)$, $\vec{V}_0\,(V_{0x} = V_0\ ;\ V_{0y} = 0)$.

RFD (poids négligeable) : $\sum \vec{F}_{ext} = m\vec{a} \Rightarrow \vec{F} = m\vec{a}$. Projections :
- suivant $Ox$ : $F_x = ma_x = 0 \Rightarrow a_x = 0$ : mouvement rectiligne uniforme, $x = V_0t$ ① ;
- suivant $Oy$ : $F_y = F = ma_y \Rightarrow a_y = \dfrac{F}{m} = \dfrac{qE}{m} = cste$ : mouvement rectiligne uniformément varié, $y = \dfrac{1}{2}\dfrac{qE}{m}t^2$ ②.

On tire $t$ de ① : $t = \dfrac{x}{V_0}$, et on le remplace dans ② :
$$y = \frac{qE}{2mV_0^2}x^2$$
La trajectoire est un arc de parabole tourné vers le haut (dans le sens de $\vec{E}$, la charge étant positive).

**1.2.** $V_{1x} = V_0$ et $V_{1y} = \left(\dfrac{dy}{dx}\right)_{x=l}V_0 = \dfrac{qEl}{mV_0}$, donc $\vec{V}_1\left(V_0\ ;\ \dfrac{qEl}{mV_0}\right)$.

Déduction : $\tan\alpha_1 = \dfrac{V_{1y}}{V_{1x}} = \dfrac{qEl}{mV_0^2}$.

**1.3.** $\dfrac{q}{mV_0^2} = \dfrac{\tan\alpha_1}{El}$ ; $\alpha_1$ est petit, $\tan\alpha_1 \approx \alpha_1$ (rad) :
$$\frac{q}{mV_0^2} = \frac{\alpha_1}{El} \quad (1)$$

**2.1.** RFD : $\sum \vec{F}_{ext} = m\vec{a} \Rightarrow \vec{F}_m = m\vec{a} \Rightarrow \vec{a} = \dfrac{\vec{F}_m}{m}$, avec $\vec{F}_m = q\vec{V} \wedge \vec{B}$ perpendiculaire à $\vec{V}$.
- Suivant la tangente : $a_t = \dfrac{dV}{dt} = 0 \Rightarrow V = cste$ : mouvement uniforme.
- Suivant la normale : $a_N = \dfrac{qBV_0}{m} = \dfrac{V_0^2}{r} \Rightarrow r = \dfrac{mV_0}{qB} = cste$ : mouvement circulaire.

En définitive le mouvement est circulaire uniforme ; la trajectoire est un arc de cercle $\widehat{OM}$ de rayon $r$.

**2.2.** $\sin\alpha_2 \approx \tan\alpha_2 \approx \alpha_2 = \dfrac{l}{r}$ (car $s = l$), d'où $\alpha_2 = \dfrac{lqB}{mV_0}$ :
$$\frac{q}{mV_0} = \frac{\alpha_2}{lB} \quad (2)$$

**3.** Calcul de $V_0$ : en divisant (2) par (1), $V_0 = \dfrac{\alpha_2/(lB)}{\alpha_1/(El)} = \dfrac{E\,\alpha_2}{B\,\alpha_1} = \dfrac{10^4}{2 \times 10^{-2}} = 5 \times 10^5\ \text{m/s}$.

Calcul de $\dfrac{q}{m}$ : d'après (2), $\dfrac{q}{m} = \dfrac{\alpha_2V_0}{lB} = \dfrac{0{,}096 \times 5 \times 10^5}{0{,}2 \times 2 \times 10^{-2}} = 1{,}2 \times 10^7\ \text{C/kg}$.
""", MCU, "fichier", chapitres=[LAP])

_add("bac-d-2017-sc-pc-ex4", r"""
**Exercice 4 (5pts)**

On prendra π²=10

Un solénoïde S comprend N=500 spires, réparties régulièrement sur une longueur l=40cm.

A l'intérieur du solénoïde S, on place une petite bobine b comportant 50 spires circulaires de rayon 4cm chacune.

**1.** Un courant continu d'intensité I=0,6A parcourt le fil conducteur du solénoïde S. Donner les caractéristiques du vecteur champ magnétique $\vec{B}$ crée à l'intérieur du solénoïde.

Faire un schéma sur lequel on précisera le sens du courant et du champ magnétique.

On donne $µ_0 = 4π.10^{-7}$ S.I.

**2.** L'intensité du courant devient nulle en 0,04s.

**2.1.** Quelle est la variation du flux à travers la bobine, pendant cet intervalle de temps?

**2.2.** Quelle est pendant la rupture du courant, la valeur moyenne de la force électromotrice induite à travers la bobine ?

**3.** Les variations de l'intensité du courant en fonction du temps sont maintenant conformes aux indications du graphe.

*Figure : graphe i(A) en fonction de t(ms), segments de droite, graduations 4, 8, 12 ms et -10, -5, 0, 5, 10 A*

*D'après le graphe :* $i$ (A) en fonction de $t$ (ms) : $i$ passe linéairement de $0$ à $10\ \text{A}$ entre $0$ et $4\ \text{ms}$, reste égal à $10\ \text{A}$ entre $4$ et $8\ \text{ms}$, décroît linéairement jusqu'à $0$ à $12\ \text{ms}$ puis jusqu'à $-10\ \text{A}$ à $18\ \text{ms}$.

**3.1.** Déterminer les diverses valeurs prises par la force électromotrice induite à travers la bobine dans les différents intervalles de temps :

$t_1 \in [0;4]$, $t_2 \in [4;8]$ ; $t_3 \in [8;12]$ et $t_4 \in [12;18]$

**3.2.** Représenter graphiquement ces variations en fonction du temps.
""", r"""
**1.** Caractéristiques de $\vec{B}_S$ à l'intérieur du solénoïde :
- origine : un point intérieur (par exemple le centre du solénoïde) ;
- direction : l'axe du solénoïde ;
- sens : de la face sud vers la face nord à l'intérieur, donné par la règle de la main droite selon le sens du courant (voir le schéma) ;
- intensité : $B_S = \mu_0\dfrac{N}{l}I = 4\pi \times 10^{-7} \times \dfrac{500}{0{,}4} \times 0{,}6 = 9{,}42 \times 10^{-4}\ \text{T}$.

**2.1.** $\Delta\Phi = \Phi_f - \Phi_0 = 0 - N'SB_S = -N'SB_S$, avec $N' = 50$ et $S = \pi r^2 = \pi \times 16 \times 10^{-4}\ \text{m}^2$ :
$$\Delta\Phi = -50 \times 16 \times 10^{-4} \times 3{,}14 \times 9{,}42 \times 10^{-4} = -2{,}4 \times 10^{-4}\ \text{Wb}$$

**2.2.** $e_m = -\dfrac{\Delta\Phi}{\Delta t} = \dfrac{2{,}4 \times 10^{-4}}{0{,}04} = 6 \times 10^{-3}\ \text{V}$

**3.1.** $e = -\dfrac{d\Phi}{dt} = -N'S\mu_0\dfrac{N}{l}\dfrac{di}{dt}$.

Sur chaque intervalle, $i = at + b$, donc $\dfrac{di}{dt} = a$ et $e = -N'S\mu_0\dfrac{N}{l}a$. Avec $\pi^2 \approx 10$ (valeur imposée par l'énoncé) : $N'S\mu_0\dfrac{N}{l} = 50 \times 16 \times 10^{-4}\pi \times 4\pi \times 10^{-7} \times \dfrac{500}{0{,}4} = 4 \times 10^{-4}\ \text{H}$, d'où $e = -4 \times 10^{-4}\,a$.
- Sur $[0\ ;\ 4\ \text{ms}]$ : $a_1 = \dfrac{10}{4 \times 10^{-3}} = 2{,}5 \times 10^3\ \text{A/s}$, $e_1 = -4 \times 10^{-4} \times 2{,}5 \times 10^3 = -1\ \text{V}$.
- Sur $[4\ ;\ 8\ \text{ms}]$ : $a_2 = 0$, $e_2 = 0$.
- Sur $[8\ ;\ 12\ \text{ms}]$ : $a_3 = -\dfrac{10}{4 \times 10^{-3}} = -2{,}5 \times 10^3\ \text{A/s}$, $e_3 = 1\ \text{V}$.
- Sur $[12\ ;\ 18\ \text{ms}]$ : $a_4 = -\dfrac{5}{3 \times 10^{-3}} = -1{,}67 \times 10^3\ \text{A/s}$, $e_4 = 0{,}67\ \text{V}$.

**3.2.** Diagramme $e(t)$ : des paliers horizontaux, $e = -1\ \text{V}$ sur $[0\ ;\ 4\ \text{ms}]$, $e = 0$ sur $[4\ ;\ 8\ \text{ms}]$, $e = 1\ \text{V}$ sur $[8\ ;\ 12\ \text{ms}]$ et $e = 0{,}67\ \text{V}$ sur $[12\ ;\ 18\ \text{ms}]$.
""", IND, "fichier", chapitres=[LAP], note="Le diagramme e(t), tracé dans le fichier, est décrit en mots.")


# ═══════════════════════════════ C 2017 — session normale ═════════════════════
# Fichier PC_C_2017_sn_corrige.pdf : corrigé manuscrit « Bac C 2017 S.N (P.C) »
# et « Autre correction » dactylographiée de deux professeurs, sans restriction
# d'usage → corrigés transcrits du manuscrit, recoupés avec la seconde correction.

_add("bac-c-2017-sn-pc-ex1", r"""
**Exercice 1 (3pts)**

On donne l'échelle de potentiel standard ci-dessous :

*Figure : échelle des potentiels E°(V) : 2,01 pour $S_2O_8^{2-}/SO_4^{2-}$ ; 0,54 pour $I_2/I^-$ ; 0,08 pour $S_4O_6^{2-}/S_2O_3^{2-}$*

**1.** On mélange dans un bécher $100cm^3$ d'une solution de concentration molaire 0,1mol/L d'iodure de potassium (KI) et $100cm^3$ d'une solution de concentration molaire 0,05mol/L de peroxodisulfate de potassium ($K_2S_2O_8$). La solution devient jaunâtre par suite de l'apparition progressive du diiode.

**1.1.** Ecrire les demi-équations d'oxydoréduction et l'équation-bilan après mélange des deux solutions.

**1.2.** Calculer les concentrations initiales $[I^-]_0$ et $[S_2O_8^{2-}]_0$ dans le mélange réactionnel.

**2.** On se propose d'étudier la vitesse de formation du diiode en fonction du temps. Pour cela, on opère des prélèvements de $10cm^3$ du milieu réactionnel à différentes dates t. La réaction de formation du diiode dans les prélèvements est arrêtée par dilution avec l'eau distillée glacée.

On dose alors le diiode présent dans les prélèvements au moyen d'une solution titrée de thiosulfate de sodium $N_2S_2O_3$ de concentration molaire 0,01mol/L.

*Figure : courbe $[I_2]$ ($10^{-3}$ mol.L$^{-1}$) en fonction de t (min), de 0 à 60 min, avec une tangente tracée*

*D'après la courbe :* la tangente tracée au point d'abscisse $t = 20\ \text{min}$ passe par les points ($0$ ; $1{,}5$) et ($40\ \text{min}$ ; $5$), en $10^{-3}\ \text{mol/L}$ (lectures du corrigé).

**2.1.** Ecrire les demi-équations et l'équation-bilan de la réaction de dosage du diiode après mélange des deux solutions.

**2.2.** Calculer la concentration du diiode à l'instant t où le volume versé de thiosulfate de sodium est $V'=40cm^3$.

**2.3.** On obtient la courbe $[I_2]=f(t)$ (voir la courbe)

Déterminer graphiquement la vitesse de formation du diiode à la date t=20min.

**2.4.1.** Y a-t-il un réactif limitant ? Si oui lequel?

**2.4.2.** Calculer la concentration molaire du diiode obtenu au bout d'un temps infini.

""", r"""
**1.1.** Demi-équation d'oxydation : $2I^- \rightarrow I_2 + 2e^-$ (1)

Demi-équation de réduction : $S_2O_8^{2-} + 2e^- \rightarrow 2SO_4^{2-}$ (2)

(1) + (2) donne l'équation-bilan : $2I^- + S_2O_8^{2-} \rightarrow I_2 + 2SO_4^{2-}$ (I)

**1.2.** $[I^-]_0 = \dfrac{C_1V_1}{V_T} = \dfrac{0{,}1 \times 100}{200} = 5 \times 10^{-2}\ \text{mol/L}$ ; $[S_2O_8^{2-}]_0 = \dfrac{C_2V_2}{V_T} = \dfrac{0{,}05 \times 100}{200} = 2{,}5 \times 10^{-2}\ \text{mol/L}$.

**2.1.** Demi-équation d'oxydation : $2S_2O_3^{2-} \rightarrow S_4O_6^{2-} + 2e^-$ (1)

Demi-équation de réduction : $I_2 + 2e^- \rightarrow 2I^-$ (2)

(1) + (2) donne l'équation-bilan : $2S_2O_3^{2-} + I_2 \rightarrow S_4O_6^{2-} + 2I^-$ (II)

**2.2.** À l'équivalence : $n(I_2)_{dosé} = \dfrac{n(S_2O_3^{2-})_{ajouté}}{2} \Rightarrow [I_2]V = \dfrac{C'V'}{2} \Rightarrow [I_2] = \dfrac{C'V'}{2V}$.

Lorsque $V' = 40\ \text{cm}^3$ : $[I_2] = \dfrac{10^{-2} \times 40}{2 \times 10} = 2 \times 10^{-2}\ \text{mol/L}$.

**2.3.** Calcul de la vitesse de formation de $I_2$ à $t = 20\ \text{min}$ : c'est le coefficient directeur de la tangente à la courbe en ce point. Elle passe par $M_1(t_1 = 0 ;\ C_1 = 1{,}5 \times 10^{-3})$ et $M_2(t_2 = 40 ;\ C_2 = 5 \times 10^{-3})$, donc
$$v_{20}(I_2) = \frac{C_2 - C_1}{t_2 - t_1} = \frac{(5 - 1{,}5) \times 10^{-3}}{40} = 8{,}75 \times 10^{-5}\ \text{mol.L}^{-1}.\text{min}^{-1}$$

**2.4.1.** D'après l'équation-bilan (I) : $\dfrac{[I^-]_0}{2} = 2{,}5 \times 10^{-2}\ \text{mol/L}$ et $\dfrac{[S_2O_8^{2-}]_0}{1} = 2{,}5 \times 10^{-2}\ \text{mol/L}$.

$\dfrac{[I^-]_0}{2} = \dfrac{[S_2O_8^{2-}]_0}{1}$ : le mélange est stœchiométrique, il n'y a pas de réactif limitant.

**2.4.2.** D'après l'équation-bilan (I) : $\dfrac{[I_2]_\infty}{1} = \dfrac{[I^-]_0}{2} = \dfrac{[S_2O_8^{2-}]_0}{1} = 2{,}5 \times 10^{-2}\ \text{mol/L}$.
""", CIN, "fichier", note="Les données de l'énoncé ne sont pas cohérentes avec l'échelle de la courbe : [I2] doit tendre vers 2,5.10^-2 mol/L, et vaut 2.10^-2 mol/L en 2.2, alors que l'axe est gradué en 10^-3 mol/L jusqu'à environ 5. Les deux corrections du fichier lisent la tangente avec l'échelle imprimée ; on garde leur résultat.")

_add("bac-c-2017-sn-pc-ex2", r"""
**Exercice 2 (4pt)**

**1.** Une solution decimolaire (0,1mol/L) d'acide méthanoïque HCOOH a un pH de 2,4.

**1.1.** Écrire l'équation de la réaction de cet acide avec l'eau.

**1.2.** Calculer les concentrations molaires volumiques des espèces chimiques dans cette solution. En déduire la valeur du pKa du couple acide-base de l'acide méthanoïque.

**2.** A $20cm^3$ d'une solution d'acide monochloroéthanoïque $CH_2Cl-COOH$ de concentration inconnue $C_a$, on ajoute progressivement une solution decimolaire de soude (hydroxyde de sodium) et on suit l'évolution du pH. On obtient la courbe ci-contre.

*Figure : courbe pH = f($V_b$) ($cm^3$), $V_b$ de 0 à 30, saut de pH vers 20*

*D'après la courbe :* $pH \approx 2$ pour $V_b = 0$ ; saut de pH vers $V_b = 25\ \text{cm}^3$ ; à $V_b = 12{,}5\ \text{cm}^3$, $pH \approx 3$ (lectures du corrigé).

**2.1.** A l'aide de cette courbe, déterminer le volume de la solution du soude ajoutée à l'équivalence. En déduire la concentration $C_a$ de l'acide.

**2.2.** Donner la valeur du pKa du couple acide-base de l'acide monochloroéthanoïque.

**3.** Compte tenu des résultats précédents répondre aux questions suivantes:

**3.1.** Quel est le plus fort des deux acides méthanoïque et monochloroéthanoïque ?

**3.2.** Quelle est la plus forte des deux bases ion-méthanoate et ion-monochloroéthanoate ?

""", r"""
**1.1.** $HCOOH + H_2O \rightleftharpoons H_3O^+ + HCOO^-$

**1.2.** Les espèces présentes : $H_2O$ ; $H_3O^+$ ; $OH^-$ ; $HCOO^-$ et $HCOOH$.
- $[H_2O] \approx 55{,}5\ \text{mol/L}$ ;
- $[H_3O^+] = 10^{-pH} = 10^{-2{,}4} \approx 3{,}98 \times 10^{-3}\ \text{mol/L}$ ;
- $[OH^-] = 10^{pH - 14} = 10^{-11{,}6} \approx 2{,}51 \times 10^{-12}\ \text{mol/L}$ ;
- d'après l'électroneutralité, $[HCOO^-] = [H_3O^+] - [OH^-]$, et $[OH^-]$ est négligeable : $[HCOO^-] \approx [H_3O^+] = 3{,}98 \times 10^{-3}\ \text{mol/L}$ ;
- d'après la conservation de la matière, $[HCOOH] = C - [HCOO^-] = 0{,}1 - 3{,}98 \times 10^{-3} \approx 9{,}6 \times 10^{-2}\ \text{mol/L}$.

La valeur du $pK_A$ : $pK_A = pH - \log\dfrac{[HCOO^-]}{[HCOOH]} = 2{,}4 - \log\dfrac{3{,}98 \times 10^{-3}}{9{,}6 \times 10^{-2}} \approx 3{,}78 \approx 3{,}8$.

**2.1.** D'après la méthode des tangentes parallèles : $V_{bE} \approx 25\ \text{mL}$.

À l'équivalence : $C_aV_a = C_bV_{bE} \Rightarrow C_a = \dfrac{C_bV_{bE}}{V_a} = \dfrac{0{,}1 \times 25}{20} = 0{,}125\ \text{mol/L}$.

**2.2.** D'après la courbe : $pK_A = pH\left(\dfrac{V_{bE}}{2}\right) \approx 3$.

**3.1.** Comme $pK_A(CH_2Cl-COOH) < pK_A(HCOOH)$, l'acide $CH_2Cl-COOH$ est le plus fort.

**3.2.** La base la plus forte est donc l'ion méthanoate $HCOO^-$.
""", AB, "fichier")

_add("bac-c-2017-sn-pc-ex3", r"""
**Exercice 3 (3,75pts)**

Les frottements sont négligeables

Un ressort à spires non jointives, de masse négligeable et de raideur K ; est placé sur une table horizontale.

L'une des extrémités du ressort est soudée en un point A et l'autre extrémité est fixée à un solide S de centre d'inertie G de masse m=100g.

*Figure : ressort fixé en A, solide (S), axe d'origine O*

**1.** Le solide S qu'on assimile à un point matériel peut glisser sans frottement sur la table.

On écarte le solide S de sa position d'équilibre d'une distance $x_0$ puis on le lance, en ce point, avec une vitesse $V_0$ dans le sens négatif de l'axe Ox de module $V_0$=0,8m/s à un instant qu'on prendra comme origine des dates. Le mouvement de S sera étudié dans un repère galiléen $(O,\vec{i})$ dont l'origine O coïncide avec la position du centre d'inertie G à l'équilibre.

**1.1.** A une date t quelconque, le centre d'inertie G de S a une élongation x et une vitesse instantanée v.

Etablir l'expression de l'énergie mécanique E du système (solide S, ressort R, terre) en fonction de x, v, K et m.

**1.2.** Montrer que cette énergie mécanique E est constante.

Exprimer sa valeur en fonction de K, m, $x_0$ et $V_0$.

**1.3.** En déduire la nature du mouvement de G.

**2.** A l'aide d'un système convenable on mesure l'abscisse instantanée x de S pour différentes valeurs de l'énergie cinétique du centre d'inertie G de S.

Les résultats des mesures ont permis de tracer la courbe $x^2=f(Ec)$.

*Figure : droite décroissante $x^2$ ($m^2$) en fonction de Ec (mJ), de $2,5.10^{-3}$ sur l'axe des ordonnées à 50 mJ sur l'axe des abscisses*

*D'après la courbe :* la droite coupe l'axe des ordonnées en $x^2 = 2{,}5 \times 10^{-3}\ \text{m}^2$ et l'axe des abscisses en $E_c = 50\ \text{mJ}$.

**2.1.** Justifier théoriquement l'allure de la courbe.

**2.2.** En déduire:

- les valeurs de la raideur k et de l'amplitude du mouvement de G.

- la valeur de l'abscisse initiale $x_0$.

**2.3.** Donner l'équation horaire du mouvement de G.

""", r"""
**1.1.** L'expression de E : $E = E_c + E_p$, avec $E_{pp} = 0$ (mouvement horizontal), donc $E_p = E_{pe}$ et
$$E = \frac{1}{2}mv^2 + \frac{1}{2}Kx^2$$

**1.2.** Montrons que E est constante : $\Delta E = \sum W_{\vec{F}_{int.n.c}} + \sum W_{\vec{F}_{ext}} = W_{\vec{R}} = 0$ (frottements négligeables, $\vec{R}$ perpendiculaire au déplacement).

$\Delta E = 0 \Rightarrow E_{mf} = E_{mi} \Rightarrow E = cste$. À $t = 0$ : $x = x_0$ et $v = V_0$, donc
$$E = \frac{1}{2}mV_0^2 + \frac{1}{2}Kx_0^2$$

**1.3.** Nature du mouvement de G : $E = \dfrac{1}{2}mv^2 + \dfrac{1}{2}Kx^2$ et $E = cste \Rightarrow \dfrac{dE}{dt} = 0$ :
$$\frac{1}{2}m(2vv') + \frac{1}{2}K(2xx') = 0 \Rightarrow mva + Kxv = 0 \Rightarrow v(ma + Kx) = 0$$
$v \neq 0 \Rightarrow ma + Kx = 0 \Rightarrow a + \dfrac{K}{m}x = 0$.

C'est de la forme $x'' + \omega_0^2x = 0$ : équation différentielle du second degré caractérisant le mouvement rectiligne sinusoïdal.

**2.1.** $x^2$ est une fonction affine de $E_c$ : $x^2 = aE_c + b$, avec $b = 2{,}5 \times 10^{-3}$ et $a = \dfrac{0 - 2{,}5 \times 10^{-3}}{(50 - 0) \times 10^{-3}} = -5 \times 10^{-2}$, d'où $x^2 = -5 \times 10^{-2}E_c + 2{,}5 \times 10^{-3}$, soit $E_c = -20x^2 + 50 \times 10^{-3}$.

Théoriquement, $E = E_c + \dfrac{1}{2}Kx^2 = cste \Rightarrow E_c = E - \dfrac{1}{2}Kx^2$ : $E_c$ est une fonction affine décroissante de $x^2$, ce qui justifie l'allure de la courbe.

**2.2.** $E_c = E - \dfrac{1}{2}Kx^2$. Par identification : $\dfrac{1}{2}K = 20 \Rightarrow K = 40\ \text{N/m}$ ; $E = \dfrac{1}{2}Kx_m^2 = 50 \times 10^{-3}\ \text{J} \Rightarrow x_m = 5\ \text{cm}$.

L'abscisse initiale : $x_0 = \sqrt{x_m^2 - \dfrac{V_0^2}{\omega_0^2}} = \sqrt{(5 \times 10^{-2})^2 - \dfrac{0{,}8^2}{20^2}} \Rightarrow x_0 = 3 \times 10^{-2}\ \text{m}$.

**2.3.** L'équation horaire du mouvement : $x = x_m\cos(\omega_0t + \varphi)$, avec $x_m = 5 \times 10^{-2}\ \text{m}$ et $\omega_0 = \sqrt{\dfrac{K}{m}} = \sqrt{\dfrac{40}{0{,}1}} = 20\ \text{rad/s}$.

À $t = 0$ : $x_0 = x_m\cos\varphi \Rightarrow \cos\varphi = \dfrac{x_0}{x_m} = \dfrac{3}{5} \Rightarrow \varphi \approx 0{,}93\ \text{rad}$ ou $\varphi \approx -0{,}93\ \text{rad}$.

Or $V_0 = -x_m\omega_0\sin\varphi < 0 \Rightarrow \sin\varphi > 0 \Rightarrow \varphi \approx 0{,}93\ \text{rad}$, alors
$$x = 5 \times 10^{-2}\cos(20t + 0{,}93) \quad (\text{en m})$$
""", OSC, "fichier")

_add("bac-c-2017-sn-pc-ex4", r"""
**Exercice 4 (4pts)**

On considère le dispositif de Young représenté ci-contre :

$S_1$ et $S_2$ sont deux sources lumineuses ponctuelles distantes de a = 2,5 mm. Le plan (P) de l'écran d'observation parallèle à $S_1S_2$ est situé à la distance D = 1,5 m du milieu I du segment $S_1S_2$ ; le point O est la projection orthogonale de I sur (P).

Sur la droite perpendiculaire à IO au point O et parallèle à $S_1S_2$, un point M est repéré par sa distance x du point O (x est l'abscisse de M sur un axe orienté colinéaire à cette droite).

*Figure : source S, fentes $S_1$ et $S_2$ distantes de a, milieu I, écran (P) à la distance D, point M d'abscisse x*

**1.** La source S émet une radiation monochromatique de longueur d'onde λ.

**1.1.** Décrire ce que l'on observe sur l'écran.

**1.2.** Etablir, en fonction de a, x et D, l'expression de la différence de marche δ au point M

NB : x et a étant petits devant D on supposera que $S_1M + S_2M = 2D$.

**1.3.** Donner l'expression de l'interfrange i en fonction de a, D et λ. Calculer la longueur d'onde λ sachant que i = 0,3 mm.

**1.4.** Quelle est la nature des franges dont les milieux sont respectivement situés à $x_1$=1,2mm et à $x_2$=1,05mm du milieu de la frange centrale.

**2.** La source S émet maintenant deux radiations verte et rouge de longueur d'onde respective $λ_1$= 0,5µm et $λ_2$ = 0,75µm.

**2.1.** A quelle distance de la frange centrale observe-t-on la première coïncidence entre franges brillantes.

**2.2.** Quelle est la nature des franges qui coïncident au point $M_1$ tel que : $OM_1$ = 1,8 mm.

**3.** La source S émet à présent de la lumière blanche que l'on supposera composée de toutes les radiations de longueur d'onde λ telle que 0,4 µm ≤ λ ≤ 0,8µm.

**3.1.** Qu'observe-t-on sur l'écran? Justifier brièvement la réponse.

**3.2.** Quelles sont les longueurs d'onde des radiations qui présentent une frange sombre au point $M_1$ d'abscisse x=1,8 mm.

""", r"""
**1.1.** Sur l'écran, en face de la zone d'interférence, on observe un système de franges alternativement brillantes et obscures, avec une frange centrale brillante.

**1.2.** L'expression de δ. Soit $A_1$ et $A_2$ les projections de $S_1$ et $S_2$ sur la droite (OM) :
- dans le triangle $S_1A_1M$ : $d_1^2 = D^2 + \left(x - \dfrac{a}{2}\right)^2$ ;
- dans le triangle $S_2A_2M$ : $d_2^2 = D^2 + \left(x + \dfrac{a}{2}\right)^2$.

Donc $d_2^2 - d_1^2 = 2ax \Rightarrow (d_2 - d_1)(d_2 + d_1) = 2ax \Rightarrow d_2 - d_1 = \dfrac{2ax}{d_2 + d_1}$ ; comme $d_2 + d_1 = S_2M + S_1M = 2D$ :
$$\delta = d_2 - d_1 = \frac{ax}{D}$$
(Deuxième méthode : $\tan\alpha = \dfrac{x}{D}$ et $\sin\alpha = \dfrac{\delta}{a}$ ; l'angle α étant très petit, $\dfrac{\delta}{a} = \dfrac{x}{D} \Rightarrow \delta = \dfrac{ax}{D}$.)

**1.3.** L'interfrange est $i = \dfrac{\lambda D}{a}$.

Calcul de λ : $\lambda = \dfrac{ia}{D} = \dfrac{0{,}3 \times 10^{-3} \times 2{,}5 \times 10^{-3}}{1{,}5} = 0{,}5 \times 10^{-6}\ \text{m} = 0{,}5\ \mu\text{m}$.

**1.4.** Nature des franges :
- $p_1 = \dfrac{x_1}{i} = \dfrac{1{,}2}{0{,}3} = 4$ : la frange d'abscisse $x_1$ est donc brillante ;
- $p_2 = \dfrac{x_2}{i} = \dfrac{1{,}05}{0{,}3} = 3{,}5$ : la frange d'abscisse $x_2$ est obscure.

**2.1.** Position de la première coïncidence : $x_1 = x_2 \Rightarrow k_1\lambda_1 = k_2\lambda_2 \Rightarrow \dfrac{k_1}{k_2} = \dfrac{\lambda_2}{\lambda_1} = \dfrac{0{,}75}{0{,}5} = \dfrac{3}{2}$.

La première coïncidence a lieu entre les franges brillantes d'ordre 3 de $\lambda_1$ et d'ordre 2 de $\lambda_2$, à l'abscisse $x = 3i_1 = 3 \times 0{,}3 \times 10^{-3} = 0{,}9 \times 10^{-3}\ \text{m}$.

**2.2.** Nature des franges en $M_1$ : $p_1 = \dfrac{OM_1}{i_1} = \dfrac{1{,}8}{0{,}3} = 6$ ; $p_2 = \dfrac{OM_1}{i_2}$ avec $i_2 = \dfrac{D\lambda_2}{a} = 0{,}45\ \text{mm}$, donc $p_2 = \dfrac{1{,}8}{0{,}45} = 4$. Les franges qui coïncident en $M_1$ sont brillantes (deuxième coïncidence).

**3.1.** Sur l'écran, en face de la zone d'interférence, on observe une frange centrale blanche qui résulte de la superposition des franges centrales brillantes de toutes les radiations. De part et d'autre de cette frange, on observe des franges irisées, puis un blanc grisâtre appelé blanc d'ordre supérieur.

**3.2.** Les longueurs d'onde présentant une frange sombre en $M_1$ :
$$x = (2k + 1)\frac{D\lambda}{2a} \Rightarrow \lambda = \frac{2ax}{(2k + 1)D} = \frac{6 \times 10^{-6}}{2k + 1}\ \text{m}, \ \text{soit} \ \lambda = \frac{6}{2k + 1}\ (\mu\text{m})$$
$0{,}4\ \mu\text{m} \leq \lambda \leq 0{,}8\ \mu\text{m} \Rightarrow 0{,}4 \leq \dfrac{6}{2k + 1} \leq 0{,}8 \Rightarrow 7{,}5 \leq 2k + 1 \leq 15 \Rightarrow 3{,}25 \leq k \leq 7$.

Les longueurs d'onde cherchées sont les suivantes :

| k | 4 | 5 | 6 | 7 |
|---|---|---|---|---|
| λ (µm) | 0,67 | 0,55 | 0,46 | 0,4 |
""", OPT, "fichier", note="Le fichier écrit 0,54 µm pour k = 5 ; 6/11 = 0,545, arrondi à 0,55 µm.")

_add("bac-c-2017-sn-pc-ex5", r"""
**Exercice 5 (5,25pts)**

**1.** Un dipôle électrique $D_1$ est constitué d'une bobine de résistance R et d'inductance L. L'étude expérimentale de la variation de la d.d.p u aux bornes de $D_1$ en fonction de l'intensité du courant I, conduit :

• En courant continu à la courbe 1.

• En courant alternatif de fréquence N à la courbe 2 (voir document 1).

*Figure : document 1, courbes 1 et 2, droites passant par l'origine, u en fonction de I*

*D'après le document 1 :* la courbe 1 passe par le point ($0{,}9\ \text{A}$ ; $9\ \text{V}$) et la courbe 2 par le point ($0{,}3\ \text{A}$ ; $12\ \text{V}$) (lectures du corrigé).

**1.1.** Les deux courbes ne sont pas confondues : indiquer le nom du phénomène qui en est la cause.

**1.2.** Déduire des deux courbes les valeurs numériques de la résistance R et de l'impédance $Z_1$ du dipôle $D_1$.

**2.** On associe en série et dans l'ordre suivant un résistor de résistance r=26Ω, le dipôle $D_1$ et un condensateur de capacité C. Le dipôle ainsi constitué est appelé $D_2$.

On applique aux bornes de $D_2$ une d.d.p u(t) de fréquence N, d'expression $u(t)=U_m\sin(ωt+φ)$.

Le dipôle $D_2$ est alors traversé par un courant d'intensité i(t).

Afin de visualiser les courbes représentant u(t) et i(t), on utilise un oscilloscope bicourbe.

**2.1.** Aux bornes de quel dipôle doit-on brancher l'oscilloscope pour visualiser:

• La courbe représentant u(t) ?

• La courbe représentant i(t) ?

Faire un schéma du montage permettant de visualiser simultanément les deux courbes.

*Figure : document 2, oscillogramme de deux sinusoïdes, sensibilités 5V par division et $0,25.10^{-2}$ s par division*

**2.2.** Le document 2 ci-contre représente l'oscillogramme obtenu.

*D'après le document 2 :* la période occupe 8 divisions ; la courbe de plus grande amplitude ($3{,}5$ div) est en avance de $0{,}8$ division sur l'autre ($2$ div) (lectures du corrigé).

**2.2.1.** En déduire:

• Laquelle des deux grandeurs est en avance de phase sur l'autre ? Justifier la réponse.

• La valeur numérique du déphasage entre u(t) et i(t).

• Les valeurs numériques de $U_m$, $I_m$ et N.

• Les expressions numériques de u(t) et i(t).

**2.2.2.** Calculer l'impédance $Z_2$ du dipôle $D_2$.

**2.3.** On considère le dipôle $D_1$ comme étant l'association en série du résistor de résistance R et une bobine d'inductance L.

**2.3.1.** En utilisant la construction de Fresnel, établir l'expression littérale de l'impédance $Z_2$ de $D_2$.

**2.3.2.** Déduire de la construction précédente, l'expression littérale de l'impédance $Z_1$.

Calculer L.

**2.3.3.** Calculer C.

""", r"""
**1.1.** C'est le phénomène d'auto-induction, qui apparaît dans la bobine alimentée par le courant alternatif.

**1.2.** D'après la droite (1) : $R = \dfrac{U}{I} = \dfrac{9}{0{,}9} = 10\ \Omega$. D'après la droite (2) : $Z_1 = \dfrac{U}{I} = \dfrac{12}{0{,}3} = 40\ \Omega$.

**2.1.** Pour visualiser la courbe u(t), on doit brancher l'oscilloscope aux bornes de $D_2$. Pour visualiser la courbe i(t), on doit le brancher aux bornes du résistor ($u_r = ri$).

Schéma : le résistor r, le dipôle $D_1$ (R, L) et le condensateur C en série aux bornes du générateur ; la masse de l'oscilloscope au point commun au générateur et au résistor ; une voie à l'autre borne du résistor ($u_r(t)$), l'autre voie à l'autre borne du générateur ($u(t)$).

**2.2.1.** La sensibilité verticale étant la même pour les deux courbes, on constate que la tension u(t) (dont l'amplitude est la plus grande) est en avance de phase sur $u_r(t)$, donc sur i(t), car elle s'annule la première et atteint ses valeurs maximale et minimale avant $u_r$.
- Le déphasage entre u(t) et i(t) : $\varphi = \varphi_{u/i} = \dfrac{2\pi\Delta t}{T} = \dfrac{2\pi \times 8 \times 0{,}25 \times 10^{-3}}{2 \times 10^{-2}} \Rightarrow \varphi = \dfrac{\pi}{5}\ \text{rad}$.
- $U_m = 3{,}5 \times 5 = 17{,}5\ \text{V}$ ; $I_m = \dfrac{U_{mr}}{r} = \dfrac{2 \times 5}{26} \approx 0{,}385\ \text{A}$ ; $N = \dfrac{1}{T} = \dfrac{1}{2 \times 10^{-2}} = 50\ \text{Hz}$.
- Les expressions de u(t) et i(t) : $u(t) = U_m\sin(\omega t + \varphi) = 17{,}5\sin\left(100\pi t + \dfrac{\pi}{5}\right)$ ; $i(t) = I_m\sin(\omega t) = 0{,}385\sin(100\pi t)$.

**2.2.2.** $Z_2 = \dfrac{U_m}{I_m} = \dfrac{17{,}5}{0{,}385} \approx 45{,}5\ \Omega$.

**2.3.1.** Construction de Fresnel (origine des phases : i) : on porte, en phase avec i, les vecteurs $rI_m$ puis $RI_m$ ; perpendiculairement, en avance de $\dfrac{\pi}{2}$, le vecteur $L\omega I_m$ ; en retard de $\dfrac{\pi}{2}$, le vecteur $\dfrac{I_m}{C\omega}$. La somme est le vecteur $Z_2I_m$, qui fait l'angle φ avec l'axe des phases :
$$Z_2 = \sqrt{(R + r)^2 + \left(L\omega - \frac{1}{C\omega}\right)^2}$$

**2.3.2.** De la même construction, le vecteur associé à $D_1$ est la somme de $RI_m$ et de $L\omega I_m$ : $Z_1 = \sqrt{R^2 + (L\omega)^2}$.

Calcul de L : $Z_1^2 - R^2 = L^2\omega^2 \Rightarrow L = \dfrac{1}{\omega}\sqrt{Z_1^2 - R^2} = \dfrac{1}{100\pi}\sqrt{1600 - 100} \Rightarrow L \approx 0{,}123\ \text{H}$.

**2.3.3.** Calcul de C : $\tan\varphi = \dfrac{L\omega - \frac{1}{C\omega}}{R + r} \Rightarrow L\omega - \dfrac{1}{C\omega} = (R + r)\tan\varphi \Rightarrow \dfrac{1}{C\omega} = L\omega - (R + r)\tan\varphi$, d'où
$$C = \frac{1}{\omega[L\omega - (R + r)\tan\varphi]} = \frac{1}{100\pi\left(0{,}123 \times 100\pi - 36\tan\frac{\pi}{5}\right)} \approx 2{,}55 \times 10^{-4}\ \text{F}$$
""", RLC, "fichier", note="Le schéma du montage (2.1) et la construction de Fresnel (2.3.1) sont décrits en mots. Avec L = 0,1233 H, le calcul donne C ≈ 2,53.10^-4 F ; le fichier, avec L arrondi à 0,123 H, trouve 2,55.10^-4 F. Les données ne sont pas tout à fait cohérentes : avec ces valeurs de R + r, L et C, Z2 vaudrait environ 38 Ω et non 45,5 Ω.")


# ═══════════════════════════════ C 2017 — session complémentaire ══════════════
# Fichier PC_C_2017_sc_corrige.pdf : « Correction Bac C 2017 Session
# Complémentaire », avec barème, sans restriction d'usage → corrigés transcrits.

_add("bac-c-2017-sc-pc-ex1", r"""
**Exercice 1 (3,5pts)**

On dispose de 2 alcools isomères de formule $C_4H_{10}O$. La chaîne carbonée de ces alcools est linéaire.

**1.** Ecrire les formules semi-développées de deux alcools qui répondent à cette formule brute.

**2.** On réalise l'oxydation ménagée de ces deux alcools $A_1$ et $A_2$ par une solution de permanganate de potassium en milieu acide. $A_1$ conduit à un corps organique $B_1$. $A_2$ conduit à un corps organique $B_2$. $B_1$ et $B_2$ réagissent positivement avec la DNPH. Quel est le groupe mis en évidence par ce test? Cette expérience suffit-elle pour déterminer les formules de $B_1$ et $B_2$ ? Justifier.

**3.** Les composés $B_1$ et $B_2$ sont soumis au réactif de Fehling ; seul le composé $B_2$ donne un précipité rouge brique avec ce test. Déduire les fonctions de $B_1$ et $B_2$. En déduire la classe des alcools $A_1$ et $A_2$?

**4.** Donner le nom et la formule semi-développée de $A_1$, $A_2$, $B_1$ et $B_2$.

**5.** Les deux alcools sont obtenus par hydratation d'un composé C. Préciser la f.s.d, le nom et la fonction du composé C.

""", r"""
**1.** Les formules semi-développées des alcools de formule $C_4H_{10}O$ à chaîne linéaire :
$$CH_3-CH_2-CH_2-CH_2OH \quad ; \quad CH_3-CHOH-CH_2-CH_3$$

**2.** $A_1 + [O] \rightarrow B_1$ et $A_2 + [O] \rightarrow B_2$ ; avec la DNPH, le test est positif (+).

Le groupe mis en évidence par cette expérience est le groupe carbonyle. Cette expérience ne suffit pas pour déterminer $B_1$ et $B_2$, car le test est positif avec les deux (aldéhyde et cétone).

**3.** $B_1$ + réactif de Fehling : test négatif, donc $B_1$ est une cétone ; $B_2$ + réactif de Fehling : précipité rouge brique, donc $B_2$ est un aldéhyde.

Par conséquence, $A_1$ est un alcool secondaire et $A_2$ est un alcool primaire.

**4.** Nom et formule semi-développée de $A_1$, $A_2$, $B_1$ et $B_2$ :
- $A_1$ : $CH_3-CHOH-CH_2-CH_3$, butan-2-ol ;
- $A_2$ : $CH_3-CH_2-CH_2-CH_2OH$, butan-1-ol ;
- $B_1$ : $CH_3-CO-CH_2-CH_3$, butan-2-one (butanone) ;
- $B_2$ : $CH_3-CH_2-CH_2-CHO$, butanal.

**5.** Le composé C : f.s.d. $CH_3-CH_2-CH=CH_2$ ; nom : but-1-ène ; fonction : alcène.
""", ORG, "fichier", note="Le fichier parle du réactif de Schiff en 3 ; l'énoncé donne le réactif de Fehling, que l'on garde. La fonction du composé C, illisible dans le fichier, est écrite (alcène).")

_add("bac-c-2017-sc-pc-ex2", r"""
**Exercice 2 (3,5pts)**

Toutes les expériences sont réalisées à 25°C.

On considère les acides $A_1H$, $A_2H$ et $A_3H$ dont les solutions aqueuses sont respectivement $S_1$, $S_2$ et $S_3$.

On dose, séparément, un volume Va = 20 mL, de chacune de ces solutions avec la même solution aqueuse d'hydroxyde de sodium de concentration molaire $C_B$. Le volume de la base ajoutée à l'équivalence est noté $V_{BE}$.

Les données et les résultats des mesures effectuées sont consignés dans le tableau suivant:

| Solution | S1 | S2 | S3 |
|---|---|---|---|
| Concentration molaire | $C_1$ | $C_2 = 2C_3$ | $C_3$ |
| pH initial | 3,4 | 2,0 | 2,0 |
| $V_{BE}$ en mL | 10 | 20 | 10 |

**1.** Ecrire l'équation bilan de la réaction d'un acide AH avec l'hydroxyde de sodium.

**2.1.** Trouver la relation entre les concentrations $C_1$ et $C_2$ d'une part et $C_1$ et $C_3$ d'autre part.

**2.2.** Déduire que $A_3H$ est l'acide le plus fort.

**3.** On procède à la dilution au dixième des solutions $S_1$, $S_2$ et $S_3$ de façon à obtenir respectivement les solutions $S_1'$, $S_2'$ et $S_3'$. Les résultats de la mesure du pH des solutions obtenues sont consignés dans le tableau ci-contre:

| Solution | $S_1'$ | $S_2'$ | $S_3'$ |
|---|---|---|---|
| pH | 3,9 | 2,5 | 3,0 |

**3.1.** Montrer que la variation du pH d'une solution d'un acide fort dilué au dixième est égale à 1. En déduire que $A_3H$ est un acide fort.

**3.2.** Justifier que les acides $A_1H$ et $A_2H$ sont des acides faibles.

**4.** Calculer les concentrations molaires $C_3$ et $C_B$. En déduire les valeurs de $C_1$ et de $C_2$.

""", r"""
**1.** Équation du dosage : $AH + OH^- \rightarrow A^- + H_2O$

**2.1.** À l'équivalence : $\dfrac{n_a}{1} = \dfrac{n_{bE}}{1}$.

La relation entre $C_1$ et $C_2$ : $C_1V_a = C_BV_{BE1}$ et $C_2V_a = C_BV_{BE2} \Rightarrow \dfrac{C_1}{C_2} = \dfrac{V_{BE1}}{V_{BE2}} = \dfrac{10}{20} \Rightarrow C_2 = 2C_1$.

La relation entre $C_1$ et $C_3$ : $C_1V_a = C_BV_{BE1}$ et $C_3V_a = C_BV_{BE3} \Rightarrow \dfrac{C_1}{C_3} = \dfrac{V_{BE1}}{V_{BE3}} = \dfrac{10}{10} \Rightarrow C_1 = C_3$.

**2.2.**
- $C_2 = 2C_3 \Rightarrow C_3 < C_2$ et $pH_2 = pH_3$ : alors $A_3H$ est plus fort que $A_2H$ ;
- $C_1 = C_3$ et $pH_3 < pH_1$ : alors $A_3H$ est plus fort que $A_1H$.

Donc $A_3H$ est l'acide le plus fort.

**3.1.** Variation du pH pour un acide fort : $\Delta pH = pH - pH_0$, avec $pH_0 = -\log C_0$ et $pH = -\log C$, où $C = \dfrac{C_0}{n}$ :
$$\Delta pH = -\log\frac{C_0}{n} + \log C_0 = \log n \ ; \quad n = 10 \Rightarrow \Delta pH = \log 10 = 1$$
Par conséquence : $\Delta pH_3 = 3 - 2 = 1$, donc $A_3H$ est un acide fort.

**3.2.** Comme $\Delta pH_1 = \Delta pH_2 = 0{,}5 \neq 1$, $A_1H$ et $A_2H$ sont des acides faibles.

**4.** $C_3 = 10^{-pH_3} = 10^{-2}\ \text{mol/L}$ ; $C_B = \dfrac{C_3V_a}{V_{BE3}} = \dfrac{10^{-2} \times 20}{10} = 2 \times 10^{-2}\ \text{mol/L}$.

$C_1 = C_3 = 10^{-2}\ \text{mol/L}$ ; $C_2 = 2C_3 = 2 \times 10^{-2}\ \text{mol/L}$.
""", AB, "fichier")

_add("bac-c-2017-sc-pc-ex3", r"""
**Exercice 3 (4pts)**

On donne g=10m/s²

On dispose d'un plan incliné dont la ligne de plus grande pente AB fait un angle α=30° avec l'horizontale. A l'instant choisi pour origine des dates un solide S, supposé ponctuel de masse m=100g, est lancé vers le haut, à partir du point A avec une vitesse $\vec{V_A}$ de direction parallèle à AB et de valeur 4m/s. La durée de la monté sur ce plan est $t_1$, l'axe des espaces est $\overline{AB}$. Une force de frottement $\vec{f}$, dirigé en sens contraire du mouvement, s'exerce à la montée et à la descente et on suppose qu'elle vaut toujours la même valeur. On enregistre le mouvement de ce solide pendant des intervalles de temps successifs et égaux θ=50ms.

*Figure : plan incliné AB faisant l'angle α avec l'horizontale*

Le document suivant représente une partie de cet enregistrement lors de la montée.

*Figure : enregistrement des positions $M_0$ à $M_6$, sens du déplacement, échelle 10cm*

*D'après l'enregistrement :* $M_0M_1 = 19\ \text{cm}$ ; $M_1M_2 = 17\ \text{cm}$ ; $M_2M_3 = 15\ \text{cm}$ ; $M_3M_4 = 13\ \text{cm}$ ; $M_4M_5 = 11\ \text{cm}$ ; $M_5M_6 = 9\ \text{cm}$ (mesures du corrigé).

**1.1.** Déterminer la nature du mouvement et donner les caractéristiques de l'accélération $\vec{a_1}$ de S pendant la montée.

**1.2.** Exprimer la mesure algébrique sur l'axe $\overline{AB}$ de la vitesse $\vec{V}$ du mobile en fonction du temps et établir l'équation horaire de S pendant la montée.

**1.3.** Calculer la durée $t_1$ et la valeur f de la force de frottement.

**1.4.** Donner les caractéristiques de l'accélération $\vec{a_2}$ de S pendant la descente.

**2.** Deux élèves ont représenté la mesure algébrique, sur l'axe $\overline{AB}$, de la vitesse $\vec{V}$ du mobile S en fonction du temps pendant la montée et le début de la descente. Ils ont donné deux graphiques : l'un est exact, l'autre est faut. Sachant que l'un des élèves a oublié de faire intervenir la force de frottement pendant la descente : Quel est le graphe exact ? Pourquoi ?

*Figure : fig1 et fig2, valeur algébrique de la vitesse en fonction du temps, partant de $V_A$=4 et s'annulant en $t_1$*

""", r"""
**1.1.** Nature du mouvement. Distances parcourues pendant les mêmes intervalles de temps θ :

| $M_0M_1$ | $M_1M_2$ | $M_2M_3$ | $M_3M_4$ | $M_4M_5$ | $M_5M_6$ |
|---|---|---|---|---|---|
| 19 cm | 17 cm | 15 cm | 13 cm | 11 cm | 9 cm |

La différence entre deux distances consécutives est constante, $-2\ \text{cm}$ : c'est une suite arithmétique de raison r, donc le mouvement est rectiligne uniformément varié (retardé).

Caractéristiques de $\vec{a}_1$ :
- direction : parallèle à la droite AB ;
- sens : de B vers A ;
- norme : $a_1 = \dfrac{r}{\theta^2} = -\dfrac{2 \times 10^{-2}}{(50 \times 10^{-3})^2} = -8\ \text{m/s}^2$ (valeur algébrique sur l'axe AB).

**1.2.** La valeur algébrique de V et l'équation horaire : $V = a_1t + V_A \Rightarrow V = -8t + 4$ ; $x = \dfrac{1}{2}a_1t^2 + V_At + x_A \Rightarrow x = -4t^2 + 4t$.

**1.3.** Calcul de $t_1$ (la montée) : $V = 0 \Rightarrow t_1 = 0{,}5\ \text{s}$.

En appliquant la R.F.D. : $\sum \vec{F}_{app} = m\vec{a}_1$ ; en projetant sur l'axe AB : $-mg\sin\alpha - f = ma_1 \Rightarrow f = -m(g\sin\alpha + a_1)$.

Application numérique : $f = -0{,}1 \times (10 \times 0{,}5 - 8) = 0{,}3\ \text{N}$.

**1.4.** Caractéristiques de $\vec{a}_2$ :
- direction : parallèle à la droite AB ;
- sens : de B vers A ;
- norme : en appliquant la R.F.D., $\sum \vec{F}_{app} = m\vec{a}_2$ ; en projetant sur l'axe AB (la force de frottement est maintenant dirigée vers le haut) : $-mg\sin\alpha + f = ma_2 \Rightarrow a_2 = -g\sin\alpha + \dfrac{f}{m}$.

Application numérique : $a_2 = -10 \times 0{,}5 + \dfrac{0{,}3}{0{,}1} \Rightarrow a_2 = -2\ \text{m/s}^2$, soit une norme $a_2 = 2\ \text{m/s}^2$.

**2.** Le graphe de la figure (2) est exact, car pendant la descente sa pente est moins importante que dans le graphe de la figure (1) : avec le frottement, $|a_2| = 2\ \text{m/s}^2$, alors que sans frottement on aurait $|a_2| = g\sin\alpha = 5\ \text{m/s}^2$.
""", CH, "fichier")

_add("bac-c-2017-sc-pc-ex4", r"""
**Exercice 4 (5pts)**

Un faisceau homocinétique de particules de charge positive q, de masse m, pénètre dans une chambre à vide par un petit trou O avec la vitesse $\vec{V_0}$ (voir figure).

**1.** Dans une première expérience on crée dans la chambre un champ électrique uniforme $\vec{E} = E\vec{j}$.

**1.1.** Montrer que le mouvement de chaque particule s'effectue dans le plan $(O;\vec{i};\vec{j})$. Etablir l'équation de la trajectoire. Représenter son allure.

**1.2.** Soit $\vec{V_1}$ La vitesse des particules à la sortie du champ $\vec{E}$. Déterminer les coordonnées de $\vec{V_1}$.

En déduire l'expression de $tanα_1$ en fonction de q, m, E, l et $V_0$ ($α_1$ étant la déviation angulaire subie par les particules).

**1.3.** Exprimer le quotient $\dfrac{q}{mV_0^2}$ en fonction de E, l et $α_1$ ($α_1$ petit).

*Figure : plaques $P_1$ et $P_2$ de longueur l, repère $(O, \vec{i}, \vec{j}, \vec{k})$, vitesse $\vec{V_0}$*

**2.** Dans une deuxième expérience on crée dans la chambre un champ magnétique uniforme d'intensité B tel que $\vec{B} = B\vec{k}$

**2.1.** Dans quel plan s'effectue le mouvement des particules ?

**2.2.** Montrer que chaque particule décrit un arc de cercle $s=\widehat{OM}$ de rayon r selon un mouvement uniforme. Représenter l'allure de la trajectoire.

**2.3.** La déviation angulaire $α_2$ est suffisamment petite.

Exprimer alors le quotient $\dfrac{q}{mV_0}$ en fonction de $α_2$, B et l.

**3.** Calculer $V_0$ puis la charge massique $\dfrac{q}{m}$ d'une particule.

A.N: $E=10^4V/m$ ; $B=2.10^{-2}T$ ; $α_1=α_2$=0,096rad ; l=0,2m.

""", r"""
**1.1.** Conditions initiales : $x_0 = 0$, $y_0 = 0$, $z_0 = 0$ ; $V_{0x} = V_0$, $V_{0y} = 0$, $V_{0z} = 0$.

R.F.D. : $\sum \vec{F}_{app} = m\vec{a} \Rightarrow q\vec{E} = m\vec{a}$ (poids négligeable) :
- $a_x = 0$ : mouvement rectiligne uniforme suivant Ox ;
- $a_y = \dfrac{F}{m} = \dfrac{qE}{m} = cte$ : mouvement rectiligne uniformément varié suivant Oy ;
- $a_z = 0$ et $V_{0z} = 0$ : pas de mouvement suivant Oz.

Donc le mouvement s'effectue dans le plan $(O, \vec{i}, \vec{j})$ :
$$x = V_0t \quad ; \quad y = \frac{1}{2}at^2 = \frac{qE}{2m}t^2 \quad \Rightarrow \quad y = \frac{qE}{2mV_0^2}x^2$$
La trajectoire est une branche de parabole, tournée vers les y positifs (vers $\vec{E}$).

**1.2.** Au point de sortie : $x_1 = l \Rightarrow t_1 = \dfrac{l}{V_0}$, d'où
$$V_{1x} = V_0 \quad ; \quad V_{1y} = a_yt_1 = \frac{qEl}{mV_0} \quad ; \quad \tan\alpha_1 = \frac{V_{1y}}{V_{1x}} = \frac{qEl}{mV_0^2}$$

**1.3.** $\alpha_1$ est petit, donc $\alpha_1 = \tan\alpha_1 = \dfrac{qEl}{mV_0^2} \Rightarrow \dfrac{q}{mV_0^2} = \dfrac{\alpha_1}{El}$ (1)

**2.1.** Conditions initiales : $x_0 = y_0 = z_0 = 0$ ; $V_{0x} = V_0$, $V_{0y} = 0$, $V_{0z} = 0$. La force magnétique $q\vec{V} \wedge \vec{B}$ est perpendiculaire à $\vec{B} = B\vec{k}$ : $a_z = 0 \Rightarrow V_z = V_{0z} = 0$ (pas de mouvement suivant Oz).

Donc le mouvement s'effectue dans le plan $(O, \vec{i}, \vec{j})$.

**2.2.** En appliquant la R.F.D. : $\sum \vec{F}_{app} = m\vec{a} \Rightarrow \vec{F}_m = m\vec{a}$.
- En projetant suivant la tangente : $ma_t = 0$ ; $m \neq 0 \Rightarrow a_t = 0$ : le mouvement est uniforme.
- En projetant suivant la normale : $ma_n = F \Rightarrow a_n = \dfrac{qV_0B}{m} = cte$ : mouvement circulaire de rayon $r = \dfrac{mV_0}{qB}$.

Donc le mouvement est circulaire uniforme ; la trajectoire dans le champ est un arc de cercle $\widehat{OM}$, puis une droite à la sortie.

**2.3.** $\sin\alpha_2 = \dfrac{l}{r} = \dfrac{qBl}{mV_0}$ ; $\alpha_2$ est petit, donc $\alpha_2 = \sin\alpha_2 = \dfrac{qBl}{mV_0} \Rightarrow \dfrac{q}{mV_0} = \dfrac{\alpha_2}{Bl}$ (2)

**3.** Calcul de $V_0$, d'après les relations (1) et (2), avec $\alpha_1 = \alpha_2$ :
$$\frac{q}{mV_0} \times \frac{mV_0^2}{q} = \frac{\alpha_2}{Bl} \times \frac{El}{\alpha_1} \Rightarrow V_0 = \frac{E}{B} = \frac{10^4}{2 \times 10^{-2}} = 5 \times 10^5\ \text{m/s}$$
D'après (2) : $\dfrac{q}{m} = \dfrac{V_0\alpha_2}{Bl} = \dfrac{0{,}096 \times 5 \times 10^5}{0{,}2 \times 2 \times 10^{-2}} = 1{,}2 \times 10^7\ \text{C/kg}$.
""", MCU, "fichier", chapitres=[LAP], note="Les allures des trajectoires (1.1 et 2.2) sont décrites en mots.")

_add("bac-c-2017-sc-pc-ex5", r"""
**Exercice 5 (4pts)**

Un solénoïde S comprend N=1000 spires de section moyenne S= $15cm^2$, réparties régulièrement sur une longueur l=40cm.

**1.** Un courant continu d'intensité I=0,6A parcourt le fil conducteur du solénoïde S.

Donner les caractéristiques du vecteur champ magnétique $\vec{B}$ crée à l'intérieur du solénoïde.

Faire un schéma sur lequel on précisera le sens du courant et du champ magnétique.

On donne $µ_0 = 4π.10^{-7}$ S.I.

**2.** L'intensité du courant devient nulle en 0,04s suivant une fonction affine.

**2.1.** Quelle est la variation du flux propre?

**2.2.** Calculer l'inductance propre de la bobine. Quelle est la valeur de la force électromotrice d'auto-induction?

**3.** Les variations de l'intensité du courant sont maintenant celles indiquées sur le graphe.

*Figure : graphe I(A) en fonction de t(s) : graduations 0,6 A ; 0,05 s, 0,25 s et 0,35 s*

*D'après le graphe :* I croît linéairement de 0 à $0{,}6\ \text{A}$ entre $0$ et $0{,}05\ \text{s}$, reste égale à $0{,}6\ \text{A}$ jusqu'à $0{,}25\ \text{s}$, puis décroît linéairement jusqu'à 0 à $0{,}35\ \text{s}$.

**3.1.** Calculer les valeurs prises par la f.e.m induite pour:

$t_1 \in [0;0,05]$, $t_2 \in [0,05;0,25]$ et $t_3 \in [0,25;0,35]$.

**3.2.** Représenter les variations de cette f.e.m en fonction du temps.

""", r"""
**1.** Caractéristiques de $\vec{B}$ à l'intérieur du solénoïde (le champ y est uniforme) :
- direction : parallèle à l'axe (Δ) du solénoïde ;
- sens : donné par la règle de la main droite à partir du sens du courant ; on entre par la face sud et on sort par la face nord (de S vers N) ;
- norme : $B = \mu_0nI = 4\pi \times 10^{-7} \times \dfrac{N}{l}I = 4\pi \times 10^{-7} \times \dfrac{1000}{0{,}4} \times 0{,}6 \Rightarrow B \approx 18{,}85 \times 10^{-4}\ \text{T}$.

**2.1.** $\Delta\Phi = \Phi_f - \Phi_i = 0 - NBS = -1000 \times 18{,}85 \times 10^{-4} \times 15 \times 10^{-4} \Rightarrow \Delta\Phi \approx -2{,}8 \times 10^{-3}\ \text{Wb}$.

**2.2.** L'inductance : $L = \dfrac{\mu_0N^2S}{l} = \dfrac{4\pi \times 10^{-7} \times (1000)^2 \times 15 \times 10^{-4}}{40 \times 10^{-2}} \approx 4{,}7 \times 10^{-3}\ \text{H}$.

La f.é.m. d'auto-induction : $e = -\dfrac{\Delta\Phi}{\Delta t} = -\dfrac{-2{,}8 \times 10^{-3}}{0{,}04} \approx 7 \times 10^{-2}\ \text{V} = 70\ \text{mV}$.

**3.1.** Calcul de la f.é.m. induite, $e = -L\dfrac{di}{dt}$ :
- sur $[0 ; 0{,}05]$ : $i_1 = a_1t$, $a_1 = \dfrac{\Delta i}{\Delta t} = \dfrac{0{,}6}{0{,}05} = 12\ \text{A/s}$, $e_1 = -La_1 \approx -56{,}4\ \text{mV}$ ;
- sur $[0{,}05 ; 0{,}25]$ : $i_2 = 0{,}6\ \text{A}$, $a_2 = 0$, $e_2 = 0$ ;
- sur $[0{,}25 ; 0{,}35]$ : $i_3 = a_3t + b$, $a_3 = \dfrac{\Delta i}{\Delta t} = \dfrac{-0{,}6}{0{,}1} = -6\ \text{A/s}$, $e_3 = -La_3 \approx 28{,}2\ \text{mV}$.

**3.2.** Représentation graphique : e (en mV) en fonction de t (en s) est une fonction en paliers : $e = -56{,}4\ \text{mV}$ sur $[0 ; 0{,}05]$, $e = 0$ sur $[0{,}05 ; 0{,}25]$, $e = 28{,}2\ \text{mV}$ sur $[0{,}25 ; 0{,}35]$.
""", IND, "fichier", chapitres=[LAP], note="Les schémas (sens du courant et du champ en 1, graphe de e en 3.2) sont décrits en mots. Le fichier trace le champ vers la gauche, sens qui dépend du sens du courant choisi sur son schéma. Une correction manuscrite du fichier donne e = 70 mV en 2.2, que l'on garde.")


CHECKS = {
    "bac-d-2017-sn-pc-ex1": [
        "close(Rational(1, 10)*100/200, 5*10**-2) and close(Rational(5, 100)*100/200, Rational(25, 1000))",
        "close(Rational(1, 100)*40/20, 2*10**-2)",
        "close((5 - Rational(15, 10))*10**-3/40, Rational(875, 100)*10**-5)",
        "close((Rational(45, 10) - Rational(375, 100))*10**-3/15, 5*10**-5)",
    ],
    "bac-d-2017-sn-pc-ex2": [
        "close(14*7 + 32, 130) and close(14*4 + 18, 14*3 + 32)",
        "close(Rational(25, 100)*20/10, Rational(1, 2)) and close(Rational(1, 2)*10*10**-3*74, Rational(37, 100))",
    ],
    "bac-d-2017-sn-pc-ex4": [
        "close(Rational(3, 10)*10**-3*Rational(25, 10)*10**-3/Rational(3, 2), Rational(5, 10)*10**-6)",
        "close(Rational(105, 100)/Rational(3, 10), Rational(7, 2)) and close(Rational(12, 10)/Rational(3, 10), 4)",
        "close(3*Rational(5, 10)*10**-6*Rational(3, 2)/(Rational(25, 10)*10**-3), Rational(9, 10)*10**-3)",
    ],
    "bac-d-2017-sc-pc-ex2": [
        "close(Rational(10, 20), Rational(1, 2)) and close(10**-2*20/10, 2*10**-2)",
    ],
    "bac-d-2017-sc-pc-ex3": [
        "close(10**4/(2*10**-2), 5*10**5)",
        "close(Rational(96, 1000)*5*10**5/(Rational(2, 10)*2*10**-2), Rational(12, 10)*10**7)",
    ],
    "bac-d-2017-sc-pc-ex4": [
        "abs(N(4*pi*10**-7*500/Rational(4, 10)*Rational(6, 10)) - Rational(942, 1000)*10**-3) < 10**-6",
        "abs(N(50*16*10**-4*pi*4*pi*10**-7*500/Rational(4, 10)*Rational(6, 10)) - Rational(24, 10)*10**-4) < 10**-5",
        "abs(N(Rational(24, 10)*10**-4/Rational(4, 100)) - 6*10**-3) < 10**-4",
        "close(50*16*10**-4*4*10*10**-7*500/Rational(4, 10), 4*10**-4)",
        "close(4*10**-4*10/(4*10**-3), 1) and abs(N(4*10**-4*5/(3*10**-3)) - Rational(67, 100)) < 0.005",
    ],
    "bac-c-2017-sn-pc-ex1": [
        "close(Rational(1, 10)*100/200, 5*10**-2) and close(Rational(5, 100)*100/200, Rational(25, 1000)) and close(10**-2*40/(2*10), 2*10**-2) and close((5 - Rational(15, 10))*10**-3/40, Rational(875, 100)*10**-5)",
    ],
    "bac-c-2017-sn-pc-ex2": [
        "abs(N(10**Rational(-24, 10)) - Rational(398, 100)*10**-3) < 10**-5 and abs(N(10**Rational(-116, 10)) - Rational(251, 100)*10**-12) < 10**-14",
        "abs(N(Rational(24, 10) - log(Rational(398, 100)*10**-3/(Rational(96, 1000)), 10)) - Rational(378, 100)) < 0.005 and close(Rational(1, 10)*25/20, Rational(125, 1000))",
    ],
    "bac-c-2017-sn-pc-ex3": [
        "close(-Rational(25, 10)*10**-3/(50*10**-3), -5*10**-2) and close(2/(5*10**-2), 40) and close(sqrt(2*50*10**-3/40), 5*10**-2)",
        "close(sqrt(40/Rational(1, 10)), 20) and close(sqrt((5*10**-2)**2 - Rational(8, 10)**2/400), 3*10**-2) and abs(N(acos(Rational(3, 5))) - Rational(93, 100)) < 0.005",
    ],
    "bac-c-2017-sn-pc-ex4": [
        "close(Rational(3, 10)*10**-3*Rational(25, 10)*10**-3/Rational(15, 10), Rational(5, 10)*10**-6) and close(Rational(12, 10)/Rational(3, 10), 4) and close(Rational(105, 100)/Rational(3, 10), Rational(35, 10))",
        "close(Rational(15, 10)*Rational(75, 100)*10**-6/(Rational(25, 10)*10**-3), Rational(45, 100)*10**-3) and close(Rational(18, 10)/Rational(45, 100), 4) and close(2*Rational(25, 10)*10**-3*Rational(18, 10)*10**-3/Rational(15, 10), 6*10**-6)",
        "abs(N(Rational(6, 9)) - Rational(67, 100)) < 0.005 and abs(N(Rational(6, 11)) - Rational(55, 100)) < 0.005 and abs(N(Rational(6, 13)) - Rational(46, 100)) < 0.005 and close(Rational(6, 15), Rational(4, 10))",
    ],
    "bac-c-2017-sn-pc-ex5": [
        "close(9/Rational(9, 10), 10) and close(12/Rational(3, 10), 40) and close(2*pi*8*Rational(25, 100)*10**-3/(2*10**-2), pi/5) and abs(N(10/26) - Rational(385, 1000)) < 0.001",
        "abs(N(Rational(175, 10)/Rational(385, 1000)) - Rational(455, 10)) < 0.05 and abs(N(sqrt(1500)/(100*pi)) - Rational(123, 1000)) < 0.001",
        "abs(N(1/(100*pi*(Rational(123, 1000)*100*pi - 36*tan(pi/5)))) - Rational(255, 100)*10**-4) < 3*10**-6",
    ],
    "bac-c-2017-sc-pc-ex2": [
        "close(Rational(10, 20), Rational(1, 2)) and close(10**-2*20/10, 2*10**-2) and close(log(10, 10), 1) and close(Rational(39, 10) - Rational(34, 10), Rational(5, 10))",
    ],
    "bac-c-2017-sc-pc-ex3": [
        "close(-2*10**-2/(50*10**-3)**2, -8) and close(Rational(4, 8), Rational(1, 2)) and close(-Rational(1, 10)*(10*Rational(1, 2) - 8), Rational(3, 10)) and close(-5 + Rational(3, 10)/Rational(1, 10), -2)",
        "close(-4*Rational(1, 2)**2 + 4*Rational(1, 2), 1)",
    ],
    "bac-c-2017-sc-pc-ex4": [
        "close(10**4/(2*10**-2), 5*10**5) and abs(N(Rational(96, 1000)*5*10**5/(Rational(2, 10)*2*10**-2)) - Rational(12, 10)*10**7) < 10**3",
    ],
    "bac-c-2017-sc-pc-ex5": [
        "abs(N(4*pi*10**-7*1000/Rational(4, 10)*Rational(6, 10)) - Rational(1885, 100)*10**-4) < 10**-6 and abs(N(1000*4*pi*10**-7*1000/Rational(4, 10)*Rational(6, 10)*15*10**-4) - Rational(28, 10)*10**-3) < 10**-4",
        "abs(N(4*pi*10**-7*10**6*15*10**-4/Rational(4, 10)) - Rational(47, 10)*10**-3) < 10**-4 and abs(N(Rational(28, 10)*10**-3/Rational(4, 100)) - 7*10**-2) < 10**-3",
        "close(Rational(6, 10)/Rational(5, 100), 12) and close(-Rational(47, 10)*10**-3*12, -Rational(564, 10)*10**-3) and close(-Rational(47, 10)*10**-3*(-6), Rational(282, 10)*10**-3)",
    ],
}
