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

from pc_chapitres import CIN, IND, LAP, OND, ORG, OSC  # noqa: E402,F401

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
}
