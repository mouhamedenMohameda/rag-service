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

from pc_chapitres import AB, CH, CIN, IND, LAP, MCU, OND, ORG  # noqa: E402,F401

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
}
