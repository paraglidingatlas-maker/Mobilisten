# Requirements for the site builder

Checked 30 November 2026. This list turns prisjakt.md, prisguiden.md, google.md and omtaler.md into things the site must have. The source for each rule is in those files. Points marked (unconfirmed) still need an answer from Prisjakt, Prisguiden, Google or Trustpilot.

Golden rule: price, stock, condition and delivery cost must be exactly the same in four places: what the customer sees on the product page, the hidden data in the page, the feed, and the checkout. A mismatch gets products rejected by Google.

## 1. Every product page

Visible to the customer:

- [ ] Product name that says brand, model, storage and colour. Used phones also say the grade.
- [ ] Price in NOK including VAT. Still shown when the product is sold out.
- [ ] Stock status (in stock, sold out, pre-order with date).
- [ ] Condition: new, refurbished or used. For used phones also grade, battery health and warranty length.
- [ ] Delivery cost and delivery time, including same-day in Oslo where offered.
- [ ] Link to returns information.
- [ ] One web address per variant (colour and storage), so a click from Google or Prisjakt lands on the right variant with the right price.
- [ ] Reviews, if shown: real ones only, newest first, with the number of reviews next to any average score.

Images:

- [ ] Main image at least 500 x 500 pixels (Google rule from 31 January 2027). Aim for 1500 x 1500.
- [ ] Main image shows only the product: no text, price, sale sticker, grade badge, logo, watermark or border.
- [ ] Own image per colour.
- [ ] JPEG, PNG or WebP, under 16 MB, on a stable address that Google's robots may read.

Hidden data in the page (schema.org):

- [ ] Product: name, image, description, brand, gtin, sku, mpn, colour.
- [ ] Offer (single offer, not a range): price, priceCurrency NOK, availability, itemCondition (NewCondition, RefurbishedCondition or UsedCondition), url.
- [ ] priceValidUntil only on time-limited offers, and never left with a past date.
- [ ] ProductGroup tying variants together, with the same ID as item_group_id in the feed.
- [ ] shippingDetails: rate in NOK, destination NO, handling time and transit time in days.
- [ ] hasMerchantReturnPolicy: country NO, return window in days, method, fees.
- [ ] Standard return and delivery policy set once on Organization data for the whole shop. Override only on products that differ.
- [ ] Review score in the hidden data only if it comes from real reviews shown on that page.

## 2. The feed

One master feed in Google's format, updated at least daily (more often for price and stock), in Norwegian. Prisjakt and Prisguiden feeds are made from the same data.

- [ ] id (never changes), title, description, link, image_link, additional_image_link.
- [ ] price with currency (inc VAT), sale_price when on offer.
- [ ] availability, plus availability_date for pre-orders.
- [ ] brand, gtin (EAN), mpn.
- [ ] condition on every used and refurbished phone.
- [ ] item_group_id and color for variants. Storage size in the title.
- [ ] google_product_category (Mobile Phones is 267).
- [ ] shipping cost for Norway, with Oslo same-day as a separate service limited to the postcodes served.
- [ ] Used phones: grade mapped to Prisjakt's A to F scale (A like new, B very good, C good, D acceptable, E poor, F parts only). Feed field name (unconfirmed).
- [ ] For Prisjakt and Prisguiden: stock status, shipping cost and delivery time per product. Exact field names and file format (unconfirmed) until they send their specifications.
- [ ] No product goes in the feed without a verified EAN. A wrong EAN is worse than a missing one.
- [ ] Drop from the feed: 1 kr items, products without images, products with placeholder images.

## 3. Terms and information pages

Agent 1 writes the legal texts. For the listings, these pages must exist, be open without login and be linked from every page:

- [ ] Returns and refunds: time limit in days, how to return (in shop, by post), who pays return postage, any fees, how fast the refund comes. Must cover ordinary change of mind, not only faults. Must equal what is entered in Merchant Center.
- [ ] Delivery: methods, prices, delivery times, areas, cut-off time for same-day.
- [ ] Terms of sale: full conditions and total cost shown before purchase.
- [ ] Payment methods: at least one ordinary method (card or invoice) at checkout.
- [ ] Contact: e-mail, phone or form, clearly visible.
- [ ] Grading explained: what each grade means, battery health promise, warranty on used phones.
- [ ] Reviews policy: how reviews are collected, which are published and which are not (Forbrukertilsynet).
- [ ] Privacy and cookies.

## 4. Footer

- [ ] Shop name Mobilisten and legal name Dataspesialisten AS, org.nr 977 298 725. (That Norwegian law requires the org number here is Agent 1's area and is (unconfirmed) in this file.)
- [ ] Business address, phone and e-mail.
- [ ] Links: delivery, returns, complaints, terms, privacy, cookies, contact.
- [ ] Links to the three shops with addresses and hours. Name, address and phone written exactly as on each Google Business Profile.
- [ ] Payment and delivery logos.
- [ ] Trustpilot and Google scores only with the number of reviews and a link to the source.

## 5. Technical

- [ ] https on the whole site, working basket and checkout.
- [ ] Site, feed and product pages all in Norwegian.
- [ ] robots.txt lets Googlebot and Googlebot-Image read product pages and images.
- [ ] Way to prove ownership of mobilisten.no to Google (Merchant Center and Search Console).
- [ ] Stable feed addresses for Google, Prisjakt and Prisguiden.
- [ ] Review request e-mail or SMS sent automatically to every buyer and repair customer, same timing and same neutral text, no reward.

## 6. What the company must supply

- [ ] EAN (GTIN) for every phone and accessory, per colour and storage variant, plus the maker's part number. Ask the distributor to include them in the stock file.
- [ ] For each used phone type: grade, battery health, warranty length, and whether it is "refurbished" (professionally restored, looks new, with warranty) or "used".
- [ ] Product photos of at least 500 x 500 pixels (ideally 1500 x 1500) without text or logos. Own photos of used phones if maker photos are not used.
- [ ] Logo as a vector file and as square and wide PNG files. Exact sizes asked for by Prisjakt, Prisguiden and Google are (unconfirmed).
- [ ] Short shop description in Norwegian for the Prisjakt profile.
- [ ] Company details: legal name, org.nr 977 298 725, registered address, VAT status, invoice e-mail and bank details for Prisjakt and Prisguiden invoicing.
- [ ] A phone number that can receive a verification call or text from Google.
- [ ] An e-mail address on dataspesialisten.no to claim the Trustpilot profile, and later one on mobilisten.no.
- [ ] Customer service e-mail and phone, with opening hours.
- [ ] Delivery prices, delivery times and the same-day cut-off and postcodes.
- [ ] Return terms in final form.
- [ ] For each shop: exact name on the sign, address with unit number, phone, opening hours, photos of the shopfront, and who holds the login to the current Google Business Profile.
- [ ] Decision on which models are priced to win on Prisjakt.
- [ ] Approval of a click budget for Prisjakt and Prisguiden once prices are known.

## 7. Still open

- Prisjakt: sign-up requirements, official feed specification, click prices, approval time.
- Prisguiden: everything except the contact address post@prisguiden.no.
- Google: exact business identity steps in Merchant Center, whether the shop profiles can be renamed to Mobilisten with reviews kept, exact category names.
- Trustpilot: how the claim is verified, what the free plan includes, whether reviews can move to mobilisten.no.
