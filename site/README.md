# site/

Design for mobilisten.no, by Agent 2 (Byggeren). Phase 1: page templates, for approval.

- `index.html`: front page
- `mobiler.html`: category page with filters and sorting
- `produkt.html`: product page (example: Apple iPhone 14 Pro)
- `reparasjon.html`: repair booking in five steps
- `butikk.html`: shop page (example: Gunerius)
- `preview.html`: all pages in one file, for viewing anywhere
- `css/mobilisten.css`: the design system (colours, type, components)
- `js/site.js`: menu, option buttons, repair picker
- `src/` and `build.py`: the page parts. Edit files in `src/`, then run `python3 site/build.py`.

## What is real and what is not

- Shop addresses, hours, phone numbers, company details: real, from the current sites.
- Product names, prices and stock: examples taken from webshop.dataspesialisten.no on 30 Nov 2026.
- Anything with a dotted underline is not confirmed yet: repair prices, part quality, warranty on used phones, grading texts, delivery prices and cut-off time, home collection for trade-in.
- Grey phone shapes are photo slots. Put an `<img>` inside a `.shot` box and the grey shape disappears. Photos go in `site/img/`.

## Design rules

- Colours: cobalt #2438F5 (actions only), ink #0B1020, ivory #F6F3EC, sand #ECE8DF.
- Type: Sora 400 and 600.
- Built phone-first. Works from 360 px wide.
- This is static HTML to settle the look. It moves into the shop system once that is chosen.
