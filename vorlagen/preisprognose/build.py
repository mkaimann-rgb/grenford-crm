"""Baut das Handout "Preisprognose" (10 Seiten A4) aus einer daten.json.
Aufruf: python3 build.py <ordner-mit-daten.json>   danach: node pdf.js <ordner>"""
import html,json,os,sys
from datetime import date,timedelta
from statistics import mean,median
HIER=os.path.dirname(os.path.abspath(__file__))
if len(sys.argv)!=2: sys.exit(__doc__)
ZIEL=os.path.abspath(sys.argv[1])
def esc(x):
    if isinstance(x,str): return html.escape(x,quote=True)
    if isinstance(x,list): return [esc(i) for i in x]
    if isinstance(x,dict): return {k:esc(v) for k,v in x.items()}
    return x
with open(os.path.join(ZIEL,"daten.json"),encoding="utf-8") as fh: C=esc(json.load(fh))
def d(x): t,m,j=x.split(".");return date(int(j),int(m),int(t))
J=C["jahr"];HA=C["haus"];REF=C["referenz"];TX=C["texte"];NAME=HA["name"];ORT=HA["ort"]
TAR=[(t["zeitraum"],d(t["von"]),d(t["bis"]),t.get("referenz"),t["preis"],t["min_naechte"]) for t in C["tarife"]]
days=[date(J,1,1)+timedelta(i) for i in range((date(J+1,1,1)-date(J,1,1)).days)]
def tarif(x):
    r=[t for t in TAR if t[1]<=x<=t[2]]
    if len(r)!=1: sys.exit(f"Tarife: {x:%d.%m.%Y} ist {len(r)}-mal belegt, erwartet genau einmal.")
    return r[0]
AF=[tarif(x)[4] for x in days];BH=[tarif(x)[3] for x in days]
if REF.get("tarife"):  # eigene Zeiträume des Referenztarifs: Monatswerte daraus, Preisliste zeigt den Schnitt je Zeitraum
    RT=[(d(t["von"]),d(t["bis"]),t["preis"]) for t in REF["tarife"]]
    def refpreis(x):
        r=[p for a,b,p in RT if a<=x<=b]
        if len(r)!=1: sys.exit(f"Referenztarif: {x:%d.%m.%Y} ist {len(r)}-mal belegt, erwartet genau einmal.")
        return r[0]
    BH=[refpreis(x) for x in days]
    TAR=[(n,a,b,mean(refpreis(a+timedelta(i)) for i in range((b-a).days+1)),p,m) for n,a,b,_,p,m in TAR]
def mon(v): return [mean(p for x,p in zip(days,v) if x.month==m) for m in range(1,13)]
afm,bhm=mon(AF),mon(BH)
DM=[sum(x.month==m for x in days) for m in range(1,13)]
MN="Januar Februar März April Mai Juni Juli August September Oktober November Dezember".split()
H={v["name"]:(v["ort"],v["qm"],v["monate"],v["reinigung"],v["woche"]) for v in C["vergleich"]}
for k,v in H.items():
    if len(v[2])!=12: sys.exit(f"Vergleichshaus {k}: 12 Monatswerte nötig.")
Z=[v[2] for v in H.values() if v[0]==ORT]
if len(Z)<3: sys.exit(f"Mindestens drei Vergleichshäuser in {ORT} nötig, sonst trägt der Median nicht.")
zmed,zlo,zhi=([f(h[i] for h in Z) for i in range(12)] for f in (median,min,max))
NI=C["belegte_naechte"]
if len(NI)!=12 or any(n>m for n,m in zip(NI,DM)): sys.exit("belegte_naechte: 12 Werte, höchstens Monatslänge.")
yr=lambda v:sum(a*b for a,b in zip(v,DM))/len(days)
rev=[a*n for a,n in zip(afm,NI)]
OBEN=50*(int(max(zhi+afm+zmed)/50)+1)
BL,BR,INK,MU,GR="#1f69a6","#b8743a","#0f1729","#5b6b7f","#e3e8ee"
MS="Jan Feb Mär Apr Mai Jun Jul Aug Sep Okt Nov Dez".split()
def e(x,n=0): 
    s=f"{x:,.{n}f}".replace(",","X").replace(".",",").replace("X",".");return s.replace("-","−")
def eu(x,n=0): return e(x,n)+" €"
def pc(x): return ("+" if x>0 else "")+e(x,1)+" %"
def T_(x,y,s,a="start",sz=10,c=MU,w=400): return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{a}" font-size="{sz}" fill="{c}" font-weight="{w}">{s}</text>'
def svg(w,h,b): return f'<svg viewBox="0 0 {w} {h}" width="100%" style="display:block">{b}</svg>'
def key(items):
    return '<div class="key">'+''.join(f'<span><i style="background:{c};height:{h}px;opacity:{o}"></i>{t}</span>' for c,h,o,t in items)+'</div>'
# --- line chart
def linechart(series,band=None,W=700,H=230,ymax=None,step=50,lab=None):
    ymax=ymax or OBEN
    L,R,Tp,B=38,12,12,24; X=lambda i:L+(W-L-R)*(i+.5)/12; Y=lambda v:H-B-(H-B-Tp)*v/ymax
    b=''
    for v in range(0,ymax+1,step): b+=f'<line x1="{L}" x2="{W-R}" y1="{Y(v):.1f}" y2="{Y(v):.1f}" stroke="{GR}"/>'+T_(L-6,Y(v)+3.5,f"{v} €","end",9.5)
    for i,m in enumerate(MS): b+=T_(X(i),H-7,m,"middle")
    if band:
        lo,hi=band; b+='<polygon fill="#94a3b8" opacity=".25" points="'+' '.join(f"{X(i):.1f},{Y(v):.1f}" for i,v in enumerate(hi))+' '+' '.join(f"{X(i):.1f},{Y(lo[i]):.1f}" for i in range(11,-1,-1))+'"/>'
    for v,c,dots in series:
        b+=f'<polyline fill="none" stroke="{c}" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round" points="'+' '.join(f"{X(i):.1f},{Y(p):.1f}" for i,p in enumerate(v))+'"/>'
        if dots: b+=''.join(f'<circle cx="{X(i):.1f}" cy="{Y(p):.1f}" r="4" fill="{c}" stroke="#fff" stroke-width="1.6"/>' for i,p in enumerate(v))
    for (i,v,dy,t) in lab or []: b+=T_(X(i),Y(v)+dy,t,"middle",10.5,INK,600)
    return svg(W,H,b)
def hbars(rows,W=700,mx=2200,L=170,rh=25):
    b='';y=4;mx=max(mx,max(r[1] for r in rows)*1.05)
    for n,v,c in rows:
        w=(W-L-80)*v/mx
        b+=T_(L-10,y+13,n,"end",10.5,INK,600 if c==BL else 400)+f'<path d="M{L},{y+2}h{w-4:.1f}q4,0 4,4v7q0,4 -4,4h-{w-4:.1f}z" fill="{c}"/>'+T_(L+w+7,y+13.5,eu(v),"start",10.5,INK,600)
        y+=rh
    return svg(W,y+2,b)
def cols(vals,nights,W=700,H=265,ymax=6000):
    st=next(s for s in (500,1000,2000,2500,5000,10000,20000) if s*4>=max(vals));ymax=st*(int(max(vals)/st)+1)
    L,R,Tp,B=48,8,18,38;Y=lambda v:H-B-(H-B-Tp)*v/ymax;b=''
    for v in range(0,ymax+1,st): b+=f'<line x1="{L}" x2="{W-R}" y1="{Y(v):.1f}" y2="{Y(v):.1f}" stroke="{GR}"/>'+T_(L-6,Y(v)+3.5,eu(v),"end",9.5)
    s=(W-L-R)/12
    for i,v in enumerate(vals):
        x=L+s*i+s/2-12;h=H-B-Y(v)
        r=min(4,h/2)
        b+=f'<path d="M{x:.1f},{H-B}v-{h-r:.1f}q0,-{r} {r},-{r}h{24-2*r}q{r},0 {r},{r}v{h-r:.1f}z" fill="{BL}"/>'+T_(x+12,Y(v)-5,e(v),"middle",9.5,INK,600)+T_(x+12,H-22,MS[i],"middle")+T_(x+12,H-8,f"{nights[i]} N.","middle",9)
    return svg(W,H,b)
FARB=[("#e6eff7",INK),("#b9d3e8",INK),("#7fadd2",INK),("#1f69a6","#fff"),("#0f2f4d","#fff")]
_g=[0]+[b["bis_unter"] for b in C["preisstufen"]]
if len(_g)!=6: sys.exit("preisstufen: genau fünf Stufen nötig.")
BINS=[(_g[i],_g[i+1],*FARB[i],b["name"],b["zeitraeume"]) for i,b in enumerate(C["preisstufen"])]
if max(AF)>=_g[-1]: sys.exit("preisstufen: letzte Grenze liegt unter dem höchsten Tarif.")
def bn(p): return next(b for b in BINS if b[0]<=p<b[1])
def calendar():
    W=700;L=34;cw=(W-L)/31;rh=24;b=''
    for i in range(31): b+=T_(L+cw*i+cw/2,9,str(i+1),"middle",8.5)
    for m in range(12):
        y=14+m*rh;b+=T_(0,y+13.5,MS[m],"start",10,INK,600)
        for x,p in zip(days,AF):
            if x.month==m+1:
                q=bn(p);cx=L+cw*(x.day-1)
                b+=f'<rect x="{cx+.8:.1f}" y="{y}" width="{cw-1.6:.1f}" height="{rh-2}" rx="2.5" fill="{q[2]}"/>'+T_(cx+cw/2,y+14.5,str(p),"middle",8.6,q[3],600 if x.weekday()in(4,5) else 400)
    return svg(W,14+12*rh,b)
def steps():
    W,H_=700,235;L,R,Tp,B=38,8,24,20;top=max(AF)*1.03;N=len(days);X=lambda i:L+(W-L-R)*i/N;Y=lambda v:H_-B-(H_-B-Tp)*v/top;b=''
    for v in range(0,int(top)+1,100): b+=f'<line x1="{L}" x2="{W-R}" y1="{Y(v):.1f}" y2="{Y(v):.1f}" stroke="{GR}"/>'+T_(L-6,Y(v)+3.5,f"{v} €","end",9.5)
    p=''.join(f"L{X(i):.1f},{Y(v):.1f}L{X(i+1):.1f},{Y(v):.1f}" for i,v in enumerate(AF))
    b+=f'<path d="M{X(0)},{Y(0)}{p}L{X(N)},{Y(0)}z" fill="{BL}" opacity=".12"/><path d="M{p[1:]}" fill="none" stroke="{BL}" stroke-width="2" stroke-linejoin="round"/>'
    a=0
    for i in range(12): b+=T_(X(a+DM[i]/2),H_-5,MS[i],"middle");a+=DM[i]
    for m in C["markierungen"]:
        if m.get("nur_tabelle"): continue
        i=(d(m["tag"])-days[0]).days;an=m.get("anker") or ("start" if i<20 else "end" if i>N-20 else "middle")
        b+=T_(X(i),Y(AF[i])-7,f'{m["name"]} {AF[i]} €',an,10,INK,600)
    return svg(W,H_,b)
def heat():
    rows=[(NAME,ORT,afm),(REF["name"],REF["ort"],bhm)]+[(k,v[0],v[2]) for k,v in H.items()]
    ramp=["#f1f6fa","#d9e7f2","#b9d3e8","#8fb8d9","#4f8dc0","#1f69a6","#0f3f68"]
    al=[x for r in rows for x in r[2]];lo=min(al);sp=(max(al)-lo)/7 or 1
    def c(v): k=min(6,int((v-lo)/sp));return ramp[k],("#fff" if k>=5 else INK)
    o='<table class="t heat"><thead><tr><th>€ je Nacht</th>'+''.join(f"<th>{m}</th>" for m in MS)+'<th>Jahr</th></tr></thead><tbody>'
    for j,(n,ort,v) in enumerate(rows):
        o+=f'<tr class="{"me" if j==0 else ""}"><td>{n}<small>{ort}</small></td>'+''.join(f'<td style="background:{c(x)[0]};color:{c(x)[1]}">{e(x)}</td>' for x in v)+f'<td class="y">{e(yr(v))}</td></tr>'
    return o+'</tbody></table>'
def tab(head,rows,cls="",me=()):
    return f'<table class="t {cls}"><thead><tr>'+''.join(f"<th>{x}</th>" for x in head)+'</tr></thead><tbody>'+''.join(f'<tr class="{"me" if i in me else ""}">'+''.join(f"<td>{x}</td>" for x in r)+'</tr>' for i,r in enumerate(rows))+'</tbody></table>'
def foto(k): 
    f=HA["fotos"].get(k)
    return f'style="background-image:url({f})"' if f else 'data-leer="Foto fehlt"'
def karte(t,cls="c"): return f'<div class="{cls}"><h4>{t["titel"]}</h4><p>{t["text"]}</p></div>'
diff=[(a/z-1)*100 for a,z in zip(afm,zmed)]
tot=sum(rev);nn=sum(NI);RE=HA["reinigung"];aus=lambda n:e(n/len(days)*100,1)+" %"
top=afm.index(max(afm));tief=afm.index(min(afm));dj=(yr(afm)/yr(zmed)-1)*100
pages=[]
def page(t,k,b,src=""):
    n=len(pages)+1
    pages.append(f'<section class="p"><header><img src="{LOGO}"><span>Preisprognose {J} · {NAME}</span></header><main><div class="k">{k}</div><h1>{t}</h1>{b}</main><footer><span>{src}</span><b>{n} / 10</b></footer></section>')
rel=os.path.relpath(HIER,ZIEL);LOGO=f"{rel}/staynamic-logo.jpg"
hl=f'<img class="caf" src="{HA["logo"]}">' if HA.get("logo") else ""
pages.append(f'''<section class="p cover"><div class="ctop"><img src="{LOGO}"></div><div class="cimg" {foto("cover")}></div>{hl}
<div class="cb"><div class="k">Marktanalyse und Preisprognose</div><h1>Preisprognose {J}</h1><h2>{NAME}<br>{ORT}, {HA["region"]}</h2>
<p>Marktvergleich, Tarifkalender und Umsatzplanung für private Ferienhausvermieter</p>
<div class="cm"><div><small>Erstellt für</small>{C["erstellt_fuer"]}</div><div><small>Erstellt von</small>STAYNAMIC by Grenford</div><div><small>Stand</small>{C["stand"]}</div></div></div></section>''')
page("Auf einen Blick","Zusammenfassung",f'''<p class="lead">{TX["zusammenfassung"]}</p>
<div class="kp"><div><b>{eu(yr(afm))}</b>durchschnittlicher Preis je Nacht über das Kalenderjahr</div><div><b>{eu(max(afm))}</b>durchschnittlicher Preis im {MN[top]}, dem stärksten Monat</div><div><b>{min(AF)}–{max(AF)} €</b>niedrigster und höchster Preis je Nacht</div><div><b>rund {e(round(tot,-2))} €</b>Übernachtungsumsatz im Basisszenario mit {nn} Nächten</div></div>
<h3>Ihr Preis und der Markt in {ORT}</h3><p class="sub">Durchschnittspreis je Nacht und Monat {J}, ohne Endreinigung</p>
{key([(BL,3,1,NAME+" (Vorschlag)"),(BR,3,1,f"Median {ORT}, {len(Z)} Häuser")])}
{linechart([(zmed,BR,0),(afm,BL,1)],lab=[(top,max(afm[top],zmed[top]),-12,f"{MN[top]} {eu(afm[top])}"),(tief,min(afm[tief],zmed[tief]),18,f"{MN[tief]} {eu(afm[tief])}")],H=255)}
<div class="g3">{"".join(karte(t) for t in TX["kernpunkte"])}</div>
<div class="g3 im"><div {foto("galerie1")}></div><div {foto("galerie2")}></div><div {foto("galerie3")}></div></div>''',f"Preise brutto je Nacht für das ganze Haus. Endreinigung {RE} € je Aufenthalt zusätzlich.")
z=lambda n,o,q,r,v:[n,o,str(q),eu(r),eu(v),e(v/q,2)+" €"]
hr=[z(NAME,ORT,HA["qm"],RE,afm[6]),z(REF["name"]+"¹",REF["ort"],REF["qm"],REF["reinigung"],bhm[6])]+[z(k,v[0],v[1],v[3],v[2][6]) for k,v in H.items()]
page("Ihr Haus und die Vergleichsobjekte","Ausgangslage",f'''<div class="g2 a"><div><p>Ein Preis ist nur so gut wie der Vergleich dahinter. Deshalb stehen Ihrem Haus {len(H)} ganze Ferienhäuser gegenüber. {TX.get("referenz_haeuser") or "Als Referenz dient "+REF["name"]+"."}</p>
<h3>Was für Ihren Preis spricht</h3><ul>{"".join(f"<li>{x}</li>" for x in HA["staerken"])}</ul></div><div class="ph" {foto("innen")}></div></div>
<h3>Die Häuser im Vergleich</h3>{tab(["Haus","Ort","m²","Reinigung","Juli, je Nacht","Juli, je m²"],hr,"n3",(0,))}{karte(TX["einordnung_haeuser"],"c wide")}''',f"¹ {REF['hinweis']} Übrige Häuser: veröffentlichte Preislisten, Stichtag {C['stichtag']}.")
page(f"So entwickelt sich der Markt {J}",f"Marktniveau {ORT}",f'''<p class="lead">{TX["markt"]}</p>
{key([(BL,3,1,NAME+" (Vorschlag)"),(BR,3,1,f"Median {ORT}"),("#94a3b8",10,.4,f"Spanne der Häuser in {ORT}")])}{linechart([(zmed,BR,0),(afm,BL,1)],(zlo,zhi),H=275)}
{tab(["Monat","Ihr Haus",f"Median {ORT}","Abstand","Spanne"],[[MN[i],eu(afm[i]),eu(zmed[i]),pc(diff[i]),f"{e(zlo[i])}–{e(zhi[i])} €"] for i in range(12)]+[[f"<b>Jahr {J}</b>",f"<b>{eu(yr(afm))}</b>",f"<b>{eu(yr(zmed))}</b>",f"<b>{pc(dj)}</b>",f"<b>{e(yr(zlo))}–{e(yr(zhi))} €</b>"]],"num")}
<div class="g2"><div class="c"><h4>So lesen Sie den Median</h4><p>Der Median ist der mittlere Wert: Die eine Hälfte der Häuser ist teurer, die andere günstiger. Ein einzelnes sehr teures oder günstiges Haus verzerrt ihn kaum.</p></div>{karte(TX["abstand"])}</div>''',"Monatswerte nach Kalendertagen gewichtet.")
zu=C.get("zusatz");zusatz=f'<h3>{zu["titel"]}</h3><p>{zu["text"]}</p>{tab(zu["kopf"],zu["zeilen"],"pl")}' if zu else ""
page("Haus für Haus durch das Jahr","Einzelvergleich",f'''<p class="lead">{TX["einzelvergleich"]}</p>
<p class="sub">Durchschnittlicher Angebotspreis je Nacht und Monat {J} in Euro. Je dunkler das Feld, desto höher der Preis.</p>{heat()}
<div class="g2" style="margin-top:5mm">{"".join(karte(t) for t in TX["lagen"])}</div>{zusatz}''',f"Veröffentlichte Preislisten, Stichtag {C['stichtag']}. {zu.get('fussnote','') if zu else ''}")
def stufe(b):
    v=[p for p in AF if b[0]<=p<b[1]]
    return [b[4],(f"{min(v)}–{max(v)} €" if min(v)<max(v) else f"{v[0]} €") if v else "–",len(v),b[5]]
page(f"Ihr Preiskalender {J}","Saisonzeiten",f'''<p class="lead">Fünf Preisstufen strukturieren das Jahr. Feiertage und Ferien sind einzeln bepreist, damit gefragte Nächte nicht zum Normaltarif weggehen.</p>
<p class="sub">Preis je Nacht in Euro. Nächte auf Samstag und Sonntag fett.</p><div class="key">{"".join(f'<span><i style="background:{b[2]};height:10px"></i>{b[4]}</span>' for b in BINS)}</div>{calendar()}
<h3>Verlauf über das Jahr</h3>{steps()}{tab(["Preisstufe","Preis je Nacht","Nächte","Typische Zeiträume"],[stufe(b) for b in BINS],"st")}''',f"{len(days)} Nächte im Kalenderjahr {J}.")
f=lambda x:x.strftime("%d.%m.")+("" if x.year==J else str(x.year))
page("Die Preisliste im Detail",f"Tarife {J}",f'''<p>Bruttopreise je Nacht für das ganze Haus mit bis zu {HA["gaeste"]} Gästen. Je Aufenthalt kommen {RE} € Endreinigung hinzu. {TX.get("referenz_preisliste") or "Zum Vergleich steht daneben der Tarif von "+REF["name"]+"."}</p>
{tab(["Zeitraum","Erste Nacht","Letzte Nacht","Ihr Haus",REF.get("spalte","Referenz"),"Mindestnächte"],[[t[0],f(t[1]),f(t[2]),f"<b>{eu(t[4])}</b>",eu(t[3]),t[5]] for t in TAR],"pr")}
<div class="g2">{karte(TX["herleitung"])}<div class="c"><h4>Mindestaufenthalt</h4><p>Die Angaben sind Richtwerte. Bleibt zwischen zwei Buchungen eine Lücke, lohnt es sich, dort auch kürzere Aufenthalte freizugeben.</p></div></div>''')
W=C["vergleichswoche"];a=d(W["von"]);nw=(d(W["bis"])-a).days;eig=sum(tarif(a+timedelta(i))[4] for i in range(nw))+RE
hb=sorted([(k,v[4]*nw+v[3],"#94a3b8") for k,v in H.items() if v[0]==ORT]+[(NAME,eig,BL)],key=lambda r:r[1])
hs=sorted([(p["angebot"],p["gesamt"],"#94a3b8") for p in C["portale"]]+[(NAME+", direkt",eig,BL)],key=lambda r:r[1])
sai=[(m["name"],AF[(d(m["tag"])-days[0]).days]) for m in C["markierungen"]][:4]
page("Was Ihre Gäste am Ende zahlen","Gesamtpreis",f'''<p class="lead">Gäste vergleichen den Gesamtpreis. Bei kurzen Aufenthalten bestimmt die Endreinigung einen großen Teil davon.</p>
<h3>Vergleichswoche, inklusive Reinigung</h3><p class="sub">{W["von"]} bis {W["bis"]}, {nw} Nächte. Häuser in {ORT} laut Preisliste.</p>{hbars(hb)}
<p class="sub" style="margin-top:3mm">Angezeigter Preis auf den Portalen für dieselbe Woche, Abruf am {W["abruf"]}. Mittlerer Preis: {eu(median(p["gesamt"] for p in C["portale"]))}</p>{hbars(hs)}
<p style="margin-top:3mm">{TX["gesamtpreis"]}</p><h3>Effektiver Preis je Nacht nach Aufenthaltsdauer</h3><p class="sub">Übernachtung plus {RE} € Reinigung, geteilt durch die Zahl der Nächte</p>
{tab(["Zeitraum","Preis je Nacht","3 Nächte","4 Nächte","5 Nächte","7 Nächte","Gesamt, 7 Nächte"],[[s,eu(p)]+[eu(p+RE/n) for n in (3,4,5,7)]+[eu(p*7+RE)] for s,p in sai],"num")}''',"Portale weisen Steuern und Gebühren unterschiedlich aus. Die Stichprobe zeigt eine Woche, keinen Jahresverlauf.")
c9=[["Vorsichtig","−20 %",e(nn*.8),aus(nn*.8),eu(tot*.8)],["Basis","",str(nn),aus(nn),eu(tot)],["Stark","+20 %",e(nn*1.2),aus(nn*1.2),eu(tot*1.2)]]
pv=[[eu(p),eu(p*.88),eu(p*.85),eu(p/.88),eu(p/.85)] for p in (min(AF),sorted(AF)[len(AF)//2],max(AF))]
page(f"Was {J} möglich ist","Umsatzprognose",f'''<p class="lead">Bei {nn} belegten Nächten ergeben sich rund {e(round(tot,-2))} € Übernachtungsumsatz. {e(sum(rev[5:9])/tot*100)} % davon entstehen von Juni bis September.</p>
<p class="sub">Übernachtungsumsatz je Monat in Euro, darunter die angenommenen belegten Nächte. Basisszenario.</p>{cols(rev,NI)}
{tab(["Szenario","Nächte","Belegt","Auslastung","Übernachtungsumsatz"],c9,"num",(1,))}
<div class="c wide"><h4>Annahmen</h4><p>{TX["belegung"]} Der Umsatz ist brutto und enthält weder Reinigung noch Provisionen, Betriebskosten oder Steuern.</p></div>
<h3>Was Portale vom Preis nehmen</h3><p>Buchungsportale berechnen in der Regel 12 bis 15 % vom Übernachtungspreis. Die Tabelle zeigt, was vom Direktpreis übrig bliebe und welcher Portalpreis nötig wäre, damit Sie gleich viel erhalten.</p>
{tab(["Direktpreis","Bleibt bei 12 %","Bleibt bei 15 %","Nötig bei 12 %","Nötig bei 15 %"],pv,"num")}
<p style="margin-top:3mm">Ein Aufschlag von 15 % gleicht 15 % Provision nicht ganz aus, denn das Portal rechnet vom höheren Preis. Nötig sind rund 17,6 %. Käme die Hälfte des Basisumsatzes über Portale mit 15 % und ohne Aufschlag, kostete das etwa {eu(tot*.075)} im Jahr.</p>''',"Zahlen gerundet.")
page("Empfehlungen und nächste Schritte","Fazit",f'''<p class="lead">{TX["fazit"]}</p><ol class="r">{"".join(f"<li><b>{t['titel']}</b> {t['text']}</li>" for t in TX["empfehlungen"])}</ol>
<div class="fr"><h3>Ihre Preisfreigabe</h3><p>Die endgültigen Preise legen Sie fest. Staynamic hinterlegt sie anschließend im Buchungssystem.</p>
<div class="ck"><span>☐ Preisliste wie vorgeschlagen übernehmen</span><span>☐ Preisliste mit Änderungen übernehmen</span></div><div class="ln"><span>Änderungen</span></div><div class="ln two"><span>Datum</span><span>Unterschrift</span></div></div>
<h3>Methodik und Quellen</h3><p class="s">Die Vergleichspreise stammen aus veröffentlichten Preislisten mit Stichtag {C["stichtag"]}, ohne Reinigung. {TX["quellen"]}</p>
<p class="s">Alle Vergleichswerte sind Angebotspreise. Sie zeigen, was Vermieter verlangen, nicht, was Gäste tatsächlich gezahlt haben. Die Prognose ist eine Planungshilfe und keine Umsatzgarantie. Steuerliche Fragen klären Sie bitte mit Ihrer Steuerberatung.</p>
<div class="band" {foto("band")}></div><div class="ct"><b>STAYNAMIC by Grenford</b><span>www.staynamic.com</span><span>hello@staynamic.com</span></div>''',"STAYNAMIC by Grenford")
assert len(pages)==10
ff=''.join(f"@font-face{{font-family:P;font-weight:{w};src:url({rel}/f/poppins-{s}-{w}-normal.woff2);unicode-range:{u}}}" for w in(400,500,600,700) for s,u in(("latin","U+0000-00FF,U+2013-2014,U+2018-201E,U+20AC,U+2212"),("latin-ext","U+0100-02AF")))
with open(os.path.join(HIER,"stil.css"),encoding="utf-8") as fh: css=ff+fh.read()
with open(os.path.join(ZIEL,"handout.html"),"w",encoding="utf-8") as fh: fh.write(f'<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><title>Preisprognose {J} – {NAME}</title><style>{css}</style></head><body>{"".join(pages)}</body></html>')
print("handout.html geschrieben")
