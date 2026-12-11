"""One-off: move the brand pages and the price pages to the chosen logo ("The One") and Rubik.

Run:  PYTHONUTF8=1 py logos/apply_logo.py
Edits brand/build_brand.py, brand/themes.py and pricing/v*.html in place. Safe to re-run.
Display fonts (Rubik Dirt, Karantina, Secular One, Suez One, Frank Ruhl Libre, Playpen, Amatic)
stay: they carry each direction's character. Body and UI fonts become Rubik.
"""
import re
from pathlib import Path

from build_one import inline_logo

ROOT = Path(__file__).resolve().parent.parent
LOGO_SVG = inline_logo()
RUBIK = "family=Rubik:wght@400;500;700;800;900"


def edit(path, fn):
    s = path.read_text(encoding="utf-8")
    t = fn(s)
    if t != s:
        path.write_text(t, encoding="utf-8", newline="\n")
        print("updated", path.relative_to(ROOT))


def body_fonts(s):
    s = re.sub(r"family=(Heebo|Assistant|IBM\+Plex\+Sans\+Hebrew):wght@[0-9;]+", RUBIK, s)
    s = re.sub(r"family=Rubik:wght@[0-9;]+", RUBIK, s)
    s = s.replace('"IBM Plex Sans Hebrew"', "Rubik").replace("Heebo", "Rubik").replace("Assistant", "Rubik")
    # a page may now load Rubik twice
    s = re.sub(rf"(&?{re.escape(RUBIK)})(.*?)&{re.escape(RUBIK)}", r"\1\2", s)
    return s


# ---- brand pages: generator + themes
def brand_builder(s):
    s = re.sub(r"^LOGO = .*$", lambda m: "LOGO = '<a class=\"logo\" href=\"#top\" aria-label=\"XTRAONE\">" + LOGO_SVG + "</a>'",
               s, count=1, flags=re.M)
    s = s.replace(".logo svg{width:.82em;height:.82em;margin:0 .04em}",
                  ".logo svg{height:1.25em;width:auto;display:block}")
    return body_fonts(s)


def themes(s):
    s = body_fonts(s)
    # B2 poster sits on orange: the accent turns white there
    s = s.replace(".logo{color:#fff;font-weight:900}", ".logo{color:#fff;font-weight:900;--logo-accent:#fff}")
    return s


# ---- price pages (standalone HTML)
OLD_LOGO = re.compile(r'<div class="logo">xtra<svg[^>]*><use href="#ball"/></svg>ne</div>')


def price_page(s):
    s = OLD_LOGO.sub('<div class="logo" role="img" aria-label="XTRAONE">' + LOGO_SVG + "</div>", s)
    s = body_fonts(s)
    fix = ".logo svg{width:auto!important;height:30px!important;margin:0!important;transform:none!important;display:block}"
    if fix not in s:
        s = s.replace("</style>", fix + "</style>", 1)
    return s


if __name__ == "__main__":
    edit(ROOT / "brand" / "build_brand.py", brand_builder)
    edit(ROOT / "brand" / "themes.py", themes)
    for p in sorted((ROOT / "pricing").glob("v*.html")):
        edit(p, price_page)
