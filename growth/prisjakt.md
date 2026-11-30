# Prisjakt.no: how Mobilisten gets listed

Checked 30 November 2026. Every point has its source. Points marked (unconfirmed) could not be checked on an official Prisjakt page and must be confirmed with Prisjakt before we rely on them.

Important limit: Prisjakt's own pages for shops (landing.prisjakt.nu, support.prisjakt.nu) and its customer terms could not be opened from our tools. Prisjakt does not publish a public sign-up form or a public feed specification that we could reach. The reliable route is to contact Prisjakt directly.

## 1. How to sign up

| Step | What to do | Source |
|---|---|---|
| 1 | Contact Prisjakt support through the chat on prisjakt.no and ask to be added as a shop. Prisjakt says a shop owner whose shop is missing can get in touch. | https://www.prisjakt.no/information/hvordan-vi-sammenligner-priser and https://www.prisjakt.no/info/kontakt--i8 |
| 2 | Chat link: https://www.prisjakt.no/?chat=open | https://www.prisjakt.no/info/kontakt--i8 |
| 3 | Prisjakt's own "why be on Prisjakt" page for shops (could not be opened by us, open it in a normal browser): https://landing.prisjakt.nu/hvorfor_prisjakt_no | Linked from https://www.prisjakt.no/information/hvordan-vi-sammenligner-priser |
| 4 | After approval the shop gets a login to Prisjakt Business Center: https://business.prisjakt.no/ (login at https://app-business.prisjakt.no/). | https://business.prisjakt.no/ |

There is no direct public sign-up form that we could confirm. A third-party guide names https://handel.prisjakt.no as a Norwegian sign-up address, but the address did not respond when we tried it. (unconfirmed)

Postal details for Prisjakt Norge AS: Hagegata 22, 0653 Oslo. Source: https://www.prisjakt.no/info/kontakt--i8

Process as described by the shop system Mystore (not a Prisjakt page): the shop fills in a registration form sent by e-mail, Prisjakt checks and approves the shop, then e-mails a login. Source: https://support.mystore.no/docs/en/prisjakt (unconfirmed by Prisjakt)

## 2. What the shop must have

Prisjakt's public pages do not list shop requirements (org number, terms, VAT and so on). Source: https://www.prisjakt.no/information/hvordan-vi-sammenligner-priser

What the public page does tell us:

- Prisjakt aims to list all national shops that sell products in its categories.
- Prices are shown without shipping unless stated otherwise, and also sorted by price including shipping, so the shipping cost must be supplied.
- The price shown on Prisjakt should never be higher than the price a customer gets by going straight to the shop.
- Delivery time information comes from the shop.

Expect to be asked for the following, and have it ready (unconfirmed, ask Prisjakt for the exact list): company name and org number (Dataspesialisten AS, 977 298 725), shop name and logo, customer service contact, terms of sale, delivery and returns pages, and the feed address.

## 3. Product feed

Prisjakt gets product data either from a feed sent by the shop or by reading the shop's website automatically. A feed is the safe choice. Source: https://www.prisjakt.no/information/hvordan-vi-sammenligner-priser

Business Center shows the feed status and last update, handles product matching, and says feeds should include details such as colour and size. Source: https://business.prisjakt.no/

Prisjakt's official feed specification was not reachable. The field list below comes from a third-party guide and from the sort order Prisjakt publishes. Treat it as a working list until Prisjakt sends its own specification. (unconfirmed)

| Field | Why it matters | Status |
|---|---|---|
| Product id (our SKU) | Identifies the product | (unconfirmed) |
| Product name | Matching to Prisjakt's product page | (unconfirmed) |
| Category | Matching | (unconfirmed) |
| Price including VAT, in NOK | Main sort order | Price sort confirmed, VAT wording (unconfirmed) |
| Shipping cost | Second sort order is price including shipping | Confirmed as a sort factor |
| Stock status | Third sort order | Confirmed as a sort factor |
| Delivery time | Shown to shoppers, supplied by the shop | Confirmed that shops supply it |
| Brand or manufacturer | Matching | (unconfirmed) |
| Product page address | Where clicks land | (unconfirmed) |
| Image address | Shown in listing | (unconfirmed) |
| EAN / GTIN | Automatic matching to the right phone model | (unconfirmed) |
| Manufacturer part number, colour, storage size | Variant matching | Colour and size mentioned by Prisjakt, the rest (unconfirmed) |
| Condition and grade for used phones | See section 5 | Grade scale confirmed |

Third-party source for the field list and for the formats (XML or tab-separated text, UTF-8): https://wisepim.com/guides/product-feed-optimization/prisjakt (unconfirmed)

If the site runs on Shopify: there is a paid app, "PriceSpy Feed" by Shiok Software AB, that makes a ready feed link for Prisjakt (PriceSpy is Prisjakt's international name). Listed at 14.99 US dollars a month with a 14-day trial. It is not made by Prisjakt. Source: https://apps.shopify.com/pricespy-feed

## 4. Cost model

- Prisjakt lists both shops that pay ("profilerte butikker") and shops that do not pay ("ikke-profilerte butikker"). It says it does not leave out any offers.
- Paying shops are charged a fixed fee per click to the shop, or instead a small share of the order value. Prisjakt either has a direct agreement or uses an affiliate network.
- Paying shops get a logo, a short text about the shop and a clear button or link. Non-paying shops get no logo or text and may have a weaker link or no link at all.
- Prisjakt states that paying shops get no advantage in the price list order. They are favoured in expert top lists.

Source for all four points: https://www.prisjakt.no/information/hvordan-vi-sammenligner-priser

- Being registered is free, according to Mystore's help page: "There is no charge to register your shop with Prisjakt." Source: https://support.mystore.no/docs/en/prisjakt (unconfirmed by Prisjakt)
- Click prices in kroner are not published. Ask Prisjakt for the current price list for the mobile phone category. (unconfirmed)
- Business Center has Bronze, Silver and Gold packages with different analysis tools. No prices are published. Source: https://business.prisjakt.no/

Practical meaning: a free listing without a working link sends few customers. Budget for a paid, profiled listing, and get the click price in writing first.

## 5. Used and refurbished phones

- Used offers are clearly marked and kept apart from new products. Shoppers can filter them in or out.
- Where the shop supplies the condition, Prisjakt uses the Svensk Handel scale: A like new, B very good, C good, D acceptable, E poor, F parts only.
- Items with damaged packaging and display items get their own places in the price list.
- The "lowest price" shown for a product is always for a brand new item. A used phone will never count as the lowest price for the model.

Source: https://www.prisjakt.no/information/hvordan-vi-sammenligner-priser

Action: map Mobilisten's own grades to the A to F scale and send the grade in the feed. The exact feed field name for condition is (unconfirmed).

## 6. Shop reviews

- When two shops have the same price, Prisjakt sorts by: price without shipping, price with shipping, stock status, shop review score, then number of shop reviews. Reviews therefore affect our position. Source: https://www.prisjakt.no/information/hvordan-vi-sammenligner-priser
- Fake customer reviews are forbidden, and Prisjakt may remove reviews that break its rules. Source: https://www.prisjakt.no/info/regler-og-retningslinjer-for-brukere--i4
- Business Center includes review management for the shop. Source: https://business.prisjakt.no/
- Whether a new shop starts with no reviews, and whether reviews of Dataspesialisten can follow to Mobilisten, is (unconfirmed).

## 7. Approval time

Not published. (unconfirmed) Ask in the first contact, and start in Phase 1 so approval is done before Phase 3.

## 8. Questions to send Prisjakt

1. What do you need from us to list mobilisten.no (documents, org number, pages on the site)?
2. Please send the feed specification, including the field for used condition and grade.
3. What is the click price for mobile phones and accessories, and is there a monthly minimum?
4. What does a non-paying listing look like, and does it have a link?
5. How long does approval take?
6. Can the shop reviews for Dataspesialisten be kept or moved?
