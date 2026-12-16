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
fit();const ro=new ResizeObserver(fit);for(const v of document.querySelectorAll('.browser .view'))ro.observe(v)}}</script>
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
<section class="photo" style="--img:url(img/hero.jpg)">
  <div class="wrap">
    <div class="copy">
      <span class="pill"><i></i>Brisbane digital studio</span>
      <h1>Beautiful websites. <span class="gold">Smarter systems.</span> Connected customers.</h1>
      <p class="lead" style="margin-top:22px">We build websites, business portals and mobile apps that take the repetitive work off small businesses, so you can get back to your customers.</p>
      <div class="cta">
        <a class="btn gold-b" href="contact.html">Discuss your project</a>
        <a class="btn line" href="projects.html">See our projects</a>
      </div>
    </div>
  </div>
  <div class="glass two"><span class="ic">{CHECK}</span><span>Booking confirmed<small>Added to the calendar</small></span></div>
  <div class="glass"><span class="ic">{CHECK}</span><span>Reminder sent<small>Automatically, by SMS</small></span></div>
</section>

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
      <h2>One system for a warehouse, two shops and wholesale customers.</h2>
      <p>Stock control, shop tills, a mobile ordering app for customers and Xero invoicing, all on one stock ledger. Piloted by an importer with a central warehouse and two shops.</p>
      <ul class="feats">
        <li><span><b>Every unit tracked</b> through receipts, transfers, sales and counts.</span></li>
        <li><span><b>Fast barcode tills</b> with automatic offers and approved discounts.</span></li>
        <li><span><b>Customers order in a mobile app</b> at their own prices, with backorders.</span></li>
        <li><span><b>Invoices sent to Xero</b> exactly once, with reconciliation.</span></li>
      </ul>
      <a class="btn gold-b" href="stock-and-sales.html">See the system</a>
    </div>
    <div class="stage" style="aspect-ratio:1.22" role="img" aria-label="Owner dashboard on a laptop and the shop till on a tablet">
      <div class="laptop" style="left:0;top:4%;width:88%"><div class="scr"><div><img src="img/ws-dashboard.png" alt=""></div></div><div class="base"></div></div>
      <div class="tablet port" style="right:0;bottom:0;width:34%"><div class="in"><img src="img/ws-tablet-till.png" alt=""></div></div>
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
# ---------------- STOCK AND SALES (warehouse, shops, trade ordering) ----------------
def shot(src, label, style, alt=''):
    return f'<div class="browser" style="position:absolute;{style}"><div class="bar"><i></i><i></i><i></i><span>{label}</span></div><div class="view"><img src="img/{src}" alt="{alt}" loading="lazy"></div></div>'
def tab_port(src, style):
    return f'<div class="tablet port" style="{style}"><div class="in"><img src="img/{src}" alt="" loading="lazy"></div></div>'
def feats(items):
    return '<ul class="feats">' + ''.join(f'<li><span><b>{b}</b> {t}</span></li>' for b,t in items) + '</ul>'

APP_SB = '<div class="sb"><span>9:41</span><span>●●● ▮</span></div>'
def app_tabs(on): return '<div class="tabs">' + ''.join(f'<span class="{"on" if i==on else ""}"><i></i>{t}</span>' for i,t in enumerate(["Shop","Cart","Orders","Account"])) + '</div>'
APP_CAT = f"""<div class="ws-app" aria-hidden="true">{APP_SB}<div class="hd"><b>Kaffa Catering</b><small>Bronze pricing · prices exclude GST</small></div><div class="pad">
<div class="search">Search products</div>
<div class="chips"><span class="on">Spices</span><span>Kitchen</span><span>Coffee</span></div>
<div class="item"><i style="background:#c2562e"></i><div>Berbere spice blend 1 kg<small>Your price $41.20 · was $46.50</small></div><em>+</em></div>
<div class="item"><i style="background:#8a2f45"></i><div>Dried hibiscus 5 kg<small>Your price $83.48</small></div><em>+</em></div>
<div class="item"><i style="background:#5b3a29"></i><div>Injera serving tray<small>Contract price $30.50</small></div><em>+</em></div>
<div class="item"><i style="background:#3f6b3a"></i><div>Coffee ceremony set<small>12+ save 5%</small></div><em>+</em></div>
</div>{app_tabs(0)}</div>"""
APP_CART = f"""<div class="ws-app" aria-hidden="true">{APP_SB}<div class="hd"><b>Your cart</b><small>3 items · delivery Thursday</small></div><div class="pad">
<div class="line">Injera serving tray × 4<b>$122.00</b></div>
<div class="line">Injera tray, red × 4<b>$122.00</b></div>
<div class="line">Dried hibiscus 5 kg × 8<b>$667.84</b></div>
<div class="warn"><b>6 now, 2 on backorder</b>The rest ships when stock arrives. Nothing is invoiced until it ships.</div>
<div class="tot">Total inc GST<b>$936.25</b></div>
<div class="btn-app">Place order</div>
</div>{app_tabs(1)}</div>"""
APP_TRACK = f"""<div class="ws-app" aria-hidden="true">{APP_SB}<div class="hd"><b>Order ORD-000006</b><small>Our driver · local delivery</small></div><div class="pad">
<div class="tl"><span class="d">Submitted<small>At the prices you saw</small></span><span class="d">Approved<small>Stock reserved for you</small></span><span class="d">Dispatched<small>14 of 16 units</small></span><span>Delivered<small>Today, by 3 pm</small></span></div>
<div class="inv"><b>Invoice INV-000004</b><small>$769.30 · in Xero · unpaid</small></div>
<div class="btn-app ghost">Reorder these items</div>
</div>{app_tabs(2)}</div>"""

ws = head('Stock and sales system for warehouses and shops · Artixsoft',
  'A stock, point of sale and customer ordering app system: one warehouse, several shops, a mobile app for customers and Xero accounting, all on one stock ledger.',
  'Product page for a warehouse, shop and customer ordering app system. Dark hero with the owner dashboard on a laptop and the shop till on a tablet, who it is for, a five-step workflow, then a customer ordering app on three phones and feature bands with real screens in browser and tablet mockups, in charcoal, coral and white.') + header('projects') + f"""<main class="ws">
<section class="proj dark ws-hero">
  <div class="wrap">
    <div class="txt">
      <span class="pill"><i></i>Warehouse, shops and customer app</span>
      <h1 style="margin-top:22px">Stock, tills and wholesale orders in <span class="gold">one system.</span></h1>
      <p class="lead" style="margin-top:22px">One system for a central warehouse, its shops and a mobile ordering app for customers: every unit tracked, every sale counted and every invoice sent to Xero.</p>
      <div class="cta">
        <a class="btn gold-b" href="contact.html#portal">Ask for a demo</a>
        <a class="btn line" href="#how">See how it works</a>
      </div>
    </div>
    <div class="stage" style="aspect-ratio:1.22" role="img" aria-label="Owner dashboard on a laptop and the shop till on a tablet">
      <div class="laptop" style="left:0;top:4%;width:88%"><div class="scr"><div><img src="img/ws-dashboard.png" alt=""></div></div><div class="base"></div></div>
      {tab_port('ws-tablet-till.png','right:0;bottom:0;width:34%')}
      {float_("left:2%;bottom:6%","Invoice sent to Xero","Exactly once, even after a timeout")}
    </div>
  </div>
</section>

<section class="sec" id="features">
  <div class="wrap">
    <div class="head center">
      <h2>Made for everyone in the business</h2>
      <div class="rule"></div>
      <p class="lead center">The warehouse, each shop and every customer see only what they need, all on one stock ledger.</p>
    </div>
    <div class="who">
      <article><div class="ic"><svg viewBox="0 0 24 24"><path d="M3 10 12 4l9 6v10H3z"/><path d="M7 20v-6h10v6M7 17h10"/></svg></div><h3>For the warehouse</h3><ul><li>Supplier receipts with lot and expiry</li><li>Transfers to shops, earliest expiry first</li><li>Trade order desk: approve, pick and dispatch</li><li>Stocktakes with blind counts</li><li>A walk-in till for trade sales</li></ul></article>
      <article><div class="ic"><svg viewBox="0 0 24 24"><path d="M4 9h16l-1.5-4h-13z"/><path d="M5 9v11h14V9M9 20v-6h6v6"/></svg></div><h3>For the shops</h3><ul><li>A barcode till for cash and card</li><li>Promotions that apply themselves</li><li>Refunds with supervisor approval</li><li>Restock requests to the warehouse</li><li>Each shop sees only its own stock</li></ul></article>
      <article><div class="ic"><svg viewBox="0 0 24 24"><circle cx="9" cy="20" r="1.5"/><circle cx="17" cy="20" r="1.5"/><path d="M3 4h2.5l2.2 11h10.6L20.5 8H7"/></svg></div><h3>For customers</h3><ul><li>A mobile app with their own prices</li><li>Tier pricing, volume breaks and contract prices</li><li>Backorders shown before they order</li><li>Delivery or pick-up, with live order status</li><li>Invoices and payment status in one place</li></ul></article>
    </div>
  </div>
</section>

<section class="sec dark" id="how">
  <div class="wrap">
    <div class="head">
      <h2>From supplier delivery to a reconciled invoice</h2>
      <div class="rule"></div>
      <p class="lead">Every step writes to the same ledger, so stock, sales and accounts always agree.</p>
    </div>
    <div class="steps five">
      <div><h3>Receive</h3><p>The warehouse books in each delivery with lot and expiry. Every line is a ledger movement that can't be edited.</p></div>
      <div><h3>Transfer</h3><p>Shops request stock. Rules stop items a shop doesn't sell, and the oldest stock leaves first.</p></div>
      <div><h3>Sell</h3><p>Fast tills with cash or card, automatic offers, 5c rounding, approved refunds and a blind close.</p></div>
      <div><h3>Order in the app</h3><p>Customers order from their phone at their prices. Local orders go with our own driver, interstate by courier.</p></div>
      <div><h3>Invoice</h3><p>Each dispatch creates its invoice and sends it to Xero, with safe retries and reconciliation.</p></div>
    </div>
  </div>
</section>

<section class="proj dark" id="app">
  <div class="wrap">
    <div class="txt">
      <div class="pbrand"><span class="m">{WS_MARK}</span>Customer app<span class="tag">iPhone and Android</span></div>
      <h2>Customers order from their phone.</h2>
      <p>Cafes, caterers and grocers browse at their own prices, order in a few taps and follow each order from the warehouse to their door.</p>
      {feats([("Their prices, worked out for them:","tiers, volume breaks and contract prices."),("Backorders up front,","before they place the order."),("Live order status,","from approval to delivery."),("Invoices and payments","synced from Xero.")])}
    </div>
    <div class="stage" style="aspect-ratio:1.25" role="img" aria-label="The customer ordering app on three phones: catalogue, cart and order tracking">
      <div class="phone" style="left:2%;top:12%;width:31%;rotate:-6deg"><div class="in">{APP_CART}</div></div>
      <div class="phone" style="right:2%;top:12%;width:31%;rotate:6deg"><div class="in">{APP_TRACK}</div></div>
      <div class="phone" style="left:33%;top:0;width:34%;z-index:2"><div class="in">{APP_CAT}</div></div>
    </div>
  </div>
</section>

<section class="proj white" id="stock">
  <div class="wrap">
    <div class="txt">
      <div class="pbrand"><span class="m">{WS_MARK}</span>Stock control<span class="tag">Warehouse and shops</span></div>
      <h2>Every unit accounted for.</h2>
      <p>Stock only changes through receipts, transfers, sales, refunds and counts, and every change names the document and the person behind it.</p>
      {feats([("Assortment rules","refuse stock a shop doesn't carry, before anything is written."),("Approved transfers","reserve stock at the warehouse, then track it in transit."),("Lots and expiry dates","so short-dated stock is sold first."),("Stocktakes and blind counts","with variances for a supervisor to review.")])}
    </div>
    <div class="stage" style="aspect-ratio:1.3" role="img" aria-label="A transfer request refused by the assortment rule">
      {shot('ws-transfer.png','Transfers','left:0;top:6%;width:100%')}
      {float_("right:4%;bottom:6%","Transfer refused","Shop 2 doesn't stock hair products")}
    </div>
  </div>
</section>

<section class="proj flip" id="tills">
  <div class="wrap">
    <div class="txt">
      <div class="pbrand"><span class="m">{WS_MARK}</span>Point of sale<span class="tag">Desktop or tablet</span></div>
      <h2>A till your staff learn in minutes.</h2>
      <p>Built for a barcode scanner: one box, scan or type a code, press Enter. It works on a desktop or a tablet behind the counter.</p>
      {feats([("Cash or card,","with GST shown and every total rounded to the nearest 5c."),("Promotions that apply themselves,","from spend-and-save offers to short Crazy Sales."),("Discounts under control:","a supervisor approves anything below the margin floor."),("Blind close","for each register, with the variance shown after the count.")])}
    </div>
    <div class="stage" style="aspect-ratio:1.25" role="img" aria-label="The shop till asking for supervisor approval, and the till on a tablet">
      {shot('ws-discount.png','Shop 1 register','left:0;top:0;width:84%')}
      {tab_port('ws-tablet-till.png','right:0;bottom:0;width:36%')}
    </div>
  </div>
</section>

<section class="proj white" id="trade">
  <div class="wrap">
    <div class="txt">
      <div class="pbrand"><span class="m">{WS_MARK}</span>Order desk<span class="tag">Warehouse</span></div>
      <h2>Every order approved, picked and shipped from one desk.</h2>
      <p>Orders from the app land at the warehouse order desk, on a desktop or a tablet. The same orders are open on the web for customers at a desk.</p>
      {feats([("Stock reserved on approval,","so nothing is sold twice."),("Backorders filled","from the next delivery, or cancelled with a reason."),("Own driver for local orders,","a courier for interstate and long-distance ones."),("Stock leaves the ledger","only when the order ships.")])}
    </div>
    <div class="stage" style="aspect-ratio:1.25" role="img" aria-label="A customer's order on the web, and the warehouse order desk on a tablet">
      {shot('ws-b2b-cart.png','Customer orders on the web','left:0;top:0;width:84%')}
      {tab_port('ws-tablet-orders.png','right:0;bottom:0;width:36%')}
    </div>
  </div>
</section>

<section class="proj dark flip" id="xero">
  <div class="wrap">
    <div class="txt">
      <div class="pbrand"><span class="m">{WS_MARK}</span>Accounting<span class="tag">Xero</span></div>
      <h2>Every invoice reaches Xero, exactly once.</h2>
      <p>When an order ships, its invoice is created and queued in the same step. If Xero is slow or down, the system keeps trying without ever making a duplicate.</p>
      {feats([("Automatic retries","after 1, 2, 4, 8 and 16 minutes."),("One key per invoice,","so a retry can't create a second one."),("Reconciliation","checks every invoice against Xero itself."),("Payments read back","so trade customers see what they owe.")])}
    </div>
    <div class="stage" style="aspect-ratio:1.3" role="img" aria-label="The Xero sync queue showing an invoice sent after a timeout">
      {shot('ws-xero.png','Xero sync','left:0;top:6%;width:100%')}
      {float_("left:4%;bottom:4%","Sent after a timeout","One invoice, one Xero id")}
    </div>
  </div>
</section>

<section class="proj white" id="owner">
  <div class="wrap">
    <div class="txt">
      <div class="pbrand"><span class="m">{WS_MARK}</span>For the owner<span class="tag">Reports and control</span></div>
      <h2>The whole business on one screen.</h2>
      <p>Takings, margin and what is waiting for someone, across every site, with exports for the bookkeeper and a full audit log.</p>
      {feats([("Daily dashboard","by register: sales, refunds, GST, discounts and margin."),("Session reports","with sales by tender and cash variances."),("Campaigns you can test","on any date before they go live."),("Every refusal and approval logged:","who, when and what.")])}
    </div>
    <div class="stage" style="aspect-ratio:1.25" role="img" aria-label="Register session report and a promotion price check">
      {shot('ws-session.png','Sessions','left:0;top:0;width:82%')}
      {shot('ws-promotions.png','Promotions','right:0;bottom:0;width:60%')}
    </div>
  </div>
</section>
{CONTACT.replace('Ready to upgrade your digital operations?','Running a warehouse, shops or a wholesale business?').replace("Tell us about your business and the workflow that eats your week. We'll come back with a plain-English plan.","See the system with your own products, sites and customers.").replace('href="contact.html">Contact us','href="contact.html#portal">Ask for a demo')}
</main>
""" + FOOTER
open(OUT+'stock-and-sales.html','w').write(ws)
open(OUT+'img/favicon.svg','w').write(LOGO.replace(' aria-hidden="true"',' xmlns="http://www.w3.org/2000/svg"'))
print('ok')

OPTS=[("website","A new website"),("portal","A business portal or system"),("automation","Workflows and automation"),("app","A mobile app"),("fdc-demo","An FDC Portal demo"),("other","Something else")]
contact = head('Contact us · Artixsoft',
  'Contact Artixsoft. Fill out your details and one of our team will contact you soon.',
  'Contact page of the Artixsoft website. A photo header, then an enquiry form for name, business, email, phone, what you need and a message, beside a short note on what happens next, in charcoal and coral.') + header('contact') + f'''<main>
<section class="photo short" style="--img:url(img/hero.jpg)">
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
