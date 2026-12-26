"""Englische Fassung von pknauf.com unter /en/. Wird von _bauen.py aufgerufen, nicht einzeln starten.
Beiträge: _beitraege_en/JJJJ-MM-TT-slug.md, Kopf wie im Deutschen plus "de: <deutscher slug>".
Zeile VIDEO im Text = Videoblock. Liegt videos/en-<deutscher slug>.mp4 vor, wird das englische Video gezeigt,
sonst das deutsche mit Hinweis. Kopffeld "youtube:" (optional) = Kennung des englischen YouTube-Videos."""
import os, re, html, glob, json, datetime, markdown

BASIS = 'https://pknauf.com'
CSS = open('_vorlage/stil.css', encoding='utf-8').read()
MON = ['January','February','March','April','May','June','July','August','September','October','November','December']
WA = 'https://wa.me/66962961811'
WA_TXT = WA + '?text=Hello%20Peter%2C%20I%27m%20coming%20to%20the%20get-together%20on%20Sunday.'
MAPS = 'https://www.google.com/maps/search/?api=1&query=17.421264,102.819447'
def lang(d): return f'{d.day} {MON[d.month-1]} {d.year}'
def kurz(d): return f'{d.day} {MON[d.month-1][:3]}'

def lade():
    posts = []
    for f in sorted(glob.glob('_beitraege_en/*.md')):
        kopf, text = open(f, encoding='utf-8').read().split('\n---\n', 1)
        m = {k.strip(): v.strip() for k, v in (z.split(':', 1) for z in kopf.strip().split('\n'))}
        m['slug'] = re.sub(r'^\d{4}-\d{2}-\d{2}-', '', os.path.basename(f)[:-3])
        m['d'] = datetime.date.fromisoformat(m['datum'])
        m['html'] = markdown.markdown(text.replace('VIDEO', video(m), 1), extensions=['extra'])
        posts.append(m)
    return posts

def video(m):
    de = m['de']; en = f'videos/en-{de}.mp4'; hat = os.path.exists(en)
    datei = en if hat else f'videos/{de}.mp4'
    bild = f'videos/en-{de}.jpg' if os.path.exists(f'videos/en-{de}.jpg') else f'videos/{de}.jpg'
    v = m.get("v", "1")
    note = '' if hat else '<p style="text-align:center" class="datum">The video is in German. The English version is in the works, the full text is below.</p>'
    yt = f'<p style="text-align:center"><a href="https://youtu.be/{m["youtube"]}">Watch on YouTube</a></p>' if m.get('youtube') else ''
    return (f'<video controls playsinline preload="metadata" poster="/{bild}" style="width:100%;max-width:420px;display:block;margin:0 auto 22px;border-radius:14px">\n'
            f'<source src="/{datei}?v={v}" type="video/mp4">\n</video>\n\n{note}{yt}')

def pfade(): return {p['de']: f'/en/blog/{p["slug"]}/' for p in lade()}

def seite(titel, besch, pfad, inhalt, de, extra=''):
    t, b = html.escape(titel), html.escape(besch)
    return f'''<!DOCTYPE html>
<html lang="en"><head>
<meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{t}</title>
<meta name="description" content="{b}">
<link rel="canonical" href="{BASIS}{pfad}"><link rel="alternate" hreflang="en" href="{BASIS}{pfad}"><link rel="alternate" hreflang="de" href="{BASIS}{de}"><link rel="alternate" hreflang="x-default" href="{BASIS}{de}">
<meta property="og:title" content="{t}"><meta property="og:description" content="{b}">
<meta property="og:type" content="{'website' if pfad=='/en/' else 'article'}"><meta property="og:locale" content="en_GB"><meta property="og:site_name" content="Peter in Udon"><meta name="twitter:card" content="summary_large_image"><meta name="author" content="Peter Knauf"><meta property="og:url" content="{BASIS}{pfad}"><meta property="og:image" content="{BASIS}/peter.jpg">
<link rel="icon" href="/peter.jpg">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Literata:opsz,wght@7..72,400;7..72,600&family=Public+Sans:wght@500;600;700;800;900&display=swap" rel="stylesheet">
<style>{CSS}</style>{extra}
</head><body><div class="wrap">
<div class="nav"><a class="name" href="/en/">Peter in Udon</a>
<nav><a href="/en/#story">My story</a><a href="/en/get-together/">Get-together</a><a href="/en/#apps">Apps</a><a href="{de}" lang="de" hreflang="de">Deutsch</a></nav></div>
{inhalt}
<footer>© 2026 Peter Knauf · c/o Luxfox Limited, Unit 1603, 16/F, The L. Plaza, 367–375 Queen's Road Central, Sheung Wan, Hong Kong<br>
<a href="https://luxfox.net/impressum.html">Legal notice</a> · <a href="https://luxfox.net/datenschutz.html">Privacy</a><br>
Some links to the apps lead to partners. If someone books through them, Luxfox receives a small commission. The price stays the same.</footer>
</div></body></html>'''

def eintrag(p):
    return (f'<a class="eintrag" href="/en/blog/{p["slug"]}/"><time datetime="{p["datum"]}">{kurz(p["d"])}</time>'
            f'<div><h3>{html.escape(p["titel"])}</h3><p>{html.escape(p["teaser"])}</p></div></a>')

DATUM_JS = f'''<script>
(function(){{var e=document.getElementById('stammDatum');if(!e)return;
var jetzt=new Date(new Date().toLocaleString('en-US',{{timeZone:'Asia/Bangkok'}}));
var d=new Date(jetzt);d.setHours(17,0,0,0);
while(d.getDay()!==0||d<jetzt)d.setDate(d.getDate()+1);
var m={MON};e.textContent='Sunday, '+d.getDate()+' '+m[d.getMonth()]+' '+d.getFullYear()+', from 3 pm';
var t=document.getElementById('stTag'),k=document.getElementById('stMon');if(t)t.textContent=d.getDate();if(k)k.textContent=m[d.getMonth()].slice(0,3)+' · Sun';}})();
</script>'''

def treff(mehr=True):
    return f'''<section class="box stamm">
<div class="st-datum"><b id="stTag">3 pm</b><span id="stMon">Sun</span></div>
<div><h2>German-speaking get-together, every Sunday</h2>
<p class="wann" id="stammDatum">Every Sunday, from 3 pm</p>
<p>We mostly speak German, but English speakers are just as welcome.</p>
<p>At Lexy's Smoothie Lab, my girlfriend's shop, in Ban Sam Phrao.</p>
<p><strong>A warm waffle with vanilla ice cream and whipped cream plus a coffee of your choice, together 99 baht.</strong> Or a cold beer and small snacks.</p>
<p>Everyone orders what they like, there is no programme. Everyone is welcome. We have board games and cards.</p>
<p>We are still building this up, and not everything is perfect yet. Special requests? Just ask on WhatsApp beforehand :)</p>
<p>Suggestions for better times are welcome.</p>
<p><strong>How to find us:</strong> At HomePro and Kubota go over the bridge, then 700 metres straight on, and you're there.</p></div>
<div class="btns"><a class="btn wa" href="{WA_TXT}">I'm coming (WhatsApp)</a>
<a class="btn hell" href="{MAPS}">Directions in Google Maps</a>
<a class="btn hell" href="https://100blend.com/">See the menu</a>
{'<a class="btn hell" href="/en/get-together/">More</a>' if mehr else ''}</div>
</section>'''

def schreib(pfad, text):
    ordner = pfad.strip('/'); os.makedirs(ordner, exist_ok=True)
    open(ordner + '/index.html', 'w', encoding='utf-8').write(text)

def baue():
    posts = lade()
    person = {"@type":"Person","@id":BASIS+"/#peter","name":"Peter Knauf","url":BASIS+"/"}
    ld = lambda o: '<script type="application/ld+json">' + json.dumps(o, ensure_ascii=False) + '</script>'
    start = f'''<section class="hero"><div>
<h1>Ill, once broke, emigrated anyway.</h1>
<p class="claim">I'm Peter Knauf, born in 1967, a German pensioner in Udon Thani. I write here under my real name about what life in Thailand is really like, and every Sunday I invite people to a get-together.</p>
<p><a class="btn" href="/en/blog/{posts[0]['slug']}/">My story from Episode 1</a> <a class="btn hell" href="/en/get-together/">The get-together</a></p></div>
<img src="/peter.jpg" alt="Peter Knauf" width="400" height="400"></section>
<section class="box liste" id="story"><h2>My story: From Millionaire to Dishwasher</h2><p>All episodes of my story, to watch and to read. New episodes keep coming.</p>{''.join(eintrag(p) for p in posts)}</section>
{treff()}
<div class="box grid2" id="apps">
<section><h2>My apps, free of charge</h2><p>More than 25 helpers for life in Thailand. This one is available in English:</p>
<ul class="appliste"><li><a href="https://luxfox.net/app/">Euro–Baht converter</a> with price camera (tap EN at the top)</li></ul>
<p>The other apps are in German so far.</p>
<a class="btn" href="https://luxfox.net/apps/">Open all apps (German)</a></section>
<section><h2>What else I do</h2><p>My company <strong>Luxfox Limited</strong> is based in Hong Kong and works internationally: wellness products, software and digital services.</p>
<a class="btn hell" href="https://luxfox.net">luxfox.net</a></section>
</div>
<section class="box"><h2>Contact me directly</h2><p>No call centre here, you'll hear from me.</p>
<a class="btn wa" href="{WA}">WhatsApp</a><a class="btn hell" href="mailto:peter@luxfox.net">peter@luxfox.net</a></section>
{DATUM_JS}'''
    schreib('/en/', seite('Peter in Udon · Peter Knauf: ill, once broke, emigrated anyway',
        'Peter Knauf, a German pensioner in Udon Thani, tells his story honestly: from millionaire to dishwasher, and why he emigrated to Thailand despite illness.',
        '/en/', start, '/', ld({"@context":"https://schema.org","@type":"WebSite","url":BASIS+"/en/","name":"Peter in Udon","inLanguage":"en","publisher":person})))
    for p in posts:
        pf = f'/en/blog/{p["slug"]}/'
        schreib(pf, seite(p['titel'] + ' · Peter in Udon', p['teaser'], pf, f'''<article class="box" style="margin-top:26px"><span class="rub">{html.escape(p["rubrik"])}</span>
<h1>{html.escape(p["titel"])}</h1><p class="datum">{lang(p["d"])} · Peter Knauf, Udon Thani</p>
{p["html"]}</article>
<p style="text-align:center"><a class="btn hell" href="/en/#story">All episodes</a></p>''', f'/blog/{p["de"]}/',
            ld({"@context":"https://schema.org","@type":"BlogPosting","headline":p['titel'][:110],"description":p['teaser'],"datePublished":p['datum'],"inLanguage":"en","image":BASIS+"/peter.jpg","mainEntityOfPage":BASIS+pf,"author":person})))
    schreib('/en/get-together/', seite('German-speaking get-together in Udon Thani · every Sunday 3 pm',
        'Get-together for German speakers in Udon Thani, English speakers welcome: every Sunday from 3 pm at the Smoothie Lab in Ban Sam Phrao.',
        '/en/get-together/', treff(False) + f'''<article class="box">
<p>In Pattaya I met someone who speaks German on every corner. In Udon Thani it's different. Many of us live here, but everyone keeps to themselves, spread across the villages. I'd like to change that.</p>
<h2>Where</h2><p>At <strong>Lexy's Smoothie Lab</strong>, my girlfriend's shop, in Ban Sam Phrao. There is a shady terrace and an air-conditioned room at 24 degrees, free parking and Wi-Fi.</p>
<h2>What to expect</h2><p>No club, no fee, no programme. Coffee, freshly baked waffles, and people with the same questions as you: visa, doctors, bank, driving licence, tradesmen.</p>
<p>Whether you've lived here for twenty years or are only thinking about moving: you are welcome. Partners too, of course.</p>
<h2>Let me know</h2><p>You don't have to register. But if you send me a short message on WhatsApp beforehand, I know how many tables to put together: <a href="{WA_TXT}">WhatsApp to Peter</a></p>
<p>See you on Sunday.</p><p>Peter</p></article>{DATUM_JS}''', '/stammtisch/'))
    neu = max(p['datum'] for p in posts)
    return [('/en/', neu), ('/en/get-together/', neu)] + [(f'/en/blog/{p["slug"]}/', p['datum']) for p in posts]
