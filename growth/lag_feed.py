#!/usr/bin/env python3
"""Makes a first draft of the product feed for Google, Prisjakt and Prisguiden.

Run:  python3 growth/lag_feed.py
Reads  content/produkter-rene.csv (only rows with keep = ja)
Writes growth/feed-utkast.csv, in Google's field names (see growth/krav-til-siden.md, section 2).

A draft, not ready to send: gtin (EAN) is empty for every product, image_link still points
to the old webshop, shipping is missing, and "Som ny" is sent as used until the company has
said whether those phones are refurbished.
"""
import csv, pathlib, re

root = pathlib.Path(__file__).parent.parent
rows = [r for r in csv.DictReader(open(root / "content" / "produkter-rene.csv", encoding="utf-8")) if r["keep"] == "ja"]
slug = lambda s: re.sub(r"[^a-z0-9]+", "-", s.lower().replace("+", " plus").replace("å", "a").replace("ø", "o").replace("æ", "ae")).strip("-")
cols = ["id", "title", "link", "image_link", "price", "availability", "brand", "gtin", "mpn", "condition", "grade",
        "item_group_id", "color", "google_product_category"]
with open(root / "growth" / "feed-utkast.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=cols)
    w.writeheader()
    for r in rows:
        used = r["condition"] != "ny"
        variant = "?" + "&".join(p for p in ("lagring=%s" % r["storage_gb"] if r["storage_gb"] else "", "farge=%s" % slug(r["colour"]) if r["colour"] else "",
                                             "tilstand=%s" % ("som-ny" if r["condition"] == "som ny" else "grad-" + r["grade"].lower()) if used else "") if p)
        w.writerow({"id": r["varenr"], "title": r["clean_name"], "link": "https://mobilisten.no" + r["path"] + (variant if len(variant) > 1 else ""),
                    "image_link": r["image_url"], "price": "%s.00 NOK" % r["price_inc_vat"], "availability": "in_stock",
                    "brand": r["brand"], "gtin": "", "mpn": r["varenr"], "condition": "used" if used else "new",
                    "grade": r["grade"] or ("Som ny" if used else ""), "item_group_id": slug(r["brand"] + " " + r["model"]) + ("-brukt" if used else ""),
                    "color": r["colour"], "google_product_category": "267"})
print(len(rows), "products in growth/feed-utkast.csv")
