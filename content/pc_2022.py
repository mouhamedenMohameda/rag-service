"""Physique-chimie — sujets du Bac 2022 (séries C et D), exercice par exercice.

Sources : sujets et corrigés officiels servis par le site (PC_C_2022_*,
PC_D_2022_*).

Méthode (la même pour chaque sujet) :
- énoncé retranscrit depuis le PDF du sujet ; toute donnée lisible seulement sur
  une figure est écrite dans l'énoncé (« D'après la figure : … ») ;
- correction rédigée puis comparée, question par question, au corrigé officiel ;
- chaque application numérique refaite dans CHECKS (fin de fichier) ;
- tout écart avec le corrigé officiel, toute coquille ou hypothèse implicite du
  sujet est écrit dans ``note``, jamais corrigé en silence.

Numérotation : celle des cases de la base, vérifiée sujet par sujet sur le thème
de chaque case (les sujets C 2022 n'ont pas de QCM).

Chargement (après simulation) :
    python scripts/load_enonces.py pc_2022 --apply
    python scripts/load_corrections.py pc_2022 --apply
"""

from pc_chapitres import AB, CH, CIN, GRAV, IND, LAP, MCU, NUC, OND, OPT, ORG, OSC, PHOTO, RLC  # noqa: E402,F401

ENONCES: dict[str, dict] = {}
CORRECTIONS: dict[str, dict] = {}


def _add(eid: str, enonce: str, correction: str, chapitres=None, note: str = "", chapitre: str = CH) -> None:
    note = ("Comparé au corrigé officiel, calculs vérifiés. " + note).strip()
    ENONCES[eid] = {"chapitre": chapitre, "chapitres": list(chapitres or []), "enonce": enonce.strip() + "\n",
                    "note": note, "replace_ocr": True}
    CORRECTIONS[eid] = {"enonce": enonce.strip() + "\n", "correction": correction.strip() + "\n", "note": note}




# ═══════════════════════════ C 2022 — session complémentaire ══════════════════
# Le 3ᵉ exercice (solide sur un plan incliné) est déjà rédigé dans pc_cinematique
# (bac-c-2022-sc-pc-ex3).

_add("bac-c-2022-sc-pc-ex1", r"""
**Exercice 1 (3,75 points)**

À un instant $t = 0$, on réalise, dans un bécher, un mélange réactionnel $(S)$ constitué d'un volume $V_1 = 10\ \text{mL}$ d'une solution aqueuse d'iodure de potassium $KI$ de concentration molaire $C_1 = 5 \times 10^{-1}\ \text{mol/L}$ et d'un volume $V_2 = 10\ \text{mL}$ d'une solution aqueuse de peroxodisulfate de potassium $K_2S_2O_8$ de concentration molaire $C_2 = 5 \times 10^{-3}\ \text{mol/L}$. Les ions iodure $I^-$ réagissent avec les ions peroxodisulfate $S_2O_8^{2-}$ selon l'équation :
$$2I^- + S_2O_8^{2-} \rightarrow I_2 + 2SO_4^{2-}$$
Au cours de l'expérience, la température du mélange reste constante.

**1.** On note $x$ l'avancement de la réaction à l'instant $t$.

**1.1.** Dresser le tableau d'avancement du système. (0,5 pt)

**1.2.** Déterminer le réactif limitant. En déduire l'avancement maximal $x_{max}$ de la réaction et la quantité de matière maximale du diiode formé. (0,75 pt)

**2.** À partir des résultats des mesures de l'avancement en fonction du temps, on obtient la courbe traduisant l'évolution de $x$ en fonction du temps.
*D'après la figure :* $x$ en $10^{-6}\ \text{mol}$, $t$ en $\text{min}$ ; la courbe croît puis atteint un palier vers $t = 50\ \text{min}$ ; la tangente à la courbe à $t = 10\ \text{min}$ passe par les points $(0\ ;\ 15 \times 10^{-6}\ \text{mol})$ et $(33\ \text{min}\ ;\ 60 \times 10^{-6}\ \text{mol})$.

**2.1.** Déterminer graphiquement l'avancement final $x_f$. (0,5 pt)

**2.2.** Comparer les valeurs de l'avancement maximal $x_{max}$ et de l'avancement final $x_f$ de la réaction. La réaction est-elle limitée ? (0,5 pt)

**3.1.** Définir la vitesse de la réaction. Déterminer sa valeur à l'instant $t = 10\ \text{min}$. (0,5 pt)

**3.2.** Déduire la vitesse de disparition de $I^-$ à cet instant. (0,5 pt)

**3.3.** Décrire l'évolution de la vitesse de la réaction au cours du temps. (0,5 pt)
""", r"""
**1.1.** Quantités initiales : $n_0(I^-) = C_1V_1 = 0{,}5 \times 0{,}010 = 5 \times 10^{-3}\ \text{mol}$ ; $n_0(S_2O_8^{2-}) = C_2V_2 = 5 \times 10^{-3} \times 0{,}010 = 5 \times 10^{-5}\ \text{mol}$.

| État | Avancement | $2I^-$ | $S_2O_8^{2-}$ | $I_2$ | $2SO_4^{2-}$ |
|---|---|---|---|---|---|
| Initial | $0$ | $5 \times 10^{-3}$ | $5 \times 10^{-5}$ | $0$ | $0$ |
| En cours | $x$ | $5 \times 10^{-3} - 2x$ | $5 \times 10^{-5} - x$ | $x$ | $2x$ |
| Final | $x_f$ | $5 \times 10^{-3} - 2x_f$ | $5 \times 10^{-5} - x_f$ | $x_f$ | $2x_f$ |

**1.2.** $\dfrac{n_0(I^-)}{2} = 2{,}5 \times 10^{-3}\ \text{mol} > \dfrac{n_0(S_2O_8^{2-})}{1} = 5 \times 10^{-5}\ \text{mol}$ : le réactif limitant est $S_2O_8^{2-}$.
$5 \times 10^{-5} - x_{max} = 0 \Rightarrow x_{max} = 5 \times 10^{-5}\ \text{mol}$, et la quantité maximale de diiode formé est $n_{max}(I_2) = x_{max} = 5 \times 10^{-5}\ \text{mol}$.

**2.1.** Le palier de la courbe donne $x_f = 50 \times 10^{-6} = 5 \times 10^{-5}\ \text{mol}$.

**2.2.** $x_f = x_{max}$ : la réaction n'est pas limitée, elle est totale.

**3.1.** La vitesse de la réaction est la dérivée de l'avancement par rapport au temps : $v = \dfrac{dx}{dt}$. C'est le coefficient directeur de la tangente à la courbe à la date considérée.
À $t = 10\ \text{min}$ : $v = \dfrac{(60 - 15) \times 10^{-6}}{33 - 0} \approx 1{,}36 \times 10^{-6}\ \text{mol/min}$.

**3.2.** $n(I^-) = n_0(I^-) - 2x$, donc $v_{I^-} = -\dfrac{dn(I^-)}{dt} = 2v \approx 2{,}73 \times 10^{-6}\ \text{mol/min}$.

**3.3.** La pente de la tangente diminue au cours du temps (la courbe s'incurve jusqu'au palier) : la vitesse de la réaction diminue et devient nulle en fin de réaction, car la concentration du réactif limitant diminue.
""", [], chapitre=CIN,
     note="Le palier et les deux points de la tangente sont ceux du corrigé officiel ; sur le scan, le palier paraît un peu au-dessus de 50.10^-6 mol, ce qui dépasserait x_max : on retient 50.10^-6 mol.")

_add("bac-c-2022-sc-pc-ex2", r"""
**Exercice 2 (3,25 points)**

L'hydratation d'un alcène $A$ dont la molécule contient 4 atomes de carbone donne deux alcools $B$ et $B'$. L'oxydation ménagée de $B$ donne un produit $C$ qui précipite avec la 2,4-DNPH et réagit avec le réactif de Schiff. L'oxydation ménagée de $B'$ par le dichromate de potassium en milieu acide n'est pas possible.

**1.** Préciser la fonction du composé $C$ et les classes des alcools $B$ et $B'$. (0,75 pt)

**2.** En déduire les formules semi-développées des composés $B'$, $A$, $B$ et $C$. (1 pt)

**3.** Établir l'équation-bilan de la réaction qui transforme l'alcool $B$ en $C$. (0,5 pt)

**4.1.** Si on poursuit l'oxydation ménagée de $B$ par un excès de dichromate de potassium $(2K^+ + Cr_2O_7^{2-})$ en milieu acide, on obtient un composé $D$ dont on donnera la formule et le nom. (0,5 pt)

**4.2.** Le produit $D$ obtenu, isolé, est dissous dans l'eau et donne $0{,}5\ \text{L}$ d'une solution $S$. Il faut un volume $V_B = 8\ \text{cm}^3$ d'une solution de soude de concentration molaire $C_B = 10^{-2}\ \text{mol/L}$ pour doser $20\ \text{cm}^3$ de la solution $S$. Calculer le nombre de moles de $D$ contenu dans $0{,}5\ \text{L}$ de la solution $S$. (0,5 pt)
""", r"""
**1.** $C$ précipite avec la 2,4-DNPH (composé carbonylé) et réagit avec le réactif de Schiff : $C$ est un **aldéhyde**.
L'oxydation ménagée de $B$ donne un aldéhyde : $B$ est un **alcool primaire**. $B'$ ne s'oxyde pas : c'est un **alcool tertiaire**.

**2.** Le seul alcool tertiaire à 4 atomes de carbone est le 2-méthylpropan-2-ol, $B'$ : $(CH_3)_3C-OH$.
L'alcène $A$ qui le donne par hydratation est le 2-méthylpropène, $A$ : $CH_2=C(CH_3)-CH_3$.
L'autre alcool obtenu est le 2-méthylpropan-1-ol, $B$ : $CH_3-CH(CH_3)-CH_2OH$.
Son oxydation ménagée donne le 2-méthylpropanal, $C$ : $CH_3-CH(CH_3)-CHO$.

**3.** Demi-équations : $C_4H_{10}O \rightarrow C_4H_8O + 2H^+ + 2e^-$ (×3) et $Cr_2O_7^{2-} + 14H^+ + 6e^- \rightarrow 2Cr^{3+} + 7H_2O$.
$$3\,CH_3-CH(CH_3)-CH_2OH + Cr_2O_7^{2-} + 8H^+ \rightarrow 3\,CH_3-CH(CH_3)-CHO + 2Cr^{3+} + 7H_2O$$

**4.1.** En excès d'oxydant, l'aldéhyde est oxydé en acide carboxylique. $D$ : $CH_3-CH(CH_3)-COOH$, l'acide 2-méthylpropanoïque.

**4.2.** Dosage : $D + OH^- \rightarrow D^- + H_2O$. À l'équivalence, la quantité de $D$ dans $20\ \text{cm}^3$ vaut $n = C_BV_B = 10^{-2} \times 8 \times 10^{-3} = 8 \times 10^{-5}\ \text{mol}$.
Dans $0{,}5\ \text{L} = 500\ \text{cm}^3$ : $n(D) = 8 \times 10^{-5} \times \dfrac{500}{20} = 2 \times 10^{-3}\ \text{mol}$.
""", [AB], chapitre=ORG,
     note="3 : le corrigé officiel écrit l'oxydation simplifiée B + 1/2 O2 → C + H2O ; on donne l'équation avec le dichromate, oxydant de l'énoncé.")

_add("bac-c-2022-sc-pc-ex4", r"""
**Exercice 4 (4 points)**

L'exercice vise à étudier le régime transitoire qui domine le circuit entre l'instant de fermeture de l'interrupteur et l'instant où débute la stabilisation du régime permanent, soit pour une bobine, soit pour un condensateur.

**1.** On réalise le dispositif expérimental représenté par la figure 1 pour suivre l'établissement du courant électrique dans un dipôle $AB$ constitué d'un conducteur ohmique de résistance $R$ et d'une bobine de résistance interne $r$ et d'inductance $L$.
*D'après la figure 1 :* le générateur $E$, l'interrupteur $K$, le conducteur ohmique $R$ et la bobine $(L, r)$ sont en série ; $u$ est la tension aux bornes du dipôle $AB$ (conducteur ohmique et bobine).
Le générateur idéal applique une tension constante $E = 6\ \text{V}$ aux bornes du dipôle $AB$. On donne à la résistance la valeur $R = 50\ \Omega$ et on ferme l'interrupteur $K$ à l'instant $t = 0$. Avec un appareil convenable, on enregistre l'évolution de l'intensité $i$ du courant qui circule dans le circuit en fonction du temps et on obtient la courbe $i = f(t)$.
*D'après la figure 2 :* $i$ (en mA) croît depuis $0$ et se stabilise à $100\ \text{mA}$ à partir de $t \approx 5\ \text{ms}$ ; la tangente $(T)$ à l'origine est tracée.
Le coefficient directeur de la tangente $T$ à la courbe $i = f(t)$ à l'instant $t = 0$ est $a = 100\ \text{A/s}$.
L'expression de la tension $u$ aux bornes du dipôle $AB$ est : $u = (R + r)i + L\dfrac{di}{dt}$.

**1.1.** La valeur de $L\dfrac{di}{dt}$ croît-elle ou décroît-elle durant le régime transitoire ? Justifier. (0,5 pt)

**1.2.** Donner l'expression de $\dfrac{di}{dt}$ en fonction de $E$ et $L$ à $t = 0$. Trouver la valeur de $L$. (0,75 pt)

**1.3.** Préciser la valeur de $\dfrac{di}{dt}$ pour $t > 5\ \text{ms}$ et en déduire la valeur de $r$. (0,5 pt)

**2.** On remplace dans la figure 1 la bobine par un condensateur de capacité $C$ initialement non chargé et on fixe la résistance à la valeur $R = 50\ \Omega$. On ferme l'interrupteur à $t = 0$ et on suit, avec un appareil convenable, l'évolution de la tension $u_C$ aux bornes du condensateur en fonction du temps.

**2.1.** Dessiner le dispositif expérimental de la figure 1 après avoir remplacé la bobine par le condensateur, en faisant apparaître les positions de la masse et de l'entrée de l'appareil qui visualise la tension $u_C$. (0,25 pt)

**2.2.** Établir l'équation différentielle que vérifie la tension $u_C$. (0,5 pt)

**2.3.** La solution de l'équation est de la forme $u_C = Ae^{-t/\tau} + B$, avec $A$ et $B$ des constantes et $\tau$ la constante de temps. Trouver, en fonction des paramètres du circuit, les expressions de $A$, $B$ et $\tau$. (1 pt)

**2.4.** En déduire, en fonction du temps, l'expression littérale de l'intensité $i$ du courant qui traverse le circuit pendant le régime transitoire. (0,5 pt)
""", r"""
**1.1.** $u = E$ est constante : $L\dfrac{di}{dt} = E - (R + r)i$. Pendant le régime transitoire, $i$ croît (figure 2), donc $L\dfrac{di}{dt}$ **décroît** (de $E$ jusqu'à $0$).

**1.2.** À $t = 0$, $i = 0$, donc $E = L\left(\dfrac{di}{dt}\right)_0$, soit $\left(\dfrac{di}{dt}\right)_0 = \dfrac{E}{L}$.
Cette valeur est le coefficient directeur $a$ de la tangente à l'origine : $L = \dfrac{E}{a} = \dfrac{6}{100} = 6 \times 10^{-2}\ \text{H}$.

**1.3.** Pour $t > 5\ \text{ms}$, le régime permanent est atteint : $i = I = 100\ \text{mA}$ constante, donc $\dfrac{di}{dt} = 0$.
Alors $E = (R + r)I$, d'où $r = \dfrac{E}{I} - R = \dfrac{6}{0{,}1} - 50 = 10\ \Omega$.

**2.1.** Le générateur, l'interrupteur $K$, le conducteur ohmique $R$ et le condensateur $C$ sont en série. La masse de l'appareil est reliée à la borne du condensateur reliée au pôle $-$ du générateur, et son entrée à l'autre borne du condensateur : l'appareil visualise $u_C$.

**2.2.** Loi d'additivité des tensions : $E = Ri + u_C$ avec $i = \dfrac{dq}{dt} = C\dfrac{du_C}{dt}$. D'où
$$RC\frac{du_C}{dt} + u_C = E \quad\text{soit}\quad \frac{du_C}{dt} + \frac{1}{RC}u_C = \frac{E}{RC}$$

**2.3.** Avec $u_C = Ae^{-t/\tau} + B$ : $\dfrac{du_C}{dt} = -\dfrac{A}{\tau}e^{-t/\tau}$. En remplaçant :
$Ae^{-t/\tau}\left(\dfrac{1}{RC} - \dfrac{1}{\tau}\right) + \dfrac{B}{RC} = \dfrac{E}{RC}$ pour tout $t$, donc $\tau = RC$ et $B = E$.
Le condensateur est initialement déchargé : $u_C(0) = A + B = 0$, donc $A = -E$.
$$u_C(t) = E\left(1 - e^{-t/RC}\right)$$

**2.4.** $i = C\dfrac{du_C}{dt} = C \times \dfrac{E}{RC}e^{-t/RC}$, soit
$$i(t) = \frac{E}{R}e^{-t/RC}$$
""", [IND], chapitre=RLC)

_add("bac-c-2022-sc-pc-ex5", r"""
**Exercice 5 (5 points)**

*Les deux questions de l'exercice sont indépendantes.*

**1.** Une cellule photoélectrique au césium est éclairée par un rayonnement monochromatique de longueur d'onde $\lambda = 410 \times 10^{-9}\ \text{m}$. On établit entre son anode $A$ et sa cathode $C$ une tension $U_{AC}$ et on mesure l'intensité $I$ du courant pour chaque valeur de $U_{AC}$. La courbe reproduit la caractéristique $I = f(U_{AC})$ de la cellule.
*D'après la figure :* l'intensité s'annule pour $U_{AC} = -1{,}15\ \text{V}$ et vaut $1{,}2\ \mu\text{A}$ au palier de saturation.
Déduire :

**1.1.** la valeur du potentiel d'arrêt $U_0$, après avoir donné sa définition ; (0,75 pt)

**1.2.** la vitesse d'émission des électrons par la cathode ; (0,5 pt)

**1.3.** l'énergie d'extraction $W_0$ d'un électron de l'atome de césium, puis la valeur de la fréquence $\nu_0$ seuil photoélectrique du césium ; (1 pt)

**1.4.** On applique entre la cathode et l'anode une tension $U_{AC} = 10\ \text{V}$ ; calculer la vitesse $V_A$ avec laquelle les électrons arrivent sur l'anode. (0,5 pt)

**2.** Les niveaux d'énergie $E_n$ de l'atome d'hydrogène sont donnés par l'expression $E_n = -\dfrac{13{,}6}{n^2}\ \text{(eV)}$, où $n$ est un entier naturel non nul. La figure 2 représente le diagramme d'énergie de l'atome d'hydrogène.
*D'après la figure 2 :* le niveau $n = 1$ (état fondamental) est à $-13{,}6\ \text{eV}$, le niveau $n \to \infty$ (état ionisé) à $0$ ; les niveaux $n = 2$, $n = 3$ et $n = 4$ (états excités) sont tracés sans leur valeur.

**2.1.** Recopier sur votre copie le diagramme de la figure 2 et le compléter. (1,25 pt)

**2.2.1.** Calculer, en eV, l'énergie d'un photon capable de provoquer la transition de l'atome d'hydrogène du niveau $n = 1$ au niveau $n = 3$. (0,5 pt)

**2.2.2.** Déduire la valeur de la longueur d'onde $\lambda$ de la radiation correspondante. (0,5 pt)

*On donne : $h = 6{,}62 \times 10^{-34}\ \text{J}\cdot\text{s}$ ; $c = 3 \times 10^{8}\ \text{m/s}$ ; $1\ \text{eV} = 1{,}6 \times 10^{-19}\ \text{J}$ ; $m_e = 9{,}1 \times 10^{-31}\ \text{kg}$.*
""", r"""
**1.1.** Le potentiel d'arrêt $U_0$ est la valeur (négative) de la tension $U_{AC}$ pour laquelle l'intensité s'annule : même les électrons émis avec la plus grande vitesse n'atteignent plus l'anode.
Sur la courbe : $U_0 = -1{,}15\ \text{V}$.

**1.2.** Théorème de l'énergie cinétique pour l'électron de $C$ à $A$, avec une vitesse nulle en $A$ : $0 - \dfrac{1}{2}m_eV_C^2 = (-e)\,U_{CA} = eU_0$, d'où
$V_C = \sqrt{\dfrac{-2eU_0}{m_e}} = \sqrt{\dfrac{2 \times 1{,}6 \times 10^{-19} \times 1{,}15}{9{,}1 \times 10^{-31}}} \approx 6{,}4 \times 10^{5}\ \text{m/s}$.

**1.3.** Relation d'Einstein : $\dfrac{hc}{\lambda} = W_0 + \dfrac{1}{2}m_eV_C^2 = W_0 + e|U_0|$, d'où
$W_0 = \dfrac{hc}{\lambda} - e|U_0| = \dfrac{6{,}62 \times 10^{-34} \times 3 \times 10^{8}}{410 \times 10^{-9}} - 1{,}6 \times 10^{-19} \times 1{,}15 \approx 4{,}84 \times 10^{-19} - 1{,}84 \times 10^{-19} = 3{,}0 \times 10^{-19}\ \text{J}$ (environ $1{,}88\ \text{eV}$).
Fréquence seuil : $\nu_0 = \dfrac{W_0}{h} = \dfrac{3{,}0 \times 10^{-19}}{6{,}62 \times 10^{-34}} \approx 4{,}5 \times 10^{14}\ \text{Hz}$.

**1.4.** Théorème de l'énergie cinétique de $C$ à $A$ : $\dfrac{1}{2}m_eV_A^2 - \dfrac{1}{2}m_eV_C^2 = eU_{AC}$, d'où
$V_A = \sqrt{\dfrac{2eU_{AC}}{m_e} + V_C^2} = \sqrt{\dfrac{2 \times 1{,}6 \times 10^{-19} \times 10}{9{,}1 \times 10^{-31}} + (6{,}36 \times 10^{5})^2} \approx 2{,}0 \times 10^{6}\ \text{m/s}$.

**2.1.** $E_1 = -13{,}6\ \text{eV}$ (état fondamental) ; $E_2 = -\dfrac{13{,}6}{4} = -3{,}4\ \text{eV}$ ; $E_3 = -\dfrac{13{,}6}{9} \approx -1{,}51\ \text{eV}$ ; $E_4 = -\dfrac{13{,}6}{16} = -0{,}85\ \text{eV}$ (états excités) ; $E_\infty = 0$ (état ionisé).

**2.2.1.** $E = E_3 - E_1 = -1{,}51 + 13{,}6 \approx 12{,}09\ \text{eV}$.

**2.2.2.** $E = \dfrac{hc}{\lambda} \Rightarrow \lambda = \dfrac{hc}{E} = \dfrac{6{,}62 \times 10^{-34} \times 3 \times 10^{8}}{12{,}09 \times 1{,}6 \times 10^{-19}} \approx 1{,}03 \times 10^{-7}\ \text{m}$, soit environ $103\ \text{nm}$ (ultraviolet).
""", [OPT], chapitre=PHOTO)


CHECKS: dict[str, list[str]] = {
    "bac-c-2022-sc-pc-ex1": [
        "close(Rational(5, 10)*Rational(10, 1000), Rational(5, 1000))",
        "close(5*Rational(1, 1000)*Rational(10, 1000), Rational(5, 100000))",
        # vitesses en 10^-6 mol/min
        "abs(N((60 - 15)/Rational(33)) - 1.36) < 0.005",
        "abs(N(2*(60 - 15)/Rational(33)) - 2.73) < 0.005",
    ],
    "bac-c-2022-sc-pc-ex2": [
        "close(Rational(1, 100)*Rational(8, 1000), Rational(8, 100000))",
        "close(Rational(8, 100000)*500/20, Rational(2, 1000))",
    ],
    "bac-c-2022-sc-pc-ex4": [
        "close(Rational(6, 100), Rational(6, 100))",
        "close(6/Rational(1, 10) - 50, 10)",
    ],
    "bac-c-2022-sc-pc-ex5": [
        # vitesse en 10^5 m/s
        "abs(N(sqrt(2*Rational(16, 10)*10**-19*Rational(115, 100)/(Rational(91, 10)*10**-31))/10**5) - 6.36) < 0.02",
        # énergies en 10^-19 J
        "abs(N(Rational(662, 100)*3/410*10**3/10) - 4.84) < 0.01",
        "abs(N(Rational(662, 100)*3/410*10**3/10 - Rational(16, 10)*Rational(115, 100)) - 3.0) < 0.01",
        "abs(N((Rational(662, 100)*3/410*10**3/10 - Rational(16, 10)*Rational(115, 100))/Rational(662, 100)*10**15/10**14) - 4.5) < 0.05",
        # vitesse en 10^6 m/s
        "abs(N(sqrt(2*Rational(16, 10)*10**-19*10/(Rational(91, 10)*10**-31) + 2*Rational(16, 10)*10**-19*Rational(115, 100)/(Rational(91, 10)*10**-31))/10**6) - 1.98) < 0.01",
        "close(-Rational(136, 10)/4, -Rational(34, 10))",
        "abs(N(-Rational(136, 10)/9) + 1.51) < 0.005",
        "close(-Rational(136, 10)/16, -Rational(85, 100))",
        "abs(N(Rational(136, 10) - Rational(136, 90)) - 12.09) < 0.005",
        # longueur d'onde en nm
        "abs(N(Rational(662, 100)*10**-34*3*10**8/(Rational(1209, 100)*Rational(16, 10)*10**-19)*10**9) - 102.7) < 0.1",
    ],
}
