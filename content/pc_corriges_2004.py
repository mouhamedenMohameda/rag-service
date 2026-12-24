"""Physique-chimie — corrigés des épreuves de 2004 dont l'énoncé est vérifié
dans content/pc_sujets (le corrigé remplace alors le renvoi « tombé au bac »).

Énoncés : repris tels quels de content/pc_sujets/PC_<série>_2004_<session>.md
(vérifiés contre le PDF du sujet).

Corrigés, selon le fichier PC_<série>_2004_<session>_corrige.pdf servi par le site :
- fichier sans restriction d'usage : corrigé transcrit (``source="fichier"``) ;
  une partie absente est rédigée et marquée « *Complément BacUp (non officiel).* » ;
- fichier dont l'auteur interdit la modification ou l'usage commercial, ou pas de
  fichier : corrigé rédigé par BacUp selon les habitudes des correcteurs
  mauritaniens (``source="bacup"``, marqué « *Corrigé BacUp (non officiel).* ») ;
  le fichier ne sert qu'à vérifier les résultats, ses écarts vont dans ``note``.
Chaque application numérique est refaite dans CHECKS (fin de fichier).

Chargement (après simulation) :
    python scripts/load_enonces.py pc_corriges_2004 --apply
    python scripts/load_corrections.py pc_corriges_2004 --apply
"""

from pc_chapitres import AB, CIN, GRAV, IND, LAP, MCU, OND, OPT, ORG, RLC  # noqa: E402,F401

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


# ═══════════════════════════════ C 2004 — session normale ═════════════════════
# Recueil IPN « Corrigé des sujets du baccalauréat 7e C 2002-2012 »
# (PC_C_recueil_2002-2012_corrige.pdf, p. 39-43), sans restriction d'usage →
# corrigés transcrits ; erreurs du fichier corrigées et notées.

_add("bac-c-2004-sn-pc-ex1", r"""
**Exercice 1 :**

On réalise la réaction d'oxydoréduction entre les couples redox suivants : $I_2/I^-$ et $S_2O_8^{2-}/SO_4^{2-}$ On mélange dans un bêcher à t=0 0,5L d'une solution 0,4mol/L d'iodure de potassium Kl avec 0,5L d'une solution 0,2mol/L de peroxodisulfate de potassium $K_2S_2O_8$ ; on obtient une solution S

**1.** Ecrire l'équation bilan de la réaction entre les couples redox. On donne : $E^0_{I_2/I^-} = 0,55V$ et $E^0_{S_2O_8^{2-}/SO_4^{2-}} = 2,01V$

**2.** Calculer les concentrations initiales des ions iodure $I^-$ et peroxodisulfate $S_2O_8^{2-}$ .

| t(min) | 2,7 | 7,5 | 12 | 18 | 25 | 33 | 40 | 56 |
|---|---|---|---|---|---|---|---|---|
| $V_1(cm^3)$ | 1.1 | 3,2 | 4,8 | 6,2 | 7,4 | 8,4 | 9 | 9,7 |
| $C = [I_2]$ (mol/L) |  |  |  |  |  |  |  |  |

**3.** Le diode formé à différents instants est mis en solution et dosé par un volume $V_1$ d'une solution S'de thiosulfate de sodium $NaS_2O_3$ de concentration molaire $C_1 = 10^{-2} mol/L$ . On opère des prélèvements de $V = 10cm^3$ de la solution S à différents instants. La réaction de formation du diiode dans le prélèvement est arrêtée par refroidissement dans l'eau glacée.

L'équation de ce dosage est $I_2 + 2S_2O_3^{2-} \rightarrow 2I^- + S_4O_6^{2-}$

*Figure : fig1 — courbe $[I_2]$ en $10^{-4} mol.L^{-1}$ en fonction de t (min), de 0 à 5 en ordonnée et de 0 à 50 min en abscisse, croissante, avec une tangente tracée*

**3.1.** Montrer que la concentration du diiode formé à la date t est donnée par la relation $C = \frac{C_1V_1}{2V}$ puis compléter le tableau ci-après:

**3.2.** La courbe représentative de $[I_2] = f(t)$ est donnée par la figure 1.

*D'après le corrigé :* la tangente à la courbe au point d'abscisse $t = 20\ \text{min}$ passe par les points $(0 ; 1{,}5 \times 10^{-3}\ \text{mol/L})$ et $(40\ \text{min} ; 5 \times 10^{-3}\ \text{mol/L})$.

**3.2.1.** Donner la définition de la vitesse instantanée de formation du diiode et calculer sa valeur à t=20min. (0,5pt)

**3.2.2.** Définir la vitesse moyenne de formation du diiode et calculer sa valeur entre $t_1 = 12 min$ et $t_2 = 40min$ .

""", r"""
**1.** Les demi-équations sont : $S_2O_8^{2-} + 2e^- \rightleftharpoons 2SO_4^{2-}$ et $2I^- \rightleftharpoons I_2 + 2e^-$.

L'équation-bilan : $S_2O_8^{2-} + 2I^- \rightarrow 2SO_4^{2-} + I_2$.

**2.** Le volume total est $V = 0{,}5 + 0{,}5 = 1\ \text{L}$ :
$$[I^-]_0 = \frac{C_1V_1}{V} = \frac{0{,}4 \times 0{,}5}{1} = 0{,}2\ \text{mol/L} \quad ; \quad [S_2O_8^{2-}]_0 = \frac{C_2V_2}{V} = \frac{0{,}2 \times 0{,}5}{1} = 0{,}1\ \text{mol/L}$$

**3.1.** D'après l'équation du dosage $I_2 + 2S_2O_3^{2-} \rightarrow 2I^- + S_4O_6^{2-}$ : $\dfrac{n_{I_2}}{1} = \dfrac{n_{S_2O_3^{2-}}}{2}$ or $n_{S_2O_3^{2-}} = C_1V_1$, donc $n_{I_2} = \dfrac{C_1V_1}{2}$.

Comme $C = [I_2] = \dfrac{n_{I_2}}{V}$, il vient $C = \dfrac{C_1V_1}{2V}$. D'où le tableau :

| t (min) | 2,7 | 7,5 | 12 | 18 | 25 | 33 | 40 | 56 |
|---|---|---|---|---|---|---|---|---|
| $V_1$ (cm³) | 1,1 | 3,2 | 4,8 | 6,2 | 7,4 | 8,4 | 9 | 9,7 |
| $C$ ($10^{-3}$ mol/L) | 0,55 | 1,6 | 2,4 | 3,1 | 3,7 | 4,2 | 4,5 | 4,85 |

**3.2.1.** La vitesse de formation de $I_2$ est la dérivée de la concentration de $I_2$ par rapport au temps, $V = \dfrac{d[I_2]}{dt}$ ; elle correspond au coefficient directeur de la tangente à la courbe au point d'abscisse t considérée.

À $t = 20\ \text{min}$ : $V_{20} = \dfrac{(5 - 1{,}5) \times 10^{-3}}{40} \approx 8{,}75 \times 10^{-5}\ \text{mol/L/min}$.

**3.2.2.** La vitesse moyenne de formation de $I_2$ est le rapport de la variation de la concentration du diiode à la durée correspondante. Entre $t_1 = 12\ \text{min}$ et $t_2 = 40\ \text{min}$ :
$$V_m = \frac{(4{,}5 - 2{,}4) \times 10^{-3}}{40 - 12} = 7{,}5 \times 10^{-5}\ \text{mol/L/min}$$
""", CIN, "fichier", note="Le fichier donne Vm = 2,68.10^-5 mol/L/min ; (4,5 - 2,4).10^-3/28 = 7,5.10^-5 mol/L/min. L'axe de la figure de l'énoncé est gradué en 10^-4 mol/L alors que le tableau calculé donne des concentrations de l'ordre de 10^-3 mol/L ; le corrigé suit le tableau.")

_add("bac-c-2004-sn-pc-ex2", r"""
**Exercice 2 :**

On considère une solution S d'une amine notée B.

**1.** Ecrire l'équation bilan de la réaction de B avec l'eau.

**2.** On dose un volume V=10mLde la solution S à l'aide d'une solution S' d'acide chlorhydrique de concentration molaire volumique $C_a = 5.10^{-2} mol/L$ .

**2.1.** Ecrire l'équation de la réaction de ce dosage.(0,5pt)

**2.2.** L'équivalence acido-basique est obtenue lorsqu'on verse $V_a = 20mL$ de la solution S' d'acide chlorhydrique. Calculer la concentration volumique molaire de la solution S.

**2.3.** Sachant que le pH de la solution S vaut 11,8; déterminer le pKa du couple acide base. (0,75pt)

**3.** Pour obtenir 1L de la solution S' d'acide chlorhydrique, on dilue un volume $V_0$ d'une solution commerciale d'acide chlorhydrique de masse volumique 1190g/L à 30% en masse d'acide chlorhydrique. Calculer $V_0$ . (0,5pt)

**4.** On obtient 0,5L de la solution S en dissolvant 2,25g de cette amine. Quelle est la masse molaire de cette aminé B? Donner les formules semi développées possibles de B. Préciser leurs classes et leurs noms. C=12g/mol, N=14g/mol, H=1g/mol, Cl=35,5g/mol

""", r"""
**1.** L'équation-bilan de la réaction de B avec l'eau : $B + H_2O \rightleftharpoons BH^+ + OH^-$.

**2.1.** L'équation du dosage : $B + H_3O^+ \rightarrow BH^+ + H_2O$.

**2.2.** À l'équivalence : $n_B = n_{H_3O^+} \Leftrightarrow C_aV_a = C_bV_b \Rightarrow C_b = \dfrac{C_aV_a}{V_b} = \dfrac{5 \times 10^{-2} \times 20}{10} = 10^{-1}\ \text{mol/L}$.

**2.3.** $pK_a = pH - \log\dfrac{[B]}{[BH^+]}$.

Espèces chimiques : $B$, $BH^+$, $H_3O^+$, $OH^-$, $H_2O$.
- $[H_3O^+] = 10^{-pH} \approx 1{,}58 \times 10^{-12}\ \text{mol/L}$ et $[OH^-] = 10^{pH - 14} \approx 6{,}31 \times 10^{-3}\ \text{mol/L}$ ;
- électroneutralité : $[BH^+] + [H_3O^+] = [OH^-] \Rightarrow [BH^+] \approx [OH^-] \approx 6{,}31 \times 10^{-3}\ \text{mol/L}$ ;
- conservation de la matière : $[B] = C_b - [BH^+] \approx 9{,}4 \times 10^{-2}\ \text{mol/L}$.

$pK_a = 11{,}8 - \log\dfrac{9{,}4 \times 10^{-2}}{6{,}31 \times 10^{-3}} \approx 10{,}6$.

**3.** Le nombre de moles d'acide dans V = 1 L de S' est le même que dans $V_0$ : $C_aV = \dfrac{30m}{100M}$ avec $m = \rho V_0$, d'où :
$$V_0 = \frac{100C_aVM}{30\rho} = \frac{100 \times 5 \times 10^{-2} \times 1 \times 36{,}5}{30 \times 1190} \approx 5{,}1 \times 10^{-3}\ \text{L} = 5{,}1\ \text{mL}$$

**4.** Masse molaire de l'amine : $C_b = \dfrac{n}{V} = \dfrac{m}{MV} \Rightarrow M = \dfrac{m}{C_bV} = \dfrac{2{,}25}{0{,}1 \times 0{,}5} = 45\ \text{g/mol}$.

La formule brute de l'amine saturée est $C_nH_{2n+3}N$ : $M = 12n + 2n + 3 + 14 = 45 \Rightarrow n = 2$, d'où la formule brute $C_2H_7N$ et les formules semi-développées :
- $CH_3-CH_2-NH_2$ : éthylamine (amine primaire) ;
- $CH_3-NH-CH_3$ : diméthylamine (amine secondaire).
""", AB, "fichier", chapitres=[ORG])

_add("bac-c-2004-sn-pc-ex3", r"""
**Exercice 3**

**1.** Un satellite artificiel de masse m=200kg tourne autour de la terre sur une orbite circulaire de rayon r.

**1.1.** Calculer la vitesse $V_1$ de ce satellite en fonction de r, de la masse M de la terre et de la constante de gravitation G. A.N : r=7000km ; $G = 6,67.10^{-11} N.m^2/kg^2$ et $M = 6.10^{24}kg$ .

**1.2.** L'énergie potentielle du système {satellite-terre} étant $E_p = \frac{GmM}{R} - \frac{GmM}{r}$ ou R est le rayon de la terre; donner l'expression de l'énergie mécanique de ce système en fonction de G, m, M, r et R .La calculer. On donne: R=6400km.(0,75pt)

**1.3.** Calculer l'énergie à fournir à ce satellite pour qu'il passe de l'orbite de rayon r à une autre de rayon r'=7100km .(0,5pt)

**2.** On considère que la terre est un point matériel qui tourne autour du soleil de masse $M' = 2.10^{30}kg$ sur une orbite circulaire de rayon $r = 1,5.10^8Km$

**2.1.** Exprimer la vitesse angulaire ω et la période T du mouvement de la terre.(0,75pt)

**2.2.** Exprimer le rapport $\frac{T^2}{r^3}$ en fonction de G et M'.

**2.3.** Calculer T. Cette valeur est-elle vraisemblable?(0,75pt)

""", r"""
**1.1.** En appliquant la RFD : $\sum \vec{F}_{ext} = m\vec{a} \Rightarrow \vec{F} = m\vec{a}$.
- En projetant sur la tangente, on obtient $a_t = 0 \Rightarrow v = \text{cte}$ : mouvement uniforme.
- En projetant sur la normale, on obtient $a_n = \dfrac{F}{m}$ avec $F = \dfrac{GMm}{r^2}$ et $a_n = \dfrac{V_1^2}{r}$, d'où $V_1 = \sqrt{\dfrac{GM}{r}}$.

Application numérique : $V_1 = \sqrt{\dfrac{6{,}67 \times 10^{-11} \times 6 \times 10^{24}}{7 \times 10^6}} \approx 7{,}56 \times 10^3\ \text{m/s}$.

**1.2.** $E_m = E_c + E_p = \dfrac{1}{2}m\dfrac{GM}{r} + \dfrac{GMm}{R} - \dfrac{GMm}{r} \Rightarrow E_m = \dfrac{GMm}{R} - \dfrac{GMm}{2r} \approx 6{,}8 \times 10^9\ \text{J}$.

**1.3.** L'énergie à fournir au satellite : $E = E'_m - E_m = \dfrac{GMm}{2}\left(\dfrac{1}{r} - \dfrac{1}{r'}\right) \approx 8 \times 10^7\ \text{J}$.

**2.1.** $F = \dfrac{GMM'}{r^2} = Mr\omega^2 \Rightarrow \omega = \sqrt{\dfrac{GM'}{r^3}}$ ; expression de T : $T = \dfrac{2\pi}{\omega} = 2\pi\sqrt{\dfrac{r^3}{GM'}}$.

**2.2.** $T^2 = 4\pi^2\dfrac{r^3}{GM'} \Rightarrow \dfrac{T^2}{r^3} = \dfrac{4\pi^2}{GM'}$.

**2.3.** $T = 2\pi\sqrt{\dfrac{(1{,}5 \times 10^{11})^3}{6{,}67 \times 10^{-11} \times 2 \times 10^{30}}} \approx 3{,}16 \times 10^7\ \text{s} \approx 365{,}8\ \text{jours} \approx 1\ \text{an}$.

Cette valeur est vraisemblable car elle correspond à la période de révolution de la Terre autour du Soleil.
""", GRAV, "fichier", note="Le fichier arrondit Em à 7.10^9 J ; le calcul donne 6,8.10^9 J.")

_add("bac-c-2004-sn-pc-ex4", r"""
**Exercice 4 (5pts)**

Dans un plan horizontal deux rails conducteurs AA' et CC' rectilignes parallèles sont distants de l=10cm. Le rail CC' est supposé en avant par rapport à AA'. Une tige MN en cuivre de masse m = 20g peut glisser sans frottement sur les rails en restant perpendiculaire à ces rails. Un aimant crée dans la zone des rails un champ magnétique $\vec{B}$ de valeur supposée constante (voir fig2).

*Figure : Fig2 — rails horizontaux AA' et CC', tige MN, champ $\vec{B}$ vertical, sens du mouvement vers A' (légende en français et en arabe), A et C reliés*

Dans la suite on pourra négliger devant $\vec{B}$ le champ magnétique crée par le circuit lui-même.

**1.** A et C étant relié par un conducteur ohmique de résistance négligeable (voir fig2).

**1.1.** On déplace la tige à vitesse constante V= 8m/s .Déterminer l'intensité du courant dans le circuit dont la résistance totale est R. Pour un sens déterminé de la vitesse préciser sur un schéma le sens du courant. A.N: B = 0,2T ; R = 16Ω(0.75pt)

**1.2.** Déterminer le sens et l'intensité de la force électromagnétique $\vec{f}$ , calculer la puissance correspondante. (0,75pt)

**2.** On remplace le conducteur précèdent par un générateur (voir fig3). On néglige les effets d'induction.

*Figure : Fig3 — même dispositif, un générateur entre A et C, sens du mouvement vers A'*

**2.1.** Quel doit être le sens de $\vec{B}$ pour que la tige MN se déplace de A vers A'?(0,5pt)

**2.2.** Calculer et représenter la force électromagnétique agissant sur la tige si elle est traversée par un courant d'intensité I=10A. Déterminer la nature du mouvement de la tige et écrire son équation horaire.

**3.** On dispose maintenant les rails verticalement (voir fig4). La tige est maintenue à une position prise comme référence.

*Figure : Fig4 — rails verticaux, générateur entre A et C en haut, tige MN, zone de champ grisée de hauteur h au-dessus de MN, A' et C' en bas*

**3.1.** Quelle est maintenant la direction et le sens de $\vec{B}$ pour que la tige MN s'élève lorsqu'elle est libérée à elle-même sachant qu'elle restera en contact avec les rails au cours de son déplacement.

**3.2.** Déterminer la valeur minimale de l'intensité I pour que le mouvement puisse se produire.(0,75pt)

**3.3.** On fait maintenant passer dans la tige un courant d'intensité 20A. Si l'aimant crée une zone de champ magnétique uniforme sur une hauteur h = 10cm en dehors de laquelle il est nul ; déterminer la vitesse de la tige à la sortie du champ magnétique sachant que la position de référence de la tige est celle de la figure 4. A quelle altitude remonte la tige à partir de sa position de référence initiale ?

""", r"""
**1.1.** $i = \dfrac{e}{R} = -\dfrac{1}{R}\dfrac{d\Phi}{dt}$ avec $\Phi = SB$ et $S = S_0 + x\ell = S_0 + v\ell t$, d'où $\Phi = (S_0 + v\ell t)B$, soit :
$$i = -\frac{v\ell B}{R} = -\frac{8 \times 0{,}1 \times 0{,}2}{16} = -10^{-2}\ \text{A}$$
Le sens du courant induit : i est négatif, le courant circule donc dans le sens contraire du sens positif choisi, c'est-à-dire de N vers M dans la tige.

**1.2.** D'après la loi de Lenz, la force $\vec{f}$ s'oppose au mouvement : elle est dirigée de A' vers A (sens contraire du mouvement). Sa valeur est $f = i\ell B = 10^{-2} \times 0{,}1 \times 0{,}2 = 2 \times 10^{-4}\ \text{N}$.

La puissance correspondante est $P = -f \cdot v = -2 \times 10^{-4} \times 8 = -1{,}6 \times 10^{-3}\ \text{W}$ (puissance résistante).

**2.1.** Pour que la tige MN se déplace de A vers A', la force de Laplace doit être dirigée vers A' ; d'après la règle de la main droite et le sens du courant imposé par le générateur, $\vec{B}$ doit être vertical ascendant.

**2.2.** $F_m = I\ell B = 10 \times 0{,}1 \times 0{,}2 = 0{,}2\ \text{N}$, horizontale, parallèle aux rails, dirigée vers A'.

Nature du mouvement : en appliquant la RFD, $\sum \vec{F}_{ext} = m\vec{a} \Leftrightarrow \vec{P} + \vec{R} + \vec{F_m} = m\vec{a}$ ; en projetant suivant x'x : $F_m = ma \Rightarrow a = \dfrac{F_m}{m} = \dfrac{0{,}2}{0{,}02} = 10\ \text{m/s}^2 = \text{cte}$ : le mouvement est rectiligne uniformément varié, d'équation horaire $x = \dfrac{1}{2}at^2 + v_0t + x_0$ avec $x_0 = v_0 = 0$, soit $x = 5t^2$ (en m).

**3.1.** La force de Laplace doit être verticale et dirigée vers le haut ; $\vec{B}$ est donc horizontal, perpendiculaire à MN et à $\vec{F_m}$, et son sens (entrant) est donné par la règle de la main droite.

**3.2.** En appliquant la RFD : $\vec{P} + \vec{F_m} = m\vec{a}$ ; en projetant suivant l'axe vertical ascendant : $-P + F_m = ma \Rightarrow F_m = m(a + g) \Rightarrow I = \dfrac{m(a + g)}{\ell B}$.

I est minimale si $a = 0$ : $I_m = \dfrac{mg}{\ell B} = \dfrac{0{,}02 \times 10}{0{,}1 \times 0{,}2} = 10\ \text{A}$.

**3.3.** Dans le champ : $a = \dfrac{F_m - mg}{m} = \dfrac{I\ell B - mg}{m} = \dfrac{20 \times 0{,}1 \times 0{,}2 - 0{,}2}{0{,}02} = 10\ \text{m/s}^2 = \text{cte}$ : mouvement rectiligne uniformément varié, avec $x = \dfrac{1}{2}at^2$, $v = at$ et $v^2 = 2ax$.

À la sortie du champ ($x = h$) : $v = \sqrt{2ah} = \sqrt{2 \times 10 \times 0{,}1} \approx 1{,}41\ \text{m/s}$.

Après le champ magnétique, la force magnétique ne s'exerce plus : l'accélération devient $a = -g$ et le mouvement est rectiligne uniformément retardé. On peut écrire $v'^2 - v^2 = -2g(h' - h)$, où h' est la hauteur maximale atteinte.

Au sommet $v' = 0$ : $h' = \dfrac{v^2}{2g} + h = \dfrac{2}{20} + 0{,}1 = 0{,}2\ \text{m}$.
""", IND, "fichier", chapitres=[LAP], note="L'énoncé ne donne pas g ; le corrigé prend g = 10 m/s². Le fichier écrit l'unité de la force « 2.10^-4 N » sous le nom i. Les schémas (sens du courant, forces) sont décrits en mots.")

_add("bac-c-2004-sn-pc-ex5", r"""
**Exercice 5**

**1.** Aux bornes A et B d'un circuit électrique comprenant en série un conducteur ohmique de résistance R=200Ω et un condensateur de capacité C, on maintient une tension sinusoïdale de fréquence N (voir fig5).

*Figure : Fig5 — circuit B, résistance R, D, condensateur, A ; tension $u_{AB}$*

On utilise un oscillographe bicourbe (voie I et voie II) pour visualiser la tension aux bornes du conducteur ohmique et la tension $u_{BD}$ aux bornes du dipôle R C.

**1.1.** Faire un schéma des branchements à réaliser. (0,5pt)

**1.2.** On observe alors l'oscillogramme (fig6)

– Quelle est de la courbe I ou de la courbe II celle qui correspond à la tension $u_{BD}$ et celle qui correspond à la tension $u_{AB}$ ? Justifier?

– Déterminer la fréquence de la tension délivrée par le générateur et la valeur φ de la phase de $u_{AB}$ par rapport à i. En déduire la capacité C du condensateur. (1pt)

*Figure : Fig6 — oscillogramme de deux sinusoïdes (I) et (II) ; balayage horizontal : 1ms/div ; sensibilités verticales : 1V/div*

**2.** On se propose de déterminer les caractéristiques d'un dipôle D qui comprend en série un condensateur de capacité C et une bobine de résistance r et d'inductance L.

**2.1.** Dans une première expérience, on place en série avec le dipôle D un résistor de résistance R = 60Ω. Le circuit ainsi constitué est alimenté par une source de tension alternative sinusoïdale de fréquences f variables.

On mesure les tensions efficaces aux bornes du résistor, aux bornes du dipôle D et aux bornes du circuit. On trouve respectivement : $U_R = 6V$ ; $U_D = 4V$ et U=10V. Montrer que dans ces conditions le circuit est le siège d'une résonance d'intensité. Déterminer alors la résistance de la bobine.(1,25pt)

**2.2.** Dans une seconde expérience, on enlève le résistor et on alimente le dipôle D par la même source de tension. Pour une valeur donnée $f_0 = 100Hz$ de la fréquence f , on constate que les tensions efficaces aux bornes du condensateur, aux bornes de la bobine et aux bornes du dipôle D sont égales. Déterminer L et C. On donne : $\pi^2 \approx 10$ .

""", r"""
**1.1.** Schéma des branchements : le point B (côté de la résistance) est relié à la masse de l'oscillographe ; la voie I est reliée au point D (tension $u_{DB}$ aux bornes du résistor, image de l'intensité) et la voie II au point A (tension $u_{AB}$ aux bornes du dipôle RC).

**1.2.**
- Le circuit est capacitif : l'intensité, donc la tension aux bornes du résistor, est en avance sur la tension aux bornes du dipôle RC. La courbe I correspond à la tension aux bornes du résistor ($u_{BD}$) et la courbe II à $u_{AB}$.
- D'après la courbe, la période est $T = 10^{-2}\ \text{s}$, d'où la fréquence $N = \dfrac{1}{T} = 100\ \text{Hz}$.
- Le déphasage φ de la tension par rapport à l'intensité : $|\varphi| = \omega\Delta t = 2\pi N\Delta t$ avec $\Delta t = 1{,}25\ \text{ms}$, soit $|\varphi| = \dfrac{\pi}{4}$, et $\varphi = -\dfrac{\pi}{4}$ car le circuit est capacitif.
- Déduction de la capacité C du condensateur : $\tan\varphi = \dfrac{-1}{RC\omega} = -1 \Rightarrow C = \dfrac{1}{R\omega} = \dfrac{1}{200 \times 200\pi} \approx 8\ \mu\text{F}$.

**2.1.** $\vec{u} = \vec{u_R} + \vec{u_D} \Rightarrow U^2 = U_R^2 + U_D^2 + 2U_RU_D\cos\varphi_1$, d'où :
$$\cos\varphi_1 = \frac{U^2 - (U_R^2 + U_D^2)}{2U_RU_D} = \frac{100 - 52}{48} = 1 \Rightarrow \varphi_1 = 0$$
$u_D$ est en phase avec $u_R$, donc avec i : le circuit est donc en résonance.

Déduction de la résistance r : $U = (R + r)I$ et $I = \dfrac{U_R}{R} \Rightarrow r = \dfrac{U \cdot R}{U_R} - R = \dfrac{10 \times 60}{6} - 60 = 40\ \Omega$.

**2.2.** Les tensions $U_D$, $U_C$ et $U_b$ sont égales, soit $Z_D = Z_C = Z_b$ :

① $\dfrac{1}{C\omega} = \sqrt{r^2 + (L\omega)^2}$ et ② $\dfrac{1}{C\omega} = \sqrt{r^2 + \left(L\omega - \dfrac{1}{C\omega}\right)^2}$, d'où ③ $\sqrt{r^2 + (L\omega)^2} = \sqrt{r^2 + \left(L\omega - \dfrac{1}{C\omega}\right)^2}$.

③ $\Leftrightarrow -L\omega = L\omega - \dfrac{1}{C\omega} \Rightarrow 2L\omega = \dfrac{1}{C\omega}$ ④.

En remplaçant $\dfrac{1}{C\omega}$ par $2L\omega$ dans ① : $(2L\omega)^2 = r^2 + (L\omega)^2 \Leftrightarrow 3(L\omega)^2 = r^2 \Rightarrow L = \dfrac{r}{\omega\sqrt{3}} = \dfrac{40}{200\pi\sqrt{3}} \approx 37 \times 10^{-3}\ \text{H}$.

D'après ④ : $C = \dfrac{1}{2L\omega^2} \approx 3{,}4 \times 10^{-5}\ \text{F}$.
""", RLC, "fichier", note="L'énoncé appelle uBD la tension aux bornes du dipôle RC puis demande de distinguer uBD et uAB ; d'après la figure (B, R, D, C, A), uBD est la tension aux bornes du résistor, comme le prend le corrigé. Les schémas et la construction de Fresnel sont décrits en mots.")

# ═══════════════════════════ C 2004 — session complémentaire ══════════════════
# Recueil IPN « Corrigé des sujets du baccalauréat 7e C 2002-2012 »
# (PC_C_recueil_2002-2012_corrige.pdf, p. 47-52), sans restriction d'usage →
# corrigés transcrits ; erreurs du fichier corrigées et notées.

_add("bac-c-2004-sc-pc-ex1", r"""
**Exercice 1**

**1.** Donner les formules semi développées des composés suivants et préciser leurs fonctions :

(A) 2-méthylpropanal ; (B) Anhydride propanoïque : (C) Acide 2-méthylpropanoique ; (D) Chlorure de propanoyle ; (E) Butan-2-ol.(0,25pt)

**2.** L'oxydation ménagée du composé A avec une solution de permanganate de potassium $(MnO_4^- + K^+)$ conduit à un corps organique qui fait rougir le papier pH. Ecrire les équations électroniques correspondantes, en déduire l'équation bilan et préciser le nom du composé organique obtenu. (0,5pt)

**3.** On fait ajouter 20g du composé D sur un alcool R-OH pour obtenir 20,4 g d'un composé organique F.

**3.1.** Ecrire l'équation de cette réaction, préciser son nom et ses caractéristiques.

**3.2.** Sachant que le rendement de la réaction est 92,5 %, donner la formule semi développée du composé F et son nom. En déduire la formule et le nom de l'alcool.

On donne : C=12g/mol; O=16g/mol; H=1g/mol; Cl=35,5g/mol. (0,75pt)

""", r"""
**1.** Formules semi-développées et fonctions :
- (A) $CH_3-CH(CH_3)-CHO$ : aldéhyde ;
- (B) $CH_3-CH_2-CO-O-CO-CH_2-CH_3$ : anhydride d'acide ;
- (C) $CH_3-CH(CH_3)-COOH$ : acide carboxylique ;
- (D) $CH_3-CH_2-COCl$ : chlorure d'acyle ;
- (E) $CH_3-CH_2-CHOH-CH_3$ : alcool (secondaire).

**2.** Les demi-équations de l'oxydoréduction :
$$MnO_4^- + 8H^+ + 5e^- \rightleftharpoons Mn^{2+} + 4H_2O$$
$$CH_3-CH(CH_3)-CHO + H_2O \rightleftharpoons CH_3-CH(CH_3)-COOH + 2H^+ + 2e^-$$

Équation-bilan : on multiplie la première équation par 2 et la deuxième par 5 :
$$5\,CH_3-CH(CH_3)-CHO + 2MnO_4^- + 6H^+ \rightarrow 5\,CH_3-CH(CH_3)-COOH + 2Mn^{2+} + 3H_2O$$
Le composé obtenu est l'acide 2-méthylpropanoïque.

**3.1.** L'équation de la réaction :
$$R-OH + CH_3-CH_2-COCl \rightarrow CH_3-CH_2-COOR + HCl$$
C'est une réaction d'estérification, rapide, totale et exothermique.

**3.2.** Calcul de la masse molaire du composé F : $r = \dfrac{n_F}{n_D} = \dfrac{m_F/M_F}{m_D/M_D} \Rightarrow M_F = \dfrac{m_F \cdot M_D}{m_D \cdot r}$ avec $M_D = 92{,}5\ \text{g/mol}$.

Application numérique : $M_F = \dfrac{20{,}4 \times 92{,}5}{20 \times 0{,}925} = 102\ \text{g/mol}$.

Détermination de la formule du composé F : $F = CH_3-CH_2-COO-C_nH_{2n+1}$, d'où $M_F = 74 + 14n = 102 \Rightarrow n = 2$, ce qui donne la formule semi-développée $CH_3-CH_2-COO-C_2H_5$. Le nom de cet ester est le propanoate d'éthyle.

D'où la formule $C_2H_5-OH$ de l'alcool, dont le nom est l'éthanol.
""", ORG, "fichier", note="Données de l'énoncé : « O=12g/mol ; 0=16g/mol » corrigé en C = 12 g/mol ; O = 16 g/mol. Le fichier écrit MnO4^2- dans l'équation-bilan ; l'ion permanganate est MnO4^-.")

_add("bac-c-2004-sc-pc-ex2", r"""
**Exercice 2**

On dissout 3,45g d'un acide carboxylique dans de l'eau pour obtenir 0,75L de solution $S_a$ . On dispose dans un bêcher $30cm^3$ de cette solution que l'on neutralise progressivement par une solution $S_b$ d'hydroxyde de sodium de concentration molaire volumique

$C_b = 0,1mol/L$ .

Un pH-mètre permet de suivre l'évolution du pH en fonction du volume $V_b$ de base versé.

On obtient les résultats suivants :

| $V_b(cm^3)$ | 0 | 5 | 10 | 15 | 20 | 24 | 28 | 30 | 32 | 34 | 36 | 40 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pH | 2,4 | 3,4 | 3,6 | 3,7 | 3,9 | 4,3 | 5,0 | 5,5 | 10,9 | 11,4 | 11,5 | 11,7 |

**1.** Tracer la courbe $pH = f(V_b)$ .On donne 1cm→ $2cm^3$ et 1cm→1 unité de pH

*D'après le corrigé :* la courbe tracée donne le point d'équivalence $E(31\ cm^3 ; 8{,}2)$ et, à la demi-équivalence, $pH = 3{,}7$.

**2.** Déduire de la courbe :

**2.1.** Les coordonnées du point d'équivalence. (0,5pt)

**2.2.** La concentration initiale de l'acide carboxylique, en déduire sa masse molaire puis sa formule brute.(0,75pt)

**2.3.** Le pKa du couple acide base étudié.(0,25pt)

**3.** Pour un volume versé $V_b = 28cm^3$ calculer les molarités des diverses espèces chimiques présentes dans le bêcher, calculer le pKa. (0,75pt)

**4.** Calculer les volumes $V_a$ de la solution $S_a$ et $V_b$ de la solution $S_b$ nécessaires à la préparation d'un, volume de $75cm^3$ de solution dont le pH = pKa, (0,5pt)

""", r"""
**1.** La courbe $pH = f(V_b)$ est tracée à partir du tableau de mesures : un premier palier montant lentement de pH 2,4 à pH 5,5, un saut de pH entre 30 et 32 cm³, puis un palier au-dessus de pH 10,9.

**2.1.** Graphiquement (méthode des tangentes parallèles) : $E(31\ cm^3 ; 8{,}2)$.

**2.2.** À l'équivalence : $C_aV_a = C_bV_{bE} \Rightarrow C_a = \dfrac{C_bV_{bE}}{V_a}$.

Application numérique : $C_a = \dfrac{0{,}1 \times 31 \times 10^{-3}}{30 \times 10^{-3}} \approx 0{,}1\ \text{mol/L}$.

Masse molaire de l'acide : $n_a = C_aV = \dfrac{m}{M} \Rightarrow M = \dfrac{m}{C_aV}$ avec V = 0,75 L.

Application numérique : $M = \dfrac{3{,}45}{0{,}1 \times 0{,}75} = 46\ \text{g/mol}$.

Formule brute de l'acide : $C_nH_{2n}O_2$, donc $12n + 2n + 16 \times 2 = M \Rightarrow 14n + 32 = M \Rightarrow n = \dfrac{M - 32}{14} = \dfrac{46 - 32}{14} = 1$.

L'acide est l'acide méthanoïque $HCOOH$.

**2.3.** Le pKa est égal au pH à la demi-équivalence ($V_b = 15{,}5\ cm^3$) ; graphiquement $pK_a = 3{,}7$.

**3.** Pour $V_b = 28\ cm^3$, pH = 5.

Espèces chimiques : $H_3O^+$, $OH^-$, $H_2O$, $Na^+$, $HCOOH$, $HCOO^-$.
- $[Na^+] = \dfrac{C_bV_b}{V_a + V_b} = \dfrac{0{,}1 \times 28}{58} \approx 4{,}83 \times 10^{-2}\ \text{mol/L}$ ;
- $[H_3O^+] = 10^{-5}\ \text{mol/L}$ et $[OH^-] = 10^{-9}\ \text{mol/L}$ ;
- électroneutralité : $[H_3O^+] + [Na^+] = [OH^-] + [HCOO^-] \Rightarrow [HCOO^-] = [H_3O^+] + [Na^+] - [OH^-] \approx 4{,}83 \times 10^{-2}\ \text{mol/L}$ ;
- conservation de la matière : $C'_a = \dfrac{C_aV_a}{V_a + V_b} = \dfrac{30 \times 0{,}1}{58} \approx 5{,}17 \times 10^{-2}\ \text{mol/L}$ et $[HCOO^-] + [HCOOH] = C'_a$, d'où $[HCOOH] = C'_a - [HCOO^-] \approx 3{,}4 \times 10^{-3}\ \text{mol/L}$.

$K_a = \dfrac{[HCOO^-][H_3O^+]}{[HCOOH]} = \dfrac{4{,}83 \times 10^{-2} \times 10^{-5}}{3{,}4 \times 10^{-3}} \approx 1{,}4 \times 10^{-4}$, soit $pK_a = -\log K_a \approx 3{,}85$, valeur proche de la valeur graphique 3,7.

**4.** Calcul des volumes $V_a$ et $V_b$ avec $C_a = C_b = 0{,}1\ \text{mol/L}$.

Pour avoir pH = pKa il faut une solution tampon (demi-équivalence) : $n_b = \dfrac{n_a}{2} \Rightarrow C_bV_b = \dfrac{C_aV_a}{2} \Rightarrow V_b = \dfrac{V_a}{2}$.

Avec $V_a + V_b = 75\ cm^3$ : $V_a = 50\ cm^3$ et $V_b = 25\ cm^3$.
""", AB, "fichier", chapitres=[ORG], note="Le fichier calcule [Na+] = 4,3.10^-2 mol/L au lieu de 0,1 x 28/58 = 4,83.10^-2 mol/L, d'où [HCOOH] = 8,7.10^-3 et pKa = 3,7 ; avec les valeurs exactes [HCOOH] = 3,4.10^-3 mol/L et pKa = 3,85. Le fichier arrondit Ca = 0,103 mol/L à 0,1 mol/L pour trouver M = 46 g/mol, ce que suppose l'énoncé.")

_add("bac-c-2004-sc-pc-ex3", r"""
**Exercice 3**

Les forces de frottements ne s'exercent qu'entre B et D .On prendra $g = 10m/s^2$

Un mobile de masse m = 500g se déplace sur le trajet ayant la forme donnée par la fig1.

*Figure : Fig1 — partie rectiligne AC inclinée d'un angle α avec la verticale (point B sur AC), partie horizontale CD, partie DE inclinée d'un angle β, quart de cercle EF de centre O, point M repéré par l'angle θ ; données : AC=60m et CD=90m (en français et en arabe)*

Le mobile commence sa course au sommet A de la partie rectiligne AC qui fait un angle α = 60° avec la verticale et arrive au point B avec la vitesse $V_B = 10m/s$ .

**1.** Entre les points B et C s'exerce une force de frottement $\vec{f_1}$ qui ralentit le mouvement. Déterminer l'intensité de cette force $\vec{f_1}$ pour que le mobile arrive en C avec une vitesse de valeur double de $V_B$ . (1pt)

**2.** Déterminer la valeur de la vitesse au point D si la force de frottement s'exerçant sur la partie horizontale CD représente le sixième du poids du mobile.

**3.** Le mobile aborde alors la partie DE qui fait un angle β = 10° avec l'horizontale. Déterminer la longueur l de cette partie pour que le mobile arrive en E avec une vitesse pratiquement nulle.(0,75pt)

**4.** Arrivé au point E le mobile glisse sans frottement sur le quart du cercle EF de rayon r et de centre O situé sur la même horizontale CDF.

**4.1.** La position du mobile est repérée par l'angle $\theta = (\vec{OF}, \vec{OM})$ . Exprimer la vitesse au point M en fonction de θ, l, β et g.(1pt)

**4.2.** Exprimer en fonction de θ, m et g la valeur de la réaction de la piste sur le mobile au point M. (1pt)

""", r"""
**1.** Calcul de la distance BC. Entre A et B, il n'y a pas de frottement ; le théorème de l'énergie cinétique donne :
$$\frac{1}{2}mV_B^2 = mgh \text{ avec } h = AB\cos\alpha \text{ car } V_A = 0 \Rightarrow AB = \frac{V_B^2}{2g\cos\alpha}$$
or $BC = AC - AB = AC - \dfrac{V_B^2}{2g\cos\alpha} = 60 - \dfrac{100}{2 \times 10 \times 0{,}5} = 50\ \text{m}$.

Calcul de la force de frottement f : appliquons le théorème de l'énergie cinétique entre B et C :
$$\Delta E_c = W_{\vec{P}} + W_{\vec{f}} + W_{\vec{R}_n} \Rightarrow \frac{1}{2}mV_C^2 - \frac{1}{2}mV_B^2 = mgh - f \cdot BC$$
avec $h = BC\cos\alpha$ et $V_C = 2V_B$, soit :
$$f = m\left(g\cos\alpha - \frac{3V_B^2}{2BC}\right) = 0{,}5\left(10 \times 0{,}5 - \frac{3 \times 100}{100}\right) = 1\ \text{N}$$

**2.** Appliquons le théorème de l'énergie cinétique entre C et D :
$$\frac{1}{2}mV_D^2 - \frac{1}{2}mV_C^2 = -f \cdot CD \text{ avec } f = \frac{1}{6}mg \Rightarrow V_D = \sqrt{V_C^2 - \frac{g \cdot CD}{3}}$$
Application numérique : $V_D = \sqrt{400 - \dfrac{10 \times 90}{3}} = 10\ \text{m/s}$.

**3.** Appliquons le théorème de l'énergie cinétique entre D et E :
$$\frac{1}{2}mV_E^2 - \frac{1}{2}mV_D^2 = -mgh \text{ avec } h = \ell\sin\beta \text{ et } V_E = 0 \Rightarrow \ell = \frac{V_D^2}{2g\sin\beta}$$
Application numérique : $\ell = \dfrac{100}{2 \times 10 \times \sin 10°} \approx 28{,}8\ \text{m}$.

**4.1.** Appliquons le théorème de l'énergie cinétique entre E et M :
$$\frac{1}{2}mV_M^2 - \frac{1}{2}mV_E^2 = mgh \text{ avec } h = r(1 - \sin\theta),\ r = \ell\sin\beta \text{ et } V_E = 0$$
$$\Rightarrow V_M = \sqrt{2g\ell\sin\beta(1 - \sin\theta)}$$

**4.2.** Calcul de la réaction R : appliquons la RFD, $\vec{P} + \vec{R} = m\vec{a}$.

Projection sur la normale (orientée vers O) : $mg\sin\theta - R = ma_n = \dfrac{mV_M^2}{r}$, d'où :
$$R = mg\sin\theta - \frac{mV_M^2}{r} = mg[\sin\theta - 2(1 - \sin\theta)] \Leftrightarrow R = mg(3\sin\theta - 2)$$
""", CIN, "fichier", chapitres=[MCU], note="Le fichier écrit f = m(g cos α - 3VB²/BC) ; le théorème de l'énergie cinétique donne 3VB²/(2BC), ce qui conduit bien à la valeur f = 1 N du fichier.")

_add("bac-c-2004-sc-pc-ex4", r"""
**Exercice 4**

**1.** On réalise l'expérience de Young à l'aide d'une fente éclairée F équidistante de deux autres fentes $F_1$ et $F_2$ , parallèles, percées dans un écran P. La distance entre $F_1$ et $F_2$ est a = 0,8mm. Un écran E parallèle à P est placé à la distance D = 2,4m de P.

(voir fig2)

*Figure : Fig2 — fente F, écran P portant $F_1$ et $F_2$, écran E à la distance D, point O et point M à l'abscisse x*

**1.1.** La fente F est d'abord éclairée par une lumière monochromatique de longueur d'onde λ. Qu'observe-t-on sur l'écran E ? Etablir l'expression de la différence de marche δ et la calculer au point M de l'écran E tel que OM = x = 12,6mm. Le point M étant le milieu de la $7^{ème}$ frange brillante (la frange centrale étant numéroté 0), en déduire la longueur d'onde λ de la lumière utilisée?(1pt)

**1.2.** La fente F est maintenant éclairée en lumière blanche. Quelles sont les longueurs d'onde des radiations appartenant au spectre visible pour les quelles une frange obscure se forme au point N, sur E, à la distance ON=x= 9mm de la frange centrale? On donne pour le spectre visible: $0,4\mu m \le \lambda \le 0,8\mu m$ . (0,75pt)

**2.** Une corde élastique sans raideur est placée verticalement. L'extrémité supérieure A est reliée à un vibreur (lame vibrante) qui lui impose un mouvement sinusoïdal entretenu, transversal, de fréquence 50Hz et d'amplitude a=3mm, l'extrémité inférieure est reliée à un poids immergé dans l'eau afin d'éviter la réflexion des ondes qui arrivent à cette extrémité (voir fig3). La vitesse de propagation des ondes est 10m/s,

*Figure : Fig 3 — lame vibrante en A, axe y horizontal gradué -a et a, corde verticale, poids immergé dans un récipient d'eau*

**2.1.** Ecrire les équations $y_A$ du mouvement de A et $y_M$ du mouvement d'un point M situé sur la corde à 0,15m de A : On prendra l'origine des temps l'instant du passage par O dans le sens positif. (1 [?]

**2.2.** Calculer les élongations des points A et M aux instants $t_1 = 0,1s$ et $t_2 = 0,115s$ .

**2.3.** On examine la corde à l'aide d'un stroboscope. Quelle est la valeur maximale de la fréquence de ce stroboscope pour que la corde parait unique et immobile. (0,5pt)

""", r"""
**1.1.**
- Observation : lorsque la source émet une lumière monochromatique, on observe sur l'écran E un système de franges alternativement brillantes et sombres (franges d'interférence).
- Expression de la différence de marche δ : en utilisant le théorème de Pythagore, on trouve $d_1^2 = D^2 + \left(x - \dfrac{a}{2}\right)^2$ et $d_2^2 = D^2 + \left(x + \dfrac{a}{2}\right)^2$, d'où $d_2 - d_1 = \dfrac{2ax}{d_1 + d_2}$ ; or $d_1 + d_2 \approx 2D$, on pose $\delta = d_2 - d_1 = \dfrac{ax}{D}$.

Si x = 12,6 mm : $\delta = \dfrac{0{,}8 \times 10^{-3} \times 12{,}6 \times 10^{-3}}{2{,}4} = 4{,}2 \times 10^{-6}\ \text{m} = 4{,}2\ \mu\text{m}$.

- Déduction de la longueur d'onde λ : le point M est le milieu de la 7e frange brillante (k = 7). Les franges brillantes sont caractérisées par une différence de marche $\delta = k\lambda$, soit $\lambda = \dfrac{ax}{Dk} = \dfrac{4{,}2}{7} = 0{,}6\ \mu\text{m}$.

**1.2.** Les franges obscures sont caractérisées par une différence de marche $\delta = (2k + 1)\dfrac{\lambda}{2}$, soit :
$$\lambda = \frac{2ax}{D(2k + 1)} = \frac{6}{2k + 1}\ \mu\text{m} \quad \text{or} \quad 0{,}4\ \mu\text{m} \le \lambda \le 0{,}8\ \mu\text{m}$$
$$0{,}4 \le \frac{6}{2k + 1} \le 0{,}8 \Leftrightarrow \frac{1}{0{,}8} \le \frac{2k + 1}{6} \le \frac{1}{0{,}4} \Leftrightarrow 3{,}25 \le k \le 7$$
donc $k \in \{4 ; 5 ; 6 ; 7\}$ :

| k | 4 | 5 | 6 | 7 |
|---|---|---|---|---|
| λ (µm) | 0,67 | 0,55 | 0,46 | 0,40 |

**2.1.** L'équation du mouvement de la source A : $y_A = a\cos(\omega t + \varphi)$ avec $\omega = 2\pi N = 100\pi\ \text{rad/s}$ et $a = 3 \times 10^{-3}\ \text{m}$.

Les conditions initiales : à t = 0, $y_A = 0$ et $V_0 > 0 \Rightarrow \varphi = -\dfrac{\pi}{2}$, soit $y_A = 3 \times 10^{-3}\cos\left(100\pi t - \dfrac{\pi}{2}\right)$.

L'équation du mouvement du point M : $y_M(t) = y_A(t - \theta)$ avec $\theta = \dfrac{x}{c}$, soit $y_M = 3 \times 10^{-3}\cos\left(100\pi t - \dfrac{\pi}{2} - \dfrac{2\pi x}{\lambda}\right)$ avec $\lambda = \dfrac{c}{N} = \dfrac{10}{50} = 0{,}2\ \text{m}$.

Si x = 0,15 m : $\dfrac{2\pi x}{\lambda} = \dfrac{3\pi}{2}$, on a $y_M = 3 \times 10^{-3}\cos(100\pi t)$ (pour $t \ge \theta = 0{,}015\ \text{s}$).

**2.2.** Calcul des élongations aux instants $t_1$ et $t_2$ :
- à $t_1 = 0{,}1\ \text{s}$ : $y_A = 0\ \text{m}$ et $y_M = 3 \times 10^{-3}\ \text{m}$ ;
- à $t_2 = 0{,}115\ \text{s}$ : $y_A = -3 \times 10^{-3}\ \text{m}$ et $y_M = 0\ \text{m}$.

**2.3.** Pour que la corde apparaisse unique et immobile, il faut que la fréquence $N_e$ du stroboscope vérifie la relation $N_e = \dfrac{N}{k}$ (k entier). Cette fréquence est maximale si k est minimal, soit k = 1, ce qui donne $N_{e\,max} = N = 50\ \text{Hz}$.
""", OPT, "fichier", chapitres=[OND], note="Le fichier écrit δ = 4,2 mm ; ax/D = 4,2.10^-6 m = 4,2 µm. Il écrit « à t1 = 0 s » au lieu de t1 = 0,1 s (les élongations données sont celles de t1 = 0,1 s). λ(k=5) = 6/11 = 0,545 µm, arrondi à 0,55 µm (0,54 dans le fichier).")

_add("bac-c-2004-sc-pc-ex5", r"""
**Exercice 5**

On réalise un solénoïde à l'aide d'un fil de cuivre de diamètre 0,6mm, enroulé sur un cylindre de 0,6m de longueur et de 4cm de diamètre. Le nombre de spires est N =1000.

**1.** Les spires sont-elles jointives ?

**2.** Déterminer la longueur l du fil utilisé. (0,5pt)

**3.** Calculer l'inductance L de ce solénoïde $\mu_0 = 4\pi.10^{-7}$ S.I. (0,5pt)

**4.** Cette bobine est parcourue par un courant I = 2A. Quelle est la tension $U_1$ à ses bornes? La résistance de la bobine est R = 20Ω. Déterminer les caractéristiques du champ magnétique $\vec{B}$ à l'intérieur du solénoïde. (1 [?]

*Figure : fig 4 — courbe i(A) en fonction de t(ms) : palier à 0,3 A de 0 à 20 ms, descente linéaire jusqu'à -0,3 A à 40 ms, palier à -0,3 A jusqu'à 60 ms, montée linéaire jusqu'à 0,3 A à 80 ms*

**5.** La bobine est parcourue par un courant dont l'intensité varie avec le temps comme l'indique le graphe (fig 4)

**5.1.** Pour quels intervalles de temps y'a-t-il variation du flux à travers la bobine? On se limitera aux instants tel que $0 \le t \le 6.10^{-2}s$ . (0,5pt)

**5.2.** Calculer la f.e.m d'auto-induction dans ces intervalles de temps. (0,75pt)

**5.3.** Donner l'expression littérale de la tension u aux bornes de la bobine pour $0 \le t \le 6.10^{-2}s$ .

""", r"""
**1.** Les spires sont jointives si et seulement si $\dfrac{N}{\ell} = \dfrac{1}{d}$, avec d le diamètre du fil : $\dfrac{N}{\ell} = \dfrac{1000}{0{,}6} \approx 1667\ \text{m}^{-1}$ et $\dfrac{1}{d} = \dfrac{1}{0{,}6 \times 10^{-3}} \approx 1667\ \text{m}^{-1}$. La relation étant vérifiée, les spires sont jointives.

**2.** La longueur du fil conducteur : $\ell_f = N \cdot C$ où C est la circonférence d'une spire, $C = \pi d_C$, soit $\ell_f = N\pi d_C = 1000 \times \pi \times 0{,}04 \approx 125{,}7\ \text{m}$.

**3.** Calcul de l'inductance L : $\Phi = Li$ et $\Phi = NSB$ avec $B = \mu_0\dfrac{N}{\ell}i$ ; par identification on obtient :
$$L = \frac{N^2\mu_0S}{\ell} = \frac{10^6 \times 4\pi \times 10^{-7} \times \pi \times (0{,}02)^2}{0{,}6} \approx 2{,}6 \times 10^{-3}\ \text{H}$$

**4.** La tension $U_1$ aux bornes de la bobine : $U_1 = RI - e$ avec $e = -L\dfrac{di}{dt} = 0$ (courant constant), soit $U_1 = RI = 20 \times 2 = 40\ \text{V}$.

Caractéristiques du champ $\vec{B}$ à l'intérieur du solénoïde :
- direction : l'axe du solénoïde ;
- sens : donné par la règle de la main droite ;
- intensité : $B = \mu_0nI = \mu_0\dfrac{N}{\ell}I = 4\pi \times 10^{-7} \times \dfrac{1000}{0{,}6} \times 2 \approx 4{,}2 \times 10^{-3}\ \text{T}$.

**5.1.** Le flux varie lorsque l'intensité varie. Pour $0 \le t \le 6 \times 10^{-2}\ \text{s}$, c'est l'intervalle $[2 \times 10^{-2} ; 4 \times 10^{-2}]\ \text{s}$ (l'intensité est constante sur $[0 ; 2 \times 10^{-2}]$ et sur $[4 \times 10^{-2} ; 6 \times 10^{-2}]$).

**5.2.** Calcul de la f.é.m. d'auto-induction : $e = -\dfrac{d\Phi}{dt} = -L\dfrac{di}{dt}$.
- Sur $[2 \times 10^{-2} ; 4 \times 10^{-2}]$ : $\dfrac{di}{dt} = \dfrac{-0{,}3 - 0{,}3}{0{,}02} = -30\ \text{A/s}$, d'où $e = 2{,}6 \times 10^{-3} \times 30 \approx 0{,}08\ \text{V}$ ;
- sur $[0 ; 2 \times 10^{-2}]$ et $[4 \times 10^{-2} ; 6 \times 10^{-2}]$ : $e = 0$.

**5.3.** L'expression de la tension aux bornes de la bobine : $u = Ri - e$.
- Sur $[0 ; 2 \times 10^{-2}]$ : $i = 0{,}3\ \text{A}$, $u = 20 \times 0{,}3 = 6\ \text{V}$ ;
- sur $[2 \times 10^{-2} ; 4 \times 10^{-2}]$ : $i = -30t + 0{,}9$, $u = 20(-30t + 0{,}9) - 0{,}08 = -600t + 17{,}92$ (u en V, t en s) ;
- sur $[4 \times 10^{-2} ; 6 \times 10^{-2}]$ : $i = -0{,}3\ \text{A}$, $u = -6\ \text{V}$.
""", IND, "fichier", note="Le fichier donne aussi l'intervalle [6.10^-2 ; 8.10^-2] s (e = -0,08 V, i = 30t - 2,1), hors du domaine 0 ≤ t ≤ 6.10^-2 s demandé, et ne donne u que sous la forme u = ri - e ; les expressions de u sur chaque intervalle de [0 ; 6.10^-2] s sont complétées par BacUp.")

CHECKS = {
    "bac-c-2004-sn-pc-ex1": [
        "close(Rational(4, 10)*Rational(5, 10), Rational(2, 10)) and close(Rational(2, 10)*Rational(5, 10), Rational(1, 10)) and close(10**-2*Rational(11, 10)/20, Rational(55, 100)*10**-3) and close(10**-2*Rational(97, 10)/20, Rational(485, 100)*10**-3)",
        "close((5 - Rational(15, 10))*10**-3/40, Rational(875, 100)*10**-5) and close((Rational(45, 10) - Rational(24, 10))*10**-3/28, Rational(75, 10)*10**-5)",
    ],
    "bac-c-2004-sn-pc-ex2": [
        "close(5*10**-2*20/10, 10**-1) and abs(N(10**(Rational(118, 10) - 14)) - Rational(631, 100)*10**-3) < 10**-5 and abs(N(Rational(118, 10) - log((Rational(1, 10) - 10**(Rational(118, 10) - 14))/10**(Rational(118, 10) - 14), 10)) - Rational(106, 10)) < 0.05",
        "abs(N(100*5*10**-2*Rational(365, 10)/(30*1190)) - Rational(51, 10)*10**-3) < 5*10**-5 and close(Rational(225, 100)/(Rational(1, 10)*Rational(5, 10)), 45) and close((45 - 17)/14, 2)",
    ],
    "bac-c-2004-sn-pc-ex3": [
        "abs(N(sqrt(Rational(667, 100)*10**-11*6*10**24/(7*10**6))) - Rational(756, 100)*10**3) < 10 and abs(N(Rational(667, 100)*10**-11*6*10**24*200*(1/(64*10**5) - 1/(14*10**6))) - Rational(68, 10)*10**9) < 10**8",
        "abs(N(Rational(667, 100)*10**-11*6*10**24*200/2*(1/(7*10**6) - 1/(71*10**5))) - 8*10**7) < 10**6 and abs(N(2*pi*sqrt((Rational(15, 10)*10**11)**3/(Rational(667, 100)*10**-11*2*10**30))) - Rational(316, 100)*10**7) < 10**5",
    ],
    "bac-c-2004-sn-pc-ex4": [
        "close(8*Rational(1, 10)*Rational(2, 10)/16, 10**-2) and close(10**-2*Rational(1, 10)*Rational(2, 10), 2*10**-4) and close(2*10**-4*8, Rational(16, 10)*10**-3) and close(10*Rational(1, 10)*Rational(2, 10)/Rational(2, 100), 10)",
        "close(Rational(2, 100)*10/(Rational(1, 10)*Rational(2, 10)), 10) and close((20*Rational(1, 10)*Rational(2, 10) - Rational(2, 10))/Rational(2, 100), 10) and close(2*10*Rational(1, 10)/20 + Rational(1, 10), Rational(2, 10))",
    ],
    "bac-c-2004-sn-pc-ex5": [
        "close(1/10**-2, 100) and close(2*pi*100*Rational(125, 100)*10**-3, pi/4) and abs(N(1/(200*200*pi)) - 8*10**-6) < 10**-7",
        "close((100 - 36 - 16)/48, 1) and close(10*60/6 - 60, 40) and abs(N(40/(200*pi*sqrt(3))) - 37*10**-3) < 5*10**-4 and abs(N(1/(2*40/(200*pi*sqrt(3))*(200*pi)**2)) - Rational(34, 10)*10**-5) < 10**-6",
    ],
    "bac-c-2004-sc-pc-ex1": [
        "close(Rational(204, 10)*Rational(925, 10)/(20*Rational(925, 1000)), 102) and close((102 - 74)/14, 2) and close(3*12 + 5 + 16 + Rational(355, 10), Rational(925, 10))",
    ],
    "bac-c-2004-sc-pc-ex2": [
        "abs(N(Rational(1, 10)*31/30) - Rational(1, 10)) < 0.005 and close(Rational(345, 100)/(Rational(1, 10)*Rational(75, 100)), 46) and close((46 - 32)/14, 1) and close(Rational(1, 10)*28/58, Rational(14, 290))",
        "abs(N(Rational(1, 10)*30/58) - Rational(517, 100)*10**-2) < 10**-4 and abs(N(Rational(1, 10)*30/58 - Rational(1, 10)*28/58) - Rational(34, 10)*10**-3) < 10**-4 and abs(N(-log(Rational(1, 10)*28/58*10**-5/(Rational(1, 10)*2/58), 10)) - Rational(385, 100)) < 0.01 and close(75*Rational(2, 3), 50)",
    ],
    "bac-c-2004-sc-pc-ex3": [
        "close(60 - 100/(2*10*Rational(1, 2)), 50) and close(Rational(1, 2)*(10*Rational(1, 2) - Rational(3, 1)*100/(2*50)), 1) and close(sqrt(400 - 10*90/3), 10) and abs(N(100/(2*10*sin(pi/18))) - Rational(288, 10)) < 0.05",
    ],
    "bac-c-2004-sc-pc-ex4": [
        "close(Rational(8, 10)*10**-3*Rational(126, 10)*10**-3/Rational(24, 10), Rational(42, 10)*10**-6) and close(Rational(42, 10)*10**-6/7, Rational(6, 10)*10**-6) and close(2*Rational(8, 10)*10**-3*9*10**-3/Rational(24, 10), 6*10**-6)",
        "abs(N(Rational(6, 9)) - Rational(67, 100)) < 0.005 and abs(N(Rational(6, 11)) - Rational(55, 100)) < 0.005 and abs(N(Rational(6, 13)) - Rational(46, 100)) < 0.005 and close(Rational(6, 15), Rational(4, 10)) and close(10/50*Rational(1, 1), Rational(2, 10)) and close(cos(100*pi*Rational(115, 1000) - pi/2), -1) and close(cos(100*pi*Rational(115, 1000)), 0)",
    ],
    "bac-c-2004-sc-pc-ex5": [
        "close(1000/Rational(6, 10), 1/(Rational(6, 10)*10**-3)) and abs(N(1000*pi*Rational(4, 100)) - Rational(1257, 10)) < 0.05 and abs(N(10**6*4*pi*10**-7*pi*Rational(2, 100)**2/Rational(6, 10)) - Rational(26, 10)*10**-3) < 5*10**-5",
        "close(20*2, 40) and abs(N(4*pi*10**-7*1000/Rational(6, 10)*2) - Rational(42, 10)*10**-3) < 5*10**-5 and close((-Rational(3, 10) - Rational(3, 10))/Rational(2, 100), -30) and abs(N(Rational(263, 100)*10**-3*30) - Rational(8, 100)) < 0.002 and close(20*(-30*Rational(3, 100) + Rational(9, 10)), 0) and close(20*Rational(9, 10) - Rational(8, 100), Rational(1792, 100))",
    ],
}
