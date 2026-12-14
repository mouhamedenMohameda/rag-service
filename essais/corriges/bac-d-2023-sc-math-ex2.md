**1. Loi uniforme.** Soit $T$ l'instant d'arrivée, en secondes après $12$ h $00$. $T$ suit la loi uniforme sur $[0\,;80]$ ; on rappelle que, pour $0 \le c \le d \le 80$,

$$P(c \le T \le d) = \dfrac{d - c}{80 - 0} = \dfrac{d - c}{80}.$$

Le texte ne précise pas l'ordre des couleurs dans le cycle. On suppose, comme dans le corrigé du recueil, que le cycle commence à $12$ h $00$ par le rouge : rouge sur $[0\,;45[$, vert sur $[45\,;78[$, jaune sur $[78\,;80]$. Les évènements $A$ et $B$ ne dépendent pas de cet ordre ; l'évènement $C$ en dépend.

*Évènement $A$.* Le feu est vert pendant $33$ s sur les $80$ s du cycle :

$$P(A) = P(45 \le T < 78) = \dfrac{78 - 45}{80} = \dfrac{33}{80} = 0{,}4125.$$

*Évènement $B$.* Le feu est rouge pendant $45$ s :

$$P(B) = P(0 \le T < 45) = \dfrac{45}{80} = \dfrac{9}{16} = 0{,}5625.$$

*Évènement $C$.* On note $E$ l'évènement « $20 \le T \le 70$ ». On cherche la probabilité conditionnelle $P_E(B) = \dfrac{P(B \cap E)}{P(E)}$.

- $P(E) = \dfrac{70 - 20}{80} = \dfrac{50}{80}$.
- Le feu est rouge et l'arrivée est dans $[20\,;70]$ lorsque $20 \le T < 45$, donc $P(B \cap E) = \dfrac{45 - 20}{80} = \dfrac{25}{80}$.

D'où

$$P(C) = P_E(B) = \dfrac{25/80}{50/80} = \dfrac{25}{50} = \dfrac{1}{2}.$$

Conclusion : $P(A) = \dfrac{33}{80}$, $P(B) = \dfrac{9}{16}$ et $P(C) = \dfrac{1}{2}$.

**2. Loi exponentielle** de paramètre $\lambda = 0{,}00002$. On rappelle que, pour tout $t \ge 0$,

$$P(X > t) = 1 - P(X \le t) = 1 - \left(1 - e^{-\lambda t}\right) = e^{-\lambda t}.$$

**a)** Avec $t = 30\,000$ : $\lambda t = 0{,}00002 \times 30\,000 = 0{,}6$, donc

$$P(X > 30\,000) = e^{-0{,}6} \approx 0{,}549.$$

Conclusion : la probabilité que l'ampoule dure plus de $30\,000$ heures est $e^{-0{,}6} \approx 0{,}549$.

**b)** On cherche $P_{X > 20\,000}(X > 30\,000)$. Si $X > 30\,000$, alors $X > 20\,000$ ; donc l'évènement $(X > 30\,000) \cap (X > 20\,000)$ est l'évènement $(X > 30\,000)$, et

$$P_{X > 20\,000}(X > 30\,000) = \dfrac{P(X > 30\,000)}{P(X > 20\,000)} = \dfrac{e^{-0{,}6}}{e^{-0{,}4}} = e^{-0{,}2} \approx 0{,}819.$$

On retrouve la propriété de durée de vie sans vieillissement de la loi exponentielle : $P_{X > 20\,000}(X > 30\,000) = P(X > 10\,000) = e^{-0{,}2}$.

Conclusion : sachant que l'ampoule a déjà duré $20\,000$ heures, la probabilité qu'elle dure plus de $30\,000$ heures est $e^{-0{,}2} \approx 0{,}819$.
