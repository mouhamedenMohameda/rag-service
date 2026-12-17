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

**1.2.** À $t = 0$, l'intensité du courant est nulle, donc $E = L\left(\dfrac{di}{dt}\right)_0$, soit $\left(\dfrac{di}{dt}\right)_0 = \dfrac{E}{L}$.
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



# ═══════════════════════════ C 2022 — session normale ══════════════════════════
# Le corrigé officiel est une « proposition » : plusieurs questions n'y sont pas
# traitées (voir les notes) ; ces réponses-là sont rédigées et vérifiées ici.

_add("bac-c-2022-sn-pc-ex1", r"""
**Exercice 1 (4 points)**

En présence d'ions $H_3O^+$, on mélange dans un ballon la quantité $n_0 = 0{,}5\ \text{mol}$ d'acide propanoïque $CH_3-CH_2-COOH$ avec la même quantité $n_0 = 0{,}5\ \text{mol}$ de propan-2-ol $CH_3-CH(OH)-CH_3$, puis on chauffe le mélange réactionnel pendant une certaine durée.

**1.** Quel est le nom de la réaction qui se produit entre l'acide propanoïque et le propan-2-ol ? Citer deux caractéristiques de cette réaction. (0,75 pt)

**2.** Écrire, à l'aide des formules semi-développées, l'équation-bilan de la réaction et donner le nom du produit organique $E$ obtenu. (1 pt)

**3.** La figure donne la représentation graphique de la quantité $n_E$ d'ester formé en fonction du temps.
*D'après la figure :* $n_E$ en mol, $t$ en h ; la courbe part de l'origine et atteint un palier à $n_E = 0{,}30\ \text{mol}$ ; la tangente à la courbe à $t = 3{,}5\ \text{h}$ passe par les points $(0\ ;\ 0{,}175\ \text{mol})$ et $(6{,}5\ \text{h}\ ;\ 0{,}35\ \text{mol})$.

**3.1.** Indiquer la composition du mélange réactionnel à l'état d'équilibre et calculer la constante d'équilibre $K$. (1,25 pt)

**3.2.** Calculer la vitesse de la réaction à l'instant $t = 3{,}5\ \text{h}$. (0,5 pt)

**3.3.** Quel est le rôle des ions $H_3O^+$ ? Quel nom donne-t-on aux composés qui jouent le même rôle ? (0,5 pt)
""", r"""
**1.** La réaction entre un acide carboxylique et un alcool est une **estérification**. Elle est **lente**, **limitée** (elle conduit à un équilibre) et **athermique**.

**2.**
$$CH_3-CH_2-COOH + CH_3-CH(OH)-CH_3 \rightleftharpoons CH_3-CH_2-COO-CH(CH_3)-CH_3 + H_2O$$
$E$ est le propanoate de 1-méthyléthyle (propanoate d'isopropyle).

**3.1.** Au palier, $n_E = x_{eq} = 0{,}30\ \text{mol}$. Composition à l'équilibre :
$n(E) = n(H_2O) = 0{,}30\ \text{mol}$ ; $n(\text{acide}) = n(\text{alcool}) = 0{,}5 - 0{,}30 = 0{,}20\ \text{mol}$.
$$K = \frac{n(E)\,n(H_2O)}{n(\text{acide})\,n(\text{alcool})} = \frac{0{,}30^2}{0{,}20^2} = 2{,}25$$
(Le rendement est de 60 %, valeur habituelle pour un alcool secondaire.)

**3.2.** La vitesse de formation de l'ester est le coefficient directeur de la tangente à $t = 3{,}5\ \text{h}$ :
$v(E) = \dfrac{0{,}35 - 0{,}175}{6{,}5 - 0} \approx 2{,}7 \times 10^{-2}\ \text{mol/h}$.
Le coefficient stœchiométrique de l'ester vaut 1, donc la vitesse de la réaction est $v = v(E) \approx 2{,}7 \times 10^{-2}\ \text{mol/h}$.

**3.3.** Les ions $H_3O^+$ accélèrent la réaction sans modifier l'état d'équilibre et sans être consommés : ils jouent le rôle de **catalyseur**. Les composés qui jouent ce rôle sont appelés des catalyseurs.
""", [CIN], chapitre=ORG,
     note="3.1 : le corrigé officiel ne traite pas cette question ; le palier lu sur la figure vaut 0,30 mol (cohérent avec la tangente du corrigé). "
          "3.2 : le corrigé officiel écrit 2,8.10^-2 mol/h, mais 0,175/6,5 ≈ 2,7.10^-2 mol/h.")

_add("bac-c-2022-sn-pc-ex2", r"""
**Exercice 2 (3 points)**

On prépare une solution aqueuse $S_A$ d'un acide carboxylique $RCOOH$ en dissolvant une masse $m = 450\ \text{mg}$ de cet acide dans un volume d'eau $V_e = 500\ \text{mL}$. La dissolution de cette masse ne modifie pas le volume.
On prélève un volume $V_A = 10\ \text{mL}$ de cette solution $S_A$ qu'on dose à l'aide d'une solution basique $S_B$ d'hydroxyde de sodium $(Na^+ + OH^-)$ de concentration molaire $C_B = 10^{-2}\ \text{mol/L}$. On obtient l'équivalence acido-basique si on ajoute un volume $V_B = 15\ \text{mL}$ de la solution $S_B$.
*On donne : $C$ : 12 g/mol ; $H$ : 1 g/mol ; $O$ : 16 g/mol.*

**1.** Détermination de la formule de l'acide carboxylique.

**1.1.** Écrire l'équation de la réaction du dosage. (0,5 pt)

**1.2.** Calculer la concentration molaire $C_A$ de l'acide et déterminer sa formule brute. (0,75 pt)

**2.** Détermination de la valeur du $pK_a$ du couple $RCOOH/RCOO^-$.
On prélève un volume $V$ de la solution $S_A$, on mesure son pH et on trouve $pH = 3{,}3$.

**2.1.** En utilisant le tableau d'avancement du système, exprimer l'avancement $x_f$ de la réaction de l'acide avec l'eau en fonction de $V$ et du pH, puis trouver l'expression : $\dfrac{[RCOOH]}{[RCOO^-]} = C_A \cdot 10^{pH} - 1$. (0,5 pt)

**2.2.** Déduire la valeur du $pK_a$ du couple $RCOOH/RCOO^-$. (0,5 pt)

**2.3.** On prépare $84\ \text{mL}$ d'une solution dont le $pH = pK_a$, en mélangeant un volume $V_A$ de la solution $S_A$ et un volume $V_B$ de la solution basique $S_B$.

**2.3.1.** Quel nom donne-t-on à ce mélange ? (0,25 pt)

**2.3.2.** Calculer $V_A$ et $V_B$. (0,5 pt)
""", r"""
**1.1.** $RCOOH + OH^- \rightarrow RCOO^- + H_2O$

**1.2.** À l'équivalence : $C_AV_A = C_BV_B \Rightarrow C_A = \dfrac{C_BV_B}{V_A} = \dfrac{10^{-2} \times 15}{10} = 1{,}5 \times 10^{-2}\ \text{mol/L}$.
Masse molaire : $C_A = \dfrac{m}{M\,V_e} \Rightarrow M = \dfrac{m}{C_AV_e} = \dfrac{0{,}450}{1{,}5 \times 10^{-2} \times 0{,}5} = 60\ \text{g/mol}$.
Pour un acide $C_nH_{2n+1}COOH$ (formule brute $C_{n+1}H_{2n+2}O_2$) : $M = 14n + 46 = 60 \Rightarrow n = 1$.
L'acide est l'acide éthanoïque $CH_3-COOH$, de formule brute $C_2H_4O_2$.

**2.1.** Tableau d'avancement (quantités de matière) :

| État | Avancement | $RCOOH$ | $H_2O$ | $RCOO^-$ | $H_3O^+$ |
|---|---|---|---|---|---|
| Initial | $0$ | $C_AV$ | excès | $0$ | $0$ |
| Final | $x_f$ | $C_AV - x_f$ | excès | $x_f$ | $x_f$ |

$x_f = n(H_3O^+) = [H_3O^+]\,V = 10^{-pH}\,V$ (on néglige l'autoprotolyse de l'eau).
Alors $[RCOO^-] = \dfrac{x_f}{V} = 10^{-pH}$ et $[RCOOH] = \dfrac{C_AV - x_f}{V} = C_A - 10^{-pH}$, d'où
$$\frac{[RCOOH]}{[RCOO^-]} = \frac{C_A - 10^{-pH}}{10^{-pH}} = C_A \cdot 10^{pH} - 1$$

**2.2.** $K_a = \dfrac{[RCOO^-][H_3O^+]}{[RCOOH]}$, donc $pK_a = pH + \log\dfrac{[RCOOH]}{[RCOO^-]} = pH + \log\left(C_A \cdot 10^{pH} - 1\right)$.
$C_A \cdot 10^{pH} - 1 = 1{,}5 \times 10^{-2} \times 10^{3{,}3} - 1 \approx 28{,}9$, d'où $pK_a = 3{,}3 + \log 28{,}9 \approx 4{,}76$.

**2.3.1.** Une solution de $pH = pK_a$ est une **solution tampon** : son pH varie peu par ajout modéré d'acide, de base ou par dilution.

**2.3.2.** $pH = pK_a$ lorsque $[RCOOH] = [RCOO^-]$, c'est-à-dire quand la base ajoutée a transformé la moitié de l'acide : $C_BV_B = \dfrac{C_AV_A}{2}$, soit $V_B = \dfrac{1{,}5 \times 10^{-2}}{2 \times 10^{-2}}V_A = 0{,}75\,V_A$.
Avec $V_A + V_B = 84\ \text{mL}$ : $1{,}75\,V_A = 84 \Rightarrow V_A = 48\ \text{mL}$ et $V_B = 36\ \text{mL}$.
""", [], chapitre=AB,
     note="2.3 : le corrigé officiel ne traite pas cette question.")

_add("bac-c-2022-sn-pc-ex3", r"""
**Exercice 3 (4,25 points)**

On dispose d'un ressort à spires non jointives, de masse négligeable et de raideur $K$. À l'une des extrémités du ressort, on accroche un solide $S$ cylindrique creux de masse $m$ et on fixe l'autre extrémité. L'ensemble (ressort-solide) peut glisser sans frottement sur une tige horizontale (figure 1).
On étudie le mouvement du centre d'inertie $G$ du solide $S$ dans le repère $(O\ ;\ \vec{i})$, $O$ étant la position de $G$ à l'équilibre. À l'instant $t_0$ choisi comme origine des temps, l'abscisse de $G$ est $x_0$ et sa vitesse $V_0$.
*On donne : $m = 0{,}2\ \text{kg}$ ; $K = 5\ \text{N/m}$ ; $x_0 = 3\ \text{cm}$ et $V_0 = -\dfrac{\pi}{10}\ \text{m/s}$. On prendra $\pi^2 \approx 10$.*

**1.** Calculer l'énergie mécanique de l'oscillateur à l'instant $t_0$. On considérera que l'énergie potentielle de pesanteur du solide est nulle sur l'axe $Ox$. (0,5 pt)

**2.** Établir l'équation différentielle du mouvement de $G$. En déduire l'équation horaire de ce mouvement en considérant les conditions initiales précisées plus haut. (1 pt)

**3.** En appliquant le principe de la conservation de l'énergie mécanique, déterminer :

**3.1.** les vitesses de $G$ au passage par la position d'équilibre ; (0,5 pt)

**3.2.** les positions de $G$ pour lesquelles la vitesse s'annule. (0,5 pt)

**4.** Le ressort est maintenant suspendu verticalement. Son extrémité supérieure est fixée en $A$. L'autre extrémité est fixée à une fourche ayant deux pointes qui trempent légèrement en $O_1$ et $O_2$ à la surface d'une eau de faible profondeur (figure 2). La fourche impose aux points $O_1$ et $O_2$ un mouvement rectiligne sinusoïdal d'amplitude $a = 3\ \text{cm}$ et d'équation $y_{O_1} = y_{O_2} = a\cos(100\pi t + \pi)$.

**4.1.** Établir l'équation horaire du mouvement d'un point $M$ de la surface de l'eau situé à la distance $d_1$ de $O_1$ et à la distance $d_2$ de $O_2$. Faire l'application numérique pour $d_1 = 2\ \text{cm}$, $d_2 = 14\ \text{cm}$ et une célérité des ondes $C = 2\ \text{m/s}$. (1,25 pt)

**4.2.** Déterminer le nombre de franges d'amplitude maximale entre $O_1$ et $O_2$ si la distance $O_1O_2 = 12\ \text{cm}$. (0,5 pt)
""", r"""
**1.** Avec $V_0^2 = \dfrac{\pi^2}{100} = \dfrac{10}{100}\ \text{m}^2/\text{s}^2$ :
$E_{m0} = \dfrac{1}{2}mV_0^2 + \dfrac{1}{2}Kx_0^2 = \dfrac{1}{2} \times 0{,}2 \times \dfrac{10}{100} + \dfrac{1}{2} \times 5 \times (0{,}03)^2 = 10^{-2} + 2{,}25 \times 10^{-3} = 1{,}225 \times 10^{-2}\ \text{J}$.

**2.** Système : le solide $S$. Forces : le poids $\vec{P}$, la réaction $\vec{R}$ de la tige (perpendiculaire, pas de frottement) et la tension $\vec{T} = -Kx\,\vec{i}$ du ressort.
Deuxième loi de Newton : $\vec{P} + \vec{R} + \vec{T} = m\vec{a}$. En projection sur $Ox$ : $-Kx = m\ddot{x}$, soit
$$\ddot{x} + \frac{K}{m}x = 0$$
La solution est de la forme $x = X_m\cos(\omega t + \varphi)$ avec $\omega = \sqrt{\dfrac{K}{m}} = \sqrt{\dfrac{5}{0{,}2}} = 5\ \text{rad/s}$.
Amplitude : $X_m = \sqrt{x_0^2 + \dfrac{V_0^2}{\omega^2}} = \sqrt{9 \times 10^{-4} + \dfrac{0{,}1}{25}} = \sqrt{4{,}9 \times 10^{-3}} = 7 \times 10^{-2}\ \text{m}$.
Phase : $\cos\varphi = \dfrac{x_0}{X_m} = \dfrac{3}{7}$ et $V_0 = -X_m\omega\sin\varphi < 0 \Rightarrow \sin\varphi > 0$, donc $\varphi \approx 1{,}128\ \text{rad}$.
$$x(t) = 7 \times 10^{-2}\cos(5t + 1{,}128)\quad(\text{m})$$

**3.1.** À l'équilibre $x = 0$ : $E_m = \dfrac{1}{2}mV^2 \Rightarrow V = \pm\sqrt{\dfrac{2E_m}{m}} = \pm\sqrt{\dfrac{2 \times 1{,}225 \times 10^{-2}}{0{,}2}} = \pm 0{,}35\ \text{m/s}$.

**3.2.** $V = 0$ : $E_m = \dfrac{1}{2}Kx^2 \Rightarrow x = \pm\sqrt{\dfrac{2E_m}{K}} = \pm\sqrt{\dfrac{2 \times 1{,}225 \times 10^{-2}}{5}} = \pm 7 \times 10^{-2}\ \text{m}$ (les positions extrêmes $\pm X_m$).

**4.1.** Période $T = \dfrac{2\pi}{100\pi} = 0{,}02\ \text{s}$ ; longueur d'onde $\lambda = CT = 2 \times 0{,}02 = 4 \times 10^{-2}\ \text{m}$.
L'onde issue de $O_1$ arrive en $M$ avec le retard $\dfrac{d_1}{C}$ : $y_{1M} = a\cos\left(100\pi t + \pi - \dfrac{2\pi d_1}{\lambda}\right)$ ; de même $y_{2M} = a\cos\left(100\pi t + \pi - \dfrac{2\pi d_2}{\lambda}\right)$.
Par superposition $y_M = y_{1M} + y_{2M}$ :
$$y_M = 2a\cos\left[\frac{\pi(d_2 - d_1)}{\lambda}\right]\cos\left[100\pi t + \pi - \frac{\pi(d_1 + d_2)}{\lambda}\right]$$
A.N. : $\dfrac{\pi(d_2 - d_1)}{\lambda} = \dfrac{12\pi}{4} = 3\pi$ et $\dfrac{\pi(d_1 + d_2)}{\lambda} = \dfrac{16\pi}{4} = 4\pi$, donc
$y_M = 2 \times 3 \times 10^{-2}\cos(3\pi)\cos(100\pi t + \pi - 4\pi) = -6 \times 10^{-2}\cos(100\pi t + \pi)$, soit $y_M = 6 \times 10^{-2}\cos(100\pi t)\ \text{(m)}$ : $M$ vibre avec l'amplitude maximale $2a$.

**4.2.** Amplitude maximale : $\left|\cos\dfrac{\pi(d_2 - d_1)}{\lambda}\right| = 1 \Leftrightarrow d_2 - d_1 = k\lambda$, $k$ entier.
Entre $O_1$ et $O_2$ : $-O_1O_2 < d_2 - d_1 < O_1O_2 \Leftrightarrow -3 < k < 3$, soit $k \in \{-2\ ;\ -1\ ;\ 0\ ;\ 1\ ;\ 2\}$ : il y a **5 franges** d'amplitude maximale (la médiatrice $k = 0$ et deux de chaque côté).
Si l'on compte aussi les sources $O_1$ et $O_2$ (cas $k = \pm 3$, inégalités larges), le segment $[O_1O_2]$ compte 7 points vibrant avec l'amplitude maximale.
""", [OND], chapitre=OSC,
     note="3.1 et 3.2 : le corrigé officiel ne traite pas ces questions. "
          "4.2 : le corrigé officiel prend les inégalités larges et compte 7 points (k = -3 à 3) ; les valeurs k = ±3 correspondent aux sources O1 et O2 elles-mêmes, qui ne sont pas des franges entre O1 et O2 : on retient 5 franges et on signale les 7 points.")

_add("bac-c-2022-sn-pc-ex4", r"""
**Exercice 4 (4,5 points)**

Une spire ayant la forme d'un cadre vertical rectangulaire $ABCD$ de dimensions $8\ \text{cm}$ et $10\ \text{cm}$ et de masse $m = 50\ \text{g}$ est parcourue par un courant d'intensité $I = 3\ \text{A}$.
Cette spire est plongée à moitié dans un champ magnétique uniforme $\vec{B}$ de valeur $B = 4 \times 10^{-1}\ \text{T}$. La spire est suspendue par un fil vertical de masse négligeable.
*D'après la figure 1 :* le cadre est suspendu au fil par son côté supérieur $AB$ ; sa moitié inférieure, avec le côté horizontal $CD$ de longueur $10\ \text{cm}$, est dans la zone de champ, $\vec{B}$ étant perpendiculaire au plan du cadre.

**1.** Déterminer les caractéristiques de la force électromagnétique qui s'exerce sur le côté $CD$ du cadre. (1 pt)

**2.** Quelle est alors la valeur de la tension du fil à l'équilibre ? (0,5 pt)

**3.** On coupe le courant qui traverse la spire et on l'immobilise alors qu'elle est complètement immergée dans un champ magnétique $\vec{B}$ d'intensité variable (figure 2). Les variations périodiques de l'intensité de ce champ magnétique sont représentées sur le graphe.
*D'après le graphe :* $B$ (en mT) en fonction de $t$ (en ms), sur une période de $20\ \text{ms}$ : $B = -2\ \text{mT}$ constant de $0$ à $5\ \text{ms}$ ; $B$ croît linéairement de $-2\ \text{mT}$ à $4\ \text{mT}$ entre $5\ \text{ms}$ et $15\ \text{ms}$ ; $B$ décroît linéairement de $4\ \text{mT}$ à $-2\ \text{mT}$ entre $15\ \text{ms}$ et $20\ \text{ms}$.

**3.1.** Établir les expressions de l'intensité $B$ en fonction du temps $t$ dans une période. (0,75 pt)

**3.2.** Donner les expressions du flux magnétique à travers la spire en fonction de $t$ pendant cette période. (0,75 pt)

**3.3.** En déduire les valeurs numériques de la f.é.m. induite dans la spire. (0,75 pt)

**3.4.** Calculer les intensités du courant induit, si la résistance totale du cadre est $r = 2\ \Omega$. (0,75 pt)
""", r"""
**1.** Force de Laplace sur $CD$ : $\vec{F} = I\,\overrightarrow{CD} \wedge \vec{B}$.
- point d'application : le milieu de $[CD]$ ;
- direction : verticale (perpendiculaire à $CD$ et à $\vec{B}$) ;
- sens : vers le bas, compte tenu du sens du courant et de $\vec{B}$ sur la figure ;
- valeur : $F = I \cdot CD \cdot B = 3 \times 0{,}10 \times 0{,}4 = 0{,}12\ \text{N}$.

Les forces sur les parties immergées des côtés verticaux sont opposées et se compensent.

**2.** À l'équilibre : $\vec{P} + \vec{T} + \vec{F} = \vec{0}$. En projection sur la verticale descendante : $P + F - T = 0$, d'où
$T = mg + F = 0{,}05 \times 10 + 0{,}12 = 0{,}62\ \text{N}$ (avec $g = 10\ \text{N/kg}$).

**3.1.** ($B$ en T, $t$ en s)
- Sur $[0\ ;\ 5\ \text{ms}]$ : $B_1 = -2 \times 10^{-3}\ \text{T}$.
- Sur $[5\ ;\ 15\ \text{ms}]$ : $B_2 = at + b$ avec $a = \dfrac{\Delta B}{\Delta t} = \dfrac{(4 + 2) \times 10^{-3}}{10 \times 10^{-3}} = 0{,}6\ \text{T/s}$ ; $B_2(5\ \text{ms}) = -2 \times 10^{-3}$ donne $b = -5 \times 10^{-3}\ \text{T}$ : $B_2 = 0{,}6t - 5 \times 10^{-3}$.
- Sur $[15\ ;\ 20\ \text{ms}]$ : $B_3 = a't + b'$ avec $a' = \dfrac{(-2 - 4) \times 10^{-3}}{5 \times 10^{-3}} = -1{,}2\ \text{T/s}$ ; $B_3(15\ \text{ms}) = 4 \times 10^{-3}$ donne $b' = 22 \times 10^{-3}\ \text{T}$ : $B_3 = -1{,}2t + 22 \times 10^{-3}$.

**3.2.** La spire est entièrement dans le champ, perpendiculaire à $\vec{B}$ : $\Phi = BS$ avec $S = 0{,}08 \times 0{,}10 = 8 \times 10^{-3}\ \text{m}^2$.
- $\Phi_1 = 8 \times 10^{-3} \times (-2 \times 10^{-3}) = -1{,}6 \times 10^{-5}\ \text{Wb}$ ;
- $\Phi_2 = 8 \times 10^{-3}(0{,}6t - 5 \times 10^{-3}) = 4{,}8 \times 10^{-3}\,t - 4 \times 10^{-5}\ \text{(Wb)}$ ;
- $\Phi_3 = 8 \times 10^{-3}(-1{,}2t + 22 \times 10^{-3}) = -9{,}6 \times 10^{-3}\,t + 1{,}76 \times 10^{-4}\ \text{(Wb)}$.

**3.3.** $e = -\dfrac{d\Phi}{dt}$ :
- $e_1 = 0$ ;
- $e_2 = -4{,}8 \times 10^{-3}\ \text{V}$ ;
- $e_3 = +9{,}6 \times 10^{-3}\ \text{V}$.

**3.4.** $i = \dfrac{e}{r}$ :
- $i_1 = 0$ ;
- $i_2 = \dfrac{-4{,}8 \times 10^{-3}}{2} = -2{,}4 \times 10^{-3}\ \text{A}$ ;
- $i_3 = \dfrac{9{,}6 \times 10^{-3}}{2} = 4{,}8 \times 10^{-3}\ \text{A}$.
""", [IND], chapitre=LAP,
     note="L'énoncé ne donne pas g ; le corrigé officiel prend g = 10 N/kg. "
          "3.2 : le corrigé officiel écrit 1,72.10^-4 Wb pour la constante de Φ3 ; 8.10^-3 × 22.10^-3 = 1,76.10^-4 Wb. "
          "3.3 : le corrigé officiel écrit e3 = −9,6.10^-3 V ; avec dΦ3/dt = −9,6.10^-3 Wb/s, e3 = −dΦ3/dt = +9,6.10^-3 V. "
          "3.4 n'est pas traitée dans le corrigé officiel.")

_add("bac-c-2022-sn-pc-ex5", r"""
**Exercice 5 (4,25 points)**

On se propose de déterminer la nature de deux dipôles $D_1$ et $D_2$ pouvant être chacun un condensateur, un conducteur ohmique ou une bobine. Pour cela, on effectue une série d'expériences dont les résultats suivent :
- **Expérience 1 :** on applique une tension continue de valeur $20\ \text{V}$ à chaque dipôle ; on mesure $I_1 = 500\ \text{mA}$ dans $D_1$ et $I_2 = 1{,}6\ \text{A}$ dans $D_2$.
- **Expérience 2 :** on applique une tension alternative de valeur efficace $20\ \text{V}$ à chaque dipôle ; on mesure $I'_1 = 500\ \text{mA}$ dans $D_1$ et $I'_2 < 1{,}6\ \text{A}$ dans $D_2$, quelle que soit la fréquence.
- **Expérience 3 :** on applique une tension alternative de valeur efficace $100\ \text{V}$ à l'ensemble des deux dipôles montés en série entre $A$ et $C$ ($D_1$ entre $A$ et $B$, $D_2$ entre $B$ et $C$) ; la masse de l'oscilloscope est en $A$, la voie $Y_1$ en $B$ et la voie $Y_2$ en $C$.

**1.** On considère les expériences 1 et 2.

**1.1.** Préciser la nature des dipôles $D_1$ et $D_2$. Justifier votre réponse. (0,75 pt)

**1.2.** Quelle(s) grandeur(s) caractéristique(s) des dipôles $D_1$ et $D_2$ peut-on déterminer ? La (ou les) calculer. (0,5 pt)

**2.** On considère l'expérience 3.
*D'après l'oscillogramme :* deux sinusoïdes $a$ (la plus grande amplitude) et $b$ ; une période occupe $8$ divisions et $b$ est en retard de $1$ division sur $a$ ; sensibilité horizontale : $1{,}2\ \text{ms/div}$.

**2.1.** Qu'observe-t-on sur la voie $Y_1$ ? Qu'observe-t-on sur la voie $Y_2$ ? (0,5 pt)

**2.2.** Des deux courbes $a$ et $b$ de l'oscillogramme, laquelle traduit les variations de l'intensité du courant ? Pourquoi ? (0,5 pt)

**2.3.** Calculer la pulsation du courant et la phase de la tension par rapport à l'intensité. (0,5 pt)

**2.4.** Quelle grandeur caractéristique du dipôle $D_2$ peut-on calculer à partir de cette expérience ? La calculer. (0,5 pt)

**2.5.** Calculer l'impédance $Z$ de l'ensemble $(D_1 + D_2)$ ainsi que l'intensité efficace du courant. (0,5 pt)

**3.** Quelle est la nature d'un dipôle $D_3$ à mettre en série avec $D_1$ et $D_2$ pour obtenir la résonance d'intensité dans les conditions de l'expérience 3 ? Calculer la grandeur caractéristique de ce dipôle. (0,5 pt)
""", r"""
**1.1.** $D_1$ laisse passer le courant continu (ce n'est pas un condensateur) et l'intensité est la même en continu et en alternatif, quelle que soit la fréquence : $D_1$ est un **conducteur ohmique**.
$D_2$ laisse passer le courant continu, mais en alternatif l'intensité efficace est plus faible : il s'oppose aux variations du courant, c'est une **bobine** (inductance $L$, résistance $r$).

**1.2.** On peut calculer la résistance $R$ de $D_1$ et la résistance $r$ de la bobine (en continu, la bobine se comporte comme un conducteur ohmique) :
$R = \dfrac{U}{I_1} = \dfrac{20}{0{,}5} = 40\ \Omega$ et $r = \dfrac{U}{I_2} = \dfrac{20}{1{,}6} = 12{,}5\ \Omega$.

**2.1.** La masse étant en $A$, la voie $Y_1$ montre la tension aux bornes du conducteur ohmique $D_1$, proportionnelle à l'intensité ($u = Ri$) ; la voie $Y_2$ montre la tension aux bornes de l'ensemble $(D_1 + D_2)$, c'est-à-dire la tension totale appliquée.

**2.2.** La courbe $b$ représente l'intensité : elle a la plus faible amplitude (la tension aux bornes de $D_1$ seul est plus petite que la tension totale) et elle est en retard sur $a$, car le circuit est inductif et la tension totale est en avance sur l'intensité.

**2.3.** $T = 8 \times 1{,}2 = 9{,}6\ \text{ms}$, d'où $\omega = \dfrac{2\pi}{T} = \dfrac{2\pi}{9{,}6 \times 10^{-3}} \approx 654\ \text{rad/s}$ (soit environ $208\pi\ \text{rad/s}$).
Déphasage : $\varphi = 2\pi\dfrac{\Delta t}{T} = 2\pi \times \dfrac{1}{8} = \dfrac{\pi}{4}\ \text{rad}$, la tension étant en avance sur l'intensité.

**2.4.** On peut calculer l'inductance $L$ de la bobine : $\tan\varphi = \dfrac{L\omega}{R + r} \Rightarrow L = \dfrac{(R + r)\tan\varphi}{\omega} = \dfrac{52{,}5 \times 1}{654{,}5} \approx 8{,}0 \times 10^{-2}\ \text{H}$.

**2.5.** $Z = \dfrac{R + r}{\cos\varphi} = 52{,}5\sqrt{2} \approx 74{,}2\ \Omega$ et $I = \dfrac{U}{Z} = \dfrac{100}{74{,}2} \approx 1{,}35\ \text{A}$.

**3.** Pour obtenir la résonance d'intensité, il faut annuler l'effet inductif : $D_3$ est un **condensateur** de capacité $C$ telle que $L\omega - \dfrac{1}{C\omega} = 0$, soit
$C = \dfrac{1}{L\omega^2} = \dfrac{1}{(R + r)\,\omega\tan\varphi} = \dfrac{1}{52{,}5 \times 654{,}5} \approx 2{,}9 \times 10^{-5}\ \text{F}$.
""", [], chapitre=RLC,
     note="Le texte de l'énoncé indique 20 V pour les expériences 1 et 2, les schémas portent 40 V ; le corrigé officiel calcule avec 20 V (R = 40 Ω), valeur retenue ici. "
          "Le corrigé officiel arrondit Z à 75 Ω et L à 0,082 H, d'où I = 1,33 A et C = 2,8.10^-5 F ; sans ces arrondis, Z ≈ 74,2 Ω, L ≈ 0,080 H, I ≈ 1,35 A et C ≈ 2,9.10^-5 F.")



# ═══════════════════════════ D 2022 — session normale ══════════════════════════
# Exercice 3 : même texte que l'exercice 3 de C 2022 (session normale), avec
# d'autres points ; la correction est la même.

_add("bac-d-2022-sn-pc-ex1", r"""
**Exercice 1 (5 points)**

En présence d'ions $H_3O^+$, on mélange dans un ballon la quantité $n_0 = 0{,}5\ \text{mol}$ d'acide propanoïque $CH_3-CH_2-COOH$ avec la même quantité $n_0 = 0{,}5\ \text{mol}$ de propan-2-ol $CH_3-CH(OH)-CH_3$, puis on chauffe le mélange réactionnel pendant une certaine durée.

**1.** Quel est le nom de la réaction qui se produit entre l'acide propanoïque et le propan-2-ol ? Citer deux caractéristiques de cette réaction. (0,75 pt)

**2.** Écrire, à l'aide des formules semi-développées, l'équation-bilan de la réaction et donner le nom du produit organique $E$ obtenu. (1 pt)

**3.** La figure donne la représentation graphique de la quantité $n_E$ d'ester formé en fonction du temps.
*D'après la figure :* $n_E$ en mol, $t$ en h ; la courbe part de l'origine et atteint un palier à $n_E = 0{,}3\ \text{mol}$ ; la tangente à la courbe à $t = 3{,}5\ \text{h}$ passe par les points $(0\ ;\ 0{,}175\ \text{mol})$ et $(6{,}5\ \text{h}\ ;\ 0{,}35\ \text{mol})$.

**3.1.** Indiquer la composition du mélange réactionnel à l'état d'équilibre et calculer la constante d'équilibre $K$. (1,25 pt)

**3.2.** Calculer le rendement de cette réaction. Conclure. (0,5 pt)

**3.3.** Donner le nom et la formule semi-développée d'un autre composé organique dont la réaction totale avec le propan-2-ol donne le même composé $E$. (0,5 pt)

**3.4.** Calculer la vitesse de la réaction à l'instant $t = 3{,}5\ \text{h}$. (0,5 pt)

**3.5.** Quel est le rôle des ions $H_3O^+$ dans cette réaction ? Quel nom donne-t-on aux composés qui jouent le même rôle ? (0,5 pt)
""", r"""
**1.** La réaction entre un acide carboxylique et un alcool est une **estérification**. Elle est **lente**, **limitée** (elle conduit à un équilibre) et **athermique**.

**2.**
$$CH_3-CH_2-COOH + CH_3-CH(OH)-CH_3 \rightleftharpoons CH_3-CH_2-COO-CH(CH_3)-CH_3 + H_2O$$
$E$ est le propanoate de 1-méthyléthyle (propanoate d'isopropyle).

**3.1.** Au palier, $n_E = x_{eq} = 0{,}3\ \text{mol}$. Composition à l'équilibre :
$n(E) = n(H_2O) = 0{,}3\ \text{mol}$ ; $n(\text{acide}) = n(\text{alcool}) = 0{,}5 - 0{,}3 = 0{,}2\ \text{mol}$.
$$K = \frac{n(E)\,n(H_2O)}{n(\text{acide})\,n(\text{alcool})} = \frac{0{,}3^2}{0{,}2^2} = 2{,}25$$

**3.2.** $\eta = \dfrac{n(E)_{eq}}{n_0} = \dfrac{0{,}3}{0{,}5} = 0{,}6 = 60\ \%$. Le rendement est inférieur à 100 % : la réaction est limitée (60 % est la valeur habituelle pour un alcool secondaire avec un mélange équimolaire).

**3.3.** On remplace l'acide par un dérivé plus réactif, le chlorure de propanoyle $CH_3-CH_2-COCl$ :
$$CH_3-CH_2-COCl + CH_3-CH(OH)-CH_3 \rightarrow CH_3-CH_2-COO-CH(CH_3)-CH_3 + HCl$$
Cette réaction est rapide et totale. (L'anhydride propanoïque $(CH_3-CH_2-CO)_2O$ convient aussi.)

**3.4.** La vitesse de la réaction est le coefficient directeur de la tangente à $t = 3{,}5\ \text{h}$ :
$v = \dfrac{dn_E}{dt} = \dfrac{0{,}35 - 0{,}175}{6{,}5 - 0} \approx 2{,}7 \times 10^{-2}\ \text{mol/h}$.

**3.5.** Les ions $H_3O^+$ accélèrent la réaction sans être consommés et sans modifier l'état d'équilibre : ce sont des **catalyseurs**. Les composés qui jouent ce rôle sont appelés des catalyseurs.
""", [CIN], chapitre=ORG)

_add("bac-d-2022-sn-pc-ex2", r"""
**Exercice 2 (4 points)**

L'ammoniac $NH_3$ est un gaz soluble dans l'eau qui donne une solution basique. Les solutions commerciales d'ammoniac très concentrées sont utilisées dans les produits de nettoyage après dilution.
Cet exercice vise à étudier certaines caractéristiques de l'ammoniac et de l'hydroxylamine $NH_2OH$ dissous dans l'eau et à déterminer la concentration de l'ammoniac dans un produit commercial à l'aide de son dosage par une solution d'acide chlorhydrique de concentration connue.
*Données : $\rho_{eau} = 1000\ \text{g/L}$ ; $H$ : 1 g/mol ; $Cl$ : 35,5 g/mol.*

**1.** Préparation de la solution d'acide chlorhydrique.
On prépare une solution $S_A$ d'acide chlorhydrique de concentration $C_A = 0{,}015\ \text{mol/L}$ en diluant une solution commerciale de cet acide de concentration $C_0$, de densité $d = 1{,}15$ et de pourcentage massique $37\ \%$. Montrer que $C_0 \approx 11{,}66\ \text{mol/L}$. (0,5 pt)

**2.** Étude de quelques propriétés d'une base dissoute dans l'eau.

**2.1.** On considère une solution de base $B$ faible de concentration $C$. On représente le taux d'avancement par $\tau$ et la constante d'acidité du couple $BH^+/B$ par $K_A$. En utilisant le tableau d'avancement, montrer que $\tau = \dfrac{[OH^-]}{C}$ et que $K_A = \dfrac{K_e(1 - \tau)}{C\,\tau^2}$. (1 pt)

**2.2.** On mesure le $pH_1$ d'une solution $S_1$ d'ammoniac $NH_3$ et le $pH_2$ d'une solution $S_2$ d'hydroxylamine $NH_2OH$ de mêmes concentrations $C = 10^{-2}\ \text{mol/L}$ et on trouve $pH_1 = 10{,}6$ et $pH_2 = 9$. Calculer les valeurs $\tau_1$ et $\tau_2$ du taux d'avancement respectivement de la dissolution de $NH_3$ et de $NH_2OH$ dans l'eau. (0,5 pt)

**2.3.** Calculer les valeurs des constantes $pK_{A1}$ et $pK_{A2}$ des couples $NH_4^+/NH_3$ et $NH_3OH^+/NH_2OH$. On donne $K_e = 10^{-14}$. (1 pt)

**3.** Dosage de la solution diluée d'ammoniac.
À partir d'une solution commerciale $S_B$ d'ammoniac de concentration $C_B$, on prépare par dilution une solution $S$ de concentration $C' = \dfrac{C_B}{1000}$. Pour déterminer la concentration $C_B$, on réalise un dosage pH-métrique d'un volume $V = 20\ \text{mL}$ de la solution $S$ par la solution $S_A$ d'acide chlorhydrique de concentration $C_A = 0{,}015\ \text{mol/L}$.

**3.1.** Écrire l'équation de la réaction du dosage. (0,5 pt)

**3.2.** Sachant que le volume versé à l'équivalence est $V_{AE} = 14{,}2\ \text{mL}$, calculer la valeur de $C'$ puis $C_B$. (0,5 pt)
""", r"""
**1.** Un litre de solution commerciale a une masse $m = d\,\rho_{eau} \times 1\ \text{L} = 1150\ \text{g}$, dont $37\ \%$ de $HCl$ ($M = 36{,}5\ \text{g/mol}$) :
$$C_0 = \frac{d\,\rho_{eau}\,P}{M} = \frac{1{,}15 \times 1000 \times 0{,}37}{36{,}5} \approx 11{,}66\ \text{mol/L}$$

**2.1.** $B + H_2O \rightleftharpoons BH^+ + OH^-$. Pour un volume $V$ : $n_0(B) = CV$, $x_{max} = CV$ et $x_f = n(OH^-) = [OH^-]\,V$ (on néglige les ions $OH^-$ dus à l'eau).

| État | Avancement | $B$ | $H_2O$ | $BH^+$ | $OH^-$ |
|---|---|---|---|---|---|
| Initial | $0$ | $CV$ | excès | $0$ | $0$ |
| Final | $x_f$ | $CV - x_f$ | excès | $x_f$ | $x_f$ |

$\tau = \dfrac{x_f}{x_{max}} = \dfrac{[OH^-]\,V}{CV} = \dfrac{[OH^-]}{C}$.
Alors $[BH^+] = [OH^-] = C\tau$, $[B] = C(1 - \tau)$ et $[H_3O^+] = \dfrac{K_e}{[OH^-]} = \dfrac{K_e}{C\tau}$, d'où
$$K_A = \frac{[B][H_3O^+]}{[BH^+]} = \frac{C(1 - \tau)}{C\tau} \times \frac{K_e}{C\tau} = \frac{K_e(1 - \tau)}{C\,\tau^2}$$

**2.2.** $[OH^-] = 10^{pH - 14}$.
$\tau_1 = \dfrac{10^{10{,}6 - 14}}{10^{-2}} = 10^{-1{,}4} \approx 3{,}98 \times 10^{-2}$ (soit environ 4 %) ;
$\tau_2 = \dfrac{10^{9 - 14}}{10^{-2}} = 10^{-3}$ (soit 0,1 %).

**2.3.** $K_{A1} = \dfrac{10^{-14}(1 - 0{,}0398)}{10^{-2} \times 0{,}0398^2} \approx 6{,}1 \times 10^{-10}$, d'où $pK_{A1} \approx 9{,}2$.
$K_{A2} = \dfrac{10^{-14}(1 - 10^{-3})}{10^{-2} \times 10^{-6}} \approx 1{,}0 \times 10^{-6}$, d'où $pK_{A2} \approx 6{,}0$.
L'ammoniac ($\tau$ plus grand, $pK_A$ plus grand) est une base plus forte que l'hydroxylamine.

**3.1.** $NH_3 + H_3O^+ \rightarrow NH_4^+ + H_2O$

**3.2.** À l'équivalence : $C_AV_{AE} = C'V \Rightarrow C' = \dfrac{C_AV_{AE}}{V} = \dfrac{0{,}015 \times 14{,}2}{20} = 1{,}065 \times 10^{-2}\ \text{mol/L}$.
$C_B = 1000\,C' = 10{,}65\ \text{mol/L}$, soit environ $10{,}7\ \text{mol/L}$.
""", [], chapitre=AB,
     note="3.2 : le corrigé officiel arrondit C' à 0,01 mol/L et donne C_B = 10 mol/L ; le calcul donne C' = 1,065.10^-2 mol/L et C_B = 10,65 mol/L.")

_add("bac-d-2022-sn-pc-ex4", r"""
**Exercice 4 (5 points)**

Des ions chargés positivement de masse $m$ sont émis sans vitesse au trou $F_1$ par une source $S$. On applique dans l'espace situé entre deux plaques $P_1$ et $P_2$ parallèles distantes de $d$ une tension constante $U = V_{P_1} - V_{P_2}$ telle que $|U| = 10^3\ \text{V}$.
*D'après la figure :* les ions traversent $P_1$ en $F_1$ et $P_2$ en $F_2$, puis l'espace entre $P_2$ et $P_3$ où règnent un champ électrique $\vec{E}_1$ (vers le haut) et un champ magnétique $\vec{B}_1$ (sortant), et sortent en $F_3$ ; au-delà de $F_3$, dans un champ magnétique $\vec{B}$, les ions $X_1$ et $X_3$ décrivent des demi-cercles vers le haut, les ions $X_2$ et $Ca^{2+}$ des demi-cercles vers le bas.

**1.** Déterminer le signe de la tension $U$ pour que les ions atteignent la plaque $P_2$ avec une vitesse $V$. (0,5 pt)

**2.** Trouver l'expression de la vitesse $V$ au point $F_2$ en fonction de $m$, $q$ et $U$. (0,75 pt)

**3.** La source $S$ émet deux sortes d'ions $^{200}Hg^{2+}$ et $^{202}Hg^{2+}$. Calculer les vitesses d'arrivée de ces deux ions au point $F_2$.
*On donne : $e = 1{,}6 \times 10^{-19}\ \text{C}$ ; masse du nucléon $m_N = m_p = 1{,}67 \times 10^{-27}\ \text{kg}$.* (1 pt)

**4.** Après la traversée du trou $F_2$, les ions pénètrent dans l'espace délimité par les plaques $P_2$ et $P_3$ où règnent un champ électrique $\vec{E}_1$ et un champ magnétique $\vec{B}_1$.
Montrer que seuls les ions dont la vitesse vérifie la relation $V = \dfrac{E_1}{B_1}$ atteignent le trou $F_3$. Est-ce que les valeurs des vitesses calculées à la question 3 vérifient cette relation ? On prendra $E_1 = 6 \times 10^{4}\ \text{V/m}$ et $B_1 = 1\ \text{T}$. (0,5 pt)

**5.** La source $S$ émet à présent des ions $X_1$, $X_2$ et $X_3$ de masses respectives $m_1$, $m_2$ et $m_3$ et de même charge $q$ telle que $|q| = e$. Ces ions arrivent au trou $F_3$ avec la vitesse $V = \dfrac{E_1}{B_1}$ et sont déviés après $F_3$, comme l'indique la figure, par un autre champ magnétique $\vec{B}$ de même valeur que $\vec{B}_1$.

**5.1.** Sachant que $\vec{B}$ fait dévier les ions $Ca^{2+}$ comme l'indique la figure, déterminer le sens de $\vec{B}$ et en déduire le signe de la charge de chacun des ions $X_1$, $X_2$ et $X_3$. (0,5 pt)

**5.2.** Calculer les masses $m_1$, $m_2$ et $m_3$ sachant que les rayons des trajectoires circulaires sont $r_1 = 2{,}2\ \text{cm}$, $r_2 = 1{,}44\ \text{cm}$ et $r_3 = 1{,}2\ \text{cm}$. (1 pt)

**5.3.** Identifier les ions $X_1$, $X_2$ et $X_3$ en utilisant le tableau : $^{19}F^-$ ; $^{35}Cl^-$ ; $^{23}Na^+$ ; $^{39}K^+$. (0,75 pt)
""", r"""
**1.** Les ions sont positifs : pour être accélérés de $P_1$ vers $P_2$, la force électrique $\vec{F} = q\vec{E}$ doit être dirigée de $P_1$ vers $P_2$, donc $\vec{E}$ aussi ; le champ va vers les potentiels décroissants : $V_{P_1} > V_{P_2}$, soit $U > 0$ ($U = 10^3\ \text{V}$).

**2.** Théorème de l'énergie cinétique entre $F_1$ (vitesse nulle) et $F_2$ : $\dfrac{1}{2}mV^2 - 0 = qU$, d'où
$$V = \sqrt{\frac{2qU}{m}}$$

**3.** $q = 2e = 3{,}2 \times 10^{-19}\ \text{C}$.
- $^{200}Hg^{2+}$ : $m = 200 \times 1{,}67 \times 10^{-27}\ \text{kg}$, $V = \sqrt{\dfrac{2 \times 3{,}2 \times 10^{-19} \times 10^3}{200 \times 1{,}67 \times 10^{-27}}} \approx 4{,}38 \times 10^{4}\ \text{m/s}$ ;
- $^{202}Hg^{2+}$ : $m' = 202 \times 1{,}67 \times 10^{-27}\ \text{kg}$, $V' = \sqrt{\dfrac{2 \times 3{,}2 \times 10^{-19} \times 10^3}{202 \times 1{,}67 \times 10^{-27}}} \approx 4{,}36 \times 10^{4}\ \text{m/s}$.

**4.** Entre $P_2$ et $P_3$, l'ion subit la force électrique $\vec{F}_e = q\vec{E}_1$ et la force magnétique $\vec{F}_m = q\vec{V} \wedge \vec{B}_1$, de même direction et de sens opposés (poids négligeable). L'ion n'est pas dévié et atteint $F_3$ si $\vec{F}_e + \vec{F}_m = \vec{0}$, soit $qE_1 = qVB_1$ :
$$V = \frac{E_1}{B_1} = \frac{6 \times 10^4}{1} = 6 \times 10^{4}\ \text{m/s}$$
Les vitesses $4{,}38 \times 10^4\ \text{m/s}$ et $4{,}36 \times 10^4\ \text{m/s}$ sont différentes de $6 \times 10^4\ \text{m/s}$ : ces ions sont déviés et ne traversent pas $F_3$.

**5.1.** En $F_3$, $\vec{V}$ est horizontal vers la droite et l'ion $Ca^{2+}$ (positif) est dévié vers le bas : $\vec{F} = q\vec{V} \wedge \vec{B}$ est vers le bas. Par la règle de la main droite, $\vec{B}$ est **sortant** (perpendiculaire au plan, vers l'avant).
$X_2$ est dévié dans le même sens que $Ca^{2+}$ : sa charge est **positive**. $X_1$ et $X_3$ sont déviés dans l'autre sens : leurs charges sont **négatives**.

**5.2.** Dans $\vec{B}$, le mouvement est circulaire uniforme : $m\dfrac{V^2}{r} = |q|VB$, d'où $r = \dfrac{mV}{eB}$ et $m = \dfrac{eBr}{V}$.
- $m_1 = \dfrac{1{,}6 \times 10^{-19} \times 1 \times 2{,}2 \times 10^{-2}}{6 \times 10^4} \approx 5{,}87 \times 10^{-26}\ \text{kg}$ ;
- $m_2 = \dfrac{1{,}6 \times 10^{-19} \times 1 \times 1{,}44 \times 10^{-2}}{6 \times 10^4} = 3{,}84 \times 10^{-26}\ \text{kg}$ ;
- $m_3 = \dfrac{1{,}6 \times 10^{-19} \times 1 \times 1{,}2 \times 10^{-2}}{6 \times 10^4} = 3{,}2 \times 10^{-26}\ \text{kg}$.

**5.3.** Nombre de nucléons $A = \dfrac{m}{m_N}$ :
- $X_1$ : $A_1 \approx \dfrac{5{,}87 \times 10^{-26}}{1{,}67 \times 10^{-27}} \approx 35$, charge négative : $X_1$ est $^{35}Cl^-$ ;
- $X_2$ : $A_2 \approx \dfrac{3{,}84 \times 10^{-26}}{1{,}67 \times 10^{-27}} \approx 23$, charge positive : $X_2$ est $^{23}Na^+$ ;
- $X_3$ : $A_3 \approx \dfrac{3{,}2 \times 10^{-26}}{1{,}67 \times 10^{-27}} \approx 19$, charge négative : $X_3$ est $^{19}F^-$.
""", [], chapitre=MCU)


def _d_sn_ex3_enonce() -> str:
    """Énoncé de D 2022 SN ex3 : texte de C 2022 SN ex3 avec le barème de D."""
    t = ENONCES["bac-c-2022-sn-pc-ex3"]["enonce"]
    for old, new in (("(4,25 points)", "(6 points)"),
                     ("nulle sur l'axe $Ox$. (0,5 pt)", "nulle sur l'axe $Ox$. (1 pt)"),
                     ("plus haut. (1 pt)", "plus haut. (1 pt)"),
                     ("position d'équilibre ; (0,5 pt)", "position d'équilibre ; (0,75 pt)"),
                     ("la vitesse s'annule. (0,5 pt)", "la vitesse s'annule. (0,75 pt)"),
                     ("$C = 2\\ \\text{m/s}$. (1,25 pt)", "$C = 2\\ \\text{m/s}$. (1,5 pt)"),
                     ("$O_1O_2 = 12\\ \\text{cm}$. (0,5 pt)", "$O_1O_2 = 12\\ \\text{cm}$. (1 pt)")):
        assert t.count(old) == 1, old
        t = t.replace(old, new)
    return t


_add("bac-d-2022-sn-pc-ex3", _d_sn_ex3_enonce(), CORRECTIONS["bac-c-2022-sn-pc-ex3"]["correction"],
     [OND], chapitre=OSC, note=ENONCES["bac-c-2022-sn-pc-ex3"]["note"].replace("Comparé au corrigé officiel, calculs vérifiés. ", "")
     .replace("le corrigé officiel ne traite pas ces questions", "le corrigé officiel de la série C ne traite pas ces questions (celui de la série D les traite, mêmes résultats)"))



# ═══════════════════════════ D 2022 — session complémentaire ══════════════════
# Exercice 1 = exercice 1 de C 2022 SC et exercice 4 = exercice 5 de C 2022 SC
# (mêmes textes, autres points) ; l'exercice 3 (plan incliné) est dans
# pc_cinematique (bac-d-2022-sc-pc-ex3).


def _bareme(eid: str, remplacements) -> str:
    """Énoncé d'un exercice de la série C avec le barème de la série D."""
    t = ENONCES[eid]["enonce"]
    for old, new in remplacements:
        assert t.count(old) == 1, old
        t = t.replace(old, new)
    return t


_add("bac-d-2022-sc-pc-ex1",
     _bareme("bac-c-2022-sc-pc-ex1", (("(3,75 points)", "(4 points)"),
                                     ("$t = 10\\ \\text{min}$. (0,5 pt)", "$t = 10\\ \\text{min}$. (0,75 pt)"))),
     CORRECTIONS["bac-c-2022-sc-pc-ex1"]["correction"], [], chapitre=CIN,
     note="Même exercice qu'en série C (session complémentaire 2022). Le corrigé officiel de la série D lit la tangente "
          "par (0 ; 15.10^-6 mol) et (50 min ; 80.10^-6 mol) et trouve v ≈ 1,3.10^-6 mol/min ; la lecture retenue ici (1,36.10^-6) "
          "est celle du corrigé de la série C, l'écart vient seulement de la lecture graphique.")

_add("bac-d-2022-sc-pc-ex2", r"""
**Exercice 2 (5 points)**

Un composé organique noté $B$ a pour formule brute $C_3H_6O$. Pour reconnaître la fonction et la formule semi-développée de ce composé, on réalise les expériences suivantes.

**1.** On ajoute à ce composé $B$ quelques gouttes de 2,4-DNPH. Le test se révèle positif. Quelle est la couleur du précipité obtenu ? Déduire de ce test les formules semi-développées possibles pour $B$ en indiquant les noms des composés correspondants. (1,25 pt)

**2.** On fait réagir $B$ avec le réactif de Schiff : on obtient une coloration rose. En déduire la fonction du composé $B$. (0,5 pt)

**3.** Le composé $B$ étudié a été oxydé par une solution aqueuse de dichromate de potassium acidifiée pour donner un acide $C$. Écrire l'équation-bilan de la réaction d'oxydation de $B$. On donne le couple redox $Cr_2O_7^{2-}/Cr^{3+}$. (0,5 pt)

**4.** Le composé $B$ a été obtenu par oxydation d'un alcool $A$.

**4.1.** En déduire la classe, la formule semi-développée et le nom de l'alcool $A$. (0,75 pt)

**4.2.** L'alcool $A$ a été préparé par hydratation d'un alcène. Établir l'équation-bilan de cette réaction en utilisant les formules brutes. Écrire les formules semi-développées des alcools obtenus. L'alcool $A$ est-il majoritaire ou minoritaire ? (0,5 pt)

**5.** On prépare une solution de l'acide $C$ de concentration $C_A = 0{,}01\ \text{mol/L}$. La mesure du pH de cette solution donne $pH = 3{,}45$.

**5.1.** Cet acide est-il fort ou faible ? Justifier la réponse. (0,25 pt)

**5.2.** Calculer le $pK_a$ du couple acide-base associé à $C$. (0,75 pt)

**5.3.** Pour préparer une solution tampon, on mélange un volume $V_A$ de la solution d'acide $C$ avec un volume $V_B$ d'une solution de soude de concentration $C_B = 0{,}01\ \text{mol/L}$. Calculer $V_A$ et $V_B$ nécessaires pour obtenir un volume $V = 30\ \text{mL}$ de la solution tampon. (0,5 pt)
""", r"""
**1.** Le précipité obtenu avec la 2,4-DNPH est **jaune-orangé** : $B$ est un composé carbonylé. Avec la formule $C_3H_6O$, deux possibilités :
- l'aldéhyde $CH_3-CH_2-CHO$ : le propanal ;
- la cétone $CH_3-CO-CH_3$ : la propanone.

**2.** Le réactif de Schiff rosit : $B$ est un **aldéhyde**, c'est le propanal $CH_3-CH_2-CHO$.

**3.** Demi-équations : $CH_3-CH_2-CHO + H_2O \rightarrow CH_3-CH_2-COOH + 2H^+ + 2e^-$ (×3) et $Cr_2O_7^{2-} + 14H^+ + 6e^- \rightarrow 2Cr^{3+} + 7H_2O$.
$$3\,CH_3-CH_2-CHO + Cr_2O_7^{2-} + 8H^+ \rightarrow 3\,CH_3-CH_2-COOH + 2Cr^{3+} + 4H_2O$$
$C$ est l'acide propanoïque.

**4.1.** L'oxydation ménagée d'un alcool primaire donne un aldéhyde : $A$ est un **alcool primaire**, le propan-1-ol $CH_3-CH_2-CH_2OH$.

**4.2.** $C_3H_6 + H_2O \rightarrow C_3H_8O$ : l'hydratation du propène donne deux alcools, le propan-1-ol $CH_3-CH_2-CH_2OH$ et le propan-2-ol $CH_3-CH(OH)-CH_3$.
D'après la règle de Markovnikov, le groupe $OH$ se fixe de préférence sur le carbone le plus substitué : le propan-2-ol est majoritaire, l'alcool $A$ (propan-1-ol) est **minoritaire**.

**5.1.** Pour un acide fort, on aurait $pH = -\log C_A = 2$. Ici $pH = 3{,}45 > 2$ : l'acide $C$ est **faible**.

**5.2.** $C_2H_5COOH + H_2O \rightleftharpoons C_2H_5COO^- + H_3O^+$.
$[H_3O^+] = 10^{-3{,}45} \approx 3{,}55 \times 10^{-4}\ \text{mol/L}$ ; $[OH^-]$ est négligeable.
Électroneutralité : $[C_2H_5COO^-] = [H_3O^+] \approx 3{,}55 \times 10^{-4}\ \text{mol/L}$.
Conservation de la matière : $[C_2H_5COOH] = C_A - [C_2H_5COO^-] \approx 10^{-2} - 3{,}55 \times 10^{-4} = 9{,}645 \times 10^{-3}\ \text{mol/L}$.
$$pK_a = pH - \log\frac{[C_2H_5COO^-]}{[C_2H_5COOH]} = 3{,}45 + \log\frac{9{,}645 \times 10^{-3}}{3{,}55 \times 10^{-4}} \approx 4{,}88$$

**5.3.** La solution tampon a $pH = pK_a$ : $[C_2H_5COO^-] = [C_2H_5COOH]$, donc la soude ajoutée transforme la moitié de l'acide : $C_BV_B = \dfrac{C_AV_A}{2}$. Comme $C_A = C_B$, $V_A = 2V_B$.
Avec $V_A + V_B = 30\ \text{mL}$ : $V_B = 10\ \text{mL}$ et $V_A = 20\ \text{mL}$.
""", [AB], chapitre=ORG,
     note="Le corrigé officiel arrondit pKa à 4,9.")

_add("bac-d-2022-sc-pc-ex4",
     _bareme("bac-c-2022-sc-pc-ex5", (("**Exercice 5 (5 points)**", "**Exercice 4 (5,5 points)**"),
                                     ("et le compléter. (1,25 pt)", "et le compléter. (1,5 pt)"),
                                     ("au niveau $n = 3$. (0,5 pt)", "au niveau $n = 3$. (0,75 pt)"))),
     CORRECTIONS["bac-c-2022-sc-pc-ex5"]["correction"], [OPT], chapitre=PHOTO,
     note="Même exercice qu'en série C (session complémentaire 2022).")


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
    "bac-c-2022-sn-pc-ex1": [
        "close(Rational(3, 10)**2/Rational(2, 10)**2, Rational(9, 4))",
        "abs(N((Rational(35, 100) - Rational(175, 1000))/Rational(65, 10)) - 0.027) < 0.0005",
    ],
    "bac-c-2022-sn-pc-ex2": [
        "close(Rational(1, 100)*15/10, Rational(15, 1000))",
        "close(Rational(45, 100)/(Rational(15, 1000)*Rational(5, 10)), 60)",
        "close((60 - 46)/Rational(14), 1)",
        "abs(N(Rational(15, 1000)*10**Rational(33, 10) - 1) - 28.9) < 0.05",
        "abs(N(Rational(33, 10) + log(Rational(15, 1000)*10**Rational(33, 10) - 1, 10)) - 4.76) < 0.005",
        "close(84/(1 + Rational(3, 4)), 48)",
        "close(84 - 48, 36)",
    ],
    "bac-c-2022-sn-pc-ex3": [
        # énergie en 10^-3 J, avec pi^2 = 10
        "close((Rational(1, 2)*Rational(2, 10)*10/100 + Rational(1, 2)*5*Rational(3, 100)**2)*1000, Rational(1225, 100))",
        "close(sqrt(5/Rational(2, 10)), 5)",
        "close(sqrt(Rational(3, 100)**2 + Rational(1, 10)/25), Rational(7, 100))",
        "abs(N(acos(Rational(3, 7))) - 1.128) < 0.001",
        "close(sqrt(2*Rational(1225, 100000)/Rational(2, 10)), Rational(35, 100))",
        "close(sqrt(2*Rational(1225, 100000)/5), Rational(7, 100))",
        "close(2*(2*pi/(100*pi))*100, 4)",
        "close(cos(pi*12/4), -1)",
        "close(cos(100*pi*Rational(1, 7) + pi - 4*pi) + cos(100*pi*Rational(1, 7)), 0)",
    ],
    "bac-c-2022-sn-pc-ex4": [
        "close(3*Rational(1, 10)*Rational(4, 10), Rational(12, 100))",
        "close(Rational(5, 100)*10 + Rational(12, 100), Rational(62, 100))",
        "close((4 + 2)/Rational(10), Rational(6, 10))",
        "close(-2 - Rational(6, 10)*5, -5)",
        "close(4 + Rational(12, 10)*15, 22)",
        # flux en 10^-5 Wb, f.é.m. et courants en 10^-3
        "close(8*Rational(22, 10), Rational(176, 10))",
        "close(8*Rational(6, 10), Rational(48, 10))",
        "close(Rational(96, 10)/2, Rational(48, 10))",
    ],
    "bac-c-2022-sn-pc-ex5": [
        "close(20/Rational(5, 10), 40)",
        "close(20/Rational(16, 10), Rational(25, 2))",
        "abs(N(2*pi/(8*Rational(12, 10)*10**-3)) - 654.5) < 0.1",
        "abs(N(Rational(105, 2)/(2*pi/(8*Rational(12, 10)*10**-3))) - 0.0802) < 0.0005",
        "abs(N(Rational(105, 2)*sqrt(2)) - 74.2) < 0.05",
        "abs(N(100/(Rational(105, 2)*sqrt(2))) - 1.35) < 0.005",
        # capacité en 10^-5 F
        "abs(N(10**5/(Rational(105, 2)*2*pi/(8*Rational(12, 10)*10**-3))) - 2.91) < 0.01",
    ],
    "bac-d-2022-sn-pc-ex1": [
        "close(Rational(3, 10)**2/Rational(2, 10)**2, Rational(9, 4))",
        "close(Rational(3, 10)/Rational(5, 10), Rational(6, 10))",
        "abs(N((Rational(35, 100) - Rational(175, 1000))/Rational(65, 10)) - 0.027) < 0.0005",
    ],
    "bac-d-2022-sn-pc-ex2": [
        "abs(N(Rational(115, 100)*1000*Rational(37, 100)/Rational(365, 10)) - 11.66) < 0.005",
        "abs(N(10**(Rational(106, 10) - 14)/10**-2) - 0.0398) < 0.0001",
        "close(10**(9 - 14)/Rational(1, 100), Rational(1, 1000))",
        "abs(N(-log(10**-14*(1 - 10**Rational(-14, 10))/(10**-2*10**Rational(-28, 10)), 10)) - 9.2) < 0.05",
        "abs(N(-log(10**-14*(1 - Rational(1, 1000))/(10**-2*10**-6), 10)) - 6.0) < 0.01",
        "abs(N(Rational(15, 1000)*Rational(142, 10)/20*100) - 1.065) < 0.001",
    ],
    "bac-d-2022-sn-pc-ex3": [
        "close(sqrt(Rational(3, 100)**2 + Rational(1, 10)/25), Rational(7, 100))",
    ],
    "bac-d-2022-sn-pc-ex4": [
        # vitesses en 10^4 m/s
        "abs(N(sqrt(2*Rational(32, 10)*10**-19*1000/(200*Rational(167, 100)*10**-27))/10**4) - 4.38) < 0.005",
        "abs(N(sqrt(2*Rational(32, 10)*10**-19*1000/(202*Rational(167, 100)*10**-27))/10**4) - 4.36) < 0.005",
        "close(6*10**4/1, 60000)",
        # masses en 10^-26 kg
        "abs(N(Rational(16, 10)*Rational(22, 10)/6*10) - 5.87) < 0.005",
        "close(Rational(16, 10)*Rational(144, 100)/6*10, Rational(384, 100))",
        "close(Rational(16, 10)*Rational(12, 10)/6*10, Rational(32, 10))",
        "abs(N(Rational(5867, 1000)*10/Rational(167, 100)) - 35.1) < 0.05",
        "abs(N(Rational(384, 100)*10/Rational(167, 100)) - 23.0) < 0.05",
        "abs(N(Rational(32, 10)*10/Rational(167, 100)) - 19.2) < 0.05",
    ],
    "bac-d-2022-sc-pc-ex1": [
        "abs(N((60 - 15)/Rational(33)) - 1.36) < 0.005",
    ],
    "bac-d-2022-sc-pc-ex2": [
        "abs(N(10**Rational(-345, 100)*10**4) - 3.55) < 0.005",
        "abs(N(Rational(345, 100) + log((Rational(1, 100) - 10**Rational(-345, 100))/10**Rational(-345, 100), 10)) - 4.88) < 0.005",
        "close(30/Rational(3), 10)",
    ],
    "bac-d-2022-sc-pc-ex4": [
        "abs(N(Rational(136, 10) - Rational(136, 90)) - 12.09) < 0.005",
    ],
}
