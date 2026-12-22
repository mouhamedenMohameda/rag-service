## Exercice 1
@fig 1 p1 84,220,234,316 | Pédigrée de la famille | 1-L'allèle
@lire (Tableau du sujet : items en lignes, réponses a, b, c en colonnes.) =>
@lire (Tableau du sujet : items en lignes, réponses a, b en colonnes.) =>
@note Corrigé BacUp, non officiel (aucun corrigé trouvé).
@calc Eq(Rational(1,20)*Rational(2,3)*Rational(1,4), Rational(1,120))
**A.**

**1.** **Réponse a.** Les parents 1 et 2 sont sains et leur fille 3 est malade : l'allèle est récessif. S'il était porté par X, le père 1 aurait donné un X normal à sa fille, qui serait saine. Il est donc **autosomique**.

**2.** **Réponse b.** Le fœtus n'est malade que si ses deux parents sont hétérozygotes :
- la femme 5 vient de la population : 1/20 ;
- l'homme 4 est sain, avec deux parents hétérozygotes : 2/3 ;
- deux parents hétérozygotes ont un enfant malade avec une probabilité de 1/4.

Le risque est $\dfrac{1}{20} \times \dfrac{2}{3} \times \dfrac{1}{4} = \dfrac{1}{120}$.

**B.**

**1.** **Réponse a.** Le père n'a que A1. Si le gène était autosomique, tous ses enfants auraient A1. Or le fils n'a que A2 : il n'a reçu que l'allèle de sa mère. Le gène est **porté par X**.

**2.** **Réponse b.** La mère a donné A2 à son fils et A1 à la fille qui n'a que A1 : elle est **hybride**, A1//A2.

**3.** **Réponse a.** La fille qui n'a que A1 est saine : A1 est l'allèle normal et A2 l'allèle de la maladie. La mère, hybride, est malade : la maladie est **dominante**.

**4.** **Réponse b.** L'allèle de la maladie est **A2**.

## Exercice 2
@note Corrigé BacUp, non officiel (aucun corrigé trouvé). Question 5 : sans crossing-over chez le mâle, comme toujours chez la drosophile.
@calc Eq(Rational(1,8)+Rational(1,8), Rational(1,4))
@calc Eq(Rational(3,8)*Rational(1,2)*240, 45)
@calc Eq(Rational(1,8)*Rational(1,2)*240, 15)
@calc Eq(45+90+45+4*15, 240)
@calc Eq(90+15+15, 120)
**1. a)**
- **A × B** : pour G1, on a 3/4 [G] et 1/4 [g] ; pour G2, 1/2 [N] et 1/2 [n]. Le produit donne 3/8, 3/8, 1/8 et 1/8, comme observé. G1 et G2 sont **indépendants**.
- **C × D** : c'est un croisement avec un double récessif. Quatre phénotypes en proportions inégales, deux à deux égales : G1 et G3 sont **liés**, avec crossing-over.

**b)**

| Lignée | A | B | C | D |
|---|---|---|---|---|
| Génotype | $\dfrac{G}{g}\ \dfrac{N}{n}$ | $\dfrac{G}{g}\ \dfrac{n}{n}$ | $\dfrac{G\,r}{g\,R}$ | $\dfrac{g\,r}{g\,r}$ |

Pour C, les phénotypes les plus nombreux, [Gr] et [gR], sont les types parentaux : C est hybride avec les allèles dominants sur deux chromosomes différents. C est une femelle, car le mâle ne fait pas de crossing-over.

**2.**

| Lignée | Gamètes |
|---|---|
| A | GN 1/4 ; Gn 1/4 ; gN 1/4 ; gn 1/4 |
| B | Gn 1/2 ; gn 1/2 |
| C | Gr 3/8 ; gR 3/8 ; GR 1/8 ; gr 1/8 |
| D | gr 100 % |

**3.** Croisement A × B :

| | GN 1/4 | Gn 1/4 | gN 1/4 | gn 1/4 |
|---|---|---|---|---|
| Gn 1/2 | [GN] 1/8 | [Gn] 1/8 | [GN] 1/8 | [Gn] 1/8 |
| gn 1/2 | [GN] 1/8 | [Gn] 1/8 | [gN] 1/8 | [gn] 1/8 |

Total : 3/8 [GN], 3/8 [Gn], 1/8 [gN], 1/8 [gn].

Croisement C × D :

| | Gr 3/8 | gR 3/8 | GR 1/8 | gr 1/8 |
|---|---|---|---|---|
| gr 100 % | [Gr] 3/8 | [gR] 3/8 | [GR] 1/8 | [gr] 1/8 |

**4.** Les recombinés font $\dfrac{1}{8} + \dfrac{1}{8} = 25\ \%$ : la distance entre G1 et G3 est de **25 cM**. La carte comporte deux chromosomes : l'un porte G1 et G3, à 25 cM l'un de l'autre, l'autre porte G2.

**5.** La femelle donne Gr 3/8, gR 3/8, GR 1/8 et gr 1/8. Le mâle, sans crossing-over, donne Gr 1/2 et gR 1/2.

| ♂ \ ♀ | Gr 3/8 | gR 3/8 | GR 1/8 | gr 1/8 |
|---|---|---|---|---|
| Gr 1/2 | Gr//Gr [Gr] 45 | Gr//gR [GR] 45 | GR//Gr [GR] 15 | Gr//gr [Gr] 15 |
| gR 1/2 | Gr//gR [GR] 45 | gR//gR [gR] 45 | GR//gR [GR] 15 | gR//gr [gR] 15 |

- **Génotypes** : 90 Gr//gR, 45 Gr//Gr, 45 gR//gR, puis 15 de chacun des quatre autres (GR//Gr, GR//gR, Gr//gr, gR//gr).
- **Phénotypes** : **120 [GR], 60 [Gr], 60 [gR]** et aucun [gr].

## Exercice 3
@fig 1 p2 562,334,822,456 | Événements E1 et E2, repères 1 à 6 | 1-Nommez
@note Corrigé BacUp, non officiel (aucun corrigé officiel trouvé). Légende du document et état des femmes Y et Z conformes au corrigé du manuel Essebil (SN 7D et C, tome 2).
**A.**

**1.** Courbe : temps en abscisse, épaisseur en ordonnée. Elle part de 6 mm au 1er jour, descend à 2 mm au 5ème jour, remonte à 5 mm au 15ème jour et à 8 mm au 27ème jour, puis redescend à 6 mm au 28ème jour.

**2.**
- **J10** (environ 3 mm) : phase proliférative. L'endomètre se reconstruit, ses glandes sont droites et courtes. Il est sous l'action des **œstrogènes**.
- **J26** (près de 8 mm) : phase sécrétoire. L'endomètre est épais, ses glandes sont sinueuses et sécrètent, ses artérioles sont spiralées (dentelle utérine). Il est sous l'action de la **progestérone** et des œstrogènes du corps jaune.

**3.**
- **Femme Y** : non. Son endomètre reste mince, près de 1 mm, sans variation. Les hormones ovariennes manquent : elle est probablement **ménopausée** (ou sans ovaires).
- **Femme Z** : oui. Son endomètre passe de 5 à 2 mm au début du cycle, puis s'épaissit un peu moins que chez X. Elle prend probablement une **pilule combinée**.

**4.**

| Femme | Rétrocontrôle au 13ème jour | Justification |
|---|---|---|
| X | **positif** | le follicule mûr sécrète beaucoup d'œstradiol, ce qui déclenche le pic de LH |
| Y | **aucun** (rétrocontrôle négatif levé) | les ovaires ne sécrètent plus d'hormones ; FSH et LH sont élevées |
| Z | **négatif** | les hormones de la pilule freinent le CHH ; il n'y a pas de pic de LH |

**B.**

**1.** E1 est l'**ovulation**, E2 la **menstruation**.

**2.** 1 = ovocyte II entouré de la corona radiata ; 2 = follicule rompu ; 3 = granulosa ; 4 = thèques ; 5 = endomètre, dont la partie superficielle se détache ; 6 = myomètre.

**3. a)** X est le **corps jaune**.

**b)** Sans fécondation, le corps jaune régresse en fin de cycle. La progestérone et les œstrogènes chutent, la couche fonctionnelle de l'endomètre n'est plus maintenue et se détruit : c'est la menstruation.

**4.** **Non.** Les hormones de la pilule combinée exercent un rétrocontrôle négatif permanent : sans pic de LH, il n'y a pas d'ovulation.

**C.**

**1.** Une **procréation médicalement assistée**, après des examens pour trouver la cause : insémination artificielle, ou fécondation in vitro et transfert d'embryon (FIVETE) si les trompes sont bouchées.

**2.** Une **contraception** efficace et durable, comme la pilule, l'implant ou le stérilet : le couple est encore fertile et a déjà 9 enfants.

**3.** **Aucune méthode** : à 70 ans, la femme est ménopausée et n'ovule plus.

## Exercice 4
@fig 1 p2 500,616,860,778 | Circuit neuronique : neurones N1 et N2, motoneurone M, oscilloscopes O1 et O2 | 1-Nommez
@note Corrigé BacUp, non officiel (aucun corrigé officiel trouvé). Potentiel de repos pris à −70 mV, comme l'indique la question 4. Même hypothèse retenue à la question 4.3 dans le manuel Essebil (SN 7D et C, tome 2).
@calc Eq(-52 - (-70), 18)
@calc Eq(-75 - (-70), -5)
**1.**
- **S1** : la ddp passe de −70 à −52 mV. C'est une dépolarisation, un **PPSE** de 18 mV. La synapse N1-M est **excitatrice**.
- **S2** : la ddp passe de −70 à −75 mV. C'est une hyperpolarisation, un **PPSI** de 5 mV. La synapse N2-M est **inhibitrice**.

**2.** Dans les deux cas, O2 enregistre le **potentiel de repos**, −70 mV. Le PPSE n'atteint pas le seuil et ne déclenche pas de potentiel d'action. Les potentiels postsynaptiques sont **locaux** : ils ne se propagent pas le long de l'axone.

**3.** À la synapse N2-M :
- le potentiel d'action arrive à la terminaison de N2 ;
- les canaux à Ca²⁺ s'ouvrent et le Ca²⁺ entre dans la terminaison ;
- les vésicules libèrent le neurotransmetteur dans la fente (exocytose) ;
- le neurotransmetteur se fixe sur les récepteurs de la membrane de M ;
- des canaux à Cl⁻ (ou à K⁺) s'ouvrent : la membrane s'hyperpolarise (PPSI) ;
- le neurotransmetteur est détruit ou recapté.

**4.1.** La substance X **bloque la transmission** à la synapse N1-M : la stimulation S1 ne donne plus de PPSE.

**4.2.**
- **Hypothèse 1** : X agit sur la terminaison de N1 et empêche la libération du neurotransmetteur.
- **Hypothèse 2** : X se fixe sur les récepteurs de M et empêche le neurotransmetteur d'agir.

**4.3.** La radioactivité est très forte en N1, faible dans la fente et nulle sur M. X se fixe donc sur l'élément présynaptique et non sur les récepteurs de M : l'**hypothèse 1** est la plus probable.
