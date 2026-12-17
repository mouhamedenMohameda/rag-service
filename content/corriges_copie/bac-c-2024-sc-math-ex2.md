**1.** *Continuité en $0^+$.* Pour $x > 0$, $f(x) = x^2 - x^2\ln x = x^2 - x \times (x\ln x)$. On sait que $\lim\limits_{x \to 0^+} x\ln x = 0$ (croissance comparée), donc $\lim\limits_{x \to 0^+} x^2\ln x = 0$, et

$$\lim\limits_{x \to 0^+} f(x) = 0 - 0 = 0 = f(0).$$

Donc $f$ est continue à droite en $0$.

*Dérivabilité en $0^+$.* On étudie le taux d'accroissement : pour $x > 0$,

$$\dfrac{f(x) - f(0)}{x - 0} = \dfrac{x^2(1 - \ln x)}{x} = x - x\ln x \xrightarrow[x \to 0^+]{} 0 - 0 = 0.$$

La limite est finie, donc $f$ est dérivable à droite en $0$, avec $f'_d(0) = 0$.

Conclusion : $f$ est continue et dérivable à droite en $0$, et $(\Gamma)$ admet en $O$ une demi-tangente horizontale.

**2. a)** Quand $x \to +\infty$ : $x^2 \to +\infty$ et $\ln x \to +\infty$, donc $1 - \ln x \to -\infty$. Par produit :

$$\lim\limits_{x \to +\infty} f(x) = -\infty.$$

De même $\dfrac{f(x)}{x} = x\,(1 - \ln x)$, produit d'un facteur qui tend vers $+\infty$ et d'un facteur qui tend vers $-\infty$ :

$$\lim\limits_{x \to +\infty} \dfrac{f(x)}{x} = -\infty.$$

*Interprétation graphique* : $(\Gamma)$ admet en $+\infty$ une branche parabolique de direction l'axe $(Oy)$.

**b)** Sur $]0 ; +\infty[$, $f$ est dérivable comme produit de fonctions dérivables. Avec $(uv)' = u'v + uv'$, $u(x) = x^2$ et $v(x) = 1 - \ln x$, $v'(x) = -\dfrac{1}{x}$ :

$$f'(x) = 2x\,(1 - \ln x) + x^2 \times \left(-\dfrac{1}{x}\right) = 2x - 2x\ln x - x = x\,(1 - 2\ln x).$$

Pour $x > 0$, $f'(x)$ a le signe de $1 - 2\ln x$. Or

$$1 - 2\ln x > 0 \iff \ln x < \dfrac{1}{2} \iff x < e^{1/2} = \sqrt{e},$$

car la fonction exponentielle est strictement croissante. Donc $f'(x) > 0$ sur $\left]0 ; \sqrt{e}\right[$, $f'(\sqrt{e}) = 0$ et $f'(x) < 0$ sur $\left]\sqrt{e} ; +\infty\right[$.

Le maximum vaut

$$f(\sqrt{e}) = \left(\sqrt{e}\right)^2\left(1 - \ln\sqrt{e}\right) = e\left(1 - \dfrac{1}{2}\right) = \dfrac{e}{2}.$$

| $x$ | $0$ | | $\sqrt{e}$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | $0$ | $+$ | $0$ | $-$ | |
| $f(x)$ | $0$ | ↗ | $\frac{e}{2}$ | ↘ | $-\infty$ |

**3.** On résout $f(x) = 0$ sur $[0 ; +\infty[$. On a $f(0) = 0$, et pour $x > 0$, $x^2 \neq 0$, donc

$$f(x) = 0 \iff 1 - \ln x = 0 \iff \ln x = 1 \iff x = e.$$

Conclusion : $(\Gamma)$ coupe l'axe $(Ox)$ en $O(0 ; 0)$ et au point $(e ; 0)$.

*Construction* : $(\Gamma)$ part de $O$ avec une demi-tangente horizontale, monte jusqu'au maximum $\left(\sqrt{e} ; \dfrac{e}{2}\right)$ (avec $\sqrt{e} \approx 1{,}65$ et $\dfrac{e}{2} \approx 1{,}36$), coupe $(Ox)$ en $(e ; 0)$ avec $e \approx 2{,}72$, puis descend vers $-\infty$ en suivant la direction de $(Oy)$.

**4. a)** $h$ est la restriction de $f$ à $I = \left]\sqrt{e} ; +\infty\right[$. Sur cet intervalle, $h$ est continue (car dérivable) et strictement décroissante (question 2. b)). D'après le **théorème de la bijection**, $h$ réalise une bijection de $I$ sur

$$h(I) = \left]\lim\limits_{x \to +\infty} h(x) ; h(\sqrt{e})\right[ = \left]-\infty ; \dfrac{e}{2}\right[.$$

Conclusion : $h$ admet une réciproque $h^{-1}$, définie sur $\left]-\infty ; \dfrac{e}{2}\right[$ et à valeurs dans $\left]\sqrt{e} ; +\infty\right[$.

**b)** Une bijection et sa réciproque ont le même sens de variation : $h^{-1}$ est strictement décroissante sur $\left]-\infty ; \dfrac{e}{2}\right[$. Ses limites s'obtiennent en échangeant les rôles de $x$ et de $y$ dans le tableau de $h$.

| $x$ | $-\infty$ | | $\frac{e}{2}$ |
|---|---|---|---|
| $h^{-1}(x)$ | $+\infty$ | ↘ | $\sqrt{e}$ |

*Courbe* : dans un repère orthonormé, la courbe de $h^{-1}$ est la symétrique de celle de $h$ par rapport à la droite d'équation $y = x$. Elle passe par $(0 ; e)$, symétrique de $(e ; 0)$, admet en $-\infty$ une branche parabolique de direction $(Ox)$ (symétrique de la direction $(Oy)$), et se termine au voisinage du point $\left(\dfrac{e}{2} ; \sqrt{e}\right)$, non atteint, avec une tangente verticale (symétrique de la tangente horizontale de $h$ en $\sqrt{e}$).
