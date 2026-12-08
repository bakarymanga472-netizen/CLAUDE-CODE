---
type: dossier
projet: imprimante-maisons
statut: avant-projet
maj: 2026-12-08
tags: [imprimante-3d, construction, brevets, ingenierie]
---

# Bâtisseuse B1 : avant-projet d'une imprimante à maisons sur rails

_Nom de travail. Rédigé le 2026-12-08. Avant-projet d'ingénieur : chiffres de dimensionnement **estimés**, à valider par des essais. Ce n'est **pas** un avis juridique sur les brevets._

## 1. Le verdict d'abord
- **Imprimer les murs n'est pas le goulot.** Une imprimante commerciale imprime les murs d'une maison en 1 à 3 jours. Ce qui prend du temps, c'est la fondation, la toiture, le second œuvre et la réception. Exemple : en Irlande, murs imprimés en 12 jours, projet complet en 132 jours ouvrés ([source](https://bigthink.com/the-present/3d-printed-house/)). L'objectif de 20 jours se gagne surtout sur l'**organisation du chantier**, pas sur la machine.
- **Une machine « qui ne bloque pas » face aux brevets se conçoit, mais ne se garantit pas sans un conseil en propriété industrielle (CPI).** Le premier risque identifié est réel : ICON détient en Europe un brevet actif sur un portique roulant sur des rails fixés à la fondation (EP3898144B1). La conception ci-dessous l'évite sur trois points indépendants (section 4).
- **Le vrai mur est l'assurance.** En France, pas d'assurance décennale sans évaluation du procédé par le CSTB (ATEx, puis Avis Technique). C'est ce qu'ont dû obtenir XtreeE et Viliaprint à Reims ([Plurial Novilia](https://www.plurial-novilia.fr/sites/default/files/presse/alertemediaplurialnovilia-atexviliaprint.pdf)).
- **Ne publie rien sur la machine** (TikTok, réseaux) avant d'avoir déposé ce qui est brevetable : une divulgation publique détruit la nouveauté.

## 2. Ce qui existe déjà
| Fabricant | Machine | Architecture | Déplacement | Prix public | Ce qu'on retient |
|---|---|---|---|---|---|
| XtreeE (France) | Bras ABB + tête xHEAD | Robot 6 axes | Fixe ou plateforme | Sur devis | 11 familles de brevets, surtout sur la tête : injection d'adjuvant en ligne, lissage actif, coloration, fibres, mesure laser du cordon. ATEx obtenue ([xtreee.com](https://www.xtreee.com/innovation/)) |
| COBOD (Danemark) | BOD2 / BOD3 | Portique modulaire | BOD3 : **voie au sol continue**, plusieurs maisons d'affilée | BOD2 à partir de 400 000 $ | 250 mm/s maximum, couche jusqu'à 75 mm, axe Y illimité ([COBOD](https://cobod.com/technology/3d-construction-printers/bod3/)). Ta « route » existe déjà chez eux |
| ICON (États-Unis) | Vulcan, Phoenix, Titan (2027) | Portique, puis bras sur grue | Rails sur la dalle | Non publié | Brevets sur le portique sur rails (US et Europe) |
| Constructions-3D (France) | MaxiPrinter | Polaire (flèche et fléchette sur mât) | Mât repositionnable | À partir d'environ 519 000 à 570 000 $ selon les sources | Zone de travail circulaire d'environ 12 m ([docs](https://docs.studio.constructions-3d.com/supported-machines/maxiprinter/)) |
| CyBe (Pays-Bas) | CyBe RC | Bras sur **chenilles** | Autonome | À partir de 195 000 € départ usine | La moins chère des machines mobiles ([CyBe](https://cybe.eu/faq/faq-i-want-to-buy-a-printer/)) |
| Apis Cor (États-Unis) | Imprimante polaire | Flèche télescopique rotative | Posée dans la maison | Non publié | Brevets US sur la rotation et le mât télescopique |

Délais réels constatés : ViliaSprint² à Reims, 12 logements imprimés en 34 jours ouvrés, puis plusieurs mois de second œuvre ([New Atlas](https://newatlas.com/architecture/viliasprint2-europe-largest-3d-print-apartment/)) ; Australie, murs en 18 h d'impression, maison finie en 5 mois.

## 3. Le cahier des charges
- Maisons de plain-pied jusqu'à 12 m de large et 3 m de mur (R+1 en version 2).
- Déplacement facile d'un lot à l'autre : **une voie de roulement**, la « route » que tu as demandée.
- **20 jours sur site** par maison, hors permis de construire et études.
- Matériau du commerce, sans technologie brevetée par des tiers.
- Marquage CE possible : directive Machines 2006/42/CE, puis règlement (UE) 2023/1230, applicable dès le 20 janvier 2027 ([OSHA](https://osha.europa.eu/fr/legislation/directive/regulation-20231230eu-machinery)).

## 4. Brevets : ce qui bloque, et comment l'éviter
Les brevets sont **territoriaux** : un brevet américain ne s'applique pas en France, un brevet européen oui (pour la France, un brevet européen délivré s'applique sans traduction, sous réserve des annuités payées). Statuts lus sur Google Patents et l'Office européen des brevets le 2026-12-08, **à confirmer par un CPI**.

| Brevet | Titulaire | Ce qu'il protège | Statut | Comment on l'évite |
|---|---|---|---|---|
| **EP3898144B1** | ICON | Portique avec **rails montés sur la fondation**, entraînement **pignon-crémaillère**, **pont qui monte et descend** sur les montants | Actif, fin prévue 2038 | 1) Voie posée **au sol sur traverses, hors de la dalle** ; 2) roues motrices **à adhérence**, sans crémaillère ; 3) **pont à hauteur fixe**, la tête monte sur un mât télescopique. Il suffit d'un élément absent pour sortir de la revendication 1 ; trois éléments absents réduisent le risque d'équivalence |
| US12540468B2 | ICON | Rails montés sur une dalle préformée + portique | Actif (US seulement) | Même solution (voie hors dalle). Ne concerne que les États-Unis |
| US12558809B2 (EP4086064A1 retiré) | ICON | Rails à **ergot et rainure d'alignement** + chaîne porte-câbles dans les tours | Actif aux US, **retiré en Europe** | Joints de rails par **éclisses boulonnées**, la technique ferroviaire du XIXe siècle |
| EP3898145B1 | ICON | Découpage en « tranche maîtresse » avec fenêtres ouvertes | Actif | Trancheur standard, sans cette méthode |
| EP4000834B1 | ICON | Profilomètre qui mesure la dalle et ajoute des **sous-couches** de rattrapage | Actif | Dalle plane (talochée au laser) ; pas de sous-couches générées à partir d'une mesure |
| EP4419299B1 / US12485573B2 | COBOD et Université du Danemark du Sud | Anti-collision par **modèle 3D de l'ouvrage mis à jour pendant l'impression** | Actif | Portique où la tête reste toujours au-dessus de l'ouvrage, avec des butées physiques et logicielles simples, sans jumeau numérique de collision |
| WO2023138740, EP4466127A1 | COBOD | Ajout d'**adjuvant entre la pompe et la trémie** de la tête | Demande en cours | **Mortier monocomposant (1K)** du commerce, sans injection en ligne |
| 7 familles XtreeE | XtreeE | Tête intelligente : injection d'adjuvant, **lissage actif à la buse**, recoloration, mesure laser de la largeur du cordon, retardateur | Actifs (9 familles délivrées) | Pas d'injection, pas de lissage actif ; au besoin des truelles **passives** (enseignées dès 1996 par le Contour Crafting, dont plusieurs brevets ont expiré) ; un simple capteur de hauteur |
| EP3431172B1 | Titulaire non vérifié | Buse avec malaxeur actif pour accélérateur | À vérifier | Mortier 1K, sans malaxeur dans la buse |
| US10780637B2, US10857694B2 | Apis Cor | Imprimante polaire rotative, mât télescopique à diagonales | Actifs (US) | Architecture différente (portique) |
| **EP4041509B1** (FR3101805B1) | Saint-Gobain Weber et Isover | Murs imprimés à **voiles rompus** (renforts qui ne touchent pas la paroi opposée) et cavité isolée | Délivré le 2025-01-15, actif en France | Voiles **traversants** espacés + attaches (voir [materiaux.md](materiaux.md)) |
| **EP4179171B1** (FR3112356B1) | Saint-Gobain Weber France | Mousse ajoutée au mortier **pendant son transport** vers la tête, pour imprimer des parties isolantes | Délivré le 2024-09-11, actif | Pas de moussage en ligne ; isolant **coulé** dans la cavité |
| FR3073170B1 | XtreeE | **Second robot** qui tient une pièce pendant qu'on imprime autour | Délivré (2020) | Attaches enfoncées à la main dans le cordon frais |

**Domaine libre utile** : l'idée générale d'un portique sur rails qui imprime une maison est publiée depuis les travaux de Behrokh Khoshnevis (Contour Crafting, années 1990-2000). Elle ne peut plus être brevetée en tant que telle. Certains de ses brevets ont expiré, par exemple US7814937 (« Deployable contour crafting », expiré en 2022 faute d'annuités) ([Google Patents](https://patents.google.com/patent/US7814937)).

**Ce qu'on peut breveter nous-mêmes**, si une recherche d'antériorité le confirme :
- la voie « chenille » : on reprend les modules de voie à l'arrière pour les reposer à l'avant, avec un wagonnet porte-modules ;
- la voie qui devient l'allée ou la terrasse définitive du lot ;
- la synchronisation des deux jambes à adhérence avec un repère absolu le long de la voie.

En attendant, fais une **enveloppe e-Soleau** à l'INPI pour dater tes idées. Elle prouve une date ; ce n'est pas un brevet.

## 5. La machine proposée : Bâtisseuse B1
Voir la maquette 3D interactive (lien dans `contexte.md`).

| Ensemble | Solution | Pourquoi |
|---|---|---|
| Voie (« route ») | Rail ferroviaire léger sur traverses, posé sur grave compactée, **hors de la dalle** ; modules de 6 m réutilisables, joints par éclisses | Déplacement facile d'un lot à l'autre ; évite EP3898144B1 ; technologie connue et peu chère |
| Jambes | 2 jambes en A, chacune sur 2 bogies à **roues motrices à adhérence** (moteurs-réducteurs, freins à manque de courant) | Pas de crémaillère ; franchit les joints de rails |
| Repérage | Règle magnétique ou codeur absolu le long de la voie, et synchronisation électronique des 2 jambes | Précision de l'ordre du millimètre sans crémaillère (à confirmer par essai) |
| Pont | Poutre-caisson de 16 m, **à hauteur fixe** (environ 5,4 m sous la poutre), 13,7 m libres entre les jambes | Rigide et simple ; évite le pont mobile verticalement |
| Chariot et axe Z | Chariot sur le pont (axe X), **mât télescopique** d'environ 3 m de course qui porte la tête | Z sur la tête et non sur le pont |
| Tête | Buse rectangulaire 50 × 20 mm, sans malaxeur ni injection ; truelles passives en option | Évite les brevets de tête (XtreeE, COBOD) |
| Matériau | Mortier 1K prêt à gâcher, malaxeur et pompe à vis (1 à 3 m³/h) sur un **wagonnet qui suit le portique** sur la même voie | Logistique simple ; pas d'adjuvant en ligne |
| Commande | Automate industriel ou commande numérique, code G, trancheur standard, capteur de hauteur de couche | Robuste, sans les méthodes brevetées |
| Sécurité | Scrutateurs laser de sécurité aux jambes, arrêts d'urgence, zone balisée, analyse de risques CE | Obligatoire pour vendre ou louer la machine |
| Options | Bâche de protection pluie et soleil sur le pont ; potence pour poser linteaux et armatures | Moins de jours perdus à cause de la météo |

### Dimensionnement (estimations)
Hypothèses : maison de plain-pied de 100 m² (10 × 10 m). Seuls les 40 m de **murs extérieurs** sont imprimés, en double peau avec entretoise en zigzag, plus 10 m de murs porteurs intérieurs. Les cloisons sont en plaques de plâtre.
- Chemin de buse par couche : 40 × 3,2 + 10 × 2 ≈ **148 m**.
- Couches de 20 mm pour 2,6 m de mur : **130 couches**, soit environ **19 km** de cordon.
- À 150 mm/s de moyenne (le maximum des machines du marché est de 250 mm/s) : environ **36 h d'impression**, soit 2 jours en 2 postes.
- Une couche toutes les 16 minutes environ, soit environ 75 mm par heure : faisable avec un bon mortier 1K, **à valider** par des essais de constructibilité (risque d'effondrement des premières couches si on va trop vite).
- Volume : cordon de 50 × 20 mm, soit environ **19 m³ de mortier** (environ 42 t) ; débit moyen environ 0,5 m³/h, donc une petite pompe suffit.
- Murs extérieurs : double peau remplie d'isolant, pour respecter la RE2020. Le béton seul n'isole pas. Le choix du mur est détaillé dans [materiaux.md](materiaux.md) : retenir des **voiles traversants espacés de 1,5 m avec des attaches**, et pas les voiles rompus, qui sont brevetés par Saint-Gobain (EP4041509B1).

### Ce que la machine sait faire, et ce qu'elle ne fait pas
- **Elle imprime** :
  - les murs extérieurs porteurs en double peau, avec une cavité à remplir ;
  - les murs intérieurs porteurs, les murs courbes ;
  - les réservations pour fenêtres, portes et gaines ;
  - les coffrages perdus de poteaux et de chaînages.
- **Entre deux maisons, elle sait aussi imprimer** des murs de clôture, des murets et petits soutènements, des abris et garages, des bancs et jardinières. Ce sont des revenus en plus.
- **Avec des options** :
  - une potence sur le pont pour poser les linteaux et les armatures ;
  - un second tuyau pour couler l'isolant ;
  - une bâche contre la pluie.
- **Elle ne fait pas** : la toiture (préfabriquée), les menuiseries, l'électricité et la plomberie, les finitions.

### Le R+1 (maison à étage) : oui, avec un « kit étage »
Précédents :
- maison de deux étages à Beckum, en Allemagne, imprimée par PERI avec une imprimante COBOD (murs à trois parois remplis d'isolant) ([3D Natives](https://www.3dnatives.com/en/the-first-3d-printed-residential-building-300920205/)) ;
- Phoenix d'ICON, conçue pour des bâtiments jusqu'à 27 pieds, soit environ 8 m ([Dezeen](https://www.dezeen.com/2024/03/12/icon-phoenix-3d-printer-multi-story-structures/)) ;
- ViliaSprint² à Reims, en R+2.

Comment la B1 le fait :
1. Elle imprime le rez-de-chaussée comme une maison de plain-pied, puis coule le chaînage haut.
2. On pose un **plancher bois préfabriqué** (sec, léger, rapide), avec la potence ou une grue.
3. On **rehausse le portique** : des modules de jambe de 3 m sont boulonnés entre les bogies et les jambes en A, en une demi-journée à la grue. Le pont reste fixe pendant l'impression : c'est une rehausse entre deux phases, pas un axe qui bouge en cours d'impression. Ce point est à faire confirmer par un CPI au regard d'EP3898144B1.
4. Elle imprime l'étage, avec la même course de mât d'environ 3 m.

Points d'ingénierie à traiter :
- **vent** sur un portique plus haut : lest sur les bogies, pinces de rail en impression ;
- **chaînages** horizontaux à chaque niveau, armatures verticales dans les noyaux aux angles et autour des ouvertures ;
- **séisme** selon la zone (Eurocode 8) ;
- un bureau d'études structure est **obligatoire**.

Le banc numérique montre que la compression dans les peaux reste plus de 50 fois sous la résistance du mortier en R+1. Ce n'est donc pas la compression qui limite.

Délai : compter environ **36 h d'impression par niveau** et 5 à 8 jours de plus sur site pour une maison à étage. La cible de 20 jours n'est pas réaliste pour un R+1 : plutôt 25 à 28 jours (estimation).

### Déplacer la machine : les options comparées (2026-12-08)
| Option | Exemples existants | Entre deux lots | Préparation du sol | Précision | Transport entre chantiers | Brevets | Verdict |
|---|---|---|---|---|---|---|---|
| **Rails au sol** (B1 actuelle) | COBOD BOD3 | Roule sur sa voie, lots **en ligne** seulement | Voie sur traverses, à poser puis reprendre | Très bonne | 2 à 3 semi-remorques et un montage | EP3898144B1 (ICON) contourné | Bon pour une longue rangée de lots |
| **Portique automoteur sur pneus** (proposition B2) | Coral « Navigator » (bras sur roues) ; grues portiques sur pneus des ports | Roule seul sur la **voirie provisoire**, peut tourner et aller en crabe | 2 **longrines béton par lot**, qui deviennent l'allée ou la terrasse | À prouver (objectif ±5 mm avec guidage par station totale robotisée, HYP) | Modules de moins de 2,55 m de large, donc sans convoi exceptionnel | Caterpillar US11988324B2 (cadre en U + roues, US, demande PCT à vérifier en Europe) ; US11674321 (portique géolocalisé, US, à vérifier) | **Le plus souple** ; à valider sur un démonstrateur |
| **Bras robot sur chenilles** | CyBe RC (195 000 €), Apis Cor (1,3 t), ICE Coral « Rover » (560 000 $) | Se déplace seul, tout terrain | Aucune | Bonne, mais il faut **6 à 10 repositionnements** par maison (portée de 2,7 à 5 m) | 1 camion, prêt en moins de 2 h | Nombreux (X-Hab US20250236013…) | À **acheter** plutôt qu'à construire ; plain-pied surtout |
| **Flèche sur camion** | Putzmeister INSTATIQ P1 : flèche de 26 m, prêt en moins d'1 h | Roule sur la route | Aucune | Moyenne (flèche souple) | Aucun : c'est un camion | Putzmeister | Rapide à déplacer, mais cher et moins précis |
| **Préfabrication foraine** | XtreeE (usines partenaires) | La machine ne bouge pas : on livre des panneaux | Grue de pose | Très bonne (en atelier) | Camions de panneaux | XtreeE | Autre modèle d'entreprise |

Sources : [Coral 3DCP (prix, mobilité)](https://www.coral3dcp.com/storage/app/media/downloads/coral-3dcp-brochure-and-pricing-usa.pdf), [revue Springer 2026 sur l'impression fixe ou mobile](https://link.springer.com/article/10.1007/s00170-026-18751-w), [Caterpillar US11988324B2](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11988324), [US11674321](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11674321), [X-Hab US20250236013](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/20250236013).

**« Mettre des routes » : oui, et c'est souvent déjà prévu.**
- Dans un lotissement, la voirie se fait habituellement en deux phases : une voirie provisoire avant les maisons, la voirie définitive après. Une machine sur pneus peut rouler dessus d'un lot à l'autre. C'est à confirmer avec le lotisseur pour chaque opération.
- Sur un terrain isolé : plaques de roulage louées 1,50 à 3,80 € par plaque et par jour, ou chemin en gravier stabilisé à 40 à 60 €/m² ([HelloPro](https://conseils.hellopro.fr/quel-budget-prevoir-pour-un-chemin-d-acces-provisoire-de-chantier-6761.html)).
- **L'idée qui fait économiser** : la « route » dont la machine a besoin sur le lot, ce sont **deux longrines en béton coulées avec la dalle, qui deviennent ensuite l'allée de garage ou la terrasse**. Rien n'est jeté, rien n'est à démonter.

**Transport entre chantiers** : au-delà de 2,55 m de large, c'est un convoi exceptionnel, avec une autorisation du préfet ; la 1re catégorie va jusqu'à 3 m ([service-public](https://entreprendre.service-public.gouv.fr/vosdroits/F23661)). Il faut donc concevoir les modules en moins de 2,55 m de large et moins de 13,6 m de long (plateau de semi-remorque). Exemple : le pont en deux moitiés de 8 m, des jambes repliables, des goupilles de montage rapides.

**Les améliorations de mobilité proposées pour B2** :
1. 4 bogies à roues orientables à 90° (marche en crabe pour changer de rangée) ;
2. vérins de calage et inclinomètres pour se mettre de niveau seule ;
3. guidage par station totale robotisée, la technique des machines à coffrage glissant des routes, connue depuis longtemps ;
4. wagon pompe et silo attelé ;
5. modules transportables sans convoi exceptionnel ;
6. motorisation électrique, sur le réseau du chantier ou sur batteries.

Le point à prouver avant tout : la **précision en impression sur roues**. C'est l'essai n°1 du démonstrateur à l'échelle 1/4.

### Au moins 2 étages : toutes les possibilités, et la meilleure (2026-12-08)
Demande : la machine doit construire **au minimum 2 étages**. Je l'ai interprété comme rez-de-chaussée + 2 étages (R+2, environ 9 m de murs). Ce choix couvre aussi le R+1.

| Façon | Exemple réel | Hauteur | Vitesse sur site | Verdict |
|---|---|---|---|---|
| **Cadre à 4 tours, pont qui monte le long des tours** | COBOD BOD2 : maison Kamp C (Belgique) de 8 m, imprimée d'une seule pièce, une couche toutes les 8 min, enveloppe en environ 3 semaines ([Dezeen](https://www.dezeen.com/2020/12/22/kamp-c-completes-two-storey-house-3d-printed-one-piece-onsite/)) ; immeuble ViliaSprint² en R+2 | 8 à 12 m | La plus rapide des solutions éprouvées : ni rehausse, ni déplacement entre niveaux | **Retenue (B3)** |
| Portique rehaussé à chaque étage | Notre B1 avec le kit étage | Sans limite | Environ une demi-journée perdue par rehausse (estimation) | Écartée |
| Bras sur flèche | ICON Titan, 899 000 $, 8,2 m, livraison 2027 ([all3dp](https://all3dp.com/4/icons-899k-titan-construction-printer-puts-multistory-construction-in-your-hands-shipping-2027/)) | 8,2 m | Annoncée à 16 pouces/s, non vérifiée | R+1 seulement, achat aux États-Unis |
| Flèche sur camion | Putzmeister INSTATIQ P1 : portée de 26 m, couches de 10 cm × 30 cm, 10 cm/s, montage en 90 min ([Putzmeister](https://bauma.putzmeister.com/instatiq)) | Portée de 26 m | Très rapide à installer | Gros cordons, prix non publié |
| Petite imprimante posée à chaque étage | Apis Cor, Dubaï : 9,5 m, imprimante déplacée à la grue, planchers préfabriqués ([Dezeen](https://dezeen.com/2019/12/22/apis-cor-worlds-largest-3d-printed-building-dubai/)) | Sans limite | Lente (beaucoup de déplacements) | Écartée |
| Bras sur chenilles | CyBe RC, Apis Cor | Environ 3 à 4 m | 6 à 10 repositionnements par niveau | Plain-pied |
| Robots grimpants | Projets de recherche (université de l'Illinois, Espagne) | Théoriquement sans limite | Non démontrée | Trop tôt |
| Robot à câbles | Brevet XtreeE | Grande | Non démontrée sur une maison | Breveté et pas mûr |
| Éléments imprimés en usine, posés à la grue | Tour Tor Alva, 30 m, en Suisse | Sans limite | Pose en quelques jours | Autre métier (usine et transport) |

**Décision : Bâtisseuse B3.** C'est un cadre à 4 tours modulaires sur roues orientables, avec des vérins de calage :
- **les tours** sont faites de modules de 3 m : 6 m pour un plain-pied, 9 m pour un R+1, 12 m pour un R+2 ;
- **les mouvements** : deux poutres latérales montent le long des tours (axe vertical), un pont roule sur ces poutres, et un chariot porte la tête ;
- **le déplacement** : la machine roule entière d'un lot à l'autre, puis **imprime à l'arrêt**, calée sur ses vérins, avec la même précision qu'une BOD2 ;
- **le chantier** : elle roule sur des bandes de béton qui deviennent l'allée et la terrasse, ou sur des plaques de roulage.

**Brevets à surveiller pour B3** :
- EP3898144B1 (ICON) : sans objet, puisqu'il n'y a plus de rails ;
- Caterpillar US11988324B2 : il vise un cadre en U fermé par une traverse et monté sur roues. B3 n'a **pas de traverse fixe**, seulement deux poutres indépendantes reliées par le pont mobile. Le brevet est délivré aux États-Unis ; une demande internationale existe, il faut vérifier si elle est entrée en Europe ;
- US11674321 : à vérifier ;
- un éventuel brevet COBOD sur le cadre à tours : rien trouvé, à confirmer par un CPI.

**Comment aller plus vite** (estimations) :
- couches de 3 cm à 200 mm/s : **environ 18 h d'impression par niveau**, au lieu de 36 h avec des couches de 2 cm à 150 mm/s ;
- **2 chariots** sur le pont : environ 9 h par niveau (brevets à vérifier) ;
- plancher bois préfabriqué posé à la grue : environ 1 jour par niveau ;
- maison R+2 complète : **environ 28 à 32 jours sur site**. Les 20 jours restent l'objectif pour un plain-pied.

**Points à étudier pour B3** :
- stabilité au vent d'une machine de 12 m, à l'arrêt (vérins, lest) et en déplacement (rouler seulement par vent faible, avec les poutres en bas) ;
- démontage pour la route : tours en modules de 3 m, poutres et pont en tronçons de moins de 13,6 m de long et 2,55 m de large, donc environ 3 semi-remorques. Montage en environ 1 jour à la grue (estimation) ;
- structure R+2 : chaînages à chaque niveau, armatures verticales, séisme. Bureau d'études obligatoire.

## 6. Planning d'une maison en 20 jours sur site
Le principe : une **ligne de production** le long de la voie. Chaque lot est à une étape différente ; l'imprimante passe d'un lot à l'autre pendant que les équipes finissent les maisons précédentes.

| Jours | Lot N | Remarque |
|---|---|---|
| J1 à J3 | Implantation, terrassement, réseaux enterrés, fondation et dalle | La voie est déjà posée (lotissement) |
| J4 à J7 | Durcissement de la dalle | L'imprimante travaille sur le lot précédent |
| J8 à J9 | **Impression des murs** (environ 36 h) | Gaines et réservations posées pendant l'impression |
| J10 à J11 | Armatures et coulage des noyaux, chaînage, linteaux | |
| J11 à J13 | Charpente et toiture **préfabriquées**, menuiseries | Pas de toiture faite sur place |
| J13 à J18 | Électricité, plomberie, doublages, plâtre sec, sols | Second œuvre **à sec** (pas de chape humide qui doit sécher) |
| J19 à J20 | Finitions, raccordements, nettoyage, réception | |

Rythme visé : **1 maison tous les 3 à 4 jours** une fois la ligne lancée. 20 jours, c'est une cible ambitieuse : je n'ai trouvé aucune maison imprimée **et finie** en 20 jours qui soit vérifiée.

## 7. Feuille de route
1. **Avant tout achat**, environ 3 mois :
   - recherche de liberté d'exploitation par un CPI sur la conception de la section 5 ;
   - e-Soleau ;
   - rendez-vous avec le CSTB sur le parcours ATEx ;
   - devis des fabricants (CyBe, COBOD, Constructions-3D) pour comparer avec « construire notre machine ».
2. **Démonstrateur réduit** (portique de 4 m) : tester la voie, l'entraînement à adhérence, la synchronisation et le mortier 1K, et imprimer des murs d'essai.
3. **Prototype B1 à l'échelle 1** : une première maison-témoin, avec un bureau de contrôle (Socotec, Bureau Veritas…).
4. **ATEx, puis assurance**, ensuite les premières ventes, puis une **ligne de lotissement**.

**Coût** : je n'ai pas de chiffre fiable pour un prototype maison. L'ordre de grandeur est de l'ingénierie sur 1 à 2 ans, plus de l'acier, des motorisations, une pompe et une commande. Une machine du commerce coûte de 195 000 € à environ 570 000 $. Si ton but est de **construire des maisons** et non de **vendre des machines**, acheter ou louer une machine pour débuter est probablement plus rapide.

## 8. Ce qui reste à vérifier
- Revendications complètes et statut réel de chaque brevet en France (registres INPI et OEB), et liberté d'exploitation par un CPI.
- Titulaire de EP3431172B1.
- Coût et délai d'une ATEx auprès du CSTB.
- Essais du mortier 1K : constructibilité, adhérence entre couches, retrait.
- Seuil carbone de la RE2020 avec un mur béton imprimé, et choix d'un liant bas carbone.

## Sources
- XtreeE : [site](https://www.xtreee.com/), [innovation et brevets](https://www.xtreee.com/innovation/) ; FR3148931A1 (retardateur, XtreeE).
- COBOD : [BOD3](https://cobod.com/technology/3d-construction-printers/bod3/), [BOD2 (prix)](https://cobod.com/bod2/), [WO2023138740](https://patentscope.wipo.int/search/en/WO2023138740), [US20250100182](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/20250100182), [EP4419299B1](https://data.epo.org/publication-server/rest/v1.2/patents/EP4419299NWB1/document.html).
- ICON : [EP3898144B1](https://patents.google.com/patent/EP3898144B1/en), [EP3898145B1](https://data.epo.org/publication-server/rest/v1.2/patents/EP3898145NWB1/document.html), [EP4000834B1](https://data.epo.org/publication-server/rest/v1.2/patents/EP4000834NWB1/document.html), [US12540468B2](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12540468), [US12558809B2](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12558809), [EP4086064A1 (retiré)](https://patents.google.com/patent/EP4086064A1/en), [robotique ICON](https://iconbuild.com/robotics).
- Apis Cor : [US10780637B2](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/10780637), [US10857694B2](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/10857694).
- Contour Crafting : [US7814937](https://patents.google.com/patent/US7814937), [US8801415B2](https://patents.google.com/patent/US8801415B2/en).
- Constructions-3D : [site](https://www.constructions-3d.com/fr), [MaxiPrinter](https://docs.studio.constructions-3d.com/supported-machines/maxiprinter/). CyBe : [FAQ prix](https://cybe.eu/faq/faq-i-want-to-buy-a-printer/).
- Délais : [ViliaSprint²](https://newatlas.com/architecture/viliasprint2-europe-largest-3d-print-apartment/), [Big Think](https://bigthink.com/the-present/3d-printed-house/).
- Réglementation : [ATEx Viliaprint](https://www.plurial-novilia.fr/sites/default/files/presse/alertemediaplurialnovilia-atexviliaprint.pdf), [AFGC, assurance et innovation](https://www.afgc.asso.fr/app/uploads/2025/03/3-AFGC-Web-assurance-innovation-CSTB.pdf), [ISO/ASTM 52939:2023](https://www.iso.org/standard/81177.html), [ICC 1150](https://www.iccsafe.org/building-safety-journal/bsj-technical/advancing-the-future-of-construction-a-new-standard-for-3d-printed-wall-systems), [règlement Machines (INRS)](https://www.inrs.fr/publications/juridique/focus-juridiques/nouveau-reglement-machines.html).
