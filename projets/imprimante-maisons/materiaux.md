---
type: dossier
projet: imprimante-maisons
statut: banc numérique fait, essais réels à faire
maj: 2026-12-08
tags: [materiaux, beton, isolation, brevets]
---

# Matériaux : ce qu'on imprime, et comment faire moins cher et plus isolant

_Banc d'essai **numérique** du 2026-12-08 (script [banc_materiaux.py](banc_materiaux.py), 20 000 tirages de Monte-Carlo). Ce n'est pas un essai de laboratoire : il classe les solutions et montre où sont les gains, mais **chaque chiffre doit être confirmé par les essais réels de la section 5**._

## 1. Ce que le marché imprime aujourd'hui
- **Mortiers prêts à l'emploi riches en ciment** : plus de 60 % de ciment dans le liant ([ÉTS Montréal, 2025](https://espace2.etsmtl.ca/30347/1/Ouellet-Plamondon-C-2025-30347.pdf)). Prix élevés : Termix (Constructions-3D) à 390 $/t ([source](https://www.constructions-3d.com/en/termix)), mortiers en sac à 800–1300 $/m³ d'après COBOD, contre 100–200 $/m³ pour un béton local ([COBOD](https://cobod.com/technology/materials/)).
- **Pistes bas carbone étudiées** :
  - ciment LC3 (environ 50 % de clinker, 30 % d'argile calcinée, 15 % de calcaire), jusqu'à environ 40 % de CO2 en moins selon ses promoteurs ([LC3](https://lc3.ch/wp-content/uploads/2023/02/LC3-A-sustainable-alternative-FINAL-FR-WEB2-2023.pdf)) ; production française encore naissante (Lafarge à Saint-Pierre-la-Cour) ;
  - ciment au laitier CEM III/A : 467 kgCO2e/t contre 752 pour le CEM I ([valeurs ADEME, via la FNTP](https://acteurspourlaplanete.fntp.fr/wp-content/uploads/2024/04/fntp-aplp-omega-tp-fe-042024.pdf)).
- **Béton mousse imprimable** : 7,04 MPa et λ = 0,205 W/m.K à 800 kg/m³ ; 1,43 MPa et λ = 0,072 à 300 kg/m³ ([Parmigiani et al., 2024](https://doaj.org/article/9181eaefccb049dc8fca045c74a413e5)). Plus de 10 MPa pour d'autres formulations ([PMC 2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC6696060)).
- **Chanvre** : béton de chanvre à λ ≈ 0,067–0,073 W/m.K pour 300–400 kg/m³ (fiches fabricant), non porteur. Le chanvre imprimé à 660 kg/m³ isole trop peu pour faire un mur seul : il faut une coque imprimée et un remplissage chanvre ([Riga TU, 2022](https://doaj.org/article/c829e7bcac1347df9120c4173ce5fcee)).

## 2. Ce que le banc numérique a trouvé
Comparaison par m² de mur extérieur, enduit extérieur compris (médiane, avec la fourchette 10–90 % entre parenthèses).

| Mur | Coût €/m² | U (W/m².K) | CO2 kg/m² | Épaisseur | Statut |
|---|---|---|---|---|---|
| **Marché** : parpaing 20 cm + isolation extérieure PSE | 208 (174–242) | 0,226 | 42 | 36 cm | Référence |
| Imprimé, mortier du commerce + PSE, voiles pleins | 205 (180–228) | **0,44** | 65 | 30 cm | Pas plus cher, mais isole 2 fois moins |
| Imprimé, mortier gâché sur site + PSE, voiles pleins | 120 (105–137) | **0,44** | 48 | 30 cm | Pas cher, mais isole 2 fois moins |
| Monomur imprimé en béton mousse 800, 50 cm | 172 | 0,39 | 143 | 50 cm | Mauvais |
| Voiles rompus + PSE | 128 | 0,25 | 46 | 30 cm | **Bloqué** par le brevet Saint-Gobain EP4041509B1 |
| **R1 retenu** : mortier sur site, voiles traversants tous les 1,5 m, attaches, PSE, cavité 28 cm | **131 (115–147)** | **0,230** | 50 | 38 cm | **Environ 37 % moins cher que le marché**, aussi isolant |
| **R2 bas carbone** : laitier, voiles tous les 1,5 m, attaches, béton de chanvre, cavité 44 cm | 243 (176–312) | 0,221 | **29** | 54 cm | Le moins de CO2, mais plus cher et épais |
| **R3 à tester** : sans voiles imprimés, attaches seules, PSE, cavité 20 cm | 121 (107–137) | **0,193** | 44 | 30 cm | Le meilleur, si les peaux tiennent à l'impression |

### Les 5 enseignements
1. **Les voiles en béton plein ruinent l'isolation.** Les voiles qui relient les deux peaux tous les 60 cm sont des ponts thermiques : U passe d'environ 0,21 à 0,44, soit deux fois plus de pertes. C'est le défaut caché de beaucoup de murs imprimés.
2. **Le mortier en sac tue l'économie.** Au même mur, le mortier du commerce (700 à 1200 €/m³) donne environ 205 €/m², comme le parpaing. Gâché sur site avec ciment, sable et adjuvants (140 à 330 €/m³), le mur descend à environ 120–130 €/m². C'est le premier levier de coût.
3. **Un seul matériau ne suffit pas.** Même le béton mousse imprimé en 50 cm donne U ≈ 0,39. Il faut une coque porteuse et un remplissage isolant.
4. **Le bas carbone coûte, pour l'instant.** Laitier et chanvre divisent le CO2 du mur par environ 1,7 par rapport à R1, mais le prix du béton de chanvre (très incertain : 100 à 500 €/m³) et l'épaisseur pénalisent. À revoir avec de vrais devis.
5. **La résistance n'est pas le problème, même en R+1.** La compression dans les peaux reste plus de 50 fois sous la résistance du mortier (hypothèse de 45 kN/m). Les vrais sujets sont ailleurs : la tenue des couches fraîches pendant l'impression, le vent, le séisme et les chaînages. Un bureau d'études structure est obligatoire.

**Où part l'argent du mur R1** (environ 130 €/m²) : enduit extérieur environ 35 €, temps d'impression (équipe et machine) environ 32 €, peaux et voiles environ 26 €, PSE environ 18 €, mise en place du remplissage environ 10 €, attaches environ 8 €. Pour descendre encore : imprimer plus vite, et remplacer l'enduit par un simple badigeon minéral sur la texture imprimée (à valider pour l'étanchéité).

## 3. Brevets découverts sur les matériaux et les murs
| Brevet | Titulaire | Ce qu'il protège | Conséquence |
|---|---|---|---|
| **EP4041509B1** (FR3101805B1), délivré le 2025-01-15 | Saint-Gobain Weber et Isover | Deux parois imprimées et des **éléments de renfort qui ne touchent pas la paroi opposée** (voiles rompus), puis cavité isolée | **Interdit les voiles rompus.** R1 et R2 utilisent des voiles **traversants** espacés, avec des attaches entre eux |
| **EP4179171B1** (FR3112356B1) | Saint-Gobain Weber France | Imprimer des parties isolantes en **ajoutant une mousse aqueuse au mortier pendant son transport** vers la tête | Ne pas mousser le mortier en ligne. Si on utilise du béton mousse, le fabriquer à part (malaxeur dédié, pompe dédiée) et le **couler** dans la cavité |
| **FR3073170B1** | XtreeE | Dispositif avec un **second robot** qui tient une pièce sur la trajectoire pendant qu'on imprime autour | Attaches **enfoncées à la main** dans le cordon frais, sans robot de positionnement. À confirmer par un CPI |
| **EP3638473B1** | XtreeE | Projection de fibres dans le cordon après extrusion | Fibres mélangées au malaxeur, comme dans tout mortier fibré classique |
| US11572692B2, US12492553B2 | ICON | Peaux, noyaux, protubérances et broches entre les peaux | États-Unis seulement ; ne pas faire de protubérances avec broches |
| US11536019B2 | Diamond Age | Peaux, barrages à chaque couche, attaches, chapeau de mur | États-Unis seulement |

## 4. Les recettes retenues (point de départ, à ajuster par essais)
**Mortier des peaux R1** (par m³, gâché sur site) :
- ciment CEM II/A-L 42,5 : 500 kg ;
- sable 0/2 lavé : 1 450 kg ;
- eau : environ 215 L (E/C ≈ 0,43) ;
- superplastifiant : 0,8 à 1,2 % du ciment ;
- agent de viscosité : 0,1 % ;
- fibres polypropylène : 0,9 à 1,8 kg (anti-fissuration).

Pour R2, même recette avec du CEM III/A, à condition que la prise lente laisse tenir les couches (sinon, ralentir l'impression).

**Remplissage** : billes de PSE en vrac pour R1 (option liée par un liant pour la tenue au feu, à vérifier), béton de chanvre coulé pour R2.

**Attaches** : connecteurs en composite basalte ou verre, enfoncés à la main tous les 10 à 15 cm de hauteur et tous les 50 à 75 cm de longueur (à dimensionner).

## 5. Les vrais essais à faire (ce que je ne peux pas faire depuis un ordinateur)
**Étape 1 : atelier** (2 semaines, matériel simple, peu coûteux) :
- étalement du mortier, à la table à secousses ou au mini-cône, pour 3 dosages de superplastifiant ;
- extrusion à la main avec un pistolet à mortier et une buse de 50 × 20 mm, pour vérifier que le mortier sort sans se déchirer ;
- constructibilité : empiler des cordons de 30 cm de long jusqu'à l'effondrement, avec un intervalle de 5, 10 et 16 minutes entre couches ;
- tenue d'une **peau seule de 5 cm** sur 1 m de haut, avec et sans attaches (c'est l'essai décisif pour R3).

**Étape 2 : laboratoire partenaire** (IUT, école d'ingénieurs, CERIB ; devis à demander) :
- résistance en compression et flexion sur prismes 4 × 4 × 16 cm (NF EN 196-1), à 1, 7 et 28 jours ;
- adhérence entre couches (traction directe) avec 5, 15 et 30 minutes d'intervalle ;
- retrait ;
- conductivité thermique du remplissage et du mortier (NF EN 12667) ;
- arrachement des attaches.

**Étape 3 : mur témoin** de 3 × 2,6 m imprimé, avec mesure du flux thermique en place (ISO 9869) pendant un mois d'hiver, et contrôle des ponts thermiques à la caméra infrarouge.

**Hypothèses à remplacer en priorité** (celles qui pèsent le plus sur le résultat) :
1. prix du ciment en vrac livré ;
2. prix du PSE en vrac et du béton de chanvre ;
3. cadence réelle d'impression ;
4. prix de l'enduit ;
5. coût horaire de l'équipe.

## Sources
- Mortiers et prix : [Termix, Constructions-3D](https://www.constructions-3d.com/en/termix), [COBOD, matériaux](https://cobod.com/technology/materials/), [ciment en sac, Bricodépôt](https://www.bricodepot.fr/catalogue/ciment-professionnel-gris-sac-25-kg/prod97690/), [sable 0/4, Castorama](https://www.castorama.fr/vrac-de-sable-a-batir-granulo-0-4-r-pour-travaux-de-maconnerie-1m-/3663602114055_CAFR.prd), [parpaing posé, ABC Travaux 2026](https://abctravaux.org/prix-pose-parpaing-m2/), [isolation par l'extérieur, Quelle Énergie](https://www.quelleenergie.fr/economies-energie/isolation-thermique/prix-au-m2-pour-isoler-par-l-exterieur), [tableau comparatif des isolants (DREAL)](https://www.pays-de-la-loire.developpement-durable.gouv.fr/tableau-comparatif-des-isolants-a5845.html).
- Carbone : [facteurs d'émission ADEME, via la FNTP](https://acteurspourlaplanete.fntp.fr/wp-content/uploads/2024/04/fntp-aplp-omega-tp-fe-042024.pdf).
- Béton mousse : [Parmigiani et al. 2024](https://doaj.org/article/9181eaefccb049dc8fca045c74a413e5), [PMC 2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC6696060), [Applied Sciences 2023](https://api.crossref.org/works/10.3390/app13095303).
- Chanvre : [Livret chanvre, Grand Lyon](https://transition-btp.grandlyon.com/app/uploads/2024/02/Livret-chanvre.pdf), [Riga TU 2022](https://doaj.org/article/c829e7bcac1347df9120c4173ce5fcee).
- LC3 : [brochure LC3](https://lc3.ch/wp-content/uploads/2023/02/LC3-A-sustainable-alternative-FINAL-FR-WEB2-2023.pdf), [ÉTS 2025](https://espace2.etsmtl.ca/30347/1/Ouellet-Plamondon-C-2025-30347.pdf).
- Brevets : [EP4041509B1](https://data.epo.org/publication-server/rest/v1.2/patents/EP4041509NWB1/document.html), [EP4179171B1](https://data.epo.org/publication-server/rest/v1.2/patents/EP4179171NWB1/document.html), [EP3638473B1](https://data.epo.org/publication-server/rest/v1.2/patents/EP3638473NWB1/document.html), [US11572692B2](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11572692), [US11536019B2](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11536019) ; FR3073170B1 (XtreeE).
