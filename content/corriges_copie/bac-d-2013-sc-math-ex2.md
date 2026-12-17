**1)** On résout une équation du second degré à coefficients réels avec le discriminant réduit $\Delta' = b'^2 - ac$ (ici $b' = -3$). S'il est négatif, on l'écrit comme le carré d'un imaginaire pur ; les solutions sont $\dfrac{-b' \pm \delta}{a}$.

$$\Delta' = (-3)^2 - 1 \times 18 = 9 - 18 = -9 = (3i)^2.$$

Les solutions sont $z = 3 - 3i$ et $z = 3 + 3i$ (elles sont conjuguées).

Conclusion : $\Delta' = 9 - 18 = -9 = (3i)^2$, donc $S = \{3 - 3i ;\ 3 + 3i\}$.

**2)** Même méthode, avec $b' = -\sqrt{3}$.

$$\Delta' = (\sqrt{3})^2 - 4 = 3 - 4 = -1 = i^2.$$

Les solutions sont $z = \sqrt{3} - i$ et $z = \sqrt{3} + i$.

Conclusion : $\Delta' = (\sqrt{3})^2 - 4 = -1 = i^2$, donc $S' = \{\sqrt{3} - i ;\ \sqrt{3} + i\}$.

**3)** Pour écrire $z = a + ib$ sous forme trigonométrique, on calcule le module $|z| = \sqrt{a^2 + b^2}$, on factorise par ce module, puis on reconnaît le cosinus et le sinus d'un angle connu.

$|u| = \sqrt{9 + 9} = 3\sqrt{2}$, donc
$$u = 3 + 3i = 3\sqrt{2}\left(\dfrac{\sqrt{2}}{2} + i\dfrac{\sqrt{2}}{2}\right) = 3\sqrt{2}\left(\cos\dfrac{\pi}{4} + i\sin\dfrac{\pi}{4}\right) = 3\sqrt{2}\,e^{i\frac{\pi}{4}}.$$

$|v| = \sqrt{3 + 1} = 2$, donc
$$v = \sqrt{3} - i = 2\left(\dfrac{\sqrt{3}}{2} - \dfrac{1}{2}i\right) = 2\left(\cos\left(-\dfrac{\pi}{6}\right) + i\sin\left(-\dfrac{\pi}{6}\right)\right) = 2e^{-i\frac{\pi}{6}}.$$

Conclusion : $u = 3\sqrt{2}\,e^{i\frac{\pi}{4}}$ et $v = 2e^{-i\frac{\pi}{6}}$.

**4) a)** On développe le produit en utilisant $i^2 = -1$, puis on regroupe parties réelles et imaginaires.

$$w = (3 + 3i)(\sqrt{3} - i) = 3\sqrt{3} - 3i + 3\sqrt{3}\,i - 3i^2 = 3\sqrt{3} - 3i + 3\sqrt{3}\,i + 3.$$

Conclusion : $w = (3 + 3i)(\sqrt{3} - i) = 3\sqrt{3} - 3i + 3\sqrt{3}\,i + 3 = (3 + 3\sqrt{3}) + i(3\sqrt{3} - 3)$.

**b)** Le module d'un produit est le produit des modules et un argument du produit est la somme des arguments : $re^{i\theta} \times r'e^{i\theta'} = rr'e^{i(\theta + \theta')}$.

$$w = uv = 3\sqrt{2} \times 2\,e^{i\left(\frac{\pi}{4} - \frac{\pi}{6}\right)}, \qquad \dfrac{\pi}{4} - \dfrac{\pi}{6} = \dfrac{3\pi - 2\pi}{12} = \dfrac{\pi}{12}.$$

Conclusion : $w = uv = 3\sqrt{2} \times 2\,e^{i\left(\frac{\pi}{4} - \frac{\pi}{6}\right)} = 6\sqrt{2}\,e^{i\frac{\pi}{12}} = 6\sqrt{2}\left(\cos\dfrac{\pi}{12} + i\sin\dfrac{\pi}{12}\right)$.

**c)** On a deux écritures du même nombre $w$ : on identifie les parties réelles entre elles et les parties imaginaires entre elles, puis on simplifie en multipliant par $\sqrt{2}$ en haut et en bas.

$6\sqrt{2}\cos\dfrac{\pi}{12} = 3 + 3\sqrt{3}$ et $6\sqrt{2}\sin\dfrac{\pi}{12} = 3\sqrt{3} - 3$.

$$\dfrac{3 + 3\sqrt{3}}{6\sqrt{2}} = \dfrac{1 + \sqrt{3}}{2\sqrt{2}} = \dfrac{(1 + \sqrt{3})\sqrt{2}}{4} = \dfrac{\sqrt{2} + \sqrt{6}}{4}.$$

Conclusion : en identifiant les parties réelles et imaginaires :
$$\cos\dfrac{\pi}{12} = \dfrac{3 + 3\sqrt{3}}{6\sqrt{2}} = \dfrac{\sqrt{2} + \sqrt{6}}{4}, \qquad \sin\dfrac{\pi}{12} = \dfrac{3\sqrt{3} - 3}{6\sqrt{2}} = \dfrac{\sqrt{6} - \sqrt{2}}{4}.$$
