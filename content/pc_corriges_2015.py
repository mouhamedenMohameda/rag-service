"""Physique-chimie — corrigés des épreuves de 2015 dont l'énoncé est vérifié
dans content/pc_sujets (le corrigé remplace alors le renvoi « tombé au bac »).

Énoncés : repris tels quels de content/pc_sujets/PC_<série>_2015_<session>.md
(vérifiés contre le PDF du sujet).

Corrigés, selon le fichier PC_<série>_2015_<session>_corrige.pdf servi par le site :
- fichier sans restriction d'usage : corrigé transcrit (``source="fichier"``) ;
  une partie absente est rédigée et marquée « *Complément BacUp (non officiel).* » ;
- fichier dont l'auteur interdit la modification ou l'usage commercial, ou pas de
  fichier : corrigé rédigé par BacUp selon les habitudes des correcteurs
  mauritaniens (``source="bacup"``, marqué « *Corrigé BacUp (non officiel).* ») ;
  le fichier ne sert qu'à vérifier les résultats, ses écarts vont dans ``note``.
Chaque application numérique est refaite dans CHECKS (fin de fichier).

Chargement (après simulation) :
    python scripts/load_enonces.py pc_corriges_2015 --apply
    python scripts/load_corrections.py pc_corriges_2015 --apply
"""

from pc_chapitres import AB, CIN, IND, LAP, MCU, OND, ORG  # noqa: E402,F401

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


# ═══════════════════════════════ D 2015 — session normale ═════════════════════
# Le fichier PC_D_2015_sn_corrige.pdf servi par le site ne corrige pas cette
# épreuve (ses exercices portent sur d'autres sujets) → corrigés BacUp.

_add("bac-d-2015-sn-pc-ex1", r"""
**Exercice 1 (5pt)**

**1.** On considère une solution d'acide propanoïque de concentration molaire $C=10^{-2}mol/L$ et de pH égal à 3,45.

**1.1.** Calculer les molarités des espèces chimiques présentes en solution. Déterminer le pKa du couple acide propanoïque/ion propanoate.

**1.2.** Calculer le coefficient d'ionisation α de l'acide propanoïque. Conclure.

**1.3.** On dispose de 10mL de la solution précédente. On la dilue à un litre. Le pH prend la valeur 4,45. Calculer la nouvelle valeur α' du coefficient d'ionisation.

**1.4.** On considère une solution d'acide propanoïque de concentration molaire $C''=10^{-6}mol/L$ et de pH égal à 6. Calculer la nouvelle valeur α'' du coefficient d'ionisation. Que dire du comportement de l'acide propanoïque très dilué.

**2.** En présence du chlorure de thionyle $SOCl_2$, on peut transformer l'acide propanoïque A en chlorure d'acyle B. L'action de B sur une amine E de formule brute $C_2H_7N$ donne naissance à un amide C.

**2.1.** Ecrire à l'aide des formules semi développées l'équation de la réaction qui donne B. Préciser le nom de B.

**2.2.** Donner toutes les formules semi-développées des amines de formule brute $C_2H_7N$. Préciser leurs classes.

**2.3.** Sachant que l'amine E est une amine secondaire, donner la formules semi- développée de l'amide C et son nom.

**3.** Le composé A a été obtenu par l'oxydation ménagée en deux étapes d'un composé D.

**3.1.** Quelle est la formule semi-développée et le nom de D.

**3.2.** Ecrire les demi-équations et l'équation bilan de la deuxième étape d'oxydation si l'oxydant est le dichromate de potassium $(2K^+ + Cr_2O_7^{2-})$ en milieu acide.
""", r"""
**1.1.** Espèces présentes : $H_3O^+$, $OH^-$, $C_2H_5COO^-$, $C_2H_5COOH$ (et l'eau).
- $[H_3O^+] = 10^{-pH} = 10^{-3{,}45} = 3{,}55 \times 10^{-4}\ \text{mol/L}$ ; $[OH^-] = \dfrac{K_e}{[H_3O^+]} = 2{,}8 \times 10^{-11}\ \text{mol/L}$.
- Électroneutralité : $[C_2H_5COO^-] + [OH^-] = [H_3O^+]$ ; $[OH^-]$ est négligeable, d'où $[C_2H_5COO^-] = 3{,}55 \times 10^{-4}\ \text{mol/L}$.
- Conservation de la matière : $[C_2H_5COOH] = C - [C_2H_5COO^-] = 9{,}65 \times 10^{-3}\ \text{mol/L}$.
$$pK_a = pH - \log\frac{[C_2H_5COO^-]}{[C_2H_5COOH]} = 3{,}45 - \log\frac{3{,}55 \times 10^{-4}}{9{,}65 \times 10^{-3}} = 4{,}88$$

**1.2.** $\alpha = \dfrac{[C_2H_5COO^-]}{C} = \dfrac{3{,}55 \times 10^{-4}}{10^{-2}} = 3{,}55 \times 10^{-2}$, soit $3{,}55\ \%$ : l'acide propanoïque est faiblement ionisé, c'est un acide faible.

**1.3.** Après dilution, $C' = \dfrac{C \times 10}{1000} = 10^{-4}\ \text{mol/L}$ et $[C_2H_5COO^-] \approx [H_3O^+] = 10^{-4{,}45} = 3{,}55 \times 10^{-5}\ \text{mol/L}$ :
$$\alpha' = \frac{3{,}55 \times 10^{-5}}{10^{-4}} = 0{,}355 = 35{,}5\ \%$$
La dilution augmente l'ionisation de l'acide faible.

**1.4.** $[H_3O^+] = 10^{-6}\ \text{mol/L} = C''$, d'où $\alpha'' = \dfrac{[H_3O^+]}{C''} \approx 1$ : l'acide propanoïque très dilué est pratiquement totalement ionisé ; il se comporte comme un acide fort.

**2.1.** $CH_3-CH_2-COOH + SOCl_2 \rightarrow CH_3-CH_2-COCl + SO_2 + HCl$ ; B est le chlorure de propanoyle.

**2.2.** Amines de formule brute $C_2H_7N$ :
- $CH_3-CH_2-NH_2$ : éthanamine, amine primaire ;
- $CH_3-NH-CH_3$ : N-méthylméthanamine, amine secondaire.

**2.3.** E est la N-méthylméthanamine :
$$CH_3-CH_2-COCl + 2\,CH_3-NH-CH_3 \rightarrow CH_3-CH_2-CO-N(CH_3)_2 + (CH_3)_2NH_2^+ + Cl^-$$
C : $CH_3-CH_2-CO-N(CH_3)-CH_3$, le N,N-diméthylpropanamide.

**3.1.** L'oxydation ménagée en deux étapes (alcool → aldéhyde → acide) donnant l'acide propanoïque part d'un alcool primaire : D est le propan-1-ol $CH_3-CH_2-CH_2-OH$ (la première étape donne le propanal $CH_3-CH_2-CHO$).

**3.2.** Deuxième étape (oxydation du propanal) :
$$CH_3-CH_2-CHO + H_2O \rightarrow CH_3-CH_2-COOH + 2H^+ + 2e^- \quad (\times 3)$$
$$Cr_2O_7^{2-} + 14H^+ + 6e^- \rightarrow 2Cr^{3+} + 7H_2O$$
$$3\,CH_3-CH_2-CHO + Cr_2O_7^{2-} + 8H^+ \rightarrow 3\,CH_3-CH_2-COOH + 2Cr^{3+} + 4H_2O$$
""", AB, "bacup", chapitres=[ORG], note="Aucun fichier corrigé de cette épreuve sur le site.")

_add("bac-d-2015-sn-pc-ex2", r"""
**Exercice 2 (4pt)**

**1.** On mélange 0,5mol de pentan-1-ol $C_5H_{12}O$ et 0,5mol d'acide méthanoïque $H_2CO_2$ dans un ballon. Le mélange est maintenu à température constante.

**1.1.** En utilisant les formules semi-développées, écrire l'équation de la réaction qui se produit dans le ballon. Donner le nom de l'ester formé.

**1.2.** On prélève un volume $V_0=2cm^3$ du mélange toutes les 5 minutes, et après refroidissement, on dose l'acide restant avec une solution de soude de concentration $C_B$ = 1mol/L en présence de phénolphtaléine.

**1.2.1.** Quel est le but du refroidissement ?

**1.2.2.** Ecrire l'équation bilan de la réaction au cours du dosage.

**1.2.3.** Donner l'expression littérale de la quantité de matière d'acide restant $n_A$ dans le volume $V_0$ de prélèvement à l'instant t en fonction du volume $V_B$ de base versé à l'équivalence et de la concentration $C_B$ de la soude.

**1.3.** Calculer la quantité de matière d'acide $n_0$ contenue dans le volume $V_0=2cm^3$ du mélange à l'instant t=0, départ de la réaction d'estérification. En déduire l'expression littérale de la quantité de matière d'ester formé $n_E$ dans le volume $V_0=2cm^3$ de mélange, à l'instant t, en fonction de $n_0$, $C_B$ et $V_B$.

Masse volumique du pentan-1-ol ρ = 0,8g/cm³.

Masse volumique de l'acide méthanoïque ρ' = 1,2g/cm³

**2.** Les dosages successifs ont permis le tracé de la courbe ci-contre représentant en moles la quantité de matière d'ester formé $n_E$ en fonction du temps t.

*Figure : courbe $n_E$(mol) en fonction de t(min), de 0 à 50 min, graduations $5.10^{-3}$ et $10.10^{-3}$ mol*

*D'après la courbe :* $n_E$ (mol) en fonction de $t$ (min) ; la courbe croît depuis l'origine et s'infléchit vers $9 \times 10^{-3}\ \text{mol}$ ; on lit environ $4 \times 10^{-3}\ \text{mol}$ à $10\ \text{min}$, $5{,}9 \times 10^{-3}\ \text{mol}$ à $20\ \text{min}$, $7{,}3 \times 10^{-3}\ \text{mol}$ à $30\ \text{min}$ et $8{,}3 \times 10^{-3}\ \text{mol}$ à $40\ \text{min}$ (lecture approchée).

**2.1.** Définir la vitesse instantanée de formation de l'ester et déterminer sa valeur à l'instant t =30min.

**2.2.** calculer la vitesse moyenne de formation de l'ester entre les instants $t_1$=10min et $t_2$=30min.
""", r"""
**1.1.** $H-COOH + CH_3-(CH_2)_4-OH \rightleftharpoons H-COO-(CH_2)_4-CH_3 + H_2O$ ; l'ester formé est le méthanoate de pentyle.

**1.2.1.** Le refroidissement bloque la réaction d'estérification (blocage cinétique) : la quantité d'acide ne varie plus pendant le dosage.

**1.2.2.** $HCOOH + OH^- \rightarrow HCOO^- + H_2O$

**1.2.3.** À l'équivalence : $n_A = C_BV_B$.

**1.3.** Volume du mélange : $V = \dfrac{0{,}5 \times 88}{0{,}8} + \dfrac{0{,}5 \times 46}{1{,}2} \approx 55 + 19{,}17 \approx 74{,}2\ \text{cm}^3$.

Quantité d'acide dans $V_0 = 2\ \text{cm}^3$ à $t = 0$ :
$$n_0 = 0{,}5 \times \frac{2}{74{,}2} = 1{,}35 \times 10^{-2}\ \text{mol}$$
Chaque mole d'ester formée consomme une mole d'acide : $n_E = n_0 - n_A = n_0 - C_BV_B$.

**2.1.** La vitesse instantanée de formation de l'ester est $v = \dfrac{dn_E}{dt}$ ; c'est le coefficient directeur de la tangente à la courbe à l'instant considéré. À $t = 30\ \text{min}$, la tangente donne $v \approx 1{,}2 \times 10^{-4}\ \text{mol/min}$ (lecture graphique).

**2.2.** $v_m = \dfrac{n_E(30) - n_E(10)}{30 - 10} = \dfrac{(7{,}3 - 4{,}0) \times 10^{-3}}{20} \approx 1{,}65 \times 10^{-4}\ \text{mol/min}$
""", ORG, "bacup", chapitres=[CIN], note="Aucun fichier corrigé de cette épreuve sur le site ; vitesses issues de lectures approchées de la courbe.")

_add("bac-d-2015-sn-pc-ex3", r"""
**Exercice 3 (5pt)**

On néglige le poids de la particule devant les forces électrique ou magnétique.

**1.** Une particule de masse m et de charge q positive est lancée dans le vide à la vitesse $\vec{V_0}$ dans un plan P carré de coté a=10cm où règne un champ magnétique uniforme $\vec{B}$ perpendiculaire à $\vec{V_0}$ (voir fig1).

*Figure : fig1, carré ABCD de champ $\vec{B}$, point d'entrée O sur le côté AD*

**1.1.** Faire un schéma sur lequel il faut représenter la force $\vec{F}$.

**1.2.** Montrer que le mouvement de la particule est uniforme et circulaire puis représenter sur la figure précédente la trajectoire.

**1.3.** Donner l'expression de la période T de rotation ainsi que celle de la fréquence N en fonction de $\dfrac{q}{m}$ et B. calculer T, si B=1T et $\dfrac{q}{m}=10^8$C/Kg.

**2.** On applique simultanément au champ magnétique $\vec{B}$ de la première question un champ électrique $\vec{E}$.

**2.1.** Indiquer sur une figure comment doit être dirigé $\vec{E}$ si l'on veut que le mouvement de la particule de charge q > 0 soit rectiligne uniforme.

**2.2.** Calculer E. On donne $V_0 = 5.10^7$m/s.

**2.3.** On supprime $\vec{B}$, la particule se déplace alors dans le champ électrique $\vec{E}$ précédent (voir fig2).

*Figure : fig2, carré ABCD de champ $\vec{E}$, point d'entrée O*

*D'après la figure 2 :* le point O est au milieu du côté AD, l'axe $Ox$ est parallèle à AB, dirigé vers le côté BC, et l'axe $Oy$ est dirigé vers le côté DC.

**2.3.1.** Trouver l'expression de l'équation de la trajectoire de la particule dans ce champ. Conclure.

**2.3.2.** Sachant que la particule sorte entre B et C, calculer la déviation angulaire α de la particule dans le champ électrique.
""", r"""
**1.1.** La force magnétique (de Lorentz) $\vec{F} = q\vec{V} \wedge \vec{B}$ est perpendiculaire à $\vec{V}$ et à $\vec{B}$, donc contenue dans le plan P ; au point O elle est perpendiculaire à $\vec{V}_0$ (son sens est donné par la règle de la main droite, $q > 0$).

**1.2.** Le poids est négligé : $\vec{F} = m\vec{a} \Rightarrow \vec{a} = \dfrac{q}{m}\vec{V} \wedge \vec{B}$.
- $\vec{a} \perp \vec{V}$ : $a_t = \dfrac{dV}{dt} = 0 \Rightarrow V = V_0 = cste$ : le mouvement est uniforme.
- Suivant la normale : $a_n = \dfrac{V_0^2}{r} = \dfrac{qV_0B}{m} \Rightarrow r = \dfrac{mV_0}{qB} = cste$ : le mouvement est circulaire.

Le mouvement est circulaire uniforme ; la trajectoire est un arc de cercle tangent à $\vec{V}_0$ en O, incurvé du côté de $\vec{F}$.

**1.3.** $T = \dfrac{2\pi r}{V_0} = \dfrac{2\pi m}{qB}$ et $N = \dfrac{1}{T} = \dfrac{qB}{2\pi m}$.
$$T = \frac{2\pi}{10^8 \times 1} = 6{,}28 \times 10^{-8}\ \text{s} \qquad N = 1{,}59 \times 10^7\ \text{Hz}$$

**2.1.** Le mouvement est rectiligne uniforme si $q\vec{E} + q\vec{V}_0 \wedge \vec{B} = \vec{0}$ : $\vec{E}$ est perpendiculaire à $\vec{V}_0$, dans le plan P, de sens opposé à la force magnétique (pour $q > 0$).

**2.2.** $qE = qV_0B \Rightarrow E = V_0B = 5 \times 10^7 \times 1 = 5 \times 10^7\ \text{V/m}$.

**2.3.1.** Dans le repère de la figure 2, $\vec{a} = \dfrac{q\vec{E}}{m}$ est dirigée suivant $Oy$ :
- suivant $Ox$ : $a_x = 0$, $x = V_0t$ ;
- suivant $Oy$ : $a_y = \dfrac{qE}{m}$, $y = \dfrac{qE}{2m}t^2$.

D'où $y = \dfrac{qE}{2mV_0^2}x^2 = \dfrac{10^8 \times 5 \times 10^7}{2 \times 25 \times 10^{14}}x^2 = x^2$ (en m). La trajectoire est un arc de parabole.

**2.3.2.** La particule sort entre B et C, en $x = a = 0{,}1\ \text{m}$ (avec $y = a^2 = 10^{-2}\ \text{m}$) :
$$\tan\alpha = \left(\frac{dy}{dx}\right)_{x=a} = 2a = 0{,}2 \Rightarrow \alpha = 11{,}3°$$
""", MCU, "bacup", chapitres=[LAP], note="Aucun fichier corrigé de cette épreuve sur le site.")

_add("bac-d-2015-sn-pc-ex4", r"""
**Exercice 4 (6pt)**

**1.** Un solénoïde S de longueur l = 0,5m ; de diamètre d et comportant N =5000 spires est parcouru par un courant d'intensité $I= 8.10^{-2}$A.

Donner les caractéristiques du vecteur-champ magnétique $\vec{B}$ du solénoïde S.

On donne: $µ_0 = 4π.10^{-7}$S.I

*Figure : fig1, solénoïde parcouru par le courant I*

**2.** A l'intérieur du solénoïde S, est placée une petite bobine S' de diamètre d' comportant N' spires. Les deux bobines ont le même axe horizontal $xx'$.

Tenant compte de l'orientation choisie sur la figure 2, calculer la valeur du flux du champ magnétique $\vec{B}$ à travers la bobine S'. A.N: N'=400; d'=4cm.

*Figure : fig2, bobine S' à l'intérieur du solénoïde, axe Δ vertical*

**3.** Le solénoïde S est parcouru maintenant par un courant dont l'intensité i varie comme l'indique la courbe.

*Figure : courbe i(A) en fonction de t(s), segments de droite entre 0 et 8 s, valeurs entre -2 et 2 A*

*D'après la courbe :* $i$ croît linéairement de $0$ à $2\ \text{A}$ entre $0$ et $4\ \text{s}$, décroît linéairement jusqu'à $-1\ \text{A}$ à $6\ \text{s}$, puis croît linéairement jusqu'à $2\ \text{A}$ à $8\ \text{s}$.

**3.1.** Déterminer l'expression de l'intensité i en fonction du temps dans les intervalles [0;4s]; [4s;6s] et [6s;8s].

**3.2.** Montrer que l'expression de la force électromotrice (f.e.m) d'induction e qui apparaît dans la bobine peut s'écrire sous la forme :

$e = 10^{-6}NN'\dfrac{d'^2}{l}.\dfrac{di}{dt}$, si π²=10 et $\dfrac{di}{dt}$ la dérivée par rapport au temps de l'intensité i du courant.

**3.3.** Calculer la force électromotrice induite dans les différents intervalles de temps.

**4.** On rétablit dans le solénoïde S, l'intensité I de la question 1 qu'on garde constante dans toute cette question. On imprime à la bobine S', un mouvement de rotation uniforme de vitesse angulaire ω autour d'un axe Δ vertical passant par son centre (voir fig2).

**4.1.** A l'instant t=0, l'axe de la bobine est confondu avec celui du solénoïde; la normale aux spires de la bobine étant orientée dans le sens du champ magnétique $\vec{B}$ crée au centre du solénoïde S, calculer le flux $Φ_0$ à travers la bobine.

**4.2.** A une date t quelconque, la bobine a tourné de l'angle θ = 100πt . Donner l'expression du flux Φ(t) à travers la bobine en fonction du temps t.
""", r"""
**1.** Caractéristiques de $\vec{B}$ à l'intérieur du solénoïde :
- direction : l'axe du solénoïde ;
- sens : donné par la règle de la main droite selon le sens du courant (de la face sud vers la face nord à l'intérieur) ;
- intensité : $B = \mu_0\dfrac{N}{l}I = 4\pi \times 10^{-7} \times \dfrac{5000}{0{,}5} \times 8 \times 10^{-2} = 1{,}0 \times 10^{-3}\ \text{T}$.

**2.** $\Phi = N'BS'\cos\theta$ avec $S' = \dfrac{\pi d'^2}{4} = 1{,}26 \times 10^{-3}\ \text{m}^2$ et $\theta$ l'angle entre $\vec{B}$ et la normale orientée de la figure 2. Les deux bobines ont le même axe : $\theta = 0$ ou $\pi$, d'où
$$|\Phi| = N'BS' = 400 \times 1{,}0 \times 10^{-3} \times 1{,}26 \times 10^{-3} = 5{,}05 \times 10^{-4}\ \text{Wb}$$
($\Phi > 0$ si la normale est orientée dans le sens de $\vec{B}$).

**3.1.** D'après la courbe :
- sur $[0\ ;\ 4\ \text{s}]$ : $i = 0{,}5\,t$ ;
- sur $[4\ \text{s}\ ;\ 6\ \text{s}]$ : $i = -1{,}5\,t + 8$ ;
- sur $[6\ \text{s}\ ;\ 8\ \text{s}]$ : $i = 1{,}5\,t - 10$.

**3.2.** $\Phi = N'BS' = N'\mu_0\dfrac{N}{l}i\,\dfrac{\pi d'^2}{4}$ (normale orientée dans le sens de $\vec{B}$), d'où
$$e = -\frac{d\Phi}{dt} = -\frac{4\pi \times 10^{-7}\,\pi}{4}NN'\frac{d'^2}{l}\frac{di}{dt} = -10^{-6}NN'\frac{d'^2}{l}\frac{di}{dt} \quad (\pi^2 \approx 10)$$
En valeur absolue, $|e| = 10^{-6}NN'\dfrac{d'^2}{l}\left|\dfrac{di}{dt}\right|$ ; le signe dépend de l'orientation choisie.

**3.3.** $10^{-6}NN'\dfrac{d'^2}{l} = 10^{-6} \times 5000 \times 400 \times \dfrac{16 \times 10^{-4}}{0{,}5} = 6{,}4 \times 10^{-3}\ \text{H}$ :
- sur $[0\ ;\ 4\ \text{s}]$ : $\dfrac{di}{dt} = 0{,}5\ \text{A/s}$, $|e_1| = 3{,}2 \times 10^{-3}\ \text{V}$ ;
- sur $[4\ \text{s}\ ;\ 6\ \text{s}]$ : $\dfrac{di}{dt} = -1{,}5\ \text{A/s}$, $|e_2| = 9{,}6 \times 10^{-3}\ \text{V}$, de signe opposé à $e_1$ ;
- sur $[6\ \text{s}\ ;\ 8\ \text{s}]$ : $\dfrac{di}{dt} = 1{,}5\ \text{A/s}$, $|e_3| = 9{,}6 \times 10^{-3}\ \text{V}$, de même signe que $e_1$.

**4.1.** À $t = 0$, la normale est dans le sens de $\vec{B}$ : $\Phi_0 = N'BS' = 5{,}05 \times 10^{-4}\ \text{Wb}$.

**4.2.** $\Phi(t) = N'BS'\cos\theta = 5{,}05 \times 10^{-4}\cos(100\pi t)$ (en Wb).
""", IND, "bacup", chapitres=[LAP], note="Aucun fichier corrigé de cette épreuve sur le site ; valeurs de i lues sur la courbe.")


# ═══════════════════════════════ D 2015 — session complémentaire ═══════════════
# Fichier PC_D_2015_sc_corrige.pdf (corrigé dactylographié, sans auteur ni mention
# de restriction ; il numérote « Exercice 1 » l'exercice de pH et « Exercice 2 »
# celui de chimie organique) → corrigés transcrits. L'exercice 3 est dans pc_cinematique.

_add("bac-d-2015-sc-pc-ex1", r"""
**Exercice 1 (5pt)**

**1.** Soit un composé organique A de formule brute $C_nH_{2n}O_2$.

**1.1.** Quelles sont les fonctions chimiques possibles de A? Donner dans chaque cas la formule semi-développée générale.

**1.2.** Le composé A renferme 36, 36% en masse d'élément oxygène, déterminer sa formule brute.

**2.** La réaction de A avec un composé C de formule brute $C_3H_8O$ donne un composé F et de l'eau.

**2.1.** Préciser les fonctions chimiques de A, C et F.

**2.2.** De quel type de réaction s'agit-il ? Cette réaction est-elle totale ?

**3.** Sachant que A est ramifié et que l'oxydation ménagée de C donne C' qui rosit le réactif de Schiff, écrire, à l'aide des formules semi- développées, l'équation de la réaction de A avec C. Préciser les noms de A, C, F et C'.

**4.** On verse goutte à goutte une solution aqueuse d'hydroxyde de sodium de concentration 1mol/L sur une solution aqueuse de A renfermant 2,2 g de A dissous.

**4.1.** Ecrire l'équation de la réaction qui a lieu.

**4.2.** Quel doit-être le volume de la solution d'hydroxyde de sodium versé à l'équivalence.

On donne : M(O) = 16 $g.mol^{-1}$ ; M(C) = 12 $g.mol^{-1}$ ; M(H) = 1 $g.mol^{-1}$.
""", r"""
**1.1.** A, de formule $C_nH_{2n}O_2$, est soit un acide carboxylique $R-COOH$, soit un ester $R-COO-R'$.

**1.2.** $M = 14n + 32$ et $\%O = \dfrac{32 \times 100}{M} = \dfrac{3200}{M} = 36{,}36 \Rightarrow M = 88$ et $n = \dfrac{M - 32}{14} = 4$, soit A : $C_4H_8O_2$.

**2.1.** C ($C_3H_8O$) étant un alcool, il ne peut réagir qu'avec un acide en donnant de l'eau : A est un acide carboxylique et F est un ester.

**2.2.** Il s'agit d'une réaction d'estérification : lente, limitée et athermique ; elle n'est donc pas totale.

**3.** L'oxydation de C donne un composé qui réagit avec le réactif de Schiff (un aldéhyde) : C est un alcool primaire, de formule semi-développée $CH_3-CH_2-CH_2OH$.

A est ramifié : sa formule semi-développée est $CH_3-CH(CH_3)-COOH$. D'où l'équation de l'estérification :
$$CH_3-CH(CH_3)-COOH + CH_3-CH_2-CH_2OH \rightleftharpoons CH_3-CH(CH_3)-COO-CH_2-CH_2-CH_3 + H_2O$$
- L'acide A est l'acide 2-méthylpropanoïque.
- L'alcool C est le propan-1-ol.
- L'aldéhyde C' est le propanal.
- L'ester F est le 2-méthylpropanoate de propyle.

**4.1.** Équation du dosage : $CH_3-CH(CH_3)-COOH + OH^- \rightarrow CH_3-CH(CH_3)-COO^- + H_2O$

**4.2.** À l'équivalence : $n_a = n_b$, or $n_a = \dfrac{m_a}{M_a}$ et $n_b = C_bV_b$, d'où
$$V_b = \frac{m_a}{M_aC_b} = \frac{2{,}2}{88 \times 1} = 2{,}5 \times 10^{-2}\ \text{L} = 25\ \text{mL}$$
""", ORG, "fichier")

_add("bac-d-2015-sc-pc-ex2", r"""
**Exercice 2 (4pt)**

**1.** Le pH d'une solution aqueuse d'ammoniac $NH_3$ de concentration $10^{-2}$mol/L est 10,6.

**1.1.** Ecrire l'équation de la réaction ayant lieu entre l'ammoniac et l'eau et calculer les concentrations des espèces chimiques présentes dans la solution.

**1.2.** En déduire la valeur du pKa du couple acide-base qui est mis en jeu lors de la réaction de l'ammoniac avec l'eau.

**2.** Le pH d'une solution aqueuse d'éthylamine $C_2H_5NH_2$ de concentration $10^{-2}$mol/L est 11,4.

**2.1.** Répondre aux mêmes questions que dans la question 1.

**2.2.** Dans les deux couples acide-bases cités, entre l'ammoniac et l'éthylamine, quelle est la base la plus forte ?

**3.** On prélève $20cm^3$ de la solution de l'éthylamine précédente; on y verse progressivement l'acide chlorhydrique obtenue en dissolvant 1,83g de chlorure d'hydrogène gazeux dans un litre d'eau (on négligera la variation du volume).

[?] Quel sera le volume de la solution d'acide chlorhydrique versé à l'équivalence?

On rappellera la définition de l'équivalence.

On donne : M(Cl) = 35,5 $g.mol^{-1}$ ; M(H) = 1 $g.mol^{-1}$.
""", r"""
**1.1.** L'équation d'ionisation : $NH_3 + H_2O \rightleftharpoons OH^- + NH_4^+$

Espèces présentes : $H_3O^+$, $OH^-$, $NH_3$ et $NH_4^+$ (et l'eau).
- $[H_3O^+] = 10^{-pH} = 2{,}5 \times 10^{-11}\ \text{mol/L}$ ; $[OH^-] = 10^{pH-14} = 4 \times 10^{-4}\ \text{mol/L}$.
- Électroneutralité : $[H_3O^+] + [NH_4^+] = [OH^-]$ ; en négligeant $[H_3O^+]$, $[NH_4^+] \approx [OH^-] = 4 \times 10^{-4}\ \text{mol/L}$.
- Conservation de la matière : $C = [NH_3] + [NH_4^+]$, d'où $[NH_3] = C - [NH_4^+] = 9{,}6 \times 10^{-3}\ \text{mol/L}$.

**1.2.** $pK_a = pH - \log\dfrac{[NH_3]}{[NH_4^+]} = 10{,}6 - \log\dfrac{9{,}6 \times 10^{-3}}{4 \times 10^{-4}} = 9{,}22$

**2.1.** $C_2H_5NH_2 + H_2O \rightleftharpoons C_2H_5NH_3^+ + OH^-$

Espèces présentes : $H_3O^+$, $OH^-$, $C_2H_5NH_2$ et $C_2H_5NH_3^+$ (et l'eau).
- $[H_3O^+] = 10^{-pH} = 4 \times 10^{-12}\ \text{mol/L}$ ; $[OH^-] = 10^{pH-14} = 2{,}5 \times 10^{-3}\ \text{mol/L}$.
- Électroneutralité, en négligeant $[H_3O^+]$ : $[C_2H_5NH_3^+] = [OH^-] = 2{,}5 \times 10^{-3}\ \text{mol/L}$.
- Conservation de la matière : $[C_2H_5NH_2] = C - [C_2H_5NH_3^+] = 0{,}75 \times 10^{-2}\ \text{mol/L}$.

Déduction du $pK_a$ : $pK_a = pH - \log\dfrac{[C_2H_5NH_2]}{[C_2H_5NH_3^+]} = 11{,}4 - \log 3 = 10{,}9$

**2.2.** La base la plus forte est celle dont le $pK_a$ est le plus grand, soit l'éthylamine.

**3.** L'équivalence est atteinte lorsque les réactifs (acide et base) ont été mélangés dans les proportions stœchiométriques de la réaction du dosage : $n_a = n_b$.

$n_a = n_b \Leftrightarrow C_aV_a = C_bV_b$, or $C_a = \dfrac{m_a}{M_aV_S}$ (avec $V_S = 1\ \text{L}$), d'où
$$V_a = \frac{C_bV_bM_aV_S}{m_a} = \frac{10^{-2} \times 20 \times 36{,}5 \times 1}{1{,}83} \approx 4\ \text{mL}$$
""", AB, "fichier")

_add("bac-d-2015-sc-pc-ex4", r"""
**Exercice 4 (6pt)**

Considérons une corde élastique SC de longueur L = SC = 1 m, tendue horizontalement. Son extrémité S est reliée à une lame qui vibre perpendiculairement à la direction SC. Elle est animée d'un mouvement rectiligne sinusoïdal d'amplitude a = 3 mm, de fréquence N et d'élongation instantanée : $y_s = 3.10^{-3}\cos(2πNt + φ_s)$ exprimée en m.

Le mouvement de S débute à l'instant t = 0.

L'autre extrémité C est reliée à un support fixe à travers une pelote de coton.

*Figure : corde SC, pelote de coton en C*

La courbe représente l'aspect de la corde à l'instant t = 0,06s.

*Figure : aspect de la corde y(mm) en fonction de x(m), graduations 0,2 ; 0,4 ; 0,6*

**1.1.** Indiquer le rôle de la pelote de coton.

**1.2.** Expliquer pourquoi cette onde est dite transversale.

**2.1.** Déterminer graphiquement la valeur de la longueur d'onde λ.

**2.2.** Montrer que la célérité de l'onde est V = 10 $m.s^{-1}$. En déduire la valeur de la fréquence N de la lame vibrante.

**3.1.** Etablir l'équation horaire du mouvement d'un point M de la corde tel que SM = x.

**3.2.** Déterminer à partir de la courbe la valeur de la phase $φ_s$.

**3.3.** Préciser, en le justifiant, la valeur de l'instant $t_f$ à partir duquel l'onde atteint l'extrémité C de la corde.

**3.4.** Déterminer, à cet instant $t_f$, le nombre et les positions des points Pi de la corde qui vibrent en quadrature retard de phase par rapport à la source S.
""", r"""
**1.1.** La pelote de coton empêche la réflexion des ondes à l'extrémité C.

**1.2.** L'onde est transversale car la direction de la perturbation (vibration verticale des points de la corde) est perpendiculaire à sa direction de propagation.

**2.1.** $\lambda$ est la période spatiale : elle représente la distance entre deux maximums (ou deux minimums) consécutifs, soit $\lambda = 0{,}2\ \text{m}$.

**2.2.** À $t = 0{,}06\ \text{s}$, le front de l'onde est à $x = 0{,}6\ \text{m}$ : $V = \dfrac{x}{t} = \dfrac{0{,}6}{0{,}06} = 10\ \text{m/s}$.

Déduction de la fréquence : $\lambda = \dfrac{V}{N} \Rightarrow N = \dfrac{V}{\lambda} = \dfrac{10}{0{,}2} = 50\ \text{Hz}$.

**3.1.** Le point M reproduit le mouvement de S avec un retard $\theta = \dfrac{x}{V}$ : $y_M(t) = y_S(t - \theta)$, soit, pour $t \geq \theta$,
$$y_M = a\cos\left(2\pi Nt + \varphi_S - \frac{2\pi x}{\lambda}\right)$$

**3.2.** En $x = 0$ à $t = 0$ : $y = a\cos\varphi_S = 0 \Rightarrow \varphi_S = \dfrac{\pi}{2}$ ou $\varphi_S = -\dfrac{\pi}{2}$. D'après la courbe, S commence son mouvement vers le haut ($\dfrac{dy}{dt} > 0$), d'où $\varphi_S = -\dfrac{\pi}{2}$.

**3.3.** L'onde atteint C ($x = L = 1\ \text{m}$) à la date $t_f = \dfrac{L}{V} = \dfrac{1}{10} = 0{,}1\ \text{s}$.

**3.4.** Un point $P_i$ vibre en quadrature retard sur S si son retard de phase vaut $\dfrac{\pi}{2} + 2k\pi$ :
$$\frac{2\pi x}{\lambda} = \frac{\pi}{2} + 2k\pi \Rightarrow x = \frac{\lambda}{4} + k\lambda = 0{,}05 + 0{,}2\,k\ (\text{m})$$
À $t_f$ toute la corde vibre : $0 < x \leq 1\ \text{m} \Rightarrow k \leq 4{,}75$, soit $k = 0, 1, 2, 3, 4$. Il y a 5 points : $x = 0{,}05\ \text{m}$ ; $0{,}25\ \text{m}$ ; $0{,}45\ \text{m}$ ; $0{,}65\ \text{m}$ et $0{,}85\ \text{m}$.
""", OND, "fichier", note="Deux écarts corrigés : en 3.1 le fichier écrit −φS au lieu de +φS ; en 3.4 il compte les 10 points en quadrature (avance et retard, x = (2k+1)λ/4) alors que la question demande la quadrature retard, d'où 5 points.")


CHECKS = {
    "bac-d-2015-sn-pc-ex1": [
        "abs(N(10**Rational(-345, 100)) - Rational(355, 1000000)) < 10**-6",
        "abs(N(Rational(345, 100) - log(10**Rational(-345, 100)/(10**-2 - 10**Rational(-345, 100)), 10)) - Rational(488, 100)) < 0.005",
        "abs(N(10**Rational(-445, 100)/10**-4) - Rational(355, 1000)) < 0.001",
    ],
    "bac-d-2015-sn-pc-ex2": [
        "abs(N(Rational(1, 2)*88/Rational(8, 10) + Rational(1, 2)*46/Rational(12, 10)) - Rational(742, 10)) < 0.05",
        "abs(N(Rational(1, 2)*2/(Rational(1, 2)*88/Rational(8, 10) + Rational(1, 2)*46/Rational(12, 10))) - Rational(135, 10000)) < 0.0001",
        "close((Rational(73, 10) - 4)*10**-3/20, Rational(165, 1000000))",
    ],
    "bac-d-2015-sn-pc-ex3": [
        "abs(N(2*pi/10**8) - Rational(628, 100)*10**-8) < 10**-10",
        "close(5*10**7*1, 5*10**7) and close(10**8*5*10**7/(2*25*10**14), 1)",
        "abs(N(atan(Rational(2, 10))*180/pi) - Rational(113, 10)) < 0.05",
    ],
    "bac-d-2015-sn-pc-ex4": [
        "abs(N(4*pi*10**-7*5000/Rational(1, 2)*8*10**-2) - 10**-3) < 10**-5",
        "abs(N(400*4*pi*10**-7*5000/Rational(1, 2)*8*10**-2*pi*Rational(2, 100)**2) - Rational(505, 100)*10**-4) < 10**-6",
        "close(10**-6*5000*400*16*10**-4/Rational(1, 2), Rational(64, 10)*10**-3)",
        "close(Rational(64, 10)*10**-3*Rational(1, 2), Rational(32, 10)*10**-3) and close(Rational(64, 10)*10**-3*Rational(3, 2), Rational(96, 10)*10**-3)",
    ],
    "bac-d-2015-sc-pc-ex1": [
        "abs(N(3200/Rational(88)) - Rational(3636, 100)) < 0.01 and close((88 - 32)/Rational(14), 4)",
        "close(Rational(22, 10)/88, Rational(25, 1000))",
    ],
    "bac-d-2015-sc-pc-ex2": [
        "abs(N(10**Rational(-106, 10)) - Rational(25, 10)*10**-11) < 10**-12 and abs(N(10**Rational(-34, 10)) - 4*10**-4) < 10**-5",
        "abs(N(Rational(106, 10) - log(Rational(96, 10)*10**-3/(4*10**-4), 10)) - Rational(922, 100)) < 0.005",
        "abs(N(Rational(114, 10) - log(3, 10)) - Rational(109, 10)) < 0.05",
        "abs(N(10**-2*20*Rational(365, 10)/Rational(183, 100)) - 4) < 0.02",
    ],
    "bac-d-2015-sc-pc-ex4": [
        "close(Rational(6, 10)/Rational(6, 100), 10) and close(10/Rational(2, 10), 50)",
        "close(1/Rational(10), Rational(1, 10))",
        "close(Rational(5, 100) + Rational(2, 10)*4, Rational(85, 100))",
    ],
}
