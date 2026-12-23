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
}
