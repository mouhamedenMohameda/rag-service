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

from pc_chapitres import AB, CIN, IND, LAP, OND, ORG  # noqa: E402,F401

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
}
