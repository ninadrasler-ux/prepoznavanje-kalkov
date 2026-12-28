
# Prepoznavanje kalkov v slovenščini

![Grafični uporabniški vmesnik programa](posnetek-vmesnika.png)

Python orodje za prepoznavanje izbranih kalkov in možnih kalkiranih rab v slovenskih besedilih. Program uporablja jezikovni model CLASSLA za jezikovno analizo, lematizacijo in iskanje izrazov v besedilu.

## O projektu

Dolgoletne lektorske izkušnje so me napeljale na misel, da bi nam bilo pri ustvarjanju besedil lahko v pomoč preprosto orodje. Kadar se nam bodisi mudi bodisi naletimo na umetniško blokado ali pa - roko na srce - podležemo miselni lenobi, se namreč radi zatečemo k že dodobra zlajnanim ali pa izrazito pogovornim frazam, ki v resna besedila ne sodijo. Tako se mi je utrnila ideja o orodju za prepoznavanje slogovno nekoliko oporečnih besednih zvez, ki bi obenem ponudilo ustreznejše izraze glede na sobesedilo. Odločila sem se, da začnem pri KALKIH.  


Program prepoznava:

- izbrane besedne zveze in izraze, ki bi utegnile predstavljati kalkirane rabe,
- izraze, katerih ustreznost je odvisna od sobesedila,
- možne slovenske ustreznice oziroma pomenske alternative.

Pri kontekstno odvisnih izrazih program upošteva tudi širši besedilni kontekst; ti izrazi namreč sami po sebi niso nujno kalki. Predlagane ustreznice pa so namenjene zgolj kot **pomoč pri jezikovnem pregledu, in ne kot samodejni popravki**.

Projekt vključuje prvotno različico programa in različico z grafičnim uporabniškim vmesnikom.

## Tehnologije

- Python 3.12
- CLASSLA – jezikovna analiza slovenskega besedila
- CustomTkinter – grafični uporabniški vmesnik
- Tkinter – prikaz in oblikovanje rezultatov
- Pillow – grafični elementi vmesnika

## Namestitev

1. Namestite Python 3.12.
2. Prenesite ali klonirajte ta repozitorij.
3. V ukazni vrstici odprite mapo projekta.
4. Namestite potrebne knjižnice z ukazom:

   `pip install -r requirements.txt`

Ob prvi uporabi se po potrebi samodejno prenese tudi slovenski jezikovni model CLASSLA. Za prenos je potrebna internetna povezava.

## Uporaba

Zaženite grafični uporabniški vmesnik:

`python prepoznavanje_kalkov_gui.py`

1. V levo polje prilepite ali vnesite slovensko besedilo.
2. Kliknite gumb za analizo.
3. Rezultati se prikažejo v desnem polju, razdeljeni pa so na **najdene kalke** in **možne kalkirane rabe glede na kontekst** (t. i. kontekstne kalke).

**Pomembno:** Nalaganje jezikovnega modela ob prvem zagonu lahko traja približno dve minuti. Program sporoči, kdaj je analiza končana (izpis na dnu vmesnika).

## Omejitve

Orodje temelji na vnaprej določenem naboru izrazov in kontekstnih pravil, zato **rezultati niso izčrpen seznam vseh kalkov v slovenščini**. Končna presoja prepoznanih izrazov in predlaganih ustreznic je prepuščena uporabniku, saj je pri kontekstnih kalkih odvisna od konkretnega besedila (sobesedila). Pomembno omejitev pa predstavljajo tudi besedne zveze, v katere je vrinjenih več besed, ki so del konkretnega besedila, saj program takšnih 'razbitih' besednih zvez ne prepozna kot kalke, opredeljene v izhodiščnem naboru. Podobno velja za besedne zveze, pri katerih je besedni red v konkretnem stavku drugačen, kot je navedeno v vnaprej določenem naboru.  

Projekt se tako še razvija :). Nabor izrazov in pravila prepoznavanja bom dopolnjevala postopoma.
