**1) a)** On vérifie que $2i$ est racine, puis on factorise par $(z-2i)$ et on résout le facteur du second degré. Avec $(2i)^2=-4$ et $(2i)^3=-8i$ :
$$P(2i) = -8i + 16i - 12i + 4i = 0.$$

Par identification des coefficients : $P(z) = (z - 2i)(z^2 - 2iz - 2)$ (on vérifie le terme constant : $-2i\times(-2)=4i$). Pour le facteur du second degré, avec $b'=-i$ : $\Delta' = (-i)^2 + 2 = 1$, d'où $z = i \pm 1$.

Conclusion : $S = \{\,2i \ ;\ 1 + i \ ;\ -1 + i\,\}$, et avec l'ordre imposé (parties réelles $1>0>-1$) : $z_1 = 1 + i$, $z_0 = 2i$, $z_2 = -1 + i$.

**b)** Pour chaque complexe, on calcule le module puis un argument à partir de $\cos\theta$ et $\sin\theta$. $|2i|=2$ et $\arg(2i)=\dfrac\pi2$ ; $|1\pm i|$ et $|-1+i|$ valent $\sqrt2$, avec $1+i=\sqrt2\left(\dfrac{\sqrt2}2+i\dfrac{\sqrt2}2\right)$ et $-1+i=\sqrt2\left(-\dfrac{\sqrt2}2+i\dfrac{\sqrt2}2\right)$.

Conclusion : $z_0 = 2e^{i\pi/2}$, $z_1 = \sqrt{2}e^{i\pi/4}$, $z_2 = \sqrt{2}e^{3i\pi/4}$.

**c)** On se ramène à l'équation $P(Z)=0$ par un changement d'inconnue, puis on revient à $z$.

Pour $z \neq -i$, posons $Z = \dfrac{z - i}{z + i}$ : l'équation s'écrit $P(Z) = 0$, donc $Z \in \{2i ; 1 + i ; -1 + i\}$. Comme $Z \neq 1$, on inverse : $Z(z+i)=z-i \iff z(Z-1) = -i(1+Z) \iff z = \dfrac{i(1 + Z)}{1 - Z}$.

- $Z = 2i$ : $z = \dfrac{i(1 + 2i)}{1 - 2i} = \dfrac{(-2+i)(1+2i)}{5} = -\dfrac{4}{5} - \dfrac{3}{5}i$ ;
- $Z = 1 + i$ : $z = \dfrac{i(2 + i)}{-i} = -2 - i$ ;
- $Z = -1 + i$ : $z = \dfrac{i\cdot i}{2 - i} = -\dfrac{2+i}{5} = -\dfrac{2}{5} - \dfrac{1}{5}i$.

Conclusion : $S = \left\{-\dfrac{4}{5} - \dfrac{3}{5}i \ ;\ -2 - i \ ;\ -\dfrac{2}{5} - \dfrac{1}{5}i\right\}$.

**2) a)** On reprend les affixes de 1) a), puis on calcule le quotient qui compare $\overrightarrow{BA}$ et $\overrightarrow{BC}$.

$z_A = 1 + i$, $z_B = 2i$, $z_C = -1 + i$.
$$\dfrac{z_C - z_B}{z_A - z_B} = \dfrac{-1 - i}{1 - i} = \dfrac{(-1-i)(1+i)}{2} = -i.$$
Son module est $1$ et son argument $-\dfrac\pi2$ : $BA = BC$ et $(\overrightarrow{BA}, \overrightarrow{BC}) = -\dfrac{\pi}{2}$.

Conclusion : $ABC$ est **rectangle isocèle en $B$**.

**b)** Une similitude directe de centre $A$ s'écrit $z' - z_A = a(z - z_A)$ ; on obtient $a$ en traduisant $S(B)=C$. $S : z' - z_A = a(z - z_A)$ avec
$$a = \dfrac{z_C - z_A}{z_B - z_A} = \dfrac{-2}{-1 + i} = \dfrac{-2(-1-i)}{2} = 1 + i.$$

On développe : $z' = (1 + i)(z - 1 - i) + 1 + i = (1+i)z - 2i + 1 + i$.

Conclusion : $\boxed{z' = (1 + i)z + 1 - i}$ (rapport $\sqrt{2}$, angle $\frac{\pi}{4}$).

**3) a)** On exprime les vecteurs $\overrightarrow{M_nM_{n+1}}$ et $\overrightarrow{M_nA}$ à l'aide d'un même nombre complexe, puis on calcule leur quotient.

Posons $u = z_n - z_A$ (non nul, car $M_0=B\neq A$ et $S$ fixe seulement $A$). Alors $z_{n+1} - z_A = (1 + i)u$, donc $z_{n+1} - z_n = (1+i)u-u = iu$ et $z_A - z_n = -u$.
$$\dfrac{z_A - z_n}{z_{n+1} - z_n} = \dfrac{-u}{iu} = i.$$
Son module est $1$ et son argument $\dfrac\pi2$ : $M_nA = M_nM_{n+1}$ et $(\overrightarrow{M_nM_{n+1}}, \overrightarrow{M_nA}) = \dfrac{\pi}{2}$.

Conclusion : le triangle $AM_nM_{n+1}$ est rectangle isocèle direct en $M_n$.

**b)** Trois points sont alignés si le quotient des différences d'affixes est réel. On applique $S$ quatre fois, avec $(1+i)^2=2i$ et $(1+i)^4=(2i)^2=-4$ :
$$z_{n+4} - z_A = (1 + i)^4(z_n - z_A) = -4(z_n - z_A).$$
Le coefficient est réel, donc $A$, $M_n$, $M_{n+4}$ sont alignés.

Par récurrence, $M_{4k+3} \in (AM_3)$. Avec $(1+i)^3=-2+2i$ : $z_3 - z_A = (1 + i)^3(z_B - z_A) = (-2 + 2i)(-1 + i) = -4i$, d'où $z_3 = 1 - 3i$.

$z_D - z_A = -i$ et $z_3 - z_A = -4i$ sont colinéaires (quotient réel $4$) : $M_3 \in (AD)$.

Conclusion : comme $2023 = 4 \times 505 + 3$, $M_{2023} \in (AM_3) = (AD)$.
