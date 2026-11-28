# Source des données — CI39

- **Fichier :** `donnees_CI39.csv` (247 lignes, 9 colonnes)
- **Organisme :** Nations unies — UN Comtrade Database (source S1 de l'énoncé)
- **Accès :** API publique `https://comtradeapi.un.org/public/v1/preview/C/A/HS?reporterCode=504&period=AAAA&cmdCode=1001&flowCode=M` (une requête par année) ; portail https://comtradeplus.un.org/
- **Extraction :** 25/11/2026
- **Licence / conditions :** conditions d'utilisation UN Comtrade — usage libre non commercial, citation obligatoire « UN Comtrade Database ».
- **Champ :** déclarant Maroc (504), flux importation (M), produit SH 1001 « Froment (blé) et méteil », 2010–2024, annuel, tous partenaires + total Monde (code 0).
- **Variables :** `primaryValue` → `valeur_usd` (USD courants, CIF) ; `netWgt` → `poids_net_kg` (kg). Noms de pays ajoutés en français à partir des codes M49.
- **Années absentes :** 2015 et 2016 (aucune donnée renvoyée par l'API pour ce déclarant).
- **Contrôle :** pour chaque année, la somme des fournisseurs égale le total « Monde » (écart 0 %).
- **Reproduction :** `python data/raw/telecharger_donnees.py`
