from random import choice
from andmehaldus import salvesta_andmed, loe_andmed

andmed = loe_andmed()

def lisa_ulesanne (ulesande_nimetus, xp_vaartus):
    if not isinstance(ulesande_nimetus, str):
        return "Ülesande nimetus peab olema tekst!"

    if ulesande_nimetus.strip() == "":
        return "Ülesande nimetus ei tohi olla tühi!"

    if not isinstance(xp_vaartus, int):
        return "XP väärtus peab olema täisarv!"

    if xp_vaartus <= 0:
        return "XP väärtus peab olema suurem kui null!"

    uus_sonastik = {"nimi": ulesande_nimetus, "ul_xp": xp_vaartus, "tehtud": False }
    andmed["ulesanded"].append(uus_sonastik)
    salvesta_andmed(andmed)

def taida_ulesanne (indeks):
    if not isinstance(indeks, int):
        return "Vigane ülesande indeks!"

    if indeks < 0 or indeks >= len(andmed["ulesanded"]):
        return "Ülesannet ei leitud"

    if andmed["ulesanded"][indeks]["tehtud"] == False:
        andmed["ulesanded"][indeks]["tehtud"] = True
        andmed["xp_kogu"] += andmed["ulesanded"][indeks]["ul_xp"]
        salvesta_andmed(andmed)

def aktiivsed_ulesanded ():
    nimekiri_aktiivsed_ulesanded = []

    for indeks, ulesanne in enumerate(andmed["ulesanded"]):
        if ulesanne["tehtud"] == False:
            nimekiri_aktiivsed_ulesanded.append((indeks, ulesanne))

    return nimekiri_aktiivsed_ulesanded

def tehtud_ulesanded ():
    nimekiri_tehtud_ulesanded = []

    for indeks, ulesanne in enumerate(andmed["ulesanded"]):
        if ulesanne["tehtud"] == True:
            nimekiri_tehtud_ulesanded.append((indeks, ulesanne))

    return nimekiri_tehtud_ulesanded

def maara_eesmark(eesmargi_nimi):
    if not isinstance(eesmargi_nimi, str):
        return "Eesmärgi nimetus peab olema tekst!"

    if eesmargi_nimi.strip() == "":
        return "Eesmärgi nimetus ei tohi olla tühi!"

    andmed["eesmark"]["nimi"] = eesmargi_nimi
    salvesta_andmed(andmed)

def lisa_etapp(etapi_nimi):
    if not isinstance(etapi_nimi, str):
        return "Etapi nimetus peab olema tekst!"

    if etapi_nimi.strip() == "":
        return "Etapi nimetus ei tohi olla tühi!"

    uus_etapi_sonastik = {"nimi": etapi_nimi, "tehtud": False, "avatud": False}

    if len(andmed["eesmark"]["etapid"]) == 0:
        uus_etapi_sonastik["avatud"] = True
    elif andmed["eesmark"]["etapid"][-1]["tehtud"] == True:
        uus_etapi_sonastik["avatud"] = True

    andmed["eesmark"]["etapid"].append(uus_etapi_sonastik)
    salvesta_andmed(andmed)

def taida_etapp (indeks):
    if not isinstance(indeks, int):
        return "Vigane etapi indeks!"

    if indeks < 0 or indeks >= len(andmed["eesmark"]["etapid"]):
        return "Etappi ei leitud!"

    if andmed["eesmark"]["etapid"][indeks]["avatud"] == True and andmed["eesmark"]["etapid"][indeks]["tehtud"] == False:
        andmed["eesmark"]["etapid"][indeks]["tehtud"] = True
        if indeks + 1 < len(andmed["eesmark"]["etapid"]):
            andmed["eesmark"]["etapid"][indeks+1]["avatud"] = True

        salvesta_andmed(andmed)

def lisa_auhind (auhinna_nimi):
    if not isinstance(auhinna_nimi, str):
        return "Auhinna nimetus peab olema tekst!"

    if auhinna_nimi.strip() == "":
        return "Auhinna nimetus ei tohi olla tühi!"

    andmed["auhinnad"].append(auhinna_nimi)
    salvesta_andmed(andmed)

def ava_auhinnakast ():
    if andmed["xp_kogu"] < 100:
        return False, "Sul ei ole piisavalt XP-d."
    elif len(andmed["auhinnad"]) == 0:
        return False, "Lisa esmalt auhindu!"
    else:
        valitud_auhind = choice(andmed["auhinnad"])
        andmed["xp_kogu"] -= 100
        salvesta_andmed(andmed)
        return True, valitud_auhind
