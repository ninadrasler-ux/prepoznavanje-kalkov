import torch

import threading

import customtkinter as ctk

import classla

import tkinter as tk

from PIL import Image, ImageDraw, ImageFont, ImageFilter

# Nalaganje jezikovnega modela
nlp = None

torch.set_num_threads(1)
torch.set_num_interop_threads(1)

# Nalaganje jezikovnega modela v ozadju
def nalozi_model():
    global nlp, model_napaka

    try:
        nlp = classla.Pipeline(
            "sl",
            processors="tokenize,pos,lemma",
            verbose=False
        )
    except Exception as e:
        model_napaka = str(e)

kalki = {
    "imamo to": ["uspelo nam je", "zmoremo"],
    "narediti razliko": ["prispevati k spremembi", "vplivati"],
    "vzeti v obzir": ["upoštevati"],
    "epski": ["nepozaben", "izjemen", "veličasten"],
    "grafičen": ["nazoren", "surov", "pretresljiv"],
    "mapa": ["zemljevid", "načrt"],
    "lista": ["seznam"],
    "na dnevni bazi": ["vsak dan", "vsakodnevno"],
    "pod črto": ["na koncu koncev", "skratka"],
    "deliti": ["objaviti naprej", "posredovati", "zaupati"],
    "na koncu dneva": ["navsezadnje", "končno"],
    "voda pod mostom": ["lanski sneg", "kar je bilo, je bilo"],
}

# Kalki, pri katerih je pomemben sobesedilni kontekst

kontekstni_kalki = {
    "dostaviti": {
        "kontekst": [
            "novica", "vest", "sporočilo", "informacija"
        ],
        "ustreznice": [
            "sporočiti", "posredovati"
        ],
        "športni_kontekst": [
            "predstava", "igra", "pričakovanje",
            "košarkar", "nogometaš", "športnik",
            "igralec", "ekipa", "tekma", "sezona", "zvezdnik"
        ],
        "športne_ustreznice": [
            "pokazati, kaj zna",
            "izpolniti pričakovanja",
            "odigrati dobro",
            "uspešno nastopiti"
        ]
    },
    "nasloviti": {
        "kontekst": [
            "problem", "vprašanje", "izziv", "težava"
        ],
        "ustreznice": [
            "obravnavati", "lotiti se",
            "ukvarjati se", "reševati"
        ]
    },
    "patetičen": {
        "kontekst": [
            "človek", "oseba", "izgovor",
            "poskus", "prizadevanje", "vedenje"
        ],
        "ustreznice": [
            "beden", "pomilovanja vreden"
        ]
    }
}

# Analiza besedila
def analiziraj_besedilo(besedilo):

    doc = nlp(besedilo)

    leme_po_stavkih = []

    for stavek in doc.sentences:
        leme_stavka = []

        for beseda in stavek.words:
            lema = beseda.lemma.lower()
            leme_stavka.append(lema)

        leme_po_stavkih.append(leme_stavka)

    izpis = []
    najdeni = False

    # Iskanje običajnih kalkov
    izpis.append("Najdeni kalki:")

    for kalk, ustreznice in kalki.items():

        kalk_doc = nlp(kalk)
        kalk_leme = []

        for stavek in kalk_doc.sentences:
            for beseda in stavek.words:
                kalk_leme.append(beseda.lemma.lower())

        kalk_najden = False

        for leme_stavka in leme_po_stavkih:

            for i in range(len(leme_stavka)):

                if leme_stavka[i] != kalk_leme[0]:
                    continue

                pozicija = i

                for naslednja_lema in kalk_leme[1:]:
                    naslednja_pozicija = None

                    for j in range(pozicija + 1, min(pozicija + 4, len(leme_stavka))):
                        if leme_stavka[j] == naslednja_lema:
                            naslednja_pozicija = j
                            break

                    if naslednja_pozicija is None:
                        break

                    pozicija = naslednja_pozicija

                else:
                    izpis.append(
                        kalk + " → " + ", ".join(ustreznice)
                    )
                    kalk_najden = True
                    najdeni = True
                    break

            if kalk_najden:
                break

    # Iskanje možnih kalkiranih rab glede na kontekst
    izpis.append("")
    izpis.append("Možne kalkirane rabe glede na kontekst:")

    kontekstni_najdeni = False

    for leme_stavka in leme_po_stavkih:

        for beseda, podatki in kontekstni_kalki.items():

            if beseda in leme_stavka:

                splosni_zadetek = False
                sportni_zadetek = False

                if "kontekst" in podatki:
                    for kontekstna_lema in podatki["kontekst"]:
                        if kontekstna_lema in leme_stavka:
                            splosni_zadetek = True
                            break

                if "športni_kontekst" in podatki:
                    for kontekstna_lema in podatki["športni_kontekst"]:
                        if kontekstna_lema in leme_stavka:
                            sportni_zadetek = True
                            break

                if splosni_zadetek:
                    izpis.append(beseda + " – možna kalkirana raba")
                    izpis.append(
                        "  Možne ustreznice: " +
                        ", ".join(podatki["ustreznice"])
                    )
                    kontekstni_najdeni = True
                    izpis.append("")

                if sportni_zadetek:
                    izpis.append(
                        beseda + " – možna kalkirana raba (športni pomen)"
                    )
                    izpis.append(
                        "  Možne ustreznice: " +
                        "; ".join(podatki["športne_ustreznice"])
                    )
                    kontekstni_najdeni = True
                    izpis.append("")

    if not najdeni:
        izpis.insert(1, "–")

    if not kontekstni_najdeni:
        izpis.append("–")

    return "\n".join(izpis)
        
# Nastavitve videza
ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

# Glavno okno
okno = ctk.CTk()
okno.title("Prepoznavanje kalkov")
okno.geometry("850x650")
okno.configure(fg_color="#DCECF3")

# Naslov
naslov = ctk.CTkLabel(
    okno,
    text="Prepoznavanje kalkov",
    font=("Segoe UI", 28, "bold"),
    text_color="#263B3A"
)
naslov.pack(pady=(35, 8))

# Podnaslov
podnaslov = ctk.CTkLabel(
    okno,
    text="Orodje za prepoznavanje možnih kalkiranih izrazov v slovenščini",
    font=("Segoe UI", 14),
    text_color="#687775"
)
podnaslov.pack(pady=(0, 30))

# Okvir za obe besedilni polji
polja = ctk.CTkFrame(okno, fg_color="transparent")
polja.pack(padx=35, pady=(0, 12), fill="both", expand=True)

polja.grid_columnconfigure(0, weight=1, uniform="stolpci")
polja.grid_columnconfigure(1, weight=1, uniform="stolpci")
polja.grid_rowconfigure(1, weight=1)

# Naslova polj
naslov_vnos = ctk.CTkLabel(
    polja,
    text="Besedilo za analizo",
    font=("Segoe UI", 15, "bold"),
    text_color="#263B3A"
)
naslov_vnos.grid(row=0, column=0, pady=(0, 10))

naslov_rezultati = ctk.CTkLabel(
    polja,
    text="Možni kalki in predlagane ustreznice",
    font=("Segoe UI", 15, "bold"),
    text_color="#263B3A"
)
naslov_rezultati.grid(row=0, column=1, pady=(0, 10))

# Levo polje za vnos
vnos = ctk.CTkTextbox(
    polja,
    width=350,
    height=280,
    font=("Segoe UI", 14),
    text_color="#263B3A",
    fg_color="#FFFFFF",
    border_width=1,
    border_color="#D0E0E7",
    corner_radius=14,
    wrap="word"
)
vnos.grid(row=1, column=0, padx=(0, 10), sticky="nsew")

# Okvir desnega polja za rezultate
okvir_rezultati = ctk.CTkFrame(
    polja,
    fg_color="#FFFFFF",
    border_width=1,
    border_color="#D0E0E7",
    corner_radius=14
)
okvir_rezultati.grid(
    row=1,
    column=1,
    padx=(10, 0),
    sticky="nsew"
)

# Besedilno polje za rezultate
rezultati = tk.Text(
    okvir_rezultati,
    font=("Segoe UI", 12),
    width=40,
    height=14,
    fg="#263B3A",
    bg="#FFFFFF",
    wrap="word",
    relief="flat",
    borderwidth=0,
    highlightthickness=0,
    padx=10,
    pady=10
)
rezultati.pack(
    fill="both",
    expand=True,
    padx=5,
    pady=5
)

# Začetno navodilo v levem polju
namig = "Prilepi ali vnesi besedilo"

vnos.insert("1.0", namig)
vnos.configure(text_color="#87999F")

# Odstranitev navodila ob začetku vnosa
def odstrani_namig(event):
    if vnos.get("1.0", "end-1c") == namig:
        vnos.delete("1.0", "end")
        vnos.configure(text_color="#263B3A")

# Ponovni prikaz navodila, če je polje prazno
def prikazi_namig(event):
    if not vnos.get("1.0", "end-1c").strip():
        vnos.insert("1.0", namig)
        vnos.configure(text_color="#87999F")

vnos.bind("<FocusIn>", odstrani_namig)
vnos.bind("<FocusOut>", prikazi_namig)


# Izdelava slike gumba
def ustvari_gumb_sliko(barva_zacetek, barva_konec):
    sirina = 440
    visina = 110

    slika = Image.new("RGBA", (sirina, visina), (0, 0, 0, 0))

    # Rahla senca
    senca = Image.new("RGBA", (sirina, visina), (0, 0, 0, 0))
    risanje_sence = ImageDraw.Draw(senca)
    risanje_sence.rounded_rectangle(
        (8, 5, 432, 98),
        radius=24,
        fill=(30, 65, 80, 65)
    )
    senca = senca.filter(ImageFilter.GaussianBlur(7))
    slika.alpha_composite(senca)

    # Barvni preliv
    preliv = Image.new("RGB", (sirina, visina))
    zac = tuple(int(barva_zacetek[i:i+2], 16) for i in (1, 3, 5))
    kon = tuple(int(barva_konec[i:i+2], 16) for i in (1, 3, 5))

    for y in range(visina):
        for x in range(sirina):
            t = (x + y) / (sirina + visina)
            barva = tuple(
                int(zac[i] * (1 - t) + kon[i] * t)
                for i in range(3)
            )
            preliv.putpixel((x, y), barva)

    # Zaobljeni robovi
    maska = Image.new("L", (sirina, visina), 0)
    risanje = ImageDraw.Draw(maska)
    risanje.rounded_rectangle(
        (8, 0, 432, 90),
        radius=24,
        fill=255
    )

    preliv_rgba = preliv.convert("RGBA")
    preliv_rgba.putalpha(maska)
    slika.alpha_composite(preliv_rgba)

    # Napis
    risanje = ImageDraw.Draw(slika)
    pisava = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 28)
    napis = "Prepoznaj možne kalke"
    okvir = risanje.textbbox((0, 0), napis, font=pisava)
    x = (sirina - (okvir[2] - okvir[0])) / 2
    y = (visina - (okvir[3] - okvir[1])) / 2 - okvir[1] - 5
    risanje.text((x, y), napis, font=pisava, fill="white")

    return slika


# Običajni in svetlejši videz ob prehodu miške
slika_gumba = ustvari_gumb_sliko("#58B7C0", "#347A98")
slika_gumba_hover = ustvari_gumb_sliko("#69C5CC", "#438FAF")

gumb_slika = ctk.CTkImage(
    light_image=slika_gumba,
    dark_image=slika_gumba,
    size=(220, 55)
)

gumb_hover_slika = ctk.CTkImage(
    light_image=slika_gumba_hover,
    dark_image=slika_gumba_hover,
    size=(220, 55)
)

# Prikaz gumba
gumb = ctk.CTkLabel(
    okno,
    text="",
    image=gumb_slika,
    cursor="hand2"
)
gumb.pack(pady=(0, 5))

# Učinek ob prehodu miške
gumb.bind(
    "<Enter>",
    lambda event: gumb.configure(image=gumb_hover_slika)
)
gumb.bind(
    "<Leave>",
    lambda event: gumb.configure(image=gumb_slika)
)

# Obvestilo o stanju programa
status = ctk.CTkLabel(
    okno,
    text="",
    font=("Segoe UI", 13, "bold"),
    text_color="#347A98"
)
status.pack(pady=(0, 0))

# Stanje nalaganja modela
model_nalaganje = False
model_napaka = None
analiza_v_teku = False

# Preverjanje, ali je model že naložen
def preveri_nalaganje():

    if nlp is not None:
        status.configure(
            text="Jezikovni model je pripravljen. 😊",
            text_color="#8064A6"
        )
        zacetek_analize()
        return

    if model_napaka is not None:
        model_nalaganje = False
        status.configure(text="Pri nalaganju modela je prišlo do napake.")
        return

    okno.after(200, preveri_nalaganje)


# Začetek analize
def zacetek_analize():

    global analiza_v_teku

    if analiza_v_teku:
        return

    besedilo = vnos.get("1.0", "end-1c").strip()

    if not besedilo or besedilo == namig:
        status.configure(text="Najprej vnesi besedilo za analizo.")
        return

    analiza_v_teku = True
    status.configure(text="Analiziram besedilo ...")

    threading.Thread(
        target=izvedi_analizo,
        args=(besedilo,),
        daemon=True
    ).start()


# Izvedba analize v ozadju
def izvedi_analizo(besedilo):

    try:
        rezultat = analiziraj_besedilo(besedilo)
        napaka = None

    except Exception as e:
        rezultat = ""
        napaka = str(e)

    okno.after(0, prikazi_rezultat, rezultat, napaka)


# Prikaz rezultatov
def prikazi_rezultat(rezultat, napaka):

    global analiza_v_teku

    analiza_v_teku = False

    rezultati.delete("1.0", "end")

    if napaka is not None:
        status.configure(text="Pri analizi je prišlo do napake.")
        rezultati.insert("1.0", napaka)
        return

    rezultati.insert("1.0", rezultat)

    

    for naslov in [
        "Najdeni kalki:",
        "Možne kalkirane rabe glede na kontekst:"
    ]:
        zacetek = rezultati.search(naslov, "1.0", "end")

        if zacetek:
            konec = f"{zacetek} lineend"
            rezultati.tag_add("poudarek", zacetek, konec)

    # Oblikovanje najdenih izrazov
    rezultati.tag_config(
        "poudarek",
        font=("Segoe UI", 12, "bold")
    )


    rezultati.tag_config(
        "zadetek",
        font=("Segoe UI", 12, "bold"),
        foreground="#347A98"
    )

    # Samodejno označevanje izrazov iz obeh slovarjev
    for izraz in list(kalki.keys()) + list(kontekstni_kalki.keys()):
        zacetek = "1.0"

        while True:
            zacetek = rezultati.search(izraz, zacetek, "end")

            if not zacetek:
                break

            konec = f"{zacetek}+{len(izraz)}c"
            rezultati.tag_add("zadetek", zacetek, konec)
            zacetek = konec

    status.configure(
        text="Analiza je končana. 😊",
        text_color="#8064A6"
    )


# Odziv na klik gumba
def zagon_analize(event=None):

    global model_nalaganje

    if nlp is not None:
        zacetek_analize()
        return

    if model_nalaganje:
        return

    model_nalaganje = True
    status.configure(
        text="Pripravljam jezikovni model. Prosim, počakaj ..."
    )

    threading.Thread(target=nalozi_model, daemon=True).start()

    okno.after(200, preveri_nalaganje)


# Povezava gumba s funkcijo
gumb.bind("<Button-1>", zagon_analize)

# Začetek programa
okno.mainloop()
