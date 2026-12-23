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

from pc_chapitres import AB, CIN, IND, LAP, MCU, OPT, ORG  # noqa: E402,F401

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
}
