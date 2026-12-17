"""Physique-chimie — sujets du Bac 2024 (séries C et D), exercice par exercice.

Sources : sujets et corrigés officiels servis par le site (PC_C_2024_sn_*,
PC_C_2024_sc_*, PC_D_2024_sn_*, PC_D_2024_sc_*).

Méthode (la même pour chaque sujet) :
- énoncé retranscrit depuis le PDF du sujet ; toute donnée lisible seulement sur
  une figure est écrite dans l'énoncé (« D'après la figure : … ») ;
- correction rédigée puis comparée, question par question, au corrigé officiel ;
- chaque application numérique refaite dans CHECKS (fin de fichier) ;
- tout écart avec le corrigé officiel, toute coquille ou hypothèse implicite du
  sujet est écrit dans ``note``, jamais corrigé en silence.

Numérotation : le QCM compte comme exercice 1 (l'« Exercice 1 » du sujet est
donc ``-ex2``), comme dans pc_2025. Exception : en série D, session
complémentaire, la base numérote déjà les exercices 1 à 4 sans le QCM
(ex3 = le motard) ; le QCM y est donc rangé en ``-ex5``. Les exercices déjà rédigés ailleurs
(pc_cinematique : bac-c-2024-sn-pc-ex5, bac-d-2024-sn-pc-ex5,
bac-d-2024-sc-pc-ex3) ne sont pas repris ici.

Chargement (après simulation) :
    python scripts/load_enonces.py pc_2024 --apply
    python scripts/load_corrections.py pc_2024 --apply
"""

import re

from pc_chapitres import AB, CH, CIN, GRAV, IND, LAP, MCU, NUC, OND, OPT, ORG, OSC, PHOTO, RLC  # noqa: E402,F401

ENONCES: dict[str, dict] = {}
CORRECTIONS: dict[str, dict] = {}


def _add(eid: str, enonce: str, correction: str, chapitres=None, note: str = "", chapitre: str = CH) -> None:
    note = ("Comparé au corrigé officiel, calculs vérifiés. " + note).strip()
    ENONCES[eid] = {"chapitre": chapitre, "chapitres": list(chapitres or []), "enonce": enonce.strip() + "\n",
                    "note": note, "replace_ocr": True}
    CORRECTIONS[eid] = {"enonce": enonce.strip() + "\n", "correction": correction.strip() + "\n", "note": note}


# ═══════════════════════════════ C 2024 — session normale ═════════════════════

_add("bac-c-2024-sn-pc-ex1", r"""
**QCM (2,5 points)**

Indiquer pour chaque numéro de question la ou les réponse(s) exacte(s).

**1.** L'expression de la vitesse de formation $v(P)$ d'un produit $P$ est : (A) $v(P) = \dfrac{1}{V}\dfrac{dx}{dt}$ ; (B) $v(P) = \dfrac{dn(P)}{dt}$ ; (C) $v(P) = \dfrac{d[P]}{dt}$.

**2.** L'impédance $Z$ d'un circuit $RC$ est : (A) $Z = \sqrt{R^2 + \dfrac{1}{C^2\omega^2}}$ ; (B) $Z = \dfrac{1}{C\omega}$ ; (C) $Z = \sqrt{R^2 + \left(L\omega - \dfrac{1}{C\omega}\right)^2}$.

**3.** Le pH d'un acide faiblement ionisé de concentration $C$ s'écrit en fonction de $pK_a$ : (A) $pH = \dfrac{1}{2}(pK_a + \log C)$ ; (B) $pH = \dfrac{1}{2}(pK_a - \log C)$ ; (C) $pH = 2(pK_a + \log C)$.

**4.** Un électron ne peut être arraché d'un métal par effet photoélectrique que si : (A) la longueur d'onde $\lambda$ du rayonnement incident est inférieure à la longueur d'onde seuil $\lambda_0$ ; (B) la fréquence $\nu$ du rayonnement incident est supérieure à la fréquence seuil $\nu_0$ ; (C) l'énergie $W$ du rayonnement incident est inférieure au travail $W_0$ d'extraction du métal.

**5.** Lorsqu'on réalise des interférences lumineuses en lumière blanche on observe : (A) une frange blanche au centre et des franges irisées ; (B) alternativement des franges bleues, rouges ou vertes ; (C) une seule frange brillante et une seule frange sombre.
""", r"""
**1. Réponses B et C.** La vitesse de formation de $P$ est la dérivée de sa quantité de matière : $v(P) = \dfrac{dn(P)}{dt}$ ; rapportée au volume, c'est la vitesse volumique de formation $\dfrac{d[P]}{dt}$. La réponse A est la vitesse volumique de la réaction : elle n'est égale à $\dfrac{d[P]}{dt}$ que si le coefficient de $P$ vaut 1.

**2. Réponse A.** Pour $R$ et $C$ en série, $Z = \sqrt{R^2 + \left(\dfrac{1}{C\omega}\right)^2}$. B est l'impédance du condensateur seul, C celle d'un circuit $RLC$.

**3. Réponse B.** Pour un acide faiblement ionisé, $[A^-] \approx [H_3O^+]$ et $[AH] \approx C$, donc $K_a = \dfrac{[H_3O^+]^2}{C}$, d'où $pH = \dfrac{1}{2}(pK_a - \log C)$.

**4. Réponses A et B.** L'extraction a lieu si l'énergie du photon dépasse le travail d'extraction : $h\nu > h\nu_0$, soit $\nu > \nu_0$, soit encore $\lambda = \dfrac{c}{\nu} < \lambda_0$. Si $W < W_0$ (réponse C), aucun électron n'est extrait.

**5. Réponse A.** Au centre, la différence de marche est nulle pour toutes les longueurs d'onde : la frange centrale est blanche. De part et d'autre, les franges des différentes couleurs ne coïncident plus : elles sont irisées, puis on obtient du blanc d'ordre supérieur.
""", [RLC, AB, PHOTO, OPT], chapitre=CIN,
     note="QCM numéroté exercice 1 dans la base. Q4 : le sujet écrit « ne peut être arraché … que si » ; les réponses justes sont A et B, comme dans le corrigé officiel.")

_add("bac-c-2024-sn-pc-ex2", r"""
**Exercice 1 (3,5 points)**

**1.** L'acide butyrique, de formule semi-développée (F.S.D) $CH_3-CH_2-CH_2-COOH$, est connu pour son odeur désagréable. Sa réaction avec le méthanol ($CH_3OH$) permet d'obtenir un composé $E$, dont l'odeur et le goût sont très agréables, d'où son utilisation dans l'industrie alimentaire ou la parfumerie.

**1.1.** Donner le nom systématique de l'acide butyrique. (0,25 pt)

**1.2.** Écrire à l'aide des F.S.D l'équation bilan de la réaction entre l'acide butyrique et le méthanol. Donner le nom de la fonction chimique caractéristique du composé $E$. Nommer $E$. (0,75 pt)

**1.3.** Pour réaliser la synthèse du composé $E$, on dispose d'une masse $m_{ac} = 330\ \text{g}$ d'acide butyrique. Quelle masse de méthanol faut-il ajouter pour réaliser la réaction dans les conditions stœchiométriques ? (0,5 pt)

**2.** Le volume total du mélange de l'acide butyrique et du méthanol est $V = 400\ \text{mL}$. Le mélange est porté à l'ébullition. On suit l'évolution de la réaction par le dosage de l'acide butyrique restant. Pour ce faire on dose, à l'aide d'une solution de soude à $0{,}2\ \text{mol/L}$, périodiquement des prélèvements de $1\ \text{mL}$ du mélange réactionnel. Chaque prélèvement est alors dilué avec de l'eau glacée.

**2.1.** Écrire l'équation de la réaction du dosage de l'acide butyrique par la soude. (0,5 pt)

**2.2.** Quel volume de soude faut-il verser pour doser l'acide du premier prélèvement à $t = 0$ ? (0,25 pt)

**2.3.** Au bout de 120 heures, le système n'évolue plus alors que l'avancement de la réaction est $x_f = 2{,}5\ \text{mol}$. Calculer le rendement en produit $E$ par rapport à la quantité de réactif de départ. (0,25 pt)

**3.** On dissout $n$ mol de cet acide dans $500\ \text{mL}$ d'eau pure ; on obtient ainsi une solution $S$ faiblement ionisée de $pH = 2{,}95$ à $25\ °\text{C}$.

**3.1.** Donner les expressions des concentrations des espèces chimiques en solution. Déduire la valeur de $n$. (0,5 pt)

**3.2.** On veut préparer une solution tampon de $pH = 4{,}9$ en dissolvant une masse $m$ d'hydroxyde de sodium solide dans la solution $S$ d'acide. On néglige la variation du volume. Calculer $m$. (0,5 pt)

*Données :* $M(H) = 1\ \text{g/mol}$ ; $M(C) = 12\ \text{g/mol}$ ; $M(O) = 16\ \text{g/mol}$ ; $pK_a$(acide butyrique/butyrate) $= 4{,}9$.
""", r"""
**1.1.** Chaîne de 4 atomes de carbone portant le groupe carboxyle : **acide butanoïque**.

**1.2.** Estérification :
$$CH_3-CH_2-CH_2-COOH + CH_3-OH \rightleftharpoons CH_3-CH_2-CH_2-COO-CH_3 + H_2O$$
$E$ porte la fonction **ester** ; c'est le **butanoate de méthyle**.

**1.3.** $M(C_4H_8O_2) = 4 \times 12 + 8 + 2 \times 16 = 88\ \text{g/mol}$, donc $n_{ac} = \dfrac{330}{88} = 3{,}75\ \text{mol}$.
Conditions stœchiométriques : $n_{al} = n_{ac} = 3{,}75\ \text{mol}$, avec $M(CH_3OH) = 32\ \text{g/mol}$ :
$m_{al} = 3{,}75 \times 32 = 120\ \text{g}$.

**2.1.** $CH_3-CH_2-CH_2-COOH + OH^- \to CH_3-CH_2-CH_2-COO^- + H_2O$

**2.2.** À $t = 0$, la concentration de l'acide dans le mélange est $C_a = \dfrac{n_{ac}}{V} = \dfrac{3{,}75}{0{,}4} = 9{,}375\ \text{mol/L}$.
À l'équivalence, $C_bV_b = C_aV_p$ avec $V_p = 1\ \text{mL}$ :
$V_b = \dfrac{C_aV_p}{C_b} = \dfrac{9{,}375 \times 1}{0{,}2} \approx 46{,}9\ \text{mL}$ (environ $47\ \text{mL}$).

**2.3.** Le rendement est $r = \dfrac{x_f}{n_{ac}} = \dfrac{2{,}5}{3{,}75} \approx 0{,}67$, soit $67\ \%$.

**3.1.** Équation : $C_3H_7COOH + H_2O \rightleftharpoons H_3O^+ + C_3H_7COO^-$.
Espèces : $H_3O^+$, $OH^-$, $C_3H_7COOH$, $C_3H_7COO^-$ (et l'eau).
- $[H_3O^+] = 10^{-pH} = 10^{-2{,}95} \approx 1{,}12 \times 10^{-3}\ \text{mol/L}$ ;
- $[OH^-] = 10^{pH - 14} = 10^{-11{,}05} \approx 8{,}9 \times 10^{-12}\ \text{mol/L}$ ;
- électroneutralité ($[OH^-]$ négligeable) : $[C_3H_7COO^-] \approx [H_3O^+]$ ;
- conservation de la matière, acide faiblement ionisé : $[C_3H_7COOH] = C - [H_3O^+] \approx C = \dfrac{n}{V}$.

Alors $K_a = \dfrac{[H_3O^+]^2}{C}$, d'où $C = \dfrac{10^{-2pH}}{10^{-pK_a}} = 10^{pK_a - 2pH} = 10^{4{,}9 - 5{,}9} = 0{,}1\ \text{mol/L}$
et $n = C \times V = 0{,}1 \times 0{,}5 = 5 \times 10^{-2}\ \text{mol}$.

**3.2.** $pH = 4{,}9 = pK_a$ : la solution tampon est obtenue à la demi-neutralisation, $[C_3H_7COO^-] = [C_3H_7COOH]$.
Il faut donc $n(OH^-) = \dfrac{n}{2} = 2{,}5 \times 10^{-2}\ \text{mol}$, avec $M(NaOH) = 40\ \text{g/mol}$ :
$m = 2{,}5 \times 10^{-2} \times 40 = 1\ \text{g}$.
""", [AB], chapitre=ORG)

_add("bac-c-2024-sn-pc-ex3", r"""
**Exercice 2 (2,5 points)**

On étudie l'action d'une solution aqueuse de peroxodisulfate de potassium $K_2S_2O_8$ sur une solution aqueuse d'iodure de potassium $KI$. Quand on mélange ces deux solutions, il apparaît progressivement une coloration jaune due à la formation de diiode.

**1.** Écrire l'équation-bilan de la réaction étudiée. Les couples sont : $S_2O_8^{2-}/SO_4^{2-}$ et $I_2/I^-$. (0,5 pt)

**2.** Pour étudier la cinétique de la réaction, on mélange, à la date $t = 0$, un volume $V = 400\ \text{mL}$ de la solution de peroxodisulfate de potassium, de concentration molaire $C = 1{,}5 \times 10^{-2}\ \text{mol/L}$, avec un volume $V' = 500\ \text{mL}$ de la solution d'iodure de potassium, de concentration molaire $C'$. Déterminer la valeur de $C'$ pour que la réaction ait lieu dans les proportions stœchiométriques de son équation-bilan. (0,5 pt)

**3.** À diverses dates, on effectue rapidement des prélèvements que l'on refroidit dans de la glace fondante. On dose ensuite le diiode formé. On obtient les résultats suivants :

| $t$ (min) | 0 | 2 | 5 | 10 | 20 | 30 | 40 | 50 | 60 |
|---|---|---|---|---|---|---|---|---|---|
| $[I_2]$ (mmol/L) | 0 | 0,5 | 1,5 | 2,4 | 3,5 | 4,3 | 5 | 5,5 | 5,9 |

**3.1.** Pourquoi refroidit-on le prélèvement avant de le doser ? (0,25 pt)

**3.2.** Ce tableau a permis de tracer la courbe $[I_2] = f(t)$. *D'après la figure :* la tangente à la courbe au point d'abscisse $t = 15\ \text{min}$ passe par les points $(0\ ;\ 1{,}5\ \text{mmol/L})$ et $(45\ \text{min}\ ;\ 6\ \text{mmol/L})$.

**3.2.1.** Définir la vitesse instantanée de la réaction à une date $t$. (0,25 pt)

**3.2.2.** Déterminer une valeur numérique de cette vitesse à la date $t = 15\ \text{min}$. (0,5 pt)

**4.** Exprimer littéralement, en fonction de $[I_2]$, les concentrations molaires des ions sulfate et peroxodisulfate, et calculer leurs valeurs à la date $t = 40\ \text{min}$. (0,5 pt)
""", r"""
**1.** $S_2O_8^{2-} + 2e^- \to 2SO_4^{2-}$ et $2I^- \to I_2 + 2e^-$, d'où
$$S_2O_8^{2-} + 2I^- \to 2SO_4^{2-} + I_2$$

**2.** Proportions stœchiométriques : $n(I^-)_0 = 2\,n(S_2O_8^{2-})_0$, soit $C'V' = 2CV$ :
$C' = \dfrac{2CV}{V'} = \dfrac{2 \times 1{,}5 \times 10^{-2} \times 400}{500} = 2{,}4 \times 10^{-2}\ \text{mol/L}$.

**3.1.** Le refroidissement brutal (trempe) ralentit fortement la réaction : la composition du prélèvement ne change plus pendant le dosage.

**3.2.1.** La vitesse instantanée de la réaction est la dérivée de l'avancement par rapport au temps : $V_R = \dfrac{dx}{dt}$. Ici $x = n(I_2) = [I_2] \times V_S$ avec $V_S = V + V'$, d'où la vitesse volumique $V_v = \dfrac{d[I_2]}{dt}$.

**3.2.2.** La vitesse volumique à $t = 15\ \text{min}$ est le coefficient directeur de la tangente :
$V_v = \dfrac{6 - 1{,}5}{45 - 0} = 0{,}1\ \text{mmol}\cdot\text{L}^{-1}\cdot\text{min}^{-1} = 10^{-4}\ \text{mol}\cdot\text{L}^{-1}\cdot\text{min}^{-1}$.
Avec $V_S = 0{,}9\ \text{L}$ : $V_R = V_v \times V_S = 10^{-4} \times 0{,}9 = 9 \times 10^{-5}\ \text{mol/min}$.

**4.** D'après l'équation-bilan, à chaque instant :
- $[SO_4^{2-}] = 2[I_2]$ ;
- $[S_2O_8^{2-}] = [S_2O_8^{2-}]_0 - [I_2] = \dfrac{CV}{V + V'} - [I_2]$.

À $t = 40\ \text{min}$, $[I_2] = 5 \times 10^{-3}\ \text{mol/L}$ :
- $[SO_4^{2-}] = 2 \times 5 \times 10^{-3} = 10^{-2}\ \text{mol/L}$ ;
- $[S_2O_8^{2-}] = \dfrac{1{,}5 \times 10^{-2} \times 0{,}4}{0{,}9} - 5 \times 10^{-3} \approx 6{,}67 \times 10^{-3} - 5 \times 10^{-3} \approx 1{,}67 \times 10^{-3}\ \text{mol/L}$.
""", [], chapitre=CIN,
     note="Points de la tangente à t = 15 min lus avec le corrigé officiel et écrits dans l'énoncé.")

_add("bac-c-2024-sn-pc-ex4", r"""
**Exercice 3 (4,5 points)**

*Dans l'exercice les frottements sont négligeables et les questions 1, 2 et 3 sont indépendantes.*

**1.** Deux rails parallèles $AB$ et $CD$ infiniment longs, horizontaux, de résistance négligeable sont reliés aux bornes d'un générateur (figure 1). Le circuit est fermé par l'intermédiaire d'une tige $MN$ en cuivre homogène de masse $m = 25\ \text{g}$ et de longueur $\ell = 10\ \text{cm}$ pouvant glisser sur les rails tout en leur restant perpendiculaire. L'ensemble est plongé dans un champ magnétique uniforme de vecteur $\vec{B}$ vertical ascendant et de valeur $B = 0{,}8\ \text{T}$.

**1.1.** Déterminer la nature du mouvement de la tige sur les rails. Déduire l'intensité du courant qui circule dans le circuit si la vitesse de la tige devient $V = 1{,}6\ \text{m/s}$ après un déplacement de $4\ \text{cm}$. *L'interrupteur est fermé à $t = 0$ alors que la tige est immobile.* (1 pt)

**1.2.** On relie l'une des extrémités d'un ressort de masse négligeable de raideur $K = 40\ \text{N/m}$ au milieu de la tige et on fixe son autre extrémité (figure 2 : le ressort est horizontal, parallèle aux rails). Calculer l'allongement du ressort lorsque la tige est en équilibre. (0,5 pt)

**2.** Le ressort précédent et la tige sont disposés comme l'indique la figure 3 : la tige est suspendue horizontalement à l'extrémité inférieure du ressort vertical. On écarte la tige verticalement vers le bas de sa position d'équilibre d'une distance $x_m = 5\ \text{cm}$, puis on l'abandonne sans vitesse initiale à la date $t = 0$.

**2.1.** Montrer que le mouvement du centre d'inertie $G$ de la tige est rectiligne sinusoïdal et trouver son équation horaire. (0,75 pt)

**2.2.** On prendra le plan horizontal passant par la position d'équilibre de la tige comme plan de référence de l'énergie potentielle de pesanteur du système (ressort, tige, Terre). Montrer que ce système est conservatif et calculer son énergie mécanique. (0,5 pt)

**3.** À l'aide d'un dispositif convenable non représenté, la tige impose maintenant à l'extrémité d'une corde élastique tendue une onde transversale sinusoïdale qui se propage sans amortissement ni réflexion à la célérité $C = 10\ \text{m/s}$ le long de la corde. L'aspect de la corde est représenté à un instant $t_1$ par une sinusoïde.
*D'après la figure :* à l'instant $t_1$, la partie de la corde atteinte par l'onde comporte une sinusoïde et demie à partir de la source ; l'écart marqué « 10 cm » sur le graphe sépare un creux de la crête qui le suit.

**3.1.** Définir la longueur d'onde $\lambda$ et déterminer sa valeur à partir du graphe. Déduire la fréquence $N$ du mouvement. (0,75 pt)

**3.2.** Comparer les mouvements de 2 points $P$ et $Q$ de la corde distants de $10\ \text{cm}$. (0,5 pt)

**3.3.** Calculer la valeur de l'instant $t_1$ où l'aspect de la corde a été représenté. (0,5 pt)

*On prendra $g = 10\ \text{N/kg}$.*
""", r"""
**1.1.** Système : la tige, dans un repère terrestre supposé galiléen. Forces : le poids $\vec{P}$, la réaction $\vec{R}$ des rails (verticale, pas de frottement) et la force de Laplace $\vec{F} = I\vec{\ell} \wedge \vec{B}$, horizontale, parallèle aux rails, de valeur $F = I\ell B$.
En négligeant le phénomène d'induction (comme le corrigé officiel), $I$ est constante, donc $F$ aussi. La deuxième loi de Newton projetée sur l'axe des rails donne $F = ma$, soit $a = \dfrac{I\ell B}{m} = \text{cte}$ : le mouvement est **rectiligne uniformément accéléré**.
Partant du repos : $V^2 = 2ax = 2\dfrac{I\ell B}{m}x$, d'où
$I = \dfrac{mV^2}{2x\ell B} = \dfrac{0{,}025 \times 1{,}6^2}{2 \times 0{,}04 \times 0{,}1 \times 0{,}8} = 10\ \text{A}$.

**1.2.** À l'équilibre, la tension du ressort compense la force de Laplace : $Kx = I\ell B$, d'où
$x = \dfrac{I\ell B}{K} = \dfrac{10 \times 0{,}1 \times 0{,}8}{40} = 0{,}02\ \text{m} = 2\ \text{cm}$.

**2.1.** Axe $x'x$ vertical orienté vers le bas, origine à la position d'équilibre. À l'équilibre, $\vec{P} + \vec{T_0} = \vec{0}$ : $mg = K\Delta\ell$.
En mouvement : $mg - K(\Delta\ell + x) = m\ddot{x}$, soit $\ddot{x} + \dfrac{K}{m}x = 0$.
C'est l'équation d'un mouvement rectiligne sinusoïdal de pulsation $\omega_0 = \sqrt{\dfrac{K}{m}} = \sqrt{\dfrac{40}{0{,}025}} = 40\ \text{rad/s}$.
Solution $x = x_m\cos(\omega_0t + \varphi)$ ; à $t = 0$, $x = x_m$ donc $\cos\varphi = 1$, $\varphi = 0$ :
$$x = 5 \times 10^{-2}\cos(40t)\ \text{(m)}$$

**2.2.** Les seules forces qui travaillent sont le poids et la tension du ressort, forces conservatives : le système (ressort, tige, Terre) est conservatif, $E_m = \text{cte}$.
Avec $E_{pp} = -mgx$ (axe vers le bas) et $E_{pe} = \dfrac{1}{2}K(\Delta\ell + x)^2$, et $mg = K\Delta\ell$ :
$E_p = \dfrac{1}{2}K(\Delta\ell^2 + x^2)$, donc $E_m = \dfrac{1}{2}mV^2 + \dfrac{1}{2}K(x^2 + \Delta\ell^2)$.
Avec $V^2 = \omega_0^2(x_m^2 - x^2)$ et $m\omega_0^2 = K$ : $E_m = \dfrac{1}{2}K(x_m^2 + \Delta\ell^2)$.
$\Delta\ell = \dfrac{mg}{K} = \dfrac{0{,}025 \times 10}{40} = 6{,}25 \times 10^{-3}\ \text{m}$, d'où
$E_m = \dfrac{1}{2} \times 40 \times \left(0{,}05^2 + (6{,}25 \times 10^{-3})^2\right) \approx 5{,}08 \times 10^{-2}\ \text{J}$.

**3.1.** La longueur d'onde est la distance parcourue par l'onde pendant une période $T$. Entre un creux et la crête suivante il y a une demi-longueur d'onde : $\lambda = 2 \times 10 = 20\ \text{cm} = 0{,}2\ \text{m}$.
$\lambda = \dfrac{C}{N}$, d'où $N = \dfrac{C}{\lambda} = \dfrac{10}{0{,}2} = 50\ \text{Hz}$.

**3.2.** $\dfrac{PQ}{\lambda} = \dfrac{10}{20} = \dfrac{1}{2}$ : $PQ = \dfrac{\lambda}{2}$, les points $P$ et $Q$ vibrent **en opposition de phase**.

**3.3.** À l'instant $t_1$, l'onde a parcouru $x = 1{,}5\lambda = 0{,}3\ \text{m}$ : $t_1 = \dfrac{x}{C} = \dfrac{0{,}3}{10} = 3 \times 10^{-2}\ \text{s}$.
""", [OSC, OND], chapitre=LAP,
     note="Le sujet ne dit pas de négliger l'induction en 1.1 ; le corrigé officiel le fait et la correction le dit. "
          "g n'est pas donné dans le sujet : g = 10 N/kg, ajouté à l'énoncé. "
          "2.2 : avec g = 10 N/kg on trouve Em ≈ 50,8 mJ ; le corrigé officiel écrit 50,845 mJ, sans détailler la valeur de Δl. "
          "Lecture du graphe (sinusoïde et demie, 10 cm = demi-longueur d'onde) faite avec le corrigé officiel et écrite dans l'énoncé.")

_add("bac-c-2024-sn-pc-ex6", r"""
**Exercice 5 (4 points)**

**1. La réponse d'un dipôle RL à une tension électrique constante**

On réalise le circuit de la figure 1 constitué d'une bobine $B$ (d'inductance $L$ et de résistance interne $r$), d'un résistor ohmique de résistance $R$ variable, d'un générateur idéal $G$ de f.é.m $E = 2{,}4\ \text{V}$ et d'un interrupteur $K$, tous en série.
On règle la résistance $R$ à la valeur $R_1 = 20\ \Omega$ et on ferme l'interrupteur à un instant $t = 0$. L'enregistrement de la variation de la tension $u_R$ aux bornes de la résistance $R$ a donné la courbe de variation de $i(t)$ en fonction du temps. La droite $T$ représente la tangente à l'instant $t = 0$ (figure 2).
*D'après la figure 2 :* $i$ croît de 0 vers la valeur limite $100\ \text{mA}$ ; la tangente $T$ à l'origine atteint $100\ \text{mA}$ à la date $t = 2{,}5\ \text{ms}$.

**1.1.** Trouver l'équation différentielle vérifiée par l'intensité $i(t)$. (0,5 pt)

**1.2.** Sachant que la solution de cette équation est de la forme $i(t) = A\left(1 - e^{-\frac{t}{\tau}}\right)$, déterminer l'expression de $A$ et de la constante de temps $\tau$ en fonction des paramètres du circuit. (1 pt)

**1.3.** Déterminer à partir du graphe de la figure 2 les valeurs de $r$ et de $L$. (1 pt)

**2. La réponse du dipôle RL et du dipôle RLC à une tension électrique sinusoïdale**

On réalise deux dipôles $D_1$ et $D_2$ :
- $D_1$ est constitué d'un résistor de résistance $R_0$ placé en série avec la bobine $B$ ;
- $D_2$ est constitué d'un résistor de résistance $R_0$ placé en série avec la bobine et un condensateur de capacité $C$ réglée sur la valeur $C_0$.

On applique entre les bornes de chaque dipôle une tension sinusoïdale $u(t) = U\sqrt{2}\cos(2\pi Nt + \varphi)$ de valeur efficace $U$ et de fréquence $N$ réglable, fournie par le même générateur. On étudie la variation de l'impédance $Z$ de chaque circuit en fonction de la fréquence $N$ et on obtient les courbes de la figure 3.
*D'après la figure 3 :* la courbe B part de $Z = 1\ \text{k}\Omega$ pour $N = 0$ et croît ensuite ; la courbe A décroît, passe par un minimum $Z = 1\ \text{k}\Omega$ pour $N = 10\ \text{kHz}$, puis croît.
*La résistance de la bobine est négligeable devant $R_0$.*

**2.1.** Préciser en le justifiant la courbe correspondant au dipôle $D_2$. (0,5 pt)

**2.2.** Déduire les valeurs de $R_0$ et de $C_0$. (1 pt)
""", r"""
**1.1.** Loi d'additivité des tensions : $E = u_R + u_B$ avec $u_R = Ri$ et $u_B = ri + L\dfrac{di}{dt}$, d'où
$$L\dfrac{di}{dt} + (R + r)i = E$$

**1.2.** Avec $i = A\left(1 - e^{-t/\tau}\right)$, $\dfrac{di}{dt} = \dfrac{A}{\tau}e^{-t/\tau}$ ; l'équation devient
$A\left[\dfrac{L}{\tau} - (R + r)\right]e^{-t/\tau} + (R + r)A = E$ pour tout $t$, donc :
- $(R + r)A = E$, soit $A = \dfrac{E}{R + r}$ ;
- $\dfrac{L}{\tau} - (R + r) = 0$, soit $\tau = \dfrac{L}{R + r}$.

**1.3.** En régime permanent, $i = A = 100\ \text{mA}$ : $R_1 + r = \dfrac{E}{A} = \dfrac{2{,}4}{0{,}1} = 24\ \Omega$, d'où $r = 24 - 20 = 4\ \Omega$.
La tangente à l'origine atteint la valeur limite à $t = \tau$ : $\tau = 2{,}5\ \text{ms}$, d'où
$L = \tau(R_1 + r) = 2{,}5 \times 10^{-3} \times 24 = 0{,}06\ \text{H}$.

**2.1.** Pour $D_1$ : $Z_1 = \sqrt{R_0^2 + (2\pi NL)^2}$, qui vaut $R_0$ pour $N = 0$ puis croît avec $N$ : c'est la courbe B.
Pour $D_2$ : $Z_2 = \sqrt{R_0^2 + \left(2\pi NL - \dfrac{1}{2\pi NC_0}\right)^2}$, très grande pour les basses fréquences, minimale ($Z_2 = R_0$) à la résonance puis croissante : **la courbe A correspond au dipôle $D_2$**.

**2.2.** Courbe B : pour $N = 0$, $Z_1 = R_0 = 1000\ \Omega$ (c'est aussi le minimum de la courbe A).
Au minimum de la courbe A, $2\pi N_0L = \dfrac{1}{2\pi N_0C_0}$ avec $N_0 = 10\ \text{kHz}$ :
$C_0 = \dfrac{1}{4\pi^2N_0^2L} = \dfrac{1}{4\pi^2 \times (10^4)^2 \times 0{,}06} \approx 4{,}2 \times 10^{-9}\ \text{F}$.
""", [IND], chapitre=RLC,
     note="2.2 : le corrigé officiel écrit C0 = 4,2.10^-5 F, erreur de puissance de 10 ; avec N0 = 10 kHz et L = 0,06 H on trouve 4,2.10^-9 F. "
          "Valeurs des figures 2 et 3 lues avec le corrigé officiel et écrites dans l'énoncé.")


# ═══════════════════════════ C 2024 — session complémentaire ══════════════════

_add("bac-c-2024-sc-pc-ex1", r"""
**QCM (2,5 points)**

Indiquer pour chaque numéro de question la ou les réponse(s) exacte(s).

**1.** L'estérification d'un dérivé d'acide carboxylique est une réaction : (A) totale ; (B) rapide ; (C) réversible.

**2.** Une particule de masse $m$ et de charge $q$ positive se déplace à une vitesse $\vec{V}$ dans un champ magnétique $\vec{B}$ perpendiculaire à $\vec{V}$ et décrit alors un cercle de rayon $r$. Si on double la valeur de la charge $q$ de la particule, alors la valeur du rayon $r$ est : (A) divisée par 4 ; (B) divisée par 2 ; (C) multipliée par 2.

**3.** La déshydratation intramoléculaire de l'alcool $CH_3-C(OH)(CH_3)-CH_3$ donne, en plus de l'eau : (A) $CH_3-CO-CH_2-CH_3$ ; (B) $CH_3-C(CH_3)=CH_2$ ; (C) le 2-méthylpropène.

**4.** Un circuit $RLC$ de réactance $X = L\omega - \dfrac{1}{C\omega}$ est capacitif si : (A) $X > 0$ ; (B) $X < 0$ ; (C) $X = 0$.

**5.** Un satellite en orbite géostationnaire possède : (A) une altitude variable ; (B) une période de révolution égale à celle de la Terre ; (C) une orbite passant par l'axe polaire Nord-Sud.
""", r"""
**1. Réponses A et B.** Avec un dérivé d'acide (chlorure d'acyle ou anhydride d'acide), l'estérification est rapide et totale ; c'est l'estérification directe par l'acide carboxylique qui est lente et limitée (réversible).

**2. Réponse B.** Le rayon de la trajectoire circulaire est $r = \dfrac{mV}{|q|B}$ : si $q$ double, $r$ est divisé par 2.

**3. Réponses B et C.** La déshydratation intramoléculaire de l'alcool tertiaire $CH_3-C(OH)(CH_3)-CH_3$ (2-méthylpropan-2-ol) donne l'alcène $CH_3-C(CH_3)=CH_2$, le 2-méthylpropène. La réponse A est une cétone, pas un alcène.

**4. Réponse B.** Le circuit est capacitif quand l'effet du condensateur l'emporte : $\dfrac{1}{C\omega} > L\omega$, soit $X < 0$ (la tension est alors en retard sur l'intensité). $X = 0$ correspond à la résonance.

**5. Réponse B.** Un satellite géostationnaire tourne dans le plan de l'équateur, dans le même sens que la Terre et avec la même période (environ 24 h) : il reste fixe pour un observateur terrestre, à altitude constante (environ 36 000 km).
""", [MCU, RLC, GRAV], chapitre=ORG)

_add("bac-c-2024-sc-pc-ex2", r"""
**Exercice 1 (2,75 points)**

**1.1.** Donner les formules semi-développées des composés suivants : ① méthanol ; ② butanal ; ③ acide propanoïque. (0,75 pt)

**1.2.** On fait réagir le composé ① avec le composé ③ pour obtenir un composé organique $E$. Déterminer la formule semi-développée et le nom du composé $E$. (0,5 pt)

**2.** L'hydrolyse d'un ester $C$ de même formule brute que $E$ a fourni un acide carboxylique $A$ et un alcool $B$.

**2.1.** L'analyse élémentaire a permis la détermination de la formule brute de $B$ : $C_3H_8O$. L'oxydation ménagée de $B$ par une solution de permanganate de potassium $(K^+ + MnO_4^-)$ en milieu acide donne un composé $B'$. Ce composé $B'$ réagit avec la DNPH et la liqueur de Fehling. Donner les formules semi-développées de $B$ et de $B'$ puis leurs noms. (1 pt)

**2.2.** Déterminer la formule semi-développée et le nom de $A$ ainsi que ceux de $C$. (0,5 pt)
""", r"""
**1.1.**
- ① Méthanol : $CH_3-OH$.
- ② Butanal : $CH_3-CH_2-CH_2-CHO$.
- ③ Acide propanoïque : $CH_3-CH_2-COOH$.

**1.2.** L'acide ③ et l'alcool ① donnent par estérification un ester et de l'eau :
$CH_3-CH_2-COOH + CH_3-OH \rightleftharpoons CH_3-CH_2-COO-CH_3 + H_2O$.
$E$ : $CH_3-CH_2-COO-CH_3$, le **propanoate de méthyle** (formule brute $C_4H_8O_2$).

**2.1.** $B$ ($C_3H_8O$) est un alcool. Son oxydation ménagée donne $B'$ qui réagit avec la DNPH (groupe carbonyle) et avec la liqueur de Fehling : $B'$ est un **aldéhyde**, donc $B$ est un **alcool primaire**.
- $B$ : $CH_3-CH_2-CH_2-OH$, le **propan-1-ol**.
- $B'$ : $CH_3-CH_2-CHO$, le **propanal**.

**2.2.** L'ester $C$ a la formule brute $C_4H_8O_2$ et son alcool compte 3 atomes de carbone : l'acide $A$ n'a donc qu'un seul atome de carbone.
- $A$ : $HCOOH$, l'**acide méthanoïque**.
- $C$ : $HCOO-CH_2-CH_2-CH_3$, le **méthanoate de propyle**.
""", [], chapitre=ORG,
     note="2.2 : le corrigé officiel nomme l'ester E' au lieu de C ; c'est bien l'ester C de l'énoncé.")

_add("bac-c-2024-sc-pc-ex3", r"""
**Exercice 2 (3,25 points)**

On dispose de cinq béchers qui contiennent des solutions $A$, $B$, $C$, $D$ et $E$ de même concentration $C = 10^{-3}\ \text{mol/L}$ :
$A$ : une solution de chlorure de sodium $NaCl$ ; $B$ : une solution d'hydroxyde de sodium $NaOH$ ; $C$ : une solution d'acide nitrique $HNO_3$ ; $D$ : une solution d'acide benzoïque $C_6H_5COOH$ et $E$ : une solution de méthylamine $CH_3-NH_2$.

**1.** Pour identifier le contenu de chacun des béchers, on mesure le pH de chaque solution après avoir numéroté les béchers. Reproduire et compléter le tableau suivant : (1,25 pt)

| N° du bécher | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| pH | 3 | 10,81 | 11 | 7 | 3,64 |
| Solution | | | | | |

**2.** Calculer les concentrations molaires volumiques des espèces chimiques présentes dans la solution $D$. En déduire le $pK_a$ du couple acide-base correspondant. (1 pt)

**3.** On mélange $10\ \text{mL}$ de la solution $C$ avec $10\ \text{mL}$ de la solution $A$. Calculer le pH du mélange obtenu. (0,5 pt)

**4.** On veut préparer une solution tampon à partir des solutions $B$ et $D$. Quel volume de la solution $B$ faut-il ajouter à $10\ \text{cm}^3$ de la solution $D$ ? Quel sera le pH de cette solution ? (0,5 pt)
""", r"""
**1.** À la même concentration $C = 10^{-3}\ \text{mol/L}$ :
- l'acide fort $HNO_3$ donne $pH = -\log C = 3$ ;
- la base forte $NaOH$ donne $pH = 14 + \log C = 11$ ;
- $NaCl$ est neutre : $pH = 7$ ;
- l'acide faible (acide benzoïque) a un pH supérieur à 3 et la base faible (méthylamine) un pH inférieur à 11.

| N° du bécher | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| pH | 3 | 10,81 | 11 | 7 | 3,64 |
| Solution | $C$ | $E$ | $B$ | $A$ | $D$ |

**2.** Espèces présentes dans $D$ : $H_3O^+$, $OH^-$, $C_6H_5COOH$, $C_6H_5COO^-$ (et l'eau).
$[H_3O^+] = 10^{-pH} = 10^{-3{,}64} \approx 2{,}29 \times 10^{-4}\ \text{mol/L}$ ;
$[OH^-] = 10^{pH - 14} = 10^{-10{,}36} \approx 4{,}37 \times 10^{-11}\ \text{mol/L}$.
Électroneutralité ($[OH^-]$ négligeable) : $[C_6H_5COO^-] \approx [H_3O^+] \approx 2{,}29 \times 10^{-4}\ \text{mol/L}$.
Conservation de la matière : $[C_6H_5COOH] = C - [C_6H_5COO^-] \approx 10^{-3} - 2{,}29 \times 10^{-4} \approx 7{,}71 \times 10^{-4}\ \text{mol/L}$.
$pK_a = pH - \log\dfrac{[C_6H_5COO^-]}{[C_6H_5COOH]} \approx 3{,}64 - \log\dfrac{2{,}29 \times 10^{-4}}{7{,}71 \times 10^{-4}} \approx 4{,}2$.

**3.** La solution $A$ ($NaCl$) est neutre : elle ne fait que diluer l'acide fort.
$[H_3O^+] = \dfrac{CV_C}{V_A + V_C} = \dfrac{10^{-3} \times 10}{20} = 5 \times 10^{-4}\ \text{mol/L}$, d'où $pH = -\log(5 \times 10^{-4}) \approx 3{,}3$.

**4.** La solution tampon s'obtient à la demi-neutralisation de l'acide benzoïque par la soude : $n_a = 2n_b$, soit $CV_D = 2CV_B$, d'où
$V_B = \dfrac{V_D}{2} = \dfrac{10}{2} = 5\ \text{cm}^3$.
On a alors $[C_6H_5COO^-] = [C_6H_5COOH]$ et $pH = pK_a \approx 4{,}2$.
""", [], chapitre=AB,
     note="2 : le corrigé officiel calcule avec pH = 3,65 ([H3O+] = 2,24.10^-4) au lieu de 3,64 donné dans l'énoncé ; le pKa obtenu est le même, 4,2.")

_add("bac-c-2024-sc-pc-ex4", r"""
**Exercice 3 (3,75 points)**

*L'action de la pesanteur est négligeable devant celles des autres actions.*

Une source radioactive ponctuelle émet, suivant un axe $Ox$, un faisceau de particules de charge $q = 2e$ chacune. Ces particules peuvent passer dans la zone ① entre les plaques horizontales d'un condensateur plan. En l'absence de tout champ, les particules frappent en $O$ un écran situé à la distance $a$ de la sortie du condensateur (voir figure).

*D'après la figure :* les particules entrent en $A$ dans la zone ① (condensateur, champ $\vec{E}$ vertical vers le bas et champ $\vec{B}$ dirigé d'avant en arrière) et en sortent en $A'$ ; la zone ② s'étend de $A'$ à l'écran vertical, à la distance $a$ ; le point $M$ de l'écran est au-dessus de $O$, avec $OM = d$.

On soumet alors le faisceau dans la zone ① à un champ électrique uniforme et vertical $\vec{E}$, créé par le condensateur, et à un champ magnétique $\vec{B}$, uniforme, horizontal, perpendiculaire à l'axe $Ox$ et dirigé d'avant en arrière.

**1.** Les particules entrent en $A$ dans le condensateur avec une vitesse $\vec{V}$ parallèle à $Ox$. Donner l'expression de $V$ pour que les particules ne soient pas déviées. Que se passe-t-il si $q$ change de signe ? (0,75 pt)

**2.** Le faisceau horizontal et monocinétique sortant en $A'$ du condensateur est ensuite soumis dans la zone ② à la seule action d'un champ magnétique de mêmes caractéristiques que $\vec{B}$ et vient frapper l'écran au point $M$ tel que $OM = d$.

**2.1.** Montrer que les particules de même rapport $\dfrac{q}{m}$ décrivent des trajectoires circulaires uniformes de même rayon $r$. Exprimer $r$ en fonction de $E$, $B$, $m$ et $q$. Quel effet a le signe de $q$ sur la déviation ? (1,25 pt)

**2.2.** Montrer que $r = \dfrac{d^2 + a^2}{2d}$ et calculer sa valeur. En déduire la valeur du rapport $\dfrac{q}{m}$. (1,25 pt)

**2.3.** Identifier les particules émises. (0,5 pt)

*On donne :* $B = 3{,}2 \times 10^{-2}\ \text{T}$ ; $E = 6{,}38 \times 10^{4}\ \text{V/m}$ ; $a = 50\ \text{cm}$ ; $d = 10\ \text{cm}$ ; la charge élémentaire $e = 1{,}6 \times 10^{-19}\ \text{C}$ ; la masse de l'électron $m_e = 9{,}1 \times 10^{-31}\ \text{kg}$ et les masses du proton et du neutron sont chacune à peu près égale à $1835\,m_e$.
""", r"""
**1.** Dans la zone ①, chaque particule subit la force électrique $\vec{F_e} = q\vec{E}$ et la force magnétique $\vec{F_m} = q\vec{V} \wedge \vec{B}$, toutes deux verticales. Elle n'est pas déviée si $\vec{F_e} + \vec{F_m} = \vec{0}$, soit $qE = qVB$ :
$$V = \frac{E}{B}$$
Cette condition ne dépend pas de $q$ : si $q$ change de signe, les deux forces changent de sens ensemble et restent opposées, la particule n'est toujours pas déviée.

**2.1.** Dans la zone ②, seule agit la force magnétique $\vec{F} = q\vec{V} \wedge \vec{B}$, perpendiculaire à $\vec{V}$ : sa puissance est nulle, la valeur $V$ de la vitesse reste constante. La deuxième loi de Newton projetée sur la normale donne
$|q|VB = m\dfrac{V^2}{r}$, soit $r = \dfrac{mV}{|q|B}$, constant : le mouvement est circulaire uniforme.
Avec $V = \dfrac{E}{B}$ :
$$r = \frac{mE}{|q|B^2}$$
Toutes les particules ont la même vitesse $V = \dfrac{E}{B}$ (filtre de vitesse) : celles de même rapport $\dfrac{q}{m}$ ont donc le même rayon $r$.
Le signe de $q$ fixe le sens de la force magnétique : des particules de charges opposées sont déviées de part et d'autre de l'axe $Ox$.

**2.2.** Soit $O'$ le centre de la trajectoire, sur la verticale de $A'$, et $M'$ le projeté de $M$ sur cette verticale. Dans le triangle $O'M'M$ rectangle en $M'$ : $O'M = r$, $M'M = a$ et $O'M' = r - d$. Le théorème de Pythagore donne
$r^2 = (r - d)^2 + a^2 = r^2 - 2rd + d^2 + a^2$, soit $2rd = d^2 + a^2$ :
$$r = \frac{d^2 + a^2}{2d} = \frac{0{,}1^2 + 0{,}5^2}{2 \times 0{,}1} = 1{,}3\ \text{m}$$
Alors $\dfrac{q}{m} = \dfrac{E}{rB^2} = \dfrac{6{,}38 \times 10^4}{1{,}3 \times (3{,}2 \times 10^{-2})^2} \approx 4{,}8 \times 10^{7}\ \text{C/kg}$.

**2.3.** $m = \dfrac{q}{4{,}8 \times 10^{7}} = \dfrac{2 \times 1{,}6 \times 10^{-19}}{4{,}8 \times 10^{7}} \approx 6{,}68 \times 10^{-27}\ \text{kg}$.
Le nombre de nucléons est $A = \dfrac{m}{1835\,m_e} \approx \dfrac{6{,}68 \times 10^{-27}}{1835 \times 9{,}1 \times 10^{-31}} \approx 4$.
Une charge $2e$ et 4 nucléons : les particules émises sont des **noyaux d'hélium** ${}^4_2He$ (particules $\alpha$).
""", [LAP], chapitre=MCU,
     note="Disposition de la figure décrite d'après le corrigé officiel (triangle O'M'M).")

_add("bac-c-2024-sc-pc-ex5", r"""
**Exercice 4 (4 points)**

Afin de déterminer les longueurs d'onde $\lambda$ de certaines radiations monochromatiques émises par une source de lumière blanche, on réalise l'expérience des fentes d'Young en interposant à chaque fois un filtre entre le plan des deux fentes d'Young $F_1$ et $F_2$ et la fente source $F$. Les fentes $F_1$ et $F_2$ sont distantes de $a = 1\ \text{mm}$ et les franges d'interférence sont observées sur un écran $(E)$ placé à la distance $D = 1\ \text{m}$ du plan des fentes $F_1$ et $F_2$.

Pour chaque filtre on mesure l'interfrange $i$. Les résultats sont rassemblés dans le tableau :

| N° du filtre | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| $i$ ($10^{-4}$ m) | 4,7 | 5,2 | 6 | 6,5 |
| $\lambda$ ($10^{-6}$ m) | | | | |
| Couleur du filtre | | | | |

**1.** Définir l'interfrange $i$ et donner son expression. (0,5 pt)

**2.** Reproduire et compléter le tableau sachant que les domaines de longueurs d'onde des radiations visibles de la lumière blanche sont (en µm) : violet de 0,4 à 0,45 ; bleu de 0,45 à 0,5 ; vert de 0,5 à 0,57 ; jaune de 0,57 à 0,59 ; orange de 0,59 à 0,61 ; rouge de 0,61 à 0,75 (ultraviolet en dessous de 0,4, infrarouge au-delà de 0,75). (1 pt)

**3.** Calculer l'abscisse du milieu de la 2ᵉ frange brillante du système de franges donné par la radiation correspondant au filtre n°2 sachant que la frange centrale brillante coïncide avec le point $O$. (0,75 pt)

**4.** Le filtre est supprimé et la source $F$ émet toujours une lumière blanche.

**4.1.** Décrire ce qu'on observe sur l'écran $E$. (0,5 pt)

**4.2.** On place la fente d'un spectroscope en un point $M$ d'abscisse $x = 3\ \text{mm}$. Préciser le nombre des franges brillantes observées en ce point et leurs longueurs d'onde. (1,25 pt)
""", r"""
**1.** L'interfrange $i$ est la distance entre les milieux de deux franges consécutives de même nature (deux franges brillantes ou deux franges sombres). Son expression est
$$i = \frac{\lambda D}{a}$$

**2.** $\lambda = \dfrac{a\,i}{D} = \dfrac{10^{-3} \times i}{1}$, soit $\lambda = i \times 10^{-3}$ :

| N° du filtre | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| $i$ ($10^{-4}$ m) | 4,7 | 5,2 | 6 | 6,5 |
| $\lambda$ ($10^{-6}$ m) | 0,47 | 0,52 | 0,6 | 0,65 |
| Couleur du filtre | bleu | vert | orange | rouge |

**3.** Les franges brillantes sont aux abscisses $x_k = k\dfrac{\lambda D}{a}$ ; la frange centrale correspond à $k = 0$, la 2ᵉ frange brillante à $k = 2$ :
$x_2 = \dfrac{2\lambda_2 D}{a} = \dfrac{2 \times 0{,}52 \times 10^{-6} \times 1}{10^{-3}} = 1{,}04 \times 10^{-3}\ \text{m} = 1{,}04\ \text{mm}$.

**4.1.** On observe une frange centrale brillante blanche, entourée de quelques franges irisées (colorées) ; plus loin, les franges des différentes couleurs se superposent et l'écran paraît uniformément blanchâtre : c'est le « blanc d'ordre supérieur ».

**4.2.** En $M$, une radiation donne une frange brillante si $x = k\dfrac{\lambda D}{a}$, soit $\lambda = \dfrac{a\,x}{kD} = \dfrac{10^{-3} \times 3 \times 10^{-3}}{k \times 1} = \dfrac{3 \times 10^{-6}}{k}\ \text{m}$.
Elle est visible si $0{,}4 \times 10^{-6} \le \dfrac{3 \times 10^{-6}}{k} \le 0{,}75 \times 10^{-6}$, soit $4 \le k \le 7{,}5$ : $k \in \{4, 5, 6, 7\}$.
On observe **4 franges brillantes**, de longueurs d'onde :
- $k = 4$ : $\lambda = 0{,}75\ \text{µm}$ ;
- $k = 5$ : $\lambda = 0{,}6\ \text{µm}$ ;
- $k = 6$ : $\lambda = 0{,}5\ \text{µm}$ ;
- $k = 7$ : $\lambda \approx 0{,}43\ \text{µm}$.
""", [], chapitre=OPT,
     note="2 : domaines de couleurs de l'énoncé recopiés depuis l'axe gradué du sujet.")

_add("bac-c-2024-sc-pc-ex6", r"""
**Exercice 5 (3,75 points)**

*On donne :* la célérité de la lumière $C = 3 \times 10^{8}\ \text{m/s}$ ; $e = 1{,}6 \times 10^{-19}\ \text{C}$.

**1.** Définir l'effet photoélectrique. (0,75 pt)

**2.** Le dispositif de la figure 1 représente une cellule photoélectrique constituée d'une cathode métallique $(C)$ éclairée par une source lumineuse, d'une anode $(A)$ et d'un générateur $G$ de tension variable. Un filtre placé devant cette source ne laisse passer qu'une radiation monochromatique de longueur d'onde $\lambda$ (voir figure 1).

Quand on ferme l'interrupteur $(K)$ le microampèremètre (µA) indique un courant d'intensité $I$ et le voltmètre $(V)$ une tension $U_{AC} = V_A - V_C$.

**2.1.** Soit $U_0$ la valeur de $U_{AC}$ qui annule le courant ; elle est appelée potentiel d'arrêt. Pour différentes longueurs d'onde, on mesure à chaque fois $U_0$. Montrer que $U_0 = -\dfrac{hC}{e}\left(\dfrac{1}{\lambda}\right) + \dfrac{hC}{e\lambda_0}$ où $h$ représente la constante de Planck et $\lambda_0$ la longueur d'onde seuil caractéristique du métal. (0,75 pt)

**2.2.** On trace la courbe $U_0 = f\left(\dfrac{1}{\lambda}\right)$ donnée par la figure 2. Déduire la valeur de $h$ et celle de $\lambda_0$. (1,5 pt)

*D'après la figure 2 :* $U_0$ (en V) en fonction de $\dfrac{1}{\lambda}$ (en $\text{m}^{-1}$) est une droite décroissante qui coupe l'axe des ordonnées à $U_0 = 2{,}3\ \text{V}$ et l'axe des abscisses à $\dfrac{1}{\lambda} = 1{,}85 \times 10^{6}\ \text{m}^{-1}$.

**3.** Le filtre utilisé correspond à une radiation monochromatique de longueur d'onde $\lambda_1 = 0{,}6\ \text{µm}$. La puissance lumineuse reçue par le métal est alors $P = 1{,}04 \times 10^{-3}\ \text{W}$. En agissant sur le générateur $(G)$, on constate qu'à partir d'une certaine tension $U_{AC}$, le microampèremètre indique une intensité $I_S$ qui reste inchangée. Comment appelle-t-on $I_S$ ? Calculer sa valeur sachant que le rendement quantique est $\rho = 10^{-2}$.

On rappelle que : $\rho = \dfrac{\text{nombre } n \text{ d'électrons émis par la cathode en une seconde}}{\text{nombre } N \text{ de photons reçus par la cathode en une seconde}}$. (0,75 pt)
""", r"""
**1.** L'effet photoélectrique est l'émission d'électrons par un métal convenablement éclairé, c'est-à-dire éclairé par une radiation de fréquence supérieure à la fréquence seuil du métal.

**2.1.** Un photon d'énergie $W = h\nu = \dfrac{hC}{\lambda}$ extrait un électron si $W > W_0 = \dfrac{hC}{\lambda_0}$ ; l'électron sort de la cathode avec l'énergie cinétique maximale $E_{cC} = W - W_0$.
Théorème de l'énergie cinétique entre la cathode et l'anode : $E_{cA} - E_{cC} = W(\vec{F}) = -eU_{AC}$.
Le courant s'annule quand les électrons les plus rapides arrivent à l'anode avec une vitesse nulle : $E_{cA} = 0$ pour $U_{AC} = U_0$, d'où $U_0 = -\dfrac{E_{cC}}{e}$, soit
$$U_0 = -\frac{W - W_0}{e} = -\frac{hC}{e}\left(\frac{1}{\lambda}\right) + \frac{hC}{e\lambda_0}$$

**2.2.** La courbe est une droite $U_0 = a\left(\dfrac{1}{\lambda}\right) + b$ avec
$a = \dfrac{0 - 2{,}3}{1{,}85 \times 10^{6} - 0} \approx -1{,}243 \times 10^{-6}\ \text{V}\cdot\text{m}$ et $b = 2{,}3\ \text{V}$.
Par identification, $-\dfrac{hC}{e} = a$, d'où
$h = \dfrac{|a|\,e}{C} \approx \dfrac{1{,}243 \times 10^{-6} \times 1{,}6 \times 10^{-19}}{3 \times 10^{8}} \approx 6{,}63 \times 10^{-34}\ \text{J}\cdot\text{s}$.
Et $b = \dfrac{hC}{e\lambda_0}$ : le seuil correspond à $U_0 = 0$, c'est-à-dire à $\dfrac{1}{\lambda_0} = 1{,}85 \times 10^{6}\ \text{m}^{-1}$, d'où
$\lambda_0 = \dfrac{hC}{eb} \approx \dfrac{6{,}63 \times 10^{-34} \times 3 \times 10^{8}}{1{,}6 \times 10^{-19} \times 2{,}3} \approx 0{,}54 \times 10^{-6}\ \text{m} = 0{,}54\ \text{µm}$.

**3.** $I_S$ est l'**intensité du courant de saturation** : tous les électrons émis par la cathode atteignent l'anode.
En une durée $t$ : $n = \dfrac{I_S\,t}{e}$ électrons émis et $N = \dfrac{P\,t}{hC/\lambda_1} = \dfrac{P\,t\,\lambda_1}{hC}$ photons reçus. Donc
$\rho = \dfrac{n}{N} = \dfrac{I_S\,hC}{e\,P\,\lambda_1}$, d'où $I_S = \dfrac{\rho\,e\,P\,\lambda_1}{hC}$.
$I_S \approx \dfrac{10^{-2} \times 1{,}6 \times 10^{-19} \times 1{,}04 \times 10^{-3} \times 0{,}6 \times 10^{-6}}{6{,}63 \times 10^{-34} \times 3 \times 10^{8}} \approx 5 \times 10^{-6}\ \text{A}$.

*Remarque :* avec les valeurs de la figure 2, $\lambda_0 \approx 0{,}54\ \text{µm}$ ; la radiation $\lambda_1 = 0{,}6\ \text{µm}$ a une longueur d'onde supérieure au seuil et ne devrait donc pas, en toute rigueur, provoquer d'émission. Le sujet et le corrigé officiel font néanmoins le calcul ci-dessus, qui est la réponse attendue.
""", [], chapitre=PHOTO,
     note="3 : incohérence du sujet, λ1 = 0,6 µm est supérieure au seuil λ0 ≈ 0,54 µm trouvé en 2.2 ; le calcul de Is est fait comme le corrigé officiel et l'incohérence est signalée à l'élève.")


# ═════════════════════════════ D 2024 — session normale ═══════════════════════
# L'exercice 1 et la plus grande partie de l'exercice 3 sont ceux de la série C
# (même session) : on reprend leurs textes et on applique les différences du sujet D.

_add("bac-d-2024-sn-pc-ex1", r"""
**QCM (2,5 points)**

Indiquer pour chaque numéro de question la ou les réponse(s) exacte(s).

**1.** L'expression de la vitesse de formation $v(P)$ d'un produit $P$ est : (A) $v(P) = \dfrac{1}{V}\dfrac{dx}{dt}$ ; (B) $v(P) = \dfrac{dn(P)}{dt}$ ; (C) $v(P) = \dfrac{d[P]}{dt}$.

**2.** La déshydratation intramoléculaire d'un alcool : (A) donne un étheroxyde ; (B) donne un alcène ; (C) donne un aldéhyde.

**3.** La valeur du pH d'un acide faiblement ionisé de concentration $C$ est donnée en fonction du $pK_a$ par : (A) $pH = 2(pK_a + \log C)$ ; (B) $pH = \dfrac{1}{2}(pK_a - \log C)$ ; (C) $pH = \dfrac{1}{2}(pK_a + \log C)$.

**4.** Un électron ne peut être arraché d'un métal par effet photoélectrique que si : (A) la fréquence $\nu$ du rayonnement incident est supérieure à la fréquence seuil $\nu_0$ ; (B) la longueur d'onde $\lambda$ du rayonnement incident est inférieure à la longueur d'onde seuil $\lambda_0$ ; (C) l'énergie $W$ du rayonnement incident est inférieure au travail $W_0$ d'extraction.

**5.** La valeur de la constante de Rydberg est : (A) $R_H \approx 1{,}09 \times 10^{7}\ \text{m}^{-1}$ ; (B) $R_H \approx 13{,}6\ \text{eV}$ ; (C) $R_H \approx 1{,}6 \times 10^{-19}\ \text{J}$.
""", r"""
**1. Réponse B.** La vitesse de formation de $P$ est la dérivée de sa quantité de matière : $v(P) = \dfrac{dn(P)}{dt}$. La réponse C, $\dfrac{d[P]}{dt}$, est la vitesse *volumique* de formation ; la réponse A est la vitesse volumique de la réaction.

**2. Réponse B.** La déshydratation intramoléculaire (une seule molécule d'alcool perd une molécule d'eau) donne un alcène. L'étheroxyde vient de la déshydratation intermoléculaire de deux molécules d'alcool ; un aldéhyde s'obtient par oxydation ménagée d'un alcool primaire.

**3. Réponse B.** Pour un acide faiblement ionisé, $[A^-] \approx [H_3O^+]$ et $[AH] \approx C$, donc $K_a = \dfrac{[H_3O^+]^2}{C}$, d'où $pH = \dfrac{1}{2}(pK_a - \log C)$.

**4. Réponses A et B.** L'extraction a lieu si l'énergie du photon dépasse le travail d'extraction : $h\nu > h\nu_0$, soit $\nu > \nu_0$, soit encore $\lambda = \dfrac{c}{\nu} < \lambda_0$. Si $W < W_0$ (réponse C), aucun électron n'est extrait.

**5. Réponse A.** La constante de Rydberg de la formule $\dfrac{1}{\lambda} = R_H\left(\dfrac{1}{n^2} - \dfrac{1}{p^2}\right)$ vaut $R_H \approx 1{,}09 \times 10^{7}\ \text{m}^{-1}$. $13{,}6\ \text{eV}$ est l'énergie d'ionisation de l'atome d'hydrogène, et $1{,}6 \times 10^{-19}\ \text{J}$ vaut $1\ \text{eV}$.
""", [ORG, AB, PHOTO, OPT], chapitre=CIN)


def _points(texte: str, points: list[str]) -> str:
    """Remplace dans l'ordre les barèmes « (… pt) » d'un énoncé par ceux du sujet D."""
    morceaux = re.split(r"\((?:\d+(?:\{,\}\d+)?|\d+,\d+) pts?\)", texte)
    assert len(morceaux) == len(points) + 1, (len(morceaux), len(points))
    return "".join(m + (f"({points[i]})" if i < len(points) else "") for i, m in enumerate(morceaux))


_ex1_c = ENONCES["bac-c-2024-sn-pc-ex2"]
_add("bac-d-2024-sn-pc-ex2",
     _points(_ex1_c["enonce"].replace("**Exercice 1 (3,5 points)**", "**Exercice 1 (4 points)**")
             .replace(r"$M(O) = 16\ \text{g/mol}$ ;", r"$M(O) = 16\ \text{g/mol}$ ; $M(Na) = 23\ \text{g/mol}$ ;"),
             ["0,25 pt", "0,75 pt", "0,5 pt", "0,5 pt", "0,5 pt", "0,5 pt", "0,5 pt", "0,5 pt"]),
     CORRECTIONS["bac-c-2024-sn-pc-ex2"]["correction"], _ex1_c["chapitres"], chapitre=_ex1_c["chapitre"],
     note="Même exercice que l'exercice 1 de la série C (session normale 2024) ; le sujet D donne en plus M(Na) = 23 g/mol.")

_add("bac-d-2024-sn-pc-ex3", r"""
**Exercice 2 (3,5 points)**

**1.** On considère un système chimique constitué à l'instant initial d'un volume $V_1 = 40\ \text{mL}$ d'une solution aqueuse de peroxodisulfate de sodium $(2Na^+ + S_2O_8^{2-})$ et d'un volume $V_2 = 60\ \text{mL}$ d'une solution aqueuse d'iodure de potassium $(K^+ + I^-)$. Les deux solutions ont la même concentration molaire $C = 2 \times 10^{-1}\ \text{mol/L}$.

**1.1.** Écrire l'équation de la réaction qui se déroule. On donne les couples : $S_2O_8^{2-}/SO_4^{2-}$ et $I_2/I^-$. (0,5 pt)

**1.2.** Calculer les quantités de matière des réactifs initialement introduits. Préciser le réactif limitant. (1 pt)

**1.3.** Dresser le tableau d'avancement molaire du système chimique. (0,5 pt)

**2.** À diverses dates, on effectue des prélèvements que l'on refroidit rapidement dans de la glace fondante. On dose ensuite le diiode formé. On obtient les résultats rassemblés dans le tableau :

| $t$ (s) | 20 | 30 | 40 | 50 | 70 | 90 | 100 | 130 | 155 |
|---|---|---|---|---|---|---|---|---|---|
| $[I_2]$ ($10^{-2}$ mol/L) | 2,25 | 3 | 3,75 | 4,3 | 4,8 | 5,4 | 5,5 | 5,65 | 5,93 |

Les valeurs expérimentales du tableau ont permis de tracer la courbe $[I_2] = f(t)$.
*D'après la figure :* la courbe croît en s'incurvant vers la valeur limite $6 \times 10^{-2}\ \text{mol/L}$ ; la tangente tracée au point d'abscisse $t = 45\ \text{s}$ passe par les points $(10\ \text{s} ; 2{,}25 \times 10^{-2}\ \text{mol/L})$ et $(50\ \text{s} ; 4{,}25 \times 10^{-2}\ \text{mol/L})$.

**2.1.** Donner l'expression de la vitesse de la réaction en fonction de la concentration $[I_2]$ en diiode. (0,5 pt)

**2.2.** En utilisant la courbe proposée, déterminer la vitesse de la réaction à la date $t = 45\ \text{s}$. (0,5 pt)

**2.3.** Définir le temps de demi-réaction. Déterminer graphiquement sa valeur pour cette réaction. (0,5 pt)

**3.** Indiquer quelle est l'influence de la température du système et de la concentration initiale des réactifs sur la vitesse de réaction, ainsi que sur le temps de demi-réaction. (0,5 pt)
""", r"""
**1.1.** Demi-équations : $S_2O_8^{2-} + 2e^- \rightarrow 2SO_4^{2-}$ et $2I^- \rightarrow I_2 + 2e^-$. Bilan :
$$S_2O_8^{2-} + 2I^- \rightarrow 2SO_4^{2-} + I_2$$

**1.2.** $n(S_2O_8^{2-})_0 = CV_1 = 0{,}2 \times 40 \times 10^{-3} = 8 \times 10^{-3}\ \text{mol}$ ;
$n(I^-)_0 = CV_2 = 0{,}2 \times 60 \times 10^{-3} = 1{,}2 \times 10^{-2}\ \text{mol}$.
On compare $\dfrac{n(S_2O_8^{2-})_0}{1} = 8 \times 10^{-3}\ \text{mol}$ et $\dfrac{n(I^-)_0}{2} = 6 \times 10^{-3}\ \text{mol}$ : le plus petit rapport est celui des ions iodure, **$I^-$ est le réactif limitant** et $x_{max} = 6 \times 10^{-3}\ \text{mol}$.

**1.3.** Tableau d'avancement (quantités en mol) :

| État | Avancement | $S_2O_8^{2-}$ | $2I^-$ | $2SO_4^{2-}$ | $I_2$ |
|---|---|---|---|---|---|
| Initial | $0$ | $8 \times 10^{-3}$ | $1{,}2 \times 10^{-2}$ | $0$ | $0$ |
| Intermédiaire | $x$ | $8 \times 10^{-3} - x$ | $1{,}2 \times 10^{-2} - 2x$ | $2x$ | $x$ |
| Final | $x_{max} = 6 \times 10^{-3}$ | $2 \times 10^{-3}$ | $0$ | $1{,}2 \times 10^{-2}$ | $6 \times 10^{-3}$ |

**2.1.** La vitesse de la réaction est $V_R = \dfrac{dx}{dt}$. Or $x = n(I_2) = [I_2] \times V_S$ avec $V_S = V_1 + V_2 = 0{,}1\ \text{L}$, d'où
$$V_R = V_S\,\frac{d[I_2]}{dt}$$

**2.2.** À $t = 45\ \text{s}$, $\dfrac{d[I_2]}{dt}$ est le coefficient directeur de la tangente :
$\dfrac{d[I_2]}{dt} = \dfrac{(4{,}25 - 2{,}25) \times 10^{-2}}{50 - 10} = 5 \times 10^{-4}\ \text{mol}\cdot\text{L}^{-1}\cdot\text{s}^{-1}$, donc
$V_R = 0{,}1 \times 5 \times 10^{-4} = 5 \times 10^{-5}\ \text{mol/s}$.

**2.3.** Le temps de demi-réaction $t_{1/2}$ est la durée au bout de laquelle l'avancement atteint la moitié de sa valeur finale : $x(t_{1/2}) = \dfrac{x_f}{2}$.
Ici $x_f = x_{max}$, donc $[I_2](t_{1/2}) = \dfrac{1}{2} \times \dfrac{6 \times 10^{-3}}{0{,}1} = 3 \times 10^{-2}\ \text{mol/L}$, valeur atteinte à $t_{1/2} = 30\ \text{s}$ (tableau et courbe).

**3.** Une élévation de la température et une augmentation de la concentration initiale des réactifs sont des facteurs cinétiques : elles augmentent la vitesse de la réaction et diminuent le temps de demi-réaction.
""", [], chapitre=CIN,
     note="2.2 : les deux points de la tangente sont lus avec le corrigé officiel ; l'abscisse 10 s du premier point, masquée sur le scan du corrigé, est déduite de la pente 5.10^-4 mol/L/s cohérente avec le tableau. "
          "2.3 : le corrigé officiel écrit t1/2 = 30 min au lieu de 30 s (les dates du tableau sont en secondes).")

_ex3_c = ENONCES["bac-c-2024-sn-pc-ex4"]
_enonce_d_ex3 = (
    _ex3_c["enonce"]
    .replace("**Exercice 3 (4,5 points)**", "**Exercice 3 (6 points)**")
    .replace("comme l'indique la figure 3 :", "comme l'indique la figure 4 :")
    .replace("**2.1.** Montrer que le mouvement", "**2.1.** Calculer l'allongement du ressort à l'équilibre puis montrer que le mouvement")
    .replace("**2.** Le ressort précédent", r"""**1.3.** On remplace le générateur par un fil conducteur de résistance $R = 2\ \Omega$ et on supprime le ressort (figure 3). De la gauche vers la droite, on déplace la tige de résistance $r = 1\ \Omega$ à la vitesse constante $V = 6\ \text{m/s}$. Calculer la force électromotrice (f.é.m) induite $e$ et l'intensité du courant induit. Préciser le sens de ce courant. (1 pt)
*D'après la figure 3 :* le circuit (rails, fil et tige) est orienté par une flèche $\oplus$ ; ce sens positif traverse la tige de $M$ vers $N$.

**2.** Le ressort précédent""", 1)
)
_enonce_d_ex3 = _points(_enonce_d_ex3, ["1 pt", "0,5 pt", "1 pt", "1 pt", "0,5 pt", "1 pt", "0,5 pt", "0,5 pt"])
_corr_d_ex3 = (
    CORRECTIONS["bac-c-2024-sn-pc-ex4"]["correction"]
    .replace("**2.1.** Axe $x'x$", r"""**1.3.** La tige se déplace vers la droite : la surface du circuit balayée par le champ varie de $\ell V$ par seconde, donc le flux $\Phi = BS$ varie et un courant induit apparaît. La valeur de la f.é.m induite est
$|e| = \left|\dfrac{d\Phi}{dt}\right| = B\ell V = 0{,}8 \times 0{,}1 \times 6 = 0{,}48\ \text{V}$.
Avec l'orientation de la figure 3, comme le corrigé officiel, $e = +0{,}48\ \text{V}$ et
$i = \dfrac{e}{R + r} = \dfrac{0{,}48}{2 + 1} = 0{,}16\ \text{A}$.
$e > 0$ : le courant circule dans le sens positif choisi, c'est-à-dire dans la tige de $M$ vers $N$.

**2.1.** Axe $x'x$""", 1)
    .replace("À l'équilibre, $\\vec{P} + \\vec{T_0} = \\vec{0}$ : $mg = K\\Delta\\ell$.",
             "À l'équilibre, $\\vec{P} + \\vec{T_0} = \\vec{0}$ : $mg = K\\Delta\\ell$, d'où l'allongement $\\Delta\\ell = \\dfrac{mg}{K} = \\dfrac{0{,}025 \\times 10}{40} = 6{,}25 \\times 10^{-3}\\ \\text{m}$.", 1)
)
assert "**1.3.**" in _corr_d_ex3 and "6{,}25 \\times 10^{-3}\\ \\text{m}$." in _corr_d_ex3.split("**2.2.**")[0]
_add("bac-d-2024-sn-pc-ex4", _enonce_d_ex3, _corr_d_ex3, _ex3_c["chapitres"] + [IND], chapitre=_ex3_c["chapitre"],
     note="Reprend l'exercice 3 de la série C (session normale 2024) avec la question 1.3 en plus. "
          "1.3 : sens positif de la figure 3 décrit d'après le corrigé officiel (courant de M vers N). "
          "Comme pour la série C : induction négligée en 1.1, g = 10 N/kg ajouté, Em ≈ 50,8 mJ (corrigé : 50,845 mJ).")


# ═════════════════════════ D 2024 — session complémentaire ════════════════════
# Ici la base numérote les exercices sans le QCM : ex1 = exercice 1, …, ex4 = exercice 4
# (ex3, le motard, est dans pc_cinematique). Le QCM, sans place dans la base, devient ex5.

_add("bac-d-2024-sc-pc-ex1", r"""
**Exercice 1 (4,25 points)**

**1.1.** Donner les noms systématiques des composés de formules semi-développées suivantes : ① $CH_3-CH(OH)-CH_3$ ; ② $HCOOH$ ; ③ $CH_3-CO-CH_2-CH_3$. (0,75 pt)

**1.2.** On fait réagir le composé ① avec le composé ②. Écrire l'équation de cette réaction et donner le nom du composé organique obtenu. (0,5 pt)

**2.** L'hydrolyse d'un ester $E$ a fourni un acide carboxylique $A$ et un alcool $B$.

**2.1.** Détermination de la formule de $A$ : sachant que la masse molaire moléculaire du composé $A$ est $M = 60\ \text{g/mol}$, déterminer sa formule brute, sa formule semi-développée et son nom. (0,75 pt)

**2.2.** Détermination de la formule de l'alcool $B$. L'analyse élémentaire a permis la détermination de la formule brute de $B$ : $C_4H_{10}O$.

**2.2.1.** L'oxydation ménagée de $B$ par une solution de permanganate de potassium $(K^+ + MnO_4^-)$ en milieu acide donne un composé $B'$. Ce composé $B'$ réagit avec une solution de DNPH et avec le réactif de Schiff. Préciser la classe de $B$. Donner les formules semi-développées de $B$ et de $B'$ sachant qu'elles sont ramifiées ainsi que leurs noms. (1,25 pt)

**2.2.2.** Donner les formules semi-développées d'un isomère de position et d'un isomère de chaîne de $B$. (0,5 pt)

**2.3.** En déduire la formule semi-développée et le nom de l'ester $E$. (0,5 pt)

*On donne : $H = 1\ \text{g/mol}$ ; $C = 12\ \text{g/mol}$ ; $O = 16\ \text{g/mol}$.*
""", r"""
**1.1.** ① $CH_3-CH(OH)-CH_3$ : **propan-2-ol** ; ② $HCOOH$ : **acide méthanoïque** ; ③ $CH_3-CO-CH_2-CH_3$ : **butanone** (butan-2-one).

**1.2.** C'est une estérification (lente, limitée, athermique) :
$$HCOOH + CH_3-CH(OH)-CH_3 \rightleftharpoons HCOO-CH(CH_3)-CH_3 + H_2O$$
L'ester obtenu est le **méthanoate de 1-méthyléthyle** (méthanoate d'isopropyle).

**2.1.** Un acide carboxylique saturé a pour formule $C_nH_{2n}O_2$, donc $M = 12n + 2n + 32 = 14n + 32$.
$14n + 32 = 60 \Rightarrow n = \dfrac{60 - 32}{14} = 2$.
Formule brute $C_2H_4O_2$ ; formule semi-développée $CH_3-COOH$ : **acide éthanoïque**.

**2.2.1.** $B'$ réagit avec la DNPH (c'est un composé carbonylé) et avec le réactif de Schiff (c'est un aldéhyde). Un alcool dont l'oxydation ménagée donne un aldéhyde est un **alcool primaire**.
Parmi les alcools primaires de formule $C_4H_{10}O$, le seul ramifié est
$B$ : $CH_3-CH(CH_3)-CH_2-OH$, **2-méthylpropan-1-ol** ;
$B'$ : $CH_3-CH(CH_3)-CHO$, **2-méthylpropanal**.

**2.2.2.** Isomère de position (même chaîne, groupe $-OH$ déplacé) : $CH_3-C(OH)(CH_3)-CH_3$, 2-méthylpropan-2-ol.
Isomère de chaîne (chaîne carbonée différente, groupe $-OH$ toujours en bout de chaîne) : $CH_3-CH_2-CH_2-CH_2-OH$, butan-1-ol.

**2.3.** L'ester $E$ provient de l'acide $A$ ($CH_3-COOH$) et de l'alcool $B$ :
$E$ : $CH_3-COO-CH_2-CH(CH_3)-CH_3$, **éthanoate de 2-méthylpropyle**.
""", [], chapitre=ORG,
     note="2.2.2 : pour l'isomère de chaîne, le corrigé officiel donne le butan-2-ol, dont la chaîne et la position du groupe OH changent toutes les deux ; on donne le butan-1-ol, qui ne change que la chaîne.")

_add("bac-d-2024-sc-pc-ex2", r"""
**Exercice 2 (3,5 points)**

On dispose de cinq béchers qui contiennent des solutions $A$, $B$, $C$, $D$ et $E$ de même concentration $C = 10^{-3}\ \text{mol/L}$ :
$A$ : une solution de chlorure de sodium $NaCl$ ; $B$ : une solution d'hydroxyde de sodium $NaOH$ ; $C$ : une solution d'acide nitrique $HNO_3$ ; $D$ : une solution d'acide benzoïque $C_6H_5COOH$ et $E$ : une solution de méthylamine $CH_3-NH_2$.

**1.** Pour identifier le contenu de chacun des béchers, on mesure le pH de chaque solution après avoir numéroté les béchers. Reproduire et compléter le tableau suivant : (1,25 pt)

| N° du bécher | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| pH | 3 | 10,81 | 11 | 7 | 3,65 |
| Solution | | | | | |

**2.** Calculer les concentrations molaires volumiques des espèces chimiques présentes dans la solution $D$. En déduire le $pK_a$ du couple acide-base correspondant. (1 pt)

**3.** Trouver la relation liant un volume $V_B$ de la solution $B$ et un volume $V_C$ de la solution $C$ pour obtenir un mélange de $pH = 7$. (0,25 pt)

**4.** On mélange $10\ \text{mL}$ de la solution $C$ avec $10\ \text{mL}$ de la solution $A$. Calculer le pH du mélange obtenu. (0,5 pt)

**5.** On veut préparer une solution tampon à partir des solutions $B$ et $D$. Quel volume de la solution $B$ faut-il ajouter à $10\ \text{cm}^3$ de la solution $D$ ? Quel sera le pH de cette solution ? (0,5 pt)
""", r"""
**1.** À la même concentration $C = 10^{-3}\ \text{mol/L}$ :
- l'acide fort $HNO_3$ donne $pH = -\log C = 3$ ;
- la base forte $NaOH$ donne $pH = 14 + \log C = 11$ ;
- $NaCl$ est neutre : $pH = 7$ ;
- l'acide faible (acide benzoïque) a un pH supérieur à 3 et la base faible (méthylamine) un pH inférieur à 11.

| N° du bécher | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| pH | 3 | 10,81 | 11 | 7 | 3,65 |
| Solution | $C$ | $E$ | $B$ | $A$ | $D$ |

**2.** Espèces présentes dans $D$ : $H_3O^+$, $OH^-$, $C_6H_5COOH$, $C_6H_5COO^-$ (et l'eau).
$[H_3O^+] = 10^{-pH} = 10^{-3{,}65} \approx 2{,}24 \times 10^{-4}\ \text{mol/L}$ ;
$[OH^-] = 10^{pH - 14} = 10^{-10{,}35} \approx 4{,}47 \times 10^{-11}\ \text{mol/L}$.
Électroneutralité ($[OH^-]$ négligeable) : $[C_6H_5COO^-] \approx [H_3O^+] \approx 2{,}24 \times 10^{-4}\ \text{mol/L}$.
Conservation de la matière : $[C_6H_5COOH] = C - [C_6H_5COO^-] \approx 10^{-3} - 2{,}24 \times 10^{-4} \approx 7{,}76 \times 10^{-4}\ \text{mol/L}$.
$pK_a = pH - \log\dfrac{[C_6H_5COO^-]}{[C_6H_5COOH]} \approx 3{,}65 - \log\dfrac{2{,}24 \times 10^{-4}}{7{,}76 \times 10^{-4}} \approx 4{,}19 \approx 4{,}2$.

**3.** Le mélange d'un acide fort et d'une base forte a un $pH = 7$ à l'équivalence : $n(H_3O^+) = n(OH^-)$, soit $CV_C = CV_B$. Les deux solutions ayant la même concentration :
$$V_B = V_C$$

**4.** La solution $A$ ($NaCl$) est neutre : elle ne fait que diluer l'acide fort.
$[H_3O^+] = \dfrac{CV_C}{V_A + V_C} = \dfrac{10^{-3} \times 10}{20} = 5 \times 10^{-4}\ \text{mol/L}$, d'où $pH = -\log(5 \times 10^{-4}) \approx 3{,}3$.

**5.** La solution tampon s'obtient à la demi-neutralisation de l'acide benzoïque par la soude : $n_a = 2n_b$, soit $CV_D = 2CV_B$, d'où
$V_B = \dfrac{V_D}{2} = \dfrac{10}{2} = 5\ \text{cm}^3$.
On a alors $[C_6H_5COO^-] = [C_6H_5COOH]$ et $pH = pK_a \approx 4{,}2$.
""", [], chapitre=AB,
     note="Même exercice que l'exercice 2 de la série C (session complémentaire 2024), avec ici pH = 3,65 pour le bécher 5 et la question 3 en plus.")

_opt_c = ENONCES["bac-c-2024-sc-pc-ex5"]
_enonce_d_opt = _opt_c["enonce"].replace("**Exercice 4 (4 points)**", "**Exercice 4 (4,5 points)**", 1) \
    .replace("Définir l'interfrange $i$ et donner son expression. (0,5 pt)", "Définir l'interfrange $i$ et donner son expression. (1 pt)", 1)
assert _enonce_d_opt.count("(4,5 points)") == 1 and "son expression. (1 pt)" in _enonce_d_opt
_add("bac-d-2024-sc-pc-ex4", _enonce_d_opt, CORRECTIONS["bac-c-2024-sc-pc-ex5"]["correction"],
     _opt_c["chapitres"], chapitre=_opt_c["chapitre"],
     note="Même exercice que l'exercice 4 de la série C (session complémentaire 2024) ; seul le barème diffère.")

_add("bac-d-2024-sc-pc-ex5", r"""
**QCM (2,75 points)**

*Ce QCM ouvre le sujet de la session complémentaire 2024 (série D), avant l'exercice 1.*

Indiquer pour chaque numéro de question la ou les réponse(s) exacte(s).

**1.** L'estérification d'un dérivé d'acide carboxylique est une réaction : (A) totale ; (B) rapide ; (C) réversible. (0,5 pt)

**2.** Une particule de masse $m$ et de charge $q$ positive se déplace à une vitesse $\vec{V}$ dans un champ magnétique $\vec{B}$ perpendiculaire à la vitesse $\vec{V}$ et décrit alors un cercle de rayon $r$. Si on double la valeur de la charge $q$ de la particule, alors la valeur du rayon $r$ est : (A) divisée par 4 ; (B) divisée par 2 ; (C) multipliée par 2. (0,5 pt)

**3.** L'ester $CH_3-COO-CH(CH_3)-CH_3$ est obtenu à partir d'un alcool : (A) primaire ; (B) secondaire ; (C) tertiaire. (0,5 pt)

**4.** L'oxydation ménagée d'un alcool primaire par un oxydant en excès donne : (A) un étheroxyde ; (B) une cétone ; (C) un acide carboxylique. (0,5 pt)

**5.** Lorsqu'une diode photoémissive reçoit une lumière monochromatique de fréquence $\nu$, des électrons de masse $m$ et de charge $-e$ seront libérés par la cathode avec une vitesse $V_C$ et arrêtés à l'anode avec un potentiel d'arrêt $U_0$ si : (A) $\nu < \nu_0$, avec $\nu_0$ la fréquence seuil ; (B) $V_C = \sqrt{\dfrac{2h(\nu - \nu_0)}{m}}$ ; (C) $U_0 = -\dfrac{mV_C^2}{2e}$. (0,75 pt)
""", r"""
**1. Réponses A et B.** Avec un dérivé d'acide (chlorure d'acyle ou anhydride d'acide) à la place de l'acide, l'estérification est totale et rapide ; elle n'est donc pas réversible.

**2. Réponse B.** Le rayon de la trajectoire est $r = \dfrac{mV}{|q|B}$ : il est inversement proportionnel à $|q|$. Si $q$ double, $r$ est divisé par 2.

**3. Réponse B.** L'ester $CH_3-COO-CH(CH_3)-CH_3$ (éthanoate de 1-méthyléthyle) provient de l'acide éthanoïque et du propan-2-ol, $CH_3-CH(OH)-CH_3$ : le carbone qui porte le groupe $-OH$ est lié à deux atomes de carbone, c'est un alcool secondaire.

**4. Réponse C.** Un alcool primaire s'oxyde d'abord en aldéhyde ; avec un oxydant en excès, l'aldéhyde s'oxyde à son tour en acide carboxylique.

**5. Réponses B et C.** Il faut $\nu > \nu_0$ pour que des électrons soient extraits, donc A est fausse.
L'énergie cinétique maximale des électrons extraits est $\dfrac{1}{2}mV_C^2 = h\nu - h\nu_0$, d'où $V_C = \sqrt{\dfrac{2h(\nu - \nu_0)}{m}}$.
Entre la cathode $C$ et l'anode $A$, le travail de la force électrique sur un électron est $W = (-e)(V_C - V_A) = e\,U_{AC}$. Pour un électron qui s'arrête juste à l'anode, le théorème de l'énergie cinétique donne $0 - \dfrac{1}{2}mV_C^2 = e\,U_{AC}$. Avec $U_0 = U_{AC}$, la tension d'arrêt vaut donc $U_0 = -\dfrac{mV_C^2}{2e}$ : elle est négative, l'anode est à un potentiel plus bas que la cathode.
""", [MCU, PHOTO], chapitre=ORG,
     note="Le QCM n'a pas de place dans la base pour cette session (ex1 à ex4 y sont les exercices 1 à 4) : il est rangé en ex5. "
          "5 C : le signe négatif suppose U0 = U_AC (tension anode-cathode), comme le corrigé officiel qui retient B et C.")


CHECKS: dict[str, list[str]] = {
    "bac-c-2024-sn-pc-ex2": [
        "close(4*12 + 8 + 2*16, 88)",
        "close(Rational(330, 88), Rational(375, 100)) and close(Rational(375, 100)*32, 120)",
        "close(Rational(375, 100)/Rational(4, 10), Rational(9375, 1000))",
        "abs(N(Rational(9375, 1000)*1/Rational(2, 10)) - 46.9) < 0.05",
        "abs(N(Rational(25, 10)/Rational(375, 100)) - 0.67) < 0.005",
        "close(10**(Rational(49, 10) - 2*Rational(295, 100)), Rational(1, 10))",
        "close(Rational(1, 10)*Rational(5, 10), Rational(5, 100))",
        "close(Rational(5, 100)/2*40, 1)",
    ],
    "bac-c-2024-sn-pc-ex3": [
        "close(2*Rational(15, 1000)*400/500, Rational(24, 1000))",
        "close(Rational(6 - Rational(3, 2), 45), Rational(1, 10))",
        "close(Rational(1, 10)*10**-3*Rational(9, 10), 9*10**-5)",
        "close(2*5*10**-3, Rational(1, 100))",
        "abs(N(Rational(15, 1000)*Rational(4, 10)/Rational(9, 10) - 5*10**-3) - 1.67e-3) < 0.005e-3",
    ],
    "bac-c-2024-sn-pc-ex4": [
        "close(Rational(25, 1000)*Rational(16, 10)**2/(2*Rational(4, 100)*Rational(1, 10)*Rational(8, 10)), 10)",
        "close(10*Rational(1, 10)*Rational(8, 10)/40, Rational(2, 100))",
        "close(sqrt(40/Rational(25, 1000)), 40)",
        "close(Rational(25, 1000)*10/40, Rational(625, 100000))",
        "abs(N(Rational(1, 2)*40*(Rational(5, 100)**2 + Rational(625, 100000)**2)) - 5.08e-2) < 0.005e-2",
        "close(10/Rational(2, 10), 50) and close(Rational(15, 10)*Rational(2, 10)/10, 3*10**-2)",
    ],
    "bac-c-2024-sn-pc-ex6": [
        "close(Rational(24, 10)/Rational(1, 10), 24) and close(24 - 20, 4)",
        "close(Rational(25, 10)*10**-3*24, Rational(6, 100))",
        "abs(N(1/(4*pi**2*(10**4)**2*Rational(6, 100))) - 4.2e-9) < 0.05e-9",
    ],
    "bac-c-2024-sc-pc-ex3": [
        "abs(N(10**(-Rational(364, 100))) - 2.29e-4) < 0.005e-4",
        "abs(N(10**(Rational(364, 100) - 14)) - 4.37e-11) < 0.005e-11",
        "abs(N(10**-3 - 10**(-Rational(364, 100))) - 7.71e-4) < 0.005e-4",
        "abs(N(Rational(364, 100) - log(10**(-Rational(364, 100))/(10**-3 - 10**(-Rational(364, 100))), 10)) - 4.2) < 0.05",
        "close(10**-3*10/20, 5*10**-4) and abs(N(-log(5*10**-4, 10)) - 3.3) < 0.01",
        "close(Rational(10, 2), 5)",
    ],
    "bac-c-2024-sc-pc-ex4": [
        "close((Rational(1, 10)**2 + Rational(5, 10)**2)/(2*Rational(1, 10)), Rational(13, 10))",
        "abs(N(Rational(638, 100)*10**4/(Rational(13, 10)*(Rational(32, 10)*10**-2)**2)) - 4.8e7) < 0.05e7",
        "abs(N(2*Rational(16, 10)*10**-19/(Rational(48, 10)*10**7)) - 6.67e-27) < 0.02e-27",
        "abs(N(2*Rational(16, 10)*10**-19/(Rational(48, 10)*10**7)/(1835*Rational(91, 10)*10**-31)) - 4) < 0.02",
    ],
    "bac-c-2024-sc-pc-ex5": [
        "close(Rational(47, 10)*10**-4*10**-3/1*10**6, Rational(47, 100))",
        "close(Rational(52, 10)*10**-4*10**-3/1*10**6, Rational(52, 100))",
        "close(2*Rational(52, 100)*10**-6*1/10**-3*10**3, Rational(104, 100))",
        "close(Rational(3, 4), Rational(75, 100)) and close(Rational(3, 5), Rational(6, 10))",
        "close(Rational(3, 6), Rational(5, 10)) and abs(N(Rational(3, 7)) - 0.43) < 0.005",
        "close(10**-3*3*10**-3/1*10**6, 3)",
    ],
    "bac-c-2024-sc-pc-ex6": [
        "abs(N(Rational(23, 10)/(Rational(185, 100)*10**6)) - 1.243e-6) < 0.0005e-6",
        "abs(N(Rational(23, 10)/(Rational(185, 100)*10**6)*Rational(16, 10)*10**-19/(3*10**8)) - 6.63e-34) < 0.005e-34",
        "abs(N(Rational(663, 100)*10**-34*3*10**8/(Rational(16, 10)*10**-19*Rational(23, 10))) - 0.54e-6) < 0.005e-6",
        "abs(N(10**-2*Rational(16, 10)*10**-19*Rational(104, 100)*10**-3*Rational(6, 10)*10**-6/(Rational(663, 100)*10**-34*3*10**8)) - 5e-6) < 0.05e-6",
    ],
    "bac-d-2024-sn-pc-ex3": [
        # quantités initiales en mmol, avancement maximal, [I2]max en 10^-2 mol/L
        "close(Rational(2, 10)*40, 8)",
        "close(Rational(2, 10)*60, 12)",
        "Rational(12, 2) < 8",
        "close(Rational(6, 1000)/Rational(1, 10)*100, 6)",
        # pente en 10^-4 mol/L/s, vitesse en 10^-5 mol/s
        "close((Rational(425, 100) - Rational(225, 100))*10**-2/(50 - 10)*10**4, 5)",
        "close(Rational(1, 10)*5*10**-4*10**5, 5)",
        "close(Rational(6, 2), 3)",
    ],
    "bac-d-2024-sn-pc-ex4": [
        "close(Rational(8, 10)*Rational(1, 10)*6, Rational(48, 100))",
        "close(Rational(48, 100)/(2 + 1), Rational(16, 100))",
        # allongement en mm
        "close(Rational(25, 1000)*10/40*1000, Rational(625, 100))",
    ],
    "bac-d-2024-sc-pc-ex1": [
        "close((60 - 32)/14, 2)",
        "close(4*12 + 10 + 16, 74)",
    ],
    "bac-d-2024-sc-pc-ex2": [
        "abs(N(10**(-Rational(365, 100))) - 2.24e-4) < 0.005e-4",
        "abs(N(10**(Rational(365, 100) - 14)) - 4.47e-11) < 0.005e-11",
        "abs(N(10**-3 - 10**(-Rational(365, 100))) - 7.76e-4) < 0.005e-4",
        "abs(N(Rational(365, 100) - log(10**(-Rational(365, 100))/(10**-3 - 10**(-Rational(365, 100))), 10)) - 4.19) < 0.005",
        "close(10**-3*10/20, 5*10**-4) and abs(N(-log(5*10**-4, 10)) - 3.3) < 0.01",
        "close(Rational(10, 2), 5)",
    ],
}
