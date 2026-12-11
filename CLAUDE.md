# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

Marketing materials for XTRAONE, Ran Ezra Yitzhak's one-on-one football coaching for children aged 6–14. The coaching is positioned on self-confidence, mental tools and emotional regulation, not football skill. Everything the customer sees is **Hebrew, RTL** (`<html lang="he" dir="rtl">`). The pages are sent to parents on WhatsApp after a phone call with Ran.

This is not a git repo, and there are no tests or linters. Small Python scripts generate static HTML, and headless Edge renders the HTML to PNG.

`COPY.md` is the single source of truth for all wording: prices, tiers, FAQ and claims. Items marked ⚠️ in it still need Ran's confirmation. Never invent testimonials: the quotes in the pages are clearly marked placeholders.

## Commands

Run everything from the project root, with `PYTHONUTF8=1` and `py`:

```bash
PYTHONUTF8=1 py brand/build_brand.py        # brand/b1..b5-*.html from build_brand.py + themes.py
PYTHONUTF8=1 py logos/build_logos.py        # logo concepts: logos/svg/*.svg + logos/index.html
PYTHONUTF8=1 py logos/build_one.py          # chosen kit "The One": logos/one/{svg,apps,index.html}
bash logos/render_one.sh                    # logos/one/apps/*.html -> exports/one + logos/one/png
PYTHONUTF8=1 py instagram/build_ig.py       # instagram/html/*.html, captions.md, index.html
bash instagram/render_ig.sh                 # -> exports/instagram + instagram/img
bash render.sh <html path> <png name> <css-w> <css-h>   # any page -> exports/<png> at 2x
```

`render.sh` works around a quirk of Edge on this machine: Edge headless returns before the file is written, and it fails silently when called from Python. The script kills `msedge.exe`, deletes the old PNG and polls until the new one exists. Always render through it, from bash. Because it kills `msedge.exe`, a render also closes the user's open Edge windows.

## Architecture

- **`brand/`**: five interactive brand/landing pages ("directions"), all generated from one template.
  - `build_brand.py` holds the shared content (pillars, session flow, steps, tiers, quiz, FAQ), the page skeleton in `sections()`, `BASE_CSS` and the shared `JS`.
  - `themes.py` holds the `THEMES` list. Each theme is a dict with `slug`, `fonts` URL, `hero` HTML and `css`. Optional keys are `after_hero`, `tier_extra`, `js` and `*_title` overrides. `%WA%` in hero HTML is replaced with the WhatsApp link.
  - Theme CSS targets the shared markup: `.tier > .n(b,span) / .body / .cost`, `.flow li .seg`, `.steps li.done/.next .tag`, `button.sign`, `.greet`. Change the markup and every theme breaks.
- **Shared JS state** is `S = {name, plan, signs}`. Every `[data-wa]` link is rebuilt from it into a `wa.me` message.
  - `name` comes from `#name` or `?name=`. Ignored: values that match an element id, and all-lowercase ASCII.
  - `signs` are the toggled `.sign` buttons.
  - `plan` comes from the quiz, the tier buttons, or `window.choosePlan(n)`. Choosing a plan dispatches a `document` `plan` CustomEvent, which themes listen to (B4's chart, for example).
  - An IntersectionObserver on `.hero` shows the mobile `.dock`.
- **`pricing/v1..v5-*.html`**: hand-written fixed-size price pages, rendered to `exports/pricing-v*.png` and sent as WhatsApp images. Each one pairs with the brand direction of the same number. No generator.
- **`logos/`**: `build_logos.py` draws the logo letterforms as SVG paths (no font files). `build_one.py` imports from it to build the chosen "The One" kit: orange `#F7941D`, ink `#111111`, white, tint `#FFF3E3`, Rubik.
- **One-off migrations**:
  - Scripts: `logos/apply_logo.py`, `brand/rebrand.py`, `pricing/rebrand.py`.
  - They rewrite the files above in place by string replacement, and have already been applied.
  - `rebrand.py` fails loudly if run again. Don't re-run them unless you mean to.
- **`publish/<slug>/index.html`**: standalone copies of the brand pages, published as claude.ai artifacts together with `assets/`. Each copy is the built page plus two changes:
  - `../assets/` is replaced by `assets/`;
  - a `<meta name="claude:search">` line is added after `</title>`.
  Regenerate the copies after rebuilding.
- **`index.html`** (root) is a gallery that compares the directions.
- **`exports/`** holds rendered PNGs, which are final deliverables. Don't overwrite them without asking.

## Conventions and gotchas

- **Prices:** put them in `.amt` with `direction:ltr; unicode-bidi:isolate`. Put per-session prices in `<bdi>`, so ₪ and digits don't flip in RTL.
- **Wordmark:** the logo is inline SVG with the `#ball` symbol, so the HTML never depends on a logo font.
- **Respect `prefers-reduced-motion`:** `BASE_CSS` has a global override, and each theme gates its own animations.
- **Mobile check:** test the brand pages at 375 px, with no horizontal overflow (`scrollWidth == 375`). Edge headless can't emulate narrow widths; use a browser with device emulation.
- **Previewing from `file://`:** images under `../assets/` may not load. That's the preview, not a bug.
- **Published artifacts:** only a plain ASCII `#name` reliably reaches `location.hash`.
- **Python scripts write files with LF** (`newline="\n"`). Without it, files get CRLF on this machine.
