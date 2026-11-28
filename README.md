# CI39 — Dépendance commerciale : concentration des fournisseurs de blé du Maroc

**Étudiant :** EL KHALIFA Sidi E. I. Mokhtar · **Code Apogée :** 22007179 · **Groupe :** S7 CI  
**Module :** BD & DS — Contrôle continu Partie B, S7 Commerce international, ENCG Settat (A. Larhlimi), 2026–2027

## Question
Les importations marocaines de blé (SH 1001) dépendent-elles d'un petit nombre de fournisseurs (2010–2024), et la répartition entre fournisseurs de l'année suivante — donc l'indice HHI — est-elle prévisible ?

## Résultat principal
- HHI moyen ≈ 2 440 : concentration **modérée à forte** ; les 3 premiers fournisseurs pèsent ≈ 74 % de la valeur, la France ≈ 36 % (1er fournisseur 10 années sur 13).
- **Régression Ridge** (α = 1, k = 3) sur les parts fournisseurs : MAE test 2,07 points contre 2,48 pour la persistance, soit **−16,5 %** (objectif fixé : ≥ 10 %). Une moyenne des 3 dernières années fait encore mieux (1,93) ; les ruptures (Russie 2024) restent imprévisibles.
- Scénario : sans la France, 2,1 Mt de blé (34 % du volume 2024) seraient à remplacer.

## Données
UN Comtrade (S1), API publique, extraction du 25/11/2026 — voir `data/raw/SOURCE.md`. Fichier : `data/raw/donnees_CI39.csv`. Script de récupération : `data/raw/telecharger_donnees.py`.

## Exécution
```bash
pip install -r requirements.txt
jupyter notebook notebooks/projet_CI39.ipynb   # puis « Run All »
```
Graine fixée (42), chemins relatifs ; les figures sont réécrites dans `figures/`.

## Arborescence
```text
├── README.md · requirements.txt · .gitignore · DECLARATION_IA.md
├── data/raw/            donnees_CI39.csv, SOURCE.md, telecharger_donnees.py
├── docs/                fiche_CI39.md, references.md, script_video.md
├── notebooks/           projet_CI39.ipynb (exécuté)
├── figures/             fig1 à fig5 (.png)
├── rapport/             rapport.pdf
├── presentation/        presentation.pdf, presentation.pptx (6 diapositives)
└── video/               Vidéo.mp4
```

## Vidéo de démonstration
`video/Vidéo.mp4` — vidéo de démonstration du projet.
