On prend $a$ comme unité et le repère orthonormé direct d'origine $A$ et d'axe $(AB)$. On note $w = e^{i\frac{\pi}{3}}$. Les affixes sont : $z_A = 0$, $z_B = 1$, $z_C = w$, $z_G = \dfrac{1}{2} + i\dfrac{\sqrt{3}}{6}$, $z_I = \dfrac{3}{4} + i\dfrac{\sqrt{3}}{4}$, $z_J = \dfrac{1}{4} + i\dfrac{\sqrt{3}}{4}$, $z_K = \dfrac{1}{2}$, et $z_E = 2z_I - z_K = 1 + i\dfrac{\sqrt{3}}{2}$. Le vecteur $\overrightarrow{BE}$ a pour affixe $i\dfrac{\sqrt{3}}{2}$ : $(BE)$ est perpendiculaire à $(AB)$ et $BE = \dfrac{\sqrt{3}}{2}a$.

**1)** On trace le triangle équilatéral $ABC$, son centre $G$, les milieux $I$, $J$, $K$ et le point $E$, situé au-dessus de $B$. Comme $I$ est à la fois le milieu de $[KE]$ et de $[BC]$, les diagonales de $KBEC$ se coupent en leur milieu : $KBEC$ est un parallélogramme.

**2. a)** On rappelle qu'il existe une unique rotation envoyant $B$ sur $I$ et $J$ sur $A$ si et seulement si $BJ = IA$, $B \neq J$ et $\overrightarrow{BJ} \neq \overrightarrow{IA}$.

- $[BJ]$ et $[AI]$ sont deux médianes du triangle équilatéral, donc $BJ = IA = \dfrac{\sqrt{3}}{2}a$ ;
- en complexes :

$$\dfrac{z_A - z_I}{z_J - z_B} = \dfrac{-\frac{3}{4} - i\frac{\sqrt{3}}{4}}{-\frac{3}{4} + i\frac{\sqrt{3}}{4}} = e^{i\frac{\pi}{3}} \neq 1.$$

Conclusion : **il existe une unique rotation $r_1$, d'angle $\dfrac{\pi}{3}$**, telle que $r_1(B) = I$ et $r_1(J) = A$.

**b)** Les triangles $KBI$ et $KJA$ sont équilatéraux de côté $\dfrac{a}{2}$ (théorème des milieux). Donc $KB = KI$, $KJ = KA$, et $\left(\overrightarrow{KB}, \overrightarrow{KI}\right) = \left(\overrightarrow{KJ}, \overrightarrow{KA}\right) = \dfrac{\pi}{3}$. La rotation de centre $K$ et d'angle $\dfrac{\pi}{3}$ envoie donc $B$ sur $I$ et $J$ sur $A$ ; par unicité, c'est $r_1$.

Conclusion : **$r_1$ est la rotation de centre $K$ et d'angle $\dfrac{\pi}{3}$** ; $r_1(z) = w\left(z - \dfrac{1}{2}\right) + \dfrac{1}{2}$.

**3. a)** $r_2(J) = t\big(r_1(J)\big) = t(A) = J$, car $t$ est la translation de vecteur $\overrightarrow{AJ}$.

La composée d'une rotation d'angle $\dfrac{\pi}{3}$ et d'une translation est une rotation de même angle $\dfrac{\pi}{3}$ ; son centre est son unique point fixe.

Conclusion : $r_2(J) = J$, et **$r_2$ est la rotation de centre $J$ et d'angle $\dfrac{\pi}{3}$**.

**b)** On rappelle qu'une rotation de centre $\Omega$ et d'angle $\theta$ s'écrit $s_{D_2} \circ s_{D_1}$ pour deux droites passant par $\Omega$ telles que l'angle de $D_1$ à $D_2$ vaille $\dfrac{\theta}{2}$.

*Droite $\Delta_1$.* Elle passe par $K$ et l'angle de $\Delta_1$ à $(KC)$ vaut $\dfrac{\pi}{6}$. Comme $(KC) \perp (AB)$, $\Delta_1$ fait un angle de $\dfrac{\pi}{3}$ avec $(AB)$ : elle est parallèle à $(AC)$. La droite des milieux $(KI)$ passe par $K$ et est parallèle à $(AC)$ : **$\Delta_1 = (KI)$**.

*Droite $\Delta_2$.* Elle passe par $J$ et l'angle de $\Delta_2$ à $(JC) = (AC)$ vaut $\dfrac{\pi}{6}$ : $\Delta_2$ fait l'angle $\dfrac{\pi}{6}$ avec $(AB)$. Or $\overrightarrow{JE}$ a pour affixe $\dfrac{3}{4} + i\dfrac{\sqrt{3}}{4} = \dfrac{\sqrt{3}}{2}e^{i\frac{\pi}{6}}$ : **$\Delta_2 = (JE)$**.

*Expression de $f$.*

$$f = s_{(JC)} \circ s_{(JE)} \circ s_{(KE)} = r_2 \circ s_{(KE)} = t \circ r_1 \circ s_{(KE)} = t \circ s_{(KC)} \circ s_{(KI)} \circ s_{(KE)}.$$

Or $K$, $I$, $E$ sont alignés ($I$ est le milieu de $[KE]$), donc $(KI) = (KE)$ et $s_{(KI)} \circ s_{(KE)} = \text{Id}$.

Conclusion : **$f = t_{\overrightarrow{AJ}} \circ s_{(KC)}$**.

**c)** *Image du triangle.* $(KC)$ est la médiatrice de $[AB]$ et un axe de symétrie du triangle : $s_{(KC)}$ échange $A$ et $B$, échange $I$ et $J$, et fixe $K$ et $C$. Puis on applique $t$, en utilisant $\overrightarrow{AJ} = \overrightarrow{JC} = \overrightarrow{KI}$ :

- $f(B) = t(A) = J$ ;
- $f(I) = t(J) = C$ ;
- $f(K) = t(K) = I$.

Donc **$f(BIK) = JCI$**.

*Nature.* $f$ est un antidéplacement (composée d'une réflexion et d'une translation). En complexes, $f(z) = -\bar z + \dfrac{5}{4} + i\dfrac{\sqrt{3}}{4}$ et

$$f \circ f(z) = z + i\dfrac{\sqrt{3}}{2},$$

c'est-à-dire que $f \circ f$ est la translation de vecteur $\overrightarrow{KC}$. Un antidéplacement dont le carré est une translation non nulle est une symétrie glissante, de vecteur la moitié de ce vecteur : $\vec u = \dfrac{1}{2}\overrightarrow{KC}$.

*Axe.* L'axe d'une symétrie glissante contient le milieu de tout segment $[M\,f(M)]$ : il passe par le milieu $L$ de $[K\,f(K)] = [KI]$ (qui est aussi le milieu de $[B\,f(B)] = [BJ]$), et il est parallèle à $\vec u$, donc perpendiculaire à $(AB)$.

Conclusion : **$f$ est une symétrie glissante ; forme réduite $f = t_{\frac{1}{2}\overrightarrow{KC}} \circ s_D$, où $D$ est la perpendiculaire à $(AB)$ passant par le milieu $L$ de $[KI]$.**

**4. a)** Étant donnés deux points distincts $E$, $C$ et deux points distincts $I$, $G$, il existe une unique similitude directe envoyant $E$ sur $I$ et $C$ sur $G$. Ici $E \neq C$ et $I \neq G$.

Conclusion : $s$ existe et est unique.

**b)** Le quotient $\dfrac{z_G - z_I}{z_C - z_E}$ donne le rapport (module) et l'angle (argument) de $s$ :

$$\dfrac{z_G - z_I}{z_C - z_E} = \dfrac{-\frac{1}{4} - i\frac{\sqrt{3}}{12}}{-\frac{1}{2}} = \dfrac{1}{2} + i\dfrac{\sqrt{3}}{6} = \dfrac{\sqrt{3}}{3}e^{i\frac{\pi}{6}}.$$

Conclusion : **angle $\dfrac{\pi}{6}$, rapport $\dfrac{\sqrt{3}}{3}$**.

**c)** *Cercles.* Soit $\Omega$ le centre de $s$ : $\left(\overrightarrow{\Omega C}, \overrightarrow{\Omega G}\right) = \dfrac{\pi}{6}$ et $\left(\overrightarrow{\Omega E}, \overrightarrow{\Omega I}\right) = \dfrac{\pi}{6}$. D'autre part :

- $\left(\overrightarrow{BC}, \overrightarrow{BG}\right) = \dfrac{\pi}{6}$, car $(BG)$ est la bissectrice de l'angle $\widehat{ABC}$ ;
- $\left(\overrightarrow{BE}, \overrightarrow{BI}\right) = \dfrac{\pi}{6}$, car $\overrightarrow{BE}$ est perpendiculaire à $(AB)$ et $\left(\overrightarrow{BA}, \overrightarrow{BC}\right) = -\dfrac{\pi}{3}$.

D'après le **théorème de l'angle inscrit**, $\Omega$ et $B$ voient $[CG]$ sous le même angle, donc $\Omega$ est sur le cercle circonscrit à $BCG$ ; de même pour $[EI]$ et le cercle circonscrit à $BEI$.

*Le centre est $B$.* Ces deux cercles passent par $B$. La similitude de centre $B$, de rapport $\dfrac{\sqrt{3}}{3}$ et d'angle $\dfrac{\pi}{6}$ envoie $E$ sur $I$, car $\dfrac{BI}{BE} = \dfrac{1/2}{\sqrt{3}/2} = \dfrac{\sqrt{3}}{3}$ et $\left(\overrightarrow{BE}, \overrightarrow{BI}\right) = \dfrac{\pi}{6}$. Elle a le même rapport et le même angle que $s$ et coïncide avec $s$ en $E$ : c'est $s$.

Conclusion : $\Omega$ est sur les deux cercles, et **le centre de $s$ est $B$**.

**5. a)** Une similitude transforme un cercle en un cercle, et l'image d'un diamètre est un diamètre. $\Gamma$ a pour diamètre $[BC]$, et $s(B) = B$, $s(C) = G$.

Conclusion : **$\Gamma'$ est le cercle de diamètre $[BG]$**.

**b)** *$K$ est sur $\Gamma$* : $(CK)$ est une hauteur du triangle équilatéral, donc $\widehat{BKC}$ est droit.

*Angles.* La similitude $s$ de centre $B$ envoie $C$ sur $G$ et $M$ sur $M'$ : les triangles $BCG$ et $BMM'$ sont directement semblables, d'où

$$\left(\overrightarrow{MB}, \overrightarrow{MM'}\right) = \left(\overrightarrow{CB}, \overrightarrow{CG}\right).$$

Comme $G \in (CK)$, $\left(\overrightarrow{CB}, \overrightarrow{CG}\right) = \left(\overrightarrow{CB}, \overrightarrow{CK}\right)$, et par le théorème de l'angle inscrit dans $\Gamma$ :

$$\left(\overrightarrow{CB}, \overrightarrow{CK}\right) = \left(\overrightarrow{MB}, \overrightarrow{MK}\right) \pmod \pi.$$

Donc $\left(\overrightarrow{MB}, \overrightarrow{MM'}\right) = \left(\overrightarrow{MB}, \overrightarrow{MK}\right) \pmod \pi$ : les droites $(MM')$ et $(MK)$ sont confondues.

Conclusion : **$M$, $M'$ et $K$ sont alignés**.

**c)** Le triangle $BCG$ est isocèle en $G$ ($GB = GC$, car $G$ est le centre du cercle circonscrit à $ABC$). Le triangle $BMM'$, directement semblable à $BCG$, est donc isocèle en $M'$ : $M'B = M'M$, et $M'$ est sur la médiatrice de $[BM]$.

Conclusion : **programme : tracer la droite $(MK)$ et la médiatrice de $[BM]$ ; $M'$ est leur point d'intersection** (il est aussi sur le cercle $\Gamma'$ de diamètre $[BG]$).

**6. a)** On place $M_0 = E$, puis $M_1 = s(E) = I$. Chaque point suivant s'obtient à partir du précédent en tournant de $\dfrac{\pi}{6}$ autour de $B$ et en multipliant la distance à $B$ par $\dfrac{\sqrt{3}}{3}$. La ligne brisée $M_0M_1M_2M_3$ s'enroule ainsi vers $B$.

**b)** *Suite des longueurs.* Une similitude de rapport $\dfrac{\sqrt{3}}{3}$ multiplie les distances par $\dfrac{\sqrt{3}}{3}$, donc

$$M_{k+1}M_{k+2} = s(M_k)\,s(M_{k+1}) = \dfrac{\sqrt{3}}{3}\,M_kM_{k+1}.$$

Les longueurs forment une suite géométrique de raison $q = \dfrac{\sqrt{3}}{3}$ et de premier terme $M_0M_1 = EI = \dfrac{a}{2}$ (car $EI = KI = \dfrac{a}{2}$).

*Somme.* $S_n$ est la somme des $n + 1$ premiers termes :

Conclusion :

$$S_n = \dfrac{a}{2} \cdot \dfrac{1 - q^{n+1}}{1 - q} = \dfrac{a}{2} \cdot \dfrac{1 - \left(\frac{\sqrt{3}}{3}\right)^{n+1}}{1 - \frac{\sqrt{3}}{3}}.$$

**c)** Comme $0 < q < 1$, $q^{n+1} \to 0$. Donc

$$\lim_{n \to +\infty} S_n = \dfrac{a}{2} \cdot \dfrac{1}{1 - \frac{\sqrt{3}}{3}} = \dfrac{a\sqrt{3}}{2(\sqrt{3} - 1)} = \dfrac{(3 + \sqrt{3})a}{4},$$

en multipliant numérateur et dénominateur par $\sqrt{3} + 1$.

Conclusion : **la longueur de la ligne brisée $M_0M_1 \ldots M_n$, qui s'enroule autour de $B$, reste finie : elle tend vers $\dfrac{(3 + \sqrt{3})a}{4}$.**

**d)** *Point $M_{1960}$.* $M_{1960} = s^{1956}(M_4)$, et $s^{1956}$ est la similitude de centre $B$, de rapport $q^{1956} > 0$ et d'angle

$$\dfrac{1956\pi}{6} = 326\pi \equiv 0 \pmod{2\pi}.$$

C'est donc une homothétie de centre $B$ et de rapport positif : $B$, $M_4$ et $M_{1960}$ sont alignés, **$M_{1960} \in (BM_4)$**.

*Point $M_{2012}$.* $\left(\overrightarrow{BE}, \overrightarrow{BM_{2012}}\right) = \dfrac{2012\pi}{6} = 335\pi + \dfrac{\pi}{3} \equiv \dfrac{4\pi}{3} \pmod{2\pi}$. Comme $\overrightarrow{BE}$ a pour argument $\dfrac{\pi}{2}$, $\overrightarrow{BM_{2012}}$ a pour argument $\dfrac{\pi}{2} + \dfrac{4\pi}{3} \equiv -\dfrac{\pi}{6}$. Or $\overrightarrow{BG}$ a pour affixe $-\dfrac{1}{2} + i\dfrac{\sqrt{3}}{6}$, d'argument $\dfrac{5\pi}{6} = -\dfrac{\pi}{6} + \pi$. Les deux vecteurs ont des arguments égaux modulo $\pi$ : ils sont colinéaires.

Conclusion : **$M_{1960} \in (BM_4)$ et $M_{2012} \in (BG)$**.
