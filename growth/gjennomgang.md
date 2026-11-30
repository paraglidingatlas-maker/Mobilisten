# Review of growth/

Written 30 November 2026 in the main chat, after reading all five files in this folder and comparing them with the pages in `site/`.

## How it was checked

- Read in full: `prisjakt.md`, `prisguiden.md`, `google.md`, `omtaler.md`, `krav-til-siden.md`.
- Checked that the files agree with each other and with the plan (`docs/plan.md`).
- Checked each requirement in `krav-til-siden.md` against the page templates.
- Not done: the source links were not opened again. Dates, version numbers and prices quoted from Prisjakt, Google and Trustpilot stand as Agent 3 reported them.

## Result

No errors found. The five files agree with each other and with the plan. Every claim has a source, and what could not be checked is marked (unconfirmed) rather than guessed.

Three things to keep in mind when using the files:

1. `prisguiden.md` has almost no confirmed facts. Prisguiden's own site could not be opened, so everything except the contact address post@prisguiden.no must be asked by e-mail.
2. The Prisjakt feed field list comes from a third-party guide (wisepim.com), not from Prisjakt. Build to Google's format first and adjust when Prisjakt sends its own specification.
3. Several figures can change: the Prisjakt app price (14.99 US dollars a month), the Trustpilot guideline version and the Google image rule from 31 January 2027. Check them again before Phase 3.

## The site against krav-til-siden.md

| Requirement | Status in site/ on 30 Nov 2026 |
|---|---|
| Footer: shop name, legal name, org.nr, address, phone | Done |
| Footer: customer service e-mail | Done, with the address kundeservice@mobilisten.no marked as not confirmed |
| Footer: links to delivery, returns, complaints, terms, privacy, contact | Done |
| Footer: links to the three shops | Done. Names must match the Google Business Profiles, which stay "Mobilexperten" until the signs change |
| Footer: payment and delivery logos | Shown for Visa, Mastercard, Klarna, Posten and Bring. Remove any the company has no agreement with |
| Returns page with time limit, method, fees, refund time | Drafted (`retur.html`). Who pays return postage is not decided |
| Delivery page with methods, prices, times, cut-off | Drafted (`levering.html`). Prices, cut-off and postcodes are open |
| Terms, privacy and cookies | Drafted (`vilkar.html`, `personvern.html`). To be approved by the company |
| Contact clearly visible | Done (`kundeservice.html`, header and footer) |
| Product page: price inc. VAT, stock, condition, delivery, returns link | Done in the template |
| Product page: one address per colour and storage | Not yet. The template switches variants on one address. To be solved in the shop system |
| Product page: hidden product data (schema.org) | Not yet. Needs EAN codes and the final delivery and return terms |
| Grading explained | Short version on the product page. No separate grading page yet, and the grades are not confirmed |
| Reviews | None shown, which is correct until there are real ones with a count and a source |
| Main photos without text | Two photos break this: the PanzerGlass glass for iPhone 14 Pro Max and the Cellularline 20 W wall charger (package photo). Replace before the feed goes live |
| Photos at least 500 x 500 px | All photos in `site/img/` pass. The webshop's own "Som ny" photos (240 x 180 px) are not used |

## Decisions the growth work is waiting for

1. How Mobilisten's grades (Ny, Som ny, Pent brukt) map to Prisjakt's A to F scale and to Google's new, refurbished and used.
2. Which models are priced to win on Prisjakt, and the click budget.
3. EAN codes from the distributor. No product goes in a feed without one.
4. Final return terms and delivery prices, because the same figures go into Merchant Center.
5. When the shop signs change, because that decides when the Google profiles can change name.

## First actions, in order

1. Claim the Trustpilot profile for dataspesialisten.no and reply to the four old reviews.
2. Write to Prisjakt (chat on prisjakt.no) and Prisguiden (post@prisguiden.no) with the questions at the end of each file.
3. Ask Google Business Profile support whether the three shop profiles can be renamed with reviews kept.
