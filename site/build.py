#!/usr/bin/env python3
"""Builds the Mobilisten design pages from site/src/.

Run:  python3 site/build.py
Makes one linked page per entry in PAGES, js/modeller.js (the repair model
list from content/reparasjon-modeller.csv) and preview.html (all pages in
one file, for viewing the design anywhere).
"""
import csv, json, pathlib, re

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
<script>document.documentElement.className += ' js';</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Sora:wght@400;600&display=swap">
{css}
</head>
<body>
"""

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
for name, s in SHOPS.items():
    PAGES[name] = dict(body="src/butikk.html", view=s["view"], nav="BUT", shop=name, title=s["title"], desc=s["desc"])

VIEWS = {name: p["view"] for name, p in PAGES.items()}
NAVKEYS = ["MOB", "TIL", "REP", "INN", "BUT", "BED"]
KS = [("kundeservice", "kundeservice.html", "Kontakt oss"), ("levering", "levering.html", "Levering"),
      ("retur", "retur.html", "Angrerett og retur"), ("reklamasjon", "reklamasjon.html", "Reklamasjon og garanti"),
      ("vilkar", "vilkar.html", "Salgsvilkår"), ("personvern", "personvern.html", "Personvern og informasjonskapsler")]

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
    return html

def body(page, uid=""):
    return fill(read("src/_header.html") + read(page["body"]) + read("src/_footer.html"), page, uid)

# Repair models for the pickers, straight from the content file
models = {}
with open(root.parent / "content" / "reparasjon-modeller.csv", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        models.setdefault(row["brand"], []).append(row["model"])
MODELS_JS = "// Made by build.py from content/reparasjon-modeller.csv. Do not edit by hand.\nwindow.MOBILISTEN_MODELLER = %s;\n" % json.dumps(models, ensure_ascii=False)
(root / "js" / "modeller.js").write_text(MODELS_JS, encoding="utf-8")

SCRIPTS = '<script src="js/lenis.min.js"></script>\n<script src="js/modeller.js"></script>\n<script src="js/site.js"></script>\n'
for name, page in PAGES.items():
    html = HEAD.format(title=page["title"], desc=page["desc"],
                       css='<link rel="stylesheet" href="css/mobilisten.css">')
    html += body(page) + SCRIPTS + '</body>\n</html>\n'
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
html = HEAD.format(title="Mobilisten: forside og produktside (design)", desc=p["desc"],
                   css="<style>\n" + read("css/mobilisten.css") + "</style>")
html += "".join(as_view(pg, "-" + pg["view"]) for pg in PAGES.values())
html += "<script>\n" + read("js/lenis.min.js") + "\n</script>\n<script>\n" + MODELS_JS + "</script>\n"
html += "<script>\n" + read("js/site.js") + "</script>\n" + SWITCH + "</body>\n</html>\n"
(root / "preview.html").write_text(html, encoding="utf-8")
print("built", len(PAGES), "pages, js/modeller.js and preview.html")
