**I. 1)** On résout l'équation du second degré avec le discriminant réduit ($b' = -(1-i+m)$). On développe : $(1-i+m)^2 = m^2 + 2(1-i)m - 2i$ et $2(m+1)(m-i) = 2m^2 + 2(1-i)m - 2i$, d'où
$$\Delta' = (1 - i + m)^2 - 2(m + 1)(m - i) = -m^2 = (im)^2.$$

Une racine carrée de $\Delta'$ est $im$, donc $z = \dfrac{(1 - i + m) \pm im}{2}$.

Conclusion : $z_1 = \dfrac{1 - i + (1 - i)m}{2} = \dfrac{(1 - i)(1 + m)}{2}$ et $z_2 = \dfrac{1 - i + (1 + i)m}{2} = \dfrac{(1 - i)(1 + im)}{2}$.

**2)** On montre que $1$ est racine de $P$, puis on factorise par $(z-1)$ pour retrouver l'équation de la question 1.
$$P(1) = 2 - 4 + 2i - 2m + m^2 + 3m - im + 2 - 3i - (m^2 - im + m - i) = 0.$$

On vérifie, en développant, que $P(z) = (z - 1)\big(2z^2 - 2(1 - i + m)z + (m + 1)(m - i)\big)$ : le coefficient de $z^2$ est $-2(1-i+m)-2 = -(4-2i+2m)$, et le terme constant est $-(m+1)(m-i)$.

Conclusion : les solutions de $P(z) = 0$ sont $1$, $z_1$ et $z_2$.

**II. 1)** On écrit $z_1$ et $z_2$ sous la forme $az+b$ avec $z=m$ ; pour une similitude directe, le rapport est $|a|$, l'angle $\arg a$ et le centre le point fixe.

$f : z' = \dfrac{1 - i}{2}z + \dfrac{1 - i}{2}$, avec $\dfrac{1 - i}{2} = \dfrac{\sqrt{2}}{2}e^{-i\pi/4}$. Centre : $\omega\left(1-\dfrac{1-i}{2}\right)=\dfrac{1-i}{2}$, soit $\omega = \dfrac{(1-i)/2}{(1+i)/2} = -i$.

Conclusion : $f$ est la **similitude directe de centre $B$, de rapport $\dfrac{\sqrt{2}}{2}$ et d'angle $-\dfrac{\pi}{4}$**.

$g : z' = \dfrac{1 + i}{2}z + \dfrac{1 - i}{2}$, avec $\dfrac{1 + i}{2} = \dfrac{\sqrt{2}}{2}e^{i\pi/4}$. Centre : $\omega\left(1-\dfrac{1+i}2\right)=\dfrac{1-i}2$, c'est-à-dire $\omega\,\dfrac{1 - i}{2} = \dfrac{1 - i}{2}$, soit $\omega = 1$.

Conclusion : $g$ est la **similitude directe de centre $A$, de rapport $\dfrac{\sqrt{2}}{2}$ et d'angle $\dfrac{\pi}{4}$**.

**2)** On calcule $iz_1-i$ avec $i(1-i)=1+i$ :
$$iz_1 - i = \dfrac{(1 + i)(1 + m)}{2} - i = \dfrac{1 - i + (1 + i)m}{2} = z_2.$$

L'application $z\mapsto iz-i$ a un coefficient de module $1$ et d'argument $\dfrac\pi2$ ; son centre est le point fixe : $\omega = i\omega - i \iff (1 - i)\omega = -i \iff \omega = \dfrac{-i(1+i)}{2} = \dfrac{1-i}{2}$.

Conclusion : $R : z' = iz - i$ est la **rotation d'angle $\dfrac{\pi}{2}$** et de centre $\omega$ tel que $(1 - i)\omega = -i$, soit $\omega = \dfrac{1 - i}{2}$ (milieu de $[AB]$) ; et $M_2 = R(M_1)$.

**3) a)** Une similitude transforme un cercle en un cercle : le centre a pour image l'image du centre, et le rayon est multiplié par le rapport. Le point $O$ étant exclu pour $M$, son image est exclue pour $M_1$.

Le cercle de diamètre $[AB]$ a pour centre $K\left(\frac{1}{2};-\frac{1}{2}\right)$ et pour rayon $\frac{AB}{2}=\frac{\sqrt{2}}{2}$ ; il passe par $O$ (car $(\overrightarrow{OA},\overrightarrow{OB})$ est droit).
Son image par $f$ est le cercle de centre $f(K)$, $z_{f(K)} = \dfrac{1-i}{2}\cdot\dfrac{1-i}{2} + \dfrac{1-i}{2} = -\dfrac i2 + \dfrac{1-i}{2} = \dfrac{1}{2} - i$, et de rayon $\dfrac{\sqrt{2}}{2}\times\dfrac{\sqrt{2}}{2} = \dfrac{1}{2}$.

Conclusion : le lieu de $M_1$ est le **cercle de centre $\left(\frac{1}{2};-1\right)$ et de rayon $\frac{1}{2}$, privé du point $f(O)$ d'affixe $\frac{1 - i}{2}$**.

**b)** On factorise les deux différences, puis on utilise $\dfrac{1-i}{1+i}=-i$.
$$z_1 - m = \dfrac{(1 - i) - (1 + i)m}{2} = \dfrac{-(1 + i)(m + i)}{2},\qquad z_2 - m = \dfrac{(1 - i)(1 - m)}{2},$$
car $(1+i)(m+i) = (1+i)m + i - 1$ et $(1-i)(1+im)-2m = 1-i+(i+1)m-2m = (1-i)(1-m)$.
$$\dfrac{z_2 - m}{z_1 - m} = -\dfrac{1 - i}{1 + i}\cdot\dfrac{1 - m}{m + i} = -(-i)\cdot\dfrac{-(m - 1)}{m + i} = -i\,\dfrac{m - 1}{i + m}.$$

Pour l'alignement, on montre que ce quotient est réel. Si $M$ est sur le cercle de diamètre $[AB]$ ($M \neq B$), l'angle $\widehat{AMB}$ est droit, donc $\dfrac{m - 1}{m + i} = \dfrac{z_M - z_A}{z_M - z_B}$ est imaginaire pur (ou nul si $M = A$). Donc $-i\,\dfrac{m - 1}{m + i}$ est réel.

Conclusion : $M$, $M_1$ et $M_2$ sont **alignés**.

**4) a)** Pour une parabole, le paramètre $p$ est la distance du foyer à la directrice, et le sommet est le milieu du foyer et de son projeté sur la directrice.

Conclusion : la directrice $(OB)$ est l'axe des ordonnées $x = 0$ et le foyer est $A(1;0)$ : $p = d(A, (OB)) = 1$ et le sommet est le milieu de $A$ et de $O$ : $S\left(\frac{1}{2};0\right)$.

**b)** Un point est sur la parabole s'il est à égale distance du foyer et de la directrice ; la distance de $M(x;y)$ à la droite $x=0$ est $|x|$.
$$M \in \mathcal{P} \iff MA^2 = x^2 \iff (x - 1)^2 + y^2 = x^2 \iff y^2 = 2x - 1.$$

Conclusion : $\mathcal P : y^2 = 2x-1$ ; on la construit à partir de son sommet $S\left(\frac12;0\right)$, de son axe $y=0$, ouverte vers les $x$ croissants, en passant par $(1;1)$ et $(1;-1)$.

**c)** On vérifie que $C$ est sur $\mathcal P$, puis on obtient la pente de la tangente en dérivant l'équation par rapport à $x$.

$C(1;-1)$ : $(-1)^2 = 2 - 1$, donc $C \in \mathcal{P}$. En dérivant $y^2 = 2x - 1$ : $2yy' = 2$, pente $\dfrac{1}{y_C} = -1$.

Conclusion : tangente en $C$ : $y + 1 = -(x - 1)$, soit $y = -x$.
