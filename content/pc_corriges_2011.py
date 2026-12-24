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

from pc_chapitres import AB, CH, CIN, GRAV, LAP, MCU, OPT, ORG, OSC, RLC  # noqa: E402,F401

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
""", CH, "fichier", chapitres=[MCU], note="Écarts corrigés : en 4.2 le fichier prend Δ = 53,7 pour √Δ et trouve xP = 0,55 m (on trouve 0,51 m) ; en 3, l'énoncé dit t = 3 s alors que le corrigé calcule à t = 3τ : les deux valeurs sont données.")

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


# ═══════════════════════════════ D 2011 — session complémentaire ═══════════════
# Fichier PC_D_2011_sc_corrige.pdf : « Solution » des Annales 2005-2014 de l'IPN,
# sans mention de restriction → corrigés transcrits.

_add("bac-d-2011-sc-pc-ex1", r"""
**Exercice 1**

On fait réagir un ester E, de formule brute $C_6H_{12}O_2$ sur l'eau et on obtient un composé A et un composé B.

• En présence de A seul, la solution de permanganate de potassium en milieu acide reste violette.

• En présence de B seul, la solution de permanganate de potassium en milieu acide se décolore et il apparaît dans le milieu un nouveau composé organique C.

• C donne un précipité jaune avec la 2,4-dinitrophénylhydrazine (DNPH) mais ne réagit pas avec la liqueur de Fehling.

**1.** Comment s'appelle la réaction de l'eau avec les esters ? Quelles sont ses caractéristiques ?

**2.1.** Indiquer les fonctions chimiques de A, B et C. Justifier.

**2.2.** On prépare une solution aqueuse de 3g de A. Cette solution est acide. Il faut y ajouter 100 mL de solution d'hydroxyde de sodium de concentration 0,5 mol/L pour obtenir l'équivalence acido-basique. En déduire la masse molaire moléculaire, la formule brute, la formule semi-développée et le nom de A.

**2.3.** Donner la formule brute de B. Quelles sont les formules semi-développées et les noms des isomères ayant la même formule brute et la même fonction que B ? Quelle est alors la formule semi-développée et le nom de B ?

**2.4.** Donner la formule semi-développée et le nom de E.

**2.5.** Ecrire l'équation-bilan correspondant à l'hydrolyse de E.

Données : C : 12 g/mol O: 16 g/mol H: 1 g /mol
""", r"""
**1.** La réaction entre un ester et l'eau s'appelle l'hydrolyse de l'ester. Elle est lente, athermique et limitée (réversible).

**2.1.**
- A est un acide carboxylique : il ne réagit pas avec le permanganate de potassium (et sa solution est acide, question 2.2).
- B est un alcool secondaire : par oxydation ménagée, il se transforme en cétone.
- C est une cétone : il réagit avec la DNPH mais pas avec la liqueur de Fehling.

**2.2.** À l'équivalence acido-basique : $n_A = n_B = C_BV_B = 100 \times 10^{-3} \times 0{,}5 = 5 \times 10^{-2}\ \text{mol}$.

$m_A = n_AM_A \Rightarrow M_A = \dfrac{m_A}{n_A} = \dfrac{3}{5 \times 10^{-2}} = 60\ \text{g/mol}$ ; $M(C_nH_{2n}O_2) = 14n + 32 = 60 \Rightarrow n = \dfrac{60 - 32}{14} = 2$.

La formule brute de l'acide A est $C_2H_4O_2$ ; formule semi-développée : $CH_3-COOH$, acide éthanoïque.

**2.3.** E ($C_6H_{12}O_2$) + $H_2O$ → A ($C_2H_4O_2$) + B : la formule brute de B est $C_4H_{10}O$.

Les alcools de formule $C_4H_{10}O$ :
1. $CH_3-CH_2-CH_2-CH_2OH$ : butan-1-ol ;
2. $CH_3-CH(OH)-CH_2-CH_3$ : butan-2-ol ;
3. $CH_3-CH(CH_3)-CH_2OH$ : 2-méthylpropan-1-ol ;
4. $CH_3-C(CH_3)(OH)-CH_3$ : 2-méthylpropan-2-ol.

B est le seul alcool secondaire : $CH_3-CH(OH)-CH_2-CH_3$, butan-2-ol.

**2.4.** E : $CH_3-COO-CH(CH_3)-CH_2-CH_3$, éthanoate de 1-méthylpropyle.

**2.5.** $CH_3-COO-CH(CH_3)-CH_2-CH_3 + H_2O \rightleftharpoons CH_3-COOH + CH_3-CH(OH)-CH_2-CH_3$
""", ORG, "fichier", note="Formule de E corrigée (le fichier écrit CH3-COO-CH(CH3)-CH-CH3) ; le nom du 2-méthylpropan-2-ol est attribué à sa propre formule.")

_add("bac-d-2011-sc-pc-ex2", r"""
**Exercice 2**

Un élève désire montrer expérimentalement que le couple acide méthanoïque HCOOH-ion méthanoate $HCOO^-$ met en jeu un acide faible et une base faible. Il détermine la valeur du pKa de ce couple. Pour cela il mesure le pH de trois solutions aqueuses.

**1.** Il dispose d'une solution aqueuse S d'acide méthanoïque de concentration $4.10^{-2}$mol/L.

Le pH-mètre indique la valeur 2,6.

**1.1.** Pourquoi cette mesure permet-elle d'affirmer que l'acide méthanoïque est un acide faible dansl'eau ? Justifier.

**1.2.** Ecrire l'équation-bilan de la réaction de l'acide méthanoïque avec l'eau.

**1.3.** Calculer les concentrations des espèces chimiques présentes en solution et vérifier que pKa≈3,8.

**2.** L'élève mesure ensuite le pH d'une solution aqueuse S' de méthanoate de sodium, de concentration $4.10^{-2}$mol/L. Il trouve 8,2.Le méthanoate de sodium NaHCOO est un corps pur ionique dont les ions se dispersent totalement en solution.

**2.1.** Pourquoi cette mesure permet-elle d'affirmer que l'ion méthanoate est une base faible dans l'eau ? Justifier.

**2.2.** L'élève ajoute à la solution S' quelques gouttes d'une solution d'acide chlorhydrique de concentration 1mol/L. Le pH vaut alors 5,2. Indiquer sans calcul sur une échelle de pH, quelle est l'espèce majoritaire du couple étudié dans le mélange.

**3.** Enfin l'élève mélange 20mL de la solution S et 20mL de la solution S'. La mesure au pH-mètre indique 3,8. Déterminer les quantités de matière d'acide méthanoïque initialement présent dans l'échantillon de S et d'ion méthanoate initialement présent dans l'échantillon de S'. En considérant que ces espèces n'ont subi qu'un effet de dilution lors du mélange ; déduire la valeur du pKa du couple considéré.
""", r"""
**1.1.** Pour un acide fort, on aurait $pH = -\log C = -\log(4 \times 10^{-2}) = 1{,}4$ ; or $pH = 2{,}6 \neq 1{,}4$ : l'acide méthanoïque ne réagit pas totalement avec l'eau, c'est un acide faible.

**1.2.** $HCOOH + H_2O \rightleftharpoons HCOO^- + H_3O^+$

**1.3.** Espèces chimiques : $HCOOH$, $H_2O$, $HCOO^-$, $H_3O^+$, $OH^-$.
- $[H_3O^+] = 10^{-pH} = 2{,}5 \times 10^{-3}\ \text{mol/L}$ ; $[OH^-] = 10^{pH - 14} = 3{,}98 \times 10^{-12}\ \text{mol/L}$.
- Électroneutralité : $[HCOO^-] + [OH^-] = [H_3O^+] \Rightarrow [HCOO^-] = [H_3O^+] - [OH^-] \approx 2{,}5 \times 10^{-3}\ \text{mol/L}$.
- Conservation de la matière : $[HCOO^-] + [HCOOH] = C_a \Rightarrow [HCOOH] = 4 \times 10^{-2} - 2{,}5 \times 10^{-3} = 3{,}75 \times 10^{-2}\ \text{mol/L}$.

$$K_a = \frac{[H_3O^+][HCOO^-]}{[HCOOH]} = \frac{(2{,}5 \times 10^{-3})^2}{3{,}75 \times 10^{-2}} \approx 1{,}67 \times 10^{-4} \quad ; \quad pK_a = -\log K_a \approx 3{,}8$$

**2.1.** Pour une base forte de même concentration, on aurait $pH = 14 + \log C = 12{,}6$ ; or $pH = 8{,}2 \neq 12{,}6$ : l'ion méthanoate est une base faible.

**2.2.** Sur l'échelle de pH : $pK_a - 1 = 2{,}8$ ; $pK_a = 3{,}8$ ; $pK_a + 1 = 4{,}8$ ; $pH = 5{,}2 > pK_a + 1$. Dans cette solution, l'espèce majoritaire est l'ion $HCOO^-$.

**3.** $n_{HCOOH} = C_aV_a = 20 \times 10^{-3} \times 4 \times 10^{-2} = 8 \times 10^{-4}\ \text{mol}$ ; $n_{HCOO^-} = C_bV_b = 20 \times 10^{-3} \times 4 \times 10^{-2} = 8 \times 10^{-4}\ \text{mol}$.

Après le mélange ($V_S = 40\ \text{mL}$) : $[HCOOH] = \dfrac{8 \times 10^{-4}}{40 \times 10^{-3}} = 2 \times 10^{-2}\ \text{mol/L}$ et $[HCOO^-] = 2 \times 10^{-2}\ \text{mol/L}$.

D'après la relation de Henderson : $pH = pK_a + \log\dfrac{[HCOO^-]}{[HCOOH]} = pK_a + \log 1 \Rightarrow pK_a = pH = 3{,}8$.
""", AB, "fichier", note="Quantités de matière corrigées en 3 : 20 mL × 4.10^-2 mol/L = 8.10^-4 mol (le fichier écrit 8.10^-3 mol, mais garde les bonnes concentrations 2.10^-2 mol/L) ; justification de 2.1 complétée.")

_add("bac-d-2011-sc-pc-ex3", r"""
**Exercice 3**

Un pendule élastique horizontal est constitué d'un ressort (R) à spires non jointives de raideur K = 16N/m et d'un solide S de masse m=40g. Le pendule peut osciller librement sans amortissement ni frottement sur un banc horizontal.

A l'instant t=0, on lance le solide S à partir de sa position d'équilibre O avec une vitesse $\vec{V_0}$ de valeur $V_0$ = 1,4m/s suivant l'axe X'X (voir fig1).

*Figure : fig1, ressort horizontal fixé en X', solide S en O, vitesse $\vec{V_0}$ suivant X'X*

Le mouvement du solide est reporté au repère (O ; $\vec{i}$ ).

**1.** Déterminer la nature du mouvement et calculer sa période.

**2.** Trouver l'équation horaire du mouvement.

**3.** Donner l'expression de l'énergie mécanique du système (ressort+solide) en fonction de m, k, x et V à un instant t quelconque.

**4.** Au deuxième passage par la position d'équilibre S se détache du ressort, continue son mouvement et aborde en B une piste circulaire BC de rayon r = 10cm (fig2). Les frottements sont négligeables.

*Figure : Fig2, piste horizontale OAB puis quart de cercle BC de centre O', point M repéré par θ*

**4.1.** Calculer la vitesse au point B.

**4.2.** Déterminer l'expression de la vitesse du solide au point M et calculer sa valeur pour θ = $\widehat{CO'M}$ = 30°.

**4.3.** Calculer la valeur de la réaction de la piste au point M. On donne : g=10m/s².
""", r"""
**1.** $\sum \vec{F}_{ext} = m\vec{a} \Leftrightarrow \vec{P} + \vec{R} + \vec{T} = m\vec{a}$. Projection sur $x'x$ : $0 + 0 - T = ma \Rightarrow -Kx = m\ddot{x}$, soit $\ddot{x} + \dfrac{K}{m}x = 0$.

C'est une équation différentielle du second ordre, de solution $x = X_m\cos(\omega t + \varphi)$, de pulsation $\omega = \sqrt{\dfrac{K}{m}}$ : le mouvement est rectiligne sinusoïdal, de période $T = 2\pi\sqrt{\dfrac{m}{K}}$.

A.N. : $\omega = \sqrt{\dfrac{16}{40 \times 10^{-3}}} = 20\ \text{rad/s}$ ; $T = 2\pi\sqrt{\dfrac{40 \times 10^{-3}}{16}} = 0{,}314\ \text{s}$.

**2.** Calcul de $X_m$ : le système est conservatif.
$$E_m(x = 0) = E_m(x = X_m) \Leftrightarrow \frac{mV_0^2}{2} = \frac{KX_m^2}{2} \Rightarrow X_m = V_0\sqrt{\frac{m}{K}} = 1{,}4 \times \sqrt{\frac{40 \times 10^{-3}}{16}} = 0{,}07\ \text{m}$$
Calcul de $\varphi$, d'après les conditions initiales ($t = 0$ : $x_0 = 0$, $V_0 = +1{,}4\ \text{m/s}$) avec $x = X_m\cos(\omega t + \varphi)$ et $V = -\omega X_m\sin(\omega t + \varphi)$ :
$$\cos\varphi = 0 \quad \text{et} \quad -\omega X_m\sin\varphi > 0 \Rightarrow \varphi = -\frac{\pi}{2}\ \text{rad}$$
L'équation horaire est : $x = 7 \times 10^{-2}\cos\left(20t - \dfrac{\pi}{2}\right)$ (en m).

**3.** L'énergie mécanique : $E_m = \dfrac{mV^2}{2} + \dfrac{Kx^2}{2}$

**4.1.** La vitesse de passage par la position d'équilibre est $V_{max} = \omega X_m = 20 \times 0{,}07 = 1{,}4\ \text{m/s}$. Entre O et B : $\vec{P} + \vec{R}_n = m\vec{a}$ ; projection suivant OB : $0 + 0 = ma \Rightarrow a = 0$, le mouvement est rectiligne uniforme, donc $V_B = V_{max} = 1{,}4\ \text{m/s}$.

**4.2.** Théorème de l'énergie cinétique entre B et M : $\dfrac{mV_M^2}{2} - \dfrac{mV_B^2}{2} = W(\vec{P}) + W(\vec{R}_n) = -mgh + 0$, avec $h = O'B - O'M' = r(1 - \sin\theta)$ :
$$V_M = \sqrt{V_B^2 - 2gr(1 - \sin\theta)} = \sqrt{1{,}4^2 - 2 \times 10 \times 0{,}1 \times (1 - 0{,}5)} = \sqrt{0{,}96} \approx 0{,}98\ \text{m/s}$$

**4.3.** $\vec{P} + \vec{R}_n = m\vec{a}$ ; projection suivant la normale orientée vers le centre O' :
$$-P\cos\left(\frac{\pi}{2} + \theta\right) + R_n = m\frac{V_M^2}{r} \Rightarrow R_n = mg\sin\theta + m\frac{V_M^2}{r}$$
A.N. : $R_n = 40 \times 10^{-3} \times \left(10 \times 0{,}5 + \dfrac{0{,}96}{0{,}1}\right) = 0{,}58\ \text{N}$.
""", OSC, "fichier", chapitres=[CH], note="Écarts corrigés : le fichier prend ω = π/10 rad/s (au lieu de 20 rad/s), d'où une vitesse en O de 7π.10^-3 m/s et R = 0,36 N ; il écrit aussi mV²/2 au lieu de mV²/r en 4.3. Avec ω = 20 rad/s : VB = 1,4 m/s, VM = 0,98 m/s et R = 0,58 N.")

_add("bac-d-2011-sc-pc-ex4", r"""
**Exercice 4**

Un dispositif interférentiel comporte deux sources lumineuses $S_1$ et $S_2$ ponctuelles émettant en concordance de phase une radiation monochromatique de longueur d'onde λ . La distance entre $S_1$ et $S_2$ est a=2mm.

On place un écran E parallèle au plan formé par $S_1$ et $S_2$ à une distance D de ce dernier.

**1.** Pour D=$D_1$ l'interfrange du système d'interférences obtenu est $i_1$=0,54mm. Lorsqu'on augmente D de 0,5m l'interfrange devient $i_2$=0,72mm.

**1.1.** Rappeler la définition de l'interfrange.

**1.2.** Déduire des données la valeur de $D_1$ et celle de λ .

**2.** On fixe D à 2m ; les faisceaux issus de $S_1$ et $S_2$ ont chacun pour angle d'ouverture α =0,008rad et les bords des faisceaux sont parallèles deux à deux.

**2.1.** Représenter les faisceaux émis et hachurer le champ d'interférences. Déterminer la largeur l du champ d'interférences.

**2.2.** Déterminer le nombre de franges brillantes et celui de franges sombres sur l'écran.

**3.** Quel est l'abscisse du milieu de la quatrième frange brillante comptée à partir de la frange centrale d'ordre zéro.

**4.** Les sources $S_1$ et $S_2$ émettent à présent en plus de la radiation précédente une autre radiation λ' = 0, 64 μm.

A quelle distance de la frange centrale observe-t-on la première coïncidence entre les milieux des franges brillantes.
""", r"""
**1.1.** L'interfrange est la distance entre les milieux de deux franges successives de même nature (deux franges brillantes ou deux franges sombres consécutives).

**1.2.** $i_1 = \dfrac{D_1\lambda}{a}$ et $i_2 = \dfrac{(D_1 + 0{,}5)\lambda}{a}$, donc $\dfrac{i_1}{i_2} = \dfrac{D_1}{D_1 + 0{,}5} \Rightarrow D_1 = \dfrac{0{,}5\,i_1}{i_2 - i_1}$.

A.N. : $D_1 = \dfrac{0{,}5 \times 0{,}54}{0{,}72 - 0{,}54} = 1{,}5\ \text{m}$.

Calcul de $\lambda$ : $i_1 = \dfrac{D_1\lambda}{a} \Rightarrow \lambda = \dfrac{i_1a}{D_1} = \dfrac{0{,}54 \times 10^{-3} \times 2 \times 10^{-3}}{1{,}5} = 0{,}72 \times 10^{-6}\ \text{m} = 0{,}72\ \mu\text{m}$.

**2.1.** Les deux faisceaux, d'ouverture $\alpha$, se recouvrent à partir de la distance $d$ des sources ; le champ d'interférences est la partie commune aux deux faisceaux. L'angle étant petit :
$$\frac{l/2}{D - d} = \tan\frac{\alpha}{2} \approx \frac{\alpha}{2} \Rightarrow l = \alpha(D - d) \quad (1)$$
D'autre part $\tan\dfrac{\alpha}{2} = \dfrac{a/2}{d} \Rightarrow d = \dfrac{a}{\alpha}$ (2). On remplace $d$ dans (1) :
$$l = \alpha D - a = 0{,}008 \times 2 - 2 \times 10^{-3} = 14 \times 10^{-3}\ \text{m} = 14\ \text{mm}$$

**2.2.** Avec $D = 2\ \text{m}$ : $i = \dfrac{\lambda D}{a} = \dfrac{0{,}72 \times 10^{-6} \times 2}{2 \times 10^{-3}} = 0{,}72 \times 10^{-3}\ \text{m}$.
- Franges brillantes : $x = Ki$ avec $-\dfrac{l}{2} \leq Ki \leq \dfrac{l}{2}$, soit $-9{,}7 \leq K \leq 9{,}7 \Rightarrow -9 \leq K \leq 9$ : il y a 19 franges brillantes.
- Franges sombres : $x = (2K + 1)\dfrac{i}{2}$ avec $-\dfrac{l}{2i} - \dfrac{1}{2} \leq K \leq \dfrac{l}{2i} - \dfrac{1}{2}$, soit $-10{,}2 \leq K \leq 9{,}2 \Rightarrow -10 \leq K \leq 9$ : il y a 20 franges sombres.

**3.** Le milieu de la quatrième frange brillante est à quatre interfranges de la frange centrale : $x_4 = 4 \times 0{,}72 \times 10^{-3} = 2{,}88 \times 10^{-3}\ \text{m}$.

**4.** Pour $\lambda' = 0{,}64\ \mu\text{m}$ : $i' = \dfrac{\lambda'D}{a} = 0{,}64 \times 10^{-3}\ \text{m}$. Il y a coïncidence quand $Ki = K'i'$, soit $\dfrac{K}{K'} = \dfrac{i'}{i} = \dfrac{\lambda'}{\lambda} = \dfrac{0{,}64}{0{,}72} = \dfrac{8}{9}$.

La première coïncidence a lieu entre la frange brillante n° 8 de la radiation $\lambda$ et la frange brillante n° 9 de la radiation $\lambda'$, à l'abscisse $x = 8i = 9i' = 5{,}76 \times 10^{-3}\ \text{m}$ de la frange centrale.
""", OPT, "fichier", note="Écart corrigé en 4 : le fichier inverse le rapport (K1/K2 = 9/8) et trouve x = 9 × 0,72 mm = 6,48 mm ; la coïncidence est 8i = 9i' = 5,76 mm. Le schéma des faisceaux est décrit en mots.")


# ═══════════════════════════════ C 2011 — session normale ═════════════════════
# Recueil IPN « Corrigé des sujets du baccalauréat 7e C 2002-2012 »
# (PC_C_recueil_2002-2012_corrige.pdf, p. 149-154), sans restriction d'usage →
# corrigés transcrits ; parties absentes complétées par BacUp, erreurs notées.

_add("bac-c-2011-sn-pc-ex1", r"""
**Exercice 1**

L'éthanoate de butyle est un composé organique noté E.

**1.** Donner la formule semi-développée de ce composé organique. Quel est le nom de sa fonction chimique?

**2.** Le composé E est obtenu par une réaction entre un acide carboxylique A et un alcool B.

**2.1.** Ecrire les formules semi-développées des composés A et B. Les nommer.

**2.2.** Ecrire l'équation qui permet d'obtenir le composé E, à partir de A et de B,.

**3.** On introduit dans un ballon 0,5 mol de A, 0,5 mol de B et 2 mL d'acide sulfurique.

La température du chauffe -ballon est réglée à 65 °C.

*Figure : courbe n(E) en mol en fonction de t(h) de 0 à 60, valeurs 0,1 à 0,3, avec deux tangentes*

*D'après le corrigé :* les coefficients directeurs des tangentes tracées aux instants $t_1 = 12\ \text{h}$ et $t_2 = 25\ \text{h}$ valent respectivement $10^{-2}\ \text{mol/h}$ et $0{,}39 \times 10^{-2}\ \text{mol/h}$.

**3.1.** Quel est le nom de la réaction chimique réalisée entre A et B? Quelles sont ses caractéristiques ?

**3.2.** On suit l'évolution temporelle de cette réaction, réalisée à volume constant, en déterminant, la quantité de matière n(E) formée. On obtient la courbe ci-contre:

Définir la vitesse V(t) de formation du composé E. La calculer aux instants $t_1$ =12 h et $t_2$ =25h, on trouve $V(t_1) > V(t_2)$. Quel est le facteur cinétique responsable de la variation de V(t) au cours du temps?

""", r"""
**1.** $CH_3-COO-CH_2-CH_2-CH_2-CH_3$ : c'est un ester.

**2.1.** A : $CH_3-COOH$, acide éthanoïque ; B : $CH_3-CH_2-CH_2-CH_2OH$, butan-1-ol.

**2.2.** $CH_3-COOH + CH_3-CH_2-CH_2-CH_2OH \rightleftharpoons CH_3-COO-CH_2-CH_2-CH_2-CH_3 + H_2O$

**3.1.** La réaction est une réaction d'estérification ; ses caractéristiques sont : athermique, réversible (limitée), lente.

**3.2.** La vitesse est la valeur absolue du coefficient directeur de la tangente à la courbe au point d'abscisse t donné : $V(t) = \dfrac{dn(E)}{dt}$.
- À $t = 12\ \text{h}$ : $V = 10^{-2}\ \text{mol/h}$ ;
- À $t = 25\ \text{h}$ : $V = 0{,}39 \times 10^{-2}\ \text{mol/h}$.

Le facteur cinétique responsable de la variation de V est la concentration des réactifs, qui diminue au cours du temps.
""", ORG, "fichier", chapitres=[CIN], note="Le fichier écrit les vitesses en mol/L.min ; la courbe donne n(E) en mol en fonction de t en heures, d'où des vitesses en mol/h.")

_add("bac-c-2011-sn-pc-ex2", r"""
**Exercice 2**

**1.** On dispose d'une solution d'acide chlorhydrique de pH=2,1 obtenue en dissolvant un volume gazeux V de chlorure d'hydrogène.

Ecrire l'équation de la réaction de dissolution du chlorure d'hydrogène dans l'eau.

Déterminer la quantité n, d'ions hydronium (oxonium) présents dans 1 L de solution.

Calculer le volume V de gaz dissout. volume molaire : $V_m$=24 L/mol.

**2.** On considère d'autre part 1 L de solution d'acide éthanoïque dont le pH vaut 2,9, obtenue en dissolvant 0,1 mol d'acide éthanoïque dans un litre de solution. On notera $C_1$ la concentration de cette solution.

Déterminer la quantité $n_1$, d'ions hydronium présents dans 10m L de la solution et écrire l'équation qui traduit la réaction de l'acide éthanoïque avec l'eau.

**3.** On dilue 10mL de la solution d'acide éthanoïque de concentration $C_1$ pour obtenir 100 mL d'une solution de concentration molaire $C_2$ = 0,01 mol/L.

**3.1.** Indiquer les opérations à réaliser pour faire cette dilution.

**3.2.** Le pH de la solution diluée est 3,4. Déterminer la quantité $n_2$ d'ions hydronium présents dans cette solution diluée. Comparer $n_1$ et $n_2$ et conclure quant à l'effet d'une dilution.

**3.3.** Si on effectuait la même dilution sur la solution d'acide chlorhydrique de pH=2,1, quel serait le pH de la solution diluée ?

""", r"""
**1.** $HCl + H_2O \rightarrow H_3O^+ + Cl^-$

$n_{H_3O^+} = CV = 10^{-2{,}1} \times 1 \approx 7{,}94 \times 10^{-3}\ \text{mol}$.

Le volume gazeux dissous : $\dfrac{V_g}{V_m} = n_{H_3O^+} \Rightarrow V_g = n_{H_3O^+} \cdot V_m = 10^{-2{,}1} \times 24 \approx 190{,}6 \times 10^{-3}\ \text{L}$.

**2.** $n_1 = [H_3O^+]V = 10^{-2{,}9} \times 10 \times 10^{-3} \approx 1{,}26 \times 10^{-5}\ \text{mol}$.

$CH_3-COOH + H_2O \rightleftharpoons CH_3-COO^- + H_3O^+$

**3.1.** Pour faire cette dilution :
- on prélève par une pipette jaugée le volume à diluer (10 mL) ;
- on introduit ce volume dans une fiole jaugée de volume $V = 100\ \text{mL}$, puis on complète avec l'eau distillée jusqu'au trait de jauge et on agite pour homogénéiser.

**3.2.** $n_2 = 10^{-pH} \cdot V = 10^{-3{,}4} \times 0{,}1 \approx 3{,}98 \times 10^{-5}\ \text{mol}$.

$n_2 > n_1$ : la dilution augmente le nombre de moles de $H_3O^+$ de l'acide faible (elle favorise son ionisation).

**3.3.** Pour l'acide fort, la dilution conserve le nombre de moles de $H_3O^+$ : avant la dilution, $n(H_3O^+) = 10^{-2{,}1} \times 10 \times 10^{-3} \approx 7{,}9 \times 10^{-5}\ \text{mol}$ ; après la dilution, $n(H_3O^+) = \dfrac{C}{10} \times 100 \times 10^{-3} \approx 7{,}9 \times 10^{-5}\ \text{mol}$.

*Complément BacUp (non officiel).* La concentration est divisée par 10 : $pH' = -\log\dfrac{C}{10} = pH + 1 = 3{,}1$.
""", AB, "fichier")

_add("bac-c-2011-sn-pc-ex3", r"""
**Exercice 3**

Un solide S de masse m=400g, abandonné sans vitesse initiale, glisse sur un plan incliné d'un angle α par rapport au plan horizontal. Il part du point O sans vitesse initiale et passe entre deux cellules photoélectriqueA et C. Un index I solidaire du solide S, déclenche un chronomètre au passage en A et l'arrête en C. La durée enregistrée par le chronomètre est Δt=0,05s.

On pourra considérer que la mesure de la vitesse entre A et C permet de connaître avec une bonne précision la vitesse instantanée en B milieu de AC (voir fig1).

*Figure : fig1, plan incliné MN d'angle α, points O, I, A, B, C, hauteur MH*

On donne OB=1m ; AC=0,1m, MN=2m ; MH=0,6m.

**1.** Calculer l'angle α.

**2.1.** Calculer la variation de l'énergie cinétique du solide entre Oet B puis la somme des travaux des forces appliquées en négligeant les frottements.

**2.2.** Que peut-on affirmer à propos de ce résultat.

**3.** Par application du théorème de l'énergie cinétique, en déduire la valeur de la force de frottement que l'on supposera constante et parallèle à la ligne de plus grande pente du plan incliné. (0,5pt)

**4.** Sur la figure 2 on donne la représentation graphique de l'énergie mécanique E du système {solide, terre} en fonction de x.

*Figure : Fig2, droite E(J) en fonction de x(m), de 0,8 J en x = 0 à 0 en x = 2 m*

**4.1.** Déterminer graphiquement l'expression de E en fonction de x; la retrouver théoriquement.(1pt)

**4.2.** En déduire la position du plan de référence des énergies potentielles de pesanteur par rapport au point O.

**4.3.** Etablir les expressions analytiques de l'énergie potentielle $E_P$ et de l'énergie cinétique $E_C$ en fonction de x. En déduire la position où l'on a $E_C = E_P$.

""", r"""
**1.** $\sin\alpha = \dfrac{MH}{MN} = 0{,}3 \Rightarrow \alpha \approx 17°$.

**2.1.** $\Delta E_c = E_{cB} - E_{cO} = \dfrac{1}{2}mV_B^2$ ; or $V_B = \dfrac{AC}{\Delta t} = 2\ \text{m/s}$, d'où $\Delta E_c = 0{,}8\ \text{J}$.

$\sum W = W_{\vec{P}} + W_{\vec{R}} = mg \cdot OB\sin\alpha = 1{,}2\ \text{J}$ (la réaction, perpendiculaire au déplacement en l'absence de frottements, ne travaille pas).

**2.2.** $\Delta E_c \neq \sum W$ : il existe une force de frottement $\vec{f}$.

**3.** $\Delta E_c = W_{\vec{P}} + W_{\vec{f}} = W_{\vec{P}} - f \cdot OB \Rightarrow f = \dfrac{W_{\vec{P}} - \Delta E_c}{OB} = 0{,}4\ \text{N}$.

**4.1.** Graphiquement : $E_m = ax + b$ avec $a = \dfrac{0 - 0{,}8}{2 - 0} = -0{,}4$ et $b = 0{,}8$, donc $E_m = -0{,}4x + 0{,}8$.

Théoriquement : $\Delta E_m = W_{\vec{f}} \Rightarrow E_m - E_0 = -fx$, soit $E_m = -fx + E_{pO}$ (en O, $E_{cO} = 0$), avec $f = 0{,}4\ \text{N}$ et $E_{pO} = 0{,}8\ \text{J}$.

**4.2.** $E_{pO} = mgh \Rightarrow h = \dfrac{E_{pO}}{mg} = 0{,}2\ \text{m}$ : le plan de référence est situé à une hauteur $h = 0{,}2\ \text{m}$ en dessous du plan horizontal passant par O.

**4.3.** $E_p = mgh = mg(0{,}2 - x\sin\alpha) \Rightarrow E_p = -1{,}2x + 0{,}8$ ; donc $E_c = E_m - E_p = 0{,}8x$.

Position pour laquelle $E_c = E_p$ : $0{,}8x = -1{,}2x + 0{,}8 \Rightarrow x = 0{,}4\ \text{m}$.
""", CH, "fichier", note="Le fichier écrit Epo = 0,4 J en 4.1, puis utilise Epo = 0,8 J en 4.2 ; d'après le graphe (E = 0,8 J en x = 0), Epo = 0,8 J. Le schéma du plan de référence est décrit en mots.")

_add("bac-c-2011-sn-pc-ex4", r"""
**Exercice 4**

Les particules se propagent dans le vide et on néglige leur poids devant les autres forces

**1.** Dans un spectrographe de masse des ions $^{24}Mg^{2+}$ produits dans une chambre d'ionisation pénètrent sans vitesse dans un accélérateur constitué de deux plaques métalliques P et P' entre lesquelles est appliquée une tension électrique réglable $U=V_P – V_{P'}$.

*Figure : fig1, plaques P et P', zone carrée de champ magnétique*

Etablir l'expression de la vitesse de l'ion à son passage par le point O en fonction de m, e et U. la calculer.

**2.** A la sortie de l'accélérateur les ions passent dans un champ magnétique $\vec{B}$, perpendiculaire au plan de la figure1.

**2.1.** Déterminer le sens du champ magnétique $\vec{B}$ pour que les ions soient déviés vers le haut.

**2.2.** Montrer que le mouvement, dans le champ magnétique $\vec{B}$, des ions est uniforme et circulaire. Déterminer l'expression du rayon de la trajectoire en fonction de e, U, B et m. Calculer sa valeur.

*Figure : fig2, plaques P et P', deux demi-cercles aboutissant en C et C' dans la zone de réception*

**3.** Dans une deuxième expérience on place dans la chambre d'ionisation un mélange d'isotopes de magnésium $^{23}Mg^{2+}$ et $^{24}Mg^{2+}$ de masses respectives m et m' qui parviennent en C et C' dans la zone de réception indiquée sur la figure2.

Exprimer la distance CC' entre les traces des deux types d'ions à leur arrivée dans la zone de réception en fonction de B, m, m', U et e. Calculer CC'.

Donnée : $mp=1,67.10^{-27}$ Kg , B = 0,2T ; U= 5000V. $e = 1,6.10^{-19}$

""", r"""
**1.** Théorème de l'énergie cinétique entre P et P' : $\dfrac{1}{2}mV_0^2 = 2eU \Rightarrow V_0 = 2\sqrt{\dfrac{eU}{m}}$, avec $m = 24m_p$ : $V_0 \approx 2{,}8 \times 10^5\ \text{m/s}$.

**2.1.** Pour que les ions (de charge positive) soient déviés vers le haut, $\vec{B}$ est entrant ($\otimes$).

**2.2.** $\sum \vec{F}_{ex} = m\vec{a} \Rightarrow \vec{F}_m = m\vec{a}$.
- Projection sur la tangente : $a_t = 0 \Rightarrow V = V_0$ : mouvement uniforme.
- Projection sur la normale : $F_m = ma_n \Rightarrow 2eV_0B = m\dfrac{V_0^2}{r}$, d'où $r = \dfrac{mV_0}{2eB}$ : mouvement circulaire.

Or $V_0 = 2\sqrt{\dfrac{eU}{m}} \Rightarrow r = \dfrac{1}{B}\sqrt{\dfrac{mU}{e}} \approx 0{,}18\ \text{m}$.

**3.** $CC' = 2(r' - r) = \dfrac{2}{B}\sqrt{\dfrac{U}{e}}\left(\sqrt{m'} - \sqrt{m}\right) \approx 7{,}5 \times 10^{-3}\ \text{m}$.
""", MCU, "fichier", chapitres=[LAP], note="Le fichier arrondit CC' à 7.10^-3 m ; le calcul donne 7,5.10^-3 m.")

_add("bac-c-2011-sn-pc-ex5", r"""
**Exercice 5**

Un générateur de courant alternatif sinusoïdal, à fréquence variable maintient entre les bornes M et N d'un circuit série une tension efficace constante $U_{MN}$=120V. Ce circuit comprend un conducteur de résistance R, une bobine d'inductance L de résistance négligeable et un condensateur de capacité C.

La pulsation du courant étant fixée à la valeur ω, on mesure les grandeurs efficaces suivantes :I=0,8A; $U_{MP}$=72V ; $U_{PQ}$=32V.

**1.** Calculer la résistance R et l'impédance $Z_L$ de la bobine.

**2.** Sachant que l'impédance du condensateur est supérieure à celle de la bobine ; calculer:

**2.1.** La tension $U_{QN}$ aux bornes du condensateur et l'impédance de ce condensateur.

**2.2.** Le déphasage de la tension d'alimentation par rapport au courant.

**2.3.** La puissance moyenne consommée par ce circuit R.L.C.

**3.** Sachant qu'un courant de pulsation $ω_o=10^3$ rad/s est en phase avec la tension $u_{MN}$ aux bornes du circuit ; calculer la pulsation ω du courant utilisé, l'inductance L et la capacité C.

""", r"""
**1.** $R = \dfrac{U_{MP}}{I} = \dfrac{72}{0{,}8} = 90\ \Omega$.

Calcul de $Z_L$ : $Z_L = \dfrac{U_{PQ}}{I} = \dfrac{32}{0{,}8} = 40\ \Omega$.

**2.1.** $Z_C > Z_L$ : le circuit est capacitif. D'après la construction de Fresnel (les tensions $U_{PQ}$ et $U_{QN}$ sont perpendiculaires à $U_{MP}$ et de sens opposés) :
$$U_{MN}^2 = U_{MP}^2 + (U_{QN} - U_{PQ})^2 \Rightarrow U_{QN} = \sqrt{U_{MN}^2 - U_{MP}^2} + U_{PQ} = \sqrt{120^2 - 72^2} + 32 = 128\ \text{V}$$
Calcul de $Z_C$ : $Z_C = \dfrac{U_{QN}}{I} = \dfrac{128}{0{,}8} = 160\ \Omega$.

**2.2.** $\cos\varphi = \dfrac{U_{MP}}{U_{MN}} = \dfrac{72}{120} = 0{,}6 \Rightarrow \varphi \approx -0{,}93\ \text{rad}$ (la tension est en retard sur le courant).

**2.3.** Puissance moyenne : $P = UI\cos\varphi = 120 \times 0{,}8 \times 0{,}6 = 57{,}6\ \text{W}$.

**3.** À la résonance : $LC\omega_0^2 = 1$ (1). Or $Z_L = L\omega$ et $Z_C = \dfrac{1}{C\omega}$, donc $\dfrac{Z_L}{Z_C} = \dfrac{1}{4} = LC\omega^2$ (2).

De (1) et (2) : $\omega = \dfrac{\omega_0}{2} = 500\ \text{rad/s}$, d'où $L = \dfrac{Z_L}{\omega} = 8 \times 10^{-2}\ \text{H}$ et $C = \dfrac{1}{Z_C\omega} = 12{,}5\ \mu\text{F}$.
""", RLC, "fichier", note="La construction de Fresnel du fichier est décrite en mots. Coquille de l'énoncé extrait « l_inductance » rétablie en « l'inductance ».")

# ═══════════════════════════════ C 2011 — session complémentaire ══════════════
# Recueil IPN « Corrigé des sujets du baccalauréat 7e C 2002-2012 »
# (PC_C_recueil_2002-2012_corrige.pdf, p. 155-162), sans restriction d'usage →
# corrigés transcrits ; parties fausses ou absentes refaites par BacUp, notées.

_add("bac-c-2011-sc-pc-ex1", r"""
**Exercice 1**

On fait réagir un ester E, de formule brute $C_6H_{12}O_2$ sur l'eau et on obtient un composé A et un composé B.

• En présence de A seul, la solution de permanganate de potassium en milieu acide reste violette.

• En présence de B seul, la solution de permanganate de potassium en milieu acide se décolore et il apparaît dans le milieu un nouveau composé organique C.

• C donne un précipité jaune avec la 2,4-dinitrophénylhydrazine (DNPH) mais ne réagit pas avec la liqueur de Fehling.

**1.** Indiquer les fonctions chimiques de A, B et C. Justifier.

**2.** On prépare une solution aqueuse de 3g de A. Cette solution est acide. Il faut y ajouter 100 mL de solution d'hydroxyde de sodium de concentration 0,5 mol/L pour obtenir l'équivalence acido-basique. En déduire la masse molaire moléculaire, la formule brute, la formule semi-développée et le nom de A.

**3.** Quelle est alors la formule semi-développée et le nom de B ?

**4.** Donner la formule semi-développée et le nom de E.

**5.** Ecrire l'équation-bilan correspondant à l'hydrolyse de E.

Données : C : 12 g/mol O: 16 g/mol H: 1 g /mol

""", r"""
**1.** A est un acide carboxylique : il ne réagit pas avec le permanganate de potassium.

B est un alcool : il réagit avec le permanganate de potassium (il est oxydé).

C est une cétone : il réagit avec la DNPH mais pas avec la liqueur de Fehling.

**2.** À l'équivalence : $n_A = C_BV_B = 100 \times 10^{-3} \times 0{,}5 = 5 \times 10^{-2}\ \text{mol}$.

$n_A = \dfrac{m}{M} \Rightarrow M = \dfrac{m}{n_A} = \dfrac{3}{5 \times 10^{-2}} = 60\ \text{g/mol}$.

$M(C_nH_{2n}O_2) = 14n + 32 = 60 \Rightarrow n = \dfrac{60 - 32}{14} = 2$.

La formule brute est $C_2H_4O_2$ ; la formule semi-développée : $CH_3-COOH$, acide éthanoïque.

**3.** B a pour formule brute $C_4H_{10}O$ ; son oxydation donne une cétone, c'est donc un alcool secondaire : $CH_3-CHOH-CH_2-CH_3$, butan-2-ol.

**4.** E : $CH_3-COO-CH(CH_3)-CH_2-CH_3$, éthanoate de 1-méthylpropyle.

**5.** $CH_3-COO-CH(CH_3)-CH_2-CH_3 + H_2O \rightleftharpoons CH_3-COOH + CH_3-CHOH-CH_2-CH_3$
""", ORG, "fichier", chapitres=[AB])

_add("bac-c-2011-sc-pc-ex2", r"""
**Exercice 2 )**

**1.** Identification d'un indicateur coloré.

On dispose d'un flacon d'indicateur coloré avec comme seule indication sa concentration molaire : $C_0= 2,9.10^{-4}$ $mol.L^{-1}$. On mesure son pH et on trouve pH= 4,18.

Le couple acide/base présent dans cet indicateur coloré sera noté $HInd/Ind^-$.

La solution d'indicateur coloré a été préparée à partir de la forme acide de l'indicateur: HInd.

L'équation de la réaction entre HInd et l'eau est :

$HInd + H_2O \rightleftharpoons Ind^- + H_3O^+$

**1.1.** Cet acide est-il totalement dissocié dans l'eau ? Justifier votre réponse.

**1.2.** Les valeurs des concentrations à l'équilibre permettent de calculer la constante d'acidité de la réaction: $K_A=1,9.10^{-5}$. Calculer le $pK_A$ du couple $Hind/Ind^-$ et identifier l'indicateur à l'aide des données du tableau suivant :

| Indicateur | Couleur acide | Zone de virage | Couleur basique | $pK_A$ |
|---|---|---|---|---|
| Hélianthine | Jaune orangé | 3,1 – 4,4 | rouge | 3,7 |
| Vert de Bromocrésol | jaune | 3,8 – 5,4 | bleu | 4,7 |
| Bleu de Bromothymol | jaune | 6,0 – 7,6 | bleu | 7,0 |
| Phénolphtaléine | incolore | 8,2 – 10,0 | violet | 9,4 |

**2.** Dosage d'une solution d'acide chlorhydrique concentrée.

Dans le laboratoire d'un lycée, on dispose d'un flacon d'une solution d'acide chlorhydrique concentrée où est notée sur l'étiquette l'indication suivante :

33% minimum en masse d'acide chlorhydrique.

On appellera cette solution $S_0$. Pour connaître la concentration molaire $C_0$ de cette solution $S_0$, on la dilue d'abord 1000 fois. On obtient ainsi une solution $S_1$ de concentration $C_1$.

Puis on prélève précisément un volume $V_1$=100,0 mL de la solution $S_1$, qu'on dose par une solution titrante d'hydroxyde de sodium de concentration $C_B= 1,00.10^{-1}$ $mol.L^{-1}$.

**2.1.** On ajoute un volume $V_E$ = 11,2 mL de la solution d'hydroxyde de sodium à la solution $S_1$ pour atteindre l'équivalence. Écrire l'équation de la réaction acido-basique.

**2.2.** A l'équivalence, écrire la relation existant entre $C_1$, $C_B$, $V_E$ et $V_1$ et calculer la concentration molaire $C_1$ de la solution d'acide chlorhydrique diluée $S_1$. En déduire la concentration molaire $C_0$ de la solution d'acide chlorhydrique concentrée $S_0$.

**2.3.** Calculer la masse $m_0$ d'acide chlorhydrique HCl dissous dans un litre de solution. On donne : $M_{HCl}$ = 36,5 $g.mol^{-1}$.

**2.4.** Quelle est la masse m d'un litre de solution S ?

La solution S ayant une masse volumique = 1160 $g.L^{-1}$.

**2.5.** Le pourcentage massique de la solution $S_0$ étant la masse d'acide chlorhydrique dissous dans 100 g de solution. Calculer ce pourcentage massique pour la solution $S_0$. L'indication de l'étiquette du flacon de solution d'acide chlorhydrique concentrée est-elle correcte ?

""", r"""
**1.1.** $pH = 4{,}18 \neq -\log C_0 = -\log(2{,}9 \times 10^{-4}) \approx 3{,}54$ : l'indicateur ne se dissocie que partiellement dans l'eau.

**1.2.** $pK_A = -\log K_A = -\log(1{,}9 \times 10^{-5}) \approx 4{,}7$ : l'indicateur est le vert de bromocrésol.

**2.1.** $H_3O^+ + OH^- \rightarrow 2H_2O$

**2.2.** À l'équivalence : $C_1V_1 = C_BV_E \Rightarrow C_1 = \dfrac{C_BV_E}{V_1} = \dfrac{1{,}00 \times 10^{-1} \times 11{,}2}{100{,}0} = 11{,}2 \times 10^{-3}\ \text{mol/L}$.

*Complément BacUp (non officiel), de 2.2 à 2.5.* La solution $S_1$ a été obtenue en diluant $S_0$ 1000 fois : $C_0 = 1000\,C_1 = 11{,}2\ \text{mol/L}$.

**2.3.** Dans un litre de solution : $m_0 = n \cdot M_{HCl} = C_0 \times 1 \times M_{HCl} = 11{,}2 \times 36{,}5 \approx 408{,}8\ \text{g}$.

**2.4.** $m = \rho V = 1160 \times 1 = 1160\ \text{g}$.

**2.5.** $p = \dfrac{m_0}{m} \times 100 = \dfrac{408{,}8}{1160} \times 100 \approx 35{,}2\ \%$.

On a bien $35{,}2\ \% \geq 33\ \%$ : l'indication de l'étiquette (33 % minimum) est correcte.
""", AB, "fichier", note="Le fichier multiplie C1 par 100 au lieu de 1000 (C0 = 1,12 mol/L au lieu de 11,2 mol/L), d'où m0 = 40,88 g ; il calcule ensuite m à partir de 33 %, ce qui suppose le résultat. Les questions 2.2 (fin) à 2.5 sont refaites ; la conclusion (indication correcte) est la même.")

_add("bac-c-2011-sc-pc-ex3", r"""
**Exercice 3**

Autour de la planète Jupiter gravitent des satellites naturels. On considère que chaque satellite de masse m n'est soumis qu'à la seule force gravitationnelle de la part de Jupiter de masse M et que les astres ont une répartition de masse à symétrie sphérique. On note r le rayon de la trajectoire circulaire décrite par les satellites autour de Jupiter. r représente la distance entre le centre de Jupiter et le centre du satellite étudié. G représente la constante universelle de gravitation.

**1.** Donner l'expression vectorielle de la force de gravitation exercée par Jupiter sur un satellite. Représenter cette force sur un schéma.

**2.** Montrer qu'un satellite est animé d'un mouvement uniforme et exprimer sa vitesse.

**3.** Choisir parmi les quatre propositions ci-dessous celle qui correspond au satellite le plus rapide. Justifier.

-le plus proche de Jupiter

-le plus loin de Jupiter

-le plus léger

-le plus lourd

**4.** À partir de l'expression de la vitesse, établir l'expression de la période de révolution T d'un satellite autour de Jupiter en fonction de r et des grandeurs de l'exercice.

*Figure : droite $T^2$($s^2$) en fonction de $r^3$($m^3$), $T^2 = 3.10^{-16} r^3$, graduations $5.10^{11}$ et $10^{27}$*

**5.** Établir la troisième loi de Kepler : $\dfrac{T^2}{r^3} = cte$

**6.** L'étude des mouvements des satellites de Jupiter permet de déterminer la période et le rayon de l'orbite de chaque satellite. Sur le graphe ci-contre, on a représenté pour chaque satellite, les valeurs des couples ($r^3$, $T^2$).

**6.1.** En observant ce graphe, pourquoi peut-on dire que la troisième loi de Kepler est vérifiée ?

**6.2.** L'équation de la meilleure droite passant par les points obtenus est : $T^2 = 3.10^{-16} r^3$. En déduire la grandeur de la masse de Jupiter.

On prend $π^2 = 10$ et $G = 1.10^{-10}$ SI.

""", r"""
**1.** $\vec{F} = \dfrac{GMm}{r^2}\vec{n}$, où $\vec{n}$ est le vecteur unitaire dirigé du satellite vers le centre de Jupiter : la force est attractive, portée par la droite qui joint les deux centres.

**2.** Dans le référentiel jupitérocentrique : $\sum \vec{F}_{ex} = \vec{F} = m\vec{a}$.
- Projection sur la tangente $\vec{t}$ : $0 = ma_t = m\dfrac{dV}{dt} \Rightarrow V = \text{cte}$ : le mouvement est uniforme.
- Projection sur la normale $\vec{n}$ : $\dfrac{GMm}{r^2} = m\dfrac{V^2}{r} \Rightarrow V = \sqrt{\dfrac{GM}{r}}$.

**3.** Le satellite le plus rapide est le plus proche de Jupiter, car la vitesse diminue quand r augmente ; elle ne dépend pas de la masse du satellite.

**4.** $T = \dfrac{2\pi r}{V} = 2\pi r\sqrt{\dfrac{r}{GM}} = 2\pi\sqrt{\dfrac{r^3}{GM}}$.

**5.** $T^2 = 4\pi^2\dfrac{r^3}{GM} \Rightarrow \dfrac{T^2}{r^3} = \dfrac{4\pi^2}{GM} = \text{cte}$.

**6.1.** Le graphe est une droite passant par l'origine : $T^2$ est une fonction linéaire de $r^3$, donc $\dfrac{T^2}{r^3}$ est constant.

**6.2.** $\dfrac{4\pi^2}{GM} = 3 \times 10^{-16} \Rightarrow M = \dfrac{4\pi^2}{G \times 3 \times 10^{-16}} = \dfrac{40}{10^{-10} \times 3 \times 10^{-16}} \approx 1{,}3 \times 10^{27}\ \text{kg}$.
""", GRAV, "fichier")

_add("bac-c-2011-sc-pc-ex4", r"""
**Exercice 4**

Les frottements et les phénomènes d'induction sont négligeables et on prendra g=10m/s².

Un conducteur MN de masse m=40g et de longueur L=MN=20cm, peut glisser sur des rails parallèles tout en leur restant perpendiculaire.

L'ensemble est plongé dans un champ magnétique uniforme et vertical $\vec{B}$, orienté vers le haut.

Un générateur, lié aux rails, permet de faire passer dans le conducteur un courant d'intensité I=10A.

*Figure : fig 1, rails horizontaux, conducteur MN, champ $\vec{B}$ vertical, fil passant sur la poulie P, solide S, tensions $\vec{T_1}$ et $\vec{T_2}$*

**1.** On attache au milieu O du conducteur un fil de masse négligeable qui passe sur la gorge d'une poulie P et qui supporte en sa deuxième extrémité un solide S de masse M=100g. Le système abandonné à lui-même est alors en équilibre lorsque $T_1 = T_2$ . Fig1

**1.1.** Le plan des rails étant horizontal.

**1.1.1.** Déterminer les caractéristiques de la force electromagnétique $\vec{F}$ exercée sur le conducteur MN.

En déduire le sens du courant dans le conducteur MN.

**1.1.2.** Calculer l'intensité B du champ magnétique $\vec{B}$.

*Figure : fig 2, rails inclinés d'un angle α, conducteur MN, champ $\vec{B}$ vertical, poulie P, solide S*

**1.1.3.** On incline le plan des rails d'un angle α =30° par rapport au plan horizontal. (Voir fig2). Quelle intensité doit avoir le champ magnétique pour que le conducteur MN puisse rester en équilibre sur les rails ?

*Figure : fig 3, rails horizontaux, conducteur MN en O, zone de champ $\vec{B}$ de O à A, point C sur la droite (OA)*

**2.** On supprime le solide S et le fil puis on inverse le sens du courant, le plan des rails est maintenu horizontal. Le conducteur MN est initialement au repos en un point O et le champ magnétique s'étend sur une distance OA=16cm voir fig 3.

On donne : B=0,5T et I=10A.

**2.1.** Déterminer la nature du mouvement du conducteur MN entre O et A et calculer son accélération.

**2.2.** Calculer sa vitesse au point A.

**2.3.** Quelle durée doit mettre le conducteur pour parcourir la distance OC=21,64cm ; C étant situé sur la droite (OA) ?

""", r"""
**1.1.1.** Le conducteur est en équilibre : $\vec{F} + \vec{T_1} = \vec{0}$ (le poids et la réaction des rails, verticaux, se compensent).

En projetant sur un axe parallèle aux rails : $-F + T_1 = 0 \Rightarrow F = T_1$ ; la poulie ayant une masse négligeable, $T_1 = T_2 = Mg = 0{,}1 \times 10 = 1\ \text{N}$.

Caractéristiques de $\vec{F}$ :
- direction : parallèle aux rails ;
- sens : opposé à la tension du fil (vers la gauche, à l'opposé de la poulie) ;
- intensité : $F = 1\ \text{N}$.

D'après la règle de la main droite ($\vec{F} = I\vec{L} \wedge \vec{B}$ avec $\vec{B}$ vers le haut), le courant circule de M vers N.

**1.1.2.** $F = ILB \Rightarrow B = \dfrac{F}{IL} = \dfrac{1}{10 \times 20 \times 10^{-2}} = 0{,}5\ \text{T}$.

**1.1.3.** À l'équilibre : $\sum \vec{F}_{ex} = \vec{T} + \vec{F} + \vec{P_1} + \vec{R} = \vec{0}$. La force $\vec{F}$, perpendiculaire à $\vec{B}$ vertical, est horizontale ; en projetant sur la ligne de plus grande pente :
$$T - F\cos\alpha + P_1\sin\alpha = 0 \Rightarrow ILB\cos\alpha = T + P_1\sin\alpha$$
$$B = \dfrac{T + P_1\sin\alpha}{IL\cos\alpha} = \dfrac{1 + 40 \times 10^{-3} \times 10 \times 0{,}5}{10 \times 20 \times 10^{-2} \times \dfrac{\sqrt{3}}{2}} \approx 0{,}7\ \text{T}$$

**2.1.** Entre O et A : $\vec{P} + \vec{R} + \vec{F} = m\vec{a}$ ; en projetant sur l'axe des rails : $ILB = ma \Rightarrow a = \dfrac{ILB}{m}$ = constante : le mouvement est rectiligne uniformément accéléré.

Application numérique : $a = \dfrac{10 \times 0{,}2 \times 0{,}5}{40 \times 10^{-3}} = 25\ \text{m/s}^2$.

**2.2.** $V_A^2 = 2a \cdot OA \Rightarrow V_A = \sqrt{2a \cdot OA} = \sqrt{2 \times 25 \times 0{,}16} \approx 2{,}83\ \text{m/s}$.

**2.3.** De O à A : $V_A = at_1 \Rightarrow t_1 = \dfrac{V_A}{a} \approx 0{,}11\ \text{s}$.

Au-delà de A, il n'y a plus de champ ni de frottement : le mouvement est rectiligne uniforme, $AC = V_At_2 \Rightarrow t_2 = \dfrac{AC}{V_A} = \dfrac{0{,}0564}{2{,}83} \approx 0{,}02\ \text{s}$.

$t = t_1 + t_2 = \dfrac{V_A}{a} + \dfrac{AC}{V_A} \approx 0{,}13\ \text{s}$.
""", LAP, "fichier", chapitres=[CIN], note="Les schémas des forces du fichier sont décrits en mots.")

_add("bac-c-2011-sc-pc-ex5", r"""
**Exercice 5**

Un dispositif interférentiel comporte deux sources lumineuses $S_1$ et $S_2$ ponctuelles émettant en concordance de phase une radiation monochromatique de longueur d'onde λ. La distance entre $S_1$ et $S_2$ est a = 2mm. On place un écran E parallèle au plan formé par $S_1$ et $S_2$ à une distance D de ce dernier.

**1.** Pour D=$D_1$ l'interfrange du système d'interférences obtenue est $i_1$=0,54mm.

Lorsqu'on augmente D de 0,5m l'interfrange devient $i_2$=0,72mm.

**1.1.** Rappeler la définition de l'interfrange.

**1.2.** Déduire des données la valeur de $D_1$ et celle de λ.

**2.** On fixe D à 2m ; les faisceaux issus de $S_1$ et $S_2$ ont chacun pour angle d'ouverture α =0,008rad et les bords des faisceaux sont parallèles deux à deux.

**2.1.** Représenter les faisceaux émis et hachurer le champ d'interférences. Déterminer la largeur l du champ d'interférences.

**2.2.** Déterminer le nombre de franges brillantes et celui de franges sombres sur l'écran.

**3.** Les sources $S_1$ et $S_2$ émettent à présent en plus de la radiation précédente une autre radiation λ' = 0, 64 μm.

A quelle distance de la frange centrale observe-t-on la première coïncidence entre les milieux des franges brillantes ?

""", r"""
**1.1.** L'interfrange est la distance entre les milieux de deux franges consécutives de même nature.

**1.2.** $i_1 = \dfrac{D_1\lambda}{a}$ et $i_2 = \dfrac{D_2\lambda}{a}$, donc $i_2 - i_1 = \dfrac{\lambda}{a}(D_2 - D_1) \Rightarrow \lambda = \dfrac{a(i_2 - i_1)}{0{,}5} = 2a(i_2 - i_1)$.

Application numérique : $\lambda = 2 \times 2 \times 10^{-3} \times 0{,}18 \times 10^{-3} = 0{,}72 \times 10^{-6}\ \text{m}$.

$D_1 = \dfrac{i_1a}{\lambda} = \dfrac{0{,}54 \times 10^{-3} \times 2 \times 10^{-3}}{0{,}72 \times 10^{-6}} = 1{,}5\ \text{m}$.

**2.1.** Les deux faisceaux se croisent à la distance $d_1$ des sources ; le champ d'interférences est la partie commune aux deux faisceaux, de $d_1$ jusqu'à l'écran (situé à la distance $d_2$ au-delà). D'après le schéma :
$$\tan\frac{\alpha}{2} = \frac{a}{2d_1} \approx \frac{\alpha}{2} \Rightarrow d_1 = \frac{a}{\alpha} \quad ; \quad \tan\frac{\alpha}{2} = \frac{l}{2d_2} \approx \frac{\alpha}{2} \Rightarrow d_2 = \frac{l}{\alpha}$$
$D = d_1 + d_2 = \dfrac{a}{\alpha} + \dfrac{l}{\alpha} \Rightarrow D\alpha = a + l$, d'où $l = D\alpha - a = 2 \times 0{,}008 - 0{,}002 = 0{,}014\ \text{m}$.

**2.2.** $i = \dfrac{\lambda D}{a} = \dfrac{0{,}72 \times 10^{-6} \times 2}{2 \times 10^{-3}} = 0{,}72 \times 10^{-3}\ \text{m}$.

Nombre de franges brillantes : $-\dfrac{l}{2} \leq Ki \leq \dfrac{l}{2} \Rightarrow -\dfrac{l}{2i} \leq K \leq \dfrac{l}{2i}$, soit $-9{,}72 \leq K \leq 9{,}72$, donc $-9 \leq K \leq 9$ : il y a 19 franges brillantes sur l'écran.

Nombre de franges sombres : $-\dfrac{l}{2} \leq (2K' + 1)\dfrac{i}{2} \leq \dfrac{l}{2} \Rightarrow -\dfrac{1}{2} - \dfrac{l}{2i} \leq K' \leq \dfrac{l}{2i} - \dfrac{1}{2}$, soit $-10{,}2 \leq K' \leq 9{,}2$, donc $-10 \leq K' \leq 9$ : il y a 20 franges sombres sur l'écran.

**3.** Il y a coïncidence entre franges brillantes lorsque $x = x'$ : $K\dfrac{D\lambda}{a} = K'\dfrac{D\lambda'}{a} \Rightarrow K\lambda = K'\lambda'$, soit $\dfrac{K}{K'} = \dfrac{\lambda'}{\lambda} = \dfrac{8}{9}$.

Donc la 8e frange brillante de la radiation $\lambda$ coïncide avec la 9e frange brillante de la radiation $\lambda'$.

*Complément BacUp (non officiel).* Cette première coïncidence se trouve à huit interfranges de la frange centrale : $x = 8 \times 0{,}72 \times 10^{-3} = 5{,}76 \times 10^{-3}\ \text{m}$ (elle est bien dans le champ, car $5{,}76\ \text{mm} < 7\ \text{mm}$).
""", OPT, "fichier", note="Le fichier compte 21 franges brillantes (K de -10 à 10) alors que |K| ≤ 9,72 donne K de -9 à 9, soit 19 franges brillantes. Il s'arrête à 8/9 sans donner la distance demandée, ajoutée par BacUp. Le schéma des faisceaux est décrit en mots.")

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
    "bac-d-2011-sc-pc-ex1": [
        "close(100*10**-3*Rational(5, 10), 5*10**-2) and close(3/(5*Rational(1, 100)), 60) and close(Rational(60 - 32, 14), 2)",
    ],
    "bac-d-2011-sc-pc-ex2": [
        "abs(N(-log(4*Rational(1, 100), 10)) - Rational(14, 10)) < 0.01 and abs(N(10**(-Rational(26, 10))) - Rational(25, 10)*10**-3) < 2*10**-5",
        "abs(N((Rational(25, 10)*10**-3)**2/(Rational(375, 100)*10**-2)) - Rational(167, 100)*10**-4) < 10**-6",
        "abs(N(-log((Rational(25, 10)*10**-3)**2/(Rational(375, 100)*10**-2), 10)) - Rational(38, 10)) < 0.05",
        "close(20*10**-3*4*10**-2, 8*10**-4) and close(8*10**-4/(40*10**-3), 2*10**-2)",
    ],
    "bac-d-2011-sc-pc-ex3": [
        "close(sqrt(16/(40*Rational(1, 1000))), 20) and abs(N(2*pi*sqrt(40*Rational(1, 1000)/16)) - Rational(314, 1000)) < 0.001",
        "close(Rational(14, 10)*sqrt(40*Rational(1, 1000)/16), Rational(7, 100)) and close(20*Rational(7, 100), Rational(14, 10))",
        "close(Rational(14, 10)**2 - 2*10*Rational(1, 10)*Rational(1, 2), Rational(96, 100)) and abs(N(sqrt(Rational(96, 100))) - Rational(98, 100)) < 0.005",
        "abs(N(40*Rational(1, 1000)*(5 + Rational(96, 100)/Rational(1, 10))) - Rational(58, 100)) < 0.005",
    ],
    "bac-d-2011-sc-pc-ex4": [
        "close(Rational(5, 10)*Rational(54, 100)/(Rational(72, 100) - Rational(54, 100)), Rational(3, 2)) and close(Rational(54, 100)*10**-3*2*10**-3/Rational(3, 2), Rational(72, 100)*10**-6)",
        "close(Rational(8, 1000)*2 - 2*10**-3, 14*10**-3) and abs(N(14/(2*Rational(72, 100))) - Rational(97, 10)) < 0.05",
        "close(4*Rational(72, 100)*10**-3, Rational(288, 100)*10**-3) and close(Rational(64, 100)/Rational(72, 100), Rational(8, 9))",
        "close(8*Rational(72, 100), 9*Rational(64, 100)) and close(8*Rational(72, 100), Rational(576, 100))",
    ],
    "bac-c-2011-sn-pc-ex2": [
        "abs(N(10**Rational(-21, 10)) - Rational(794, 100)*10**-3) < 10**-5 and abs(N(10**Rational(-21, 10)*24) - Rational(1906, 10)*10**-3) < 10**-3 and abs(N(10**Rational(-29, 10)*10**-2) - Rational(126, 100)*10**-5) < 10**-7",
        "abs(N(10**Rational(-34, 10)*Rational(1, 10)) - Rational(398, 100)*10**-5) < 10**-7 and abs(N(10**Rational(-21, 10)*10**-2) - Rational(79, 10)*10**-5) < 10**-6 and close(Rational(21, 10) + 1, Rational(31, 10))",
    ],
    "bac-c-2011-sn-pc-ex3": [
        "close(Rational(6, 10)/2, Rational(3, 10)) and abs(N(asin(Rational(3, 10))*180/pi) - 17) < 0.5 and close(Rational(1, 10)/Rational(5, 100), 2) and close(Rational(1, 2)*Rational(4, 10)*4, Rational(8, 10))",
        "close(Rational(4, 10)*10*1*Rational(3, 10), Rational(12, 10)) and close((Rational(12, 10) - Rational(8, 10))/1, Rational(4, 10)) and close(Rational(8, 10)/(Rational(4, 10)*10), Rational(2, 10))",
        "close(Rational(4, 10)*10*Rational(3, 10), Rational(12, 10)) and close(Rational(8, 10)/(Rational(8, 10) + Rational(12, 10)), Rational(4, 10))",
    ],
    "bac-c-2011-sn-pc-ex4": [
        "abs(N(2*sqrt(Rational(16, 10)*10**-19*5000/(24*Rational(167, 100)*10**-27))) - Rational(28, 10)*10**5) < 5000 and abs(N(1/Rational(2, 10)*sqrt(24*Rational(167, 100)*10**-27*5000/(Rational(16, 10)*10**-19))) - Rational(18, 100)) < 0.005",
        "abs(N(2/Rational(2, 10)*sqrt(5000/(Rational(16, 10)*10**-19))*(sqrt(24*Rational(167, 100)*10**-27) - sqrt(23*Rational(167, 100)*10**-27))) - Rational(75, 10)*10**-3) < 10**-4",
    ],
    "bac-c-2011-sn-pc-ex5": [
        "close(72/Rational(8, 10), 90) and close(32/Rational(8, 10), 40) and close(sqrt(120**2 - 72**2) + 32, 128) and close(128/Rational(8, 10), 160)",
        "abs(N(acos(Rational(6, 10))) - Rational(93, 100)) < 0.005 and close(120*Rational(8, 10)*Rational(6, 10), Rational(576, 10)) and close(1000/2, 500) and close(40/500, Rational(8, 100)) and close(1/(160*500), Rational(125, 10)*10**-6)",
    ],
    "bac-c-2011-sc-pc-ex1": [
        "close(100*10**-3*Rational(5, 10), 5*10**-2) and close(3/(5*Rational(1, 100)), 60) and close((60 - 32)/14, 2)",
    ],
    "bac-c-2011-sc-pc-ex2": [
        "abs(N(-log(Rational(29, 10)*10**-4, 10)) - Rational(354, 100)) < 0.005 and abs(N(-log(Rational(19, 10)*10**-5, 10)) - Rational(47, 10)) < 0.05",
        "close(Rational(1, 10)*Rational(112, 10)/100, Rational(112, 10)*10**-3) and close(1000*Rational(112, 10)*10**-3, Rational(112, 10)) and close(Rational(112, 10)*Rational(365, 10), Rational(4088, 10))",
        "abs(N(Rational(4088, 10)/1160*100) - Rational(352, 10)) < 0.05",
    ],
    "bac-c-2011-sc-pc-ex3": [
        "abs(N(40/(10**-10*3*10**-16)) - Rational(13, 10)*10**27) < Rational(5, 100)*10**27",
    ],
    "bac-c-2011-sc-pc-ex4": [
        "close(Rational(1, 10)*10, 1) and close(1/(10*20*Rational(1, 100)), Rational(1, 2))",
        "abs(N((1 + 40*Rational(1, 1000)*10*Rational(1, 2))/(10*20*Rational(1, 100)*sqrt(3)/2)) - Rational(7, 10)) < 0.01",
        "close(10*Rational(2, 10)*Rational(1, 2)/(40*Rational(1, 1000)), 25) and abs(N(sqrt(2*25*Rational(16, 100))) - Rational(283, 100)) < 0.005",
        "abs(N(sqrt(8)/25 + Rational(564, 10000)/sqrt(8)) - Rational(13, 100)) < 0.005",
    ],
    "bac-c-2011-sc-pc-ex5": [
        "close(2*2*10**-3*Rational(18, 100)*10**-3, Rational(72, 100)*10**-6) and close(Rational(54, 100)*10**-3*2*10**-3/(Rational(72, 100)*10**-6), Rational(15, 10))",
        "close(2*Rational(8, 1000) - Rational(2, 1000), Rational(14, 1000)) and close(Rational(72, 100)*10**-6*2/(2*10**-3), Rational(72, 100)*10**-3) and abs(N(Rational(14, 1000)/(2*Rational(72, 100)*10**-3)) - Rational(972, 100)) < 0.01",
        "close(Rational(64, 100)/Rational(72, 100), Rational(8, 9)) and close(8*Rational(72, 100)*10**-3, Rational(576, 100)*10**-3)",
    ],
}
