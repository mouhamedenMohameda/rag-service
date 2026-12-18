"""Définitions attendues par les correcteurs du bac (C et D), dans la forme des corrigés.

Une définition = une ou deux phrases : sujet + « est » + la propriété qui
distingue, sans théorie ajoutée (pas de Brønsted, pas de Kb si la question ne
les demande pas). Exemple officiel (corrigé PC D 2005-2014, SN, ex. 2, 1-1) :

    Une base forte est toute espèce chimique qui réagit totalement avec l'eau
    en donnant OH⁻. Une base faible est toute espèce qui ne réagit pas
    totalement avec l'eau en donnant OH⁻.

Les définitions en paire (base forte / base faible, acide fort / acide faible,
oxydant / réducteur) sont deux entrées : une question qui n'en demande qu'une
n'en reçoit qu'une. Un même concept peut avoir plusieurs entrées (autre corrigé,
puis formulation BacUp) : ``find_definitions(text, exclude)`` sert la première
dont la source n'est pas exclue. Lois et théorèmes à énoncer (Newton, centre
d'inertie, TEC, énergie mécanique, Lenz, Faraday, Laplace, Kepler, décroissance
radioactive, Descartes) : forme courte de corrigé, « formulation BacUp à
valider » sauf quand un corrigé officiel de la base la donne.

Champs de DEFINITIONS :
  - concept    : ce qui est défini ;
  - mots_cles  : expressions (sans accents, minuscules) qui désignent le concept
                 dans une question ; la plus longue trouvée l'emporte ;
  - definition : la phrase à écrire telle quelle ;
  - source     : id de l'exercice dont le corrigé donne cette phrase, ou
                 « formulation BacUp à valider » ;
  - officielle : vrai pour une phrase tirée d'un corrigé officiel de la base
                 (ou transmis par l'utilisateur) ; faux pour les corrigés BacUp
                 non officiels (C 2013-2015 sc, C 2023 sn, D 2026) et les
                 formulations BacUp (un test le vérifie contre content/).

Extraction : réponses aux questions « Définir / Qu'appelle-t-on / Énoncer » des
corrigés de content/ (question_bank.annale_pairs, type « definir »), relues à la
main : on n'a gardé que la phrase de définition (pas l'application numérique).

``find_definitions(text)`` : les définitions dont le concept est DEMANDÉ dans le
texte (un verbe de définition et le concept dans la même phrase).

Pas d'ENONCES ni de CORRECTIONS ici : les scripts de chargement l'ignorent.
"""
from __future__ import annotations

import re
import unicodedata

BACUP = "formulation BacUp à valider"
OFFICIEL_BASE = "corrigé officiel annales PC D 2005-2014, SN, ex. 2, 1-1, transmis par l'utilisateur"

DEFINITIONS: list[dict] = [
    # ── Corrigé officiel transmis par l'utilisateur ─────────────────────────
    {
        "concept": "base forte",
        "mots_cles": ["base forte", "bases fortes"],
        "definition": "Une base forte est toute espèce chimique qui réagit totalement avec l'eau en donnant OH⁻.",
        "source": OFFICIEL_BASE,
        "officielle": True,
    },
    {
        "concept": "base faible",
        "mots_cles": ["base faible", "bases faibles"],
        "definition": "Une base faible est toute espèce qui ne réagit pas totalement avec l'eau en donnant OH⁻.",
        "source": OFFICIEL_BASE,
        "officielle": True,
    },
    # ── Extraites des corrigés de la base (content/) ────────────────────────
    {
        "concept": "vitesse de la réaction",
        "mots_cles": ["vitesse de la reaction", "vitesse de reaction", "vitesse instantanee de la reaction"],
        "definition": "La vitesse de la réaction est la dérivée de l'avancement par rapport au temps : "
                      "$v = \\dfrac{dx}{dt}$. C'est le coefficient directeur de la tangente à la courbe à la date considérée.",
        "source": "bac-d-2022-sc-pc-ex1",
        "officielle": True,
    },
    {
        "concept": "vitesse volumique de la réaction",
        "mots_cles": ["vitesse volumique"],
        "definition": "La vitesse volumique est la dérivée de l'avancement volumique par rapport au temps : "
                      "$v_v = \\dfrac{dy}{dt}$. Elle est égale au coefficient directeur de la tangente à la courbe $y(t)$ "
                      "à la date considérée.",
        "source": "bac-d-2023-sn-pc-ex2",
        "officielle": True,
    },
    {
        "concept": "potentiel d'arrêt",
        "mots_cles": ["potentiel d'arret", "potentiel d arret", "tension d'arret"],
        "definition": "Le potentiel d'arrêt $U_0$ est la valeur (négative) de la tension $U_{AC}$ pour laquelle l'intensité "
                      "s'annule : même les électrons émis avec la plus grande vitesse n'atteignent plus l'anode.",
        "source": "bac-d-2022-sc-pc-ex4",
        "officielle": True,
    },
    {
        "concept": "longueur d'onde",
        "mots_cles": ["longueur d'onde", "longueur d onde"],
        "definition": "La longueur d'onde est la distance parcourue par l'onde pendant une période $T$ : $\\lambda = C \\cdot T = \\dfrac{C}{N}$.",
        "source": "bac-d-2024-sn-pc-ex4",
        "officielle": True,
    },
    {
        "concept": "interfrange",
        "mots_cles": ["interfrange"],
        "definition": "L'interfrange $i$ est la distance entre les milieux de deux franges consécutives de même nature "
                      "(deux franges brillantes ou deux franges sombres) : $i = \\dfrac{\\lambda D}{a}$.",
        "source": "bac-d-2024-sc-pc-ex4",
        "officielle": True,
    },
    {
        "concept": "effet photoélectrique",
        "mots_cles": ["effet photoelectrique"],
        "definition": "L'effet photoélectrique est l'émission d'électrons par un métal convenablement éclairé, "
                      "c'est-à-dire éclairé par une radiation de fréquence supérieure à la fréquence seuil du métal.",
        "source": "bac-c-2024-sc-pc-ex6",
        "officielle": True,
    },
    {
        "concept": "temps de demi-réaction",
        "mots_cles": ["temps de demi-reaction", "temps de demi reaction", "duree de demi-reaction"],
        "definition": "Le temps de demi-réaction $t_{1/2}$ est la durée au bout de laquelle l'avancement atteint la moitié "
                      "de sa valeur finale : $x(t_{1/2}) = \\dfrac{x_f}{2}$.",
        "source": "bac-d-2024-sn-pc-ex3",
        "officielle": True,
    },
    {
        "concept": "activité radioactive",
        "mots_cles": ["activite radioactive", "activite d'un echantillon", "activite a"],
        "definition": "L'activité $A$ est le nombre de désintégrations par unité de temps : "
                      "$A = -\\dfrac{dN}{dt} = \\lambda N$ (en becquerels).",
        "source": "bac-d-2025-sn-pc-ex5",
        "officielle": True,
    },
    {
        "concept": "équivalence acido-basique",
        "mots_cles": ["equivalence acido-basique", "equivalence acido basique", "point d'equivalence", "l'equivalence"],
        "definition": "À l'équivalence, l'acide et la base ont été mélangés dans les proportions stœchiométriques "
                      "de la réaction de dosage : $C_AV_A = C_BV_{BE}$.",
        "source": "bac-c-2025-sn-pc-ex3",
        "officielle": True,
    },
    {
        "concept": "théorème de l'énergie cinétique",
        "mots_cles": ["theoreme de l'energie cinetique", "theoreme de l energie cinetique", "tec"],
        "definition": "Dans un référentiel galiléen, la variation de l'énergie cinétique d'un solide entre deux instants "
                      "est égale à la somme des travaux des forces extérieures qui s'exercent sur lui entre ces deux "
                      "instants : $\\Delta E_C = \\sum W(\\vec{F}_{ext})$.",
        "source": "bac-c-2013-sc-pc-ex3",
        "officielle": False,
    },
    {
        "concept": "demi-vie (période radioactive)",
        "mots_cles": ["demi-vie", "demi vie", "periode radioactive", "periode d'un radionucleide"],
        "definition": "La demi-vie $T$ est la durée au bout de laquelle la moitié des noyaux radioactifs présents "
                      "initialement se sont désintégrés.",
        "source": "bac-c-2013-sc-pc-ex5",
        "officielle": False,
    },
    {
        "concept": "vitesse instantanée de disparition d'un réactif",
        "mots_cles": ["vitesse de disparition", "vitesse instantanee de disparition"],
        "definition": "La vitesse instantanée de disparition d'un réactif $R$ est $v(R) = -\\dfrac{d[R]}{dt}$ : "
                      "c'est l'opposé du coefficient directeur de la tangente à la courbe à l'instant considéré.",
        "source": "bac-c-2014-sc-pc-ex1",
        "officielle": False,
    },
    {
        "concept": "vitesse instantanée de formation d'un produit",
        "mots_cles": ["vitesse de formation", "vitesse instantanee de formation"],
        "definition": "La vitesse instantanée de formation d'un produit $P$ est $v = \\dfrac{dn(P)}{dt}$ : "
                      "c'est le coefficient directeur de la tangente à la courbe à l'instant considéré.",
        "source": "bac-c-2015-sc-pc-ex1",
        "officielle": False,
    },
    {
        "concept": "satellite géostationnaire",
        "mots_cles": ["satellite geostationnaire"],
        "definition": "Un satellite géostationnaire paraît immobile pour un observateur terrestre : il tourne dans le même "
                      "sens que la Terre, avec la même période (environ 24 h), sur une orbite circulaire située dans le "
                      "plan de l'équateur.",
        "source": "bac-c-2014-sc-pc-ex3",
        "officielle": False,
    },
    {
        "concept": "loi de Lenz",
        "mots_cles": ["loi de lenz"],
        "definition": "Loi de Lenz : le courant induit a un sens tel que, par ses effets, il s'oppose à la cause qui lui a "
                      "donné naissance.",
        "source": "bac-d-2026-sn-pc-ex5",
        "officielle": False,
    },
    # ── Définitions standard du programme (forme des corrigés, à valider) ──
    {
        "concept": "acide fort",
        "mots_cles": ["acide fort", "acides forts"],
        "definition": "Un acide fort est toute espèce chimique qui réagit totalement avec l'eau en donnant H₃O⁺.",
        "source": BACUP,
        "officielle": False,
    },
    {
        "concept": "acide faible",
        "mots_cles": ["acide faible", "acides faibles"],
        "definition": "Un acide faible est toute espèce qui ne réagit pas totalement avec l'eau en donnant H₃O⁺.",
        "source": BACUP,
        "officielle": False,
    },
    {
        "concept": "demi-équivalence",
        "mots_cles": ["demi-equivalence", "demi equivalence"],
        "definition": "La demi-équivalence est le point du dosage où le volume versé est la moitié du volume versé à "
                      "l'équivalence : $V = \\dfrac{V_E}{2}$ ; à ce point $pH = pK_a$.",
        "source": BACUP,
        "officielle": False,
    },
    {
        "concept": "solution tampon",
        "mots_cles": ["solution tampon", "effet tampon"],
        "definition": "Une solution tampon est une solution dont le pH varie peu par addition modérée d'un acide ou "
                      "d'une base, ou par dilution modérée.",
        "source": BACUP,
        "officielle": False,
    },
    {
        "concept": "constante d'acidité et pKa",
        "mots_cles": ["constante d'acidite", "pka d'un couple", "le pka"],
        "definition": "La constante d'acidité du couple $AH/A^-$ est $K_a = \\dfrac{[A^-][H_3O^+]}{[AH]}$ et "
                      "$pK_a = -\\log K_a$.",
        "source": BACUP,
        "officielle": False,
    },
    {
        "concept": "catalyseur",
        "mots_cles": ["catalyseur", "catalyse"],
        "definition": "Un catalyseur est une espèce chimique qui augmente la vitesse d'une réaction sans être consommée ; "
                      "il n'apparaît pas dans l'équation-bilan.",
        "source": BACUP,
        "officielle": False,
    },
    {
        "concept": "oxydant",
        "mots_cles": ["un oxydant", "oxydant"],
        "definition": "Un oxydant est une espèce chimique capable de capter un ou plusieurs électrons.",
        "source": BACUP,
        "officielle": False,
    },
    {
        "concept": "réducteur",
        "mots_cles": ["un reducteur", "reducteur"],
        "definition": "Un réducteur est une espèce chimique capable de céder un ou plusieurs électrons.",
        "source": BACUP,
        "officielle": False,
    },
    {
        "concept": "estérification",
        "mots_cles": ["esterification"],
        "definition": "L'estérification est la réaction d'un acide carboxylique avec un alcool qui donne un ester et de "
                      "l'eau ; elle est lente, limitée et athermique.",
        "source": BACUP,
        "officielle": False,
    },
    {
        "concept": "hydrolyse d'un ester",
        "mots_cles": ["hydrolyse"],
        "definition": "L'hydrolyse d'un ester est la réaction de l'ester avec l'eau qui donne un acide carboxylique et un "
                      "alcool ; elle est lente, limitée et athermique.",
        "source": BACUP,
        "officielle": False,
    },
    {
        "concept": "saponification",
        "mots_cles": ["saponification"],
        "definition": "La saponification est la réaction d'un ester avec une base forte (soude ou potasse) qui donne un "
                      "ion carboxylate (savon) et un alcool ; elle est lente et totale.",
        "source": BACUP,
        "officielle": False,
    },
    {
        "concept": "isotopes",
        "mots_cles": ["isotope", "isotopes"],
        "definition": "Des isotopes sont des nucléides qui ont le même nombre de protons $Z$ et des nombres de neutrons "
                      "(donc de nucléons $A$) différents.",
        "source": BACUP,
        "officielle": False,
    },
    {
        "concept": "travail d'extraction",
        "mots_cles": ["travail d'extraction", "travail d extraction", "energie d'extraction"],
        "definition": "Le travail d'extraction $W_0$ d'un métal est l'énergie minimale qu'il faut fournir pour arracher "
                      "un électron à ce métal : $W_0 = h\\nu_0$.",
        "source": BACUP,
        "officielle": False,
    },
    {
        "concept": "fréquence seuil",
        "mots_cles": ["frequence seuil"],
        "definition": "La fréquence seuil $\\nu_0$ d'un métal est la fréquence minimale de la radiation qui provoque "
                      "l'effet photoélectrique sur ce métal : $\\nu_0 = \\dfrac{W_0}{h}$.",
        "source": BACUP,
        "officielle": False,
    },
    {
        "concept": "énergie de liaison d'un noyau",
        "mots_cles": ["energie de liaison"],
        "definition": "L'énergie de liaison $E_\\ell$ d'un noyau est l'énergie qu'il faut fournir au noyau au repos pour "
                      "le dissocier en ses nucléons isolés et au repos : $E_\\ell = \\Delta m \\cdot c^2$.",
        "source": BACUP,
        "officielle": False,
    },
    {
        "concept": "défaut de masse",
        "mots_cles": ["defaut de masse"],
        "definition": "Le défaut de masse d'un noyau est la différence entre la somme des masses de ses nucléons isolés "
                      "et la masse du noyau : $\\Delta m = Zm_p + (A - Z)m_n - m(noyau)$.",
        "source": BACUP,
        "officielle": False,
    },
    {
        "concept": "onde mécanique progressive",
        "mots_cles": ["onde mecanique", "onde progressive"],
        "definition": "Une onde mécanique progressive est la propagation d'une perturbation dans un milieu matériel, "
                      "sans transport de matière.",
        "source": BACUP,
        "officielle": False,
    },
    {
        "concept": "auto-induction",
        "mots_cles": ["auto-induction", "auto induction", "autoinduction"],
        "definition": "L'auto-induction est l'apparition d'une f.é.m. induite dans un circuit parcouru par un courant "
                      "variable, due à la variation de son propre flux : $e = -L\\dfrac{di}{dt}$.",
        "source": BACUP,
        "officielle": False,
    },
    {
        "concept": "résonance d'intensité",
        "mots_cles": ["resonance d'intensite", "resonance d intensite", "la resonance"],
        "definition": "Il y a résonance d'intensité quand l'intensité efficace du courant dans le circuit RLC est maximale ; "
                      "elle a lieu à la fréquence propre $N_0 = \\dfrac{1}{2\\pi\\sqrt{LC}}$.",
        "source": BACUP,
        "officielle": False,
    },
    # ── Autres sources pour un même concept (servies si la première est exclue) ──
    {
        "concept": "effet photoélectrique",
        "mots_cles": ["effet photoelectrique"],
        "definition": "L'effet photoélectrique est l'émission d'électrons par un métal éclairé par une radiation "
                      "de fréquence suffisante.",
        "source": "bac-d-2023-sn-pc-ex1",
        "officielle": True,
    },
    {
        "concept": "longueur d'onde",
        "mots_cles": ["longueur d'onde", "longueur d onde"],
        "definition": "La longueur d'onde est la distance parcourue par l'onde pendant une période $T$ : $\\lambda = \\dfrac{C}{N}$.",
        "source": "bac-c-2024-sn-pc-ex4",
        "officielle": True,
    },
    {
        "concept": "temps de demi-réaction",
        "mots_cles": ["temps de demi-reaction", "temps de demi reaction", "duree de demi-reaction"],
        "definition": "Le temps de demi-réaction est la date où l'avancement vaut la moitié de l'avancement final : "
                      "$x = \\dfrac{x_f}{2}$.",
        "source": "bac-c-2023-sc-pc-ex1",
        "officielle": True,
    },
    {
        "concept": "vitesse de la réaction",
        "mots_cles": ["vitesse de la reaction", "vitesse de reaction", "vitesse instantanee de la reaction"],
        "definition": "La vitesse de la réaction est la dérivée de l'avancement par rapport au temps : "
                      "$v = \\dfrac{dx}{dt}$. C'est le coefficient directeur de la tangente à la courbe à la date considérée.",
        "source": "bac-c-2022-sc-pc-ex1",
        "officielle": True,
    },
    {
        "concept": "équivalence acido-basique",
        "mots_cles": ["equivalence acido-basique", "equivalence acido basique", "point d'equivalence", "l'equivalence"],
        "definition": "L'équivalence est atteinte quand l'acide et la base ont été mélangés dans les proportions "
                      "stœchiométriques : $C_AV_A = C_BV_{BE}$.",
        "source": BACUP,
        "officielle": False,
    },
    {
        "concept": "effet photoélectrique",
        "mots_cles": ["effet photoelectrique"],
        "definition": "L'effet photoélectrique est l'émission d'électrons par un métal éclairé par une radiation de "
                      "fréquence supérieure à la fréquence seuil du métal.",
        "source": BACUP,
        "officielle": False,
    },
    {
        "concept": "longueur d'onde",
        "mots_cles": ["longueur d'onde", "longueur d onde"],
        "definition": "La longueur d'onde $\\lambda$ est la distance parcourue par l'onde pendant une période : $\\lambda = C \\cdot T$.",
        "source": BACUP,
        "officielle": False,
    },
    {
        "concept": "temps de demi-réaction",
        "mots_cles": ["temps de demi-reaction", "temps de demi reaction", "duree de demi-reaction"],
        "definition": "Le temps de demi-réaction $t_{1/2}$ est la durée au bout de laquelle l'avancement atteint la "
                      "moitié de sa valeur finale.",
        "source": BACUP,
        "officielle": False,
    },
    {
        "concept": "vitesse de la réaction",
        "mots_cles": ["vitesse de la reaction", "vitesse de reaction", "vitesse instantanee de la reaction"],
        "definition": "La vitesse de la réaction est $v = \\dfrac{dx}{dt}$ : le coefficient directeur de la tangente à la "
                      "courbe $x(t)$ à la date considérée.",
        "source": BACUP,
        "officielle": False,
    },
    # ── Lois et théorèmes à énoncer (forme courte de corrigé) ───────────────
    {
        "concept": "première loi de Newton (principe de l'inertie)",
        "mots_cles": ["premiere loi de newton", "principe de l'inertie", "principe d'inertie"],
        "definition": "Dans un référentiel galiléen, si la somme des forces extérieures appliquées à un solide est nulle, "
                      "son centre d'inertie est au repos ou en mouvement rectiligne uniforme, et réciproquement.",
        "source": BACUP,
        "officielle": False,
    },
    {
        "concept": "deuxième loi de Newton",
        "mots_cles": ["deuxieme loi de newton", "relation fondamentale de la dynamique",
                      "principe fondamental de la dynamique"],
        "definition": "Dans un référentiel galiléen, la somme des forces extérieures appliquées à un solide est égale au "
                      "produit de sa masse par l'accélération de son centre d'inertie : $\\sum \\vec{F}_{ext} = m\\vec{a}_G$.",
        "source": BACUP,
        "officielle": False,
    },
    {
        "concept": "théorème du centre d'inertie",
        "mots_cles": ["theoreme du centre d'inertie", "theoreme du centre d inertie", "theoreme du centre de masse"],
        "definition": "Dans un référentiel galiléen, la somme vectorielle des forces extérieures appliquées à un système est "
                      "égale au produit de sa masse par l'accélération de son centre d'inertie : "
                      "$\\sum \\vec{F}_{ext} = m\\vec{a}_G$.",
        "source": BACUP,
        "officielle": False,
    },
    {
        "concept": "troisième loi de Newton (actions réciproques)",
        "mots_cles": ["troisieme loi de newton", "principe des actions reciproques", "action et reaction",
                      "actions mutuelles"],
        "definition": "Si un corps A exerce sur un corps B la force $\\vec{F}_{A/B}$, alors B exerce sur A la force "
                      "$\\vec{F}_{B/A} = -\\vec{F}_{A/B}$ : même droite d'action, même valeur, sens opposés.",
        "source": BACUP,
        "officielle": False,
    },
    {
        "concept": "conservation de l'énergie mécanique",
        "mots_cles": ["conservation de l'energie mecanique", "conservation de l energie mecanique"],
        "definition": "En l'absence de frottements, l'énergie mécanique d'un système se conserve : "
                      "$E_m = E_C + E_P = \\text{cte}$.",
        "source": BACUP,
        "officielle": False,
    },
    {
        "concept": "loi de Faraday",
        "mots_cles": ["loi de faraday"],
        "definition": "Toute variation du flux magnétique à travers un circuit y crée une f.é.m. induite "
                      "$e = -\\dfrac{d\\Phi}{dt}$.",
        "source": BACUP,
        "officielle": False,
    },
    {
        "concept": "loi de Lenz",
        "mots_cles": ["loi de lenz"],
        "definition": "Le courant induit a un sens tel que, par ses effets, il s'oppose à la cause qui lui a donné naissance.",
        "source": BACUP,
        "officielle": False,
    },
    {
        "concept": "loi de Laplace",
        "mots_cles": ["loi de laplace", "force de laplace"],
        "definition": "Un conducteur rectiligne de longueur $\\ell$ parcouru par un courant $I$ et placé dans un champ "
                      "magnétique $\\vec{B}$ subit la force $\\vec{F} = I\\vec{\\ell} \\wedge \\vec{B}$.",
        "source": BACUP,
        "officielle": False,
    },
    {
        "concept": "première loi de Kepler",
        "mots_cles": ["premiere loi de kepler", "lois de kepler", "loi des orbites"],
        "definition": "Dans le référentiel héliocentrique, la trajectoire du centre de chaque planète est une ellipse dont "
                      "le Soleil occupe l'un des foyers.",
        "source": BACUP,
        "officielle": False,
    },
    {
        "concept": "deuxième loi de Kepler",
        "mots_cles": ["deuxieme loi de kepler", "lois de kepler", "loi des aires"],
        "definition": "Le segment qui relie le Soleil à la planète balaie des aires égales pendant des durées égales.",
        "source": BACUP,
        "officielle": False,
    },
    {
        "concept": "troisième loi de Kepler",
        "mots_cles": ["troisieme loi de kepler", "lois de kepler", "loi des periodes"],
        "definition": "Pour tous les satellites d'un même astre, le rapport $\\dfrac{T^2}{r^3}$ est constant.",
        "source": "bac-c-2023-sc-pc-ex1",
        "officielle": True,
    },
    {
        "concept": "troisième loi de Kepler",
        "mots_cles": ["troisieme loi de kepler", "lois de kepler", "loi des periodes"],
        "definition": "Le carré de la période de révolution est proportionnel au cube du rayon de l'orbite : "
                      "$\\dfrac{T^2}{r^3} = \\text{cte}$.",
        "source": BACUP,
        "officielle": False,
    },
    {
        "concept": "loi de décroissance radioactive",
        "mots_cles": ["loi de decroissance radioactive", "decroissance radioactive"],
        "definition": "Le nombre de noyaux radioactifs restants décroît exponentiellement : $N(t) = N_0e^{-\\lambda t}$, "
                      "$\\lambda$ étant la constante radioactive.",
        "source": BACUP,
        "officielle": False,
    },
    {
        "concept": "lois de Descartes (réfraction)",
        "mots_cles": ["loi de descartes", "lois de descartes"],
        "definition": "Le rayon réfracté est dans le plan d'incidence et $n_1\\sin i_1 = n_2\\sin i_2$.",
        "source": BACUP,
        "officielle": False,
    },
    {
        "concept": "référentiel galiléen",
        "mots_cles": ["referentiel galileen"],
        "definition": "Un référentiel galiléen est un référentiel dans lequel le principe de l'inertie est vérifié.",
        "source": BACUP,
        "officielle": False,
    },
]

# Verbes et tournures qui DEMANDENT une définition (texte sans accents).
_ASK = re.compile(
    r"\bdefini[rst]?\b|\bdefinition\b|qu.appelle.t.on|que signifie|qu.est.ce qu|\benonce[rz]?\b|"
    r"rappeler l.enonce|\bon appelle\b|\brappeler\b|\bque dit\b|\bformuler\b"
)


_ORD = [
    (r"\b1\s*\^?\{?\s*(?:re|ere|er)\b\}?", "premiere"),
    (r"\b2\s*\^?\{?\s*(?:e|eme|nde|nd)\b\}?|\bseconde\b", "deuxieme"),
    (r"\b3\s*\^?\{?\s*(?:e|eme)\b\}?", "troisieme"),
]


def _norm(s: str) -> str:
    s = "".join(ch for ch in unicodedata.normalize("NFD", (s or "").lower()) if unicodedata.category(ch) != "Mn")
    s = s.replace("’", "'").replace("‘", "'").replace("$", "")
    for rx, rep in _ORD:
        s = re.sub(rx, rep, s)
    s = re.sub(r"\s+", " ", s)
    return s


def _sentences(text: str) -> list[str]:
    t = _norm(text)
    # fin de phrase (pas une virgule décimale ni « 1.2 »)
    return [s for s in re.split(r"(?<!\d)[.;?!](?!\d)|\n", t) if s.strip()]


def find_definitions(text: str, exclude=()) -> list[dict]:
    """Définitions demandées dans ``text`` : un verbe de définition et un mot-clé
    du concept dans la même phrase. Sans doublon, dans l'ordre du texte.

    Plusieurs entrées peuvent donner un même concept : la première dont la
    source n'est pas dans ``exclude`` (ids d'exercices retirés) est servie."""
    excl = set(exclude or ())
    entries = [d for d in DEFINITIONS if d["source"] not in excl]
    found: list[tuple[int, int, dict]] = []
    for si, sent in enumerate(_sentences(text)):
        if not _ASK.search(sent):
            continue
        spans: list[tuple[int, int, dict]] = []
        for d in entries:
            best = None
            for kw in d["mots_cles"]:
                k = _norm(kw)
                for m in re.finditer(r"(?<![a-z])" + re.escape(k) + r"(?![a-z])", sent):
                    if best is None or (m.end() - m.start()) > (best[1] - best[0]):
                        best = (m.start(), m.end())
            if best:
                spans.append((best[0], best[1], d))
        # une expression contenue dans une plus longue (« vitesse de la reaction »
        # dans « vitesse volumique de la reaction ») ne compte pas
        for s, e, d in spans:
            inside = any((s2 <= s and e <= e2) and (e2 - s2) > (e - s) for s2, e2, d2 in spans
                         if d2["concept"] != d["concept"])
            if not inside:
                found.append((si, s, d))
    out, seen = [], set()
    for _, _, d in sorted(found, key=lambda x: (x[0], x[1], entries.index(x[2]))):
        if d["concept"] in seen:
            continue
        seen.add(d["concept"])
        out.append(d)
    return out
