# Fiche du sujet attribué — CI39

| Champ | Contenu |
|---|---|
| Sujet | **CI39 — Dépendance commerciale** |
| Catégorie | D. Projets transversaux et décisionnels |
| Question de l'énoncé | Quantifier la concentration des fournisseurs |
| Méthodes suggérées | Indice HHI, graphes, scénarios |
| Source | S1 — UN Comtrade (https://comtradeplus.un.org/) |
| Exigence spécifique (CI34, CI35, CI39, CI40) | Un indice purement descriptif doit être complété par une méthode évaluée ou une analyse de robustesse explicite |
| Algorithme principal | Un des 29 du cours (HHI = technique auxiliaire) |

## Cadrage retenu
- **Pays / produit :** Maroc, importations de blé (SH 1001), 2010–2024.
- **Indicateurs :** HHI, CR1, CR3, nombre équivalent de fournisseurs.
- **Méthode évaluée :** régression Ridge (famille régression du cours) prévoyant la part de chaque fournisseur l'année suivante, comparée à la persistance ; validation chronologique glissante (2019–2021), test 2022–2024.
- **Robustesse / scénarios :** HHI valeur vs volume, sans micro-flux ; indisponibilité d'un fournisseur majeur.
