# Mobilisten: product range (sortiment)

Phase 1, Agent 1 (Arkitekten). Written 30 November 2026.
Sources: webshop.dataspesialisten.no and mobil-experten.no, read from outside on 30 November 2026.
Anything marked (ubekreftet) is not confirmed. Nothing here is invented; where a number is missing it is because the site did not show it.

## 1. What could and could not be read

### Read

- The category tree of the webshop and the product counts the site states.
- Page 1 of 8 of Mobiltelefoner: 60 of 452 products, the 60 cheapest.
- Page 1 of 27 of Mobiltelefontilbehør: 60 of 1,590 products, the 60 cheapest.
- Brand pages for Apple, Samsung, Nokia, HMD, Doro, Motorola, Honor, Huawei, Sony, Google, Nothing, Fairphone, Crosscall, Realme, Ulefone, ZTE and HTC (first page of each, up to 60 products, cheapest first).
- One used-phone product page (Samsung Galaxy A54 5G, grade A).
- The terms page (Salgs- og leveringsvilkår).
- mobil-experten.no: front page, Butikker and Tjenester with the full repair model list.

### Not read, and why

- **Pages 2 to 8 of Mobiltelefoner and pages 2 to 27 of Mobiltelefontilbehør.** The page links are not ordinary web addresses (the page reloads itself with a script), so they cannot be followed from outside. Adding `?page=2` and similar returns page 1 again. About 392 phones and 1,530 accessories in these categories are therefore not in the files.
- **Sorting and page size** could not be changed for the same reason. Every list came back sorted by price, cheapest first. This means the read part of the phone category is the cheap and old end; the expensive end (new iPhone and Samsung Galaxy S models) is not in the sample.
- **Apple and Samsung phones.** Their brand pages hold 158 and 686 products and the first page is filled with cheap accessories. Only two Apple phones and no further Samsung phones could be read there.
- **Motorola:** 83 products, first page is only service and licence products. Only the one phone on the category page was read.
- **LG and OnePlus/Xiaomi:** LG could not be fetched (rate limit); Xiaomi and OnePlus are not on the brand list at all.
- **Search:** a search for "iphone" returned no results from outside.
- **Sitemap:** not available.
- **Product descriptions:** the one used-phone page read had only a title, price and stock. No description, no battery health, no warranty text.
- **Stock figures** are as shown at the moment of reading. A few Huawei and Sony stock figures differed between the category page and the brand page; the category page figure is used in the CSV. Treat all stock figures as a snapshot.

To get the full list, the company should export the product file from the shop system or ask the distributor for the feed. That is the quickest fix and is already the first question in the plan.

## 2. What is on the webshop today

### 2.1 The Telefoni category

| Category | Products stated by the site | Pages (60 per page) | Carried to Mobilisten |
|---|---|---|---|
| Mobiltelefoner | 452 | 8 | Yes, after cleaning |
| Mobiltelefontilbehør | 1,590 | 27 | Yes, after cleaning |
| Telefon & Videokonf | not read | not read | No (desk and conference phones stay on the Dataspesialisten webshop) |

The category pages have no brand filter, no sub-categories and no counts per brand. Sorting choices are Relevans, Pris, Navn, Varenr., Nye produkter and Populært.

### 2.2 Phones on page 1 of Mobiltelefoner (60 of 452), by real brand

Price range of these 60: 687 kr to 3,645 kr inc. VAT.

| Brand (real) | Products | Keep | Notes |
|---|---|---|---|
| Samsung | 21 | 3 | 17 are older models (about 2011 to 2021) sold as old stock; 2 are used (grade A and C); 2 are Galaxy A18 |
| Sony | 10 | 0 | All Xperia models from 2012 to 2016; 3 are listed under the brand "Nokia" |
| Huawei | 8 | 0 | Models from 2014 to 2018; one is a watch with phone specifications in the name |
| Doro | 7 | 7 | Leva and Aurora, current range |
| Nokia | 5 | 3 | 105, 235 and 3210 kept; Nokia 3 and Nokia 8 are old |
| Microsoft (Lumia) | 2 | 0 | Windows phones from 2015, listed under "Nokia" |
| Honor | 2 | 0 | Name is only a part number |
| Crosscall, HMD, Motorola, Apple | 1 each | 3 | Apple one is a used grade C iPhone SE |
| Not a phone | 1 | 0 | "DORO devolo Mesh Wifi 2" |
| **Total** | **60** | **16** | |

So on the first page, 44 of 60 products (73 %) would be dropped. This share will be lower on the later pages, which hold the current models, but it could not be measured.

### 2.3 Phones found on brand pages (category not confirmed)

The brand pages show all of a brand's products in every category, so these 61 products are phones by name but their category could not be confirmed.

| Brand | Products on the brand page | Phones read | Notes |
|---|---|---|---|
| Google | 49 | 28 | Pixel 9a, 10, 10 Pro, 11, 11 Pro, 11 Pro XL, 11 Pro Fold. Many are listed twice with different part numbers and prices |
| Crosscall | 21 | 7 (plus 1 on the category page) | Core and Stellar series |
| Realme | 8 | 8 | C100, 16 Pro, 16 Pro+, GT 8 Pro |
| Honor | 7 | 5 (plus 2 on the category page) | Only "Honor 400 Lite" has a real name; six are part numbers only |
| Doro | 18 | 4 | Aurora 21 and 31, and a desk phone priced at 9,002 kr |
| Huawei | 49 | 3 | P9 twice, Honor 8 a second time. The rest are watches, routers and earbuds |
| ZTE | 5 | 3 | One named phone (Nubia Neo 5 GT) |
| Apple | 158 | 1 | iPhone 7 128 GB |
| Fairphone | 1 | 1 | Fairphone 6 |
| Ulefone | 1 | 1 | Armor 28 Ultra Thermal |
| Nokia | 10 | 0 new | All ten were already on the category page |
| HMD | 1 | 0 new | Already on the category page |
| Samsung | 686 | 0 | First page is accessories only |
| Motorola | 83 | 0 | First page is service products only |
| Sony | 94 | 0 new | Same old Xperia models |
| Nothing | 3 | 0 | Only CMF watches |
| HTC | 1 | 0 | A VR accessory |

All 121 phones read are in `produkter-eksempel.csv`: 60 from the category page and 61 from brand pages. 55 are marked keep = ja.

### 2.4 Accessories on page 1 of Mobiltelefontilbehør (60 of 1,590)

Price range of these 60: 19 kr to 90 kr inc. VAT. No 1 kr items were on the pages read.

| Maker | Products on page 1 | Types |
|---|---|---|
| dbramante1928 | 17 | Cases (Nuuk, Greenland) |
| KEY | 17 | Cases, wallet cases, screen glass |
| Cellular Line | 11 | Cases, car charger, car holder |
| OtterBox | 6 | Belt holsters for Defender cases |
| Celly, Xceed, Speck, iiglo, Brightstar, Telia, OEM | 1 each | Bike holder, charger base, MagSafe wallet, case, a fitting service, SIM cards |

Phones the accessories fit, as far as the names say: iPhone 6/7/8, SE, 12, 13, 14, 15, 16, 17, Air; Samsung Galaxy A12/A32, A17, A36, A56, S22 to S25, S24 FE, XCover 7 and 7 Pro; Google Pixel 10a; Nokia 6.

Problems seen on this one page:
- Two SIM cards (Telenor "Multi-SIM Int" and Telia "Multisim") at 19 kr, sold as products.
- A service sold as a product: "Påsetting Skjermbeskyttelse BrightStar", 81 kr.
- Names in supplier shorthand: "IP12 Pro Max", "SAM S23 Ultra", "ACCS", "B2B", "Bulk", "P.PACK".
- Wrong fit data: a Galaxy XCover Pro case is listed as fitting Apple.
- Cases for very old phones (iPhone 6/7/8, Nokia 6, iPhone 12 mini).
- Mixed languages in names (Norwegian, Danish, English).

Other accessory makers confirmed on the brand list: PanzerGlass, Anker. Their products were not read.

## 3. Proposed Mobilisten category tree

```
Mobiler                         /mobiler/
  Apple                         /mobiler/apple/
  Samsung                       /mobiler/samsung/
  Google                        /mobiler/google/
  Motorola                      /mobiler/motorola/
  Nokia og HMD                  /mobiler/nokia/
  Doro                          /mobiler/doro/
  Crosscall                     /mobiler/crosscall/
  Fairphone                     /mobiler/fairphone/
  (Honor, Realme, ZTE/Nubia: open question)
  Types across brands:
    Knappetelefoner             /mobiler/knappetelefoner/
    Seniortelefoner             /mobiler/seniortelefoner/
    Robuste mobiler             /mobiler/robuste-mobiler/

Brukt og som ny                 /brukt/
  Brukt iPhone                  /brukt/apple/
  Brukt Samsung                 /brukt/samsung/

Tilbehør                        /tilbehor/
  Deksler                       /tilbehor/deksler/
  Skjermbeskyttelse             /tilbehor/skjermbeskyttelse/
  Ladere og kabler              /tilbehor/ladere-og-kabler/
  Lyd                           /tilbehor/lyd/
  Holdere                       /tilbehor/holdere/
  Klokker og sporing            /tilbehor/klokker-og-sporing/
```

One product page per phone model. Storage and colour are choices on that page, not separate pages.

## 4. What carries over and what is dropped

Apply the rules in this order. The first rule that matches decides.

| # | Rule | Result | Examples from the site |
|---|---|---|---|
| 1 | Not a mobile phone or phone accessory | Drop | "DORO devolo Mesh Wifi 2", Huawei Watch GT with phone specifications, Sony Xperia Tablet Z3 Compact, Doro desk phone 4100H, routers, SIM cards |
| 2 | Name is only a code or part number, so the model is unknown | Drop until identified | "HONOR 5109CMDQ", "ZTE 123439901113", "sony-xperia-z1-compact-200350" (the same kind of fault as "sams20pg985ds128grey") |
| 3 | Price of 1 kr, 0 kr or clearly wrong | Drop until the price is fixed | None at 1 kr on the pages read. Suspicious prices seen: Doro desk phone 9,002 kr; Pixel 10 128 GB (14,075 kr) dearer than Pixel 11 256 GB; "TN" variants 4,000 to 5,600 kr dearer than the same phone under another part number |
| 4 | New phone launched before 2022, sold as old stock | Drop | Galaxy Young (2013), Galaxy S6 Edge, Lumia 950, Xperia XZ, Huawei P9, iPhone 7. These no longer get security updates and do not fit a specialist that promises "klar til bruk" |
| 5 | Same model, storage and colour listed more than once | Keep one, the one with the correct part number and price | Xperia XZ at 2,000 kr and 3,125 kr; Honor 8 32 GB at 3,125 kr and 4,375 kr; Pixel 11 Pro XL 256 GB Obsidian at 13,716 kr and 19,371 kr |
| 6 | Wrong brand on the product | Fix the brand, then apply the other rules | "Apple Samsung Galaxy Xcover 3", "NOKIA Sony Xperia Sola", "NOKIA Microsoft Lumia 640" |
| 7 | Operator or foreign variant | Drop until explained | "Pixel 10 Pro ... Telenor FRI", part numbers ending in -US ("mmWave"), part numbers ending in -MOBIT with "TN" in the name (ubekreftet what TN means) |
| 8 | Used phone, grade C | Proposed: drop (open question) | "2nd-C Galaxy S21+", "2nd-C iPhone SE 3rd" |
| 9 | Used phone, grade A or B, model still getting security updates | Keep, in Brukt og som ny | "2nd-A Galaxy A54 5G 128GB" |
| 10 | Button, senior and rugged phones in the makers' current range | Keep | Nokia 105/235/3210, HMD 2660 Flip, Doro Leva and Aurora, Crosscall Core and Stellar |
| 11 | New smartphone launched 2022 or later, with a real name, a part number and a believable price | Keep | Galaxy A18, Moto G67, Pixel 9a/10/11, Fairphone 6 |
| 12 | Service, licence and insurance products | Drop from the product lists | Motorola "Premier Support", "Moto Care", "MotoSafe"; "Påsetting Skjermbeskyttelse" |

Accessories: keep only accessories that fit a phone Mobilisten sells or repairs (the 38 iPhone and 91 Samsung models in `reparasjon-modeller.csv`, plus the phones in the range). Drop accessories for phones outside both lists, bulk and B2B packs that are not retail packed (ubekreftet which ones are), and items with no photo.

Minimum data for a product to go live: clean name, brand, model, part number, EAN (ubekreftet: not shown on the webshop), price above 0, stock, at least one photo of 500 x 500 px or more.

Launch year is not on the webshop for most products. The years used in the CSV are the ones written in the product names ("Fra 2016"); where no year is written, the reason column says so.

## 5. Naming rules for clean product names

Pattern for phones:

**[Merke] [Modell] [Lagring] GB [Farge]**
Example: `Apple iPhone 14 Pro 128 GB Svart`

Pattern for used phones:

**[Merke] [Modell] [Lagring] GB [Farge] (Brukt, grad A)**
Example: `Samsung Galaxy A54 5G 128 GB Lys fiolett (Brukt, grad A)`

Rules:

1. Brand once, written the maker's way: Apple, Samsung, Google, Motorola, Nokia, HMD, Doro, Crosscall, Fairphone. Never in capitals, never twice ("SAMSUNG Samsung Galaxy" becomes "Samsung Galaxy").
2. Model as the maker writes it: "iPhone 14 Pro", "Galaxy S25 Ultra", "Pixel 11 Pro XL", "Moto G67". Keep "5G" only when a 4G version of the same model exists or the maker uses it in the name.
3. Storage with a space and capital GB: "128 GB", "1 TB". Leave it out for button phones where it is not a selling point.
4. Colour last, with a capital first letter. Plain colours in Norwegian: Svart, Hvit, Blå, Grønn, Rød, Rosa, Grå, Sølv, Gull, Lilla. Maker's special colour names stay as they are: "Obsidian", "Nile Green", "Natural Titanium".
5. Nothing else in the name. Remove specifications (screen size, mAh, RAM, megapixels), part numbers and model codes ("TA-1691", "XT2621-2", "SM-A546B"), year ("Fra 2016"), sales words ("helt ny", "lager salg"), supplier words ("SMD", "GSM", "CONS", "ACCS", "DS", "EU").
6. RAM only when the maker sells the same model and storage with different RAM.
7. Dual SIM and eSIM go in the specifications, not in the name.
8. The supplier's part number is kept in its own field (varenummer), never shown in the name.
9. Accessories: **[Merke] [Produktserie] [Type] til [Telefonmodell] [Farge]**, for example "KEY Lofoten mykt deksel til iPhone 16 Pro Gjennomsiktig". Write the phone model in full: "iPhone 12 Pro Max", not "IP12 Pro Max"; "Samsung Galaxy S23 Ultra", not "SAM S23 Ultra".
10. Web address slug from the model only: /mobiler/apple/iphone-14-pro/.

The clean names in `produkter-eksempel.csv` follow these rules. Where the site did not give storage or colour, the field is empty and the reason column says so.

## 6. Grading of used phones

### What the webshop states

Only this, and only in the product names:

| Seen on the site | Example |
|---|---|
| Prefix "2nd-A" and the words "A-grade - Brukt - 2 års garanti" | SAMSUNG 2nd-A Galaxy A54 5G 128GB L.Violet A-grade - Brukt - 2 års garanti, 3,254 kr |
| Prefix "2nd-C" and the words "C-grade \| Brukt \| 2 års garanti" | SAMSUNG 2nd-C Galaxy S21+ 128GB Black C-grade, 3,375 kr; Apple 2nd-C iPhone SE 3rd 128GB Midnight Black C-grade, 3,617 kr |
| Part numbers ending in -2ND-A and -2ND-C | SM-A546BLVCEUB-2ND-A |

So the site confirms: grades A and C exist, the phones are called "Brukt", and "2 års garanti" is promised in the name.

### What could not be confirmed

- **"(Som Ny)" as a label:** not seen on any page read (ubekreftet). It may be on pages 2 to 8.
- **Grade B:** not seen, but likely to exist between A and C (ubekreftet).
- **What each grade means** (scratches, screen, casing): not written anywhere on the site (ubekreftet).
- **Battery health:** not stated on the product page read (ubekreftet).
- **What is in the box** (charger, cable, original box): not stated (ubekreftet).
- **Who gives the 2-year warranty** (the supplier or Dataspesialisten) and what it covers, for example the battery: not stated (ubekreftet).
- **Who grades and tests the phones:** not stated. The "2nd-" part numbers suggest they come graded from a supplier (ubekreftet).
- The terms page does not mention used phones or grades at all.

Note on law: the 2-year warranty in the name is separate from the buyer's complaint right (reklamasjon). The old terms page already says warranties do not limit that right. The new texts must state both clearly for used phones.

### Proposed scale for Mobilisten (to be confirmed with the supplier)

| Mobilisten label | Supplier grade | Meaning | Status |
|---|---|---|---|
| Som ny | (ubekreftet) | No visible marks | Definition and source to be confirmed |
| Brukt, grad A | A | (ubekreftet) | Grade exists on the site, definition missing |
| Brukt, grad B | B (ubekreftet) | (ubekreftet) | Not seen on the site |
| Grad C | C | (ubekreftet) | Exists on the site; proposed not to sell on Mobilisten |

Every used product page should show: grade, battery health in per cent, what is included, warranty length, and that the phone is tested, wiped and "klar til bruk". None of these can be written until the supplier's grading sheet is in hand.

## 7. Accessory categories

| Mobilisten category | Path | Contains | Seen on the webshop |
|---|---|---|---|
| Deksler | /tilbehor/deksler/ | Back covers, wallet cases, rugged cases, MagSafe wallets | KEY, dbramante1928, Cellular Line, OtterBox, Speck, iiglo, Google, Doro |
| Skjermbeskyttelse | /tilbehor/skjermbeskyttelse/ | Tempered glass, film, camera glass | KEY, Crosscall, Doro; PanzerGlass is on the brand list |
| Ladere og kabler | /tilbehor/ladere-og-kabler/ | Wall chargers, car chargers, wireless chargers, cables, power banks, charging docks | Google, Motorola, Cellular Line, Xceed, Crosscall; Anker is on the brand list |
| Lyd | /tilbehor/lyd/ | Earbuds, headphones | Huawei FreeBuds (seen on the brand page, category ubekreftet) |
| Holdere | /tilbehor/holdere/ | Car holders, bike holders, belt holsters, stands | Cellular Line, Celly, Crosscall, OtterBox, Google |
| Klokker og sporing | /tilbehor/klokker-og-sporing/ | Smart watches, watch bands, trackers | Google Pixel Watch 5, Huawei Watch, CMF Watch, Moto Tag 2 (seen on brand pages, category ubekreftet). Open question whether Mobilisten sells watches at all |

Not carried over: SIM cards, spare batteries for old Doro models, routers and mobile broadband, barcode scanners and other work equipment, service and licence products, VR accessories.

"Påsetting av skjermbeskyttelse" stops being a product. It becomes part of the "klar til bruk" promise.

## 8. Repair model list

The list on mobil-experten.no (Tjenester) could be read in full. It is in `reparasjon-modeller.csv`:

- **Apple: 38 models**, iPhone 6 to iPhone 16 Pro Max.
- **Samsung: 91 models** after removing two repeats. The page shows 93 entries because Galaxy A16 5G and Galaxy A16 4G each appear twice.
- The page has a third filter, "Andre", but no models were listed under it.
- No prices, repair times, part quality or warranty are on the page. The only action is "Send prisforespørsel".
- The first ten Samsung entries (XCover7 Pro, A56, A36 5G, A26 5G, A06 5G, S25 Ultra, S25+ 5G, S25 5G, A16 5G, A16 4G) have no picture on the old site, only a placeholder.
- The list stops at iPhone 16 and Galaxy S25. iPhone 17, iPhone Air and newer Samsung models are missing and should be added by the shops if they repair them.
- Model names are kept as the site writes them (for example "Galaxy S24 Plus 5G", "Galaxy S25+ 5G"). They should be made uniform when prices are filled in.

## 9. Open questions for the company

1. Can the shop system or the distributor deliver the full product file (all 452 phones and 1,590 accessories with part number, EAN, price, stock, photo)? Without it the range cannot be finished.
2. Who is the used-phone supplier, and can we have their grading sheet (what A, B and C mean, battery limit, what is in the box)?
3. Who stands behind "2 års garanti" on used phones, and what does it cover?
4. Is "(Som Ny)" a grade of its own or another word for grade A?
5. Should grade C be sold on Mobilisten?
6. What should happen to the old stock (about 40 old models on page 1 alone)? Suggested: leave it on the Dataspesialisten webshop or clear it in the shops.
7. What do "TN", "-MOBIT" and "Telenor FRI" mean on the Pixel products, and why are those prices higher?
8. Are the -US Pixel Fold models meant to be sold in Norway?
9. Which brands should Mobilisten carry beyond Apple, Samsung and Google? Honor, Realme, ZTE/Nubia, Ulefone and Fairphone are in the feed.
10. Should Mobilisten sell smart watches and earbuds, or phones and phone accessories only?
11. Which Honor phones are behind the part numbers 5109CMDQ, 5109CMDP, 5109CJCV, 5109BYRB, 5109CCPN and 5109CEUC?
12. What is product 8759 ("DORO devolo Mesh Wifi 2")?

## 10. Update, 30 November 2026: the full lists are now read

The webshop's paging was found (`/pi_<page>/ps_90` after the category address), so every page could be read.

- `produkter-alle.csv`: 451 of the 452 phones (one has no price shown), with original name, product code, price inc. VAT, stock, product address and photo address.
- `tilbehor-alle.csv`: all 1,591 accessories, same columns.

These replace the "could not be read" limits in section 1. Still missing from the webshop pages: EAN, and cleaned names with keep or drop for the rows beyond `produkter-eksempel.csv`. The rules in sections 4 and 5 can now be applied to the full list.

## 11. Update, 30 November 2026: all 451 names are cleaned

`produkter-rene.csv` has every phone with a clean name, brand, model, storage, colour, condition, grade, type, and keep (ja / nei / avklar) with the reason. It is made by `rens_navn.py` from `produkter-alle.csv`, using the rules in sections 4 and 5. Run it again whenever the source list changes.

| keep | Phones | What it means |
|---|---|---|
| ja | 242 | Goes on Mobilisten |
| nei | 150 | Dropped: copies of the same phone under an operator code (62), old stock (48), grade C (28), names that are only a code (9), not phones (3) |
| avklar | 59 | Needs an answer from the company |

What "avklar" covers:

- **29 phones that only exist as operator variants** ("TN", "Telenor", product codes ending in -MOBIT): all iPhone 16, 17, 17 Pro, 18 Pro and 18 Pro Max, Pixel 11, most Pixel 11 Pro, and two Galaxy S26 Ultra variants. These are the newest models, so the answer to question 7 decides whether Mobilisten can sell them.
- **Used phones launched 2021 or earlier** (Galaxy S21 series, iPhone 12, iPhone 13 Pro and Pro Max): check that they still get security updates.
- **Brands that are an open question** (Realme, Honor, ZTE, Ulefone): question 9.
- **Prices that look wrong:** Galaxy S25 Ultra 256 GB Titanium Jetblack at 28,663 kr (the other colours cost 21,891 kr), Pixel 10 128 GB at 14,075 kr, Pixel 10 Pro 128 GB at 17,317 kr.
- **US variants** (three Pixel Fold models), the "Ambassadørtelefon" Galaxy S25+, the "Telenor FRI" Pixel 10 Pro, and Moto G77 and G87 listings with no storage or colour.

Colour names: plain colours are in Norwegian, the makers' own names are kept. Names the supplier shortened ("T.Blue", "T.White") are written out as "Titanium Blue" and "Titanium White" and flagged, because the maker may call them something else.

`growth/feed-utkast.csv` is a first draft of the product feed made from the 242 kept phones (`growth/lag_feed.py`). It has no EAN yet.
