"""Seite Heiraten in Hongkong (de, en). Wird von _bauen.py aufgerufen, nicht einzeln starten.
Texte: _heiraten_texte.py. Partnerlink: PARTNER unten."""
import os, html
from _heiraten_texte import T
HIER = os.path.dirname(os.path.abspath(__file__))
BASIS = 'https://pknauf.com'
PFAD = {'de': 'heiraten-hongkong', 'en': 'en/marry-in-hong-kong'}
PARTNER = {'de': 'https://marriageinhongkong.com/de/', 'en': 'https://marriageinhongkong.com/'}
WA = 'https://wa.me/66962961811'
NAME = {'de': 'Deutsch', 'en': 'English'}

CSS = '''
:root{--sky:#ffb49f;--ink:#3a0a1e;--red:#c4122f;--sea:#0f5a63;--bg:#fff;--soft:#ffe9e1;--line:#efc9bc;--card:#fff}
*{box-sizing:border-box;min-width:0}html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.6 Mulish,Sarabun,system-ui,sans-serif;overflow-x:clip}
h1,h2,h3{font-family:"DM Serif Display",Trirong,Georgia,serif;font-weight:400;line-height:1.1;margin:0;text-wrap:balance}
:lang(th) h1,:lang(th) h2,:lang(th) h3{font-family:Trirong,serif;font-weight:600;line-height:1.35}
h1{font-size:clamp(2.1rem,5.6vw,3.25rem)}h2{font-size:clamp(1.7rem,4vw,2.4rem);margin-bottom:18px}h3{font-size:1.3rem}
p{margin:0 0 14px;max-width:68ch}a{color:var(--red)}
.in{max-width:1120px;margin:auto;padding-inline:max(16px,4vw)}
.band{padding-block:clamp(40px,6vw,76px)}.soft{background:var(--soft)}.sea{background:var(--sea);color:#fff}.sea a{color:#fff}
header{background:var(--sky)}
nav{display:flex;flex-wrap:wrap;gap:6px 20px;justify-content:space-between;padding-block:14px;font-weight:700}
nav a{color:var(--ink);text-decoration:none;padding-block:8px;display:inline-block}nav span a{margin-left:18px}nav a[aria-current]{border-bottom:3px solid var(--red)}
.hero{padding-block:clamp(20px,4vw,48px) 8px}.hero p{font-size:1.15rem;max-width:56ch;margin:16px 0 20px}
header svg{display:block;width:100%;height:clamp(230px,36vw,430px)}
.btn{display:inline-block;background:var(--red);color:#fff;text-decoration:none;font-weight:800;padding:13px 22px;border-radius:999px;margin:0 10px 10px 0}
.btn.b{background:transparent;color:var(--ink);box-shadow:inset 0 0 0 2px var(--ink)}.sea .btn{background:#fff;color:var(--sea)}
a:focus-visible,summary:focus-visible{outline:3px solid var(--ink);outline-offset:3px}
.two{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,320px),1fr));gap:28px 48px}
.steps{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,210px),1fr));gap:28px}
.steps li{border-top:4px solid #fff;padding-top:14px}.steps b{display:block;font-size:1.05rem;margin-bottom:4px}.steps i{font-style:normal;font-family:"DM Serif Display",Trirong,serif;font-size:1.65rem;display:block;line-height:1.3;margin-bottom:6px}
table{border-collapse:collapse;width:100%}td,th{text-align:left;padding:13px 14px 13px 0;border-bottom:1px solid var(--line);vertical-align:top}td.n{white-space:nowrap;font-weight:800;text-align:right;padding-right:0}
.warn{background:var(--ink);color:#fff;padding:22px 24px;border-radius:14px;margin-top:28px}.warn h3{margin-bottom:8px}.warn p{margin:0}
.pk{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,250px),1fr));gap:18px;margin:22px 0}.pk div{background:var(--card);border-radius:14px;padding:22px}.pk strong{font-size:1.9rem;display:block;margin:6px 0;color:var(--red)}
ul{padding-left:20px;margin:0 0 14px}li{margin-bottom:7px}
details{border-bottom:1px solid var(--line);padding:4px 0}summary{cursor:pointer;font-weight:800;padding:12px 0}
p.code{background:#fff;border:3px solid var(--red);border-radius:14px;padding:16px 20px;font-size:1.1rem}.code b{color:var(--red);font-weight:800}
small,.s{font-size:.88rem}footer{background:var(--ink);color:#fff;padding-block:30px;font-size:.92rem}footer a{color:#fff}
@media(max-width:560px){nav span a{margin:0 16px 0 0}.land td,.land th{display:block;border:0;padding:3px 0}.land tr{display:block;border-bottom:1px solid var(--line);padding:12px 0}.land thead{display:none}}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
'''

def turm(x, w, h, f): return f'<rect x="{x}" y="{300-h}" width="{w}" height="{h+20}" fill="{f}"/>'
def fenster(x, w, h):
    return ''.join(f'<rect x="{a}" y="{b}" width="5" height="8" fill="#ffe08a" opacity="{.9 if (a*7+b)%3 else .25}"/>' for a in range(x+8, x+w-8, 13) for b in range(300-h+14, 288, 20))
VORN = [(20,56,120),(84,44,170),(136,60,100),(205,50,190),(262,66,130),(336,40,215),(384,70,150),(462,48,110),(700,60,135),(768,46,200),(822,70,120),(900,48,175),(956,62,140),(1026,50,205),(1084,70,115),(1160,60,160)]
BILD = f'''<svg viewBox="0 0 1200 430" preserveAspectRatio="xMidYMax slice" role="img" aria-label="ALT">
<defs><linearGradient id="h" x2="0" y2="1"><stop stop-color="#ffb49f"/><stop offset="1" stop-color="#ffd6a8"/></linearGradient><linearGradient id="w" x2="0" y2="1"><stop stop-color="#e98579"/><stop offset="1" stop-color="#0f5a63"/></linearGradient></defs>
<rect width="1200" height="320" fill="url(#h)"/><circle cx="600" cy="205" r="72" fill="#fff1d6"/>
<path d="M0 235Q120 130 260 190T520 215Q640 165 760 200T980 135Q1100 120 1200 210V320H0Z" fill="#e98f80"/>
{''.join(turm(x+18,w,int(h*.8)+18,'#c4626a') for x,w,h in VORN)}
{''.join(turm(x,w,h,'#7a2444')+fenster(x,w,h) for x,w,h in VORN)}
<path d="M536 310V96l20-34 20 34v214Z" fill="#5d1836"/><path d="M556 62V22" stroke="#5d1836" stroke-width="4"/>
<rect y="300" width="1200" height="130" fill="url(#w)"/>
<g stroke="#ffd6a8" stroke-width="3" stroke-linecap="round" opacity=".7"><path d="M560 322h80M540 338h118M572 354h70M200 330h60M930 334h80M80 360h50M1040 366h70"/></g>
<g transform="translate(770 304)"><path d="M0 34H250L228 66H22Z" fill="#17684a"/><rect x="18" y="8" width="214" height="27" fill="#fff"/><rect x="34" y="-16" width="182" height="24" fill="#fff"/><path d="M26-18H224l-8-8H34Z" fill="#17684a"/><rect x="112" y="-50" width="26" height="26" fill="#17684a"/><rect x="112" y="-42" width="26" height="6" fill="#fff"/>
<g fill="#7a2444">{''.join(f'<rect x="{x}" y="14" width="12" height="12"/>' for x in range(30,220,20))}{''.join(f'<rect x="{x}" y="-10" width="12" height="11"/>' for x in range(46,206,20))}</g></g>
<rect y="404" width="1200" height="26" fill="#3a0a1e"/>
<g transform="translate(330 256)"><path d="M58 44q26-6 32 18l4 86H40l4-86q2-14 14-18Z" fill="#2a1030"/><circle cx="66" cy="26" r="17" fill="#c98a6b"/><path d="M48 24q2-22 20-20 18 2 15 18-12-9-35 2Z" fill="#2b1512"/><path d="M62 44l5 22 6-22Z" fill="#fff"/>
<path d="M22 50q-16 2-14 28l6 14-34 56h70l-14-58 6-18q0-20-20-22Z" fill="#fff"/><path d="M14 92l-34 56h22Z" fill="#ffdccf"/><circle cx="22" cy="32" r="16" fill="#d9a077"/><path d="M6 36q-4-24 17-25 18 0 16 20-12-10-22-6-1 22-10 34-9-8-1-23Z" fill="#1d0d10"/><path d="M36 62q12 14 22 12" stroke="#d9a077" stroke-width="7" stroke-linecap="round" fill="none"/>
<g><circle cx="58" cy="76" r="7" fill="#c4122f"/><circle cx="67" cy="72" r="7" fill="#ff7d72"/><circle cx="66" cy="81" r="7" fill="#c4122f"/></g></g></svg>'''

def seite(l):
    t = T[l]; e = html.escape
    link = lambda x: f'/{PFAD[x]}/'
    alt = ''.join(f'<link rel="alternate" hreflang="{x}" href="{BASIS}/{PFAD[x]}/">' for x in PFAD) + f'<link rel="alternate" hreflang="x-default" href="{BASIS}/{PFAD["en"]}/">'
    li = lambda a: '<ul>' + ''.join(f'<li>{x}</li>' for x in a) + '</ul>'
    pl = f'href="{PARTNER[l]}" rel="sponsored noopener"'
    return f'''<!DOCTYPE html><html lang="{l}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(t['titel'])}</title><meta name="description" content="{e(t['besch'])}"><link rel="canonical" href="{BASIS}/{PFAD[l]}/">{alt}
<meta property="og:title" content="{e(t['titel'])}"><meta property="og:description" content="{e(t['besch'])}"><meta property="og:type" content="website"><meta property="og:image" content="{BASIS}/peter.jpg"><link rel="icon" href="/peter.jpg"><meta property="og:url" content="{BASIS}/{PFAD[l]}/">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=DM+Serif+Display&family=Mulish:wght@400;700;800&display=swap"><style>{CSS}</style></head><body>
<header><div class="in"><nav><a href="{BASIS}/{'en/' if l!='de' else ''}">Peter in Udon</a><span>{''.join(f'<a href="{link(x)}" lang="{x}" hreflang="{x}"{" aria-current=page" if x==l else ""}>{NAME[x]}</a>' for x in PFAD)}</span></nav>
<div class="hero"><h1>{t['h1']}</h1><p>{t['claim']}</p><a class="btn" href="#paket">{t['knopf1']}</a><a class="btn b" href="#ablauf">{t['knopf2']}</a></div></div>{BILD.replace('ALT', e(t['alt']))}</header>
<main>
<section class="band"><div class="in two">{''.join(f'<div><h3 style="font-size:1.7rem;margin-bottom:10px">{a}</h3><p>{b}</p></div>' for a,b in t['wer'])}</div></section>
<section class="band sea" id="ablauf"><div class="in"><h2>{t['ablauf']}</h2><ol class="steps">{''.join(f'<li><i>{a}</i><b>{b}</b>{c}</li>' for a,b,c in t['schritte'])}</ol></div></section>
<section class="band"><div class="in"><h2>{t['brauch']}</h2><div class="two">{''.join(f'<div><h3 style="margin-bottom:10px">{a}</h3>{li(b)}</div>' for a,b in t['papiere'])}</div>
<div class="warn"><h3>{t['warn'][0]}</h3><p>{t['warn'][1]}</p></div></div></section>
<section class="band soft"><div class="in"><h2>{t['recht']}</h2><p>{t['recht_p']}</p><table class="land"><thead><tr>{''.join(f'<th>{x}</th>' for x in t['kopf'])}</tr></thead><tbody>{''.join('<tr><th>'+a+'</th><td>'+b+'</td><td>'+c+'</td></tr>' for a,b,c in t['laender'])}</tbody></table></div></section>
<section class="band"><div class="in two"><div><h2>{t['kosten']}</h2><p>{t['kosten_p']}</p></div><table>{''.join(f'<tr><td>{a}</td><td class="n">{b}</td></tr>' for a,b in t['preise'])}</table></div></section>
<section class="band soft" id="paket"><div class="in"><h2>{t['agentur']}</h2><p>{t['agentur_p']}</p><div class="pk">{''.join(f'<div><h3>{a}</h3><strong>{b}</strong>{c}</div>' for a,b,c in t['pakete'])}</div><p class="code">{t['code']}</p><a class="btn" {pl}>{t['agentur_k']}</a><p class="s">{t['anzeige']}</p></div></section>
<section class="band"><div class="in"><h2>{t['fragen']}</h2>{''.join(f'<details{" open" if i==0 else ""}><summary>{a}</summary><p>{b}</p></details>' for i,(a,b) in enumerate(t['faq']))}</div></section>
<section class="band sea"><div class="in"><h2>{t['peter']}</h2><p>{t['peter_p']}</p><a class="btn" href="{WA}">WhatsApp</a></div></section></main>
<footer><div class="in"><p>{t['stand']}</p><p>{t['quellen']}: <a href="https://www.immd.gov.hk/eng/marriage/Registration_of_a_Marriage.html">Immigration Department Hong Kong</a> · <a href="https://www.immd.gov.hk/eng/faq/marriage-registration.html">FAQ</a> · <a href="https://www.hcch.net/en/states/authorities/details3/?aid=633">Apostille Hong Kong</a> · {t['q2']}</p>
<p>© 2026 Peter Knauf · c/o Luxfox Limited, Unit 1603, 16/F, The L. Plaza, 367–375 Queen's Road Central, Sheung Wan, Hong Kong · <a href="https://luxfox.net/impressum.html">{t['impr']}</a> · <a href="https://luxfox.net/datenschutz.html">{t['ds']}</a></p></div></footer></body></html>'''

STAND = '2026-12-29'
def baue():
    for l in PFAD:
        os.makedirs(PFAD[l], exist_ok=True)
        open(PFAD[l] + '/index.html', 'w', encoding='utf-8').write(seite(l))
    return [(f'/{PFAD[l]}/', STAND) for l in PFAD]
