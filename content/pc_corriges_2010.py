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

from pc_chapitres import AB, CIN, MCU, OND, ORG  # noqa: E402,F401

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
}
