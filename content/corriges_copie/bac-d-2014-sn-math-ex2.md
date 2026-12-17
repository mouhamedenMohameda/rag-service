**1.** On résout chaque équation du second degré avec le discriminant réduit $\Delta' = b'^2 - ac$. S'il est négatif, on l'écrit comme le carré d'un imaginaire pur ; les solutions sont $\dfrac{-b' \pm \delta}{a}$.

Pour $(E_1)$, $b' = -1$ : $\Delta' = (-1)^2 - 17 = -16$. Pour $(E_2)$, $b' = 4$ : $\Delta' = 4^2 - 17 = -1$.

Conclusion : $(E_1)$ : $\Delta' = 1 - 17 = -16 = (4i)^2$, donc $S_1 = \{1 - 4i ;\ 1 + 4i\}$. $(E_2)$ : $\Delta' = 16 - 17 = -1 = i^2$, donc $S_2 = \{-4 - i ;\ -4 + i\}$.

**2) a)** On compare les vecteurs $\overrightarrow{AB}$ et $\overrightarrow{BC}$ par leurs affixes : si l'une est $i$ fois l'autre, ils ont même longueur et forment un angle droit.

$z_B - z_A = 1 - 4i + 4 + i = 5 - 3i$ et $z_C - z_B = 4 + i - 1 + 4i = 3 + 5i$. Or $i(5 - 3i) = 5i + 3 = 3 + 5i$.

Conclusion : on place $A(-4;-1)$, $B(1;-4)$ et $C(4;1)$. $z_B - z_A = 5 - 3i$ et $z_C - z_B = 3 + 5i = i(5 - 3i)$. Donc $BC = BA$ et $(\overrightarrow{AB}, \overrightarrow{BC}) \equiv \dfrac{\pi}{2} \ [2\pi]$ : le triangle $ABC$ est **rectangle isocèle en $B$**.

**b)** On remplace $z$ par $-1 + 4i$, puis on multiplie numérateur et dénominateur par le conjugué du dénominateur, avec $(3 + 5i)(3 - 5i) = 34$.

$-1 + 4i - 1 + 4i = -2 + 8i$ et $-1 + 4i + 4 + i = 3 + 5i$. $(-2 + 8i)(3 - 5i) = -6 + 10i + 24i - 40i^2 = 34 + 34i$.

$\alpha = f(-1 + 4i) = \dfrac{-2 + 8i}{3 + 5i} = \dfrac{(-2 + 8i)(3 - 5i)}{34} = \dfrac{34 + 34i}{34} = 1 + i$.

Conclusion : $\alpha = 1 + i$ ; sous forme trigonométrique : $\alpha = \sqrt{2}\left(\cos\dfrac{\pi}{4} + i\sin\dfrac{\pi}{4}\right)$.

**c)** On reconnaît $z - 1 + 4i = z - z_B$ et $z + 4 + i = z - z_A$ ; le module du quotient est le quotient des distances $\dfrac{MB}{MA}$.

Conclusion : $f(z) = \dfrac{z - z_B}{z - z_A}$, défini pour $M \neq A$. $|f(z)| = 1 \iff MB = MA$ : $\Gamma_1$ est la **médiatrice de $[AB]$**.

**d)** Un argument de $\dfrac{z - z_B}{z - z_A}$ mesure l'angle $(\overrightarrow{MA}, \overrightarrow{MB})$. Un nombre non nul est imaginaire pur si son argument vaut $\dfrac{\pi}{2}$ modulo $\pi$ ; on n'oublie pas le cas $f(z) = 0$.

$f(z) = 0 \iff M = B$. Sinon, $f(z)$ imaginaire pur $\iff$ l'angle $\widehat{AMB}$ est droit $\iff M$ est sur le cercle de diamètre $[AB]$.

Conclusion : $f(z)$ est imaginaire pur $\iff M = B$ ou $(\overrightarrow{MA}, \overrightarrow{MB}) \equiv \dfrac{\pi}{2} \ [\pi]$ : $\Gamma_2$ est le **cercle de diamètre $[AB]$ privé de $A$**.

**3) a)** On applique la relation $z_{n+1} = \dfrac{\alpha}{2}z_n$ avec $\dfrac{\alpha}{2} = \dfrac{1 + i}{2}$, en développant avec $i^2 = -1$.

$(1 + i)(4 + i) = 4 + i + 4i + i^2 = 3 + 5i$ et $(1 + i)(3 + 5i) = 3 + 5i + 3i + 5i^2 = -2 + 8i$.

Conclusion : $\dfrac{\alpha}{2} = \dfrac{1 + i}{2}$, donc
$$z_1 = \dfrac{(1 + i)(4 + i)}{2} = \dfrac{3 + 5i}{2}, \qquad z_2 = \dfrac{(1 + i)(3 + 5i)}{4} = \dfrac{-2 + 8i}{4} = \dfrac{-1 + 4i}{2}.$$

**b)** Le module d'un produit est le produit des modules ; on cherche une relation $V_{n+1} = qV_n$ avec $q$ constant.

$\left|\dfrac{\alpha}{2}\right| = \dfrac{|1 + i|}{2} = \dfrac{\sqrt{2}}{2}$.

Conclusion : $V_{n+1} = |z_{n+1}| = \left|\dfrac{\alpha}{2}\right| |z_n| = \dfrac{\sqrt{2}}{2}V_n$ : $(V_n)$ est géométrique de raison $\dfrac{\sqrt{2}}{2}$ et de premier terme $V_0 = |4 + i| = \sqrt{17}$.

**c)** $OM_k = |z_k| = V_k$, donc $S_n$ est la somme des $n + 1$ premiers termes d'une suite géométrique : $V_0\dfrac{1 - q^{n+1}}{1 - q}$. Pour la limite, on utilise $q^{n+1} \to 0$ quand $0 < q < 1$.

$$S_n = \sqrt{17}\,\dfrac{1 - \left(\frac{\sqrt{2}}{2}\right)^{n+1}}{1 - \frac{\sqrt{2}}{2}}.$$

On simplifie : $\dfrac{1}{1 - \frac{\sqrt{2}}{2}} = \dfrac{2}{2 - \sqrt{2}} = \dfrac{2(2 + \sqrt{2})}{4 - 2} = 2 + \sqrt{2}$.

Conclusion : comme $0 < \dfrac{\sqrt{2}}{2} < 1$ : $\lim\limits_{n \to +\infty} S_n = \dfrac{\sqrt{17}}{1 - \frac{\sqrt{2}}{2}} = \dfrac{2\sqrt{17}}{2 - \sqrt{2}} = \sqrt{17}\,(2 + \sqrt{2}) \approx 14{,}08$.
