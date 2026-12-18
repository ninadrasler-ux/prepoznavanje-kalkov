# Seznam kalkov in njihovih slovenskih ustreznic

import classla

nlp = classla.Pipeline("sl", processors="tokenize,pos,lemma", verbose=False)

besedilo = input("Vnesi besedilo: ")

doc = nlp(besedilo)

leme = []
leme_po_stavkih = []

for stavek in doc.sentences:
    leme_stavka = []

    for beseda in stavek.words:
        lema = beseda.lemma.lower()
        leme.append(lema)
        leme_stavka.append(lema)

    leme_po_stavkih.append(leme_stavka)
        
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
print("\nLeme v besedilu:")
print(leme)

print("\nNajdeni kalki:")

najdeni = False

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
                print(kalk, "→", ", ".join(ustreznice))
                kalk_najden = True
                najdeni = True
                break

        if kalk_najden:
            break


print("\nMožne kalkirane rabe glede na kontekst:")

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
                print(beseda, "– možna kalkirana raba")
                print("  Možne ustreznice:", ", ".join(podatki["ustreznice"]))
                kontekstni_najdeni = True

            if sportni_zadetek:
                print(beseda, "– možna kalkirana raba (športni pomen)")
                print("  Možne ustreznice:", "; ".join(podatki["športne_ustreznice"]))
                kontekstni_najdeni = True

if not najdeni and not kontekstni_najdeni:
    print("V besedilu ni bilo najdenih kalkov.")
