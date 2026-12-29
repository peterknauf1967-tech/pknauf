#!/usr/bin/env python3
"""pknauf.com bauen: python3 _bauen.py
Beiträge liegen als Markdown in _beitraege/JJJJ-MM-TT-kurzname.md (Kopf: titel, rubrik, datum, teaser, dann ---).
Erzeugt index.html, blog/, stammtisch/, feed.xml, sitemap.xml. Nur was in _beitraege/ liegt, wird veröffentlicht.
ACHTUNG: Das Repo ist öffentlich. Entwürfe NICHT hier ablegen."""
import os, re, html, glob, datetime, markdown
from email.utils import format_datetime

BASIS = 'https://pknauf.com'
HIER = os.path.dirname(os.path.abspath(__file__))
os.chdir(HIER)
CSS = open('_vorlage/stil.css', encoding='utf-8').read()
MONATE = ['Januar','Februar','März','April','Mai','Juni','Juli','August','September','Oktober','November','Dezember']
WA = 'https://wa.me/66962961811'
MAPS = 'https://www.google.com/maps/search/?api=1&query=17.421264,102.819447'
STAMM_ERSTER = datetime.date(2026, 12, 20)

import json
PERSON = {"@type":"Person","@id":BASIS+"/#peter","name":"Peter Knauf","url":BASIS+"/","image":BASIS+"/peter.jpg",
  "jobTitle":"Blogger, Rentner in Udon Thani","homeLocation":{"@type":"Place","name":"Udon Thani, Thailand"},
  "knowsLanguage":["de","en"],"worksFor":{"@type":"Organization","name":"Luxfox Limited","url":"https://luxfox.net"},
  "sameAs":["https://luxfox.net","https://www.youtube.com/watch?v=wuk7Feevt50"]}
def ld(obj): return '<script type="application/ld+json">'+json.dumps(obj,ensure_ascii=False)+'</script>'
INDEXNOW_KEY = "0b50b3db9d634786aafedbd6a070334d"

def datum_de(d): return f'{d.day}. {MONATE[d.month-1]} {d.year}'
KURZ = ['Jan.','Feb.','März','Apr.','Mai','Juni','Juli','Aug.','Sep.','Okt.','Nov.','Dez.']
def datum_kurz(d): return f'{d.day}. {KURZ[d.month-1]}'

def seite(titel, beschreibung, pfad, inhalt, tiefe=0, extra_kopf='', en=None):
    # en = Pfad der englischen Fassung (hreflang + Sprachumschalter), siehe _englisch.py
    w = '../' * tiefe
    hl = (f'<link rel="alternate" hreflang="en" href="{BASIS}{en}"><link rel="alternate" hreflang="x-default" href="{BASIS}{pfad}">' if en else '')
    return f'''<!DOCTYPE html>
<html lang="de"><head>
<meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{html.escape(titel)}</title>
<meta name="description" content="{html.escape(beschreibung)}">
<link rel="canonical" href="{BASIS}{pfad}"><link rel="alternate" hreflang="de" href="{BASIS}{pfad}">{hl}
<meta property="og:title" content="{html.escape(titel)}"><meta property="og:description" content="{html.escape(beschreibung)}">
<meta property="og:type" content="{'website' if pfad=='/' else 'article'}"><meta property="og:locale" content="de_DE"><meta property="og:site_name" content="Peter in Udon"><meta name="twitter:card" content="summary_large_image"><meta name="author" content="Peter Knauf"><meta name="geo.region" content="TH-41"><meta name="geo.placename" content="Udon Thani"><meta property="og:url" content="{BASIS}{pfad}"><meta property="og:image" content="{BASIS}/peter.jpg">
<link rel="alternate" type="application/rss+xml" title="Peter in Udon" href="{BASIS}/feed.xml">
<link rel="icon" href="{w}peter.jpg">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Literata:opsz,wght@7..72,400;7..72,600&family=Public+Sans:wght@500;600;700;800;900&display=swap" rel="stylesheet">
<style>{CSS}</style>{extra_kopf}
</head><body><div class="wrap">
<div class="nav"><a class="name" href="{w or './'}">Peter in Udon</a>
<nav><a href="{w}#geschichte">Meine Geschichte</a><a href="{w}blog/">Blog</a><a href="{w}stammtisch/">Stammtisch</a><a href="https://luxfox.net/apps/">Apps</a><a href="{en or "/en/"}" lang="en" hreflang="en">English</a></nav></div>
{inhalt}
<footer>© 2026 Peter Knauf · c/o Luxfox Limited, Unit 1603, 16/F, The L. Plaza, 367–375 Queen's Road Central, Sheung Wan, Hong Kong<br>
<a href="https://luxfox.net/impressum.html">Impressum</a> · <a href="https://luxfox.net/datenschutz.html">Datenschutz</a> · <a href="{w}feed.xml">RSS</a><br>
Einige Links zu den Apps führen zu Partnern. Bucht jemand darüber, erhält Luxfox eine kleine Provision. Der Preis bleibt gleich.</footer>
</div></body></html>'''

def lade():
    posts = []
    for f in sorted(glob.glob('_beitraege/*.md'), reverse=True):
        roh = open(f, encoding='utf-8').read()
        kopf, text = roh.split('\n---\n', 1)
        m = dict(z.split(':', 1) for z in kopf.strip().split('\n'))
        m = {k.strip(): v.strip() for k, v in m.items()}
        m['slug'] = re.sub(r'^\d{4}-\d{2}-\d{2}-', '', os.path.basename(f)[:-3])
        m['d'] = datetime.date.fromisoformat(m['datum'])
        m['html'] = markdown.markdown(text, extensions=['extra'])
        posts.append(m)
    posts.sort(key=lambda p: p['d'], reverse=True)
    return posts

def eintrag(p, w=''):
    return (f'<a class="eintrag" href="{w}blog/{p["slug"]}/"><time datetime="{p["datum"]}">{datum_kurz(p["d"])}</time>'
            f'<div><h3>{html.escape(p["titel"])}</h3><p>{html.escape(p["teaser"])}</p></div></a>')

def naechster_stammtisch():
    # wird im Browser berechnet, damit die Seite nicht jede Woche neu gebaut werden muss
    return f'''<script>
(function(){{var e=document.getElementById('stammDatum');if(!e)return;
var jetzt=new Date(new Date().toLocaleString('en-US',{{timeZone:'Asia/Bangkok'}}));
var erster=new Date({STAMM_ERSTER.year},{STAMM_ERSTER.month-1},{STAMM_ERSTER.day},17,0);
var d=new Date(jetzt);d.setHours(17,0,0,0);
while(d.getDay()!==0||d<jetzt)d.setDate(d.getDate()+1);
if(d<erster)d=erster;
var m={MONATE};e.textContent='Sonntag, '+d.getDate()+'. '+m[d.getMonth()]+' '+d.getFullYear()+', ab 15 Uhr';
var t=document.getElementById('stTag'),k=document.getElementById('stMon');if(t)t.textContent=d.getDate();if(k)k.textContent={KURZ}[d.getMonth()]+' · So';}})();
</script>'''

STAMM_BOX = f'''<section class="box stamm">
<div class="st-datum"><b id="stTag">{STAMM_ERSTER.day}</b><span id="stMon">{KURZ[STAMM_ERSTER.month-1]} · So</span></div>
<div><h2>Deutschsprachiger Stammtisch, jeden Sonntag</h2>
<p class="wann" id="stammDatum">Sonntag, {datum_de(STAMM_ERSTER)}, ab 15 Uhr</p>
<p>In Lexys Smoothie Lab, dem Laden meiner Freundin, in Ban Sam Phrao.</p>
<p><strong>Warme Waffel mit Vanilleeis und Sahne plus ein Kaffee nach Wahl für zusammen 99 Baht.</strong> Oder ein kühles Bier und kleine Snacks.</p>
<p>Jeder bestellt, was er mag, kein Programm. Jeder ist willkommen. Gesellschafts- und Kartenspiele sind da.</p>
<p>Wir sind noch im Aufbau, nicht alles ist schon perfekt. Sonderwünsche? Einfach vorher per WhatsApp fragen :)</p>
<p>Vorschläge für passendere Zeiten sind willkommen.</p>
<p><strong>So findet ihr hin:</strong> Bei HomePro und Kubota über die Brücke, dann 700 Meter geradeaus, und ihr seid da.</p></div>
<div class="btns"><a class="btn wa" href="{WA}?text=Hallo%20Peter%2C%20ich%20komme%20zum%20Stammtisch%20am%20Sonntag.">Ich komme (WhatsApp)</a>
<a class="btn hell" href="{MAPS}">Weg in Google Maps</a>
<a class="btn hell" href="https://www.facebook.com/groups/4257025257923610">Unsere Facebook-Gruppe</a>
<a class="btn hell" href="https://100blend.com/">Was es dort gibt (Karte)</a>
<a class="btn hell" href="WURZELstammtisch/">Mehr dazu</a></div>
</section>'''

WETTER = '''<div><h2>Udon Thani heute</h2>
<div class="wetter" id="wetter"><span>Wetter wird geladen …</span></div>
<script>
(function(){var w=document.getElementById('wetter');
var T={0:'☀️ Klar',1:'🌤️ Meist sonnig',2:'⛅ Wolkig',3:'☁️ Bedeckt',45:'🌫️ Nebel',48:'🌫️ Nebel',51:'🌦️ Niesel',53:'🌦️ Niesel',55:'🌦️ Niesel',61:'🌧️ Regen',63:'🌧️ Regen',65:'🌧️ Starker Regen',80:'🌦️ Schauer',81:'🌧️ Schauer',82:'⛈️ Starke Schauer',95:'⛈️ Gewitter',96:'⛈️ Gewitter',99:'⛈️ Gewitter'};
function luft(p){return p<=15?'gut':p<=37?'mäßig':p<=75?'schlecht, Maske':'sehr schlecht, drinnen bleiben'}
Promise.all([
 fetch('https://api.open-meteo.com/v1/forecast?latitude=17.41&longitude=102.79&current=temperature_2m,weather_code&daily=temperature_2m_max,temperature_2m_min,precipitation_probability_max&timezone=Asia%2FBangkok&forecast_days=1').then(function(r){return r.json()}),
 fetch('https://air-quality-api.open-meteo.com/v1/air-quality?latitude=17.41&longitude=102.79&current=pm2_5&timezone=Asia%2FBangkok').then(function(r){return r.json()}).catch(function(){return null})
]).then(function(a){var f=a[0],q=a[1],c=f.current,d=f.daily,h='';
 h+='<span>'+(T[c.weather_code]||'🌡️')+'<small>jetzt '+Math.round(c.temperature_2m)+' °C</small></span>';
 h+='<span>'+Math.round(d.temperature_2m_min[0])+' bis '+Math.round(d.temperature_2m_max[0])+' °C<small>heute</small></span>';
 h+='<span>'+d.precipitation_probability_max[0]+' %<small>Regenrisiko</small></span>';
 if(q&&q.current){var p=Math.round(q.current.pm2_5);h+='<span>Feinstaub '+p+'<small>Luft: '+luft(p)+'</small></span>';}
 w.innerHTML=h;}).catch(function(){w.innerHTML='<span>Wetter gerade nicht erreichbar.</span>';});})();
</script>
<p class="datum" style="margin-top:8px">Quelle: Open-Meteo, Feinstaub PM2,5 in µg/m³.</p></div>'''

WOCHE = '''<div><h2>Worüber ich schreibe</h2>
<div class="woche"><span><b>Mo</b> Neustart</span><span><b>Di</b> Was kostet das?</span><span><b>Mi</b> Mit halbem Herzen</span><span><b>Do</b> Selbst gebaut</span><span><b>Fr</b> Behörden</span><span><b>Sa</b> Udon entdecken und Wochenüberblick</span><span><b>So</b> Stammtisch</span></div></div>'''

def baue():
    posts = lade()
    import _englisch, _heiraten
    en_pfade = _englisch.pfade()
    # Startseite
    wu = next((p for p in posts if p['rubrik'] == 'Wochenüberblick'), None)
    wochen_box = (f'<section class="box liste"><h2>Diese Woche in Udon und im Isan</h2>{eintrag(wu)}</section>' if wu else '')
    folgen = ''.join(eintrag(p) for p in sorted((p for p in posts if p['rubrik'] == 'Meine Geschichte'), key=lambda p: p['datum']))
    neueste = ''.join(eintrag(p) for p in posts[:5]) or '<p class="datum">Die ersten Beiträge kommen in Kürze.</p>'
    start = f'''<section class="hero"><div>
<h1>Krank, pleite gewesen, trotzdem ausgewandert.</h1>
<p class="claim">Ich bin Peter Knauf, Jahrgang 1967, Rentner in Udon Thani. Hier schreibe ich unter meinem echten Namen, wie das Leben in Thailand wirklich ist, und lade jeden Sonntag zum Stammtisch ein.</p>
<p><a class="btn" href="blog/folge-1-klapptisch-weimar/">Meine Geschichte ab Folge 1</a> <a class="btn hell" href="stammtisch/">Zum Stammtisch</a></p></div>
<img src="peter.jpg" alt="Peter Knauf" width="400" height="400"></section>
<section class="box liste" id="geschichte"><h2>Meine Geschichte: Vom Millionär zum Tellerwäscher</h2><p>Alle Folgen meiner Geschichte, als Video und zum Lesen. Neue Folgen kommen laufend dazu.</p>{folgen}<a class="btn" href="https://www.youtube.com/playlist?list=PLUYnlGAB_YCY">Alle Folgen auf YouTube</a></section>
{STAMM_BOX.replace('WURZEL','')}
<div class="box grid2">
<section><h2>Meine Apps, kostenlos</h2><p>Über 25 Helfer für Deutschsprachige in Thailand. Die meistgenutzten direkt:</p>
<ul class="appliste">
<li><a href="https://luxfox.net/app/">Währungsrechner Euro–Baht</a> mit Preis-Kamera</li>
<li><a href="https://luxfox.net/apps/apps/wechselkurs-alarm.html">Wechselkurs-Alarm</a></li>
<li><a href="https://luxfox.net/apps/apps/visum-tracker.html">Visum-Tracker</a></li>
<li><a href="https://luxfox.net/apps/apps/notfallkarte.html">Notfallkarte auf Thai</a></li>
<li><a href="https://luxfox.net/apps/apps/diabetes-umrechner.html">Diabetes-Umrechner</a></li>
</ul><a class="btn" href="https://luxfox.net/apps/">Alle Apps öffnen</a></section>
<section><h2>Was ich sonst mache</h2><p>Meine Firma <strong>Luxfox Limited</strong> sitzt in Hongkong und arbeitet international: Wellness-Produkte, Software und digitale Dienste.</p>
<ul class="appliste">
<li><a href="https://luxfox.net">Luxfox Limited</a>: die Firma</li>
<li><a href="https://luxfox.net/shop.html">Luxfox Shop</a>: Rotlicht und Nah-Infrarot</li>
<li><a href="https://luxfox.net/apps/">Expat-Apps</a>: alle Helfer auf einen Blick</li>
</ul><a class="btn hell" href="https://luxfox.net">luxfox.net</a></section>
</div>
<section class="box liste"><h2>Neu im Blog</h2>{neueste}<a class="btn hell" href="blog/">Alle Beiträge</a></section>
<section class="box zwei">{WOCHE}{WETTER}</section>
<section class="box"><h2>Direkter Draht</h2><p>Hier antwortet kein Callcenter, sondern ich.</p>
<a class="btn wa" href="{WA}">WhatsApp</a><a class="btn hell" href="mailto:peter@luxfox.net">peter@luxfox.net</a></section>
{naechster_stammtisch()}'''
    open('index.html', 'w', encoding='utf-8').write(seite(
        'Deutsche in Udon Thani: Stammtisch, Leben und Auswandern | Peter Knauf',
        'Peter Knauf, Rentner in Udon Thani, schreibt ehrlich über das Auswandern nach Thailand trotz Krankheit und lädt jeden Sonntag zum deutschsprachigen Stammtisch ein.',
        '/', start, 0, ld({"@context":"https://schema.org","@graph":[PERSON,
          {"@type":"WebSite","@id":BASIS+"/#site","url":BASIS+"/","name":"Peter in Udon","inLanguage":"de","publisher":{"@id":BASIS+"/#peter"}},
          {"@type":"Blog","url":BASIS+"/blog/","name":"Peter in Udon","inLanguage":"de","author":{"@id":BASIS+"/#peter"}}]}), en="/en/"))
    # Blog-Übersicht
    os.makedirs('blog', exist_ok=True)
    alle = ''.join(eintrag(p, '../') for p in posts)
    open('blog/index.html', 'w', encoding='utf-8').write(seite(
        'Blog · Peter in Udon', 'Alle Beiträge von Peter Knauf über das Leben als deutscher Rentner in Udon Thani.',
        '/blog/', f'<section class="box liste" style="margin-top:26px"><h1 style="font-size:1.6rem;margin-bottom:6px">Blog</h1>{alle}</section>', 1))
    # Beiträge
    for p in posts:
        os.makedirs(f'blog/{p["slug"]}', exist_ok=True)
        inhalt = f'''<article class="box" style="margin-top:26px"><span class="rub">{html.escape(p["rubrik"])}</span>
<h1>{html.escape(p["titel"])}</h1><p class="datum">{datum_de(p["d"])} · Peter Knauf, Udon Thani</p>
{p["html"]}</article>
{STAMM_BOX.replace('WURZEL','../../') if p["rubrik"] != 'Stammtisch' else ''}
<p style="text-align:center"><a class="btn hell" href="../">Alle Beiträge</a></p>{naechster_stammtisch()}'''
        open(f'blog/{p["slug"]}/index.html', 'w', encoding='utf-8').write(
            seite(p['titel'] + ' · Peter in Udon', p['teaser'], f'/blog/{p["slug"]}/', inhalt, 2,
                 ld({"@context":"https://schema.org","@type":"BlogPosting","headline":p['titel'][:110],"description":p['teaser'],
                     "datePublished":p['datum'],"dateModified":p['datum'],"inLanguage":"de","image":BASIS+"/peter.jpg",
                     "mainEntityOfPage":f'{BASIS}/blog/{p["slug"]}/',"articleSection":p['rubrik'],
                     "author":PERSON,"publisher":{"@type":"Person","name":"Peter Knauf","url":BASIS+"/"}}), en=en_pfade.get(p["slug"])))
    # Stammtisch-Seite
    os.makedirs('stammtisch', exist_ok=True)
    st = next((p for p in posts if p['rubrik'] == 'Stammtisch'), None)
    jsonld = '''<script type="application/ld+json">{"@context":"https://schema.org","@type":"Event","name":"Deutschsprachiger Stammtisch Udon Thani","startDate":"NAECHSTERT15:00:00+07:00","eventStatus":"https://schema.org/EventScheduled","description":"Stammtisch für Deutschsprachige in Udon Thani: jeden Sonntag ab 15 Uhr im Smoothie Lab in Ban Sam Phrao. Kaffee, Waffeln, kein Programm.","image":"https://pknauf.com/peter.jpg","offers":{"@type":"Offer","price":"0","priceCurrency":"THB","availability":"https://schema.org/InStock","url":"https://pknauf.com/stammtisch/"},"performer":{"@type":"Person","name":"Peter Knauf"},"eventSchedule":{"@type":"Schedule","byDay":"https://schema.org/Sunday","startTime":"15:00","repeatFrequency":"P1W","scheduleTimezone":"Asia/Bangkok"},"eventAttendanceMode":"https://schema.org/OfflineEventAttendanceMode","inLanguage":"de","isAccessibleForFree":true,"location":{"@type":"Place","name":"Smoothie Lab, Ban Sam Phrao","address":{"@type":"PostalAddress","addressLocality":"Udon Thani","addressCountry":"TH"},"geo":{"@type":"GeoCoordinates","latitude":17.421264,"longitude":102.819447}},"organizer":{"@type":"Person","name":"Peter Knauf","url":"https://pknauf.com"}}</script>'''.replace('NAECHSTER', (datetime.date.today() + datetime.timedelta(days=(6 - datetime.date.today().weekday()) % 7)).isoformat())
    inhalt = f'''{STAMM_BOX.replace('WURZEL','../').replace('<a class="btn hell" href="../stammtisch/">Mehr dazu</a>','')}
<article class="box">{st["html"] if st else ""}</article>{naechster_stammtisch()}'''
    open('stammtisch/index.html', 'w', encoding='utf-8').write(seite(
        'Deutsche in Udon Thani: Stammtisch jeden Sonntag 15 Uhr | Peter Knauf',
        'Stammtisch für Deutschsprachige in Udon Thani: jeden Sonntag ab 15 Uhr im Smoothie Lab in Ban Sam Phrao. Kaffee, Waffeln, kein Programm.',
        '/stammtisch/', inhalt, 1, jsonld, en='/en/get-together/'))
    # RSS (für Make: neue Einträge automatisch in die Kanäle)
    items = ''
    for p in posts[:20]:
        dt = datetime.datetime.combine(p['d'], datetime.time(7, 30), datetime.timezone(datetime.timedelta(hours=7)))
        u = f'{BASIS}/blog/{p["slug"]}/'
        items += (f'<item><title>{html.escape(p["titel"])}</title><link>{u}</link><guid isPermaLink="true">{u}</guid>'
                  f'<pubDate>{format_datetime(dt)}</pubDate><category>{html.escape(p["rubrik"])}</category>'
                  f'<description>{html.escape(p["teaser"])}</description></item>\n')
    open('feed.xml', 'w', encoding='utf-8').write(
        f'<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0"><channel><title>Peter in Udon</title><link>{BASIS}/</link>'
        f'<description>Peter Knauf über das Leben als deutscher Rentner in Udon Thani</description><language>de</language>\n{items}</channel></rss>\n')
    neu = posts[0]['datum'] if posts else datetime.date.today().isoformat()
    urls = [('/', neu), ('/blog/', neu), ('/stammtisch/', neu)] + [(f'/blog/{p["slug"]}/', p['datum']) for p in posts] + _englisch.baue() + _heiraten.baue()
    open('sitemap.xml', 'w', encoding='utf-8').write(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + ''.join(f'<url><loc>{BASIS}{u}</loc><lastmod>{d}</lastmod></url>\n' for u, d in urls) + '</urlset>\n')
    open('robots.txt', 'w').write(f'User-agent: *\nAllow: /\nSitemap: {BASIS}/sitemap.xml\n')
    print(len(posts), 'Beiträge gebaut')

if __name__ == '__main__':
    baue()
