**1. a)** *Coordonnées des vecteurs* (on soustrait les coordonnées de l'origine à celles de l'extrémité) :

$$\overrightarrow{AB} = (1 ; 1 ; -2), \qquad \overrightarrow{AC} = (2 ; 0 ; 1), \qquad \overrightarrow{DE} = (1 ; -5 ; -2).$$

*Vecteur normal.* Un vecteur est normal à un plan s'il est orthogonal à deux vecteurs non colinéaires de ce plan. On calcule les produits scalaires :

$$\overrightarrow{DE} \cdot \overrightarrow{AB} = 1 - 5 + 4 = 0, \qquad \overrightarrow{DE} \cdot \overrightarrow{AC} = 2 + 0 - 2 = 0.$$

$\overrightarrow{AB}$ et $\overrightarrow{AC}$ ne sont pas colinéaires (la deuxième coordonnée de $\overrightarrow{AC}$ est nulle, pas celle de $\overrightarrow{AB}$).

Conclusion : $\overrightarrow{DE}$ est **normal** au plan $(ABC)$.

**b)** Un plan de vecteur normal $\vec{n}(a ; b ; c)$ a une équation de la forme $ax + by + cz + d = 0$. Avec $\overrightarrow{DE}(1 ; -5 ; -2)$ : $(ABC) : x - 5y - 2z + d = 0$. Le point $A(2 ; 1 ; 3)$ appartient au plan :

$$2 - 5 - 6 + d = 0 \iff d = 9.$$

*Vérification* : $B$ : $3 - 10 - 2 + 9 = 0$ ; $C$ : $4 - 5 - 8 + 9 = 0$.

Conclusion : $(ABC)$ a pour équation **$x - 5y - 2z + 9 = 0$**.

**c)** La droite $(DE)$ passe par $D(5 ; 3 ; -2)$ et a pour vecteur directeur $\overrightarrow{DE}(1 ; -5 ; -2)$. Un point $M(x ; y ; z)$ est sur $(DE)$ si et seulement s'il existe $t$ réel tel que $\overrightarrow{DM} = t\,\overrightarrow{DE}$.

Conclusion :

$$(DE) : \begin{cases} x = 5 + t \\ y = 3 - 5t \\ z = -2 - 2t \end{cases}, \quad t \in \mathbb{R}.$$

**d)** *Projeté orthogonal.* $(DE)$ est orthogonale au plan $(ABC)$ (1. a) et passe par $D$ : c'est la perpendiculaire au plan issue de $D$, donc $F = (DE) \cap (ABC)$. On remplace la représentation paramétrique dans l'équation du plan :

$$(5 + t) - 5(3 - 5t) - 2(-2 - 2t) + 9 = 5 + t - 15 + 25t + 4 + 4t + 9 = 30t + 3 = 0,$$

donc $t = -\dfrac{1}{10}$, et

$$F\left(5 - \dfrac{1}{10} ; 3 + \dfrac{1}{2} ; -2 + \dfrac{1}{5}\right) = \left(\dfrac{49}{10} ; \dfrac{7}{2} ; -\dfrac{9}{5}\right).$$

*Réel $k$.* Sur la droite, $D$ correspond à $t = 0$, $E$ à $t = 1$ et $F$ à $t = -\dfrac{1}{10}$. Donc

$$\overrightarrow{DF} = -\dfrac{1}{10}\overrightarrow{DE}, \qquad \overrightarrow{EF} = \left(-\dfrac{1}{10} - 1\right)\overrightarrow{DE} = -\dfrac{11}{10}\overrightarrow{DE} = 11\,\overrightarrow{DF}.$$

Conclusion : **$F\left(\dfrac{49}{10} ; \dfrac{7}{2} ; -\dfrac{9}{5}\right)$** et **$k = 11$**.

**2. a)** *Aire de la base.* Le produit vectoriel donne $\overrightarrow{AB} \wedge \overrightarrow{AC} = (1 \times 1 - (-2) \times 0 ; -2 \times 2 - 1 \times 1 ; 1 \times 0 - 1 \times 2) = (1 ; -5 ; -2)$, de norme $\sqrt{1 + 25 + 4} = \sqrt{30}$. L'aire du triangle $ABC$ est la moitié de cette norme : $\dfrac{\sqrt{30}}{2}$.

*Hauteur.* La hauteur issue de $D$ est la distance de $D$ au plan $(ABC)$ :

$$DF = \dfrac{|5 - 15 + 4 + 9|}{\sqrt{1 + 25 + 4}} = \dfrac{3}{\sqrt{30}} = \dfrac{\sqrt{30}}{10}.$$

*Volume.*

$$V = \dfrac{1}{3} \times \dfrac{\sqrt{30}}{2} \times \dfrac{3}{\sqrt{30}} = \dfrac{1}{2}.$$

(Contrôle par le produit mixte : $V = \dfrac{1}{6}\left|\left(\overrightarrow{AB} \wedge \overrightarrow{AC}\right) \cdot \overrightarrow{AD}\right| = \dfrac{|3 - 10 + 10|}{6} = \dfrac{1}{2}$, avec $\overrightarrow{AD} = (3 ; 2 ; -5)$.)

Conclusion : $V = \dfrac{1}{2}$ unité de volume.

**b)** *Ensemble $\Gamma_1$.* La somme des coefficients vaut $11 - 1 = 10 \neq 0$. D'après 1. d), $\overrightarrow{EF} = 11\overrightarrow{DF}$, soit $11\overrightarrow{FD} - \overrightarrow{FE} = \vec{0}$ : $F$ est le barycentre de $\{(D, 11) ; (E, -1)\}$. En introduisant $F$ dans chaque distance, les doubles produits s'annulent et

$$11MD^2 - ME^2 = 10MF^2 + 11FD^2 - FE^2.$$

Avec $FD^2 = \dfrac{1}{100}DE^2 = \dfrac{30}{100} = \dfrac{3}{10}$ et $FE^2 = \dfrac{121}{100}DE^2 = \dfrac{363}{10}$ :

$$11FD^2 - FE^2 = \dfrac{33 - 363}{10} = -33.$$

L'équation devient $10MF^2 - 33 = -30$, soit $MF^2 = \dfrac{3}{10}$.

*Ensemble $\Gamma_2$.* Avec $M(x ; y ; z)$, on développe : les termes $x^2$, $y^2$, $z^2$ s'éliminent et

$$MD^2 - ME^2 = 2x - 10y - 4z + (25 + 9 + 4) - (36 + 4 + 16) = 2(x - 5y - 2z) - 18.$$

Donc $MD^2 - ME^2 = -36 \iff 2(x - 5y - 2z) = -18 \iff x - 5y - 2z + 9 = 0$.

Conclusion : **$\Gamma_1$ est la sphère de centre $F$ et de rayon $\sqrt{\dfrac{3}{10}} = FD$** (elle passe par $D$) ; **$\Gamma_2$ est le plan $(ABC)$** (plan orthogonal à $(DE)$ contenant $F$).
