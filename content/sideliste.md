# Mobilisten: page list and menu (sideliste)

Phase 1, Agent 1 (Arkitekten). Written 30 November 2026.
Menu labels and page titles are in Norwegian (bokmål). Explanations are in English.
Anything marked (ubekreftet) is not confirmed and needs an answer from the company.

URL rules: lower case, Norwegian words, no æ/ø/å (æ = ae, ø = o, å = a), hyphens between words, always a trailing slash.
These paths match the site design: `/`, `/mobiler/`, `/mobiler/<merke>/<modell>/`, `/reparasjon/`, `/butikker/gunerius/` and the other two shops.

## 1. Main menu (hovedmeny)

| # | Menu label | Path | Drop-down content |
|---|---|---|---|
| 1 | Mobiler | /mobiler/ | Brands (Apple, Samsung, Google, Motorola, Nokia og HMD, Doro, Crosscall, Fairphone), "Alle mobiler", "Knappetelefoner", "Seniortelefoner", "Robuste mobiler" |
| 2 | Brukt og som ny | /brukt/ | Brukt iPhone, Brukt Samsung, "Slik graderer vi" |
| 3 | Tilbehør | /tilbehor/ | Deksler, Skjermbeskyttelse, Ladere og kabler, Lyd, Holdere, Klokker og sporing |
| 4 | Reparasjon | /reparasjon/ | iPhone, Samsung, Andre merker, Priser, Reparasjonsgaranti |
| 5 | Innbytte | /innbytte/ | none |
| 6 | Butikker | /butikker/ | Gunerius, Strømmen, Metro |
| 7 | Bedrift | /bedrift/ | none |

Header extras (not menu items): search field, "Klar til bruk" promise link to /klar-til-bruk/, "Kundeservice" link, basket (Handlekurv), phone number 22 22 76 50.

On a phone screen: the seven items in a slide-out menu, with "Finn butikk" and "Bestill reparasjon" as two fixed buttons at the bottom of the menu.

## 2. Footer menu (bunnmeny)

| Column | Links |
|---|---|
| Handle | Mobiler /mobiler/ · Brukt og som ny /brukt/ · Tilbehør /tilbehor/ · Klar til bruk /klar-til-bruk/ · Innbytte /innbytte/ |
| Reparasjon | Bestill reparasjon /reparasjon/ · Priser /reparasjon/priser/ · Reparasjonsgaranti /reparasjon/garanti/ |
| Butikker | Gunerius /butikker/gunerius/ · Strømmen /butikker/strommen/ · Metro /butikker/metro/ |
| Kundeservice | Kontakt oss /kundeservice/kontakt/ · Levering /kundeservice/levering/ · Angrerett og retur /kundeservice/retur/ · Reklamasjon og garanti /kundeservice/reklamasjon/ · Betaling /kundeservice/betaling/ · Ofte stilte spørsmål /kundeservice/sporsmal/ |
| Om Mobilisten | Om oss /om-oss/ · Bedrift /bedrift/ · Kjøpsvilkår /kundeservice/vilkar/ · Personvern /kundeservice/personvern/ · Informasjonskapsler /kundeservice/informasjonskapsler/ |

Footer bottom line: Mobilisten, Norges mobilspesialist. Dataspesialisten AS, org.nr. 977 298 725, Bentsebrugata 11, 0476 Oslo, tlf. 22 22 76 50. Payment and delivery logos only for agreements that exist (ubekreftet: Vipps, Klarna, Bring).

## 3. Page tree (sidetre)

```
/                                         Forside
/mobiler/                                 Mobiler (all new phones)
/mobiler/<merke>/                         Brand page, e.g. /mobiler/apple/, /mobiler/samsung/
/mobiler/<merke>/<modell>/                Product page, e.g. /mobiler/apple/iphone-17-pro/
/mobiler/knappetelefoner/                 Type page
/mobiler/seniortelefoner/                 Type page
/mobiler/robuste-mobiler/                 Type page
/brukt/                                   Brukt og som ny
/brukt/<merke>/                           e.g. /brukt/apple/, /brukt/samsung/
/brukt/<merke>/<modell>/                  Used product page, e.g. /brukt/samsung/galaxy-a54-5g/
/brukt/gradering/                         Slik graderer vi
/tilbehor/                                Tilbehør
/tilbehor/deksler/
/tilbehor/skjermbeskyttelse/
/tilbehor/ladere-og-kabler/
/tilbehor/lyd/
/tilbehor/holdere/
/tilbehor/klokker-og-sporing/
/tilbehor/<kategori>/<produkt>/           Accessory product page
/tilbehor/til/<merke>/<modell>/           "Tilbehør til iPhone 17 Pro" (fits-this-phone page)
/reparasjon/                              Reparasjon (picker and booking)
/reparasjon/<merke>/                      /reparasjon/iphone/, /reparasjon/samsung/, /reparasjon/andre-merker/
/reparasjon/<modell>/                     e.g. /reparasjon/iphone-14-pro/
/reparasjon/<modell>/<feil>/              e.g. /reparasjon/iphone-14-pro/skjermbytte/
/reparasjon/priser/                       Full price list
/reparasjon/garanti/                      Reparasjonsgaranti
/reparasjon/bestill/                      Booking step (not in menu)
/innbytte/                                Innbytte
/butikker/                                Butikker
/butikker/gunerius/
/butikker/strommen/
/butikker/metro/
/bedrift/                                 Bedrift
/klar-til-bruk/                           Klar til bruk
/kundeservice/                            Kundeservice
/kundeservice/kontakt/
/kundeservice/levering/
/kundeservice/retur/
/kundeservice/reklamasjon/
/kundeservice/betaling/
/kundeservice/sporsmal/
/kundeservice/vilkar/
/kundeservice/personvern/
/kundeservice/informasjonskapsler/
/om-oss/                                  Om Mobilisten
/sok/                                     Søk (search results)
/handlekurv/                              Handlekurv
/kasse/                                   Kasse
/kasse/takk/                              Order confirmation
/404/                                     Fant ikke siden
```

Fault slugs (`<feil>`) for repair: `skjermbytte`, `batteribytte`, `ladeport`, `bakglass`, `kamera`. They match the columns in `reparasjon-modeller.csv`. More can be added later (for example `vannskade`, `hoyttaler`), only when the shops confirm they do them.

Repair model slugs: model name in lower case with hyphens, brand left out for iPhone, "galaxy-" kept for Samsung. Examples: `iphone-14-pro`, `iphone-se-2022`, `galaxy-s24-ultra-5g`, `galaxy-a54`.

Note for Agent 2: a repair model page (`/reparasjon/iphone-14-pro/`) and a repair brand page (`/reparasjon/iphone/`) share one URL level. The three brand slugs `iphone`, `samsung`, `andre-merker` and the fixed slugs `priser`, `garanti`, `bestill` are reserved words; everything else at that level is a model.

## 4. Pages one by one

### Forside and shop pages

| Page title | Menu label | Path | Purpose | Content it needs |
|---|---|---|---|---|
| Mobilisten: Norges mobilspesialist | (logo) | / | Show the promise and send people to buy, repair or trade in | Headline with "klar til bruk", three entry points (Mobiler, Reparasjon, Innbytte), a few chosen phones, used phones strip, the three shops with today's hours, repair picker shortcut. No reviews until real ones exist |
| Mobiler | Mobiler | /mobiler/ | All new phones with filters | Product list from the cleaned range, filters (section 5), short intro of two lines |
| [Merke]-mobiler, e.g. "Apple iPhone" | brand name | /mobiler/<merke>/ | All new phones from one brand | Product list, filters, short intro, link to repair and accessories for that brand |
| [Produktnavn], e.g. "Apple iPhone 17 Pro 256 GB Svart" | none | /mobiler/<merke>/<modell>/ | Sell one phone model | Clean name, photos (at least 500 x 500 px), price inc. VAT, stock, storage and colour choice on the same page, "klar til bruk" box, delivery options, pickup in shop, matching accessories, trade-in prompt, key specifications, warranty and complaint rights. One page per model; storage and colour are variants, not separate pages |
| Knappetelefoner | in Mobiler drop-down | /mobiler/knappetelefoner/ | Simple phones with buttons (Nokia, HMD, Doro) | Product list, short guide text |
| Seniortelefoner | in Mobiler drop-down | /mobiler/seniortelefoner/ | Phones made for older users (Doro) | Product list, short guide text |
| Robuste mobiler | in Mobiler drop-down | /mobiler/robuste-mobiler/ | Rugged phones for work and outdoors (Crosscall, Samsung XCover) | Product list, short guide text |
| Brukt og som ny | Brukt og som ny | /brukt/ | All graded used phones | Product list with grade badge, filters including condition, link to grading page |
| Brukt [merke] | brand name | /brukt/<merke>/ | Used phones from one brand | Same as above |
| [Produktnavn] (Brukt, grad A) | none | /brukt/<merke>/<modell>/ | Sell one used model | Grade, battery health (ubekreftet: not shown on the webshop today), what is in the box, warranty length, price, stock per grade and colour |
| Slik graderer vi | in Brukt drop-down | /brukt/gradering/ | Explain the grades honestly | Grade definitions and photos, battery rule, test steps, warranty. Needs facts from the supplier, see `sortiment.md` |
| Tilbehør | Tilbehør | /tilbehor/ | Entry to all accessories | Category tiles, "find tilbehør til din mobil" picker (brand, model) |
| Deksler / Skjermbeskyttelse / Ladere og kabler / Lyd / Holdere / Klokker og sporing | same | /tilbehor/<kategori>/ | One accessory group | Product list, filters, "passer til" model filter first |
| [Produktnavn] | none | /tilbehor/<kategori>/<produkt>/ | Sell one accessory | Clean name, which phones it fits, photos, price, stock |
| Tilbehør til [modell] | none | /tilbehor/til/<merke>/<modell>/ | Everything that fits one phone | Linked from the product page and from the order confirmation |

### Reparasjon, Innbytte, Butikker

| Page title | Menu label | Path | Purpose | Content it needs |
|---|---|---|---|---|
| Reparasjon | Reparasjon | /reparasjon/ | Pick brand, model and fault, see price, book | Picker in three steps, part quality explained (original / kompatibel), time needed, loan phone (ubekreftet), the three shops, drop-in note |
| Reparasjon av iPhone / Samsung / andre merker | in drop-down | /reparasjon/<merke>/ | Model list for one brand | Model grid from `reparasjon-modeller.csv` (38 iPhone, 91 Samsung). "Andre merker" is a request form only, because the old site lists no models there |
| Reparasjon av [modell] | none | /reparasjon/<modell>/ | All repairs for one model | Price table per fault, both part qualities, time, booking button |
| [Feil] [modell], e.g. "Skjermbytte iPhone 14 Pro" | none | /reparasjon/<modell>/<feil>/ | Search landing page for one repair | Fixed price, part quality, time, warranty, book button. Only published when the shop has given a price |
| Priser på reparasjon | in drop-down | /reparasjon/priser/ | The whole price list on one page | Table built from the filled-in CSV |
| Reparasjonsgaranti | in drop-down | /reparasjon/garanti/ | State the written repair warranty | Warranty length and what it covers (ubekreftet: none is published today) |
| Bestill reparasjon | none | /reparasjon/bestill/ | Choose shop and time, give contact details | Shop, date, time, name, phone, e-mail, consent text |
| Innbytte | Innbytte | /innbytte/ | Get a value for an old phone | Model and condition picker, value shown, hand in at shop or collection (ubekreftet), how payment is made, data wiping promise |
| Butikker | Butikker | /butikker/ | Find a shop | Map, the three shops with address, phone and hours |
| Mobilisten Gunerius / Strømmen / Metro | shop name | /butikker/gunerius/ · /butikker/strommen/ · /butikker/metro/ | One shop: hours, map, pickup, repair drop-in | See `butikker.md` |

### Bedrift, Klar til bruk, Kundeservice

| Page title | Menu label | Path | Purpose | Content it needs |
|---|---|---|---|---|
| Mobilisten Bedrift | Bedrift | /bedrift/ | Phones for companies | Invoice and credit terms (ubekreftet), contact form, volume set-up, link to the Dataspesialisten webshop for other IT products |
| Klar til bruk | header link | /klar-til-bruk/ | Explain the promise | Charged, updated, screen glass fitted, same day in Oslo. Exact cut-off time, delivery area and price (ubekreftet) |
| Kundeservice | header and footer | /kundeservice/ | Entry to all help pages | Tiles to the pages below, phone and opening hours |
| Kontakt oss | footer | /kundeservice/kontakt/ | Reach the company | Phone 22 22 76 50, e-mail (new address ubekreftet), form, company details |
| Levering | footer | /kundeservice/levering/ | Delivery options and prices | Posten/Bring, same-day courier, pickup in shop (all ubekreftet until agreements are confirmed) |
| Angrerett og retur | footer | /kundeservice/retur/ | 14-day withdrawal right and how to return | New text; the old terms exclude phones that have been switched on with a SIM, which must be reviewed against current law |
| Reklamasjon og garanti | footer | /kundeservice/reklamasjon/ | Complaint rights | Five-year complaint period for phones, how to complain, repair warranty |
| Betaling | footer | /kundeservice/betaling/ | Payment methods | Vipps, Klarna, cards, invoice for companies (ubekreftet) |
| Ofte stilte spørsmål | footer | /kundeservice/sporsmal/ | Short answers | Written from real questions the shops get |
| Kjøpsvilkår | footer | /kundeservice/vilkar/ | Terms of sale | New text (Phase 1, later task) |
| Personvern | footer | /kundeservice/personvern/ | Privacy statement | New text |
| Informasjonskapsler | footer | /kundeservice/informasjonskapsler/ | Cookie information and consent settings | New text, consent-based |
| Om Mobilisten | footer | /om-oss/ | Who is behind the shop | Dataspesialisten AS, the three shops, the specialist promise |
| Søk | search field | /sok/ | Search results | Products, repair models and help pages |
| Handlekurv, Kasse, Takk for bestillingen | basket icon | /handlekurv/ · /kasse/ · /kasse/takk/ | Buy | Accessory suggestions in the basket, delivery and pickup choice in checkout |
| Fant ikke siden | none | /404/ | Catch dead links | Search field and the three entry points |

## 5. Filters per category page

Sorting on all product lists: Anbefalt (default), Pris lav til høy, Pris høy til lav, Nyeste.
Always visible switch: "På lager" and "Hent i butikk i dag" (with shop choice, ubekreftet until shop stock is available as data).

| Page | Filters, in this order |
|---|---|
| /mobiler/ | Merke · Pris (slider and fixed bands: under 3 000, 3 000 to 6 000, 6 000 to 10 000, over 10 000 kr) · Lagring (64, 128, 256, 512 GB, 1 TB) · Farge (grouped: svart, hvit, blå, grønn, rosa, grå/sølv, gull, andre) · Modellserie (shown after a brand is chosen) · Type (smarttelefon, knappetelefon, seniortelefon, robust) |
| /mobiler/<merke>/ | Modellserie · Pris · Lagring · Farge |
| /mobiler/knappetelefoner/, /seniortelefoner/, /robuste-mobiler/ | Merke · Pris · Farge |
| /brukt/ and /brukt/<merke>/ | Tilstand (Som ny, Grad A, Grad B; final names depend on the grading decision) · Merke · Modellserie · Pris · Lagring · Farge · Batterihelse (ubekreftet: only if the supplier gives the figure) |
| /tilbehor/ and all accessory categories | Passer til (merke, then modell) · Merke (accessory maker) · Pris · Farge |
| /tilbehor/deksler/ | plus Type (bakdeksel, lommebokdeksel, robust deksel) · MagSafe (ja/nei) |
| /tilbehor/skjermbeskyttelse/ | plus Type (herdet glass, film, personvernglass, kameraglass) |
| /tilbehor/ladere-og-kabler/ | plus Type (vegglader, billader, trådløs lader, kabel, powerbank) · Kontakt (USB-C, Lightning) · Effekt |
| /tilbehor/lyd/ | plus Type (ørepropper, hodetelefoner, høyttaler) |
| /reparasjon/<merke>/ | No filters; a search field for the model name and series tabs (for Samsung: S, A, Note, XCover) |

Colour filter: products keep the maker's own colour name on the page ("Obsidian", "Nile Green"), and each is mapped to one of the grouped filter colours.

## 6. Open points for this file

- Shop slugs assume the shops take the Mobilisten name (decision 2 in the plan).
- /innbytte/ collection at the door, loan phone during repair, and same-day delivery terms are in the plan but not confirmed as services that exist today.
- Battery health as a filter and product fact depends on the used-phone supplier.
- "Andre merker" repair: the old site has an "Andre" filter but no models were listed under it.
