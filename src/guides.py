# "The Hard Shoulder": guides and tools. Copy lives in src/content/guides-*.txt.
CAT={'down':('Broken down','breakdown',"Your car has stopped. Here's what to do about it."),'crash':('Crashes','accident','What to do, how scenes are cleared, and what causes them.'),'road':('Roads and weather','motorway','Motorways, floods, winter, potholes and low bridges.'),'trade':('Inside recovery','flatbed','How the trade works, where it came from and what the words mean.'),'own':('Owning a car','key','Checks, paperwork and hard decisions.')}
GD={}
for f in ('guides-1.txt','guides-2.txt','guides-3.txt'):
    for b in blocks(f):
        k,h,t,c,im,ico=b[0].split('|');d=dict(k=k,s='guides/'+k,h=h,t=t,c=c,im=im,ico=ico,body=[],src=[])
        for l in b[1:]:
            m=re.match(r'([DLTQRS]): ',l)
            if not m: d['body'].append(l);continue
            v=l[3:]
            if m[1]=='Q': d['q']=qas(v)
            elif m[1]=='R': d['r'],d['sv']=[[x.strip() for x in y.split(',')] for y in v.split(' | ')]
            elif m[1]=='S': d['src']=[x.split('=',1) for x in v.split(' | ')]
            elif m[1]=='T': d['tk']=v.split(' | ')
            else: d[m[1].lower()]=v
        d['words']=len(re.findall(r'\w+',' '.join(d['body'])));GD[k]=d;FULL['guides/'+k]=re.split(r'[:?] ',h)[0] if len(h)>48 else h;CRUMB['guides/'+k]=['guides']
FULL['guides']='Guides'
for k,n in {'first-ten-minutes':'First ten minutes','car-wont-start-sounds':"Won't start: what the sound means",'dashboard-warning-lights':'Warning light decoder','engine-overheating':'Overheating','jump-start-safely':'How to jump start','flat-tyre-guide':'Flat tyre guide','electric-car-breakdown':'Electric car breakdowns','automatic-4x4-towing':'Towing automatics, 4x4s and EVs','breakdown-with-children-and-pets':'Children and pets','after-a-crash':'After a crash','how-a-crash-is-cleared':'How a crash is cleared','is-it-safe-to-drive':'Is it safe to drive?','why-crashes-happen':'Why crashes happen','stopping-distances':'Stopping distance tool','first-on-the-scene':'First on the scene','find-your-location':'Find yourself on a motorway','smart-motorways':'Smart motorways','winter-breakdown-kit':'Winter kit','flooded-roads':'Flooded roads','pothole-damage':'Pothole damage','low-bridges-manchester':'Low bridge list','history-of-vehicle-recovery':'History of the tow truck','types-of-recovery-truck':'Types of recovery truck','how-cars-are-loaded':'How cars are loaded','recovery-jargon':'Recovery jargon','passing-a-recovery-truck':'Passing a recovery truck','choosing-a-recovery-company':'Choosing a recovery company','breakdown-myths':'Breakdown myths','moving-a-car-without-mot':'Moving a car with no MOT','repair-or-scrap':'Repair or scrap?','ten-minute-checks':'Ten-minute checks','breakdown-quiz':'Breakdown quiz','wrong-fuel':'Wrong fuel','breakdown-alone-at-night':'Alone at night'}.items(): GD[k]['n']=n;FULL['guides/'+k]=n
GFOR={}
for g in GD.values():
    for s in g['sv']: GFOR.setdefault(s,[]).append(g)
def inl(t):
    t=e(t,quote=False);t=re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',t)
    return re.sub(r'\[(.+?)\]\((.+?)\)',lambda m:f'<a href="./{href(m[2])}">{m[1]}</a>',t)
LIGHTS=[('red','Oil pressure','An oil can with a drip','Stop at once and switch off. The engine can be wrecked within minutes.','<path d="M4 22h6l5-6h12l3 5 13-6-9 17H14l-4-6H4zM21 16v-4h-5"/><path d="M44 21v4"/>'),
('red','Engine temperature','A thermometer in waves','Stop, switch off and let it cool. Never open a hot coolant cap.','<path d="M24 6v20M24 11h7M24 17h7"/><circle cx="24" cy="30" r="4.500"/><path d="M5 38c4-4 8-4 12 0s8 4 12 0 8-4 14 0"/>'),
('red','Battery not charging','A battery with + and −','The alternator may have failed. The car will stop when the battery runs out, so get somewhere safe now.','<rect x="5" y="15" width="38" height="25" rx="3"/><path d="M11 15v-5h7v5M30 15v-5h7v5M12 27h7M30 27h7M33.500 23.500v7"/>'),
('red','Brake system','An exclamation mark in a circle','Check the handbrake is off. Still on? Low fluid or a brake fault. Don\'t drive it.','<circle cx="24" cy="24" r="12"/><path d="M24 17v9M24 30.500v.5M8 12a20 20 0 0 0 0 24M40 12a20 20 0 0 1 0 24"/>'),
('red','Power steering','A steering wheel with !','The steering may go very heavy. Stop somewhere safe before it does.','<circle cx="19" cy="24" r="14"/><circle cx="19" cy="24" r="4"/><path d="M5.500 22 15 23M32.500 22 23 23M19 28v10M41 14v14M41 34v.5"/>'),
('red','Airbag','A person with a circle in front','The airbags may not work in a crash. Drive only if you must, and get it checked urgently.','<circle cx="17" cy="10" r="4"/><path d="M14 18v13h11l6 10M14 31l-4 10M10 14l-2 14"/><circle cx="31" cy="21" r="6"/>'),
('amber','Engine management','An engine outline','Steady: drive gently and get it checked soon. Flashing: ease off and stop, or you may ruin the catalytic converter.','<path d="M10 20h6v-5h16v5h5l3 4h4v13h-4l-3 4H18l-5-6h-3zM4 22v11M4 28h6M24 15v-5M18 10h12"/>'),
('amber','Tyre pressure','A tyre cross-section with !','Stop soon and look at all four. If one is visibly low, don\'t carry on at speed.','<path d="M12 40c-6-8-8-20-2-30M36 40c6-8 8-20 2-30M10 40h28M24 14v12M24 32v.5"/>'),
('amber','ABS','The letters ABS in a circle','Normal brakes should still work, but the wheels may lock in hard braking. Leave more room.','<circle cx="24" cy="24" r="13"/><path d="M7 12a21 21 0 0 0 0 24M41 12a21 21 0 0 1 0 24"/><text x="24" y="28" text-anchor="middle" font-size="11" font-weight="800" fill="currentColor" stroke="none">ABS</text>'),
('amber','Diesel particulate filter','A box with dots and pipes','The filter is filling with soot. A steady 15 to 20 minute run at higher speed may clear it. If it stays on, see a garage.','<rect x="12" y="13" width="24" height="22" rx="2"/><path d="M4 24h8M36 24h8M19 20v.5M24 20v.5M29 20v.5M19 28v.5M24 28v.5M29 28v.5"/>'),
('amber','Traction control','A car with wavy lines','Flashing: it\'s working, so the road is slippery. Ease off. Steady: it\'s off or has a fault.','<path d="M12 22l4-9h16l4 9v9H12zM16 26v.5M32 26v.5M17 36c-5 2 5 4 0 7M31 36c-5 2 5 4 0 7"/>'),
('amber','Low fuel','A petrol pump','Fill up at the next station. Don\'t start a motorway run to see how far it goes.',ART['fuel']),
('amber','Glow plug','A coiled wire','Diesel only. Wait for it to go out before you start. Flashing while driving means a fault.','<path d="M4 28h7c0-14 11-14 11-4 0 7-7 7-7 0 0-10 18-10 18 0 0 7-7 7-7 0 0-10 11-10 11 4h7"/>'),
('green','Dipped headlights','A lamp with slanted lines','Just telling you they\'re on.','<path d="M26 12c10 0 16 5 16 12s-6 12-16 12c3-8 3-16 0-24zM20 14 6 18M20 21 6 25M20 28 6 32M21 35 7 39"/>'),
('green blue','Main beam','A lamp with straight lines','Full beam is on. Dip it for oncoming cars and when you\'re following someone.','<path d="M26 12c10 0 16 5 16 12s-6 12-16 12c3-8 3-16 0-24zM20 14H6M20 21H6M20 28H6M20 35H6"/>')]
GLOSS=[('A-frame','A towing frame that lets one car pull another with all its wheels on the road.'),('Air cushion','A strong inflatable bag used to lift an overturned lorry gently.'),('Arrester bed','A deep gravel lane beside a steep hill that stops runaway vehicles.'),('ATF','Authorised treatment facility. A site licensed to scrap vehicles.'),('Beavertail','A truck whose fixed deck slopes down at the back so cars can be driven or winched up.'),('Bobtail','A lorry cab driving without its trailer.'),('Boom','The lifting arm on a recovery truck.'),('Bridle','A V-shaped strap or chain that spreads the pull between two points on a car.'),('Casualty','The broken-down or damaged vehicle. Not a person.'),('Chock','A wedge that stops a wheel from rolling.'),('Dolly','A small set of wheels placed under a car that can\'t roll on its own.'),('Driver location sign','The blue motorway sign showing the road, carriageway and distance.'),('Emergency area','An orange lay-by on a smart motorway for breakdowns only.'),('Flatbed','Any truck that carries the whole car on a flat deck.'),('GVW','Gross vehicle weight. The most a vehicle is allowed to weigh, fully loaded.'),('Hard shoulder','The lane at the edge of a motorway for emergencies.'),('Heavy','Short for a heavy recovery job or truck: lorries, buses and coaches.'),('HETO','Highways England Traffic Officer, an older name you may still hear for National Highways patrols.'),('Hydrolock','When water gets into an engine\'s cylinders and stops it turning.'),('Live lane','A lane with traffic still using it.'),('Locked up','When a wheel won\'t turn, often because of brakes or crash damage.'),('Marker post','The small numbered post every 100 metres along a motorway.'),('Non-runner','A vehicle whose engine won\'t run.'),('Ratchet strap','The strap that holds each wheel to the deck, tightened with a handle.'),('Recovery','Taking a vehicle somewhere else, instead of fixing it where it is.'),('Red X','The sign that means a motorway lane is closed.'),('Roadside assist','Trying to get the car going where it stands.'),('RTC','Road traffic collision. What the police call a crash.'),('Shackle','A U-shaped metal link used to join chains, straps and cables.'),('Skates','Slippery plastic shoes that go under locked wheels so a car can slide.'),('Snatch block','A pulley that changes the direction of a winch cable or doubles its pull.'),('SORN','Statutory Off Road Notification. It tells DVLA a vehicle is off the road.'),('Spec lift','Short for spectacle lift. An arm that raises a car by two of its wheels.'),('Spreader bar','A bar that keeps lifting straps apart so they don\'t crush the bodywork.'),('Tilt and slide','A flatbed whose deck slides back and tips to meet the road. Also called a slidebed.'),('Total loss','A vehicle judged not worth repairing.'),('Towing eye','A steel loop, usually screwed in behind a small cover in the bumper.'),('Traffic officer','National Highways staff in black and yellow patrol cars. They can stop and direct traffic.'),('Underlift','A lifting arm that goes under a vehicle, mostly used for lorries.'),('V5C','The vehicle log book. It shows who the registered keeper is.'),('Winch','The powered drum and cable that pulls a vehicle on to the truck.'),('Winch out','Pulling a stuck vehicle back to firm ground.'),('Wrecker','A truck with a crane or boom, usually for heavy vehicles.')]
QUIZ=[("Your car dies on a motorway hard shoulder at night in the rain. Where do you wait?",["In the car with the doors locked","Behind the barrier, away from the car","In front of the car, where you can be seen"],1,"Get out on the left and stand behind the barrier, even if it's wet, cold or dark. A stopped car on a hard shoulder can be hit."),
("How far do you travel before stopping from 70 mph on a dry road?",["About 53 metres","About 73 metres","About 96 metres"],2,"The Highway Code figure is 96 metres: 21 thinking and 75 braking. In the wet it's at least double."),
("You've put petrol in your diesel but haven't started it. What next?",["Fill the rest with diesel","Leave the ignition off and tell the staff","Drive gently to a garage"],1,"Don't switch anything on. Have the tank drained or the car collected."),
("Where can you use a warning triangle?",["Any road, at least 45 metres back","Motorways only","Most roads, but never on a motorway"],2,"Put it at least 45 metres behind you on ordinary roads, if it's safe. Never use one on a motorway."),
("A red X is showing over your lane. What does it mean?",["Slow to 40 mph","The lane is closed, so move out of it","The lane is for lorries only"],1,"There may be a stopped car or a person ahead. Driving under a red X is an offence."),
("The last jump lead clamp goes on...",["Bare metal on the flat car, away from the battery","The flat battery's negative terminal","The good car's bumper"],0,"Connecting to metal away from the battery keeps any spark clear of battery gas."),
("You swapped no details after damaging a parked car. How long do you have to report it?",["24 hours at most","Seven days","28 days"],0,"Tell the police as soon as you reasonably can, and in any case within 24 hours."),
("Your electric car has broken down. How should it travel?",["Towed on a rope in neutral","Pulled with its back wheels lifted","Carried with its driven wheels off the road"],2,"Turning the wheels turns the motor. Most makers want an EV carried on a flatbed.")]
CAUSES=[('Not looking properly',50),('Overshot a junction or poor turn',22),('Too fast for the conditions',16),('Over the speed limit',16),('Aggressive or reckless driving',15),('Distraction',12),('Alcohol',9),('Inexperienced or learner driver',9),('Passing too close',9),('Pedestrian careless or in a hurry',8)]
def metres(h):
    m=re.match(r"(\d+)'(?:(\d+)\")?",h)
    return round((int(m[1])*12+int(m[2] or 0))*.0254,2) if m else float(h.split()[0])
def tool(k):
    if k=='lights':
        return '<div class="lamps"><div class="flt" role="group" aria-label="Filter by colour">'+''.join(f'<button type="button" data-f="{f}" aria-pressed="{"true" if f=="all" else "false"}">{n}</button>' for f,n in (('all','All lights'),('red','Red: stop'),('amber','Amber: soon'),('green','Green or blue: on')))+'</div><ul>'+''.join(f'<li class="{c}" data-c="{c.split()[0]}"><svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.600" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{s}</svg><div><h3>{n}</h3><p class="lk">{lk}</p><p>{t}</p></div></li>' for c,n,lk,t,s in LIGHTS)+'</ul></div>'
    if k=='causes':
        return '<figure class="bars"><figcaption>Factors recorded in fatal or serious crashes, Great Britain, 2025</figcaption><dl>'+''.join(f'<div><dt>{n}</dt><dd><i style="width:{v*1.7:.0f}%"></i><b>{v}%</b></dd></div>' for n,v in CAUSES)+'</dl></figure>'
    if k=='stopping':
        return f'''<div class="stop" id="stop"><div class="sc"><label for="sp">Your speed: <b id="spv">30 mph</b></label><input id="sp" type="range" min="20" max="70" step="10" value="30"><div class="flt" role="group" aria-label="Road surface"><button type="button" data-m="1" aria-pressed="true">Dry</button><button type="button" data-m="2" aria-pressed="false">Wet</button><button type="button" data-m="10" aria-pressed="false">Ice</button></div></div><div class="sv" aria-hidden="true"><i class="th"></i><i class="br"></i><em>{art("breakdown")}</em></div><p class="out" role="status"><b>23 metres</b> to stop. That's about 6 car lengths: 9 metres thinking, 14 metres braking.</p></div>'''
    if k=='glossary': return '<dl class="glos">'+''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a,b in GLOSS)+'</dl>'
    if k=='bridges':
        L={}
        for a in AR.values():
            if a['b']=='surrounding-towns': continue
            for r,h in a['low']:
                x=metres(h)
                if 2.6<=x<=4.45: L.setdefault((r,x),[]).append(a)
        def ft(x): i=int(x/.0254+.001);return f"{i//12}'{i%12}\""
        return f'<p>{len(L)} roads with a signed limit under 4.5 metres. Tap an area for its page.</p><div class="tw"><table class="tab"><thead><tr><th scope="col">Height</th><th scope="col">Road</th><th scope="col">Near</th></tr></thead><tbody>'+''.join(f'<tr><th scope="row">{x:.1f} m ({ft(x)})</th><td>{e(r)}</td><td>{", ".join(A(a["k"],a["n"]) for a in v[:2])}</td></tr>' for (r,x),v in sorted(L.items(),key=lambda z:z[0][1]))+'</tbody></table></div><p class="src">Heights are rounded, and the sign may show either unit. Data © <a href="https://www.openstreetmap.org/copyright" rel="noopener">OpenStreetMap contributors</a>, December 2026. Always follow the sign on the road.</p>'
    if k=='quiz':
        return '<form class="quiz" id="quiz">'+''.join(f'<fieldset data-a="{a}"><legend><span>{i+1}</span> {q}</legend>'+''.join(f'<label><input type="radio" name="q{i}" value="{j}"> {o}</label>' for j,o in enumerate(op))+f'<p class="why2" hidden>{w}</p></fieldset>' for i,(q,op,a,w) in enumerate(QUIZ))+f'<p class="score" role="status">Pick an answer to see why.</p></form><noscript><h3>Answers</h3><ol>{"".join(f"<li>{op[a]}. {w}</li>" for q,op,a,w in QUIZ)}</ol></noscript>'
def md(lines):
    o='';i=0;toc=[]
    while i<len(lines):
        l=lines[i]
        if not l.strip(): i+=1;continue
        if l[:3]=='## ': toc.append((sl(l[3:]),l[3:]));o+=f'<h2 id="{sl(l[3:])}">{inl(l[3:])}</h2>';i+=1
        elif l[:2]=='> ': o+=f'<aside class="tipbox">{inl(l[2:])}</aside>';i+=1
        elif l[0]=='{': o+=tool(l[6:-1]);i+=1
        elif l[:2]=='- ' or re.match(r'\d+\. ',l):
            u=l[0]=='-';L=[]
            while i<len(lines) and (lines[i][:2]=='- ' if u else re.match(r'\d+\. ',lines[i])): L.append(re.sub(r'^(- |\d+\. )','',lines[i]));i+=1
            t='ul' if u else 'ol';o+=f'<{t}>'+''.join(f'<li>{inl(x)}</li>' for x in L)+f'</{t}>'
        elif l[0]=='|':
            L=[]
            while i<len(lines) and lines[i][:1]=='|': L.append([x.strip() for x in lines[i][2:].split(' | ')]);i+=1
            o+='<div class="tw"><table class="tab"><thead><tr>'+''.join(f'<th scope="col">{inl(x)}</th>' for x in L[0])+'</tr></thead><tbody>'+''.join('<tr>'+f'<th scope="row">{inl(r[0])}</th>'+''.join(f'<td>{inl(x)}</td>' for x in r[1:])+'</tr>' for r in L[1:])+'</tbody></table></div>'
        else: o+=f'<p>{inl(l)}</p>';i+=1
    return o,toc
WORDS={'flat-tyre-guide':'puncture blowout wheel','pothole-damage':'puncture tyre','jump-start-safely':'flat battery dead','car-wont-start-sounds':'flat battery dead','winter-breakdown-kit':'snow ice frost','flooded-roads':'rain water','engine-overheating':'hot smoke radiator','after-a-crash':'accident collision','wrong-fuel':'petrol diesel','electric-car-breakdown':'tesla hybrid charge','moving-a-car-without-mot':'sorn tax','repair-or-scrap':'dvla v5c'}
def mins(g): return max(2,round(g['words']/200))
def gcard(g): return f'<a class="card gc" data-g="{g["c"]}" data-q="{e(" ".join(sorted(set(re.findall(r"[a-z0-9]{3,}",(" ".join([g["h"],g["d"],g["n"],g["l"],WORDS.get(g["k"],""),*g["tk"],*[x for x,_ in g["q"]]])).lower())))))}" href="./{href(g["s"])}">{art(g["ico"])}<h3>{e(g["h"],quote=False)}</h3><p>{e(g["l"],quote=False)}</p><span>{CAT[g["c"]][0]} · {mins(g)} min read {ARR}</span></a>'
def gband(slug):
    if slug.startswith('guides') or slug in('privacy','sitemap','guides'): return ''
    L=[GD[k] for k in ('dashboard-warning-lights','stopping-distances','breakdown-quiz','after-a-crash','history-of-vehicle-recovery','low-bridges-manchester')] if not slug else list(GFOR.get(slug,[]))
    if slug.startswith('motorways/'): L=[GD[k] for k in ('find-your-location','smart-motorways','first-ten-minutes')]
    if slug=='safiullah': L=[GD[k] for k in ('first-ten-minutes','why-crashes-happen','choosing-a-recovery-company')]
    if not L: return ''
    n=6 if not slug else 3
    return f'<section class="{"stone" if not slug else ""}"><div class="wrap"><div class="head"><h2>{"From The Hard Shoulder" if not slug else "Guides worth a read"}</h2><p class="lede">{"Our guides to breakdowns, crashes and the recovery trade, with tools you can play with." if not slug else "Straight answers on the questions around this."}</p></div><div class="cards">{"".join(map(gcard,L[:n]))}</div><p class="allp">{A("guides",f"See all {len(GD)} guides")}</p></div></section>'
def guides():
    G=list(GD.values())
    q=[('What is The Hard Shoulder?',f'It\'s the guides section of the {N} website. It covers breakdowns, crashes, motorways, the recovery trade and owning a car.'),('Who writes these guides?',f'{AUTH}, for {N}. Safety and legal advice follows the Highway Code, GOV.UK and National Highways, and each guide links to its sources.'),('Can I read these if I\'ve just broken down?',f'Yes, but get safe first and then call {PH}. Start with the guide to your first ten minutes.')]
    TL=[('dashboard-warning-lights','What does that light mean?'),('stopping-distances','Could you stop in time?'),('breakdown-quiz','Would you know what to do?'),('low-bridges-manchester','Will your van fit?'),('recovery-jargon','What did the driver just say?')]
    b=hero('guides','The Hard Shoulder',"Guides, tools and stories about breakdowns, crashes and the people who clear them up. Pull over and have a read.",'truck-dusk')
    b+=f'<section class="dark tools"><div class="wrap"><div class="head"><h2>Things to play with</h2><p class="lede">Five quick tools. Nothing to download, nothing to sign up for.</p></div><div class="tl">{"".join(f"""<a href="./{href("guides/"+k)}">{art(GD[k]["ico"])}<b>{t}</b><span>{GD[k]["n"]} {ARR}</span></a>""" for k,t in TL)}</div></div></section>'
    b+=f'<section id="all"><div class="wrap"><div class="head"><h2>All {len(G)} guides</h2><p class="lede">Pick a subject, or search for what\'s happened.</p></div><div class="gf"><label for="gq">{ic("pin")}<span class="vh">Search the guides</span><input id="gq" type="search" autocomplete="off" placeholder="Try: steam, tow, puncture"></label><div class="flt" role="group" aria-label="Filter by subject"><button type="button" data-f="all" aria-pressed="true">Everything</button>{"".join(f"""<button type="button" data-f="{k}" aria-pressed="false">{v[0]}</button>""" for k,v in CAT.items())}</div><p class="fnote" role="status"></p></div>'
    b+=''.join(f'<div class="gsec" data-s="{k}"><h2 class="gh">{v[0]}</h2><p>{v[2]}</p><div class="cards">{"".join(gcard(g) for g in G if g["c"]==k)}</div></div>' for k,v in CAT.items())+'</div></section>'
    ed={"@type":"CollectionPage","name":"The Hard Shoulder","hasPart":[{"@type":"Article","headline":g['h'],"url":f'{D}/{href(g["s"])}'} for g in G]}
    page('guides',f'The Hard Shoulder: Breakdown & Accident Guides | AH',f'{len(G)} free guides on breakdowns, car accidents, motorways and vehicle recovery, plus a warning light decoder, stopping distance tool and quiz.',b+faqs(q)+end('Reading this at the roadside?','Get safe first, then call.'),q,ld=ed)
    for g in G:
        body,toc=md(g['body'])
        side=f'<nav class="toc" aria-label="On this page"><b>On this page</b><ol>{"".join(f"""<li><a href="#{a}">{e(t,quote=False)}</a></li>""" for a,t in toc)}</ol></nav>'
        src=f'<p class="src">Sources: {", ".join(f"""<a href="{e(u)}" rel="noopener">{e(n)}</a>""" for n,u in g["src"])}. Checked {NICE}.</p>' if g['src'] else ''
        b=phead(g['s'],e(g['h'],quote=False),e(g['l'],quote=False),*IMG[g['im']]).replace('</time></p>',f'</time> · {mins(g)} min read</p>',1)
        b+=f'<section class="art"><div class="wrap ag">{side}<article class="prose"><div class="tk"><b>The short version</b><ul>{"".join(f"<li>{e(t,quote=False)}</li>" for t in g["tk"])}</ul></div>{body}{src}</article></div></section>'
        b+=faqs(g['q'],'Quick answers')+f'<section class="stone"><div class="wrap"><div class="head"><h2>Keep reading</h2></div><div class="cards">{"".join(gcard(GD[r]) for r in g["r"])}</div></div></section>'+linksec('If you need a hand',[('Services',[(s,FULL[s]) for s in g['sv']]),('More guides',[('guides','All guides')]+[(x['s'],x['n']) for x in G if x['c']==g['c'] and x['k']!=g['k'] and x['k'] not in g['r']][:6])])+end('Need recovery now?',"Call and tell us where you are and what's happened.")
        t=g['t']+' | AH Recovery';url=f'{D}/{href(g["s"])}'
        ld={"@type":"Article","headline":g['h'],"description":g['d'],"inLanguage":"en-GB","datePublished":GPUB,"dateModified":TODAY,"author":{"@id":(D or '')+"/#safiullah"},"publisher":{"@id":(D or '')+"/#business"},"articleSection":CAT[g['c']][0],"wordCount":g['words'],"keywords":g['n']}
        if D: ld|={"image":f'{D}/assets/img/{g["im"]}.webp',"mainEntityOfPage":url,"url":url}|({"citation":[u for _,u in g['src']]} if g['src'] else {})
        page(g['s'],t if len(t)<=62 else g['t'],g['d'],b,g['q'],ld=ld)
GPUB='2026-12-27'
