"""Physique-chimie — corrigés des épreuves de 2019 dont l'énoncé est vérifié
dans content/pc_sujets (le corrigé remplace alors le renvoi « tombé au bac »).

Énoncés : repris tels quels de content/pc_sujets/PC_<série>_2019_<session>.md
(vérifiés contre le PDF du sujet).

Corrigés, selon le fichier PC_<série>_2019_<session>_corrige.pdf servi par le site :
- fichier sans restriction d'usage : corrigé transcrit (``source="fichier"``) ;
  une partie absente est rédigée et marquée « *Complément BacUp (non officiel).* » ;
- fichier dont l'auteur interdit la modification ou l'usage commercial, ou pas de
  fichier : corrigé rédigé par BacUp selon les habitudes des correcteurs
  mauritaniens (``source="bacup"``, marqué « *Corrigé BacUp (non officiel).* ») ;
  le fichier ne sert qu'à vérifier les résultats, ses écarts vont dans ``note``.
Chaque application numérique est refaite dans CHECKS (fin de fichier).

Chargement (après simulation) :
    python scripts/load_enonces.py pc_corriges_2019 --apply
    python scripts/load_corrections.py pc_corriges_2019 --apply
"""

from pc_chapitres import AB, CH, CIN, IND, LAP, MCU, OPT, ORG, OSC, PHOTO, RLC  # noqa: E402,F401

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


# ═══════════════════════════════ D 2019 — session normale ═════════════════════
# Fichier PC_D_2019_sn_corrige.pdf (« Corrigé de la session normale 2019 du bac de
# PC série D », avec barème), sans mention de restriction → corrigés transcrits.
# L'exercice 4 est dans pc_cinematique.

_add("bac-d-2019-sn-pc-ex1", r"""
EXERCICE 1 (4,25pts)

On réalise l'oxydation des ions iodures $I^-$ par l'ion peroxodisulfate selon la réaction totale : $2I^- + S_2O_8^{2-} \rightarrow I_2 + 2SO_4^{2-}$

A une date t=0s on mélange une solution $S_1$ de peroxodisulfate de potassium de concentration $C_1$ et de volume $V_1=50mL$ et une solution $S_2$ d'iodure de potassium KI de concentration $C_2=0{,}1$ mol/L de volume $V_2=50mL$.

**1.** Pour suivre la formation du diiode, on opère sur des prélèvements de même volume $V_0$ qu'on dose aux dates t avec une solution de $Na_2S_2O_3$ de concentration molaire C=0,02mol/L.

Les résultats expérimentaux permettent de tracer la courbe $[I_2]=f(t)$ représentée sur la figure.

*D'après la figure :* $[I_2]$ en $10^{-2}\ \text{mol/L}$, $t$ en min (graduations 0 à 70) ; la courbe croît puis atteint un palier à $2 \times 10^{-2}\ \text{mol/L}$ ; la tangente à l'origine passe par le point ($10\ \text{min}$ ; $2 \times 10^{-2}\ \text{mol/L}$) ; à $t = 10\ \text{min}$, $[I_2] \approx 1{,}3 \times 10^{-2}\ \text{mol/L}$ (lecture approchée).

**1.1.** Calculer la concentration initiale $[I^-]_0$ dans le mélange.

**1.2.** En utilisant la courbe, montrer que $S_2O_8^{2-}$ est le réactif limitant dans le mélange réactionnel. En déduire la concentration initiale $[S_2O_8^{2-}]_0$ dans le mélange ainsi que la valeur de $C_1$.

**1.3.** Recopier et compléter le tableau descriptif d'évolution du système chimique.

| Etat de la réaction | Avancement volumique | Concentrations : $2I^-$ + $S_2O_8^{2-}$ → $I_2$ + $2SO_4^{2-}$ |
|---|---|---|
| Etat initial |  |  |
| Etat en cours |  |  |
| Etat final |  |  |

**2.** Montrer que la vitesse volumique de la réaction à une date t donnée s'exprime par la relation: $v(t) = -\dfrac{d[I^-]}{2dt}$. Déterminer sa valeur initiale.

**3.1.** Ecrire l'équation de la réaction du dosage.

**3.2.** Calculer à l'instant t=10 min, le volume V de la solution de $Na_2S_2O_3$ nécessaire à l'équivalence sachant que $V_0=10mL$.

**4.** On refait la même expérience, mais en ajoutant au mélange réactionnel 25 mL d'eau distillée. Dire en le justifiant sans faire de calcul:

- Si l'avancement maximal de la réaction augmente, diminue ou reste le même.

- Si le temps de la demi-réaction augmente, diminue ou reste le même.
""", r"""
**1.1.** $[I^-]_0 = \dfrac{C_2 V_2}{V_1 + V_2} = \dfrac{0{,}1 \times 50}{100} = 5 \times 10^{-2}\ \text{mol/L}$

**1.2.** D'après le graphe, $[I_2]_{max} = 2 \times 10^{-2}\ \text{mol/L}$. Or $\dfrac{[I^-]_0}{2} = 2{,}5 \times 10^{-2}\ \text{mol/L} > [I_2]_{max}$ : $I^-$ est le réactif en excès et $S_2O_8^{2-}$ est le réactif limitant, car la réaction est totale.

Déduction de $[S_2O_8^{2-}]_0$ : $\dfrac{[S_2O_8^{2-}]_0}{1} = \dfrac{[I_2]_{max}}{1} \Rightarrow [S_2O_8^{2-}]_0 = 2 \times 10^{-2}\ \text{mol/L}$.

Déduction de $C_1$ : $[S_2O_8^{2-}]_0 = \dfrac{C_1 V_1}{V_1 + V_2} \Rightarrow C_1 = \dfrac{[S_2O_8^{2-}]_0 (V_1 + V_2)}{V_1} = 4 \times 10^{-2}\ \text{mol/L}$.

**1.3.** Tableau d'avancement ($y$ : avancement volumique) :

| État de la réaction | Avancement volumique | $2I^-$ | $S_2O_8^{2-}$ | $I_2$ | $2SO_4^{2-}$ |
|---|---|---|---|---|---|
| État initial ($t = 0$) | $0$ | $[I^-]_0$ | $[S_2O_8^{2-}]_0$ | $0$ | $0$ |
| État en cours | $y$ | $[I^-]_0 - 2y$ | $[S_2O_8^{2-}]_0 - y$ | $y$ | $2y$ |
| État final ($t_f$) | $y_f$ | $[I^-]_0 - 2y_f$ | $[S_2O_8^{2-}]_0 - y_f$ | $y_f$ | $2y_f$ |

**2.** $v(t) = \dfrac{dy}{dt}$ avec $[I^-] = [I^-]_0 - 2y$, donc $\dfrac{d[I^-]}{dt} = -2\dfrac{dy}{dt}$, d'où $v(t) = -\dfrac{d[I^-]}{2dt}$.

Vitesse initiale : $v(t) = \dfrac{dy}{dt} = \dfrac{d[I_2]}{dt}$, qui correspond au coefficient directeur de la tangente à la courbe au point d'abscisse $t = 0$ :
$$v_0 = \frac{2 \times 10^{-2} - 0}{10 - 0} = 2 \times 10^{-3}\ \text{mol.L}^{-1}.\text{min}^{-1}$$

**3.1.** $I_2 + 2e^- \rightarrow 2I^-$ et $2S_2O_3^{2-} \rightarrow S_4O_6^{2-} + 2e^-$, d'où l'équation du dosage :
$$I_2 + 2S_2O_3^{2-} \rightarrow 2I^- + S_4O_6^{2-}$$

**3.2.** D'après l'équation bilan : $\dfrac{n_{I_2}}{1} = \dfrac{n_{S_2O_3^{2-}}}{2} \Leftrightarrow 2[I_2]V_0 = CV \Rightarrow V = \dfrac{2[I_2]V_0}{C}$.

Graphiquement, à $t = 10\ \text{min}$, $[I_2] = 1{,}3 \times 10^{-2}\ \text{mol/L}$, d'où
$$V = \frac{2 \times 1{,}3 \times 10^{-2} \times 10}{2 \times 10^{-2}} = 13\ \text{mL}$$

**4.**
- La dilution conserve la quantité de matière des réactifs, donc l'avancement maximal ne sera pas modifié.
- La dilution diminue les concentrations, donc la vitesse : le temps de la demi-réaction augmente.
""", CIN, "fichier", note="Valeurs lues sur la courbe (palier, tangente à l'origine, [I2] à 10 min).")

_add("bac-d-2019-sn-pc-ex2", r"""
EXERCICE 2 (4,75pts)

**1.** On prépare un litre de solution en dissolvant 0,6g d'un acide organique RCOOH dans l'eau.

On prélève $20cm^3$ de cette solution qu'on dose par une solution d'hydroxyde de sodium de concentration 0,02mol/L. Il faut verser $10cm^3$ de la solution d'hydroxyde de sodium pour obtenir l'équivalence.

**1.1.** Calculer la concentration de la solution d'acide.

**1.2.** En déduire la masse molaire de l'acide. Quelle est sa formule semi-développée ?

**2.** On dissout 11,1g de l'acide $C_2H_5COOH$ dans 30mL d'eau de façon à obtenir une solution notée S de pH=2,6.

**2.1.** Calculer le coefficient d'ionisation $\alpha$ de cet acide. Conclure.

**2.2.** Calculer la valeur du pKa du couple $C_2H_5COOH/C_2H_5COO^-$.

**2.3.** On mélange 40mL de la solution S avec 25mL d'une solution d'hydroxyde de sodium de concentration $4.10^{-1}mol/L$. Quel nom donne-t-on à ce mélange ? Préciser son pH.

**3.** On mélange 15,3g de propanoate d'éthyle et 2,7g d'eau.

**3.1.** Ecrire l'équation de la réaction.

**3.2.** Déterminer la composition du mélange à l'équilibre s'il se forme 3,7g d'acide propanoïque. En déduire la valeur de la constante d'équilibre K.

**3.3.** On voudrait obtenir 0,12mol d'acide. Dans ce but on ajoute x mol d'eau au mélange précédemment en équilibre. Calculer x.
""", r"""
**1.1.** À l'équivalence $n_a = n_b$ : $C_a V_a = C_b V_b \Rightarrow C_a = \dfrac{C_b V_{bE}}{V_a} = \dfrac{2 \times 10^{-2} \times 10}{20} = 10^{-2}\ \text{mol/L}$

**1.2.** $n_a = \dfrac{m}{M} = C_a V_S \Rightarrow M = \dfrac{m}{C_a V_S} = \dfrac{0{,}6}{10^{-2} \times 1} = 60\ \text{g/mol}$.

Formule : $C_nH_{2n+1}COOH$, $M = 14n + 46$, soit $14n + 46 = 60 \Rightarrow n = 1$ : formule brute $C_2H_4O_2$ et formule semi-développée $CH_3-COOH$ (acide éthanoïque).

**2.** *Le barème officiel accorde les points de cette question à tous les candidats, sans corrigé.*

*Complément BacUp (non officiel).*

**2.1.** $n = \dfrac{11{,}1}{74} = 0{,}15\ \text{mol}$ dans $30\ \text{mL}$ : $C = \dfrac{0{,}15}{0{,}030} = 5\ \text{mol/L}$. $[H_3O^+] = 10^{-2{,}6} = 2{,}5 \times 10^{-3}\ \text{mol/L}$, d'où
$$\alpha = \frac{[H_3O^+]}{C} = \frac{2{,}5 \times 10^{-3}}{5} = 5 \times 10^{-4}$$
$\alpha \ll 1$ : l'acide propanoïque est un acide faible, très peu ionisé.

**2.2.** $K_a = \dfrac{[H_3O^+]^2}{C - [H_3O^+]} \approx \dfrac{(2{,}5 \times 10^{-3})^2}{5} = 1{,}26 \times 10^{-6}$, soit $pK_a \approx 5{,}9$.

**2.3.** $n_A = 5 \times 0{,}040 = 0{,}2\ \text{mol}$ et $n_B = 0{,}4 \times 0{,}025 = 0{,}01\ \text{mol}$ : le mélange contient l'acide et sa base conjuguée ; ce n'est pas la demi-équivalence.

Ces résultats montrent l'incohérence des données : le $pK_a$ réel du couple vaut environ $4{,}9$. Avec un volume de solution de $300\ \text{mL}$ (et non $30\ \text{mL}$), on trouverait $C = 0{,}5\ \text{mol/L}$, $\alpha = 0{,}5\ \%$, $pK_a = 4{,}9$, et en 2.3 $n_A = 0{,}02\ \text{mol} = 2n_B$ : le mélange serait à la demi-équivalence, une solution tampon de $pH = pK_a = 4{,}9$.

**3.1.** Hydrolyse de l'ester :
$$CH_3-CH_2-COO-CH_2-CH_3 + H_2O \rightleftharpoons CH_3-CH_2-COOH + CH_3-CH_2-OH$$

**3.2.** À l'état initial : $(n_E)_0 = \dfrac{m_E}{M_E} = \dfrac{15{,}3}{102} = 0{,}15\ \text{mol}$ ; $(n_{eau})_0 = \dfrac{2{,}7}{18} = 0{,}15\ \text{mol}$.

À l'équilibre : $(n_{al})_f = (n_{ac})_f = \dfrac{m_{ac}}{M_{ac}} = \dfrac{3{,}7}{74} = 0{,}05\ \text{mol}$ ; $(n_E)_f = (n_{eau})_f = 0{,}15 - 0{,}05 = 0{,}1\ \text{mol}$.

| | Avancement | Ester | $H_2O$ | Acide | Alcool |
|---|---|---|---|---|---|
| État initial | $0$ | $0{,}15$ | $0{,}15$ | $0$ | $0$ |
| État intermédiaire | $x$ | $0{,}15 - x$ | $0{,}15 - x$ | $x$ | $x$ |
| État final | $x_f = 0{,}05$ | $0{,}1$ | $0{,}1$ | $0{,}05$ | $0{,}05$ |

$$K = \frac{(n_{ac})_{eq}(n_{al})_{eq}}{(n_E)_{eq}(n_{eau})_{eq}} = \frac{0{,}05 \times 0{,}05}{0{,}1 \times 0{,}1} = 0{,}25$$

**3.3.** On ajoute $X$ mol d'eau au mélange en équilibre :

| | Avancement | Ester | $H_2O$ | Acide | Alcool |
|---|---|---|---|---|---|
| Départ | $0$ | $0{,}1$ | $0{,}1 + X$ | $0{,}05$ | $0{,}05$ |
| Nouvel équilibre | $x_f$ | $0{,}1 - x_f$ | $0{,}1 + X - x_f$ | $0{,}05 + x_f$ | $0{,}05 + x_f$ |

$(n_{ac}) = 0{,}12\ \text{mol} = 0{,}05 + x_f \Rightarrow x_f = 0{,}07\ \text{mol}$. Comme K ne varie pas :
$$\frac{(0{,}05 + x_f)^2}{(0{,}1 - x_f)(0{,}1 + X - x_f)} = 0{,}25 \Rightarrow \frac{0{,}12^2}{0{,}03\,(0{,}03 + X)} = 0{,}25 \Rightarrow X = 1{,}89\ \text{mol}$$
""", AB, "fichier", chapitres=[ORG], note="Question 2 neutralisée par le barème officiel (données incohérentes) : complément BacUp avec les données de l'énoncé et la remarque sur le volume.")

_add("bac-d-2019-sn-pc-ex3", r"""
EXERCICE 3 (6pts)

[?] étudie le mouvement des ions $^6_3Li^+$ dans différents champs électriques et magnétique.

[?]- Dans une première expérience les ions pénètrent au point $O_1$ sans vitesse [?]tiale dans un champ électrique $\vec{E}_0$ crée entre deux plaques P et P' et sont [?]célérés par une tension $U_0=U_{PP'}=1252{,}5V$.

[?]ntrer que la valeur de la vitesse $V_0$ des ions au point $O_2$ est $V_0=2.10^5m/s$.

[?] donne : $e=1{,}6.10^{-19}C$; $m_n=m_P=1{,}67.10^{-27}kg$.

[?]- Dans une deuxième expérience les ions rentrent avec une vitesse horizontale $\vec{V}_0$ ayant [?]valeur précédente au point O dans une zone de largeur l=1cm où règne un [?]amp magnétique uniforme $\vec{B}$ d'intensité $B=2{,}5.10^{-1}$ T( voir figure).

[?]- Déterminer le sens du champ $\vec{B}$ pour que les particules sortent de ce [?]amp par le point S.

[?]- Montrer que le mouvement d'un ion dans ce champ est uniforme et [?]nner l'expression du rayon r de sa trajectoire. Calculer r.

[?]- Représenter sur le schéma la déviation angulaire $\alpha$ puis la calculer.

[?]- Préciser les caractéristiques du vecteur vitesse au point de sortie S.

[?]- Dans une troisième expérience l'ion entre avec une vitesse de valeur [?] dans un champ électrique $\vec{E}$ crée entre les armatures C et D d'un [?]ndensateur plan.

[?]it l' la longueur de ces armatures et d leur écartement.

[?]- La vitesse $\vec{V}_0$ est contenue dans le plan $(O,\vec{i},\vec{j})$ et fait un angle $\alpha=15°$ [?]ec Ox. Déterminer le sens de la force électrique pour que les ions [?]ssent par le point S.

[?]- Etablir l'expression de l'équation de la trajectoire des ions entre les [?]matures C et D.

[?]- Calculer alors la valeur de $V_0$. On donne : $E=2{,}5.10^4V/m$ et l'=20cm.

[?]- Déterminer la distance d entre les armatures C et D si la distance minimale séparant [?]trajectoire de l'ion et la plaque inferieure est 0,8cm et si le point O est équidistant des [?]matures.
""", r"""
**1.** Théorème de l'énergie cinétique entre $O_1$ et $O_2$ (ion $^6_3Li^+$ de masse $m = 6m_p$) :
$$\frac{1}{2}mV_0^2 = qU_0 \Rightarrow V_0 = \sqrt{\frac{2qU_0}{m}} = \sqrt{\frac{2eU_0}{6m_p}} = \sqrt{\frac{2 \times 1{,}6 \times 10^{-19} \times 1252{,}5}{6 \times 1{,}67 \times 10^{-27}}} = 2 \times 10^5\ \text{m/s}$$

**2.1.** Le sens de $\vec{B}$ : d'après la règle de la main droite, $\vec{B}$ est sortant ($\odot$).

**2.2.** Nature du mouvement dans le champ magnétique : la seule force qui s'exerce est la force de Lorentz, car le poids est négligeable. La RFD donne $\sum \vec{F} = m\vec{a} \Leftrightarrow \vec{F} = m\vec{a}$.
- On projette sur la tangente : $0 = m a_t$, l'accélération tangentielle est nulle : $a_t = \dfrac{dV}{dt} = 0 \Rightarrow V = cste$ : le mouvement est uniforme.
- En projetant sur la normale : $qV_0B = \dfrac{mV_0^2}{r} \Rightarrow r = \dfrac{mV_0}{qB} = \dfrac{6m_pV_0}{eB} = 5{,}01 \times 10^{-2}\ \text{m} \approx 5 \times 10^{-2}\ \text{m}$.

**2.3.** La déviation angulaire $\alpha$ est l'angle entre $\vec{V}_0$ et $\vec{V}_S$ :
$$\sin\alpha = \frac{l}{r} = 0{,}2 \Rightarrow \alpha \approx 11{,}53°$$

**2.4.** Caractéristiques de $\vec{V}_S$ :
- direction : tangente à la trajectoire en S, elle fait l'angle $\alpha = 11{,}53°$ avec l'horizontale ;
- sens : vers le bas ;
- point d'application : le point S ;
- valeur : $V_S = V_0 = 2 \times 10^5\ \text{m/s}$.

**3.1.** Pour que l'ion passe par S, il faut que $\vec{F}$ soit dirigée vers le haut.

**3.2.** Conditions initiales : $O\,(x_0 = 0\ ;\ y_0 = 0)$ et $\vec{V}_0\,(V_{0x} = V_0\cos\alpha\ ;\ V_{0y} = -V_0\sin\alpha)$.

$\sum \vec{F} = m\vec{a} \Leftrightarrow \vec{F} = m\vec{a} \Rightarrow \vec{a} = \dfrac{\vec{F}}{m} = \dfrac{q\vec{E}}{m}$, d'où
$$a_x = 0\ ;\ a_y = \frac{F}{m} \qquad V_x = V_0\cos\alpha\ ;\ V_y = \frac{F}{m}t - V_0\sin\alpha$$
$$x = (V_0\cos\alpha)\,t \quad (1) \qquad y = \frac{F}{2m}t^2 - (V_0\sin\alpha)\,t \quad (2)$$
De (1), $t = \dfrac{x}{V_0\cos\alpha}$ ; en remplaçant dans (2) :
$$y = \frac{F}{2mV_0^2\cos^2\alpha}x^2 - x\tan\alpha = \frac{eE}{12m_pV_0^2\cos^2\alpha}x^2 - x\tan\alpha$$

**3.3.** Au point S : $y_S = 0$ et $x_S = l'$ :
$$0 = \frac{eE}{12m_pV_0^2\cos^2\alpha}l'^2 - l'\tan\alpha \Leftrightarrow V_0 = \sqrt{\frac{eEl'}{6m_p\sin 2\alpha}}$$
$$V_0 = \sqrt{\frac{1{,}6 \times 10^{-19} \times 2{,}5 \times 10^4 \times 0{,}2}{6 \times 1{,}67 \times 10^{-27} \times \sin 30°}} = 3{,}996 \times 10^5 \approx 4 \times 10^5\ \text{m/s}$$

**3.4.** Le point O est équidistant des armatures : $\dfrac{d}{2} - |y_{S'}| = 0{,}8\ \text{cm} \Rightarrow d = 2(0{,}8 + |y_{S'}|)$, où S' est le point le plus bas de la trajectoire.

Avec les valeurs numériques, $y = 1{,}34\,x^2 - 0{,}268\,x$ ($x$ et $y$ en m). Au point le plus bas, $\dfrac{dy}{dx} = 2{,}68\,x - 0{,}268 = 0 \Rightarrow x_{S'} = 0{,}1\ \text{m} = \dfrac{l'}{2}$, d'où $y_{S'} = -\dfrac{l'}{4}\tan\alpha = -1{,}34 \times 10^{-2}\ \text{m}$.
$$d = 2(0{,}8 + 1{,}34) \times 10^{-2} \approx 4{,}3 \times 10^{-2}\ \text{m}$$
""", MCU, "fichier", chapitres=[LAP], note="Le fichier arrondit les coefficients (1,3 et 0,26) et écrit d = 4,25 cm ; le calcul donne d = 4,28 cm ≈ 4,3 cm.")


# ═══════════════════════════════ D 2019 — session complémentaire ═══════════════
# Fichier PC_D_2019_sc_corrige.pdf (corrigé de la session complémentaire 2019,
# scan), sans mention de restriction → corrigés transcrits.

_add("bac-d-2019-sc-pc-ex1", r"""
EXERCICE 1 (4,5pts)

**1.** Donner les formules semi-développées des composés suivants et préciser leurs fonctions :

(A) : 3-méthyl-butanal; (B) : Chlorure de propanoyle ; (C) : Acide 2-méthyl-butanoïque (D) : Anhydride éthanoïque; (E) : Butan-2-ol.

**2.** Parmi les molécules précédentes, y a-t-il des molécules chirales ? Préciser lesquelles. Justifier.

Donner les deux énantiomères de l'une de ces molécules si elles existent.

**3.** L'oxydation ménagée du composé A avec du dichromate de potassium $(Cr_2O_7^{2-} + 2K^+)$ conduit à un corps organique qui jaunit avec le bleu de bromothymol. Ecrire les équations électroniques correspondantes, en déduire l'équation bilan et préciser le nom du composé organique obtenu. On donne : $Cr_2O_7^{2-}/Cr^{3+}$

**4.** On fait réagir une mole du composé B avec une mole d'un alcool R-OH pour obtenir un composé organique F.

**4.1.** Ecrire l'équation de cette réaction.

**4.2.** Cette réaction est limitée. L'affirmation précédente est-elle exacte ? Justifier

**4.3.** Donner la formule semi-développée du composé F et son nom si sa masse obtenue est $m_F=102g$.

En déduire la formule-développée et le nom de l'alcool.

On donne : Les masses molaires atomiques : $M_H=1g.mol^{-1}$ ; $M_C=12g.mol^{-1}$ ; $M_O=16g.mol^{-1}$
""", r"""
**1.** Formules semi-développées et fonctions :
- (A) : $CH_3-CH(CH_3)-CH_2-CHO$ (aldéhyde) ;
- (B) : $CH_3-CH_2-COCl$ (chlorure d'acyle ou d'acide) ;
- (C) : $CH_3-CH_2-CH(CH_3)-COOH$ (acide carboxylique) ;
- (D) : $CH_3-CO-O-CO-CH_3$ (anhydride d'acide) ;
- (E) : $CH_3-CH_2-CH(OH)-CH_3$ (alcool).

**2.** Oui, les molécules C et E sont chirales, car chacune possède un carbone asymétrique : il s'agit du carbone n° 2 dans chaque molécule.

Les deux énantiomères du butan-2-ol (E) : le carbone asymétrique porte $H$, $OH$, $CH_3$ et $C_2H_5$, disposés dans l'espace en deux configurations images l'une de l'autre dans un miroir et non superposables (de même pour C, dont le carbone asymétrique porte $H$, $COOH$, $CH_3$ et $C_2H_5$).

**3.** Le corps obtenu jaunit le BBT : c'est un acide carboxylique. Les demi-équations :
$$CH_3-CH(CH_3)-CH_2-CHO + H_2O \rightarrow CH_3-CH(CH_3)-CH_2-COOH + 2H^+ + 2e^-$$
$$Cr_2O_7^{2-} + 14H^+ + 6e^- \rightarrow 2Cr^{3+} + 7H_2O$$
D'où l'équation bilan :
$$Cr_2O_7^{2-} + 3CH_3-CH(CH_3)-CH_2-CHO + 8H^+ \rightarrow 3CH_3-CH(CH_3)-CH_2-COOH + 2Cr^{3+} + 4H_2O$$
ou bien
$$Cr_2O_7^{2-} + 3CH_3-CH(CH_3)-CH_2-CHO + 8H_3O^+ \rightarrow 3CH_3-CH(CH_3)-CH_2-COOH + 2Cr^{3+} + 12H_2O$$
Le composé obtenu est l'acide 3-méthylbutanoïque.

**4.1.** $CH_3-CH_2-COCl + R-OH \rightarrow CH_3-CH_2-COOR + HCl$

**4.2.** L'affirmation est fausse, car l'estérification par les dérivés d'acide (ici le chlorure d'acide) est totale.

**4.3.** D'après l'équation, $\dfrac{n_B}{1} = \dfrac{n_F}{1} \Leftrightarrow n_F = n_B = 1\ \text{mol}$, d'où $M_F = \dfrac{m_F}{n_F} = 102\ \text{g/mol}$.

Avec $R = C_nH_{2n+1}$ : $M_F = 14n + 74 = 102 \Rightarrow n = 2$.

D'où la formule semi-développée de F : $CH_3-CH_2-COO-CH_2-CH_3$ ; il s'agit du propanoate d'éthyle. L'alcool est l'éthanol, de formule semi-développée $CH_3-CH_2OH$.
""", ORG, "fichier", note="Les énantiomères, dessinés en perspective dans le fichier, sont décrits en mots.")

_add("bac-d-2019-sc-pc-ex2", r"""
EXERCICE 2(4,5pts)

Toutes les solutions sont utilisées à 25°C et $K_e=10^{-14}$.

On dispose d'une solution aqueuse $S_B$ d'une base B de concentration molaire $C_B$ et d'une solution aqueuse $S_A$ d'acide chlorhydrique de concentration molaire $C_A$.

On réalise le dosage d'un volume $V_B=30cm^3$ de la solution $S_B$ par la solution $S_A$ et on suit l'évolution du pH au cours du dosage à l'aide d'un pH-mètre préalablement étalonné.

**1.** Le dispositif nécessaire à ce dosage est représenté sur la figure 1. Attribuer à chaque nombre sur la figure le nom correspondant.

**2.** Les résultats du dosage ont permis de tracer la courbe de la figure 2.

*D'après la figure 2 :* $pH$ en fonction de $V_A$ (mL) ; $pH = 11{,}9$ pour $V_A = 0$ ; $pH = 10{,}8$ pour $V_A = 7{,}5\ \text{mL}$ ; saut de pH à l'équivalence pour $V_A = 15\ \text{mL}$.

**2.1.** Justifier que B est une base faible et déterminer son $pK_A$.

**2.2.** Montrer que $C_B$ est égale à $10^{-1}mol.L^{-1}$.

**2.3.** Déterminer la valeur de $C_A$.

**3.** Ecrire l'équation de la réaction du dosage.

**4.** Calculer la valeur du $pH_E$ du mélange réactionnel à l'équivalence.

**5.** Le volume $V_B=30mL$ de la solution $S_B$ a été obtenu par dissolution d'une masse m=0,135g de la base B. Déterminer la formule semi-développée de cette base s'il s'agit d'une amine primaire et préciser son nom.
""", r"""
**1.** Attribution des noms : ① burette graduée ; ② pH-mètre ; ③ solution basique $S_B$ ; ④ barreau aimanté ; ⑤ agitateur magnétique.

**2.1.** La base est faible car la 1$^{re}$ partie de la courbe est incurvée (la courbe présente deux points d'inflexion) et la chute du pH à l'équivalence n'est pas importante.

Le $pK_A$ est l'ordonnée du point d'abscisse $\dfrac{V_{AE}}{2} = 7{,}5\ \text{mL}$ : d'après la courbe, $pK_A = 10{,}8$.

**2.2.** Pour une base faible, $pH = \dfrac{1}{2}(pK_A + 14 + \log C_B)$, soit $pK_A = 2pH - 14 - \log C_B$ :
$$\log C_B = 2pH - pK_A - 14 \Leftrightarrow C_B = 10^{2pH - pK_A - 14} = 10^{2 \times 11{,}9 - 10{,}8 - 14} = 10^{-1}\ \text{mol/L}$$

**2.3.** À l'équivalence $n_A = n_B \Leftrightarrow C_A V_{AE} = C_B V_B \Rightarrow C_A = \dfrac{C_B V_B}{V_{AE}} = \dfrac{10^{-1} \times 30}{15} = 2 \times 10^{-1}\ \text{mol/L}$

**3.** $B + H_3O^+ \rightarrow BH^+ + H_2O$

**4.** À l'équivalence, la solution contient l'acide faible $BH^+$ :
$$pH_E = \frac{1}{2}(pK_A - \log C) \quad \text{avec} \quad C = \frac{C_B V_B}{V_{AE} + V_B} = \frac{10^{-1} \times 30}{45} = \frac{2}{3} \times 10^{-1}\ \text{mol/L}$$
d'où $pH_E = 5{,}985 \approx 6$.

**5.** $C_B = \dfrac{n}{V} = \dfrac{m}{MV} \Rightarrow M = \dfrac{m}{C_B V} = \dfrac{0{,}135}{10^{-1} \times 30 \times 10^{-3}} = 45\ \text{g/mol}$.

La formule brute de l'amine est $C_nH_{2n+3}N$ : $M = 14n + 17 = 45 \Rightarrow n = 2$, d'où la formule brute $C_2H_7N$ et la formule semi-développée $CH_3-CH_2-NH_2$ : l'éthylamine (éthanamine, amine primaire).
""", AB, "fichier")

_add("bac-d-2019-sc-pc-ex3", r"""
EXERCICE 3(5,5pts)

[?] tige conductrice MN placée sur deux rails métalliques parallèles disposés dans un plan horizontal est déplacée dans le [?] des rails en restant perpendiculaire aux rails à la vitesse constante V=5m/s.

[?]nsemble est placé dans un champ magnétique uniforme $\vec{B}$ qui reste toujours [?]pendiculaire au plan des rails (voir figure).

[?]ur déplacer cette tige MN, il faut appliquer une force $\vec{F}$ sur celle-ci.

Un conducteur ohmique de résistance $R=5\Omega$ relie les deux rails.

[?]n néglige la résistance des rails et de la tige devant la résistance R).

**1.** Donner l'expression du flux magnétique à travers le circuit MNCAM à un instant t quelconque?

**2.** Déterminer la valeur de la f.e.m induite dans le circuit.

**3.** Quels sont le sens et l'intensité du courant induit qui circule dans la tige.

2.. Déterminer après une étude dynamique du mouvement de la tige, les caractéristiques de la force $\vec{F}$ appliquée.

Les frottements sont supposés négligeables.

3..On supprime la force $\vec{F}$, de quel angle $\alpha$ faut-il incliner les rails par rapport à l'horizontale pour que la tige garde la même vitesse sur les rails.

On donne : masse de la tige m=40g, B=2T, l=20cm et g=10m/s².
""", r"""
**1.1.** Expression du flux (orientation choisie sur la figure, $\theta = \pi$ entre $\vec{B}$ et la normale au circuit) : la surface du circuit vaut $S_0 - x\,l$ avec $x = V\,t$, d'où
$$\Phi = (S_0 - x\,l)\,B\cos\theta = -S_0B + V\,l\,B\,t$$

**1.2.** La f.é.m. induite :
$$e = -\frac{d\Phi}{dt} = -V\,l\,B = -5 \times 0{,}2 \times 2 = -2\ \text{V}$$

**1.3.** Intensité : $i = \dfrac{e}{R} = \dfrac{-2}{5}$, soit $i = -0{,}4\ \text{A}$ (intensité $0{,}4\ \text{A}$).

Sens de $i$ : comme $e < 0$, le sens de $i$ est le sens contraire du sens choisi, c'est-à-dire de M vers N dans la tige.

**2.** La tige se déplace à vitesse constante : $\sum \vec{F} = \vec{0} \Leftrightarrow \vec{F} + \vec{f} + \vec{P} + \vec{R} = \vec{0}$ avec $\vec{P} + \vec{R} = \vec{0}$, donc $\vec{F} + \vec{f} = \vec{0} \Rightarrow \vec{F} = -\vec{f}$ ($\vec{f}$ : force de Laplace).

Caractéristiques de la force $\vec{F}$ qui déplace la tige :
- point d'application : milieu de la tige ;
- direction : parallèle aux rails (horizontale) ;
- sens : celui de $\vec{V}$ ;
- intensité : $F = f = i\,l\,B = 0{,}4 \times 0{,}2 \times 2 = 16 \times 10^{-2}\ \text{N}$.

**3.** Sans $\vec{F}$, la vitesse reste constante si $\sum \vec{F} = \vec{0} \Leftrightarrow \vec{f} + \vec{P} + \vec{R} = \vec{0}$. Par projection suivant la ligne de plus grande pente : $mg\sin\alpha - f = 0$, d'où
$$\sin\alpha = \frac{f}{mg} = \frac{0{,}16}{0{,}04 \times 10} = 0{,}4 \Rightarrow \alpha = 23{,}58°$$
""", IND, "fichier", chapitres=[LAP], note="La question 1.2, illisible dans le scan, est refaite par le calcul (e = -VlB = -2 V, cohérent avec i = -0,4 A du fichier).")

_add("bac-d-2019-sc-pc-ex4", r"""
EXERCICE 4(5,5pts)

Dans cet exercice on utilise la « dualité » de la lumière qui est considérée tour à tour comme onde ou corpuscule.

**1.** L'aspect ondulatoire

On désire retrouver la longueur d'onde d'une source laser He-Ne du laboratoire d'un lycée avec le dispositif interférentiel des fentes de Young. Dans ce dispositif la source laser S éclaire deux fentes secondaires $S_1$ et $S_2$ distantes de a=2mm. La source S est située sur la médiatrice de $S_1S_2$. L'écran d'observation E est parallèle au plan $S_1S_2$ et situé à une distance D=2m de ce plan (figure 1).

**1.1.** Qu'observe-t-on sur l'écran dans la région commune aux deux faisceaux ?

**1.2.** Définir l'interfrange i et calculer sa valeur si la distance correspondante à 3 interfranges est d = 1,5 mm. Préciser la nature des franges dont les milieux sont situés aux points d'abscisses respectives $x_1=1mm$ et $x_2=1{,}75mm$.

**1.3.** Rappeler l'expression de l'interfrange i puis calculer la longueur d'onde $\lambda$ du laser He-Ne de ce laboratoire.

**2.** L'aspect corpusculaire

On éclaire une cellule photoélectrique par des radiations lumineuses de longueur d'onde $\lambda=0{,}6\mu m$ comme l'indique la figure 2.

Le travail d'extraction du métal constituant la cathode de la cellule est $W_0 = 1{,}875$ eV.

**2.1.** Définir l'effet photoélectrique.

**2.2.** Définir la longueur d'onde seuil $\lambda_0$ de la cathode. Déterminer sa valeur. Comparer $\lambda_0$ avec la longueur d'onde $\lambda$ des radiations éclairant la cellule. Conclure.

**2.3.** Déterminer, l'énergie cinétique maximale de sortie d'un électron extrait de la cathode de la cellule et en déduire sa vitesse.

**2.4.** Définir le potentiel d'arrêt et calculer sa valeur.

Données : $m_e = 9{,}1.10^{-31}$ kg ; Constante de Planck : $h = 6{,}62.10^{-34}$ J.s ; Célérité de la lumière: $c = 3.10^8 m.s^{-1}$ ; $1 eV = 1{,}6.10^{-19}$ J
""", r"""
**1.1.** Lorsque la source émet une lumière monochromatique, on observe dans la zone commune aux deux faisceaux un système de franges alternativement brillantes et sombres.

**1.2.** L'interfrange $i$ est la distance séparant les milieux de deux franges consécutives de même nature.

Calcul de $i$ : $d = 3i \Rightarrow i = \dfrac{d}{3} = 0{,}5 \times 10^{-3}\ \text{m}$.

Nature des franges : $\dfrac{x_1}{i} = \dfrac{1}{0{,}5} = 2 = k$ entier, et $\dfrac{x_2}{i} = \dfrac{1{,}75}{0{,}5} = 3{,}5 = \dfrac{2k + 1}{2}$ : $x_1$ est le milieu d'une frange brillante et $x_2$ est le milieu d'une frange obscure.

**1.3.** $i = \dfrac{\lambda D}{a} \Rightarrow \lambda = \dfrac{a\,i}{D} = \dfrac{2 \times 10^{-3} \times 0{,}5 \times 10^{-3}}{2} = 0{,}5\ \mu\text{m}$

**2.1.** L'effet photoélectrique est l'émission d'électrons par des métaux convenablement éclairés.

**2.2.** La longueur d'onde seuil $\lambda_0$ est la longueur d'onde de l'énergie minimale (énergie d'extraction) à fournir au métal pour lui arracher des électrons :
$$W_0 = \frac{hc}{\lambda_0} \Rightarrow \lambda_0 = \frac{hc}{W_0} = \frac{6{,}62 \times 10^{-34} \times 3 \times 10^8}{1{,}875 \times 1{,}6 \times 10^{-19}} = 0{,}662\ \mu\text{m}$$
Comparaison : $\lambda_0 > \lambda$ ; conclusion : il y a effet photoélectrique.

**2.3.** $E_C = h\nu - W_0 = \dfrac{hc}{\lambda} - W_0 = 0{,}31 \times 10^{-19}\ \text{J}$.

Déduction de la vitesse : $E_C = \dfrac{1}{2}mv_C^2 \Rightarrow v_C = \sqrt{\dfrac{2E_C}{m}} = 2{,}6 \times 10^5\ \text{m/s}$.

**2.4.** Le potentiel d'arrêt $U_0$ est la valeur de la tension $U_{AC}$ qui permet aux électrons d'être arrêtés au niveau de l'anode :
$$E_{cA} - E_{cC} = q(V_C - V_A) = -e(V_C - V_A) = eU_{AC}$$
Les électrons les plus rapides s'arrêtent juste en A ($E_{cA} = 0$) :
$$U_0 = -\frac{mv_C^2}{2e} = -\frac{E_C}{e} = -0{,}19375 \approx -0{,}2\ \text{V}$$
""", OPT, "fichier", chapitres=[PHOTO])


# ═══════════════════════════════ C 2019 — session normale ═════════════════════
# Fichier PC_C_2019_sn_corrige.pdf : corrigé de la session normale 2019 avec
# barème, sans restriction d'usage → corrigés transcrits.

_add("bac-c-2019-sn-pc-ex1", r"""
EXERCICE 1 (3,5pts)

On réalise l'oxydation des ions iodures $I^-$ par l'ion peroxodisulfate selon la réaction totale : $2\ I^- + S_2O_8^{2-} \rightarrow I_2 + 2\ SO_4^{2-}$

A une date t=0s on mélange une solution $S_1$ de peroxodisulfate de potassium de concentration $C_1$ et de volume $V_1=50mL$ et une solution $S_2$ d'iodure de potassium KI de concentration $C_2 = 0{,}1$ mol/L de volume $V_2=50mL$.

**1.** Pour suivre la formation du diiode, on opère sur des prélèvements de même volume $V_0$ qu'on dose aux dates t avec une solution de $Na_2S_2O_3$ de concentration molaire C=0,02mol/L. Les résultats expérimentaux permettent de tracer la courbe $[I_2]=f(t)$ représentée sur la figure.

*D'après la courbe :* $[I_2]$ en $10^{-2}\ \text{mol/L}$, $t$ en min ; la courbe part de l'origine et tend vers l'asymptote $[I_2] = 2 \times 10^{-2}\ \text{mol/L}$ ; la tangente à l'origine passe par le point ($10\ \text{min}$ ; $2 \times 10^{-2}\ \text{mol/L}$) (lecture approchée).

**1.1.** Calculer la concentration initiale $[I^-]_0$ dans le mélange.

**1.2.** En utilisant la courbe, montrer que $S_2O_8^{2-}$ est le réactif limitant dans le mélange réactionnel. En déduire la concentration initiale $[S_2O_8^{2-}]_0$ dans le mélange ainsi que la valeur de $C_1$.

**1.3.** Recopier et compléter le tableau descriptif d'évolution du système chimique.

| Etat de la réaction | Avancement volumique | Concentrations $2\ I^- + S_2O_8^{2-} \rightarrow I_2 + 2\ SO_4^{2-}$ |
|---|---|---|
| Etat initial |  |  |
| Etat en cours |  |  |
| Etat final | ; |  |

**2.** Montrer que la vitesse volumique de la réaction à une date t donnée s'exprime par la relation: $v(t)= -\dfrac{d[I^-]}{2dt}$ . Déterminer sa valeur initiale.

""", r"""
**1.1.** $[I^-]_0 = \dfrac{C_2V_2}{V_1 + V_2} = \dfrac{0{,}1 \times 50}{100} = 5 \times 10^{-2}\ \text{mol/L}$

**1.2.** D'après le graphe, $[I_2]_{max} = 2 \times 10^{-2}\ \text{mol/L}$. Or $\dfrac{[I^-]_0}{2} = 2{,}5 \times 10^{-2}\ \text{mol/L} > [I_2]_{max}$ : $I^-$ est en excès et $S_2O_8^{2-}$ est le réactif limitant, car la réaction est totale.

Déduction de la concentration : $\dfrac{[S_2O_8^{2-}]_0}{1} = \dfrac{[I_2]_{max}}{1} \Rightarrow [S_2O_8^{2-}]_0 = 2 \times 10^{-2}\ \text{mol/L}$.

Déduction de $C_1$ : $[S_2O_8^{2-}]_0 = \dfrac{C_1V_1}{V_S} \Rightarrow C_1 = \dfrac{[S_2O_8^{2-}]_0V_S}{V_1} = \dfrac{2 \times 10^{-2} \times 100}{50} = 4 \times 10^{-2}\ \text{mol/L}$.

**1.3.** Le tableau d'avancement (concentrations en mol/L, $y$ avancement volumique) :

| État | Avancement | $[I^-]$ | $[S_2O_8^{2-}]$ | $[I_2]$ | $[SO_4^{2-}]$ |
|---|---|---|---|---|---|
| initial ($t = 0$) | 0 | $5 \times 10^{-2}$ | $2 \times 10^{-2}$ | 0 | 0 |
| en cours | $y$ | $5 \times 10^{-2} - 2y$ | $2 \times 10^{-2} - y$ | $y$ | $2y$ |
| final | $y_f = 2 \times 10^{-2}$ | $10^{-2}$ | 0 | $2 \times 10^{-2}$ | $4 \times 10^{-2}$ |

**2.** $V(t) = \dfrac{dy}{dt}$ ; or $[I^-] = [I^-]_0 - 2y \Rightarrow y = \dfrac{[I^-]_0 - [I^-]}{2}$, d'où $V(t) = -\dfrac{d[I^-]}{2dt}$.

(Autre méthode : d'après l'équation-bilan, $V(t) = \dfrac{V_d(I^-)}{2}$ avec $V_d(I^-) = -\dfrac{d[I^-]}{dt}$.)

Calcul de la vitesse initiale : $V(t) = \dfrac{dy}{dt} = \dfrac{d[I_2]}{dt}$, ce qui correspond au coefficient directeur de la tangente à la courbe au point d'abscisse $t = 0$ :
$$V(0) = \frac{2 \times 10^{-2} - 0}{10 - 0} = 2 \times 10^{-3}\ \text{mol.L}^{-1}.\text{min}^{-1}$$
""", CIN, "fichier")

_add("bac-c-2019-sn-pc-ex2", r"""
EXERCICE 2 (3,5pts)

**1.** Nommer les composés suivants:

①: $CH_3-CH_2-CH(CH_3)-CH_2OH$;②:$CH_3-CH(CH_3)-COOH$; ③:$CH_3-CHO$; ④:$CH_3-CO-CH_2-CH_3$.

**2.** L'hydrolyse d'une masse $m_1$ d'un ester E de formule $C_4H_8O_2$ par une quantité d'eau de masse $m_2$ conduit à la formation de l'acide méthanoïque et d'un composé A.

**2.1.** A quelle famille appartient le composé A?

**2.2.** Le composé A est oxydé par le permanganate de potassium en milieu acide. Il se forme un composé B. B réagit avec la 2,4-dinitrophénylhydrazine (2,4-DNPH) et il est sans action sur la liqueur de Fehling.

**2.2.1.** A quelle famille appartient le composé B ?

**2.2.2.** Donner les formules semi-développées et les noms des composés B et A.

**2.3.1.** Donner la formule semi-développée et le nom de l'ester E.

**2.3.2.** Ecrire l'équation-bilan de la réaction d'hydrolyse de l'ester E. Donner les caractéristiques de cette réaction.

*D'après la courbe :* $n_{ester}$ en $10^{-2}\ \text{mol}$, $t$ en h ; la courbe part de $2$ à $t = 0$ et tend vers $1{,}34$.

**2.4.** La courbe de la figure ci-contre représente les variations du nombre de mol d'ester $n_E$ restant dans le mélange en fonction du temps. Sachant que le mélange initial d'ester et d'eau est équimolaire, déterminer la composition molaire du mélange initial puis calculer $m_1$ et $m_2$.

""", r"""
**1.** Les noms des composés : ① 2-méthylbutan-1-ol ; ② acide 2-méthylpropanoïque ; ③ éthanal ; ④ butan-2-one (butanone).

**2.1.** Le corps A est un alcool.

**2.2.1.** Le corps B est une cétone (test positif à la DNPH, négatif à la liqueur de Fehling).

**2.2.2.** L'ester a 4 carbones et l'acide (méthanoïque) un seul : l'alcool doit avoir 3 carbones, et comme il donne la cétone B, c'est un alcool secondaire. Les formules semi-développées et les noms de A et de B sont :
- A : $CH_3-CH(OH)-CH_3$, propan-2-ol ;
- B : $CH_3-CO-CH_3$, propanone.

**2.3.1.** L'ester E : $H-COO-CH(CH_3)-CH_3$, méthanoate de 1-méthyléthyle.

**2.3.2.** L'équation de la réaction d'hydrolyse :
$$H-COO-CH(CH_3)-CH_3 + H_2O \rightleftharpoons HCOOH + CH_3-CH(OH)-CH_3$$
Cette réaction est lente, limitée et athermique.

**2.4.** La composition initiale du mélange : d'après le graphe, $(n_E)_0 = (n_{eau})_0 = 2 \times 10^{-2}\ \text{mol}$ et $(n_{al})_0 = (n_{ac})_0 = 0$.

Calcul des masses : $m_1 = (n_E)_0 \times M_E = 2 \times 10^{-2} \times 88 = 1{,}76\ \text{g}$ ; $m_2 = (n_{eau})_0 \times M_{eau} = 2 \times 10^{-2} \times 18 = 0{,}36\ \text{g}$.
""", ORG, "fichier")

_add("bac-c-2019-sn-pc-ex3", r"""
EXERCICE 3 (4,5pts)

On étudie le mouvement des ions $^6_3Li^+$ dans différents champs électriques et magnétique.

**1.** Dans une première expérience les ions pénètrent au point $O_1$ sans vitesse initiale dans un champ électrique $\vec{E}_0$ crée entre deux plaques P et P' et sont accélérés par une tension $U_0=U_{PP'}=1252{,}5V$. Montrer que la valeur de la vitesse $V_0$ des ions au point $O_2$ est $V_0=2.10^5m/s$. On donne : $e=1{,}6.10^{-19}C$; $m_n= m_P=1{,}67.10^{-27}kg$.

**2.** Dans une deuxième expérience les ions rentrent avec une vitesse horizontale $\vec{V}_0$ ayant la valeur précédente au point O dans une zone de largeur $l$=1cm où règne un champ magnétique uniforme $\vec{B}$ d'intensité $B=2{,}5.10^{-1}$ T (voir figure).

**2.1.** Déterminer le sens du champ $\vec{B}$ pour que les particules sortent de ce champ par le point S.

**2.2.** Montrer que le mouvement d'un ion dans ce champ est uniforme et donner l'expression du rayon r de sa trajectoire. Calculer r.

**2.3.** Représenter sur le schéma la déviation angulaire $\alpha$ puis la calculer.

**3.** Dans une troisième expérience l'ion entre avec une vitesse de valeur $V_0$ dans un champ électrique $\vec{E}$ crée entre les armatures C et D d'un condensateur plan.

Soit $l'$ la longueur de ces armatures et d leur écartement.

**3.1.** La vitesse $\vec{V}_0$ est contenue dans le plan $(O,\vec{i},\vec{j})$ et fait un angle $\alpha=15°$ avec Ox. Déterminer le sens de la force électrique pour que les ions passent par le point S.

**3.2.** Etablir l'expression de l'équation de la trajectoire des ions entre les armatures C et D.

**3.3.** Calculer alors la valeur de $V_0$. On donne : $E=2{,}5.10^4V/m$ et $l'$=20cm.

**3.4.** Déterminer la distance d entre les armatures C et D si la distance minimale séparant la trajectoire de l'ion et la plaque inferieure est 0,8cm et si le point O est équidistant des armatures.

""", r"""
**1.** Théorème de l'énergie cinétique entre $O_1$ et $O_2$ : $\Delta E_c = \sum W_{\vec{F}} \Leftrightarrow \dfrac{1}{2}mV_0^2 = Fd = qU_0$, d'où
$$V_0 = \sqrt{\frac{2qU_0}{m}} = \sqrt{\frac{2eU_0}{6m_p}} = \sqrt{\frac{2 \times 1{,}6 \times 10^{-19} \times 1252{,}5}{6 \times 1{,}67 \times 10^{-27}}} = 2 \times 10^5\ \text{m/s}$$

**2.1.** D'après la règle de la main droite, $\vec{B}$ est sortant.

**2.2.** La seule force qui s'exerce est la force de Lorentz, car le poids est négligeable. La R.F.D. permet d'écrire $\sum \vec{F} = m\vec{a}$.
- On projette sur la tangente : $0 = ma_t$ ; l'accélération tangentielle est nulle, $a_t = \dfrac{dV}{dt} = 0 \Rightarrow V = cste$ : le mouvement est uniforme.
- En projetant sur la normale : $qV_0B = \dfrac{mV_0^2}{r} \Rightarrow r = \dfrac{mV_0}{qB} = \dfrac{6m_pV_0}{eB}$.

Application numérique : $r = \dfrac{6 \times 1{,}67 \times 10^{-27} \times 2 \times 10^5}{1{,}6 \times 10^{-19} \times 0{,}25} \approx 5 \times 10^{-2}\ \text{m}$.

**2.3.** La déviation angulaire $\alpha$ est l'angle entre $\vec{V}_0$ (en O) et la vitesse de sortie $\vec{V}_S$ (en S). Calcul : $\sin\alpha = \dfrac{l}{r} = \dfrac{10^{-2}}{5 \times 10^{-2}} = 0{,}2 \Rightarrow \alpha \approx 11{,}5°$.

**3.1.** Pour que l'ion passe par S, il faut que $\vec{F}$ soit dirigée vers le haut.

**3.2.** Étude du mouvement entre les plaques C et D. Conditions initiales : $x_0 = y_0 = 0$ ; $V_{0x} = V_0\cos\alpha$ et $V_{0y} = -V_0\sin\alpha$.

$\sum \vec{F} = m\vec{a} \Leftrightarrow \vec{F} = m\vec{a} \Rightarrow \vec{a} = \dfrac{\vec{F}}{m}$ : $a_x = 0$ et $a_y = \dfrac{F}{m}$, d'où
$$V_x = V_0\cos\alpha \quad ; \quad V_y = \frac{F}{m}t - V_0\sin\alpha \quad ; \quad x = (V_0\cos\alpha)t \ (1) \quad ; \quad y = \frac{F}{2m}t^2 - (V_0\sin\alpha)t \ (2)$$
L'équation de la trajectoire : de (1), $t = \dfrac{x}{V_0\cos\alpha}$ ; en remplaçant dans (2), avec $F = eE$ et $m = 6m_p$ :
$$y = \frac{F}{2mV_0^2\cos^2\alpha}x^2 - x\tan\alpha = \frac{eE}{12m_pV_0^2\cos^2\alpha}x^2 - x\tan\alpha$$

**3.3.** L'ion sort par le point S ($x = l'$, $y = 0$) :
$$0 = \frac{eE}{12m_pV_0^2\cos^2\alpha}l'^2 - l'\tan\alpha \Leftrightarrow \frac{eEl'}{12m_pV_0^2\cos^2\alpha} = \tan\alpha \Rightarrow V_0 = \sqrt{\frac{eEl'}{6m_p\sin 2\alpha}}$$
Application numérique : $V_0 = \sqrt{\dfrac{1{,}6 \times 10^{-19} \times 2{,}5 \times 10^4 \times 0{,}2}{6 \times 1{,}67 \times 10^{-27} \times \sin 30°}} \approx 4 \times 10^5\ \text{m/s}$.

**3.4.** L'ordonnée du point S' le plus bas de la trajectoire ($V_y = 0$), d'après la relation indépendante du temps $-V_{0y}^2 = 2a_y(y_{S'} - y_0)$ :
$$y_{S'} = -\frac{V_0^2\sin^2\alpha}{2\frac{F}{m}} = -\frac{6m_pV_0^2\sin^2\alpha}{2eE} = -\frac{6 \times 1{,}67 \times 10^{-27} \times (4 \times 10^5)^2 \times \sin^2 15°}{2 \times 1{,}6 \times 10^{-19} \times 2{,}5 \times 10^4} \approx -1{,}34 \times 10^{-2}\ \text{m}$$
O étant équidistant des armatures, la distance d est : $d = 2(|y_{S'}| + 0{,}8 \times 10^{-2}) \approx 4{,}3 \times 10^{-2}\ \text{m}$.

(Autre méthode : au point le plus bas, $\dfrac{dy}{dx} = 0 \Rightarrow x_{S'} = \dfrac{mV_0^2\cos\alpha\sin\alpha}{F} = 10\ \text{cm}$, que l'on reporte dans l'équation de la trajectoire.)
""", MCU, "fichier", chapitres=[LAP], note="Le fichier arrondit sin 15° à 0,26 et trouve yS' ≈ −1,355.10^-2 m ; avec sin 15° = 0,2588, yS' ≈ −1,34.10^-2 m (même valeur de d, 4,3 cm).")

_add("bac-c-2019-sn-pc-ex4", r"""
EXERCICE 4 (4pts)

Un solide S de masse m=200g est accroché à l'extrémité inférieure d'un ressort élastique à spires non jointives de longueur à vide $l_0$=14cm et de masse négligeable. L'axe du ressort est vertical et son autre extrémité est fixée à un support immobile. A l'équilibre, la longueur du ressort est $l$=24cm (fig1). On donne $g=10m/s^2$.

**1.** Déduire la valeur de la constante de raideur K du ressort.

**2.** On déplace verticalement vers le bas le solide S d'une distance a et on lui communique une vitesse initiale $V_0$ à l'instant de date t=0.

L'étude du mouvement du centre d'inertie G du solide S à permis d'établir son équation des vitesses $V(t)=0{,}6.\sin(10t - 3\pi/4)$ ; t en s et V en m/s.

Déterminer l'équation horaire du mouvement de S. Déduire les valeurs de a et de $V_0$ en précisant le sens du mouvement à t=0.

**3.** On ramène le solide S à la position où le ressort a sa longueur à vide $l_0$ puis on le lâche du point O' origine de l'axe X'X ; son centre d'inertie G atteint alors le point A (voir fig2). Par la suite le ressort remonte pour effectuer des oscillations libres.

**3.1.** En appliquant le théorème de l'énergie cinétique au solide, déterminer l'abscisse $x_A$ du point A.

**3.2.1.** En utilisant ce théorème, exprimer l'énergie cinétique du solide en fonction de l'abscisse x de G à un instant t quelconque. En déduire l'abscisse $x_B$ du point B où cette énergie est maximale.

**3.2.2.** Calculer la vitesse $V_B$ au point B.

""", r"""
**1.** À l'équilibre, $\sum \vec{F} = \vec{0} \Leftrightarrow \vec{P} + \vec{T} = \vec{0}$. En projetant suivant la verticale : $P - T = 0 \Leftrightarrow k(l - l_0) = mg \Leftrightarrow k = \dfrac{mg}{l - l_0} = \dfrac{0{,}2 \times 10}{0{,}1} = 20\ \text{N/m}$.

**2.** $V(t) = \dfrac{dx(t)}{dt} \Rightarrow x(t) = \int v(t)\,dt = -0{,}06\cos\left(10t - \dfrac{3\pi}{4}\right) = 6 \times 10^{-2}\cos\left(10t + \dfrac{\pi}{4}\right)$ (en m).

Déduction de a et de $V_0$ :
- $a = x(0) = 6 \times 10^{-2}\cos\dfrac{\pi}{4} = 3\sqrt{2} \times 10^{-2}\ \text{m} \approx 4{,}24\ \text{cm}$ ;
- $V_0 = V(0) = 0{,}6\sin\left(-\dfrac{3\pi}{4}\right) = -0{,}3\sqrt{2}\ \text{m/s} \approx -0{,}42\ \text{m/s}$ : à $t = 0$, le solide se déplace dans le sens négatif de l'axe, vers le haut.

**3.1.** Application du théorème de l'énergie cinétique entre O' et A (vitesses nulles en O' et en A) :
$$E_{cA} - E_{cO'} = W_{\vec{P}} + W_{\vec{T}} \Leftrightarrow mgx_A - \frac{1}{2}kx_A^2 = 0 \Leftrightarrow 2mgx_A = kx_A^2 \Rightarrow x_A = \frac{2mg}{k} = 0{,}2\ \text{m}$$

**3.2.1.** L'expression de $E_c$ en un point M quelconque : $E_{cM} - E_{cO'} = mgx - \dfrac{1}{2}kx^2$, avec $E_{cO'} = 0$, soit $E_{cM} = mgx - \dfrac{1}{2}kx^2$.

L'énergie cinétique est maximale si sa dérivée est nulle : $\dfrac{dE_c}{dx} = 0 \Leftrightarrow mg - kx = 0 \Leftrightarrow x_B = \dfrac{mg}{k} = 0{,}1\ \text{m}$.

**3.2.2.** $E_{c\,max} = \dfrac{1}{2}mV_{max}^2 \Leftrightarrow V_{max} = \sqrt{\dfrac{2E_{c\,max}}{m}} = \sqrt{\dfrac{2\left(mgx_B - \frac{1}{2}kx_B^2\right)}{m}} = 1\ \text{m/s}$
""", OSC, "fichier")

_add("bac-c-2019-sn-pc-ex5", r"""
EXERCICE 5 (4,5pts)

On dispose d'une bobine B dont on veut connaitre les caractéristiques (inductance L et résistance r).

**1.** Dans une première expérience, la bobine est placée dans un circuit et on applique à ses bornes, une tension continue U=15V. L'intensité du courant vaut alors I=2A.

Calculer la résistance r de la bobine.

**2.** Dans une seconde expérience, la bobine B est placée en série avec un condensateur de capacité $C=6{,}1\mu F$, un conducteur ohmique de résistance $R=400\Omega$ et un générateur de tension alternative sinusoïdale, de fréquence réglable, qui maintient entre ses bornes une tension efficace $U_0=2V$.

On veut visualiser avec un oscilloscope bicourbe, les variations en fonction du temps de l'intensité dans le circuit et de la tension aux bornes du générateur. Faire un schéma du montage, avec les connexions de l'oscilloscope.

Quelle sont les grandeurs observées sur chaque voie de l'oscilloscope ?

**3.** On fait varier la fréquence f de la tension délivrée par le générateur. Les deux sinusoïdes de l'oscillogramme sont en phase lorsque la fréquence f=148Hz.

**3.1.** Quel est le phénomène observé ? Calculer l'inductance L de la bobine.

**3.2.** Calculer la valeur de l'intensité efficace dans le circuit.

**3.3.** La tension efficace mesurée aux bornes du condensateur est $U_C=15{,}4V$.

Comparer cette valeur avec $U_0$ ; qu'appelle-t-on ce phénomène ? Calculer le facteur de qualité Q et en déduire la largeur de la bande passante.

""", r"""
**1.** Calcul de la résistance r (en courant continu, la bobine se comporte comme un résistor) : $U = rI \Rightarrow r = \dfrac{U}{I} = \dfrac{15}{2} = 7{,}5\ \Omega$.

**2.** Montage : le générateur (GBF), le conducteur ohmique R, la bobine (L, r) et le condensateur C sont en série ; la masse de l'oscilloscope est placée entre le générateur et le conducteur ohmique ; la voie $Y_1$ est reliée à l'autre borne du conducteur ohmique, la voie $Y_2$ à l'autre borne du générateur.

Les tensions observées :
- sur la voie $Y_1$ : la tension aux bornes du conducteur ohmique $u_R = Ri$, image de l'intensité ;
- sur la voie $Y_2$ : la tension aux bornes du générateur $u$.

**3.1.** Le phénomène observé est la résonance d'intensité.

Calcul de L : à la résonance, $L\omega_0 = \dfrac{1}{C\omega_0} \Rightarrow L = \dfrac{1}{C\omega_0^2} = \dfrac{1}{4\pi^2f_0^2C} = \dfrac{1}{4\pi^2 \times 148^2 \times 6{,}1 \times 10^{-6}} \approx 0{,}19\ \text{H}$.

**3.2.** Calcul de $I_0$ : $I_0 = \dfrac{U_0}{\sum R} = \dfrac{U_0}{R + r} = \dfrac{2}{407{,}5} \approx 5\ \text{mA}$.

**3.3.** Comparaison des tensions : $U_C > U_0$ ; c'est le phénomène de surtension.

Calcul du facteur de qualité : $Q = \dfrac{U_C}{U_0} = \dfrac{15{,}4}{2} = 7{,}7$.

La largeur de la bande passante : $\Delta f = \dfrac{f_0}{Q} = \dfrac{148}{7{,}7} \approx 19{,}2\ \text{Hz}$, soit $\Delta\omega = 2\pi\Delta f \approx 120{,}6\ \text{rad/s}$.
""", RLC, "fichier", note="Le schéma du montage est décrit en mots. Le fichier donne L = 0,187 H ; le calcul donne 0,19 H. Les données de l'énoncé ne sont pas cohérentes entre elles : avec R + r = 407,5 Ω et C = 6,1 µF, la formule Q = 1/((R + r)Cω0) donnerait 0,43 ; on suit le corrigé officiel, Q = UC/U0 = 7,7.")


# ═══════════════════════════════ C 2019 — session complémentaire ══════════════
# Fichier PC_C_2019_sc_corrige.pdf : corrigé de la session complémentaire 2019,
# sans restriction d'usage, qui s'arrête à l'exercice 4 → ex1-4 transcrits,
# ex5 absent du fichier → corrigé BacUp.

_add("bac-c-2019-sc-pc-ex1", r"""
EXERCICE 1(3,5pts)

On introduit dans un ballon 0,9 mol de propan-1-ol et n moles d'acide méthanoïque et quelques gouttes d'acide sulfurique concentré.

Le mélange ainsi obtenu est reparti équitablement en 10 tubes à essais numérotés de 1 à 10.

A l'instant de date t = 0s, on place les tubes à essais dans un bain-marie à 80°C.

L'analyse de ces mélanges réactionnels au cours du temps permet de tracer la courbe de la figure ci-contre représentant l'évolution de la quantité de matière d'eau formée en fonction du temps.

*D'après la courbe :* $n_{eau}$ (mol) dans un tube en fonction de $t$ (min) ; la courbe part de l'origine et tend vers $0{,}06\ \text{mol}$ ; la tangente tracée au point d'abscisse $t = 40\ \text{min}$ coupe l'axe des ordonnées vers $0{,}047\ \text{mol}$ (lecture approchée).

**1.** Ecrire l'équation chimique qui symbolise cette réaction en utilisant les formules semi-développées. Donner le nom de cette réaction et préciser le nom du produit organique obtenu.

**2.1.** Montrer que l'avancement final dans le mélange initial lorsque l'équilibre dynamique est atteint, a pour valeur $x_f = 0{,}6mol$.

**2.2.** Donner l'expression de la constante d'équilibre K en fonction de $x_f$ et n. Calculer n si K = 4.

**3.** Calculer la vitesse de formation de l'eau à l'instant t=40min, en déduire la vitesse de la réaction à cet instant.

""", r"""
**1.** L'équation de la réaction :
$$HCOOH + CH_3-CH_2-CH_2OH \rightleftharpoons HCOO-CH_2-CH_2-CH_3 + H_2O$$
La réaction est une estérification. L'ester est le méthanoate de propyle.

**2.1.** Comme pour chaque tube $x_f = 0{,}06\ \text{mol}$ et que le mélange initial a été divisé en 10 tubes, l'avancement final dans le mélange initial serait $x_f = 10 \times 0{,}06 = 0{,}6\ \text{mol}$.

**2.2.** L'expression de la constante d'équilibre :

| État | Avancement | $HCOOH$ | $C_3H_7OH$ | $HCOOC_3H_7$ | $H_2O$ |
|---|---|---|---|---|---|
| initial | 0 | $n$ | $0{,}9$ | 0 | 0 |
| final | $x_f$ | $n - x_f$ | $0{,}9 - x_f$ | $x_f$ | $x_f$ |

$$K = \frac{(n_E)_{éq}(n_{eau})_{éq}}{(n_{ac})_{éq}(n_{al})_{éq}} = \frac{x_f^2}{(0{,}9 - x_f)(n - x_f)} \Rightarrow n = \frac{x_f^2}{K(0{,}9 - x_f)} + x_f = \frac{0{,}36}{4 \times 0{,}3} + 0{,}6 = 0{,}9\ \text{mol}$$

**3.** La vitesse de formation de l'eau à $t = 40\ \text{min}$ est le coefficient directeur de la tangente à la courbe en ce point : $V_f(40) = \dfrac{n_2 - n_1}{t_2 - t_1} = 2{,}5 \times 10^{-4}\ \text{mol/min}$.

La vitesse de la réaction : $V = \dfrac{V_f}{1} \Rightarrow V = V_f = 2{,}5 \times 10^{-4}\ \text{mol/min}$.
""", ORG, "fichier", chapitres=[CIN])

_add("bac-c-2019-sc-pc-ex2", r"""
EXERCICE 2(3,5pts)

Toutes les solutions sont utilisées à 25°C où $K_e=10^{-14}$.

On dispose d'une solution aqueuse $S_B$ d'une base B de concentration molaire $C_B$ et d'une solution aqueuse $S_A$ d'acide chlorhydrique de concentration molaire $C_A$.

On réalise le dosage d'un volume $V_B=30cm^3$ de la solution $S_B$ par la solution $S_A$ et on suit l'évolution du pH au cours du dosage à l'aide d'un pH-mètre préalablement étalonné.

**1.** Le dispositif nécessaire à ce dosage est représenté sur la figure1. Attribuer à chaque nombre sur la figure le nom correspondant.

**2.** Les résultats du dosage ont permis de tracer la courbe de la figure 2.

*D'après la figure 2 :* $pH = 11{,}9$ pour $V_A = 0$ ; $pH = 10{,}8$ pour $V_A = 7{,}5\ \text{mL}$ ; point d'équivalence E pour $V_{AE} = 15\ \text{mL}$.

**2.1.** Justifier que B est une base faible et déterminer son $pK_A$.

**2.2.** Montrer que $C_B$ est égale à $10^{-1}mol.L^{-1}$.

**2.3.** Déterminer la valeur de $C_A$.

**3.** Ecrire l'équation de la réaction du dosage.

**4.** Calculer la valeur du $pH_E$ du mélange réactionnel à l'équivalence.

""", r"""
**1.** Attribution des noms : ① burette graduée ; ② pH-mètre ; ③ solution basique $S_B$ ; ④ barreau aimanté ; ⑤ agitateur magnétique.

**2.1.** La base est faible car la première partie de la courbe est incurvée (la courbe présente deux points d'inflexion) et la chute du pH n'est pas importante.

Le $pK_A$ est l'ordonnée du point d'abscisse $\dfrac{V_{AE}}{2} = 7{,}5\ \text{mL}$ (demi-équivalence) ; d'après la courbe, $pK_A = 10{,}8$.

**2.2.** Calcul de $C_B$ : pour une base faible, $pH = \dfrac{1}{2}(pK_e + pK_A + \log C_B)$, donc
$$\log C_B = 2pH - 14 - pK_A \Rightarrow C_B = 10^{2pH - pK_A - 14} = 10^{2 \times 11{,}9 - 10{,}8 - 14} = 10^{-1}\ \text{mol/L}$$

**2.3.** Calcul de $C_A$ : à l'équivalence, $n_A = n_B \Leftrightarrow C_AV_{AE} = C_BV_B \Rightarrow C_A = \dfrac{C_BV_B}{V_{AE}} = \dfrac{10^{-1} \times 30}{15} = 2 \times 10^{-1}\ \text{mol/L}$.

**3.** L'équation de la réaction du dosage : $B + H_3O^+ \rightarrow BH^+ + H_2O$.

**4.** Calcul de $pH_E$ : à l'équivalence, la solution contient l'acide faible $BH^+$ à la concentration $C = \dfrac{C_BV_B}{V_{AE} + V_B} = \dfrac{10^{-1} \times 30}{45} = \dfrac{2}{3} \times 10^{-1}\ \text{mol/L}$, d'où
$$pH_E = \frac{1}{2}(pK_A - \log C) \approx 5{,}99 \approx 6$$
""", AB, "fichier", note="Le fichier donne pHE = 5,985 ≈ 6 ; le calcul donne 5,988, soit 5,99 ≈ 6.")

_add("bac-c-2019-sc-pc-ex3", r"""
EXERCICE 3(4pts)

Dans cet exercice on utilise la « dualité » de la lumière qui est considérée tour à tour comme onde ou corpuscule.

**1.** L'aspect ondulatoire

On désire retrouver la longueur d'onde d'une source laser He-Ne du laboratoire d'un lycée avec le dispositif interférentiel des fentes de Young. Dans ce dispositif la source laser S éclaire deux fentes secondaires $S_1$ et $S_2$ distantes de a=2mm. La source S est située sur la médiatrice de $S_1S_2$. L'écran d'observation E est parallèle au plan $S_1S_2$ et situé à une distance D=2m de ce plan (voir fig1).

**1.1.** Qu'observe-t-on sur l'écran dans la région commune aux deux faisceaux ?

**1.2.** Définir l'interfrange i et calculer sa valeur si la distance correspondante à 3 interfranges est d = 1,5 mm.

Préciser la nature des franges dont les milieux sont situés aux points d'abscisses respectives $x_1=1mm$ et $x_2=1{,}75mm$.

**1.3.** Calculer, la longueur d'onde $\lambda$ du laser He-Ne de ce laboratoire.

**2.** L'aspect corpusculaire

On éclaire une cellule photoélectrique par des radiations lumineuses de longueur d'onde $\lambda= 0{,}6\mu m$ (voir fig2).

Le travail d'extraction du métal constituant la cathode de la cellule est $W_0 = 1{,}875$ eV.

**2.1.** Définir l'effet photoélectrique.

**2.2.** Définir la longueur d'onde seuil $\lambda_0$ de la cathode. Déterminer sa valeur. Comparer $\lambda_0$ avec la longueur d'onde $\lambda$ des radiations éclairant la cellule. Conclure.

**2.3.** Déterminer, l'énergie cinétique maximale de sortie d'un électron extrait de la cathode de la cellule et calculer sa vitesse.

**2.4.** Définir le potentiel d'arrêt et calculer sa valeur.

Données : $m_{e^-} = 9{,}1.10^{-31}$ kg ; Constante de Planck : $h = 6{,}62.10^{-34}$ J.s ; Célérité de la lumière: $c = 3.10^8 m.s^{-1}$ ; $1 eV = 1{,}6.10^{-19}$ J

""", r"""
**1.1.** La source émettant une lumière monochromatique, on observe dans la zone commune aux deux faisceaux un système de franges alternativement brillantes et sombres (franges d'interférence).

**1.2.** L'interfrange i est la distance séparant les milieux de deux franges consécutives de même nature.

Calcul : $d = 3i \Rightarrow i = \dfrac{d}{3} = \dfrac{1{,}5}{3} = 0{,}5\ \text{mm} = 0{,}5 \times 10^{-3}\ \text{m}$.

Nature des franges : $\dfrac{x_1}{i} = \dfrac{1}{0{,}5} = 2 = k$ (entier) et $\dfrac{x_2}{i} = \dfrac{1{,}75}{0{,}5} = 3{,}5 = \dfrac{2k + 1}{2}$ ; donc $x_1$ est le milieu d'une frange brillante et $x_2$ le milieu d'une frange obscure.

**1.3.** Calcul de $\lambda$ : $i = \dfrac{\lambda D}{a} \Rightarrow \lambda = \dfrac{ai}{D} = \dfrac{2 \times 10^{-3} \times 0{,}5 \times 10^{-3}}{2} = 0{,}5\ \mu\text{m}$.

**2.1.** L'effet photoélectrique est l'émission d'électrons par un métal convenablement éclairé.

**2.2.** La longueur d'onde seuil $\lambda_0$ est la longueur d'onde de la radiation dont l'énergie du photon est l'énergie minimale (travail d'extraction) à fournir au métal pour lui arracher des électrons.

Calcul : $W_0 = \dfrac{hc}{\lambda_0} \Rightarrow \lambda_0 = \dfrac{hc}{W_0} = \dfrac{6{,}62 \times 10^{-34} \times 3 \times 10^8}{1{,}875 \times 1{,}6 \times 10^{-19}} = 0{,}662\ \mu\text{m}$.

Comparaison : $\lambda_0 > \lambda$ ; conclusion : il y a effet photoélectrique.

**2.3.** L'énergie cinétique maximale : $E_C = h\nu - W_0 = \dfrac{hc}{\lambda} - W_0 = 3{,}31 \times 10^{-19} - 3 \times 10^{-19} = 0{,}31 \times 10^{-19}\ \text{J}$.

Déduction de la vitesse : $E_C = \dfrac{1}{2}mv_C^2 \Rightarrow v_C = \sqrt{\dfrac{2E_C}{m}} = \sqrt{\dfrac{2 \times 0{,}31 \times 10^{-19}}{9{,}1 \times 10^{-31}}} \approx 2{,}6 \times 10^5\ \text{m/s}$.

**2.4.** Le potentiel d'arrêt $U_0$ est la valeur de la tension $U_{AC}$ qui permet aux électrons d'être arrêtés au niveau de l'anode.

Théorème de l'énergie cinétique entre la cathode et l'anode : $E_{cA} - E_{cC} = q(V_C - V_A) = -e(V_C - V_A) = e(V_A - V_C) = eU_{AC}$, donc $U_{AC} = \dfrac{m}{2e}(v^2 - v_C^2)$. Les électrons sont arrêtés ($v = 0$) pour
$$U_0 = \frac{m}{2e}(0^2 - v_C^2) = -\frac{E_C}{e} = -\frac{0{,}31 \times 10^{-19}}{1{,}6 \times 10^{-19}} \approx -0{,}19\ \text{V}$$
""", OPT, "fichier", chapitres=[PHOTO])

_add("bac-c-2019-sc-pc-ex4", r"""
EXERCICE 4(4,5pts)

La résistance de l'air est négligeable, $g=10m/s^2$.

**1.** Un solide S, supposé ponctuel de masse m=0,2kg glisse le long de la ligne de plus grande pente AB d'un plan incliné d'un angle $\alpha=10°$ par rapport au plan horizontal. Le solide est abandonné sans vitesse au sommet A du plan incliné.

A l'aide d'un chronomètre électronique, on mesure les durées $\theta$ des différents parcours sur le plan incliné.

Les résultats sont indiqués dans le tableau :

| Distances parcourues en m | $AA_1=0{,}2$ | $A_1A_2=0{,}4$ | $A_2A_3=1$ | $A_3A_4=1{,}6$ | $A_4A_5=2$ |
|---|---|---|---|---|---|
| Durée du parcours en s | $\theta_1=0{,}63$ | $\theta_2=0{,}89$ | $\theta_3=1{,}42$ | $\theta_4=1{,}79$ | $\theta_5=2$ |

**1.1.** Sachant que la représentation $d=f(\theta^2)$ donne une droite montrer que l'affirmation « le mouvement rectiligne de S est uniformément accéléré » est exacte. Quelle valeur peut-on alors adopter pour l'accélération expérimentale $a_1$ de S ?

**1.2.** Les frottements étant supposés négligeables, exprimer littéralement puis calculer l'accélération théorique $a_2$ du mouvement du solide S. L'hypothèse est-elle vérifiée ? Si non, en déduire l'intensité de la force de frottement f exercée par le plan P sur le solide S.

**2.** Le solide arrive au point O considéré comme origine de l'axe X'X avec une vitesse $V_0$ à la date t=0. La vitesse de S à un instant t est liée à l'abscisse X de S par la relation $V^2 = 2X+1$.

**2.1.** En appliquant le théorème de l'énergie cinétique au solide entre le point O et un point M d'abscisse X, établir l'expression de $V^2$ en fonction de X, f, m, g, $\alpha$ et $V_0$.

**2.2.** Retrouver la valeur de la force de frottement f et déterminer la valeur de la vitesse $V_0$.

**3.** Le plan P est raccordé en B à un autre plan P' incliné d'un angle $\alpha' =20°$ par rapport au plan horizontal (voir fig). Le solide S quitte le plan P au point B d'abscisse $X_B=1{,}5m$.

**3.1.** Dans le repère $(B;\vec{i};\vec{j})$ établir en fonction de $V_B$ ; $\alpha$ et g l'expression de l'équation de la trajectoire de S entre l'instant origine où il quitte P et l'instant où il rencontre P'.

**3.2.** Déterminer numériquement la distance d=BI entre le point B et le point d'impact I du solide sur le plan P'.

""", r"""
**1.1.** Nature du mouvement : l'équation de la droite est de la forme $d = p\theta^2$, avec p le coefficient directeur de la droite. D'après le tableau (distances comptées depuis A) :
$$p = \frac{d_1}{\theta_1^2} = \frac{d_2}{\theta_2^2} = \frac{d_3}{\theta_3^2} = \frac{d_4}{\theta_4^2} = \frac{d_5}{\theta_5^2} \approx 0{,}5\ \text{m/s}^2$$
Le mouvement est rectiligne uniformément varié, d'équation $d = \dfrac{1}{2}a_1t^2$, d'où $a_1 = 2p = 1\ \text{m/s}^2$.

**1.2.** Expression de $a_2$ si les frottements sont négligeables : $\sum \vec{F} = m\vec{a}_2 \Leftrightarrow \vec{P} + \vec{R} = m\vec{a}_2$. On projette suivant X'X : $mg\sin\alpha = ma_2 \Leftrightarrow a_2 = g\sin\alpha = 10 \times \sin 10° \approx 1{,}74\ \text{m/s}^2$.

Comme $a_1 \neq a_2$, l'hypothèse n'est pas vérifiée : il y a une force de frottement f, telle que $f = m(a_2 - a_1) = 0{,}2 \times (1{,}74 - 1) \approx 0{,}15\ \text{N}$.

**2.1.** L'expression de $V^2$ (théorème de l'énergie cinétique entre O et M) :
$$\Delta E_C = \sum W_{\vec{F}} \Leftrightarrow \frac{1}{2}mV^2 - \frac{1}{2}mV_0^2 = mgX\sin\alpha - fX \Rightarrow V^2 = 2X\left(g\sin\alpha - \frac{f}{m}\right) + V_0^2$$

**2.2.** Par identification avec l'expression $V^2 = 2X + 1$, on obtient :
- $g\sin\alpha - \dfrac{f}{m} = 1 \Leftrightarrow f = m(g\sin\alpha - 1) \approx 0{,}15\ \text{N}$ ;
- $V_0^2 = 1 \Rightarrow V_0 = 1\ \text{m/s}$.

**3.1.** Étude du mouvement après B. Au point B, $V_B^2 = 2X_B + 1 = 2 \times 1{,}5 + 1 = 4 \Rightarrow V_B = 2\ \text{m/s}$.

Conditions initiales (axe $\vec{j}$ orienté vers le bas) : $x_0 = 0$, $y_0 = 0$ ; $V_{Bx} = V_B\cos\alpha$, $V_{By} = V_B\sin\alpha$.

En appliquant la R.F.D. : $\sum \vec{F}_{ext} = m\vec{a} \Leftrightarrow \vec{P} = m\vec{a} \Rightarrow \vec{a} = \vec{g}$ :
$$a_x = 0,\ a_y = g \ ; \quad V_x = V_B\cos\alpha,\ V_y = gt + V_B\sin\alpha \ ; \quad x = (V_B\cos\alpha)t \ (1),\ y = \frac{1}{2}gt^2 + (V_B\sin\alpha)t \ (2)$$
L'équation de la trajectoire : (1) donne $t = \dfrac{x}{V_B\cos\alpha}$ ; en remplaçant dans (2), on trouve :
$$y = \frac{g}{2V_B^2\cos^2\alpha}x^2 + x\tan\alpha \quad (3)$$

**3.2.** Les coordonnées du point I sont liées par la relation $\tan\alpha' = \dfrac{y_I}{x_I} \Rightarrow y_I = x_I\tan\alpha'$, avec $x_I = BI\cos\alpha'$. En remplaçant dans (3), il vient :
$$\tan\alpha' = \frac{gBI\cos\alpha'}{2V_B^2\cos^2\alpha} + \tan\alpha \Rightarrow BI = \frac{2V_B^2\cos^2\alpha(\tan\alpha' - \tan\alpha)}{g\cos\alpha'} = \frac{2 \times 4 \times \cos^2 10° \times (\tan 20° - \tan 10°)}{10 \times \cos 20°} \approx 0{,}155\ \text{m}$$
""", CH, "fichier", chapitres=[MCU], note="Le tableau de l'énoncé note les distances AA1, A1A2… mais ce sont les distances depuis A (AA1 = 0,2 ; AA2 = 0,4 ; … ; AA5 = 2 m), seules compatibles avec d/θ² ≈ 0,5. Le fichier arrondit a2 à 1,7 m/s² et trouve f = 0,14 N ; avec a2 = 1,74 m/s², f ≈ 0,15 N. Le fichier donne BI = 0,149 m ; le calcul donne 0,155 m. Le titre « après C » du fichier est corrigé en « après B ».")

_add("bac-c-2019-sc-pc-ex5", r"""
EXERCICE 5(4,5pts)

On déplace un barreau aimanté devant la face A d'une bobine branchée au bornes d'un résistor de résistance R comme le montre la figure 1.

**1.** Lors du déplacement de l'aimant, le voltmètre indique une tension $U_{DC}$ positive.

*D'après la figure 1 :* la borne A de la bobine (côté aimant, pôle N face à A) est reliée à D, la borne B à C ; le résistor R est entre C et D, le voltmètre à ses bornes.

**1.1.** Préciser le signe de la f.e.m $e=V_A - V_B$.

**1.2.** En déduire le sens du courant électrique induit dans la bobine.

**1.3.** Représenter les champs $\vec{b}$ induit et $\vec{B}$ inducteur à l'intérieur de la bobine.

**2.** On fait circuler dans la bobine d'inductance L et de résistance négligeable un courant variable pour déterminer expérimentalement son inductance L. Pour cela on utilise le schéma de la figure 2 :

**2.1.** On visualise les tensions $u_{AM}$ sur la voie $Y_1$ et $u_{BM}$ sur la voie $Y_2$ d'un oscilloscope; on obtient sur l'écran les courbes de la figure 3.

*D'après la figure 3 :* une courbe triangulaire, nulle à $t = 0$, qui monte jusqu'à $2$ div à $t = 10\ \text{ms}$, descend jusqu'à $-2$ div à $t = 30\ \text{ms}$ (période $40\ \text{ms}$) ; une courbe en créneaux à $-1$ div sur $[0 ; 10\ \text{ms}]$ et à $+1$ div sur $[10 ; 30\ \text{ms}]$ (lecture approchée).

**2.1.1.** Associer chaque courbe à la tension qui lui correspond.

**2.1.2.** Exprimer $u_{BM}$ en fonction de $u_{AM}$.

**2.1.3.** En utilisant l'intervalle de temps [0 ; 20ms], déduire la valeur de l'inductance L de la bobine si $R=200\Omega$.

**2.2.** Trouver sur le même intervalle de temps l'expression de i(t) et en déduire la valeur de la f.e.m d'auto-induction e sur cet intervalle.

fig3 : sensibilité horizontale: 10ms/div ; sensibilité verticale: 1V/div pour la voie Y1 ; 0,1V/div pour la voie Y2

""", r"""
**1.1.** Les bornes A et B de la bobine sont reliées aux points D et C par des fils de connexion : $V_A = V_D$ et $V_B = V_C$. Donc $e = V_A - V_B = V_D - V_C = U_{DC} > 0$ : la f.é.m. est positive, A est le pôle positif de la bobine qui joue le rôle de générateur.

**1.2.** Dans le résistor, le courant circule du potentiel le plus élevé vers le moins élevé, de D vers C. Le courant induit sort donc de la bobine par A et y entre par B : dans la bobine, il circule de B vers A.

**1.3.** Le champ inducteur $\vec{B}$ : les lignes de champ sortent par le pôle nord de l'aimant, qui est face à A ; à l'intérieur de la bobine, $\vec{B}$ est dirigé de A vers B.

Le champ induit $\vec{b}$ s'oppose, d'après la loi de Lenz, à la variation du flux qui lui donne naissance :
- si l'aimant s'approche de la face A, le flux augmente et $\vec{b}$ est de sens contraire à $\vec{B}$ (dirigé de B vers A) ;
- si l'aimant s'éloigne, le flux diminue et $\vec{b}$ a le même sens que $\vec{B}$ (dirigé de A vers B).

Le sens de $\vec{b}$ est aussi celui donné par la règle de la main droite appliquée au courant induit (de B vers A dans les spires).

**2.1.1.** La voie $Y_1$ visualise $u_{AM} = Ri$, image de l'intensité ; i varie linéairement : c'est la courbe triangulaire. La voie $Y_2$ visualise $u_{BM}$, proportionnelle à $\dfrac{di}{dt}$, constante par morceaux : c'est la courbe en créneaux.

**2.1.2.** Avec le courant i orienté de A vers M dans le résistor puis de M vers B dans la bobine (de résistance négligeable) :
$$u_{AM} = Ri \ ; \quad u_{MB} = L\frac{di}{dt} \Rightarrow u_{BM} = -L\frac{di}{dt} = -\frac{L}{R}\frac{du_{AM}}{dt}$$

**2.1.3.** Sur $[0 ; 10\ \text{ms}]$, $u_{AM}$ passe de 0 à $2\ \text{div} \times 1\ \text{V/div} = 2\ \text{V}$ : $\dfrac{du_{AM}}{dt} = \dfrac{2}{10 \times 10^{-3}} = 200\ \text{V/s}$, et $u_{BM} = -1\ \text{div} \times 0{,}1\ \text{V/div} = -0{,}1\ \text{V}$. D'où
$$L = -\frac{Ru_{BM}}{\frac{du_{AM}}{dt}} = -\frac{200 \times (-0{,}1)}{200} = 0{,}1\ \text{H}$$
On trouve la même valeur sur $[10 ; 30\ \text{ms}]$ : $\dfrac{du_{AM}}{dt} = \dfrac{-4}{20 \times 10^{-3}} = -200\ \text{V/s}$ et $u_{BM} = +0{,}1\ \text{V}$.

**2.2.** Sur $[0 ; 10\ \text{ms}]$ : $u_{AM} = 200t$, d'où $i(t) = \dfrac{u_{AM}}{R} = \dfrac{200t}{200} = t$ (i en A, t en s). La f.é.m. d'auto-induction : $e = -L\dfrac{di}{dt} = -0{,}1 \times 1 = -0{,}1\ \text{V}$.

Sur $[10 ; 20\ \text{ms}]$ (portion descendante) : $u_{AM} = -200t + 4$, d'où $i(t) = -t + 0{,}02$ et $e = -L\dfrac{di}{dt} = +0{,}1\ \text{V}$.
""", IND, "bacup", note="Corrigé BacUp : le fichier s'arrête à l'exercice 4. Le sens de déplacement de l'aimant n'est pas précisé par l'énoncé : les deux cas sont traités en 1.3. Sur la figure 3, la tension triangulaire change de pente à t = 10 ms ; l'intervalle [0 ; 20 ms] de l'énoncé est donc traité en deux portions.")


CHECKS = {
    "bac-d-2019-sn-pc-ex1": [
        "close(Rational(1, 10)*50/100, 5*10**-2) and close(2*10**-2*100/50, 4*10**-2)",
        "close(2*10**-2/10, 2*10**-3)",
        "close(2*Rational(13, 10)*10**-2*10/(2*10**-2), 13)",
    ],
    "bac-d-2019-sn-pc-ex2": [
        "close(2*10**-2*10/20, 10**-2) and close(Rational(6, 10)/10**-2, 60)",
        "close(Rational(111, 10)/74/Rational(3, 100), 5)",
        "abs(N(10**Rational(-26, 10)/5) - 5*10**-4) < 0.00001",
        "abs(N(-log((10**Rational(-26, 10))**2/5, 10)) - Rational(59, 10)) < 0.05",
        "close(Rational(153, 10)/102, Rational(15, 100)) and close(Rational(27, 10)/18, Rational(15, 100)) and close(Rational(37, 10)/74, Rational(5, 100))",
        "close(Rational(5, 100)**2/Rational(1, 10)**2, Rational(1, 4))",
        "close(Rational(12, 100)**2/(Rational(3, 100)*Rational(1, 4)) - Rational(3, 100), Rational(189, 100))",
    ],
    "bac-d-2019-sn-pc-ex3": [
        "abs(N(sqrt(2*Rational(16, 10)*10**-19*Rational(25050, 20)/(6*Rational(167, 100)*10**-27))) - 2*10**5) < 100",
        "abs(N(6*Rational(167, 100)*10**-27*2*10**5/(Rational(16, 10)*10**-19*Rational(25, 100))) - Rational(501, 10000)) < 0.00001",
        "abs(N(asin(Rational(1, 100)/Rational(5, 100))*180/pi) - Rational(1153, 100)) < 0.01",
        "abs(N(sqrt(Rational(16, 10)*10**-19*Rational(25, 10)*10**4*Rational(2, 10)/(6*Rational(167, 100)*10**-27*Rational(1, 2)))) - 3996*10**2) < 100",
        "abs(N(2*(Rational(8, 1000) + Rational(2, 10)/4*tan(pi/12))) - Rational(428, 10000)) < 0.00001",
    ],
    "bac-d-2019-sc-pc-ex1": [
        "close(3*12 + 6 + 2*16 + 14*2, 102)",
    ],
    "bac-d-2019-sc-pc-ex2": [
        "close(2*Rational(119, 10) - Rational(108, 10) - 14, -1)",
        "close(Rational(1, 10)*30/15, Rational(2, 10))",
        "abs(N((Rational(108, 10) - log(Rational(2, 30), 10))/2) - Rational(5985, 1000)) < 0.005",
        "close(Rational(135, 1000)/(Rational(1, 10)*30*10**-3), 45) and close(14*2 + 17, 45)",
    ],
    "bac-d-2019-sc-pc-ex3": [
        "close(5*Rational(2, 10)*2, 2) and close(Rational(2, 5), Rational(4, 10))",
        "close(Rational(4, 10)*Rational(2, 10)*2, Rational(16, 100))",
        "abs(N(asin(Rational(16, 100)/(Rational(4, 100)*10))*180/pi) - Rational(2358, 100)) < 0.01",
    ],
    "bac-d-2019-sc-pc-ex4": [
        "close(Rational(15, 10)/3, Rational(5, 10)) and close(2*10**-3*Rational(5, 10)*10**-3/2, Rational(5, 10)*10**-6)",
        "abs(N(Rational(662, 100)*10**-34*3*10**8/(Rational(1875, 1000)*Rational(16, 10)*10**-19)) - Rational(662, 1000)*10**-6) < 10**-9",
        "abs(N(Rational(662, 100)*10**-34*3*10**8/(Rational(6, 10)*10**-6) - Rational(1875, 1000)*Rational(16, 10)*10**-19) - Rational(31, 100)*10**-19) < 10**-22",
        "abs(N(sqrt(2*Rational(31, 100)*10**-19/(Rational(91, 10)*10**-31))) - Rational(26, 10)*10**5) < 2000",
        "abs(N(Rational(31, 100)*10**-19/(Rational(16, 10)*10**-19)) - Rational(19375, 100000)) < 0.0001",
    ],
    "bac-c-2019-sn-pc-ex1": [
        "close(Rational(1, 10)*50/100, 5*10**-2) and close(2*10**-2*100/50, 4*10**-2) and close(2*10**-2/10, 2*10**-3) and close(5*10**-2 - 2*2*10**-2, 10**-2)",
    ],
    "bac-c-2019-sn-pc-ex2": [
        "close(2*10**-2*88, Rational(176, 100)) and close(2*10**-2*18, Rational(36, 100))",
    ],
    "bac-c-2019-sn-pc-ex3": [
        "abs(N(sqrt(2*Rational(16, 10)*10**-19*Rational(12525, 10)/(6*Rational(167, 100)*10**-27))) - 2*10**5) < 100",
        "abs(N(6*Rational(167, 100)*10**-27*2*10**5/(Rational(16, 10)*10**-19*Rational(1, 4))) - 5*10**-2) < 10**-4 and abs(N(asin(Rational(2, 10))*180/pi) - Rational(115, 10)) < 0.05",
        "abs(N(sqrt(Rational(16, 10)*10**-19*Rational(25, 10)*10**4*Rational(2, 10)/(6*Rational(167, 100)*10**-27*Rational(1, 2)))) - 4*10**5) < 1000",
        "abs(N(6*Rational(167, 100)*10**-27*(4*10**5)**2*sin(pi/12)**2/(2*Rational(16, 10)*10**-19*Rational(25, 10)*10**4)) - Rational(134, 100)*10**-2) < 10**-4 and abs(N(2*(Rational(134, 100) + Rational(8, 10))) - Rational(43, 10)) < 0.05",
    ],
    "bac-c-2019-sn-pc-ex4": [
        "close(Rational(2, 10)*10/Rational(1, 10), 20) and close(sqrt(20/Rational(2, 10)), 10) and abs(N(6*cos(pi/4)) - Rational(424, 100)) < 0.005",
        "abs(N(Rational(6, 10)*sin(-3*pi/4)) + Rational(42, 100)) < 0.005 and close(2*Rational(2, 10)*10/20, Rational(2, 10)) and close(Rational(2, 10)*10/20, Rational(1, 10))",
        "close(sqrt(2*(Rational(2, 10)*10*Rational(1, 10) - Rational(1, 2)*20*Rational(1, 100))/Rational(2, 10)), 1)",
    ],
    "bac-c-2019-sn-pc-ex5": [
        "close(Rational(15, 2), Rational(75, 10)) and abs(N(1/(4*pi**2*148**2*Rational(61, 10)*10**-6)) - Rational(19, 100)) < 0.002",
        "abs(N(2/Rational(4075, 10)) - 5*10**-3) < 10**-4 and close(Rational(154, 10)/2, Rational(77, 10)) and abs(N(148/Rational(77, 10)) - Rational(192, 10)) < 0.05",
    ],
    "bac-c-2019-sc-pc-ex1": [
        "close(10*Rational(6, 100), Rational(6, 10)) and close(Rational(36, 100)/(4*Rational(3, 10)) + Rational(6, 10), Rational(9, 10)) and close(Rational(36, 100)/(Rational(3, 10)*Rational(3, 10)), 4)",
    ],
    "bac-c-2019-sc-pc-ex2": [
        "close(10**(2*Rational(119, 10) - Rational(108, 10) - 14), Rational(1, 10)) and close(Rational(1, 10)*30/15, Rational(2, 10))",
        "abs(N(Rational(1, 2)*(Rational(108, 10) - log(Rational(1, 10)*30/45, 10))) - Rational(599, 100)) < 0.005",
    ],
    "bac-c-2019-sc-pc-ex3": [
        "close(Rational(15, 10)/3, Rational(1, 2)) and close(1/Rational(1, 2), 2) and close(Rational(175, 100)/Rational(1, 2), Rational(7, 2)) and close(2*10**-3*Rational(5, 10)*10**-3/2, Rational(5, 10)*10**-6)",
        "abs(N(Rational(662, 100)*10**-34*3*10**8/(Rational(1875, 1000)*Rational(16, 10)*10**-19)) - Rational(662, 1000)*10**-6) < 10**-9",
        "abs(N(Rational(662, 100)*10**-34*3*10**8/(Rational(6, 10)*10**-6) - 3*10**-19) - Rational(31, 100)*10**-19) < 10**-22 and abs(N(sqrt(2*Rational(31, 100)*10**-19/(Rational(91, 10)*10**-31))) - Rational(26, 10)*10**5) < 2000 and abs(N(Rational(31, 100)/Rational(16, 10)) - Rational(19, 100)) < 0.005",
    ],
    "bac-c-2019-sc-pc-ex4": [
        "abs(N(Rational(2, 10)/Rational(63, 100)**2) - Rational(1, 2)) < 0.01 and abs(N(Rational(16, 10)/Rational(179, 100)**2) - Rational(1, 2)) < 0.01 and close(2/Rational(2, 1)**2, Rational(1, 2))",
        "abs(N(10*sin(pi/18)) - Rational(174, 100)) < 0.005 and abs(N(Rational(2, 10)*(10*sin(pi/18) - 1)) - Rational(15, 100)) < 0.005 and close(sqrt(2*Rational(15, 10) + 1), 2)",
        "abs(N(2*4*cos(pi/18)**2*(tan(pi/9) - tan(pi/18))/(10*cos(pi/9))) - Rational(155, 1000)) < 0.001",
    ],
    "bac-c-2019-sc-pc-ex5": [
        "close(2/(10*Rational(1, 1000)), 200) and close(-200*Rational(-1, 10)/200, Rational(1, 10)) and close(-4/(20*Rational(1, 1000)), -200)",
        "close(200*Rational(1, 100)/200, Rational(1, 100)) and close(-Rational(1, 10)*1, -Rational(1, 10))",
    ],
}
