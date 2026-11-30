#!/usr/bin/env python3
"""Cleans the names of every phone read from the webshop.

Run:  python3 content/rens_navn.py
Reads  content/produkter-alle.csv   (451 phones, as the webshop writes them)
Writes content/produkter-rene.csv   (clean name, brand, model, storage, colour,
                                     condition, type, keep / drop / clarify, reason)

The rules are the ones in content/sortiment.md, sections 4 and 5.
keep = ja      goes on Mobilisten
keep = nei     dropped, the reason says why
keep = avklar  cannot be decided without an answer from the company
"""
import csv, pathlib, re, unicodedata
from collections import defaultdict

here = pathlib.Path(__file__).parent

# (regex on the lower-case name, brand, model, launch year or None when the
# year is not known here, type). First match wins, so longer names come first.
M = [
    # Apple
    (r"iphone 18 pro max", "Apple", "iPhone 18 Pro Max", None, "smart"),
    (r"iphone 18 pro", "Apple", "iPhone 18 Pro", None, "smart"),
    (r"iphone 17 pro", "Apple", "iPhone 17 Pro", 2025, "smart"),
    (r"iphone 17", "Apple", "iPhone 17", 2025, "smart"),
    (r"iphone 16 pro ?m", "Apple", "iPhone 16 Pro Max", 2024, "smart"),
    (r"iphone 16 pro", "Apple", "iPhone 16 Pro", 2024, "smart"),
    (r"iphone 16", "Apple", "iPhone 16", 2024, "smart"),
    (r"iphone 15 pro m", "Apple", "iPhone 15 Pro Max", 2023, "smart"),
    (r"iphone 15 pro", "Apple", "iPhone 15 Pro", 2023, "smart"),
    (r"iphone 15", "Apple", "iPhone 15", 2023, "smart"),
    (r"iphone 14 pro max", "Apple", "iPhone 14 Pro Max", 2022, "smart"),
    (r"iphone 14 pro", "Apple", "iPhone 14 Pro", 2022, "smart"),
    (r"iphone 14 plus", "Apple", "iPhone 14 Plus", 2022, "smart"),
    (r"iphone 13 pro max", "Apple", "iPhone 13 Pro Max", 2021, "smart"),
    (r"iphone 13 pro", "Apple", "iPhone 13 Pro", 2021, "smart"),
    (r"iphone 12 mini", "Apple", "iPhone 12 mini", 2020, "smart"),
    (r"iphone 12", "Apple", "iPhone 12", 2020, "smart"),
    (r"iphone 11 pro max", "Apple", "iPhone 11 Pro Max", 2019, "smart"),
    (r"iphone 11 pro", "Apple", "iPhone 11 Pro", 2019, "smart"),
    (r"iphone xs max", "Apple", "iPhone Xs Max", 2018, "smart"),
    (r"iphone se 3rd", "Apple", "iPhone SE (3. generasjon)", 2022, "smart"),
    (r"iphone 7 plus", "Apple", "iPhone 7 Plus", 2016, "smart"),
    (r"iphone 7", "Apple", "iPhone 7", 2016, "smart"),
    # Samsung, old stock first so "galaxy s6" is not read as something newer
    (r"galaxy young 2", "Samsung", "Galaxy Young 2", 2014, "smart"),
    (r"galaxy young", "Samsung", "Galaxy Young", 2013, "smart"),
    (r"xcover 3 \(2016\)", "Samsung", "Galaxy Xcover 3 (2016)", 2016, "robust"),
    (r"xcover 3", "Samsung", "Galaxy Xcover 3", 2015, "robust"),
    (r"xcover ii", "Samsung", "Galaxy Xcover 2", 2013, "robust"),
    (r"xcover 550", "Samsung", "Xcover 550", 2015, "robust"),
    (r"galaxy j5", "Samsung", "Galaxy J5 (2016)", 2016, "smart"),
    (r"galaxy j3", "Samsung", "Galaxy J3 (2016)", 2016, "smart"),
    (r"galaxy a6\b", "Samsung", "Galaxy A6", 2018, "smart"),
    (r"galaxy a5 \(2016\)", "Samsung", "Galaxy A5 (2016)", 2016, "smart"),
    (r"galaxy a21s", "Samsung", "Galaxy A21s", 2020, "smart"),
    (r"galaxy a32 lte", "Samsung", "Galaxy A32 Enterprise Edition", 2021, "smart"),
    (r"galaxy a32", "Samsung", "Galaxy A32", 2021, "smart"),
    (r"galaxy alpha", "Samsung", "Galaxy Alpha", 2014, "smart"),
    (r"galaxy s6 edge", "Samsung", "Galaxy S6 Edge", 2015, "smart"),
    (r"galaxy note 3", "Samsung", "Galaxy Note 3", 2013, "smart"),
    (r"galaxy note,", "Samsung", "Galaxy Note", 2011, "smart"),
    (r"fold 3", "Samsung", "Galaxy Z Fold3", 2021, "smart"),
    (r"flip4", "Samsung", "Galaxy Z Flip4", 2022, "smart"),
    # Samsung, current
    (r"fold8 (ultra|u)\b", "Samsung", "Galaxy Z Fold8 Ultra", None, "smart"),
    (r"fold8", "Samsung", "Galaxy Z Fold8", None, "smart"),
    (r"z fold7|z q7", "Samsung", "Galaxy Z Fold7", 2025, "smart"),
    (r"z fold6", "Samsung", "Galaxy Z Fold6", 2024, "smart"),
    (r"flip8", "Samsung", "Galaxy Z Flip8", None, "smart"),
    (r"z flip6", "Samsung", "Galaxy Z Flip6", 2024, "smart"),
    (r"s26 ultra", "Samsung", "Galaxy S26 Ultra", None, "smart"),
    (r"s26\+", "Samsung", "Galaxy S26+", None, "smart"),
    (r"s26 fe", "Samsung", "Galaxy S26 FE", None, "smart"),
    (r"s26", "Samsung", "Galaxy S26", None, "smart"),
    (r"s25 (ultra|u)\b", "Samsung", "Galaxy S25 Ultra", 2025, "smart"),
    (r"s25 edge", "Samsung", "Galaxy S25 Edge", 2025, "smart"),
    (r"s25\+", "Samsung", "Galaxy S25+", 2025, "smart"),
    (r"s25", "Samsung", "Galaxy S25", 2025, "smart"),
    (r"s24 ultra", "Samsung", "Galaxy S24 Ultra", 2024, "smart"),
    (r"s24", "Samsung", "Galaxy S24", 2024, "smart"),
    (r"s23 ultra", "Samsung", "Galaxy S23 Ultra", 2023, "smart"),
    (r"s23 fe", "Samsung", "Galaxy S23 FE", 2023, "smart"),
    (r"s23\+", "Samsung", "Galaxy S23+", 2023, "smart"),
    (r"s22 ultra", "Samsung", "Galaxy S22 Ultra", 2022, "smart"),
    (r"s22\+", "Samsung", "Galaxy S22+", 2022, "smart"),
    (r"s21 ultra", "Samsung", "Galaxy S21 Ultra", 2021, "smart"),
    (r"s21 fe", "Samsung", "Galaxy S21 FE 5G", 2022, "smart"),
    (r"s21\+", "Samsung", "Galaxy S21+", 2021, "smart"),
    (r"s21", "Samsung", "Galaxy S21", 2021, "smart"),
    (r"xcover7 pro", "Samsung", "Galaxy XCover7 Pro", 2025, "robust"),
    (r"xcover7", "Samsung", "Galaxy XCover7", 2024, "robust"),
    (r"a57", "Samsung", "Galaxy A57 5G", None, "smart"),
    (r"a55", "Samsung", "Galaxy A55 5G", 2024, "smart"),
    (r"a54", "Samsung", "Galaxy A54 5G", 2023, "smart"),
    (r"a37", "Samsung", "Galaxy A37 5G", None, "smart"),
    (r"a36", "Samsung", "Galaxy A36 5G", 2025, "smart"),
    (r"a27", "Samsung", "Galaxy A27 5G", None, "smart"),
    (r"a18", "Samsung", "Galaxy A18", None, "smart"),
    (r"a17 5g", "Samsung", "Galaxy A17 5G", 2025, "smart"),
    (r"a17", "Samsung", "Galaxy A17", 2025, "smart"),
    # Google
    (r"pixel 11 pro fold", "Google", "Pixel 11 Pro Fold", None, "smart"),
    (r"pixel 11 pro xl", "Google", "Pixel 11 Pro XL", None, "smart"),
    (r"pixel 11 pro", "Google", "Pixel 11 Pro", None, "smart"),
    (r"pixel 11", "Google", "Pixel 11", None, "smart"),
    (r"pixel 10 p fo", "Google", "Pixel 10 Pro Fold", 2025, "smart"),
    (r"pixel 10 pro", "Google", "Pixel 10 Pro", 2025, "smart"),
    (r"pixel 10", "Google", "Pixel 10", 2025, "smart"),
    (r"pixel 9a", "Google", "Pixel 9a", 2025, "smart"),
    # Motorola
    (r"edge 70 fusion", "Motorola", "Edge 70 Fusion", None, "smart"),
    (r"edge 70 max", "Motorola", "Edge 70 Max", None, "smart"),
    (r"edge 70", "Motorola", "Edge 70", None, "smart"),
    (r"signature", "Motorola", "Signature", None, "smart"),
    (r"g87", "Motorola", "Moto G87", None, "smart"),
    (r"g77", "Motorola", "Moto G77", None, "smart"),
    (r"g67", "Motorola", "Moto G67", None, "smart"),
    # Button, senior and rugged phones
    (r"nokia 105", "Nokia", "105 4G", None, "knapp"),
    (r"nokia 235", "Nokia", "235 4G (2026)", 2026, "knapp"),
    (r"nokia 3210", "Nokia", "3210 4G (2024)", 2024, "knapp"),
    (r"hmd 2660", "HMD", "2660 Flip", None, "knapp"),
    (r"leva l11", "Doro", "Leva L11", None, "senior"),
    (r"leva l21", "Doro", "Leva L21", None, "senior"),
    (r"leva l31", "Doro", "Leva L31", None, "senior"),
    (r"leva x10", "Doro", "Leva X10", None, "senior"),
    (r"aurora 11", "Doro", "Aurora 11", None, "senior"),
    (r"aurora 21", "Doro", "Aurora 21", None, "senior"),
    (r"aurora 31", "Doro", "Aurora 31", None, "senior"),
    (r"core-s5", "Crosscall", "Core-S5", None, "robust"),
    (r"core-m5", "Crosscall", "Core-M5", None, "robust"),
    (r"core-m6", "Crosscall", "Core-M6", None, "robust"),
    (r"core-x5", "Crosscall", "Core-X5", None, "robust"),
    (r"stellar-m6e", "Crosscall", "Stellar-M6E", None, "robust"),
    (r"stellar-m6", "Crosscall", "Stellar-M6", None, "robust"),
    (r"stellar-x5s", "Crosscall", "Stellar-X5s", None, "robust"),
    (r"stellar-x5", "Crosscall", "Stellar-X5", None, "robust"),
    (r"fairphone 6", "Fairphone", "Fairphone 6", 2025, "smart"),
    # Brands that are an open question (sortiment.md, question 9)
    (r"realme c100", "Realme", "C100 5G", None, "smart"),
    (r"realme 16 pro\+", "Realme", "16 Pro+ 5G", None, "smart"),
    (r"realme 16 pro", "Realme", "16 Pro 5G", None, "smart"),
    (r"realme gt 8 pro", "Realme", "GT 8 Pro", None, "smart"),
    (r"honor 400 lite", "Honor", "400 Lite", 2025, "smart"),
    (r"nubia neo 5 gt", "ZTE", "Nubia Neo 5 GT", None, "smart"),
    (r"armor 28 ultra", "Ulefone", "Armor 28 Ultra Thermal", None, "robust"),
    # Other old stock
    (r"nokia 3 ds", "Nokia", "3", 2017, "smart"),
    (r"nokia 8 ta", "Nokia", "8", 2017, "smart"),
    (r"lumia 640", "Microsoft", "Lumia 640 LTE", 2015, "smart"),
    (r"lumia 950", "Microsoft", "Lumia 950", 2015, "smart"),
    (r"xperia sola", "Sony", "Xperia Sola", 2012, "smart"),
    (r"xperia xa", "Sony", "Xperia XA", 2016, "smart"),
    (r"xperia m5", "Sony", "Xperia M5", 2016, "smart"),
    (r"xperia z3\+", "Sony", "Xperia Z3+", 2015, "smart"),
    (r"xperia z3 compact", "Sony", "Xperia Z3 Compact", 2014, "smart"),
    (r"xperia xz|f8331", "Sony", "Xperia XZ", 2016, "smart"),
    (r"ascend p7", "Huawei", "Ascend P7", 2014, "smart"),
    (r"honor 7 lite", "Huawei", "Honor 7 Lite", 2016, "smart"),
    (r"honor 7", "Huawei", "Honor 7", 2015, "smart"),
    (r"honor 8", "Huawei", "Honor 8", 2016, "smart"),
    (r"nexus 6p", "Huawei", "Nexus 6P", 2015, "smart"),
    (r"p20 lite", "Huawei", "P20 Lite", 2018, "smart"),
    (r"huawei p9|p9 grey", "Huawei", "P9", 2016, "smart"),
    (r"\bp8\b", "Huawei", "P8", 2015, "smart"),
]

NOT_PHONES = [
    (r"devolo mesh", "Ikke en telefon (nettverkssett). Feilmerket som Doro"),
    (r"watch gt", "Ikke en telefon (klokke) med telefonspesifikasjoner i navnet"),
    (r"tablet z3", "Ikke en telefon (nettbrett). Feil merke i navnet"),
]
CODE_ONLY = [r"^honor 5109[a-z]{4}$", r"^(nokia|sony) sony-xperia-z1-compact", r"^samsung sams20pg985"]

# Colour as written in the source (lower case) -> colour on Mobilisten.
# Plain colours are in Norwegian. The makers' own colour names are kept.
COL = {
    "light blue": "Lyseblå", "l.blue": "Lyseblå", "light pink": "Lyserosa", "l.violet": "Lys fiolett",
    "a.yellow": "Amber Yellow", "p.black": "Phantom Black", "onyx black": "Onyx Black", "marble gray": "Marble Gray",
    "t.black": "Titanium Black", "t.gray": "Titanium Gray", "t.violet": "Titanium Violet", "t.yellow": "Titanium Yellow",
    "t.blue": "Titanium Blue", "t.white": "Titanium White", "titanium jetblack": "Titanium Jetblack",
    "titanium black": "Titanium Black", "titanium gray": "Titanium Gray", "titanium grey": "Titanium Grey",
    "nat tit": "Natural Titanium", "blk.tit": "Black Titanium", "des tit": "Desert Titanium", "wht tit": "White Titanium",
    "blk t ": "Black Titanium", "blu t ": "Blue Titanium",
    "midnight black": "Midnight", "space grey": "Space Grey", "black sapphire": "Black Sapphire", "ceramic white": "Ceramic White",
    "awesome black": "Awesome Black", "silver shadow": "Silver Shadow", "blue shad": "Blue Shadow", "violet shadow": "Violet Shadow",
    "violet s": "Violet Shadow", "blue black": "Blue Black", "cobalt violet": "Cobalt Violet", "cobolt v": "Cobalt Violet",
    "cobolt w": "Hvit", "sky blue": "Sky Blue", "icyblue": "Icy Blue", "iceblue": "Icy Blue", "graygreen": "Grågrønn",
    "nile green": "Nile Green", "arctic seal gray": "Arctic Seal Gray", "arktisk skjeggfisk": "Arctic Seal",
    "black olive": "Pantone Black Olive", "lily pad": "Pantone Lily Pad", "gadget gray": "Gadget Gray",
    "bronze green": "Bronze Green", "dark shadow": "Dark Shadow", "martini olive": "Martini Olive",
    "orient blue": "Pantone Orient Blue", "silhouette": "Pantone Silhouette", "horizon black": "Horizon Black",
    "velvet grey": "Velvet Grey", "sprouting green": "Sprouting Green", "pebble grey": "Pebble Grey",
    "master grey": "Master Grey", "master gold": "Master Gold", "urban blue": "Urban Blue", "cosmic orange": "Cosmic Orange",
    "titanium grey (gra": "Titanium Grey", "rose gold": "Rose Gold", "nordics steel": "Steel",
    "black/white": "Svart/Hvit", "graphite/white": "Grafitt/Hvit", "red/white": "Rød/Hvit", "white/black": "Hvit/Svart",
    "obsidian": "Obsidian", " obs": "Obsidian", " ms": "Moonstone", "canyon": "Canyon", "canyonfarge": "Canyon", "fog": "Fog", "tåke": "Fog",
    "olive": "Olive", "oliven": "Olive", "frost": "Frost", "hibiskus": "Hibiskus", "pistasie": "Pistasie",
    "burgundy": "Burgundy", "glacier": "Glacier", "grågrønn": "Grågrønn", "lavendel": "Lavendel", "lavender": "Lavendel",
    " lav": "Lavendel", "kremfarget": "Krem", "cream": "Krem", "charcoal": "Koksgrå", "e.edi g": "Koksgrå", "bone": "Beige",
    "graphite": "Grafitt", "grafitt": "Grafitt", " grp": "Grafitt", "marineblå": "Marineblå", "navy": "Marineblå",
    "lilac": "Lilla", "purple": "Lilla", "violet": "Fiolett", "voliet": "Fiolett", "viole": "Fiolett", "mint": "Mint",
    "black": "Svart", "svart": "Svart", "sort": "Svart", " blk": "Svart", "e.e b": "Svart", "white": "Hvit", "hvit": "Hvit",
    "blue": "Blå", "blå": "Blå", "green": "Grønn", "grønn": "Grønn", "red": "Rød", "pink": "Rosa", "rosa": "Rosa",
    "gray": "Grå", "grey": "Grå", "grå": "Grå", "silver": "Sølv", "sølv": "Sølv", "gold": "Gull", "yellow": "Gul",
}
COL_KEYS = sorted(COL, key=len, reverse=True)
# Colour names that were shortened or badly translated in the source and must be checked against the maker
COL_CHECK = {"Titanium Blue", "Titanium White", "Arctic Seal"}

# Prices that look wrong next to newer models in the same list
PRICE_CHECK = {
    "GA09744-GB": "Prisen (14 075 kr) er høyere enn Pixel 11 Pro 512 GB (13 174 kr). Sjekk prisen",
    "GA10313-GB": "Prisen (17 317 kr) er høyere enn Pixel 11 Pro XL 512 GB (15 511 kr). Sjekk prisen",
}

GRADE_TXT = {"A": "Brukt, grad A", "B": "Brukt, grad B", "C": "Brukt, grad C"}


def slug(s):
    s = unicodedata.normalize("NFKD", s.replace("æ", "ae").replace("ø", "o").replace("å", "a").replace("+", " plus"))
    s = "".join(c for c in s if not unicodedata.combining(c)).lower()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


def storage(name, used):
    n = name.lower()
    m = re.search(r"\b([12])\s?tb\b", n)
    if m and "msd-2tb" not in n[max(0, m.start() - 4):m.end()]:
        return int(m.group(1)) * 1024
    vals = [int(v) for v in re.findall(r"(?<![\d.])\b(\d{2,4})\s?gb\b", n)]
    vals += [int(v) for v in re.findall(r"\b\d{1,2}\s?(?:gb)?\s?[+/ -]\s?(64|128|256|512)\b", n)]
    vals += [int(v) for v in re.findall(r"\b(64|128|256|512) (?=[a-z])", n)]
    vals = [v for v in vals if v in (16, 32, 64, 128, 256, 512, 1000)]
    if not vals:
        return ""
    v = max(vals)
    return 1024 if v == 1000 else v


def colour(name, model):
    n = " " + name.lower() + " "
    n = n.replace(model.lower(), " ")
    n = re.sub(r"incl\.? black (cable|cabel)", " ", n)
    n = re.sub(r"[abc]-grade", " ", n)
    for k in COL_KEYS:
        if (k in n) if not k.isalpha() else re.search(r"(?<![a-zæøå])" + re.escape(k) + r"(?![a-zæøå])", n):
            c = COL[k]
            if c == "Fiolett" and model.startswith("Galaxy S26"):
                c = "Cobalt Violet"   # the maker's name, as the operator listing of the same phone writes it
            return c
    return ""


def gb(v):
    return "" if v == "" else ("%d TB" % (v // 1024) if v >= 1024 else "%d GB" % v)


def clean(row):
    name, vnr = row["original_name"], row["varenr"]
    low = name.lower()
    out = dict(row, clean_name="", brand="", model="", storage_gb="", colour="", condition="ny", grade="",
               type="", keep="", reason="", path="")
    for pat, why in NOT_PHONES:
        if re.search(pat, low):
            out.update(keep="nei", reason=why, condition="")
            return out
    if any(re.search(p, low) for p in CODE_ONLY):
        out.update(keep="nei", reason="Navnet er bare en kode eller et varenummer. Modellen må identifiseres før den kan tas med",
                   brand=name.split()[0].capitalize(), condition="")
        return out
    hit = next((m for m in M if re.search(m[0], low)), None)
    if not hit:
        out.update(keep="avklar", reason="Modellen ble ikke gjenkjent", condition="")
        return out
    _, brand, model, year, typ = hit
    g = re.search(r"2nd-([abc])", (name + " " + vnr).lower())
    som_ny = "(som ny)" in low
    ee = bool(re.search(r"\bee\b|e\.edi|e\.e b|enterprise", low)) and brand == "Samsung"
    if ee and "Enterprise" not in model:
        model += " Enterprise Edition"
    st = storage(name, bool(g)) if typ != "knapp" and not model.startswith("Leva") else ""
    col = colour(name, model.replace(" Enterprise Edition", ""))
    notes = []
    if not col and brand == "Samsung" and re.search(r"[A-Z0-9]ZK[A-Z]", vnr):
        col = "Svart"
        notes.append("Farge lest fra varenummeret")
    cond = "brukt" if g else ("som ny" if som_ny else "ny")
    parts = [brand, model] if not (brand == "Fairphone") else [model]
    if st:
        parts.append(gb(st))
    if col:
        parts.append(col)
    cname = " ".join(parts)
    if g:
        cname += " (%s)" % GRADE_TXT[g.group(1).upper()]
    elif som_ny:
        cname += " (Som ny)"
    base = "/brukt/" if (g or som_ny) else "/mobiler/"
    out.update(clean_name=cname, brand=brand, model=model, storage_gb=st, colour=col, condition=cond,
               grade=g.group(1).upper() if g else "", type={"smart": "smarttelefon", "knapp": "knappetelefon",
               "senior": "seniortelefon", "robust": "robust mobil"}[typ], path="%s%s/%s/" % (base, slug(brand), slug(model)))

    # Keep, drop or clarify. The first rule that matches decides (sortiment.md, section 4).
    wrong_brand = name.split()[0].lower() not in (brand.lower(), "apple" if brand == "Apple" else brand.lower()) \
        and not (brand == "Microsoft" or (brand == "Huawei" and name.upper().startswith("HUAWEI")))
    if name.split()[0].lower() != brand.lower():
        notes.append("Feil merke i kilden (%s)" % name.split()[0])
    if not st and typ in ("smart", "robust") and brand not in ("Crosscall",) and not model.startswith("Aurora"):
        notes.append("Lagring ikke oppgitt i kilden")
    if not col:
        notes.append("Farge ikke oppgitt i kilden")
    if col in COL_CHECK or "skjeggfisk" in low:
        notes.append("Fargenavnet er forkortet eller feil oversatt i kilden og må sjekkes mot produsentens navn")
    if year is not None and year < 2022 and not g:
        keep, why = "nei", "Gammel modell (lansert %d), solgt som ny fra gammelt lager" % year
    elif brand in ("Sony", "Huawei", "Microsoft"):
        keep, why = "nei", "Gammel modell"
    elif vnr.upper().endswith("-US"):
        keep, why = "avklar", "Varenummeret slutter på -US (amerikansk variant). Avklar nett, lader og garanti"
    elif "ambassad" in low:
        keep, why = "avklar", "Merket Ambassadørtelefon. Avklar hva det betyr og om prisen stemmer"
    elif "telenor fri" in low:
        keep, why = "avklar", "Merket Telenor FRI. Avklar hva det betyr"
    elif g and g.group(1) == "c":
        keep, why = "nei", "Grad C: foreslått utelatt fra Mobilisten (åpent spørsmål til selskapet)"
    elif g and year is not None and year <= 2021:
        keep, why = "avklar", "Brukt modell lansert %d. Sjekk at den fortsatt får sikkerhetsoppdateringer" % year
    elif brand in ("Realme", "Honor", "ZTE", "Ulefone"):
        keep, why = "avklar", "Merket er et åpent spørsmål: skal Mobilisten føre %s?" % brand
    elif g:
        keep, why = "ja", "Brukt grad %s med 2 års garanti oppgitt i kilden" % g.group(1).upper()
    elif som_ny:
        keep, why = "ja", "Merket Som ny i kilden. Hva Som ny betyr må bekreftes"
    elif typ == "knapp":
        keep, why = "ja", "Knappetelefon i dagens sortiment"
    elif typ == "senior":
        keep, why = "ja", "Seniortelefon i dagens sortiment"
    elif typ == "robust":
        keep, why = "ja", "Robust mobil i dagens sortiment"
    elif ee:
        keep, why = "ja", "Bedriftsutgave (Enterprise Edition), aktuell modell"
    elif year is not None and year <= 2023:
        keep, why = "ja", "Eldre modell (lansert %d), innenfor regelen om 2022 eller senere" % year
    else:
        keep, why = "ja", "Aktuell modell"
    if keep == "ja" and not st and typ == "smart" and not model.startswith("Aurora"):
        keep, why = "avklar", "Lagring mangler i kilden, så varianten kan ikke navngis"
    if vnr in PRICE_CHECK:
        keep, why = "avklar", PRICE_CHECK[vnr]
    out.update(keep=keep, reason=". ".join([why] + notes))
    return out


rows = [clean(r) for r in csv.DictReader(open(here / "produkter-alle.csv", encoding="utf-8"))]

# Operator variants (-MOBIT, "TN", "Telenor"): a copy when the same product code exists without it
codes = {r["varenr"].upper(): r for r in rows}
for r in rows:
    v = r["varenr"].upper()
    if v.endswith("-MOBIT") and r["keep"] == "ja":
        twin = codes.get(v[:-6])
        if twin and twin["keep"] != "nei":
            r["keep"] = "nei"
            r["reason"] = "Duplikat: samme variant ligger uten operatørmerking til %s kr (varenr. %s). Operatørvariant (TN, Telenor), betydning ubekreftet" % (twin["price_inc_vat"], twin["varenr"])
        else:
            r["keep"] = "avklar"
            r["reason"] = "Eneste oppføring av denne varianten, men den er en operatørvariant (TN, Telenor, varenr. -MOBIT). Avklar hva det betyr før den tas med. " + r["reason"].split(". ", 1)[-1] if ". " in r["reason"] else "Eneste oppføring av denne varianten, men den er en operatørvariant (TN, Telenor, varenr. -MOBIT). Avklar hva det betyr før den tas med"

# Same model, storage, colour and condition listed more than once: keep the first (cheapest)
seen = {}
for r in rows:
    if r["keep"] != "ja" or not r["colour"]:
        continue
    key = (r["brand"], r["model"], r["storage_gb"], r["colour"], r["condition"], r["grade"])
    if key in seen:
        r["keep"] = "avklar"
        r["reason"] = "Samme variant ligger også til %s kr (varenr. %s). Avklar hvilken som er riktig" % (seen[key]["price_inc_vat"], seen[key]["varenr"])
    else:
        seen[key] = r

# Price far above the same model and storage in another colour
groups = defaultdict(list)
for r in rows:
    if r["keep"] == "ja":
        groups[(r["brand"], r["model"], r["storage_gb"], r["condition"], r["grade"])].append(r)
for g in groups.values():
    low = min(int(r["price_inc_vat"]) for r in g)
    for r in g:
        if int(r["price_inc_vat"]) > low * 1.25:
            r["keep"] = "avklar"
            r["reason"] = "Prisen (%s kr) ligger langt over samme modell og lagring i annen farge (%d kr). Sjekk prisen. " % (r["price_inc_vat"], low) + r["reason"]

cols = ["original_name", "clean_name", "brand", "model", "storage_gb", "colour", "condition", "grade", "type",
        "varenr", "price_inc_vat", "stock", "keep", "reason", "path", "source_url", "image_url"]
with open(here / "produkter-rene.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=cols)
    w.writeheader()
    w.writerows({c: r[c] for c in cols} for r in rows)

n = defaultdict(int)
for r in rows:
    n[r["keep"]] += 1
print(len(rows), "phones:", dict(n))
