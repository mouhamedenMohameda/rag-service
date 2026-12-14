**1) a)** On calcule $P(-2)$ en remplaçant $z$ par $-2$, puis on trouve $a$ et $b$ en développant et en identifiant les coefficients.
$$P(-2) = -8 - 4(2 + 2i) - 22 + 38 + 8i = -8 - 8 - 8i - 22 + 38 + 8i = 0.$$

On développe : $(z + 2)(z^2 + az + b) = z^3 + (a + 2)z^2 + (2a + b)z + 2b$. En identifiant avec $P(z)$ :
$$a + 2 = -2 - 2i, \qquad 2a + b = 11, \qquad 2b = 38 + 8i.$$

D'où $a = -4 - 2i$, $b = 19 + 4i$, et on vérifie $2a + b = -8 - 4i + 19 + 4i = 11$.

Conclusion : $P(-2) = 0$ ; par identification : $a = -4 - 2i$ et $b = 19 + 4i$, donc $P(z) = (z + 2)\big(z^2 - (4 + 2i)z + 19 + 4i\big)$.

**b)** $P(z) = 0 \iff z = -2$ ou $z^2 - (4 + 2i)z + 19 + 4i = 0$. On résout cette équation du second degré avec son discriminant :
$$\Delta = (4 + 2i)^2 - 4(19 + 4i) = 12 + 16i - 76 - 16i = -64 = (8i)^2.$$

D'où $z = \dfrac{4 + 2i \pm 8i}{2}$ : $2 + 5i$ et $2 - 3i$. On range selon les parties imaginaires : $5 > 0 > -3$.

Conclusion : $z_1 = 2 + 5i$, $z_2 = -2$, $z_3 = 2 - 3i$.

**2) a)** On lit les coordonnées sur les parties réelle et imaginaire.

Conclusion : on place $A(2;5)$, $B(-2;0)$, $C(2;-3)$ ($A$ et $C$ sur la droite verticale $x = 2$, $B$ sur l'axe des abscisses).

**b)** La somme des coefficients $3 - 4 + 5 = 4$ est non nulle, donc le barycentre existe et son affixe est $\dfrac{3z_A - 4z_B + 5z_C}{4}$ :
$$\dfrac{3(2 + 5i) - 4(-2) + 5(2 - 3i)}{3 - 4 + 5} = \dfrac{6 + 15i + 8 + 10 - 15i}{4} = \dfrac{24}{4} = 6.$$

Conclusion : le barycentre a pour affixe $6 = z_D$, donc $D = \text{bar}\{(A,3);(B,-4);(C,5)\}$.

**3) a)** Un foyer est toujours sur l'axe focal, qui porte deux sommets ; l'autre axe (non focal) porte les deux autres sommets, et le centre est l'intersection des deux axes.

Le foyer $C$ et le sommet $A$ ont même abscisse $2$. Le sommet $B$ n'est pas sur la droite $x = 2$ ; le foyer est sur l'axe focal, et si $B$ était sur l'axe focal, celui-ci serait $(BC)$ qui ne contient pas $A$. Donc l'axe focal est la droite $(AC)$ : $x = 2$, et $A$ est un sommet du grand axe, $B$ un sommet du petit axe.

Le centre est le projeté de $B$ sur l'axe focal (le petit axe est perpendiculaire en $\Omega$ à l'axe focal) : $\Omega(2;0)$. Le symétrique de $B(-2;0)$ par rapport à $\Omega$ est $(2 \times 2 - (-2) ; 0) = (6;0) = D$ : $D$ est le 3e sommet.

Conclusion : l'axe focal est la droite $x = 2$ et $D$ est le 3e sommet de $\mathcal{E}$.

**b)** Les sommets du grand axe sont symétriques par rapport au centre ; on prend le symétrique de $A(2;5)$ par rapport à $\Omega(2;0)$.

Conclusion : centre $\Omega(2;0)$ ; 4e sommet : symétrique de $A$ par rapport à $\Omega$, soit $(2;-5)$.

**c)** Une ellipse de centre $\Omega(2;0)$ et d'axe focal vertical a une équation $\dfrac{(x - 2)^2}{b^2} + \dfrac{y^2}{a^2} = 1$, avec $a$ le demi-grand axe et $b$ le demi-petit axe.

$a = \Omega A = 5$ (vertical), $b = \Omega B = 4$, donc $\mathcal{E} : \dfrac{(x - 2)^2}{16} + \dfrac{y^2}{25} = 1$.

Vérification : $c = \sqrt{25 - 16} = 3$, foyers $(2;\pm 3)$ : $C(2;-3)$ est bien un foyer. Excentricité $e = \dfrac{3}{5}$.

Conclusion : l'équation est justifiée ; pour construire $\mathcal{E}$, on place $\Omega$, les quatre sommets $(2;5)$, $(2;-5)$, $(-2;0)$, $(6;0)$ et les foyers $(2;\pm 3)$, puis on trace l'ovale passant par les sommets.
