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

from pc_chapitres import AB, CH, CIN, LAP, MCU, OPT, ORG, OSC  # noqa: E402,F401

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
}
