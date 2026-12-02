import json
from pathlib import Path

# Määrame andmefaili asukoha programmi kaustas.
FAILINIMI = Path(__file__).parent / "andmed.json"

# Salvestame kasutaja andmed JSON-faili.
def salvesta_andmed(andmed):
    with open(FAILINIMI, "w", encoding="utf-8") as fail:
        json.dump(andmed,fail,ensure_ascii=False,indent=4)

# Loeme failist varem salvestatud kasutaja andmed. Andmefaili puudumisel loome algse andmestruktuuri.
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
