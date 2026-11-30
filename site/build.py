#!/usr/bin/env python3
"""Builds the Mobilisten design pages from site/src/.

Run:  python3 site/build.py
Makes one linked page per entry in PAGES, js/modeller.js (the repair model
list from content/reparasjon-modeller.csv) and preview.html (all pages in
one file, for viewing the design anywhere).
"""
import csv, json, pathlib, re, unicodedata

root = pathlib.Path(__file__).parent
src = root / "src"
read = lambda p: (root / p).read_text(encoding="utf-8")

HEAD = """<!DOCTYPE html>
<html lang="nb">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#F6F3EC">
<meta name="robots" content="noindex">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Mobilisten">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{share}img/del.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
{ld}<script>document.documentElement.className += ' js';</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Sora:wght@400;600&display=swap">
{css}
</head>
<body>
"""

# Where the design is shown today. The share picture needs a full address. Change to https://mobilisten.no/ at launch,
# and remove the "noindex" line in HEAD at the same time.
SHARE = "https://paraglidingatlas-maker.github.io/Mobilisten/site/"

# The three shops. Facts from content/butikker.md.
SHOPS = {
    "butikk.html": dict(view="butikk", key="gunerius",
        NAME="Gunerius, Oslo sentrum", SHORT="Gunerius",
        LEDE="Kjøp, hent, reparer og bytt inn mobilen midt i Oslo. Du finner oss i Gunerius Shoppingsenter i Storgata.",
        ADDR="Storgata 32, 0184 Oslo", TEL="913 27 911", TELRAW="+4791327911",
        WEEK="09 til 20", SAT="10 til 18", MAPQ="Storgata+32%2C+0184+Oslo", MAPTEXT="Storgata 32, Oslo",
        title="Mobilisten Gunerius, Oslo sentrum",
        desc="Mobilisten i Gunerius Shoppingsenter, Storgata 32. Salg, henting, reparasjon og innbytte av mobiler."),
    "butikk-strommen.html": dict(view="strommen", key="strommen",
        NAME="Strømmen Storsenter", SHORT="Strømmen",
        LEDE="Kjøp, hent, reparer og bytt inn mobilen på Romerike. Du finner oss i Strømmen Storsenter.",
        ADDR="Støperiveien 5, 2010 Strømmen", TEL="988 11 999", TELRAW="+4798811999",
        WEEK="10 til 21", SAT="10 til 19", MAPQ="St%C3%B8periveien+5%2C+2010+Str%C3%B8mmen", MAPTEXT="Støperiveien 5, Strømmen",
        title="Mobilisten Strømmen Storsenter",
        desc="Mobilisten i Strømmen Storsenter, Støperiveien 5. Salg, henting, reparasjon og innbytte av mobiler."),
    "butikk-metro.html": dict(view="metro", key="metro",
        NAME="Metro Senter, Lørenskog", SHORT="Metro",
        LEDE="Kjøp, hent, reparer og bytt inn mobilen i Lørenskog. Du finner oss i Metro Senter.",
        ADDR="Bibliotekgata 30, 1473 Lørenskog", TEL="454 94 901", TELRAW="+4745494901",
        WEEK="10 til 21", SAT="10 til 19", MAPQ="Bibliotekgata+30%2C+1473+L%C3%B8renskog", MAPTEXT="Bibliotekgata 30, Lørenskog",
        title="Mobilisten Metro Senter, Lørenskog",
        desc="Mobilisten i Metro Senter, Bibliotekgata 30. Salg, henting, reparasjon og innbytte av mobiler."),
}

def other_shops(me):
    out = []
    for name, s in SHOPS.items():
        if name == me:
            continue
        out.append('<article class="shop"><h3 class="h3">%s</h3><p class="small muted" style="margin-top:8px">%s. Hverdager %s, lørdag %s.</p>'
                   '<a class="textlink" href="%s">Vis butikken</a></article>' % (s["NAME"], s["ADDR"], s["WEEK"], s["SAT"], name))
    return "\n        ".join(out)

PAGES = {
    "index.html": dict(body="src/forside.html", view="forside", nav="",
        title="Mobilisten – Norges mobilspesialist",
        desc="Mobiler som kommer klar til bruk: ladet, oppdatert og med skjermglass montert. Levering samme dag i Oslo. Salg, reparasjon og innbytte."),
    "mobiler.html": dict(body="src/mobiler.html", view="mobiler", nav="MOB",
        title="Mobiler – Mobilisten",
        desc="Nye og brukte mobiler uten binding. Klar til bruk og levert samme dag i Oslo."),
    "produkt.html": dict(body="src/produkt.html", view="produkt", nav="MOB",
        title="Apple iPhone 14 Pro Max 128 GB Svart – Mobilisten",
        desc="Apple iPhone 14 Pro Max 128 GB, som ny. Klar til bruk og levert samme dag i Oslo."),
    "tilbehor.html": dict(body="src/tilbehor.html", view="tilbehor", nav="TIL",
        title="Tilbehør til mobil – Mobilisten",
        desc="Deksler, skjermglass, ladere, powerbanker og holdere til mobilen. Vi monterer skjermglasset for deg."),
    "reparasjon.html": dict(body="src/reparasjon.html", view="reparasjon", nav="REP",
        title="Bestill mobilreparasjon – Mobilisten",
        desc="Skjermbytte, batteribytte og feilretting på alle merker. Fast pris og oppgitt delekvalitet. Bestill time i Oslo, Strømmen eller Lørenskog."),
    "innbytte.html": dict(body="src/innbytte.html", view="innbytte", nav="INN",
        title="Bytt inn mobilen – Mobilisten",
        desc="Få en verdi for den gamle mobilen og trekk den fra prisen på den nye. Lever den i en av våre tre butikker."),
    "bedrift.html": dict(body="src/bedrift.html", view="bedrift", nav="BED",
        title="Mobiler til bedriften – Mobilisten",
        desc="Mobiler til bedrifter og offentlige virksomheter. Ferdig satt opp til de ansatte, med faktura."),
    "klar-til-bruk.html": dict(body="src/klar-til-bruk.html", view="klar", nav="",
        title="Klar til bruk – Mobilisten",
        desc="Hver mobil fra Mobilisten kommer ladet, oppdatert og med skjermglass montert. Inkludert i prisen."),
    "kundeservice.html": dict(body="src/kundeservice.html", view="kundeservice", nav="", ks="kundeservice",
        title="Kundeservice – Mobilisten",
        desc="Kontakt Mobilisten. Levering, angrerett og retur, reklamasjon, salgsvilkår og personvern."),
    "levering.html": dict(body="src/levering.html", view="levering", nav="", ks="levering",
        title="Levering – Mobilisten",
        desc="Levering samme dag i Oslo, henting i tre butikker eller sending med Posten og Bring."),
    "retur.html": dict(body="src/retur.html", view="retur", nav="", ks="retur",
        title="Angrerett og retur – Mobilisten",
        desc="Du har 14 dagers angrerett når du handler på nett hos Mobilisten. Slik gjør du det."),
    "reklamasjon.html": dict(body="src/reklamasjon.html", view="reklamasjon", nav="", ks="reklamasjon",
        title="Reklamasjon og garanti – Mobilisten",
        desc="Feil på mobilen eller tilbehøret? Slik reklamerer du hos Mobilisten."),
    "vilkar.html": dict(body="src/vilkar.html", view="vilkar", nav="", ks="vilkar",
        title="Salgsvilkår – Mobilisten",
        desc="Salgsvilkår for kjøp i nettbutikken til Mobilisten."),
    "personvern.html": dict(body="src/personvern.html", view="personvern", nav="", ks="personvern",
        title="Personvern og informasjonskapsler – Mobilisten",
        desc="Slik behandler Mobilisten personopplysninger og bruker informasjonskapsler."),
    "handlekurv.html": dict(body="src/handlekurv.html", view="handlekurv", nav="", basket="2",
        title="Handlekurv – Mobilisten", desc="Handlekurven din hos Mobilisten."),
    "kasse.html": dict(body="src/kasse.html", view="kasse", nav="", basket="2",
        title="Kasse – Mobilisten", desc="Fullfør bestillingen hos Mobilisten."),
}

# ---------------------------------------------------------------------------
# Phones from the cleaned list (content/produkter-rene.csv, made by content/rens_navn.py)
def slug(s):
    s = unicodedata.normalize("NFKD", s.replace("æ", "ae").replace("ø", "o").replace("å", "a").replace("+", " plus"))
    s = "".join(c for c in s if not unicodedata.combining(c)).lower()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")

def kr(n):
    return "{:,}".format(int(n)).replace(",", " ") + ",-"

COLOUR_GROUP = [("Svart", r"svart|black|obsidian|grafitt|koks|jetblack|shadow$|dark|onyx"), ("Hvit", r"hvit|white|krem|beige|fog|frost|glacier"),
                ("Blå", r"blå|blue|navy|marine"), ("Grønn", r"grønn|green|olive|mint|pistasie|lily"), ("Rosa", r"rosa|pink|hibiskus|burgundy|rød"),
                ("Grå og sølv", r"grå|gray|grey|sølv|silver|titanium|moonstone|silhouette"), ("Gull", r"gull|gold|desert|canyon|orange|yellow"),
                ("Lilla", r"lilla|fiolett|violet|lavendel")]
def colour_group(c):
    for name, pat in COLOUR_GROUP:
        if re.search(pat, c.lower()):
            return name
    return "Andre"

def series(brand, model):
    if brand == "Samsung":
        m = re.match(r"Galaxy (S|A|Z|XCover)", model)
        return {"S": "Galaxy S", "A": "Galaxy A", "Z": "Galaxy Z", "XCover": "Galaxy XCover"}[m.group(1)] if m else ""
    if brand == "Apple":
        m = re.match(r"iPhone (\d+)", model)
        return "iPhone " + m.group(1) if m else ""
    if brand == "Google":
        m = re.match(r"Pixel (\d+)", model)
        return "Pixel " + m.group(1) if m else ""
    if brand == "Motorola":
        return "Moto G" if model.startswith("Moto G") else ("Edge" if model.startswith("Edge") else model)
    if brand == "Doro":
        return model.split()[0]
    if brand == "Crosscall":
        return model.split("-")[0]
    return ""

PHONES = []          # one entry per model and condition (new, or used)
with open(root.parent / "content" / "produkter-rene.csv", encoding="utf-8") as f:
    groups = {}
    for r in csv.DictReader(f):
        # On the site: everything marked "ja", plus the newest models that are only listed as operator variants
        if not (r["keep"] == "ja" or r["reason"].startswith("Eneste oppføring")):
            continue
        used = r["condition"] != "ny"
        groups.setdefault((r["brand"], r["model"], used), []).append(r)
    for (brand, model, used), rows in groups.items():
        base = model.replace(" Enterprise Edition", "")
        img = "img/%s.jpg" % slug(base if brand in ("Apple", "Samsung", "Google", "Fairphone") else brand + " " + base)
        name = model if brand == "Fairphone" else brand + " " + model
        conds = sorted({("Som ny" if r["condition"] == "som ny" else "Grad " + r["grade"]) if used else "Ny" for r in rows})
        PHONES.append(dict(brand=brand, model=model, name=name, used=used, rows=rows, type=rows[0]["type"],
            img=img if (root / img).exists() else "", price=min(int(r["price_inc_vat"]) for r in rows),
            storage=sorted({int(r["storage_gb"]) for r in rows if r["storage_gb"]}), conds=conds,
            colours=sorted({r["colour"] for r in rows if r["colour"]}), series=series(brand, model)))

def gb(v):
    return "%d TB" % (v // 1024) if v >= 1024 else "%d GB" % v

def tile(p):
    st = [gb(v) for v in p["storage"]]
    meta = []
    if st:
        meta.append(st[0] if len(st) == 1 else "%s til %s" % (st[0], st[-1]))
    if len(p["colours"]) == 1:
        meta.append(p["colours"][0].lower() if p["colours"][0][0] in "SHBGRLK" and " " not in p["colours"][0] else p["colours"][0])
    elif p["colours"]:
        meta.append("%d farger" % len(p["colours"]))
    tags = "".join('<span class="tag tag-cobalt">%s</span>' % c for c in p["conds"] if c != "Ny") + '<span class="tag tag-ok">På lager</span>'
    many = len(p["rows"]) > 1 and len({r["price_inc_vat"] for r in p["rows"]}) > 1
    shot = '<img src="%s" alt="%s" width="1200" height="1200" loading="lazy">' % (p["img"], p["name"]) if p["img"] \
        else '<span class="shot-note">Bilde kommer</span>'
    attrs = 'data-merke="%s" data-tilstand="%s" data-pris="%d" data-lagring="%s" data-farge="%s" data-serie="%s"' % (
        "Nokia og HMD" if p["brand"] in ("Nokia", "HMD") else p["brand"], "|".join(p["conds"]), p["price"],
        "|".join(str(v) for v in p["storage"]), "|".join(sorted({colour_group(c) for c in p["colours"]})), p["series"])
    return ('<a class="tile" href="produkt.html" %s>\n          <div class="shot">%s</div>\n          <div class="tags">%s</div>'
            '<div class="tile-name">%s</div><div class="tile-meta small muted">%s</div><div class="price">%s%s</div>\n        </a>'
            % (attrs, shot, tags, p["name"], ", ".join(meta), "fra " if many else "", kr(p["price"])))

def fieldset(legend, name, values):
    if len(values) < 2:
        return ""
    boxes = "".join('\n          <label class="check"><input type="checkbox" name="%s" value="%s"> %s</label>' % (name, v, lab) for v, lab in values)
    return '<fieldset><legend>%s</legend>%s\n        </fieldset>\n        ' % (legend, boxes)

def filters(phones, which):
    out = ""
    for w in which:
        if w == "tilstand":
            vals = [c for c in ("Som ny", "Grad A", "Grad B") if any(c in p["conds"] for p in phones)]
            out += fieldset("Tilstand", "tilstand", [(v, v) for v in vals])
        elif w == "merke":
            seen = []
            for p in phones:
                b = "Nokia og HMD" if p["brand"] in ("Nokia", "HMD") else p["brand"]
                if b not in seen:
                    seen.append(b)
            out += fieldset("Merke", "merke", [(v, v) for v in sorted(seen)])
        elif w == "serie":
            seen = []
            for p in phones:
                if p["series"] and p["series"] not in seen:
                    seen.append(p["series"])
            out += fieldset("Modellserie", "serie", [(v, v) for v in sorted(seen)])
        elif w == "pris":
            bands = [("0-3000", "Under 3 000,-"), ("3000-6000", "3 000 til 6 000,-"), ("6000-10000", "6 000 til 10 000,-"), ("10000-999999", "Over 10 000,-")]
            def hit(b):
                lo, hi = (int(x) for x in b.split("-"))
                return any(lo <= p["price"] < hi for p in phones)
            out += fieldset("Pris", "pris", [b for b in bands if hit(b[0])])
        elif w == "lagring":
            vals = sorted({v for p in phones for v in p["storage"]})
            out += fieldset("Lagring", "lagring", [(str(v), gb(v)) for v in vals])
        elif w == "farge":
            have = {colour_group(c) for p in phones for c in p["colours"]}
            out += fieldset("Farge", "farge", [(n, n) for n, _ in COLOUR_GROUP + [("Andre", "")] if n in have])
    return out

def crumbs(*items):
    lis = "".join('<li><a href="%s">%s</a></li>' % (h, t) for h, t in items[:-1])
    return '<ol><li><a href="index.html">Forside</a></li>%s<li aria-current="page">%s</li></ol>' % (lis, items[-1])

LISTS = {}
def add_list(fname, view, nav, path, h1, lede, title, desc, phones, which, crumb, extra=""):
    PAGES[fname] = dict(body="src/liste.html", view=view, nav=nav, path=path, title=title, desc=desc, list=fname)
    LISTS[fname] = dict(H1=h1, LEDE=lede, CRUMBS=crumbs(*crumb), FILTERS=filters(phones, which),
                        TILES="\n        ".join(tile(p) for p in phones), EXTRA=extra)

new_phones = [p for p in PHONES if not p["used"]]
used_phones = sorted([p for p in PHONES if p["used"]], key=lambda p: p["price"])
BRANDS = [("apple", "Apple", ["Apple"], "iPhone uten binding. Hver mobil kommer ladet, oppdatert og med skjermglass montert."),
          ("samsung", "Samsung", ["Samsung"], "Samsung Galaxy uten binding, fra Galaxy A til Galaxy S og de brettbare Galaxy Z."),
          ("google", "Google", ["Google"], "Google Pixel uten binding."),
          ("motorola", "Motorola", ["Motorola"], "Motorola Moto G, Edge og Signature uten binding."),
          ("nokia", "Nokia og HMD", ["Nokia", "HMD"], "Enkle telefoner med knapper og lang batteritid."),
          ("doro", "Doro", ["Doro"], "Telefoner laget for seniorer, med store taster, høy lyd og trygghetsknapp."),
          ("crosscall", "Crosscall", ["Crosscall"], "Robuste mobiler som tåler vann, støv og fall."),
          ("fairphone", "Fairphone", ["Fairphone"], "Mobilen som er laget for å kunne repareres.")]
for key, label, brands, lede in BRANDS:
    ph = sorted([p for p in new_phones if p["brand"] in brands], key=lambda p: -p["price"])
    extra = ('<p class="small muted" style="margin-top:32px">Trenger du <a href="reparasjon.html">reparasjon av %s</a> eller <a href="tilbehor.html">tilbehør</a>? '
             'Se også <a href="brukt.html">brukte mobiler</a>.</p>' % label)
    add_list("mobiler-%s.html" % key, "m-" + key, "MOB", "/mobiler/%s/" % key, "%s-mobiler" % label if key != "apple" else "Apple iPhone", lede,
             "%s – Mobilisten" % ("Apple iPhone" if key == "apple" else label + "-mobiler"), lede + " Klar til bruk og levert samme dag i Oslo.",
             ph, ["serie", "pris", "lagring", "farge"], [("mobiler.html", "Mobiler"), label], extra)
TYPES = [("knappetelefoner", "Knappetelefoner", "knappetelefon", "Enkle telefoner med knapper. Ring og send meldinger, uten apper og med batteri som varer i dagevis."),
         ("seniortelefoner", "Seniortelefoner", "seniortelefon", "Telefoner laget for seniorer, med store taster, tydelig skjerm, høy lyd og trygghetsknapp."),
         ("robuste-mobiler", "Robuste mobiler", "robust mobil", "Mobiler som tåler vann, støv og fall. Til jobb ute, på byggeplassen og på tur.")]
for key, label, typ, lede in TYPES:
    ph = sorted([p for p in new_phones if p["type"] == typ], key=lambda p: p["price"])
    add_list("%s.html" % key, key, "MOB", "/mobiler/%s/" % key, label, lede, "%s – Mobilisten" % label, lede,
             ph, ["merke", "pris", "farge"], [("mobiler.html", "Mobiler"), label])
add_list("brukt.html", "brukt", "BRU", "/brukt/", "Brukt og som ny",
         'Brukte mobiler som er testet, nullstilt og gradert. Du ser tilstanden før du kjøper. <a href="gradering.html">Slik graderer vi</a>.',
         "Brukte mobiler og som ny – Mobilisten", "Brukte iPhone og Samsung Galaxy, testet, nullstilt og gradert. Klar til bruk og levert samme dag i Oslo.",
         used_phones, ["tilstand", "merke", "pris", "lagring", "farge"], ["Brukt og som ny"],
         '<p class="small muted" style="margin-top:32px"><span class="tbd" title="Garantitid og hvem som gir garantien må bekreftes av selskapet">Alle brukte mobiler selges med 2 års garanti.</span> '
         'I tillegg har du <a href="reklamasjon.html">reklamasjonsrett</a>. <a href="gradering.html">Les hva gradene betyr</a>.</p>')

# The full repair price list, straight from the content file. Empty cells are prices the shops have not given yet.
def price_table():
    out = []
    with open(root.parent / "content" / "reparasjon-modeller.csv", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            cells = "".join('<td>%s</td>' % (kr(r[c]) if r[c].strip() else '<span class="muted">Kommer</span>')
                            for c in ("skjermbytte_original", "skjermbytte_kompatibel", "batteribytte", "ladeport", "bakglass", "kamera"))
            out.append('<tr data-brand="%s"><th scope="row">%s</th>%s</tr>' % (r["brand"], r["model"], cells))
    return "\n            ".join(out)

PAGES.update({
    "butikker.html": dict(body="src/butikker.html", view="butikker", nav="BUT", path="/butikker/",
        title="Butikker – Mobilisten", desc="Mobilisten har tre butikker: Gunerius i Oslo sentrum, Strømmen Storsenter og Metro Senter i Lørenskog. Adresser og åpningstider."),
    "gradering.html": dict(body="src/gradering.html", view="gradering", nav="BRU", path="/brukt/gradering/",
        title="Slik graderer vi brukte mobiler – Mobilisten", desc="Hva Som ny, grad A og grad B betyr hos Mobilisten, hvordan vi tester mobilene og hvilken garanti du får."),
    "tilbehor-produkt.html": dict(body="src/tilbehor-produkt.html", view="tilbehor-produkt", nav="TIL", path="/tilbehor/deksler/dbramante1928-oslo-iphone-14-pro-max/",
        title="dbramante1928 Oslo deksel til iPhone 14 Pro Max Svart – Mobilisten", desc="dbramante1928 Oslo deksel til iPhone 14 Pro Max, svart. Hent i butikk eller få det levert."),
    "reparasjon-priser.html": dict(body="src/reparasjon-priser.html", view="rep-priser", nav="REP", path="/reparasjon/priser/",
        title="Priser på mobilreparasjon – Mobilisten", desc="Faste priser på skjermbytte, batteribytte og andre reparasjoner av iPhone og Samsung Galaxy."),
    "reparasjon-iphone-14-pro.html": dict(body="src/reparasjon-modell.html", view="rep-modell", nav="REP", path="/reparasjon/iphone-14-pro/",
        title="Reparasjon av iPhone 14 Pro – Mobilisten", desc="Skjermbytte, batteribytte og andre reparasjoner av iPhone 14 Pro. Fast pris og oppgitt delekvalitet."),
    "reparasjon-garanti.html": dict(body="src/reparasjon-garanti.html", view="rep-garanti", nav="REP", path="/reparasjon/garanti/",
        title="Reparasjonsgaranti – Mobilisten", desc="Skriftlig garanti på reparasjoner hos Mobilisten. Hva den dekker og hvordan du bruker den."),
    "om-oss.html": dict(body="src/om-oss.html", view="om-oss", nav="", path="/om-oss/",
        title="Om Mobilisten", desc="Mobilisten er Norges mobilspesialist: salg, reparasjon og innbytte av mobiler på nett og i tre butikker. Drives av Dataspesialisten AS."),
    "sok.html": dict(body="src/sok.html", view="sok", nav="", path="/sok/",
        title="Søk – Mobilisten", desc="Søk etter mobiler, reparasjoner og hjelp hos Mobilisten."),
    "takk.html": dict(body="src/takk.html", view="takk", nav="", path="/kasse/takk/",
        title="Takk for bestillingen – Mobilisten", desc="Bestillingen din er mottatt."),
    "404.html": dict(body="src/404.html", view="ikke-funnet", nav="", path="/404/",
        title="Fant ikke siden – Mobilisten", desc="Siden finnes ikke. Søk eller gå videre til mobiler, reparasjon eller innbytte."),
    "betaling.html": dict(body="src/betaling.html", view="betaling", nav="", ks="betaling", path="/kundeservice/betaling/",
        title="Betaling – Mobilisten", desc="Betalingsmåter hos Mobilisten."),
    "sporsmal.html": dict(body="src/sporsmal.html", view="sporsmal", nav="", ks="sporsmal", path="/kundeservice/sporsmal/",
        title="Ofte stilte spørsmål – Mobilisten", desc="Korte svar om levering, klar til bruk, brukte mobiler, reparasjon, innbytte og retur."),
    "informasjonskapsler.html": dict(body="src/informasjonskapsler.html", view="informasjonskapsler", nav="", ks="informasjonskapsler", path="/kundeservice/informasjonskapsler/",
        title="Informasjonskapsler – Mobilisten", desc="Hvilke informasjonskapsler Mobilisten bruker, og hvordan du endrer samtykket ditt."),
})
PATHS = {"index.html": "/", "mobiler.html": "/mobiler/", "produkt.html": "/brukt/apple/iphone-14-pro-max/", "tilbehor.html": "/tilbehor/",
         "reparasjon.html": "/reparasjon/", "innbytte.html": "/innbytte/", "bedrift.html": "/bedrift/", "klar-til-bruk.html": "/klar-til-bruk/",
         "kundeservice.html": "/kundeservice/kontakt/", "levering.html": "/kundeservice/levering/", "retur.html": "/kundeservice/retur/",
         "reklamasjon.html": "/kundeservice/reklamasjon/", "vilkar.html": "/kundeservice/vilkar/", "personvern.html": "/kundeservice/personvern/",
         "handlekurv.html": "/handlekurv/", "kasse.html": "/kasse/", "butikk.html": "/butikker/gunerius/",
         "butikk-strommen.html": "/butikker/strommen/", "butikk-metro.html": "/butikker/metro/"}

for name, s in SHOPS.items():
    PAGES[name] = dict(body="src/butikk.html", view=s["view"], nav="BUT", shop=name, title=s["title"], desc=s["desc"])

VIEWS = {name: p["view"] for name, p in PAGES.items()}
for name, pth in PATHS.items():
    PAGES[name].setdefault("path", pth)
NAVKEYS = ["MOB", "BRU", "TIL", "REP", "INN", "BUT", "BED"]
KS = [("kundeservice", "kundeservice.html", "Kontakt oss"), ("levering", "levering.html", "Levering"),
      ("retur", "retur.html", "Angrerett og retur"), ("reklamasjon", "reklamasjon.html", "Reklamasjon og garanti"),
      ("betaling", "betaling.html", "Betaling"), ("sporsmal", "sporsmal.html", "Ofte stilte spørsmål"),
      ("vilkar", "vilkar.html", "Salgsvilkår"), ("personvern", "personvern.html", "Personvern"),
      ("informasjonskapsler", "informasjonskapsler.html", "Informasjonskapsler")]

def ks_nav(page):
    cur = page.get("ks")
    items = "".join('<li><a href="%s"%s>%s</a></li>' % (href, ' aria-current="page"' if key == cur else "", label)
                    for key, href, label in KS)
    return '<nav class="ks-nav" aria-label="Kundeservice"><ul>%s</ul></nav>' % items

def fill(html, page, uid):
    for key in NAVKEYS:
        html = html.replace("{{NAV_%s}}" % key, ' aria-current="page"' if page["nav"] == key else "")
    html = html.replace("{{ID}}", uid).replace("{{BASKET}}", page.get("basket", "0")).replace("{{KSNAV}}", ks_nav(page))
    if "shop" in page:
        s = SHOPS[page["shop"]]
        for k, v in s.items():
            html = html.replace("{{%s}}" % k, v)
        html = html.replace("{{OTHERS}}", other_shops(page["shop"]))
    if "list" in page:
        for k, v in LISTS[page["list"]].items():
            html = html.replace("{{%s}}" % k, v)
    if "{{PRISTABELL}}" in html:
        html = html.replace("{{PRISTABELL}}", price_table())
    return html

def body(page, uid=""):
    return fill(read("src/_header.html") + read(page["body"]) + read("src/_footer.html") + read("src/_cookie.html"), page, uid)

# Repair models for the pickers, straight from the content file
models = {}
with open(root.parent / "content" / "reparasjon-modeller.csv", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        models.setdefault(row["brand"], []).append(row["model"])
MODELS_JS = "// Made by build.py from content/reparasjon-modeller.csv. Do not edit by hand.\nwindow.MOBILISTEN_MODELLER = %s;\n" % json.dumps(models, ensure_ascii=False)
(root / "js" / "modeller.js").write_text(MODELS_JS, encoding="utf-8")

# ---------------------------------------------------------------------------
# Hidden data for Google and the price comparison sites (schema.org, JSON-LD).
# Rule from growth/krav-til-siden.md: price, stock and condition here must equal what the page shows.
# Left out on purpose until the company has confirmed them: gtin (EAN), delivery rates, return fees.
BASE = "https://mobilisten.no"
ORG = {"@type": "Organization", "@id": BASE + "/#organisasjon", "name": "Mobilisten", "legalName": "Dataspesialisten AS",
       "url": BASE + "/", "telephone": "+4722227650", "vatID": "NO977298725MVA",
       "address": {"@type": "PostalAddress", "streetAddress": "Bentsebrugata 11", "postalCode": "0476", "addressLocality": "Oslo", "addressCountry": "NO"},
       "hasMerchantReturnPolicy": {"@type": "MerchantReturnPolicy", "applicableCountry": "NO",
           "returnPolicyCategory": "https://schema.org/MerchantReturnFiniteReturnWindow", "merchantReturnDays": 14,
           "returnMethod": ["https://schema.org/ReturnByMail", "https://schema.org/ReturnInStore"],
           "merchantReturnLink": BASE + "/kundeservice/retur/"}}
RETURN_REF = {"@type": "MerchantReturnPolicy", "applicableCountry": "NO", "returnPolicyCategory": "https://schema.org/MerchantReturnFiniteReturnWindow",
              "merchantReturnDays": 14, "merchantReturnLink": BASE + "/kundeservice/retur/"}

def offer(price, url, condition, stock=True):
    return {"@type": "Offer", "url": url, "price": "%d.00" % price, "priceCurrency": "NOK",
            "availability": "https://schema.org/InStock" if stock else "https://schema.org/OutOfStock",
            "itemCondition": "https://schema.org/" + condition, "seller": {"@id": ORG["@id"]}, "hasMerchantReturnPolicy": RETURN_REF}

PRODUCT_LD = {
    # The variant the page opens on. One address per colour and storage comes with the shop system.
    "produkt.html": {"@type": "Product", "name": "Apple iPhone 14 Pro Max 128 GB Svart (Som ny)",
        "description": "Apple iPhone 14 Pro Max med 128 GB lagring, svart. Som ny, testet og nullstilt. Kommer klar til bruk: ladet, oppdatert og med skjermglass montert.",
        "image": [BASE + "/img/iphone-14-pro-max-svart.jpg"], "brand": {"@type": "Brand", "name": "Apple"}, "sku": "7073358038226",
        "color": "Svart", "category": "Mobiltelefoner", "inProductGroupWithID": "apple-iphone-14-pro-max-brukt",
        "offers": offer(10500, BASE + "/brukt/apple/iphone-14-pro-max/?lagring=128&farge=svart&tilstand=som-ny", "UsedCondition")},
    "tilbehor-produkt.html": {"@type": "Product", "name": "dbramante1928 Oslo deksel til iPhone 14 Pro Max Svart",
        "description": "Deksel fra dbramante1928 til iPhone 14 Pro Max, svart.",
        "image": [BASE + "/img/deksel-dbramante-oslo-iphone-14-pro-max.jpg"], "brand": {"@type": "Brand", "name": "dbramante1928"},
        "color": "Svart", "category": "Mobildeksler",
        "offers": offer(176, BASE + "/tilbehor/deksler/dbramante1928-oslo-iphone-14-pro-max/", "NewCondition")},
}

def strip(h):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", h)).strip()

def hidden_data(name, page, html):
    graph = []
    m = re.search(r'<nav class="crumbs".*?</ol>', html, re.S)
    if m:
        items = []
        for href, text, cur in re.findall(r'<li(?: aria-current="page")?>\s*(?:<a href="([^"#]*)[^"]*">)?([^<]+)(</a>)?', m.group(0)):
            target = PAGES.get(href, page)["path"] if href else page["path"]
            items.append({"@type": "ListItem", "position": len(items) + 1, "name": text.strip(), "item": BASE + target})
        graph.append({"@type": "BreadcrumbList", "itemListElement": items})
    if name == "index.html":
        graph.append(ORG)
        graph.append({"@type": "WebSite", "url": BASE + "/", "name": "Mobilisten", "inLanguage": "nb",
                      "potentialAction": {"@type": "SearchAction", "target": BASE + "/sok/?q={q}", "query-input": "required name=q"}})
    if "shop" in page:
        s = SHOPS[page["shop"]]
        street, rest = s["ADDR"].split(", ")
        hours = lambda days, span: {"@type": "OpeningHoursSpecification", "dayOfWeek": days,
                                    "opens": span.split(" til ")[0] + ":00", "closes": span.split(" til ")[1] + ":00"}
        graph.append({"@type": "MobilePhoneStore", "@id": BASE + page["path"] + "#butikk", "name": "Mobilisten " + s["SHORT"],
            "url": BASE + page["path"], "telephone": s["TELRAW"], "parentOrganization": {"@id": ORG["@id"]},
            "address": {"@type": "PostalAddress", "streetAddress": street, "postalCode": rest[:4], "addressLocality": rest[5:], "addressCountry": "NO"},
            "openingHoursSpecification": [hours(["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], s["WEEK"]), hours(["Saturday"], s["SAT"])]})
    if name in PRODUCT_LD:
        graph.append(PRODUCT_LD[name])
    if name == "sporsmal.html":
        qa = re.findall(r"<summary>(.*?)</summary>\s*<p>(.*?)</p>", html, re.S)
        graph.append({"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": strip(q),
                      "acceptedAnswer": {"@type": "Answer", "text": strip(a)}} for q, a in qa]})
    if not graph:
        return ""
    return '<script type="application/ld+json">\n%s\n</script>\n' % json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=1)

# Search index for the search page: phones, accessories, repair models and pages
index = []
for p in PHONES:
    index.append({"t": p["name"], "s": ("Brukt mobil" if p["used"] else "Mobil") + (", " + ", ".join(gb(v) for v in p["storage"]) if p["storage"] else ""),
                  "p": ("fra " if len(p["rows"]) > 1 else "") + kr(p["price"]), "u": "produkt.html", "k": "Mobiler", "i": p["img"]})
for nm, meta, price in re.findall(r'<div class="tile-name">(.*?)</div><div class="tile-meta small muted">(.*?)</div><div class="price">(.*?)</div>', read("src/tilbehor.html")):
    index.append({"t": nm, "s": meta, "p": price, "u": "tilbehor.html", "k": "Tilbehør", "i": ""})
for brand, names in models.items():
    for nm in names:
        index.append({"t": "Reparasjon av " + nm, "s": "Skjermbytte, batteribytte og feilretting", "p": "",
                      "u": "reparasjon-iphone-14-pro.html" if nm == "iPhone 14 Pro" else "reparasjon.html", "k": "Reparasjon", "i": ""})
for name, page in PAGES.items():
    if name in ("sok.html", "404.html", "takk.html", "handlekurv.html", "kasse.html", "produkt.html", "tilbehor-produkt.html", "reparasjon-iphone-14-pro.html"):
        continue
    index.append({"t": page["title"].replace(" – Mobilisten", ""), "s": page["desc"], "p": "", "u": name, "k": "Sider", "i": ""})
SOK_JS = "// Made by build.py. Do not edit by hand.\nwindow.MOBILISTEN_SOK = %s;\n" % json.dumps(index, ensure_ascii=False)
(root / "js" / "sok.js").write_text(SOK_JS, encoding="utf-8")

SCRIPTS = '<script src="js/lenis.min.js"></script>\n<script src="js/modeller.js"></script>\n<script src="js/sok.js"></script>\n<script src="js/site.js"></script>\n'
for name, page in PAGES.items():
    b = body(page)
    html = HEAD.format(title=page["title"], desc=page["desc"], ld=hidden_data(name, page, b), share=SHARE,
                       css='<link rel="stylesheet" href="css/mobilisten.css">')
    html += b + SCRIPTS + '</body>\n</html>\n'
    (root / name).write_text(html, encoding="utf-8")

# One-file preview: every page as a view, switched by the #name in the address
def as_view(page, uid):
    h = body(page, uid)
    h = re.sub(r'href="index\.html#([a-z-]+)"', r'href="#forside" data-jump="\1"', h)
    for name, view in VIEWS.items():
        h = h.replace('href="%s"' % name, 'href="#%s"' % view).replace('data-go="%s"' % name, 'data-go="#%s"' % view)
    if page["view"] == "forside":
        h = re.sub(r'href="#(reparer|butikker|klar-til-bruk)"', r'href="#forside" data-jump="\1"', h)
    h = h.replace('id="innhold"', 'id="innhold-%s"' % page["view"]).replace('href="#innhold"', 'href="#innhold-%s"' % page["view"])
    h = h.replace('id="meny"', 'id="meny-%s"' % page["view"]).replace('aria-controls="meny"', 'aria-controls="meny-%s"' % page["view"])
    return '<div data-view="%s"%s>\n%s</div>\n' % (page["view"], "" if page["view"] == "forside" else " hidden", h)

SWITCH = """<script>
(function () {
  var jump = null, prev = null;
  function show() {
    var v = location.hash.slice(1);
    var t = jump && document.getElementById(jump);
    if (!document.querySelector('[data-view="' + v + '"]')) {
      var el = v && document.getElementById(v);
      var holder = el && el.closest('[data-view]');
      v = holder ? holder.getAttribute('data-view') : 'forside';
      if (holder) t = el;
    }
    document.querySelectorAll('[data-view]').forEach(function (el) { el.hidden = el.getAttribute('data-view') !== v; });
    jump = null;
    window.dispatchEvent(new Event('resize'));
    if (window.mobilistenTop) window.mobilistenTop(t, v === prev); else if (t) t.scrollIntoView(); else window.scrollTo(0, 0);
    prev = v;
  }
  document.addEventListener('click', function (e) {
    var a = e.target.closest('a[href^="#"]');
    if (!a) return;
    jump = a.getAttribute('data-jump');
    if (a.getAttribute('href') === (location.hash || '#forside')) { e.preventDefault(); show(); }
  });
  window.addEventListener('hashchange', show);
  show();
})();
</script>
"""

p = PAGES["index.html"]
html = HEAD.format(title="Mobilisten: nettsiden (design)", desc=p["desc"], ld="", share=SHARE,
                   css="<style>\n" + read("css/mobilisten.css") + "</style>")
html += "".join(as_view(pg, "-" + pg["view"]) for pg in PAGES.values())
html += "<script>\n" + read("js/lenis.min.js") + "\n</script>\n<script>\n" + MODELS_JS + SOK_JS + "</script>\n"
html += "<script>\nwindow.MOBILISTEN_VIEWS = %s;\n</script>\n" % json.dumps(VIEWS)
html += "<script>\n" + read("js/site.js") + "</script>\n" + SWITCH + "</body>\n</html>\n"
(root / "preview.html").write_text(html, encoding="utf-8")
print("built", len(PAGES), "pages, js/modeller.js and preview.html")
