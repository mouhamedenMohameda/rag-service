On prend $AK$ comme unité, repère orthonormé direct $\left(A ; \overrightarrow{AK}, \overrightarrow{AM}\right)$ : $z_A = 0$, $z_B = 2$, $z_C = 2i$, $z_I = 1 + i$, $z_J = \dfrac{1 + i}{2}$, $z_K = 1$, $z_L = \dfrac{3 + i}{2}$, $z_M = i$.

**1)** On trace le triangle puis les cinq milieux.

Conclusion : figure : triangle $ABC$ rectangle isocèle en $A$ ($[AB]$ horizontal), $I$ milieu de l'hypoténuse, et les milieux $J$, $K$, $L$, $M$.

**2)** Théorème : si $AI = IB$ et $\overrightarrow{AI} \neq \overrightarrow{IB}$, il existe une unique rotation envoyant $A$ sur $I$ et $I$ sur $B$. Son angle est un argument de $\dfrac{z_B - z_I}{z_I - z_A}$.

$AI = IB = \sqrt{2}$ et $\overrightarrow{AI} \neq \overrightarrow{IB}$ : il existe une unique rotation $R$ telle que $R(A) = I$ et $R(I) = B$.
$$\dfrac{z_B - z_I}{z_I - z_A} = \dfrac{1 - i}{1 + i} = \dfrac{(1 - i)^2}{2} = -i.$$

Angle $-\dfrac{\pi}{2}$ ; $R(z) = -iz + b$ et $R(0) = 1 + i$ donnent $R(z) = -iz + 1 + i$. Centre : $\omega = -i\omega + 1 + i$, d'où $\omega = \dfrac{1 + i}{1 + i} = 1 = z_K$.

Conclusion : **$R$ est la rotation de centre $K$ et d'angle $-\dfrac{\pi}{2}$** (en effet $KA = KI = KB$ et $(KI) \perp (AB)$).

**3. a)** On écrit $g$ en complexes, $g(z) = \alpha\bar z + \beta$, puis on calcule $g \circ g$ : une translation de vecteur non nul signifie que $g$ est une symétrie glissante. Son axe passe par les milieux des segments $[P\,g(P)]$.

$g(A) = I$ donne $\beta = 1 + i$ ; $g(I) = B$ donne $\alpha(1 - i) + 1 + i = 2$, soit $\alpha = \dfrac{1 - i}{1 - i} = 1$ : $g(z) = \bar z + 1 + i$.
$$g \circ g(z) = \overline{\bar z + 1 + i} + 1 + i = z + 1 - i + 1 + i = z + 2.$$

$g \circ g$ est la translation de vecteur $\overrightarrow{AB} \neq \vec 0$, donc **$g$ est une symétrie glissante**, de vecteur $\vec u = \dfrac{1}{2}\overrightarrow{AB} = \overrightarrow{AK}$. Son axe contient les milieux $J$ de $[AI]$ et $L$ de $[IB]$ (droite $y = \dfrac{1}{2}$).

Conclusion : **Forme réduite : $g = t_{\overrightarrow{AK}} \circ s_{(JL)}$.**

**b)** On isole la symétrie : $g = S_\Delta \circ R$ équivaut à $S_\Delta = g \circ R^{-1}$. On calcule cette composée et l'ensemble de ses points fixes, qui est l'axe $\Delta$.

$R^{-1}$ est la rotation de centre $K$ et d'angle $\dfrac{\pi}{2}$ : $R^{-1}(z) = i(z - 1) + 1 = iz + 1 - i$, donc
$$g \circ R^{-1}(z) = \overline{iz + 1 - i} + 1 + i = -i\bar z + 2 + 2i.$$

Ses points fixes $z = x + iy$ vérifient $x + iy = -y + 2 + i(2 - x)$, soit $x + y = 2$ : c'est une droite de points fixes, et $g \circ R^{-1}$ est un antidéplacement, c'est donc la symétrie d'axe la droite $x + y = 2$, qui passe par $B(2 ; 0)$ et $C(0 ; 2)$.

Conclusion : **$\Delta = (BC)$.**

**4. a)** Pour une similitude directe avec $S(A) = B$ et $S(I) = A$, le quotient $\dfrac{z_A - z_B}{z_I - z_A}$ a pour module le rapport et pour argument l'angle.
$$\dfrac{z_A - z_B}{z_I - z_A} = \dfrac{-2}{1 + i} = \dfrac{-2(1 - i)}{2} = -1 + i = \sqrt{2}\,e^{i\frac{3\pi}{4}}.$$

Conclusion : **rapport $\sqrt{2}$, angle $\dfrac{3\pi}{4}$** ; $S(z) = (-1 + i)z + 2$ (car $S(0) = 2$).

**b)** Un point $\Omega$ est sur le cercle de diamètre $[IB]$ (distinct de $I$ et $B$) si et seulement si $\left(\overrightarrow{\Omega I}, \overrightarrow{\Omega B}\right) = \pm\dfrac{\pi}{2}$. Pour un point $P$ autre que le centre, $\left(\overrightarrow{\Omega P}, \overrightarrow{\Omega S(P)}\right) = \dfrac{3\pi}{4}$.

Centre : $z_\Omega = (-1 + i)z_\Omega + 2$, d'où $z_\Omega = \dfrac{2}{1 - (-1 + i)} = \dfrac{2}{2 - i} = \dfrac{4 + 2i}{5}$.

$S(A) = B$ et $S(I) = A$ donnent $\left(\overrightarrow{\Omega A}, \overrightarrow{\Omega B}\right) = \left(\overrightarrow{\Omega I}, \overrightarrow{\Omega A}\right) = \dfrac{3\pi}{4}$, donc $\left(\overrightarrow{\Omega I}, \overrightarrow{\Omega B}\right) = \dfrac{3\pi}{4} + \dfrac{3\pi}{4} \equiv -\dfrac{\pi}{2} \pmod{2\pi}$ : **$\Omega$ est sur le cercle de diamètre $[IB]$**.

$S(B) = (-1 + i) \times 2 + 2 = 2i$ : $S(B) = C$, donc $\left(\overrightarrow{\Omega B}, \overrightarrow{\Omega C}\right) = \dfrac{3\pi}{4}$ et $\left(\overrightarrow{\Omega A}, \overrightarrow{\Omega C}\right) = \dfrac{3\pi}{4} + \dfrac{3\pi}{4} \equiv -\dfrac{\pi}{2} \pmod{2\pi}$ : **$\Omega$ est sur le cercle de diamètre $[AC]$**.

Conclusion : $\Omega$ appartient aux deux cercles de diamètres $[AC]$ et $[IB]$.

**c)** Un point est sur le segment $[CK]$ s'il est barycentre de $C$ et $K$ avec des coefficients positifs. Pour la cocyclicité, quatre points (trois non alignés) sont cocycliques si deux angles orientés interceptant la même corde sont égaux modulo $\pi$.

$\dfrac{4z_K + z_C}{5} = \dfrac{4 + 2i}{5} = z_\Omega$ : $\Omega = \text{bar}\{(K, 4) ; (C, 1)\}$, coefficients positifs, donc **$\Omega \in [CK]$**.

$L$ est le milieu de $[BI]$ et $M$ celui de $[CA]$ ; comme $S(B) = C$ et $S(I) = A$, et qu'une similitude conserve les milieux, **$S(L) = M$**. Pour la cocyclicité, on compare deux angles :
$$\dfrac{z_L - z_\Omega}{z_C - z_\Omega} = \dfrac{\frac{7 + i}{10}}{\frac{-4 + 8i}{5}} = -\dfrac{1 + 3i}{8} \quad\text{et}\quad \dfrac{z_L - z_M}{z_C - z_M} = \dfrac{\frac{3 - i}{2}}{i} = -\dfrac{1 + 3i}{2}.$$

Le quotient de ces deux nombres vaut $\dfrac{1}{4}$, réel : $\left(\overrightarrow{\Omega C}, \overrightarrow{\Omega L}\right) = \left(\overrightarrow{MC}, \overrightarrow{ML}\right) \pmod \pi$, et les points $C$, $L$, $M$ ne sont pas alignés.

Conclusion : **$C$, $M$, $L$ et $\Omega$ sont cocycliques.**
