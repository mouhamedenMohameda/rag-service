"""Physique-chimie — corrigés BacUp (non officiels) des sujets dont aucun corrigé
n'a été trouvé (chaînes Telegram « Bac C » et « Bac D sujets », drive_archive) :

- Bac C session complémentaire 2013, 2014 (exercices 1 à 3) et 2015 ;
- Bac C session normale 2023 (le site ne sert que le sujet, suivi d'une « proposition
  de corrigé » non officielle et incomplète, qui sert seulement de point de comparaison) ;
- Bac D sessions normale et complémentaire 2026.

Chaque exercice : énoncé retranscrit depuis le sujet (texte du PDF pour D 2026,
scan pour C 2013-2015) + corrigé rédigé et marqué « Corrigé BacUp (non officiel) ».
Chaque application numérique est refaite dans CHECKS (fin de fichier). Toute valeur
lue sur une figure est écrite comme telle dans l'énoncé (« D'après la figure : … »)
et toute incohérence du sujet est signalée dans ``note``, jamais corrigée en silence.

Numérotation : comme dans pc_cinematique, le QCM des sujets D compte comme
exercice 1 (l'« Exercice 1 » du sujet D 2026 est donc ``-ex2``) ; de même pour
le QCM de C 2023 session normale (« Exercice 5 » = ``-ex6``).

Non traités faute d'énoncé complet : C 2014 sc exercices 4 et 5 (le fichier
disponible s'arrête à l'exercice 4, question 2, et la barre n'y est jamais chiffrée).

Chargement (après simulation) :
    python scripts/load_enonces.py pc_corriges_bacup --apply
    python scripts/load_corrections.py pc_corriges_bacup --apply
"""

from pc_chapitres import AB, CH, CIN, GRAV, IND, LAP, MCU, NUC, OND, OPT, ORG, OSC, PHOTO, RLC  # noqa: E402,F401

BACUP = "*Corrigé BacUp (non officiel).*"

ENONCES: dict[str, dict] = {}
CORRECTIONS: dict[str, dict] = {}


def _add(eid: str, enonce: str, correction: str, chapitres=None, note: str = "", chapitre: str = CH) -> None:
    note = ("Corrigé BacUp (non officiel), vérifié par calcul. " + note).strip()
    ENONCES[eid] = {"chapitre": chapitre, "chapitres": list(chapitres or []), "enonce": enonce.strip() + "\n",
                    "note": note, "replace_ocr": True}
    CORRECTIONS[eid] = {"enonce": enonce.strip() + "\n",
                        "correction": BACUP + "\n\n" + correction.strip() + "\n", "note": note}


# ═══════════════════════════════ C 2013 — session complémentaire ══════════════

_add("bac-c-2013-sc-pc-ex1", r"""
**Exercice 1 (3,5 points)**

**1.** On prépare $100\ \text{mL}$ d'une solution $S$ d'éthanoate de sodium $CH_3COONa$ de concentration $C$ en dissolvant $0{,}41\ \text{g}$ de sel pur et sec dans l'eau.

**1.1.** Calculer $C$.

**1.2.** Écrire l'équation de la dissolution et préciser les couples acide-base mis en jeu.

**1.3.** Écrire les lois de conservation et en déduire les relations entre les molarités des espèces présentes dans $S$.

**2.** On mesure le pH de cinq solutions d'éthanoate de sodium :

| $C$ (mol/L) | 0,100 | 0,050 | 0,010 | 0,005 | 0,001 |
|---|---|---|---|---|---|
| pH | 8,9 | 8,7 | 8,4 | 8,2 | 8 |
| $pK_a$ | | | | | |

**2.1.** Vérifier que $[H_3O^+]$ est négligeable devant $[OH^-]$ dans ces solutions ($K_e = 10^{-14}$).

**2.2.** On pose $[OH^-] = x$. Exprimer $[CH_3COO^-]$ et $[CH_3COOH]$ en fonction de $C$ et $x$.

**2.3.** Montrer, en précisant l'approximation faite, que $pK_a = 2\,pH - \log C - 14$.

**2.4.** Compléter le tableau et calculer la valeur moyenne du $pK_a$.

On donne : $C : 12$ ; $H : 1$ ; $O : 16$ ; $Na : 23$ (g/mol).
""", r"""
**1.1.** $M(CH_3COONa) = 2 \times 12 + 3 \times 1 + 2 \times 16 + 23 = 82\ \text{g/mol}$.
$$C = \dfrac{m}{M\,V} = \dfrac{0{,}41}{82 \times 0{,}1} = 0{,}05\ \text{mol/L}.$$

**1.2.** Dissolution : $CH_3COONa \longrightarrow CH_3COO^- + Na^+$.

L'ion éthanoate est une base faible : $CH_3COO^- + H_2O \rightleftharpoons CH_3COOH + OH^-$.

Couples mis en jeu : $CH_3COOH/CH_3COO^-$ et $H_2O/OH^-$ (ainsi que $H_3O^+/H_2O$ pour l'autoprotolyse de l'eau).

**1.3.** Espèces présentes : $Na^+$, $CH_3COO^-$, $CH_3COOH$, $OH^-$, $H_3O^+$ (et l'eau).
- Conservation de la matière : $[CH_3COO^-] + [CH_3COOH] = C$ et $[Na^+] = C$.
- Électroneutralité : $[Na^+] + [H_3O^+] = [CH_3COO^-] + [OH^-]$.

**2.1.** Pour la solution la moins basique (pH = 8) : $[H_3O^+] = 10^{-8}\ \text{mol/L}$ et $[OH^-] = \dfrac{K_e}{[H_3O^+]} = 10^{-6}\ \text{mol/L}$, soit cent fois plus. Pour les autres solutions le rapport est encore plus grand (il vaut $10^{2\,pH - 14}$, de $100$ à $10^{3{,}8}$). On peut donc négliger $[H_3O^+]$ devant $[OH^-]$.

**2.2.** Avec $[H_3O^+]$ négligeable, l'électroneutralité donne $C = [CH_3COO^-] + x$, donc
$$[CH_3COO^-] = C - x \quad \text{et, par conservation,} \quad [CH_3COOH] = C - [CH_3COO^-] = x.$$

**2.3.** Approximation : la base est peu protonée, $x \ll C$, d'où $[CH_3COO^-] \approx C$.
$$K_a = \dfrac{[CH_3COO^-]\,[H_3O^+]}{[CH_3COOH]} \approx \dfrac{C\,[H_3O^+]}{x} = \dfrac{C\,[H_3O^+]^2}{K_e}$$
car $x = [OH^-] = \dfrac{K_e}{[H_3O^+]}$. En prenant $-\log$ : $pK_a = -\log C + 2\,pH - 14$, soit $pK_a = 2\,pH - \log C - 14$.

**2.4.**

| $C$ (mol/L) | 0,100 | 0,050 | 0,010 | 0,005 | 0,001 |
|---|---|---|---|---|---|
| pH | 8,9 | 8,7 | 8,4 | 8,2 | 8 |
| $pK_a$ | 4,8 | 4,7 | 4,8 | 4,7 | 5,0 |

Par exemple pour $C = 0{,}1$ : $pK_a = 2 \times 8{,}9 + 1 - 14 = 4{,}8$.

Valeur moyenne : $pK_a = \dfrac{4{,}8 + 4{,}7 + 4{,}8 + 4{,}7 + 5{,}0}{5} = 4{,}8$.

L'approximation $x \ll C$ est d'autant moins bonne que $C$ est petit ; c'est pourquoi la dernière valeur s'écarte un peu.
""", [], chapitre=AB, note="Énoncé retranscrit depuis le scan du sujet.")

_add("bac-c-2013-sc-pc-ex2", r"""
**Exercice 2 (3,5 points)**

On considère un monoacide carboxylique $A$ saturé à chaîne linéaire, de masse molaire $M = 88\ \text{g/mol}$.

**1.** Déterminer la formule brute de $A$.

**2.** Donner les formules semi-développées et les noms de tous les acides carboxyliques ayant cette formule brute.

**3.** On fait réagir l'acide $A$ avec un alcool $B$ saturé non cyclique ; on obtient un ester $E$ de masse molaire $M_E = 130\ \text{g/mol}$.

**3.1.** Déterminer la formule brute de $B$. Donner la formule semi-développée, le nom et la classe de chaque alcool possible.

**3.2.** L'oxydation ménagée de $B$ par une solution acidifiée de permanganate de potassium donne un produit qui ne réagit pas avec le réactif de Schiff.

**3.2.1.** Donner la formule semi-développée exacte de $B$.

**3.2.2.** Écrire l'équation de la réaction et nommer le produit obtenu.

On donne : $C : 12$ ; $H : 1$ ; $O : 16$ (g/mol).
""", r"""
**1.** Un monoacide carboxylique saturé a pour formule $C_nH_{2n}O_2$, de masse molaire $M = 14n + 32$.
$$14n + 32 = 88 \iff n = 4 : \quad A : C_4H_8O_2.$$

**2.** Acides de formule $C_4H_8O_2$ :
- $CH_3-CH_2-CH_2-COOH$ : acide butanoïque (c'est $A$, chaîne linéaire) ;
- $CH_3-CH(CH_3)-COOH$ : acide 2-méthylpropanoïque.

**3.1.** Estérification : $C_3H_7COOH + C_mH_{2m+1}OH \rightleftharpoons C_3H_7COOC_mH_{2m+1} + H_2O$.

L'ester a pour formule $C_{m+4}H_{2m+8}O_2$, de masse molaire $14(m + 4) + 32 = 14m + 88$.
$$14m + 88 = 130 \iff m = 3 : \quad B : C_3H_8O.$$

Alcools possibles :
- $CH_3-CH_2-CH_2-OH$ : propan-1-ol, alcool primaire ;
- $CH_3-CH(OH)-CH_3$ : propan-2-ol, alcool secondaire.

**3.2.1.** Le produit d'oxydation ne réagit pas avec le réactif de Schiff : ce n'est pas un aldéhyde, c'est une cétone. $B$ est donc l'alcool secondaire : $CH_3-CH(OH)-CH_3$ (propan-2-ol).

**3.2.2.** Demi-équations :
$$MnO_4^- + 8H^+ + 5e^- \longrightarrow Mn^{2+} + 4H_2O \quad (\times 2)$$
$$CH_3-CH(OH)-CH_3 \longrightarrow CH_3-CO-CH_3 + 2H^+ + 2e^- \quad (\times 5)$$
Bilan :
$$5\,CH_3-CH(OH)-CH_3 + 2MnO_4^- + 6H^+ \longrightarrow 5\,CH_3-CO-CH_3 + 2Mn^{2+} + 8H_2O.$$
Le produit est la propanone.
""", [], chapitre=ORG, note="Énoncé retranscrit depuis le scan du sujet. Le sujet dit « chaîne linéaire » pour A mais demande tous les isomères en 2 : les deux acides sont donnés.")

_add("bac-c-2013-sc-pc-ex3", r"""
**Exercice 3 (4,5 points)**

Un solide ponctuel $(S)$ de masse $m = 500\ \text{g}$ se déplace sur une piste formée d'une partie rectiligne horizontale $AB$ de longueur $L = 2\ \text{m}$ et d'une partie circulaire $BC$ de rayon $r = 10\ \text{cm}$ et de centre $O$ (fig. 1). On enregistre les positions successives de $(S)$ sur $AB$ à intervalles de temps réguliers $\tau = 50\ \text{ms}$ (fig. 2). On prendra $g = 10\ \text{m/s}^2$.

D'après la figure 2 : les distances successives $M_0M_1$, $M_1M_2$, $M_2M_3$, $M_3M_4$, $M_4M_5$ valent $1\ \text{cm}$, $2\ \text{cm}$, $3\ \text{cm}$, $4\ \text{cm}$ et $5\ \text{cm}$. D'après la figure 1 : $O$ est à la verticale au-dessus de $B$, $\theta$ est l'angle $(\overrightarrow{OB}, \overrightarrow{OC})$, et le solide se déplace à l'intérieur de l'arc $BC$, qui monte à partir de $B$.

**1.** Calculer les vitesses de $(S)$ aux points $M_1$, $M_2$, $M_3$ et $M_4$.

**2.** Calculer les accélérations aux points $M_2$ et $M_3$. Quelle est la nature du mouvement ?

**3.** À $t = 0$, $(S)$ quitte $A$ sans vitesse initiale sous l'action d'une force $\vec{F}$ constante parallèle à $AB$.

**3.1.** Énoncer le théorème de l'énergie cinétique.

**3.2.** Calculer la valeur de $F$ (frottements négligés).

**3.3.** En réalité les frottements sont équivalents à une force unique $\vec{f}$ opposée au mouvement. Calculer $f$ si $F$ garde la même valeur et si $V_B = 2\ \text{m/s}$.

**3.4.** Calculer la valeur de la réaction $\vec{R}$ du plan $AB$ et l'angle qu'elle fait avec la normale au plan.

**4.** La force $\vec{F}$ est supprimée à partir de $B$ ; le mouvement sur $BC$ se fait sans frottement.

**4.1.** Exprimer la vitesse $V_C$ en fonction de $V_B$, $r$, $g$ et $\theta$. La calculer pour $\theta = 60°$.

**4.2.** Exprimer la réaction de la piste en $C$ en fonction de $m$, $V_B$, $r$, $g$ et $\theta$. La calculer.
""", r"""
**1.** La vitesse en $M_i$ est assimilée à la vitesse moyenne entre $M_{i-1}$ et $M_{i+1}$ : $V_i = \dfrac{M_{i-1}M_{i+1}}{2\tau}$, avec $2\tau = 0{,}1\ \text{s}$.
- $V_1 = \dfrac{0{,}03}{0{,}1} = 0{,}3\ \text{m/s}$ ;
- $V_2 = \dfrac{0{,}05}{0{,}1} = 0{,}5\ \text{m/s}$ ;
- $V_3 = \dfrac{0{,}07}{0{,}1} = 0{,}7\ \text{m/s}$ ;
- $V_4 = \dfrac{0{,}09}{0{,}1} = 0{,}9\ \text{m/s}$.

**2.** $a_2 = \dfrac{V_3 - V_1}{2\tau} = \dfrac{0{,}7 - 0{,}3}{0{,}1} = 4\ \text{m/s}^2$ et $a_3 = \dfrac{V_4 - V_2}{2\tau} = \dfrac{0{,}9 - 0{,}5}{0{,}1} = 4\ \text{m/s}^2$.

L'accélération est constante (et les écarts successifs augmentent de $1\ \text{cm}$ à chaque intervalle, $\Delta = a\tau^2 = 4 \times 0{,}05^2 = 0{,}01\ \text{m}$) : la trajectoire étant rectiligne, le mouvement est rectiligne uniformément accéléré.

**3.1.** Dans un référentiel galiléen, la variation de l'énergie cinétique d'un solide entre deux instants est égale à la somme des travaux des forces extérieures qui s'exercent sur lui entre ces deux instants : $\Delta E_C = \sum W(\vec{F}_{ext})$.

**3.2.** Sans frottement, le poids et la réaction (normale) ne travaillent pas. Entre $A$ et un point d'abscisse $x$ : $\dfrac{1}{2}mV^2 = F\,x$. Pour un mouvement uniformément accéléré partant du repos, $V^2 = 2ax$, d'où
$$F = m\,a = 0{,}5 \times 4 = 2\ \text{N}.$$

**3.3.** Théorème de l'énergie cinétique entre $A$ et $B$ : $\dfrac{1}{2}mV_B^2 - 0 = (F - f)\,L$, donc
$$f = F - \dfrac{mV_B^2}{2L} = 2 - \dfrac{0{,}5 \times 2^2}{2 \times 2} = 1{,}5\ \text{N}.$$

**3.4.** La réaction a une composante normale $R_N$ qui compense le poids ($R_N = mg = 0{,}5 \times 10 = 5\ \text{N}$) et une composante tangentielle égale à $f = 1{,}5\ \text{N}$.
$$R = \sqrt{R_N^2 + f^2} = \sqrt{5^2 + 1{,}5^2} \approx 5{,}22\ \text{N} ; \qquad \tan\varphi = \dfrac{f}{R_N} = 0{,}3 \Rightarrow \varphi \approx 16{,}7°.$$

**4.1.** Sur $BC$, seul le poids travaille (la réaction est normale). Le point $C$ est plus haut que $B$ de $h = r(1 - \cos\theta)$. Théorème de l'énergie cinétique :
$$\dfrac{1}{2}mV_C^2 - \dfrac{1}{2}mV_B^2 = -mg\,r(1 - \cos\theta) \iff V_C = \sqrt{V_B^2 - 2g\,r(1 - \cos\theta)}.$$
Pour $\theta = 60°$ : $V_C = \sqrt{4 - 2 \times 10 \times 0{,}1 \times 0{,}5} = \sqrt{3} \approx 1{,}73\ \text{m/s}$.

**4.2.** En $C$, on projette la relation fondamentale de la dynamique sur la normale orientée vers le centre $O$ : la réaction $\vec{R}_C$ est dirigée vers $O$ et la composante du poids sur cet axe vaut $-mg\cos\theta$.
$$R_C - mg\cos\theta = m\dfrac{V_C^2}{r} \iff R_C = m\left(\dfrac{V_B^2}{r} + g(3\cos\theta - 2)\right).$$
Application : $R_C = 0{,}5 \times \left(\dfrac{4}{0{,}1} + 10 \times (1{,}5 - 2)\right) = 0{,}5 \times 35 = 17{,}5\ \text{N}$.
""", [], chapitre=CH, note="Énoncé retranscrit depuis le scan. Les distances de la figure 2 ont été mesurées sur le scan (grille millimétrée) ; g n'apparaît pas sur la partie lisible du scan, g = 10 m/s² est pris par défaut. La position de C (au-dessus de B, solide à l'intérieur de l'arc) est lue sur la figure 1.")

_add("bac-c-2013-sc-pc-ex4", r"""
**Exercice 4 (4 points)**

Une bobine de résistance $r = 10\ \Omega$ comporte $N = 1000$ spires de surface $S = 10\ \text{cm}^2$. Parcourue par un courant $I = 1\ \text{A}$, elle crée en son centre un champ magnétique $B = 1{,}25 \cdot 10^{-3}\ \text{T}$.

**1.** Calculer le flux propre $\Phi_p$ et l'inductance $L$ de la bobine.

**2.** À l'ouverture du circuit, le flux varie selon la loi affine $\Phi = At + B$. Préciser le signe de $A$ et la valeur de $B$.

**3.** Calculer la durée $\Delta t$ de l'ouverture si la f.é.m. induite vaut $e = 5\ \text{V}$.

**4.** Calculer le courant induit $i$ et le champ induit $B_i$.

**5.** La bobine est placée en série avec un conducteur ohmique $R = 20\ \Omega$ et un générateur $G$ (fig. 1). La voie $Y_1$ d'un oscilloscope visualise la tension $u_1$ aux bornes de la bobine et la voie $Y_2$ la tension $u_2$ aux bornes de $R$ ; la masse est au point commun à la bobine et à $R$.

**5.1.** Exprimer $u_1(t)$ et $u_2(t)$ en fonction de $i(t)$.

**5.2.** La voie $Y_2$ donne l'oscillogramme de la figure 2. Représenter $i(t)$ avec les échelles $1\ \text{cm} \to 5\ \text{ms}$ et $1\ \text{cm} \to 500\ \text{mA}$.

D'après la figure 2 : $u_2$ est une tension triangulaire qui part de $0$ à $t = 0$, décroît linéairement jusqu'à $-20\ \text{V}$ à $t = 10\ \text{ms}$, puis remonte linéairement à $0$ à $t = 20\ \text{ms}$, et ainsi de suite.
""", r"""
**1.** Flux propre : $\Phi_p = N\,B\,S = 1000 \times 1{,}25 \cdot 10^{-3} \times 10^{-3} = 1{,}25 \cdot 10^{-3}\ \text{Wb}$.

Inductance : $L = \dfrac{\Phi_p}{I} = \dfrac{1{,}25 \cdot 10^{-3}}{1} = 1{,}25 \cdot 10^{-3}\ \text{H} = 1{,}25\ \text{mH}$.

**2.** À l'ouverture, le courant et donc le flux diminuent : $\dfrac{d\Phi}{dt} = A < 0$. À $t = 0$ (début de l'ouverture), $\Phi = \Phi_p$, donc $B = \Phi_p = 1{,}25 \cdot 10^{-3}\ \text{Wb}$ (ici $B$ désigne la constante de la loi affine, pas le champ).

**3.** $e = -\dfrac{d\Phi}{dt} = -A$. Le flux passe de $\Phi_p$ à $0$ pendant $\Delta t$ : $A = -\dfrac{\Phi_p}{\Delta t}$, donc
$$\Delta t = \dfrac{\Phi_p}{e} = \dfrac{1{,}25 \cdot 10^{-3}}{5} = 2{,}5 \cdot 10^{-4}\ \text{s} = 0{,}25\ \text{ms}.$$

**4.** En considérant que le courant induit circule dans la bobine de résistance $r$ : $i = \dfrac{e}{r} = \dfrac{5}{10} = 0{,}5\ \text{A}$.

Le champ créé par la bobine est proportionnel à l'intensité ($B = 1{,}25 \cdot 10^{-3}\ \text{T}$ pour $1\ \text{A}$) :
$$B_i = 1{,}25 \cdot 10^{-3} \times 0{,}5 = 6{,}25 \cdot 10^{-4}\ \text{T}.$$
D'après la loi de Lenz, le courant induit s'oppose à la diminution du flux : $\vec{B}_i$ a le même sens que le champ initial.

**5.1.** Avec le sens du courant et les flèches de tension de la figure 1 (bobine en convention récepteur, $R$ en convention générateur par rapport à la masse) :
$$u_1 = r\,i + L\dfrac{di}{dt} \qquad ; \qquad u_2 = -R\,i.$$

**5.2.** $i(t) = -\dfrac{u_2(t)}{R}$ :
- de $0$ à $10\ \text{ms}$, $u_2$ passe de $0$ à $-20\ \text{V}$, donc $i$ croît linéairement de $0$ à $\dfrac{20}{20} = 1\ \text{A}$ ;
- de $10$ à $20\ \text{ms}$, $i$ décroît linéairement de $1\ \text{A}$ à $0$ ;
- et ainsi de suite (période $20\ \text{ms}$).

$i(t)$ est un signal triangulaire compris entre $0$ et $1\ \text{A}$, de pente $\pm\dfrac{1}{0{,}01} = \pm 100\ \text{A/s}$. Avec les échelles demandées : $2\ \text{cm}$ par demi-période en abscisse et un sommet à $2\ \text{cm}$ ($1\ \text{A}$) en ordonnée.
""", [], chapitre=IND, note="Énoncé retranscrit depuis le scan. Q4 : le sujet ne précise pas le circuit fermé sur la bobine ; on prend i = e/r (hypothèse). Q5.2 : forme de u2 lue sur l'oscillogramme (10 V et 5 ms pour 5 carreaux).")

_add("bac-c-2013-sc-pc-ex5", r"""
**Exercice 5 (4,5 points)**

Dans certains réacteurs nucléaires on utilise de l'uranium enrichi contenant $3\ \%$ d'uranium 235 et $97\ \%$ d'uranium 238.

**1.** Donner la composition du noyau $^{235}_{92}U$.

**2.** La fission de l'uranium 235 donne des produits radioactifs, parmi lesquels le césium $^{137}Cs$, émetteur $\beta^-$.

**2.1.** Écrire l'équation de la désintégration du césium 137 ; le noyau fils est obtenu dans un état excité.

**2.2.** Calculer l'énergie libérée par cette désintégration en joules et en MeV.

**2.3.** Quelle est la nature du rayonnement émis lors de la désexcitation du noyau fils ?

**3.** La demi-vie du césium 137 est $T = 30$ ans.

**3.1.** Définir la demi-vie.

**3.2.** Exprimer la masse $m(t)$ de césium restant en fonction de la masse initiale $m_0$ et de $T$.

**3.3.** Montrer qu'à $t = nT$, $m = \dfrac{m_0}{2^n}$. En déduire la durée approximative au bout de laquelle il reste $0{,}1\ \%$ de la masse initiale.

On donne les numéros atomiques : $I : 53$ ; $Xe : 54$ ; $Cs : 55$ ; $Ba : 56$ ; $La : 57$ ; $U : 92$.
Masses : $m(Cs) = 136{,}90709\ \text{u}$ ; $m(Ba) = 136{,}87511\ \text{u}$ ; $m(e^-) = 0{,}00055\ \text{u}$ ; $1\ \text{u} = 1{,}67 \cdot 10^{-27}\ \text{kg}$ ; $c = 3 \cdot 10^8\ \text{m/s}$ ; $1\ \text{eV} = 1{,}6 \cdot 10^{-19}\ \text{J}$.
""", r"""
**1.** $Z = 92$ protons et $A - Z = 235 - 92 = 143$ neutrons.

**2.1.** Conservation du nombre de charge et du nombre de masse :
$$^{137}_{55}Cs \longrightarrow\ ^{137}_{56}Ba^{*} +\ ^{\ 0}_{-1}e\ (+\ \bar{\nu}).$$
Le noyau fils est le baryum 137 dans un état excité.

**2.2.** Perte de masse (avec les masses de l'énoncé) :
$$\Delta m = m(Cs) - m(Ba) - m(e^-) = 136{,}90709 - 136{,}87511 - 0{,}00055 = 0{,}03143\ \text{u}.$$
$$E = \Delta m\,c^2 = 0{,}03143 \times 1{,}67 \cdot 10^{-27} \times (3 \cdot 10^8)^2 \approx 4{,}72 \cdot 10^{-12}\ \text{J} \approx 29{,}5\ \text{MeV}.$$
Cette valeur, obtenue avec les données du sujet, est beaucoup trop grande pour une désintégration $\beta^-$ (la valeur réelle pour le césium 137 est d'environ $1{,}2\ \text{MeV}$) : la masse du baryum donnée par le sujet est vraisemblablement erronée.

**2.3.** Le noyau fils excité revient à l'état fondamental en émettant un rayonnement électromagnétique de très courte longueur d'onde : le rayonnement $\gamma$.

**3.1.** La demi-vie $T$ est la durée au bout de laquelle la moitié des noyaux radioactifs présents initialement se sont désintégrés.

**3.2.** $m(t) = m_0\,e^{-\lambda t}$ avec $\lambda = \dfrac{\ln 2}{T}$, soit $m(t) = m_0\,e^{-\frac{\ln 2}{T}t}$.

**3.3.** À $t = nT$ : $m = m_0\,e^{-n\ln 2} = \dfrac{m_0}{2^n}$.

Il reste $0{,}1\ \%$ de $m_0$ quand $\dfrac{1}{2^n} = 10^{-3}$, soit $2^n = 1000$ :
$$n = \dfrac{\ln 1000}{\ln 2} \approx 9{,}97 \approx 10, \qquad t \approx 10\,T = 300\ \text{ans}.$$
""", [], chapitre=NUC, note="Énoncé retranscrit depuis le scan. ATTENTION Q2.2 : avec les masses données par le sujet on trouve environ 29,5 MeV, valeur irréaliste ; le corrigé fait le calcul avec les données du sujet et signale l'anomalie (la masse du baryum 137 est probablement fausse dans le sujet).")

# ═══════════════════════════════ C 2014 — session complémentaire ══════════════

_add("bac-c-2014-sc-pc-ex1", r"""
**Exercice 1 (4 points)**

On étudie la cinétique de la réaction entre les ions peroxodisulfate $S_2O_8^{2-}$ et les ions iodure $I^-$.

On donne : $E°(I_2/I^-) = 0{,}54\ \text{V}$ ; $E°(S_2O_8^{2-}/SO_4^{2-}) = 2\ \text{V}$.

**1.** Écrire l'équation de la réaction.

**2.** À $t = 0$ on mélange $V_1 = 50\ \text{mL}$ d'une solution $S_1$ de peroxodisulfate d'ammonium $(NH_4)_2S_2O_8$ de concentration $C_1 = 5 \cdot 10^{-2}\ \text{mol/L}$ et $V_2 = 50\ \text{mL}$ d'une solution d'iodure de potassium $KI$ de concentration $C_2 = 16 \cdot 10^{-2}\ \text{mol/L}$. À différents instants on prélève $V = 10\ \text{mL}$ du mélange, on y ajoute de l'eau glacée et on dose le diiode formé par une solution de thiosulfate de sodium : $2S_2O_3^{2-} + I_2 \longrightarrow S_4O_6^{2-} + 2I^-$.

**2.1.** Calculer les concentrations $[S_2O_8^{2-}]_0$ et $[I^-]_0$ dans le mélange initial.

**2.2.** Préciser le réactif limitant.

**3.** On obtient la courbe $[I^-] = f(t)$. D'après la figure : $[I^-]$ part de $0{,}080\ \text{mol/L}$ et tend vers $0{,}030\ \text{mol/L}$ ; la tangente à la courbe tracée à $t = 15\ \text{min}$ coupe l'axe des concentrations vers $0{,}057\ \text{mol/L}$ et passe par le point ($32{,}3\ \text{min}$ ; $0{,}0224\ \text{mol/L}$).

**3.1.** Calculer la concentration $[I^-]$ restante en fin de réaction.

**3.2.** Définir la vitesse instantanée de disparition des ions $I^-$. Déterminer graphiquement sa valeur à $t = 15\ \text{min}$. En déduire la vitesse de formation du diiode à cet instant.

**4.** On refait la même expérience avec $C'_2 = 18 \cdot 10^{-2}\ \text{mol/L}$ (toujours $V_2 = 50\ \text{mL}$). Donner l'allure des deux courbes et les valeurs de $[I^-]_{01}$, $[I^-]_{02}$, $[I^-]_{r1}$ et $[I^-]_{r2}$.
""", r"""
**1.** $E°(S_2O_8^{2-}/SO_4^{2-}) > E°(I_2/I^-)$ : l'ion peroxodisulfate oxyde l'ion iodure.
$$S_2O_8^{2-} + 2e^- \longrightarrow 2SO_4^{2-} \qquad ; \qquad 2I^- \longrightarrow I_2 + 2e^-$$
$$S_2O_8^{2-} + 2I^- \longrightarrow 2SO_4^{2-} + I_2.$$

**2.1.** Volume total $V_T = 100\ \text{mL}$ :
$$[S_2O_8^{2-}]_0 = \dfrac{C_1V_1}{V_T} = \dfrac{0{,}05 \times 50}{100} = 0{,}025\ \text{mol/L} ; \qquad [I^-]_0 = \dfrac{C_2V_2}{V_T} = \dfrac{0{,}16 \times 50}{100} = 0{,}08\ \text{mol/L}.$$

**2.2.** Il faudrait $2 \times 0{,}025 = 0{,}05\ \text{mol/L}$ d'ions iodure pour consommer tout le peroxodisulfate ; on en a $0{,}08$ : le réactif limitant est $S_2O_8^{2-}$.

**3.1.** En fin de réaction : $[I^-]_r = [I^-]_0 - 2[S_2O_8^{2-}]_0 = 0{,}08 - 0{,}05 = 0{,}03\ \text{mol/L}$, ce que confirme l'asymptote de la courbe.

**3.2.** La vitesse instantanée de disparition de $I^-$ est $v(I^-) = -\dfrac{d[I^-]}{dt}$ : c'est l'opposé du coefficient directeur de la tangente à la courbe à l'instant considéré.

À $t = 15\ \text{min}$, d'après la tangente tracée :
$$v(I^-) = -\dfrac{0{,}0224 - 0{,}057}{32{,}3 - 0} \approx 1{,}1 \cdot 10^{-3}\ \text{mol} \cdot \text{L}^{-1} \cdot \text{min}^{-1}.$$
D'après l'équation, il se forme une mole de $I_2$ pour deux moles de $I^-$ consommées :
$$v(I_2) = \dfrac{v(I^-)}{2} \approx 5{,}3 \cdot 10^{-4}\ \text{mol} \cdot \text{L}^{-1} \cdot \text{min}^{-1}.$$

**4.** $[I^-]_{01} = 0{,}08\ \text{mol/L}$ et $[I^-]_{r1} = 0{,}03\ \text{mol/L}$ (expérience 1).

$[I^-]_{02} = \dfrac{0{,}18 \times 50}{100} = 0{,}09\ \text{mol/L}$ ; $S_2O_8^{2-}$ reste limitant, donc $[I^-]_{r2} = 0{,}09 - 0{,}05 = 0{,}04\ \text{mol/L}$.

Allure : les deux courbes sont décroissantes. La courbe 2 part de plus haut ($0{,}09$) et tend vers $0{,}04$ ; la concentration initiale en réactif étant plus grande, la réaction est plus rapide au début (la pente de la courbe 2 à l'origine est plus forte en valeur absolue).
""", [], chapitre=CIN, note="Énoncé retranscrit depuis le scan. Q3.2 : la vitesse vient de la tangente tracée sur la figure du sujet (lecture sur le scan, environ 10 % d'incertitude) ; c'est un ordre de grandeur, pas une valeur exacte.")

_add("bac-c-2014-sc-pc-ex2", r"""
**Exercice 2 (3 points)**

L'hydrolyse d'un ester $E$ donne un acide carboxylique $A$ et un alcool $B$.

**1.** L'alcool $B$ a pour formule brute $C_4H_{10}O$.

**1.1.** L'oxydation ménagée de $B$ par une solution acidifiée de dichromate de potassium donne un composé $B'$ qui réagit avec la D.N.P.H. mais ne réagit ni avec le réactif de Tollens ni avec la liqueur de Fehling. Conclure. Donner les formules semi-développées et les noms de $B$ et $B'$.

**1.2.** Donner les formules semi-développées non ramifiées des isomères de $B$, leurs noms et leurs fonctions.

**2.** L'acide $A$ a une masse molaire $M = 74\ \text{g/mol}$. Déterminer sa formule brute, sa formule semi-développée et son nom.

**3.** Donner la formule semi-développée et le nom de l'ester $E$.

On donne : $H : 1$ ; $C : 12$ ; $O : 16$ (g/mol).
""", r"""
**1.1.** $B'$ réagit avec la D.N.P.H. : c'est un composé carbonylé. Il ne réagit ni avec le réactif de Tollens ni avec la liqueur de Fehling : ce n'est pas un aldéhyde, c'est une cétone. $B$ est donc un alcool secondaire.

Le seul alcool secondaire de formule $C_4H_{10}O$ est :
- $B$ : $CH_3-CH(OH)-CH_2-CH_3$, butan-2-ol ;
- $B'$ : $CH_3-CO-CH_2-CH_3$, butanone.

**1.2.** Isomères à chaîne non ramifiée de formule $C_4H_{10}O$ :
- $CH_3-CH_2-CH_2-CH_2-OH$ : butan-1-ol (alcool primaire) ;
- $CH_3-CH(OH)-CH_2-CH_3$ : butan-2-ol (alcool secondaire) ;
- $CH_3-O-CH_2-CH_2-CH_3$ : méthoxypropane (étheroxyde) ;
- $CH_3-CH_2-O-CH_2-CH_3$ : éthoxyéthane (étheroxyde).

**2.** Acide carboxylique saturé $C_nH_{2n}O_2$ : $14n + 32 = 74 \iff n = 3$.

$A$ : $C_3H_6O_2$, soit $CH_3-CH_2-COOH$, acide propanoïque.

**3.** $E$ est l'ester de l'acide propanoïque et du butan-2-ol :
$$CH_3-CH_2-COO-CH(CH_3)-CH_2-CH_3 : \text{propanoate de 1-méthylpropyle}.$$
""", [], chapitre=ORG, note="Énoncé retranscrit depuis le scan.")

_add("bac-c-2014-sc-pc-ex3", r"""
**Exercice 3 (4,5 points)**

Un satellite $(S)$ de masse $m$ est mis sur orbite par la fusée Ariane. On étudie son mouvement dans le référentiel géocentrique supposé galiléen. Le satellite décrit une orbite circulaire de rayon $r$ autour de la Terre, de centre $O$ et de masse $M$.

**1.1.** Donner l'expression vectorielle de la force exercée par la Terre sur le satellite en fonction de $G$, $M$, $m$, $r$ et du vecteur unitaire $\vec{u}$ dirigé de $O$ vers $(S)$.

**1.2.** Montrer que le mouvement est circulaire uniforme. Faire un schéma.

**1.3.** Exprimer la vitesse $V$ et la période $T$ en fonction de $G$, $M$ et $r$.

**2.1.** Qu'appelle-t-on satellite géostationnaire ? Quel est le plan de son orbite ?

**2.2.** Calculer le rayon $r_2$ de l'orbite géostationnaire.

**3.** Le satellite passe d'une orbite basse de rayon $r_1$ à l'orbite géostationnaire de rayon $r_2$.

**3.1.** Exprimer son énergie cinétique $E_C$ en fonction de $G$, $M$, $m$ et $r$.

**3.2.** L'énergie potentielle de gravitation est $E_P = -\dfrac{GMm}{r}$. Exprimer l'énergie mécanique $E_m$.

**3.3.** Exprimer $E_m$ et $E_P$ en fonction de $E_C$.

**3.4.** Exprimer l'énergie $W$ qu'il faut fournir au satellite en fonction de $G$, $M$, $m$, $r_1$ et $r_2$. La calculer.

Données : $M = 6 \cdot 10^{24}\ \text{kg}$ ; $R = 6380\ \text{km}$ ; $m = 1000\ \text{kg}$ ; $r_1 = 6700\ \text{km}$ ; $G = 6{,}67 \cdot 10^{-11}\ \text{SI}$ ; $T^2 = (24\ \text{h})^2 = 7{,}5 \cdot 10^9\ \text{s}^2$ ; $\pi^2 \approx 10$.
""", r"""
**1.1.** $\vec{F} = -\dfrac{GMm}{r^2}\,\vec{u}$ (force attractive, dirigée vers le centre de la Terre).

**1.2.** Seule force : $\vec{F}$. Deuxième loi de Newton : $\vec{a} = \dfrac{\vec{F}}{m} = -\dfrac{GM}{r^2}\vec{u}$. L'accélération est centripète : sa composante tangentielle est nulle, donc $\dfrac{dV}{dt} = 0$ et la valeur de la vitesse est constante. La trajectoire étant un cercle, le mouvement est circulaire uniforme. (Schéma : cercle de centre $O$, $\vec{F}$ et $\vec{a}$ dirigés de $(S)$ vers $O$, $\vec{V}$ tangent au cercle.)

**1.3.** $a = \dfrac{V^2}{r} = \dfrac{GM}{r^2}$, donc $V = \sqrt{\dfrac{GM}{r}}$ et $T = \dfrac{2\pi r}{V} = 2\pi\sqrt{\dfrac{r^3}{GM}}$.

**2.1.** Un satellite géostationnaire paraît immobile pour un observateur terrestre : il tourne dans le même sens que la Terre, avec la même période (environ $24\ \text{h}$), sur une orbite circulaire située dans le plan de l'équateur.

**2.2.** $T^2 = \dfrac{4\pi^2 r_2^3}{GM}$, d'où
$$r_2 = \left(\dfrac{GMT^2}{4\pi^2}\right)^{1/3} = \left(\dfrac{6{,}67 \cdot 10^{-11} \times 6 \cdot 10^{24} \times 7{,}5 \cdot 10^9}{40}\right)^{1/3} \approx 4{,}22 \cdot 10^7\ \text{m} \approx 42\,200\ \text{km}.$$

**3.1.** $E_C = \dfrac{1}{2}mV^2 = \dfrac{GMm}{2r}$.

**3.2.** $E_m = E_C + E_P = \dfrac{GMm}{2r} - \dfrac{GMm}{r} = -\dfrac{GMm}{2r}$.

**3.3.** $E_m = -E_C$ et $E_P = -2E_C$.

**3.4.** L'énergie à fournir est la variation d'énergie mécanique :
$$W = E_m(r_2) - E_m(r_1) = \dfrac{GMm}{2}\left(\dfrac{1}{r_1} - \dfrac{1}{r_2}\right).$$
$$W = \dfrac{6{,}67 \cdot 10^{-11} \times 6 \cdot 10^{24} \times 1000}{2}\left(\dfrac{1}{6{,}7 \cdot 10^6} - \dfrac{1}{4{,}22 \cdot 10^7}\right) \approx 2{,}5 \cdot 10^{10}\ \text{J}.$$
""", [], chapitre=GRAV, note="Énoncé retranscrit depuis le scan.")

# ═══════════════════════════════ C 2015 — session complémentaire ══════════════

_add("bac-c-2015-sc-pc-ex1", r"""
**Exercice 1 (3,5 points)**

On étudie la réaction totale d'équation $2I^- + H_2O_2 + 2H_3O^+ \longrightarrow 4H_2O + I_2$.

À $t = 0$ et à $25\ °\text{C}$, on mélange $V_1 = 100\ \text{mL}$ d'eau oxygénée de concentration $C_1 = 4{,}5 \cdot 10^{-2}\ \text{mol/L}$ et $V_2 = 100\ \text{mL}$ d'iodure de potassium de concentration $C_2 = 6 \cdot 10^{-2}\ \text{mol/L}$, en présence d'un excès d'acide sulfurique.

**1.1.** Vérifier que $n_0(H_2O_2) = 4{,}5 \cdot 10^{-3}\ \text{mol}$ et $n_0(I^-) = 6 \cdot 10^{-3}\ \text{mol}$.

**1.2.** Montrer que $I^-$ est le réactif limitant.

**1.3.** Calculer la quantité de matière maximale de diiode formé.

**2.** On fait des prélèvements que l'on verse dans de l'eau glacée et l'on dose le diiode formé par une solution de thiosulfate de sodium. On obtient la courbe $n(I_2) = f(t)$ et sa tangente $(\Delta)$ au point d'abscisse $t = 9\ \text{min}$. D'après la figure : $(\Delta)$ passe par les points ($1{,}1\ \text{min}$ ; $1{,}62\ \text{mmol}$) et ($19\ \text{min}$ ; $3{,}3\ \text{mmol}$).

**2.1.** Définir la vitesse instantanée de formation du diiode. Calculer sa valeur à $t = 9\ \text{min}$.

**2.2.** Cette vitesse diminue-t-elle ou augmente-t-elle pour $t' > t$ ? Justifier à partir de l'allure de la courbe.

**3.** Citer deux facteurs cinétiques qui permettent d'augmenter la vitesse initiale de la réaction.
""", r"""
**1.1.** $n_0(H_2O_2) = C_1V_1 = 4{,}5 \cdot 10^{-2} \times 0{,}1 = 4{,}5 \cdot 10^{-3}\ \text{mol}$ ; $n_0(I^-) = C_2V_2 = 6 \cdot 10^{-2} \times 0{,}1 = 6 \cdot 10^{-3}\ \text{mol}$.

**1.2.** Avancement maximal si $H_2O_2$ était limitant : $x = 4{,}5 \cdot 10^{-3}\ \text{mol}$ ; si $I^-$ était limitant : $\dfrac{6 \cdot 10^{-3}}{2} = 3 \cdot 10^{-3}\ \text{mol}$. La plus petite valeur l'emporte : $I^-$ est limitant ($H_3O^+$ est en excès).

**1.3.** $n(I_2)_{max} = x_{max} = 3 \cdot 10^{-3}\ \text{mol}$ (c'est l'asymptote de la courbe, $3\ \text{mmol}$).

**2.1.** La vitesse instantanée de formation du diiode est $v = \dfrac{dn(I_2)}{dt}$ : c'est le coefficient directeur de la tangente à la courbe à l'instant considéré.

À $t = 9\ \text{min}$, avec la tangente $(\Delta)$ :
$$v = \dfrac{3{,}3 - 1{,}62}{19 - 1{,}1} \approx 0{,}094\ \text{mmol/min} \approx 9 \cdot 10^{-5}\ \text{mol/min}.$$

**2.2.** La courbe s'incurve et tend vers une asymptote horizontale : la pente des tangentes diminue au cours du temps. La vitesse diminue donc pour $t' > t$ (les réactifs s'épuisent).

**3.** Augmenter la température du mélange ; augmenter les concentrations initiales des réactifs. (On peut aussi utiliser un catalyseur.)
""", [], chapitre=CIN, note="Énoncé retranscrit depuis le scan (coupé sur le bord droit). Q2.1 : points de la tangente lus sur une figure petite et peu soignée, environ 15 % d'incertitude sur la vitesse ; le résultat est un ordre de grandeur.")

_add("bac-c-2015-sc-pc-ex2", r"""
**Exercice 2 (3,5 points)**

**1.** Une solution d'acide méthanoïque $HCOOH$ de concentration $C = 0{,}01\ \text{mol/L}$ a un pH égal à $2{,}9$.

**1.1.** Calculer $[H_3O^+]$.

**1.2.** L'acide méthanoïque est-il fort ou faible ?

**1.3.** Écrire l'équation de sa réaction avec l'eau.

**1.4.** Calculer son $pK_a$.

**2.** On dose $V_A = 15\ \text{cm}^3$ d'acide chlorhydrique de concentration $C_a = 10^{-2}\ \text{mol/L}$, additionné de quelques gouttes de B.B.T., par une solution de soude de concentration $C_b = 2 \cdot 10^{-2}\ \text{mol/L}$.

**2.1.** Écrire l'équation de la réaction de dosage.

**2.2.** Comment repère-t-on l'équivalence ? Quel est le pH à l'équivalence ?

**2.3.** Calculer le volume $V_b$ de soude versé à l'équivalence.

**3.** On veut préparer une solution tampon $(S)$ de pH $3{,}8$ et de volume $V = 20\ \text{mL}$ en mélangeant un volume $V_A$ de la solution d'acide méthanoïque précédente et un volume $V_B$ de la solution de soude précédente.

**3.1.** Calculer $V_A$ et $V_B$.

**3.2.** Écrire l'équation-bilan de la réaction.
""", r"""
**1.1.** $[H_3O^+] = 10^{-pH} = 10^{-2{,}9} \approx 1{,}26 \cdot 10^{-3}\ \text{mol/L}$.

**1.2.** $[H_3O^+] < C$ (ou $pH = 2{,}9 > -\log C = 2$) : l'acide n'est pas totalement dissocié, il est faible.

**1.3.** $HCOOH + H_2O \rightleftharpoons HCOO^- + H_3O^+$.

**1.4.** En négligeant $[OH^-]$ : $[HCOO^-] = [H_3O^+]$ et $[HCOOH] = C - [H_3O^+]$.
$$K_a = \dfrac{[H_3O^+]^2}{C - [H_3O^+]} = \dfrac{(1{,}26 \cdot 10^{-3})^2}{0{,}01 - 1{,}26 \cdot 10^{-3}} \approx 1{,}8 \cdot 10^{-4} \Rightarrow pK_a \approx 3{,}7.$$

**2.1.** $H_3O^+ + OH^- \longrightarrow 2H_2O$.

**2.2.** À l'équivalence, le B.B.T. vire du jaune au vert (zone de virage autour de pH 7). Pour le dosage d'un acide fort par une base forte, le pH à l'équivalence vaut $7$ à $25\ °\text{C}$.

**2.3.** À l'équivalence : $C_aV_A = C_bV_b$, d'où $V_b = \dfrac{C_aV_A}{C_b} = \dfrac{10^{-2} \times 15}{2 \cdot 10^{-2}} = 7{,}5\ \text{cm}^3$.

**3.1.** Un tampon de pH égal au $pK_a$ ($pK_a \approx 3{,}8$) s'obtient à la demi-équivalence : la soude versée transforme la moitié de l'acide, $[HCOO^-] = [HCOOH]$.
$$C_bV_B = \dfrac{CV_A}{2} \iff 2 \cdot 10^{-2}\,V_B = 5 \cdot 10^{-3}\,V_A \iff V_A = 4V_B.$$
Avec $V_A + V_B = 20\ \text{mL}$ : $V_B = 4\ \text{mL}$ et $V_A = 16\ \text{mL}$.

**3.2.** $HCOOH + OH^- \longrightarrow HCOO^- + H_2O$.
""", [], chapitre=AB, note="Énoncé retranscrit depuis le scan. Q1.4 : le calcul donne pKa ≈ 3,74, arrondi à 3,7 (valeur tabulée 3,8). Q3.1 : le tampon de pH 3,8 est assimilé à la demi-équivalence (pH = pKa ≈ 3,8) ; avec pKa = 3,74 exactement on trouverait VB ≈ 4,2 mL et VA ≈ 15,8 mL.")

_add("bac-c-2015-sc-pc-ex3", r"""
**Exercice 3 (4,5 points)**

On néglige le poids des ions devant les autres forces.

Des ions $^{12}CO_2^+$ (masse $m_1$) et $^{13}CO_2^+$ (masse $m_2$) pénètrent en $O_1$ avec une vitesse négligeable dans une chambre d'accélération $(Q)$ où règne une tension $U_0 = U_A - U_B$ entre les plaques $A$ et $B$. Ils en sortent en $O_2$ avec les vitesses $V_1$ et $V_2$ et pénètrent dans une région $(P)$ où règne un champ magnétique uniforme $\vec{B}$ perpendiculaire au plan de la figure ; ils sont déviés vers une plaque sensible. D'après la figure : les ions vont de $O_1$ vers $O_2$ horizontalement vers la droite, et la plaque sensible est située dans le plan d'entrée du champ, au-dessous de $O_2$.

**1.1.** Représenter le champ et la force électriques dans la chambre d'accélération.

**1.2.** Quel est le signe de $U_0$ ?

**1.3.** Exprimer $V_1$ et $V_2$ en fonction de $U_0$, $e$, $m_1$ et $m_2$.

**2.1.** Préciser le sens de $\vec{B}$ pour que les ions soient déviés vers la plaque sensible.

**2.2.** Montrer que le mouvement d'un ion dans $(P)$ est circulaire uniforme et exprimer le rayon $r_1$ en fonction de $V_1$, $e$, $B$ et $m_1$.

**2.3.** Montrer que $\dfrac{r_1}{r_2} = \sqrt{\dfrac{m_1}{m_2}}$.

**2.4.** Calculer la distance $MN$ entre les points d'impact des deux ions.

**3.** Dopage : on mesure dans l'urine d'un athlète le nombre $N_1$ d'ions contenant du carbone 12 et le nombre $N_2$ d'ions contenant du carbone 13. On pose $R = \dfrac{N_2}{N_1}$ et $X = \left(\dfrac{R}{R_{standard}} - 1\right) \times 10^3$ avec $R_{standard} = 10{,}83 \cdot 10^{-3}$. L'athlète est déclaré dopé si $X < -27$. Compléter le tableau (colonnes $R$, $X$, dopage oui ou non) pour deux athlètes : $J_1$ ($N_1 = 2231$ ; $N_2 = 24$) et $J_2$ ($N_1 = 2575$ ; $N_2 = 27$).

Données : $|U_0| = 4 \cdot 10^3\ \text{V}$ ; $m_1 = 7{,}31 \cdot 10^{-26}\ \text{kg}$ ; $m_2 = 7{,}47 \cdot 10^{-26}\ \text{kg}$ ; $B = 0{,}25\ \text{T}$ ; $e = 1{,}6 \cdot 10^{-19}\ \text{C}$.
""", r"""
**1.1.** Les ions positifs doivent être accélérés de $A$ vers $B$ : la force électrique $\vec{F} = e\vec{E}$ est dirigée de $A$ vers $B$, et le champ $\vec{E}$ aussi (perpendiculaire aux plaques, de $A$ vers $B$).

**1.2.** Le champ électrique est dirigé vers les potentiels décroissants : $V_A > V_B$, donc $U_0 = U_A - U_B > 0$.

**1.3.** Théorème de l'énergie cinétique entre $O_1$ et $O_2$ : $\dfrac{1}{2}m_1V_1^2 - 0 = eU_0$.
$$V_1 = \sqrt{\dfrac{2eU_0}{m_1}} \qquad ; \qquad V_2 = \sqrt{\dfrac{2eU_0}{m_2}}.$$

**2.1.** En $O_2$, la vitesse est horizontale vers la droite et la force magnétique $\vec{F} = e\vec{V} \wedge \vec{B}$ doit être dirigée vers le bas (vers la plaque sensible). Le champ $\vec{B}$ est donc sortant (orienté vers l'avant du plan de la figure).

**2.2.** La force magnétique est perpendiculaire à $\vec{V}$ : elle ne travaille pas, donc $V$ reste constante. Elle est de plus constante en valeur ($F = eVB$) et contenue dans le plan perpendiculaire à $\vec{B}$ : l'accélération est normale, de valeur constante $\dfrac{eVB}{m}$. Le mouvement est circulaire uniforme, de rayon
$$r_1 = \dfrac{m_1V_1}{eB} = \dfrac{1}{B}\sqrt{\dfrac{2m_1U_0}{e}}.$$

**2.3.** $\dfrac{r_1}{r_2} = \dfrac{\sqrt{2m_1U_0/e}}{\sqrt{2m_2U_0/e}} = \sqrt{\dfrac{m_1}{m_2}}$.

**2.4.** Les ions décrivent un demi-cercle avant d'atteindre la plaque, en des points situés à $2r_1$ et $2r_2$ de $O_2$.
$$r_1 = \dfrac{1}{0{,}25}\sqrt{\dfrac{2 \times 7{,}31 \cdot 10^{-26} \times 4 \cdot 10^3}{1{,}6 \cdot 10^{-19}}} \approx 0{,}2418\ \text{m} ; \qquad r_2 = r_1\sqrt{\dfrac{m_2}{m_1}} \approx 0{,}2444\ \text{m}.$$
$$MN = 2(r_2 - r_1) \approx 5{,}3 \cdot 10^{-3}\ \text{m} = 5{,}3\ \text{mm}.$$

**3.**

| Athlète | $R$ | $X$ | Dopage |
|---|---|---|---|
| $J_1$ | $\dfrac{24}{2231} \approx 1{,}076 \cdot 10^{-2}$ | $\approx -6{,}7$ | non |
| $J_2$ | $\dfrac{27}{2575} \approx 1{,}049 \cdot 10^{-2}$ | $\approx -31{,}8$ | oui |

Par exemple pour $J_2$ : $X = \left(\dfrac{1{,}0485 \cdot 10^{-2}}{1{,}083 \cdot 10^{-2}} - 1\right) \times 10^3 \approx -31{,}8 < -27$.
""", [], chapitre=MCU, note="Énoncé retranscrit depuis le scan (coupé sur le bord droit). Q3 : la valeur de R standard est coupée sur le scan après « 10,83 » ; la puissance 10⁻³ est déduite (sans elle X vaudrait environ −999 pour les deux athlètes). Le sens de B et la position de la plaque sont lus sur la figure.")

_add("bac-c-2015-sc-pc-ex4", r"""
**Exercice 4 (4,5 points)**

Une corde $SC$ de longueur $l = 1\ \text{m}$ est tendue horizontalement. Son extrémité $S$ est liée à une lame vibrante qui lui impose un mouvement sinusoïdal vertical d'amplitude $a = 3\ \text{mm}$ et de fréquence $N$ : $y_S = 3 \cdot 10^{-3}\cos(2\pi Nt + \varphi_S)$ (en m). Le mouvement de $S$ commence à $t = 0$. L'extrémité $C$ est reliée à un support fixe par l'intermédiaire d'une pelote de coton.

La figure donne l'aspect de la corde à $t = 0{,}06\ \text{s}$. D'après la figure : la longueur d'onde vaut $0{,}2\ \text{m}$, le front de l'onde est à $0{,}6\ \text{m}$ de $S$, la portion de corde juste derrière le front est un creux et $S$ est en $y = 0$.

**1.1.** Quel est le rôle de la pelote de coton ?

**1.2.** Pourquoi l'onde est-elle transversale ?

**2.1.** Déterminer graphiquement la longueur d'onde $\lambda$.

**2.2.** Montrer que la célérité vaut $V = 10\ \text{m/s}$. En déduire $N$.

**3.1.** Écrire l'équation horaire du mouvement d'un point $M$ de la corde tel que $SM = x$.

**3.2.** Déterminer $\varphi_S$ à partir de la courbe.

**3.3.** Calculer l'instant $t_f$ où l'onde atteint l'extrémité $C$.

**3.4.** À l'instant $t_f$, déterminer le nombre et les positions des points de la corde qui vibrent en quadrature retard avec $S$.
""", r"""
**1.1.** La pelote de coton absorbe l'énergie de l'onde qui arrive en $C$ : elle empêche la réflexion de l'onde (pas d'onde réfléchie qui se superposerait à l'onde incidente).

**1.2.** La déformation (verticale) est perpendiculaire à la direction de propagation (horizontale) : l'onde est transversale.

**2.1.** D'après la courbe, la plus petite distance entre deux points dans le même état vibratoire est $\lambda = 0{,}2\ \text{m}$.

**2.2.** À $t = 0{,}06\ \text{s}$ le front est à $d = 0{,}6\ \text{m}$ : $V = \dfrac{d}{t} = \dfrac{0{,}6}{0{,}06} = 10\ \text{m/s}$.
$$N = \dfrac{V}{\lambda} = \dfrac{10}{0{,}2} = 50\ \text{Hz}.$$

**3.1.** Le point $M$ reproduit le mouvement de $S$ avec le retard $\theta = \dfrac{x}{V}$ :
$$y_M(t) = 3 \cdot 10^{-3}\cos\left(100\pi\left(t - \dfrac{x}{10}\right) + \varphi_S\right) = 3 \cdot 10^{-3}\cos(100\pi t + \varphi_S - 10\pi x)\ \text{pour } t \geq \dfrac{x}{10},$$
et $y_M = 0$ avant.

**3.2.** Le point du front, qui vient juste d'être atteint, commence le mouvement de $S$. La portion juste derrière le front est un creux : $S$ a commencé son mouvement vers le bas. À $t = 0$ : $y_S = a\cos\varphi_S = 0$ et $\dfrac{dy_S}{dt} = -2\pi Na\sin\varphi_S < 0$, donc $\cos\varphi_S = 0$ et $\sin\varphi_S > 0$ : $\varphi_S = \dfrac{\pi}{2}\ \text{rad}$.

(Vérification : à $t = 0{,}06\ \text{s}$, soit trois périodes, $y_S = a\cos(6\pi + \pi/2) = 0$, ce que montre la figure.)

**3.3.** $t_f = \dfrac{l}{V} = \dfrac{1}{10} = 0{,}1\ \text{s}$.

**3.4.** $M$ est en quadrature retard avec $S$ si son retard de phase vaut $\dfrac{2\pi x}{\lambda} = \dfrac{\pi}{2} + 2k\pi$, soit $x = \dfrac{\lambda}{4} + k\lambda = 0{,}05 + 0{,}2k$ (en m), avec $0 < x \leq 1$ :
$$k \in \{0 ; 1 ; 2 ; 3 ; 4\} : \quad x = 0{,}05\ \text{m} ; 0{,}25\ \text{m} ; 0{,}45\ \text{m} ; 0{,}65\ \text{m} ; 0{,}85\ \text{m}.$$
Il y a 5 points.
""", [], chapitre=OND, note="Énoncé retranscrit depuis le scan. λ, position du front et forme de la corde lues sur la figure.")

_add("bac-c-2015-sc-pc-ex5", r"""
**Exercice 5 (4 points)**

**1.** L'uranium $^{238}_{92}U$ se transforme en radium $^{226}_{88}Ra$ par une suite de $x$ désintégrations $\alpha$ et $y$ désintégrations $\beta^-$. Déterminer $x$ et $y$.

**2.** Le radium 226 est émetteur $\alpha$ et donne du radon $Rn$.

**2.1.** Écrire l'équation de la désintégration.

**2.2.** On donne : $m(Ra) = 225{,}9771\ \text{u}$ ; $m(Rn) = 221{,}9703\ \text{u}$ ; $m_\alpha = 4{,}0015\ \text{u}$ ; $1\ \text{u} = 931{,}5\ \text{MeV}/c^2$.

**2.2.1.** Calculer la perte de masse.

**2.2.2.** Calculer l'énergie libérée.

**3.** Le noyau de radium est au repos ; le radon est obtenu dans son état fondamental. On admet que $m_\alpha\vec{v}_\alpha = -m_{Rn}\vec{v}_{Rn}$ et que l'énergie libérée se retrouve sous forme d'énergie cinétique.

**3.1.** Calculer les énergies cinétiques $E_{C\alpha}$ et $E_{CRn}$.

**3.2.** Calculer les vitesses des deux particules ($c = 3 \cdot 10^8\ \text{m/s}$).
""", r"""
**1.** $^{238}_{92}U \longrightarrow\ ^{226}_{88}Ra + x\,{}^4_2He + y\,{}^{\ 0}_{-1}e$.

Conservation du nombre de masse : $238 = 226 + 4x$, donc $x = 3$.

Conservation du nombre de charge : $92 = 88 + 2x - y$, donc $y = 2$.

**2.1.** $^{226}_{88}Ra \longrightarrow\ ^{222}_{86}Rn +\ ^4_2He$.

**2.2.1.** $\Delta m = m(Ra) - m(Rn) - m_\alpha = 225{,}9771 - 221{,}9703 - 4{,}0015 = 0{,}0053\ \text{u}$.

**2.2.2.** $E = \Delta m\,c^2 = 0{,}0053 \times 931{,}5 \approx 4{,}94\ \text{MeV}$.

**3.1.** De $m_\alpha v_\alpha = m_{Rn}v_{Rn}$ on tire $\dfrac{E_{C\alpha}}{E_{CRn}} = \dfrac{m_{Rn}}{m_\alpha}$. Avec $E_{C\alpha} + E_{CRn} = E$ :
$$E_{C\alpha} = E\,\dfrac{m_{Rn}}{m_{Rn} + m_\alpha} \approx 4{,}94 \times \dfrac{221{,}9703}{225{,}9718} \approx 4{,}85\ \text{MeV} ; \qquad E_{CRn} = E - E_{C\alpha} \approx 0{,}087\ \text{MeV}.$$

**3.2.** $E_C = \dfrac{1}{2}mv^2$, donc $v = c\sqrt{\dfrac{2E_C}{mc^2}}$ avec $mc^2$ en MeV :
$$v_\alpha = 3 \cdot 10^8\sqrt{\dfrac{2 \times 4{,}85}{4{,}0015 \times 931{,}5}} \approx 1{,}53 \cdot 10^7\ \text{m/s} ; \qquad v_{Rn} = \dfrac{m_\alpha v_\alpha}{m_{Rn}} \approx 2{,}76 \cdot 10^5\ \text{m/s}.$$
""", [], chapitre=NUC, note="Énoncé retranscrit depuis le scan.")

# ═══════════════════════════════ C 2023 — session normale ═════════════════════
# Aucun corrigé officiel. Le PDF du sujet se termine par une « proposition de corrigé »
# non officielle (QCM, exercices 1 et 2, exercice 3 jusqu'à 1.3.2, exercice 5) : chaque
# réponse ci-dessous a été rédigée puis comparée à cette proposition quand elle existe.

_add("bac-c-2023-sn-pc-ex1", r"""
**QCM (4 points)**

Choisir la réponse exacte.

**1.** La constante d'acidité $K_a$ de la réaction $NH_4^+ + H_2O \rightleftharpoons NH_3 + H_3O^+$ s'écrit : (A) $K_a = \dfrac{[H_3O^+][NH_4^+]}{[NH_3][H_2O]}$ ; (B) $K_a = \dfrac{[H_3O^+][NH_4^+]}{[NH_3]}$ ; (C) $K_a = \dfrac{[H_3O^+][NH_3]}{[NH_4^+]}$.

**2.** L'hydratation du but-2-ène ne donne qu'un seul alcool. Cet alcool est : (A) tertiaire ; (B) secondaire ; (C) primaire.

**3.** La radioactivité $\alpha$ est l'émission : (A) d'un électron ; (B) d'un positon ; (C) d'un noyau d'hélium.

**4.** L'interfrange $i$ s'écrit : (A) $\dfrac{\lambda D}{a}$ ; (B) $\dfrac{aD}{\lambda}$ ; (C) $\dfrac{ax}{D}$.
""", r"""
**1. Réponse C.** $K_a = \dfrac{[H_3O^+][NH_3]}{[NH_4^+]}$ : les concentrations des produits au numérateur, celles des réactifs au dénominateur, et l'eau (le solvant) n'y figure pas.

**2. Réponse B.** $CH_3-CH=CH-CH_3 + H_2O \longrightarrow CH_3-CH(OH)-CH_2-CH_3$. La molécule est symétrique : le groupe $OH$ se fixe sur l'un ou l'autre carbone de la double liaison et donne le même alcool, le butan-2-ol, qui est secondaire.

**3. Réponse C.** Une particule $\alpha$ est un noyau d'hélium ${}^4_2He$.

**4. Réponse A.** $i = \dfrac{\lambda D}{a}$. La réponse C est la différence de marche $\delta = \dfrac{ax}{D}$, et la réponse B n'est pas homogène à une longueur.
""", [ORG, NUC, OPT], chapitre=AB,
     note="QCM numéroté exercice 1 dans la base, comme pour C 2023 session complémentaire. "
          "Réponses identiques à la proposition de corrigé jointe au PDF du sujet (C, B, C, A).")

_add("bac-c-2023-sn-pc-ex2", r"""
**Exercice 1 (3 points)**

On étudie l'oxydation des ions iodure $I^-$ par les ions peroxodisulfate $S_2O_8^{2-}$. Les couples mis en jeu sont $S_2O_8^{2-}/SO_4^{2-}$ et $I_2/I^-$.

**1.** Écrire l'équation-bilan de la réaction. (0,25 pt)

**2.** À la date $t = 0$, on prépare un mélange de volume $V = 40\ \text{mL}$ en versant un volume $V_1$ d'une solution de peroxodisulfate d'ammonium $(NH_4)_2S_2O_8$ de concentration $C_1$ dans un volume $V_2 = V_1$ d'une solution d'iodure de potassium $KI$ de concentration $C_2 = 3C_1$, avec quelques gouttes d'empois d'amidon.

**2.1.** Exprimer les concentrations initiales $[S_2O_8^{2-}]_0$ et $[I^-]_0$ dans le mélange en fonction de $C_1$, puis préciser le réactif limitant. (0,75 pt)

**2.2.** Dresser le tableau d'avancement volumique de la réaction. (0,25 pt)

**3.** À différentes dates, on prélève un volume $V_0$ du mélange, qu'on verse dans de l'eau glacée, et on dose le diiode formé par une solution de thiosulfate de sodium $Na_2S_2O_3$. On obtient la courbe $y = f(t)$, où $y$ est l'avancement volumique en $\text{mmol/L}$.

*D'après la figure :* $y$ croît depuis l'origine et tend vers un palier $y_f = 20\ \text{mmol/L}$ ; la tangente à la courbe à la date $t = 20\ \text{min}$ passe par les points $(0\ ;\ 5\ \text{mmol/L})$ et $(40\ \text{min}\ ;\ 20\ \text{mmol/L})$.

**3.1.** Comment reconnaît-on l'équivalence lors de chaque dosage ? (0,25 pt)

**3.2.** Déterminer graphiquement $[S_2O_8^{2-}]_0$. En déduire $C_1$ et $C_2$. (0,75 pt)

**3.3.** Définir la vitesse volumique de la réaction. Calculer sa valeur à $t = 20\ \text{min}$, puis en déduire la vitesse instantanée de la réaction et la vitesse de disparition des ions $I^-$ à cette date. (0,75 pt)
""", r"""
**1.** Demi-équations :
$$S_2O_8^{2-} + 2e^- \longrightarrow 2SO_4^{2-} \qquad 2I^- \longrightarrow I_2 + 2e^-$$
Équation-bilan :
$$S_2O_8^{2-} + 2I^- \longrightarrow 2SO_4^{2-} + I_2.$$

**2.1.** Le volume total est $V = V_1 + V_2 = 2V_1$ (soit $V_1 = V_2 = 20\ \text{mL}$) :
$$[S_2O_8^{2-}]_0 = \dfrac{C_1V_1}{2V_1} = \dfrac{C_1}{2} \qquad [I^-]_0 = \dfrac{C_2V_2}{2V_1} = \dfrac{3C_1}{2}.$$
On compare les rapports aux coefficients : $\dfrac{[S_2O_8^{2-}]_0}{1} = \dfrac{C_1}{2}$ et $\dfrac{[I^-]_0}{2} = \dfrac{3C_1}{4}$. Comme $\dfrac{C_1}{2} < \dfrac{3C_1}{4}$, le réactif limitant est $S_2O_8^{2-}$.

**2.2.** Tableau d'avancement volumique (concentrations) :

| | $S_2O_8^{2-}$ | $2I^-$ | $2SO_4^{2-}$ | $I_2$ |
|---|---|---|---|---|
| état initial ($y = 0$) | $\dfrac{C_1}{2}$ | $\dfrac{3C_1}{2}$ | 0 | 0 |
| date $t$ ($y$) | $\dfrac{C_1}{2} - y$ | $\dfrac{3C_1}{2} - 2y$ | $2y$ | $y$ |
| état final ($y_f$) | $\dfrac{C_1}{2} - y_f$ | $\dfrac{3C_1}{2} - 2y_f$ | $2y_f$ | $y_f$ |

**3.1.** Le diiode colore l'empois d'amidon en bleu. Le thiosulfate le réduit ($I_2 + 2S_2O_3^{2-} \longrightarrow 2I^- + S_4O_6^{2-}$) : l'équivalence est atteinte quand la teinte bleue disparaît.

**3.2.** La réaction est totale et $S_2O_8^{2-}$ est limitant : en fin de réaction $\dfrac{C_1}{2} - y_f = 0$, donc
$$[S_2O_8^{2-}]_0 = y_f = 20\ \text{mmol/L} = 2 \cdot 10^{-2}\ \text{mol/L}.$$
$$C_1 = 2[S_2O_8^{2-}]_0 = 4 \cdot 10^{-2}\ \text{mol/L} \qquad C_2 = 3C_1 = 1{,}2 \cdot 10^{-1}\ \text{mol/L}.$$

**3.3.** La vitesse volumique est la dérivée de l'avancement volumique par rapport au temps : $v_v = \dfrac{dy}{dt}$. À une date donnée, c'est le coefficient directeur de la tangente à la courbe $y = f(t)$.

À $t = 20\ \text{min}$ :
$$v_v = \dfrac{20 - 5}{40 - 0} = 0{,}375\ \text{mmol/L/min} = 3{,}75 \cdot 10^{-4}\ \text{mol/L/min}.$$
Vitesse instantanée de la réaction (en quantité de matière, $V = 40\ \text{mL}$) :
$$v = v_v \times V = 3{,}75 \cdot 10^{-4} \times 40 \cdot 10^{-3} = 1{,}5 \cdot 10^{-5}\ \text{mol/min}.$$
D'après l'équation, deux ions $I^-$ disparaissent par réaction : $v(I^-) = 2v = 3 \cdot 10^{-5}\ \text{mol/min}$ (soit, en volumique, $2v_v = 7{,}5 \cdot 10^{-4}\ \text{mol/L/min}$).
""", [], chapitre=CIN,
     note="Valeurs identiques à la proposition de corrigé jointe au PDF du sujet. Le volume d'empois "
          "d'amidon est négligé (V = V1 + V2). La vitesse en mol/min suppose que la question attend la "
          "vitesse de la réaction dans tout le mélange ; la valeur volumique est donnée aussi.")

_add("bac-c-2023-sn-pc-ex3", r"""
**Exercice 2 (2 points)**

Une solution commerciale $S_0$ d'acide méthanoïque $HCOOH$ a une masse volumique $\rho = 1{,}22\ \text{g/cm}^3$ et contient $98\ \%$ en masse d'acide pur.

**1.** Calculer la concentration molaire théorique $C_0$ de $S_0$. (0,25 pt)

**2.** À partir d'un volume $V_0 = 5\ \text{mL}$ de $S_0$, on prépare un volume $V$ d'une solution $S$ de concentration $C = \dfrac{C_0}{100}$.

**2.1.** Préciser le matériel utilisé et le mode opératoire. (0,75 pt)

**2.2.** On dose un volume $V_a = 10\ \text{mL}$ de $S$ par une solution d'hydroxyde de sodium de concentration $C_B = 10^{-1}\ \text{mol/L}$ en présence de phénolphtaléine. Le virage se produit pour $V_B = 25{,}4\ \text{mL}$.

**2.2.1.** Écrire l'équation de la réaction du dosage. (0,25 pt)

**2.2.2.** Calculer $C$, en déduire la valeur réelle de $C_0$ et la comparer à la valeur théorique. (0,75 pt)

On donne : $M(HCOOH) = 46\ \text{g/mol}$.
""", r"""
**1.** Un litre de $S_0$ a une masse $1220\ \text{g}$ ($\rho = 1{,}22\ \text{g/cm}^3 = 1220\ \text{g/L}$), dont $98\ \%$ d'acide :
$$C_0 = \dfrac{\rho \times \dfrac{98}{100}}{M} = \dfrac{1220 \times 0{,}98}{46} = \dfrac{1195{,}6}{46} \approx 26\ \text{mol/L}.$$

**2.1.** On dilue 100 fois, donc $V = 100\,V_0 = 500\ \text{mL}$.
- Matériel : une pipette jaugée de $5\ \text{mL}$ (avec une poire), une fiole jaugée de $500\ \text{mL}$, de l'eau distillée.
- Mode opératoire : on prélève $5\ \text{mL}$ de $S_0$ à la pipette jaugée et on les verse dans la fiole jaugée, qui contient déjà un peu d'eau distillée ; on complète avec de l'eau distillée jusqu'au trait de jauge, puis on bouche et on agite pour homogénéiser.

**2.2.1.** $HCOOH + OH^- \longrightarrow HCOO^- + H_2O$.

**2.2.2.** À l'équivalence, $C\,V_a = C_B\,V_B$ :
$$C = \dfrac{C_B V_B}{V_a} = \dfrac{0{,}1 \times 25{,}4}{10} = 0{,}254\ \text{mol/L}.$$
D'où la concentration réelle de $S_0$ : $C_0 = 100\,C = 25{,}4\ \text{mol/L}$.

Elle est un peu inférieure à la valeur théorique ($25{,}4 < 26\ \text{mol/L}$, écart d'environ $2\ \%$) : la solution commerciale est légèrement moins concentrée que ne l'indique l'étiquette.
""", [], chapitre=AB,
     note="Valeurs identiques à la proposition de corrigé jointe au PDF du sujet (C0 = 26 mol/L, "
          "V = 500 mL, C = 25,4·10⁻² mol/L, C0 réelle = 25,4 mol/L). Une explication possible de l'écart "
          "(pureté ou dégradation de la solution) n'est pas demandée par le sujet.")

_add("bac-c-2023-sn-pc-ex4", r"""
**Exercice 3 (3,5 points)**

Les parties 1 et 2 sont indépendantes.

**1.** Deux plaques verticales $P$ et $P'$ (grilles), distantes de $d = 4\ \text{cm}$, créent entre elles un champ électrique uniforme $\vec{E}$ horizontal, dirigé de $P'$ vers $P$. Une particule de charge $q = -1{,}6 \cdot 10^{-19}\ \text{C}$ et de masse $m = 9{,}1 \cdot 10^{-31}\ \text{kg}$ traverse la plaque $P$ au point $O$ à la date $t = 0$, avec une vitesse $\vec{V}_0$ qui fait l'angle $\alpha$ avec l'axe vertical $Oy$.

*D'après la figure :* l'axe $Ox$ est horizontal, perpendiculaire aux plaques et orienté de $P$ vers $P'$ ; l'axe $Oy$ est vertical, le long de la plaque $P$ ; $\vec{V}_0$ est dirigé entre $Ox$ et $Oy$.

**1.1.** Représenter la force électrique $\vec{F}$ qui s'exerce sur la particule. (0,25 pt)

**1.2.** Quelle condition doit vérifier $E$ pour que le poids $P$ de la particule soit négligeable devant $F$, c'est-à-dire $P < \dfrac{F}{100}$ ? (0,25 pt)

**1.3.** On prend $E = 2 \cdot 10^4\ \text{V/m}$, $V_0 = 10^7\ \text{m/s}$ et $\alpha = 45°$.

**1.3.1.** Établir l'équation de la trajectoire de la particule entre les plaques. (0,75 pt)

**1.3.2.** Exprimer la composante $V_x$ de la vitesse en fonction de l'abscisse $x$. (0,5 pt)

**1.3.3.** Calculer la vitesse $V$ de la particule quand elle atteint $P'$ et l'angle $\beta$ que fait alors son vecteur vitesse avec la verticale. (0,5 pt)

**2.** On éclaire la photocathode d'une cellule photoélectrique, dont le travail d'extraction est $W_0 = 2{,}26\ \text{eV}$, par une radiation de longueur d'onde $\lambda = 0{,}4\ \mu\text{m}$.

**2.1.** Calculer la longueur d'onde seuil $\lambda_0$ de la photocathode. (0,25 pt)

**2.2.** Y a-t-il effet photoélectrique ? Justifier. (0,5 pt)

**2.3.** Calculer le potentiel d'arrêt $U_0$. (0,5 pt)

On donne : $h = 6{,}62 \cdot 10^{-34}\ \text{J.s}$ ; $c = 3 \cdot 10^8\ \text{m/s}$ ; $1\ \text{eV} = 1{,}6 \cdot 10^{-19}\ \text{J}$.
""", r"""
**1.1.** $\vec{F} = q\vec{E}$ avec $q < 0$ : $\vec{F}$ est opposée à $\vec{E}$. Elle est horizontale, dirigée de $P$ vers $P'$ (sens de $Ox$).

**1.2.** $P < \dfrac{F}{100} \iff mg < \dfrac{|q|E}{100} \iff E > \dfrac{100\,mg}{|q|}$. Avec $g \approx 10\ \text{m/s}^2$ :
$$E > \dfrac{100 \times 9{,}1 \cdot 10^{-31} \times 10}{1{,}6 \cdot 10^{-19}} \approx 5{,}7 \cdot 10^{-9}\ \text{V/m}.$$
Cette condition est largement remplie dans la suite ($E = 2 \cdot 10^4\ \text{V/m}$) : on néglige le poids.

**1.3.1.** Système : la particule, dans un référentiel terrestre supposé galiléen. Seule $\vec{F}$ compte : $\vec{a} = \dfrac{q\vec{E}}{m}$, soit $a_x = \dfrac{|q|E}{m}$ et $a_y = 0$.

Conditions initiales : $x_0 = 0$, $y_0 = 0$ ; $V_{0x} = V_0\sin\alpha$, $V_{0y} = V_0\cos\alpha$ ($\alpha$ est mesuré par rapport à $Oy$).
$$V_x = \dfrac{|q|E}{m}t + V_0\sin\alpha \qquad V_y = V_0\cos\alpha$$
$$x = \dfrac{|q|E}{2m}t^2 + (V_0\sin\alpha)\,t \qquad y = (V_0\cos\alpha)\,t$$
On élimine $t = \dfrac{y}{V_0\cos\alpha}$ :
$$x = \dfrac{|q|E}{2mV_0^2\cos^2\alpha}\,y^2 + y\tan\alpha.$$
Application numérique ($\alpha = 45°$, $\tan\alpha = 1$, $\cos^2\alpha = \dfrac{1}{2}$) :
$$\dfrac{|q|E}{2mV_0^2\cos^2\alpha} = \dfrac{1{,}6 \cdot 10^{-19} \times 2 \cdot 10^4}{2 \times 9{,}1 \cdot 10^{-31} \times 10^{14} \times 0{,}5} \approx 35{,}2\ \text{m}^{-1},$$
d'où $x \approx 35{,}2\,y^2 + y$ (en mètres) : la trajectoire est un arc de parabole.

**1.3.2.** Théorème de l'énergie cinétique entre $O$ et un point d'abscisse $x$ : seule $\vec{F}$ travaille, $W(\vec{F}) = |q|E\,x$. La composante $V_y$ ne change pas, donc
$$\dfrac{1}{2}mV_x^2 - \dfrac{1}{2}m(V_0\sin\alpha)^2 = |q|E\,x \iff V_x = \sqrt{V_0^2\sin^2\alpha + \dfrac{2|q|E}{m}x}.$$
(On obtient la même expression en éliminant $t$ entre $V_x(t)$ et $x(t)$.)

**1.3.3.** En $P'$, $x = d$ :
$$V = \sqrt{V_0^2 + \dfrac{2|q|Ed}{m}} = \sqrt{10^{14} + \dfrac{2 \times 1{,}6 \cdot 10^{-19} \times 2 \cdot 10^4 \times 0{,}04}{9{,}1 \cdot 10^{-31}}} \approx 1{,}95 \cdot 10^7\ \text{m/s}.$$
La composante verticale est restée $V_y = V_0\cos\alpha \approx 7{,}07 \cdot 10^6\ \text{m/s}$ :
$$\cos\beta = \dfrac{V_0\cos\alpha}{V} \approx 0{,}362 \qquad \beta \approx 68{,}8°.$$

**2.1.** $W_0 = \dfrac{hc}{\lambda_0}$, donc
$$\lambda_0 = \dfrac{hc}{W_0} = \dfrac{6{,}62 \cdot 10^{-34} \times 3 \cdot 10^8}{2{,}26 \times 1{,}6 \cdot 10^{-19}} \approx 5{,}49 \cdot 10^{-7}\ \text{m} \approx 0{,}55\ \mu\text{m}.$$

**2.2.** $\lambda = 0{,}4\ \mu\text{m} < \lambda_0 \approx 0{,}55\ \mu\text{m}$ : l'énergie d'un photon, $\dfrac{hc}{\lambda}$, est supérieure au travail d'extraction. Il y a effet photoélectrique.

**2.3.** Énergie d'un photon :
$$\dfrac{hc}{\lambda} = \dfrac{6{,}62 \cdot 10^{-34} \times 3 \cdot 10^8}{0{,}4 \cdot 10^{-6}} \approx 4{,}97 \cdot 10^{-19}\ \text{J}, \text{ soit } \dfrac{4{,}965 \cdot 10^{-19}}{1{,}6 \cdot 10^{-19}} \approx 3{,}10\ \text{eV}.$$
Énergie cinétique maximale des électrons émis : $E_{C\,max} = 3{,}10 - 2{,}26 = 0{,}84\ \text{eV}$.

Le potentiel d'arrêt annule le courant : $e|U_0| = E_{C\,max}$, donc $|U_0| \approx 0{,}84\ \text{V}$, soit $U_0 = U_{AC} \approx -0{,}84\ \text{V}$ (l'anode est au-dessous de la cathode).
""", [PHOTO], chapitre=MCU,
     note="Partie 1 jusqu'à 1.3.2 comparée à la proposition de corrigé jointe au PDF du sujet ; "
          "1.3.3 et la partie 2 n'y figurent pas. Cette proposition écrit la trajectoire avec sin²α et "
          "cotan α tout en prenant V0y = V0 cos α : c'est incohérent en général, sans effet ici car "
          "α = 45°. g ≈ 10 m/s² est une hypothèse (non donné dans la partie lue du sujet).")

_add("bac-c-2023-sn-pc-ex5", r"""
**Exercice 4 (4 points)**

Les parties 1 et 2 sont indépendantes.

**1.** Une bobine longue comporte $N = 1000$ spires de section $S = 20\ \text{cm}^2$ ; sa longueur est $l = 50\ \text{cm}$. On prend $\mu_0 = 4\pi \cdot 10^{-7}\ \text{SI}$.

**1.1.** La bobine est parcourue par un courant continu d'intensité $I = 0{,}8\ \text{A}$. Exprimer le flux propre $\Phi$ à travers la bobine et en déduire l'expression et la valeur de son inductance $L$. (0,75 pt)

**1.2.** La bobine est maintenant parcourue par un courant variable $i(t)$.

*D'après la figure :* entre $t = 0$ et $t = 15\ \text{s}$, $i$ varie par segments de droite : il vaut $4\ \text{A}$ à $t = 0$, décroît jusqu'à $-2\ \text{A}$ à $t = 6\ \text{s}$, remonte jusqu'à $4\ \text{A}$ à $t = 9\ \text{s}$, puis redescend jusqu'à $-2\ \text{A}$ à $t = 15\ \text{s}$.

**1.2.1.** Quel phénomène se produit dans la bobine ? Justifier. (0,25 pt)

**1.2.2.** Calculer la force électromotrice d'auto-induction $e$ sur chacun des intervalles $[0\ ;\ 6\ \text{s}]$, $[6\ ;\ 9\ \text{s}]$ et $[9\ ;\ 15\ \text{s}]$. (1,25 pt)

**1.2.3.** Représenter $e$ en fonction du temps. (0,5 pt)

**2.** L'extrémité $O$ d'une corde verticale est reliée à un vibreur de fréquence $N = 100\ \text{Hz}$ ; l'autre extrémité porte un solide immergé dans l'eau, qui empêche toute réflexion. L'amplitude est $a = 2\ \text{mm}$ et la célérité $C = 40\ \text{m/s}$. À $t = 0$, $O$ passe par sa position d'équilibre dans le sens positif.

**2.1.** Écrire l'équation horaire du mouvement de $O$. (0,25 pt)

**2.2.** Écrire l'équation horaire du mouvement d'un point $M$ situé à $x_M = 30\ \text{cm}$ de $O$, puis calculer sa vitesse maximale. (0,5 pt)

**2.3.** Comparer les mouvements de $M$ et d'un point $N$ situé à $x_N = 50\ \text{cm}$ de $O$. (0,5 pt)
""", r"""
**1.1.** Le champ à l'intérieur de la bobine longue est $B = \mu_0\dfrac{N}{l}I$, et chacune des $N$ spires est traversée par $BS$ :
$$\Phi = N B S = \dfrac{\mu_0N^2S}{l}\,I = L\,I \qquad \text{avec} \qquad L = \dfrac{\mu_0N^2S}{l}.$$
$$L = \dfrac{4\pi \cdot 10^{-7} \times 1000^2 \times 20 \cdot 10^{-4}}{0{,}5} \approx 5{,}03 \cdot 10^{-3}\ \text{H} \approx 5 \cdot 10^{-3}\ \text{H}.$$
Pour $I = 0{,}8\ \text{A}$ : $\Phi = L I \approx 4{,}0 \cdot 10^{-3}\ \text{Wb}$.

**1.2.1.** Le courant varie, donc le flux propre $\Phi = L i$ varie : il apparaît dans la bobine une force électromotrice d'auto-induction. C'est le phénomène d'auto-induction.

**1.2.2.** $e = -L\dfrac{di}{dt}$, et $\dfrac{di}{dt}$ est constant sur chaque segment (on prend $L \approx 5 \cdot 10^{-3}\ \text{H}$) :
- sur $[0\ ;\ 6\ \text{s}]$ : $\dfrac{di}{dt} = \dfrac{-2 - 4}{6} = -1\ \text{A/s}$, donc $e_1 = 5 \cdot 10^{-3}\ \text{V}$ ;
- sur $[6\ ;\ 9\ \text{s}]$ : $\dfrac{di}{dt} = \dfrac{4 + 2}{3} = 2\ \text{A/s}$, donc $e_2 = -10^{-2}\ \text{V}$ ;
- sur $[9\ ;\ 15\ \text{s}]$ : $\dfrac{di}{dt} = \dfrac{-2 - 4}{6} = -1\ \text{A/s}$, donc $e_3 = 5 \cdot 10^{-3}\ \text{V}$.

(Expressions du courant : $i_1 = -t + 4$, $i_2 = 2t - 14$, $i_3 = -t + 13$, en ampères, $t$ en secondes.)

**1.2.3.** $e(t)$ est une fonction en créneaux : palier à $+5\ \text{mV}$ de $0$ à $6\ \text{s}$, palier à $-10\ \text{mV}$ de $6$ à $9\ \text{s}$, palier à $+5\ \text{mV}$ de $9$ à $15\ \text{s}$.

**2.1.** $\omega = 2\pi N = 200\pi\ \text{rad/s}$. On écrit $y_O = a\cos(\omega t + \varphi)$. À $t = 0$, $y_O = 0$ et la vitesse est positive : $\cos\varphi = 0$ et $\sin\varphi < 0$, donc $\varphi = -\dfrac{\pi}{2}$.
$$y_O(t) = 2 \cdot 10^{-3}\cos\left(200\pi t - \dfrac{\pi}{2}\right)\ \text{(m)}.$$

**2.2.** $\lambda = \dfrac{C}{N} = \dfrac{40}{100} = 0{,}4\ \text{m}$. $M$ reproduit le mouvement de $O$ avec le retard $\theta = \dfrac{x_M}{C} = \dfrac{0{,}3}{40} = 7{,}5 \cdot 10^{-3}\ \text{s}$ ; le déphasage est $\dfrac{2\pi x_M}{\lambda} = \dfrac{3\pi}{2}$.

Pour $t \geq 7{,}5\ \text{ms}$ :
$$y_M(t) = 2 \cdot 10^{-3}\cos\left(200\pi t - \dfrac{\pi}{2} - \dfrac{3\pi}{2}\right) = 2 \cdot 10^{-3}\cos(200\pi t)\ \text{(m)},$$
et $y_M = 0$ avant.

Vitesse maximale : $V_{max} = a\omega = 2 \cdot 10^{-3} \times 200\pi = 0{,}4\pi \approx 1{,}26\ \text{m/s}$.

**2.3.** $x_N - x_M = 0{,}2\ \text{m} = \dfrac{\lambda}{2}$ : $M$ et $N$ vibrent en opposition de phase (quand $M$ est en haut, $N$ est en bas).
""", [OND], chapitre=IND,
     note="La proposition de corrigé jointe au PDF du sujet ne traite pas cet exercice. Lecture de la "
          "figure de 1.2 : une graduation horizontale vaut 3 s et une graduation verticale principale 2 A ; "
          "l'énoncé de 2.3 est retranscrit comme comparaison des mouvements de M et N.")

_add("bac-c-2023-sn-pc-ex6", r"""
**Exercice 5 (3,5 points)**

Le circuit comprend un générateur idéal de tension $E$, un conducteur ohmique de résistance $R$ réglable, un condensateur de capacité $C$, une bobine d'inductance $L$ et de résistance négligeable, et un interrupteur $K$ à deux positions.

**1.** À $t = 0$, on bascule $K$ en position (1) : le condensateur, initialement déchargé, se charge à travers $R$. On enregistre $u_C(t)$ pour $R_1 = 10\ \Omega$ (courbe 1) et pour une valeur inconnue $R_2$ (courbe 2).

*D'après la figure 2 :* les deux courbes partent de $0$ et tendent vers le même palier $u_C = 3\ \text{V}$ ; la tangente à l'origine coupe ce palier à $t \approx 1\ \text{ms}$ pour la courbe 1 et à $t \approx 3\ \text{ms}$ pour la courbe 2.

**1.1.** Comment brancher l'oscilloscope pour visualiser $u_C$ ? (0,25 pt)

**1.2.** Établir l'équation différentielle vérifiée par $u_C$. (0,5 pt)

**1.3.** La solution s'écrit $u_C = A\left(1 - e^{-\frac{t}{\tau}}\right)$. Exprimer les constantes $A$ et $\tau$. (0,5 pt)

**1.4.** Déterminer $E$, $C$ et $R_2$. Quelle est l'influence de $R$ sur la charge ? (1,25 pt)

**2.** Le condensateur de capacité $C = 100\ \mu\text{F}$ étant chargé, on bascule $K$ en position (2) : il se décharge dans la bobine.

*D'après la figure 3 :* la charge $q(t)$ est sinusoïdale, d'amplitude $Q_m = 3 \cdot 10^{-4}\ \text{C}$ et de période $T_0 = 20\ \text{ms}$ ; $q = Q_m$ à $t = 0$.

**2.1.** Établir l'équation différentielle vérifiée par $q$. (0,25 pt)

**2.2.** En déduire l'expression de la période propre $T_0$. (0,5 pt)

**2.3.** Calculer l'inductance $L$. (0,25 pt)
""", r"""
**1.1.** On branche la voie de l'oscilloscope aux bornes du condensateur, la masse étant reliée à l'armature reliée au générateur (borne négative), de façon à mesurer $u_C$.

**1.2.** Loi d'additivité des tensions : $u_R + u_C = E$, avec $u_R = Ri$ et $i = \dfrac{dq}{dt} = C\dfrac{du_C}{dt}$ :
$$RC\dfrac{du_C}{dt} + u_C = E.$$

**1.3.** Avec $u_C = A\left(1 - e^{-\frac{t}{\tau}}\right)$, $\dfrac{du_C}{dt} = \dfrac{A}{\tau}e^{-\frac{t}{\tau}}$. En reportant :
$$A e^{-\frac{t}{\tau}}\left(\dfrac{RC}{\tau} - 1\right) + A - E = 0 \quad \text{pour tout } t,$$
donc $A = E$ et $\tau = RC$.

**1.4.**
- Quand $t$ devient grand, $u_C$ tend vers $A = E$ : d'après le palier, $E = 3\ \text{V}$.
- Courbe 1 : $\tau_1 = R_1C \approx 1\ \text{ms}$, donc $C = \dfrac{\tau_1}{R_1} = \dfrac{10^{-3}}{10} = 10^{-4}\ \text{F} = 100\ \mu\text{F}$.
- Courbe 2 : $\tau_2 = R_2C \approx 3\ \text{ms}$, donc $R_2 = \dfrac{\tau_2}{C} = \dfrac{3 \cdot 10^{-3}}{10^{-4}} = 30\ \Omega$.

Plus $R$ est grande, plus $\tau$ est grande : la charge est plus lente (la valeur finale $E$ ne change pas).

**2.1.** Le circuit $LC$ ne contient pas de résistance. $u_C + u_L = 0$ avec $u_C = \dfrac{q}{C}$ et $u_L = L\dfrac{di}{dt} = L\dfrac{d^2q}{dt^2}$ :
$$\dfrac{d^2q}{dt^2} + \dfrac{1}{LC}\,q = 0.$$

**2.2.** $q = Q_m\cos(\omega_0 t + \varphi)$ est solution si $-\omega_0^2 + \dfrac{1}{LC} = 0$, soit $\omega_0 = \dfrac{1}{\sqrt{LC}}$. La période propre est
$$T_0 = \dfrac{2\pi}{\omega_0} = 2\pi\sqrt{LC}.$$
(Comme $q = Q_m$ à $t = 0$, $\varphi = 0$. On vérifie que $Q_m = CE = 10^{-4} \times 3 = 3 \cdot 10^{-4}\ \text{C}$, en accord avec la figure.)

**2.3.**
$$L = \dfrac{T_0^2}{4\pi^2C} = \dfrac{(20 \cdot 10^{-3})^2}{4\pi^2 \times 10^{-4}} \approx 0{,}101\ \text{H} \approx 0{,}1\ \text{H}.$$
""", [OSC], chapitre=RLC,
     note="Valeurs identiques à la proposition de corrigé jointe au PDF du sujet (E = 3 V, "
          "C = 10⁻⁴ F, R2 = 30 Ω, L ≈ 0,1 H).")

# ═══════════════════════════════ D 2026 — session normale ══════════════════════

_add("bac-d-2026-sn-pc-ex1", r"""
**QCM (2,5 points)**

Choisir la ou les réponse(s) exacte(s).

**1.** Le mouvement d'une charge $q$ qui rentre dans un champ magnétique $\vec{B}$ avec une vitesse $\vec{V}$ parallèle à $\vec{B}$ est toujours : (A) circulaire uniforme ; (B) rectiligne uniforme ; (C) sinusoïdal.

**2.** Le travail d'extraction caractéristique du métal de la cathode d'une cellule photoémissive est : (A) $W_0 = h\nu_0$ ; (B) $W_0 = h\nu - E_{C\,max}$ ; (C) $W_0 = \dfrac{h}{\nu_0}$.

**3.** L'estérification d'un alcool par un chlorure d'acyle est une réaction : (A) rapide ; (B) limitée ; (C) totale.

**4.** La dilution d'un acide faible augmente : (A) le pH ; (B) la concentration ; (C) le coefficient d'ionisation.

**5.** La différence de marche $\delta$ est donnée par : (A) $\delta = \dfrac{ax}{D}$ ; (B) $\delta = (2k + 1)\lambda$ ; (C) $\delta = \dfrac{x\lambda}{i}$.
""", r"""
**1.** Réponse B. Si $\vec{V}$ est parallèle à $\vec{B}$, la force $q\vec{V} \wedge \vec{B}$ est nulle : le mouvement est rectiligne uniforme.

**2.** Réponses A et B. $W_0 = h\nu_0$ ($\nu_0$ fréquence seuil) et, d'après la relation d'Einstein $h\nu = W_0 + E_{C\,max}$, $W_0 = h\nu - E_{C\,max}$. La réponse C n'est pas homogène à une énergie.

**3.** Réponses A et C. Avec un chlorure d'acyle, l'estérification est rapide et totale.

**4.** Réponses A et C. En diluant, $[H_3O^+]$ diminue (le pH augmente) et l'acide se dissocie davantage (le coefficient d'ionisation augmente) ; la concentration diminue.

**5.** Réponses A et C. $\delta = \dfrac{ax}{D}$ et, comme $i = \dfrac{\lambda D}{a}$, $\dfrac{x\lambda}{i} = \dfrac{ax}{D}$. La relation B ne donne pas $\delta$ en général (une frange sombre correspond à $\delta = (2k + 1)\dfrac{\lambda}{2}$).
""", [ORG, AB, PHOTO, OPT], chapitre=MCU, note="QCM numéroté exercice 1 dans la base (comme pour les autres sujets D).")

_add("bac-d-2026-sn-pc-ex2", r"""
**Exercice 1 (4,25 points)**

On considère les composés A, B, C et D suivants :

(A) $CH_3-CH_2-CH(OH)-CH_3$ ; (B) $C_2H_5COOH$ ; (C) $CH_3-CH(CH_3)-CHO$ ; (D) $C_2H_5COOC_2H_5$.

**1.** Préciser la fonction et le nom de chacun de ces composés.

**2.** On fait l'oxydation ménagée du composé A par une solution de permanganate de potassium, on obtient un corps E.

**2.1.** Donner la formule semi-développée et le nom de E.

**2.2.** Écrire l'équation de la réaction d'oxydation de A. On donne : $MnO_4^-/Mn^{2+}$.

**3.** On mélange $0{,}6\ \text{mol}$ du composé B avec la même quantité d'un composé F pour donner D et de l'eau.

**3.1.** Préciser la formule semi-développée de F et son nom.

**3.2.** Écrire en utilisant les formules semi-développées l'équation de la réaction correspondante. Préciser ses caractéristiques.

**3.3.** Sachant que la différence entre la masse de D et celle de B présents dans le mélange à l'équilibre est $26\ \text{g}$, montrer à l'aide d'un tableau d'avancement que l'avancement final $x_f = 0{,}4\ \text{mol}$.

**3.4.** Déterminer la composition finale du mélange et calculer la constante d'équilibre $K$ de la réaction.

On donne les masses molaires : $C : 12\ \text{g/mol}$ ; $H : 1\ \text{g/mol}$ ; $O : 16\ \text{g/mol}$.
""", r"""
**1.**
- A : alcool (secondaire), butan-2-ol ;
- B : acide carboxylique, acide propanoïque ;
- C : aldéhyde, 2-méthylpropanal ;
- D : ester, propanoate d'éthyle.

**2.1.** A est un alcool secondaire : son oxydation ménagée donne une cétone. E : $CH_3-CO-CH_2-CH_3$, butanone.

**2.2.**
$$MnO_4^- + 8H^+ + 5e^- \longrightarrow Mn^{2+} + 4H_2O \quad (\times 2)$$
$$CH_3-CH(OH)-CH_2-CH_3 \longrightarrow CH_3-CO-CH_2-CH_3 + 2H^+ + 2e^- \quad (\times 5)$$
$$5\,CH_3-CH(OH)-CH_2-CH_3 + 2MnO_4^- + 6H^+ \longrightarrow 5\,CH_3-CO-CH_2-CH_3 + 2Mn^{2+} + 8H_2O.$$

**3.1.** D est le propanoate d'éthyle, ester de l'acide propanoïque et de l'éthanol. F : $CH_3-CH_2-OH$, éthanol.

**3.2.**
$$CH_3-CH_2-COOH + CH_3-CH_2-OH \rightleftharpoons CH_3-CH_2-COO-CH_2-CH_3 + H_2O.$$
C'est une estérification : réaction lente, limitée (équilibre) et athermique.

**3.3.** Tableau d'avancement (en mol) :

| | B | F | D | eau |
|---|---|---|---|---|
| état initial | 0,6 | 0,6 | 0 | 0 |
| à l'équilibre | $0{,}6 - x_f$ | $0{,}6 - x_f$ | $x_f$ | $x_f$ |

$M(D) = M(C_5H_{10}O_2) = 102\ \text{g/mol}$ et $M(B) = M(C_3H_6O_2) = 74\ \text{g/mol}$.
$$102\,x_f - 74(0{,}6 - x_f) = 26 \iff 176\,x_f = 26 + 44{,}4 = 70{,}4 \iff x_f = 0{,}4\ \text{mol}.$$

**3.4.** Composition finale : $n(B) = n(F) = 0{,}2\ \text{mol}$ ; $n(D) = n(\text{eau}) = 0{,}4\ \text{mol}$.
$$K = \dfrac{n(D)\,n(\text{eau})}{n(B)\,n(F)} = \dfrac{0{,}4 \times 0{,}4}{0{,}2 \times 0{,}2} = 4.$$
""", [], chapitre=ORG, note="Texte de l'énoncé repris du PDF du sujet. Exercice 2 dans la base (le QCM est l'exercice 1).")

_add("bac-d-2026-sn-pc-ex3", r"""
**Exercice 2 (3,75 points)**

On étudie la cinétique de la réaction lente et totale entre l'eau oxygénée et une solution d'iodure de potassium, en milieu acide, qui est modélisée par l'équation bilan suivante :
$$H_2O_2 + 2I^- + 2H_3O^+ \longrightarrow I_2 + 4H_2O$$
On mélange, à $t = 0$ et à une température de $25\ °\text{C}$, un volume $V_1 = 100\ \text{mL}$ d'une solution d'eau oxygénée $H_2O_2$ de concentration molaire $C_1 = 6 \cdot 10^{-2}\ \text{mol/L}$ avec un volume $V_2 = 400\ \text{mL}$ d'une solution d'iodure de potassium $KI$ de concentration molaire $C_2 = 4 \cdot 10^{-2}\ \text{mol/L}$ et quelques gouttes d'acide sulfurique très concentré.

**1.** Calculer les quantités de matière $n_0(H_2O_2)$ et $n_0(I^-)$ dans le mélange initial. En déduire le réactif limitant.

**2.** Pour déterminer la quantité de diiode formé à différents instants on prend à chaque fois le même volume du mélange réactionnel et on lui ajoute de l'eau glacée et quelques gouttes d'empois d'amidon puis on le dose à l'aide d'une solution de thiosulfate de sodium de concentration connue. L'analyse des résultats obtenus a permis de tracer la courbe $n(I_2) = f(t)$ représentant l'évolution de la quantité de matière du diiode formé au cours du temps.

D'après la figure (un carreau vaut $5\ \text{min}$ en abscisse et $2\ \text{mmol}$ en ordonnée) : la courbe tend vers $6\ \text{mmol}$ ; la tangente à la courbe à $t = 5\ \text{min}$ passe par les points ($0$ ; $2\ \text{mmol}$) et ($10\ \text{min}$ ; $6\ \text{mmol}$) ; $n(I_2) = 3\ \text{mmol}$ vers $t = 3\ \text{min}$ et $n(I_2) = 5\ \text{mmol}$ vers $t = 8\ \text{min}$.

**2.1.** Quelle est l'utilité de l'ajout de l'empois d'amidon et de l'eau glacée ? Citer le(s) facteur(s) cinétique(s) mis en évidence.

**2.2.** Définir et écrire l'expression de la vitesse volumique de la réaction en fonction de $n(I_2)$ et du volume $V_T$ du mélange.

**2.3.** Calculer cette vitesse à l'instant $t = 5\ \text{min}$.

**2.4.** Déduire la vitesse de disparition des ions iodure $I^-$ à $t = 5\ \text{min}$.

**3.** Définir et déterminer le temps de demi-réaction.

**4.** À quel instant $n(I^-) = \dfrac{6}{5}\,n(I_2)$ ?
""", r"""
**1.** $n_0(H_2O_2) = C_1V_1 = 6 \cdot 10^{-2} \times 0{,}1 = 6 \cdot 10^{-3}\ \text{mol}$ ; $n_0(I^-) = C_2V_2 = 4 \cdot 10^{-2} \times 0{,}4 = 1{,}6 \cdot 10^{-2}\ \text{mol}$.

$\dfrac{n_0(H_2O_2)}{1} = 6 \cdot 10^{-3} < \dfrac{n_0(I^-)}{2} = 8 \cdot 10^{-3}$ : le réactif limitant est $H_2O_2$ ($H_3O^+$ est en excès). Donc $n(I_2)_{max} = x_{max} = 6\ \text{mmol}$, ce que confirme l'asymptote.

**2.1.** L'eau glacée refroidit et dilue le prélèvement : la réaction y est pratiquement stoppée (trempe), ce qui permet de doser le diiode présent à l'instant du prélèvement. L'empois d'amidon colore en bleu le diiode et permet de repérer l'équivalence (disparition de la couleur). Facteurs cinétiques mis en évidence : la température et la concentration des réactifs.

**2.2.** La vitesse volumique est la vitesse de variation de l'avancement par unité de volume : $v = \dfrac{1}{V_T}\dfrac{dx}{dt} = \dfrac{1}{V_T}\dfrac{dn(I_2)}{dt}$ (car $n(I_2) = x$).

**2.3.** $V_T = V_1 + V_2 = 0{,}5\ \text{L}$. Pente de la tangente à $t = 5\ \text{min}$ : $\dfrac{6 - 2}{10 - 0} = 0{,}4\ \text{mmol/min}$.
$$v = \dfrac{0{,}4 \cdot 10^{-3}}{0{,}5} = 8 \cdot 10^{-4}\ \text{mol} \cdot \text{L}^{-1} \cdot \text{min}^{-1}.$$

**2.4.** Deux ions $I^-$ disparaissent par molécule de $I_2$ formée : $v(I^-) = 2v = 1{,}6 \cdot 10^{-3}\ \text{mol} \cdot \text{L}^{-1} \cdot \text{min}^{-1}$.

**3.** Le temps de demi-réaction $t_{1/2}$ est la durée au bout de laquelle l'avancement atteint la moitié de sa valeur finale : $n(I_2) = \dfrac{6}{2} = 3\ \text{mmol}$. D'après la courbe, $t_{1/2} \approx 3\ \text{min}$.

**4.** $n(I^-) = n_0(I^-) - 2x = 16 - 2x$ (en mmol) et $n(I_2) = x$.
$$16 - 2x = \dfrac{6}{5}x \iff \dfrac{16}{5}x = 16 \iff x = 5\ \text{mmol}.$$
D'après la courbe, $n(I_2) = 5\ \text{mmol}$ vers $t \approx 8\ \text{min}$.
""", [], chapitre=CIN, note="Texte de l'énoncé repris du PDF du sujet. Les valeurs de la courbe (tangente à 5 min, t½ ≈ 3 min, t ≈ 8 min pour 5 mmol) sont lues sur la figure vectorielle du sujet ; t½ et le dernier instant sont des lectures graphiques à environ 0,3 min près.")

_add("bac-d-2026-sn-pc-ex4", r"""
**Exercice 3 (4,25 points)**

On tend horizontalement une corde élastique de masse négligeable et de longueur $L = SE = 0{,}5\ \text{m}$. Son extrémité $S$ est liée à une lame vibrante alors que $E$ est relié à un support fixe à travers une pelote de coton (fig. 1). La lame impose au point $S$ des vibrations sinusoïdales verticales d'amplitude $a = 2\ \text{mm}$ et de fréquence $N$ ; l'équation horaire du mouvement de $S$ est $y_S(t) = a\cos(2\pi Nt + \pi/2)$.

La corde est alors le siège d'une onde progressive de célérité $c = 5\ \text{m/s}$. On suppose qu'il n'y a pas d'amortissement des ondes.

**1.1.** Quel est le rôle de la pelote de coton ?

**1.2.** Préciser si l'onde est longitudinale ou transversale. Justifier.

**2.** La courbe de la figure représente l'aspect de la corde à un instant $t_1$. D'après la figure (un carreau vaut $2{,}5\ \text{cm}$) : la longueur d'onde vaut $10\ \text{cm}$ et le front de l'onde est à $25\ \text{cm}$ de $S$.

**2.1.** Déterminer à partir de la courbe la longueur d'onde $\lambda$ et l'instant $t_1$.

**2.2.** Calculer la fréquence $N$ de la lame.

**3.** Montrer qu'à l'instant $t_2 = 0{,}06\ \text{s}$, l'onde n'a pas encore atteint l'extrémité $E$ de la corde.

**4.** Représenter le diagramme du mouvement d'un point $M_2$ de la corde situé à une distance $x_2 = 20\ \text{cm}$ de la source $S$.

**5.** On relie la lame précédente, de fréquence $N = 100\ \text{Hz}$ et d'amplitude $a = 3\ \text{mm}$, à une fourche ayant deux pointes qui trempent légèrement en deux points $S_1$ et $S_2$ de la surface d'un liquide au repos. Les deux pointes constituent 2 sources distantes de $d = 8\ \text{cm}$. La célérité des ondes dans le liquide est $V = 4\ \text{m/s}$.

**5.1.** Établir l'équation horaire du mouvement d'un point $M$ de la surface du liquide situé à la distance $d_1$ de $S_1$ et à la distance $d_2$ de $S_2$. On considère que $y_{S_1}(t) = a\cos(\omega t + \pi)$ et $y_{S_2}(t) = a\cos(\omega t + \pi/2)$.

**5.2.** En déduire l'expression de la différence de marche en fonction de $\lambda$ si $M$ appartient à une frange d'amplitude nulle. Déterminer sur le segment $[S_1S_2]$ le nombre de ces franges.
""", r"""
**1.1.** La pelote de coton absorbe l'onde arrivant en $E$ et empêche sa réflexion.

**1.2.** L'onde est transversale : la déformation (verticale) est perpendiculaire à la direction de propagation (horizontale).

**2.1.** D'après la courbe, $\lambda = 10\ \text{cm} = 0{,}1\ \text{m}$. Le front est à $x_f = 0{,}25\ \text{m}$ de $S$ :
$$t_1 = \dfrac{x_f}{c} = \dfrac{0{,}25}{5} = 0{,}05\ \text{s}.$$

**2.2.** $N = \dfrac{c}{\lambda} = \dfrac{5}{0{,}1} = 50\ \text{Hz}$.

**3.** À $t_2 = 0{,}06\ \text{s}$ l'onde a parcouru $c\,t_2 = 5 \times 0{,}06 = 0{,}3\ \text{m} < L = 0{,}5\ \text{m}$ : elle n'a pas encore atteint $E$ (elle l'atteindra à $t = \dfrac{0{,}5}{5} = 0{,}1\ \text{s}$).

**4.** $M_2$ reproduit le mouvement de $S$ avec le retard $\theta = \dfrac{x_2}{c} = \dfrac{0{,}2}{5} = 0{,}04\ \text{s}$ (deux périodes, $T = 0{,}02\ \text{s}$) :
- pour $0 \leq t < 0{,}04\ \text{s}$ : $y_{M_2} = 0$ ;
- pour $t \geq 0{,}04\ \text{s}$ : $y_{M_2} = 2 \cdot 10^{-3}\cos(100\pi(t - 0{,}04) + \pi/2) = 2 \cdot 10^{-3}\cos(100\pi t + \pi/2)$ (en m).

Le diagramme est donc une droite $y = 0$ jusqu'à $t = 0{,}04\ \text{s}$, puis une sinusoïde d'amplitude $2\ \text{mm}$ et de période $0{,}02\ \text{s}$ qui commence (comme $S$ d'après l'équation donnée) en partant de $0$ vers les $y$ négatifs.

**5.1.** $\lambda = \dfrac{V}{N} = \dfrac{4}{100} = 0{,}04\ \text{m}$. Les ondes issues de $S_1$ et $S_2$ arrivent en $M$ avec les retards $\dfrac{d_1}{V}$ et $\dfrac{d_2}{V}$ :
$$y_1 = a\cos\left(\omega t + \pi - \dfrac{2\pi d_1}{\lambda}\right) ; \qquad y_2 = a\cos\left(\omega t + \dfrac{\pi}{2} - \dfrac{2\pi d_2}{\lambda}\right).$$
Avec $\cos p + \cos q = 2\cos\dfrac{p - q}{2}\cos\dfrac{p + q}{2}$ :
$$y_M = 2a\cos\left(\dfrac{\pi}{4} + \dfrac{\pi(d_2 - d_1)}{\lambda}\right)\cos\left(\omega t + \dfrac{3\pi}{4} - \dfrac{\pi(d_1 + d_2)}{\lambda}\right),$$
avec $a = 3\ \text{mm}$, $\omega = 200\pi\ \text{rad/s}$ et $\lambda = 4\ \text{cm}$.

**5.2.** Amplitude nulle : $\dfrac{\pi}{4} + \dfrac{\pi\delta}{\lambda} = \dfrac{\pi}{2} + k\pi$ avec $\delta = d_2 - d_1$, soit
$$\delta = d_2 - d_1 = \left(k + \dfrac{1}{4}\right)\lambda, \quad k \in \mathbb{Z}.$$
Sur le segment $[S_1S_2]$ : $-d < \delta < d$, soit $-2\lambda < \left(k + \dfrac{1}{4}\right)\lambda < 2\lambda$, d'où $-2{,}25 < k < 1{,}75$ : $k \in \{-2 ; -1 ; 0 ; 1\}$. Il y a 4 franges d'amplitude nulle.
""", [OPT], chapitre=OND, note="Texte de l'énoncé repris du PDF du sujet. λ et la position du front sont lues sur la figure. INCOHÉRENCE DU SUJET : avec yS = a·cos(2πNt + π/2), S part vers le bas, alors que la forme de la corde dessinée près du front correspond à un départ vers le haut. Le corrigé suit l'équation de l'énoncé.")

_add("bac-d-2026-sn-pc-ex5", r"""
**Exercice 4 (5,25 points)**

**1.** L'une des extrémités d'un ressort à spires non jointives de raideur $K$ est fixée, l'autre extrémité est attachée à un solide $(S)$ ponctuel de masse $m = 250\ \text{g}$ pouvant glisser sans frottement sur un plan horizontal (fig. 1). Ce plan est pris comme plan de référence de l'énergie potentielle de pesanteur. On choisit comme origine des espaces la position $O$ du centre d'inertie du solide $(S)$ à l'équilibre. À l'instant $t = 0$, le solide $(S)$ est écarté de sa position d'équilibre d'une distance $x_0$ vers la droite et on lui communique une vitesse $\vec{V}_0$ dirigée dans le sens négatif.

**1.1.** Établir l'équation différentielle du mouvement et exprimer sa période propre en fonction de $K$ et $m$.

**1.2.** Donner les expressions de l'énergie cinétique $E_C$ et de l'énergie potentielle $E_P$ en fonction du temps. En déduire que le système est conservatif.

**1.3.** À l'aide d'un dispositif convenable on représente les diagrammes de l'évolution des énergies $E_C$ et $E_P$ en fonction du temps (fig. 2). D'après la figure : à $t = 0$, la courbe $C_1$ vaut $45\ \text{mJ}$ et décroît, la courbe $C_2$ vaut $80\ \text{mJ}$ ; une durée de $\dfrac{\pi}{5}\ \text{s}$ est indiquée sur l'axe des temps.

**1.3.1.** Montrer que la courbe $C_1$ représente l'évolution de l'énergie potentielle en fonction du temps.

**1.3.2.** En utilisant les données sur les diagrammes, montrer que la raideur $K = 25\ \text{N/m}$ et déterminer l'abscisse $x_0$, la vitesse $V_0$ et l'amplitude $x_m$.

**2.** On considère une tige conductrice $AB$ de masse $m = 34\ \text{g}$ et de résistance $R = 2\ \Omega$. Cette tige peut glisser sans frottement sur deux rails conducteurs parallèles et verticaux, séparés d'une distance $d = 10\ \text{cm}$ et de résistance négligeable. Les rails sont reliés à un générateur de f.é.m. $E = 12\ \text{V}$ et de résistance interne $r = 1\ \Omega$. L'ensemble est placé dans un champ magnétique uniforme de valeur $B = 0{,}4\ \text{T}$ toujours perpendiculaire au plan des rails (fig. 3). D'après la figure 3, la force électromagnétique sur la tige est dirigée vers le bas.

**2.1.** Calculer l'intensité du courant dans le circuit.

**2.2.** Déterminer les caractéristiques de la force électromagnétique $\vec{F}$ exercée sur la tige.

**2.3.** Pour réaliser l'équilibre de la tige on l'attache par son milieu à l'une des extrémités du ressort précédent dont l'autre extrémité est fixée au sol. Calculer la compression $\Delta l$ du ressort ($g = 10\ \text{m/s}^2$).

**2.4.** On enlève le ressort et on remplace le générateur par un fil conducteur de résistance négligeable ; $\vec{B}$ étant vertical. Les rails sont à présent disposés comme l'indique la fig. 4. On déplace la tige vers la gauche avec une vitesse constante $V = 6\ \text{m/s}$.

**2.4.1.** Montrer qu'une f.é.m. induite apparaît dans le circuit et calculer sa valeur.

**2.4.2.** Énoncer la loi de Lenz et calculer l'intensité du courant induit.
""", r"""
**1.1.** Forces : poids $\vec{P}$, réaction $\vec{R}$ (normale, sans frottement), tension $\vec{T} = -Kx\,\vec{i}$. Deuxième loi de Newton projetée sur l'axe $x'x$ : $-Kx = m\ddot{x}$, soit
$$\ddot{x} + \dfrac{K}{m}x = 0, \qquad \omega_0 = \sqrt{\dfrac{K}{m}}, \qquad T_0 = 2\pi\sqrt{\dfrac{m}{K}}.$$

**1.2.** Solution : $x = x_m\cos(\omega_0 t + \varphi)$, $v = -x_m\omega_0\sin(\omega_0 t + \varphi)$.
$$E_C = \dfrac{1}{2}mv^2 = \dfrac{1}{2}m\omega_0^2x_m^2\sin^2(\omega_0 t + \varphi) = \dfrac{1}{2}Kx_m^2\sin^2(\omega_0 t + \varphi) ; \qquad E_P = \dfrac{1}{2}Kx^2 = \dfrac{1}{2}Kx_m^2\cos^2(\omega_0 t + \varphi).$$
($E_{pp} = 0$ sur le plan de référence.) Donc $E = E_C + E_P = \dfrac{1}{2}Kx_m^2$ est constante : le système est conservatif.

**1.3.1.** À $t = 0$, le solide est en $x_0 > 0$ et se dirige vers $O$ ($V_0$ dans le sens négatif) : $|x|$ diminue, donc $E_P = \dfrac{1}{2}Kx^2$ diminue et $E_C$ augmente. La courbe $C_1$, qui décroît à partir de $t = 0$, représente $E_P$ (et $C_2$, qui part de $80\ \text{mJ}$, représente $E_C$).

**1.3.2.** La durée $\dfrac{\pi}{5}\ \text{s}$ indiquée sur la figure est la période propre $T_0$ de l'oscillateur (les énergies, elles, varient avec la période $\dfrac{T_0}{2}$) :
$$T_0 = 2\pi\sqrt{\dfrac{m}{K}} = \dfrac{\pi}{5} \iff K = m\left(\dfrac{2\pi}{T_0}\right)^2 = 0{,}25 \times 10^2 = 25\ \text{N/m}.$$
- $E_P(0) = \dfrac{1}{2}Kx_0^2 = 45 \cdot 10^{-3}\ \text{J}$, donc $x_0 = \sqrt{\dfrac{2 \times 0{,}045}{25}} = 0{,}06\ \text{m} = 6\ \text{cm}$ ;
- $E_C(0) = \dfrac{1}{2}mV_0^2 = 80 \cdot 10^{-3}\ \text{J}$, donc $V_0 = \sqrt{\dfrac{2 \times 0{,}08}{0{,}25}} = 0{,}8\ \text{m/s}$ (dirigée dans le sens négatif) ;
- $E = 45 + 80 = 125\ \text{mJ} = \dfrac{1}{2}Kx_m^2$, donc $x_m = \sqrt{\dfrac{2 \times 0{,}125}{25}} = 0{,}1\ \text{m} = 10\ \text{cm}$.

**2.1.** Loi de Pouillet : $I = \dfrac{E}{R + r} = \dfrac{12}{2 + 1} = 4\ \text{A}$.

**2.2.** Force de Laplace $\vec{F} = I\,\overrightarrow{AB} \wedge \vec{B}$ :
- point d'application : milieu de la tige ;
- direction : perpendiculaire à la tige, dans le plan des rails (verticale) ;
- sens : vers le bas (règle de la main droite, avec le sens du courant et de $\vec{B}$ de la figure 3) ;
- valeur : $F = I\,d\,B = 4 \times 0{,}1 \times 0{,}4 = 0{,}16\ \text{N}$.

**2.3.** La tige est en équilibre sous son poids ($P = mg = 0{,}034 \times 10 = 0{,}34\ \text{N}$, vers le bas), la force de Laplace ($0{,}16\ \text{N}$, vers le bas) et la tension du ressort comprimé (vers le haut) :
$$K\,\Delta l = mg + F \iff \Delta l = \dfrac{0{,}34 + 0{,}16}{25} = 0{,}02\ \text{m} = 2\ \text{cm}.$$

**2.4.1.** Quand la tige se déplace, la surface du circuit balayée par le champ varie, donc le flux $\Phi = B\,S$ varie : une f.é.m. induite apparaît. Pendant $dt$ la surface varie de $d\,V\,dt$ :
$$|e| = \left|\dfrac{d\Phi}{dt}\right| = B\,d\,V = 0{,}4 \times 0{,}1 \times 6 = 0{,}24\ \text{V}.$$

**2.4.2.** Loi de Lenz : le courant induit a un sens tel que, par ses effets, il s'oppose à la cause qui lui a donné naissance. Ici la force de Laplace due au courant induit s'oppose au déplacement de la tige (elle est dirigée vers la droite).

Le circuit a pour résistance celle de la tige : $i = \dfrac{e}{R} = \dfrac{0{,}24}{2} = 0{,}12\ \text{A}$.
""", [LAP, IND], chapitre=OSC, note="Texte de l'énoncé repris du PDF du sujet. g n'est pas donné par le sujet : g = 10 m/s². INCOHÉRENCE DU SUJET (fig. 2) : sur la figure telle qu'imprimée, la flèche « π/5 » semble couvrir quatre périodes des énergies (soit 2T0, ce qui donnerait K = 100 N/m) ; le corrigé suit l'énoncé (K = 25 N/m, T0 = π/5 s). Sens de la force de Laplace lu sur la figure 3.")

# ═══════════════════════════════ D 2026 — session complémentaire ══════════════

_add("bac-d-2026-sc-pc-ex1", r"""
**QCM (2,5 points)**

Choisir la ou les réponse(s) exacte(s).

**1.** Un amide monosubstitué est préparé à partir d'une amine : (A) primaire ; (B) secondaire ; (C) tertiaire.

**2.** Pour une monobase forte de concentration $C$, la valeur du pH a pour expression : (A) $pH = -\log C$ ; (B) $pH = 14 + \log C$ ; (C) $pH = 14 - \log C$.

**3.** Un projectile est lancé en $O$ depuis le sol horizontal avec une vitesse $\vec{v}_0$ de valeur $v_0 = 5\ \text{m/s}$, faisant un angle $\alpha = 60°$ avec l'horizontale. Il arrive au sommet $S$ de sa trajectoire avec la vitesse $\vec{V}_S$ : (A) horizontale ; (B) nulle ; (C) de valeur $V_S = 2{,}5\ \text{m/s}$.

**4.** La transition électronique permettant le passage de l'électron de l'atome d'hydrogène du niveau d'énergie $n = 5$ au niveau d'énergie $n = 3$ : (A) est due à une absorption de photon ; (B) est une émission de photon ; (C) donne une radiation appartenant à la série de Paschen.

**5.** Un satellite en orbite géostationnaire : (A) apparaît immobile pour un observateur terrestre ; (B) possède une altitude précise ; (C) a une orbite passant par l'axe polaire Nord-Sud.
""", r"""
**1.** Réponse A. Un amide monosubstitué $R-CO-NH-R'$ s'obtient à partir d'une amine primaire $R'-NH_2$.

**2.** Réponse B. $[OH^-] = C$, donc $[H_3O^+] = \dfrac{10^{-14}}{C}$ et $pH = 14 + \log C$.

**3.** Réponses A et C. Au sommet, la composante verticale de la vitesse est nulle et la composante horizontale se conserve : $V_S = v_0\cos\alpha = 5 \times 0{,}5 = 2{,}5\ \text{m/s}$, horizontale.

**4.** Réponses B et C. L'électron passe à un niveau d'énergie plus bas : il y a émission d'un photon. Les transitions aboutissant au niveau $n = 3$ forment la série de Paschen.

**5.** Réponses A et B. Le satellite géostationnaire tourne avec la même période et dans le même sens que la Terre, sur une orbite équatoriale d'altitude bien déterminée (environ $36\,000\ \text{km}$) ; son orbite ne passe pas par l'axe des pôles.
""", [CH, AB, GRAV], chapitre=ORG, note="Texte de l'énoncé repris du PDF du sujet. QCM numéroté exercice 1 dans la base.")

_add("bac-d-2026-sc-pc-ex2", r"""
**Exercice 1 (4 points)**

Pour déterminer la nature de deux acides $A_1H$ et $A_2H$ on prépare deux solutions $S_1$ et $S_2$ par dissolution dans l'eau de ces acides. La mesure des pH de $S_1$ et $S_2$ donne respectivement $pH_1 = 1$ et $pH_2 = 2{,}55$.

Le dosage pH-métrique d'un volume $V_a = 20\ \text{mL}$ de chacune des solutions $S_1$ et $S_2$ par une solution d'hydroxyde de sodium de concentration $C_B = 5 \cdot 10^{-2}\ \text{mol/L}$ a montré que les volumes versés pour atteindre l'équivalence sont respectivement $V_{E1} = 40\ \text{mL}$ et $V_{E2} = 20\ \text{mL}$.

**1.** Calculer les concentrations $C_1$ et $C_2$ respectives de $S_1$ et de $S_2$.

**2.** Identifier, en justifiant, la nature (acide fort ou faible) de chacun des deux acides $A_1H$ et $A_2H$.

**3.** Écrire les équations de dissolution des deux acides dans l'eau pure.

**4.** Calculer le $pK_a$ du couple acide/base présent dans la solution d'acide faible.

**5.** Calculer les volumes $V_A$ de l'acide faible et $V_B$ de la base précédente qu'on doit mélanger pour préparer $90\ \text{mL}$ d'une solution tampon.
""", r"""
**1.** À l'équivalence : $C\,V_a = C_B\,V_E$.
$$C_1 = \dfrac{C_BV_{E1}}{V_a} = \dfrac{0{,}05 \times 40}{20} = 0{,}1\ \text{mol/L} ; \qquad C_2 = \dfrac{C_BV_{E2}}{V_a} = \dfrac{0{,}05 \times 20}{20} = 0{,}05\ \text{mol/L}.$$

**2.** $-\log C_1 = 1 = pH_1$ : l'acide $A_1H$ est totalement dissocié, il est fort.

$-\log C_2 \approx 1{,}3 < pH_2 = 2{,}55$ : $[H_3O^+] < C_2$, l'acide $A_2H$ est partiellement dissocié, il est faible.

**3.** $A_1H + H_2O \longrightarrow A_1^- + H_3O^+$ (réaction totale) ; $A_2H + H_2O \rightleftharpoons A_2^- + H_3O^+$ (réaction limitée).

**4.** $[H_3O^+] = 10^{-2{,}55} \approx 2{,}82 \cdot 10^{-3}\ \text{mol/L}$ ; en négligeant $[OH^-]$ : $[A_2^-] = [H_3O^+]$ et $[A_2H] = C_2 - [H_3O^+]$.
$$K_a = \dfrac{[H_3O^+]^2}{C_2 - [H_3O^+]} = \dfrac{(2{,}82 \cdot 10^{-3})^2}{0{,}05 - 2{,}82 \cdot 10^{-3}} \approx 1{,}7 \cdot 10^{-4} \Rightarrow pK_a \approx 3{,}8.$$
(L'approximation $[A_2H] \approx C_2$ donne $pK_a = 2\,pH_2 + \log C_2 \approx 3{,}8$ également.)

**5.** On prépare le tampon de $pH = pK_a$ en se plaçant à la demi-équivalence : la soude transforme la moitié de l'acide faible.
$$C_BV_B = \dfrac{C_2V_A}{2} \iff 0{,}05\,V_B = 0{,}025\,V_A \iff V_A = 2V_B.$$
Avec $V_A + V_B = 90\ \text{mL}$ : $V_A = 60\ \text{mL}$ et $V_B = 30\ \text{mL}$.
""", [], chapitre=AB, note="Texte de l'énoncé repris du PDF du sujet. Q5 : le sujet ne précise pas le pH du tampon ; on prend le tampon usuel de pH = pKa (demi-équivalence).")

_add("bac-d-2026-sc-pc-ex3", r"""
**Exercice 2 (4 points)**

On réalise un mélange équimolaire que l'on répartit dans des tubes à essai. Chaque tube contient les mêmes quantités $n_0$ d'alcool $C_3H_7-OH$ et $n_0$ d'acide méthanoïque. On place immédiatement les tubes dans un bain-marie à $80\ °\text{C}$.

À des instants précis, on retire à chaque fois un tube du bain-marie et on le place dans un bain glacé, puis on le vide immédiatement dans un bécher. On dose la quantité d'acide restante dans chaque tube à l'aide d'une solution d'hydroxyde de sodium de concentration $C_B = 2\ \text{mol/L}$ en présence d'indicateur coloré approprié. La courbe de la figure montre l'évolution du volume de solution d'hydroxyde de sodium ajouté à l'équivalence en fonction du temps, $V_{BE} = f(t)$.

D'après la figure (un carreau vaut $5\ \text{min}$ en abscisse et $2{,}5\ \text{mL}$ en ordonnée) : $V_{BE}$ vaut $25\ \text{mL}$ à $t = 0$, décroît puis reste égal à $10\ \text{mL}$ à partir de $t \approx 30\ \text{min}$ ; la tangente tracée au point d'abscisse $t = 20\ \text{min}$ passe par les points ($0$ ; $15\ \text{mL}$) et ($40\ \text{min}$ ; $7\ \text{mL}$).

**1.** Écrire l'équation de la réaction qui se produit dans chaque tube.

**2.** Écrire l'équation bilan de la réaction de dosage.

**3.** On note $n_E(t)$ la quantité de matière d'ester formé à l'instant $t$. Montrer que $n_E(t) = n_0 - C_BV_{BE}$.

**4.** En se basant sur le graphe, déterminer les valeurs de $n_0$, de l'avancement final $x_f$ et déduire la constante d'équilibre.

**5.** Donner les formules semi-développées et les noms de l'alcool et de l'ester.

**6.** Montrer que l'expression de la vitesse de la réaction étudiée s'écrit $V_t = -C_B\dfrac{dV_{BE}}{dt}$, puis calculer sa valeur à l'instant $t = 20\ \text{min}$.
""", r"""
**1.** Estérification : $HCOOH + C_3H_7-OH \rightleftharpoons HCOO-C_3H_7 + H_2O$.

**2.** Dosage de l'acide restant : $HCOOH + OH^- \longrightarrow HCOO^- + H_2O$.

**3.** À l'instant $t$ il reste $n_A = n_0 - n_E(t)$ mol d'acide (une mole d'acide consommée par mole d'ester formée). À l'équivalence du dosage, $n_A = C_BV_{BE}$, donc
$$n_E(t) = n_0 - C_BV_{BE}.$$

**4.** À $t = 0$, aucun ester n'est formé : $n_0 = C_BV_{BE}(0) = 2 \times 25 \cdot 10^{-3} = 5 \cdot 10^{-2}\ \text{mol}$.

À l'équilibre, $V_{BE} = 10\ \text{mL}$ : $x_f = n_E = n_0 - C_BV_{BE} = 0{,}05 - 2 \times 10 \cdot 10^{-3} = 0{,}03\ \text{mol}$.

Composition à l'équilibre : acide et alcool $0{,}02\ \text{mol}$ chacun, ester et eau $0{,}03\ \text{mol}$ chacun.
$$K = \dfrac{0{,}03 \times 0{,}03}{0{,}02 \times 0{,}02} = 2{,}25$$

**5.** Le rendement vaut $\dfrac{x_f}{n_0} = \dfrac{0{,}03}{0{,}05} = 60\ \%$ (et $K = 2{,}25$) : c'est la valeur caractéristique d'un alcool secondaire (un alcool primaire donnerait environ $67\ \%$ et $K = 4$).
- Alcool : $CH_3-CH(OH)-CH_3$, propan-2-ol ;
- Ester : $H-COO-CH(CH_3)-CH_3$, méthanoate de 1-méthyléthyle.

**6.** La vitesse de la réaction est $V_t = \dfrac{dx}{dt} = \dfrac{dn_E}{dt}$. Comme $n_0$ et $C_B$ sont constants, $V_t = \dfrac{d(n_0 - C_BV_{BE})}{dt} = -C_B\dfrac{dV_{BE}}{dt}$.

À $t = 20\ \text{min}$, la pente de la tangente vaut $\dfrac{7 - 15}{40 - 0} = -0{,}2\ \text{mL/min}$ :
$$V_t = -2 \times (-0{,}2 \cdot 10^{-3}) = 4 \cdot 10^{-4}\ \text{mol/min}.$$
""", [CIN], chapitre=ORG, note="Texte de l'énoncé repris du PDF du sujet. Valeurs lues sur la figure vectorielle du sujet (25 mL, plateau 10 mL, tangente passant par (0 ; 15 mL) et (40 min ; 7 mL)). L'identification du propan-2-ol repose sur la règle usuelle du rendement (60 % pour un alcool secondaire).")

_add("bac-d-2026-sc-pc-ex4", r"""
**Exercice 3 (4,75 points)**

On néglige toutes les forces autres que la force magnétique ou électrique.

On donne : $B = 1\ \text{T}$ ; $V = 4 \cdot 10^4\ \text{m/s}$ ; $MN = 10{,}02\ \text{cm}$ ; $E = 2 \cdot 10^3\ \text{V/m}$ ; $e = 1{,}6 \cdot 10^{-19}\ \text{C}$ ; $m_p = 1{,}67 \cdot 10^{-27}\ \text{kg}$.

On dispose de deux ions $X_1^+$ et $X_2^-$ de masses respectives $m_1$ et $m_2$ différentes. Ces ions peuvent se déplacer dans une région carrée de côté $a = 20\ \text{cm}$ où peuvent s'exercer un champ magnétique ou un champ électrique.

**1.** Ils pénètrent d'abord en un point $O$, milieu d'un côté du carré, avec la même vitesse $\vec{V}$ dans la région où règne un champ magnétique $\vec{B}$ uniforme, sortant et perpendiculaire au plan de la figure 1. Après leur entrée dans $\vec{B}$, les ions $X_1^+$ et $X_2^-$ sont déviés de telle façon que l'un atteint le point d'impact $M$ et l'autre le point d'impact $N$. D'après la figure 1 : $\vec{V}$ est horizontal vers la droite, $M$ et $N$ sont sur le côté d'entrée, $M$ au-dessus de $O$ et $N$ au-dessous.

**1.1.** Préciser le point d'impact de chaque ion.

**1.2.** Déterminer la nature du mouvement de chaque ion dans le champ $\vec{B}$ puis exprimer les rayons $r_1$ et $r_2$ des trajectoires.

**1.3.** Calculer les valeurs de $r_1$ et $r_2$ sachant que le rayon de la trajectoire de $X_2^-$ est le double de celui de la trajectoire de $X_1^+$.

**1.4.** Calculer les valeurs des masses $m_1$ et $m_2$ de ces ions et les identifier parmi la liste : $^{10}Li^+$ ; $^{20}F^-$ ; $^{40}K^+$ et $^{80}Br^-$.

**2.** On remplace le champ magnétique précédent par un champ électrique $\vec{E}$ uniforme vertical ascendant. Les ions, après avoir pénétré au point $O$ avec la vitesse $\vec{V}$, prennent deux sens opposés et sortent de ce champ par les points $M'$ ou $N'$ du côté opposé (fig. 2, repère $(O ; x ; y)$, $Ox$ selon $\vec{V}$, $Oy$ vers le haut).

**2.1.** Préciser le point de sortie de chaque ion.

**2.2.** Étudier le mouvement de chaque ion et écrire l'équation de sa trajectoire dans le repère $(O ; x ; y)$.

**2.3.** Calculer la distance $M'N'$.
""", r"""
**1.1.** Force magnétique $\vec{F} = q\vec{V} \wedge \vec{B}$. En $O$, $\vec{V}$ est vers la droite et $\vec{B}$ sortant : $\vec{V} \wedge \vec{B}$ est dirigé vers le bas.
- $X_1^+$ ($q = +e$) : force vers le bas, il atteint $N$ ;
- $X_2^-$ ($q = -e$) : force vers le haut, il atteint $M$.

**1.2.** La force magnétique est perpendiculaire à la vitesse : elle ne travaille pas, la valeur de la vitesse reste $V$. L'accélération est normale et de valeur constante $\dfrac{eVB}{m}$, dans le plan perpendiculaire à $\vec{B}$ : chaque mouvement est circulaire uniforme, de rayon
$$r_1 = \dfrac{m_1V}{eB} \qquad ; \qquad r_2 = \dfrac{m_2V}{eB}.$$

**1.3.** Chaque ion décrit un demi-cercle et revient sur le côté d'entrée à la distance $2r$ de $O$ : $MN = 2r_1 + 2r_2 = 2r_1 + 4r_1 = 6r_1$.
$$r_1 = \dfrac{MN}{6} = \dfrac{10{,}02}{6} = 1{,}67\ \text{cm} ; \qquad r_2 = 2r_1 = 3{,}34\ \text{cm}.$$

**1.4.** $m = \dfrac{eBr}{V}$ :
$$m_1 = \dfrac{1{,}6 \cdot 10^{-19} \times 1 \times 1{,}67 \cdot 10^{-2}}{4 \cdot 10^4} = 6{,}68 \cdot 10^{-26}\ \text{kg} = 40\,m_p ; \qquad m_2 = 2m_1 = 1{,}336 \cdot 10^{-25}\ \text{kg} = 80\,m_p.$$
$X_1^+$ est l'ion $^{40}K^+$ et $X_2^-$ l'ion $^{80}Br^-$.

**2.1.** La force électrique $q\vec{E}$ est vers le haut pour l'ion positif et vers le bas pour l'ion négatif : $X_1^+$ sort par $M'$ (en haut) et $X_2^-$ par $N'$ (en bas).

**2.2.** Seule force : $\vec{F} = q\vec{E}$, constante. Deuxième loi de Newton : $\vec{a} = \dfrac{q\vec{E}}{m}$, constante et verticale.
- Selon $Ox$ : $a_x = 0$, $x = Vt$ (mouvement uniforme) ;
- Selon $Oy$ : $a_y = \dfrac{qE}{m}$, $y = \dfrac{qE}{2m}t^2$ (mouvement uniformément varié).

En éliminant $t = \dfrac{x}{V}$ : $y = \dfrac{qE}{2mV^2}x^2$ ; la trajectoire est un arc de parabole.
$$X_1^+ : \ y = \dfrac{eE}{2m_1V^2}x^2 \approx 1{,}5\,x^2 \qquad ; \qquad X_2^- : \ y = -\dfrac{eE}{2m_2V^2}x^2 \approx -0{,}75\,x^2 \quad (x, y \text{ en m}).$$

**2.3.** Sortie à $x = a = 0{,}2\ \text{m}$ :
$$y_{M'} = 1{,}5 \times 0{,}2^2 \approx 0{,}06\ \text{m} ; \qquad y_{N'} = -0{,}75 \times 0{,}2^2 \approx -0{,}03\ \text{m}.$$
Ces valeurs sont inférieures à $\dfrac{a}{2} = 0{,}1\ \text{m}$ : les ions sortent bien par le côté opposé. $M'N' = y_{M'} - y_{N'} \approx 0{,}09\ \text{m} = 9\ \text{cm}$.
""", [], chapitre=MCU, note="Texte de l'énoncé repris du PDF du sujet. Positions de M, N, M' et N' lues sur les figures. Le sujet écrit « 10Li+ » et « 20F− » (nombres de masse inhabituels) ; ils n'interviennent pas dans la réponse.")

_add("bac-d-2026-sc-pc-ex5", r"""
**Exercice 4 (4,75 points)**

Le dispositif de la figure est constitué de :
- une cellule photoélectrique dont le métal constituant la plaque $P$ est l'un des trois métaux du tableau ci-dessous ;
- un générateur $G$ de tension continue variable ;
- un voltmètre permettant de lire la tension $U = V_A - V_B$ aux bornes de la cellule ;
- un microampèremètre permettant de lire l'intensité $I$ qui traverse la cellule photoélectrique.

| Métal | Césium | Sodium | Zinc |
|---|---|---|---|
| Énergie d'extraction $W_0$ (eV) | 1,9 | 2,4 | 3,3 |

**1.** Dans cette partie on se propose d'identifier la nature du métal constituant la plaque $P$. On éclaire la plaque $P$ par une radiation monochromatique de longueur d'onde $\lambda = 0{,}48\ \mu\text{m}$. L'ampèremètre indique le passage d'un courant à travers la cellule photoélectrique.

**1.1.** Calculer en eV la valeur de l'énergie $W$ du photon associé à cette radiation.

**1.2.** Comparer $W$ à $W_0$ du zinc. Conclure.

**1.3.** La plaque $P$ étant toujours éclairée par la même radiation $\lambda$, on constate que les électrons sont émis avec une vitesse maximale $V_C = 5 \cdot 10^5\ \text{m/s}$. Exprimer l'énergie d'extraction $W_0$ du métal en fonction de $W$, $V_C$ et la masse $m$ de l'électron. Calculer sa valeur en eV et déduire en justifiant la nature du métal de la plaque $P$.

**1.4.** En agissant sur le générateur, on constate que pour une tension $U_{AB}$ supérieure à une valeur donnée $U_1$ le microampèremètre indique une intensité $I_S$ qui reste inchangée. Comment appelle-t-on $I_S$ ? Calculer sa valeur si le rendement est $\rho = 10^{-2}$ et si la puissance lumineuse reçue par la cathode est $P = 10^{-3}\ \text{W}$.

**2.** Dans cette partie on utilise la radiation précédente pour éclairer le dispositif de deux fentes $S_1$ et $S_2$ de Young distantes de $a = 2\ \text{mm}$. L'écran d'observation $E$ est parallèle au plan $S_1S_2$ et situé à une distance $D = 2\ \text{m}$ de ce plan.

**2.1.** Décrire ce que l'on observe sur l'écran dans la zone d'interférence.

**2.2.** Donner l'expression de l'interfrange $i$. La calculer.

**2.3.** Quelle est la nature des franges dont les milieux sont respectivement situés à $x_1 = 0{,}96\ \text{mm}$ et à $x_2 = 1{,}2\ \text{mm}$ du milieu $O$ de la frange centrale ?

**2.4.** Les fentes $S_1$ et $S_2$ sont maintenant éclairées en lumière blanche. Déterminer le nombre et les longueurs d'onde des radiations qui présentent des franges obscures au point $Q$ situé sur l'écran à $4\ \text{mm}$ de $O$.

Données : $c = 3 \cdot 10^8\ \text{m/s}$ ; $h = 6{,}62 \cdot 10^{-34}\ \text{J.s}$ ; $e = 1{,}6 \cdot 10^{-19}\ \text{C}$ ; $m_e = 9{,}1 \cdot 10^{-31}\ \text{kg}$ ; $0{,}4\ \mu\text{m} \leq \lambda \leq 0{,}8\ \mu\text{m}$ ; $1\ \text{eV} = 1{,}6 \cdot 10^{-19}\ \text{J}$.
""", r"""
**1.1.** $W = \dfrac{hc}{\lambda} = \dfrac{6{,}62 \cdot 10^{-34} \times 3 \cdot 10^8}{0{,}48 \cdot 10^{-6}} \approx 4{,}14 \cdot 10^{-19}\ \text{J}$, soit $W \approx \dfrac{4{,}14 \cdot 10^{-19}}{1{,}6 \cdot 10^{-19}} \approx 2{,}59\ \text{eV}$.

**1.2.** $W \approx 2{,}59\ \text{eV} < W_0(\text{Zn}) = 3{,}3\ \text{eV}$ : cette radiation ne peut pas extraire d'électrons du zinc. Puisqu'un courant passe, la plaque $P$ n'est pas en zinc.

**1.3.** Relation d'Einstein : $W = W_0 + \dfrac{1}{2}mV_C^2$, donc $W_0 = W - \dfrac{1}{2}mV_C^2$.
$$\dfrac{1}{2}mV_C^2 = \dfrac{1}{2} \times 9{,}1 \cdot 10^{-31} \times (5 \cdot 10^5)^2 \approx 1{,}14 \cdot 10^{-19}\ \text{J} \approx 0{,}71\ \text{eV}.$$
$$W_0 \approx 2{,}59 - 0{,}71 \approx 1{,}9\ \text{eV} : \text{la plaque est en césium.}$$

**1.4.** $I_S$ est l'intensité du courant de saturation : tous les électrons émis par la cathode sont captés par l'anode.

Nombre de photons reçus par seconde : $n_p = \dfrac{P}{W} = \dfrac{10^{-3}}{4{,}14 \cdot 10^{-19}} \approx 2{,}42 \cdot 10^{15}\ \text{s}^{-1}$. Nombre d'électrons émis par seconde : $n_e = \rho\,n_p \approx 2{,}42 \cdot 10^{13}\ \text{s}^{-1}$.
$$I_S = n_e\,e \approx 2{,}42 \cdot 10^{13} \times 1{,}6 \cdot 10^{-19} \approx 3{,}9 \cdot 10^{-6}\ \text{A} = 3{,}9\ \mu\text{A}.$$

**2.1.** On observe des franges d'interférence rectilignes, parallèles aux fentes, alternativement brillantes et sombres, régulièrement espacées ; la frange centrale (en $O$) est brillante.

**2.2.** $i = \dfrac{\lambda D}{a} = \dfrac{0{,}48 \cdot 10^{-6} \times 2}{2 \cdot 10^{-3}} = 4{,}8 \cdot 10^{-4}\ \text{m} = 0{,}48\ \text{mm}$.

**2.3.** $\dfrac{x_1}{i} = \dfrac{0{,}96}{0{,}48} = 2$ : $x_1 = 2i$, frange brillante (deuxième frange brillante à partir de la centrale).

$\dfrac{x_2}{i} = \dfrac{1{,}2}{0{,}48} = 2{,}5$ : $x_2 = \left(2 + \dfrac{1}{2}\right)i$, frange sombre.

**2.4.** En $Q$ ($x = 4\ \text{mm}$), une radiation donne une frange sombre si $\delta = \dfrac{ax}{D} = (2k + 1)\dfrac{\lambda}{2}$, soit
$$\lambda = \dfrac{2ax}{(2k + 1)D} = \dfrac{2 \times 2 \cdot 10^{-3} \times 4 \cdot 10^{-3}}{(2k + 1) \times 2} = \dfrac{8 \cdot 10^{-6}}{2k + 1}\ \text{m} = \dfrac{8}{2k + 1}\ \mu\text{m}.$$
$0{,}4 \leq \dfrac{8}{2k + 1} \leq 0{,}8 \iff 10 \leq 2k + 1 \leq 20$, soit $2k + 1 \in \{11 ; 13 ; 15 ; 17 ; 19\}$.

Il y a 5 radiations éteintes en $Q$ : $\lambda \approx 0{,}727\ \mu\text{m}$ ; $0{,}615\ \mu\text{m}$ ; $0{,}533\ \mu\text{m}$ ; $0{,}471\ \mu\text{m}$ ; $0{,}421\ \mu\text{m}$.
""", [OPT], chapitre=PHOTO, note="Texte de l'énoncé repris du PDF du sujet.")

# Vocabulaire de chimie et de physique absent du dictionnaire (relu).
SPELLING_OK = [
    "acidifiée",
    "acyle",
    "aldéhyde",
    "amide",
    "amine",
    "ammonium",
    "ampèremètre",
    "ariane",
    "athermique",
    "autoprotolyse",
    "bacup",
    "baryum",
    "butan",
    "butanone",
    "butanoïque",
    "bécher",
    "carbonylé",
    "carboxylique",
    "carboxyliques",
    "conservatif",
    "césium",
    "cétone",
    "dichromate",
    "diiode",
    "désexcitation",
    "einstein",
    "estérification",
    "fehling",
    "hydroxyde",
    "inductance",
    "interfrange",
    "iodure",
    "laplace",
    "lenz",
    "microampèremètre",
    "mmol",
    "molarités",
    "mole",
    "moles",
    "monoacide",
    "monobase",
    "monochromatique",
    "monosubstitué",
    "méthanoate",
    "méthanoïque",
    "méthoxypropane",
    "méthylpropanal",
    "méthylpropanoïque",
    "méthyléthyle",
    "ohmique",
    "oscillogramme",
    "paschen",
    "permanganate",
    "peroxodisulfate",
    "photon",
    "photons",
    "photoémissive",
    "potassium",
    "pouillet",
    "propan",
    "propanoate",
    "propanone",
    "propanoïque",
    "protonée",
    "puisqu'un",
    "radon",
    "réactionnel",
    "schiff",
    "semi",
    "thiosulfate",
    "tollens",
    "volumique",
    "young",
    "électroneutralité",
    "équimolaire",
    "éthanoate",
    "éthanol",
    "étheroxyde",
    "éthoxyéthane",
    "éthyle",
    "empois",
    "phénolphtaléine",
    "photocathode",
    "positon",
    "vibreur",
    "homogénéiser",
]


# ═══════════════════════════════ Contrôles numériques ═════════════════════════
# close(a, b) : égalité exacte ; abs(N(...) - v) < tol : valeur arrondie.

CHECKS: dict[str, list[str]] = {
    "bac-c-2013-sc-pc-ex1": [
        "close(2*12 + 3 + 2*16 + 23, 82) and close(Rational(41, 100)/(82*Rational(1, 10)), Rational(1, 20))",
        "abs(N(2*Rational(89, 10) - log(Rational(1, 10), 10) - 14) - 4.8) < 1e-9",
        "abs(N(2*Rational(87, 10) - log(Rational(5, 100), 10) - 14) - 4.70) < 0.005",
        "abs(N(2*Rational(84, 10) - log(Rational(1, 100), 10) - 14) - 4.8) < 1e-9",
        "abs(N(2*Rational(82, 10) - log(Rational(5, 1000), 10) - 14) - 4.70) < 0.005",
        "abs(N(2*8 - log(Rational(1, 1000), 10) - 14) - 5.0) < 1e-9",
        "close((Rational(48, 10) + Rational(47, 10) + Rational(48, 10) + Rational(47, 10) + 5)/5, Rational(48, 10))",
    ],
    "bac-c-2013-sc-pc-ex2": [
        "close(solve(14*x + 32 - 88, x)[0], 4) and close(solve(14*x + 88 - 130, x)[0], 3)",
        "close(14*(3 + 4) + 32, 130) and close(3*12 + 8 + 16, 60)",
    ],
    "bac-c-2013-sc-pc-ex3": [
        "close(Rational(3, 100)/Rational(1, 10), Rational(3, 10)) and close(Rational(9, 100)/Rational(1, 10), Rational(9, 10))",
        "close((Rational(7, 10) - Rational(3, 10))/Rational(1, 10), 4) and close(4*Rational(5, 100)**2, Rational(1, 100))",
        "close(Rational(1, 2)*4, 2) and close(2 - Rational(1, 2)*4/(2*2), Rational(3, 2))",
        "abs(N(sqrt(25 + Rational(9, 4))) - 5.22) < 0.005 and abs(N(atan(Rational(3, 10))*180/pi) - 16.7) < 0.05",
        "close(sqrt(4 - 2*10*Rational(1, 10)*(1 - cos(pi/3))), sqrt(3))",
        "close(Rational(1, 2)*(4/Rational(1, 10) + 10*(3*cos(pi/3) - 2)), Rational(35, 2))",
        "close(Rational(1, 2)*(3/Rational(1, 10) + 10*cos(pi/3)), Rational(35, 2))",
    ],
    "bac-c-2013-sc-pc-ex4": [
        "close(1000*Rational(125, 100000)*Rational(1, 1000), Rational(125, 100000))",
        "close(Rational(125, 100000)/5, Rational(25, 100000))",
        "close(Rational(5, 10), Rational(1, 2)) and close(Rational(125, 100000)*Rational(1, 2), Rational(625, 1000000))",
        "close(20/20, 1) and close(1/Rational(1, 100), 100)",
    ],
    "bac-c-2013-sc-pc-ex5": [
        "close(235 - 92, 143)",
        "close(Rational(13690709, 100000) - Rational(13687511, 100000) - Rational(55, 100000), Rational(3143, 100000))",
        "abs(N(Rational(3143, 100000)*Rational(167, 100)*10**-27*9*10**16) - 4.72e-12) < 0.005e-12",
        "abs(N(Rational(3143, 100000)*Rational(167, 100)*10**-27*9*10**16/(Rational(16, 10)*10**-13)) - 29.5) < 0.05",
        "abs(N(log(1000)/log(2)) - 9.97) < 0.005",
    ],
    "bac-c-2014-sc-pc-ex1": [
        "close(Rational(5, 100)*50/100, Rational(25, 1000)) and close(Rational(16, 100)*50/100, Rational(8, 100))",
        "close(Rational(8, 100) - 2*Rational(25, 1000), Rational(3, 100))",
        "abs(N((Rational(57, 1000) - Rational(224, 10000))/Rational(323, 10)) - 1.07e-3) < 0.01e-3",
        "abs(N((Rational(57, 1000) - Rational(224, 10000))/Rational(323, 10)/2) - 5.36e-4) < 0.1e-4",
        "close(Rational(18, 100)*50/100, Rational(9, 100)) and close(Rational(9, 100) - Rational(5, 100), Rational(4, 100))",
    ],
    "bac-c-2014-sc-pc-ex2": [
        "close(solve(14*x + 32 - 74, x)[0], 3)",
        "close(4*12 + 10 + 16, 74)",
    ],
    "bac-c-2014-sc-pc-ex3": [
        "abs(N((Rational(667, 100)*10**-11*6*10**24*Rational(75, 10)*10**9/40)**Rational(1, 3)) - 4.22e7) < 0.005e7",
        "abs(N(Rational(667, 100)*10**-11*6*10**24*1000/2*(1/(Rational(67, 10)*10**6) - 1/((Rational(667, 100)*10**-11*6*10**24*Rational(75, 10)*10**9/40)**Rational(1, 3)))) - 2.51e10) < 0.01e10",
    ],
    "bac-c-2015-sc-pc-ex1": [
        "close(Rational(45, 1000)*Rational(1, 10), Rational(45, 10000)) and close(Rational(6, 100)*Rational(1, 10), Rational(6, 1000))",
        "close(Rational(6, 1000)/2, Rational(3, 1000)) and Rational(3, 1000) < Rational(45, 10000)",
        "abs(N((Rational(33, 10) - Rational(162, 100))/(19 - Rational(11, 10))) - 0.094) < 0.0005",
    ],
    "bac-c-2015-sc-pc-ex2": [
        "abs(N(10**Rational(-29, 10)) - 1.26e-3) < 0.005e-3",
        "abs(N(-log(10**Rational(-58, 10)/(Rational(1, 100) - 10**Rational(-29, 10)), 10)) - 3.74) < 0.005",
        "close(Rational(1, 100)*15/(Rational(2, 100)), Rational(15, 2))",
        "close(Rational(2, 100)*4, Rational(1, 100)*16/2) and close(16 + 4, 20)",
    ],
    "bac-c-2015-sc-pc-ex3": [
        "abs(N(1/Rational(1, 4)*sqrt(2*Rational(731, 100)*10**-26*4000/(Rational(16, 10)*10**-19))) - 0.2418) < 0.00005",
        "abs(N(4*(sqrt(2*Rational(747, 100)*10**-26*4000/(Rational(16, 10)*10**-19)) - sqrt(2*Rational(731, 100)*10**-26*4000/(Rational(16, 10)*10**-19)))*2) - 5.3e-3) < 0.05e-3",
        "abs(N((Rational(24, 2231)/(Rational(1083, 100)*10**-3) - 1)*1000) + 6.7) < 0.05",
        "abs(N((Rational(27, 2575)/(Rational(1083, 100)*10**-3) - 1)*1000) + 31.8) < 0.05",
    ],
    "bac-c-2015-sc-pc-ex4": [
        "close(Rational(6, 10)/Rational(6, 100), 10) and close(10/Rational(2, 10), 50)",
        "close(cos(100*pi*Rational(6, 100) + pi/2), 0) and N(-sin(pi/2)) < 0",
        "close(1/10, Rational(1, 10)) and close(2*pi*Rational(5, 100)/Rational(2, 10), pi/2)",
        "len([k for k in range(0, 10) if Rational(5, 100) + Rational(2, 10)*k <= 1]) == 5",
    ],
    "bac-c-2015-sc-pc-ex5": [
        "close(solve(226 + 4*x - 238, x)[0], 3) and close(solve(88 + 6 - x - 92, x)[0], 2)",
        "close(Rational(2259771, 10000) - Rational(2219703, 10000) - Rational(40015, 10000), Rational(53, 10000))",
        "abs(N(Rational(53, 10000)*Rational(9315, 10)) - 4.94) < 0.005",
        "abs(N(Rational(53, 10000)*Rational(9315, 10)*Rational(2219703, 10000)/Rational(2259718, 10000)) - 4.85) < 0.005",
        "abs(N(Rational(53, 10000)*Rational(9315, 10)*Rational(40015, 10000)/Rational(2259718, 10000)) - 0.087) < 0.0005",
        "abs(N(3*10**8*sqrt(2*Rational(485, 100)/(Rational(40015, 10000)*Rational(9315, 10)))) - 1.53e7) < 0.005e7",
        "abs(N(Rational(40015, 10000)*Rational(153, 10)*10**6/Rational(2219703, 10000)) - 2.76e5) < 0.005e5",
    ],
    "bac-c-2023-sn-pc-ex2": [
        "close(Rational(1, 2)*Rational(1, 2), Rational(1, 4)) and Rational(1, 2) < Rational(3, 4)",
        "close(2*Rational(20, 1000), Rational(4, 100)) and close(3*Rational(4, 100), Rational(12, 100))",
        "close(Rational(20 - 5, 40 - 0), Rational(375, 1000)) and close(Rational(375, 1000)*10**-3, Rational(375, 1000000))",
        "close(Rational(375, 1000000)*Rational(40, 1000)*10**5, Rational(15, 10)) and close(2*Rational(15, 10), 3)",
        "close(2*Rational(375, 1000000)*10**4, Rational(75, 10))",
    ],
    "bac-c-2023-sn-pc-ex3": [
        "close(1220*Rational(98, 100), Rational(11956, 10)) and abs(N(Rational(11956, 10)/46) - 26) < 0.05",
        "close(Rational(1, 10)*Rational(254, 10)/10, Rational(254, 1000)) and close(100*Rational(254, 1000), Rational(254, 10))",
        "close(100*5, 500) and abs(N((26 - Rational(254, 10))/26*100) - 2.3) < 0.05",
    ],
    "bac-c-2023-sn-pc-ex4": [
        "abs(N(100*Rational(91, 10)*10**-31*10/(Rational(16, 10)*10**-19)*10**9) - 5.7) < 0.05",
        "abs(N(Rational(16, 10)*2*10**4/(2*Rational(91, 10)*10**14*Rational(1, 2))*10**12) - 35.2) < 0.05",
        "abs(N(sqrt(10**14 + 2*Rational(16, 10)*2*10**4*Rational(4, 100)/Rational(91, 10)*10**12)/10**7) - 1.95) < 0.005",
        "abs(N(10**7*cos(pi/4)/10**6) - 7.07) < 0.005",
        "abs(N(10**7*cos(pi/4)/sqrt(10**14 + 2*Rational(16, 10)*2*10**4*Rational(4, 100)/Rational(91, 10)*10**12)) - 0.362) < 0.0005",
        "abs(N(acos(10**7*cos(pi/4)/sqrt(10**14 + 2*Rational(16, 10)*2*10**4*Rational(4, 100)/Rational(91, 10)*10**12))*180/pi) - 68.8) < 0.05",
        "abs(N(Rational(662, 100)*10**-34*3*10**8/(Rational(226, 100)*Rational(16, 10)*10**-19)*10**7) - 5.49) < 0.005",
        "abs(N(Rational(662, 100)*3/(Rational(4, 10))) - 49.65) < 1e-9 and abs(N(Rational(4965, 1000)/Rational(16, 10)) - 3.10) < 0.005",
        "close(Rational(310, 100) - Rational(226, 100), Rational(84, 100)) and abs(N(Rational(4965, 1000)/Rational(16, 10) - Rational(226, 100)) - 0.84) < 0.005",
    ],
    "bac-c-2023-sn-pc-ex5": [
        "abs(N(4*pi*10**-7*1000**2*20*10**-4/Rational(5, 10)*10**3) - 5.03) < 0.005",
        "abs(N(4*pi*10**-7*1000**2*20*10**-4/Rational(5, 10)*Rational(8, 10)*10**3) - 4.0) < 0.05",
        "close(Rational(-2 - 4, 6), -1) and close(Rational(4 + 2, 3), 2) and close(-5*10**-3*(-1)*1000, 5) and close(-5*10**-3*2*100, -1)",
        "close(-6 + 4, -2) and close(2*6 - 14, -2) and close(2*9 - 14, 4) and close(-9 + 13, 4) and close(-15 + 13, -2)",
        "close(Rational(40, 100), Rational(4, 10)) and close(Rational(3, 10)/40*1000, Rational(75, 10))",
        "close(2*pi*Rational(3, 10)/Rational(4, 10), 3*pi/2) and close(-pi/2 - 3*pi/2, -2*pi)",
        "close(2*10**-3*200*pi, Rational(4, 10)*pi) and abs(N(Rational(4, 10)*pi) - 1.26) < 0.005",
        "close(Rational(5, 10) - Rational(3, 10), Rational(4, 10)/2)",
    ],
    "bac-c-2023-sn-pc-ex6": [
        "close(10**-3/10, 10**-4) and close(3*10**-3/10**-4, 30)",
        "close(10**-4*3, 3*10**-4)",
        "abs(N((20*10**-3)**2/(4*pi**2*10**-4)) - 0.101) < 0.0005",
    ],
    "bac-d-2026-sn-pc-ex1": [
        "close(Rational(5, 10)*cos(0), Rational(1, 2))",
    ],
    "bac-d-2026-sn-pc-ex2": [
        "close(3*12 + 6 + 32, 74) and close(5*12 + 10 + 32, 102)",
        "close(solve(102*x - 74*(Rational(6, 10) - x) - 26, x)[0], Rational(2, 5))",
        "close(Rational(2, 5)**2/Rational(1, 5)**2, 4)",
    ],
    "bac-d-2026-sn-pc-ex3": [
        "close(Rational(6, 100)*Rational(1, 10), Rational(6, 1000)) and close(Rational(4, 100)*Rational(4, 10), Rational(16, 1000))",
        "close((6 - 2)/Rational(10, 1), Rational(2, 5)) and close(Rational(4, 10)*10**-3/Rational(1, 2), Rational(8, 10000))",
        "close(solve(16 - 2*x - Rational(6, 5)*x, x)[0], 5)",
    ],
    "bac-d-2026-sn-pc-ex4": [
        "close(Rational(25, 100)/5, Rational(5, 100)) and close(5/Rational(1, 10), 50)",
        "close(5*Rational(6, 100), Rational(3, 10)) and close(Rational(2, 10)/5, Rational(4, 100))",
        "close(cos(100*pi*(x - Rational(4, 100)) + pi/2).subs(x, Rational(7, 1000)), cos(100*pi*Rational(7, 1000) + pi/2))",
        "close(4/Rational(100, 1), Rational(4, 100))",
        "len([k for k in range(-5, 5) if -2 < k + Rational(1, 4) < 2]) == 4",
    ],
    "bac-d-2026-sn-pc-ex5": [
        "close(Rational(1, 4)*(2*pi/(pi/5))**2, 25)",
        "close(sqrt(2*Rational(45, 1000)/25), Rational(6, 100)) and close(sqrt(2*Rational(8, 100)/Rational(1, 4)), Rational(8, 10))",
        "close(sqrt(2*Rational(125, 1000)/25), Rational(1, 10))",
        "close(12/3, 4) and close(4*Rational(1, 10)*Rational(4, 10), Rational(16, 100))",
        "close((Rational(34, 1000)*10 + Rational(16, 100))/25, Rational(2, 100))",
        "close(Rational(4, 10)*Rational(1, 10)*6, Rational(24, 100)) and close(Rational(24, 100)/2, Rational(12, 100))",
    ],
    "bac-d-2026-sc-pc-ex1": [
        "close(5*cos(pi/3), Rational(5, 2))",
    ],
    "bac-d-2026-sc-pc-ex2": [
        "close(Rational(5, 100)*40/20, Rational(1, 10)) and close(Rational(5, 100)*20/20, Rational(5, 100))",
        "abs(N(-log(10**Rational(-51, 10)/(Rational(5, 100) - 10**Rational(-255, 100)), 10)) - 3.77) < 0.005",
        "abs(N(2*Rational(255, 100) + log(Rational(5, 100), 10)) - 3.80) < 0.005",
        "close(Rational(5, 100)*30, Rational(5, 100)*60/2) and close(60 + 30, 90)",
    ],
    "bac-d-2026-sc-pc-ex3": [
        "close(2*Rational(25, 1000), Rational(5, 100)) and close(Rational(5, 100) - 2*Rational(10, 1000), Rational(3, 100))",
        "close(Rational(3, 100)**2/Rational(2, 100)**2, Rational(9, 4))",
        "close((7 - 15)/Rational(40, 1), -Rational(1, 5)) and close(-2*(-Rational(2, 10)*10**-3), Rational(4, 10000))",
    ],
    "bac-d-2026-sc-pc-ex4": [
        "close(Rational(1002, 100)/6, Rational(167, 100))",
        "close(Rational(16, 10)*10**-19*1*Rational(167, 100)*10**-2/(4*10**4), 40*Rational(167, 100)*10**-27)",
        "abs(N(Rational(16, 10)*10**-19*2*10**3/(2*40*Rational(167, 100)*10**-27*(4*10**4)**2)) - 1.5) < 0.005",
        "abs(N(Rational(16, 10)*10**-19*2*10**3/(2*80*Rational(167, 100)*10**-27*(4*10**4)**2)*Rational(4, 100)*3) - 0.09) < 0.001",
    ],
    "bac-d-2026-sc-pc-ex5": [
        "abs(N(Rational(662, 100)*10**-34*3*10**8/(Rational(48, 100)*10**-6)/(Rational(16, 10)*10**-19)) - 2.59) < 0.005",
        "abs(N(Rational(1, 2)*Rational(91, 10)*10**-31*(5*10**5)**2/(Rational(16, 10)*10**-19)) - 0.71) < 0.005",
        "abs(N(Rational(662, 100)*10**-34*3*10**8/(Rational(48, 100)*10**-6)/(Rational(16, 10)*10**-19) - Rational(1, 2)*Rational(91, 10)*10**-31*(5*10**5)**2/(Rational(16, 10)*10**-19)) - 1.87) < 0.01",
        "abs(N(10**-2*10**-3/(Rational(662, 100)*10**-34*3*10**8/(Rational(48, 100)*10**-6))*Rational(16, 10)*10**-19) - 3.87e-6) < 0.01e-6",
        "close(Rational(48, 100)*10**-6*2/(2*10**-3), Rational(48, 100)*10**-3)",
        "close(Rational(96, 100)/Rational(48, 100), 2) and close(Rational(12, 10)/Rational(48, 100), Rational(5, 2))",
        "[N(8/(2*k + 1), 3) for k in range(5, 10)] == [N(8/11, 3), N(8/13, 3), N(8/15, 3), N(8/17, 3), N(8/19, 3)] and len([k for k in range(0, 30) if Rational(4, 10) <= Rational(8, 2*k + 1) <= Rational(8, 10)]) == 5",
    ],
}
