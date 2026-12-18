
# Prepoznavanje kalkov v slovenščini

![Grafični uporabniški vmesnik programa](posnetek-vmesnika.png)

Python orodje za prepoznavanje izbranih kalkov in možnih kalkiranih rab v slovenskih besedilih. Program uporablja jezikovni model CLASSLA za jezikovno analizo, lematizacijo in iskanje izrazov v besedilu.

## O projektu

Orodje je nastalo iz zanimanja za jezikovno rabo, jezikovne kalke in možnosti uporabe jezikovnih tehnologij pri analizi slovenskih besedil.

Program prepoznava:

- izbrane besedne zveze in izraze, ki lahko predstavljajo kalkirane rabe;
- izraze, katerih ustreznost je odvisna od sobesedila;
- možne slovenske ustreznice oziroma pomenske alternative.

Pri kontekstno odvisnih izrazih program upošteva tudi širši besedilni kontekst. Predlagane ustreznice so namenjene kot pomoč pri jezikovnem pregledu, ne kot samodejni popravki.

Projekt vključuje prvotno različico programa in različico z grafičnim uporabniškim vmesnikom.

## Tehnologije

- Python 3.12
- CLASSLA – jezikovna analiza slovenskega besedila
- CustomTkinter – grafični uporabniški vmesnik
- Tkinter – prikaz in oblikovanje rezultatov
- Pillow – grafični elementi vmesnika

## Namestitev

1. Namesti Python 3.12.
2. Prenesi ali kloniraj ta repozitorij.
3. V ukazni vrstici odpri mapo projekta.
4. Namesti potrebne knjižnice z ukazom:

   `pip install -r requirements.txt`

Ob prvi uporabi se po potrebi samodejno prenese tudi slovenski jezikovni model CLASSLA. Za prenos je potrebna internetna povezava.

## Uporaba

Zaženi grafični uporabniški vmesnik:

`python prepoznavanje_kalkov_gui.py`

1. V levo polje prilepi ali vnesi slovensko besedilo.
2. Klikni gumb za analizo.
3. Rezultati se prikažejo v desnem polju, ločeno na najdene kalke in možne kalkirane rabe glede na kontekst.

**Pomembno:** Analiza besedila lahko traja približno dve minuti, odvisno od njegove dolžine. Med analizo počakaj, da program sporoči, da je končana.

## Omejitve

Orodje temelji na vnaprej določenem naboru izrazov in kontekstnih pravil. Rezultati zato niso izčrpen seznam vseh kalkov v slovenščini. Prepoznani izrazi in predlagane ustreznice zahtevajo presojo glede na konkretno besedilo.

Projekt je v razvoju, nabor izrazov in pravila prepoznavanja pa je mogoče postopoma dopolnjevati.
