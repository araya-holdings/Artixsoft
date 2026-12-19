import os
import pathlib
OUT = str(pathlib.Path(__file__).resolve().parent.parent) + '/'

LOGO = '''<svg viewBox="0 0 48 48" aria-hidden="true"><defs><linearGradient id="lg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ff6a3d"/><stop offset="1" stop-color="#ff9a6b"/></linearGradient></defs><rect width="48" height="48" rx="14" fill="url(#lg)"/><path d="M12 36 22.5 11h3L36 36" fill="none" stroke="#15131c" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/><path d="M17.5 28.5h13" stroke="#fff" stroke-width="4" stroke-linecap="round" stroke-dasharray="4 3.2"/></svg>'''
FDC_MARK = '''<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 11 12 4l9 7" fill="none" stroke="#2f7a52" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/><path d="M5.5 10v10h13V10" fill="none" stroke="#2f7a52" stroke-width="2.4" stroke-linejoin="round"/><circle cx="12" cy="13.2" r="2" fill="#eeb23c"/><path d="M8.6 20c.6-2.3 1.8-3.5 3.4-3.5s2.8 1.2 3.4 3.5" fill="#eeb23c"/></svg>'''
CHECK = '<svg viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>'

def head(title, desc, search):
    return f'''<!DOCTYPE html>
<html lang="en-AU">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="claude:search" content="{search}">
<meta name="description" content="{desc}">
<meta name="theme-color" content="#15131c">
<link rel="icon" href="img/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Sora:wght@400;600;700&family=Manrope:wght@400;500;600;700;800&family=Montserrat:wght@600;700;800&family=Plus+Jakarta+Sans:wght@500;700;800&family=Fraunces:opsz,wght@9..144,600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="styles.css">
</head>
<body>
<script>document.documentElement.classList.add('js')</script>
<div class="aurora" aria-hidden="true"><i></i><i></i><i></i></div>
'''

def header(cur):
    def a(href, label, key):
        c = ' aria-current="page"' if key == cur else ''
        return f'<a href="{href}"{c}>{label}</a>'
    return f'''<header class="top">
  <div class="wrap">
    <a class="logo" href="index.html" aria-label="Artixsoft home">{LOGO}<span><b>ARTIX</b>SOFT</span></a>
    <nav aria-label="Main">
      {a("index.html","Home","home")}
      {a("projects.html","Our projects","projects")}
      {a("index.html#services","Services","services")}
      {a("contact.html","Contact","contact")}
    </nav>
    <a class="btn gold-b" href="contact.html">Discuss your project</a>
  </div>
</header>
'''

FOOTER = f'''<footer>
  <div class="wrap">
    <a class="logo" href="index.html" aria-label="Artixsoft home">{LOGO}<span><b>ARTIX</b>SOFT</span></a>
    <nav aria-label="Footer"><a href="projects.html">Our projects</a><a href="index.html#services">Services</a><a href="contact.html">Contact</a></nav>
    <span>© <span class="yr">2026</span> Artixsoft · ABN 36 674 284 023 · Brisbane, Queensland</span>
  </div>
</footer>
<script>{{for(const e of document.querySelectorAll('.yr'))e.textContent=new Date().getFullYear();
const fit=()=>{{for(const v of document.querySelectorAll('.browser .view')){{const f=v.querySelector('iframe');if(f)f.style.transform='scale('+v.clientWidth/1280+')'}}}};
fit();const ro=new ResizeObserver(fit);for(const v of document.querySelectorAll('.browser .view'))ro.observe(v)}}
(()=>{{const top=document.querySelector('.top');const onS=()=>{{top&&top.classList.toggle('scrolled',scrollY>40);for(const b of document.querySelectorAll('.photo .bgimg'))b.style.setProperty('--py',Math.min(scrollY,900)*.25+'px')}};addEventListener('scroll',onS,{{passive:true}});onS();
const sel='.head,.svc article,.steps>div,.ctaband,.proj .txt>*,.proj .stage,.who article,.grid2>*,.formgrid>*';
const els=[...document.querySelectorAll(sel)].filter(e=>!e.closest('.photo'));
const io=new IntersectionObserver(es=>{{for(const e of es)if(e.isIntersecting){{e.target.classList.add('shown');io.unobserve(e.target)}}}},{{rootMargin:'0px 0px -8% 0px'}});
for(const e of els){{const sib=[...e.parentElement.children].filter(c=>c.matches(sel));e.style.setProperty('--d',Math.min(sib.indexOf(e),6)*.08+'s');e.classList.add('rv');io.observe(e)}}
if(matchMedia('(hover:hover) and (prefers-reduced-motion:no-preference)').matches){{
for(const c of document.querySelectorAll('.svc article,.who article,.steps>div'))c.addEventListener('pointermove',ev=>{{const r=c.getBoundingClientRect();c.style.setProperty('--mx',ev.clientX-r.left+'px');c.style.setProperty('--my',ev.clientY-r.top+'px')}});
for(const s of document.querySelectorAll('.stage')){{s.addEventListener('pointermove',ev=>{{const r=s.getBoundingClientRect(),x=(ev.clientX-r.left)/r.width-.5,y=(ev.clientY-r.top)/r.height-.5;s.style.setProperty('--ry',x*8+'deg');s.style.setProperty('--rx',-y*6+'deg')}});s.addEventListener('pointerleave',()=>{{s.style.setProperty('--ry','0deg');s.style.setProperty('--rx','0deg')}})}}}}}})();
(()=>{{if(matchMedia('(prefers-reduced-motion:reduce)').matches)return;
for(const cv of document.querySelectorAll('canvas.net')){{const host=cv.parentElement,cx=cv.getContext('2d');let W,H,D,nodes=[],pulses=[],mouse=null,run=true,t0=performance.now();
const size=()=>{{D=Math.min(devicePixelRatio||1,2);W=host.clientWidth;H=host.clientHeight;cv.width=W*D;cv.height=H*D;cx.setTransform(D,0,0,D,0,0);
const n=Math.round(Math.min(90,Math.max(36,W*H/13000)));nodes=Array.from({{length:n}},()=>({{x:Math.random()*W,y:Math.random()*H,vx:(Math.random()-.5)*.25,vy:(Math.random()-.5)*.25,r:Math.random()*1.8+1.3,h:Math.random()<.28}}))}};
size();new ResizeObserver(size).observe(host);
host.addEventListener('pointermove',e=>{{const r=host.getBoundingClientRect();mouse={{x:e.clientX-r.left,y:e.clientY-r.top}}}});host.addEventListener('pointerleave',()=>mouse=null);
new IntersectionObserver(es=>{{run=es[0].isIntersecting;if(run)requestAnimationFrame(draw)}}).observe(host);
const L=170;
function draw(now){{if(!run)return;const t=(now-t0)/1000;cx.clearRect(0,0,W,H);
for(const p of nodes){{p.x+=p.vx;p.y+=p.vy;if(p.x<0||p.x>W)p.vx*=-1;if(p.y<0||p.y>H)p.vy*=-1;
if(mouse){{const dx=mouse.x-p.x,dy=mouse.y-p.y,d=Math.hypot(dx,dy);if(d<180){{p.x+=dx*.004;p.y+=dy*.004}}}}}}
const fade=x=>.3+.7*Math.min(1,Math.max(0,(x/W-.25)/.45));
cx.lineWidth=1.2;
for(let i=0;i<nodes.length;i++)for(let j=i+1;j<nodes.length;j++){{const a=nodes[i],b=nodes[j],d=Math.hypot(a.x-b.x,a.y-b.y);if(d<L){{const o=(1-d/L)*.85*fade((a.x+b.x)/2);
cx.strokeStyle=`rgba(255,255,255,${{o}})`;cx.beginPath();cx.moveTo(a.x,a.y);cx.lineTo(b.x,b.y);cx.stroke();
if(pulses.length<40&&Math.random()<.0025)pulses.push({{a,b,k:0,s:.006+Math.random()*.01}})}}}}
if(mouse)for(const p of nodes){{const d=Math.hypot(mouse.x-p.x,mouse.y-p.y);if(d<180){{cx.strokeStyle=`rgba(255,138,92,${{(1-d/180)*.8}})`;cx.beginPath();cx.moveTo(p.x,p.y);cx.lineTo(mouse.x,mouse.y);cx.stroke()}}}}
for(const p of nodes){{const f=fade(p.x),tw=p.h?.6+.4*Math.sin(t*2+p.x):1;cx.fillStyle=p.h?`rgba(255,138,92,${{f*tw}})`:`rgba(255,255,255,${{f*.85}})`;cx.beginPath();cx.arc(p.x,p.y,p.h?p.r+1.2:p.r,0,7);cx.fill();
if(p.h){{cx.strokeStyle=`rgba(255,138,92,${{f*.35*tw}})`;cx.beginPath();cx.arc(p.x,p.y,p.r+5+3*Math.sin(t*2+p.y),0,7);cx.stroke()}}}}
pulses=pulses.filter(q=>(q.k+=q.s)<1&&Math.hypot(q.a.x-q.b.x,q.a.y-q.b.y)<L*1.1);
for(const q of pulses){{const x=q.a.x+(q.b.x-q.a.x)*q.k,y=q.a.y+(q.b.y-q.a.y)*q.k,g=cx.createRadialGradient(x,y,0,x,y,12);g.addColorStop(0,'rgba(255,200,170,.95)');g.addColorStop(.35,'rgba(255,106,61,.6)');g.addColorStop(1,'rgba(255,106,61,0)');cx.fillStyle=g;cx.beginPath();cx.arc(x,y,12,0,7);cx.fill()}}
requestAnimationFrame(draw)}}
requestAnimationFrame(draw)}}}})();
(()=>{{const h=document.querySelector('.vh');if(!h)return;const tabs=[...h.querySelectorAll('[role=tab]')],sl=[...h.querySelectorAll('.hs')],ci=[...h.querySelectorAll('.ci')],cur=h.querySelector('.cur');
const still=matchMedia('(prefers-reduced-motion:reduce)').matches,DUR=6500;let i=0,t0=performance.now(),paused=false,el=0;
const go=(n,focus)=>{{i=(n+tabs.length)%tabs.length;tabs.forEach((t,k)=>{{const on=k===i;t.setAttribute('aria-selected',on);t.tabIndex=on?0:-1;t.classList.toggle('done',k<i)}});
sl.forEach((s,k)=>{{s.hidden=k!==i;s.classList.toggle('on',k===i)}});ci.forEach((c,k)=>c.classList.toggle('on',k===i));cur.textContent=String(i+1).padStart(2,'0');h.style.setProperty('--hue',i*14+'deg');el=0;t0=performance.now();if(focus)tabs[i].focus()}};
tabs.forEach((t,k)=>{{t.addEventListener('click',()=>go(k));t.addEventListener('keydown',e=>{{if(e.key==='ArrowRight'){{e.preventDefault();go(i+1,true)}}if(e.key==='ArrowLeft'){{e.preventDefault();go(i-1,true)}}}})}});
h.addEventListener('pointerenter',()=>paused=true);h.addEventListener('pointerleave',()=>{{paused=false;t0=performance.now()-el}});
h.addEventListener('focusin',()=>paused=true);h.addEventListener('focusout',()=>{{paused=false;t0=performance.now()-el}});
const tick=now=>{{if(!paused&&!still){{el=now-t0;if(el>=DUR)go(i+1)}}tabs[i].style.setProperty('--p',still?1:Math.min(el/DUR,1));requestAnimationFrame(tick)}};requestAnimationFrame(tick);
const cl=h.querySelector('.cluster');if(!still&&matchMedia('(hover:hover)').matches)h.addEventListener('pointermove',e=>{{const r=h.getBoundingClientRect();cl.style.setProperty('--mx',((e.clientX-r.left)/r.width-.5).toFixed(3));cl.style.setProperty('--my',((e.clientY-r.top)/r.height-.5).toFixed(3))}})}})();</script>
</body>
</html>
'''

TABS = lambda on: '<div class="tabs">' + ''.join(f'<span class="{"on" if i==on else ""}"><i></i>{t}</span>' for i,t in enumerate(["Home","Browse","My events","Account"])) + '</div>'
SB = '<div class="sb"><span>9:41</span><span>●●● ▮</span></div>'

ER_HOME = f'''<div class="er-app" aria-hidden="true">{SB}<div class="pad">
<h5>Plan your event</h5>
<div class="search">Search chairs, decor, catering</div>
<h6>Browse by category</h6>
<div class="cats">
<div class="cat"><img src="img/er-hire.jpg" alt=""><span>Chairs and tables</span></div>
<div class="cat"><img src="img/er-decor.jpg" alt=""><span>Decor</span></div>
<div class="cat"><img src="img/er-catering.jpg" alt=""><span>Catering</span></div>
<div class="cat"><img src="img/er-drinks.jpg" alt=""><span>Drinks and bars</span></div>
</div>
<h6>Popular in Brisbane</h6>
<div class="hero-img"><img src="img/er-hero.jpg" alt=""><b>Long-table garden dinner</b></div>
</div>{TABS(0)}</div>'''

ER_ITEM = f'''<div class="er-app" aria-hidden="true">{SB}<div class="pad">
<div class="hero-img"><img src="img/er-decor.jpg" alt=""></div>
<h5 style="margin-top:4cqw">Table styling package</h5>
<div class="chips"><span class="on">Available on your date</span><span>Delivery to your suburb</span></div>
<p>Florals, candles and linen styled for your table, set up and packed down by a local stylist.</p>
<div class="grp" style="margin-top:4cqw"><div class="row"><img src="img/er-hire.jpg" alt=""><div>Local supplier<small>Confirms within 24 hours</small></div></div></div>
<div class="btn-er">Add to my event</div>
</div>{TABS(1)}</div>'''

ER_EVENTS = f'''<div class="er-app" aria-hidden="true">{SB}<div class="pad">
<h5>My events</h5>
<div class="hero-img" style="aspect-ratio:2"><img src="img/er-hero.jpg" alt=""><b>Birthday dinner</b></div>
<h6>Suppliers</h6>
<div class="grp">
<div class="row"><img src="img/er-hire.jpg" alt=""><div>Chairs and tables<small>Delivery and pick-up</small></div><span class="st">Confirmed</span></div>
<div class="row"><img src="img/er-catering.jpg" alt=""><div>Grazing table<small>Catering quote accepted</small></div><span class="st">Confirmed</span></div>
<div class="row"><img src="img/er-drinks.jpg" alt=""><div>Mobile bar<small>Waiting for supplier</small></div><span class="st w">Waiting</span></div>
</div>
<div class="btn-er">Pay half now, half later</div>
</div>{TABS(2)}</div>'''

def ic(d): return f'<i><svg viewBox="0 0 24 24">{d}</svg></i>'
FDC_TABLET = f'''<div class="fdc-app" aria-hidden="true">
<div class="ab"><span class="lg">{FDC_MARK}</span>FDC Portal · Educator<em>Help</em></div>
<div class="bd">
<h5>Good morning. What would you like to do?</h5>
<div class="tiles">
<div class="t hl">{ic('<path d="M12 3v3M12 18v3M3 12h3M18 12h3M5.6 5.6l2.1 2.1M16.3 16.3l2.1 2.1M5.6 18.4l2.1-2.1M16.3 7.7l2.1-2.1"/><circle cx="12" cy="12" r="3.5"/>')}Start of day<small>Checklist ready</small></div>
<div class="t">{ic('<path d="M20 14.5A8 8 0 1 1 9.5 4 6.5 6.5 0 0 0 20 14.5z"/>')}End of day<small>After the last child leaves</small></div>
<div class="t">{ic('<path d="M12 3 2.5 20h19z"/><path d="M12 10v4.5M12 17.5v.01"/>')}Incident<small>Report and notify</small></div>
<div class="t">{ic('<rect x="4" y="9" width="16" height="7" rx="3.5"/><path d="M12 9v7"/>')}Medication<small>Record a dose</small></div>
<div class="t">{ic('<path d="M3 20l6-14 4 8 3-4 5 10z"/>')}Excursion<small>Plan a trip</small></div>
<div class="t">{ic('<path d="M4 20l4-1 10-10-3-3L5 16z"/><path d="M13 7l3 3"/>')}Forms to sign<small>From the office</small></div>
</div>
<div class="help"><i></i>Watch how this page works, or tap to hear it read aloud</div>
</div></div>'''

FDC_OFFICE = f'''<div class="fdc-office" aria-hidden="true">
<div class="sd"><b>{FDC_MARK}FDC Portal</b><span>Today</span><span>Educators</span><span>Children and families</span><span class="on">Daily operations</span><span>Home visits</span><span>Forms</span><span>Compliance</span></div>
<div class="mn">
<h5>Daily operations</h5>
<div class="kp"><div>On track<small>Start of day checklists</small></div><div>To approve<small>Forms from educators</small></div><div>Expiring soon<small>Educator documents</small></div></div>
<div class="cd"><div>Start of day checklist<em>Done</em></div><div class="mt"><i style="width:100%"></i></div><small>Every educator finished this morning</small></div>
<div class="cd late"><div>End of day checklist<em>Overdue</em></div><div class="mt"><i style="width:70%"></i></div><small>An automatic reminder was sent</small></div>
<div class="cd"><div>Home visit report<em>Ready to sign</em></div><small>Photos attached, filled in from the records</small></div>
</div></div>'''


AT_MARK = '''<svg viewBox="0 0 48 48" aria-hidden="true"><rect width="48" height="48" rx="14" fill="#3d3a9e"/><path d="M10 19 24 12l14 7-14 7z" fill="#ffc94d"/><path d="M16 23v7c0 2.6 3.6 4.6 8 4.6s8-2 8-4.6v-7" fill="none" stroke="#fff" stroke-width="2.6" stroke-linejoin="round"/><path d="M38 19v8" stroke="#ffc94d" stroke-width="2.6" stroke-linecap="round"/></svg>'''
def av(t, c): return f'<b class="av" style="background:{c}">{t}</b>'
AT_ADMIN = f'''<div class="at-admin" aria-hidden="true">
<div class="sd"><b>{AT_MARK}Araya Tuition</b><span>Today</span><span class="on">Live sessions</span><span>Students</span><span>Lesson plans</span><span>Resources</span><span>Progress reports</span><span>Parents</span></div>
<div class="mn">
<div class="hd"><h5>Live sessions</h5><em><i></i>Online now</em></div>
<div class="grid">
<div class="tile">{av("JM","#6c63ff")}<span>Maths · Fractions</span><small class="ok">On task</small></div>
<div class="tile">{av("AK","#ff8a5b")}<span>English · Essay plan</span><small class="ok">On task</small></div>
<div class="tile hand">{av("SN","#2bb3a3")}<span>Maths · Algebra</span><small>Hand raised</small></div>
<div class="tile">{av("RT","#e0559a")}<span>Science · Homework</span><small class="ok">On task</small></div>
<div class="tile idle">{av("LB","#8a8fa8")}<span>English · Reading</span><small>Idle for a while</small></div>
<div class="tile">{av("HY","#f2a922")}<span>Maths · Times tables</span><small class="ok">On task</small></div>
</div>
<div class="row"><div class="cd"><b>Next lesson plan</b><small>Fractions on a number line · slides and worksheet ready</small></div><div class="cd"><b>Reports to send</b><small>Term progress reports drafted for parents</small></div></div>
</div></div>'''
AT_PARENT = f'''<div class="at-app" aria-hidden="true">{SB}<div class="pad">
<small class="k">Parent portal</small>
<h6>Progress report</h6>
<div class="kid">{av("JM","#6c63ff")}<div><b>Your child</b><small>Maths and English</small></div></div>
<div class="bar"><span>Maths</span><i><u style="width:78%"></u></i></div>
<div class="bar"><span>English</span><i><u style="width:64%;background:#ff8a5b"></u></i></div>
<div class="bar"><span>Homework</span><i><u style="width:90%;background:#2bb3a3"></u></i></div>
<div class="note"><b>Tutor's note</b>Great effort with fractions this week. Next we move to decimals.</div>
<div class="kid"><div><b>Next lesson</b><small>Online, after school · worksheet ready</small></div></div>
<div class="btn-at">Message the tutor</div>
</div><div class="tabs at"><span class="on"><i></i>Progress</span><span><i></i>Lessons</span><span><i></i>Messages</span></div></div>'''

WS_MARK = '<svg viewBox="0 0 48 48" aria-hidden="true"><rect width="48" height="48" rx="14" fill="#15131c"/><path d="M10 21 24 13l14 8v15H10z" fill="none" stroke="#ff6a3d" stroke-width="3" stroke-linejoin="round"/><path d="M17 36v-9h14v9M17 31h14" stroke="#fff" stroke-width="2.6" stroke-linecap="round"/></svg>'
def svc_icon(d): return f'<div class="ic"><svg viewBox="0 0 24 24" aria-hidden="true">{d}</svg></div>'
# ---- Stock and Sales illustrated mocks (simplified, colourful; drawn in HTML, not screenshots) ----
def wsic(d, c): return f'<span class="mk" style="background:{c}"><svg viewBox="0 0 24 24" aria-hidden="true">{d}</svg></span>'
IC_WH = '<path d="M3 10 12 4l9 6v10H3z"/><path d="M7 20v-6h10v6M7 17h10"/>'
IC_SHOP = '<path d="M4 9h16l-1.5-4h-13z"/><path d="M5 9v11h14V9M9 20v-6h6v6"/>'
IC_CART = '<circle cx="9" cy="20" r="1.5"/><circle cx="17" cy="20" r="1.5"/><path d="M3 4h2.5l2.2 11h10.6L20.5 8H7"/>'
IC_INV = '<path d="M6 3h12v18l-3-2-3 2-3-2-3 2z"/><path d="M9 8h6M9 12h6"/>'
IC_CHART = '<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>'
IC_PHONE = '<rect x="6" y="2.5" width="12" height="19" rx="2.5"/><path d="M11 18.5h2"/>'
IC_TRUCK = '<path d="M2 6h11v10H2zM13 10h4l4 4v2h-8"/><circle cx="6" cy="18" r="2"/><circle cx="17" cy="18" r="2"/>'
COL = {'wh':'#3d6bff','shop':'#ff6a3d','cust':'#12a568','acc':'#8b5cf6','own':'#f2a516'}

WS_DASH = f'''<div class="wsd" aria-hidden="true">
<div class="sd"><b>Stock &amp; Sales</b><span class="on">Today</span><span>Stock</span><span>Transfers</span><span>Tills</span><span>Orders</span><span>Invoices</span></div>
<div class="mn"><h5>Good morning. Here's today.</h5>
<div class="kp"><div style="--c:#ff6a3d">$414.95<small>Takings</small></div><div style="--c:#12a568">$210<small>Gross margin</small></div><div style="--c:#3d6bff">3<small>Orders to ship</small></div><div style="--c:#f2a516">2<small>Low on stock</small></div></div>
<div class="row"><div class="cd"><b>Sales by site</b>
<div class="br"><span>Shop 1</span><i><u style="width:100%;background:#ff6a3d"></u></i><em>$242</em></div>
<div class="br"><span>Warehouse</span><i><u style="width:66%;background:#3d6bff"></u></i><em>$159</em></div>
<div class="br"><span>Shop 2</span><i><u style="width:26%;background:#8b5cf6"></u></i><em>$62</em></div></div>
<div class="cd"><b>Waiting for you</b><p><i style="background:#3d6bff"></i>1 transfer to approve</p><p><i style="background:#f2a516"></i>2 till counts to check</p><p><i style="background:#12a568"></i>1 order to pick</p></div></div>
</div></div>'''

WS_TILL = f'''<div class="wst" aria-hidden="true"><div class="hd">Shop 1 · Till<em>Open</em></div><div class="bd">
<div class="scan">Scan a barcode</div>
<div class="it"><i style="background:#c2562e"></i><span>Berbere spice blend<small>4 × $8.95</small></span><b>$35.80</b></div>
<div class="it"><i style="background:#5b3a29"></i><span>Coffee pot<small>1 × $69.95</small></span><b>$69.95</b></div>
<div class="of"><span>$10 off over $100</span><b>−$10.00</b></div>
<div class="tot"><span>Total</span><b>$95.75</b></div>
<div class="pay"><span style="background:#12a568">Cash</span><span style="background:#3d6bff">Card</span></div>
</div></div>'''

WS_ORDERS = f'''<div class="wso" aria-hidden="true"><div class="hd">Order desk<em>Warehouse</em></div><div class="cols">
<div><h6 style="--c:#3d6bff">New <b>1</b></h6><p>Kaffa Catering<small>16 items · 2 on backorder</small></p></div>
<div><h6 style="--c:#f2a516">Picking <b>2</b></h6><p>Tana Catering<small>36 items</small></p><p>Axum Cafe<small>24 items · pick-up</small></p></div>
<div><h6 style="--c:#12a568">Shipped <b>3</b></h6><p>Abay Imports<small>Own driver</small></p><p>Harar Grocers<small>Courier</small></p></div>
</div></div>'''

CONTACT = f'''<section class="sec" id="contact">
  <div class="wrap">
    <div class="ctaband">
      <div>
        <h2>Ready to upgrade your digital operations?</h2>
        <p class="lead">Tell us about your business and the workflow that eats your week. We'll come back with a plain-English plan.</p>
      </div>
      <a class="btn gold-b" href="contact.html">Contact us</a>
    </div>
  </div>
</section>
'''

def float_(style, title, sub):
    return f'<div class="float" style="{style}"><span class="ic">{CHECK}</span><span>{title}<small>{sub}</small></span></div>'

# ---------------- HOME ----------------
home = head('Artixsoft · Websites, systems and apps for small business',
  'Artixsoft is a Brisbane digital studio building beautiful websites, business portals, workflows, automation and mobile apps for small businesses.',
  'Home page of Artixsoft, a Brisbane digital studio that builds websites, business portals, workflows, automation and mobile apps for small businesses. Charcoal and coral design with a full-width photo hero of a shop owner using a tablet, glass badges, service cards, a four-step process and a contact card.') + header('home') + f'''<main>
<section class="vh" aria-label="What we do">
  <div class="rays" aria-hidden="true"><i></i><i></i></div><div class="vgrain" aria-hidden="true"></div>
  <div class="wrap vgrid">
    <div class="vcopy">
      <h1 class="vh1">Beautiful websites. Smarter systems. Connected customers.</h1>
      <p class="kick">What we do <b><span class="cur">01</span> / 06</b></p>
      <div class="slides"><div class="hs on" id="hs0" role="tabpanel" aria-labelledby="ht0">
        <h2 class="ht">Websites</h2>
        <p class="hd">Beautiful websites that turn visitors into customers.</p>
        <ul><li>Designed around your brand</li><li>Fast on every phone</li><li>Easy to find on Google</li><li>Enquiries that reach the right person</li></ul>
        <div class="hm"><div><small>Made for</small><b>Shops, studios and local services</b></div><div><small>It starts with</small><b>A free first chat</b></div></div>
      </div><div class="hs" id="hs1" role="tabpanel" aria-labelledby="ht1" hidden>
        <h2 class="ht">Mobile apps</h2>
        <p class="hd">Apps your customers open again and again.</p>
        <ul><li>iPhone and Android from one build</li><li>Bookings, orders and payments</li><li>Reminders and notifications</li><li>Linked to the system you already use</li></ul>
        <div class="hm"><div><small>Made for</small><b>Businesses with regular customers</b></div><div><small>It starts with</small><b>A free first chat</b></div></div>
      </div><div class="hs" id="hs2" role="tabpanel" aria-labelledby="ht2" hidden>
        <h2 class="ht">Business portals</h2>
        <p class="hd">Smarter systems for customers, staff and records.</p>
        <ul><li>Everything in one place</li><li>Separate views for office, staff and clients</li><li>Forms filled in from your records</li><li>Reports whenever you need them</li></ul>
        <div class="hm"><div><small>Made for</small><b>Services with paperwork and compliance</b></div><div><small>It starts with</small><b>A free first chat</b></div></div>
      </div><div class="hs" id="hs3" role="tabpanel" aria-labelledby="ht3" hidden>
        <h2 class="ht">Workflows</h2>
        <p class="hd">Clear steps from request to done.</p>
        <ul><li>Who fills it in and who approves</li><li>Checklists with overdue alerts</li><li>Every document filed in the right place</li><li>Fewer emails and phone calls</li></ul>
        <div class="hm"><div><small>Made for</small><b>Teams juggling forms and approvals</b></div><div><small>It starts with</small><b>A free first chat</b></div></div>
      </div><div class="hs" id="hs4" role="tabpanel" aria-labelledby="ht4" hidden>
        <h2 class="ht">Automation</h2>
        <p class="hd">The repetitive work runs itself.</p>
        <ul><li>Reminders and confirmations</li><li>Follow-ups that never slip</li><li>Daily and weekly reports</li><li>Connected to tools like Stripe and Xero</li></ul>
        <div class="hm"><div><small>Made for</small><b>Owners who want their evenings back</b></div><div><small>It starts with</small><b>A free first chat</b></div></div>
      </div><div class="hs" id="hs5" role="tabpanel" aria-labelledby="ht5" hidden>
        <h2 class="ht">Bookings and payments</h2>
        <p class="hd">Booked, paid and in the calendar.</p>
        <ul><li>Your own online booking page</li><li>Card payments to your bank</li><li>Deposits and part payments</li><li>SMS and email reminders</li></ul>
        <div class="hm"><div><small>Made for</small><b>Instructors, trades and hire businesses</b></div><div><small>It starts with</small><b>A free first chat</b></div></div>
      </div></div>
      <div class="cta">
        <a class="btn gold-b" href="contact.html">Discuss your project</a>
        <a class="btn line" href="projects.html">See our projects</a>
      </div>
    </div>
    <div class="cluster" aria-hidden="true">
      <div class="core"><span class="halo"></span><span class="ci on"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="4" width="18" height="16" rx="3"/><path d="M3 8.5h18M10 12.5l-2 2 2 2M14 12.5l2 2-2 2"/></svg></span><span class="ci"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="7" y="2.5" width="10" height="19" rx="2.5"/><path d="M11 18.5h2"/></svg></span><span class="ci"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="3" width="7.5" height="7.5" rx="2"/><rect x="13.5" y="3" width="7.5" height="7.5" rx="2"/><rect x="3" y="13.5" width="7.5" height="7.5" rx="2"/><path d="M17.25 13.5v7.5M13.5 17.25H21"/></svg></span><span class="ci"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="5" cy="6" r="2.5"/><circle cx="19" cy="6" r="2.5"/><circle cx="12" cy="18" r="2.5"/><path d="M7.5 6h9M6.5 8.2l4.2 7.6M17.5 8.2l-4.2 7.6"/></svg></span><span class="ci"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M21 12a9 9 0 1 1-3-6.7"/><path d="M21 4v5h-5"/><path d="M12 8v4l3 2"/></svg></span><span class="ci"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="5" width="18" height="16" rx="3"/><path d="M3 10h18M8 3v4M16 3v4M8.5 15.5l2.5 2.5 4.5-4.5"/></svg></span></div>
      <span class="ft f1"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5.5v13l10.5-6.5z"/></svg></span><span class="ft f2"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 5h16v11H9.5L4 20z"/><path d="M8 9.5h8M8 12.5h5"/></svg></span><span class="ft f3"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="2.5" y="5" width="19" height="14" rx="3"/><path d="M2.5 10h19M6 15h4"/></svg></span><span class="ft f4"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 20V11M10 20V4M16 20v-7M2 20h20"/></svg></span><span class="ft f5"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 16v-5a6 6 0 1 1 12 0v5l2 2H4z"/><path d="M10 21h4"/></svg></span><span class="ft f6"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 3l14 7-6 2-2 6z"/></svg></span><span class="ft f7"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="7" y="2.5" width="10" height="19" rx="2.5"/><path d="M11 18.5h2"/></svg></span><span class="ft f8"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="5" width="18" height="16" rx="3"/><path d="M3 10h18M8 3v4M16 3v4M8.5 15.5l2.5 2.5 4.5-4.5"/></svg></span>
      <span class="spark s1"></span><span class="spark s2"></span><span class="spark s3"></span><span class="spark s4"></span>
    </div>
  </div>
  <div class="wrap"><div class="htabs" role="tablist" aria-label="Services"><button type="button" role="tab" id="ht0" aria-controls="hs0" aria-selected="true"><span>01</span><i><u></u></i><em>Websites</em></button><button type="button" role="tab" id="ht1" aria-controls="hs1" aria-selected="false" tabindex="-1"><span>02</span><i><u></u></i><em>Mobile apps</em></button><button type="button" role="tab" id="ht2" aria-controls="hs2" aria-selected="false" tabindex="-1"><span>03</span><i><u></u></i><em>Business portals</em></button><button type="button" role="tab" id="ht3" aria-controls="hs3" aria-selected="false" tabindex="-1"><span>04</span><i><u></u></i><em>Workflows</em></button><button type="button" role="tab" id="ht4" aria-controls="hs4" aria-selected="false" tabindex="-1"><span>05</span><i><u></u></i><em>Automation</em></button><button type="button" role="tab" id="ht5" aria-controls="hs5" aria-selected="false" tabindex="-1"><span>06</span><i><u></u></i><em>Bookings and payments</em></button></div></div>
</section>

<div class="ticker" aria-hidden="true"><div class="row"><span>Websites</span><span>Mobile apps</span><span>Business portals</span><span>Workflows</span><span>Automation</span><span>Bookings and payments</span><span>Customer apps</span><span>Dashboards</span><span>Websites</span><span>Mobile apps</span><span>Business portals</span><span>Workflows</span><span>Automation</span><span>Bookings and payments</span><span>Customer apps</span><span>Dashboards</span></div></div>

<section class="sec" id="services">
  <div class="wrap">
    <div class="head center">
      <h2>Bespoke digital systems</h2>
      <div class="rule"></div>
      <p class="lead center">Customer-facing web platforms and back-office automation, tailored to the way your business runs every day.</p>
    </div>
    <div class="svc">
      <article>{svc_icon('<path d="M3 21h18M5 21V9l7-5 7 5v12M9 21v-6h6v6"/>')}<h3>Solutions for small businesses</h3><p>Custom platforms for bookings, customers, payments, staff and compliance, all in one place.</p></article>
      <article>{svc_icon('<circle cx="5" cy="6" r="2.5"/><circle cx="19" cy="6" r="2.5"/><circle cx="12" cy="18" r="2.5"/><path d="M7.5 6h9M6.5 8.2l4.2 7.6M17.5 8.2l-4.2 7.6"/>')}<h3>Workflows</h3><p>Clear steps from request to done: who fills it in, who approves it and where it's filed.</p></article>
      <article>{svc_icon('<path d="M21 12a9 9 0 1 1-3-6.7"/><path d="M21 4v5h-5"/><path d="M12 8v4l3 2"/>')}<h3>Automating repetitive tasks</h3><p>Reminders, confirmations, follow-ups and reports that run on their own, every day.</p></article>
      <article>{svc_icon('<rect x="2" y="4" width="14" height="11" rx="2"/><rect x="15" y="9" width="7" height="12" rx="1.5"/><path d="M6 19h6"/>')}<h3>Websites and mobile apps</h3><p>Fast, beautiful websites and apps that work on every phone and turn visitors into customers.</p></article>
    </div>
  </div>
</section>

<section class="sec dark" id="process">
  <div class="wrap">
    <div class="head">
      <h2>Four steps to streamlined operations</h2>
      <div class="rule"></div>
      <p class="lead">Plain language, small steps and something you can try early.</p>
    </div>
    <div class="steps">
      <div><h3>Operational scoping</h3><p>We meet, look at how your business runs today and agree what the system must do.</p></div>
      <div><h3>Architecture and UI design</h3><p>Designs for every screen and the data behind them, before any code.</p></div>
      <div><h3>Bespoke engineering</h3><p>Secure code connecting your customer screens to your admin tools, tested as we go.</p></div>
      <div><h3>Deployment and support</h3><p>We launch, train your staff and keep improving it with you.</p></div>
    </div>
  </div>
</section>
{CONTACT}
</main>
''' + FOOTER
open(OUT+'index.html','w').write(home)

# ---------------- PROJECTS ----------------
proj = head('Our projects · Artixsoft',
  'Projects built by Artixsoft: Get Licence for driving instructors, the FDC Portal for family day care services, a stock and sales system for warehouses and shops, Event Rentals for Brisbane, and Araya Tuition for tutors.',
  'Our projects page of the Artixsoft website. Shows a driving instructor booking app on a laptop and phone, a family day care portal in a browser and tablet, and an event rentals mobile app on three phones, a tutoring platform with a live session monitor on a laptop and a parent progress report on a phone, and a warehouse and shop stock system with its dashboard on a laptop and till on a tablet, each with a feature list, under a photo header of a studio desk, in charcoal, coral and white bands.') + header('projects') + f'''<main>
<section class="photo short" style="--img:url(img/studio.jpg)">
  <div class="bgimg" aria-hidden="true"></div><canvas class="net" aria-hidden="true"></canvas>
  <div class="wrap">
    <div class="copy">
      <span class="pill"><i></i>Our projects</span>
      <h1>Platforms we've designed, built and run.</h1>
      <p class="lead" style="margin-top:22px">From the first conversation to the system the owner uses every day.</p>
    </div>
  </div>
</section>

<section class="proj white" id="get-licence">
  <div class="wrap">
    <div class="txt">
      <div class="pbrand"><span class="m"><img src="img/gl-logo.svg" alt=""></span>Get Licence<span class="tag">Live</span></div>
      <h2>Bookings, payments and records for driving instructors.</h2>
      <p>Each instructor gets a booking page and a QR code. Students pick a free time, pay, and the lesson lands straight in the instructor's calendar.</p>
      <ul class="feats">
        <li><span><b>Smart free times</b> that allow for working hours, suburbs and live drive time.</span></li>
        <li><span><b>Card payments</b> straight to the instructor's bank account.</span></li>
        <li><span><b>Email and SMS reminders</b> sent automatically.</span></li>
        <li><span><b>Suburb suggestions</b> from where students book and search.</span></li>
      </ul>
      <a class="btn dark" href="https://getlicence.au" rel="noopener">Visit getlicence.au</a>
    </div>
    <div class="stage" role="img" aria-label="Get Licence on a laptop and a phone">
      <div class="laptop" style="left:0;top:10%;width:88%"><div class="scr"><div><img src="img/gl-dash.jpg" alt=""></div></div><div class="base"></div></div>
      <div class="phone" style="right:0;bottom:0;width:27%"><div class="in"><img src="img/gl-phone.jpg" alt=""></div></div>
      {float_("left:4%;bottom:6%","Lesson booked","Paid by card")}
    </div>
  </div>
</section>

<section class="proj dark flip" id="fdc-portal">
  <div class="wrap">
    <div class="txt">
      <div class="pbrand"><span class="m" style="background:#fff;padding:7px">{FDC_MARK}</span>FDC Portal<span class="tag">For any family day care service</span></div>
      <h2>One portal to run a family day care service.</h2>
      <p>An office portal, a tablet app for educators and secure links for families, on one database and built around the National Regulations.</p>
      <ul class="feats">
        <li><span><b>Forms typed once,</b> prefilled from the records, signed and filed.</span></li>
        <li><span><b>Daily checklists</b> with overdue alerts and automatic reminders.</span></li>
        <li><span><b>Home visits and compliance</b> with photo reports and an expiry register.</span></li>
        <li><span><b>An educator app anyone can use,</b> with big text, video help and voice.</span></li>
      </ul>
      <a class="btn gold-b" href="fdc-portal.html">See the FDC Portal</a>
    </div>
    <div class="stage" style="aspect-ratio:1.3" role="img" aria-label="FDC Portal website in a browser, with the educator app on a tablet">
      <div class="browser" style="position:absolute;left:0;top:0;width:88%"><div class="bar"><i></i><i></i><i></i><span>FDC Portal</span></div><div class="view"><iframe src="fdc-portal.html" scrolling="no" title="FDC Portal home page" loading="lazy" tabindex="-1" aria-hidden="true"></iframe></div></div>
      <div class="tablet" style="right:0;bottom:0;width:52%"><div class="in">{FDC_TABLET}</div></div>
    </div>
  </div>
</section>

<section class="proj" id="event-rentals" style="background:var(--erg)">
  <div class="wrap">
    <div class="txt">
      <div class="pbrand"><span class="m"><img src="img/er-logo.png" alt=""></span>Event Rentals<span class="tag">Web and mobile app · Brisbane</span></div>
      <h2>Plan and book everything an event needs, in one app.</h2>
      <p>Chairs, tables, decor, catering and drinks from local suppliers, with one cart, one checkout and clear payments.</p>
      <ul class="feats">
        <li><span><b>One cart, many suppliers</b> for the whole event.</span></li>
        <li><span><b>Real availability</b> for your date, with delivery to your suburb.</span></li>
        <li><span><b>Catering quotes</b> from several caterers at once.</span></li>
        <li><span><b>Supplier tools</b> for listings, calendars and payouts.</span></li>
      </ul>
    </div>
    <div class="stage" style="aspect-ratio:1.25" role="img" aria-label="Event Rentals app on three phones">
      <div class="phone" style="left:2%;top:12%;width:31%;rotate:-6deg"><div class="in">{ER_ITEM}</div></div>
      <div class="phone" style="right:2%;top:12%;width:31%;rotate:6deg"><div class="in">{ER_EVENTS}</div></div>
      <div class="phone" style="left:33%;top:0;width:34%;z-index:2"><div class="in">{ER_HOME}</div></div>
    </div>
  </div>
</section>
<section class="proj white flip" id="araya-tuition" style="background:#f3f2fb">
  <div class="wrap">
    <div class="txt">
      <div class="pbrand"><span class="m">{AT_MARK}</span>Araya Tuition<span class="tag">Online study platform</span></div>
      <h2>Everything a tutor needs to run their tuition, in one place.</h2>
      <p>Student records, lesson plans and resources for online and classroom lessons, with an admin dashboard for tutors, a portal for students and a portal for parents.</p>
      <ul class="feats">
        <li><span><b>Student records</b> kept together, from enrolment to every lesson.</span></li>
        <li><span><b>Resources and lesson plans</b> prepared once, used online or in the classroom.</span></li>
        <li><span><b>Live monitor</b> to see every online session as it happens.</span></li>
        <li><span><b>Progress reports</b> that parents can read in their own portal.</span></li>
      </ul>
    </div>
    <div class="stage" role="img" aria-label="Araya Tuition admin dashboard on a laptop, with the parent portal on a phone">
      <div class="laptop" style="left:0;top:8%;width:88%"><div class="scr"><div>{AT_ADMIN}</div></div><div class="base"></div></div>
      <div class="phone" style="right:0;bottom:0;width:27%"><div class="in">{AT_PARENT}</div></div>
      {float_("left:4%;bottom:4%","Hand raised","Live online session")}
    </div>
  </div>
</section>
<section class="proj dark" id="stock-and-sales">
  <div class="wrap">
    <div class="txt">
      <div class="pbrand"><span class="m">{WS_MARK}</span>Stock and sales<span class="tag">Warehouse, shops and customer app</span></div>
      <h2>One system for a warehouse, two shops and their customers.</h2>
      <p>Stock control, shop tills, a shopping app for customers and Xero invoicing, all on one stock ledger, and every screen works on a phone. Piloted by an importer with a central warehouse and two shops.</p>
      <ul class="feats">
        <li><span><b>Every unit tracked</b> through receipts, transfers, sales and counts.</span></li>
        <li><span><b>Fast barcode tills</b> with automatic offers and approved discounts.</span></li>
        <li><span><b>Customers shop in a mobile app,</b> retail and trade, for pick-up or delivery.</span></li>
        <li><span><b>Invoices sent to Xero</b> exactly once, with reconciliation.</span></li>
      </ul>
      <a class="btn gold-b" href="stock-and-sales.html">See the system</a>
    </div>
    <div class="stage" style="aspect-ratio:1.22" role="img" aria-label="Owner dashboard on a laptop and the shop till on a tablet">
      <div class="laptop" style="left:0;top:4%;width:88%"><div class="scr"><div>{WS_DASH}</div></div><div class="base"></div></div>
      <div class="tablet port" style="right:0;bottom:0;width:33%"><div class="in">{WS_TILL}</div></div>
      {float_("left:2%;bottom:6%","Sale complete","Shop 1 till")}
    </div>
  </div>
</section>

{CONTACT.replace('Ready to upgrade your digital operations?','Want something like this for your business?')}
</main>
''' + FOOTER
open(OUT+'projects.html','w').write(proj)

# ---------------- FDC PORTAL ----------------
fdc = head('FDC Portal · Family day care software by Artixsoft',
  'FDC Portal is an office portal and educator tablet app for family day care services in Australia: forms, daily checklists, home visits, enrolments and compliance in one place.',
  'Product page for FDC Portal, family day care software made by Artixsoft. Opens with a photo of an educator playing with toddlers, then who it is for, compliance features with laptop and tablet mockups, and a demo request, in charcoal, coral and green.') + header('projects') + f'''<main>
<section class="photo" style="--img:url(img/fdc.jpg)">
  <div class="bgimg" aria-hidden="true"></div><canvas class="net" aria-hidden="true"></canvas>
  <div class="wrap">
    <div class="copy">
      <span class="pill"><i></i>FDC Portal for family day care</span>
      <h1>Run your family day care from <span class="gold">one place.</span></h1>
      <p class="lead" style="margin-top:22px">Records, forms, daily checklists, home visits and compliance for the office, and a simple tablet app for every educator.</p>
      <div class="cta">
        <a class="btn gold-b" href="contact.html#fdc-demo">Ask for a demo</a>
        <a class="btn line" href="#features">See what it does</a>
      </div>
    </div>
  </div>
  <div class="glass"><span class="ic">{CHECK}</span><span>Form signed<small>Filed to the right record</small></span></div>
</section>

<section class="sec" id="features">
  <div class="wrap">
    <div class="head center">
      <h2>Made for everyone in the service</h2>
      <div class="rule"></div>
      <p class="lead center">The office, the educators and the families each get the part they need, all on one database.</p>
    </div>
    <div class="who">
      <article><div class="ic"><svg viewBox="0 0 24 24"><rect x="3" y="4" width="18" height="13" rx="2"/><path d="M8 21h8M12 17v4"/></svg></div><h3>For the office</h3><ul><li>Educator profiles, documents and an expiry register</li><li>Children and families entered once, used everywhere</li><li>Forms made, prefilled, approved and filed</li><li>Home visits with photo reports</li><li>See what's missing, overdue or expiring at a glance</li></ul></article>
      <article><div class="ic"><svg viewBox="0 0 24 24"><rect x="4" y="3" width="16" height="18" rx="2.5"/><path d="M11 18h2"/></svg></div><h3>For educators</h3><ul><li>Start and end of day checklists</li><li>Incidents, medication and excursions</li><li>Forms to sign, sent from the office</li><li>Big text, help videos and voice on every page</li><li>Works on a tablet in the educator's home</li></ul></article>
      <article><div class="ic"><svg viewBox="0 0 24 24"><circle cx="9" cy="8" r="3"/><circle cx="17" cy="9.5" r="2.3"/><path d="M3.5 19c.8-3.2 2.9-5 5.5-5s4.7 1.8 5.5 5M14.5 16.2c.7-1.4 1.6-2.1 2.6-2.1 1.8 0 3 1.3 3.5 3.9"/></svg></div><h3>For families</h3><ul><li>Enrolment completed on their own phone</li><li>Forms signed from a secure link</li><li>No account or password to remember</li><li>A family guide and surveys by QR code</li></ul></article>
    </div>
  </div>
</section>

<section class="sec white">
  <div class="wrap grid2">
    <div>
      <h2>Compliance built in, not bolted on.</h2>
      <div class="rule"></div>
      <p class="lead" style="color:var(--soft)">Designed around the Education and Care Services National Law and Regulations, so every regulated record is made, signed, filed and easy to find when the regulator asks.</p>
      <ul class="feats">
        <li><span><b>Every record in one place:</b> enrolments, checklists, incidents, medication, excursions, visits and drills.</span></li>
        <li><span><b>Personal information protected</b> with two-step sign-in, roles and secure file links.</span></li>
        <li><span><b>Records kept, not lost,</b> with retention rules built in.</span></li>
        <li><span><b>Printable records</b> with your service's details on every page.</span></li>
      </ul>
      <a class="btn dark" href="contact.html#fdc-demo">Ask for a demo</a>
    </div>
    <div class="stage" style="aspect-ratio:1.3" role="img" aria-label="FDC Portal office dashboard on a laptop and the educator app on a tablet">
      <div class="laptop" style="left:0;top:2%;width:86%"><div class="scr"><div>{FDC_OFFICE}</div></div><div class="base"></div></div>
      <div class="tablet" style="right:0;bottom:0;width:50%"><div class="in">{FDC_TABLET}</div></div>
      {float_("left:0;bottom:8%","Reminder sent","End of day checklist")}
    </div>
  </div>
</section>
{CONTACT.replace('Ready to upgrade your digital operations?','See the FDC Portal in action').replace("Tell us about your business and the workflow that eats your week. We'll come back with a plain-English plan.","Tell us about your service and we'll walk you through the portal and how to move your records across.").replace('href="contact.html">Contact us','href="contact.html#fdc-demo">Ask for a demo')}
</main>
''' + FOOTER
open(OUT+'fdc-portal.html','w').write(fdc)

APP_SB = '<div class="sb"><span>9:41</span><span>●●● ▮</span></div>'
def app_tabs(on): return '<div class="tabs">' + ''.join(f'<span class="{"on" if i==on else ""}"><i></i>{t}</span>' for i,t in enumerate(["Shop","Cart","Orders","Account"])) + '</div>'
APP_CAT = f"""<div class="ws-app" aria-hidden="true">{APP_SB}<div class="hd"><b>Shop</b><small>Shop 1 · open until 6 pm</small></div><div class="pad">
<div class="search">Search products</div>
<div class="chips"><span class="on">Spices</span><span>Kitchen</span><span>Beauty</span></div>
<div class="item"><i style="background:#c2562e"></i><div>Berbere spice blend 50 g<small>$4.95 · in stock at Shop 1</small></div><em>+</em></div>
<div class="item"><i style="background:#5b3a29"></i><div>Injera serving tray<small>$47.95 · in stock</small></div><em>+</em></div>
<div class="item"><i style="background:#e7c873"></i><div>Shea butter 100 g<small>$23.95 · Shop 2</small></div><em>+</em></div>
<div class="item"><i style="background:#8a2f45"></i><div>Satin sleep bonnet<small><b class="sale">20% off</b> $11.96 · was $14.95</small></div><em>+</em></div>
</div>{app_tabs(0)}</div>"""
APP_CART = f"""<div class="ws-app" aria-hidden="true">{APP_SB}<div class="hd"><b>Your cart</b><small>3 items</small></div><div class="pad">
<div class="line">Berbere spice blend × 2<b>$9.90</b></div>
<div class="line">Injera serving tray × 1<b>$47.95</b></div>
<div class="line">Satin sleep bonnet × 1<b>$11.96</b></div>
<div class="opt"><span class="on">Pick up at Shop 1<small>Ready in 1 hour</small></span><span>Deliver<small>Tomorrow</small></span></div>
<div class="tot">Total inc GST<b>$69.80</b></div>
<div class="btn-app">Pay $69.80</div>
</div>{app_tabs(1)}</div>"""
APP_TRACK = f"""<div class="ws-app" aria-hidden="true">{APP_SB}<div class="hd"><b>Order R-1042</b><small>Pick up at Shop 1</small></div><div class="pad">
<div class="tl"><span class="d">Paid<small>Receipt sent to your phone</small></span><span class="d">Packed<small>From Shop 1's shelves</small></span><span class="d">Ready to collect<small>Show this screen at the counter</small></span><span>Collected<small>Today, by 6 pm</small></span></div>
<div class="inv"><b>Collection code 4 8 1 7</b><small>Shop 1 · 12 Example Street</small></div>
<div class="btn-app ghost">Buy these again</div>
</div>{app_tabs(2)}</div>"""


TOUR_JS = """<script>{const t=document.querySelector('.tour');if(t){const img=t.querySelector('#tour-img'),im=t.querySelector('#tour-img-m'),nm=t.querySelector('#tour-name'),bs=[...t.querySelectorAll('[role=tab]')];
const pick=b=>{for(const x of bs)x.setAttribute('aria-selected',x===b);img.src='img/tour-'+b.dataset.k+'.png';img.alt='The '+b.textContent+' screen on a computer, with demo data';im.src='img/tour-'+b.dataset.k+'-m.png';im.alt='The '+b.textContent+' screen on a phone, with demo data';nm.textContent=b.textContent;};
bs.forEach((b,i)=>{b.onclick=()=>pick(b);b.onkeydown=e=>{const d=e.key==='ArrowRight'?1:e.key==='ArrowLeft'?-1:0;if(d){const n=bs[(i+d+bs.length)%bs.length];n.focus();pick(n);}};});}}</script>
"""

# ---------------- STOCK AND SALES (warehouse, shops, customer app) ----------------
def feats(items):
    return '<ul class="feats">' + ''.join(f'<li><span><b>{b}</b> {t}</span></li>' for b,t in items) + '</ul>'
def brand(icon, color, name, tag):
    return f'<div class="pbrand">{wsic(icon, color)}{name}<span class="tag">{tag}</span></div>'

FLOW_STOCK = '''<div class="flowcard" role="img" aria-label="Stock moving from the warehouse to Shop 1, and a refused transfer to Shop 2">
<div class="fl"><div class="nd" style="--c:#3d6bff"><b>Warehouse</b><small>120 in stock</small></div><div class="ar"><span>10 in transit</span></div><div class="nd" style="--c:#ff6a3d"><b>Shop 1</b><small>Kitchen, spices, hair</small></div></div>
<div class="ok"><i></i><span><b>Spice blend × 10</b> approved, oldest stock first</span></div>
<div class="no"><i></i><span><b>Hair extensions → Shop 2</b> refused: Shop 2 only sells perfume and cosmetics</span></div>
<div class="led"><b>Ledger</b><p><span>Receipt</span><em class="p">+30</em></p><p><span>Transfer out</span><em class="m">−10</em></p><p><span>Sale, Shop 1</span><em class="m">−2</em></p></div>
</div>'''

FLOW_INV = '''<div class="flowcard tl" role="img" aria-label="An invoice sent to Xero, timing out, retried and matched once">
<p style="--c:#3d6bff"><b>Order shipped</b><small>Invoice created at the same moment</small></p>
<p style="--c:#8b5cf6"><b>Sent to Xero</b><small>With its own one-time key</small></p>
<p style="--c:#f2a516"><b>No reply from Xero</b><small>Tries again in 1, 2, 4, 8, 16 minutes</small></p>
<p style="--c:#12a568"><b>Matched in Xero</b><small>One invoice, never two</small></p>
</div>'''

CLOSE_CARD = '''<div class="flowcard close" role="img" aria-label="End of day count for a register, 50 cents short">
<h5>Shop 2 · end of day</h5>
<div class="nums"><div><small>Counted</small><b>$194.45</b></div><div><small>Expected</small><b>$194.95</b></div><div class="v"><small>Difference</small><b>−$0.50</b></div></div>
<p>The cashier counts first, then sees what was expected.</p>
<div class="pr"><b>Perfume Crazy Sale</b><small>48 hours · Shop 2 · max 2 per sale</small><em>Running</em></div>
</div>'''

ws = head('Stock and sales system for warehouses and shops · Artixsoft',
  'A stock, point of sale and customer ordering app system: one warehouse, several shops, a mobile app for customers and Xero accounting, all on one stock ledger.',
  'Product page for a warehouse, shop and customer ordering app system. Dark hero with a colourful dashboard on a laptop and a till on a tablet, three colour-coded user groups, five coloured workflow steps, a customer app on three phones, and simple illustrated cards for stock, tills, orders, Xero invoicing and end-of-day reports, in charcoal, coral, blue, green and violet.') + header('projects') + f"""<main class="ws">
<section class="proj dark ws-hero">
  <div class="wrap">
    <div class="txt">
      <span class="pill"><i></i>Warehouse, shops and customer app</span>
      <h1 style="margin-top:22px">Stock, tills and customer orders in <span class="gold">one system.</span></h1>
      <p class="lead" style="margin-top:22px">Your warehouse, your shops and your customers' phones, all working from the same stock.</p>
      <div class="cta">
        <a class="btn gold-b" href="contact.html#portal">Ask for a demo</a>
        <a class="btn line" href="#how">See how it works</a>
      </div>
    </div>
    <div class="stage" style="aspect-ratio:1.22" role="img" aria-label="Dashboard on a laptop and the shop till on a tablet">
      <div class="laptop" style="left:0;top:4%;width:88%"><div class="scr"><div>{WS_DASH}</div></div><div class="base"></div></div>
      <div class="tablet port" style="right:0;bottom:0;width:33%"><div class="in">{WS_TILL}</div></div>
    </div>
  </div>
</section>

<section class="sec" id="features">
  <div class="wrap">
    <div class="head center">
      <h2>One system, three kinds of user</h2>
      <div class="rule"></div>
    </div>
    <div class="who">
      <article style="--c:#3d6bff"><div class="ic"><svg viewBox="0 0 24 24">{IC_WH}</svg></div><h3>Warehouse</h3><ul><li>Book in deliveries</li><li>Send stock to shops</li><li>Pick and ship orders</li></ul></article>
      <article style="--c:#ff6a3d"><div class="ic"><svg viewBox="0 0 24 24">{IC_SHOP}</svg></div><h3>Shops</h3><ul><li>Sell with a fast till</li><li>Ask for more stock</li><li>Close the day in minutes</li></ul></article>
      <article style="--c:#12a568"><div class="ic"><svg viewBox="0 0 24 24">{IC_PHONE}</svg></div><h3>Customers</h3><ul><li>Shop from their phone</li><li>Pick up or get delivery</li><li>Track every order</li></ul></article>
    </div>
  </div>
</section>

<section class="sec dark" id="how">
  <div class="wrap">
    <div class="head">
      <h2>How it works</h2>
      <div class="rule"></div>
    </div>
    <div class="steps five">
      <div><h3>Receive</h3><p>Deliveries are booked in at the warehouse.</p></div>
      <div><h3>Transfer</h3><p>Shops get the stock they ask for.</p></div>
      <div><h3>Sell</h3><p>Shops sell at the till, cash or card.</p></div>
      <div><h3>Order</h3><p>Customers order in the app.</p></div>
      <div><h3>Invoice</h3><p>Invoices go to Xero by themselves.</p></div>
    </div>
  </div>
</section>

<section class="proj" id="app" style="background:#e9f8f0">
  <div class="wrap">
    <div class="txt">
      {brand(IC_PHONE, COL['cust'], 'Customer app', 'iPhone and Android')}
      <h2>A shopping app for your customers.</h2>
      {feats([("Live stock","from both shops, so they never order what's gone."),("Pick up in store","or get it delivered."),("Trade customers","see their own prices and order by the box.")])}
    </div>
    <div class="stage" style="aspect-ratio:1.25" role="img" aria-label="The customer shopping app on three phones: products, cart and order tracking">
      <div class="phone" style="left:2%;top:12%;width:31%;rotate:-6deg"><div class="in">{APP_CART}</div></div>
      <div class="phone" style="right:2%;top:12%;width:31%;rotate:6deg"><div class="in">{APP_TRACK}</div></div>
      <div class="phone" style="left:33%;top:0;width:34%;z-index:2"><div class="in">{APP_CAT}</div></div>
    </div>
  </div>
</section>

<section class="proj flip" id="stock" style="background:#edf2ff">
  <div class="wrap">
    <div class="txt">
      {brand(IC_WH, COL['wh'], 'Stock control', 'Warehouse and shops')}
      <h2>Always know what's where.</h2>
      {feats([("Every move is recorded,","with who did it and why."),("Shops only get what they sell:","the rest is refused."),("Oldest stock goes first,","so less goes to waste.")])}
    </div>
    {FLOW_STOCK}
  </div>
</section>

<section class="proj" id="tills" style="background:#fff1ea">
  <div class="wrap">
    <div class="txt">
      {brand(IC_SHOP, COL['shop'], 'Shop till', 'Tablet or desktop')}
      <h2>A till anyone can use.</h2>
      {feats([("Scan and pay,","cash or card."),("Offers apply themselves,","no codes to remember."),("Big discounts","need a supervisor's OK.")])}
    </div>
    <div class="stage" style="aspect-ratio:1.25" role="img" aria-label="The shop till on a tablet">
      <div class="tablet port" style="left:28%;top:0;width:44%"><div class="in">{WS_TILL}</div></div>
    </div>
  </div>
</section>

<section class="proj flip" id="orders" style="background:#f3efff">
  <div class="wrap">
    <div class="txt">
      {brand(IC_INV, COL['acc'], 'Orders and invoices', 'Xero')}
      <h2>From order to invoice, without the typing.</h2>
      {feats([("Orders arrive at one desk,","ready to pick."),("Your own driver for local deliveries,","a courier for interstate."),("Each invoice reaches Xero","exactly once.")])}
    </div>
    <div class="stage ord" style="aspect-ratio:1.2" role="img" aria-label="The warehouse order desk on a tablet, with the steps an invoice takes to Xero">
      <div class="tablet" style="left:0;top:0;width:74%"><div class="in">{WS_ORDERS}</div></div>
      <div class="fw" style="position:absolute;right:0;bottom:0;width:52%">{FLOW_INV}</div>
    </div>
  </div>
</section>

<section class="proj white" id="owner">
  <div class="wrap">
    <div class="txt">
      {brand(IC_CHART, COL['own'], 'For the owner', 'Reports')}
      <h2>See the whole business at a glance.</h2>
      {feats([("Daily takings and margin","for every site."),("End-of-day counts","with any difference flagged."),("Sales and promotions","you can plan ahead.")])}
    </div>
    {CLOSE_CARD}
  </div>
</section>
<section class="sec" id="tour">
  <div class="wrap">
    <div class="head center">
      <h2>Take the tour</h2>
      <div class="rule"></div>
      <p class="lead center">Every screen in the system, on a computer and on a phone. Pick a tab.</p>
    </div>
    <div class="tour">
      <div class="tabs" role="tablist" aria-label="Screens"><button type="button" role="tab" id="t-dashboard" aria-controls="tour-view" aria-selected="true" data-k="dashboard">Dashboard</button><button type="button" role="tab" id="t-till" aria-controls="tour-view" aria-selected="false" data-k="till">Till</button><button type="button" role="tab" id="t-sessions" aria-controls="tour-view" aria-selected="false" data-k="sessions">Sessions</button><button type="button" role="tab" id="t-promotions" aria-controls="tour-view" aria-selected="false" data-k="promotions">Promotions</button><button type="button" role="tab" id="t-orders" aria-controls="tour-view" aria-selected="false" data-k="orders">B2B orders</button><button type="button" role="tab" id="t-stock" aria-controls="tour-view" aria-selected="false" data-k="stock">Stock</button><button type="button" role="tab" id="t-replenishment" aria-controls="tour-view" aria-selected="false" data-k="replenishment">Replenishment</button><button type="button" role="tab" id="t-transfers" aria-controls="tour-view" aria-selected="false" data-k="transfers">Transfers</button><button type="button" role="tab" id="t-receipts" aria-controls="tour-view" aria-selected="false" data-k="receipts">Receipts</button><button type="button" role="tab" id="t-stocktakes" aria-controls="tour-view" aria-selected="false" data-k="stocktakes">Stocktakes</button><button type="button" role="tab" id="t-ledger" aria-controls="tour-view" aria-selected="false" data-k="ledger">Ledger</button><button type="button" role="tab" id="t-expiring" aria-controls="tour-view" aria-selected="false" data-k="expiring">Expiring soon</button><button type="button" role="tab" id="t-products" aria-controls="tour-view" aria-selected="false" data-k="products">Products</button><button type="button" role="tab" id="t-xero" aria-controls="tour-view" aria-selected="false" data-k="xero">Xero</button><button type="button" role="tab" id="t-users" aria-controls="tour-view" aria-selected="false" data-k="users">Users</button><button type="button" role="tab" id="t-audit" aria-controls="tour-view" aria-selected="false" data-k="audit">Audit log</button><button type="button" role="tab" id="t-portal" aria-controls="tour-view" aria-selected="false" data-k="portal">Customer portal</button></div>
      <div class="tview" id="tour-view" role="tabpanel"><div class="browser"><div class="bar"><i></i><i></i><i></i><span id="tour-name">Dashboard</span></div><div class="view"><img id="tour-img" src="img/tour-dashboard.png" alt="The Dashboard screen on a computer, with demo data" width="1280" height="860"></div></div><figure class="tphone"><div class="phone"><div class="in"><img id="tour-img-m" src="img/tour-dashboard-m.png" alt="The Dashboard screen on a phone, with demo data" width="520" height="1125"></div></div><figcaption>On a phone</figcaption></figure></div>
      <p class="note">Real screens with demo data. Every screen works on a computer, a tablet and a phone.</p>
    </div>
  </div>
</section>
{CONTACT.replace('Ready to upgrade your digital operations?','Running a warehouse, shops or a wholesale business?').replace("Tell us about your business and the workflow that eats your week. We'll come back with a plain-English plan.","See the system with your own products, sites and customers.").replace('href="contact.html">Contact us','href="contact.html#portal">Ask for a demo')}
</main>
""" + FOOTER.replace("</body>", TOUR_JS + "</body>")
open(OUT+'stock-and-sales.html','w').write(ws)

open(OUT+'img/favicon.svg','w').write(LOGO.replace(' aria-hidden="true"',' xmlns="http://www.w3.org/2000/svg"'))
print('ok')

OPTS=[("website","A new website"),("portal","A business portal or system"),("automation","Workflows and automation"),("app","A mobile app"),("fdc-demo","An FDC Portal demo"),("other","Something else")]
contact = head('Contact us · Artixsoft',
  'Contact Artixsoft. Fill out your details and one of our team will contact you soon.',
  'Contact page of the Artixsoft website. A photo header, then an enquiry form for name, business, email, phone, what you need and a message, beside a short note on what happens next, in charcoal and coral.') + header('contact') + f'''<main>
<section class="photo short" style="--img:url(img/hero.jpg)">
  <div class="bgimg" aria-hidden="true"></div><canvas class="net" aria-hidden="true"></canvas>
  <div class="wrap">
    <div class="copy">
      <span class="pill"><i></i>Contact us</span>
      <h1>Let's talk about your project.</h1>
      <p class="lead" style="margin-top:22px">Fill out your details and one of our agents will contact you soon.</p>
    </div>
  </div>
</section>

<section class="sec">
  <div class="wrap formgrid">
    <div class="next">
      <h2>What happens next</h2>
      <div class="rule"></div>
      <ol>
        <li><b>We read your message</b><span>A real person on our Brisbane team reviews every enquiry.</span></li>
        <li><b>We get in touch</b><span>One of our agents contacts you to learn how your business runs.</span></li>
        <li><b>You get a plan</b><span>A plain-English plan for your website, system or app, with a price.</span></li>
      </ol>
      <p class="abn">Artixsoft · ABN 36 674 284 023<br>Brisbane, Queensland</p>
    </div>
    <form class="enq" id="enq" action="contact.php" method="post" novalidate>
      <div class="two">
        <label>Your name<input name="name" autocomplete="name" required maxlength="100"></label>
        <label><span>Business name <em>optional</em></span><input name="business" autocomplete="organization" maxlength="120"></label>
      </div>
      <div class="two">
        <label>Email<input name="email" type="email" autocomplete="email" required maxlength="160"></label>
        <label><span>Phone <em>optional</em></span><input name="phone" type="tel" autocomplete="tel" maxlength="40"></label>
      </div>
      <label>What do you need?<select name="topic" id="topic">{''.join(f'<option value="{v}">{t}</option>' for v,t in OPTS)}</select></label>
      <label>Tell us about it<textarea name="message" rows="6" required maxlength="4000" placeholder="What does your business do, and what would you like to fix or build?"></textarea></label>
      <label class="hp" aria-hidden="true">Leave this empty<input name="website" tabindex="-1" autocomplete="off"></label>
      <button class="btn gold-b" type="submit">Send enquiry</button>
      <p class="msg" id="msg" role="status" aria-live="polite"></p>
    </form>
  </div>
</section>
</main>
<script>{{
const f=document.getElementById('enq'),m=document.getElementById('msg'),t=document.getElementById('topic');
const h=location.hash.slice(1);if([...t.options].some(o=>o.value===h))t.value=h;
f.addEventListener('submit',async e=>{{
  e.preventDefault();m.className='msg';
  for(const el of f.querySelectorAll('[required]'))if(!el.value.trim()||(el.type==='email'&&!/^[^@\\s]+@[^@\\s]+\\.[^@\\s]+$/.test(el.value))){{m.textContent='Please fill in your name, a valid email and a short message.';m.classList.add('bad');el.focus();return}}
  if(!/(^|\\.)artixsoft\\.com$/.test(location.hostname)){{m.textContent='This is a preview, so nothing was sent. On artixsoft.com this form sends your enquiry to our team.';m.classList.add('info');return}}
  const b=f.querySelector('button');b.disabled=true;b.textContent='Sending…';
  try{{const r=await fetch('contact.php',{{method:'POST',body:new FormData(f)}});const j=await r.json();
    if(j.ok){{f.reset();m.textContent='Thank you. One of our agents will contact you soon.';m.classList.add('ok')}}
    else{{m.textContent=j.error||'Sorry, something went wrong. Please try again.';m.classList.add('bad')}}}}
  catch{{m.textContent='Sorry, something went wrong. Please try again.';m.classList.add('bad')}}
  b.disabled=false;b.textContent='Send enquiry';
}});
}}</script>
''' + FOOTER
open(OUT+'contact.html','w').write(contact)
print('contact ok')
