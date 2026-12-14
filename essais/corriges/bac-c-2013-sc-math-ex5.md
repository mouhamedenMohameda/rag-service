**1. a)** On veut vérifier deux nouvelles écritures de $f(x)$. Pour cela, on réduit chaque expression au même dénominateur $e^x + 1$, qui est strictement positif pour tout réel $x$.

Première écriture :
$$-1 + \dfrac{2e^x}{e^x + 1} = \dfrac{-(e^x + 1) + 2e^x}{e^x + 1} = \dfrac{-e^x - 1 + 2e^x}{e^x + 1} = \dfrac{e^x - 1}{e^x + 1}.$$

Deuxième écriture :
$$1 - \dfrac{2}{e^x + 1} = \dfrac{(e^x + 1) - 2}{e^x + 1} = \dfrac{e^x - 1}{e^x + 1}.$$

Conclusion : pour tout réel $x$, $f(x) = -1 + \dfrac{2e^x}{e^x + 1} = 1 - \dfrac{2}{e^x + 1} = \dfrac{e^x - 1}{e^x + 1}$.

**b)** On cherche les limites de $f$ aux bornes de $\mathbb{R}$ ; on choisit à chaque fois l'écriture la plus commode.

En $-\infty$ : on sait que $\displaystyle\lim_{x \to -\infty} e^x = 0$, donc le numérateur tend vers $-1$ et le dénominateur vers $1$ :
$$\lim_{x \to -\infty} f(x) = \dfrac{0 - 1}{0 + 1} = -1.$$

En $+\infty$ : on utilise $f(x) = 1 - \dfrac{2}{e^x + 1}$. Comme $\displaystyle\lim_{x \to +\infty} e^x = +\infty$, on a $\dfrac{2}{e^x + 1} \to 0$, donc
$$\lim_{x \to +\infty} f(x) = 1.$$

Interprétation graphique : la droite d'équation $y = -1$ est asymptote horizontale à $C$ en $-\infty$, et la droite d'équation $y = 1$ est asymptote horizontale à $C$ en $+\infty$.

Conclusion : $\displaystyle\lim_{x \to -\infty} f(x) = -1$ et $\displaystyle\lim_{x \to +\infty} f(x) = 1$ ; les droites $y = -1$ et $y = 1$ sont asymptotes à $C$.

**2. a)** Pour dresser le tableau de variation, on étudie le signe de $f'$. La fonction $f$ est dérivable sur $\mathbb{R}$ comme somme d'une constante et du quotient $x \mapsto \dfrac{2e^x}{e^x + 1}$ de fonctions dérivables dont le dénominateur ne s'annule pas.

On dérive $f(x) = 1 - \dfrac{2}{e^x + 1}$ avec la formule $\left(\dfrac{1}{u}\right)' = -\dfrac{u'}{u^2}$, où $u(x) = e^x + 1$ et $u'(x) = e^x$ :
$$f'(x) = -2 \times \left(-\dfrac{e^x}{(e^x + 1)^2}\right) = \dfrac{2e^x}{(e^x + 1)^2}.$$

Comme $e^x > 0$ et $(e^x + 1)^2 > 0$, on a $f'(x) > 0$ pour tout réel $x$ : $f$ est strictement croissante sur $\mathbb{R}$. De plus $f(0) = \dfrac{1 - 1}{1 + 1} = 0$ et $f'(0) = \dfrac{2}{4} = \dfrac{1}{2}$.

| $x$ | $-\infty$ | | $0$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $+$ | $\frac{1}{2}$ | $+$ | |
| $f(x)$ | $-1$ | $\nearrow$ | $0$ | $\nearrow$ | $1$ |

Conclusion : $f'(x) = \dfrac{2e^x}{(e^x + 1)^2} > 0$, donc $f$ est strictement croissante de $-1$ à $1$, avec $f(0) = 0$.

**b)** Pour tracer $C$, on rassemble les éléments utiles.

- Symétrie : pour tout réel $x$, $f(-x) = \dfrac{e^{-x} - 1}{e^{-x} + 1}$ ; en multipliant numérateur et dénominateur par $e^x$, on obtient $f(-x) = \dfrac{1 - e^x}{1 + e^x} = -f(x)$. La fonction $f$ est impaire, donc $C$ est symétrique par rapport à l'origine $O$.
- Tangente en $O$ : elle a pour coefficient directeur $f'(0) = \dfrac{1}{2}$, donc pour équation $y = \dfrac{1}{2}x$.
- Asymptotes : $y = -1$ en $-\infty$ et $y = 1$ en $+\infty$.

Conclusion : la courbe $C$ passe par $O$ avec la pente $\dfrac{1}{2}$, est symétrique par rapport à $O$ et reste comprise entre les deux asymptotes $y = -1$ et $y = 1$.

**c)** On cherche l'aire du domaine limité par $C$, l'axe des abscisses et les droites $x = 0$ et $x = \ln a$.

Comme $a > 1$, on a $\ln a > 0$. La fonction $f$ est croissante et $f(0) = 0$, donc $f(x) \geq 0$ sur $[0 ; \ln a]$. L'aire cherchée, en unités d'aire, est donc
$$\mathcal{A} = \int_0^{\ln a} f(x)\,dx.$$

On utilise l'écriture $f(x) = -1 + \dfrac{2e^x}{e^x + 1}$ : le quotient est de la forme $2\dfrac{u'}{u}$ avec $u(x) = e^x + 1 > 0$. Une primitive de $f$ sur $\mathbb{R}$ est donc $F(x) = -x + 2\ln(e^x + 1)$. Ainsi
$$\mathcal{A} = \Big[-x + 2\ln(e^x + 1)\Big]_0^{\ln a} = -\ln a + 2\ln(a + 1) - 2\ln 2.$$

On regroupe les logarithmes, en écrivant $\ln a = 2\ln\sqrt{a}$ :
$$\mathcal{A} = 2\left(\ln(a + 1) - \ln 2 - \ln\sqrt{a}\right) = 2\ln\left(\dfrac{a + 1}{2\sqrt{a}}\right).$$

Conclusion : l'aire du domaine vaut $2\ln\left(\dfrac{a + 1}{2\sqrt{a}}\right)$ unités d'aire.

On étudie maintenant la suite d'intégrales $I_n = \displaystyle\int_0^{\ln a} \big(f(t)\big)^n\,dt$. On note pour la suite $q = \dfrac{a - 1}{a + 1}$ ; comme $a > 1$, on a $0 < a - 1 < a + 1$, donc $0 < q < 1$. Remarquons aussi que $f(\ln a) = \dfrac{a - 1}{a + 1} = q$.

**3. a)** Par définition, $I_1 = \displaystyle\int_0^{\ln a} f(t)\,dt$ : c'est exactement l'intégrale calculée à la question 2. c).

Conclusion : $I_1 = 2\ln\left(\dfrac{a + 1}{2\sqrt{a}}\right)$.

**b)** On vérifie d'abord l'égalité $f^2 = 1 - 2f'$ en réduisant au même dénominateur.

D'une part, $f^2(x) = \dfrac{(e^x - 1)^2}{(e^x + 1)^2}$. D'autre part, avec l'expression de $f'$ trouvée en 2. a) :
$$1 - 2f'(x) = \dfrac{(e^x + 1)^2 - 4e^x}{(e^x + 1)^2} = \dfrac{e^{2x} + 2e^x + 1 - 4e^x}{(e^x + 1)^2} = \dfrac{(e^x - 1)^2}{(e^x + 1)^2}.$$
Donc $f^2(x) = 1 - 2f'(x)$ pour tout réel $x$.

On en déduit $I_2$ par linéarité de l'intégrale, une primitive de $f'$ étant $f$ :
$$I_2 = \int_0^{\ln a}\left(1 - 2f'(t)\right)dt = \ln a - 2\big[f(t)\big]_0^{\ln a} = \ln a - 2\left(f(\ln a) - f(0)\right).$$
Avec $f(\ln a) = \dfrac{a - 1}{a + 1}$ et $f(0) = 0$ :
$$I_2 = \ln a - 2\,\dfrac{a - 1}{a + 1}.$$

Conclusion : $I_2 = \ln a - 2\,\dfrac{a - 1}{a + 1}$.

**c)** On veut encadrer $I_n$, puis en déduire sa limite.

La fonction $f$ est croissante sur $[0 ; \ln a]$, donc pour tout $t$ de cet intervalle, $f(0) \leq f(t) \leq f(\ln a)$, c'est-à-dire $0 \leq f(t) \leq q$. La fonction $x \mapsto x^n$ étant croissante sur $[0 ; +\infty[$, on obtient
$$0 \leq \big(f(t)\big)^n \leq q^n.$$

On intègre cet encadrement sur $[0 ; \ln a]$, avec $0 < \ln a$ (positivité de l'intégrale) ; l'intégrale de la constante $q^n$ vaut $q^n \ln a$ :
$$0 \leq I_n \leq \left(\dfrac{a - 1}{a + 1}\right)^n \ln a.$$

Comme $0 < q < 1$, la suite géométrique $(q^n)$ tend vers $0$, donc le majorant $q^n \ln a$ tend vers $0$. D'après le théorème des gendarmes, $(I_n)$ converge vers $0$.

Conclusion : $0 \leq I_n \leq \left(\dfrac{a - 1}{a + 1}\right)^n \ln a$ et $\displaystyle\lim_{n \to +\infty} I_n = 0$.

**d)** On calcule la différence $I_n - I_{n+2}$ en la regroupant sous une seule intégrale :
$$I_n - I_{n+2} = \int_0^{\ln a} f^n(t)\left(1 - f^2(t)\right)dt.$$

D'après 3. b), $1 - f^2(t) = 2f'(t)$, donc
$$I_n - I_{n+2} = \int_0^{\ln a} 2f^n(t)f'(t)\,dt.$$

On reconnaît la forme $u^n u'$, dont une primitive est $\dfrac{u^{n+1}}{n + 1}$ :
$$I_n - I_{n+2} = \Big[\dfrac{2f^{n+1}(t)}{n + 1}\Big]_0^{\ln a} = \dfrac{2}{n + 1}\left(f^{n+1}(\ln a) - f^{n+1}(0)\right).$$

Comme $f(\ln a) = q$ et $f(0) = 0$, on obtient le résultat.

Conclusion : pour tout entier naturel $n$, $I_n - I_{n+2} = \dfrac{2}{n + 1}\left(\dfrac{a - 1}{a + 1}\right)^{n+1}$.

**4. a)** On cherche à écrire chaque terme de $S_n(a)$ à l'aide de la relation de 3. d). On convient que $I_0 = \displaystyle\int_0^{\ln a} 1\,dt = \ln a$ ; le calcul de 3. d) reste valable pour $n = 0$.

Pour $k \geq 1$, on applique 3. d) avec $n = k - 1$ :
$$I_{k-1} - I_{k+1} = \dfrac{2}{k}\,q^k, \quad \text{donc} \quad \dfrac{q^k}{k} = \dfrac{I_{k-1} - I_{k+1}}{2}.$$

On somme pour $k$ allant de $1$ à $n$. Les termes se simplifient deux à deux (somme télescopique à pas de $2$) ; il ne reste que $I_0$, $I_1$ d'un côté et $I_n$, $I_{n+1}$ de l'autre :
$$S_n(a) = \dfrac{1}{2}\sum_{k=1}^{n}\left(I_{k-1} - I_{k+1}\right) = \dfrac{1}{2}\left(I_0 + I_1 - I_n - I_{n+1}\right).$$

D'après 3. c), $I_n \to 0$ et $I_{n+1} \to 0$. Donc
$$\lim_{n \to +\infty} S_n(a) = \dfrac{1}{2}\left(I_0 + I_1\right) = \dfrac{1}{2}\ln a + \ln\left(\dfrac{a + 1}{2\sqrt{a}}\right).$$
Comme $\dfrac{1}{2}\ln a = \ln\sqrt{a}$, la somme se simplifie : $\ln\sqrt{a} + \ln\dfrac{a + 1}{2\sqrt{a}} = \ln\dfrac{a + 1}{2}$.

Conclusion : $S_n(a) = \dfrac{1}{2}\left(I_0 + I_1 - I_n - I_{n+1}\right)$ et $\displaystyle\lim_{n \to +\infty} S_n(a) = \ln\dfrac{a + 1}{2}$.

**b)** On reconnaît dans $T_n$ la somme $S_n(a)$ pour une valeur particulière de $a$. On cherche $a > 1$ tel que $\dfrac{a - 1}{a + 1} = \dfrac{9}{11}$ :
$$11(a - 1) = 9(a + 1) \iff 2a = 20 \iff a = 10.$$

On a bien $a = 10 > 1$, donc $T_n = S_n(10)$ et le résultat de 4. a) s'applique :
$$\lim_{n \to +\infty} T_n = \ln\dfrac{10 + 1}{2} = \ln\dfrac{11}{2}.$$

Conclusion : $\displaystyle\lim_{n \to +\infty} T_n = \ln\dfrac{11}{2}$ ($\approx 1{,}705$).
