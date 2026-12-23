"""Physique-chimie — corrigés des épreuves de 2013 dont l'énoncé est vérifié
dans content/pc_sujets (le corrigé remplace alors le renvoi « tombé au bac »).

Énoncés : repris tels quels de content/pc_sujets/PC_<série>_2013_<session>.md
(vérifiés contre le PDF du sujet).

Corrigés, selon le fichier PC_<série>_2013_<session>_corrige.pdf servi par le site :
- fichier sans restriction d'usage : corrigé transcrit (``source="fichier"``) ;
  une partie absente est rédigée et marquée « *Complément BacUp (non officiel).* » ;
- fichier dont l'auteur interdit la modification ou l'usage commercial, ou pas de
  fichier : corrigé rédigé par BacUp selon les habitudes des correcteurs
  mauritaniens (``source="bacup"``, marqué « *Corrigé BacUp (non officiel).* ») ;
  le fichier ne sert qu'à vérifier les résultats, ses écarts vont dans ``note``.
Chaque application numérique est refaite dans CHECKS (fin de fichier).

Chargement (après simulation) :
    python scripts/load_enonces.py pc_corriges_2013 --apply
    python scripts/load_corrections.py pc_corriges_2013 --apply
"""

from pc_chapitres import AB, CH, CIN, IND, LAP, NUC, OND, ORG, OSC  # noqa: E402,F401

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


# ═══════════════════════════════ D 2013 — session normale ═════════════════════
# Fichier PC_D_2013_sn_corrige.pdf : « Solution » des Annales 2005-2014 de l'IPN,
# sans mention de restriction → corrigés transcrits.

_add("bac-d-2013-sn-pc-ex1", r"""
**Exercice 1**

On oxyde à la date t=0 un volume $V_1$=100mL d'une solution $S_1$ d'iodure de potassium $(K^+ + I^-)$ de concentration $C_1=4,64.10^{-2}$mol/L par un volume $V_2$=100mL d'une solution $S_2$ d'eau oxygénée $H_2O_2$ de concentration $C_2=4.10^{-2}$mol/L. On ajoute à ce mélange un volume négligeable d'acide sulfurique très concentré.

*Figure : courbe $[I_2].10^3$ mol/l en fonction de t(min), de 0 à 80 min, valeurs de 0 à 12, avec une tangente*

**1.** Donner les couples redox mis en jeux et écrire l'équation de la réaction.

**2.** Calculer à la date t=0 la concentration de $I^-$ et celle de $H_2O_2$ dans le mélange. Lequel des deux réactifs est en excès.

**3.** On détermine à différents instants la concentration du diiode formé, on obtient la courbe ci-contre.

*D'après la courbe :* $[I_2]$ en $10^{-3}\ \text{mol/L}$, $t$ en min ; on lit environ $5{,}5$ à $5\ \text{min}$, $10{,}2$ à $20\ \text{min}$, $11$ à $30\ \text{min}$ et un palier vers $11{,}6$ ; la tangente tracée à $t = 12{,}5\ \text{min}$ passe par les points A ($0$ ; $6 \times 10^{-3}$) et B ($20\ \text{min}$ ; $11 \times 10^{-3}$) (lecture approchée).

**3.1.** Calculer la vitesse moyenne de formation du diiode entre les instants $t_1$=5min et $t_2$=20min.

**3.2.** Définir la vitesse instantanée de formation de $I_2$ et la calculer à la date t=12,5min. En déduire la vitesse de disparition de $I^-$ à cette date. Comment évoluent ces vitesses en fonction du temps ? Quel est le facteur cinétique responsable ?

**3.3.** Calculer la concentration des ions $I^-$ et de $H_2O_2$ présents dans le mélange réactionnel à t=30min.

**4.** Déterminer le temps de la demi-réaction.
""", r"""
**1.** Couple $H_2O_2/H_2O$ : $H_2O_2 + 2H^+ + 2e^- \rightarrow 2H_2O$ ; couple $I_2/I^-$ : $2I^- \rightarrow I_2 + 2e^-$.

L'équation bilan est : $H_2O_2 + 2H^+ + 2I^- \rightarrow 2H_2O + I_2$

**2.** $[I^-]_0 = \dfrac{C_1V_1}{V_S} = \dfrac{4{,}64 \times 10^{-2} \times 100}{200} = 2{,}32 \times 10^{-2}\ \text{mol/L}$ ; $[H_2O_2]_0 = \dfrac{C_2V_2}{V_S} = \dfrac{4 \times 10^{-2} \times 100}{200} = 2 \times 10^{-2}\ \text{mol/L}$.

Comme $\dfrac{[H_2O_2]_0}{1} > \dfrac{[I^-]_0}{2}$, $H_2O_2$ est le réactif en excès.

**3.1.** $v_m = \dfrac{\Delta[I_2]}{\Delta t} = \dfrac{(10{,}2 - 5{,}5) \times 10^{-3}}{20 - 5} \approx 3 \times 10^{-4}\ \text{mol.L}^{-1}.\text{min}^{-1}$

**3.2.** $v = \dfrac{d[I_2]}{dt}$ : elle correspond à la valeur du coefficient directeur de la tangente à la courbe à l'instant considéré. Avec A ($0$ ; $6 \times 10^{-3}$) et B ($20$ ; $11 \times 10^{-3}$) :
$$v = \frac{(11 - 6) \times 10^{-3}}{20 - 0} = 2{,}5 \times 10^{-4}\ \text{mol.L}^{-1}.\text{min}^{-1}$$
D'après l'équation bilan : $\dfrac{v(I_2)}{1} = \dfrac{v(I^-)}{2} \Rightarrow v(I^-) = 2v(I_2) = 5 \times 10^{-4}\ \text{mol.L}^{-1}.\text{min}^{-1}$.

Les vitesses diminuent au cours du temps ; le facteur cinétique responsable est la concentration des réactifs, qui diminue.

**3.3.** $[I^-]_r = [I^-]_0 - [I^-]_d$ or $\dfrac{[I^-]_d}{2} = \dfrac{[I_2]}{1}$, donc $[I^-]_r = [I^-]_0 - 2[I_2]$. À $t = 30\ \text{min}$, $[I_2] = 11 \times 10^{-3}\ \text{mol/L}$, d'où
$$[I^-]_r = 2{,}32 \times 10^{-2} - 2 \times 11 \times 10^{-3} = 1{,}2 \times 10^{-3}\ \text{mol/L}$$
$[H_2O_2]_r = [H_2O_2]_0 - [H_2O_2]_d$ et $[H_2O_2]_d = [I_2]$, d'où $[H_2O_2]_r = 2 \times 10^{-2} - 11 \times 10^{-3} = 9 \times 10^{-3}\ \text{mol/L}$.

**4.** Le temps de demi-réaction $t_{1/2}$ est l'abscisse du point de la courbe d'ordonnée $\dfrac{[I_2]_\infty}{2} = 5{,}8 \times 10^{-3}\ \text{mol/L}$ ; graphiquement, $t_{1/2} \approx 7\ \text{min}$.
""", CIN, "fichier", note="Écart corrigé en 3.3 : le fichier pose [I-]r = [I-]0 − 2[I2] puis calcule 2,32.10^-2 − 11.10^-3 = 1,2.10^-2 ; le calcul donne 1,2.10^-3 mol/L.")

_add("bac-d-2013-sn-pc-ex2", r"""
**Exercice 2**

On possède 5 flacons contenant des produits A, B, C, D et E tous différents.

On ne connait pas les noms de ces cinq produits mais on sait que :

• Chaque produit est un corps pur et sa molécule ne contient que 3 atomes de carbone, des atomes d'hydrogène et d'oxygène.

• La chaine carbonée ne comporte pas de liaison multiple.

• Il y'a deux alcools parmi ces cinq produits.

**1.** On réalise une oxydation ménagée par le dichromate de potassium en milieu acide des produits A et B et on obtient les résultats suivants :

A conduit à C ou à D alors que B conduit uniquement à E. Cette expérience est-elle suffisante pour reconnaitre les produits A, B, C, D et E ? Justifier.

**2.** Pour plus de précision on ajoute le réactif de Tollens (nitrate d'argent ammoniacal) aux composés C, D et E ; et on constate que seul le composé C réagit positivement.

**2.1.** Identifier les cinq produits, donner leurs formules semi-développées et leurs noms.

**2.2.** Ecrire les demi-équations électroniques et l'équation bilan de la réaction d'oxydation par le dichromate de potassium en milieu acide qui fait passer le produit A au produit C. Le couple redox mis en jeux dans le dichromate de potassium est $Cr_2O_7^{2-}/Cr^{3+}$

**3.** Le produit B réagit avec l'acide méthanoïque pour donner un composé G et de l'eau.

**3.1.** Ecrire en utilisant les formules semi-développées l'équation de cette réaction. Préciser le nom de G.

**3.2.** Donner les caractéristiques de cette réaction. Comment peut- on augmenter le rendement d'une telle réaction.
""", r"""
**1.** L'expérience n'est pas suffisante, car C et D ne sont pas identifiés (on sait seulement que A est un alcool primaire, qui donne un aldéhyde puis un acide, et B un alcool secondaire, qui donne une cétone).

**2.1.**
- A : alcool primaire, $CH_3CH_2CH_2OH$, propan-1-ol ;
- C : aldéhyde (test de Tollens positif), $CH_3CH_2CHO$, propanal ;
- D : acide carboxylique, $CH_3CH_2COOH$, acide propanoïque ;
- B : alcool secondaire, $CH_3CHOHCH_3$, propan-2-ol ;
- E : cétone, $CH_3COCH_3$, propanone.

**2.2.**
$$(Cr_2O_7^{2-} + 14H^+ + 6e^- \rightarrow 2Cr^{3+} + 7H_2O) \times 1$$
$$(CH_3CH_2CH_2OH \rightarrow CH_3CH_2CHO + 2H^+ + 2e^-) \times 3$$
L'équation bilan est : $Cr_2O_7^{2-} + 8H^+ + 3CH_3CH_2CH_2OH \rightarrow 2Cr^{3+} + 7H_2O + 3CH_3CH_2CHO$

**3.1.** $HCOOH + CH_3CHOHCH_3 \rightleftharpoons HCOOCH(CH_3)_2 + H_2O$

G : $HCOOCH(CH_3)_2$, méthanoate de 1-méthyléthyle.

**3.2.** Caractéristiques : lente, athermique et limitée. On peut augmenter le rendement de la réaction en remplaçant l'acide par l'un de ses dérivés (chlorure d'acyle ou anhydride d'acide) ; on peut aussi utiliser un réactif en excès ou éliminer l'eau formée.
""", ORG, "fichier", note="Formule de G corrigée (coquille HCOOCH(CH3) du fichier) ; la deuxième façon d'augmenter le rendement est un complément d'usage.")

_add("bac-d-2013-sn-pc-ex3", r"""
**Exercice 3**

Les frottements sont supposés négligeables. On prendra g=10m/s²

Le pendule élastique représenté par la figure est constitué de:

• Un ressort (R) à spires non jointives, d'axe vertical, de masse négligeable et de raideur k=60N/m.

• Un solide (S) de centre d'inertie G et de masse M. La position de G est, à chaque instant, donnée par son abscisse x dans le repère $(O,\vec{i})$ ; O étant la position de G à l'équilibre.

*Figure : ressort (R) vertical, solide S, axe Ox vertical*

Le solide (S) est écarté verticalement vers le bas de sa position d'équilibre d'une distance $x_m$=2cm, puis abandonné à lui-même sans vitesse initiale à la date t=0.

**1.** Après avoir étudié l'équilibre du solide S calculer sa masse M sachant que l'allongement à l'équilibre Δl=4cm.

**2.** Montrer que le mouvement de S est rectiligne sinusoïdal et trouver son équation horaire.

**3.** On prendra le plan horizontal passant par O comme plan de référence de l'énergie potentielle de pesanteur du système (ressort, solide, Terre).

**3.1.** Exprimer l'énergie potentielle du système à une date t quelconque, en fonction de k, x et Δl.

**3.2.** Donner l'expression de l'énergie mécanique du système en fonction de k, Δl et $x_m$.

**3.3.** Déduire l'expression de l'énergie cinétique du système en fonction de k, x et $x_m$.

4-On retire le solide S et on le remplace par une pointe qui trempe légèrement à la surface d'une cuve à eau peu profonde en un point O.

*Figure : ressort vertical portant une fourche dont la pointe touche l'eau en O*

Cette pointe imprime au point O un nouveau mouvement sinusoïdal de fréquence N=10Hz et d'amplitude 3mm. On considère l'origine des temps l'instant du passage de O par la position d'élongation 1,5mm, dans le sens négatif.

La célérité des ondes C=10cm/s ; on suppose qu'il n'ya ni réflexion ni amortissement de l'onde.

**4.1.** Calculer la longueur d'onde.

**4.2.** Trouver l'équation du mouvement de la source O ainsi que celle du mouvement d'un point M de la surface du liquide situé à la distance x de O.

**4.3.** On considère que le point M est situé à 10,5cm de la source O.

Quel est son état vibratoire par rapport à O.
""", r"""
**1.** À l'équilibre : $\sum \vec{F}_{app} = \vec{0} \Rightarrow \vec{P} + \vec{T}_0 = \vec{0}$ (1). Projection sur $x'x$ : $Mg - T_0 = 0 \Rightarrow Mg = k\Delta l$, d'où
$$M = \frac{k\Delta l}{g} = \frac{60 \times 4 \times 10^{-2}}{10} = 0{,}24\ \text{kg}$$

**2.** En mouvement : $\sum \vec{F}_{app} = M\vec{a} \Rightarrow \vec{P} + \vec{T} = M\vec{a}$ (1). Projection sur $x'x$ : $Mg - k(\Delta l + x) = Ma$, or $Mg - k\Delta l = 0$, donc $-kx = Ma$ :
$$\ddot{x} + \frac{k}{M}x = 0$$
Le mouvement est rectiligne sinusoïdal, d'équation horaire $x = x_m\cos(\omega t + \varphi)$, avec $x_m = 2 \times 10^{-2}\ \text{m}$ et $\omega = \sqrt{\dfrac{k}{M}} = \sqrt{\dfrac{60}{0{,}24}} = 15{,}8\ \text{rad/s}$.

À $t = 0$ : $x = x_m \Leftrightarrow x_m = x_m\cos\varphi \Rightarrow \cos\varphi = 1$, donc $\varphi = 0$, d'où $x = 2 \times 10^{-2}\cos(15{,}8\,t)$.

**3.1.** $E_p = E_{pe} + E_{pp} \Rightarrow E_p = \dfrac{1}{2}k(\Delta l + x)^2 - Mgx$, donc $E_p = \dfrac{1}{2}k\Delta l^2 + \dfrac{1}{2}kx^2 + x(k\Delta l - Mg)$. D'où :
$$E_p = \frac{1}{2}kx^2 + \frac{1}{2}k\Delta l^2$$

**3.2.** $E = E_{p,max}$ (en $x = x_m$, $E_c = 0$), donc $E = \dfrac{1}{2}kx_m^2 + \dfrac{1}{2}k\Delta l^2$.

**3.3.** $E_c = E - E_p \Rightarrow E_c = \dfrac{1}{2}kx_m^2 + \dfrac{1}{2}k\Delta l^2 - \dfrac{1}{2}kx^2 - \dfrac{1}{2}k\Delta l^2$, donc $E_c = \dfrac{1}{2}k(x_m^2 - x^2)$.

**4.1.** $\lambda = \dfrac{C}{N} = \dfrac{0{,}1}{10} = 0{,}01\ \text{m}$

**4.2.** $y_O = a\cos(\omega t + \varphi)$ avec $a = 3 \times 10^{-3}\ \text{m}$ et $\omega = 2\pi N = 20\pi\ \text{rad/s}$. À $t = 0$ : $y_O = 1{,}5\ \text{mm} = \dfrac{a}{2} = a\cos\varphi$, d'où $\cos\varphi = \dfrac{1}{2} \Rightarrow \varphi = \pm\dfrac{\pi}{3}$ ; comme $v_0 < 0$, $\varphi = \dfrac{\pi}{3}$ :
$$y_O = 3 \times 10^{-3}\cos\left(20\pi t + \frac{\pi}{3}\right)$$
$y_M = y_O(t - \theta)$ avec $\theta = \dfrac{x}{C}$ et $\lambda = \dfrac{C}{N}$ :
$$y_M = 3 \times 10^{-3}\cos\left(20\pi t - \frac{2\pi x}{\lambda} + \frac{\pi}{3}\right)$$

**4.3.** Pour $x = 10{,}5\ \text{cm}$ : $\dfrac{2\pi x}{\lambda} = \dfrac{2\pi \times 10{,}5}{1} = 21\pi$, d'où $y_M = 3 \times 10^{-3}\cos\left(20\pi t - \pi + \dfrac{\pi}{3}\right)$ : $y_M$ et $y_O$ sont en opposition de phase.
""", OSC, "fichier", chapitres=[OND])

_add("bac-d-2013-sn-pc-ex4", r"""
**Exercice 4**

Un solénoïde $S_1$ de 90cm de long est formé de 1000 spires; il a une résistance R=2 Ω. On le branche aux bornes d'une pile de force électromotrice E=4,5V et de résistance interne r=3 Ω.

*Figure : solénoïde contenant une petite bobine ; courbe I(mA) en fonction de t(ms), de 0 à 12 ms, valeurs entre -10 et 5 mA*

**1.** Après avoir choisi le sens du courant, représenter, en justifiant, le vecteur champ magnétique au centre O du solénoïde.

**2.** Après avoir calculé l'intensité du courant débitée par la pile, calculer la valeur du champ magnétique au centre du solénoïde $S_1$.

**3.** Dans le solénoïde $S_1$ est placée une petite bobine $S_2$ de 6 cm de diamètre formée de 400 spires. $S_1$ et $S_2$ ont le même axe. Calculer le flux du champ magnétique à travers cette bobine.

**4.** On remplace la pile par un générateur qui débite un courant dont l'intensité varie comme l'indique la courbe.

*D'après la courbe :* $I$ (mA) décroît linéairement de $0$ à $-15\ \text{mA}$ entre $0$ et $4\ \text{ms}$, reste égal à $-15\ \text{mA}$ entre $4$ et $6\ \text{ms}$, croît linéairement jusqu'à $5\ \text{mA}$ à $10\ \text{ms}$ (en s'annulant à $9\ \text{ms}$) puis reste égal à $5\ \text{mA}$ jusqu'à $12\ \text{ms}$.

**4.1.** Expliquer pourquoi la bobine $S_2$ est le siège d'un phénomène d'induction magnétique.

**4.2.** Trouver dans les différents intervalles de temps les expressions du champ magnétique crée au centre du solénoïde $S_1$, du flux magnétique à travers la bobine $S_2$ et de la f.e.m induite e.

**4.3.** Calculer dans ces différents intervalles de temps la f.e.m induite e et la représenter.
""", r"""
**1.** On choisit un sens du courant dans les spires ; d'après la règle de la main droite, le vecteur champ magnétique $\vec{B}$ au centre O est porté par l'axe du solénoïde, dans le sens donné par les doigts qui suivent le courant (il sort par la face nord).

**2.** $I = \dfrac{E}{R + r} = \dfrac{4{,}5}{5} = 0{,}9\ \text{A}$. Or $B = \mu_0\dfrac{N}{l}I = 4\pi \times 10^{-7} \times \dfrac{1000 \times 0{,}9}{0{,}9} = 1{,}25 \times 10^{-3}\ \text{T}$.

**3.** $\varphi = N_2BS_2 = N_2B\dfrac{\pi d^2}{4}$ avec $N_2 = 400$ spires et $d = 6\ \text{cm}$.

A.N. : $\varphi = 400 \times 3{,}14 \times \dfrac{36 \times 10^{-4}}{4} \times 1{,}25 \times 10^{-3} = 1{,}42 \times 10^{-3}\ \text{Wb}$.

**4.1.** La bobine $S_2$ est le siège d'un phénomène d'induction, car le flux qui la traverse varie ($I$ varie, donc $B$ varie).

**4.2. et 4.3.** On pose $B = \mu_0\dfrac{N}{l}I = 1{,}396 \times 10^{-3}\,I$ et $\varphi = N_2\dfrac{\pi d^2}{4}B$, $e = -\dfrac{d\varphi}{dt}$.
- $t \in [0\ ;\ 4\ \text{ms}]$ : $I = at$ avec $a = \dfrac{-15 \times 10^{-3}}{4 \times 10^{-3}} = -3{,}75\ \text{A/s}$, donc $I = -3{,}75\,t$ ; $B = -5{,}2 \times 10^{-3}\,t$ ; $\varphi = 400\pi\dfrac{36 \times 10^{-4}}{4}(-5{,}2 \times 10^{-3}\,t) = -5{,}9 \times 10^{-3}\,t$ ; $e = 5{,}9 \times 10^{-3}\ \text{V}$.
- $t \in [4\ ;\ 6\ \text{ms}]$ : $I = -15 \times 10^{-3}\ \text{A}$ ; $B = 4\pi \times 10^{-7}\dfrac{1000 \times (-15 \times 10^{-3})}{0{,}9} = -2{,}09 \times 10^{-5}\ \text{T}$ ; $\varphi = -2{,}4 \times 10^{-5}\ \text{Wb}$ ; $e = 0$.
- $t \in [6\ ;\ 10\ \text{ms}]$ : $I = at + b$ avec $a = \dfrac{5 - (-15)}{10 - 6} = 5\ \text{A/s}$ ; à $t = 9 \times 10^{-3}\ \text{s}$, $I = 0 \Rightarrow b = -45 \times 10^{-3}\ \text{A}$, donc $I = 5t - 45 \times 10^{-3}$ ; $B = 6{,}98 \times 10^{-3}\,t - 6{,}3 \times 10^{-5}$ ; $\varphi = 7{,}9 \times 10^{-3}\,t - 7{,}1 \times 10^{-5}$ ; $e = -7{,}9 \times 10^{-3}\ \text{V}$.
- $t \in [10\ ;\ 12\ \text{ms}]$ : $I = 5 \times 10^{-3}\ \text{A}$ ; $B = 6{,}98 \times 10^{-6}\ \text{T}$ ; $\varphi = 7{,}9 \times 10^{-6}\ \text{Wb}$ ; $e = 0$.

Représentation : $e(t)$ est en paliers, $5{,}9 \times 10^{-3}\ \text{V}$ sur $[0\ ;\ 4\ \text{ms}]$, $0$ sur $[4\ ;\ 6\ \text{ms}]$, $-7{,}9 \times 10^{-3}\ \text{V}$ sur $[6\ ;\ 10\ \text{ms}]$ et $0$ sur $[10\ ;\ 12\ \text{ms}]$.
""", IND, "fichier", chapitres=[LAP], note="Le fichier arrondit le coefficient à 6,9.10^-3 et donne e = −7,8.10^-3 V ; le calcul donne −7,9.10^-3 V. Le schéma et le diagramme e(t) sont décrits en mots.")


# ═══════════════════════════════ D 2013 — session complémentaire ═══════════════
# Fichier PC_D_2013_sc_corrige.pdf : « Solution » des Annales 2005-2014 de l'IPN,
# sans mention de restriction → corrigés transcrits.

_add("bac-d-2013-sc-pc-ex1", r"""
**Exercice 1**

**1.** Dans un laboratoire, l'étiquette d'une bouteille porte les indications suivantes :

• Acide chlorhydrique

• 35 % en masse

• masse volumique ρ=1,19 g/cm³

• M = 36,5 g/mol.

On extrait de cette bouteille 9 cm³ d'acide, que l'on complète à 1 litre avec l'eau distillée.

Déterminer la concentration $C_a$ de cette solution d'acide obtenu.

**2.** Afin de vérifier la valeur de cette concentration molaire, on réalise le dosage d'une solution d'ammoniac de concentration $C_b=8.10^{-2}$ mol/L par la solution d'acide chlorhydrique.

Dans 10 cm³ de la solution d'ammoniac, on verse progressivement la solution d'acide chlorhydrique précédemment préparée. La courbe pH = f(Va) est donnée par la fig

*Figure : courbe pH = f($V_a$), $V_a$ en cm³ de 0 à 15, saut de pH vers 8 cm³*

*D'après la courbe :* $pH = 11$ pour $V_a = 0$ ; $pH \approx 9{,}2$ pour $V_a = 4\ \text{cm}^3$ ; saut de pH à l'équivalence pour $V_a = 8\ \text{cm}^3$ (lecture approchée).

**2.1.** Définir la base forte et la base faible.

**2.2.** Déterminer les concentrations des espèces chimiques présentes dans la solution d'ammoniac avant le dosage.

**3.** Écrire l'équation chimique qui a lieu au moment du dosage.

**4.** À partir de la courbe, déterminer le volume d'acide versé au point d'équivalence et la valeur du pKa du couple $NH_4^+/NH_3$.

En déduire la concentration de la solution d'acide utilisée. Cette concentration est-elle effectivement égale à celle déterminée en 1.

**5.** Pour préparer un volume V = 70 mL d'une solution tampon S de pH = 9,2, on mélange un volume $V_a$ de la solution acide et un volume $V_b$ de la solution basique.

**5.1.** Calculer les volumes $V_a$ et $V_b$.

**5.2.** Calculer les concentrations de toutes les espèces présentes dans cette solution S.

En déduire le pKa du couple.
""", r"""
**1.** La dilution conserve la quantité d'acide : $c_0v_0 = c_av_s \Rightarrow c_a = \dfrac{c_0v_0}{v_s}$, or $c_0 = \dfrac{\rho \times \%P}{M_a}$.

A.N. : $c_0 = \dfrac{1190 \times 0{,}35}{36{,}5} = 11{,}4\ \text{mol/L}$, donc $c_a = \dfrac{11{,}4 \times 9 \times 10^{-3}}{1} = 1{,}02 \times 10^{-1}\ \text{mol/L}$.

**2.1.** Une base forte est une espèce chimique qui réagit totalement avec l'eau en donnant $OH^-$. Une base faible est une espèce chimique qui ne réagit pas totalement avec l'eau en donnant $OH^-$.

**2.2.** Espèces chimiques : $H_3O^+$, $OH^-$, $NH_4^+$, $NH_3$ (et l'eau). Avant le dosage $pH = 11$ :
- $[H_3O^+] = 10^{-11}\ \text{mol/L}$ ; $[OH^-] = 10^{-3}\ \text{mol/L}$ ;
- électroneutralité : $[NH_4^+] \approx [OH^-] = 10^{-3}\ \text{mol/L}$ ;
- conservation de la matière : $[NH_3] = c_b - [NH_4^+] = 8 \times 10^{-2} - 10^{-3} = 7{,}9 \times 10^{-2}\ \text{mol/L}$.

**3.** $H_3O^+ + NH_3 \rightarrow NH_4^+ + H_2O$

**4.** $v_{aE} = 8\ \text{cm}^3$ ; le $pK_a$ est égal au pH de la demi-équivalence, soit $pK_a = 9{,}2$.

À l'équivalence : $c_av_{aE} = c_bv_b \Rightarrow c_a = \dfrac{c_bv_b}{v_{aE}} = \dfrac{8 \times 10^{-2} \times 10}{8} = 0{,}1\ \text{mol/L}$ : la concentration est la même que celle calculée en 1 (aux erreurs de mesure près).

**5.1.** Solution tampon ($pH = pK_a$) : $n_a = \dfrac{n_b}{2} \Rightarrow c_av_a = \dfrac{c_bv_b}{2}$, or $v = v_a + v_b \Rightarrow v_a = v - v_b$ :
$$c_a(v - v_b) = \frac{c_bv_b}{2} \Rightarrow v_b = \frac{c_av}{c_a + \frac{c_b}{2}} = \frac{0{,}1 \times 70}{0{,}1 + 4 \times 10^{-2}} = 50\ \text{mL} \quad \text{et} \quad v_a = 20\ \text{mL}$$

**5.2.** Espèces chimiques : $H_3O^+$, $OH^-$, $NH_4^+$, $Cl^-$, $NH_3$.
- $[H_3O^+] = 10^{-9{,}2} = 6{,}3 \times 10^{-10}\ \text{mol/L}$ ; $[OH^-] = 10^{9{,}2-14} = 1{,}58 \times 10^{-5}\ \text{mol/L}$ ;
- $[Cl^-] = \dfrac{c_av_a}{v} = \dfrac{0{,}1 \times 20}{70} = 2{,}86 \times 10^{-2}\ \text{mol/L}$ ;
- électroneutralité : $[NH_4^+] \approx [Cl^-] = 2{,}86 \times 10^{-2}\ \text{mol/L}$ ;
- conservation de la matière : $[NH_3] = \dfrac{c_bv_b}{v} - [NH_4^+] = \dfrac{8 \times 10^{-2} \times 50}{70} - 2{,}86 \times 10^{-2} = 2{,}86 \times 10^{-2}\ \text{mol/L}$.

$pK_a = pH - \log\dfrac{[NH_3]}{[NH_4^+]}$, d'où $pK_a = pH = 9{,}2$.
""", AB, "fichier")

_add("bac-d-2013-sc-pc-ex2", r"""
**Exercice 2**

Soit un monoacide carboxylique A saturé à chaine linéaire de masse molaire 88g/mol.

**1.** Quelle est la formule brute de l'acide A ?

**2.** Donner les formules semi développées et les noms de tous les acides carboxyliques répondant à la même formule brute.

**3.** L'acide A réagit avec un alcool B saturé et non cyclique, l'ester obtenu E a pour masse molaire moléculaire 130g/mol.

Déterminer la formule brute de l'alcool B. Donner la formule semi développée, le nom et la classe de chacun des alcools correspondant à cette formule brute.

**4.** On prépare un amide monosubstituée de formule brute $C_7H_{15}ON$ en faisant réagir le composé A avec une amine D.

**4.1.** Déduire la formule brute et la classe de l'amine D.

**4.2.** Ecrire à l'aide des formules semi-développées l'équation de la réaction entre D et A sachant que tous les composés sont à chaines linéaires. Nommer l'amide.

**4.3.** Donner les formules semi-développées, les noms et les classes des amines ayant la même formule brute que D.
""", r"""
**1.** La formule générale d'un acide carboxylique saturé est $C_nH_{2n}O_2$, donc $M = 12n + 2n + 32 = 88 \Rightarrow n = \dfrac{88 - 32}{14} = 4$. D'où la formule brute de l'acide : $C_4H_8O_2$.

**2.** $CH_3CH_2CH_2COOH$ : acide butanoïque ; $CH_3CH(CH_3)COOH$ : acide 2-méthylpropanoïque.

**3.** La formule générale d'un ester saturé est $C_nH_{2n}O_2$, donc $M = 14n + 32 = 130 \Rightarrow n = \dfrac{130 - 32}{14} = 7$. D'où la formule brute de l'ester : $C_7H_{14}O_2$, et celle de l'alcool B : $C_3H_8O$.

Formules semi-développées correspondant à B : $CH_3CH_2CH_2OH$, propan-1-ol (alcool primaire) ; $CH_3CHOHCH_3$, propan-2-ol (alcool secondaire).

**4.1.** La formule brute de l'amine D est $C_3H_9N$. L'amide est monosubstitué, donc l'amine D est primaire.

**4.2.**
$$CH_3CH_2CH_2COOH + CH_3CH_2CH_2NH_2 \rightleftharpoons (CH_3CH_2CH_2COO^-, CH_3CH_2CH_2NH_3^+)$$
suivi de
$$(CH_3CH_2CH_2COO^-, CH_3CH_2CH_2NH_3^+) \xrightarrow{\text{chauffage}} CH_3CH_2CH_2CONHCH_2CH_2CH_3 + H_2O$$
$CH_3CH_2CH_2CONHCH_2CH_2CH_3$ : N-propylbutanamide.

**4.3.** Amines de formule brute $C_3H_9N$ :
- $CH_3CH_2CH_2NH_2$ : propan-1-amine (primaire) ;
- $CH_3CH(CH_3)NH_2$ : propan-2-amine (primaire) ;
- $CH_3NHCH_2CH_3$ : N-méthyléthanamine (secondaire) ;
- $(CH_3)_3N$ : N,N-diméthylméthanamine (tertiaire).
""", ORG, "fichier", note="Formule brute de D corrigée (C3H9N, coquille C3H7N du fichier) ; l'amine tertiaire, absente du fichier, est ajoutée.")

_add("bac-d-2013-sc-pc-ex3", r"""
**Exercice 3**

Les frottements sont négligeables.

On étudie le mouvement d'un solide S de masse m initialement au repos en A. On le lance sur la piste ABE représentée par la figure, en faisant agir sur lui, le long de la partie AB de la trajectoire une force $\vec{F}$ horizontale d'intensité constante.

La portion AC de la trajectoire est horizontale et la portion CE est un demi cercle de centre O et de rayon r.

Ces deux portions sont dans un plan vertical.

*Figure : piste horizontale ABC, demi-cercle CE de centre O, point M repéré par l'angle θ, force $\vec{F}$*

**1.** Déterminer en fonction de F, l et m l'expression de la vitesse $V_B$ en B sachant que AB=l.

**2.** On considère le point M défini par l'angle $θ = (\overrightarrow{OC};\overrightarrow{OM})$, déterminer en fonction de F, l, m, r, g et θ l'expression de :

**2.1.** La vitesse V de S en M.

**2.2.** La réaction R de la piste en M.

**3.** Exprimer en fonction de m, g, r et l la valeur minimale $F_0$ de F qui permet à S de rester en contact avec la piste jusqu'au point E. Calculer $F_0$ sachant que m=500g ; r=1m ; l=1,5m et g=9,8m/s².

**4.** Calculer la variation de l'énergie potentielle du système (solide+terre) quand le solide passe du point C au point G milieu de l'arc [?].
""", r"""
**1.** Théorème de l'énergie cinétique entre A et B : $\dfrac{1}{2}mv_B^2 = F\,l \Rightarrow v_B = \sqrt{\dfrac{2Fl}{m}}$

**2.1.** Sans frottement, $v_C = v_B$. Entre C et M (le solide monte de $h = r(1 - \cos\theta)$) :
$$\frac{1}{2}mv_M^2 - \frac{1}{2}mv_B^2 = -mgh \Rightarrow v_M = \sqrt{v_B^2 - 2gh} = \sqrt{\frac{2Fl}{m} - 2gr(1 - \cos\theta)}$$

**2.2.** $\sum \vec{F}_{app} = m\vec{a} \Rightarrow \vec{P} + \vec{R}_M = m\vec{a}$ (1). Projection sur la normale (dirigée vers O) :
$$-mg\cos\theta + R_M = \frac{mv_M^2}{r} \Rightarrow R_M = m\left(3g\cos\theta + \frac{2Fl}{mr} - 2g\right)$$

**3.** Le solide reste en contact jusqu'en E si $R_E \geq 0$ ; au point E, $\theta = \pi$ : $R_E = m\left(-5g + \dfrac{2Fl}{mr}\right) \geq 0$, donc $\dfrac{2Fl}{mr} \geq 5g \Rightarrow F \geq \dfrac{5mgr}{2l}$, d'où
$$F_0 = \frac{5mgr}{2l} = \frac{5 \times 0{,}5 \times 9{,}8 \times 1}{2 \times 1{,}5} = 8{,}2\ \text{N}$$

**4.** $\Delta E_p = E_{pG} - E_{pC} = mgh'$ avec $h' = r(1 - \cos\theta')$ et, pour G milieu de l'arc considéré par le fichier, $\theta' = \dfrac{\pi}{4}$ :
$$\Delta E_p = mgr\left(1 - \frac{\sqrt{2}}{2}\right) = 0{,}5 \times 9{,}8 \times 1 \times \left(1 - \frac{\sqrt{2}}{2}\right) = 1{,}4\ \text{J}$$
""", CH, "fichier", note="Le nom de l'arc est illisible dans l'énoncé ; le fichier prend G à θ' = π/4 (milieu du quart de cercle partant de C).")

_add("bac-d-2013-sc-pc-ex4", r"""
**Exercice 4**

Un réacteur de centrale nucléaire fonctionne à l'uranium enrichi (3% d'uranium 235 fissile et 97% d'uranium 238 non fissile).

**1.** On considère le noyau d'uranium 235

Donner la composition du noyau d'uranium $^{235}_{92}U$.

**2.** Les produits de fission de l'uranium $^{235}_{92}U$ sont radioactifs et se transmutent en d'autres produits, eux-mêmes radioactifs. Parmi ces déchets, on trouve le césium 137, radioactif $β^-$

**2.1.** Écrire l'équation de la désintégration d'un noyau de césium 137, le noyau fils étant formé dans un état excité.

**2.2.** Calculer l'énergie libérée au cours de cette désintégration en joule et en MeV.

**2.3.** Quelle est la nature du rayonnement émis lors de la désexcitation du noyau fils ?

**3.** La demi-vie du césium 137 est T = 30 ans.

**3.1.** Définir la demi-vie d'un noyau radioactif.

**3.2.** À un instant choisi comme origine des dates, on dispose d'un échantillon de césium 137 de masse $m_0$. Donner l'expression littérale de la masse m de césium 137 restant à l'instant de date t en fonction de $m_0$ et de T.

**3.3.** Montrer qu'à la date t = nT, la masse restante vaut : $m = m_0 \times \dfrac{1}{2^n}$.

En déduire la durée approximative au bout de laquelle la masse restante de césium 137 est égale à 0,1% de sa masse initiale.

| Eléments | iode I | xénon Xe | césium Cs | baryum Ba | lanthane La | Uranium U |
|---|---|---|---|---|---|---|
| N° atomique Z | 53 | 54 | 55 | 56 | 57 | 92 |

masse m(Cs)= 136,90709u; masse m(U)=236,75378u ; masse m(Ba)= 136,87511u ; m(β⁻) = 0,00055 u 1eV=1,6.$10^{-19}$J ; 1MeV=$10^6$eV ;1u=1,67.$10^{-27}$kg et C=3 .$10^8$m/s.
""", r"""
**1.** $^{235}_{92}U$ : 92 protons et $235 - 92 = 143$ neutrons.

**2.1.** $^{137}_{55}Cs \rightarrow\ ^{0}_{-1}e + {}^{137}_{56}Ba^*$

**2.2.** Le défaut de masse de la réaction nucléaire est égal à :
$$\Delta m = m(\beta^-) + m(Ba) - m(Cs) = 0{,}00055 + 136{,}87511 - 136{,}90709 = -0{,}03143\ \text{u}$$
Ce défaut de masse correspond à une énergie libérée :
$$E = |\Delta m|c^2 = 0{,}03143 \times 1{,}67 \times 10^{-27} \times (3 \times 10^8)^2 = 4{,}7 \times 10^{-12}\ \text{J} \approx 29{,}5\ \text{MeV}$$

**2.3.** C'est un rayonnement électromagnétique $\gamma$.

**3.1.** La demi-vie T est la durée au bout de laquelle la moitié des noyaux initiaux $N_0$ s'est désintégrée.

**3.2.** $m = m_0e^{-\lambda t}$ et $T = \dfrac{\ln 2}{\lambda} \Rightarrow \lambda = \dfrac{\ln 2}{T}$, d'où $m = m_0e^{-\frac{\ln 2}{T}t}$.

**3.3.** $t = nT \Rightarrow m = m_0e^{-n\ln 2} = m_0e^{-\ln(2^n)} = \dfrac{m_0}{2^n}$, donc $m = m_0 \times \dfrac{1}{2^n}$.

$\dfrac{0{,}1}{100}m_0 = m_0 \times \dfrac{1}{2^n} \Rightarrow 2^n = 1000 \Rightarrow n\ln 2 = \ln 1000 \Rightarrow n = \dfrac{\ln 1000}{\ln 2} \approx 10$, donc $t \approx 10 \times 30 = 300$ ans.
""", NUC, "fichier", note="Le fichier écrit m(Xe) dans la formule du défaut de masse (les valeurs sont celles du baryum) et arrondit E à 29,4 MeV ; le calcul donne 29,5 MeV.")


CHECKS = {
    "bac-d-2013-sn-pc-ex1": [
        "close(Rational(464, 100)*10**-2*100/200, Rational(232, 100)*10**-2) and close(4*10**-2*100/200, 2*10**-2)",
        "abs(N((Rational(102, 10) - Rational(55, 10))*10**-3/15) - 3*10**-4) < 2*10**-5",
        "close((11 - 6)*10**-3/20, Rational(25, 10)*10**-4)",
        "close(Rational(232, 100)*10**-2 - 2*11*10**-3, Rational(12, 10)*10**-3) and close(2*10**-2 - 11*10**-3, 9*10**-3)",
    ],
    "bac-d-2013-sn-pc-ex3": [
        "close(60*4*10**-2/10, Rational(24, 100))",
        "abs(N(sqrt(60/Rational(24, 100))) - Rational(158, 10)) < 0.02",
        "close(Rational(1, 10)/10, Rational(1, 100)) and close(2*pi*Rational(105, 10)/1, 21*pi)",
    ],
    "bac-d-2013-sn-pc-ex4": [
        "close(Rational(45, 10)/5, Rational(9, 10))",
        "abs(N(4*pi*10**-7*1000*Rational(9, 10)/Rational(9, 10)) - Rational(125, 100)*10**-3) < 10**-5",
        "abs(N(400*pi*36*10**-4/4*4*pi*10**-7*1000) - Rational(142, 100)*10**-3) < 10**-5",
        "abs(N(400*pi*36*10**-4/4*4*pi*10**-7*1000/Rational(9, 10)*Rational(375, 100)) - Rational(59, 10)*10**-3) < 10**-4",
        "abs(N(400*pi*36*10**-4/4*4*pi*10**-7*1000/Rational(9, 10)*5) - Rational(79, 10)*10**-3) < 10**-4",
    ],
    "bac-d-2013-sc-pc-ex1": [
        "abs(N(1190*Rational(35, 100)/Rational(365, 10)) - Rational(114, 10)) < 0.02",
        "close(8*10**-2*10/8, Rational(1, 10)) and close(Rational(1, 10)*70/(Rational(1, 10) + 4*10**-2), 50)",
        "abs(N(Rational(1, 10)*20/70) - Rational(286, 10000)) < 0.0001 and abs(N(8*10**-2*50/70 - Rational(2, 70)) - Rational(286, 10000)) < 0.0001",
    ],
    "bac-d-2013-sc-pc-ex2": [
        "close((88 - 32)/Rational(14), 4) and close((130 - 32)/Rational(14), 7)",
    ],
    "bac-d-2013-sc-pc-ex3": [
        "abs(N(5*Rational(1, 2)*Rational(98, 10)*1/(2*Rational(15, 10))) - Rational(82, 10)) < 0.05",
        "abs(N(Rational(1, 2)*Rational(98, 10)*(1 - sqrt(2)/2)) - Rational(14, 10)) < 0.05",
    ],
    "bac-d-2013-sc-pc-ex4": [
        "close(Rational(55, 100000) + Rational(13687511, 100000) - Rational(13690709, 100000), -Rational(3143, 100000))",
        "abs(N(Rational(3143, 100000)*Rational(167, 100)*10**-27*9*10**16/(Rational(16, 10)*10**-13)) - Rational(295, 10)) < 0.1",
        "abs(N(log(1000)/log(2)) - 10) < 0.05",
    ],
}
