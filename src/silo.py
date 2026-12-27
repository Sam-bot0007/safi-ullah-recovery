# The content silo: services, areas, motorways, postcodes, author. Copy lives in src/content/*.txt.
K=R+'/src/content/';rd=lambda f:open(K+f).read()
sl=lambda n:re.sub(r'[^a-z0-9]+','-',n.lower().replace("'",'')).strip('-')
def qas(t): return [tuple(x.strip() for x in q.split(' :: ',1)) for q in t.split(' | ')]
def bul(t): return [tuple(x.strip() for x in l[2:].split(' :: ',1)) for l in t]
def blocks(f): return [b.strip('\n').split('\n') for b in re.split(r'^@',rd(f),flags=re.M)[1:]]
IMGS=[('truck-dusk','A recovery truck carrying a black car at dusk',1600,1200),('on-flatbed','A classic car being carried on the back of a recovery truck',1600,1067),('bonnet','Two people looking under the bonnet of a broken-down car',1600,1067),('chains','A gloved hand securing a car wheel to a truck bed with a chain',1600,1067),('worker','A recovery worker in hi-vis checking a car on a truck bed',1600,1067)]
IMG={i[0]:i for i in IMGS}
# services
SV={};SVN={'breakdown-recovery':('breakdown-recovery','Breakdown recovery','breakdown'),'accident-recovery':('accident-recovery','Accident recovery','accident'),'vehicle-transport':('car-van-transport','Vehicle transport','flatbed')}
for b in blocks('services.txt'):
    s,n,h,t,im,ico=b[0].split('|');d=dict(slug='services/'+s,n=n,h=h,t=t,im=im,ico=ico,sec=[],q=[])
    for l in b[1:]:
        if l[:3]=='D: ': d['d']=l[3:]
        elif l[:3]=='L: ': d['l']=l[3:]
        elif l[:3]=='Q: ': d['q'].append(tuple(l[3:].split(' :: ',1)))
        elif l[:2]=='- ': d['sec'][-1][3].append(tuple(l[2:].split(' :: ',1)))
        elif l: d['sec'].append((l[0],*l[2:].split(' | ',1),[]))
    SV[s]=d;d['n']=n=n[0]+n[1:].lower() if s!='scrap-my-car' else n;SVN[s]=(d['slug'],n,ico);FULL[d['slug']]=n;CRUMB[d['slug']]=['services']
CRUMB|={'motorways':['areas-we-cover'],'postcodes':['areas-we-cover']}
FULL|={'services':'All Services','motorways':'Motorways','postcodes':'Postcodes'}
# boroughs and areas
DISP={'Chorlton-cum-Hardy':'Chorlton','Mottram in Longdendale':'Mottram'}
BS=lambda b:'surrounding-towns' if b=='beyond' else b
BORO={}
for b in blocks('boroughs.txt'):
    k,n=b[0].split('|');BORO[BS(k)]=dict(n=n,l=b[1][3:],i=b[2][3:],p=bul(x for x in b[3:] if x[0]=='-'),q=qas(b[-1][3:]));FULL['areas/'+BS(k)]=n;CRUMB['areas/'+BS(k)]=['areas-we-cover']
TOP={'Moss Side':'A5103 Princess Road','Rusholme':'A6010 Wilmslow Road','Ardwick':'A6 London Road','Bromley Cross':'B6472 Darwen Road'}
PL=json.load(open(K+'places.json'));AR={}
OCF={'Manchester City Centre':['M1','M2','M3','M4'],'Rusholme':['M14','M13'],'Fallowfield':['M14'],'Ashton-under-Lyne':['OL6','OL7'],'Hollinwood':['OL8','OL9'],'Liverpool':['L1','L2','L3'],'Warrington':['WA1','WA2'],'Macclesfield':['SK10','SK11'],'Hale':['WA15','WA14'],'Ardwick':['M12','M13'],'Little Hulton':['M38'],'Moss Side':['M14','M15'],'Gorton':['M18'],'Salford Quays':['M50','M5']}
JF={'Blackburn':['M65 J5','M65 J6'],'Preston':['M6 J31','M6 J30'],'Macclesfield':[],'Liverpool':['M62 J4'],'St Helens':['M62 J7','M6 J23'],'Widnes':['M62 J7'],'Rawtenstall':['M66 J1'],'Huddersfield':['M62 J24','M62 J25'],'Halifax':['M62 J24'],'Warrington':['M62 J9','M6 J21'],'Bromley Cross':['M66 J1','M61 J4'],'Chorley':['M61 J8','M6 J28'],'Prestwich':['M60 J17'],'Whitefield':['M60 J17'],'Standish':['M6 J27'],'Manchester Airport':['M56 J5','M56 J6'],'Partington':['M60 J8','M6 J21'],'Irlam':['M60 J11'],'Wilmslow':['M56 J6'],'Uppermill':['M62 J21','M62 J22'],'Longsight':['M60 J24'],'Rusholme':['M60 J24','M60 J5']}
ELR=('Bury, Bolton','Ramsbottom','Rawtenstall','Irwell Vale','Summerseat','Burrs','Heywood','Trencherbone','Manor Station','Preston Riverside')
JOK={'M60':range(1,28),'M602':range(1,4),'M61':range(1,10),'M66':range(1,5),'M67':range(1,5)}
def juncs(n,p):
    if n in JF: return JF[n]
    o=[]
    for j in p['j']:
        m,x,_=j.rsplit(' ',2);x=x[1:].split(';')[0];num=int(re.match(r'\d+',x)[0])
        if m=='M67' and num==24: m='M60'
        if m=='M602' and num==12: m='M60'
        if m=='M62' and num<4: m='M57'
        if m=='M60' and num==4 and p['p'][0]>53.45: m='M66'
        if m in JOK and num not in JOK[m]: continue
        if f'{m} J{x}' not in o and f'{m} J{x}'!='M60 J18' : o.append(f'{m} J{x}')
    return o[:2]
def ht(h): return h if "'" in h else f'{float(h):.1f} m'.replace('.0 m',' m')
def okh(h):
    if "'" in h: return True
    try: return 2<float(h)<5
    except ValueError: return False
for f in ('areas-1.txt','areas-2.txt','areas-3.txt'):
    for b in blocks(f):
        n=b[0].strip();p=PL[n];g={x[0]:x[3:] for x in b[1:]};bo=BS(p['b']);k=f'areas/{bo}/{sl(DISP.get(n,n))}'
        rd_={}
        for x in p['roads']:
            a,m=x.split(' ',1)
            if ';' in a or re.search('Circle|Roundabout|Interchange|Island|Link|Fulshaw Cross|Saint John',x): continue
            rd_.setdefault(a,[]).append(m)
        st=[(x.rsplit(' ',1)[0].replace(' (Manchester)',''),float(x.rsplit(' ',1)[1])) for x in p['st']]
        AR[n]=dict(n=DISP.get(n,n),k=k,b=bo,p=p['p'],oc=OCF.get(n) or [o for o in p['o'] if o not in('M60','M61','M99')][:2],ad=p['ad'].replace('St. ','St '),
          roads=sorted([f'{a} {v[0]}' for a,v in rd_.items()],key=lambda x:(x!=TOP.get(n),x[0]!='A'))[:4],low=[] if bo=='surrounding-towns' and n in('Rawtenstall',) else [(x.rsplit(' ',1)[0],ht(x.rsplit(' ',1)[1])) for x in p['low'] if okh(x.rsplit(' ',1)[1])],
          st=[s for s,d in st if d<2.2 and not s.startswith(ELR)],j=juncs(n,p),nb=[re.sub(r' [\d.]+$','',x) for x in p['nb']],i=g['I'],l=g['L'],s=[tuple(x.split('=',1)) for x in g['S'].split(' | ')],q=qas(g['Q']))
        FULL[k]=AR[n]['n'];CRUMB[k]=['areas-we-cover','areas/'+bo]
AR['Lees']['nb']=[x for x in AR['Lees']['nb']]
# motorways
MW={}
for b in blocks('motorways.txt'):
    k,n,t,bo=b[0].split('|');g={x[0]:x[3:] for x in b[1:] if x[0]!='-'}
    MW[k]=dict(k='motorways/'+k,n=n,t=t,b=BS(bo),l=g['L'],i=g['I'],p=bul(x for x in b[1:] if x[0]=='-'),j=[x.split('=',1) for x in g['J'].split('|')],q=qas(g['Q']))
    FULL['motorways/'+k]=n;CRUMB['motorways/'+k]=['areas-we-cover','motorways']
MK={v['n']:v['k'] for v in MW.values()}
# postcodes
PC={};OC=json.load(open(K+'outcodes.json'))
DI={x.split(' ',1)[0]:x.split(' ',1)[1] for l in rd('districts.txt').strip().split('\n') for x in l.split('|')}
for b in blocks('postcodes.txt'):
    k,c,n,t=b[0].split('|');PC[c]=dict(k='postcodes/'+k,n=n,t=t,l=b[1][3:],i=b[2][3:],q=qas(b[3][3:]));FULL['postcodes/'+k]=c+' postcodes';CRUMB['postcodes/'+k]=['areas-we-cover','postcodes']
A=lambda s,n:f'<a href="./{href(s)}">{e(n)}</a>'
chips=lambda it:'<ul class="chips">'+''.join(f'<li>{A(s,n)}</li>' for s,n in it)+'</ul>'
def hero(slug,h1,l,im,fig=''):
    i=IMG[im];return phead(slug,h1,l,*i)
def scrapform():
    return f'''<form class="req" id="scrap" data-wa="{WA}" data-hi="Hi, I'd like to scrap my car." novalidate><h2>Scrap my car</h2><p>We come to you and <b>collect it free</b>. This opens in WhatsApp, ready to send.</p>
<div class="two"><label for="s-reg">Registration<input id="s-reg" data-k="Registration" autocomplete="off" autocapitalize="characters" placeholder="AB12 CDE" data-need="Add the registration, so we know which car it is."></label><label for="s-car">Make and model<input id="s-car" data-k="Vehicle" placeholder="Ford Focus"></label></div>
<label for="s-where">Where is the car?<input id="s-where" data-k="Location" placeholder="Postcode or area" data-need="Tell us where the car is, so we can plan the collection."></label>
<div class="two"><label for="s-state">Condition<select id="s-state" data-k="Condition"><option>Runs and drives</option><option>Starts but won't drive</option><option>Doesn't start</option><option>Failed its MOT</option><option>Accident damage</option><option>Parts missing</option></select></label><label for="s-v5">Got the log book?<select id="s-v5" data-k="V5C log book"><option>Yes</option><option>No</option><option>Not sure</option></select></label></div>
<div class="two"><label for="s-name">Your name<input id="s-name" data-k="Name" autocomplete="name"></label><label for="s-tel">Phone number<input id="s-tel" type="tel" data-k="Phone" autocomplete="tel"></label></div>
<a class="btn go" href="{WALINK}">{ic("wa")}<span>Send my scrap enquiry</span></a><p class="note" role="status">Prefer to talk? Call {PH}.</p></form>'''
def scrapband(where=''):
    w=f' in {where}' if where else ''
    return f'<section class="scrapb"><div class="wrap"><i>{art("scrap")}</i><div><h2>Scrapping a car{w}? <span>We collect it free.</span></h2><p>MOT failure, non-runner or damaged. Free collection on every car we scrap.</p></div><a class="btn whitebtn" href="./services/scrap-my-car.html"><span>Scrap my car</span>{ARR}</a></div></section>'
def linksec(h,groups,cls=''):
    return f'<section class="{cls} links"><div class="wrap"><h2>{h}</h2>'+''.join(f'<h3>{t}</h3>{chips(i)}' for t,i in groups if i)+'</div></section>'
allsv=lambda skip=():[(v[0],v[1]) for k,v in SVN.items() if k not in skip]
boroughs=lambda skip='':[('areas/'+k,v['n']) for k,v in BORO.items() if k!=skip]
def finder(ph,body):
    return f'<div class="finder"><label for="find">{ic("pin")}<span class="vh">{ph}</span><input id="find" type="search" autocomplete="off" placeholder="{ph}"></label><p class="fnote" role="status"></p>{body}</div>'
def group(h,s,items,cls=''): return f'<div class="boro {cls}"><h3>{A(s,h) if s else h}</h3>{chips(items)}</div>'
def chipsq(it): return '<ul class="chips">'+''.join(f'<li data-q="{e(q.lower())}">{A(s,n)}</li>' for s,n,q in it)+'</ul>'
def areahub():
    o=''.join(f'<div class="boro{" wide" if k=="surrounding-towns" else ""}"><h3>{A("areas/"+k,v["n"])}</h3>{chipsq([(a["k"],a["n"],a["n"]+" "+" ".join(a["oc"])+" "+v["n"]) for a in AR.values() if a["b"]==k])}</div>' for k,v in BORO.items())
    m=f'<div class="boro wide"><h3>{A("motorways","Motorways and main roads")}</h3>{chipsq([(m["k"],m["n"],m["n"]+" "+m["t"]) for m in MW.values()])}</div>'
    p=f'<div class="boro wide"><h3>{A("postcodes","Postcodes")}</h3>{chipsq([(p["k"],c+" "+p["n"],c+" "+p["n"]+" "+" ".join(o for o in OC if re.fullmatch(c+r"[0-9]+",o))) for c,p in PC.items()])}</div>'
    return finder('Type a town, postcode or motorway',f'<div class="boros">{o}{m}{p}</div>')+f'<p class="allp">Want to see every page on the site? {A("sitemap","Open the sitemap")}</p>'
def sitemap():
    nm=lambda s:FULL.get(s) or 'Home'
    q=[('How is this website organised?','There are three main sections: services, guides, and areas we cover, which includes the motorways and postcodes. Every town page sits under its borough, and every page links back up to the section it belongs to.'),('How do I find my town?','Type its name in the search box on this page, or open Areas We Cover. If it is not listed, call and ask, because we also do long distance recovery.'),('Is there a sitemap for search engines?','Yes. The XML version is at /sitemap.xml and lists every page with the date it was last updated.')]
    it=lambda l:chipsq([(s,n,n) for s,n in l])
    top=[('','Home'),('services','All services'),('guides','All guides'),('areas-we-cover','Areas we cover'),('motorways','Motorways'),('postcodes','Postcodes'),('contact','Contact'),('safiullah','Safiullah, author'),('privacy','Privacy')]
    b=f'<div class="boro wide"><h3>Main pages</h3>{it(top)}</div><div class="boro wide"><h3>{A("services","Services")}</h3>{it([(v[0],v[1]) for v in SVN.values()])}</div>'
    b+=f'<div class="boro wide"><h3>{A("guides","Guides and tools")}</h3>{chipsq([(g["s"],g["n"],g["n"]+" "+g["h"]) for g in GD.values()])}</div>'
    b+=''.join(f'<div class="boro{" wide" if k=="surrounding-towns" else ""}"><h3>{A("areas/"+k,v["n"])}</h3>{chipsq([(a["k"],a["n"],a["n"]+" "+" ".join(a["oc"])+" "+v["n"]) for a in AR.values() if a["b"]==k])}</div>' for k,v in BORO.items())
    b+=f'<div class="boro wide"><h3>{A("motorways","Motorways and main roads")}</h3>{it([(m["k"],m["n"]+" recovery") for m in MW.values()])}</div><div class="boro wide"><h3>{A("postcodes","Postcodes")}</h3>{it([(p["k"],c+" postcodes, "+p["n"]) for c,p in PC.items()])}</div>'
    n=len(PAGES)+1
    page('sitemap',f'Sitemap: Every Page | {N}',f'All {n} pages on the {N} website: services, guides, towns, motorways and postcodes. Search or browse the full list.',
      phead('sitemap','Sitemap',f'Every page on this website, in one list. Search it or scroll through.',*IMG['on-flatbed'])+f'<section><div class="wrap"><div class="head"><h2>All {n} pages</h2><p class="lede">Start typing to narrow it down.</p></div>{finder("Search every page",f"""<div class="boros">{b}</div>""")}</div></section>'+faqs(q,'About this sitemap')+end("Can't find it?","Call and ask. It's quicker than searching."),q)
OSM='<p class="src">Road, station and height data © <a href="https://www.openstreetmap.org/copyright" rel="noopener">OpenStreetMap contributors</a>, December 2026. Always follow the signs on the road.</p>'
def jn(x):
    m,j=x.split(' J');return f'{m} junction {j}'
def jl(x):
    m,j=x.split(' J');return f'<a href="./{href(MK[m])}">{m}</a> junction {j}' if m in MK else jn(x)
AND=lambda l:', '.join(l[:-1])+' and '+l[-1] if len(l)>1 else ''.join(l)
def area(a,idx):
    n,oc=a['n'],a['oc'];B=BORO[a['b']];far=a['b']=='surrounding-towns';the='the city centre' if n=='Manchester City Centre' else n
    v=idx%4
    low=AND([f'{r} ({h})' for r,h in a['low'][:4]])
    q=list(a['q']);qt=' '.join(x[0].lower() for x in q)
    if a['low'] and 'bridge' not in qt and 'low' not in qt.split(): q.append((f'Are there low bridges or height limits near {the}?',f'Yes. Signed limits nearby include {low}. If you drive a van, or your vehicle is tall once loaded, tell us its height when you call. Always go by the sign on the road.'))
    if a['roads']: q.append(([f'What should I tell you if I break down in {the}?',f"How do I describe where I've stopped in {the}?",f'What details help you find me in {the}?',f'I need recovery in {the}. What will you ask?'][v],[f"Your road and the nearest landmark or side street. On a main road such as the {a['roads'][0]}, add which way you're facing. Then the make and model, what's happened and where it needs to go.",f"Start with the road. If it's a long one, like the {a['roads'][0]}, give us a shop, pub or junction and your direction of travel. A WhatsApp map pin is even better.",f"The street, the direction you were heading and anything you can see. On the {a['roads'][0]}, the last junction you passed is enough. After that we need the vehicle, the fault and the destination.",f"Where you are, what you're driving, what's gone wrong and where you'd like it taken. If you're on the {a['roads'][0]}, tell us which side of the road the vehicle is on."][v]))
    q.append(([f'Do you scrap cars in {the}?',f'Can you collect a scrap car from {the} for free?',f'How do I scrap my car in {the}?',f'Will you take away a car that has failed its MOT in {the}?'][v],[f"Yes, and collection is free on every car we scrap. It doesn't need to start or have an MOT. Fill in the scrap form or call {PH}.",f"Yes. If we're scrapping it, we collect it free. Tell us whether the wheels turn, whether you have the keys and what's parked in front of it.",f"Send us the registration, the postcode and the car's condition using the scrap form. We agree a time and collect it free. You then tell DVLA it's gone.",f"Yes. If the repair isn't worth doing, we can scrap it and collection is free. Don't drive it if the MOT listed a dangerous fault."][v]))
    if 'postcode' not in qt: q.append((f'Which postcode is {the}?' if v%2 else f'What postcode should I give for {the}?',f"{n if n!='Manchester City Centre' else 'The city centre'} is {'mainly ' if len(oc)>1 else ''}{AND(oc)}. "+("If you have the full postcode, use it, because one district can cover several neighbourhoods." if v%2 else "The first half plus a street name is enough to get started, and a map pin is better still.")))
    if 'junction' not in qt and 'motorway' not in qt and a['j']: q.insert(3,(f'Which motorway junction is closest to {the}?',f"{AND([jn(x) for x in a['j']])}, measured in a straight line from the centre. If your car isn't right, stop locally rather than joining the motorway."))
    g=[('Postcode',AND([f'<a href="./{href(PC[re.match("[A-Z]+",o)[0]]["k"])}">{o}</a>' if re.match('[A-Z]+',o)[0] in PC else o for o in oc])),('Council area',a['ad'])]
    if a['j']: g.append(('Nearest motorway',' and '.join(jl(x) for x in a['j'])))
    if a['roads']: g.append(('Main roads',', '.join(e(r) for r in a['roads'])))
    if a['low']: g.append(('Signed height limits',', '.join(f'{e(r)} {e(h)}' for r,h in a['low'][:4])))
    if a['st']: g.append(('Rail stations',', '.join(e(s) for s in a['st'])))
    g.append(('Open','24 hours a day, 365 days a year'))
    P1=oc[0];T=f'Car Recovery {n} {P1} | 24/7 Breakdown Help'
    if len(T)>62: T=f'Car Recovery {n} {P1} | 24/7'
    D1=f"24/7 vehicle recovery in {the}, {'/'.join(oc[:2])}: breakdowns, accidents, jump starts, tyres and free scrap car collection."+(f" Near {a['j'][0]}." if a['j'] else '')+f' Call {PH}.'
    if len(D1)>165: D1=D1.replace('breakdowns, accidents, jump starts, tyres','breakdowns, jump starts')
    lede=[f"Broken down, bumped or stuck in {the}? We recover cars, vans and motorbikes here day and night.",f"Day and night recovery for {the}. Call, tell us the road you're on and where the vehicle needs to go.",f"If your car has let you down in {the}, we'll come and get it, at any hour, and take it where you need it.",f"Breakdowns, accidents and planned vehicle moves in {the}, 24 hours a day. One call gets it started."][v]
    im=IMGS[idx%5][0]
    PLACE[a['k']]={"@type":"Place","name":n,"geo":{"@type":"GeoCoordinates","latitude":round(a['p'][0],4),"longitude":round(a['p'][1],4)},"containedInPlace":{"@type":"AdministrativeArea","name":a['ad']}}
    h1=f'Vehicle recovery in {n}' if n!='Manchester City Centre' else 'Vehicle recovery in Manchester city centre'
    near=[AR[x] for x in a['nb']]
    body=hero(a['k'],h1,lede,im)+f'''<section><div class="wrap local"><div><h2>{["Breaking down in","Recovery around","What to know in","Local help in"][v]} {the}</h2><p class="lede">{a["i"]}</p><h3>{["Roads and access","Getting to you","Where to stop, and where not to","Local roads"][v]}</h3><p>{a["l"]}</p></div><aside class="glance"><h2>{n} at a glance</h2><dl>{"".join(f"<div><dt>{x}</dt><dd>{y}</dd></div>" for x,y in g)}</dl>{OSM}</aside></div></section>'''
    def card(s,t):
        k,nm,ico=SVN[s];return f'<a class="card" href="./{href(k)}">{art(ico)}<h3>{nm}</h3><p>{t}</p><span>How it works {ARR}</span></a>'
    done=[s for s,_ in a['s']]
    body+=f'<section class="stone"><div class="wrap"><div class="head"><h2>{["Jobs we do in","How we can help in","Recovery services in","What we do in"][v]} {the}</h2></div><div class="cards">{"".join(card(s,t) for s,t in a["s"])}</div><h3 class="also">Also available here</h3>{chips(allsv(done))}</div></section>'
    body+=scrapband(the)+faqs(q,f'{n}: your questions',f"Need someone now? Call {PH}.")
    body+=linksec(f'Near {the}',[('Closest places we cover',[(x['k'],x['n']) for x in near]),('Motorways',[(MK[m],m) for m in dict.fromkeys(x.split(' ')[0] for x in a['j']) if m in MK]),('Wider area',[('areas/'+a['b'],('All of ' if not far else '')+B['n'])]+[(PC[c]['k'],f'{c} postcodes') for c in dict.fromkeys(re.match('[A-Z]+',o)[0] for o in oc) if c in PC])])
    body+=end(f'Stuck in {the}?',"Call and tell us the road you're on, or send a map pin on WhatsApp.")
    page(a['k'],T,D1,body,q,f'Vehicle recovery in {n}')
def silo():
    # services hub + pages
    sq=[("Which service do I need?","If the vehicle can't or shouldn't be driven, ask for recovery. If it only needs a battery, wheel or fuel, say so and we may get you going where you are."),("Can you do more than one thing in one visit?","Often. If a jump start doesn't hold, the car can be recovered instead of booking a second visit. Tell us what you'd like to happen if the first fix doesn't work."),("Are all of these available at night?",f"We're open 24 hours a day. Planned jobs, such as scrap collections and auction pick-ups, depend on when someone can hand over the keys. Call {PH}."),("Do you do everything in every area?","Yes, across Greater Manchester. For surrounding towns, call with the postcode so we can confirm the job."),("Is there anything you don't do?","We don't repair engines or carry out MOTs. We take the vehicle to a garage that does.")]
    desc={'breakdown-recovery':"Won't start, overheating or unsafe to drive.",'accident-recovery':'Damaged vehicles collected after a collision.','vehicle-transport':'Non-runners, classics and garage moves.','scrap-my-car':'Free collection on every car we scrap.','jump-starts':'Flat battery at home, work or roadside.','tyre-changes':'Punctures, blowouts and missing spares.','fuel-delivery':'Petrol or diesel when you run dry.','winch-outs':'Mud, snow, ditches and soft verges.','motorway-assistance':'What to do, in order, and who to call.','dealer-auction-collections':'Bought a vehicle? We collect and deliver.','long-distance-recovery':'Across the country, at one end or both.','van-commercial-recovery':'Work vehicles, loaded or empty.','motorbike-recovery':'Bikes and scooters, upright and strapped.'}
    page('services',f'Vehicle Recovery Services Manchester | {N}',f'Every recovery service we offer across Greater Manchester: breakdowns, accidents, tyres, batteries, fuel, winching, transport and free scrap car collection.',
      hero('services','Every service, one number',f"If it's got wheels and it's in the wrong place, we can probably help. Pick a service for the details, or just call.",'on-flatbed')+cards('Choose a service','Each page explains what to do first, what we need to know and how the job works.',[(v[2],v[1],desc[k],'Read more',v[0]) for k,v in SVN.items()])+scrapband()+faqs(sq)+linksec('Find us locally',[('Boroughs and towns',boroughs()),('By motorway',[(m['k'],m['n']) for m in MW.values()])],'stone')+end('Tell us what you need.',"You don't have to know what it's called. Describe the problem and we'll work it out."),sq)
    for s,d in SV.items():
        k=d['slug'];b=''
        if s=='scrap-my-car':
            i=IMG['on-flatbed'];b=f'''<section class="hero sub">{pic("on-flatbed","A car being carried on the back of a recovery truck","100vw",1600,1067,True)}<div class="wrap form"><div><nav class="crumb" aria-label="Breadcrumb"><a href="./index.html">Home</a> / <a href="./services.html">All Services</a> / Scrap My Car</nav><h1>Scrap your car. <span class="hl">We collect it free.</span></h1><p class="lede">{d["l"]}</p><div class="acts">{callb("big")}<a class="btn ghost" href="{WAQ("Hi, I'd like to scrap my car. The registration is: ")}">{ic("wa")}<span>WhatsApp us</span></a></div>{BY()}</div>{scrapform()}</div></section>'''
        else: b=hero(k,d['h'],d['l'],d['im'])
        for n,(ty,h,p,it) in enumerate(d['sec']):
            c='stone' if n%2 else ''
            b+=rows(h,p,it,c,len(it) in(2,4)) if ty=='r' else steps(h,p,it,'dark') if ty=='s' else sheet(h,p,it,'dark')
            if n==1 and s!='scrap-my-car': b+=scrapband()
        used=[a for a in AR.values() if any(x==s for x,_ in a['s'])]
        b+=faqs(d['q'],f'{d["n"]}: your questions')+linksec(f'{d["n"]} near you',[('Boroughs',boroughs()),('Places with local advice on this',[(a['k'],a['n']) for a in used][:24]),('Related services',allsv((s,))[:8])]+([('Motorway guides',[(m['k'],m['n']) for m in MW.values()])] if s=='motorway-assistance' else []),'stone')
        b+=end('Ready when you are.' if s=='scrap-my-car' else f'Need this now?',"Send the form or call. Free collection on every car we scrap." if s=='scrap-my-car' else "Call and tell us where you are and what's happened.")
        t=d['t']+f' | {N}';page(k,t if len(t)<=65 else d['t']+' | AH Recovery',d['d'],b,d['q'],d['n'])
    # boroughs
    for i,(k,v) in enumerate(BORO.items()):
        a=[x for x in AR.values() if x['b']==k];s='areas/'+k;far=k=='surrounding-towns';n=v['n']
        q=v['q']+[(f'Which parts of {n} do you cover?' if not far else 'Which surrounding towns do you cover?',(f'All of the borough, including ' if not far else '')+AND([x['n'] for x in a])+'.'+(' Each has its own page with local roads and advice.' if i%2 else ' Follow the links on this page for local details.')),
          ([f'Is recovery in {n} available at night?',f'Can I call about recovery in {n} at 3am?'][i%2],[f'Yes. We answer 24 hours a day, every day of the year, on {PH}.',f'Yes. The line is open day and night, including bank holidays. Call {PH} and wait somewhere safe and lit.'][i%2]),
          (f'Do you scrap cars in {n}?' if not far else 'Do you scrap cars outside Greater Manchester?','Yes, with free collection on every car we scrap. Use the scrap form and include the postcode.' if not far else 'Yes, in the surrounding towns on this page. Collection is free on every car we scrap. Include the postcode so we can confirm.')]
        tb='<div class="tw"><table class="tab h4c"><thead><tr><th scope="col">Place</th><th scope="col">Postcode</th><th scope="col">Nearest motorway</th><th scope="col">Main road</th></tr></thead><tbody>'+''.join(f'<tr><th scope="row">{A(x["k"],x["n"])}</th><td>{", ".join(x["oc"])}</td><td>{x["j"][0] if x["j"] else "None close by"}</td><td>{e(x["roads"][0]) if x["roads"] else "See the page"}</td></tr>' for x in a)+'</tbody></table></div>'
        PLACE[s]={"@type":"AdministrativeArea","name":n} if not far else [{"@type":"City","name":x['n']} for x in a]
        ms=list(dict.fromkeys(j.split(' ')[0] for x in a for j in x['j']))
        b=hero(s,f'Vehicle recovery in {n}' if not far else 'Recovery in Liverpool, Cheshire and Lancashire',v['l'],IMGS[(i+1)%5][0])+rows(f'Getting around {n}' if not far else 'Beyond Greater Manchester',v['i'],v['p'],'',len(v['p'])==4)+f'<section class="stone"><div class="wrap"><div class="head"><h2>{"Places we cover in "+n if not far else "Towns and cities we cover"}</h2><p class="lede">Choose yours for local roads, height limits and answers to common questions.</p></div>{tb}</div></section>'+scrapband(n if not far else '')+faqs(q,f'Recovery in {n}: questions' if not far else 'Questions from further out')+linksec('Keep exploring',[('Services',allsv()),('Motorways',[(MK[m],m) for m in ms if m in MK]),('Other areas',boroughs(k))],'stone')+end(f'Need help in {n}?' if not far else 'Outside Manchester?','One call, any hour.' if i%2 else 'Call with your road or postcode.')
        T=f'Vehicle Recovery {n} | Breakdown & Accident 24/7' if not far else 'Car Recovery Liverpool, Cheshire & Lancashire | 24/7'
        page(s,T,(f'24/7 vehicle recovery across {n}: {", ".join(x["n"] for x in a[1 if k=="manchester" else 0:][:3])} and more. Breakdowns, accidents and free scrap car collection. Call {PH}.' if not far else f'24/7 recovery in Liverpool, Warrington, Preston, Macclesfield and more, plus long distance moves to and from Manchester. Call {PH}.'),b,q,f'Vehicle recovery in {n}')
    for i,a in enumerate(AR.values()): area(a,i)
    # motorways
    mq=[("What should I do first if I break down on a motorway?","Leave at the next exit if you can. If not, get as far left as possible, put your hazards on, get out through the left-hand doors and wait behind the barrier. Then call National Highways on 0300 123 5000."),("When should I call 999?","If you've stopped in a live lane, can't get out safely, or anyone is hurt. Stay belted in with your hazards on if leaving isn't safe."),("How do I find my location on a motorway?","Read the nearest blue marker sign or small marker post. They show the motorway, direction and distance. A map pin works too."),("Which motorways do you cover?",AND([m['n'] for m in MW.values()])+", plus the roads that feed them."),("Can I fix the car myself on the hard shoulder?","No. Don't change a wheel, lift the bonnet or put out a warning triangle on a motorway.")]
    page('motorways',f'Motorway Recovery Manchester: M60, M62, M61, M6, M56',f'Junction guides and breakdown advice for the M60, M62, M61, M602, M66, M67, M56, M6 and more. Recovery 24/7 on {PH}.',
      hero('motorways','Motorway recovery around Manchester','Find your motorway for its junctions, its awkward spots and the best places to leave. Get safe first, then call.','truck-dusk')+f'<section><div class="wrap"><div class="head"><h2>Pick your road</h2></div><div class="cards">'+''.join(f'<a class="card" href="./{href(m["k"])}">{art("motorway")}<h3>{m["n"]}</h3><p>{m["l"].split(". ")[0]}.</p><span>{m["n"]} junction guide {ARR}</span></a>' for m in MW.values())+'</div></div></section>'+steps(SV['motorway-assistance']['sec'][0][1],'The order matters more than the speed.',SV['motorway-assistance']['sec'][0][3],'dark')+faqs(mq)+linksec('More help',[('Services',allsv()[:8]),('Areas',boroughs())],'stone')+end('Safe behind the barrier?','Then call us with the motorway, direction and nearest marker sign.'),mq,'Motorway recovery')
    for i,m in enumerate(MW.values()):
        mo=m['n'] not in('A580','A57(M)');a=[x for x in AR.values() if any(j.split(' ')[0]==m['n'] for j in x['j'])]
        if not mo: a=[AR[x] for x in (['Swinton','Worsley','Tyldesley','Leigh','Golborne','St Helens','Liverpool'] if m['n']=='A580' else ['Hulme','Ardwick','Manchester City Centre','Moss Side'])]
        lab=lambda x:(f'Junction {x}' if mo and x[0].isdigit() else {'M6':'M6','M60':'Start'}.get(x,x))
        tb='<div class="tw"><table class="tab"><thead><tr><th scope="col">'+('Junction' if mo else 'Where')+'</th><th scope="col">For</th></tr></thead><tbody>'+''.join(f'<tr><th scope="row">{lab(x)}</th><td>{e(y)}</td></tr>' for x,y in m['j'])+'</tbody></table></div>'
        q=m['q']+[([f'What do you need to know for a recovery on the {m["n"]}?',f'What should I say when I call from the {m["n"]}?'][i%2],[f'The direction, the last junction you passed or the marker sign, where you\'re standing, and what the vehicle is. Tell us if National Highways or the police are already there.',f'Say "{m["n"]}", your direction and the nearest junction first. Then the vehicle, how many people are with you, and whether you\'re safely off the carriageway.'][i%2])]
        s=m['k'];PLACE[s]={"@type":"Place","name":m['t']}
        b=hero(s,f'Recovery on the {m["n"]}',m['l'],IMGS[i%5][0] if i%2 else 'truck-dusk')+rows(f'Know the {m["n"]}',m['i'],m['p'])+f'<section class="stone"><div class="wrap narrow"><div class="head"><h2>{m["n"]} {"junctions" if mo else "from end to end"}</h2><p class="lede">{"Use this to work out where you are, or which exit to take." if mo else "The main points along the road."}</p></div>{tb}</div></section>'+steps('Before you call us','Your safety comes before the car.',[('Get off the road','Take the next exit if the car will make it. Otherwise move as far left as you can and put your hazards on.'),('Get out on the left','Wait well away from the traffic, behind a barrier if there is one.'),('Report it','Call National Highways on 0300 123 5000. If you\'re in a live lane or in danger, call 999.' if m['n'][0]=='M' or m['n']=='A627(M)' else 'If the vehicle is blocking a lane or anyone is in danger, call 999.')],'dark')+faqs(q,f'{m["n"]} breakdown questions')+loc('stone')+linksec(f'Around the {m["n"]}',[('Places close to it',[(x['k'],x['n']) for x in a][:20]),('Other roads',[(x['k'],x['n']) for x in MW.values() if x is not m]),('Useful services',allsv(('scrap-my-car','dealer-auction-collections'))[:7])])+end(f'Stopped on the {m["n"]}?','Get safe, report it, then ring us.')
        page(s,f'{m["n"]} Breakdown Recovery 24/7 | Junction Guide',f'Broken down on the {m["t"].split(",")[0]}? What to do, {"every junction we cover" if mo else "where to get off"} and 24/7 recovery. Call {PH}.',b,q,f'Recovery on the {m["n"]}')
    # postcodes
    pq=[("Do I need the full postcode when I call?","No. The first half and a street name will do. Outside towns, a map pin is more accurate than either."),("Why do postcodes and councils not match?","Postcodes were drawn up to sort mail, not to follow council borders. M46 is Atherton, in Wigan borough, and WA14 is Altrincham, in Trafford."),("What if I'm on a motorway?","Don't use a postcode. Read the blue marker sign, or send a map pin."),("Which postcode areas do you cover?",AND(list(PC))+", covering Greater Manchester and the towns around it."),("My postcode isn't listed. Will you still come?",f"Quite possibly. We do long distance recovery too, so call {PH} and ask.")]
    page('postcodes',f'Vehicle Recovery by Postcode: M, OL, SK, BL, WN, WA, L',f'Find vehicle recovery by postcode across Greater Manchester, Warrington and Liverpool. {len(OC)} postcode districts listed with local pages. Call {PH}.',
      hero('postcodes','Find recovery by postcode',"Know your postcode but not much else? Start here and we'll point you to the right local page.",'bonnet')+f'<section><div class="wrap"><div class="head"><h2>Seven postcode areas</h2><p class="lede">Pick the letters at the start of your postcode.</p></div><div class="cards">'+''.join(f'<a class="card" href="./{href(p["k"])}">{art("pin")}<h3>{c}: {p["n"]}</h3><p>{p["l"].split(". ")[0].rstrip(".")}.</p><span>{c} districts {ARR}</span></a>' for c,p in PC.items())+'</div></div></section>'+loc('stone')+faqs(pq)+linksec('Or search another way',[('By area',boroughs()),('By motorway',[(m['k'],m['n']) for m in MW.values()])],'stone')+end('Got a postcode?','Read it out and tell us what has happened.'),pq)
    for i,(c,p) in enumerate(PC.items()):
        d=[o for o in OC if re.fullmatch(c+r'\d+',o)];d.sort(key=lambda o:int(o[len(c):]))
        def row(o):
            ls=[A(x['k'],x['n']) for x in AR.values() if o in x['oc']]
            return f'<tr><th scope="row">{o}</th><td>{e(DI[o])}</td><td>{e(", ".join(OC[o]["admin_district"])).replace("St.","St")}</td><td>{", ".join(ls or [A("areas/"+k,v["n"]) for k,v in BORO.items() if v["n"] in OC[o]["admin_district"]] or [A("areas/surrounding-towns","Surrounding towns")])}</td></tr>'
        tb='<div class="tw"><table class="tab h3c"><thead><tr><th scope="col">District</th><th scope="col">Covers</th><th scope="col">Council area</th><th scope="col">Local page</th></tr></thead><tbody>'+''.join(map(row,d))+'</tbody></table></div>'
        a=[x for x in AR.values() if any(o in d for o in x['oc'])]
        q=p['q']+[(f'How many {c} postcode districts do you cover?',f'This page lists {len(d)}, from {d[0]} to {d[-1]}. Call with your postcode if you want to check.')]
        s=p['k'];PLACE[s]={"@type":"Place","name":p['t']};b1=list(dict.fromkeys(x['b'] for x in a))
        page(s,f'{c} Postcode Vehicle Recovery | {p["n"]} {d[0]} to {d[-1]}',f'24/7 vehicle recovery in every {c} postcode, {d[0]} to {d[-1]}. See which places and councils each district covers. Call {PH}.',
          hero(s,f'Recovery in {c} postcodes',p['l'],IMGS[(i+2)%5][0])+f'<section><div class="wrap"><div class="head"><h2>Every {c} district</h2><p class="lede">{p["i"]}</p></div>{tb}<p class="src">Council areas from <a href="https://postcodes.io" rel="noopener">postcodes.io</a>, which uses Office for National Statistics and Ordnance Survey data. Contains OS data © Crown copyright and database right 2026.</p></div></section>'+scrapband()+faqs(q,f'{c} postcode questions')+loc('stone')+linksec('Related pages',[('Areas',[('areas/'+x,BORO[x]['n']) for x in b1]),('Other postcode areas',[(y['k'],x) for x,y in PC.items() if x!=c]),('Services',allsv()[:8])])+end(f'In {"an" if c[0] in "MSL" else "an" if c[0]=="O" else "a"} {c} postcode?','Call with the first half and your street name.'),q,f'Vehicle recovery in {c} postcodes')
    # author
    aq=[("Who writes the content on this website?",f"{AUTH}, for {N}. Each page shows when it was last updated."),("Where do the local facts come from?","Roads, stations and signed height limits come from OpenStreetMap. Postcode and council information comes from postcodes.io. Safety and legal advice follows the Highway Code, National Highways and GOV.UK."),("What if something on the site is wrong?",f"Tell us on {PH} by phone or WhatsApp, with the page name, and we'll correct it.")]
    page('safiullah',f'Safiullah | Author at {N}',f'{AUTH} writes the recovery guides and local pages for {N}. How the information is checked and how to report a mistake.',
      phead('safiullah',AUTH,f'Author of the guides and local pages on this website, for {N}.','ah-truck','The AH Breakdown Recovery truck',1120,1076)+rows('How these pages are written',"When you've broken down, wrong information costs time. This is how it's kept useful.",[('Local first','Every suburb, town and motorway page is written separately, with its own roads, access problems and questions.'),('Checked against public sources','Road and height data comes from OpenStreetMap, and postcodes from postcodes.io. Signs on the road always come first.'),('Official safety advice','Breakdown and accident steps follow the Highway Code, National Highways and GOV.UK.'),('No made-up claims',"You won't find invented reviews, star ratings or arrival times. If we can't promise it, it isn't here.")],'',True)+linksec('Start reading',[('Services',allsv()),('Areas',boroughs()),('Motorways',[(m['k'],m['n']) for m in MW.values()])],'stone')+faqs(aq)+end('Rather talk?','Call or message, day or night.'),aq)
