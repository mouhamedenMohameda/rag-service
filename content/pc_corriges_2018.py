"""Physique-chimie — corrigés des épreuves de 2018 dont l'énoncé est vérifié
dans content/pc_sujets (le corrigé remplace alors le renvoi « tombé au bac »).

Énoncés : repris tels quels de content/pc_sujets/PC_<série>_2018_<session>.md
(vérifiés contre le PDF du sujet).

Corrigés, selon le fichier PC_<série>_2018_<session>_corrige.pdf servi par le site :
- fichier sans restriction d'usage : corrigé transcrit (``source="fichier"``) ;
  une partie absente est rédigée et marquée « *Complément BacUp (non officiel).* » ;
- fichier dont l'auteur interdit la modification ou l'usage commercial, ou pas de
  fichier : corrigé rédigé par BacUp selon les habitudes des correcteurs
  mauritaniens (``source="bacup"``, marqué « *Corrigé BacUp (non officiel).* ») ;
  le fichier ne sert qu'à vérifier les résultats, ses écarts vont dans ``note``.
Chaque application numérique est refaite dans CHECKS (fin de fichier).

Chargement (après simulation) :
    python scripts/load_enonces.py pc_corriges_2018 --apply
    python scripts/load_corrections.py pc_corriges_2018 --apply
"""

from pc_chapitres import AB, CH, CIN, GRAV, IND, LAP, MCU, OND, ORG, RLC  # noqa: E402,F401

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


# ═══════════════════════════════ D 2018 — session normale ═════════════════════
# Fichier PC_D_2018_sn_corrige.pdf (« Corrigé du Bac de Sciences Physiques, session
# normale 2018 », avec barème), sans mention de restriction → corrigés transcrits.
# L'exercice 3 est dans pc_cinematique.

_add("bac-d-2018-sn-pc-ex1", r"""
EXERCICE 1(4,25pts)

Un ester E a pour formule $C_4H_8O_2$.

**1.** Ecrire la formule semi-développée de chacun des esters isomères de E.

**2.** L'hydrolyse de chacun de ces esters donne un acide et un alcool. Donner à chaque fois le nom et la formule semi-développée de l'acide et de l'alcool ainsi formés.

**3.** On fait agir 1,8g d'eau sur 8,8g de cet ester. Lorsque l'équilibre chimique est atteint, on constate que 5,28g d'ester n'ont pas été hydrolysés.

**3.1.** Quelle est alors parmi les formules semi-développées écrites au 1er celle qui correspond à l'ester utilisé ?

**3.2.** Ecrire l'équation chimique de cette réaction.

**3.3.** Calculer les masses des différents corps présents à l'équilibre.

**3.4.** Rappeler les caractéristiques de cette réaction.

On donne: C: 12g/mol; O: 16g/mol; H: 1g/mol.
""", r"""
**1.** Les formules semi-développées des esters de formule $C_4H_8O_2$ sont :
- ① $H-COO-CH_2-CH_2-CH_3$ ;
- ② $CH_3-COO-CH_2-CH_3$ ;
- ③ $H-COO-CH(CH_3)-CH_3$ ;
- ④ $CH_3-CH_2-COO-CH_3$.

**2.** Noms et formules semi-développées des acides et des alcools :
- ① $H-COO-CH_2-CH_2-CH_3$ donne $H-COOH$ (acide méthanoïque) et $CH_3-CH_2-CH_2OH$ (propan-1-ol) ;
- ② $CH_3-COO-CH_2-CH_3$ donne $CH_3-COOH$ (acide éthanoïque) et $CH_3-CH_2OH$ (éthanol) ;
- ③ $H-COO-CH(CH_3)-CH_3$ donne $HCOOH$ (acide méthanoïque) et $CH_3-CH(OH)-CH_3$ (propan-2-ol) ;
- ④ $CH_3-CH_2-COO-CH_3$ donne $CH_3-CH_2-COOH$ (acide propanoïque) et $CH_3OH$ (méthanol).

**3.1.** $(n_E)_0 = \dfrac{m_E}{M_E} = \dfrac{8{,}8}{88} = 0{,}1\ \text{mol}$ ; $(n_E)_r = \dfrac{5{,}28}{88} = 0{,}06\ \text{mol}$ ; $(n_E)_d = (n_E)_0 - (n_E)_r = 0{,}04\ \text{mol}$.

Le rendement de la réaction ($(n_{eau})_0 = \dfrac{1{,}8}{18} = 0{,}1\ \text{mol}$, mélange équimolaire) :
$$\rho = \frac{(n_{al})_f}{(n_E)_0} = \frac{(n_E)_d}{(n_E)_0} = 0{,}4 = 40\ \%$$
Donc l'alcool obtenu est un alcool secondaire ; l'ester est $H-COO-CH(CH_3)-CH_3$ (méthanoate de 1-méthyléthyle).

**3.2.** $H-COO-CH(CH_3)-CH_3 + H_2O \rightleftharpoons HCOOH + CH_3-CH(OH)-CH_3$

**3.3.** Masses des composés à l'équilibre :

| | Avancement | Ester | $H_2O$ | $HCOOH$ | $CH_3-CH(OH)-CH_3$ |
|---|---|---|---|---|---|
| État initial | $0$ | $0{,}1$ | $0{,}1$ | $0$ | $0$ |
| État intermédiaire | $x$ | $0{,}1 - x$ | $0{,}1 - x$ | $x$ | $x$ |
| État final | $x_f$ | $0{,}06$ | $0{,}06$ | $x_f = 0{,}04$ | $x_f = 0{,}04$ |
| $m = n \times M$ (g) | | $5{,}28$ | $1{,}08$ | $1{,}84$ | $2{,}4$ |

$(m_E)_f = 5{,}28\ \text{g}$ ; $(m_{eau})_f = 0{,}06 \times 18 = 1{,}08\ \text{g}$ ; $(m_{ac})_f = 0{,}04 \times 46 = 1{,}84\ \text{g}$ ; $(m_{al})_f = 0{,}04 \times 60 = 2{,}4\ \text{g}$.

**3.4.** La réaction est lente, limitée et athermique.
""", ORG, "fichier")

_add("bac-d-2018-sn-pc-ex2", r"""
EXERCICE 2(4,75pts)

La température est supposée constante et égale à 25°C.

**1.** On dissout une certaine masse d'un acide carboxylique noté RCOOH dans de l'eau distillée pour obtenir une solution $S_A$ de volume $V_A$= 20 mL que l'on dose à l'aide d'une solution d'hydroxyde de sodium $S_B$ à $2.10^{-1} mol.L^{-1}$. Un pH-mètre permet de suivre l'évolution du pH du mélange en fonction du volume $V_B$ de la solution d'hydroxyde de sodium versé dans la solution $S_A$. On obtient la courbe ci-contre.

*D'après la figure :* courbe $pH = f(V_B)$, $V_B$ en mL (graduations 0, 5, 10, 15) ; saut de pH autour de $V_B = 10\ \text{mL}$, avec le point d'équivalence E marqué au milieu du saut ; on lit $E\,(10\ \text{mL}\ ;\ 8{,}9)$ et $pH \approx 4{,}9$ pour $V_B = 5\ \text{mL}$ (lecture approchée).

**1.1.** Déterminer les coordonnées du point d'équivalence (Il n'est pas demandé de rendre la courbe avec la copie).

**1.2.** Ecrire l'équation-bilan de la réaction du dosage.

**1.3.** Déterminer la concentration molaire volumique de la solution $S_A$.

**1.4.** On veut déterminer le $pK_A$ du couple $RCOOH/RCOO^-$ de deux manières différentes.

**1.4.1.** D'abord on étudie la composition de la solution obtenue à la demi-équivalence.

On en déduit une relation simple entre le pH et le $pK_A$ et on détermine alors le $pK_A$ par méthode graphique.

**1.4.1.1.** Etablir la relation entre le $pK_A$ et le pH de la solution à la demi-équivalence.

**1.4.1.2.** Trouver la valeur du $pK_A$.

**1.4.2.** En suite on étudie la composition de la solution obtenue à l'équivalence.

Pour expliquer le caractère basique de cette solution on considère la réaction entre l'ion carboxylate et l'eau.

**1.4.2.1.** Ecrire l'équation de la réaction entre l'ion carboxylate et l'eau.

**1.4.2.2.** On montre alors que la constante d'acidité peut s'écrire sous la forme: $K_A = \dfrac{C_AV_AKe}{[OH^-]^2(V_A + V_E)}$, pour cela on néglige la concentration de l'acide formé par cette réaction devant celle de l'ion carboxylate ; $V_E$ le volume de la solution d'hydroxyde de sodium à l'équivalence et Ke le produit ionique de l'eau pure. Etablir l'expression précédente de $K_A$. En déduire la valeur du $pK_A$. Comparer avec la valeur déjà trouvée ; Conclure.

**2.** Dans une deuxième expérience, on répète le dosage précédent après avoir ajouté un volume d'eau pure au volume $V_A$=20 mL de la solution $S_A$ à doser.

Y a-t-il variation des valeurs du: pH initial de la solution acide ; pH à la demi-équivalence ; volume $V_E$ de base versée à l'équivalence.
""", r"""
**1.1.** Les coordonnées de E : $V_{BE} = 10\ \text{mL}$ ; $pH_E = 8{,}9$.

**1.2.** $RCOOH + OH^- \rightarrow H_2O + RCOO^-$

**1.3.** $n_a = n_b \Leftrightarrow C_A V_A = C_B V_{BE} \Rightarrow C_A = \dfrac{C_B V_{BE}}{V_A} = \dfrac{2 \times 10^{-1} \times 10}{20} = 10^{-1}\ \text{mol/L}$

**1.4.1.1.** À la demi-équivalence, $[RCOOH] = [RCOO^-]$, car la moitié de la quantité de matière de l'acide s'est transformée en $RCOO^-$. D'après la relation d'Henderson, $pH = pK_A + \log\dfrac{[RCOO^-]}{[RCOOH]}$, donc $pH = pK_A$.

**1.4.1.2.** Graphiquement, $pK_A = 4{,}9$ (valeur comprise entre 4,5 et 5).

**1.4.2.1.** $RCOO^- + H_2O \rightleftharpoons RCOOH + OH^-$

**1.4.2.2.** $K_A = \dfrac{[H_3O^+][RCOO^-]}{[RCOOH]}$.

D'après l'équation de la réaction, $[RCOOH] = [OH^-]$. D'après la conservation de la matière, $[RCOO^-] + [RCOOH] = \dfrac{C_A V_A}{V_A + V_E}$, et comme $[RCOOH]$ est négligeable, $[RCOO^-] = \dfrac{C_A V_A}{V_A + V_E}$.

En remplaçant $[RCOOH]$ et $[RCOO^-]$ dans $K_A$ : $K_A = \dfrac{[H_3O^+]\,C_A V_A}{[OH^-](V_A + V_E)}$. On multiplie le numérateur et le dénominateur par $[OH^-]$ (ou on remplace $[H_3O^+]$ par $\dfrac{K_e}{[OH^-]}$) :
$$K_A = \frac{K_e\,C_A V_A}{[OH^-]^2(V_A + V_E)}$$
À l'équivalence, $pH = 8{,}9$ : $[OH^-] = 10^{-5{,}1}\ \text{mol/L}$, d'où $K_A = \dfrac{10^{-14} \times 10^{-1} \times 20}{10^{-10{,}2} \times 30} \approx 10^{-5}$, soit $pK_A = 5$.

Conclusion : les deux méthodes donnent les mêmes valeurs aux erreurs près.

**2.** Si on dilue la solution à doser :
- le pH initial de la solution augmente ;
- le pH à la demi-équivalence ne varie pas ;
- le volume $V_E$ à l'équivalence ne varie pas.
""", AB, "fichier", note="Coordonnées de E et pKa lus sur la courbe (valeurs du corrigé officiel).")

_add("bac-d-2018-sn-pc-ex4", r"""
EXERCICE 4(5pts)

L'extrémité d'une lame vibrante horizontale est munie d'un stylet dont la pointe est animée d'un mouvement vertical rectiligne sinusoïdal d'amplitude a=2mm et de fréquence 50Hz.

Lorsque la lame est au repos la pointe du stylet affleure en un point O la surface libre de l'eau contenue dans une cuve de grande dimension. Quand la pointe du stylet vibre des ondes transversales sinusoïdales se propagent à partir de O dans toutes les directions avec une célérité C=50cm/s.

**1.1.** Etablir l'équation horaire y=f(t) du mouvement du point O. On prendra pour axe Oy l'axe orientée positivement vers le haut et pour origine des dates l'instant où débute le mouvement de la pointe du stylet en se déplaçant vers le haut.

**1.2.** Etablir l'équation horaire du mouvement d'un point M de la surface de l'eau situé à une distance x de O ; le point M sera considéré assez proche de O pour que l'amortissement de l'amplitude en ce point soit négligeable.

Que peut-on dire du mouvement de M par rapport à celui de O dans le cas où x=2,25cm.

**1.3.** Représenter la coupe de la surface de l'eau par un plan vertical passant par O, à l'instant de date $t=5.10^{-2}s$.

**2.** On remplace le stylet précédent par une fourche à deux pointes $S_1$ et $S_2$ distantes de d=3,5cm.

Lorsque la lame vibre, les deux pointes $S_1$ et $S_2$ provoquent en deux points $O_1$ et $O_2$ de la surface de l'eau des vibrations en phase de fréquence f=50Hz et d'amplitude a=2mm. On donne $y_{O1}=y_{O2}=a\cos\omega t$

**2.1.** Etablir l'équation horaire du mouvement d'un point M de la surface de l'eau situé au voisinage de $O_1$ et $O_2$ et se trouvant respectivement à des distances $d_1$ et $d_2$ de ces deux points.

**2.2.** Déterminer le nombre de points de la surface de l'eau qui se trouvent sur le segment $[O_1O_2]$ et qui vibrent avec une amplitude maximale.
""", r"""
**1.1.** Le mouvement étant sinusoïdal, son équation est de la forme $y_O = a\cos(\omega t + \varphi)$, avec $\omega = 2\pi N = 100\pi\ \text{rad/s}$ et $a = 2 \times 10^{-3}\ \text{m}$.

À $t = 0$ : $\cos\varphi = \dfrac{y_0}{a} = 0$ et $V_0 > 0 \Leftrightarrow \varphi = -\dfrac{\pi}{2}$, d'où l'équation :
$$y_O = 2 \times 10^{-3}\cos\left(100\pi t - \frac{\pi}{2}\right)$$

**1.2.** Le point M reproduit le mouvement de O avec un retard $\dfrac{x}{C}$ :
$$y_M = 2 \times 10^{-3}\cos\left(100\pi t - \frac{\pi}{2} - \frac{2\pi x}{\lambda}\right) \quad \text{avec} \quad \lambda = \frac{C}{N} = 10^{-2}\ \text{m}$$
Pour $x = 2{,}25\ \text{cm}$, déphasage : $\dfrac{2\pi x}{\lambda} = 4{,}5\pi$, donc $\Delta\varphi = \varphi_M - \varphi_O = -4{,}5\pi \equiv -\dfrac{\pi}{2}$.

Autre méthode : $\dfrac{\Delta x}{\lambda} = 2{,}25 \Rightarrow \Delta x = \dfrac{9}{4}\lambda$.

M vibre en quadrature de phase par rapport à O.

**1.3.** À l'instant $t = 5 \times 10^{-2}\ \text{s}$ : $y = a\cos\left(100\pi \times 0{,}05 - \dfrac{\pi}{2} - \dfrac{2\pi x}{\lambda}\right) = a\cos\left(-\dfrac{3\pi}{2} - \dfrac{2\pi x}{\lambda}\right)$

| $x$ | $0$ | $\lambda/4$ | $\lambda/2$ | $3\lambda/4$ | $\lambda$ |
|---|---|---|---|---|---|
| $y$ | $0$ | $a$ | $0$ | $-a$ | $0$ |

La distance parcourue par l'onde à $t = 5 \times 10^{-2}\ \text{s}$ : $x = Ct = 0{,}5 \times 5 \times 10^{-2} = 2{,}5 \times 10^{-2}\ \text{m}$, soit $\dfrac{x}{\lambda} = 2{,}5 \Rightarrow x = 2{,}5\lambda$.

La coupe est une sinusoïde de période spatiale $\lambda = 1\ \text{cm}$ et d'amplitude $2\ \text{mm}$ qui s'étend de part et d'autre de O jusqu'à $2{,}5\ \text{cm}$ ; au-delà, la surface est encore au repos.

**2.1.**
- Si la source $O_1$ agissait seule, l'élongation serait $y_{1M} = a\cos\left[\dfrac{2\pi t}{T} - \dfrac{2\pi d_1}{\lambda}\right]$.
- Si la source $O_2$ agissait seule, l'élongation serait $y_{2M} = a\cos\left[\dfrac{2\pi t}{T} - \dfrac{2\pi d_2}{\lambda}\right]$.
- Comme $O_1$ et $O_2$ agissent ensemble, l'élongation est $y_M = y_{1M} + y_{2M}$ :
$$y_M = 2a\cos\left[\frac{\pi}{\lambda}(d_2 - d_1)\right]\cos\left[\frac{2\pi t}{T} - \frac{\pi}{\lambda}(d_1 + d_2)\right]$$

**2.2.** Les points d'amplitude maximale sont caractérisés par la différence de marche :
$$2a\cos\left[\frac{\pi}{\lambda}(d_2 - d_1)\right] = \pm 2a \Leftrightarrow \frac{\pi}{\lambda}(d_2 - d_1) = k\pi \quad \text{d'où} \quad \delta = d_2 - d_1 = k\lambda$$
Le nombre de ces points sur $[O_1O_2]$ : $-d \leq d_2 - d_1 \leq d \Leftrightarrow -\dfrac{d}{\lambda} \leq k \leq \dfrac{d}{\lambda} \Leftrightarrow -3{,}5 \leq k \leq 3{,}5$, donc $k \in \{-3\ ;\ -2\ ;\ -1\ ;\ 0\ ;\ 1\ ;\ 2\ ;\ 3\}$ : il y a 7 points d'amplitude maximale.
""", OND, "fichier", note="La coupe, tracée dans le fichier, est décrite en mots.")


# ═══════════════════════════════ D 2018 — session complémentaire ═══════════════
# Fichier PC_D_2018_sc_corrige.pdf (corrigé dactylographié, sans auteur ni
# mention de restriction) → corrigés transcrits. L'exercice 3 est dans pc_cinematique.

_add("bac-d-2018-sc-pc-ex1", r"""
EXERCICE 1(5pts)

à une température constante, on réalise la réduction d'un volume $V_1$ d'une solution $(S_1)$ de peroxodisulfate de potassium $K_2S_2O_8$ de concentration molaire $C_1$ par un volume $V_2$ d'une solution $(S_2)$ d'iodure de potassium KI de concentration molaire $C_2$, avec $C_2=2C_1$.

On donne : $E_{I_2/I^-}$ = 0,55V et $E_{S_2O_8^{2-}/SO_4^{2-}}$ = 2,1V

**1.** Ecrire les équations des deux demi-réactions et déduire l'équation bilan.

**2.** A l'instant t=0 on mélange $n_{01}$=10mmol d'ions peroxodisulfate et $n_{02}$=20 mmol d'ions iodure pour obtenir, un volume total V= 1 L.

**2.1.** Dresser le tableau d'avancement de la réaction.

**2.2.** Déterminer les concentrations molaires initiales $[S_2O_8^{2-}]_0$ et $[I^-]_0$, respectives des ions peroxodisulfate et des ions iodures dans le mélange. Déduire $C_1$ et $C_2$.

**3.** A la date t=0, on divise le mélange précédent en 10 prélèvements identiques. Pour déterminer la quantité de matière de diiode formé à une date t>0, on refroidit à chaque fois l'un des prélèvements en y versant de l'eau glacée puis on dose le diiode formé par une solution de thiosulfate de sodium $(Na_2S_2O_3)$ de concentration molaire $C_3=4.10^{-1} mol.L^{-1}$.

La réaction de dosage, rapide et totale, est $2S_2O_3^{2-} + I_2 \rightarrow S_4O_6^{2-} + 2I^-$

Ce dosage a permis de tracer la courbe de variation de la quantité de matière du diiode en fonction du temps (voir fig 1).

*Figure : Fig1, courbe $n_{I_2}$(mmol) en fonction de t(min), avec une tangente tracée*

*D'après la figure 1 :* $n_{I_2}$ en mmol (graduations 0 à 10), $t$ en min (graduations 0, 40, 80) ; la courbe croît puis tend vers $10\ \text{mmol}$ ; la tangente tracée au point d'abscisse $40\ \text{min}$ passe par les points ($0$ ; $4{,}7\ \text{mmol}$) et ($80\ \text{min}$ ; $11{,}1\ \text{mmol}$) ; à $t = 40\ \text{min}$, $n_{I_2} \approx 8\ \text{mmol}$ (lecture approchée).

**3.1.** Pourquoi refroidit-on chaque prélèvement ? Quel (s) facteur (s) cinétique (s) met-on en évidence ?

**3.2.** Calculer le volume $V_3$ de la solution de thiosulfate de sodium nécessaire pour doser la quantité de diiode $I_2$ formé dans un prélèvement à la date t=40 min.

**4.** Calculer la concentration molaire théorique de diiode à la fin de la réaction. Ce résultat est il en accord avec le résultat expérimental ?

**5.** Définir la vitesse de la réaction, la calculer à la date t=40 min. déduire sa vitesse volumique($V_{vol}$).
""", r"""
**1.** Les demi-équations :
$$2I^- \rightarrow 2e^- + I_2 \qquad ; \qquad S_2O_8^{2-} + 2e^- \rightarrow 2SO_4^{2-}$$
L'équation bilan : $2I^- + S_2O_8^{2-} \rightarrow 2SO_4^{2-} + I_2$

**2.1.** Le tableau d'avancement :

| État de la réaction | Avancement | $S_2O_8^{2-}$ | $2I^-$ | $2SO_4^{2-}$ | $I_2$ |
|---|---|---|---|---|---|
| État initial $t = 0$ | $0$ | $n_{01}$ | $n_{02}$ | $0$ | $0$ |
| État quelconque $t$ | $x$ | $n_{01} - x$ | $n_{02} - 2x$ | $2x$ | $x$ |
| État final $t_f$ | $x_f$ | $n_{01} - x_f$ | $n_{02} - 2x_f$ | $2x_f$ | $x_f$ |

**2.2.** Concentrations initiales : $[I^-]_0 = \dfrac{n_{02}}{V} = 2 \times 10^{-2}\ \text{mol/L}$ et $[S_2O_8^{2-}]_0 = \dfrac{n_{01}}{V} = 10^{-2}\ \text{mol/L}$.

Déduction de $C_1$ et $C_2$ : $n_{02} = 2n_{01}$ ; or $n_{01} = C_1V_1$ et $n_{02} = C_2V_2 = 2C_1V_2$ car $C_2 = 2C_1$, d'où $2C_1V_2 = 2C_1V_1 \Leftrightarrow V_1 = V_2$.

D'autre part $V = V_1 + V_2$, soit $V = 2V_1 \Rightarrow V_1 = V_2 = \dfrac{V}{2}$, ce qui donne
$$C_1 = \frac{n_{01}}{V_1} = \frac{2n_{01}}{V} = 2 \times 10^{-2}\ \text{mol/L} \quad \text{et} \quad C_2 = 4 \times 10^{-2}\ \text{mol/L}$$

**3.1.** On refroidit pour arrêter immédiatement la réaction (blocage cinétique). Les facteurs cinétiques mis en évidence sont la concentration et la température.

**3.2.** D'après l'équation du dosage : $\dfrac{n_{I_2}}{1} = \dfrac{n_{S_2O_3^{2-}}}{2} \Leftrightarrow 2n_{I_2} = n_{S_2O_3^{2-}} = C_3V_3 \Rightarrow V_3 = \dfrac{2n_{I_2}}{C_3}$.

À $t = 40\ \text{min}$, la courbe donne $8\ \text{mmol}$ de diiode dans tout le mélange, soit $n_{I_2} = 0{,}8 \times 10^{-3}\ \text{mol}$ dans un prélèvement (un dixième du mélange) :
$$V_3 = \frac{2 \times 0{,}8 \times 10^{-3}}{4 \times 10^{-1}} = 4 \times 10^{-3}\ \text{L} = 4\ \text{mL}$$

**4.** Les réactifs sont dans les proportions stœchiométriques : $\dfrac{[I_2]_f}{1} = \dfrac{[I^-]_0}{2} = 10^{-2}\ \text{mol/L}$.

Graphiquement $(n_{I_2})_\infty = 10\ \text{mmol}$, alors $[I_2]_\infty = \dfrac{(n_{I_2})_\infty}{V} = 10^{-2}\ \text{mol/L}$. Les deux valeurs sont donc identiques.

**5.** La vitesse de la réaction est la dérivée de l'avancement (la quantité de matière de diiode formé) par rapport au temps ; elle correspond au coefficient directeur de la tangente à la courbe au point d'abscisse $t = 40\ \text{min}$ :
$$v_{t=40} = \frac{n_2 - n_1}{t_2 - t_1} = \frac{(11{,}1 - 4{,}7) \times 10^{-3}}{80 - 0} = 8 \times 10^{-5}\ \text{mol/min}$$
(on admet $7{,}75 \times 10^{-5} \leq v_{t=40} \leq 8{,}25 \times 10^{-5}\ \text{mol/min}$).

Vitesse volumique : $v_{vol} = \dfrac{1}{V}v_{t=40} = 8 \times 10^{-5}\ \text{mol.L}^{-1}.\text{min}^{-1}$, où $V = 1\ \text{L}$ est le volume du mélange.
""", CIN, "fichier", note="Écart corrigé en 3.2 : le fichier prend les 8 mmol de tout le mélange et trouve 40 mL ; un prélèvement n'en contient que le dixième, d'où V3 = 4 mL.")

_add("bac-d-2018-sc-pc-ex2", r"""
EXERCICE 2(4pts)

Deux solutions aqueuses de monoacides $(A_1H)$ et $(A_2H)$, de même concentration molaire $C_1=C_2=C=10^{-2} mol.L^{-1}$, ont respectivement pour pH ; $pH_1$ = 3,4 et $pH_2$ = 2.

**1.** Montrer que l'un des acides, que l'on précisera, est fort et l'autre est faible.

**2.** Ecrire les équations de leur dissociation dans l'eau.

**3.** La solution de l'acide faible est l'acide éthanoïque de pKa=4,8. L'expression de son pH en fonction de C et du pKa du couple acide-base est pH=1/2(pKa-logC). A un volume V = 5 mL de la solution de cet acide, on ajoute un volume $V_e$ d'eau pour obtenir une nouvelle solution de pH' = 3,9.

**3.1.** Calculer le volume d'eau $V_e$.

**3.2.** Quel est l'effet d'une dilution sur l'ionisation d'un acide faible.

**4.** On fait réagir l'acide éthanoïque précédent avec une amine $RNH_2$ pour obtenir un composé organique A.

**4.1.** Écrire l'équation-bilan de la réaction.

**4.2.** La masse molaire moléculaire du composé organique A obtenu est M= 73 $g.mol^{-1}$. Donner les formules semi-développées du composé organique A et de l'amine ainsi que leurs noms.

Données : $M_C$= 12 $g.mol^{-1}$ ; $M_H$= 1 $g.mol^{-1}$ ; $M_O$= 16 $g.mol^{-1}$ et $M_N$ = 14 $g.mol^{-1}$.
""", r"""
**1.** Le pH d'un acide fort est $pH = -\log C = 2$ ; seul le pH de la solution de $A_2H$ vérifie cette relation, donc $A_2H$ est un acide fort, alors que $A_1H$ ($pH_1 = 3{,}4 > 2$) est un acide faible.

**2.** $A_1H + H_2O \rightleftharpoons H_3O^+ + A_1^-$ et $A_2H + H_2O \rightarrow H_3O^+ + A_2^-$

**3.1.** D'après la relation $pH = \dfrac{1}{2}(pK_a - \log C)$, on a $C = 10^{pK_a - 2pH}$.

Lors de la dilution, la quantité d'acide se conserve : $n = n' \Leftrightarrow CV = C'V' = C'(V + V_e) \Rightarrow V_e = \dfrac{CV}{C'} - V$

avec $C' = 10^{pK_a - 2pH'} = 10^{4{,}8 - 7{,}8} = 10^{-3}\ \text{mol/L}$, soit $V_e = \dfrac{10^{-2} \times 5}{10^{-3}} - 5 = 45\ \text{mL}$.

**3.2.** La dilution augmente l'ionisation des acides faibles.

**4.1.** $CH_3-COOH + RNH_2 \rightarrow CH_3-CO-NH-R + H_2O$

**4.2.** Avec $R = C_nH_{2n+1}$ : $M_A = 14n + 59 \Rightarrow n = \dfrac{M_A - 59}{14} = 1$. Le radical R est $CH_3-$.
- Composé A : $CH_3-CO-NH-CH_3$, le N-méthyléthanamide ;
- amine : $CH_3-NH_2$, la méthylamine.
""", AB, "fichier", chapitres=[ORG], note="Le fichier écrit C = 10^(pKa - pH) ; la relation donnée conduit à C = 10^(pKa - 2pH), qui redonne bien C' = 10^-3 mol/L.")

_add("bac-d-2018-sc-pc-ex4", r"""
EXERCICE 4(5pts)

On considère le système suivant constitué d'une barre MN de cuivre de longueur l=20cm qui peut se déplacer sur deux rails horizontaux et parallèles AA' et BB', d'un générateur de f.e.m E= 4V de deux interrupteurs $K_1$ et $K_2$. L'ensemble du système plonge dans un champ magnétique uniforme $\vec{B}$ de valeur B=1T qui reste vertical crée par un aimant en U qui n'est pas représenté. On néglige toutes les résistances devant celle de la barre qui est r=5Ω.

*Figure : fig3, générateur G, interrupteurs K1 et K2, rails AA' et BB', barre MN*

**1.** On ferme l'interrupteur $K_1$ et on laisse $K_2$ ouvert.

**1.1.** Calculer l'intensité I du courant qui traverse la barre ainsi que l'intensité de la force électromagnétique exercée sur la barre.

**1.2.** Déterminer le sens du champ $\vec{B}$ pour que la barre se déplace vers la gauche. Déduire les positions des pôles de l'aimant en U.

**1.3.** On relie le milieu de la barre à l'extrémité isolée d'un ressort à spires non jointives de masse négligeable et de raideur K ; l'autre extrémité est fixée à un support fixe de manière que l'axe du ressort soit horizontal. La barre s'immobilise alors que le ressort est allongé de 2cm. (voir figure ci-contre).

*Figure : même montage, le milieu de la barre MN relié à un ressort horizontal*

Représenter les forces agissant sur la barre et calculer la valeur de K.

**2.** On ferme l'interrupteur $K_2$, on ouvre $K_1$ et on supprime le ressort.

On déplace la tige avec une vitesse constante V=4m/s de la gauche vers la droite.

**2.1.** Donner l'expression du flux à un instant t quelconque et calculer la force électromotrice (f.e.m) induite e.

**2.2.** Déterminer l'intensité du courant induit et préciser son sens.

**2.3.** Préciser les caractéristiques de la force électromagnétique $\vec{f}$ créée lors du déplacement.
""", r"""
**1.1.** $I = \dfrac{E}{r} = \dfrac{4}{5} = 0{,}8\ \text{A}$.

Force de Laplace : $F = I\,l\,B = 0{,}8 \times 0{,}2 \times 1 = 0{,}16\ \text{N}$.

**1.2.** Pour que la tige se déplace vers le générateur (vers la gauche), il faut que la force de Laplace soit dirigée vers le générateur. D'après la règle de la main droite, $\vec{B}$ est vertical descendant.

Position des pôles : comme $\vec{B}$ est dirigé du pôle nord vers le pôle sud à l'extérieur de l'aimant, le pôle nord est au-dessus de la barre et le pôle sud en dessous.

**1.3.** Forces agissant sur la barre : le poids $\vec{P}$, la réaction $\vec{R}_n$ des rails, la force de Laplace $\vec{F}$ et la tension $\vec{T}$ du ressort (horizontale, opposée à $\vec{F}$).

À l'équilibre : $\sum \vec{F} = \vec{0} \Leftrightarrow \vec{F} + \vec{T} + \vec{P} + \vec{R}_n = \vec{0}$. Par projection horizontale :
$$F - T = 0 \Leftrightarrow k\,\Delta l = F \Rightarrow k = \frac{F}{\Delta l} = \frac{0{,}16}{0{,}02} = 8\ \text{N/m}$$

**2.1.** Expression du flux : $\Phi = (S_0 + x\,l)\,B\cos\theta$ avec $x = V\,t$, et $\theta = 0$ ou $\theta = \pi$ selon l'orientation choisie, soit
- $\Phi = S_0B + V\,t\,l\,B$ si le sens choisi est celui des aiguilles d'une montre ;
- ou $\Phi = -S_0B - V\,t\,l\,B$ si le sens choisi est le sens contraire.

Déduction de la f.é.m. induite : $e = -\dfrac{d\Phi}{dt} = -V\,l\,B$ ou $e = V\,l\,B$, soit $e = \pm 0{,}8\ \text{V}$.

**2.2.** Intensité : $i = \dfrac{e}{r}$, soit $i = \pm 0{,}16\ \text{A}$.

Sens de $i$ : si $e < 0$, le sens de $i$ est le sens contraire du sens choisi ; si $e > 0$, c'est le sens choisi. Dans les deux cas, le courant circule de N vers M dans la tige.

**2.3.** Caractéristiques de la force de Laplace qui s'exerce sur la tige :
- point d'application : milieu de la tige ;
- direction : parallèle aux rails ;
- sens : vers la gauche (elle s'oppose au déplacement) ;
- intensité : $f = i\,l\,B = 0{,}16 \times 0{,}2 \times 1 = 3{,}2 \times 10^{-2}\ \text{N}$.
""", IND, "fichier", chapitres=[LAP])


# ═══════════════════════════════ C 2018 — session normale ═════════════════════
# Fichier PC_C_2018_sn_corrige.pdf : « Correction Bac C 2018 », correction
# proposée par deux professeurs, sans restriction d'usage → corrigés transcrits.

_add("bac-c-2018-sn-pc-ex1", r"""
EXERCICE 1(3,5pts)

Un ester E a pour formule $C_4H_8O_2$.

**1.** Ecrire la formule semi-développée de chacun des esters isomères de E.

**2.** L'hydrolyse de chacun de ces esters donne un acide et un alcool. Donner à chaque fois le nom et la formule semi-développée de l'acide et de l'alcool ainsi formés.

**3.** On fait agir 1,8g d'eau sur 8,8g de cet ester. Lorsque l'équilibre chimique est atteint, on constate que 5,28g d'ester n'ont pas été hydrolysés.

**3.1.** Quelle set alors parmi les formules semi-développées écrites au 1er celle qui correspond à l'ester utilisé ?

**3.2.** Ecrire l'équation chimique de cette réaction.

**3.3.** Calculer les masses des différents corps présents à l'équilibre.

**3.4.** Rappeler les caractéristiques de cette réaction.

On donne: C: 12g/mol; O: 16g/mol; H: 1g/mol.

""", r"""
**1.** Les esters isomères de E sont donnés dans la première colonne du tableau.

**2.** L'acide et l'alcool que donne l'hydrolyse de chacun sont dans les deux autres colonnes :

| Ester | Acide | Alcool |
|---|---|---|
| $CH_3-CH_2-COO-CH_3$, propanoate de méthyle | $CH_3-CH_2-COOH$, acide propanoïque | $CH_3OH$, méthanol |
| $CH_3-COO-CH_2-CH_3$, éthanoate d'éthyle | $CH_3-COOH$, acide éthanoïque | $CH_3-CH_2OH$, éthanol |
| $HCOO-CH_2-CH_2-CH_3$, méthanoate de propyle | $HCOOH$, acide méthanoïque | $CH_3-CH_2-CH_2OH$, propan-1-ol |
| $HCOO-CH(CH_3)-CH_3$, méthanoate de 1-méthyléthyle | $HCOOH$, acide méthanoïque | $CH_3-CHOH-CH_3$, propan-2-ol |

**3.1.** $n_0(H_2O) = \dfrac{1{,}8}{18} = 0{,}1\ \text{mol}$ ; $n_0(\text{ester}) = \dfrac{8{,}8}{88} = 0{,}1\ \text{mol}$ ; $n_f(\text{ester}) = \dfrac{5{,}28}{88} = 0{,}06\ \text{mol}$.

D'où $x_f = 0{,}1 - 0{,}06 = 0{,}04\ \text{mol}$ et le rendement $\eta = \dfrac{x_f}{n_0} = \dfrac{0{,}04}{0{,}1} = 40\ \%$ : l'alcool formé est secondaire, donc l'ester est $HCOO-CH(CH_3)-CH_3$, le méthanoate de 1-méthyléthyle.

**3.2.** $HCOO-CH(CH_3)-CH_3 + H_2O \rightleftharpoons HCOOH + CH_3-CHOH-CH_3$

**3.3.** Tableau d'avancement :

| | Avancement | ester | eau | acide | alcool |
|---|---|---|---|---|---|
| $n_0$ (mol) | 0 | $0{,}1$ | $0{,}1$ | 0 | 0 |
| $n_t$ (mol) | $x$ | $0{,}1 - x$ | $0{,}1 - x$ | $x$ | $x$ |
| $n_f$ (mol) | $x_f = 0{,}04$ | $0{,}06$ | $0{,}06$ | $0{,}04$ | $0{,}04$ |
| M (g/mol) | | 88 | 18 | 46 | 60 |
| m (g) | | $5{,}28$ | $1{,}08$ | $1{,}84$ | $2{,}4$ |

**3.4.** Caractéristiques : la réaction d'hydrolyse est lente, limitée et athermique.
""", ORG, "fichier")

_add("bac-c-2018-sn-pc-ex2", r"""
EXERCICE 2(3,5pts)

Toutes les solutions sont à la température de 25°C ; Ka (acide éthanoïque/base conjuguée) =$1,58.10^{-5}$

**1.** Donner la formule et le nom de la base conjuguée de l'acide éthanoïque.

**2.** Une solution aqueuse A d'acide éthanoïque a une concentration $C_a = 4.10^{-2} mol.L^{-1}$ et un pH=3,1.

**2.1.** Faire le bilan qualitatif et quantitatif des espèces chimiques dans la solution A.

**2.2.** Définir le coefficient d'ionisation α de l'acide éthanoïque en solution. Calculer sa valeur dans la solution considérée.

**2.3.** Peut-on qualifier l'acide éthanoïque de faible ou de fort ? Justifier.

**3.** On verse dans un bécher un volume $V_a$ = 20 mL de la solution A. On y ajoute progressivement un volume $V_b$ d'une solution aqueuse B d'hydroxyde de sodium de concentration $C_b = 2,5.10^{-3} mol.L^{-1}$.

Ecrire l'équation-bilan de la réaction entre les solutions A et B.

**4.** On note $V_{bE}$ le volume de la solution B qu'il faut verser dans le volume $V_a$ de la solution A pour atteindre l'équivalence acido-basique. On verse un volume $V_b$ = ½ $V_{bE}$ dans le volume $V_a$ de la solution A. Le mélange ainsi obtenu a un pH = 4,8.

Préciser, en justifiant, la nature du mélange ainsi obtenu. Rappeler une propriété caractéristique du mélange.

**5.** On se propose de préparer un mélange de même nature que celui obtenu en 4 à l'aide d'une solution $S_1$ d'acide méthanoïque de concentration $C_1 = 2.10^{-3} mol.L^{-1}$ et d'une solution $S_2$ de méthanoate de sodium de concentration $C_2 = 3.10^{-3} mol.L^{-1}$. Calculer les volumes $V_1$ de $S_1$ et $V_2$ de $S_2$ nécessaires à la préparation d'un mélange de volume V = 100 mL.

""", r"""
**1.** La base conjuguée : $CH_3-COO^-$, ion éthanoate.

**2.1.** Bilan qualitatif : $H_2O$, $H_3O^+$, $OH^-$, $CH_3-COO^-$ et $CH_3-COOH$.

Bilan quantitatif :
- $[H_3O^+] = 10^{-3{,}1} \approx 8 \times 10^{-4}\ \text{mol/L}$ ;
- $[OH^-] = 10^{3{,}1 - 14} \approx 1{,}26 \times 10^{-11}\ \text{mol/L}$ ;
- électroneutralité : $[H_3O^+] = [OH^-] + [CH_3-COO^-]$ ; $[OH^-] \ll [H_3O^+] \Rightarrow [CH_3-COO^-] = [H_3O^+] \approx 8 \times 10^{-4}\ \text{mol/L}$ ;
- conservation de la matière : $[CH_3-COOH] = C_a - [CH_3-COO^-] = 4 \times 10^{-2} - 8 \times 10^{-4} = 3{,}92 \times 10^{-2}\ \text{mol/L}$.

**2.2.** Le coefficient d'ionisation est égal au rapport entre la concentration de la forme ionisée et la concentration initiale de l'acide : $\alpha = \dfrac{[CH_3-COO^-]}{C_a} = \dfrac{8 \times 10^{-4}}{4 \times 10^{-2}} = 2\ \%$.

**2.3.** L'acide éthanoïque est un acide faible car $\alpha < 1$ (il n'est que partiellement ionisé).

**3.** Équation du dosage : $CH_3-COOH + OH^- \rightarrow CH_3-COO^- + H_2O$

**4.** À l'équivalence, $n_A = n_{B,E} = C_bV_{bE}$. On a versé $V_b = \dfrac{V_{bE}}{2}$ : c'est la demi-équivalence, le mélange contient autant d'acide éthanoïque que d'ion éthanoate, et son pH est égal au $pK_A$ ($pK_A = -\log 1{,}58 \times 10^{-5} = 4{,}8$).

La solution obtenue est une solution tampon : son pH reste pratiquement constant lors d'une dilution modérée ou lors de l'ajout d'une quantité modérée d'un acide fort ou d'une base forte.

**5.** Pour un mélange de même nature, $n(\text{acide faible}) = n(\text{base faible}) \Rightarrow C_1V_1 = C_2V_2 \Rightarrow 2 \times 10^{-3}V_1 = 3 \times 10^{-3}V_2$, soit
$$2V_1 = 3V_2 \ (1) \quad \text{et} \quad V_1 + V_2 = 100\ \text{mL} \ (2)$$
A.N. : $V_1 = 60\ \text{mL}$ et $V_2 = 40\ \text{mL}$.
""", AB, "fichier")

_add("bac-c-2018-sn-pc-ex3", r"""
EXERCICE 3(4,75pts)

On donne : G=6,67 $10^{-11}$ S.I ; la période de révolution de la terre autour d'elle-même T=86400 s ; Rayon de la terre R=6380 km.

**1.** Un satellite artificiel S de masse m tourne autour de la terre sur une orbite circulaire à l'altitude Z.

**1.1.** Donner les caractéristiques de la force gravitationnelle $\vec{F}$ exercée par la terre sur S. Exprimer l'intensité F de la force $\vec{F}$ en fonction de Z, m, G, R et M (masse de la terre).

**1.2.** Montrer que le mouvement du satellite est uniforme. Exprimer sa vitesse V sur son orbite.

**1.3.** Donner l'expression de la période T de révolution de S autour de la terre en fonction de G, M et r (rayon de l'orbite du satellite). Montrer que $\dfrac{T^2}{r^3}$ est une constante pour tous les satellites de la terre.

**2.** La lune tourne au tour de la terre sur une orbite circulaire de rayon r= 385000km, sa période est de 27,3jours. Calculer la masse de la terre.

**3.** On considère maintenant un satellite géostationnaire.

**3.1.** Quelle est la particularité de ce satellite.

**3.2.** Exprimer l'altitude Z à la quelle évolue un tel satellite puis la calculer.

""", r"""
**1.1.** Caractéristiques de $\vec{F}$ :
- point d'application : le centre du satellite ;
- direction : suivant la normale (la droite qui joint le satellite au centre de la terre) ;
- sens : centripète ;
- norme : $F = G\dfrac{mM}{r^2} = G\dfrac{mM}{(R + Z)^2}$.

**1.2.** R.F.D. : $\sum \vec{F}_{app} = m\vec{a}$.

En projetant suivant la tangente : $ma_T = 0$ ; $m \neq 0 \Rightarrow a_T = 0 \Rightarrow V = cste$ : le mouvement est uniforme.

En projetant suivant la normale : $ma_n = G\dfrac{mM}{r^2} \Rightarrow m\dfrac{V^2}{r} = G\dfrac{mM}{r^2} \Rightarrow V = \sqrt{\dfrac{GM}{r}}$.

**1.3.** $T = \dfrac{2\pi}{\omega}$ avec $\omega = \dfrac{V}{r}$ et $V = \sqrt{\dfrac{GM}{r}}$ :
$$T = \frac{2\pi r}{V} = 2\pi r\sqrt{\frac{r}{GM}} \Leftrightarrow T = 2\pi\sqrt{\frac{r^3}{GM}}$$
Relation de Kepler : $T^2 = 4\pi^2\dfrac{r^3}{GM} \Rightarrow \dfrac{T^2}{r^3} = \dfrac{4\pi^2}{GM} = cste$, constante pour tous les satellites de la terre.

**2.** $M = \dfrac{4\pi^2r^3}{GT^2}$. A.N. : avec $r = 3{,}85 \times 10^8\ \text{m}$ et $T = 27{,}3 \times 86400\ \text{s}$, $M_T \approx 6 \times 10^{24}\ \text{kg}$.

**3.1.** Particularité d'un satellite géostationnaire : c'est un satellite qui apparaît immobile pour un observateur terrestre.
- Il tourne dans le plan de l'équateur.
- Il tourne dans le sens de rotation de la terre.
- Sa période de révolution est égale à celle de la terre.

**3.2.** $\dfrac{T^2}{r^3} = \dfrac{4\pi^2}{GM} \Rightarrow r^3 = \dfrac{GMT^2}{4\pi^2} \Rightarrow r = \sqrt[3]{\dfrac{GMT^2}{4\pi^2}}$, d'où
$$Z = \sqrt[3]{\frac{GMT^2}{4\pi^2}} - R \approx 35\,900\ \text{km}$$
""", GRAV, "fichier", note="Le fichier donne Z = 35 932 km ; avec M = 6.10^24 kg et T = 86 400 s, le calcul donne environ 35 918 km, soit Z ≈ 35 900 km.")

_add("bac-c-2018-sn-pc-ex4", r"""
EXERCICE 4(4,25pts)

Une barre conductrice PQ de masse m de longueur l peut glisser sans frottement sur deux rails métalliques parallèles RR' et TT'. Les deux rails forment avec la barre PQ un circuit électrique comme l'indique la figure 1.

L'ensemble est placé dans un champ magnétique $\vec{B}$ perpendiculaire au plan des rails.

*Figure : fig1, rails RR' et TT' inclinés d'un angle α, barre PQ, générateur*

**1.** Déterminer la direction et le sens de la force de Laplace agissant sur la barre pour qu'elle reste en équilibre. En déduire le sens de $\vec{B}$.

**2.** Déterminer la valeur du champ magnétique.

On donne : m=250g ; l=12,5cm ; g=10m/s² ; α=14° et I =4,8A.

**3.** Cette fois le champ magnétique est vertical et son intensité B=1,5T, l'intensité du courant I =4,8A.

Calculer la nouvelle valeur à donner à l'angle α pour réaliser l'équilibre de la barre et préciser le sens de $\vec{B}$.

**4.** La barre PQ est susceptible de tourner autour d'un axe horizontal passant par le point P (voir figure2).

*Figure : fig2, barre PQ suspendue en P, inclinée d'un angle α sur la verticale, hauteur h, centre d'inertie G, champ $\vec{B}$ entrant*

Dans sa position d'équilibre la barre fait un angle α avec la verticale. Elle est alors parcourue par un courant d'intensité I. La portion de la barre soumise au champ magnétique est symétrique par rapport au centre d'inertie G du conducteur.

**4.1.** Exprimer l'intensité de la force de Laplace agissant sur la barre en G en fonction de α, I, h et B.

**4.2.** Représenter, sur un schéma, les forces agissant sur la barre.

**4.3.** Trouver l'expression de l'intensité I du courant en fonction de m, g, α, h et B. Calculer I.

On donne : m=250g ; h=2,5cm ; g=10m/s² ; α=10° et B=1,5T.

""", r"""
**1.** La force de Laplace $\vec{F}$ : direction parallèle aux rails ; sens vers le haut du plan incliné (de T' vers T), pour équilibrer la composante du poids parallèle aux rails.

D'après la règle de la main droite et le sens du courant de la figure, $\vec{B}$ est ascendant (perpendiculaire au plan des rails, dirigé vers le haut).

**2.** À l'équilibre : $\sum \vec{F}_{app} = \vec{0} \Rightarrow \vec{F} + \vec{P} + \vec{R} = \vec{0}$.

En projetant sur le plan incliné (axe ascendant) : $F - mg\sin\alpha = 0 \Rightarrow IlB = mg\sin\alpha \Rightarrow B = \dfrac{mg\sin\alpha}{Il}$.

Application numérique : $B = \dfrac{0{,}25 \times 10 \times \sin 14°}{4{,}8 \times 0{,}125} \approx 1\ \text{T}$.

**3.** Le champ est vertical, donc $\vec{F}$ est horizontale. À l'équilibre, $\sum \vec{F}_{app} = \vec{0} \Rightarrow \vec{F} + \vec{P} + \vec{R} = \vec{0}$.

En projetant sur le plan incliné (axe ascendant) : $F\cos\alpha - mg\sin\alpha = 0 \Rightarrow \tan\alpha = \dfrac{IlB}{mg}$.

Application numérique : $\tan\alpha = \dfrac{4{,}8 \times 0{,}125 \times 1{,}5}{0{,}25 \times 10} = 0{,}36 \Rightarrow \alpha \approx 19{,}8°$ ; $\vec{B}$ est vertical ascendant, pour que $\vec{F}$ soit horizontale et dirigée vers le plan incliné.

**4.1.** La longueur de la portion de barre soumise au champ est $L = \dfrac{h}{\cos\alpha}$, d'où $F = ILB = \dfrac{IBh}{\cos\alpha}$.

**4.2.** Les forces agissant sur la barre : son poids $\vec{P}$ (vertical, appliqué en G), la force de Laplace $\vec{F}$ (perpendiculaire à la barre, appliquée en G) et la réaction $\vec{R}$ de l'axe (appliquée en P).

**4.3.** À l'équilibre, le théorème des moments par rapport à l'axe passant par P donne, avec $PG = \dfrac{l}{2}$ :
$$F\frac{l}{2} - P\frac{l}{2}\sin\alpha = 0 \Rightarrow \frac{IBh}{\cos\alpha} = mg\sin\alpha \Rightarrow I = \frac{mg\sin\alpha\cos\alpha}{Bh} = \frac{mg\sin 2\alpha}{2Bh}$$
Application numérique : $I = \dfrac{0{,}25 \times 10 \times \sin 20°}{2 \times 1{,}5 \times 0{,}025} \approx 11{,}4\ \text{A}$.
""", LAP, "fichier", note="Dans l'énoncé, « R R' » est écrit RR'. Le schéma des forces (4.2) est décrit en mots. Pour 4.3, le fichier écrit l'équilibre en projetant les forces (F − P sin α = 0) et, en marge, le théorème des moments ; on garde le théorème des moments, qui convient à une barre mobile autour d'un axe, avec le même résultat.")

_add("bac-c-2018-sn-pc-ex5", r"""
EXERCICE 5(4pts)

L'extrémité S d'une corde élastique, tendue horizontalement, est mise en mouvement vibratoire vertical et sinusoïdal à l'aide d'un vibreur. La corde est alors le siège d'une onde progressive sinusoïdale.

Le mouvement de l'extrémité S débute à l'origine du temps (t = 0s) et est caractérisé par une fréquence N et une amplitude a. On suppose absent tout phénomène d'amortissement ou de réflexion des ondes.

L'analyse du mouvement d'un point A de la corde, situé à la distance $x_A$=3cm de la source d'onde S, a fourni le diagramme de la figure 1.

*Figure : Figure 1, Y(t) (mm) en fonction de t(s), sinusoïde d'amplitude 2 mm, échelle horizontale $10^{-2}$ s par division (exposant peu lisible, valeur cohérente avec $f = 50\ \text{Hz}$ de la partie 3) ; le point A est immobile pendant 3 divisions, puis la sinusoïde a une période de 2 divisions*

**1.** Déterminer, en se référant à la figure 1:

**1.1.** La période temporelle T et la fréquence N de l'onde progressive se propageant le long de la corde.

**1.2.** La date θ à laquelle le point A a commencé son mouvement vibratoire et son amplitude a.

**1.3.** La vitesse V de propagation de l'onde. En déduire sa longueur d'onde λ.

**2.** On éclaire la corde avec un stroboscope de fréquence réglable Ne. Qu'observe-t-on pour Ne= 49 Hz; Ne=100 Hz?

**3.** On relie le vibreur précédent à une fourche ayant deux pointes $S_1$ et $S_2$ distantes de d=3,5cm.

Le vibreur provoque en deux points $O_1$ et $O_2$ de la surface de l'eau des vibrations en phase de fréquence f=50Hz et d'amplitude a=2mm. On donne $y_{O1}=y_{O2}$=acosωt

**3.1.** Etablir l'équation horaire du mouvement d'un point M de la surface de l'eau situé au voisinage de $O_1$ et $O_2$ et se trouvant respectivement à des distances $d_1$ et $d_2$ de ces deux points.

**3.2.** Déterminer le nombre de points de la surface de l'eau qui se trouvent sur le segment $[O_1, O_2]$ et qui vibrent avec une amplitude maximale.

""", r"""
**1.1.** La période : $T = 2 \times 10^{-2}\ \text{s}$ ; la fréquence : $N = \dfrac{1}{T} = 50\ \text{Hz}$.

**1.2.** La durée : $\theta = 3 \times 10^{-2}\ \text{s}$ ; l'amplitude : $a = 2\ \text{mm}$.

**1.3.** La vitesse : $V = \dfrac{x_A}{\theta} = \dfrac{3 \times 10^{-2}}{3 \times 10^{-2}} \Rightarrow V = 1\ \text{m/s}$.

Longueur d'onde : $\lambda = \dfrac{V}{N} = \dfrac{1}{50} = 2\ \text{cm}$.

**2.** $N = 50\ \text{Hz}$ :
- $N_e = 49\ \text{Hz}$, légèrement inférieure à N : on observe un mouvement ralenti apparent, dans le sens direct ;
- $N_e = 100\ \text{Hz} = 2N$ : on observe deux cordes immobiles.

**3.1.** Les élongations en M des ondes issues de $O_1$ et de $O_2$ :
$$y_1 = a\cos\left(\omega t - \frac{2\pi d_1}{\lambda}\right) \quad ; \quad y_2 = a\cos\left(\omega t - \frac{2\pi d_2}{\lambda}\right)$$
$y_M = y_1 + y_2 = a\left\{\cos\left(\omega t - \dfrac{2\pi d_1}{\lambda}\right) + \cos\left(\omega t - \dfrac{2\pi d_2}{\lambda}\right)\right\}$.

On a : $\cos p + \cos q = 2\cos\dfrac{p - q}{2}\cos\dfrac{p + q}{2}$, d'où
$$y_M = 2a\cos\left[\frac{\pi}{\lambda}(d_2 - d_1)\right]\cos\left[\omega t - \frac{\pi}{\lambda}(d_2 + d_1)\right]$$

**3.2.** Points d'amplitude maximale : $2a\cos\dfrac{\pi}{\lambda}(d_2 - d_1) = \pm 2a \Rightarrow \cos\dfrac{\pi}{\lambda}(d_2 - d_1) = \pm 1$
$$\Rightarrow \frac{\pi}{\lambda}(d_2 - d_1) = k\pi \Rightarrow d_2 - d_1 = k\lambda$$
Sur le segment $[O_1O_2]$ : $-d \leq d_2 - d_1 \leq d \Rightarrow -d \leq k\lambda \leq d \Rightarrow -\dfrac{d}{\lambda} \leq k \leq \dfrac{d}{\lambda}$, soit $-1{,}75 \leq k \leq 1{,}75$.

$k \in \{-1 ; 0 ; 1\}$ : il y a trois points.
""", OND, "fichier", note="Pour 3.2, le fichier prend pour la surface de l'eau la longueur d'onde trouvée sur la corde, λ = 2 cm ; l'énoncé ne la donne pas. L'échelle de la figure 1 (10^-2 s par division) est lue d'après le fichier et la partie 3 ; l'exposant est peu lisible sur la figure.")


# ═══════════════════════════════ C 2018 — session complémentaire ══════════════
# Fichier PC_C_2018_sc_corrige.pdf : « Corrigé du Bac de Sciences Physiques »,
# session complémentaire, avec barème, sans restriction d'usage → corrigés
# transcrits, erreurs du fichier corrigées et notées.

_add("bac-c-2018-sc-pc-ex1", r"""
EXERCICE 1(4pts)

à une température constante, On réalise la réduction d'un volume $V_1$ d'une solution $(S_1)$ de peroxodisulfate de potassium $K_2S_2O_8$ de concentration molaire $C_1$ par un volume $V_2$ d'une solution $(S_2)$ d'iodure de potassium KI de concentration molaire $C_2$, avec $C_2=2C_1$. $E_{I_2/I^-}$ = 0,55V et $E_{S_2O_8^{2-}/SO_4^{2-}}$ = 2,1V

**1.** Ecrire les équations des deux demi-réactions et déduire l'équation bilan.

**2.** A l'instant t=0, on mélange $n_{01}$=10mmol d'ions peroxodisulfate et $n_{02}$=20 mmol d'ions iodure pour obtenir, un volume total V= 1 L.

**2.1.** Dresser le tableau d'évolution de la réaction.

**2.2.** Déterminer les concentrations molaires initiales $[S_2O_8^{2-}]_0$ et $[I^-]_0$, respectives des ions peroxodisulfate et les ions iodures dans le mélange. Déduire $C_1$ et $C_2$.

**3.** A la date t=0, on divise le mélange précédent en 10 prélèvements identiques. Pour déterminer la quantité de matière de diiode formé à une date t>0, on refroidit chaque fois l'un des prélèvements en y versant de l'eau glacée puis on dose le diiode formé par une solution de thiosulfate de sodium $(Na_2S_2O_3)$ de concentration molaire $C_3=4.10^{-1} mol.L^{-1}$.

*Figure : Fig1, courbe $n_{I_2}$(mmol) en fonction de t(min), avec une tangente tracée*

La réaction de dosage, rapide et totale, est $2S_2O_3^{2-} + I_2 \rightarrow S_4O_6^{2-} + 2I^-$

Ce dosage a permis de tracer la courbe de variation de la quantité de matière du diiode en fonction du temps (voir fig 1 )

*D'après la figure 1 :* $n_{I_2}$ (mmol) dans le mélange en fonction de $t$ (min) ; la courbe part de l'origine et tend vers $10\ \text{mmol}$ ; à $t = 40\ \text{min}$, $n_{I_2} \approx 8\ \text{mmol}$ ; la tangente tracée en ce point passe par ($0$ ; $4{,}7\ \text{mmol}$) et ($80\ \text{min}$ ; $11{,}1\ \text{mmol}$) (lectures du corrigé).

**3.1.** Pourquoi refroidit-on chaque prélèvement ? Quel (s) facteur (s) cinétique (s) met-on en évidence ?

**3.2.** Calculer le volume $V_3$ de la solution de thiosulfate de sodium nécessaire pour doser la quantité de diiode $I_2$ formé dans un prélèvement à la date t=40 min.

**4.** Définir la vitesse de la réaction, la calculer à la date t=40 min. déduire sa vitesse volumique($V_{vol}$).

""", r"""
**1.** Les demi-équations :
$$2I^- \rightarrow 2e^- + I_2 \quad ; \quad S_2O_8^{2-} + 2e^- \rightarrow 2SO_4^{2-}$$
L'équation-bilan : $2I^- + S_2O_8^{2-} \rightarrow 2SO_4^{2-} + I_2$

**2.1.** Le tableau d'avancement :

| État de la réaction | Avancement | $S_2O_8^{2-}$ | $2I^-$ | $2SO_4^{2-}$ | $I_2$ |
|---|---|---|---|---|---|
| initial ($t = 0$) | 0 | $n_{01}$ | $n_{02}$ | 0 | 0 |
| quelconque (t) | $x$ | $n_{01} - x$ | $n_{02} - 2x$ | $2x$ | $x$ |
| final ($t_f$) | $x_f$ | $n_{01} - x_f$ | $n_{02} - 2x_f$ | $2x_f$ | $x_f$ |

**2.2.** Calcul des concentrations initiales :
$$[I^-]_0 = \frac{n_{02}}{V} = 2 \times 10^{-2}\ \text{mol/L} \quad ; \quad [S_2O_8^{2-}]_0 = \frac{n_{01}}{V} = 10^{-2}\ \text{mol/L}$$
Déduction de $C_1$ et $C_2$ : $n_{02} = 2n_{01}$, or $n_{01} = C_1V_1$ et $n_{02} = C_2V_2 = 2C_1V_2$ car $C_2 = 2C_1$ ; donc $2C_1V_2 = 2C_1V_1 \Leftrightarrow V_1 = V_2$.

D'autre part $V = V_1 + V_2$, soit $V = 2V_1 = 2V_2 \Rightarrow V_1 = V_2 = \dfrac{V}{2}$, ce qui donne
$$C_1 = \frac{n_{01}}{V_1} = \frac{2n_{01}}{V} = 2 \times 10^{-2}\ \text{mol/L} \quad \text{et} \quad C_2 = 4 \times 10^{-2}\ \text{mol/L}$$

**3.1.** On refroidit pour arrêter immédiatement la réaction (trempe). Les facteurs cinétiques mis en évidence sont la concentration (dilution par l'eau glacée) et la température.

**3.2.** Calcul du volume versé $V_3$ : $\dfrac{n_{I_2}}{1} = \dfrac{n_{S_2O_3^{2-}}}{2} \Leftrightarrow 2n_{I_2} = n_{S_2O_3^{2-}} = C_3V_3 \Rightarrow V_3 = \dfrac{2n_{I_2}}{C_3}$.

À $t = 40\ \text{min}$, le mélange contient $8\ \text{mmol}$ de diiode ; un prélèvement (le dixième du mélange) en contient $n_{I_2} = 0{,}8 \times 10^{-3}\ \text{mol}$, d'où
$$V_3 = \frac{2 \times 0{,}8 \times 10^{-3}}{4 \times 10^{-1}} = 4 \times 10^{-3}\ \text{L} = 4\ \text{mL}$$

**4.** Définition : la vitesse de la réaction est la dérivée de l'avancement (ici la quantité de diiode formé) par rapport au temps, $v = \dfrac{dx}{dt} = \dfrac{dn_{I_2}}{dt}$. Elle correspond au coefficient directeur de la tangente à la courbe au point d'abscisse $t = 40\ \text{min}$ :
$$v(40) = \frac{n_2 - n_1}{t_2 - t_1} = \frac{(11{,}1 - 4{,}7) \times 10^{-3}}{80 - 0} = 8 \times 10^{-5}\ \text{mol/min}$$
(on admet $7{,}75 \times 10^{-5} \leq v \leq 8{,}25 \times 10^{-5}\ \text{mol/min}$).

Déduction de la vitesse volumique : $V_{vol} = \dfrac{1}{V}v(40) = 8 \times 10^{-5}\ \text{mol.L}^{-1}.\text{min}^{-1}$, où $V = 1\ \text{L}$ est le volume du mélange.
""", CIN, "fichier", note="Le fichier calcule V3 avec 8 mmol de diiode et trouve 40 mL ; la courbe donne la quantité de diiode dans tout le mélange (elle tend vers 10 mmol), et un prélèvement en contient le dixième, 0,8 mmol, d'où V3 = 4 mL. Une note manuscrite du fichier donne pour la vitesse volumique une autre valeur (5,7.10^-4), qui n'est pas retenue.")

_add("bac-c-2018-sc-pc-ex2", r"""
EXERCICE 2(3pts)

On dose un volume $V_B$ = 20 mL d'une solution de base B de concentration $C_B$ par une solution d'acide chlorhydrique de concentration $C_A$ = 0,1 mol/L.

On obtient la courbe pH = f ($V_A$) ci-contre.

*Figure : courbe pH = f($V_A$), pH initial 11,1, point d'équivalence E, graduations 2 en pH et 4 mL en $V_A$*

*D'après la courbe :* $pH = 11{,}1$ pour $V_A = 0$ ; équivalence pour $V_{AE} = 16{,}8\ \text{mL}$, avec $pH_E = 5{,}2$ ; à la demi-équivalence, $pH \approx 9{,}2$ (lectures du corrigé).

**1.** S'agit-il d'une base forte ou faible ?

**2.** Ecrire l'équation de la réaction de ce dosage.

**3.** Définir l'équivalence acido-basique. Quelle est la nature de la solution obtenue à l'équivalence ? Justifier.

**4.** Calculer la concentration $C_B$.

**5.** Déterminer le pKa du couple $BH^+$/B.

**6.** A un volume V = 10 mL de base B, on ajoute un volume $V_e$ d'eau pour obtenir une nouvelle solution diluée 10 fois. Calculer $V_e$. Quel est l'effet d'une dilution sur l'ionisation d'une base faible ou forte.

**7.** Si la base B est une amine de masse molaire moléculaire M=59g/mol ; donner les différentes formules semi-développées des isomères et leurs classes.

""", r"""
**1.** Il s'agit d'une base faible, car la première partie de la courbe est incurvée et la chute du pH n'est pas importante.

**2.** L'équation de la réaction du dosage : $B + H_3O^+ \rightarrow BH^+ + H_2O$

**3.** L'équivalence acido-basique correspond à la disparition de la base dosée : les réactifs ont été mélangés dans les proportions stœchiométriques de l'équation du dosage. À l'équivalence la solution est acide, car $pH_E = 5{,}2 < 7$ (elle contient l'acide faible $BH^+$).

**4.** Calcul de la concentration $C_B$ : $n_A = n_B \Leftrightarrow C_AV_{AE} = C_BV_B \Rightarrow C_B = \dfrac{C_AV_{AE}}{V_B}$, avec $V_{AE} = 16{,}8\ \text{mL}$, soit $C_B = \dfrac{10^{-1} \times 16{,}8}{20} = 8{,}4 \times 10^{-2}\ \text{mol/L}$.

**5.** $pK_A = pH_{1/2}$, ordonnée du point d'abscisse $V_A = \dfrac{V_{AE}}{2}$ ; graphiquement, $pK_A \approx 9{,}2$.

**6.** Lors de la dilution, la quantité de base se conserve : $n = n' \Leftrightarrow CV = C'V' \Rightarrow C' = \dfrac{CV}{V'} = \dfrac{C}{10}$ et $V' = 10V$, alors $V_e = V' - V = 9V = 90\ \text{mL}$.

La dilution augmente l'ionisation des bases faibles et n'a pas d'effet sur l'ionisation des bases fortes (totale).

**7.** Les amines saturées ont pour formule $C_nH_{2n+3}N$ : $M = 14n + 17 \Rightarrow n = \dfrac{M - 17}{14} = 3$. La formule brute est $C_3H_9N$ :
- $CH_3-CH_2-CH_2-NH_2$ : propan-1-amine (primaire) ;
- $CH_3-CH(NH_2)-CH_3$ : propan-2-amine (primaire) ;
- $CH_3-CH_2-NH-CH_3$ : N-méthyléthanamine (secondaire) ;
- $CH_3-N(CH_3)-CH_3$ : N,N-diméthylméthanamine, ou triméthylamine (tertiaire).
""", AB, "fichier", chapitres=[ORG], note="Pour 5, une note manuscrite du fichier donne 9,4 ; à partir du pH initial, pKA = 2 × 11,1 − 14 − log(8,4.10^-2) ≈ 9,3, ce qui confirme la lecture graphique de 9,2 à la précision du graphe. Pour 7, la liste imprimée du fichier, rayée, est remplacée par la liste manuscrite des quatre isomères, qui est retenue.")

_add("bac-c-2018-sc-pc-ex3", r"""
EXERCICE 3(4pts)

Sur un tremplin de surface parfaitement lisse incliné d'un angle α =30° par rapport à l'horizontale, un jouet S d'enfant constitué d'une petite voiture en partie cassable initialement au repos au point A, est tiré par une force constante $\vec{F}$, inclinée d'un angle θ par rapport au plan du tremplin.

Ce jouet S a une masse m=100g. (Voir fig2)

On donne cosθ = 0,8 ; AB = 2m ; AC=2,7m.

*Figure : fig2, tremplin AC incliné de α, force $\vec{F}$ en B, repère (C, x, y), sol AD*

**1.** La vitesse atteinte par S au point B après le parcours rectiligne AB est égale à $V_B$ = 4 $m.s^{-1}$.

**1.1.** Calculer la valeur de $\vec{F}$.

**1.2.** Déterminer la nature du mouvement de S sur le trajet AB.

**1.3.** Au point B, l'action de la force $\vec{F}$ cesse, le solide poursuit son mouvement rectiligne jusqu'au sommet C du tremplin. Déterminer la nature du mouvement de S sur le trajet BC. Calculer la vitesse de S au point C.

**2.** Le solide quitte le tremplin au point C, origine du repère $(C, \vec{i}, \vec{j})$.

**2.1.** Déterminer l'équation cartésienne de la trajectoire de S dans le repère $(C, \vec{i}, \vec{j})$. L'instant de passage de S en C est considéré comme origine des dates.

**2.2.** S atteint le sol au point d'impact D. Calculer les coordonnées de ce point D.

""", r"""
**1.1.** Calcul de F, par le théorème de l'énergie cinétique entre A et B (la réaction du tremplin, lisse, ne travaille pas) :
$$\frac{1}{2}mV_B^2 = -mgAB\sin\alpha + F \cdot AB\cos\theta \Rightarrow F = \frac{mV_B^2 + 2mgAB\sin\alpha}{2AB\cos\theta} = \frac{0{,}1 \times 16 + 2 \times 0{,}1 \times 10 \times 2 \times 0{,}5}{2 \times 2 \times 0{,}8} = 1{,}125\ \text{N}$$

**1.2.** Nature du mouvement entre A et B : $\sum \vec{F}_{ext} = m\vec{a} \Leftrightarrow \vec{P} + \vec{R} + \vec{F} = m\vec{a}$.

Par projection sur $\overrightarrow{AB}$, on obtient : $-P\sin\alpha + F\cos\theta = ma \Rightarrow a = \dfrac{-P\sin\alpha + F\cos\theta}{m} = 4\ \text{m/s}^2$ : le mouvement est rectiligne uniformément varié (accéléré).

**1.3.** Nature du mouvement entre B et C : $\sum \vec{F}_{ext} = m\vec{a} \Leftrightarrow \vec{P} + \vec{R} = m\vec{a}$.

Par projection sur $\overrightarrow{AB}$, on obtient : $-P\sin\alpha = ma \Rightarrow a = -g\sin\alpha = -5\ \text{m/s}^2$ : le mouvement est rectiligne uniformément retardé.

Expression de $V_C$ : en utilisant le théorème de l'énergie cinétique, on obtient $\dfrac{1}{2}mV_C^2 - \dfrac{1}{2}mV_B^2 = -mgh$ avec $h = BC\sin\alpha$ ($BC = AC - AB = 0{,}7\ \text{m}$), soit
$$V_C = \sqrt{V_B^2 - 2gBC\sin\alpha} = \sqrt{16 - 2 \times 10 \times 0{,}7 \times 0{,}5} = 3\ \text{m/s}$$

**2.1.** Étude du mouvement après C. Conditions initiales : $x_0 = 0$, $y_0 = 0$ ; $V_{Cx} = V_C\cos\alpha$, $V_{Cy} = V_C\sin\alpha$.

En appliquant la R.F.D., on obtient : $\sum \vec{F}_{ext} = m\vec{a} \Leftrightarrow \vec{P} = m\vec{a}$ :
$$a_x = 0,\ a_y = -g \ ; \quad V_x = V_C\cos\alpha,\ V_y = -gt + V_C\sin\alpha \ ; \quad x = (V_C\cos\alpha)t \ (1),\ y = -\frac{1}{2}gt^2 + (V_C\sin\alpha)t \ (2)$$
L'équation de la trajectoire : (1) donne $t = \dfrac{x}{V_C\cos\alpha}$ ; en remplaçant dans (2), on trouve :
$$y = -\frac{g}{2V_C^2\cos^2\alpha}x^2 + x\tan\alpha \approx -0{,}74x^2 + 0{,}58x \quad (3)$$

**2.2.** Les coordonnées du point D : au point D, $y_D = -h = -AC\sin\alpha = -1{,}35\ \text{m}$ ; en remplaçant dans (3), on trouve :
$$-0{,}74x^2 + 0{,}58x = -1{,}35 \Leftrightarrow -0{,}74x^2 + 0{,}58x + 1{,}35 = 0$$
$\Delta = 0{,}58^2 + 4 \times 0{,}74 \times 1{,}35 \approx 4{,}33$ ; $\sqrt{\Delta} \approx 2{,}08$, soit $x_D = \dfrac{-0{,}58 - 2{,}08}{2 \times (-0{,}74)} \approx 1{,}8\ \text{m}$.

D'où D ($1{,}8\ \text{m}$ ; $-1{,}35\ \text{m}$).
""", CH, "fichier", chapitres=[MCU], note="Le fichier écrit Δ = 0,33 + 4 × 0,74 × 1,35 = 3,29 ; la somme vaut 4,33, et c'est bien √4,33 ≈ 2,08 que le fichier utilise ensuite (même résultat, xD ≈ 1,8 m).")

_add("bac-c-2018-sc-pc-ex4", r"""
EXERCICE 4(4pts)

Une barre MM' homogène, de masse m, peut glisser sans frottement sur deux rails métalliques AC et A'C' espacés d'une distance l et contenus dans un plan incliné d'un angle α par apport au plan vertical.

Pendant tout le temps que dure le mouvement, la barre reste perpendiculaire aux rails et maintient entre eux le contact électrique en M et en M'. Les points A et A' sont réunis par un conducteur ohmique de résistance R et un interrupteur K.

L'ensemble du dispositif est plongé dans un champ magnétique uniforme vertical ascendant $\vec{B}$.

*Figure : rails AC et A'C', barre MM', angle α*

On néglige dans tout l'exercice, l'intensité du champ magnétique terrestre et les résistances de la barre et des rails.

On ferme le circuit et on abandonne la barre sans vitesse initiale en AA' à l'instant t=0s.

**1.** Etablir en fonction de la vitesse V de la barre, de l et B l'expression de la force électromotrice e induite dans le circuit.

**2.** Préciser, sur un schéma, le sens de l'intensité i du courant qui le parcourt.

**3.** Déterminer la direction, le sens et l'expression de la force électromagnétique $\vec{f}$ qui agit sur la barre.

**4.** Montrer que la vitesse V de la barre tend vers une valeur limite $V_m$ que l'on calculera.

Données : l=20cm ; m=20g ; α=60° ; R=0,1Ω ; B=1T.

""", r"""
**1.** L'expression de la f.é.m. : posons $AM = x$ ; la surface du circuit est $S = AM \cdot MM' = xl$ et le flux magnétique à travers le circuit est $\Phi = \vec{B} \cdot S\vec{n} = Blx\cos\theta$.

La distance $AM = x$ variant en fonction du temps, le flux $\Phi$ est variable et la f.é.m. induite dans le circuit est
$$e = -\frac{d\Phi}{dt} = -Bl\frac{dx}{dt}\cos\theta = -BlV\cos\theta = BlV\sin\alpha \quad \text{car} \quad \theta = \frac{\pi}{2} + \alpha$$

**2.** La vitesse étant positive, la f.é.m. e est positive : le courant circule dans le sens choisi pour orienter le circuit, c'est-à-dire de M' vers M dans la barre, et sa valeur est $i = \dfrac{BlV\sin\alpha}{R}$.

**3.** Les caractéristiques de la force de Laplace $\vec{f}$ qui s'exerce sur la barre :
- direction : $\vec{f}$ est horizontale (perpendiculaire à $\vec{B}$ vertical et à la barre) ;
- sens : $\vec{f}$ est dirigée vers la gauche sur la figure ; elle s'oppose au déplacement de la barre (loi de Lenz) ;
- module : $f = ilB = \dfrac{B^2l^2V\sin\alpha}{R}$.

**4.** La barre glisse sur les rails sous l'effet de son poids : $\sum \vec{F} = m\vec{a} \Leftrightarrow \vec{f} + \vec{P} + \vec{R}_n = m\vec{a}$.

En projetant suivant le sens du déplacement (le plan des rails fait l'angle α avec la verticale), on obtient :
$$mg\cos\alpha - f\sin\alpha = ma \Leftrightarrow a = g\cos\alpha - \frac{B^2l^2V\sin^2\alpha}{mR}$$
Au départ la barre est au repos ($V_0 = 0$) : la valeur initiale de l'accélération est $a_0 = g\cos\alpha > 0$. La barre accélère et prend une vitesse positive croissante ; la vitesse croît aussi longtemps que l'accélération reste positive, c'est-à-dire tant que $g\cos\alpha - \dfrac{B^2l^2V\sin^2\alpha}{mR} > 0$.

Lorsque la vitesse atteint la valeur $V_m$ telle que l'accélération s'annule, la vitesse garde cette valeur constante, qui apparaît donc comme la vitesse limite de la barre :
$$g\cos\alpha - \frac{B^2l^2V_m\sin^2\alpha}{mR} = 0 \Leftrightarrow V_m = \frac{mRg\cos\alpha}{B^2l^2\sin^2\alpha} = \frac{0{,}02 \times 0{,}1 \times 10 \times 0{,}5}{1 \times 0{,}04 \times 0{,}75} = \frac{1}{3}\ \text{m/s}$$
""", IND, "fichier", note="Le fichier note r la résistance R de l'énoncé ; on écrit R. Le sens du courant (2) et celui de la force (3) se lisent sur le schéma du fichier, décrit en mots.")

_add("bac-c-2018-sc-pc-ex5", r"""
EXERCICE 5(5pts)

Une portion de circuit MN, alimenté par une tension alternativement sinusoïdale d'expression $u(t)=8,4\sqrt{2}\cos(100\pi t + \varphi)$ comprend un conducteur ohmique de résistance $R_1$ et une bobine de résistance $R_2$ et d'inductance L(voir schéma).

*Figure : schéma, ampèremètre A, conducteur ohmique $R_1$ et bobine entre M et N, tensions $u_1(t)$ et $u_2(t)$*

**1.** Répondre par vrai ou faux aux affirmations suivantes :

• $u(t)=u_1(t) + u_2(t)$

• $U=U_1 + U_2$

• $U_m=U_{1m} + U_{2m}$

• $Z= Z_1 + Z_2$ où Z, $Z_1$ et $Z_2$ sont respectivement, les impédances de la portion MN, du conducteur ohmique et de la bobine.

**2.** Ecrire l'expressions de $Z_1$, $Z_2$ et Z en fonction de $R_1$, $R_2$, L et ω (ω pulsation de u(t)).

**3.** L'ampèremètre indique une intensité I=0,7A. À l'aide d'un voltmètre, on mesure $U_1$=5,6V et $U_2$=4,75V.

**3.1.** Calculer les impédances Z, $Z_1$ et $Z_2$.

**3.2.** En déduire les valeurs de $R_1$, $R_2$ et L.

**3.3.** Calculer la phase φ de u(t) par rapport à l'intensité du courant i(t). Ecrire l'expression horaire de i(t).

""", r"""
**1.** Réponses aux affirmations :
- $u(t) = u_1(t) + u_2(t)$ : vrai (additivité des tensions instantanées) ;
- $U = U_1 + U_2$ : faux ;
- $U_m = U_{1m} + U_{2m}$ : faux ;
- $Z = Z_1 + Z_2$ : faux.

**2.** Les expressions des impédances :
$$Z_1 = R_1 \ ; \quad Z_2 = \sqrt{R_2^2 + (L\omega)^2} \ ; \quad Z = \sqrt{(R_1 + R_2)^2 + (L\omega)^2}$$

**3.1.** Calcul des impédances : $Z_1 = \dfrac{U_1}{I} = \dfrac{5{,}6}{0{,}7} = 8\ \Omega$ ; $Z_2 = \dfrac{U_2}{I} = \dfrac{4{,}75}{0{,}7} \approx 6{,}79\ \Omega$ ; $Z = \dfrac{U}{I} = \dfrac{8{,}4}{0{,}7} = 12\ \Omega$.

**3.2.** Calcul de $R_1$ : $R_1 = Z_1 = 8\ \Omega$.

Calcul de $R_2$ : $Z_2^2 = R_2^2 + (L\omega)^2$ (1) et $Z^2 = (R_1 + R_2)^2 + (L\omega)^2$ (2) ;
$$(2) - (1) \Leftrightarrow Z^2 - Z_2^2 = (R_1 + R_2)^2 - R_2^2 \Rightarrow R_2 = \frac{Z^2 - Z_2^2 - R_1^2}{2R_1} \approx 2{,}12\ \Omega$$
Calcul de L : $Z_2^2 = R_2^2 + (L\omega)^2 \Rightarrow L = \dfrac{\sqrt{Z_2^2 - R_2^2}}{\omega} = \dfrac{\sqrt{6{,}79^2 - 2{,}12^2}}{100\pi} \approx 0{,}02\ \text{H}$.

**3.3.** Calcul du déphasage : $\cos\varphi = \dfrac{R_1 + R_2}{Z} = \dfrac{10{,}12}{12} \approx 0{,}84 \Rightarrow \varphi \approx 0{,}57\ \text{rad}$ (environ 32,5°) ; la tension est en avance sur l'intensité (circuit inductif).

Expression de i : en prenant u(t) comme dans l'énoncé, $i(t) = 0{,}7\sqrt{2}\cos(100\pi t)$ (en A), avec $u(t) = 8{,}4\sqrt{2}\cos(100\pi t + 0{,}57)$.
""", RLC, "fichier", note="Le fichier imprime cos φ = 0,74 et φ = 0,73 rad, puis corrige à la main en 31,8° = 0,55 rad ; avec R1 + R2 = 10,12 Ω et Z = 12 Ω, cos φ ≈ 0,84 et φ ≈ 0,57 rad (32,5°).")


CHECKS = {
    "bac-d-2018-sn-pc-ex1": [
        "close(Rational(88, 10)/88, Rational(1, 10)) and close(Rational(528, 100)/88, Rational(6, 100))",
        "close(Rational(4, 100)/Rational(1, 10), Rational(4, 10))",
        "close(Rational(6, 100)*18, Rational(108, 100)) and close(Rational(4, 100)*46, Rational(184, 100)) and close(Rational(4, 100)*60, Rational(24, 10))",
    ],
    "bac-d-2018-sn-pc-ex2": [
        "close(2*10**-1*10/20, 10**-1)",
        "abs(N(-log(10**-14*Rational(1, 10)*20/(10**Rational(-102, 10)*30), 10)) - 5) < 0.05",
    ],
    "bac-d-2018-sn-pc-ex4": [
        "close(Rational(5, 10)/50, 10**-2)",
        "close(2*pi*Rational(225, 10000)/10**-2, Rational(9, 2)*pi)",
        "close(Rational(5, 10)*5*10**-2, Rational(25, 1000))",
        "close(floor(Rational(35, 1000)/10**-2)*2 + 1, 7)",
    ],
    "bac-d-2018-sc-pc-ex1": [
        "close(2*10**-2*Rational(8, 10)*10**-3/(2*10**-2), Rational(8, 10)*10**-3) and close(2*Rational(8, 10)*10**-3/(4*10**-1), 4*10**-3)",
        "close(2*10**-2/1, 2*10**-2)",
        "close((Rational(111, 10) - Rational(47, 10))*10**-3/80, 8*10**-5)",
    ],
    "bac-d-2018-sc-pc-ex2": [
        "close((Rational(48, 10) + 2)/2, Rational(34, 10))",
        "close(10**(Rational(48, 10) - 2*Rational(39, 10)), 10**-3) and close(10**-2*5/10**-3 - 5, 45)",
        "close(14*1 + 59, 73)",
    ],
    "bac-d-2018-sc-pc-ex4": [
        "close(Rational(4, 5), Rational(8, 10)) and close(Rational(8, 10)*Rational(2, 10)*1, Rational(16, 100))",
        "close(Rational(16, 100)/Rational(2, 100), 8)",
        "close(4*Rational(2, 10)*1, Rational(8, 10)) and close(Rational(8, 10)/5, Rational(16, 100))",
        "close(Rational(16, 100)*Rational(2, 10)*1, Rational(32, 1000))",
    ],
    "bac-c-2018-sn-pc-ex1": [
        "close(Rational(18, 10)/18, Rational(1, 10)) and close(Rational(88, 10)/88, Rational(1, 10)) and close(Rational(528, 100)/88, Rational(6, 100)) and close(Rational(4, 100)/Rational(1, 10), Rational(4, 10))",
        "close(Rational(6, 100)*18, Rational(108, 100)) and close(Rational(4, 100)*46, Rational(184, 100)) and close(Rational(4, 100)*60, Rational(24, 10))",
    ],
    "bac-c-2018-sn-pc-ex2": [
        "abs(N(10**Rational(-31, 10)) - 8*10**-4) < 10**-5 and close(4*10**-2 - 8*10**-4, Rational(392, 100)*10**-2) and close(8*10**-4/(4*10**-2), Rational(2, 100))",
        "abs(N(-log(Rational(158, 100)*10**-5, 10)) - Rational(48, 10)) < 0.01 and close(Rational(3, 5)*100, 60) and close(2*10**-3*60, 3*10**-3*40)",
    ],
    "bac-c-2018-sn-pc-ex3": [
        "abs(N(4*pi**2*(Rational(385, 1000)*10**9)**3/(Rational(667, 100)*10**-11*(Rational(273, 10)*86400)**2)) - 6*10**24) < 10**23",
        "abs(N(cbrt(Rational(667, 100)*10**-11*6*10**24*86400**2/(4*pi**2)))/1000 - 6380 - 35900) < 30",
    ],
    "bac-c-2018-sn-pc-ex4": [
        "abs(N(Rational(25, 10)*sin(14*pi/180)/(Rational(48, 10)*Rational(125, 1000))) - 1) < 0.01 and close(Rational(48, 10)*Rational(125, 1000)*Rational(15, 10)/Rational(25, 10), Rational(36, 100))",
        "abs(N(atan(Rational(36, 100))*180/pi) - Rational(198, 10)) < 0.01 and abs(N(Rational(25, 10)*sin(pi/9)/(2*Rational(15, 10)*Rational(25, 1000))) - Rational(114, 10)) < 0.01",
    ],
    "bac-c-2018-sn-pc-ex5": [
        "close(1/(2*Rational(1, 100)), 50) and close(Rational(3, 100)/Rational(3, 100), 1) and close(Rational(1, 50), Rational(2, 100)) and close(Rational(35, 10)/2, Rational(175, 100))",
    ],
    "bac-c-2018-sc-pc-ex1": [
        "close(20*10**-3/1, 2*10**-2) and close(2*10*10**-3/1, 2*10**-2) and close(2*Rational(8, 10)*10**-3/(4*Rational(1, 10)), 4*10**-3) and close((Rational(111, 10) - Rational(47, 10))*10**-3/80, 8*10**-5)",
    ],
    "bac-c-2018-sc-pc-ex2": [
        "close(Rational(1, 10)*Rational(168, 10)/20, Rational(84, 1000)) and close(9*10, 90) and close((59 - 17)/14, 3)",
        "abs(N(2*Rational(111, 10) - 14 - log(Rational(84, 1000), 10)) - Rational(93, 10)) < 0.03",
    ],
    "bac-c-2018-sc-pc-ex3": [
        "close((Rational(1, 10)*16 + 2*Rational(1, 10)*10*2*Rational(1, 2))/(2*2*Rational(8, 10)), Rational(1125, 1000)) and close((-Rational(1, 2) + Rational(1125, 1000)*Rational(8, 10))/Rational(1, 10), 4)",
        "close(sqrt(16 - 2*10*Rational(7, 10)*Rational(1, 2)), 3) and abs(N(10/(2*9*Rational(3, 4))) - Rational(74, 100)) < 0.005 and abs(N(tan(pi/6)) - Rational(58, 100)) < 0.005",
        "abs(N((Rational(58, 100) + sqrt(Rational(58, 100)**2 + 4*Rational(74, 100)*Rational(135, 100)))/(2*Rational(74, 100))) - Rational(18, 10)) < 0.01 and close(Rational(27, 10)*Rational(1, 2), Rational(135, 100))",
    ],
    "bac-c-2018-sc-pc-ex4": [
        "close(Rational(2, 100)*Rational(1, 10)*10*Rational(1, 2)/(1*Rational(4, 100)*Rational(3, 4)), Rational(1, 3))",
    ],
    "bac-c-2018-sc-pc-ex5": [
        "close(Rational(56, 10)/Rational(7, 10), 8) and close(Rational(84, 10)/Rational(7, 10), 12) and abs(N(Rational(475, 100)/Rational(7, 10)) - Rational(679, 100)) < 0.005",
        "abs(N((144 - (Rational(475, 70))**2 - 64)/16) - Rational(212, 100)) < 0.005",
        "abs(N(sqrt((Rational(475, 70))**2 - Rational(212, 100)**2)/(100*pi)) - Rational(2, 100)) < 0.001 and abs(N(acos(Rational(1012, 1200))) - Rational(57, 100)) < 0.005",
    ],
}
