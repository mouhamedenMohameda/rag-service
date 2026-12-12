"""Similitudes planes directes — série C : énoncés retranscrits des PDF officiels
(drive_archive/annals/Sujets corrigés math/bac c) + corrections vérifiées.

Chaque correction a été refaite en coordonnées (nombres complexes) ; les résultats
clés sont recalculés automatiquement (CHECKS en fin de fichier). Les coquilles ou
ambiguïtés du sujet sont signalées dans les notes et dans la correction.

Chargé par ``scripts/load_enonces.py similitudes_c --apply`` puis
``scripts/load_corrections.py similitudes_c --apply`` (deploy_content.sh le fait).
"""

CH = "Similitudes planes directes"
CO = "Coniques"
NC = "Nombres complexes"

ENONCES: dict[str, dict] = {}
CORRECTIONS: dict[str, dict] = {}
CHECKS: dict[str, list[str]] = {}


def _add(eid: str, enonce: str, correction: str, chapitres=None, note: str = "", checks=None) -> None:
    ENONCES[eid] = {"chapitre": CH, "chapitres": [CH] + [c for c in (chapitres or []) if c != CH],
                    "enonce": enonce.strip() + "\n", "note": note, "replace_ocr": True}
    CORRECTIONS[eid] = {"enonce": enonce.strip() + "\n", "correction": correction.strip() + "\n", "note": note}
    if checks:
        CHECKS[eid] = list(checks)


# ═══════════════════════════════ 2015 — session normale ═══════════════════════

_add("bac-c-2015-sn-math-ex2", r"""
**Exercice 2 (5 points)**

Dans le plan orienté on considère un rectangle direct $ABCD$ de longueur $AD$ tel que $AB = a$ et $AD = 2a$ $(a > 0)$. Soient $I$, $J$, $K$ et $L$ les milieux respectifs des segments $[AB]$, $[BC]$, $[CD]$ et $[DA]$. Soit $O$ le centre du rectangle $ABCD$.

**1. a)** Faire une figure illustrant les données précédentes.

**b)** Montrer qu'il existe une unique rotation $r$ qui transforme $B$ en $C$ et $J$ en $D$. Préciser le centre et un angle de $r$.

**2. a)** Montrer qu'il existe un unique antidéplacement $g$ qui transforme $I$ en $C$ et $A$ en $K$.

**b)** Montrer que $g$ est une symétrie glissante et vérifier que $g = t_{\overrightarrow{IC}} \circ s_{(AB)}$.

**c)** Déterminer une droite $\Delta$ telle que $t_{\overrightarrow{BC}} = s_{\Delta} \circ s_{(AB)}$. En déduire la forme réduite de $g$ (on pourra remarquer que $t_{\overrightarrow{IC}} = t_{\overrightarrow{IB}} \circ t_{\overrightarrow{BC}}$).

**3. a)** Montrer qu'il existe une unique similitude directe $s$ qui transforme $A$ en $C$ et $B$ en $L$. Déterminer l'angle et le rapport de $s$. Montrer que $s(J) = B$.

**b)** Soient $\Gamma_1$ le cercle de centre $A$ passant par $B$, et $\Gamma_2$ le cercle de centre $C$ passant par $L$. Justifier que $s(\Gamma_1) = \Gamma_2$.

**4)** On désigne par $P$ le centre de $s$.

**a)** Montrer que $P$ est situé sur les cercles $\Gamma_1$ et $\Gamma_2$. Préciser $P$.

**b)** Vérifier que $P$ est le symétrique de $L$ par rapport à $(AC)$.

**c)** Soit $E$ le symétrique de $L$ par rapport à $D$. Vérifier que $P$ est situé sur la droite $(BE)$.

**5. a)** Soit $R$ le symétrique de $L$ par rapport à $J$. Montrer que $s(L) = R$.

**b)** Soit $M$ un point de $\Gamma_1$ distinct de $P$. On note $M' = s(M)$ et $M'' = s(M')$. Montrer que :

i) La droite $(MM')$ passe par un point fixe que l'on précisera.

ii) Le triangle $MM'M''$ est rectangle isocèle.

**6)** Soit $\Gamma$ la parabole de foyer $L$ et de directrice $(BC)$.

**a)** Montrer que $\Gamma$ passe par $A$, $O$ et $D$.

**b)** Préciser la tangente à $\Gamma$ en $A$ et tracer $\Gamma$.

**c)** Déterminer et construire le foyer et la directrice de $\Gamma' = s(\Gamma)$.
""", r"""
On travaille dans le repère orthonormé direct d'origine $A$ dont l'axe des abscisses est $(AB)$ et l'axe des ordonnées $(AD)$ (unité de longueur quelconque) : $A$ a pour affixe $0$, $B$ a pour affixe $a$ et $D$ a pour affixe $2ai$. Alors $C = a + 2ai$, $I = \dfrac{a}{2}$, $J = a + ai$, $K = \dfrac{a}{2} + 2ai$, $L = ai$ et $O = \dfrac{a}{2} + ai$.

**1. a)** Figure : rectangle $ABCD$ (deux fois plus haut que large), les milieux $I, J, K, L$ et le centre $O$ ; $L, O, J$ sont alignés sur la médiane parallèle à $(AB)$.

**b)** $BJ = a = CD$ et $B \neq J$ : il existe une unique rotation (déplacement direct d'angle non nul) qui envoie $B$ sur $C$ et $J$ sur $D$. Son angle est $\left(\overrightarrow{BJ}, \overrightarrow{CD}\right)$ : $\overrightarrow{BJ}$ a pour affixe $ai$ et $\overrightarrow{CD}$ a pour affixe $-a$ ; $\dfrac{-a}{ai} = i$, donc l'angle est $\dfrac{\pi}{2}$.

Écriture complexe : $z' = i(z - \omega) + \omega$. Avec $B \mapsto C$ : $a + 2ai = i(a - \omega) + \omega$, d'où $\omega(1 - i) = a + ai$ et $\omega = \dfrac{a(1 + i)}{1 - i} = ai$. Le centre de $r$ est $L$ (on vérifie : $r(J) = i(a + ai - ai) + ai = 2ai = D$).

**Réponse :** $r$ est la rotation de centre $L$ et d'angle $\dfrac{\pi}{2}$.

**2. a)** $IA = \dfrac{a}{2} = CK$ et $I \neq A$ : il existe un unique antidéplacement $g$ tel que $g(I) = C$ et $g(A) = K$.

**b)** Écriture complexe $z' = \alpha\bar z + \beta$ avec $|\alpha| = 1$. $g(A) = K$ donne $\beta = \dfrac{a}{2} + 2ai$ ; $g(I) = C$ donne $\alpha\dfrac{a}{2} + \dfrac{a}{2} + 2ai = a + 2ai$, donc $\alpha = 1$ :
$$g(z) = \bar z + \dfrac{a}{2} + 2ai.$$
$z \mapsto \bar z$ est la symétrie $s_{(AB)}$ (l'axe réel est $(AB)$) et $\dfrac{a}{2} + 2ai$ est l'affixe de $\overrightarrow{IC}$. Donc $g = t_{\overrightarrow{IC}} \circ s_{(AB)}$.

$g$ n'a aucun point fixe : $z = \bar z + \dfrac{a}{2} + 2ai$ donne, en partie réelle, $0 = \dfrac{a}{2}$, impossible. Un antidéplacement sans point fixe est une symétrie glissante.

**c)** $\overrightarrow{BC}$ est orthogonal à $(AB)$. On a $s_{\Delta} \circ s_{(AB)} = t_{2\vec u}$ lorsque $\Delta$ est parallèle à $(AB)$ et obtenue en translatant $(AB)$ de $\vec u$. Il faut $2\vec u = \overrightarrow{BC}$, donc $\vec u = \overrightarrow{BJ}$ : **$\Delta$ est la droite $(LJ)$** (parallèle à $(AB)$ passant par $O$).

Alors $g = t_{\overrightarrow{IB}} \circ t_{\overrightarrow{BC}} \circ s_{(AB)} = t_{\overrightarrow{IB}} \circ s_{(LJ)} \circ s_{(AB)} \circ s_{(AB)} = t_{\overrightarrow{IB}} \circ s_{(LJ)}$.

Comme $\overrightarrow{IB}$ est un vecteur directeur de $(LJ)$, c'est la **forme réduite** : $g$ est la symétrie glissante d'axe $(LJ)$ et de vecteur $\overrightarrow{IB} = \dfrac{1}{2}\overrightarrow{AB}$.

**3. a)** $A \neq B$ et $C \neq L$ : il existe une unique similitude directe $s$ avec $s(A) = C$, $s(B) = L$. Écriture $z' = mz + p$ : $s(A) = C$ donne $p = a + 2ai$ ; $s(B) = L$ donne $ma + a + 2ai = ai$, d'où $m = -1 - i$.
$$s(z) = (-1 - i)z + a + 2ai.$$
$|m| = \sqrt 2$ et $-1 - i = \sqrt 2\, e^{-i\frac{3\pi}{4}}$ : **rapport $\sqrt 2$, angle $-\dfrac{3\pi}{4}$**.

$s(J) = (-1 - i)(a + ai) + a + 2ai = -2ai + a + 2ai = a$ : $s(J) = B$.

**b)** L'image du cercle de centre $A$ et de rayon $AB = a$ est le cercle de centre $s(A) = C$ et de rayon $\sqrt 2\,a$. Or $CL = |ai - a - 2ai| = |{-a - ai}| = a\sqrt 2$. Donc $s(\Gamma_1) = \Gamma_2$.

**4. a)** Le centre a pour affixe $z_P = \dfrac{p}{1 - m} = \dfrac{a + 2ai}{2 + i} = \dfrac{a(1 + 2i)(2 - i)}{5} = a\,\dfrac{4 + 3i}{5}$.

$AP = a\left|\dfrac{4 + 3i}{5}\right| = a$ : $P \in \Gamma_1$. $CP = \left|a\dfrac{4 + 3i}{5} - a - 2ai\right| = a\left|\dfrac{-1 - 7i}{5}\right| = a\dfrac{\sqrt{50}}{5} = a\sqrt 2$ : $P \in \Gamma_2$.

Les deux cercles se coupent en $L$ (car $AL = a$ et $CL = a\sqrt 2$) et en $P$ : **$P$ est le second point d'intersection de $\Gamma_1$ et $\Gamma_2$**, de coordonnées $\left(\dfrac{4a}{5} ; \dfrac{3a}{5}\right)$.

**b)** La symétrie d'axe $(AC)$ (droite passant par $A$, dirigée par $1 + 2i$) s'écrit $z' = \dfrac{(1 + 2i)^2}{5}\bar z = \dfrac{-3 + 4i}{5}\bar z$. Pour $L$ : $\dfrac{-3 + 4i}{5}(-ai) = a\dfrac{4 + 3i}{5} = z_P$. Donc $P$ est le symétrique de $L$ par rapport à $(AC)$.

**c)** $z_E = 2z_D - z_L = 4ai - ai = 3ai$. $\dfrac{z_P - z_B}{z_E - z_B} = \dfrac{a\frac{-1 + 3i}{5}}{a(-1 + 3i)} = \dfrac{1}{5}$, réel : $P$, $B$, $E$ sont alignés, $P \in (BE)$.

**5. a)** $z_R = 2z_J - z_L = 2a + 2ai - ai = 2a + ai$. Et $(-1 - i)(ai) = a - ai$, donc $s(L) = a - ai + a + 2ai = 2a + ai = z_R$ : $s(L) = R$.

**b) i)** $M' = s(M) \in s(\Gamma_1) = \Gamma_2$. Le triangle $PMM'$ est toujours semblable à lui-même ($PM' = \sqrt 2\,PM$ et $(\overrightarrow{PM}, \overrightarrow{PM'}) = -\dfrac{3\pi}{4}$), donc l'angle $\theta_0 = (\overrightarrow{MP}, \overrightarrow{MM'})$ ne dépend pas de $M$.

Pour $M = B$ (qui est sur $\Gamma_1$), $M' = s(B) = L$, donc $\theta_0 = (\overrightarrow{BP}, \overrightarrow{BL})$.

$B$, $L$, $P$ et $M$ sont sur le cercle $\Gamma_1$ ; par le théorème de l'angle inscrit, $(\overrightarrow{MP}, \overrightarrow{ML}) = (\overrightarrow{BP}, \overrightarrow{BL}) = \theta_0 \pmod \pi$ (pour $M \neq L$).

Donc $(\overrightarrow{MP}, \overrightarrow{ML}) = (\overrightarrow{MP}, \overrightarrow{MM'}) \pmod \pi$ : $M$, $L$ et $M'$ sont alignés. Si $M = L$, $M' = R$ et la droite $(LR)$ passe aussi par $L$.

**La droite $(MM')$ passe par le point fixe $L$.**

**ii)** $z_{M'} - z_P = m(z_M - z_P)$ et $z_{M''} - z_P = m^2(z_M - z_P)$ avec $m^2 = 2i$. Donc
$$\dfrac{z_{M''} - z_M}{z_{M'} - z_M} = \dfrac{m^2 - 1}{m - 1} = m + 1 = -i.$$
Donc $MM'' = MM'$ et $\left(\overrightarrow{MM'}, \overrightarrow{MM''}\right) = -\dfrac{\pi}{2}$ : **le triangle $MM'M''$ est rectangle isocèle en $M$** (vrai pour tout $M \neq P$).

**6. a)** $(BC)$ est la droite $x = a$. Pour un point $N(x ; y)$ : $N \in \Gamma \iff NL = d(N, (BC)) \iff x^2 + (y - a)^2 = (x - a)^2$.
- $A(0 ; 0)$ : $AL = a$ et $d(A, (BC)) = a$ ;
- $O\left(\dfrac{a}{2} ; a\right)$ : $OL = \dfrac{a}{2}$ et $d(O, (BC)) = \dfrac{a}{2}$ ;
- $D(0 ; 2a)$ : $DL = a$ et $d(D, (BC)) = a$.

Donc $\Gamma$ passe par $A$, $O$ et $D$. Son équation est $(y - a)^2 = -2a\left(x - \dfrac{a}{2}\right)$ : **$O$ est le sommet** et l'axe focal est $(LJ)$.

**b)** La tangente en $A$ est la médiatrice de $[LH]$ où $H$ est le projeté de $A$ sur la directrice, ici $H = B$. La médiatrice de $[LB]$ passe par $A$ (car $AL = AB = a$) et par $J$ (car $JL = JB = a$) : **la tangente en $A$ est la droite $(AJ)$**. Par symétrie d'axe $(LJ)$, la tangente en $D$ est $(DJ)$. Tracé : parabole de sommet $O$, tournée vers la gauche, passant par $A$ et $D$, tangente à $(AJ)$ et $(DJ)$.

**c)** L'image d'une parabole par une similitude est une parabole : $\Gamma'$ a pour foyer $s(L) = R$ et pour directrice $s((BC)) = (s(B)s(C))$. $s(B) = L$ et $s(C) = (-1 - i)(a + 2ai) + a + 2ai = (a - 3ai) + a + 2ai = 2a - ai$.

**Réponse :** $\Gamma'$ a pour **foyer $R(2a ; a)$** et pour **directrice la droite $(LB)$**, qui passe par $L(0 ; a)$, $B(a ; 0)$ et $s(C)(2a ; -a)$, d'équation $x + y = a$.
""", checks=[
    # r : rotation de centre L, angle pi/2 (a = 1)
    "close(I*(1 - I) + I, 1 + 2*I) and close(I*((1 + I) - I) + I, 2*I)",
    # g(z) = conj(z) + 1/2 + 2i : I -> C, A -> K ; forme réduite t_IB o s_(LJ)
    "close(conjugate(Rational(1, 2)) + Rational(1, 2) + 2*I, 1 + 2*I) and close(conjugate(Rational(7, 3) + 5*I) + Rational(1, 2) + 2*I, (Rational(7, 3) + I*(2 - 5)) + Rational(1, 2))",
    # s(z) = (-1-i)z + 1 + 2i : A->C, B->L, J->B, L->R ; centre P = (4+3i)/5
    "close((-1 - I)*1 + 1 + 2*I, I) and close((-1 - I)*(1 + I) + 1 + 2*I, 1) and close((-1 - I)*I + 1 + 2*I, 2 + I)",
    "close((1 + 2*I)/(1 - (-1 - I)), (4 + 3*I)/5) and close(Abs((4 + 3*I)/5), 1) and close(Abs((4 + 3*I)/5 - 1 - 2*I), sqrt(2))",
    "close(arg(-1 - I), -3*pi/4) and close(Abs(-1 - I), sqrt(2))",
    # P symétrique de L / (AC), P sur (BE)
    "close((-3 + 4*I)/5*conjugate(I), (4 + 3*I)/5) and close(im(((4 + 3*I)/5 - 1)/(3*I - 1)), 0)",
    # (MM') passe par L pour M sur Gamma1 ; MM'M'' rectangle isocèle en M
    "all(close(im((I - exp(I*th))/(((-1 - I)*exp(I*th) + 1 + 2*I) - exp(I*th))), 0) for th in (Rational(1, 3), 1, 2, 4))",
    "close(((-1 - I)**2 - 1)/((-1 - I) - 1), -I)",
    # parabole : A, O, D ; s(C) et directrice x + y = 1
    "close(0**2 + (0 - 1)**2, (0 - 1)**2) and close(Rational(1, 4) + 0, (Rational(1, 2) - 1)**2) and close(0 + (2 - 1)**2, (0 - 1)**2)",
    "close((-1 - I)*(1 + 2*I) + 1 + 2*I, 2 - I) and close(re(2 - I) + im(2 - I), 1)",
], note="Sujet : « On note s(M') = M'' » ; on lit M' = s(M) et M'' = s(M') (seule lecture cohérente avec ii).")


# ═══════════════════════════════ 2015 — session complémentaire ════════════════

_add("bac-c-2015-sc-math-ex3", r"""
**Exercice 3 (4 points)**

Dans le plan orienté on considère un triangle équilatéral direct $ABC$ de centre $O$ et de côté $a$ $(a > 0)$. Soient $I$, $J$ et $K$ les milieux respectifs des segments $[BC]$, $[CA]$ et $[AB]$.

**1. a)** Faire une figure illustrant les données précédentes (on prendra $(AB)$ horizontale).

**b)** Montrer qu'il existe une unique rotation $r_1$ qui transforme $B$ en $C$ et $J$ en $K$. Préciser le centre et un angle de $r_1$.

**c)** Soit la rotation $r_2$ qui transforme $B$ en $C$ et $K$ en $J$. Préciser le centre et un angle de $r_2$.

**2. a)** Soit $f = r_1 \circ r_2$ et $g = r_2 \circ r_1$. Caractériser $f$ et $g$.

**b)** Montrer que $g \circ f = t_{\overrightarrow{BC}}$ où $t_{\overrightarrow{BC}}$ est la translation de vecteur $\overrightarrow{BC}$.

**3. a)** Montrer qu'il existe une unique similitude directe $s$ qui transforme $B$ en $I$ et $C$ en $J$. Déterminer l'angle et le rapport de $s$.

**b)** Déterminer $s(A)$ et $s(O)$.

**c)** Caractériser la composée $h = r_1 \circ s$.

**4)** Soit $\Gamma$ l'ellipse de foyers $I$ et $J$ passant par $C$.

**a)** Montrer que $K \in \Gamma$.

**b)** Construire les sommets de $\Gamma$. Justifier la construction.
""", r"""
Repère orthonormé direct d'origine $A$, d'axe des abscisses $(AB)$ : $z_A = 0$, $z_B = a$, $z_C = a\,e^{i\frac{\pi}{3}} = a\left(\dfrac{1}{2} + i\dfrac{\sqrt 3}{2}\right)$. Alors $z_O = a\left(\dfrac{1}{2} + i\dfrac{\sqrt 3}{6}\right)$, $z_I = a\left(\dfrac{3}{4} + i\dfrac{\sqrt 3}{4}\right)$, $z_J = a\left(\dfrac{1}{4} + i\dfrac{\sqrt 3}{4}\right)$, $z_K = \dfrac{a}{2}$.

**1. a)** Figure : triangle équilatéral $ABC$ avec $[AB]$ horizontal et $C$ au-dessus ; $I, J, K$ milieux des côtés ; $O$ intersection des médianes $(AI)$, $(BJ)$, $(CK)$.

**b)** $BJ$ et $CK$ sont deux médianes du triangle équilatéral : $BJ = CK = \dfrac{a\sqrt 3}{2}$ et $B \neq J$. Il existe donc une unique rotation $r_1$ telle que $r_1(B) = C$ et $r_1(J) = K$.

La rotation de centre $O$ et d'angle $\dfrac{2\pi}{3}$ envoie $A$ sur $B$, $B$ sur $C$ et $C$ sur $A$ (triangle équilatéral direct de centre $O$) ; elle envoie donc le milieu $J$ de $[CA]$ sur le milieu de $[AB]$, c'est-à-dire $K$. Par unicité, **$r_1$ est la rotation de centre $O$ et d'angle $\dfrac{2\pi}{3}$**.

**c)** La rotation de centre $A$ et d'angle $\dfrac{\pi}{3}$ envoie $B$ sur $C$ ($AB = AC$ et $(\overrightarrow{AB}, \overrightarrow{AC}) = \dfrac{\pi}{3}$), donc le milieu $K$ de $[AB]$ sur le milieu $J$ de $[AC]$. Comme $BK = CJ = \dfrac{a}{2}$, la rotation est unique : **$r_2$ est la rotation de centre $A$ et d'angle $\dfrac{\pi}{3}$**.

**2. a)** $f = r_1 \circ r_2$ est un déplacement d'angle $\dfrac{2\pi}{3} + \dfrac{\pi}{3} = \pi$ : c'est une symétrie centrale. $f(K) = r_1(r_2(K)) = r_1(J) = K$ : **$f$ est la symétrie centrale de centre $K$**.

De même $g = r_2 \circ r_1$ a pour angle $\pi$ et $g(J) = r_2(r_1(J)) = r_2(K) = J$ : **$g$ est la symétrie centrale de centre $J$**.

**b)** $g \circ f = s_J \circ s_K$ est la translation de vecteur $2\overrightarrow{KJ}$. Par le théorème des milieux dans le triangle $ABC$, $\overrightarrow{KJ} = \dfrac{1}{2}\overrightarrow{BC}$. Donc $g \circ f = t_{\overrightarrow{BC}}$.

**3. a)** $B \neq C$ et $I \neq J$ : il existe une unique similitude directe $s$ telle que $s(B) = I$ et $s(C) = J$.

Rapport : $\dfrac{IJ}{BC} = \dfrac{1}{2}$ (théorème des milieux). Angle : $(\overrightarrow{BC}, \overrightarrow{IJ})$ ; $\overrightarrow{IJ} = \dfrac{1}{2}\overrightarrow{BA}$, donc $(\overrightarrow{BC}, \overrightarrow{IJ}) = (\overrightarrow{BC}, \overrightarrow{BA}) = \dfrac{\pi}{3}$ (le triangle est direct, donc $(\overrightarrow{BA}, \overrightarrow{BC}) = -\dfrac{\pi}{3}$).

**Réponse :** $s$ a pour rapport $\dfrac{1}{2}$ et pour angle $\dfrac{\pi}{3}$. Écriture complexe : $s(z) = \dfrac{1 + i\sqrt 3}{4}\,z + \dfrac{a}{2}$.

**b)** $s(A) = \dfrac{a}{2}$ : **$s(A) = K$**. Le triangle $ABC$ a pour image le triangle $KIJ$ ; le centre de gravité de $ABC$ a pour image celui de $KIJ$, qui est aussi $O$ : **$s(O) = O$**, donc $O$ est le centre de $s$.

**c)** $h = r_1 \circ s$ est une similitude directe de rapport $1 \times \dfrac{1}{2} = \dfrac{1}{2}$ et d'angle $\dfrac{2\pi}{3} + \dfrac{\pi}{3} = \pi$, qui fixe $O$ (centre commun). **$h$ est l'homothétie de centre $O$ et de rapport $-\dfrac{1}{2}$**.

**4. a)** $C \in \Gamma$ donne la constante : $CI + CJ = \dfrac{a}{2} + \dfrac{a}{2} = a$. Or $KI = \dfrac{a}{2}$ et $KJ = \dfrac{a}{2}$ (théorème des milieux), donc $KI + KJ = a$ : **$K \in \Gamma$**.

**b)** Éléments de $\Gamma$ : grand axe $2a' = a$, donc $a' = \dfrac{a}{2}$ ; distance focale $IJ = \dfrac{a}{2} = 2c$, donc $c = \dfrac{a}{4}$ ; $b'^2 = a'^2 - c^2 = \dfrac{3a^2}{16}$, $b' = \dfrac{a\sqrt 3}{4}$. Le centre $\Omega$ est le milieu de $[IJ]$ et l'axe focal est $(IJ)$, parallèle à $(AB)$.

- **Sommets secondaires :** ils sont sur la médiatrice de $[IJ]$, qui est la droite $(CK)$, à la distance $b' = \dfrac{a\sqrt 3}{4}$ de $\Omega$. Or $C$ et $K$ sont sur $\Gamma$ et sur cette médiatrice, avec $CK = \dfrac{a\sqrt 3}{2} = 2b'$ : **les sommets secondaires sont $C$ et $K$** ($\Omega$ est aussi le milieu de $[CK]$).
- **Sommets principaux :** ce sont les points $V$ et $V'$ de $(IJ)$ tels que $\Omega V = \Omega V' = a' = \dfrac{a}{2}$. On les construit avec le cercle de centre $\Omega$ et de rayon $CI = \dfrac{a}{2}$, qui coupe $(IJ)$ en $V\left(a ; \dfrac{a\sqrt 3}{4}\right)$ et $V'\left(0 ; \dfrac{a\sqrt 3}{4}\right)$.
""", checks=[
    # a = 1 ; r1 : centre O, angle 2pi/3 ; r2 : centre A, angle pi/3
    "close(exp(2*I*pi/3)*(1 - (Rational(1, 2) + I*sqrt(3)/6)) + Rational(1, 2) + I*sqrt(3)/6, Rational(1, 2) + I*sqrt(3)/2)",
    "close(exp(2*I*pi/3)*((Rational(1, 4) + I*sqrt(3)/4) - (Rational(1, 2) + I*sqrt(3)/6)) + Rational(1, 2) + I*sqrt(3)/6, Rational(1, 2))",
    "close(exp(I*pi/3)*Rational(1, 2), Rational(1, 4) + I*sqrt(3)/4)",
    # s(z) = (1 + i sqrt3)/4 z + 1/2 : B -> I, C -> J, A -> K, O -> O
    "close((1 + I*sqrt(3))/4 + Rational(1, 2), Rational(3, 4) + I*sqrt(3)/4) and close((1 + I*sqrt(3))/4*(Rational(1, 2) + I*sqrt(3)/2) + Rational(1, 2), Rational(1, 4) + I*sqrt(3)/4)",
    "close((1 + I*sqrt(3))/4*(Rational(1, 2) + I*sqrt(3)/6) + Rational(1, 2), Rational(1, 2) + I*sqrt(3)/6) and close(arg((1 + I*sqrt(3))/4), pi/3)",
    # h = r1 o s : homothétie de centre O, rapport -1/2
    "close(exp(2*I*pi/3)*(1 + I*sqrt(3))/4, -Rational(1, 2))",
    # ellipse : CI + CJ = KI + KJ = 1 ; sommets V(1, sqrt3/4), V'(0, sqrt3/4)
    "close(Abs(Rational(1, 2) + I*sqrt(3)/2 - Rational(3, 4) - I*sqrt(3)/4) + Abs(Rational(1, 2) + I*sqrt(3)/2 - Rational(1, 4) - I*sqrt(3)/4), 1)",
    "close(Abs(Rational(1, 2) - Rational(3, 4) - I*sqrt(3)/4) + Abs(Rational(1, 2) - Rational(1, 4) - I*sqrt(3)/4), 1)",
    "close(Abs(1 + I*sqrt(3)/4 - Rational(3, 4) - I*sqrt(3)/4) + Abs(1 + I*sqrt(3)/4 - Rational(1, 4) - I*sqrt(3)/4), 1)",
])


# ═══════════════════════════════ 2016 — session normale ═══════════════════════

_add("bac-c-2016-sn-math-ex5", r"""
**Exercice 5 (5 points)**

Dans le plan orienté, on considère le carré direct $ABCD$ de centre $O$ et de côté $a$ $(a > 0)$. $I$, $J$, $K$ et $L$ sont les milieux respectifs des côtés $[AB]$, $[BC]$, $[CD]$ et $[DA]$. Les points $E$ et $F$ sont tels que $LDEF$ soit un carré direct.

**1. a)** Faire une figure illustrant les données précédentes que l'on complétera au fur et à mesure.

**b)** Montrer qu'il existe une unique rotation $r$ qui transforme $A$ en $D$ et $L$ en $E$.

**c)** Déterminer un angle et le centre de cette rotation.

**2. a)** Montrer qu'il existe une unique similitude directe $s_1$ qui transforme $J$ en $O$ et $C$ en $D$.

**b)** Déterminer l'angle et le rapport de $s_1$.

**c)** Déterminer $s_1(B)$. Que peut-on en déduire à propos du centre de $s_1$ ?

**d)** Déterminer $s_1(O)$ puis construire l'image du carré $ABCD$ par $s_1$. Justifier la construction.

**3)** Soit $s_2$ la similitude directe de centre $A$, de rapport $\dfrac{1}{\sqrt 2}$ et d'angle $\dfrac{\pi}{4}$. Déterminer $s_2(O)$ et $s_2(C)$.

**4)** On pose $f = s_2 \circ s_1^{-1}$ et pour tout point $M$ du plan, on note $M_1 = s_1(M)$, $M_2 = s_2(M)$.

**a)** Déterminer $f(D)$ et caractériser $f$.

**b)** Montrer que si $M_1 \neq M_2$ alors la droite $(M_1M_2)$ passe par un point fixe que l'on déterminera.

**c)** Déterminer l'ensemble $\Gamma_1$ des points $M$ du plan pour lesquels les points $M$, $M_1$ et $M_2$ sont alignés. (On pourra utiliser l'angle $(\overrightarrow{MA}, \overrightarrow{MB})$.)

**5. a)** Vérifier que $O$ est le barycentre du système $\{(A, 1) ; (D, 3) ; (E, -2)\}$.

**b)** Déterminer les ensembles $\Gamma_2$ et $\Gamma_3$ des points $M$ du plan tels que :

$M \in \Gamma_2 \iff 2MA^2 + 6MD^2 - 4ME^2 = a^2$ ;

$M \in \Gamma_3 \iff \left(\overrightarrow{MA} + \overrightarrow{MK} - \overrightarrow{ME}\right) \cdot \left(2\overrightarrow{ML} + 2\overrightarrow{MK} - \overrightarrow{MB}\right) = 0$. Que peut-on remarquer ?
""", r"""
Repère orthonormé direct d'origine $A$, d'axes $(AB)$ et $(AD)$ : $z_A = 0$, $z_B = a$, $z_C = a + ai$, $z_D = ai$, $z_O = \dfrac{a + ai}{2}$, $z_I = \dfrac{a}{2}$, $z_J = a + \dfrac{ai}{2}$, $z_K = \dfrac{a}{2} + ai$, $z_L = \dfrac{ai}{2}$.

$LDEF$ est un carré direct : $z_E - z_D = i(z_D - z_L) = i \cdot \dfrac{ai}{2} = -\dfrac{a}{2}$, donc $z_E = -\dfrac{a}{2} + ai$ et $z_F = z_L + z_E - z_D = -\dfrac{a}{2} + \dfrac{ai}{2}$ ($E$ et $F$ sont à gauche de $(AD)$).

**1. a)** Figure : carré $ABCD$, les milieux $I, J, K, L$, le centre $O$ et le petit carré $LDEF$ (de côté $\dfrac{a}{2}$) construit à l'extérieur, contre $[LD]$.

**b)** $AL = \dfrac{a}{2} = DE$ et $A \neq L$ : il existe une unique rotation $r$ (déplacement d'angle non nul, car $\overrightarrow{AL} \neq \overrightarrow{DE}$) telle que $r(A) = D$ et $r(L) = E$.

**c)** Angle : $(\overrightarrow{AL}, \overrightarrow{DE})$, avec $\dfrac{z_E - z_D}{z_L - z_A} = \dfrac{-a/2}{ai/2} = i$ : **angle $\dfrac{\pi}{2}$**. Écriture $z' = iz + b$ ; $r(A) = D$ donne $b = ai$. Centre : $\omega = \dfrac{ai}{1 - i} = \dfrac{ai(1 + i)}{2} = -\dfrac{a}{2} + \dfrac{ai}{2} = z_F$. **Le centre de $r$ est $F$.**

**2. a)** $J \neq C$ et $O \neq D$ : il existe une unique similitude directe $s_1$ telle que $s_1(J) = O$ et $s_1(C) = D$.

**b)** Rapport : $\dfrac{OD}{JC} = \dfrac{a\sqrt 2/2}{a/2} = \sqrt 2$. Angle : $\dfrac{z_D - z_O}{z_C - z_J} = \dfrac{\frac{-a + ai}{2}}{\frac{ai}{2}} = \dfrac{-1 + i}{i} = 1 + i$, d'argument $\dfrac{\pi}{4}$. **Rapport $\sqrt 2$, angle $\dfrac{\pi}{4}$** ; $s_1(z) = (1 + i)z - ai$.

**c)** $s_1(B) = (1 + i)a - ai = a$ : $s_1(B) = B$. Une similitude directe qui n'est pas une translation a un seul point fixe, son centre : **$B$ est le centre de $s_1$**.

**d)** $s_1(O) = (1 + i)\dfrac{a + ai}{2} - ai = ai - ai = 0$ : **$s_1(O) = A$**.

Image du carré : $s_1(A) = -ai$ (symétrique $D'$ de $D$ par rapport à $A$), $s_1(B) = B$, $s_1(C) = ai = D$, $s_1(D) = (1 + i)ai - ai = -a$ (symétrique $B'$ de $B$ par rapport à $A$).

L'image de $ABCD$ est le carré direct $D'BDB'$ de centre $s_1(O) = A$ et de côté $a\sqrt 2$ : une similitude conserve la forme (image d'un carré = carré), son centre est l'image de $O$, et l'un de ses sommets est $B$ (point fixe). On le construit donc comme le carré de centre $A$ ayant $B$ et $D$ pour sommets consécutifs.

**3)** $s_2(z) = \dfrac{1}{\sqrt 2}e^{i\frac{\pi}{4}}z = \dfrac{1 + i}{2}z$.
- $s_2(O) = \dfrac{(1 + i)^2}{4}a = \dfrac{ai}{2}$ : **$s_2(O) = L$** ;
- $s_2(C) = \dfrac{(1 + i)^2}{2}a = ai$ : **$s_2(C) = D$**.

**4. a)** $s_1^{-1}(D) = C$, donc $f(D) = s_2(C) = D$. $f$ est une similitude directe de rapport $\dfrac{1}{\sqrt 2} \times \dfrac{1}{\sqrt 2} = \dfrac{1}{2}$ et d'angle $\dfrac{\pi}{4} - \dfrac{\pi}{4} = 0$, qui fixe $D$ : **$f$ est l'homothétie de centre $D$ et de rapport $\dfrac{1}{2}$**.

**b)** $M_2 = s_2(M) = s_2 \circ s_1^{-1}(M_1) = f(M_1)$. Comme $f$ est une homothétie de centre $D$, les points $D$, $M_1$ et $f(M_1) = M_2$ sont alignés. Si $M_1 \neq M_2$, **la droite $(M_1M_2)$ passe par le point fixe $D$**.

**c)** On a $z_{M_1} - z_M = (1 + i)z - ai - z = i(z - a)$, soit $\overrightarrow{MM_1} = $ image de $\overrightarrow{BM}$ par la rotation d'angle $\dfrac{\pi}{2}$ : le triangle $BMM_1$ est rectangle isocèle en $M$ et $(\overrightarrow{MB}, \overrightarrow{MM_1}) = -\dfrac{\pi}{2}$ pour $M \neq B$.

- Si $M = B$ : $M_1 = B = M$, les trois points sont alignés.
- Si $M = C$ : $M_1 = M_2 = D$, alignés.
- Sinon, $M_1 \neq M$ et $M_1 \neq M_2$ ; $M_2 \in (DM_1)$, donc $M$, $M_1$, $M_2$ alignés $\iff M \in (DM_1) \iff M = D$ ou $(\overrightarrow{MM_1}, \overrightarrow{MD}) = 0 \pmod \pi$ $\iff M = D$ ou $(\overrightarrow{MB}, \overrightarrow{MD}) = (\overrightarrow{MB}, \overrightarrow{MM_1}) = \dfrac{\pi}{2} \pmod \pi$, c'est-à-dire $M$ sur le cercle de diamètre $[BD]$.

**Réponse :** $\Gamma_1$ est le cercle de diamètre $[BD]$, c'est-à-dire **le cercle circonscrit au carré $ABCD$** (centre $O$, rayon $\dfrac{a\sqrt 2}{2}$).

**5. a)** $\dfrac{z_A + 3z_D - 2z_E}{1 + 3 - 2} = \dfrac{0 + 3ai + a - 2ai}{2} = \dfrac{a + ai}{2} = z_O$ : $O$ est bien le barycentre de $\{(A, 1) ; (D, 3) ; (E, -2)\}$, donc aussi de $\{(A, 2) ; (D, 6) ; (E, -4)\}$.

**b)** Par la relation (formule de réduction des sommes pondérées) (somme des coefficients $4$) : $2MA^2 + 6MD^2 - 4ME^2 = 4MO^2 + 2OA^2 + 6OD^2 - 4OE^2$. Or $OA^2 = OD^2 = \dfrac{a^2}{2}$ et $OE^2 = \left|-a + \dfrac{ai}{2}\right|^2 = \dfrac{5a^2}{4}$, d'où $2OA^2 + 6OD^2 - 4OE^2 = a^2 + 3a^2 - 5a^2 = -a^2$.

$M \in \Gamma_2 \iff 4MO^2 - a^2 = a^2 \iff MO = \dfrac{a\sqrt 2}{2}$ : **$\Gamma_2$ est le cercle de centre $O$ et de rayon $\dfrac{a\sqrt 2}{2}$**, le cercle circonscrit au carré.

Pour $\Gamma_3$ : $\overrightarrow{MA} + \overrightarrow{MK} - \overrightarrow{ME} = \overrightarrow{MG}$ où $G$ est le barycentre de $\{(A, 1) ; (K, 1) ; (E, -1)\}$ : $z_G = 0 + \dfrac{a}{2} + ai + \dfrac{a}{2} - ai = a$, donc $G = B$. Et $2\overrightarrow{ML} + 2\overrightarrow{MK} - \overrightarrow{MB} = 3\overrightarrow{MH}$ avec $z_H = \dfrac{ai + a + 2ai - a}{3} = ai$, donc $H = D$.

$M \in \Gamma_3 \iff \overrightarrow{MB} \cdot 3\overrightarrow{MD} = 0 \iff \overrightarrow{MB} \cdot \overrightarrow{MD} = 0$ : **$\Gamma_3$ est le cercle de diamètre $[BD]$**.

**Remarque :** $\Gamma_1 = \Gamma_2 = \Gamma_3$ : c'est le cercle circonscrit au carré $ABCD$.
""", checks=[
    # a = 1 ; E, F ; r : centre F, angle pi/2
    "close(I*(0 - (-Rational(1, 2) + I/2)) + (-Rational(1, 2) + I/2), I) and close(I*(I/2 - (-Rational(1, 2) + I/2)) + (-Rational(1, 2) + I/2), -Rational(1, 2) + I)",
    # s1(z) = (1+i)z - i : J -> O, C -> D, B -> B, O -> A
    "close((1 + I)*(1 + I/2) - I, (1 + I)/2) and close((1 + I)*(1 + I) - I, I) and close((1 + I)*1 - I, 1) and close((1 + I)*(1 + I)/2 - I, 0)",
    # s2 : O -> L, C -> D ; f homothétie de centre D, rapport 1/2
    "close((1 + I)/2*(1 + I)/2, I/2) and close((1 + I)/2*(1 + I), I) and close(((1 + I)/2)/(1 + I), Rational(1, 2))",
    # Gamma1 : alignement pour M sur le cercle circonscrit
    "all(close(im((((1 + I)*(Rational(1, 2) + I/2 + sqrt(2)/2*exp(I*th)) - I) - (Rational(1, 2) + I/2 + sqrt(2)/2*exp(I*th)))/(((1 + I)/2*(Rational(1, 2) + I/2 + sqrt(2)/2*exp(I*th))) - (Rational(1, 2) + I/2 + sqrt(2)/2*exp(I*th)))), 0) for th in (Rational(3, 10), 1, 2, 4))",
    # barycentre et constante de Leibniz
    "close((0 + 3*I - 2*(-Rational(1, 2) + I))/2, (1 + I)/2) and close(2*Rational(1, 2) + 6*Rational(1, 2) - 4*Abs(-Rational(1, 2) + I - (1 + I)/2)**2, -1)",
])


# ═══════════════════════════════ 2017 — session complémentaire ════════════════

_add("bac-c-2017-sc-math-ex3", r"""
**Exercice 3 (5 points)**

$ABCD$ est un rectangle direct tel que $CB = 2CD$ et soient $E$, $F$ et $O$ les milieux respectifs des segments $[CB]$, $[AD]$ et $[AE]$. On pose $I = s_B(A)$.

**1. a)** Faire une figure illustrant les données qu'on complétera au fur et à mesure. On prendra $(AB)$ horizontale.

**b)** Montrer qu'il existe une unique rotation $r$ qui transforme $A$ vers $E$ et $E$ vers $D$. Préciser le centre et un angle de $r$.

**c)** On pose $f = s_{(DE)} \circ s_{(BF)} \circ s_{(AE)}$ ; déterminer $f(A)$ et $f(B)$ puis montrer que $f$ est une symétrie glissante dont on précisera la forme réduite.

**2. a)** Montrer qu'il existe une unique similitude directe $s$ qui transforme $O$ vers $E$ et $E$ vers $B$ ; déterminer le rapport et un angle de $s$.

**b)** Soit $\Omega$ le centre de $s$ ; montrer que $\Omega$ appartient aux cercles $\Gamma_1$ et $\Gamma_2$ de diamètres respectifs $[EF]$ et $[EI]$ ; construire $\Omega$.

**3)** Soit $M$ un point de $\Gamma_1$ différent de $\Omega$ et $M' = s(M)$.

**a)** Soient $J$ et $K$ les milieux respectifs des segments $[EF]$ et $[EI]$. Montrer que $s(J) = K$. En déduire que $s(\Gamma_1) = \Gamma_2$.

**b)** Montrer alors que la droite $(MM')$ passe par un point fixe à préciser.

**c)** En déduire une construction de $M'$ à partir d'une position donnée de $M$.

**4)** Soit $(P)$ la parabole de directrice $(AD)$ et de foyer $E$.

**a)** Déterminer le sommet de $(P)$.

**b)** Montrer que $(P)$ passe par $B$ et $C$.

**c)** Déterminer les tangentes à $(P)$ aux points $B$ et $C$.

**d)** Montrer que $(P)$ est la seule parabole de directrice $(AD)$ passant par $C$ et $B$.
""", r"""
On note $a = AB$ ; alors $BC = 2a$. Repère orthonormé direct d'origine $A$, d'axes $(AB)$ et $(AD)$ : $z_A = 0$, $z_B = a$, $z_C = a + 2ai$, $z_D = 2ai$, $z_E = a + ai$, $z_F = ai$, $z_O = \dfrac{a + ai}{2}$, $z_I = 2a$.

**1. a)** Figure : rectangle $ABCD$ deux fois plus haut que large ; $E$ et $F$ milieux de $[BC]$ et $[AD]$ ($ABEF$ et $FECD$ sont des carrés de côté $a$) ; $O$ centre du carré $ABEF$ ; $I$ symétrique de $A$ par rapport à $B$.

**b)** $AE = a\sqrt 2 = ED$ et $A \neq E$ : il existe une unique rotation $r$ telle que $r(A) = E$ et $r(E) = D$ (l'angle est non nul car $\overrightarrow{AE} \neq \overrightarrow{ED}$).

Angle : $\dfrac{z_D - z_E}{z_E - z_A} = \dfrac{-a + ai}{a + ai} = \dfrac{(-1 + i)(1 - i)}{2} = i$, donc **angle $\dfrac{\pi}{2}$**. $r(z) = iz + b$ avec $r(A) = E$ : $b = a + ai$. Centre : $\dfrac{a + ai}{1 - i} = \dfrac{(a + ai)(1 + i)}{2} = ai = z_F$. **Le centre de $r$ est $F$** (en effet $FA = FE = FD = a$ et $(\overrightarrow{FA}, \overrightarrow{FE}) = \dfrac{\pi}{2}$).

**c)** $(AE)$ est la droite $y = x$, $(BF)$ la droite $x + y = a$ et $(DE)$ la droite $x + y = 2a$.
- $f(A)$ : $s_{(AE)}(A) = A$, $s_{(BF)}(A) = E$ (symétrique de $(0 ; 0)$ par rapport à $x + y = a$), $s_{(DE)}(E) = E$ car $E \in (DE)$. **$f(A) = E$.**
- $f(B)$ : $s_{(AE)}(B) = F$, $s_{(BF)}(F) = F$, $s_{(DE)}(F) = C$ (symétrique de $(0 ; a)$ par rapport à $x + y = 2a$ : $(a ; 2a)$). **$f(B) = C$.**

$f$ est la composée de trois symétries orthogonales : c'est un antidéplacement, d'écriture $z' = \alpha\bar z + \beta$. $f(A) = E$ donne $\beta = a + ai$ ; $f(B) = C$ donne $\alpha a + a + ai = a + 2ai$, donc $\alpha = i$ :
$$f(z) = i\bar z + a + ai.$$
Points fixes : avec $z = x + iy$, $x + iy = y + ix + a + ai$ donne $x = y + a$ et $y = x + a$, impossible. Un antidéplacement sans point fixe est une **symétrie glissante**.

Forme réduite : $f \circ f(z) = i\,\overline{i\bar z + a + ai} + a + ai = z + 2a + 2ai$, donc le vecteur est $\vec u = a + ai = \overrightarrow{AE}$. Et $t_{-\vec u} \circ f(z) = i\bar z$, qui est la symétrie d'axe la droite $y = x$, c'est-à-dire $(AE)$. **$f = t_{\overrightarrow{AE}} \circ s_{(AE)}$** : symétrie glissante d'axe $(AE)$ et de vecteur $\overrightarrow{AE}$.

**2. a)** $O \neq E$ et $E \neq B$ : il existe une unique similitude directe $s$ telle que $s(O) = E$ et $s(E) = B$.

$\dfrac{z_B - z_E}{z_E - z_O} = \dfrac{-ai}{\frac{a + ai}{2}} = \dfrac{-2i}{1 + i} = -1 - i$. **Rapport $|-1 - i| = \sqrt 2$, angle $-\dfrac{3\pi}{4}$.** Écriture : $s(z) = (-1 - i)z + a + 2ai$ (car $s(O) = (-1 - i)\dfrac{a + ai}{2} + a + 2ai = -ai + a + 2ai = z_E$).

**b)** $z_\Omega = \dfrac{a + 2ai}{1 - (-1 - i)} = \dfrac{a(1 + 2i)}{2 + i} = a\,\dfrac{4 + 3i}{5}$.

$\Gamma_1$ a pour centre $J$, milieu de $[EF]$ ($z_J = \dfrac{a}{2} + ai$) et pour rayon $\dfrac{a}{2}$ : $\Omega J = a\left|\dfrac{4 + 3i}{5} - \dfrac{1}{2} - i\right| = a\dfrac{|3 - 4i|}{10} = \dfrac{a}{2}$, donc $\Omega \in \Gamma_1$.

$\Gamma_2$ a pour centre $K$, milieu de $[EI]$ ($z_K = \dfrac{3a}{2} + \dfrac{ai}{2}$) et pour rayon $\dfrac{EI}{2} = \dfrac{a\sqrt 2}{2}$ : $\Omega K = a\left|\dfrac{4 + 3i}{5} - \dfrac{3}{2} - \dfrac{i}{2}\right| = a\dfrac{|-7 + i|}{10} = \dfrac{a\sqrt{50}}{10} = \dfrac{a\sqrt 2}{2}$, donc $\Omega \in \Gamma_2$.

Construction : $\Gamma_1$ et $\Gamma_2$ passent tous deux par $E$ ; **$\Omega$ est le second point d'intersection de $\Gamma_1$ et $\Gamma_2$**.

**3. a)** $s(J) = (-1 - i)\left(\dfrac{a}{2} + ai\right) + a + 2ai = \dfrac{a}{2} - \dfrac{3ai}{2} + a + 2ai = \dfrac{3a}{2} + \dfrac{ai}{2} = z_K$ : $s(J) = K$.

$s(\Gamma_1)$ est le cercle de centre $s(J) = K$ et de rayon $\sqrt 2 \times \dfrac{a}{2} = \dfrac{a\sqrt 2}{2}$ : c'est $\Gamma_2$.

**b)** $M' = s(M) \in \Gamma_2$. Le triangle $\Omega MM'$ est semblable à lui-même pour tout $M$ ($\Omega M' = \sqrt 2\,\Omega M$, $(\overrightarrow{\Omega M}, \overrightarrow{\Omega M'}) = -\dfrac{3\pi}{4}$), donc l'angle $\theta_0 = (\overrightarrow{M\Omega}, \overrightarrow{MM'})$ ne dépend pas de $M$.

$O$ est sur $\Gamma_1$ ($JO = \dfrac{a}{2}$) et $s(O) = E$, donc $\theta_0 = (\overrightarrow{O\Omega}, \overrightarrow{OE})$. Pour $M \in \Gamma_1$, $M \neq E$, le théorème de l'angle inscrit dans $\Gamma_1$ (qui contient $O$, $\Omega$, $E$, $M$) donne $(\overrightarrow{M\Omega}, \overrightarrow{ME}) = (\overrightarrow{O\Omega}, \overrightarrow{OE}) = \theta_0 \pmod \pi$. Donc $M$, $E$, $M'$ sont alignés. Si $M = E$, $M' = s(E) = B$ et la droite $(EB)$ passe par $E$.

**La droite $(MM')$ passe par le point fixe $E$.**

**c)** Construction de $M'$ : pour $M \in \Gamma_1$ distinct de $E$ et de $\Omega$, on trace la droite $(ME)$ ; $M'$ est sur cette droite et sur $\Gamma_2$. **$M'$ est donc le second point d'intersection de $(ME)$ avec $\Gamma_2$** (si $(ME)$ est tangente à $\Gamma_2$ en $E$, ce qui arrive pour $M = O$, alors $M' = E$). Pour $M = E$, $M' = s(E) = B$.

**4. a)** Le sommet est le milieu du foyer $E$ et de son projeté $F$ sur la directrice $(AD)$ : **le sommet de $(P)$ est $J$**, milieu de $[EF]$. L'axe focal est $(EF)$.

**b)** $BE = a$ et $d(B, (AD)) = AB = a$ ; $CE = a$ et $d(C, (AD)) = CD = a$. Donc $B \in (P)$ et $C \in (P)$.

**c)** La tangente en un point $N$ de $(P)$ est la médiatrice de $[EH]$, où $H$ est le projeté de $N$ sur la directrice.
- En $B$ : $H = A$ ; la médiatrice de $[AE]$ passe par $B$ et par $F$ ($FA = FE = a$) : **tangente $(BF)$**.
- En $C$ : $H = D$ ; la médiatrice de $[DE]$ passe par $C$ et par $F$ ($FD = FE = a$) : **tangente $(CF)$**.

**d)** Si une parabole de directrice $(AD)$ et de foyer $\Phi$ passe par $B$ et $C$, alors $\Phi B = d(B, (AD)) = a$ et $\Phi C = d(C, (AD)) = a$. Comme $BC = 2a$, les cercles de centres $B$ et $C$ et de rayon $a$ sont tangents en $E$, milieu de $[BC]$ : $\Phi = E$. La directrice et le foyer étant fixés, la parabole est unique : c'est $(P)$.
""", checks=[
    # a = 1 ; r : centre F, angle pi/2
    "close(I*(0 - I) + I, 1 + I) and close(I*((1 + I) - I) + I, 2*I)",
    # f(z) = i conj(z) + 1 + i : A -> E, B -> C, f o f = translation 2 + 2i
    "close(I*conjugate(1) + 1 + I, 1 + 2*I) and close(I*conjugate(I*conjugate(Rational(3, 7) + 2*I) + 1 + I) + 1 + I, Rational(3, 7) + 2*I + 2 + 2*I)",
    # composée des trois symétries en B (vérification directe)
    "close(I*conjugate(1), I) and close(1 + I - I*conjugate(0), 1 + I) and close(2 + 2*I - I*conjugate(I), 1 + 2*I)",
    # s(z) = (-1-i)z + 1 + 2i ; centre (4+3i)/5 sur Gamma1 et Gamma2 ; s(J) = K
    "close((-1 - I)*(1 + I)/2 + 1 + 2*I, 1 + I) and close((-1 - I)*(1 + I) + 1 + 2*I, 1)",
    "close(Abs((4 + 3*I)/5 - Rational(1, 2) - I), Rational(1, 2)) and close(Abs((4 + 3*I)/5 - Rational(3, 2) - I/2), sqrt(2)/2)",
    "close((-1 - I)*(Rational(1, 2) + I) + 1 + 2*I, Rational(3, 2) + I/2)",
    # (MM') passe par E pour M sur Gamma1
    "all(close(im(((1 + I) - (Rational(1, 2) + I + exp(I*th)/2))/(((-1 - I)*(Rational(1, 2) + I + exp(I*th)/2) + 1 + 2*I) - (Rational(1, 2) + I + exp(I*th)/2))), 0) for th in (Rational(1, 3), 1, 2, 4))",
])


# ═══════════════════════════════ 2017 — session normale ═══════════════════════

_add("bac-c-2017-sn-math-ex2", r"""
**Exercice 2 (6 points)**

$ABC$ est un triangle équilatéral direct de côté $4$ cm, et de cercle circonscrit $\Gamma$ ; les points $I$, $J$ et $K$ sont les milieux respectifs des segments $[BC]$, $[CA]$ et $[AB]$. On pose $A' = s_B(A)$.

**1) a)** Faire une figure illustrant les données que l'on complétera au fur et à mesure. On prendra $(AB)$ horizontale.

**b)** Montrer qu'il existe un unique antidéplacement $g$ vérifiant $g(B) = A$ et $g(A') = B$. Vérifier que $g$ est une symétrie glissante et donner sa forme réduite.

**c)** Soit $r$ la rotation qui transforme $C$ en $B$ et $J$ en $K$. Déterminer un angle et le centre de $r$.

**2)** Soit $s$ la similitude directe qui transforme $A$ en $B$ et $C$ en $I$, et on pose $h = s \circ r$.

**a)** Déterminer le rapport et une mesure de l'angle de $s$.

**b)** Soit $\Omega$ le centre de $s$. Montrer que $\Omega \in \Gamma$ et que les points $\Omega$, $A$ et $I$ sont alignés. Placer alors $\Omega$.

**c)** Déterminer la nature et les éléments caractéristiques de $h$.

**3)** Soit $M$ un point de $\Gamma$ distinct de $\Omega$ ; on pose $M' = s(M)$ et $M_1 = r(M)$.

**a)** Montrer que le triangle $\Omega MM'$ est rectangle.

**b)** Montrer que la droite $(MM')$ passe par un point fixe que l'on déterminera.

**c)** Montrer que les points $M_1$, $M$ et $M'$ sont alignés.

**4)** On pose $M_0 = A$ et pour tout $n \in \mathbb{N}$, $M_{n+1} = s(M_n)$.

**a)** Déterminer $M_1$ et construire $M_2$.

**b)** Vérifier que $M_{2017} \in (\Omega B)$.

**c)** Pour tout entier naturel $n$, on pose $L_n = M_nM_{n+1}$ et $S_n = \displaystyle\sum_{k=0}^{n} L_k$. Exprimer $S_n$ en fonction de $n$, puis déterminer $\lim\limits_{n \to +\infty} S_n$.
""", r"""
Repère orthonormé direct d'origine $A$, d'axe des abscisses $(AB)$, unité le cm : $z_A = 0$, $z_B = 4$, $z_C = 2 + 2i\sqrt 3$, $z_I = 3 + i\sqrt 3$, $z_J = 1 + i\sqrt 3$, $z_K = 2$, $z_{A'} = 8$. Le centre de $\Gamma$ est le centre de gravité $G$ : $z_G = 2 + \dfrac{2\sqrt 3}{3}i$, rayon $R = \dfrac{4\sqrt 3}{3}$.

**1) a)** Figure : triangle équilatéral $ABC$ ($[AB]$ horizontal, $C$ au-dessus), son cercle circonscrit $\Gamma$, les milieux $I, J, K$, et $A'$ sur la demi-droite $[AB)$ avec $AA' = 8$.

**b)** $BA' = 4 = AB$ et $B \neq A'$ : il existe un unique antidéplacement $g$ tel que $g(B) = A$ et $g(A') = B$. Écriture $z' = \alpha\bar z + \beta$ : $4\alpha + \beta = 0$ et $8\alpha + \beta = 4$, d'où $\alpha = 1$, $\beta = -4$ :
$$g(z) = \bar z - 4.$$
Points fixes : $x + iy = x - iy - 4$ donnerait, en partie réelle, $x = x - 4$ : c'est impossible, donc $g$ n'a aucun point fixe. Donc **$g$ est une symétrie glissante**. $z \mapsto \bar z$ est $s_{(AB)}$ et $-4$ est l'affixe de $\overrightarrow{BA}$, vecteur directeur de $(AB)$ : **forme réduite $g = t_{\overrightarrow{BA}} \circ s_{(AB)}$** (axe $(AB)$, vecteur $\overrightarrow{BA}$).

**c)** $CJ = 2 = BK$. Angle : $\dfrac{z_K - z_B}{z_J - z_C} = \dfrac{-2}{-1 - i\sqrt 3} = \dfrac{2}{1 + i\sqrt 3} = \dfrac{1 - i\sqrt 3}{2} = e^{-i\frac{\pi}{3}}$ : **angle $-\dfrac{\pi}{3}$**. La rotation de centre $A$ et d'angle $-\dfrac{\pi}{3}$ envoie $C$ sur $B$ (car $AC = AB$ et $(\overrightarrow{AC}, \overrightarrow{AB}) = -\dfrac{\pi}{3}$) et donc le milieu $J$ de $[AC]$ sur le milieu $K$ de $[AB]$ : **le centre de $r$ est $A$**.

**2) a)** $\dfrac{z_I - z_B}{z_C - z_A} = \dfrac{-1 + i\sqrt 3}{2 + 2i\sqrt 3} = \dfrac{1 + i\sqrt 3}{4} = \dfrac{1}{2}e^{i\frac{\pi}{3}}$. **Rapport $\dfrac{1}{2}$, angle $\dfrac{\pi}{3}$** ; $s(z) = \dfrac{1 + i\sqrt 3}{4}z + 4$.

**b)** $z_\Omega = \dfrac{4}{1 - \frac{1 + i\sqrt 3}{4}} = \dfrac{16}{3 - i\sqrt 3} = \dfrac{16(3 + i\sqrt 3)}{12} = 4 + \dfrac{4\sqrt 3}{3}i$.

$z_\Omega - z_G = 2 + \dfrac{2\sqrt 3}{3}i = z_G - z_A$ : $G$ est le milieu de $[A\Omega]$, donc **$\Omega$ est le point de $\Gamma$ diamétralement opposé à $A$** ; en particulier $\Omega \in \Gamma$.

$z_\Omega = \dfrac{4}{3}(3 + i\sqrt 3) = \dfrac{4}{3}z_I$ : $\Omega$, $A$, $I$ sont alignés. On place $\Omega$ à l'intersection de la droite $(AI)$ (médiane) avec $\Gamma$, autre que $A$.

**c)** $h = s \circ r$ est une similitude directe de rapport $\dfrac{1}{2}$ et d'angle $\dfrac{\pi}{3} - \dfrac{\pi}{3} = 0$ : c'est une homothétie de rapport $\dfrac{1}{2}$. $h(z) = \dfrac{1 + i\sqrt 3}{4} \cdot \dfrac{1 - i\sqrt 3}{2}z + 4 = \dfrac{1}{2}z + 4$, de point fixe $8$. **$h$ est l'homothétie de centre $A'$ et de rapport $\dfrac{1}{2}$.**

**3) a)** On pose $m = \dfrac{1 + i\sqrt 3}{4}$ : $z_{M'} - z_\Omega = m(z_M - z_\Omega)$. Alors
$$\dfrac{z_M - z_{M'}}{z_\Omega - z_{M'}} = \dfrac{(1 - m)(z_M - z_\Omega)}{-m(z_M - z_\Omega)} = 1 - \dfrac{1}{m} = 1 - (1 - i\sqrt 3) = i\sqrt 3,$$
imaginaire pur : **le triangle $\Omega MM'$ est rectangle en $M'$**.

**b)** $\dfrac{z_{M'} - z_M}{z_\Omega - z_M} = 1 - m = \dfrac{3 - i\sqrt 3}{4}$, d'argument $-\dfrac{\pi}{6}$ : l'angle $(\overrightarrow{M\Omega}, \overrightarrow{MM'}) = -\dfrac{\pi}{6}$ ne dépend pas de $M$.

Pour $M = A$ : $M' = s(A) = B$, donc $(\overrightarrow{A\Omega}, \overrightarrow{AB}) = -\dfrac{\pi}{6}$. Pour $M \in \Gamma$, $M \neq B$, le théorème de l'angle inscrit dans $\Gamma$ donne $(\overrightarrow{M\Omega}, \overrightarrow{MB}) = (\overrightarrow{A\Omega}, \overrightarrow{AB}) = -\dfrac{\pi}{6} = (\overrightarrow{M\Omega}, \overrightarrow{MM'}) \pmod \pi$, donc $M$, $B$, $M'$ sont alignés. Si $M = B$, la droite $(BM')$ passe par $B$.

**La droite $(MM')$ passe par le point fixe $B$.**

**c)** $z_{M_1} - z_M = \left(e^{-i\frac{\pi}{3}} - 1\right)z_M = e^{-i\frac{2\pi}{3}}z_M$, donc $(\overrightarrow{MA}, \overrightarrow{MM_1}) = \arg\left(-e^{-i\frac{2\pi}{3}}\right) = \dfrac{\pi}{3}$ (pour $M \neq A$ ; le triangle $AMM_1$ est équilatéral).

Par l'angle inscrit, pour $M \in \Gamma$ distinct de $A$ et $B$ : $(\overrightarrow{MA}, \overrightarrow{MB}) = (\overrightarrow{CA}, \overrightarrow{CB}) = \dfrac{\pi}{3} \pmod \pi$. Donc $(\overrightarrow{MA}, \overrightarrow{MM_1}) = (\overrightarrow{MA}, \overrightarrow{MB}) \pmod \pi$ : $M_1 \in (MB)$. Comme $M' \in (MB)$ d'après **b)**, **$M_1$, $M$ et $M'$ sont alignés** (sur la droite $(MB)$).

Cas particuliers : si $M = A$, $M_1 = A = M$ ; si $M = B$, $z_{M_1} = 2 - 2i\sqrt 3$ et $z_{M'} = 5 + i\sqrt 3$, et $\dfrac{z_{M_1} - 4}{z_{M'} - 4} = \dfrac{-2 - 2i\sqrt 3}{1 + i\sqrt 3} = -2$ est réel : alignés aussi.

**4) a)** $M_1 = s(A) = B$. $M_2 = s(B)$ : $z_{M_2} = \dfrac{1 + i\sqrt 3}{4} \times 4 + 4 = 5 + i\sqrt 3$.

Construction : $r^{-1}(B) = C$, donc $M_2 = s(B) = s \circ r(C) = h(C)$. Comme $h$ est l'homothétie de centre $A'$ et de rapport $\dfrac{1}{2}$, **$M_2$ est le milieu de $[A'C]$** (on vérifie : $\dfrac{z_{A'} + z_C}{2} = \dfrac{8 + 2 + 2i\sqrt 3}{2} = 5 + i\sqrt 3$).

**b)** $z_{M_n} - z_\Omega = m^n(z_A - z_\Omega)$ et $z_B - z_\Omega = m(z_A - z_\Omega)$, donc $\dfrac{z_{M_n} - z_\Omega}{z_B - z_\Omega} = m^{n-1} = \dfrac{1}{2^{n-1}}e^{i\frac{(n - 1)\pi}{3}}$. $M_n \in (\Omega B)$ si et seulement si $\dfrac{(n - 1)\pi}{3}$ est un multiple de $\pi$, c'est-à-dire $n \equiv 1 \pmod 3$. Or $2017 = 3 \times 672 + 1$ : **$M_{2017} \in (\Omega B)$**.

**c)** $L_n = M_nM_{n+1} = s^n(M_0)s^n(M_1) = \left(\dfrac{1}{2}\right)^n M_0M_1 = \left(\dfrac{1}{2}\right)^n AB = \dfrac{4}{2^n}$.

$S_n = \displaystyle\sum_{k=0}^{n}\dfrac{4}{2^k} = 4 \times \dfrac{1 - \left(\frac{1}{2}\right)^{n+1}}{1 - \frac{1}{2}} = 8\left(1 - \dfrac{1}{2^{n+1}}\right)$, et **$\lim\limits_{n \to +\infty} S_n = 8$**.
""", checks=[
    # g(z) = conj(z) - 4 ; r : centre A, angle -pi/3
    "close(conjugate(4) - 4, 0) and close(conjugate(8) - 4, 4) and close(exp(-I*pi/3)*(2 + 2*sqrt(3)*I), 4) and close(exp(-I*pi/3)*(1 + sqrt(3)*I), 2)",
    # s(z) = (1 + i sqrt3)/4 z + 4 : A -> B, C -> I ; centre 4 + 4sqrt3/3 i sur Gamma
    "close((1 + I*sqrt(3))/4*(2 + 2*I*sqrt(3)) + 4, 3 + I*sqrt(3)) and close(4/(1 - (1 + I*sqrt(3))/4), 4 + 4*sqrt(3)/3*I)",
    "close(Abs(4 + 4*sqrt(3)/3*I - 2 - 2*sqrt(3)/3*I), 4*sqrt(3)/3) and close(im((4 + 4*sqrt(3)/3*I)/(3 + I*sqrt(3))), 0)",
    # h = s o r : z/2 + 4
    "close((1 + I*sqrt(3))/4*exp(-I*pi/3), Rational(1, 2))",
    # triangle rectangle en M' ; angle -pi/6 ; alignements
    "close(1 - 4/(1 + I*sqrt(3)), I*sqrt(3)) and close(arg(1 - (1 + I*sqrt(3))/4), -pi/6)",
    "all(close(im((((1 + I*sqrt(3))/4*(2 + 2*sqrt(3)/3*I + 4*sqrt(3)/3*exp(I*th)) + 4) - (2 + 2*sqrt(3)/3*I + 4*sqrt(3)/3*exp(I*th)))/(4 - (2 + 2*sqrt(3)/3*I + 4*sqrt(3)/3*exp(I*th)))), 0) for th in (Rational(2, 5), 1, 2, 4))",
    "all(close(im((exp(-I*pi/3)*(2 + 2*sqrt(3)/3*I + 4*sqrt(3)/3*exp(I*th)) - (2 + 2*sqrt(3)/3*I + 4*sqrt(3)/3*exp(I*th)))/(4 - (2 + 2*sqrt(3)/3*I + 4*sqrt(3)/3*exp(I*th)))), 0) for th in (Rational(2, 5), 1, 2, 4))",
    # suite M_n : M2, M_2017 sur (Omega B), S_n -> 8
    "close((1 + I*sqrt(3))/4*4 + 4, 5 + I*sqrt(3)) and close(im(((1 + I*sqrt(3))/4)**2016), 0) and close(Sum(4/2**n, (n, 0, oo)).doit(), 8)",
])


# ═══════════════════════════════ 2016 — session complémentaire ════════════════

_add("bac-c-2016-sc-math-ex4", r"""
**Exercice 4 (5 points)**

Dans le plan orienté, on considère un triangle équilatéral direct $ABC$ de centre $G$ et de côté $a$ $(a > 0)$. $I$, $J$, $K$ et $L$ sont les milieux respectifs des segments $[BC]$, $[AC]$, $[AB]$ et $[AI]$ et $D$ le symétrique de $I$ par rapport à $J$.

**1)** Faire une figure illustrant les données précédentes que l'on complétera au fur et à mesure.

**2. a)** Montrer qu'il existe une unique rotation $r_1$ qui transforme $B$ en $C$ et $I$ en $J$.

**b)** Déterminer $r_1(K)$ et déterminer le centre et un angle de $r_1$.

**3)** Soit $r_2$ la rotation de centre $K$ et d'angle $\dfrac{\pi}{3}$.

**a)** Déterminer $r_2(B)$ et $r_2(I)$.

**b)** En déduire $r_2(C)$.

**4. a)** Montrer qu'il existe un unique antidéplacement $f$ du plan qui transforme $B$ en $C$ et $I$ en $J$.

**b)** Montrer que $f$ est une symétrie glissante et donner sa forme réduite.

**c)** Caractériser la transformation $g = f \circ r_1^{-1}$.

**5)** On considère la transformation $\sigma = r_2 \circ r_1$ et on pose $\sigma(M) = M'$.

**a)** Caractériser $\sigma$.

**b)** Montrer que si $M \neq M'$ alors la droite $(MM')$ passe par un point fixe que l'on déterminera.

**c)** En déduire que le quadrilatère $AMIM'$ est un parallélogramme.

**6)** Pour tout point $M$ du plan, on pose $r_1(M) = M_1$ et $r_2(M) = M_2$. Déterminer l'ensemble $\Gamma$ des points $M$ du plan pour lesquels les points $M$, $M_1$ et $M_2$ sont alignés (on pourra utiliser l'angle $(\overrightarrow{MG}, \overrightarrow{MK})$).
""", r"""
On prend $a$ comme unité de longueur et le repère orthonormé direct d'origine $A$ d'axe $(AB)$ : $z_A = 0$, $z_B = 1$, $z_C = \dfrac{1}{2} + i\dfrac{\sqrt{3}}{2}$, $z_G = \dfrac{1}{2} + i\dfrac{\sqrt 3}{6}$, $z_I = \dfrac{3}{4} + i\dfrac{\sqrt 3}{4}$, $z_J = \dfrac{1}{4} + i\dfrac{\sqrt 3}{4}$, $z_K = \dfrac{1}{2}$, $z_L = \dfrac{3}{8} + i\dfrac{\sqrt 3}{8}$, $z_D = 2z_J - z_I = -\dfrac{1}{4} + i\dfrac{\sqrt 3}{4}$.

**1)** Figure : triangle $ABC$, ses milieux $I, J, K$, son centre $G$, $L$ milieu de $[AI]$ et $D$ sur la droite $(IJ)$, au-delà de $J$, avec $JD = IJ = \dfrac{a}{2}$.

**2. a)** $BI = \dfrac{a}{2} = CJ$ et $B \neq I$ ; de plus $\overrightarrow{BI} \neq \overrightarrow{CJ}$. Il existe donc une unique rotation $r_1$ telle que $r_1(B) = C$ et $r_1(I) = J$.

**b)** La rotation de centre $G$ et d'angle $\dfrac{2\pi}{3}$ envoie $A \mapsto B \mapsto C \mapsto A$ ; elle envoie donc le milieu $I$ de $[BC]$ sur le milieu $J$ de $[CA]$ et le milieu $K$ de $[AB]$ sur le milieu $I$ de $[BC]$. Par unicité, **$r_1$ est la rotation de centre $G$ et d'angle $\dfrac{2\pi}{3}$**, et **$r_1(K) = I$**.

**3. a)** $KB = KI = \dfrac{a}{2}$ et le triangle $KBI$ est équilatéral direct (ses côtés valent $\dfrac{a}{2}$) : $(\overrightarrow{KB}, \overrightarrow{KI}) = \dfrac{\pi}{3}$, donc **$r_2(B) = I$**. De même $KIJ$ est équilatéral direct, donc **$r_2(I) = J$**.

**b)** $C$ est le symétrique de $B$ par rapport à $I$ ; une rotation conserve le milieu, donc $r_2(C)$ est le symétrique de $r_2(B) = I$ par rapport à $r_2(I) = J$ : **$r_2(C) = D$**.

**4. a)** $BI = CJ = \dfrac{a}{2}$ et $B \neq I$ : il existe un unique antidéplacement $f$ tel que $f(B) = C$ et $f(I) = J$.

**b)** Écriture $z' = \alpha\bar z + \beta$ : $\alpha + \beta = z_C$ et $\alpha\bar z_I + \beta = z_J$. En soustrayant, $\alpha(1 - \bar z_I) = z_C - z_J = \dfrac{1}{4} + i\dfrac{\sqrt 3}{4} = 1 - \bar z_I$, donc $\alpha = 1$ et $\beta = -\dfrac{1}{2} + i\dfrac{\sqrt 3}{2}$ :
$$f(z) = \bar z - \dfrac{1}{2} + i\dfrac{\sqrt 3}{2}.$$
Points fixes : la partie réelle donne $x = x - \dfrac{1}{2}$, impossible ; $f$ n'a pas de point fixe, c'est une **symétrie glissante**.

$f = t_{\vec u} \circ s_{\Delta}$ avec $s_\Delta(z) = \bar z + i\dfrac{\sqrt 3}{2}$, symétrie d'axe la droite $y = \dfrac{\sqrt 3}{4}$, qui est **la droite $(IJ)$**, et $\vec u$ d'affixe $-\dfrac{1}{2}$, c'est-à-dire **$\vec u = \overrightarrow{KA}$**, parallèle à $(IJ)$. Forme réduite : $f = t_{\overrightarrow{KA}} \circ s_{(IJ)}$.

**c)** $g = f \circ r_1^{-1}$ est la composée d'un antidéplacement et d'un déplacement : c'est un antidéplacement. $g(C) = f(B) = C$ et $g(J) = f(I) = J$ : $g$ fixe deux points distincts, c'est donc **la symétrie orthogonale d'axe $(CJ)$, c'est-à-dire $(AC)$**.

**5. a)** $\sigma = r_2 \circ r_1$ est un déplacement d'angle $\dfrac{2\pi}{3} + \dfrac{\pi}{3} = \pi$ : une symétrie centrale. $\sigma(A) = r_2(r_1(A)) = r_2(B) = I$, et le centre d'une symétrie centrale est le milieu de $[A\,\sigma(A)] = [AI]$ : **$\sigma$ est la symétrie centrale de centre $L$**.

**b)** Si $M \neq M'$, $L$ est le milieu de $[MM']$, donc **la droite $(MM')$ passe par le point fixe $L$**.

**c)** Les diagonales $[AI]$ et $[MM']$ du quadrilatère $AMIM'$ ont le même milieu $L$ : **$AMIM'$ est un parallélogramme** (éventuellement aplati si $M \in (AI)$).

**6)** $z_{M_1} - z_M = (e^{i\frac{2\pi}{3}} - 1)(z_M - z_G)$ avec $e^{i\frac{2\pi}{3}} - 1 = \sqrt 3\,e^{i\frac{5\pi}{6}}$, donc pour $M \neq G$ : $(\overrightarrow{MG}, \overrightarrow{MM_1}) = \dfrac{5\pi}{6} - \pi = -\dfrac{\pi}{6}$.

$z_{M_2} - z_M = (e^{i\frac{\pi}{3}} - 1)(z_M - z_K)$ avec $e^{i\frac{\pi}{3}} - 1 = e^{i\frac{2\pi}{3}}$, donc pour $M \neq K$ : $(\overrightarrow{MK}, \overrightarrow{MM_2}) = \dfrac{2\pi}{3} - \pi = -\dfrac{\pi}{3}$.

Par la relation de Chasles : $(\overrightarrow{MM_1}, \overrightarrow{MM_2}) = \dfrac{\pi}{6} + (\overrightarrow{MG}, \overrightarrow{MK}) - \dfrac{\pi}{3}$. Les trois points sont alignés si et seulement si cet angle vaut $0 \pmod \pi$, soit $(\overrightarrow{MG}, \overrightarrow{MK}) = \dfrac{\pi}{6} \pmod \pi$.

Le point $B$ vérifie $(\overrightarrow{BG}, \overrightarrow{BK}) = \dfrac{\pi}{6}$ ($(BG)$ est une bissectrice). L'ensemble des points $M$ tels que $(\overrightarrow{MG}, \overrightarrow{MK}) = \dfrac{\pi}{6} \pmod \pi$ est donc le cercle passant par $G$, $K$ et $B$, privé de $G$ et $K$. Pour $M = G$ ($M_1 = M$) et $M = K$ ($M_2 = M$), les points sont aussi alignés.

Comme $(GK) \perp (AB)$, le triangle $GKB$ est rectangle en $K$ : **$\Gamma$ est le cercle de diamètre $[GB]$**.
""", checks=[
    "close(exp(2*I*pi/3)*(1 - (Rational(1, 2) + I*sqrt(3)/6)) + Rational(1, 2) + I*sqrt(3)/6, Rational(1, 2) + I*sqrt(3)/2)",
    "close(exp(2*I*pi/3)*(Rational(1, 2) - (Rational(1, 2) + I*sqrt(3)/6)) + Rational(1, 2) + I*sqrt(3)/6, Rational(3, 4) + I*sqrt(3)/4)",
    "close(exp(I*pi/3)*(1 - Rational(1, 2)) + Rational(1, 2), Rational(3, 4) + I*sqrt(3)/4) and close(exp(I*pi/3)*(Rational(1, 2) + I*sqrt(3)/2 - Rational(1, 2)) + Rational(1, 2), -Rational(1, 4) + I*sqrt(3)/4)",
    "close(conjugate(1) - Rational(1, 2) + I*sqrt(3)/2, Rational(1, 2) + I*sqrt(3)/2) and close(conjugate(Rational(3, 4) + I*sqrt(3)/4) - Rational(1, 2) + I*sqrt(3)/2, Rational(1, 4) + I*sqrt(3)/4)",
    "close(exp(I*pi/3)*exp(2*I*pi/3), -1) and close((exp(I*pi/3)*(exp(2*I*pi/3)*(0 - (Rational(1, 2) + I*sqrt(3)/6)) + Rational(1, 2) + I*sqrt(3)/6 - Rational(1, 2)) + Rational(1, 2))/2, Rational(3, 8) + I*sqrt(3)/8)",
    "all(close(im(((exp(2*I*pi/3)*(M - (Rational(1, 2) + I*sqrt(3)/6)) + Rational(1, 2) + I*sqrt(3)/6) - M)/((exp(I*pi/3)*(M - Rational(1, 2)) + Rational(1, 2)) - M)), 0) for M in [Rational(3, 4) + I*sqrt(3)/12 + sqrt(3)/6*exp(I*th) for th in (Rational(1, 3), 1, 2, 4)])",
])


# ═══════════════════════════════ 2018 — session complémentaire ════════════════

_add("bac-c-2018-sc-math-ex3", r"""
**Exercice 3 (5 points)**

Soit $ABCD$ un carré direct de centre $O$ et de côté $a > 0$. On note $G$ le milieu du segment $[AB]$ et $E$ et $F$ les points tels que le quadrilatère $AEFG$ soit un carré direct.

**1. a)** Faire une figure illustrant les données qu'on complétera au fur et à mesure. On prendra $(AB)$ horizontale.

**b)** Montrer qu'il existe une unique rotation $r$ qui transforme $O$ en $A$ et $B$ en $O$.

**c)** Déterminer les éléments caractéristiques de $r$.

**d)** Soit $g$ l'antidéplacement défini par $g(B) = E$ et $g(O) = G$. Montrer que $g$ est une symétrie glissante et déterminer sa forme réduite.

**2. a)** Montrer qu'il existe une unique similitude directe $s$ qui transforme $C$ en $F$ et $B$ en $E$ ; déterminer le rapport et un angle de $s$.

**b)** Déterminer l'image du carré $ABCD$ par $s$ puis en déduire le centre de $s$.

**3)** Soit $h = s \circ r^{-1}$.

**a)** Montrer que $h$ est une homothétie dont on précisera le rapport.

**b)** Soit $I$ le centre de $h$. Montrer que $I$ est le barycentre du système $\{(O, 1) ; (E, 2)\}$. Placer $I$.

**c)** Pour tout point $M$ du plan, autre que $I$, on pose $M' = r(M)$ et $M'' = s(M)$. Montrer que la droite $(M'M'')$ passe par un point fixe que l'on précisera.

**4)** Soit $\Gamma$ l'hyperbole de foyers $O$ et $F$, qui passe par le point $J$, projeté orthogonal de $I$ sur $(OF)$.

**a)** Déterminer les coordonnées des points $O$, $E$, $I$ et $J$ dans le repère $\left(G ; \overrightarrow{GB}, \overrightarrow{GO}\right)$.

**b)** Écrire l'équation de $\Gamma$ dans ce repère.

**c)** Déterminer les sommets, les asymptotes et l'excentricité de $\Gamma$.

**d)** Construire $\Gamma$.
""", r"""
On prend $a$ comme unité de longueur, repère orthonormé direct d'origine $A$, d'axes $(AB)$ et $(AD)$ : $z_A = 0$, $z_B = 1$, $z_C = 1 + i$, $z_D = i$, $z_O = \dfrac{1 + i}{2}$, $z_G = \dfrac{1}{2}$.

$AEFG$ est un carré direct : $z_G - z_A = i(z_E - z_A)$, donc $z_E = -\dfrac{i}{2}$ et $z_F = z_E + z_G = \dfrac{1}{2} - \dfrac{i}{2}$ (le petit carré est sous $[AG]$).

**1. a)** Figure : carré $ABCD$ ($[AB]$ horizontal, $C$ et $D$ au-dessus), $O$ son centre, $G$ milieu de $[AB]$ et le carré $AEFG$ de côté $\dfrac{a}{2}$ sous $[AG]$.

**b)** $OB = AO = \dfrac{a\sqrt 2}{2}$ et $O \neq B$ ; de plus $\overrightarrow{OB} \neq \overrightarrow{AO}$. Il existe une unique rotation $r$ telle que $r(O) = A$ et $r(B) = O$.

**c)** Angle : $\dfrac{z_O - z_A}{z_B - z_O} = \dfrac{\frac{1 + i}{2}}{\frac{1 - i}{2}} = i$ : **angle $\dfrac{\pi}{2}$**. $r(z) = iz + b$ et $r(O) = A$ donne $b = -i\dfrac{1 + i}{2} = \dfrac{1 - i}{2}$. Centre : $\dfrac{b}{1 - i} = \dfrac{1}{2} = z_G$. **$r$ est la rotation de centre $G$ et d'angle $\dfrac{\pi}{2}$** (en effet $GO = GA = GB$ et $(GO) \perp (AB)$).

**d)** Écriture $z' = \alpha\bar z + \beta$ : $\alpha + \beta = -\dfrac{i}{2}$ et $\alpha\dfrac{1 - i}{2} + \beta = \dfrac{1}{2}$. En soustrayant, $\alpha\dfrac{1 + i}{2} = -\dfrac{1 + i}{2}$, donc $\alpha = -1$ et $\beta = 1 - \dfrac{i}{2}$ :
$$g(z) = -\bar z + 1 - \dfrac{i}{2}.$$
Points fixes : $x + iy = -x + iy + 1 - \dfrac{i}{2}$ donnerait $y = y - \dfrac{1}{2}$ en partie imaginaire : impossible. $g$ est une **symétrie glissante**.

$z \mapsto -\bar z + 1$ est la symétrie d'axe la droite $x = \dfrac{1}{2}$, c'est-à-dire **$(GO)$** (médiatrice de $[AB]$), et $-\dfrac{i}{2}$ est l'affixe de $\overrightarrow{AE}$, vecteur directeur de $(GO)$. **Forme réduite : $g = t_{\overrightarrow{AE}} \circ s_{(GO)}$.**

**2. a)** $C \neq B$ et $F \neq E$ : il existe une unique similitude directe $s$ telle que $s(C) = F$ et $s(B) = E$. $\dfrac{z_E - z_F}{z_B - z_C} = \dfrac{-\frac{1}{2}}{-i} = -\dfrac{i}{2}$ : **rapport $\dfrac{1}{2}$, angle $-\dfrac{\pi}{2}$** ; $s(z) = -\dfrac{i}{2}z + c$ avec $s(B) = E$ : $-\dfrac{i}{2} + c = -\dfrac{i}{2}$, donc $c = 0$ et $s(z) = -\dfrac{i}{2}z$.

**b)** $s(A) = 0 = A$, $s(B) = E$, $s(C) = -\dfrac{i}{2}(1 + i) = \dfrac{1 - i}{2} = F$, $s(D) = \dfrac{1}{2} = G$. **L'image du carré $ABCD$ est le carré $AEFG$.** $s(A) = A$ : **le centre de $s$ est $A$**.

**3. a)** $h = s \circ r^{-1}$ est une similitude directe de rapport $\dfrac{1}{2}$ et d'angle $-\dfrac{\pi}{2} - \dfrac{\pi}{2} = -\pi$ : **$h$ est une homothétie de rapport $-\dfrac{1}{2}$**.

**b)** $h(z) = -\dfrac{i}{2}\left(\dfrac{z - \frac{1}{2}}{i} + \dfrac{1}{2}\right)$, soit $h(z) = -\dfrac{1}{2}z + \dfrac{1 - i}{4}$. Centre : $z_I = \dfrac{\frac{1 - i}{4}}{1 + \frac{1}{2}} = \dfrac{1 - i}{6}$. Et $\dfrac{z_O + 2z_E}{3} = \dfrac{\frac{1 + i}{2} - i}{3} = \dfrac{1 - i}{6}$ : **$I = \text{bar}\{(O, 1) ; (E, 2)\}$**, situé sur $[OE]$ au tiers en partant de $E$.

**c)** $M'' = s(M) = h \circ r(M) = h(M')$. $h$ est une homothétie de centre $I$, donc $I$, $M'$ et $h(M') = M''$ sont alignés : **lorsque $M' \neq M''$, la droite $(M'M'')$ passe par le point fixe $I$**.

**4. a)** Dans le repère $\left(G ; \overrightarrow{GB}, \overrightarrow{GO}\right)$ (orthonormé, d'unité $\dfrac{a}{2}$), le point d'affixe $z$ a pour coordonnées $X = 2\left(\text{Re}(z) - \dfrac{1}{2}\right)$ et $Y = 2\,\text{Im}(z)$ :
$$O(0 ; 1), \quad E(-1 ; -1), \quad I\left(-\dfrac{2}{3} ; -\dfrac{1}{3}\right), \quad F(0 ; -1).$$
$(OF)$ est l'axe $X = 0$, donc le projeté de $I$ est **$J\left(0 ; -\dfrac{1}{3}\right)$**.

**b)** Les foyers $O(0 ; 1)$ et $F(0 ; -1)$ ont pour milieu $G$ : centre $G$, axe focal $(GO)$, $c = 1$. $J$ est sur l'axe focal, c'est donc un sommet : $a' = GJ = \dfrac{1}{3}$, et $b'^2 = c^2 - a'^2 = \dfrac{8}{9}$.
$$\Gamma : \dfrac{Y^2}{\frac{1}{9}} - \dfrac{X^2}{\frac{8}{9}} = 1, \quad \text{soit} \quad 9Y^2 - \dfrac{9}{8}X^2 = 1.$$

**c)** **Sommets** : $J\left(0 ; -\dfrac{1}{3}\right)$ et $J'\left(0 ; \dfrac{1}{3}\right)$. **Asymptotes** : $Y = \pm\dfrac{a'}{b'}X = \pm\dfrac{1/3}{2\sqrt 2/3}X$, soit $Y = \dfrac{\sqrt 2}{4}X$ et $Y = -\dfrac{\sqrt 2}{4}X$. **Excentricité** : $e = \dfrac{c}{a'} = 3$.

**d)** Construction : on place $G$, les foyers $O$ et $F$, les sommets $J$ et $J'$, on trace les asymptotes passant par $G$, puis les deux branches, qui passent par $J$ et $J'$ et s'ouvrent vers le haut et vers le bas en se rapprochant des asymptotes.
""", checks=[
    "close(I*(1 + I)/2 + (1 - I)/2, 0) and close(I*1 + (1 - I)/2, (1 + I)/2) and close((1 - I)/2/(1 - I), Rational(1, 2))",
    "close(-conjugate(1) + 1 - I/2, -I/2) and close(-conjugate((1 + I)/2) + 1 - I/2, Rational(1, 2))",
    "close(-I/2*(1 + I), (1 - I)/2) and close(-I/2*I, Rational(1, 2)) and close(-I/2*1, -I/2)",
    "close(-I/2*(((Rational(2, 7) + I) - Rational(1, 2))/I + Rational(1, 2)), -(Rational(2, 7) + I)/2 + (1 - I)/4) and close(((1 + I)/2 - I)/3, (1 - I)/6)",
    "close(Abs((1 - I)/6 - (-(1 - I)/6/2 + (1 - I)/4)), 0)",
    "close(9*Rational(1, 9) - Rational(9, 8)*0, 1) and close(Abs(Rational(4, 3) - Rational(2, 3)), 2*Rational(1, 3)) and close(sqrt(1 - Rational(1, 9)), 2*sqrt(2)/3) and close(1/(Rational(1, 3)), 3)",
])


# ═══════════════════════════════ 2018 — session normale ═══════════════════════

_add("bac-c-2018-sn-math-ex3", r"""
**Exercice 3 (4 points)**

Soit $ABCD$ un parallélogramme tel que $\left(\overrightarrow{AB}, \overrightarrow{AD}\right) = \dfrac{\pi}{4}$ et $AB = 2AD$. On définit les points $E$, $F$, $G$ et $H$ tels que $AFEB$ et $ADGH$ soient des carrés directs. Soient $I$, $J$ et $K$ les milieux respectifs des segments $[EC]$, $[CG]$ et $[GA]$.

**1°** Représenter les données précédentes sur une figure qui sera complétée au fur et à mesure.

**2°** Soit $R_A$ la rotation de centre $A$ et d'angle $\dfrac{\pi}{2}$, $T$ la translation de vecteur $\overrightarrow{BC}$ et $f = T \circ R_A$.

**a)** Quelle est la nature de $f$ ?

**b)** Déterminer $f(D)$ puis caractériser $f$. Quelle est l'image du point $F$ par $f$ ?

**c)** Justifier que les segments $[DF]$ et $[CG]$ sont perpendiculaires et de même longueur.

**3° a)** Comparer les vecteurs $\overrightarrow{DF}$ et $\overrightarrow{CE}$ puis en déduire que le triangle $ECG$ est rectangle isocèle direct en $C$.

**b)** Montrer qu'il existe un unique antidéplacement $g$ qui transforme $E$ en $C$ et $C$ en $G$.

**c)** Vérifier que $g$ est une symétrie glissante dont on donnera la forme réduite.

**4°** Soit $S$ la similitude directe qui transforme $B$ en $A$ et $A$ en $D$.

**a)** Déterminer le rapport de $S$ et une mesure de l'angle de $S$.

**b)** Montrer que le centre $\Omega$ de $S$ appartient aux cercles $\Gamma_1$ et $\Gamma_2$ circonscrits respectivement aux carrés $AFEB$ et $ADGH$. Placer $\Omega$.

**c)** Montrer que $S(F) = G$ puis en déduire que $S(\Gamma_1) = \Gamma_2$.

**d)** Soit $M$ un point de $\Gamma_1$ et $M' = S(M)$. Montrer que les points $A$, $M$ et $M'$ sont alignés.
""", r"""
On prend $AD$ comme unité, repère orthonormé direct d'origine $A$ d'axe $(AB)$ ; on note $w = e^{i\frac{\pi}{4}} = \dfrac{\sqrt 2}{2}(1 + i)$. Alors $z_B = 2$, $z_D = w$, $z_C = z_B + z_D = 2 + w$.

$AFEB$ direct : $z_B = i z_F$, donc $z_F = -2i$ et $z_E = z_F + z_B = 2 - 2i$ (le carré est sous $[AB]$). $ADGH$ direct : $z_H = i z_D = iw$ et $z_G = z_D + z_H = (1 + i)w = i\sqrt 2$.

*Remarque : le sujet numérote deux fois « a) » dans la question 2° ; on lit a), b), c).*

**1°** Figure : parallélogramme $ABCD$ (angle de $45°$ en $A$), carré $AFEB$ de côté $2$ sous $[AB]$, carré $ADGH$ de côté $1$ à gauche de $[AD]$, et les milieux $I$, $J$, $K$.

**2° a)** $f = T \circ R_A$ est un déplacement d'angle $\dfrac{\pi}{2}$ (une translation ne change pas l'angle) : **$f$ est une rotation d'angle $\dfrac{\pi}{2}$**.

**b)** $R_A(D) = H$ et $\overrightarrow{BC} = \overrightarrow{AD} = \overrightarrow{HG}$, donc $f(D) = T(H) = G$. Le centre $\omega$ vérifie $\omega D = \omega G$ et $(\overrightarrow{\omega D}, \overrightarrow{\omega G}) = \dfrac{\pi}{2}$ : c'est le centre du carré direct $ADGH$, c'est-à-dire le milieu $K$ de $[AG]$. **$f$ est la rotation de centre $K$ et d'angle $\dfrac{\pi}{2}$.**

$R_A(F) = B$ (car $AFEB$ est un carré direct) et $T(B) = C$ : **$f(F) = C$**.

**c)** $f(D) = G$ et $f(F) = C$, donc $f$ transforme le segment $[DF]$ en $[GC]$ : une rotation conserve les longueurs, donc $DF = GC$, et l'angle $(\overrightarrow{DF}, \overrightarrow{GC}) = \dfrac{\pi}{2}$ : **$[DF]$ et $[CG]$ sont perpendiculaires et de même longueur**.

**3° a)** $\overrightarrow{CE} = \overrightarrow{CB} + \overrightarrow{BE} = \overrightarrow{DA} + \overrightarrow{AF} = \overrightarrow{DF}$ (car $\overrightarrow{CB} = \overrightarrow{DA}$ et $\overrightarrow{BE} = \overrightarrow{AF}$). Donc $CE = DF = CG$ et $(\overrightarrow{CE}, \overrightarrow{GC}) = (\overrightarrow{DF}, \overrightarrow{GC}) = \dfrac{\pi}{2}$, d'où $(\overrightarrow{CG}, \overrightarrow{CE}) = \dfrac{\pi}{2}$ : **le triangle $ECG$ est rectangle isocèle en $C$**, et direct.

**b)** $EC = CG$ et $E \neq C$ : il existe un unique antidéplacement $g$ tel que $g(E) = C$ et $g(C) = G$.

**c)** Si $g$ était une symétrie orthogonale, on aurait $g(C) = g(g(E)) = E$, or $g(C) = G \neq E$. Un antidéplacement qui n'est pas une symétrie orthogonale est une **symétrie glissante**.

Pour une symétrie glissante, le milieu de $[M\,g(M)]$ est sur l'axe : les milieux $I$ de $[EC]$ et $J$ de $[CG]$ sont sur l'axe, qui est **la droite $(IJ)$**. Le vecteur $\vec u$ vérifie $g \circ g = t_{2\vec u}$ ; $g \circ g(E) = G$, donc $2\vec u = \overrightarrow{EG}$ et $\vec u = \dfrac{1}{2}\overrightarrow{EG} = \overrightarrow{IJ}$ (théorème des milieux dans $ECG$), qui dirige bien $(IJ)$. **Forme réduite : $g = t_{\overrightarrow{IJ}} \circ s_{(IJ)}$.**

**4° a)** Rapport : $\dfrac{AD}{BA} = \dfrac{1}{2}$. Angle : $(\overrightarrow{BA}, \overrightarrow{AD}) = (\overrightarrow{BA}, \overrightarrow{AB}) + (\overrightarrow{AB}, \overrightarrow{AD}) = \pi + \dfrac{\pi}{4} = -\dfrac{3\pi}{4} \pmod{2\pi}$. **Rapport $\dfrac{1}{2}$, angle $-\dfrac{3\pi}{4}$.**

**b)** $\Gamma_1$ est le cercle de diamètre $[AE]$ (diagonale du carré $AFEB$), $\Gamma_2$ le cercle de diamètre $[AG]$ (diagonale du carré $ADGH$).

$S(B) = A$ et $S(A) = D$ donnent $(\overrightarrow{\Omega B}, \overrightarrow{\Omega A}) = -\dfrac{3\pi}{4}$ et $(\overrightarrow{\Omega A}, \overrightarrow{\Omega D}) = -\dfrac{3\pi}{4}$.

Dans le carré $AFEB$ : $(\overrightarrow{EB}, \overrightarrow{EA}) = \dfrac{\pi}{4}$, et $-\dfrac{3\pi}{4} \equiv \dfrac{\pi}{4} \pmod \pi$ ; donc $(\overrightarrow{\Omega B}, \overrightarrow{\Omega A}) = (\overrightarrow{EB}, \overrightarrow{EA}) \pmod \pi$ : $\Omega$, $E$, $A$, $B$ sont cocycliques, **$\Omega \in \Gamma_1$**.

Dans le carré $ADGH$ : $(\overrightarrow{GA}, \overrightarrow{GD}) = \dfrac{\pi}{4} \equiv -\dfrac{3\pi}{4} \pmod \pi$ ; donc $\Omega$, $G$, $A$, $D$ sont cocycliques, **$\Omega \in \Gamma_2$**.

$\Omega \neq A$ (car $S(A) = D \neq A$) et les deux cercles passent par $A$ : **$\Omega$ est le second point d'intersection de $\Gamma_1$ et $\Gamma_2$**.

**c)** Écriture complexe : $S(z) = mz + p$ avec $S(B) = A$ et $S(A) = D$, d'où $p = w$ et $2m + w = 0$, soit $m = -\dfrac{w}{2}$ et $S(z) = -\dfrac{w}{2}z + w$. Alors $S(F) = -\dfrac{w}{2}(-2i) + w = (1 + i)w = z_G$ : **$S(F) = G$**.

Ainsi $S$ transforme $A$, $F$ et $B$ en $D$, $G$ et $A$ : l'image du carré $AFEB$ est le carré $ADGH$ (une similitude transforme un carré en carré).

$S(\Gamma_1)$ est le cercle circonscrit à l'image du carré $AFEB$, c'est-à-dire au carré $ADGH$ : **$S(\Gamma_1) = \Gamma_2$**.

**d)** $M' = S(M) \in \Gamma_2$. L'angle $\theta_0 = (\overrightarrow{M\Omega}, \overrightarrow{MM'})$ ne dépend pas de $M$ (le triangle $\Omega MM'$ reste semblable à lui-même). Pour $M = B$, $M' = A$ : $\theta_0 = (\overrightarrow{B\Omega}, \overrightarrow{BA})$. Pour $M \in \Gamma_1$, $M \neq A$, l'angle inscrit donne $(\overrightarrow{M\Omega}, \overrightarrow{MA}) = (\overrightarrow{B\Omega}, \overrightarrow{BA}) = \theta_0 \pmod \pi$, donc $M$, $A$, $M'$ sont alignés. Si $M = A$, c'est immédiat. **$A$, $M$ et $M'$ sont alignés.**
""", checks=[
    "close(I*sqrt(2)/2*(1 + I) + sqrt(2)/2*(1 + I), sqrt(2)*I) and close(I*(-2*I) + sqrt(2)/2*(1 + I), 2 + sqrt(2)/2*(1 + I))",
    "close(I*(sqrt(2)/2*(1 + I) - sqrt(2)*I/2) + sqrt(2)*I/2, sqrt(2)*I)",
    "close((2 - 2*I) - (2 + sqrt(2)/2*(1 + I)), -2*I - sqrt(2)/2*(1 + I)) and close((sqrt(2)*I - (2 + sqrt(2)/2*(1 + I)))/((2 - 2*I) - (2 + sqrt(2)/2*(1 + I))), -I)",
    "close(-sqrt(2)/4*(1 + I)*2 + sqrt(2)/2*(1 + I), 0) and close(-sqrt(2)/4*(1 + I)*(-2*I) + sqrt(2)/2*(1 + I), sqrt(2)*I) and close(arg(-sqrt(2)/4*(1 + I)), -3*pi/4)",
    "close(Abs(sqrt(2)/2*(1 + I)/(1 + sqrt(2)/4*(1 + I)) - (1 - I)), sqrt(2)) and close(Abs(sqrt(2)/2*(1 + I)/(1 + sqrt(2)/4*(1 + I)) - sqrt(2)*I/2), sqrt(2)/2)",
    "all(close(im((-sqrt(2)/4*(1 + I)*M + sqrt(2)/2*(1 + I) - M)/(0 - M)), 0) for M in [1 - I + sqrt(2)*exp(I*th) for th in (Rational(1, 3), 1, 2, 4)])",
])


# ═══════════════════════════════ 2019 — session complémentaire ════════════════

_add("bac-c-2019-sc-math-ex3", r"""
**Exercice 3**

On considère un triangle $ABC$ rectangle isocèle direct en $A$. On définit les milieux respectifs $I$, $J$, $K$ et $O$ des segments $[AB]$, $[BC]$, $[CA]$ et $[AJ]$. Soit $D$ le symétrique de $A$ par rapport à $J$.

**1)** Placer les données précédentes sur une figure qui sera complétée au fur et à mesure.

**2)** On considère l'antidéplacement $f$ qui transforme $K$ en $J$ et $I$ en $D$. Vérifier que $f$ est une symétrie glissante et donner sa forme réduite.

**3. a)** Montrer qu'il existe une unique similitude directe $S$ qui transforme $A$ en $I$ et $B$ en $J$.

**b)** Déterminer le rapport et une mesure de l'angle de $S$.

**c)** Montrer que le centre $\Omega$ de $S$ appartient aux cercles circonscrits aux triangles $AOI$ et $BIJ$. En déduire que $\Omega \in (BO)$.

**d)** Déterminer $S(C)$ et en déduire que les points $\Omega$, $C$ et $I$ sont alignés.

**e)** Trouver deux réels $a$ et $b$ tels que $\Omega = \text{bar}\{(C, a) ; (I, b)\}$.

**4)** Soit $h$ l'homothétie de centre $\Omega$ qui transforme $O$ en $B$ et soit $g = h \circ S$.

**a)** Montrer que $h(I) = C$ et en déduire le rapport de $h$.

**b)** Donner la nature et les éléments caractéristiques de $g$ et déterminer $g(A)$ et $g(I)$.

**c)** Déterminer l'image du carré $AIJK$ par $g$ et en déduire que la droite $(\Omega D)$ passe par le milieu $L$ du segment $[AI]$.
""", r"""
On prend le repère orthonormé direct $\left(A ; \overrightarrow{AI}, \overrightarrow{AK}\right)$ (l'unité est $AI = \dfrac{AB}{2}$) : $z_A = 0$, $z_B = 2$, $z_C = 2i$, $z_I = 1$, $z_J = 1 + i$, $z_K = i$, $z_O = \dfrac{1 + i}{2}$, $z_D = 2z_J - z_A = 2 + 2i$. $AIJK$ est un carré et $ABDC$ aussi.

**1)** Figure : triangle $ABC$ rectangle isocèle en $A$ ($[AB]$ horizontal, $C$ au-dessus de $A$), le carré $AIJK$, $O$ milieu de $[AJ]$ et $D$ qui complète le carré $ABDC$.

**2)** Écriture $z' = \alpha\bar z + \beta$ : $f(K) = J$ donne $\alpha\,\overline{i} + \beta = 1 + i$, soit $-i\alpha + \beta = 1 + i$ ; $f(I) = D$ donne $\alpha + \beta = 2 + 2i$. En soustrayant : $(1 + i)\alpha = 1 + i$, donc $\alpha = 1$ et $\beta = 1 + 2i$ :
$$f(z) = \bar z + 1 + 2i.$$
Points fixes : $x - iy + 1 + 2i = x + iy$ donne, en parties réelles, $x + 1 = x$ : impossible. $f$ n'a pas de point fixe, c'est donc une **symétrie glissante**.

$z \mapsto \bar z + 2i$ est la symétrie d'axe la droite $y = 1$, c'est-à-dire $(KJ)$, et $1$ est l'affixe de $\overrightarrow{AI}$, qui dirige $(KJ)$. **Forme réduite : $f = t_{\overrightarrow{AI}} \circ s_{(KJ)}$.**

**3. a)** $A \neq B$ et $I \neq J$ : il existe une unique similitude directe $S$ telle que $S(A) = I$ et $S(B) = J$.

**b)** $S(z) = mz + p$ : $S(A) = I$ donne $p = 1$ ; $S(B) = J$ donne $2m + 1 = 1 + i$, donc $m = \dfrac{i}{2}$ et $S(z) = \dfrac{i}{2}z + 1$. **Rapport $\dfrac{1}{2}$, angle $\dfrac{\pi}{2}$.**

Centre : $z_\Omega = \dfrac{1}{1 - \frac{i}{2}} = \dfrac{2}{2 - i} = \dfrac{4 + 2i}{5}$.

**c)** $S(A) = I$ donne $(\overrightarrow{\Omega A}, \overrightarrow{\Omega I}) = \dfrac{\pi}{2}$ : $\Omega$ est sur le cercle de diamètre $[AI]$. Or $\overrightarrow{OA}$ et $\overrightarrow{OI}$ sont orthogonaux (diagonales du carré $AIJK$), donc ce cercle est le cercle circonscrit au triangle $AOI$ : **$\Omega$ appartient au cercle circonscrit à $AOI$**.

De même $S(B) = J$ donne $(\overrightarrow{\Omega B}, \overrightarrow{\Omega J}) = \dfrac{\pi}{2}$, et le triangle $BIJ$ est rectangle en $I$ : **$\Omega$ appartient au cercle de diamètre $[BJ]$, circonscrit à $BIJ$**.

Angles inscrits (modulo $\pi$) : dans le cercle $AOI$, $(\overrightarrow{\Omega O}, \overrightarrow{\Omega A}) = (\overrightarrow{IO}, \overrightarrow{IA}) = \dfrac{\pi}{4}$ ; dans le cercle $BIJ$, $(\overrightarrow{\Omega I}, \overrightarrow{\Omega B}) = (\overrightarrow{JI}, \overrightarrow{JB}) = \dfrac{\pi}{4}$. Donc
$$(\overrightarrow{\Omega O}, \overrightarrow{\Omega B}) = \dfrac{\pi}{4} + \dfrac{\pi}{2} + \dfrac{\pi}{4} = \pi \pmod \pi,$$
**$\Omega$, $O$ et $B$ sont alignés : $\Omega \in (BO)$**. (Vérification : $\dfrac{z_B - z_\Omega}{z_O - z_\Omega} = \dfrac{\frac{6 - 2i}{5}}{\frac{-3 + i}{10}} = -4$, réel.)

**d)** $S(C) = \dfrac{i}{2}(2i) + 1 = 0$ : **$S(C) = A$**. Alors $(\overrightarrow{\Omega C}, \overrightarrow{\Omega A}) = \dfrac{\pi}{2}$ et $(\overrightarrow{\Omega A}, \overrightarrow{\Omega I}) = \dfrac{\pi}{2}$, d'où $(\overrightarrow{\Omega C}, \overrightarrow{\Omega I}) = \pi$ : **$\Omega$, $C$ et $I$ sont alignés** ($\Omega$ est entre $C$ et $I$).

**e)** $\Omega I = \dfrac{1}{2}\Omega A = \dfrac{1}{4}\Omega C$ et $\overrightarrow{\Omega C}$, $\overrightarrow{\Omega I}$ sont de sens contraires : $\overrightarrow{\Omega C} = -4\,\overrightarrow{\Omega I}$, soit $\overrightarrow{\Omega C} + 4\,\overrightarrow{\Omega I} = \vec 0$. **$\Omega = \text{bar}\{(C, 1) ; (I, 4)\}$** ($a = 1$, $b = 4$, ou tout couple proportionnel). Vérification : $\dfrac{2i + 4}{5} = z_\Omega$.

**4. a)** $\overrightarrow{BC} = -2 + 2i = -4 \times \dfrac{1 - i}{2} = -4\,\overrightarrow{OI}$, donc $(BC) \parallel (OI)$. L'image de $I$ par $h$ est sur la droite $(\Omega I)$ et sur la parallèle à $(OI)$ passant par $h(O) = B$, c'est-à-dire $(BC)$ ; or $(\Omega I)$ coupe $(BC)$ en $C$ (question 3. d). Donc **$h(I) = C$**.

Rapport : $\overrightarrow{\Omega C} = -4\,\overrightarrow{\Omega I}$, donc **$h$ a pour rapport $-4$** (on a aussi $\overrightarrow{BC} = -4\,\overrightarrow{OI}$). Écriture : $h(z) = z_\Omega - 4(z - z_\Omega) = 5z_\Omega - 4z = 4 + 2i - 4z$.

**b)** $g = h \circ S$ est la composée de deux similitudes directes de même centre $\Omega$ : **$g$ est la similitude directe de centre $\Omega$, de rapport $4 \times \dfrac{1}{2} = 2$ et d'angle $\pi + \dfrac{\pi}{2} = -\dfrac{\pi}{2} \pmod{2\pi}$**.

$g(A) = h(S(A)) = h(I) = C$. $S(I) = \dfrac{i}{2} + 1$ et $h\left(1 + \dfrac{i}{2}\right) = 4 + 2i - 4 - 2i = 0$ : **$g(A) = C$ et $g(I) = A$**.

**c)** $S(J) = \dfrac{i}{2}(1 + i) + 1 = \dfrac{1 + i}{2} = z_O$, donc $g(J) = h(O) = B$. $S(K) = \dfrac{i}{2} \cdot i + 1 = \dfrac{1}{2} = z_L$, donc $g(K) = h(L) = 4 + 2i - 2 = 2 + 2i = z_D$.

**L'image du carré $AIJK$ par $g$ est le carré $CABD$.**

$g(K) = h(S(K)) = h(L) = D$ : $D$ est l'image de $L$ par l'homothétie $h$ de centre $\Omega$, donc **$\Omega$, $L$ et $D$ sont alignés : la droite $(\Omega D)$ passe par $L$**.
""", checks=[
    "close(conjugate(I) + 1 + 2*I, 1 + I) and close(conjugate(1) + 1 + 2*I, 2 + 2*I)",
    "close(I/2*0 + 1, 1) and close(I/2*2 + 1, 1 + I) and close(1/(1 - I/2), (4 + 2*I)/5)",
    "close(Abs((4 + 2*I)/5 - Rational(1, 2)), Rational(1, 2)) and close(Abs((4 + 2*I)/5 - (3 + I)/2), Abs(2 - (3 + I)/2))",
    "close((2 - (4 + 2*I)/5)/((1 + I)/2 - (4 + 2*I)/5), -4) and close(I/2*2*I + 1, 0)",
    "close((2*I + 4*1)/5, (4 + 2*I)/5) and close(2*I - (4 + 2*I)/5, -4*(1 - (4 + 2*I)/5))",
    "close(4 + 2*I - 4*1, 2*I) and close(4 + 2*I - 4*(1 + I/2), 0) and close(4 + 2*I - 4*(1 + I)/2, 2) and close(4 + 2*I - 4*Rational(1, 2), 2 + 2*I)",
])


# ═══════════════════════════════ 2019 — session normale ═══════════════════════

_add("bac-c-2019-sn-math-ex4", r"""
**Exercice 4 (4 points)**

On considère un triangle équilatéral direct $ABC$ de côté $a$ ($a > 0$). Soient $D$, $E$ et $F$ les milieux respectifs des côtés $[BC]$, $[CA]$ et $[AB]$. On construit le carré direct $AGHD$ de centre $O$.

Soient $I$, $J$ et $K$ les milieux respectifs des segments $[EC]$, $[GH]$ et $[AD]$.

**1)** Faire une figure illustrant les données qu'on complétera au fur et à mesure.

**2. a)** Montrer qu'il existe un unique antidéplacement $f$ qui transforme $A$ en $C$ et $E$ en $D$.

**b)** Montrer que $f$ est une symétrie glissante et donner sa forme réduite.

**3. a)** Montrer qu'il existe une unique rotation $r$ transformant $H$ en $B$ et $D$ en $E$. Préciser son angle. Soit $\Omega$ son centre.

**b)** Montrer que $\Omega$ appartient à la droite $(CF)$ et au cercle de diamètre $[AB]$.

**c)** En utilisant les angles $\left(\overrightarrow{D\Omega}, \overrightarrow{DE}\right)$ et $\left(\overrightarrow{DE}, \overrightarrow{DG}\right)$, montrer que $\Omega \in (DG)$. Placer $\Omega$.

**4. a)** Montrer qu'il existe une similitude directe $S$ et une seule qui transforme $B$ en $D$ et $D$ en $I$.

**b)** Soit $S'$ la similitude directe de centre $A$, de rapport $\dfrac{\sqrt 3}{2}$ et d'angle $\dfrac{\pi}{6}$. Déterminer $S'(B)$ et $S'(D)$. Caractériser $S$.

**5)** On considère la suite $(M_n)$ définie par $M_0 = B$ et $M_{n+1} = S(M_n)$.

**a)** Démontrer que le triangle $AM_nM_{n+1}$ est rectangle.

**b)** Déterminer la nature du triangle $ABM_{2019}$ et calculer son aire en fonction de $a$.
""", r"""
On prend $a$ comme unité et le repère orthonormé direct d'origine $A$ d'axe $(AB)$ : $z_A = 0$, $z_B = 1$, $z_C = e^{i\frac{\pi}{3}} = \dfrac{1}{2} + i\dfrac{\sqrt{3}}{2}$, $z_D = \dfrac{3}{4} + \dfrac{\sqrt 3}{4}i$, $z_E = \dfrac{1}{4} + \dfrac{\sqrt 3}{4}i$, $z_F = \dfrac{1}{2}$, $z_I = \dfrac{3}{4}z_C = \dfrac{3}{8} + \dfrac{3\sqrt 3}{8}i$.

$AGHD$ carré direct : $z_D = i z_G$, donc $z_G = -iz_D = \dfrac{\sqrt 3}{4} - \dfrac{3}{4}i$ et $z_H = z_G + z_D$. Le carré a pour côté $AD = \dfrac{\sqrt 3}{2}$ et se trouve à droite de $[AD]$.

**1)** Figure : triangle équilatéral $ABC$ ($[AB]$ horizontal), les milieux $D$, $E$, $F$, le carré $AGHD$ construit sur $[AD]$ du côté de $B$ (en dessous de $(AD)$), et les points $I$, $J$, $K$.

**2. a)** $AE = \dfrac{a}{2} = CD$ et $A \neq E$ : il existe un unique antidéplacement $f$ tel que $f(A) = C$ et $f(E) = D$.

**b)** Écriture $z' = \alpha\bar z + \beta$ : $f(A) = C$ donne $\beta = z_C$ ; $f(E) = D$ donne $\alpha\bar z_E + z_C = z_D$, soit $\alpha\left(\dfrac{1}{4} - \dfrac{\sqrt 3}{4}i\right) = \dfrac{1}{4} - \dfrac{\sqrt 3}{4}i$, donc $\alpha = 1$ :
$$f(z) = \bar z + \dfrac{1}{2} + \dfrac{\sqrt 3}{2}i.$$
Points fixes : $x - iy + \dfrac{1}{2} + \dfrac{\sqrt 3}{2}i = x + iy$ donne, en parties réelles, $x + \dfrac{1}{2} = x$ : impossible. $f$ est un antidéplacement sans point fixe : c'est une **symétrie glissante**.

$z \mapsto \bar z + \dfrac{\sqrt 3}{2}i$ est la symétrie d'axe la droite $y = \dfrac{\sqrt 3}{4}$, qui est la droite $(ED)$ ; $\dfrac{1}{2}$ est l'affixe de $\overrightarrow{AF}$, qui dirige $(ED)$. **Forme réduite : $f = t_{\overrightarrow{AF}} \circ s_{(ED)}$.**

**3. a)** $HD = AG = AD = \dfrac{\sqrt 3}{2}$ et $BE = \dfrac{\sqrt 3}{2}$ (médiane du triangle équilatéral) : $HD = BE$, $H \neq D$. Écriture $z' = mz + p$ : $m = \dfrac{z_E - z_B}{z_D - z_H} = \dfrac{z_E - z_B}{-z_G}$ ; on trouve $|m| = 1$ et $m = e^{i\frac{\pi}{6}}$. Comme $m \neq 1$, **il existe une unique rotation $r$ telle que $r(H) = B$ et $r(D) = E$ ; son angle est $\dfrac{\pi}{6}$**.

Centre : $p = z_B - m z_H$ et $z_\Omega = \dfrac{p}{1 - m} = \dfrac{1}{2} - \dfrac{1}{2}i$.

**b)** $(CF)$ est la médiatrice de $[AB]$, d'équation $x = \dfrac{1}{2}$ : $\text{Re}(z_\Omega) = \dfrac{1}{2}$, donc **$\Omega \in (CF)$**. Le cercle de diamètre $[AB]$ a pour centre $F$ et pour rayon $\dfrac{1}{2}$ : $\left|z_\Omega - \dfrac{1}{2}\right| = \left|-\dfrac{i}{2}\right| = \dfrac{1}{2}$, donc **$\Omega$ appartient au cercle de diamètre $[AB]$**.

**c)** $z_E - z_D = -\dfrac{1}{2}$ et $z_\Omega - z_D = -\dfrac{1}{4} - \dfrac{2 + \sqrt 3}{4}i$. Comme $\tan\dfrac{5\pi}{12} = 2 + \sqrt 3$, un argument de $z_\Omega - z_D$ est $-\dfrac{7\pi}{12}$ et celui de $z_E - z_D$ est $\pi$, d'où
$$\left(\overrightarrow{D\Omega}, \overrightarrow{DE}\right) = \pi + \dfrac{7\pi}{12} = -\dfrac{5\pi}{12} \pmod{2\pi}.$$
$(DE) \parallel (AB)$ (droite des milieux), donc $(\overrightarrow{DE}, \overrightarrow{DA}) = (\overrightarrow{BA}, \overrightarrow{DA}) = \dfrac{\pi}{6}$, et $[DG]$ est une diagonale du carré $AGHD$ : $(\overrightarrow{DA}, \overrightarrow{DG}) = \dfrac{\pi}{4}$. Donc $\left(\overrightarrow{DE}, \overrightarrow{DG}\right) = \dfrac{\pi}{6} + \dfrac{\pi}{4} = \dfrac{5\pi}{12}$.

Ainsi $\left(\overrightarrow{D\Omega}, \overrightarrow{DG}\right) = -\dfrac{5\pi}{12} + \dfrac{5\pi}{12} = 0$ : **$D$, $\Omega$ et $G$ sont alignés, $\Omega \in (DG)$**. $\Omega$ est le point d'intersection de $(DG)$ et de $(CF)$, sur le cercle de diamètre $[AB]$, sous $(AB)$.

**4. a)** $B \neq D$ et $D \neq I$ : il existe une unique similitude directe $S$ telle que $S(B) = D$ et $S(D) = I$.

**b)** $S'(z) = \dfrac{\sqrt 3}{2}e^{i\frac{\pi}{6}}z = \left(\dfrac{3}{4} + \dfrac{\sqrt 3}{4}i\right)z$. $S'(B) = \dfrac{3}{4} + \dfrac{\sqrt 3}{4}i = z_D$, et $S'(D) = \dfrac{3}{4}e^{i\frac{\pi}{3}} = \dfrac{3}{4}z_C = z_I$ : **$S'(B) = D$ et $S'(D) = I$**.

$S$ et $S'$ sont deux similitudes directes qui coïncident en deux points distincts $B$ et $D$, donc $S = S'$ : **$S$ est la similitude directe de centre $A$, de rapport $\dfrac{\sqrt 3}{2}$ et d'angle $\dfrac{\pi}{6}$**.

**5. a)** On pose $q = \dfrac{\sqrt 3}{2}e^{i\frac{\pi}{6}}$, de sorte que $z_{M_{n+1}} = q\,z_{M_n}$ et $z_{M_n} = q^n \neq 0$. Alors
$$\dfrac{z_{M_n} - z_{M_{n+1}}}{z_A - z_{M_{n+1}}} = \dfrac{(1 - q)z_{M_n}}{-q\,z_{M_n}} = 1 - \dfrac{1}{q} = 1 - \dfrac{2}{\sqrt 3}e^{-i\frac{\pi}{6}} = 1 - \left(1 - \dfrac{i}{\sqrt 3}\right) = \dfrac{i}{\sqrt 3},$$
imaginaire pur non nul : **le triangle $AM_nM_{n+1}$ est rectangle en $M_{n+1}$**.

**b)** $z_{M_{2019}} = q^{2019}$ a pour argument $\dfrac{2019\pi}{6} = 336\pi + \dfrac{\pi}{2}$ : $\left(\overrightarrow{AB}, \overrightarrow{AM_{2019}}\right) = \dfrac{\pi}{2}$. **Le triangle $ABM_{2019}$ est rectangle en $A$.**

$AB = a$ et $AM_{2019} = \left(\dfrac{\sqrt 3}{2}\right)^{2019}a$, donc
$$\mathcal{A} = \dfrac{1}{2}\,AB \times AM_{2019} = \dfrac{a^2}{2}\left(\dfrac{\sqrt 3}{2}\right)^{2019}.$$
""", checks=[
    "close(conjugate(Rational(1, 4) + sqrt(3)*I/4) + Rational(1, 2) + sqrt(3)*I/2, Rational(3, 4) + sqrt(3)*I/4)",
    "close(((Rational(1, 4) + sqrt(3)*I/4) - 1)/(-(sqrt(3)/4 - 3*I/4)), exp(I*pi/6))",
    "close((1 - exp(I*pi/6)*(sqrt(3)/4 + Rational(3, 4) + (sqrt(3) - 3)*I/4))/(1 - exp(I*pi/6)), (1 - I)/2)",
    "close(Abs((1 - I)/2 - Rational(1, 2)), Rational(1, 2)) and close(im(((1 - I)/2 - (Rational(3, 4) + sqrt(3)*I/4))/((sqrt(3)/4 - 3*I/4) - (Rational(3, 4) + sqrt(3)*I/4))), 0)",
    "close(arg((-Rational(1, 2))/((1 - I)/2 - (Rational(3, 4) + sqrt(3)*I/4))), -5*pi/12) and close(arg(((sqrt(3)/4 - 3*I/4) - (Rational(3, 4) + sqrt(3)*I/4))/(-Rational(1, 2))), 5*pi/12)",
    "close(sqrt(3)/2*exp(I*pi/6), Rational(3, 4) + sqrt(3)*I/4) and close(sqrt(3)/2*exp(I*pi/6)*(Rational(3, 4) + sqrt(3)*I/4), Rational(3, 8) + 3*sqrt(3)*I/8)",
    "close(1 - 1/(sqrt(3)/2*exp(I*pi/6)), I/sqrt(3)) and close(arg(exp(I*2019*pi/6)), pi/2)",
])
