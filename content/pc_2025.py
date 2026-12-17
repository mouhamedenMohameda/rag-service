"""Physique-chimie — sujets du Bac 2025 (séries C et D), exercice par exercice.

Sources : sujets et corrigés officiels servis par le site (PC_D_2025_sn_*,
PC_D_2025_sc_*, PC_C_2025_sn_*). Aucun sujet C 2025 de session complémentaire
n'est disponible.

Méthode (la même pour chaque sujet) :
- énoncé retranscrit depuis le PDF du sujet ; toute donnée lisible seulement sur
  une figure est écrite dans l'énoncé (« D'après la figure : … ») ;
- correction rédigée puis comparée, question par question, au corrigé officiel ;
- chaque application numérique refaite dans CHECKS (fin de fichier) ;
- tout écart avec le corrigé officiel, toute coquille ou hypothèse implicite du
  sujet est écrit dans ``note``, jamais corrigé en silence.

Numérotation : le QCM des sujets D compte comme exercice 1 (l'« Exercice 1 » du
sujet est donc ``-ex2``), comme dans pc_cinematique et pc_corriges_bacup.

Chargement (après simulation) :
    python scripts/load_enonces.py pc_2025 --apply
    python scripts/load_corrections.py pc_2025 --apply
"""

from pc_chapitres import AB, CH, CIN, GRAV, IND, LAP, MCU, NUC, OND, OPT, ORG, OSC, PHOTO, RLC  # noqa: E402,F401

ENONCES: dict[str, dict] = {}
CORRECTIONS: dict[str, dict] = {}


def _add(eid: str, enonce: str, correction: str, chapitres=None, note: str = "", chapitre: str = CH) -> None:
    note = ("Comparé au corrigé officiel, calculs vérifiés. " + note).strip()
    ENONCES[eid] = {"chapitre": chapitre, "chapitres": list(chapitres or []), "enonce": enonce.strip() + "\n",
                    "note": note, "replace_ocr": True}
    CORRECTIONS[eid] = {"enonce": enonce.strip() + "\n", "correction": correction.strip() + "\n", "note": note}


# ═══════════════════════════════ D 2025 — session normale ═════════════════════

_add("bac-d-2025-sn-pc-ex1", r"""
**QCM (2,5 points)**

Indiquer pour chaque numéro de question la ou les réponse(s) exacte(s).

**1.** L'expression du pH d'un acide fort de concentration $C$ est : (A) $pH = -\log C$ ; (B) $pH = \dfrac{1}{2}(pK_a - \log C)$ ; (C) $pH = -\ln C$.

**2.** La relation entre la vitesse molaire $V$, la vitesse volumique $V_v$ de réaction et la vitesse $V(P)$ de formation d'un produit $P$ de coefficient stœchiométrique $\alpha$ est : (A) $V(P) = \alpha \times V$ ; (B) $V = \dfrac{V(P)}{\alpha}$ ; (C) $V(P) = V + V_v$.

**3.** Un catalyseur : (A) accélère la réaction ; (B) apparaît dans l'équation bilan ; (C) n'a pas d'effet sur la vitesse de la réaction.

**4.** La célérité $C$ d'une onde progressive : (A) $C = \lambda \times a$ ; (B) $C = \lambda \times N$ ; (C) $C = \dfrac{x}{\theta}$.

**5.** Lors de l'effet photoélectrique, la vitesse d'arrivée des électrons à l'anode est : (A) $V_A = \sqrt{-\dfrac{2eU_0}{m}}$ ; (B) $V_A = \sqrt{\dfrac{2eU_{AC}}{m} + V_C^2}$ ; (C) $V_A = \sqrt{\dfrac{2e(U_{AC} - U_0)}{m}}$.
""", r"""
**1. Réponse A.** Un acide fort est totalement dissocié : $[H_3O^+] = C$, donc $pH = -\log C$. (La formule B est celle d'un acide faible peu dissocié ; C utilise le logarithme népérien, ce qui est faux.)

**2. Réponses A et B.** Par définition, $V(P) = \dfrac{dn(P)}{dt} = \alpha \dfrac{dx}{dt} = \alpha V$, ce qui s'écrit aussi $V = \dfrac{V(P)}{\alpha}$. La vitesse volumique est $V_v = \dfrac{V}{V_{sol}}$ : on ne l'additionne pas à $V$.

**3. Réponse A.** Un catalyseur accélère la réaction ; il est régénéré en fin de réaction et n'apparaît donc pas dans l'équation bilan.

**4. Réponses B et C.** La célérité est la distance parcourue par l'onde divisée par la durée du parcours : $C = \dfrac{x}{\theta}$. Sur une période $T$ l'onde parcourt $\lambda$, donc $C = \dfrac{\lambda}{T} = \lambda N$.

**5. Réponse B** (et C selon la convention de signe de $U_0$). Le théorème de l'énergie cinétique appliqué à un électron entre la cathode et l'anode donne $\dfrac{1}{2}mV_A^2 - \dfrac{1}{2}mV_C^2 = eU_{AC}$, d'où
$$V_A = \sqrt{\dfrac{2eU_{AC}}{m} + V_C^2}.$$
Si $U_0$ désigne la tension d'arrêt, négative ($\dfrac{1}{2}mV_C^2 = -eU_0$), on obtient aussi $V_A = \sqrt{\dfrac{2e(U_{AC} - U_0)}{m}}$ : la réponse C est alors juste. La réponse A donne la vitesse de sortie à la cathode, pas la vitesse d'arrivée à l'anode.
""", [AB, OND, PHOTO], chapitre=CIN,
     note="QCM numéroté exercice 1 dans la base. Q5 : le sujet écrit « à l'onde », coquille pour « à l'anode ». Le corrigé officiel accepte « B seul ou B et C ».")

_add("bac-d-2025-sn-pc-ex2", r"""
**Exercice 1 (4,5 points)**

On veut déterminer la formule d'un acide carboxylique $RCOOH$ et étudier sa réaction avec un alcool. Pour cela on prépare un mélange de $0{,}5\ \text{mol}$ de cet acide et $0{,}5\ \text{mol}$ d'un alcool pur de formule $C_3H_7OH$ avec quelques gouttes d'acide sulfurique très concentré. Le mélange est placé dans un bain-marie à la température de $100\ ^\circ\text{C}$. L'évolution de la réaction a permis de tracer la courbe $n_E = f(t)$ (quantité de matière du composé organique formé en fonction du temps).

D'après la figure : $n_E$ croît puis tend vers $0{,}3\ \text{mol}$, valeur pratiquement atteinte vers $t = 4\ \text{h}$ ; la tangente à la courbe à l'origine passe par le point ($1\ \text{h}$ ; $0{,}3\ \text{mol}$).

**1.** Quel est le nom de cette réaction ?

**2.** Quels sont les deux facteurs cinétiques utilisés dans cet exercice pour accélérer la réaction ?

**3.** Écrire l'équation de la réaction entre cet acide et cet alcool.

**4.** Déduire de la courbe :

**4.1.** Deux caractéristiques de cette réaction.

**4.2.** Le rendement $r$ de la réaction, la classe de l'alcool, sa formule semi-développée et son nom.

**4.3.** Calculer la vitesse maximale de formation du composé organique obtenu.

**5.** Trouver la formule et le nom de l'acide si les masses restantes de l'acide et de l'alcool sont égales. Déduire la formule semi-développée et le nom du composé organique obtenu lors de la réaction.

**6.** Citer une proposition pour améliorer le rendement de la réaction.

On donne : $C = 12\ \text{g/mol}$ ; $H = 1\ \text{g/mol}$ ; $O = 16\ \text{g/mol}$.
""", r"""
**1.** Un acide carboxylique réagit avec un alcool : c'est une **estérification**.

**2.** Les deux facteurs cinétiques sont **la température** (bain-marie à $100\ ^\circ\text{C}$) et **le catalyseur** (les gouttes d'acide sulfurique).

**3.** $$RCOOH + C_3H_7OH \rightleftarrows RCOOC_3H_7 + H_2O$$

**4.1.** La quantité d'ester n'évolue plus qu'au bout de plusieurs heures : la réaction est **lente**. Elle s'arrête à $n_E = 0{,}3\ \text{mol} < 0{,}5\ \text{mol}$ : la réaction est **limitée**.

**4.2.** Le mélange est équimolaire, donc
$$r = \dfrac{n_{E,\,f}}{n_0} = \dfrac{0{,}3}{0{,}5} = 0{,}6 = 60\ \%.$$
Pour un mélange équimolaire, un rendement de $60\ \%$ correspond à un **alcool secondaire** (environ $67\ \%$ pour un primaire, $5\ \%$ pour un tertiaire). Le seul alcool secondaire de formule $C_3H_7OH$ est
$$CH_3-CH(OH)-CH_3 : \textbf{propan-2-ol}.$$

**4.3.** La vitesse de formation de l'ester $V = \dfrac{dn_E}{dt}$ est le coefficient directeur de la tangente à la courbe ; elle décroît au cours du temps, elle est donc maximale à $t = 0$ :
$$V_{max} = \dfrac{0{,}3 - 0}{1 - 0} = 0{,}3\ \text{mol/h}.$$

**5.** Il reste $0{,}5 - 0{,}3 = 0{,}2\ \text{mol}$ d'acide et $0{,}2\ \text{mol}$ d'alcool. Les masses restantes sont égales et les quantités de matière aussi, donc les masses molaires sont égales :
$$M(\text{acide}) = M(C_3H_7OH) = 3 \times 12 + 8 \times 1 + 16 = 60\ \text{g/mol}.$$
L'acide s'écrit $C_nH_{2n+1}-COOH$, de masse molaire $14n + 46$ : $14n + 46 = 60$ donne $n = 1$.

L'acide est $CH_3-COOH$ : **acide éthanoïque**.

L'ester obtenu est $CH_3-COO-CH(CH_3)-CH_3$ : **éthanoate de 1-méthyléthyle** (éthanoate d'isopropyle).

**6.** Pour améliorer le rendement, on peut mettre l'un des réactifs en excès, éliminer l'un des produits (l'eau ou l'ester) au fur et à mesure de sa formation, ou remplacer l'acide par l'un de ses dérivés (anhydride d'acide ou chlorure d'acyle), ce qui rend la réaction totale.
""", [CIN], chapitre=ORG,
     note="Valeurs lues sur la figure : plateau à 0,3 mol, tangente à l'origine de pente 0,3 mol/h (valeur du corrigé officiel). Q5 : le corrigé officiel écrit l'acide CnH2nO2 (14n + 32 = 60, n = 2) ; on suit ici la convention R = CnH2n+1, qui donne le même acide.")

_add("bac-d-2025-sn-pc-ex3", r"""
**Exercice 2 (3 points)**

Un flacon contient une solution d'acide éthanoïque $CH_3-COOH$ de concentration molaire $C_a$ inconnue.

**1.** Pour déterminer la concentration de cet acide, un groupe d'élèves mesure son pH à $25\ ^\circ\text{C}$ et trouve $3{,}8$.

**1.1.** Écrire l'équation de dissolution de cet acide dans l'eau.

**1.2.** Écrire l'expression du taux d'avancement $\tau_f$ en fonction de $C_a$ et $[H_3O^+]$.

**1.3.** Déduire la concentration $C_a$ si $\tau_f = 1{,}58 \times 10^{-2}$.

**2.** Pour confirmer la valeur trouvée de $C_a$, le groupe d'élèves dose un volume $V_a = 18\ \text{cm}^3$ de cet acide par une solution de soude de concentration $C_b = 10^{-2}\ \text{mol/L}$. Il obtient la courbe $pH = f(V_b)$.

D'après la figure : le point d'équivalence est $E$ ($V_{bE} = 18\ \text{mL}$ ; $pH_E = 8$).

**2.1.** Déterminer les coordonnées du point d'équivalence $E$. Déduire la valeur de $C_a$.

**2.2.** Donner le tableau d'avancement $x$ de la réaction de dosage.

**3.** La mesure du pH du mélange donne $4{,}8$ lorsque le volume de base versé est $V_b = 9\ \text{mL}$.

**3.1.** Exprimer le rapport $\dfrac{[CH_3COO^-]}{[CH_3COOH]}$ en fonction du pH et du $pK_a$, puis le calculer pour ce mélange si $pK_a = 4{,}8$.

**3.2.** Exprimer le rapport précédent en fonction de $x$ puis en déduire la valeur de $x$.
""", r"""
**1.1.** $$CH_3COOH + H_2O \rightleftarrows CH_3COO^- + H_3O^+$$

**1.2.** Pour un volume $V$ de solution, $x_{max} = C_aV$ et $x_f = [H_3O^+]V$ (l'autoprotolyse de l'eau est négligée), donc
$$\tau_f = \dfrac{x_f}{x_{max}} = \dfrac{[H_3O^+]}{C_a}.$$

**1.3.** $[H_3O^+] = 10^{-pH} = 10^{-3{,}8} \approx 1{,}58 \times 10^{-4}\ \text{mol/L}$, donc
$$C_a = \dfrac{[H_3O^+]}{\tau_f} = \dfrac{1{,}58 \times 10^{-4}}{1{,}58 \times 10^{-2}} = 10^{-2}\ \text{mol/L}.$$

**2.1.** D'après la courbe, $E$ ($V_{bE} = 18\ \text{mL}$ ; $pH_E = 8$). Le pH à l'équivalence est supérieur à $7$, comme attendu pour le dosage d'un acide faible par une base forte.

À l'équivalence, les réactifs ont été mélangés dans les proportions stœchiométriques : $C_aV_a = C_bV_{bE}$, donc
$$C_a = \dfrac{C_bV_{bE}}{V_a} = \dfrac{10^{-2} \times 18}{18} = 10^{-2}\ \text{mol/L},$$
ce qui confirme la valeur trouvée en 1.3.

**2.2.** Réaction de dosage (totale) : $CH_3COOH + OH^- \longrightarrow CH_3COO^- + H_2O$.

| État | Avancement | $CH_3COOH$ | $OH^-$ | $CH_3COO^-$ | $H_2O$ |
|---|---|---|---|---|---|
| Initial | $0$ | $C_aV_a$ | $C_bV_b$ | $0$ | excès |
| Final ($V_b < V_{bE}$) | $x$ | $C_aV_a - x$ | $C_bV_b - x = 0$ | $x$ | excès |

Avant l'équivalence, l'ion $OH^-$ est le réactif limitant : $x = C_bV_b$.

**3.1.** $K_a = \dfrac{[H_3O^+][CH_3COO^-]}{[CH_3COOH]}$, donc $pH = pK_a + \log\dfrac{[CH_3COO^-]}{[CH_3COOH]}$, soit
$$\dfrac{[CH_3COO^-]}{[CH_3COOH]} = 10^{pH - pK_a} = 10^{4{,}8 - 4{,}8} = 1.$$

**3.2.** Les deux espèces sont dans le même volume, donc d'après le tableau
$$\dfrac{[CH_3COO^-]}{[CH_3COOH]} = \dfrac{x}{C_aV_a - x}.$$
Ce rapport vaut $1$, donc $x = \dfrac{C_aV_a}{2} = \dfrac{10^{-2} \times 18 \times 10^{-3}}{2} = 9 \times 10^{-5}\ \text{mol}$.

On vérifie : $x = C_bV_b = 10^{-2} \times 9 \times 10^{-3} = 9 \times 10^{-5}\ \text{mol}$. $V_b = 9\ \text{mL} = \dfrac{V_{bE}}{2}$ : c'est la demi-équivalence, où $pH = pK_a$.
""", [], chapitre=AB,
     note="La courbe du sujet est imprimée en noir et illisible : les coordonnées de E sont celles du corrigé officiel. Q3.2 : le corrigé officiel attribue les points à tous les candidats (question jugée ambiguë) ; la réponse donnée ici est celle du tableau d'avancement.")

_add("bac-d-2025-sn-pc-ex4", r"""
**Exercice 3 (4 points)**

Un solide ponctuel $S$ de masse $m = 500\ \text{g}$ glisse sur un trajet constitué d'un plan $AB$ de longueur $L = 2\ \text{m}$ incliné d'un angle $\alpha = 30^\circ$ par rapport à l'horizontale (fig. 1). Ce solide est tiré par une force $\vec{F}$ parallèle à $AB$ et subit une force de frottement opposée au déplacement et de valeur $f = 0{,}5\ \text{N}$.

On enregistre le mouvement de ce solide sur le plan $AB$ pendant des intervalles de temps successifs et égaux $\theta = 25\ \text{ms}$. Le document de la figure 2 représente une partie de cet enregistrement.

D'après la figure 2 : $M_0M_1 = 2{,}5\ \text{mm}$ ; $M_1M_2 = 5\ \text{mm}$ ; $M_2M_3 = 7{,}5\ \text{mm}$ ; $M_3M_4 = 10\ \text{mm}$ ; $M_4M_5 = 12{,}5\ \text{mm}$.

D'après la figure 1 : $A$ est le bas du plan, $B$ son sommet ; le repère $(B ; x ; y)$ a son origine en $B$, l'axe $Bx$ horizontal dans le sens du mouvement et l'axe $By$ vertical vers le haut ; $C$ est sur l'horizontale passant par $A$.

**1.** Montrer que les distances parcourues par le mobile forment une suite arithmétique, déduire la nature du mouvement de ce mobile et calculer son accélération.

**2.** Calculer l'intensité $F$ de la force motrice $\vec{F}$. On prendra $g = 10\ \text{m/s}^2$.

**3.** On prendra le plan horizontal passant par $A$ et $C$ comme plan de référence de l'énergie potentielle de pesanteur. En appliquant le théorème de l'énergie mécanique entre $A$ et $B$, montrer que la vitesse du solide au point $B$ est $V_B = 4\ \text{m/s}$.

**4.** En $B$ le solide $S$ quitte le plan avec la vitesse $\vec{V}_B$ et effectue alors un mouvement aérien pour tomber au point $C$.

**4.1.** Déterminer l'équation de la trajectoire du mouvement du solide $S$ dans le plan $(B ; x ; y)$.

**4.2.** Calculer les coordonnées du sommet $S$ de la trajectoire.

**4.3.** Calculer l'abscisse du point de chute $C$.
""", r"""
**1.** Les distances parcourues pendant des intervalles successifs de durée $\theta$ sont $2{,}5$ ; $5$ ; $7{,}5$ ; $10$ ; $12{,}5\ \text{mm}$. Chacune s'obtient en ajoutant $r = 2{,}5\ \text{mm}$ à la précédente : elles forment une **suite arithmétique de raison** $r = 2{,}5\ \text{mm}$.

La trajectoire est rectiligne et la raison est positive et constante : le mouvement est **rectiligne uniformément accéléré**, d'accélération
$$a = \dfrac{r}{\theta^2} = \dfrac{2{,}5 \times 10^{-3}}{(25 \times 10^{-3})^2} = 4\ \text{m/s}^2.$$

**2.** Système : le solide, dans le référentiel terrestre supposé galiléen. Forces : le poids $\vec{P}$, la réaction normale $\vec{R}$, la force motrice $\vec{F}$ et le frottement $\vec{f}$. La deuxième loi de Newton s'écrit $\vec{P} + \vec{R} + \vec{F} + \vec{f} = m\vec{a}$.

En projetant sur l'axe $AB$ orienté de $A$ vers $B$ : $F - f - mg\sin\alpha = ma$, donc
$$F = ma + mg\sin\alpha + f = 0{,}5 \times 4 + 0{,}5 \times 10 \times 0{,}5 + 0{,}5 = 5\ \text{N}.$$

**3.** Le solide part de $A$ sans vitesse initiale. Théorème de l'énergie mécanique : la variation de l'énergie mécanique est égale au travail des forces non conservatives ($\vec{R}$ ne travaille pas) :
$$E_m(B) - E_m(A) = W(\vec{F}) + W(\vec{f}) = (F - f)L.$$
Avec $E_m(A) = 0$ et $E_m(B) = \dfrac{1}{2}mV_B^2 + mgL\sin\alpha$ :
$$V_B = \sqrt{\dfrac{2(F - f)L}{m} - 2gL\sin\alpha} = \sqrt{\dfrac{2 \times 4{,}5 \times 2}{0{,}5} - 2 \times 10 \times 2 \times 0{,}5} = \sqrt{16} = 4\ \text{m/s}.$$

**4.1.** Après $B$, le solide n'est soumis qu'à son poids : $\vec{a} = \vec{g}$, soit $a_x = 0$ et $a_y = -g$.

Conditions initiales ($t = 0$ en $B$) : $x_0 = y_0 = 0$ ; $V_{0x} = V_B\cos\alpha$, $V_{0y} = V_B\sin\alpha$.

Équations horaires :
$$x = V_B\cos\alpha\ t \quad (1) \qquad y = -\dfrac{1}{2}gt^2 + V_B\sin\alpha\ t \quad (2)$$

D'après (1), $t = \dfrac{x}{V_B\cos\alpha}$ ; en reportant dans (2) :
$$y = -\dfrac{g}{2V_B^2\cos^2\alpha}x^2 + x\tan\alpha = -\dfrac{5}{12}x^2 + \dfrac{x}{\sqrt{3}} \approx -0{,}42x^2 + 0{,}58x\ \ (\text{SI}).$$

**4.2.** Au sommet, $\dfrac{dy}{dx} = 0$ : $-\dfrac{5}{6}x + \dfrac{1}{\sqrt{3}} = 0$, donc
$$x_S = \dfrac{V_B^2\sin 2\alpha}{2g} = \dfrac{16 \times \sin 60^\circ}{20} \approx 0{,}69\ \text{m}, \qquad y_S = \dfrac{V_B^2\sin^2\alpha}{2g} = \dfrac{16 \times 0{,}25}{20} = 0{,}2\ \text{m}.$$
**S (0,69 m ; 0,2 m).**

**4.3.** Le point $C$ est sur l'horizontale de $A$ : $y_C = -L\sin\alpha = -1\ \text{m}$. L'abscisse $x_C$ est la racine positive de
$$-\dfrac{5}{12}x^2 + \dfrac{x}{\sqrt{3}} + 1 = 0.$$
On trouve $x_C \approx 2{,}39\ \text{m}$ (avec les coefficients arrondis $-0{,}42x^2 + 0{,}58x + 1 = 0$, on trouve $2{,}38\ \text{m}$).
""", [MCU], chapitre=CH,
     note="Distances lues sur la figure 2 (valeurs du corrigé officiel). Q3 : le sujet ne dit pas que le solide part de A sans vitesse ; le corrigé officiel le suppose (VA = 0), c'est la seule façon d'obtenir VB = 4 m/s. Q4.3 : le corrigé officiel trouve 2,38 m avec des coefficients arrondis ; la valeur exacte est 2,39 m.")

_add("bac-d-2025-sn-pc-ex5", r"""
**Exercice 4 (6 points)**

*Données : on néglige l'effet du champ de pesanteur ; $e = 1{,}6 \times 10^{-19}\ \text{C}$ ; $V_0 = 10^{7}\ \text{m/s}$ ; masse de l'électron : $m = 9{,}1 \times 10^{-31}\ \text{kg}$ ; les directions de $\vec{V}_0$ et $\vec{V}_C$ font un angle de $\dfrac{\pi}{2}$ radian ; le repère $(O ; \vec{i}, \vec{j})$ est orthonormé.*

**1.** Le bismuth $^{210}_{83}\text{Bi}$ se désintègre en émettant un électron avec un rayonnement $\gamma$.

**1.1.** Écrire l'équation de cette désintégration. On donne : $_{82}\text{Pb}$ ; $_{84}\text{Po}$ ; $_{90}\text{Th}$ ; $_{92}\text{U}$. De quel type de radioactivité s'agit-il ?

**1.2.** Par un programme convenable on trace la courbe $\ln A = f(t)$, avec $A$ l'activité radioactive du nucléide à un instant $t$ quelconque. Définir l'activité radioactive $A$, puis exprimer $\ln A$ en fonction de l'activité initiale $A_0$, de la constante de désintégration $\lambda$ et de l'instant $t$.

D'après la figure 1 : $\ln A$ ($A$ en Bq) vaut $25$ à $t = 0$ et décroît linéairement ; la droite coupe l'axe des temps vers $t \approx 180$ jours (coefficient directeur $-0{,}14\ \text{j}^{-1}$).

**1.3.** Déduire de la courbe les valeurs de $\lambda$ et de $N_0$ (nombre de noyaux non désintégrés à $t = 0$) pour le bismuth $^{210}_{83}\text{Bi}$.

**2.** L'électron émis précédemment pénètre avec une vitesse $\vec{V}_0$, par le point $A$, dans une région ① où règne un champ magnétique uniforme $\vec{B}$ normal au plan $(O ; x, y)$ où s'effectue le mouvement, pour décrire un quart de cercle $\overset{\frown}{AC}$. L'électron quitte le champ magnétique au point $C$ avec une vitesse $\vec{V}_C$ pour pénétrer dans une zone ② où règne un champ électrostatique uniforme $\vec{E}$, pour en sortir au point $D$, tel que $OA = OC = OD = 20\ \text{cm}$ (voir la figure 2).

D'après la figure 2 : $A$ et $D$ sont sur l'axe $Ox$, de part et d'autre de $O$ ($A$ à gauche, $D$ à droite) ; $C$ est sur l'axe $Oy$ ; $\vec{V}_0$ est dirigée suivant $+\vec{j}$ en $A$ ; $\vec{V}_C$ est dirigée suivant $+\vec{i}$ en $C$ ; dans la zone ②, $\vec{E}$ est vertical, dirigé vers le haut.

**2.1.** Étude du mouvement dans la zone ①.

**2.1.1.** Préciser le sens du champ $\vec{B}$ et déterminer la nature du mouvement dans la zone ①.

**2.1.2.** Établir l'expression du rayon $r$ de la trajectoire. En déduire la valeur de l'intensité $B$.

**2.2.** Étude du mouvement dans la zone ②. On prend comme origine des dates ($t = 0$) l'instant de passage par le point $C$.

**2.2.1.** Établir les équations horaires du mouvement de l'électron. En déduire l'équation de sa trajectoire dans le repère $(O ; \vec{i}, \vec{j})$.

**2.2.2.** Calculer la valeur de l'intensité $E$ du champ électrique.
""", r"""
**1.1.** L'émission d'un électron est une désintégration $\beta^-$. Conservation du nombre de masse : $A = 210$ ; conservation du nombre de charge : $83 = Z - 1$, donc $Z = 84$ : le noyau fils est le polonium. Le rayonnement $\gamma$ accompagne la désexcitation du noyau fils :
$$^{210}_{83}\text{Bi} \longrightarrow\ ^{210}_{84}\text{Po} +\ ^{0}_{-1}e + \gamma\ (+\ \bar{\nu}).$$
Il s'agit de la **radioactivité** $\beta^-$.

**1.2.** L'activité $A$ est le nombre de désintégrations par unité de temps : $A = -\dfrac{dN}{dt} = \lambda N$ (en becquerels). Avec $N = N_0e^{-\lambda t}$ :
$$A = A_0e^{-\lambda t} \quad \text{donc} \quad \ln A = \ln A_0 - \lambda t.$$

**1.3.** La courbe est une droite de coefficient directeur $-\lambda$ :
$$\lambda \approx 0{,}14\ \text{j}^{-1} = \dfrac{0{,}14}{86\,400} \approx 1{,}62 \times 10^{-6}\ \text{s}^{-1}.$$
L'ordonnée à l'origine donne $\ln A_0 = 25$, donc $A_0 = e^{25} \approx 7{,}2 \times 10^{10}\ \text{Bq}$, et
$$N_0 = \dfrac{A_0}{\lambda} = \dfrac{e^{25}}{1{,}62 \times 10^{-6}} \approx 4{,}44 \times 10^{16}\ \text{noyaux}.$$

**2.1.1.** L'électron est soumis à la force de Lorentz $\vec{F} = q\vec{V} \wedge \vec{B}$ avec $q = -e$ (le poids est négligé). Pour décrire le quart de cercle de centre $O$, la force doit être dirigée vers $O$ : en $A$, $\vec{V}_0 = V_0\vec{j}$ et $\vec{F}$ doit être suivant $+\vec{i}$. Comme $q < 0$, $\vec{V}_0 \wedge \vec{B}$ doit être suivant $-\vec{i}$, ce qui impose $\vec{B}$ **perpendiculaire au plan, entrant** (dirigé vers l'arrière de la figure).

Nature du mouvement : $\vec{F}$ est perpendiculaire à $\vec{V}$, elle ne travaille pas. Sur la tangente, $ma_t = 0$, donc $\dfrac{dV}{dt} = 0$ : la vitesse garde la valeur $V_0$. La trajectoire étant circulaire, le mouvement est **circulaire uniforme**.

**2.1.2.** Projection de la deuxième loi de Newton sur la normale : $|q|V_0B = m\dfrac{V_0^2}{r}$, donc
$$r = \dfrac{mV_0}{eB}.$$
Ici $r = OA = 0{,}2\ \text{m}$ :
$$B = \dfrac{mV_0}{er} = \dfrac{9{,}1 \times 10^{-31} \times 10^{7}}{1{,}6 \times 10^{-19} \times 0{,}2} \approx 2{,}84 \times 10^{-4}\ \text{T}.$$

**2.2.1.** En $C$ ($t = 0$) : $x_C = 0$, $y_C = OC = r$ ; $V_{Cx} = V_C = V_0$ (le mouvement dans la zone ① est uniforme), $V_{Cy} = 0$.

La seule force est $\vec{F} = -e\vec{E}$, dirigée vers le bas puisque $\vec{E}$ est dirigé vers le haut : $a_x = 0$, $a_y = -\dfrac{eE}{m}$.

$$V_x = V_0, \quad V_y = -\dfrac{eE}{m}t \qquad\text{et}\qquad x = V_0t, \quad y = -\dfrac{eE}{2m}t^2 + r.$$
En éliminant $t = \dfrac{x}{V_0}$ :
$$y = -\dfrac{eE}{2mV_0^2}x^2 + r.$$

**2.2.2.** L'électron sort en $D$ : $x_D = OD = r$ et $y_D = 0$, donc $0 = -\dfrac{eE}{2mV_0^2}r^2 + r$, soit
$$E = \dfrac{2mV_0^2}{er} = \dfrac{2 \times 9{,}1 \times 10^{-31} \times 10^{14}}{1{,}6 \times 10^{-19} \times 0{,}2} \approx 5{,}69 \times 10^{3}\ \text{V/m}.$$
""", [NUC], chapitre=MCU,
     note="Valeurs de la figure 1 (ln A0 = 25, pente −0,14 j⁻¹) et sens des vecteurs de la figure 2 lus sur le sujet ; ce sont aussi ceux du corrigé officiel (λ ≈ 0,14 j⁻¹, B entrant, B ≈ 2,84·10⁻⁴ T, E = 5687,5 V/m). Le corrigé officiel arrondit N0 à 4,45·10¹⁶ ; le calcul donne 4,44·10¹⁶.")


# ═══════════════════════════════ D 2025 — session complémentaire ══════════════

_add("bac-d-2025-sc-pc-ex1", r"""
**QCM (2,25 points)**

Indiquer pour chaque numéro de question la ou les réponse(s) exacte(s).

**1.** (0,5 pt) Le taux d'avancement final $\tau_f$ : (A) $\tau_f = \dfrac{x_f}{x_m}$ ; (B) $\tau_f = \dfrac{x_m}{x_f}$ ; (C) $\tau_f = x_f \times x_m$.

**2.** (0,25 pt) Le temps de demi-réaction $t_{1/2}$ est : (A) l'abscisse du point d'ordonnée $x = \dfrac{x_m}{2}$ ; (B) l'instant où la moitié de la quantité initiale du réactif limitant disparaît ; (C) l'instant où la quantité initiale du réactif limitant disparaît totalement.

**3.** (0,5 pt) Si le déphasage entre les élongations de deux points est $\Delta\varphi = 2k\pi$ : (A) ces points vibrent en phase ; (B) ces points vibrent en opposition de phase ; (C) ces points vibrent en quadrature de phase.

**4.** (0,5 pt) La série de Balmer correspond au retour de l'électron vers : (A) le niveau d'énergie n° 1 ; (B) le niveau d'énergie n° 2 ; (C) le niveau d'énergie n° 3.

**5.** (0,5 pt) Le défaut de masse est : (A) $\Delta m = E_l/A$ ; (B) $\Delta m = E_l/C^2$ ; (C) $\Delta m = Zm_p + (A-Z)m_n - m_{noyau}$.
""", r"""
**1. Réponse A.** Par définition $\tau_f = \dfrac{x_f}{x_m}$ (avancement final sur avancement maximal), donc $0 \le \tau_f \le 1$.

**2. Réponses A et B.** $t_{1/2}$ est la durée au bout de laquelle l'avancement atteint la moitié de sa valeur finale. Pour une réaction totale ($x_f = x_m$), c'est l'abscisse du point d'ordonnée $\dfrac{x_m}{2}$, et c'est aussi l'instant où la moitié du réactif limitant a disparu. La réponse C est fausse : le réactif limitant ne disparaît totalement qu'en fin de réaction.

**3. Réponse A.** Un déphasage multiple de $2\pi$ signifie que les deux points ont à chaque instant la même élongation : ils vibrent en phase.

**4. Réponse B.** La série de Balmer regroupe les transitions des niveaux $n > 2$ vers le niveau $n = 2$ (série de Lyman : vers $n = 1$ ; série de Paschen : vers $n = 3$).

**5. Réponses B et C.** Le défaut de masse est l'écart entre la masse des nucléons séparés et celle du noyau : $\Delta m = Zm_p + (A-Z)m_n - m_{noyau}$. L'énergie de liaison vaut $E_l = \Delta m\, C^2$, d'où $\Delta m = \dfrac{E_l}{C^2}$. La réponse A donne l'énergie de liaison par nucléon $\dfrac{E_l}{A}$, qui est une énergie et non une masse.
""", [OND, PHOTO, NUC],
     note="Q2 : le corrigé officiel retient A et B ; A n'est exacte que pour une réaction totale ($x_f = x_m$), ce qu'on précise dans la correction.",
     chapitre=CIN)

_add("bac-d-2025-sc-pc-ex2", r"""
**Exercice 1 (5 points)**

On dispose d'un alcool A et d'un acide carboxylique C.

**1.** L'alcool A, à chaîne linéaire, est saturé et de masse molaire $74\ \text{g/mol}$.

**1.1.** Quelle est la formule brute de cet alcool A ? Donner les formules semi-développées de tous les alcools de même formule brute que A. (1,25 pt)

**1.2.** L'oxydation ménagée de l'alcool A par une solution de permanganate de potassium donne un composé organique B qui réagit avec la DNPH et ne réagit pas avec le réactif de Tollens. Quel est le nom de cet alcool A ? Quelle est la fonction de B et sa formule semi-développée ? (0,75 pt)

**2.** On réalise un mélange équimolaire entre l'alcool A et l'acide carboxylique C pour obtenir un composé organique D de formule brute $C_5H_{10}O_2$.

**2.1.** Déduire les formules semi-développées et les noms de l'acide C et du composé D. (1 pt)

**2.2.** Choisir la valeur de la constante d'équilibre K de cette réaction parmi les valeurs suivantes : $K = 4$ ; $K = 2{,}25$ ; $K = 10^{-2}$. Justifier. (0,5 pt)

**3.** On fait réagir l'acide C avec une amine E pour obtenir un composé organique F de formule $C_3H_7ON$.

**3.1.** Donner les formules semi-développées de tous les isomères de E. Préciser leur classe. (0,75 pt)

**3.2.** Préciser la fonction de F, sa formule semi-développée et son nom si l'amine est secondaire. (0,75 pt)
""", r"""
**1.1.** Un alcool saturé a pour formule $C_nH_{2n+1}OH$, de masse molaire $M = 14n + 18$.
$14n + 18 = 74 \Rightarrow n = 4$ : A est $C_4H_9OH$ (soit $C_4H_{10}O$).
Alcools de formule $C_4H_{10}O$ :
- $CH_3-CH_2-CH_2-CH_2OH$ : butan-1-ol (primaire) ;
- $CH_3-CH(OH)-CH_2-CH_3$ : butan-2-ol (secondaire) ;
- $(CH_3)_2CH-CH_2OH$ : 2-méthylpropan-1-ol (primaire) ;
- $(CH_3)_3C-OH$ : 2-méthylpropan-2-ol (tertiaire).

**1.2.** B réagit avec la DNPH : c'est un composé carbonylé. Il ne réagit pas avec le réactif de Tollens : ce n'est pas un aldéhyde. B est donc une **cétone**, et A est un alcool secondaire à chaîne linéaire : A est le **butan-2-ol**.
B : $CH_3-CO-CH_2-CH_3$ (butanone).

**2.1.** La réaction alcool + acide donne un ester et de l'eau : $C + A \rightleftharpoons D + H_2O$. D ($C_5H_{10}O_2$) contient 4 atomes de carbone venant de A, donc l'acide C n'en apporte qu'un :
- C : $HCOOH$, **acide méthanoïque** ;
- D : $HCOO-CH(CH_3)-CH_2-CH_3$, **méthanoate de 1-méthylpropyle**.

**2.2.** A est un alcool secondaire : à partir d'un mélange équimolaire, le rendement de l'estérification est d'environ $60\ \%$. À l'équilibre, ester et eau valent $0{,}6\,n_0$, acide et alcool $0{,}4\,n_0$ :
$K = \dfrac{(0{,}6)^2}{(0{,}4)^2} = 2{,}25$.
($K = 4$ correspond à un alcool primaire, rendement $67\ \%$ ; $K = 10^{-2}$ est la constante de l'hydrolyse, pas de l'estérification.)

**3.1.** L'acide réagit avec l'amine pour donner un amide et de l'eau : $C_3H_7ON + H_2O - CH_2O_2$ donne pour E la formule $C_2H_7N$. Isomères :
- $CH_3-CH_2-NH_2$ : éthanamine, amine **primaire** ;
- $CH_3-NH-CH_3$ : N-méthylméthanamine, amine **secondaire**.

**3.2.** F est un **amide**. Avec l'amine secondaire :
$HCOOH + CH_3-NH-CH_3 \rightarrow H-CO-N(CH_3)_2 + H_2O$.
F : $H-CO-N(CH_3)_2$, **N,N-diméthylméthanamide**.
""", [], note="Le sujet dit A « à chaîne linéaire » puis demande tous les isomères : on les donne tous, A étant identifié en 1.2. En 2.2, le choix de K suit le corrigé officiel (alcool secondaire, rendement 60 %).",
     chapitre=ORG)

_add("bac-d-2025-sc-pc-ex3", r"""
**Exercice 2 (3,25 points)**

On donne : $E^0(I_2/I^-) = 0{,}54\ \text{V}$, $E^0(S_2O_8^{2-}/SO_4^{2-}) = 2\ \text{V}$ et $E^0(S_4O_6^{2-}/S_2O_3^{2-}) = 0{,}08\ \text{V}$.

On prépare une solution S en mélangeant un volume $V_1 = 100\ \text{mL}$ de peroxodisulfate de sodium $(2Na^+ + S_2O_8^{2-})$ de concentration $C_1$ avec un volume $V_2 = 100\ \text{mL}$ d'une solution d'iodure de potassium $(K^+ + I^-)$ de concentration molaire $C_2 = 10^{-1}\ \text{mol/L}$.

**1.1.** Écrire l'équation bilan de cette réaction d'oxydo-réduction à partir des demi-équations. (0,5 pt)

**1.2.** Réaliser le tableau d'avancement de la réaction. (0,25 pt)

**2.** On divise la solution entre plusieurs tubes à essai identiques contenant chacun un volume $V = 20\ \text{mL}$. À l'instant $t = 5\ \text{min}$, on ajoute au premier tube de l'eau glacée et on dose le diiode formé par le thiosulfate d'ammonium $(2NH_4^+ + S_2O_3^{2-})$ de concentration $C = 1\ \text{mol/L}$. On répète l'expérience toutes les 5 minutes.

**2.1.** Pourquoi ajoute-t-on de l'eau glacée à chaque tube avant le dosage ? (0,25 pt)

**2.2.** Écrire l'équation de la réaction du dosage. (0,25 pt)

**2.3.** Trouver l'expression de la concentration du diiode à un instant $t$ en fonction de la concentration $C$, du volume $V_E$ de thiosulfate de sodium à l'équivalence et du volume $V$. (0,5 pt)

**3.** L'étude de l'avancement $x$ (dans la solution S) a permis de tracer la courbe $x = f(t)$. D'après la courbe : l'avancement atteint un palier $x_f = 4{,}4\ \text{mmol}$ ; la tangente à la courbe à $t = 10\ \text{min}$ passe par les points $(0\ ;\ 2{,}8\ \text{mmol})$ et $(20\ \text{min}\ ;\ 4{,}8\ \text{mmol})$. Déduire :

**3.1.** L'avancement final. Quel est alors le réactif limitant ? (0,5 pt)

**3.2.** La valeur de $C_1$ et la concentration $[I_2]_f$ à la fin de la réaction. (0,5 pt)

**3.3.** Calculer la vitesse volumique de la réaction à l'instant $t = 10\ \text{min}$ et déduire la vitesse de disparition de l'ion iodure à la même date. (0,5 pt)
""", r"""
**1.1.** $S_2O_8^{2-}$ ($E^0 = 2\ \text{V}$) est l'oxydant le plus fort, il oxyde $I^-$ ($E^0 = 0{,}54\ \text{V}$) :
- $2I^- \rightarrow I_2 + 2e^-$ ;
- $S_2O_8^{2-} + 2e^- \rightarrow 2SO_4^{2-}$.

Bilan : $S_2O_8^{2-} + 2I^- \rightarrow 2SO_4^{2-} + I_2$.

**1.2.** Avec $n_1 = C_1V_1$ et $n_2 = C_2V_2 = 10^{-2}\ \text{mol}$ :

| | $S_2O_8^{2-}$ | $2I^-$ | $2SO_4^{2-}$ | $I_2$ |
|---|---|---|---|---|
| état initial | $C_1V_1$ | $10^{-2}$ | 0 | 0 |
| en cours ($x$) | $C_1V_1 - x$ | $10^{-2} - 2x$ | $2x$ | $x$ |
| état final | $C_1V_1 - x_f$ | $10^{-2} - 2x_f$ | $2x_f$ | $x_f$ |

**2.1.** L'eau glacée refroidit et dilue le mélange : la réaction est pratiquement stoppée (trempe), et le diiode dosé est bien celui présent à l'instant $t$.

**2.2.** $I_2 + 2S_2O_3^{2-} \rightarrow 2I^- + S_4O_6^{2-}$.

**2.3.** À l'équivalence, $n(I_2) = \dfrac{n(S_2O_3^{2-})}{2} = \dfrac{C\,V_E}{2}$, d'où $[I_2] = \dfrac{C\,V_E}{2V}$.

**3.1.** Le palier donne $x_f = 4{,}4\ \text{mmol}$.
Si $I^-$ était limitant, on aurait $x_f = \dfrac{10^{-2}}{2} = 5\ \text{mmol}$ ; or $10 - 2 \times 4{,}4 = 1{,}2\ \text{mmol} \neq 0$ : il reste des ions iodure. Le réactif limitant est donc $S_2O_8^{2-}$, et $C_1V_1 - x_f = 0$.

**3.2.** $C_1 = \dfrac{x_f}{V_1} = \dfrac{4{,}4 \times 10^{-3}}{0{,}1} = 4{,}4 \times 10^{-2}\ \text{mol/L}$.
$[I_2]_f = \dfrac{x_f}{V_1 + V_2} = \dfrac{4{,}4 \times 10^{-3}}{0{,}2} = 2{,}2 \times 10^{-2}\ \text{mol/L}$.

**3.3.** La pente de la tangente à $t = 10\ \text{min}$ vaut $\dfrac{dx}{dt} = \dfrac{(4{,}8 - 2{,}8) \times 10^{-3}}{20} = 10^{-4}\ \text{mol/min}$.
Vitesse volumique : $v = \dfrac{1}{V_1 + V_2}\dfrac{dx}{dt} = \dfrac{10^{-4}}{0{,}2} = 5 \times 10^{-4}\ \text{mol}\cdot\text{L}^{-1}\cdot\text{min}^{-1}$.
Le coefficient de $I^-$ est 2 : $v_{dis}(I^-) = 2v = 10^{-3}\ \text{mol}\cdot\text{L}^{-1}\cdot\text{min}^{-1}$.
""", [], note="Les valeurs lues sur la courbe (palier 4,4 mmol, points de la tangente) sont celles du corrigé officiel, la figure du PDF étant peu lisible ; on les a écrites dans l'énoncé. Le sujet parle de thiosulfate d'ammonium puis de thiosulfate de sodium : sans effet sur la réponse. L'avancement est rapporté à toute la solution S (200 mL), comme dans le corrigé.",
     chapitre=CIN)

_add("bac-d-2025-sc-pc-ex4", r"""
**Exercice 3 (5 points)**

Les deux questions sont indépendantes et on prendra $g = 10\ \text{m/s}^2$ et $\pi^2 \approx 10$.

Un pendule élastique est constitué d'un solide S de masse $m$ et d'un ressort élastique à spires non jointives de longueur à vide $l_0$ et de constante de raideur $K = 50\ \text{N/m}$, suspendu verticalement.

**1.** On étudie le mouvement du centre d'inertie G dans un repère $(O, \vec{i})$, $\vec{i}$ vertical vers le bas. À l'équilibre G coïncide avec l'origine O.

**1.1.** Exprimer la longueur $l_e$ du ressort à l'équilibre en fonction de $m$, $g$, $K$ et $l_0$. (0,5 pt)

**1.2.** On écarte le solide de sa position d'équilibre pour commencer à osciller. L'origine des temps est prise au passage par la position d'équilibre. La courbe de la figure 2 donne l'évolution de l'abscisse $x$ du centre d'inertie G en fonction du temps. D'après la figure 2 : la courbe est sinusoïdale, d'amplitude $6\ \text{cm}$ ; à $t = 0$, $x = 0$ et $x$ commence par diminuer ; la durée indiquée $\dfrac{\pi}{20}\ \text{s}$ correspond à une demi-période.

**1.2.1.** Déterminer la nature du mouvement et écrire son équation horaire à partir de la courbe (fig. 2). (1,5 pt)

**1.2.2.** Donner l'expression de la période en fonction de $K$ et $m$. Déduire la valeur de $m$. (0,5 pt)

**2.** On enlève le solide S et on suspend au ressort précédent un cadre en cuivre carré EFHG de côté $a = 5\ \text{cm}$, de masse totale $M = 50\ \text{g}$ et formé de $N = 1000$ spires (E et F en haut, G et H en bas).

**2.1.** Ce cadre, traversé par un courant constant d'intensité $I = 1\ \text{A}$ circulant de E vers F vers H, est en partie immergé dans un champ magnétique $\vec{B}$ horizontal, perpendiculaire au plan du cadre et dirigé vers l'arrière de la figure, de valeur $B = 0{,}1\ \text{T}$ : seul le côté inférieur GH est dans le champ (figure 3). Donner l'expression de l'allongement $\Delta l$ du ressort à l'équilibre en fonction de $M$, $g$, $N$, $a$, $K$, $B$ et $I$. Calculer la valeur de cet allongement. (1 pt)

**2.2.** On supprime le courant dans le cadre et on l'immerge complètement dans le champ $\vec{B}$ dont l'intensité varie comme l'indique la figure 4. On néglige toute force d'origine électromagnétique, le cadre restant alors en équilibre. D'après la figure 4 : $B$ décroît linéairement de $1{,}2\ \text{mT}$ à $0$ entre $t = 0$ et $t = 6\ \text{ms}$, reste nul jusqu'à $t = 12\ \text{ms}$, puis croît linéairement de $0$ à $1{,}2\ \text{mT}$ entre $t = 12\ \text{ms}$ et $t = 15\ \text{ms}$.

**2.2.1.** Exprimer le flux magnétique en fonction de $B$, $a$ et $N$ si le sens positif choisi est le sens de rotation des aiguilles d'une montre. (0,5 pt)

**2.2.2.** Exprimer l'intensité $B$ en fonction du temps dans les différents intervalles de temps puis déduire les valeurs de la f.é.m. induite dans ces intervalles. (1 pt)
""", r"""
**1.1.** À l'équilibre : $\vec{P} + \vec{T} = \vec{0}$, soit $K(l_e - l_0) = mg$, d'où $l_e = l_0 + \dfrac{mg}{K}$.

**1.2.1.** La courbe $x(t)$ est une sinusoïde : le mouvement de G est **rectiligne sinusoïdal**, $x = X_m\cos(\omega t + \varphi)$.
- Amplitude : $X_m = 6\ \text{cm} = 6 \times 10^{-2}\ \text{m}$.
- Période : $\dfrac{T}{2} = \dfrac{\pi}{20}\ \text{s}$, donc $T = \dfrac{\pi}{10}\ \text{s}$ et $\omega = \dfrac{2\pi}{T} = 20\ \text{rad/s}$.
- Phase : à $t = 0$, $x = 0$ donc $\cos\varphi = 0$ ; $x$ diminue, donc $v(0) = -X_m\omega\sin\varphi < 0$, $\sin\varphi > 0$ : $\varphi = \dfrac{\pi}{2}$.

$x(t) = 6 \times 10^{-2}\cos\left(20t + \dfrac{\pi}{2}\right)$ (m).

**1.2.2.** $T = 2\pi\sqrt{\dfrac{m}{K}}$, d'où $m = \dfrac{K\,T^2}{4\pi^2} = \dfrac{50 \times \pi^2/100}{4\pi^2} = \dfrac{50}{400} = 0{,}125\ \text{kg}$.

**2.1.** Le courant parcourt GH de H vers G. Les forces de Laplace sur les parties des côtés verticaux plongées dans le champ sont opposées et se compensent. Sur les $N$ brins du côté GH : $\vec{F} = N I\,\vec{HG} \wedge \vec{B}$, de valeur $F = NIaB$ ; avec le courant de H vers G et $\vec{B}$ vers l'arrière, $\vec{F}$ est **verticale vers le bas**.
Équilibre du cadre : $K\Delta l = Mg + NIaB$, d'où
$\Delta l = \dfrac{Mg + NIaB}{K} = \dfrac{0{,}05 \times 10 + 1000 \times 1 \times 0{,}05 \times 0{,}1}{50} = \dfrac{0{,}5 + 5}{50} = 0{,}11\ \text{m} = 11\ \text{cm}$.

**2.2.1.** Avec le sens positif des aiguilles d'une montre, la normale $\vec{n}$ au cadre est dirigée vers l'arrière de la figure, dans le sens de $\vec{B}$ : $\Phi = N\,B\,a^2$.

**2.2.2.** $e = -\dfrac{d\Phi}{dt} = -N a^2\dfrac{dB}{dt}$, avec $N a^2 = 1000 \times (0{,}05)^2 = 2{,}5\ \text{m}^2$ ($t$ en s, $B$ en T) :
- $0 \le t \le 6\ \text{ms}$ : $B = -0{,}2\,t + 1{,}2 \times 10^{-3}$ ; $\dfrac{dB}{dt} = -0{,}2\ \text{T/s}$ ; $e_1 = -2{,}5 \times (-0{,}2) = 0{,}5\ \text{V}$.
- $6 \le t \le 12\ \text{ms}$ : $B = 0$ ; $e_2 = 0$.
- $12 \le t \le 15\ \text{ms}$ : $B = 0{,}4\,t - 4{,}8 \times 10^{-3}$ ; $\dfrac{dB}{dt} = 0{,}4\ \text{T/s}$ ; $e_3 = -2{,}5 \times 0{,}4 = -1\ \text{V}$.
""", [LAP, IND], note="Lectures des figures 2, 3 et 4 (demi-période π/20 s, amplitude 6 cm, sens de B vers l'arrière, valeurs de B) faites avec le corrigé officiel et écrites dans l'énoncé.",
     chapitre=OSC)

_add("bac-d-2025-sc-pc-ex5", r"""
**Exercice 4 (4,5 points)**

Les deux questions sont indépendantes.

**1.** Un dispositif des fentes de Young permettant de produire des interférences lumineuses comprend deux fentes $S_1$ et $S_2$ fines distantes de $a = 1{,}2\ \text{mm}$. Elles sont éclairées par une lumière monochromatique de longueur d'onde $\lambda = 0{,}6\ \mu\text{m}$ émise par la même source lumineuse S. On observe un système de franges sur un écran E placé à la distance $D = 1\ \text{m}$ du plan des fentes. La position M du milieu d'une frange est repérée par $x$.

**1.1.** Lequel des deux caractères ondulatoire ou corpusculaire de la lumière est mis en jeu ? (0,25 pt)

**1.2.** La différence de marche étant $\delta = \dfrac{ax}{D}$ :

**1.2.1.** Établir l'expression de $x$ en fonction de $\lambda$, $D$, $a$ et $k$ pour que M soit le milieu d'une frange brillante, avec $k$ un entier relatif. Exprimer l'interfrange $i$ et calculer sa valeur. (1 pt)

**1.2.2.** Soit un point M de la zone d'interférence tel que $x = 1{,}75\ \text{mm}$. Préciser la nature de cette frange. (0,5 pt)

**2.** Une cellule photoélectrique à vide comporte une surface métallique C au césium éclairée par une lumière monochromatique de longueur d'onde $\lambda = 0{,}567\ \mu\text{m}$. La puissance rayonnante reçue par C est $P = 1{,}9 \times 10^{-4}\ \text{W}$.

Cette cellule fait partie d'un circuit électrique pouvant être représenté par les schémas de la fig. 1 ou de la fig. 2 (le générateur y est branché avec des polarités opposées). La caractéristique $I = f(U_{AC})$ de cette cellule correspond au diagramme de la fig. 3. D'après la fig. 3 : $I = 0$ pour $U_{AC} \le -0{,}3\ \text{V}$ ; $I$ croît ensuite et passe par le point N à $U_{AC} = 0$ ; à partir d'une certaine tension positive, $I$ reste constant à $13\ \mu\text{A}$ (partie horizontale jusqu'au point K).

**2.1.** Lequel des deux schémas permet de tracer la partie NK de la courbe ? (0,25 pt)

**2.2.** À partir d'une certaine valeur de la tension $U_{AC}$, l'intensité du courant reste constante et correspond à $I_S = 13\ \mu\text{A}$. Nommer ce courant. (0,5 pt)

**2.3.** L'électron est-il émis par la plaque C avec une énergie cinétique ? Justifier la réponse à partir d'une analyse du diagramme de la courbe. Si la réponse est positive, calculer la valeur de $E_C$. (1 pt)

**2.4.** Établir l'expression du rendement quantique $\rho = \dfrac{\text{nombre d'électrons émis par C}}{\text{nombre de photons reçus par C}}$ de la cellule en fonction de $I_S$, $h$, $c$, $e$, $P$ et $\lambda$. Calculer $\rho$. On donne : $h = 6{,}62 \times 10^{-34}\ \text{J}\cdot\text{s}$ ; $c = 3 \times 10^8\ \text{m/s}$ ; $e = 1{,}6 \times 10^{-19}\ \text{C}$. (1 pt)
""", r"""
**1.1.** Les interférences mettent en jeu le caractère **ondulatoire** de la lumière.

**1.2.1.** M est le milieu d'une frange brillante si $\delta = k\lambda$ : $\dfrac{ax}{D} = k\lambda$, d'où $x = \dfrac{k\lambda D}{a}$, $k \in \mathbb{Z}$.
L'interfrange est la distance entre deux franges brillantes consécutives : $i = x_{k+1} - x_k = \dfrac{\lambda D}{a} = \dfrac{0{,}6 \times 10^{-6} \times 1}{1{,}2 \times 10^{-3}} = 5 \times 10^{-4}\ \text{m} = 0{,}5\ \text{mm}$.

**1.2.2.** $\dfrac{x}{i} = \dfrac{1{,}75}{0{,}5} = 3{,}5 = 3 + \dfrac{1}{2}$ : $x = \left(k + \dfrac{1}{2}\right)i$ avec $k = 3$. M est le milieu d'une **frange sombre**.

**2.1.** Sur la partie NK, $U_{AC} \ge 0$ : l'anode A doit être portée à un potentiel supérieur à celui de la cathode C. C'est le schéma de la **fig. 2**.

**2.2.** C'est le **courant de saturation** : tous les électrons émis par C sont captés par l'anode.

**2.3.** **Oui.** Pour $-0{,}3\ \text{V} < U_{AC} < 0$, le champ entre A et C freine les électrons, et pourtant $I \neq 0$ : des électrons atteignent l'anode, ils quittent donc C avec une énergie cinétique. Le courant s'annule pour $U_{AC} = U_0 = -0{,}3\ \text{V}$ (tension d'arrêt) : les électrons les plus rapides sont juste arrêtés.
Théorème de l'énergie cinétique entre C et A : $0 - E_C = -e\,U_{CA} = e\,U_0$, donc $E_C = -e\,U_0 = 1{,}6 \times 10^{-19} \times 0{,}3 = 4{,}8 \times 10^{-20}\ \text{J}$ (soit $0{,}3\ \text{eV}$).

**2.4.** Nombre d'électrons émis par seconde (au courant de saturation) : $n_e = \dfrac{I_S}{e}$.
Nombre de photons reçus par seconde : $n_p = \dfrac{P}{h\nu} = \dfrac{P\lambda}{hc}$.
$\rho = \dfrac{n_e}{n_p} = \dfrac{I_S\,h\,c}{e\,P\,\lambda} = \dfrac{13 \times 10^{-6} \times 6{,}62 \times 10^{-34} \times 3 \times 10^8}{1{,}6 \times 10^{-19} \times 1{,}9 \times 10^{-4} \times 0{,}567 \times 10^{-6}} \approx 0{,}15$, soit environ $15\ \%$.
""", [PHOTO], note="2.1 : la polarité du générateur n'est pas lisible sur les schémas du PDF ; la réponse (fig. 2) est celle du corrigé officiel, et l'énoncé décrit les deux schémas sans la préciser. Les valeurs de la fig. 3 sont écrites dans l'énoncé.",
     chapitre=OPT)


# ═══════════════════════════════ C 2025 — session normale ═════════════════════
# Numérotation : comme les sujets D (et C 2024), le QCM est l'exercice 1 ;
# l'« Exercice 5 » du sujet est donc -ex6 (la base n'a que ex1–ex5 pour ce
# sujet : seed_content_skeletons crée ex6).

_add("bac-c-2025-sn-pc-ex1", r"""
**QCM (2,25 points)**

Indiquer pour chaque numéro de question la ou les réponse(s) exacte(s).

**1.** (0,5 pt) L'expression du pH d'un acide fort de concentration $C$ est : (A) $pH = -\log C$ ; (B) $pH = \dfrac{1}{2}(pK_a - \log C)$ ; (C) $pH = -\ln C$.

**2.** (0,5 pt) Un catalyseur : (A) accélère la réaction ; (B) apparaît dans l'équation bilan ; (C) n'a pas d'effet sur la vitesse de la réaction.

**3.** (0,5 pt) Lors de l'effet photoélectrique, la vitesse d'arrivée des électrons à l'anode est : (A) $V_A = \sqrt{\dfrac{2eU_0}{m}}$ ; (B) $V_A = \sqrt{\dfrac{2eU_{AC}}{m} + V_C^2}$ ; (C) $V_A = \sqrt{\dfrac{2e(U_{AC} - U_0)}{m}}$.

**4.** (0,5 pt) La célérité $C$ d'une onde progressive : (A) $C = \lambda \times a$ ; (B) $C = \lambda \times N$ ; (C) $C = \dfrac{x}{\theta}$.

**5.** (0,25 pt) Le déphasage $\varphi$ entre la tension $u$ et l'intensité $i$ dans un circuit RLC inductif est donné par : (A) $\tan\varphi = \dfrac{L\omega - \dfrac{1}{C\omega}}{R}$ ; (B) $\tan\varphi = \dfrac{L\omega}{RLC}$ ; (C) $\tan\varphi = \dfrac{(C - L)\omega}{R}$.
""", r"""
**1. Réponse A.** Un acide fort est totalement dissocié : $[H_3O^+] = C$, donc $pH = -\log C$. (B est la formule d'un acide faible peu dissocié ; C utilise le logarithme népérien, ce qui est faux.)

**2. Réponse A.** Un catalyseur accélère la réaction ; il est régénéré en fin de réaction et n'apparaît donc pas dans l'équation bilan.

**3. Réponses B et C.** Le théorème de l'énergie cinétique appliqué à un électron entre la cathode et l'anode donne $\dfrac{1}{2}mV_A^2 - \dfrac{1}{2}mV_C^2 = eU_{AC}$, d'où
$$V_A = \sqrt{\dfrac{2eU_{AC}}{m} + V_C^2}.$$
Avec la tension d'arrêt $U_0$ (négative, $\dfrac{1}{2}mV_C^2 = -eU_0$), on obtient aussi $V_A = \sqrt{\dfrac{2e(U_{AC} - U_0)}{m}}$. La réponse A ne fait intervenir que la vitesse de sortie à la cathode.

**4. Réponse B** (celle du corrigé officiel). Sur une période $T$ l'onde parcourt $\lambda$ : $C = \dfrac{\lambda}{T} = \lambda N$. La réponse C est elle aussi juste si $\theta$ désigne la durée mise par l'onde pour parcourir la distance $x$.

**5. Réponse A.** En régime sinusoïdal forcé, $\tan\varphi = \dfrac{L\omega - \dfrac{1}{C\omega}}{R}$, où $R$ est la résistance totale du circuit. Le circuit est inductif quand $L\omega > \dfrac{1}{C\omega}$ : alors $\varphi > 0$, la tension est en avance sur l'intensité.
""", [AB, PHOTO, OND, RLC],
     note="Q4 : le corrigé officiel ne retient que B ; on signale que C est juste aussi si θ est la durée du parcours (même question que le QCM D 2025 normale). Q3 : le corrigé officiel retient B et C.",
     chapitre=CIN)

_add("bac-c-2025-sn-pc-ex2", r"""
**Exercice 1 (3,25 points)**

On veut déterminer la formule d'un acide carboxylique RCOOH et étudier sa réaction avec un alcool. Pour cela on prépare un mélange de $0{,}5\ \text{mol}$ de l'acide et $0{,}5\ \text{mol}$ d'un alcool pur de formule $C_3H_7OH$ avec quelques gouttes d'acide sulfurique très concentré. Le mélange est placé dans un bain-marie à la température de $100\ ^\circ\text{C}$. L'évolution de la réaction a permis de tracer la courbe $n_e = f(t)$ de la quantité de matière du composé organique formé.

D'après la courbe : $n_e$ croît de $0$ à $t = 0$ puis atteint un palier de $0{,}3\ \text{mol}$ (au bout de 4 h environ) ; la tangente à l'origine atteint $0{,}3\ \text{mol}$ à $t = 0{,}9\ \text{h}$.

**1.** Quel est le nom de cette réaction ? (0,25 pt)

**2.** Quels sont les deux facteurs cinétiques utilisés pour accélérer cette réaction ? (0,5 pt)

**3.** Écrire l'équation de la réaction entre cet acide et cet alcool. (0,25 pt)

**4.** Déduire de la courbe :

**4.1.** Deux caractéristiques de la réaction. (0,5 pt)

**4.2.** Le rendement $r$ de la réaction, puis la classe de l'alcool, sa formule semi-développée et son nom. (1 pt)

**4.3.** Calculer la vitesse maximale de formation du composé organique obtenu. (0,25 pt)

**5.** Trouver la formule et le nom de l'acide si les masses restantes de l'acide et de l'alcool sont égales. On donne : $C : 12\ \text{g/mol}$ ; $H : 1\ \text{g/mol}$ ; $O : 16\ \text{g/mol}$. (0,5 pt)
""", r"""
**1.** C'est une **estérification** (acide carboxylique + alcool → ester + eau).

**2.** La **température** (bain-marie à $100\ ^\circ\text{C}$) et le **catalyseur** (les ions $H^+$ de l'acide sulfurique).

**3.** $RCOOH + C_3H_7OH \rightleftharpoons RCOOC_3H_7 + H_2O$.

**4.1.** La réaction est **lente** (le palier n'est atteint qu'au bout de plusieurs heures) et **limitée** : l'avancement final $0{,}3\ \text{mol}$ est inférieur à l'avancement maximal $0{,}5\ \text{mol}$.

**4.2.** $r = \dfrac{n_f(\text{ester})}{n_0(\text{acide})} = \dfrac{0{,}3}{0{,}5} = 60\ \%$.
Pour un mélange équimolaire, un rendement de $60\ \%$ correspond à un **alcool secondaire** : $CH_3-CH(OH)-CH_3$, le **propan-2-ol**.

**4.3.** La vitesse de formation de l'ester est $v = \dfrac{dn_e}{dt}$ ; elle est maximale à $t = 0$ et égale au coefficient directeur de la tangente à l'origine :
$v_{max} = \dfrac{0{,}3}{0{,}9} = \dfrac{1}{3} \approx 0{,}33\ \text{mol/h}$.

**5.** À l'équilibre il reste $0{,}5 - 0{,}3 = 0{,}2\ \text{mol}$ d'acide et $0{,}2\ \text{mol}$ d'alcool. Des masses égales pour des quantités égales imposent des masses molaires égales :
$M_{acide} = M(C_3H_7OH) = 3 \times 12 + 8 \times 1 + 16 = 60\ \text{g/mol}$.
Un acide carboxylique saturé $C_nH_{2n}O_2$ a pour masse molaire $14n + 32$ : $14n + 32 = 60 \Rightarrow n = 2$.
L'acide est $CH_3-COOH$, l'**acide éthanoïque**.
""", [CIN], note="Lectures de la courbe (palier 0,3 mol, tangente à l'origine) faites avec le corrigé officiel et écrites dans l'énoncé. En 4.3 le corrigé officiel écrit 1/3 mol/min ; le temps étant en heures, l'unité est mol/h.",
     chapitre=ORG)

_add("bac-c-2025-sn-pc-ex3", r"""
**Exercice 2 (2,75 points)**

Dans un laboratoire, un professeur trouve un flacon contenant une solution $S_0$ d'acide carboxylique RCOOH inconnu, dont l'étiquette porte l'indication : *densité de la solution commerciale $d = 1{,}2$ ; pourcentage en masse $20\ \%$*.

Il demande alors à l'un des élèves de réaliser des expériences pour déterminer sa formule. L'élève dilue 40 fois un volume $V_0 = 12\ \text{mL}$ de la solution commerciale, puis il mesure le pH de la solution diluée notée S et il trouve $pH = 2{,}4$. Enfin il dose un volume $V_A = 10\ \text{mL}$ de cette solution S par une solution d'hydroxyde de potassium de concentration molaire $C_b = 0{,}1\ \text{mol/L}$. À l'aide de la phénolphtaléine, il constate que l'équivalence est atteinte pour un volume de base versé $V_{bE} = 10\ \text{mL}$.

**1.** Quel est l'instrument utilisé pour prélever le volume $V_0$ ? (0,25 pt)

**2.** Écrire l'équation de la réaction de dosage de l'acide RCOOH. (0,25 pt)

**3.** Définir l'équivalence acido-basique et en déduire la concentration molaire $C_A$ de la solution S dosée, puis la concentration $C_0$ de la solution $S_0$. (0,75 pt)

**4.** Déduire la formule et le nom de l'acide. (0,5 pt)

**5.** Réaliser le tableau d'avancement de la réaction de dissolution de cet acide dans l'eau pure, puis montrer que l'acide est faible. (0,5 pt)

**6.** Montrer que pour la solution S la constante d'acidité $K_A$ peut s'écrire sous la forme $K_A = \dfrac{10^{-2pH}}{C_A - 10^{-pH}}$ et calculer sa valeur. (0,5 pt)

On donne : $\rho_{eau} = 1000\ \text{g/L}$ ; $C : 12\ \text{g/mol}$ ; $H : 1\ \text{g/mol}$ ; $O : 16\ \text{g/mol}$.
""", r"""
**1.** Une **pipette jaugée** de $12\ \text{mL}$ (munie d'une propipette).

**2.** $RCOOH + OH^- \rightarrow RCOO^- + H_2O$.

**3.** À l'équivalence, l'acide et la base ont été mélangés dans les proportions stœchiométriques de la réaction de dosage : $n(\text{acide}) = n(OH^-)$ versés, soit $C_AV_A = C_bV_{bE}$.
$C_A = \dfrac{C_bV_{bE}}{V_A} = \dfrac{0{,}1 \times 10}{10} = 0{,}1\ \text{mol/L}$.
La solution S est 40 fois plus diluée que $S_0$ : $C_0 = 40\,C_A = 4\ \text{mol/L}$.

**4.** Un litre de solution commerciale a une masse $d\,\rho_{eau} = 1200\ \text{g}$, dont $20\ \%$ d'acide : $C_0 = \dfrac{p\,d\,\rho_{eau}}{M}$, d'où
$M = \dfrac{0{,}20 \times 1{,}2 \times 1000}{4} = 60\ \text{g/mol}$.
Pour $C_nH_{2n}O_2$ : $14n + 32 = 60 \Rightarrow n = 2$. L'acide est $CH_3-COOH$, l'**acide éthanoïque**.

**5.** Dissolution dans l'eau ($V$ volume de solution) :

| | $RCOOH$ | $+\ H_2O$ | $\rightleftharpoons RCOO^-$ | $+\ H_3O^+$ |
|---|---|---|---|---|
| état initial | $C_AV$ | excès | 0 | $\approx 0$ |
| en cours | $C_AV - x$ | excès | $x$ | $x$ |
| état final | $C_AV - x_f$ | excès | $x_f$ | $x_f$ |

$[H_3O^+] = 10^{-pH} = 10^{-2{,}4} \approx 4{,}0 \times 10^{-3}\ \text{mol/L} < C_A = 0{,}1\ \text{mol/L}$ : $x_f < x_{max}$, la dissolution est partielle, l'**acide est faible** (taux d'avancement $\approx 4\ \%$).

**6.** Électroneutralité, en négligeant $[OH^-]$ en milieu acide : $[RCOO^-] = [H_3O^+] = 10^{-pH}$.
Conservation de la matière : $[RCOOH] = C_A - [RCOO^-] = C_A - 10^{-pH}$.
$$K_A = \dfrac{[RCOO^-][H_3O^+]}{[RCOOH]} = \dfrac{10^{-2pH}}{C_A - 10^{-pH}} = \dfrac{10^{-4{,}8}}{0{,}1 - 10^{-2{,}4}} \approx 1{,}65 \times 10^{-4}.$$
Remarque : la valeur tabulée pour l'acide éthanoïque est $K_A \approx 1{,}8 \times 10^{-5}$ ($pK_A = 4{,}75$) ; le pH donné par le sujet est un peu trop bas pour cet acide.
""", [], note="6 : le corrigé officiel annonce K_A = 1,68·10⁻⁵ ; le calcul avec les données du sujet (pH = 2,4, C_A = 0,1 mol/L) donne 1,65·10⁻⁴. On donne la valeur calculée et on signale l'écart avec la valeur tabulée de l'acide éthanoïque.",
     chapitre=AB)

_add("bac-c-2025-sn-pc-ex4", r"""
**Exercice 3 (3,25 points)**

**1.** Soit un solénoïde de longueur $l = 40\ \text{cm}$, de diamètre $10\ \text{cm}$ et comportant $N = 2000$ spires. Donner l'expression de l'inductance $L$ du solénoïde en fonction de la surface $S$ d'une spire, de la longueur $l$ et de la perméabilité du vide $\mu_0$. Faire l'application numérique. On prendra $\pi^2 \approx 10$ et $\mu_0 = 4\pi \times 10^{-7}$ S.I. (1 pt)

**2.** Le solénoïde est parcouru par un courant dont l'intensité $i$ varie comme l'indique la courbe. D'après la courbe : $i$ croît linéairement de $-5\ \text{A}$ à $t = 0$ jusqu'à $5\ \text{A}$ à $t = 8\ \text{s}$, reste égale à $5\ \text{A}$ jusqu'à $t = 12\ \text{s}$, puis décroît linéairement jusqu'à $-5\ \text{A}$ à $t = 20\ \text{s}$ (elle s'annule à $t = 16\ \text{s}$).

**2.1.** Quel phénomène apparaît dans le solénoïde ? Justifier la réponse. (0,5 pt)

**2.2.** Donner en fonction de $L$ et $i$ l'expression de la force électromotrice induite qui apparaît dans le solénoïde et calculer ses valeurs dans les intervalles suivants : $[0\ ;\ 8\ \text{s}]$ ; $[8\ \text{s}\ ;\ 12\ \text{s}]$ et $[12\ \text{s}\ ;\ 20\ \text{s}]$. (1 pt)

**3.** Soient A et B les bornes du solénoïde ($i$ compté positivement de A vers B dans le solénoïde). Déterminer l'expression de la tension $u_{AB}$ dans chacun des intervalles précédents en fonction du temps, sachant que la résistance $r$ du solénoïde est $1\ \Omega$. (0,75 pt)
""", r"""
**1.** Le champ dans un solénoïde long est $B = \mu_0\dfrac{N}{l}i$ ; le flux propre à travers ses $N$ spires est $\Phi = NBS = \mu_0\dfrac{N^2S}{l}\,i = Li$, d'où
$$L = \dfrac{\mu_0N^2S}{l}, \quad S = \pi\dfrac{d^2}{4} = \pi \times 2{,}5 \times 10^{-3}\ \text{m}^2.$$
$L = \dfrac{4\pi \times 10^{-7} \times (2000)^2 \times \pi \times 2{,}5 \times 10^{-3}}{0{,}4} = \dfrac{4\pi^2 \times 10^{-3}}{0{,}4} \approx 0{,}1\ \text{H}$ (avec $\pi^2 \approx 10$).

**2.1.** C'est le phénomène d'**auto-induction** : l'intensité $i$ varie, donc le flux propre $\Phi = Li$ varie, ce qui fait apparaître une f.é.m. induite dans le solénoïde lui-même.

**2.2.** $e = -\dfrac{d\Phi}{dt} = -L\dfrac{di}{dt}$.
- $[0\ ;\ 8\ \text{s}]$ : $i_1 = 1{,}25\,t - 5$ (pente $\dfrac{10}{8} = 1{,}25\ \text{A/s}$) ; $e_1 = -0{,}1 \times 1{,}25 = -0{,}125\ \text{V}$.
- $[8\ ;\ 12\ \text{s}]$ : $i_2 = 5\ \text{A}$ ; $e_2 = 0$.
- $[12\ ;\ 20\ \text{s}]$ : $i_3 = -1{,}25\,t + 20$ ; $e_3 = -0{,}1 \times (-1{,}25) = 0{,}125\ \text{V}$.

**3.** En convention récepteur, $u_{AB} = ri - e = ri + L\dfrac{di}{dt}$ :
- $[0\ ;\ 8\ \text{s}]$ : $u_{AB} = 1{,}25\,t - 5 + 0{,}125 = 1{,}25\,t - 4{,}875$ (V) ;
- $[8\ ;\ 12\ \text{s}]$ : $u_{AB} = 5\ \text{V}$ ;
- $[12\ ;\ 20\ \text{s}]$ : $u_{AB} = -1{,}25\,t + 20 - 0{,}125 = -1{,}25\,t + 19{,}875$ (V).
""", [], note="Le sujet écrit « permittivité du vide μ0 » : coquille pour « perméabilité ». Valeurs de i lues sur la courbe, conformes au corrigé officiel. Le sens de i (de A vers B) est l'hypothèse implicite du corrigé.",
     chapitre=IND)

_e = ENONCES["bac-d-2025-sn-pc-ex5"]["enonce"]
assert "**Exercice 4 (6 points)**" in _e
_add("bac-c-2025-sn-pc-ex5", _e.replace("**Exercice 4 (6 points)**", "**Exercice 4 (4,25 points)**"),
     CORRECTIONS["bac-d-2025-sn-pc-ex5"]["correction"], [NUC], chapitre=MCU,
     note="Même exercice que l'exercice 4 du sujet D 2025 normale (mêmes données et mêmes questions) ; corrigé officiel C identique (λ ≈ 0,14 j⁻¹, N0 ≈ 4,45·10¹⁶, B ≈ 2,84·10⁻⁴ T, E = 5687,5 V/m ; le calcul donne N0 ≈ 4,44·10¹⁶).")

_add("bac-c-2025-sn-pc-ex6", r"""
**Exercice 5 (4,25 points)**

Au cours d'une séance de TP, des élèves se proposent de déterminer la valeur de la capacité $C$ d'un condensateur par différentes méthodes. Pour cela ils réalisent les expériences suivantes.

**1.** Dans une 1ʳᵉ expérience ils réalisent un circuit comportant un générateur G délivrant un courant constant $I = 100\ \mu\text{A}$, le condensateur de capacité $C$ et un interrupteur K (fig. 1). Le condensateur est initialement déchargé. À la date $t = 0$ on ferme l'interrupteur K. L'évolution de la tension $u_C$ aux bornes du condensateur en fonction du temps est une droite passant par l'origine ; d'après la courbe, $u_C = 4\ \text{V}$ à $t = 100\ \text{ms}$.

**1.1.** Donner à un instant $t$ l'expression de la tension $u_C$ en fonction de $C$ et de la charge $q_A$ de l'armature A du condensateur. (0,25 pt)

**1.2.** Exprimer la charge $q_A$ en fonction de $I$ et de $t$. Déduire que $u_C = \dfrac{I}{C} \times t$ et déterminer à partir de la courbe la valeur de la capacité $C$. (0,75 pt)

**2.** Dans une 2ᵉ expérience ils réalisent un circuit comportant un GBF, un résistor dont la résistance est réglée à $R = 100\ \Omega$, une bobine d'inductance $L$ et de résistance interne $r = 50\ \Omega$, le condensateur de capacité $C$ et un ampèremètre de résistance négligeable, tous montés en série (fig. 2). Le GBF délivre une tension $u = U_m\cos(2\pi Nt)$ de fréquence $N$ réglable et d'amplitude $U_m = 6\ \text{V}$.

**2.1.** On admet que $i(t) = I_m\cos(2\pi Nt + \varphi)$. À une valeur $N_1 = 160\ \text{Hz}$ de $N$, les mesures des tensions maximales aux bornes des différents dipôles du circuit permettent de réaliser la construction de Fresnel de la fig. 3 (échelle : 1 carreau pour 1 V). D'après la fig. 3 : à partir de O, le vecteur $\vec{OM}$ (horizontal, 2 carreaux) représente $RI_m$ ; il est suivi du vecteur $\vec{MN}$ (horizontal, 1 carreau), puis du vecteur $\vec{NQ}$ (vertical vers le haut, 2,8 carreaux), puis du vecteur $\vec{QP}$ (vertical vers le bas, 8 carreaux) ; $\vec{OP}$ représente $U_m$.
Placer les expressions $rI_m$, $\dfrac{I_m}{C\omega}$ et $L\omega I_m$ sur les vecteurs correspondants de cette construction. (0,75 pt)

**2.2.** À l'aide de la construction de Fresnel :

**2.2.1.** Donner la valeur maximale $U_{Rm}$ de la tension aux bornes du résistor et en déduire la valeur de l'intensité maximale. (0,75 pt)

**2.2.2.** Donner la valeur maximale $U_{Cm}$ de la tension aux bornes du condensateur et en déduire la valeur de $C$. (0,75 pt)

**2.2.3.** Déterminer la valeur de l'inductance $L$ de la bobine. (0,25 pt)

**2.3.** En fixant la fréquence à la valeur $N_2 = 267\ \text{Hz}$, l'ampèremètre indique la valeur $I_2 = 28{,}3\ \text{mA}$.

**2.3.1.** Calculer la valeur de l'impédance du circuit RLC série. Que peut-on dire du phénomène dont le circuit est le siège ? (0,5 pt)

**2.3.2.** Retrouver la valeur de la capacité $C$ du condensateur. (0,25 pt)
""", r"""
**1.1.** $u_C = \dfrac{q_A}{C}$.

**1.2.** Le courant est constant et le condensateur initialement déchargé : $q_A = I\,t$. D'où $u_C = \dfrac{I}{C}\,t$ : $u_C$ est proportionnelle à $t$, ce que confirme la droite passant par l'origine.
Coefficient directeur : $a = \dfrac{\Delta u_C}{\Delta t} = \dfrac{4}{0{,}1} = 40\ \text{V/s} = \dfrac{I}{C}$, donc
$C = \dfrac{I}{a} = \dfrac{100 \times 10^{-6}}{40} = 2{,}5 \times 10^{-6}\ \text{F} = 2{,}5\ \mu\text{F}$.

**2.1.** Les tensions aux bornes des résistances sont en phase avec $i$ (vecteurs horizontaux), celle de la bobine idéale est en avance de $\dfrac{\pi}{2}$ (vers le haut), celle du condensateur en retard de $\dfrac{\pi}{2}$ (vers le bas) :
- $\vec{OM}$ : $RI_m$ ; $\vec{MN}$ : $rI_m$ ;
- $\vec{NQ}$ : $L\omega I_m$ ;
- $\vec{QP}$ : $\dfrac{I_m}{C\omega}$.

**2.2.1.** $U_{Rm} = OM = 2\ \text{V}$, donc $I_m = \dfrac{U_{Rm}}{R} = \dfrac{2}{100} = 2 \times 10^{-2}\ \text{A}$.
(Contrôle : $rI_m = 50 \times 0{,}02 = 1\ \text{V} = MN$.)

**2.2.2.** $U_{Cm} = QP = 8\ \text{V} = \dfrac{I_m}{C\omega_1} = \dfrac{I_m}{2\pi N_1C}$, d'où
$C = \dfrac{I_m}{2\pi N_1U_{Cm}} = \dfrac{0{,}02}{2\pi \times 160 \times 8} \approx 2{,}5 \times 10^{-6}\ \text{F}$ : on retrouve la valeur de la 1ʳᵉ expérience.

**2.2.3.** $L\omega_1I_m = NQ = 2{,}8\ \text{V}$, d'où $L = \dfrac{2{,}8}{2\pi N_1I_m} = \dfrac{2{,}8}{2\pi \times 160 \times 0{,}02} \approx 0{,}14\ \text{H}$.
(Contrôle : $OP = \sqrt{(2 + 1)^2 + (8 - 2{,}8)^2} = \sqrt{9 + 27{,}04} \approx 6\ \text{V} = U_m$.)

**2.3.1.** L'ampèremètre indique la valeur efficace : $Z = \dfrac{U_{eff}}{I_2} = \dfrac{U_m}{\sqrt{2}\,I_2} = \dfrac{6}{\sqrt{2} \times 28{,}3 \times 10^{-3}} \approx 150\ \Omega$.
$Z = R + r$ : l'impédance est minimale, le circuit est le siège d'une **résonance d'intensité**.

**2.3.2.** À la résonance, $L\omega_2 = \dfrac{1}{C\omega_2}$, soit $C = \dfrac{1}{4\pi^2N_2^2L} = \dfrac{1}{4\pi^2 \times 267^2 \times 0{,}139} \approx 2{,}5 \times 10^{-6}\ \text{F}$ (le calcul exact donne $2{,}55\ \mu\text{F}$ ; l'écart vient des arrondis de lecture).
""", [], note="Valeurs des figures 1 et 3 (u_C = 4 V à 100 ms ; longueurs des vecteurs de Fresnel) lues avec le corrigé officiel et écrites dans l'énoncé.",
     chapitre=RLC)


# ═══════════════════════════════ Contrôles numériques ═════════════════════════
# close(a, b) : égalité exacte ; abs(N(...) - v) < tol : valeur arrondie.

CHECKS: dict[str, list[str]] = {
    "bac-d-2025-sn-pc-ex2": [
        "close(Rational(3, 10)/Rational(5, 10), Rational(3, 5))",
        "close(3*12 + 8 + 16, 60) and close(solve(14*x + 46 - 60, x)[0], 1)",
        "close(2*12 + 4 + 2*16, 60)",
    ],
    "bac-d-2025-sn-pc-ex3": [
        "abs(N(10**Rational(-38, 10)) - 1.58e-4) < 0.005e-4",
        "abs(N(10**Rational(-38, 10)/(Rational(158, 100)*10**-2)) - 1e-2) < 0.005e-2",
        "close(10**-2*18/18, Rational(1, 100))",
        "close(Rational(1, 100)*18*10**-3/2, 9*10**-5) and close(Rational(1, 100)*9*10**-3, 9*10**-5)",
    ],
    "bac-d-2025-sn-pc-ex4": [
        "close(Rational(25, 10)*10**-3/(25*10**-3)**2, 4)",
        "close(Rational(1, 2)*4 + Rational(1, 2)*10*Rational(1, 2) + Rational(1, 2), 5)",
        "close(sqrt(2*(5 - Rational(1, 2))*2/Rational(1, 2) - 2*10*2*Rational(1, 2)), 4)",
        "close(10/(2*16*cos(pi/6)**2), Rational(5, 12)) and close(tan(pi/6), 1/sqrt(3))",
        "abs(N(16*sin(pi/3)/20) - 0.69) < 0.005 and close(16*sin(pi/6)**2/20, Rational(1, 5))",
        "abs(N(max(solve(-Rational(5, 12)*x**2 + x/sqrt(3) + 1, x))) - 2.39) < 0.005",
        "abs(N(max(solve(-Rational(42, 100)*x**2 + Rational(58, 100)*x + 1, x))) - 2.38) < 0.005",
    ],
    "bac-d-2025-sn-pc-ex5": [
        "abs(N(Rational(14, 100)/86400) - 1.62e-6) < 0.005e-6",
        "abs(N(exp(25)) - 7.2e10) < 0.05e10",
        "abs(N(exp(25)/(Rational(162, 100)*10**-6)) - 4.44e16) < 0.005e16",
        "abs(N(Rational(91, 10)*10**-31*10**7/(Rational(16, 10)*10**-19*Rational(2, 10))) - 2.84e-4) < 0.005e-4",
        "close(2*Rational(91, 10)*10**-31*10**14/(Rational(16, 10)*10**-19*Rational(2, 10)), Rational(56875, 10))",
    ],
    "bac-d-2025-sc-pc-ex2": [
        "close((74 - 18)/14, 4)",
        "close(Rational(6, 10)**2/Rational(4, 10)**2, Rational(9, 4))",
    ],
    "bac-d-2025-sc-pc-ex3": [
        "close(Rational(44, 10)*10**-3/Rational(1, 10), Rational(44, 1000))",
        "close(Rational(44, 10)*10**-3/Rational(2, 10), Rational(22, 1000))",
        "close(10 - 2*Rational(44, 10), Rational(12, 10))",
        "close((Rational(48, 10) - Rational(28, 10))*10**-3/20/Rational(2, 10), Rational(5, 10000))",
    ],
    "bac-d-2025-sc-pc-ex4": [
        "close(2*pi/(pi/10), 20)",
        "close(50*(pi**2/100)/(4*pi**2), Rational(1, 8))",
        "close((Rational(5, 100)*10 + 1000*1*Rational(5, 100)*Rational(1, 10))/50, Rational(11, 100))",
        "close(-1000*Rational(5, 100)**2*(-Rational(12, 10)*10**-3/(6*10**-3)), Rational(1, 2))",
        "close(-1000*Rational(5, 100)**2*(Rational(12, 10)*10**-3/(3*10**-3)), -1)",
    ],
    "bac-d-2025-sc-pc-ex5": [
        "close(Rational(6, 10)*10**-6*1/(Rational(12, 10)*10**-3), Rational(5, 10000))",
        "close(Rational(175, 100)/Rational(5, 10), Rational(7, 2))",
        "close(Rational(16, 10)*10**-19*Rational(3, 10), Rational(48, 10)*10**-20)",
        "abs(N(13*10**-6*Rational(662, 100)*10**-34*3*10**8/(Rational(16, 10)*10**-19*Rational(19, 10)*10**-4*Rational(567, 1000)*10**-6)) - 0.15) < 0.002",
    ],
    "bac-c-2025-sn-pc-ex2": [
        "close(Rational(3, 10)/Rational(5, 10), Rational(3, 5))",
        "close(Rational(3, 10)/Rational(9, 10), Rational(1, 3))",
        "close(3*12 + 8 + 16, 60) and close((60 - 32)/14, 2)",
    ],
    "bac-c-2025-sn-pc-ex3": [
        "close(Rational(1, 10)*10/10, Rational(1, 10))",
        "close(Rational(20, 100)*Rational(12, 10)*1000/4, 60)",
        "abs(N(10**(-Rational(24, 10))) - 3.98e-3) < 0.01e-3",
        "abs(N(10**(-Rational(48, 10))/(Rational(1, 10) - 10**(-Rational(24, 10)))) - 1.65e-4) < 0.005e-4",
    ],
    "bac-c-2025-sn-pc-ex4": [
        "close(4*pi*10**-7*2000**2*pi*Rational(25, 10000)/Rational(4, 10), 4*pi**2*10**-3/Rational(4, 10)) and close(4*10*10**-3/Rational(4, 10), Rational(1, 10))",
        "close(-Rational(1, 10)*Rational(10, 8), -Rational(1, 8))",
        "close(-5 + Rational(1, 10)*Rational(10, 8), -Rational(39, 8))",
        "close(20 - Rational(1, 8), Rational(159, 8))",
    ],
    "bac-c-2025-sn-pc-ex6": [
        "close(100*10**-6/(4/Rational(1, 10)), Rational(25, 10)*10**-6)",
        "abs(N(Rational(2, 100)/(2*pi*160*8)) - 2.49e-6) < 0.01e-6",
        "abs(N(Rational(28, 10)/(2*pi*160*Rational(2, 100))) - 0.139) < 0.001",
        "abs(N(sqrt(9 + (8 - Rational(28, 10))**2)) - 6) < 0.01",
        "abs(N(6/(sqrt(2)*Rational(283, 10000))) - 150) < 0.5",
        "abs(N(1/(4*pi**2*267**2*Rational(139, 1000))) - 2.55e-6) < 0.01e-6",
    ],
}
