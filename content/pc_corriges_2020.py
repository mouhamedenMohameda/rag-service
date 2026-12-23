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

from pc_chapitres import AB, CH, CIN, GRAV, IND, LAP, MCU, OSC  # noqa: E402,F401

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
""", CIN, "fichier", note="Vitesses à t = 0 lues sur les tangentes (valeurs approchées) ; demi-équation du thiosulfate écrite S4O6 (coquille S2O6 dans le fichier).")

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


# ═══════════════════════════════ C 2020 — session normale ═════════════════════
# Fichier PC_C_2020_sn_corrige.pdf : « Correction de Baccalauréat 2020 » avec
# barème, sans restriction d'auteur → corrigés transcrits, erreurs en note.

_add("bac-c-2020-sn-pc-ex1", r"""
**Exercice 1 (4pts)**

Afin d'étudier la cinétique de décomposition de l'iodure d'hydrogène HI en diiode et dihydrogène, on place à la date t=0 dans un thermostat maintenu à 380°C des ampoules scellées identiques, contenant chacune la même quantité de matière en iodure d'hydrogène.

À la date t donnée, une ampoule est refroidie rapidement et ouverte.

Le diiode formé à cet instant est mis en solution et dosé par un volume V d'une solution de thiosulfate de sodium $Na_2S_2O_3$, de concentration C.

**1.1.** Pourquoi refroidit-on rapidement l'ampoule ?

**1.2.** Ecrire les demi-équations électroniques des couples oxydants réducteurs et l'équation bilan de la réaction correspondant au dosage. On donne : $E^0_{I_2/I^-} = 0{,}55V$ et $E^0_{S_4O_6^{2-}/S_2O_3^{2-}} = 0{,}08V$

**1.3.** Montrer que la quantité de matière du diiode formée à la date t est donnée par la relation $n(I_2) = \dfrac{CV}{2}$

**2.** Les courbes représentatives de la fonction $C_0=f(t)$ sont données par la figure pour deux températures. Où $C_0$ représente la concentration en diiode.

*D'après la figure :* $C_0$ en $10^{-2}\ \text{mol/L}$, $t$ en min ; les deux courbes partent de l'origine ; la courbe à $\theta = 380\ °C$ est au-dessus de celle à $\theta = 280\ °C$ ; la tangente à l'origine de la courbe à $380\ °C$ passe par le point ($150\ \text{min}$ ; $5$), celle de la courbe à $280\ °C$ par le point ($300\ \text{min}$ ; $5$) (lecture approchée).

**2.1.** Définir la vitesse instantanée de formation du diiode.

**2.2.** Calculer les vitesses de formation du diiode à t=0.

**2.3.** Quel facteur cinétique ces deux expériences mettent-elles en évidence ?

""", r"""
**1.1.** On refroidit rapidement l'ampoule pour bloquer la décomposition de HI au cours du dosage (la température est un facteur cinétique).

**1.2.** Réaction du dosage. Les demi-équations électroniques : $I_2 + 2e^- \rightarrow 2I^-$ et $2S_2O_3^{2-} \rightarrow S_4O_6^{2-} + 2e^-$.

L'équation-bilan : $I_2 + 2S_2O_3^{2-} \rightarrow 2I^- + S_4O_6^{2-}$ ($I_2$, de potentiel plus élevé, oxyde $S_2O_3^{2-}$).

**1.3.** À l'équivalence, les réactifs sont introduits dans les proportions stœchiométriques de la réaction de dosage : ils sont tous deux intégralement consommés.
$$\frac{n(I_2)}{1} = \frac{n(S_2O_3^{2-})}{2} \text{ avec } n(S_2O_3^{2-}) = CV \Rightarrow n(I_2) = \frac{CV}{2}$$

**2.1.** La vitesse de formation de $I_2$ à l'instant t est $V_{for}(I_2) = \dfrac{dn(I_2)}{dt}$, avec $n(I_2) = V[I_2]$ ($V$ volume total), soit $V_{for}(I_2) = V\dfrac{d[I_2]}{dt}$ : elle est égale au coefficient directeur de la tangente à la courbe $n(I_2) = f(t)$ au point d'abscisse t. La vitesse volumique de formation de $I_2$ est $V_{vol}(I_2) = \dfrac{d[I_2]}{dt}$.

**2.2.** Les vitesses volumiques de formation de $I_2$ à $t = 0$ (coefficients directeurs des tangentes à l'origine) :
- pour $\theta = 280\ °C$ : $V_{vol}(I_2) = \dfrac{5 \times 10^{-2}}{300} = 1{,}67 \times 10^{-4}\ \text{mol.L}^{-1}.\text{min}^{-1}$ ;
- pour $\theta = 380\ °C$ : $V_{vol}(I_2) = \dfrac{5 \times 10^{-2}}{150} = 3{,}33 \times 10^{-4}\ \text{mol.L}^{-1}.\text{min}^{-1}$.

**2.3.** Le facteur cinétique mis en évidence est la température du milieu réactionnel.
""", CIN, "fichier")

_add("bac-c-2020-sn-pc-ex2", r"""
**Exercice 2 (3pts)**

**1.** L'acide benzoïque est un corps solide blanc de formule $C_6H_5COOH$; il se trouve dans certaines plantes. On représente cet acide par AH.

On dissout une masse m=122mg de l'acide benzoïque pour obtenir une solution aqueuse $S_A$ de volume V=100mL. On mesure le pH de cette solution et on trouve pH=3,1

**1.1.** Calculer la concentration molaire volumique $C_A$ de la solution $S_A$.

**1.2.** Ecrire l'équation de la réaction entre l'acide et l'eau.

**1.3.** Montrer que la constante pKa du couple $AH/A^-$ peut s'écrire : $pKa=-\log\dfrac{[H_3O^+]^2}{C_A-[H_3O^+]}$.

Calculer pKa.

**2.** On mélange un volume $V_A=40mL$ de la solution $S_A$ d'acide benzoïque avec un volume $V_B=5mL$ d'une solution d'hydroxyde de sodium de concentration $C_B$.

On mesure le pH du mélange et on trouve pH=3,8.

**2.1.** Ecrire l'équation de la réaction réalisée.

**2.2.** Calculer la quantité de matière $n(OH^-)$ qui se trouve dans ce mélange.

On donne: C: 12g/mol; H:1g/mol ; O : 16g/mol.

""", r"""
**1.1.** $C_A = \dfrac{n}{V} = \dfrac{m}{MV}$ avec $M = 7 \times 12 + 6 \times 1 + 2 \times 16 = 122\ \text{g.mol}^{-1}$ :
$$C_A = \frac{122 \times 10^{-3}}{122 \times 0{,}1} = 10^{-2}\ \text{mol.L}^{-1}$$

**1.2.** $C_6H_5COOH + H_2O \rightleftharpoons C_6H_5COO^- + H_3O^+$

**1.3.** $pK_a = -\log K_a$ avec $K_a = \dfrac{[H_3O^+][C_6H_5COO^-]}{[C_6H_5COOH]}$.

$[C_6H_5COO^-] \approx [H_3O^+]$ (électroneutralité, $[OH^-]$ négligeable) et $[C_6H_5COOH] = C_A - [C_6H_5COO^-] = C_A - [H_3O^+]$ (conservation de la matière), d'où $K_a = \dfrac{[H_3O^+]^2}{C_A - [H_3O^+]}$ et
$$pK_a = -\log\frac{[H_3O^+]^2}{C_A - [H_3O^+]}$$
A.N. : $[H_3O^+] = 10^{-3{,}1}$, $pK_a \approx 4{,}16$.

**2.1.** $C_6H_5COOH + OH^- \rightarrow C_6H_5COO^- + H_2O$

**2.2.** Dans le mélange, $[OH^-] = 10^{pH - 14}$, d'où $n(OH^-) = (V_A + V_B) \times 10^{pH - 14} = 45 \times 10^{-3} \times 10^{-10{,}2} \approx 2{,}84 \times 10^{-12}\ \text{mol}$.
""", AB, "fichier", note="Écart corrigé en 2.2 : avec VA + VB = 45 mL, n(OH-) ≈ 2,84.10^-12 mol (le fichier donne 3,15.10^-12 mol, valeur obtenue avec 50 mL).")

_add("bac-c-2020-sn-pc-ex3", r"""
**Exercice 3 (4,5pts)**

On néglige les frottements sauf dans la question 2.

**1.** Un ouvrier exerce sur un solide de masse m, par l'intermédiaire d'une corde inextensible et de masse négligeable faisant l'angle $\beta$, comme l'indique la figure 2, une force constante $\vec{F}$ pour le faire monter à partir du repos d'une position A à une position B distante de d, selon la ligne de plus grande pente d'un plan incliné d'un angle $\alpha$ par rapport à l'horizontale.

**1.1.** Déterminer la nature du mouvement et établir son équation horaire, l'origine des abscisses x étant le point A.

Faire les applications numériques.

On donne :$\cos\beta=0{,}9$, $\sin\beta=0{,}42$, F=152,5 N, m = 25 kg, $\alpha$= 30°.

**1.2.** Sachant que d = 4 m ; calculer le travail de la tension $\vec{T}$ de la corde, lors de son déplacement de la position A à la position B. Préciser son caractère.

**1.3.** Donner les expressions des travaux des autres forces appliquées au solide pendant ce déplacement, en précisant leurs caractères.

**2.** On considère maintenant que le plan incliné exerce sur le solide une force de frottement $\vec{f}$ constante.

On constate que l'ouvrier doit exercer une force F'=162,5N pour déplacer le solide de A vers B avec la même accélération. Déduire la valeur de cette force de frottement.

**3.** Etablir en fonction de x, les expressions des énergies potentielle de pesanteur $E_P(x)$, cinétique Ec(x) et mécanique $E_m(x)$ du solide lorsque ce dernier occupe une position d'abscisse x quelconque entre A et B.

L'origine de l'énergie potentielle de pesanteur est le plan horizontal passant par le point B.

**4.** Lorsque le solide passe en B la force $\vec{F}$ exercée par l'ouvrier est supprimée ; il continue alors son mouvement pour atteindre le point C avec une vitesse nulle. En déduire la distance BC.

""", r"""
**1.1.** Appliquons la R.F.D. : $\vec{P} + \vec{R} + \vec{F} = m\vec{a}$. Par la projection sur le sens du mouvement : $F\cos\beta - mg\sin\alpha = ma$, d'où
$$a = \frac{F\cos\beta}{m} - g\sin\alpha = \frac{152{,}5 \times 0{,}9}{25} - 10 \times 0{,}5 = 0{,}49\ \text{m.s}^{-2}$$
Le mouvement est donc rectiligne uniformément varié, avec $x_0 = 0$ et $V_0 = 0$ : l'équation horaire du mouvement est $x = 0{,}245\,t^2$.

**1.2.** Le travail de la force exercée par la corde : $W_{A \to B}(\vec{F}) = Fd\cos\beta = 152{,}5 \times 4 \times 0{,}9 = 549\ \text{J}$ : c'est un travail moteur.

**1.3.** $W_{A \to B}(\vec{P}) = -mgd\sin\alpha = -25 \times 10 \times 4 \times 0{,}5 = -500\ \text{J}$ : c'est un travail résistant.

$W_{A \to B}(\vec{R}) = 0$ ($\vec{R}$ perpendiculaire au déplacement) : c'est un travail nul.

**2.** Appliquons la R.F.D. dans ce cas : $\vec{P} + \vec{N} + \vec{F}' + \vec{f} = m\vec{a}$. Par la projection sur le sens du mouvement : $F'\cos\beta - mg\sin\alpha - f = ma$, d'où
$$f = F'\cos\beta - m(g\sin\alpha + a) = 162{,}5 \times 0{,}9 - 25 \times (5 + 0{,}49) = 9\ \text{N}$$

**3.** $E_p(x) = -mg(d - x)\sin\alpha \Rightarrow E_p(x) = mg\sin\alpha\,x - mgd\sin\alpha$ ; A.N. : $E_p(x) = 125x - 500$ (en J).

$E_c = \dfrac{1}{2}mV^2$ avec $V^2 = 2ax = 2\left(\dfrac{F\cos\beta}{m} - g\sin\alpha\right)x$, d'où $E_c(x) = (F\cos\beta - mg\sin\alpha)x$ ; A.N. : $E_c(x) = 12{,}25x$.

$E_m = E_c + E_p \Rightarrow E_m(x) = F\cos\beta\,x - mgd\sin\alpha$ ; A.N. : $E_m(x) = 137{,}25x - 500$.

**4.** Au cours du mouvement entre B et C, le système (solide-Terre) est conservatif : $E_m = cste$. $E_m(B) = (F\cos\beta - mg\sin\alpha)d$ et $E_m(C) = mgBC\sin\alpha$ ; $E_m(C) = E_m(B) \Rightarrow$
$$BC = \frac{(F\cos\beta - mg\sin\alpha)d}{mg\sin\alpha} = \frac{12{,}25 \times 4}{125} = 0{,}392\ \text{m}$$
""", CH, "fichier", note="Écart corrigé en 1.3 : W(P) = −mgd sin α = −500 J (le fichier écrit −125 J, valeur de mg sin α) ; les expressions de 3 du fichier (Ep = 125x − 500) confirment −500 J.")

_add("bac-c-2020-sn-pc-ex4", r"""
**Exercice 4 (4,5pts)**

Le poids de l'électron sera négligeable devant les autres forces appliquées.

**1.** Un faisceau d'électrons est émis sans vitesse par une cathode C et accéléré par une anode A à l'aide d'une différence de potentiel $U_0=V_A-V_C$.

**1.1.** Déterminer le signe de $U_0$ appliquée entre C et A et calculer sa valeur si $AC=d_0=3cm$ et $E=6.10^3V/m$.

**1.2.** Calculer la vitesse $V_0$ de l'électron lorsqu'il arrive en O'.

On donne : $e=1{,}6.10^{-19}C$, $m=9.10^{-31}kg$.

**2.** En O, les électrons pénètrent avec la vitesse $\vec{V}_0$ dans une zone où règne un champ électrique dû à une tension U existant entre deux plaques $P_1$ et $P_2$ de longueur $l$ et distantes de d. (voir fig3)

**2.1.** Etablir l'expression de l'équation de la trajectoire de l'électron entre les plaques. Donner cette expression en fonction de $U_0$, U et d.

Préciser sa nature.

**2.2.** Déterminer la valeur de la tension U si la déviation angulaire électrique est telle que $\tan\alpha=0{,}3$. On donne : $l$=d=4cm.

**3.** On remplace le champ électrique $\vec{E}$ par un champ magnétique $\vec{B}$ crée dans une zone carré MNPQ de coté a=4cm.

Les électrons pénètrent dans cette zone au point O avec la vitesse $\vec{V}_0$. (Voir fig4).

**3.1.** Déterminer la nature du mouvement de l'électron dans le champ magnétique $\vec{B}$.

Donner l'expression du rayon de la trajectoire en fonction de m, e, B et $U_0$.

**3.2.** Déterminer la valeur de la déviation angulaire magnétique $\alpha'$ si les électrons sortent entre P et N. On donne : $B=2{,}25.10^{-4}T$.

**3.3.** Quelle est la valeur de B pour que l'électron effectue un quart de cercle ?

""", r"""
**1.1.** Les électrons, de charge $-e$, sont accélérés vers la plaque A par des charges positives et repoussés par les charges négatives de la plaque C : nécessairement $U_0 = V_A - V_C > 0$, c'est une tension positive.

$U_0 = Ed_0 = 6 \times 10^3 \times 3 \times 10^{-2} = 180\ \text{V}$.

**1.2.** Appliquons le théorème de l'énergie cinétique entre C et A : $\Delta E_c = W_{\vec{F}}$, soit $\dfrac{1}{2}mV_0^2 - 0 = q(V_C - V_A) = -e(-U_0)$, d'où
$$V_0 = \sqrt{\frac{2eU_0}{m}} = \sqrt{\frac{2 \times 1{,}6 \times 10^{-19} \times 180}{9 \times 10^{-31}}} = 8 \times 10^6\ \text{m.s}^{-1}$$

**2.1.** $t = 0$ est l'instant de pénétration entre les plaques $P_1$ et $P_2$ en O : $x_0 = 0$, $y_0 = 0$, $V_{0x} = V_0$, $V_{0y} = 0$. La seule force appliquée est la force électrostatique $\vec{F} = q\vec{E}$, dirigée vers $P_1$ ; alors $\vec{F} = m\vec{a}$ d'où
$$a_x = 0 \quad ; \quad a_y = \frac{eE}{m} = \frac{eU}{md}$$
$V_x = V_0$ et $V_y = \dfrac{eU}{md}t$ ; les équations horaires sont $x = V_0t$ et $y = \dfrac{eU}{2md}t^2$.

L'équation de la trajectoire est $y = \dfrac{eU}{2mdV_0^2}x^2$ avec $0 \leq x \leq l$ ; on a $V_0^2 = \dfrac{2eU_0}{m}$, d'où $y = \dfrac{U}{4dU_0}x^2$. La trajectoire est un arc de parabole.

**2.2.** La particule est déviée d'un angle $\alpha$ tel que $\tan\alpha = \left(\dfrac{dy}{dx}\right)_{x = l} = \dfrac{2y_M}{l} = \dfrac{Ul}{2dU_0}$, donc
$$U = \frac{2dU_0\tan\alpha}{l} = 2 \times 180 \times 0{,}3 = 108\ \text{V} \quad (l = d)$$

**3.1.** La particule pénètre dans le champ en O à $t = 0$ ; la seule force appliquée est la force magnétique $\vec{F} = q\vec{V} \wedge \vec{B}$. R.F.D. : $\vec{F} = m\vec{a} \Rightarrow \vec{a} = \dfrac{q}{m}\vec{V} \wedge \vec{B}$.
- Projetons sur la tangente : $a_t = 0 \Rightarrow V = V_0$, le mouvement est uniforme.
- Le vecteur accélération est normal : $a = \dfrac{|q|VB}{m} = \dfrac{V_0^2}{R} \Rightarrow R = \dfrac{mV_0}{eB} = cste$.

La trajectoire est circulaire et le mouvement est circulaire uniforme. Avec $V_0 = \sqrt{\dfrac{2eU_0}{m}}$ : $R = \dfrac{1}{B}\sqrt{\dfrac{2mU_0}{e}}$.

**3.2.** Les électrons sortent entre P et N, après avoir traversé la largeur $a$ du champ : $\sin\alpha' = \dfrac{a}{R} = aB\sqrt{\dfrac{e}{2mU_0}} = 0{,}2 \Rightarrow \alpha' \approx 11{,}5°$.

**3.3.** Pour que l'électron effectue un quart de cercle, il faut (O étant au milieu du côté d'entrée) $R = \dfrac{a}{2} = 2\ \text{cm}$ :
$$B = \frac{1}{R}\sqrt{\frac{2mU_0}{e}} = \frac{1}{0{,}02}\sqrt{\frac{2 \times 9 \times 10^{-31} \times 180}{1{,}6 \times 10^{-19}}} = 2{,}25 \times 10^{-3}\ \text{T}$$
""", MCU, "fichier", chapitres=[LAP])

_add("bac-c-2020-sn-pc-ex5", r"""
**Exercice 5 (4pts)**

On place une tige en cuivre PP' de longueur $l$=10cm de masse $m_t=15g$ sur deux rails AB et A'B' conducteurs parallèles séparés par une distance d=5cm.

On relie les extrémités B et B' des rails à un générateur.

On place le circuit dans un champ magnétique uniforme dont le vecteur $\vec{B}$ reste vertical.

Quand on fait passer un courant dans la tige, on constate qu'elle glisse sur les rails.

Pour conserver l'équilibre de la tige on la relie à l'extrémité d'un fil de masse négligeable qui passe sur la gorge d'une poulie de masse également négligeable; l'autre extrémité est attachée à une masse m comme l'indique la figure5.

On rappelle que les valeurs des tensions aux extrémités d'un fil de masse négligeable passant dans la gorge d'une poulie de masse également négligeable sont égales.

**1.** Déterminer le sens de $\vec{B}$ pour que la tige soit en équilibre. Exprimer alors l'intensité B du champ magnétique en fonction de l'intensité I du courant, de la masse m, de la distance d et de g.

**2.** On fait varier l'intensité du courant et on accroche chaque fois à l'extrémité du fil une masse marquée pour conserver l'équilibre. L'étude expérimentale a permis d'établir le tableau ci-contre :

| I(A) | 0 | 0,5 | 1 | 1,5 | 2 | 2,5 | 3 |
|---|---|---|---|---|---|---|---|
| $m.10^{-3}$(kg) | 0 | 0,15 | 0,3 | 0,45 | 0,6 | 0,75 | 0,9 |

**2.1.** Représenter graphiquement m=f(I) les variations de la masse en fonction de l'intensité I.

On utilisera l'échelle : 1cm $\rightarrow$0,5A et 1cm $\rightarrow 0{,}15.10^{-3}$ kg.

**2.2.** Trouver l'équation de la courbe.

**2.3.** En déduire l'intensité B du champ magnétique.

**3.** On décroche le fil de la tige et on donne à l'intensité du courant la valeur I=15A. Pour conserver l'équilibre, on incline les rails d'un angle $\alpha$ par rapport à l'horizontale. Calculer $\alpha$.

""", r"""
**1.** Pour que la tige soit en équilibre, il faut que la force électromagnétique $\vec{F}$ soit dirigée vers la droite (sens opposé à la tension $\vec{T}$ du fil) avec $\vec{F} = I\vec{l} \wedge \vec{B}$ ; d'après la règle de la main droite, $\vec{B}$ est dirigé vers le haut (ascendant).

À l'équilibre :
- pour la tige : $\vec{P}_t + \vec{R} + \vec{T} + \vec{F} = \vec{0}$ ; par la projection sur l'horizontale, $T = IdB$ (seule la longueur d de la tige entre les rails est parcourue par le courant) ;
- pour la masse : $\vec{P} + \vec{T}' = \vec{0} \Rightarrow T' = mg$.

Mais $T = T' \Rightarrow IdB = mg$, alors $B = \dfrac{mg}{Id}$.

**2.1.** Le graphe $m = f(I)$, tracé avec les points du tableau, est une droite passant par l'origine ; elle passe par $(1\ \text{A}\ ;\ 0{,}30 \times 10^{-3}\ \text{kg})$ et $(3\ \text{A}\ ;\ 0{,}90 \times 10^{-3}\ \text{kg})$.

**2.2.** $m = f(I)$ est une fonction linéaire de la forme $m = aI$, avec $a = \dfrac{0{,}3 \times 10^{-3}}{1} = 3 \times 10^{-4}\ \text{kg.A}^{-1}$, d'où $m = 3 \times 10^{-4}I$.

**2.3.** On a $IdB = mg \Rightarrow m = \dfrac{dB}{g}I$, alors $\dfrac{dB}{g} = a$, donc
$$B = \frac{ag}{d} = \frac{3 \times 10^{-4} \times 10}{0{,}05} = 6 \times 10^{-2}\ \text{T}$$

**3.** À l'équilibre : $\vec{P}_t + \vec{R} + \vec{F} = \vec{0}$ ($\vec{F}$ reste horizontale, car $\vec{B}$ est vertical). Par la projection sur la direction des rails : $m_tg\sin\alpha = IdB\cos\alpha$, d'où
$$\tan\alpha = \frac{IdB}{m_tg} = \frac{15 \times 0{,}05 \times 6 \times 10^{-2}}{0{,}015 \times 10} = 0{,}3 \Rightarrow \alpha \approx 16{,}7°$$
""", LAP, "fichier", note="Le graphe du fichier est décrit en mots (droite passant par l'origine) ; on prend g = 10 m/s² comme le fichier.")


# ═══════════════════════════════ C 2020 — session complémentaire ═══════════════
# Fichier PC_C_2020_sc_corrige.pdf : corrigé manuscrit d'un enseignant (mention
# « Bac C sujets »), sans restriction d'usage → corrigés transcrits.

_add("bac-c-2020-sc-pc-ex1", r"""
**Exercice 1 (4pt)**

Pour réaliser la réaction entre l'eau oxygénée $H_2O_2$ et les ions iodures $I^-$, on dispose des solutions suivantes :

Solution d'iodure de potassium, de concentration $C_1=0{,}1mol/L$.

Solution d'eau oxygénée, de concentration $C_2=0{,}1mol/L$

Solution d'acide sulfurique très concentrée en excès.

L'équation bilan de cette réaction lente et totale s'écrit : $H_2O_2+2I^-+2H_3O^+ \rightarrow I_2+4H_2O$

Le mélange des réactifs ayant été fait à la date t=0.

A différentes dates, on effectue des prélèvements du milieu réactionnel et on dose le diiode formé.

Les mesures ont permis de tracer les deux courbes données sur la figure ci-dessous représentant l'avancement pour les deux expériences suivantes :

| Expérience n° | 1 | 2 |
|---|---|---|
| Solution d'iodure de potassium | 90mL | 50mL |
| Eau oxygénée | 10mL | 10mL |
| Eau distillée |  | 40mL |

**1.1.** L'ion $H_3O^+$ est-il un réactif ou un catalyseur ? Justifier.

**1.2.** Calculer la quantité de matière initiale d'eau oxygénée $H_2O_2$ et d'ions iodure $I^-$ introduite dans chacun des deux mélanges.

Quel est le réactif limitant ?

**2.**

*D'après la figure :* avancement $x$ en mmol, $t$ en min ; la courbe $C_1$ monte vite vers le palier $x = 1\ \text{mmol}$ ; la courbe $C_2$ monte plus lentement ($x \approx 0{,}43\ \text{mmol}$ à $t = 50\ \text{min}$) ; la tangente à $C_1$ à $t = 20\ \text{min}$ passe par ($0$ ; $0{,}6$) et ($30$ ; $1$) ; la tangente à $C_2$ à $t = 20\ \text{min}$ passe par ($0$ ; $0{,}05$) et ($50$ ; $0{,}5$) (lecture approchée).

**2.1.** Déterminer graphiquement la vitesse instantanée de la réaction à la date t=20min pour chacune des deux courbes C1 et C2.

**2.2.** Déduire la vitesse de disparition de $I^-$ à cette date pour chacune des expériences.

**2.3.** Préciser le facteur cinétique qui justifie la disposition relative des deux courbes. Faire associer alors à chaque expérience la courbe correspondante.

**3.** Déterminer le temps $t_{1/2}$ de la demi-réaction pour l'expérience 1.

""", r"""
**1.1.** $H_3O^+$ est un réactif, car il figure dans l'équation bilan (il est consommé par la réaction).

**1.2.** Quantités initiales de $H_2O_2$ et de $I^-$ dans chaque mélange :
- mélange n° 1 : $n_1(H_2O_2) = 0{,}1 \times 10 \times 10^{-3} = 10^{-3}\ \text{mol}$ ; $n_1(I^-) = 0{,}1 \times 90 \times 10^{-3} = 9 \times 10^{-3}\ \text{mol}$ ;
- mélange n° 2 : $n_2(H_2O_2) = 0{,}1 \times 10 \times 10^{-3} = 10^{-3}\ \text{mol}$ ; $n_2(I^-) = 0{,}1 \times 50 \times 10^{-3} = 5 \times 10^{-3}\ \text{mol}$.

Dans les deux mélanges, $\dfrac{n(I^-)}{2} > n(H_2O_2)$ : le réactif limitant est $H_2O_2$ (l'acide est en excès).

**2.1.** La vitesse instantanée de la réaction est le coefficient directeur de la tangente à la courbe $x = f(t)$ à la date considérée.
- Pour $C_1$, avec les points A ($0$ ; $0{,}6\ \text{mmol}$) et B ($30\ \text{min}$ ; $1\ \text{mmol}$) de la tangente à $t = 20\ \text{min}$ :
$$V_{20}(C_1) = \frac{x_B - x_A}{t_B - t_A} = \frac{1 \times 10^{-3} - 0{,}6 \times 10^{-3}}{30 - 0} \approx 1{,}33 \times 10^{-5}\ \text{mol/min}$$
- Pour $C_2$, avec les points F ($0$ ; $0{,}05\ \text{mmol}$) et D ($50\ \text{min}$ ; $0{,}5\ \text{mmol}$) :
$$V_{20}(C_2) = \frac{0{,}5 \times 10^{-3} - 0{,}05 \times 10^{-3}}{50 - 0} = 9 \times 10^{-6}\ \text{mol/min}$$

**2.2.** Vitesse de disparition de $I^-$ à $t = 20\ \text{min}$ : $V_d(I^-) = 2V_{20}$.
- Pour $C_1$ : $V_d(I^-) \approx 2{,}66 \times 10^{-5}\ \text{mol/min}$ ;
- pour $C_2$ : $V_d(I^-) = 1{,}8 \times 10^{-5}\ \text{mol/min}$.

**2.3.** Le facteur cinétique qui justifie la disposition relative des deux courbes est la concentration des réactifs (ici celle des ions $I^-$, le volume total étant 100 mL dans les deux cas) :
- expérience 1 : $[I^-]_1 = \dfrac{9 \times 10^{-3}}{100 \times 10^{-3}} = 9 \times 10^{-2}\ \text{mol/L}$ ;
- expérience 2 : $[I^-]_2 = \dfrac{5 \times 10^{-3}}{100 \times 10^{-3}} = 5 \times 10^{-2}\ \text{mol/L}$.

$[I^-]_1 > [I^-]_2$, donc la réaction est plus rapide dans l'expérience 1 : $C_1$ correspond à l'expérience 1 et $C_2$ à l'expérience 2.

**3.** $t_{1/2}$ est la date où $x = \dfrac{x_f}{2}$. Pour $C_1$ : $x_f = 1\ \text{mmol}$, donc $x_{1/2} = 0{,}5\ \text{mmol}$, atteint pour $t_{1/2} \approx 7{,}5\ \text{min}$.
""", CIN, "fichier")

_add("bac-c-2020-sc-pc-ex2", r"""
**Exercice 2 (3pt)**

On dose une solution d'acide méthanoïque HCOOH avec une solution de soude de concentration 0,1mol/L.

**1.** Ecrire l'équation bilan de la réaction.

**2.** On dose 10mL de cette solution acide.

L'équivalence, repérée avec un indicateur coloré, a lieu pour un volume de soude égal à 7,6mL.

**2.1.** Le domaine de virage de l'indicateur coloré doit-il se situer en milieu acide, en milieu neutre ou en milieu basique ?

**2.2.** Calculer la concentration de la solution acide.

**2.3.** Quelle masse d'acide contient 1L de cette solution ?

**2.4.** Quelle masse de méthanoate de sodium HCOONa doit on introduire dans 250mL d'acide méthanoïque de concentration 0,1mol/L afin d'obtenir une solution de pH=3,8. Quelles sont les caractéristiques de cette solution ? On donne: C=12g/mol;H=1g/mol;O=16g/mol;Na=23g/mol ; pKa $(HCOOH/HCOO^-)$=3,8

""", r"""
**1.** L'équation bilan de la réaction : $HCOOH + OH^- \rightarrow HCOO^- + H_2O$

**2.1.** L'acide méthanoïque est un acide faible ; on le dose par une base forte (NaOH) : à l'équivalence, la solution contient la base faible $HCOO^-$ et le milieu est basique. Le domaine de virage de l'indicateur coloré doit donc se situer en milieu basique.

**2.2.** À l'équivalence : $n_{dosé} = n_{dosant} \Leftrightarrow C_aV_a = C_bV_b \Rightarrow C_a = \dfrac{C_bV_b}{V_a} = \dfrac{0{,}1 \times 7{,}6}{10} = 0{,}076\ \text{mol/L}$.

**2.3.** $n_a = \dfrac{m_a}{M_a}$ et $n_a = C_aV_a$, donc $m_a = C_aV_aM_a$ avec $M_a = 12 + 2 \times 1 + 2 \times 16 = 46\ \text{g/mol}$.

A.N. : $m_a = 0{,}076 \times 1 \times 46 \approx 3{,}5\ \text{g}$.

**2.4.** $pK_a(HCOOH/HCOO^-) = pH = 3{,}8$. D'après la relation de Henderson, $pH = pK_a + \log\dfrac{[HCOO^-]}{[HCOOH]}$ ; avec $pH = pK_a$ : $\log\dfrac{[HCOO^-]}{[HCOOH]} = 0 \Rightarrow [HCOO^-] = [HCOOH]$.

On a donc $n(HCOO^-) = [HCOOH]V_a = 0{,}1 \times 250 \times 10^{-3} = 0{,}025\ \text{mol}$ et $m(HCOONa) = n(HCOO^-)M(HCOONa)$, avec $M(HCOONa) = 1 + 12 + 16 \times 2 + 23 = 68\ \text{g/mol}$ :
$$m(HCOONa) = 0{,}025 \times 68 = 1{,}7\ \text{g}$$
$pH = pK_a$ : la solution obtenue est une solution tampon. Ses caractéristiques : $pH = pK_a$ ; le pH varie très peu lors de l'addition modérée d'eau, d'acide ou de base.
""", AB, "fichier")

_add("bac-c-2020-sc-pc-ex3", r"""
**Exercice 3 (4,25pt)**

Pour étudier le passage d'une comète au voisinage de notre planète, un satellite est mis en orbite autour de la terre.

Données : $G=6{,}67\ 10^{-11}N.m^2.kg^{-2}$ ; masse de la terre $M= 6.10^{24}$ Kg ; rayon de la terre R= 6400Km.

**1.** Etude du mouvement circulaire du satellite dans le référentiel géocentrique.

Dans un premier temps, le satellite est supposé mis en orbite circulaire de rayon $r_0$.

Il évolue avec une vitesse $V_o$ à l'altitude $h_0=400km$.

**1.1.** En supposant ce satellite uniquement soumis au champ gravitationnel terrestre ; déterminer la nature de son mouvement.

**1.2.** Exprimer la vitesse $V_0$ en fonction de G, M, R et $h_0$ et calculer sa valeur.

**1.3.** Etablir l'expression de sa période $T_0$ en fonction de R, $h_0$, $V_0$ et la calculer.

**2.** Etude énergétique.

L'énergie potentielle de gravitation s'écrit $Ep=-\dfrac{G\ mM}{r}$, r étant le rayon de l'orbite et m la masse du satellite.

**2.1.** Exprimer l'énergie mécanique $E_{m0}$ du satellite sur l'orbite circulaire de rayon $r_0$ en fonction de G, M, m et $r_0$.

**2.2.** Exprimer successivement l'énergie mécanique $E_{m0}$ et l'énergie cinétique $E_{C0}$ en fonction de l'énergie potentielle $E_{P0}$ sur cette même orbite.

**2.3.** Exprimer l'énergie W fournie par les moteurs pour que le satellite passe de l'orbite de rayon $r_0$ à une orbite plus haute de rayon r en fonction de G, M, m, $r_0$ et r.

""", r"""
**1.1.** On applique la R.F.D. à une date t : $\vec{F}_{M/m} = m\vec{a}$. Repère d'étude : repère de Frenet.
- Projection sur la tangente : $0 = ma_t \Rightarrow a_t = 0 \Rightarrow V = cste = V_0$ : le mouvement est uniforme.
- Projection sur la normale : $F_{M/m} = ma_n \Leftrightarrow G\dfrac{mM}{r_0^2} = m\dfrac{V_0^2}{r_0} \Rightarrow r_0 = \dfrac{GM}{V_0^2} = cste$ : la trajectoire est circulaire.

D'où la nature du mouvement : circulaire uniforme.

**1.2.** $r_0 = \dfrac{GM}{V_0^2} \Leftrightarrow V_0^2 = \dfrac{GM}{r_0}$ avec $r_0 = R + h_0$, donc $V_0 = \sqrt{\dfrac{GM}{R + h_0}}$.

A.N. : $V_0 = \sqrt{\dfrac{6{,}67 \times 10^{-11} \times 6 \times 10^{24}}{6400 \times 10^3 + 400 \times 10^3}} \approx 7{,}67 \times 10^3\ \text{m/s} = 7{,}67\ \text{km/s}$.

**1.3.** $V_0 = r_0\omega_0 \Rightarrow \omega_0 = \dfrac{V_0}{r_0}$ ; $T_0 = \dfrac{2\pi}{\omega_0} = \dfrac{2\pi r_0}{V_0}$, soit
$$T_0 = \frac{2\pi(R + h_0)}{V_0} = 2\pi(R + h_0)\sqrt{\frac{R + h_0}{GM}}$$
A.N. : $T_0 = \dfrac{2\pi(6400 \times 10^3 + 400 \times 10^3)}{7{,}67 \times 10^3} \approx 5570\ \text{s}$.

**2.1.** $E_{m0} = E_{c0} + E_{p0} = \dfrac{1}{2}mV_0^2 - \dfrac{GmM}{r_0} = \dfrac{1}{2}\dfrac{GmM}{r_0} - \dfrac{GmM}{r_0}$, d'où $E_{m0} = -\dfrac{GmM}{2r_0}$.

**2.2.** $\dfrac{E_{m0}}{E_{p0}} = \dfrac{-\frac{GmM}{2r_0}}{-\frac{GmM}{r_0}} = \dfrac{1}{2} \Rightarrow E_{m0} = \dfrac{E_{p0}}{2}$.

On a $E_{m0} = E_{c0} + E_{p0} \Rightarrow E_{c0} = E_{m0} - E_{p0} = \dfrac{E_{p0}}{2} - E_{p0} \Rightarrow E_{c0} = -\dfrac{E_{p0}}{2}$.

**2.3.** $W = E_m - E_{m0} = -\dfrac{GmM}{2r} + \dfrac{GmM}{2r_0}$, d'où
$$W = \frac{GmM}{2}\left(\frac{1}{r_0} - \frac{1}{r}\right)$$
""", GRAV, "fichier")

_add("bac-c-2020-sc-pc-ex4", r"""
**Exercice 4 (4,5pt)**

On néglige les frottements dans l'exercice

Un pendule élastique horizontal est constitué d'un solide S de masse m=100g et d'un ressort R de raideur K. On écarte le solide S de sa position d'équilibre d'une distance $x_0$ puis on le lance, en ce point, avec une vitesse $\vec{V}_0$ dans le sens négatif de l'axe Ox de module $V_0=0{,}2m/s$ à un instant qu'on prendra comme origine des dates. Le mouvement de S sera étudié dans un repère galiléen $(O,\vec{i})$ dont l'origine O coïncide avec la position du centre d'inertie G à l'équilibre et le plan horizontal passant par O sera pris comme plan de référence de l'énergie potentielle de pesanteur du système.

**1.** Trouver l'équation différentielle du mouvement.

**2.** A une date t quelconque, le centre d'inertie G de S a une élongation x et une vitesse instantanée V.

**2.1.** Exprimer l'énergie mécanique $E_m$ du système {solide S, ressort R, terre} en fonction de x, V, K et m.

**2.2.** Montrer que cette énergie $E_m$ est constante ; l'exprimer en fonction de K, m, $x_0$ et $V_0$.

**3.** Les courbes, ci-contre donnent, les variations des énergies mécanique $E_m$ et potentielle $E_P$ du système en fonction de l'abscisse x du centre d'inertie G du solide dans le repère $(O,\vec{i})$.

*D'après le graphe :* énergies en mJ, x en cm ; $E_m$ est une droite horizontale à $4{,}5\ \text{mJ}$ ; $E_P$ est une parabole de sommet O qui coupe $E_m$ en $x = \pm 3\ \text{cm}$ (graduations $1{,}5$ et $3$ sur l'axe des énergies).

**3.1.** En se basant sur le graphe ci-contre; déterminer :

- la valeur de l'amplitude $x_m$ du mouvement de G.

- la raideur K du ressort.

-la valeur de l'abscisse initiale $x_0$.

**3.2.** Ecrire l'équation horaire du mouvement de G.

**3.3.** Donner l'expression de l'énergie cinétique $E_C$ du solide en fonction de K, $x_m$ et x.

""", r"""
**1.** On applique la R.F.D. à une date t : $\vec{P} + \vec{T} + \vec{R} = m\vec{a}$. Projection sur $Ox$ : $-Kx = ma \Rightarrow a + \dfrac{K}{m}x = 0$, avec $a = \ddot{x}$, d'où
$$\ddot{x} + \frac{K}{m}x = 0$$
C'est l'équation différentielle caractérisant un mouvement rectiligne sinusoïdal, de solution $x(t) = x_m\cos(\omega t + \varphi)$ avec $\omega = \sqrt{\dfrac{K}{m}}$.

**2.1.** $E_m = E_c + E_p = \dfrac{1}{2}mV^2 + \dfrac{1}{2}Kx^2$

**2.2.** $\Delta E_m = \sum W(\vec{F}_{non\ conservatives}) = W(\vec{R}) = 0$ (pas de frottement, $\vec{R}$ perpendiculaire au déplacement) : $E_m = cste = E_{m0}$, d'où
$$E_m = \frac{1}{2}mV_0^2 + \frac{1}{2}Kx_0^2$$

**3.1.**
- D'après le graphe : $x_m = 3\ \text{cm} = 3 \times 10^{-2}\ \text{m}$.
- La raideur K : avec $x = x_m\cos(\omega t + \varphi)$, $V = -\omega x_m\sin(\omega t + \varphi)$ et $m\omega^2 = K$, $E_m = \dfrac{1}{2}Kx_m^2[\sin^2(\omega t + \varphi) + \cos^2(\omega t + \varphi)] = \dfrac{1}{2}Kx_m^2$, d'où
$$K = \frac{2E_m}{x_m^2} = \frac{2 \times 4{,}5 \times 10^{-3}}{9 \times 10^{-4}} = 10\ \text{N/m}$$
- L'abscisse initiale : $E_{p0} = \dfrac{1}{2}Kx_0^2 = E_m - E_{c0}$, avec $E_{c0} = \dfrac{1}{2}mV_0^2 = \dfrac{1}{2} \times 0{,}1 \times 0{,}2^2 = 2 \times 10^{-3}\ \text{J}$. Comme $x_0 > 0$ (on écarte S puis on le lance vers les x négatifs, figure) :
$$x_0 = \sqrt{\frac{2(E_m - E_{c0})}{K}} = \sqrt{\frac{2(4{,}5 \times 10^{-3} - 2 \times 10^{-3})}{10}} \approx 0{,}022\ \text{m} = 2{,}2\ \text{cm}$$

**3.2.** $x(t) = x_m\cos(\omega t + \varphi)$ avec $x_m = 3 \times 10^{-2}\ \text{m}$ et $\omega = \sqrt{\dfrac{K}{m}} = \sqrt{\dfrac{10}{0{,}1}} = 10\ \text{rad/s}$.

À $t = 0$ : $\cos\varphi = \dfrac{x_0}{x_m} > 0$ et $V(0) = -\omega x_m\sin\varphi = -V_0 < 0 \Rightarrow \sin\varphi > 0$, donc $\varphi > 0$ : $\varphi = \arccos\left(\dfrac{x_0}{x_m}\right) \approx 0{,}73\ \text{rad}$.

D'où $x(t) = 3 \times 10^{-2}\cos(10t + 0{,}73)$ (en m).

**3.3.** $E_m = E_c + E_p \Rightarrow E_c = E_m - E_p = \dfrac{1}{2}Kx_m^2 - \dfrac{1}{2}Kx^2$, soit $E_c = \dfrac{1}{2}K(x_m^2 - x^2)$.
""", OSC, "fichier", note="Le fichier arrondit la phase à 0,75 rad ; arccos(2,24/3) ≈ 0,73 rad, valeur confirmée par sin φ = V0/(ω xm) = 2/3.")

_add("bac-c-2020-sc-pc-ex5", r"""
**Exercice 5 (4,25pt)**

Sur deux rails $P_1$ et $P_2$ rectilignes, horizontaux et parallèles distant de $l$ ; on déplace une barre MN initialement immobile de la gauche vers la droite d'un mouvement d'abord accéléré d'accélération a entre les instants $t_1$ et $t_2$ puis d'un mouvement uniforme avec la vitesse acquise à la date $t_2$.

Le circuit formé des rails, de la barre et d'une résistance R est placé dans un champ magnétique uniforme vertical $\vec{B}$ d'intensité B=0,5T (voir figure ci-contre).

**1.** Expliquer pourquoi il apparaît un courant induit dans le circuit.

**2.** Quel est le sens de ce courant induit circulant dans la barre ?

**3.** Le circuit est orienté dans le sens indiqué sur la figure.

**3.1.** Etablir l'expression du flux du champ magnétique à travers la surface délimitée par le circuit.

**3.2.** En déduire l'expression de la f.e.m induite e.

**3.3.** Etablir l'expression du courant induit dans le circuit en fonction du temps dans les deux phases du mouvement de la barre (On néglige la résistance des rails et de la barre devant R).

Faire l'application numérique. On donne : $R=2\Omega$ ; $l$=20cm ; $a=2m/s^2$ ; $t_1=0$ et $t_2=3s$.

**3.4.** Faire la représentation de la fonction i=f(t) dans l'intervalle [0s ; 5s].

On utilisera l'échelle : 1cm$\rightarrow$1s et 1cm$\rightarrow$0,05A.

""", r"""
**1.** Le déplacement de la barre MN dans le champ magnétique fait apparaître un courant induit : cette apparition est liée à la variation du flux magnétique à travers le circuit (la surface du circuit varie).

**2.** Loi de Lenz : le courant induit circule dans un sens tel que, par ses effets, il s'oppose à la cause qui lui a donné naissance (ici la force de Laplace qu'il crée sur la barre s'oppose au déplacement) : d'après la figure, i circule de M vers N dans la barre.

**3.1.** $\Phi = S\vec{B} \cdot \vec{n} = SB\cos(\vec{B}, \vec{n})$. Avec l'orientation indiquée sur la figure, $\vec{B}$ et $\vec{n}$ sont de sens contraires : $(\vec{B}, \vec{n}) = \pi$, donc $\Phi = -SB$ avec $S = l\,x(t)$ (x abscisse de la barre), d'où $\Phi = -Bl\,x(t)$.

**3.2.** $e = -\dfrac{d\Phi}{dt} = +Bl\dfrac{dx}{dt}$, soit $e = +Blv(t)$.

**3.3.** Loi de Pouillet : $i = \dfrac{e}{R} = \dfrac{Blv}{R}$.
- Dans la phase accélérée ($0 \leq t \leq 3\ \text{s}$) : $v(t) = at + v_0 = 2t$, d'où $i(t) = \dfrac{0{,}5 \times 20 \times 10^{-2} \times 2t}{2} = 0{,}1\,t$ (en A).
- Dans la phase uniforme ($t \geq 3\ \text{s}$) : vitesse constante $v = v(3) = 6\ \text{m/s}$, d'où l'intensité $\dfrac{0{,}5 \times 20 \times 10^{-2} \times 6}{2} = 0{,}3\ \text{A}$.

**3.4.** Représentation de $i = f(t)$ sur $[0\ ;\ 5\ \text{s}]$ (1 cm pour 1 s, 1 cm pour 0,05 A) : un segment de droite de l'origine au point ($3\ \text{s}$ ; $0{,}3\ \text{A}$), puis un segment horizontal $i = 0{,}3\ \text{A}$ de $t = 3\ \text{s}$ à $t = 5\ \text{s}$.
""", IND, "fichier", chapitres=[LAP], note="Le sens du courant et le graphe i = f(t), dessinés dans le fichier, sont décrits en mots.")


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
    "bac-c-2020-sn-pc-ex1": [
        "abs(N(5*10**-2/300) - Rational(167, 100)*10**-4) < 10**-6 and abs(N(5*10**-2/150) - Rational(333, 100)*10**-4) < 10**-6",
    ],
    "bac-c-2020-sn-pc-ex2": [
        "close(7*12 + 6 + 32, 122) and close(122*10**-3/(122*Rational(1, 10)), 10**-2) and abs(N(-log(10**(-Rational(62, 10))/(10**-2 - 10**(-Rational(31, 10))), 10)) - Rational(416, 100)) < 0.01",
        "abs(N(45*10**-3*10**(-Rational(102, 10))) - Rational(284, 100)*10**-12) < 10**-14",
    ],
    "bac-c-2020-sn-pc-ex3": [
        "close(Rational(1525, 10)*Rational(9, 10)/25 - 5, Rational(49, 100)) and close(Rational(1525, 10)*4*Rational(9, 10), 549) and close(25*10*4*Rational(1, 2), 500)",
        "close(Rational(1625, 10)*Rational(9, 10) - 25*(5 + Rational(49, 100)), 9) and close(Rational(1525, 10)*Rational(9, 10) - 125, Rational(1225, 100))",
        "close(Rational(1225, 100)*4/125, Rational(392, 1000))",
    ],
    "bac-c-2020-sn-pc-ex4": [
        "close(6*10**3*3*Rational(1, 100), 180) and close(sqrt(2*Rational(16, 10)*10**-19*180/(9*10**-31)), 8*10**6) and close(2*180*Rational(3, 10), 108)",
        "close(Rational(4, 100)*Rational(225, 100)*10**-4*sqrt(Rational(16, 10)*10**-19/(2*9*10**-31*180)), Rational(2, 10)) and abs(N(asin(Rational(2, 10))*180/pi) - Rational(115, 10)) < 0.05",
        "close(1/Rational(2, 100)*sqrt(2*9*10**-31*180/(Rational(16, 10)*10**-19)), Rational(225, 100)*10**-3)",
    ],
    "bac-c-2020-sn-pc-ex5": [
        "close(3*10**-4*10/Rational(5, 100), 6*10**-2) and close(15*Rational(5, 100)*6*10**-2/(Rational(15, 1000)*10), Rational(3, 10)) and abs(N(atan(Rational(3, 10))*180/pi) - Rational(167, 10)) < 0.05",
    ],
    "bac-c-2020-sc-pc-ex1": [
        "close(Rational(1, 10)*90*10**-3, 9*10**-3) and abs(N((1 - Rational(6, 10))*10**-3/30) - Rational(133, 100)*10**-5) < 10**-7 and close((Rational(5, 10) - Rational(5, 100))*10**-3/50, 9*10**-6)",
        "close(2*9*10**-6, Rational(18, 10)*10**-5) and close(9*10**-3/(100*10**-3), 9*10**-2) and close(5*10**-3/(100*10**-3), 5*10**-2)",
    ],
    "bac-c-2020-sc-pc-ex2": [
        "close(Rational(1, 10)*Rational(76, 10)/10, Rational(76, 1000)) and abs(N(Rational(76, 1000)*46) - Rational(35, 10)) < 0.01",
        "close(Rational(1, 10)*250*10**-3, Rational(25, 1000)) and close(1 + 12 + 32 + 23, 68) and close(Rational(25, 1000)*68, Rational(17, 10))",
    ],
    "bac-c-2020-sc-pc-ex3": [
        "abs(N(sqrt(Rational(667, 100)*10**-11*6*10**24/(6800*10**3))) - 7670) < 5",
        "abs(N(2*pi*6800*10**3/(767*10)) - 5570) < 5",
    ],
    "bac-c-2020-sc-pc-ex4": [
        "close(2*Rational(45, 10)*10**-3/(9*10**-4), 10) and close(Rational(1, 2)*Rational(1, 10)*Rational(2, 10)**2, 2*10**-3)",
        "abs(N(sqrt(2*(Rational(45, 10)*10**-3 - 2*10**-3)/10)) - Rational(22, 1000)) < 0.0005 and close(sqrt(10/Rational(1, 10)), 10)",
        "abs(N(acos(sqrt(Rational(5, 10000))/Rational(3, 100))) - Rational(73, 100)) < 0.005 and abs(N(asin(Rational(2, 10)/(10*Rational(3, 100)))) - Rational(73, 100)) < 0.005",
    ],
    "bac-c-2020-sc-pc-ex5": [
        "close(Rational(5, 10)*Rational(2, 10)*2/2, Rational(1, 10)) and close(2*3, 6) and close(Rational(5, 10)*Rational(2, 10)*6/2, Rational(3, 10))",
    ],
}
