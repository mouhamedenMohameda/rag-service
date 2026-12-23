"""Physique-chimie — corrigés des épreuves de 2010 dont l'énoncé est vérifié
dans content/pc_sujets (le corrigé remplace alors le renvoi « tombé au bac »).

Énoncés : repris tels quels de content/pc_sujets/PC_<série>_2010_<session>.md
(vérifiés contre le PDF du sujet).

Corrigés, selon le fichier PC_<série>_2010_<session>_corrige.pdf servi par le site :
- fichier sans restriction d'usage : corrigé transcrit (``source="fichier"``) ;
  une partie absente est rédigée et marquée « *Complément BacUp (non officiel).* » ;
- fichier dont l'auteur interdit la modification ou l'usage commercial, ou pas de
  fichier : corrigé rédigé par BacUp selon les habitudes des correcteurs
  mauritaniens (``source="bacup"``, marqué « *Corrigé BacUp (non officiel).* ») ;
  le fichier ne sert qu'à vérifier les résultats, ses écarts vont dans ``note``.
Chaque application numérique est refaite dans CHECKS (fin de fichier).

Chargement (après simulation) :
    python scripts/load_enonces.py pc_corriges_2010 --apply
    python scripts/load_corrections.py pc_corriges_2010 --apply
"""

from pc_chapitres import AB, CH, CIN, IND, LAP, MCU, NUC, OND, ORG, OSC, RLC  # noqa: E402,F401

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


# ═══════════════════════════════ D 2010 — session normale ═════════════════════
# Fichier PC_D_2010_sn_corrige.pdf : « Solution » des Annales 2005-2014 de l'IPN,
# sans mention de restriction → corrigés transcrits.

_add("bac-d-2010-sn-pc-ex1", r"""
**Exercice 1**

L'acide benzoïque : $C_6H_5COOH$ est un monoacide faible peu soluble dans l'eau. C'est un solide blanc d'aspect soyeux. Conservateur alimentaire utilisé dans les boissons rafraîchissantes sans alcool.

Le benzoate de sodium : $C_6H_5COONa$ est un solide ionique blanc.

La valeur du pKa à 25°C du couple $C_6H_5COOH / C_6H_5COO^-$ est 4,2

**1.1.** Ecrire l'équation bilan de la réaction entre l'acide benzoïque et l'eau.

**1.2.** Donner, l'expression de la constante d'acidité pour ce couple. Dans quel domaine de pH la forme acide du couple est majoritaire et dans quel domaine sa forme basique est majoritaire.

Les représenter sur une échelle de pH.

**1.3.** Sur l'étiquette d'une bouteille de soda, contenant le conservateur alimentaire précédent on note pH = 3,7. En déduire la valeur du rapport $[C_6H_5COOH] / [C_6H_5COO^-]$ dans cette boisson.

**2.** On dispose de la verrerie suivante :

- burettes graduées de 25mL ; 50 mL et 75 mL

- béchers de 50mL ; 100mL ; 250mL

- pipettes jaugées de 5 mL ; 10 mL et 20 mL

- fioles jaugées de 50 mL; 100 mL et 200 mL.

On se propose de préparer une solution S de benzoate de sodium de concentration C = 0,1$mol.L^{-1}$ à partir d'une solution $S_0$ de benzoate de sodium de concentration $C_0$ = 0,25$mol.L^{-1}$.

Comment procéder pour préparer cette solution diluée S? Nommer la verrerie utilisée.

**3.** On pèse une masse d'acide benzoïque que l'on introduit dans un bécher contenant de l'eau distillée. Après quelques minutes d'agitation, de petits grains restent en suspension. Une filtration permet d'obtenir une solution saturée en acide benzoïque de concentration $C_A$. On introduit dans un becher $V_A$ = 10,0 mL de cette solution ; on y ajoute quelques gouttes de rouge de crésol (indicateur coloré) et on dose par une solution d'hydroxyde de sodium (soude) de concentration $C_B=10^{-2}$ $mol.L^{-1}$.

Le rouge de crésol change de couleur pour un volume de soude versé de 19,6 mL.

**3.1.** Ecrire l'équation-bilan de la réaction de dosage

**3.2.** Définir l'équivalence acido-basique et en déduire la concentration $C_A$ de la solution d'acide benzoïque.
""", r"""
**1.1.** $C_6H_5COOH + H_2O \rightleftharpoons C_6H_5COO^- + H_3O^+$

**1.2.** $K_a = \dfrac{[H_3O^+][C_6H_5COO^-]}{[C_6H_5COOH]}$, d'où $pH = pK_a + \log\dfrac{[C_6H_5COO^-]}{[C_6H_5COOH]}$, soit $\dfrac{[C_6H_5COO^-]}{[C_6H_5COOH]} = 10^{pH - pK_a}$.
- Si $pH > pK_a + 1 = 5{,}2$, la forme basique $C_6H_5COO^-$ est majoritaire (elle prédomine dès que $pH > pK_a$).
- Si $pH < pK_a - 1 = 3{,}2$, la forme acide $C_6H_5COOH$ est majoritaire (elle prédomine dès que $pH < pK_a$).

Sur l'échelle de pH : forme acide prédominante à gauche de $pK_a = 4{,}2$, forme basique prédominante à droite ; repères $pK_a - 1 = 3{,}2$ et $pK_a + 1 = 5{,}2$.

**1.3.** $pH = pK_a + \log\dfrac{[A^-]}{[AH]} \Rightarrow \dfrac{[AH]}{[A^-]} = 10^{pK_a - pH} = 10^{0{,}5} \approx 3{,}16$

**2.** Soit $V_0$ le volume prélevé de $S_0$ et $V$ le volume de S : $C_0V_0 = CV \Rightarrow \dfrac{V}{V_0} = \dfrac{C_0}{C} = \dfrac{0{,}25}{0{,}1} = 2{,}5 \Rightarrow V = 2{,}5V_0$ ; si $V = 50\ \text{mL}$, on a $V_0 = 20\ \text{mL}$.

À l'aide d'une pipette jaugée de 20 mL, on prélève $V_0 = 20\ \text{mL}$ de $S_0$, puis on verse ce volume dans la fiole jaugée de 50 mL. On complète avec de l'eau distillée jusqu'au trait de jauge et on agite pour homogénéiser.

**3.1.** $C_6H_5COOH + OH^- \rightarrow C_6H_5COO^- + H_2O$

**3.2.** L'équivalence acido-basique est atteinte lorsque les réactifs ont été mélangés dans les proportions stœchiométriques de la réaction de dosage : $n_A = n_B \Leftrightarrow C_AV_A = C_BV_{BE}$.
$$C_A = \frac{C_BV_{BE}}{V_A} = \frac{10^{-2} \times 19{,}6 \times 10^{-3}}{10 \times 10^{-3}} = 1{,}96 \times 10^{-2}\ \text{mol/L}$$
""", AB, "fichier", note="Écart corrigé en 3.2 : le fichier prend V_A = 10^-3 L et trouve 19,6.10^-2 mol/L ; avec V_A = 10 mL, C_A = 1,96.10^-2 mol/L. Définition de l'équivalence complétée.")

_add("bac-d-2010-sn-pc-ex2", r"""
**Exercice 2**

On étudie la cinétique de la réaction d'estérification en préparant deux mélanges $M_1$ et $M_2$ contenant chacun une mole d'acide méthanoïque et une mole de propan-1-ol.

Dans le mélange $M_2$ on ajoute une faible quantité d'acide sulfurique concentré pour catalyser la réaction. Les mélanges $M_1$ et $M_2$ sont en suite portés à 60°C. Le tableau suivant indique, en fonction du temps, la quantité d'acide restante $n_a$ que l'on a déterminé expérimentalement :

| t(min) | 5 | 10 | 20 | 30 | 40 | 50 | 60 |
|---|---|---|---|---|---|---|---|
| Mélange $M_1$en l'absence de $H_2SO_4$ : $n_a$ | 0,84 | 0,74 | 0,64 | 0,58 | 0,54 | 0,52 | 0,50 |
| Mélanges $M_2$en présence de $H_2SO_4$ : $n_a$ | 0,53 | 0,37 | 0,35 | 0,34 | 0,34 | 0,34 | 0,34 |

**1.** Ecrire l'équation de cette réaction d'estérification et préciser ses caractéristiques.

**2.** Calculer la quantité d'ester formée $n_e$, dans chaque mélange et pour chaque valeur de t donné.

**3.** Définir la vitesse moyenne de disparition de l'acide méthanoïque et la calculer entre les dates $t_1$ = 5min et $t_2$ = 10 min ; pour chaque mélange. Comparer ces deux vitesses.

**4.** Donner la définition du catalyseur et en déduire son influence sur la vitesse.
""", r"""
**1.** L'équation-bilan de la réaction :
$$HCOOH + CH_3-CH_2-CH_2-OH \rightleftharpoons HCOO-CH_2-CH_2-CH_3 + H_2O$$
L'ester formé est le méthanoate de propyle. Les caractéristiques de cette réaction : athermique, lente et limitée (réversible).

**2.** D'après l'équation, $n_e = n_0 - n_a = 1 - n_a$ :

| t (min) | 5 | 10 | 20 | 30 | 40 | 50 | 60 |
|---|---|---|---|---|---|---|---|
| $n_e$ dans $M_1$ (mol) | 0,16 | 0,26 | 0,36 | 0,42 | 0,46 | 0,48 | 0,50 |
| $n_e$ dans $M_2$ (mol) | 0,47 | 0,63 | 0,65 | 0,66 | 0,66 | 0,66 | 0,66 |

**3.** La vitesse moyenne de disparition de l'acide entre $t_1$ et $t_2$ est $V_m = -\dfrac{n_a(t_2) - n_a(t_1)}{t_2 - t_1}$ : c'est la valeur absolue du coefficient directeur de la droite qui passe par les points d'abscisses $t_1 = 5\ \text{min}$ et $t_2 = 10\ \text{min}$.
- Pour le mélange $M_1$ : $V_{m1} = -\dfrac{0{,}74 - 0{,}84}{10 - 5} = 2 \times 10^{-2}\ \text{mol/min}$.
- Pour le mélange $M_2$ : $V_{m2} = -\dfrac{0{,}37 - 0{,}53}{10 - 5} = 3{,}2 \times 10^{-2}\ \text{mol/min}$.

La comparaison montre que $V_{m2} > V_{m1}$.

**4.** Un catalyseur est une substance qui accélère une réaction chimique spontanée et se retrouve inaltérée, du point de vue chimique, à la fin de la réaction. Le catalyseur augmente la vitesse de la réaction (sans changer la composition du mélange à l'équilibre).
""", CIN, "fichier", chapitres=[ORG])

_add("bac-d-2010-sn-pc-ex3", r"""
**Exercice 3**

On dispose d'un appareil permettant de produire dans le vide les ions $^AX^{2-}$ de masse m = $5,81.10^{-26}$ kg et de charge q = -2e chacun.

**1.** Les ions qui sortent d'un trou $O_1$ sans vitesse initiale sont d'abord accélérés par une ddp $U_0= V_A-V_B$ appliquée entre les plaques A et B distantes de 10cm et arrivent au trou $O_2$ avec la vitesse $V_0= 2.10^5$ m/s.

On néglige le poids des ions devant les autres forces.

*Figure : plaques A et B avec trous O1 et O2, condensateur d'armatures C et D, repère (O ; x ; y), vitesse $\vec{V_0}$ faisant l'angle α avec Ox*

**1.1.** Sous quelle tension $U_0$ l'ion a-t-il été accéléré entre les plaques A et B pour atteindre la vitesse $V_0$?

**1.2.** Vérifier que le poids de l'ion est négligeable devant la force électrique.

**1.3.** Déterminer la nature du mouvement de l'ion entre les plaques A et B en calculant son accélération.

**2.** Les ions pénètrent en suite avec la vitesse $\vec{V_0}$ faisant un angle α= 45° avec l'horizontale par un point O équidistant des armatures C et D d'un condensateur entre les quelles existe un champ électrique d'intensité $E=84.10^3$V/m. Le condensateur dont les armatures ont pour longueur 10 cm chacune et sont distantes de 5 cm, se trouve dans le vide (voir figure).

**2.1.** Quelles doivent être les signes des armatures C et D pour que l'ion subisse une déviation vers le bas? Justifier votre réponse. Précisez le sens du champ électrique.

**2.2.** Etudier le mouvement dans le condensateur et établir l'équation de sa trajectoire dans le repère (O ; x ; y).

**2.3.** Déterminez les coordonnées du point de sortie du condensateur.

**2.4.** Quel sera le mouvement de l'ion après sa sortie du condensateur?

**2.5.** Vérifiez par le calcul que l'ion n'atteindra pas la plaque supérieure

On donne $e=1,6.10^{-19}$C ; g=10m/s².
""", r"""
**1.1.** Théorème de l'énergie cinétique entre $O_1$ et $O_2$ : $\dfrac{1}{2}mV_0^2 - 0 = qU_0$, soit $U_0 = \dfrac{mV_0^2}{2q}$.

A.N. : $U_0 = \dfrac{5{,}81 \times 10^{-26} \times (2 \times 10^5)^2}{2 \times 2 \times (-1{,}6 \times 10^{-19})} = -3{,}63 \times 10^3\ \text{V}$.

**1.2.** Le poids de l'ion : $P = mg = 5{,}81 \times 10^{-26} \times 10 = 5{,}81 \times 10^{-25}\ \text{N}$.

La force électrique : $F_e = |q|\dfrac{|U_0|}{d} = 2 \times 1{,}6 \times 10^{-19} \times \dfrac{3{,}63 \times 10^3}{10 \times 10^{-2}} = 1{,}16 \times 10^{-14}\ \text{N}$.

$\dfrac{F_e}{P} \approx 2 \times 10^{10}$ : le poids est négligeable devant la force électrique.

**1.3.** $\sum \vec{F} = \vec{F}_e = m\vec{a}$. Projection suivant $O_1O_2$ : $F_e = ma \Rightarrow a = \dfrac{F_e}{m} = \dfrac{1{,}16 \times 10^{-14}}{5{,}81 \times 10^{-26}} = 2 \times 10^{11}\ \text{m/s}^2$.

L'accélération est constante et l'ion part sans vitesse : le mouvement est rectiligne uniformément accéléré.

**2.1.** Pour que les ions (négatifs) subissent une déviation vers le bas, la force $\vec{F}_e = q\vec{E}$ doit être dirigée vers le bas ; $q < 0$, donc $\vec{E}$ est dirigé vers le haut, de l'armature D vers l'armature C. Le champ va de la plaque positive vers la plaque négative : l'armature C est négative et l'armature D positive.

**2.2.** $\sum \vec{F} = \vec{F}_e = m\vec{a}$.
- Projection sur $Ox$ : $0 = ma_x \Rightarrow a_x = 0$, mouvement uniforme : $V_{0x} = V_0\cos\alpha = 1{,}41 \times 10^5\ \text{m/s}$ et $x = 1{,}41 \times 10^5\,t$ (1).
- Projection sur $Oy$ : $-F_e = ma_y \Rightarrow a_y = -\dfrac{|q|E}{m} = -\dfrac{2 \times 1{,}6 \times 10^{-19} \times 84 \times 10^3}{5{,}81 \times 10^{-26}} = -4{,}63 \times 10^{11}\ \text{m/s}^2$ (mouvement uniformément varié) ; $V_{0y} = V_0\sin\alpha = 1{,}41 \times 10^5\ \text{m/s}$ et $y_0 = 0$ :
$$V_y = -4{,}63 \times 10^{11}\,t + 1{,}41 \times 10^5 \qquad y = -2{,}31 \times 10^{11}\,t^2 + 1{,}41 \times 10^5\,t \quad (2)$$

L'équation de la trajectoire : de (1), $t = \dfrac{x}{V_0\cos\alpha}$, on remplace dans (2) :
$$y = -\frac{|q|E}{2mV_0^2\cos^2\alpha}x^2 + x\tan\alpha = -11{,}6\,x^2 + x$$

**2.3.** Au point de sortie, $x_S = l = 10\ \text{cm}$ : $y_S = -11{,}6 \times (10^{-1})^2 + 0{,}1 = -1{,}6 \times 10^{-2}\ \text{m}$. Comme $|y_S| < \dfrac{d}{2} = 2{,}5\ \text{cm}$, l'ion sort du condensateur au point $S(0{,}1\ \text{m}\ ;\ -1{,}6 \times 10^{-2}\ \text{m})$.

**2.4.** Après la sortie du condensateur, l'ion n'est soumis à aucune force (poids négligeable) : son mouvement devient rectiligne uniforme.

**2.5.** Au sommet de la trajectoire, $V_y = 0$ : $0 - V_{0y}^2 = 2a_yy_{max} \Rightarrow y_{max} = -\dfrac{V_{0y}^2}{2a_y} = \dfrac{(1{,}41 \times 10^5)^2}{2 \times 4{,}63 \times 10^{11}} = 2{,}16 \times 10^{-2}\ \text{m}$.

Comme $y_{max} < \dfrac{d}{2} = 2{,}5 \times 10^{-2}\ \text{m}$, l'ion n'atteint pas la plaque supérieure.
""", MCU, "fichier", note="Le fichier arrondit V0x à 1,4.10^5 m/s et a_y à 46.10^10 m/s², d'où −11,7 x² et yS = −0,017 m ; avec V0x² = 2.10^10 m²/s² on trouve −11,6 x² et yS = −0,016 m (mêmes conclusions).")

_add("bac-d-2010-sn-pc-ex4", r"""
**Exercice 4**

**1.** L'extrémité O d'une lame vibrante décrit un mouvement rectiligne sinusoïdal vertical de fréquence N=50Hz et d'amplitude a=0,5cm.

**1.1.** Donner son équation horaire sachant que l'on prend t=0 quand la lame passe par la position d'élongation maximale positive.

**1.2.** On éclaire la lame à l'aide d'éclairs très brefs, jaillissant à intervalles de temps égaux. Calculer les fréquences des éclairs pour lesquelles la lame parait unique et immobile, sachant que les fréquences des éclaires $N_e$ sont telles que : 10Hz < $N_e$ ≤ 50Hz.

**2.** La lame vibrante est maintenant reliée à un fil où les vibrations se propagent à la célérité C=5m/s. On suppose qu'il n'y a pas de réflexion ni amortissement des ondes.

**2.1.** Calculer la longueur d'onde λ.

**2.2.** Etablir l'équation de la vibration d'un point M de la corde situé à la distance 22,5cm du point O.

**2.3.** Quelle est l'état vibratoire du point M par rapport au point O ?

**2.4.** Représenter l'aspect du fil pour t=0,05s.
""", r"""
**1.1.** $y = a\cos(\omega t + \varphi)$ et $V = -a\omega\sin(\omega t + \varphi)$. À $t = 0$ : $y_0 = a\cos\varphi = a \Rightarrow \cos\varphi = 1$, donc $\varphi = 0$.

Avec $\omega = 2\pi N = 100\pi\ \text{rad/s}$ : $y_O = 5 \times 10^{-3}\cos(100\pi t)$ (en m).

**1.2.** La lame paraît unique et immobile si $N = KN_e$ ($K$ entier), soit $N_e = \dfrac{N}{K}$ ; $10 < \dfrac{50}{K} \leq 50 \Rightarrow 1 \leq K < 5$, donc $K \in \{1\ ;\ 2\ ;\ 3\ ;\ 4\}$ :

| K | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| $N_e$ (Hz) | 50 | 25 | 16,7 | 12,5 |

**2.1.** $\lambda = CT = \dfrac{C}{N}$ ; A.N. : $\lambda = \dfrac{5}{50} = 0{,}1\ \text{m}$.

**2.2.** $y_M(t) = y_O(t - \theta)$ avec $\theta = \dfrac{x}{C} = \dfrac{0{,}225}{5} = 0{,}045\ \text{s}$ ; pour $t \geq \theta$ :
$$y_M(t) = 5 \times 10^{-3}\cos\left(100\pi t - \frac{2\pi x}{\lambda}\right) = 5 \times 10^{-3}\cos(100\pi t - 4{,}5\pi) = 5 \times 10^{-3}\cos\left(100\pi t - \frac{\pi}{2}\right)$$

**2.3.** $\Delta\varphi = \varphi_O - \varphi_M = 4{,}5\pi$, équivalent à $\dfrac{\pi}{2}$ : M et O vibrent en quadrature (M en retard).

**2.4.** À $t = 0{,}05\ \text{s}$, l'onde a parcouru $d = Ct = 5 \times 0{,}05 = 0{,}25\ \text{m} = 2{,}5\lambda$. Pour $0 \leq x \leq 0{,}25\ \text{m}$ :
$$y = 5 \times 10^{-3}\cos\left(5\pi - \frac{2\pi x}{\lambda}\right) = 5 \times 10^{-3}\cos\left(\pi - \frac{2\pi x}{\lambda}\right)$$
et les points d'abscisse $x > 0{,}25\ \text{m}$ sont encore au repos.

Tableau de valeurs :

| x | 0 | λ/4 | λ/2 | 3λ/4 | λ |
|---|---|---|---|---|---|
| y (m) | $-5 \times 10^{-3}$ | 0 | $5 \times 10^{-3}$ | 0 | $-5 \times 10^{-3}$ |

L'aspect du fil est une sinusoïde de période spatiale $\lambda = 10\ \text{cm}$ et d'amplitude 5 mm, qui commence à $-5\ \text{mm}$ en O et s'étend sur 2,5 longueurs d'onde ($x = 25\ \text{cm}$), au-delà le fil est rectiligne.
""", OND, "fichier", note="Le graphique du fichier est décrit par son tableau de valeurs ; la condition de 1.2 (1 ≤ K < 5) est réécrite (le fichier écrit K < 5π).")


# ═══════════════════════════════ D 2010 — session complémentaire ═══════════════
# Fichier PC_D_2010_sc_corrige.pdf : « Solution » des Annales 2005-2014 de l'IPN,
# sans mention de restriction → corrigés transcrits.

_add("bac-d-2010-sc-pc-ex1", r"""
**Exercice 1**

**1.** Donner les noms des composés suivants et préciser leurs fonctions :

(A)$CH_3-CH(CH_3)-CHO$ ; (B) $CH_3-CH(CH_3)-COOH$ ; (C) $CH_3-CH_2-COCl$ ; (D) $CH_3-CH(OH)-CH_2CH_3$

**2.** Parmi les molécules précédentes l'une est chirale; préciser laquelle. Justifier. Représenter les deux énantiomères correspondants.

**3.** L'oxydation ménagée du composé D avec une solution de permanganate de potassium$(MnO_4^- + K^+)$ conduit à un corps organique qui réagit positivement avec la DNPH mais ne réagit pas avec la liqueur de Fehling. Préciser le nom et la fonction du composé organique obtenu.

**4.** On fait ajouter 40g du composé B sur un alcool primaire $R-OH$ pour obtenir 39 g d'un composé organique F.

**4.1.** Ecrire l'équation de cette réaction.

**4.2.** Sachant que le rendement de la réaction est 66 %, donner la formule semi développée du composé F et son nom. En déduire la formule et le nom de l'alcool.

On donne : C=12g/mol; O=16g/mol; H=1g/mol
""", r"""
**1.**
- (A) $CH_3-CH(CH_3)-CHO$ : 2-méthylpropanal (aldéhyde) ;
- (B) $CH_3-CH(CH_3)-COOH$ : acide 2-méthylpropanoïque (acide carboxylique) ;
- (C) $CH_3-CH_2-COCl$ : chlorure de propanoyle (chlorure d'acyle) ;
- (D) $CH_3-CH(OH)-CH_2-CH_3$ : butan-2-ol (alcool secondaire).

**2.** La molécule (D) est chirale, car elle contient un carbone asymétrique : le carbone n° 2, lié à quatre groupes différents ($H$, $OH$, $CH_3$ et $C_2H_5$). Ses deux énantiomères sont les deux dispositions de ces groupes dans l'espace, images l'une de l'autre dans un miroir et non superposables.

**3.** Le composé obtenu par oxydation ménagée de D réagit avec la DNPH mais pas avec la liqueur de Fehling : c'est une cétone, $CH_3-CO-CH_2-CH_3$, la butanone.

**4.1.** Équation de la réaction (estérification) :
$$CH_3-CH(CH_3)-COOH + R-OH \rightleftharpoons CH_3-CH(CH_3)-COO-R + H_2O$$

**4.2.** La masse molaire de B : $M_B = 4 \times 12 + 8 + 32 = 88\ \text{g/mol}$, d'où $n_B = \dfrac{m_B}{M_B} = \dfrac{40}{88}\ \text{mol}$.

Le rendement de la réaction : $\dfrac{n_F}{n_B} \times 100 = 66 \Rightarrow n_F = \dfrac{66\,n_B}{100} = \dfrac{66}{100} \times \dfrac{40}{88} = 0{,}3\ \text{mol}$.

La masse molaire de F : $M_F = \dfrac{m_F}{n_F} = \dfrac{39}{0{,}3} = 130\ \text{g/mol}$. Avec $R = C_nH_{2n+1}$ : $M_F = 4 \times 12 + 7 + 32 + 12n + 2n + 1 = 88 + 14n$, donc $88 + 14n = 130 \Rightarrow n = \dfrac{130 - 88}{14} = 3$.

F : $CH_3-CH(CH_3)-COO-CH_2-CH_2-CH_3$, 2-méthylpropanoate de propyle. L'alcool (primaire) : $CH_3-CH_2-CH_2-OH$, propan-1-ol.
""", ORG, "fichier", note="Coquille corrigée en 3 : le fichier écrit « un alcène » pour la butanone (cétone). Les énantiomères, dessinés dans le fichier, sont décrits en mots.")

_add("bac-d-2010-sc-pc-ex2", r"""
**Exercice 2**

On introduit 7,42g d'un acide carboxylique dans l'eau pour obtenir un litre de solution. On prélève $30cm^3$ de cette solution que l'on neutralise progressivement par une solution de soude de concentration 0,10 mol/L (decimolaire). On note les résultats suivants :

| $V_b(cm^3)$ | 0 | 5 | 10 | 13 | 22 | 24 | 28 | 29 | 31 | 34 | 36 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| pH | 2,4 | 3,4 | 3,6 | 3,7 | 4,0 | 4,3 | 5,0 | 5,5 | 10,9 | 11,4 | 11,5 |

**1.1.** Tracer la courbe pH=f($V_b$) en utilisant l'échelle :

Sur l'axe des abscisse 1cm → $2cm^3$

Sur l'axe des ordonnées 1cm → 1unité de pH

**1.2.** En déduire le volume de base ajouté pour atteindre le point d'équivalence.

**2.** Déterminer :

**2.1.** La concentration de la solution d'acide.

**2.2.** Si l'acide est fort ou faible.

**2.3.** La formule semi-développée et le nom de l'acide.

**2.4.** Le pKa de l'acide considéré.
""", r"""
**1.1.** On place les points du tableau ($V_b$ en abscisse, 1 cm pour $2\ \text{cm}^3$ ; pH en ordonnée, 1 cm pour une unité) et on les relie par une courbe régulière : montée lente de pH 2,4 à 5,5 jusqu'à $V_b = 29\ \text{cm}^3$, saut de pH entre 29 et $31\ \text{cm}^3$, puis palier vers pH 11,5.

**1.2.** Par la méthode des tangentes, le point d'équivalence est au milieu du saut : $V_{bE} = 30\ \text{cm}^3$.

**2.1.** À l'équivalence : $C_AV_A = C_BV_{BE} \Rightarrow C_A = \dfrac{C_BV_{BE}}{V_A} = \dfrac{0{,}1 \times 30 \times 10^{-3}}{30 \times 10^{-3}} = 0{,}1\ \text{mol/L}$

**2.2.** L'acide est faible : pour un acide fort de concentration $0{,}1\ \text{mol/L}$, on aurait $pH = -\log 0{,}1 = 1$, or le pH initial vaut 2,4 ; de plus, la courbe présente deux points d'inflexion et le pH à l'équivalence est supérieur à 7.

**2.3.** $m_A = M_An_A = M_AC_AV_A \Rightarrow M_A = \dfrac{m_A}{C_AV_A} = \dfrac{7{,}42}{0{,}1 \times 1} = 74{,}2\ \text{g/mol}$.

$M(C_nH_{2n}O_2) = 14n + 32 = 74{,}2 \Rightarrow n = \dfrac{74{,}2 - 32}{14} \approx 3$ : l'acide est $CH_3-CH_2-COOH$, acide propanoïque.

**2.4.** À la demi-équivalence ($V_b = 15\ \text{cm}^3$), $pH = pK_a$ ; graphiquement, $pK_a \approx 3{,}8$.
""", AB, "fichier", chapitres=[ORG], note="Le tracé de la courbe est décrit en mots ; justification de 2.2 complétée (le fichier dit seulement que l'acide est faible).")

_add("bac-d-2010-sc-pc-ex3", r"""
**Exercice 3 On néglige les frottements**

Le hockey sur gazon est un sport olympique qui se pratique sur une pelouse naturelle ou synthétique, de dimensions quasi identiques à celles d'un terrain de football. Chaque joueur propulse la balle avec une crosse ; l'objectif étant de mettre la balle dans le but.

*Figure : Fig 1, segment AB incliné de α sur l'horizontale AO, force $\vec{F}$ suivant AB, hauteur h = OB*

Dans cet exercice, on étudie le mouvement de la balle de centre d'inertie G et de masse m=160g, dans le référentiel terrestre supposé galiléen.

Cette étude peut être décomposée en deux phases.

Les questions 1 et 2 sont indépendantes.

**1.** Première phase

Durant cette phase, on néglige tout frottement ainsi que le poids de la balle.

La première phase est assimilée à un mouvement effectué sur le plan incliné schématisé par la figure 1.Au point A, la balle est immobile. Entre les points A et B, elle reste en contact avec la crosse. La force $\vec{F}$ exercée par la crosse sur la balle, supposée constante, est représentée sur la fig 1.

Le segment AB représentant la trajectoire de la balle est incliné d'un angle α =30° avec l'horizontale.

**1.1.** Déterminer la nature du mouvement de la balle entre A et B .

**1.2.** La force $\vec{F}$ s'exerce pendant une durée t = 0,1 s. La balle part du point A sans vitesse initiale et arrive en B avec une vitesse $\vec{V_B}$ telle que $V_B$ =14 $m.s^{-1}$. Calculer la valeur de l'accélération du centre d'inertie de la balle entre les points A et B.

**1.3.** En utilisant les résultats obtenus en 1.2, calculer l'intensité de la force exercée sur la balle par la crosse. Comparer le poids avec cette force. L'hypothèse concernant le poids de la balle est-elle justifiée ? On donne l'intensité du champ de pesanteur : g = 9,8 $m.s^{-2}$.

**2.** Deuxième phase

Dans cette phase, on néglige seulement la résistance de l'air.

Au point B, la balle quitte la crosse à la date t = 0 avec le vecteur vitesse $\vec{V_B}$ contenu dans le plan (xOy) ; c'est la deuxième phase du mouvement correspondant à la figure 2.On étudie le mouvement du centre d'inertie G de la balle dans le champ de pesanteur supposé uniforme. L'origine O des axes est située à la verticale du point B telle que OB = h = 0,40 m.

*Figure : Fig2, repère (O ; x ; y), point B à la hauteur h, vitesse $\vec{V_B}$ faisant l'angle α, but de hauteur L à la distance d*

**2.1.** Ecrire dans le repère (O ; x ; y) l'équation de la trajectoire du mouvement de la balle à partir du point B.

**2.2.** Montrer que la valeur $V_S$ de la vitesse de la balle au sommet S de la trajectoire est $V_S$ = 12 $m.s^{-1}$.

**3.** La ligne de but est située à une distance d = 15 m du point O. La hauteur du but est L = 2,14 m. On néglige le diamètre de la balle devant la hauteur du but.

**3.1.** Quelles conditions doivent satisfaire les coordonnées x et y du centre d'inertie G, pour que le but soit marqué ?

**3.2.** Vérifier que ces conditions sont bien réalisées.
""", r"""
**1.1.** Le poids et les frottements sont négligés : $\vec{F} = m\vec{a}$. Projection suivant AB : $F = ma \Rightarrow a = \dfrac{F}{m} = cste$. La balle part du repos et la force est dirigée suivant AB : le mouvement est rectiligne uniformément accéléré.

**1.2.** $a = \dfrac{\Delta V}{\Delta t} = \dfrac{14 - 0}{0{,}1} = 140\ \text{m/s}^2$

**1.3.** La force exercée par la crosse : $F = ma = 160 \times 10^{-3} \times 140 = 22{,}4\ \text{N}$.

Le poids de la balle : $P = mg = 160 \times 10^{-3} \times 9{,}8 = 1{,}568\ \text{N}$ ; $\dfrac{F}{P} \approx 14$.

L'hypothèse est justifiée, car le poids est très inférieur à la force exercée par la crosse.

**2.1.** Étude du mouvement de la balle : $\vec{P} = m\vec{a}$.
- Projection suivant $Ox$ : $0 = ma_x \Rightarrow a_x = 0$, le mouvement est uniforme ; $V_x = V_B\cos 30° = 14\cos 30° = 12{,}12\ \text{m/s}$ et $x_0 = 0$, d'où $x = 12{,}12\,t$ (1).
- Projection suivant $Oy$ : $-P = ma_y \Rightarrow a_y = -g = cste$, le mouvement est uniformément varié ; $V_{0y} = V_B\sin 30° = 7\ \text{m/s}$ et $y_0 = 0{,}4\ \text{m}$, d'où $V_y = -9{,}8\,t + 7$ et $y = -4{,}9\,t^2 + 7t + 0{,}4$ (2).

De (1), $t = \dfrac{x}{12{,}12}$ ; on remplace dans (2) :
$$y = -4{,}9\left(\frac{x}{12{,}12}\right)^2 + 7\left(\frac{x}{12{,}12}\right) + 0{,}4 \quad \text{soit} \quad y = -0{,}033\,x^2 + 0{,}577\,x + 0{,}4$$

**2.2.** Au sommet de la trajectoire, $V_{yS} = 0$, donc $V_S = \sqrt{V_{xS}^2 + V_{yS}^2} = V_x = 12{,}12 \approx 12\ \text{m/s}$.

**3.1.** Pour que le but soit marqué, il faut que la balle passe la ligne de but sous la barre : pour $x = d = 15\ \text{m}$, $0 < y < L = 2{,}14\ \text{m}$.

**3.2.** Pour $x = 15\ \text{m}$ : $y = -0{,}0333 \times 15^2 + 0{,}577 \times 15 + 0{,}4 = 1{,}56\ \text{m}$ ; on a bien $0 < 1{,}56\ \text{m} < 2{,}14\ \text{m}$ : cette condition est vérifiée et le but est marqué.
""", CH, "fichier", chapitres=[MCU], note="Écart corrigé en 3.2 : le fichier écrit 0,58 × 15 = 9,1 et trouve y = 1,575 m ; on trouve 8,66 et y = 1,56 m (même conclusion).")

_add("bac-d-2010-sc-pc-ex4", r"""
**Exercice 4**

On néglige le champ magnétique terrestre et on donne $μ_0 = 4π.10^{-7}$ S.I

On considère une bobine de longueur ℓ = 50 cm comprenant N=1000 spires de rayon moyen r=1 cm.

*Figure : bobine d'axe horizontal parcourue par le courant I, centre O, aimant droit NS perpendiculaire à l'axe*

**1.** La bobine est traversée par un courant d'intensité I. L'intensité $B_b$ du vecteur champ magnétique au centre de cette bobine est $10^{-2}$T.

**1.1.** Calculer l'intensité du courant I.

**1.2.** Indiquer par un schéma clair comment se placerait une aiguille aimantée au centre de la bobine en choisissant un sens de parcours du courant.

**2.** Un aimant droit situé dans le plan horizontal est placé perpendiculairement à l'axe de la bobine horizontale, toujours traversée par le même courant.

**2.1.** Reproduire le schéma en représentant au centre de la bobine les vecteurs champs magnétiques $\vec{B_a}$ (de valeur $B_a$= $1,5.10^{-2}$T) crée par l'aimant droit et $\vec{B_b}$ crée par la bobine. .

**2.2.** Préciser l'angle α que fait l'aiguille avec sa postions initiale. Quelle est l'intensité $B_t$ du champ résultant ?

3/ La bobine est maintenant en circuit ouvert. Dans le champ magnétique supposé uniforme horizontal $\vec{B_a}$, un dispositif approprié permet de faire tourner librement la bobine autour d'un axe vertical passant par son centre avec une vitesse angulaire constante ω = 4π rad / s .

**3.1.** A l' instant t=0, l'axe de la bobine et $\vec{B_a}$ sont parallèles. La normale aux spires étant orientée dans le sens de $\vec{B_a}$, calculer le flux $Φ_0$ de la bobine.

**3.2.** A une date t quelconque, la bobine a tourné de l'angle θ = ωt . Montrer que l'expression du flux Φ(t) à travers la bobine est $Φ(t) = NBS\cos ωt$ . Le calculer à la date t=0,25s.

**3.3.** Montrer que la bobine est le siège d'une force électromotrice d'induction e(t). Calculer sa valeur maximale.
""", r"""
**1.1.** Au centre de la bobine (solénoïde), le champ magnétique est donné par $B_b = \mu_0\dfrac{N}{l}I$, donc
$$I = \frac{B_bl}{N\mu_0} = \frac{10^{-2} \times 50 \times 10^{-2}}{4\pi \times 10^{-7} \times 1000} = 3{,}98\ \text{A}$$

**1.2.** L'aiguille aimantée se place suivant l'axe de la bobine, son pôle nord orienté dans le sens de $\vec{B}_b$ ; avec la règle de la main droite, $\vec{B}_b$ sort par la face nord de la bobine.

**2.1.** Au centre de la bobine, $\vec{B}_b$ est dirigé suivant l'axe de la bobine. L'aimant a son pôle nord tourné vers la bobine (figure) : $\vec{B}_a$, qui sort du pôle nord, est perpendiculaire à l'axe et dirigé en s'éloignant de l'aimant. Les deux vecteurs sont donc perpendiculaires, avec $B_a = 1{,}5 \times 10^{-2}\ \text{T}$ et $B_b = 10^{-2}\ \text{T}$.

**2.2.** L'aiguille s'oriente suivant le champ résultant $\vec{B}_t = \vec{B}_a + \vec{B}_b$ ; elle tourne de l'angle $\alpha$ tel que
$$\tan\alpha = \frac{B_a}{B_b} = \frac{1{,}5 \times 10^{-2}}{10^{-2}} = 1{,}5 \Rightarrow \alpha = 56{,}3°$$
$B_t = \sqrt{B_a^2 + B_b^2} = \sqrt{(1{,}5 \times 10^{-2})^2 + (10^{-2})^2} = 1{,}8 \times 10^{-2}\ \text{T}$.

**3.1.** Calcul du flux : $\Phi_0 = NB_aS\cos 0 = NB_a\pi r^2$.

A.N. : $\Phi_0 = 1000 \times 1{,}5 \times 10^{-2} \times \pi \times (10^{-2})^2 = 4{,}71 \times 10^{-3}\ \text{Wb}$.

**3.2.** À la date $t$, la normale aux spires fait l'angle $\theta = \omega t$ avec $\vec{B}_a$ : $\Phi(t) = NB_aS\cos\omega t$.

À $t = 0{,}25\ \text{s}$ : $\omega t = 4\pi \times 0{,}25 = \pi$, donc $\Phi = NB_aS\cos\pi = -4{,}71 \times 10^{-3}\ \text{Wb}$.

**3.3.** Le flux à travers la bobine varie au cours du temps : la bobine est le siège d'une f.é.m. d'induction
$$e = -\frac{d\Phi}{dt} = NB_aS\omega\sin\omega t$$
Sa valeur maximale : $e_m = NB_aS\omega = 4{,}71 \times 10^{-3} \times 4\pi = 5{,}92 \times 10^{-2}\ \text{V}$.
""", LAP, "fichier", chapitres=[IND], note="Écart corrigé en 3.2 : à t = 0,25 s, ωt = π et cos π = −1, donc Φ = −4,71.10^-3 Wb (le fichier donne +4,7.10^-3 Wb). Les schémas des champs sont décrits en mots.")


# ═══════════════════════════════ C 2010 — session normale ═════════════════════
# Recueil IPN « Corrigé des sujets du baccalauréat 7e C 2002-2012 »
# (PC_C_recueil_2002-2012_corrige.pdf, p. 134-140), sans restriction d'usage →
# corrigés transcrits ; parties fausses ou absentes refaites par BacUp, notées.

_add("bac-c-2010-sn-pc-ex1", r"""
**Exercice 1**

L'acide benzoïque : $C_6H_5COOH$ est un monoacide faible peu soluble dans l'eau. C'est un solide blanc d'aspect soyeux. Conservateur alimentaire utilisé dans les boissons rafraîchissantes sans alcool.

Le benzoate de sodium : C6H5COONa est un solide ionique blanc. La valeur du pKa à 25°C du couple $C_6H_5COOH / C_6H_5COO^-$ est 4,2

**1.4.** Ecrire l'équation bilan de la réaction entre l'acide benzoïque et l'eau.(0,5pt)

**1.5.** Donner, l'expression de la constante d'acidité pour ce couple. Dans quel domaine de pH la forme acide du couple est majoritaire et dans quel domaine sa forme basique est majoritaire. Les représenter sur une échelle de pH.(1pt)

**1.6.** Sur l'étiquette d'une bouteille de soda, contenant le conservateur alimentaire précédent on note pH=3,7. En déduire la valeur du rapport $[C_6H_5COOH] / [C_6H_5COO]$ dans cette boisson.

**2.** On dispose de la verrerie suivante :

- burettes graduées de 25ml. ; 50 mL et 75 mL

- béchers de 50mL ; 100mL ; 250mL

- pipettes jaugées de 5 mL ; 10 mL et 20 mL

- fioles jaugées de 50 mL; 100 mL et 200 mL.

On se propose de préparer une solution S de benzoate de sodium de concentration C= 0,1$mol.L^{-1}$ à partir d'une solution $S_0$ de benzoate de sodium de concentration $C_0$ = 0,25$mol.L^{-1}$. Comment procéder pour préparer cette solution diluée S? Nommer la verrerie utilisée. (1pt)

""", r"""
**1.4.** $C_6H_5COOH + H_2O \rightleftharpoons C_6H_5COO^- + H_3O^+$

**1.5.** $K_a = \dfrac{[H_3O^+][C_6H_5COO^-]}{[C_6H_5COOH]}$, d'où $pH = pK_a + \log\dfrac{[C_6H_5COO^-]}{[C_6H_5COOH]}$, soit $\dfrac{[C_6H_5COO^-]}{[C_6H_5COOH]} = 10^{pH - pK_a}$.
- Si $pH > pK_a = 4{,}2$, la forme basique $C_6H_5COO^-$ est majoritaire ; elle prédomine nettement pour $pH > pK_a + 1 = 5{,}2$.
- Si $pH < pK_a = 4{,}2$, la forme acide $C_6H_5COOH$ est majoritaire ; elle prédomine nettement pour $pH < pK_a - 1 = 3{,}2$.

Sur l'échelle de pH : forme acide à gauche de 4,2, forme basique à droite de 4,2 (zones de nette prédominance : $pH < 3{,}2$ et $pH > 5{,}2$).

**1.6.** $pH = pK_a + \log\dfrac{[A^-]}{[AH]} \Rightarrow \dfrac{[AH]}{[A^-]} = 10^{pK_a - pH} = 10^{0{,}5} \approx 3{,}16$.

**2.** Soit $V_0$ le volume prélevé de $S_0$ et V le volume de S : $C_0V_0 = CV \Rightarrow \dfrac{V}{V_0} = \dfrac{C_0}{C} = \dfrac{0{,}25}{0{,}1} = 2{,}5$, soit $V = 2{,}5V_0$.

Si $V = 50\ \text{mL}$, on a $V_0 = 20\ \text{mL}$.

À l'aide d'une pipette jaugée de 20 mL, on prélève $V_0 = 20\ \text{mL}$ de $S_0$, puis on verse $V_0$ dans la fiole jaugée de 50 mL. On complète avec l'eau pure jusqu'au trait de jauge, puis on agite pour homogénéiser.
""", AB, "fichier", note="Le fichier numérote ses réponses 1.1, 1.2, 1.3 ; l'énoncé numérote ces questions 1.4, 1.5, 1.6. Le fichier écrit « on prélève 20 mL de S » : c'est la solution mère S0 qu'on prélève. Il ne donne que les zones pH < pKa - 1 et pH > pKa + 1 ; la limite pKa = 4,2 est ajoutée.")

_add("bac-c-2010-sn-pc-ex2", r"""
**Exercice 2**

**1.** On introduit 24g d'acide éthanoïque et 29,6g de butan-1-ol dans un bêcher contenant de l'eau distillée avec une goutte d'acide sulfurique concentré. Le mélange ainsi obtenu est versé dans un tube scellé.

A l'instant t = 0 le tube est placé dans une étuve à 100°C.

A l'instant t =1h, on fait sortir le tube de l'étuve, puis on le place pendant quelque minutes dans de l'eau glacée. Le tube est ouvert, le dosage par la soude de cette solution maintenue à 0°C montre qu'il reste 0,132mol d'acide éthanoïque dans le tube.

**1.1.** Ecrire l'équation de la réaction entre l'acide éthanoïque et le butan-l-ol.

**1.2.** Donner le nom de l'ester E formé.

**1.3.** Déterminer la quantité de matière d'acide éthanoïque et du butan-1-ol présents dans le tube à t=0.

**1.4.** Déterminer la quantité de matière de chacun des composés présents dans le tube à t = 1 h.

En déduire le rendement de la réaction à cette date.

**1.5.** Quel est le rôle de l'acide sulfurique concentré ? Pourquoi le dosage est effectué à 0°C?

**2.** Indiquer une autre réaction permettant de préparer l'ester E plus rapidement et avec un meilleur rendement.

Données : C : 12g/mol ; H : 1g/mol et O : 16g/mol

""", r"""
**1.1.** $CH_3COOH + CH_3-CH_2-CH_2-CH_2OH \rightleftharpoons CH_3COO-CH_2-CH_2-CH_2-CH_3 + H_2O$

**1.2.** E est l'éthanoate de butyle.

**1.3.** À $t = 0$ :
$$n_0(ac) = \frac{m_0(ac)}{M(ac)} = \frac{24}{60} = 0{,}4\ \text{mol} \quad ; \quad n_0(al) = \frac{m_0(al)}{M(al)} = \frac{29{,}6}{74} = 0{,}4\ \text{mol}$$

**1.4.** À $t = 1\ \text{h}$ : $n_r(ac) = 0{,}132\ \text{mol} \Rightarrow n_d(ac) = 0{,}4 - 0{,}132 = 0{,}268\ \text{mol}$ d'acide disparu.

D'après l'équation-bilan : $n_d(ac) = n_d(al) = n_f(H_2O) = n_f(E) = 0{,}268\ \text{mol}$ et $n_r(al) = n_0(al) - n_d(al) = 0{,}132\ \text{mol}$.

| temps | acide | alcool | ester | eau |
|---|---|---|---|---|
| à t = 0 | 0,4 mol | 0,4 mol | 0 | 0 |
| à t = 1 h | 0,132 mol | 0,132 mol | 0,268 mol | 0,268 mol |

Rendement : $R = \dfrac{n_E}{n_0(ac)} = \dfrac{0{,}268}{0{,}4} = 0{,}67 = 67\ \%$.

**1.5.** $H_2SO_4$ joue le rôle de catalyseur : il accélère la réaction sans modifier son état final.

Le dosage est effectué à 0 °C pour bloquer la réaction (trempe) : à basse température la réaction est pratiquement arrêtée, la composition du mélange ne change plus pendant le dosage.

**2.** On remplace l'acide par le chlorure d'éthanoyle ou par l'anhydride éthanoïque : la réaction est alors rapide et totale.
""", ORG, "fichier", chapitres=[CIN], note="Dans l'énoncé source, les questions 1.5 et 2 sont numérotées « 1/5 » et « 1 » ; la numérotation est rétablie. La phrase sur le rôle du dosage à 0 °C est complétée (le fichier écrit seulement « pour bloquer la réaction »).")

_add("bac-c-2010-sn-pc-ex3", r"""
**Exercice 3**

Considérons deux conducteurs parallèles formant un "rail de Laplace" sur lequel peut se déplacer une barre mobile conductrice MN selon le schéma ci-dessous. Le générateur G a une f.é.m E = 5 V et une résistance interne r = 5 Ω, la barre MN de longueur totale L = 0,2 m a une résistance négligeable ; elle crée un court-circuit en refermant le circuit entre les deux rails dont la résistance est également négligeable. On place MN dans l'entrefer d'un aimant en U de largeur ℓ = 6 cm où règne un champ magnétique uniforme de norme B=0.2T.

*Figure : rails de Laplace reliés au générateur G (E, r), barre MN, aimant en U de largeur ℓ, champ $\vec{B}$*

**1.** Expliquez comment on doit placer l'aimant en U pour obtenir un champ magnétique $\vec{B}$ perpendiculaire au plan du schéma (ou des rails) et dirigé vers le haut tel qu'il est représenté sur le schéma.

**2.** Déterminez le sens et l'intensité du courant dans la barre MN.

**3.** Déterminez en direction, sens et grandeur la force de Laplace agissant sur la barre MN. (Aidez vous d'un schéma représentant les vecteurs significatifs).

**4.** La barre MN se déplace à vitesse constante dans le champ magnétique sur une longueur de 8 cm dans le sens imposé par la force de Laplace. Déterminer le flux à travers la surface balayée par la barre.(0,5pt)

**5.** Quelle est alors la force électromotrice induite dans le circuit si le parcours a lieu en 1 ms?

""", r"""
**1.** L'aimant en U doit être placé de telle sorte que la branche Nord se situe en bas et la branche Sud en haut : les lignes de champ vont du pôle Nord vers le pôle Sud, donc $\vec{B}$ est vertical et dirigé vers le haut.

**2.** Le sens de I à travers MN est de M vers N (du pôle + du générateur vers le pôle −, à l'extérieur du générateur).

Intensité : la barre et les rails ayant une résistance négligeable, la seule résistance du circuit est celle du générateur : $I = \dfrac{E}{r} = \dfrac{5}{5} = 1\ \text{A}$.

**3.** Caractéristiques de $\vec{F}$ : $\vec{F} = I\vec{\ell} \wedge \vec{B}$ avec $\vec{\ell} = \overrightarrow{MN}$ (seule la longueur $\ell$ de barre placée dans le champ subit la force).
- Point d'application : le milieu de la partie de MN placée dans le champ ;
- Direction : parallèle aux rails ;
- Sens : de la droite vers la gauche (règle de la main droite) ;
- Valeur : $F = I\ell B = 1 \times 0{,}06 \times 0{,}2 = 1{,}2 \times 10^{-2}\ \text{N}$.

**4.** La surface balayée est $S = \ell x$ avec $x = 0{,}08\ \text{m}$. En orientant la normale $\vec{n}$ dans le sens imposé par le courant, $\vec{n}$ est opposé à $\vec{B}$ :
$$\varphi = -SB = -B\ell x = -0{,}2 \times 0{,}06 \times 0{,}08 = -9{,}6 \times 10^{-4}\ \text{Wb}$$

**5.** $e = -\dfrac{d\varphi}{dt} = B\ell V$, or $V = \dfrac{x}{\Delta t} = \dfrac{0{,}08}{10^{-3}} = 80\ \text{m/s}$, donc $e = 0{,}2 \times 0{,}06 \times 80 = 0{,}96\ \text{V}$.
""", IND, "fichier", chapitres=[LAP], note="Les schémas du fichier (aimant, vecteurs F, V, B et n) sont décrits en mots.")

_add("bac-c-2010-sn-pc-ex4", r"""
**Exercice 4**

**1.** Une bobine sans noyau de fer est formée de 2000 spires de 6cm de diamètre, réparties uniformément sur une longueur de 40 cm. Cette bobine est placée en série avec un condensateur de capacité réglable (boite de condensateur) une résistance R =60Ω et un milliampèremetre de résistance négligeable. L'ensemble est branché aux bornes d'une prise de courant alternatif sinusoïdal de fréquence 50Hz, de tension efficace 120V. L'intensité efficace passe par un maximum 1,5A pour C=318μF. On demande :

**1.1.** La valeur théorique de l'inductance de la bobine. On donne : $μ_0=4π.10^{-7}$S.I.

**1.2.** La valeur de cette inductance déduite des résultats de l'expérience, expliquer le sens de la différence entre les deux valeurs trouvées.

**1.3.** La valeur de la résistance R' de la bobine.

**2.** On considère maintenant une bobine dont on ne connaît ni la résistance R ni l'inductance L. On se propose de déterminer ces deux grandeurs. Pour cela on réalise le montage suivant : entre deux bornes A et B d'une prise de courant alternatif sinusoïdal, on branche en série, dans l'ordre une résistance connue r = 25 Ω et la bobine à étudier. On appelle C le point de connexion de la résistance à la bobine.

On dispose alors de trois voltmètres : V entre les bornes A et B ; $V_1$ entre A et C et $V_2$ entre C et B. Ils indiquent respectivement les valeurs efficaces : U=110V, $U_1$=45,5V et $U_2$=80V des trois tensions :

$U = V_A - V_B$ ; $u_1=V_A - V_c$ et $u_2=V_c - V_B$

On appelle i la valeur instantanée de l'intensité du courant de fréquence f =50Hz.

**2.1.** Faire le schéma du montage.(0,5pt)

**2.2.** Construire le diagramme de Fresnel relatif à cette expérience représentant les trois tensions $u_1$, $u_2$ et u.(0,5pt)

**2.3.** Calculer l'impédance de la bobine.(0,5pt)

**2.4.** Déterminer la phase de $u_2$ par rapport à i.(0,5pt)

**2.5.** Calculer les valeurs des grandeurs R et L.(0,5pt)

**2.6.** Calculer la puissance moyenne consommée dans le circuit.(1pt)

""", r"""
**1.1.** $\varphi_p = Li$ et $\varphi_p = NSB$ avec $B = \mu_0\dfrac{N}{\ell}i$, d'où $\varphi_p = NS\mu_0\dfrac{N}{\ell}i \Rightarrow L = \dfrac{\mu_0N^2S}{\ell}$.

$L = \dfrac{\pi D^2\mu_0N^2}{4\ell} = \dfrac{\pi \times 0{,}06^2 \times 4\pi \times 10^{-7} \times 2000^2}{4 \times 0{,}4} \approx 36\ \text{mH}$.

**1.2.** À la résonance : $LC\omega^2 = 1 \Rightarrow L_{exp} = \dfrac{1}{4\pi^2N^2C} = \dfrac{1}{4\pi^2 \times 50^2 \times 318 \times 10^{-6}} \approx 32\ \text{mH}$.

*Complément BacUp (non officiel).* On trouve $L_{exp} < L_{th}$ : la formule $L = \dfrac{\mu_0N^2S}{\ell}$ suppose un solénoïde infiniment long ($D \ll \ell$). Ici $D = 6\ \text{cm}$ n'est pas très petit devant $\ell = 40\ \text{cm}$ : le champ est plus faible près des extrémités, donc l'inductance réelle est plus petite que la valeur théorique.

**1.3.** À la résonance : $Z = R + R'$ et $Z = \dfrac{U}{I_0} \Rightarrow R' = \dfrac{U}{I_0} - R = \dfrac{120}{1{,}5} - 60 = 20\ \Omega$.

**2.1.** Schéma : entre A et B, la résistance r (de A à C) puis la bobine (R, L) (de C à B) en série ; le voltmètre V est branché entre A et B, $V_1$ entre A et C, $V_2$ entre C et B.

$U = U_{AB} = 110\ \text{V}$ ; $U_1 = U_{AC} = 45{,}5\ \text{V}$ ; $U_2 = U_{CB} = 80\ \text{V}$.

**2.2.** On prend $i = I_m\cos\omega t$ comme origine des phases ; $u = u_1 + u_2$.
- $\overrightarrow{OA_1}$ représente $u_1 = U_{m1}\cos\omega t$ : il est porté par l'axe des phases (r est une résistance pure) ;
- $\overrightarrow{A_1A}$ représente $u_2 = U_{m2}\cos(\omega t + \varphi_2)$ : il fait l'angle $\varphi_2$ avec l'axe ;
- $\overrightarrow{OA} = \overrightarrow{OA_1} + \overrightarrow{A_1A}$ représente $u = U_m\cos(\omega t + \varphi)$.

**2.3.** $Z_2 = \dfrac{U_2}{I}$ et $r = Z_1 = \dfrac{U_1}{I} \Rightarrow Z_2 = \dfrac{U_2}{U_1}r = \dfrac{80}{45{,}5} \times 25 \approx 44\ \Omega$.

**2.4.** $\overrightarrow{OA} = \overrightarrow{OA_1} + \overrightarrow{A_1A} \Rightarrow OA^2 = OA_1^2 + A_1A^2 + 2\,OA_1 \cdot A_1A\cos\varphi_2$, d'où :
$$\cos\varphi_2 = \frac{U^2 - U_1^2 - U_2^2}{2U_1U_2} = \frac{110^2 - 45{,}5^2 - 80^2}{2 \times 45{,}5 \times 80} \approx 0{,}5 \Rightarrow \varphi_2 = \frac{\pi}{3}\ \text{rad}$$
La tension $u_2$ est en avance de $\dfrac{\pi}{3}$ sur i.

**2.5.** $\cos\varphi_2 = \dfrac{R}{Z_2} \Rightarrow R = Z_2\cos\varphi_2 = 22\ \Omega$.

$\tan\varphi_2 = \dfrac{L\omega}{R} \Rightarrow L = \dfrac{R\tan\varphi_2}{2\pi f} = \dfrac{22\sqrt{3}}{100\pi} \approx 0{,}12\ \text{H}$.

**2.6.** $P = (r + R)I^2 = \dfrac{(r + R)U_1^2}{r^2} = \dfrac{47 \times 45{,}5^2}{25^2} \approx 155{,}7\ \text{W}$.
""", RLC, "fichier", chapitres=[IND], note="Le fichier explique l'écart entre les deux inductances par l'absence de noyau de fer ; la bobine est sans noyau dans les deux cas, l'écart vient de la longueur finie du solénoïde (complément BacUp). Le schéma du montage et la construction de Fresnel sont décrits en mots.")

_add("bac-c-2010-sn-pc-ex5", r"""
**Exercice 5**

**1.** L'extrémité O d'une lame vibrante décrit un mouvement rectiligne sinusoïdal vertical de fréquence N=50Hz et d'amplitude a=0,5cm.

**1.1.** Donner son équation horaire sachant que l'on prend t=0 quand la lame passe par la position d'élongation maximale positive.(1pt)

**1.2.** On éclaire la lame à l'aide d'éclairs très brefs, jaillissant à intervalles de temps égaux. Calculer les fréquences des éclairs pour lesquelles la lame parait unique et immobile, sachant que les fréquences des éclaires $N_e$ sont telles que : 10Hz < $N_e$ < 50Hz.(1pt)

**2.** La lame vibrante est maintenant reliée à un fil où les vibrations se propagent à la célérité C=5m/s.

On suppose qu'il n'y a pas de réflexion ni amortissement des ondes.

**2.1.** Calculer la longueur d'onde λ .(0,5pt)

**2.2.** Etablir l'équation de la vibration d'un point M de la corde situé à la distance 22,5cm du point O. (1pt)

**2.3.** Quelle est l'état vibratoire du point M par rapport au point O ?(0,5pt)

""", r"""
**1.1.** $x = X_m\cos(\omega t + \varphi)$ et $V = -\omega X_m\sin(\omega t + \varphi)$.

À $t = 0$ : $x_0 = X_m\cos\varphi = X_m$ et $V_0 = -\omega X_m\sin\varphi = 0 \Rightarrow \cos\varphi = 1$, donc $\varphi = 0$.

Avec $X_m = a = 0{,}5\ \text{cm} = 5 \times 10^{-3}\ \text{m}$ et $\omega = 2\pi N = 100\pi\ \text{rad/s}$ : $x = 5 \times 10^{-3}\cos(100\pi t)$ (en m).

**1.2.** La lame paraît unique et immobile si $N = KN_e$ (K entier), soit $N_e = \dfrac{N}{K}$.

$10 < \dfrac{50}{K} < 50 \Rightarrow 1 < K < 5$, donc $K \in \{2 ; 3 ; 4\}$ :

| K | 2 | 3 | 4 |
|---|---|---|---|
| $N_e$ (Hz) | 25 | 16,7 | 12,5 |

**2.1.** $\lambda = CT = \dfrac{C}{N} = \dfrac{5}{50} = 0{,}1\ \text{m}$.

**2.2.** Le point M reproduit le mouvement de O avec le retard $\theta = \dfrac{x}{C}$ : $y_M(t) = y_O(t - \theta)$.
$$y_M(t) = 5 \times 10^{-3}\cos\left(100\pi t - \frac{2\pi x}{\lambda}\right) \quad \text{avec} \quad \frac{2\pi x}{\lambda} = \frac{2\pi \times 0{,}225}{0{,}1} = 4{,}5\pi$$
d'où $y_M(t) = 5 \times 10^{-3}\cos\left(100\pi t - \dfrac{\pi}{2}\right)$ pour $t \geq \theta = 0{,}045\ \text{s}$ ($y_M = 0$ avant).

**2.3.** $\Delta\varphi = \varphi_O - \varphi_M = \dfrac{\pi}{2}$ (modulo $2\pi$) : M et O vibrent en quadrature de phase (M est en retard de $\dfrac{\pi}{2}$ sur O).
""", OND, "fichier", chapitres=[OSC], note="Le fichier prend une amplitude de 5.10^-2 m alors que a = 0,5 cm = 5.10^-3 m. En 1.2 il garde K = 1 (Ne = 50 Hz), exclu par l'inégalité stricte Ne < 50 Hz : les fréquences sont 25 ; 16,7 et 12,5 Hz.")

# ═══════════════════════════════ C 2010 — session complémentaire ══════════════
# Recueil IPN « Corrigé des sujets du baccalauréat 7e C 2002-2012 »
# (PC_C_recueil_2002-2012_corrige.pdf, p. 141-148), sans restriction d'usage →
# corrigés transcrits ; parties fausses refaites par BacUp, notées.

_add("bac-c-2010-sc-pc-ex1", r"""
**Exercice 1 :**

**1.** Les valeurs des potentiels standards des couples d'oxydo-réduction sont respectivement $E^0_{I_2/I^-} = 0,54V$ et $E^0_{H_2O_2/H_2O} = 1,77V$

L'équation de la réaction d'oxydation des ions iodure en diiode par le peroxyde d'hydrogène ou eau oxygénée, s'écrit : $H_2O_2 + 2I^- + 2H_3O^+ \rightarrow I_2 + 4H_2O$

**1.1.** Ecrire les demi-équations d'oxydoréduction correspondant aux deux couples envisagés. (1pt)

**1.2.** A l'instant t=0, on mélange 10mL d'une solution d'iodure de potassium de concentration 0,10 mol/L, 10 mL d'une solution d'acide sulfurique de concentration en ion $H_3O^+$ égale 1mol/L, 8 mL d'eau et 2,0mL d'eau oxygénée de concentration molaire 0,10mol/L.

Calculer en moles, pour t=0, les quantités de matières de $I^-$, $H_2O_2$ et $H_3O^+$ En déduire le réactif limitant.(1pt)

*Figure : courbe $[I_2]$ x $10^{-3}$ (mol/L) en fonction de t(min) de 0 à 100, valeurs 1 à 6, avec une tangente*

**1.3.** Calculer la concentration maximale $[I_2]$ produite par la réaction.

**2.** Le diiode formé étant coloré, sa concentration est mesurée par une méthode optique grâce à un pectrophotomètre. On trace la courbe de la variation de la concentration molaire du diiode à différentes dates (voir courbe ci-contre).

**2.1.** Quelle est la concentration du diiode au bout d'un temps très long? Est-elle conforme au résultat obtenu précédemment?

*D'après le corrigé :* la tangente à la courbe au point d'abscisse $t = 30\ \text{min}$ passe par les points $A(0 ; 4 \times 10^{-3}\ \text{mol/L})$ et $B(60\ \text{min} ; 8 \times 10^{-3}\ \text{mol/L})$.

**2.2.** Calculer la vitesse de formation du diiode à la date t=30min ; en déduire la vitesse de disparition des ions iodure.

""", r"""
**1.1.** Les demi-équations sont :
- Réduction : $H_2O_2 + 2H_3O^+ + 2e^- \rightleftharpoons 4H_2O$
- Oxydation : $2I^- \rightleftharpoons I_2 + 2e^-$

**1.2.** Les quantités de matière à $t = 0$ sont :
$$n^0_{I^-} = C_1V_1 = 0{,}1 \times 10 \times 10^{-3} = 10^{-3}\ \text{mol}$$
$$n^0_{H_3O^+} = C_2V_2 = 1 \times 10 \times 10^{-3} = 10^{-2}\ \text{mol}$$
$$n^0_{H_2O_2} = C_3V_3 = 0{,}1 \times 2 \times 10^{-3} = 2 \times 10^{-4}\ \text{mol}$$
$\dfrac{n^0_{H_2O_2}}{1} < \dfrac{n^0_{I^-}}{2}$ (et $< \dfrac{n^0_{H_3O^+}}{2}$), donc $H_2O_2$ est le réactif limitant.

**1.3.** $\dfrac{n^\infty_{I_2}}{1} = \dfrac{n^0_{H_2O_2}}{1} = 0{,}2 \times 10^{-3}\ \text{mol}$.

Le volume total est $V_t = 10 + 10 + 8 + 2 = 30\ \text{mL}$ : $[I_2]_\infty = \dfrac{n^\infty_{I_2}}{V_t} = \dfrac{0{,}2 \times 10^{-3}}{30 \times 10^{-3}} \approx 6{,}66 \times 10^{-3}\ \text{mol/L}$.

**2.1.** D'après la courbe, $[I_2]_\infty \approx 6{,}6 \times 10^{-3}\ \text{mol/L}$ : ce résultat est bien en accord avec la valeur calculée.

**2.2.** Pour calculer la vitesse de formation du diiode à $t = 30\ \text{min}$, on choisit deux points de la tangente à la courbe au point d'abscisse $t = 30\ \text{min}$ : $A(0 ; 4 \times 10^{-3})$ et $B(60 ; 8 \times 10^{-3})$.
$$V = \frac{(8 - 4) \times 10^{-3}}{60 - 0} \approx 6{,}66 \times 10^{-5}\ \text{mol/L.min}$$
D'après l'équation-bilan : $\dfrac{V_{I_2}}{1} = \dfrac{V_{I^-}}{2} \Rightarrow V_{I^-} = 2V_{I_2} \approx 13{,}3 \times 10^{-5}\ \text{mol/L.min}$.
""", CIN, "fichier", chapitres=[AB])

_add("bac-c-2010-sc-pc-ex2", r"""
**Exercice 2**

**1.** Donner les noms des composés suivants et préciser leurs fonctions :

(A) $CH_3-CH(CH_3)-CHO$ ; (B) : $CH_3-CH(CH_3)-COOH$ ; (C) :$CH_3-CH_2COCl$ ; (D) : $CH_3-CH(OH)-CH_2-CH_3$ (1pt)

**2.** L'oxydation ménagée du composé D par une solution de permanganate de potassium $(MnO_4^- + K^+)$conduit à un corps organique qui réagit positivement avec la DNPH mais ne réagit pas avec la liqueur de Fehling.

**2.1.** Ecrire les équations électroniques correspondantes, en déduire l'équation bilan. (1pt)

**2.2.** Préciser le nom et la fonction du composé organique obtenu. (1pt)

""", r"""
**1.**
- A : $CH_3-CH(CH_3)-CHO$, méthylpropanal (aldéhyde) ;
- B : $CH_3-CH(CH_3)-COOH$, acide méthylpropanoïque (acide carboxylique) ;
- C : $CH_3-CH_2-COCl$, chlorure de propanoyle (chlorure d'acyle) ;
- D : $CH_3-CHOH-CH_2-CH_3$, butan-2-ol (alcool secondaire).

**2.1.**
$$MnO_4^- + 8H^+ + 5e^- \rightleftharpoons Mn^{2+} + 4H_2O \quad (1)$$
$$CH_3-CHOH-CH_2-CH_3 \rightleftharpoons CH_3-CO-CH_2-CH_3 + 2H^+ + 2e^- \quad (2)$$
On multiplie la première équation par 2 et la deuxième par 5 :
$$2MnO_4^- + 16H^+ + 10e^- \rightleftharpoons 2Mn^{2+} + 8H_2O$$
$$5CH_3-CHOH-CH_2-CH_3 \rightleftharpoons 5CH_3-CO-CH_2-CH_3 + 10H^+ + 10e^-$$
La somme des deux équations donne :
$$2MnO_4^- + 6H^+ + 5CH_3-CHOH-CH_2-CH_3 \rightarrow 2Mn^{2+} + 8H_2O + 5CH_3-CO-CH_2-CH_3$$

**2.2.** Le corps organique obtenu est la butan-2-one (cétone) : il réagit avec la DNPH mais pas avec la liqueur de Fehling.
""", ORG, "fichier")

_add("bac-c-2010-sc-pc-ex3", r"""
**Exercice 3**

On néglige le champ magnétique terrestre et on donne : $μ_0 = 4π.10^{-7}$S.I

On considère une bobine de longueur l=50 cm comprenant N=1000 spires de rayon moyen r=1 cm.

*Figure : bobine d'axe horizontal parcourue par le courant I, centre O, aimant droit NS perpendiculaire à l'axe*

**1.** La bobine est traversée par un courant d'intensité I. L'intensité $B_b$ du vecteur champ magnétique au centre de cette bobine est $10^{-2}$T.

**1.1.** Calculer l'intensité du courant I.

**1.2.** Indiquer par un schéma clair comment se placerait une aiguille aimantée au centre de la bobine en choisissant un sens de parcours du courant.

**2.** Un aimant droit situé dans le plan horizontal est placé perpendiculairement à l'axe de la bobine horizontale, toujours traversée par le même courant.

**2.1.** Reproduire le schéma en représentant au centre de la bobine les vecteurs champs magnétiques $\vec{B_a}$ (de valeur $B_a$= $1,5.10^{-2}$T) crée par l'aimant droit et $\vec{B_b}$ crée par la bobine.

**2.2.** Préciser l'angle α que fait l'aiguille avec sa postions initiale. Quelle est l'intensité $B_t$ du champ résultant ?

**3.** La bobine est maintenant en circuit ouvert. Dans le champ magnétique supposé uniforme horizontal $\vec{B_a}$, un dispositif approprié permet de faire tourner librement la bobine autour d'un axe vertical passant par son centre avec une vitesse angulaire constante ω = 4π rad/ s.

A l'instant t=0, l'axe de la bobine et $\vec{B_a}$ sont parallèles. La normale aux spires étant orientée dans le sens de $\vec{B_a}$, calculer le flux $Φ_0$ de la bobine.

A une date t quelconque, la bobine a tourné de l'angle ϑ= ωt. Montrer que l'expression du flux Φ(t) à travers la bobine est $Φ(t) = NBS\cos ωt$. Le calculer à la date t=0,25s.

""", r"""
**1.1.** $B_b = \mu_0nI \Rightarrow I = \dfrac{B_b}{\mu_0n}$ avec $n = \dfrac{N}{\ell} = \dfrac{10^3}{50 \times 10^{-2}} = 2 \times 10^3\ \text{spires/m}$.

Application numérique : $I = \dfrac{10^{-2}}{4\pi \times 10^{-7} \times 2 \times 10^3} \approx 3{,}98\ \text{A}$.

**1.2.** L'aiguille aimantée s'oriente suivant l'axe de la bobine, dans le sens de $\vec{B_b}$ : son pôle Nord indique le sens de $\vec{B_b}$, donné par la règle de la main droite à partir du sens du courant choisi (la face de sortie des lignes de champ est la face Nord).

**2.1.** Au centre O : $\vec{B_b}$ est porté par l'axe de la bobine (horizontal) et $\vec{B_a}$, créé par l'aimant droit, lui est perpendiculaire (dans le plan horizontal). Le champ résultant est $\vec{B_t} = \vec{B_a} + \vec{B_b}$.

**2.2.** L'aiguille dévie d'un angle α par rapport à sa position initiale tel que :
$$\tan\alpha = \frac{B_a}{B_b} = \frac{1{,}5 \times 10^{-2}}{10^{-2}} = 1{,}5 \Rightarrow \alpha \approx 56{,}3°$$
Le champ résultant a pour intensité $B_t$ telle que $B_t^2 = B_a^2 + B_b^2 \Rightarrow B_t = \sqrt{B_a^2 + B_b^2} \approx 1{,}8 \times 10^{-2}\ \text{T}$.

**3.** $\Phi_0 = NB_aS\cos\theta_0$ avec $\theta_0 = (\vec{B_a}, \vec{n}) = 0$, car à $t = 0$ la normale est orientée dans le sens de $\vec{B_a}$.

S, la surface d'une spire : $S = \pi r^2 = 3{,}14 \times (10^{-2})^2 = 3{,}14 \times 10^{-4}\ \text{m}^2$.

$\Phi_0 = NB_aS = 10^3 \times 1{,}5 \times 10^{-2} \times 3{,}14 \times 10^{-4} \approx 4{,}71 \times 10^{-3}\ \text{Wb}$.

À une date t : $\Phi = NB_aS\cos\theta$ or $\theta = \omega t$, donc $\Phi(t) = NB_aS\cos\omega t$.

Si $t = 0{,}25\ \text{s}$ : $\Phi = 10^3 \times 1{,}5 \times 10^{-2} \times 3{,}14 \times 10^{-4}\cos(4\pi \times 0{,}25) = -4{,}71 \times 10^{-3}\ \text{Wb}$.
""", IND, "fichier", chapitres=[LAP], note="L'énoncé source écrit « r = l cm » ; le corrigé utilise r = 1 cm = 10^-2 m, valeur retenue. Le fichier écrit « tgα = 56,30° » pour α = 56,3°. Les schémas de l'aiguille et des champs sont décrits en mots.")

_add("bac-c-2010-sc-pc-ex4", r"""
**Exercice 4**

Le Polonium 210 est un élément radioactif rare de symbole Po. Son numéro atomique est 84. Cet élément constitue une source de radiations (α). Les notations α et $^4_2He$ sont équivalentes.

Le tableau ci-contre est un extrait de la classification périodique des éléments

| Symbole | Th | Pb | Bi | Po |
|---|---|---|---|---|
| N° atomique | 81 | 82 | 83 | 84 |

**2.1.** Qu'est-ce qu'un noyau radioactif?

**2.2.** Quelle est la composition du noyau de Polonium 210?

**2.3.** Ecrire l'équation traduisant la désintégration de ce noyau.(0,5pt)

**2.** Soit N(t) le nombre de noyaux radioactifs d'un échantillon de Polonium, non désintégrés à la date t.

A t = 0 on note $N_0$ le nombre de noyaux radioactifs initial.

Un détecteur de radioactivité α associé à un compteur à affichage numérique permet d'effectuer les mesures regroupées dans le tableau ci desous

| t (jours) | 0 | 40 | 80 | 120 | 160 | 200 | 240 |
|---|---|---|---|---|---|---|---|
| $N(t)/N_0$ | 1 | 0,82 | 0,67 | 0,55 | 0,45 | 0,37 | 0,30 |
| $-\ln[N(t)/N_0]$ |  |  |  |  |  |  |  |

**2.7.** Compléter la ligne 3 du tableau .

**2.8.** Tracer la courbe f(t) = - ln $[N(t)/N_0]$ en respectant l'échelle :

en abscisse : 1 cm représente 20 jours et en ordonnées : 1 cm représente 0,1.

**2.9.** On rappelle la loi de décroissance du nombre de noyaux non désintégrés d'un échantillon contenant initialement $N_0$ noyaux : $N = N_0e^{-λt}$.Cette loi est-elle en accord avec la représentation graphique précédente ? Justifier la réponse.

**2.10.** Calculer la pente du graphe et déterminer λ constante de radioactivité caractéristique du Polonium 210.

""", r"""
**2.1.** Un noyau radioactif est un noyau instable qui se désintègre spontanément en émettant un rayonnement.

**2.2.** Le noyau de polonium 210 est constitué de 84 protons et de $210 - 84 = 126$ neutrons.

**2.3.** $^{210}_{84}Po \rightarrow {}^4_2He + {}^{206}_{82}Pb$ (conservation du nombre de masse et du nombre de charge ; Z = 82 correspond au plomb).

**2.7.** *Complément BacUp (non officiel).*

| t (jours) | 0 | 40 | 80 | 120 | 160 | 200 | 240 |
|---|---|---|---|---|---|---|---|
| $N(t)/N_0$ | 1 | 0,82 | 0,67 | 0,55 | 0,45 | 0,37 | 0,30 |
| $-\ln[N(t)/N_0]$ | 0 | 0,20 | 0,40 | 0,60 | 0,80 | 0,99 | 1,20 |

**2.8.** Les points ($t$ ; $-\ln[N(t)/N_0]$) sont alignés sur une droite passant par l'origine (de 0 à 1,2 pour t de 0 à 240 jours).

**2.9.** $N = N_0e^{-\lambda t} \Rightarrow \dfrac{N(t)}{N_0} = e^{-\lambda t} \Rightarrow \ln\dfrac{N}{N_0} = -\lambda t$, d'où $-\ln\dfrac{N}{N_0} = \lambda t$.

Donc $-\ln\dfrac{N}{N_0}$ est une fonction linéaire de t, de pente λ, dont la représentation graphique est une droite passant par l'origine : c'est bien en accord avec le graphique précédent.

**2.10.** La pente est $\lambda = \dfrac{0{,}2 - 0}{40 - 0} = 0{,}005\ \text{jour}^{-1}$, soit $\lambda = \dfrac{5 \times 10^{-3}}{86400} \approx 5{,}8 \times 10^{-8}\ \text{s}^{-1}$.
""", NUC, "fichier", note="Le fichier remplit la ligne 3 avec -log10 (0,09 ; 0,17 ; …) au lieu de -ln (0,20 ; 0,40 ; …) alors que son propre graphe monte à 1,2 et que sa pente utilise 0,2 en 40 jours ; la ligne est refaite. Il donne λ = 0,005 s^-1 : l'unité est le jour^-1. Le fichier numérote ses réponses 1.1 à 2.4, l'énoncé 2.1 à 2.10. Le graphe est décrit en mots ; le tableau de l'énoncé, mal découpé à l'extraction, est remis en forme.")

_add("bac-c-2010-sc-pc-ex5", r"""
**Exercice 5**

Dans toute la suite on se place dans le cas où les frottements sont négligeables.

**1.** Un oscillateur est constitué d'un solide S de masse m = 100 g, accroché à un ressort à spires non jointives de constante de raideur k. La position du centre d'inertie G du solide est repérée par son abscisse x dans le repère $(0,\vec{i})$ (voir le schéma 1).

*Figure : Schéma1, ressort horizontal et solide, origine O, axe x*

**2.** A l'équilibre, le centre d'inertie G coïncide avec l'origine O du repère. On réalise l'enregistrement du schéma 2

*Figure : schéma2, sinusoïde x(m) en fonction de t(s) de 0 à 3, amplitude 0,1 m*

**1.1.** En appliquant la RFD, établir l'équation différentielle du mouvement du centre d'inertie G du solide S . (0,75pt)

**1.2.** La solution analytique de l'équation différentielle est de la forme : $x = x_m\cos(\dfrac{2πt}{T_0} + φ)$

Comment nomme-t-on les constantes $x_m$ et φ? Déterminer leurs valeurs à partir de l'enregistrement de la courbe 1 (Schéma2).

**1.3.** Déterminer la période propre $T_0$ de l'oscillateur en utilisant la courbe 1.

**1.4.** Déterminer l'expression de la période propre $T_0$.

En déduire la valeur numérique de la constante de raideur k du ressort.

**2.** On étudie maintenant les différentes formes d'énergie de cet oscillateur.

**2.1.** Exprimer pour le système (ressort-solide S) à une date t, l'énergie potentielle élastique $E_p$ et l'énergie cinétique $E_c$. En déduire l'expression de l'énergie mécanique E en fonction de k, m, x et v. (0,75pt)

**2.2.** Montrer que cette énergie mécanique est constante au cours du mouvement. La calculer à t = 0.

En déduire la vitesse de S au passage par sa position d'équilibre.

**2.3.** Les figures données sur le schéma ci contre

*Figure : Schéma 3, trois courbes d'énergies (mJ) en fonction de t(s) de 0 à 2 : une droite à 20 mJ et deux sinusoïdes entre 0 et 20 mJ, trois cases vides à remplir*

représentent les variations au cours du temps des différentes énergies E, $E_p$ et $E_c$. Compléter le schéma en identifiant chacune des courbes. Justifier.

""", r"""
**1.1.** $\sum \vec{F} = \vec{P} + \vec{R} + \vec{T} = m\vec{a}$.

En projetant sur Ox : $-T = ma \Leftrightarrow -kx = ma$, soit $a + \dfrac{k}{m}x = 0 \Leftrightarrow \ddot{x} + \omega_0^2x = 0$ avec $\omega_0^2 = \dfrac{k}{m}$.

**1.2.** $x = x_m\cos\left(\dfrac{2\pi}{T_0}t + \varphi\right)$ : $x_m$ est l'amplitude et φ la phase à l'origine.

D'après le graphe, $x_m = 0{,}1\ \text{m}$. À $t = 0$ : $x_0 = x_m$ et $V_0 = 0$, donc $x_m\cos\varphi = x_m$ et $-\omega x_m\sin\varphi = 0 \Rightarrow \cos\varphi = 1$ et $\sin\varphi = 0$, d'où $\varphi = 0$.

**1.3.** $T_0 = 1\ \text{s}$ d'après la courbe.

**1.4.** $T_0 = \dfrac{2\pi}{\omega_0} = 2\pi\sqrt{\dfrac{m}{k}}$, d'où $T_0^2 = 4\pi^2\dfrac{m}{k} \Leftrightarrow k = 4\pi^2\dfrac{m}{T_0^2} \approx 4\ \text{N/m}$.

**2.1.** L'énergie potentielle élastique du système (ressort + solide) à un instant t est $E_p = \dfrac{1}{2}kx^2$ ; l'énergie cinétique du même système est $E_c = \dfrac{1}{2}mv^2$.

L'énergie mécanique est : $E = \dfrac{1}{2}kx^2 + \dfrac{1}{2}mv^2$.

**2.2.** Le mouvement est rectiligne sinusoïdal : $x = x_m\cos(\omega_0t + \varphi)$ et $v = -\omega_0x_m\sin(\omega_0t + \varphi)$.
$$E = \frac{1}{2}kx_m^2\cos^2(\omega_0t + \varphi) + \frac{1}{2}m\omega_0^2x_m^2\sin^2(\omega_0t + \varphi)$$
Or $k = m\omega_0^2$, donc $E = \dfrac{1}{2}kx_m^2\left[\cos^2(\omega_0t + \varphi) + \sin^2(\omega_0t + \varphi)\right] = \dfrac{1}{2}kx_m^2 = \text{cte}$.

À $t = 0$ : $E = \dfrac{1}{2}kx_m^2 = \dfrac{1}{2} \times 4 \times 0{,}1^2 = 2 \times 10^{-2}\ \text{J} = 20\ \text{mJ}$.

Au passage par la position d'équilibre : $x = 0$, $E_p = 0$, donc $E = E_{c\,max} = \dfrac{1}{2}mV_{max}^2 \Rightarrow V_{max} = \sqrt{\dfrac{2E}{m}} = \sqrt{\dfrac{2 \times 2 \times 10^{-2}}{0{,}1}} \approx 0{,}63\ \text{m/s}$.

**2.3.** À $t = 0$ : $E_p = E_{p\,max} = E$, $E_c = 0$ et $E = 20\ \text{mJ}$. Donc :
- la droite horizontale à 20 mJ représente l'énergie mécanique E (constante) ;
- la sinusoïde qui part de 20 mJ à $t = 0$ représente $E_p$ ;
- la sinusoïde qui part de 0 à $t = 0$ représente $E_c$.
""", OSC, "fichier", chapitres=[CH], note="Les expressions de l'énergie du fichier contiennent des coquilles (« KX²m ») ; elles sont réécrites. Le schéma 3 complété est décrit en mots.")

CHECKS = {
    "bac-d-2010-sn-pc-ex1": [
        "abs(N(10**Rational(1, 2)) - Rational(316, 100)) < 0.005 and close(Rational(25, 100)/Rational(1, 10), Rational(5, 2)) and close(50/Rational(5, 2), 20)",
        "close(10**-2*Rational(196, 10)*10**-3/(10*10**-3), Rational(196, 100)*10**-2)",
    ],
    "bac-d-2010-sn-pc-ex2": [
        "close(1 - Rational(84, 100), Rational(16, 100)) and close(1 - Rational(53, 100), Rational(47, 100)) and close(1 - Rational(34, 100), Rational(66, 100))",
        "close((Rational(84, 100) - Rational(74, 100))/5, 2*10**-2) and close((Rational(53, 100) - Rational(37, 100))/5, Rational(32, 10)*10**-2)",
    ],
    "bac-d-2010-sn-pc-ex3": [
        "abs(N(Rational(581, 100)*10**-26*(2*10**5)**2/(2*2*(-Rational(16, 10))*10**-19)) + 3630) < 5",
        "abs(N(2*Rational(16, 10)*10**-19*3630/Rational(1, 10)) - Rational(116, 100)*10**-14) < 10**-16 and abs(N(Rational(116, 100)*10**-14/(Rational(581, 100)*10**-26)) - 2*10**11) < 10**9",
        "abs(N(2*Rational(16, 10)*10**-19*84*10**3/(Rational(581, 100)*10**-26)) - Rational(463, 100)*10**11) < 10**9",
        "abs(N(2*Rational(16, 10)*10**-19*84*10**3/(Rational(581, 100)*10**-26)/(2*2*10**10)) - Rational(116, 10)) < 0.05",
        "abs(N(-Rational(116, 10)*Rational(1, 100) + Rational(1, 10)) + Rational(16, 1000)) < 0.001",
        "abs(N(2*10**10/(2*Rational(463, 100)*10**11)) - Rational(216, 10000)) < 0.0001",
    ],
    "bac-d-2010-sn-pc-ex4": [
        "close(Rational(5, 50), Rational(1, 10)) and close(Rational(225, 1000)/5, Rational(45, 1000)) and close(2*Rational(225, 1000)/Rational(1, 10), Rational(9, 2))",
        "close(5*Rational(5, 100), Rational(1, 4)) and close(Rational(50, 3), Rational(50, 3)) and abs(N(Rational(50, 3)) - Rational(167, 10)) < 0.05",
    ],
    "bac-d-2010-sc-pc-ex1": [
        "close(Rational(66, 100)*Rational(40, 88), Rational(3, 10)) and close(39/Rational(3, 10), 130) and close(Rational(130 - 88, 14), 3)",
    ],
    "bac-d-2010-sc-pc-ex2": [
        "close(Rational(1, 10)*30/30, Rational(1, 10)) and close(Rational(742, 100)/Rational(1, 10), Rational(742, 10)) and abs(N((Rational(742, 10) - 32)/14) - 3) < 0.02",
    ],
    "bac-d-2010-sc-pc-ex3": [
        "close(14/Rational(1, 10), 140) and close(Rational(16, 100)*140, Rational(224, 10)) and close(Rational(16, 100)*Rational(98, 10), Rational(1568, 1000))",
        "abs(N(14*cos(pi/6)) - Rational(1212, 100)) < 0.005 and close(14*Rational(1, 2), 7)",
        "abs(N(Rational(49, 10)/(14*cos(pi/6))**2) - Rational(333, 10000)) < 0.0001",
        "abs(N(-Rational(49, 10)/(14*cos(pi/6))**2*225 + 15*tan(pi/6) + Rational(4, 10)) - Rational(156, 100)) < 0.005",
    ],
    "bac-d-2010-sc-pc-ex4": [
        "abs(N(10**-2*Rational(1, 2)/(4*pi*10**-7*1000)) - Rational(398, 100)) < 0.005",
        "abs(N(atan(Rational(3, 2))*180/pi) - Rational(563, 10)) < 0.05 and abs(N(sqrt((Rational(15, 10)*10**-2)**2 + 10**-4)) - Rational(18, 10)*10**-2) < 10**-4",
        "abs(N(1000*Rational(15, 10)*10**-2*pi*10**-4) - Rational(471, 100)*10**-3) < 10**-5 and close(cos(4*pi*Rational(1, 4)), -1)",
        "abs(N(1000*Rational(15, 10)*10**-2*pi*10**-4*4*pi) - Rational(592, 100)*10**-2) < 10**-4",
    ],
    "bac-c-2010-sn-pc-ex1": [
        "abs(N(10**Rational(5, 10)) - Rational(316, 100)) < 0.005 and close(Rational(25, 100)/Rational(1, 10), Rational(5, 2)) and close(50/Rational(5, 2), 20)",
    ],
    "bac-c-2010-sn-pc-ex2": [
        "close(Rational(24, 60), Rational(4, 10)) and close(Rational(296, 10)/74, Rational(4, 10)) and close(Rational(4, 10) - Rational(132, 1000), Rational(268, 1000)) and close(Rational(268, 1000)/Rational(4, 10), Rational(67, 100))",
    ],
    "bac-c-2010-sn-pc-ex3": [
        "close(Rational(5, 5), 1) and close(1*Rational(6, 100)*Rational(2, 10), Rational(12, 1000)) and close(Rational(2, 10)*Rational(6, 100)*Rational(8, 100), Rational(96, 100000))",
        "close(Rational(8, 100)/10**-3, 80) and close(Rational(2, 10)*Rational(6, 100)*80, Rational(96, 100))",
    ],
    "bac-c-2010-sn-pc-ex4": [
        "abs(N(pi*Rational(6, 100)**2*4*pi*10**-7*2000**2/(4*Rational(4, 10))) - Rational(36, 1000)) < 0.001 and abs(N(1/(4*pi**2*50**2*318*10**-6)) - Rational(32, 1000)) < 0.0005 and close(120/Rational(15, 10) - 60, 20)",
        "abs(N(80/Rational(455, 10)*25) - 44) < 0.1 and abs(N((110**2 - Rational(455, 10)**2 - 80**2)/(2*Rational(455, 10)*80)) - Rational(1, 2)) < 0.005",
        "close(44*Rational(1, 2), 22) and abs(N(22*sqrt(3)/(100*pi)) - Rational(12, 100)) < 0.002 and abs(N(47*Rational(455, 10)**2/25**2) - Rational(1557, 10)) < 0.05",
    ],
    "bac-c-2010-sn-pc-ex5": [
        "close(2*pi*50, 100*pi) and close(Rational(50, 2), 25) and abs(N(Rational(50, 3)) - Rational(167, 10)) < 0.05 and close(Rational(50, 4), Rational(125, 10))",
        "close(Rational(5, 50), Rational(1, 10)) and close(2*Rational(225, 1000)/Rational(1, 10), Rational(9, 2)) and close(Rational(225, 1000)/5, Rational(45, 1000))",
    ],
    "bac-c-2010-sc-pc-ex1": [
        "close(Rational(1, 10)*10*10**-3, 10**-3) and close(1*10*10**-3, 10**-2) and close(Rational(1, 10)*2*10**-3, 2*10**-4) and abs(N(2*10**-4/(30*10**-3)) - Rational(666, 100)*10**-3) < 10**-5",
        "abs(N(4*10**-3/60) - Rational(666, 100)*10**-5) < 10**-7 and abs(N(2*4*10**-3/60) - Rational(133, 10)*10**-5) < 10**-6",
    ],
    "bac-c-2010-sc-pc-ex3": [
        "close(10**3/(50*Rational(1, 100)), 2*10**3) and abs(N(10**-2/(4*pi*10**-7*2*10**3)) - Rational(398, 100)) < 0.005",
        "abs(N(atan(Rational(3, 2))*180/pi) - Rational(563, 10)) < 0.05 and abs(N(sqrt(Rational(15, 10)**2 + 1)*10**-2) - Rational(18, 10)*10**-2) < 10**-4",
        "abs(N(10**3*Rational(15, 10)*10**-2*pi*10**-4) - Rational(471, 100)*10**-3) < 10**-5 and close(cos(4*pi*Rational(1, 4)), -1)",
    ],
    "bac-c-2010-sc-pc-ex4": [
        "close(210 - 84, 126) and close(210 - 4, 206) and close(84 - 2, 82)",
        "abs(N(-log(Rational(82, 100))) - Rational(20, 100)) < 0.005 and abs(N(-log(Rational(67, 100))) - Rational(40, 100)) < 0.005 and abs(N(-log(Rational(55, 100))) - Rational(60, 100)) < 0.005 and abs(N(-log(Rational(45, 100))) - Rational(80, 100)) < 0.005 and abs(N(-log(Rational(37, 100))) - Rational(99, 100)) < 0.005 and abs(N(-log(Rational(30, 100))) - Rational(120, 100)) < 0.005",
        "close(Rational(2, 10)/40, Rational(5, 1000)) and abs(N(Rational(5, 1000)/86400) - Rational(58, 10)*10**-8) < 10**-9",
    ],
    "bac-c-2010-sc-pc-ex5": [
        "abs(N(4*pi**2*Rational(1, 10)/1) - 4) < 0.06 and close(Rational(1, 2)*4*Rational(1, 10)**2, 2*10**-2) and abs(N(sqrt(2*2*10**-2/Rational(1, 10))) - Rational(63, 100)) < 0.005",
    ],
}
