"""Re-télécharge l'extraction UN Comtrade utilisée pour CI39 et reconstruit donnees_CI39.csv.
Maroc (504), importations (M), SH 1001 (blé), 2010-2024, API publique sans clé (« preview »).
Usage : python data/raw/telecharger_donnees.py   (depuis la racine du dépôt)"""
import time
from pathlib import Path
import pandas as pd
import requests

URL = "https://comtradeapi.un.org/public/v1/preview/C/A/HS"
lignes = []
for annee in range(2010, 2025):
    r = requests.get(URL, params={"reporterCode": 504, "period": annee, "cmdCode": "1001", "flowCode": "M"}, timeout=60)
    data = r.json().get("data", []) if r.ok else []
    print(annee, "->", len(data), "lignes")      # 2015 et 2016 : 0 ligne au 25/11/2026
    for d in data:
        lignes.append({"annee": d["period"], "code_declarant": 504, "declarant": "Maroc", "flux": "M", "code_sh": "1001",
                       "code_partenaire": d["partnerCode"], "partenaire_en": d.get("partnerDesc"),
                       "valeur_usd": d["primaryValue"], "poids_net_kg": d["netWgt"]})
    time.sleep(2)   # l'API publique limite le nombre de requêtes
df = pd.DataFrame(lignes)
sortie = Path(__file__).with_name("donnees_CI39_retelecharge.csv")
df.to_csv(sortie, index=False); print("Écrit :", sortie, df.shape)
