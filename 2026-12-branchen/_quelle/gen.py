import sys, json
sys.path.insert(0, '/tmp/sm')
from video import CSS, FONTS, ARROW, an

D = json.load(open(sys.argv[1]))
X = """
.big{font:700 120px/.95 'Inter Tight';letter-spacing:-.06em}
.big em{font-family:Newsreader;font-style:italic;font-weight:380;letter-spacing:-.03em;color:var(--orange)}
.kick{font:500 30px 'Geist Mono';letter-spacing:.14em;text-transform:uppercase;color:var(--orange)}
.sub{font:300 44px/1.35 Geist;letter-spacing:-.02em;color:#6b655e}
.ck{position:absolute;display:flex;align-items:center;gap:28px;font:400 48px/1.15 Geist;letter-spacing:-.03em}
.ck i{flex:none;width:64px;height:64px;border-radius:50%;background:var(--orange);display:grid;place-items:center;font:700 34px 'Inter Tight';font-style:normal;color:#161513}
.num{position:absolute;font:340 420px/1 Fraunces;color:rgba(255,107,44,.16);letter-spacing:-.05em}
.bg{position:absolute;inset:0;background:#151412}
.chap{position:absolute;font:500 26px 'Geist Mono';letter-spacing:.14em;text-transform:uppercase;color:#8a847c}
.bar{position:absolute;left:0;bottom:0;height:10px;background:var(--orange)}
.tag{position:absolute;font:500 26px 'Geist Mono';letter-spacing:.12em;text-transform:uppercase;color:#161513;background:#fff;border-radius:999px;padding:14px 26px}
"""

def build(vertical):
    W, H = (1080, 1920) if vertical else (1920, 1080)
    TIP = 5.5 if vertical else 13.0
    t = 0.0
    L = []
    lx = 80 if vertical else 140
    L.append(f'<div class="logo" style="top:{90 if vertical else 80}px;left:{lx}px;color:#161513">Studio <i>Reibold</i></div>')
    # Intro
    ti = 4.5 if vertical else 7.0
    o = ("out", ti - .4, .35)
    if vertical:
        L.append(f'<div class="kick abs" style="left:{lx}px;top:640px;{an(("in",.1,.4),o)}">{D["kick"]}</div>')
        L.append(f'<div class="big abs" style="left:{lx-4}px;top:710px;width:940px;font-size:128px;{an(("in",.2,.5),o)}">{D["title"]}</div>')
        L.append(f'<div class="sub abs" style="left:{lx}px;top:1340px;width:900px;font-size:46px;{an(("in",.8,.5),o)}">{D["sub"]}</div>')
    else:
        L.append(f'<div class="kick abs" style="left:{lx}px;top:290px;{an(("in",.2,.5),o)}">{D["kick"]}</div>')
        L.append(f'<div class="big abs" style="left:{lx-4}px;top:360px;width:1640px;font-size:150px;{an(("in",.4,.7),o)}">{D["title"]}</div>')
        L.append(f'<div class="sub abs" style="left:{lx+2}px;top:820px;width:1400px;{an(("in",1.4,.6),o)}">{D["sub"]}</div>')
    t = ti
    for n, tip in enumerate(D['tips']):
        t0, t1 = t, t + TIP
        o = ("out", t1 - .4, .35)
        if vertical:
            L.append(f'<div class="num" style="right:40px;top:300px;{an(("fade",t0,.4),o)}">{n+1}</div>')
            L.append(f'<div class="kick abs" style="left:{lx}px;top:700px;{an(("in",t0+.05,.35),o)}">Tipp {n+1} von {len(D["tips"])}</div>')
            L.append(f'<div class="big abs" style="left:{lx-4}px;top:770px;width:930px;font-size:104px;{an(("in",t0+.15,.45),o)}">{tip["h"]}</div>')
            L.append(f'<div class="sub abs" style="left:{lx}px;top:1330px;width:900px;font-size:44px;color:#3d3833;{an(("in",t0+.7,.45),o)}">{tip["s"]}</div>')
        else:
            L.append(f'<div class="kick abs" style="left:{lx}px;top:250px;{an(("in",t0+.1,.5),o)}">Tipp {n+1} von {len(D["tips"])}</div>')
            L.append(f'<div class="big abs" style="left:{lx-4}px;top:320px;width:760px;font-size:96px;{an(("in",t0+.3,.6),o)}">{tip["h"]}</div>')
            for i, b in enumerate(tip['b']):
                L.append(f'<div class="ck" style="left:960px;width:820px;top:{300+i*170}px;{an(("inL",t0+1.4+i*.9,.45),o)}"><i>{"✓"}</i>{b}</div>')
            L.append(f'<div class="chap" style="left:{lx}px;bottom:90px;width:1600px;{an(("fade",t0+.2,.4),o)}">{tip["s"]}</div>')
        t = t1
    # Bridge
    tb = 5.0 if vertical else 8.0
    o = ("out", t + tb - .4, .35)
    fsb = 116 if vertical else 140
    wb = 940 if vertical else 1640
    top = 720 if vertical else 330
    L.append(f'<div class="big abs" style="left:{lx-4}px;top:{top}px;width:{wb}px;font-size:{fsb}px;{an(("in",t+.1,.6),o)}">{D["bridge"]}</div>')
    t += tb
    # Pitch (dark)
    tp = 9.0 if vertical else 14.0
    tc = 6.0 if vertical else 9.0
    end = t + tp + tc
    L.append(f'<div class="bg" style="{an(("fade",t,.5))}"></div>')
    L.append(f'<div class="logo" style="top:{90 if vertical else 80}px;left:{lx}px;color:#f4f1ec;{an(("fade",t+.2,.4))}">Studio <i>Reibold</i></div>')
    o = ("out", t + tp - .4, .35)
    if vertical:
        L.append(f'<div class="kick abs" style="left:{lx}px;top:420px;{an(("in",t+.3,.4),o)}">{D["pitch_kick"]}</div>')
        L.append(f'<div class="big abs" style="left:{lx-4}px;top:490px;width:940px;font-size:90px;color:#f4f1ec;{an(("in",t+.4,.5),o)}">{D["pitch_h"]}</div>')
        L.append(f'<div class="abs" style="left:{lx-8}px;top:900px;font:340 220px/1 Fraunces;color:#f4f1ec;letter-spacing:-.03em;{an(("pop",t+1.2,.6),o)}">990 <span style="color:#ff6b2c">€</span></div>')
        L.append(f'<div class="abs" style="left:{lx}px;top:1140px;font:500 28px \'Geist Mono\';letter-spacing:.12em;text-transform:uppercase;color:#a39c93;{an(("in",t+1.5,.4),o)}">Festpreis netto · {D["pitch_for"]}</div>')
        for i, c in enumerate(D['pitch_ck']):
            L.append(f'<div class="ck" style="left:{lx}px;top:{1230+i*100}px;color:#f4f1ec;font-size:44px;{an(("inL",t+2+i*.5,.4),o)}"><i>✓</i>{c}</div>')
    else:
        L.append(f'<div class="kick abs" style="left:{lx}px;top:230px;{an(("in",t+.4,.5),o)}">{D["pitch_kick"]}</div>')
        L.append(f'<div class="big abs" style="left:{lx-4}px;top:300px;width:820px;font-size:78px;color:#f4f1ec;{an(("in",t+.6,.6),o)}">{D["pitch_h"]}</div>')
        L.append(f'<div class="abs" style="left:{lx-10}px;top:720px;font:340 200px/1 Fraunces;color:#f4f1ec;letter-spacing:-.03em;{an(("pop",t+2,.7),o)}">990 <span style="color:#ff6b2c">€</span></div>')
        L.append(f'<div class="abs" style="left:{lx}px;top:940px;font:500 28px \'Geist Mono\';letter-spacing:.12em;text-transform:uppercase;color:#a39c93;{an(("in",t+2.4,.5),o)}">Festpreis netto · {D["pitch_for"]}</div>')
        for i, c in enumerate(D['pitch_ck']):
            L.append(f'<div class="ck" style="left:1040px;width:760px;top:{280+i*130}px;color:#f4f1ec;{an(("inL",t+3+i*.7,.45),o)}"><i>✓</i>{c}</div>')
    t += tp
    # CTA
    if vertical:
        L.append(f'<div class="big abs" style="left:{lx-4}px;top:640px;width:940px;font-size:112px;color:#f4f1ec;{an(("in",t+.2,.5))}">{D["cta_h"]}</div>')
        L.append(f'<div class="sub abs" style="left:{lx}px;top:1180px;width:900px;color:#d6cfc5;{an(("in",t+.8,.5))}">{D["cta_s"]}</div>')
        L.append(f'<div class="abs" style="left:{lx-4}px;top:1420px;{an(("in",t+1.3,.5))}"><div class="btn" style="{an(("btnpulse",t+2,1.2,"ease-in-out","both"))}">studio-reibold.de<span class="ar">{ARROW}</span></div></div>')
    else:
        L.append(f'<div class="big abs" style="left:{lx-4}px;top:280px;width:1640px;font-size:140px;color:#f4f1ec;{an(("in",t+.2,.6))}">{D["cta_h"]}</div>')
        L.append(f'<div class="sub abs" style="left:{lx+2}px;top:640px;width:1500px;color:#d6cfc5;{an(("in",t+1,.6))}">{D["cta_s"]}</div>')
        L.append(f'<div class="abs" style="left:{lx-4}px;top:820px;{an(("in",t+1.6,.5))}"><div class="btn" style="{an(("btnpulse",t+2.4,1.2,"ease-in-out","both"))}">studio-reibold.de<span class="ar">{ARROW}</span></div></div>')
    L.append(f'<div class="bar" style="{an(("grow",0,end,"linear","both"))}"></div>')
    kf = f'@keyframes grow{{from{{width:0}}to{{width:{W}px}}}}'
    html = f'<!doctype html><html><head><meta charset="utf-8">{FONTS}<style>{CSS}{X}{kf}.c{{width:{W}px}}</style></head><body style="margin:0"><div class="c" style="height:{H}px">{"".join(L)}</div></body></html>'
    return html, end

for v in (False, True):
    html, end = build(v)
    name = D['slug'] + ('-reel' if v else '-yt')
    open(f'/tmp/bv/{name}.html', 'w').write(html)
    print(name, round(end, 1))
