"""Five visual themes for the brand pages. Each pairs with ../pricing/vN-*.html.

A theme is: slug, Google Fonts URL, hero HTML (%WA% gets filled in), CSS,
and optional extras: after_hero, tier_extra, js, *_title overrides.
All five follow the brand kit in ../logos/one/: Rubik only; orange #F7941D, ink #111111,
white, tint #FFF3E3. Each keeps its own layout idea (board, poster, tickets, chart, letter).
"""

CTA = '<a class="btn" data-wa href="%WA%">לקבוע מפגש היכרות</a>'
GREET = '<span class="greet" hidden></span>'
INTRO = "אני רן. אני מאמן ילדים בגילאי 6 עד 14 בכדורגל, אחד על אחד, ובונה איתם ביטחון עצמי, כלים מנטליים וויסות רגשי."

# =========================================================== 1. Chalk tactics board
BOARD = """<svg class="board-svg" viewBox="0 0 560 440" role="img" aria-label="לוח טקטיקה: מפגש היכרות, אחריו 10, 15 ו-20 מפגשים, ובסוף גול">
<defs>
 <filter id="chalk" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency="1.1" numOctaves="2" seed="3" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="2.6"/></filter>
 <marker id="ah" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M1 1 L8 5 L1 9" fill="none" stroke="#F3F1E7" stroke-width="1.6" stroke-linecap="round"/></marker>
 <radialGradient id="mR" cx=".35" cy=".3"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".6" stop-color="#E9E9E4"/><stop offset="1" stop-color="#A9A9A2"/></radialGradient>
 <radialGradient id="mO" cx=".35" cy=".3"><stop offset="0" stop-color="#FFC47A"/><stop offset=".55" stop-color="#F7941D"/><stop offset="1" stop-color="#B9620B"/></radialGradient>
 <radialGradient id="mB" cx=".35" cy=".3"><stop offset="0" stop-color="#FFE2BD"/><stop offset=".6" stop-color="#FFF3E3"/><stop offset="1" stop-color="#C9B79F"/></radialGradient>
</defs>
<g class="lines" fill="none" stroke="#F3F1E7" stroke-width="2.2" filter="url(#chalk)" opacity=".72">
 <rect x="20" y="22" width="520" height="398"/>
 <rect x="150" y="22" width="260" height="98"/><rect x="218" y="22" width="124" height="38"/>
 <path d="M226 120 A64 64 0 0 0 334 120"/><path d="M206 420 A74 74 0 0 1 354 420"/>
 <path d="M246 22 V8 H314 V22" stroke-width="2.6"/>
 <path d="M252 10 V22 M262 10 V22 M272 10 V22 M282 10 V22 M292 10 V22 M302 10 V22 M248 14 H312 M248 18 H312" stroke-width="1" opacity=".6"/>
</g>
<circle cx="280" cy="92" r="2.6" fill="#F3F1E7" opacity=".7"/>
<g class="runs" fill="none" stroke="#F3F1E7" stroke-width="3" stroke-dasharray="2 10" stroke-linecap="round" marker-end="url(#ah)" filter="url(#chalk)">
 <path class="r r1" d="M436 352 Q 300 372 162 312"/>
 <path class="r r2" d="M154 284 Q 290 262 398 214"/>
 <path class="r r3" d="M400 184 Q 300 140 192 140"/>
 <path class="r r4" d="M168 112 Q 214 62 262 52"/>
</g>
<g class="mags">
 <g class="m m0"><ellipse cx="456" cy="372" rx="14" ry="5" fill="#000" opacity=".28"/><circle cx="452" cy="360" r="15" fill="url(#mB)"/></g>
 <g class="m m1"><ellipse cx="144" cy="314" rx="16" ry="5" fill="#000" opacity=".28"/><circle cx="140" cy="300" r="17" fill="url(#mR)"/></g>
 <g class="m m2"><ellipse cx="424" cy="216" rx="21" ry="6" fill="#000" opacity=".3"/><circle cx="420" cy="198" r="22" fill="url(#mO)"/></g>
 <g class="m m3"><ellipse cx="174" cy="140" rx="16" ry="5" fill="#000" opacity=".28"/><circle cx="170" cy="126" r="17" fill="url(#mR)"/></g>
 <use class="m m4" href="#ball" x="266" y="34" width="28" height="28" color="#1B1B1B"/>
</g>
<g class="notes" font-family="Rubik,sans-serif" font-weight="700" fill="#F3F1E7" text-anchor="middle">
 <text x="466" y="404" font-size="18">היכרות</text>
 <text x="140" y="350" font-size="18">10 מפגשים</text>
 <text x="420" y="254" font-size="20" fill="#F7941D">15 מפגשים</text>
 <text x="176" y="176" font-size="18">20 מפגשים</text>
 <text x="362" y="54" font-size="20" fill="#F7941D">גול!</text>
</g>
</svg>"""

B1 = dict(
    slug="b1-tactics",
    fonts="https://fonts.googleapis.com/css2?family=Rubik:wght@400;500;700;800;900&display=swap",
    method_title="שלושה דברים שאני מאמן",
    steps_title="המהלך שלנו",
    final_title="נעלה למגרש?",
    hero=f"""
<section class="hero"><div class="wrap">
  <div class="copy">
    {GREET}
    <h1>תוכנית המשחק של הילד שלכם</h1>
    <p>{INTRO}</p>
    {CTA}
    <figure class="pol"><img src="../assets/ran_highfive.jpg" alt="רן עזרא יצחק עם ילד במגרש, כף יד לכף יד" width="946" height="1258"><figcaption>אחוז אחד טוב יותר, בכל מפגש</figcaption></figure>
  </div>
  <figure class="board">{BOARD}</figure>
</div></section>""",
    css="""
body{background:#111111;color:#F3F1E7;font-family:Rubik,sans-serif;font-weight:400;
  background-image:radial-gradient(ellipse 60% 40% at 12% 8%,rgba(255,255,255,.06),transparent 70%),radial-gradient(ellipse 50% 35% at 92% 48%,rgba(255,255,255,.045),transparent 70%),radial-gradient(ellipse 45% 30% at 30% 88%,rgba(255,255,255,.04),transparent 70%)}
h1,h2{font-weight:800}
h1{font-size:clamp(42px,5.4vw,70px);line-height:1.04}
h3{font-weight:700}
.bar{background:#0A0A0A;border-bottom:3px solid #F7941D}
.logo{color:#F3F1E7}
.btn{background:#F7941D;color:#111;border-radius:8px;box-shadow:0 5px 0 #A65F0C;font-weight:800}
.btn:active{transform:translateY(3px);box-shadow:0 2px 0 #A65F0C}
.bar .btn{box-shadow:none}
.greet{font-size:19px;color:#F7941D}
.hero{padding:64px 0 88px}
.hero .wrap{display:grid;grid-template-columns:minmax(0,.9fr) minmax(0,1.1fr);gap:48px;align-items:center}
.hero p{margin:18px 0 30px;max-width:470px;color:rgba(243,241,231,.85);font-size:19px}
.pol{width:210px;background:#F7F5EE;padding:10px 10px 38px;transform:rotate(-4deg);box-shadow:0 16px 34px rgba(0,0,0,.45);margin-top:44px;position:relative}
.pol::before{content:"";position:absolute;top:-12px;left:50%;margin-left:-12px;width:24px;height:24px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#FFC47A,#F7941D 55%,#B9620B);box-shadow:0 3px 4px rgba(0,0,0,.4)}
.pol img{aspect-ratio:1;object-fit:cover;object-position:50% 30%;width:100%}
.pol figcaption{position:absolute;left:0;right:0;bottom:11px;text-align:center;color:#111;font:700 14px/1 Rubik}
.board{background:#1C1C1C;border:14px solid #F7941D;border-radius:6px;box-shadow:inset 0 0 60px rgba(0,0,0,.35),0 20px 40px rgba(0,0,0,.35);padding:6px;
  background-image:radial-gradient(ellipse at 30% 20%,rgba(255,255,255,.07),transparent 60%),radial-gradient(ellipse at 75% 80%,rgba(255,255,255,.05),transparent 55%)}
.board-svg{width:100%;height:auto;display:block}
@media (prefers-reduced-motion:no-preference){
 .runs .r,.mags .m{opacity:0;animation:show .5s ease-out forwards}
 .m0{animation-delay:.2s!important}.r1{animation-delay:.6s!important}.m1{animation-delay:1s!important}.r2{animation-delay:1.3s!important}.m2{animation-delay:1.7s!important}.r3{animation-delay:2s!important}.m3{animation-delay:2.4s!important}.r4{animation-delay:2.7s!important}.m4{animation-delay:3.1s!important}
 @keyframes show{from{opacity:0;transform:translateY(-4px)}to{opacity:1;transform:none}}}
section+section{border-top:2px dashed rgba(243,241,231,.16)}
.lead{color:rgba(243,241,231,.75)}
.sign{border-color:rgba(243,241,231,.55)}
.sign:hover{border-color:#F3F1E7}
.signs .after{font-size:20px;font-weight:700;line-height:1.45;color:#F7941D}
.pillar{padding:26px;border:2px solid rgba(243,241,231,.4);border-radius:4px;position:relative}
.pillar h3{font-size:28px;font-weight:800;color:#F7941D}
.pillar p{color:rgba(243,241,231,.82)}
.flow .seg{border-radius:2px}
.flow li:nth-child(1) .seg{background:#5A5A55}.flow li:nth-child(2) .seg{background:#F3F1E7}.flow li:nth-child(3) .seg{background:#F7941D}.flow li:nth-child(4) .seg{background:#FFF3E3}
.flow p{color:rgba(243,241,231,.8)}
.steps ol{gap:20px}
.steps li{padding-top:62px}
.steps li::before{content:counter(st);position:absolute;top:0;right:0;width:46px;height:46px;border-radius:50%;display:grid;place-items:center;font:800 20px Rubik;color:#F3F1E7;background:transparent;border:4px solid #F3F1E7}
.steps li.done::before{content:"✓";color:#111;background:#F3F1E7}
.steps li.next::before{border-color:#F7941D;color:#F7941D}
.steps li:not(:last-child)::after{content:"";position:absolute;top:22px;right:58px;left:6px;border-top:3px dotted rgba(243,241,231,.5)}
.steps .tag{background:rgba(243,241,231,.12)}
.steps li.next .tag{background:#F7941D;color:#111}
.steps p{color:rgba(243,241,231,.8)}
.coach{background:rgba(0,0,0,.14)}
.coach img{border-radius:50%;border:5px solid #F3F1E7;box-shadow:0 0 0 10px rgba(243,241,231,.1)}
.coach p{color:rgba(243,241,231,.85)}
.creds li::before{content:"✓ ";color:#F7941D;font-weight:700}
.quote.placeholder{border-color:rgba(243,241,231,.6)}
.tier{border:2px dashed rgba(243,241,231,.45);border-radius:6px;background:rgba(0,0,0,.1)}
.tier .n b{font-weight:900;font-size:78px}
.tier .n span,.tier .per,.tier .body p{color:rgba(243,241,231,.78)}
.tier.star{border:3px solid #F7941D;background:rgba(247,148,29,.1)}
.tier.star .n b,.tier.star h3{color:#F7941D}
.badge{background:#F7941D;color:#111;border-radius:4px;transform:rotate(-3deg);font-size:15px;padding:4px 14px}
.quiz button{border-color:rgba(243,241,231,.55)}
.faq details{border-bottom:2px dashed rgba(243,241,231,.2)}
.faq details p{color:rgba(243,241,231,.82)}
.final h2{font-size:clamp(44px,6vw,72px)}
.final .tel{color:rgba(243,241,231,.8)}
footer{border-top:3px solid #F7941D;color:rgba(243,241,231,.7);background:#0A0A0A}
@media (max-width:860px){.hero .wrap{grid-template-columns:minmax(0,1fr)}.pol{display:none}.board{border-width:10px}.steps li:not(:last-child)::after{display:none}}
""",
)

# =========================================================== 2. Orange poster
TICK = "ביטחון עצמי ✦ כלים מנטליים ✦ ויסות רגשי ✦ אחד על אחד ✦ גילאי 6 עד 14 ✦ "
B2 = dict(
    slug="b2-poster",
    fonts="https://fonts.googleapis.com/css2?family=Rubik:wght@400;500;700;800;900&display=swap",
    method_title="מה אני בונה בכל ילד",
    final_title="מתחילים במפגש אחד",
    hero=f"""
<section class="hero">
  <img class="bg" src="../assets/ran_highfive.jpg" alt="רן עזרא יצחק עם ילד במגרש, כף יד לכף יד" width="946" height="1258">
  <div class="wrap">
    {GREET}
    <h1>ילד שמאמין בעצמו.<br>במגרש ומחוצה לו.</h1>
    <div class="row"><p>{INTRO}</p>{CTA}</div>
  </div>
</section>""",
    after_hero=f'<div class="ticker" aria-hidden="true"><div><span>{TICK * 3}</span><span>{TICK * 3}</span></div></div>',
    css="""
body{background:#F7941D;color:#000;font-family:Rubik,sans-serif}
h1,h2,.tier .n b,.steps li::before,.pillar h3{font-weight:900;letter-spacing:-.02em}
h1{font-size:clamp(50px,7.4vw,108px);line-height:.95}
h2{font-size:clamp(38px,4.8vw,64px);line-height:1}
h2.sub{font-size:clamp(28px,3.4vw,40px)}
h3{font-weight:800}
.bar{background:#000;color:#fff}
.logo{color:#fff;font-weight:900;--logo-accent:#fff}
.bar .btn{background:#F7941D;color:#000}
.btn{background:#F7941D;color:#000;border-radius:0;font-weight:900;font-size:19px;padding:18px 34px}
.hero{position:relative;min-height:min(92vh,820px);display:flex;align-items:flex-end;padding:0 0 64px;color:#fff;overflow:hidden;background:#000}
.hero .bg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 28%}
.hero::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,0) 30%,rgba(0,0,0,.55) 58%,rgba(0,0,0,.92))}
.hero .wrap{position:relative;z-index:1;width:100%}
.greet{background:#F7941D;color:#000;padding:4px 14px;font-weight:800}
.hero .row{display:flex;justify-content:space-between;align-items:flex-end;gap:36px;margin-top:22px}
.hero .row p{max-width:520px;font-size:19px;color:rgba(255,255,255,.9)}
.ticker{background:#000;color:#F7941D;overflow:hidden;white-space:nowrap;border-block:4px solid #000}
.ticker div{display:inline-flex;animation:tick 38s linear infinite}
.ticker span{font:800 24px/2.2 Rubik}
@keyframes tick{from{transform:translateX(0)}to{transform:translateX(50%)}}
@media (prefers-reduced-motion:reduce){.ticker div{animation:none}}
.signs{background:#000;color:#fff}
.signs h2{color:#F7941D}
.sign{border-color:#fff;border-radius:0;font-weight:500}
.sign[aria-pressed=true]{background:#F7941D;border-color:#F7941D}
.signs .after{color:#F7941D;font-size:20px;font-weight:700}
.pillar{border-top:8px solid #000;padding-top:14px}
.pillar h3{font-size:44px;line-height:1}
.pillar p{font-size:18px}
.flow .seg{height:26px;border-radius:0}
.flow li:nth-child(odd) .seg{background:#000}.flow li:nth-child(even) .seg{background:#FFF3E3}
.flow p{opacity:1}
.steps{background:#FFF3E3}
.steps li{border-top:4px solid #000;padding-top:10px}
.steps li::before{content:counter(st);display:block;font-size:76px;line-height:.9;margin-bottom:8px}
.steps li.done{opacity:.55}
.steps .tag{background:#000;color:#fff;border-radius:0}
.steps li.next .tag{background:#F7941D;color:#000}
.coach{background:#000;color:#fff}
.coach h2{color:#F7941D}
.coach img{border:8px solid #F7941D}
.creds li{border-inline-start:5px solid #F7941D;padding-inline-start:12px}
.quote.placeholder{border-color:#000;border-radius:0}
.tier{border:4px solid #000;background:#F7941D}
.tier .n b{font-size:clamp(88px,8.4vw,116px);line-height:.85;letter-spacing:-3px}
.tier .n span{font-weight:800}
.tier.star{background:#000;color:#fff}
.tier.star .n b,.tier.star h3,.tier.star .amt{color:#F7941D}
.badge{background:#FFF3E3;color:#000;border:4px solid #000;font:800 17px/1 Rubik;padding:8px 14px;transform:rotate(-5deg)}
.quiz button{border-radius:0}
.faq{background:#FFF3E3}
.faq details{border-bottom:4px solid #000}
.faq summary{font-size:20px}
.final{background:#000;color:#fff}
.final h2{color:#F7941D;font-size:clamp(44px,6.4vw,84px)}
footer{background:#000;color:#fff;border-top:1px solid #333}
@media (max-width:860px){.hero{min-height:88vh}.hero .row{flex-direction:column;align-items:flex-start}.ticker span{font-size:19px}}
""",
)

# =========================================================== 3. Match tickets
B3 = dict(
    slug="b3-tickets",
    fonts="https://fonts.googleapis.com/css2?family=Rubik:wght@400;500;700;800;900&display=swap",
    method_title="מה כלול בכרטיס",
    final_title="שומרים לילד מקום?",
    tier_extra='<i class="code" aria-hidden="true"></i>',
    hero=f"""
<section class="hero"><div class="wrap">
  <article class="ticket">
    <div class="main">
      {GREET}
      <h1>הכרטיס של הילד לביטחון עצמי</h1>
      <dl>
        <div><dt>אירוע</dt><dd>אימון כדורגל אישי</dd></div>
        <div><dt>גילאים</dt><dd>6 עד 14</dd></div>
        <div><dt>מאמן</dt><dd>רן עזרא יצחק</dd></div>
        <div><dt>הרכב</dt><dd>אחד על אחד</dd></div>
      </dl>
      <p>{INTRO}</p>
      {CTA}
    </div>
    <div class="photo"><img src="../assets/ran_highfive.jpg" alt="רן עזרא יצחק עם ילד במגרש, כף יד לכף יד" width="946" height="1258"></div>
    <div class="stub" aria-hidden="true"><span>כניסה ליחיד</span><i class="code"></i><span class="no">001</span></div>
  </article>
</div></section>""",
    css="""
body{color:#fff;font-family:Rubik,sans-serif;background:#111111;background-image:repeating-linear-gradient(90deg,#111111 0 120px,#171717 120px 240px)}
h1,h2,.tier .n b{font-weight:800}
summary{font-weight:700}
h1{font-size:clamp(38px,4.6vw,60px);line-height:1.08}
h3{font-weight:800}
.bar{background:#000000}
.logo{color:#fff;font-weight:800}
.btn{background:#F7941D;color:#111111;border-radius:10px;font-weight:800;box-shadow:0 4px 0 #B9620B}
.bar .btn{box-shadow:none}
.greet{background:#111111;color:#fff;padding:3px 12px;border-radius:4px;font-size:16px}
.hero{padding:56px 0 96px}
.ticket{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,.85fr) 120px;background:#FFFFFF;color:#111111;border-radius:18px;filter:drop-shadow(0 18px 30px rgba(0,0,0,.3));
  -webkit-mask:radial-gradient(circle 16px at 120px 0,#0000 98%,#000) top/100% 51% no-repeat,radial-gradient(circle 16px at 120px 100%,#0000 98%,#000) bottom/100% 51% no-repeat;
  mask:radial-gradient(circle 16px at 120px 0,#0000 98%,#000) top/100% 51% no-repeat,radial-gradient(circle 16px at 120px 100%,#0000 98%,#000) bottom/100% 51% no-repeat}
.ticket .main{padding:40px 44px}
.ticket dl{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px 24px;margin:24px 0;padding:18px 0;border-block:2px dashed #D9D9D4}
.ticket dt{font-size:13px;font-weight:700;color:#6b6b66}
.ticket dd{font-weight:800;font-size:19px}
.ticket p{color:#4a4a46;margin-bottom:26px}
.ticket .photo img{width:100%;height:100%;object-fit:cover;object-position:50% 30%}
.stub{border-inline-start:3px dashed #D9D9D4;display:flex;flex-direction:column;align-items:center;justify-content:space-between;padding:26px 10px;writing-mode:vertical-rl}
.stub span{font:800 20px Rubik;color:#111}
.stub .no{color:#F7941D}
.stub .code{display:block;background:repeating-linear-gradient(0deg,#111111 0 2px,transparent 2px 4px,#111111 4px 7px,transparent 7px 9px,#111111 9px 10px,transparent 10px 13px);width:44px;height:140px}
.lead{opacity:.9}
.sign{background:rgba(255,255,255,.07);border-color:transparent}
.sign[aria-pressed=true]{background:#F7941D}
.pillar{background:#FFFFFF;color:#111111;padding:28px;border-radius:14px;border-top:8px solid #F7941D}
.pillar h3{font-weight:800;font-size:28px}
.pillar p{color:#4a4a46}
.flow{background:#000000;padding:24px;border-radius:14px;gap:8px}
.flow .seg{height:44px;border-radius:8px;background:#FFFFFF}
.flow li:nth-child(3) .seg{background:#F7941D}
.flow li:nth-child(2) .seg{background:#FFF3E3}
.steps ol{position:relative}
.steps li{padding-top:60px}
.steps li::before{content:counter(st);position:absolute;top:0;right:0;width:44px;height:44px;border-radius:50%;background:#FFFFFF;color:#111111;display:grid;place-items:center;font:800 19px Rubik}
.steps li.done::before{content:"✓";background:#FFF3E3}
.steps li.next::before{background:#F7941D}
.steps li:not(:last-child)::after{content:"";position:absolute;top:21px;right:54px;left:4px;border-top:3px solid rgba(255,255,255,.55)}
.steps .tag{background:#000000}
.steps li.next .tag{background:#F7941D;color:#111111}
.coach .wrap{background:#000000;border-radius:18px;padding:40px}
.coach img{border-radius:14px}
.creds li::before{content:"● ";color:#F7941D}
.quote.placeholder{border-color:#fff}
/* tiers as horizontal tickets: stub | body | cost */
.tiers{grid-template-columns:minmax(0,1fr);gap:22px}
.tier{display:grid;grid-template-columns:150px minmax(0,1fr) 250px;grid-template-rows:1fr auto;padding:0;background:#FFFFFF;color:#111111;border-radius:14px;filter:drop-shadow(0 8px 0 rgba(0,0,0,.18));
  -webkit-mask:radial-gradient(circle 13px at calc(100% - 150px) 0,#0000 98%,#000) top/100% 51% no-repeat,radial-gradient(circle 13px at calc(100% - 150px) 100%,#0000 98%,#000) bottom/100% 51% no-repeat;
  mask:radial-gradient(circle 13px at calc(100% - 150px) 0,#0000 98%,#000) top/100% 51% no-repeat,radial-gradient(circle 13px at calc(100% - 150px) 100%,#0000 98%,#000) bottom/100% 51% no-repeat}
.tier .n{grid-row:1;grid-column:1;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:20px 8px 6px}
.tier .n b{font-size:76px;color:#111111}
.tier .code{grid-row:2;grid-column:1;justify-self:center;width:84px;height:26px;margin-bottom:18px;background:repeating-linear-gradient(90deg,#111111 0 2px,transparent 2px 4px,#111111 4px 7px,transparent 7px 9px)}
.tier .body{grid-column:2;grid-row:1/3;padding:26px 30px;align-self:center;border-inline-start:3px dashed #D9D9D4}
.tier .body p{color:#4a4a46;margin-bottom:0}
.tier h3{margin-top:0;font-size:26px}
.tier .cost{grid-column:3;grid-row:1/3;padding:24px 26px;border-inline-start:1px solid #E8E8E4;display:flex;flex-direction:column;justify-content:center}
.tier.star{background:#F7941D}
.tier.star .body p,.tier.star .per{color:#3b2405}
.tier.star .body{border-color:rgba(17,17,17,.35)}
.tier.star .cost{border-color:rgba(17,17,17,.2)}
.tier.chosen{box-shadow:none;filter:drop-shadow(0 12px 0 rgba(0,0,0,.25));transform:translateY(-4px)}
.badge{inset-inline-start:auto;left:20px;top:14px;background:#111111;color:#fff;border-radius:6px;transform:rotate(-4deg)}
.quiz button{border-color:rgba(255,255,255,.7)}
.faq .wrap{background:#FFFFFF;color:#111111;border-radius:18px;padding:40px}
.faq details{border-bottom:1px solid #E8E8E4}
.faq details p{color:#4a4a46}
.final h2{font-size:clamp(44px,5.6vw,68px)}
footer{background:#000000}
@media (max-width:860px){
 .ticket{grid-template-columns:minmax(0,1fr);-webkit-mask:none;mask:none}
 .ticket .photo{order:-1;height:260px}.ticket .photo img{border-radius:18px 18px 0 0}
 .ticket .main{padding:26px 22px}
 .stub{display:none}
 .steps li:not(:last-child)::after{display:none}
 .coach .wrap,.faq .wrap{padding:24px}
 .tier{grid-template-columns:96px minmax(0,1fr);grid-template-rows:auto auto;-webkit-mask:none;mask:none}
 .tier .n{grid-row:1/3}
 .tier .n b{font-size:52px}
 .tier .body{grid-row:1;padding:20px 18px 6px}
 .tier .cost{grid-column:2;grid-row:2;border:0;padding:6px 18px 20px}
 .tier .code{display:none}
 .badge{top:-12px}
}
""",
)

# =========================================================== 4. Progress chart
STAGES = [  # (key, x, y, label, caption)
    (0, 548, 262, "היכרות", "מפגש היכרות: אני מכיר את הילד, מעריך איפה הוא עומד ומגדיר איתו מטרות."),
    (10, 352, 178, "10", "אחרי 10 מפגשים: הילד מגיע לאימון בשמחה, ומנסה דברים חדשים בלי פחד לטעות."),
    (15, 226, 112, "15", "אחרי 15 מפגשים: הוא משתמש לבד בכלים, במשחק, בכיתה ובבית."),
    (20, 84, 60, "20", "אחרי 20 מפגשים: יציבות רגשית גם תחת לחץ, והרגלים שנשארים איתו."),
]
CURVE = "M548 262 C 470 250, 410 214, 352 178 S 270 128, 226 112 S 140 72, 84 60"
PTS = "".join(
    f'<g class="pt" data-k="{k}"><line x1="{x}" y1="{y}" x2="{x}" y2="290" stroke="#D4D4CE" stroke-dasharray="2 4"/>'
    f'<circle cx="{x}" cy="{y}" r="9"/><text x="{x}" y="314" text-anchor="middle">{lab}</text></g>'
    for k, x, y, lab, _ in STAGES)
SEGS = "".join(
    f'<button type="button" role="tab" data-k="{k}" aria-selected="false">{"היכרות" if k == 0 else f"{k} מפגשים"}</button>'
    for k, *_ in STAGES)
CHART = f"""<figure class="chart">
<figcaption>המחשה של תהליך טיפוסי. כל ילד מתקדם בקצב שלו.</figcaption>
<svg viewBox="0 0 620 324" role="img" aria-label="המחשה: ביטחון וכלים עולים לאורך 20 מפגשים">
 <g stroke="#E8E8E4" stroke-width="1"><line x1="40" y1="290" x2="590" y2="290"/><line x1="40" y1="210" x2="590" y2="210" stroke-dasharray="3 6"/><line x1="40" y1="130" x2="590" y2="130" stroke-dasharray="3 6"/><line x1="40" y1="50" x2="590" y2="50" stroke-dasharray="3 6"/></g>
 <path d="{CURVE} L84 290 L548 290 Z" fill="#F7941D" opacity=".09"/>
 <path d="{CURVE}" fill="none" stroke="#E2E2DC" stroke-width="5" stroke-linecap="round"/>
 <path id="prog" d="{CURVE}" fill="none" stroke="#F7941D" stroke-width="5" stroke-linecap="round"/>
 {PTS}
 <text x="590" y="40" font-size="13" fill="#6b6b66" text-anchor="start">ביטחון וכלים</text>
</svg>
<div class="seg-ctl" role="tablist" aria-label="שלב בתהליך">{SEGS}</div>
<p class="cap" aria-live="polite"></p>
</figure>"""

B4_JS = """
{
  const CAP = %CAP%;
  const prog = document.getElementById('prog'), L = prog.getTotalLength();
  const at = {};
  document.querySelectorAll('.chart .pt').forEach(g => {
    const c = g.querySelector('circle'), x = +c.getAttribute('cx'), y = +c.getAttribute('cy');
    let best = 0, d = 1e9;
    for (let i = 0; i <= 400; i++) { const p = prog.getPointAtLength(L * i / 400), dd = (p.x - x) ** 2 + (p.y - y) ** 2; if (dd < d) { d = dd; best = L * i / 400; } }
    at[g.dataset.k] = best;
  });
  prog.style.strokeDasharray = L; prog.style.strokeDashoffset = L;
  const cap = document.querySelector('.chart .cap');
  const stage = k => {
    prog.style.strokeDashoffset = L - at[k];
    document.querySelectorAll('.chart .pt').forEach(g => { g.classList.toggle('on', g.dataset.k == k); g.classList.toggle('past', +g.dataset.k <= +k); });
    document.querySelectorAll('.seg-ctl button').forEach(b => b.setAttribute('aria-selected', b.dataset.k == k));
    cap.textContent = CAP[k];
  };
  document.querySelectorAll('.seg-ctl button').forEach(b => b.addEventListener('click', () => {
    stage(b.dataset.k);
    if (b.dataset.k != '0') window.choosePlan(b.dataset.k, false);
  }));
  document.querySelectorAll('.chart .pt').forEach(g => { g.style.cursor = 'pointer'; g.addEventListener('click', () => document.querySelector(`.seg-ctl button[data-k="${g.dataset.k}"]`).click()); });
  document.addEventListener('plan', e => stage(e.detail));
  stage(0);
  setTimeout(() => stage(15), matchMedia('(prefers-reduced-motion: reduce)').matches ? 0 : 500);
}
""".replace("%CAP%", "{" + ",".join(f'"{k}":"{c}"' for k, *_, c in STAGES) + "}")

B4 = dict(
    slug="b4-progress",
    fonts="https://fonts.googleapis.com/css2?family=Rubik:wght@400;500;700;800;900&display=swap",
    signs_title="איפה הילד נמצא היום?",
    steps_title="איפה אנחנו עכשיו",
    final_title="נקודת ההתחלה היא מפגש אחד",
    tier_extra='<span class="meter" aria-hidden="true"><i></i></span>',
    js=B4_JS,
    hero=f"""
<section class="hero"><div class="wrap">
  <div class="copy">
    {GREET}
    <h1>אחוז אחד טוב יותר. בכל מפגש.</h1>
    <p>{INTRO} ההתקדמות מצטברת, ורואים אותה גם מחוץ למגרש.</p>
    {CTA}
    <div class="who"><img src="../assets/ran_face.jpg" alt="" width="400" height="400"><span><b>רן עזרא יצחק</b>מאמן מוסמך UEFA C, תואר בחינוך</span></div>
  </div>
  {CHART}
</div></section>""",
    css="""
body{background:#fff;color:#111111;font-family:Rubik,sans-serif;font-weight:400}
h1{font-size:clamp(40px,5vw,64px);font-weight:900;line-height:1.05}
h2{font-weight:800}
h3{font-weight:700}
.bar{background:rgba(255,255,255,.94);backdrop-filter:blur(8px);border-bottom:1px solid #E8E8E4}
.logo{font-weight:900}
.btn{background:#F7941D;color:#111111;border-radius:10px;font-weight:800}
.greet{color:#A65300;font-size:17px}
.hero{padding:64px 0 88px;background:linear-gradient(180deg,#FFF3E3,#fff 70%)}
.hero .wrap{display:grid;grid-template-columns:minmax(0,.85fr) minmax(0,1.15fr);gap:52px;align-items:center}
.hero p{color:#4a4a46;margin:18px 0 30px;font-size:19px;max-width:470px}
.who{display:flex;align-items:center;gap:14px;margin-top:34px;font-size:15px;color:#4a4a46;line-height:1.4}
.who img{width:56px;height:56px;border-radius:50%;object-fit:cover}
.who b{display:block;color:#111111}
.chart{background:#fff;border:1px solid #E8E8E4;border-radius:18px;padding:22px 22px 18px;box-shadow:0 20px 50px rgba(17,17,17,.08)}
.chart figcaption{font-size:14px;color:#6b6b66;margin-bottom:6px}
.chart svg{width:100%;height:auto;display:block;overflow:visible}
#prog{transition:stroke-dashoffset .9s cubic-bezier(.3,.7,.3,1)}
.pt circle{fill:#fff;stroke:#D4D4CE;stroke-width:3;transition:r .3s,fill .3s,stroke .3s}
.pt text{font:700 14px Rubik;fill:#6b6b66}
.pt.past circle{stroke:#F7941D}
.pt.on circle{fill:#F7941D;stroke:#fff;stroke-width:4;r:13;filter:drop-shadow(0 3px 6px rgba(247,148,29,.5))}
.pt.on text{fill:#111111}
.seg-ctl{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:4px;background:#F4F4F1;border-radius:12px;padding:4px;margin-top:14px}
.seg-ctl button{border:0;background:transparent;border-radius:9px;padding:10px 4px;font-size:15px;font-weight:500;cursor:pointer;color:#4a4a46;min-height:44px}
.seg-ctl button[aria-selected=true]{background:#fff;color:#111111;font-weight:800;box-shadow:0 2px 6px rgba(17,17,17,.12)}
.cap{min-height:3.4em;margin-top:14px;font-size:17px;font-weight:500}
.signs{background:#FFF3E3}
.sign{border-color:#D4D4CE;background:#fff}
.sign:hover{border-color:#111111}
.pillar{border-top:4px solid #111111;padding-top:18px}
.pillar:nth-child(2){border-color:#F7941D}
.pillar h3{font-size:26px}
.pillar p{color:#4a4a46}
.flow .seg{height:12px;border-radius:999px;background:#E8E8E4}
.flow li:nth-child(1) .seg{background:#FFD7A8}.flow li:nth-child(2) .seg{background:#FBB461}.flow li:nth-child(3) .seg{background:#F7941D}.flow li:nth-child(4) .seg{background:#111111}
.steps ol{position:relative}
.steps ol::before{content:"";position:absolute;top:22px;right:22px;left:22px;height:4px;border-radius:4px;background:linear-gradient(270deg,#F7941D 0 30%,#E8E8E4 30%)}
.steps li{padding-top:62px}
.steps li::before{content:counter(st);position:absolute;top:0;right:0;width:48px;height:48px;border-radius:50%;background:#fff;border:3px solid #E8E8E4;display:grid;place-items:center;font-weight:800;color:#6b6b66}
.steps li.done::before{content:"✓";background:#F7941D;border-color:#F7941D;color:#fff}
.steps li.next::before{border-color:#F7941D;color:#111111;box-shadow:0 0 0 6px rgba(247,148,29,.18)}
.steps .tag{background:#F4F4F1;color:#4a4a46}
.steps li.next .tag{background:#FFE7CC;color:#8A4A00}
.steps p{color:#4a4a46}
.coach{background:#FFF3E3}
.coach img{border-radius:50%}
.coach p{color:#4a4a46}
.creds li{font-weight:500}
.creds li::before{content:"";display:inline-block;width:8px;height:8px;border-radius:50%;background:#F7941D;margin-inline-end:10px;vertical-align:2px}
.quote.placeholder{border-color:#9a9a94}
.tier{border:1px solid #E8E8E4;border-radius:14px;background:#fff}
.tier .n b{font-weight:900}
.tier .body p,.tier .per{color:#4a4a46}
.tier.star{border:2px solid #F7941D;background:#FFF3E3}
.meter{display:block;height:8px;border-radius:999px;background:#EEEEEA;margin-bottom:18px;order:-1;overflow:hidden}
.meter i{display:block;height:100%;background:#F7941D;border-radius:inherit}
.tier[data-n="10"] .meter i{width:50%}.tier[data-n="15"] .meter i{width:75%}.tier[data-n="20"] .meter i{width:100%}
.badge{background:#F7941D;color:#111111;border-radius:999px;font-size:13px}
.quiz button{border-color:#D4D4CE}
.faq details{border-bottom:1px solid #E8E8E4}
.faq details p{color:#4a4a46}
.final{background:#111111;color:#fff}
.final .tel{color:#D4D4CE}
footer{border-top:1px solid #E8E8E4;color:#6b6b66}
@media (max-width:860px){.hero .wrap{grid-template-columns:minmax(0,1fr)}.chart{padding:16px 12px}.steps ol::before{display:none}.seg-ctl button{font-size:13px}.chart svg text{font-size:24px}}
""",
)

# =========================================================== 5. Letter from Ran
PEN = '<svg class="pen" viewBox="0 0 600 150" preserveAspectRatio="none" aria-hidden="true"><path pathLength="1" d="M560 18 C 470 2, 150 0, 52 16 C 8 24, 2 112, 46 130 C 170 152, 470 146, 566 126 C 604 116, 602 40, 528 10"/></svg>'
B5_JS = """
{
  const star = document.querySelector('.tier.star');
  new IntersectionObserver((es, o) => es.forEach(e => { if (e.isIntersecting) { star.classList.add('drawn'); o.disconnect(); } }), {threshold: .6}).observe(star);
}
"""
B5 = dict(
    slug="b5-letter",
    fonts="https://fonts.googleapis.com/css2?family=Rubik:wght@400;500;700;800;900&display=swap",
    signs_title="אולי אתם מזהים את זה",
    method_title="על מה אני עובד עם הילד",
    steps_title="איפה אנחנו עומדים",
    prices_title="האפשרויות",
    final_title="אשמח להכיר את הילד שלכם",
    tier_extra=PEN,
    js=B5_JS,
    hero=f"""
<section class="hero"><div class="wrap">
  <div class="head"><img class="portrait" src="../assets/ran_face.jpg" alt="רן עזרא יצחק" width="400" height="400"><div><b>רן עזרא יצחק</b><span>אימון כדורגל אישי לילדים</span></div></div>
  {GREET}
  <p class="hi">שלום, אני רן.</p>
  <h1>אני מאמן ילדים בכדורגל, אחד על אחד. אבל מה שאני באמת בונה זה ילד שמאמין בעצמו.</h1>
  <p class="lede">ביטחון עצמי, כלים מנטליים וויסות רגשי. הכדור הוא הכלי, והמגרש הוא המקום שבו ילדים בגילאי 6 עד 14 לומדים את הדברים האלה הכי טבעי.</p>
  {CTA}
  <figure class="wide"><img src="../assets/ran_highfive.jpg" alt="רן עזרא יצחק עם ילד במגרש, כף יד לכף יד" width="946" height="1258"><figcaption>כף יד לכף יד, אחרי תרגיל שהצליח</figcaption></figure>
</div></section>""",
    css="""
body{background:#F4F4F1;color:#111111;font-family:Rubik,sans-serif;font-size:19px;line-height:1.75}
main{max-width:860px;margin:36px auto 56px;background:#fff;border-top:10px solid #F7941D;box-shadow:0 1px 2px rgba(0,0,0,.06),0 24px 60px rgba(17,17,17,.12)}
main .wrap{max-width:none;padding:0 clamp(22px,6vw,72px)}
h1{font-size:clamp(28px,3.4vw,38px);line-height:1.3;font-weight:800}
h2{font-size:clamp(26px,3vw,34px);font-weight:800}
h3{font-weight:700}
.bar{background:#fff;border-bottom:1px solid #E8E8E4}
.btn{background:#111111;color:#fff;border-radius:8px;font-weight:700}
.bar .btn{background:#F7941D;color:#111111}
section{padding:64px 0}
section+section{border-top:1px solid #EEEEEA}
.hero{padding-top:48px}
.head{display:flex;align-items:center;gap:16px;font-family:Rubik;font-size:15px;color:#6b6b66;line-height:1.4}
.head b{display:block;color:#111111;font-size:17px}
.portrait{width:72px;height:72px;border-radius:50%;object-fit:cover}
.greet{display:table;margin-top:28px;color:#6b6b66;font-weight:500;font-size:17px;border-bottom:2px solid #111111;padding-bottom:2px}
.hi{font:800 30px/1.1 Rubik;color:#D86F00;margin:30px 0 12px}
.lede{margin:20px 0 30px;color:#4a4a46}
.wide{margin-top:48px;position:relative}
.wide img{width:100%;aspect-ratio:4/3;object-fit:cover;object-position:50% 25%}
.wide::before,.wide::after{content:"";position:absolute;top:-12px;width:110px;height:30px;background:rgba(247,148,29,.55);z-index:1}
.wide::before{right:24px;transform:rotate(4deg)}.wide::after{left:24px;transform:rotate(-5deg)}
.wide figcaption{font-size:16px;color:#6b6b66;margin-top:10px}
.lead{color:#6b6b66;font-size:16px}
.sign{border-color:#D4D4CE;font-size:16px}
.sign[aria-pressed=true]{background:#FFF3E3;border-color:#F7941D;color:#111}
.signs .after{font-size:20px;font-weight:700;line-height:1.45;color:#D86F00}
.pillars{grid-template-columns:minmax(0,1fr);gap:16px}
.pillar{display:grid;grid-template-columns:120px minmax(0,1fr);gap:20px;align-items:baseline}
.pillar h3{font-size:24px;font-weight:800;color:#D86F00}
.pillar p{margin:0;color:#4a4a46}
.flow{gap:4px}
.flow .seg{height:10px;border-radius:0;background:#111111}
.flow li:nth-child(2) .seg{background:#D86F00}.flow li:nth-child(3) .seg{background:#F7941D}.flow li:nth-child(4) .seg{background:#D4D4CE}
.flow h3{font-size:18px}
.flow p{font-size:15px}
.steps ol{grid-template-columns:minmax(0,1fr);gap:18px}
.steps li{display:grid;grid-template-columns:52px minmax(0,1fr);column-gap:12px}
.steps li>*{grid-column:2}
.steps li::before{content:counter(st) ".";grid-column:1;grid-row:1/4;font-weight:900;font-size:30px;line-height:1.1}
.steps li.done h3,.steps li.done p{text-decoration:line-through;text-decoration-color:#D86F00;text-decoration-thickness:2px;color:#8a8a84}
.steps .tag{justify-self:start;background:#FFF3E3;color:#8A4A00;padding:2px 10px}
.steps p{color:#4a4a46}
.coach .wrap{grid-template-columns:150px minmax(0,1fr)}
.coach img{width:150px;height:150px;border-radius:50%}
.coach p,.creds{color:#4a4a46}
.quotes{grid-template-columns:minmax(0,1fr)}
.quote.placeholder{border-color:#9a9a94;border-radius:2px}
/* prices: a menu with dotted leaders */
.tiers{grid-template-columns:minmax(0,1fr);gap:0;margin-top:16px}
.tier{display:grid;grid-template-columns:64px minmax(0,1fr) auto;column-gap:14px;align-items:baseline;padding:22px 0;border-bottom:1px solid #E8E8E4}
.tier .n{grid-column:1;line-height:1.2}
.tier .n b{font-size:38px;font-weight:900;line-height:1}
.tier .n span{font-size:13px;color:#6b6b66}
.tier .body{grid-column:2}
.tier h3{margin:0;font-size:24px;display:flex;align-items:baseline;gap:10px}
.tier h3::after{content:"";flex:1;border-bottom:2px dotted #BDBDB6;transform:translateY(-6px)}
.tier .body p{margin:4px 0 0;color:#6b6b66;font-size:17px}
.tier .cost{grid-column:3;text-align:left}
.tier .amt{font-size:30px;font-weight:900}
.tier .pick{font-size:13px;padding:6px 14px;margin-top:10px}
.tier.chosen{transform:none;box-shadow:none;background:linear-gradient(90deg,transparent,#FFF3E3 20%,#FFF3E3 80%,transparent)}
.tier .pen{display:none}
.tier.star{margin-top:34px}
.tier.star .pen{display:block;position:absolute;top:-10px;bottom:-6px;right:-26px;left:-40px;width:calc(100% + 66px);height:calc(100% + 16px);pointer-events:none;overflow:visible}
.pen path{fill:none;stroke:#D86F00;stroke-width:3;stroke-linecap:round;vector-effect:non-scaling-stroke;stroke-dasharray:1;stroke-dashoffset:1;transition:stroke-dashoffset 1.4s ease-in-out}
.tier.star.drawn .pen path{stroke-dashoffset:0}
@media (prefers-reduced-motion:reduce){.pen path{stroke-dashoffset:0}}
.badge{top:-30px;left:0;inset-inline-start:auto;background:none;padding:0;font-size:15px;font-weight:700;color:#8A4A00}
.badge::after{content:", ההמלצה שלי לרוב הילדים"}
.quiz button{border-color:#D4D4CE}
.faq details{border-bottom:1px solid #E8E8E4}
.faq summary{font-size:19px}
.faq details p{color:#4a4a46}
.final h2{font-size:clamp(32px,4vw,44px);font-weight:800;color:#111}
.final .wrap::after{content:"שלכם, רן";display:block;font:800 26px/1 Rubik;color:#D86F00;margin-top:36px}
footer{color:#6b6b66}
@media (max-width:860px){main{margin:0;box-shadow:none}body{font-size:18px}.pillar{grid-template-columns:minmax(0,1fr);gap:2px}.coach .wrap{grid-template-columns:minmax(0,1fr)}
 .tier{grid-template-columns:48px minmax(0,1fr)}.tier .cost{grid-column:2;text-align:start;margin-top:8px}.tier h3::after{display:none}
 .tier.star .pen{right:-10px;left:-8px;width:calc(100% + 18px)}.hi{font-size:26px}.badge{font-size:14px}}
""",
)

THEMES = [B1, B2, B3, B4, B5]
