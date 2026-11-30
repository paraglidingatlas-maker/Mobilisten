# Forwarding map for the old addresses (videresending)

Written 30 November 2026. Addresses were read from the front pages of the old sites the same day. New paths follow `sideliste.md`.

All forwards are permanent (301). Search engines then move the old pages' standing to the new ones.

## 1. mobil-experten.no and mobex.no

mobex.no shows the same pages as mobil-experten.no, so the same table applies to both. Forward both web addresses whole, with and without www.

| Old address | New address |
|---|---|
| `/` and `/index.php` | `https://mobilisten.no/` |
| `/index.php?section=store` | `/butikker/` |
| `/index.php?section=gunerius` | `/butikker/gunerius/` |
| `/index.php?section=strommen` | `/butikker/strommen/` |
| `/index.php?section=metro` | `/butikker/metro/` |
| `/index.php?section=contact` and `/contact.php` | `/kundeservice/kontakt/` |
| `/service.php` | `/reparasjon/` |
| Everything else | `https://mobilisten.no/` |

The old site uses the part after the question mark to choose the page. The forwarding rule must therefore look at `section=`, not only at the path.

## 2. webshop.dataspesialisten.no

Only the phone part moves. If the old webshop stays open for business IT customers (the suggestion in the plan), all other categories stay where they are.

| Old address | New address | Note |
|---|---|---|
| `/mobiltelefoner/cat-c/c36176` and every page under it (`/pi_2/ps_90`, `/s_11`, `/r_`) | `/mobiler/` | 452 phones today |
| `/mobiltelefontilbehor/cat-c/c36206` and every page under it | `/tilbehor/` | 1,591 accessories today |
| `/<name>/cat-p/c36176/p<number>`: a phone that is kept | Its new product page, `/mobiler/<merke>/<modell>/` or `/brukt/<merke>/<modell>/` | One line per product. Old addresses are in `produkter-alle.csv`, column `source_url` |
| `/<name>/cat-p/c36176/p<number>`: a phone that is dropped | `/mobiler/<merke>/` if the brand is still sold, otherwise `/mobiler/` | |
| `/<name>/cat-p/c36206/p<number>`: an accessory that is kept | Its new product page under `/tilbehor/` | Old addresses are in `tilbehor-alle.csv`, column `source_url` |
| `/<name>/cat-p/c36206/p<number>`: an accessory that is dropped | `/tilbehor/` | |
| `/<name>/cat-p/c/p<number>`: front page offers such as `/apple-iphone-14-pro-max/cat-p/c/p1500010191` | The same phone's new product page | The same product can have two old addresses, with and without the category number |
| `/guides/eet_mobile` | `/tilbehor/` | Accessory guide from the distributor |
| `/pages/terms`, `/pages/privacy`, `/pages/company`, `/contactform`, `/shoppingcart`, `/campaigns` | No forward while the old webshop stays open | If the old webshop closes: `/kundeservice/vilkar/`, `/kundeservice/personvern/`, `/om-oss/`, `/kundeservice/kontakt/`, `/handlekurv/`, `/` |
| `/nettbrett/cat-c/c92309` and all other categories | No forward | Stay on the Dataspesialisten webshop |

dataspesialisten.no (without "webshop") forwards to the webshop today. Leave that as it is.

## 3. Other web addresses

| Address | Forward to |
|---|---|
| mobilspesialisten.no (to be registered) | `https://mobilisten.no/`, every path to the front page |
| www.mobilisten.no | `https://mobilisten.no/`, same path |

## 4. Before launch

1. Build the product lines in section 2 as a file with two columns (old address, new address) once the kept range and the new product addresses are final. The two CSV files already hold every old address.
2. The old webshop runs on a ready-made shop system. Ask the supplier whether it can forward single product and category addresses. If it cannot, the phone categories must at least be hidden from search engines and link to mobilisten.no.
3. Test every line in section 1 and a sample of 50 product lines after launch.
4. Keep the forwards for at least one year. Keep mobil-experten.no and mobex.no registered so nobody else can take them.
5. Tell Google about the move in Search Console (change of address) for mobil-experten.no.

## 5. Open points

- Whether the old webshop keeps selling phones to business customers. If it does, phone pages there should not be forwarded but pointed to mobilisten.no as the main version.
- Who controls the web address settings for mobil-experten.no and mobex.no.
- `/pages/167` on the webshop was not opened. Check what it is before launch.
