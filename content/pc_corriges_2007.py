"""Physique-chimie — corrigés des épreuves de 2007 dont l'énoncé est vérifié
dans content/pc_sujets (le corrigé remplace alors le renvoi « tombé au bac »).

Énoncés : repris tels quels de content/pc_sujets/PC_<série>_2007_<session>.md
(vérifiés contre le PDF du sujet).

Corrigés, selon le fichier PC_<série>_2007_<session>_corrige.pdf servi par le site :
- fichier sans restriction d'usage : corrigé transcrit (``source="fichier"``) ;
  une partie absente est rédigée et marquée « *Complément BacUp (non officiel).* » ;
- fichier dont l'auteur interdit la modification ou l'usage commercial, ou pas de
  fichier : corrigé rédigé par BacUp selon les habitudes des correcteurs
  mauritaniens (``source="bacup"``, marqué « *Corrigé BacUp (non officiel).* ») ;
  le fichier ne sert qu'à vérifier les résultats, ses écarts vont dans ``note``.
Chaque application numérique est refaite dans CHECKS (fin de fichier).

Chargement (après simulation) :
    python scripts/load_enonces.py pc_corriges_2007 --apply
    python scripts/load_corrections.py pc_corriges_2007 --apply
"""

from pc_chapitres import AB, CH, CIN, IND, LAP, MCU, OND, OPT, ORG, OSC, RLC  # noqa: E402,F401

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


# ═══════════════════════════════ D 2007 — session normale ═════════════════════
# Fichier PC_D_2007_sn_corrige.pdf : « Solution » des Annales 2005-2014 de l'IPN,
# sans mention de restriction → corrigés transcrits ; les parties absentes du
# fichier sont complétées et marquées.

_add("bac-d-2007-sn-pc-ex1", r"""
**Exercice 1**

On considère un monoalcool A dont l'oxydation ménagée donne en premier lieu un produit B qui colore le réactif de Schiff puis un produit C qui rougit le tournesol.

**1.1.** Déterminer la formule brute du monoalcool A sachant que sa masse molaire moléculaire est M=60g/mol.

**1.2.** Quelle est la classe du monoalcool A ? Ecrire sa formule semi développée et préciser son nom.

**1.3.** Ecrire la formule semi développée du produit C et donner son nom.

*Figure : courbe n(mol) en fonction de t(mn), graduations 0,1 mol et 10 mn, tangente au point M*

**2.** Le corps C réagit avec un alcool A' pour donner de l'eau et un corps D de formule brute $C_5H_{10}O_2$.

**2.1.** préciser la nature de la réaction qui a lieu entre C et A'.

Quelles sont les caractéristiques de cette réaction ?

**2.2.** Déterminer la formule brute de l'alcool A' ; écrire sa formule semi développée et donner son nom ; en déduire la formule semi développée de D et préciser son nom.

**2.3.** Le mélange initial entre C et A' est formé de 0, 75 mol de C et de 0,75 mol de A'. La courbe ci-contre traduit les variations du nombre de mole de D formé au cours du temps.

**2.3.1.** Donner la composition finale du mélange.

**2.3.2.** Définir la vitesse de formation de D et calculer sa valeur à t=15min.

Données: C : 12g/mol ; H : 1g/mol ; O : 16g/mol.
""", r"""
**1.1.** La formule brute des monoalcools saturés est $C_nH_{2n+2}O$ ; la masse molaire : $M = 14n + 18 = 60 \Rightarrow 14n = 60 - 18 = 42$ et $n = \dfrac{42}{14} = 3$. La formule brute de A est donc $C_3H_8O$.

**1.2.** A donne d'abord un aldéhyde (B colore le réactif de Schiff) puis un acide (C rougit le tournesol) : A est un alcool primaire, de formule semi-développée $CH_3-CH_2-CH_2-OH$, propan-1-ol.

**1.3.** Le produit C est $CH_3-CH_2-COOH$, acide propanoïque.

**2.1.** La réaction entre C et A' est une estérification ; ses caractéristiques : lente, limitée, athermique.

**2.2.** D ($C_5H_{10}O_2$) provient de C (3 atomes de carbone) : l'alcool A' apporte 2 atomes de carbone, c'est l'éthanol $CH_3-CH_2-OH$ (formule brute $C_2H_6O$).

Le composé D : $CH_3-CH_2-COO-CH_2-CH_3$, propanoate d'éthyle.

**2.3.1.** Pour un mélange équimolaire acide-alcool primaire, le rendement est d'environ 67 % (palier de la courbe) : la composition finale du mélange est 0,5 mol d'ester, 0,5 mol d'eau, 0,25 mol d'alcool et 0,25 mol d'acide.

**2.3.2.** La vitesse de formation de D est $V = \dfrac{dn_E}{dt}$, coefficient directeur de la tangente à la courbe à la date considérée. Avec la tangente tracée au point M ($t = 15\ \text{min}$), le corrigé trouve $V \approx 93 \times 10^{-4}\ \text{mol/min}$.
""", ORG, "fichier", chapitres=[CIN], note="La vitesse en 2.3.2 est la valeur lue par le fichier sur sa tangente (graduations peu lisibles dans l'annale).")

_add("bac-d-2007-sn-pc-ex2", r"""
**Exercice 2**

**1.** On prépare une solution aqueuse $S_a$ d'un acide AH de concentration $C_a=10^{-3}$ mol/L.

La mesure du pH de la solution $S_a$ donne pH=3,9.

**1.1.** Montrer que l'acide AH est un acide faible et écrire l'équation de sa dissolution dans l'eau pure

**1.2.** Faire le bilan des espèces chimiques présentes dans la solution $S_a$ et calculer leurs concentrations.

En déduire la valeur du pKa du couple $AH/A^-$.

**1.3.** En considérant le tableau, identifier l'acide AH parmi ceux du tableau et classer les acides selon leur force croissante.

| Acide | $C_6H_5COOH$ | $CH_3COOH$ | $C_2H_5COOH$ | HCOOH |
|---|---|---|---|---|
| pKa | 4,2 | 4,8 | 4,9 | 3,8 |

Montrer que le coefficient d'ionisation de l'acide AH peut s'écrire sous la forme :

$α = \dfrac{1}{1+10^{(pKa - pH)}}$

**2.** On ajoute à un volume Va=20mL de la solution $S_a$ un volume $V_b$=4mL d'une solution $S_b$ d'hydroxyde de sodium de concentration $C_b=10^{-2}$ mol/L. Le mélange obtenu a pour pH=3,8.

**2.1.** Ecrire l'équation de la réaction entre les deux solutions $S_a$ et $S_b$.

**2.2.** On ajoute au mélange précédent un volume V de la solution $S_b$ d'hydroxyde de sodium et on obtient un nouveau mélange dont le pH=pKa. Montrer que la valeur du volume V est

$V = \dfrac{C_aV_a}{2C_b} - V_b$

**3.** On prépare un dérivé de l'acide $CH_3COOH$ et on le fait réagir avec une masse m=4,5g d'une amine secondaire E qui contient 1,4g d'azote, on obtient un composé organique A et un sel B de chlorure d'alkyl ammonium.

**3.1.** Préciser la formule semi développée et le nom du dérivé de l'acide et de l'amine E.

**3.2.** Ecrire l'équation de la réaction entre le dérivé de l'acide et l'amine E puis donner les noms des composés A et B. Données: C : 12g/mol ; H :1g/mol ; N :16g/mol.
""", r"""
**1.1.** Un acide fort de concentration $C_a = 10^{-3}\ \text{mol/L}$ aurait $pH = -\log C_a = 3$ ; or $pH = 3{,}9 \neq 3$ : l'acide AH est faible et réagit partiellement avec l'eau suivant l'équation $AH + H_2O \rightleftharpoons A^- + H_3O^+$.

**1.2.** Les espèces chimiques : $AH$, $H_2O$, $A^-$, $H_3O^+$, $OH^-$.
- $[H_3O^+] = 10^{-pH} = 10^{-3{,}9} = 1{,}26 \times 10^{-4}\ \text{mol/L}$ ; $[OH^-] = 10^{pH - 14} = 7{,}9 \times 10^{-11}\ \text{mol/L}$.
- Électroneutralité : $[H_3O^+] = [OH^-] + [A^-] \Rightarrow [A^-] = [H_3O^+] - [OH^-] \approx 1{,}26 \times 10^{-4}\ \text{mol/L}$.
- Conservation de la matière : $[AH] + [A^-] = C_a \Rightarrow [AH] = 10^{-3} - 1{,}26 \times 10^{-4} = 8{,}74 \times 10^{-4}\ \text{mol/L}$.

La constante d'acidité : $K_a = \dfrac{[H_3O^+][A^-]}{[AH]} = \dfrac{(1{,}26 \times 10^{-4})^2}{8{,}74 \times 10^{-4}} \approx 1{,}8 \times 10^{-5}$, d'où $pK_a = -\log K_a \approx 4{,}7$.

**1.3.** D'après le tableau, l'acide AH est l'acide éthanoïque $CH_3-COOH$ ($pK_a = 4{,}8$).

Classement par force croissante (pKa décroissant) : $C_2H_5COOH$ (4,9) < $CH_3COOH$ (4,8) < $C_6H_5COOH$ (4,2) < $HCOOH$ (3,8).

Coefficient d'ionisation : $\alpha = \dfrac{[A^-]}{C_a}$ et $[AH] + [A^-] = C_a$, d'où $\alpha = \dfrac{[A^-]}{[AH] + [A^-]}$ ; en divisant numérateur et dénominateur par $[A^-]$ : $\alpha = \dfrac{1}{\frac{[AH]}{[A^-]} + 1}$ (1).

Or $pH = pK_a + \log\dfrac{[A^-]}{[AH]} \Rightarrow \dfrac{[AH]}{[A^-]} = 10^{pK_a - pH}$ ; en remplaçant dans (1) :
$$\alpha = \frac{1}{1 + 10^{(pK_a - pH)}}$$

**2.1.** $CH_3COOH + OH^- \rightarrow CH_3COO^- + H_2O$

**2.2.** *Complément BacUp (non officiel).* Question non traitée dans le fichier. On a $pH = pK_a$ à la demi-équivalence, c'est-à-dire lorsque la quantité totale de soude versée est la moitié de la quantité d'acide initiale :
$$C_b(V_b + V) = \frac{C_aV_a}{2} \Rightarrow V_b + V = \frac{C_aV_a}{2C_b} \Rightarrow V = \frac{C_aV_a}{2C_b} - V_b$$

**3.1.** Le dérivé de l'acide est le chlorure d'éthanoyle $CH_3-COCl$.

La formule de l'amine E : soit $n_E$ le nombre de moles d'amine contenu dans la masse $m_E = 4{,}5\ \text{g}$ ; $m_E = n_EM_E$ (1). L'amine contient un seul atome d'azote, donc $n_E = \dfrac{m(N)}{M(N)}$ ; en remplaçant dans (1) :
$$M_E = \frac{m_EM(N)}{m(N)} = \frac{4{,}5 \times 14}{1{,}4} = 45\ \text{g/mol}$$
$M_E = M(C_nH_{2n+3}N) = 14n + 17 \Rightarrow n = \dfrac{45 - 17}{14} = 2$ : formule brute $C_2H_7N$.

E est une amine secondaire : $CH_3-NH-CH_3$, N-méthylméthanamine (diméthylamine).

**3.2.** $CH_3-COCl + 2\,CH_3-NH-CH_3 \rightarrow CH_3-CO-N(CH_3)_2 + (CH_3)_2NH_2^+ + Cl^-$
- A : $CH_3-CO-N(CH_3)_2$, N,N-diméthyléthanamide ;
- B : $(CH_3)_2NH_2^+, Cl^-$, chlorure de diméthylammonium.
""", AB, "fichier", chapitres=[ORG], note="Écarts corrigés : en 2.1 l'acide dosé est CH3COOH (le fichier écrit HCOOH) ; en 3, l'énoncé dit amine secondaire, donc E est la diméthylamine (le fichier prend l'éthanamine, primaire), d'où A = N,N-diméthyléthanamide et B = chlorure de diméthylammonium ; M(N) = 14 g/mol (l'énoncé écrit 16). La question 2.2, absente du fichier, est complétée ; avec les données de l'énoncé (Vb = 4 mL dépasse déjà l'équivalence, à 2 mL), la formule donnerait un volume négatif.")

_add("bac-d-2007-sn-pc-ex3", r"""
**Exercice 3**

Un ressort à spires non jointives, de masse négligeable et de raideur K ; est enfilé sur une tige.

*Figure : fig 1, ressort horizontal fixé en A, solide (S) de centre G en O, axe x*

Une des extrémités du ressort est soudée en un point A de la tige et l'autre extrémité est fixée à un solide S de centre d'inertie G et de masse m=100g.

Le solide S qu'on assimile à un point matériel peut coulisser sans frottement sur la tige.

On écarte le solide S de sa position d'équilibre d'une distance de 3cm et on l'abandonne sans vitesse initiale à un instant qu'on prendra pour origine des temps. Le mouvement de S sera étudié dans le repère d'axe Ox dont l'origine O coïncide avec la position du centre d'inertie G à l'équilibre.

**1.1.** Montrer que le mouvement de S est rectiligne sinusoïdal.

**1.2.** Exprimer la raideur K du ressort en fonction de la masse m et de la période T du mouvement.

Calculer K sachant que la durée de 10 oscillations du solide est 3,14s.

**1.3.** Déterminer l'équation horaire du mouvement de S.

**1.4.** Calculer l'énergie mécanique du système (solide S + ressort).

*Figure : fig 2, même système avec une corde verticale pendant sous le solide, points P et Q*

**2.** On attache le solide S à une longue corde élastique qui pend librement. Lorsque le solide S est animé du même mouvement rectiligne sinusoïdal que précédemment, une onde transversale supposée sans amortissement ni réflexion se propage le long de la corde avec une vitesse égale à $π/10$ $m.s^{-1}$.

On considère les points P et Q de la corde situés respectivement à 25 cm et 50 cm du centre d'inertie G du solide (origine des ondes).

**2.1.** Calculer la longueur d'onde λ du mouvement vibratoire de la corde. (Prendre $π^2$=10)

**2.2.** Déterminer les équations des mouvements des points P et Q.

**2.3.** Calculer les déphasages des mouvements de P et de Q par rapport à celui de G. Conclure.
""", r"""
**1.1.** $\vec{P} + \vec{T} + \vec{R} = m\vec{a}$ ; projection sur $Ox$ : $-T = ma \Leftrightarrow -Kx = m\ddot{x}$, soit $\ddot{x} + \dfrac{K}{m}x = 0$. C'est une équation différentielle du second ordre caractérisant un mouvement rectiligne sinusoïdal de pulsation $\omega = \sqrt{\dfrac{K}{m}}$.

**1.2.** La période du mouvement : $T = 2\pi\sqrt{\dfrac{m}{K}}$, d'où $T^2 = 4\pi^2\dfrac{m}{K} \Rightarrow K = \dfrac{4\pi^2m}{T^2}$.

D'autre part $10T = 3{,}14\ \text{s} \Rightarrow T = 0{,}314\ \text{s}$ ; A.N. : $K = \dfrac{4 \times 3{,}14^2 \times 0{,}1}{0{,}314^2} = 40\ \text{N/m}$.

**1.3.** $X_m = 3 \times 10^{-2}\ \text{m}$ ; $\omega = \sqrt{\dfrac{K}{m}} = \sqrt{\dfrac{40}{0{,}1}} = 20\ \text{rad/s}$. D'après les conditions initiales ($t = 0$ : $x_0 = X_m$, $V_0 = 0$) : $\cos\varphi = 1$ et $\sin\varphi = 0$, donc $\varphi = 0$.

L'équation horaire est : $x = 3 \times 10^{-2}\cos(20t)$ (en m).

**1.4.** L'énergie mécanique : $E_m = \dfrac{1}{2}KX_m^2 = 0{,}5 \times 40 \times (3 \times 10^{-2})^2 = 18 \times 10^{-3}\ \text{J}$.

**2.1.** $\lambda = \dfrac{c}{N}$ et $N = \dfrac{\omega}{2\pi} \Rightarrow \lambda = \dfrac{2\pi c}{\omega}$ ; A.N. : $\lambda = \dfrac{2\pi \times \pi}{20 \times 10} = \dfrac{\pi^2}{100} \approx 0{,}1\ \text{m}$.

**2.2.** Pour $t \geq \dfrac{x}{c}$ :
$$y_P = 3 \times 10^{-2}\cos\left(20t - \frac{2\pi x_P}{\lambda}\right) = 3 \times 10^{-2}\cos\left(20t - \frac{2\pi \times 0{,}25}{0{,}1}\right) = 3 \times 10^{-2}\cos(20t - \pi)$$
$$y_Q = 3 \times 10^{-2}\cos\left(20t - \frac{2\pi \times 0{,}5}{0{,}1}\right) = 3 \times 10^{-2}\cos(20t)$$

**2.3.** $\Delta\varphi_{PG} = 5\pi$, équivalent à $\pi$ : P et G vibrent en opposition de phase. $\Delta\varphi_{QG} = 10\pi$, équivalent à 0 : Q et G vibrent en phase.
""", OSC, "fichier", chapitres=[OND])

_add("bac-d-2007-sn-pc-ex4", r"""
**Exercice 4**

Dans l'exercice on néglige le champ magnétique terrestre. Le phénomène d'induction est également négligé sauf dans la quatrième question.

*Figure : fig 1, rails horizontaux AB et CD, générateur G entre A et C, tige MN, champ $\vec{B}$ vertical*

Un circuit électrique comporte :

• Un générateur G

• Deux rails métalliques AB et CD horizontaux et parallèles de résistances négligeables.

• Une tige métallique MN horizontale de longueur l=10 cm et de masse m=10 g.

Le circuit est soumis à un champ magnétique uniforme dont le vecteur $\vec{B}$ qui reste toujours perpendiculaire au plan des rails a pour intensité $B = 0,8T$ .

Lorsqu'on ferme le circuit, le générateur débite un courant d'intensité constante I=0,5A et la tige commence à se déplacer tout en restant perpendiculaire aux rails.

**1.** Déterminer les caractéristiques de la force électromagnétique $\vec{F}$ qui déplace la tige.

**2.** Quelle est la nature du mouvement de la tige ? Sachant qu'on ferme l'interrupteur à t=0 alors que la tige est immobile, écrire l'équation de ce mouvement.

**3.** De quel angle α et dans quel sens faut-il incliner les rails pour que la tige reste en équilibre ?

*Figure : fig 2, rails AB et CD, fil entre A et C, tige MN déplacée vers la droite, champ $\vec{B}$*

**4.** On ramène les rails à leur position horizontale précédente et on remplace le générateur par un fil conducteur de résistance R=2Ω. De la gauche vers la droite, on déplace la tige de résistance r =1Ω à vitesse constante V=6m/s.

**4.1.** Calculer la force électromotrice (f.e.m) induite e.

**4.2.** Déterminer l'intensité du courant induit et préciser son sens.

**4.3.** Préciser les caractéristiques de la force électromagnétique $\vec{f}$ créée lors du déplacement.
""", r"""
**1.** Les caractéristiques de $\vec{F}$ (force de Laplace) :
- point d'application : milieu de la tige MN ;
- direction : parallèle aux rails (perpendiculaire à la tige et à $\vec{B}$) ;
- sens : de la gauche vers la droite (figure 1) ;
- intensité : $F = IlB = 0{,}5 \times 10 \times 10^{-2} \times 0{,}8 = 4 \times 10^{-2}\ \text{N}$.

**2.** $\sum \vec{F} = \vec{R} + \vec{P} + \vec{F} = m\vec{a}$ ; projection sur $Ox$ (parallèle aux rails, sens de $\vec{F}$) : $F = ma \Rightarrow a = \dfrac{F}{m} = cste$, le mouvement est rectiligne uniformément varié (accéléré).

A.N. : $a = \dfrac{4 \times 10^{-2}}{10 \times 10^{-3}} = 4\ \text{m/s}^2$. En choisissant la position de la tige à $t = 0$ comme origine des espaces, $x_0 = 0$ et $V_0 = 0$ : $V_x = 4t$ et $x = 2t^2$.

**3.** *Complément BacUp (non officiel).* Le fichier indique seulement le sens. On incline les rails de façon que la composante du poids parallèle aux rails soit opposée à $\vec{F}$ : l'extrémité des rails vers laquelle $\vec{F}$ pousse la tige (à droite) doit être plus haute ($\vec{B}$ restant perpendiculaire au plan des rails). À l'équilibre, $\vec{P} + \vec{R} + \vec{F} = \vec{0}$ ; en projection sur la ligne de plus grande pente : $F - mg\sin\alpha = 0$, d'où
$$\sin\alpha = \frac{F}{mg} = \frac{4 \times 10^{-2}}{10 \times 10^{-3} \times 10} = 0{,}4 \Rightarrow \alpha \approx 23{,}6°$$

**4.1.** Calcul du flux (normale orientée comme sur la figure 2) : $\varphi = BS\cos\pi = -BS$, avec $S = S_0 + xl = S_0 + vlt$ (le mouvement de la tige est uniforme), donc $\varphi = -B(S_0 + vlt) = -BS_0 - Bvlt$.

La force électromotrice : $e = -\dfrac{d\varphi}{dt} = Bvl$ ; A.N. : $e = 0{,}8 \times 10 \times 10^{-2} \times 6 = 0{,}48\ \text{V}$.

**4.2.** L'intensité du courant induit : $I = \dfrac{e}{\sum R} = \dfrac{e}{R + r} = \dfrac{0{,}48}{3} = 16 \times 10^{-2}\ \text{A}$.

$e > 0$ : le courant induit circule dans le sens d'orientation choisi (figure 2) ; ce sens est tel que la force de Laplace qu'il crée s'oppose au déplacement (loi de Lenz).

**4.3.** Les caractéristiques de la force électromagnétique $\vec{f}$ créée au cours du déplacement :
- point d'application : milieu de la tige ;
- direction : parallèle aux rails ;
- sens : opposé au sens du déplacement de la tige ;
- intensité (*complément BacUp, non officiel*) : $f = IlB = 0{,}16 \times 0{,}1 \times 0{,}8 = 1{,}28 \times 10^{-2}\ \text{N}$.
""", LAP, "fichier", chapitres=[IND], note="Compléments marqués : l'angle d'inclinaison en 3 (le fichier ne donne que le sens) et l'intensité de f en 4.3. Les schémas sont décrits en mots.")


# ═══════════════════════════════ D 2007 — session complémentaire ═══════════════
# Fichier PC_D_2007_sc_corrige.pdf : « Solution » des Annales 2005-2014 de l'IPN,
# sans mention de restriction → corrigés transcrits.

_add("bac-d-2007-sc-pc-ex1", r"""
**Exercice 1**

**1.** On dissout une masse m d'hydroxyde de sodium NaOH dans 200mL d'eau pure pour obtenir une solution $S_B$ de pH=13.6 à 25° C.

**1.1.** Ecrire l'équation de dissolution de l'hydroxyde de sodium dans l'eau.

**1.2.** Comparer les concentrations des ions $H_3O^+$ et $OH^-$ dans la solution $S_B$.

**1.3.** Trouver la valeur de la concentration $C_B$ de la solution $S_B$ et en déduire la valeur de m.

**1.4.** On prépare à partir de la solution $S_B$ une nouvelle solution $S'_B$ de volume V' = 60mL et de concentration $C'_B=10^{-1}$mol/L. Déterminer le volume V de la solution $S_B$ et le volume $V_e$ d'eau pure utilisés pour préparer la solution $S'_B$.

**2.** On a tracé sur le document de la figure les courbes représentatives pH=f(t) obtenues en mesurant le pH au cours de l'addition progressive de la solution aqueuse $S'_B$ :

• à 10mL d'une solution aqueuse d'un acide noté $A_1H$ (courbe 1).

• à 10mL d'une solution aqueuse d'un acide noté $A_2H$ (courbe 2).

*Figure : courbes (1) et (2), pH en fonction de v(mL) de 0 à 15, pH de 1 à 12, sauts vers 8 mL et 10 mL*

*D'après la figure :* courbe (1) : $pH \approx 1$ au départ, saut vertical à $v = 8\ \text{mL}$ autour de $pH = 7$ ; courbe (2) : $pH \approx 2{,}5$ au départ, $pH \approx 4$ à $v = 5\ \text{mL}$, saut à $v = 10\ \text{mL}$ autour de $pH = 8{,}5$ ; palier final vers $pH = 12{,}5$ (lecture approchée).

**2.1.** L'observation de ces deux courbes permet-elle de prévoir sans calcul, la force relative des acides étudiés ? Justifier.

**2.2.** Calculer les concentrations $C_1$ et $C_2$ des acides $A_1H$ et $A_2H$.

**2.3.** Trouver pour l'acide faible la valeur du pKa du couple correspondant.

**2.4.** Le tableau ci-contre donne pour trois indicateurs colorés la zone de virage. Quel indicateur coloré parait le plus approprié à chaque dosage ?

| L'indicateur coloré | Zone de virage |
|---|---|
| Le bleu de bromothymol | 6,2 – 7,6 |
| L'hélianthine | 3,1 – 4,4 |
| La phénophtaléine | 8 – 10 |
""", r"""
**1.1.** $NaOH \xrightarrow{H_2O} Na^+ + OH^-$

**1.2.** $[H_3O^+] = 10^{-pH} = 10^{-13{,}6} \approx 2{,}5 \times 10^{-14}\ \text{mol/L}$ ; $[OH^-] = 10^{pH - 14} = 10^{-0{,}4} \approx 4 \times 10^{-1}\ \text{mol/L}$.

$\dfrac{[OH^-]}{[H_3O^+]} = \dfrac{4 \times 10^{-1}}{2{,}5 \times 10^{-14}} = 1{,}6 \times 10^{13}$ : $[OH^-] \gg [H_3O^+]$.

**1.3.** L'hydroxyde de sodium étant une base forte, $pH = 14 + \log C_B \Rightarrow C_B = 10^{pH - 14} = 4 \times 10^{-1}\ \text{mol/L}$.

Masse d'hydroxyde de sodium : $C_B = \dfrac{n_B}{V} = \dfrac{m}{MV} \Rightarrow m = VMC_B = 0{,}2 \times 40 \times 4 \times 10^{-1} = 3{,}2\ \text{g}$.

**1.4.** Au cours de la dilution, la quantité de base se conserve : $C_BV = C'_BV' \Rightarrow V = \dfrac{C'_BV'}{C_B} = \dfrac{10^{-1} \times 60}{4 \times 10^{-1}} = 15\ \text{mL}$.

Volume d'eau à ajouter : $V' = V + V_e \Rightarrow V_e = V' - V = 60 - 15 = 45\ \text{mL}$.

**2.1.** Oui.
- La courbe (1) représente le dosage d'un acide fort par une base forte : sa première partie est presque rectiligne, elle présente un seul point d'inflexion (à l'équivalence), $pH_E = 7$ et le saut de pH est important. $A_1H$ est un acide fort.
- La courbe (2) représente le dosage d'un acide faible par une base forte : sa première partie est incurvée, elle présente deux points d'inflexion (l'un à l'équivalence, l'autre à la demi-équivalence), $pH_E > 7$ et le saut de pH est moins important. $A_2H$ est un acide faible.

**2.2.** D'après le graphe : $E_1$ ($V_{BE_1} = 8\ \text{mL}$ ; $pH_{E_1} = 7$) et $E_2$ ($V_{BE_2} = 10\ \text{mL}$ ; $pH_{E_2} = 8{,}5$).
- Pour $A_1H$ : $C_1V = C'_BV_{BE_1} \Rightarrow C_1 = \dfrac{C'_BV_{BE_1}}{V} = \dfrac{10^{-1} \times 8}{10} = 8 \times 10^{-2}\ \text{mol/L}$.
- Pour $A_2H$ : $C_2V = C'_BV_{BE_2} \Rightarrow C_2 = \dfrac{C'_BV_{BE_2}}{V} = \dfrac{10^{-1} \times 10}{10} = 10^{-1}\ \text{mol/L}$.

**2.3.** Le pKa est l'ordonnée du point de la courbe (2) d'abscisse $\dfrac{V_{BE_2}}{2} = 5\ \text{mL}$ (demi-équivalence) : $pK_a \approx 4$.

**2.4.** L'indicateur coloré approprié est celui dont la zone de virage contient le $pH_E$ : le bleu de bromothymol (6,2 – 7,6) pour $A_1H$ et la phénolphtaléine (8 – 10) pour $A_2H$.
""", AB, "fichier")

_add("bac-d-2007-sc-pc-ex2", r"""
**Exercice 2**

Dans un récipient on introduit 7,2g d'eau pure et 40,8g d'éthanoate de méthyléthyle : $CH_3-COO-CH(CH_3)-CH_3$. Le mélange est porté à la température de 100° C.

**1.** Calculer le nombre de mole d'eau et d'ester utilisés.

**2.1.** Ecrire l'équation bilan de la réaction qui se produit entre l'eau et l'ester et nommer les produits obtenus.

**2.2.** L'augmentation de température favorise-t-elle l'hydrolyse ? L'estérification ? Justifier.

**3.** A l'équilibre, la masse d'ester présent dans le mélange est de 24,48g. Déterminer :

**3.1.** La composition molaire du mélange à l'équilibre.

**3.2.** La constante d'équilibre K.

**3.3.** Le rendement η de la réaction ( $η = \dfrac{n_{alcool(formé à l'équilibre)}}{n_{ester(initial)}}$ ).

**4.** On ajoute au mélange précédent, en état d'équilibre, une masse m d'eau. Dans quel sens se déplace l'équilibre? On donne C=12g/mol; H=1g/mol; O=16g/mol.
""", r"""
**1.** $n_{eau} = \dfrac{m_{eau}}{M_{eau}} = \dfrac{7{,}2}{18} = 0{,}4\ \text{mol}$ ; $n_{ester} = \dfrac{m_{ester}}{M_{ester}} = \dfrac{40{,}8}{102} = 0{,}4\ \text{mol}$.

**2.1.** L'équation de la réaction (hydrolyse de l'ester) :
$$CH_3-COO-CH(CH_3)-CH_3 + H_2O \rightleftharpoons CH_3-COOH + CH_3-CH(OH)-CH_3$$
Les produits sont l'acide éthanoïque et le propan-2-ol.

**2.2.** L'augmentation de la température ne favorise aucune des deux réactions (elle ne déplace pas l'équilibre), car l'hydrolyse et l'estérification sont athermiques ; elle permet seulement d'atteindre plus vite l'état d'équilibre.

**3.1.** $(n_{ester})_f = \dfrac{(m_{ester})_f}{M_{ester}} = \dfrac{24{,}48}{102} = 0{,}24\ \text{mol}$ ; $(n_{al})_f = (n_{ac})_f = 0{,}4 - 0{,}24 = 0{,}16\ \text{mol}$.

Composition du mélange à l'équilibre : 0,16 mol d'alcool, 0,16 mol d'acide, 0,24 mol d'ester et 0,24 mol d'eau.

**3.2.** $K = \dfrac{(n_{al})_f(n_{ac})_f}{(n_{ester})_f(n_{eau})_f} = \dfrac{0{,}16^2}{0{,}24^2} = \dfrac{4}{9} \approx 0{,}44$

**3.3.** $\eta = \dfrac{(n_{al})_f}{(n_{ester})_0} = \dfrac{0{,}16}{0{,}4} = 0{,}4$, soit $\eta = 40\ \%$.

**4.** Quand on ajoute une masse d'eau, l'équilibre se déplace dans le sens (1), celui de l'hydrolyse, pour diminuer la quantité d'eau ajoutée (loi de modération).
""", ORG, "fichier", note="Justification de 2.2 complétée : la température n'influe que sur la vitesse (le fichier dit seulement qu'elle ne favorise aucune des deux réactions).")

_add("bac-d-2007-sc-pc-ex3", r"""
**Exercice 3**

On donne $μ_0 = 4π.10^{-7}$ S.I et on néglige le champ magnétique terrestre.

*Figure : i(mA) en fonction de t(ms) : dents de scie, montée linéaire de 0 à 2 mA entre 0 et 40 ms, retour à 0 à 50 ms, puis répétition*

A l'intérieur d'un solénoïde S comportant n=20 spires par cm, on place une petite bobine b dont les caractéristiques sont :

• nombre total de spire N=500.

• surface d'une spire s=100cm².

• résistance totale de la bobine R=10Ω.

**1.** Le solénoïde S et la bobine b ont même axe et le circuit de la bobine est fermé.

On fait passer dans le solénoïde S un courant dont l'intensité i varie de 0 à10A en 5s.

Calculer :

**1.1.** L'intensité moyenne du courant qui circule dans la bobine b entre les instants précédents.

**1.2.** La quantité moyenne totale d'électricité qui a circuler dans la bobine b au cours de l'opération.

**1.3.** Déterminer le sens du courant induit dans la bobine b au cours de l'opération précédente : faire le schéma (solénoïde S + bobine b) sur lequel indiquer les sens des courants.

**2.** On fait passer maintenant dans le solénoïde S un courant dont l'intensité i varie comme l'indique la courbe.

**2.1.** Ecrire l'expression de l'intensité i en fonction du temps dans les intervalles [0 ; 40ms] et [40ms ; 50ms].

**2.2.** Donner l'expression de la force électromotrice induite dans les intervalles précédents et représenter sa variation en fonction du temps dans ces intervalles.
""", r"""
**1.1.** L'intensité moyenne du courant induit : $i_m = \dfrac{e_m}{R}$, avec $e_m = -\dfrac{\Delta\Phi}{\Delta t} = -\dfrac{\Phi_2 - \Phi_1}{\Delta t} = -\dfrac{\Phi_2}{\Delta t}$ ($\Phi_1 = 0$ car $I_1 = 0$).

$\Phi = NBs\cos\theta$ avec $\theta = (\vec{n}, \vec{B}) = \pi$ (orientation choisie sur le schéma), d'où $\Phi_2 = -NBs = -Ns\mu_0nI$ ($n = 20$ spires/cm $= 2000$ spires/m).
$$i_m = \frac{Ns\mu_0nI}{R\Delta t} = \frac{500 \times 100 \times 10^{-4} \times 4\pi \times 10^{-7} \times 2000 \times 10}{10 \times 5} = 2{,}51 \times 10^{-3}\ \text{A} = 2{,}51\ \text{mA}$$

**1.2.** La quantité moyenne d'électricité : $q_m = i_m\Delta t = 2{,}51 \times 10^{-3} \times 5 = 12{,}6 \times 10^{-3}\ \text{C}$.

**1.3.** La f.é.m. étant positive, le sens du courant induit est le sens d'orientation choisi sur la bobine b : il crée dans b un champ opposé à $\vec{B}$ (loi de Lenz), donc il circule dans b en sens inverse du courant du solénoïde.

**2.1.** D'après la courbe :
- si $t \in [0\ ;\ 40\ \text{ms}]$ : $i_1 = at$ avec $a = \dfrac{2 \times 10^{-3}}{40 \times 10^{-3}} = 5 \times 10^{-2}\ \text{A/s}$, soit $i_1 = 5 \times 10^{-2}\,t$ ;
- si $t \in [40\ \text{ms}\ ;\ 50\ \text{ms}]$ : $i_2 = a't + b'$ avec $a' = -\dfrac{2 \times 10^{-3}}{10 \times 10^{-3}} = -2 \times 10^{-1}\ \text{A/s}$ et $b' = 10^{-2}\ \text{A}$, soit $i_2 = -2 \times 10^{-1}\,t + 10^{-2}$.

**2.2.** $e = -\dfrac{d\Phi}{dt}$ or $\Phi = -NBs = -Ns\mu_0ni$, d'où $e = Ns\mu_0n\dfrac{di}{dt} = 12{,}56 \times 10^{-3}\dfrac{di}{dt}$.
- Si $t \in [0\ ;\ 40\ \text{ms}]$ : $e_1 = 12{,}56 \times 10^{-3} \times 5 \times 10^{-2} = 6{,}28 \times 10^{-4}\ \text{V}$ ;
- si $t \in [40\ \text{ms}\ ;\ 50\ \text{ms}]$ : $e_2 = 12{,}56 \times 10^{-3} \times (-2 \times 10^{-1}) = -25{,}1 \times 10^{-4}\ \text{V}$.

Représentation : $e(t)$ est en créneaux, égale à $6{,}28 \times 10^{-4}\ \text{V}$ sur $[0\ ;\ 40\ \text{ms}]$ puis à $-25{,}1 \times 10^{-4}\ \text{V}$ sur $[40\ ;\ 50\ \text{ms}]$, et ainsi de suite à chaque période.
""", IND, "fichier", chapitres=[LAP], note="Les schémas (sens des courants, courbe e = f(t)) sont décrits en mots.")

_add("bac-d-2007-sc-pc-ex4", r"""
**Exercice 4**

**1.** Une Source S émettant une radiation monochromatique éclaire deux fentes $S_1$ et $S_2$ parallèles distantes de 3mm. On observe les interférences sur un écran E situé à 3m du plan des deux fentes.

*Figure : fentes S1 et S2 distantes de 3mm, écran E à 3m, point O sur l'écran*

Quelle est l'interfrange i si le milieu de la troisième frange brillante située au dessus de la frange centrale se trouve à la distance l=3,6mm du milieu de la troisième frange brillante située en dessous. Déduire la longueur d'onde de la radiation émise par la source S.

**2.** La source S émet à présent deux radiations de longueur d'onde respective $λ_1$=0,48μm et $λ_2$=0,54μm m.

**2.1.** Qu'observe-t-on sur l'écran E ?

**2.2.** A quelle distance de la frange centrale observe-t-on la première coïncidence entre franges brillantes ?

**3.** La source S émet de la lumière blanche.

**3.1.** Qu'observe-t-on sur l'écran E?

**3.2.** On place la fente d'un spectroscope dans le plan de l'écran E et parallèlement à la frange centrale et à 4mm de celle-ci.

Quel est le nombre des franges brillantes observées en ce point et leurs longueurs d'ondes ?

On rappelle que les limites du spectre visible sont [0,4μm ; 0, 8μm].
""", r"""
**1.** La distance entre le milieu de la troisième frange brillante d'un côté et le milieu de la troisième frange brillante de l'autre côté représente six interfranges : $l = 6i \Rightarrow i = \dfrac{l}{6} = \dfrac{3{,}6 \times 10^{-3}}{6} = 0{,}6\ \text{mm}$.

Longueur d'onde : $i = \dfrac{\lambda D}{a} \Rightarrow \lambda = \dfrac{ia}{D} = \dfrac{0{,}6 \times 10^{-3} \times 3 \times 10^{-3}}{3} = 0{,}6 \times 10^{-6}\ \text{m}$.

**2.1.** On observe deux systèmes de franges qui se superposent et dont les franges centrales coïncident. De part et d'autre de la frange centrale, d'autres coïncidences peuvent être observées.

**2.2.** Il y a coïncidence entre franges brillantes si et seulement si
$$x_1 = x_2 \Leftrightarrow \frac{k_1\lambda_1D}{a} = \frac{k_2\lambda_2D}{a} \Leftrightarrow k_1\lambda_1 = k_2\lambda_2 \Rightarrow \frac{k_1}{k_2} = \frac{\lambda_2}{\lambda_1} = \frac{0{,}54}{0{,}48} = \frac{9}{8}$$
La première coïncidence est entre la 9e frange brillante pour $\lambda_1$ et la 8e frange brillante pour $\lambda_2$, à la distance
$$x_1 = \frac{k_1\lambda_1D}{a} = \frac{9 \times 0{,}48 \times 10^{-6} \times 3}{3 \times 10^{-3}} = 4{,}32 \times 10^{-3}\ \text{m}$$

**3.1.** On observe une frange centrale très blanche et, de part et d'autre de celle-ci, quelques franges irisées, puis l'écran paraît d'un blanc dit « d'ordre supérieur ».

**3.2.** Au point M défini par $x = 4\ \text{mm}$, les franges brillantes sont caractérisées par :
$$x = \frac{k\lambda D}{a} \Rightarrow \lambda = \frac{ax}{kD} = \frac{3 \times 10^{-3} \times 4 \times 10^{-3}}{3k} \quad \text{soit} \quad \lambda = \frac{4 \times 10^{-6}}{k}$$
D'après les limites du spectre : $0{,}4 \times 10^{-6} \leq \dfrac{4 \times 10^{-6}}{k} \leq 0{,}8 \times 10^{-6} \Leftrightarrow 5 \leq k \leq 10$, donc $k \in \{5, 6, 7, 8, 9, 10\}$.

On observe 6 franges brillantes au point M, de longueurs d'onde :
$\lambda_1 = \dfrac{4 \times 10^{-6}}{5} = 0{,}8\ \mu\text{m}$ ; $\lambda_2 = \dfrac{4 \times 10^{-6}}{6} \approx 0{,}67\ \mu\text{m}$ ; $\lambda_3 = \dfrac{4 \times 10^{-6}}{7} \approx 0{,}57\ \mu\text{m}$ ; $\lambda_4 = \dfrac{4 \times 10^{-6}}{8} = 0{,}5\ \mu\text{m}$ ; $\lambda_5 = \dfrac{4 \times 10^{-6}}{9} \approx 0{,}44\ \mu\text{m}$ ; $\lambda_6 = \dfrac{4 \times 10^{-6}}{10} = 0{,}4\ \mu\text{m}$.
""", OPT, "fichier")


# ═══════════════════════════════ C 2007 — session normale ═════════════════════
# Recueil IPN « Corrigé des sujets du baccalauréat 7e C 2002-2012 »
# (PC_C_recueil_2002-2012_corrige.pdf, p. 89-94), sans restriction d'usage →
# corrigés transcrits ; erreurs du fichier corrigées et notées.

_add("bac-c-2007-sn-pc-ex1", r"""
**Exercice 1**

**1.** On considère un mono alcool A dont l'oxydation ménagée donne d'abord un produit B qui colore le réactif de Schiff puis un produit C qui rougit le tournesol.

**1.1.** Déterminer la formule brute du monoalcool A sachant que sa masse molaire moléculaire est M=60g/mol.(0,5pt)

**1.2.** Quelle est la classe du monoalcool A? Ecrire sa formule semi développée et préciser son nom.

**1.3.** Ecrire la formule semi développée du produit C et donner son nom.(0,5pt)

*Figure : courbe n(mol) en fonction de t(mn), graduations 0,1 mol et 10 mn, tangente au point M*

**2.** Le corps C réagit avec un alcool A' pour donner de l'eau et un corps D de formule brute $C_5H_{10}O_2$.

**2.1.** Préciser la nature de la réaction qui a lieu entre C et A'.

Quelles sont les caractéristiques de cette réaction ?

**2.2.** Déterminer la formule brute de l'alcool A'; écrire sa formule semi développée et donner son nom; en déduire la formule semi développée de D et préciser son nom. (0,75pt)

**2.3.** Le mélange initial entre C et A' est formé de 0, 75 mol de C et de 0,75 mol de A'. La courbe ci- contre traduit les variations du nombre de mole de D formé au cours du temps.

**2.3.1.** Donner la composition finale du mélange.(0,5pt)

**2.3.2.** Définir la vitesse de formation de D et calculer sa valeur à t=15min.(0,75pt)

Données: C : 12g/mol ; H : 1g/mol ; O : 16g/mol.

""", r"""
**1.1.** La formule brute des monoalcools saturés est $C_nH_{2n+2}O$ : $M = 14n + 18 = 60 \Rightarrow 14n = 42$ et $n = 3$.

La formule brute de A est donc $C_3H_8O$.

**1.2.** L'oxydation ménagée de A donne d'abord un aldéhyde B (test de Schiff positif) puis un acide carboxylique C : A est un alcool primaire, $CH_3-CH_2-CH_2-OH$, propan-1-ol.

**1.3.** Le produit C est $CH_3-CH_2-COOH$, acide propanoïque.

**2.1.** La réaction entre C et A' est une estérification ; ses caractéristiques sont : lente, limitée, athermique.

**2.2.** D est un ester $C_5H_{10}O_2$ issu de l'acide propanoïque (3 atomes de carbone) : l'alcool A' apporte 2 atomes de carbone. A' a pour formule brute $C_2H_6O$ : $CH_3-CH_2-OH$, éthanol.

D : $CH_3-CH_2-COO-CH_2-CH_3$, propanoate d'éthyle.

**2.3.1.** Le mélange initial est équimolaire (0,75 mol de C et 0,75 mol de A') ; d'après la courbe, il se forme 0,5 mol d'ester à l'équilibre (rendement $\dfrac{2}{3}$ pour un alcool primaire). La composition finale du mélange est : 0,5 mol d'ester ; 0,5 mol d'eau ; 0,25 mol d'alcool ; 0,25 mol d'acide.

**2.3.2.** La vitesse de formation de D est la dérivée du nombre de moles de D par rapport au temps, $V = \dfrac{dn_D}{dt}$ : c'est le coefficient directeur de la tangente à la courbe au point d'abscisse t.

À $t = 15\ \text{min}$ (tangente en M), le fichier lit $V \approx 93 \times 10^{-4}\ \text{mol/min}$.
""", ORG, "fichier", chapitres=[CIN], note="La courbe de l'énoncé source est trop floue pour relire la tangente en M : la valeur V ≈ 93.10^-4 mol/min est celle du fichier.")

_add("bac-c-2007-sn-pc-ex2", r"""
**Exercice 2**

**1.** On prépare une solution d'un acide carboxylique R-COOH de concentration 0,1 mol/L à 25°C. Le pH de la solution obtenue est égal à 3.

**1.1.** Dire si cet acide est faible ou fort Justifier votre réponse.(0,5pt)

**1.2.** Ecrire l'équation de dissolution de cet acide dans l'eau.(0,5pt)

**1.3.** Sachant que la dissolution de cet acide est endothermique, quel est l'effet d'une élévation de température sur le pH de la solution.(0,5pt)

**1.4.** On ajoute de l'eau à la solution d'acide. Quel est l'effet de cette dilution sur l'ionisation de l'acide.(0,5pt)

**2.** Une quantité de l'acide carboxylique R-COOH a été obtenu par l'oxydation ménagée de 9g d'un alcool primaire A. On suppose que tout l'alcool primaire a été oxydé en acide. Cette quantité d'acide, dissoute dans l'eau est dosée par une solution de soude. Pour obtenir l'équivalence, il a fallu verser un volume de la solution basique contenant 0,15 mol de soude. Déterminer la masse molaire de l'alcool A. Donner sa formule semi développée et son nom.(1pt)

""", r"""
**1.1.** Pour savoir si l'acide est fort ou faible, on compare pH et $-\log C_a$ : $C_a = 0{,}1\ \text{mol/L}$ et $-\log 0{,}1 = 1 \neq 3$ ; l'acide est faible (sa dissociation est partielle).

**1.2.** $R-COOH + H_2O \rightleftharpoons R-COO^- + H_3O^+$

**1.3.** La dissolution étant endothermique, l'élévation de la température favorise l'ionisation de l'acide : la concentration en ions hydronium augmente et le pH diminue.

**1.4.** L'ionisation de l'acide augmente avec la dilution.

**2.** À l'équivalence : $n_a = n_b = 0{,}15\ \text{mol}$.

Au cours de l'oxydation ménagée totale, le nombre de moles d'alcool est égal au nombre de moles d'acide obtenu : $n_{ac} = n_{al} = \dfrac{m_{al}}{M_{al}} \Rightarrow M_{al} = \dfrac{m_{al}}{n_{al}} = \dfrac{9}{0{,}15} = 60\ \text{g/mol}$.

La formule brute des alcools est $C_nH_{2n+2}O$ : $M = 14n + 18 = 60 \Rightarrow n = \dfrac{60 - 18}{14} = 3$.

L'alcool A, primaire, est $CH_3-CH_2-CH_2-OH$ : propan-1-ol.
""", AB, "fichier", chapitres=[ORG])

_add("bac-c-2007-sn-pc-ex3", r"""
**Exercice 3**

Les frottements sont négligeables.

On étudie le mouvement d'un solide S sur une piste, constituée d'une partie rectiligne AB= l et d'une partie BC représentant la moitié d'un cercle de centre O et de rayon r (fig1).

On exerce entre A et B sur le solide S, qui était au repos en A, une force $\vec{F}$ horizontale d'intensité constante.

*Figure : fig 1, piste horizontale AB puis demi-cercle BC de centre O, point M repéré par θ ; Application numérique : m=0,2kg ; r=1m ; g=10m/s² ; ℓ=1,5m*

**1.** Déterminer la nature du mouvement entre A et B et exprimer en fonction de F, l et m la vitesse Vb du solide au point B.(0,5pt)

**2.** Déterminer en fonction de F, l, m, r, g et θ l'expression de la vitesse au point M défini par l'angle $θ_0 = (\vec{OB};\vec{OM})$.

**3.** Déterminer en fonction de F, m, r, g et θ l'expression de la réaction R au point M. Calculer la valeur minimale $F_m$ de F qui permet que S atteigne le point C. (1pt)

**4.** On donne à F la valeur $F_0$=7/3 N.

*Figure : fig 2, point D sur le demi-cercle repéré par $θ_0$, repère (D ; x ; y), point d'impact I sur AB*

**4.1.** Le solide S perd contact avec la piste au point D dont la position est définie par l'angle $θ_0 = (\vec{OB};\vec{OD})$. Déterminer l'angle $θ_0$ et calculer la vitesse VD en ce point D.

**4.2.** Etablir dans le repère (D;x;y) de la fig 2 l'équation de la trajectoire du solide S.

**4.3.** Calculer l'abscisse du point I d'impact du solide S sur le plan horizontal AB

""", r"""
**1.** RFD : $\sum \vec{F}_{ex} = \vec{P} + \vec{R} + \vec{F} = m\vec{a}$. En projetant suivant AB (pas de frottements) : $F = ma \Rightarrow a = \dfrac{F}{m} = \text{cte}$ : le mouvement est rectiligne uniformément varié (accéléré).

La vitesse en B : $V_B^2 - V_A^2 = 2a \cdot AB$ avec $V_A = 0$, d'où $V_B^2 = 2\dfrac{F}{m}\ell \Rightarrow V_B = \sqrt{\dfrac{2F\ell}{m}}$.

**2.** Théorème de l'énergie cinétique entre B et M :
$$\frac{1}{2}mV_M^2 - \frac{1}{2}mV_B^2 = W(\vec{R}) + W(\vec{P}) = -mgr(1 - \cos\theta)$$
$$V_M = \sqrt{\frac{2F\ell}{m} - 2gr(1 - \cos\theta)}$$

**3.** La RFD donne $\vec{P} + \vec{R} = m\vec{a}$ ; en projetant suivant la normale $\vec{n}$ (dirigée vers O) : $R - mg\cos\theta = m\dfrac{V_M^2}{r}$, soit :
$$R = mg\cos\theta + \frac{m}{r}V_M^2 = 3mg\cos\theta + \frac{2F\ell}{r} - 2mg$$
Au point C : $\theta = \pi$ et il faut $R_C \geq 0$ : $R_C = -3mg + \dfrac{2F\ell}{r} - 2mg \geq 0 \Rightarrow F \geq \dfrac{5mgr}{2\ell}$, d'où $F_m = \dfrac{5mgr}{2\ell} = \dfrac{5 \times 0{,}2 \times 10 \times 1}{2 \times 1{,}5} \approx 3{,}33\ \text{N}$.

**4.1.** Le solide perd le contact en D quand $R_D = 3mg\cos\theta_0 + \dfrac{2F_0\ell}{r} - 2mg = 0$ :
$$\cos\theta_0 = \frac{2}{3} - \frac{2F_0\ell}{3rmg} = \frac{2}{3} - \frac{2 \times \frac{7}{3} \times 1{,}5}{3 \times 1 \times 0{,}2 \times 10} = -0{,}5 \Rightarrow \theta_0 = 120°$$
$$V_D = \sqrt{\frac{2F_0\ell}{m} - 2gr(1 - \cos\theta_0)} = \sqrt{35 - 30} \approx 2{,}2\ \text{m/s}$$

**4.2.** En D, la vitesse $\vec{V_D}$ est tangente au cercle ; OD faisant l'angle $\alpha = 30°$ avec l'horizontale, $\vec{V_D}$ fait l'angle $\beta = 60°$ avec l'horizontale, dirigée vers le haut et vers A. Dans le repère (D ; x ; y) de la figure 2 (x horizontal vers A, y vertical vers le bas) :

La RFD donne $\vec{P} = m\vec{a}$, soit $\vec{a} = \vec{g}$.
- Suivant Dx : $a_x = 0$, $V_x = V_D\cos\beta$, $x = V_D\cos\beta \cdot t$ : mouvement uniforme.
- Suivant Dy : $a_y = g$, $V_y = gt - V_D\sin\beta$, $y = \dfrac{1}{2}gt^2 - V_D\sin\beta \cdot t$.

L'équation de la trajectoire est : $y = \dfrac{1}{2}g\dfrac{x^2}{V_D^2\cos^2\beta} - x\tan\beta$, soit $y \approx 4x^2 - 1{,}73x$ (en m) : c'est une parabole.

**4.3.** Le point I a pour ordonnée $y_I = r + r\cos\beta = r(1 + \cos\beta) = 1{,}5\ \text{m}$ (hauteur de D au-dessus de AB).

Calcul de $x_I$ : $4x_I^2 - 1{,}73x_I - 1{,}5 = 0$ ; $\sqrt{\Delta} \approx 5{,}2$, d'où $x_I \approx 0{,}87\ \text{m}$ (l'autre racine, $x'_I \approx -0{,}43\ \text{m}$, est à rejeter).

*Complément BacUp (non officiel).* D est à la distance horizontale $r\cos\alpha = 0{,}87\ \text{m}$ de la verticale de B : le point d'impact I est donc pratiquement confondu avec B.
""", CH, "fichier", chapitres=[CIN], note="Le fichier écrit « r.u.v » pour la nature du mouvement entre A et B. Les schémas du fichier (forces, repère en D) sont décrits en mots.")

_add("bac-c-2007-sn-pc-ex4", r"""
**Exercice 4**

Dans tout l'exercice le poids sera négligeable devant les autres forces.

**1.** Une particule de charge q=-e et de masse m est émise sans vitesse par une cathode C et accélérée par une anode A à l'aide d'une différence de potentiel $U_0 = V_A - V_C$ = 300V. Calculer la vitesse $V_0$ de la particule lorsqu'elle arrive en A. On donne : $e = 1,6.10^{-19}$C; m = 9,1.10 [?] kg. (0,5pt)

*Figure : cathode C, anode A, trous O' et O, plaques P chargées + et −, longueur ℓ, axes x et y*

**2.** La particule décrit un mouvement rectiligne uniforme entre les points O' et O.

**2.1.** En O, la particule pénètre avec la vitesse $\vec{V_0}$ dans une zone où règne un champ électrique dû à une tension U existant entre des plaques $P_1$ et $P_2$ de longueur l et distantes de d.

**2.1.1.** Déterminer l'équation de la trajectoire de la particule entre les plaques et préciser sa nature.(0,75pt)

**2.1.2.** Déterminer la valeur de la déviation angulaire électrique α. On donne : U = 50V, d = 4cm l=10cm.

*Figure : zone carrée MNPQ de champ $\vec{B}$ sortant, entrée en O*

**2.2.** On remplace le champ électrique $\vec{E}$ par un champ magnétique $\vec{B}$ crée dans une zone carrée MNPQ de coté a=6cm. La particule pénètre dans cette zone au point O avec la même vitesse $\vec{V_0}$.

**2.2.1.** Déterminer la nature du mouvement de la particule dans le champ magnétique $\vec{B}$ et donner l'expression du rayon de la trajectoire en fonction de e, m, B et $U_0$.

**2.2.2.** Déterminer la valeur de la déviation angulaire magnétique α si la particule sort entre P et N. On donne: $B = 1,5.10^{-4}$T. (0,25pt)

**2.2.3.** Quelle est la valeur minimale à donner au champ magnétique $\vec{B}$ pour que la particule décrive un demi cercle. (0,5pt)

""", r"""
**1.** Théorème de l'énergie cinétique entre C et A : $\dfrac{1}{2}mV_0^2 - 0 = |q|U_0 \Rightarrow V_0 = \sqrt{\dfrac{2|q|U_0}{m}}$.

Application numérique (avec $m = 9{,}1 \times 10^{-31}\ \text{kg}$) : $V_0 = \sqrt{\dfrac{2 \times 1{,}6 \times 10^{-19} \times 300}{9{,}1 \times 10^{-31}}} \approx 10{,}3 \times 10^6\ \text{m/s}$.

**2.1.1.** La RFD donne $\vec{F_e} + \vec{P} = m\vec{a}$ avec $P \ll F_e$, d'où $\vec{a} = \dfrac{q\vec{E}}{m}$ :
$$a_x = 0 \quad ; \quad a_y = \frac{|q|E}{m} = \frac{|q|U}{md} = \text{cte}$$
Les équations horaires sont : $x = V_0t$ et $y = \dfrac{1}{2}\dfrac{|q|U}{md}t^2$.

L'équation de la trajectoire : $y = \dfrac{1}{2}\dfrac{|q|U}{md}\dfrac{x^2}{V_0^2} = \dfrac{U}{4dU_0}x^2$ ; c'est un arc de parabole.

Application numérique : $y = \dfrac{50}{4 \times 0{,}04 \times 300}x^2 \approx 1{,}04x^2$ (x et y en m).

**2.1.2.** À la sortie S des plaques : $\tan\alpha = \left(\dfrac{dy}{dx}\right)_{x = \ell} = \dfrac{U\ell}{2dU_0} = \dfrac{50 \times 0{,}1}{2 \times 0{,}04 \times 300} \approx 0{,}21 \Rightarrow \alpha \approx 11{,}8°$.

**2.2.1.** La force magnétique est perpendiculaire à la vitesse : sa puissance est nulle, $\mathcal{P} = \vec{F_m} \cdot \vec{V} = 0$, donc son travail est nul et $\Delta E_c = 0$ : $E_c = \text{cte}$ et $V = \text{cte}$.

$\vec{a} = \vec{a_N} + \vec{a_T}$ or $V = \text{cte} \Rightarrow a_T = \dfrac{dV}{dt} = 0$, donc $\vec{a} = \vec{a_N}$ : le mouvement est circulaire uniforme.

Expression du rayon : $a_N = \dfrac{V_0^2}{R} = \dfrac{|q|V_0B}{m} \Rightarrow R = \dfrac{mV_0}{|q|B} = \dfrac{1}{B}\sqrt{\dfrac{2mU_0}{e}}$.

**2.2.2.** $R = \dfrac{1}{1{,}5 \times 10^{-4}}\sqrt{\dfrac{2 \times 9{,}1 \times 10^{-31} \times 300}{1{,}6 \times 10^{-19}}} \approx 0{,}39\ \text{m}$. La particule sort entre P et N, après avoir parcouru la largeur a du champ : $\sin\alpha' = \dfrac{a}{R} \approx 0{,}15 \Rightarrow \alpha' \approx 9°$.

**2.2.3.** La particule décrit un demi-cercle si son diamètre tient dans la demi-largeur de la zone (O est au milieu de MQ) : $2R \leq \dfrac{a}{2}$, soit $R \leq \dfrac{a}{4}$ :
$$\frac{1}{B}\sqrt{\frac{2mU_0}{e}} \leq \frac{a}{4} \Rightarrow B \geq \frac{4}{a}\sqrt{\frac{2mU_0}{e}} \Rightarrow B_{min} = \frac{4}{0{,}06}\sqrt{\frac{2 \times 9{,}1 \times 10^{-31} \times 300}{1{,}6 \times 10^{-19}}} \approx 3{,}9 \times 10^{-3}\ \text{T}$$
""", MCU, "fichier", chapitres=[CIN], note="Le fichier écrit y = 0,01x² (valable avec x et y en cm) puis l'utilise avec ℓ en m, d'où tan α = 2.10^-3 et α = 0,11° ; en unités SI y ≈ 1,04x², tan α ≈ 0,21 et α ≈ 11,8°. Il donne Bmin = 0,38.10^-4 T ; le calcul donne 3,9.10^-3 T (avec B = 1,5.10^-4 T, R ≈ 0,39 m, bien plus grand que a/4). La masse de l'énoncé, illisible, est celle de l'électron (9,1.10^-31 kg), cohérente avec V0. Les schémas sont décrits en mots.")

_add("bac-c-2007-sn-pc-ex5", r"""
**Exercice 5**

On se propose de déterminer la résistance R d'un conducteur ohmique, l'inductance L d'une bobine de résistance négligeable et la capacité C d'un condensateur. Ce dipôle R, L, C est branché aux bornes d'un générateur débitant une tension alternative sinusoïdale.

*Figure : Fig 1, GBF, ampèremètre A, voltmètre V, dipôle R, L, C en série*

**1.** L'intensité du courant indiquée par l'ampèremètre A passe par une valeur maximale $I_0$ pour une fréquence $N_0$.

**1.1.** Quelle est la relation entre les deux valeurs L et C ?

**1.2.** Calculer la valeur de R sachant que le voltmètre V aux bornes du générateur indique U=3V et l'ampèremètre A indique $I_0$=150mA.

*Figure : Fig 2, GBF, voltmètre V, R entre M et N, bobine L entre N et P, voie 2 en N, voie 1 en P, masse en M ; Fig 3, deux sinusoïdes voie 1 et voie 2, échelle 1cm*

**2.** Le condensateur et l'ampèremètre sont enlevés, le générateur délivre toujours la même tension de 3V, la fréquence restant $N_0$. Un oscillographe bicourbe branché comme l'indique la figure 2 visualise les sinusoïdes de la figure 3,

**2.1.** Quelles sont les grandeurs affichées sur les voies 1 et 2 ? La figure 3 indique que la sinusoïde observée sur la voie 1 est en avance de phase sur la sinusoïde observée sur la voie 2. Cette indication est-elle correcte ? Pourquoi?

**2.2.** Quelle est la durée du balayage, si $N_0$=125Hz ?

**2.3.** Les deux sinusoïdes sont décalées de 1,8cm. Quelle est la phase de l'une des grandeurs par rapport à l'autre ? (0,75pt)

**2.4.** En déduire l'inductance L de la bobine. Quelle est la valeur de la capacité C du condensateur utilisé dans la première question ? (1 pt)

**3.** Tracer le diagramme de Fresnel des impédances correspondantes au dipôle R, L, C pour une fréquence N=50Hz. On prendra pour échelle 1 cm pour 20Ω. En déduire le déphasage entre u et i.

""", r"""
**1.1.** À la résonance d'intensité : $LC\omega_0^2 = 1 \Rightarrow 4\pi^2N_0^2LC = 1$.

**1.2.** À la résonance, l'impédance se réduit à R : $U = RI_0 \Rightarrow R = \dfrac{U}{I_0} = \dfrac{3}{0{,}15} = 20\ \Omega$.

**2.1.** La voie 1 affiche $u_{PM}$, tension aux bornes de l'ensemble (R, L) ; la voie 2 affiche $u_{NM}$, tension aux bornes de la résistance, image de l'intensité i.

Oui, l'indication est correcte : le circuit (R, L) est inductif, la tension aux bornes de l'ensemble est en avance de phase sur l'intensité.

**2.2.** $T = \dfrac{1}{N_0} = 8 \times 10^{-3}\ \text{s}$ : la période occupe 8 cm, la durée de balayage est de 1 ms par cm.

**2.3.** Le décalage de 1,8 cm correspond à $\Delta t = 1{,}8\ \text{ms}$ : $|\Delta\varphi| = \omega\Delta t = 2\pi N_0\Delta t = 2\pi \times 125 \times 1{,}8 \times 10^{-3} = 0{,}45\pi\ \text{rad}$.

**2.4.** $\tan\varphi = \dfrac{L\omega_0}{R} \Rightarrow L = \dfrac{R\tan\varphi}{2\pi N_0} = \dfrac{20\tan(0{,}45\pi)}{2\pi \times 125} \approx 0{,}16\ \text{H}$.

Et $LC\omega_0^2 = 1 \Rightarrow C = \dfrac{1}{4\pi^2N_0^2L} \approx 10^{-5}\ \text{F}$.

**3.** Pour N = 50 Hz :
- $R = 20\ \Omega$, représenté par 1 cm ;
- $Z_B = L\omega \approx 50\ \Omega$, représenté par 2,5 cm ;
- $Z_C = \dfrac{1}{C\omega} \approx 318\ \Omega$, représenté par 15,9 cm ;
- $Z = \sqrt{R^2 + (Z_B - Z_C)^2} \approx 269\ \Omega$, représenté par 13,5 cm.

Le diagramme de Fresnel : le vecteur R sur l'axe des phases, puis $Z_B$ perpendiculaire vers le haut et $Z_C$ vers le bas ; le vecteur Z ferme la construction.

$\tan\varphi' = \dfrac{Z_B - Z_C}{R} \approx -13{,}4 \Rightarrow \varphi' \approx -85°$ : la tension est en retard sur l'intensité.
""", RLC, "fichier", note="Le diagramme de Fresnel du fichier est décrit en mots.")

# ═══════════════════════════════ C 2007 — session complémentaire ══════════════
# Recueil IPN « Corrigé des sujets du baccalauréat 7e C 2002-2012 »
# (PC_C_recueil_2002-2012_corrige.pdf, p. 95-102), sans restriction d'usage →
# corrigés transcrits ; erreurs du fichier corrigées et notées.

_add("bac-c-2007-sc-pc-ex1", r"""
**Exercice 1**

On dissout une masse m d'hydroxyde de sodium NaOH dans 200mL d'eau pure pour obtenir une solution aqueuse $S_B$ de pH=13.6 à 25° C.

**1.1.** Ecrire l'équation de dissolution de l'hydroxyde de sodium dans l'eau.(0.5pt)

**1.2.** Comparer les concentrations des ions $H_3O^+$ et $OH^-$ dans la solution $S_B$(0.5pt)

**1.3.** Trouver la valeur de la concentration $C_B$ de la solution $S_B$ et en déduire la valeur de m.

**1.4.** On prépare à partir de la solution $S_B$ une nouvelle solution $S'_B$ de volume V' = 60mL et de concentration $C'_B=10^{-1}$mol/L. Déterminer le volume V de la solution $S_B$ et le volume $V_E$ d'eau pure utilisés pour préparer la solution $S'_B$. (0,5pt)

*Figure : courbes (1) et (2), pH en fonction de v(mL) de 0 à 15, pH de 1 à 12, sauts vers 8 mL et 10 mL*

**2.** On a tracé sur le document de la figure les courbes représentatives pH=f(t) obtenues en mesurant le pH au cours de l'addition progressive de la solution aqueuse $S'_B$ :

• à 10mL d'une solution aqueuse d'un acide noté $A_1H$ (courbe 1).

• à 10mL d'une solution aqueuse d'un acide noté $A_2H$ (courbe 2).

*D'après le corrigé :* les points d'équivalence sont $E_1$ ($V_{BE_1} = 8\ \text{mL}$ ; $pH_{E_1} = 7$) pour la courbe 1 et $E_2$ ($V_{BE_2} = 10\ \text{mL}$ ; $pH_{E_2} = 8{,}5$) pour la courbe 2 ; à la demi-équivalence de la courbe 2 ($v = 5\ \text{mL}$), $pH \approx 4$.

**2.1.** L'observation de ces deux courbes permet-elle de prévoir sans calcul, la force relative des acides étudiés ? Justifier. (0,5pt)

**2.2.** Calculer les concentrations $C_1$ et $C_2$ des acides $A_1H$ et $A_2H$.

**2.3.** Trouver pour l'acide faible la valeur du pKa du couple correspondant.

**2.4.** Le tableau ci-contre donne pour trois indicateurs colorés la zone de virage. Quel indicateur coloré paraît le plus approprié à chaque dosage ?

| L'indicateur coloré | Zone de virage |
|---|---|
| Le bleu de bromothymol | 6.2 – 7.6 |
| L'hélianthine | 3.1 – 4,4 |
| La phénophtaléine | 8 – 10 |

""", r"""
**1.1.** $NaOH \xrightarrow{H_2O} Na^+ + OH^-$

**1.2.** $[H_3O^+] = 10^{-pH} = 10^{-13{,}6} \approx 2{,}5 \times 10^{-14}\ \text{mol/L}$ et $[OH^-] = 10^{pH - 14} = 10^{-0{,}4} \approx 4 \times 10^{-1}\ \text{mol/L}$.

$\dfrac{[OH^-]}{[H_3O^+]} = \dfrac{4 \times 10^{-1}}{2{,}5 \times 10^{-14}} = 1{,}6 \times 10^{13}$ : $[OH^-] \gg [H_3O^+]$.

**1.3.** L'hydroxyde de sodium étant une base forte : $pH = 14 + \log C_B \Rightarrow C_B = 10^{pH - 14} \approx 4 \times 10^{-1}\ \text{mol/L}$.

$C_B = \dfrac{n_B}{V} = \dfrac{m}{MV} \Rightarrow m = VMC_B = 0{,}2 \times 40 \times 4 \times 10^{-1} = 3{,}2\ \text{g}$.

**1.4.** Dilution : $C_BV = C'_BV' \Rightarrow V = \dfrac{C'_BV'}{C_B} = \dfrac{10^{-1} \times 60}{4 \times 10^{-1}} = 15\ \text{mL}$.

Volume d'eau à ajouter : $V' = V + V_E \Rightarrow V_E = V' - V = 60 - 15 = 45\ \text{mL}$.

**2.1.** Oui.
- La courbe 1 représente le dosage d'un acide fort par une base forte : la première partie de la courbe est presque rectiligne, $pH_E = 7$ et le saut de pH est plus important ; $A_1H$ est un acide fort.
- La courbe 2 représente le dosage d'un acide faible par une base forte : la première partie de la courbe est incurvée, $pH_E > 7$ et le saut de pH est moins important ; $A_2H$ est un acide faible.

**2.2.** D'après le graphe : $E_1$ ($V_{BE_1} = 8\ \text{mL}$ ; $pH_{E_1} = 7$) et $E_2$ ($V_{BE_2} = 10\ \text{mL}$ ; $pH_{E_2} = 8{,}5$).
- Pour $A_1H$ : $C_1V = C'_BV_{BE_1} \Rightarrow C_1 = \dfrac{10^{-1} \times 8}{10} = 8 \times 10^{-2}\ \text{mol/L}$.
- Pour $A_2H$ : $C_2V = C'_BV_{BE_2} \Rightarrow C_2 = \dfrac{10^{-1} \times 10}{10} = 10^{-1}\ \text{mol/L}$.

**2.3.** Le pKa est l'ordonnée du point d'abscisse $\dfrac{V_{BE_2}}{2} = 5\ \text{mL}$ (demi-équivalence) : $pK_a \approx 4$.

**2.4.** L'indicateur coloré approprié est celui dont la zone de virage contient le $pH_E$ : le bleu de bromothymol pour $A_1H$ ($pH_E = 7$) et la phénolphtaléine pour $A_2H$ ($pH_E = 8{,}5$).
""", AB, "fichier", note="L'énoncé source écrit « pH = f(t) » pour les courbes de dosage pH = f(v).")

_add("bac-c-2007-sc-pc-ex2", r"""
**Exercice 2**

Le 2-méthylbutanal noté A et la 3-méthylbutan-2-one noté B sont deux isomères de formule brute $C_5H_{10}O$.

**1.1.** Donner la formule semi développée de A. Encadrer le groupement fonctionnel. Donner le nom de la fonction.

**1.2.** Le 2-méthylbutanal est oxydé par les ions dichromate ($Cr_2O_7^{2-}$) en milieu acide : La solution prend la teinte verte des ions $Cr^{3+}$. Ecrire l'équation bilan de la réaction.

**2.** La 3-méthylbutan-2-one a pour formule semi développée : $CH_3-CO-CH(CH_3)-CH_3$

**2.1.** Encadrer le groupement fonctionnel. Donner le nom de la fonction.

**2.2.** Ce composé est obtenu par oxydation d'un alcool. Donner le nom et la formule semi développée de cet alcool.

**3.** Cet alcool lui-même peut être obtenu de façon majoritaire par hydratation d'un hydrocarbure. Donner le nom et la formule semi développée de cet hydrocarbure.pt)

**4.** Citer un test d'identification commun aux deux isomères A et B et citer un autre test permettant de les différencier en précisant avec lequel des deux composés le test est positif.(pt)

""", r"""
**1.1.** $CH_3-CH_2-CH(CH_3)-CHO$ ; le groupement fonctionnel $-CHO$ est celui de la fonction aldéhyde.

**1.2.** Les demi-équations :
$$Cr_2O_7^{2-} + 14H^+ + 6e^- \rightleftharpoons 2Cr^{3+} + 7H_2O$$
$$C_4H_9-CHO + H_2O \rightleftharpoons C_4H_9-COOH + 2H^+ + 2e^-$$
D'où l'équation-bilan de l'oxydoréduction :
$$3C_4H_9-CHO + Cr_2O_7^{2-} + 8H^+ \rightarrow 3C_4H_9-COOH + 2Cr^{3+} + 4H_2O$$

**2.1.** $CH_3-CO-CH(CH_3)-CH_3$ : le groupement fonctionnel $C=O$, lié à deux atomes de carbone, est celui de la fonction cétone.

**2.2.** La 3-méthylbutan-2-one étant une cétone, elle est obtenue par oxydation de l'alcool secondaire 3-méthylbutan-2-ol : $CH_3-CH(OH)-CH(CH_3)-CH_3$.

**3.** Le 3-méthylbutan-2-ol est le produit majoritaire de l'hydratation du 3-méthylbut-1-ène, d'après la règle de Markovnikov : $CH_2=CH-CH(CH_3)-CH_3$.

**4.** Le test d'identification commun aux aldéhydes et aux cétones est le test de la 2,4-DNPH, qui donne un précipité jaune avec les deux isomères.

Un test permettant de les distinguer est le test de Tollens (nitrate d'argent ammoniacal), qui donne un dépôt d'argent (miroir d'argent) avec l'aldéhyde A, alors qu'il est négatif avec la cétone B.
""", ORG, "fichier", note="Le fichier numérote 2.3 et 3 les réponses aux questions 3 et 4 de l'énoncé ; la numérotation de l'énoncé est suivie.")

_add("bac-c-2007-sc-pc-ex3", r"""
**Exercice 3**

Les frottements sont négligeables.

On considère un ressort très long à spires non jointives de masse négligeable et de raideur K.

*Figure : ressort horizontal fixé en A, solide (S) sur une table horizontale*

Le ressort est placé sur une table horizontale. On fixe l'une des extrémités du ressort et on accroche à son autre extrémité un solide ponctuel de masse m.

On déplace le solide de sa position d'équilibre d'une distance $x_o$ =5cm et on l'abandonne sans vitesse initiale.

**1.** . Faire le bilan des forces s'exerçant sur le solide et montrer que le système {ressort+solide+terre} est conservatif.(0.75pt)

**2.** .Pour une position x quelconque donner l'expression de l'énergie mécanique du système en fonction K, m, x et de la vitesse V du solide. (0.75pt)

**3.** Donner cette expression en fonction de K et $x_o$.Déduire l'expression de Ven fonction de K,m, et x.

**4.** Montrer que l'énergie potentielle élastique du ressort peut s'écrire sous la forme : $E_{pe} = aV^2 + b$. (0,5pt)

**5.** L'expérience montre que $E_{pe} = - 0,1 V^2 + 2,5.10^{-2}$. Déduire les valeurs de m et de K. (0,75pt)

**6.** Calculer la vitesse du solide lors du passage par sa position d'équilibre.(0.75pt)

""", r"""
**1.** Le solide S est soumis à chaque instant à :
- son poids $\vec{P}$, vertical, dirigé vers le bas ;
- la réaction $\vec{R}$ du plan, perpendiculaire à ce plan puisque les frottements sont négligeables ;
- la tension $\vec{T}$ du ressort, horizontale et dirigée dans le sens contraire de la déformation du ressort.

Pour le système {solide + ressort + Terre}, les forces $\vec{P}$ et $\vec{T}$ sont des forces intérieures conservatives et $\vec{R}$ est une force extérieure dont le travail est nul, car elle est toujours perpendiculaire au déplacement.

La variation de l'énergie mécanique donne : $\Delta E_m = \sum W(\vec{F}_{ext}) + \sum W(\vec{F}_{int\,non\,cons}) = W(\vec{R}) = 0$. L'énergie mécanique du système est constante : ce système est conservatif.

**2.** $E_m = E_c + E_{pp} + E_{pe}$, or $E_{pp} = 0$ (mouvement horizontal), $E_c = \dfrac{1}{2}mV^2$ et $E_{pe} = \dfrac{1}{2}Kx^2$, soit $E_m = \dfrac{1}{2}mV^2 + \dfrac{1}{2}Kx^2$ (1).

**3.** L'énergie mécanique est constante : lorsque $x = x_0$, la vitesse est nulle et $E_m = E_{pe}$, soit $E_m = \dfrac{1}{2}Kx_0^2$ (2).

En égalisant (1) et (2) : $\dfrac{1}{2}mV^2 + \dfrac{1}{2}Kx^2 = \dfrac{1}{2}Kx_0^2 \Rightarrow V^2 = \dfrac{K}{m}(x_0^2 - x^2)$, soit $V = \pm\sqrt{\dfrac{K}{m}(x_0^2 - x^2)}$.

**4.** $E_{pe} = E_m - E_c = \dfrac{1}{2}Kx_0^2 - \dfrac{1}{2}mV^2$, soit $E_{pe} = aV^2 + b$ avec $a = -\dfrac{m}{2}$ et $b = \dfrac{Kx_0^2}{2}$.

**5.** Par identification : $-0{,}1V^2 + 2{,}5 \times 10^{-2} = -\dfrac{1}{2}mV^2 + \dfrac{1}{2}Kx_0^2$, on obtient :
- $\dfrac{m}{2} = 0{,}1 \Rightarrow m = 0{,}2\ \text{kg}$ ;
- $\dfrac{Kx_0^2}{2} = 2{,}5 \times 10^{-2} \Rightarrow K = \dfrac{2 \times 2{,}5 \times 10^{-2}}{x_0^2} = \dfrac{5 \times 10^{-2}}{25 \times 10^{-4}} = 20\ \text{N/m}$.

**6.** Au passage par la position d'équilibre, $x = 0$ et $E_{pe} = 0$, soit $-0{,}1V_0^2 + 2{,}5 \times 10^{-2} = 0 \Rightarrow V_0^2 = \dfrac{2{,}5 \times 10^{-2}}{0{,}1} \Leftrightarrow V_0 = 0{,}5\ \text{m/s}$.
""", OSC, "fichier", chapitres=[CH], note="Le fichier numérote 1.1 à 2.3 les réponses aux questions 1 à 6 de l'énoncé ; la numérotation de l'énoncé est suivie. Le schéma des forces est décrit en mots.")

_add("bac-c-2007-sc-pc-ex4", r"""
**Exercice 4**

Une tige MN se déplace sans frottement, sur deux rails $P_1$ et $P_2$ rectilignes, horizontaux et parallèles, à la vitesse constante $\vec{V}$. La distance séparant les rails est ℓ et la tige MN est perpendiculaire aux rails (voir figure).

On exerce une force $\vec{F} = F\vec{i}$ sur la tige. Le circuit formé des rails, de la tige et de la résistance R est placé dans un champ magnétique uniforme vertical $\vec{B}$ d'intensité B = 0,4T.

*Figure : rails P1 et P2, résistance R, tige MN, champ $\vec{B}$, vecteur $\vec{i}$, axe x*

**1.** Expliquer pourquoi il apparaît un courant induit dans le circuit. (0.75pt)

**2.** Quel est le sens du courant induit circulant dans la tige ? (0,75pt)

Le circuit est orienté dans le sens du courant induit, montrer que le flux du champ magnétique à travers la surface délimitée par le circuit s'écrit sous la forme : $Φ = Φ_0 + at$ où a est une constante que l'on déterminera. (1pt)

**3.** En déduire la f.e.m induite e et l'intensité du courant (On néglige la résistance des rails et de la tige devant R).

**4.** Analyser les forces qui s'exercent sur la tige et en déduire l'intensité F de la force.

On donne R = 2Ω; V = 2m/s; l = 12cm.

""", r"""
**1.** Le déplacement de la tige fait varier la surface du circuit, ce qui entraîne une variation du flux magnétique : il apparaît une f.é.m induite, qui fait circuler un courant induit parce que le circuit est fermé.

**2.** D'après la loi de Lenz, le courant induit circule dans la tige de M vers N.

Expression du flux : le circuit étant orienté dans le sens du courant induit, la normale au circuit est opposée à $\vec{B}$ ($\theta = \pi$) ; avec $x = Vt$ :
$$\Phi = (S_0 + x\ell)B\cos\theta = -S_0B - V\ell Bt$$
Par identification avec $\Phi = \Phi_0 + at$ : $\Phi_0 = -S_0B$ et $a = -V\ell B = -0{,}4 \times 2 \times 0{,}12 = -0{,}096\ \text{Wb/s}$.

**3.** $e = -\dfrac{d\Phi}{dt} = V\ell B = 0{,}096\ \text{V}$ et $i = \dfrac{e}{R} = \dfrac{0{,}096}{2} = 0{,}048\ \text{A}$.

**4.** Les forces qui s'exercent sur la tige sont : le poids $\vec{P}$ de la tige, la réaction $\vec{R}$ des rails, la force motrice $\vec{F}$ qui déplace la tige et la force électromagnétique $\vec{F_i}$ due au courant induit (opposée au déplacement, d'après la loi de Lenz).

La vitesse étant constante : $\sum \vec{F} = \vec{0} \Leftrightarrow \vec{P} + \vec{F} + \vec{R} + \vec{F_i} = \vec{0}$.

Par projection sur l'axe Ox : $F - F_i = 0 \Rightarrow F = F_i = i\ell B = 0{,}048 \times 0{,}12 \times 0{,}4 \approx 2{,}3 \times 10^{-3}\ \text{N}$.
""", IND, "fichier", chapitres=[LAP], note="Le fichier écrit a = -0,4 × 2 × 0,12 = -0,96 ; le produit vaut -0,096 Wb/s (sa f.é.m e = 0,096 V est juste). Il parle du « circuit de la bobine » pour le circuit des rails. Il numérote 3, 4, 5 les réponses aux questions 2 (fin), 3 et 4 de l'énoncé. Le schéma est décrit en mots.")

_add("bac-c-2007-sc-pc-ex5", r"""
**Exercice 5**

**1.** Une Source S émettant une radiation monochromatique éclaire deux fentes $S_1$ et $S_2$ parallèles distantes de 3mm. On observe les interférences sur un écran E situé à 3m du plan des deux fentes.

*Figure : fentes S1 et S2 distantes de 3mm, écran E à 3m, point O*

**1.1.** Quelle est l'interfrange i si le milieu de la troisième frange brillante est située au dessus de la frange centrale se trouve à la distance d =3,6mm du milieu de la troisième frange brillante située en dessous.

**1.2.** En déduire la longueur d'onde de la radiation émise par la source S.

**2.** La source S émet à présent deux radiations de longueurs d'onde respectives $λ_1 = 0,48μm$ et $λ_2 = 0,54μm$

**2.1.** Qu'observe-t-on sur l'écran E ?

**2.2.** A quelle distance de la frange centrale observe-t-on la première coïncidence entre franges brillantes?

**3.** La source S émet de la lumière blanche.

**3.1.** Qu'observe-t-on sur l'écran E?

**3.2.** On place la fente d'un spectroscope dans le plan de l'écran E et parallèlement à la frange centrale et à 4mm de celle-ci.

Quel est le nombre des franges brillantes observées en ce point et leurs longueurs d'ondes?

On rappelle que les limites du spectre visible sont [0,4μm ; 0,8μm],(1pt)

""", r"""
**1.1.** La distance entre le milieu de la troisième frange brillante d'un côté et le milieu de la troisième frange brillante de l'autre côté représente six interfranges : $d = 6i \Rightarrow i = \dfrac{d}{6} = \dfrac{3{,}6 \times 10^{-3}}{6} = 0{,}6\ \text{mm}$.

**1.2.** $i = \dfrac{\lambda D}{a} \Rightarrow \lambda = \dfrac{ia}{D} = \dfrac{0{,}6 \times 10^{-3} \times 3 \times 10^{-3}}{3} = 0{,}6 \times 10^{-6}\ \text{m}$.

**2.1.** On observe deux systèmes de franges qui se superposent et dont les franges centrales coïncident ; de part et d'autre de la frange centrale O, d'autres coïncidences peuvent être observées.

**2.2.** Il y a coïncidence entre franges brillantes si et seulement si $x_1 = x_2 \Leftrightarrow \dfrac{k_1\lambda_1D}{a} = \dfrac{k_2\lambda_2D}{a} \Leftrightarrow k_1\lambda_1 = k_2\lambda_2 \Rightarrow \dfrac{k_1}{k_2} = \dfrac{\lambda_2}{\lambda_1} = \dfrac{0{,}54}{0{,}48} = \dfrac{9}{8}$.

La première coïncidence a lieu entre la 9e frange brillante de $\lambda_1$ et la 8e frange brillante de $\lambda_2$, à la distance :
$$x_1 = \frac{k_1\lambda_1D}{a} = \frac{9 \times 0{,}48 \times 10^{-6} \times 3}{3 \times 10^{-3}} = 4{,}32 \times 10^{-3}\ \text{m}$$

**3.1.** On observe une frange centrale blanche, bordée de franges irisées ; plus loin de part et d'autre, l'écran paraît uniformément éclairé d'un blanc dit « blanc d'ordre supérieur ».

**3.2.** Au point M défini par $x = 4\ \text{mm}$, les franges brillantes sont caractérisées par :
$$x = \frac{k\lambda D}{a} \Rightarrow \lambda = \frac{ax}{kD} = \frac{3 \times 10^{-3} \times 4 \times 10^{-3}}{3k} = \frac{4 \times 10^{-6}}{k}$$
D'après les limites du spectre : $0{,}4 \times 10^{-6} \leq \dfrac{4 \times 10^{-6}}{k} \leq 0{,}8 \times 10^{-6} \Leftrightarrow 5 \leq k \leq 10$, soit $k \in \{5, 6, 7, 8, 9, 10\}$.

On observe 6 franges brillantes au point M, de longueurs d'onde :
- $k = 5$ : $\lambda_1 = 0{,}8\ \mu\text{m}$ ;
- $k = 6$ : $\lambda_2 \approx 0{,}67\ \mu\text{m}$ ;
- $k = 7$ : $\lambda_3 \approx 0{,}57\ \mu\text{m}$ ;
- $k = 8$ : $\lambda_4 = 0{,}5\ \mu\text{m}$ ;
- $k = 9$ : $\lambda_5 \approx 0{,}44\ \mu\text{m}$ ;
- $k = 10$ : $\lambda_6 = 0{,}4\ \mu\text{m}$.
""", OPT, "fichier", note="Le fichier décrit la frange centrale comme « très blanche » et le reste de l'écran comme « blanc sale » ; la frange centrale blanche est bordée de franges irisées avant le blanc d'ordre supérieur (précision BacUp).")

CHECKS = {
    "bac-d-2007-sn-pc-ex1": [
        "close(Rational(42, 14), 3) and close(14*3 + 18, 60) and close(Rational(2, 3)*Rational(3, 4), Rational(1, 2))",
    ],
    "bac-d-2007-sn-pc-ex2": [
        "abs(N(10**(-Rational(39, 10))) - Rational(126, 100)*10**-4) < 10**-6 and abs(N(10**-3 - Rational(126, 100)*10**-4) - Rational(874, 100)*10**-4) < 10**-6",
        "abs(N((Rational(126, 100)*10**-4)**2/(Rational(874, 100)*10**-4)) - Rational(18, 10)*10**-5) < 3*10**-7 and abs(N(-log((Rational(126, 100)*10**-4)**2/(Rational(874, 100)*10**-4), 10)) - Rational(47, 10)) < 0.05",
        "close(Rational(45, 10)*14/Rational(14, 10), 45) and close(Rational(45 - 17, 14), 2)",
    ],
    "bac-d-2007-sn-pc-ex3": [
        "close(4*Rational(314, 100)**2*Rational(1, 10)/Rational(314, 1000)**2, 40) and close(sqrt(40/Rational(1, 10)), 20)",
        "close(Rational(1, 2)*40*(3*Rational(1, 100))**2, 18*10**-3) and close(2*Rational(25, 100)/Rational(1, 10), 5) and close(2*Rational(5, 10)/Rational(1, 10), 10)",
    ],
    "bac-d-2007-sn-pc-ex4": [
        "close(Rational(1, 2)*Rational(1, 10)*Rational(8, 10), 4*10**-2) and close(4*10**-2/(10*10**-3), 4)",
        "abs(N(asin(Rational(4, 10))*180/pi) - Rational(236, 10)) < 0.05",
        "close(Rational(8, 10)*Rational(1, 10)*6, Rational(48, 100)) and close(Rational(48, 100)/3, Rational(16, 100)) and close(Rational(16, 100)*Rational(1, 10)*Rational(8, 10), Rational(128, 10000))",
    ],
    "bac-d-2007-sc-pc-ex1": [
        "abs(N(10**(-Rational(4, 10))) - Rational(4, 10)) < 0.005 and close(Rational(2, 10)*40*Rational(4, 10), Rational(32, 10))",
        "close(Rational(1, 10)*60/Rational(4, 10), 15) and close(Rational(1, 10)*8/10, 8*10**-2) and close(Rational(4, 10)/(Rational(25, 10)*10**-14), Rational(16, 10)*10**13)",
    ],
    "bac-d-2007-sc-pc-ex2": [
        "close(Rational(72, 10)/18, Rational(4, 10)) and close(Rational(408, 10)/102, Rational(4, 10)) and close(Rational(2448, 100)/102, Rational(24, 100))",
        "close(Rational(16, 100)**2/Rational(24, 100)**2, Rational(4, 9)) and close(Rational(16, 100)/Rational(4, 10), Rational(4, 10))",
    ],
    "bac-d-2007-sc-pc-ex3": [
        "abs(N(500*100*10**-4*4*pi*10**-7*2000*10/(10*5)) - Rational(251, 100)*10**-3) < 10**-5 and abs(N(Rational(251, 100)*10**-3*5) - Rational(126, 10)*10**-3) < 10**-4",
        "close(2*10**-3/(40*10**-3), 5*10**-2) and close(-2*10**-1*40*10**-3 + 10**-2, 2*10**-3)",
        "abs(N(500*100*10**-4*4*pi*10**-7*2000) - Rational(1256, 100)*10**-3) < 10**-5 and abs(N(Rational(1256, 100)*10**-3*5*10**-2) - Rational(628, 100)*10**-4) < 10**-6",
    ],
    "bac-d-2007-sc-pc-ex4": [
        "close(Rational(36, 10)/6, Rational(6, 10)) and close(Rational(6, 10)*10**-3*3*10**-3/3, Rational(6, 10)*10**-6) and close(Rational(54, 100)/Rational(48, 100), Rational(9, 8))",
        "close(9*Rational(48, 100)*10**-6*3/(3*10**-3), Rational(432, 100)*10**-3) and close(3*10**-3*4*10**-3/3, 4*10**-6)",
    ],
    "bac-c-2007-sn-pc-ex1": [
        "close((60 - 18)/14, 3) and close(Rational(75, 100)*Rational(2, 3), Rational(1, 2)) and close(Rational(75, 100) - Rational(1, 2), Rational(1, 4))",
    ],
    "bac-c-2007-sn-pc-ex2": [
        "close(-log(Rational(1, 10), 10), 1) and close(9/Rational(15, 100), 60) and close((60 - 18)/14, 3)",
    ],
    "bac-c-2007-sn-pc-ex3": [
        "abs(N(5*Rational(2, 10)*10*1/(2*Rational(15, 10))) - Rational(333, 100)) < 0.005 and close(Rational(2, 3) - 2*Rational(7, 3)*Rational(15, 10)/(3*1*Rational(2, 10)*10), -Rational(1, 2))",
        "close(2*Rational(7, 3)*Rational(15, 10)/Rational(2, 10) - 2*10*1*(1 + Rational(1, 2)), 5) and abs(N(sqrt(5)) - Rational(22, 10)) < 0.05",
        "close(10/(2*5*Rational(1, 4)), 4) and abs(N(tan(pi/3)) - Rational(173, 100)) < 0.005 and close(1*(1 + Rational(1, 2)), Rational(3, 2)) and close((sqrt(3) + sqrt(3 + 24))/8, sqrt(3)/2)",
    ],
    "bac-c-2007-sn-pc-ex4": [
        "abs(N(sqrt(2*Rational(16, 10)*10**-19*300/(Rational(91, 10)*10**-31))) - Rational(103, 10)*10**6) < 10**5",
        "abs(N(50/(4*Rational(4, 100)*300)) - Rational(104, 100)) < 0.005 and abs(N(atan(50*Rational(1, 10)/(2*Rational(4, 100)*300))*180/pi) - Rational(118, 10)) < 0.05",
        "abs(N(1/(Rational(15, 10)*10**-4)*sqrt(2*Rational(91, 10)*10**-31*300/(Rational(16, 10)*10**-19))) - Rational(39, 100)) < 0.005 and abs(N(asin(Rational(6, 100)/Rational(39, 100))*180/pi) - 9) < 0.2",
        "abs(N(4/Rational(6, 100)*sqrt(2*Rational(91, 10)*10**-31*300/(Rational(16, 10)*10**-19))) - Rational(39, 10)*10**-3) < 5*10**-5",
    ],
    "bac-c-2007-sn-pc-ex5": [
        "close(3/Rational(15, 100), 20) and close(1/125, 8*10**-3) and close(2*125*Rational(18, 10)*10**-3, Rational(45, 100))",
        "abs(N(20*tan(Rational(45, 100)*pi)/(2*pi*125)) - Rational(16, 100)) < 0.002 and abs(N(1/(4*pi**2*125**2*20*tan(Rational(45, 100)*pi)/(2*pi*125))) - 10**-5) < 2*10**-7",
        "abs(N(1/(10**-5*100*pi)) - 318) < 0.5 and abs(N(sqrt(20**2 + (50 - 1/(10**-5*100*pi))**2)) - 269) < 0.5 and abs(N(atan((50 - 1/(10**-5*100*pi))/20)*180/pi) + 85) < 1",
    ],
    "bac-c-2007-sc-pc-ex1": [
        "abs(N(10**Rational(-136, 10)) - Rational(25, 10)*10**-14) < 10**-15 and abs(N(10**Rational(-4, 10)) - Rational(4, 10)) < 0.005 and close(Rational(2, 10)*40*Rational(4, 10), Rational(32, 10)) and close(Rational(1, 10)*60/Rational(4, 10), 15) and close(60 - 15, 45)",
        "close(Rational(1, 10)*8/10, 8*Rational(1, 100)) and close(Rational(1, 10)*10/10, Rational(1, 10))",
    ],
    "bac-c-2007-sc-pc-ex3": [
        "close(2*Rational(1, 10), Rational(2, 10)) and close(2*Rational(25, 1000)/Rational(5, 100)**2, 20) and close(sqrt(Rational(25, 1000)/Rational(1, 10)), Rational(1, 2))",
    ],
    "bac-c-2007-sc-pc-ex4": [
        "close(Rational(4, 10)*2*Rational(12, 100), Rational(96, 1000)) and close(Rational(96, 1000)/2, Rational(48, 1000)) and abs(N(Rational(48, 1000)*Rational(12, 100)*Rational(4, 10)) - Rational(23, 10)*10**-3) < 10**-4",
    ],
    "bac-c-2007-sc-pc-ex5": [
        "close(Rational(36, 10)/6, Rational(6, 10)) and close(Rational(6, 10)*10**-3*3*10**-3/3, Rational(6, 10)*10**-6) and close(Rational(54, 100)/Rational(48, 100), Rational(9, 8)) and close(9*Rational(48, 100)*10**-6*3/(3*10**-3), Rational(432, 100)*10**-3)",
        "close(3*10**-3*4*10**-3/3, 4*10**-6) and close(4/Rational(8, 10), 5) and close(4/Rational(4, 10), 10) and abs(N(Rational(4, 6)) - Rational(67, 100)) < 0.005 and abs(N(Rational(4, 7)) - Rational(57, 100)) < 0.005 and abs(N(Rational(4, 9)) - Rational(44, 100)) < 0.005",
    ],
}
