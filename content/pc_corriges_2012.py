"""Physique-chimie — corrigés des épreuves de 2012 dont l'énoncé est vérifié
dans content/pc_sujets (le corrigé remplace alors le renvoi « tombé au bac »).

Énoncés : repris tels quels de content/pc_sujets/PC_<série>_2012_<session>.md
(vérifiés contre le PDF du sujet).

Corrigés, selon le fichier PC_<série>_2012_<session>_corrige.pdf servi par le site :
- fichier sans restriction d'usage : corrigé transcrit (``source="fichier"``) ;
  une partie absente est rédigée et marquée « *Complément BacUp (non officiel).* » ;
- fichier dont l'auteur interdit la modification ou l'usage commercial, ou pas de
  fichier : corrigé rédigé par BacUp selon les habitudes des correcteurs
  mauritaniens (``source="bacup"``, marqué « *Corrigé BacUp (non officiel).* ») ;
  le fichier ne sert qu'à vérifier les résultats, ses écarts vont dans ``note``.
Chaque application numérique est refaite dans CHECKS (fin de fichier).

Chargement (après simulation) :
    python scripts/load_enonces.py pc_corriges_2012 --apply
    python scripts/load_corrections.py pc_corriges_2012 --apply
"""

from pc_chapitres import AB, CIN, IND, LAP  # noqa: E402,F401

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


# ═══════════════════════════════ D 2012 — session normale ═════════════════════
# Fichier PC_D_2012_sn_corrige.pdf : « Solution » des Annales 2005-2014 de l'IPN,
# sans mention de restriction → corrigés transcrits.

_add("bac-d-2012-sn-pc-ex1", r"""
**Exercice 1**

Lors de l'introduction de 0,02mol de magnésium dans 0,5L d'acide chlorhydrique à $θ_1$ = 30°C, il se produit la réaction : $Mg + 2H_3O^+ \rightarrow Mg^{2+} + H_2 + 2H_2O$

1.Des mesures ont permis de tracer la courbe C de la figure ci-contre, qui représente la variation de la concentration des ions $Mg^{2+}$ formés.

*Figure : courbes C, C1 et C2, $[Mg^{2+}]$ ($10^{-2}$ mol/L) en fonction de t(min), de 0 à 6 min, avec une tangente*

*D'après la figure :* $[Mg^{2+}]$ en $10^{-2}\ \text{mol/L}$, $t$ en min ; la courbe C passe par environ $0{,}5$ à $0{,}5\ \text{min}$ et $2{,}5$ à $4\ \text{min}$, et tend vers $3$ ; sa tangente à $t = 2\ \text{min}$ passe par les points A ($0$ ; $1$) et B ($4\ \text{min}$ ; $3$) ; la courbe $C_2$ monte beaucoup plus vite et la courbe $C_1$ plus lentement que C, vers le même palier $3 \times 10^{-2}\ \text{mol/L}$ (lecture approchée).

**1.1.** Définir la vitesse moyenne de formation des ions $Mg^2$ ; la calculer entre les instants $t_1$ = 0,5min et $t_2$=4min.

**1.2.** Définir la vitesse instantanée de formation des ions $Mg^{2+}$ ; la calculer à la date t=2min et en déduire la vitesse de disparition des ions hydronium.

**1.3.** A partir de la courbe déterminer la concentration finale des ions $Mg^{2+}$ réactif en excès.

**1.4.** En déduire la concentration initiale de l'acide chlorhydrique.

**1.5.** Déterminer à la date t=4min les concentrations restantes de magnésium $[Mg]_r$ et d'ions hydronium $[H_3O^+]_r$

2.On recommence l'expérience dans deux autres conditions expérimentales :

-En diminuant la température qui dévient $θ_2$=2O°C

-En utilisant un catalyseur approprié à la température $θ_3$= $θ_1$=3O°C.

On trouve les courbes $C_1$ et $C_2$ ; attribuer à chaque expérience la courbe correspondante.
""", r"""
**1.1.** $v_m = \dfrac{\Delta[Mg^{2+}]}{\Delta t}$ : elle est égale à la valeur du coefficient directeur de la sécante à la courbe aux instants considérés.
$$v_m = \frac{(2{,}5 - 0{,}5) \times 10^{-2}}{4 - 0{,}5} = 5{,}7 \times 10^{-3}\ \text{mol.L}^{-1}.\text{min}^{-1}$$

**1.2.** $v = \dfrac{d[Mg^{2+}]}{dt}$ : elle est égale à la valeur du coefficient directeur de la tangente à la courbe à l'instant considéré. Avec A ($0$ ; $1 \times 10^{-2}$) et B ($4$ ; $3 \times 10^{-2}$) :
$$v = \frac{(3 - 1) \times 10^{-2}}{4 - 0} = 5 \times 10^{-3}\ \text{mol.L}^{-1}.\text{min}^{-1}$$
D'après l'équation bilan : $v(Mg^{2+}) = \dfrac{v(H_3O^+)}{2} \Rightarrow v(H_3O^+) = 2v(Mg^{2+}) = 10^{-2}\ \text{mol.L}^{-1}.\text{min}^{-1}$.

**1.3.** $[Mg^{2+}]_\infty = 3 \times 10^{-2}\ \text{mol/L}$. Or $[Mg]_0 = \dfrac{n_0(Mg)}{V} = \dfrac{0{,}02}{0{,}5} = 4 \times 10^{-2}\ \text{mol/L} > 3 \times 10^{-2}\ \text{mol/L}$ : Mg est le réactif en excès et $H_3O^+$ est le réactif limitant.

**1.4.** $\dfrac{[H_3O^+]_0}{2} = \dfrac{[Mg^{2+}]_\infty}{1} \Rightarrow [H_3O^+]_0 = 2[Mg^{2+}]_\infty = 6 \times 10^{-2}\ \text{mol/L}$

**1.5.** $[Mg]_r = [Mg]_0 - [Mg]_d$ or $[Mg]_d = [Mg^{2+}]$ et à $t = 4\ \text{min}$, $[Mg^{2+}] = 2{,}5 \times 10^{-2}\ \text{mol/L}$ : $[Mg]_r = 4 \times 10^{-2} - 2{,}5 \times 10^{-2} = 1{,}5 \times 10^{-2}\ \text{mol/L}$.

$[H_3O^+]_r = [H_3O^+]_0 - [H_3O^+]_d$ or $[H_3O^+]_d = 2[Mg^{2+}] = 5 \times 10^{-2}\ \text{mol/L}$ à $t = 4\ \text{min}$ : $[H_3O^+]_r = 6 \times 10^{-2} - 5 \times 10^{-2} = 10^{-2}\ \text{mol/L}$.

**2.** $\theta_2 = 20\ °C$ (réaction plus lente) $\rightarrow C_1$ ; $\theta_3 = \theta_1 = 30\ °C$ avec catalyseur (réaction plus rapide) $\rightarrow C_2$.
""", CIN, "fichier", note="Le fichier divise par 0,4 L dans [Mg]0 (le volume est 0,5 L) ; le résultat 4.10^-2 mol/L est le bon.")

_add("bac-d-2012-sn-pc-ex2", r"""
**Exercice 2**

Les courbes représentant pH = f(V) ont été obtenues en mesurant le pH au cours de l'addition progressive d'un volume V d'une solution d'acide chlorhydrique de concentration C= 0,01 $moLL^{-1}$:

- à 10 mL d'une solution aqueuse d'une base notée $B_1$; courbe (1)

- à 10 mL d'une solution aqueuse d'une base notée $B_2$; courbe (2)

*Figure : courbes (1) et (2), pH en fonction de $V_A$(mL) de 0 à 15, points d'équivalence $E_1$ et $E_2$*

*D'après la figure :* courbe (1) : $pH = 12$ à $V_A = 0$, saut vertical à $V_A = 8\ \text{mL}$ avec $E_1$ à $pH = 7$ ; courbe (2) : $pH \approx 10{,}6$ à $V_A = 0$, $pH \approx 9{,}2$ à $V_A = 5\ \text{mL}$, saut à $V_A = 10\ \text{mL}$ avec $E_2$ vers $pH = 6$ (lecture approchée).

**1.1.** Qu'appelle-t-on une base forte ? Une base faible?

**1.2.** A partir de l'observation des deux courbes, montrer que l'une des bases est forte et que l'autre est faible. Les identifier, sans calcul, en précisant les raisons de votre choix.

**2.1.** Déterminer à partir des courbes le volume de la solution d'acide chlorhydrique ajouté au point d'équivalence pour chaque cas.

**2.2.** Calculer les concentrations initiales $C_1$ et $C_2$ des deux solutions basiques $B_1$ et $B_2$.

**2.3.** Justifier, pourquoi, au point d'équivalence $E_2$ le pH n'est pas égal à 7.

**3.** Dans le cas de la solution de base faible:

**3.1.** Déterminer le pKa du couple acide-base correspondant à partir de la courbe.

**3.2.** Quelles propriétés particulières possèdent le mélange à la demi-équivalence
""", r"""
**1.1.** Une base forte est une espèce chimique qui réagit totalement avec l'eau en donnant $OH^-$. Une base faible est une espèce qui ne réagit pas totalement avec l'eau en donnant $OH^-$.

**1.2.**
- La courbe (1) correspond au dosage d'une base forte par un acide fort, car elle présente un seul point d'inflexion à l'équivalence et $pH_E = 7$ : $B_1$ est la base forte.
- La courbe (2) correspond au dosage d'une base faible par un acide fort, car elle présente deux points d'inflexion, l'un à la demi-équivalence et l'autre à l'équivalence, et $pH_E < 7$ : $B_2$ est la base faible.

**2.1.** Pour la courbe (1), $V_{aE1} = 8\ \text{cm}^3$ ; pour la courbe (2), $V_{aE2} = 10\ \text{cm}^3$.

**2.2.** À l'équivalence :
- pour $B_1$ : $CV_{aE1} = C_1V_1 \Rightarrow C_1 = \dfrac{CV_{aE1}}{V_1} = \dfrac{0{,}01 \times 8}{10} = 8 \times 10^{-3}\ \text{mol/L}$ ;
- pour $B_2$ : $CV_{aE2} = C_2V_2 \Rightarrow C_2 = \dfrac{CV_{aE2}}{V_2} = \dfrac{0{,}01 \times 10}{10} = 10^{-2}\ \text{mol/L}$.

**2.3.** Au point d'équivalence $E_2$, $pH_E < 7$, car il s'agit du dosage d'une base faible par un acide fort : la solution contient alors l'acide conjugué de la base faible.

**3.1.** Graphiquement (pH à la demi-équivalence, $V_A = 5\ \text{mL}$), $pK_a \approx 9{,}2$.

**3.2.** Les propriétés du mélange à la demi-équivalence sont celles d'une solution tampon : le pH varie peu après ajout modéré de $H_3O^+$, après ajout modéré de $OH^-$ ou après dilution.
""", AB, "fichier")

_add("bac-d-2012-sn-pc-ex3", r"""
**Exercice 3**

On suppose que les frottements sont négligeables.

Une piste est formée deux parties rectilignes :

-AB horizontale

- BO incliné d'un angle α=60° par rapport à la verticale et de longueur L=3,6m.

**1.** Un solide sponctuel de masse m est lancé du point A avec une vitesse initiale $\vec{V_A}$.

**1.1.** Déterminer la nature du mouvement du solide ssur AB.

**1.2.** Etudier le mouvement dessur la partie BO et donner l'expression de son accélération.

**1.3.** Calculer la valeur minimale que doit avoir $V_A$ pour que la vitesse de S s'annule en O.

**2.** Le solide S arrive en O avec une vitesse $\vec{V_0}$ de module $V_o$=8m/s. Calculer $V_A$.

**3.** Arrivé en O, le solide quitte le plan incliné avec la vitesse $\vec{V_0}$

*Figure : piste AB horizontale, plan incliné BO, repère $(O,\vec{i},\vec{j})$, sol à la hauteur h sous AB, point d'impact I*

**3.1.** Représenter le vecteur $\vec{V_0}$ puis établir dans le repère $(o,\vec{i},\vec{j})$ l'équation de la trajectoire de S Conclure.

**3.2.** Le solide S touche le sol au point I, sachant que le plan AB se trouve à une hauteur h=1,2m du Sol.

Déterminer les coordonnées du point I dans le repère $(o,\vec{i},\vec{j})$.

**3.3.** Quelle est la durée de cette chute.

**3.4.** Déterminer les coordonnées du point soù la vitesse du solide est horizontale.
""", r"""
**1.1.** $\sum \vec{F}_{app} = m\vec{a} \Rightarrow \vec{P} + \vec{R} = m\vec{a}$ (1). Projection sur AB : $a = 0$, le mouvement est rectiligne uniforme.

**1.2.** $\sum \vec{F}_{app} = m\vec{a} \Rightarrow \vec{P} + \vec{R} = m\vec{a}$ (1). Projection sur BO (orienté de B vers O) : $-mg\cos\alpha = ma \Rightarrow a = -g\cos\alpha$.

A.N. : $a = -10 \times 0{,}5 = -5\ \text{m/s}^2$ : le mouvement est rectiligne uniformément retardé.

**1.3.** $v_O^2 - v_B^2 = 2aL$ avec $v_B = v_A$ ; pour $v_O = 0$ : $-v_A^2 = 2aL \Rightarrow v_A = \sqrt{-2aL} = \sqrt{-2 \times (-5) \times 3{,}6} = 6\ \text{m/s}$.

**2.** $v_A = \sqrt{v_O^2 - 2aL} = \sqrt{8^2 - 2 \times (-5) \times 3{,}6} = 10\ \text{m/s}$.

**3.1.** $\vec{V}_0$ est dirigé suivant BO, vers le haut, et fait l'angle $\alpha = 60°$ avec la verticale : $V_{0x} = V_0\sin\alpha = 4\sqrt{3} \approx 6{,}93\ \text{m/s}$ et $V_{0y} = V_0\cos\alpha = 4\ \text{m/s}$.

$\sum \vec{F}_{app} = m\vec{a} \Rightarrow \vec{P} = m\vec{a}$ (1).
- Projection sur $Ox$ : $0 = ma_x \Rightarrow a_x = 0$ (MRU), d'équation $x = V_{0x}t = 6{,}93\,t$ (2) ;
- projection sur $Oy$ : $-mg = ma_y \Rightarrow a_y = -g$ (MRUV), d'équation $y = -\dfrac{1}{2}gt^2 + V_{0y}t = -5t^2 + 4t$ (3).

De (2), $t = \dfrac{x}{V_{0x}}$, dans (3) :
$$y = -\frac{g}{2V_0^2\sin^2\alpha}x^2 + \frac{x}{\tan\alpha} = -0{,}104\,x^2 + 0{,}577\,x$$
La trajectoire est un arc de parabole.

**3.2.** $I(x_I\ ;\ y_I)$ avec $y_I = -L\cos\alpha - h = -3{,}6 \times 0{,}5 - 1{,}2 = -3\ \text{m}$.

$-5t_I^2 + 4t_I = -3 \Rightarrow 5t_I^2 - 4t_I - 3 = 0 \Rightarrow t_I = \dfrac{4 + \sqrt{76}}{10} = 1{,}27\ \text{s}$, d'où $x_I = 6{,}93 \times 1{,}27 = 8{,}81\ \text{m}$ : $I(8{,}81\ \text{m}\ ;\ -3\ \text{m})$.

**3.3.** La durée de la chute est $t_I = 1{,}27\ \text{s}$.

**3.4.** La vitesse est horizontale quand $V_y = -gt + 4 = 0 \Rightarrow t_S = 0{,}4\ \text{s}$, d'où $x_S = 6{,}93 \times 0{,}4 = 2{,}77\ \text{m}$ et $y_S = -5 \times 0{,}4^2 + 4 \times 0{,}4 = 0{,}8\ \text{m}$ : $S(2{,}77\ \text{m}\ ;\ 0{,}8\ \text{m})$.
""", CIN, "fichier", note="Écart corrigé en 3 : le fichier arrondit V0x à 7 m/s puis 4/7 à 0,6, d'où I(9,25 ; −3), t = 1,32 s et S(3 ; 0,9) ; avec V0x = 4√3 ≈ 6,93 m/s on trouve I(8,81 ; −3), t = 1,27 s et S(2,77 ; 0,8).")

_add("bac-d-2012-sn-pc-ex4", r"""
**Exercice 4**

Deux rails rectilignes et verticaux AB et CD très longues sont branchés aux bornes d'un générateur de force électromotrice E=5V. Une tige de cuivre homogène et de section constante de masse m=20g munie de deux crochets s'adapte sur les rails. La tige de longueur ℓ=10Cm , peut glisser sans frottement en restant perpendiculaire aux rails. Le contact électrique avec les rails est toujours assuré. Le circuit ainsi constitué est placé dans un champ magnétique $\vec{B}$ uniforme horizontal d'intensité B=0,4T qui est perpendiculaire au plan des rails comme le montre la figure 1 .Le phénomène d'induction est négligé.

*Figure : Fig1, rails verticaux AB et CD, générateur G entre A et C, tige MN, champ $\vec{B}$ sortant*

**1.** Préciser le sens du courant qui traverse la tige et calculer son intensité si la résistance totale du circuit est r=2Ω.

**2.** Déterminer les caractéristiques de la force électromagnétique qui s'exerce sur la tige.

**3.** Montrer que dans ces conditions la tige ne peut pas être en équilibre.

**4.** On inverse le sens du courant dans la tige sans changer les autres paramètres et on l'abandonne sans vitesse initiale.

**4.1.** Déterminer la nature du mouvement de la tige.

**4.2.** Calculer l'angle α dont il faut incliner les rails par rapport à l'horizontale pour que la tige soit en équilibre si le vecteur champ magnétique reste perpendiculaire aux rails comme le montre la figure2.

*Figure : Fig2, rails inclinés de α, générateur G, tige MN, champ $\vec{B}$*

**5.** Dans celte question le phénomène d'induction n'est plus négligé.

On conserve le circuit précédemment incliné et on remplace le générateur par un fil conducteur sans changer la valeur de la résistance totale du circuit. La tige est abandonnée sans vitesse pour se déplacer de A vers B tout en restant perpendiculaire aux rails.

**5.1.** Déterminer l'expression de la f.e.m induite en fonction de B, ℓ et V à un instant t quelconque.

**5.2.** Déterminer l'expression de l'intensité du courant induit et préciser son sens
""", r"""
**1.** Le courant sort de la borne positive du générateur et traverse la tige ; son sens se lit sur le schéma (de M vers N dans le corrigé). Intensité : $I = \dfrac{E}{r} = \dfrac{5}{2} = 2{,}5\ \text{A}$.

**2.** Caractéristiques de $\vec{F}$ :
- origine : milieu de MN ;
- direction : verticale ;
- sens : dirigé vers le bas (règle de la main droite, $\vec{B}$ sortant) ;
- norme : $F = IlB = 2{,}5 \times 0{,}1 \times 0{,}4 = 0{,}1\ \text{N}$.

**3.** Les forces responsables du mouvement de la tige, $\vec{P}$ et $\vec{F}$, agissent dans le même sens (vers le bas) : l'équilibre n'est pas réalisé ($\sum \vec{F}_{app} \neq \vec{0}$).

**4.1.** Dans ce cas, $\vec{F}$ et $\vec{P}$ sont opposés et $P = mg = 0{,}2\ \text{N} > F$ : le mouvement de la tige est rectiligne uniformément accéléré, dirigé vers le bas, d'accélération $a = \dfrac{P - F}{m} = \dfrac{0{,}2 - 0{,}1}{0{,}02} = 5\ \text{m/s}^2$.

**4.2.** $\sum \vec{F}_{app} = \vec{0} \Rightarrow \vec{P} + \vec{R} + \vec{F} = \vec{0}$ (1). Projection sur l'axe $x'x$ parallèle aux rails : $-mg\sin\alpha + F = 0$, donc
$$\sin\alpha = \frac{F}{mg} = \frac{0{,}1}{0{,}2} = 0{,}5 \Rightarrow \alpha = 30°$$

**5.1.** $e = -\dfrac{d\varphi}{dt}$ et $\varphi = BS\cos(\vec{B}, \vec{n})$ avec $(\vec{B}, \vec{n}) = 0$, d'où $\varphi = BS$ ; $e = -B\dfrac{dS}{dt}$ et $S = S_0 + l\,x$, donc $e = -Blv$.

**5.2.** $i = \dfrac{e}{r} = -\dfrac{Blv}{r}$, avec $i < 0$ : le courant circule dans le sens contraire du sens choisi (voir le schéma).
""", LAP, "fichier", chapitres=[IND], note="Les sens du courant, dessinés sur les schémas du fichier, sont décrits en mots ; l'accélération en 4.1 est calculée.")


CHECKS = {
    "bac-d-2012-sn-pc-ex1": [
        "abs(N((Rational(25, 10) - Rational(5, 10))*10**-2/Rational(35, 10)) - Rational(57, 10)*10**-3) < 10**-4",
        "close((3 - 1)*10**-2/4, 5*10**-3) and close(Rational(2, 100)/Rational(5, 10), 4*10**-2)",
        "close(4*10**-2 - Rational(25, 10)*10**-2, Rational(15, 10)*10**-2) and close(6*10**-2 - 5*10**-2, 10**-2)",
    ],
    "bac-d-2012-sn-pc-ex2": [
        "close(Rational(1, 100)*8/10, 8*10**-3) and close(Rational(1, 100)*10/10, 10**-2)",
    ],
    "bac-d-2012-sn-pc-ex3": [
        "close(sqrt(-2*(-5)*Rational(36, 10)), 6) and close(sqrt(64 - 2*(-5)*Rational(36, 10)), 10)",
        "abs(N((4 + sqrt(76))/10) - Rational(127, 100)) < 0.005",
        "abs(N(4*sqrt(3)*(4 + sqrt(76))/10) - Rational(881, 100)) < 0.01",
        "abs(N(4*sqrt(3)*Rational(4, 10)) - Rational(277, 100)) < 0.005 and close(-5*Rational(16, 100) + Rational(16, 10), Rational(8, 10))",
    ],
    "bac-d-2012-sn-pc-ex4": [
        "close(Rational(5, 2), Rational(25, 10)) and close(Rational(25, 10)*Rational(1, 10)*Rational(4, 10), Rational(1, 10))",
        "close((Rational(2, 10) - Rational(1, 10))/Rational(2, 100), 5) and close(asin(Rational(1, 2)), pi/6)",
    ],
}
