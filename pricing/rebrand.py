"""One-off: move pricing/v1..v5 onto the "The One" brand kit (Rubik only; orange #F7941D,
ink #111111, white, tint #FFF3E3). Run: PYTHONUTF8=1 py pricing/rebrand.py
Each exact replacement must match, so a second run stops instead of half-applying."""
import re
import sys
from pathlib import Path

HERE = Path(__file__).parent
RUBIK = '<link href="https://fonts.googleapis.com/css2?family=Rubik:wght@400;500;700;800;900&display=swap" rel="stylesheet">'
BALL = re.compile(r'<svg width="0" height="0" style="position:absolute">\s*<symbol id="ball".*?</svg>\n', re.S)

COMMON = [("6–14", "6 עד 14")]

PAGES = {
    "v1-tactics.html": ([
        ("--board:#1E3A2B; --board-2:#24452f;", "--board:#141414; --board-2:#1E1E1E;"),
        ("--magnet-red:#E5484D; --magnet-blue:#3E8EDE;", "--magnet-red:#F3F1E7; --magnet-blue:#FFF3E3;"),
        ("html,body{background:#0d1a13}", "html,body{background:#000}"),
        ("border:14px solid #5b3a21; /* wooden frame */", "border:14px solid #F7941D; /* brand-orange frame */"),
        ("box-shadow:inset 0 0 0 3px #3d2614,", "box-shadow:inset 0 0 0 3px #B9620B,"),
        ('.chalk{font-family:"Playpen Sans Hebrew",cursive}\n', ""),
        ('h1{font:800 40px/1.15 "Playpen Sans Hebrew";', "h1{font:800 42px/1.1 Rubik;"),
        ('.note h3{font:800 21px/1.15 "Playpen Sans Hebrew"}', ".note h3{font:800 21px/1.15 Rubik}"),
        ('.flag{display:inline-block;font:600 13px "Playpen Sans Hebrew";color:#1E3A2B;',
         ".flag{display:inline-block;font:800 13px Rubik;color:#111;"),
        ('.session h2{font:800 20px "Playpen Sans Hebrew";', ".session h2{font:800 20px Rubik;"),
        ('font:600 12px/16px "Playpen Sans Hebrew";text-align:center}', "font:700 11px/16px Rubik;text-align:center}"),
        ('.cta{margin:22px 22px 0;background:var(--orange);color:#14140f;', ".cta{margin:22px 22px 0;background:var(--orange);color:#111;"),
        ('.cta b{font:800 19px "Playpen Sans Hebrew"}', ".cta b{font:800 19px Rubik}"),
        ('<div class="tag chalk">', '<div class="tag">'),
    ], []),
    "v2-poster.html": ([
        (":root{--orange:#F7941D;--ink:#000;--paper:#FFF6EA}", ":root{--orange:#F7941D;--ink:#111;--paper:#FFF3E3}"),
        ("h1{font:700 76px/.86 Karantina;padding:6px 28px 0;letter-spacing:.3px}",
         "h1{font:900 46px/1 Rubik;padding:10px 28px 0;letter-spacing:-.8px}"),
        (".intro h3{font:700 30px/1 Karantina}", ".intro h3{font:800 21px/1.1 Rubik}"),
        (".n{font:700 148px/.78 Karantina;letter-spacing:-3px;text-align:center;padding-top:10px}",
         ".n{font:900 84px/.85 Rubik;letter-spacing:-4px;text-align:center;padding-top:6px}"),
        (".row h3{font:700 32px/1 Karantina}", ".row h3{font:800 22px/1.1 Rubik}"),
        ("font:700 22px/1 Karantina;padding:5px 12px 3px;", "font:800 14px/1 Rubik;padding:6px 12px 5px;"),
        (".cta b{font:700 34px/1 Karantina;color:var(--orange)}", ".cta b{font:800 22px/1.1 Rubik;color:var(--orange)}"),
    ], []),
    "v3-tickets.html": ([
        (":root{--g1:#2F7A3A;--g2:#378544;--white:#FFFFFF;--ink:#12261A;--orange:#F7941D;--muted:#5E6E63}",
         ":root{--g1:#111111;--g2:#171717;--white:#FFFFFF;--ink:#111111;--orange:#F7941D;--muted:#5c5c57}"),
        ("html,body{background:#163d1d}", "html,body{background:#000}"),
        ('h1{position:relative;font:400 44px/1.1 "Secular One";', "h1{position:relative;font:800 42px/1.1 Rubik;"),
        ('.stub .n{font:400 62px/.9 "Secular One"}', ".stub .n{font:900 56px/.9 Rubik;letter-spacing:-2px}"),
        ('.main h3{font:400 25px/1.1 "Secular One"}', ".main h3{font:800 22px/1.15 Rubik}"),
        ("border-left:2.5px dashed rgba(18,38,26,.35)", "border-left:2.5px dashed rgba(17,17,17,.3)"),
        ('font:400 17px/1 "Secular One";padding:6px 12px 5px;', "font:800 14px/1 Rubik;padding:7px 12px 6px;"),
        (".cta{margin:24px 22px 0;background:var(--ink);", ".cta{margin:24px 22px 0;background:var(--orange);color:var(--ink);"),
        ('.cta b{font:400 21px/1.2 "Secular One"}', ".cta b{font:800 19px/1.25 Rubik}"),
        (".cta .tel{font:800 26px Rubik;direction:ltr;unicode-bidi:isolate;color:var(--orange)}",
         ".cta .tel{font:900 26px Rubik;direction:ltr;unicode-bidi:isolate;color:var(--ink)}"),
    ], []),
    "v4-progress.html": ([
        ("--orange-deep:#C96A00;--tint:#FFF2E2;", "--orange-deep:#A65300;--tint:#FFF3E3;"),
        (".tier.star .dot{background:var(--orange);border-color:var(--orange);color:#fff}",
         ".tier.star .dot{background:var(--orange);border-color:var(--orange);color:#111}"),
        (".dot{width:46px;height:46px;border-radius:50%;border:2.5px solid var(--ink);",
         ".dot{width:46px;height:46px;border-radius:50%;border:4px solid var(--ink);"),
    ], [("#14213D", "#111111"), ("#5B6478", "#5c5c57"), ("#DDE2EA", "#E8E8E4"), ("#e9ecf1", "#EEEEEA")]),
    "v5-letter.html": ([
        ("--ink:#1D2433;--muted:#626a7a;--orange:#F7941D;--pen:#1F4FBF;--rule:#E4E7EC",
         "--ink:#111111;--muted:#5c5c57;--orange:#F7941D;--pen:#D86F00;--rule:#E8E8E4"),
        ("html,body{background:#dfe3e8}", "html,body{background:#EEEEEA}"),
        ('font-family:"Frank Ruhl Libre",serif;position:relative;', "font-family:Rubik,sans-serif;position:relative;"),
        ('.hand{font-family:"Playpen Sans Hebrew",cursive}\n', ""),
        ('header .who b{display:block;font:700 19px/1.2 "Frank Ruhl Libre"}', "header .who b{display:block;font:700 18px/1.2 Rubik}"),
        ('.logo{margin-right:auto;display:flex;align-items:center;font:900 22px/1 "Frank Ruhl Libre";',
         ".logo{margin-right:auto;display:flex;align-items:center;font:900 22px/1 Rubik;"),
        (".body{padding:14px 34px 0;font-size:17.5px;line-height:1.65}", ".body{padding:14px 34px 0;font-size:16.5px;line-height:1.6}"),
        ('h2{font:700 21px "Frank Ruhl Libre";', "h2{font:800 20px Rubik;"),
        ('.item .name{font:700 19px "Frank Ruhl Libre";white-space:nowrap}', ".item .name{font:700 18px Rubik;white-space:nowrap}"),
        ('.item .amt{font:900 23px "Frank Ruhl Libre";', ".item .amt{font:800 22px Rubik;"),
        ('font:600 16px/1.2 "Playpen Sans Hebrew";transform:rotate(-4deg);text-align:center}',
         "font:700 14px/1.25 Rubik;text-align:center}"),
        (".ps{padding:22px 34px 0;font-size:16px;line-height:1.6}", ".ps{padding:22px 34px 0;font-size:15px;line-height:1.6}"),
        ('.sig .name{font:600 40px/1 "Playpen Sans Hebrew";color:var(--pen);transform:rotate(-3deg)}',
         ".sig .name{font:800 26px/1 Rubik;color:var(--pen)}"),
        ('.cta b{font:700 18px "Frank Ruhl Libre"}', ".cta b{font:700 17px Rubik}"),
        ('.cta .tel{font:900 26px "Frank Ruhl Libre";', ".cta .tel{font:900 26px Rubik;"),
        ('stroke="#1F4FBF"', 'stroke="#D86F00"'),
    ], []),
}

for name, (pairs, glob) in PAGES.items():
    p = HERE / name
    s = p.read_text(encoding="utf-8")
    s, n = re.subn(r'<link href="https://fonts\.googleapis\.com/css2\?[^"]*" rel="stylesheet">', RUBIK, s)
    if n != 1:
        sys.exit(f"{name}: font link count {n}")
    s = BALL.sub("", s)
    for old, new in pairs:
        if old not in s:
            sys.exit(f"{name}: not found: {old[:70]!r}")
        s = s.replace(old, new, 1)
    for old, new in glob + COMMON:
        s = s.replace(old, new)
    left = re.findall(r"Playpen|Karantina|Secular|Frank Ruhl|#1F4FBF|#14213D|#12261A", s)
    if left:
        sys.exit(f"{name}: leftovers {set(left)}")
    p.write_text(s, encoding="utf-8", newline="\n")
    print("rebranded", name)
