"""One-off: move brand/themes.py and brand/build_brand.py onto the "The One" brand kit
(logos/one/index.html): orange #F7941D, ink #111111, white, tint #FFF3E3, Rubik only.

Run:  PYTHONUTF8=1 py brand/rebrand.py      then  PYTHONUTF8=1 py brand/build_brand.py
Each replacement must match, so a second run fails loudly instead of half-applying.
"""
import sys
from pathlib import Path

HERE = Path(__file__).parent
RUBIK = "https://fonts.googleapis.com/css2?family=Rubik:wght@400;500;700;800;900&display=swap"


def apply(path, pairs, glob=()):
    s = path.read_text(encoding="utf-8")
    for old, new in pairs:
        if old not in s:
            sys.exit(f"{path.name}: not found: {old[:70]!r}")
        s = s.replace(old, new, 1)
    for old, new in glob:
        s = s.replace(old, new)
    path.write_text(s, encoding="utf-8", newline="\n")
    print("rebranded", path.name)


# ------------------------------------------------------------------ themes.py
FONT_URLS = [
    "https://fonts.googleapis.com/css2?family=Rubik+Dirt&family=Rubik:wght@400;500;700;800;900&family=Amatic+SC:wght@700&display=swap",
    "https://fonts.googleapis.com/css2?family=Karantina:wght@400;700&family=Rubik:wght@400;500;700;800;900&display=swap",
    "https://fonts.googleapis.com/css2?family=Suez+One&family=Rubik:wght@400;500;700;800;900&display=swap",
    "https://fonts.googleapis.com/css2?family=Frank+Ruhl+Libre:wght@400;500;700;900&family=Amatic+SC:wght@700&family=Rubik:wght@400;500;700;800;900&display=swap",
]

THEME_PAIRS = [
    # ---- docstring
    ("""Hebrew-first type choices:
  B1 Rubik Dirt (chalk) + Rubik + Amatic SC     B2 Karantina + Rubik
  B3 Suez One + Rubik                       B4 Rubik
  B5 Frank Ruhl Libre + Amatic SC + Rubik""",
     """All five follow the brand kit in ../logos/one/: Rubik only; orange #F7941D, ink #111111,
white, tint #FFF3E3. Each keeps its own layout idea (board, poster, tickets, chart, letter)."""),

    # ---- B1 tactics board: dark board, orange frame, chalk lines stay
    ('<radialGradient id="mR" cx=".35" cy=".3"><stop offset="0" stop-color="#FF8A8D"/><stop offset=".55" stop-color="#E5484D"/><stop offset="1" stop-color="#A8262B"/></radialGradient>',
     '<radialGradient id="mR" cx=".35" cy=".3"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".6" stop-color="#E9E9E4"/><stop offset="1" stop-color="#A9A9A2"/></radialGradient>'),
    ('<radialGradient id="mB" cx=".35" cy=".3"><stop offset="0" stop-color="#9CC2FF"/><stop offset=".55" stop-color="#3D7BE0"/><stop offset="1" stop-color="#1F4D9E"/></radialGradient>',
     '<radialGradient id="mB" cx=".35" cy=".3"><stop offset="0" stop-color="#FFE2BD"/><stop offset=".6" stop-color="#FFF3E3"/><stop offset="1" stop-color="#C9B79F"/></radialGradient>'),
    ("""<g class="notes" font-family="'Amatic SC',cursive" font-weight="700" fill="#F3F1E7" text-anchor="middle">
 <text x="466" y="406" font-size="30">היכרות</text>
 <text x="140" y="352" font-size="30">10 מפגשים</text>
 <text x="420" y="256" font-size="34" fill="#FFB95C">15 מפגשים</text>
 <text x="176" y="178" font-size="30">20 מפגשים</text>
 <text x="362" y="56" font-size="34" fill="#FFB95C">גול!</text>""",
     """<g class="notes" font-family="Rubik,sans-serif" font-weight="700" fill="#F3F1E7" text-anchor="middle">
 <text x="466" y="404" font-size="18">היכרות</text>
 <text x="140" y="350" font-size="18">10 מפגשים</text>
 <text x="420" y="254" font-size="20" fill="#F7941D">15 מפגשים</text>
 <text x="176" y="176" font-size="18">20 מפגשים</text>
 <text x="362" y="54" font-size="20" fill="#F7941D">גול!</text>"""),
    ("body{background:#1D3A2B;color:#F3F1E7;font-family:Rubik,sans-serif;font-weight:400;\n  background-image:",
     "body{background:#111111;color:#F3F1E7;font-family:Rubik,sans-serif;font-weight:400;\n  background-image:"),
    ('h1,h2{font-family:"Rubik Dirt",Rubik,sans-serif;font-weight:400}\nh1{font-size:clamp(46px,6.2vw,80px);line-height:1.02}',
     "h1,h2{font-weight:800}\nh1{font-size:clamp(42px,5.4vw,70px);line-height:1.04}"),
    (".bar{background:#163023;border-bottom:3px solid #6B4226}\n.logo{color:#F3F1E7;font-family:Rubik;font-weight:800}",
     ".bar{background:#0A0A0A;border-bottom:3px solid #F7941D}\n.logo{color:#F3F1E7}"),
    ('.greet{font-family:"Amatic SC";font-size:34px;color:#FFB95C}', ".greet{font-size:19px;color:#F7941D}"),
    ("radial-gradient(circle at 35% 30%,#FF8A8D,#E5484D 55%,#A8262B);box-shadow:0 3px 4px rgba(0,0,0,.4)}",
     "radial-gradient(circle at 35% 30%,#FFC47A,#F7941D 55%,#B9620B);box-shadow:0 3px 4px rgba(0,0,0,.4)}"),
    ('.pol figcaption{position:absolute;left:0;right:0;bottom:6px;text-align:center;color:#1D3A2B;font:700 22px/1 "Amatic SC"}',
     ".pol figcaption{position:absolute;left:0;right:0;bottom:11px;text-align:center;color:#111;font:700 14px/1 Rubik}"),
    (".board{background:#21452F;border:14px solid #6B4226;", ".board{background:#1C1C1C;border:14px solid #F7941D;"),
    ('.signs .after{font-family:"Amatic SC";font-size:30px;line-height:1.25;color:#FFB95C}',
     ".signs .after{font-size:20px;font-weight:700;line-height:1.45;color:#F7941D}"),
    ('.pillar h3{font:700 44px/1 "Amatic SC";color:#FFB95C}', ".pillar h3{font-size:28px;font-weight:800;color:#F7941D}"),
    (".flow li:nth-child(1) .seg{background:#F3F1E7}.flow li:nth-child(2) .seg{background:#6FA8FF}.flow li:nth-child(3) .seg{background:#F7941D}.flow li:nth-child(4) .seg{background:#E5484D}",
     ".flow li:nth-child(1) .seg{background:#5A5A55}.flow li:nth-child(2) .seg{background:#F3F1E7}.flow li:nth-child(3) .seg{background:#F7941D}.flow li:nth-child(4) .seg{background:#FFF3E3}"),
    ('display:grid;place-items:center;font:700 26px "Amatic SC";color:#fff;background:radial-gradient(circle at 35% 30%,#FF8A8D,#E5484D 55%,#A8262B);box-shadow:0 4px 0 rgba(0,0,0,.3)}',
     "display:grid;place-items:center;font:800 20px Rubik;color:#F3F1E7;background:transparent;border:4px solid #F3F1E7}"),
    (".steps li.done::before{background:radial-gradient(circle at 35% 30%,#9CC2FF,#3D7BE0 55%,#1F4D9E)}",
     '.steps li.done::before{content:"✓";color:#111;background:#F3F1E7}'),
    (".steps li.next::before{background:radial-gradient(circle at 35% 30%,#FFC47A,#F7941D 55%,#B9620B)}",
     ".steps li.next::before{border-color:#F7941D;color:#F7941D}"),
    ('.creds li::before{content:"✓ ";color:#FFB95C;font-weight:700}', '.creds li::before{content:"✓ ";color:#F7941D;font-weight:700}'),
    ('.tier .n b{font-family:"Rubik Dirt";font-weight:400;font-size:84px}', ".tier .n b{font-weight:900;font-size:78px}"),
    (".tier.star .n b,.tier.star h3{color:#FFB95C}", ".tier.star .n b,.tier.star h3{color:#F7941D}"),
    ('.badge{background:#F7941D;color:#1a1206;border-radius:4px;transform:rotate(-3deg);font-family:"Amatic SC";font-size:24px;padding:0 14px}',
     ".badge{background:#F7941D;color:#111;border-radius:4px;transform:rotate(-3deg);font-size:15px;padding:4px 14px}"),
    ("footer{border-top:3px solid #6B4226;color:rgba(243,241,231,.7);background:#163023}",
     "footer{border-top:3px solid #F7941D;color:rgba(243,241,231,.7);background:#0A0A0A}"),

    # ---- B2 orange poster: Karantina sizes -> Rubik sizes
    ("h1,h2,.tier .n b,.steps li::before,.pillar h3{font-family:Karantina,sans-serif;font-weight:700}\nh1{font-size:clamp(76px,11vw,168px);line-height:.84}\nh2{font-size:clamp(54px,7vw,96px);line-height:.88}\nh2.sub{font-size:clamp(40px,5vw,64px)}",
     "h1,h2,.tier .n b,.steps li::before,.pillar h3{font-weight:900;letter-spacing:-.02em}\nh1{font-size:clamp(50px,7.4vw,108px);line-height:.95}\nh2{font-size:clamp(38px,4.8vw,64px);line-height:1}\nh2.sub{font-size:clamp(28px,3.4vw,40px)}"),
    (".ticker span{font:700 40px/1.5 Karantina}", ".ticker span{font:800 24px/2.2 Rubik}"),
    (".pillar h3{font-size:72px;line-height:.9}", ".pillar h3{font-size:44px;line-height:1}"),
    (".steps li::before{content:counter(st);display:block;font-size:120px;line-height:.78;margin-bottom:6px}",
     ".steps li::before{content:counter(st);display:block;font-size:76px;line-height:.9;margin-bottom:8px}"),
    (".tier .n b{font-size:clamp(130px,13vw,170px);line-height:.72;letter-spacing:-2px}",
     ".tier .n b{font-size:clamp(88px,8.4vw,116px);line-height:.85;letter-spacing:-3px}"),
    (".badge{background:#FFF6EA;color:#000;border:4px solid #000;font:700 30px/1 Karantina;padding:6px 14px;transform:rotate(-5deg)}",
     ".badge{background:#FFF3E3;color:#000;border:4px solid #000;font:800 17px/1 Rubik;padding:8px 14px;transform:rotate(-5deg)}"),
    (".final h2{color:#F7941D;font-size:clamp(64px,9vw,120px)}", ".final h2{color:#F7941D;font-size:clamp(44px,6.4vw,84px)}"),
    ("@media (max-width:860px){.hero{min-height:88vh}.hero .row{flex-direction:column;align-items:flex-start}.ticker span{font-size:30px}}",
     "@media (max-width:860px){.hero{min-height:88vh}.hero .row{flex-direction:column;align-items:flex-start}.ticker span{font-size:19px}}"),

    # ---- B3 tickets: night pitch instead of green grass
    ('body{color:#fff;font-family:Rubik,sans-serif;background:#2F7A3A;background-image:repeating-linear-gradient(90deg,#2F7A3A 0 120px,#378544 120px 240px)}\nh1,h2,.tier .n b,summary{font-family:"Suez One",serif;font-weight:400}',
     "body{color:#fff;font-family:Rubik,sans-serif;background:#111111;background-image:repeating-linear-gradient(90deg,#111111 0 120px,#171717 120px 240px)}\nh1,h2,.tier .n b{font-weight:800}\nsummary{font-weight:700}"),
    ('.stub span{font:400 22px "Suez One";color:#10261A}', ".stub span{font:800 20px Rubik;color:#111}"),
    ('.pillar h3{font-family:"Suez One";font-weight:400;font-size:30px}', ".pillar h3{font-weight:800;font-size:28px}"),
    ('display:grid;place-items:center;font:400 20px "Suez One"}', "display:grid;place-items:center;font:800 19px Rubik}"),
    (".sign{background:rgba(15,36,24,.55);border-color:transparent}", ".sign{background:rgba(255,255,255,.07);border-color:transparent}"),

    # ---- B5 letter: Rubik letter, orange pen
    ('body{background:#E9ECEF;color:#1D2433;font-family:"Frank Ruhl Libre",serif;font-size:20px;line-height:1.75}',
     "body{background:#F4F4F1;color:#111111;font-family:Rubik,sans-serif;font-size:19px;line-height:1.75}"),
    ("h1{font-size:clamp(28px,3.6vw,40px);line-height:1.35;font-weight:700}\nh2{font-size:clamp(26px,3vw,34px);font-weight:900}",
     "h1{font-size:clamp(28px,3.4vw,38px);line-height:1.3;font-weight:800}\nh2{font-size:clamp(26px,3vw,34px);font-weight:800}"),
    (".bar,.btn,.sign,.quiz button,.pick,.tag,.badge,.dock,.greet,footer,.lead{font-family:Rubik,sans-serif}\n", ""),
    ('.logo{font-family:"Frank Ruhl Libre";font-weight:900}\n', ""),
    ('.hi{font:700 64px/1 "Amatic SC";color:#1F4FBF;margin:30px 0 14px;transform:rotate(-2deg);transform-origin:right}',
     ".hi{font:800 30px/1.1 Rubik;color:#D86F00;margin:30px 0 12px}"),
    ('.wide figcaption{font:700 30px/1.2 "Amatic SC";color:#1F4FBF;margin-top:10px}', ".wide figcaption{font-size:16px;color:#6b6b66;margin-top:10px}"),
    (".sign[aria-pressed=true]{background:#EAF0FF;border-color:#1F4FBF;color:#1F4FBF}", ".sign[aria-pressed=true]{background:#FFF3E3;border-color:#F7941D;color:#111}"),
    ('.signs .after{font:700 32px/1.25 "Amatic SC";color:#1F4FBF}', ".signs .after{font-size:20px;font-weight:700;line-height:1.45;color:#D86F00}"),
    ('.pillar h3{font:700 44px/1 "Amatic SC";color:#1F4FBF}', ".pillar h3{font-size:24px;font-weight:800;color:#D86F00}"),
    ('.steps .tag{justify-self:start;background:none;padding:0;font:700 26px/1 "Amatic SC";color:#1F4FBF}',
     ".steps .tag{justify-self:start;background:#FFF3E3;color:#8A4A00;padding:2px 10px}"),
    ('.badge{top:-34px;left:0;inset-inline-start:auto;background:none;padding:0;font:700 30px/1 "Amatic SC";color:#1F4FBF;transform:rotate(-3deg)}',
     ".badge{top:-30px;left:0;inset-inline-start:auto;background:none;padding:0;font-size:15px;font-weight:700;color:#8A4A00}"),
    ('.final h2{font:700 60px/1.1 "Amatic SC";color:#1F4FBF}', ".final h2{font-size:clamp(32px,4vw,44px);font-weight:800;color:#111}"),
    ('.final .wrap::after{content:"שלכם, רן";display:block;font:700 56px/1 "Amatic SC";color:#1F4FBF;margin-top:40px;transform:rotate(-3deg)}',
     '.final .wrap::after{content:"שלכם, רן";display:block;font:800 26px/1 Rubik;color:#D86F00;margin-top:36px}'),
    (".hi{font-size:52px}.badge{font-size:24px}}", ".hi{font-size:26px}.badge{font-size:14px}}"),
    (".tier .n span{font-size:13px;color:#626a7a;font-family:Rubik}", ".tier .n span{font-size:13px;color:#626a7a}"),
]

THEME_GLOBAL = [
    # bidi: "6–14" renders as "14–6" inside Hebrew text
    ("6–14", "6 עד 14"),
    # B1 leftovers
    ("#FFB95C", "#F7941D"), ("#1a1206", "#111"),
    # B2
    ("#FFF6EA", "#FFF3E3"),
    # B3 green -> ink and neutral greys
    ("#0F2418", "#000000"), ("#10261A", "#111111"), ("#FFFDF8", "#FFFFFF"), ("#C9D3CB", "#D9D9D4"),
    ("#6A7A6F", "#6b6b66"), ("#45564B", "#4a4a46"), ("#BFE3C6", "#FFF3E3"), ("#E3E8E4", "#E8E8E4"),
    ("rgba(16,38,26", "rgba(17,17,17"),
    # B4 navy -> ink
    ("#1A2230", "#111111"), ("#4E5868", "#4a4a46"), ("#6B7585", "#6b6b66"), ("#C9D1DB", "#D4D4CE"),
    ("#E4E8EE", "#E8E8E4"), ("#D5DBE3", "#E2E2DC"), ("#F1F3F6", "#F4F4F1"), ("#F6F8FA", "#FFF3E3"),
    ("#FFF7EE", "#FFF3E3"), ("#EEF1F5", "#EEEEEA"), ("#9AA4B2", "#9a9a94"), ("#C76A00", "#A65300"),
    ("rgba(26,34,48", "rgba(17,17,17"),
    # B5 navy and blue pen -> ink and dark orange
    ("#1D2433", "#111111"), ("#4A5263", "#4a4a46"), ("#626a7a", "#6b6b66"), ("#E4E7EC", "#E8E8E4"),
    ("#EEF0F3", "#EEEEEA"), ("#C8CDD6", "#D4D4CE"), ("#A9B0BC", "#9a9a94"), ("#B9BFCA", "#BDBDB6"),
    ("#8A91A0", "#8a8a84"), ("#1F4FBF", "#D86F00"), ("#FFF4E6", "#FFF3E3"),
    ("rgba(29,36,51", "rgba(17,17,17"),
]

# ------------------------------------------------------------------ build_brand.py
MARK = ('<svg class="mk" viewBox="-8 -8 116 116" aria-hidden="true" focusable="false">'
        '<g fill="none" stroke-width="13" stroke-linecap="round" stroke-linejoin="round">'
        '<circle cx="50" cy="50" r="38" stroke="currentColor"/>'
        '<path d="M42 38L54 30V70" style="stroke:var(--logo-accent,#F7941D)"/></g></svg>')

BUILD_PAIRS = [
    ("""<section class="final"><div class="wrap">
  <h2>""", f"""<section class="final"><div class="wrap">
  {MARK}
  <h2>"""),
    ('<meta name="description" content="אימון כדורגל אישי, אחד על אחד, שבונה לילד ביטחון עצמי, כלים מנטליים וויסות רגשי. גילאי 6–14.">',
     '<meta name="description" content="אימון כדורגל אישי, אחד על אחד, שבונה לילד ביטחון עצמי, כלים מנטליים וויסות רגשי. גילאי 6 עד 14.">'),
    ('<meta property="og:image" content="../assets/ran_highfive_sq.jpg">',
     '<meta property="og:image" content="../assets/ran_highfive_sq.jpg">\n<meta name="theme-color" content="#F7941D">'),
    (".final{text-align:center}", ".final{text-align:center}\n.final .mk{display:block;width:84px;height:84px;margin:0 auto 22px}"),
]
BUILD_GLOBAL = [("#16130e", "#111")]


if __name__ == "__main__":
    t = HERE / "themes.py"
    s = t.read_text(encoding="utf-8")
    for u in FONT_URLS:
        if u not in s:
            sys.exit(f"themes.py: font url not found: {u[:60]}")
        s = s.replace(u, RUBIK)
    t.write_text(s, encoding="utf-8", newline="\n")
    apply(t, THEME_PAIRS, THEME_GLOBAL)
    apply(HERE / "build_brand.py", BUILD_PAIRS, BUILD_GLOBAL)
