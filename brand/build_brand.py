"""Build the 5 XTRAONE brand pages (עמודי תדמית) from one shared copy + 5 themes.

Run:  PYTHONUTF8=1 py brand/build_brand.py
Writes brand/b1-tactics.html ... brand/b5-letter.html
Each theme pairs with the same-numbered price page in ../pricing/.

The page is written in Ran's own voice: he sends the link to a parent right
after a phone call. Add the child's name to the link to personalise it:
  b2-poster.html#נועם   or   b2-poster.html?name=נועם
"""
import json
from pathlib import Path
from urllib.parse import quote

HERE = Path(__file__).parent
PHONE = "053-3434416"
WA_BASE = "https://wa.me/972533434416"
WA = WA_BASE + "?text=" + quote("היי רן, אשמח לקבוע מפגש היכרות")

BALL = """<svg width="0" height="0" style="position:absolute" aria-hidden="true"><symbol id="ball" viewBox="0 0 24 24"><circle cx="12" cy="12" r="11" fill="#F7941D"/><path d="M12 6.8l4.2 3-1.6 5h-5.2l-1.6-5z" fill="currentColor"/><path d="M12 1v5.8M16.2 9.8l5.6-1.6M14.6 14.8l3.4 5M9.4 14.8l-3.4 5M7.8 9.8L2.2 8.2" stroke="currentColor" stroke-width="1.3"/></symbol></svg>"""
LOGO = '<a class="logo" href="#top" aria-label="XTRAONE"><svg viewBox="-4 14 526.2 94" aria-hidden="true" focusable="false"><g transform="translate(0 16.65) scale(0.8820)"><g fill="none" stroke-width="13" stroke-linecap="round" stroke-linejoin="round"><circle cx="50" cy="50" r="38" stroke="currentColor"/><path d="M42 38L54 30V70" style="stroke:var(--logo-accent,#F7941D)"/></g></g><g transform="translate(118.20 0)"><g fill="none" stroke="currentColor" stroke-width="13" stroke-linecap="round" stroke-linejoin="round"><path d="M6.5 46.5L46.5 93.5M46.5 46.5L6.5 93.5M73.5 28V82Q73.5 93.5 85.5 93.5H90.5M65.5 46.5H91.5M110.5 46.5V93.5M110.5 68Q110.5 46.5 134.5 46.5M200.5 70.0A23.5 23.5 0 1 0 153.5 70.0A23.5 23.5 0 1 0 200.5 70.0M200.5 46.5V93.5M285.5 46.5V93.5M285.5 93.5V70.0A21 23.5 0 0 1 327.5 70.0V93.5M347.5 70.0H393.5A23.5 23.5 0 1 0 386.5 87"/><path d="M266.5 70.0A23.5 23.5 0 1 0 219.5 70.0A23.5 23.5 0 1 0 266.5 70.0" style="stroke:var(--logo-accent,#F7941D)"/></g></g></svg></a>'

SIGNS = [
    "מוותר מהר כשמשהו לא מצליח",
    "נלחץ דווקא במשחקים ובמבחנים",
    "כועס על עצמו אחרי כל טעות",
    "מאבד עניין כי לא מקבל מספיק דקות",
    "מתבייש לנסות מול אחרים",
    "מתקשה להתרכז לאורך זמן",
]
PILLARS = [
    ("מקצועי", "טכניקה, שליטה בכדור וקבלת החלטות. כשהילד מרגיש שהוא באמת משתפר, הביטחון בא אחרי."),
    ("מנטלי", "נשימה, מיקוד ודיבור פנימי. כלים פשוטים שהוא לומד במגרש ולוקח איתו לכיתה."),
    ("רגשי", "מה עושים עם טעות, תסכול ולחץ. ויסות רגשי שנבנה מפגש אחרי מפגש."),
]
# A session, in order. Widths are proportions for the visual, not minutes.
FLOW = [
    ("חימום וטכניקה", "כדור, שליטה וקבלת החלטות", 26),
    ("תרגול מנטלי", "נשימה, מיקוד ודיבור פנימי", 24),
    ("משחק ותרגילי הצלחה", "מצבים שבהם הוא מצליח, ומרגיש את זה", 34),
    ("שיחה קצרה", "מה למדנו היום ומה לוקחים הביתה", 16),
]
STEPS = [
    ("דיברנו בטלפון", "סיפרתם לי על הילד, ואני סיפרתי איך אני עובד.", "done"),
    ("מפגש היכרות", "אני מכיר את הילד במגרש, מעריך איפה הוא עומד ומגדיר איתו מטרות. 250 ₪, מקוזז מהתהליך.", "next"),
    ("תהליך אישי", "10, 15 או 20 מפגשים, אחד על אחד, במגרש או ליד הבית.", ""),
    ("סיכום איתכם", "מה השתנה, מה הילד לוקח הלאה ואיך ממשיכים לתמוך בבית.", ""),
]
TIERS = [
    ("בניית יסודות", 10, "2,600", "260", "ביטחון בסיסי, הרגלי אימון וכלים ראשונים.", False),
    ("תהליך התפתחות", 15, "3,450", "230", "הזמן שלוקח לכלים להפוך לטבע. כולל שיחת עדכון באמצע.", True),
    ("תהליך עומק", 20, "4,200", "210", "ליווי לאורך עונה, מפגש הדרכה להורים במתנה וסיכום כתוב.", False),
]
QUIZ = [  # (parent's answer, recommended number of sessions)
    ("להתחיל ולבנות ביטחון בסיסי", 10),
    ("שהכלים יהפכו להרגל אצלו", 15),
    ("ליווי צמוד לאורך כל העונה", 20),
]
QUIZ_WHY = {
    10: "בניית יסודות, 10 מפגשים. מספיק כדי להתחיל לראות שינוי ולבנות הרגלי אימון.",
    15: "תהליך התפתחות, 15 מפגשים. זה הזמן שלוקח לכלים להפוך לטבע, ולכן רוב ההורים בוחרים בו.",
    20: "תהליך עומק, 20 מפגשים. ליווי לאורך עונה, כולל מפגש הדרכה להורים וסיכום כתוב.",
}
FAQ = [
    ("הילד שלי לא שחקן טוב במיוחד. זה מתאים לו?", "בהחלט. אני לא מחפש כישרון, אני עובד עם הילד מהנקודה שבה הוא נמצא. חלק מהילדים שאני מאמן לא משחקים בקבוצה בכלל."),
    ("לאילו גילאים זה מתאים?", "לילדים בגילאי 6 עד 14."),
    ("איפה מתאמנים?", "במגרש כדורגל, ואפשר גם לידכם בבית בתיאום מראש."),
    ("כמה זמן נמשך מפגש?", "[לאשר עם רן: 45 או 60 דקות]"),
    ("זה טיפול רגשי?", "לא. זה אימון חינוכי וספורטיבי שמשלב כלים מנטליים ורגשיים. אם אראה שהילד צריך ליווי טיפולי, אגיד לכם את זה בכנות."),
    ("אפשר לשלם בתשלומים?", "כן, אפשר לפרוס עד 12 תשלומים."),
    ("מה אם צריך לבטל מפגש?", "אפשר לשנות מועד עד 24 שעות לפני המפגש, בלי עלות."),
]


def money(n):
    return f'<span class="amt"><small>₪</small>{n}</span>'


# "From the pitch": real footage from Ran's training on 28 Nov 2026 (cut by ../assets/make_field_media.sh).
# (name, kind, description for screen readers, caption in Ran's voice)
SHOTS = [
    ("field_play", "video", "רן מכדרר לצד ילד במגרש, ועוד ילדים רצים סביבם",
     "כדרור ביחד. אני משחק עם הילדים, לא רק מסביר להם."),
    ("field_talk", "img", "רן כורע במעגל עם חמישה ילדים שיושבים על המגרש ומקשיבים",
     "השיחה בסוף האימון: מה הצליח היום, ומה לוקחים הביתה."),
    ("field_game", "video", "רן מכניס כדור למשחק, והילדים סביבו מחכים לו",
     "מכניס כדור למשחק, וכל אחד מקבל את התור שלו."),
]
PAUSE = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 5h3.5v14H7zM13.5 5H17v14h-3.5z" fill="currentColor"/></svg>'
PLAY = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5v14l11-7z" fill="currentColor"/></svg>'


def shot(name, kind, alt, cap):
    src = f"../assets/{name}"
    if kind == "img":
        media = f'<img src="{src}.jpg" alt="{alt}" width="576" height="720" loading="lazy">'
    else:
        media = (f'<video src="{src}.mp4" poster="{src}.jpg" muted loop playsinline preload="none" '
                 f'width="576" height="720" aria-label="{alt}"></video>'
                 f'<button class="vp" type="button" aria-pressed="false" aria-label="הפעלת הסרטון">'
                 f'<span class="on">{PAUSE}</span><span class="off">{PLAY}</span></button>')
    return f'<figure class="shot">{media}<figcaption>{cap}</figcaption></figure>'


def sections(t):
    """Common page body. `t` is the theme dict (hero, optional titles, extras)."""
    signs = "".join(f'<li><button type="button" class="sign" aria-pressed="false">{s}</button></li>' for s in SIGNS)
    pillars = "".join(f'<div class="pillar"><h3>{h}</h3><p>{p}</p></div>' for h, p in PILLARS)
    flow = "".join(
        f'<li style="--w:{w}"><span class="seg" aria-hidden="true"></span><h3>{h}</h3><p>{p}</p></li>'
        for h, p, w in FLOW)
    steps = "".join(
        f'<li class="{s}">{"<span class=tag>✓ כבר עשינו</span>" if s == "done" else ""}'
        f'{"<span class=tag>השלב הבא</span>" if s == "next" else ""}<h3>{h}</h3><p>{p}</p></li>'
        for h, p, s in STEPS)
    tiers = "".join(
        f'<div class="tier{" star" if star else ""}" data-n="{n}" tabindex="-1">'
        f'{"<span class=badge>הכי נבחר</span>" if star else ""}'
        f'<div class="n"><b>{n}</b><span>מפגשים</span></div>'
        f'<div class="body"><h3>{name}</h3><p>{desc}</p></div>'
        f'<div class="cost">{money(price)}<div class="per"><bdi>₪{per}</bdi> למפגש</div>'
        f'<a class="pick" data-plan="{name} ({n} מפגשים)" href="{WA}">אני רוצה את המסלול הזה</a></div>'
        f'{t.get("tier_extra", "")}</div>'
        for name, n, price, per, desc, star in TIERS)
    quiz = "".join(f'<button type="button" data-rec="{n}" aria-pressed="false">{label}</button>' for label, n in QUIZ)
    faq = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in FAQ)
    proof = "".join(
        '<figure class="quote placeholder"><blockquote>מקום להמלצה של הורה. ציטוט קצר עם שם פרטי וגיל הילד.</blockquote>'
        '<figcaption>[שם ההורה], [אמא/אבא] של [שם], [גיל]</figcaption></figure>' for _ in range(3))
    shots = "".join(shot(*s) for s in SHOTS)
    hero = t['hero'].replace('%WA%', WA).replace('%PHONE%', PHONE)
    return f"""
{BALL}
<header class="bar"><div class="wrap">{LOGO}<nav><a href="#method">איך אני עובד</a><a href="#coach">עליי</a><a href="#prices">מסלולים</a><a href="#faq">שאלות</a></nav><a class="btn small" data-wa href="{WA}">וואטסאפ</a></div></header>
<main id="top">
{hero}
{t.get('after_hero', '')}
<section class="signs"><div class="wrap">
  <h2>{t.get('signs_title', 'מה מהדברים האלה מוכר לכם?')}</h2>
  <p class="lead">סמנו מה שמתאים לילד, וזה יצורף להודעה שתשלחו לי.</p>
  <ul>{signs}</ul>
  <p class="after" aria-live="polite">אלה לא בעיות של כדורגל. אלה רגעים שבהם ילד צריך כלים, והמגרש הוא המקום הכי טבעי ללמוד אותם.</p>
</div></section>
<section class="method" id="method"><div class="wrap">
  <h2>{t.get('method_title', 'שלושה דברים שאני בונה בכל ילד')}</h2>
  <div class="pillars">{pillars}</div>
  <h2 class="sub">ככה נראה מפגש</h2>
  <ol class="flow">{flow}</ol>
</div></section>
<section class="field" aria-labelledby="field-h"><div class="wrap">
  <h2 id="field-h">{t.get('field_title', 'מהמגרש')}</h2>
  <p class="lead">כמה רגעים מאימון שלי, נובמבר 2026.</p>
  <div class="shots">{shots}</div>
</div></section>
<section class="steps"><div class="wrap">
  <h2>{t.get('steps_title', 'איפה אנחנו בתהליך')}</h2>
  <ol>{steps}</ol>
</div></section>
<section class="coach" id="coach"><div class="wrap">
  <img src="../assets/ran_face.jpg" alt="רן עזרא יצחק" width="400" height="400" loading="lazy">
  <div>
    <h2>{t.get('coach_title', 'קצת עליי')}</h2>
    <p>אני רן, בן 27, מאמן כדורגל ומחנך. כבר יותר מחמש שנים אני מאמן ילדים ונוער, ואני מאמין שכל ילד יכול להשתפר באחוז אחד בכל מפגש. האחוזים האלה מצטברים לביטחון אמיתי, במגרש ומחוצה לו.</p>
    <ul class="creds"><li>תואר ראשון בחינוך עם התמחות בספורט (וינגייט)</li><li>מאמן מוסמך UEFA C</li><li>מעל 5 שנות ניסיון עם ילדים ונוער</li></ul>
  </div>
</div></section>
<section class="proof"><div class="wrap">
  <h2>מה ההורים אומרים</h2>
  <div class="quotes">{proof}</div>
</div></section>
<section class="prices" id="prices"><div class="wrap">
  <h2>{t.get('prices_title', 'המסלולים')}</h2>
  <p class="start">מתחילים במפגש היכרות ב-<bdi>₪250</bdi>. הסכום מקוזז מכל תהליך שתבחרו.</p>
  <div class="quiz" role="group" aria-labelledby="quiz-q">
    <p id="quiz-q">מה הכי חשוב לכם עכשיו?</p>
    <div class="opts">{quiz}</div>
    <p class="rec" aria-live="polite"></p>
  </div>
  <div class="tiers">{tiers}</div>
  <p class="fine">אפשר לפרוס עד 12 תשלומים. התהליך משולם מראש. התנאים המלאים נשלחים עם ההרשמה.</p>
</div></section>
<section class="faq" id="faq"><div class="wrap">
  <h2>שאלות שהורים שואלים אותי</h2>
  {faq}
</div></section>
<section class="final"><div class="wrap">
  <svg class="mk" viewBox="-8 -8 116 116" aria-hidden="true" focusable="false"><g fill="none" stroke-width="13" stroke-linecap="round" stroke-linejoin="round"><circle cx="50" cy="50" r="38" stroke="currentColor"/><path d="M42 38L54 30V70" style="stroke:var(--logo-accent,#F7941D)"/></g></svg>
  <h2>{t.get('final_title', 'קובעים מפגש היכרות?')}</h2>
  <p>שלחו לי הודעה ונמצא מועד שמתאים לכם. אני עונה עוד היום.</p>
  <a class="btn" data-wa href="{WA}">לקבוע מפגש היכרות בוואטסאפ</a>
  <p class="tel">או בטלפון: <a href="tel:+972533434416" dir="ltr">{PHONE}</a></p>
</div></section>
</main>
<footer><div class="wrap">{LOGO}<span>אחוז אחד טוב יותר, בכל מפגש.</span></div></footer>
<a class="dock" data-wa href="{WA}">לקבוע מפגש היכרות</a>
<script>{JS.replace('%WHY%', json.dumps(QUIZ_WHY, ensure_ascii=False)).replace('%WA%', WA_BASE)}
{t.get('js', '')}</script>
"""


# One state builds every WhatsApp link:
#   name  - the child's name from #name or ?name= (Ran adds it before sending)
#   plan  - the tier chosen by the quiz or a tier button
#   signs - the situations the parent ticked
# Themes listen for the "plan" event (detail = sessions) to sync their visuals.
JS = r"""
{
  const WHY = %WHY%, WA = '%WA%';
  const S = {name: '', plan: '', signs: []};
  try {
    const q = new URLSearchParams(location.search).get('name');
    const h = decodeURIComponent(location.hash.slice(1));
    const n = (q || h || '').replace(/[-_]/g, ' ').trim();
    if (n && n.length < 30 && !document.getElementById(n) && !/^[a-z]+$/.test(n)) S.name = n;
  } catch (e) {}
  const msg = () => {
    let t = 'היי רן, ' + (S.name ? `כאן ההורים של ${S.name}. ` : '');
    t += S.plan ? `נשמח לקבוע מפגש היכרות, ומתעניינים במסלול ${S.plan}.` : 'נשמח לקבוע מפגש היכרות.';
    if (S.signs.length) t += ` מה שמוכר לנו: ${S.signs.join(', ')}.`;
    return WA + '?text=' + encodeURIComponent(t);
  };
  const sync = () => document.querySelectorAll('[data-wa]').forEach(a => a.href = msg());
  document.querySelectorAll('[data-wa], .pick').forEach(a => { a.target = '_blank'; a.rel = 'noopener'; });
  if (S.name) document.querySelectorAll('.greet').forEach(g => { g.textContent = `להורים של ${S.name}`; g.hidden = false; });

  document.querySelectorAll('.sign').forEach(b => b.addEventListener('click', () => {
    const on = b.getAttribute('aria-pressed') !== 'true';
    b.setAttribute('aria-pressed', on);
    S.signs = [...document.querySelectorAll('.sign[aria-pressed=true]')].map(x => x.textContent);
    const after = document.querySelector('.signs .after');
    after.dataset.n = S.signs.length;
    after.textContent = S.signs.length
      ? `סימנתם ${S.signs.length}. על בדיוק הדברים האלה אני עובד עם ילדים, והם יצורפו להודעה שלכם.`
      : 'אלה לא בעיות של כדורגל. אלה רגעים שבהם ילד צריך כלים, והמגרש הוא המקום הכי טבעי ללמוד אותם.';
    sync();
  }));

  const tiers = [...document.querySelectorAll('.tier')];
  const rec = document.querySelector('.quiz .rec');
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const choose = (n, scroll) => {
    tiers.forEach(t => t.classList.toggle('chosen', t.dataset.n == n));
    const t = tiers.find(t => t.dataset.n == n);
    S.plan = t.querySelector('.pick').dataset.plan;
    document.querySelectorAll('.quiz button').forEach(x => x.setAttribute('aria-pressed', x.dataset.rec == n));
    rec.textContent = 'ההמלצה שלי: ' + WHY[n];
    sync();
    document.dispatchEvent(new CustomEvent('plan', {detail: +n}));
    if (scroll) { t.scrollIntoView({behavior: reduce ? 'auto' : 'smooth', block: 'center'}); t.focus({preventScroll: true}); }
  };
  window.choosePlan = choose;
  document.querySelectorAll('.quiz button').forEach(b => b.addEventListener('click', () => choose(b.dataset.rec, true)));
  document.querySelectorAll('.pick').forEach(a => {
    a.addEventListener('click', () => { choose(a.closest('.tier').dataset.n, false); a.href = msg(); });
  });

  // Field clips: play while on screen; never autoplay with reduced motion; a manual pause sticks.
  document.querySelectorAll('.shot video').forEach(v => {
    const b = v.nextElementSibling;
    let held = reduce, seen = false;
    const set = () => b.setAttribute('aria-pressed', !v.paused);
    const go = () => { const p = v.play(); if (p) p.catch(() => {}); };
    v.addEventListener('play', set); v.addEventListener('pause', set);
    b.addEventListener('click', () => { if (v.paused) { held = false; go(); } else { held = true; v.pause(); } });
    new IntersectionObserver(([e]) => {
      seen = e.isIntersecting;
      if (seen && !held) go(); else if (!seen) v.pause();
    }, {threshold: .5}).observe(v);
  });

  const hero = document.querySelector('.hero'), dock = document.querySelector('.dock');
  const io = new IntersectionObserver(([e]) => dock.classList.toggle('show', !e.isIntersecting));
  io.observe(hero);
  sync();
}
"""


def page(t):
    return f"""<!DOCTYPE html>
<html lang="he" dir="rtl">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>XTRAONE · רן עזרא יצחק · אימון כדורגל אישי לילדים</title>
<meta name="description" content="אימון כדורגל אישי, אחד על אחד, שבונה לילד ביטחון עצמי, כלים מנטליים וויסות רגשי. גילאי 6 עד 14.">
<meta property="og:title" content="XTRAONE · אימון כדורגל אישי לילדים">
<meta property="og:description" content="ביטחון עצמי, כלים מנטליים וויסות רגשי, דרך כדורגל. עם רן עזרא יצחק.">
<meta property="og:image" content="../assets/ran_highfive_sq.jpg">
<meta name="theme-color" content="#F7941D">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="{t['fonts']}" rel="stylesheet">
<style>
{BASE_CSS}
{t['css']}
</style>
</head>
<body class="{t['slug']}">
{sections(t)}
</body>
</html>
"""


# Layout skeleton + Hebrew typesetting shared by all themes.
# Themes own colour, type and decoration.
BASE_CSS = """
*{box-sizing:border-box;margin:0;padding:0;min-width:0}
html{scroll-behavior:smooth;scroll-padding-top:80px;-webkit-text-size-adjust:100%}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}*,*::before,*::after{animation-duration:.01ms!important;animation-iteration-count:1!important;transition-duration:.01ms!important}}
body{font-size:18px;line-height:1.7;-webkit-font-smoothing:antialiased;overflow-x:clip;font-kerning:normal}
h1,h2,h3{line-height:1.15;text-wrap:balance;font-weight:700}
p,li,blockquote{text-wrap:pretty}
img{max-width:100%;height:auto;display:block}
a{color:inherit}
button{font:inherit;color:inherit}
[hidden]{display:none!important}
.wrap{max-width:1140px;margin:0 auto;padding:0 24px}
section{padding:96px 0}
h2{font-size:clamp(30px,4vw,46px);margin-bottom:24px}
h2.sub{margin-top:72px;font-size:clamp(24px,2.8vw,32px)}
.lead{margin:-12px 0 22px;opacity:.8}
.bar{position:sticky;top:0;z-index:10}
.bar .wrap{display:flex;align-items:center;gap:28px;height:68px}
.bar nav{display:flex;gap:24px;margin-inline-start:auto;font-size:16px}
.bar nav a{text-decoration:none}
.logo{display:inline-flex;align-items:center;direction:ltr;text-decoration:none;font-size:26px;line-height:1;font-weight:800}
.logo svg{height:1.25em;width:auto;display:block}
.btn{display:inline-block;text-decoration:none;font-weight:700;padding:16px 30px;border-radius:999px;font-size:18px;line-height:1.2}
.btn.small{padding:9px 18px;font-size:15px}
a:focus-visible,button:focus-visible,summary:focus-visible{outline:3px solid #F7941D;outline-offset:3px}
.greet{display:inline-block;font-weight:700;margin-bottom:14px}
.amt{direction:ltr;unicode-bidi:isolate;white-space:nowrap;display:inline-block}
.amt small{font-size:.55em;margin-left:2px;vertical-align:.15em}
/* signs: toggles */
.signs ul{list-style:none;display:flex;flex-wrap:wrap;gap:12px;max-width:900px}
.sign{cursor:pointer;border:2px solid currentColor;background:transparent;border-radius:999px;padding:10px 20px;font-size:17px;text-align:start;line-height:1.35;min-height:44px}
.sign[aria-pressed=true]{background:#F7941D;border-color:#F7941D;color:#111}
.sign[aria-pressed=true]::before{content:"✓ "}
.signs .after{margin-top:26px;max-width:680px;font-weight:500}
/* pillars + session flow */
.pillars{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:28px}
.pillar p{margin-top:8px}
.flow{list-style:none;display:flex;gap:6px}
.flow li{flex:var(--w) 1 0}
.flow .seg{display:block;height:18px;border-radius:4px;margin-bottom:14px}
.flow h3{font-size:19px}
.flow p{font-size:15.5px;margin-top:4px;opacity:.8;padding-inline-end:10px}
/* from the pitch */
.shots{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:22px}
.shot{position:relative}
.shot video,.shot img{display:block;width:100%;height:auto;aspect-ratio:4/5;object-fit:cover;background:rgba(127,127,127,.25)}
.shot figcaption{margin-top:12px;font-size:16px;line-height:1.5}
.vp{position:absolute;top:12px;left:12px;width:44px;height:44px;border:0;border-radius:50%;background:rgba(17,17,17,.6);color:#fff;cursor:pointer;display:grid;place-items:center}
.vp svg{width:20px;height:20px;display:block}
.vp .on,.vp[aria-pressed=true] .off{display:none}
.vp[aria-pressed=true] .on{display:block}
/* steps */
.steps ol{list-style:none;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:24px;counter-reset:st}
.steps li{counter-increment:st;position:relative}
.steps .tag{display:inline-block;font-size:13px;font-weight:700;padding:2px 10px;border-radius:999px;margin-bottom:8px}
.steps p{font-size:16px;margin-top:6px}
/* coach */
.coach .wrap{display:grid;grid-template-columns:240px minmax(0,1fr);gap:48px;align-items:center}
.coach img{width:240px;height:240px;object-fit:cover}
.coach p{max-width:620px}
.creds{list-style:none;margin-top:18px;display:grid;gap:6px}
.quotes{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px}
.quote.placeholder{border:2px dashed currentColor;opacity:.6;padding:22px;font-size:16px;border-radius:8px}
.quote figcaption{margin-top:10px;font-size:14px}
/* prices */
.quiz{margin:30px 0 8px}
.quiz #quiz-q{font-weight:700;margin-bottom:10px}
.quiz .opts{display:flex;flex-wrap:wrap;gap:10px}
.quiz button{font-size:16px;background:transparent;border:2px solid currentColor;border-radius:999px;padding:9px 18px;cursor:pointer;min-height:44px}
.quiz button:hover,.quiz button[aria-pressed=true]{background:#F7941D;border-color:#F7941D;color:#111}
.quiz .rec{min-height:1.7em;margin-top:12px;font-weight:600}
.tiers{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px;margin-top:20px;align-items:stretch}
.tier{position:relative;padding:28px 24px;display:flex;flex-direction:column;transition:transform .25s,box-shadow .25s}
.tier:focus{outline:none}
.tier .n b{display:block;font-size:72px;line-height:.9}
.tier .n span{font-size:15px}
.tier h3{margin-top:12px;font-size:24px}
.tier .body p{font-size:16px;margin:6px 0 18px}
.tier .cost{margin-top:auto}
.tier .amt{font-size:36px;font-weight:800}
.tier .per{font-size:14px;opacity:.8}
.tier.chosen{transform:translateY(-6px);box-shadow:0 0 0 4px #F7941D,0 18px 36px rgba(0,0,0,.2)}
.badge{position:absolute;top:-14px;inset-inline-start:24px;padding:4px 14px;font-size:14px;font-weight:700;z-index:2}
.pick{display:block;margin-top:18px;text-align:center;font-weight:700;font-size:15px;padding:11px 12px;border:2px solid currentColor;border-radius:999px;text-decoration:none}
.pick:hover{background:#F7941D;border-color:#F7941D;color:#111}
.prices .fine{margin-top:24px;font-size:14px;opacity:.8}
/* faq */
.faq details{padding:18px 0;max-width:800px}
.faq summary{cursor:pointer;font-weight:700;list-style:none;display:flex;justify-content:space-between;gap:16px}
.faq summary::-webkit-details-marker{display:none}
.faq summary::after{content:"+";font-weight:400;font-size:1.3em;line-height:1}
.faq details[open] summary::after{content:"−"}
.faq details p{margin-top:8px;max-width:700px}
.final{text-align:center}
.final .mk{display:block;width:84px;height:84px;margin:0 auto 22px}
.final p{margin:0 auto 28px;max-width:540px}
.final .tel{margin-top:20px;font-size:17px}
.final .tel a{font-weight:700;text-decoration:none;white-space:nowrap}
footer .wrap{display:flex;justify-content:space-between;align-items:center;gap:16px;padding:30px 24px;font-size:15px}
.dock{display:none}
@media (max-width:860px){
  body{font-size:17px}
  section{padding:68px 0}
  .bar nav{display:none}
  .bar .btn.small{margin-inline-start:auto}
  .pillars,.quotes,.tiers{grid-template-columns:minmax(0,1fr)}
  .steps ol{grid-template-columns:minmax(0,1fr) minmax(0,1fr)}
  .flow{flex-direction:column;gap:18px}
  .flow li{display:grid;grid-template-columns:14px minmax(0,1fr);column-gap:14px}
  .flow .seg{grid-row:span 2;width:14px;height:auto;margin:0}
  .coach .wrap{grid-template-columns:minmax(0,1fr);gap:24px}
  .coach img{width:150px;height:150px}
  .tier.star{order:-1}
  .shots{grid-template-columns:none;grid-auto-flow:column;grid-auto-columns:78%;gap:14px;overflow-x:auto;scroll-snap-type:x mandatory;margin-inline:-24px;padding:0 24px 8px;scroll-padding-inline:24px}
  .shot{scroll-snap-align:start}
  .dock{display:block;position:fixed;bottom:12px;left:12px;right:12px;z-index:20;text-align:center;font-weight:800;padding:15px;border-radius:14px;background:#25D366;color:#06260f;text-decoration:none;box-shadow:0 8px 24px rgba(0,0,0,.25);transform:translateY(150%);transition:transform .3s}
  .dock.show{transform:none}
  footer{padding-bottom:84px}
}
@media (max-width:480px){.steps ol{grid-template-columns:minmax(0,1fr)}h2{font-size:30px}}
"""

from themes import THEMES  # noqa: E402  (themes live next to this file)

if __name__ == "__main__":
    for t in THEMES:
        out = HERE / f"{t['slug']}.html"
        out.write_text(page(t), encoding="utf-8", newline="\n")
        print("wrote", out.name)
