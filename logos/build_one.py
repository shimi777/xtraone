"""XTRAONE brand kit for the chosen direction, "The One" (האחד).

Run:  PYTHONUTF8=1 py logos/build_one.py
Writes logos/one/svg/*.svg, logos/one/apps/*.html (true-size application files,
rendered to PNG by render_one.sh) and logos/one/index.html (the brand guide).
"""
import shutil
from pathlib import Path

from build_logos import INK, ORANGE, WHITE, mark_loop, svg, wordmark

HERE = Path(__file__).parent
ONE = HERE / "one"
SVG = ONE / "svg"
APPS = ONE / "apps"
for d in (SVG, APPS, ONE / "img"):
    d.mkdir(parents=True, exist_ok=True)

TINT = "#FFF3E3"
PHONE = "053-3434416"
FONT = '<link href="https://fonts.googleapis.com/css2?family=Rubik:wght@400;500;700;800&display=swap" rel="stylesheet">'


# ---------------------------------------------------------------- logo files
def mark(ink, accent):
    return mark_loop(ink, accent)


def horizontal(ink, accent, o_accent):
    """Mark sized so the ring runs from the t's top to the baseline; o of the word in the accent colour."""
    wm, ww = wordmark(ink, o_accent, "ring-accent")
    s = 78.5 / 89                    # ring outer diameter 89 -> ascender-to-baseline 78.5
    ty = 60.75 - 50 * s
    inner = (f'<g transform="translate(0 {ty:.2f}) scale({s:.4f})">{mark(ink, accent)}</g>'
             f'<g transform="translate({100 * s + 30:.2f} 0)">{wm}</g>')
    return inner, 100 * s + 30 + ww


def stacked(ink, accent, o_accent):
    wm, ww = wordmark(ink, o_accent, "ring-accent")
    s = 1.5
    inner = (f'<g transform="translate({ww / 2 - 50 * s:.2f} 0) scale({s})">{mark(ink, accent)}</g>'
             f'<g transform="translate(0 132)">{wm}</g>')
    return inner, ww


def inline_logo():
    """Horizontal lockup as inline SVG for web pages: ink follows the text colour,
    the orange 1 and o follow --logo-accent (set it to white on orange backgrounds)."""
    inner, w = horizontal("currentColor", "ACC", "ACC")
    inner = inner.replace('stroke="ACC"', 'style="stroke:var(--logo-accent,#F7941D)"')
    return (f'<svg viewBox="-4 14 {w + 8:.1f} 94" aria-hidden="true" focusable="false">{inner}</svg>')


def write_logos():
    files = {
        # name: (inner, w, h, bg, pad)
        "mark": (mark(INK, ORANGE), 100, 100, None, 2),
        "mark-dark": (mark(WHITE, ORANGE), 100, 100, INK, 14),
        "mark-orange": (mark(INK, WHITE), 100, 100, ORANGE, 14),
        "mark-black": (mark(INK, INK), 100, 100, None, 2),
        "mark-white": (mark(WHITE, WHITE), 100, 100, None, 2),
    }
    for name, ink, acc, o_acc in (("", INK, ORANGE, ORANGE), ("-white", WHITE, ORANGE, ORANGE),
                                  ("-on-orange", INK, WHITE, WHITE), ("-black", INK, INK, INK)):
        inner, w = horizontal(ink, acc, o_acc)
        files[f"horizontal{name}"] = (inner, w, 100, None, 6)
        inner, w = stacked(ink, acc, o_acc)
        files[f"stacked{name}"] = (inner, w, 238, None, 6)
    wm, ww = wordmark(INK, ORANGE, "ring-accent")
    files["wordmark"] = (wm, ww, 100, None, 6)
    wm, ww = wordmark(WHITE, ORANGE, "ring-accent")
    files["wordmark-white"] = (wm, ww, 100, None, 6)
    wm, ww = wordmark(INK, WHITE, "ring-accent")
    files["wordmark-on-orange"] = (wm, ww, 100, None, 6)
    for name, (inner, w, h, bg, pad) in files.items():
        (SVG / f"{name}.svg").write_text(svg(inner, w, h, bg, pad), encoding="utf-8", newline="\n")
    return files


# ---------------------------------------------------------------- application files (CSS px = half of export px)
BASE = """*{box-sizing:border-box;margin:0}html,body{width:%dpx;height:%dpx;overflow:hidden}
body{font-family:Rubik,Arial,sans-serif;-webkit-font-smoothing:antialiased}"""

APPS_SPEC = {
    # name: (css w, css h, body css, body html)
    "ig-post": (540, 540, f"""
body{{background:{ORANGE};color:{INK};display:grid;place-items:center;text-align:center;padding:56px 40px 40px}}
.m{{width:236px}}h1{{font-size:46px;font-weight:800;line-height:1.08;margin-top:22px;letter-spacing:-.5px}}
p{{font-size:19px;font-weight:500;margin-top:8px}}.w{{width:112px;margin-top:22px}}""",
        f"""<div><img class="m" src="../svg/mark-orange.svg" alt="" style="margin:-28px auto 0;display:block;width:250px">
<h1>אחוז אחד טוב יותר.<br>בכל מפגש.</h1><p>אימון כדורגל אישי, ילד אחד ומאמן אחד</p>
<img class="w" src="../svg/wordmark-on-orange.svg" alt="xtraone"></div>"""),

    "ig-offer": (540, 540, f"""
body{{background:{INK};color:#fff;padding:48px 46px;display:flex;flex-direction:column}}
.top{{display:flex;justify-content:space-between;align-items:center}}.top img{{height:34px}}
h1{{font-size:50px;font-weight:800;line-height:1.05;margin-top:auto}}
.price{{margin-top:14px}}
.price b{{font-size:96px;font-weight:800;color:{ORANGE};line-height:1}}.price span{{display:block;font-size:20px;color:#cfcfcf;margin-top:6px}}
.cta{{margin-top:30px;display:flex;justify-content:space-between;align-items:center;border-top:2px solid #333;padding-top:20px;font-size:20px}}
.cta bdi{{font-weight:700;font-size:24px}}""",
        f"""<div class="top"><img src="../svg/horizontal-white.svg" alt="xtraone"></div>
<h1>מפגש היכרות<br>אחד על אחד</h1>
<div class="price"><b>₪250</b><span>מתקזז מכל חבילה שתבחרו אחרי המפגש</span></div>
<div class="cta"><span>שלחו לרן הודעה</span><bdi>{PHONE}</bdi></div>"""),

    "ig-story": (540, 960, f"""
body{{background:{INK};color:#fff;padding:70px 48px 64px;display:flex;flex-direction:column;align-items:center;text-align:center}}
.m{{width:300px;margin-top:40px}}h1{{font-size:52px;font-weight:800;line-height:1.08;margin-top:44px}}
h1 span{{color:{ORANGE}}}p{{font-size:21px;color:#cfcfcf;margin-top:14px;line-height:1.45}}
.box{{margin-top:auto;width:100%;background:{ORANGE};color:{INK};border-radius:28px;padding:26px 24px}}
.box b{{display:block;font-size:30px;font-weight:800}}.box span{{font-size:19px;font-weight:500}}
.ph{{margin-top:18px;font-size:22px;font-weight:700}}.w{{height:30px;margin-bottom:auto}}""",
        f"""<img class="w" src="../svg/wordmark-white.svg" alt="xtraone">
<img class="m" src="../svg/mark-dark.svg" alt="" style="margin-top:10px">
<h1>ילד אחד.<br>מאמן אחד.<br><span>אחוז אחד טוב יותר.</span></h1>
<p>אימון כדורגל אישי לגילאי 6 עד 14:<br>ביטחון עצמי, ריכוז והנאה מהמשחק</p>
<div class="box"><b>מפגש היכרות ב-₪250</b><span>מתקזז מכל חבילה</span></div>
<div class="ph">שלחו הודעה לרן · <bdi>{PHONE}</bdi></div>"""),

    "card-front": (525, 325, f"""body{{background:{ORANGE};display:grid;place-items:center}}img{{width:330px}}""",
                   """<img src="../svg/horizontal-on-orange.svg" alt="xtraone">"""),

    "card-back": (525, 325, f"""
body{{background:#fff;color:{INK};padding:40px 44px;display:grid;grid-template-columns:1fr auto;grid-template-rows:auto 1fr auto;column-gap:24px}}
h1{{font-size:30px;font-weight:800;line-height:1.1}}.role{{font-size:16px;color:#555;margin-top:6px}}
.m{{width:74px;grid-row:1/3;grid-column:2}}
.c{{grid-column:1/3;align-self:end;display:flex;justify-content:space-between;align-items:flex-end;border-top:3px solid {ORANGE};padding-top:14px}}
.c bdi{{font-size:22px;font-weight:700}}.c span{{font-size:15px;color:#555}}""",
        f"""<div><h1>רן עזרא יצחק</h1><div class="role">מאמן כדורגל אישי לילדים, גילאי 6 עד 14</div></div>
<img class="m" src="../svg/mark.svg" alt="">
<div class="c"><bdi>{PHONE}</bdi><span>אחוז אחד טוב יותר, בכל מפגש</span></div>"""),

    "sticker": (520, 520, f"""
body{{background:transparent;display:grid;place-items:center}}
.s{{width:520px;height:520px;border-radius:50%;background:{ORANGE};border:10px solid #fff;box-shadow:0 0 0 2px #e2e2e2;
display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;color:{INK}}}
.s img{{width:215px;margin-top:-6px}}.s b{{font-size:43px;font-weight:800;line-height:1.1;margin-top:4px}}
.s span{{font-size:21px;font-weight:500;margin-top:6px}}""",
        """<div class="s"><img src="../svg/mark.svg" alt="" style="filter:none">
<b>השתפרתי היום<br>באחוז אחד</b><span>xtraone</span></div>"""),
}


def write_apps():
    for name, (w, h, css, body) in APPS_SPEC.items():
        html = (f'<!DOCTYPE html><html lang="he" dir="rtl"><head><meta charset="UTF-8">{FONT}'
                f'<style>{BASE % (w, h)}{css}</style></head><body>{body}</body></html>')
        (APPS / f"{name}.html").write_text(html, encoding="utf-8", newline="\n")
    # sticker uses the orange-1 mark on orange; swap to the white-1 version for contrast
    p = APPS / "sticker.html"
    p.write_text(p.read_text(encoding="utf-8").replace("../svg/mark.svg", "../svg/mark-black-white1.svg"),
                 encoding="utf-8", newline="\n")
    (SVG / "mark-black-white1.svg").write_text(svg(mark(INK, WHITE), 100, 100, None, 2), encoding="utf-8", newline="\n")
    (SVG / "mark-white-orange.svg").write_text(svg(mark(WHITE, ORANGE), 100, 100, None, 2), encoding="utf-8", newline="\n")


# ---------------------------------------------------------------- brand guide
TEE = "M38 14L58 6Q70 16 82 6L102 14L118 40L100 50L96 42V114H44V42L40 50L22 40Z"


def tee(fill, edge, art):
    return (f'<svg viewBox="0 0 140 120" aria-hidden="true"><path d="{TEE}" fill="{fill}" stroke="{edge}" '
            f'stroke-width="1.5" stroke-linejoin="round"/>{art}</svg>')


def guide():
    shirts = "".join([
        f'<figure>{tee(INK, "#000", f"<path d=\"M58 6Q70 16 82 6\" fill=\"none\" stroke=\"{ORANGE}\" stroke-width=\"3\"/><image href=\"svg/mark-white-orange.svg\" x=\"76\" y=\"25\" width=\"17\" height=\"17\"/>")}<figcaption>חולצת מאמן, מקדימה</figcaption></figure>',
        f'<figure>{tee(INK, "#000", f"<image href=\"svg/wordmark-white.svg\" x=\"50\" y=\"20\" width=\"40\" height=\"10\"/><image href=\"svg/mark-white-orange.svg\" x=\"46\" y=\"36\" width=\"48\" height=\"48\"/>")}<figcaption>חולצת מאמן, מאחור: ה-1 הוא מספר החולצה</figcaption></figure>',
        f'<figure>{tee(ORANGE, "#d07a10", "<image href=\"svg/horizontal-on-orange.svg\" x=\"42\" y=\"48\" width=\"56\" height=\"17\"/>")}<figcaption>חולצת ילד, מתנה בחבילת 20 מפגשים</figcaption></figure>',
    ])
    dl = [("לוגו אופקי", "horizontal"), ("לוגו מוערם", "stacked"), ("סמל בלבד", "mark"),
          ("לבן, לרקע כהה", "horizontal-white"), ("על כתום", "horizontal-on-orange"), ("שחור בלבד", "horizontal-black")]
    downloads = "".join(f'<li><a href="svg/{f}.svg" download>{n}<small>SVG</small></a></li>' for n, f in dl)
    downloads += "".join(f'<li><a href="png/{f}.png" download>{n}<small>PNG</small></a></li>' for n, f in (
        ("תמונת פרופיל לוואטסאפ", "avatar"), ("פוסט לאינסטגרם", "ig-post"), ("פוסט מפגש היכרות", "ig-offer"),
        ("סטורי", "ig-story"), ("כרטיס ביקור, חזית", "card-front"), ("כרטיס ביקור, גב", "card-back"),
        ("מדבקה לילדים", "sticker")))

    html = f"""<!DOCTYPE html>
<html lang="he" dir="rtl"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>XTRAONE · ספר מותג</title>
<meta name="claude:search" content="Brand guide for XTRAONE, one-on-one football coaching for kids. The chosen logo is a ring with a flagged number one inside. Covers logo versions, clear space, minimum size, colours, Hebrew typography in Rubik, misuse examples and ready applications: Instagram posts and story, business card, kids' sticker and T-shirts, with downloads.">
{FONT}
<style>
/* VOICE warm, sporty, sure of itself. IDEA the ring and the 1 are the whole system: circles frame things, the 1 marks what matters.
   COLOUR orange #F7941D, ink #111, white, tint #FFF3E3. TYPE Rubik only: its rounded corners match the logo's round strokes.
   LAYOUT one long page, right-aligned Hebrew, each section answers one question Ran or a printer will ask. */
*{{box-sizing:border-box;margin:0;min-width:0}}
body{{font:18px/1.7 Rubik,Arial,sans-serif;color:{INK};background:#fff}}
a{{color:inherit}}
:focus-visible{{outline:3px solid {ORANGE};outline-offset:3px}}
.wrap{{max-width:1120px;margin:0 auto;padding:0 max(4vw,20px)}}
.hero{{background:{INK};color:#fff;padding:72px 0 64px;overflow:hidden}}
.hero .wrap{{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:48px;align-items:center}}
.hero h1{{font-size:clamp(56px,9vw,112px);line-height:.95;font-weight:800}}
.hero p{{text-wrap:pretty;font-size:clamp(20px,2.2vw,26px);line-height:1.45;margin-top:22px;color:#d9d9d9;max-width:520px}}
.hero p b{{color:{ORANGE};font-weight:700}}
.draw{{width:min(38vw,340px)}}
.draw circle,.draw path{{fill:none;stroke-width:13;stroke-linecap:round;stroke-linejoin:round}}
.draw circle{{stroke:#fff;stroke-dasharray:239;stroke-dashoffset:239;animation:d 1s .2s cubic-bezier(.6,0,.2,1) forwards;transform:rotate(-90deg);transform-origin:50px 50px}}
.draw path{{stroke:{ORANGE};stroke-dasharray:55;stroke-dashoffset:55;animation:d .5s 1.15s ease-out forwards}}
@keyframes d{{to{{stroke-dashoffset:0}}}}
@media (prefers-reduced-motion:reduce){{.draw circle,.draw path{{animation:none;stroke-dashoffset:0}}}}
section{{padding:72px 0;border-bottom:1px solid #eee}}
h2{{font-size:clamp(30px,3.6vw,42px);line-height:1.1;font-weight:800;margin-bottom:10px}}
.lead{{color:#555;max-width:640px;margin-bottom:32px}}
.logos{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px}}
.logos figure{{border-radius:20px;display:grid;place-items:center;padding:40px 28px 54px;position:relative;min-height:230px;background:#F4F4F1}}
.logos figure.wide{{grid-column:span 2}}
.logos figcaption,.apps figcaption,.shirts figcaption,.dont figcaption{{font-size:14px;color:#6b6b66;text-align:center}}
.logos figcaption{{position:absolute;bottom:16px;inset-inline:16px}}
.logos .dk{{background:{INK}}}.logos .dk figcaption{{color:#9a9a94}}.logos .or{{background:{ORANGE}}}.logos .or figcaption{{color:#5a3a0c}}
.logos img{{max-width:100%}}
.rules{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px}}
.rule{{background:#F4F4F1;border-radius:20px;padding:30px}}
.rule h3{{font-size:22px;margin-bottom:4px}}.rule p{{color:#555;font-size:16px}}
.space{{display:grid;place-items:center;margin-top:22px;background:#fff;border-radius:14px;padding:26px}}
.space div{{outline:2px dashed {ORANGE};outline-offset:0;padding:34px;background:repeating-linear-gradient(45deg,{TINT} 0 6px,#fff 6px 12px)}}
.space img{{display:block;width:260px;background:#fff}}
.sizes{{display:flex;align-items:flex-end;gap:26px;margin-top:22px;flex-wrap:wrap}}
.sizes span{{display:grid;justify-items:center;gap:6px;font-size:13px;color:#6b6b66}}
.colors{{display:grid;grid-template-columns:2fr 1fr 1fr 1fr;gap:14px}}
.sw{{border-radius:20px;padding:22px;min-height:210px;display:flex;flex-direction:column;justify-content:flex-end;font-size:15px}}
.sw b{{font-size:22px;display:block}}
.note{{margin-top:18px;background:{TINT};border-radius:16px;padding:18px 22px;max-width:760px;font-size:16px}}
.type{{display:grid;grid-template-columns:minmax(0,1.3fr) minmax(0,1fr);gap:40px;align-items:start}}
.spec{{border-top:2px solid {INK}}}
.spec div{{display:grid;grid-template-columns:110px 1fr;gap:16px;padding:14px 0;border-bottom:1px solid #e5e5e0;align-items:baseline}}
.spec small{{color:#6b6b66;font-size:13px}}
.apps{{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:18px;align-items:start}}
.apps figure{{display:grid;gap:10px}}
.apps img{{width:100%;border-radius:14px;box-shadow:0 1px 0 #e5e5e0,0 12px 30px -18px rgba(0,0,0,.35)}}
.apps .post{{grid-column:span 2}}.apps .story{{grid-column:span 2;grid-row:span 2}}.apps .card{{grid-column:span 2}}
.apps .stk img{{box-shadow:none;border-radius:50%}}
.shirts{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px;margin-top:40px}}
.shirts figure{{background:#F4F4F1;border-radius:20px;padding:24px 24px 18px;display:grid;gap:8px}}
.shirts svg{{width:100%;filter:drop-shadow(0 10px 12px rgba(0,0,0,.18))}}
.dont{{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px}}
.dont figure{{display:grid;gap:10px}}
.dont .t{{aspect-ratio:1;border-radius:20px;background:#F4F4F1;display:grid;place-items:center;overflow:hidden;position:relative}}
.dont .t::after{{content:"";position:absolute;top:12px;inset-inline-start:12px;width:30px;height:30px;border-radius:50%;background:#D93025 url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 20 20'%3E%3Cpath d='M6 6l8 8M14 6l-8 8' stroke='white' stroke-width='2.6' stroke-linecap='round'/%3E%3C/svg%3E") center/20px no-repeat}}
.dont img{{width:52%}}
.dl{{list-style:none;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:10px}}
.dl a{{display:flex;justify-content:space-between;align-items:center;text-decoration:none;background:#F4F4F1;border-radius:14px;padding:14px 18px;font-weight:500}}
.dl a:hover{{background:{TINT}}}
.dl small{{font-size:12px;font-weight:700;background:{INK};color:#fff;border-radius:999px;padding:2px 9px}}
footer{{padding:40px 0 70px;color:#6b6b66;font-size:15px}}
@media (max-width:900px){{.hero .wrap{{grid-template-columns:1fr}}.draw{{width:200px;order:-1}}
 .logos,.shirts{{grid-template-columns:repeat(2,minmax(0,1fr))}}.colors,.dont{{grid-template-columns:repeat(2,minmax(0,1fr))}}
 .rules,.type{{grid-template-columns:1fr}}.apps{{grid-template-columns:repeat(2,minmax(0,1fr))}}
 .apps .post,.apps .story,.apps .card{{grid-column:span 2;grid-row:auto}}}}
@media (max-width:560px){{.logos,.shirts{{grid-template-columns:1fr}}.logos figure.wide{{grid-column:auto}}}}
</style></head><body>

<header class="hero"><div class="wrap">
  <div><h1>האחד</h1>
  <p>ילד אחד. מאמן אחד. <b>אחוז אחד טוב יותר בכל מפגש.</b><br>זה ספר המותג של XTRAONE: איך הלוגו נראה, איפה שמים אותו, ומה כבר מוכן לשימוש.</p></div>
  <svg class="draw" viewBox="0 0 100 100" role="img" aria-label="הסמל של XTRAONE: טבעת ובתוכה הספרה 1"><circle cx="50" cy="50" r="38"/><path d="M42 38L54 30V70"/></svg>
</div></header>

<section><div class="wrap">
  <h2>הלוגו</h2>
  <p class="lead">הטבעת היא ה-O של xtraONE. ה-1 בתוכה הוא הילד: מרכז תשומת הלב, כמו במפגש. כשיש מקום, משתמשים בלוגו האופקי. כשהמקום צר או ריבועי, משתמשים בלוגו המוערם או בסמל לבד.</p>
  <div class="logos">
    <figure class="wide"><img src="svg/horizontal.svg" alt="לוגו אופקי" style="width:440px"><figcaption>אופקי, הגרסה הראשית</figcaption></figure>
    <figure><img src="svg/stacked.svg" alt="לוגו מוערם" style="width:200px"><figcaption>מוערם</figcaption></figure>
    <figure class="dk"><img src="svg/mark-white-orange.svg" alt="סמל על רקע כהה" style="width:130px"><figcaption>סמל, על כהה</figcaption></figure>
    <figure class="dk wide"><img src="svg/horizontal-white.svg" alt="לוגו אופקי לבן" style="width:440px"><figcaption>אופקי, על כהה</figcaption></figure>
    <figure class="or wide"><img src="svg/horizontal-on-orange.svg" alt="לוגו אופקי על כתום" style="width:440px"><figcaption>על כתום: ה-1 וה-O הופכים ללבנים</figcaption></figure>
    <figure><img src="svg/horizontal-black.svg" alt="לוגו בשחור בלבד" style="width:260px"><figcaption>צבע אחד, לחותמת, פקס או רקמה זולה</figcaption></figure>
  </div>
</div></section>

<section><div class="wrap">
  <h2>מקום וגודל</h2>
  <p class="lead">לוגו צפוף נראה זול. שני כללים פשוטים שומרים עליו נקי גם כשמישהו אחר מעצב את הפלייר.</p>
  <div class="rules">
    <div class="rule"><h3>שוליים</h3><p>משאירים מסביב ללוגו מקום ריק בגובה חצי מהטבעת, מכל הצדדים. שום טקסט או תמונה לא נכנסים לשטח המקווקו.</p>
      <div class="space"><div><img src="svg/horizontal.svg" alt="הלוגו עם שטח השוליים מסביבו"></div></div></div>
    <div class="rule"><h3>גודל מינימלי</h3><p>הסמל קריא עד 16 פיקסלים, אז הוא מתאים גם לאייקון של אתר. הלוגו האופקי לא יורד מתחת ל-100 פיקסלים רוחב (25 מ"מ בדפוס).</p>
      <div class="sizes"><span><img src="svg/mark.svg" width="96" alt="">96</span><span><img src="svg/mark.svg" width="48" alt="">48</span><span><img src="svg/mark.svg" width="24" alt="">24</span><span><img src="svg/mark.svg" width="16" alt="">16</span><span><img src="svg/horizontal.svg" width="100" alt="">100</span></div></div>
  </div>
</div></section>

<section><div class="wrap">
  <h2>צבעים</h2>
  <p class="lead">שלושה צבעים, ועוד גוון בהיר לרקעים. הכתום הוא הקול של המותג, אז לא מוסיפים לידו צבעים חזקים אחרים.</p>
  <div class="colors">
    <div class="sw" style="background:{ORANGE}"><b>כתום XTRAONE</b><bdi>{ORANGE}</bdi><bdi>CMYK 0 47 95 0</bdi></div>
    <div class="sw" style="background:{INK};color:#fff"><b>שחור</b><bdi>{INK}</bdi></div>
    <div class="sw" style="background:#fff;box-shadow:inset 0 0 0 1px #ddd"><b>לבן</b><bdi>#FFFFFF</bdi></div>
    <div class="sw" style="background:{TINT}"><b>כתום בהיר</b><bdi>{TINT}</bdi> לרקעים</div>
  </div>
  <p class="note"><b>טקסט על כתום כותבים תמיד בשחור.</b> לבן על כתום לא קריא מספיק לטקסט רגיל (ניגודיות 2.3:1), ולכן לבן על כתום מופיע רק באלמנטים גדולים כמו ה-1 שבסמל. שחור על כתום עובר בקלות (8.3:1).</p>
</div></section>

<section><div class="wrap type">
  <div><h2>גופן</h2>
  <p class="lead">Rubik, בכל המשקלים, לעברית ולאנגלית. הפינות המעוגלות שלו ממשיכות את הקווים העגולים של הלוגו, והוא חינמי ב-Google Fonts, אז אפשר להשתמש בו בכל מקום: אתר, Canva, וורד.</p>
  <p style="font-size:44px;font-weight:800;line-height:1.1">כל ילד יכול להשתפר.</p>
  <p style="font-size:22px;font-weight:500;margin-top:10px">מפגש אישי כל שבוע, מאמן אחד, ועבודה על מה שבאמת חשוב לילד.</p>
  <p style="color:#555;margin-top:10px">טקסט רגיל נכתב במשקל 400, בגודל 16 עד 18, ומיושר לימין.</p></div>
  <div class="spec">
    <div><small>כותרת ראשית</small><span style="font-weight:800;font-size:28px">Rubik 800</span></div>
    <div><small>כותרת משנה</small><span style="font-weight:500;font-size:22px">Rubik 500</span></div>
    <div><small>טקסט</small><span>Rubik 400</span></div>
    <div><small>מחיר ומספרים</small><span style="font-weight:800;font-size:28px;color:{ORANGE}">₪2,600</span></div>
  </div>
</div></section>

<section><div class="wrap">
  <h2>מוכן לשימוש</h2>
  <p class="lead">כל הקבצים כאן בגודל אמיתי, להורדה בסוף העמוד. הסטורי והפוסטים נכנסים כמו שהם לאינסטגרם ולסטטוס בוואטסאפ.</p>
  <div class="apps">
    <figure class="story"><img src="png/ig-story.png" alt="סטורי: ילד אחד, מאמן אחד, אחוז אחד טוב יותר, ומפגש היכרות ב-250 שקל"><figcaption>סטורי וסטטוס, 1080×1920</figcaption></figure>
    <figure class="post"><img src="png/ig-post.png" alt="פוסט כתום: אחוז אחד טוב יותר בכל מפגש"><figcaption>פוסט, 1080×1080</figcaption></figure>
    <figure class="post"><img src="png/ig-offer.png" alt="פוסט כהה: מפגש היכרות ב-250 שקל"><figcaption>פוסט מפגש היכרות</figcaption></figure>
    <figure class="card"><img src="png/card-front.png" alt="כרטיס ביקור, חזית כתומה עם הלוגו"><figcaption>כרטיס ביקור, חזית (85×55 מ"מ)</figcaption></figure>
    <figure class="card"><img src="png/card-back.png" alt="כרטיס ביקור, גב עם שם וטלפון"><figcaption>כרטיס ביקור, גב</figcaption></figure>
  </div>
  <div class="shirts">{shirts}</div>
  <div class="rules" style="margin-top:14px">
    <div class="rule" style="display:grid;grid-template-columns:150px 1fr;gap:24px;align-items:center"><img class="stk" src="png/sticker.png" alt="מדבקה עגולה: השתפרתי היום באחוז אחד" style="width:150px;border-radius:50%">
      <div><h3>מדבקה לסוף מפגש</h3><p>הילד מקבל מדבקה אחרי כל מפגש. זה הופך את "אחוז אחד" למשהו שאפשר לאסוף, וההורים רואים את זה על המקרר.</p></div></div>
    <div class="rule" style="display:grid;grid-template-columns:110px 1fr;gap:24px;align-items:center"><img src="png/avatar.png" alt="תמונת פרופיל עגולה עם הסמל" style="width:110px;border-radius:50%">
      <div><h3>פרופיל וואטסאפ</h3><p>הסמל על כתום, ממורכז כך שגם החיתוך העגול של וואטסאפ לא נוגע בטבעת.</p></div></div>
  </div>
</div></section>

<section><div class="wrap">
  <h2>מה לא עושים</h2>
  <p class="lead">ארבע טעויות שחוזרות כשמעצבים בלי ספר מותג.</p>
  <div class="dont">
    <figure><div class="t"><img src="svg/mark.svg" alt="" style="transform:scaleX(1.45)"></div><figcaption>לא מותחים ולא מכווצים</figcaption></figure>
    <figure><div class="t"><img src="svg/mark.svg" alt="" style="transform:rotate(-24deg)"></div><figcaption>לא מסובבים</figcaption></figure>
    <figure><div class="t"><img src="svg/mark.svg" alt="" style="filter:hue-rotate(190deg) saturate(1.6)"></div><figcaption>לא מחליפים צבעים</figcaption></figure>
    <figure><div class="t" style="background:url(img/photo.jpg) center/cover"><img src="svg/horizontal.svg" alt="" style="width:80%"></div><figcaption>לא שמים על תמונה עמוסה</figcaption></figure>
  </div>
</div></section>

<section><div class="wrap">
  <h2>הורדות</h2>
  <p class="lead">קבצי SVG מתאימים לדפוס, לרקמה ולאתר בכל גודל. קבצי PNG מתאימים לוואטסאפ ולאינסטגרם.</p>
  <ul class="dl">{downloads}</ul>
</div></section>
<footer><div class="wrap">XTRAONE · אימון כדורגל אישי לילדים · <bdi>{PHONE}</bdi></div></footer>
<script>
// Inside claude.ai a plain download link does nothing, so saves go through the downloads capability there.
// Opened as a local file, window.claude is absent and the links download normally.
(function () {{
  if (!window.claude || !window.claude.use) return;
  var dl = null;
  window.claude.use("downloads").then(function (d) {{ dl = d; }}).catch(function () {{}});
  document.querySelector(".dl").addEventListener("click", function (e) {{
    var a = e.target.closest("a");
    if (!a || !dl) return;
    e.preventDefault();
    var href = a.getAttribute("href");
    fetch(href).then(function (r) {{ return r.blob(); }}).then(function (b) {{
      return dl.save({{ filename: "xtraone-" + href.split("/").pop(), data: b }});
    }}).catch(function () {{}});
  }});
}})();
</script>
</body></html>"""
    (ONE / "index.html").write_text(html, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    n = len(write_logos())
    write_apps()
    shutil.copyfile(HERE.parent / "assets" / "ran_highfive.jpg", ONE / "img" / "photo.jpg")
    guide()
    print(n, "logo files, apps and guide written")
