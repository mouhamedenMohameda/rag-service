**1) a)** On développe avec $(a - b)^2 = a^2 - 2ab + b^2$ et $i^2 = -1$.
$$2^2 = 4, \qquad 2 \times 2 \times i = 4i, \qquad i^2 = -1$$

Conclusion : $(2 - i)^2 = 4 - 4i - 1 = 3 - 4i$.

**b)** On calcule le discriminant $\Delta = b^2 - 4ac$ avec $b = -(2 + 5i)$ et $c = -6 + 6i$, on reconnaît le carré du 1) a), puis on applique $z = \dfrac{-b \pm \delta}{2}$.
$$(2 + 5i)^2 = 4 + 20i - 25 = -21 + 20i, \qquad \dfrac{2 + 5i + 2 - i}{2} = \dfrac{4 + 4i}{2}, \qquad \dfrac{2 + 5i - 2 + i}{2} = \dfrac{6i}{2}$$

Conclusion : $\Delta = (2 + 5i)^2 - 4(-6 + 6i) = 4 + 20i - 25 + 24 - 24i = 3 - 4i = (2 - i)^2$. Donc $z = \dfrac{2 + 5i \pm (2 - i)}{2}$ : $z = 2 + 2i$ ou $z = 3i$.

**2) a)** Pour chaque nombre, on calcule le module $r = \sqrt{a^2 + b^2}$, puis on cherche $\theta$ tel que $\cos\theta = \dfrac{a}{r}$ et $\sin\theta = \dfrac{b}{r}$.
$$|z_B| = \sqrt{4 + 4} = 2\sqrt{2}, \quad \dfrac{2}{2\sqrt{2}} = \dfrac{\sqrt{2}}{2}, \qquad |z_C| = \sqrt{9 + 9} = 3\sqrt{2}, \quad \dfrac{-3}{3\sqrt{2}} = -\dfrac{\sqrt{2}}{2}$$

Conclusion : $z_B = 2\sqrt{2}\left(\cos\dfrac{\pi}{4} + i\sin\dfrac{\pi}{4}\right)$ et $z_C = 3\sqrt{2}\left(\cos\left(-\dfrac{3\pi}{4}\right) + i\sin\left(-\dfrac{3\pi}{4}\right)\right)$.

**b)** On interprète chaque module comme une distance : $|z - z_A| = MA$ et $|z - z_B| = MB$. L'ensemble des points équidistants de deux points est la médiatrice du segment.
$$|z - 3i| = |z - z_A|, \qquad |z - 2 - 2i| = |z - z_B|$$

Conclusion : $|z - z_A| = |z - z_B| \iff MA = MB$ : c'est la **médiatrice de $[AB]$**.

**3) a)** On applique la relation de récurrence avec $n = 0$, en développant et en remplaçant $i^2$ par $-1$.
$$\dfrac{1}{3}i \times (-3) = -i, \qquad \dfrac{1}{3}i \times (-3i) = -i^2 = 1$$

Conclusion : $z_1 = \dfrac{1}{3}i(-3 - 3i) + 1 + 3i = -i + 1 + 1 + 3i = 2 + 2i = z_B$.

**b)** On cherche le point fixe de la relation : on vérifie que $z_A$ vérifie $z_A = \dfrac{1}{3}i\,z_A + 1 + 3i$, puis on soustrait membre à membre. L'argument du quotient donne l'angle $(\overrightarrow{AM_n}, \overrightarrow{AM_{n+1}})$ et son module le rapport des longueurs.
$$z_{n+1} - z_A = \left(\dfrac{1}{3}i\,z_n + 1 + 3i\right) - \left(\dfrac{1}{3}i\,z_A + 1 + 3i\right), \qquad \left|\dfrac{1}{3}i\right| = \dfrac{1}{3}$$

Conclusion : on remarque que $\dfrac{1}{3}i \times 3i + 1 + 3i = -1 + 1 + 3i = 3i = z_A$. En soustrayant les deux égalités :

$z_{n+1} - z_A = \dfrac{1}{3}i(z_n - z_A)$, donc $\dfrac{z_{n+1} - z_A}{z_n - z_A} = \dfrac{1}{3}i$ (car $z_n \neq z_A$).

Cet imaginaire pur a pour argument $\dfrac{\pi}{2}$ : $(\overrightarrow{AM_n}, \overrightarrow{AM_{n+1}}) \equiv \dfrac{\pi}{2}$. Le triangle $AM_nM_{n+1}$ est **rectangle en $A$**, avec $AM_{n+1} = \dfrac{1}{3}AM_n$.

**c)** On passe aux modules dans l'égalité $z_{n+1} - z_A = \dfrac{1}{3}i(z_n - z_A)$, avec $|z_n - z_A| = d_n$. Puis on calcule le premier terme.
$$z_C - z_A = -3 - 3i - 3i = -3 - 6i, \qquad \sqrt{9 + 36} = \sqrt{45}$$

Conclusion : en prenant les modules : $d_{n+1} = \dfrac{1}{3}d_n$. $(d_n)$ est géométrique de raison $\dfrac{1}{3}$ et de premier terme $d_0 = |z_C - z_A| = |-3 - 6i| = 3\sqrt{5}$.

**d)** On applique la formule de la somme des termes d'une suite géométrique : premier terme $\times \dfrac{1 - q^{\text{nombre de termes}}}{1 - q}$. De $d_0$ à $d_n$, il y a $n + 1$ termes.
$$1 - \dfrac{1}{3} = \dfrac{2}{3}, \qquad 3\sqrt{5} \times \dfrac{3}{2} = \dfrac{9\sqrt{5}}{2}$$

Conclusion : $S_n = 3\sqrt{5} \times \dfrac{1 - \left(\frac{1}{3}\right)^{n+1}}{1 - \frac{1}{3}} = \dfrac{9\sqrt{5}}{2}\left(1 - \dfrac{1}{3^{n+1}}\right)$.
