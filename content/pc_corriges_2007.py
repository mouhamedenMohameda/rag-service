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

from pc_chapitres import AB, CIN, IND, LAP, OND, ORG, OSC  # noqa: E402,F401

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
}
