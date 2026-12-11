"""Instagram kit for XTRAONE in the "The One" brand (Rubik; orange #F7941D, ink #111, white, tint #FFF3E3).

Writes one HTML file per image to instagram/html/ (half size: feed 540x675 -> 1080x1350,
story 540x960 -> 1080x1920), plus instagram/captions.md and instagram/index.html (gallery).
Render with: bash instagram/render_ig.sh
"""
import re
from pathlib import Path

HERE = Path(__file__).parent
ROOT = HERE.parent
OUT = HERE / "html"
OUT.mkdir(exist_ok=True)

ORANGE, INK, TINT = "#F7941D", "#111111", "#FFF3E3"
PHONE = "053-3343416"

LOGO = re.search(r'<svg viewBox="-4 14 [^"]*".*?</svg>', (ROOT / "pricing/v4-progress.html").read_text(encoding="utf-8"), re.S).group(0)


def mark(cls="mk", accent=None):
    acc = f'stroke="{accent}"' if accent else 'style="stroke:var(--acc)"'
    return (f'<svg class="{cls}" viewBox="-8 -8 116 116" aria-hidden="true"><g fill="none" stroke-width="13" '
            f'stroke-linecap="round" stroke-linejoin="round"><circle cx="50" cy="50" r="38" stroke="currentColor"/>'
            f'<path d="M42 38L54 30V70" {acc}/></g></svg>')


CSS = f"""
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{background:#222}}
.s{{width:540px;position:relative;overflow:hidden;font-family:Rubik,sans-serif;direction:rtl;--acc:{ORANGE}}}
.feed{{height:675px}} .story{{height:960px}}
.or{{background:{ORANGE};color:{INK};--acc:#fff}}
.ink{{background:{INK};color:#fff}}
.wh{{background:#fff;color:{INK}}}
.ti{{background:{TINT};color:{INK}}}
.logo{{position:absolute;top:30px;right:34px;height:26px;color:inherit;display:block}}
.logo svg{{height:26px;width:auto;display:block}}
.or .logo{{--logo-accent:#fff}}
.pg{{position:absolute;bottom:30px;left:34px;font:700 15px/1 Rubik;opacity:.7;direction:ltr}}
.foot{{position:absolute;bottom:30px;right:34px;font:500 15px/1 Rubik;opacity:.75}}
h1,h2{{font-weight:900;letter-spacing:-.02em}}
.pad{{position:absolute;inset:0;padding:96px 40px 80px;display:flex;flex-direction:column}}
.big-ring{{position:absolute;border-radius:50%;border:44px solid currentColor;opacity:.12;pointer-events:none}}
.phone{{font:900 34px/1 Rubik;direction:ltr;unicode-bidi:isolate;white-space:nowrap}}
.chip{{display:inline-block;background:{INK};color:#fff;font:800 15px/1 Rubik;padding:9px 14px;border-radius:999px}}
.or .chip{{background:{INK};color:{ORANGE}}}
.ink .chip{{background:{ORANGE};color:{INK}}}
.num{{width:96px;height:96px;border-radius:50%;border:12px solid currentColor;display:grid;place-items:center;font:900 40px/1 Rubik}}
.ink .num{{border-color:{ORANGE};color:#fff}}
.photo{{position:absolute;inset:0;background-size:cover;background-position:50% 28%}}
.shade{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(17,17,17,0) 38%,rgba(17,17,17,.9) 78%)}}
.swipe{{font:700 17px/1 Rubik;display:flex;gap:10px;align-items:center}}
.swipe i{{font-style:normal;font-size:24px}}
.sticker-space{{visibility:hidden}}
"""

PAGES = []  # (file stem, kind, title-for-gallery, html body)


def page(stem, kind, theme, body, title):
    html = (f'<!DOCTYPE html><html lang="he" dir="rtl"><head><meta charset="UTF-8"><title>{title}</title>'
            '<link href="https://fonts.googleapis.com/css2?family=Rubik:wght@400;500;700;800;900&display=swap" rel="stylesheet">'
            f'<style>{CSS}</style></head><body><div class="s {kind} {theme}">'
            f'<div class="logo" role="img" aria-label="XTRAONE">{LOGO}</div>{body}</div></body></html>')
    (OUT / f"{stem}.html").write_text(html, encoding="utf-8", newline="\n")
    PAGES.append((stem, kind, title))


# ---------------------------------------------------------------- Carousel A: signs
SIGNS = [
    ("מוותר מהר כשמשהו לא מצליח", "בתרגיל שלא יוצא, אנחנו מפרקים אותו לצעדים קטנים. כל הצלחה קטנה בונה את הנכונות לנסות שוב."),
    ("נלחץ דווקא במשחקים ובמבחנים", "לומדים לנשום, להתמקד ולדבר לעצמו נכון. כלים שעובדים במגרש וגם בכיתה."),
    ("כועס על עצמו אחרי כל טעות", "טעות היא חלק מהאימון. מתרגלים מה עושים בשנייה שאחריה, ואיך חוזרים למשחק."),
    ("מתבייש לנסות מול אחרים", "באימון אחד על אחד אין קהל. שם הוא מעז, ומשם הביטחון עובר גם לקבוצה."),
    ("מאבד עניין כי לא מקבל מספיק דקות", "כשהוא מרגיש שהוא משתפר באמת, המוטיבציה חוזרת. גם בלי לחכות למאמן הקבוצה."),
]
NA = len(SIGNS) + 2
page("a1", "feed", "or", f"""
<div class="big-ring" style="width:520px;height:520px;left:-170px;bottom:-190px"></div>
<div class="pad"><div style="margin-top:auto">
 <h1 style="font-size:64px;line-height:1">5 סימנים<br>שהילד צריך<br>עוד קצת ביטחון</h1>
 <p style="font:500 21px/1.45 Rubik;margin-top:20px;max-width:400px">ואיך עובדים על כל אחד מהם באימון כדורגל אישי.</p>
 <div class="swipe" style="margin-top:34px">החליקו לסימן הראשון <i>←</i></div>
</div></div><div class="pg">1/{NA}</div>""", "קרוסלה: 5 סימנים, שקופית פתיחה")
for i, (sign, how) in enumerate(SIGNS, 1):
    theme = "ink" if i % 2 else "wh"
    page(f"a{i + 1}", "feed", theme, f"""
<div class="pad">
 <div class="num">{i}</div>
 <h2 style="font-size:46px;line-height:1.08;margin-top:34px">{sign}</h2>
 <p style="font:400 22px/1.55 Rubik;margin-top:auto;max-width:430px;opacity:.88"><b style="color:{ORANGE};font-weight:800">מה עושים: </b>{how}</p>
</div><div class="pg">{i + 1}/{NA}</div>""", f"קרוסלה: 5 סימנים, סימן {i}")
page(f"a{NA}", "feed", "or", f"""
<div class="pad" style="align-items:center;text-align:center;justify-content:center">
 {mark("mk", accent="#fff").replace('class="mk"', 'class="mk" style="width:110px;height:110px"')}
 <h2 style="font-size:46px;line-height:1.08;margin-top:26px">מזהים את הילד<br>באחד מהם?</h2>
 <p style="font:500 21px/1.5 Rubik;margin-top:16px;max-width:400px">מתחילים במפגש היכרות אחד. 250 ₪, והסכום מקוזז מכל תהליך.</p>
 <p style="font:700 18px/1 Rubik;margin-top:30px">וואטסאפ לרן</p>
 <div class="phone" style="margin-top:10px">{PHONE}</div>
</div><div class="pg">{NA}/{NA}</div>""", "קרוסלה: 5 סימנים, סיום")

# ---------------------------------------------------------------- Carousel B: one session
FLOW = [
    ("חימום וטכניקה", "כדור, שליטה וקבלת החלטות. כשהוא מרגיש שהוא משתפר, הביטחון בא אחרי."),
    ("תרגול מנטלי", "נשימה, מיקוד ודיבור פנימי. כלים פשוטים שהוא לוקח איתו גם לכיתה."),
    ("משחק ותרגילי הצלחה", "מצבים שבהם הוא מצליח, ומרגיש את זה. ככה נבנית האמונה בעצמו."),
    ("שיחה קצרה", "מה למדנו היום, ומה לוקחים הביתה עד המפגש הבא."),
]
NB = len(FLOW) + 2
page("b1", "feed", "ink", f"""
<div class="photo" style="background-image:url(../../assets/ran_highfive.jpg)"></div><div class="shade"></div>
<div class="pad"><div style="margin-top:auto">
 <span class="chip">אימון אחד על אחד</span>
 <h1 style="font-size:60px;line-height:1;margin-top:16px">מה קורה<br>במפגש אחד?</h1>
 <div class="swipe" style="margin-top:22px">ארבעה חלקים, בסדר הזה <i>←</i></div>
</div></div><div class="pg" style="color:#fff">1/{NB}</div>""", "קרוסלה: מפגש אחד, שקופית פתיחה")
for i, (t, d) in enumerate(FLOW, 1):
    bar = "".join(f'<i style="flex:1;height:10px;border-radius:9px;background:{ORANGE if k == i else "currentColor"};opacity:{1 if k == i else .15}"></i>' for k in range(1, 5))
    page(f"b{i + 1}", "feed", "ti" if i % 2 else "wh", f"""
<div class="pad">
 <div style="display:flex;gap:8px">{bar}</div>
 <p style="font:700 18px/1 Rubik;margin-top:22px;color:#A65300">חלק {i} מתוך 4</p>
 <h2 style="font-size:56px;line-height:1.02;margin-top:14px">{t}</h2>
 <p style="font:400 24px/1.5 Rubik;margin-top:auto;max-width:430px">{d}</p>
</div><div class="pg">{i + 1}/{NB}</div>""", f"קרוסלה: מפגש אחד, חלק {i}")
page(f"b{NB}", "feed", "ink", f"""
<div class="big-ring" style="width:480px;height:480px;left:-150px;top:-160px;color:{ORANGE};opacity:.25"></div>
<div class="pad"><div style="margin-top:auto">
 <h2 style="font-size:48px;line-height:1.08">וכל מפגש מוסיף<br><span style="color:{ORANGE}">אחוז אחד.</span></h2>
 <p style="font:400 21px/1.5 Rubik;margin-top:18px;max-width:420px;opacity:.85">10, 15 או 20 מפגשים, לילדים בגילאי 6 עד 14. מתחילים במפגש היכרות.</p>
 <p style="font:700 18px/1 Rubik;margin-top:30px;color:{ORANGE}">וואטסאפ לרן</p>
 <div class="phone" style="margin-top:10px">{PHONE}</div>
</div></div><div class="pg">{NB}/{NB}</div>""", "קרוסלה: מפגש אחד, סיום")

# ---------------------------------------------------------------- single posts
page("p1", "feed", "or", f"""
<div class="pad" style="justify-content:center;align-items:center;text-align:center">
 {mark("mk", accent="#fff").replace('class="mk"', 'class="mk" style="width:170px;height:170px"')}
 <h1 style="font-size:64px;line-height:1.02;margin-top:34px">אחוז אחד<br>טוב יותר.<br>בכל מפגש.</h1>
</div><div class="foot">אימון כדורגל אישי לילדים בגילאי 6 עד 14</div>""", "פוסט: הסלוגן")
page("p2", "feed", "ink", f"""
<div class="photo" style="background-image:url(../../assets/ran_highfive.jpg);background-position:50% 22%"></div><div class="shade"></div>
<div class="pad"><div style="margin-top:auto">
 <h1 style="font-size:54px;line-height:1.02">נעים מאוד,<br>אני רן.</h1>
 <p style="font:400 20px/1.5 Rubik;margin-top:14px;max-width:440px;opacity:.9">מאמן ילדים בכדורגל, אחד על אחד. תואר בחינוך עם התמחות בספורט, מאמן UEFA C, ומעל 5 שנות ניסיון עם ילדים ונוער.</p>
</div></div>""", "פוסט: הכירו את רן")
page("p3", "feed", "ink", f"""
<div class="big-ring" style="width:600px;height:600px;left:-260px;bottom:-260px;color:{ORANGE};opacity:.3"></div>
<div class="pad">
 <span class="chip" style="align-self:flex-start">איך מתחילים</span>
 <h2 style="font-size:48px;line-height:1.06;margin-top:22px">מפגש היכרות<br>אחד על אחד</h2>
 <p style="font:400 21px/1.5 Rubik;margin-top:14px;max-width:420px;opacity:.85">אני מכיר את הילד במגרש, מעריך איפה הוא עומד, ומגדיר איתו מטרות.</p>
 <div style="margin-top:auto;display:flex;align-items:flex-end;justify-content:space-between">
  <div><div style="font:900 92px/.9 Rubik;color:{ORANGE}"><bdi>250</bdi><small style="font-size:.45em;margin-right:6px">₪</small></div><p style="font:500 17px/1.3 Rubik;margin-top:8px;opacity:.85">מקוזז מכל תהליך שתבחרו</p></div>
 </div>
</div><div class="pg" style="direction:ltr;opacity:1;font-size:20px;color:#fff">{PHONE}</div>""", "פוסט: מפגש היכרות")
page("p4", "feed", "ti", f"""
<div class="pad">
 <span class="chip" style="align-self:flex-start">טיפ להורים</span>
 <h2 style="font-size:38px;line-height:1.15;margin-top:24px">אחרי משחק קשה, במקום לשאול</h2>
 <p style="font:700 30px/1.3 Rubik;margin-top:18px;text-decoration:line-through;text-decoration-thickness:3px;opacity:.45">"למה לא בעטת?"</p>
 <p style="font:700 18px/1 Rubik;margin-top:26px;color:#A65300">נסו לשאול</p>
 <p style="font:900 36px/1.25 Rubik;margin-top:10px">"מה היה הרגע שהכי נהנית ממנו היום?"</p>
 <p style="font:400 20px/1.5 Rubik;margin-top:auto;max-width:440px">ילד שמספר על רגע טוב נזכר שהוא יכול. על הטעויות עובדים באימון, לא באוטו בדרך הביתה.</p>
</div>""", "פוסט: טיפ להורים")

# ---------------------------------------------------------------- stories
page("s1", "story", "or", f"""
<div class="pad" style="padding-top:150px">
 <p style="font:700 20px/1 Rubik">שאלה להורים</p>
 <h1 style="font-size:58px;line-height:1.04;margin-top:16px">הילד שלכם<br>מוותר מהר<br>כשמשהו<br>לא מצליח?</h1>
 <div class="sticker-space" style="height:200px;margin-top:56px"></div>
 <p style="font:500 19px/1.45 Rubik;margin-top:auto">זה אחד הדברים שאני הכי אוהב לעבוד עליהם. ספרו לי בסקר.</p>
</div>""", "סטורי: סקר")
page("s2", "story", "ink", f"""
<div class="photo" style="background-image:url(../../assets/ran_highfive.jpg);background-position:50% 30%"></div>
<div class="shade" style="background:linear-gradient(180deg,rgba(17,17,17,.0) 30%,rgba(17,17,17,.94) 66%)"></div>
<div class="pad" style="padding-bottom:110px"><div style="margin-top:auto">
 <span class="chip">אימון כדורגל אישי</span>
 <h1 style="font-size:54px;line-height:1.04;margin-top:18px">ילד שמאמין בעצמו.<br><span style="color:{ORANGE}">במגרש ומחוצה לו.</span></h1>
 <p style="font:400 21px/1.5 Rubik;margin-top:16px;opacity:.9">אחד על אחד, לגילאי 6 עד 14. ביטחון עצמי, כלים מנטליים וויסות רגשי.</p>
 <div style="margin-top:26px;background:{ORANGE};color:{INK};border-radius:18px;padding:20px 22px;display:flex;justify-content:space-between;align-items:center">
  <b style="font:800 20px/1.25 Rubik">מפגש היכרות<br>250 ₪</b><span class="phone" style="font-size:30px">{PHONE}</span>
 </div>
</div></div>""", "סטורי: הצעה עם תמונה")
page("s3", "story", "ink", f"""
<div class="big-ring" style="width:620px;height:620px;right:-230px;top:-200px;color:{ORANGE};opacity:.3"></div>
<div class="pad" style="padding-top:170px">
 <h1 style="font-size:52px;line-height:1.08">שאלו את רן</h1>
 <p style="font:400 22px/1.5 Rubik;margin-top:16px;opacity:.85">מה הכי מתסכל את הילד שלכם במגרש? אענה על השאלות כאן בסטורי.</p>
 <div class="sticker-space" style="height:240px;margin-top:60px;color:#fff"></div>
 <div style="margin-top:auto;display:flex;align-items:center;gap:16px">
  <img src="../../assets/ran_face.jpg" alt="" style="width:74px;height:74px;border-radius:50%;object-fit:cover;border:4px solid {ORANGE}">
  <p style="font:500 18px/1.4 Rubik"><b style="font-weight:800">רן עזרא יצחק</b><br>מאמן UEFA C, תואר בחינוך</p>
 </div>
</div>""", "סטורי: שאלו את רן")

# ---------------------------------------------------------------- captions
TAGS = "#כדורגל #כדורגלילדים #אימוןאישי #ביטחוןעצמי #חינוך #הורות #ספורטלילדים #xtraone"
CAPTIONS = {
    "קרוסלה: 5 סימנים (a1 עד a7)": f"""הרבה הורים מספרים לי שהילד "פשוט לא מאמין בעצמו". בדרך כלל זה נראה כמו אחד מחמשת הסימנים האלה.\n\nהחדשות הטובות: כל אחד מהם הוא משהו שאפשר לאמן, בדיוק כמו בעיטה.\n\nמזהים את הילד? שלחו לי הודעה בוואטסאפ, {PHONE}, ונקבע מפגש היכרות.\n\n{TAGS}""",
    "קרוסלה: מה קורה במפגש אחד (b1 עד b6)": f"""שואלים אותי הרבה מה בעצם עושים באימון אישי. אז ככה נראה מפגש אחד, מההתחלה ועד הסוף.\n\nהכדור הוא הכלי. מה שהילד לוקח איתו הביתה זו האמונה בעצמו.\n\nלפרטים ולמפגש היכרות: {PHONE} (וואטסאפ)\n\n{TAGS}""",
    "פוסט: הסלוגן (p1)": f"""לא צריך קפיצה גדולה. צריך אחוז אחד, כל מפגש מחדש. זה מצטבר, ורואים את זה גם מחוץ למגרש.\n\n{TAGS}""",
    "פוסט: הכירו את רן (p2)": f"""נעים מאוד, אני רן 👋\nאני מאמן ילדים בגילאי 6 עד 14 בכדורגל, אחד על אחד. מה שאני באמת בונה זה ילד שמאמין בעצמו: ביטחון עצמי, כלים מנטליים וויסות רגשי.\n\nרוצים לשמוע עוד? כתבו לי בוואטסאפ, {PHONE}.\n\n{TAGS}""",
    "פוסט: מפגש היכרות (p3)": f"""הצעד הראשון הוא מפגש אחד. אני מכיר את הילד במגרש, מעריך איפה הוא עומד, ומגדירים יחד מטרות.\n250 ₪, והסכום מקוזז מכל תהליך שתבחרו.\n\nלתיאום: {PHONE} (וואטסאפ)\n\n{TAGS}""",
    "פוסט: טיפ להורים (p4)": f"""שאלה אחת בדרך הביתה יכולה לשנות את כל הערב.\nשמרו את הפוסט לפעם הבאה שהמשחק לא הלך טוב 🧡\n\n{TAGS}""",
    "סטוריז (s1 עד s3)": "s1: להוסיף מדבקת סקר באזור המסומן (כן / לפעמים). s3: להוסיף מדבקת שאלות באזור המסומן. s2: להוסיף מדבקת קישור לוואטסאפ: https://wa.me/972533343416",
}
md = ["# XTRAONE: טקסטים לאינסטגרם\n", "כל התמונות ב-exports/instagram/. מידות: פיד 1080x1350, סטורי 1080x1920.\n"]
for k, v in CAPTIONS.items():
    md.append(f"## {k}\n\n{v}\n")
(HERE / "captions.md").write_text("\n".join(md), encoding="utf-8", newline="\n")

# ---------------------------------------------------------------- gallery
def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;")


groups = [("קרוסלה: 5 סימנים", "a"), ("קרוסלה: מה קורה במפגש אחד", "b"), ("פוסטים בודדים", "p"), ("סטוריז", "s")]
cap_for = {"a": list(CAPTIONS.values())[0], "b": list(CAPTIONS.values())[1], "s": CAPTIONS["סטוריז (s1 עד s3)"]}
single_caps = dict(zip(["p1", "p2", "p3", "p4"], list(CAPTIONS.values())[2:6]))
sec = []
for title, pre in groups:
    items = [p for p in PAGES if p[0].startswith(pre)]
    imgs = "".join(f'<figure class="{k}"><img src="img/{s}.png" alt="{esc(t)}" loading="lazy"><figcaption>{s}</figcaption>'
                   + (f'<pre>{esc(single_caps[s])}</pre>' if s in single_caps else "") + "</figure>" for s, k, t in items)
    cap = f'<pre class="cap">{esc(cap_for[pre])}</pre>' if pre in cap_for else ""
    sec.append(f'<section><h2>{title}</h2>{cap}<div class="row">{imgs}</div></section>')
GAL = f"""<!DOCTYPE html><html lang="he" dir="rtl"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>XTRAONE · תכנים לאינסטגרם</title>
<meta name="claude:search" content="Instagram content kit for a one-on-one kids football coach: two carousels, four posts and three stories in Hebrew, with ready captions.">
<link href="https://fonts.googleapis.com/css2?family=Rubik:wght@400;500;700;800;900&display=swap" rel="stylesheet">
<style>
body{{margin:0;font-family:Rubik,sans-serif;background:#F4F4F1;color:#111}}
header{{background:#111;color:#fff;padding:28px clamp(18px,4vw,48px)}}
header .lg{{height:28px;color:#fff}} header .lg svg{{height:28px;width:auto}}
header h1{{font-size:clamp(28px,4vw,44px);margin:18px 0 6px}} header p{{opacity:.75;max-width:640px;line-height:1.5}}
section{{padding:28px clamp(18px,4vw,48px)}}
h2{{font-size:24px;margin:0 0 12px}}
.row{{display:flex;gap:14px;overflow-x:auto;padding-bottom:12px;scroll-snap-type:x mandatory}}
figure{{margin:0;flex:0 0 auto;scroll-snap-align:start}}
figure.feed img{{width:260px;height:325px}} figure.story img{{width:200px;height:356px}}
figure img{{display:block;border-radius:10px;box-shadow:0 6px 18px rgba(0,0,0,.12);background:#ddd}}
figcaption{{font-size:13px;color:#5c5c57;margin-top:6px;direction:ltr;text-align:right}}
pre{{white-space:pre-wrap;font:15px/1.6 Rubik;background:#fff;border:1px solid #E8E8E4;border-radius:10px;padding:14px 16px;max-width:640px;margin:0 0 14px}}
figure pre{{width:260px;font-size:13px;margin-top:8px}}
</style></head><body>
<header><div class="lg" role="img" aria-label="XTRAONE">{LOGO}</div><h1>תכנים לאינסטגרם</h1>
<p>שתי קרוסלות, ארבעה פוסטים ושלושה סטוריז, עם טקסט מוכן לכל אחד. פיד 1080x1350, סטורי 1080x1920. לחיצה ארוכה על תמונה שומרת אותה.</p></header>
{''.join(sec)}
</body></html>"""
(HERE / "index.html").write_text(GAL, encoding="utf-8", newline="\n")
print("wrote", len(PAGES), "pages")
