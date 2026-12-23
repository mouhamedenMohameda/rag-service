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

from pc_chapitres import AB, CIN, LAP, MCU, ORG  # noqa: E402,F401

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
}
