#!/usr/bin/env python3
"""Builds site/ from config.json. Run: python3 src/build.py
Business facts live in config.json. When town, towns, roads, hours or domain are
empty the pages leave them out (and Areas/Contact show a draft note instead)."""
import json,os,datetime,html,urllib.parse
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));C=json.load(open(R+'/src/config.json'));OUT=R+('/dist/' if os.environ.get('LIVE_URL') else '/site/')
N,PH,TEL=C['name'],C['phone_display'],C['phone_e164'];WA=C['whatsapp_e164'].lstrip('+');LIVE=os.environ.get('LIVE_URL','');D=(LIVE or C['domain']).rstrip('/')
TOWN=C['town'];IN=f' in {TOWN}' if TOWN else '';TODAY=datetime.date.today().isoformat()
P={'':'Home','breakdown-recovery':'Breakdown','accident-recovery':'Accident','car-van-transport':'Transport','areas-we-cover':'Areas','contact':'Contact'}
NAV={'':'Home','breakdown-recovery':'Breakdown Recovery','accident-recovery':'Accident Recovery','car-van-transport':'Car &amp; Van Transport','areas-we-cover':'Areas We Cover','contact':'Contact'}
FULL={'breakdown-recovery':'Breakdown Recovery','accident-recovery':'Accident Recovery','car-van-transport':'Car & Van Transport','areas-we-cover':'Areas We Cover','contact':'Contact','privacy':'Privacy'}
e=html.escape
href=lambda s:(s or 'index')+'.html'
def ic(n):
    d={'phone':'<path d="M6.600 2.500 9.800 3l1.300 5-2.300 1.900a14 14 0 0 0 5.300 5.300L16 12.900l5 1.300.5 3.200c.2 2-1.300 3.700-3.300 3.600C9.700 20.600 3.400 14.300 3 5.800 2.900 3.800 4.600 2.300 6.600 2.500z" fill="currentColor"/>',
    'pin':'<path d="M12 22s7.500-7 7.500-12.500a7.500 7.500 0 0 0-15 0C4.500 15 12 22 12 22z" fill="currentColor"/><circle cx="12" cy="9.500" r="2.800" fill="var(--hole,#0c0a12)"/>',
    'wa':'<path d="M12 2.500a9.400 9.400 0 0 0-8.100 14.200L2.500 21.500l4.900-1.300A9.400 9.400 0 1 0 12 2.500z" fill="none" stroke="currentColor" stroke-width="2"/><path d="M8.600 7.300c.5-.4 1-.2 1.200.2l.7 1.600c.1.300 0 .6-.2.900l-.6.7c.7 1.400 1.800 2.400 3.200 3l.8-.9c.2-.3.5-.3.8-.2l1.600.8c.4.200.5.600.3 1.100-.5 1.100-1.600 1.500-2.700 1.200-3-.8-5.300-3.100-6-5.900-.2-1 .2-1.900.9-2.500z" fill="currentColor"/>',
    'menu':'<path d="M3 7h18M3 12h18M3 17h18" stroke="currentColor" stroke-width="2.200"/>'}[n]
    return f'<svg class="ic" viewBox="0 0 24 24" aria-hidden="true">{d}</svg>'
ART={'breakdown':'<path d="M5 38v-6l6-2.500 5-7.500h10l7 7.500 9 2v6.500h-5M12 38H5m26 0H20"/><circle cx="16" cy="38" r="4"/><circle cx="35" cy="38" r="4"/><path d="M34 5l8 14H26zM34 10.500v4"/>',
'accident':'<path d="M4 38v-7l5-2 5-8h10l7 8 3 9h-2M9 38H4m18 0h-5"/><circle cx="13" cy="38" r="4"/><circle cx="27" cy="38" r="4"/><path d="M36 27l7-2M35 21l5-6M31 16l1-8"/>',
'flatbed':'<path d="M4 34h26V20h8l6 7v7h-3M12 38h20M4 34v4"/><circle cx="10" cy="38" r="4"/><circle cx="37" cy="38" r="4"/><path d="M4 29v-5l4-1.500L11 17h9l4 5.500 2 1.500v5z"/>',
'key':'<circle cx="15" cy="17" r="9"/><circle cx="13" cy="15" r="2"/><path d="M21.500 23.500 41 43M34 36l5-5M29 31l4-4"/>',
'van':'<path d="M4 36V14h24v22M28 20h8l8 9v7h-4M12 36H4m24 0h-8"/><circle cx="14" cy="36" r="4"/><circle cx="35" cy="36" r="4"/><path d="M33 25v4h6"/>',
'garage':'<path d="M4 20 24 7l20 13v22H4z"/><path d="M12 42V25h24v17M12 31h24M12 36.500h24"/>',
'phone':'<path d="M13 5l7 1.500 2.500 10-5 4a28 28 0 0 0 10 10l4-5 10 2.500L43 35c0 4-3 7-7 7C20 41 7 28 6 12c0-4 3-7 7-7z"/>',
'pin':'<path d="M24 44s15-14 15-25a15 15 0 0 0-30 0c0 11 15 25 15 25z"/><circle cx="24" cy="19" r="5"/>',
'camera':'<path d="M5 14h9l4-6h12l4 6h9v26H5z"/><circle cx="24" cy="26" r="8"/>',
'route':'<circle cx="11" cy="37" r="5"/><circle cx="37" cy="11" r="5"/><path d="M16 37h15a7 7 0 0 0 0-14H17a6 6 0 0 1 0-12h15"/>',
'list':'<rect x="9" y="6" width="30" height="37" rx="4"/><path d="m15 17 2.500 2.500L22 15M26 17h7M15 28l2.500 2.500L22 26M26 28h7"/>'}
def art(n): return f'<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.400" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ART[n]}</svg>'
ARR='<svg viewBox="0 0 14 14" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M2 12 12 2M4 2h8v8"/></svg>'
WALINK=f'https://wa.me/{WA}?text=Hi%2C%20I%20need%20vehicle%20recovery.'
def callb(cls='',label='Call'): return f'<a class="btn call {cls}" href="tel:{TEL}">{ic("phone")}<span>{label} {PH}</span></a>'
def wab(cls='ghost'): return f'<a class="btn {cls}" href="{WALINK}">{ic("wa")}<span>WhatsApp us</span></a>'
def pic(n,alt,sizes='(max-width:860px) 100vw, 50vw',w=1600,h=1067,first=False):
    return f'<img src="./assets/img/{n}.webp" srcset="./assets/img/{n}-sm.webp 800w, ./assets/img/{n}.webp {2400 if n=="truck-dusk" else 1600}w" sizes="{sizes}" width="{w}" height="{h}" alt="{alt}" '+('fetchpriority="high">' if first else 'loading="lazy" decoding="async">')
def head2(h,p,eye=''): return f'<div class="head">'+(f'<p class="eye">{eye}</p>' if eye else '')+f'<h2>{h}</h2><p class="lede">{p}</p></div>'
def rows(h,p,items,cls='',two=False): return f'<section class="{cls}"><div class="wrap">{head2(h,p)}<dl class="rows{" two" if two else ""}">'+''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a,b in items)+'</dl></div></section>'
def steps(h,p,items,cls='dark',eye=''):
    k='' if len(items)==4 else ' three'
    return f'<section class="{cls}"><div class="wrap">{head2(h,p,eye)}<ol class="steps{k}">'+''.join(f'<li><h3>{a}</h3><p>{b}</p></li>' for a,b in items)+'</ol>'+(f'<div class="road" aria-hidden="true"><i>{art("flatbed")}</i></div>' if not k else '')+'</div></section>'
def cards(h,p,items,eye='',cls=''):
    return f'<section class="{cls}"><div class="wrap">{head2(h,p,eye)}<div class="cards">'+''.join(f'<a class="card" href="./{href(s)}">{art(i)}<h3>{t}</h3><p>{d}</p><span>{l} {ARR}</span></a>' for i,t,d,l,s in items)+'</div></div></section>'
WAQ=lambda t:f'https://wa.me/{WA}?text='+urllib.parse.quote(t)
PROB=[("won","breakdown","Won't start",["Check it's in park or neutral, or the clutch is fully down.","Try the backup start method if the key battery has died.","Stop after a few attempts, so you don't drain the battery."],"Hi, my vehicle won't start. I'm at: "),
("tyre","flatbed","Flat tyre",["Pull over somewhere flat and well away from traffic.","Don't change a wheel on a motorway or next to moving traffic.","Check if you have a spare and the locking wheel nut."],"Hi, I have a flat tyre. I'm at: "),
("hot","route","Overheating",["Stop as soon as it's safe and switch the engine off.","Never open a hot radiator cap.","Don't drive on, even if the temperature drops."],"Hi, my vehicle is overheating. I'm at: "),
("crash","accident","Had an accident",["Call 999 if anyone is hurt or the road is blocked.","Swap names, addresses and registration numbers.","Take photos of the scene before anything is moved, if it's safe."],"Hi, I've had an accident and need my vehicle collected. I'm at: "),
("fuel","key","Wrong fuel",["Don't start the engine or switch on the ignition.","Tell the filling station staff.","Already driving? Stop somewhere safe and switch off."],"Hi, I've put the wrong fuel in. I'm at: "),
("move","van","Just needs moving",["Have both postcodes ready.","Check whether it rolls, steers and brakes.","Line up someone to hand over the keys at each end."],"Hi, I need a vehicle moved. Collection postcode: ")]
def picker():
    tabs=''.join(f'<button type="button" role="tab" id="t-{k}" aria-controls="p-{k}" aria-selected="{"true" if i==0 else "false"}" tabindex="{0 if i==0 else -1}">{art(ic_)}<span>{t}</span></button>' for i,(k,ic_,t,_,_m) in enumerate(PROB))
    pans=''.join(f'<div role="tabpanel" id="p-{k}" aria-labelledby="t-{k}"{"" if i==0 else " hidden"}><h3>{t}</h3><p>Do this first:</p><ul>'+''.join(f'<li>{x}</li>' for x in tips)+f'</ul><div class="acts">{callb()}<a class="btn wabtn" href="{WAQ(m)}">{ic("wa")}<span>WhatsApp this problem</span></a></div></div>' for i,(k,_i,t,tips,m) in enumerate(PROB))
    return f'<section class="stone"><div class="wrap">{head2("What&rsquo;s happened?","Pick the closest one. We&rsquo;ll show you what to do right now.","Quick help")}<div class="pick"><div class="tabs" role="tablist" aria-label="What has happened">{tabs}</div><div class="pans">{pans}</div></div></div></section>'
def widget():
    return f'''<div class="float"><div class="chat" id="chat" role="dialog" aria-label="WhatsApp us" hidden><div class="ch"><img src="./assets/img/icon.svg" alt="" width="40" height="40"><b>{N}</b><button type="button" class="cx" aria-label="Close">&times;</button></div><div class="cb"><p>Hi! What do you need help with? Pick one and it opens in WhatsApp.</p>'''+''.join(f'<a href="{WAQ(m)}">{t}</a>' for t,m in [("I've broken down","Hi, I've broken down and need recovery. I'm at: "),("I've had an accident","Hi, I've had an accident and need my vehicle collected. I'm at: "),("I need a vehicle moved","Hi, I need a vehicle moved. Collection postcode: "),("Something else","Hi, I have a question about vehicle recovery: ")])+f'''</div></div><button type="button" class="fab" aria-expanded="false" aria-controls="chat" aria-label="WhatsApp us">{WAF}<span>WhatsApp us</span></button></div>'''
WAF='<svg viewBox="0 0 32 32" aria-hidden="true"><path fill="currentColor" d="M16 3A12.800 12.800 0 0 0 5 22.300L3.200 29l6.900-1.800A12.800 12.800 0 1 0 16 3zm0 23.300c-1.900 0-3.700-.5-5.400-1.500l-.4-.2-4 1 1-3.900-.2-.4A10.600 10.600 0 1 1 16 26.300zm5.800-7.900c-.3-.2-1.900-.9-2.200-1-.3-.1-.5-.2-.7.2l-1 1.200c-.2.200-.4.300-.7.100-1.900-.9-3.100-1.700-4.400-3.800-.3-.6.300-.500.900-1.700.1-.2 0-.4 0-.600l-1-2.300c-.300-.600-.500-.500-.700-.500h-.600c-.2 0-.6.100-.900.4-.3.300-1.100 1.100-1.100 2.700s1.100 3.100 1.300 3.300c.2.200 2.300 3.500 5.500 4.900 2 .9 2.800.9 3.800.8.600-.1 1.900-.8 2.200-1.500.3-.8.300-1.400.2-1.500-.1-.2-.3-.3-.600-.500z"/></svg>'
def reqform():
    return f'''<form class="req" id="req" data-wa="{WA}" novalidate><h2>Request recovery</h2><p>Fill this in and it opens in WhatsApp, ready to send.</p>
<div class="two"><label for="f-name">Your name<input id="f-name" autocomplete="name"></label><label for="f-tel">Phone number<input id="f-tel" type="tel" autocomplete="tel"></label></div>
<label for="f-where">Where is the vehicle?<input id="f-where" placeholder="Postcode, road or landmark"></label>
<label for="f-need">What do you need?<select id="f-need"><option>Breakdown recovery</option><option>Accident recovery</option><option>Car or van transport</option><option>Something else</option></select></label>
<label for="f-msg">Vehicle and what's happened<textarea id="f-msg" rows="2" placeholder="For example: Ford Focus, won't start"></textarea></label>
<a class="btn" id="f-go" href="{WALINK}">{ic("wa")}<span>Continue on WhatsApp</span></a><p class="note" role="status">In a hurry? Call {PH}.</p></form>'''
def split(img,alt,h,body,cls='',flip=False):
    a,b=f'<div>{pic(img,alt)}</div>',f'<div><h2>{h}</h2>{body}</div>'
    return f'<section class="{cls}"><div class="wrap split">{b+a if flip else a+b}</div></section>'
def sheet(h,p,items,cls='dark'):
    return f'<section class="{cls}"><div class="wrap sheet"><div><h2>{h}</h2><p class="lede">{p}</p>{callb()}</div><ul class="qs">'+''.join(f'<li><b>{a}</b><span>{b}</span></li>' for a,b in items)+'</ul></div></section>'
def loc(cls=''):
    return f'''<section class="{cls}" id="find-me"><div class="wrap"><div class="loc" data-wa="{WA}"><div><h2>Not sure where you are?</h2><p class="lede">Your phone knows. Press the button, tap Allow, and we'll put a map pin into a WhatsApp message for you to send. It saves describing a dark road to someone who can't see it.</p></div>
<div><button class="btn wa find" type="button" style="--hole:#fff">{ic("pin")}<span>Find my location</span></button><a class="btn wa send" href="{WALINK}" hidden>{ic("wa")}<span>Send my location on WhatsApp</span></a>{callb()}<p class="st" role="status">Your location goes only into your own WhatsApp message.</p></div></div></div></section>'''
def faqs(items,h='Common questions',p='Need an answer now? Ringing is quicker than reading.'):
    return f'<section><div class="wrap faq"><div><h2>{h}</h2><p class="lede" style="margin-top:18px">{p}</p></div><div>'+''.join(f'<details{" open" if i==0 else ""}><summary>{q}</summary><p>{a}</p></details>' for i,(q,a) in enumerate(items))+'</div></div></section>'
def end(h,p): return f'<section class="dark end"><div class="wrap"><h2>{h}</h2><p class="lede">{p}</p><div class="acts">{callb("big")}{wab()}</div></div></section>'
def phead(slug,h1,lede,img='truck-dusk',alt='',w=1600,h=1067):
    t=f'<div><nav class="crumb" aria-label="Breadcrumb"><a href="./index.html">Home</a> / {e(FULL[slug])}</nav><h1>{h1}</h1><p class="lede">{lede}</p>'
    if slug!='privacy': t+=f'<div class="acts">{callb("big")}{wab()}</div>'
    return f'<section class="hero sub">{pic(img,alt,"100vw",w,h,True)}<div class="wrap">{t}</div></div></section>'

def page(slug,title,desc,body,fq=(),service=None):
    canon=f'{D}/{"" if not slug else href(slug)}' if D else ''
    biz={"@type":"AutomotiveBusiness","@id":(D or '')+"/#business","name":N,"telephone":TEL,"description":"Vehicle recovery for cars and vans: breakdown recovery, accident recovery and vehicle transport.",
      "contactPoint":{"@type":"ContactPoint","telephone":TEL,"contactType":"customer service","availableLanguage":"en"}}
    if D: biz|={"url":D+'/',"logo":D+'/assets/img/icon-180.png',"image":D+'/assets/img/share.jpg'}
    if TOWN: biz["address"]={"@type":"PostalAddress","addressLocality":TOWN,"addressCountry":"GB"}
    if C['towns']: biz["areaServed"]=[{"@type":"City","name":t} for t in C['towns']]
    g=[biz]
    if service: g.append({"@type":"Service","name":service,"serviceType":service,"description":desc,"provider":{"@id":biz["@id"]}})
    if fq: g.append({"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in fq]})
    if slug and D: g.append({"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":D+'/'},{"@type":"ListItem","position":2,"name":FULL[slug],"item":canon}]})
    ld=json.dumps({"@context":"https://schema.org","@graph":g},ensure_ascii=False).replace('<','\\u003c')
    og=(f'<link rel="canonical" href="{canon}">\n<meta property="og:url" content="{canon}">\n<meta property="og:image" content="{D}/assets/img/share.jpg">\n' if D else '')
    nav=''.join(f'<a href="./{href(s)}"{" aria-current=page" if s==slug else ""}>{n}</a>' for s,n in NAV.items())
    li=lambda ss:''.join(f'<li><a href="./{href(s)}">{e(FULL[s])}</a></li>' for s in ss)
    doc=f'''<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="claude:search" content="Website for a UK vehicle recovery company, covering breakdown, accident recovery and car and van transport. Visitors call, message on WhatsApp or send a map pin. Black and purple design with condensed capitals, recovery truck photos, a request form, a problem picker and a floating WhatsApp button.">
<meta name="description" content="{e(desc)}">
<meta name="theme-color" content="#0c0a12">
{og}<meta property="og:type" content="website">
<meta property="og:site_name" content="{N}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:locale" content="en_GB">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="./assets/img/icon.svg" type="image/svg+xml">
<link rel="icon" href="./assets/img/icon-32.png" sizes="32x32">
<link rel="apple-touch-icon" href="./assets/img/icon-180.png">
<link rel="preload" href="./assets/fonts/archivo.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="./assets/site.css">
<script type="application/ld+json">{ld}</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header>
<div class="tip"><div class="wrap"><span>Broken down right now? <a href="tel:{TEL}">Call {PH}</a></span><span>Recovery for cars and vans{IN}</span></div></div>
<div class="top"><div class="wrap"><a class="btn ghost" href="./index.html#find-me">{ic("pin")}<span>Send my location</span></a>
<a class="logo" href="./index.html"><img src="./assets/img/logo-on-dark.svg" alt="{N}, home" width="285" height="64"></a>
<a class="btn whitebtn" href="tel:{TEL}">{ic("phone")}<span>{PH}</span></a>
<button class="menu" type="button" aria-label="Menu" aria-controls="nav" aria-expanded="false">{ic("menu")}</button></div></div>
<nav class="main" id="nav" aria-label="Main"><div class="wrap">{nav}<a class="navcall" href="tel:{TEL}">{ic("phone")}{PH}</a></div></nav>
</header>
<main id="main">
{body}
</main>
<footer><div class="wrap"><div class="g">
<div><img src="./assets/img/logo-on-dark.svg" alt="" width="285" height="64"><p>Breakdown recovery, accident recovery and vehicle transport for cars and vans{IN}.</p></div>
<div><h3>Services</h3><ul>{li(["breakdown-recovery","accident-recovery","car-van-transport"])}</ul></div>
<div><h3>Get in touch</h3><ul><li><a href="tel:{TEL}">{PH}</a></li><li><a href="{WALINK}">WhatsApp</a></li>{li(["areas-we-cover","contact"])}</ul></div>
</div><div class="fine"><span>© {TODAY[:4]} {N}</span><a class="credit" href="https://webspires.co.uk" target="_blank" rel="noopener">Developed with <svg viewBox="0 0 24 24" role="img" aria-label="love"><path fill="currentColor" d="M12 21S3 14.600 3 8.700A4.700 4.700 0 0 1 12 6.800a4.700 4.700 0 0 1 9 1.900C21 14.600 12 21 12 21z"/></svg> by <b>Webspires</b></a><a href="./privacy.html">Privacy</a></div></div></footer>
<div class="bar">{callb(label="Call").replace(f"Call {PH}",f"{PH}")}<a class="btn ghost" href="./index.html#find-me">{ic("pin")}<span>Location</span></a></div>
{widget()}
<script src="./assets/site.js"></script>
</body>
</html>
'''
    open(OUT+href(slug),'w').write(doc)

# ───────────── Home
hf=[("What does Safi Ullah Recovery do?",f"We recover and transport cars and vans. That covers vehicles that have broken down, vehicles that can't be driven after an accident, and planned moves such as non-runners and newly bought cars. Call {PH} to arrange it."),
("How much does vehicle recovery cost?","It depends on where the vehicle is, where it's going and what condition it's in. Call with those three things and we'll talk you through it before you decide."),
("What details do you need when I call?","Your location, the make and model, what has happened, and where you'd like the vehicle taken. If you can't work out where you are, use the location button on this site."),
("Can you take my car to a garage I choose?","Tell us the garage's name and postcode when you call. If it's closed, we'll need to agree where the car can be left safely and what to do with the keys."),
("Do I need breakdown cover to call you?","No. You can call us directly. If you do have breakdown cover, check it first, because recovery may already be included."),
("Should I stay with my vehicle?","Only if it's safe. On a motorway or fast road, get out through the left-hand doors and wait behind the barrier, well away from traffic. In a car park or on a quiet street, staying nearby makes the handover easier.")]
page('',f'Vehicle Recovery{IN} for Cars & Vans | {N}',f'Broken down, had an accident or need a car moved? {N} collects cars and vans{IN}. Call {PH} or send your location on WhatsApp.',
f'''<section class="hero">{pic("truck-dusk","A recovery driver in hi-vis walking past a recovery truck carrying a car","(min-width:1021px) 142vw, 100vw",1600,1200,True)}<div class="wrap"><div>
<p class="eye">Vehicle recovery for cars and vans{IN}</p><h1>Broken down? We'll come and get you.</h1><p class="lede">Tell us where you are and what's happened. We'll collect your vehicle and take it where it needs to go.</p>
<div class="acts">{callb("big")}<a class="btn ghost" href="#find-me">{ic("pin")}<span>Send my location</span></a></div></div>{reqform()}</div></section>
<div class="strip"><div class="wrap"><ul><li><i>{art("van")}</i><div><b>Cars &amp; vans</b><span>Running or not</span></div></li><li><i>{art("phone")}</i><div><b>One number</b><span>For every kind of job</span></div></li><li><i>{art("pin")}</i><div><b>Map pin</b><span>Send exactly where you are</span></div></li><li><i>{art("route")}</i><div><b>Your choice</b><span>Garage, home or elsewhere</span></div></li></ul></div></div>
'''+picker()+cards("Whatever's stopped you, we can move it","Six common jobs, one phone number. If yours isn't here, ring and describe it.",
[("breakdown","Breakdown recovery","Won't start, overheating, flat battery, burst tyre or a warning light you don't trust.","What to do while you wait","breakdown-recovery"),
("accident","Accident recovery","For when the car can't, or shouldn't, be driven away after a collision.","What to do at the scene","accident-recovery"),
("flatbed","Non-runners","Cars that have sat for months, failed an MOT or simply won't go.","How to get it ready","car-van-transport"),
("key","Auction and private buys","Bought a car you can't drive home yet? We'll collect it for you.","How a planned move works","car-van-transport"),
("van","Van recovery","Work vans moved to a garage, a buyer or back to base.","Moving a van","car-van-transport"),
("garage","Garage to garage","Moves between workshops, body shops, specialists and MOT stations.","Arranging a transfer","car-van-transport")],"Services")
+f'''<section class="dark"><div class="wrap why"><ul>'''+"".join(f'<li class="card">{art(i)}<h3>{t}</h3><p>{d}</p></li>' for i,t,d in [
("phone","Talk to us directly","One number for breakdowns, accidents and planned moves. If you'd rather type, use the form or WhatsApp."),
("pin","No need to describe the road","Send a map pin on WhatsApp and we'll see exactly where you've stopped."),
("list","Agreed before we set off","You'll know what's been arranged and where the vehicle is going."),
("route","You choose the destination","Your garage, your home or another address. If you're not sure, we'll talk it through."),
("camera","Show us, don't explain it","Send photos of the damage or a tight parking spot, so we can plan the loading.")])
+f'''</ul><div><div><p class="eye">Why call us</p><h2>Straightforward help when your day has gone wrong</h2></div>{pic("worker","A recovery worker in hi-vis checking a car on a truck bed")}</div></div></section>
<section><div class="wrap">{head2("Need help now, or planning ahead?","Both start with a call. Here's how they differ.","Emergency or planned")}<div class="vs">{pic("on-flatbed","A classic car being carried on the back of a recovery truck")}<div><table><thead><tr><th scope="col">Emergency recovery</th><th scope="col">Planned transport</th></tr></thead><tbody>'''
+"".join(f'<tr><td>{a}</td><td>{b}</td></tr>' for a,b in [("You're stuck and need moving now","You've got a date or a deadline in mind"),("Breakdowns and accidents","Purchases, non-runners and garage moves"),("Call first, then send a map pin","Call or message with both postcodes"),("Get yourself somewhere safe","Get the keys and paperwork together"),("Taken to a garage, home or a safe place","Taken door to door, with a contact at each end")])
+'''</tbody></table><p>Not sure which you need? Call and tell us what's happened.</p></div></div></div></section>
'''+steps("Getting help is simple","What happens once you pick up the phone.",
[("You call","Tell us where you are, what you're driving and where it needs to go."),
("We agree the job","You'll know what's been arranged before anyone sets off."),
("We collect it","Your vehicle is loaded and secured. Take your bags, child seats and paperwork."),
("We deliver it","It's dropped at the agreed place. If nobody's there, we sort out the keys in advance.")],eye="How it works")
+'''<section class="stone"><div class="wrap"><div class="head"><p class="eye">Stay safe</p><h2>Stopped on a motorway?</h2><p class="lede">Leave by the left-hand doors and get behind the barrier before you call anyone. If you're stuck in a live lane or in danger, call 999.</p></div></div></section>'''
+sheet("Four things to tell us","Have these ready and the call takes a minute. Don't worry if you're missing one: ring anyway and we'll work it out together.",
[("Where you are","A postcode, road name and direction, a shop or pub nearby, or a map pin on WhatsApp."),
("What you're driving","Make, model and whether it's a car or van. Say if it's electric, automatic, lowered or loaded."),
("What's happened","Does it start? Do the wheels turn and does it steer? Is anything hanging off or leaking?"),
("Where it's going","Your garage, your home or somewhere else. If you haven't decided, we'll talk it through.")])
+loc("")+rows("Do you need recovery, or something simpler?","A quick check could save you a call-out. If you're in any doubt about safety, don't drive it.",
[("Try these first","Is the car in park or neutral, or the clutch fully down? Is there fuel or charge? Has the key battery died? Many cars have a backup way to start, shown in the handbook."),
("It may just need a tyre or battery","If the car is somewhere safe and nothing else is wrong, a mobile tyre or battery fitter may be all you need."),
("Call for recovery","If it won't move, isn't safe to drive, is damaged, or you've had a red warning light, it needs to be carried rather than driven.")])+faqs(hf)+end("Ready when you are.","Call and tell us where you are. If talking is difficult, message us on WhatsApp instead."),hf)

# ───────────── Breakdown
bf=[("What should I do first when my car breaks down?","Get yourself and your passengers safe. Pull as far left as you can, switch on your hazard lights, and leave the car if staying in it is risky. Then call for recovery."),
("Can I use a warning triangle?","On ordinary roads, yes: the Highway Code says to place it at least 45 metres behind the vehicle on the same side of the road. Never use one on a motorway."),
("Can you recover an automatic or electric car?","Tell us when you call. Many automatics and electric cars shouldn't be towed with their driven wheels on the ground, so we need to know in advance to plan how it's moved."),
("What if I've lost the keys or the steering is locked?","Mention it on the phone. A locked steering wheel or a car stuck in gear changes how the vehicle has to be loaded, so it's much better to know before we set off."),
("Will you repair my car at the roadside?","We're a recovery service, so our job is to get the vehicle to somewhere it can be repaired. Tell us the symptoms and we'll say whether recovery is the right call."),
("Can passengers travel with the recovery truck?","It depends on the seats available and how many of you there are. Tell us on the call, including any children, so you can plan how everyone gets home.")]
page('breakdown-recovery',f'Breakdown Recovery{IN} | Cars & Vans | {N}',f'Car or van broken down{IN}? We collect it and take it to your garage or home. What to do while you wait, and what to tell us. Call {PH}.',
phead('breakdown-recovery','Breakdown recovery',"If your car or van won't start or isn't safe to drive, we'll collect it and take it to a garage, your home or another address you choose.","bonnet","Two people looking under the bonnet of a broken-down car")
+steps("While you wait, stay safe","The most important thing is where you're standing. These steps follow Highway Code and National Highways advice.",
[("Get off the road","Move left if the car still rolls: a side road, lay-by, services or emergency area. Put your hazard lights on, and sidelights too if it's dark or visibility is poor."),
("Get out on the left","On a motorway or fast road, everyone leaves by the left-hand doors and waits behind the barrier, away from the car and clear of traffic."),
("Call for help in the right order","On a motorway, call National Highways on 0300 123 5000 or use a roadside emergency phone. Stuck in a live lane, or in danger? Stay belted in with your hazards on if you can't get out safely, and call 999."),
("Then call us","Once you're safe, call with your location. Keep your phone charged and stay where you can hear it.")],"dark")
+rows("Problems that usually end in recovery","You don't need to know what's wrong. Describe what you see, hear or smell. These are the common ones.",
[("It won't start","Clicking, slow cranking or complete silence often points to the battery, starter or alternator. If a jump start hasn't held, driving on is a gamble."),
("It's overheating","Steam or a temperature needle in the red means stop now. Never open a hot radiator cap. Driving on can turn a small leak into a ruined engine."),
("Tyre or wheel damage","Many newer cars don't carry a spare. If the sidewall has gone or the wheel is buckled, sealant won't fix it."),
("A red warning light","Red means stop as soon as it's safe, especially for oil pressure, brakes or charging. Amber usually means get it checked soon."),
("Clutch or gearbox failure","A pedal that stays on the floor, revs that climb without speed, or a gear that won't engage. Tell us if it's stuck in gear."),
("Wrong fuel","Don't start the engine or even switch on the ignition. Tell the filling station staff, then call. Leaving it off keeps the wrong fuel out of the engine.")],"stone")
+sheet("What to tell us","These details decide how your vehicle needs to be loaded, so they matter more than they sound.",
[("Does it roll?","Can you select neutral and release the handbrake? Do all four wheels turn?"),("Does it steer?","A locked or damaged steering wheel needs planning for."),("How is it parked?","Nose-in to a wall, down a narrow lane or in a multi-storey with a height limit."),("What type is it?","Manual, automatic, hybrid or electric. Two-wheel drive or 4x4. Anything heavy inside.")])
+loc()+faqs(bf)+end("Broken down now?","Get somewhere safe, then call. We'll take it from there."),bf,'Breakdown recovery')

# ───────────── Accident
af=[("Do I have to call the police after an accident?","Call 999 if anyone is hurt, the road is blocked or someone leaves without stopping. If you couldn't exchange details at the scene, you must report the accident to the police as soon as you can, and within 24 hours."),
("What details must I exchange?","Give your name and address, the vehicle owner's name and address if that's someone else, and the registration number. Take the same from the other driver, along with their insurer if they'll share it."),
("Should I ring my insurer before having the car moved?","If the car is somewhere safe, yes. Some insurers arrange their own recovery or want the car sent to an approved repairer. If it's in a dangerous place, getting it moved safely comes first."),
("Can I choose where my car is taken?","Tell us where you'd like it to go: your garage, a body shop or your home. If the police are handling the scene, they may arrange removal themselves."),
("Is my car safe to drive after a small bump?","Not always. Leaking fluid, a rubbing wheel, broken lights, a deployed airbag or a bonnet that won't latch are all good reasons not to drive it."),
("What should I take out of the car?","Phone, wallet, house keys, medication, child seats, documents and any dashcam memory card. If the car might be written off, assume you won't see it again soon.")]
page('accident-recovery',f'Accident Recovery{IN} | Car & Van Collection | {N}',f'Car not driveable after an accident? {N} collects damaged cars and vans{IN}. What to do at the scene and who to call first. Call {PH}.',
phead('accident-recovery','Accident recovery',"If your car or van can't be driven after a collision, we'll collect it and take it to a garage, a body shop or your home. Check everyone is safe first.","chains","A gloved hand securing a car wheel to a truck bed with a chain")
+steps("What to do at the scene","It's hard to think straight after a crash. Work down this list.",
[("Stop and check for injuries","Stop, switch off the engine and put your hazard lights on. Call 999 if anyone is hurt, there's a fire risk, or the road is blocked. Don't move an injured person unless they're in immediate danger."),
("Get clear of traffic","Move people to safety before you worry about vehicles. If the cars can be moved safely and nobody is hurt, photograph their positions first."),
("Exchange details","Swap names, addresses and registration numbers. Note the time and place, the other car's make and colour, and any witnesses."),
("Take photos","Get wide shots of the whole scene and close-ups of the damage, road markings, signs and number plates."),
("Tell your insurer","Report the accident even if you don't plan to claim. Ask whether they arrange recovery or have a preferred repairer."),
("Call us to collect it","Tell us where the vehicle is, what's damaged and where it needs to go.")])
+split("worker","A recovery worker in hi-vis checking a car on a truck bed","Damage we need to know about",
"<p>Accident damage changes how a vehicle has to be moved. The more you can tell us on the phone, the smoother the collection will be.</p><ul><li>Wheels pushed back, locked or pointing the wrong way</li><li>Airbags gone off, or doors that won't open</li><li>Oil, coolant or fuel on the ground</li><li>Bumpers or panels hanging or dragging</li><li>The car is off the road, in a ditch or against a wall</li><li>It's a hybrid or electric car, especially with damage underneath</li></ul>","stone")
+rows("Where should the car go?","If you're not sure, these are the usual choices and when each one makes sense.",
[("Your insurer's repairer","Often the simplest route if you're claiming. Ask your insurer for the address and whether they're expecting the car."),
("A garage or body shop you trust","Check they can take it and when they're open. Insurers may handle repairs differently if you use your own garage, so ask first."),
("Your home","Useful at night or at weekends. You'll need off-road space, or a legal place to leave a car that may not move again for a while."),
("Somewhere for an inspection","If it may be a write-off, your insurer may want to inspect it. Ask where before it's moved, so it only has to travel once.")],two=True)
+loc("stone")+faqs(af)+end("Need a damaged car collected?","If everyone is safe, call and tell us where it is."),af,'Accident recovery')

# ───────────── Transport
tf=[("Can you move a car that doesn't run?","Yes, non-runners are a normal part of vehicle transport. Tell us whether it rolls, steers and brakes, and whether the tyres hold air, so we can plan the loading."),
("Can you collect a car I've bought?","Yes. Give us the seller's or auction site's address, the release or lot details, and the times collection is allowed. Make sure it's paid for and released before we travel."),
("Does the car need tax, MOT or insurance to be transported?","A vehicle carried fully on a truck isn't being driven on the road, so it doesn't need an MOT for the journey. If you'll be keeping it off the road without tax, you need to declare it off road with a SORN."),
("How much notice do you need?","For planned moves, call as soon as you have a date or a collection window. The more notice you give, the easier it is to fit around you."),
("Can I leave belongings in the vehicle?","Take out valuables, loose items and anything heavy. They can shift on the move, and extra weight matters, especially in vans."),
("Do I have to be there?","Someone needs to hand over the keys and someone needs to receive them. That doesn't have to be you, as long as we have a name and number for each end.")]
page('car-van-transport',f'Car & Van Transport{IN} | Non-Runners Moved | {N}',f'Moving a car or van you can\'t or don\'t want to drive? Non-runners, auction purchases and project cars collected and delivered{IN}. Call {PH}.',
phead('car-van-transport','Car and van transport',"Need a vehicle moved from one place to another? We carry non-runners, auction and private purchases, project cars and vans, across town or further.","on-flatbed","A classic car being carried on the back of a recovery truck")
+rows("What people ask us to move","None of these are emergencies, so we can plan around your day. Call with both postcodes to get started.",
[("Non-runners","Cars that have sat on a drive, failed an MOT or need a specialist who's too far to drive to."),
("Auction purchases","Bought online or in the hall and need it away before storage charges start."),
("Private sales","You've bought a car that isn't taxed or insured yet, or that you'd rather not trust on a long first drive."),
("Classics and projects","Unfinished restorations and cars that only come out on dry days. Tell us about low clearance."),
("Vans","Work vans going to a garage, a buyer or a new depot. Empty them first if you can."),
("Garage to garage","Moving a customer's car between a workshop, body shop, specialist or MOT station.")])
+steps("How a planned move works","There's no rush with these jobs, so everything is agreed before the day.",
[("Call with the basics","Both postcodes, the make and model, and whether it runs. Message photos on WhatsApp if there's anything unusual."),
("Agree a day","Tell us about any deadline, such as an auction's collection cut-off, a garage booking or the end of a parking permit."),
("Handover at collection","Someone gives us the keys and points out existing damage. Hand over any release paperwork the site needs."),
("Handover at delivery","Someone receives the keys, checks the vehicle over and shows us where it should be left. Make sure there's space before we arrive.")])
+sheet("Getting ready for collection","Ten minutes of preparation saves the most time on the day.",
[("Check it rolls","Pump up flat tyres if they'll hold. Free the handbrake if the car has been standing. If it won't roll, tell us."),
("Clear the way","Leave room for a truck to park and load. Mention narrow lanes, low branches, steep drives and permit zones."),
("Sort the keys","Have every key ready, plus the locking wheel nut if the car is going in for work."),
("Record the condition","Take photos of all four sides, the interior and the mileage. It's good practice for every vehicle move.")],"stone light")
+rows("Should you drive it or have it moved?","Sometimes driving is fine. These are the times when it usually isn't.",
[("It has no MOT","You can only drive it to a pre-booked MOT test or to a repair place, and it still has to be roadworthy and insured."),
("It isn't insured for you","Buying a car doesn't put you on a policy. Without insurance in place you can't legally drive it home."),
("It has stood for months","Old fuel, seized brakes, perished tyres and a weak battery tend to show up a few miles down the road, not on the drive.")])
+split("worker","A recovery worker in hi-vis beside a car on a truck bed","What to have ready when you call",
"<p>With this information we can tell you straight away whether we can do it and what happens next.</p><ul><li>Collection and delivery postcodes</li><li>Make, model and registration</li><li>Whether it starts, rolls, steers and brakes</li><li>Anything unusual: lowered, long wheelbase, missing wheels</li><li>The date you'd like, and how flexible you are</li><li>A name and number at each end</li></ul>",flip=True)
+faqs(tf)+end("Got something to move?","Call with both postcodes and the make and model."),tf,'Car and van transport')

# ───────────── Areas
rf=[("How do I find out if you cover my area?",f"Call {PH} with your postcode, or the vehicle's postcode if it's somewhere else. You'll get a yes or no straight away."),
("Can you take my car a long way from where it broke down?","Tell us both ends of the journey when you call. A longer trip can make sense if your own garage is near home and you're not."),
("What if I don't know the postcode?","Use the location button on this page. It puts a map pin into a WhatsApp message, which is more accurate than a postcode on a long road."),
("Can you collect from a motorway?","If you've stopped on a motorway, contact National Highways first on 0300 123 5000. They manage the scene and will tell you what can happen next. Once you're at a safe collection point, call us."),
("Can you get into a multi-storey or underground car park?","Many have height limits too low for a recovery truck. Tell us the height shown at the entrance and which level you're on, so we can say what's possible.")]
if C['towns']: areas='<ul class="areas">'+''.join(f'<li>{e(t)}</li>' for t in C['towns']+C['roads'])+'</ul>'
elif LIVE: areas=f'<div class="acts" style="justify-content:center">{callb()}{wab("wabtn")}</div>'
else: areas='<div class="draft"><b>Draft note for you, not for customers.</b> The client\'s base town, the nearby towns and the main roads go here. They will also be added to the page titles and headings, which is what helps the site appear in local searches.</div>'
page('areas-we-cover',f'Areas We Cover | Vehicle Recovery{IN} | {N}',f'Find out if {N} can reach you{IN}, and how to describe exactly where you are. Call {PH} with your postcode or send a map pin.',
phead('areas-we-cover','Areas we cover',f"The quickest way to check is to call with your postcode. We'll tell you straight away whether we can reach you.","truck-dusk","A recovery truck carrying a black car at dusk",1600,1200)
+f'<section><div class="wrap">{head2("Where we work","We recover vehicles locally and can talk through longer journeys. If you are just outside the area, it is still worth asking.")}{areas}</div></section>'
+loc("stone")
+rows("How to describe where you are","The right details depend on where you've stopped. Give us the one that fits.",
[("On a motorway","Read the nearest blue marker sign or the small post at the roadside: it gives the motorway, direction and distance. Then call National Highways first."),
("On an A road","The road number, the direction you're heading, and the last junction, roundabout or town you passed."),
("On a country lane","A map pin is best. Failing that, the nearest village, plus any farm, pub or junction sign you can see."),
("In a car park","The name, the level, and the height limit at the entrance. Say if the car is nose-in or boxed in."),
("At home or work","The full address, and whether a truck can stop outside. Mention permits, gates or a steep drive."),
("At a garage or auction","The business name, their opening hours and who to ask for when we arrive.")])
+split("worker","A recovery worker in hi-vis beside a car on a truck bed","Places that need extra planning",
"<p>None of these rule out recovery, but we need to hear about them before anyone sets off.</p><ul><li>Low bridges, barriers and height limits</li><li>Narrow lanes with no room to turn</li><li>Mud, grass, sand or snow</li><li>Steep driveways and tight bends</li><li>Red routes, bus lanes and pedestrian streets</li><li>Private land where you need permission to enter</li></ul>","stone",True)
+rows("Drop it nearby or take it home?","If you've broken down away from home, it's worth a minute's thought before the vehicle is loaded.",
[("A garage close by","Good for simple faults that could be fixed the same day. Ring first to check they have space, and work out how you'd get back to collect it."),
("Your own garage","Better for bigger repairs, or if you trust one mechanic. One longer trip can be easier than two shorter ones."),
("Your home","Useful late at night when everything is shut. You can arrange repairs in the morning, but the car may need moving again."),
("Somewhere you're staying","If you're visiting family or on holiday, check that a vehicle that won't move can be left there legally and safely.")],two=True)
+faqs(rf)+end("Not sure if we reach you?","One call will tell you."),rf)

# ───────────── Contact
cf=[("What's the fastest way to reach you?",f"Call {PH}. If you can't talk, or you want to send photos or a map pin, use WhatsApp on the same number."),
("Can I send photos of the vehicle?","Yes, on WhatsApp. One of the whole vehicle, one of the damage or problem, and one showing where it's parked are the most useful."),
("Can I book a collection for another day?","Yes. For planned moves, call or message with both postcodes, the vehicle's details and the date you'd like.")]
hrs=f'<p class="lede">{e(C["hours"])}</p>' if C['hours'] else '' if LIVE else '<div class="draft"><b>Draft note for you, not for customers.</b> Opening hours go here once the client confirms them. If they really do answer day and night, "24 hours" should also go on the home page.</div>'
page('contact',f'Contact {N} | Call {PH}',f'Call {N} on {PH} for car and van recovery{IN}, or send your location and photos on WhatsApp.',
f'''<section class="hero sub">{pic("truck-dusk","","100vw",1600,1200,True)}<div class="wrap form"><div><nav class="crumb" aria-label="Breadcrumb"><a href="./index.html">Home</a> / Contact</nav><h1>Call us and tell us where you are</h1>
<a class="num" href="tel:{TEL}">{PH}</a><p class="lede">For a vehicle that needs collecting now, please ring. For photos, a map pin or a planned move, WhatsApp works well.</p><div class="acts">{callb("big").replace(f"Call {PH}","Call now")}{wab()}</div></div>{reqform()}</div></section>'''
+loc("stone")
+rows("What to have ready","Any of these you can't answer, we'll work out together.",
[("Location","Postcode, road and direction, landmark or map pin."),("Vehicle","Make, model, registration, and whether it's manual, automatic or electric."),("Condition","Whether it starts, rolls and steers, and any damage or leaks."),("Destination","The garage, home or other address it needs to go to."),("People","How many of you there are, and whether anyone is waiting somewhere unsafe."),("Your number","A mobile that's switched on, with enough battery for us to ring back.")])
+('' if not hrs else f'<section class="stone"><div class="wrap split" style="align-items:center"><div><h2>Opening hours</h2></div><div>{hrs}</div></div></section>')
+faqs(cf,p="In danger, or anyone hurt? Call 999 first, then us.")+end("One number for all of it.","Breakdowns, accidents and planned moves."),cf)

# ───────────── Privacy, 404
page('privacy',f'Privacy | {N}',f'How {N} handles your details when you call, message or use this website.',
phead('privacy','Privacy','What happens to your details when you use this website or contact us.')+f'''<section><div class="wrap prose">
<h2 style="margin-top:0">This website</h2><p>This website doesn't set cookies, run analytics or show adverts. The request form doesn't send anything to us: it writes a WhatsApp message on your own device, and we see it only if you send it. What you type is kept in your browser until you close the tab. The company that hosts the site may keep standard server logs, such as IP addresses, for security.</p>
<h2>The location button</h2><p>If you press "Find my location", your phone asks for your permission first. Your position is used only to write a map link into a WhatsApp message on your own device. We receive it only if you choose to send that message.</p>
<h2>When you call or message us</h2><p>We use the details you give us, such as your name, number, location and vehicle, to answer you and carry out the recovery. We may pass on what's needed to a garage or address you've asked us to deliver to. WhatsApp handles messages under its own privacy policy.</p>
<h2>Your rights</h2><p>You can ask what we hold about you, or ask us to correct or delete it, by calling {PH}. If you're unhappy with our answer, you can complain to the Information Commissioner's Office at <a href="https://ico.org.uk">ico.org.uk</a>.</p>
</div></section>''')
open(OUT+'404.html','w').write(open(OUT+'privacy.html').read().split('<main id="main">')[0].replace(f'<title>Privacy | {N}',f'<title>Page not found | {N}').replace('<meta name="description"','<meta name="robots" content="noindex">\n<meta name="description"',1)+f'<main id="main"><section class="dark"><div class="wrap"><h1>That page has moved on</h1><p class="lede" style="margin:20px 0 30px">If you need recovery, just call. Otherwise, head back to the <a href="./index.html">home page</a>.</p>{callb("big")}</div></section></main>'+open(OUT+'privacy.html').read().split('</main>')[1])

pages=[s for s in list(P)+['privacy']]
bots='User-agent: *\nAllow: /\n'+(f'\nSitemap: {D}/sitemap.xml\n' if D else '')
open(OUT+'robots.txt','w').write(bots)
if D: open(OUT+'sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{D}/{"" if not s else href(s)}</loc><lastmod>{TODAY}</lastmod></url>\n' for s in pages)+'</urlset>\n')
u=lambda s:f'{D}/{href(s)}' if D else href(s)
qa=''.join(f'\n### {q}\n{a}\n' for q,a in hf+bf[:4]+af[:4]+tf[:4]+rf[:2])
open(OUT+'llms.txt','w').write(f'''# {N}

> {N} is a UK vehicle recovery business. It recovers cars and vans after breakdowns and accidents, and transports non-runners and purchased vehicles.

- Phone: {PH} ({TEL})
- WhatsApp: {C["whatsapp_e164"]}
'''+(f'- Based in: {TOWN}\n' if TOWN else '')+(f'- Areas: {", ".join(C["towns"])}\n' if C['towns'] else '')+(f'- Hours: {C["hours"]}\n' if C['hours'] else '')+'\n## Pages\n'+''.join(f'- [{FULL.get(s,"Home")}]({u(s)})\n' for s in P)+'\n## Questions and answers\n'+qa)
