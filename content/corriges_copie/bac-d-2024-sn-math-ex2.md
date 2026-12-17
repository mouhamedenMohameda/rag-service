**1)** On isole $y'$ pour reconnaître une équation différentielle du cours, $y' = ay$, dont les solutions sur $\mathbb{R}$ sont les fonctions $t \mapsto Ae^{at}$ avec $A$ réel. On identifie la constante $a$.
$$y'(t) + 0{,}4y(t) = 0 \iff y'(t) = -0{,}4\,y(t), \qquad a = -0{,}4$$

Conclusion : $(E)$ s'écrit $y' = -0{,}4y$ : c'est une équation de la forme $y' = ay$ avec $a = -0{,}4$. Ses solutions sont les fonctions $t \mapsto Ae^{at}$, c'est-à-dire **$y(t) = Ae^{-0{,}4t}$, $A \in \mathbb{R}$**.

(Vérification : $y'(t) = -0{,}4Ae^{-0{,}4t}$, donc $y'(t) + 0{,}4y(t) = 0$.)

**2)** $Q$ est l'une des solutions trouvées en 1) ; la condition initiale $Q(0) = 2$ fixe la constante $A$, car $e^0 = 1$.
$$Q(0) = Ae^{-0{,}4 \times 0} = A \times 1 = A$$

Conclusion : $Q$ est une solution de $(E)$, donc $Q(t) = Ae^{-0{,}4t}$, et $Q(0) = A = 2$. **$Q(t) = 2e^{-0{,}4t}$.**

**3)** On remplace $t$ par $5$ dans l'expression de $Q(t)$, en calculant d'abord l'exposant, puis on donne une valeur approchée.
$$-0{,}4 \times 5 = -2, \qquad e^{-2} \approx 0{,}135$$

Conclusion : $Q(5) = 2e^{-0{,}4 \times 5} = 2e^{-2} \approx 0{,}27$. **Au bout de 5 heures, la concentration est $2e^{-2} \approx 0{,}27\ \text{mg}/\ell$.**

**4)** On résout l'inéquation $Q(t) \le 0{,}1$ : on divise par $2$, on applique $\ln$ (croissante, elle conserve le sens), puis on divise par $-0{,}4 < 0$, ce qui change le sens de l'inégalité.
$$\dfrac{0{,}1}{2} = 0{,}05 = \dfrac{1}{20}, \qquad \ln 0{,}05 = \ln \dfrac{1}{20} = -\ln 20$$

Conclusion : $Q(t) \le 0{,}1 \iff 2e^{-0{,}4t} \le 0{,}1 \iff e^{-0{,}4t} \le 0{,}05 \iff -0{,}4t \le \ln 0{,}05 = -\ln 20$ (la fonction $\ln$ est croissante)
$$\iff t \ge \dfrac{\ln 20}{0{,}4} = 2{,}5\ln 20 \approx 7{,}49.$$

**Le médicament devient inefficace au bout de $2{,}5\ln 20 \approx 7{,}49$ heures, soit environ $7$ h $29$ min.**
