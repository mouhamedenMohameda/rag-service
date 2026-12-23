"""Physique-chimie — corrigés des épreuves de 2020 dont l'énoncé est vérifié
dans content/pc_sujets (le corrigé remplace alors le renvoi « tombé au bac »).

Énoncés : repris tels quels de content/pc_sujets/PC_<série>_2020_<session>.md
(vérifiés contre le PDF du sujet).

Corrigés, selon le fichier PC_<série>_2020_<session>_corrige.pdf servi par le site :
- fichier sans restriction d'usage : corrigé transcrit (``source="fichier"``) ;
  une partie absente est rédigée et marquée « *Complément BacUp (non officiel).* » ;
- fichier dont l'auteur interdit la modification ou l'usage commercial, ou pas de
  fichier : corrigé rédigé par BacUp selon les habitudes des correcteurs
  mauritaniens (``source="bacup"``, marqué « *Corrigé BacUp (non officiel).* ») ;
  le fichier ne sert qu'à vérifier les résultats, ses écarts vont dans ``note``.
Chaque application numérique est refaite dans CHECKS (fin de fichier).

Chargement (après simulation) :
    python scripts/load_enonces.py pc_corriges_2020 --apply
    python scripts/load_corrections.py pc_corriges_2020 --apply
"""

from pc_chapitres import AB, CH, CIN, LAP, MCU  # noqa: E402,F401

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


# ═══════════════════════════════ D 2020 — session normale ═════════════════════
# Fichier PC_D_2020_sn_corrige.pdf (« Préparé par : Abderrahmane Mohamed Ahmed »),
# sans mention de restriction → corrigés transcrits. L'exercice 3 est dans pc_cinematique.

_add("bac-d-2020-sn-pc-ex1", r"""
**Exercice 1 (4,75pts)**

Afin d'étudier la cinétique de décomposition de l'iodure d'hydrogène HI en diiode et dihydrogène, on place à la date t=0 dans un thermostat maintenu à 380°C des ampoules scellées identiques, contenant chacune la même quantité de matière en iodure d'hydrogène.

À la date t donnée, une ampoule est refroidie rapidement et ouverte.

Le diiode formé à cet instant est mis en solution et dosé par un volume V d'une solution de thiosulfate de sodium $Na_2S_2O_3$, de concentration C.

**1.1.** Pourquoi refroidit-on rapidement l'ampoule ?

**1.2.** Ecrire les demi-équations électroniques des couples oxydants réducteurs et l'équation bilan de la réaction correspondant au dosage. On donne : $E^0_{I_2/I^-} = 0{,}55V$ et $E^0_{S_4O_6^{2-}/S_2O_3^{2-}} = 0{,}08V$

**1.3.** Montrer que la quantité de matière du diiode formée à la date t est donnée par la relation $n(I_2) = \dfrac{CV}{2}$

**2.** Les courbes représentatives de la fonction $C_0=f(t)$ sont données par la figure pour deux températures. Où $C_0$ représente la concentration en diiode.

*D'après la figure :* $C_0$ en $10^{-2}\ \text{mol/L}$ (graduations 0 à 5), $t$ en min (graduations 0 à 500) ; deux courbes croissantes, celle de $\theta = 380\ °C$ au-dessus de celle de $\theta = 280\ °C$, avec leurs tangentes à l'origine : la tangente à $380\ °C$ passe par le point ($150\ \text{min}$ ; $5 \times 10^{-2}\ \text{mol/L}$), celle à $280\ °C$ par le point ($300\ \text{min}$ ; $5 \times 10^{-2}\ \text{mol/L}$) (lecture approchée).

**2.1.** Définir la vitesse instantanée de formation du diiode.

**2.2.** Calculer les vitesses de formation du diiode à t=0.

**2.3.** Quel facteur cinétique ces deux expériences mettent-elles en évidence ?
""", r"""
**1.1.** On refroidit rapidement l'ampoule pour provoquer un blocage cinétique de la décomposition de l'iodure d'hydrogène HI : la quantité de diiode n'évolue plus pendant le dosage.

**1.2.** Les demi-équations :
$$I_2 + 2e^- \rightleftharpoons 2I^- \qquad ; \qquad 2S_2O_3^{2-} \rightleftharpoons S_4O_6^{2-} + 2e^-$$
L'équation bilan de la réaction :
$$2S_2O_3^{2-} + I_2 \rightarrow S_4O_6^{2-} + 2I^-$$

**1.3.** À l'équivalence : $\dfrac{n(I_2)}{1} = \dfrac{n(S_2O_3^{2-})}{2} \Rightarrow n(I_2) = \dfrac{CV}{2}$

**2.1.** La vitesse instantanée de formation de $I_2$ est la dérivée de la concentration de $I_2$ par rapport au temps, $v = \dfrac{dC_0}{dt}$ ; elle correspond à la valeur du coefficient directeur de la tangente à la courbe à l'instant considéré.

**2.2.** On choisit deux points de chaque tangente à l'origine :
- pour $\theta = 280\ °C$ : $v_0(I_2) = \dfrac{5 \times 10^{-2}}{300} = 1{,}66 \times 10^{-4}\ \text{mol.L}^{-1}.\text{min}^{-1}$ ;
- pour $\theta = 380\ °C$ : $v_0(I_2) = \dfrac{5 \times 10^{-2}}{150} = 3{,}33 \times 10^{-4}\ \text{mol.L}^{-1}.\text{min}^{-1}$.

**2.3.** Le facteur cinétique responsable de la différence entre ces deux expériences est la température.
""", CIN, "fichier", chapitres=[CH], note="Vitesses à t = 0 lues sur les tangentes (valeurs approchées) ; demi-équation du thiosulfate écrite S4O6 (coquille S2O6 dans le fichier).")

_add("bac-d-2020-sn-pc-ex2", r"""
**Exercice 2 (4,25pts)**

**1.** On dispose d'un volume de 100mL d'une solution aqueuse $S_A$ d'acide méthanoïque HCOOH de concentration molaire $C_A=6.10^{-2}$ mol/L et de pH=2,49.

**1.1.** Donner la définition d'un acide faible et d'un acide fort. Cet acide est-il fort ou faible?

**1.2.** Ecrire l'équation de la réaction entre cet acide et l'eau.

**1.3.** Etablir le tableau d'avancement. Calculer le taux d'avancement final $\tau$ de cette réaction. Conclure.

**2.** Pour vérifier la valeur de la concentration $C_A$ de la solution $S_A$, on réalise un dosage acido-basique colorimétrique.

Dans un bécher, on verse un volume $V_A=5mL$ de cette solution et on y ajoute progressivement une solution aqueuse $S_B$ d'hydroxyde de sodium de concentration $C_B=0{,}05mol/L$. La couleur de la solution dosée change de teinte si on verse un volume de 6mL au moment où le pH devient pH=8,7.

**2.1.** Ecrire l'équation de la réaction du dosage.

**2.2.** Retrouver la valeur de $C_A$.

**2.3.** Choisir, en justifiant la réponse, l'indicateur coloré adéquat pour repérer l'équivalence parmi les indicateurs du tableau ci-dessous.

| Indicateur coloré | Hélianthine | B.B.T | Bleu de thymol |
|---|---|---|---|
| Zone de virage | 3 - 4,4 | 6 - 7,6 | 8 - 9,6 |

**2.4.** À quoi correspond le pH du mélange lorsqu'on verse un volume de 3mL de soude?
""", r"""
**1.1.** Un acide faible est une espèce chimique qui réagit partiellement avec l'eau en donnant l'ion $H_3O^+$. Un acide fort est une espèce chimique qui réagit totalement avec l'eau en donnant l'ion $H_3O^+$.

$pH \neq -\log C_A$ (car $-\log(6 \times 10^{-2}) = 1{,}22$) : HCOOH est un acide faible.

**1.2.** $HCOOH + H_2O \rightleftharpoons HCOO^- + H_3O^+$

**1.3.** Tableau d'avancement ($n_A = C_A V = 6 \times 10^{-3}\ \text{mol}$) :

| | Avancement | $HCOOH$ | $H_2O$ | $HCOO^-$ | $H_3O^+$ |
|---|---|---|---|---|---|
| $t = 0$ | $0$ | $6 \times 10^{-3}$ | excès | $0$ | $\approx 0$ |
| $t > 0$ | $x$ | $6 \times 10^{-3} - x$ | excès | $x$ | $x$ |
| $t_f$ | $x_f$ | $6 \times 10^{-3} - x_f$ | excès | $x_f$ | $x_f$ |

$$\tau = \frac{x_f}{n_A} = \frac{V\,[H_3O^+]}{V\,C_A} = \frac{[H_3O^+]}{C_A} = \frac{10^{-2{,}49}}{6 \times 10^{-2}} = 0{,}054 = 5{,}4\ \% < 1$$
Conclusion : la réaction de l'acide méthanoïque avec l'eau n'est pas totale, elle est limitée.

**2.1.** L'équation de la réaction du dosage : $HCOOH + OH^- \rightarrow HCOO^- + H_2O$

**2.2.** À l'équivalence : $n_A = n_B \Leftrightarrow C_A V_A = C_B V_{BE} \Rightarrow C_A = \dfrac{C_B V_{BE}}{V_A} = \dfrac{0{,}05 \times 6}{5} = 6 \times 10^{-2}\ \text{mol/L}$

**2.3.** L'indicateur coloré approprié est le bleu de thymol, car $pH_E = 8{,}7$ appartient à sa zone de virage $[8 - 9{,}6]$.

**2.4.** Pour $V_B = 3\ \text{mL}$ : $n_A = 3 \times 10^{-4}\ \text{mol}$ et $n_B = 1{,}5 \times 10^{-4}\ \text{mol}$, donc $n_A = 2n_B$ : c'est la demi-équivalence. La solution est un mélange tampon et son pH est égal au $pK_a$ du couple $HCOOH/HCOO^-$.
""", AB, "fichier", note="Le fichier écrit 10^-8 pour H3O+ à t = 0 ; on écrit ≈ 0 (apport négligeable de l'eau).")

_add("bac-d-2020-sn-pc-ex4", r"""
**Exercice 4 (5,5pts)**

Le poids de l'électron sera négligeable devant les autres forces appliquées.

**1.** Un faisceau d'électrons est émis sans vitesse par une cathode C et accéléré par une anode A à l'aide d'une différence de potentiel $U_0=V_A-V_C$.

**1.1.** Déterminer le signe de $U_0$ appliquée entre C et A et calculer sa valeur si $AC=d_0=3cm$ et $E=6.10^3V/m$.

**1.2.** Calculer la vitesse $V_0$ de l'électron lorsqu'il arrive en O'.

On donne : $e=1{,}6.10^{-19}C$, $m=9.10^{-31}kg$.

**2.** En O, les électrons pénètrent avec la vitesse $\vec{V}_0$ dans une zone où règne un champ électrique dû à une tension U existant entre deux plaques $P_1$ et $P_2$ de longueur l et distantes de d. (voir fig3)

**2.1.** Etablir l'expression de l'équation de la trajectoire de l'électron entre les plaques. Donner cette expression en fonction de $U_0$, U et d. Préciser sa nature.

**2.2.** Déterminer la valeur de la tension U si la déviation angulaire électrique est telle que $\tan\alpha=0{,}3$. On donne : l=d=4cm.

**3.** On remplace le champ électrique $\vec{E}$ par un champ magnétique $\vec{B}$ crée dans une zone carré MNPQ de coté a=4cm.

Les électrons pénètrent dans cette zone au point O avec la vitesse $\vec{V}_0$. (Voir fig4).

**3.1.** Déterminer la nature du mouvement de l'électron dans le champ magnétique $\vec{B}$. Donner l'expression du rayon de la trajectoire en fonction de m, e, B et $U_0$.

**3.2.** Déterminer la valeur de la déviation angulaire magnétique $\alpha'$ si les électrons sortent entre P et N. On donne : $B=2{,}25.10^{-4}T$.

**3.3.** Quelle est la valeur de B pour que l'électron effectue un quart de cercle ?
""", r"""
**1.1.** Les électrons sont chargés négativement ; ils se déplacent de C vers A sous l'action de la force électrique $\vec{F}_e$. Ils sont donc attirés par A, qui est chargée positivement, et C est chargée négativement : $V_A > V_C \Rightarrow V_A - V_C > 0 \Rightarrow U_0 > 0$.
$$U_0 = d_0 E = 3 \times 10^{-2} \times 6 \times 10^3 = 180\ \text{V}$$

**1.2.** Théorème de l'énergie cinétique entre C et A :
$$\Delta E_c = W_{\vec{F}_e} \Rightarrow \frac{1}{2} m V_0^2 = e U_0 \Rightarrow V_0 = \sqrt{\frac{2eU_0}{m}} = \sqrt{\frac{2 \times 1{,}6 \times 10^{-19} \times 180}{9 \times 10^{-31}}} = 8 \times 10^6\ \text{m/s}$$

**2.1.** Conditions initiales : $O\,(x_0 = 0\ ;\ y_0 = 0)$, $\vec{V}_0\,(V_{0x} = V_0\ ;\ V_{0y} = 0)$.

$\sum \vec{F}_{app} = m\vec{a} \Rightarrow \vec{F}_e = m\vec{a}$

- Projection suivant l'axe $(Ox)$ : $m a_x = 0 \Rightarrow a_x = 0$ : mouvement rectiligne uniforme, $x = V_0\,t$ ①.
- Projection suivant l'axe $(Oy)$ : $m a_y = F_e \Rightarrow a_y = \dfrac{|q|E}{m} = cst$ : mouvement rectiligne uniformément varié, $y = \dfrac{1}{2} a_y t^2 = \dfrac{eE}{2m} t^2$ ②.

De ① $t = \dfrac{x}{V_0}$, on remplace dans ② : $y = \dfrac{eE}{2mV_0^2} x^2$.

Avec $E = \dfrac{U}{d}$ et $V_0^2 = \dfrac{2eU_0}{m}$ :
$$y = \frac{U}{4dU_0} x^2$$
La trajectoire est parabolique.

**2.2.** Les électrons sortent du champ au point S, d'abscisse $x_S = l$ :
$$\tan\alpha = \frac{V_{yS}}{V_{xS}} = \left(\frac{dy}{dx}\right)_S = \frac{U\,l}{2dU_0}$$
Avec $l = d$ : $\tan\alpha = \dfrac{U}{2U_0} \Rightarrow U = 2U_0 \tan\alpha = 2 \times 180 \times 0{,}3 = 108\ \text{V}$

**3.1.** $m\vec{a} = \sum \vec{F}_{app} = \vec{F}_m \Rightarrow m\vec{a} = q\vec{V} \wedge \vec{B} \Rightarrow \vec{a} = \dfrac{q}{m}\vec{V} \wedge \vec{B}$

À tout instant $\vec{a} \perp \vec{V}$ : l'accélération tangentielle est nulle, $a_t = \dfrac{dV}{dt} = 0 \Rightarrow V = V_0 = cst$ : le mouvement est uniforme.

Projection suivant l'axe normal : $a_n = \dfrac{V_0^2}{R} = \dfrac{|q|V_0 B}{m} \Rightarrow R = \dfrac{mV_0}{|q|B} = cst$ : le mouvement est circulaire.

Donc le mouvement est circulaire uniforme, de rayon
$$R = \frac{mV_0}{eB} = \frac{1}{B}\sqrt{\frac{2mU_0}{e}}$$

**3.2.** $R = \dfrac{1}{2{,}25 \times 10^{-4}}\sqrt{\dfrac{2 \times 9 \times 10^{-31} \times 180}{1{,}6 \times 10^{-19}}} = 0{,}20\ \text{m} = 20\ \text{cm}$.

Les électrons sortent entre P et N après avoir parcouru la largeur $a$ du champ : $\sin\alpha' = \dfrac{a}{R} = \dfrac{4}{20} = 0{,}2 \Rightarrow \alpha' \approx 11{,}5°$.

**3.3.** Pour que l'électron effectue un quart de cercle, $R = \dfrac{a}{2}$ :
$$B = \frac{1}{R}\sqrt{\frac{2mU_0}{e}} = \frac{2}{a}\sqrt{\frac{2mU_0}{e}} = \frac{2}{4 \times 10^{-2}} \times 4{,}5 \times 10^{-5} = 2{,}25 \times 10^{-3}\ \text{T}$$
""", MCU, "fichier", chapitres=[LAP], note="Écart corrigé : le fichier donne α' = 20° alors que sin α' = 0,2 donne α' ≈ 11,5°.")


# ═══════════════════════════════ D 2020 — session complémentaire ═══════════════
# Fichier PC_D_2020_sc_corrige.pdf (« Proposition de corrigé D 2020 SC »), sans
# mention de restriction → corrigés transcrits. Les exercices 3 et 4 sont dans
# pc_cinematique.

_add("bac-d-2020-sc-pc-ex1", r"""
**Exercice 1 (4,5pts)**

Pour réaliser la réaction entre l'eau oxygénée $H_2O_2$ et les ions iodures $I^-$, on dispose des solutions suivantes:

- Solution d'iodure de potassium, de concentration $C_1=0{,}1mol/L$.

- Solution d'eau oxygénée, de concentration $C_2=0{,}1mol/L$

- Solution d'acide sulfurique très concentrée.

L'équation bilan de cette réaction lente et totale s'écrit : $H_2O_2 + 2I^- + 2H_3O^+ \rightarrow I_2 + 4H_2O$

Le mélange des réactifs ayant été fait à la date t=0.

À différentes dates, on effectue des prélèvements du milieu réactionnel et on dose le diiode formé.

Les mesures ont permis de tracer les deux courbes données sur la figure ci-dessous représentant l'avancement pour les deux expériences suivantes :

| Expérience n° | 1 | 2 |
|---|---|---|
| Solution d'iodure de potassium | 90mL | 50mL |
| Eau oxygénée | 10mL | 10mL |
| Eau distillée | ; 40mL |  |

**1.1.** L'ion $H_3O^+$ joue-t-il le rôle d'un réactif ou d'un catalyseur ? Justifier.

**1.2.** Calculer la quantité de matière initiale d'eau oxygénée $H_2O_2$ et d'ions iodure $I^-$ introduite dans chacun des deux mélanges. Quel est le réactif limitant ?

**2.**

*D'après la figure :* avancement $x$ en mmol (graduations 0 à 1), $t$ en min (graduations 0 à 70) ; la courbe $C_1$ monte vite puis atteint un palier à $1\ \text{mmol}$ ; la courbe $C_2$ croît lentement (environ $0{,}45\ \text{mmol}$ à $50\ \text{min}$). Tangentes tracées à $t = 20\ \text{min}$ : pour $C_1$, elle passe par A ($0$ ; $0{,}6\ \text{mmol}$) et B ($45\ \text{min}$ ; $1{,}2\ \text{mmol}$) ; pour $C_2$, par C ($0$ ; $0{,}06\ \text{mmol}$) et D ($60\ \text{min}$ ; $0{,}6\ \text{mmol}$).

**2.1.** Déterminer graphiquement la vitesse instantanée de la réaction à la date t=20min pour chacune des deux courbes $C_1$ et $C_2$.

**2.2.** Déduire la vitesse de disparition de $I^-$ à cette date pour chacune des expériences.

**2.3.** Préciser le facteur cinétique qui justifie la disposition relative des deux courbes. Faire associer alors à chaque expérience la courbe correspondante.

**3.** Peut-on à l'aide d'une seule courbe, mettre en évidence l'influence de ce facteur ? Comment ?

**4.** Déterminer le temps $t_{1/2}$ de la demi-réaction pour l'expérience 1.
""", r"""
**1.1.** L'ion $H_3O^+$ est un réactif, car il apparaît dans l'équation de la réaction : il est consommé par la réaction.

**1.2.** Quantités de matière initiales :
- ions iodure : $(n_{I^-})_1 = C_1 V_1 = 0{,}1 \times 90 \times 10^{-3} = 9 \times 10^{-3}\ \text{mol}$ et $(n_{I^-})_2 = 0{,}1 \times 50 \times 10^{-3} = 5 \times 10^{-3}\ \text{mol}$ ;
- eau oxygénée : $(n_{H_2O_2})_1 = (n_{H_2O_2})_2 = C_2 V_2 = 0{,}1 \times 10^{-2} = 10^{-3}\ \text{mol}$.

Réactif limitant :
- expérience 1 : $\dfrac{(n_{I^-})_1}{2} = 4{,}5 \times 10^{-3}\ \text{mol} > \dfrac{(n_{H_2O_2})_1}{1} = 10^{-3}\ \text{mol}$ : $H_2O_2$ est le réactif limitant ;
- expérience 2 : $\dfrac{(n_{I^-})_2}{2} = 2{,}5 \times 10^{-3}\ \text{mol} > 10^{-3}\ \text{mol}$ : $H_2O_2$ est le réactif limitant.

**2.1.** La vitesse correspond au coefficient directeur de la tangente à la courbe au point d'abscisse $20\ \text{min}$ :
- pour $C_1$ : $v_1 = \dfrac{x_B - x_A}{t_B - t_A} = \dfrac{(1{,}2 - 0{,}6) \times 10^{-3}}{45 - 0} = 1{,}33 \times 10^{-5}\ \text{mol/min}$ ;
- pour $C_2$ : $v_2 = \dfrac{x_D - x_C}{t_D - t_C} = \dfrac{(0{,}6 - 0{,}06) \times 10^{-3}}{60 - 0} = 0{,}9 \times 10^{-5}\ \text{mol/min}$.

**2.2.** D'après l'équation, $v(I^-) = 2v$ :
- pour $C_1$ : $v_1(I^-) = 2v_1 = 2{,}66 \times 10^{-5}\ \text{mol/min}$ ;
- pour $C_2$ : $v_2(I^-) = 2v_2 = 1{,}8 \times 10^{-5}\ \text{mol/min}$.

**2.3.** Le facteur cinétique responsable de la différence entre ces deux vitesses est la concentration : la concentration de $I^-$ est plus grande dans la 1$^{re}$ expérience que dans la 2$^e$. La courbe $C_1$, la plus proche de l'axe des ordonnées, correspond à la réaction la plus rapide, donc à la 1$^{re}$ expérience ; la courbe $C_2$ correspond à la 2$^e$ expérience.

**3.** Oui : à l'aide d'une seule courbe, on peut mettre en évidence l'influence de ce facteur en calculant les vitesses à des instants différents (les réactifs s'épuisent, la vitesse diminue).

**4.** Le temps de demi-réaction est la date à laquelle $x = \dfrac{x_f}{2} = 0{,}5\ \text{mmol}$ ; pour $C_1$ : $t_{1/2} \approx 7\ \text{min}$.
""", CIN, "fichier", note="Le fichier écrit 4.10^-3 et 2.10^-3 mol pour n(I-)/2 ; on donne 4,5.10^-3 et 2,5.10^-3 mol (même conclusion).")

_add("bac-d-2020-sc-pc-ex2", r"""
**Exercice 2 (4,5pts)**

On dispose d'une bouteille de vinaigre dont on veut déterminer le degré d'acidité, c'est-à-dire la masse d'acide acétique (éthanoïque $CH_3-COOH$), exprimée en gramme présente dans 100g de vinaigre.

On admet que le seul acide présent dans le vinaigre est l'acide acétique et que la densité du vinaigre est égale à 1,01.

On dilue 10fois le vinaigre pour obtenir une solution S.

On réalise un dosage de 20mL de la solution S à l'aide d'une solution de soude de concentration $C_B=0{,}1mol/L$.

**1.** Citer le matériel nécessaire pour réaliser cette dilution.

**2.** L'équivalence est obtenue pour 20,8mL de soude versée.

**2.1.** Quelle est la concentration $C_A$ de la solution S ?

**2.2.** Quelle est la concentration C en acide du vinaigre ?

**2.3.** Quel est le degré d'acidité du vinaigre ?

**3.1.** Quel volume de soude de concentration 0,1mol/L doit-on verser dans 20mL d'acide acétique de concentration 0,1mol/L afin d'obtenir une solution de pH=4,8.

**3.2.** Quelles sont les caractéristiques de cette solution obtenue.

On donne: C=12g/mol; H=1g/mol; O=16g/mol, pKa du couple : acide éthanoïque/ion éthanoate= 4,8.
""", r"""
**1.** Le matériel nécessaire à la dilution : une pipette jaugée de volume $V_0$ et une fiole jaugée de volume $V = 10V_0$.

**2.1.** À l'équivalence : $C_A V_A = C_B V_{BE} \Rightarrow C_A = \dfrac{C_B V_{BE}}{V_A} = \dfrac{0{,}1 \times 20{,}8}{20} = 1{,}04 \times 10^{-1}\ \text{mol/L}$

**2.2.** $C = 10\,C_A = 1{,}04\ \text{mol/L}$

**2.3.** Le degré d'acidité est la masse d'acide (en g) dans $100\ \text{g}$ de vinaigre :
$$d° = \frac{C_m \times 100}{\rho} = \frac{C\,M \times 100}{d\,\rho_{eau}} = \frac{1{,}04 \times 60 \times 100}{1{,}01 \times 10^3} = 6{,}18$$

**3.1.** $pH = pK_a = 4{,}8$ : on est à la demi-équivalence, $n_A = 2n_B \Leftrightarrow C_A V_A = 2C_B V_B$ :
$$V_B = \frac{C_A V_A}{2C_B} = \frac{0{,}1 \times 20}{2 \times 0{,}1} = 10\ \text{mL}$$

**3.2.** Comme $pH = pK_a$, cette solution est une solution tampon : elle maintient approximativement le même pH malgré l'addition de petites quantités d'un acide ou d'une base, ou malgré une dilution.
""", AB, "fichier")


CHECKS = {
    "bac-d-2020-sn-pc-ex1": [
        "abs(N(Rational(5, 100)/300) - Rational(166, 1000000)) < 0.000001",
        "abs(N(Rational(5, 100)/150) - Rational(333, 1000000)) < 0.000001",
    ],
    "bac-d-2020-sn-pc-ex2": [
        "abs(N(10**Rational(-249, 100)/Rational(6, 100)) - Rational(54, 1000)) < 0.0005",
        "close(Rational(5, 100)*6/5, Rational(6, 100))",
        "close(Rational(6, 100)*5*10**-3, 3*10**-4) and close(Rational(5, 100)*3*10**-3, Rational(15, 10)*10**-4)",
    ],
    "bac-d-2020-sn-pc-ex4": [
        "close(3*10**-2*6*10**3, 180)",
        "close(sqrt(2*Rational(16, 10)*10**-19*180/(9*10**-31)), 8*10**6)",
        "close(2*180*Rational(3, 10), 108)",
        "close(sqrt(2*9*10**-31*180/(Rational(16, 10)*10**-19))/(Rational(225, 100)*10**-4), Rational(2, 10))",
        "abs(N(asin(Rational(2, 10))*180/pi) - Rational(115, 10)) < 0.05",
        "close(2/(4*10**-2)*sqrt(2*9*10**-31*180/(Rational(16, 10)*10**-19)), Rational(225, 100)*10**-3)",
    ],
    "bac-d-2020-sc-pc-ex1": [
        "close(Rational(1, 10)*90*10**-3, 9*10**-3) and close(Rational(1, 10)*10**-2, 10**-3)",
        "abs(N(Rational(6, 10)*10**-3/45) - Rational(133, 10000000)) < 0.0000001",
        "close(Rational(54, 100)*10**-3/60, Rational(9, 10)*10**-5)",
    ],
    "bac-d-2020-sc-pc-ex2": [
        "close(Rational(1, 10)*Rational(208, 10)/20, Rational(104, 1000))",
        "abs(N(Rational(104, 100)*60*100/(Rational(101, 100)*1000)) - Rational(618, 100)) < 0.005",
        "close(Rational(1, 10)*20/(2*Rational(1, 10)), 10)",
    ],
}
