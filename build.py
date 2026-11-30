#!/usr/bin/env python3
"""Keith Stern Roofing — RGWebD design preview generator. Writes the static site to ./docs"""
import json, os, shutil, html, re, math
from PIL import Image
from data import *
ROOT=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(ROOT,'docs')
BASE=os.environ.get('BASE','https://rgwebd.github.io/keithsternroofing/')
REPO='/keithsternroofing/'
E=lambda s: html.escape(str(s),quote=True)
DESC_SITE=('Keith Stern Roofing is a licensed Florida roofing contractor (CCC1325623) at 656 Blanding Blvd in Orange Park, FL, '
 'doing re-roofs, roof repairs, storm calls, chimneys, gutters, flashing, ventilation, skylights and flat roofs across Clay County.')
SZ={}
def isz(n):
    if n not in SZ: SZ[n]=Image.open(f'{ROOT}/img/{n}.webp').size
    return SZ[n]
def img(k,cls='',lazy=True,alt=None,extra=''):
    n,a=PH[k]; w,h=isz(n)
    la=' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"'
    c=f' class="{cls}"' if cls else ''
    return f'<img src="img/{n}.webp" alt="{E(alt if alt is not None else a)}" width="{w}" height="{h}"{la}{c}{extra}>'
def chip(t,href=None):
    return f'<a class="src" href="{href}" target="_blank" rel="noopener">{E(t)}</a>' if href else f'<span class="src">{E(t)}</span>'
I={
 'phone':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg>',
 'pin':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 10c0 6-8 12-8 12S4 16 4 10a8 8 0 0 1 16 0z"/><circle cx="12" cy="10" r="3"/></svg>',
 'arrow':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
 'mail':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg>',
 'roof':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M2 12 12 4l10 8"/><path d="M5 10v10h14V10"/></svg>',
 'hammer':'<svg viewBox="0 0 48 48" aria-hidden="true"><path d="M8 14h18l6 5-6 5H8z" fill="currentColor"/><rect x="18" y="22" width="6" height="22" rx="2" fill="currentColor" opacity=".75"/><path d="M26 14h6v10h-6" fill="currentColor" opacity=".55"/></svg>',
 'truck':'<svg viewBox="0 0 48 48" aria-hidden="true"><path d="M4 14h24v18H4z" fill="currentColor"/><path d="M28 20h8l6 7v5H28z" fill="currentColor" opacity=".7"/><circle cx="12" cy="35" r="4.5" fill="currentColor"/><circle cx="35" cy="35" r="4.5" fill="currentColor"/><circle cx="12" cy="35" r="1.8" fill="#fff"/><circle cx="35" cy="35" r="1.8" fill="#fff"/></svg>',
 'boot':'<svg viewBox="0 0 48 48" aria-hidden="true"><path d="M6 30 24 12l18 18" fill="none" stroke="currentColor" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"/><circle cx="24" cy="34" r="7" fill="currentColor"/><path d="M20 34l3 3 6-6" fill="none" stroke="#fff" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg>',
 'magnet':'<svg viewBox="0 0 48 48" aria-hidden="true"><path d="M10 8h9v16a5 5 0 0 0 10 0V8h9v16a14 14 0 0 1-28 0z" fill="currentColor"/><path d="M10 8h9v6h-9zM29 8h9v6h-9z" fill="#fff" opacity=".85"/></svg>',
 'vent':'<svg viewBox="0 0 48 48" aria-hidden="true"><path d="M4 30 24 12l20 18" fill="none" stroke="currentColor" stroke-width="5" stroke-linejoin="round"/><path d="M18 18h12v-6H18z" fill="currentColor"/><path d="M14 40c4-3 8 3 12 0s8 3 12 0" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" opacity=".6"/></svg>',
 'sky':'<svg viewBox="0 0 48 48" aria-hidden="true"><path d="M4 34 24 14l20 20" fill="none" stroke="currentColor" stroke-width="5" stroke-linejoin="round"/><rect x="17" y="22" width="14" height="9" rx="2" fill="currentColor" transform="rotate(-0 24 26)"/><path d="M24 2v6M14 6l3 4M34 6l-3 4" stroke="currentColor" stroke-width="3" stroke-linecap="round"/></svg>',
 'flat':'<svg viewBox="0 0 48 48" aria-hidden="true"><rect x="4" y="16" width="40" height="5" rx="1" fill="currentColor"/><rect x="4" y="23" width="40" height="4" rx="1" fill="currentColor" opacity=".7"/><rect x="4" y="29" width="40" height="4" rx="1" fill="currentColor" opacity=".45"/><path d="M8 38h32" stroke="currentColor" stroke-width="3" stroke-dasharray="4 4"/></svg>',
 'solar':'<svg viewBox="0 0 48 48" aria-hidden="true"><path d="M4 36 24 16l20 20" fill="none" stroke="currentColor" stroke-width="5" stroke-linejoin="round"/><path d="M15 30l9-9 9 9-9 9z" fill="currentColor" opacity=".8"/><circle cx="38" cy="9" r="5" fill="currentColor"/></svg>',
}
SVC_ICON={'vent':'vent','skylights':'sky','flat':'flat','solar':'solar'}
PAGES=[('index.html','Home'),('services.html','Roofing'),('process.html','Process'),('about.html','About'),('reviews.html','Reviews'),('gallery.html','Gallery'),('faq.html','FAQ'),('contact.html','Contact')]

def stars(r=RATING,cls=''):
    pct=r/5*100
    row='★★★★★'
    return f'<span class="stars {cls}" role="img" aria-label="{r} out of 5 stars"><span class="s-bg" aria-hidden="true">{row}</span><span class="s-fg" aria-hidden="true" style="width:{pct:.1f}%">{row}</span></span>'
def status(): return '<span class="status" data-status><i></i><b>Checking office hours…</b></span>'
def btn_call(cls='',label=None): return f'<a class="btn call {cls}" href="tel:{TEL}">{I["phone"]}<span>{label or "Call "+PHONE}</span></a>'
def btn_est(cls='',label='Start a roof check'): return f'<a class="btn est {cls}" href="contact.html#roofcheck">{I["roof"]}<span>{label}</span></a>'
def kick(t): return f'<p class="kick"><span>{t}</span></p>'
def chalk(): return '<div class="chalk" aria-hidden="true"><i></i></div>'
def sec_h(k,t,lead='',cls=''):
    return f'<header class="sh {cls}">{kick(k)}<h2>{t}</h2>{f"<p class=lede>{lead}</p>" if lead else ""}{chalk()}</header>'

# gable frame: stepped roofline from their logo
def gable_pts(steps=9):
    # percent polygon: peak at (50,0), eaves at (0,40)/(100,40), stepped shingle edge along both rakes
    P=[(0,100),(0,40)]
    for i in range(1,steps+1):
        t=i/steps; x=50*t; y=40-40*t
        P.append((x, y+1.6 if i<steps else y)); P.append((x, y))
    R=[(100-x,y) for x,y in reversed(P[2:])]
    P+=R[1:]+[(100,40),(100,100)]
    return 'polygon('+','.join(f'{x:.2f}% {y:.2f}%' for x,y in P)+')'
GABLE=gable_pts()
def roofcap():
    return '''<svg class="rcap" viewBox="0 0 1000 700" preserveAspectRatio="none" aria-hidden="true"><path d="M-18 292 500 -14 1018 292" /><path class="l2" d="M30 300 500 24 970 300"/></svg>'''
def gframe(keys,label,cls='',eager=True,carousel=False):
    slides=''
    for i,k in enumerate(keys):
        slides+=f'<figure class="gs{" on" if i==0 else ""}" data-cap="{E(PH[k][1])}">{img(k,lazy=not(eager and i==0))}</figure>'
    rows=''.join(f'<i style="--r:{r}"></i>' for r in range(8))
    ctr=(f'<div class="gf-ctl"><button class="gf-prev" type="button" aria-label="Previous photo">‹</button><span class="gf-n" aria-live="polite">1 / {len(keys)}</span><button class="gf-next" type="button" aria-label="Next photo">›</button></div>' if carousel and len(keys)>1 else '')
    return f'''<div class="gframe {cls}"{' role="region" aria-roledescription="carousel" aria-label="Job site photos"' if carousel else ''} data-gf>
<div class="gf-clip" style="clip-path:{GABLE}">{slides}<div class="wipe" aria-hidden="true">{rows}</div></div>{roofcap()}
<p class="gf-tag"><span>{E(label)}</span></p>{ctr}<p class="gf-cap">{E(PH[keys[0]][1])}</p></div>'''

def head(page,title,desc,ld=None,extra=''):
    url=BASE+('' if page=='index.html' else page)
    ogimg=BASE+'img/og.jpg'
    lds=''.join(f'<script type="application/ld+json">{json.dumps(x,ensure_ascii=False)}</script>' for x in (ld or []))
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title><meta name="description" content="{E(desc)}"><link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{ogimg}"><meta property="og:site_name" content="{NAME}">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{E(title)}"><meta name="twitter:description" content="{E(desc)}"><meta name="twitter:image" content="{ogimg}">
<meta name="theme-color" content="#0c2147"><link rel="icon" href="brand/favicon.ico" sizes="any"><link rel="icon" type="image/png" sizes="32x32" href="brand/favicon-32.png"><link rel="apple-touch-icon" href="brand/favicon-180.png">
<link rel="preload" href="fonts/zilla-slab-700.woff2" as="font" type="font/woff2" crossorigin><link rel="stylesheet" href="site.css">{extra}{lds}</head>'''

def nav(page):
    links=''.join(f'<a href="{p}"{" aria-current=page" if p==page else ""}>{n}</a>' for p,n in PAGES)
    return f'''<a class="skip" href="#main">Skip to content</a><div class="meter" aria-hidden="true"><i></i></div>
<header class="nav" id="top"><div class="nav-in"><a class="brand" href="index.html" aria-label="{NAME} home"><img src="brand/logo-white-nolic.svg" alt="{NAME}" width="150" height="74"></a>
<nav class="links" aria-label="Main">{links}</nav><div class="nav-cta">{btn_call('sm')}</div>
<button class="burger" type="button" aria-expanded="false" aria-controls="mnav" aria-label="Open menu"><i></i><i></i><i></i></button></div>
<div class="mnav" id="mnav" hidden><nav aria-label="Mobile">{links}</nav><div class="ctas">{btn_call()}{btn_est("ghost")}</div><p class="mnote">{status()}</p></div></header>'''

def hours_rows():
    out=''
    for d,o,c in HOURS:
        t=f'{int(o[:2])} AM – {int(c[:2])-12} PM' if o else 'Closed'
        out+=f'<li data-day="{d}"><span>{d}</span><b>{t}</b></li>'
    return out
def social_links():
    return ' '.join(f'<a class="soc" href="{u}" target="_blank" rel="noopener">{n}</a>' for n,u in SOCIAL)
def footer(page):
    links=''.join(f'<a href="{p}">{n}</a>' for p,n in PAGES)
    return f'''<footer class="foot"><div class="shingle-edge" aria-hidden="true"></div><div class="wrap foot-in">
<div class="f-brand"><img src="brand/logo-white.svg" alt="{NAME}, license {LIC}" width="220" height="127" loading="lazy">
<p>Residential roofing out of the blue building at {E(STREET)}, Orange Park. Florida Certified Roofing Contractor {LIC}. {chip("Verify on DBPR",DBPR_URL)}</p></div>
<div><h3>Visit the office</h3><p><a href="{DIRS}" target="_blank" rel="noopener">{E(ADDR)}</a><br><a href="tel:{TEL}">{PHONE}</a><br>Fax {FAX}<br><a href="mailto:{EMAIL}">{EMAIL}</a></p></div>
<div><h3>Office hours</h3><ul class="hrs">{hours_rows()}</ul><p class="small">{status()}</p></div>
<div><h3>Pages</h3><nav class="f-links" aria-label="Footer">{links}</nav><h3 class="f-soc-h">Find them on</h3><p class="f-soc">{social_links()}</p></div></div>
<div class="wrap foot-b"><p>© 2026 {NAME} · {LEGAL} · Serving {", ".join(AREAS[:-1])} and {AREAS[-1]}</p><p class="egg-hint">Dropped a nail? Press <kbd>M</kbd>.</p></div></footer>
<div class="mbar" aria-label="Quick contact"><a href="tel:{TEL}" class="mb-call">{I["phone"]}<span>Call the office</span></a><a href="contact.html#roofcheck" class="mb-est">{I["roof"]}<span>Roof check</span></a></div>
<aside class="demo" aria-label="Design preview notice"><a href="https://github.com/RGWebD" target="_blank" rel="noopener">Design preview by <b>RGWebD</b></a><button type="button" aria-label="Dismiss preview notice">×</button></aside>
<script src="site.js" defer></script></body></html>'''

def phero(page,tag,title,lead,photo=None,crumb=None):
    crumbs=f'<nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a><span aria-hidden="true">›</span><span aria-current="page">{crumb or tag}</span></nav>'
    vis=gframe([photo],tag,'ph') if photo else f'<div class="signart">{yardsign(small=True)}</div>'
    return f'''<section class="phero"><div class="grain" aria-hidden="true"></div><div class="wrap phero-in"><div class="ph-copy">{crumbs}{kick(tag)}<h1>{title}</h1><p class="lede">{lead}</p><div class="ctas">{btn_call()}{btn_est("ghost")}</div></div>{vis}</div></section>'''

def yardsign(small=False,phone=True):
    return f'''<div class="ysign{" sm" if small else ""}" aria-hidden="true"><div class="ys-board"><img src="brand/logo-white.svg" alt="" width="300" height="173" loading="lazy">{f"<b>{PHONE}</b>" if phone else ""}</div><i class="stake l"></i><i class="stake r"></i><div class="grass"></div></div>'''
def cta_band(title,sub,k='Seen in yards all over Clay County'):
    return f'''<section class="cta-band"><div class="grain" aria-hidden="true"></div><div class="wrap cta-in"><div class="cta-copy">{kick(k)}<h2>{title}</h2><p class="lede">{sub}</p><div class="ctas">{btn_call("xl")}{btn_est("ghost xl")}</div><p class="cta-note">{status()} <span>{HOURS_TXT}</span></p></div>{yardsign()}</div></section>'''

def odo(val,label,src,href=None):
    cols=''
    for ch in val:
        if ch.isdigit(): cols+=f'<span class="dg" data-d="{ch}"><span class="reel">0123456789</span></span>'
        else: cols+=f'<span class="fx">{E(ch)}</span>'
    return f'<div class="tm-cell"><div class="odo" aria-hidden="true">{cols}</div><span class="sr">{E(val)}</span><p>{label}</p>{chip(src,href)}</div>'
def tape():
    return f'''<div class="tape" data-rv><div class="tape-ticks" aria-hidden="true"></div><div class="tape-in">
{odo("4.7","Google rating",f"{REVIEWS} Google reviews",GMAPS)}{odo("44","Google reviews","Google Business Profile",GMAPS)}
{odo("2002","State roofing license since","Florida DBPR",DBPR_URL)}{odo("1992","Florida corporation filed","Sunbiz · Stern Contracting Inc.",SUNBIZ_URL)}</div><span class="tape-hook" aria-hidden="true"></span></div>'''

def ticket(n,when,text,src='Google review',st=True):
    s=f'<span class="t-stars" role="img" aria-label="5 out of 5 stars">★★★★★</span>' if st else ''
    return f'''<figure class="ticket"><span class="nail" aria-hidden="true"></span><p class="t-h"><span>Job ticket</span>{s}</p><blockquote class="rq"><p>{E(text)}</p></blockquote><figcaption><b>{E(n)}</b><span>{E(src)}{(" · "+E(when)) if when else ""}</span></figcaption></figure>'''

# ---------- roof builder (signature) ----------
def builder(photos=True,bid='rb'):
    # geometry
    pk=(400,70); L=(40,262); Rr=(760,262)
    def along(a,b,t,off):
        x=a[0]+(b[0]-a[0])*t; y=a[1]+(b[1]-a[1])*t
        dx,dy=b[0]-a[0],b[1]-a[1]; ln=math.hypot(dx,dy); nx,ny=dy/ln,-dx/ln
        if nx>0 or (nx==0 and ny>0): nx,ny=-nx,-ny
        if ny>0: nx,ny=-nx,-ny
        return x+nx*off,y+ny*off
    def band(off,cls,w):
        a=along(L,pk,0,off); b=along(pk,Rr,0,off); c=along(pk,Rr,1,off)
        return f'<path class="{cls}" d="M{L[0]:.0f} {L[1]-off:.1f} L{pk[0]} {pk[1]-off*1.2:.1f} L{Rr[0]:.0f} {Rr[1]-off:.1f}" stroke-width="{w}"/>'
    ang=math.degrees(math.atan2(pk[1]-L[1],pk[0]-L[0]))
    tabs=''
    N=13
    for side in (0,1):
        for row in range(2):
            for i in range(N):
                t=(i+0.5+row*0.5)/(N+0.6)
                if side==0: x=L[0]+(pk[0]-L[0])*t; y=L[1]+(pk[1]-L[1])*t; a=ang
                else: x=Rr[0]+(pk[0]-Rr[0])*t; y=Rr[1]+(pk[1]-Rr[1])*t; a=-ang
                off=26-row*9
                y-=off
                d=(i*2+row)*45
                tabs+=f'<g transform="rotate({a if side==0 else 180+a:.1f} {x:.1f} {y:.1f})"><rect class="tab" x="{x-15:.1f}" y="{y-6:.1f}" width="30" height="12" rx="1.5" style="--d:{d}ms"/></g>'
    nails=''.join(f'<path class="nl" d="M{x} 404 l7 -2" style="--d:{i*60}ms"/>' for i,x in enumerate([130,175,240,520,600,655,700]))
    svg=f'''<svg class="rb-svg" viewBox="0 0 800 430" role="img" aria-labelledby="{bid}-t"><title id="{bid}-t">Illustrated roof cross-section that builds layer by layer for each step</title>
<defs><pattern id="{bid}-sh" width="18" height="10" patternUnits="userSpaceOnUse"><rect width="18" height="10" fill="#2a2e35"/><path d="M0 0v10M9 0v10" stroke="#16181c" stroke-width="1.4"/></pattern></defs>
<rect class="sky" x="0" y="0" width="800" height="430" rx="18"/>
<g class="sun"><circle cx="680" cy="70" r="34"/></g>
<rect class="ground" x="0" y="398" width="800" height="32"/>
<g class="ly ly-tarp" data-on="2" data-off="8"><path d="M20 400 h110 l-8 10 h-94z"/><path d="M680 400 h100 l-6 10 h-88z"/></g>
<g class="ly ly-truck" data-on="2" data-off="8"><rect x="610" y="352" width="70" height="38" rx="3" class="tbed"/><path d="M680 362 h22 l14 16 v12 h-36z" class="tcab"/><circle cx="628" cy="394" r="9" class="tw"/><circle cx="700" cy="394" r="9" class="tw"/><text x="645" y="377" class="ttxt">STERN</text></g>
<rect class="wall" x="90" y="262" width="620" height="136"/>
<g class="win"><rect x="160" y="300" width="70" height="56" rx="3"/><rect x="570" y="300" width="70" height="56" rx="3"/><rect x="365" y="306" width="70" height="92" rx="3" class="door"/></g>
<path class="rafters" d="M{L[0]} {L[1]} L{pk[0]} {pk[1]} L{Rr[0]} {Rr[1]} Z"/>
<path class="truss" d="M400 70 V262 M220 166 L300 262 M580 166 L500 262"/>
{band(0,'deck',14)}
<g class="ly ly-new" data-on="4" data-only="1">{band(0,'deck new',14)}</g>
<g class="ly ly-old" data-on="0" data-off="3">{band(14,'old',16)}<path class="old-gap" d="M250 154 l30 -17" /></g>
<g class="ly ly-under" data-on="5">{band(9,'under',6)}</g>
<g class="ly ly-drip" data-on="5"><path class="drip" d="M{L[0]-6} {L[1]+4} l26 -14"/><path class="drip" d="M{Rr[0]+6} {Rr[1]+4} l-26 -14"/></g>
<g class="ly ly-sh" data-on="6">{tabs}</g>
<g class="ly ly-ridge" data-on="7"><path class="ridge" d="M372 {pk[1]-20} L400 {pk[1]-36} L428 {pk[1]-20}"/><rect class="rvent" x="384" y="{pk[1]-34}" width="32" height="8" rx="2"/></g>
<g class="ly ly-measure" data-on="0" data-off="2"><path class="meas" d="M40 40 H760"/><path class="meas t" d="M40 30 v20 M760 30 v20"/><text x="400" y="30" class="mtxt">measure · draw · photograph</text></g>
<g class="ly ly-nails" data-on="3" data-off="8">{nails}</g>
<g class="ly ly-final" data-on="8"><circle cx="400" cy="200" r="34"/><path d="M384 200 l11 11 21 -22"/></g>
</svg>'''
    tabsb=''; panels=''
    for i,(t,sub,txt,ph,lay) in enumerate(STEPS):
        tabsb+=f'<button class="rb-tab" role="tab" type="button" id="{bid}-tab{i}" aria-controls="{bid}-p{i}" aria-selected="{"true" if i==0 else "false"}" tabindex="{0 if i==0 else -1}" data-i="{i}"><b>{i+1:02d}</b><span>{E(t)}</span></button>'
        pimg=(f'<figure class="rb-ph">{img(ph)}</figure>' if (photos and ph) else '')
        panels+=f'<div class="rb-p" role="tabpanel" id="{bid}-p{i}" aria-labelledby="{bid}-tab{i}"{"" if i==0 else " hidden"}>{pimg}<div><p class="rb-k">Step {i+1} of {len(STEPS)} · {E(sub)}</p><h3>{E(t)}</h3><p>{E(txt)}</p></div></div>'
    return f'''<div class="rb{" rb-ph-on" if photos else ""}" data-rb><div class="rb-stage">{svg}<div class="rb-ctl"><button type="button" class="rb-prev" aria-label="Previous step">‹</button><input type="range" class="rb-range" min="0" max="{len(STEPS)-1}" value="0" step="1" aria-label="Scrub through the roof steps"><button type="button" class="rb-next" aria-label="Next step">›</button></div></div>
<div class="rb-side"><div class="rb-tabs" role="tablist" aria-label="Roof steps">{tabsb}</div>{panels}<p class="rb-src">Steps from their own "What to expect" list on {chip("keithsternroofing.com",OLDSITE+"about-us")} · Illustration, not to scale</p></div></div>'''

# ---------- JSON-LD ----------
def biz_ld(reviews=False):
    d={"@context":"https://schema.org","@type":"RoofingContractor","@id":BASE+"#business","name":NAME,"legalName":LEGAL,"url":BASE,
     "image":[BASE+'img/'+PH[k][0]+'.webp' for k in ('office','roofer','gable')],"logo":BASE+"brand/logo-navy.png",
     "telephone":PHONE,"faxNumber":FAX,"email":EMAIL,
     "address":{"@type":"PostalAddress","streetAddress":STREET,"addressLocality":CITY,"addressRegion":REGION,"postalCode":ZIP,"addressCountry":"US"},
     "geo":{"@type":"GeoCoordinates","latitude":LAT,"longitude":LNG},"hasMap":GMAPS,
     "openingHoursSpecification":[{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday","Friday"],"opens":"08:00","closes":"17:00"}],
     "areaServed":[{"@type":"City","name":a.split(' (')[0]+', FL'} for a in AREAS],
     "aggregateRating":{"@type":"AggregateRating","ratingValue":RATING,"reviewCount":REVIEWS,"bestRating":5},
     "hasCredential":{"@type":"EducationalOccupationalCredential","credentialCategory":"license","name":f"Florida Certified Roofing Contractor {LIC}","recognizedBy":{"@type":"GovernmentOrganization","name":"Florida Department of Business and Professional Regulation"},"url":DBPR_URL},
     "sameAs":[GMAPS,OLDSITE]+[u for n,u in SOCIAL],
     "hasOfferCatalog":{"@type":"OfferCatalog","name":"Roofing services","itemListElement":[{"@type":"Offer","itemOffered":{"@type":"Service","name":s[1],"description":s[2]}} for s in SERVICES]}}
    if reviews:
        d["review"]=[{"@type":"Review","author":{"@type":"Person","name":n},"reviewRating":{"@type":"Rating","ratingValue":5,"bestRating":5},"reviewBody":t,"publisher":{"@type":"Organization","name":"Google"}} for n,w,t in REVIEWS_G]
    return d
def crumbs_ld(page,name):
    items=[{"@type":"ListItem","position":1,"name":"Home","item":BASE}]
    if page!='index.html': items.append({"@type":"ListItem","position":2,"name":name,"item":BASE+page})
    return {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":items}

# ---------- pages ----------
def page_home():
    p='index.html'
    t=f'{NAME} | Licensed Roofer in Orange Park, FL · {PHONE}'
    d=DESC_SITE
    svc_marq=' '.join(f'<span>{E(x[1])}</span><i aria-hidden="true">▲</i>' for x in SERVICES)
    why=[('hammer','Their own crew','Their site says the crew is dedicated employees, not subcontractors.','Their website'),
         ('truck','Own dump trucks, no dumpster','A full-size dump truck on the property instead of a container.','Their website · reviews'),
         ('boot','Keith walks the roof','"Keith inspects the roof himself, he doesn\'t send someone else to do the job."','Terry T., Google'),
         ('magnet','Tarped, swept, spotless','"Everything next to the house is tarped… the entire yard is swept for nails."','Philip M., Google')]
    whyh=''.join(f'<li class="nd" data-rv><span class="nd-i">{I[i]}</span><div><h3>{E(a)}</h3><p>{E(b)}</p>{chip(c)}</div></li>' for i,a,b,c in why)
    revs=''.join(ticket(REVIEWS_G[i][0],REVIEWS_G[i][1],REVIEWS_G[i][2]) for i in HOME_REVIEWS)
    teas=[('services.html','limb','Roofing services','Re-roofs, repairs, storm calls, chimneys, gutters, flashing, vents, skylights and flat roofs.'),
          ('about.html','dumptruck','About Keith & the crew','Licensed since 2002 by the state, out of the blue building on Blanding.'),
          ('reviews.html','gutters','What neighbors say','Google reviews and the notes customers sent to their website.'),
          ('contact.html','office','Visit or call the office','Hours, directions and a quick roof check you can send to the office.')]
    teah=''.join(f'<a class="tz" href="{h}" data-rv><figure>{img(k)}</figure><div><h3>{E(a)}</h3><p>{E(b)}</p><span class="tz-go">Open {I["arrow"]}</span></div></a>' for h,k,a,b in teas)
    body=f'''{head(p,t,d,[biz_ld(),crumbs_ld(p,"Home")])}<body class="home">
<div class="intro" hidden aria-hidden="true"><div class="in-rows">{''.join(f'<i style="--r:{r}"></i>' for r in range(7))}</div><img src="brand/logo-white.svg" alt="" width="360" height="207"><p>Drying in…</p></div>
{nav(p)}<main id="main">
<section class="hero"><div class="grain" aria-hidden="true"></div><div class="glow" aria-hidden="true"></div><div class="wrap hero-in">
<div class="h-copy"><p class="kick"><span>Orange Park · Clay County roofer</span></p>
<h1><span class="sr">{NAME}: licensed residential roofing in Orange Park, Florida. </span><span class="h1v" aria-hidden="true"><span class="w">Roofed</span> <span class="w">like</span> <span class="w">it's</span> <em class="w">our own.</em></span></h1>
<p class="lede">Re-roofs, repairs and storm calls from the blue building at 656 Blanding Blvd. As the office put it in a reply to a customer: <q>We have roofed 1000's of homes in Clay County as though they were our own!</q></p>
<div class="ctas">{btn_call("xl")}{btn_est("ghost xl")}</div>
<div class="itag"><span class="it-hole" aria-hidden="true"></span><div><p class="it-k">Inspection tag</p><p class="it-r"><b>{RATING}</b>{stars()}<a href="{GMAPS}" target="_blank" rel="noopener">{REVIEWS} Google reviews</a></p><p class="it-l">FL license <a href="{DBPR_URL}" target="_blank" rel="noopener">{LIC}</a> · Current, Active</p>{status()}</div></div></div>
{gframe(['roofer','gable','chimney'],'On the job · Clay County','hero-gf',carousel=True)}
</div></section>
<div class="marq" aria-label="Services"><div class="marq-t">{svc_marq} {svc_marq}</div></div>
<section class="sec why"><div class="wrap why-in"><div>{sec_h("Nailed down","Why neighbors call Keith back","Some customers on Google say Keith has done their roof twice. Here is what they keep pointing to.")}
<ul class="nds">{whyh}</ul></div><figure class="why-ph" data-rv>{img("drivetruck")}<figcaption>The dump truck parks in the driveway, so there's no dumpster left on your lawn.</figcaption></figure></div></section>
<section class="sec rbsec"><div class="wrap">{sec_h("Tear-off to final inspection","Watch a roof go on, step by step",'Tap a step or drag the slider. Each step comes from their own "What to expect" list.')}{builder(photos=False,bid="rbh")}<p class="more"><a class="btn ghost dark" href="process.html">See every step with job photos {I["arrow"]}</a></p></div></section>
<section class="sec stats"><div class="wrap">{sec_h("Measured twice","The numbers, checked against the records")}{tape()}
<blockquote class="owner-q" data-rv><p>"Keith takes pride in roofing each home as if it were his own."</p><footer>From the office's reply to a Google review</footer></blockquote></div></section>
<section class="sec revs"><div class="wrap">{sec_h("Job tickets","What customers wrote on Google",f"{RATING} stars from {REVIEWS} Google reviews.")}<div class="tk-strip" tabindex="0" aria-label="Google reviews, scroll sideways">{revs}</div><p class="more"><a class="btn ghost dark" href="reviews.html">Read more reviews {I["arrow"]}</a></p></div></section>
<section class="sec teas"><div class="wrap">{sec_h("Around the yard","Find what you need")}<div class="tz-grid">{teah}</div></div></section>
{cta_band("Want the blue-and-white sign in your yard?","Call the office for a free estimate (advertised on their website). Keith comes out and walks the roof himself.")}
</main>{footer(p)}'''
    return body

def page_services():
    p='services.html'; t=f'Roofing Services in Orange Park & Clay County | {NAME}'
    d='Re-roofs, roof repairs and leak hunting, storm and tree-limb calls, chimneys, gutters and fascia, flashing, attic ventilation, skylights, flat roofs and roofs with solar panels from Keith Stern Roofing in Orange Park, FL.'
    cards=''.join(f'<a class="shc" href="#{s[0]}" data-rv><span class="shc-n">{i+1:02d}</span><h3>{E(s[1])}</h3><p>{E(s[2])}</p></a>' for i,s in enumerate(SERVICES))
    secs=''
    for i,(sid,nm,sh,bd,ph,src) in enumerate(SERVICES):
        vis=(f'<figure class="sv-ph">{img(ph)}</figure>' if ph else f'<div class="sv-ic" aria-hidden="true">{I[SVC_ICON.get(sid,"roof")]}</div>') if ph or sid in SVC_ICON else ''
        secs+=f'<article class="sv{" rev" if i%2 else ""}" id="{sid}" data-rv>{vis}<div class="sv-tx"><p class="kick"><span>Course {i+1:02d}</span></p><h2>{E(nm)}</h2><p class="sv-sh">{E(sh)}</p><p>{E(bd)}</p><p class="srcs">{"".join(chip(x) for x in src)}</p></div></article>'
    mats=f'''<section class="sec mats"><div class="wrap">{sec_h("What goes on the roof","Shingles, flat-roof systems and brands")}
<div class="mat-grid"><div class="mat" data-rv><div class="swatch three" aria-hidden="true"></div><h3>3-tab shingles</h3><p>The standard strip shingle. Their site lists a 25-year manufacturer warranty on this type.</p></div>
<div class="mat" data-rv><div class="swatch arch" aria-hidden="true"></div><h3>Architectural shingles</h3><p>Dimensional shingles with depth and a distinct pattern, popular in newer Florida neighborhoods. Their site lists a limited lifetime manufacturer warranty.</p></div>
<div class="mat" data-rv><div class="swatch flat" aria-hidden="true"></div><h3>Modified bitumen</h3><p>For flat and low-slope roofs: heat-welded, glue-down or self-adhered, with no nail penetrations.</p></div></div>
<p class="brands"><span>Brands named on their site:</span> {" · ".join(f"<b>{b}</b>" for b in BRANDS)}</p><p class="note">Shingle illustrations, not product photos. Manufacturer warranty terms vary by product; ask the office for the paperwork on yours.</p></div></section>'''
    body=f'''{head(p,t,d,[biz_ld(),crumbs_ld(p,"Roofing")])}<body>{nav(p)}<main id="main">
{phero(p,"Roofing","Every course, from the deck to the ridge","Residential roofing for Orange Park, Fleming Island, Green Cove Springs, Middleburg, Lake Asbury and Argyle. Here is everything their site and their customers say they do.","roofer","Roofing")}
<section class="sec"><div class="wrap">{sec_h("Pick your problem","What do you need done?")}<div class="sh-grid">{cards}</div></div></section>
<section class="sec svs"><div class="wrap">{secs}</div></section>{mats}
{cta_band("Not sure which one you need?","Call the office and Keith will come look. Most roof questions start with someone walking the roof.")}</main>{footer(p)}'''
    return body

def page_process():
    p='process.html'; t=f'How a Re-Roof Goes: Estimate to Final Inspection | {NAME}'
    d='Keith Stern Roofing\'s own process for a re-roof in Orange Park and Clay County: estimate, proposal, permit and tarps, tear-off, wood replacement, underlayment, shingles, ridge, clean-up and final inspection.'
    ol=''.join(f'<li><b>{E(t2)}</b> {E(txt)}</li>' for t2,sub,txt,ph,l in STEPS)
    body=f'''{head(p,t,d,[biz_ld(),crumbs_ld(p,"Process")])}<body>{nav(p)}<main id="main">
{phero(p,"The process","From tear-off to final inspection","Their own list of what to expect, turned into a roof you can build step by step. Every step below comes from their website.","porch","Process")}
<section class="sec rbsec"><div class="wrap">{sec_h("Build it yourself","Nine steps, one roof","Tap a step, use the arrows, or drag the slider. The job photos are real Keith Stern Roofing jobs.")}{builder(photos=True,bid="rbp")}</div></section>
<section class="sec"><div class="wrap narrow">{sec_h("In plain words","The whole list")}<ol class="steps-ol">{ol}</ol>
<p class="note">Reviewers add the details: roofs installed within a day, crews done in two days, everything next to the house tarped, the yard swept for nails, and no dumpster left in the driveway.</p></div></section>
{cta_band("Ready for step one?","Step one is Keith walking your roof. Call the office to set it up.")}</main>{footer(p)}'''
    return body

def page_about():
    p='about.html'; t=f'About Keith Stern & the Crew | {NAME}, Orange Park FL'
    d='Keith Stern Roofing (Stern Contracting Inc.) works out of an office and warehouse at 656 Blanding Blvd, Orange Park. Florida Certified Roofing Contractor CCC1325623, active since 2002 per Florida DBPR.'
    tl=[('1984','Founded, per their website','Their home page says the company was founded in 1984.','Their website',OLDSITE),
        ('1992','Stern Contracting Inc. filed','Florida corporation P92000014537, status Active, principal address 656 Blanding Blvd.','Sunbiz',SUNBIZ_URL),
        ('2002','State roofing license issued','Keith Kirk Stern, Certified Roofing Contractor CCC1325623, original license date 10/23/2002.','Florida DBPR',DBPR_URL),
        ('2028','License good through','Status Current, Active, expiring 08/31/2028 (checked Nov 30, 2026).','Florida DBPR',DBPR_URL)]
    tlh=''.join(f'<li data-rv><span class="tl-y">{y}</span><div><h3>{E(a)}</h3><p>{E(b)}</p>{chip(c,h)}</div></li>' for y,a,b,c,h in tl)
    body=f'''{head(p,t,d,[biz_ld(),crumbs_ld(p,"About")])}<body>{nav(p)}<main id="main">
{phero(p,"About","Keith, the crew and the blue building","A local office and warehouse in Orange Park, their own trucks, and the owner on the roof.","office","About")}
<section class="sec"><div class="wrap ab-in"><figure class="polaroid" data-rv>{img("keith")}<figcaption>Keith Stern · photo from their website</figcaption></figure>
<div>{sec_h("The man on the roof","Keith Stern")}<p>Their website says Keith has been in the roofing business for nearly 40 years in the Clay County area, and that honesty and work ethic have become his signature trademark. Customers say the same thing in their own words: Keith comes out, walks the roof, explains what he sees, and checks the work himself.</p>
<p>The office is part of it too. Reviewers mention Kathy in the office by name, and one wrote that everyone "from Keith to his field guys to Kathy in his office" was great.</p>
<blockquote class="owner-q sm"><p>"We aim to keep our customers for a lifetime."</p><footer>From the office's reply to a Google review</footer></blockquote></div></div></section>
<section class="sec crew"><div class="wrap">{sec_h("The yard","Their own crew, their own trucks")}
<div class="crew-grid"><figure data-rv>{img("dumptruck")}<figcaption>The black-and-orange dump truck. Their site says they use their own work trucks and dump trucks.</figcaption></figure>
<figure data-rv>{img("yard")}<figcaption>The fenced yard behind the warehouse.</figcaption></figure>
<figure data-rv>{img("sign")}<figcaption>The blue-and-white sign out front on Blanding Blvd.</figcaption></figure></div>
<p class="note">Their website also says the crew is made up of dedicated employees, not subcontractors, and that some team members speak Spanish.</p></div></section>
<section class="sec recs"><div class="wrap narrow">{sec_h("Public records","Checked, not just claimed","Each line links to the record it came from.")}<ol class="tl">{tlh}</ol></div></section>
{cta_band("Meet Keith on your roof","Call the office to set up a time for him to come out.")}</main>{footer(p)}'''
    return body

def page_reviews():
    p='reviews.html'; t=f'Reviews: {RATING} Stars from {REVIEWS} Google Reviews | {NAME}'
    d=f'Read what Orange Park, Fleming Island and Middleburg homeowners say about Keith Stern Roofing: {RATING} stars from {REVIEWS} Google reviews, plus notes customers left on their website.'
    g=''.join(ticket(n,w,tx) for n,w,tx in REVIEWS_G)
    sx=''.join(ticket(n,'',tx,'From their website',st=False) for n,tx in REVIEWS_SITE)
    body=f'''{head(p,t,d,[biz_ld(reviews=True),crumbs_ld(p,"Reviews")])}<body>{nav(p)}<main id="main">
{phero(p,"Reviews",f"{RATING} stars, {REVIEWS} Google reviews","Word for word, as customers wrote them. Some long reviews are trimmed where Google shortens them (…).","gable","Reviews")}
<section class="sec"><div class="wrap"><div class="score" data-rv><div class="sc-big">{RATING}</div><div>{stars(cls="lg")}<p>Average of {REVIEWS} reviews on Google, checked Nov 30, 2026.</p><a class="btn ghost dark" href="{GMAPS}" target="_blank" rel="noopener">Read them on Google {I["arrow"]}</a></div></div>
{sec_h("Google reviews","Job tickets from Google")}<div class="tk-grid">{g}</div></div></section>
<section class="sec alt"><div class="wrap">{sec_h("From their website","Notes customers sent the office","These appear on the testimonials page of keithsternroofing.com, with first names and towns as posted.")}<div class="tk-grid">{sx}</div></div></section>
{cta_band("Want to be the next ticket?","Call the office and get on Keith's schedule.")}</main>{footer(p)}'''
    return body

GALLERY=[('roofer','job'),('gable','done'),('chimney','done'),('tearoff','job'),('reframe','job'),('underlay','job'),('porch','job'),('gutters','job'),('drivetruck','trucks'),('dumptruck','trucks'),('limb','storm'),('office','trucks'),('yard','trucks'),('sign','trucks')]
def page_gallery():
    p='gallery.html'; t=f'Job Site Photos | {NAME}, Orange Park FL'
    d='Real job site photos from Keith Stern Roofing: tear-offs, underlayment, shingles going on, finished roofs, the dump trucks and the office at 656 Blanding Blvd in Orange Park.'
    flt=[('all','All'),('job','On the job'),('done','Finished roofs'),('storm','Storm calls'),('trucks','Trucks & office')]
    fh=''.join(f'<button type="button" class="fchip" data-f="{k}" aria-pressed="{"true" if k=="all" else "false"}">{n}</button>' for k,n in flt)
    items=''.join(f'<li class="gi" data-c="{c}"><button type="button" class="gi-b" aria-label="Open photo: {E(PH[k][1])}">{img(k)}</button><p>{E(PH[k][1])}</p></li>' for k,c in GALLERY)
    body=f'''{head(p,t,d,[biz_ld(),crumbs_ld(p,"Gallery")])}<body>{nav(p)}<main id="main">
{phero(p,"Gallery","Job site photos","Photos from their Google listing: roofs coming off, going on, and finished, plus the trucks and the yard.",None,"Gallery")}
<section class="sec"><div class="wrap"><div class="fchips" role="group" aria-label="Filter photos">{fh}</div><ul class="gal">{items}</ul></div></section>
<div class="tlb" hidden role="dialog" aria-modal="true" aria-label="Photo viewer"><button type="button" class="tlb-x" aria-label="Close">×</button><button type="button" class="tlb-p" aria-label="Previous photo">‹</button><figure><img alt=""><figcaption></figcaption></figure><button type="button" class="tlb-n" aria-label="Next photo">›</button></div>
{cta_band("Like what you see?","Your roof could be the next one in the gallery. Call the office to get started.")}</main>{footer(p)}'''
    return body

def page_faq():
    p='faq.html'; t=f'Roofing FAQ: License, Permits, Clean-up & More | {NAME}'
    d='Answers about Keith Stern Roofing: Florida license CCC1325623, office hours and location, service areas, permits, clean-up, shingle types and what to ask any roofer before you hire.'
    qa=''.join(f'<details class="qa" data-rv><summary><span>{E(q)}</span><i aria-hidden="true"></i></summary><p>{E(a)}</p></details>' for q,a in FAQ)
    ld={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]}
    body=f'''{head(p,t,d,[biz_ld(),ld,crumbs_ld(p,"FAQ")])}<body>{nav(p)}<main id="main">
{phero(p,"FAQ","Questions worth asking a roofer","Straight answers, each one from their website, their customers or the state's records.","sign","FAQ")}
<section class="sec"><div class="wrap narrow">{qa}<p class="note">Answers drawn from keithsternroofing.com, Google reviews, Florida DBPR and Sunbiz records (checked Nov 30, 2026). General information, not a contract or warranty.</p></div></section>
{cta_band("Still have a question?","The office answers the phone Monday to Friday, 8 to 5.")}</main>{footer(p)}'''
    return body

def page_contact():
    p='contact.html'; t=f'Contact & Directions | {NAME}, 656 Blanding Blvd, Orange Park FL'
    d=f'Call {PHONE} or visit Keith Stern Roofing at {ADDR}. Office hours Monday to Friday 8 AM to 5 PM. Send a quick roof check to the office.'
    chips=''.join(f'<label class="rc-c"><input type="checkbox" name="issue" value="{E(v)}"><span>{E(n)}</span></label>' for k,n,v in ROOFCHECK)
    days=''.join(f'<li data-day="{dd}"><span>{dd[:3]}</span><i style="--o:{(int(o[:2])-6) if o else 0};--c:{(int(c[:2])-6) if o else 0}"></i><b>{"8–5" if o else "Closed"}</b></li>' for dd,o,c in HOURS)
    body=f'''{head(p,t,d,[biz_ld(),crumbs_ld(p,"Contact")])}<body>{nav(p)}<main id="main">
{phero(p,"Contact","Come by the blue building",f"{E(ADDR)}. Call the office at {PHONE}, Monday to Friday, 8 AM to 5 PM.","yard","Contact")}
<section class="sec" id="roofcheck"><div class="wrap rc-in"><div>{sec_h("Roof check","Tell the office what you're seeing","Pick everything that applies. We'll write it up so you can call with it in front of you, or send it by email.")}
<form class="rc" novalidate><fieldset><legend>What's going on?</legend><div class="rc-chips">{chips}</div></fieldset>
<div class="rc-row"><label>Your name<input name="name" autocomplete="name"></label><label>Town or neighborhood<input name="town" placeholder="e.g. Fleming Island"></label></div>
<div class="rc-row"><label>Best phone<input name="phone" type="tel" autocomplete="tel"></label><label>How soon?<select name="when"><option>Whenever Keith can come out</option><option>This week</option><option>It's leaking now</option></select></label></div>
<label>Anything else<textarea name="msg" rows="3" placeholder="Roof age, where the water shows up, insurance letter…"></textarea></label>
<div class="rc-out" aria-live="polite"><p class="rc-k">Your roof check</p><p class="rc-sum">Pick at least one item above.</p></div>
<div class="ctas">{btn_call("xl","Call "+PHONE)}<a class="btn est ghost dark xl rc-mail" href="mailto:{EMAIL}">{I["mail"]}<span>Email it to the office</span></a></div>
<p class="note">This preview doesn't send anything. The buttons open your phone or your email app with the note filled in, addressed to {EMAIL} (the email on their website).</p></form></div>
<aside class="visit"><figure>{img("office")}<figcaption>The office and warehouse at 656 Blanding Blvd</figcaption></figure>
<div class="vcard"><h3>{NAME}</h3><p><a href="{DIRS}" target="_blank" rel="noopener">{I["pin"]} {E(ADDR)}</a></p><p><a href="tel:{TEL}">{I["phone"]} {PHONE}</a> · Fax {FAX}</p><p><a href="mailto:{EMAIL}">{I["mail"]} {EMAIL}</a></p>
<p class="vsoc">{social_links()}</p><p>{status()}</p><ul class="hchart" aria-label="Weekly office hours">{days}</ul><p class="small">Holiday hours may vary. Call to confirm.</p></div></aside></div></section>
<section class="sec mapsec"><div class="wrap"><div class="map"><iframe title="Map to Keith Stern Roofing" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://maps.google.com/maps?q={LAT},{LNG}&z=16&output=embed"></iframe></div>
<p class="areas"><b>Areas listed on their website:</b> {" · ".join(AREAS)}</p></div></section>
</main>{footer(p)}'''
    return body

def page_404():
    p='404.html'; t=f'Missing shingle | {NAME}'
    body=f'''{head(p,t,'This page blew off the roof.')}<body class="p404">{nav(p)}<main id="main"><section class="e404"><div class="grain" aria-hidden="true"></div><div class="wrap e4-in">
<svg class="e4-svg" viewBox="0 0 400 220" aria-hidden="true"><path d="M20 150 200 30l180 120" class="e4-roof"/>{''.join(f'<rect x="{40+i*30}" y="{132-(i if i<6 else 12-i)*20+(0 if i<6 else 0)}" width="26" height="12" rx="2" class="e4-tab{" gone" if i==4 else ""}"/>' for i in range(11))}<rect x="310" y="168" width="26" height="12" rx="2" class="e4-fall"/></svg>
<p class="kick"><span>Error 404 · Missing shingle</span></p><h1>This page blew off the roof.</h1><p class="lede">We couldn't find it. Let's get you back under cover.</p><div class="ctas"><a class="btn est xl" href="index.html">{I["roof"]}<span>Back to the home page</span></a>{btn_call("ghost xl")}</div></div></section></main>{footer(p)}'''
    # absolute paths for deep URLs
    body=re.sub(r'(href|src)="(?!https?:|mailto:|tel:|#|/)([^"]+)"',lambda m:f'{m.group(1)}="{REPO}{m.group(2)}"',body)
    return body

def write():
    if os.path.isdir(OUT):
        for n in os.listdir(OUT):
            if n in ('.git',): continue
            pth=os.path.join(OUT,n); shutil.rmtree(pth) if os.path.isdir(pth) else os.remove(pth)
    else: os.makedirs(OUT)
    for d in ('img','fonts'): shutil.copytree(f'{ROOT}/{d}',f'{OUT}/{d}')
    os.makedirs(f'{OUT}/brand')
    for n in os.listdir(f'{ROOT}/brand'):
        if not n.startswith('_') and not n.endswith('.txt'): shutil.copy(f'{ROOT}/brand/{n}',f'{OUT}/brand/{n}')
    shutil.copy(f'{ROOT}/src/site.css',f'{OUT}/site.css'); shutil.copy(f'{ROOT}/src/site.js',f'{OUT}/site.js')
    pages={'index.html':page_home,'services.html':page_services,'process.html':page_process,'about.html':page_about,'reviews.html':page_reviews,'gallery.html':page_gallery,'faq.html':page_faq,'contact.html':page_contact,'404.html':page_404}
    for n,f in pages.items():
        open(f'{OUT}/{n}','w').write(f())
    # og image: hero photo + logo
    from PIL import ImageDraw
    og=Image.open(f'{ROOT}/img/{PH["roofer"][0]}.webp').convert('RGB'); og=og.resize((1200,round(og.height*1200/og.width))).crop((0,0,1200,630))
    ov=Image.new('RGBA',(1200,630),(12,33,71,0)); dr=ImageDraw.Draw(ov)
    for x in range(1200): dr.line([(x,0),(x,630)],fill=(12,33,71,int(235*max(0,1-x/760))))
    og=og.convert('RGBA'); og.alpha_composite(ov)
    lg=Image.open(f'{ROOT}/brand/logo-white.png'); lg.thumbnail((470,300)); og.alpha_composite(lg,(60,165)); og.convert('RGB').save(f'{OUT}/img/og.jpg',quality=86)
    urls=[BASE+('' if n=='index.html' else n) for n in pages if n!='404.html']
    open(f'{OUT}/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{u}</loc></url>' for u in urls)+'</urlset>\n')
    open(f'{OUT}/robots.txt','w').write(f'User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n')
    open(f'{OUT}/.nojekyll','w').write('')
    llms=f'''# {NAME}

> {DESC_SITE}

This is a design preview by RGWebD. Their current website is {OLDSITE}.

## Business facts
- Name: {NAME} (corporation: {LEGAL}, Florida document P92000014537, status Active per Sunbiz)
- Category: Roofing contractor (residential)
- Address: {ADDR}
- Phone: {PHONE} · Fax: {FAX} · Email: {EMAIL}
- Office hours: Monday–Friday 8:00 AM–5:00 PM; Saturday and Sunday closed
- Google rating: {RATING} from {REVIEWS} reviews (checked November 30, 2026)
- Florida license: Certified Roofing Contractor {LIC} (Keith Kirk Stern), Current, Active, expires 08/31/2028, original license 10/23/2002 (Florida DBPR)
- Founded: 1984 according to their website; Florida corporation filed 1992 (Sunbiz)
- Owner: Keith Stern
- Areas listed on their website: {", ".join(AREAS)}
- Shingle brands named on their website: {", ".join(BRANDS)}

## Services
''' + ''.join(f'- {s[1]}: {s[2]}\n' for s in SERVICES) + f'''
## Pages
''' + ''.join(f'- [{nm}]({BASE+("" if pg=="index.html" else pg)})\n' for pg,nm in PAGES)
    open(f'{OUT}/llms.txt','w').write(llms)
    print('built',len(pages),'pages')
if __name__=='__main__': write()
