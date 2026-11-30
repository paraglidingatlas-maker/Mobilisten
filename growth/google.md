# Google: Merchant Center and Business Profile

Checked 30 November 2026 against Google's own help pages. Points marked (unconfirmed) could not be checked on an official page.

## Part A: Google Merchant Center for Norway

Merchant Center is where the shop sends its product list (the "feed") so phones can show in Google's shopping results.

### A1. Free listings

- Free listings show products on Google Search, the Shopping tab, Images, Lens, Maps and YouTube at no cost. Google does not promise that they will be shown.
- To qualify: follow Google's policies, add a return policy, and set up delivery costs.
- Delivery costs are compulsory in a list of countries that includes Norway.

Source: https://support.google.com/merchants/answer/13889434

### A2. Feed fields for phones

Main source: https://support.google.com/merchants/answer/7052112 (product data specification)

| Field | Needed? | Rule in plain words |
|---|---|---|
| id | Required | Our own product code, max 50 characters, never changes for the same product. |
| title | Required | Max 150 characters. Must match the product page. No sales talk, no capitals for effect. Variants should say colour and storage. |
| description | Required | Max 5,000 characters. Describes only this product. No shop links, offers or other products. |
| link | Required | Address of the product page on mobilisten.no (the verified domain), https. |
| image_link | Required | Main product photo. See A3. |
| additional_image_link | Optional | Up to 10 extra photos. |
| price | Required | Number plus currency, for example 8990.00 NOK. For Norway the price includes VAT. Must be the same on the product page, in the page's hidden data and at checkout. |
| sale_price | Optional | The offer price. "price" keeps the ordinary price. |
| availability | Required | in_stock, out_of_stock, preorder or backorder. Must match the page. Sold-out products must still show a price on the page. |
| availability_date | Required for preorder and backorder | Date the phone can be sent. |
| brand | Required for new products | Apple, Samsung and so on. Max 70 characters. |
| gtin | Required when the maker has given the product one (all phones have) | The EAN from the box. Digits only. A wrong number gets the product rejected, so only send numbers we are sure of. |
| mpn | Required only if there is no GTIN | The maker's part number. |
| identifier_exists | Optional | Only set to "no" for products with no GTIN and no brand plus part number. Not for phones. |
| condition | Required for used and refurbished | new, refurbished or used. See A4. |
| google_product_category | Optional | One category. Mobile Phones is ID 267. |
| item_group_id | Required for free listings when a product has variants | Same value for all colours and storage sizes of one model. |
| color | Required when a product is sold in several colours | Real colour names. |
| shipping | Required for Norway | See A5. |
| certification | Required where an EU energy label must be shown | Google supports this for the EU, EFTA countries and the UK, and smartphones and tablets are covered from 20 June 2025. Whether the phone energy label is legally in force in Norway is (unconfirmed). |
| installment, subscription_cost | Optional | Only if we sell on instalments or with a subscription. The price field must still hold the full price. Whether instalments can be shown for Norway is (unconfirmed). |

Extra source for which fields free listings need: https://support.google.com/merchants/answer/13889434

### A3. Image rules, including the 2027 change

The plan's statement is correct. Verified on two Google pages:

- From 31 January 2027 every product image must be at least 500 x 500 pixels. This applies to image_link and additional_image_link, for all product types and all listing types.
- Google has shown warnings ("Image too small for upcoming enforcement") since 14 April 2026.
- Google may enlarge some small images itself, but do not rely on it.
- Google recommends about 1500 x 1500 pixels or larger.

Sources: https://support.google.com/merchants/answer/16989427 and https://support.google.com/merchants/answer/6324350

Other image rules (source: https://support.google.com/merchants/answer/6324350):

- File types: JPEG, WebP, PNG, GIF (not animated), BMP, TIFF. Max 16 MB and max 64 megapixels.
- The image address must be stable (no changing codes in it) and open to Google's robots.
- Not allowed on the main image: text, prices, "sale" stickers, warranty or condition labels, watermarks, shop or brand logos added on top, borders, placeholder pictures, drawings that are not the real product.
- The product should fill 75 to 90 per cent of the picture.
- Each variant needs its own photo showing that colour.
- Pictures made with AI must keep the hidden label that says so.

Note for used phones: a "Grade A" badge on the photo is not allowed on the main image. Put the grade in the title and description instead.

### A4. Used and refurbished phones

Source: https://support.google.com/merchants/answer/6324469

- condition is compulsory for every used or refurbished product.
- "refurbished" means professionally restored to working order, looks like new, and comes with a warranty.
- "used" means second hand, shows wear, or packaging opened or missing.
- "new" means never used and still in unopened original packaging. An opened-box phone is not "new".
- Used and refurbished products are not shown in some free YouTube and Discover placements.

Action: decide per grade which value applies. A graded phone with warranty that looks new can be "refurbished". Phones with visible wear should be "used". The condition in the feed must match what the product page says. Google gives no rule for mapping shop grades to these values, so the mapping is our own choice. (unconfirmed)

### A5. Delivery (shipping) settings

Source: https://support.google.com/merchants/answer/6324484

- Delivery cost is compulsory for Norway, either set once for the account in Merchant Center or sent per product in the feed.
- The cost must match what the customer pays on the site, or be slightly higher. Never lower.
- Only list the areas we actually deliver to. Same-day courier in Oslo must be set as its own service for Oslo postcodes, not for all of Norway.
- Delivery time is given as handling time (order to hand-over to carrier) and transit time, in working days, plus an optional daily cut-off time.

### A6. Return policy

Source: https://support.google.com/merchants/answer/14011730 and https://support.google.com/merchants/answer/6363310

- Add the return policy in Merchant Center with: address of the returns page, country, return window in days, return method (in store, drop-off point, by post), any fees, and refund time.
- The returns page must be easy to find, open without login, and cover ordinary change of mind, not only faults.
- What we enter in Merchant Center must match the site (footer, returns page, banners).
- The site must state the return time limit, the method and any fees.

### A7. Site and business requirements

Source: https://support.google.com/merchants/answer/6363310

- Contact details clearly visible on the site (form, e-mail or phone).
- At least one ordinary payment method at checkout (card, invoice).
- Full terms shown before purchase, with the total cost.
- Secure checkout (https) and a working basket.
- Site language, feed language and product pages must all be the same language (Norwegian).
- Sign in to Merchant Center at least once every 14 months.

Business identity (business name, address, phone verification, verifying and claiming mobilisten.no): the Google page for this is https://support.google.com/merchants/answer/14286818 but we could not open it before our access limit was reached. The exact rules are (unconfirmed). Expect to enter the registered business name and address, verify a phone number and prove ownership of the web address.

### A8. Hidden product data on each product page (structured data)

This is information in the page code that Google reads. Source: https://developers.google.com/search/docs/appearance/structured-data/merchant-listing

Product:

- Required: name, image, offers. The offer must be a single Offer (not a price range), because we are the seller.
- Recommended: brand name, description, gtin, sku, mpn, colour, review score if we have real reviews.
- Variants (colours, storage sizes) are tied together with a ProductGroup. Its ID should be the same as item_group_id in the feed.

Offer:

- Required: price (above zero) and priceCurrency (NOK).
- Recommended: availability (InStock, OutOfStock and so on), itemCondition (NewCondition, RefurbishedCondition or UsedCondition, one only), url, priceValidUntil for offers. A priceValidUntil date in the past can stop the listing showing.

shippingDetails (OfferShippingDetails):

- Needs shippingRate (amount and currency, 0 for free delivery, same currency as the price), shippingDestination (country NO), and deliveryTime with handling time and transit time as minimum and maximum days.

hasMerchantReturnPolicy (MerchantReturnPolicy):

- Required: applicableCountry (NO) and returnPolicyCategory (for example a fixed return window).
- With a fixed window, merchantReturnDays is needed. Recommended: returnMethod, returnFees, returnShippingFeesAmount.

Google recommends setting the standard return and delivery policy once for the whole shop (on the Organization data) and only overriding it on single products that differ.

All values in this hidden data must equal what the customer sees on the page and what the feed says.

## Part B: Google Business Profile for the three shops

Source for B1 to B3: https://support.google.com/business/answer/3038177

### B1. Name

- The name must be the real-world name used on the shopfront, the website and stationery.
- Not allowed in the name: slogans (so not "Mobilisten, Norges mobilspesialist"), the shopping centre name ("Mobilisten Gunerius" is not allowed unless that is the real shop name on the sign), services ("mobilreparasjon"), phone numbers, web addresses, opening hours, AS, words in capitals.
- A chain must use the same name for all its shops in the country.
- Name change: a small change that keeps the same proper names and category can be edited directly. Otherwise Google treats it as a new business: the old profile is marked closed and a new one is created. Google also says multi-location businesses whose name changes "may be eligible" for rebranding.

Meaning for us: the profiles stay "Mobilexperten" until the signs change. Going from Mobilexperten to Mobilisten is a new proper name, so there is a risk the old profiles and their reviews cannot simply be renamed. Ask Google Business Profile support before the sign change. Whether the existing reviews follow is (unconfirmed).

### B2. Address and one profile per shop

- One profile per location, with the exact street address. Suite or unit number on address line 2.
- The Jernbanetorget unit must only have a profile if it is a real, staffed shop.

### B3. Categories

- Use as few as possible and as specific as possible. Choose what the business IS, not what it HAS.
- All shops in a chain that offer the same service must have the same primary category.
- Suggested: primary "Mobile phone shop" (Norwegian "Mobiltelefonbutikk"), secondary "Mobile phone repair shop" ("Mobiltelefonverksted"). Google does not publish its category list on a help page, so pick the exact wording from the list inside the profile editor. Category names are (unconfirmed).

### B4. Hours

Enter normal opening hours and add special hours for public holidays. Follow the shopping centre's hours only if the shop really keeps them.

### B5. Reviews

Sources: https://support.google.com/contributionpolicy/answer/7400114 and https://support.google.com/business/answer/3474122

Allowed:

- Asking customers for a review with the profile's review link or QR code, as long as there is no reward and no attempt to steer the score or the text.
- Replying publicly, politely and briefly. Flagging reviews that break Google's rules.

Not allowed:

- Rewards of any kind (money, discount, free screen glass) for a review, for changing a review or for removing a bad one.
- Asking only happy customers, or discouraging negative reviews.
- Pressuring customers to write a review while they are in the shop.
- Telling staff to collect a set number of reviews or reviews with certain words.
- Reviews from employees, former employees or others with a tie to the business.
- Offers or promotions in replies. Private customer details in replies.

Reviewers must be signed in to a Google account.
