#!/usr/bin/env python3
"""Builds the static Zora Growth site.
Copy and data live in scripts/content.py. Layout lives here.
Run: python3 scripts/build.py"""
import json, os, random, re, html, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content import *  # noqa
from industry_extra import IND_EXTRA  # noqa
from claim import btn_claim, offer_chip, claim_form, claim_modal  # noqa

PAGES = []

def btn_wa(label="Get my free preview", text=None, cls="btn btn--wa btn--lg"):
    return f'<a class="{cls}" href="{wa(text) if text else wa()}" target="_blank" rel="noopener">{WA_SVG}{label}</a>'
def btn_call(cls="btn btn--line btn--lg"):
    return f'<a class="{cls}" href="tel:+{WA_NUM}">{ic("phone")}Call {PHONE_TXT}</a>'
def check():
    return ic("check")
def slot(stop=None, cls=""):
    s = f' data-stop="{stop}"' if stop is not None else ""
    return f'<span class="slot {cls}"{s} aria-hidden="true">{pin()}</span>'

VIDS = {
 "plan": ("What ₹999 gets you", "49 sec", "Everything in the plan, in under a minute."),
 "website": ("Why your business needs a website", "53 sec", "How customers choose a business today, and where you lose them."),
 "maps": ("How Google Maps ranking works", "60 sec", "Relevance, distance and prominence, explained simply."),
 "mistakes": ("5 mistakes businesses make online", "46 sec", "Small fixes that stop customers walking away."),
}
def vthumb(k, cls="vthumb"):
    t, d, _ = VIDS[k]
    return f'<button class="{cls}" type="button" data-video="{k}" data-title="{t}"><span class="vthumb__img"><img src="/videos/{k}.jpg" alt="" loading="lazy"><span class="vplay-ic">{ic("play")}</span><span class="vdur">{d}</span></span><b>{t}</b></button>'

def video_block(k, eyebrow="Watch", cls=""):
    t, d, sub = VIDS[k]
    return f"""<section class="section--s {cls}"><div class="wrap vblock">
  <div><span class="eyebrow">{eyebrow} · {d}</span><h2 class="d3 mt-s" data-split>{t}</h2><p class="lead mt-s" data-reveal>{sub}</p><div class="btns mt-m"><button class="btn btn--lg" type="button" data-video="{k}" data-title="{t}">{ic("play")}Watch now</button><a class="link" href="/learn">All videos <span>→</span></a></div></div>
  <div data-reveal>{vthumb(k)}</div>
</div></section>"""

def vmodal():
    return '<div class="vmodal" hidden><div class="vmodal__bg" data-vclose></div><div class="vmodal__in"><button class="vmodal__x" type="button" data-vclose aria-label="Close video">×</button><video controls playsinline preload="none"></video><p class="vmodal__t"></p></div></div>'

# ------------------------------------------------------------------ shell
def header(active=""):
    svc = "".join(f'<a href="/services/{s}"><i>{ic(i)}</i>{n}</a>' for s, n, i in SERVICES)
    ind = "".join(f'<a href="/industries/{s}"><i>{ic(i)}</i>{n}</a>' for s, n, i in INDUSTRIES)
    cur = lambda k: ' aria-current="page"' if k == active else ""
    m_svc = "".join(f'<a href="/services/{s}">{n}</a>' for s, n, _ in SERVICES)
    m_ind = "".join(f'<a href="/industries/{s}">{n}</a>' for s, n, _ in INDUSTRIES)
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="hdr">
  <div class="wrap hdr__in">
    {logo()}
    <nav class="nav" aria-label="Main">
      <div class="nav__drop"><button type="button" aria-haspopup="true">Services</button><div class="nav__menu">{svc}<a href="/services"><i>{ic("arrow")}</i>All services</a></div></div>
      <div class="nav__drop"><button type="button" aria-haspopup="true">Industries</button><div class="nav__menu">{ind}<a href="/industries"><i>{ic("arrow")}</i>All industries</a></div></div>
      <a href="/pricing"{cur("pricing")}>Pricing</a>
      <a href="/how-it-works"{cur("how")}>How it works</a>
      <a href="/learn"{cur("learn")}>Learn</a>
      <a href="/guides"{cur("guides")}>Guides</a>
      <a href="/about"{cur("about")}>About</a>
    </nav>
    <a class="btn btn--claim hdr__cta" href="/contact#claim" data-claim>Claim offer</a>
    <button class="burger" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="mnav"><span></span><span></span></button>
  </div>
</header>
<div class="mnav" id="mnav">
  <a href="/">Home</a><a href="/pricing">Pricing</a><a href="/how-it-works">How it works</a><a href="/learn">Learn</a><a href="/guides">Guides</a><a href="/about">About</a><a href="/contact">Contact</a>
  <small>Services</small><div class="sub">{m_svc}</div>
  <small>Industries</small><div class="sub">{m_ind}</div>
  <div class="btns">{btn_wa("WhatsApp us", cls="btn btn--wa")}<a class="btn btn--line" href="tel:+{WA_NUM}">{ic("phone")}Call us</a></div>
</div>'''

def footer():
    svc = "".join(f'<li><a href="/services/{s}">{n}</a></li>' for s, n, _ in SERVICES)
    ind = "".join(f'<li><a href="/industries/{s}">{n}</a></li>' for s, n, _ in INDUSTRIES)
    return f'''<footer class="ftr">
  <div class="wrap">
    <div class="ftr__top">
      <div class="ftr__brand">{logo()}<p class="ftr__tag">{TAGLINE} Website, Google, SEO, AI search and creatives for businesses and professionals across India, for ₹999 a month.</p>
        <div class="ftr__so"><a class="ftr__ig" href="{INSTAGRAM}" target="_blank" rel="noopener" aria-label="Zora Growth on Instagram">{IG_SVG}<span>Instagram</span></a><a class="ftr__ig" href="{FACEBOOK}" target="_blank" rel="noopener" aria-label="Zora Growth on Facebook">{FB_SVG}<span>Facebook</span></a><a class="ftr__ig" href="{THREADS}" target="_blank" rel="noopener" aria-label="Zora Growth on Threads">{TH_SVG}<span>Threads</span></a><a class="ftr__ig" href="{PINTEREST}" target="_blank" rel="noopener" aria-label="Zora Growth on Pinterest">{PN_SVG}<span>Pinterest</span></a><a class="ftr__ig" href="{X_URL}" target="_blank" rel="noopener" aria-label="Zora Growth on X">{X_SVG}<span>X</span></a></div>
        <div class="ftr__m">{btn_claim()}<div class="ftr__ct"><a href="{wa()}" target="_blank" rel="noopener" aria-label="WhatsApp">{WA_SVG}<span>WhatsApp</span></a><a href="tel:+{WA_NUM}" aria-label="Call">{ic("phone")}<span>Call</span></a><a href="mailto:{EMAIL}" aria-label="Email">{ic("mail")}<span>Email</span></a></div></div></div>
      <details class="ftr__col" open><summary><h4>Services</h4></summary><ul>{svc}<li><a href="/pricing">Pricing</a></li></ul></details>
      <details class="ftr__col" open><summary><h4>Industries</h4></summary><ul>{ind}</ul></details>
      <details class="ftr__col" open><summary><h4>Company</h4></summary><ul><li><a href="/about">About</a></li><li><a href="/how-it-works">How it works</a></li><li><a href="/learn">Learn videos</a></li><li><a href="/guides">Blog and guides</a></li><li><a href="/surat">Website design in Surat</a></li><li><a href="/contact">Contact</a></li><li><a href="tel:+{WA_NUM}">{PHONE_TXT}</a></li><li><a href="mailto:{EMAIL}">{EMAIL}</a></li></ul></details>
    </div>
    <div class="ftr__bot"><span>© 2026 Zora Growth</span><span><a href="/terms">Terms</a> &nbsp;·&nbsp; <a href="/privacy">Privacy</a></span></div>
  </div>
</footer>
{vmodal()}{claim_modal()}
<a class="fab" href="{wa()}" target="_blank" rel="noopener" aria-label="Chat with Zora Growth on WhatsApp">{WA_SVG}</a>'''

def gtm_head():
    v = f'<meta name="google-site-verification" content="{GSC_VERIFY}">\n' if GSC_VERIFY else ""
    if not GTM_ID:
        return v
    return v + f"""<script>(function(w,d,s,l,i){{w[l]=w[l]||[];w[l].push({{'gtm.start':new Date().getTime(),event:'gtm.js'}});var f=d.getElementsByTagName(s)[0],j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src='https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);}})(window,document,'script','dataLayer','{GTM_ID}');</script>
"""

def gtm_body():
    if not GTM_ID:
        return ""
    return f'<noscript><iframe src="https://www.googletagmanager.com/ns.html?id={GTM_ID}" height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>\n'

def page(path, title, desc, body, active="", ld=None, loader=True, tpin=False, noindex=False, og_type="website"):
    canonical = SITE + path
    graph = [ORG] + (ld or [])
    if path != "/":
        crumbs = [{"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"}]
        acc = ""
        for i, p in enumerate(path.strip("/").split("/")):
            acc += "/" + p
            crumbs.append({"@type": "ListItem", "position": i + 2, "name": p.replace("-", " ").title(), "item": SITE + acc})
        graph.append({"@type": "BreadcrumbList", "itemListElement": crumbs})
    ldjson = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False)
    loader_html = ""
    if loader:
        letters = "".join(f"<span>{c}</span>" for c in "GROWTH")
        loader_html = f'<div class="loader" aria-hidden="true"><span class="logo"><span class="logo__word"><span>z</span>{pin()}<span>ra</span></span><span class="logo__tag">{letters}</span></span></div>'
    tp = f'<div class="tpin" aria-hidden="true">{pin()}</div>' if tpin else ""
    doc = f'''<!doctype html>
<html lang="en-IN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
{gtm_head()}<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{canonical}">
{'<meta name="robots" content="noindex, follow">' if noindex else '<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">'}
<meta name="theme-color" content="#FFFFFF">
<meta property="og:type" content="{og_type}">
<meta property="og:locale" content="en_IN">
<meta property="og:image" content="{SITE}/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Zora Growth: Get found on Google. Get more customers. ₹999 a month.">
<meta property="og:site_name" content="Zora Growth">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{canonical}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{html.escape(title)}">
<meta name="twitter:description" content="{html.escape(desc)}">
<meta name="twitter:image" content="{SITE}/og.jpg">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/icon-192.png" type="image/png" sizes="192x192">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Poppins:wght@600;700;800&display=swap">
<link rel="stylesheet" href="/assets/vendor/lenis.css">
<link rel="stylesheet" href="/assets/site.css?v={V}">
<script>(function(d){{var c=d.documentElement.classList;c.add("js");try{{if(sessionStorage.getItem("zg-seen")||window.matchMedia("(prefers-reduced-motion: reduce)").matches)c.add("no-loader")}}catch(e){{}}}})(document);</script>
<script type="application/ld+json">{ldjson}</script>
</head>
<body>
{gtm_body()}{loader_html}
{header(active)}
{tp}
<main id="main">
{body}
</main>
{footer()}
<script src="/assets/vendor/gsap.min.js" defer></script>
<script src="/assets/vendor/ScrollTrigger.min.js" defer></script>
<script src="/assets/vendor/lenis.min.js" defer></script>
<script src="/assets/site.js?v={V}" defer></script>
</body>
</html>
'''
    out = os.path.join(ROOT, "index.html" if path == "/" else path.strip("/") + ".html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w", encoding="utf-8").write(doc)
    PAGES.append(path)

# ------------------------------------------------------------------ blocks
def faq_block(items, title="Questions, answered.", cls=""):
    qs = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in items)
    return f'''<section class="section {cls}"><div class="wrap">
  <div class="center"><span class="eyebrow">FAQ</span><h2 class="d3 mt-s" data-split>{title}</h2></div>
  <div class="faq" data-stagger>{qs}</div></div></section>'''

def final(stop=None, title="See your website before you pay a rupee.", sub="Send us your business name on WhatsApp. We build a free preview. You only pay if you love it."):
    cls = "" if stop is not None else " final--s"
    return f'''<section class="section final paper{cls}" data-scene><div class="wrap">
  {slot(stop)}
  <h2 class="d2" data-split>{title}</h2>
  <p class="lead">{sub}</p>
  <div class="btns">{btn_claim()}{btn_call()}</div>
  <p class="note-s mt-s">Limited time: ₹999 a month · No lock-in · Domain in your name</p>
</div></section>'''

def fcard(icon, t, s, cls):
    return f'<div class="float-card {cls}"><span class="fi">{ic(icon) if icon != "wa" else WA_SVG}</span><span><b>{t}</b><small>{s}</small></span></div>'

def scene(icon, c1, c2):
    return f'''<div class="scene">
  <span class="scene__orb" style="width:16%;aspect-ratio:1;left:10%;top:12%"></span>
  <span class="scene__orb" style="width:9%;aspect-ratio:1;right:12%;bottom:14%"></span>
  <div class="scene__tile">{ic(icon)}</div>
  {slot()}
  {fcard(*c1, "fc1")}{fcard(*c2, "fc2")}
</div>'''

def phero(crumbs, eyebrow, h1, lead, icon, c1, c2, buttons=True, vis=None):
    cr = " / ".join(f'<a href="{u}">{n}</a>' if u else f"<span>{n}</span>" for n, u in crumbs)
    b = f'<div class="btns" data-hero-fade>{btn_claim()}{btn_wa("WhatsApp us", cls="btn btn--line btn--lg")}</div>' if buttons else ""
    return f'''<section class="phero" data-hero>
  <div class="wrap phero__grid">
    <div>
      <nav class="crumbs" aria-label="Breadcrumb" data-hero-fade>{cr}</nav>
      {offer_chip()}
      <span class="eyebrow" data-hero-fade>{eyebrow}</span>
      <h1 class="mt-s" data-hero-split>{h1}</h1>
      <p class="lead" data-hero-fade>{lead}</p>
      {b}
    </div>
    <div class="phero__vis">{vis or scene(icon, c1, c2)}</div>
  </div>
</section>'''

def phero_c(crumbs, eyebrow, h1, lead, buttons=True, offer=True):
    bb = f'<div class="btns btns--c" data-hero-fade>{btn_claim()}{btn_wa("WhatsApp us", cls="btn btn--line btn--lg")}</div>' if buttons else ""
    cr = " / ".join(f'<a href="{u}">{n}</a>' if u else f"<span>{n}</span>" for n, u in crumbs)
    return f'''<section class="phero phero--c" data-hero><div class="wrap">
  <nav class="crumbs" aria-label="Breadcrumb" data-hero-fade>{cr}</nav>
  {offer_chip() if offer else ""}
  <span class="eyebrow" data-hero-fade>{eyebrow}</span>
  <h1 class="mt-s" data-hero-split>{h1}</h1>
  <p class="lead" data-hero-fade>{lead}</p>
  {bb}
</div></section>'''

def ticks(items, cls="ticks"):
    c = f' class="{cls}"' if cls else ""
    return f'<ul{c}>' + "".join(f"<li>{check()}<span>{t}</span></li>" for t in items) + "</ul>"

def plans(full=False):
    inc = ([t for _, t, _ in INCLUDED] + ["Enquiry form and Google Maps"]) if full else ["Everything included", "Price locked while active", "Free preview before you pay"]
    m = ticks(inc + ["No lock-in"], "")
    y = ticks(inc + ["Setup fee waived"], "")
    return f'''<div class="priceline" data-stagger>
  <div class="plan"><h3>Monthly</h3><div class="plan__p">₹999<small>/month</small></div><p class="plan__sub">+ ₹1,499 one-time setup</p>{m}{btn_wa("Start monthly", "Hi Zora Growth, I want the monthly plan. Please build my free preview.", "btn btn--line btn--lg")}</div>
  <div class="plan plan--hot"><span class="plan__tag">Save ₹3,488</span><h3>Yearly</h3><div class="plan__p">₹9,999<small>/year</small></div><p class="plan__sub">Setup fee waived. About ₹833 a month.</p>{y}{btn_wa("Start yearly", "Hi Zora Growth, I want the yearly plan. Please build my free preview.", "btn btn--wa btn--lg")}</div>
</div>'''

def how_story(title="See it first. Pay only if you like it.", cls=""):
    items = "".join(f'<li class="hs__step{" on" if i == 0 else ""}"><span class="hs__n">0{i + 1}</span><div><h3>{t}</h3><p>{d}</p><span class="hs__tag">{tag}</span></div></li>' for i, (t, d, tag) in enumerate(STEPS))
    screens = f"""
<div class="hscr hscr--wa on">
  <div class="wa-top"><span class="wa-av">{pin(fill="#fff")}</span><span><b>Zora Growth</b><small>online</small></span></div>
  <div class="wa-body">
    <div class="bub me">Hi, I run Glow Salon in Adajan. Can you make my website?</div>
    <div class="bub">Of course. Send your logo and a few photos, we'll do the rest.</div>
    <div class="bub me img"><i></i><i></i><i></i></div>
    <div class="bub">Got it. Your preview will be ready soon.</div>
  </div>
</div>
<div class="hscr">
  <div class="pv-url">{ic("lock")}preview.zoragrowth.com/glow-salon</div>
  <div class="pv-site"><span class="pv-badge">Free preview</span><b class="pv-brand"><i></i>Glow Salon</b><h5>Look your best, every single day.</h5><div class="pv-art"></div><div class="pv-btns"><span>Call now</span><span class="g">WhatsApp</span></div></div>
  <div class="bub me float">Looks great! Can we change the photo?</div>
</div>
<div class="hscr">
  <div class="pv-url live">{ic("lock")}glowsalon.in</div>
  <div class="pv-site"><b class="pv-brand"><i></i>Glow Salon</b><h5>Look your best, every single day.</h5><div class="pv-art"></div><div class="pv-btns"><span>Call now</span><span class="g">WhatsApp</span></div></div>
  <div class="live-chip">{ic("check")}<span><b>Your website is live</b><small>On your own domain</small></span></div>
</div>
<div class="hscr">
  <div class="gr-h"><b>This month</b><small>Done for you</small></div>
  <div class="gr-list">
    <div>{ic("blog")}<span><b>Bridal makeup packages in Surat</b><small>Blog posted</small></span></div>
    <div>{ic("blog")}<span><b>Hair spa vs keratin: which one?</b><small>Blog posted</small></span></div>
    <div>{ic("image")}<span><b>Festival offer post designed</b><small>Creative ready</small></span></div>
    <div>{ic("image")}<span><b>5-star review post designed</b><small>Creative ready</small></span></div>
    <div>{ic("edit")}<span><b>New price list updated</b><small>Edit done</small></span></div>
    <div>{ic("pin")}<span><b>Google profile photos added</b><small>Updated</small></span></div>
  </div>
</div>"""
    return f"""<section class="hs {cls}" data-hs><div class="wrap hs__grid">
  <div class="hs__left">
    <span class="eyebrow">How it works</span>
    <h2 class="hs__title" data-split>{title}</h2>
    <ol class="hs__steps">{items}</ol>
    <div class="hs__bar"><i></i></div>
  </div>
  <div class="hs__right"><div class="hphone"><div class="hphone__scr"><span class="phone3d__island"></span>{screens}</div></div></div>
</div></section>"""

def steps_block():
    return '<div class="steps">' + "".join(f'<div class="step"><span>0{i + 1}</span><h3>{t}</h3><p>{d}</p></div>' for i, (t, d, _) in enumerate(STEPS)) + "</div>"

# ------------------------------------------------------------------ home
def map_svg():
    rnd = random.Random(11)
    p = ['<svg class="mapsvg" viewBox="0 0 600 545" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><rect width="600" height="545" fill="#F1EFEA"/>',
         '<path d="M420 0 C 470 120, 560 160, 600 150 L600 0Z" fill="#DCE8F5"/>']
    for gx in range(0, 600, 92):
        for gy in range(0, 545, 86):
            if rnd.random() < 0.82:
                p.append(f'<rect x="{gx + 12}" y="{gy + 12}" width="{68 + rnd.randint(-8, 4)}" height="{62 + rnd.randint(-8, 4)}" rx="10" fill="#FFFFFF"/>')
    p.append('<rect x="30" y="340" width="160" height="120" rx="18" fill="#DCEFD8"/>')
    p.append('<path d="M-10 300 C 150 250, 300 330, 610 230" stroke="#FFFFFF" stroke-width="22" fill="none"/>')
    p.append('<path d="M-10 300 C 150 250, 300 330, 610 230" stroke="#E2DEF6" stroke-width="12" fill="none"/>')
    p.append('<path d="M250 -10 C 280 200, 340 330, 330 560" stroke="#FFFFFF" stroke-width="16" fill="none"/>')
    p.append('</svg>')
    dots = "".join(f'<span class="mdot" style="left:{x}%;top:{y}%"></span>' for x, y in [(18, 22), (30, 60), (74, 30), (82, 66), (40, 80), (64, 78), (12, 48), (88, 16)])
    return "".join(p) + dots

ROT = json.dumps([
 {"nm": "Smile Dental Clinic", "h": "Gentle care for your whole family.", "p": "Check-ups, braces and root canals. Book on WhatsApp in a minute.", "c": "#0E7C86", "bg": "#F2FBFB", "g": "linear-gradient(150deg,#7FD6D9,#0E7C86)", "i": I["clinic"], "q": "Is a check-up slot free today?"},
 {"nm": "Glow Salon", "h": "Look your best, every single day.", "p": "Hair, skin and bridal packages. See prices and book on WhatsApp.", "c": "#B0306A", "bg": "#FFF5F9", "g": "linear-gradient(150deg,#F7B5D0,#B0306A)", "i": I["scissors"], "q": "Any bridal slots this Sunday?"},
 {"nm": "Iron Core Gym", "h": "Get stronger, one month at a time.", "p": "Plans, trainers and a free trial. Message us to book yours.", "c": "#1D1D1F", "bg": "#F6F6F8", "g": "linear-gradient(150deg,#9A9AA6,#1D1D1F)", "i": I["dumbbell"], "q": "Can I book a free trial?"},
 {"nm": "City Mobile Store", "h": "Latest phones. Best prices.", "p": "All brands, EMI options and quick repairs. Check stock on WhatsApp.", "c": "#2A5BD7", "bg": "#F4F7FF", "g": "linear-gradient(150deg,#A9C2FF,#2A5BD7)", "i": I["bag"], "q": "Is the new iPhone in stock?"},
 {"nm": "Shah & Associates, CA", "h": "Taxes, GST and audits, sorted.", "p": "Income tax, GST filing, company registration and audits. Ask us on WhatsApp.", "c": "#14532D", "bg": "#F3F8F4", "g": "linear-gradient(150deg,#9FD3AE,#14532D)", "i": I["calc"], "q": "Can you file my GST return this month?"},
]).replace("'", "&#39;")

def bento():
    D = {t: d for _, t, d in INCLUDED}
    def head(icon, t, d):
        return f'<div class="bx__ic">{ic(icon)}</div><h3>{t}</h3><p>{d}</p>'
    web = f"""<div class="bx bx--web"><div class="bx__txt">{head("web", "Custom website", D["Custom website"])}</div>
  <div class="bv-web" aria-hidden="true"><div class="bv-bar"><i></i><i></i><i></i><span>{ic("lock")}yourbusiness.in</span></div>
    <div class="bv-body"><div><b class="bv-l w70"></b><b class="bv-l w50"></b><b class="bv-s w80"></b><b class="bv-s w60"></b><span class="bv-btns"><em></em><em class="g"></em></span></div><div class="bv-img"></div></div>
    <span class="bv-mob"><span></span><b></b><b class="s"></b><em></em></span></div></div>"""
    gbp = f"""<div class="bx bx--gbp"><div class="bx__txt">{head("pin", "Google Business Profile", D["Google Business Profile"])}</div>
  <div class="bv-map" aria-hidden="true"><span class="bv-ring"></span><span class="bv-pin">{pin()}</span><span class="bv-card"><b>Your business</b><span class="stars">★★★★★</span> 4.8 · Open now</span></div></div>"""
    seo = f"""<div class="bx bx--seo"><div class="bx__txt">{head("seo", "SEO and AI search", D["SEO and AI search"])}</div>
  <div class="bv-rank" aria-hidden="true"><div class="bv-q">{ic("seo")}clinic near me</div>
    <div class="bv-r you"><span>1</span><b>Your business</b><em>{ic("arrow")}</em></div><div class="bv-r"><span>2</span><b></b></div><div class="bv-ai">{ic("spark")}<span>Also ready for <b>ChatGPT</b>, <b>Gemini</b> and <b>AI Overviews</b></span></div></div></div>"""
    blogs = f"""<div class="bx bx--blog"><div class="bx__txt">{head("blog", "4 SEO blogs a month", D["4 SEO blogs a month"])}</div>
  <div class="bv-stack" aria-hidden="true"><div><small>Blog</small><b>Best time to book a bridal package</b></div><div><small>Blog</small><b>Braces vs aligners: which is right?</b></div><div><small>Blog</small><b>How often to service your AC</b></div></div></div>"""
    cre = f"""<div class="bx bx--cre"><div class="bx__txt">{head("image", "4 marketing creatives a month", D["4 marketing creatives a month"])}</div>
  <div class="bv-posts" aria-hidden="true"><span class="p1"><b>Diwali<br>Offer</b><em>20% off</em></span><span class="p2"><i class="stars">★★★★★</i><b>"Best in town"</b></span><span class="p3"><b>New<br>arrivals</b></span></div></div>"""
    small = "".join(f'<div class="bx bx--sm">{head(i, t, d)}</div>' for i, t, d in INCLUDED if t in ("Domain in your name", "Hosting and SSL", "2 edits every month", "Call and WhatsApp buttons"))
    return f'<div class="bento" data-stagger>{web}{gbp}{seo}{blogs}{cre}{small}</div>'

def home():
    inc = "".join(f'<div>{ic(i)}<h3>{t}</h3><p>{d}</p></div>' for i, t, d in INCLUDED)
    faqs = [
     ("Is it really ₹999 a month for everything?", "Yes. Website, domain, hosting, SSL, Google Business Profile, SEO and AI search (GEO, AEO, AIO), 4 blogs a month, 4 marketing creatives a month and 2 edits a month. There's a one-time ₹1,499 setup fee on the monthly plan. Pay yearly at ₹9,999 and setup is free."),
     ("Do I pay before I see anything?", "No. We build a free preview first. You only pay when you're happy and want it live."),
     ("Is there a lock-in?", "No lock-in on the monthly plan."),
     ("Who owns the domain?", "You do. It's registered in your name from day one."),
     ("Will you get me to number one on Google?", "Nobody honest can promise rankings. We set up everything Google looks for and keep adding fresh content every month."),
     ("Is GST extra?", "No. The prices you see are final."),
    ]
    gitems = [("Care Dental", "3.9 ★ · 2.4 km", 0, 1), ("City Tooth Centre", "4.1 ★ · 3.1 km", 1, 2), ("Dr. Mehta Clinic", "No website · 2.8 km", 2, 3)]
    gl = "".join(f'<div class="gitem" data-from="{a}" data-to="{b}"><i></i><span><b>{n}</b><small>{s}</small></span></div>' for n, s, a, b in gitems)
    gl += f'<div class="gitem gitem--you" data-from="3" data-to="0"><i>{slot(2)}</i><span><b>Your clinic</b><small><span class="stars">★★★★★</span> 4.8 · Open now</small></span><span class="tag">Website</span></div>'
    body = f'''
<section class="hero hero--c" data-hero data-scene>
  <div class="wrap hero__center">
    {offer_chip()}
    <h1 data-hero-split>Get f<span class="sr-only">o</span>{slot(0)}und on Google. <span class="l2">Get more customers.</span></h1>
    <p class="lead" data-hero-fade>Website, Google Maps, SEO and AI search, plus 4 blogs and 4 creatives every month. All for <b>₹999 a month</b>. We build it free first, and you pay only if you love it.</p>
    <div class="btns" data-hero-fade>{btn_claim()}<a class="btn btn--line btn--lg" href="#story">See how it works</a></div>
    <div class="hero__meta" data-hero-fade><span>{check()}Free preview, no advance</span><span>{check()}No lock-in</span><span>{check()}Domain and hosting included</span></div>
  </div>
  <div class="wrap"><div class="hstage" data-rotate='{ROT}' data-hero-fade>
    <div class="obj browser3d hb">
      <div class="bbar"><i></i><i></i><i></i><div class="burl">{ic("lock")}yourbusiness.in</div></div>
      <div class="bsite">
        <div class="bsite__nav"><b><i></i><em class="rot-nm">Smile Dental Clinic</em></b><span><span>Services</span><span>About</span><span>Reviews</span><span>Contact</span></span></div>
        <div class="bcopy"><h4 class="rot-h">Gentle care for your whole family.</h4><p class="rot-p">Check-ups, braces and root canals. Book on WhatsApp in a minute.</p><div class="bbtns"><span>Call now</span><span class="g">WhatsApp</span></div></div>
        <div class="bart rot-art">{ic("clinic")}</div>
        <div class="bstats"><div><b>4.8 ★</b>Google rating</div><div><b>Open now</b>till 10 pm</div><div><b>1.2 km</b>from you</div></div>
      </div>
    </div>
    <div class="gphone" aria-hidden="true"><div class="gphone__s">
      <div class="gq">{ic("seo")}<span>best near me</span></div>
      <div class="gmap"><span class="gmap__pin">{pin()}</span></div>
      <div class="gres"><b class="rot-nm">Smile Dental Clinic</b><small><span class="stars">★★★★★</span> 4.8 · Open now</small><span class="gres__b"><em>Call</em><em>Website</em><em>Directions</em></span></div>
      <div class="gres gres--dim"><b></b><small></small></div>
    </div></div>
    {fcard("phone", "Incoming call", "From Google · just now", "call-toast")}
    {fcard("wa", "New WhatsApp enquiry", "Is a check-up slot free today?", "wa-toast late")}
  </div></div>
</section>

<section class="section" id="story" data-scene><div class="wrap chapter">
  <div>
    <span class="chapter__n">01 · Google Maps</span>
    <h2 class="d2" data-split>Show up when people search for what you do.</h2>
    <p class="lead" data-reveal>We set up and optimise your Google Business Profile, so you appear on the map with your photos, timings and reviews.</p>
    {ticks(["Profile created or fixed", "Right categories, photos and hours", "Linked to your new website"], "")}
  </div>
  <div class="chapter__vis"><div class="vis-wrap">
    <div class="obj map3d">{map_svg()}<span class="ring"></span><span class="ring"></span>{slot(1)}</div>
    {fcard("star", "Your business", "★★★★★ 4.8 · Open now", "map-card")}
    {fcard("pin", "Directions requested", "1.2 km away · just now", "map-card2 late")}
  </div></div>
</div></section>

<section class="section paper" data-scene><div class="wrap chapter chapter--rev">
  <div>
    <span class="chapter__n">02 · Google Search</span>
    <h2 class="d2" data-split>Be the first business they see.</h2>
    <p class="lead" data-reveal>A proper website, clean SEO and 4 fresh blogs every month give Google, and AI tools like ChatGPT, every reason to show you when it matters.</p>
    {ticks(["SEO setup and Google indexing", "Ready for ChatGPT, Gemini and Google AI answers", "4 SEO blogs written and posted monthly", "Local keywords for your area"], "")}
  </div>
  <div class="chapter__vis"><div class="phone3d"><div class="phone3d__scr"><span class="phone3d__island"></span>
    <div class="gbar">{ic("seo")}<span class="q" data-q="dentist near me">dentist near me</span></div>
    <div class="glabel">Top results</div>
    <div class="glist">{gl}</div>
  </div></div></div>
</div></section>

<section class="section" data-scene><div class="wrap chapter">
  <div>
    <span class="chapter__n">03 · Your website</span>
    <h2 class="d2" data-split>A website that makes the phone ring.</h2>
    <p class="lead" data-reveal>Custom designed, fast on every phone, with one-tap call and WhatsApp on every page. We write it, host it and keep it updated.</p>
    {ticks(["All the pages you need", "Domain in your name, hosting and SSL", "2 edits every month"], "")}
  </div>
  <div class="chapter__vis"><div class="vis-wrap">
    <div class="mphone" data-rotate='{ROT}'><div class="mphone__s">
      <div class="mp-nav"><i></i><b class="rot-nm">Smile Dental Clinic</b><span></span></div>
      <div class="mp-art rot-art">{ic("clinic")}</div>
      <h4 class="rot-h">Gentle care for your whole family.</h4>
      <p class="rot-p">Check-ups, braces and root canals. Book on WhatsApp in a minute.</p>
      <div class="mp-btns"><span>Call now</span><span class="g">WhatsApp</span>{slot(3)}</div>
      <div class="mp-stats"><div><b>4.8 ★</b>Rating</div><div><b>Open</b>till 10 pm</div></div>
    </div></div>
    {fcard("phone", "Incoming call", "From Google · just now", "call-toast")}
    {fcard("wa", "New WhatsApp enquiry", "Is a check-up slot free today?", "wa-toast late")}
  </div></div>
</div></section>

<section class="section paper" data-scene><div class="wrap">
  <div class="center"><span class="eyebrow">Everything included</span><h2 class="d2 mt-s" data-split>All of it. One price.</h2>
  <p class="lead mt-s" data-reveal>No packages to compare. No hidden extras. No GST added.</p></div>
  {bento()}
</div></section>
{founder_mini()}
<section class="section paper" id="pricing"><div class="wrap">
  <div class="center"><span class="eyebrow">Pricing</span><h2 class="d2 mt-s" data-split>Pick your plan.</h2></div>
  <div class="priceline" data-stagger>
    <div class="plan"><h3>Monthly</h3><div class="plan__p">₹999<small>/month</small>{slot(4)}</div><p class="plan__sub">+ ₹1,499 one-time setup. No lock-in.</p>
      <ul><li>{check()}Everything above</li><li>{check()}Price locked while active</li><li>{check()}Free preview before you pay</li></ul>
      {btn_wa("Start monthly", "Hi Zora Growth, I want the monthly plan. Please build my free preview.", "btn btn--line btn--lg")}</div>
    <div class="plan plan--hot"><span class="plan__tag">Save ₹3,488</span><h3>Yearly</h3><div class="plan__p">₹9,999<small>/year</small></div><p class="plan__sub">Setup fee waived. About ₹833 a month.</p>
      <ul><li>{check()}Everything above</li><li>{check()}Price locked while active</li><li>{check()}Free preview before you pay</li></ul>
      {btn_wa("Start yearly", "Hi Zora Growth, I want the yearly plan. Please build my free preview.", "btn btn--wa btn--lg")}</div>
  </div>
</div></section>

{how_story()}

<section class="section" id="learn"><div class="wrap">
  <div class="learn__head"><div><span class="eyebrow">Learn in 60 seconds</span><h2 class="d2 mt-s" data-split>Quick videos. Real answers.</h2></div><a class="link" href="/learn">All videos <span>→</span></a></div>
  <div class="vgrid" data-stagger>{"".join(vthumb(k) for k in VIDS)}</div>
</div></section>

{faq_block(faqs, cls="paper")}
{final(5)}
'''
    ld = [faq_ld(faqs), {"@type": "Service", "name": "Website, Google Business Profile and SEO plan", "provider": {"@id": SITE + "/#org"}, "areaServed": "IN",
          "offers": [{"@type": "Offer", "name": "Monthly", "price": "999", "priceCurrency": "INR"}, {"@type": "Offer", "name": "Yearly", "price": "9999", "priceCurrency": "INR"}]},
          {"@type": "WebSite", "@id": SITE + "/#website", "url": SITE + "/", "name": "Zora Growth", "inLanguage": "en-IN", "publisher": {"@id": SITE + "/#org"}}] + video_ld()
    page("/", "Zora Growth | Website, Google and SEO for businesses and professionals at ₹999/month", "Get found on Google and in AI search. Zora Growth builds your website, sets up your Google Business Profile, optimises for ChatGPT and Google AI answers, adds 4 SEO blogs and designs 4 marketing creatives every month. ₹999 a month, no lock-in, free preview.", body, ld=ld, tpin=True)

# ------------------------------------------------------------------ pricing
def pricing():
    faqs = [
     ("What does the ₹1,499 setup fee cover?", "Designing your site, writing the text, connecting your domain and setting up your Google Business Profile. Charged once on the monthly plan, waived on yearly."),
     ("Will the price go up later?", "No. Your price stays the same while your plan is active and paid."),
     ("Can I switch from monthly to yearly?", "Yes. Message us and we'll move you over at your next billing date."),
     ("How do I pay?", "Monthly plans are paid in advance by autopay. Yearly plans are paid upfront for 12 months."),
     ("Any hidden cost?", "No. The only optional extra is business email, a paid add-on if you want it."),
     ("Is GST extra?", "No GST is added. The price you see is the price you pay."),
    ]
    rows = [("Upfront cost", "₹1,499, or ₹0 on yearly", "Big one-time fee", "Low, but basic"),
            ("Monthly cost", "₹999, everything included", "Extra for hosting and SEO", "None, and no support"),
            ("Google Business Profile", "Set up and optimised", "Often extra", "Rarely"),
            ("Fresh SEO blogs", "4 every month", "Separate retainer", "No"),
            ("AI search (GEO, AEO, AIO)", "Included", "Rarely offered", "No"),
            ("Marketing creatives", "4 every month", "Separate retainer", "No"),
            ("Edits after launch", "2 every month", "Charged per change", "Hard to reach"),
            ("See it before paying", "Yes, free preview", "Rarely", "Rarely"),
            ("Domain ownership", "Always yours", "Varies", "Varies")]
    trs = "".join(f"<tr><td>{a}</td><td class='us'>{b}</td><td>{c}</td><td>{d}</td></tr>" for a, b, c, d in rows)
    inc = [t for _, t, _ in INCLUDED] + ["Enquiry form and Google Maps on your site"]
    body = f'''
{phero_c([("Home", "/"), ("Pricing", None)], "Pricing", "Website, Google and SEO for ₹999 a month.", "Everything a business or professional needs to get found and get enquiries, in one plan. Monthly with no lock-in, or ₹9,999 a year. See your website free before you pay a rupee.")}
<section class="section--s" style="padding-top:0"><div class="wrap">{plans(True)}<p class="note-s center mt-m">No GST added · Price locked while your plan is active · Free preview first</p></div></section>
{video_block("plan", cls="paper")}
<section class="section"><div class="wrap">
  <div class="center"><span class="eyebrow">Compare</span><h2 class="d3 mt-s" data-split>Why businesses pick Zora Growth</h2></div>
  <div class="tablewrap" data-reveal><table class="compare"><thead><tr><th></th><th class="us">Zora Growth</th><th>Typical agency</th><th>Cheap one-off site</th></tr></thead><tbody>{trs}</tbody></table></div>
</div></section>
<section class="section paper"><div class="wrap">
  <span class="eyebrow">Good to know</span><h2 class="d3 mt-s" data-split>What's included, and what isn't.</h2>
  <div class="grid2" data-stagger>
    <div class="card"><h3>Included</h3>{ticks(inc)}</div>
    <div class="card"><h3>Not included</h3>{ticks(["Online store and payments", "Logo design", "Business email (paid add-on)", "Photography and video"], "ticks ticks--x")}</div>
  </div>
</div></section>
{faq_block(faqs, "Pricing questions.")}
{final()}'''
    ld = [faq_ld(faqs), {"@type": "Product", "name": "Zora Growth website plan", "brand": {"@id": SITE + "/#org"}, "description": "Custom website, Google Business Profile, SEO and AI search, 4 blogs and 4 marketing creatives a month.",
          "offers": [{"@type": "Offer", "price": "999", "priceCurrency": "INR", "name": "Monthly", "availability": "https://schema.org/InStock", "url": SITE + "/pricing"}, {"@type": "Offer", "price": "9999", "priceCurrency": "INR", "name": "Yearly", "availability": "https://schema.org/InStock", "url": SITE + "/pricing"}]}]
    page("/pricing", "Pricing | ₹999 a month website, Google and SEO | Zora Growth", "One simple plan: ₹999 a month plus ₹1,499 setup, or ₹9,999 a year with setup waived. Website, domain, hosting, Google Business Profile, SEO and AI search, 4 blogs and 4 marketing creatives a month.", body, active="pricing", ld=ld)

# ------------------------------------------------------------------ how it works
def how():
    faqs = [
     ("How long does the preview take?", "We start as soon as we have your details. Send your logo and photos early and things move faster."),
     ("What do I need to send?", "Business name, what you sell, your area and timings, your phone number, plus your logo and a few photos if you have them."),
     ("Who writes the website text?", "We do. You just check it and tell us what to change."),
     ("What about Google verification?", "Google sends verification to the owner, so we'll guide you through that one step. Everything else is on us."),
     ("How do edits work after launch?", "Send the change on WhatsApp. You get 2 text or image edits every month."),
    ]
    need = [("form", "Your basics", "Business name, what you do, area, timings and phone number."), ("eye", "Logo and photos", "Your logo and a few photos of your office, shop, team or work. No logo? Your name in a clean font works."), ("pin", "Google access", "Help us with Google's verification, which only the owner can complete.")]
    cards = "".join(f'<div class="card"><div class="card__ic">{ic(a)}</div><h3>{b}</h3><p>{c}</p></div>' for a, b, c in need)
    body = f'''
{phero([("Home", "/"), ("How it works", None)], "How it works", "From one WhatsApp message to a live website.", "Send us a message. We build your website and Google profile free. You pay only when you love it. No meetings, no tech talk.", "phone", ("wa", "Hi, I run a salon in Adajan", "Sent on WhatsApp"), ("eye", "Your preview is ready", "Have a look"))}
{how_story("Simple, start to finish.", "paper")}
<section class="section"><div class="wrap">
  <span class="eyebrow">What we need from you</span><h2 class="d2 mt-s" data-split>Three things. That's it.</h2>
  <div class="grid3" data-stagger>{cards}</div>
</div></section>
<section class="section ink"><div class="wrap split">
  <div><span class="eyebrow">After launch</span><h2 class="d2 mt-s" data-split>We don't disappear after go-live.</h2></div>
  <div data-reveal>{ticks(["4 SEO blogs written and posted every month", "4 marketing creatives designed every month", "2 text or image edits every month", "Hosting, SSL and renewals handled", "Your Google Business Profile kept accurate", "Reach us on WhatsApp, the way you already work"])}</div>
</div></section>
{faq_block(faqs)}
{final()}'''
    ld = [faq_ld(faqs), {"@type": "HowTo", "name": "How to get your business website with Zora Growth", "step": [{"@type": "HowToStep", "position": i + 1, "name": t, "text": d} for i, (t, d, _) in enumerate(STEPS)]}]
    page("/how-it-works", "How it works | Free preview, then go live | Zora Growth", "Message us on WhatsApp, get a free website preview, go live when you like it, and we keep growing you with SEO every month.", body, active="how", ld=ld)

# ------------------------------------------------------------------ services
SVC_CARDS = {
 "website": (("phone", "Incoming call", "From your website"), ("star", "4.8 ★ on Google", "Shown on your site")),
 "google-business-profile": (("pin", "On Google Maps", "\"near me\" searches"), ("star", "New review", "★★★★★ just now")),
 "seo": (("seo", "Indexed on Google", "All pages found"), ("spark", "Mentioned by AI", "ChatGPT · Gemini")),
 "blogs": (("blog", "New blog posted", "4 every month"), ("seo", "New search match", "\"best salon near me\"")),
}
def service(slug, name, icn):
    s = SVC[slug]
    others = "".join(f'<a class="card" href="/services/{o}"><div class="card__ic">{ic(oi)}</div><h3>{on}</h3><p>{SVC[o]["lead"]}</p><span class="link">Learn more <span>→</span></span></a>' for o, on, oi in SERVICES if o != slug)
    cards = "".join(f'<div class="card"><div class="card__ic">{ic(a)}</div><h3>{b}</h3><p>{c}</p></div>' for a, b, c in s["cards"])
    body = f'''
{phero([("Home", "/"), ("Services", "/services"), (name, None)], name, s["h1"], s["lead"], icn, *SVC_CARDS[slug])}
{video_block({"website": "website", "google-business-profile": "maps", "seo": "mistakes", "blogs": "mistakes"}[slug], cls="paper")}
<section class="section paper"><div class="wrap">
  <span class="eyebrow">Why it matters</span><h2 class="d2 mt-s" data-split>What it does for your business.</h2>
  <div class="grid3" data-stagger>{cards}</div>
</div></section>
<section class="section ink"><div class="wrap split">
  <div><span class="eyebrow">What you get</span><h2 class="d2 mt-s" data-split>Included in your ₹999 plan.</h2><div class="btns mt-m">{btn_wa()}</div></div>
  <div data-reveal>{ticks(s["ticks"])}</div>
</div></section>
<section class="section"><div class="wrap">
  <span class="eyebrow">Also in the plan</span><h2 class="d3 mt-s" data-split>Everything works better together.</h2>
  <div class="grid3" data-stagger>{others}</div>
</div></section>
{faq_block(s["faqs"], cls="paper")}
{final()}'''
    ld = [faq_ld(s["faqs"]), {"@type": "Service", "name": s["title"], "serviceType": name, "provider": {"@id": SITE + "/#org"}, "areaServed": "IN", "offers": {"@type": "Offer", "price": "999", "priceCurrency": "INR"}}]
    page(f"/services/{slug}", f"{s['title']} | Zora Growth", s["desc"], body, ld=ld)

def services_index():
    cards = "".join(f'<a class="card" href="/services/{s}"><div class="card__ic">{ic(i)}</div><h3>{n}</h3><p>{SVC[s]["lead"]}</p><span class="link">Learn more <span>→</span></span></a>' for s, n, i in SERVICES)
    extras = "".join(f'<div class="card"><div class="card__ic">{ic(a)}</div><h3>{b}</h3><p>{c}</p></div>' for a, b, c in INCLUDED[4:])
    body = f'''
{phero([("Home", "/"), ("Services", None)], "Services", "Website, Google Maps, SEO and AI search. One plan.", "Everything your business needs to get found and get more enquiries, done for you every month for ₹999. Blogs and marketing creatives included.", "spark", ("web", "Website live", "yourbusiness.in"), ("pin", "On Google Maps", "Verified profile"))}
<section class="section paper"><div class="wrap"><span class="eyebrow">Core services</span><h2 class="d2 mt-s" data-split>The four things that get you found.</h2><div class="grid2" data-stagger>{cards}</div></div></section>
<section class="section"><div class="wrap"><span class="eyebrow">Also included</span><h2 class="d3 mt-s" data-split>The boring stuff, handled.</h2><div class="grid4" data-stagger>{extras}</div></div></section>
{final()}'''
    page("/services", "Services | Website, Google Business Profile, SEO and blogs | Zora Growth", "Custom website, Google Business Profile, local SEO and AI search (GEO, AEO, AIO), 4 blogs and 4 marketing creatives a month, plus domain, hosting, SSL and edits. One plan at ₹999 a month.", body)

# ------------------------------------------------------------------ industries
def ind_card(s, n, i):
    return f'<a class="ind" href="/industries/{s}"><div class="card__ic">{ic(i)}</div><span class="ind__arrow">{ic("arrow")}</span><h3>{n.split(" and ")[0]}</h3><p>{IND[s]["short"]}</p></a>'

IND_DEMO = {
 "clinics": ("Smile Care Clinic", "Gentle care for your whole family.", "Check-ups, treatments and follow-ups. Book on WhatsApp.", "#0E7C86", "#F2FBFB", "linear-gradient(150deg,#7FD6D9,#0E7C86)", "clinic", "Is Dr. Mehta available today?"),
 "builders": ("Skyline Developers", "Homes built to last, delivered on time.", "2 and 3 BHK homes. RERA approved. Book a site visit.", "#1E3A8A", "#F3F6FF", "linear-gradient(150deg,#9DB4F5,#1E3A8A)", "building", "Can we visit the site this Sunday?"),
 "real-estate": ("Prime Homes Realty", "Find the right home, faster.", "Flats, villas and offices to buy or rent. Ask us on WhatsApp.", "#9A3412", "#FFF7F2", "linear-gradient(150deg,#FDBA8C,#9A3412)", "home", "Any 2 BHK for rent near Vesu?"),
 "professionals": ("Shah & Associates", "Taxes, GST and audits, sorted.", "Income tax, GST, company registration and audits.", "#14532D", "#F3F8F4", "linear-gradient(150deg,#9FD3AE,#14532D)", "calc", "Can you file my GST this month?"),
 "manufacturers": ("Apex Industries", "Quality products. Shipped worldwide.", "Bulk orders, custom specs and export enquiries welcome.", "#334155", "#F5F7FA", "linear-gradient(150deg,#B8C4D6,#334155)", "factory", "Please share your price list for 500 kg."),
 "salons": ("Glow Salon", "Look your best, every single day.", "Hair, skin and bridal packages. Book on WhatsApp.", "#B0306A", "#FFF5F9", "linear-gradient(150deg,#F7B5D0,#B0306A)", "scissors", "Any bridal slots this Sunday?"),
 "restaurants": ("Spice Route Kitchen", "Fresh food, made with love.", "Menu, party orders and catering. Order on WhatsApp.", "#B45309", "#FFF8EE", "linear-gradient(150deg,#FCD38D,#B45309)", "food", "Can you cater for 50 people?"),
 "shops": ("City Mobile Store", "Latest phones. Best prices.", "All brands, EMI options and quick repairs.", "#2A5BD7", "#F4F7FF", "linear-gradient(150deg,#A9C2FF,#2A5BD7)", "bag", "Is the new model in stock?"),
 "gyms": ("Iron Core Gym", "Get stronger, one month at a time.", "Plans, trainers and a free trial. Message us to book.", "#1D1D1F", "#F6F6F8", "linear-gradient(150deg,#9A9AA6,#1D1D1F)", "dumbbell", "Can I book a free trial?"),
 "coaching": ("Bright Minds Academy", "Results that speak for themselves.", "Batches, faculty and toppers. Enquire on WhatsApp.", "#6D28D9", "#F7F3FF", "linear-gradient(150deg,#C4B5FD,#6D28D9)", "book", "When does the next batch start?"),
}

def ind_mock(slug):
    nm, h, pp, c, bg, g, icn, q = IND_DEMO[slug]
    return f'''<div class="imock" style="--rc:{c};--rbg:{bg};--rg:{g}">
  <div class="obj browser3d">
    <div class="bbar"><i></i><i></i><i></i><div class="burl">{ic("lock")}{nm.lower().replace(" ", "").replace("&", "")}.in</div></div>
    <div class="bsite">
      <div class="bsite__nav"><b><i></i><em>{nm}</em></b><span><span>Services</span><span>About</span><span>Contact</span></span></div>
      <div class="bcopy"><h4>{h}</h4><p>{pp}</p><div class="bbtns"><span>Call now</span><span class="g">WhatsApp</span></div></div>
      <div class="bart">{ic(icn)}</div>
      <div class="bstats"><div><b>4.8 ★</b>Google rating</div><div><b>Open now</b>till 8 pm</div><div><b>Verified</b>on Google</div></div>
    </div>
  </div>
  {fcard("phone", "Incoming call", "From Google · just now", "call-toast")}
  {fcard("wa", "New WhatsApp enquiry", q, "wa-toast")}
</div>'''

def lname(name):
    """Lowercase an industry name for use mid-sentence, keeping acronyms like CAs."""
    return " ".join(w if w[:2].isupper() else w.lower() for w in name.split())

def industry(slug, name, icn):
    d = IND[slug]
    x = IND_EXTRA[slug]
    ln = lname(name)
    intro = "".join(f"<p>{p}</p>" for p in x["intro"])
    tips = "".join(f'<div class="card"><h3>{a}</h3><p>{b}</p></div>' for a, b in x["tips"])
    pains = "".join(f'<div class="card"><h3>{a}</h3><p>{b}</p></div>' for a, b in d["pains"])
    srch = "".join(f'<div>{ic("seo")}<span>{q}</span></div>' for q in d["searches"])
    others = "".join(ind_card(*x) for x in [x for x in INDUSTRIES if x[0] != slug][:3])
    faqs = x["faqs"] + [(f"Do you work with {ln} outside Surat?", "Yes. We work with businesses and professionals across India, all over WhatsApp."), ("What does it cost?", "₹999 a month plus a ₹1,499 one-time setup, or ₹9,999 a year with setup waived. No GST added."), ("Can I see a preview first?", "Yes. We build a free preview of your website before you pay anything.")]
    body = f'''
{phero([("Home", "/"), ("Industries", "/industries"), (name, None)], f"For {ln}", d["h1"], d["lead"], icn, None, None, vis=ind_mock(slug))}
<section class="section"><div class="wrap">
  <div class="prose" data-reveal style="max-width:760px">{intro}</div>
  <span class="eyebrow mt-l" style="display:block">What works online for {ln}</span><h2 class="d2 mt-s" data-split>Three things that win more enquiries.</h2>
  <div class="grid3" data-stagger>{tips}</div>
</div></section>
<section class="section paper"><div class="wrap">
  <span class="eyebrow">Sound familiar?</span><h2 class="d2 mt-s" data-split>What's costing you customers today.</h2>
  <div class="grid3" data-stagger>{pains}</div>
</div></section>
<section class="section"><div class="wrap split">
  <div><span class="eyebrow">Your website includes</span><h2 class="d2 mt-s" data-split>Built for {ln}.</h2>{ticks(d["ticks"])}<div class="btns mt-m">{btn_claim()}</div></div>
  <div data-reveal><p class="note-s" style="margin-bottom:16px">What your customers type into Google</p><div class="qlist">{srch}</div></div>
</div></section>
<section class="section paper"><div class="wrap">
  <span class="eyebrow">More industries</span><h2 class="d3 mt-s" data-split>We also help.</h2>
  <div class="grid3" data-stagger>{others}</div>
</div></section>
{faq_block(faqs)}
{final()}'''
    ld = [faq_ld(faqs), {"@type": "Service", "name": f"Website and Google growth for {ln}", "provider": {"@id": SITE + "/#org"}, "areaServed": "IN", "audience": {"@type": "BusinessAudience", "name": name}, "offers": {"@type": "Offer", "price": "999", "priceCurrency": "INR"}}]
    page(f"/industries/{slug}", f"Websites for {ln} | ₹999 a month | Zora Growth", f"{d['h1']} Custom website, Google Business Profile and SEO for {ln} in India. ₹999 a month, free preview.", body, ld=ld)

def industries_index():
    grid = "".join(ind_card(*x) for x in INDUSTRIES)
    body = f'''
{phero([("Home", "/"), ("Industries", None)], "Industries", "Websites and Google ranking for businesses and professionals.", "Doctors, builders, real estate agents, CAs, consultants and manufacturers, as well as salons, restaurants, shops, gyms and coaching classes. If people search for what you do, we make sure they find you first.", "bag", ("pin", "Found nearby", "\"open now near me\""), ("phone", "New call", "From Google Maps"))}
<section class="section paper"><div class="wrap"><span class="eyebrow">Pick your business</span><h2 class="d2 mt-s" data-split>Who we help.</h2><div class="grid3" data-stagger>{grid}</div>
<p class="lead mt-l" data-reveal>Lawyers, architects, interior designers, opticians, hotels, schools and more fit too. <a class="link" href="{wa("Hi Zora Growth, I run a different kind of business. Can you help?")}" target="_blank" rel="noopener">Ask us on WhatsApp <span>→</span></a></p></div></section>
{final()}'''
    page("/industries", "Industries we serve | Doctors, builders, real estate, CAs, consultants, manufacturers | Zora Growth", "Websites, Google Business Profile and SEO for clinics, salons, restaurants, shops, gyms and coaching classes across India. ₹999 a month.", body)

# ------------------------------------------------------------------ about

FOUNDER_CH = [
    ("2018 to 2026", "The bank years", "saigon", "Saigon, Vietnam",
     "I started as a Sales Manager at IDFC FIRST Bank in Surat, then moved through fintech and insurance at Drip Capital, Credlix and Bandhan Life. Eight years of sitting across the table from business owners taught me one thing. Good businesses rarely lose because of their work. They lose because nobody can find them."),
    ("2024", "Day job by day. Websites by night.", "horns", "After-hours me",
     "For two years I designed websites after office hours. Laptop open at midnight, coffee going cold, and somehow it never felt like work. It was the part of my week I looked forward to most."),
    ("2026", "The leap", "mountains", "Room to breathe",
     "Rules, reports and micromanagement were keeping me small. So I walked away from a steady salary to build something of my own. Just a laptop, a few clients and a lot of belief."),
    ("The turning point", "The client who changed everything", "striped", "Still smiling about it",
     "One of my first clients couldn't afford an agency. I built his website within his budget, then kept going well past what he asked for. He told me, \"You took all my worries away.\" He has been sending people my way ever since."),
    ("Today", "Why Zora Growth exists", "lanterns", "Craft, colour, customers",
     "That one website showed me the gap. Doctors, builders, consultants, manufacturers and shop owners all need a proper website, a Google listing and SEO, but agencies quote lakhs to do it. So I built one simple plan. ₹999 a month, done properly, every single month."),
]
FOUNDER_OFF = [("arch", "Exploring"), ("shack", "Beach shack lunches"), ("tiger", "Saying hello"), ("swing", "Night markets"), ("beach", "Sunset walks")]

def founder_mini():
    return f'''<section class="section fm"><div class="wrap fm__in">
  <figure class="fm__ph" data-reveal><img src="/assets/founder/portrait.webp?v={V}" alt="Burhan Kapasi, founder of Zora Growth" loading="lazy" decoding="async"><figcaption>Burhan Kapasi, Founder</figcaption></figure>
  <div class="fm__tx">
    <span class="eyebrow">A note from the founder</span>
    <p class="fm__q" data-reveal>"I spent 8 years in banking, sitting across from business owners. The good ones rarely lost because of their work. They lost because nobody could find them. Zora Growth is my fix for that: everything you need online, done properly, for ₹999 a month."</p>
    <p class="fs-sign" data-reveal>Burhan Kapasi <small>Founder, Zora Growth</small></p>
    <a class="link mt-s" href="/about" data-reveal>Read my story <span>→</span></a>
  </div>
</div></section>'''

def founder():
    img = lambda k, alt, cls="": f'<img class="{cls}" src="/assets/founder/{k}.webp?v={V}" alt="{alt}" loading="lazy" decoding="async">'
    n = len(FOUNDER_CH)
    stack = "".join(f'<figure class="fs-card" style="--r:{r}deg">{img(k, f"Burhan Kapasi, {cap}")}<figcaption>{cap}</figcaption></figure>'
                    for (yr, t, k, cap, d), r in zip(FOUNDER_CH, [-3, 2.5, -2, 3, -1.5]))
    texts = "".join(f'<article class="fs-t{" is-on" if i == 0 else ""}"><span class="fs-yr">{yr}</span><h3>{t}</h3><p>{d}</p></article>' for i, (yr, t, k, cap, d) in enumerate(FOUNDER_CH))
    nav = "".join(f'<button type="button" class="fs-nav__b{" is-on" if i == 0 else ""}" data-fs-go="{i}"><b>{i + 1:02d}</b><span>{t}</span></button>' for i, (yr, t, k, cap, d) in enumerate(FOUNDER_CH))
    swipe = "".join(f'<article class="fs-sc"><figure>{img(k, f"Burhan Kapasi, {cap}")}<figcaption>{cap}</figcaption></figure><div><span class="fs-yr">{yr}</span><h3>{t}</h3><p>{d}</p></div></article>' for yr, t, k, cap, d in FOUNDER_CH)
    dots = "".join(f'<i{" class=is-on" if i == 0 else ""}></i>' for i in range(n))
    off = "".join(f'<figure class="fs-off__i" style="--r:{r}deg">{img(k, f"Burhan Kapasi, {c}")}<figcaption>{c}</figcaption></figure>' for (k, c), r in zip(FOUNDER_OFF, [-2, 1.5, -1, 2, -1.5]))
    return f'''<section class="section fs-intro"><div class="wrap fs-intro__in">
  <div class="fs-portrait" data-reveal>
    {img("portrait", "Burhan Kapasi, founder of Zora Growth", "fs-portrait__img")}
    <span class="fs-chip fs-chip--a">{ic("chart")}<span><b>8 years</b> in banking and fintech</span></span>
    <span class="fs-chip fs-chip--b">{pin()}<span><b>Surat</b>, India</span></span>
  </div>
  <div class="fs-intro__tx">
    <span class="eyebrow">Meet the founder</span>
    <h2 class="d2 fs-h mt-s" data-split>Hi, I'm Burhan. I spent 8 years helping banks sell. Now I help businesses and professionals get found.</h2>
    <p class="lead mt-s" data-reveal>This is the short story of how a sales guy from Surat ended up building websites for doctors, builders, CAs and business owners, and why I made it ₹999 a month.</p>
    <p class="fs-sign" data-reveal>Burhan Kapasi <small>Founder, Zora Growth</small></p>
  </div>
</div></section>
<section class="fs-story paper" aria-label="My story">
  <div class="fs-pin"><div class="wrap fs-stage">
    <div class="fs-stack" aria-hidden="true">{stack}</div>
    <div class="fs-side">
      <div class="fs-top"><span class="eyebrow">My story</span><span class="fs-count"><b>01</b> / {n:02d}</span></div>
      <div class="fs-texts">{texts}</div>
      <div class="fs-nav"><div class="fs-nav__bar"><i></i></div>{nav}</div>
    </div>
  </div></div>
  <div class="wrap fs-swipe-w">
    <span class="eyebrow">My story</span><h2 class="d3 mt-s">From bank desks to building brands.</h2>
    <div class="fs-swipe">{swipe}</div>
    <div class="fs-dots" aria-hidden="true">{dots}</div>
  </div>
</section>
<section class="section fs-off"><div class="wrap">
  <span class="eyebrow">Off the clock</span>
  <h2 class="d2 mt-s" data-split>Curious about people, places and food.</h2>
  <p class="lead mt-s" data-reveal>When I'm not building, I'm travelling, eating my way through new cuisines, cooking for friends or deep in a Netflix series. Wherever I go, I end up watching how businesses win their customers. It shapes everything we build.</p>
</div>
<div class="fs-marq"><div class="fs-marq__t">{off}{off.replace('<figure class="fs-off__i"', '<figure aria-hidden="true" class="fs-off__i"')}</div></div>
<div class="wrap"><blockquote class="fs-quote" data-reveal>"Every business deserves to be found. Not just the ones with big budgets."<cite>Burhan Kapasi</cite></blockquote></div>
</section>'''

def about():
    vals = [("Clear", "Simple English, no jargon. You always know what you pay for and what you get."), ("Confident", "We know what works online for businesses and professionals, and we do it properly."), ("Warm", "We're on WhatsApp, the way you already talk to customers and suppliers."), ("Practical", "Only what brings customers. No fancy extras you'll never use.")]
    cards = "".join(f'<div class="card"><h3>{a}</h3><p>{b}</p></div>' for a, b in vals)
    body = f'''
{phero([("Home", "/"), ("About", None)], "About Zora Growth", "A big brand presence, without the big brand bill.", "Zora Growth exists so every business and professional in India can look as good online as the biggest names in their field, at a price that makes sense.", "spark", ("pin", "Built in Surat", "For clients across India"), ("users", "Businesses and professionals", "Doctors, builders, CAs, manufacturers"))}
{founder()}
<section class="section"><div class="wrap"><span class="eyebrow">How we work</span><h2 class="d2 mt-s" data-split>What you can expect.</h2><div class="grid4" data-stagger>{cards}</div></div></section>
{final(title="You see it before you pay. Always.", sub="And we'll never promise you a Google ranking. We promise good work, done properly, every month.")}'''
    page("/about", "About | Zora Growth", "Zora Growth gives businesses and professionals in India a big brand online presence: website, Google and SEO for ₹999 a month.", body, active="about", ld=[{"@type": "AboutPage", "url": SITE + "/about", "name": "About Zora Growth", "mainEntity": {"@id": SITE + "/about#burhan"}}, {"@type": "Person", "@id": SITE + "/about#burhan", "name": "Burhan Kapasi", "jobTitle": "Founder", "worksFor": {"@id": SITE + "/#org"}, "image": f"{SITE}/assets/founder/portrait.webp", "homeLocation": {"@type": "Place", "name": "Surat, Gujarat, India"}, "knowsAbout": ["Website design", "Local SEO", "Google Business Profile", "AI search optimisation", "Digital marketing"]}])

# ------------------------------------------------------------------ contact
def contact():
    types = "".join(f"<option>{n}</option>" for _, n, _ in INDUSTRIES) + "<option>Other</option>"
    body = f'''
{phero_c([("Home", "/"), ("Contact", None)], "Contact", "Claim your free website preview.", "Tell us about your business in 5 quick taps. We build your preview free and you pay only if you love it.", buttons=False, offer=False)}
<section class="section--s" style="padding-top:0"><div class="wrap contact">
  <div class="cbox" data-stagger>
    <a href="{wa()}" target="_blank" rel="noopener"><i style="background:var(--wa)">{WA_SVG}</i><span><b>WhatsApp</b><small>{PHONE_TXT} · fastest reply</small></span></a>
    <a href="tel:+{WA_NUM}"><i style="background:var(--violet)">{ic("phone")}</i><span><b>Call us</b><small>{PHONE_TXT}</small></span></a>
    <a href="mailto:{EMAIL}"><i style="background:var(--orange)">{ic("mail")}</i><span><b>Email</b><small>{EMAIL}</small></span></a>
    <a href="{INSTAGRAM}" target="_blank" rel="noopener"><i style="background:linear-gradient(45deg,#F9A825,#E1306C 55%,#833AB4)">{IG_SVG}</i><span><b>Instagram</b><small>@zoragrowth · tips every week</small></span></a>
    <a href="{FACEBOOK}" target="_blank" rel="noopener"><i style="background:#1877F2">{FB_SVG}</i><span><b>Facebook</b><small>Zora Growth · updates and offers</small></span></a>
    <a href="{THREADS}" target="_blank" rel="noopener"><i style="background:#12112A">{TH_SVG}</i><span><b>Threads</b><small>@zoragrowth · quick tips and real talk</small></span></a>
    <a href="{PINTEREST}" target="_blank" rel="noopener"><i style="background:#E60023">{PN_SVG}</i><span><b>Pinterest</b><small>Website and design ideas</small></span></a>
    <a href="{X_URL}" target="_blank" rel="noopener"><i style="background:#000">{X_SVG}</i><span><b>X (Twitter)</b><small>@zoragrowth · quick updates</small></span></a>
  </div>
  <div id="claim-wrap" data-reveal>{claim_form("claim")}</div>
</div></section>'''
    page("/contact", "Contact | WhatsApp +91 96645 80272 | Zora Growth", "Contact Zora Growth on WhatsApp or call +91 96645 80272 for a free website preview for your business.", body)

# ------------------------------------------------------------------ city: Surat
SURAT_AREAS = ["Adajan", "Pal", "Vesu", "Piplod", "Athwa", "City Light", "Althan", "Varachha", "Katargam", "Udhna"]
def surat():
    areas = "".join(f'<div>{ic("pin")}<span>{a}</span></div>' for a in SURAT_AREAS)
    inds = "".join(ind_card(*x) for x in INDUSTRIES[:6])
    faqs = [("Is Zora Growth based in Surat?", "Yes. Zora Growth was founded in Surat by Burhan Kapasi, and we work with businesses across Surat and the rest of India."),
            ("Which areas of Surat do you cover?", "All of them: Adajan, Pal, Vesu, Piplod, Athwa, City Light, Varachha, Katargam, Udhna, Rander and beyond. We set up your Google Business Profile and website for the area your customers search in."),
            ("Can you write my website in Gujarati?", "The plan includes one language. Most Surat businesses choose English, which works well on Google. Talk to us if you need Gujarati or Hindi instead."),
            ("How much does a website cost in Surat?", "With Zora Growth it's ₹999 a month plus ₹1,499 setup, or ₹9,999 a year with setup waived. That includes the website, domain, hosting, Google Business Profile, SEO, 4 blogs and 4 creatives a month."),
            ("Do I need to meet you in person?", "No. Everything works over WhatsApp: send your details, see a free preview on your phone, and go live when you're happy.")]
    body = f'''
{phero([("Home", "/"), ("Surat", None)], "Website design and local SEO in Surat", "Get found on Google by customers in Surat.", "A custom website, Google Maps listing and local SEO for Surat businesses and professionals. Built by a Surat team, ₹999 a month, free preview first.", "pin", ("pin", "Found in Vesu", "\"dentist near me\""), ("phone", "New call", "From Google Maps"))}
<section class="section"><div class="wrap split">
  <div class="prose" data-reveal>
    <h2>Why Surat businesses need to be on Google</h2>
    <p>Surat is one of India's fastest-growing cities. New societies keep opening along Vesu, Pal, Althan and Dumas Road, and the families moving in don't know the local clinic, salon or sweet shop yet. They search on their phone: "dentist near me", "best thali in Adajan", "tuition classes in Vesu". The three businesses on the Google map get most of those calls.</p>
    <p>Many good Surat businesses still run on word of mouth and an Instagram page. That works with customers who already know you. It doesn't help the thousands of new people searching every day.</p>
    <h2>Built for how Surat buys</h2>
    <p>Surat customers want quick answers on WhatsApp, clear prices and a business that looks trustworthy. Every site we build has one-tap call and WhatsApp buttons, your timings and a map, and a Google Business Profile set up for your exact area, so you show up when people nearby search.</p>
    <p>We also work with Surat's B2B side: textile traders, diamond and jewellery businesses, and manufacturers in Sachin, Pandesara and Hazira who want buyers across India and abroad to find them.</p>
  </div>
  <div data-reveal><p class="note-s" style="margin-bottom:16px">Areas we cover in Surat</p><div class="qlist">{areas}</div><p class="note-s mt-s">And Rander, Bhatar, Ghod Dod Road, Dumas Road, Sarthana, Palanpur and the rest of the city.</p></div>
</div></section>
<section class="section paper"><div class="wrap">
  <span class="eyebrow">Who we help in Surat</span><h2 class="d2 mt-s" data-split>Clinics, salons, shops and more.</h2>
  <div class="grid3" data-stagger>{inds}</div>
  <p class="lead mt-l" data-reveal>Also builders, real estate agents, gyms, coaching classes, CAs and consultants. <a class="link" href="/industries">All industries <span>→</span></a></p>
</div></section>
{faq_block(faqs, "Surat businesses ask.")}
{final()}'''
    ld = [faq_ld(faqs), {"@type": "ProfessionalService", "@id": SITE + "/surat#service", "name": "Zora Growth", "url": SITE + "/surat", "image": SITE + "/og.jpg", "telephone": "+" + WA_NUM, "email": EMAIL, "priceRange": "₹999 a month", "address": ADDRESS, "areaServed": {"@type": "City", "name": "Surat"}, "parentOrganization": {"@id": SITE + "/#org"}, "description": "Website design, Google Business Profile and local SEO for businesses and professionals in Surat."}]
    page("/surat", "Website design and local SEO in Surat | ₹999 a month | Zora Growth", "Website design, Google Maps listing and local SEO for Surat businesses, from a Surat team. ₹999 a month, free preview first.", body, ld=ld)

# ------------------------------------------------------------------ guides
GCOV = ("cover--1", "cover--2", "cover--3")
GICON = {"Google Maps": "pin", "Website": "web", "AI search": "spark", "SEO": "seo"}
def gdate(d):
    import datetime
    x = datetime.date.fromisoformat(d)
    return f"{x.day} {x.strftime('%b %Y')}"
def cover(i, cls=""):
    g = GUIDES[i]
    c, icn = GCOV[i % 3], GICON.get(g["cat"], "web")
    return (f'<div class="cover {c} {cls}" aria-hidden="true"><span class="cv-ring"></span><span class="cv-ring cv-ring--2"></span>'
            f'<div class="cv-card"><span class="cv-ic">{ic(icn)}</span><span class="cv-l"><b>{g["cat"]}</b><small>{g["mins"]} min read</small></span></div>'
            f'<span class="cv-bar"></span><span class="cv-bar cv-bar--2"></span><span class="p">{pin()}</span></div>')

def guides():
    cards = "".join(f'<a class="guide" href="/guides/{g["slug"]}">{cover(i)}<div class="guide__c"><div class="meta"><b>{g["cat"]}</b><span>{g["mins"]} min read · {gdate(g["date"])}</span></div><h3>{g["title"]}</h3><p>{g["excerpt"]}</p><span class="link" style="margin-top:auto">Read guide <span>→</span></span></div></a>' for i, g in enumerate(GUIDES))
    body = f'''
{phero_c([("Home", "/"), ("Guides", None)], "Blog and guides", "Free guides to get more customers online.", "Practical, no-jargon advice for Indian business owners and professionals on Google Maps, websites, SEO and AI search. New articles every week.")}
<section class="section--s" style="padding-top:0"><div class="wrap"><div class="grid3" style="margin-top:0" data-stagger>{cards}</div></div></section>
{video_block("mistakes", cls="paper")}
{final()}'''
    page("/guides", "Blog and guides: Google Maps, websites and SEO | Zora Growth", "Free, simple guides for Indian business owners and professionals on Google Maps, websites, SEO and getting more customers online.", body, active="guides")
    for i, g in enumerate(GUIDES):
        hs = []
        def _id(m):
            t = re.sub(r"<[^>]+>", "", m.group(1)); i = re.sub(r"[^a-z0-9]+", "-", re.sub(r"^\d+\.\s*", "", t).lower()).strip("-"); hs.append((i, t)); return f'<h2 id="{i}">{m.group(1)}</h2>'
        gbody = re.sub(r"<h2>(.*?)</h2>", _id, g["body"])
        gtoc = "".join(f'<li><a href="#{i}">{re.sub(r"^\d+\.\s*", "", t)}</a></li>' for i, t in hs)
        others = "".join(f'<a class="guide" href="/guides/{o["slug"]}">{cover(j)}<div class="guide__c"><div class="meta"><b>{o["cat"]}</b><span>{o["mins"]} min read</span></div><h3>{o["title"]}</h3></div></a>' for j, o in [x for x in enumerate(GUIDES) if x[1] is not g][:4])
        body = f'''<div class="progress" aria-hidden="true"></div>
<section class="phero" data-hero style="padding-bottom:40px"><div class="wrap">
  <nav class="crumbs" aria-label="Breadcrumb" data-hero-fade><a href="/">Home</a> / <a href="/guides">Guides</a> / <span>{g["cat"]}</span></nav>
  <div class="meta" data-hero-fade><b>{g["cat"]}</b><span>{g["mins"]} min read · By <a href="/about">Burhan Kapasi</a> · <time datetime="{g['date']}">{gdate(g["date"])}</time></span></div>
  <h1 class="mt-s" data-hero-split style="max-width:960px">{g["title"]}</h1>
  <div data-hero-fade>{cover(i, "art-cover")}</div>
</div></section>
<section class="section--s" style="padding-top:20px"><div class="wrap gwrap"><article class="prose" data-reveal>{gbody}</article>
  <aside class="gside"><div class="gside__in">
    <p class="gside__h">On this page</p><ol class="gtoc">{gtoc}</ol>
    <div class="gcta"><span class="offer offer--s"><span class="offer__dot" aria-hidden="true"></span><b>Limited time</b></span><h3>Want this done for you?</h3><p>We set up your website, Google profile and SEO for ₹999 a month. Free preview first.</p>{btn_claim("Claim ₹999 offer", "btn btn--claim")}</div>
  </div></aside></div></section>
<section class="section paper"><div class="wrap"><h2 class="d3" data-split>More guides</h2><div class="grid2" data-stagger>{others}</div></div></section>
{final()}'''
        ld = [{"@type": "Article", "headline": g["title"], "description": g["excerpt"], "author": {"@type": "Person", "@id": SITE + "/about#burhan", "name": "Burhan Kapasi", "url": SITE + "/about"}, "publisher": {"@id": SITE + "/#org"}, "datePublished": g["date"], "dateModified": g.get("updated", g["date"]), "image": f"{SITE}/og.jpg", "inLanguage": "en-IN", "mainEntityOfPage": f"{SITE}/guides/{g['slug']}"}]
        page(f"/guides/{g['slug']}", f"{g['title']} | Zora Growth", g["excerpt"], body, active="guides", ld=ld, og_type="article")

def video_ld():
    def dur(d):
        sec = int(d.split()[0]); return f"PT{sec // 60}M{sec % 60}S" if sec >= 60 else f"PT{sec}S"
    return [{"@type": "VideoObject", "name": t, "description": sub, "thumbnailUrl": f"{SITE}/videos/{k}.jpg", "contentUrl": f"{SITE}/videos/{k}-16x9.mp4",
             "duration": dur(d), "uploadDate": "2026-11-30T09:00:00+05:30", "inLanguage": "hi-Latn", "publisher": {"@id": SITE + "/#org"}} for k, (t, d, sub) in VIDS.items()]

def learn():
    items = "".join(f"""<div class="lv" data-reveal>{vthumb(k, "vthumb vthumb--lg")}<div><span class="eyebrow">{d} · Hinglish</span><h2 class="d3 mt-s">{t}</h2><p class="lead mt-s">{sub}</p><div class="btns mt-m"><button class="btn" type="button" data-video="{k}" data-title="{t}">{ic("play")}Play video</button><a class="link" href="/videos/{k}-9x16.mp4" download>Download for reels <span>→</span></a></div></div></div>""" for k, (t, d, sub) in VIDS.items())
    body = f"""
{phero_c([("Home", "/"), ("Learn", None)], "Learn", "Learn in 60 seconds.", "Short Hinglish videos on getting found on Google and getting more customers. Watch one, then fix one thing today.")}
<section class="section--s" style="padding-top:0"><div class="wrap learn">{items}</div></section>
{final()}"""
    ld = video_ld()
    page("/learn", "Learn | Short videos on websites, Google Maps and SEO | Zora Growth", "Short Hinglish videos for business owners and professionals: why you need a website, how Google Maps ranking works, common mistakes, and what ₹999 gets you.", body, active="learn", ld=ld)

# ------------------------------------------------------------------ legal
def legal(path, title, h1, updated, content, desc):
    ids = []
    def addid(m):
        t = m.group(1); i = re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-"); ids.append((i, t)); return f'<h2 id="{i}">{t}</h2>'
    content = re.sub(r"<h2>(.*?)</h2>", addid, content)
    toc = "".join(f'<a href="#{i}">{t}</a>' for i, t in ids)
    body = f'''
<section class="phero" data-hero style="padding-bottom:30px"><div class="wrap">
  <nav class="crumbs" aria-label="Breadcrumb" data-hero-fade><a href="/">Home</a> / <span>{h1}</span></nav>
  <h1 data-hero-split>{h1}</h1>
  <p class="lead" data-hero-fade>Last updated: {updated}</p>
</div></section>
<section class="section--s" style="padding-top:20px"><div class="wrap legal"><aside><nav class="toc" aria-label="On this page">{toc}</nav></aside><div class="prose">{content}</div></div></section>'''
    page(path, title, desc, body, loader=False)

def terms():
    raw = open(os.path.join(ROOT, "scripts", "terms_body.html"), encoding="utf-8").read()
    raw = re.sub(r"</?section>", "", raw).replace('<div class="table-wrap">', '<div class="tablewrap" style="margin-top:0">')
    intro = '<p>These terms apply to every website plan sold by Zora Growth ("we", "us"). By paying for a plan, you ("the client") agree to them.</p>'
    legal("/terms", "Terms and conditions | Zora Growth", "Terms and conditions", "30 November 2026", intro + raw, "Terms and conditions for Zora Growth website plans: pricing, what's included, payments, ownership and limits.")

def privacy():
    c = f'''<p>This policy explains what information Zora Growth ("we", "us") collects through zoragrowth.com and how we use it. We collect as little as we can.</p>
<h2>1. What we collect</h2><p>This website has no login and does not store form submissions. Our enquiry form opens WhatsApp on your device with your details filled in. Nothing is saved on our website.</p><p>When you contact us on WhatsApp, by phone or by email, we receive the details you choose to share, such as your name, phone number, business name and messages.</p>
<h2>2. How we use it</h2><ul><li>To reply to you and build your free website preview.</li><li>To provide and support your plan if you become a client.</li><li>To send payment reminders and service updates.</li></ul><p>We do not sell your information or use it for unrelated marketing.</p>
<h2>3. Client business information</h2><p>For clients, we use your business details, logo and photos to build your website and Google Business Profile. That content belongs to you, as set out in our <a href="/terms">terms</a>.</p>
<h2>4. Cookies, analytics and third parties</h2><p>We use Google Tag Manager and Google Analytics to understand how visitors use this site, such as which pages are viewed and which buttons are tapped. These tools set cookies and collect technical data such as your device, browser, approximate location and pages visited. We use this only to improve the site. We do not use advertising cookies. You can block or delete cookies in your browser settings, or opt out of Google Analytics using Google's browser add-on. This site also loads fonts from Google Fonts and is hosted by a third-party hosting provider, which may log basic technical data such as your IP address for security and performance. WhatsApp, phone and email are handled by their own providers under their own policies.</p>
<h2>5. How long we keep it</h2><p>We keep enquiry messages as long as needed to respond and follow up. Client information is kept while your plan is active and for a reasonable period after, for records and legal reasons.</p>
<h2>6. Your choices</h2><p>You can ask us to show, correct or delete the information we hold about you at any time. Just message us.</p>
<h2>7. Contact</h2><p>WhatsApp or call <a href="https://wa.me/{WA_NUM}">{PHONE_TXT}</a>, or email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>'''
    legal("/privacy", "Privacy policy | Zora Growth", "Privacy policy", "2 December 2026", c, "How Zora Growth collects and uses information when you visit zoragrowth.com or contact us.")

def notfound():
    body = f'''<section class="nf"><div><h1>4{pin()}4</h1><p class="lead" style="margin:24px auto 0">This page went off the map. Let's get you back.</p><div class="btns mt-m" style="justify-content:center"><a class="btn btn--lg" href="/">Back to home</a>{btn_wa("WhatsApp us")}</div></div></section>'''
    page("/404", "Page not found | Zora Growth", "This page could not be found.", body, loader=False, noindex=True)
    PAGES.remove("/404")

def sitemap():
    urls = "".join(f"<url><loc>{SITE}{p}</loc><lastmod>2026-12-01</lastmod></url>" for p in PAGES)
    open(os.path.join(ROOT, "sitemap.xml"), "w").write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')

if __name__ == "__main__":
    home(); pricing(); how(); services_index()
    for s, n, i in SERVICES: service(s, n, i)
    industries_index()
    for s, n, i in INDUSTRIES: industry(s, n, i)
    about(); contact(); surat(); guides(); learn(); terms(); privacy(); notfound(); sitemap()
    print(len(PAGES), "pages built")
