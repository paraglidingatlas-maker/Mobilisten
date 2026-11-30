# site/

Design for mobilisten.no, by Agent 2 (Byggeren). Phase 1: page templates, for approval.

## Pages

- `index.html`: front page, with the pinned row of phones
- `mobiler.html`: category page with filters and sorting
- `produkt.html`: product page (example: Apple iPhone 14 Pro Max)
- `tilbehor.html`: accessories with filters
- `reparasjon.html`: repair booking in five steps
- `innbytte.html`: trade-in
- `bedrift.html`: business page with enquiry form
- `klar-til-bruk.html`: the promise explained
- `butikk.html`, `butikk-strommen.html`, `butikk-metro.html`: the three shops, from one template
- `kundeservice.html` (contact), `levering.html`, `retur.html`, `reklamasjon.html`, `vilkar.html`, `personvern.html`: help pages with draft legal texts
- `handlekurv.html`, `kasse.html`: basket and checkout
- `preview.html`: all pages in one file, for viewing anywhere

## Files

- `css/mobilisten.css`: the design system (colours, type, components, motion)
- `js/site.js`: menu, pickers, filters, smooth scrolling, reveals, pinned gallery
- `js/lenis.min.js`: Lenis 1.3.29 (smooth scrolling, MIT licence), hosted with the site
- `js/modeller.js`: repair models, made by `build.py` from `content/reparasjon-modeller.csv`
- `src/` and `build.py`: the page parts. Edit files in `src/`, then run `python3 site/build.py`.

## What is real and what is not

- Shop addresses, hours, phone numbers, company details: real, from the current sites.
- Product names, prices, stock and photos: real, taken from webshop.dataspesialisten.no on 30 Nov 2026.
- Anything with a dotted underline is not confirmed yet: repair prices, part quality, warranty on used phones, grading texts, trade-in values, delivery prices and cut-off time, home collection, the customer service e-mail address, Vipps.
- The legal texts are drafts written to Norwegian consumer law. The company must read and approve them before launch.
- Forms send nothing. They show a note saying so.

## Scroll and motion

- Smooth scrolling with Lenis (lerp 0.085). Links to a place on the same page glide there in 1.6 seconds, stopping below the header. Lenis pauses while the phone menu is open.
- Reveal on scroll, once per element, with IntersectionObserver: text fades in and rises 36 px, headings wipe in from below, photos un-crop from the top while easing from 114% to 100%. Neighbours are staggered by 0.08 s. One easing for everything: cubic-bezier(.16, 1, .3, 1).
- One pinned gallery: "På lager nå" on the front page. On screens 768 px and wider with a mouse or trackpad the section sticks and scrolling moves the phones sideways, with a counter and a progress line. On touch screens it is a swipe row with scroll-snap.
- With "reduce motion" switched on: no Lenis, no reveals, no pinning.
- Checked 30 Nov 2026: no sideways overflow on any page at 1440, 1280 and 390 px.

## Design rules

- Colours: cobalt #2438F5 (actions only), ink #0B1020, ivory #F6F3EC, sand #ECE8DF.
- Type: Sora 400 and 600.
- Built phone-first. Works from 360 px wide.
- This is static HTML to settle the look. It moves into the shop system once that is chosen.
