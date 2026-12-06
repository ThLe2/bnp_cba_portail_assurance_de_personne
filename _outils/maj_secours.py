#!/usr/bin/env python3
"""Rafraîchit les valeurs de secours de commun/tmk_parametres.js à partir de la base.
Les pages lisent toujours la base en direct ; ces valeurs ne servent que si la base
ne répond pas. À relancer après une mise à jour importante des paramètres."""
import json, os, re, datetime, urllib.request
RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIB = os.path.join(RACINE, "commun", "tmk_parametres.js")
SB_URL = "https://ibkvyjlglwufxvzxnysa.supabase.co"
SB_KEY = "sb_publishable_xUfZHSOHf4TnBRRyzU_qJA_TcXIMSKX"
fb = {}
for t in ["parametres_prevoyance", "parametres_sante", "parametres_epargne", "parametres_parcours"]:
    with urllib.request.urlopen(f"{SB_URL}/rest/v1/{t}?select=cle,valeur,date_effet&apikey={SB_KEY}", timeout=30) as r:
        for row in json.load(r):
            fb[row["cle"]] = [float(row["valeur"]) if row["valeur"] is not None else None, row["date_effet"] or ""]
s = open(LIB, encoding="utf-8").read()
s = re.sub(r"var SECOURS = \{.*?\};", lambda m: "var SECOURS = " + json.dumps(fb, ensure_ascii=False, separators=(",", ":"), sort_keys=True) + ";", s, count=1, flags=re.S)
jour = datetime.date.today().isoformat()
s = re.sub(r'var SECOURS_DATE = "[0-9-]+";', f'var SECOURS_DATE = "{jour}";', s)
s = re.sub(r"\(instantané du [0-9-]+", f"(instantané du {jour}", s)
open(LIB, "w", encoding="utf-8").write(s)
print(f"{len(fb)} valeurs de secours enregistrées au {jour}")
