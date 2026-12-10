"""Generate the two HyperFrames projects (16x9, 9x16) for the Excel target-value video.

Usage: python3 -I gen_project.py <project_root>   (contains 16x9/ and 9x16/)
Expects footage, fonts, gsap and brand files to be copied into each <fmt>/assets/ separately.
"""
import json, sys, html
from pathlib import Path

ROOT = Path(sys.argv[1])

# ---- palette: brands/bilgidata/brand.css (draft) ----
C = dict(surface="#f4f8ff", ink="#0b1b3a", inksoft="#1e3a66", muted="#5b6b85", accent="#1e6bff",
         accentdeep="#0a4fd6", glow="#38bdf8", ground="#071430", ondark="#eef4ff")

FONT_FACE = """
@font-face { font-family: 'BDInter'; src: url('assets/fonts/Inter-Regular.otf'); font-weight: 400; }
@font-face { font-family: 'BDInter'; src: url('assets/fonts/Inter-Bold.otf'); font-weight: 700; }
@font-face { font-family: 'BDInter'; src: url('assets/fonts/Inter-ExtraBold.otf'); font-weight: 800; }
"""

# ---- narration (script-tr.md v2), one entry per scene window ----
SCENES = [
    (0.0, 3.0, "Hedef sayıyı değiştirin; renkler kendiliğinden güncellensin."),
    (3.0, 8.0, "Bu kuralı Excel'de bir kez kurarsınız, gerisini Excel halleder."),
    (8.0, 15.0, "Kolay yol, Büyüktür kuralına elli yazmak. Ama bu sabit bir sayı: hedefi yetmiş yapınca hiçbir şey değişmiyor."),
    (15.0, 20.0, "Not sütununu B3'ten başlayarak seçin. Koşullu Biçimlendirme'den Yeni Kural'a girin."),
    (20.0, 26.0, "“Biçimlendirilecek hücreleri belirlemek için formül kullan” seçeneğini seçin."),
    (26.0, 36.0, "Formül: eşittir B3, büyüktür, E4. B3 dolarsız kalsın ki kural her satıra kaysın. E4'te dolar işaretleri olsun ki hep hedef hücreye baksın."),
    (36.0, 44.0, "Biçimlendir'e basın, Dolgu sekmesinden yeşili seçin ve iki kez Tamam deyin."),
    (44.0, 55.0, "Şimdi hedefi yetmişten kırka indirin: renkler anında güncellendi. Bir notu değiştirseniz de kural kendini yeniler."),
    (55.0, 60.0, "Tek formül, hep güncel tablo. Kendi listenizde hemen deneyin."),
]

# ---- on-screen chips: (id, start, end, text, pos16, kind) ----
CHIPS = [
    ("c-hook", 0.25, 2.9, "Hedef: 70 → 40", "br", "info"),
    ("c-fixed", 8.3, 12.0, "Sabit kural: &gt; 50", "br", "info"),
    ("c-nochange", 12.2, 14.9, "Hedef 70 oldu → renkler değişmedi", "br", "bad"),
    ("c-step1", 15.2, 17.0, "1 · B3:B16'yı seç", "br", "step"),
    ("c-step1b", 17.1, 19.9, "Giriş › Koşullu Biçimlendirme › Yeni Kural", "br", "step"),
    ("c-step2", 20.2, 25.9, "2 · Formül kullan", "tr", "step"),
    ("c-step3", 26.2, 35.9, "3 · Formülü yaz", "tr", "step"),
    ("c-step4", 36.2, 43.9, "4 · Biçimlendir › Dolgu › Yeşil", "tl", "step"),
    ("c-proof1", 44.3, 48.9, "Hedef: 70 → 40", "br", "good"),
    ("c-proof2", 49.1, 54.9, "Not değişti → renk değişti", "br", "good"),
]
# formula card in scene 6: appears 28.5, labels 30.5 / 33.0, gone 35.9
FORMULA = "=B3&gt;$E$4"

FMT = {
    "16x9": dict(W=1920, H=1080, vid=(0, 0, 1920, 1080), cap_font=48, cap_max=1400, cap_bottom=64),
    "9x16": dict(W=1080, H=1920, vid=(0, 400, 1080, 760), cap_font=40, cap_max=660, cap_bottom=1920 - 1240),
}


def groups(text, maxw):
    """Split a scene line into caption groups of <= maxw words, breaking after punctuation."""
    words, out, cur = text.split(), [], []
    for w in words:
        cur.append(w)
        if len(cur) >= maxw or w[-1] in ".,;:!?”":
            out.append(cur); cur = []
    if cur:
        out.append(cur)
    return [" ".join(g) for g in out]


def caption_groups(maxw):
    res = []
    for s, e, text in SCENES:
        if s >= 55.0:  # end card carries its own text
            continue
        gs = groups(text, maxw)
        weights = [len(g.split()) + 1 for g in gs]
        span = (e - s) - 0.35
        t = s + 0.2
        for g, w in zip(gs, weights):
            d = span * w / sum(weights)
            res.append((round(t, 3), round(d, 3), g))
            t += d
    return res


def chip_css(fmt):
    if fmt == "16x9":
        return f"""
.chip {{ position:absolute; }}
.chip.br {{ right:56px; bottom:170px; }}
.chip.tr {{ right:56px; top:40px; }}
.chip.tl {{ left:56px; top:40px; }}
.chip-in {{ display:inline-flex; align-items:center; gap:14px; padding:16px 26px; border-radius:12px;
  background:{C['ground']}; color:{C['ondark']}; font:700 36px/1.1 'BDInter',sans-serif;
  box-shadow:0 10px 30px rgba(7,20,48,.35); border-left:6px solid {C['accent']}; white-space:nowrap; }}
"""
    return f"""
.chip {{ position:absolute; left:120px; width:768px; top:300px; height:84px; display:flex; align-items:center; justify-content:center; }}
.chip-in {{ display:inline-flex; align-items:center; gap:12px; padding:14px 22px; border-radius:12px;
  background:{C['accent']}; color:#ffffff; font:700 32px/1.1 'BDInter',sans-serif; white-space:nowrap; }}
"""


def overlay_html(fmt):
    f = FMT[fmt]; W, H = f["W"], f["H"]
    chips, tweens = [], []
    for cid, s, e, text, pos, kind in CHIPS:
        mark = {"bad": '<span class="x"></span>', "good": '<span class="ok"></span>',
                "info": '<span class="dot"></span>', "step": ""}[kind]
        chips.append(f'<div id="{cid}" class="clip chip {pos}" data-start="{s}" data-duration="{round(e - s, 3)}">'
                     f'<div class="chip-in" id="{cid}-in">{mark}<span>{text}</span></div></div>')
        tweens.append(f'tl.fromTo("#{cid}-in", {{opacity:0, y:18}}, {{opacity:1, y:0, duration:0.35, ease:"power3.out"}}, {s});')
        tweens.append(f'tl.to("#{cid}-in", {{opacity:0, y:-10, duration:0.2, ease:"power2.in"}}, {round(e - 0.24, 3)});')

    # formula card (scene 6)
    if fmt == "16x9":
        card_css = f"""
#fcard {{ position:absolute; right:40px; top:128px; width:600px; }}
#fcard-in {{ background:{C['ground']}; border-radius:14px; padding:22px 26px; color:{C['ondark']};
  box-shadow:0 14px 40px rgba(7,20,48,.4); border-top:6px solid {C['accent']}; }}
#fcard .f {{ font:800 76px/1 'BDInter',sans-serif; letter-spacing:.5px; color:#fff; }}
#fcard .f .rel {{ color:{C['glow']}; }} #fcard .f .abs {{ color:#8fb4ff; }}

.lab {{ margin-top:16px; font:700 36px/1.2 'BDInter',sans-serif; display:flex; gap:10px; align-items:center; }}
.lab b {{ font-weight:800; min-width:120px; }}
#lab1 b {{ color:{C['glow']}; }} #lab2 b {{ color:#8fb4ff; }}
"""
    else:
        card_css = f"""
#fcard {{ position:absolute; left:120px; width:768px; top:296px; }}
#fcard-in {{ background:{C['ground']}; border-radius:12px; padding:10px 18px; color:{C['ondark']};
  border:3px solid {C['accent']}; display:flex; align-items:center; gap:18px; height:92px; }}
#fcard .f {{ font:800 42px/1 'BDInter',sans-serif; color:#fff; white-space:nowrap; }}
#fcard .f .rel {{ color:{C['glow']}; }} #fcard .f .abs {{ color:#8fb4ff; }}
.labs {{ position:relative; flex:1; height:70px; }}
.lab {{ position:absolute; inset:0; display:flex; flex-direction:column; justify-content:center; font:700 28px/1.1 'BDInter',sans-serif; }}
.lab b {{ font-weight:800; }}
#lab1 b {{ color:{C['glow']}; }} #lab2 b {{ color:#8fb4ff; }}
"""
    if fmt == "16x9":
        card = ('<div id="fcard" class="clip" data-start="28.5" data-duration="7.4"><div id="fcard-in">'
                f'<div class="f"><span class="eq">=</span><span class="rel">B3</span>&gt;<span class="abs">$E$4</span></div>'
                '<div class="lab" id="lab1"><b>B3</b><span>satır satır kayar</span></div>'
                '<div class="lab" id="lab2"><b>$E$4</b><span>hep hedef hücre</span></div>'
                '</div></div>')
    else:
        card = ('<div id="fcard" class="clip" data-start="28.5" data-duration="7.4"><div id="fcard-in">'
                f'<div class="f"><span class="eq">=</span><span class="rel">B3</span>&gt;<span class="abs">$E$4</span></div>'
                '<div class="labs"><div class="lab" id="lab1"><b>B3</b><span>satır satır kayar</span></div>'
                '<div class="lab" id="lab2"><b>$E$4</b><span>hep hedef hücre</span></div></div>'
                '</div></div>')
    # in 9x16 the step-3 chip and the card share the band: hide chip when card arrives
    tweens += [
        'tl.fromTo("#fcard-in", {opacity:0, scale:0.94}, {opacity:1, scale:1, duration:0.4, ease:"back.out(1.6)"}, 28.5);',
        'tl.fromTo("#lab1", {opacity:0, x:-14}, {opacity:1, x:0, duration:0.3, ease:"power3.out"}, 30.5);',
        'tl.fromTo("#lab2", {opacity:0, x:-14}, {opacity:1, x:0, duration:0.3, ease:"power3.out"}, 33.0);',
        'tl.to("#fcard-in", {opacity:0, duration:0.2, ease:"power2.in"}, 35.66);',
    ]
    if fmt == "9x16":
        tweens.append('tl.to("#lab1", {opacity:0, duration:0.2}, 32.8);')
        # step-3 chip ends before the card in the band
        for i, t in enumerate(tweens):
            if t.startswith('tl.to("#c-step3-in"'):
                tweens[i] = 'tl.to("#c-step3-in", {opacity:0, y:-10, duration:0.2, ease:"power2.in"}, 28.26);'
    markers_css = f"""
.dot {{ width:14px; height:14px; border-radius:50%; background:{C['glow']}; display:inline-block; }}
.ok {{ width:26px; height:14px; border-left:5px solid {C['glow']}; border-bottom:5px solid {C['glow']}; transform:rotate(-45deg) translateY(-4px); display:inline-block; }}
.x {{ position:relative; width:26px; height:26px; display:inline-block; }}
.x::before, .x::after {{ content:''; position:absolute; left:11px; top:-2px; width:5px; height:30px; background:#ffffff; border-radius:2px; }}
.x::before {{ transform:rotate(45deg); }} .x::after {{ transform:rotate(-45deg); }}
"""
    step3_dur = "2.3" if fmt == "9x16" else None
    body = "\n    ".join(chips)
    if step3_dur:
        body = body.replace('id="c-step3" class="clip chip tr" data-start="26.2" data-duration="9.7"',
                            'id="c-step3" class="clip chip tr" data-start="26.2" data-duration="2.3"')
        tweens = [t for t in tweens if '"#c-step3-in", {opacity:0, y:-10, duration:0.2, ease:"power2.in"}, 35.66' not in t]
    return f"""<template>
  <style>
    {FONT_FACE}
    #root {{ position:absolute; inset:0; font-family:'BDInter',sans-serif; }}
    {chip_css(fmt)}
    {markers_css}
    {card_css}
  </style>
  <div id="root" data-composition-id="overlays" data-width="{W}" data-height="{H}" data-layout-allow-overlap>
    {body}
    {card}
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    {chr(10).join('    ' + t for t in tweens).strip()}
    window.__timelines["overlays"] = tl;
  </script>
</template>
"""


def captions_html(fmt):
    f = FMT[fmt]; W, H = f["W"], f["H"]
    maxw = 5 if fmt == "16x9" else 4
    gs = caption_groups(maxw)
    items, tweens = [], []
    for i, (s, d, text) in enumerate(gs):
        gid = f"cap{i:02d}"
        items.append(f'<div id="{gid}" class="clip cap" data-start="{s}" data-duration="{d}">'
                     f'<span class="cap-in" id="{gid}-in">{html.escape(text, quote=False)}</span></div>')
        tweens.append(f'tl.fromTo("#{gid}-in", {{opacity:0, y:8}}, {{opacity:1, y:0, duration:0.14, ease:"power2.out"}}, {s});')
    if fmt == "16x9":
        pos = f"left:0; right:0; bottom:{f['cap_bottom']}px;"
    else:
        pos = f"left:120px; width:660px; bottom:{f['cap_bottom']}px;"
    return f"""<template>
  <style>
    {FONT_FACE}
    #root {{ position:absolute; inset:0; }}
    .cap {{ position:absolute; {pos} text-align:center; overflow:visible; }}
    .cap-in {{ display:inline-block; max-width:{f['cap_max']}px; padding:8px 18px; border-radius:10px;
      background:rgba(7,20,48,.78); color:#ffffff; font:700 {f['cap_font']}px/1.18 'BDInter',sans-serif;
      white-space:normal; }}
  </style>
  <div id="root" data-composition-id="captions" data-width="{W}" data-height="{H}">
    {chr(10).join('    ' + x for x in items).strip()}
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    {chr(10).join('    ' + t for t in tweens).strip()}
    window.__timelines["captions"] = tl;
  </script>
</template>
""", gs


def title_html(fmt):
    f = FMT[fmt]; W, H = f["W"], f["H"]
    if fmt == "16x9":
        css = f"""
#t-panel {{ position:absolute; left:120px; top:250px; width:1080px; padding:48px 56px 52px; border-radius:18px;
  background:{C['ground']}; color:{C['ondark']}; box-shadow:0 30px 80px rgba(7,20,48,.45); }}
#t-kicker {{ font:700 28px/1 'BDInter',sans-serif; letter-spacing:4px; color:{C['glow']}; }}
#t-head {{ margin-top:22px; font:800 66px/1.08 'BDInter',sans-serif; color:#fff; }}
#t-rule {{ margin-top:26px; width:120px; height:8px; border-radius:4px; background:{C['accent']}; }}
#t-sub {{ margin-top:24px; font:700 36px/1.2 'BDInter',sans-serif; color:{C['ondark']}; }}
#t-logo {{ position:absolute; right:56px; top:52px; height:46px; }}
"""
    else:
        css = f"""
#t-panel {{ position:absolute; left:120px; top:430px; width:768px; padding:36px 36px 40px; border-radius:18px;
  background:{C['ground']}; color:{C['ondark']}; box-shadow:0 30px 80px rgba(7,20,48,.45); }}
#t-kicker {{ font:700 28px/1.2 'BDInter',sans-serif; letter-spacing:2px; color:{C['glow']}; }}
#t-head {{ margin-top:18px; font:800 58px/1.1 'BDInter',sans-serif; color:#fff; }}
#t-rule {{ margin-top:22px; width:110px; height:8px; border-radius:4px; background:{C['accent']}; }}
#t-sub {{ margin-top:20px; font:700 34px/1.2 'BDInter',sans-serif; color:{C['ondark']}; }}
#t-logo {{ position:absolute; right:40px; top:44px; height:40px; }}
"""
    return f"""<template>
  <style>
    {FONT_FACE}
    #root {{ position:absolute; inset:0; font-family:'BDInter',sans-serif; }}
    {css}
  </style>
  <div id="root" data-composition-id="title" data-width="{W}" data-height="{H}">
    <div id="t-panel" class="clip" data-start="0" data-duration="5">
      <div id="t-kicker">EXCEL · KOŞULLU BİÇİMLENDİRME</div>
      <div id="t-head">Hedef sayıyı değiştir, renkler kendiliğinden güncellensin</div>
      <div id="t-rule"></div>
      <div id="t-sub">Bir kez kur, hep güncel kalsın.</div>
    </div>
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    tl.fromTo("#t-kicker", {{opacity:0, y:14}}, {{opacity:1, y:0, duration:0.35, ease:"power3.out"}}, 0.1);
    tl.fromTo("#t-head", {{opacity:0, y:22}}, {{opacity:1, y:0, duration:0.45, ease:"power3.out"}}, 0.22);
    tl.fromTo("#t-rule", {{scaleX:0}}, {{scaleX:1, transformOrigin:"left center", duration:0.4, ease:"power3.out"}}, 0.5);
    tl.fromTo("#t-sub", {{opacity:0, y:14}}, {{opacity:1, y:0, duration:0.35, ease:"power3.out"}}, 0.7);
    tl.to(["#t-kicker","#t-head","#t-rule","#t-sub"], {{opacity:0, duration:0.22, ease:"power2.in"}}, 4.72);
    window.__timelines["title"] = tl;
  </script>
</template>
"""


def endcard_html(fmt):
    f = FMT[fmt]; W, H = f["W"], f["H"]
    big = 150 if fmt == "16x9" else 104
    line = 52 if fmt == "16x9" else 44
    logo_h = 64 if fmt == "16x9" else 56
    top = "34%" if fmt == "16x9" else "36%"
    wrap_pos = "left:0; right:0;" if fmt == "16x9" else "left:120px; width:660px;"
    return f"""<template>
  <style>
    {FONT_FACE}
    #root {{ position:absolute; inset:0; font-family:'BDInter',sans-serif; }}
    #e-bg {{ position:absolute; inset:0; background:{C['ground']}; }}
    #e-mark {{ position:absolute; right:-80px; bottom:-80px; width:{int(W*0.42)}px; opacity:.06; }}
    #e-wrap {{ position:absolute; {wrap_pos} top:{top}; text-align:center; }}
    #e-f {{ font:800 {big}px/1 'BDInter',sans-serif; color:#fff; }}
    #e-f .rel {{ color:{C['glow']}; }} #e-f .abs {{ color:#8fb4ff; }}
    #e-line {{ margin-top:34px; font:700 {line}px/1.2 'BDInter',sans-serif; color:{C['ondark']}; }}
    #e-cta {{ margin-top:18px; font:600 {int(line*0.7)}px/1.2 'BDInter',sans-serif; color:{C['glow']}; }}
    #e-rule {{ margin:30px auto 0; width:140px; height:8px; border-radius:4px; background:{C['accent']}; }}
    #e-logo {{ position:absolute; left:0; right:0; margin:0 auto; bottom:{ '120' if fmt=='16x9' else '700'}px; height:{logo_h}px; }}
  </style>
  <div id="root" data-composition-id="endcard" data-width="{W}" data-height="{H}">
    <div id="e-bg" class="clip" data-start="0" data-duration="5"></div>
    <img id="e-mark" class="clip" data-start="0" data-duration="5" src="assets/brand/mark.svg" alt="" data-layout-ignore />
    <div id="e-wrap" class="clip" data-start="0" data-duration="5">
      <div id="e-f"><span>=</span><span class="rel">B3</span>&gt;<span class="abs">$E$4</span></div>
      <div id="e-rule"></div>
      <div id="e-line">Tek formül, hep güncel tablo.</div>
      <div id="e-cta">Kendi listenizde hemen deneyin.</div>
    </div>
    <img id="e-logo" class="clip" data-start="0" data-duration="5" src="assets/brand/logo-white.svg" alt="BilgiData" />
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    tl.fromTo("#e-f", {{opacity:0, scale:0.92}}, {{opacity:1, scale:1, duration:0.5, ease:"back.out(1.4)"}}, 0.1);
    tl.fromTo("#e-rule", {{scaleX:0}}, {{scaleX:1, duration:0.4, ease:"power3.out"}}, 0.45);
    tl.fromTo("#e-line", {{opacity:0, y:16}}, {{opacity:1, y:0, duration:0.4, ease:"power3.out"}}, 0.6);
    tl.fromTo("#e-cta", {{opacity:0, y:12}}, {{opacity:1, y:0, duration:0.4, ease:"power3.out"}}, 1.6);
    tl.fromTo("#e-logo", {{opacity:0}}, {{opacity:1, duration:0.4, ease:"power2.out"}}, 1.0);
    window.__timelines["endcard"] = tl;
  </script>
</template>
"""


def index_html(fmt):
    f = FMT[fmt]; W, H = f["W"], f["H"]; x, y, w, h = f["vid"]
    deco = ""
    if fmt == "9x16":
        deco = (f'<div id="bg" style="position:absolute; inset:0; background:linear-gradient(180deg,{C["ground"]} 0%,#0b1f4a 40%,{C["ground"]} 100%);"></div>\n'
                f'      <img id="bg-mark" src="assets/brand/mark.svg" alt="" style="position:absolute; left:-60px; top:40px; width:260px; opacity:.10;" />')
    return f"""<!doctype html>
<html lang="tr">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width={W}, height={H}" />
    <script src="assets/vendor/gsap.min.js"></script>
    <style>
      {FONT_FACE}
      :root {{ --ground: {C['ground']}; --ink: {C['ondark']}; --font-display: 'BDInter', sans-serif; }}
      * {{ margin:0; padding:0; box-sizing:border-box; }}
      html, body {{ margin:0; width:{W}px; height:{H}px; overflow:hidden; background:var(--ground); }}
      #root {{ position:relative; width:100%; height:100%; font-family:var(--font-display); }}
      #footage {{ position:absolute; left:{x}px; top:{y}px; width:{w}px; height:{h}px; object-fit:cover; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="60" data-width="{W}" data-height="{H}">
      {deco}
      <video id="footage" class="clip" src="assets/footage.mp4" muted playsinline
        data-start="0" data-duration="55" data-track-index="0" style="z-index:1"></video>
      <div id="title" data-composition-id="title" data-composition-src="compositions/title.html"
        data-start="3" data-duration="5" data-track-index="1" data-track-kind="graphics"
        data-width="{W}" data-height="{H}" style="z-index:2"></div>
      <div id="endcard" data-composition-id="endcard" data-composition-src="compositions/endcard.html"
        data-start="55" data-duration="5" data-track-index="1" data-track-kind="graphics"
        data-width="{W}" data-height="{H}" style="z-index:5"></div>
      <div id="overlays" data-composition-id="overlays" data-composition-src="compositions/overlays.html"
        data-start="0" data-duration="55" data-track-index="2" data-track-kind="graphics"
        data-width="{W}" data-height="{H}" style="z-index:3"></div>
      <div id="captions" data-composition-id="captions" data-composition-src="compositions/captions.html"
        data-start="0" data-duration="55" data-track-index="3" data-track-kind="captions"
        data-width="{W}" data-height="{H}" style="z-index:6"></div>
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = gsap.timeline({{ paused: true }});
    </script>
  </body>
</html>
"""


summary = {}
for fmt in FMT:
    d = ROOT / fmt
    (d / "compositions").mkdir(parents=True, exist_ok=True)
    (d / "index.html").write_text(index_html(fmt))
    (d / "compositions/title.html").write_text(title_html(fmt))
    (d / "compositions/endcard.html").write_text(endcard_html(fmt))
    (d / "compositions/overlays.html").write_text(overlay_html(fmt))
    cap, gs = captions_html(fmt)
    (d / "compositions/captions.html").write_text(cap)
    summary[fmt] = len(gs)
print(json.dumps(summary))
