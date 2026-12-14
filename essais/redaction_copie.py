"""
Essai de rédaction « copie de bac » sur 10 corrigés des annales.

Ces corrigés ne remplacent rien : ils servent à comparer avec les corrigés
actuels (content/) avant de décider d'étendre la rédaction aux autres.
Mêmes résultats que les corrigés actuels ; seule la rédaction change :
  1. ce qu'on cherche et la méthode ;
  2. les hypothèses, et le théorème cité avec son énoncé la première fois ;
  3. le calcul, une étape par ligne ;
  4. des phrases de liaison (or, donc, d'où) ;
  5. une phrase de conclusion qui répond à la question.

Vérification : python essais/verifier_essai.py
"""

REDACTION: dict[str, str] = {}


def _r(eid: str, texte: str) -> None:
    REDACTION[eid] = texte.strip() + "\n"


# ─── Bac C 2013, session normale, exercice 1 (arithmétique) ──────────────
_r("bac-c-2013-sn-math-ex1", r"""
**1. a)** On applique l'algorithme d'Euclide à $25$ et $9$ :

$$25 = 2 \times 9 + 7, \qquad 9 = 1 \times 7 + 2, \qquad 7 = 3 \times 2 + 1.$$

Le dernier reste non nul est $1$, donc $\mathrm{PGCD}(25 ; 9) = 1$ : les entiers $25$ et $9$ sont premiers entre eux. On remonte les divisions pour écrire $1$ à l'aide de $25$ et de $9$ :

$$\begin{aligned}
1 &= 7 - 3 \times 2 \\
&= 7 - 3\,(9 - 7) = 4 \times 7 - 3 \times 9 \\
&= 4\,(25 - 2 \times 9) - 3 \times 9 = 4 \times 25 - 11 \times 9.
\end{aligned}$$

Donc $u = 4$ et $v = -11$ conviennent : $25 \times 4 + 9 \times (-11) = 1$.

En multipliant cette égalité par $5$, on obtient $25 \times 20 + 9 \times (-55) = 5$, c'est-à-dire $25 \times 20 - 9 \times 55 = 5$.

Conclusion : le couple $(x_0 ; y_0) = (20 ; 55)$ est une solution particulière de $(E)$.

**b)** Soit $(x ; y)$ une solution de $(E)$. On a $25x - 9y = 5$ et $25 \times 20 - 9 \times 55 = 5$. Par différence membre à membre :

$$25\,(x - 20) - 9\,(y - 55) = 0, \quad \text{soit} \quad 25\,(x - 20) = 9\,(y - 55).$$

Ainsi $9$ divise $25\,(x - 20)$. Or $9$ et $25$ sont premiers entre eux (question 1. a)). D'après le **théorème de Gauss** (si $a$ divise $bc$ et si $a$ est premier avec $b$, alors $a$ divise $c$), $9$ divise $x - 20$ : il existe $k \in \mathbb{Z}$ tel que $x = 20 + 9k$.

En reportant dans l'égalité : $25 \times 9k = 9\,(y - 55)$, donc $y - 55 = 25k$, soit $y = 55 + 25k$.

Réciproquement, pour tout $k \in \mathbb{Z}$ :

$$25\,(20 + 9k) - 9\,(55 + 25k) = 500 + 225k - 495 - 225k = 5,$$

donc le couple $(20 + 9k ; 55 + 25k)$ est bien solution de $(E)$.

Conclusion : l'ensemble des solutions de $(E)$ est

$$\mathcal{S} = \{(20 + 9k\ ;\ 55 + 25k),\ k \in \mathbb{Z}\}.$$

**2. a)** Par définition, $d$ divise $x$ et $d$ divise $y$. Il divise donc toute combinaison à coefficients entiers de $x$ et $y$, en particulier $25x - 9y = 5$. Les diviseurs positifs de $5$ sont $1$ et $5$.

Les deux valeurs sont atteintes : pour $k = 0$, le couple $(20 ; 55)$ donne $d = 5$ ; pour $k = 1$, le couple $(29 ; 80)$ donne $d = 1$.

Conclusion : $d \in \{1 ; 5\}$.

**b)** D'après la question précédente, $x$ et $y$ sont premiers entre eux si et seulement si $d \neq 5$, c'est-à-dire si et seulement si $5$ ne divise pas à la fois $x$ et $y$.

Or $y = 55 + 25k = 5\,(11 + 5k)$ est toujours un multiple de $5$. Donc $d = 5$ si et seulement si $5$ divise $x = 20 + 9k$.

Comme $5$ divise $20$, $5$ divise $x$ si et seulement si $5$ divise $9k$. Puisque $5$ est premier avec $9$, le théorème de Gauss donne : $5$ divise $9k$ si et seulement si $5$ divise $k$.

Conclusion : $x$ et $y$ sont premiers entre eux si et seulement si $k$ n'est pas un multiple de $5$. Les solutions cherchées sont les couples $(20 + 9k ; 55 + 25k)$ avec $k \in \mathbb{Z}$ et $k \not\equiv 0 \pmod{5}$.

**c)** Raisonnons par l'absurde : supposons qu'il existe $(x ; y) \in \mathbb{Z}^2$ tel que $25x^2 - 9y^2 = 5$.

Alors $9y^2 = 25x^2 - 5 = 5\,(5x^2 - 1)$, donc $5$ divise $9y^2$. Comme $5$ est premier avec $9$, le théorème de Gauss donne que $5$ divise $y^2$ ; et comme $5$ est un nombre premier, $5$ divise $y$. On écrit $y = 5y'$ avec $y' \in \mathbb{Z}$.

L'équation devient $25x^2 - 225y'^2 = 5$, soit, après division par $5$ :

$$5x^2 - 45y'^2 = 1, \quad \text{c'est-à-dire} \quad 5\,(x^2 - 9y'^2) = 1.$$

Le membre de gauche est un multiple de $5$, alors que $1$ n'en est pas un : c'est impossible.

Conclusion : il n'existe aucun couple $(x ; y)$ d'entiers relatifs tel que $(x^2 ; y^2)$ soit solution de $(E)$.
""")


# ─── Bac D 2015, session normale, exercice 1 (probabilités, QCM) ─────────
_r("bac-d-2015-sn-math-ex1", r"""
| Question | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Réponse | B | A | B | A | C | B |

Aucune justification n'est demandée le jour de l'examen ; on la donne ici pour comprendre chaque réponse.

Données de l'énoncé : $p(A) = 0{,}06$, $p(B) = 0{,}05$ et $p(A \cap B) = 0{,}02$.

**1)** « $6\,\%$ des montres présentent le défaut **a** » se traduit par $p(A) = \dfrac{6}{100} = 0{,}06$. Une probabilité est toujours comprise entre $0$ et $1$, ce qui exclut aussi $6$.

Conclusion : $p(A) = 0{,}06$. **Réponse B.**

**2)** Une montre n'a aucun des deux défauts lorsqu'elle n'a ni le défaut **a**, ni le défaut **b** : $C = \overline{A \cup B}$.

On rappelle la formule $p(A \cup B) = p(A) + p(B) - p(A \cap B)$ :

$$p(A \cup B) = 0{,}06 + 0{,}05 - 0{,}02 = 0{,}09.$$

Par passage à l'évènement contraire :

$$p(C) = 1 - p(A \cup B) = 1 - 0{,}09 = 0{,}91.$$

Conclusion : $p(C) = 0{,}91$. **Réponse A.**

**3)** Une montre qui a au moins un défaut en a soit un seul, soit les deux. Les évènements $D$ et $A \cap B$ sont incompatibles et leur réunion est $A \cup B$, donc $p(A \cup B) = p(D) + p(A \cap B)$, d'où :

$$p(D) = p(A \cup B) - p(A \cap B) = 0{,}09 - 0{,}02 = 0{,}07.$$

Conclusion : $p(D) = 0{,}07$. **Réponse B.**

**4)** Par définition de la probabilité conditionnelle, avec $p(B) \neq 0$ :

$$p_B(A) = \dfrac{p(A \cap B)}{p(B)} = \dfrac{0{,}02}{0{,}05} = 0{,}4.$$

Conclusion : $p_B(A) = 0{,}4$. **Réponse A.**

**5)** On a $p_{\overline{A}}(B) = \dfrac{p(\overline{A} \cap B)}{p(\overline{A})}$.

- Les évènements $A \cap B$ et $\overline{A} \cap B$ sont incompatibles et ont pour réunion $B$, donc $p(\overline{A} \cap B) = p(B) - p(A \cap B) = 0{,}05 - 0{,}02 = 0{,}03$.
- Par l'évènement contraire, $p(\overline{A}) = 1 - 0{,}06 = 0{,}94$.

Donc

$$p_{\overline{A}}(B) = \dfrac{0{,}03}{0{,}94} = \dfrac{3}{94}.$$

Conclusion : $p_{\overline{A}}(B) = \dfrac{3}{94}$. **Réponse C.**

**6)** On a $p_D(A) = \dfrac{p(A \cap D)}{p(D)}$. Une montre réalise $A \cap D$ lorsqu'elle a le défaut **a** et un seul défaut, c'est-à-dire le défaut **a** mais pas le défaut **b** : $A \cap D = A \cap \overline{B}$. Comme pour la question 5 :

$$p(A \cap D) = p(A) - p(A \cap B) = 0{,}06 - 0{,}02 = 0{,}04.$$

D'où, avec $p(D) = 0{,}07$ (question 3) :

$$p_D(A) = \dfrac{0{,}04}{0{,}07} = \dfrac{4}{7}.$$

Conclusion : $p_D(A) = \dfrac{4}{7}$. **Réponse B.**
""")


# ─── Bac D 2010, session normale, exercice 3 (suites) ────────────────────
_r("bac-d-2010-sn-math-ex3", r"""
**1. a)** On remplace $n$ par $1$, $2$ et $3$ dans $U_n = \dfrac{n^2 + n + 1}{n(n + 1)}$ :

$$U_1 = \dfrac{1 + 1 + 1}{1 \times 2} = \dfrac{3}{2}, \qquad U_2 = \dfrac{4 + 2 + 1}{2 \times 3} = \dfrac{7}{6}, \qquad U_3 = \dfrac{9 + 3 + 1}{3 \times 4} = \dfrac{13}{12}.$$

**b)** *La suite n'est pas arithmétique.* Si elle l'était, la différence entre deux termes consécutifs serait constante. Or

$$U_2 - U_1 = \dfrac{7}{6} - \dfrac{9}{6} = -\dfrac{1}{3} \qquad \text{et} \qquad U_3 - U_2 = \dfrac{13}{12} - \dfrac{14}{12} = -\dfrac{1}{12}.$$

Ces deux différences sont distinctes, donc $(U_n)$ n'est pas arithmétique.

*La suite n'est pas géométrique.* Si elle l'était, le quotient de deux termes consécutifs (tous non nuls ici) serait constant. Or

$$\dfrac{U_2}{U_1} = \dfrac{7}{6} \times \dfrac{2}{3} = \dfrac{7}{9} \qquad \text{et} \qquad \dfrac{U_3}{U_2} = \dfrac{13}{12} \times \dfrac{6}{7} = \dfrac{13}{14}.$$

Ces deux quotients sont distincts, donc $(U_n)$ n'est pas géométrique.

*La suite est convergente.* On écrit le numérateur à l'aide du dénominateur : $n^2 + n + 1 = n(n + 1) + 1$, donc pour tout $n \geq 1$,

$$U_n = \dfrac{n(n + 1) + 1}{n(n + 1)} = 1 + \dfrac{1}{n(n + 1)}.$$

Comme $\lim\limits_{n \to +\infty} n(n + 1) = +\infty$, on a $\lim\limits_{n \to +\infty} \dfrac{1}{n(n + 1)} = 0$, donc $\lim\limits_{n \to +\infty} U_n = 1$.

Conclusion : $(U_n)$ n'est ni arithmétique ni géométrique, et elle converge vers $1$.

**2°) a)** Pour tout $n \geq 1$, $V_n = \dfrac{n^2 - 1}{n} = n - \dfrac{1}{n}$. Donc $V_{n+1} = (n + 1) - \dfrac{1}{n + 1}$ et

$$\begin{aligned}
V_{n+1} - V_n &= (n + 1) - \dfrac{1}{n + 1} - n + \dfrac{1}{n} \\
&= 1 + \dfrac{1}{n} - \dfrac{1}{n + 1} \\
&= 1 + \dfrac{(n + 1) - n}{n(n + 1)} = 1 + \dfrac{1}{n(n + 1)}.
\end{aligned}$$

D'après la question 1. b), $1 + \dfrac{1}{n(n + 1)} = U_n$.

Conclusion : pour tout $n \geq 1$, $U_n = V_{n+1} - V_n$.

**b)** D'après la question 2° a), chaque terme $U_k$ s'écrit $V_{k+1} - V_k$ :

$$S_n = U_1 + U_2 + \dots + U_n = (V_2 - V_1) + (V_3 - V_2) + \dots + (V_{n+1} - V_n).$$

Chaque $V_k$ pour $2 \leq k \leq n$ apparaît une fois avec le signe $+$ et une fois avec le signe $-$ : ces termes s'éliminent (somme télescopique). Il reste

$$S_n = V_{n+1} - V_1.$$

Or $V_1 = \dfrac{1 - 1}{1} = 0$, donc

$$S_n = V_{n+1} = \dfrac{(n + 1)^2 - 1}{n + 1} = \dfrac{n^2 + 2n}{n + 1} = \dfrac{n(n + 2)}{n + 1}.$$

Conclusion : pour tout $n \geq 1$, $S_n = \dfrac{n(n + 2)}{n + 1}$.

**3)** *$W_n$ est bien défini.* Pour $n \geq 2$, $V_n = \dfrac{n^2 - 1}{n} = \dfrac{(n - 1)(n + 1)}{n}$, quotient de nombres strictement positifs : $V_n > 0$, donc $W_n = \ln V_n$ existe.

*Calcul de $S'_n$.* On utilise la propriété $\ln a + \ln b = \ln(ab)$ pour $a > 0$ et $b > 0$, étendue à une somme de plusieurs termes :

$$S'_n = \ln V_2 + \ln V_3 + \dots + \ln V_n = \ln\left(\prod_{k=2}^{n} \dfrac{(k - 1)(k + 1)}{k}\right).$$

On calcule séparément les trois produits :

$$\prod_{k=2}^{n}(k - 1) = 1 \times 2 \times \dots \times (n - 1) = (n - 1)!,$$

$$\prod_{k=2}^{n}(k + 1) = 3 \times 4 \times \dots \times (n + 1) = \dfrac{(n + 1)!}{2},$$

$$\prod_{k=2}^{n} k = 2 \times 3 \times \dots \times n = n!.$$

Donc

$$S'_n = \ln\left[\dfrac{(n - 1)! \times (n + 1)!}{2 \times n!}\right].$$

Comme $n! = n \times (n - 1)!$, on a $\dfrac{(n - 1)!}{n!} = \dfrac{1}{n}$.

Conclusion : pour tout $n \geq 2$, $S'_n = \ln\left[\dfrac{(n + 1)!}{2n}\right]$.
""")


# ─── Bac D 2016, session complémentaire, exercice 2 (complexes) ──────────
_r("bac-d-2016-sc-math-ex2", r"""
**1) a)** On remplace $z$ par $1$ :

$$P(1) = 1^3 - 7 \times 1^2 + 18 \times 1 - 12 = 1 - 7 + 18 - 12 = 0.$$

Conclusion : $P(1) = 0$, donc $1$ est une racine de $P$.

**b)** On développe le produit :

$$(z - 1)(z^2 + az + b) = z^3 + az^2 + bz - z^2 - az - b = z^3 + (a - 1)z^2 + (b - a)z - b.$$

Deux polynômes sont égaux si et seulement si leurs coefficients de même degré sont égaux. Par identification avec $P(z) = z^3 - 7z^2 + 18z - 12$ :

$$\begin{cases} a - 1 = -7 \\ b - a = 18 \\ -b = -12 \end{cases} \iff \begin{cases} a = -6 \\ b = 12 \end{cases}$$

et l'on vérifie que la deuxième équation est satisfaite : $12 - (-6) = 18$.

Conclusion : $a = -6$, $b = 12$, et $P(z) = (z - 1)(z^2 - 6z + 12)$.

**c)** Un produit est nul si et seulement si l'un de ses facteurs est nul :

$$P(z) = 0 \iff z - 1 = 0 \quad \text{ou} \quad z^2 - 6z + 12 = 0.$$

Pour l'équation du second degré, on calcule le discriminant réduit ($b' = -3$) :

$$\Delta' = b'^2 - ac = 9 - 12 = -3 = \left(i\sqrt{3}\right)^2.$$

$\Delta' < 0$, donc l'équation a deux solutions complexes conjuguées :

$$z = \dfrac{-b' \pm i\sqrt{3}}{a} = 3 \pm i\sqrt{3}.$$

Conclusion : l'ensemble des solutions de $P(z) = 0$ est $\{1 ;\ 3 - i\sqrt{3} ;\ 3 + i\sqrt{3}\}$.

**2) a)** *Pour $z_A = 1$* : c'est un réel strictement positif, donc $|z_A| = 1$ et $\arg z_A \equiv 0 \ [2\pi]$.

*Pour $z_B = 3 - i\sqrt{3}$* : $|z_B| = \sqrt{3^2 + \left(\sqrt{3}\right)^2} = \sqrt{12} = 2\sqrt{3}$. Un argument $\theta$ vérifie

$$\cos\theta = \dfrac{3}{2\sqrt{3}} = \dfrac{\sqrt{3}}{2} \qquad \text{et} \qquad \sin\theta = \dfrac{-\sqrt{3}}{2\sqrt{3}} = -\dfrac{1}{2},$$

donc $\arg z_B \equiv -\dfrac{\pi}{6} \ [2\pi]$.

*Pour $z_C = 3 + i\sqrt{3}$* : $z_C = \overline{z_B}$. Deux complexes conjugués ont le même module et des arguments opposés, donc $|z_C| = 2\sqrt{3}$ et $\arg z_C \equiv \dfrac{\pi}{6} \ [2\pi]$.

**b)** Dans le repère, on place $A(1 ; 0)$, $B\left(3 ; -\sqrt{3}\right)$ et $C\left(3 ; \sqrt{3}\right)$, avec $\sqrt{3} \approx 1{,}73$. Les points $B$ et $C$ sont symétriques par rapport à l'axe des abscisses.

**3) a)** On calcule les deux différences :

$$z_C - z_A = 2 + i\sqrt{3}, \qquad z_B - z_A = 2 - i\sqrt{3}.$$

Le module d'un quotient est le quotient des modules :

$$\left|\dfrac{z_C - z_A}{z_B - z_A}\right| = \dfrac{\left|2 + i\sqrt{3}\right|}{\left|2 - i\sqrt{3}\right|} = \dfrac{\sqrt{4 + 3}}{\sqrt{4 + 3}} = 1.$$

Conclusion : $\left|\dfrac{z_C - z_A}{z_B - z_A}\right| = 1$.

**b)** On a $|z_C - z_A| = AC$ et $|z_B - z_A| = AB$. La question précédente donne $\dfrac{AC}{AB} = 1$, donc $AC = AB$.

De plus $BC = |z_C - z_B| = \left|2i\sqrt{3}\right| = 2\sqrt{3}$, alors que $AB = \sqrt{7}$ : le triangle n'est pas équilatéral.

Conclusion : le triangle $ABC$ est isocèle en $A$.

**4) a)** $ABCD$ est un parallélogramme si et seulement si $\overrightarrow{AB} = \overrightarrow{DC}$, c'est-à-dire $z_B - z_A = z_C - z_D$. D'où

$$z_D = z_A + z_C - z_B = 1 + \left(3 + i\sqrt{3}\right) - \left(3 - i\sqrt{3}\right) = 1 + 2i\sqrt{3}.$$

Conclusion : $z_D = 1 + 2i\sqrt{3}$ ; on place $D\left(1 ; 2\sqrt{3}\right)$.

**b)** Pour $z \neq 1$, on reconnaît $1 + 2i\sqrt{3} = z_D$ et $1 = z_A$. Pour un point $M$ d'affixe $z$, $|z - z_D| = MD$ et $|z - z_A| = MA$, donc

$$\left|\dfrac{z - z_D}{z - z_A}\right| = 1 \iff \dfrac{MD}{MA} = 1 \iff MD = MA.$$

L'ensemble des points équidistants de $A$ et de $D$ est la médiatrice du segment $[AD]$. Comme $A(1 ; 0)$ et $D\left(1 ; 2\sqrt{3}\right)$ sont sur la droite verticale $x = 1$, cette médiatrice est la droite horizontale qui passe par le milieu de $[AD]$, d'ordonnée $\sqrt{3}$.

Conclusion : $\Gamma$ est la médiatrice de $[AD]$, c'est-à-dire la droite d'équation $y = \sqrt{3}$.

**c)** L'affixe du milieu d'un segment est la moyenne des affixes des extrémités :

$$z_I = \dfrac{z_A + z_D}{2} = \dfrac{1 + 1 + 2i\sqrt{3}}{2} = 1 + i\sqrt{3}.$$

Pour la nature du triangle $IBC$, on calcule

$$\dfrac{z_B - z_C}{z_I - z_C} = \dfrac{\left(3 - i\sqrt{3}\right) - \left(3 + i\sqrt{3}\right)}{\left(1 + i\sqrt{3}\right) - \left(3 + i\sqrt{3}\right)} = \dfrac{-2i\sqrt{3}}{-2} = i\sqrt{3}.$$

Ce nombre est imaginaire pur, d'argument $\dfrac{\pi}{2}$, donc $\left(\overrightarrow{CI}, \overrightarrow{CB}\right) \equiv \dfrac{\pi}{2} \ [2\pi]$ : les droites $(CI)$ et $(CB)$ sont perpendiculaires. Son module $\sqrt{3}$ montre que $CB = \sqrt{3}\,CI$, donc le triangle n'est pas isocèle.

Conclusion : $z_I = 1 + i\sqrt{3}$ et le triangle $IBC$ est rectangle en $C$.
""")


# ─── Bac C 2016, session normale, exercice 2 (complexes et coniques) ─────
_r("bac-c-2016-sn-math-ex2", r"""
**1) a)** *Calcul de $P(2i)$.* On a $(2i)^2 = -4$ et $(2i)^3 = -8i$, donc

$$\begin{aligned}
P(2i) &= -8i - (4 + 8i)(-4) + (-14 + 24i)(2i) + 32 + 4i \\
&= -8i + 16 + 32i - 28i - 48 + 32 + 4i \\
&= (16 - 48 + 32) + (-8 + 32 - 28 + 4)\,i = 0.
\end{aligned}$$

Ainsi $2i$ est une racine de $P$, et $P(z)$ se factorise par $z - 2i$.

*Recherche de $a$ et $b$.* On développe :

$$(z - 2i)(z^2 + az + b) = z^3 + (a - 2i)z^2 + (b - 2ia)z - 2ib.$$

Par identification avec $P(z)$ :

$$\begin{cases} a - 2i = -4 - 8i \\ -2ib = 32 + 4i \end{cases} \iff \begin{cases} a = -4 - 6i \\ b = \dfrac{32 + 4i}{-2i} = -2 + 16i \end{cases}$$

On vérifie le coefficient de $z$ : $b - 2ia = -2 + 16i - 2i(-4 - 6i) = -2 + 16i + 8i - 12 = -14 + 24i$, ce qui est bien le coefficient de $P$.

Conclusion : $a = -4 - 6i$, $b = -2 + 16i$, et $P(z) = (z - 2i)\big(z^2 - (4 + 6i)z - 2 + 16i\big)$.

**b)** $P(z) = 0 \iff z = 2i$ ou $z^2 - (4 + 6i)z - 2 + 16i = 0$.

Pour l'équation du second degré, le discriminant vaut

$$\Delta = (4 + 6i)^2 - 4(-2 + 16i) = (16 + 48i - 36) + 8 - 64i = -12 - 16i.$$

On cherche une racine carrée $\delta = x + iy$ de $\Delta$ : $x^2 - y^2 = -12$, $2xy = -16$ et $x^2 + y^2 = |\Delta| = 20$. On obtient $x^2 = 4$, $y^2 = 16$, et $xy < 0$, d'où $\delta = 2 - 4i$ ; on vérifie que $(2 - 4i)^2 = 4 - 16i - 16 = -12 - 16i$.

Les deux racines sont

$$z = \dfrac{(4 + 6i) \pm (2 - 4i)}{2}, \quad \text{soit} \quad z = 3 + i \quad \text{ou} \quad z = 1 + 5i.$$

On range les solutions par module croissant :

$$|2i| = 2, \qquad |3 + i| = \sqrt{10}, \qquad |1 + 5i| = \sqrt{26}, \qquad \text{et} \quad 2 < \sqrt{10} < \sqrt{26}.$$

Conclusion : l'ensemble des solutions est $\{2i ;\ 3 + i ;\ 1 + 5i\}$, avec $z_1 = 2i$, $z_2 = 3 + i$ et $z_3 = 1 + 5i$.

**c)** La somme des coefficients vaut $5 - 7 + 4 = 2 \neq 0$, donc le barycentre $G$ existe, et son affixe est la moyenne pondérée des affixes :

$$z_G = \dfrac{5 \times 0 - 7 \times 2i + 4\,(1 + 5i)}{5 - 7 + 4} = \dfrac{-14i + 4 + 20i}{2} = \dfrac{4 + 6i}{2} = 2 + 3i.$$

Conclusion : $z_G = 2 + 3i$. On place $A(0 ; 2)$, $B(3 ; 1)$, $C(1 ; 5)$ et $G(2 ; 3)$.

**2) a)** On pose $z = x + iy$ avec $x$, $y$ réels. Alors $z^2 = x^2 - y^2 + 2ixy$ et

$$(4 + 6i)(x + iy) = (4x - 6y) + i\,(6x + 4y).$$

Donc la partie réelle de $Q(z)$ est

$$\operatorname{Re} Q(z) = x^2 - y^2 - (4x - 6y) - 2 = x^2 - y^2 - 4x + 6y - 2.$$

$Q(z)$ est imaginaire pur (ou nul) si et seulement si sa partie réelle est nulle. On complète les carrés : $x^2 - 4x = (x - 2)^2 - 4$ et $-y^2 + 6y = -(y - 3)^2 + 9$, donc

$$M \in \Gamma \iff (x - 2)^2 - (y - 3)^2 + 3 = 0 \iff (y - 3)^2 - (x - 2)^2 = 3,$$

soit

$$\Gamma : \frac{(y - 3)^2}{3} - \frac{(x - 2)^2}{3} = 1.$$

On reconnaît l'équation réduite d'une hyperbole dans le repère de centre $\Omega(2 ; 3)$. Or $\Omega$ a pour affixe $2 + 3i = z_G$.

Conclusion : $\Gamma$ est une hyperbole (équilatère, car les deux dénominateurs sont égaux) de centre $G$, d'axe focal la droite d'équation $x = 2$.

**b)** Dans l'équation $\dfrac{Y^2}{a^2} - \dfrac{X^2}{b^2} = 1$ avec $X = x - 2$ et $Y = y - 3$, on a $a = b = \sqrt{3}$ et $c = \sqrt{a^2 + b^2} = \sqrt{6}$.

- *Sommets* : sur l'axe focal, à la distance $a$ du centre : $S\left(2 ; 3 + \sqrt{3}\right)$ et $S'\left(2 ; 3 - \sqrt{3}\right)$.
- *Foyers* : à la distance $c$ du centre : $F\left(2 ; 3 + \sqrt{6}\right)$ et $F'\left(2 ; 3 - \sqrt{6}\right)$.
- *Excentricité* : $e = \dfrac{c}{a} = \dfrac{\sqrt{6}}{\sqrt{3}} = \sqrt{2}$.
- *Asymptotes* : $Y = \pm X$, soit $y - 3 = \pm\,(x - 2)$.

Pour la construction, on trace les asymptotes, on place les sommets puis les deux branches. On peut contrôler la figure : $B$ et $C$, d'affixes les racines de $Q$, appartiennent à $\Gamma$ puisque $Q$ s'y annule.

Conclusion : sommets $\left(2 ; 3 \pm \sqrt{3}\right)$ et excentricité $e = \sqrt{2}$.
""")


# ─── Bac D 2020, session complémentaire, exercice 3 (fonction exp, suites)
_r("bac-d-2020-sc-math-ex3", r"""
**1° a)** On sait que $\lim\limits_{x \to -\infty} e^x = 0$ et $\lim\limits_{x \to -\infty} (-3x + 2) = +\infty$. Par somme :

$$\lim\limits_{x \to -\infty} f(x) = +\infty.$$

De plus $f(x) - (-3x + 2) = e^x$, donc

$$\lim\limits_{x \to -\infty} \big(f(x) - (-3x + 2)\big) = \lim\limits_{x \to -\infty} e^x = 0.$$

*Interprétation graphique* : la droite $(D)$ d'équation $y = -3x + 2$ est asymptote oblique à $(C)$ en $-\infty$. Comme $f(x) - (-3x + 2) = e^x > 0$ pour tout réel $x$, la courbe $(C)$ est toujours au-dessus de $(D)$.

**b)** En $+\infty$, la somme $-3x + e^x$ est une forme indéterminée. On factorise par $x$ (pour $x > 0$) :

$$f(x) = x\left(-3 + \dfrac{2}{x} + \dfrac{e^x}{x}\right).$$

Par croissance comparée, $\lim\limits_{x \to +\infty} \dfrac{e^x}{x} = +\infty$, et $\lim\limits_{x \to +\infty} \dfrac{2}{x} = 0$ ; la parenthèse tend vers $+\infty$, donc par produit $\lim\limits_{x \to +\infty} f(x) = +\infty$.

De même

$$\dfrac{f(x)}{x} = -3 + \dfrac{2}{x} + \dfrac{e^x}{x} \xrightarrow[x \to +\infty]{} +\infty.$$

*Interprétation graphique* : comme $f(x) \to +\infty$ et $\dfrac{f(x)}{x} \to +\infty$, la courbe $(C)$ admet en $+\infty$ une branche parabolique de direction l'axe $(Oy)$.

**2° a)** $f$ est dérivable sur $\mathbb{R}$ comme somme d'une fonction affine et de la fonction exponentielle, et $(e^x)' = e^x$ :

$$f'(x) = -3 + e^x.$$

**b)** $f'(\ln 3) = -3 + e^{\ln 3} = -3 + 3 = 0$.

La fonction exponentielle est strictement croissante sur $\mathbb{R}$, donc :

- si $x < \ln 3$, alors $e^x < e^{\ln 3} = 3$, d'où $f'(x) < 0$ ;
- si $x > \ln 3$, alors $e^x > 3$, d'où $f'(x) > 0$.

Conclusion : $f'(x) < 0$ sur $]-\infty ; \ln 3[$, $f'(\ln 3) = 0$ et $f'(x) > 0$ sur $]\ln 3 ; +\infty[$.

**c)** D'après le signe de $f'$, $f$ est strictement décroissante sur $]-\infty ; \ln 3]$ et strictement croissante sur $[\ln 3 ; +\infty[$. Elle admet un minimum en $\ln 3$ :

$$f(\ln 3) = -3\ln 3 + 2 + 3 = 5 - 3\ln 3 \approx 1{,}70.$$

Les limites aux bornes viennent de la question 1°.

| $x$ | $-\infty$ | | $\ln 3$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $-$ | $0$ | $+$ | |
| $f(x)$ | $+\infty$ | ↘ | $5 - 3\ln 3$ | ↗ | $+\infty$ |

**3° a)** Pour tout $n \in \mathbb{N}$ :

$$f(2n) = -3 \times 2n + 2 + e^{2n} = -(6n - 2) + e^{2n}.$$

Conclusion : $f(2n) = v_n - u_n$.

**b)** Pour tout $n \in \mathbb{N}$ :

$$u_{n+1} - u_n = \big(6(n + 1) - 2\big) - (6n - 2) = 6.$$

La différence entre deux termes consécutifs est constante, donc $(u_n)$ est arithmétique de raison $r = 6$ et de premier terme $u_0 = -2$.

Comme $\lim\limits_{n \to +\infty} 6n = +\infty$, on a $\lim\limits_{n \to +\infty} u_n = +\infty$.

**c)** Pour tout $n \in \mathbb{N}$, $v_n = e^{2n} > 0$ et

$$\dfrac{v_{n+1}}{v_n} = \dfrac{e^{2n + 2}}{e^{2n}} = e^2.$$

Le quotient de deux termes consécutifs est constant, donc $(v_n)$ est géométrique de raison $q = e^2$ et de premier terme $v_0 = e^0 = 1$.

*Monotonie* : $v_{n+1} - v_n = v_n\,(e^2 - 1)$, avec $v_n > 0$ et $e^2 > 1$, donc $v_{n+1} - v_n > 0$.

Conclusion : $(v_n)$ est géométrique de raison $e^2$ et strictement croissante.

**d)** Les nombres $0, 2, 4, \dots, 2020$ s'écrivent $2n$ pour $n$ allant de $0$ à $1010$ : la somme compte $1011$ termes. D'après 3° a) :

$$S = \sum_{n=0}^{1010} f(2n) = \sum_{n=0}^{1010} v_n - \sum_{n=0}^{1010} u_n.$$

*Somme géométrique* (raison $e^2 \neq 1$) : on rappelle que $v_0 + \dots + v_N = v_0\,\dfrac{q^{N+1} - 1}{q - 1}$, donc

$$\sum_{n=0}^{1010} v_n = \dfrac{\left(e^2\right)^{1011} - 1}{e^2 - 1} = \dfrac{e^{2022} - 1}{e^2 - 1}.$$

*Somme arithmétique* : nombre de termes multiplié par la moyenne du premier et du dernier terme, avec $u_{1010} = 6 \times 1010 - 2 = 6058$ :

$$\sum_{n=0}^{1010} u_n = 1011 \times \dfrac{u_0 + u_{1010}}{2} = 1011 \times \dfrac{-2 + 6058}{2} = 1011 \times 3028 = 3\,061\,308.$$

Conclusion :

$$S = \dfrac{e^{2022} - 1}{e^2 - 1} - 3\,061\,308.$$
""")


# ─── Bac D 2022, session normale, exercice 4 (équa. diff., fonction exp) ─
_r("bac-d-2022-sn-math-ex4", r"""
**I. 1°** L'équation $(E) : y'' + 2y' + y = 0$ est linéaire du second ordre à coefficients constants. Son équation caractéristique est

$$r^2 + 2r + 1 = 0, \quad \text{soit} \quad (r + 1)^2 = 0.$$

Elle admet une racine double $r = -1$. On rappelle que dans ce cas les solutions sont les fonctions $x \mapsto (Ax + B)e^{rx}$, avec $A$ et $B$ réels.

Conclusion : la solution générale de $(E)$ est

$$y(x) = (Ax + B)e^{-x}, \quad A, B \in \mathbb{R}.$$

**2°** On cherche $h(x) = (Ax + B)e^{-x}$ avec les deux conditions :

- $h(0) = (0 + B)e^{0} = B$, donc $B = -1$ ;
- $h(-1) = (-A + B)e^{1} = 0$ ; comme $e \neq 0$, on a $-A + B = 0$, donc $A = B = -1$.

Conclusion : $h(x) = (-x - 1)e^{-x} = -(x + 1)e^{-x}$.

**II. 1° a)** *Limite de $f$ en $-\infty$.* Quand $x \to -\infty$ : $x + 1 \to -\infty$ et $-x \to +\infty$, donc $e^{-x} \to +\infty$. Par produit, $(x + 1)e^{-x} \to -\infty$, donc $-(x + 1)e^{-x} \to +\infty$ et

$$\lim\limits_{x \to -\infty} f(x) = +\infty.$$

*Limite de $\dfrac{f(x)}{x}$.* Pour $x < 0$ :

$$\dfrac{f(x)}{x} = -\left(1 + \dfrac{1}{x}\right)e^{-x} - \dfrac{1}{x}.$$

Quand $x \to -\infty$ : $1 + \dfrac{1}{x} \to 1$, $e^{-x} \to +\infty$ et $\dfrac{1}{x} \to 0$, donc $\lim\limits_{x \to -\infty} \dfrac{f(x)}{x} = -\infty$.

*Interprétation graphique* : $\Gamma$ admet en $-\infty$ une branche parabolique de direction l'axe $(Oy)$.

**b)** *Asymptote.* Pour tout réel $x$, $(x + 1)e^{-x} = xe^{-x} + e^{-x}$. Par croissance comparée, $\lim\limits_{x \to +\infty} xe^{-x} = 0$, et $\lim\limits_{x \to +\infty} e^{-x} = 0$. Donc $\lim\limits_{x \to +\infty} f(x) = -1$ : la droite $(\Delta)$ d'équation $y = -1$ est asymptote horizontale à $\Gamma$ en $+\infty$.

*Position relative.* On étudie le signe de

$$f(x) - (-1) = -(x + 1)e^{-x}.$$

Comme $e^{-x} > 0$, cette différence a le signe de $-(x + 1)$ :

- si $x < -1$, elle est positive : $\Gamma$ est au-dessus de $(\Delta)$ ;
- si $x > -1$, elle est négative : $\Gamma$ est au-dessous de $(\Delta)$ ;
- si $x = -1$, elle est nulle : $\Gamma$ et $(\Delta)$ se coupent au point $(-1 ; -1)$.

**2° a)** $f$ est dérivable sur $\mathbb{R}$. On dérive le produit $u\,v$ avec $u(x) = x + 1$, $u'(x) = 1$, $v(x) = e^{-x}$, $v'(x) = -e^{-x}$, en utilisant $(uv)' = u'v + uv'$ :

$$f'(x) = -\big[1 \times e^{-x} + (x + 1)(-e^{-x})\big] = -e^{-x} + (x + 1)e^{-x} = xe^{-x}.$$

Comme $e^{-x} > 0$ pour tout réel $x$, $f'(x)$ a le signe de $x$.

Conclusion : $f'(x) = xe^{-x}$ ; $f'(x) < 0$ sur $]-\infty ; 0[$, $f'(0) = 0$ et $f'(x) > 0$ sur $]0 ; +\infty[$.

**b)** $f$ est strictement décroissante sur $]-\infty ; 0]$ et strictement croissante sur $[0 ; +\infty[$. Son minimum vaut $f(0) = -(0 + 1)e^{0} - 1 = -2$. Les limites viennent de la question 1°.

| $x$ | $-\infty$ | | $0$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $-$ | $0$ | $+$ | |
| $f(x)$ | $+\infty$ | ↘ | $-2$ | ↗ | $-1$ |

**3° a)** *Sur $[0 ; +\infty[$* : $f$ est strictement croissante de $-2$ vers la limite $-1$, donc $f(x) < -1 < 0$ : $f$ ne s'annule pas.

*Sur $]-\infty ; 0]$* : $f$ est continue et strictement décroissante, de $+\infty$ à $-2$. Comme $0 \in \,]-2 ; +\infty[$, d'après le **théorème de la bijection** (une fonction continue et strictement monotone sur un intervalle y prend une fois et une seule chaque valeur comprise entre ses bornes), l'équation $f(x) = 0$ a une unique solution $\alpha$ sur cet intervalle.

*Encadrement* :

$$f(-1{,}3) = 0{,}3\,e^{1{,}3} - 1 \approx 0{,}10 > 0 \qquad \text{et} \qquad f(-1{,}2) = 0{,}2\,e^{1{,}2} - 1 \approx -0{,}34 < 0.$$

Comme $f(-1{,}3)$ et $f(-1{,}2)$ sont de signes contraires, on a $-1{,}3 < \alpha < -1{,}2$.

Conclusion : $\Gamma$ coupe $(Ox)$ en un unique point, d'abscisse $\alpha \in \,]-1{,}3 ; -1{,}2[$.

**b)** On dérive $f'(x) = xe^{-x}$ comme un produit :

$$f''(x) = 1 \times e^{-x} + x \times (-e^{-x}) = (1 - x)e^{-x}.$$

$e^{-x} > 0$, donc $f''(x)$ a le signe de $1 - x$ : positif pour $x < 1$, négatif pour $x > 1$. La dérivée seconde s'annule en $1$ en changeant de signe, donc $\Gamma$ admet un point d'inflexion d'abscisse $1$, avec

$$f(1) = -2e^{-1} - 1 = -\dfrac{2}{e} - 1 \approx -1{,}74.$$

Conclusion : $A\left(1 ; -\dfrac{2}{e} - 1\right)$ est le point d'inflexion de $\Gamma$.

**c)** On trace d'abord la droite $(\Delta) : y = -1$, puis on place les points utiles : le minimum $(0 ; -2)$, le point d'inflexion $A(1 ; -1{,}74)$, le point d'intersection $(-1 ; -1)$ avec $(\Delta)$ et le point $(\alpha ; 0)$ avec $\alpha \approx -1{,}25$. La courbe vient de $+\infty$ (branche verticale à gauche), passe au-dessus de $(\Delta)$ jusqu'en $x = -1$, descend jusqu'au minimum, remonte et se rapproche de $(\Delta)$ par en dessous en $+\infty$.
""")


# ─── Bac C 2024, session complémentaire, exercice 2 (fonction ln) ────────
_r("bac-c-2024-sc-math-ex2", r"""
**1.** *Continuité en $0^+$.* Pour $x > 0$, $f(x) = x^2 - x^2\ln x = x^2 - x \times (x\ln x)$. On sait que $\lim\limits_{x \to 0^+} x\ln x = 0$ (croissance comparée), donc $\lim\limits_{x \to 0^+} x^2\ln x = 0$, et

$$\lim\limits_{x \to 0^+} f(x) = 0 - 0 = 0 = f(0).$$

Donc $f$ est continue à droite en $0$.

*Dérivabilité en $0^+$.* On étudie le taux d'accroissement : pour $x > 0$,

$$\dfrac{f(x) - f(0)}{x - 0} = \dfrac{x^2(1 - \ln x)}{x} = x - x\ln x \xrightarrow[x \to 0^+]{} 0 - 0 = 0.$$

La limite est finie, donc $f$ est dérivable à droite en $0$, avec $f'_d(0) = 0$.

Conclusion : $f$ est continue et dérivable à droite en $0$, et $(\Gamma)$ admet en $O$ une demi-tangente horizontale.

**2. a)** Quand $x \to +\infty$ : $x^2 \to +\infty$ et $\ln x \to +\infty$, donc $1 - \ln x \to -\infty$. Par produit :

$$\lim\limits_{x \to +\infty} f(x) = -\infty.$$

De même $\dfrac{f(x)}{x} = x\,(1 - \ln x)$, produit d'un facteur qui tend vers $+\infty$ et d'un facteur qui tend vers $-\infty$ :

$$\lim\limits_{x \to +\infty} \dfrac{f(x)}{x} = -\infty.$$

*Interprétation graphique* : $(\Gamma)$ admet en $+\infty$ une branche parabolique de direction l'axe $(Oy)$.

**b)** Sur $]0 ; +\infty[$, $f$ est dérivable comme produit de fonctions dérivables. Avec $(uv)' = u'v + uv'$, $u(x) = x^2$ et $v(x) = 1 - \ln x$, $v'(x) = -\dfrac{1}{x}$ :

$$f'(x) = 2x\,(1 - \ln x) + x^2 \times \left(-\dfrac{1}{x}\right) = 2x - 2x\ln x - x = x\,(1 - 2\ln x).$$

Pour $x > 0$, $f'(x)$ a le signe de $1 - 2\ln x$. Or

$$1 - 2\ln x > 0 \iff \ln x < \dfrac{1}{2} \iff x < e^{1/2} = \sqrt{e},$$

car la fonction exponentielle est strictement croissante. Donc $f'(x) > 0$ sur $\left]0 ; \sqrt{e}\right[$, $f'(\sqrt{e}) = 0$ et $f'(x) < 0$ sur $\left]\sqrt{e} ; +\infty\right[$.

Le maximum vaut

$$f(\sqrt{e}) = \left(\sqrt{e}\right)^2\left(1 - \ln\sqrt{e}\right) = e\left(1 - \dfrac{1}{2}\right) = \dfrac{e}{2}.$$

| $x$ | $0$ | | $\sqrt{e}$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | $0$ | $+$ | $0$ | $-$ | |
| $f(x)$ | $0$ | ↗ | $\frac{e}{2}$ | ↘ | $-\infty$ |

**3.** On résout $f(x) = 0$ sur $[0 ; +\infty[$. On a $f(0) = 0$, et pour $x > 0$, $x^2 \neq 0$, donc

$$f(x) = 0 \iff 1 - \ln x = 0 \iff \ln x = 1 \iff x = e.$$

Conclusion : $(\Gamma)$ coupe l'axe $(Ox)$ en $O(0 ; 0)$ et au point $(e ; 0)$.

*Construction* : $(\Gamma)$ part de $O$ avec une demi-tangente horizontale, monte jusqu'au maximum $\left(\sqrt{e} ; \dfrac{e}{2}\right)$ (avec $\sqrt{e} \approx 1{,}65$ et $\dfrac{e}{2} \approx 1{,}36$), coupe $(Ox)$ en $(e ; 0)$ avec $e \approx 2{,}72$, puis descend vers $-\infty$ en suivant la direction de $(Oy)$.

**4. a)** $h$ est la restriction de $f$ à $I = \left]\sqrt{e} ; +\infty\right[$. Sur cet intervalle, $h$ est continue (car dérivable) et strictement décroissante (question 2. b)). D'après le **théorème de la bijection**, $h$ réalise une bijection de $I$ sur

$$h(I) = \left]\lim\limits_{x \to +\infty} h(x) ; h(\sqrt{e})\right[ = \left]-\infty ; \dfrac{e}{2}\right[.$$

Conclusion : $h$ admet une réciproque $h^{-1}$, définie sur $\left]-\infty ; \dfrac{e}{2}\right[$ et à valeurs dans $\left]\sqrt{e} ; +\infty\right[$.

**b)** Une bijection et sa réciproque ont le même sens de variation : $h^{-1}$ est strictement décroissante sur $\left]-\infty ; \dfrac{e}{2}\right[$. Ses limites s'obtiennent en échangeant les rôles de $x$ et de $y$ dans le tableau de $h$.

| $x$ | $-\infty$ | | $\frac{e}{2}$ |
|---|---|---|---|
| $h^{-1}(x)$ | $+\infty$ | ↘ | $\sqrt{e}$ |

*Courbe* : dans un repère orthonormé, la courbe de $h^{-1}$ est la symétrique de celle de $h$ par rapport à la droite d'équation $y = x$. Elle passe par $(0 ; e)$, symétrique de $(e ; 0)$, admet en $-\infty$ une branche parabolique de direction $(Ox)$ (symétrique de la direction $(Oy)$), et se termine au voisinage du point $\left(\dfrac{e}{2} ; \sqrt{e}\right)$, non atteint, avec une tangente verticale (symétrique de la tangente horizontale de $h$ en $\sqrt{e}$).
""")


# ─── Bac D 2023, session complémentaire, exercice 2 (probabilités) ───────
_r("bac-d-2023-sc-math-ex2", r"""
**1. Loi uniforme.** Soit $T$ l'instant d'arrivée, en secondes après $12$ h $00$. $T$ suit la loi uniforme sur $[0\,;80]$ ; on rappelle que, pour $0 \le c \le d \le 80$,

$$P(c \le T \le d) = \dfrac{d - c}{80 - 0} = \dfrac{d - c}{80}.$$

Le texte ne précise pas l'ordre des couleurs dans le cycle. On suppose, comme dans le corrigé du recueil, que le cycle commence à $12$ h $00$ par le rouge : rouge sur $[0\,;45[$, vert sur $[45\,;78[$, jaune sur $[78\,;80]$. Les évènements $A$ et $B$ ne dépendent pas de cet ordre ; l'évènement $C$ en dépend.

*Évènement $A$.* Le feu est vert pendant $33$ s sur les $80$ s du cycle :

$$P(A) = P(45 \le T < 78) = \dfrac{78 - 45}{80} = \dfrac{33}{80} = 0{,}4125.$$

*Évènement $B$.* Le feu est rouge pendant $45$ s :

$$P(B) = P(0 \le T < 45) = \dfrac{45}{80} = \dfrac{9}{16} = 0{,}5625.$$

*Évènement $C$.* On note $E$ l'évènement « $20 \le T \le 70$ ». On cherche la probabilité conditionnelle $P_E(B) = \dfrac{P(B \cap E)}{P(E)}$.

- $P(E) = \dfrac{70 - 20}{80} = \dfrac{50}{80}$.
- Le feu est rouge et l'arrivée est dans $[20\,;70]$ lorsque $20 \le T < 45$, donc $P(B \cap E) = \dfrac{45 - 20}{80} = \dfrac{25}{80}$.

D'où

$$P(C) = P_E(B) = \dfrac{25/80}{50/80} = \dfrac{25}{50} = \dfrac{1}{2}.$$

Conclusion : $P(A) = \dfrac{33}{80}$, $P(B) = \dfrac{9}{16}$ et $P(C) = \dfrac{1}{2}$.

**2. Loi exponentielle** de paramètre $\lambda = 0{,}00002$. On rappelle que, pour tout $t \ge 0$,

$$P(X > t) = 1 - P(X \le t) = 1 - \left(1 - e^{-\lambda t}\right) = e^{-\lambda t}.$$

**a)** Avec $t = 30\,000$ : $\lambda t = 0{,}00002 \times 30\,000 = 0{,}6$, donc

$$P(X > 30\,000) = e^{-0{,}6} \approx 0{,}549.$$

Conclusion : la probabilité que l'ampoule dure plus de $30\,000$ heures est $e^{-0{,}6} \approx 0{,}549$.

**b)** On cherche $P_{X > 20\,000}(X > 30\,000)$. Si $X > 30\,000$, alors $X > 20\,000$ ; donc l'évènement $(X > 30\,000) \cap (X > 20\,000)$ est l'évènement $(X > 30\,000)$, et

$$P_{X > 20\,000}(X > 30\,000) = \dfrac{P(X > 30\,000)}{P(X > 20\,000)} = \dfrac{e^{-0{,}6}}{e^{-0{,}4}} = e^{-0{,}2} \approx 0{,}819.$$

On retrouve la propriété de durée de vie sans vieillissement de la loi exponentielle : $P_{X > 20\,000}(X > 30\,000) = P(X > 10\,000) = e^{-0{,}2}$.

Conclusion : sachant que l'ampoule a déjà duré $20\,000$ heures, la probabilité qu'elle dure plus de $30\,000$ heures est $e^{-0{,}2} \approx 0{,}819$.
""")


# ─── Bac C 2020, session complémentaire, exercice 1 (arithmétique) ───────
_r("bac-c-2020-sc-math-ex1", r"""
**1.** On cherche une combinaison de $n$ et de $2n - 1$ égale à $1$ :

$$2 \times n + (-1) \times (2n - 1) = 2n - 2n + 1 = 1.$$

On rappelle le **théorème de Bézout** : deux entiers $a$ et $b$ sont premiers entre eux si et seulement s'il existe des entiers $u$ et $v$ tels que $au + bv = 1$. Ici $u = 2$ et $v = -1$ conviennent.

Conclusion : $n$ et $2n - 1$ sont premiers entre eux.

**2. a)** On calcule :

$$b - 2a = (2n - 1) - 2\,(n - 2) = 2n - 1 - 2n + 4 = 3.$$

Par définition, $d$ divise $a$ et $b$, donc il divise toute combinaison à coefficients entiers de $a$ et $b$, en particulier $b - 2a = 3$. Les diviseurs positifs de $3$ sont $1$ et $3$.

Conclusion : $d \in \{1\,;3\}$.

**b)** On raisonne modulo $3$.

*Sens direct.* Si $a$ et $b$ sont multiples de $3$, alors en particulier $a = n - 2 \equiv 0 \pmod 3$, donc $n \equiv 2 \pmod 3$ et $n + 1 \equiv 3 \equiv 0 \pmod 3$ : $n + 1$ est multiple de $3$.

*Réciproque.* Si $n + 1$ est multiple de $3$, alors $n \equiv -1 \equiv 2 \pmod 3$. Donc

$$a = n - 2 \equiv 2 - 2 = 0 \pmod 3 \qquad \text{et} \qquad b = 2n - 1 \equiv 4 - 1 = 3 \equiv 0 \pmod 3.$$

Conclusion : $a$ et $b$ sont multiples de $3$ si et seulement si $n + 1$ est multiple de $3$. Avec la question 2. a), on en déduit : $d = 3$ si $n + 1$ est multiple de $3$, et $d = 1$ sinon.

**c)** On factorise chacun des deux nombres.

- $p = n^3 + n^2 - 6n = n\,(n^2 + n - 6)$. Le trinôme $n^2 + n - 6$ a pour racines $2$ et $-3$ (leur somme vaut $-1$ et leur produit $-6$), donc $n^2 + n - 6 = (n - 2)(n + 3)$ et $p = n\,(n - 2)(n + 3)$.
- $q = 2n^2 + 5n - 3$. On vérifie que $(2n - 1)(n + 3) = 2n^2 + 6n - n - 3 = 2n^2 + 5n - 3$, donc $q = (2n - 1)(n + 3)$.

Conclusion : $p$ et $q$ s'écrivent tous les deux $(n + 3) \times k$ avec $k$ entier, donc ils sont divisibles par $n + 3$.

**3. a)** $d$ divise $a = n - 2$, donc il divise le multiple $n\,(n - 2)$. Par ailleurs $d$ divise $b = 2n - 1$. Ainsi $d$ est un diviseur commun de $n\,(n - 2)$ et de $2n - 1$.

Or tout diviseur commun de deux entiers divise leur PGCD.

Conclusion : $d$ divise $S$.

**b)** Soit $\delta$ un diviseur positif commun à $S$ et à $n$. Comme $S$ divise $2n - 1$, $\delta$ divise $2n - 1$. Donc $\delta$ est un diviseur commun de $n$ et de $2n - 1$, qui sont premiers entre eux (question 1) : $\delta = 1$.

Conclusion : $S$ et $n$ sont premiers entre eux.

**c)** $S$ divise $n\,(n - 2)$ et $S$ est premier avec $n$ (question 3. b)). D'après le **théorème de Gauss** (si $a$ divise $bc$ et si $a$ est premier avec $b$, alors $a$ divise $c$), $S$ divise $n - 2$.

Comme $S$ divise aussi $2n - 1$, $S$ est un diviseur commun de $a = n - 2$ et de $b = 2n - 1$, donc $S$ divise $\text{PGCD}(a\,;b) = d$.

D'après la question 3. a), $d$ divise $S$. Deux entiers naturels non nuls qui se divisent l'un l'autre sont égaux.

Conclusion : $S = d$.

**d)** D'après la question 2. c), $p = (n + 3) \times n\,(n - 2)$ et $q = (n + 3) \times (2n - 1)$, avec $n + 3 > 0$. On utilise la propriété $\text{PGCD}(ka\,;kb) = k\,\text{PGCD}(a\,;b)$ pour tout entier $k > 0$ :

$$\text{PGCD}(p\,;q) = (n + 3)\,\text{PGCD}\big(n(n - 2)\,;2n - 1\big) = (n + 3)\,S = (n + 3)\,d.$$

Avec la valeur de $d$ trouvée en 2. b) :

$$\text{PGCD}(p\,;q) = \begin{cases} 3\,(n + 3) & \text{si } n + 1 \text{ est multiple de } 3, \\ n + 3 & \text{sinon.} \end{cases}$$

**4.** Pour $n = 2020$, $n + 1 = 2021$. La somme des chiffres de $2021$ vaut $2 + 0 + 2 + 1 = 5$, qui n'est pas un multiple de $3$ ; donc $2021$ n'est pas multiple de $3$, et $d = 1$.

Conclusion : pour $n = 2020$, $\text{PGCD}(p\,;q) = 2020 + 3 = 2023$.
""")
