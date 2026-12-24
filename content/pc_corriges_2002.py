"""Physique-chimie — corrigés des épreuves de 2002 dont l'énoncé est vérifié
dans content/pc_sujets (le corrigé remplace alors le renvoi « tombé au bac »).

Énoncés : repris tels quels de content/pc_sujets/PC_<série>_2002_<session>.md
(vérifiés contre le PDF du sujet).

Corrigés, selon le fichier PC_<série>_2002_<session>_corrige.pdf servi par le site :
- fichier sans restriction d'usage : corrigé transcrit (``source="fichier"``) ;
  une partie absente est rédigée et marquée « *Complément BacUp (non officiel).* » ;
- fichier dont l'auteur interdit la modification ou l'usage commercial, ou pas de
  fichier : corrigé rédigé par BacUp selon les habitudes des correcteurs
  mauritaniens (``source="bacup"``, marqué « *Corrigé BacUp (non officiel).* ») ;
  le fichier ne sert qu'à vérifier les résultats, ses écarts vont dans ``note``.
Chaque application numérique est refaite dans CHECKS (fin de fichier).

Chargement (après simulation) :
    python scripts/load_enonces.py pc_corriges_2002 --apply
    python scripts/load_corrections.py pc_corriges_2002 --apply
"""

from pc_chapitres import AB, CIN, IND, MCU, NUC, ORG, OSC, RLC  # noqa: E402,F401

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


# ═══════════════════════════════ C 2002 — session normale ═════════════════════
# Recueil IPN « Corrigé des sujets du baccalauréat 7e C 2002-2012 »
# (PC_C_recueil_2002-2012_corrige.pdf, p. 6-10), sans restriction d'usage →
# corrigés transcrits ; erreurs du fichier corrigées et notées.

_add("bac-c-2002-sn-pc-ex1", r"""
**Exercice 1**

On donne les potentiels standards des deux couples redox suivants: $H_2O_2/H_2O$ : 1,77V et $O_2/H_2O_2$ : 0,68V

**1.** Ecrire le bilan de la réaction naturelle entre les deux couples. (0,5pt)

**2.** On réalise en présence d'ions $Fe^{3+}$ une telle décomposition. L'expérience est réalisée à température constante. On considère que le volume V de la solution aqueuse de peroxyde d'hydrogène reste constant et que le volume molaire d'un gaz est $V_m = 24L/mol$ . On utilise V = 10 mL de solution de peroxyde d'hydrogène de concentration molaire volumique $C = 6\ 10^{-2} molL^{-1}$ . On ajoute quelques gouttes du catalyseur et on note à divers instants le volume $V_{O2}$ du gaz dioxygène dégagé. Les résultats sont indiqués dans le tableau ci-dessous :

| tmin | 0 | 5 | 10 | 15 | 20 | 30 |
|---|---|---|---|---|---|---|
| $V_{O2}$ formé en mL | 0 | 1,56 | 2,74 | 3,65 | 4,42 | 5,56 |
| $[H_2O_2]$ restant en mol/L | $6.10^{-2}$ |  |  |  |  |  |

**2.1.** Montrer que la concentration volumique du peroxyde d'hydrogène restant en solution est de la forme: $[H_2O_2] = C - \frac{\alpha V_{O2}}{V.V_m}$

Préciser la valeur de α.

**2.2.** Tracer la courbe $[H_2O_2] = f(t)$ . Echelle sur l'axe des abscisses 1 cm représente 3 min, sur l'axe des ordonnés 2Cm représente $10^{-2} mol/L$

**2.3.** Donner la définition de la vitesse instantanée de disparition du peroxyde d'hydrogène et la calculer en (mol./L/.mn) aux dates $t_0 = 0$ et $t_{15} = 15 mn$ . Conclure.(1pt)

*D'après le corrigé :* les tangentes à la courbe aux dates $t_0 = 0$ et $t_{15} = 15\ \text{min}$ ont pour coefficients directeurs $-3{,}53 \times 10^{-3}$ et $-1{,}52 \times 10^{-3}\ \text{mol/L/min}$.

**2.4.** Déterminer le temps de démi-réaction. (0,5 pt)

""", r"""
**1.** Les demi-équations : $H_2O_2 + 2H^+ + 2e^- \rightleftharpoons 2H_2O$ et $H_2O_2 \rightleftharpoons O_2 + 2H^+ + 2e^-$.

L'équation-bilan de la réaction (dismutation du peroxyde d'hydrogène) : $2H_2O_2 \rightarrow 2H_2O + O_2$.

**2.1.** D'après la conservation de la matière : $(n_{H_2O_2})_r = (n_{H_2O_2})_i - (n_{H_2O_2})_d$.

D'après l'équation-bilan : $\dfrac{(n_{H_2O_2})_d}{2} = \dfrac{n_{O_2}}{1} \Rightarrow (n_{H_2O_2})_d = 2n_{O_2}$ et $n_{O_2} = \dfrac{V_{O_2}}{V_m}$, donc $(n_{H_2O_2})_r = (n_{H_2O_2})_i - \dfrac{2V_{O_2}}{V_m}$.

En divisant les membres de l'équation par V on trouve $[H_2O_2]_r = C - \dfrac{2V_{O_2}}{V_m \cdot V}$, d'où α = 2.

**2.2.** Graphe de $[H_2O_2] = f(t)$, à partir du tableau complété :

| t (min) | 0 | 5 | 10 | 15 | 20 | 30 |
|---|---|---|---|---|---|---|
| $V_{O_2}$ (mL) | 0 | 1,56 | 2,74 | 3,65 | 4,42 | 5,56 |
| $[H_2O_2]$ (mol/L) | $6 \times 10^{-2}$ | $4{,}7 \times 10^{-2}$ | $3{,}7 \times 10^{-2}$ | $3 \times 10^{-2}$ | $2{,}3 \times 10^{-2}$ | $1{,}4 \times 10^{-2}$ |

**2.3.** La vitesse de disparition du peroxyde d'hydrogène est l'opposé du coefficient directeur de la tangente à la courbe au point d'abscisse t donnée : $V = -\dfrac{d[H_2O_2]}{dt}$.
- À t = 0 : $V_0 \approx 3{,}53 \times 10^{-3}\ \text{mol/L/min}$ ;
- à t = 15 min : $V_{15} \approx 1{,}52 \times 10^{-3}\ \text{mol/L/min}$.

La vitesse diminue au cours du temps (la concentration du réactif diminue).

**2.4.** Le temps de demi-réaction correspond à la disparition de la moitié de la concentration initiale ($[H_2O_2] = 3 \times 10^{-2}\ \text{mol/L}$). Graphiquement on trouve $t_{1/2} = 15\ \text{min}$.
""", CIN, "fichier", chapitres=[ORG])

_add("bac-c-2002-sn-pc-ex2", r"""
**Exercice 2**

Les solutions sont maintenant à la température de 25°C pendant toutes les expériences. On dispose de deux solutions :

– Une solution aqueuse (A) d'acide chlorhydrique de concentration $C_A = 0,1 mol/L$

– Une solution aqueuse (B) d'une amine $RNH_2$ de concentration $C_B = 3,2\ 10^{-2} mol/L$ et de

– pH = 11,4.

**1.** Ecrire l'équation bilan de la réaction du chlorure d'hydrogène avec l'eau. Calculer la valeur du pH de la solution (A). (0,75pt)

**2.** Ecrire l'équation bilan de la réaction de l'amine avec l'eau, en précisant est-ce que la réaction est partielle ou totale. (0,75pt)

**3.** Pour préparer une solution tampon (S) de pH=10,8, on mélange deux volumes des deux solutions (A) et (B).

**3.1.** Calculer les volumes $V_A$ et $V_B$ nécessaires pour obtenir un volume V = 116 mL de la solution tampon (S) de pH = 10,8. (0,75pt)

**3.2.** Ecrie l'équation-bilan de la réaction qui se produit lors du mélange. (0,5 point).

**3.3.** Calculer les concentrations de toutes les espèces présentes dans cette solution. En déduire le pKa du couple associé à l'amine $RNH_2$ (0,75pt).

""", r"""
**1.** L'équation-bilan de la réaction : $HCl + H_2O \rightarrow H_3O^+ + Cl^-$ (réaction totale). La valeur du pH : $pH = -\log C_A = 1$.

**2.** L'équation-bilan de la réaction de l'amine avec l'eau : $R-NH_2 + H_2O \rightleftharpoons R-NH_3^+ + OH^-$.

La réaction est partielle (limitée) : $pH \ne 14 + \log C_B$ ($14 + \log(3{,}2 \times 10^{-2}) \approx 12{,}5 \ne 11{,}4$).

**3.1.** Pour préparer une solution tampon, on mélange $n_a$ mol d'acide fort avec $n_b$ mol de base faible de telle sorte que $n_b = 2n_a$ (demi-neutralisation) :
$$C_BV_B = 2C_AV_A \Rightarrow V_B = \frac{2 \times 0{,}1}{3{,}2 \times 10^{-2}}V_A = \frac{25}{4}V_A$$
D'autre part $V_A + V_B = 116\ \text{mL}$, d'où $V_A = 16\ \text{mL}$ et $V_B = 100\ \text{mL}$.

**3.2.** L'équation-bilan de la réaction : $R-NH_2 + H_3O^+ \rightarrow R-NH_3^+ + H_2O$.

**3.3.** Les espèces chimiques : $R-NH_2$, $H_3O^+$, $R-NH_3^+$, $H_2O$, $Cl^-$, $OH^-$.

Calcul des concentrations :
- $[H_3O^+] = 10^{-10{,}8} \approx 1{,}58 \times 10^{-11}\ \text{mol/L}$ ; $[OH^-] = 10^{-3{,}2} \approx 6{,}31 \times 10^{-4}\ \text{mol/L}$ ;
- $[Cl^-] = \dfrac{C_AV_A}{V} = \dfrac{0{,}1 \times 16}{116} \approx 1{,}38 \times 10^{-2}\ \text{mol/L}$ ;
- électroneutralité : $[H_3O^+] + [R-NH_3^+] = [OH^-] + [Cl^-] \Rightarrow [R-NH_3^+] \approx [OH^-] + [Cl^-] \approx 1{,}44 \times 10^{-2}\ \text{mol/L}$ ;
- conservation de la matière : $\dfrac{C_BV_B}{V} = [R-NH_3^+] + [R-NH_2] \approx 2{,}76 \times 10^{-2}\ \text{mol/L}$, d'où $[R-NH_2] \approx 1{,}32 \times 10^{-2}\ \text{mol/L}$.

$pK_a = pH - \log\dfrac{[R-NH_2]}{[R-NH_3^+]} = 10{,}8 - \log\dfrac{1{,}32}{1{,}44} \approx 10{,}8$.
""", AB, "fichier", chapitres=[ORG], note="Le fichier écrit [OH-] = 6,93.10^-4 mol/L ; 10^-3,2 = 6,31.10^-4 mol/L (sans effet sur pKa = 10,8).")

_add("bac-c-2002-sn-pc-ex3", r"""
**Exercice 3**

On considère un ressort à spires non jointives de masse négligeable et de constante de raideur K = 12,5 N/m. l'une des extrémités est reliée à un cadre rectangulaire abcd formé de N spires en cuivre de masse m = 320g. Le cadre peut se déplacer sans frottement sur deux roues de masses négligeables (voir fig)

*Figure : cadre rectangulaire abcd de centre G sur deux roues, relié à un ressort horizontal fixé à droite ; côté ad dans une zone grisée de champ $\vec{B}$ sortant ; axe x orienté vers la gauche*

**1.** Préciser l'état d'équilibre du ressort.

**2.** A partir de la position d'équilibre, on communique au cadre une vitesse initiale $V_O$ de valeur algébrique Vo = -3,15 cm/s à l'instant t = 0. Donner l'équation différentielle du mouvement et en déduire son équation horaire.(0,5pt)

**3.** Le côté ad restera toujours plongé dans une région ou règne un champ magnétique uniforme $\vec{B}$ perpendiculaire au plan du cadre tandis que le côté bc restera toujours en dehors de cette région (voir figure-1). On donne B = 0,T $l = ad = bc = 5 cm$ N = 50 spires

On fait une ouverture au niveau de l'un des côtés du cadre.

*Figure : oscillogramme sinusoïdal sur quadrillage*

*D'après le corrigé :* la valeur de B, incomplète dans l'énoncé (« B = 0,T »), est prise égale à $0{,}8\ T$ (valeur qui donne l'amplitude $e_m = 62{,}5\ mV$ du corrigé) ; l'oscillogramme montre une période de 5 divisions et une amplitude de 3 divisions.

**3.1.** Exprimer la force électromotrice induite dans le cadre en fonction de la vitesse V puis en fonction du temps. (1, [?]

**3.2.** On relie les extrémités du cadre aux bornes d'un oscillographe. On observe sur l'écran l'oscillogramme de la figure ci contre. En déduire la période et l'amplitude des oscillations ;on donne :balayage horizontal 0,2s/Cm,balayage vertical 21mV/Cm. Les comparer avec les valeurs calculées.

**3.3.** On relie les extrémités du cadre entre elles, on constate des amortissements. Quelle est la cause de ces amortissements.

""", r"""
**1.** La condition d'équilibre : $\sum\vec{F} = \vec{0} \Leftrightarrow \vec{P} + \vec{T} + \vec{R} = \vec{0}$. En projetant sur l'axe Ox (horizontal) on trouve $0 + 0 + T = 0 \Rightarrow K\Delta\ell = 0$, soit $\Delta\ell = 0$ : le ressort n'est ni comprimé ni tendu.

**2.** L'équation différentielle du mouvement : $\vec{P} + \vec{T} + \vec{R} = m\vec{a}$ ; en projetant sur l'axe Ox on trouve $0 + 0 - Kx = ma$, d'où :
$$\ddot{x} + \frac{K}{m}x = 0$$
Cette équation a pour solution $x = X_m\cos(\omega t + \varphi)$ avec $\omega = \sqrt{\dfrac{K}{m}} = \sqrt{\dfrac{12{,}5}{0{,}32}} = 6{,}25\ \text{rad/s}$ et $V = -X_m\omega\sin(\omega t + \varphi)$.

À t = 0 : $x = X_m\cos\varphi = 0$ et $V_0 = -X_m\omega\sin\varphi = -0{,}0315\ \text{m/s}$, d'où $\varphi = \dfrac{\pi}{2}\ \text{rad}$ et $X_m = \dfrac{0{,}0315}{6{,}25} \approx 5 \times 10^{-3}\ \text{m}$.

D'où l'équation : $x = 5 \times 10^{-3}\cos\left(6{,}25t + \dfrac{\pi}{2}\right)$ (x en m, t en s).

**3.1.** Soit $S_0$ la surface du cadre plongée dans le champ magnétique $\vec{B}$ à t = 0 ; à l'instant t, cette surface est $S = S_0 + \ell x$. Le flux magnétique à travers le cadre est $\Phi = N\vec{B} \cdot \vec{S} = NB(S_0 + \ell x)$, d'où :
$$e = -\frac{d\Phi}{dt} = -NB\ell\frac{dx}{dt} = -NB\ell V$$
Avec $V = -X_m\omega\sin\left(\omega t + \dfrac{\pi}{2}\right)$ : $e = NB\ell X_m\omega\sin\left(\omega t + \dfrac{\pi}{2}\right)$.

**3.2.** $e = e_m\sin\left(\omega t + \dfrac{\pi}{2}\right)$ avec $e_m = NB\ell X_m\omega = 50 \times 0{,}8 \times 0{,}05 \times 5 \times 10^{-3} \times 6{,}25 = 62{,}5\ \text{mV}$ ; graphiquement $e_m = 3 \times 21 = 63\ \text{mV}$.

La période : $T = \dfrac{2\pi}{\omega} \approx 1\ \text{s}$ ; graphiquement $T = 5 \times 0{,}2 = 1\ \text{s}$. Les valeurs mesurées et calculées concordent.

**3.3.** Si on relie les extrémités du cadre, un courant induit $i = \dfrac{e}{R} = -\dfrac{NB\ell V}{R}$ circule dans le circuit (R : résistance du cadre). Le côté ad du cadre est alors soumis à une force de Laplace $F = -\dfrac{N^2B^2\ell^2V}{R} = -hV$ : $\vec{F}$ a toujours un sens opposé au sens du déplacement (loi de Lenz), ce qui provoque l'amortissement du mouvement.
""", OSC, "fichier", chapitres=[IND], note="L'énoncé imprime « B = 0,T » sans le chiffre des dixièmes ; le calcul du fichier (em = NBlXmω = 62,5 mV) correspond à B = 0,8 T, valeur retenue.")

_add("bac-c-2002-sn-pc-ex4", r"""
**Exercice 4**

Des ions $^{27}Al^{3+}$ pénètrent en O avec une vitesse $\vec{V_o}$ horizontal de valeur Vo = 400 Km/s dans un plan de l'espace ABCD vertical de forme carré, de côté 10 cm. On donne AO = OC. On négligera le poids des ions devant les forces électriques et magnétiques.

*Figure : carré ABCD grisé, axe x horizontal passant par O au milieu de AC, axe y vertical, vitesse $\vec{V_0}$ en O*

**1.** - dans la région ABCD règne un champ électrique uniforme $\vec{E}$ , vertical orienté du bas vers le haut, d'intensité E = 200 KV/m.

**1.1.** Montrer que la trajectoire des ions reste dans le plan ABCD.

**1.2.** Ecrire l'équation de cette trajectoire. (0,75pt)

**1.3.** Trouver les coordonnées du point de sortie $S_1$ des ions du champ électrique.

**1.4.** Dans la région ABCD règne un champ électrique uniforme $\vec{E}'$ de même direction et de même sens que $\vec{V_o}$ de valeur E' = 200 KV/m. Déterminer les coordonnées du point de sortie $S_2$ des ions de ce champ et leur vitesse $V_1$ en ce point.

2.Dans la région ABCD règne un champ magnétique uniforme $\vec{B}$ horizontal, perpendiculaire à $\vec{V_o}$ et entrant de valeur B = 0,4 T.

**2.1.** Montrer que la trajectoire des ions est dans le plan ABCD. (0,5pt)

**2.2.** Calculer le rayon de cette trajectoire. (0,75pt)

**2.3.** Déterminer les coordonnées du point de sortie $S_3$ des ions de la région ABCD. On rappelle l'équation du cercle : $(x-xc)^2 + (y-yc)^2 = R^2$ tel que C est le centre du cercle.

**3.** Dans la région ABCD règne un champ magnétique uniforme $\vec{B}$ de même direction et de même sens que $\vec{V_o}$ de valeur B = 0,4T. Donner les coordonnées du point de sortie $S_4$ des ions dans la région ABCD et la vitesse $V_2$ des ions en ce point. On donne : masse du proton = masse neutron = $1,67.\ 10^{-27}Kg$ Charge élémentaire : $e = 1,6.\ 10^{-19}C$ (0,5pt)

""", r"""
**1.1.** Conditions initiales dans le repère (O, x, y, z) : $\vec{OM}_0 = \vec{0}$ et $\vec{V_0}$ ($V_{0x} = V_0$, $V_{0y} = 0$, $V_{0z} = 0$).

La relation fondamentale donne $q\vec{E} = m\vec{a}$ avec $E_x = 0$, $E_y = E$, $E_z = 0$, d'où $a_x = 0$, $a_y = \dfrac{qE}{m}$, $a_z = 0$. Comme $a_z = 0$ et $V_{0z} = 0$, z reste nul : le mouvement s'effectue dans le plan ABCD.

**1.2.** $x = V_0t$ et $y = \dfrac{qE}{2m}t^2$, d'où l'équation de la trajectoire :
$$y = \frac{qE}{2mV_0^2}x^2 \quad \text{avec } q = 3e,\ m = 27m_p$$
Application numérique : $y = \dfrac{3 \times 1{,}6 \times 10^{-19} \times 2 \times 10^5}{2 \times 27 \times 1{,}67 \times 10^{-27} \times (4 \times 10^5)^2}x^2 \approx 6{,}65x^2$ (x et y en m).

**1.3.** Les coordonnées du point de sortie $S_1$ : il y a deux cas.
- a) Sortie par le côté BD ($x = 10\ \text{cm}$, $y \le 5\ \text{cm}$) : pour x = 0,1 m, y = 6,65 cm > 5 cm, ce qui ne convient pas.
- b) Sortie par le côté AB ($y = 5\ \text{cm}$, $x \le 10\ \text{cm}$) : $0{,}05 = 6{,}65x^2 \Rightarrow x \approx 8{,}7\ \text{cm}$.

D'où $S_1(8{,}7\ \text{cm} ; 5\ \text{cm})$.

**1.4.** $\vec{E'} = E'\vec{i}$ et $\vec{V_0} = V_0\vec{i}$ : $\vec{a} = \dfrac{qE'}{m}\vec{i}$. On constate que $\vec{a}$ est colinéaire à $\vec{V_0}$ : le mouvement est rectiligne uniformément varié, $x = \dfrac{1}{2}at^2 + V_0t$, d'où $S_2(10\ \text{cm} ; 0)$.

Calcul de $V_1$ : $V_1^2 - V_0^2 = 2ax$ avec $a = \dfrac{qE'}{m}$, d'où $V_1 = \sqrt{V_0^2 + \dfrac{2qE'x}{m}} \approx 7{,}6 \times 10^5\ \text{m/s}$.

**2.1.** $\vec{F_m} = q\vec{V} \wedge \vec{B} = m\vec{a} \Rightarrow \vec{a} = \dfrac{q}{m}\vec{V} \wedge \vec{B}$ : $\vec{a} \perp \vec{V}$ et $\vec{a} \perp \vec{B}$. Puisque $\vec{V_0} \perp \vec{B}$, le mouvement s'effectue dans le plan perpendiculaire à $\vec{B}$ passant par O, c'est-à-dire dans le plan ABCD.

**2.2.** $a = a_n = \dfrac{qV_0B}{m} = \dfrac{V_0^2}{R} \Rightarrow R = \dfrac{mV_0}{qB} = \dfrac{27 \times 1{,}67 \times 10^{-27} \times 4 \times 10^5}{3 \times 1{,}6 \times 10^{-19} \times 0{,}4} \approx 9{,}4\ \text{cm}$.

L'équation de la trajectoire circulaire : $(x - x_c)^2 + (y - y_c)^2 = R^2$ avec $x_c = 0$ et $y_c = R$ (les ions positifs sont déviés vers le haut), soit $x^2 + (y - R)^2 = R^2$.

**2.3.** Les coordonnées du point de sortie $S_3$ : il y a deux cas.
- a) $y \le 5\ \text{cm}$ et x = 10 cm : x = 10 cm > R, ce qui ne vérifie pas l'équation.
- b) y = 5 cm et $x \le 10\ \text{cm}$ : $x = \sqrt{R^2 - (y - R)^2} \approx 8{,}3\ \text{cm}$, qui vérifie l'équation.

D'où $S_3(8{,}3\ \text{cm} ; 5\ \text{cm})$.

**3.** $\vec{B} = B\vec{i}$ et $\vec{V} = V\vec{i} \Rightarrow \vec{B}\ /\!/\ \vec{V}$, donc $\vec{F_m} = q\vec{V} \wedge \vec{B} = \vec{0}$ : le mouvement est rectiligne uniforme. $S_4(10\ \text{cm} ; 0)$ et la vitesse de sortie $V_2 = V_0 = 400\ \text{km/s}$.
""", MCU, "fichier")

_add("bac-c-2002-sn-pc-ex5", r"""
**Exercice 5**

On considère trois dipôles $D_1$ , $D_2$ et $D_3$ de nature inconnue ; un de ces trois dipôles est une résistance morte R, l'autre un condensateur de capacité C et le troisième une bobine d'inductance L et de résistance interne r.

Dans une première expérience, on maintient aux bornes de chacun de ces dipôles une tension continue U=18V et on mesure les intensités I du courant qui les traverse.

Dans une deuxième expérience: on maintient aux bornes de chacun de ces dipôles une tension sinusoïdale de valeur efficace $U_{eff} = 24V$ et de fréquence N = 50Hz et on mesure les intensités efficaces $I_{eff}$ du courant.

Les résultats des deux expériences sont regroupés dans le tableau ci-dessus :

| Dipôle | I(A) | $I_{eff}$ |
|---|---|---|
| $D_1$ | 7,2 | 6,4 |
| $D_2$ | 3,75 | 5 |
| $D_3$ | 0 | $10^{-2}$ |

**1.** Calculer pour chaque dipôle les rapports $\frac{U}{I}$ et $\frac{U_{eff}}{I_{eff}}$ . Montrer que l'analyse de ces résultats permet de déterminer la nature de chaque dipôle. (0,75pt)

**2.** Calculer pour chaque cas les caractéristiques de chaque dipôle. (0,75pt)

**3.** On considère le cas où la tension est sinusoïdale, déterminer pour chaque dipôle le déphasage entre u(t) et i(t). (0,75pt)

**4.** On branche les trois dipôles en série et on applique aux bornes du dipôle obtenu une tension sinusoïdale de fréquence variable et de valeur efficace $U_{eff} = 24V$ .

**4.1.** Faire un schéma du circuit sur lequel vous précisez le branchement d'un oscillographe qui permet de visualiser u(t) et qualitativement i(t). (0,5pt)

**4.2.** pour une valeur déterminée de la fréquence $f_0$ on constate que la tension u(t) et i(t) sont en phase.

Qu'appelle-t-on ce phénomène ? Calculer la valeur de la fréquence $f_0$ et celle de l'intensité efficace $I_0$ correspondante. (0,75pt)

**4.3.** Calculer le facteur de qualité du circuit et en déduire la largeur de la bande passante. Conclure.

""", r"""
**1.** Calcul des rapports $\dfrac{U}{I}$ et $\dfrac{U_{eff}}{I_{eff}}$ :
- $D_1$ : $\dfrac{U}{I} = \dfrac{18}{7{,}2} = 2{,}5\ \Omega$ et $\dfrac{U_{eff}}{I_{eff}} = \dfrac{24}{6{,}4} = 3{,}75\ \Omega$ : $\dfrac{U_{eff}}{I_{eff}} \ne \dfrac{U}{I}$, $D_1$ est la bobine ;
- $D_2$ : $\dfrac{U}{I} = \dfrac{18}{3{,}75} = 4{,}8\ \Omega$ et $\dfrac{U_{eff}}{I_{eff}} = \dfrac{24}{5} = 4{,}8\ \Omega$ : $\dfrac{U_{eff}}{I_{eff}} = \dfrac{U}{I}$, $D_2$ est le conducteur ohmique ;
- $D_3$ : pas de courant en continu ($\dfrac{U}{I} \to \infty$) et $\dfrac{U_{eff}}{I_{eff}} = 2400\ \Omega$ : $D_3$ est le condensateur.

**2.** Calcul des caractéristiques des dipôles :
- la résistance R de $D_2$ : $R = \dfrac{U}{I} = 4{,}8\ \Omega$ ;
- la résistance r de $D_1$ : $r = \dfrac{U}{I} = 2{,}5\ \Omega$ ; l'inductance L : $r^2 + (L\omega)^2 = \left(\dfrac{U_{eff}}{I_{eff}}\right)^2 \Rightarrow L = \dfrac{1}{\omega}\sqrt{\left(\dfrac{U_{eff}}{I_{eff}}\right)^2 - r^2} = \dfrac{\sqrt{3{,}75^2 - 2{,}5^2}}{100\pi} \approx 8{,}9\ \text{mH}$ ;
- la capacité C de $D_3$ : $\dfrac{U_{eff}}{I_{eff}} = \dfrac{1}{C\omega} \Rightarrow C = \dfrac{1}{2400 \times 100\pi} \approx 1{,}33\ \mu\text{F}$.

**3.** Soit $\varphi_u$ la phase initiale de u(t) et $\varphi_i$ celle de i(t) ; dans le cas général $\tan(\varphi_u - \varphi_i) = \dfrac{L\omega - \dfrac{1}{C\omega}}{R + r}$.
- Pour $D_1$ : $\tan(\varphi_u - \varphi_i) = \dfrac{L\omega}{r} \Rightarrow \varphi_u - \varphi_i \approx 48°$ ;
- pour $D_2$ : $\tan(\varphi_u - \varphi_i) = 0 \Rightarrow \varphi_u - \varphi_i = 0$ ;
- pour $D_3$ : $\tan(\varphi_u - \varphi_i) \to -\infty \Rightarrow \varphi_u - \varphi_i = -\dfrac{\pi}{2}\ \text{rad}$.

**4.1.** Schéma : le générateur alimente en série le conducteur ohmique R, la bobine (L, r) et le condensateur C. La masse de l'oscillographe est placée entre le générateur et le conducteur ohmique ; sur la voie 1 on visualise u(t) (bornes du générateur) et sur la voie 2 on visualise $u_R(t)$, image de i(t) puisque $u_R(t) = Ri(t)$.

**4.2.** Le phénomène observé est le phénomène de résonance d'intensité.

Calcul de la fréquence : $f_0 = \dfrac{1}{2\pi\sqrt{LC}} = \dfrac{1}{2\pi\sqrt{8{,}9 \times 10^{-3} \times 1{,}33 \times 10^{-6}}} \approx 1{,}47 \times 10^3\ \text{Hz}$.

Calcul de $I_0$ : $I_0 = \dfrac{U_{eff}}{R + r} = \dfrac{24}{7{,}3} \approx 3{,}3\ \text{A}$.

**4.3.** Calcul du facteur de qualité : $Q = \dfrac{2\pi Lf_0}{R + r} = \dfrac{2\pi \times 8{,}9 \times 10^{-3} \times 1465}{7{,}3} \approx 11{,}2$.

D'autre part $Q = \dfrac{f_0}{\Delta f} \Rightarrow \Delta f = \dfrac{f_0}{Q} \approx 131\ \text{Hz}$.

*Complément BacUp (non officiel).* Conclusion : Q > 1, la bande passante est étroite devant $f_0$ ; la résonance est aiguë et le circuit est sélectif.
""", RLC, "fichier", note="Le fichier trouve f0 = 426 Hz, Q = 0,38 et ΔN = 1122 Hz ; avec L = 8,9 mH et C = 1,33 µF, f0 = 1/(2π racine(LC)) = 1465 Hz, Q = 11,2 et Δf = 131 Hz. La conclusion de 4.3, absente du fichier, est rédigée par BacUp.")

# ═══════════════════════════ C 2002 — session complémentaire ══════════════════
# Recueil IPN « Corrigé des sujets du baccalauréat 7e C 2002-2012 »
# (PC_C_recueil_2002-2012_corrige.pdf, p. 13-17), sans restriction d'usage →
# corrigés transcrits ; erreurs du fichier corrigées et notées. L'énoncé de
# l'exercice 5 est tronqué dans la source (et dans le recueil).

_add("bac-c-2002-sc-pc-ex1", r"""
**Exercice 1**

**1.** On réalise différentes solutions en mélangeant à chaque opération; une solution aqueuse $S_1$ d'un acide carboxylique R-COOH de volume $V_A$ et une solution aqueuse $S_2$ de Carboxylate de sodium $(R-COO^-, Na^+)$ de volume $V_B$ . Les concentrations molaires des solutions utilisées pour ces mélanges sont les mêmes pour $S_1$ et $S_2$ et égales à C. Les valeurs du pH de ces solutions pour les couples de valeur $(V_A, V_B)$ sont indiquées dans le tableau suivant:

| $V_B(mL)$ | 10 | 10 | 10 | 10 | 10 | 20 | 30 | 40 | 50 |
|---|---|---|---|---|---|---|---|---|---|
| $V_A(mL)$ | 50 | 40 | 30 | 20 | 10 | 10 | 10 | 10 | 10 |
| pH | 3,1 | 3,2 | 3,3 | 3,5 | 3,8 | 4,1 | 4,3 | 4,4 | 4,5 |

**1.1.** Représenter graphiquement pH=f(x) avec $x = \log\left(\frac{V_B}{V_A}\right)$ On prendra comme échelle 10cm sur l'axe horizontal correspondant à l'unité de x et 2cm sur l'axe vertical correspondant à l'unité du pH. (1pt)

**1.2.** Montrer que pH =f (x) peut se mettre sous la forme pH = ax + b (a et b étant deux constantes que l'on déterminera graphiquement. (1pt)

**2.** L'acide R-COOH étant supposé faible, montrer que dans le mélange obtenu on a :

**2.1.** $\left[R-COO^-\right]/\left[R-COOH\right] = V_B/V_A$ (0,5pt)

**2.2.** Etablir l'expression du pH du mélange obtenu en fonction du $pK_a$ et du rapport $\left[R-COO^-\right]/\left[R-COOH\right]$ (0,5pt)

**2.3.** En déduire le $pK_a$ de l'acide. (0,5pt)

""", r"""
**1.1.** La courbe pH = f(x) avec $x = \log\dfrac{V_B}{V_A}$ :

| $V_B$ (mL) | 10 | 10 | 10 | 10 | 10 | 20 | 30 | 40 | 50 |
|---|---|---|---|---|---|---|---|---|---|
| $V_A$ (mL) | 50 | 40 | 30 | 20 | 10 | 10 | 10 | 10 | 10 |
| $x = \log(V_B/V_A)$ | −0,7 | −0,6 | −0,5 | −0,3 | 0 | 0,3 | 0,5 | 0,6 | 0,7 |
| pH | 3,1 | 3,2 | 3,3 | 3,5 | 3,8 | 4,1 | 4,3 | 4,4 | 4,5 |

Les points sont alignés sur une droite.

**1.2.** C'est l'équation d'une droite de la forme pH = ax + b, où b = 3,8 (ordonnée à l'origine). On prend deux points de la droite, M(0,3 ; 4,1) et N(0,7 ; 4,5), donc $a = \dfrac{y_N - y_M}{x_N - x_M} = \dfrac{4{,}5 - 4{,}1}{0{,}7 - 0{,}3} = 1$ et pH = x + 3,8.

**2.1.** L'acide étant faible et sa base conjuguée faible, ils réagissent peu avec l'eau : $[R-COO^-] \approx \dfrac{CV_B}{V_A + V_B}$ et $[R-COOH] \approx \dfrac{CV_A}{V_A + V_B}$, d'où $\dfrac{[R-COO^-]}{[R-COOH]} = \dfrac{V_B}{V_A}$.

**2.2.** $pK_a = -\log K_a = -\log\dfrac{[H_3O^+][R-COO^-]}{[R-COOH]} = -\log[H_3O^+] - \log\dfrac{[R-COO^-]}{[R-COOH]} = pH - \log\dfrac{[R-COO^-]}{[R-COOH]}$, d'où :
$$pH = pK_a + \log\frac{[R-COO^-]}{[R-COOH]}$$

**2.3.** $pH = pK_a + \log\dfrac{V_B}{V_A} = pK_a + x$ ; or pH = x + 3,8, par identification $pK_a = 3{,}8$.
""", AB, "fichier")

_add("bac-c-2002-sc-pc-ex2", r"""
**Exercice 2**

**1.** On a préparé un ester E de masse molaire moléculaire 88g/mol.

**1.1.** Quelle est la formule brute de cet ester sachant qu'elle est de la forme $C_nH_{2n}O_2$ ?

**1.2.** Ecrire les quatre formules semi-développées des esters, ayant la formule brute précédente,

**2.** Pour identifier l'ester on le fait réagir avec une solution d'hydroxyde de sodium (soude) en excès. Ecrire pour chacun des quatre esters précédents l'équation de la réaction avec la soude et donner le nom de l'alcool formé.

**3.** Après l'action de la soude, on isole l'alcool formé. On procède à une oxydation ménagée de cet alcool par une solution de dichromate de potassium au milieu acide. On constate alors, que l'addition de dinitro-2-4 phénylhydrazine à la solution précédente produit un précipité jaune, par contre le réactif de Schiff n'a aucune réaction sur cette solution. En déduire la formule semi développée de l'ester?

On donne les masses molaires atomiques des molécules suivantes

C=12g/mol; O=16g/mol; H=1g/mol.

""", r"""
**1.1.** La formule générale des esters est $C_nH_{2n}O_2$ : $12n + 2n + 32 = 88 \Rightarrow n = 4$. La formule brute est donc $C_4H_8O_2$.

**1.2.**
- $HCOO-CH_2-CH_2-CH_3$ : méthanoate de propyle ;
- $HCOO-CH(CH_3)-CH_3$ : méthanoate de 1-méthyléthyle (méthanoate d'isopropyle) ;
- $CH_3-COO-CH_2-CH_3$ : éthanoate d'éthyle ;
- $CH_3-CH_2-COO-CH_3$ : propanoate de méthyle.

**2.** Saponification de chacun des quatre esters :
- $HCOO-CH_2-CH_2-CH_3 + (Na^+ + OH^-) \rightarrow (Na^+ + HCOO^-) + CH_3-CH_2-CH_2OH$ : propan-1-ol ;
- $HCOO-CH(CH_3)-CH_3 + (Na^+ + OH^-) \rightarrow (Na^+ + HCOO^-) + CH_3-CHOH-CH_3$ : propan-2-ol ;
- $CH_3-COO-CH_2-CH_3 + (Na^+ + OH^-) \rightarrow (Na^+ + CH_3-COO^-) + CH_3-CH_2OH$ : éthanol ;
- $CH_3-CH_2-COO-CH_3 + (Na^+ + OH^-) \rightarrow (Na^+ + CH_3-CH_2-COO^-) + CH_3-OH$ : méthanol.

**3.** L'oxydation ménagée de l'alcool donne un composé qui réagit avec la 2,4-D.N.P.H. mais pas avec le réactif de Schiff : c'est une cétone. L'alcool formé est donc un alcool secondaire : $CH_3-CHOH-CH_3$, le propan-2-ol.

L'ester est le méthanoate de 1-méthyléthyle : $HCOO-CH(CH_3)-CH_3$.
""", ORG, "fichier", note="Le fichier écrit (Na2+ + OH-) dans l'une des équations ; l'ion sodium est Na+.")

_add("bac-c-2002-sc-pc-ex3", r"""
**Exercice 3**

Un solide S ponctuel de masse m peut se déplacer suivant la piste ABCD (voir figure 1):

• AB: un quart de cercle de centre O et de rayon R

• BC: un segment de droite

• CD: un quart de cercle de centre O' et de rayon R

On néglige les frottements sur les parties AB et CD. Le solide quitte A sans vitesse initiale.

*Figure : Fig 1 — quart de cercle AB de centre O (point M repéré par l'angle θ), segment horizontal BC, quart de cercle CD de centre O' situé sous C (point N repéré par l'angle α) ; repère (C ; x ; y)*

• 1 Donner l'expression de la vitesse du solide S en fonction de g, R et θ au point M et calculer sa valeur au point B.

• 2 Le solide arrive au point C avec une vitesse nulle et continue son mouvement sur CD

• 2.1 Donner l'expression de la réaction de la piste au point N en fonction de m,g et α .

• Si on considère que les frottements sur la partie BC sont assimilables à une force unique, constante $\vec{f}$ . Calculer son intensité,

• 3 Le solide quitte la piste pour une certaine valeur de α .

**3.1.** Calculer cette valeur.

**3.2.** Donner les caractéristiques du vecteur vitesse $\vec{V_0}$ au point où le solide quitte la piste.

**4.1.** Donner les équations paramétriques du mouvement de S dans le repère CXY. Trouver les cordonnées du point de contact du solide S avec le sol et la durée de la chute. (1,5pt)

**4.2.** En utilisant la conservation de l'énergie mécanique. Calculer la vitesse du solide à son arrivée au sol. On donne m=100g ; R=1,5m BC=2m ; $g = 10m/s^{-2}$

""", r"""
**1.** Théorème de l'énergie cinétique entre A et M : $\dfrac{1}{2}mV_M^2 - \dfrac{1}{2}mV_A^2 = W(\vec{P}) + W(\vec{R})$ avec $V_A = 0$ et $W(\vec{R}) = 0$, d'où $\dfrac{1}{2}mV_M^2 = mgR\sin\theta \Rightarrow V_M = \sqrt{2gR\sin\theta}$.

Au point B, $\theta = \dfrac{\pi}{2}\ \text{rad}$ et $V_B = \sqrt{2gR} = \sqrt{2 \times 10 \times 1{,}5} \approx 5{,}5\ \text{m/s}$.

**2.1.** RFD : $\vec{P} + \vec{R} = m\vec{a}$. En projetant sur la normale (dirigée de N vers O') : $P\cos\alpha - R = ma_n$ avec $a_n = \dfrac{V_N^2}{R}$, d'où $R_N = mg\cos\alpha - m\dfrac{V_N^2}{R}$.

L'expression de $V_N$ (théorème de l'énergie cinétique entre C et N, $V_C = 0$) : $\dfrac{1}{2}mV_N^2 = mgR(1 - \cos\alpha) \Rightarrow V_N^2 = 2gR(1 - \cos\alpha)$.

D'où $R_N = mg(3\cos\alpha - 2)$.

Calcul de f (partie BC) : théorème de l'énergie cinétique entre B et C : $\dfrac{1}{2}mV_C^2 - \dfrac{1}{2}mV_B^2 = W(\vec{P}) + W(\vec{R}) + W(\vec{f})$ avec $V_C = 0$, soit $-\dfrac{1}{2}mV_B^2 = -f \cdot BC$, d'où :
$$f = \frac{mV_B^2}{2BC} = \frac{0{,}1 \times 30}{2 \times 2} = 0{,}75\ \text{N}$$

**3.1.** Le corps quitte la piste lorsque R = 0, ce qui donne $3\cos\alpha - 2 = 0 \Rightarrow \cos\alpha = \dfrac{2}{3}$, soit $\alpha \approx 48°$.

**3.2.** Les caractéristiques de $\vec{V_0}$ :
- le sens : le sens du mouvement ;
- la direction : tangente à la trajectoire, telle que $(\vec{V_0}, \vec{Cx}) = \alpha \approx 48°$ (dirigée vers le bas) ;
- l'intensité : $V_0 = \sqrt{2gR(1 - \cos\alpha)} = \sqrt{2 \times 10 \times 1{,}5 \times \dfrac{1}{3}} \approx 3{,}2\ \text{m/s}$.

**4.1.** Le corps est soumis à son poids seulement : $\vec{P} = m\vec{a} \Rightarrow \vec{a} = \vec{g}$ (1).
- En projetant suivant Cx : $a_x = 0 \Rightarrow x = V_{0x}t + x_0$ ; à t = 0, $x_0 = R\sin\alpha$ et $V_{0x} = V_0\cos\alpha$, d'où $x = V_0\cos\alpha \cdot t + R\sin\alpha$.
- En projetant suivant Cy : $a_y = -g \Rightarrow y = -\dfrac{1}{2}gt^2 + V_{0y}t + y_0$ ; à t = 0, $y_0 = -R(1 - \cos\alpha)$ et $V_{0y} = -V_0\sin\alpha$, d'où $y = -\dfrac{1}{2}gt^2 - V_0\sin\alpha \cdot t - R(1 - \cos\alpha)$.

Application numérique : $x = 2{,}11t + 1{,}12$ (2) et $y = -5t^2 - 2{,}36t - 0{,}5$ (3) (x, y en m ; t en s).

L'équation de la trajectoire : de (2), $t = \dfrac{x - 1{,}12}{2{,}11}$ ; dans (3) on trouve $y \approx -1{,}125x^2 + 1{,}40x - 0{,}66$.

Lorsque le corps arrive au sol au point P de coordonnées $(x_P ; y_P = -R = -1{,}5\ \text{m})$ (niveau de O'), la résolution de $-5t^2 - 2{,}36t - 0{,}5 = -1{,}5$ donne la durée de chute $t_P \approx 0{,}27\ \text{s}$, d'où $x_P = 2{,}11 \times 0{,}27 + 1{,}12 \approx 1{,}69\ \text{m}$.

**4.2.** En choisissant l'origine des énergies potentielles à la surface de la Terre (niveau de O'), la conservation de l'énergie mécanique entre le point de départ de la piste CD et le sol donne :
$$\frac{1}{2}mV_P^2 = \frac{1}{2}mV_0^2 + mgR\cos\alpha \Rightarrow V_P = \sqrt{V_0^2 + 2gR\cos\alpha} = \sqrt{10 + 20} \approx 5{,}5\ \text{m/s}$$
""", CIN, "fichier", chapitres=[MCU], note="Le fichier arrondit V0 à 3,2 m/s avant les calculs et trouve x = 2,14t + 1,1 ; y = -5t² - 2,5t - 0,5 ; y = -1,1x² + 1,3x - 0,6 et xD = 1,68 m ; avec V0 = racine(10) m/s on obtient les valeurs ci-dessus (durée de chute 0,27 s inchangée). Le fichier écrit « P sin α - R » puis R = mg cos α - mV²/R ; la projection donne P cos α - R. Le point d'arrivée au sol est noté P pour ne pas le confondre avec le point D de la piste ; l'énoncé ne donne pas le niveau du sol, pris comme dans le fichier au niveau de O'. Les questions sans numéro de l'énoncé sont rattachées à 2.1 (force f) comme dans le fichier.")

_add("bac-c-2002-sc-pc-ex4", r"""
**Exercice 4**

Un solénoïde de longueur l, formé de N spires et d'inductance L.

L'axe du solénoïde est perpendiculaire au méridien magnétique,

**1.** Traversé par un courant d'intensité I, une aiguille aimantée d'axe confondu avec celui du solénoïde dévie d'un angle α =45°. Quelle est l'intensité du courant circulant dans le solénoïde et quel est l'angle de déviation de l'aiguille si on inverse le sens du courant,

On donne: l=0,5m ; N=1000spires $B0 = 2.10^{-5}T$ ; $\mu_0 = 4\pi.10^{-7}$ S.I

*Figure : solénoïde entre les bornes A et B, courant i(t) de A vers B, tension u(t) fléchée de B vers A*

**2.** L'inductance de ce solénoïde est L=20mH et sa résistance est négligeable. Il est traversé par un courant d'intensité i variable en fonction du temps selon le graphe; de la figure2.

*Figure : Fig 2 — i(t) en A en fonction de t(ms) en dents de scie : montée linéaire de 0 à 2 A entre 0 et 40 ms, descente jusqu'à 0 à 60 ms, montée jusqu'à 2 A à 100 ms, descente jusqu'à 0 à 120 ms*

**2.1.** Donner l'expression de i(t) en fonction du temps dans l'intervalle [0, 60ms]

**2.2.** Faites un schéma du solénoïde en précisant le branchement d'un oscillographe qui permet de visualiser, la tension entre ces bornes.

**2.3.** Donner les valeurs de la tension dans l'intervalle de temps [0,60ms].

**2.4.** Représenter l'écran de l'oscillographe sur lequel faites apparaître les variations de la tension en fonction du temps. On prendra comme échelle: 10ms/div et 1V/div

""", r"""
**1.** Calcul de l'intensité qui traverse la bobine : l'aiguille s'oriente suivant $\vec{B} = \vec{B_s} + \vec{B_H}$, avec $\vec{B_s}$ (champ du solénoïde) perpendiculaire à $\vec{B_H}$ (composante horizontale du champ terrestre $B_0$).
$$\tan\alpha = \frac{B_s}{B_H} \quad ; \quad B_s = \mu_0nI = \mu_0\frac{N}{\ell}I \Rightarrow \mu_0\frac{N}{\ell}I = B_H\tan\alpha \Rightarrow I = \frac{B_H\ell\tan\alpha}{\mu_0N}$$
Application numérique : $I = \dfrac{2 \times 10^{-5} \times 0{,}5 \times 1}{4\pi \times 10^{-7} \times 1000} \approx 7{,}96 \times 10^{-3}\ \text{A}$.

Si on change le sens du courant, l'aiguille dévie dans le sens opposé avec un angle de 45°.

**2.1.** L'expression de i(t) :
- dans l'intervalle [0 ; 40 ms] : i(t) = at + b ; à t = 0, i = 0 donc b = 0 ; à $t = 40 \times 10^{-3}\ \text{s}$, i = 2 A, soit a = 50, donc i = 50t ;
- dans l'intervalle [40 ms ; 60 ms] : i(t) = a't + b' ; à $t = 40 \times 10^{-3}\ \text{s}$, i = 2 A, soit $2 = 40 \times 10^{-3}a' + b'$ ; à $t = 60 \times 10^{-3}\ \text{s}$, i = 0, soit $0 = 60 \times 10^{-3}a' + b'$ ; donc b' = 6 et a' = −100, et i(t) = −100t + 6 (i en A, t en s).

**2.2.** Schéma : le solénoïde (bornes A et B) est alimenté par le générateur G en série avec un conducteur ohmique ; la voie 1 de l'oscillographe est reliée aux bornes du solénoïde (tension $u_{AB}$), la masse étant commune ; la voie 2, aux bornes du conducteur ohmique, permet de visualiser i(t).

**2.3.** La résistance du solénoïde est négligeable : $u_{AB} = L\dfrac{di}{dt}$.
- Lorsque $t \in [0 ; 40\ \text{ms}]$ : $u_{AB} = 50L = 50 \times 20 \times 10^{-3} = 1\ \text{V}$ ;
- lorsque $t \in [40 ; 60\ \text{ms}]$ : $u_{AB} = -100L = -2\ \text{V}$.

**2.4.** Sur l'écran (10 ms/div ; 1 V/div), on observe une tension en créneaux : un segment horizontal à +1 division (1 V) sur 4 divisions (0 à 40 ms), puis un segment horizontal à −2 divisions (−2 V) sur 2 divisions (40 à 60 ms), et ainsi de suite.
""", IND, "fichier", note="Le schéma et l'écran de l'oscillographe sont décrits en mots.")

_add("bac-c-2002-sc-pc-ex5", r"""
Exercices 5

**1.** A la haute altitude l'azote $^{14}_{7}N$ se transforme en $^{14}_{6}C$ sous l'effet de bombardement par des neutrons. Ecrire l'équation nucléaire de cette réaction nucléaire.

[?] carbone 14 est 5600 années.

Les plantes vivantes assimilent le dioxyde de carbone provenant de $^{14}C$ ou de $^{13}C$ .

La proportion des deux isotopes est la même dans l'atmosphère et dans les végétaux.

Quand une plante meurt, le processus d'assimilation s'arrête et la teneur en $^{14}C$ dans la plante, diminue. Un échantillon de bois préhistorique donne 197 désintégrations/min. Un échantillon de même masse du bois récent donne 1350 désintégrations/min. Tracer la courbe représentant le nombre d'intégrations par minute du bois actuel en fonction du temps dans l'intervalle de temps [0;20000ans]. En déduire l'âge du bois préhistorique,

4.En fait la période du carbone 14 est 5.590 années. Déterminer par le calcul l'âge du bois préhistorique

""", r"""
*L'énoncé de cet exercice est tronqué dans la source : les questions 2 et 3 n'y figurent qu'en partie (« [?] carbone 14 est 5600 années »). Les réponses ci-dessous suivent la numérotation du corrigé officiel.*

**1.** $^{14}_{7}N + ^{1}_{0}n \rightarrow ^{14}_{6}C + ^{1}_{1}H$

**2.** Le carbone 14 est radioactif $\beta^-$ : $^{14}_{6}C \rightarrow ^{0}_{-1}e + ^{14}_{7}N$.

**3.** La période du carbone 14 : T = 5600 années, donc $\lambda = \dfrac{\ln 2}{T} \approx 1{,}24 \times 10^{-4}\ \text{an}^{-1}$.

L'activité du bois actuel décroît selon $A = A_0e^{-\lambda t}$ avec $A_0 = 1350\ \text{dés/min}$ :

| t (années) | 0 | 5600 | 11200 | 16800 | 20000 |
|---|---|---|---|---|---|
| A (dés/min) | 1350 | 675 | 337 | 169 | 114 |

Graphiquement, l'activité 197 dés/min correspond à l'âge du bois préhistorique t ≈ 15 400 années.

**4.** Soit $A_0 = 1350\ \text{dés/min}$ l'activité du bois actuel (celle du bois préhistorique à sa mort) et $A = 197\ \text{dés/min}$ celle du bois préhistorique aujourd'hui :
$$A = A_0e^{-\lambda t} \Rightarrow t = \frac{1}{\lambda}\ln\frac{A_0}{A} = \frac{T}{\ln 2}\ln\frac{A_0}{A}$$
Avec T = 5590 années : $t = \dfrac{5590}{\ln 2}\ln\dfrac{1350}{197} \approx 15\,522\ \text{années}$.
""", NUC, "fichier", note="Énoncé tronqué dans la source et dans le recueil : questions 2 et 3 incomplètes. Le fichier écrit 674 dés/min à t = 5600 ans et 168 à 16 800 ans ; 1350/2 = 675 et 1350/8 = 168,75 ; à 20 000 ans le fichier écrit 113, le calcul donne 113,6 ≈ 114. Le raisonnement de la question 4 est rédigé directement à partir de A = A0 e^(-λt).")

CHECKS = {
    "bac-c-2002-sn-pc-ex1": [
        "close(6*10**-2 - 2*Rational(156, 100)*10**-3/(10**-2*24), Rational(47, 1000)) and abs(N(6*10**-2 - 2*Rational(365, 100)*10**-3/(10**-2*24)) - 3*10**-2) < 0.0005 and abs(N(6*10**-2 - 2*Rational(556, 100)*10**-3/(10**-2*24)) - Rational(14, 1000)) < 0.0005 and abs(N(6*10**-2 - 2*Rational(274, 100)*10**-3/(10**-2*24)) - Rational(37, 1000)) < 0.0005",
    ],
    "bac-c-2002-sn-pc-ex2": [
        "close(-log(Rational(1, 10), 10), 1) and abs(N(14 + log(Rational(32, 1000), 10)) - Rational(125, 10)) < 0.01 and close(2*Rational(1, 10)/(Rational(32, 1000)), Rational(25, 4)) and close(116/(1 + Rational(25, 4)), 16)",
        "abs(N(Rational(1, 10)*16/116) - Rational(138, 100)*10**-2) < 10**-4 and abs(N(10**(-Rational(32, 10)) + Rational(1, 10)*16/116) - Rational(144, 100)*10**-2) < 10**-4 and abs(N(Rational(32, 1000)*100/116 - 10**(-Rational(32, 10)) - Rational(1, 10)*16/116) - Rational(132, 100)*10**-2) < 10**-4",
    ],
    "bac-c-2002-sn-pc-ex3": [
        "close(sqrt(Rational(125, 10)/Rational(32, 100)), Rational(625, 100)) and abs(N(Rational(315, 10000)/Rational(625, 100)) - 5*10**-3) < 10**-4 and close(50*Rational(8, 10)*Rational(5, 100)*5*10**-3*Rational(625, 100), Rational(625, 10000)) and abs(N(2*pi/Rational(625, 100)) - 1) < 0.01",
    ],
    "bac-c-2002-sn-pc-ex4": [
        "abs(N(3*Rational(16, 10)*10**-19*2*10**5/(2*27*Rational(167, 100)*10**-27*(4*10**5)**2)) - Rational(665, 100)) < 0.01 and abs(N(sqrt(Rational(5, 100)/Rational(665, 100))) - Rational(87, 1000)) < 0.001 and abs(N(sqrt((4*10**5)**2 + 2*3*Rational(16, 10)*10**-19*2*10**5*Rational(1, 10)/(27*Rational(167, 100)*10**-27))) - Rational(76, 10)*10**5) < 10**4",
        "abs(N(27*Rational(167, 100)*10**-27*4*10**5/(3*Rational(16, 10)*10**-19*Rational(4, 10))) - Rational(94, 1000)) < 0.001 and abs(N(sqrt(Rational(939375, 10**7)**2 - (Rational(5, 100) - Rational(939375, 10**7))**2)) - Rational(83, 1000)) < 0.001",
    ],
    "bac-c-2002-sn-pc-ex5": [
        "close(18/Rational(72, 10), Rational(25, 10)) and close(24/Rational(64, 10), Rational(375, 100)) and close(18/Rational(375, 100), Rational(48, 10)) and close(24/5, Rational(48, 10)) and close(24/10**-2, 2400)",
        "abs(N(sqrt(Rational(375, 100)**2 - Rational(25, 10)**2)/(100*pi)) - Rational(89, 10)*10**-3) < 10**-4 and abs(N(1/(2400*100*pi)) - Rational(133, 100)*10**-6) < 10**-8 and abs(N(atan(sqrt(Rational(375, 100)**2 - Rational(25, 10)**2)/Rational(25, 10))*180/pi) - 48) < 0.5",
        "abs(N(1/(2*pi*sqrt(sqrt(Rational(375, 100)**2 - Rational(25, 10)**2)/(100*pi)/(2400*100*pi)))) - 1465) < 2 and abs(N(24/Rational(73, 10)) - Rational(33, 10)) < 0.02 and abs(N(2*pi*Rational(89, 10)*10**-3*1465/Rational(73, 10)) - Rational(112, 10)) < 0.1 and abs(N(1465/Rational(112, 10)) - 131) < 1",
    ],
    "bac-c-2002-sc-pc-ex1": [
        "abs(N(log(Rational(10, 50), 10)) + Rational(7, 10)) < 0.005 and abs(N(log(Rational(10, 30), 10)) + Rational(5, 10)) < 0.03 and close((Rational(45, 10) - Rational(41, 10))/(Rational(7, 10) - Rational(3, 10)), 1)",
    ],
    "bac-c-2002-sc-pc-ex2": [
        "close((88 - 32)/14, 4) and close(4*12 + 8 + 32, 88)",
    ],
    "bac-c-2002-sc-pc-ex3": [
        "abs(N(sqrt(2*10*Rational(15, 10))) - Rational(55, 10)) < 0.05 and close(Rational(1, 10)*30/(2*2), Rational(75, 100)) and abs(N(acos(Rational(2, 3))*180/pi) - 48) < 0.5 and abs(N(sqrt(2*10*Rational(15, 10)/3)) - Rational(32, 10)) < 0.05",
        "abs(N(sqrt(10)*Rational(2, 3)) - Rational(211, 100)) < 0.005 and abs(N(Rational(15, 10)*sqrt(5)/3) - Rational(112, 100)) < 0.005 and abs(N(sqrt(10)*sqrt(5)/3) - Rational(236, 100)) < 0.005 and abs(N((-sqrt(10)*sqrt(5)/3 + sqrt(10*5/9 + 20))/10) - Rational(27, 100)) < 0.005",
        "abs(N(Rational(15, 10)*sqrt(5)/3 + sqrt(10)*Rational(2, 3)*(-sqrt(10)*sqrt(5)/3 + sqrt(10*5/9 + 20))/10) - Rational(169, 100)) < 0.005 and close(sqrt(10 + 2*10*Rational(15, 10)*Rational(2, 3)), sqrt(30))",
    ],
    "bac-c-2002-sc-pc-ex4": [
        "abs(N(2*10**-5*Rational(5, 10)*1/(4*pi*10**-7*1000)) - Rational(796, 100)*10**-3) < 10**-5 and close(2/(40*10**-3), 50) and close(-100*40*10**-3 + 6, 2) and close(-100*60*10**-3 + 6, 0) and close(50*20*10**-3, 1) and close(-100*20*10**-3, -2)",
    ],
    "bac-c-2002-sc-pc-ex5": [
        "abs(N(log(2)/5600) - Rational(124, 100)*10**-4) < 10**-6 and close(1350/2, 675) and abs(N(1350*2**(-Rational(20000, 5600))) - 114) < 0.5 and abs(N(5590/log(2)*log(Rational(1350, 197))) - 15522) < 2",
    ],
}
