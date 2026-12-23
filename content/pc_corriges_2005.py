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

from pc_chapitres import AB, CH, IND, LAP, MCU, ORG  # noqa: E402,F401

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
}
