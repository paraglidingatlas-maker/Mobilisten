#!/usr/bin/env python3
"""Builds the Mobilisten design pages from site/src/.

Run:  python3 site/build.py
Makes index.html, produkt.html (linked pages) and preview.html
(both pages in one file, for viewing the design anywhere).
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
    "produkt.html": dict(body="src/produkt.html", view="produkt", nav=' aria-current="page"',
        title="Apple iPhone 14 Pro 128 GB Svart – Mobilisten",
        desc="Apple iPhone 14 Pro 128 GB, som ny. Klar til bruk og levert samme dag i Oslo."),
}

def chrome(part, page, uid):
    return (read(part).replace("{{NAV_MOBILER}}", page["nav"])
            .replace("{{ID}}", uid).replace("{{BASKET}}", "0"))

def body(page, uid=""):
    return chrome("src/_header.html", page, uid) + read(page["body"]) + chrome("src/_footer.html", page, uid)

for name, page in PAGES.items():
    html = HEAD.format(title=page["title"], desc=page["desc"],
                       css='<link rel="stylesheet" href="css/mobilisten.css">')
    html += body(page) + '<script src="js/site.js"></script>\n</body>\n</html>\n'
    (root / name).write_text(html, encoding="utf-8")

# One-file preview: both pages, switched by #forside / #produkt
def as_view(page, uid):
    h = body(page, uid)
    h = re.sub(r'href="index\.html#([a-z-]+)"', r'href="#forside" data-jump="\1"', h)
    h = h.replace('href="index.html"', 'href="#forside"').replace('href="produkt.html"', 'href="#produkt"')
    if page["view"] == "forside":
        h = re.sub(r'href="#(reparasjon|innbytte|butikker|bedrift|klar-til-bruk)"', r'href="#forside" data-jump="\1"', h)
    h = h.replace('href="#"', 'href="#' + page["view"] + '"')
    h = h.replace('id="innhold"', 'id="innhold-%s"' % page["view"]).replace('href="#innhold"', 'href="#innhold-%s"' % page["view"])
    h = h.replace('id="meny"', 'id="meny-%s"' % page["view"]).replace('aria-controls="meny"', 'aria-controls="meny-%s"' % page["view"])
    return '<div data-view="%s"%s>\n%s</div>\n' % (page["view"], "" if page["view"] == "forside" else " hidden", h)

SWITCH = """<script>
(function () {
  var jump = null;
  function show() {
    var v = location.hash === '#produkt' ? 'produkt' : 'forside';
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
html += as_view(PAGES["index.html"], "-f") + as_view(PAGES["produkt.html"], "-p")
html += "<script>\n" + read("js/site.js") + "</script>\n" + SWITCH + "</body>\n</html>\n"
(root / "preview.html").write_text(html, encoding="utf-8")
print("built", ", ".join(list(PAGES) + ["preview.html"]))
