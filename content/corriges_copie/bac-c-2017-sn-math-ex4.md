**1) a)** On étudie le signe de la dérivée. $f$ est un quotient de fonctions dérivables sur $]0;+\infty[$ ; avec $\left(\dfrac{u}{v}\right)' = \dfrac{u'v - uv'}{v^2}$, $u = \ln x$, $v = x^2$, puis simplification par $x$ :
$$f'(x) = \dfrac{\frac{1}{x} \times x^2 - 2x\ln x}{x^4} = \dfrac{1 - 2\ln x}{x^3}.$$

Comme $x^3 > 0$, $f'(x)$ est du signe de $1 - 2\ln x$ : positif pour $x < \sqrt{e}$, nul en $\sqrt{e}$, négatif pour $x > \sqrt{e}$. Le maximum vaut $f(\sqrt{e}) = \dfrac{1/2}{e} = \dfrac{1}{2e}$.

Limites : en $0^+$, $\ln x \to -\infty$ et $\dfrac{1}{x^2} \to +\infty$, donc $f(x) \to -\infty$. En $+\infty$, on écrit $f(x) = \dfrac{\ln x}{x} \times \dfrac{1}{x}$, produit de deux facteurs qui tendent vers $0$ (croissance comparée), donc $f(x) \to 0$.

| $x$ | $0$ | | $\sqrt{e}$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $+$ | $0$ | $-$ | |
| $f(x)$ | ‖ $-\infty$ | ↗ | $\frac{1}{2e}$ | ↘ | $0$ |

Conclusion : $f$ est croissante sur $]0;\sqrt{e}]$, décroissante sur $[\sqrt{e};+\infty[$, de maximum $\dfrac{1}{2e}$.

**b)** On applique le théorème de la bijection sur $\left[1;\sqrt{e}\right]$. Hypothèses : $f$ y est continue et strictement croissante, donc c'est une bijection de $\left[1;\sqrt{e}\right]$ sur $\left[f(1);f(\sqrt{e})\right] = \left[0;\dfrac{1}{2e}\right]$.

Il reste à vérifier que $\dfrac{1}{n}$ appartient à cet intervalle. Pour $n \ge 6$ : $n > 2e \approx 5{,}44$, donc
$$0 < \dfrac{1}{n} < \dfrac{1}{2e}.$$

Conclusion : pour tout $n \ge 6$, l'équation $f(x) = \dfrac{1}{n}$ admet une seule solution $a_n$ dans $\left[1;\sqrt{e}\right]$.

**c)** On compare les images de $a_{n+1}$ et $a_n$, puis on « remonte » grâce à la monotonie de $f$ :
$$f(a_{n+1}) = \dfrac{1}{n + 1} < \dfrac{1}{n} = f(a_n).$$
Les deux réels sont dans $\left[1;\sqrt{e}\right]$, où $f$ est strictement croissante ; elle conserve l'ordre, donc $a_{n+1} < a_n$.

Conclusion : la suite $(a_n)$ est **décroissante** ; elle est minorée par $1$, donc **convergente**.

(Sa limite $\ell \in [1;\sqrt{e}]$ vérifie $f(\ell) = 0$ par continuité, donc $\ell = 1$.)

**2) a)** On encadre la fonction sur $[k;k + 1]$, puis on intègre. Pour $k \ge 2$ : $k \ge 2 > \sqrt{e} \approx 1{,}65$, donc $[k;k + 1] \subset [\sqrt{e};+\infty[$, où $f$ est décroissante. Pour $x \in [k;k + 1]$ :
$$f(k + 1) \le f(x) \le f(k).$$

On intègre sur $[k;k + 1]$, intervalle de longueur $1$ ; l'intégrale d'une constante $c$ y vaut $c$ :
$$\dfrac{\ln(k + 1)}{(k + 1)^2} \le \int_k^{k+1} \dfrac{\ln x}{x^2}\,dx \le \dfrac{\ln k}{k^2}.$$

Conclusion : l'encadrement demandé est établi pour tout entier $k > 1$.

**b)** On intègre par parties pour faire disparaître le logarithme, avec $u = \ln x$, $u' = \dfrac{1}{x}$ et $v' = \dfrac{1}{x^2}$, $v = -\dfrac{1}{x}$ :
$$\int_2^n \dfrac{\ln x}{x^2}\,dx = \left[-\dfrac{\ln x}{x}\right]_2^n + \int_2^n \dfrac{dx}{x^2} = -\dfrac{\ln n}{n} + \dfrac{\ln 2}{2} + \left[-\dfrac{1}{x}\right]_2^n.$$

Le dernier crochet vaut $-\dfrac{1}{n} + \dfrac{1}{2}$ ; on regroupe :
$$\int_2^n \dfrac{\ln x}{x^2}\,dx = -\dfrac{\ln n}{n} + \dfrac{\ln 2}{2} - \dfrac{1}{n} + \dfrac{1}{2} = \dfrac{1 + \ln 2}{2} - \dfrac{1 + \ln n}{n}.$$

Conclusion : $\displaystyle\int_2^n \dfrac{\ln x}{x^2}\,dx = \dfrac{1 + \ln 2}{2} - \dfrac{1 + \ln n}{n}$.

**3) a)** On additionne les encadrements de 2) a) pour $k = 2, 3, \dots, n - 1$. Par la relation de Chasles, les intégrales se recollent en une intégrale de $2$ à $n$ :
$$\sum_{k=3}^{n} \dfrac{\ln k}{k^2} \le \int_2^n \dfrac{\ln x}{x^2}\,dx \le \sum_{k=2}^{n-1} \dfrac{\ln k}{k^2}.$$

La somme de gauche est $S_n$ privée de son premier terme, celle de droite est $S_n$ privée de son dernier terme.

Conclusion : $S_n - \dfrac{\ln 2}{2^2} \le \displaystyle\int_2^n \dfrac{\ln x}{x^2}\,dx \le S_n - \dfrac{\ln n}{n^2}$ (pour $n = 2$, les trois membres sont nuls).

**b)** On isole $S_n$ dans chacune des deux inégalités et on remplace l'intégrale par sa valeur trouvée en 2) b).
- Inégalité de gauche : $S_n \le \dfrac{1 + \ln 2}{2} - \dfrac{1 + \ln n}{n} + \dfrac{\ln 2}{4} = \dfrac{2 + 3\ln 2}{4} - \dfrac{1 + \ln n}{n}$ ;
- Inégalité de droite : $S_n \ge \dfrac{1 + \ln 2}{2} - \dfrac{1 + \ln n}{n} + \dfrac{\ln n}{n^2} = \dfrac{1 + \ln 2}{2} - \dfrac{n + n\ln n - \ln n}{n^2} = \dfrac{1 + \ln 2}{2} - \dfrac{n + (n - 1)\ln n}{n^2}$.

Conclusion : $\dfrac{1 + \ln 2}{2} - \dfrac{n + (n - 1)\ln n}{n^2} \le S_n \le \dfrac{2 + 3\ln 2}{4} - \dfrac{1 + \ln n}{n}$.

**4) a)** On encadre l'intégrande sur $[1;2]$. Pour $x \in [1;2]$ : $0 \le \ln x \le \ln 2$ (le logarithme est croissant), donc $0 \le (\ln x)^n \le (\ln 2)^n$ ; et $0 < \dfrac{1}{x^2} \le 1$. En multipliant ces inégalités entre nombres positifs :
$$0 \le \dfrac{(\ln x)^n}{x^2} \le (\ln 2)^n.$$

On intègre sur $[1;2]$, de longueur $1$, puis on divise par $n! > 0$ :
$$0 \le I_n \le \dfrac{(\ln 2)^n}{n!}.$$

Pour la limite : $0 < \ln 2 < 1$, donc $(\ln 2)^n \le 1$, et $\dfrac{1}{n!} \to 0$ ; le majorant tend vers $0$. Par le théorème des gendarmes :

Conclusion : $0 \le I_n \le \dfrac{(\ln 2)^n}{n!}$ et $\lim\limits_{n \to +\infty} I_n = 0$.

**b)** On intègre par parties l'intégrale qui définit $I_{n+1}$, avec $u = (\ln x)^{n+1}$, $u' = \dfrac{(n + 1)(\ln x)^n}{x}$ et $v' = \dfrac{1}{x^2}$, $v = -\dfrac{1}{x}$ :
$$\int_1^2 \dfrac{(\ln x)^{n+1}}{x^2}\,dx = \left[-\dfrac{(\ln x)^{n+1}}{x}\right]_1^2 + (n + 1)\int_1^2 \dfrac{(\ln x)^n}{x^2}\,dx = -\dfrac{(\ln 2)^{n+1}}{2} + (n + 1)\int_1^2 \dfrac{(\ln x)^n}{x^2}\,dx.$$

On divise par $(n + 1)!$, en utilisant $\dfrac{n + 1}{(n + 1)!} = \dfrac{1}{n!}$.

Conclusion : $I_{n+1} = I_n - \dfrac{1}{2}\,\dfrac{(\ln 2)^{n+1}}{(n + 1)!}$.

**c)** On raisonne par récurrence sur $n \ge 1$.

Initialisation : une primitive de $\dfrac{\ln x}{x^2}$ est $-\dfrac{\ln x + 1}{x}$ (calcul de 2) b)), d'où
$$I_1 = \left[-\dfrac{\ln x + 1}{x}\right]_1^2 = -\dfrac{\ln 2 + 1}{2} + 1 = \dfrac{1}{2} - \dfrac{1}{2}\,\dfrac{\ln 2}{1!}.$$

Hérédité : si la formule est vraie au rang $n$, la relation b) retranche $\dfrac{1}{2}\,\dfrac{(\ln 2)^{n+1}}{(n + 1)!}$, ce qui ajoute exactement ce terme dans le crochet.

Conclusion : pour tout $n \in \mathbb{N}^*$, $I_n = \dfrac{1}{2} - \dfrac{1}{2}\left[\dfrac{\ln 2}{1!} + \dots + \dfrac{(\ln 2)^n}{n!}\right]$.

**d)** On fait apparaître $u_n$ dans le crochet en factorisant par $\ln 2$ :
$$\sum_{k=1}^{n}\dfrac{(\ln 2)^k}{k!} = \ln 2 \sum_{k=1}^{n}\dfrac{(\ln 2)^{k-1}}{k!} = u_n\ln 2.$$

Donc $I_n = \dfrac{1}{2} - \dfrac{\ln 2}{2}u_n$ ; on isole $u_n$ :
$$u_n = \dfrac{1 - 2I_n}{\ln 2}.$$

Comme $I_n \to 0$ (question a)), $u_n \to \dfrac{1}{\ln 2}$.

Conclusion : $u_n = \dfrac{1 - 2I_n}{\ln 2}$ et $\lim\limits_{n \to +\infty} u_n = \dfrac{1}{\ln 2}$.
