import json
from pathlib import Path

FAILINIMI = Path(__file__).parent / "andmed.json"

def salvesta_andmed(andmed):
    with open(FAILINIMI, "w", encoding="utf-8") as fail:
        json.dump(andmed,fail,ensure_ascii=False,indent=4)

def loe_andmed():
    if FAILINIMI.exists():
        with open(FAILINIMI, "r", encoding="utf-8") as fail:
            return json.load(fail)
    else:
        return {
            "xp_kogu": 0,
            "ulesanded": [],
            "eesmark": {
                "nimi": "",
                "etapid": []
            },
            "auhinnad": []
        }
