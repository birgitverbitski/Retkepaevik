
# Retkepäevik – RPG-stiilis ülesannetehaldur

## Projekti autorid

- Birgit Verbitski
- Kauro Tafitšuk

Tartu Ülikool – programmeerimise kursuse rühmaprojekt, 2026.

## Projekti kirjeldus ja eesmärk

Retkepäevik on mänguline ülesannetehaldur, mille eesmärk on muuta igapäevaste kohustuste täitmine motiveerivamaks. Rakendus ühendab ülesannete haldamise RPG-mängudest inspireeritud kogemuspunktide (XP), järjestikku avanevate eesmärgietappide ning isiklike auhindade süsteemiga.

## Funktsionaalsused

- Ülesannete lisamine koos XP väärtusega.
- Ülesannete tehtuks märkimine ja XP teenimine.
- Aktiivsete ja tehtud ülesannete kuvamine.
- Pikaajalise eesmärgi määramine.
- Eesmärgi jagamine järjestikku avanevateks etappideks.
- Isiklike auhindade lisamine.
- Juhusliku auhinna loosimine 100 XP eest.
- Kasutaja sisendite kontrollimine.
- Andmete automaatne salvestamine ja sisselugemine.
- Graafiline kasutajaliides.

## Kasutatud tehnoloogiad

- Python – programmi loogika ja andmetöötlus.
- Tkinter – graafiline kasutajaliides.
- JSON – andmete püsiv salvestamine.
- Figma – kasutajaliidese prototüüp.
- Git ja GitHub – versioonihaldus.
- PyCharm – arenduskeskkond.

Programmis kasutatakse järjendeid, sõnastikke, ennikuid, funktsioone, tingimuslauseid, tsükleid ning failide lugemist ja kirjutamist.

## Programmi käivitamine

1. Laadi projekt GitHubist alla või klooni repositoorium.
2. Ava projekt PyCharmis või mõnes teises Pythoni arenduskeskkonnas.
3. Veendu, et arvutisse on paigaldatud Python 3 ja Tkinter.
4. Käivita fail `main.py`.

Programmi saab käivitada ka terminalist käsuga:

```bash
python3 main.py
```

## Programmi kasutamine

### Ülesanded ja XP

1. Lisa uus ülesanne ja määra sellele XP väärtus.
2. Märgi ülesanne pärast selle täitmist tehtuks.
3. Ülesande eest saadud XP lisatakse automaatselt kasutaja XP saldole.
4. Aktiivseid ja tehtud ülesandeid saab vaadata eraldi.

### Pikaajaline eesmärk

1. Määra endale pikaajaline eesmärk.
2. Lisa eesmärgi saavutamiseks vajalikud etapid.
3. Täida avatud etapp, et avada järgmine etapp.

### Auhinnad

1. Lisa endale meelepärased auhinnad.
2. Kogu ülesannete täitmisega vähemalt 100 XP-d.
3. Ava auhinnakast, et saada juhuslik auhind enda koostatud nimekirjast.
4. Auhinnakasti avamisel vähendatakse XP saldot 100 punkti võrra.

### Andmete säilimine

Kõik muudatused salvestatakse automaatselt.
Programmi sulgemisel ja uuesti käivitamisel säilivad
kasutaja varasemad andmed.

## Projekti failid

| Fail või kaust | Kirjeldus |
|---|---|
| `main.py` | Graafiline kasutajaliides ja programmi käivitamine |
| `backend.py` | Mänguloogika ja andmete töötlemine |
| `andmehaldus.py` | JSON-faili lugemine ja salvestamine |
| `pildid/` | Kasutajaliidese kujunduselemendid |
| `andmed.json` | Kasutaja salvestatud andmed |
| `Retkepaevik_backendi_kasutusjuhend.pdf` | Backendi tehniline dokumentatsioon |

## Andmete salvestamine

Kasutaja ülesanded, XP saldo, eesmärk, etapid ja auhinnad salvestatakse automaatselt kohalikku JSON-faili.

Fail `andmed.json` luuakse programmi kasutamise käigus automaatselt. Seetõttu ei ole seda vaja enne programmi esmakordset käivitamist käsitsi luua ega GitHubist alla laadida.

## Tööjaotus

**Birgit Verbitski**

- Backendi ja andmemudeli arendamine.
- Ülesannete, XP, eesmärkide ja auhindade süsteemi programmeerimine.
- JSON-andmehalduse implementeerimine.
- Sisendite kontrollimine ja backendi testimine.
- Tehnilise dokumentatsiooni koostamine.
- Backendi ja frontendi ühildumise kontrollimine.

**Kauro Tafitšuk**

- Kasutajaliidese prototüübi loomine Figmas.
- Graafilise kasutajaliidese programmeerimine Tkinteris.
- Kujunduselementide ettevalmistamine.

## Testimine

Arenduse käigus testiti üksikuid funktsioone ning terviklikku kasutajateekonda, sealhulgas XP teenimist, etappide järjestikust avanemist, auhinnakasti avamist, vigaste sisendite käsitlemist ja andmete säilimist pärast programmi sulgemist.

## Võimalikud edasiarendused

- XP teenimine pikaajaliste eesmärkide saavutamisel.
- Mitme paralleelse eesmärgi loomine.
- Ülesannete muutmine ja kustutamine.
- Ülesannete tähtajad ja raskusastmed.
- Saavutuste märgid ja täiendavad auhinnad.
- Kasutaja edenemise statistika.
- Kasutajaliidese edasiarendamine.

