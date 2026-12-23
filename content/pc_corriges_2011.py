"""Physique-chimie — corrigés des épreuves de 2011 dont l'énoncé est vérifié
dans content/pc_sujets (le corrigé remplace alors le renvoi « tombé au bac »).

Énoncés : repris tels quels de content/pc_sujets/PC_<série>_2011_<session>.md
(vérifiés contre le PDF du sujet).

Corrigés, selon le fichier PC_<série>_2011_<session>_corrige.pdf servi par le site :
- fichier sans restriction d'usage : corrigé transcrit (``source="fichier"``) ;
  une partie absente est rédigée et marquée « *Complément BacUp (non officiel).* » ;
- fichier dont l'auteur interdit la modification ou l'usage commercial, ou pas de
  fichier : corrigé rédigé par BacUp selon les habitudes des correcteurs
  mauritaniens (``source="bacup"``, marqué « *Corrigé BacUp (non officiel).* ») ;
  le fichier ne sert qu'à vérifier les résultats, ses écarts vont dans ``note``.
Chaque application numérique est refaite dans CHECKS (fin de fichier).

Chargement (après simulation) :
    python scripts/load_enonces.py pc_corriges_2011 --apply
    python scripts/load_corrections.py pc_corriges_2011 --apply
"""

from pc_chapitres import AB, CIN, LAP, MCU, ORG  # noqa: E402,F401

ENONCES: dict[str, dict] = {}
CORRECTIONS: dict[str, dict] = {}
BACUP = "*Corrigé BacUp (non officiel).*"
COMPLEMENT = "*Complément BacUp (non officiel).*"


def _add(eid: str, enonce: str, correction: str, chapitre: str, source: str, chapitres=None, note: str = "") -> None:
    if source == "bacup":
        note = ("Corrigé BacUp (non officiel), vérifié par calcul et comparé au fichier corrigé du site. " + note).strip()
        correction = BACUP + "\n\n" + correction.strip()
    elif source == "fichier":
        note = ("Corrigé transcrit du fichier corrigé du site (sans restriction d'usage), calculs vérifiés. " + note).strip()
    else:
        raise ValueError(source)
    ENONCES[eid] = {"chapitre": chapitre, "chapitres": list(chapitres or []), "enonce": enonce.strip() + "\n",
                    "note": note, "replace_ocr": True}
    CORRECTIONS[eid] = {"enonce": enonce.strip() + "\n", "correction": correction.strip() + "\n", "note": note}


# ═══════════════════════════════ D 2011 — session normale ═════════════════════
# Fichier PC_D_2011_sn_corrige.pdf : « Solution » des Annales 2005-2014 de l'IPN,
# sans mention de restriction → corrigés transcrits.

_add("bac-d-2011-sn-pc-ex1", r"""
**Exercice 1**

L'éthanoate de butyle est un composé organique noté E.

**1.** Donner la formule semi-développée de ce composé organique. Quel est le nom de sa fonction chimique?

**2.** Le composé E est obtenu par une réaction entre un acide carboxylique A et un alcool B.

**2.1.** Ecrire les formules semi-développées des composés A et B. Les nommer.

**2.2.** Ecrire l'équation qui permet d'obtenir le composé E, à partir de A et de B.

**3.** On introduit dans un ballon 0,5 mol de A, 0,5 mol de B et 2 mL d'acide sulfurique.

La température du chauffe-ballon est réglée à 65 °C.

**3.1.** Quel est le nom de la réaction chimique réalisée entre A et B? Quelles sont ses caractéristiques ?

**3.2.** On suit l'évolution temporelle de cette réaction, réalisée à volume constant, en déterminant, la quantité de matière n(E) formée.

On obtient la courbe ci-contre:

*Figure : courbe n(E) en mol en fonction de t(h) de 0 à 60, valeurs 0,1 à 0,3, avec deux tangentes*

*D'après la courbe :* $n(E)$ (mol) en fonction de $t$ (h) ; la courbe croît depuis l'origine et tend vers $0{,}33\ \text{mol}$ ; la tangente à $t_1 = 12\ \text{h}$ passe par ($0$ ; $0{,}08$) et ($25\ \text{h}$ ; $0{,}33$) ; la tangente à $t_2 = 25\ \text{h}$ passe par ($0$ ; $0{,}2$) et ($35\ \text{h}$ ; $0{,}32$) (lecture approchée).

**3.2.1.** Définir la vitesse V(t) de formation du composé E. La calculer aux instants $t_1$ =12 h et $t_2$ = 25 h, on trouve $V(t_1) > V(t_2)$. Quel est le facteur cinétique responsable de la variation de V(t) au cours du temps ?

**3.2.2.** Calculer le rendement de la réaction entre A et B.

**3.2.3.** La valeur numérique du rendement varie-t-elle (justifier les réponses)

En doublant les quantités de matière initiales des deux réactifs ?

En augmentant la quantité d'acide sulfurique ?

**4.** Lors de la synthèse industrielle de l'éthanoate de butyle, on préfère utiliser un autre réactif organique A' réagissant avec B. Quel est le nom de ce réactif A'? Pourquoi le préfère-t-on?
""", r"""
**1.** L'éthanoate de butyle : $CH_3-COO-CH_2-CH_2-CH_2-CH_3$ ; c'est un ester.

**2.1.** A : acide éthanoïque, $CH_3-COOH$ ; B : butan-1-ol, $CH_3-CH_2-CH_2-CH_2-OH$.

**2.2.** L'équation-bilan de la réaction :
$$CH_3-COOH + CH_3-CH_2-CH_2-CH_2-OH \rightleftharpoons CH_3-COO-CH_2-CH_2-CH_2-CH_3 + H_2O$$

**3.1.** La réaction réalisée est l'estérification ; elle est athermique, lente et limitée (réversible).

**3.2.1.** La vitesse de formation est définie par $V(t) = \dfrac{dn_E}{dt}$ (coefficient directeur de la tangente à la courbe).
- À $t_1 = 12\ \text{h}$, avec les points ($0$ ; $0{,}08$) et ($25$ ; $0{,}33$) : $V(t_1) = \dfrac{0{,}33 - 0{,}08}{25 - 0} = 10^{-2}\ \text{mol/h}$.
- À $t_2 = 25\ \text{h}$, avec les points ($0$ ; $0{,}2$) et ($35$ ; $0{,}32$) : $V(t_2) = \dfrac{0{,}32 - 0{,}2}{35 - 0} = 3{,}4 \times 10^{-3}\ \text{mol/h}$, donc $V(t_2) < V(t_1)$.

Le facteur cinétique responsable de cette diminution est la concentration des réactifs, qui diminue au cours du temps.

**3.2.2.** Le rendement de la réaction : $\rho = \dfrac{n_E^\infty}{n_{alcool}^0} \times 100 = \dfrac{0{,}33}{0{,}5} \times 100 = 66\ \%$

**3.2.3.** En doublant les quantités de matière initiales des deux réactifs (mélange toujours équimolaire), ou en augmentant la quantité d'acide sulfurique (catalyseur, qui n'agit que sur la vitesse), le rendement reste constant.

**4.** Le réactif A' est le chlorure d'éthanoyle $CH_3-COCl$ (ou l'anhydride éthanoïque) : avec A', la réaction devient rapide et totale.
""", ORG, "fichier", chapitres=[CIN], note="Le fichier écrit V(t2) = 0,24.10^-2 mol/h ; avec ses points (0 ; 0,2) et (35 ; 0,32), on trouve 3,4.10^-3 mol/h.")

_add("bac-d-2011-sn-pc-ex2", r"""
**Exercice 2**

On souhaite préparer une solution $S_1$ aqueuse d'hydroxyde de potassium de concentration molaire volumique $C_1$ à partir d'une solution S de concentration molaire C =1 mol/L.

**1.** On dilue S pour obtenir la solution $S_1$, 10 fois moins concentrée.

**1.1.** Préciser le matériel et les produits nécessaires pour effectuer cette dilution dans les meilleures conditions de sécurité.

**1.2.** Quelle est alors la concentration $C_1$ de la solution $S_1$.

**2.** On prélève $V_1$ =10ml de la solution $S_1$, que l'on dose par une solution d'acide chlorhydrique de concentration $C_2$ = 0,1mol/L, en présence du bleu de bromothymol. Le virage de cet indicateur coloré a lieu pour $V_2$ = 10,2ml de solution d'acide versée.

**2.1.** Faire un schéma du dispositif utilisé au cours du dosage en nommant la verrerie.

**2.2.** Ecrire l'équation bilan de la réaction qui a lieu lors du dosage.

**2.3.** Déduire de la mesure $V_2$ la valeur de la concentration $C_1$ de la solution $S_1$.

**3.** A partir de la solution S de concentration C, on prépare un volume $V_1$ = 250mL de la solution $S_1$ d'hydroxyde de potassium dans une fiole jaugée à 250mL.

Quel volume V de S doit-on utiliser ?
""", r"""
**1.1.** Le matériel et les produits nécessaires pour la dilution : pipette jaugée de 25 mL, fiole jaugée de 250 mL, eau distillée, solution mère ; pour la sécurité : blouse, lunettes, gants et masque.

**1.2.** $C_1 = \dfrac{C}{10} = 0{,}1\ \text{mol/L}$

**2.1.** Dispositif du dosage : une burette graduée contenant la solution d'acide chlorhydrique, au-dessus d'un bécher contenant la prise d'essai de $S_1$ et l'indicateur coloré, posé sur un agitateur magnétique (avec son barreau aimanté).

**2.2.** $H_3O^+ + OH^- \rightarrow 2H_2O$

**2.3.** À l'équivalence : $C_1V_1 = C_2V_2 \Rightarrow C_1 = \dfrac{C_2V_2}{V_1} = \dfrac{0{,}1 \times 10{,}2 \times 10^{-3}}{10 \times 10^{-3}} = 10{,}2 \times 10^{-2}\ \text{mol/L}$

**3.** Au cours de la dilution, le nombre de moles reste constant : $C_1V_1 = CV \Rightarrow V = \dfrac{C_1V_1}{C} = \dfrac{0{,}1 \times 250 \times 10^{-3}}{1} = 25 \times 10^{-3}\ \text{L} = 25\ \text{mL}$
""", AB, "fichier", note="Le schéma du dispositif est décrit en mots ; unité corrigée en 3 (le fichier écrit 25.10^-3 mol/L pour un volume).")

_add("bac-d-2011-sn-pc-ex3", r"""
**Exercice 3**

Un solide S de masse m=500g, abandonné sans vitesse initiale, glisse sur un plan incliné d'un angle α =30° par rapport au plan horizontal. On suppose que le solide S est soumis à une force de frottement constante $\vec{f}$ parallèle à la trajectoire de son centre de gravité G. Dans l'exercice on prendra g=10m/s².

*Figure : plan incliné AB d'angle α, axe x'Ox, origine O, solide S*

**1.1.** Etablir l'expression de l'accélération $a_1$ de son centre d'inertie G. En déduire la nature du mouvement.

**1.2.** Dans le repère (x'Ox), établir en fonction de $a_1$, l'équation horaire du mouvement du centre d'inertie G en prenant comme origine des dates l'instant où le solide S est lâché sans vitesse et comme origine des abscisses la position O.

**1.3.** Calculer la valeur de l'accélération $a_1$ dans le cas où les frottements sont négligeables.

**2.** Un dispositif expérimental approprié permet d'enregistrer les positions du centre de gravité G de S à des instants régulièrement espacés de τ = 60ms. Les résultats expérimentaux ont permis d'établir le tableau suivant :

| $x_i$(mm) | 0 | 8,5 | 33,5 | 75 | 133 | 207,5 |
|---|---|---|---|---|---|---|
| $t_i$(s) | 0 | 0,06 | 0,12 | 0,18 | 0,24 | 0,30 |

**2.1.** Montrer que les distances parcourues pendant les mêmes intervalles de temps τ constituent une suite arithmétique de raison r et en déduire la valeur $a_2$ de l'accélération $\vec{a_2}$ du mouvement.

**2.2.** Au cours de cette expérience existe-t-il des frottements ? si oui calculer la valeur de $\vec{f}$.

**3.** Calculer la valeur de la vitesse à la date t=3s.

**4.** Au point B le solide S quitte le plan AB situé à une hauteur h=2m du sol.

*Figure : point B à la hauteur h au-dessus du sol, axes x et y, point de chute P*

**4.1.** Etablir les équations horaires x(t) et y(t) du mouvement de S dans le repère (B ;x ;y). En déduire l'équation de la trajectoire. On prendra pour origine des instants l'instant de passage par B et pour vitesse au point B :$V_B$=1m/s.

**4.2.** Trouver l'abscisse $x_P$ du point de chute P sur le sol.

**4.3.** Trouver la valeur $V_P$ de la vitesse de S au point P.
""", r"""
**1.1.** $\sum \vec{F}_{ext} = \vec{P} + \vec{f} + \vec{R}_n = m\vec{a}$. Projection suivant $x'Ox$ : $P\sin\alpha - f = ma_1 \Rightarrow a_1 = \dfrac{P\sin\alpha - f}{m} = cste$ : le mouvement est rectiligne uniformément varié (accéléré).

**1.2.** Conditions initiales : $t = 0$, $x_0 = 0$, $V_0 = 0$. Les équations horaires sont :
$$V = a_1t \qquad x = \frac{1}{2}a_1t^2$$

**1.3.** Si les frottements sont négligeables : $a = g\sin\alpha$ ; A.N. : $a = 10 \times 0{,}5 = 5\ \text{m/s}^2$.

**2.1.** Les distances parcourues pendant les intervalles successifs de durée $\tau$ sont :
$d_1 = 8{,}5\ \text{mm}$ ; $d_2 = 33{,}5 - 8{,}5 = 25\ \text{mm}$ ; $d_3 = 75 - 33{,}5 = 41{,}5\ \text{mm}$ ; $d_4 = 133 - 75 = 58\ \text{mm}$ ; $d_5 = 207{,}5 - 133 = 74{,}5\ \text{mm}$.

$d_2 - d_1 = d_3 - d_2 = d_4 - d_3 = d_5 - d_4 = 16{,}5\ \text{mm}$ : les distances constituent les termes d'une suite arithmétique de raison $r = a_2\tau^2 = 16{,}5 \times 10^{-3}\ \text{m}$.

A.N. : $a_2 = \dfrac{r}{\tau^2} = \dfrac{16{,}5 \times 10^{-3}}{(60 \times 10^{-3})^2} = 4{,}58\ \text{m/s}^2$.

**2.2.** $a_2 \neq a$, donc il y a des frottements : $f = P\sin\alpha - ma_2 = m(g\sin\alpha - a_2)$. A.N. : $f = 0{,}5(10 \times 0{,}5 - 4{,}58) = 0{,}21\ \text{N}$.

**3.** La vitesse instantanée est donnée par $V = a_2t = 4{,}58\,t$. À $t = 3\ \text{s}$ : $V = 13{,}7\ \text{m/s}$ (si l'on lit $t = 3\tau = 0{,}18\ \text{s}$, comme le fait le corrigé, $V = 4{,}58 \times 0{,}18 = 0{,}82\ \text{m/s}$).

**4.1.** À partir de B, le mouvement est une chute libre : $\vec{P} = m\vec{a}$. Dans le repère $(B\ ;\ x\ ;\ y)$, $y$ dirigé vers le bas, $\vec{V}_B$ faisant l'angle $\alpha$ avec l'horizontale :
- projection sur $Bx$ : $a_x = 0$, $V_x = V_B\cos\alpha$, $x = V_B\cos\alpha\,t$ (1) (mouvement uniforme) ;
- projection sur $By$ : $a_y = g$, $V_y = gt + V_B\sin\alpha$, $y = \dfrac{g}{2}t^2 + V_B\sin\alpha\,t$ (2) (mouvement uniformément varié).

De (1), $t = \dfrac{x}{V_B\cos\alpha}$ ; on remplace dans (2) :
$$y = \frac{gx^2}{2V_B^2\cos^2\alpha} + x\tan\alpha \quad ; \quad y = \frac{10x^2}{2 \times 1^2 \times \left(\frac{\sqrt{3}}{2}\right)^2} + \frac{1}{\sqrt{3}}x = \frac{20x^2}{3} + \frac{x}{\sqrt{3}}$$

**4.2.** Au point P, $y_P = 2\ \text{m}$ : $\dfrac{20x^2}{3} + \dfrac{x}{\sqrt{3}} - 2 = 0$ ; $\Delta = \dfrac{1}{3} + \dfrac{160}{3} = \dfrac{161}{3} \approx 53{,}7$, $\sqrt{\Delta} = 7{,}33$ :
$$x_P = \frac{-\frac{1}{\sqrt{3}} + 7{,}33}{2 \times \frac{20}{3}} = 0{,}51\ \text{m}$$
(l'autre racine, négative, est rejetée).

**4.3.** Théorème de l'énergie cinétique entre B et P : $\dfrac{mV_P^2}{2} - \dfrac{mV_B^2}{2} = mgh$, soit $V_P = \sqrt{V_B^2 + 2gh} = \sqrt{1^2 + 2 \times 10 \times 2} = 6{,}4\ \text{m/s}$.
""", CIN, "fichier", note="Écarts corrigés : en 4.2 le fichier prend Δ = 53,7 pour √Δ et trouve xP = 0,55 m (on trouve 0,51 m) ; en 3, l'énoncé dit t = 3 s alors que le corrigé calcule à t = 3τ : les deux valeurs sont données.")

_add("bac-d-2011-sn-pc-ex4", r"""
**Exercice 4**

Les particules se propagent dans le vide et on néglige leur poids devant les autres forces.

**1.** Des ions $^{24}Mg^{2+}$ produits dans une chambre d'ionisation pénètrent sans vitesse dans un accélérateur constitué de deux plaques métalliques P et P' entre lesquelles est appliquée une tension électrique réglable $U=V_P – V_{P'}$ (voir fig).

*Figure : plaques P et P', zone carrée ABCD, point O milieu de AD, trou O'*

**1.1.** Déterminer le signe de la tension U pour que les ions soient accélérées de P vers P'.

**1.2.** Etablir l'expression de la vitesse de l'ion à son passage par le point O en fonction de m, e et U. la calculer.

**2.** A la sortie de l'accélérateur les ions passent dans un champ magnétique $\vec{B}$ , perpendiculaire au plan de la figure, crée dans une zone carrée ABCD de coté a.

Les ions pénètrent dans cette zone au point O milieu de AD.

**2.1.** Déterminer le sens du champ magnétique $\vec{B}$ pour que les ions soient déviés vers le haut.

**2.2.** Montrer que le mouvement, dans le champ magnétique, des ions est uniforme et circulaire.

Déterminer l'expression du rayon de la trajectoire en fonction de e, U, B et m.

Calculer sa valeur.

**2.3.** Calculer la valeur de la déviation angulaire α .

**3.** Calculer la valeur U' de la tension pour que les ions sortent par le trou O' après avoir décrit un quart de cercle de rayon AO=AO'.

**4.** A quelle valeur U'' faut-il régler la tension entre les plaques P et P' pour faire sortir dans les mêmes conditions par la fente O' des ions $^{23}Mg^{2+}$ isotopes de $^{24}Mg^{2+}$ .

Données :a=5cm ; B=0,2T ; U= 5000V. $e= 1,6.10^{-19}C$, $m_P=1,67.10^{-27}kg$.
""", r"""
**1.1.** Les ions sont positifs : pour les accélérer de P vers P', il faut $U = V_P - V_{P'} > 0$.

**1.2.** Théorème de l'énergie cinétique entre P et P' ($q = 2e$, $m = 24m_p$) :
$$\frac{mV_0^2}{2} - 0 = 2eU \Rightarrow V_0 = \sqrt{\frac{4eU}{m}} = \sqrt{\frac{4 \times 1{,}6 \times 10^{-19} \times 5000}{24 \times 1{,}67 \times 10^{-27}}} = 2{,}8 \times 10^5\ \text{m/s}$$

**2.1.** Pour que les ions (positifs) soient déviés vers le haut, $\vec{B}$ est rentrant ($\otimes$).

**2.2.** $\sum \vec{F}_{ext} = \vec{F}_m = m\vec{a}$.
- Projection sur $\vec{\tau}$ : $0 = ma_\tau = m\dfrac{dV}{dt} \Rightarrow V = cste$ : mouvement uniforme.
- Projection sur $\vec{n}$ : $F_m = ma_n = m\dfrac{V_0^2}{R} \Rightarrow qV_0B = m\dfrac{V_0^2}{R}$, soit $R = \dfrac{mV_0}{qB} = cste$ : mouvement uniforme et circulaire.

$$R = \frac{mV_0}{qB} = \frac{m}{2eB}\sqrt{\frac{4eU}{m}} \quad \text{soit} \quad R = \frac{1}{B}\sqrt{\frac{mU}{e}} = \frac{1}{0{,}2}\sqrt{\frac{24 \times 1{,}67 \times 10^{-27} \times 5000}{1{,}6 \times 10^{-19}}} = 17{,}7 \times 10^{-2}\ \text{m}$$

**2.3.** Les ions sortent par le côté opposé, après avoir parcouru la largeur $a$ du champ : $\sin\alpha = \dfrac{a}{R} = \dfrac{5 \times 10^{-2}}{17{,}7 \times 10^{-2}} \approx 0{,}28 \Rightarrow \alpha = 16{,}4°$.

**3.** Si les ions sortent par O' après un quart de cercle de rayon $AO = \dfrac{a}{2}$ :
$$\frac{a}{2} = \frac{1}{B}\sqrt{\frac{mU'}{e}} \Rightarrow U' = \frac{\left(\frac{a}{2}\right)^2B^2e}{m} = \frac{(2{,}5 \times 10^{-2})^2 \times 0{,}2^2 \times 1{,}6 \times 10^{-19}}{24 \times 1{,}67 \times 10^{-27}} = 99{,}8\ \text{V}$$

**4.** Pour les ions $^{23}Mg^{2+}$ ($m' = 23m_p$) : $U'' = \dfrac{\left(\frac{a}{2}\right)^2B^2e}{m'} = \dfrac{(2{,}5 \times 10^{-2})^2 \times 0{,}2^2 \times 1{,}6 \times 10^{-19}}{23 \times 1{,}67 \times 10^{-27}} = 104{,}1\ \text{V}$
""", MCU, "fichier", chapitres=[LAP], note="Le fichier donne α = 16,26° ; sin α = 0,2825 donne α ≈ 16,4°.")


CHECKS = {
    "bac-d-2011-sn-pc-ex1": [
        "close((Rational(33, 100) - Rational(8, 100))/25, 10**-2) and abs(N((Rational(32, 100) - Rational(2, 10))/35) - Rational(34, 10000)) < 0.0001",
        "close(Rational(33, 100)/Rational(5, 10)*100, 66)",
    ],
    "bac-d-2011-sn-pc-ex2": [
        "close(Rational(1, 10)*Rational(102, 10)/10, Rational(102, 1000)) and close(Rational(1, 10)*250*10**-3, 25*10**-3)",
    ],
    "bac-d-2011-sn-pc-ex3": [
        "abs(N(Rational(165, 10)*10**-3/(Rational(6, 100))**2) - Rational(458, 100)) < 0.005",
        "abs(N(Rational(1, 2)*(5 - Rational(458, 100))) - Rational(21, 100)) < 0.001",
        "abs(N(Rational(458, 100)*3) - Rational(137, 10)) < 0.05 and abs(N(Rational(458, 100)*Rational(18, 100)) - Rational(82, 100)) < 0.005",
        "abs(N((-1/sqrt(3) + sqrt(Rational(161, 3)))/(2*Rational(20, 3))) - Rational(51, 100)) < 0.005",
        "abs(N(sqrt(1 + 40)) - Rational(64, 10)) < 0.01",
    ],
    "bac-d-2011-sn-pc-ex4": [
        "abs(N(sqrt(4*Rational(16, 10)*10**-19*5000/(24*Rational(167, 100)*10**-27))) - Rational(28, 10)*10**5) < 3000",
        "abs(N(1/Rational(2, 10)*sqrt(24*Rational(167, 100)*10**-27*5000/(Rational(16, 10)*10**-19))) - Rational(177, 1000)) < 0.0005",
        "abs(N(asin(Rational(5, 100)/Rational(177, 1000))*180/pi) - Rational(164, 10)) < 0.05",
        "abs(N(Rational(25, 1000)**2*Rational(2, 10)**2*Rational(16, 10)*10**-19/(24*Rational(167, 100)*10**-27)) - Rational(998, 10)) < 0.05",
        "abs(N(Rational(25, 1000)**2*Rational(2, 10)**2*Rational(16, 10)*10**-19/(23*Rational(167, 100)*10**-27)) - Rational(1041, 10)) < 0.05",
    ],
}
