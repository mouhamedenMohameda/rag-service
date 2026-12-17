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


# ═══════════════════════════════ 2021 — session normale ═══════════════════════

_add("bac-c-2021-sn-math-ex2", r"""
**Exercice 2 (4 points)**

$ABCD$ est un rectangle de centre $O$ tel que $\left(\overrightarrow{AB}, \overrightarrow{AC}\right) = \dfrac{\pi}{3} \, [2\pi]$. Soient $E$ le symétrique de $B$ par rapport à $(AC)$, $F$ celui de $O$ par rapport à $A$, $I$ le milieu de $[OA]$ et $J$ celui de $[OD]$.

**1)** Faire une figure soignée.

**2)** Justifier que le triangle $BEF$ est équilatéral direct.

**3)** Montrer que les points $O$, $E$, $F$ et $B$ appartiennent à un même cercle. Préciser son centre.

**4. a)** Montrer qu'il existe un unique antidéplacement $f$ transformant $F$ en $O$ et $A$ en $D$.

**b)** Justifier que $f$ est une symétrie glissante et donner sa forme réduite.

**5. a)** Montrer qu'il existe une unique similitude directe $S$ transformant $E$ en $O$ et $B$ en $C$.

**b)** Déterminer le rapport de $S$ et une mesure de son angle.

**c)** Montrer que le centre de $S$ appartient aux cercles de diamètres respectifs $[OE]$ et $[BC]$. Préciser le centre de $S$.

**d)** Déterminer l'image de $C$ par $S$ et construire le point $K = S(D)$.

**e)** Soit $(M_n)$ la suite des points du plan tels que $M_0 = B$ et, pour tout $n \in \mathbb{N}$, $M_{n+1} = S(M_n)$. Vérifier que $M_{2021} \in [JC]$.
""", r"""
On prend $AB$ comme unité et le repère orthonormé direct d'origine $A$ d'axe $(AB)$. Comme $\left(\overrightarrow{AB}, \overrightarrow{AC}\right) = \dfrac{\pi}{3}$ et que $ABC$ est rectangle en $B$ : $AC = \dfrac{AB}{\cos\frac{\pi}{3}} = 2$, $BC = \sqrt{3}$. Donc $z_A = 0$, $z_B = 1$, $z_C = 1 + i\sqrt{3}$, $z_D = i\sqrt{3}$, $z_O = \dfrac{1 + i\sqrt{3}}{2}$, et $OA = OB = OC = OD = 1$.

$E$ : la symétrie d'axe $(AC)$ s'écrit $z \mapsto e^{i\frac{2\pi}{3}}\bar z$, donc $z_E = e^{i\frac{2\pi}{3}} = -\dfrac{1}{2} + i\dfrac{\sqrt{3}}{2}$. $z_F = -z_O = -\dfrac{1}{2} - i\dfrac{\sqrt{3}}{2}$, $z_I = \dfrac{z_O}{2}$, $z_J = \dfrac{z_O + z_D}{2} = \dfrac{1}{4} + \dfrac{3\sqrt{3}}{4}i$.

**1)** Figure : rectangle $ABCD$ avec $AB = 1$, $BC = \sqrt{3}$ ; $E$ au-dessus de $A$ à gauche, $F$ sous $A$ à gauche, $I$ et $J$ milieux de $[OA]$ et $[OD]$.

**2)** $AE = AB = 1$ (symétrie) et $\left(\overrightarrow{AB}, \overrightarrow{AE}\right) = 2\left(\overrightarrow{AB}, \overrightarrow{AC}\right) = \dfrac{2\pi}{3}$ ; $AF = AO = 1$ et $F$ a pour argument $-\dfrac{2\pi}{3}$. Les points $B$, $E$, $F$ sont donc sur le cercle de centre $A$ de rayon $1$, aux arguments $0$, $\dfrac{2\pi}{3}$, $\dfrac{4\pi}{3}$ : le triangle $BEF$ est équilatéral. En complexes : $\dfrac{z_F - z_B}{z_E - z_B} = e^{i\frac{\pi}{3}}$, donc $BF = BE$ et $\left(\overrightarrow{BE}, \overrightarrow{BF}\right) = \dfrac{\pi}{3}$ : **$BEF$ est équilatéral direct**.

**3)** $AB = AE = AF = AO = 1$ : **$O$, $E$, $F$, $B$ sont sur le cercle de centre $A$ et de rayon $AB$**.

**4. a)** $FA = AO = 1$ et $OD = 1$ : $FA = OD$ et $F \neq A$. Il existe donc un unique antidéplacement $f$ tel que $f(F) = O$ et $f(A) = D$.

**b)** Écriture $z' = \alpha\bar z + \beta$ : $f(A) = D$ donne $\beta = i\sqrt{3}$ ; $f(F) = O$ donne $\alpha\left(-\dfrac{1}{2} + i\dfrac{\sqrt{3}}{2}\right) + i\sqrt{3} = \dfrac{1}{2} + i\dfrac{\sqrt{3}}{2}$, soit $\alpha\left(-\dfrac{1}{2} + i\dfrac{\sqrt{3}}{2}\right) = \dfrac{1}{2} - i\dfrac{\sqrt{3}}{2}$, donc $\alpha = -1$ :
$$f(z) = -\bar z + i\sqrt{3}.$$
$f \circ f(z) = -\overline{\left(-\bar z + i\sqrt{3}\right)} + i\sqrt{3} = z + 2i\sqrt{3}$ : $f \circ f$ est une translation de vecteur non nul, donc $f$ n'est pas une symétrie orthogonale : **$f$ est une symétrie glissante**.

$z \mapsto -\bar z$ est la symétrie d'axe la droite des imaginaires purs, c'est-à-dire $(AD)$, et $i\sqrt{3}$ est l'affixe de $\overrightarrow{AD}$, qui dirige cet axe. **Forme réduite : $f = t_{\overrightarrow{AD}} \circ s_{(AD)}$.**

**5. a)** $E \neq B$ et $O \neq C$ : il existe une unique similitude directe $S$ telle que $S(E) = O$ et $S(B) = C$.

**b)** $\dfrac{z_C - z_O}{z_B - z_E} = \dfrac{\frac{1}{2} + i\frac{\sqrt{3}}{2}}{\frac{3}{2} - i\frac{\sqrt{3}}{2}} = \dfrac{(1 + i\sqrt{3})(3 + i\sqrt{3})}{12} = \dfrac{4i\sqrt{3}}{12} = \dfrac{\sqrt{3}}{3}i$. **Rapport $\dfrac{\sqrt{3}}{3}$, angle $\dfrac{\pi}{2}$.** Ainsi $S(z) = \dfrac{\sqrt{3}}{3}iz + 1 + \dfrac{2\sqrt{3}}{3}i$.

**c)** Soit $\Omega$ le centre de $S$. $S(E) = O$ donne $\left(\overrightarrow{\Omega E}, \overrightarrow{\Omega O}\right) = \dfrac{\pi}{2}$ : **$\Omega$ est sur le cercle de diamètre $[OE]$** ; $S(B) = C$ donne $\left(\overrightarrow{\Omega B}, \overrightarrow{\Omega C}\right) = \dfrac{\pi}{2}$ : **$\Omega$ est sur le cercle de diamètre $[BC]$**.

Le point $J$ convient : $OD = DE = OE = 1$, le triangle $ODE$ est équilatéral et sa médiane $(EJ)$ est perpendiculaire à $(OD)$ ; de même $OCD$ est équilatéral et $(CJ) \perp (OD)$. Plus précisément,
$$\dfrac{z_O - z_J}{z_E - z_J} = \dfrac{\frac{1}{4} - i\frac{\sqrt{3}}{4}}{-\frac{3}{4} - i\frac{\sqrt{3}}{4}} = \dfrac{\sqrt{3}}{3}i,$$
donc $JO = \dfrac{\sqrt{3}}{3}JE$ et $\left(\overrightarrow{JE}, \overrightarrow{JO}\right) = \dfrac{\pi}{2}$ : $J$ est le point fixe de la similitude de rapport $\dfrac{\sqrt{3}}{3}$, d'angle $\dfrac{\pi}{2}$ qui envoie $E$ sur $O$. **Le centre de $S$ est $J$.** (Les deux cercles se coupent en $I$ et $J$ ; $I$ ne convient pas car $\left(\overrightarrow{IE}, \overrightarrow{IO}\right) = -\dfrac{\pi}{2}$.)

**d)** $S(C) = \dfrac{\sqrt{3}}{3}i(1 + i\sqrt{3}) + 1 + \dfrac{2\sqrt{3}}{3}i = i\sqrt{3}$ : **$S(C) = D$**.

$K = S(D)$ : $S(z_D) = \dfrac{\sqrt{3}}{3}i \cdot i\sqrt{3} + 1 + \dfrac{2\sqrt{3}}{3}i = \dfrac{2\sqrt{3}}{3}i$. **$K$ est le point de $[AD]$ tel que $AK = \dfrac{2}{3}AD$** ; on le construit comme l'intersection de $(AD)$ avec la perpendiculaire à $(BD)$ en $J$ (car $\left(\overrightarrow{JD}, \overrightarrow{JK}\right) = \dfrac{\pi}{2}$).

**e)** $M_1 = S(B) = C$ et, $J$ étant le centre de $S$, $z_{M_n} - z_J = \left(\dfrac{\sqrt{3}}{3}i\right)^{n - 1}(z_C - z_J)$ pour $n \geq 1$. Pour $n = 2021$ : $\left(\dfrac{\sqrt{3}}{3}i\right)^{2020} = \dfrac{i^{2020}}{3^{1010}} = \dfrac{1}{3^{1010}}$ car $i^{2020} = (i^4)^{505} = 1$. Donc
$$\overrightarrow{JM_{2021}} = \dfrac{1}{3^{1010}}\,\overrightarrow{JC}, \quad 0 < \dfrac{1}{3^{1010}} < 1,$$
**$M_{2021} \in [JC]$**.
""", checks=[
    "close(exp(2*I*pi/3)*conjugate(1), -Rational(1, 2) + sqrt(3)*I/2) and close((-Rational(1, 2) - sqrt(3)*I/2 - 1)/(-Rational(1, 2) + sqrt(3)*I/2 - 1), exp(I*pi/3))",
    "close(-conjugate(-Rational(1, 2) - sqrt(3)*I/2) + sqrt(3)*I, Rational(1, 2) + sqrt(3)*I/2) and close(-conjugate(0) + sqrt(3)*I, sqrt(3)*I)",
    "close((1 + sqrt(3)*I - (Rational(1, 2) + sqrt(3)*I/2))/(1 - (-Rational(1, 2) + sqrt(3)*I/2)), sqrt(3)*I/3)",
    "close((Rational(1, 2) + sqrt(3)*I/2 - (Rational(1, 4) + 3*sqrt(3)*I/4))/(-Rational(1, 2) + sqrt(3)*I/2 - (Rational(1, 4) + 3*sqrt(3)*I/4)), sqrt(3)*I/3)",
    "close((1 + 2*sqrt(3)*I/3)/(1 - sqrt(3)*I/3), Rational(1, 4) + 3*sqrt(3)*I/4)",
    "close(sqrt(3)*I/3*(1 + sqrt(3)*I) + 1 + 2*sqrt(3)*I/3, sqrt(3)*I) and close(sqrt(3)*I/3*sqrt(3)*I + 1 + 2*sqrt(3)*I/3, 2*sqrt(3)*I/3)",
    "close(I**2020, 1)",
])


# ═══════════════════════════════ 2022 — session complémentaire ════════════════

_add("bac-c-2022-sc-math-ex3", r"""
**Exercice 3 (4 points)**

$ABCD$ est un losange tel que $\left(\overrightarrow{AB}, \overrightarrow{AD}\right) = \dfrac{\pi}{3} \, [2\pi]$ ; $E$ et $F$ sont les symétriques de $A$, respectivement, par rapport à $B$ et $D$.

**1. a)** Faire une figure illustrant les données de l'exercice.

**b)** Montrer que le triangle $AEF$ est équilatéral direct.

**2)** Soit $f$ une isométrie qui transforme $D$ en $B$ et $F$ en $E$.

**a)** On suppose que $f$ est un antidéplacement. Déterminer sa nature et le caractériser.

**b)** On suppose que $f$ est un déplacement. Montrer que $f$ est une rotation (qu'on notera par la suite $r$) et préciser ses éléments caractéristiques.

**3. a)** Montrer qu'il existe une unique similitude directe $s$ qui transforme $A$ en $E$ et $F$ en $C$.

**b)** Déterminer le rapport et une mesure de l'angle de $s$.

**c)** Montrer que le centre $I$ de $s$ appartient au cercle circonscrit au triangle $AEF$.

**d)** Montrer que $I$ appartient à la droite $(AC)$. Placer le point $I$.

**4)** Soit $h = s \circ r$ où $r$ est la rotation définie dans la question 2. b).

**a)** Montrer que $h$ est une homothétie et déterminer son rapport.

**b)** Déduire que le centre $\Omega$ de $h$ est le barycentre du système $\{(A, 1) ; (E, -2)\}$. Placer $\Omega$.
""", r"""
On prend $AB$ comme unité, repère orthonormé direct d'origine $A$ d'axe $(AB)$, et on note $w = e^{i\frac{\pi}{3}}$ : $z_A = 0$, $z_B = 1$, $z_D = w$, $z_C = 1 + w$, $z_E = 2$, $z_F = 2w$. Les triangles $ABD$ et $BCD$ sont équilatéraux.

**1. a)** Figure : losange $ABCD$ d'angle $60°$ en $A$, $E$ sur $(AB)$ avec $B$ milieu de $[AE]$, $F$ sur $(AD)$ avec $D$ milieu de $[AF]$.

**b)** $AE = 2AB = 2AD = AF$ et $\left(\overrightarrow{AE}, \overrightarrow{AF}\right) = \left(\overrightarrow{AB}, \overrightarrow{AD}\right) = \dfrac{\pi}{3}$ : **le triangle $AEF$ est équilatéral direct**. De plus le milieu de $[EF]$ a pour affixe $1 + w = z_C$ : **$C$ est le milieu de $[EF]$** (théorème des milieux : $\overrightarrow{BC} = \overrightarrow{AD} = \dfrac{1}{2}\overrightarrow{AF}$).

**2. a)** $DF = BE = 1$ et $D \neq F$, donc un tel antidéplacement existe et est unique. $f(z) = \alpha\bar z + \beta$ : $\alpha\bar w + \beta = 1$ et $2\alpha\bar w + \beta = 2$, d'où $\alpha\bar w = 1$, $\alpha = w$ et $\beta = 0$ : $f(z) = w\bar z$. $f(A) = A$ : $f$ a un point fixe, **$f$ est une symétrie orthogonale** ; son axe passe par $A$ et par le milieu $C$ de $[EF]$ ($f$ échange $E$ et $F$ puisque $f(F) = E$). **$f = s_{(AC)}$.**

**b)** $f$ est un déplacement. $\overrightarrow{DF} = \overrightarrow{AD}$ et $\overrightarrow{BE} = \overrightarrow{AB}$ ne sont pas égaux, donc $f$ n'est pas une translation : **$f$ est une rotation $r$**, d'angle $\left(\overrightarrow{DF}, \overrightarrow{BE}\right) = \left(\overrightarrow{AD}, \overrightarrow{AB}\right) = -\dfrac{\pi}{3}$. $r(z) = \bar w z + b$ et $r(D) = B$ donne $\bar w w + b = 1$, donc $b = 0$ : **$r$ est la rotation de centre $A$ et d'angle $-\dfrac{\pi}{3}$**.

**3. a)** $A \neq F$ et $E \neq C$ : il existe une unique similitude directe $s$ telle que $s(A) = E$ et $s(F) = C$.

**b)** $\dfrac{z_C - z_E}{z_F - z_A} = \dfrac{w - 1}{2w} = \dfrac{e^{i\frac{2\pi}{3}}}{2e^{i\frac{\pi}{3}}} = \dfrac{1}{2}e^{i\frac{\pi}{3}}$ (car $w - 1 = w^2$). **Rapport $\dfrac{1}{2}$, angle $\dfrac{\pi}{3}$** ; $s(z) = \dfrac{w}{2}z + 2$.

**c)** $s(A) = E$ donne $\left(\overrightarrow{IA}, \overrightarrow{IE}\right) = \dfrac{\pi}{3}$ et, dans le triangle équilatéral, $\left(\overrightarrow{FA}, \overrightarrow{FE}\right) = \dfrac{\pi}{3}$. Ces angles sont égaux, donc **$I$, $A$, $E$, $F$ sont cocycliques : $I$ est sur le cercle circonscrit à $AEF$**.

**d)** Dans le triangle $IAE$ : $IE = \dfrac{1}{2}IA$ et $\widehat{AIE} = \dfrac{\pi}{3}$, donc $AE^2 = IA^2 + \dfrac{IA^2}{4} - IA^2 \cdot \dfrac{1}{2} = \dfrac{3}{4}IA^2 = IA^2 - IE^2$ : le triangle $IAE$ est rectangle en $E$. $[AI]$ est donc un diamètre du cercle circonscrit à $AEF$, qui passe par son centre ; ce centre est sur la médiane $(AC)$ du triangle équilatéral. **$I \in (AC)$.**

En complexes : $z_I = \dfrac{2}{1 - \frac{w}{2}} = 2 + \dfrac{2\sqrt{3}}{3}i = \dfrac{4}{3}z_C$ : $I$ est sur $(AC)$ au-delà de $C$, avec $AI = \dfrac{4}{3}AC$ (point diamétralement opposé à $A$).

**4. a)** $h = s \circ r$ est une similitude directe de rapport $\dfrac{1}{2} \times 1 = \dfrac{1}{2}$ et d'angle $\dfrac{\pi}{3} - \dfrac{\pi}{3} = 0$ : **$h$ est une homothétie de rapport $\dfrac{1}{2}$**. En complexes : $h(z) = \dfrac{w}{2}\bar w z + 2 = \dfrac{1}{2}z + 2$.

**b)** $h(A) = s(r(A)) = s(A) = E$, donc $\overrightarrow{\Omega E} = \dfrac{1}{2}\overrightarrow{\Omega A}$, soit $\overrightarrow{\Omega A} - 2\overrightarrow{\Omega E} = \vec 0$ : **$\Omega = \text{bar}\{(A, 1) ; (E, -2)\}$**. $z_\Omega = \dfrac{0 - 2 \times 2}{1 - 2} = 4$ : $\Omega$ est sur $(AB)$, avec $E$ milieu de $[A\Omega]$.
""", checks=[
    "close(exp(I*pi/3)*conjugate(exp(I*pi/3)), 1) and close(exp(I*pi/3)*conjugate(2*exp(I*pi/3)), 2) and close((2 + 2*exp(I*pi/3))/2, 1 + exp(I*pi/3))",
    "close(exp(-I*pi/3)*exp(I*pi/3), 1) and close(exp(-I*pi/3)*2*exp(I*pi/3), 2)",
    "close((1 + exp(I*pi/3) - 2)/(2*exp(I*pi/3)), exp(I*pi/3)/2)",
    "close(2/(1 - exp(I*pi/3)/2), 2 + 2*sqrt(3)*I/3) and close(Abs(2 + 2*sqrt(3)*I/3 - (2 + 2*exp(I*pi/3))/3), Abs((2 + 2*exp(I*pi/3))/3))",
    "close((2 + 2*sqrt(3)*I/3)/(1 + exp(I*pi/3)), Rational(4, 3))",
    "close(exp(I*pi/3)/2*exp(-I*pi/3), Rational(1, 2)) and close((0 - 2*2)/(1 - 2), 4) and close(Rational(1, 2)*4 + 2, 4)",
])


# ═══════════════════════════════ 2022 — session normale ═══════════════════════

_add("bac-c-2022-sn-math-ex3", r"""
**Exercice 3 (4 points)**

Soit $ABC$ un triangle équilatéral direct de centre $O$ et $D$ le symétrique de $O$ par rapport à $(AC)$. On note $I$, $J$ et $K$ les milieux respectifs des segments $[AB]$, $[BC]$ et $[CA]$.

**1)** Faire une figure soignée illustrant les données précédentes.

**2. a)** Montrer qu'il existe un unique déplacement $f$ qui transforme $B$ en $C$ et $O$ en $D$.

**b)** Justifier que $f$ est une rotation et préciser ses éléments caractéristiques.

**c)** En utilisant une décomposition convenable, déterminer la nature et les éléments caractéristiques de la transformation $t_{\overrightarrow{AB}} \circ f$.

**3. a)** Montrer qu'il existe un unique antidéplacement $g$ qui transforme $A$ en $C$ et $K$ en $J$.

**b)** Prouver que $g$ est une symétrie glissante et donner sa forme réduite.

**4)** On considère la transformation $S = h \circ f$ où $h$ est l'homothétie de centre $B$ et de rapport $\dfrac{1}{2}$ et $f$ la transformation définie dans la question 2.

**a)** Déterminer $S(O)$ puis caractériser $S$.

**b)** On considère la suite des points $(M_n)$ définie par $M_0 = A$ et, pour tout $n \in \mathbb{N}$, $M_{n+1} = S(M_n)$. Montrer que pour tout $n \in \mathbb{N}$, $\left(\overrightarrow{OM_n}, \overrightarrow{OM_{n+3}}\right) = \pi$, puis en déduire que $M_{2022} \in [OA]$.
""", r"""
On prend $AB$ comme unité, repère orthonormé direct d'origine $A$ d'axe $(AB)$, $w = e^{i\frac{\pi}{3}}$ : $z_A = 0$, $z_B = 1$, $z_C = w = \dfrac{1}{2} + i\dfrac{\sqrt{3}}{2}$, $z_O = \dfrac{1 + w}{3} = \dfrac{1}{2} + i\dfrac{\sqrt{3}}{6}$.

La symétrie d'axe $(AC)$ s'écrit $z \mapsto w^2\bar z$, donc $z_D = w^2\bar z_O = \dfrac{\sqrt{3}}{3}i$. $z_I = \dfrac{1}{2}$, $z_J = \dfrac{3}{4} + i\dfrac{\sqrt{3}}{4}$, $z_K = \dfrac{1}{4} + i\dfrac{\sqrt{3}}{4}$.

**1)** Figure : triangle équilatéral $ABC$ ($[AB]$ horizontal), son centre $O$, $D$ symétrique de $O$ par rapport à $(AC)$ (à l'extérieur du triangle, du côté de $(AC)$ opposé à $B$), et les milieux $I$, $J$, $K$.

**2. a)** $BO = CO$ ($O$ centre du triangle) et $CO = CD$ (symétrie d'axe $(AC)$, $C$ sur l'axe) : $BO = CD$, avec $B \neq O$. Il existe donc un unique déplacement $f$ tel que $f(B) = C$ et $f(O) = D$.

**b)** $\dfrac{z_D - z_C}{z_O - z_B} = \dfrac{-\frac{1}{2} - i\frac{\sqrt{3}}{6}}{-\frac{1}{2} + i\frac{\sqrt{3}}{6}} = w$ : $\overrightarrow{BO} \neq \overrightarrow{CD}$, donc $f$ n'est pas une translation : **$f$ est une rotation d'angle $\dfrac{\pi}{3}$**. $f(z) = wz + b$ et $f(B) = C$ donne $w + b = w$, $b = 0$ : **$f$ est la rotation de centre $A$ et d'angle $\dfrac{\pi}{3}$** (en effet $AB = AC$ et $(\overrightarrow{AB}, \overrightarrow{AC}) = \dfrac{\pi}{3}$).

**c)** Soit $d$ la perpendiculaire à $(AB)$ en $A$. L'angle de $(AC)$ à $d$ vaut $\dfrac{\pi}{2} - \dfrac{\pi}{3} = \dfrac{\pi}{6}$, donc $f = s_d \circ s_{(AC)}$ (rotation de centre $A$ d'angle $2 \times \dfrac{\pi}{6}$). La translation de vecteur $\overrightarrow{AB}$ s'écrit $t_{\overrightarrow{AB}} = s_{d'} \circ s_d$, où $d'$ est l'image de $d$ par la translation de vecteur $\dfrac{1}{2}\overrightarrow{AB}$ : c'est la médiatrice de $[AB]$, c'est-à-dire $(CI)$. Donc
$$t_{\overrightarrow{AB}} \circ f = s_{(CI)} \circ s_d \circ s_d \circ s_{(AC)} = s_{(CI)} \circ s_{(AC)}.$$
$(AC)$ et $(CI)$ se coupent en $C$ et l'angle de $(CA)$ à $(CI)$ vaut $\dfrac{\pi}{6}$ : **$t_{\overrightarrow{AB}} \circ f$ est la rotation de centre $C$ et d'angle $\dfrac{\pi}{3}$**. (Vérification : $z \mapsto wz + 1$ fixe $\dfrac{1}{1 - w} = w = z_C$.)

**3. a)** $AK = \dfrac{1}{2} = CJ$ et $A \neq K$ : il existe un unique antidéplacement $g$ tel que $g(A) = C$ et $g(K) = J$.

**b)** $g(z) = \alpha\bar z + \beta$ : $\beta = w$ et $\alpha\bar z_K + w = z_J$, soit $\alpha\left(\dfrac{1}{4} - i\dfrac{\sqrt{3}}{4}\right) = \dfrac{1}{4} - i\dfrac{\sqrt{3}}{4}$, $\alpha = 1$ : $g(z) = \bar z + \dfrac{1}{2} + i\dfrac{\sqrt{3}}{2}$.

$g \circ g(z) = z + 1$ : $g \circ g$ est la translation de vecteur $\overrightarrow{AB} \neq \vec 0$, donc $g$ n'est pas une symétrie orthogonale : **$g$ est une symétrie glissante**, de vecteur $\vec u = \dfrac{1}{2}\overrightarrow{AB} = \overrightarrow{AI}$. Son axe contient les milieux de $[A\,g(A)] = [AC]$ et de $[K\,g(K)] = [KJ]$ : $K$ et le milieu de $[KJ]$, c'est-à-dire la droite $(KJ)$ (d'équation $y = \dfrac{\sqrt{3}}{4}$). **Forme réduite : $g = t_{\overrightarrow{AI}} \circ s_{(KJ)}$.**

**4. a)** $S(O) = h(f(O)) = h(D)$ : c'est le milieu de $[BD]$, d'affixe $\dfrac{1}{2}\left(1 + \dfrac{\sqrt{3}}{3}i\right) = \dfrac{1}{2} + i\dfrac{\sqrt{3}}{6} = z_O$. **$S(O) = O$.**

$S = h \circ f$ est une similitude directe de rapport $\dfrac{1}{2}$ et d'angle $\dfrac{\pi}{3}$, qui fixe $O$ : **$S$ est la similitude directe de centre $O$, de rapport $\dfrac{1}{2}$ et d'angle $\dfrac{\pi}{3}$**.

**b)** $S \circ S \circ S$ est la similitude de centre $O$, de rapport $\dfrac{1}{8}$ et d'angle $\pi$, c'est-à-dire l'homothétie de centre $O$ et de rapport $-\dfrac{1}{8}$. Donc $\overrightarrow{OM_{n+3}} = -\dfrac{1}{8}\overrightarrow{OM_n}$ et **$\left(\overrightarrow{OM_n}, \overrightarrow{OM_{n+3}}\right) = \pi$** (les $M_n$ sont distincts de $O$ puisque $M_0 = A \neq O$).

Par récurrence, $\overrightarrow{OM_{3k}} = \left(-\dfrac{1}{8}\right)^k\overrightarrow{OA}$. $2022 = 3 \times 674$, donc
$$\overrightarrow{OM_{2022}} = \left(-\dfrac{1}{8}\right)^{674}\overrightarrow{OA} = \dfrac{1}{8^{674}}\,\overrightarrow{OA}, \quad 0 < \dfrac{1}{8^{674}} < 1 :$$
**$M_{2022} \in [OA]$**.
""", checks=[
    "close(exp(2*I*pi/3)*conjugate(Rational(1, 2) + sqrt(3)*I/6), sqrt(3)*I/3)",
    "close((sqrt(3)*I/3 - exp(I*pi/3))/(Rational(1, 2) + sqrt(3)*I/6 - 1), exp(I*pi/3)) and close(exp(I*pi/3)*1, exp(I*pi/3))",
    "close(1/(1 - exp(I*pi/3)), exp(I*pi/3))",
    "close(conjugate(Rational(1, 4) + sqrt(3)*I/4) + exp(I*pi/3), Rational(3, 4) + sqrt(3)*I/4) and close(conjugate(conjugate(2 + 3*I) + exp(I*pi/3)) + exp(I*pi/3), 3 + 3*I)",
    "close((1 + sqrt(3)*I/3)/2, Rational(1, 2) + sqrt(3)*I/6) and close(1 + (exp(I*pi/3)*(Rational(1, 2) + sqrt(3)*I/6) - 1)/2, Rational(1, 2) + sqrt(3)*I/6)",
    "close((exp(I*pi/3)/2)**3, -Rational(1, 8)) and close((-Rational(1, 8))**674, Rational(1, 8)**674)",
])


# ═══════════════════════════════ 2023 — session complémentaire ════════════════

_add("bac-c-2023-sc-math-ex2", r"""
**Exercice 2 (4 points)**

Soit $ABC$ un triangle rectangle isocèle direct en $A$ ; on construit les carrés directs $ACDE$ et $AFGB$. On note $O$ et $O'$ leurs centres respectifs, $I$ le milieu de $[BC]$ et $J$ le symétrique de $A$ par rapport à $I$.

**1)** Déterminer les images des points $D$ et $E$ par la translation $T$ de vecteur $\overrightarrow{CB}$.

**2)** Soit $R$ la rotation de centre $A$ et d'angle $\dfrac{\pi}{2}$ et $f = R \circ T$.

**a)** Montrer que $f$ est une rotation et préciser son angle.

**b)** À l'aide d'une décomposition convenable de $R$ et de $T$, déterminer le centre de $f$.

**3)** Soit $h$ l'homothétie de centre $J$ et de rapport $\dfrac{1}{2}$ et $S = h \circ f$.

**a)** Démontrer que $S$ est une similitude directe.

**b)** Préciser son rapport et une mesure de son angle puis construire son centre $K$.

**4)** Soit $S'$ la similitude directe de centre $E$ transformant $F$ en $O$.

**a)** Caractériser $S'$ et vérifier que $S \circ S'(B) = I$.

**b)** Montrer que $S \circ S'$ est une homothétie dont on donnera le rapport.

**c)** Écrire le centre $\Omega$ de $S \circ S'$ comme barycentre de $B$ et $I$. Placer $\Omega$.
""", r"""
On prend $AB$ comme unité, repère orthonormé direct $\left(A ; \overrightarrow{AB}, \overrightarrow{AC}\right)$ : $z_A = 0$, $z_B = 1$, $z_C = i$.

$ACDE$ direct : $z_E - z_A = i(z_C - z_A)$, donc $z_E = -1$ et $z_D = z_C + z_E = -1 + i$. $AFGB$ direct : $z_B = i z_F$, donc $z_F = -i$ et $z_G = 1 - i$. $z_O = \dfrac{-1 + i}{2}$, $z_{O'} = \dfrac{1 - i}{2}$, $z_I = \dfrac{1 + i}{2}$, $z_J = 1 + i$.

**1)** $\overrightarrow{CB}$ a pour affixe $1 - i$. $T(D) = -1 + i + 1 - i = 0$ et $T(E) = -1 + 1 - i = -i$ : **$T(D) = A$ et $T(E) = F$** (en effet $\overrightarrow{DA} = \overrightarrow{CB}$ et $\overrightarrow{EF} = \overrightarrow{CB}$).

**2. a)** $f = R \circ T$ est un déplacement d'angle $\dfrac{\pi}{2} + 0 = \dfrac{\pi}{2} \neq 0$ : **$f$ est une rotation d'angle $\dfrac{\pi}{2}$**.

**b)** $(AI)$ est perpendiculaire à $(BC)$ ($ABC$ est isocèle en $A$). La parallèle à $(AI)$ passant par $C$ est la droite $(CE)$, car $\overrightarrow{CE} = -1 - i = -2\,\overrightarrow{AI}$. $I$ est le projeté orthogonal de $C$ sur $(AI)$ et $\overrightarrow{CB} = 2\,\overrightarrow{CI}$ ; la composée des symétries d'axes parallèles $(CE)$ puis $(AI)$ est la translation de vecteur $2\,\overrightarrow{CI} = \overrightarrow{CB}$ :
$$T = s_{(AI)} \circ s_{(CE)}.$$
$R$ est de centre $A$ et d'angle $\dfrac{\pi}{2}$ ; l'angle de $(AI)$ à $(AC)$ vaut $\dfrac{\pi}{4}$, donc $R = s_{(AC)} \circ s_{(AI)}$. Alors
$$f = R \circ T = s_{(AC)} \circ s_{(AI)} \circ s_{(AI)} \circ s_{(CE)} = s_{(AC)} \circ s_{(CE)}.$$
$(AC)$ et $(CE)$ se coupent en $C$ : **$f$ est la rotation de centre $C$ et d'angle $\dfrac{\pi}{2}$**. (Vérification : $f(z) = i(z + 1 - i) = iz + 1 + i$ et $f(i) = -1 + 1 + i = i$.)

**3. a)** $S$ est la composée de la rotation $f$ et de l'homothétie $h$, qui sont des similitudes directes : **$S$ est une similitude directe**.

**b)** **Rapport $1 \times \dfrac{1}{2} = \dfrac{1}{2}$, angle $\dfrac{\pi}{2}$.** $h(z) = \dfrac{1}{2}z + \dfrac{1 + i}{2}$, donc $S(z) = \dfrac{i}{2}z + 1 + i$. Centre : $z_K = \dfrac{1 + i}{1 - \frac{i}{2}} = \dfrac{2(1 + i)(2 + i)}{5} = \dfrac{2 + 6i}{5}$.

Construction : $T(A) = G$ (car $\overrightarrow{AG} = \overrightarrow{CB}$) et $R(G) = J$ (car $i(1 - i) = 1 + i$), donc $f(A) = J$ et $S(A) = h(J) = J$ ; et $S(C) = h(C)$ est le milieu $M$ de $[JC]$. Comme l'angle de $S$ est $\dfrac{\pi}{2}$, $\left(\overrightarrow{KA}, \overrightarrow{KJ}\right) = \dfrac{\pi}{2}$ et $\left(\overrightarrow{KC}, \overrightarrow{KM}\right) = \dfrac{\pi}{2}$ : $K$ est sur le cercle de diamètre $[AJ]$ (qui passe par $B$ et $C$) et sur le cercle de diamètre $[CM]$. Ces deux cercles se coupent en $C$ et en $K$ : **$K$ est leur second point commun**, $K\left(\dfrac{2}{5} ; \dfrac{6}{5}\right)$.

**4. a)** $\dfrac{z_O - z_E}{z_F - z_E} = \dfrac{\frac{1 + i}{2}}{1 - i} = \dfrac{(1 + i)^2}{4} = \dfrac{i}{2}$ : **$S'$ est la similitude directe de centre $E$, de rapport $\dfrac{1}{2}$ et d'angle $\dfrac{\pi}{2}$**, $S'(z) = -1 + \dfrac{i}{2}(z + 1)$.

$S'(B) = -1 + i = z_D$, puis $S(D) = \dfrac{i}{2}(-1 + i) + 1 + i = \dfrac{1 + i}{2} = z_I$ : **$S \circ S'(B) = I$**.

**b)** $S \circ S'$ est une similitude directe de rapport $\dfrac{1}{2} \times \dfrac{1}{2} = \dfrac{1}{4}$ et d'angle $\dfrac{\pi}{2} + \dfrac{\pi}{2} = \pi$ : **c'est une homothétie de rapport $-\dfrac{1}{4}$**. En complexes : $S \circ S'(z) = -\dfrac{1}{4}z + \dfrac{3}{4} + \dfrac{i}{2}$.

**c)** $S \circ S'(B) = I$ donne $\overrightarrow{\Omega I} = -\dfrac{1}{4}\overrightarrow{\Omega B}$, soit $\overrightarrow{\Omega B} + 4\,\overrightarrow{\Omega I} = \vec 0$ : **$\Omega = \text{bar}\{(B, 1) ; (I, 4)\}$**, $z_\Omega = \dfrac{1 + 2(1 + i)}{5} = \dfrac{3 + 2i}{5}$ : $\Omega$ est sur $[BI]$ avec $I\Omega = \dfrac{1}{5}IB$.
""", checks=[
    "close(-1 + I + 1 - I, 0) and close(-1 + 1 - I, -I)",
    "close(I*(I + 1 - I), I) and close(I*(0 + 1 - I) + 0, 1 + I)",
    "close((1 + I)/(1 - I/2), (2 + 6*I)/5)",
    "close(((-1 + I)/2 + 1)/(-I + 1), I/2) and close(-1 + I/2*(1 + 1), -1 + I) and close(I/2*(-1 + I) + 1 + I, (1 + I)/2)",
    "close(I/2*(-1 + I/2*(2 + 3*I + 1)) + 1 + I, -(2 + 3*I)/4 + Rational(3, 4) + I/2)",
    "close((1 + 4*(1 + I)/2)/5, (3 + 2*I)/5) and close(-(3 + 2*I)/5/4 + Rational(3, 4) + I/2, (3 + 2*I)/5)",
])


# ═══════════════════════════════ 2023 — session normale ═══════════════════════

_add("bac-c-2023-sn-math-ex2", r"""
**Exercice 2 (4 points)**

Soit $ABD$ un triangle rectangle en $B$ tel que $\left(\overrightarrow{AB}, \overrightarrow{AD}\right) = \dfrac{\pi}{3} \, [2\pi]$.

On définit les points : $O$ le milieu de $[AD]$, $C$ le symétrique de $O$ par rapport à $(BD)$, $E$ et $F$ les symétriques par rapport à $O$ des points $B$ et $C$ respectivement. On note également $G$, $H$, $I$, $J$ et $K$ les milieux respectifs des segments $[OB]$, $[OC]$, $[OD]$, $[OE]$ et $[OF]$.

**1)** Faire une figure soignée.

**2)** Caractériser l'homothétie $h$ définie par $h(A) = I$ et $h(B) = J$.

**3)** Montrer qu'il existe une seule rotation $r$ qui transforme $A$ en $B$ et $G$ en $H$, et la caractériser.

**4. a)** Montrer qu'il existe un unique antidéplacement $f$ qui transforme $A$ en $F$ et $O$ en $E$.

**b)** Montrer que $f$ est une symétrie glissante et donner sa forme réduite.

**5. a)** Montrer que $S = h \circ r$ est une similitude directe d'angle $-\dfrac{2\pi}{3}$. Préciser son centre et son rapport.

**b)** On note $S^2 = S \circ S$, $S^3 = S \circ S \circ S$ et $S^{n+1} = S \circ S^n$ pour tout entier $n \geq 2$. Caractériser $S^3$ et montrer que $S^{20062023}$ est une homothétie de rapport positif.
""", r"""
On prend $AB$ comme unité, repère orthonormé direct d'origine $A$ d'axe $(AB)$. $ABD$ est rectangle en $B$ avec un angle de $\dfrac{\pi}{3}$ en $A$, donc $AD = 2$ et $BD = \sqrt{3}$ : $z_A = 0$, $z_B = 1$, $z_D = 1 + i\sqrt{3}$, $z_O = \dfrac{1}{2} + i\dfrac{\sqrt{3}}{2}$.

$(BD)$ est la droite $x = 1$ ; la symétrie d'axe $(BD)$ s'écrit $z \mapsto 2 - \bar z$, d'où $z_C = \dfrac{3}{2} + i\dfrac{\sqrt{3}}{2}$. $z_E = 2z_O - z_B = i\sqrt{3}$, $z_F = 2z_O - z_C = -\dfrac{1}{2} + i\dfrac{\sqrt{3}}{2}$.

$OA = OB = OC = OD = OE = OF = 1$ : les six points sont sur le cercle de centre $O$ de rayon $1$, et $ABCDEF$ est un hexagone régulier (triangles équilatéraux $OAB$, $OBC$, …). $z_G = \dfrac{3}{4} + i\dfrac{\sqrt{3}}{4}$, $z_H = 1 + i\dfrac{\sqrt{3}}{2}$, $z_I = \dfrac{3}{4} + i\dfrac{3\sqrt{3}}{4}$, $z_J = \dfrac{1}{4} + i\dfrac{3\sqrt{3}}{4}$, $z_K = i\dfrac{\sqrt{3}}{2}$.

**1)** Figure : l'hexagone régulier $ABCDEF$ de centre $O$ et les milieux $G$, $H$, $I$, $J$, $K$ des rayons $[OB]$, $[OC]$, $[OD]$, $[OE]$, $[OF]$.

**2)** $\overrightarrow{IJ} = \dfrac{1}{2}\overrightarrow{DE}$ (droite des milieux dans $ODE$) et $\overrightarrow{DE} = \overrightarrow{BA}$ ($E$ et $D$ symétriques de $B$ et $A$ par rapport à $O$). Donc $\overrightarrow{IJ} = -\dfrac{1}{2}\overrightarrow{AB}$ : **le rapport de $h$ est $-\dfrac{1}{2}$**. $O$, $A$, $I$ sont alignés avec $\overrightarrow{OI} = -\dfrac{1}{2}\overrightarrow{OA}$ et de même $\overrightarrow{OJ} = -\dfrac{1}{2}\overrightarrow{OB}$ : **$h$ est l'homothétie de centre $O$ et de rapport $-\dfrac{1}{2}$**.

**3)** $AG = BH = \dfrac{\sqrt{3}}{2}$ (médianes des triangles équilatéraux $OAB$ et $OBC$ de côté $1$) et $\dfrac{z_H - z_B}{z_G - z_A} = \dfrac{i\frac{\sqrt{3}}{2}}{\frac{3}{4} + i\frac{\sqrt{3}}{4}} = e^{i\frac{\pi}{3}} \neq 1$. Il existe donc une seule rotation $r$ telle que $r(A) = B$ et $r(G) = H$, d'**angle $\dfrac{\pi}{3}$**. $OA = OB$ et $\left(\overrightarrow{OA}, \overrightarrow{OB}\right) = \dfrac{\pi}{3}$ ; de même $OG = OH$ et $\left(\overrightarrow{OG}, \overrightarrow{OH}\right) = \dfrac{\pi}{3}$ : **$r$ est la rotation de centre $O$ et d'angle $\dfrac{\pi}{3}$**.

**4. a)** $AO = 1 = FE$ (côté de l'hexagone) et $A \neq O$ : il existe un unique antidéplacement $f$ tel que $f(A) = F$ et $f(O) = E$.

**b)** $f(z) = \alpha\bar z + \beta$ : $\beta = z_F$ et $\alpha\bar z_O = z_E - z_F = \dfrac{1}{2} + i\dfrac{\sqrt{3}}{2}$, donc $\alpha = \dfrac{z_O}{\bar z_O} = e^{i\frac{2\pi}{3}}$. $f \circ f(z) = \alpha\overline{\alpha\bar z + \beta} + \beta = z + \alpha\bar\beta + \beta = z + \dfrac{1}{2} + i\dfrac{\sqrt{3}}{2}$ : $f \circ f$ est la translation de vecteur $\overrightarrow{AO} \neq \vec 0$, donc **$f$ est une symétrie glissante**, de vecteur $\vec u = \dfrac{1}{2}\overrightarrow{AO}$.

Son axe passe par le milieu de $[A\,f(A)] = [AF]$ et par le milieu $J$ de $[O\,f(O)] = [OE]$, et il est dirigé par $\vec u$ : c'est la parallèle à $(AD)$ passant par $J$, qui contient aussi $K$ ($\overrightarrow{KJ} = \dfrac{1}{4} + i\dfrac{\sqrt{3}}{4} = \dfrac{1}{2}\overrightarrow{AO}$). **Forme réduite : $f = t_{\overrightarrow{KJ}} \circ s_{(KJ)}$.**

**5. a)** $S = h \circ r$ est la composée de deux similitudes directes de même centre $O$ : c'est la similitude directe de centre $O$, de rapport $\dfrac{1}{2} \times 1 = \dfrac{1}{2}$ et d'angle $\pi + \dfrac{\pi}{3} = \dfrac{4\pi}{3} = -\dfrac{2\pi}{3} \pmod{2\pi}$. **$S$ : centre $O$, rapport $\dfrac{1}{2}$, angle $-\dfrac{2\pi}{3}$.**

**b)** $S^3$ a pour centre $O$, pour rapport $\left(\dfrac{1}{2}\right)^3 = \dfrac{1}{8}$ et pour angle $3 \times \left(-\dfrac{2\pi}{3}\right) = -2\pi \equiv 0$ : **$S^3$ est l'homothétie de centre $O$ et de rapport $\dfrac{1}{8}$**.

$20062023$ a pour somme des chiffres $15$, il est divisible par $3$ : $20062023 = 3 \times 6687341$. Donc $S^{20062023} = \left(S^3\right)^{6687341}$ est **l'homothétie de centre $O$ et de rapport $\left(\dfrac{1}{8}\right)^{6687341} > 0$**.
""", checks=[
    "close(2 - conjugate(Rational(1, 2) + sqrt(3)*I/2), Rational(3, 2) + sqrt(3)*I/2) and close(2*(Rational(1, 2) + sqrt(3)*I/2) - (Rational(3, 2) + sqrt(3)*I/2), -Rational(1, 2) + sqrt(3)*I/2)",
    "close((Rational(1, 4) + 3*sqrt(3)*I/4 - (Rational(3, 4) + 3*sqrt(3)*I/4))/(1 - 0), -Rational(1, 2)) and close(Rational(1, 2) + sqrt(3)*I/2 - Rational(1, 2)*(0 - (Rational(1, 2) + sqrt(3)*I/2)), Rational(3, 4) + 3*sqrt(3)*I/4)",
    "close((sqrt(3)*I/2)/(Rational(3, 4) + sqrt(3)*I/4), exp(I*pi/3)) and close(Abs(Rational(3, 4) + sqrt(3)*I/4), sqrt(3)/2)",
    "close(exp(2*I*pi/3)*conjugate(Rational(1, 2) + sqrt(3)*I/2) + (-Rational(1, 2) + sqrt(3)*I/2), sqrt(3)*I) and close(exp(2*I*pi/3)*conjugate(-Rational(1, 2) + sqrt(3)*I/2) + (-Rational(1, 2) + sqrt(3)*I/2), Rational(1, 2) + sqrt(3)*I/2)",
    "close((-Rational(1, 2))*exp(I*pi/3), Rational(1, 2)*exp(-2*I*pi/3)) and close((Rational(1, 2)*exp(-2*I*pi/3))**3, Rational(1, 8))",
    "close(Mod(20062023, 3), 0) and close(20062023/3, 6687341)",
])


# ═══════════════════════════════ 2024 — session complémentaire ════════════════

_add("bac-c-2024-sc-math-ex3", r"""
**Exercice 3 (5 points)**

$ABC$ est un triangle rectangle isocèle en $A$, direct, et soient $I$, $J$ et $K$ les milieux respectifs de $[BC]$, $[CA]$ et $[AB]$. Soit $r$ la rotation de centre $I$ transformant $J$ en $K$.

**1)** Faire une figure illustrant les données de l'exercice.

**2. a)** Déterminer une mesure de l'angle de $r$ et montrer que $r(A) = B$.

**b)** On pose $f = r \circ t_{\overrightarrow{KJ}}$. Déterminer $f(K)$ puis déterminer et caractériser $f$.

**3)** Soit $S = h \circ r$ où $h$ est l'homothétie de centre $B$ et de rapport $2$.

**a)** Montrer que $S$ est une similitude directe, puis déterminer son rapport et une mesure de son angle.

**b)** Déterminer $S(A)$, $S(I)$ et $S(J)$.

**c)** Exprimer le centre $\Omega$ de $S$ comme barycentre de $A$, $B$ et $C$. Placer $\Omega$ sur la figure.
""", r"""
On prend $AK$ comme unité, repère orthonormé direct $\left(A ; \overrightarrow{AK}, \overrightarrow{AJ}\right)$ : $z_A = 0$, $z_B = 2$, $z_C = 2i$, $z_I = 1 + i$, $z_J = i$, $z_K = 1$. $AKIJ$ est un carré de centre le milieu de $[AI]$.

**1)** Figure : triangle $ABC$ rectangle isocèle en $A$ ($[AB]$ horizontal, $C$ au-dessus de $A$), les milieux $I$, $J$, $K$ ; $AKIJ$ est un carré.

**2. a)** $\dfrac{z_K - z_I}{z_J - z_I} = \dfrac{-i}{-1} = i$ : **l'angle de $r$ est $\dfrac{\pi}{2}$** et $r(z) = i(z - 1 - i) + 1 + i = iz + 2$. $r(A) = 2 = z_B$ : **$r(A) = B$** (en effet $IA = IB$ et $(IA) \perp (IB)$).

**b)** $t_{\overrightarrow{KJ}}(K) = J$, donc $f(K) = r(J) = K$. $f$ est la composée d'une translation et d'une rotation d'angle $\dfrac{\pi}{2}$ : c'est un déplacement d'angle $\dfrac{\pi}{2}$, donc une rotation, qui fixe $K$. **$f$ est la rotation de centre $K$ et d'angle $\dfrac{\pi}{2}$.** (En complexes : $f(z) = i(z - 1 + i) + 2 = iz + 1 - i$, et $f(1) = 1$.)

**3. a)** $S$ est la composée de la rotation $r$ et de l'homothétie $h$, qui sont des similitudes directes : **$S$ est une similitude directe, de rapport $1 \times 2 = 2$ et d'angle $\dfrac{\pi}{2} + 0 = \dfrac{\pi}{2}$**.

**b)** $h(z) = 2 + 2(z - 2) = 2z - 2$, donc $S(z) = 2(iz + 2) - 2 = 2iz + 2$.

$S(A) = h(B) = B$ ; $S(I) = 2i(1 + i) + 2 = 2i = z_C$ ; $S(J) = 2i \cdot i + 2 = 0$. **$S(A) = B$, $S(I) = C$, $S(J) = A$.**

**c)** $z_\Omega = \dfrac{2}{1 - 2i} = \dfrac{2(1 + 2i)}{5} = \dfrac{2}{5} + \dfrac{4}{5}i$. On cherche $\Omega = \text{bar}\{(A, a) ; (B, b) ; (C, c)\}$ avec $a + b + c = 5$ : $z_\Omega = \dfrac{2b + 2ic}{5}$, d'où $b = 1$, $c = 2$ et $a = 2$. **$\Omega = \text{bar}\{(A, 2) ; (B, 1) ; (C, 2)\}$.**

Placement : $\Omega\left(\dfrac{2}{5} ; \dfrac{4}{5}\right)$ dans le repère. On peut aussi le construire : $S(J) = A$ et $S(A) = B$ donnent $\left(\overrightarrow{\Omega J}, \overrightarrow{\Omega A}\right) = \left(\overrightarrow{\Omega A}, \overrightarrow{\Omega B}\right) = \dfrac{\pi}{2}$ : $\Omega$ est l'intersection des cercles de diamètres $[AJ]$ et $[AB]$ autre que $A$.
""", checks=[
    "close((1 - (1 + I))/(I - (1 + I)), I) and close(I*(0 - 1 - I) + 1 + I, 2)",
    "close(I*(1 + (I - 1)) + 2, 1) and close(I*(Rational(3, 7) - 1 + I) + 2, I*Rational(3, 7) + 1 - I)",
    "close(2*(I*0 + 2) - 2, 2) and close(2*I*(1 + I) + 2, 2*I) and close(2*I*I + 2, 0)",
    "close(2/(1 - 2*I), Rational(2, 5) + 4*I/5) and close((2*0 + 1*2 + 2*2*I)/5, Rational(2, 5) + 4*I/5)",
    "close(Abs(Rational(2, 5) + 4*I/5 - I/2), Rational(1, 2)) and close(Abs(Rational(2, 5) + 4*I/5 - 1), 1)",
])


# ═══════════════════════════════ 2024 — session normale ═══════════════════════

_add("bac-c-2024-sn-math-ex5", r"""
**Exercice 5 (5 points)**

$ABC$ est un triangle isocèle en $A$ tel que $\left(\overrightarrow{AB}, \overrightarrow{AC}\right) = \dfrac{2\pi}{3} \, [2\pi]$, $I$ est le milieu de $[BC]$ et $D = S_I(A)$. Soient $J$, $K$, $L$ les milieux respectifs de $[DC]$, $[CA]$, $[DJ]$ et soit $\Gamma$ le cercle circonscrit au triangle $ADC$.

**1)** Faire une figure.

**2. a)** Montrer qu'il existe un unique déplacement $r$ tel que $r(C) = D$ et $r(K) = I$.

**b)** Vérifier que $r$ est une rotation puis déterminer son angle et son centre.

**3)** Soit $f$ l'isométrie plane telle que $f(C) = A$, $f(A) = D$ et $f(D) = B$.

**a)** Montrer que $f$ est un antidéplacement.

**b)** Justifier que $f$ est une symétrie glissante puis donner sa forme réduite.

**4)** Soit $s$ la similitude directe qui transforme $A$ en $D$ et $C$ en $J$.

**a)** Déterminer le rapport et un angle de $s$.

**b)** Montrer que le centre $\Omega$ de $s$ appartient à $\Gamma$.

**c)** Déterminer $s(K)$ puis en déduire que $\Omega$, $C$, $K$ et $L$ sont cocycliques.

**d)** Soit $M$ un point de $\Gamma$ différent de $\Omega$, et $M' = s(M)$. Montrer que la droite $(MM')$ passe par un point fixe à préciser.
""", r"""
On prend $AB$ comme unité, repère orthonormé direct d'origine $A$ dont l'axe des abscisses est $(AI)$ : $z_A = 0$, $z_B = e^{-i\frac{\pi}{3}}$, $z_C = e^{i\frac{\pi}{3}} = \dfrac{1}{2} + i\dfrac{\sqrt{3}}{2}$, $z_I = \dfrac{1}{2}$, $z_D = 1$. $ABDC$ est un losange et les triangles $ACD$ et $ABD$ sont équilatéraux de côté $1$.

$z_J = \dfrac{3}{4} + i\dfrac{\sqrt{3}}{4}$, $z_K = \dfrac{1}{4} + i\dfrac{\sqrt{3}}{4}$, $z_L = \dfrac{7}{8} + i\dfrac{\sqrt{3}}{8}$.

**1)** Figure : triangle $ABC$ d'angle $120°$ en $A$, $I$ milieu de $[BC]$, $D$ symétrique de $A$ par rapport à $I$ (losange $ABDC$), les milieux $J$, $K$, $L$ et le cercle $\Gamma$ circonscrit au triangle équilatéral $ADC$.

**2. a)** $CK = \dfrac{1}{2} = DI$ et $C \neq K$ : il existe un unique déplacement $r$ tel que $r(C) = D$ et $r(K) = I$.

**b)** $\dfrac{z_I - z_D}{z_K - z_C} = \dfrac{-\frac{1}{2}}{-\frac{1}{4} - i\frac{\sqrt{3}}{4}} = \dfrac{1}{2} - i\dfrac{\sqrt{3}}{2} = e^{-i\frac{\pi}{3}} \neq 1$ : $r$ n'est pas une translation, **c'est une rotation d'angle $-\dfrac{\pi}{3}$**. $r(z) = e^{-i\frac{\pi}{3}}z + b$ et $r(C) = D$ donne $1 + b = 1$, $b = 0$ : **$r$ est la rotation de centre $A$ et d'angle $-\dfrac{\pi}{3}$** (en effet $AC = AD$, $AK = AI$ et $\left(\overrightarrow{AC}, \overrightarrow{AD}\right) = -\dfrac{\pi}{3}$).

**3. a)** Les triangles $CAD$ et $ADB$ sont équilatéraux de côté $1$ : $CA = AD$, $AD = DB$, $CD = AB$, donc une telle isométrie existe (et elle est unique, $C$, $A$, $D$ n'étant pas alignés). Le triangle $CAD$ est indirect : $\left(\overrightarrow{AC}, \overrightarrow{AD}\right) = -\dfrac{\pi}{3}$, alors que son image $ADB$ vérifie $\left(\overrightarrow{DA}, \overrightarrow{DB}\right) = \dfrac{\pi}{3}$. $f$ change l'orientation des angles : **$f$ est un antidéplacement**.

**b)** $f(z) = \alpha\bar z + \beta$ : $f(A) = D$ donne $\beta = 1$ ; $f(C) = A$ donne $\alpha e^{-i\frac{\pi}{3}} + 1 = 0$, $\alpha = -e^{i\frac{\pi}{3}} = e^{-i\frac{2\pi}{3}}$. Vérification : $f(D) = e^{-i\frac{2\pi}{3}} + 1 = \dfrac{1}{2} - i\dfrac{\sqrt{3}}{2} = z_B$.

$f \circ f(z) = z + \alpha\bar\beta + \beta = z + e^{-i\frac{2\pi}{3}} + 1 = z + e^{-i\frac{\pi}{3}}$ : $f \circ f$ est la translation de vecteur $\overrightarrow{AB} \neq \vec 0$, donc $f$ n'est pas une symétrie orthogonale : **$f$ est une symétrie glissante**, de vecteur $\vec u = \dfrac{1}{2}\overrightarrow{AB} = \overrightarrow{KI}$ (car $z_I - z_K = \dfrac{1}{4} - i\dfrac{\sqrt{3}}{4} = \dfrac{1}{2}z_B$).

Son axe contient les milieux de $[A\,f(A)] = [AD]$, c'est-à-dire $I$, et de $[C\,f(C)] = [CA]$, c'est-à-dire $K$. **Forme réduite : $f = t_{\overrightarrow{KI}} \circ s_{(KI)}$.**

**4. a)** $\dfrac{z_J - z_D}{z_C - z_A} = \dfrac{-\frac{1}{4} + i\frac{\sqrt{3}}{4}}{\frac{1}{2} + i\frac{\sqrt{3}}{2}} = \dfrac{1}{2}e^{i\frac{\pi}{3}}$ : **rapport $\dfrac{1}{2}$, angle $\dfrac{\pi}{3}$**, et $s(z) = \dfrac{1}{2}e^{i\frac{\pi}{3}}z + 1$.

**b)** $s(A) = D$ donne $\left(\overrightarrow{\Omega A}, \overrightarrow{\Omega D}\right) = \dfrac{\pi}{3}$. Dans le triangle équilatéral direct $ADC$, $\left(\overrightarrow{CA}, \overrightarrow{CD}\right) = \dfrac{\pi}{3}$. Les deux angles sont égaux, donc **$\Omega$, $A$, $D$, $C$ sont cocycliques : $\Omega \in \Gamma$**. En complexes, $z_\Omega = \dfrac{1}{1 - \frac{1}{2}e^{i\frac{\pi}{3}}} = 1 + i\dfrac{\sqrt{3}}{3}$, c'est le point de $\Gamma$ diamétralement opposé à $A$.

**c)** $K$ est le milieu de $[CA]$, donc $s(K)$ est le milieu de $[s(C)\,s(A)] = [JD]$ : **$s(K) = L$**.

$K \in [CA]$ et $L \in [CD]$ (car $J \in [CD]$), donc $\left(\overrightarrow{CK}, \overrightarrow{CL}\right) = \left(\overrightarrow{CA}, \overrightarrow{CD}\right) = \dfrac{\pi}{3}$ ; et $s(K) = L$ donne $\left(\overrightarrow{\Omega K}, \overrightarrow{\Omega L}\right) = \dfrac{\pi}{3}$. Ces angles sont égaux : **$\Omega$, $C$, $K$ et $L$ sont cocycliques**.

**d)** Le triangle $\Omega MM'$ est semblable à $\Omega AD$ : l'angle $\left(\overrightarrow{M\Omega}, \overrightarrow{MM'}\right)$ ne dépend pas de $M$ et vaut $\left(\overrightarrow{A\Omega}, \overrightarrow{AD}\right)$. Pour $M \in \Gamma$, $M \neq \Omega$, l'angle inscrit donne $\left(\overrightarrow{M\Omega}, \overrightarrow{MD}\right) = \left(\overrightarrow{A\Omega}, \overrightarrow{AD}\right) \pmod \pi$ (si $M \neq D$). Donc $\left(\overrightarrow{MM'}, \overrightarrow{MD}\right) = 0 \pmod \pi$ : **la droite $(MM')$ passe par le point fixe $D$** (pour $M = D$, c'est immédiat).
""", checks=[
    "close((Rational(1, 2) - 1)/(Rational(1, 4) + sqrt(3)*I/4 - exp(I*pi/3)), exp(-I*pi/3)) and close(exp(-I*pi/3)*exp(I*pi/3), 1)",
    "close(exp(-2*I*pi/3)*conjugate(exp(I*pi/3)) + 1, 0) and close(exp(-2*I*pi/3)*1 + 1, exp(-I*pi/3)) and close(exp(-2*I*pi/3) + 1, exp(-I*pi/3))",
    "close(Rational(1, 2) - (Rational(1, 4) + sqrt(3)*I/4), exp(-I*pi/3)/2)",
    "close((Rational(3, 4) + sqrt(3)*I/4 - 1)/exp(I*pi/3), exp(I*pi/3)/2) and close(1/(1 - exp(I*pi/3)/2), 1 + sqrt(3)*I/3)",
    "close(Abs(1 + sqrt(3)*I/3 - (1 + exp(I*pi/3))/3), Abs((1 + exp(I*pi/3))/3)) and close(exp(I*pi/3)/2*(Rational(1, 4) + sqrt(3)*I/4) + 1, Rational(7, 8) + sqrt(3)*I/8)",
    "all(close(im((exp(I*pi/3)/2*M + 1 - M)/(1 - M)), 0) for M in [(1 + exp(I*pi/3))/3 + exp(I*th)/sqrt(3) for th in (Rational(1, 3), 1, 2, 4)])",
])


# ═══════════════════════════════ 2025 — session normale ═══════════════════════

_add("bac-c-2025-sn-math-ex3", r"""
**Exercice 3 (4 points)**

$ABC$ est un triangle rectangle isocèle direct en $A$ et soient $I$, $J$, $K$, $L$ et $M$ les milieux respectifs des segments $[BC]$, $[AI]$, $[AB]$, $[BI]$ et $[AC]$.

**1)** Faire une figure soignée.

**2)** Montrer qu'il existe une rotation $R$ transformant $A$ en $I$ et $I$ en $B$. Caractériser $R$.

**3. a)** Soit $g$ l'antidéplacement qui transforme $A$ en $I$ et $I$ en $B$. Montrer que $g$ est une symétrie glissante et donner sa forme réduite.

**b)** Déterminer la droite $\Delta$ telle que $g = S_\Delta \circ R$.

**4)** Soit $S$ la similitude directe qui transforme $A$ en $B$ et $I$ en $A$.

**a)** Déterminer le rapport et une mesure de l'angle de $S$.

**b)** Prouver que le centre $\Omega$ de $S$ appartient aux cercles de diamètres $[AC]$ et $[IB]$.

**c)** Justifier que $\Omega \in [CK]$ et que les points $C$, $M$, $L$ et $\Omega$ sont cocycliques.
""", r"""
On prend $AK$ comme unité, repère orthonormé direct $\left(A ; \overrightarrow{AK}, \overrightarrow{AM}\right)$ : $z_A = 0$, $z_B = 2$, $z_C = 2i$, $z_I = 1 + i$, $z_J = \dfrac{1 + i}{2}$, $z_K = 1$, $z_L = \dfrac{3 + i}{2}$, $z_M = i$.

**1)** Figure : triangle $ABC$ rectangle isocèle en $A$ ($[AB]$ horizontal), $I$ milieu de l'hypoténuse, et les milieux $J$, $K$, $L$, $M$.

**2)** $AI = IB = \sqrt{2}$ et $\overrightarrow{AI} \neq \overrightarrow{IB}$ : il existe une unique rotation $R$ telle que $R(A) = I$ et $R(I) = B$. $\dfrac{z_B - z_I}{z_I - z_A} = \dfrac{1 - i}{1 + i} = -i$ : angle $-\dfrac{\pi}{2}$, $R(z) = -iz + 1 + i$, centre $\dfrac{1 + i}{1 + i} = 1 = z_K$. **$R$ est la rotation de centre $K$ et d'angle $-\dfrac{\pi}{2}$** (en effet $KA = KI = KB$ et $(KI) \perp (AB)$).

**3. a)** $g(z) = \alpha\bar z + \beta$ : $g(A) = I$ donne $\beta = 1 + i$ ; $g(I) = B$ donne $\alpha(1 - i) + 1 + i = 2$, $\alpha = 1$ : $g(z) = \bar z + 1 + i$.

$g \circ g(z) = z + 2$ : $g \circ g$ est la translation de vecteur $\overrightarrow{AB} \neq \vec 0$, donc **$g$ est une symétrie glissante**, de vecteur $\vec u = \dfrac{1}{2}\overrightarrow{AB} = \overrightarrow{AK}$. Son axe contient les milieux $J$ de $[AI]$ et $L$ de $[IB]$ (droite $y = \dfrac{1}{2}$). **Forme réduite : $g = t_{\overrightarrow{AK}} \circ s_{(JL)}$.**

**b)** $g = S_\Delta \circ R$ équivaut à $S_\Delta = g \circ R^{-1}$. $R^{-1}(z) = i(z - 1) + 1 = iz + 1 - i$, donc
$$g \circ R^{-1}(z) = \overline{iz + 1 - i} + 1 + i = -i\bar z + 2 + 2i.$$
Ses points fixes $z = x + iy$ vérifient $x + iy = -y + 2 + i(2 - x)$, soit $x + y = 2$ : c'est une droite de points fixes, et $g \circ R^{-1}$ est un antidéplacement, c'est donc la symétrie d'axe la droite $x + y = 2$, qui passe par $B(2 ; 0)$ et $C(0 ; 2)$. **$\Delta = (BC)$.**

**4. a)** $\dfrac{z_A - z_B}{z_I - z_A} = \dfrac{-2}{1 + i} = -1 + i = \sqrt{2}\,e^{i\frac{3\pi}{4}}$ : **rapport $\sqrt{2}$, angle $\dfrac{3\pi}{4}$** ; $S(z) = (-1 + i)z + 2$.

**b)** Centre : $z_\Omega = \dfrac{2}{1 - (-1 + i)} = \dfrac{2}{2 - i} = \dfrac{4 + 2i}{5}$.

$S(A) = B$ et $S(I) = A$ donnent $\left(\overrightarrow{\Omega A}, \overrightarrow{\Omega B}\right) = \left(\overrightarrow{\Omega I}, \overrightarrow{\Omega A}\right) = \dfrac{3\pi}{4}$, donc $\left(\overrightarrow{\Omega I}, \overrightarrow{\Omega B}\right) = \dfrac{3\pi}{4} + \dfrac{3\pi}{4} \equiv -\dfrac{\pi}{2} \pmod{2\pi}$ : **$\Omega$ est sur le cercle de diamètre $[IB]$**.

$S(B) = (-1 + i) \times 2 + 2 = 2i$ : $S(B) = C$, donc $\left(\overrightarrow{\Omega B}, \overrightarrow{\Omega C}\right) = \dfrac{3\pi}{4}$ et $\left(\overrightarrow{\Omega A}, \overrightarrow{\Omega C}\right) = \dfrac{3\pi}{4} + \dfrac{3\pi}{4} \equiv -\dfrac{\pi}{2} \pmod{2\pi}$ : **$\Omega$ est sur le cercle de diamètre $[AC]$**.

**c)** $\dfrac{4z_K + z_C}{5} = \dfrac{4 + 2i}{5} = z_\Omega$ : $\Omega = \text{bar}\{(K, 4) ; (C, 1)\}$, coefficients positifs, donc **$\Omega \in [CK]$**.

$L$ est le milieu de $[BI]$ et $M$ celui de $[CA]$ ; comme $S(B) = C$ et $S(I) = A$, **$S(L) = M$**. Pour la cocyclicité, on compare deux angles :
$$\dfrac{z_L - z_\Omega}{z_C - z_\Omega} = \dfrac{\frac{7 + i}{10}}{\frac{-4 + 8i}{5}} = -\dfrac{1 + 3i}{8} \quad\text{et}\quad \dfrac{z_L - z_M}{z_C - z_M} = \dfrac{\frac{3 - i}{2}}{i} = -\dfrac{1 + 3i}{2}.$$
Le quotient de ces deux nombres vaut $\dfrac{1}{4}$, réel : $\left(\overrightarrow{\Omega C}, \overrightarrow{\Omega L}\right) = \left(\overrightarrow{MC}, \overrightarrow{ML}\right) \pmod \pi$, et les points $C$, $L$, $M$ ne sont pas alignés. **$C$, $M$, $L$ et $\Omega$ sont cocycliques.**
""", checks=[
    "close((2 - (1 + I))/(1 + I), -I) and close(-I*0 + 1 + I, 1 + I) and close(-I*(1 + I) + 1 + I, 2) and close((1 + I)/(1 + I), 1)",
    "close(conjugate(1 + I) + 1 + I, 2) and close(conjugate(conjugate(2 + 3*I) + 1 + I) + 1 + I, 4 + 3*I)",
    "close(conjugate(I*(Rational(1, 3) + 2*I) + 1 - I) + 1 + I, -I*conjugate(Rational(1, 3) + 2*I) + 2 + 2*I) and close(-I*conjugate(Rational(1, 2) + Rational(3, 2)*I) + 2 + 2*I, Rational(1, 2) + Rational(3, 2)*I)",
    "close((0 - 2)/(1 + I), -1 + I) and close(2/(2 - I), (4 + 2*I)/5) and close((-1 + I)*2 + 2, 2*I)",
    "close(arg((2 - (4 + 2*I)/5)/(1 + I - (4 + 2*I)/5)), -pi/2) and close(arg((2*I - (4 + 2*I)/5)/(0 - (4 + 2*I)/5)), -pi/2)",
    "close((4*1 + 2*I)/5, (4 + 2*I)/5) and close(((3 + I)/2 - (4 + 2*I)/5)/(2*I - (4 + 2*I)/5), -(1 + 3*I)/8) and close(((3 + I)/2 - I)/(2*I - I), -(1 + 3*I)/2)",
])


# ═══════════════════════════════ 2011 — session complémentaire ════════════════
# En base, la fin de cet exercice (questions 3 et 4) était tombée dans l'ex. 4.

_add("bac-c-2011-sc-math-ex3", r"""
**Exercice 3 (5,5 points)**

Dans le plan orienté on considère un carré $ABCD$ de sens direct, de centre $O$. Les points $E$, $F$, $G$ et $H$ sont les milieux respectifs des segments $[AB]$, $[BC]$, $[CD]$ et $[DA]$.

**1)** Faire une figure que l'on complétera au fur et à mesure (on prendra $(AB)$ horizontale).

**2. a)** Montrer qu'il existe une unique rotation $r$ telle que $r(D) = H$ et $r(H) = O$.

**b)** Déterminer le centre $I$ et un angle de la rotation $r$.

**c)** Montrer que $r(A) = F$ puis construire les points $B'$ et $C'$ images respectives de $B$ et de $C$ par $r$.

**3)** Soit $h$ l'homothétie de centre $D$ et de rapport $k = \dfrac{1}{2}$. On pose $s = r \circ h$.

**a)** Justifier que $s$ est une similitude directe. Déterminer le rapport et l'angle de $s$.

**b)** Déterminer l'image du carré $ABCD$ par la similitude $s$.

**4)** Soit $\Omega$ le centre de la similitude $s$.

**a)** Montrer que le point $\Omega$ appartient aux cercles de diamètres respectifs $[AO]$, $[BG]$, $[CD]$ et $[DH]$.

**b)** On considère les cercles $\Gamma$ et $\Gamma'$ passant par $\Omega$ et de centres respectifs $A$ et $O$. Soit $T$ l'intersection de $\Gamma$ et $\Gamma'$ autre que $\Omega$. Démontrer que $s(\Gamma) = \Gamma'$. En déduire que les points $\Omega$, $A$, $O$ et $T$ sont cocycliques.

**c)** Soit $M$ un point de $\Gamma$ distinct de $\Omega$ et de $T$. On pose $s(M) = M'$. Démontrer que les points $M$, $M'$ et $T$ sont alignés.

**d)** Soit $A'$ et $O'$ les points diamétralement opposés à $\Omega$ respectivement sur les cercles $\Gamma$ et $\Gamma'$. $J$ et $K$ sont les milieux respectifs des segments $[MM']$ et $[OO']$. Déterminer la nature du triangle $\Omega JK$. En déduire le lieu géométrique du point $J$ lorsque $M$ décrit $\Gamma$ privé de $\Omega$ et de $T$.
""", r"""
On prend $\dfrac{AB}{2}$ comme unité, repère orthonormé direct $\left(A ; \overrightarrow{AE}, \overrightarrow{AH}\right)$ : $z_A = 0$, $z_B = 2$, $z_C = 2 + 2i$, $z_D = 2i$, $z_O = 1 + i$, $z_E = 1$, $z_F = 2 + i$, $z_G = 1 + 2i$, $z_H = i$.

*Remarque : à la question 4. d), le sujet écrit « milieu de $[OO']$ » ; c'est une coquille pour $[A'O']$ (c'est ce milieu qui rend la question cohérente, et c'est la lecture du corrigé de référence). On traite $K$ milieu de $[A'O']$.*

**1)** Figure : carré $ABCD$ ($[AB]$ horizontal), son centre $O$, les milieux $E$, $F$, $G$, $H$ des côtés.

**2. a)** $DH = HO = \dfrac{AB}{2}$, $D \neq H$, et $\overrightarrow{DH} \neq \overrightarrow{HO}$ (ils ne sont pas colinéaires) : il existe une unique rotation $r$ telle que $r(D) = H$ et $r(H) = O$.

**b)** Angle : $\left(\overrightarrow{DH}, \overrightarrow{HO}\right)$ ; $\dfrac{z_O - z_H}{z_H - z_D} = \dfrac{1}{-i} = i$, donc **l'angle est $\dfrac{\pi}{2}$**. $r(z) = iz + b$ avec $r(D) = H$ : $-2 + b = i$, $b = 2 + i$, soit $r(z) = iz + 2 + i$. Centre : $z_I = \dfrac{2 + i}{1 - i} = \dfrac{(2 + i)(1 + i)}{2} = \dfrac{1 + 3i}{2}$. **$I$ est le milieu de $[OD]$** (centre du carré $DHOG$ : $ID = IH = IO$ et $DHO$ est rectangle isocèle en $H$).

**c)** $r(A) = 2 + i = z_F$ : **$r(A) = F$** (géométriquement : $H$ est le milieu de $[DA]$, donc $r(H) = O$ est le milieu de $[r(D)\,r(A)] = [H\,r(A)]$, d'où $r(A)$ est le symétrique de $H$ par rapport à $O$, c'est-à-dire $F$).

$r$ transforme le carré direct $DABC$ en un carré direct dont deux sommets consécutifs sont $r(D) = H$ et $r(A) = F$ : $B' = r(B)$ et $C' = r(C)$ sont tels que $HFB'C'$ soit un carré direct. En complexes : $z_{B'} = 2i + 2 + i = 2 + 3i$ et $z_{C'} = i(2 + 2i) + 2 + i = 3i$. $F$ est le milieu de $[BB']$ et $D$ celui de $[HC']$.

**3. a)** $s = r \circ h$ est la composée d'une homothétie et d'une rotation : **$s$ est une similitude directe, de rapport $\dfrac{1}{2} \times 1 = \dfrac{1}{2}$ et d'angle $0 + \dfrac{\pi}{2} = \dfrac{\pi}{2}$**. $h(z) = 2i + \dfrac{1}{2}(z - 2i) = \dfrac{1}{2}z + i$, d'où $s(z) = i\left(\dfrac{1}{2}z + i\right) + 2 + i = \dfrac{i}{2}z + 1 + i$.

**b)** $s(A) = r(h(A)) = r(H) = O$ ; $h(B) = O$ et $r(O) = G$, donc $s(B) = G$ ; $h(C) = G$ et $r(G) = D$ (car $i(1 + 2i) + 2 + i = 2i$), donc $s(C) = D$ ; $s(D) = r(D) = H$. **L'image du carré $ABCD$ est le carré $OGDH$.**

**4. a)** $z_\Omega = \dfrac{1 + i}{1 - \frac{i}{2}} = \dfrac{2(1 + i)(2 + i)}{5} = \dfrac{2 + 6i}{5}$.

L'angle de $s$ est $\dfrac{\pi}{2}$ : pour tout point $M \neq \Omega$, $\left(\overrightarrow{\Omega M}, \overrightarrow{\Omega\,s(M)}\right) = \dfrac{\pi}{2}$, donc $\Omega$ est sur le cercle de diamètre $[M\,s(M)]$. Avec $s(A) = O$, $s(B) = G$, $s(C) = D$, $s(D) = H$ : **$\Omega$ appartient aux cercles de diamètres $[AO]$, $[BG]$, $[CD]$ et $[DH]$**.

**b)** $\Gamma$ est le cercle de centre $A$ passant par $\Omega$ ; $s(\Omega) = \Omega$ et $s(A) = O$, donc $s(\Gamma)$ est le cercle de centre $O$ passant par $\Omega$ : **$s(\Gamma) = \Gamma'$**.

$A\Omega = AT$ et $O\Omega = OT$ : $(AO)$ est la médiatrice de $[\Omega T]$, et la symétrie d'axe $(AO)$ échange $\Omega$ et $T$ en fixant $A$ et $O$. Comme $\left(\overrightarrow{\Omega A}, \overrightarrow{\Omega O}\right) = \dfrac{\pi}{2}$ ($s(A) = O$), on obtient $\left(\overrightarrow{TA}, \overrightarrow{TO}\right) = -\dfrac{\pi}{2}$ : $\Omega$ et $T$ sont tous deux sur le cercle de diamètre $[AO]$. **$\Omega$, $A$, $O$ et $T$ sont cocycliques.** (En complexes : $(AO)$ est la droite $y = x$ et $z_T = \dfrac{6 + 2i}{5}$.)

**c)** $M' = s(M) \in \Gamma'$. Angles inscrits (modulo $\pi$) : dans $\Gamma$, $2\left(\overrightarrow{TM}, \overrightarrow{T\Omega}\right) = \left(\overrightarrow{AM}, \overrightarrow{A\Omega}\right)$ ; dans $\Gamma'$, $2\left(\overrightarrow{T\Omega}, \overrightarrow{TM'}\right) = \left(\overrightarrow{O\Omega}, \overrightarrow{OM'}\right)$. Or $s$ transforme $A$, $\Omega$, $M$ en $O$, $\Omega$, $M'$ et conserve les angles orientés : $\left(\overrightarrow{O\Omega}, \overrightarrow{OM'}\right) = \left(\overrightarrow{A\Omega}, \overrightarrow{AM}\right)$. En additionnant :
$$2\left(\overrightarrow{TM}, \overrightarrow{TM'}\right) = \left(\overrightarrow{AM}, \overrightarrow{A\Omega}\right) + \left(\overrightarrow{A\Omega}, \overrightarrow{AM}\right) = 0 \pmod{2\pi},$$
donc $\left(\overrightarrow{TM}, \overrightarrow{TM'}\right) = 0 \pmod \pi$ : **$M$, $M'$ et $T$ sont alignés**.

**d)** $A'$ est le symétrique de $\Omega$ par rapport à $A$ et $s$ conserve les milieux : $s(A')$ est le symétrique de $\Omega$ par rapport à $O$, c'est-à-dire **$s(A') = O'$**.

Soit $\sigma$ l'application qui à $M$ associe le milieu de $[M\,s(M)]$. Avec $z' - z_\Omega = \dfrac{i}{2}(z - z_\Omega)$ pour $s$, le milieu vérifie $z_J - z_\Omega = \dfrac{1}{2}\left(1 + \dfrac{i}{2}\right)(z - z_\Omega) = \dfrac{2 + i}{4}(z - z_\Omega)$ : $\sigma$ est la similitude directe de centre $\Omega$, de rapport $\dfrac{\sqrt{5}}{4}$. Elle envoie $M$ sur $J$ et $A'$ sur le milieu $K$ de $[A'O']$.

Le triangle $\Omega JK$ est donc l'image par $\sigma$ du triangle $\Omega MA'$, qui est rectangle en $M$ ($[\Omega A']$ est un diamètre de $\Gamma$). **Le triangle $\Omega JK$ est rectangle en $J$.**

$K$ est fixe : $J$ appartient au cercle de diamètre $[\Omega K]$. Réciproquement, $J = \sigma(M)$ décrit l'image par $\sigma$ de $\Gamma$ privé de $\Omega$ et $T$, c'est-à-dire le cercle de diamètre $[\Omega K]$ privé de $\sigma(\Omega) = \Omega$ et de $\sigma(T)$. Or $\sigma(T)$ a pour affixe $\dfrac{2 + 6i}{5} + \dfrac{2 + i}{4} \times \dfrac{4 - 4i}{5} = 1 + i$ : $\sigma(T) = O$. **Le lieu de $J$ est le cercle de diamètre $[\Omega K]$ privé de $\Omega$ et de $O$** (avec $z_K = \dfrac{3 - i}{5}$).
""", checks=[
    "close((1 + I - I)/(I - 2*I), I) and close(I*2*I + 2 + I, I) and close((2 + I)/(1 - I), (1 + 3*I)/2) and close(I*0 + 2 + I, 2 + I)",
    "close(I*2 + 2 + I, 2 + 3*I) and close(I*(2 + 2*I) + 2 + I, 3*I)",
    "close(I*(Rational(1, 2)*(2 + 3*I) + I) + 2 + I, I/2*(2 + 3*I) + 1 + I) and close(I/2*0 + 1 + I, 1 + I) and close(I/2*2 + 1 + I, 1 + 2*I) and close(I/2*(2 + 2*I) + 1 + I, 2*I) and close(I/2*2*I + 1 + I, I)",
    "close((1 + I)/(1 - I/2), (2 + 6*I)/5) and close(Abs((2 + 6*I)/5 - (1 + I)/2), Abs(1 + I)/2) and close(Abs((2 + 6*I)/5 - (3 + 2*I)/2), Abs(1 - 2*I)/2) and close(Abs((2 + 6*I)/5 - (1 + 2*I)), 1) and close(Abs((2 + 6*I)/5 - 3*I/2), Rational(1, 2))",
    "close(Abs((6 + 2*I)/5), Abs((2 + 6*I)/5)) and close(Abs((6 + 2*I)/5 - (1 + I)), Abs((2 + 6*I)/5 - (1 + I)))",
    "all(close(im((I/2*M + 1 + I - (6 + 2*I)/5)/(M - (6 + 2*I)/5)), 0) for M in [Abs((2 + 6*I)/5)*exp(I*th) for th in (Rational(7, 10), 2, 3, 5)])",
    "close((2 + 6*I)/5 + (2 + I)/4*((4 - 4*I)/5), 1 + I) and close((2 + 6*I)/5 + (2 + I)/4*(-(2 + 6*I)/5 - (2 + 6*I)/5), (3 - I)/5)",
])


# ═══════════════════════════════ 2011 — session normale ═══════════════════════

_add("bac-c-2011-sn-math-ex4", r"""
**Exercice 4 (7 points)**

Dans le plan orienté, on considère un triangle $ABC$ équilatéral direct de centre $G$ et de côté $a$, $a > 0$. Soient $I$, $J$ et $K$ les milieux respectifs des segments $[BC]$, $[CA]$ et $[AB]$. L'objectif de cet exercice est l'étude de quelques propriétés de la configuration précédente.

**1. a)** Faire une figure illustrant les données précédentes que l'on complétera au fur et à mesure (on pourra prendre la droite $(AB)$ horizontale).

**b)** Montrer qu'il existe une unique rotation $r_1$ qui transforme $I$ en $A$ et $B$ en $J$.

**c)** Déterminer un angle de $r_1$ et préciser son centre.

**2)** On considère la rotation $r_2$ de centre $I$ et d'angle $\dfrac{\pi}{3}$.

**a)** Déterminer $r_2(C)$ et $r_2(J)$.

**b)** En déduire l'image de la droite $(AC)$ par $r_2$ puis la construire.

**3)** Soit $h$ l'homothétie de centre $G$ et de rapport $k = -\dfrac{1}{2}$. On pose $s = r_1 \circ h$.

**a)** Quelle est l'image du triangle $ABC$ par $h$ ?

**b)** Montrer que $s$ est une similitude directe et donner son rapport et son angle.

**c)** Déterminer $s(A)$. Que peut-on conclure ?

**d)** Donner la forme réduite de $s$.

**4)** On pose $s_1 = s$ et, pour tout $n \in \mathbb{N}^*$, $s_{n+1} = s \circ s_n$.

**a)** Caractériser $s_3$.

**b)** Soit $p = 10^{2011}$. Montrer que $s_{p-1}$ est une homothétie de rapport négatif.

**5)** Pour tout point $M$ du plan, on pose $M_1 = r_1(M)$, $M_2 = r_2(M)$ et $M' = s(M)$.

**a)** Déterminer $M_1$ et $M_2$ dans chacune des positions suivantes de $M$ : $M$ est en $I$ ; en $K$ ; ou en $A$.

**b)** Montrer que, pour tout $M$ distinct de $A$, le triangle $AMM'$ est rectangle.

**c)** Déterminer l'ensemble $\Gamma$ des points $M$ du plan tels que $M$, $M_1$ et $M_2$ soient alignés. (On pourra considérer les triangles $IMM_2$, $KMM_1$ et l'angle $\left(\overrightarrow{MK}, \overrightarrow{MI}\right)$.)

**6)** On suppose dans cette question que $M$ est situé sur le cercle de diamètre $[AC]$, $M$ distinct du point $A$. Montrer que :

**a)** la droite $(M_1M_2)$ passe par un point fixe que l'on déterminera ;

**b)** la droite $(MM')$ passe par un point fixe que l'on déterminera ;

**c)** l'angle $\left(\overrightarrow{M_1M_2}, \overrightarrow{MM'}\right)$ a une mesure constante $\alpha$ modulo $\pi$ que l'on déterminera.
""", r"""
On prend $a$ comme unité et le repère orthonormé direct d'origine $A$ d'axe $(AB)$, $w = e^{i\frac{\pi}{3}}$ : $z_A = 0$, $z_B = 1$, $z_C = w = \dfrac{1}{2} + i\dfrac{\sqrt{3}}{2}$, $z_G = \dfrac{1}{2} + i\dfrac{\sqrt{3}}{6}$, $z_I = \dfrac{3}{4} + i\dfrac{\sqrt{3}}{4}$, $z_J = \dfrac{1}{4} + i\dfrac{\sqrt{3}}{4}$, $z_K = \dfrac{1}{2}$.

**1. a)** Figure : triangle équilatéral $ABC$ ($[AB]$ horizontal), son centre $G$ et les milieux $I$, $J$, $K$.

**b)** $IB = \dfrac{a}{2} = AJ$ et $I \neq B$. $\overrightarrow{IB}$ et $\overrightarrow{AJ}$ ne sont pas égaux (ils ne sont pas colinéaires) : le déplacement qui envoie $I$ sur $A$ et $B$ sur $J$ n'est pas une translation, **c'est une unique rotation $r_1$**.

**c)** $\dfrac{z_J - z_A}{z_B - z_I} = \dfrac{\frac{1}{4} + i\frac{\sqrt{3}}{4}}{\frac{1}{4} - i\frac{\sqrt{3}}{4}} = e^{i\frac{2\pi}{3}}$ : **angle $\dfrac{2\pi}{3}$**. $r_1(z) = e^{i\frac{2\pi}{3}}z + b$ avec $r_1(I) = A$ : $b = \dfrac{3}{4} - i\dfrac{\sqrt{3}}{4}$ ; centre $\dfrac{b}{1 - e^{i\frac{2\pi}{3}}} = \dfrac{1}{2} = z_K$. **$r_1$ est la rotation de centre $K$ et d'angle $\dfrac{2\pi}{3}$** (en effet $KI = KA$, $KB = KJ$ et $\left(\overrightarrow{KI}, \overrightarrow{KA}\right) = \dfrac{2\pi}{3}$).

**2. a)** $IC = IJ = \dfrac{a}{2}$ et $CIJ$ est équilatéral direct ($\left(\overrightarrow{IC}, \overrightarrow{IJ}\right) = \dfrac{\pi}{3}$), donc **$r_2(C) = J$** ; de même $IJK$ est équilatéral direct, donc **$r_2(J) = K$**.

**b)** $r_2$ transforme la droite $(CJ) = (AC)$ en la droite $(JK)$ : **$r_2\big((AC)\big) = (JK)$**, la droite des milieux parallèle à $(BC)$.

**3. a)** $\overrightarrow{GI} = -\dfrac{1}{2}\overrightarrow{GA}$ ($G$ est aux deux tiers de la médiane $[AI]$), et de même pour $B$ et $C$ : $h(A) = I$, $h(B) = J$, $h(C) = K$. **L'image du triangle $ABC$ par $h$ est le triangle $IJK$.**

**b)** $s = r_1 \circ h$ est la composée d'une homothétie et d'une rotation : **$s$ est une similitude directe, de rapport $\dfrac{1}{2} \times 1 = \dfrac{1}{2}$ et d'angle $\pi + \dfrac{2\pi}{3} = -\dfrac{\pi}{3} \pmod{2\pi}$**.

**c)** $s(A) = r_1(h(A)) = r_1(I) = A$ : **$A$ est le centre de $s$**.

**d)** $s$ est la composée commutative de l'homothétie de centre $A$ et de rapport $\dfrac{1}{2}$ et de la rotation de centre $A$ et d'angle $-\dfrac{\pi}{3}$ : **$s = h_{\left(A, \frac{1}{2}\right)} \circ r_{\left(A, -\frac{\pi}{3}\right)}$** ; en complexes, $s(z) = \dfrac{1}{2}e^{-i\frac{\pi}{3}}z$.

**4. a)** $s_n = s^n$ a pour centre $A$, rapport $\left(\dfrac{1}{2}\right)^n$ et angle $-\dfrac{n\pi}{3}$. Pour $n = 3$ : angle $-\pi$, **$s_3$ est l'homothétie de centre $A$ et de rapport $-\dfrac{1}{8}$**.

**b)** $p - 1 = 10^{2011} - 1$ s'écrit avec $2011$ chiffres $9$ : il est divisible par $3$ et impair. $p - 1 = 3m$ avec $m$ impair, donc $s_{p-1} = (s_3)^m$ est l'homothétie de centre $A$ et de rapport $\left(-\dfrac{1}{8}\right)^m < 0$ ($m$ impair). **$s_{p-1}$ est une homothétie de rapport négatif.**

**5. a)** $M = I$ : $M_1 = r_1(I) = A$ et $M_2 = I$ (centre de $r_2$).

$M = K$ : $M_1 = K$ (centre de $r_1$) et $M_2 = r_2(K) = B$ ($IKB$ est équilatéral direct).

$M = A$ : $r_1(A) = e^{i\frac{2\pi}{3}} \cdot 0 + b = \dfrac{3}{4} - i\dfrac{\sqrt{3}}{4}$ et $r_2(A) = z_I + w(0 - z_I) = \dfrac{3}{4} - i\dfrac{\sqrt{3}}{4}$ : **$M_1 = M_2$**, symétrique de $I$ par rapport à $(AB)$.

**b)** $z_{M'} = q z_M$ avec $q = \dfrac{1}{2}e^{-i\frac{\pi}{3}} = \dfrac{1}{4} - i\dfrac{\sqrt{3}}{4}$. Pour $M \neq A$ :
$$\dfrac{z_A - z_{M'}}{z_M - z_{M'}} = \dfrac{-q}{1 - q} = \dfrac{-\frac{1}{4} + i\frac{\sqrt{3}}{4}}{\frac{3}{4} + i\frac{\sqrt{3}}{4}} = i\dfrac{\sqrt{3}}{3},$$
imaginaire pur : **le triangle $AMM'$ est rectangle en $M'$**.

**c)** Pour $M$ distinct de $K$ et de $I$ : le triangle $KMM_1$ est isocèle en $K$ d'angle $\dfrac{2\pi}{3}$ en $K$, donc $\left(\overrightarrow{MM_1}, \overrightarrow{MK}\right) = \dfrac{\pi}{6}$ ; le triangle $IMM_2$ est équilatéral, et $\left(\overrightarrow{MI}, \overrightarrow{MM_2}\right) = -\dfrac{\pi}{3}$. Par Chasles :
$$\left(\overrightarrow{MM_1}, \overrightarrow{MM_2}\right) = \dfrac{\pi}{6} + \left(\overrightarrow{MK}, \overrightarrow{MI}\right) - \dfrac{\pi}{3} = \left(\overrightarrow{MK}, \overrightarrow{MI}\right) - \dfrac{\pi}{6}.$$
$M$, $M_1$, $M_2$ sont alignés si et seulement si $\left(\overrightarrow{MK}, \overrightarrow{MI}\right) = \dfrac{\pi}{6} \pmod \pi$. Or $\left(\overrightarrow{AK}, \overrightarrow{AI}\right) = \dfrac{\pi}{6}$ : c'est l'ensemble des points du cercle circonscrit au triangle $AKI$, privé de $K$ et $I$. Pour $M = K$ ou $M = I$, deux des trois points sont confondus : ils sont alignés.

$JA = JK = JI = \dfrac{1}{2}$ ($J$ milieu de $[AC]$, $JK$ et $JI$ droites des milieux) : **$\Gamma$ est le cercle de centre $J$ et de rayon $\dfrac{a}{2}$, c'est-à-dire le cercle de diamètre $[AC]$**.

**6. a)** $M \in \Gamma$, donc $M$, $M_1$, $M_2$ sont alignés et $(M_1M_2) = (MM_1)$ (si $M_1 \neq M_2$, c'est-à-dire $M \neq A$). Angle inscrit dans $\Gamma$ : $\left(\overrightarrow{MK}, \overrightarrow{MA}\right) = \left(\overrightarrow{IK}, \overrightarrow{IA}\right) = -\dfrac{\pi}{6} \pmod \pi$ ; et $\left(\overrightarrow{MK}, \overrightarrow{MM_1}\right) = -\dfrac{\pi}{6}$. Donc $M$, $M_1$, $A$ sont alignés : **la droite $(M_1M_2)$ passe par le point fixe $A$**.

**b)** $\left(\overrightarrow{MA}, \overrightarrow{MM'}\right) = \arg\dfrac{z_{M'} - z_M}{z_A - z_M} = \arg(1 - q) = \dfrac{\pi}{6}$, et l'angle inscrit donne $\left(\overrightarrow{MA}, \overrightarrow{MK}\right) = \dfrac{\pi}{6} \pmod \pi$. Donc $M$, $M'$, $K$ sont alignés : **la droite $(MM')$ passe par le point fixe $K$** (pour $M \neq K$ ; si $M = K$, $(MM')$ passe évidemment par $K$).

**c)** $(M_1M_2) = (MA)$ et $(MM') = (MK)$, donc $\left(\overrightarrow{M_1M_2}, \overrightarrow{MM'}\right) = \left(\overrightarrow{MA}, \overrightarrow{MK}\right) = \dfrac{\pi}{6} \pmod \pi$ : **$\alpha = \dfrac{\pi}{6}$**.
""", checks=[
    "close((Rational(1, 4) + sqrt(3)*I/4)/(1 - (Rational(3, 4) + sqrt(3)*I/4)), exp(2*I*pi/3)) and close((Rational(3, 4) - sqrt(3)*I/4)/(1 - exp(2*I*pi/3)), Rational(1, 2))",
    "close(Rational(3, 4) + sqrt(3)*I/4 + exp(I*pi/3)*(exp(I*pi/3) - (Rational(3, 4) + sqrt(3)*I/4)), Rational(1, 4) + sqrt(3)*I/4) and close(Rational(3, 4) + sqrt(3)*I/4 + exp(I*pi/3)*(Rational(1, 4) + sqrt(3)*I/4 - (Rational(3, 4) + sqrt(3)*I/4)), Rational(1, 2))",
    "close(exp(2*I*pi/3)*(Rational(1, 2) + sqrt(3)*I/6 - (0 - (Rational(1, 2) + sqrt(3)*I/6))/2) + Rational(3, 4) - sqrt(3)*I/4, 0)",
    "close((exp(-I*pi/3)/2)**3, -Rational(1, 8)) and close(Mod(10**2011 - 1, 6), 3)",
    "close(Rational(3, 4) + sqrt(3)*I/4 + exp(I*pi/3)*(Rational(1, 2) - (Rational(3, 4) + sqrt(3)*I/4)), 1) and close(Rational(3, 4) + sqrt(3)*I/4 - exp(I*pi/3)*(Rational(3, 4) + sqrt(3)*I/4), Rational(3, 4) - sqrt(3)*I/4)",
    "close(-(exp(-I*pi/3)/2)/(1 - exp(-I*pi/3)/2), sqrt(3)*I/3) and close(arg(1 - exp(-I*pi/3)/2), pi/6)",
    "all(close(im((Rational(3, 4) + sqrt(3)*I/4 + exp(I*pi/3)*(M - Rational(3, 4) - sqrt(3)*I/4) - M)/(exp(2*I*pi/3)*M + Rational(3, 4) - sqrt(3)*I/4 - M)), 0) for M in [Rational(1, 4) + sqrt(3)*I/4 + exp(I*th)/2 for th in (Rational(3, 10), 1, 2, 4)])",
    "all(close(im((exp(2*I*pi/3)*M + Rational(3, 4) - sqrt(3)*I/4)/M), 0) and close(im((exp(-I*pi/3)/2*M - Rational(1, 2))/(M - Rational(1, 2))), 0) for M in [Rational(1, 4) + sqrt(3)*I/4 + exp(I*th)/2 for th in (Rational(3, 10), 1, 2, 4)])",
])


# ═══════════════════════════════ 2012 — session complémentaire ════════════════

_add("bac-c-2012-sc-math-ex4", r"""
**Exercice 4 (6 points)**

Dans le plan orienté on considère un carré direct $ABCD$ de côté $a$ ($a > 0$). Soient $E$ et $F$ les symétriques respectifs des points $C$ et $B$ par rapport à $(AD)$. Soit $G$ le point tel que le triangle $DBG$ soit équilatéral direct. Soient $I$ et $J$ les milieux respectifs des segments $[DB]$ et $[DF]$.

**1. a)** Faire une figure illustrant les données précédentes que l'on complétera au fur et à mesure.

**b)** Montrer qu'il existe une unique rotation $r_1$ qui transforme $D$ en $G$ et $F$ en $B$. Préciser l'angle et le centre de $r_1$.

**c)** Soit la rotation $r_2$ qui transforme $G$ en $E$ et $B$ en $A$. Préciser l'angle et le centre de $r_2$.

**d)** On pose $r = r_2 \circ r_1$. Déterminer $r(D)$ et $r(F)$. Caractériser $r$.

**2)** On considère l'homothétie $h$ de centre $B$ et de rapport $k = \dfrac{1}{2}$. On note $s = h \circ r$.

**a)** Montrer que $s$ est une similitude directe. Préciser le rapport et un angle de $s$.

**b)** Soit $\Omega$ le centre de $s$. Montrer que $\Omega$ appartient à deux cercles $\Gamma_1$ et $\Gamma_2$ que l'on déterminera.

**c)** Déterminer deux réels $\alpha$ et $\beta$ tels que $\Omega$ soit le barycentre du système $\{(E, \alpha) ; (I, \beta)\}$. Placer $\Omega$ sur la figure.

**3)** On considère l'ensemble $\Gamma$ des points $M$ du plan tels que $MA + ME = 2a$, où $a$ est la longueur du côté du carré $ABCD$.

**a)** Montrer que $\Gamma$ est une ellipse passant par $D$.

**b)** Préciser les sommets, les longueurs des axes de $\Gamma$ et calculer son excentricité $e$.

**c)** Déterminer $\Gamma' = s(\Gamma)$ puis construire $\Gamma$ et $\Gamma'$.
""", r"""
On prend $a$ comme unité, repère orthonormé direct $\left(A ; \overrightarrow{AB}, \overrightarrow{AD}\right)$ : $z_A = 0$, $z_B = 1$, $z_C = 1 + i$, $z_D = i$. La symétrie d'axe $(AD)$ s'écrit $z \mapsto -\bar z$ : $z_E = -1 + i$, $z_F = -1$. $z_G = z_D + e^{i\frac{\pi}{3}}(z_B - z_D) = \dfrac{1 + \sqrt{3}}{2}(1 + i)$, $z_I = \dfrac{1 + i}{2}$, $z_J = \dfrac{-1 + i}{2}$. $ADEF$ est un carré direct de centre $J$.

**1. a)** Figure : les carrés $ABCD$ et $FADE$ accolés le long de $[AD]$, le triangle équilatéral $DBG$ construit sur la diagonale $[DB]$ du côté de $C$, et les centres $I$ et $J$.

**b)** $DF = DB = \sqrt{2}\,a$ et $GB = DB$ (triangle équilatéral) : $DF = GB$, avec $D \neq F$. $\dfrac{z_B - z_G}{z_F - z_D} = e^{i\frac{\pi}{6}} \neq 1$ : il existe une unique rotation $r_1$ telle que $r_1(D) = G$ et $r_1(F) = B$, **d'angle $\dfrac{\pi}{6}$**. $r_1(z) = e^{i\frac{\pi}{6}}z + b_1$ et son centre a pour affixe $i(2 + \sqrt{3})$ : **c'est le point $\Omega_1$ de la demi-droite $[AD)$ tel que $A\Omega_1 = (2 + \sqrt{3})a$**.

**c)** $\dfrac{z_A - z_E}{z_B - z_G} = e^{i\frac{\pi}{3}}$ : **angle $\dfrac{\pi}{3}$**. Son centre $\omega_2$ vérifie $\omega_2 B = \omega_2 A$ et $\left(\overrightarrow{\omega_2 B}, \overrightarrow{\omega_2 A}\right) = \dfrac{\pi}{3}$ : le triangle $\omega_2 BA$ est équilatéral direct. **Le centre de $r_2$ est le point $\omega_2$ tel que $AB\omega_2$ soit équilatéral, situé sous $(AB)$**, d'affixe $\dfrac{1}{2} - i\dfrac{\sqrt{3}}{2}$.

**d)** $r(D) = r_2(r_1(D)) = r_2(G) = E$ et $r(F) = r_2(B) = A$. $r$ est un déplacement d'angle $\dfrac{\pi}{6} + \dfrac{\pi}{3} = \dfrac{\pi}{2}$, donc une rotation ; elle envoie $D$ sur $E$ et $F$ sur $A$ : son centre est le centre $J$ du carré direct $FADE$ ($JD = JE$, $JF = JA$ et ces angles valent $\dfrac{\pi}{2}$). **$r$ est la rotation de centre $J$ et d'angle $\dfrac{\pi}{2}$** ; $r(z) = i(z + 1)$.

**2. a)** $s = h \circ r$ est la composée d'une rotation et d'une homothétie : **$s$ est une similitude directe de rapport $\dfrac{1}{2}$ et d'angle $\dfrac{\pi}{2}$**. $h(z) = \dfrac{1}{2}z + \dfrac{1}{2}$, donc $s(z) = \dfrac{i}{2}z + \dfrac{1 + i}{2}$.

**b)** $r(E) = F$ ($E$ et $F$ sont deux sommets consécutifs du carré direct $FADE$ de centre $J$) et $h(F) = A$ ($A$ est le milieu de $[BF]$), donc **$s(E) = A$** ; $r(A) = D$ et $h(D) = I$ (milieu de $[BD]$), donc **$s(A) = I$**.

L'angle de $s$ vaut $\dfrac{\pi}{2}$ : $\left(\overrightarrow{\Omega E}, \overrightarrow{\Omega A}\right) = \dfrac{\pi}{2}$ et $\left(\overrightarrow{\Omega A}, \overrightarrow{\Omega I}\right) = \dfrac{\pi}{2}$. **$\Omega$ appartient au cercle $\Gamma_1$ de diamètre $[AE]$ et au cercle $\Gamma_2$ de diamètre $[AI]$.**

**c)** $s \circ s$ a pour centre $\Omega$, rapport $\dfrac{1}{4}$ et angle $\pi$ : c'est l'homothétie de centre $\Omega$ et de rapport $-\dfrac{1}{4}$, et $s \circ s(E) = s(A) = I$. Donc $\overrightarrow{\Omega I} = -\dfrac{1}{4}\overrightarrow{\Omega E}$, soit $\overrightarrow{\Omega E} + 4\,\overrightarrow{\Omega I} = \vec 0$ : **$\Omega = \text{bar}\{(E, 1) ; (I, 4)\}$** ($\alpha = 1$, $\beta = 4$). $z_\Omega = \dfrac{-1 + i + 2 + 2i}{5} = \dfrac{1 + 3i}{5}$ : $\Omega$ est sur $[EI]$, avec $I\Omega = \dfrac{1}{5}IE$.

**3. a)** $AE = \sqrt{2}\,a < 2a$ : l'ensemble des points $M$ tels que $MA + ME = 2a$ est **l'ellipse de foyers $A$ et $E$ et de grand axe $2a$**. $DA + DE = a + a = 2a$ : **$D \in \Gamma$**.

**b)** Centre : le milieu $J$ de $[AE]$. Demi-grand axe $a$, demi-distance focale $c = \dfrac{AE}{2} = \dfrac{\sqrt{2}}{2}a$, demi-petit axe $b = \sqrt{a^2 - c^2} = \dfrac{\sqrt{2}}{2}a$.

**Longueurs des axes : $2a$ (grand axe, porté par $(AE)$) et $\sqrt{2}\,a$ (petit axe, porté par $(DF)$).** Sommets du petit axe : $D$ et $F$ ($JD = JF = \dfrac{\sqrt{2}}{2}a$). Sommets du grand axe : les deux points de $(AE)$ à la distance $a$ de $J$, d'affixes $\dfrac{-1 + i}{2}\left(1 \pm \sqrt{2}\right)$. **Excentricité : $e = \dfrac{c}{a} = \dfrac{\sqrt{2}}{2}$.**

**c)** Une similitude de rapport $\dfrac{1}{2}$ transforme l'ellipse de foyers $A$, $E$ et de grand axe $2a$ en l'ellipse de foyers $s(A) = I$, $s(E) = A$ et de grand axe $a$ : **$\Gamma'$ est l'ensemble des points $M$ tels que $MA + MI = a$**. Son centre est $s(J)$, milieu de $[AI]$, son excentricité est encore $\dfrac{\sqrt{2}}{2}$ et ses sommets du petit axe sont $s(D)$ et $s(F)$, milieux respectifs de $[AD]$ et $[AB]$.
""", checks=[
    "close(I + exp(I*pi/3)*(1 - I), (1 + sqrt(3))/2*(1 + I)) and close((1 - (1 + sqrt(3))/2*(1 + I))/(-1 - I), exp(I*pi/6))",
    "close(((1 + sqrt(3))/2*(1 + I) - exp(I*pi/6)*I)/(1 - exp(I*pi/6)), I*(2 + sqrt(3)))",
    "close((0 - (-1 + I))/(1 - (1 + sqrt(3))/2*(1 + I)), exp(I*pi/3)) and close((0 - exp(I*pi/3)*1)/(1 - exp(I*pi/3)), Rational(1, 2) - sqrt(3)*I/2)",
    "close(I*(I + 1), -1 + I) and close(I*(-1 + 1), 0) and close(I/(1 - I), (-1 + I)/2)",
    "close((I/2*(-1 + I) + (1 + I)/2), 0) and close((1 + I)/2/(1 - I/2), (1 + 3*I)/5) and close((-1 + I + 4*(1 + I)/2)/5, (1 + 3*I)/5)",
    "close(Abs((1 + 3*I)/5 - (-1 + I)/2), Abs(-1 + I)/2) and close(Abs((1 + 3*I)/5 - (1 + I)/4), Abs(1 + I)/4)",
    "close(Abs(I) + Abs(I - (-1 + I)), 2) and close(Abs(-1) + Abs(-1 - (-1 + I)), 2) and close(sqrt(1 - Rational(1, 2)), sqrt(2)/2) and close(Abs((-1 + I)/2*(1 + sqrt(2))) + Abs((-1 + I)/2*(1 + sqrt(2)) - (-1 + I)), 2)",
])


# ═══════════════════════════════ 2012 — session normale ═══════════════════════
# Texte relu sur le PDF officiel : l'OCR en base avait plusieurs erreurs
# (f = s_JC∘s_JE∘s_KE, s(E) = I, M_1960).

_add("bac-c-2012-sn-math-ex5", r"""
**Exercice 5 (6 points)**

Dans le plan orienté on considère un triangle équilatéral direct $ABC$ de côté $a$ ($a > 0$), de centre $G$. Soient $I$, $J$ et $K$ les milieux respectifs des segments $[BC]$, $[CA]$ et $[AB]$. Le point $E$ est le symétrique de $K$ par rapport à $I$.

**1)** Faire une figure illustrant les données précédentes que l'on complétera au fur et à mesure.

**2. a)** Montrer qu'il existe une unique rotation $r_1$ qui transforme $B$ en $I$ et $J$ en $A$.

**b)** Déterminer les éléments caractéristiques de $r_1$.

**3)** Soit $t$ la translation de vecteur $\overrightarrow{AJ}$. On pose $r_2 = t \circ r_1$ et $f = s_{(JC)} \circ s_{(JE)} \circ s_{(KE)}$.

**a)** Déterminer $r_2(J)$ et caractériser $r_2$.

**b)** Déterminer deux droites $\Delta_1$ et $\Delta_2$ telles que $r_1 = s_{(KC)} \circ s_{\Delta_1}$ et $r_2 = s_{(JC)} \circ s_{\Delta_2}$. En déduire que $f = t_{\overrightarrow{AJ}} \circ s_{(KC)}$.

**c)** Déterminer l'image du triangle $BIK$ par $f$. Justifier que $f$ est une symétrie glissante et donner sa forme réduite.

**4. a)** Montrer qu'il existe une unique similitude directe $s$ qui transforme $E$ en $I$ et $C$ en $G$.

**b)** Déterminer un angle et le rapport de $s$.

**c)** Montrer que le centre de $s$ est situé sur les cercles circonscrits aux triangles $BCG$ et $BEI$. Préciser ce centre.

**5)** Dans cette question, $M$ est un point variable du cercle $\Gamma$ de diamètre $[BC]$. On note $s(M) = M'$.

**a)** Déterminer le lieu géométrique $\Gamma'$ du point $M'$ lorsque $M$ décrit $\Gamma$.

**b)** Montrer que pour tout point $M$ de $\Gamma$ distinct de $B$, la droite $(MM')$ passe par le point $K$.

**c)** En déduire un programme de construction de $M'$ à partir d'une position de $M$ sur $\Gamma$. Placer $M$ et $M'$ en supposant que les points $B$, $M$ et $C$ se succèdent dans le sens trigonométrique sur $\Gamma$.

**6)** Pour tout entier naturel $n \geq 2$, on pose $s^2 = s \circ s$ et $s^n = s \circ s^{n-1}$. On définit une suite de points $(M_n)$ par $M_0 = E$, $M_1 = s(M_0)$ et $M_n = s^n(M_0)$.

**a)** Sur une nouvelle figure, placer les points $B$, $M_0$, $M_1$, $M_2$, $M_3$ (pour la construction, on pourra prendre la droite $(BE)$ verticale avec $BE = 6$ cm).

**b)** Calculer en fonction de $n$ et $a$ la somme $S_n = M_0M_1 + M_1M_2 + \cdots + M_nM_{n+1}$.

**c)** Calculer la limite $\displaystyle\lim_{n \to +\infty} S_n$ et l'interpréter.

**d)** Justifier que $M_{1960} \in (BM_4)$ et $M_{2012} \in (BG)$.
""", r"""
On prend $a$ comme unité et le repère orthonormé direct d'origine $A$ d'axe $(AB)$, $w = e^{i\frac{\pi}{3}}$ : $z_A = 0$, $z_B = 1$, $z_C = w$, $z_G = \dfrac{1}{2} + i\dfrac{\sqrt{3}}{6}$, $z_I = \dfrac{3}{4} + i\dfrac{\sqrt{3}}{4}$, $z_J = \dfrac{1}{4} + i\dfrac{\sqrt{3}}{4}$, $z_K = \dfrac{1}{2}$, $z_E = 2z_I - z_K = 1 + i\dfrac{\sqrt{3}}{2}$. $\overrightarrow{BE}$ a pour affixe $i\dfrac{\sqrt{3}}{2}$ : $(BE)$ est perpendiculaire à $(AB)$ et $BE = \dfrac{\sqrt{3}}{2}a$.

**1)** Figure : triangle équilatéral $ABC$, son centre $G$, les milieux $I$, $J$, $K$ et le point $E$ (au-dessus de $B$ : $I$ est le milieu de $[KE]$ et de $[BC]$, donc $KBEC$ est un parallélogramme).

**2. a)** $BJ = IA$ (médianes du triangle équilatéral) et $B \neq J$. $\dfrac{z_A - z_I}{z_J - z_B} = \dfrac{-\frac{3}{4} - i\frac{\sqrt{3}}{4}}{-\frac{3}{4} + i\frac{\sqrt{3}}{4}} = e^{i\frac{\pi}{3}} \neq 1$ : **il existe une unique rotation $r_1$, d'angle $\dfrac{\pi}{3}$**, telle que $r_1(B) = I$ et $r_1(J) = A$.

**b)** $KB = KI$ et $KJ = KA$ (les triangles $KBI$ et $KJA$ sont équilatéraux de côté $\dfrac{a}{2}$), avec $\left(\overrightarrow{KB}, \overrightarrow{KI}\right) = \dfrac{\pi}{3}$ : **$r_1$ est la rotation de centre $K$ et d'angle $\dfrac{\pi}{3}$**. $r_1(z) = w\left(z - \dfrac{1}{2}\right) + \dfrac{1}{2}$.

**3. a)** $r_2(J) = t(r_1(J)) = t(A) = J$. $r_2$ est un déplacement d'angle $\dfrac{\pi}{3}$ qui fixe $J$ : **$r_2$ est la rotation de centre $J$ et d'angle $\dfrac{\pi}{3}$**.

**b)** $r_1 = s_{(KC)} \circ s_{\Delta_1}$ avec $\Delta_1$ passant par $K$ et l'angle de $\Delta_1$ à $(KC)$ égal à $\dfrac{\pi}{6}$ : $(KC) \perp (AB)$, donc $\Delta_1$ fait un angle $\dfrac{\pi}{3}$ avec $(AB)$, elle est parallèle à $(AC)$ : **$\Delta_1 = (KI)$** (droite des milieux).

$r_2 = s_{(JC)} \circ s_{\Delta_2}$ avec $\Delta_2$ passant par $J$ et l'angle de $\Delta_2$ à $(JC) = (AC)$ égal à $\dfrac{\pi}{6}$ : $\Delta_2$ fait l'angle $\dfrac{\pi}{6}$ avec $(AB)$. $\overrightarrow{JE}$ a pour affixe $\dfrac{3}{4} + i\dfrac{\sqrt{3}}{4} = \dfrac{\sqrt{3}}{2}e^{i\frac{\pi}{6}}$ : **$\Delta_2 = (JE)$**.

Alors $f = s_{(JC)} \circ s_{(JE)} \circ s_{(KE)} = r_2 \circ s_{(KE)} = t \circ r_1 \circ s_{(KE)} = t \circ s_{(KC)} \circ s_{(KI)} \circ s_{(KE)}$. Or $K$, $I$, $E$ sont alignés, donc $(KI) = (KE)$ et $s_{(KI)} \circ s_{(KE)} = \text{Id}$ : **$f = t_{\overrightarrow{AJ}} \circ s_{(KC)}$**.

**c)** $s_{(KC)}$ échange $A$ et $B$, $I$ et $J$, et fixe $K$ et $C$ ; puis $t_{\overrightarrow{AJ}}$ : $f(B) = t(A) = J$, $f(I) = t(J) = C$ ($\overrightarrow{AJ} = \overrightarrow{JC}$), $f(K) = t(K) = I$ ($\overrightarrow{AJ} = \overrightarrow{KI}$). **$f(BIK) = JCI$.**

$f$ est un antidéplacement ; $f \circ f$ est la translation de vecteur $\overrightarrow{KC}$ (en complexes $f(z) = -\bar z + \dfrac{5}{4} + i\dfrac{\sqrt{3}}{4}$ et $f \circ f(z) = z + i\dfrac{\sqrt{3}}{2}$), qui n'est pas l'identité : **$f$ est une symétrie glissante**, de vecteur $\vec u = \dfrac{1}{2}\overrightarrow{KC}$. Son axe passe par le milieu $L$ de $[K\,f(K)] = [KI]$ (qui est aussi le milieu de $[B\,f(B)] = [BJ]$) et il est parallèle à $\vec u$. **Forme réduite : $f = t_{\frac{1}{2}\overrightarrow{KC}} \circ s_D$, où $D$ est la perpendiculaire à $(AB)$ passant par le milieu $L$ de $[KI]$.**

**4. a)** $E \neq C$ et $I \neq G$ : il existe une unique similitude directe $s$ telle que $s(E) = I$ et $s(C) = G$.

**b)** $\dfrac{z_G - z_I}{z_C - z_E} = \dfrac{-\frac{1}{4} - i\frac{\sqrt{3}}{12}}{-\frac{1}{2}} = \dfrac{1}{2} + i\dfrac{\sqrt{3}}{6} = \dfrac{\sqrt{3}}{3}e^{i\frac{\pi}{6}}$ : **angle $\dfrac{\pi}{6}$, rapport $\dfrac{\sqrt{3}}{3}$**.

**c)** Soit $\Omega$ le centre de $s$ : $\left(\overrightarrow{\Omega C}, \overrightarrow{\Omega G}\right) = \dfrac{\pi}{6}$ et $\left(\overrightarrow{\Omega E}, \overrightarrow{\Omega I}\right) = \dfrac{\pi}{6}$. Or $\left(\overrightarrow{BC}, \overrightarrow{BG}\right) = \dfrac{\pi}{6}$ ($(BG)$ est la bissectrice de l'angle $\widehat{ABC}$) et $\left(\overrightarrow{BE}, \overrightarrow{BI}\right) = \dfrac{\pi}{6}$ ($\overrightarrow{BE}$ est perpendiculaire à $(AB)$ et $\left(\overrightarrow{BA}, \overrightarrow{BC}\right) = -\dfrac{\pi}{3}$). Par le théorème de l'angle inscrit, **$\Omega$ est sur les cercles circonscrits aux triangles $BCG$ et $BEI$**.

Ces deux cercles passent par $B$ ; vérifions que $B$ est le centre : $\dfrac{BI}{BE} = \dfrac{1/2}{\sqrt{3}/2} = \dfrac{\sqrt{3}}{3}$ et $\left(\overrightarrow{BE}, \overrightarrow{BI}\right) = \dfrac{\pi}{6}$, donc la similitude de centre $B$, de rapport $\dfrac{\sqrt{3}}{3}$ et d'angle $\dfrac{\pi}{6}$ envoie $E$ sur $I$ : c'est $s$. **Le centre de $s$ est $B$.**

**5. a)** $\Gamma$ est le cercle de diamètre $[BC]$ ; $s(B) = B$ et $s(C) = G$ : **$\Gamma'$ est le cercle de diamètre $[BG]$**.

**b)** $\widehat{BKC}$ est droit ($(CK)$ est une hauteur), donc $K \in \Gamma$. La similitude $s$ de centre $B$ envoie $C$ sur $G$ et $M$ sur $M'$ : les triangles $BCG$ et $BMM'$ sont directement semblables, d'où $\left(\overrightarrow{MB}, \overrightarrow{MM'}\right) = \left(\overrightarrow{CB}, \overrightarrow{CG}\right)$. Comme $G \in (CK)$, $\left(\overrightarrow{CB}, \overrightarrow{CG}\right) = \left(\overrightarrow{CB}, \overrightarrow{CK}\right)$, et par l'angle inscrit dans $\Gamma$, $\left(\overrightarrow{CB}, \overrightarrow{CK}\right) = \left(\overrightarrow{MB}, \overrightarrow{MK}\right) \pmod \pi$. Donc $\left(\overrightarrow{MB}, \overrightarrow{MM'}\right) = \left(\overrightarrow{MB}, \overrightarrow{MK}\right) \pmod \pi$ : **$M$, $M'$ et $K$ sont alignés**.

**c)** Le triangle $BCG$ est isocèle en $G$ ($GB = GC$), donc $BMM'$ est isocèle en $M'$ : $M'B = M'M$. **Programme : tracer la droite $(MK)$ et la médiatrice de $[BM]$ ; $M'$ est leur point d'intersection** (il est aussi sur le cercle $\Gamma'$ de diamètre $[BG]$).

**6. a)** Figure : $M_0 = E$, $M_1 = s(E) = I$, puis chaque point s'obtient en tournant de $\dfrac{\pi}{6}$ autour de $B$ et en multipliant la distance à $B$ par $\dfrac{\sqrt{3}}{3}$ ; la ligne $M_0M_1M_2M_3$ s'enroule vers $B$.

**b)** $M_{k+1}M_{k+2} = s(M_k)s(M_{k+1}) = \dfrac{\sqrt{3}}{3}M_kM_{k+1}$ : suite géométrique de raison $q = \dfrac{\sqrt{3}}{3}$ et de premier terme $M_0M_1 = EI = \dfrac{a}{2}$. Donc
$$S_n = \dfrac{a}{2} \cdot \dfrac{1 - q^{n+1}}{1 - q} = \dfrac{a}{2} \cdot \dfrac{1 - \left(\frac{\sqrt{3}}{3}\right)^{n+1}}{1 - \frac{\sqrt{3}}{3}}.$$

**c)** $0 < q < 1$, donc $q^{n+1} \to 0$ et $\displaystyle\lim_{n \to +\infty} S_n = \dfrac{a}{2} \cdot \dfrac{1}{1 - \frac{\sqrt{3}}{3}} = \dfrac{a\sqrt{3}}{2(\sqrt{3} - 1)} = \dfrac{(3 + \sqrt{3})a}{4}$. **La longueur de la ligne brisée $M_0M_1 \ldots M_n$, qui s'enroule autour de $B$, reste finie : elle tend vers $\dfrac{(3 + \sqrt{3})a}{4}$.**

**d)** $s^{1956}$ a pour centre $B$ et pour angle $\dfrac{1956\pi}{6} = 326\pi \equiv 0$ : c'est une homothétie de centre $B$ (de rapport positif), et $M_{1960} = s^{1956}(M_4)$. Donc **$M_{1960} \in (BM_4)$**.

$\left(\overrightarrow{BE}, \overrightarrow{BM_{2012}}\right) = \dfrac{2012\pi}{6} = 335\pi + \dfrac{\pi}{3} \equiv \dfrac{4\pi}{3} \pmod{2\pi}$. $\overrightarrow{BE}$ a pour argument $\dfrac{\pi}{2}$, donc $\overrightarrow{BM_{2012}}$ a pour argument $\dfrac{\pi}{2} + \dfrac{4\pi}{3} \equiv -\dfrac{\pi}{6}$. Or $\overrightarrow{BG}$ a pour affixe $-\dfrac{1}{2} + i\dfrac{\sqrt{3}}{6}$, d'argument $\dfrac{5\pi}{6} = -\dfrac{\pi}{6} + \pi$ : $\overrightarrow{BM_{2012}}$ et $\overrightarrow{BG}$ sont colinéaires, **$M_{2012} \in (BG)$**.
""", checks=[
    "close((0 - (Rational(3, 4) + sqrt(3)*I/4))/(Rational(1, 4) + sqrt(3)*I/4 - 1), exp(I*pi/3)) and close(exp(I*pi/3)*(1 - Rational(1, 2)) + Rational(1, 2), Rational(3, 4) + sqrt(3)*I/4)",
    "close(exp(I*pi/3)*(Rational(1, 4) + sqrt(3)*I/4 - Rational(1, 2)) + Rational(1, 2) + Rational(1, 4) + sqrt(3)*I/4, Rational(1, 4) + sqrt(3)*I/4) and close(1 + sqrt(3)*I/2 - (Rational(1, 4) + sqrt(3)*I/4), sqrt(3)/2*exp(I*pi/6))",
    "close(-conjugate(1) + Rational(5, 4) + sqrt(3)*I/4, Rational(1, 4) + sqrt(3)*I/4) and close(-conjugate(Rational(3, 4) + sqrt(3)*I/4) + Rational(5, 4) + sqrt(3)*I/4, exp(I*pi/3)) and close(-conjugate(Rational(1, 2)) + Rational(5, 4) + sqrt(3)*I/4, Rational(3, 4) + sqrt(3)*I/4)",
    "close(-conjugate(-conjugate(2 + I) + Rational(5, 4) + sqrt(3)*I/4) + Rational(5, 4) + sqrt(3)*I/4, 2 + I + sqrt(3)*I/2)",
    "close((Rational(1, 2) + sqrt(3)*I/6 - (Rational(3, 4) + sqrt(3)*I/4))/(exp(I*pi/3) - 1 - sqrt(3)*I/2), sqrt(3)/3*exp(I*pi/6)) and close(1 + sqrt(3)/3*exp(I*pi/6)*(1 + sqrt(3)*I/2 - 1), Rational(3, 4) + sqrt(3)*I/4)",
    "close(Abs(1 + sqrt(3)/3*exp(I*pi/6)*(exp(I*pi/3) - 1) - (Rational(1, 2) + sqrt(3)*I/6)), 0) and close(Abs(Rational(1, 2) - (1 + exp(I*pi/3))/2), Rational(1, 2))",
    "all(close(im((1 + sqrt(3)/3*exp(I*pi/6)*(M - 1) - M)/(Rational(1, 2) - M)), 0) for M in [(1 + exp(I*pi/3))/2 + exp(I*th)/2 for th in (Rational(3, 10), 1, 2, 5)])",
    "close(Rational(1, 2)/(1 - sqrt(3)/3), (3 + sqrt(3))/4) and close(Mod(1956, 12), 0) and close(cos(pi/2 + 2012*pi/6), cos(-pi/6)) and close(sin(pi/2 + 2012*pi/6), sin(-pi/6))",
])


# ═══════════════════════════════ 2013 — session complémentaire ════════════════

_add("bac-c-2013-sc-math-ex4", r"""
**Exercice 4 (5 points)**

Dans le plan orienté, on considère un losange direct $ABCD$ de centre $O$ et de côté $a$ ($a > 0$), tel que $\left(\overrightarrow{BC}, \overrightarrow{BA}\right) = \dfrac{\pi}{4} \, [2\pi]$. On considère les deux points $E$ et $F$ tels que $OEFD$ soit un carré direct.

**1)** Faire une figure illustrant les données précédentes que l'on complétera au fur et à mesure (on pourra prendre $(AC)$ horizontale).

**2. a)** Montrer qu'il existe une unique rotation $r$ qui transforme $A$ en $B$ et $D$ en $A$.

**b)** Préciser un angle et le centre de cette rotation.

**3. a)** Montrer qu'il existe une unique similitude directe $s$ qui transforme $B$ en $D$ et $D$ en $F$.

**b)** Déterminer le rapport et un angle de $s$.

**c)** Soit $H$ le projeté orthogonal de $D$ sur $(BF)$. Déterminer les images des droites $(BH)$ et $(DH)$ par $s$. En déduire que $H$ est le centre de $s$.

**d)** Préciser et placer sur la figure les images des sommets du carré $OEFD$ par la similitude $s$.

**4)** On munit le plan d'un repère orthonormé direct $\left(O ; \overrightarrow{OE}, \overrightarrow{OD}\right)$.

**a)** Déterminer les coordonnées des points $E$, $D$, $B$ et $F$ dans ce repère.

**b)** Donner l'expression complexe de la similitude $s$.

**c)** En utilisant 3. a), retrouver le rapport et l'angle de $s$, et calculer les coordonnées de $H$ dans le repère précédent.
""", r"""
On utilise dès maintenant le repère orthonormé direct $\left(O ; \overrightarrow{OE}, \overrightarrow{OD}\right)$ de la question 4 (son unité est $OD$). $OEFD$ est un carré direct : $z_E = 1$, $z_D = i$, $z_F = 1 + i$ ; $O$ est le milieu de $[BD]$ : $z_B = -i$. Les diagonales d'un losange sont perpendiculaires : $A$ et $C$ sont sur l'axe des abscisses. $(BO)$ est la bissectrice de l'angle $\widehat{ABC} = \dfrac{\pi}{4}$, donc $OA = OC = OB\tan\dfrac{\pi}{8} = \sqrt{2} - 1$ ; $ABCD$ étant direct, $z_A = 1 - \sqrt{2}$ et $z_C = \sqrt{2} - 1$.

**1)** Figure : losange $ABCD$ très allongé (diagonale $[BD]$ verticale, $[AC]$ horizontale), et le carré $OEFD$ construit sur $[OD]$, à droite de $(BD)$.

**2. a)** $AB = DA$ (côtés du losange) et $A \neq D$ : il existe un unique déplacement envoyant $A$ sur $B$ et $D$ sur $A$. $\overrightarrow{DA} \neq \overrightarrow{AB}$ (ils ne sont pas colinéaires), ce n'est pas une translation : **c'est une unique rotation $r$**.

**b)** Le coefficient de $r$ est $\dfrac{z_{r(A)} - z_{r(D)}}{z_A - z_D} = \dfrac{z_B - z_A}{z_A - z_D} = \dfrac{-(1 - \sqrt{2}) - i}{(1 - \sqrt{2}) - i} = e^{i\frac{\pi}{4}}$ : **angle $\dfrac{\pi}{4}$**.

Le centre est équidistant de $A$, $B$ et $D$ : c'est le centre du cercle circonscrit au triangle $ABD$. Or $EA = 1 + (\sqrt{2} - 1) = \sqrt{2}$, $EB = |1 + i| = \sqrt{2}$ et $ED = |1 - i| = \sqrt{2}$ : **le centre de $r$ est $E$**.

**3. a)** $B \neq D$ et $D \neq F$ : il existe une unique similitude directe $s$ telle que $s(B) = D$ et $s(D) = F$.

**b)** $\dfrac{DF}{BD} = \dfrac{OD}{2\,OD} = \dfrac{1}{2}$ et $\left(\overrightarrow{BD}, \overrightarrow{DF}\right) = -\dfrac{\pi}{2}$ ($\overrightarrow{DF} = \overrightarrow{OE}$ et $(\overrightarrow{OD}, \overrightarrow{OE}) = -\dfrac{\pi}{2}$). **Rapport $\dfrac{1}{2}$, angle $-\dfrac{\pi}{2}$.**

**c)** $s(B) = D$ et l'angle de $s$ est $-\dfrac{\pi}{2}$ : l'image de la droite $(BH) = (BF)$ est la droite passant par $D$ et perpendiculaire à $(BF)$, c'est-à-dire **$s\big((BH)\big) = (DH)$**. L'image de $(DH)$ est la droite passant par $s(D) = F$ et perpendiculaire à $(DH)$, donc parallèle à $(BF)$ : c'est $(BF)$, **$s\big((DH)\big) = (BH)$**.

$H$ est l'intersection de $(BH)$ et $(DH)$, donc $s(H)$ est l'intersection de $(DH)$ et $(BH)$ : $s(H) = H$. **$H$ est le centre de $s$.**

**d)** $s(z) = -\dfrac{i}{2}z + \dfrac{1}{2} + i$ (voir 4. b) : $s(O)$ a pour affixe $\dfrac{1}{2} + i$, milieu de $[DF]$ ; $s(E) = \dfrac{1}{2} + \dfrac{i}{2}$, centre du carré $OEFD$ ; $s(F) = 1 + \dfrac{i}{2}$, milieu de $[EF]$ ; $s(D) = F$. **L'image du carré $OEFD$ est le carré de sommets le milieu de $[DF]$, le centre de $OEFD$, le milieu de $[EF]$ et $F$** (carré de côté $\dfrac{OD}{2}$).

**4. a)** **$E(1 ; 0)$, $D(0 ; 1)$, $B(0 ; -1)$, $F(1 ; 1)$.**

**b)** $s(z) = mz + p$ : $s(B) = D$ donne $-im + p = i$ ; $s(D) = F$ donne $im + p = 1 + i$. Donc $2im = 1$, $m = -\dfrac{i}{2}$, et $p = i + im = \dfrac{1}{2} + i$ : **$s(z) = -\dfrac{i}{2}z + \dfrac{1}{2} + i$**.

**c)** $m = -\dfrac{i}{2} = \dfrac{1}{2}e^{-i\frac{\pi}{2}}$ : rapport $\dfrac{1}{2}$ et angle $-\dfrac{\pi}{2}$, comme en 3. b). Centre : $z_H = \dfrac{p}{1 - m} = \dfrac{\frac{1}{2} + i}{1 + \frac{i}{2}} = \dfrac{1 + 2i}{2 + i} = \dfrac{(1 + 2i)(2 - i)}{5} = \dfrac{4 + 3i}{5}$ : **$H\left(\dfrac{4}{5} ; \dfrac{3}{5}\right)$** (on vérifie que $\overrightarrow{BH} = \dfrac{4}{5}\overrightarrow{BF}$).
""", checks=[
    "close(atan(1/(sqrt(2) - 1)), 3*pi/8) and close(tan(pi/8), sqrt(2) - 1)",
    "close((-I - (1 - sqrt(2)))/((1 - sqrt(2)) - I), exp(I*pi/4))",
    "close(Abs(1 - (1 - sqrt(2))), sqrt(2)) and close(Abs(1 + I), sqrt(2)) and close(Abs(1 - I), sqrt(2)) and close(exp(I*pi/4)*(1 - sqrt(2) - 1) + 1, -I) and close(exp(I*pi/4)*(I - 1) + 1, 1 - sqrt(2))",
    "close(-I/2*(-I) + Rational(1, 2) + I, I) and close(-I/2*I + Rational(1, 2) + I, 1 + I)",
    "close(-I/2*0 + Rational(1, 2) + I, Rational(1, 2) + I) and close(-I/2*1 + Rational(1, 2) + I, (1 + I)/2) and close(-I/2*(1 + I) + Rational(1, 2) + I, 1 + I/2)",
    "close((Rational(1, 2) + I)/(1 + I/2), (4 + 3*I)/5) and close((4 + 3*I)/5 + I, Rational(4, 5)*(1 + 2*I))",
])


# ═══════════════════════════════ 2013 — session normale ═══════════════════════

_add("bac-c-2013-sn-math-ex5", r"""
**Exercice 5 (5 points)**

Dans le plan orienté, on considère le carré direct $ABCD$ de centre $O$ et de côté $a$ ($a > 0$). $I$, $J$, $K$ et $L$ sont les milieux respectifs des côtés $[AB]$, $[BC]$, $[CD]$ et $[DA]$.

**1. a)** Faire une figure illustrant les données précédentes que l'on complétera au fur et à mesure.

**b)** Montrer qu'il existe une unique rotation $r$ qui transforme $C$ en $O$ et $K$ en $I$.

**c)** Déterminer un angle et le centre de cette rotation.

**2)** Soit $f = S_{(IJ)} \circ S_{(JO)} \circ S_{(OK)}$.

**a)** Vérifier que $f = r \circ S_{(OK)}$ et déterminer $f(D)$, $f(K)$ et $f(O)$.

**b)** Préciser la nature et les éléments caractéristiques de la transformation $f$ et donner sa forme réduite.

**3. a)** Montrer qu'il existe une unique similitude directe $s_1$ qui transforme $B$ en $I$ et $L$ en $A$, puis déterminer le rapport $\lambda_1$ de $s_1$.

**b)** Soit $\alpha$ une mesure de l'angle de $s_1$. Montrer que $\cos\alpha = \dfrac{2\sqrt{5}}{5}$.

**c)** Soit $P$ le centre de $s_1$ et $E$ le symétrique de $C$ par rapport à $B$. Montrer que le point $P$ est situé sur les cercles circonscrits aux triangles $BEI$ et $BAL$. Préciser $P$ et le placer sur la figure.

**d)** Montrer que $\left(\overrightarrow{PI}, \overrightarrow{PA}\right) = \dfrac{\pi}{2} \, [2\pi]$. En déduire que les points $A$, $P$ et $E$ sont alignés.

**4)** Soit $s_2$ la similitude directe de centre $B$ qui transforme $C$ en $L$. On note $\beta$ une mesure de son angle. Soit $g = s_1 \circ s_2$.

**a)** Justifier que $g$ est une similitude directe et déterminer $g(B)$ et $g(C)$.

**b)** Montrer que $\alpha + \beta = \dfrac{\pi}{2} \, [2\pi]$. En déduire que le centre $Q$ de $g$ est situé sur deux cercles que l'on déterminera. Placer $Q$ sur la figure.

**c)** Justifier que $g(O) = P$. En déduire la construction de l'image du carré $ABCD$ par $g$.
""", r"""
On prend $\dfrac{a}{2}$ comme unité, repère orthonormé direct $\left(A ; \overrightarrow{AI}, \overrightarrow{AL}\right)$ : $z_A = 0$, $z_B = 2$, $z_C = 2 + 2i$, $z_D = 2i$, $z_O = 1 + i$, $z_I = 1$, $z_J = 2 + i$, $z_K = 1 + 2i$, $z_L = i$, et $z_E = 2z_B - z_C = 2 - 2i$.

**1. a)** Figure : carré $ABCD$, son centre $O$, les milieux $I$, $J$, $K$, $L$ ; $E$ est sous $B$, avec $B$ milieu de $[CE]$.

**b)** $CK = OI = \dfrac{a}{2}$ et $C \neq K$ ; $\overrightarrow{CK}$ et $\overrightarrow{OI}$ ne sont pas égaux : il existe une unique rotation $r$ telle que $r(C) = O$ et $r(K) = I$.

**c)** $\dfrac{z_I - z_O}{z_K - z_C} = \dfrac{-i}{-1} = i$ : **angle $\dfrac{\pi}{2}$**. En complexes, $r(z) = iz + b$ et $r(C) = O$ donne $-2 + 2i + b = 1 + i$, soit $b = 3 - i$ ; le centre a pour affixe $\dfrac{3 - i}{1 - i} = 2 + i = z_J$. (Vérification : $JC = JO = \dfrac{a}{2}$, $JK = JI$ et $\left(\overrightarrow{JC}, \overrightarrow{JO}\right) = \dfrac{\pi}{2}$.) **$r$ est la rotation de centre $J$ et d'angle $\dfrac{\pi}{2}$.**

**2. a)** $(JO)$ et $(IJ)$ passent par $J$ et l'angle de $(JO)$ à $(JI)$ vaut $\dfrac{\pi}{4}$ ($\overrightarrow{JO}$ et $\overrightarrow{JI}$ ont pour affixes $-1$ et $-1 - i$) : $S_{(IJ)} \circ S_{(JO)}$ est la rotation de centre $J$ et d'angle $2 \times \dfrac{\pi}{4} = \dfrac{\pi}{2}$, c'est-à-dire $r$. **$f = r \circ S_{(OK)}$.**

$(OK)$ est la médiatrice de $[AB]$ et de $[DC]$ : $S_{(OK)}(D) = C$, $S_{(OK)}(K) = K$, $S_{(OK)}(O) = O$. Donc **$f(D) = r(C) = O$, $f(K) = r(K) = I$, $f(O) = r(O) = B$** ($r(O) = B$ car $JO = JB$ et $\left(\overrightarrow{JO}, \overrightarrow{JB}\right) = \dfrac{\pi}{2}$).

**b)** $f$ est la composée de trois symétries orthogonales : c'est un antidéplacement. En complexes, $f(z) = -i\bar z + 3 + i$ et $f \circ f(z) = z + 2 - 2i$ : $f \circ f$ est la translation de vecteur $\overrightarrow{DB}$, qui n'est pas l'identité, donc **$f$ est une symétrie glissante**, de vecteur $\vec u = \dfrac{1}{2}\overrightarrow{DB} = \overrightarrow{DO}$.

L'axe contient les milieux de $[D\,f(D)] = [DO]$, de $[K\,f(K)] = [KI]$ (c'est $O$) et de $[O\,f(O)] = [OB]$ : c'est la droite $(BD)$. **Forme réduite : $f = t_{\overrightarrow{DO}} \circ S_{(BD)}$.**

**3. a)** $B \neq L$ et $I \neq A$ : il existe une unique similitude directe $s_1$ telle que $s_1(B) = I$ et $s_1(L) = A$. $\lambda_1 = \dfrac{IA}{BL} = \dfrac{1}{\sqrt{2^2 + 1^2}} = \dfrac{1}{\sqrt{5}}$ : **$\lambda_1 = \dfrac{\sqrt{5}}{5}$**.

**b)** $\dfrac{z_A - z_I}{z_L - z_B} = \dfrac{-1}{-2 + i} = \dfrac{2 + i}{5} = \dfrac{\sqrt{5}}{5}\left(\dfrac{2}{\sqrt{5}} + \dfrac{i}{\sqrt{5}}\right)$, donc $\cos\alpha = \dfrac{2}{\sqrt{5}}$ : **$\cos\alpha = \dfrac{2\sqrt{5}}{5}$** (et $\sin\alpha = \dfrac{\sqrt{5}}{5}$, $\tan\alpha = \dfrac{1}{2}$).

**c)** $s_1(B) = I$ donne $\left(\overrightarrow{PB}, \overrightarrow{PI}\right) = \alpha$. Dans le triangle $BEI$ : $\dfrac{z_I - z_E}{z_B - z_E} = \dfrac{-1 + 2i}{2i} = 1 + \dfrac{i}{2}$, d'argument $\alpha$ (car $\tan\alpha = \dfrac{1}{2}$, $\cos\alpha > 0$) : $\left(\overrightarrow{EB}, \overrightarrow{EI}\right) = \alpha$. Donc **$P$ est sur le cercle circonscrit à $BEI$**.

$s_1(L) = A$ donne $\left(\overrightarrow{PL}, \overrightarrow{PA}\right) = \alpha$ ; et $\dfrac{z_A - z_B}{z_L - z_B} = \dfrac{-2}{-2 + i} = \dfrac{2(2 + i)}{5}$, d'argument $\alpha$ : $\left(\overrightarrow{BL}, \overrightarrow{BA}\right) = \alpha$. Donc **$P$ est sur le cercle circonscrit à $BAL$** (le cercle de diamètre $[BL]$).

Ces deux cercles passent par $B$, et $P \neq B$ (car $s_1(B) = I \neq B$) : **$P$ est leur second point commun**. En complexes, $s_1(z) = \dfrac{2 + i}{5}(z - 2) + 1$ et $z_P = \dfrac{1 - i}{2}$ : $P$ est le centre du carré construit sur $[AI]$ à l'extérieur de $ABCD$.

**d)** $\dfrac{z_A - z_P}{z_I - z_P} = \dfrac{-\frac{1}{2} + \frac{i}{2}}{\frac{1}{2} + \frac{i}{2}} = i$ : **$\left(\overrightarrow{PI}, \overrightarrow{PA}\right) = \dfrac{\pi}{2}$**. Par ailleurs $P$ est sur le cercle circonscrit à $BEI$, donc $\left(\overrightarrow{PI}, \overrightarrow{PE}\right) = \left(\overrightarrow{BI}, \overrightarrow{BE}\right) = \dfrac{\pi}{2} \pmod \pi$ ($\overrightarrow{BI}$ et $\overrightarrow{BE}$ ont pour affixes $-1$ et $-2i$). Ainsi $\left(\overrightarrow{PA}, \overrightarrow{PE}\right) = 0 \pmod \pi$ : **$A$, $P$ et $E$ sont alignés**.

**4. a)** $g = s_1 \circ s_2$ est la composée de deux similitudes directes : **c'est une similitude directe**. $g(B) = s_1(B) = I$ et $g(C) = s_1(L) = A$ : **$g(B) = I$, $g(C) = A$**.

**b)** $\beta$ est un argument de $\dfrac{z_L - z_B}{z_C - z_B} = \dfrac{-2 + i}{2i} = \dfrac{1}{2} + i$ : $\cos\beta = \dfrac{1}{\sqrt{5}}$, $\sin\beta = \dfrac{2}{\sqrt{5}}$. Alors $\cos(\alpha + \beta) = \dfrac{2}{\sqrt{5}} \cdot \dfrac{1}{\sqrt{5}} - \dfrac{1}{\sqrt{5}} \cdot \dfrac{2}{\sqrt{5}} = 0$ et $\sin(\alpha + \beta) = \dfrac{1}{\sqrt{5}} \cdot \dfrac{1}{\sqrt{5}} + \dfrac{2}{\sqrt{5}} \cdot \dfrac{2}{\sqrt{5}} = 1$ : **$\alpha + \beta = \dfrac{\pi}{2} \, [2\pi]$**.

L'angle de $g$ est $\alpha + \beta = \dfrac{\pi}{2}$ : $\left(\overrightarrow{QB}, \overrightarrow{QI}\right) = \dfrac{\pi}{2}$ et $\left(\overrightarrow{QC}, \overrightarrow{QA}\right) = \dfrac{\pi}{2}$. **$Q$ est sur le cercle de diamètre $[BI]$ et sur le cercle de diamètre $[AC]$** (en complexes, $z_Q = \dfrac{6 - 2i}{5}$).

**c)** $s_2(O)$ : $BP = \left|\dfrac{3}{2} + \dfrac{i}{2}\right| = \dfrac{\sqrt{10}}{2} = \dfrac{\sqrt{5}}{2}BO$ et $\dfrac{z_P - z_B}{z_O - z_B} = \dfrac{-\frac{3}{2} - \frac{i}{2}}{-1 + i} = \dfrac{1}{2} + i = \dfrac{z_L - z_B}{z_C - z_B}$ : $s_2(O) = P$. Puis $s_1(P) = P$ (centre de $s_1$) : **$g(O) = P$**.

$g$ transforme le carré direct $ABCD$ de centre $O$ en un carré direct de centre $g(O) = P$, dont deux sommets sont $g(B) = I$ et $g(C) = A$ : **l'image de $ABCD$ est le carré de centre $P$ construit sur $[AI]$ à l'extérieur de $ABCD$**, avec $g(A)$ symétrique de $A$ par rapport à $P$ et $g(D)$ symétrique de $I$ par rapport à $P$.
""", checks=[
    "close((1 - (1 + I))/((1 + 2*I) - (2 + 2*I)), I) and close((3 - I)/(1 - I), 2 + I)",
    "close(-I*conjugate(2*I) + 3 + I, 1 + I) and close(-I*conjugate(1 + 2*I) + 3 + I, 1) and close(-I*conjugate(1 + I) + 3 + I, 2)",
    "close(-I*conjugate(-I*conjugate(2 + I/3) + 3 + I) + 3 + I, 2 + I/3 + 2 - 2*I)",
    "close(-1/(I - 2), (2 + I)/5) and close(cos(atan(Rational(1, 2))), 2*sqrt(5)/5) and close(((2 + I)/5)*(0 - 2) + 1, 1 - Rational(2, 5)*(2 + I) + 0*I) and close((1 - (2 + I)/5*2)/(1 - (2 + I)/5), (1 - I)/2)",
    "close(arg((-1 + 2*I)/(2*I)), atan(Rational(1, 2))) and close(arg(-2/(-2 + I)), atan(Rational(1, 2)))",
    "close((0 - (1 - I)/2)/(1 - (1 - I)/2), I) and close(im((2 - 2*I)/((1 - I)/2)), 0)",
    "close(atan(Rational(1, 2)) + atan(2), pi/2) and close(((-2 + I)/(2*I)), Rational(1, 2) + I)",
    "close(2 + (Rational(1, 2) + I)*((1 + I) - 2), (1 - I)/2) and close((2 + I)/5*((1 - I)/2 - 2) + 1, (1 - I)/2)",
])


# ═══════════════════════════════ 2014 — session complémentaire ════════════════

_add("bac-c-2014-sc-math-ex4", r"""
**Exercice 4 (5 points)**

Dans le plan orienté, on considère un triangle $ABC$ équilatéral direct de centre $O$ et de côté $a$ ($a > 0$). Soient $I$, $J$ et $K$ les milieux respectifs des segments $[BC]$, $[CA]$ et $[AB]$. L'objectif de cet exercice est l'étude de quelques propriétés de la configuration précédente.

**1. a)** Faire une figure illustrant les données précédentes que l'on complétera au fur et à mesure (on pourra prendre la droite $(AB)$ horizontale).

**b)** Montrer qu'il existe une unique rotation $r_1$ qui transforme $A$ en $B$ et $C$ en $A$.

**c)** Déterminer un angle de $r_1$ et préciser son centre.

**d)** On considère la rotation $r_2$ de centre $A$ et d'angle $\dfrac{\pi}{3}$. Déterminer $r_1 \circ r_2(B)$ et caractériser $r_1 \circ r_2$.

**2)** On considère les points $D$ et $E$ symétriques respectifs de $I$ et $J$ par rapport à $K$.

**a)** Montrer qu'il existe un unique antidéplacement $g$ qui transforme $A$ en $K$ et $J$ en $E$.

**b)** Justifier que $g$ est une symétrie glissante. Déterminer $g(D)$ et donner la forme réduite de $g$.

**4. a)** Montrer qu'il existe une unique similitude directe $s_1$ qui transforme $B$ en $I$ et $C$ en $J$.

**b)** Déterminer le rapport et un angle de $s_1$. Justifier que $O$ est le centre de $s_1$.

**5)** On considère les points $M \in [BC]$, $N \in [CA]$, $P \in [AB]$ tels que $BM = CN = AP = x$, $x \in [0, a]$.

**a)** Montrer que le triangle $MNP$ est équilatéral et de centre $O$.

**b)** Soit $H$ le milieu de $[MN]$. Déterminer le lieu géométrique de $H$ lorsque $M$ décrit $[BC]$.

**c)** À partir d'une position donnée de $M$ sur $[BC]$, montrer qu'il existe une unique similitude directe $s_2$ qui transforme $(A, B, C)$ en $(P, M, N)$. Préciser son centre.

**d)** Préciser la position de $M$ sur $[BC]$ pour laquelle le quotient $\lambda = \dfrac{OM}{OB}$ est minimal. En déduire la position de $M$ sur $[BC]$ pour laquelle l'aire du triangle $MNP$ est minimale.
""", r"""
*Le sujet numérote ses parties 1, 2, 4 et 5 (aucune partie numérotée 3) ; on garde sa numérotation.*

On prend $a$ comme unité, repère orthonormé direct d'origine $A$ d'axe $(AB)$, $w = e^{i\frac{\pi}{3}}$ : $z_A = 0$, $z_B = 1$, $z_C = w$, $z_O = \dfrac{1}{2} + i\dfrac{\sqrt{3}}{6}$, $z_I = \dfrac{3}{4} + i\dfrac{\sqrt{3}}{4}$, $z_J = \dfrac{1}{4} + i\dfrac{\sqrt{3}}{4}$, $z_K = \dfrac{1}{2}$, $z_D = 2z_K - z_I = \dfrac{1}{4} - i\dfrac{\sqrt{3}}{4}$, $z_E = 2z_K - z_J = \dfrac{3}{4} - i\dfrac{\sqrt{3}}{4}$ ($D$ et $E$ sont les symétriques de $J$ et $I$ par rapport à $(AB)$).

**1. a)** Figure : triangle équilatéral $ABC$, son centre $O$, les milieux $I$, $J$, $K$, et sous $(AB)$ les points $D$ et $E$.

**b)** $AC = BA$ et $A \neq C$ ; $\overrightarrow{CA}$ et $\overrightarrow{AB}$ ne sont pas égaux : il existe une unique rotation $r_1$ telle que $r_1(A) = B$ et $r_1(C) = A$.

**c)** $\dfrac{z_A - z_B}{z_C - z_A} = -\dfrac{1}{w} = e^{i\frac{2\pi}{3}}$ : **angle $\dfrac{2\pi}{3}$**. $OA = OB = OC$ et $\left(\overrightarrow{OA}, \overrightarrow{OB}\right) = \dfrac{2\pi}{3}$ : **le centre de $r_1$ est $O$**.

**d)** $r_2(B) = C$ ($ABC$ équilatéral direct), donc $r_1 \circ r_2(B) = r_1(C) = A$. $r_1 \circ r_2$ est un déplacement d'angle $\dfrac{2\pi}{3} + \dfrac{\pi}{3} = \pi$ : c'est une symétrie centrale, qui échange $B$ et $A$. **$r_1 \circ r_2$ est la symétrie de centre $K$.**

**2. a)** $AJ = \dfrac{a}{2}$ et $KE = KJ = \dfrac{a}{2}$ : $AJ = KE$, avec $A \neq J$. Il existe un unique antidéplacement $g$ tel que $g(A) = K$ et $g(J) = E$.

**b)** $g(z) = \alpha\bar z + \beta$ : $g(A) = K$ donne $\beta = \dfrac{1}{2}$ ; $g(J) = E$ donne $\alpha\left(\dfrac{1}{4} - i\dfrac{\sqrt{3}}{4}\right) + \dfrac{1}{2} = \dfrac{3}{4} - i\dfrac{\sqrt{3}}{4}$, donc $\alpha = 1$ : $g(z) = \bar z + \dfrac{1}{2}$.

Points fixes : $x - iy + \dfrac{1}{2} = x + iy$ donne, en parties réelles, $x + \dfrac{1}{2} = x$ : impossible. $g$ est un antidéplacement sans point fixe : **$g$ est une symétrie glissante**.

$g(D) = \dfrac{1}{4} + i\dfrac{\sqrt{3}}{4} + \dfrac{1}{2} = z_I$ : **$g(D) = I$**. $z \mapsto \bar z$ est la symétrie d'axe $(AB)$ et $\dfrac{1}{2}$ est l'affixe de $\overrightarrow{AK}$, qui dirige $(AB)$. **Forme réduite : $g = t_{\overrightarrow{AK}} \circ s_{(AB)}$.**

**4. a)** $B \neq C$ et $I \neq J$ : il existe une unique similitude directe $s_1$ telle que $s_1(B) = I$ et $s_1(C) = J$.

**b)** $\dfrac{z_J - z_I}{z_C - z_B} = \dfrac{-\frac{1}{2}}{-\frac{1}{2} + i\frac{\sqrt{3}}{2}} = \dfrac{1}{4} + i\dfrac{\sqrt{3}}{4} = \dfrac{1}{2}e^{i\frac{\pi}{3}}$ : **rapport $\dfrac{1}{2}$, angle $\dfrac{\pi}{3}$** ; $s_1(z) = \dfrac{w}{2}(z - 1) + z_I$.

$s_1(A) = -\dfrac{w}{2} + z_I = \dfrac{1}{2} = z_K$ : $s_1$ transforme le triangle équilatéral $ABC$ en le triangle $KIJ$. Une similitude conserve les centres de gravité : $s_1(O)$ est le centre de $KIJ$, qui est $O$ (le triangle des milieux a le même centre de gravité). **$s_1(O) = O$ : $O$ est le centre de $s_1$.**

**5. a)** $r_1$ (centre $O$, angle $\dfrac{2\pi}{3}$) transforme $A$, $B$, $C$ en $B$, $C$, $A$, donc le segment $[AB]$ en $[BC]$, $[BC]$ en $[CA]$ et $[CA]$ en $[AB]$, en conservant les longueurs. $P \in [AB]$ avec $AP = x$ a pour image le point de $[BC]$ tel que $B\,r_1(P) = x$, c'est-à-dire $M$ ; de même $r_1(M) = N$ et $r_1(N) = P$. Donc $OP = OM = ON$ et $\left(\overrightarrow{OP}, \overrightarrow{OM}\right) = \left(\overrightarrow{OM}, \overrightarrow{ON}\right) = \dfrac{2\pi}{3}$ : **$MNP$ est équilatéral de centre $O$** (pour $x \in [0, a]$).

**b)** Dans le triangle équilatéral $MNP$ de centre $O$, le milieu $H$ de $[MN]$ vérifie $\overrightarrow{OH} = -\dfrac{1}{2}\overrightarrow{OP}$ : $H$ est l'image de $P$ par l'homothétie $h$ de centre $O$ et de rapport $-\dfrac{1}{2}$. Quand $M$ décrit $[BC]$, $x$ décrit $[0, a]$ et $P$ décrit $[AB]$ ; or $h(A) = I$ et $h(B) = J$. **Le lieu de $H$ est le segment $[IJ]$.**

**c)** $A \neq B$ et $P \neq M$ (pour tout $x$, $PM > 0$) : il existe une unique similitude directe $s_2$ telle que $s_2(A) = P$ et $s_2(B) = M$. Elle transforme le triangle équilatéral direct $ABC$ en un triangle équilatéral direct construit sur $[PM]$, c'est-à-dire $PMN$ ($MNP$ a la même orientation, puisque $M = r_1(P)$ et $N = r_1(M)$) : $s_2(C) = N$. **$s_2$ transforme $(A, B, C)$ en $(P, M, N)$.**

$s_2$ envoie le centre $O$ de $ABC$ sur le centre de $PMN$, qui est $O$ : **$O$ est le centre de $s_2$** (pour $x = 0$, $s_2$ est l'identité et tout point est fixe).

**d)** $s_2$ a pour centre $O$ et envoie $B$ sur $M$ : son rapport est $\lambda = \dfrac{OM}{OB}$. $OB$ est fixe et $M$ décrit $[BC]$ : $OM$ est minimal quand $M$ est le projeté orthogonal de $O$ sur $(BC)$, c'est-à-dire **$M = I$** ($x = \dfrac{a}{2}$), et alors $\lambda = \dfrac{OI}{OB} = \dfrac{1}{2}$.

L'aire de $MNP$ vaut $\lambda^2$ fois l'aire de $ABC$ : elle est minimale pour **$M = I$**, le triangle $MNP$ étant alors $IJK$, d'aire $\dfrac{1}{4}$ de celle de $ABC$, soit $\dfrac{\sqrt{3}}{16}a^2$.
""", checks=[
    "close((0 - 1)/(exp(I*pi/3) - 0), exp(2*I*pi/3)) and close((1 - exp(2*I*pi/3)*0)/(1 - exp(2*I*pi/3)), Rational(1, 2) + sqrt(3)*I/6)",
    "close(exp(I*pi/3)*exp(I*pi/3), exp(2*I*pi/3)) and close(exp(2*I*pi/3)*(exp(I*pi/3) - (Rational(1, 2) + sqrt(3)*I/6)) + Rational(1, 2) + sqrt(3)*I/6, 0)",
    "close(conjugate(Rational(1, 4) + sqrt(3)*I/4) + Rational(1, 2), Rational(3, 4) - sqrt(3)*I/4) and close(conjugate(Rational(1, 4) - sqrt(3)*I/4) + Rational(1, 2), Rational(3, 4) + sqrt(3)*I/4)",
    "close((Rational(1, 4) + sqrt(3)*I/4 - (Rational(3, 4) + sqrt(3)*I/4))/(exp(I*pi/3) - 1), exp(I*pi/3)/2) and close(exp(I*pi/3)/2*(-1) + Rational(3, 4) + sqrt(3)*I/4, Rational(1, 2)) and close(exp(I*pi/3)/2*(Rational(1, 2) + sqrt(3)*I/6 - 1) + Rational(3, 4) + sqrt(3)*I/4, Rational(1, 2) + sqrt(3)*I/6)",
    "close(Rational(1, 2) + sqrt(3)*I/6 + exp(2*I*pi/3)*(Rational(3, 10) - Rational(1, 2) - sqrt(3)*I/6), 1 + Rational(3, 10)*(exp(I*pi/3) - 1)) and close((1 + Rational(3, 10)*(exp(I*pi/3) - 1) + exp(I*pi/3)*Rational(7, 10))/2, Rational(1, 2) + sqrt(3)*I/6 - (Rational(3, 10) - Rational(1, 2) - sqrt(3)*I/6)/2)",
    "close(Abs(Rational(3, 4) + sqrt(3)*I/4 - (Rational(1, 2) + sqrt(3)*I/6))/Abs(1 - (Rational(1, 2) + sqrt(3)*I/6)), Rational(1, 2)) and close(sqrt(3)/4/4, sqrt(3)/16)",
])


# ═══════════════════════════════ 2014 — session normale ═══════════════════════

_add("bac-c-2014-sn-math-ex4", r"""
**Exercice 4 (6 points)** (Les deux parties de l'exercice peuvent être traitées indépendamment.)

**Partie A**

Dans le plan orienté, on considère un carré direct $ABCD$ de centre $O$ et de côté $a$ ($a > 0$). Soient $K$ et $L$ les milieux respectifs des segments $[CD]$ et $[DA]$.

**1)** Faire une figure illustrant les données précédentes.

**2)** Montrer qu'il existe une unique rotation $r$ qui transforme $A$ en $B$ et $K$ en $L$. Préciser le centre et un angle de $r$.

**3. a)** Prouver qu'il existe une unique similitude directe $f_1$ qui transforme $D$ en $L$ et $B$ en $O$. Déterminer le rapport et un angle de $f_1$.

**b)** Soit $P$ le centre de la similitude $f_1$. Vérifier que le point $P$ est commun aux cercles de diamètres $[AB]$ et $[OD]$, puis le préciser. Vérifier que $P$ est aussi le point d'intersection des deux droites $(BL)$ et $(AK)$.

**4. a)** Soit $f_2$ la similitude directe qui transforme $B$ en $D$ et $O$ en $L$. Préciser son angle et son rapport.

**b)** Montrer que le centre de la similitude $f_2$ est le point $P$, même centre que $f_1$.

**5. a)** Soit $h = f_1 \circ f_2$. Montrer que $h$ est une homothétie dont on précisera le centre et le rapport. En déduire deux réels $\beta$ et $\gamma$ tels que $P = \mathrm{bar}\{(B, \beta) ; (L, \gamma)\}$.

**b)** Déterminer deux réels $\alpha$ et $\lambda$ tels que $P = \mathrm{bar}\{(A, \alpha) ; (K, \lambda)\}$.

**Partie B**

On se place maintenant dans l'espace et on construit sur le carré précédent un cube $ABCDEFGH$ (les arêtes verticales sont $[AE]$, $[BF]$, $[CG]$ et $[DH]$). On note $s_1$ la réflexion de plan $(ABCD)$, $s_2$ la réflexion de plan $(AEHD)$, $s_3$ la réflexion de plan $(ABFE)$ et $s_4$ la réflexion de plan $(DCGH)$. Soit $f = s_1 \circ s_2 \circ s_3 \circ s_4$, $r = s_1 \circ s_2$ et $t = s_3 \circ s_4$. On ne demande pas de reproduire la figure.

**1)** Montrer que $r$ est un demi-tour dont on précisera l'axe.

**2)** Montrer que $t$ est une translation dont on précisera le vecteur.

**3)** Reconnaître et caractériser $f$.
""", r"""
**Partie A**

On utilise le repère orthonormé direct d'origine $A$ tel que $z_B = a$ et $z_D = ia$ : $z_C = a + ia$, $z_O = \dfrac{a}{2}(1 + i)$, $z_K = \dfrac{a}{2} + ia$, $z_L = \dfrac{ia}{2}$.

**1)** Figure : le carré $ABCD$, son centre $O$, les milieux $K$ de $[CD]$ et $L$ de $[DA]$, puis le point $P$ et les droites $(BL)$ et $(AK)$.

**2)** $AK = BL = \dfrac{a\sqrt{5}}{2}$ (triangles rectangles $ADK$ et $BAL$ de côtés $a$ et $\dfrac{a}{2}$) et $A \neq K$ : il existe un unique déplacement $r$ tel que $r(A) = B$ et $r(K) = L$. Son écriture est $z' = qz + b$ avec
$$q = \dfrac{z_L - z_B}{z_K - z_A} = \dfrac{\frac{i}{2} - 1}{\frac{1}{2} + i} = \dfrac{i - 2}{1 + 2i} = \dfrac{(i - 2)(1 - 2i)}{5} = i.$$
$q = i \neq 1$ : ce déplacement est une rotation, d'angle $\dfrac{\pi}{2}$. De $r(A) = B$ on tire $b = a$ : $z' = iz + a$. Son centre vérifie $z = iz + a$, soit $z = \dfrac{a}{1 - i} = \dfrac{a}{2}(1 + i) = z_O$. **$r$ est la rotation de centre $O$ et d'angle $\dfrac{\pi}{2}$.**

**3. a)** $D \neq B$ et $L \neq O$ : il existe une unique similitude directe $f_1$ telle que $f_1(D) = L$ et $f_1(B) = O$. Son écriture est $z' = q_1 z + b_1$ avec
$$q_1 = \dfrac{z_O - z_L}{z_B - z_D} = \dfrac{\frac{a}{2}}{a(1 - i)} = \dfrac{1}{2(1 - i)} = \dfrac{1 + i}{4} = \dfrac{\sqrt{2}}{4}e^{i\frac{\pi}{4}}.$$
**Rapport $\dfrac{\sqrt{2}}{4}$, angle $\dfrac{\pi}{4}$.** De $f_1(B) = O$ : $b_1 = z_O - q_1 a = \dfrac{a}{4}(1 + i)$, donc $f_1(z) = \dfrac{1 + i}{4}z + \dfrac{a}{4}(1 + i)$.

**b)** Le centre $P$ vérifie $z = \dfrac{1 + i}{4}z + \dfrac{a(1 + i)}{4}$, soit $z\,\dfrac{3 - i}{4} = \dfrac{a(1 + i)}{4}$ :
$$z_P = \dfrac{a(1 + i)}{3 - i} = \dfrac{a(1 + i)(3 + i)}{10} = \dfrac{a(1 + 2i)}{5}.$$

*Cercle de diamètre $[AB]$* : centre d'affixe $\dfrac{a}{2}$, rayon $\dfrac{a}{2}$. $z_P - \dfrac{a}{2} = \dfrac{a(-3 + 4i)}{10}$, de module $\dfrac{5a}{10} = \dfrac{a}{2}$ : $P$ est sur ce cercle.

*Cercle de diamètre $[OD]$* : centre d'affixe $\dfrac{z_O + z_D}{2} = \dfrac{a}{4} + \dfrac{3ia}{4}$, rayon $\dfrac{OD}{2} = \dfrac{a\sqrt{2}}{4}$. $z_P - \dfrac{a}{4} - \dfrac{3ia}{4} = \dfrac{a(-1 - 7i)}{20}$, de module $\dfrac{a\sqrt{50}}{20} = \dfrac{a\sqrt{2}}{4}$ : $P$ est sur ce cercle.

**Le centre de $f_1$ est le point $P$ d'affixe $\dfrac{a}{5}(1 + 2i)$.** Les deux cercles passent aussi par $O$ (car $OA \perp OB$) : ils se coupent en $O$ et en $P$, et $P$ est leur point commun autre que $O$.

*Droites $(BL)$ et $(AK)$* : $z_B + \dfrac{4}{5}(z_L - z_B) = \dfrac{a}{5} + \dfrac{2ia}{5} = z_P$, donc $P \in (BL)$ ; $\dfrac{2}{5}z_K = \dfrac{a}{5} + \dfrac{2ia}{5} = z_P$, donc $P \in (AK)$. Les droites $(BL)$ et $(AK)$ ne sont pas parallèles ($r$ les fait se correspondre avec un angle $\dfrac{\pi}{2}$ : elles sont même perpendiculaires), **$P$ est leur point d'intersection**.

**4. a)** $f_2(z) = q_2 z + b_2$ avec
$$q_2 = \dfrac{z_L - z_D}{z_O - z_B} = \dfrac{-\frac{ia}{2}}{\frac{a}{2}(-1 + i)} = \dfrac{-i}{-1 + i} = \dfrac{-i(-1 - i)}{2} = \dfrac{-1 + i}{2} = \dfrac{\sqrt{2}}{2}e^{i\frac{3\pi}{4}}.$$
**Rapport $\dfrac{\sqrt{2}}{2}$, angle $\dfrac{3\pi}{4}$.** De $f_2(B) = D$ : $b_2 = ia - \dfrac{-1 + i}{2}a = \dfrac{a}{2}(1 + i)$.

**b)** $f_2(z_P) = \dfrac{-1 + i}{2} \cdot \dfrac{a(1 + 2i)}{5} + \dfrac{a(1 + i)}{2} = \dfrac{a(-3 - i)}{10} + \dfrac{a(5 + 5i)}{10} = \dfrac{a(2 + 4i)}{10} = z_P$. $f_2$ n'est pas une translation ($q_2 \neq 1$), elle a un seul point fixe : **le centre de $f_2$ est $P$**, comme celui de $f_1$.

**5. a)** $h = f_1 \circ f_2$ est une similitude directe de rapport $\dfrac{\sqrt{2}}{4} \times \dfrac{\sqrt{2}}{2} = \dfrac{1}{4}$ et d'angle $\dfrac{\pi}{4} + \dfrac{3\pi}{4} = \pi$ ; $q_1 q_2 = \dfrac{(1 + i)(-1 + i)}{8} = -\dfrac{1}{4}$. Elle fixe $P$ ($f_2(P) = P$ puis $f_1(P) = P$). **$h$ est l'homothétie de centre $P$ et de rapport $-\dfrac{1}{4}$.**

$h(B) = f_1(f_2(B)) = f_1(D) = L$, donc $\overrightarrow{PL} = -\dfrac{1}{4}\overrightarrow{PB}$, c'est-à-dire $\overrightarrow{PB} + 4\overrightarrow{PL} = \vec{0}$ : **$P = \mathrm{bar}\{(B, 1) ; (L, 4)\}$**, soit $\beta = 1$ et $\gamma = 4$ (ou tout couple proportionnel, de somme non nulle).

**b)** D'après 3. b), $z_P = \dfrac{2}{5}z_K$, c'est-à-dire $\overrightarrow{AP} = \dfrac{2}{5}\overrightarrow{AK}$. Alors $3\overrightarrow{PA} + 2\overrightarrow{PK} = -3\overrightarrow{AP} + 2\left(\overrightarrow{AK} - \overrightarrow{AP}\right) = 2\overrightarrow{AK} - 5\overrightarrow{AP} = \vec{0}$ : **$P = \mathrm{bar}\{(A, 3) ; (K, 2)\}$**, soit $\alpha = 3$ et $\lambda = 2$ (ou tout couple proportionnel).

**Partie B**

Repère orthonormé $\left(A ; \dfrac{1}{a}\overrightarrow{AB}, \dfrac{1}{a}\overrightarrow{AD}, \dfrac{1}{a}\overrightarrow{AE}\right)$ : $(ABCD)$ a pour équation $z = 0$, $(AEHD)$ : $x = 0$, $(ABFE)$ : $y = 0$, $(DCGH)$ : $y = a$.

**1)** Les plans $(ABCD)$ et $(AEHD)$ sont perpendiculaires et se coupent suivant la droite $(AD)$. La composée de deux réflexions de plans perpendiculaires est le demi-tour d'axe leur droite d'intersection. En coordonnées : $s_2 : (x, y, z) \mapsto (-x, y, z)$ et $s_1 : (x, y, z) \mapsto (x, y, -z)$, donc $r : (x, y, z) \mapsto (-x, y, -z)$, qui fixe exactement les points de l'axe $(Oy) = (AD)$. **$r$ est le demi-tour d'axe $(AD)$.**

**2)** Les plans $(DCGH)$ et $(ABFE)$ sont parallèles, à la distance $a$ l'un de l'autre. $s_4 : (x, y, z) \mapsto (x, 2a - y, z)$ et $s_3 : (x, y, z) \mapsto (x, -y, z)$, donc $t = s_3 \circ s_4 : (x, y, z) \mapsto (x, y - 2a, z)$. **$t$ est la translation de vecteur $2\overrightarrow{DA}$** (car $\overrightarrow{DA}$ a pour coordonnées $(0, -a, 0)$).

**3)** $f = (s_1 \circ s_2) \circ (s_3 \circ s_4) = r \circ t : (x, y, z) \mapsto (-x, y - 2a, -z)$. Le vecteur $2\overrightarrow{DA}$ de la translation dirige l'axe $(AD)$ du demi-tour : $f$ est la composée d'une rotation d'axe $(AD)$, d'angle $\pi$, et d'une translation de vecteur non nul parallèle à cet axe (et $r \circ t = t \circ r$). $f$ n'a aucun point fixe ($y - 2a = y$ est impossible). **$f$ est le vissage d'axe $(AD)$, d'angle $\pi$ et de vecteur $2\overrightarrow{DA}$.**
""", checks=[
    "close((I/2 - 1)/(Rational(1, 2) + I), I) and close(1/(1 - I), (1 + I)/2) and close(Abs(Rational(1, 2) + I), Abs(I/2 - 1))",
    "close((Rational(1, 2) + I/2 - I/2)/(1 - I), (1 + I)/4) and close(Abs((1 + I)/4), sqrt(2)/4) and close(arg((1 + I)/4), pi/4) and close((1 + I)/4*1 + (1 + I)/4, (1 + I)/2) and close((1 + I)/4*I + (1 + I)/4, I/2)",
    "close((1 + I)/(3 - I), (1 + 2*I)/5) and close(Abs((1 + 2*I)/5 - Rational(1, 2)), Rational(1, 2)) and close(Abs((1 + 2*I)/5 - Rational(1, 4) - 3*I/4), sqrt(2)/4)",
    "close(1 + Rational(4, 5)*(I/2 - 1), (1 + 2*I)/5) and close(Rational(2, 5)*(Rational(1, 2) + I), (1 + 2*I)/5)",
    "close((-I/2)/((-1 + I)/2), (-1 + I)/2) and close(Abs((-1 + I)/2), sqrt(2)/2) and close(arg((-1 + I)/2), 3*pi/4) and close((-1 + I)/2*1 + (1 + I)/2, I) and close((-1 + I)/2*(1 + I)/2 + (1 + I)/2, I/2) and close((-1 + I)/2*(1 + 2*I)/5 + (1 + I)/2, (1 + 2*I)/5)",
    "close((1 + I)/4*(-1 + I)/2, -Rational(1, 4)) and close(I/2 - (1 + 2*I)/5, -Rational(1, 4)*(1 - (1 + 2*I)/5)) and close(3*(0 - (1 + 2*I)/5) + 2*(Rational(1, 2) + I - (1 + 2*I)/5), 0)",
])

# Corrigés rédigés « copie de bac » (content/corriges_copie/, voir _copie.py).
from _copie import appliquer as _copie  # noqa: E402

_copie(CORRECTIONS)
