#!/usr/bin/env python3
"""Builds the Mobilisten design pages from site/src/.

Run:  python3 site/build.py
Makes the linked pages (index, mobiler, produkt, reparasjon, butikk)
and preview.html (all pages in one file, for viewing the design anywhere).
"""
import pathlib, re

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
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Sora:wght@400;600&display=swap">
{css}
</head>
<body>
"""

PAGES = {
    "index.html": dict(body="src/forside.html", view="forside", nav="",
        title="Mobilisten – Norges mobilspesialist",
        desc="Mobiler som kommer klar til bruk: ladet, oppdatert og med skjermglass montert. Levering samme dag i Oslo. Salg, reparasjon og innbytte."),
    "mobiler.html": dict(body="src/mobiler.html", view="mobiler", nav="mob",
        title="Mobiler – Mobilisten",
        desc="Nye og brukte mobiler uten binding. Klar til bruk og levert samme dag i Oslo."),
    "produkt.html": dict(body="src/produkt.html", view="produkt", nav="mob",
        title="Apple iPhone 14 Pro Max 128 GB Svart – Mobilisten",
        desc="Apple iPhone 14 Pro Max 128 GB, som ny. Klar til bruk og levert samme dag i Oslo."),
    "reparasjon.html": dict(body="src/reparasjon.html", view="reparasjon", nav="rep",
        title="Bestill mobilreparasjon – Mobilisten",
        desc="Skjermbytte, batteribytte og feilretting på alle merker. Fast pris og oppgitt delekvalitet. Bestill time i Oslo, Strømmen eller Lørenskog."),
    "butikk.html": dict(body="src/butikk.html", view="butikk", nav="but",
        title="Mobilisten Gunerius, Oslo sentrum",
        desc="Mobilisten i Gunerius Shoppingsenter, Storgata 32. Salg, henting, reparasjon og innbytte av mobiler."),
}
VIEWS = {name: p["view"] for name, p in PAGES.items()}

def chrome(part, page, uid):
    cur = ' aria-current="page"'
    return (read(part).replace("{{NAV_MOBILER}}", cur if page["nav"] == "mob" else "")
            .replace("{{NAV_REP}}", cur if page["nav"] == "rep" else "")
            .replace("{{NAV_BUT}}", cur if page["nav"] == "but" else "")
            .replace("{{ID}}", uid).replace("{{BASKET}}", "0"))

def body(page, uid=""):
    return chrome("src/_header.html", page, uid) + read(page["body"]) + chrome("src/_footer.html", page, uid)

for name, page in PAGES.items():
    html = HEAD.format(title=page["title"], desc=page["desc"],
                       css='<link rel="stylesheet" href="css/mobilisten.css">')
    html += body(page) + '<script src="js/site.js"></script>\n</body>\n</html>\n'
    (root / name).write_text(html, encoding="utf-8")

# One-file preview: both pages, switched by the #name in the address
def as_view(page, uid):
    h = body(page, uid)
    h = re.sub(r'href="index\.html#([a-z-]+)"', r'href="#forside" data-jump="\1"', h)
    for name, view in VIEWS.items():
        h = h.replace('href="%s"' % name, 'href="#%s"' % view).replace('data-go="%s"' % name, 'data-go="#%s"' % view)
    if page["view"] == "forside":
        h = re.sub(r'href="#(reparer|innbytte|butikker|bedrift|klar-til-bruk)"', r'href="#forside" data-jump="\1"', h)
    h = h.replace('href="#"', 'href="#' + page["view"] + '"')
    h = h.replace('id="innhold"', 'id="innhold-%s"' % page["view"]).replace('href="#innhold"', 'href="#innhold-%s"' % page["view"])
    h = h.replace('id="meny"', 'id="meny-%s"' % page["view"]).replace('aria-controls="meny"', 'aria-controls="meny-%s"' % page["view"])
    h = re.sub(r'\b(id|for)="(sorter|r-[a-z]+|merke|modell|feil)"', r'\1="\2"', h)
    return '<div data-view="%s"%s>\n%s</div>\n' % (page["view"], "" if page["view"] == "forside" else " hidden", h)

SWITCH = """<script>
(function () {
  var jump = null;
  function show() {
    var v = location.hash.slice(1);
    if (!document.querySelector('[data-view="' + v + '"]')) v = 'forside';
    document.querySelectorAll('[data-view]').forEach(function (el) { el.hidden = el.getAttribute('data-view') !== v; });
    var t = jump && document.getElementById(jump);
    jump = null;
    if (t) t.scrollIntoView(); else window.scrollTo(0, 0);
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
html += "<script>\n" + read("js/site.js") + "</script>\n" + SWITCH + "</body>\n</html>\n"
(root / "preview.html").write_text(html, encoding="utf-8")
print("built", ", ".join(list(PAGES) + ["preview.html"]))
