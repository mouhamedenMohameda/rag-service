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

from pc_chapitres import AB, CH, CIN, GRAV, IND, LAP, MCU, ORG, OSC, RLC  # noqa: E402,F401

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
""", CH, "fichier", chapitres=[MCU], note="Écart corrigé en 3 : le fichier arrondit V0x à 7 m/s puis 4/7 à 0,6, d'où I(9,25 ; −3), t = 1,32 s et S(3 ; 0,9) ; avec V0x = 4√3 ≈ 6,93 m/s on trouve I(8,81 ; −3), t = 1,27 s et S(2,77 ; 0,8).")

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


# ═══════════════════════════════ D 2012 — session complémentaire ═══════════════
# Fichier PC_D_2012_sc_corrige.pdf : « Solution » des Annales 2005-2014 de l'IPN,
# sans mention de restriction → corrigés transcrits.

_add("bac-d-2012-sc-pc-ex1", r"""
**Exercice 1**

Donner le nom de chacun des alcools suivants :

| a | b | c | d |
|---|---|---|---|
| $CH_3-C(CH_3)_2-CH(OH)-CH_3$ | $CH_3-CH_2-C(CH_3)(OH)-CH_3$ | $CH_3-CH(CH_3)-CH_2-CH_2OH$ | $CH_3-C(CH_3)_2-CH_2-OH$ |

**2.1.** Donner la formule semi-développée d'un alcool isomère de chaîne de a.

**2.2.** Donner la formule semi-développée d'un alcool isomère de position de a.

3.L'une des molécules précédentes est chirale. Préciser la quelle et représenter ses deux énantiomères.

4.Le Préparateur a versé les alcools a, b et c chacun dans un flacon qu'il a oublié d'étiqueter (mettre des étiquettes).

Pour identifier l'alcool contenu dans chaque flacon il les marque par les lettres A, B et C. Puis il réalise l'oxydation ménagée d'un échantillon de 1mL de chaque flacon en le mélangeant avec une solution acidifiée de permanganate de potassium $KM_nO_4$

Les produits des réactions réalisées donnent les résultats suivants des tests avec le DNPH et le réactif de Schiff.

| Test | A | B | C |
|---|---|---|---|
| DNPH | - | + | + |
| Réactif de Schiff | - | + | - |

**4.1.** identifier (avec explication) les alcools dans chacun des flacons A,B et c.

**4.2.** Ecrire la formule semi-développée du produit de l'oxydation ménagée (si elle a lieu) de chacun des alcools a, b et c en donnant le nom de sa fonction.
""", r"""
**1.**
- a : 3,3-diméthylbutan-2-ol ;
- b : 2-méthylbutan-2-ol ;
- c : 3-méthylbutan-1-ol ;
- d : 2,2-diméthylpropan-1-ol.

**2.1.** Isomère de chaîne de a : $CH_3-CH(CH_3)-COH(CH_3)-CH_3$, 2,3-diméthylbutan-2-ol.

**2.2.** Isomère de position de a : $CH_3-C(CH_3)_2-CH_2-CH_2OH$, 3,3-diméthylbutan-1-ol.

**3.** La molécule a est chirale : son carbone n° 2 est asymétrique (il porte $H$, $OH$, $CH_3$ et $C(CH_3)_3$). Ses deux énantiomères sont les deux dispositions de ces quatre groupes dans l'espace, images l'une de l'autre dans un miroir et non superposables.

**4.1.**
- A est un alcool tertiaire, car il ne s'oxyde pas (tests négatifs) : A contient b.
- B est un alcool primaire, car le produit de son oxydation donne un test positif au réactif de Schiff (aldéhyde) : B contient c.
- C est un alcool secondaire, car le produit de son oxydation réagit avec la DNPH mais pas avec le réactif de Schiff (cétone) : C contient a.

**4.2.**
- b (alcool tertiaire) : pas d'oxydation ménagée.
- c : $CH_3-CH(CH_3)-CH_2-CHO$, 3-méthylbutanal (fonction aldéhyde).
- a : $CH_3-C(CH_3)_2-CO-CH_3$, 3,3-diméthylbutan-2-one (fonction cétone).
""", ORG, "fichier", note="Les énantiomères, dessinés en perspective dans le fichier, sont décrits en mots.")

_add("bac-d-2012-sc-pc-ex2", r"""
**Exercice 2**

Les solutions aqueuses étudiées sont à la température 25°C.

On introduit 7,4g d'un acide carboxylique dans l'eau pour obtenir un 1litre de solution. On place dans un bêcher 20mL de la solution d'acide préparée que l'on dose par une solution d'hydroxyde de sodium de concentration molaire CB=0,lmol/L. On obtient la courbe $PH = f(V_B)$.

*Figure : courbe pH en fonction de $V_B$(mL) de 0 à 30, pH de 2 à 13, saut vers 20 mL*

*D'après la courbe :* $pH = 3$ pour $V_B = 0$ ; $pH \approx 4$ pour $V_B = 2\ \text{mL}$ ; $pH \approx 4{,}9$ pour $V_B = 10\ \text{mL}$ ; saut de pH à $V_B = 20\ \text{mL}$, de $6{,}5$ à $11{,}5$ environ ; palier final vers $12{,}4$ (lecture approchée).

**1.** De la courbe, déterminer à l'équivalence le volume $V_E$ de soude versé et le pH correspondant.

**2.** Déduire:

**2.1.** Une valeur approchée de la concentration initiale $C_A$ de la solution d'acide.

**2.2.** La masse molaire, la formule chimique et le nom de l'acide.

**2.3.** Lorsque le volume de soude versé est égal à 2mL, calculer la concentration des divers espèces présentes dans le bêcher

Données : C : 12g/mol ; H:lg/mol ; O:16g/mol.
""", r"""
**1.** $V_E = 20\ \text{mL}$ ; le pH correspondant (milieu du saut) vaut environ $9$.

**2.1.** À l'équivalence : $C_aV_a = C_BV_E \Rightarrow C_a = \dfrac{C_BV_E}{V_a} = \dfrac{0{,}1 \times 20}{20} = 0{,}1\ \text{mol/L}$

**2.2.** $C_a = \dfrac{m_a}{M_aV_S} \Rightarrow M_a = \dfrac{m_a}{C_aV_S} = \dfrac{7{,}4}{0{,}1 \times 1} = 74\ \text{g/mol}$ ; or la formule générale de l'acide est $C_nH_{2n}O_2$, donc $12n + 2n + 32 = 74 \Rightarrow n = 3$, d'où la formule brute $C_3H_6O_2$ : $CH_3-CH_2-COOH$, acide propanoïque.

**2.3.** $V_b = 2\ \text{mL}$ et $pH = 4$ (lecture graphique). Espèces chimiques : $H_3O^+$, $OH^-$, $Na^+$, $C_2H_5COO^-$, $C_2H_5COOH$.
- $[H_3O^+] = 10^{-4}\ \text{mol/L}$ ; $[OH^-] = 10^{-10}\ \text{mol/L}$ ; $[Na^+] = \dfrac{C_BV_b}{V_S} = \dfrac{0{,}1 \times 2}{22} = 9{,}1 \times 10^{-3}\ \text{mol/L}$.
- Électroneutralité : $[C_2H_5COO^-] = [Na^+] + [H_3O^+] \Rightarrow [C_2H_5COO^-] = 9{,}2 \times 10^{-3}\ \text{mol/L}$.
- Conservation de la matière : $\dfrac{C_aV_a}{V_S} = [C_2H_5COO^-] + [C_2H_5COOH]$, d'où $[C_2H_5COOH] = \dfrac{0{,}1 \times 20}{22} - 9{,}2 \times 10^{-3} = 8{,}2 \times 10^{-2}\ \text{mol/L}$.
""", AB, "fichier", chapitres=[ORG], note="Le fichier ne donne pas le pH à l'équivalence ; valeur lue sur la courbe (complément).")

_add("bac-d-2012-sc-pc-ex3", r"""
**Exercice 3**

La formule de l'attraction universelle entre deux corps s'écrit : $F = \dfrac{GM_1M_2}{d^2}$ où G est une constante valant $6,67.10^{-11}$ S.I et d la distance entre les centres d'inerties de deux corps dont les masses sont $M_1$ et $M_2$.

**1.1.** Exprimer l'accélérations de la pesanteur $g_0$ au niveau du sol en fonction de G du rayon R de la terre et de la masse M de la terre.

**1.2.** sachant que R=6400Km, calculer M si $g_0 = 9,8m.s^{-2}$.

**2.** Exprimer en fonction de $g_0$, R et h, l'accélération g de la pesanteur à une altitude h quelconque.

**3.** Un satellite artificiel de la terre évolue à très haute altitude, où l'accélération g de la pesanteur a pour expression celle trouvée à la question 2 en décrivant une circonférence concentrique a la terre.

**3.1.** Déterminer la nature du mouvement du satellite.

**3.2.** Exprimer sa vitesse en fonction de $g_0$, R et h.

**3.3.** Quelle est cette vitesse si h=36000Km ?Quelle est alors la durée d'une révolution ?L'exprimer, en minutes et en heures. Si le satellite tourne dans le plan de l'équateur et dans le même sens de rotation que la terre ; conclure ?
""", r"""
**1.1.** $F = P \Rightarrow \dfrac{GMm}{d^2} = mg \Rightarrow g = \dfrac{GM}{d^2}$ ; au sol $h = 0$, $d = R$, d'où $g_0 = \dfrac{GM}{R^2}$.

**1.2.** $M = \dfrac{g_0R^2}{G} = \dfrac{9{,}8 \times (6400 \times 10^3)^2}{6{,}67 \times 10^{-11}} = 6 \times 10^{24}\ \text{kg}$

**2.** $\dfrac{g}{g_0} = \dfrac{R^2}{(R + h)^2} \Rightarrow g = g_0\dfrac{R^2}{(R + h)^2}$

**3.1.** $\sum \vec{F}_{app} = m\vec{a} \Rightarrow \vec{F} = m\vec{a}$ (1).
- Projection sur la tangente : $0 = ma_t \Rightarrow a_t = 0$, donc $v = cste$ (mouvement uniforme).
- Projection sur la normale : $F = ma_n \Rightarrow \dfrac{GMm_s}{r^2} = \dfrac{m_sv^2}{r}$, et $r = R + h = cste$ (mouvement circulaire).

En conclusion, le mouvement est circulaire uniforme.

**3.2.** $v = \sqrt{\dfrac{GM}{R + h}}$ or $GM = g_0R^2 \Rightarrow v = R\sqrt{\dfrac{g_0}{R + h}}$

**3.3.** $v = 6400 \times 10^3\sqrt{\dfrac{9{,}8}{(6400 + 36000) \times 10^3}} = 3{,}08 \times 10^3\ \text{m/s}$

$T = \dfrac{2\pi(R + h)}{v} = \dfrac{2\pi \times 42400 \times 10^3}{3{,}08 \times 10^3} = 8{,}66 \times 10^4\ \text{s} = 1443\ \text{min} \approx 24\ \text{h}$

Le satellite tourne dans le plan de l'équateur, dans le même sens que la Terre et avec la même période : il est géostationnaire (il paraît immobile pour un observateur terrestre).
""", GRAV, "fichier", note="Le fichier écrit (6400 + 3600).10^3 et T = 8,84.10^4 s ; avec h = 36 000 km on trouve T = 8,66.10^4 s = 1443 min ≈ 24 h (même conclusion).")

_add("bac-d-2012-sc-pc-ex4", r"""
**Exercice 4**

On place un élément chimique inconnu X dans une chambre d'ionisation. Elle produit des ions $X^{n+}$ qui sont introduits avec une vitesse nulle en P1(voir la figure).La masse des ions est notée m et on donne $e = 1,6.10^{-19} C$

*Figure : chambre d'ionisation, chambre d'accélération entre P1 et P2, trou B, trajectoire demi-circulaire de B à C*

**1.** Entre $P_1$ et $P_2$ on applique une différence de potentiel U =Up1p2

Exprimer la vitesse $V_B$ des ions au trou B de la plaque $P_2$ en fonction de n, e, m et $U_{p1p2}$.

**2.** En B se trouve une ouverture très petite, les ions pénètrent avec une vitesse horizontale dans une région où règne un champ magnétique perpendiculaire au plan de la figure. Les particules sont détectées au point C.

**2.1.** Indiquer le sens du champ magnétique.

**2.2.** Déterminer la nature du mouvement dans le champ magnétique.

**2.3.** Quelle est la vitesse en C?

3.Exprimer la distance BC en fonction de m, n, e, Up1p2 et B (où B est la norme du champ magnétique).

4.On sait que X est : soit l'isotope de masse atomique 59 du nickel qui conduit à l'ion $Ni^{2+}$, soit de l'aluminium (isotope de masse atomique 27) qui conduit à $Al^{3+}$, soit de l'argent (isotope demasse atomique 108) qui conduit à $Ag^+$.

Calculer numériquement les distances BC correspondant à chacun des trois ions.

On donne : $B = 1T$, $Up_1p_2 = 1000V$ et $mp = 1,67.10^{-27} Kg$

5.On trouve approximativement BC=27,4mm. Quel est l'élément X ?
""", r"""
**1.** Théorème de l'énergie cinétique entre $P_1$ et B : $\dfrac{1}{2}mv_B^2 = qU$ et $q = ne \Rightarrow v_B = \sqrt{\dfrac{2neU}{m}}$

**2.1.** La force magnétique en B doit être dirigée vers le centre de la trajectoire (vers le bas sur la figure) ; pour une charge positive, la règle de la main droite donne $\vec{B}$ sortant du plan de la figure ($\odot$).

**2.2.** $\sum \vec{F}_{app} = m\vec{a} \Rightarrow \vec{F}_m = m\vec{a}$ (1).
- Projection sur la tangente : $0 = ma_t \Rightarrow a_t = 0$, donc $v = cste$ (mouvement uniforme).
- Projection sur la normale : $F_m = \dfrac{mv_B^2}{r} \Rightarrow qv_BB = \dfrac{mv_B^2}{r}$, donc $r = \dfrac{mv_B}{qB} = cste$ (mouvement circulaire).

En conclusion, le mouvement est circulaire uniforme.

**2.3.** $v_C = v_B$ (mouvement uniforme).

**3.** $BC = 2r = \dfrac{2m}{qB}\sqrt{\dfrac{2qU}{m}} = \dfrac{1}{B}\sqrt{\dfrac{8mU}{ne}}$

**4.** Avec $m = A\,m_p$ :
- pour $Ni^{2+}$ : $BC = \dfrac{1}{1}\sqrt{\dfrac{8 \times 59 \times 1{,}67 \times 10^{-27} \times 1000}{2 \times 1{,}6 \times 10^{-19}}} = 49{,}6\ \text{mm}$ ;
- pour $Al^{3+}$ : $BC = \dfrac{1}{1}\sqrt{\dfrac{8 \times 27 \times 1{,}67 \times 10^{-27} \times 1000}{3 \times 1{,}6 \times 10^{-19}}} = 27{,}4\ \text{mm}$ ;
- pour $Ag^+$ : $BC = \dfrac{1}{1}\sqrt{\dfrac{8 \times 108 \times 1{,}67 \times 10^{-27} \times 1000}{1 \times 1{,}6 \times 10^{-19}}} = 94{,}9\ \text{mm}$.

**5.** L'élément X est l'aluminium Al.
""", MCU, "fichier", chapitres=[LAP], note="Le sens de B, dessiné sur le schéma du fichier, est justifié en mots.")


# ═══════════════════════════════ C 2012 — session normale ═════════════════════
# Recueil IPN « Corrigé des sujets du baccalauréat 7e C 2002-2012 »
# (PC_C_recueil_2002-2012_corrige.pdf, p. 163-170), sans restriction d'usage →
# corrigés transcrits ; parties absentes complétées par BacUp, erreurs notées.

_add("bac-c-2012-sn-pc-ex1", r"""
**Exercice 1**

Lors de l'introduction de 0,02mol de magnésium dans 0,5L d'acide chlorhydrique à $θ_1 = 30°C$, il se produit la réaction :

$Mg + 2H_3O^+$ [?] $Mg^{2+} + H_2 + 2H_2O$

**1.** Des mesures ont permis de tracer la courbe C de la figure ci-contre, qui représente la variation de la concentration des ions $Mg^{2+}$ formés.

*Figure : courbes C, C1 et C2, $[Mg^{2+}]$ ($10^{-2}$ mol/L) en fonction de t(min), de 0 à 6 min, avec une tangente*

*D'après la courbe C :* elle tend vers $[Mg^{2+}] = 3 \times 10^{-2}\ \text{mol/L}$ ; la tangente tracée au point d'abscisse $t = 2\ \text{min}$ passe par les points ($0$ ; $10^{-2}\ \text{mol/L}$) et ($4\ \text{min}$ ; $3 \times 10^{-2}\ \text{mol/L}$) (lectures du corrigé). La courbe $C_2$ monte plus vite que C, la courbe $C_1$ moins vite.

• Définir la vitesse instantanée de formation des ions $Mg^{2+}$ ; la calculer à la date t=2min et en déduire la vitesse de disparition des ions hydronium.

• A partir de la courbe déterminer la concentration finale des ions $Mg^{2+}$ et montrer que le magnésium est le réactif en excès.

• En déduire la concentration initiale de l'acide chlorhydrique.

• On recommence l'expérience dans deux autres conditions expérimentales :

• En diminuant la température qui dévient $θ_2 = 20°C$

• En utilisant un catalyseur approprié à la température $θ_3 = θ_1 = 30°C$.

On trouve les courbes $C_1$ et $C_2$ ; attribuer à chaque expérience la courbe correspondante.

""", r"""
**1.1.** $V = \dfrac{d[Mg^{2+}]}{dt}$ : elle correspond à la valeur de la pente de la tangente à la courbe au point considéré.

Soit $A(0 ;\ 10^{-2})$ et $B(4 ;\ 3 \times 10^{-2})$ deux points de la tangente en $t = 2\ \text{min}$ : $V = \dfrac{3 \times 10^{-2} - 10^{-2}}{4 - 0} = 5 \times 10^{-3}\ \text{mol.L}^{-1}.\text{min}^{-1}$.

*Complément BacUp (non officiel).* D'après l'équation, il disparaît deux ions $H_3O^+$ pour un ion $Mg^{2+}$ formé : $V_d(H_3O^+) = 2V = 10^{-2}\ \text{mol.L}^{-1}.\text{min}^{-1}$.

**1.2.** $[Mg^{2+}]_\infty = 3 \times 10^{-2}\ \text{mol/L}$.

Si Mg était le réactif limitant : $\dfrac{[Mg]_0}{1} = \dfrac{[Mg^{2+}]_\infty}{1}$ ; or $[Mg]_0 = \dfrac{0{,}02}{0{,}5} = 4 \times 10^{-2}\ \text{mol/L}$, donc $[Mg]_0 \neq [Mg^{2+}]_\infty$ : Mg est le réactif en excès.

**1.3.** Le réactif limitant est donc $H_3O^+$ : $\dfrac{[H_3O^+]_0}{2} = \dfrac{[Mg^{2+}]_\infty}{1} \Rightarrow [H_3O^+]_0 = 2[Mg^{2+}]_\infty = 6 \times 10^{-2}\ \text{mol/L}$.

**2.** $\theta_2 = 20\ °\text{C} \rightarrow C_1$ (la réaction est plus lente) ; $\theta_3$ (avec catalyseur) $\rightarrow C_2$ (la réaction est plus rapide). Les deux courbes tendent vers la même limite.
""", CIN, "fichier")

_add("bac-c-2012-sn-pc-ex2", r"""
**Exercice 2**

Soit un corps A de formule brute $C_4H_8O$. On réalise les trois réactions suivantes :

• A donne un précipité jaune avec la 2,4- dinitrophénylhydrazine.

• A donne un dépôt d'argent avec le nitrate d'argent ammoniacal.

• Par oxydation avec une solution de permanganate de potassium en milieu acide, il se forme l'acide 2-méthyl-propanoïque.

• Quels renseignements déduisez-vous de chacun de ces tests ?

• Déduire des renseignements précédents la formule semi-développée de A. Donner son nom. (0,5pt)

• Quel est l'alcool B dont l'oxydation ménagée fournit A ? Nommer B.

• La déshydratation de B donne un alcène C. Ecrire l'équation bilan de la réaction et nommer le produit C.

• L'hydratation de C en présence d'acide phosphorique donne essentiellement un composé D. Ecrire l'équation bilan et nommer D.

""", r"""
**1.** Renseignements tirés des tests :
- a) test à la DNPH positif : A est un aldéhyde ou une cétone ;
- b) dépôt d'argent avec le nitrate d'argent ammoniacal : A est un aldéhyde ;
- c) l'oxydation donne l'acide 2-méthylpropanoïque : A est un aldéhyde, de même chaîne carbonée ramifiée.

**2.** A : $CH_3-CH(CH_3)-CHO$, 2-méthylpropanal.

**3.** B : $CH_3-CH(CH_3)-CH_2OH$, 2-méthylpropan-1-ol.

**4.** $CH_3-CH(CH_3)-CH_2OH \xrightarrow{-H_2O} CH_3-C(CH_3)=CH_2$ : C est le méthylpropène.

**5.** $CH_3-C(CH_3)=CH_2 + H_2O \rightarrow CH_3-COH(CH_3)-CH_3$ : D est le 2-méthylpropan-2-ol (produit majoritaire).
""", ORG, "fichier")

_add("bac-c-2012-sn-pc-ex3", r"""
**Exercice 3 (4pt)**

On considère le système ci-contre constitué d'un solide S de masse m accroché à l'extrémité inferieure d'un ressort R vertical à spire non jointives, de masse négligeable et de raideur K dont l'extrémité supérieure est fixe. Soit $Δ\ell$ l'allongement du ressort à l'équilibre. On écarte le solide S de sa position d'équilibre vers le bas d'une distance $x_0$ et on l'abandonne sans vitesse à un instant pris comme origine des instants.

*Figure : solide S suspendu au ressort, axe x vers le bas*

**1.** On prend comme origine des énergies potentielles de pesanteur le plan horizontal passant par la position d'équilibre et comme origine des énergies potentielles élastiques la position du ressort lorsqu'il n'est ni allongé ni comprimé.

• Etablir l'expression de l'énergie mécanique E du système {solide+ressort+terre} en fonction de x, V, $Δ\ell$, m et K.

• Montrer que cette énergie est constante et l'exprimer en fonction de K, $x_0$ et $Δ\ell$.

• Déduire la nature du mouvement.

**2.** Un dispositif approprié permet de tracer la courbe représentative de l'énergie cinétique en fonction de $x^2$ comme l'indique le graphe.

*Figure : droite décroissante $E_C$ ($10^{-2}$ J) en fonction de $x^2$ ($10^{-3} m^2$) ; d'après le corrigé, elle coupe l'axe des ordonnées en $E_C = 0{,}5\ \text{J}$ et l'axe des abscisses en $x^2 = 10 \times 10^{-3}\ \text{m}^2$*

**2.1.** Trouver l'expression de l'énergie cinétique en fonction de K, x et $x_0$.

**2.2.** Déterminer graphiquement l'équation $E_C=f(x^2)$.

**2.3.** Par identification des deux expressions précédentes, déterminer les valeurs de K et de $x_0$.

**2.4.** Calculer les valeurs de l'allongement $Δ\ell$ et de la masse m si l'énergie mécanique vaut 1joule. (1pt)

""", r"""
**1.1.** $E = E_c + E_{pe} + E_{pp} = \dfrac{1}{2}mV^2 + \dfrac{1}{2}K(\Delta\ell + x)^2 - mgx$ ; avec la condition d'équilibre $mg = K\Delta\ell$ :
$$E = \frac{1}{2}mV^2 + \frac{1}{2}Kx^2 + \frac{1}{2}K\Delta\ell^2$$

**1.2.** Les frottements étant négligés, $\Delta E = 0 \Rightarrow E = cte = E_0$. À $t = 0$, $x = x_0$ et $V = 0$ : $E = \dfrac{1}{2}Kx_0^2 + \dfrac{1}{2}K\Delta\ell^2$.

**1.3.** $\dfrac{dE}{dt} = 0 \Rightarrow a + \dfrac{K}{m}x = 0$ : le mouvement est rectiligne sinusoïdal.

**2.1.** $E_c = \dfrac{1}{2}mV^2$ ; $V^2 = \omega^2(x_0^2 - x^2)$ et $\omega^2 = \dfrac{K}{m}$, donc $E_c = -\dfrac{1}{2}Kx^2 + \dfrac{1}{2}Kx_0^2$.

**2.2.** $E_c = ax^2 + b$ avec $a = \dfrac{0 - 5 \times 10^{-1}}{10 \times 10^{-3} - 0} = -50$ et $b = 0{,}5$ : $E_c = -50x^2 + 0{,}5$.

**2.3.** Par identification : $-50 = -\dfrac{1}{2}K \Rightarrow K = 100\ \text{N/m}$ ; $0{,}5 = 50x_0^2 \Rightarrow x_0 = 0{,}1\ \text{m}$.

**2.4.** $E = \dfrac{1}{2}K(x_0^2 + \Delta\ell^2) \Rightarrow \Delta\ell = \sqrt{\dfrac{2E}{K} - x_0^2} = 0{,}1\ \text{m}$.

À l'équilibre : $mg = K\Delta\ell \Rightarrow m = \dfrac{K\Delta\ell}{g} = 1\ \text{kg}$ (avec $g = 10\ \text{m/s}^2$).
""", OSC, "fichier")

_add("bac-c-2012-sn-pc-ex4", r"""
**Exercice 4**

**1.** Une bobine S de résistance r, d'auto-inductance L et de diamètre 2cm, comprend 1000 spires. Elle est branchée aux bornes d'un générateur de f.e.m E=20Vet de résistance intérieure négligeable (voir fig1).

*Figure : Fig1, générateur E, interrupteur K, bobine (L, r), courant i*

On ferme l'interrupteur K à l'instant t=0 et on enregistre à l'oscillographe la représentation graphique i=f(t) (fig2).

*Figure : fig2, i(A) en fonction de t(s), croissance jusqu'à 2 A, palier à partir de 0,2 s*

Cette courbe présente une tangente à l'instant t=0 dont la valeur du coefficient directeur est 40 dans les unités S.I.

**1.1.** A l'aide de la représentation graphique, préciser comment varie qualitativement la f.e.m d'auto-induction e.

**1.2.** Donner l'équation différentielle donnant i(t).

**1.3.** Déterminer, à l'instant de la fermeture, lorsque l'intensité est encore pratiquement nulle, la valeur de la f.e.m d'auto-induction e. En déduire l'auto-inductance L de la bobine.

**3.** Dans le cas où t>0,2s.

**2.1.** Quelle est la valeur de la f.e.m d'auto-induction e ? En déduire la résistance r de la bobine.

**2.2.** Calculer le champ magnétique à l'intérieur de la bobine (solénoïde).

On prendra $π^2 = 10$

**2.3.** A l'intérieur de la bobine S est placé une petite bobine S' comportant 800 spires dont chacune a une section S'=$2cm^2$.Les deux bobines ont le même axe Δ horizontal.

*Figure : bobine S d'axe Δ horizontal, petite bobine S' au centre, axe D vertical*

**2.3.1.** Quelle est la valeur du flux du champ magnétique $\vec{B}$ à l'intérieur de la bobine S'?

**2.3.2.** On fait décroître l'intensité du courant I de I=2A à I=0 en 0,2s selon une fonction affine du temps. Quelle est la f.e.m induite dans S' ? Préciser sur un schéma, le sens de $\vec{B}$, de I et du courant induit i qui traverse S' si on réunit ses deux extrémités.

**2.3.3.** On rétablit dans la bobine S le courant I=2A et on imprime à S'un mouvement de rotation uniforme de vitesse angulaire ω =10rad/s autour de l'axe D vertical passant par son centre. Donner l'expression du flux magnétique à travers S' et celle de la f.e.m d'induction. Calculer la valeur maximale de cette f.e.m.

""", r"""
**1.1.** $e = -L\dfrac{di}{dt}$ ; or $\dfrac{di}{dt}$ diminue (la pente de la courbe décroît), donc e, négative, augmente vers 0.

**1.2.** $E = ri + L\dfrac{di}{dt}$.

**1.3.** $E = ri - e$ ; à la fermeture, l'intensité est encore nulle, donc $e_0 = -E = -20\ \text{V}$.

$e_0 = -L\left(\dfrac{di}{dt}\right)_0 \Rightarrow L = \dfrac{-e_0}{\left(\frac{di}{dt}\right)_0}$, avec $\left(\dfrac{di}{dt}\right)_0 = 40\ \text{A/s}$ : $L = 0{,}5\ \text{H}$.

**3.** Pour $t > 0{,}2\ \text{s}$, l'intensité est constante (questions 2.1 à 2.3 ci-dessous).

**2.1.** Pour $t > 0{,}2\ \text{s}$, $i = 2\ \text{A}$ (constante), donc $\dfrac{di}{dt} = 0 \Rightarrow e = 0$.

$E = ri \Rightarrow r = \dfrac{E}{i} = 10\ \Omega$.

**2.2.** Le flux propre de la bobine : $Li = NBS$ avec $S = \pi\left(\dfrac{d}{2}\right)^2 = \pi \times 10^{-4}\ \text{m}^2$, d'où $B = \dfrac{Li}{NS} = \dfrac{0{,}5 \times 2}{1000 \times \pi \times 10^{-4}} \approx 3{,}2\ \text{T}$.

**2.3.1.** Les deux bobines ayant le même axe, $\varphi = N'BS' = 800 \times 3{,}2 \times 2 \times 10^{-4} \approx 0{,}5\ \text{Wb}$.

**2.3.2.** $e = -\dfrac{d\varphi}{dt}$ avec $\varphi = N'BS'$ et B proportionnel à I : $\dfrac{dB}{dt} = \dfrac{B}{I}\dfrac{dI}{dt}$, avec $\dfrac{dI}{dt} = \dfrac{0 - 2}{0{,}2 - 0} = -10\ \text{A/s}$, d'où
$$e = -N'S'\frac{B}{I}\frac{dI}{dt} = 800 \times 2 \times 10^{-4} \times \frac{3{,}2}{2} \times 10 \approx 2{,}6\ \text{V}$$
Sur le schéma : $\vec{B}$ est dirigé suivant l'axe Δ, dans le sens donné par la règle de la main droite à partir du sens de I ; le courant induit i dans S' crée un champ de même sens que $\vec{B}$, pour s'opposer à sa diminution (loi de Lenz).

**2.3.3.** $\varphi = N'BS'\cos\alpha$ avec $\alpha = \omega t$, donc $\varphi = N'BS'\cos\omega t$ ; $e = -\dfrac{d\varphi}{dt} \Rightarrow e = N'BS'\omega\sin\omega t$.

$\sin\omega t = 1 \Rightarrow e_m = N'\omega BS' = 800 \times 10 \times 3{,}2 \times 2 \times 10^{-4} \approx 5\ \text{V}$.
""", IND, "fichier", chapitres=[LAP], note="Le fichier calcule e en 2.3.2 en passant par une longueur de solénoïde ℓ = µ0NI/B = 7,8.10^-4 m ; on passe directement par dB/dt, même résultat (2,6 V). Le schéma est décrit en mots. Le corrigé numérote « 3. Dans le cas où t > 0,2 s » comme la partie 2 de l'énoncé.")

_add("bac-c-2012-sn-pc-ex5", r"""
**Exercice 5**

On veut étudier la réponse en intensité d'un circuit RLC série soumis à une tension sinusoïdale.

Le circuit électrique comprend, montés en série :

• Un générateur basse fréquence imposant entre ses bornes une tension :$u=U_m\cos(ωt)$.

• Un résistor de résistance R=42 Ω.

• Une bobine d'inductance L=0,4H de résistance r inconnue.

• Un condensateur de capacité C=10 μF. On prendra $π^2 = 10$.

**1.** On veut visualiser sur l'écran d'un oscilloscope : en voie A, la tension u aux bornes du générateur et en voie B, la tension $u_R$ aux bornes du résistor R.

Dessiner le schéma du circuit en plaçant les connexions à réaliser entre le circuit et l'oscilloscope.

**2.** .On observe l'oscillogramme représenté sur la figure. Les réglages des sensibilités verticale et horizontale sont :

Voie A :2V/cm ; Voie B : 500mV/cm ; balayage : 2ms/cm.

*Figure : oscillogramme, courbes A et B sinusoïdales, échelle 1 cm*

*D'après l'oscillogramme et le corrigé :* $U_m = 5{,}6\ \text{V}$ (voie A), $U_{Rm} = 1{,}2\ \text{V}$ (voie B) ; période $T = 2 \times 10^{-2}\ \text{s}$ ; décalage horaire $\Delta t = 2 \times 10^{-3}\ \text{s}$, la courbe B en avance sur la courbe A.

**2.1.** Déterminer $U_m$, ω et la fréquence N de la tension excitatrice.

**2.2.** Mesurer le décalage horaire Δt entre les deux tensions u et $u_R$.

**2.3.** Dire si u est en retard ou en avance sur $u_R$. Justifier.

**2.4.** Donner l'expression de $u_R$ en fonction du temps.

**2.5.** En déduire l'expression de l'intensité instantanée i (t).

**3.** Calculer l'impédance de la portion du circuit extérieure au générateur. En déduire la résistance r de la bobine.

**4.** On augmente progressivement la fréquence de la tension u tout en maintenant constante sa valeur maximale. On observe que le décalage Δt entre u et $u_R$ diminue jusqu'à s'annuler pour une valeur N0 de la fréquence, l'amplitude de la tension $u_R$ est alors maximale.

**4.1.** Comment appelle-t-on le phénomène observé ? Calculer N0.

**4.2.** Calculer la valeur de l'intensité maximale Im quand N=N0.

**5.** Préciser si u est en avance de phase ou en retard de phase ou en phase sur uR pour les cas :

• N=N0

• N<N0

• N>N0

""", r"""
**1.** Schéma : le générateur G, le résistor R, la bobine (L, r) et le condensateur en série ; la masse de l'oscilloscope est au point commun au générateur et au résistor ; la voie A est reliée à l'autre borne du générateur (tension u), la voie B au point commun au résistor et à la bobine (tension $u_R$).

**2.1.** $U_m = 5{,}6\ \text{V}$ ; $T = 2 \times 10^{-2}\ \text{s} \Rightarrow N = 50\ \text{Hz}$ et $\omega = 100\pi\ \text{rad/s}$.

**2.2.** $\Delta t = 2 \times 10^{-3}\ \text{s}$.

**2.3.** $u_R$ est en avance sur u, car le circuit est capacitif ($\dfrac{1}{C\omega} > L\omega$).

**2.4.** $u_R = U_{Rm}\cos(\omega t + \varphi)$ avec $U_{Rm} = 1{,}2\ \text{V}$ et $\varphi = \omega\Delta t \approx 0{,}628\ \text{rad}$ : $u_R = 1{,}2\cos(100\pi t + 0{,}628)$.

**2.5.** $i = \dfrac{u_R}{R} \Rightarrow i \approx 2{,}86 \times 10^{-2}\cos(100\pi t + 0{,}628)$ (en A).

**3.** $Z = \dfrac{U_m}{I_m} = \dfrac{5{,}6}{2{,}86 \times 10^{-2}} \approx 196\ \Omega$ (le fichier, avec $I_m = 2{,}8 \times 10^{-2}\ \text{A}$, trouve $200\ \Omega$).

$Z = \sqrt{(R + r)^2 + \left(L\omega - \dfrac{1}{C\omega}\right)^2} \Rightarrow r = \sqrt{Z^2 - \left(L\omega - \dfrac{1}{C\omega}\right)^2} - R$.

Avec $L\omega - \dfrac{1}{C\omega} \approx 125{,}7 - 318{,}3 = -192{,}6\ \Omega$ et $Z = 200\ \Omega$, on trouve $r \approx 12\ \Omega$.

**4.1.** Le phénomène est appelé résonance d'intensité : $LC\omega_0^2 = 1 \Rightarrow 4\pi^2N_0^2LC = 1$, d'où $N_0 = \dfrac{1}{2\pi\sqrt{LC}} \approx 80\ \text{Hz}$.

**4.2.** À la résonance, $Z = R + r$ : $I_m = \dfrac{U_m}{R + r} = \dfrac{5{,}6}{42 + 12} \approx 0{,}1\ \text{A}$ (intensité efficace $I = \dfrac{I_m}{\sqrt{2}} \approx 0{,}07\ \text{A}$).

**5.**
- $N = N_0$ : u et $u_R$ sont en phase ;
- $N < N_0$ : circuit capacitif, donc u est en retard sur $u_R$ ;
- $N > N_0$ : circuit inductif, donc u est en avance sur $u_R$.
""", RLC, "fichier", note="Les données de l'énoncé sont peu cohérentes : avec Lω − 1/(Cω) ≈ −192,6 Ω, le résultat r dépend fortement de Z (r ≈ 12 Ω pour Z = 200 Ω, et la racine devient presque nulle pour Z = 196 Ω) ; le fichier donne r = 10,8 Ω, que le calcul ne retrouve pas. En 4.2, l'énoncé demande l'intensité maximale ; le fichier donne l'intensité efficace (0,07 A) ; on donne les deux. Le schéma est décrit en mots.")


# ═══════════════════════════════ C 2012 — session complémentaire ══════════════
# Recueil IPN « Corrigé des sujets du baccalauréat 7e C 2002-2012 »
# (PC_C_recueil_2002-2012_corrige.pdf, p. 171-177), sans restriction d'usage →
# corrigés transcrits ; erreurs du fichier corrigées et notées.

_add("bac-c-2012-sc-pc-ex1", r"""
**Exercice 1**

Le 2-méthyl-butanoate d''éthyle est un ester qui se développe dans les pommes lors de leur murissement. A partir de pommes mures, on a pu extraire une certaine quantité de cet ester pur.

**1.** Donner la formule semi développée de cet ester.

**2.** Donner les noms et les formules semi développées de l'ester isomère de cet ester provenant du même alcool.

**3.** Indiquer les noms et les formules semi développées de l'acide carboxylique et de l'alcool nécessaire à la synthèse de cet ester.

**4.** Ecrire l'équation bilan de la réaction de l'hydrolyse de cet ester.

**5.** L'objectif de cette hydrolyse est d'obtenir une quantité importante d'acide carboxylique à partir de l'ester recueilli.

**5.1.** Indiquer une technique permettant d'atteindre cet objectif.

**5.2.** Comment peut-on accroitre la rapidité de la réaction d'hydrolyse ?

""", r"""
**1.** Le 2-méthylbutanoate d'éthyle : $CH_3-CH_2-CH(CH_3)-COO-CH_2-CH_3$.

**2.** Les esters isomères provenant du même alcool (l'éthanol) ont un groupe acyle à 5 carbones de chaîne différente :
- $CH_3-CH_2-CH_2-CH_2-COO-CH_2-CH_3$ : pentanoate d'éthyle ;
- $CH_3-CH(CH_3)-CH_2-COO-CH_2-CH_3$ : 3-méthylbutanoate d'éthyle ;
- $CH_3-C(CH_3)_2-COO-CH_2-CH_3$ : 2,2-diméthylpropanoate d'éthyle.

**3.** Acide : $CH_3-CH_2-CH(CH_3)-COOH$, acide 2-méthylbutanoïque ; alcool : $CH_3-CH_2-OH$, éthanol.

**4.** $CH_3-CH_2-CH(CH_3)-COO-CH_2-CH_3 + H_2O \rightleftharpoons CH_3-CH_2-CH(CH_3)-COOH + CH_3-CH_2-OH$

**5.1.** La technique consiste à éliminer l'alcool qui se forme au cours de la réaction (ou à utiliser un excès d'eau) : l'équilibre est déplacé dans le sens de l'hydrolyse.

**5.2.** L'ajout de quelques gouttes d'un acide fort concentré (catalyseur) augmente la vitesse de la réaction d'hydrolyse ; on peut aussi chauffer le mélange.
""", ORG, "fichier", note="Le fichier écrit en 1, 3 et 4 la chaîne CH3-CH(CH3)-COO… (2-méthylpropanoate) ; le 2-méthylbutanoate a la chaîne CH3-CH2-CH(CH3)-COO… En 2, il oublie le pentanoate d'éthyle. En 4, il écrit l'ion carboxylate au lieu de l'acide. Ces points sont corrigés.")

_add("bac-c-2012-sc-pc-ex2", r"""
**Exercice 2**

Les solutions aqueuses étudiées sont à la température 25°C.

On introduit 7,4g d'un acide carboxylique dans l'eau pour obtenir 1litre de solution. On place dans un bécher 20mL de la solution d'acide préparée que l'on dose par une solution d'hydroxyde de sodium de concentration molaire $C_B$=0,1mol/L. On obtient la courbe $pH=f(V_B)$.

*Figure : courbe pH en fonction de $V_B$(mL) de 0 à 30, pH de 1 à 13, saut vers 20 mL*

*D'après la courbe et le corrigé :* équivalence pour $V_E = 20\ \text{mL}$, avec $pH_E = 8$ ; pour $V_B = 2\ \text{mL}$, $pH = 4$.

**1.** De la courbe, déterminer à l'équivalence le volume $V_E$ de soude versé et le pH correspondant.

**2.** Déduire:

**2.1.** Une valeur approchée de la concentration initiale $C_A$ de la solution d'acide.

**2.2.** La masse molaire, la formule chimique et le nom de l'acide.

**2.3.** Lorsque le volume de soude versé est égal à 2mL, calculer la concentration des diverses espèces présentes dans le bécher.

Données : C :12g/mol ; H:1g/mol ; O:16g/mol.

""", r"""
**1.** À l'équivalence : $V_E = 20\ \text{mL}$ et $pH = 8$.

**2.1.** $C_AV_A = C_BV_{BE} \Rightarrow C_A = \dfrac{C_BV_{BE}}{V_A} = \dfrac{0{,}1 \times 20}{20} = 0{,}1\ \text{mol/L}$.

**2.2.** $n_A = C_AV = 0{,}1 \times 1 = 0{,}1\ \text{mol}$ ; d'autre part $n_A = \dfrac{m}{M} \Rightarrow M = \dfrac{m}{n_A} = \dfrac{7{,}4}{0{,}1} = 74\ \text{g/mol}$.

$M(C_nH_{2n}O_2) = 14n + 32 = 74 \Rightarrow n = \dfrac{74 - 32}{14} = 3$ : l'acide est $CH_3-CH_2-COOH$, acide propanoïque.

**2.3.** Lorsque $V_B = 2\ \text{mL}$, $pH = 4$. Les espèces chimiques : $H_2O$, $H_3O^+$, $OH^-$, $CH_3-CH_2-COOH$, $CH_3-CH_2-COO^-$, $Na^+$.
- $[H_3O^+] = 10^{-4}\ \text{mol/L}$ ; $[OH^-] = 10^{-10}\ \text{mol/L}$ ;
- $[Na^+] = \dfrac{C_BV_B}{V_A + V_B} = \dfrac{0{,}1 \times 2}{22} \approx 9{,}09 \times 10^{-3}\ \text{mol/L}$ ;
- électroneutralité : $[H_3O^+] + [Na^+] = [OH^-] + [CH_3-CH_2-COO^-]$, d'où $[CH_3-CH_2-COO^-] = [H_3O^+] + [Na^+] - [OH^-] \approx 9{,}19 \times 10^{-3}\ \text{mol/L}$ ;
- conservation de la matière : $[CH_3-CH_2-COO^-] + [CH_3-CH_2-COOH] = \dfrac{C_AV_A}{V_A + V_B} \approx 9{,}09 \times 10^{-2}\ \text{mol/L}$, d'où $[CH_3-CH_2-COOH] \approx 8{,}17 \times 10^{-2}\ \text{mol/L}$.
""", AB, "fichier", chapitres=[ORG], note="Le fichier écrit nA = 0,1 × 1 = 1 mol puis divise par 2.10^-3 ; nA = 0,1 mol, d'où M = 74 g/mol (même résultat). La dernière concentration, coupée dans le fichier, est complétée.")

_add("bac-c-2012-sc-pc-ex3", r"""
**Exercice 3**

Un solide S de masse m=0,14kg se déplace sur une piste rectiligne inclinée d'un angle $α = 10°$ par rapport à l'horizontale. Le solide S est lâché sans vitesse initiale du point A d'abscisse $x_A$ définie relativement au repère $(B;\vec{i};\vec{j})$. Arrivé au point O, il s'engage dans un mouvement de chute parabolique où tout type de frottement est négligeable et rencontre le sol au point I tel que la différence d'altitude entre les points O et I est h=1m comme l'indique la fig 1.

Les frottements auxquels est soumis le solide S au cours de son mouvement entre les points A et O sont équivalents à une force $\vec{f}$ d'intensité supposée constante

*Figure : fig1, piste inclinée de α, points A, B, C, D, E, O, vecteur $\vec{i}$, hauteur h=1m au-dessus du sol, point I au sol*

A l'aide d'un dispositif approprié on détermine la vitesse instantanée du solide S lors de son passage par les points B, C, D, E et O d'abscisses respectives 0m ; 0,2m ; 0,4m ; 0,6m ; 0,8m. Ceci permet de tracer le diagramme de la fig 2 correspondant à l'énergie cinétique du solide S en fonction de l'abscisse x.

**1.** En appliquant le théorème de l'énergie cinétique au solide entre la position B et une position quelconque M d'abscisse x par rapport au repère $(B;\vec{i})$, montrer que :

$E_C(x)= mgx\sin α - fx+E_{CB}$

**2.** En utilisant le diagramme de la fig2 déterminer l'intensité de la force de frottement et la valeur de l'abscisse $x_A$ du point A. On donne g=9,8m/s².

*Figure : fig 2, droite $E_C$(J) en fonction de x(m) de -0,2 à 0,8, valeur 0,04 J à x = 0,8 m*

**3.** Montrer que l'énergie mécanique $E_m$ du système {terre+S} est conservée au cours du mouvement de chute parabolique.

**4.** Calculer la valeur de $E_m$ sachant que l'énergie potentielle de pesanteur au sol est nulle.

En déduire la valeur de la vitesse avec laquelle le solide percute le sol en I.

""", r"""
**1.** Théorème de l'énergie cinétique entre B et M : $E_c(x) - E_{cB} = mgh - fx = mgx\sin\alpha - fx$, d'où
$$E_c(x) = x(mg\sin\alpha - f) + E_{cB}$$

**2.** $E_c(x) = ax + b$ avec $a = \dfrac{0{,}04 - 0}{0{,}8 + 0{,}2} = 0{,}04$ et $b = 8 \times 10^{-3}$, donc $E_c(x) = 0{,}04x + 8 \times 10^{-3}$.

Par identification : $0{,}04 = mg\sin\alpha - f \Rightarrow f = mg\sin\alpha - 0{,}04 \approx 0{,}2\ \text{N}$.

Au point A : $E_{cA} = 0$, donc $0 = 0{,}04x_A + 8 \times 10^{-3} \Rightarrow x_A = -0{,}2\ \text{m}$.

**3.** Pendant la chute parabolique, le solide n'est soumis qu'à son poids (frottements négligés), force conservative : $\Delta E_m = 0 \Rightarrow E_m = cte$.

**4.** En O : $E_{cO} = 0{,}04\ \text{J}$ et $E_{pO} = mgh = 0{,}14 \times 9{,}8 \times 1 \approx 1{,}37\ \text{J}$, d'où $E_m = E_{cO} + E_{pO} \approx 1{,}41\ \text{J}$.

$E_{mI} = E_{mO} \Rightarrow E_{cI} + E_{pI} = E_{cO} + E_{pO}$, avec $E_{pI} = 0$ : $V_I = \sqrt{V_O^2 + 2gh}$, où $V_O = \sqrt{\dfrac{2E_{cO}}{m}} = \sqrt{\dfrac{2 \times 0{,}04}{0{,}14}} \approx 0{,}76\ \text{m/s}$.

$V_I = \sqrt{0{,}76^2 + 2 \times 9{,}8 \times 1} \approx 4{,}5\ \text{m/s}$.
""", CH, "fichier", chapitres=[MCU], note="Le fichier donne VI = 1,8 m/s ; avec VO = 0,76 m/s, g = 9,8 m/s² et h = 1 m, VI = √(0,57 + 19,6) ≈ 4,5 m/s. La valeur de Em (1,41 J), non calculée dans le fichier, est complétée.")

_add("bac-c-2012-sc-pc-ex4", r"""
**Exercice 4**

On place un élément chimique inconnu X dans une chambre d'ionisation. Elle produit des ions $X^{n+}$ qui sont introduits avec une vitesse nulle en $P_1$ (voir la figure).

La masse des ions est notée m et on donne $e= 1,6\ 10^{-19}$ C.

*Figure : chambre d'ionisation, chambre d'accélération entre P1 et P2, trou B, trajectoire demi-circulaire de B à C, champ $\vec{B}$ sortant*

**1.** Entre $P_1$ et $P_2$ on applique une différence de potentiel $U =U_{P1P2}$.

Exprimer la vitesse $V_B$ des ions au trou B de la plaque $P_2$ en fonction de n, e, m et $U_{P1P2}$.

2., Les ions pénètrent en B à partir d'une ouverture très petite avec une vitesse horizontale dans une région où règne un champ magnétique perpendiculaire au plan de la figure. Les particules sont détectées au point C.

Déterminer la nature du mouvement dans le champ magnétique.

**3.** Exprimer la distance BC en fonction de m, n, e, $U_{P1P2}$ et B (où B est la norme du champ magnétique). (0,5pt)

**4.** On sait que X est : soit l'isotope de masse atomique 59 du nickel qui conduit à l'ion $Ni^{2+}$, soit de l'aluminium (isotope de masse atomique 27) qui conduit à $Al^{3+}$, soit de l'argent (isotope de masse atomique 108) qui conduit à $Ag^+$.

Calculer numériquement les distances BC correspondant à chacun des trois ions. On donne : B=1 T , $U_{P1P2}$ = 1000 V et $m_p = 1,67\ 10^{-27}$kg

**5.** On trouve approximativement BC=27,4mm. Quel est l'élément X?

""", r"""
**1.** Théorème de l'énergie cinétique entre $P_1$ et B : $\dfrac{1}{2}mV_B^2 = qU = neU \Rightarrow V_B = \sqrt{\dfrac{2neU}{m}}$.

**2.** $\sum \vec{F}_{ex} = m\vec{a} \Rightarrow \vec{F}_m = m\vec{a}$ (poids négligeable).
- Projection sur la tangente : $a_t = 0 \Rightarrow \dfrac{dV}{dt} = 0$ : $V = cte$, mouvement uniforme.
- Projection sur la normale : $F_m = ma_n \Rightarrow qVB = \dfrac{mV^2}{r}$, donc $\dfrac{mV}{neB} = r = cte$ : mouvement circulaire.

Le mouvement est circulaire uniforme.

**3.** $BC = 2r = \dfrac{2mV_B}{neB} = \dfrac{1}{B}\sqrt{\dfrac{8mU}{ne}}$.

**4.** Avec $m = A \cdot m_p$ :
- pour $^{59}Ni^{2+}$ : $BC \approx 0{,}05\ \text{m}$ ;
- pour $^{27}Al^{3+}$ : $BC \approx 0{,}027\ \text{m}$ ;
- pour $^{108}Ag^+$ : $BC \approx 0{,}095\ \text{m}$.

**5.** $BC = 27{,}4\ \text{mm}$ : il s'agit de $^{27}Al^{3+}$ ; l'élément X est l'aluminium.
""", MCU, "fichier", chapitres=[LAP])

_add("bac-c-2012-sc-pc-ex5", r"""
**Exercice 5**

Deux rails parallèles ab et a'b' distants de d = 10cm, inclinés par rapport à l'horizontale d'un angle α =20°. On relie les extrémités des rails aux bornes d'un générateur de f.e.m E=1,4V et de résistance interne r =1,8Ω (voir figure 1).

On branche dans le circuit, et en série avec le générateur un dipôle ohmique de résistance R =0,2Ω . Le circuit est fermé par l'intermédiaire d'une tige MN en cuivre de résistance négligeable et de masse m=20g pouvant glisser sans frottement sur les rails. L'ensemble est plongé dans un champ magnétique uniforme de vecteur $\vec{B}$ vertical.

*Figure : fig1, rails inclinés ab et a'b', tige MN, générateur E, résistor R*

**1.** Faites l'inventaire des forces qui s'exercent sur la tige.

**2.** Déterminer le sens et la valeur du vecteur $\vec{B}$ pour que la tige reste en équilibre.

**3.** On enlève le générateur et on ferme de nouveau le circuit (voir fig 2).

On ramène la tige à la positon aa' puis on l'abandonne sans vitesse initiale, elle parcourt une distance L avant de pénétrer dans une zone où règne un champ magnétique $\vec{B'} = \vec{B}$ avec une vitesse $V_0 = 2,8m.s^{-1}$.

*Figure : fig2, rails inclinés, tige en aa', résistor R*

**3.1.** Quelle est l'intensité $I_0$ du courant qui apparaît dans le circuit à l'instant t = 0 ?(Instant à partir duquel la tige pénètre dans le champ magnétique $\vec{B'}$), indiquer sur un schéma le sens du courant et donner les caractéristiques de la force électromagnétique qui s'exerce sur la tige à cet instant. (1pt)

**3.2.** Faites l'inventaire des forces qui s'exercent sur la tige à cet instant t = 0 en précisant que $\vec{a}$ et $\vec{v}$ sont de sens contraire.

**3.3.** La vitesse de la tige atteint une valeur limite $V_1$ si la tige continue son mouvement dans le champ magnétique. Trouver l'intensité $F_1$ de la force magnétique,la valeur du courant induit $I_1$ et la valeur de $V_1$. On prendra $g= 10 m.s^{-2}$.

""", r"""
**1.** Les forces qui s'exercent sur la tige : la force de Laplace $\vec{F}$, le poids $\vec{P}$ et la réaction des rails $\vec{R}$.

**2.** $\vec{B}$ est vertical ; la force de Laplace est horizontale. Pour l'équilibre, elle doit être dirigée vers le haut de la pente (vers la gauche sur la figure) ; d'après la règle de la main droite et le sens du courant, $\vec{B}$ est vertical descendant.

À l'équilibre : $\vec{F} + \vec{P} + \vec{R} = \vec{0}$ ; projection suivant x'x (parallèle aux rails) : $mg\sin\alpha - F\cos\alpha = 0 \Rightarrow mg\sin\alpha = IdB\cos\alpha$, d'où
$$B = \frac{mg\tan\alpha}{Id} \quad \text{avec} \quad I = \frac{E}{r + R} = 0{,}7\ \text{A} \ ; \quad B \approx 1\ \text{T}$$

**3.1.** $i_0 = \dfrac{e_0}{R}$ avec $e_0 = -\left(\dfrac{d\varphi}{dt}\right)_{t=0}$, $\varphi = BS\cos\alpha$ et $S = S_0 - dx$, donc $e_0 = BdV_0\cos\alpha$ et
$$i_0 = \frac{BdV_0\cos\alpha}{R} \approx 1{,}3\ \text{A}$$
Le courant induit s'oppose à la cause qui lui donne naissance (loi de Lenz). Caractéristiques de la force $\vec{F}_i$ :
- origine : milieu de la tige ;
- direction : horizontale ;
- sens : vers le haut de la pente (de la droite vers la gauche sur la figure) ;
- intensité : $F_i = i_0dB \approx 0{,}13\ \text{N}$.

**3.2.** $\vec{F}_i + \vec{P} + \vec{R} = m\vec{a}$ ; projection suivant x'x : $-F_i\cos\alpha + mg\sin\alpha = ma \Rightarrow a = -\dfrac{F_i\cos\alpha}{m} + g\sin\alpha \approx -2{,}7\ \text{m/s}^2$ : $\vec{a}$ et $\vec{V}$ sont opposés (mouvement ralenti).

**3.3.** À la vitesse limite, $a = 0 \Rightarrow \dfrac{F_1\cos\alpha}{m} = g\sin\alpha$, donc $F_1 = mg\tan\alpha \approx 7 \times 10^{-2}\ \text{N}$.

$F_1 = i_1dB \Rightarrow i_1 = \dfrac{F_1}{dB} \approx 0{,}7\ \text{A}$.

$i_1 = \dfrac{BdV_1\cos\alpha}{R} \Rightarrow V_1 = \dfrac{i_1R}{Bd\cos\alpha} \approx 1{,}5\ \text{m/s}$.
""", IND, "fichier", chapitres=[LAP], note="Les schémas du fichier (forces, sens du courant) sont décrits en mots.")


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
    "bac-d-2012-sc-pc-ex2": [
        "close(Rational(1, 10)*20/20, Rational(1, 10)) and close(Rational(74, 10)/Rational(1, 10), 74) and close(14*3 + 32, 74)",
        "abs(N(Rational(1, 10)*2/22) - Rational(91, 10)*10**-3) < 10**-4",
        "abs(N(Rational(1, 10)*20/22 - Rational(92, 10)*10**-3) - Rational(82, 10)*10**-2) < 5*10**-4",
    ],
    "bac-d-2012-sc-pc-ex3": [
        "abs(N(Rational(98, 10)*(6400*10**3)**2/(Rational(667, 100)*10**-11)) - 6*10**24) < 3*10**22",
        "abs(N(6400*10**3*sqrt(Rational(98, 10)/(42400*10**3))) - 3080) < 5",
        "abs(N(2*pi*42400*10**3/(6400*10**3*sqrt(Rational(98, 10)/(42400*10**3)))) - 86600) < 100",
    ],
    "bac-d-2012-sc-pc-ex4": [
        "abs(N(sqrt(8*59*Rational(167, 100)*10**-27*1000/(2*Rational(16, 10)*10**-19))) - Rational(496, 10000)) < 10**-4",
        "abs(N(sqrt(8*27*Rational(167, 100)*10**-27*1000/(3*Rational(16, 10)*10**-19))) - Rational(274, 10000)) < 10**-4",
        "abs(N(sqrt(8*108*Rational(167, 100)*10**-27*1000/(Rational(16, 10)*10**-19))) - Rational(949, 10000)) < 10**-4",
    ],
    "bac-c-2012-sn-pc-ex1": [
        "close((3*10**-2 - 10**-2)/4, 5*10**-3) and close(2*5*10**-3, 10**-2) and close(Rational(2, 100)/Rational(1, 2), 4*10**-2) and close(2*3*10**-2, 6*10**-2)",
    ],
    "bac-c-2012-sn-pc-ex3": [
        "close((0 - 5*10**-1)/(10*10**-3), -50) and close(2*50, 100) and close(sqrt(Rational(5, 10)/50), Rational(1, 10)) and close(sqrt(2*1/100 - Rational(1, 100)), Rational(1, 10)) and close(100*Rational(1, 10)/10, 1)",
    ],
    "bac-c-2012-sn-pc-ex4": [
        "close(20/40, Rational(1, 2)) and close(20/2, 10) and abs(N(Rational(1, 2)*2/(1000*pi*10**-4)) - Rational(32, 10)) < 0.02",
        "abs(N(800*Rational(32, 10)*2*10**-4) - Rational(5, 10)) < 0.02 and abs(N(800*2*10**-4*Rational(32, 10)/2*10) - Rational(26, 10)) < 0.05 and abs(N(800*10*Rational(32, 10)*2*10**-4) - 5) < 0.15",
    ],
    "bac-c-2012-sn-pc-ex5": [
        "close(1/(2*10**-2), 50) and abs(N(100*pi*2*10**-3) - Rational(628, 1000)) < 0.001 and abs(N(Rational(12, 10)/42) - Rational(286, 100)*10**-2) < 10**-4 and abs(N(Rational(56, 10)/(Rational(12, 10)/42)) - 196) < 0.5",
        "abs(N(Rational(4, 10)*100*pi - 1/(10**-5*100*pi)) + Rational(1926, 10)) < 0.1 and abs(N(sqrt(200**2 - (Rational(4, 10)*100*pi - 1/(10**-5*100*pi))**2) - 42) - 12) < 0.5",
        "abs(N(1/(2*pi*sqrt(Rational(4, 10)*10**-5))) - 80) < 0.5 and abs(N(Rational(56, 10)/54) - Rational(1, 10)) < 0.005 and abs(N(Rational(56, 10)/(54*sqrt(2))) - Rational(7, 100)) < 0.005",
    ],
    "bac-c-2012-sc-pc-ex2": [
        "close(Rational(1, 10)*20/20, Rational(1, 10)) and close(Rational(74, 10)/Rational(1, 10), 74) and close((74 - 32)/14, 3)",
        "abs(N(Rational(1, 10)*2/22) - Rational(909, 100)*10**-3) < 10**-5 and abs(N(Rational(1, 10)*2/22 + 10**-4 - 10**-10) - Rational(919, 100)*10**-3) < 10**-5 and abs(N(Rational(1, 10)*20/22 - Rational(1, 10)*2/22 - 10**-4) - Rational(817, 100)*10**-2) < 10**-4",
    ],
    "bac-c-2012-sc-pc-ex3": [
        "close((Rational(4, 100) - 0)/(Rational(8, 10) + Rational(2, 10)), Rational(4, 100)) and abs(N(Rational(14, 100)*Rational(98, 10)*sin(pi/18) - Rational(4, 100)) - Rational(2, 10)) < 0.005 and close(-8*10**-3/Rational(4, 100), -Rational(2, 10))",
        "abs(N(sqrt(2*Rational(4, 100)/Rational(14, 100))) - Rational(76, 100)) < 0.005 and abs(N(sqrt(2*Rational(4, 100)/Rational(14, 100) + 2*Rational(98, 10))) - Rational(45, 10)) < 0.01 and abs(N(Rational(4, 100) + Rational(14, 100)*Rational(98, 10)) - Rational(141, 100)) < 0.005",
    ],
    "bac-c-2012-sc-pc-ex4": [
        "abs(N(sqrt(8*59*Rational(167, 100)*10**-27*1000/(2*Rational(16, 10)*10**-19))) - Rational(5, 100)) < 0.001 and abs(N(sqrt(8*27*Rational(167, 100)*10**-27*1000/(3*Rational(16, 10)*10**-19))) - Rational(274, 10000)) < 0.0001 and abs(N(sqrt(8*108*Rational(167, 100)*10**-27*1000/(Rational(16, 10)*10**-19))) - Rational(95, 1000)) < 0.001",
    ],
    "bac-c-2012-sc-pc-ex5": [
        "close(Rational(14, 10)/(Rational(18, 10) + Rational(2, 10)), Rational(7, 10)) and abs(N(Rational(2, 100)*10*tan(pi/9)/(Rational(7, 10)*Rational(1, 10))) - 1) < 0.05",
        "abs(N(1*Rational(1, 10)*Rational(28, 10)*cos(pi/9)/Rational(2, 10)) - Rational(13, 10)) < 0.02 and abs(N(-Rational(13, 100)*cos(pi/9)/Rational(2, 100) + 10*sin(pi/9)) + Rational(27, 10)) < 0.05",
        "abs(N(Rational(2, 100)*10*tan(pi/9)) - 7*10**-2) < 0.003 and abs(N(Rational(2, 100)*10*tan(pi/9)/Rational(1, 10)) - Rational(7, 10)) < 0.03 and abs(N(Rational(2, 100)*10*tan(pi/9)/Rational(1, 10)*Rational(2, 10)/(Rational(1, 10)*cos(pi/9))) - Rational(15, 10)) < 0.06",
    ],
}
