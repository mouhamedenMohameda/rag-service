"""Physique-chimie — corrigés des épreuves de 2006 dont l'énoncé est vérifié
dans content/pc_sujets (le corrigé remplace alors le renvoi « tombé au bac »).

Énoncés : repris tels quels de content/pc_sujets/PC_<série>_2006_<session>.md
(vérifiés contre le PDF du sujet).

Corrigés, selon le fichier PC_<série>_2006_<session>_corrige.pdf servi par le site :
- fichier sans restriction d'usage : corrigé transcrit (``source="fichier"``) ;
  une partie absente est rédigée et marquée « *Complément BacUp (non officiel).* » ;
- fichier dont l'auteur interdit la modification ou l'usage commercial, ou pas de
  fichier : corrigé rédigé par BacUp selon les habitudes des correcteurs
  mauritaniens (``source="bacup"``, marqué « *Corrigé BacUp (non officiel).* ») ;
  le fichier ne sert qu'à vérifier les résultats, ses écarts vont dans ``note``.
Chaque application numérique est refaite dans CHECKS (fin de fichier).

Chargement (après simulation) :
    python scripts/load_enonces.py pc_corriges_2006 --apply
    python scripts/load_corrections.py pc_corriges_2006 --apply
"""

from pc_chapitres import AB, CH, CIN, GRAV, IND, LAP, MCU, NUC, ORG, OSC, RLC  # noqa: E402,F401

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


# ═══════════════════════════════ D 2006 — session normale ═════════════════════
# Fichier PC_D_2006_sn_corrige.pdf : « Solution » des Annales 2005-2014 de l'IPN,
# sans mention de restriction → corrigés transcrits, erreurs corrigées en note.

_add("bac-d-2006-sn-pc-ex1", r"""
**Exercice 1**

On mélange dans un Becher un volume $V_1 = 50mL$ d'une solution d'iodure de potassium $(K^+ + I^-)$ de concentration molaire $C_1 = 5.10^{-3} mol/L$ et un volume $V_2 = 75mL$ de peroxodisulfate de potassium $(2K^+ + S_2O_8^{2-})$ de concentration molaire $C_2 = 2.10^{-3} mol/L$ .

La solution dévient progressivement jaunâtre à cause de la formation du diiode $I_2$ .

On donne les potentiels standard des couples redox intervenant dans la réaction :

$E_{S_2O_8^{2-}/SO_4^{2-}} = 2,1V$ ; $E_{I_2/I^-} = 0,54V$

*Figure : courbe $[I_2]$ en $10^{-4} mol/L$ en fonction de t (mn), t de 0 à 60 mn, $[I_2]$ de 0 à 10, avec une tangente tracée*

**1.** Ecrire les demi équations électroniques et l'équation bilan de la réaction. .

**2.** Calculer les concentrations initiales des ions iodure $[I^-]_0$ et peroxodisulfate $[S_2O_8^{2-}]_0$ .

En déduire le réactif limitant.

**3.** On étudie la vitesse de formation du diiode $I_2$ en fonction du temps ; pour cela on opère des prélèvements du milieu réactionnel à différents instants t qu'on refroidit immédiatement. L'ensemble des résultats donne la courbe de variation du diiode en fonction du temps.

*D'après la courbe :* $[I_2]$ en $10^{-4}\ \text{mol/L}$, $t$ en min ; $[I_2] \approx 4{,}4$ à $t = 10\ \text{min}$ et $\approx 9{,}7$ à $t = 55\ \text{min}$ ; la courbe tend vers $10$ ; la tangente à $t = 20\ \text{min}$ a un coefficient directeur voisin de $0{,}19 \times 10^{-4}\ \text{mol.L}^{-1}.\text{min}^{-1}$ (lecture approchée).

**3.1.** Pourquoi refroidit-on les prélèvements ?

**3.2.** Calculer la vitesse moyenne de formation du diiode entre les instants $t_1 = 10mn$ et $t_2 = 55mn$ .

**3.3.** Définir la vitesse instantanée de formation du diiode et la calculer à l'instant $t = 20mn$ en déduire la vitesse de disparition de l'ion iodure à cet instant.

**3.4.** Calculer le temps de la demi réaction.
""", r"""
**1.** Les demi-équations électroniques : $S_2O_8^{2-} + 2e^- \rightleftharpoons 2SO_4^{2-}$ et $2I^- \rightleftharpoons I_2 + 2e^-$.

L'équation bilan : $2I^- + S_2O_8^{2-} \rightarrow I_2 + 2SO_4^{2-}$

**2.** Volume total $V = V_1 + V_2 = 125\ \text{mL}$ :
- $[I^-]_0 = \dfrac{C_1V_1}{V} = \dfrac{5 \times 10^{-3} \times 50}{125} = 2 \times 10^{-3}\ \text{mol/L}$ ;
- $[S_2O_8^{2-}]_0 = \dfrac{C_2V_2}{V} = \dfrac{2 \times 10^{-3} \times 75}{125} = 1{,}2 \times 10^{-3}\ \text{mol/L}$.

Comme $\dfrac{[S_2O_8^{2-}]_0}{1} = 1{,}2 \times 10^{-3} > \dfrac{[I^-]_0}{2} = 10^{-3}$, c'est $I^-$ qui est le réactif limitant.

**3.1.** On refroidit les prélèvements pour bloquer (arrêter) la réaction, la température étant un facteur cinétique.

**3.2.** La vitesse moyenne de formation du diiode entre $t_1$ et $t_2$ : on utilise les deux points d'abscisses $t_1$ et $t_2$ de la courbe.
$$V_m = \frac{[I_2]_2 - [I_2]_1}{t_2 - t_1} = \frac{(9{,}7 - 4{,}4) \times 10^{-4}}{55 - 10} \approx 1{,}2 \times 10^{-5}\ \text{mol.L}^{-1}.\text{min}^{-1}$$

**3.3.** La vitesse instantanée de formation de $I_2$ est la dérivée de sa concentration par rapport au temps, $V(I_2) = \dfrac{d[I_2]}{dt}$ ; elle correspond au coefficient directeur de la tangente à la courbe au point d'abscisse $t = 20\ \text{min}$ :
$$V(I_2) = \frac{[I_2]_B - [I_2]_A}{t_B - t_A} \approx 1{,}9 \times 10^{-5}\ \text{mol.L}^{-1}.\text{min}^{-1}$$
Vitesse de disparition de $I^-$ : d'après l'équation bilan, $\dfrac{V(I^-)}{2} = \dfrac{V(I_2)}{1} \Rightarrow V(I^-) = 2V(I_2) \approx 3{,}8 \times 10^{-5}\ \text{mol.L}^{-1}.\text{min}^{-1}$.

**3.4.** $[I_2]_\infty = \dfrac{[I^-]_0}{2} = 10^{-3}\ \text{mol/L}$ ; $t_{1/2}$ correspond à $[I_2] = 5 \times 10^{-4}\ \text{mol/L}$ : d'après la courbe, $t_{1/2} \approx 12{,}5\ \text{min}$.
""", CIN, "fichier", note="Écart corrigé en 3.2 et 3.3 : les concentrations sont lues en 10^-4 mol/L, donc Vm ≈ 1,2.10^-5 et V(I2) ≈ 1,9.10^-5 mol/L/min, V(I-) ≈ 3,8.10^-5 mol/L/min (le fichier donne des valeurs dix fois trop grandes).")

_add("bac-d-2006-sn-pc-ex2", r"""
**Exercice 2**

Une solution S est obtenue en faisant barboter un volume V de chlorure d'hydrogène gazeux $HC\ell$ dans deux litres d'eau pure. Le pH de la solution ainsi obtenue est 1,7.

La température est maintenue à 25°C et les mélanges se font sans changement de volume total.

**1.** Déterminer les concentrations en ions $H_3O^+$ et $OH^-$ dans la solution. On notera $C = [H_3O^+]$

**2.** Déterminer le volume V de chlorure d'hydrogène gazeux sachant que le volume molaire dans les conditions de l'expérience est $V_m = 24L/mol$ .

**3.** A $10mL$ de la solution S on ajoute $40mL$ d'eau pure ; le pH de cette nouvelle solution $S_1$ est $pH_1 = 2,4$ . Indiquer s'il y a augmentation, diminution ou conservation du nombre totale d'ions $H_3O^+$ en solution.

**4.** L'éthylamine est une base faible appartenant au couple $C_2H_5NH_3^+/C_2H_5NH_2$ .

**4.1.** Donner la définition d'une base faible.

**4.2.** Donner la formule semi développée et le nom de l'isomère de l'éthylamine ; préciser les classes des deux amines.

**4.3.** Ecrire l'équation de la réaction de l'éthylamine avec l'eau.

**5.** On dose un volume $V_2 = 20mL$ d'une solution aqueuse d'éthylamine de concentration $C_2 = 3.10^{-2} mol/L$ à l'aide d'une solution aqueuse d'acide chlorhydrique de concentration $C_1 = 2.10^{-2} mol/L$ ; écrire l'équation de la réaction du dosage et calculer le volume d'acide à verser pour obtenir l'équivalence.

**6.** L'éthylamine peut réagir avec le chlorure d'éthanoyle pour obtenir un composé organique A et le chlorure d'éthylammonium $(CH_3CH_2NH_3^+ + Cl^-)$ .

Ecrire l'équation de cette réaction et préciser la fonction et le nom du composé organique A.
""", r"""
**1.** $C = [H_3O^+] = 10^{-pH} = 10^{-1{,}7} = 2 \times 10^{-2}\ \text{mol/L}$ ; $[OH^-] = 10^{pH - 14} = 10^{-12{,}3} = 5 \times 10^{-13}\ \text{mol/L}$.

**2.** HCl est un acide fort : $n = CV_S = \dfrac{V_g}{V_m} \Rightarrow V_g = CV_SV_m = 2 \times 10^{-2} \times 2 \times 24 = 0{,}96\ \text{L}$.

**3.** Avant la dilution : $n_{H_3O^+} = CV_1 = 2 \times 10^{-2} \times 10 \times 10^{-3} = 2 \times 10^{-4}\ \text{mol}$.

Après la dilution : $n_{H_3O^+} = 10^{-pH_1}V_S = 10^{-2{,}4} \times 50 \times 10^{-3} = 2 \times 10^{-4}\ \text{mol}$.

Donc le nombre de moles d'ions hydronium est conservé (acide fort, totalement dissocié).

**4.1.** Une base faible est une base qui réagit partiellement avec l'eau en donnant des ions $OH^-$.

**4.2.** L'isomère de l'éthylamine est la N-méthylméthanamine $CH_3-NH-CH_3$, qui est une amine secondaire, alors que l'éthylamine $CH_3-CH_2-NH_2$ est une amine primaire.

**4.3.** $C_2H_5NH_2 + H_2O \rightleftharpoons C_2H_5NH_3^+ + OH^-$

**5.** L'équation du dosage : $C_2H_5NH_2 + H_3O^+ \rightarrow C_2H_5NH_3^+ + H_2O$.

À l'équivalence : $n_A = n_B \Leftrightarrow C_1V_1 = C_2V_2 \Rightarrow V_1 = \dfrac{C_2V_2}{C_1} = \dfrac{3 \times 10^{-2} \times 20}{2 \times 10^{-2}} = 30\ \text{mL}$.

**6.** $CH_3-COCl + 2\,C_2H_5NH_2 \rightarrow CH_3-CO-NH-C_2H_5 + (C_2H_5NH_3^+ + Cl^-)$

Le composé A est un amide : le N-éthyléthanamide.
""", AB, "fichier", chapitres=[ORG])

_add("bac-d-2006-sn-pc-ex3", r"""
**Exercice 3**

Les frottements sont négligeables et on donne :

$m = 200g$ , $g = 10m/s^2$ $\theta = 60°$

Une piste de lancement est formée de deux parties :

• Une partie horizontale AB de longueur $\ell = 3,5m$ .

• Une partie circulaire BC de rayon r=1,3m.

*Figure : piste horizontale AB puis arc de cercle BC de centre O, angle θ entre la verticale passant par O et OC ; repère (C; x; y) au point C ; point P sur le sol*

Un solide ponctuel S de masse m est lancé du point A avec une vitesse horizontale $\vec{V_A}$ .

**1.** Montrer que, sur la partie AB le mouvement du solide S est uniforme.

Calculer la vitesse $V_A$ si la durée du trajet AB est t=0,5s.

**2.** Le solide S aborde en suite la partie circulaire BC.

**2.1.** Donner les caractéristiques du vecteur vitesse du solide S au point C.

**2.2.** Trouver l'expression de la réaction de la piste sur le solide au point C et calculer sa valeur.

**3.** Le solide S quitte la piste au point C.

**3.1.** Donner l'équation de la trajectoire du mouvement après C dans le repère (C; x; y) .

**3.2.** Déterminer les coordonnées du sommet de la trajectoire et la valeur de la vitesse en ce point.

**3.3.** Calculer le temps mis par le solide S pour partir de C jusqu'au point P situé sur le sol.
""", r"""
**1.** La R.F.D. : $\sum \vec{F}_{ext} = m\vec{a} \Rightarrow \vec{P} + \vec{R} = m\vec{a}$ ; projection sur l'axe AB : $0 + 0 = ma \Rightarrow a = 0$, donc le mouvement est rectiligne uniforme.

Calcul de $V_A$ : $x = V_At + x_0 \Rightarrow V_A = \dfrac{x - x_0}{t} = \dfrac{3{,}5}{0{,}5} = 7\ \text{m/s}$.

**2.1.** Caractéristiques de $\vec{V}_C$ :
- origine : le point C ;
- direction : tangente à la piste en C, elle fait l'angle $\theta$ avec l'horizontale ;
- sens : vers le haut ;
- valeur : théorème de l'énergie cinétique entre B et C, $E_{cC} - E_{cB} = -mgh$ avec $h = r(1 - \cos\theta)$ et $V_B = V_A$, d'où $V_C = \sqrt{V_B^2 - 2gr(1 - \cos\theta)} = \sqrt{49 - 2 \times 10 \times 1{,}3 \times 0{,}5} = 6\ \text{m/s}$.

**2.2.** $\sum \vec{F}_{ext} = m\vec{a} \Leftrightarrow \vec{P} + \vec{R}_C = m\vec{a}$ ; par projection sur la normale dirigée vers le centre O :
$$-mg\cos\theta + R_C = m\frac{V_C^2}{r} \Rightarrow R_C = m\left(g\cos\theta + \frac{V_C^2}{r}\right)$$
A.N. : $R_C = 0{,}2 \times \left(10 \times 0{,}5 + \dfrac{36}{1{,}3}\right) \approx 6{,}5\ \text{N}$.

**3.1.** Dans le vide, la seule force qui s'exerce est le poids : $\vec{P} = m\vec{a}$. En projetant :
- sur $Cx$ : $a_x = 0$, $V_x = V_C\cos\theta$, $x = V_C\cos\theta\,t$ (1) ;
- sur $Cy$ : $a_y = -g$, $V_y = -gt + V_C\sin\theta$, $y = -\dfrac{1}{2}gt^2 + V_C\sin\theta\,t$ (2).

De (1), $t = \dfrac{x}{V_C\cos\theta}$, d'où l'équation de la trajectoire :
$$y = -\frac{gx^2}{2V_C^2\cos^2\theta} + x\tan\theta \quad \text{A.N. :} \quad y = -0{,}56\,x^2 + 1{,}73\,x$$

**3.2.** Au sommet S, $V_y = 0$ (ou $\dfrac{dy}{dx} = 0$) : $x_S = \dfrac{V_C^2\sin\theta\cos\theta}{g} = 1{,}56\ \text{m}$ et $y_S = \dfrac{V_C^2\sin^2\theta}{2g} = 1{,}35\ \text{m}$.

La vitesse au point S : $V_S = V_x = V_C\cos\theta = 3\ \text{m/s}$.

**3.3.** Le point C est à la hauteur $r(1 - \cos\theta) = 0{,}65\ \text{m}$ au-dessus du sol (niveau de AB). Au point P : $y = -0{,}65\ \text{m}$, soit $-5t^2 + 5{,}2\,t + 0{,}65 = 0$, c'est-à-dire $5t^2 - 5{,}2\,t - 0{,}65 = 0$ ; $\Delta = 40$, $\sqrt{\Delta} = 6{,}32$, d'où (racine positive) $t = \dfrac{5{,}2 + 6{,}32}{10} \approx 1{,}15\ \text{s}$.
""", CH, "fichier", chapitres=[MCU], note="Écarts corrigés : en 2.2, RC = 0,2 × (5 + 36/1,3) ≈ 6,5 N (le fichier donne 5,5 N) ; en 3.3, la hauteur de C est r(1 − cos θ) = 0,65 m et Vc sin θ = 5,2 m/s, d'où t ≈ 1,15 s (le fichier écrit 0,56 et 5,16 et trouve 1,14 s).")

_add("bac-d-2006-sn-pc-ex4", r"""
**Exercice 4**

On néglige le champ magnétique terrestre dans les questions 1 et 3.

Un solénoïde de grande longueur $\ell$ par rapport à son diamètre comporte N spires jointives.

*Figure : Fig1 — solénoïde d'axe Δ parcouru par le courant I, aiguille aimantée SN en son centre, vecteurs $\vec{B_H}$ et $\vec{B}$, angle α = 60°*

**1.** Déterminer les caractéristiques du champ magnétique $\vec{B}$ qui s'exerce au centre de la bobine quand elle est traversée par un courant d'intensité I (Direction, sens et intensité). AN : $N = 1000$ , $I = 2A$ , $\ell = 1,5m$ , $\mu_0 = 4\pi.10^{-7}$ S.I

**2.** L'axe Δ du solénoïde est perpendiculaire au méridien magnétique du lieu d'expérience et la composante horizontale du champ magnétique terrestre est $B_H = 2.10^{-5}T$ .

Une petite aiguille aimantée $\vec{SN}$ mobile au tour d'un axe vertical placée au centre de la bobine s'établit dans une position d'équilibre telle que l'angle de la ligne des pôles $\vec{SN}$ et l'axe Δ soit $\alpha = 60°$ (Fig 1). Calculer la valeur du champ magnétique $\vec{B}$ qui s'exerce lors du passage d'un courant dans le solénoïde et en déduire l'intensité $I_1$ de ce courant ?

*Figure : Fig2 — solénoïde d'axe Δ avec une spire placée en son centre*

**3.** On place maintenant au centre du solénoïde une spire de surface $S = 8cm^2$ dont l'axe est confondu avec celui du solénoïde (fig 2).

**3.1.** Exprimer le flux Φ à travers la spire en fonction de B et S.

Calculer Φ si $B = 0,5T$ .

*Figure : courbe B(T) en fonction de t (ms) : B = 0,5 T de 0 à 2 ms, décroissance linéaire jusqu'à 0 à 4 ms, B = 0 de 4 à 6 ms, croissance linéaire jusqu'à 0,5 T à 10 ms*

**3.2.** On établit aux bornes du solénoïde une différence de potentielle qui fait passer un courant créant un champ magnétique variant en fonction du temps comme l'indique la courbe.

**3.2.1.** Donner l'expression de la force électromotrice induite e en fonction du temps et calculer ses valeurs dans les différents intervalles de temps.

**3.2.2.** représenter la variation de e en fonction de t dans les différents intervalles de temps.
""", r"""
**1.** Caractéristiques du champ $\vec{B}$ au centre de la bobine :
- origine : le centre (milieu) du solénoïde ;
- direction : l'axe du solénoïde ;
- sens : donné par la règle de la main droite (de la face sud vers la face nord à l'intérieur) ;
- intensité : $B = \mu_0nI = \mu_0\dfrac{N}{l}I$ ; A.N. : $B = 4\pi \times 10^{-7} \times \dfrac{1000}{1{,}5} \times 2 = 1{,}68 \times 10^{-3}\ \text{T}$.

**2.** L'aiguille s'oriente suivant le champ résultant de $\vec{B}_S$ (dirigé suivant Δ) et de $\vec{B}_H$ (perpendiculaire à Δ) ; elle fait l'angle $\alpha$ avec l'axe :
$$\tan\alpha = \frac{B_H}{B_S} \Rightarrow B_S = \frac{B_H}{\tan\alpha} = \frac{2 \times 10^{-5}}{\tan 60°} = 1{,}16 \times 10^{-5}\ \text{T}$$
Intensité correspondante : $B_S = \mu_0nI_1 \Rightarrow I_1 = \dfrac{B_Sl}{\mu_0N} = \dfrac{1{,}16 \times 10^{-5} \times 1{,}5}{4\pi \times 10^{-7} \times 1000} = 1{,}38 \times 10^{-2}\ \text{A}$.

**3.1.** $\Phi = BS\cos\theta$ avec $\theta = (\vec{n}, \vec{B}) = 0$, d'où $\Phi = BS = 0{,}5 \times 8 \times 10^{-4} = 4 \times 10^{-4}\ \text{Wb}$.

**3.2.1.** La f.é.m. induite : $e = -\dfrac{d\Phi}{dt} = -S\dfrac{dB}{dt}$.
- Sur $[0\ ;\ 2\ \text{ms}]$ : $e_1 = 0$ car $B = cste$.
- Sur $[2\ ;\ 4\ \text{ms}]$ : $B = at + b$ avec $a = \dfrac{dB}{dt} = -250\ \text{T/s}$ et $b = 1\ \text{T}$, donc $B = -250t + 1$ et $e_2 = -8 \times 10^{-4} \times (-250) = 0{,}2\ \text{V}$.
- Sur $[4\ ;\ 6\ \text{ms}]$ : $e_3 = 0$ car $B = cste$.
- Sur $[6\ ;\ 10\ \text{ms}]$ : $B = a't + b'$ avec $a' = \dfrac{dB}{dt} = 125\ \text{T/s}$ et $b' = -0{,}75\ \text{T}$, donc $B = 125t - 0{,}75$ et $e_4 = -8 \times 10^{-4} \times 125 = -0{,}1\ \text{V}$.

**3.2.2.** La courbe $e = f(t)$ est formée de paliers : $e = 0$ sur $[0\ ;\ 2\ \text{ms}]$, $e = 0{,}2\ \text{V}$ sur $[2\ ;\ 4\ \text{ms}]$, $e = 0$ sur $[4\ ;\ 6\ \text{ms}]$ et $e = -0{,}1\ \text{V}$ sur $[6\ ;\ 10\ \text{ms}]$.
""", LAP, "fichier", chapitres=[IND], note="Écarts corrigés : en 1, B = 1,68.10^-3 T (le fichier écrit 1,67.10^-5 T) ; en 2, I1 = 1,38.10^-2 A (le fichier écrit 1,4.10^-3 A) ; en 3.2.1, e4 = −0,1 V, comme sur le graphique du fichier (le texte du fichier écrit 0,1 V).")


# ═══════════════════════════════ D 2006 — session complémentaire ═══════════════
# Fichier PC_D_2006_sc_corrige.pdf : « Solution » des Annales 2005-2014 de l'IPN,
# sans mention de restriction → corrigés transcrits ; la fin de l'exercice 4,
# absente du fichier, est complétée et marquée.

_add("bac-d-2006-sc-pc-ex1", r"""
**Exercice 1**

Par dissolution de chacun des deux acides $A_1H$ et $A_2H$ séparément dans l'eau, on prépare deux solutions $S_1$ et $S_2$ de concentrations molaires respectives $C_1 = 10^{-3} mol/L$ et $C_2 = 72,4.10^{-3} mol/L$ mais de même pH=3 à la température 25°C.

**1.1.** Déterminer la molarité de chacune des solutions $S_1$ et $S_2$ en ions hydroniums.

**1.2.** L'un de ces deux acides est fort ; lequel ? Justifier.

**1.3.** Ecrire pour chacun des acides $A_1H$ et $A_2H$ l'équation de la réaction accompagnant sa dissolution dans l'eau.

**2.** Déterminer le pKa du couple acide base auquel appartient l'acide $A_2H$ et en déduire le nom et la formule semi développée de cet acide.

**3.**

**3.1.** A $50cm^3$ de la solution $S_2$, on ajoute une solution diluée de soude de concentration molaire C.

• Déterminer C sachant que pour atteindre l'équivalence, il a fallu ajouter progressivement $40cm^3$ de cette solution basique.

• Bien que l'on soit à l'équivalence, la solution contient encore des molécules $A_2H$. Expliquer leur présence et en déduire le caractère de la solution obtenue à l'équivalence.

**3.2.** On utilise maintenant $100cm^3$ de la solution $S_2$ aux quels on ajoute progressivement $40cm^3$ de la solution de soude utilisée précédemment. Déterminer le pH de la solution obtenue.

On donne :

| Couple acide/base | pKa |
|---|---|
| $HCOOH/HCOO^-$ | 3,75 |
| $CH_3COOH/CH_3COO^-$ | 4,75 |
| $C_2H_5COOH/C_2H_5COO^-$ | 4, 86 |
""", r"""
**1.1.** Les deux solutions ont le même pH : $[H_3O^+]_1 = [H_3O^+]_2 = 10^{-pH} = 10^{-3}\ \text{mol/L}$.

**1.2.** L'acide $A_1H$ est fort, car $pH = -\log C_1 = 3$ : il est totalement dissocié. Pour $A_2H$, $-\log C_2 = 1{,}14 \neq 3$ : il est faible.

**1.3.** $A_1H + H_2O \rightarrow A_1^- + H_3O^+$ (réaction totale) ; $A_2H + H_2O \rightleftharpoons A_2^- + H_3O^+$ (réaction limitée).

**2.** Espèces présentes dans la solution $S_2$ : $A_2^-$, $H_3O^+$, $OH^-$, $A_2H$ (et $H_2O$).
- $[H_3O^+] = 10^{-3}\ \text{mol/L}$ ; $[OH^-] = 10^{pH - 14} = 10^{-11}\ \text{mol/L}$.
- Électroneutralité : $[A_2^-] + [OH^-] = [H_3O^+] \Rightarrow [A_2^-] \approx [H_3O^+] = 10^{-3}\ \text{mol/L}$.
- Conservation de la matière : $[A_2H] + [A_2^-] = C_2 \Rightarrow [A_2H] = 72{,}4 \times 10^{-3} - 10^{-3} = 71{,}4 \times 10^{-3}\ \text{mol/L}$.

$$K_a = \frac{[H_3O^+][A_2^-]}{[A_2H]} = \frac{10^{-3} \times 10^{-3}}{71{,}4 \times 10^{-3}} \approx 1{,}4 \times 10^{-5} \quad ; \quad pK_a = -\log K_a \approx 4{,}85$$
D'après le tableau, l'acide $A_2H$ est l'acide propanoïque : $C_2H_5-COOH$, soit $CH_3-CH_2-COOH$.

**3.1.** À l'équivalence : $n_a = n_b \Leftrightarrow C_aV_a = CV_b \Rightarrow C = \dfrac{C_aV_a}{V_b} = \dfrac{72{,}4 \times 10^{-3} \times 50 \times 10^{-3}}{40 \times 10^{-3}} = 90{,}5 \times 10^{-3}\ \text{mol/L}$.

La présence des molécules $A_2H$ à l'équivalence est due à la réaction de la base conjuguée avec l'eau : $A_2^- + H_2O \rightleftharpoons A_2H + OH^-$, qui produit une quantité très limitée d'ions $OH^-$, responsable du caractère basique du milieu à l'équivalence.

**3.2.** $V_a = 100\ \text{cm}^3$ et $V_b = 40\ \text{cm}^3$ : $n_a = 72{,}4 \times 10^{-3} \times 0{,}1 = 7{,}24 \times 10^{-3}\ \text{mol}$ et $n_b = 90{,}5 \times 10^{-3} \times 0{,}04 = 3{,}62 \times 10^{-3}\ \text{mol} = \dfrac{n_a}{2}$.

On est à la demi-équivalence : la solution obtenue est une solution tampon, de $pH = pK_a \approx 4{,}86$.
""", AB, "fichier", note="Le fichier arrondit pKa à 4,8 ; le calcul donne 4,85, conforme à la valeur 4,86 du tableau pour l'acide propanoïque. Justification de 1.2 complétée.")

_add("bac-d-2006-sc-pc-ex2", r"""
**Exercice 2**

L'hydrolyse d'un ester A donne naissance au cours d'une réaction lente à un cors B et un corps C.

**1.** Etude du composé B

**1.1.** Une première prise d'essai du corps B est oxydée par une faible quantité de permanganate de potassium acidifié. Ce premier degré d'oxydation ménagée donne un composé B' qui donne un précipité jaune avec la 2,4 D.N.P.H. Que dire de B'.

**1.2.** B' Donne un précipité rouge brique avec la liqueur de Fehling. Que dire des composés B' et B.

**1.3.** Une deuxième prise d'essai du composé B est oxydée par une grande quantité de permanganate de potassium acidifié. Ce deuxième degré d'oxydation ménagée aboutit à l'acide 2méthyl butanoïque. Donner les formules semi développées des corps B et B' et écrire l'équation de ce deuxième degré d'oxydation ménagée.

On donne le couple $MnO_4^-/Mn^{2+}$ .

**2.** Etude du composé C.

En présence du chlorure de thionyle, on peut transformer le corps C en chlorure d'acyle C'. L'action de C' sur la methylamine donne naissance à la N-méthylethane amide.

Donner les formules semi développées des différents corps cités et en déduire le nom et la formule semi développée du corps C.

**3.** Indiquer le nom et la formule semi développée de l'ester A.

**4.** L'action de B sur C permet d'obtenir A, mais la réaction est limitée.

Pour la rendre complète un élève propose d'utiliser un catalyseur (ion hydronium par exemple) et un autre de remplacer le corps C par le corps C'. Qui a raison ? Pourquoi?
""", r"""
**1.1.** B' donne un précipité jaune avec la DNPH : c'est un aldéhyde ou une cétone (composé carbonylé).

**1.2.** B' réagit avec la liqueur de Fehling : c'est un aldéhyde, et le composé B est un alcool primaire.

**1.3.** L'acide obtenu est l'acide 2-méthylbutanoïque $CH_3-CH_2-CH(CH_3)-COOH$ ; donc :
- B : $CH_3-CH_2-CH(CH_3)-CH_2-OH$, 2-méthylbutan-1-ol ;
- B' : $CH_3-CH_2-CH(CH_3)-CHO$, 2-méthylbutanal.

Demi-équations : $MnO_4^- + 8H^+ + 5e^- \rightleftharpoons Mn^{2+} + 4H_2O$ et $R-CHO + H_2O \rightleftharpoons R-COOH + 2H^+ + 2e^-$ (avec $R = CH_3-CH_2-CH(CH_3)-$). On multiplie la première par 2 et la seconde par 5 puis on fait la somme :
$$2MnO_4^- + 6H^+ + 5\,CH_3-CH_2-CH(CH_3)-CHO \rightarrow 2Mn^{2+} + 3H_2O + 5\,CH_3-CH_2-CH(CH_3)-COOH$$

**2.** Chlorure de thionyle : $SOCl_2$ ; méthylamine : $CH_3-NH_2$ ; N-méthyléthanamide : $CH_3-CO-NH-CH_3$ ; le chlorure d'acyle C' est donc $CH_3-COCl$ (chlorure d'éthanoyle) et le corps C est l'acide éthanoïque $CH_3-COOH$.

**3.** L'ester A : $CH_3-COO-CH_2-CH(CH_3)-CH_2-CH_3$, éthanoate de 2-méthylbutyle.

**4.** C'est l'élève qui a proposé de remplacer C par C' qui a raison : avec le chlorure d'acyle, la réaction devient rapide et totale (et exothermique). Un catalyseur ne fait qu'accélérer la réaction, sans modifier sa limite.
""", ORG, "fichier", note="Justification de 4 complétée (rôle du catalyseur).")

_add("bac-d-2006-sc-pc-ex3", r"""
**Exercice 3**

Un solide S de masse m=200g peut glisser sans frottement le long de l'axe $(O;\vec{i})$ horizontal. Ce solide est attaché à l'une des extrémités d'un ressort dont la raideur K=20N/m ; l'autre extrémité du ressort est fixée rigidement.

*Figure : ressort horizontal fixé au mur, solide S en O, axe $(O;\vec{i})$*

**1.** Etablir l'équation différentielle caractérisant le mouvement.

**2.** On tire le solide à partir de sa position d'équilibre d'une longueur de 4cm puis on l'abandonne avec une vitesse initiale de 0,4m/s à la date t=0s.

**2.1.** Calculer la pulsation et la fréquence du mouvement.

**2.2.** Donner l'équation horaire du mouvement.

**3.** Montrer que le système {ressort-solide S} est conservatif et calculer son énergie mécanique.

**4.** Calculer la vitesse du solide S lorsque x=3cm.
""", r"""
**1.** $\vec{P} + \vec{T} + \vec{R} = m\vec{a}$ ; la projection suivant l'axe $(O\ ;\ \vec{i})$ donne $-T = ma \Rightarrow -Kx = m\ddot{x}$, soit $\ddot{x} + \dfrac{K}{m}x = 0$. On pose $\omega^2 = \dfrac{K}{m}$ : $\ddot{x} + \omega^2x = 0$ est l'équation différentielle d'un mouvement rectiligne sinusoïdal.

**2.1.** La pulsation : $\omega = \sqrt{\dfrac{K}{m}} = \sqrt{\dfrac{20}{0{,}2}} = 10\ \text{rad/s}$ ; la fréquence : $N = \dfrac{\omega}{2\pi} = \dfrac{5}{\pi} \approx 1{,}59\ \text{Hz}$.

**2.2.** $x = X_m\cos(\omega t + \varphi)$ et $V = -\omega X_m\sin(\omega t + \varphi)$. Conditions initiales : $x_0 = 4 \times 10^{-2}\ \text{m}$ et $V_0 = 0{,}4\ \text{m/s}$ (vitesse prise dans le sens de $\vec{i}$).

Conservation de l'énergie entre $t = 0$ et une élongation maximale : $\dfrac{1}{2}KX_m^2 = \dfrac{1}{2}Kx_0^2 + \dfrac{1}{2}mV_0^2 \Rightarrow X_m = \sqrt{x_0^2 + \dfrac{V_0^2}{\omega^2}} = \sqrt{(4 \times 10^{-2})^2 + (4 \times 10^{-2})^2} = 4\sqrt{2} \times 10^{-2} \approx 5{,}66 \times 10^{-2}\ \text{m}$.

$\cos\varphi = \dfrac{x_0}{X_m} = \dfrac{\sqrt{2}}{2}$ et $-\omega X_m\sin\varphi = V_0 > 0 \Rightarrow \sin\varphi < 0$, donc $\varphi = -\dfrac{\pi}{4}$.

L'équation horaire : $x = 5{,}66 \times 10^{-2}\cos\left(10t - \dfrac{\pi}{4}\right)$ (en m).

**3.** Le système {ressort-solide S} est conservatif, car les frottements sont négligeables : $\vec{P}$ et $\vec{R}$ ne travaillent pas (perpendiculaires au déplacement) et seule la tension du ressort, force intérieure conservative, travaille. Son énergie mécanique :
$$E_m = \frac{1}{2}KX_m^2 = \frac{1}{2}Kx_0^2 + \frac{1}{2}mV_0^2 = 0{,}5 \times 20 \times (4 \times 10^{-2})^2 + 0{,}5 \times 0{,}2 \times 0{,}4^2 = 3{,}2 \times 10^{-2}\ \text{J}$$

**4.** La vitesse du solide est donnée par $V = \pm\omega\sqrt{X_m^2 - x^2}$ ; si $x = 3\ \text{cm}$ :
$$V = \pm 10\sqrt{32 \times 10^{-4} - 9 \times 10^{-4}} \approx \pm 0{,}48\ \text{m/s}$$
""", OSC, "fichier", note="Écart corrigé : le fichier ignore la vitesse initiale 0,4 m/s (il prend Xm = 4 cm et φ = 0, d'où Em = 16.10^-3 J et V = 0,26 m/s) ; avec V0 = 0,4 m/s dans le sens de i, Xm = 4√2 cm, φ = −π/4, Em = 3,2.10^-2 J et V = 0,48 m/s.")

_add("bac-d-2006-sc-pc-ex4", r"""
**Exercice 4**

**1.** Le nucléide $^{238}_{94}Pu$ est émetteur α qui donne un isotope de l'uranium.

Sa période radioactive est T=86,4ans.

**1.1.** Ecrire l'équation bilan de la réaction nucléaire correspondante.

**1.2.** Rappeler la loi de décroissance radioactive. Définir la période ou demi-vie et en déduire la constante radioactive λ .

**1.3.** On rappelle que l'activité d'un échantillon radioactif est égale au nombre de désintégrations par unité de temps. Donner une relation entre l'activité A, la période T et le nombre N de noyaux présents dans l'échantillon.

*Figure : carré PQRS, vitesse $\vec{V_0}$ en S dirigée de S vers P*

**2.** Les particules α émises pénètrent en S avec une vitesse $\vec{V_0}$ dans un champ magnétique uniforme $\vec{B}$ s'exerçant dans un carré PQRS de 6cm de coté (Voir fig).

**2.1.** Donner le sens du vecteur $\vec{B}$ pour que les particules sortent du champ au point R.

**2.2.** Déterminer la nature du mouvement des particules dans le champ $\vec{B}$ .

**2.3.** Calculer la valeur de la vitesse au point de sortie R.

A.N : $m_p = m_n = 1,67.10^{-27}kg$ ; $e = 1,6.10^{-19}C$ ; $B = 0,1T$
""", r"""
**1.1.** $^{238}_{94}Pu \rightarrow {}^4_2He + {}^{234}_{92}U$

**1.2.** La loi de décroissance radioactive : $N(t) = N_0e^{-\lambda t}$.

La période (demi-vie) T d'un échantillon de noyaux radioactifs est la durée nécessaire pour que, statistiquement, la moitié des noyaux radioactifs présents dans l'échantillon se désintègrent. À $t = T$, $N = \dfrac{N_0}{2}$ :
$$\frac{N_0}{2} = N_0e^{-\lambda T} \Rightarrow \frac{1}{2} = e^{-\lambda T} \Rightarrow -\ln 2 = -\lambda T \Rightarrow \lambda = \frac{\ln 2}{T}$$
A.N. : $\lambda = \dfrac{0{,}693}{86{,}4} \approx 8{,}0 \times 10^{-3}\ \text{an}^{-1}$.

**1.3.** L'activité : $A = -\dfrac{dN}{dt} = \lambda N_0e^{-\lambda t} = \lambda N$ (1) ; or $\lambda = \dfrac{\ln 2}{T}$, on remplace dans (1) : $A = \dfrac{\ln 2}{T}N$.

**2.1.** Pour que les particules α (positives) entrant en S vers P soient déviées vers R, la force magnétique en S doit être dirigée de S vers R ; la règle de la main droite donne $\vec{B}$ sortant du plan de la figure.

**2.2.** $\vec{F}_m = m\vec{a}$.
- Projection sur la tangente $\vec{\tau}$ : $0 = ma_t \Rightarrow a_t = 0$, le mouvement est uniforme.
- Projection sur la normale $\vec{n}$ : $F_m = qV_0B = m\dfrac{V_0^2}{R} \Rightarrow R = \dfrac{mV_0}{qB} = cste$, le mouvement est circulaire.

Le mouvement est circulaire uniforme.

**2.3.** *Complément BacUp (non officiel).* Le fichier s'arrête à cette question. Le mouvement étant uniforme, la vitesse en R est égale à $V_0$. La particule entre en S perpendiculairement à SR et sort en R : la trajectoire est un demi-cercle de diamètre $SR = 6\ \text{cm}$, donc $R = 3\ \text{cm}$. Avec $q = 2e$ et $m = 4m_p$ :
$$V_R = V_0 = \frac{qBR}{m} = \frac{2 \times 1{,}6 \times 10^{-19} \times 0{,}1 \times 3 \times 10^{-2}}{4 \times 1{,}67 \times 10^{-27}} \approx 1{,}44 \times 10^5\ \text{m/s}$$
""", NUC, "fichier", chapitres=[MCU], note="La question 2.3, inachevée dans le fichier, est complétée ; λ est calculé en an^-1.")


# ═══════════════════════════════ C 2006 — session normale ═════════════════════
# Recueil IPN « Corrigé des sujets du baccalauréat 7e C 2002-2012 »
# (PC_C_recueil_2002-2012_corrige.pdf, p. 74-78), sans restriction d'usage →
# corrigés transcrits ; erreurs du fichier corrigées et notées.

_add("bac-c-2006-sn-pc-ex1", r"""
**Exercice 1**

On mélange dans un Becher un volume $V_1 = 50mL$ d'une solution d'iodure de potassium $(K^+ + I^-)$ de concentration molaire $C_1 = 5.10^{-3} mol/L$ et un volume $V_2 = 75mL$ de peroxodisulfate de potassium $(2K^+ + S_2O_8^{2-})$ de concentration molaire $C_2 = 2.10^{2-} mol/L$ . La solution dévient progressivement jaunâtre à cause de la formation du diiode $I_2$ . On donne les potentiels standard des couples redox intervenant dans la réaction : $E_{S_2O_8^{2-}/SO_4^{2-}} = 2,1V$ ; $E_{I_2/I^-} = 0,54V$

*Figure : courbe $[I_2]$ en $10^{-4} mol/L$ en fonction de t (mn), t de 0 à 60 mn, $[I_2]$ de 0 à 10, avec une tangente tracée*

**1.** Ecrire les demi équations électroniques et l'équation bilan de la réaction.

**2.** Calculer les concentrations initiales des ions iodure $[I^-]_0$ et peroxodisulfate $[S_2O_8^{2-}]_0$ .

En déduire le réactif limitant. (1 pt)

**3.** On étudie la vitesse de formation du diiode $I_2$ en fonction du temps ; pour cela on opère des prélèvements du milieu réactionnel à différents instants t qu'on refroidit immédiatement. L'ensemble des résultats donne la courbe de variation du diiode en fonction du temps.

*D'après le corrigé :* la tangente à la courbe au point d'abscisse $t = 20\ \text{mn}$ a pour coefficient directeur environ $1{,}9 \times 10^{-5}\ \text{mol/L/mn}$ ; la courbe atteint $[I_2] = 5 \times 10^{-4}\ \text{mol/L}$ vers $t = 12{,}5\ \text{mn}$.

**3.1.** Pourquoi refroidit-on les prélèvements ? (0,25pt)

**3.2.** Calculer la vitesse moyenne de formation du diiode entre les instants $t_1 = 10mn$ et $t_2 = 55mn$ . (0,5pt)

**3.3.** Définir la vitesse instantanée de formation du diiode et la calculer à l'instant t = 20mn en déduire la vitesse de disparition de l'ion iodure à cet instant.(0,75pt)

**3.4.** Calculer le temps de la demi réaction.

""", r"""
**1.** Les demi-équations électroniques :
$$S_2O_8^{2-} + 2e^- \rightleftharpoons 2SO_4^{2-} \quad ; \quad 2I^- \rightleftharpoons I_2 + 2e^-$$
L'équation-bilan : $2I^- + S_2O_8^{2-} \rightarrow I_2 + 2SO_4^{2-}$.

**2.** Le volume du mélange est $V = V_1 + V_2 = 125\ \text{mL}$. La concentration $C_2$, mal imprimée dans l'énoncé, est lue $C_2 = 2 \times 10^{-3}\ \text{mol/L}$ (valeur cohérente avec la courbe et retenue par le corrigé).
$$[I^-]_0 = \frac{C_1V_1}{V} = \frac{5 \times 10^{-3} \times 50}{125} = 2 \times 10^{-3}\ \text{mol/L} \quad ; \quad [S_2O_8^{2-}]_0 = \frac{C_2V_2}{V} = \frac{2 \times 10^{-3} \times 75}{125} = 1{,}2 \times 10^{-3}\ \text{mol/L}$$
Comme $\dfrac{[S_2O_8^{2-}]_0}{1} > \dfrac{[I^-]_0}{2}$, c'est $I^-$ qui est le réactif limitant.

**3.1.** On refroidit les prélèvements pour arrêter (bloquer) la réaction avant le dosage.

**3.2.** On utilise les deux points d'abscisses $t_1$ et $t_2$ de la courbe ($[I_2]_1 \approx 4{,}5 \times 10^{-4}\ \text{mol/L}$ et $[I_2]_2 \approx 9{,}7 \times 10^{-4}\ \text{mol/L}$) :
$$V_m = \frac{[I_2]_2 - [I_2]_1}{t_2 - t_1} \approx \frac{(9{,}7 - 4{,}5) \times 10^{-4}}{45} \approx 1{,}2 \times 10^{-5}\ \text{mol/L/mn}$$

**3.3.** La vitesse instantanée de formation de $I_2$ est la dérivée de sa concentration par rapport au temps, $V_{I_2} = \dfrac{d[I_2]}{dt}$ ; elle correspond au coefficient directeur de la tangente à la courbe au point d'abscisse $t = 20\ \text{mn}$ :
$$V_{I_2} = \frac{[I_2]_B - [I_2]_A}{t_B - t_A} \approx 1{,}9 \times 10^{-5}\ \text{mol/L/mn}$$
Vitesse de disparition de $I^-$ : d'après l'équation-bilan, $\dfrac{V(I^-)}{2} = \dfrac{V(I_2)}{1} \Rightarrow V(I^-) = 2V(I_2) \approx 3{,}8 \times 10^{-5}\ \text{mol/L/mn}$.

**3.4.** $[I_2]_\infty = \dfrac{[I^-]_0}{2} = 10^{-3}\ \text{mol/L}$ ; la demi-réaction correspond à $[I_2] = 5 \times 10^{-4}\ \text{mol/L}$, atteinte d'après la courbe à $t_{1/2} \approx 12{,}5\ \text{mn}$.
""", CIN, "fichier", note="L'énoncé source imprime « C2 = 2.10^2- mol/L » ; le corrigé utilise C2 = 2.10^-3 mol/L. Le fichier donne Vm ≈ 1,2.10^-4, V(I2) ≈ 1,9.10^-4 et V(I-) ≈ 3,73.10^-4 mol/L/mn alors que la courbe est graduée en 10^-4 mol/L et ne dépasse pas 10.10^-4 mol/L : les vitesses sont dix fois plus petites (1,2.10^-5 ; 1,9.10^-5 ; 3,8.10^-5 mol/L/mn).")

_add("bac-c-2006-sn-pc-ex2", r"""
**Exercice 2**

On considère les composés suivants :

$(A_1)$ : $CH_3-CH_2-CH_2-CH_2OH$ ; $(A_2)$ : $CH_3-C(CH_3)OH-CH_3$ ; $(A_3)$ : $CH_3-CH(OH)-CH_2-CH_3$ ; $(A_4)$ : $CH_3-CH(CH_3)-CH_2OH$ .

**1.** Préciser les noms et les classes de ces alcools

**2.** Quelles sont les fonctions des produits obtenus par oxydation ménagée des alcools précédents qui peuvent subir cette oxydation.

**3.** Ecrire l'équation de la réaction d'oxydation ménagée du composé $(A_3)$ avec le permanganate de potassium. On donne le couple $MnO_4^-/Mn^{2+}$ .

**4.** On obtient un composé (E)en faisant réagir l'acide propanoïque avec le composé $(A_1)$ . Ecrire l'équation de la réaction et préciser son nom, ses caractéristiques ainsi que le nom du composé (E).(0,5pt)

""", r"""
**1.** Les noms et les classes des alcools :
- $A_1$ : butan-1-ol (alcool primaire) ;
- $A_2$ : 2-méthylpropan-2-ol (alcool tertiaire) ;
- $A_3$ : butan-2-ol (alcool secondaire) ;
- $A_4$ : 2-méthylpropan-1-ol (alcool primaire).

**2.**
- $A_1$ et $A_4$ étant des alcools primaires, leur oxydation ménagée donne d'abord des aldéhydes, puis des acides carboxyliques.
- $A_3$ est un alcool secondaire qui s'oxyde en une seule étape pour donner une cétone.
- $A_2$ ne s'oxyde pas (oxydation ménagée) car il est tertiaire.

**3.** Équation d'oxydation ménagée du composé $A_3$ par l'ion permanganate :
$$CH_3-CHOH-CH_2-CH_3 \rightleftharpoons CH_3-CO-CH_2-CH_3 + 2H^+ + 2e^-$$
$$MnO_4^- + 8H^+ + 5e^- \rightleftharpoons Mn^{2+} + 4H_2O$$
Équation-bilan :
$$5CH_3-CHOH-CH_2-CH_3 + 2MnO_4^- + 6H^+ \rightarrow 5CH_3-CO-CH_2-CH_3 + 2Mn^{2+} + 8H_2O$$

**4.** $CH_3-CH_2-CH_2-CH_2OH + CH_3-CH_2-COOH \rightleftharpoons CH_3-CH_2-COO-CH_2-CH_2-CH_2-CH_3 + H_2O$

Cette réaction est une estérification ; elle est lente, limitée et athermique. Le nom de l'ester E est le propanoate de butyle.
""", ORG, "fichier")

_add("bac-c-2006-sn-pc-ex3", r"""
**Exercice 3 (4pt) On néglige les frottements**

On fixe l'une des extrémités d'un ressort à spires non jointives de raideur K et de masse négligeable comme l'indique la figure.

Le ressort s'allonge de $\Delta l = 2cm$ lorsqu'on suspend à son autre extrémité une masse ponctuelle m=400g.

*Figure : ressort vertical fixé en haut, allongement Δl, masse ponctuelle en O ; axe x vertical vers le bas*

**1.** Calculer la valeur de la constante de raideur K du ressort.

**2.** Le point matériel effectue des oscillations et à un instant t quelconque ce point matériel a pour abscisse x et pour vitesse V.

On prend pour origine des énergies potentielles de pesanteur le plan horizontal passant par l'origine O des abscisses et pour origine des énergies potentielles élastiques l'énergie potentielle du ressort lorsqu'il n'est ni comprimé ni allongé.

**2.1.** Exprimer l'énergie potentielle de pesanteur $E_{pp}$ en fonction de m, g et x.

**2.2.** Exprimer l'énergie potentielle élastique du ressort $Ep_e$ en fonction de m, g, x et K.

**3.** Exprimer l'énergie mécanique $E_m$ du système (ressort-masse-terre) en fonction de m, g, x, V et K. (0,75pt)

**4.** Déterminer la nature du mouvement et écrire son équation horaire si à l'instant t=0, $x_0 = 0$ et $V_0 = -2m/s$ . (1pt)

**5.** Calculer la valeur de $E_m$ ,

""", r"""
**1.** À l'équilibre : $\sum \vec{F}_{ext} = \vec{0} \Leftrightarrow \vec{P} + \vec{T_0} = \vec{0} \Rightarrow P - T_0 = 0 \Rightarrow mg = K\Delta\ell$, soit $K = \dfrac{mg}{\Delta\ell} = \dfrac{0{,}4 \times 10}{0{,}02} = 200\ \text{N/m}$.

**2.1.** L'axe Ox étant orienté vers le bas et l'origine des énergies potentielles de pesanteur prise en O : $E_{pp} = -mgx$.

**2.2.** L'allongement du ressort est $\Delta\ell + x$ : $E_{pe} = \dfrac{1}{2}K(\Delta\ell + x)^2$, or $\Delta\ell = \dfrac{mg}{K}$, donc :
$$E_{pe} = \frac{1}{2}K\left(x + \frac{mg}{K}\right)^2 = \frac{1}{2}Kx^2 + mgx + \frac{(mg)^2}{2K}$$

**3.** $E_m = E_c + E_{pp} + E_{pe}$, soit $E_m = \dfrac{1}{2}mV^2 + \dfrac{1}{2}Kx^2 + \dfrac{(mg)^2}{2K}$.

**4.** Le système étant conservatif, $E_m = \text{cte} \Rightarrow \dfrac{dE_m}{dt} = 0 \Rightarrow maV + KVx = 0 \Rightarrow a + \dfrac{K}{m}x = 0$.

C'est l'équation différentielle d'un mouvement rectiligne sinusoïdal de pulsation $\omega = \sqrt{\dfrac{K}{m}} = \sqrt{\dfrac{200}{0{,}4}} = 10\sqrt{5}\ \text{rad/s}$, d'équation horaire $x = x_m\cos(\omega t + \varphi)$.

Conditions initiales : à $t = 0$, $x_0 = x_m\cos\varphi = 0$ et $V_0 = -\omega x_m\sin\varphi = -2\ \text{m/s}$, donc $\varphi = \dfrac{\pi}{2}$ et $x_m = \dfrac{2}{\omega} \approx 9 \times 10^{-2}\ \text{m}$.

Soit $x = 9 \times 10^{-2}\cos\left(10\sqrt{5}\,t + \dfrac{\pi}{2}\right)$ (en m).

**5.** Comme $E_m = \text{cte}$ : $E_m = E_{m0} = \dfrac{1}{2}mV_0^2 + \dfrac{1}{2}Kx_0^2 + \dfrac{(mg)^2}{2K} = \dfrac{1}{2} \times 0{,}4 \times 4 + 0 + \dfrac{4^2}{400} = 0{,}84\ \text{J}$.
""", OSC, "fichier", chapitres=[CH], note="Le fichier numérote 4 les réponses aux questions 3 et 4 ; la numérotation de l'énoncé est suivie. L'énoncé ne donne pas g ; le corrigé prend g = 10 m/s².")

_add("bac-c-2006-sn-pc-ex4", r"""
**Exercice 4**

**1.** On considère un solénoïde formé de 800 spires par mètre parcouru par un courant de 5.10-2A.

*Figure : fig1 — section circulaire du solénoïde parcourue par le courant I, avec une bobine plate carrée en son centre*

**1.1.** Faire le schéma du solénoïde en précisant un sens pour le courant, et donner les caractéristiques du champ magnétique crée par ce courant en son centre C. On donne : $\mu_0 = 4\pi.10^{-7}$ S.I

**1.2.** Déterminer l'angle de déviation d'une petite aiguille aimantée sur pivot placée en son centre si l'axe Δ du solénoïde est perpendiculaire au méridien magnétique (schéma obligatoire).

*Figure : fig2 — circuit : GBF aux bornes A et D ; résistance R entre A et C, bobine (L,r) entre C et D ; C relié à la masse ; voie 1 en A, voie 2 en D*

**2.** L'aiguille aimantée est retirée et remplacée par une bobine plate carrée de coté 8cm, comportant 100 spires. Le solénoïde est traversé par un courant variable $i = 2.10^{-1}\cos(100\pi t + \frac{\pi}{2})$

**2.1.** Donner les expressions du flux magnétique à travers la bobine et de la force électromagnétique induite en fonction du temps et déterminer leurs valeurs maximales fig 1.

*Figure : fig3 — courbe $u_{AC}$ (mV) en fonction de t (ms) : dents de scie, montée linéaire de 0 à 15 mV entre 0 et 30 ms, retour à 0 à 40 ms, nouvelle montée jusqu'à 15 mV à 70 ms, retour à 0 à 80 ms*

**2.2.** Que détecte un oscilloscope branché aux bornes de la bobine en circuit ouvert. Donner l'allure de cette courbe pour t [?] [0;20ms].

**3.** On réalise le montage de la fig 2 qui comporte le solénoïde précédent de résistance r = 4Ω et d'inductance L = 0,1 H monté en série avec un dipôle ohmique de résistance R = 10 Ω. Le circuit est alimenté par un générateur de tension délivrant des signaux triangulaires.

On observe sur la voie 1 la courbe de la fig 3. Trouver les expressions de la tension $U_{CD}$ aux bornes de la bobine visualisée sur la voie 2. (1pt)

""", r"""
**1.1.** Caractéristiques du champ $\vec{B}$ au centre du solénoïde :
- origine : le centre C (milieu du solénoïde) ;
- direction : l'axe Δ du solénoïde ;
- sens : donné par la règle de la main droite (il sort par la face Nord) ;
- intensité : $B_S = \mu_0nI = 4\pi \times 10^{-7} \times 800 \times 5 \times 10^{-2} \approx 5{,}03 \times 10^{-5}\ \text{T}$.

**1.2.** L'axe du solénoïde étant perpendiculaire au méridien magnétique, $\vec{B_S}$ est perpendiculaire à la composante horizontale $\vec{B_H}$ du champ terrestre. L'aiguille s'oriente suivant le champ résultant $\vec{B_S} + \vec{B_H}$ et dévie de l'angle θ tel que :
$$\tan\theta = \frac{B_S}{B_H}$$
L'énoncé ne donne pas $B_H$ ; avec la valeur usuelle $B_H = 2 \times 10^{-5}\ \text{T}$ (retenue par le corrigé), $\tan\theta \approx 2{,}5 \Rightarrow \theta \approx 68{,}3°$.

**2.1.** Expression du flux : $\Phi = NBS\cos\theta$ avec $\theta = (\vec{n}, \vec{B}) = \pi$ (orientation choisie), donc $\Phi = -NBS = -NS\mu_0ni$, avec N = 100 spires et $S = (0{,}08)^2 = 6{,}4 \times 10^{-3}\ \text{m}^2$ :
$$\Phi = -1{,}3 \times 10^{-4}\cos\left(100\pi t + \frac{\pi}{2}\right) \text{ (en Wb)}$$
F.é.m induite : $e = -\dfrac{d\Phi}{dt} = NS\mu_0n\dfrac{di}{dt} \Rightarrow e = -4 \times 10^{-2}\sin\left(100\pi t + \dfrac{\pi}{2}\right)$ (en V).

Valeurs maximales : $\Phi_{max} \approx 1{,}3 \times 10^{-4}\ \text{Wb}$ et $e_{max} \approx 4 \times 10^{-2}\ \text{V}$.

**2.2.** L'oscilloscope détecte la tension u aux bornes de la bobine en circuit ouvert : $u = -e = 4 \times 10^{-2}\sin\left(100\pi t + \dfrac{\pi}{2}\right) = 4 \times 10^{-2}\cos(100\pi t)$. La période est $T = 20\ \text{ms}$ : l'intervalle [0 ; 20 ms] correspond à une période.

| t | 0 | T/4 | T/2 | 3T/4 | T |
|---|---|---|---|---|---|
| u (10⁻² V) | 4 | 0 | −4 | 0 | 4 |

La courbe est une sinusoïde (cosinusoïde) d'amplitude $4 \times 10^{-2}\ \text{V}$ et de période 20 ms.

**3.** La tension aux bornes de la résistance a pour expression $u_{AC} = Ri$ ; celle aux bornes de la bobine s'écrit $u_{DC} = ri + L\dfrac{di}{dt}$.

Avec $i = \dfrac{u_{AC}}{R} \Rightarrow \dfrac{di}{dt} = \dfrac{1}{R}\dfrac{du_{AC}}{dt}$, soit $u_{DC} = \dfrac{r}{R}u_{AC} + \dfrac{L}{R}\dfrac{du_{AC}}{dt}$.
- Sur [0 ; 30 ms] : $u_{AC} = at + b$ avec $a = \dfrac{du_{AC}}{dt} = \dfrac{15 \times 10^{-3}}{30 \times 10^{-3}} = 0{,}5\ \text{V/s}$ et $b = 0$, donc $u_{AC} = 0{,}5t$, soit $u_{DC} = 0{,}2t + 5 \times 10^{-3}$ (en V).
- Sur [30 ; 40 ms] : $u_{AC} = a't + b'$ avec $a' = -1{,}5\ \text{V/s}$ et $b' = 6 \times 10^{-2}\ \text{V}$, donc $u_{AC} = -1{,}5t + 6 \times 10^{-2}$, soit $u_{DC} = -0{,}6t + 9 \times 10^{-3}$ (en V).
""", IND, "fichier", chapitres=[LAP], note="L'énoncé ne donne pas la composante horizontale du champ terrestre ; la déviation θ = 68,3° du fichier correspond à BH = 2.10^-5 T. Les schémas (solénoïde, aiguille, courbe de u) sont décrits en mots.")

_add("bac-c-2006-sn-pc-ex5", r"""
**Exercice 5**

**1.** On réalise le circuit de la figure 1. Le générateur G délivre une tension alternative sinusoïdale de fréquences N variables et de valeur maximale constante. Le circuit renferme une bobine d'inductance L et de résistance interne r, un condensateur de capacité C et un dipôle ohmique de résistance R. Un oscillographe est branché comme indiqué sur la figure 1 ; il donne l'oscillogramme (fig 2).

*Figure : figure 1 — circuit série P, condensateur C, bobine (L, r), point N, résistance R, point M, alimenté par le GBF ; voie 2 en P, voie 1 en N*

*Figure : fig 2 — oscillogramme de deux sinusoïdes, voie 1 et voie 2 ; sensibilités 2V et 2,5ms par division*

**1.1.** Préciser la valeur maximale de chaque tension visualisée, et calculer la fréquence $N_1$ du générateur.

**1.2.** Quelle est, des deux tensions, celle qui est en avance sur l'autre. Déterminer le déphasage (φ de l'intensité par rapport à la tension d'alimentation. Donner l'expression de cosφ en fonction de R, r, l et la valeur de la tension efficace U aux bornes du générateur.(1pt)

**1.3.** L'ampèremètre indique une intensité égale à 59mA calculer R et r.(1pt)

**2.** On retire l'oscillographe et on branche dans le circuit, trois voltmètres $V_1$ , $V_2$ et $V_3$ comme l'indique la fig3: On trouve respectivement les tensions : $U_1 = 4,38V$ , $U_2 = 0,57V$ et $U_3 = 4,95V$

*Figure : fig3 — circuit série P, C, (L, r), N, R, M avec le GBF et l'ampèremètre A ; voltmètre $V_2$ entre P et N, $V_1$ entre N et M, $V_3$ aux bornes du GBF*

Montrer que, dans ces conditions, le circuit est le siège d'une résonance d'intensité. Quelle est l'indication de l'ampèremètre A ? Donner l'expression de la fréquence $N_2$ du générateur.

**3.** On enlève le conducteur ohmique ; le circuit est toujours alimenté par le même générateur, pour une fréquence $N = N_3 = 55,7Hz$ on constate que les tensions efficaces aux bornes du condensateur, aux bornes de la bobine et aux bornes de l'ensemble du circuit sont égales.

Faire la construction de Fresnel correspondante et préciser la nature du circuit. En déduire les valeurs de L, C et $N_2$ .

""", r"""
**1.1.** Les valeurs des tensions maximales : $U_{m_R} = 2{,}5 \times 2 = 5\ \text{V}$ et $U_m = 3{,}5 \times 2 = 7\ \text{V}$.

La période : $T = 8 \times 2{,}5 \times 10^{-3} = 2 \times 10^{-2}\ \text{s} \Rightarrow N_1 = \dfrac{1}{T} = 50\ \text{Hz}$.

**1.2.** $u_R$ (image de l'intensité) est en avance de phase sur u, car $u_R(t)$ passe par son maximum avant $u(t)$ : le circuit est capacitif.

Phase de i par rapport à u : $|\varphi| = \omega\Delta t \Rightarrow |\varphi| = \dfrac{\pi}{5}$.

Expression de $\cos\varphi$ : $\cos\varphi = \dfrac{R + r}{Z}$ avec $Z = \dfrac{U}{I}$, d'où $\cos\varphi = \dfrac{(R + r)I}{U}$.

**1.3.** $U_R = RI \Rightarrow R = \dfrac{U_R}{I} = \dfrac{U_{m_R}}{I\sqrt{2}} = \dfrac{5}{0{,}059\sqrt{2}} \approx 60\ \Omega$.

$\cos\varphi = \dfrac{(R + r)I}{U} \Rightarrow r = \dfrac{U}{I}\cos\varphi - R = \dfrac{U_m}{I\sqrt{2}}\cos\varphi - R = \dfrac{7}{0{,}059\sqrt{2}}\cos\dfrac{\pi}{5} - 60 \approx 7{,}9\ \Omega$.

**2.** $\vec{u_3} = \vec{u_1} + \vec{u_2} \Rightarrow U_3^2 = U_1^2 + U_2^2 + 2U_1U_2\cos\varphi_1$ (1), où $\varphi_1$ est l'angle entre $\vec{u_1}$ et $\vec{u_2}$.

Or les mesures donnent $U_3 = U_1 + U_2$ ($4{,}38 + 0{,}57 = 4{,}95\ \text{V}$), soit $U_3^2 = U_1^2 + U_2^2 + 2U_1U_2$ (2).

(1) = (2) $\Leftrightarrow \cos\varphi_1 = 1 \Rightarrow \varphi_1 = 0$ : $\vec{u_2}$ est colinéaire à $\vec{u_1}$, donc en phase avec i ; le déphasage φ entre u et i est nul : le circuit est en résonance d'intensité.

L'ampèremètre indique l'intensité efficace maximale : $I_0 = \dfrac{U_3}{R + r} = \dfrac{4{,}95}{60 + 7{,}9} \approx 73\ \text{mA}$.

L'expression de la fréquence à la résonance : $N_2 = \dfrac{1}{2\pi\sqrt{LC}}$.

**3.** Les tensions U, $U_C$ et $U_b$ sont égales, soit $Z = Z_C = Z_b$.

① $Z_C = Z_b \Leftrightarrow \dfrac{1}{C\omega} = \sqrt{r^2 + (L\omega)^2} \Rightarrow \dfrac{1}{C\omega} > L\omega$ : le circuit est capacitif.

② $Z = Z_C$ : $\sqrt{r^2 + \left(L\omega - \dfrac{1}{C\omega}\right)^2} = \sqrt{r^2 + (L\omega)^2}$ ③ $\Leftrightarrow -L\omega = L\omega - \dfrac{1}{C\omega} \Rightarrow 2L\omega = \dfrac{1}{C\omega}$ ④.

En remplaçant $\dfrac{1}{C\omega}$ par $2L\omega$ dans ① : $(2L\omega)^2 = r^2 + (L\omega)^2 \Leftrightarrow 3(L\omega)^2 = r^2 \Rightarrow L = \dfrac{r}{2\pi N_3\sqrt{3}} \approx 13 \times 10^{-3}\ \text{H}$.

D'après ④ : $C = \dfrac{1}{8\pi^2N_3^2L} \approx 3 \times 10^{-4}\ \text{F}$.

Fréquence de résonance : d'après ④, $LC\omega_3^2 = \dfrac{1}{2}$, donc $N_2 = \dfrac{1}{2\pi\sqrt{LC}} = N_3\sqrt{2} \approx 79\ \text{Hz}$.

La construction de Fresnel : le vecteur $rI$ sur l'axe des phases, le vecteur $L\omega I$ perpendiculaire vers le haut et le vecteur $\dfrac{I}{C\omega}$ perpendiculaire vers le bas, deux fois plus long ; le vecteur U fait l'angle φ (négatif) avec l'axe.
""", RLC, "fichier", note="Le fichier donne N2 ≈ 81 Hz avec les valeurs arrondies L = 13 mH et C = 3.10^-4 F ; la relation 2Lω3 = 1/(Cω3) donne exactement N2 = N3√2 ≈ 79 Hz. Les constructions de Fresnel sont décrites en mots.")

# ═══════════════════════════════ C 2006 — session complémentaire ══════════════
# Recueil IPN « Corrigé des sujets du baccalauréat 7e C 2002-2012 »
# (PC_C_recueil_2002-2012_corrige.pdf, p. 81-86), sans restriction d'usage →
# corrigés transcrits ; erreurs du fichier corrigées et notées.

_add("bac-c-2006-sc-pc-ex1", r"""
**Exercice 1**

Par dissolution de chacun des deux acides $A_1H$ et $A_2H$ séparément dans l'eau, on prépare deux solutions $S_1$ et $S_2$ de concentrations molaires respectives $C_1 = 10^{-3} mol/L$ et $C_2 = 72,4.10^{-3} mol/L$ mais de même pH=3 à la température 25°C.

**1.1.** Déterminer la molarité de chacune des solutions $S_1$ et $S_2$ en ions hydroniums.(0.5pt)

**1.2.** L'un de ces deux acides est fort; lequel? Justifier.(0.5pt)

**1.3.** Ecrire pour chacun des acides $A_1H$ et $A_2H$ l'équation de la réaction accompagnant sa dissolution dans l'eau.(0.5pt)

**2.** Déterminer le pKa du couple acide-base auquel appartient l'acide $A_2H$ et en déduire le nom et la formule semi développée de cet acide (voir tableau).

| Couple acid/base | pKa |
|---|---|
| $HCOOH/HCOO^-$ | 3,75 |
| $CH_3COOH/CH_3COO^-$ | 4,75 |
| $C_2H_5COOH/C_2H_5COO^-$ | 4,86 |

**3.1.** A $50cm^3$ de la solution $S_2$ , on ajoute une solution diluée de soude de concentration molaire C.

• Déterminer C sachant que pour atteindre l'équivalence, il a fallu ajouter progressivement $40cm^3$ de cette solution basique.

• Bien que l'on soit à l'équivalence, la solution contient encore des molécules $A_2H$ . Expliquer leur présence et en déduire le caractère de la solution obtenue à l'équivalence.

**3.2.** On utilise maintenant $100cm^3$ de la solution $S_2$ auxquels on ajoute progressivement $40cm^3$ de la solution de soude utilisée précédemment. Déterminer le pH de la solution obtenue.(0,5pt)

""", r"""
**1.1.** Les molarités des solutions $S_1$ et $S_2$ en ions $H_3O^+$ sont : $[H_3O^+]_1 = [H_3O^+]_2 = 10^{-pH} = 10^{-3}\ \text{mol/L}$.

**1.2.** L'acide $A_1H$ est fort car $pH = -\log C_1 = 3$ : il est totalement dissocié. Pour $A_2H$, $-\log C_2 \approx 1{,}14 \neq 3$ : il est faible.

**1.3.** $A_1H + H_2O \rightarrow A_1^- + H_3O^+$ (réaction totale) ; $A_2H + H_2O \rightleftharpoons A_2^- + H_3O^+$ (réaction limitée).

**2.** Les espèces chimiques présentes dans la solution $S_2$ sont : $A_2^-$, $H_3O^+$, $OH^-$, $A_2H$ (et $H_2O$).
- $[H_3O^+] = 10^{-3}\ \text{mol/L}$ et $[OH^-] = 10^{pH - 14} = 10^{-11}\ \text{mol/L}$ ;
- électroneutralité : $[A_2^-] + [OH^-] = [H_3O^+] \Rightarrow [A_2^-] = [H_3O^+] - [OH^-] \approx [H_3O^+] = 10^{-3}\ \text{mol/L}$ ;
- conservation de la matière : $[A_2H] + [A_2^-] = C_2 \Rightarrow [A_2H] = C_2 - [A_2^-] = 72{,}4 \times 10^{-3} - 10^{-3} = 71{,}4 \times 10^{-3}\ \text{mol/L}$.

$$K_a = \frac{[H_3O^+][A_2^-]}{[A_2H]} = \frac{10^{-3} \times 10^{-3}}{71{,}4 \times 10^{-3}} \approx 1{,}4 \times 10^{-5} \Rightarrow pK_a = -\log(1{,}4 \times 10^{-5}) \approx 4{,}85$$
D'après le tableau, l'acide est l'acide propanoïque : $C_2H_5COOH$, soit $CH_3-CH_2-COOH$.

**3.1.** À l'équivalence : $n_a = n_b \Leftrightarrow C_2V_a = CV_b \Rightarrow C = \dfrac{C_2V_a}{V_b} = \dfrac{72{,}4 \times 10^{-3} \times 50}{40} = 90{,}5 \times 10^{-3}\ \text{mol/L}$.

La présence de molécules $A_2H$ à l'équivalence s'explique par la réaction de la base $A_2^-$ avec l'eau : $A_2^- + H_2O \rightleftharpoons A_2H + OH^-$, qui produit une quantité très limitée d'ions $OH^-$, responsables du caractère basique du milieu à l'équivalence.

**3.2.** $V_a = 100\ \text{cm}^3$ et $V_b = 40\ \text{cm}^3$ : $n_b = CV_b = 90{,}5 \times 10^{-3} \times 40 \times 10^{-3} = 3{,}62 \times 10^{-3}\ \text{mol}$ et $n_a = 72{,}4 \times 10^{-3} \times 100 \times 10^{-3} = 7{,}24 \times 10^{-3}\ \text{mol}$, donc $n_b = \dfrac{n_a}{2}$ : c'est la demi-équivalence. La solution ainsi obtenue est une solution tampon de $pH = pK_a \approx 4{,}8$.
""", AB, "fichier")

_add("bac-c-2006-sc-pc-ex2", r"""
**Exercice 2**

On considère un ester E de masse molaire 88g/mol.

**1.** Déterminer la formule brute de cet ester. Donner les formules semi développées et les noms de tous les esters ayant cette formule brute.(1pt)

**2.** Donner les formules semi développées et les noms des acides et alcools qui donnent les différents esters précédents.

**3.** La saponification d'un volume V=15mL de l'ester E par une solution d'hydroxyde de sodium donne un mélange S constitué d'un composé A ayant deux atomes de carbones et un ion carboxylate B.

**3.1.** Déterminer les formules semi développées et les noms du composé A et de l'ion carboxylate B.(0,5pt)

**3.2.** Calculer le rendement r de cette réaction de saponification de l'ester E si le carboxylate de sodium obtenue après filtration et séchage a pour masse m=3,85g.

$r = \frac{n(B)}{n(E)}$ ; C : 12g/mol ; O : 16g/mol ; H : 1g/mol ; Na : 23g/mol ; $\rho_{ester} = 0,41g/mL$

""", r"""
**1.** La formule brute des esters saturés est $C_nH_{2n}O_2$ : $M = 12n + 2n + 32 = 88 \Rightarrow n = \dfrac{88 - 32}{14} = 4$, donc la formule brute est $C_4H_8O_2$.

Les esters ayant cette formule brute sont :
- $HCOO-CH_2-CH_2-CH_3$ : méthanoate de propyle ;
- $HCOO-CH(CH_3)-CH_3$ : méthanoate de 1-méthyléthyle (méthanoate d'isopropyle) ;
- $CH_3-COO-CH_2-CH_3$ : éthanoate d'éthyle ;
- $CH_3-CH_2-COO-CH_3$ : propanoate de méthyle.

**2.**
- Méthanoate de propyle : acide méthanoïque $HCOOH$ et propan-1-ol $CH_3-CH_2-CH_2OH$ ;
- méthanoate de 1-méthyléthyle : acide méthanoïque et propan-2-ol $CH_3-CHOH-CH_3$ ;
- éthanoate d'éthyle : acide éthanoïque $CH_3-COOH$ et éthanol $CH_3-CH_2OH$ ;
- propanoate de méthyle : acide propanoïque $CH_3-CH_2-COOH$ et méthanol $CH_3OH$.

**3.1.** La solution S contient un composé A ayant deux atomes de carbone (l'alcool) et un ion carboxylate : l'ester qui a réagi est l'éthanoate d'éthyle, suivant l'équation :
$$CH_3-COO-CH_2-CH_3 + (Na^+ + OH^-) \rightarrow (CH_3-COO^- + Na^+) + CH_3-CH_2-OH$$
A : $CH_3-CH_2-OH$, éthanol ; B : $CH_3-COO^-$, ion éthanoate.

**3.2.** Le rendement : $r = \dfrac{n(B)}{n(E)}$.

$n(B) = \dfrac{m(B)}{M(B)}$ avec $M(CH_3COONa) = 2 \times 12 + 3 + 32 + 23 = 82\ \text{g/mol}$ : $n(B) = \dfrac{3{,}85}{82} \approx 4{,}7 \times 10^{-2}\ \text{mol}$.

$m(E) = \rho V = 0{,}41 \times 15 = 6{,}15\ \text{g}$, d'où $n(E) = \dfrac{m(E)}{M(E)} = \dfrac{6{,}15}{88} \approx 7 \times 10^{-2}\ \text{mol}$.

Donc $r = \dfrac{4{,}7 \times 10^{-2}}{7 \times 10^{-2}} \approx 67\ \%$.
""", ORG, "fichier", note="Le fichier écrit « HCOO-CH2(CH3)-CH3 » pour le méthanoate d'isopropyle et « éthanoate de d'éthyle » ; formule et nom rétablis.")

_add("bac-c-2006-sc-pc-ex3", r"""
**Exercice 3**

On considère un satellite S de la terre de masse m ayant une orbite circulaire de rayon r dont le centre O est confondu avec le centre de la terre.

*Figure : Terre de centre O et de rayon R, orbite circulaire de rayon r, satellite S, altitude h*

**1.** Donner les caractéristiques de la force de gravitation exercée sur ce satellite.

**2.** Montrer que le mouvement du satellite est circulaire uniforme.

**3.** Trouver l'expression de la vitesse du satellite en fonction de l'accélération de la pesanteur $g_0$ au sol, du rayon R de la terre et du rayon r de l'orbite puis en fonction de la constante de gravitation G, de la masse M de la terre et du rayon r. (0,75pt)

**4.** Ce satellite est géostationnaire :

**4.1.** Préciser le plan de l'orbite(0,25)

**4.2.** A quelle altitude est placé ce satellite.(1pt)

**4.3.** Calculer sa vitesse angulaire et en déduire sa vitesse linéaire.(0,75pt)

**4.4.** Calculer la masse M de la terre.(0,5pt)

A.N : $R = 6400km$ ; $G = 6,67.10^{-11}$ S.I e $g_0 = 9,8m/s^{-2}$ .

""", r"""
**1.** Les caractéristiques de la force de gravitation exercée par la Terre sur le satellite :
- point d'application : le centre de gravité du satellite ;
- direction : la droite qui joint le satellite au centre O de la Terre (normale à la trajectoire) ;
- sens : vers O (centripète) ;
- intensité : $F = \dfrac{GMm}{r^2}$.

**2.** $\sum \vec{F}_{ex} = \vec{P} = m\vec{a} = m(\vec{a_N} + \vec{a_T})$ (car $\vec{F} = \vec{P}$). En projetant :
- sur la tangente : $m\dfrac{dV}{dt} = 0 \Rightarrow V = \text{cte}$ : le mouvement est uniforme ;
- sur la normale : $mg = m\dfrac{V^2}{r}$ (1), donc $g = \dfrac{V^2}{r}$ ; or $g = \dfrac{GM}{r^2}$, d'où $\dfrac{GM}{r^2} = \dfrac{V^2}{r} \Rightarrow r = \dfrac{GM}{V^2} = \text{cte}$ : le mouvement est circulaire.

Le mouvement est circulaire uniforme.

**3.** De l'égalité (1) : $V^2 = rg \Rightarrow V = \sqrt{rg}$ (2), or $g = \dfrac{GM}{r^2}$.

À la surface de la Terre : $g_0 = \dfrac{GM}{R^2} \Rightarrow GM = g_0R^2$ et l'expression de g devient $g = \dfrac{g_0R^2}{r^2}$. En remplaçant dans (2) : $V = R\sqrt{\dfrac{g_0}{r}}$, ou encore $V = \sqrt{\dfrac{GM}{r}}$.

**4.1.** Le satellite géostationnaire est dans le plan de l'équateur.

**4.2.** Le satellite est géostationnaire : $T_{satellite} = T_{Terre}$.
$$T = \frac{2\pi r}{V} = 2\pi r\sqrt{\frac{r}{g_0R^2}} = T_{Terre} \Rightarrow r^3 = \frac{T_{Terre}^2g_0R^2}{4\pi^2} \Rightarrow h = \sqrt[3]{\frac{T_{Terre}^2g_0R^2}{4\pi^2}} - R$$
Avec $T_{Terre} = 86\,400\ \text{s}$ : $h \approx 35\,940\ \text{km}$ (environ 36 000 km).

**4.3.** La projection de $\vec{P} = m\vec{a}$ sur la normale donne $mg = mr\omega^2 \Rightarrow \omega = \sqrt{\dfrac{g}{r}} = \sqrt{\dfrac{g_0R^2}{(R + h)^3}}$, soit $\omega = \dfrac{2\pi}{T_{Terre}} \approx 7{,}27 \times 10^{-5}\ \text{rad/s}$.

$V = (R + h)\omega \approx 3{,}07 \times 10^3\ \text{m/s}$.

**4.4.** *Complément BacUp (non officiel).* $GM = g_0R^2 \Rightarrow M = \dfrac{g_0R^2}{G} = \dfrac{9{,}8 \times (6{,}4 \times 10^6)^2}{6{,}67 \times 10^{-11}} \approx 6 \times 10^{24}\ \text{kg}$.
""", GRAV, "fichier", note="Le fichier ne traite pas la question 4.4 (masse de la Terre), ajoutée par BacUp ; il donne h = 35 954 km.")

_add("bac-c-2006-sc-pc-ex4", r"""
**Exercice 4**

Deux rails parallèles en cuivre sont inclinés d'un angle α sur l'horizontale. Une tige MN de poids P peut glisser sans frottement sur ces rails. Deux butées situées à la base des rails empêchent la tige de quitter le circuit.

Un champ magnétique uniforme $\vec{B}$ orthogonal aux rails et orienté vers le haut, dont le module reste constant, s'exerce entre les deux rails sur une zone de longueur d. Un générateur G impose un courant d'intensité I, constante dans le circuit GMN.

*Figure : rails inclinés d'un angle α sur l'horizontale, tige MN, zone de champ $\vec{B}$ de longueur d, points O et A, générateur G*

**1.** La tige est posée sans vitesse initiale sur les rails dans la zone d'action du champ magnétique.

Quelle est la valeur de l'intensité I débitée par le générateur pour que la tige reste en équilibre? (0,5pt

**2.** Maintenant La tige, lâchée sans vitesse initiale aux extrémités supérieures des rails, commence à subir l'effet du champ magnétique après avoir glissé sur une distance D réglable par déplacement de l'aimant source du champ. L'intensité du courant étant supposée indépendante de la position de la tige MN sur les rails vaut alors 20A.

**2.1.** Exprimer la vitesse de la tige lorsqu'elle pénètre dans le champ.(0,5pt)

**2.2.** Quelle est la valeur minimale de D pour que la tige traverse toute la zone d'action du champ?

**3.** On remplace le générateur par un conducteur ohmique et on rend l'angle nul.

Le dispositif est totalement plongé dans le champ magnétique dont le vecteur reste perpendiculaire aux rails. La tige se déplace sur les rails avec une vitesse constante $\vec{V}$ tout en restant perpendiculaire aux rails.

*Figure : rails horizontaux O et A, tige MN, champ $\vec{B}$ vertical, vitesse $\vec{V}$*

**3.1.** Indiquer sur le schéma, en le justifiant le sens du courant induit qui traverse la tige et calculer sa valeur.

**3.2.** Déterminer les caractéristiques de la force électromagnétique qui s'exerce sur la tige. (0,5 [?]

A.N : Distance entre les rails $l = 5cm$ ; $\alpha = 10°$ ; $d = 5cm$ pour la zone d'action du champ ; $B = 0,02T$ ; Poids de la tige : $P = 0,05N$ ; résistance du circuit ; $r = 0, 2 \Omega$ ; Vitesse $V = 2m/s$

""", r"""
**1.** Pour que la tige soit en équilibre : $\sum \vec{F}_{ex} = \vec{P} + \vec{R_N} + \vec{F} = \vec{0}$, la force de Laplace $\vec{F}$ étant parallèle aux rails et dirigée vers le haut de la pente.

La projection suivant un axe parallèle aux rails, orienté vers le bas, donne $P\sin\alpha - F = 0 \Rightarrow F = P\sin\alpha$, soit $I\ell B = P\sin\alpha$ :
$$I = \frac{P\sin\alpha}{\ell B} = \frac{0{,}05\sin 10°}{5 \times 10^{-2} \times 0{,}02} \approx 8{,}6\ \text{A}$$

**2.1.** Avant d'entrer dans le champ, la tige glisse sans frottement : $a = g\sin\alpha$, $V_0 = 0$ et $V^2 - V_0^2 = 2aD$, d'où $V = \sqrt{2aD} = \sqrt{2gD\sin\alpha}$.

**2.2.** Soit V' la vitesse de la tige à sa sortie du champ. Dans le champ, avec I = 20 A, l'accélération est $a' = \dfrac{mg\sin\alpha - I\ell B}{m}$ (négative, car $I\ell B = 0{,}02\ \text{N} > P\sin\alpha \approx 8{,}7 \times 10^{-3}\ \text{N}$) :
$$V'^2 = 2a'd + V^2 = 2\left(\frac{mg\sin\alpha - I\ell B}{m}\right)d + 2gD\sin\alpha$$
Pour que la tige sorte du champ, il faut que $V'^2 \geq 0$ :
$$D \geq -\left(\frac{mg\sin\alpha - I\ell B}{mg\sin\alpha}\right)d \Rightarrow D_{min} = \frac{I\ell B - P\sin\alpha}{P\sin\alpha}\,d \approx 6{,}5 \times 10^{-2}\ \text{m}$$

**3.1.** Le flux à travers le circuit est $\varphi = BS\cos\alpha'$ avec $\cos\alpha' = 1$ et $S = S_0 - V\ell t$ (la surface du circuit diminue quand la tige avance vers A), soit $\varphi = B(S_0 - V\ell t)$.

La f.é.m induite est $e = -\dfrac{d\varphi}{dt} = BV\ell$ ; le courant induit s'oppose à la diminution du flux (loi de Lenz) et son sens est donné par l'orientation du circuit.

L'intensité du courant induit : $i = \dfrac{BV\ell}{r} = \dfrac{0{,}02 \times 2 \times 0{,}05}{0{,}2} = 10^{-2}\ \text{A}$.

**3.2.** Caractéristiques de la force électromagnétique :
- direction : parallèle aux rails ;
- sens : opposé au sens du déplacement de la tige ;
- intensité : $F = i\ell B = \dfrac{B^2\ell^2V}{r} = 10^{-5}\ \text{N}$.
""", LAP, "fichier", chapitres=[IND], note="Le fichier donne Dmin = 0,06 m ; le calcul donne 6,5.10^-2 m. Il écrit « φ = B(S - Vldt) » pour φ = B(S0 - Vℓt). Les schémas (forces, sens du courant) sont décrits en mots.")

_add("bac-c-2006-sc-pc-ex5", r"""
**Exercice 5 Les questions 1 et 2 sont indépendantes**

**1.** Le nucléide $^{94}_{238}Pu$ qui est émetteur α donne un isotope de l'uranium U. Sa période radioactive est T=86,4ans.

**1.1.** Ecrire l'équation bilan de la réaction nucléaire correspondante.

**1.2.** Rappeler la loi de décroissance radioactive. Définir la période ou demi-vie et en déduire la valeur de la constante radioactive λ.

**1.3.** On rappelle que l'activité d'un échantillon radioactif est égale au nombre de désintégrations par unité de temps. Donner une relation entre l'activité A, la période T et le nombre N de noyaux présents dans l'échantillon.

*Figure : carré PQRS, vitesse $\vec{V_0}$ en S dirigée de S vers P*

**2.** Les particules α émises de charge q=2e pénètrent en S avec une vitesse $\vec{V_0}$ dans un champ magnétique uniforme $\vec{B}$ s'exerçant dans un carré PQRS de 6cm de coté (voir fig).

**2.1.** Donner le sens du vecteur $\vec{B}$ pour que les particules sortent du champ au point R.

**2.2.** Déterminer la nature du mouvement des particules dans le champ $\vec{B}$ .(1pt)

**2.3.** Calculer la valeur de la vitesse au point de sortie R.(1pt)

A.N. : $m_p = m_n = 1,67.10^{-27}kg$ ; $e = 1,6.10^{-19}C$ ; $B = 0,1T$

""", r"""
**1.1.** L'énoncé note le nucléide $^{94}_{238}Pu$ ; il s'agit du plutonium 238 : $^{238}_{94}Pu$ (Z = 94, A = 238).
$$^{238}_{94}Pu \rightarrow {}^4_2He + {}^A_ZU$$
Conservation du nombre de masse et du nombre de charge : $238 = 4 + A \Rightarrow A = 234$ et $94 = 2 + Z \Rightarrow Z = 92$.

Donc $^{238}_{94}Pu \rightarrow {}^4_2He + {}^{234}_{92}U$.

**1.2.** La loi de décroissance : $N(t) = N_0e^{-\lambda t}$.

La période (demi-vie) T est la durée au bout de laquelle le nombre de noyaux radioactifs présents à $t = 0$ est divisé par deux : $N(T) = \dfrac{N_0}{2} \Rightarrow \lambda = \dfrac{\ln 2}{T} = \dfrac{\ln 2}{86{,}4} \approx 8{,}0 \times 10^{-3}\ \text{an}^{-1}$.

**1.3.** $A = -\dfrac{dN}{dt} = \lambda N$, soit $A = N\dfrac{\ln 2}{T}$.

**2.1.** Les particules α entrent en S avec $\vec{V_0}$ dirigée de S vers P et doivent sortir en R : en S, la force magnétique doit être dirigée de S vers R. Avec $q = 2e > 0$, $\vec{B}$ est sortant.

**2.2.** $q\vec{V} \wedge \vec{B} = m\vec{a} \Rightarrow \vec{a} = \dfrac{q}{m}\vec{V} \wedge \vec{B}$ : $\vec{a} \perp \vec{V}$, donc l'accélération tangentielle est nulle et V reste constante ; en projetant sur la normale, $qVB = m\dfrac{V^2}{R}$ donne un rayon $R = \dfrac{mV}{qB}$ constant. Le mouvement est circulaire uniforme.

**2.3.** Théorème de l'énergie cinétique : $\dfrac{mV_R^2}{2} - \dfrac{mV_0^2}{2} = W(\vec{F}) = 0 \Rightarrow V_R = V_0$.

La trajectoire est un demi-cercle de diamètre SR = 6 cm, donc de rayon R = 3 cm. La RFD donne :
$$qV_0B = m\frac{V_0^2}{R} \Rightarrow V_0 = \frac{RqB}{m} = \frac{3 \times 10^{-2} \times 2 \times 1{,}6 \times 10^{-19} \times 0{,}1}{4 \times 1{,}67 \times 10^{-27}} \approx 1{,}44 \times 10^5\ \text{m/s}$$
D'où $V_R = V_0 \approx 1{,}44 \times 10^5\ \text{m/s}$.
""", NUC, "fichier", chapitres=[MCU], note="Le fichier recopie l'erreur de l'énoncé (^94_238 Pu) et trouve ^236_90 U ; la désintégration α du plutonium 238 donne ^234_92 U. Il donne λ = 3,5.10^-3 an^-1 (valeur de log 2/86,4) ; ln 2/86,4 ≈ 8,0.10^-3 an^-1. Il trouve V = 6,68.10^5 m/s ; le calcul avec R = 3 cm donne 1,44.10^5 m/s. Le schéma de la trajectoire est décrit en mots.")

CHECKS = {
    "bac-d-2006-sn-pc-ex1": [
        "close(5*10**-3*50/125, 2*10**-3) and close(2*10**-3*75/125, Rational(12, 10)*10**-3)",
        "abs(N((Rational(97, 10) - Rational(44, 10))*10**-4/45) - Rational(12, 10)*10**-5) < 10**-6 and close(2*Rational(19, 10)*10**-5, Rational(38, 10)*10**-5)",
    ],
    "bac-d-2006-sn-pc-ex2": [
        "abs(N(10**(-Rational(17, 10))) - 2*10**-2) < 10**-4 and abs(N(10**(-Rational(123, 10))) - 5*10**-13) < 2*10**-14",
        "close(2*10**-2*2*24, Rational(96, 100)) and abs(N(10**(-Rational(24, 10))*50*10**-3) - 2*10**-4) < 10**-6",
        "close(3*10**-2*20/(2*10**-2), 30)",
    ],
    "bac-d-2006-sn-pc-ex3": [
        "close(Rational(35, 10)/Rational(1, 2), 7) and close(sqrt(49 - 2*10*Rational(13, 10)*Rational(1, 2)), 6)",
        "abs(N(Rational(2, 10)*(5 + 36/Rational(13, 10))) - Rational(65, 10)) < 0.05",
        "abs(N(10/(2*36*Rational(1, 4))) - Rational(56, 100)) < 0.005 and abs(N(36*sin(pi/3)*Rational(1, 2)/10) - Rational(156, 100)) < 0.005 and close(36*Rational(3, 4)/20, Rational(135, 100))",
        "abs(N((6*sin(pi/3) + sqrt(36*Rational(3, 4) + 20*Rational(65, 100)))/10) - Rational(115, 100)) < 0.005",
    ],
    "bac-d-2006-sn-pc-ex4": [
        "abs(N(4*pi*10**-7*1000/Rational(3, 2)*2) - Rational(168, 100)*10**-3) < 10**-5",
        "abs(N(2*10**-5/tan(pi/3)) - Rational(116, 100)*10**-5) < 10**-7 and abs(N(Rational(116, 100)*10**-5*Rational(3, 2)/(4*pi*10**-7*1000)) - Rational(138, 100)*10**-2) < 10**-4",
        "close(Rational(1, 2)*8*10**-4, 4*10**-4) and close(-8*10**-4*(-250), Rational(2, 10)) and close(-8*10**-4*125, -Rational(1, 10))",
        "close(-250*2*10**-3 + 1, Rational(1, 2)) and close(125*6*10**-3 - Rational(75, 100), 0)",
    ],
    "bac-d-2006-sc-pc-ex1": [
        "close(Rational(724, 10)*10**-3 - 10**-3, Rational(714, 10)*10**-3) and abs(N(10**-6/(Rational(714, 10)*10**-3)) - Rational(14, 10)*10**-5) < 10**-7",
        "abs(N(-log(10**-6/(Rational(714, 10)*10**-3), 10)) - Rational(485, 100)) < 0.01 and abs(N(-log(Rational(724, 10)*10**-3, 10)) - Rational(114, 100)) < 0.01",
        "close(Rational(724, 10)*10**-3*50/40, Rational(905, 10)*10**-3) and close(Rational(905, 10)*10**-3*Rational(4, 100), Rational(724, 10)*10**-3*Rational(1, 10)/2)",
    ],
    "bac-d-2006-sc-pc-ex3": [
        "close(sqrt(20/Rational(2, 10)), 10) and abs(N(5/pi) - Rational(159, 100)) < 0.005",
        "abs(N(sqrt((4*Rational(1, 100))**2 + (Rational(4, 10)/10)**2)) - Rational(566, 10000)) < 0.0001",
        "close(Rational(1, 2)*20*(4*Rational(1, 100))**2 + Rational(1, 2)*Rational(2, 10)*Rational(4, 10)**2, Rational(32, 1000))",
        "abs(N(10*sqrt(32*10**-4 - 9*10**-4)) - Rational(48, 100)) < 0.005",
    ],
    "bac-d-2006-sc-pc-ex4": [
        "abs(N(log(2)/Rational(864, 10)) - 8*10**-3) < 10**-4",
        "abs(N(2*Rational(16, 10)*10**-19*Rational(1, 10)*3*10**-2/(4*Rational(167, 100)*10**-27)) - Rational(144, 100)*10**5) < 500",
    ],
    "bac-c-2006-sn-pc-ex1": [
        "close(5*10**-3*50/125, 2*10**-3) and close(2*10**-3*75/125, Rational(12, 10)*10**-3) and abs(N((Rational(97, 10) - Rational(45, 10))*10**-4/45) - Rational(12, 10)*10**-5) < 10**-6 and close(2*Rational(19, 10)*10**-5, Rational(38, 10)*10**-5)",
    ],
    "bac-c-2006-sn-pc-ex3": [
        "close(Rational(4, 10)*10/Rational(2, 100), 200) and close(sqrt(200/Rational(4, 10)), 10*sqrt(5)) and abs(N(2/(10*sqrt(5))) - 9*Rational(1, 100)) < 0.001 and close(Rational(1, 2)*Rational(4, 10)*4 + 4**2/400, Rational(84, 100))",
    ],
    "bac-c-2006-sn-pc-ex4": [
        "abs(N(4*pi*10**-7*800*5*10**-2) - Rational(503, 100)*10**-5) < 10**-7 and abs(N(atan(Rational(503, 100)/2)*180/pi) - Rational(683, 10)) < 0.1",
        "abs(N(100*Rational(64, 10000)*4*pi*10**-7*800*Rational(2, 10)) - Rational(13, 10)*10**-4) < 2*10**-6 and abs(N(100*Rational(64, 10000)*4*pi*10**-7*800*Rational(2, 10)*100*pi) - 4*10**-2) < 10**-3",
        "close(15*10**-3/(30*10**-3), Rational(1, 2)) and close(Rational(4, 10)*Rational(1, 2), Rational(2, 10)) and close(Rational(1, 10)/10*Rational(1, 2), 5*10**-3) and close(Rational(4, 10)*6*10**-2 - Rational(1, 100)*Rational(15, 10), 9*10**-3)",
    ],
    "bac-c-2006-sn-pc-ex5": [
        "close(Rational(25, 10)*2, 5) and close(Rational(35, 10)*2, 7) and close(1/(8*Rational(25, 10)*10**-3), 50) and abs(N(5/(Rational(59, 1000)*sqrt(2))) - 60) < 0.2 and abs(N(7/(Rational(59, 1000)*sqrt(2))*cos(pi/5) - 60) - Rational(79, 10)) < 0.1",
        "close(Rational(438, 100) + Rational(57, 100), Rational(495, 100)) and abs(N(Rational(495, 100)/(60 + Rational(79, 10))) - Rational(73, 1000)) < 0.0005",
        "abs(N(Rational(79, 10)/(2*pi*Rational(557, 10)*sqrt(3))) - 13*10**-3) < 2*10**-4 and abs(N(1/(8*pi**2*Rational(557, 10)**2*Rational(79, 10)/(2*pi*Rational(557, 10)*sqrt(3)))) - 3*10**-4) < 2*10**-5 and abs(N(Rational(557, 10)*sqrt(2)) - 79) < 0.5",
    ],
    "bac-c-2006-sc-pc-ex1": [
        "close(Rational(724, 10)*10**-3 - 10**-3, Rational(714, 10)*10**-3) and abs(N(10**-6/(Rational(714, 10)*10**-3)) - Rational(14, 10)*10**-5) < 10**-7 and abs(N(-log(Rational(14, 10)*10**-5, 10)) - Rational(485, 100)) < 0.01",
        "close(Rational(724, 10)*10**-3*50/40, Rational(905, 10)*10**-3) and close(Rational(905, 10)*10**-3*40*10**-3, Rational(362, 100)*10**-3) and close(Rational(724, 10)*10**-3*100*10**-3, Rational(724, 100)*10**-3)",
    ],
    "bac-c-2006-sc-pc-ex2": [
        "close((88 - 32)/14, 4) and close(2*12 + 3 + 32 + 23, 82) and abs(N(Rational(385, 100)/82) - Rational(47, 10)*10**-2) < 10**-3 and close(Rational(41, 100)*15, Rational(615, 100)) and abs(N(Rational(385, 100)/82/(Rational(615, 100)/88)) - Rational(67, 100)) < 0.005",
    ],
    "bac-c-2006-sc-pc-ex3": [
        "abs(N(cbrt(86400**2*Rational(98, 10)*(64*10**5)**2/(4*pi**2)) - 64*10**5) - 35940*10**3) < 5*10**4 and abs(N(2*pi/86400) - Rational(727, 100)*10**-5) < 10**-7 and abs(N(Rational(98, 10)*(64*10**5)**2/(Rational(667, 100)*10**-11)) - 6*10**24) < 10**23",
    ],
    "bac-c-2006-sc-pc-ex4": [
        "abs(N(Rational(5, 100)*sin(pi/18)/(5*10**-2*Rational(2, 100))) - Rational(86, 10)) < 0.1 and abs(N((20*Rational(5, 100)*Rational(2, 100) - Rational(5, 100)*sin(pi/18))/(Rational(5, 100)*sin(pi/18))*Rational(5, 100)) - Rational(65, 1000)) < 0.001",
        "close(Rational(2, 100)*2*Rational(5, 100)/Rational(2, 10), 10**-2) and close(10**-2*Rational(5, 100)*Rational(2, 100), 10**-5)",
    ],
    "bac-c-2006-sc-pc-ex5": [
        "close(238 - 4, 234) and close(94 - 2, 92) and abs(N(log(2)/Rational(864, 10)) - 8*10**-3) < 10**-4",
        "abs(N(3*10**-2*2*Rational(16, 10)*10**-19*Rational(1, 10)/(4*Rational(167, 100)*10**-27)) - Rational(144, 100)*10**5) < 10**3",
    ],
}
