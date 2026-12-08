---
type: session
date: "2026-12-08"
projets: [imprimante-maisons]
tags: [session]
---

# Session du 2026-12-08 : imprimante à maisons sur rails

## Fait
- État de l'art : XtreeE (11 familles de brevets), COBOD (BOD3 sur voie au sol), ICON, Constructions-3D (MaxiPrinter), CyBe (sur chenilles), Apis Cor. Délais réels constatés (ViliaSprint², Irlande, Australie).
- Veille brevets : revendications lues pour EP3898144B1, EP3898145B1 et EP4000834B1 (ICON), EP4419299B1 et WO2023138740 (COBOD), US10780637 (Apis Cor). Le brevet ICON sur les rails à ergot (US12558809) est retiré en Europe (EP4086064A1).
- Avant-projet « Bâtisseuse B1 » : [dossier-ingenierie](../../../projets/imprimante-maisons/dossier-ingenierie.md), avec dimensionnement (environ 36 h d'impression, 19 m³ de mortier) et planning en 20 jours.
- Maquette 3D interactive publiée (Three.js) : https://claude.ai/artifact/WU3pJpA4QVYdaJ6zGKHW5H. Testée sur ordinateur et sur téléphone, sans erreur.

## Décisions (et pourquoi)
- Voie au sol hors dalle, entraînement par adhérence, pont fixe et mât télescopique : chacun de ces trois choix retire un élément de la revendication 1 d'EP3898144B1.
- Mortier monocomposant et tête simple : on évite les brevets de tête (XtreeE, COBOD).
- J'ai compris « preuve » comme « brevets » dans la demande (« pour pas que ça bloque par rapport aux brevets »).

- Suite : banc d'essai numérique de 12 murs (Monte-Carlo) → [materiaux.md](../../../projets/imprimante-maisons/materiaux.md). Les voiles pleins font des ponts thermiques (U 0,44) ; le mortier en sac supprime le gain de coût ; le mur R1 revient à environ 131 €/m² contre environ 208 €/m² pour le marché. Brevets Saint-Gobain EP4041509B1 (voiles rompus) et EP4179171B1 (mousse en ligne) découverts et évités.
- Suite : options de déplacement comparées (rails, pneus, chenilles, camion à flèche, préfabrication). Proposition B2 sur pneus et longrines qui deviennent l'allée. Brevet Caterpillar US11988324B2 noté.

- Fin : demande « au minimum 2 étages, le mieux et le plus rapide ». 9 façons d'imprimer en hauteur comparées : cadre à 4 tours, rehausse, bras sur flèche (ICON Titan), camion à flèche (Putzmeister), imprimante posée par grue, chenilles, robots grimpants, câbles, préfabrication. **B3 retenue**. Maquette 3D réécrite (version 2 : roues, vérins, tours modulaires, 1 à 3 niveaux, planchers bois).

## Fichiers modifiés
- `projets/imprimante-maisons/` (contexte, dossier, maquette-3d.html), `Accueil.md`, `cerveau/memoire/maintenant.md`.

## Prochaine étape
- CPI (liberté d'exploitation), e-Soleau, devis des fabricants, rendez-vous avec le CSTB.
