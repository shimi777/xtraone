"""XTRAONE logo concepts, drawn as original monoline SVG (no font files involved).

Run:  PYTHONUTF8=1 py logos/build_logos.py
Writes logos/svg/*.svg and logos/index.html (the brand board).
"""
from pathlib import Path

HERE = Path(__file__).parent
SVG_DIR = HERE / "svg"
SVG_DIR.mkdir(exist_ok=True)

ORANGE, INK, WHITE, GRASS, PAPER = "#F7941D", "#111111", "#FFFFFF", "#2F7A3A", "#F2F2EE"
SW = 13                    # stroke width of the letterforms
TOP, BOT, MID = 46.5, 93.5, 70.0   # x-height centreline box (visual x-height 40..100)
GAP = 19                   # centreline gap between letters (= 2 caps + optical space)


# ---------------------------------------------------------------- letterforms
# Each glyph: (centreline width, path builder given x offset). Paths are strokes.
def g_x(x): return 40, f"M{x} {TOP}L{x+40} {BOT}M{x+40} {TOP}L{x} {BOT}"
def g_t(x): return 26, f"M{x+8} 28V82Q{x+8} {BOT} {x+20} {BOT}H{x+25}M{x} {TOP}H{x+26}"
def g_r(x): return 24, f"M{x} {TOP}V{BOT}M{x} 68Q{x} {TOP} {x+24} {TOP}"
def g_a(x): return 47, (f"M{x+47} {MID}A23.5 23.5 0 1 0 {x} {MID}A23.5 23.5 0 1 0 {x+47} {MID}"
                        f"M{x+47} {TOP}V{BOT}")
def g_o(x): return 47, f"M{x+47} {MID}A23.5 23.5 0 1 0 {x} {MID}A23.5 23.5 0 1 0 {x+47} {MID}"
def g_n(x): return 42, f"M{x} {TOP}V{BOT}M{x} {BOT}V{MID}A21 23.5 0 0 1 {x+42} {MID}V{BOT}"
def g_e(x): return 47, f"M{x+1} {MID}H{x+47}A23.5 23.5 0 1 0 {x+40} 87"

GLYPHS = {"x": g_x, "t": g_t, "r": g_r, "a": g_a, "o": g_o, "n": g_n, "e": g_e}


def ball(cx, cy, r, ink, fill, accent):
    """Football drawn to sit exactly where the 'o' stroke would be (outer radius r)."""
    import math
    pts = []
    ri = r - SW                      # inner radius of the rim
    for i in range(5):
        a = math.radians(-90 + i * 72)
        pts.append((cx + ri * .44 * math.cos(a), cy + ri * .44 * math.sin(a)))
    pent = "M" + "L".join(f"{px:.2f} {py:.2f}" for px, py in pts) + "Z"
    seams, patches = "", ""
    for i, (px, py) in enumerate(pts):
        a = math.radians(-90 + i * 72)
        # seam from each pentagon corner out to a rim patch on the same axis
        seams += f"M{px:.2f} {py:.2f}L{cx + ri * .8 * math.cos(a):.2f} {cy + ri * .8 * math.sin(a):.2f}"
        # rim patch: a pentagon centred on the rim, cut by the ball's edge
        pc = (cx + ri * 1.02 * math.cos(a), cy + ri * 1.02 * math.sin(a))
        q = [(pc[0] + ri * .3 * math.cos(a + math.pi + math.radians(k * 72)),
              pc[1] + ri * .3 * math.sin(a + math.pi + math.radians(k * 72))) for k in range(5)]
        patches += "M" + "L".join(f"{x:.2f} {y:.2f}" for x, y in q) + "Z"
    uid = f"b{int(cx)}{int(cy)}{int(r)}"
    return (f'<clipPath id="{uid}"><circle cx="{cx}" cy="{cy}" r="{ri + .5}"/></clipPath>'
            f'<circle cx="{cx}" cy="{cy}" r="{r - SW / 2}" fill="{fill}" stroke="{ink}" stroke-width="{SW}"/>'
            f'<path d="{patches}" fill="{ink}" stroke="{ink}" stroke-width="2" stroke-linejoin="round" clip-path="url(#{uid})"/>'
            f'<path d="{seams}" stroke="{ink}" stroke-width="{max(2.5, r / 9):.1f}" stroke-linecap="round"/>'
            f'<path d="{pent}" fill="{accent}" stroke="{ink}" stroke-width="{max(2.5, r / 9):.1f}" stroke-linejoin="round"/>')


def wordmark(ink=INK, accent=ORANGE, o_style="ball", bg=None):
    """Return (svg_inner, width). o_style: ball | ring | ring-accent."""
    x, parts, extra = SW / 2, [], ""
    for ch in "xtraone":
        w, d = GLYPHS[ch](x)
        if ch == "o" and o_style == "ball":
            extra += ball(x + 23.5, MID, 23.5 + SW / 2, ink, bg or "none", accent)
        elif ch == "o" and o_style == "ring-accent":
            extra += f'<path d="{d}" stroke="{accent}"/>'
        else:
            parts.append(d)
        x += w + GAP
    width = x - GAP + SW / 2
    inner = (f'<g fill="none" stroke="{ink}" stroke-width="{SW}" stroke-linecap="round" stroke-linejoin="round">'
             f'<path d="{"".join(parts)}"/>{extra}</g>')
    return inner, width


# ---------------------------------------------------------------- marks (100x100 box)
def mark_ball(ink=INK, accent=ORANGE, bg=WHITE):
    return ball(50, 50, 38, ink, bg, accent)


def mark_x1(ink=INK, accent=ORANGE):
    """Lowercase x and a flagged 1, like a shirt number."""
    return (f'<g fill="none" stroke-width="{SW}" stroke-linecap="round" stroke-linejoin="round">'
            f'<path d="M14 36L46 78M46 36L14 78" stroke="{ink}"/>'
            f'<path d="M62 32L76 22V78" stroke="{accent}"/></g>')


def mark_loop(ink=INK, accent=ORANGE):
    """The One: a flagged 1 inside the o of xtraONE. One child, one coach, one percent."""
    return (f'<g fill="none" stroke-width="{SW}" stroke-linecap="round" stroke-linejoin="round">'
            f'<circle cx="50" cy="50" r="38" stroke="{ink}"/>'
            f'<path d="M42 38L54 30V70" stroke="{accent}"/></g>')


def mark_duo(ink=INK, accent=ORANGE):
    """Coach and child reaching for a high five; their bodies cross into an X."""
    return (f'<g fill="none" stroke-linecap="round" stroke-linejoin="round">'
            f'<path d="M78 47V92" stroke="{ink}" stroke-width="{SW}"/>'
            f'<path d="M75 52L55 16" stroke="{ink}" stroke-width="{SW * .8}"/>'
            f'<path d="M22 64V92" stroke="{accent}" stroke-width="{SW}"/>'
            f'<path d="M25 68L45 22" stroke="{accent}" stroke-width="{SW * .8}"/></g>'
            f'<circle cx="80" cy="27" r="10.5" fill="{ink}"/>'
            f'<circle cx="19" cy="47" r="8.5" fill="{accent}"/>')


def mark_crest(ink=INK, accent=ORANGE, paper=WHITE):
    """Club crest: shield, orange chevron, x1 number."""
    shield = "M50 6L88 18V48C88 72 70 88 50 96C30 88 12 72 12 48V18Z"
    return (f'<path d="{shield}" fill="{ink}"/>'
            f'<clipPath id="cl"><path d="{shield}"/></clipPath>'
            f'<path d="M0 66L50 50L100 66V100H0Z" fill="{accent}" clip-path="url(#cl)"/>'
            f'<path d="{shield}" fill="none" stroke="{ink}" stroke-width="5"/>'
            f'<g transform="translate(17 2) scale(.66)" fill="none" stroke-width="{SW * 1.15}" stroke-linecap="round" stroke-linejoin="round">'
            f'<path d="M14 36L46 74M46 36L14 74" stroke="{paper}"/>'
            f'<path d="M62 32L76 22V74" stroke="{paper}"/></g>'
            f'<circle cx="50" cy="80" r="6.5" fill="{paper}"/>')


CONCEPTS = [
    dict(id="ball", name="כדור ב-O", mark=mark_ball, o="ball",
         why="המקור של XTRAONE, מהודק: אות O שהיא כדור, ומחומש כתום במרכז. הכי מוכר, הכי פשוט לזהות."),
    dict(id="x1", name="מספר חולצה X1", mark=mark_x1, o="ring",
         why="Extra One כמו מספר על חולצה. מתאים לרקמה, לכובע ולמדבקה. ילדים אוהבים מספרים."),
    dict(id="loop", name="האחד", mark=mark_loop, o="ring-accent",
         why="ה-O של xtraONE עם 1 בתוכה: ילד אחד, מאמן אחד, אחוז אחד טוב יותר בכל מפגש. נקי, עובד מצוין כאייקון קטן."),
    dict(id="duo", name="אחד על אחד", mark=mark_duo, o="ring",
         why="מאמן וילד, גבוה ונמוך, בכף יד לכף יד. אותו רגע שרואים בתמונה של רן עם הילד והגביע. הכי רגשי, הכי ייחודי."),
    dict(id="crest", name="סמל מועדון", mark=mark_crest, o="ball",
         why="שלט של קבוצה, כמו שילדים רואים על חולצות של הקבוצה שהם אוהבים. מצוין לחולצות ולמדליות."),
]


def svg(inner, w, h, bg=None, pad=0):
    W, H = w + 2 * pad, h + 2 * pad
    rect = f'<rect x="{-pad}" y="{-pad}" width="{W}" height="{H}" fill="{bg}"/>' if bg else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{-pad} {-pad} {W:.1f} {H}" '
            f'width="{W * 4:.0f}" height="{H * 4}">{rect}{inner}</svg>')


def lockup(c, ink=INK, accent=ORANGE, bg=None):
    """Mark on the left of the wordmark, both on one baseline box (height 100)."""
    wm, ww = wordmark(ink, accent, c["o"], bg)
    if c["id"] == "ball":                       # the ball already lives inside the word
        return wm, ww
    m = c["mark"](ink, accent) if c["id"] != "crest" else c["mark"](ink, accent, bg or WHITE)
    # wordmark glyph box is y 40..100 (x-height); scale the 100-unit mark to ~1.25x x-height
    s = 1.0
    inner = f'<g transform="translate(0 20) scale({s})">{m}</g><g transform="translate({100 * s + 26} 0)">{wm}</g>'
    return inner, 100 * s + 26 + ww


def write_files():
    out = []
    for c in CONCEPTS:
        cid = c["id"]
        variants = {
            "mark": (c["mark"](), 100, 100, None, 4),
            "mark-orange": (mark_on(c, INK, WHITE, ORANGE), 100, 100, ORANGE, 14),
            "mark-dark": (mark_on(c, WHITE, ORANGE, INK), 100, 100, INK, 14),
        }
        lu, lw = lockup(c)
        variants["lockup"] = (lu, lw, 120, None, 8)
        lu2, lw2 = lockup(c, WHITE, ORANGE, INK)
        variants["lockup-dark"] = (lu2, lw2, 120, INK, 24)
        lu3, lw3 = lockup(c, INK, WHITE, ORANGE)
        variants["lockup-on-orange"] = (lu3, lw3, 120, None, 8)
        for name, (inner, w, h, bg, pad) in variants.items():
            p = SVG_DIR / f"{cid}-{name}.svg"
            p.write_text(svg(inner, w, h, bg, pad), encoding="utf-8", newline="\n")
            out.append(p.name)
    return out


def mark_on(c, ink, accent, bg):
    if c["id"] == "ball":
        return mark_ball(ink, accent if bg != ORANGE else INK, bg)
    if c["id"] == "crest":
        return mark_crest(ink if bg != INK else ORANGE, accent if bg != INK else WHITE, bg if bg != ORANGE else WHITE)
    a = accent if bg != ORANGE else WHITE
    return c["mark"](ink, a)


TEE = "M38 14L58 6Q70 16 82 6L102 14L118 40L100 50L96 42V114H44V42L40 50L22 40Z"


def board():
    """Brand board: every concept in real use, so Ran chooses by how it lives, not how it sits on white."""
    rows = []
    for i, c in enumerate(CONCEPTS, 1):
        cid = c["id"]
        rows.append(f"""
<section class="concept" id="{cid}">
  <header><span class="num">{i}</span><div><h2>{c['name']}</h2><p>{c['why']}</p></div></header>
  <div class="grid">
    <figure class="tile hero"><img src="svg/{cid}-lockup.svg" alt="{c['name']}, לוגו מלא"></figure>
    <figure class="tile dark"><img src="svg/{cid}-lockup-dark.svg" alt="{c['name']}, על רקע כהה"></figure>
    <figure class="tile orange"><img src="svg/{cid}-mark-orange.svg" alt="{c['name']}, סמל על כתום"></figure>
    <figure class="tile wa">
      <div class="phone">
        <div class="wa-bar"><img class="av" src="svg/{cid}-mark-orange.svg" alt=""><div><b>רן | XTRAONE</b><small>חשבון עסקי</small></div></div>
        <div class="chat"><p class="in">היי רן, ראינו את המחירון</p><p class="out">מעולה! מתי נוח לכם למפגש היכרות?</p></div>
      </div>
      <figcaption>פרופיל וואטסאפ</figcaption>
    </figure>
    <figure class="tile sizes">
      <div class="row"><img src="svg/{cid}-mark-orange.svg" style="width:96px" alt=""><img src="svg/{cid}-mark-orange.svg" style="width:48px" alt=""><img src="svg/{cid}-mark-orange.svg" style="width:24px" alt=""><img src="svg/{cid}-mark.svg" style="width:16px" alt=""></div>
      <figcaption>בדיקת גדלים, עד אייקון של 16 פיקסלים</figcaption>
    </figure>
    <figure class="tile tee">
      <svg viewBox="0 0 140 120" aria-hidden="true"><path d="{TEE}" fill="#111" stroke="#000" stroke-width="1.5" stroke-linejoin="round"/>
        <path d="M58 6Q70 16 82 6" fill="none" stroke="{ORANGE}" stroke-width="3"/>
        <image href="svg/{cid}-mark-dark.svg" x="76" y="24" width="20" height="20"/></svg>
      <svg viewBox="0 0 140 120" aria-hidden="true"><path d="{TEE}" fill="{ORANGE}" stroke="#d07a10" stroke-width="1.5" stroke-linejoin="round"/>
        <image href="svg/{cid}-lockup-on-orange.svg" x="47" y="52" width="46" height="16"/></svg>
      <figcaption>חולצת מאמן וחולצת ילד</figcaption>
    </figure>
  </div>
</section>""")
    nav = "".join(f'<a href="#{c["id"]}"><img src="svg/{c["id"]}-mark.svg" alt="">{c["name"]}</a>' for c in CONCEPTS)
    html = f"""<!DOCTYPE html>
<html lang="he" dir="rtl"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>XTRAONE · כיווני לוגו</title>
<meta name="claude:search" content="Logo exploration board for a children's one-on-one football coaching brand. Five logo concepts, each shown as a full lockup, a reversed version, an orange app icon, a WhatsApp business profile mock-up, a small-size legibility test and on coach and kid T-shirts. Orange, black and white palette.">
<link href="https://fonts.googleapis.com/css2?family=Heebo:wght@400;500;700;900&display=swap" rel="stylesheet">
<style>
/* VOICE friendly, sporty, decisive. IDEA a kit-room wall: every option pinned up in real use.
   PICTURE the logos themselves, in context. COLOUR XTRAONE orange, black, white; grey wall.
   TYPE Heebo, Hebrew-first. LAYOUT one band per concept, numbered because Ran will refer to them by number. */
*{{box-sizing:border-box;margin:0;min-width:0}}
body{{font:17px/1.7 Heebo,Arial,sans-serif;background:#E9E9E4;color:#111}}
.top{{background:#111;color:#fff;padding:56px max(5vw,20px) 40px}}
.top h1{{font-size:clamp(34px,5vw,56px);line-height:1.1;font-weight:900;text-wrap:balance}}
.top p{{color:#c9c9c4;max-width:640px;margin-top:10px}}
.pal{{display:flex;gap:10px;margin-top:26px;flex-wrap:wrap}}
.pal span{{display:flex;align-items:center;gap:8px;font-size:14px;color:#c9c9c4}}
.pal i{{width:34px;height:34px;border-radius:50%;border:2px solid #333}}
nav{{position:sticky;top:0;z-index:5;background:#fff;display:flex;gap:6px;overflow-x:auto;padding:10px max(5vw,20px);border-bottom:1px solid #ddd}}
nav a{{flex:none;display:flex;align-items:center;gap:8px;text-decoration:none;color:#111;font-weight:500;padding:6px 14px 6px 10px;border-radius:999px;background:#F2F2EE}}
nav a:focus-visible{{outline:3px solid {ORANGE}}}
nav img{{width:24px;height:24px}}
.concept{{padding:48px max(5vw,20px);border-bottom:1px solid #d6d6d0;scroll-margin-top:60px}}
.concept header{{display:flex;gap:18px;align-items:flex-start;max-width:900px;margin-bottom:24px}}
.num{{flex:none;width:52px;height:52px;border-radius:50%;background:{ORANGE};display:grid;place-items:center;font-weight:900;font-size:24px}}
.concept h2{{font-size:32px;line-height:1.15;font-weight:900}}
.concept p{{color:#4a4a46;max-width:640px}}
.grid{{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px}}
.tile{{background:#fff;border-radius:14px;padding:22px;display:grid;place-items:center;min-height:200px;position:relative}}
.tile figcaption{{position:absolute;bottom:10px;inset-inline:16px;font-size:13px;color:#77776f;text-align:center}}
.hero{{grid-column:span 2;min-height:240px}}.hero img{{width:min(100%,520px)}}
.dark{{background:#111;grid-column:span 2}}.dark img{{width:min(100%,480px)}}
.orange{{background:{ORANGE};padding:0;overflow:hidden}}.orange img{{width:100%;height:100%;object-fit:cover}}
.wa{{background:#0B141A;padding:16px 16px 34px}}
.phone{{width:100%;max-width:280px;background:#0B141A;border-radius:12px;overflow:hidden}}
.wa-bar{{display:flex;align-items:center;gap:10px;background:#1F2C34;color:#E9EDEF;padding:10px 12px}}
.wa-bar b{{display:block;font-size:15px;line-height:1.2}}.wa-bar small{{color:#8696A0;font-size:12px}}
.av{{width:40px;height:40px;border-radius:50%;object-fit:cover}}
.chat{{padding:12px;display:grid;gap:6px;font-size:14px;line-height:1.4}}
.chat p{{padding:7px 10px;border-radius:8px;max-width:85%;color:#E9EDEF}}
.chat .in{{background:#202C33;justify-self:end}}.chat .out{{background:#005C4B;justify-self:start}}
.wa figcaption{{color:#8696A0}}
.sizes{{grid-column:span 2}}
.sizes .row{{display:flex;align-items:center;gap:18px;padding-bottom:20px}}
.sizes img:nth-child(-n+3){{border-radius:50%}}
.tee{{grid-column:span 4;grid-template-columns:repeat(2,minmax(0,260px));justify-content:center;gap:10px;padding-bottom:36px;background:#F6F6F2}}
.tee svg{{width:100%;max-width:230px;filter:drop-shadow(0 8px 10px rgba(0,0,0,.15))}}
.foot{{padding:40px max(5vw,20px) 60px;color:#4a4a46;max-width:820px}}
.foot h2{{font-size:24px;color:#111;margin-bottom:6px}}
@media (max-width:900px){{.grid{{grid-template-columns:repeat(2,minmax(0,1fr))}}.tee{{grid-column:span 2}}}}
@media (max-width:560px){{.grid{{grid-template-columns:minmax(0,1fr)}}.hero,.dark,.tee,.sizes{{grid-column:auto}}}}
</style></head><body>
<header class="top">
  <h1>XTRAONE: חמישה כיווני לוגו</h1>
  <p>כל הכיוונים בנויים מאותה אות עגולה וידידותית, שצוירה במיוחד ל-XTRAONE ולא נלקחה מגופן קיים. לכל כיוון: לוגו מלא, גרסה כהה, אייקון, פרופיל וואטסאפ, בדיקה בגודל קטן וחולצות.</p>
  <div class="pal"><span><i style="background:{ORANGE}"></i>כתום XTRAONE <bdi>{ORANGE}</bdi></span><span><i style="background:{INK}"></i>שחור <bdi>{INK}</bdi></span><span><i style="background:#fff"></i>לבן</span></div>
</header>
<nav aria-label="כיוונים">{nav}</nav>
{"".join(rows)}
<section class="foot"><h2>איך בוחרים</h2>
<p>כדאי לבחור לפי המקום שבו הלוגו יופיע הכי הרבה: עיגול קטן בפרופיל של וואטסאפ, וחולצה במגרש. כל הקבצים נמצאים בתיקייה <bdi>logos/svg</bdi> כ-SVG וקטורי, כך שהם מתאימים גם להדפסה ולרקמה. אחרי שבוחרים כיוון, אפשר להוסיף לו גרסה בעברית ולהתאים את עמודי התדמית והמחירון.</p></section>
</body></html>"""
    (HERE / "index.html").write_text(html, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    files = write_files()
    board()
    print(len(files), "svg files + index.html")
