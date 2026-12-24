"""Physique-chimie — corrigés des épreuves de 2005 dont l'énoncé est vérifié
dans content/pc_sujets (le corrigé remplace alors le renvoi « tombé au bac »).

Énoncés : repris tels quels de content/pc_sujets/PC_<série>_2005_<session>.md
(vérifiés contre le PDF du sujet).

Corrigés, selon le fichier PC_<série>_2005_<session>_corrige.pdf servi par le site :
- fichier sans restriction d'usage : corrigé transcrit (``source="fichier"``) ;
  une partie absente est rédigée et marquée « *Complément BacUp (non officiel).* » ;
- fichier dont l'auteur interdit la modification ou l'usage commercial, ou pas de
  fichier : corrigé rédigé par BacUp selon les habitudes des correcteurs
  mauritaniens (``source="bacup"``, marqué « *Corrigé BacUp (non officiel).* ») ;
  le fichier ne sert qu'à vérifier les résultats, ses écarts vont dans ``note``.
Chaque application numérique est refaite dans CHECKS (fin de fichier).

Chargement (après simulation) :
    python scripts/load_enonces.py pc_corriges_2005 --apply
    python scripts/load_corrections.py pc_corriges_2005 --apply
"""

from pc_chapitres import AB, CH, CIN, IND, LAP, MCU, OND, OPT, ORG, RLC  # noqa: E402,F401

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


# ═══════════════════════════════ D 2005 — session normale ═════════════════════
# Fichier PC_D_2005_sn_corrige.pdf : « Solution » des Annales 2005-2014 de l'IPN,
# sans mention de restriction → corrigés transcrits ; le fichier ne traite pas
# l'exercice 4, rédigé par BacUp.

_add("bac-d-2005-sn-pc-ex1", r"""
**Exercice 1**

**1.** On considère une solution aqueuse $S_a$ d'acide benzoïque $C_6H_5-COOH$ de pH = 3,1 et de concentration volumique molaire $C = 10^{-2} mol/L$ .

**1.1.** Montrer que cet acide est un acide faible et écrire l'équation de sa réaction avec l'eau.

**1.2.** Donner l'expression de la constante d'acidité $K_a$ du couple acide benzoïque-ion benzoate et calculer sa valeur.

**1.3.** Définir le cœfficient d'ionisation α de l'acide et calculer sa valeur.

**1.4.** Montrer que l'expression du $pK_a$ de cet acide peut s'écrire sous la forme $pK_a = pH - \log\frac{\alpha}{1-\alpha}$ . Calculer la valeur du $pK_a$ .

**2.** On prépare une solution $S'_a$ en diluant un volume $V_a = 10mL$ de cet acide ; en lui ajoutant un volume $V_e = 30mL$ d'eau. Préciser le matériel utilisé, les produits, décrire le mode opératoire lors de la dilution et calculer la nouvelle concentration de la solution diluée.

**3.** On dose la solution d'acide diluée $S'_a$ obtenue par une solution aqueuse $S_b$ préparée par dissolution d'une masse $m = 10mg$ d'hydroxyde de sodium dans un volume de $50mL$ d'eau.

**3.1.** Ecrire l'équation de la réaction entre les solutions $S'_a$ et $S_b$ .

**3.2.** Déterminer le volume d'hydroxyde de sodium à verser pour atteindre l'équivalence.

**3.3.** Quelle est la nature de la solution à l'équivalence ? Donner le nom d'un indicateur coloré approprié pour ce dosage et dire pourquoi.

**4.** .Dire comment on peut préparer une solution tampon à partir d'une solution d'acide benzoïque et de sa base conjuguée. Préciser les caractéristiques de cette solution.

$C = 12g/mol$ ; $H = 1g/mol$ ; $O = 16g/mol$ ; $Na = 23g/mol$
""", r"""
**1.1.** $-\log C = 2 \neq pH = 3{,}1$ : l'acide benzoïque est un acide faible. L'équation de sa réaction avec l'eau :
$$C_6H_5-COOH + H_2O \rightleftharpoons C_6H_5-COO^- + H_3O^+$$

**1.2.** $K_a = \dfrac{[H_3O^+][C_6H_5-COO^-]}{[C_6H_5-COOH]}$

Calcul des concentrations :
- $[H_3O^+] = 10^{-pH} = 10^{-3{,}1} = 7{,}94 \times 10^{-4}\ \text{mol/L}$ ;
- électroneutralité : $[H_3O^+] = [C_6H_5-COO^-] + [OH^-]$, et $[H_3O^+] \gg [OH^-]$, donc $[C_6H_5-COO^-] = 7{,}94 \times 10^{-4}\ \text{mol/L}$ ;
- conservation de la matière : $C = [C_6H_5-COOH] + [C_6H_5-COO^-] \Rightarrow [C_6H_5-COOH] = 10^{-2} - 7{,}94 \times 10^{-4} = 9{,}21 \times 10^{-3}\ \text{mol/L}$.

$$K_a = \frac{(7{,}94 \times 10^{-4})^2}{9{,}21 \times 10^{-3}} \approx 6{,}85 \times 10^{-5}$$

**1.3.** Le coefficient d'ionisation est la proportion de molécules d'acide ionisées : $\alpha = \dfrac{[C_6H_5-COO^-]}{C}$ ; A.N. : $\alpha = \dfrac{7{,}94 \times 10^{-4}}{10^{-2}} = 7{,}94\ \%$.

**1.4.** $pH = pK_a + \log\dfrac{[C_6H_5-COO^-]}{[C_6H_5-COOH]} \Rightarrow pK_a = pH - \log\dfrac{[C_6H_5-COO^-]}{[C_6H_5-COOH]}$ ; or $[C_6H_5-COO^-] = C\alpha$ et $[C_6H_5-COOH] = C - C\alpha$, d'où
$$pK_a = pH - \log\frac{C\alpha}{C - C\alpha} = pH - \log\frac{\alpha}{1 - \alpha} \quad \text{A.N. : } pK_a \approx 4{,}2$$

**2.** Matériel : pipette jaugée de 10 mL (avec propipette), fiole jaugée de 40 mL (ou éprouvette graduée pour les 30 mL d'eau) et bécher ; produits : solution mère et eau distillée.

Mode opératoire : on prélève à la pipette le volume $V_a = 10\ \text{mL}$ à diluer, on le verse dans la fiole jaugée, puis on complète avec l'eau distillée jusqu'au trait de jauge et on agite pour homogénéiser.

La quantité d'acide se conserve : $CV_a = C'_aV'_a \Rightarrow C'_a = \dfrac{CV_a}{V'_a} = \dfrac{10^{-2} \times 10}{40} = 2{,}5 \times 10^{-3}\ \text{mol/L}$.

**3.1.** $C_6H_5-COOH + OH^- \rightarrow C_6H_5-COO^- + H_2O$

**3.2.** Concentration de la soude : $C_b = \dfrac{m}{MV_e} = \dfrac{10 \times 10^{-3}}{40 \times 50 \times 10^{-3}} = 5 \times 10^{-3}\ \text{mol/L}$.

À l'équivalence : $C'_aV'_a = C_bV_{bE} \Rightarrow V_{bE} = \dfrac{C'_aV'_aMV_e}{m} = \dfrac{2{,}5 \times 10^{-3} \times 40}{5 \times 10^{-3}} = 20\ \text{mL}$.

**3.3.** À l'équivalence, la solution contient l'ion benzoate, base faible : le milieu est basique. L'indicateur coloré approprié est la phénolphtaléine (zone de virage 8 – 9,9), car le pH à l'équivalence est supérieur à 7 et se trouve dans sa zone de virage.

**4.** Pour préparer une solution tampon à partir de l'acide benzoïque et de sa base conjuguée, on mélange des quantités égales de l'acide et de sa base (pH = pKa = 4,2). Caractéristiques de cette solution : son pH varie très peu après l'ajout modéré d'ions $H_3O^+$, après l'ajout modéré d'ions $OH^-$ et après dilution.
""", AB, "fichier", note="Matériel de dilution précisé (le fichier cite une fiole de 40 mL).")

_add("bac-d-2005-sn-pc-ex2", r"""
**Exercice 2**

Dans un récipient on introduit 3,6g d'eau pure et 17,6g de méthanoate de 1-methyléthyle ester de formule semi-développée : $HCOOCH(CH_3)-CH_3$ .

On ferme le récipient et on porte le mélange à la température $T_1 = 373°C$ .

**1.** .Calculer les quantités de matière d'eau pure et d'ester utilisées.

**2.** Donner les formules semi-développées et les noms des esters ayant la même formule brute que le méthanoate de methyléthyle.

3.La réaction entre le méthanoate de methyléthyle et l'eau conduit à un équilibre chimique dont la réaction directe correspond à la réaction d'hydrolyse de l'ester.

**3.1.** Rappeler les caractéristiques de cette réaction.

**3.2.** Ecrire, à l'aide des formules semi développées, l'équation d'hydrolyse et nommer les produits formés.

**3.3.** Quelle est l'influence de l'augmentation de la température sur la réaction d'hydrolyse ?

**4.** À l'équilibre la masse d'ester présent dans le mélange est 10,56g. Déterminer :

**4.1.** La composition du mélange à l'équilibre.

**4.2.** Le rendement ρ de la réaction sachant qu'il est défini comme suit : $\rho = \frac{n_{alcool(formé à l'équilibre)}}{n_{ester(initial)}}$

**4.3.** Donner l'équation bilan de la réaction d'oxydation ménagée de l'alcool formé par le permanganate de potassium $(K^+ + MnO_4^-)$ en milieu acide ainsi que celle de sa déshydratation intramoléculaire.
""", r"""
**1.** $n_{H_2O} = \dfrac{m}{M_{H_2O}} = \dfrac{3{,}6}{18} = 0{,}2\ \text{mol}$ ; $n_{C_4H_8O_2} = \dfrac{m}{M_{C_4H_8O_2}} = \dfrac{17{,}6}{88} = 0{,}2\ \text{mol}$.

**2.** Les esters de formule brute $C_4H_8O_2$, autres que le méthanoate de 1-méthyléthyle :
- $H-COO-CH_2-CH_2-CH_3$ : méthanoate de propyle ;
- $CH_3-COO-CH_2-CH_3$ : éthanoate d'éthyle ;
- $CH_3-CH_2-COO-CH_3$ : propanoate de méthyle.

**3.1.** Les caractéristiques de cette réaction : lente, athermique et limitée.

**3.2.** $H-COO-CH(CH_3)-CH_3 + H_2O \rightleftharpoons HCOOH + CH_3-CHOH-CH_3$ ; les produits sont l'acide méthanoïque $HCOOH$ et le propan-2-ol $CH_3-CHOH-CH_3$.

**3.3.** L'augmentation de la température augmente la vitesse de la réaction d'hydrolyse, sans modifier l'état d'équilibre (réaction athermique).

**4.1.** $n_{Est} = \dfrac{10{,}56}{88} = 0{,}12\ \text{mol}$. La composition du mélange à l'équilibre : 0,12 mol d'ester, 0,12 mol d'eau, 0,08 mol d'alcool et 0,08 mol d'acide.

**4.2.** Le rendement : $\rho = \dfrac{n_{al}}{n^0_{est}} = \dfrac{0{,}08}{0{,}2} = 0{,}4 = 40\ \%$.

**4.3.** L'alcool formé, le propan-2-ol, est secondaire : son oxydation ménagée donne la propanone.
$$5\,(CH_3-CHOH-CH_3 \rightleftharpoons CH_3-CO-CH_3 + 2H^+ + 2e^-)$$
$$2\,(MnO_4^- + 8H^+ + 5e^- \rightleftharpoons Mn^{2+} + 4H_2O)$$
$$5\,CH_3CHOHCH_3 + 2MnO_4^- + 6H^+ \rightarrow 5\,CH_3COCH_3 + 2Mn^{2+} + 8H_2O$$
Déshydratation intramoléculaire : $CH_3-CHOH-CH_3 \rightarrow CH_3-CH=CH_2 + H_2O$ (propène).
""", ORG, "fichier", note="Équation d'oxydation équilibrée : 8 H2O (le fichier écrit H2O).")

_add("bac-d-2005-sn-pc-ex3", r"""
**Exercice 3**

Un solide ponctuel de masse m=500g glisse sur un plan AO incliné d'un angle $\alpha = 30°$ par rapport à l'horizontale. On enregistre le mouvement de ce solide pendant des intervalles de temps successifs et égaux θ=50ms. Le document de la fig1 représente cet enregistrement.

*Figure : fig1 — enregistrement sur papier quadrillé (carreau de 1cm) des positions $M_1$ à $M_6$, de droite à gauche*

*D'après l'enregistrement :* distances successives $M_1M_2 = 1\ \text{cm}$, $M_2M_3 = 2\ \text{cm}$, $M_3M_4 = 3\ \text{cm}$, $M_4M_5 = 4\ \text{cm}$, $M_5M_6 = 5\ \text{cm}$.

**1.** Calculer les vitesses aux points $M_2$ ; $M_3$ ; $M_4$ et $M_5$ .

**2.** Calculer les accélérations aux points $M_3$ ; $M_4$ , en déduire la nature de son mouvement.

**3.** Le mouvement se fait-il avec frottement ? Si la réponse est positive déterminer la valeur de cette force de frottement f.

**4.** Le solide quitte le plan incliné au point O avec la vitesse $V_0 = 2m.s^{-1}$ et continue son mouvement dans le vide. (voir fig 2)

*Figure : Fig2 — plan incliné AO d'angle α, repère (O ; x ; y) avec y vers le bas, sol*

**4.1.** Préciser la direction et le sens du vecteur $\vec{V_0}$ .

**4.2.** Etudier le mouvement du solide S et calculer l'équation de sa trajectoire.

**4.3.** Déterminer les coordonnées du point de chute du solide s'il a mis 0,5s pour effectuer son mouvement dans le vide.

**4.4.** En utilisant la conservation de l'énergie mécanique, trouver la vitesse au point de chute.
""", r"""
**1.** Calcul des vitesses ($\theta = 50\ \text{ms}$) :
- en $M_2$ : $V_2 = \dfrac{M_1M_3}{2\theta} = \dfrac{3 \times 10^{-2}}{2 \times 50 \times 10^{-3}} = 0{,}3\ \text{m/s}$ ;
- en $M_3$ : $V_3 = \dfrac{M_2M_4}{2\theta} = \dfrac{5 \times 10^{-2}}{2 \times 50 \times 10^{-3}} = 0{,}5\ \text{m/s}$ ;
- en $M_4$ : $V_4 = \dfrac{M_3M_5}{2\theta} = \dfrac{7 \times 10^{-2}}{2 \times 50 \times 10^{-3}} = 0{,}7\ \text{m/s}$ ;
- en $M_5$ : $V_5 = \dfrac{M_4M_6}{2\theta} = \dfrac{9 \times 10^{-2}}{2 \times 50 \times 10^{-3}} = 0{,}9\ \text{m/s}$.

**2.** $a_3 = \dfrac{V_4 - V_2}{2\theta} = \dfrac{0{,}7 - 0{,}3}{0{,}1} = 4\ \text{m/s}^2$ et $a_4 = \dfrac{V_5 - V_3}{2\theta} = \dfrac{0{,}9 - 0{,}5}{0{,}1} = 4\ \text{m/s}^2$ : $a = cste$, le mouvement est rectiligne uniformément accéléré.

**3.** Sans frottement, on aurait $a_2 = g\sin\alpha = 10 \times 0{,}5 = 5\ \text{m/s}^2$ ; l'accélération théorique est différente de l'accélération expérimentale, donc il y a des frottements.

$\vec{P} + \vec{R}_n + \vec{f} = m\vec{a}$ ; projection sur la ligne de plus grande pente : $mg\sin\alpha - f = ma \Rightarrow f = m(a_2 - a) = 0{,}5 \times (5 - 4) = 0{,}5\ \text{N}$.

**4.1.** $\vec{V}_0$ est dirigé suivant le plan incliné AO, vers le bas : il fait l'angle $\alpha = 30°$ avec l'axe $Ox$ (au-dessous de l'horizontale).

**4.2.** $\vec{P} = m\vec{a}$ (axe $Oy$ orienté vers le bas) :
- sur $Ox$ : $a_x = 0$, $V_x = V_0\cos\alpha$, $x = V_0\cos\alpha\,t$ (mouvement uniforme) ;
- sur $Oy$ : $a_y = g$, $V_y = gt + V_0\sin\alpha$, $y = \dfrac{1}{2}gt^2 + V_0\sin\alpha\,t$ (mouvement uniformément accéléré).

L'équation de la trajectoire (arc de parabole) :
$$y = \frac{gx^2}{2V_0^2\cos^2\alpha} + x\tan\alpha \quad \text{A.N. :} \quad y = \frac{5}{3}x^2 + \frac{\sqrt{3}}{3}x = 1{,}67\,x^2 + 0{,}577\,x$$

**4.3.** À $t = 0{,}5\ \text{s}$ : $x = 2 \times \cos 30° \times 0{,}5 = 0{,}87\ \text{m}$ et $y = 5 \times 0{,}25 + 2 \times 0{,}5 \times 0{,}5 = 1{,}75\ \text{m}$ : le point de chute est $M(0{,}87\ \text{m}\ ;\ 1{,}75\ \text{m})$.

**4.4.** Conservation de l'énergie mécanique entre O et M (chute de hauteur $h = 1{,}75\ \text{m}$) :
$$\frac{1}{2}mV_M^2 = \frac{1}{2}mV_0^2 + mgh \Rightarrow V_M = \sqrt{V_0^2 + 2gh} = \sqrt{4 + 2 \times 10 \times 1{,}75} \approx 6{,}24\ \text{m/s}$$
""", CH, "fichier", chapitres=[MCU])

_add("bac-d-2005-sn-pc-ex4", r"""
**Exercice 4**

Une barre MN de longueur $\ell = 20cm$ et de masse $m = 30g$ peut glisser sans frottement sur deux rails parallèles et horizontaux de résistance négligeable qui sont reliés à un générateur G (voir fig 3).

*Figure : Fig3 — générateur G relié à deux rails horizontaux, barre MN posée sur les rails*

Le générateur G a une f.e.m $E = 1,5V$ et une résistance interne $r = 0,5\Omega$ ; la barre MN a une résistance $R = 0,5\Omega$ .

L'ensemble est plongé dans un champ magnétique dont l'intensité $B = 1T$ reste constante.

**1.** Déterminer, dans chacun des cas suivants, les caractéristiques de la force electromagnétique exercée sur la barre en précisant chaque fois si cette force peut la faire glisser sur les rails ; faire un schéma dans chaque cas et calculer l'accélération du mouvement sur les rails s'il y a lieu.

**1.1.** $\vec{B}$ est vertical et ascendant.

**1.2.** $\vec{B}$ est horizontal, perpendiculaire à MN et dirigé de gauche vers la droite.

**1.3.** $\vec{B}$ est horizontal et parallèle à MN.

*Figure : fig 4 — conducteur ohmique R' relié aux rails, barre MN, champ $\vec{B}$*

**2.** Le générateur est remplacé par un conducteur ohmique de résistance $R' = 0,5\Omega$ ; le circuit formé est placé dans un champ magnétique uniforme $\vec{B}$ perpendiculaire aux rails et d'intensité $B = 1T$ ( fig 4 ). A l'instant de date $t = 0s$ , la surface du circuit est $S_0$ et la barre commence à se déplacer de droite vers la gauche avec une vitesse constante $\vec{V}$ .

**2.1.** Etablir l'expression du flux magnétique à travers le circuit à une date t quelconque.

**2.2.** La valeur de la vitesse de déplacement de la barre est $V = 1m.s^{-1}$ ; Calculer la f.e.m induite, l'intensité du courant induit dans le circuit et préciser son sens. Montrer que ce sens vérifie la loi de Lenz.

**3.** On déplace maintenant la barre MN initialement immobile de gauche vers la droite d'un mouvement accéléré d'accélération $a = 0,4m.s^{-2}$ entre les instants $t_1 = 0$ et $t_2 = 1s$ puis d'un mouvement uniforme avec la vitesse acquise à la date $t_2$ .Etablir l'expression du courant induit dans le circuit en fonction du temps t dans les deux phases
""", r"""
**1.** Intensité du courant : $I = \dfrac{E}{r + R} = \dfrac{1{,}5}{0{,}5 + 0{,}5} = 1{,}5\ \text{A}$. Force de Laplace sur la barre : $\vec{F} = I\vec{l} \wedge \vec{B}$, de point d'application le milieu de MN.

**1.1.** $\vec{B}$ vertical ascendant : $\vec{F}$ est horizontale, perpendiculaire à MN, donc parallèle aux rails ; son sens est donné par la règle de la main droite (il dépend du sens du courant dans MN). Intensité : $F = IlB = 1{,}5 \times 0{,}2 \times 1 = 0{,}3\ \text{N}$.

Cette force peut faire glisser la barre sur les rails : $\vec{P} + \vec{R} + \vec{F} = m\vec{a}$, et en projection sur la direction des rails, $F = ma \Rightarrow a = \dfrac{F}{m} = \dfrac{0{,}3}{0{,}03} = 10\ \text{m/s}^2$.

**1.2.** $\vec{B}$ horizontal et perpendiculaire à MN (donc parallèle aux rails) : $\vec{F}$ est perpendiculaire à MN et à $\vec{B}$, donc verticale (vers le haut ou vers le bas selon le sens du courant) ; $F = IlB = 0{,}3\ \text{N}$. Elle n'a pas de composante suivant les rails : elle ne peut pas faire glisser la barre (elle modifie seulement la réaction des rails ; si elle est dirigée vers le haut, elle compense exactement le poids $P = mg = 0{,}3\ \text{N}$).

**1.3.** $\vec{B}$ horizontal et parallèle à MN : $\vec{l}$ et $\vec{B}$ sont colinéaires, donc $\vec{F} = \vec{0}$ : aucune force, la barre ne bouge pas.

**2.1.** Orientons le circuit de façon que la normale $\vec{n}$ aux spires ait le sens de $\vec{B}$. La barre se déplace de droite à gauche, vers le conducteur R' : la surface du circuit diminue, $S = S_0 - lVt$, et
$$\Phi = BS\cos 0 = B(S_0 - lVt)$$

**2.2.** $e = -\dfrac{d\Phi}{dt} = BlV = 1 \times 0{,}2 \times 1 = 0{,}2\ \text{V}$ ; résistance totale du circuit $R + R' = 1\ \Omega$, d'où $i = \dfrac{e}{R + R'} = 0{,}2\ \text{A}$.

$e > 0$ : le courant induit circule dans le sens positif choisi (sens associé à $\vec{n}$ par la règle de la main droite). Loi de Lenz : le flux diminue ; le courant induit crée à l'intérieur du circuit un champ de même sens que $\vec{B}$, qui s'oppose à cette diminution ; de même, la force de Laplace qu'il fait naître sur la barre, $f = ilB = 0{,}04\ \text{N}$, est dirigée vers la droite et s'oppose au déplacement.

**3.** La barre se déplace maintenant de gauche à droite : $S = S_0 + lx$, $\Phi = B(S_0 + lx)$ et $e = -Blv$, $i = -\dfrac{Blv}{R + R'}$.
- Phase 1 ($0 \leq t \leq 1\ \text{s}$) : $v = at = 0{,}4\,t$, d'où $i = -\dfrac{1 \times 0{,}2 \times 0{,}4\,t}{1} = -0{,}08\,t$ (en A).
- Phase 2 ($t \geq 1\ \text{s}$) : $v = 0{,}4\ \text{m/s}$, d'où $i = -0{,}08\ \text{A}$ (courant constant).

Le signe moins indique que le courant circule dans le sens contraire du sens positif choisi.
""", LAP, "bacup", chapitres=[IND], note="Le fichier du site ne traite pas l'exercice 4 : corrigé entièrement rédigé par BacUp, sans corrigé à comparer. Les sens qui dépendent du schéma sont donnés par rapport à l'orientation choisie.")


# ═══════════════════════════════ D 2005 — session complémentaire ═══════════════
# Fichier PC_D_2005_sc_corrige.pdf : « Solution » des Annales 2005-2014 de l'IPN,
# sans mention de restriction → corrigés transcrits.

_add("bac-d-2005-sc-pc-ex1", r"""
**Exercice 1**

**1.** On mélange 36g de propan-l-ol et 36g d'acide éthanoïque.

**1.1.** Ecrire l'équation de la réaction en précisant son nom.

Calculer les nombres de mole $n_1$ d'alcool et $n_2$ d'acide mis en présence initialement.

**2.** On suit l'évolution de la composition du mélange, on détermine à divers instants le nombre de moles n d'acide éthanoïque restant. Les résultats sont traduits par la courbe ci-contre

*Figure : courbe n(mol) en fonction de t, décroissante, graduations 0,2 ; 0,4 ; 0,6 en ordonnée et 0 à 80 en abscisse, unité du temps peu lisible*

*D'après la courbe :* $n$ (mol) d'acide restant en fonction de $t$ (min) ; $n = 0{,}6$ à $t = 0$, $n \approx 0{,}4$ vers $t = 10\ \text{min}$, puis $n$ tend vers $0{,}2\ \text{mol}$ ; la tangente à $t = 30\ \text{min}$ passe par les points ($0$ ; $0{,}4$) et ($60$ ; $0{,}13$) (lecture approchée).

**2.1.** Quelle est la composition molaire du mélange à l'équilibre ?

**2.2.** En déduire la valeur K de la constante d'équilibre.

**3.** Calculer la vitesse instantanée de formation de l'ester à l'instant t=30mn.

**4.** Calculer le temps de demi-réaction.

**5.** On voudrait obtenir 0,56mol d'ester. Dans ce but on ajoute x mole de propan-1-ol au mélange précédemment en équilibre.

**5.1.** Calculer x

**5.2.** A partir de l'équilibre précédent, on élimine tout l'eau à mesure qu'il se forme. Quelle est la composition du mélange final ?
""", r"""
**1.1.** $CH_3-CH_2-CH_2OH + CH_3-COOH \rightleftharpoons CH_3-COO-CH_2-CH_2-CH_3 + H_2O$ : c'est une estérification (l'ester formé est l'éthanoate de propyle).

$n_1(CH_3-CH_2-CH_2OH) = \dfrac{m}{M} = \dfrac{36}{60} = 0{,}6\ \text{mol}$ ; $n_2(CH_3-COOH) = \dfrac{m}{M} = \dfrac{36}{60} = 0{,}6\ \text{mol}$.

**2.1.** À l'équilibre (palier de la courbe) : $n_{ac} = 0{,}2\ \text{mol}$, $n_{al} = 0{,}2\ \text{mol}$, $n_{es} = 0{,}4\ \text{mol}$ et $n_{eau} = 0{,}4\ \text{mol}$.

**2.2.** La constante d'équilibre :
$$K = \frac{[C_5H_{10}O_2][H_2O]}{[C_3H_8O][C_2H_4O_2]} = \frac{0{,}4^2}{0{,}2^2} = 4$$

**3.** $n_{es} = 0{,}6 - n_{ac}$, donc $V_E = \dfrac{dn_{es}}{dt} = -\dfrac{dn_{ac}}{dt}$. De la courbe, on choisit les points ($0$ ; $0{,}4$) et ($60$ ; $0{,}13$) de la tangente à $t = 30\ \text{min}$ :
$$V_E = -\frac{n_2 - n_1}{t_2 - t_1} = -\frac{0{,}13 - 0{,}4}{60 - 0} = 4{,}5 \times 10^{-3}\ \text{mol/min}$$

**4.** À $t_{1/2}$, $n_{es} = \dfrac{0{,}4}{2} = 0{,}2\ \text{mol}$, donc $n_{ac} = 0{,}4\ \text{mol}$ : d'après la courbe, $t_{1/2} \approx 10\ \text{min}$.

**5.1.**

| | alcool | acide | ester | eau |
|---|---|---|---|---|
| départ | $0{,}2 + x$ | $0{,}2$ | $0{,}4$ | $0{,}4$ |
| équilibre | $0{,}2 + x - 0{,}16$ | $0{,}2 - 0{,}16$ | $0{,}56$ | $0{,}56$ |

$$K = \frac{0{,}56^2}{(0{,}2 + x - 0{,}16)(0{,}2 - 0{,}16)} = 4 \Rightarrow 0{,}04 + x = \frac{0{,}56^2}{4 \times 0{,}04} = 1{,}96 \Rightarrow x = 1{,}92\ \text{mol}$$

**5.2.** Si on élimine l'eau à mesure qu'elle se forme, l'équilibre se déplace dans le sens 1 (estérification) jusqu'à disparition du réactif limitant, l'acide. Composition du mélange à la fin de la réaction : $n_{es} = 0{,}6\ \text{mol}$, $n_{eau} = 0$, $n_{al} = 1{,}92\ \text{mol}$, $n_{ac} = 0$.
""", ORG, "fichier", chapitres=[CIN], note="Écart corrigé en 3 : (0,4 − 0,13)/60 = 4,5.10^-3 mol/min (le fichier écrit 1,44.10^-3).")

_add("bac-d-2005-sc-pc-ex2", r"""
**Exercice 2**

Les solutions sont prises à 25C°

**1.** On verse dans un becher un volume $V_B = 20mL$ d'une solution aqueuse $S_B$ d'une amine primaire B à chaine linéaire de formule $R-NH_2$ et de concentration $C_B$ . On dose cette solution B par une solution aqueuse $S_a$ d'acide chlorhydrique de concentration $C_A = 2.10^{-1} mol/L$ .

On constate que lorsqu'on verse un volume $V_A = 20mL$ de la solution $S_a$ le pH-mètre indique la valeur pH = 10,5 et lorsqu'on verse le volume $V_A = 40mL$ de la solution $S_a$ on réalise l'équivalence acido-basique.

**1.1.** Ecrire l'équation de la réaction de l'amine $R-NH_2$ avec l'eau

**1.2.** Ecrire l'équation de la réaction lors du dosage.

**1.3.** Calculer la concentration $C_B$ de la solution $S_B$ .

**1.4.** Préciser la valeur $p_{Ka}$ couple $R-NH_3^+/R-NH_2$

**1.5.** Faire le bilan qualitatif et quantitatif du mélange lorsqu'on a versé le volume $V_A = 20mL$ .

**2.** La réaction entre l'acide propanoïque et le chlorure de thionyle produit un composé organique D et deux autres gaz.

Le composé D réagit avec l'amine pour donner un composé organique E et du chlorure d'alkyl ammonium.

**2.1.** Préciser le nom et la fonction du composé D.

**2.2.** Ecrire l'équation de la réaction entre D et B et déterminer la formule semi développée du composé sachant que sa masse molaire moléculaire est M=115g/mol.

Préciser le nom et la fonction du composé E.

Déterminer la formule semi développée et le nom de l'amine B. Donner les noms et les classes des amines ayant la même formule brute que l'amine B.
""", r"""
**1.1.** $R-NH_2 + H_2O \rightleftharpoons R-NH_3^+ + OH^-$

**1.2.** L'équation-bilan de la réaction du dosage : $R-NH_2 + H_3O^+ \rightarrow R-NH_3^+ + H_2O$

**1.3.** À l'équivalence : $C_AV_{Aéq} = C_BV_B \Rightarrow C_B = \dfrac{C_AV_{Aéq}}{V_B} = \dfrac{2 \times 10^{-1} \times 40}{20} = 4 \times 10^{-1}\ \text{mol/L}$.

**1.4.** Pour $V_A = 20\ \text{mL} = \dfrac{V_{AE}}{2}$, on est à la demi-équivalence : $pK_a = pH = 10{,}5$ (la solution est tampon).

**1.5.** Les espèces chimiques : $R-NH_2$, $H_3O^+$, $R-NH_3^+$, $H_2O$, $OH^-$, $Cl^-$ ($V_S = 40\ \text{mL}$).
- $[H_3O^+] = 10^{-pH} = 10^{-10{,}5} = 3{,}16 \times 10^{-11}\ \text{mol/L}$ ; $[OH^-] = 10^{pH - 14} = 3{,}16 \times 10^{-4}\ \text{mol/L}$ ;
- $[Cl^-] = \dfrac{C_AV_A}{V_S} = \dfrac{2 \times 10^{-1} \times 20}{40} = 10^{-1}\ \text{mol/L}$ ;
- électroneutralité : $[R-NH_3^+] + [H_3O^+] = [Cl^-] + [OH^-] \Rightarrow [R-NH_3^+] \approx [Cl^-] = 0{,}1\ \text{mol/L}$ ;
- conservation de la matière : $[R-NH_2] = \dfrac{C_BV_B}{V_A + V_B} - [R-NH_3^+] = 0{,}2 - 0{,}1 = 0{,}1\ \text{mol/L}$.

**2.** $CH_3-CH_2-COOH + SOCl_2 \rightarrow CH_3-CH_2-COCl + HCl + SO_2$

$CH_3-CH_2-COCl + 2R-NH_2 \rightarrow CH_3-CH_2-CO-NH-R + (R-NH_3^+ + Cl^-)$

**2.1.** D : $CH_3-CH_2-COCl$, chlorure de propanoyle (fonction chlorure d'acyle).

**2.2.** E : $CH_3-CH_2-CO-NH-C_nH_{2n+1}$ ; $M_E = 29 + 28 + 15 + 14n + 1 = 73 + 14n = 115 \Rightarrow n = \dfrac{42}{14} = 3$.

E : $CH_3-CH_2-CO-NH-CH_2-CH_2-CH_3$, N-propylpropanamide (fonction amide).

La formule semi-développée de B (amine primaire à chaîne linéaire) : $CH_3-CH_2-CH_2-NH_2$, propan-1-amine.

Les amines de même formule brute $C_3H_9N$ :
- $CH_3-CH(NH_2)-CH_3$ : propan-2-amine (amine primaire) ;
- $CH_3-CH_2-CH_2-NH_2$ : propan-1-amine (amine primaire) ;
- $CH_3-CH_2-NH-CH_3$ : N-méthyléthanamine (amine secondaire) ;
- $(CH_3)_3N$ : N,N-diméthylméthanamine ou triméthylamine (amine tertiaire).
""", AB, "fichier", chapitres=[ORG], note="Coquille de l'annale corrigée dans l'énoncé (« de de »). Nom corrigé : CH3-CH2-NH-CH3 est la N-méthyléthanamine (le fichier écrit N-méthylpropanamine).")

_add("bac-d-2005-sc-pc-ex3", r"""
**Exercice 3**

Dans tout l'exercice le poids de l'électron sera négligeable devant les autres forces appliquées.

*Figure : cathode C, anode A percée en O'*

**1.** Un faisceau d'électrons est émis sans vitesse par une cathode C et accéléré par une anode A à l'aide d'une différence de potentiel $U_0 = V_A - V_C = 300 V$

**1.1.** Déterminer l'orientation du champ $\vec{E}$ régnant entre C et A et calculer sa valeur si AC=do=3cm.

**1.2.** calculer la vitesse $V_o$ de l'électron lorsqu'il arrive en A. son accélération et ladurée du mouvement entre C et A. On donne : $e = 1,6.10^{-19}C$ , $m = 9,1.10^{-31}kg$ .

Les électrons décrivent un mouvement rectiligne uniforme entre les points O' et. O.

*Figure : C, A, O', O, plaques P1 (+) et P2 (−) de longueur ℓ, axes x et y*

**2.1.** En O les électrons pénètrent avec la vitesse $V_o$ dans une zone où règne un champ électrique dû à une tension U existant entre des plaques P1 et p2 de longueur l et distantes de d.

**2.1.1.** Déterminer l'équation de la trajectoire de l'électron entre les plaques et préciser sa nature.

**2.1.2.** Déterminer la valeur de la déviation angulaire électrique α .

on donne : U = 50V, ℓ =10cm, d = 4cm.

*Figure : C, A, O', O, zone carrée MNPQ de champ magnétique*

**2.2.** On remplace le champ électrique E par un champ magnétique B crée dans une zone carrée MNPQ de coté a=6cm. Les électrons pénètrent dans cette zone au point O avec la même vitesse $V_o$ .

**2.2.1.** Déterminer la nature du mouvement de l'électron dans le champ Magnétique $\vec{B}$ et donner l'expression du rayon de la trajectoire en fonction de e, m ,B et $U_0$ .

**2.2.2.** Déterminer la valeur de la déviation angulaire magnétique α' si les électrons sortent entre P et N. On donne: B = 1,5.10-4T.

**2.2.3.** Quelle est la valeur minimale à donner au champ magnétique $\vec{B}$ pour que l'électron décrit un demi cercle.
""", r"""
**1.1.** Le champ $\vec{E}$ est dirigé de l'anode A vers la cathode C (du potentiel le plus élevé vers le plus bas) ; sa valeur : $E = \dfrac{U_0}{d_0} = \dfrac{300}{3 \times 10^{-2}} = 10^4\ \text{V/m}$.

**1.2.** Théorème de l'énergie cinétique : $\dfrac{1}{2}mV_0^2 = eU_0 \Rightarrow V_0 = \sqrt{\dfrac{2eU_0}{m}} = \sqrt{\dfrac{2 \times 1{,}6 \times 10^{-19} \times 300}{9{,}1 \times 10^{-31}}} \approx 1{,}03 \times 10^7\ \text{m/s}$.

L'accélération : $\sum \vec{F} = m\vec{a} \Rightarrow a = \dfrac{F}{m} = \dfrac{eE}{m} = \dfrac{1{,}6 \times 10^{-19} \times 10^4}{9{,}1 \times 10^{-31}} \approx 1{,}76 \times 10^{15}\ \text{m/s}^2$.

La durée : $d_0 = \dfrac{1}{2}at^2 \Rightarrow t = \sqrt{\dfrac{2d_0}{a}} \approx 5{,}8 \times 10^{-9}\ \text{s}$.

**2.1.1.** Entre les plaques, l'électron (charge $-e$) est soumis à $\vec{F}_e = -e\vec{E}$, dirigée vers la plaque positive $P_1$ (axe $Oy$) :
- $a_x = 0 \Rightarrow x = V_0t$ (1) ;
- $a_y = \dfrac{eE}{m} \Rightarrow y = \dfrac{1}{2}\dfrac{eE}{m}t^2$ (2), avec $E = \dfrac{U}{d}$.

De (1), $t = \dfrac{x}{V_0}$ ; on remplace dans (2) : $y = \dfrac{eU}{2mdV_0^2}x^2$. La trajectoire est un arc de parabole.

**2.1.2.** À la sortie des plaques ($x = l$), la tangente à la trajectoire donne la déviation : $\tan\alpha = \left(\dfrac{dy}{dx}\right)_{x = l} = \dfrac{eUl}{mdV_0^2}$ ; avec $mV_0^2 = 2eU_0$ :
$$\tan\alpha = \frac{Ul}{2dU_0} = \frac{50 \times 0{,}1}{2 \times 0{,}04 \times 300} \approx 0{,}21 \Rightarrow \alpha \approx 0{,}205\ \text{rad} \approx 11{,}8°$$

**2.2.1.** $\sum \vec{F} = m\vec{a} \Rightarrow -e\vec{V} \wedge \vec{B} = m\vec{a}$ : $\vec{a}$ est perpendiculaire à $\vec{V}$ (accélération normale).
- $a_t = \dfrac{dV}{dt} = 0 \Rightarrow V = cste = V_0$ : le mouvement est uniforme.
- $a_n = \dfrac{V_0^2}{R} = \dfrac{eV_0B}{m} \Rightarrow R = \dfrac{mV_0}{eB} = cste$ : le mouvement est circulaire.

$$R = \frac{m}{eB}\sqrt{\frac{2eU_0}{m}} = \frac{1}{B}\sqrt{\frac{2mU_0}{e}}$$

**2.2.2.** Les électrons sortent entre P et N, après avoir traversé la largeur $a$ du champ : $\sin\alpha' = \dfrac{a}{R} = Ba\sqrt{\dfrac{e}{2mU_0}}$.

A.N. : $R = \dfrac{1}{1{,}5 \times 10^{-4}}\sqrt{\dfrac{2 \times 9{,}1 \times 10^{-31} \times 300}{1{,}6 \times 10^{-19}}} \approx 0{,}389\ \text{m}$ ; $\sin\alpha' = \dfrac{0{,}06}{0{,}389} \approx 0{,}154 \Rightarrow \alpha' \approx 8{,}9°$.

**2.2.3.** Pour que l'électron décrive un demi-cercle dans le champ (il ressort par le côté d'entrée, O étant au milieu de ce côté), il faut $2R \leq \dfrac{a}{2}$, soit $R \leq \dfrac{a}{4}$ :
$$\frac{1}{B}\sqrt{\frac{2mU_0}{e}} \leq \frac{a}{4} \Rightarrow B \geq \frac{4}{a}\sqrt{\frac{2mU_0}{e}} \Rightarrow B_{min} = \frac{4}{0{,}06}\sqrt{\frac{2 \times 9{,}1 \times 10^{-31} \times 300}{1{,}6 \times 10^{-19}}} \approx 3{,}89 \times 10^{-3}\ \text{T}$$
""", MCU, "fichier", chapitres=[LAP], note="Écarts corrigés : en 1.1 le fichier divise par 2.10^-2 m (AC = 3 cm, le résultat 10^4 V/m est le bon) ; en 1.2 a ≈ 1,76.10^15 m/s² et t ≈ 5,8.10^-9 s (le fichier arrondit à 5.10^-9 s) ; en 2.1.2 tan α = Ul/(2dU0) ≈ 0,21, α ≈ 0,205 rad (le fichier donne 0,22) ; en 2.2.2 sin α' ≈ 0,154, α' ≈ 8,9° (le fichier donne 8,7°).")

_add("bac-d-2005-sc-pc-ex4", r"""
**Exercice 4**

On fixe l'une des extrémités d'une corde à une lame vibrant sinusoïdalement à une fréquence N=100Hz. L'autre extrémité de la corde est liée à un dispositif d'amortissement qui absorbe l'énergie et empêche la réflexion des ondes.

**1.** Un point M de la corde situé à 2m de l'extrémité de la lame reçoit l'onde progressive 0,1s après le début du mouvement de la lame. Déduire la célérité de l'onde produite.

**2.** A l'instant t=0s la lame part de sa position d'équilibre dans le sens positif. Sachant que l'amplitude des vibrations est a=5mm déterminer l'équation horaire de la source S.

**3.** Déterminer l'équation horaire du mouvement d'un point M situé à une distance x de la source S.

**4.** Représenter la forme de la corde à l'instant t=0,025s.

**5.** On retire la corde et on fixe à l'extrémité de la lame une fourche munie de deux pointes qui trempent légèrement en $S_1$ et $S_2$ à la surface de l'eau d'une large cuve de faible profondeur.

La célérité de propagation des ondes à la surface de l'eau est C = 2 m/s.

**5.1.** Déterminer l'équation horaire du mouvement d'un point M de la surface de l'eau situé à $d_1 = 10cm$ de $S_1$ et à $d_2 = 20cm$ de $S_2$

**5.2.** La distance entre S1 et S2 étant d=8cm déterminer le nombre de franges d'amplitude maximale entre $S_1$ et $S_2$
""", r"""
**1.** $C = \dfrac{x}{\theta} = \dfrac{2}{0{,}1} = 20\ \text{m/s}$

**2.** $y_S = a\cos(\omega t + \varphi)$ et $V = -a\omega\sin(\omega t + \varphi)$. À $t = 0$ : $y = a\cos\varphi = 0$ et $V_0 = -a\omega\sin\varphi > 0$, donc $\varphi = -\dfrac{\pi}{2}$.
$$y_S = 5 \times 10^{-3}\cos\left(200\pi t - \frac{\pi}{2}\right)$$

**3.** $y_M(t) = y_S(t - \theta')$ avec $\theta' = \dfrac{x}{C}$ (pour $t \geq \theta'$) :
$$y_M = 5 \times 10^{-3}\cos\left(200\pi t - \frac{2\pi x}{\lambda} - \frac{\pi}{2}\right)$$

**4.** $\lambda = \dfrac{C}{N} = \dfrac{20}{100} = 0{,}2\ \text{m}$. À $t = 0{,}025\ \text{s}$, la distance parcourue par l'onde est $X = Ct = 20 \times 0{,}025 = 0{,}5\ \text{m}$, soit $\dfrac{X}{\lambda} = 2{,}5$ : l'onde s'étend sur $2{,}5\lambda$. Pour $0 \leq x \leq 0{,}5\ \text{m}$ :
$$y = a\cos\left(200\pi \times 0{,}025 - \frac{2\pi x}{\lambda} - \frac{\pi}{2}\right) = a\cos\left(\frac{\pi}{2} - \frac{2\pi x}{\lambda}\right)$$

| x | 0 | λ/4 | λ/2 | 3λ/4 | λ |
|---|---|---|---|---|---|
| y | 0 | a | 0 | −a | 0 |

La corde a la forme d'une sinusoïde d'amplitude 5 mm et de période spatiale 20 cm, de O jusqu'à $x = 0{,}5\ \text{m}$ ; au-delà, elle est encore au repos.

**5.1.** $y_M = y_1 + y_2$, avec
$$y_1 = a\cos\left(200\pi t - \frac{2\pi d_1}{\lambda} - \frac{\pi}{2}\right) \qquad y_2 = a\cos\left(200\pi t - \frac{2\pi d_2}{\lambda} - \frac{\pi}{2}\right)$$
Avec $\cos p + \cos q = 2\cos\dfrac{p + q}{2}\cos\dfrac{p - q}{2}$ :
$$y_M = 2a\cos\left(\frac{\pi(d_2 - d_1)}{\lambda}\right)\cos\left(200\pi t - \frac{\pi(d_1 + d_2)}{\lambda} - \frac{\pi}{2}\right)$$
Ici $\lambda = \dfrac{C}{N} = \dfrac{2}{100} = 0{,}02\ \text{m}$ ; $\dfrac{\pi(d_2 - d_1)}{\lambda} = 5\pi$ et $\dfrac{\pi(d_1 + d_2)}{\lambda} = 15\pi$, d'où
$$y_M = -10^{-2}\cos\left(200\pi t - \frac{3\pi}{2}\right) = 10^{-2}\cos\left(200\pi t - \frac{\pi}{2}\right)$$

**5.2.** Les points d'amplitude maximale vérifient $\delta = d_2 - d_1 = K\lambda$, avec $-S_1S_2 \leq \delta \leq S_1S_2$ :
$$-\frac{d}{\lambda} \leq K \leq \frac{d}{\lambda} \Rightarrow -\frac{8}{2} \leq K \leq \frac{8}{2} \Rightarrow -4 \leq K \leq 4$$
$K \in \{-4, -3, -2, -1, 0, 1, 2, 3, 4\}$ : il y a 9 franges d'amplitude maximale sur $S_1S_2$ (les valeurs $K = \pm 4$ correspondent aux sources elles-mêmes, donc 7 franges strictement entre $S_1$ et $S_2$).
""", OND, "fichier", note="La courbe du fichier est décrite par son tableau de valeurs ; en 4 la distance est 20 × 0,025 = 0,5 m (le fichier écrit 20.0,02). Précision ajoutée en 5.2 sur les franges passant par les sources.")


# ═══════════════════════════════ C 2005 — session normale ═════════════════════
# Recueil IPN « Corrigé des sujets du baccalauréat 7e C 2002-2012 »
# (PC_C_recueil_2002-2012_corrige.pdf, p. 55-62), sans restriction d'usage →
# corrigés transcrits ; erreurs du fichier corrigées et notées.

_add("bac-c-2005-sn-pc-ex1", r"""
**Exercice 1**

**1.** On considère une solution aqueuse $S_a$ d'acide benzoïque $C_6H_5-COOH$ de pH = 3,1 et de concentration volumique molaire $C = 10^{-2} mol/L$ .

**1.1.** Montrer que cet acide est un acide faible et écrire l'équation de sa réaction avec l'eau.(0.5pt)

**1.2.** Donner l'expression de la constante d'acidité $K_a$ du couple acide benzoïque-ion benzoate et calculer sa valeur.(0,5pt)

**1.3.** Définir le coefficient d'ionisation α de l'acide et calculer sa valeur.(0,5pt)

**1.4.** Montrer que l'expression du $pK_a$ de cet acide peut s'écrire sous la forme $pKa = pH - \log\frac{\alpha}{1-\alpha}$

Calculer la valeur du $pK_a$ .(0,5pt)

**2.** On prépare une solution $S'_a$ en diluant un volume $V_a = 10mL$ de cet acide ; en lui ajoutant un volume $V_e = 30mL$ d'eau. Préciser le matériel et les produits utilisés, décrire le mode opératoire lors de la dilution et calculer la nouvelle concentration de la solution diluée.(0,5pt)

**3.** On dose la solution d'acide diluée $S'_a$ obtenue par une solution aqueuse $S_b$ préparée par dissolution d'une masse m = 10mg d'hydroxyde de sodium dans un volume de50mL d'eau.

**3.1.** Ecrire l'équation de la réaction entre les solutions $S'_a$ ct $S_b$ .(0,5pt)

**3.2.** Déterminer le volume d'hydroxyde de sodium à verser pour atteindre l'équivalence.(0,5pt)

C = 12g/mol; H = 1 g/mol; O = 16g/mol; Na = 23g/mol

""", r"""
**1.1.** $pH = 3{,}1$ et $C = 10^{-2}\ \text{mol/L}$ : $-\log C = 2 \neq pH$, donc l'acide benzoïque est un acide faible.

L'équation de sa réaction avec l'eau : $C_6H_5-COOH + H_2O \rightleftharpoons C_6H_5-COO^- + H_3O^+$.

**1.2.** $K_a = \dfrac{[H_3O^+][C_6H_5-COO^-]}{[C_6H_5-COOH]}$.

Calcul des concentrations des espèces chimiques :
- $[H_3O^+] = 10^{-pH} = 10^{-3{,}1} \approx 7{,}94 \times 10^{-4}\ \text{mol/L}$ ;
- électroneutralité : $[H_3O^+] = [C_6H_5-COO^-] + [OH^-]$ ; $[H_3O^+] \gg [OH^-] \Rightarrow [C_6H_5-COO^-] = [H_3O^+] \approx 7{,}94 \times 10^{-4}\ \text{mol/L}$ ;
- conservation de la matière : $C = [C_6H_5-COOH] + [C_6H_5-COO^-] \Rightarrow [C_6H_5-COOH] = C - [C_6H_5-COO^-] \approx 9{,}21 \times 10^{-3}\ \text{mol/L}$.

$$K_a = \frac{(7{,}94 \times 10^{-4})^2}{9{,}21 \times 10^{-3}} \approx 6{,}85 \times 10^{-5}$$

**1.3.** Le coefficient d'ionisation α est le rapport du nombre de moles d'acide ionisé au nombre de moles d'acide introduit : $\alpha = \dfrac{[C_6H_5-COO^-]}{C} \approx 7{,}94\ \%$.

**1.4.** $pH = pK_a + \log\dfrac{[C_6H_5-COO^-]}{[C_6H_5-COOH]} \Rightarrow pK_a = pH - \log\dfrac{[C_6H_5-COO^-]}{[C_6H_5-COOH]}$.

Or $[C_6H_5-COO^-] = C\alpha$ et $[C_6H_5-COOH] = C - \alpha C$, d'où $pK_a = pH - \log\dfrac{C\alpha}{C - \alpha C} = pH - \log\dfrac{\alpha}{1 - \alpha}$.

Application numérique : $pK_a \approx 4{,}2$.

**2.** Matériel : une pipette jaugée de 10 mL et une fiole jaugée de 40 mL. Produits : la solution mère et l'eau distillée.

Mode opératoire : on prélève avec la pipette le volume à diluer ($V_a = 10\ \text{mL}$) et on le met dans la fiole jaugée, puis on complète avec l'eau distillée jusqu'au trait de jauge et on agite pour homogénéiser.

La quantité d'acide se conserve : $C_aV_a = C'_aV'_a \Rightarrow C'_a = \dfrac{C_aV_a}{V'_a} = \dfrac{10^{-2} \times 10}{40} = 2{,}5 \times 10^{-3}\ \text{mol/L}$.

**3.1.** L'équation de la réaction du dosage : $C_6H_5-COOH + OH^- \rightarrow C_6H_5-COO^- + H_2O$.

**3.2.** La concentration de la soude : $C_b = \dfrac{n_b}{V_e} = \dfrac{m}{MV_e} = \dfrac{10 \times 10^{-3}}{40 \times 50 \times 10^{-3}} = 5 \times 10^{-3}\ \text{mol/L}$.

En dosant toute la solution diluée ($V'_a = 40\ \text{mL}$), à l'équivalence : $C'_aV'_a = C_bV_{bE} \Rightarrow V_{bE} = \dfrac{C'_aV'_aMV_e}{m} = \dfrac{2{,}5 \times 10^{-3} \times 40}{5 \times 10^{-3}} = 20\ \text{mL}$.
""", AB, "fichier", note="Le fichier écrit le produit de la réaction du dosage « H3O+ » au lieu de H2O. L'énoncé ne précise pas le volume de S'a dosé ; le corrigé dose les 40 mL de la solution diluée.")

_add("bac-c-2005-sn-pc-ex2", r"""
**Exercice 2**

**1.** On cherche à déterminer la masse molaire moléculaire d'un acide carboxylique saturé A. Pour cela on dissout une masse de 44mg de cet acide dans l'eau et on dose l'acide ainsi obtenu avec une solution d'hydroxyde de sodium de concentration molaire volumique $2,5.10^{-2} mol/L$ . On obtient l'équivalence acido-basique quand on verse un volume de 20mL de la solution d'hydroxyde de sodium.

**1.1.** Déterminer la masse molaire moléculaire de cet acide.(0,5pt)

**1.2.** Trouver la formule brute de cet acide et en déduire ces formules semi développées possibles ainsi que leurs noms. (0,5pt)

**2.** On traite l'acide A à chaîne linéaire avec le chlorure de thionyle et on obtient un composé B avec les gaz chlorure d'hydrogène et dioxyde de soufre.

**2.1.** Ecrire l'équation de la réaction à l'aide des formules semi développées.(0,5pt)

**2.2.** Déterminer la fonction du composé B et son nom.(0,5pt)

**3.** On traite B avec un composé C pour obtenir un ester D de formule $C_6H_{12}O_2$

**3.1.** Déterminer la formule et le nom du composé C.(0,5pt)

**3.2.** On fait l'oxydation ménagée du composé C à l'aide d'un excès de permanganate de potassium $(K^+ + MnO_4^-)$ . Ecrire l'équation de la réaction et donner les noms. et les fonctions des produits organiques.(0,5pt)

**3.3.** Donner deux autres méthodes pour obtenir le composé D.(0,5pt)

On donne : C =12g/mol; H = 1 g/mol; O = 16g/mol

""", r"""
**1.1.** À l'équivalence : $n_a = C_bV_{bE}$ or $n_a = \dfrac{m_a}{M}$, d'où $M = \dfrac{m_a}{C_bV_{bE}} = \dfrac{44 \times 10^{-3}}{2{,}5 \times 10^{-2} \times 20 \times 10^{-3}} = 88\ \text{g/mol}$.

**1.2.** La formule générale de l'acide est $C_nH_{2n+1}-COOH$ : $M = 14n + 46 = 88 \Rightarrow n = \dfrac{88 - 46}{14} = 3$, donc la formule de l'acide est $C_3H_7-COOH$.

Les formules semi-développées possibles sont :
- $CH_3-CH_2-CH_2-COOH$ : acide butanoïque ;
- $CH_3-CH(CH_3)-COOH$ : acide 2-méthylpropanoïque.

**2.1.** $CH_3-CH_2-CH_2-COOH + SOCl_2 \rightarrow CH_3-CH_2-CH_2-COCl + HCl + SO_2$

**2.2.** B : $CH_3-CH_2-CH_2-COCl$ ; c'est un chlorure d'acyle, le chlorure de butanoyle.

**3.1.** L'ester D ($C_6H_{12}O_2$) provient du chlorure de butanoyle (4 atomes de carbone) : le composé C est un alcool à 2 atomes de carbone, l'éthanol $CH_3-CH_2OH$.

**3.2.** Un alcool primaire réagit avec un excès de permanganate de potassium en deux étapes. Il se forme d'abord l'éthanal :
$$MnO_4^- + 8H^+ + 5e^- \rightleftharpoons Mn^{2+} + 4H_2O \quad (1)$$
$$CH_3CH_2OH \rightleftharpoons CH_3CHO + 2H^+ + 2e^- \quad (2)$$
En multipliant (1) par 2 et (2) par 5, puis en faisant la somme :
$$5CH_3CH_2OH + 2MnO_4^- + 6H^+ \rightarrow 5CH_3CHO + 2Mn^{2+} + 8H_2O$$
L'aldéhyde produit s'oxyde ensuite en acide carboxylique :
$$CH_3CHO + H_2O \rightleftharpoons CH_3COOH + 2H^+ + 2e^-$$
$$5CH_3CHO + 2MnO_4^- + 6H^+ \rightarrow 5CH_3COOH + 2Mn^{2+} + 3H_2O$$
Bilan, avec un excès de permanganate : $5CH_3CH_2OH + 4MnO_4^- + 12H^+ \rightarrow 5CH_3COOH + 4Mn^{2+} + 11H_2O$.

Produits organiques : l'éthanal $CH_3CHO$ (aldéhyde), puis l'acide éthanoïque $CH_3COOH$ (acide carboxylique).

**3.3.** L'estérification directe avec l'acide butanoïque :
$$CH_3CH_2CH_2COOH + CH_3CH_2OH \rightleftharpoons CH_3CH_2CH_2COOCH_2CH_3 + H_2O$$
L'estérification indirecte avec l'anhydride butanoïque :
$$(CH_3CH_2CH_2CO)_2O + CH_3CH_2OH \rightarrow CH_3CH_2CH_2COOCH_2CH_3 + CH_3CH_2CH_2COOH$$
""", ORG, "fichier", chapitres=[AB], note="Le fichier nomme B « chlorure d'éthanoyle » au lieu de chlorure de butanoyle. Ses équations 3.2 ne sont pas équilibrées (« CH3CH2OH + 2MnO4- … → 5CH3CHO » et « 5CH3CH2OH + 2MnO4- + 6H+ → 5CH3COOH + 2Mn2+ + 3H2O ») ; elles sont rééquilibrées et le bilan global est ajouté.")

_add("bac-c-2005-sn-pc-ex3", r"""
**Exercice 3**

Un solide ponctuel de masse m=200g glisse sur un plan OA incliné d'un angle α=60° par rapport à la verticale. Il part du point O origine de l'axe orienté X'X avec une vitesse initiale de valeur $V_0$ . Au cours de son mouvement, S subit une force de frottement $\vec{f}$ . Un dispositif approprié permet de mesurer la vitesse V instantanée du solide pour différentes positions x. La courbe représentative de $V^2 = f(x)$ est donné par la fig 2

*Figure : fig1 — plan incliné OA, axe X'X orienté vers le haut, angle α avec la verticale*

**1.** Déterminer graphiquement l'équation $V^2 = f(x)$ . (0,5pt)

*Figure : fig2 — droite $V^2$ (m²/s²) en fonction de x (m), ordonnée à l'origine 1, graduations 1 et 5 en ordonnée, 0,5 en abscisse*

**2.** En utilisant le théorème de l'énergie cinétique, établir l'expression de V en fonction de x. (0.[?]

**3.** En déduire les valeurs de la force de frottement $\vec{f}$ et de la vitesse $V_0$ . (0,5pt)

**4.** Au point d'abscisse x =0,5m, l'énergie mécanique E du système {solide -terre} est égale au double de l'énergie cinétique. En déduire la position adoptée pour le plan de référence de l'énergie potentielle de pesanteur. (0.5pt)

**5.**

**5.1.** Donner l'expression de l'énergie cinétique $E_c$ et de l'énergie potentielle $E_p$ du système {solide-terre} en fonction de x en prenant pour référence de l'énergie potentielle le plan horizontal situé à 0,5 m en dessous du point O.

**5.2.** Sur un même graphique, représenter les courbes $E_c = f(x)$ et $E_p = g(x)$ pour les valeurs de x telles que $0 \le x \le 1m$ . (0,5pt)

**5.3.** En déduire l'Expression de E en fonction de x puis tracer la courbe E=h(x). On donne $g = 10m/s^{-2}$ . (0,5pt)

**5.4.** Le solide quitte le plan incliné en A tel que OA=3m.

*Figure : fig3 — repère (O ; x ; y), x orienté vers la gauche, y vers le haut ; plan incliné OA d'angle α avec la verticale ; sol*

**5.4.1.** Donner les caractéristiques du vecteur vitesse du solide en A.(0.5pt)

**5.4.2.** Déterminer les équations paramétriques du mouvement du solide S dans le repère (O; x; y) après avoir quitté le plan incliné.

""", r"""
**1.** $V^2 = f(x)$ est une droite : $V^2 = hx + K$, avec $K = 1\ \text{m}^2/\text{s}^2$ (ordonnée à l'origine) et $h = \dfrac{5 - 1}{0{,}5 - 0} = 8\ \text{m/s}^2$ (coefficient directeur), d'où $V^2 = 8x + 1$.

**2.** Théorème de l'énergie cinétique entre O et le point d'abscisse x :
$$E_c - E_{c0} = W_{\vec{P}} + W_{\vec{R_N}} + W_{\vec{f}} \Rightarrow \frac{1}{2}m(V^2 - V_0^2) = mgx\cos\alpha - fx$$
$$V^2 = 2\left(g\cos\alpha - \frac{f}{m}\right)x + V_0^2$$

**3.** Par identification : $V_0^2 = 1$ et $2\left(g\cos\alpha - \dfrac{f}{m}\right) = 8$, d'où $V_0 = 1\ \text{m/s}$ et $f = m\left(g\cos\alpha - 4\right) = 0{,}2 \times (5 - 4) = 0{,}2\ \text{N}$.

**4.** Au point d'abscisse $x = 0{,}5\ \text{m}$ : $E = E_c + E_p = 2E_c \Rightarrow E_p = E_c > 0$.

Le plan de référence est situé à la distance z en dessous du plan horizontal passant par ce point : $E_p = mgz = \dfrac{1}{2}mV^2 \Rightarrow z = \dfrac{V^2}{2g} = \dfrac{5}{20} = 0{,}25\ \text{m}$.

Le plan de référence est donc situé à $h = x\cos\alpha + z = 0{,}25 + 0{,}25 = 0{,}5\ \text{m}$ en dessous du plan horizontal passant par O.

**5.1.** $E_c = \dfrac{mV^2}{2}$ or $V^2 = 8x + 1$, donc $E_c = \dfrac{m}{2}(8x + 1) = 0{,}8x + 0{,}1$ (en J).

$E_p = mgz$ avec $z = h - x\cos\alpha$, donc $E_p = mg(h - x\cos\alpha) = -mg\cos\alpha \cdot x + mgh = -x + 1$ (en J).

**5.2.** Sur $0 \leq x \leq 1\ \text{m}$ : $E_c$ est une droite croissante de 0,1 J à 0,9 J ; $E_p$ est une droite décroissante de 1 J à 0.

**5.3.** $E = E_c + E_p = -0{,}2x + 1{,}1$ (en J) : droite décroissante de 1,1 J à 0,9 J ; l'énergie mécanique diminue à cause du travail des frottements ($-f = -0{,}2\ \text{N}$ est la pente).

**5.4.1.** Caractéristiques de $\vec{V_A}$ :
- sens : celui du mouvement ;
- direction : la droite OA ;
- norme : $V_A^2 = 8 \times 3 + 1 = 25$, soit $V_A = 5\ \text{m/s}$.

**5.4.2.** Conditions initiales (en A, origine des dates) : $x_0 = OA\sin\alpha$, $y_0 = -OA\cos\alpha$, $V_{0x} = V_A\sin\alpha$, $V_{0y} = -V_A\cos\alpha$.

La RFD donne $\vec{P} = m\vec{a}$ :
- suivant Ox : $a_x = 0$, $V_x = V_A\sin\alpha = \text{cte}$, d'où $x = V_A\sin\alpha \cdot t + OA\sin\alpha$, soit $x = 4{,}3t + 2{,}6$ (en m) ;
- suivant Oy : $a_y = -g$, d'où $y = -\dfrac{1}{2}gt^2 - V_A\cos\alpha \cdot t - OA\cos\alpha$, soit $y = -5t^2 - 2{,}5t - 1{,}5$ (en m).
""", CH, "fichier", chapitres=[CIN], note="Le fichier écrit y = -½gt² - VA sinα t - OA sinα ; avec les conditions initiales en cosα, les valeurs numériques 2,5 et 1,5 qu'il donne sont celles de VA cosα et OA cosα. Les graphes de 5.2 et 5.3 sont décrits en mots.")

_add("bac-c-2005-sn-pc-ex4", r"""
**Exercice 4**

Un spectrographe de masse est constitué de 3 chambres : la chambre 1 d'ionisation, la chambre 2 d'accélération et la chambre 3 de séparation.

*Figure : chambre 1 (trou $O_1$), plaques $P_1$ et $P_2$ (trou $O_2$), chambre 3 avec entrée O, trajectoires vers $A_1$ et $A_2$, point O'*

**1.** Des atomes de zinc Zn sont ionisés dans la chambre 1. Les ions $^{68}Zn^{2+}$ ainsi formés sont accélérés à leur sortie du trou $O_1$ sans vitesse initiale par un champ électrique uniforme $\vec{E}$ existant entre deux plaques $P_1$ et $P_2$ verticales et parallèles distantes de d.

**1.1.** Déterminer le sens de ce champ $\vec{E}$ . (0.75pt)

**1.2.** Calculer la vitesse $V_1$ de l'ion $^{68}Zn^{2+}$ au point $O_2$ . (0.75pt)

**2.** A leur sortie du champ électrique $\vec{E}$ , les ions $^{68}Zn^{2+}$ entrent au point O dans un champ magnétique uniforme $\vec{B}$ perpendiculaire au plan de la figure.

**2.1.** Déterminer la nature du mouvement des ions $^{68}Zn^{2+}$ dans le champ magnétique $\vec{B}$ après avoir précisé son sens. Donner l'expression du rayon $R_1$ , de la trajectoire en fonction de $m_1$ ; e ; B ; E et d. (1pt)

**2.2.** Définir la déviation angulaire α et calculer sa valeur sachant que $O'A_1 = 23.04cm$ et que $OO' \ne O'A_1$ . (0.75pt)

**3.** Dans une deuxième expérience on place dans la chambre d'ionisation 2 un mélange ionique de zinc qui s'ionisent en $^{68}Zn^{2+}$ et $^{A}Zn^{2+}$ de masses respectives $m_1$ et $m_2$ .

**3.1.** Trouver l'expression du rapport $\frac{R_1}{R_2}$ en fonction de m, et $m_2$ où $R_1$ et $R_2$ sont les rayons des trajectoires respectives des ions $^{68}Zn^{2+}$ et $^{A}Zn^{2+}$ .

**3.2.** En déduire la valeur de la masse atomique A de l'isotope Zn (0,5pt)

Applications numériques : $m_p = m_n = 1,67.10^{-27}kg$ ; d = 10cm ; $E = 10^4 V/m$ ; $R_1 = 26.6cm$ ; $R_2 = 27cm$ .

""", r"""
**1.1.** $\vec{F_e} = q\vec{E}$ or $q > 0$, donc $\vec{F_e}$ et $\vec{E}$ ont le même sens : pour accélérer les ions de $O_1$ vers $O_2$, $\vec{E}$ est dirigé de $P_1$ vers $P_2$.

**1.2.** Théorème de l'énergie cinétique : $\dfrac{1}{2}m_1V_1^2 = qU_{P_1P_2}$ or $U_{P_1P_2} = Ed$, donc $V_1 = \sqrt{\dfrac{2qEd}{m_1}}$ avec $q = 2e$ et $m_1 = A_1m_p$ :
$$V_1 = \sqrt{\frac{4eEd}{A_1m_p}} = \sqrt{\frac{4 \times 1{,}6 \times 10^{-19} \times 10^4 \times 0{,}1}{68 \times 1{,}67 \times 10^{-27}}} \approx 7{,}5 \times 10^4\ \text{m/s}$$

**2.1.** $\vec{F_m} = q\vec{V_0} \wedge \vec{B}$ : le trièdre $(q\vec{V_0}, \vec{B}, \vec{F_m})$ est direct ; pour que les ions soient déviés vers $A_1$, $\vec{B}$ est sortant.

Nature du mouvement : $\vec{F_m} = m_1\vec{a}$.
- Projection sur la tangente : $0 = m_1a_T \Rightarrow a_T = 0$, $V = \text{cte} = V_0$ : mouvement uniforme.
- Projection sur la normale : $qV_0B = m_1\dfrac{V_0^2}{R_1} \Rightarrow R_1 = \dfrac{m_1V_0}{qB} = \text{cte}$ : mouvement circulaire.

Le mouvement est circulaire uniforme. Avec $V_0 = \sqrt{\dfrac{4eEd}{m_1}}$ et $q = 2e$ : $R_1 = \dfrac{m_1}{2eB}\sqrt{\dfrac{4eEd}{m_1}} = \dfrac{1}{B}\sqrt{\dfrac{Edm_1}{e}}$.

**2.2.** La déviation magnétique α est l'angle entre le vecteur vitesse à l'entrée et le vecteur vitesse à la sortie du champ : $\alpha = (\vec{V_0}, \vec{V})$.

$\sin\alpha = \dfrac{O'A_1}{R_1} = \dfrac{23{,}04}{26{,}6} \approx 0{,}866 \Rightarrow \alpha \approx 60°$.

**3.1.** $R_1 = \dfrac{1}{B}\sqrt{\dfrac{Edm_1}{e}}$ et $R_2 = \dfrac{1}{B}\sqrt{\dfrac{Edm_2}{e}} \Rightarrow \dfrac{R_1}{R_2} = \sqrt{\dfrac{m_1}{m_2}}$.

**3.2.** $\left(\dfrac{R_1}{R_2}\right)^2 = \dfrac{m_1}{m_2} = \dfrac{A_1}{A_2} \Rightarrow A_2 = A_1\left(\dfrac{R_2}{R_1}\right)^2 = 68 \times \left(\dfrac{27}{26{,}6}\right)^2 \approx 70$.
""", MCU, "fichier", chapitres=[CH], note="Le fichier écrit A2 = A1(R1/R2)², alors que le calcul (70) utilise A2 = A1(R2/R1)². Les schémas (champ E, trajectoire) sont décrits en mots.")

_add("bac-c-2005-sn-pc-ex5", r"""
**Exercice 5**

**1.** On réalise un circuit formé d'une bobine de résistance r et d'inductance L, un condensateur de capacité C, un ampèremètre de résistance négligeable et un GBF délivrant une tension sinusoïdale u(t) de pulsation ω et de valeur efficace 60V. L'ampèremètre indique alors une intensité efficace I = 0,1A.

*Figure : circuit série GBF, ampèremètre A, bobine (L,r), condensateur C*

La tension efficace aux bornes de la bobine est $60\sqrt{3}V$ et celle aux bornes du condensateur est 60V. Le circuit est inductif.

**1.1.** Trouver l'expression de l'impédance Z du circuit en fonction de r, C, L et ω. (0,5pt)

**1.2.** Calculer Z ainsi que l'impédance $Z_1$ de la bobine et l'impédance $Z_2$ du condensateur.

**1.3.** Déterminer, en vous aidant de la construction de Fresnel, le déphasage entre la tension u(t) et l'intensité $i(t) = I\sqrt{2}\cos\omega t$ . Calculer la résistance r de la bobine.

**2.**

**2.1.** Sachant que C=5μF et $N_0 = 100Hz$ calculer la valeur de l'inductance L de la bobine pour laquelle il y'aurait résonance. (0,5pt)

**2.2.** Calculer l'intensité efficace $I_0$ à la résonance.(0,5pt)

**2.3.** Indiquer comment varie l'intensité efficace I en fonction de la fréquence N. On supposera que la fréquence du courant a une valeur maximale de 200Hz .(0.5pt)

**2.4.** Donner l'expression du rapport $\frac{I}{I_0}$ , en fonction de r, C, L et ω puis en fonction de ω, $\omega_0$ et du facteur de qualité $Q = \frac{L\omega_0}{r} = \frac{1}{rC\omega_0}$

""", r"""
**1.1.** $Z = \sqrt{r^2 + \left(L\omega - \dfrac{1}{C\omega}\right)^2}$.

**1.2.** $Z = \dfrac{U}{I} = \dfrac{60}{0{,}1} = 600\ \Omega$ ; $Z_1 = \dfrac{U_1}{I} = \dfrac{60\sqrt{3}}{0{,}1} \approx 1039\ \Omega$ ; $Z_2 = \dfrac{U_2}{I} = \dfrac{60}{0{,}1} = 600\ \Omega$.

**1.3.** Construction de Fresnel : $\overrightarrow{OA_2} = \overrightarrow{OA_1} + \overrightarrow{A_1A_2}$, soit $u = u_c + u_b$, avec $\|\overrightarrow{OA_1}\| = U_c = 60\ \text{V}$ (vertical, vers le bas), $\|\overrightarrow{A_1A_2}\| = U_b = 60\sqrt{3} \approx 104\ \text{V}$ et $\|\overrightarrow{OA_2}\| = U = 60\ \text{V}$ (échelle : 0,5 cm pour 10 V).

Calcul de φ : $\overrightarrow{A_1A_2} = \overrightarrow{OA_2} - \overrightarrow{OA_1}$, d'où :
$$\|\overrightarrow{A_1A_2}\|^2 = \|\overrightarrow{OA_2}\|^2 + \|\overrightarrow{OA_1}\|^2 - 2\|\overrightarrow{OA_1}\| \cdot \|\overrightarrow{OA_2}\|\cos\left(\varphi + \frac{\pi}{2}\right)$$
$$U_b^2 = U^2 + U_c^2 + 2UU_c\sin\varphi \Rightarrow \sin\varphi = \frac{U_b^2 - U^2 - U_c^2}{2UU_c} = 0{,}5 \Rightarrow \varphi = \frac{\pi}{6}\ \text{rad}$$
La tension u(t) est en avance de $\dfrac{\pi}{6}$ sur i(t) (circuit inductif).

Calcul de r : $\cos\varphi = \dfrac{r}{Z} \Rightarrow r = Z\cos\varphi = 600 \times \dfrac{\sqrt{3}}{2} \approx 519{,}6\ \Omega \approx 520\ \Omega$.

**2.1.** $LC\omega_0^2 = 1 \Rightarrow L = \dfrac{1}{4\pi^2N_0^2C} = \dfrac{1}{4\pi^2 \times 100^2 \times 5 \times 10^{-6}} \approx 0{,}51\ \text{H}$.

**2.2.** À la résonance : $U = rI_0 \Rightarrow I_0 = \dfrac{U}{r} = \dfrac{60}{519{,}6} \approx 0{,}115\ \text{A}$.

**2.3.** $\dfrac{U}{I} = Z \Rightarrow I = \dfrac{U}{\sqrt{r^2 + \left(L\omega - \dfrac{1}{C\omega}\right)^2}}$.

Quand N augmente de 0 à 200 Hz, l'intensité efficace I augmente, passe par le maximum $I_0$ à $N_0 = 100\ \text{Hz}$ (résonance), puis diminue : c'est la courbe de résonance $I = f(N)$.

**2.4.** $\dfrac{I}{I_0} = \dfrac{r}{\sqrt{r^2 + \left(L\omega - \dfrac{1}{C\omega}\right)^2}} = \dfrac{1}{\sqrt{1 + \left(\dfrac{L\omega}{r} - \dfrac{1}{rC\omega}\right)^2}}$.

Avec $Q = \dfrac{L\omega_0}{r} = \dfrac{1}{rC\omega_0}$ : $\dfrac{L\omega}{r} = Q\dfrac{\omega}{\omega_0}$ et $\dfrac{1}{rC\omega} = Q\dfrac{\omega_0}{\omega}$, d'où :
$$\frac{I}{I_0} = \frac{1}{\sqrt{1 + Q^2\left(\dfrac{\omega}{\omega_0} - \dfrac{\omega_0}{\omega}\right)^2}}$$
""", RLC, "fichier", note="Le fichier termine par 1/√(1 + Q(ω/ω0 - ω0/ω)²) ; Q doit être au carré, comme le montre sa ligne précédente. La construction de Fresnel et la courbe de résonance sont décrites en mots.")

# ═══════════════════════════════ C 2005 — session complémentaire ══════════════
# Recueil IPN « Corrigé des sujets du baccalauréat 7e C 2002-2012 »
# (PC_C_recueil_2002-2012_corrige.pdf, p. 65-70), sans restriction d'usage →
# corrigés transcrits ; erreurs du fichier corrigées et notées.

_add("bac-c-2005-sc-pc-ex1", r"""
**Exercice 1**

**1.** On mélange 36g de propan-l-ol et 36g d'acide éthanoïque.

**1.1.** Ecrire l'équation de la réaction en prêcisant son nom,

**1.2.** Calculer les nombres de mole $n_1$ d'alcool et $n_2$ d'acide mis en présence initialement.

**2.** On suit l'évolution de la composition du mélange, on détermine à divers instants le nombre de moles n d'acide éthanoïque restant. Les résultats sont traduits par la courbe ci-contre.

*Figure : courbe n(mol) en fonction de t(mn), décroissante à partir de 0,6 mol, avec une tangente tracée ; graduations 0,2 ; 0,4 ; 0,6 en ordonnée et 0 ; 20 ; 40 ; 60 ; 80 en abscisse*

*D'après le corrigé :* à l'équilibre il reste 0,2 mol d'acide ; la tangente au point d'abscisse $t = 30\ \text{mn}$ passe par les points $(0 ; 0{,}37\ \text{mol})$ et $(50\ \text{mn} ; 0{,}2\ \text{mol})$ ; la courbe passe par 0,4 mol vers $t = 10\ \text{mn}$.

**2.1.** Quelle est la composition molaire du mélange à l'équilibre ?

**2.2.** En déduire la valeur K de la constante d'équilibre.

**3.** Calculer la vitesse Instantanée de formation de l'ester à l'instant t=30mn.

**4.** Calculer le temps de demi réaction.

**5.** On voudrait obtenir 0,56mol d'ester. Dans ce but on ajoute x mole de propan-l-ol au mélange précédemment en équilibre.

**5.1.** Calculer x.

**5.2.** A partir de l'équilibre précèdent, on élimine toute l'eau à mesure qu'elle se forme. Quelle est la composition du mélange final ?(0,5pt)

""", r"""
**1.1.** $CH_3-CH_2-CH_2OH + CH_3-COOH \rightleftharpoons CH_3-COO-CH_2-CH_2-CH_3 + H_2O$

C'est une réaction d'estérification (lente, limitée, athermique).

**1.2.** $n_2(CH_3COOH) = \dfrac{m}{M} = \dfrac{36}{60} = 0{,}6\ \text{mol}$ et $n_1(CH_3CH_2CH_2OH) = \dfrac{m}{M} = \dfrac{36}{60} = 0{,}6\ \text{mol}$.

**2.1.** À l'équilibre, il reste 0,2 mol d'acide ; il s'est donc formé $0{,}6 - 0{,}2 = 0{,}4\ \text{mol}$ d'ester :
- $n_{acide} = 0{,}2\ \text{mol}$ ; $n_{alcool} = 0{,}2\ \text{mol}$ ;
- $n_{ester} = 0{,}4\ \text{mol}$ ; $n_{eau} = 0{,}4\ \text{mol}$.

**2.2.** La constante d'équilibre :
$$K = \frac{[C_5H_{10}O_2][H_2O]}{[C_3H_8O][C_2H_4O_2]} = \frac{(0{,}4)^2}{(0{,}2)^2} = 4$$

**3.** La vitesse de formation de l'ester est égale à la vitesse de disparition de l'acide : $V_E = -\dfrac{dn_A}{dt}$. D'après la tangente, qui passe par $(0 ; 0{,}37)$ et $(50 ; 0{,}2)$ :
$$V_E = \frac{0{,}37 - 0{,}2}{50} \approx 3{,}4 \times 10^{-3}\ \text{mol/min}$$

**4.** Le temps de demi-réaction est la durée au bout de laquelle la moitié de l'ester final est formée ($n_{ester} = 0{,}2\ \text{mol}$, soit $n_{acide} = 0{,}4\ \text{mol}$) : d'après la courbe, $t_{1/2} \approx 10\ \text{min}$.

**5.1.**

| | alcool | acide | ester | eau |
|---|---|---|---|---|
| état initial (équilibre précédent + x) | 0,2 + x | 0,2 | 0,4 | 0,4 |
| nouvel équilibre | 0,2 + x − 0,16 | 0,2 − 0,16 | 0,56 | 0,56 |

$$K = \frac{(0{,}56)^2}{(0{,}2 + x - 0{,}16)(0{,}2 - 0{,}16)} = 4 \Rightarrow 0{,}04 + x = \frac{0{,}3136}{0{,}16} = 1{,}96 \Rightarrow x = 1{,}92\ \text{mol}$$

**5.2.** Si on élimine l'eau à mesure qu'elle se forme, l'équilibre se déplace dans le sens 1 (estérification) jusqu'à la disparition du réactif en défaut, l'acide (0,04 mol). Composition du mélange final : $n_{ester} = 0{,}6\ \text{mol}$, $n_{eau} = 0$, $n_{acide} = 0$ et $n_{alcool} = 1{,}96 - 0{,}04 = 1{,}92\ \text{mol}$.
""", ORG, "fichier", chapitres=[CIN], note="Le fichier donne V ≈ 3,3.10^-3 mol/min ; avec les points de tangente qu'il lit, (0,37 - 0,2)/50 = 3,4.10^-3 mol/min.")

_add("bac-c-2005-sc-pc-ex2", r"""
**Exercice 2**

Les solutions sont prises à 25 °C et en considère que le pKa du couple $CH_3NH_3^+/CH_3NH_2$ est égal à 10,7.

**1.** La méthylamine est une base faible appartenant au couple $CH_3NH_3^+/CH_3NH_2$ .

**1.1.** Donner la définition d'une base faible.(0,5pt)

**1.2.** Ecrire l'équation de la réaction de la méthylamine avec l'eau. Citer les espèces chimiques présentes dans la solution obtenue.(0,5pt)

**2.** On mélange un volume $V_1 = 20mL$ d'une solution aqueuse de la méthylamine de concentration $C_1 = 3.10^{-2} mol/L$ avec un volume $V_2$ d'une solution aqueuse d'acide chlorhydrique de concentration $C_2 = 2.10^{-2} mol/L$ ; Le mélange a un pH = 10.

**2.1.** Citer les espèces chimiques présentes dans ce mélange et calculer ou exprimer en fonction de $V_2$ leurs concentrations molaires en supposant négligeables les concentrations : $[H_30^+]$ et $[OH^-]$ devant les autres concentrations.(1pt)

**2.2.** Exprimer le rapport $\frac{[forme-basique]}{[forme-acide]}$ du couple, en déduire la valeur numérique de $V_2$ .

**2.3.** Pour quelle valeur de $V_2$ le pH du mélange serait-il égal au $pK_a$ du couple?

""", r"""
**1.1.** Une base faible est une base qui réagit partiellement avec l'eau en captant un proton $H^+$.

**1.2.** $CH_3-NH_2 + H_2O \rightleftharpoons CH_3-NH_3^+ + OH^-$

Espèces chimiques présentes : $CH_3-NH_2$, $CH_3-NH_3^+$, $OH^-$, $H_3O^+$ (et $H_2O$).

**2.1.** Espèces chimiques présentes dans le mélange : $CH_3-NH_3^+$, $OH^-$, $H_3O^+$, $CH_3-NH_2$, $Cl^-$ (et $H_2O$).
- $[H_3O^+] = 10^{-pH} = 10^{-10}\ \text{mol/L}$ et $[OH^-] = 10^{pH - 14} = 10^{-4}\ \text{mol/L}$ ;
- $[Cl^-] = \dfrac{C_2V_2}{V_1 + V_2} = \dfrac{2 \times 10^{-2}V_2}{20 + V_2}$ (volumes en mL) ;
- électroneutralité ($[H_3O^+]$ et $[OH^-]$ négligeables) : $[CH_3-NH_3^+] = [Cl^-] = \dfrac{2 \times 10^{-2}V_2}{V_1 + V_2}$ ;
- conservation de la matière : $[CH_3-NH_3^+] + [CH_3-NH_2] = \dfrac{C_1V_1}{V_1 + V_2}$, d'où :
$$[CH_3-NH_2] = \frac{C_1V_1}{V_1 + V_2} - \frac{2 \times 10^{-2}V_2}{V_1 + V_2} = \frac{(60 - 2V_2) \times 10^{-2}}{V_1 + V_2}$$

**2.2.** $pH = pK_a + \log\dfrac{[CH_3NH_2]}{[CH_3NH_3^+]} \Rightarrow \dfrac{[CH_3NH_2]}{[CH_3NH_3^+]} = 10^{pH - pK_a} = 10^{-0{,}7} \approx 0{,}2$.

Or $\dfrac{[CH_3NH_2]}{[CH_3NH_3^+]} = \dfrac{60 - 2V_2}{2V_2} = 0{,}2 \Rightarrow 60 - 2V_2 = 0{,}4V_2 \Rightarrow V_2 = \dfrac{60}{2{,}4} = 25\ \text{mL}$.

**2.3.** Lorsque $pH = pK_a$ : $\dfrac{[CH_3NH_2]}{[CH_3NH_3^+]} = 1 \Rightarrow \dfrac{60 - 2V_2}{2V_2} = 1 \Rightarrow V_2 = 15\ \text{mL}$ (demi-équivalence).
""", AB, "fichier", note="Le fichier trouve V2 = 100 mL en 2.2 ; l'équation (60 - 2V2)/(2V2) = 0,2 qu'il écrit donne V2 = 25 mL. Il écrit « CH3+NH2 » pour la méthylamine CH3-NH2.")

_add("bac-c-2005-sc-pc-ex3", r"""
**Exercice 3**

Un solide S de masse m=200g se déplace sur une piste ABC, constituée d'une partie rectiligne et horizontale AB=1,6m et d'une partie curviligne BC de centre O et de rayon r=0,7m. (fig1)

*Figure : Fig1 — piste horizontale AB puis arc BC de centre O, angle α=60° ; repère (C ; x ; y) au point C ; sol*

**1.** Le solide quitte le point A sans vitesse initiale sous l'action d'une force constante $\vec{F}$ qui ne s'exerce qu'entre A et B. On enregistre à des intervalles de temps réguliers θ= 20ms les positions occupées par le solide et on obtient l'enregistrement de la figure 2 ci-contre.

*Figure : Fig2 — enregistrement des positions $A_0$ à $A_5$ sur papier quadrillé, échelle 2mm, sens du mouvement*

*D'après le corrigé :* sur l'enregistrement, la différence entre deux distances parcourues successives est constante et vaut $r = 2\ \text{mm}$.

**1.1.** Déterminer la nature du mouvement et calculer la valeur expérimentale de son accélération

**1.2.** Sachant que la valeur de la force $\vec{F}$ est F = 2N dire est ce que le mouvement se fait sans frottement ou avec frottement. Déterminer la valeur de la réaction exercée par la piste sur le solide ainsi que l'angle α qu'elle fait avec la verticale.

**1.3.** Calculer la valeur de la vitesse au point B. (0,5pt)

**2.** Le solide continue son mouvement sans frottement sur la partie curviligne BC.

**2.1.** Déterminer les caractéristiques de la vitesse au point C.(0,75pt)

**2.2.** Calculer la valeur de la réaction $\vec{R_c}$ qu'exerce la piste sur le solide au point C

**3.** Le solide quitte la piste au point C avec la vitesse $\vec{V_c}$ et effectue un mouvement aérien avant d'atterrir au point D.

**3.1.** Déterminer l'équation de la trajectoire dans le repère $(C, \vec{i}, \vec{j})$ . (0,75pt)

**3.2.** Déterminer les coordonnées des points le plus haut et le plus bas de la trajectoire.

""", r"""
**1.1.** Sur l'enregistrement, la différence entre deux distances parcourues successives est constante : $A_1A_2 - A_0A_1 = A_2A_3 - A_1A_2 = \ldots = r = 2\ \text{mm}$. Le mouvement est rectiligne uniformément varié (accéléré).

$a_{ex} = \dfrac{r}{\theta^2} = \dfrac{2 \times 10^{-3}}{(20 \times 10^{-3})^2} = 5\ \text{m/s}^2$.

**1.2.** En supposant les frottements négligeables : $\sum \vec{F} = m\vec{a} \Rightarrow \vec{P} + \vec{R} + \vec{F} = m\vec{a}$ ; la projection sur l'axe horizontal orienté dans le sens du déplacement donne $F = ma \Rightarrow a = \dfrac{F}{m} = 10\ \text{m/s}^2 \neq a_{ex}$ : il y a donc des frottements.

Calcul de la force de frottement : $\vec{P} + \vec{R_N} + \vec{F} + \vec{f} = m\vec{a}$ ; en projetant sur l'axe du déplacement : $F - f = ma_{ex} \Rightarrow f = F - ma_{ex} = 2 - 0{,}2 \times 5 = 1\ \text{N}$.

Réaction de la piste : $\vec{R} = \vec{f} + \vec{R_N}$ avec $R_N = P = mg = 2\ \text{N}$, d'où $R = \sqrt{f^2 + P^2} = \sqrt{5} \approx 2{,}24\ \text{N}$.

L'angle β que fait la réaction avec la verticale : $\tan\beta = \dfrac{f}{R_N} = \dfrac{1}{2} \Rightarrow \beta \approx 26{,}6°$ (la réaction est inclinée vers l'arrière).

**1.3.** Théorème de l'énergie cinétique entre A et B : $\dfrac{1}{2}mV_B^2 = (F - f) \cdot AB \Rightarrow V_B = \sqrt{\dfrac{2AB(F - f)}{m}} = \sqrt{\dfrac{2 \times 1{,}6 \times 1}{0{,}2}} = 4\ \text{m/s}$.

**2.1.** Caractéristiques de $\vec{V_C}$ :
- direction : la tangente à la piste en C, qui fait l'angle $(\vec{V_C}, \vec{Cx}) = \alpha = 60°$ avec l'horizontale ;
- sens : celui du mouvement (vers le haut) ;
- intensité : théorème de l'énergie cinétique entre B et C, $\dfrac{1}{2}mV_C^2 - \dfrac{1}{2}mV_B^2 = -mgh$ avec $h = r(1 - \cos\alpha) = 0{,}35\ \text{m}$ :
$$V_C^2 = V_B^2 - 2gr(1 - \cos\alpha) = 16 - 7 = 9 \Rightarrow V_C = 3\ \text{m/s}$$

**2.2.** $\vec{P} + \vec{R_C} = m\vec{a}$ ; la projection sur la normale (dirigée vers O) donne $R_C - P\cos\alpha = ma_n = m\dfrac{V_C^2}{r}$ :
$$R_C = mg\cos\alpha + \frac{mV_C^2}{r} = 0{,}2 \times 10 \times 0{,}5 + \frac{0{,}2 \times 9}{0{,}7} \approx 3{,}57\ \text{N}$$

**3.1.** $\vec{P} = m\vec{a}$, avec les conditions initiales en C : $x_0 = 0$, $y_0 = 0$, $V_{0x} = V_C\cos\alpha$, $V_{0y} = V_C\sin\alpha$.
- Suivant Cx : $a_x = 0$, $x = V_C\cos\alpha \cdot t$ ;
- suivant Cy : $a_y = -g$, $V_y = -gt + V_C\sin\alpha$, $y = -\dfrac{1}{2}gt^2 + V_C\sin\alpha \cdot t$.

L'équation de la trajectoire : $y = -\dfrac{g}{2V_C^2\cos^2\alpha}x^2 + x\tan\alpha$, soit $y \approx -2{,}22x^2 + 1{,}73x$ (en m).

**3.2.** Le point le plus haut S correspond à $V_y = 0 \Rightarrow t = \dfrac{V_C\sin\alpha}{g}$ :
$$x_S = \frac{V_C^2\sin\alpha\cos\alpha}{g} \approx 0{,}39\ \text{m} \quad ; \quad y_S = \frac{(V_C\sin\alpha)^2}{2g} \approx 0{,}34\ \text{m}$$
Le point le plus bas est le point d'impact D sur le sol, situé à $h = r(1 - \cos\alpha) = 0{,}35\ \text{m}$ sous C : $y_D = -0{,}35\ \text{m}$.

$-2{,}22x_D^2 + 1{,}73x_D + 0{,}35 = 0 \Rightarrow x_D \approx 0{,}95\ \text{m}$ (racine positive).

Donc $D(0{,}95\ \text{m} ; -0{,}35\ \text{m})$.
""", CH, "fichier", chapitres=[CIN], note="Le fichier trouve VB = 6,93 m/s ; sa formule √(2AB(F - f)/m) donne 4 m/s (comme √(2·a·AB) avec a = 5 m/s²). Il en déduit VC = 5,7 m/s, RC = 10,4 N et xD = 3,07 m ; avec VB = 4 m/s : VC = 3 m/s, RC ≈ 3,57 N, xD ≈ 0,95 m. Il écrit aussi xS = (VC sinα)²/2g ; xS = VC² sinα cosα/g. Les schémas sont décrits en mots.")

_add("bac-c-2005-sc-pc-ex4", r"""
**Exercice 4**

**1.** On considère un solénoïde dont les caractéristiques sont : rayon de la spire R=20cm ; nombre de spires N=1000 spires ; longueur de la bobine $l = 2m$ .

**1.1.** Etablir la formule donnant l'inductance L de ce solénoïde en fonction de R, l et N puis calculer sa valeur. On prendra $\pi^2 \approx 10$ . (1pt)

**1.2.** Calculer la force électromotrice d'auto induction produite dans cette bobine lorsque l'intensité du courant qui circule prend l'une des expressions suivantes ;

$i_1 = 3t + 4$ et $i_2 = 5\sqrt{2}\cos(200\pi t + \frac{\pi}{6})$ (1pt)

*Figure : Fig 3 — courbe i(A) en fonction de t(s) : montée linéaire de 0 à 12 A entre 0 et 0,3 s, palier à 12 A jusqu'à 0,5 s, descente linéaire jusqu'à 0 à 0,7 s*

**1.3.** Les variations de l'intensité du courant en fonction du temps sont maintenant conformes aux indications du graphe (fig 3). Durant l'intervalle de temps [0; 0,7] ; déterminer les diverses valeurs prises par la f.e.m d'auto induction e et représenter les variations de cette grandeur en fonction du temps.

**2.** Le solénoïde de résistance r est branché dans un circuit comprenant un générateur de force électromotrice E et de résistance négligeable, une résistance non inductive R et un interrupteur K. On considère maintenant la période d'établissement du régime permanent.

L'interrupteur a été fermé à l'instant t=0, soit i l'intensité du courant à l'instant t. Etablir l'équation reliant l'intensité i, sa dérivée $\frac{di}{dt}$ et les caractéristiques du circuit.(1pt)

""", r"""
**1.1.** $\varphi = NBS$ avec $B = \mu_0\dfrac{N}{\ell}I$, donc $\varphi = \mu_0\dfrac{N^2}{\ell}SI$ ; or $\varphi = LI$, d'où $L = \mu_0\dfrac{N^2}{\ell}S$ avec $S = \pi R^2$ :
$$L = \frac{4\pi \times 10^{-7} \times 1000^2 \times \pi \times 0{,}2^2}{2} = 0{,}08\ \text{H} \quad (\pi^2 = 10)$$

**1.2.** $e = -L\dfrac{di}{dt}$.
- Pour $i = i_1$ : $\dfrac{di_1}{dt} = 3\ \text{A/s} \Rightarrow e = -0{,}24\ \text{V}$.
- Pour $i = i_2$ : $\dfrac{di_2}{dt} = -5\sqrt{2} \times 200\pi\sin\left(200\pi t + \dfrac{\pi}{6}\right) \Rightarrow e = 0{,}08 \times 5\sqrt{2} \times 200\pi\sin\left(200\pi t + \dfrac{\pi}{6}\right) \approx 355\sin\left(200\pi t + \dfrac{\pi}{6}\right)$ (en V).

**1.3.** $e = -L\dfrac{di}{dt}$ :
- $t \in [0 ; 0{,}3\ \text{s}]$ : $\dfrac{di}{dt} = \dfrac{12}{0{,}3} = 40\ \text{A/s} \Rightarrow e = -3{,}2\ \text{V}$ ;
- $t \in [0{,}3 ; 0{,}5\ \text{s}]$ : $\dfrac{di}{dt} = 0 \Rightarrow e = 0$ ;
- $t \in [0{,}5 ; 0{,}7\ \text{s}]$ : $\dfrac{di}{dt} = \dfrac{-12}{0{,}2} = -60\ \text{A/s} \Rightarrow e = 4{,}8\ \text{V}$.

La représentation de e(t) est formée de paliers : −3,2 V de 0 à 0,3 s, 0 de 0,3 à 0,5 s, puis +4,8 V de 0,5 à 0,7 s.

**2.** Loi d'Ohm pour le circuit (le générateur a une résistance négligeable) : $E = (R + r)i + L\dfrac{di}{dt}$.
""", IND, "fichier", note="Le graphe de e(t) est décrit en mots.")

_add("bac-c-2005-sc-pc-ex5", r"""
**Exercice 5**

Une source lumineuse S éclaire les fentes $S_1$ et $S_2$ de Young. Un écran d'observation E est placé perpendiculairement à la droite passant par S et le milieu de $S_1$ et $S_2$ à une distance D=2m du plan des fentes $S_1$ et $S_2$ .

*Figure : Fig 4 — source S, fentes $S_1$ et $S_2$, écran E à la distance D, point O sur l'écran, abscisse x*

**1.** La source S émet une radiation monochromatique de longueur fonde λ=0,52μm.

**1.1.** Qu'observe-t-on sur l'écran d'observation E ?(0,75pt)

**1.2.** On observe le milieu de la $5^{ème}$ frange brillante en un point x situe, à l'abscisse x=2,6mm du milieu de la frange centrale brillante. Calculer la distance a qui sépare les fentes $S_1$ et $S_2$ .

**1.3.** Déterminer la valeur d'interfrange i et préciser la nature des franges dont les milieux sont situés aux points d'abscisses respectives $x_1 = 1,3mm$ et $x_2 = 2,08mm$ .

**2.** La source S émet à présent deux radiations de longueurs d'ondes λ=0,52μm et λ'=0,48μm. A quelle distance de la frange centrale observe-t-on la première coïncidence entre les frangeas brillantes pour λ et λ'.(0,75pt)

**3.** La source S émet maintenant la lumière blanche. Calculer les longueurs d'ondes des radiations éteintes au point P. On donne : $0,4\mu m \le \lambda \le 0,8\mu m$ .(1pt)

""", r"""
**1.1.** On observe sur l'écran un système de franges brillantes et de franges sombres, alternées, parallèles et équidistantes (franges d'interférences).

**1.2.** Les positions des franges brillantes sont données par $x_p = K\dfrac{D\lambda}{a}$ ; pour la 5e frange brillante, K = 5 :
$$a = \frac{KD\lambda}{x_p} = \frac{5 \times 2 \times 0{,}52 \times 10^{-6}}{2{,}6 \times 10^{-3}} = 2 \times 10^{-3}\ \text{m}$$

**1.3.** L'interfrange : $i = \dfrac{D\lambda}{a} = 0{,}52 \times 10^{-3}\ \text{m}$.

Nature des franges :
- $\dfrac{x_1}{i} = \dfrac{1{,}3}{0{,}52} = 2{,}5 = \dfrac{2K + 1}{2}$ avec K = 2 : c'est une frange sombre (la 3e frange sombre) ;
- $\dfrac{x_2}{i} = \dfrac{2{,}08}{0{,}52} = 4$ : c'est la 4e frange brillante.

**2.** Il y a superposition entre franges brillantes lorsque $K\lambda = K'\lambda' \Rightarrow \dfrac{K'}{K} = \dfrac{\lambda}{\lambda'} = \dfrac{0{,}52}{0{,}48} = \dfrac{13}{12}$.

Une première superposition a lieu entre la frange brillante K' = 13 de la radiation λ' et la frange brillante K = 12 de la radiation λ, à la distance :
$$x = \frac{K\lambda D}{a} = \frac{12 \times 0{,}52 \times 10^{-6} \times 2}{2 \times 10^{-3}} = 6{,}24 \times 10^{-3}\ \text{m}$$

**3.** Le point P n'est pas défini dans l'énoncé ; le corrigé le prend au milieu de la 5e frange brillante de la question 1.2, à $x = 2{,}6\ \text{mm}$.

En lumière blanche, une radiation est éteinte en P si P est le milieu d'une frange sombre pour cette radiation : $x = (2K + 1)\dfrac{\lambda D}{2a} \Rightarrow \lambda = \dfrac{2ax}{D(2K + 1)} = \dfrac{5{,}2 \times 10^{-6}}{2K + 1}$ (en m).

$0{,}4 \times 10^{-6} \leq \dfrac{5{,}2 \times 10^{-6}}{2K + 1} \leq 0{,}8 \times 10^{-6} \Rightarrow 2{,}75 \leq K \leq 6$, soit K = 3, 4, 5, 6 :

| K | 3 | 4 | 5 | 6 |
|---|---|---|---|---|
| λ (μm) | 0,74 | 0,58 | 0,47 | 0,40 |
""", OPT, "fichier", note="Le fichier appelle « frange sombre numéro 6 » la frange sombre d'abscisse 1,3 mm ; c'est la 3e frange sombre à partir du centre. L'énoncé ne situe pas le point P ; le corrigé le place à x = 2,6 mm.")

CHECKS = {
    "bac-d-2005-sn-pc-ex1": [
        "abs(N(10**(-Rational(31, 10))) - Rational(794, 100)*10**-4) < 10**-6 and abs(N((Rational(794, 100)*10**-4)**2/(10**-2 - Rational(794, 100)*10**-4)) - Rational(685, 100)*10**-5) < 10**-7",
        "abs(N(Rational(31, 10) - log(Rational(794, 10000)/(1 - Rational(794, 10000)), 10)) - Rational(42, 10)) < 0.05",
        "close(10**-2*10/40, Rational(25, 10)*10**-3) and close(10*10**-3/(40*50*10**-3), 5*10**-3) and close(Rational(25, 10)*10**-3*40/(5*10**-3), 20)",
    ],
    "bac-d-2005-sn-pc-ex2": [
        "close(Rational(36, 10)/18, Rational(2, 10)) and close(Rational(176, 10)/88, Rational(2, 10)) and close(Rational(1056, 100)/88, Rational(12, 100)) and close(Rational(8, 100)/Rational(2, 10), Rational(4, 10))",
    ],
    "bac-d-2005-sn-pc-ex3": [
        "close(3*10**-2/(2*50*10**-3), Rational(3, 10)) and close(9*10**-2/(2*50*10**-3), Rational(9, 10)) and close((Rational(7, 10) - Rational(3, 10))/Rational(1, 10), 4)",
        "close(Rational(5, 10)*(5 - 4), Rational(1, 2)) and close(10/(2*4*Rational(3, 4)), Rational(5, 3))",
        "abs(N(2*cos(pi/6)*Rational(1, 2)) - Rational(87, 100)) < 0.005 and close(5*Rational(1, 4) + 2*Rational(1, 2)*Rational(1, 2), Rational(175, 100)) and abs(N(sqrt(4 + 35)) - Rational(624, 100)) < 0.005",
    ],
    "bac-d-2005-sn-pc-ex4": [
        "close(Rational(15, 10)/1, Rational(15, 10)) and close(Rational(15, 10)*Rational(2, 10), Rational(3, 10)) and close(Rational(3, 10)/Rational(3, 100), 10)",
        "close(Rational(2, 10)*1, Rational(2, 10)) and close(Rational(2, 10)*Rational(2, 10), Rational(4, 100)) and close(Rational(2, 10)*Rational(4, 10), Rational(8, 100))",
    ],
    "bac-d-2005-sc-pc-ex1": [
        "close(Rational(36, 60), Rational(6, 10)) and close(Rational(4, 10)**2/Rational(2, 10)**2, 4) and close((Rational(4, 10) - Rational(13, 100))/60, Rational(45, 10)*10**-3)",
        "close(Rational(56, 100)**2/(4*Rational(4, 100)), Rational(196, 100)) and close(Rational(196, 100) - Rational(4, 100), Rational(192, 100))",
    ],
    "bac-d-2005-sc-pc-ex2": [
        "close(2*10**-1*40/20, 4*10**-1) and close(2*10**-1*20/40, 10**-1) and close(4*10**-1*20/40 - Rational(1, 10), Rational(1, 10))",
        "abs(N(10**(-Rational(105, 10))) - Rational(316, 100)*10**-11) < 10**-13 and close(Rational(42, 14), 3) and close(73 + 14*3, 115)",
    ],
    "bac-d-2005-sc-pc-ex3": [
        "close(300/(3*Rational(1, 100)), 10**4) and abs(N(sqrt(2*Rational(16, 10)*10**-19*300/(Rational(91, 10)*10**-31))) - Rational(103, 100)*10**7) < 10**5",
        "abs(N(Rational(16, 10)*10**-19*10**4/(Rational(91, 10)*10**-31)) - Rational(176, 100)*10**15) < 10**13 and abs(N(sqrt(2*3*Rational(1, 100)*Rational(91, 10)*10**-31/(Rational(16, 10)*10**-19*10**4))) - Rational(58, 10)*10**-9) < 10**-10",
        "abs(N(Rational(50, 1)*Rational(1, 10)/(2*Rational(4, 100)*300)) - Rational(21, 100)) < 0.005 and abs(N(atan(Rational(5, 24))) - Rational(205, 1000)) < 0.001",
        "abs(N(sqrt(2*Rational(91, 10)*10**-31*300/(Rational(16, 10)*10**-19))/(Rational(15, 10)*10**-4)) - Rational(389, 1000)) < 0.001",
        "abs(N(asin(Rational(6, 100)/Rational(389, 1000))*180/pi) - Rational(89, 10)) < 0.05 and abs(N(4/Rational(6, 100)*sqrt(2*Rational(91, 10)*10**-31*300/(Rational(16, 10)*10**-19))) - Rational(389, 100)*10**-3) < 10**-5",
    ],
    "bac-d-2005-sc-pc-ex4": [
        "close(2/Rational(1, 10), 20) and close(Rational(20, 100), Rational(1, 5)) and close(20*Rational(25, 1000), Rational(1, 2))",
        "close(pi*(Rational(2, 10) - Rational(1, 10))/Rational(2, 100), 5*pi) and close(pi*(Rational(3, 10))/Rational(2, 100), 15*pi) and close(8/2, 4)",
    ],
    "bac-c-2005-sn-pc-ex1": [
        "abs(N(10**Rational(-31, 10)) - Rational(794, 100)*10**-4) < 10**-6 and abs(N(10**-2 - 10**Rational(-31, 10)) - Rational(921, 100)*10**-3) < 10**-5 and abs(N((10**Rational(-31, 10))**2/(10**-2 - 10**Rational(-31, 10))) - Rational(685, 100)*10**-5) < 10**-7",
        "abs(N(Rational(31, 10) - log(Rational(794, 10000)/(1 - Rational(794, 10000)), 10)) - Rational(42, 10)) < 0.05 and close(10**-2*10/40, Rational(25, 10)*10**-3) and close(10*10**-3/(40*50*10**-3), 5*10**-3) and close(Rational(25, 10)*10**-3*40/(5*10**-3), 20)",
    ],
    "bac-c-2005-sn-pc-ex2": [
        "close(44*10**-3/(Rational(25, 10)*10**-2*20*10**-3), 88) and close((88 - 46)/14, 3)",
    ],
    "bac-c-2005-sn-pc-ex3": [
        "close((5 - 1)/Rational(5, 10), 8) and close(Rational(2, 10)*(10*Rational(1, 2) - 4), Rational(2, 10)) and close(5/20, Rational(1, 4)) and close(Rational(1, 2)*Rational(1, 2) + Rational(1, 4), Rational(1, 2))",
        "close(Rational(2, 10)/2*8, Rational(8, 10)) and close(Rational(2, 10)*10*Rational(1, 2), 1) and close(sqrt(8*3 + 1), 5) and abs(N(5*sin(pi/3)) - Rational(43, 10)) < 0.05 and abs(N(3*sin(pi/3)) - Rational(26, 10)) < 0.05",
    ],
    "bac-c-2005-sn-pc-ex4": [
        "abs(N(sqrt(4*Rational(16, 10)*10**-19*10**4*Rational(1, 10)/(68*Rational(167, 100)*10**-27))) - Rational(75, 10)*10**4) < 500 and abs(N(asin(Rational(2304, 100)/Rational(266, 10))*180/pi) - 60) < 0.1 and abs(N(68*(27/Rational(266, 10))**2) - 70) < 0.1",
    ],
    "bac-c-2005-sn-pc-ex5": [
        "close(60/Rational(1, 10), 600) and abs(N(60*sqrt(3)/Rational(1, 10)) - 1039) < 0.5 and close(((60*sqrt(3))**2 - 60**2 - 60**2)/(2*60*60), Rational(1, 2)) and abs(N(600*sqrt(3)/2) - Rational(5196, 10)) < 0.05",
        "abs(N(1/(4*pi**2*100**2*5*10**-6)) - Rational(51, 100)) < 0.005 and abs(N(60/(600*sqrt(3)/2)) - Rational(115, 1000)) < 0.0005",
    ],
    "bac-c-2005-sc-pc-ex1": [
        "close(Rational(36, 60), Rational(6, 10)) and close(Rational(4, 10)**2/Rational(2, 10)**2, 4) and close((Rational(37, 100) - Rational(2, 10))/50, Rational(34, 10)*10**-3)",
        "close(Rational(56, 100)**2/(4*Rational(4, 100)) - Rational(4, 100), Rational(192, 100))",
    ],
    "bac-c-2005-sc-pc-ex2": [
        "abs(N(10**Rational(-7, 10)) - Rational(2, 10)) < 0.005 and close(60/Rational(24, 10), 25) and close(60/4, 15)",
    ],
    "bac-c-2005-sc-pc-ex3": [
        "close(2*10**-3/(20*10**-3)**2, 5) and close(2 - Rational(2, 10)*5, 1) and close(sqrt(1 + 4), sqrt(5)) and abs(N(atan(Rational(1, 2))*180/pi) - Rational(266, 10)) < 0.05",
        "close(sqrt(2*Rational(16, 10)*1/Rational(2, 10)), 4) and close(16 - 2*10*Rational(7, 10)*Rational(1, 2), 9) and abs(N(Rational(2, 10)*10*Rational(1, 2) + Rational(2, 10)*9/Rational(7, 10)) - Rational(357, 100)) < 0.005",
        "abs(N(10/(2*9*Rational(1, 4))) - Rational(222, 100)) < 0.005 and abs(N(9*sin(pi/3)*cos(pi/3)/10) - Rational(39, 100)) < 0.005 and abs(N(9*Rational(3, 4)/20) - Rational(34, 100)) < 0.005 and abs(N((sqrt(3) + sqrt(3 + 4*Rational(20, 9)*Rational(35, 100)))/(2*Rational(20, 9))) - Rational(95, 100)) < 0.005",
    ],
    "bac-c-2005-sc-pc-ex4": [
        "abs(N(4*10*10**-7*1000**2*Rational(4, 100)/2) - Rational(8, 100)) < 0.001 and close(Rational(8, 100)*3, Rational(24, 100)) and abs(N(Rational(8, 100)*5*sqrt(2)*200*pi) - 355) < 1",
        "close(12/Rational(3, 10), 40) and close(Rational(8, 100)*40, Rational(32, 10)) and close(12/Rational(2, 10), 60) and close(Rational(8, 100)*60, Rational(48, 10))",
    ],
    "bac-c-2005-sc-pc-ex5": [
        "close(5*2*Rational(52, 100)*10**-6/(Rational(26, 10)*10**-3), 2*10**-3) and close(2*Rational(52, 100)*10**-6/(2*10**-3), Rational(52, 100)*10**-3) and close(Rational(13, 10)/Rational(52, 100), Rational(5, 2)) and close(Rational(208, 100)/Rational(52, 100), 4)",
        "close(Rational(52, 100)/Rational(48, 100), Rational(13, 12)) and close(12*Rational(52, 100)*10**-6*2/(2*10**-3), Rational(624, 100)*10**-3) and abs(N(Rational(52, 10)/7) - Rational(74, 100)) < 0.005 and abs(N(Rational(52, 10)/9) - Rational(58, 100)) < 0.005 and abs(N(Rational(52, 10)/11) - Rational(47, 100)) < 0.005 and close(Rational(52, 10)/13, Rational(4, 10))",
    ],
}
