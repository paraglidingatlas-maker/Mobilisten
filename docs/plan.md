# Mobilisten: merge and launch plan

Written 30 November 2026. Based on three audits done the same day: the Dataspesialisten webshop, the Mobilexperten site, and the Oslo phone market. Points marked (unconfirmed) could not be checked from outside and need an answer from the company.

## 1. The starting point

Both sites belong to one company, Dataspesialisten AS (org.nr 977 298 725). This is one company merging its own two sites under a new brand, not two businesses joining.

| | webshop.dataspesialisten.no | mobil-experten.no |
|---|---|---|
| What it is | Online shop for IT products and phones | Brochure site for three phone shops |
| Built on | Ready-made reseller shop system, most likely Netset Nettailer (unconfirmed) | Hand-built pages, no shop system |
| Phone content | About 452 phones and 1,590 accessories, mostly from a distributor feed | Picture list of repairable models: 38 iPhones, about 91 Samsung |
| Strengths | Graded used phones with stated warranty, Klarna, business and public-sector credit | Three physical shops: Gunerius (Oslo), Strømmen Storsenter, Metro Senter (Lørenskog) |
| Weaknesses | Not mobile-friendly, no filters, thin product texts, outdated terms, thousands of unrelated products | No prices, no booking, no terms or privacy page, not updated since late 2024 |
| Reviews | Trustpilot 2.6 from 4 reviews, profile unclaimed | Google: Gunerius 4.3, Strømmen 2.1, Metro 1.8 |

Also found: mobex.no shows a copy of the Mobilexperten site, and dataspesialisten.no forwards straight to the webshop.

## 2. What the new site is

One site, mobilisten.no, in Norwegian, built for phones first. It replaces the phone part of the webshop and the whole Mobilexperten site.

Sections:

1. **Mobiler**: new phones, with filters for brand, price, storage and colour.
2. **Brukt og som ny**: graded used phones, with grade, battery health and warranty stated on every product.
3. **Tilbehør**: cases, screen glass, chargers, sound, matched to the phone being viewed.
4. **Reparasjon**: pick brand, model and fault, see a fixed price and the part quality (original or compatible), then book a time or drop in.
5. **Innbytte**: get a value for an old phone, hand it in at a shop or have it collected.
6. **Butikker**: the three shops with hours, maps, pickup and repair drop-in.
7. **Bedrift**: phones for companies, invoice and credit. Other IT products stay on the Dataspesialisten webshop.
8. **Klar til bruk**: the promise explained. Charged, updated, screen glass fitted, same day in Oslo.
9. **Kundeservice**: delivery, returns, complaints, terms, privacy.

## 3. How it wins in Oslo

Where the gaps are, from the competitor check (Elkjøp, Komplett, Telenor, Telia, Ice, Eplehuset, NetOnNet, Finn Nybrukt and local repair shops):

- **Ready to use as standard.** Nobody includes it. Elkjøp sells set-up as a paid extra.
- **Sale, repair and trade-in for all brands in one place, bookable online.** Only Eplehuset combines them, and only for Apple. Repair shops do not sell phones; the operators show no repairs.
- **Published repair prices with honest part quality.** The current shops publish none, and the poor reviews are about exactly this.
- **Old phone collected at the door.** Elkjøp takes trade-ins in store only, Ice by post only.
- **Instalments with no subscription tie.** Telenor and Telia tie theirs to a subscription.
- **A loan phone during repair, promised up front.**

Two honest limits:

- Same-day delivery in Oslo is not unique. Telenor offers it free before 13:00 and Komplett for 99 to 119 kr before 11:00. Mobilisten has to beat them on the detail: later cut-off, weekends, and the phone arriving set up.
- Prisjakt sorts by lowest price. A specialist that is "not a discounter" will sit low in those lists unless a handful of chosen models are priced to win. Pick those models on purpose and earn the margin on accessories, repairs and service.

## 4. The three agents

Each agent has one job, one set of outputs and one place to put them (this repository). Claude in the main chat coordinates, checks their work and commits it.

### Agent 1: Arkitekten (structure and content)

Owns what goes on the site.

- Final page list and menu, in Norwegian.
- Range: which of the 2,185 current phone items carry over, with cleaned names, brands and product codes. Old models, 1 kr items and mislabelled products are dropped.
- Repair price list template built from the Mobilexperten model list, for the shops to fill in.
- Shop pages for the three locations.
- New terms, returns, complaints, privacy and cookie texts, written to current Norwegian consumer law (14-day withdrawal, five-year complaint period for phones, 30-day lowest-price rule for sales, consent-based cookies).
- Forwarding map: every old address on both sites, plus mobex.no and mobilspesialisten.no, points to the right new page.

Outputs: `content/` folder.

### Agent 2: Byggeren (design and build)

Owns how the site looks and works.

- Design system from the approved logo: cobalt #2438F5, ink #0B1020, ivory #F6F3EC, Sora.
- Phone-first page templates: front page, category with filters, product, repair picker and booking, trade-in, shops, business, basket and checkout.
- Product data that Google and Prisjakt can read (price, stock, condition, delivery).
- Payments (Vipps, Klarna, cards) and delivery (Posten/Bring, same-day courier, pickup in the three shops).
- Speed and accessibility checks before launch.

Outputs: `site/` folder. Every change is pushed here.

### Agent 3: Selgeren (visibility and trust)

Owns being found and being believed.

- Prisjakt and Prisguiden: registration, product feed, choice of price-leading models.
- Google Merchant Center feed and free listings. Product photos must be at least 500 x 500 pixels from 31 January 2027.
- Google Business Profiles for the three shops. Google requires the name on the sign, so they change to Mobilisten only when the signs do.
- Reviews: claim the Trustpilot profile, answer the old complaints, ask every buyer and repair customer for a review.
- Search pages for what people in Oslo type: phone models, "mobilreparasjon Oslo", "bytte skjerm iPhone", "brukt iPhone".
- After launch: weekly check of price position, search position and review scores.

Outputs: `growth/` folder.

## 5. Phases

Durations are estimates and assume quick answers from the company.

| Phase | What happens | Who | Estimate |
|---|---|---|---|
| 0. Decisions and access | The four decisions in section 6, web addresses registered, trademark check | Aninder and the company | This week |
| 1. Blueprint | Page list, range, texts (Agent 1). Front page and product page design in the repository for approval (Agent 2). Listing requirements gathered (Agent 3) | Agents 1, 2, 3 | 1 to 2 weeks |
| 2. Build | Full site on the chosen shop system, products loaded, payments, delivery, repair booking | Agent 2, with Agent 1 feeding content | 2 to 3 weeks |
| 3. Pre-launch | Test orders, legal pages checked, feeds approved by Google and Prisjakt, forwarding ready | Agents 2 and 3 | 1 week |
| 4. Launch | New site live, old addresses forwarded, listings on, review requests start | All | 1 day |
| 5. Grow | Trade-in collection, instalments, business accounts, price and review tracking | Agent 3 leads | Ongoing |

Phase 1 does not depend on the shop system choice and can start now.

## 6. Decisions the company must make

1. **Shop system.** Options checked:
   - Shopify: from 289 kr a month, official Vipps and same-day courier (Porterbuddy) add-ons, the easiest to run without a developer, and its design files can live in this repository. Klarna, Bring and repair booking support (unconfirmed).
   - Mystore (Norwegian): from 1,039 kr a month ex VAT, Vipps, Klarna and Google Shopping built in, Norwegian support, paid add-ons for Prisjakt and Prisguiden.
   - Stay on the current system: keeps the automatic distributor feed and business credit, but the design is fixed-width and how far it can be changed is unknown.
   - Suggested: Shopify for Mobilisten, keeping the old webshop running for business IT customers. This only works if the distributor can supply a stock and price file. That is the first question to ask.
2. **The three shops.** Do they take the Mobilisten name and signs, and when?
3. **Repair quality.** Published prices, stated part quality and a written repair warranty are needed before the brand goes on shops with 2.1 and 1.8 review scores.
4. **The rest of the catalogue.** Suggested: non-phone IT products and public-sector sales stay with Dataspesialisten and are not shown on Mobilisten.

## 7. What is needed from the company

- Name of the current shop system and an admin login holder.
- Whether the distributor can deliver stock and prices as a file or feed.
- Repair prices per model and fault, and which parts are original.
- Existing agreements: Klarna, Vipps, Bring, any courier.
- Whether the Jernbanetorget unit in the business register is still a shop.
- Whether subscriptions from Telenor and Telia are still sold in the shops.
