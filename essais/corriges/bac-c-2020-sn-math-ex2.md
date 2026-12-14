**1)** On vérifie que $-i$ est racine, puis on factorise $P(z)$ par $(z+i)$ pour se ramener à une équation du second degré. Avec $(-i)^2=-1$ et $(-i)^3=i$ :
$$P(-i) = i + (1 - 2i)(-1) + i(5 + 3i) + 4 - 8i = i - 1 + 2i + 5i - 3 + 4 - 8i = 0.$$

Par identification des coefficients (ou division) :
$$P(z) = (z + i)\big(z^2 + (1 - 3i)z - 8 - 4i\big).$$

On résout le facteur du second degré ; son discriminant est $\Delta = (1 - 3i)^2 + 4(8 + 4i) = -8-6i+32+16i = 24 + 10i = (5 + i)^2$ (car $(5+i)^2=25-1+10i$).

Racines $\dfrac{-1 + 3i \pm (5 + i)}{2}$ : $2 + 2i$ et $-3 + i$.

Conclusion : $S = \{\,-i \ ;\ 2 + 2i \ ;\ -3 + i\,\}$.

**2) a)** On range les solutions par module croissant pour nommer les points, puis on calcule les trois longueurs du triangle. $|{-i}| = 1 < |2 + 2i| = 2\sqrt{2} < |{-3 + i}| = \sqrt{10}$ : $z_B = -i$, $z_A = 2 + 2i$, $z_C = -3 + i$.

Les longueurs sont les modules des différences :
$$BA = |2 + 3i| = \sqrt{13},\quad BC = |{-3 + 2i}| = \sqrt{13},\quad AC = |{-5 - i}| = \sqrt{26}.$$
On a $BA = BC$ et $BA^2 + BC^2 = 13+13 = 26 = AC^2$ (réciproque de Pythagore).

Conclusion : $ABC$ est **rectangle isocèle en $B$**.

**b)** L'affixe du barycentre est la moyenne pondérée des affixes, la somme des coefficients étant $9-2+6=13\neq0$ :
$$z_G = \dfrac{9(2 + 2i) - 2(-i) + 6(-3 + i)}{13} = \dfrac{18+18i+2i-18+6i}{13} = \dfrac{26i}{13} = 2i.$$

Conclusion : $z_G=2i$, donc $G(0\,;2)$ se place sur l'axe des ordonnées.

**c)** On réduit la somme pondérée à l'aide du barycentre $G$ (somme des coefficients $13\neq0$) :
$$9MA^2 - 2MB^2 + 6MC^2 = 13MG^2 + 9GA^2 - 2GB^2 + 6GC^2.$$
Avec $GA^2 = |2|^2 = 4$, $GB^2 = |{-3i}|^2 = 9$, $GC^2 = |{-3-i}|^2 = 10$, la constante vaut $36 - 18 + 60 = 78$.

Donc $13MG^2 + 78 = 195 \iff MG^2 = 9 \iff MG=3$.

Conclusion : $E$ est le **cercle de centre $G(0;2)$ et de rayon $3$**.

**d)** Ici la somme des coefficients est nulle ($3-5+2=0$) : il n'y a pas de barycentre, on calcule en coordonnées avec $M(x;y)$, $A(2;2)$, $B(0;-1)$, $C(-3;1)$. Les termes en $x^2+y^2$ s'annulent ($3-5+2=0$), et il reste :
$$3MA^2 - 5MB^2 + 2MC^2 = 3\big(-4x-4y+8\big) - 5\big(2y+1\big) + 2\big(6x-2y+10\big) = 39 - 26y.$$

Donc $39 - 26y = 65 \iff y = -1$.

Conclusion : $F$ est la **droite d'équation $y = -1$** (horizontale, passant par $B$).

**e)** On compare la distance du centre du cercle à la droite avec le rayon. La distance de $G(0;2)$ à la droite $y=-1$ vaut $|2-(-1)|=3$, égale au rayon de $E$.

Conclusion : la droite $F$ est **tangente** au cercle $E$, au point $(0;-1)$, c'est-à-dire en $B$.

**3) a)** On cherche les points invariants en résolvant $z'=z$ :
$$z' = z \iff mz + (2-2m)i = z \iff (m - 1)z = -(2 - 2m)i = 2(m - 1)i.$$

On discute selon que le coefficient $m-1$ est nul ou non :

- Si $m \neq 1$ : une seule solution $z = 2i$ (le point $G$) ;
- Si $m = 1$ : tout $z$ est solution ($f$ est l'identité).

Conclusion : pour $m\neq1$, $f$ a pour seul point invariant $G$ ; pour $m=1$, tous les points sont invariants.

**b)** On traduit $f(B)=A$ avec $z_B=-i$ et $z_A=2+2i$ :
$$f(B) = A \iff -mi + (2 - 2m)i = 2 + 2i \iff -3mi = 2 \iff m = \dfrac{2}{-3i} = \dfrac{2i}{3}.$$

Alors $f : z' = \dfrac{2}{3}i\,z + \left(2 - \dfrac{4i}{3}\right)i$. Une écriture $z'=az+b$ avec $a\neq0$, $a\neq1$ est une similitude directe de rapport $|a|$ et d'angle $\arg a$ ; ici $\dfrac{2}{3}i = \dfrac{2}{3}e^{i\pi/2}$ et son centre est le point invariant trouvé en a).

Conclusion : $f$ est la **similitude directe de centre $G(2i)$, de rapport $\dfrac{2}{3}$ et d'angle $\dfrac{\pi}{2}$**.
