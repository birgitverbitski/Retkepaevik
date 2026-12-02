from pathlib import Path
import tkinter as tk
from tkinter import font, messagebox, ttk


PILDID = Path(__file__).with_name("pildid")# Määrame kujunduselementide kausta asukoha.
# Hind peab vastama backend.py auhinnakasti hinnale.
KASTI_HIND = 100
TAUST = "#F2F5FD"
HELE_TAUST = "#CFE4E6"
VALGE = "#FFFFFF"
TINT = "#182748"
HALL = "#566884"
JOON = "#DDE5F3"
SININE = "#385BBA"
HELESININE = "#E8EEFC"
MEREKARVA = "#37878D"
KULD = "#F9CC70"
KREEM = "#FFF0CD"

# Loome kasutajaliidese elementide paigutamiseks raami.
def raam(vanem, taust=None, vahe=0, serv=False):
    return tk.Frame(vanem, bg=taust or vanem["bg"], padx=vahe, pady=vahe,
                    highlightthickness=int(serv), highlightbackground=JOON)

# Loome vastava kujundusega tekstielemendi.
def tekst(vanem, sisu, suurus=15, paks=False, toon=TINT, laius=0):
    return tk.Label(vanem, text=sisu, bg=vanem["bg"], fg=toon, anchor="w",
                    justify="left", wraplength=laius, padx=0, pady=0,
                    font=("Helvetica", -suurus, "bold" if paks else "normal"))

# Loome nupu ja seome selle vastava tegevusega.
def nupp(vanem, silt, tegevus, stiil="TButton"):
    return ttk.Button(vanem, text=silt, command=tegevus, style=stiil, width=-6)

# Retkepäeviku graafilise kasutajaliidese põhiklass.
class Retkepaevik:
    def __init__(self, aken, backend):# Seadistame programmi akna, kujunduse ja navigatsiooni.
        self.aken = aken
        self.backend = backend
        self.vaade = "Ülevaade"
        self.tehtud = False
        self.pildid = {fail.stem: tk.PhotoImage(file=str(fail)) for fail in PILDID.glob("*.png")}
        self.vaike_seikleja = self.pildid["hero"].subsample(2)
        aken.title("Retkepäevik")
        aken.geometry("1160x790")
        aken.minsize(800, 570)
        aken.configure(bg=TAUST)

        stiil = ttk.Style(aken) # Seadistame kasutajaliidese elementide visuaalse kujunduse.
        stiil.theme_use("clam")
        kiri = font.nametofont("TkDefaultFont").actual("family")
        stiil.configure("TButton", font=(kiri, -14, "bold"), padding=(12, 8),
                        foreground=SININE, background=HELESININE, borderwidth=0)
        stiil.map("TButton", background=[("active", "#D8E3FF")])
        stiil.configure("Peamine.TButton", foreground=VALGE, background="#2C7278")
        stiil.map("Peamine.TButton", background=[("active", "#225E64")])
        stiil.configure("Menuu.TButton", background=VALGE, foreground=HALL)
        stiil.configure("XP.Horizontal.TProgressbar", background=KULD,
                        troughcolor="#243C78", borderwidth=0, thickness=8)
        stiil.configure("TEntry", padding=8, fieldbackground="#F6F8FE")

        self.pais = raam(aken, VALGE, 17)
        self.pais.pack(fill="x")
        self.pilt(self.pais, "raamat", HELESININE).pack(side="left", padx=(25, 8))
        tekst(self.pais, "Retkepäevik", 24, True).pack(side="left")
        menuu = raam(self.pais)
        menuu.place(relx=0.5, rely=0.5, anchor="center")
        self.menunupud = {}
        for nimi in ("Ülevaade", "Eesmärk", "Auhinnad"):
            nupp_menuus = nupp(menuu, nimi, lambda n=nimi: self.ava(n))
            nupp_menuus.pack(side="left", padx=3)
            self.menunupud[nimi] = nupp_menuus
        saldo = raam(self.pais, KREEM, 6)
        saldo.pack(side="right", padx=(0, 18))
        self.pilt(saldo, "taht").pack(side="left", padx=3)
        self.xp = tekst(saldo, "", 15, True, "#825416")
        self.xp.pack(side="left")
# Loome keritava sisuala erinevate vaadete kuvamiseks.
        self.louend = tk.Canvas(aken, highlightthickness=0, bg=TAUST)
        riba = ttk.Scrollbar(aken, orient="vertical", command=self.louend.yview)
        riba.pack(side="right", fill="y")
        self.louend.configure(yscrollcommand=riba.set)
        self.louend.pack(fill="both", expand=True)
        self.sisu = raam(self.louend, TAUST)
        aken_sisule = self.louend.create_window(0, 0, window=self.sisu, anchor="nw")
        self.louend.bind("<Configure>", lambda e: self.louend.itemconfigure(aken_sisule, width=e.width))
        self.sisu.bind("<Configure>", lambda e: self.louend.configure(scrollregion=self.louend.bbox("all")))
        aken.bind("<MouseWheel>", lambda e: self.louend.yview_scroll(-1 if e.delta > 0 else 1, "units"))
        for klahv, suund in [("<Button-4>", -1), ("<Button-5>", 1)]:
            aken.bind(klahv, lambda e, samm=suund: self.louend.yview_scroll(samm, "units"))
        self.ava("Ülevaade")
        
# Kuvame kasutajaliideses vajaliku pildi.
    def pilt(self, vanem, nimi, taust=None):
        ikoon = self.pildid[nimi]
        silt = tk.Label(vanem, image=ikoon, bg=taust or vanem["bg"], bd=0)
        if taust:
            silt.configure(width=ikoon.width() + 12, height=ikoon.height() + 12)
        return silt

    # Eemaldame eelmise vaate sisu ja uuendame XP saldot.
    def puhasta(self, taust):
        for vidin in self.sisu.winfo_children():
            vidin.destroy()
        self.sisu.configure(bg=taust, padx=42, pady=24)
        self.louend.configure(bg=taust)
        self.louend.yview_moveto(0)
        self.xp.configure(text=f'{self.backend.andmed["xp_kogu"]} XP')
        for nimi, valik in self.menunupud.items():
            valik.configure(style="TButton" if nimi == self.vaade else "Menuu.TButton")

    # Avame kasutaja valitud vaate.
    def ava(self, vaade, voit=None):
        self.vaade = vaade
        self.puhasta(HELE_TAUST if vaade == "Ülevaade" else TAUST)
        if vaade == "Ülevaade":
            self.ulevaade()
        elif vaade == "Eesmärk":
            self.eesmark()
        else:
            self.auhinnad(voit)

    # Kuvame teate auhinnakasti avamise võimalikkuse kohta.
    def kasti_vihje(self):
        puudu = max(0, KASTI_HIND - self.backend.andmed["xp_kogu"])
        if puudu:
            return f"Auhinnakastini on jäänud {puudu} XP-d."
        if not self.backend.andmed["auhinnad"]:
            return "Kasti avamiseks lisa nimekirja auhind."
        return "Auhinnakast on avamiseks valmis."

    # Loome ülesannete, XP ja teekonna ülevaate.
    def ulevaade(self):
        banner = raam(self.sisu, MEREKARVA)
        banner.configure(height=215)
        banner.pack(fill="x", pady=(0, 24))
        seikleja = self.pilt(banner, "hero")
        seikleja.place(relx=1, rely=0.5, anchor="e", x=-16)
        banner.bind("<Configure>", lambda e: seikleja.configure(
            image=self.vaike_seikleja if e.width < 950 else self.pildid["hero"]))
        tekst(banner, "Minu ülesanded", 46, True, VALGE).place(x=28, y=22)
        tekst(banner, self.kasti_vihje(), 16, toon=VALGE).place(x=30, y=94)
        hind = KASTI_HIND
        ttk.Progressbar(banner, style="XP.Horizontal.TProgressbar", length=280,
                        maximum=hind, value=min(self.backend.andmed["xp_kogu"], hind)).place(x=30, y=150)
        tekst(banner, f"Kasti hind {hind} XP", 13, toon=VALGE).place(x=30, y=167)
        veerud = raam(self.sisu)
        veerud.pack(fill="x")
        veerud.rowconfigure(0, minsize=398)
        veerud.columnconfigure(0, weight=3, uniform="veerg")
        veerud.columnconfigure(1, weight=2, uniform="veerg")
        vasak = raam(veerud, VALGE, 18, True)
        vasak.grid(row=0, column=0, sticky="nsew", padx=(0, 16))
        parem = raam(veerud)
        parem.grid(row=0, column=1, sticky="new")
        self.ulesannete_loend(vasak)
        tekst(parem, "Sinu teekond", 25, True).pack(anchor="w", pady=(0, 12))
        siht = raam(parem, VALGE, serv=True)
        siht.pack(fill="x", pady=(0, 14))
        kaart = self.pilt(siht, "kaart_vaike")
        kaart.pack(fill="x")
        kaart.bind("<Button-1>", lambda e: self.ava("Eesmärk"))
        info = raam(siht, VALGE, 12)
        info.pack(fill="x")
        self.edasi(info, "Eesmärk")
        eesmark = self.backend.andmed["eesmark"]
        tekst(info, "Eesmärk", 14, True).pack(anchor="w", pady=(0, 4))
        tekst(info, eesmark["nimi"] or "Minu eesmärk", 18, True, laius=165).pack(anchor="w")
        tekst(info, self.etappide_seis(), 13, toon=HALL).pack(anchor="w", pady=(6, 0))
        kast = raam(parem, VALGE, 18, True)
        kast.pack(fill="x")
        self.pilt(kast, "kast_vaike", KREEM).pack(side="left", padx=(0, 12))
        self.edasi(kast, "Auhinnad")
        tekst(kast, "Auhinnad", 18, True).pack(anchor="w")
        tekst(kast, "Ava kogutud XP eest kast.", 13, toon=HALL, laius=190).pack(anchor="w", pady=(4, 0))

    # Loome teise vaatesse suunava nupu.
    def edasi(self, vanem, vaade):
        ttk.Button(vanem, text=f"Ava vaade {vaade}", image=self.pildid["nool"], padding=(2, 8), style="Menuu.TButton",
                   command=lambda: self.ava(vaade)).pack(side="right")

    # Kuvame aktiivsed või tehtud ülesanded.
    def ulesannete_loend(self, kaart):
        pais = raam(kaart)
        pais.pack(fill="x")
        nupp(pais, "+ Lisa ülesanne", lambda: self.vorm("Ülesanne")).pack(side="right")
        tekst(pais, "Ülesanded", 26, True).pack(side="left")
        filtrid = raam(kaart)
        filtrid.pack(anchor="w", pady=14)
        for tehtud, silt in [(False, "Aktiivsed"), (True, "Tehtud")]:
            stiil = "TButton" if self.tehtud == tehtud else "Menuu.TButton"
            nupp(filtrid, silt, lambda valik=tehtud: self.filter(valik), stiil).pack(side="left")
        read = self.backend.tehtud_ulesanded() if self.tehtud else self.backend.aktiivsed_ulesanded()
        if not read:
            teade = "Lisa oma esimene ülesanne."
            if self.tehtud:
                teade = "Tehtud ülesandeid veel pole."
            elif self.backend.andmed["ulesanded"]:
                teade = "Kõik ülesanded on tehtud."
            tekst(kaart, teade, toon=HALL).pack(anchor="w", pady=(16, 36))
        ikoonid = [("raamat", HELESININE), ("taim", "#DEF1E7"), ("vestlus", "#EBE6F9"), ("lipp", KREEM)]
        for indeks, too in read:
            rida = raam(kaart)
            rida.pack(fill="x", pady=8)
            ikoon, taust = ("tehtud", "#DEF1E7") if self.tehtud else ikoonid[indeks % len(ikoonid)]
            self.pilt(rida, ikoon, taust).pack(side="left", padx=(0, 10))
            if not self.tehtud:
                nupp(rida, "Tehtud", lambda i=indeks: self.lopeta(self.backend.taida_ulesanne, i)).pack(side="right")
            kirjeldus = raam(rida)
            kirjeldus.pack(side="left", fill="x", expand=True)
            tekst(kirjeldus, too["nimi"], 16, True, laius=220).pack(anchor="w")
            tekst(kirjeldus, f'+{too["ul_xp"]} XP', 13, toon="#176A64").pack(anchor="w")
            tk.Frame(kaart, bg=JOON, height=1).pack(fill="x")

    # Vahetame aktiivsete ja tehtud ülesannete vaadet.
    def filter(self, tehtud):
        self.tehtud = tehtud
        self.ava("Ülevaade")

    # Käivitame backendi täitmisfunktsiooni ja uuendame vaadet.
    def lopeta(self, tegevus, indeks):
        viga = tegevus(indeks)
        if viga:
            messagebox.showerror("Retkepäevik", viga, parent=self.aken)
        else:
            self.ava(self.vaade)

    # Loendame eesmärgi täidetud etapid.
    def etappide_seis(self):
        etapid = self.backend.andmed["eesmark"]["etapid"]
        tehtud = 0
        for etapp in etapid:
            if etapp["tehtud"]:
                tehtud += 1
        return f"{tehtud} / {len(etapid)} etappi tehtud"

    # Loome kahest veerust koosneva vaate.
    def kaks_kaarti(self, pealkiri, vasak_varv=VALGE):
        tekst(self.sisu, pealkiri, 38, True).pack(anchor="w", pady=(0, 18))
        veerud = raam(self.sisu)
        veerud.pack(fill="x")
        veerud.rowconfigure(0, minsize=410)
        for veerg in range(2):
            veerud.columnconfigure(veerg, weight=1, uniform="pool")
        vasak = raam(veerud, vasak_varv, 18, True)
        vasak.grid(row=0, column=0, sticky="nsew", padx=(0, 10))
        parem = raam(veerud, VALGE, 18, True)
        parem.grid(row=0, column=1, sticky="nsew", padx=(10, 0))
        return vasak, parem

    # Kuvame pikaajalise eesmärgi ja selle etappide staatuse.
    def eesmark(self):
        vasak, parem = self.kaks_kaarti("Eesmärk")
        eesmark = self.backend.andmed["eesmark"]
        pais = raam(vasak)
        pais.pack(fill="x", pady=(0, 8))
        nupp(pais, "Muuda nime" if eesmark["nimi"] else "Määra eesmärk",
             lambda: self.vorm("Eesmärk")).pack(side="right")
        tekst(pais, eesmark["nimi"] or "Minu eesmärk", 24, True, laius=210).pack(side="left")
        tekst(vasak, self.etappide_seis(), toon=HALL).pack(anchor="w", pady=(0, 12))
        nupud = raam(vasak)
        nupud.pack(side="bottom", fill="x", pady=(18, 0))
        for i, etapp in enumerate(eesmark["etapid"]):# Määrame iga etapi staatuse ja kuvame avatud etapi lõpetamise nupu.
            staatus = "Lukus"
            if etapp["tehtud"]:
                staatus = "Tehtud"
            elif etapp["avatud"]:
                staatus = "Avatud"
                nupp(nupud, "Lõpeta etapp", lambda j=i: self.lopeta(self.backend.taida_etapp, j),
                     "Peamine.TButton").pack(side="left", padx=(0, 8))
            rida = raam(vasak, "#F6F8FE", 8)
            rida.pack(fill="x", pady=2)
            number = tekst(rida, str(i + 1), 16, True, SININE)
            number.configure(bg=HELESININE, padx=8, pady=4)
            number.pack(side="left", padx=(0, 10))
            tekst(rida, etapp["nimi"], 15, True, laius=235).pack(anchor="w")
            tekst(rida, staatus, 13, toon=HALL).pack(anchor="w")
        if eesmark["nimi"]:
            nupp(nupud, "+ Lisa etapp", lambda: self.vorm("Etapp")).pack(side="left")
        parem.configure(bg=TAUST, padx=0, pady=0, highlightthickness=0)
        kaart = self.pilt(parem, "kaart")
        kaart.pack(fill="x")
        silt = tekst(kaart, "Teekonna kaart", 12, True, "#176A64")
        silt.configure(bg=VALGE, padx=8, pady=5)
        silt.place(x=12, y=12)

    # Kuvame auhinnakasti ja kasutaja lisatud auhinnad.
    def auhinnad(self, voit):
        vasak, parem = self.kaks_kaarti("Auhinnad", KREEM)
        self.pilt(vasak, "kast_avatud" if voit else "kast").pack(anchor="w")
        tekst(vasak, f"Võitsid: {voit}!" if voit else "Auhinnakast", 27, True, laius=295).pack(anchor="w", pady=8)
        tekst(vasak, f"Kasti hind {KASTI_HIND} XP", 16, True, "#825416").pack(anchor="w")
        tekst(vasak, self.kasti_vihje(), laius=280).pack(anchor="w", pady=12)
        saab_avada = self.backend.andmed["xp_kogu"] >= KASTI_HIND and self.backend.andmed["auhinnad"]	# Kontrollime, kas auhinnakasti avamiseks on piisavalt XP-d ja vähemalt üks auhind.
        if voit:
            nupp(vasak, "Tagasi retkele", lambda: self.ava("Ülevaade"), "Peamine.TButton").pack(anchor="w")
        elif saab_avada:
            nupp(vasak, "Ava kast", self.ava_kast, "Peamine.TButton").pack(anchor="w")
        else:
            lukus = nupp(vasak, "Kast on lukus", self.ava_kast)
            lukus.configure(image=self.pildid["lukk"], compound="left")
            lukus.state(["disabled"])
            lukus.pack(anchor="w")
        pais = raam(parem)
        pais.pack(fill="x", pady=(0, 12))
        nupp(pais, "+ Lisa auhind", lambda: self.vorm("Auhind")).pack(side="right")
        tekst(pais, "Minu auhinnad", 24, True).pack(side="left")
        if not self.backend.andmed["auhinnad"]:
            tekst(parem, "Millise auhinna võiksid kastist leida?", toon=HALL, laius=255).pack(anchor="w")
        ikoonid = [("film", "#EBE6F9"), ("snakk", KREEM), ("tee", "#DEF1E7"), ("vestlus_auhind", "#FAE8E2")]
        for i, nimi in enumerate(self.backend.andmed["auhinnad"]):
            rida = raam(parem)
            rida.pack(fill="x", pady=7)
            ikoon, taust = ikoonid[i % len(ikoonid)]
            self.pilt(rida, ikoon, taust).pack(side="left", padx=(0, 10))
            tekst(rida, nimi, 16, True, laius=235).pack(side="left")
            tk.Frame(parem, bg=JOON, height=1).pack(fill="x")

    # Käivitame backendi auhinnakasti avamise funktsiooni.
    def ava_kast(self):
        korras, tulemus = self.backend.ava_auhinnakast()
        if korras:
            self.ava("Auhinnad", tulemus)
        else:
            messagebox.showerror("Auhinnakast", tulemus, parent=self.aken)

    # Loome kasutaja sisendile vastava vormi.
    def vorm(self, liik):
        vormid = {
            "Ülesanne": ("Lisa ülesanne", "Ülesande nimetus", self.backend.lisa_ulesanne),
            "Eesmärk": ("Määra eesmärk", "Eesmärgi nimi", self.backend.maara_eesmark),
            "Etapp": ("Lisa etapp", "Etapi nimi", self.backend.lisa_etapp),
            "Auhind": ("Lisa auhind", "Auhinna nimi", self.backend.lisa_auhind),
        }
        pealkiri, silt, tegevus = vormid[liik]
        self.puhasta(TAUST)
        kaart = raam(self.sisu, VALGE, 25, True)
        kaart.pack(anchor="n", pady=18)
        tekst(kaart, pealkiri, 30, True).pack(anchor="w", pady=(0, 18))
        tekst(kaart, silt, 14, True).pack(anchor="w")
        nimi = ttk.Entry(kaart, width=55)
        nimi.pack(fill="x", pady=(5, 14))
        if liik == "Eesmärk":
            nimi.insert(0, self.backend.andmed["eesmark"]["nimi"])
        if liik == "Ülesanne":
            tekst(kaart, "XP väärtus", 14, True).pack(anchor="w")
            xp = ttk.Entry(kaart)
            xp.pack(fill="x", pady=(5, 14))
        viga = tekst(kaart, "", 14, toon="#953C35", laius=330)
        viga.pack(anchor="w")

        # Edastame vormi andmed backendile ja kuvame vajadusel veateate.
        def salvesta(event=None):
            if liik == "Ülesanne":
                try:
                    punktid = int(xp.get())
                except ValueError:
                    viga.configure(text="Sisesta XP väärtuseks positiivne täisarv.")
                    xp.focus_set()
                    return
                tulemus = tegevus(nimi.get(), punktid)
            else:
                tulemus = tegevus(nimi.get())
            if tulemus:
                viga.configure(text=tulemus)
            else:
                if liik == "Ülesanne":
                    self.tehtud = False
                self.ava(self.vaade)

        nupud = raam(kaart)
        nupud.pack(anchor="w", pady=(8, 0))
        nupp(nupud, pealkiri, salvesta, "Peamine.TButton").pack(side="left", padx=(0, 8))
        nupp(nupud, "Loobu", lambda: self.ava(self.vaade)).pack(side="left")
        nimi.bind("<Return>", salvesta)
        if liik == "Ülesanne":
            xp.bind("<Return>", salvesta)
        nimi.focus_set()

# Käivitame programmi graafilise kasutajaliidese.
def main():
    aken = tk.Tk()
    try:
        import backend
        Retkepaevik(aken, backend)
    except (OSError, ValueError, tk.TclError) as viga:
        messagebox.showerror("Retkepäevik", str(viga), parent=aken)
        aken.destroy()
        return
    aken.mainloop()


if __name__ == "__main__":
    main()
