#!/usr/bin/env python3
"""Builds the static Zora Growth site. Run: python3 scripts/build.py
Every page shares one header, footer and head, so edit here, then rebuild."""
import json, os, random, re, html

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://zoragrowth.com"
WA_NUM = "919664580272"
PHONE_TXT = "+91 96645 80272"
EMAIL = "burhan@zoragrowth.com"
TAGLINE = "Get found. Get customers. Grow."
V = "4"  # asset version for cache busting

def wa(text="Hi Zora Growth, I want a free website preview for my business."):
    from urllib.parse import quote
    return f"https://wa.me/{WA_NUM}?text={quote(text)}"

PIN_PATH = 'M16.1 86.7 A50 50 0 1 1 83.9 86.7 L50 118 Z M50 27 A23 23 0 1 0 50 73 A23 23 0 1 0 50 27 Z'
def pin(cls="", fill="#F45A0A"):
    c = f' class="{cls}"' if cls else ""
    return f'<svg{c} viewBox="0 0 100 118" aria-hidden="true"><path fill-rule="evenodd" fill="{fill}" d="{PIN_PATH}"/></svg>'

def logo(tag="a", href="/", extra=""):
    letters = "".join(f"<span>{c}</span>" for c in "GROWTH")
    inner = f'<span class="logo__word"><span>z</span>{pin()}<span>ra</span></span><span class="logo__tag" aria-hidden="true">{letters}</span>'
    if tag == "a":
        return f'<a class="logo {extra}" href="{href}" aria-label="Zora Growth home">{inner}</a>'
    return f'<span class="logo {extra}" aria-label="Zora Growth">{inner}</span>'

I = {
 "web": '<rect x="3" y="4" width="18" height="13" rx="2"/><path d="M8 21h8M12 17v4"/>',
 "pin": '<path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
 "seo": '<circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5M8 12l2 2 4-5"/>',
 "blog": '<path d="M4 20h4l11-11a2.8 2.8 0 0 0-4-4L4 16v4z"/><path d="M13.5 6.5l4 4"/>',
 "edit": '<path d="M3 12a9 9 0 0 1 15.5-6.2L21 8M21 3v5h-5M21 12a9 9 0 0 1-15.5 6.2L3 16M3 21v-5h5"/>',
 "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/>',
 "shield": '<path d="M12 3l8 3v6c0 4.5-3.4 8.3-8 9-4.6-.7-8-4.5-8-9V6l8-3z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>',
 "phone": '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/>',
 "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
 "chart": '<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>',
 "star": '<path d="M12 3l2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1-4.4-4.3 6.1-.9z"/>',
 "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 "rupee": '<path d="M7 4h10M7 9h10M7 4c6 0 6 9 0 9h-1l8 7"/>',
 "eye": '<path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
 "spark": '<path d="M12 3v4M12 17v4M3 12h4M17 12h4M5.6 5.6l2.8 2.8M15.6 15.6l2.8 2.8M5.6 18.4l2.8-2.8M15.6 8.4l2.8-2.8"/>',
 "users": '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20a6.5 6.5 0 0 1 13 0M16 4.5a3.5 3.5 0 0 1 0 7M18 14a6 6 0 0 1 3.5 6"/>',
 "lock": '<rect x="4" y="10" width="16" height="11" rx="2"/><path d="M8 10V7a4 4 0 0 1 8 0v3"/>',
 "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
 "check": '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
 "form": '<rect x="4" y="3" width="16" height="18" rx="2"/><path d="M8 8h8M8 12h8M8 16h5"/>',
}
def ic(name, w=None):
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{I[name]}</svg>'

WA_SVG = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12.04 2C6.58 2 2.13 6.45 2.13 11.91c0 1.75.46 3.45 1.32 4.95L2.05 22l5.25-1.38a9.9 9.9 0 0 0 4.74 1.21c5.46 0 9.91-4.45 9.91-9.91C21.95 6.45 17.5 2 12.04 2zm5.8 14.06c-.24.68-1.42 1.3-1.95 1.35-.5.05-.97.23-3.27-.68-2.77-1.09-4.52-3.93-4.66-4.11-.13-.18-1.1-1.47-1.1-2.8 0-1.33.7-1.99.95-2.26.24-.27.53-.34.71-.34l.51.01c.16.01.38-.06.6.46.23.54.77 1.87.84 2 .07.14.11.3.02.48-.09.18-.13.29-.27.45l-.4.47c-.13.13-.27.28-.12.55.16.27.7 1.15 1.5 1.86 1.03.92 1.9 1.2 2.17 1.34.27.13.43.11.59-.07.16-.18.68-.79.86-1.06.18-.27.36-.23.6-.14.25.09 1.57.74 1.84.88.27.13.45.2.52.31.07.11.07.65-.17 1.33z"/></svg>'

def btn_wa(label="Get my free preview", text=None, cls="btn btn--wa btn--lg"):
    return f'<a class="{cls}" href="{wa(text) if text else wa()}" target="_blank" rel="noopener">{WA_SVG}{label}</a>'
def btn_call(cls="btn btn--ghost btn--lg"):
    return f'<a class="{cls}" href="tel:+{WA_NUM}">{ic("phone")}Call {PHONE_TXT}</a>'

SERVICES = [
 ("website", "Custom website", "web"),
 ("google-business-profile", "Google Business Profile", "pin"),
 ("seo", "SEO and Google indexing", "seo"),
 ("blogs", "4 SEO blogs a month", "blog"),
]
INDUSTRIES = [
 ("clinics", "Clinics and doctors", "clinic"),
 ("salons", "Salons and parlours", "salon"),
 ("restaurants", "Restaurants and sweet shops", "streetfood"),
 ("shops", "Shops and showrooms", "shop"),
 ("gyms", "Gyms and fitness studios", "gym"),
 ("coaching", "Coaching and tuition classes", "coaching"),
]

def header(active="", dark=False):
    svc = "".join(f'<a href="/services/{s}"><i>{ic(icn)}</i>{n}</a>' for s, n, icn in SERVICES)
    ind = "".join(f'<a href="/industries/{s}"><i>{ic("pin")}</i>{n}</a>' for s, n, _ in INDUSTRIES)
    def cur(k): return ' aria-current="page"' if k == active else ""
    m_svc = "".join(f'<a href="/services/{s}">{n}</a>' for s, n, _ in SERVICES)
    m_ind = "".join(f'<a href="/industries/{s}">{n}</a>' for s, n, _ in INDUSTRIES)
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="hdr{' hdr--on-dark' if dark else ''}">
  <div class="wrap hdr__in">
    {logo()}
    <nav class="nav" aria-label="Main">
      <div class="nav__drop"><button type="button" aria-haspopup="true">Services</button><div class="nav__menu">{svc}<a href="/services"><i>{ic("arrow")}</i>All services</a></div></div>
      <div class="nav__drop"><button type="button" aria-haspopup="true">Industries</button><div class="nav__menu">{ind}<a href="/industries"><i>{ic("arrow")}</i>All industries</a></div></div>
      <a href="/pricing"{cur("pricing")}>Pricing</a>
      <a href="/how-it-works"{cur("how")}>How it works</a>
      <a href="/guides"{cur("guides")}>Guides</a>
      <a href="/about"{cur("about")}>About</a>
    </nav>
    <a class="btn btn--wa hdr__cta" href="{wa()}" target="_blank" rel="noopener">{WA_SVG}Free preview</a>
    <button class="burger" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="mnav"><span></span><span></span></button>
  </div>
</header>
<div class="mnav" id="mnav">
  <a href="/">Home</a><a href="/pricing">Pricing</a><a href="/how-it-works">How it works</a><a href="/guides">Guides</a><a href="/about">About</a><a href="/contact">Contact</a>
  <small>Services</small><div class="sub">{m_svc}</div>
  <small>Industries</small><div class="sub">{m_ind}</div>
  <div class="btns">{btn_wa("WhatsApp us", cls="btn btn--wa")}<a class="btn btn--ghost" style="color:#fff;box-shadow:inset 0 0 0 1.5px rgba(255,255,255,.3)" href="tel:+{WA_NUM}">{ic("phone")}Call us</a></div>
</div>'''

def footer():
    svc = "".join(f'<li><a href="/services/{s}">{n}</a></li>' for s, n, _ in SERVICES)
    ind = "".join(f'<li><a href="/industries/{s}">{n}</a></li>' for s, n, _ in INDUSTRIES)
    letters = f'<span>z</span>{pin()}<span>ra</span>'
    return f'''<footer class="ftr">
  <div class="wrap">
    <div class="ftr__top">
      <div>{logo()}<p class="ftr__tag">{TAGLINE} Websites, Google and SEO for local businesses across India. ₹999 a month.</p>
        <div class="btns mt-m">{btn_wa("WhatsApp us", cls="btn btn--wa")}</div></div>
      <div><h4>Services</h4><ul>{svc}<li><a href="/pricing">Pricing</a></li></ul></div>
      <div><h4>Industries</h4><ul>{ind}</ul></div>
      <div><h4>Company</h4><ul><li><a href="/about">About</a></li><li><a href="/how-it-works">How it works</a></li><li><a href="/guides">Guides</a></li><li><a href="/contact">Contact</a></li><li><a href="tel:+{WA_NUM}">{PHONE_TXT}</a></li><li><a href="mailto:{EMAIL}">{EMAIL}</a></li></ul></div>
    </div>
    <div class="ftr__big" aria-hidden="true">{letters}</div>
    <div class="ftr__bot"><span>© 2026 Zora Growth. All rights reserved.</span><span><a href="/terms">Terms</a> &nbsp;·&nbsp; <a href="/privacy">Privacy</a></span></div>
  </div>
</footer>
<a class="fab" href="{wa()}" target="_blank" rel="noopener" aria-label="Chat with Zora Growth on WhatsApp">{WA_SVG}</a>
<div class="curtain" aria-hidden="true">{pin("pin", "#fff")}</div>'''

ORG = {
  "@type": "Organization", "@id": SITE + "/#org", "name": "Zora Growth", "url": SITE,
  "logo": SITE + "/favicon.svg", "email": EMAIL, "telephone": "+" + WA_NUM, "slogan": TAGLINE,
  "areaServed": "IN",
  "contactPoint": {"@type": "ContactPoint", "telephone": "+" + WA_NUM, "contactType": "sales", "areaServed": "IN", "availableLanguage": ["English", "Hindi", "Gujarati"]}
}

def page(path, title, desc, body, active="", dark=False, ld=None, img="hero", loader=True, extra_head=""):
    canonical = SITE + (path if path != "/" else "/")
    graph = [ORG] + (ld or [])
    if path != "/":
        crumbs = [{"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"}]
        parts = [p for p in path.strip("/").split("/")]
        acc = ""
        for i, p in enumerate(parts):
            acc += "/" + p
            crumbs.append({"@type": "ListItem", "position": i + 2, "name": p.replace("-", " ").title(), "item": SITE + acc})
        graph.append({"@type": "BreadcrumbList", "itemListElement": crumbs})
    ldjson = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False)
    loader_html = ""
    if loader:
        letters = "".join(f"<span>{c}</span>" for c in "GROWTH")
        loader_html = f'<div class="loader" aria-hidden="true"><span class="logo"><span class="logo__word"><span>z</span>{pin()}<span>ra</span></span><span class="logo__tag">{letters}</span></span></div>'
    doc = f'''<!doctype html>
<html lang="en-IN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{canonical}">
<meta name="theme-color" content="#12112A">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Zora Growth">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{SITE}/img/{img}.webp">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Poppins:wght@600;700;800&display=swap">
<link rel="stylesheet" href="/assets/vendor/lenis.css">
<link rel="stylesheet" href="/assets/site.css?v={V}">
<script>(function(d){{var c=d.documentElement.classList;c.add("js");var r=window.matchMedia("(prefers-reduced-motion: reduce)").matches;try{{if(sessionStorage.getItem("zg-seen")||r)c.add("no-loader");if(sessionStorage.getItem("zg-trans")&&!r){{c.add("arrive");setTimeout(function(){{c.remove("arrive")}},2500)}}}}catch(e){{}}}})(document);</script>
<script type="application/ld+json">{ldjson}</script>
{extra_head}
</head>
<body>
{loader_html}
{header(active, dark)}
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
    with open(out, "w", encoding="utf-8") as f:
        f.write(doc)
    PAGES.append(path)

PAGES = []

def faq_block(items, title="Questions, answered"):
    qs = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in items)
    return f'''<section class="section white"><div class="wrap">
  <div class="center"><span class="eyebrow">FAQ</span><h2 class="h-lg mt-s" data-split>{title}</h2></div>
  <div class="faq" data-stagger>{qs}</div></div></section>'''

def faq_ld(items):
    return {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub("<[^>]+>", "", a)}} for q, a in items]}

def cta(title="See your website before you pay a rupee.", sub="Send us your business name on WhatsApp. We build a free preview. You only pay if you love it."):
    return f'''<section class="section"><div class="wrap">
  <div class="cta">{pin("cta__pin")}
    <h2 data-split>{title}</h2>
    <p>{sub}</p>
    <div class="btns">{btn_wa()}{btn_call()}</div>
    <p class="cta__note">₹999 a month · No lock-in · Domain in your name</p>
  </div></div></section>'''

def phero(crumbs, eyebrow, h1, lead, img, badge_t, badge_s, dark=False, buttons=True):
    cr = " / ".join(f'<a href="{u}">{n}</a>' if u else f"<span>{n}</span>" for n, u in crumbs)
    b = f'<div class="btns" data-hero-fade>{btn_wa()}{btn_call()}</div>' if buttons else ""
    return f'''<section class="phero{' phero--dark' if dark else ''}" data-hero>
  <div class="wrap phero__grid">
    <div>
      <nav class="crumbs" aria-label="Breadcrumb" data-hero-fade>{cr}</nav>
      <span class="eyebrow" data-hero-fade>{eyebrow}</span>
      <h1 class="mt-s" data-hero-split>{h1}</h1>
      <p class="lead" data-hero-fade>{lead}</p>
      {b}
    </div>
    <div class="phero__media" data-hero-fade>
      <img src="/img/{img}.webp" alt="" data-parallax="8" fetchpriority="high">
      <div class="phero__badge">{pin()}<div><b>{badge_t}</b>{badge_s}</div></div>
    </div>
  </div>
</section>'''

INCLUDED = [
 ("web", "Custom website", "Designed for your business. All the pages you need. Looks sharp on every phone."),
 ("pin", "Google Business Profile", "Set up and optimised, so you show on Google Maps when people nearby search."),
 ("seo", "SEO setup and indexing", "Titles, speed, structure and Search Console. Google can find and read every page."),
 ("blog", "4 SEO blogs a month", "Fresh articles every month on what your customers search for. Written and posted for you."),
 ("globe", "Domain in your name", "Your .com or .in is registered to you. It is yours, always."),
 ("shield", "Hosting and SSL", "Fast, secure hosting with the padlock. No server bills, no renewals to remember."),
 ("edit", "2 edits every month", "New prices, new photos, festival offers. Send it on WhatsApp, we update it."),
 ("phone", "Call and WhatsApp buttons", "One tap to call or message you. Plus an enquiry form and Google Maps on your site."),
]

# --------------------------------------------------------------- HOME
def map_svg():
    rnd = random.Random(7)
    W, H = 1600, 800
    p = [f'<svg class="map" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMid slice" aria-hidden="true">',
         '<rect width="1600" height="800" fill="#18163A"/>',
         '<path d="M-20 600 C 300 560, 420 700, 760 640 S 1300 560, 1640 620 L1640 820 L-20 820Z" fill="#1F1C4A"/>',
         '<ellipse cx="1260" cy="210" rx="170" ry="110" fill="#1D2A3F"/>']
    for x in range(0, W, 130):
        p.append(f'<path class="road" d="M{x + rnd.randint(-20, 20)} 0 L{x + rnd.randint(-40, 40)} {H}" stroke="#27245A" stroke-width="{rnd.choice([3, 4, 6])}" fill="none"/>')
    for y in range(40, H, 110):
        p.append(f'<path class="road" d="M0 {y + rnd.randint(-15, 15)} L{W} {y + rnd.randint(-30, 30)}" stroke="#27245A" stroke-width="{rnd.choice([3, 4, 6])}" fill="none"/>')
    p.append('<path class="road" d="M-20 380 C 260 300, 520 470, 820 400 S 1320 300, 1640 360" stroke="#3B33A0" stroke-width="16" fill="none" stroke-linecap="round"/>')
    p.append('<path class="road" d="M520 -20 C 600 220, 760 360, 900 820" stroke="#3B33A0" stroke-width="12" fill="none" stroke-linecap="round"/>')
    p.append('</svg>')
    pins = []
    spots = [(12, 30), (22, 62), (31, 22), (38, 74), (46, 36), (63, 24), (70, 70), (78, 40), (86, 60), (92, 26), (18, 46), (58, 78), (74, 16), (40, 52)]
    for x, y in spots:
        pins.append(f'<span class="mpin" style="left:{x}%;top:{y}%">{pin(fill="#8C86C9")}</span>')
    you = (55, 50)
    pins.append(f'<span class="ripple" style="left:{you[0]}%;top:{you[1]}%"></span><span class="ripple" style="left:{you[0]}%;top:{you[1]}%"></span><span class="ripple" style="left:{you[0]}%;top:{you[1]}%"></span>')
    pins.append(f'<span class="mpin mpin--you" style="left:{you[0]}%;top:{you[1]}%">{pin()}</span>')
    pins.append(f'<div class="maplabel" style="left:{you[0]}%;top:{you[1] + 3}%;margin-top:14px"><b>Your business</b><em>★★★★★</em> Open now · 1.2 km</div>')
    return "".join(p) + "".join(pins)

def home():
    feats = []
    styles = ["", "fcard--violet", "", "fcard--orange", "", "fcard--ink", "", ""]
    for i, (icn, t, d) in enumerate(INCLUDED):
        feats.append(f'<article class="fcard {styles[i]}"><span class="fcard__n">0{i + 1}</span><div class="fcard__ic">{ic(icn)}</div><h3>{t}</h3><p>{d}</p></article>')
        if i == 2:
            feats.append('<article class="fcard fcard--photo"><img src="/img/shopkeeper.webp" alt="Shop owner standing at his counter" loading="lazy"><div><h3>Made for local India</h3><p>Shops, clinics, salons, gyms, classes. If customers come to you, this is for you.</p></div></article>')
    inds = "".join(f'''<a class="ind" href="/industries/{s}"><img src="/img/{img}.webp" alt="" loading="lazy"><span class="ind__go">{ic("arrow")}</span><div class="ind__c"><h3>{n.split(" and ")[0]}</h3><p>{IND[s]["short"]}</p></div></a>''' for s, n, img in INDUSTRIES)
    faqs = [
     ("Is it really ₹999 a month for everything?", "Yes. Website, domain, hosting, SSL, Google Business Profile, SEO setup, 4 blogs a month and 2 edits a month. There is a one-time setup fee of ₹1,499 on the monthly plan. Pay yearly at ₹9,999 and the setup fee is waived."),
     ("Do I have to pay before I see anything?", "No. We build a free preview of your website first. You see it, share it, ask for changes. You pay only when you are happy and want it live."),
     ("Is there a lock-in?", "No lock-in on the monthly plan. Stay because it works for you."),
     ("Who owns the domain?", "You do. Your domain is registered in your name from day one."),
     ("Will you get me to number one on Google?", "Nobody honest can promise a ranking. We set up everything Google looks for and keep adding fresh content every month, which gives you a real chance to show up when people search nearby."),
     ("Do I need to know anything technical?", "Not at all. Send us your details, logo and photos on WhatsApp. We write the text, build the site and handle everything after that."),
     ("Do you build online stores?", "Not on this plan. It is made for local businesses that want calls, WhatsApp messages and walk-ins."),
     ("Is GST extra?", "No. The prices you see are final."),
    ]
    body = f'''
<section class="hero" data-hero>
  <div class="hero__grid"></div><div class="hero__glow"></div><div class="hero__glow hero__glow--2"></div>
  <div class="hero__pin">
    <div class="wrap hero__layout">
      <div>
        <span class="eyebrow" data-hero-fade>Websites + Google + SEO for local business</span>
        <h1 class="mt-s" data-hero-split>Get found.<br>Get customers.<br><span class="accent">Grow.</span></h1>
        <p class="lead" data-hero-fade>We build your website, put you on Google Maps and keep you growing with fresh SEO every month. All for one simple price.</p>
        <div class="btns" data-hero-fade>{btn_wa()}<a class="btn btn--ghost btn--lg" href="/pricing" style="color:#fff;box-shadow:inset 0 0 0 1.5px rgba(255,255,255,.3)">See what's included</a></div>
        <div class="hero__price" data-hero-fade><i></i><b>₹999</b>a month · No lock-in</div>
        <div class="steps-ind" data-hero-fade aria-hidden="true"><span>Design</span><span>Mobile</span><span>Google</span><span>Customers</span></div>
      </div>
      <div class="stage" aria-label="Animated example of a business website being built">
        <div class="browser">
          <div class="browser__bar"><i></i><i></i><i></i><div class="browser__url">{ic("lock")}<span>yourbusiness.in</span></div></div>
          <div class="site">
            <div class="site__nav"><div class="site__brand"><b>K</b>Kesar Sweets</div><div class="site__links"><span>Menu</span><span>Order</span><span>Visit us</span></div></div>
            <div class="site__hero">
              <div class="site__copy"><h4>Fresh mithai, made every morning.</h4><p>Pure ghee sweets and farsan since 1998. Order for festivals, weddings and gifting.</p><div class="site__btns"><span>Call now</span><span class="g">WhatsApp</span></div></div>
              <div class="site__photo"><img src="/img/streetfood.webp" alt=""><div class="site__stars"><em>★★★★★</em> 4.8 on Google</div></div>
            </div>
            <div class="skel" aria-hidden="true"><div class="skel__col"><b class="t"></b><b class="t2"></b><b class="s"></b><b class="s2"></b><b class="btn-s"></b></div><div class="skel__img"></div></div>
          </div>
        </div>
        <div class="phone"><div class="phone__scr"><span class="phone__notch"></span><div class="phone__img"><img src="/img/streetfood.webp" alt=""></div><div class="phone__body"><h5>Fresh mithai, made every morning.</h5><p>Open today till 10 pm · Ring Road</p><span class="phone__btn">WhatsApp us</span><span class="phone__btn o">Call now</span></div></div></div>
        <div class="chip chip--wa"><span class="chip__ic">{WA_SVG}</span><span><b>New WhatsApp enquiry</b><small>"Do you deliver 5 kg kaju katli?"</small></span></div>
        <div class="chip chip--call"><span class="chip__ic">{ic("phone")}</span><span><b>Call from Google</b><small>+91 98xxx xxx21 · just now</small></span></div>
        <div class="chip chip--map"><span class="chip__ic">{ic("pin")}</span><span><b>Showing on Google Maps</b><small>"sweet shop near me"</small></span></div>
      </div>
    </div>
  </div>
</section>

<div class="marquee" aria-hidden="true"><div class="marquee__track">{"".join(f"<span>{w}</span>" for w in ["Clinics", "Salons", "Sweet shops", "Restaurants", "Gyms", "Coaching classes", "Showrooms", "Kirana", "Opticians", "Boutiques"] * 2)}</div></div>

<section class="section"><div class="wrap search">
  <div class="search__photo" data-clip>
    <img src="/img/hero.webp" alt="Shop owner checking his phone outside his shop" data-parallax="10" loading="lazy">
    <div class="gsearch" aria-hidden="true">
      <div class="gsearch__box">{ic("seo")}<span class="gsearch__q" data-q="sweet shop near me">sweet shop near me</span></div>
      <div class="results">
        <div class="res"><i></i><span><b>Gupta Mithai Bhandar</b><small>3.9 ★ · 2.4 km</small></span></div>
        <div class="res"><i></i><span><b>Royal Sweets</b><small>4.1 ★ · 3.1 km</small></span></div>
        <div class="res"><i></i><span><b>New Bombay Farsan</b><small>No website</small></span></div>
        <div class="res res--you"><i>{pin(fill="#fff")}</i><span><b>Your business</b><small>4.8 ★ · Open now · 1.2 km</small></span><em>Website</em></div>
      </div>
    </div>
  </div>
  <div>
    <span class="eyebrow">The problem</span>
    <h2 class="h-lg mt-s" data-split>Your customers are searching. Are you there?</h2>
    <p class="lead mt-m" data-reveal>Every day, people near you type "near me" into Google. They call the first business that looks trusted. If you have no website and a weak Google listing, that call goes to someone else.</p>
    <div class="search__points" data-stagger>
      <div class="point"><span class="point__n">1</span><div><h3>No website</h3><p>Customers can't check your work, prices or timings, so they pick someone who shows it.</p></div></div>
      <div class="point"><span class="point__n">2</span><div><h3>Weak Google listing</h3><p>Missing photos, wrong hours and no posts. You fall below businesses that look active.</p></div></div>
      <div class="point"><span class="point__n">3</span><div><h3>No time for it</h3><p>You run the business. Websites, SEO and Google take hours you don't have. That is our job.</p></div></div>
    </div>
  </div>
</div></section>

<section class="section map-sec"><div class="wrap">
  <div class="center"><span class="eyebrow">The fix</span>
  <h2 class="h-lg mt-s" data-split>We put you on the map. Literally.</h2>
  <p class="lead mt-m" data-reveal>A proper website plus an optimised Google Business Profile. Together they help you stand out when someone nearby is ready to buy.</p></div>
  <div class="mapwrap">{map_svg()}</div>
  <div class="stats">
    <div class="stat"><b data-count data-count-to="4">4</b><p>SEO blogs added to your site every month, so Google keeps seeing fresh content.</p></div>
    <div class="stat"><b data-count data-count-to="2">2</b><p>Edits every month. New offer, new photo, new price. Just WhatsApp us.</p></div>
    <div class="stat"><b data-count data-count-to="0">0</b><p>Lock-in. Pay monthly and stay because it works, not because you're stuck.</p></div>
  </div>
</div></section>

<section class="section hscroll" aria-label="Everything included">
  <div class="wrap hscroll__head">
    <div><span class="eyebrow">Everything included</span><h2 class="h-lg mt-s" data-split>One plan. Your whole online presence.</h2></div>
    <a class="link-arrow" href="/services">Explore services <span>→</span></a>
  </div>
  <div class="hscroll__track">{"".join(feats)}</div>
</section>

<section class="section price"><div class="wrap">
  <div class="price__big">
    <div class="price__label"><span class="a" style="position:absolute;left:50%;translate:-50% 0;white-space:nowrap">What agencies often ask upfront</span><span class="b" style="position:absolute;left:50%;translate:-50% 0;white-space:nowrap">What you pay with Zora Growth</span></div>
    <div class="price__num">₹<b>999</b><small class="pm">/month</small></div>
    <p class="price__strike">Website, Google, SEO and blogs. <s>Big upfront fees</s> gone.</p>
  </div>
  <div class="plans">
    <div class="plan">
      <h3>Monthly</h3><div class="plan__p">₹999<small> /month</small></div>
      <p class="plan__sub">+ ₹1,499 one-time setup</p>
      <ul><li>Everything included</li><li>No lock-in</li><li>Price locked while active</li><li>Free preview before you pay</li></ul>
      {btn_wa("Start monthly", "Hi Zora Growth, I want the monthly plan. Please build my free preview.", "btn btn--ghost btn--lg")}
    </div>
    <div class="plan plan--hot"><span class="plan__tag">Save ₹3,488</span>
      <h3>Yearly</h3><div class="plan__p">₹9,999<small> /year</small></div>
      <p class="plan__sub">Setup fee waived · works out to ₹833 a month</p>
      <ul><li>Everything included</li><li>Setup fee waived</li><li>Price locked while active</li><li>Free preview before you pay</li></ul>
      {btn_wa("Start yearly", "Hi Zora Growth, I want the yearly plan. Please build my free preview.", "btn btn--wa btn--lg")}
    </div>
  </div>
  <p class="center mt-m" style="font-size:14.5px">No GST added. Prices are final. <a href="/pricing" style="color:#fff;text-decoration:underline">Full pricing details</a></p>
</div></section>

<section class="section"><div class="wrap">
  <div class="hscroll__head"><div><span class="eyebrow">Who it's for</span><h2 class="h-lg mt-s" data-split>Built for the businesses on your street.</h2></div><a class="link-arrow" href="/industries">All industries <span>→</span></a></div>
  <div class="ind-grid">{inds}</div>
</div></section>

<section class="section lilac"><div class="wrap" style="max-width:980px">
  <span class="eyebrow">How it works</span>
  <h2 class="h-lg mt-s" data-split>See it first. Pay only if you like it.</h2>
  {timeline()}
  <div class="mt-m"><a class="link-arrow" href="/how-it-works">More on how it works <span>→</span></a></div>
</div></section>

{faq_block(faqs)}
{cta()}
'''
    ld = [faq_ld(faqs), {"@type": "Service", "name": "Website, Google Business Profile and SEO plan", "provider": {"@id": SITE + "/#org"}, "areaServed": "IN",
          "offers": [{"@type": "Offer", "name": "Monthly", "price": "999", "priceCurrency": "INR"}, {"@type": "Offer", "name": "Yearly", "price": "9999", "priceCurrency": "INR"}]}]
    page("/", "Zora Growth | Website, Google and SEO for local businesses at ₹999/month", "Get found on Google. Zora Growth builds your custom website, sets up your Google Business Profile and adds 4 SEO blogs every month. ₹999 a month, no lock-in, free preview.", body, dark=True, ld=ld)

STEPS = [
 ("Message us on WhatsApp", "Send your business name, what you do and your area. Add your logo and a few photos if you have them.", "2 minutes of your time"),
 ("We build a free preview", "We design your website and write the text for you. You get a private preview link to see it on your phone.", "Free, no payment"),
 ("Like it? Go live", "Ask for changes until it feels right. Then pay the setup and first month, or the yearly plan, and we launch on your own domain.", "Domain in your name"),
 ("We keep you growing", "We set up your Google Business Profile, post 4 SEO blogs every month and make your edits. You focus on customers.", "Every month"),
]
def timeline(steps=STEPS):
    s = "".join(f'<div class="tl__step"><span class="tl__dot">{i + 1}</span><div><h3>{t}</h3><p>{d}</p><span class="tag">{tag}</span></div></div>' for i, (t, d, tag) in enumerate(steps))
    return f'<div class="tl"><div class="tl__line"><div class="tl__fill"></div></div>{s}</div>'

# --------------------------------------------------------------- PRICING
def pricing():
    faqs = [
     ("What does the ₹1,499 setup fee cover?", "Designing your site, writing the text, connecting your domain and setting up your Google Business Profile. It is charged once on the monthly plan and waived on the yearly plan."),
     ("Will the price go up later?", "No. Your price stays the same as long as your plan is active and paid."),
     ("Can I switch from monthly to yearly?", "Yes. Message us and we'll move you over at your next billing date."),
     ("How do I pay?", "Monthly plans are paid in advance by autopay. Yearly plans are paid upfront for 12 months."),
     ("Is there any hidden cost?", "No. The only optional extra is business email, which is a paid add-on if you want it."),
     ("Is GST extra?", "No GST is added. The price you see is the price you pay."),
    ]
    rows = [
     ("Upfront cost", "₹1,499 setup, or ₹0 on yearly", "Big one-time fee", "Low, but basic"),
     ("Monthly cost", "₹999, everything included", "Extra for hosting and SEO", "Usually none, and no support"),
     ("Google Business Profile", "Set up and optimised", "Often extra", "Rarely"),
     ("Fresh SEO blogs", "4 every month", "Separate retainer", "No"),
     ("Edits after launch", "2 every month", "Charged per change", "Hard to reach"),
     ("See it before paying", "Yes, free preview", "Rarely", "Rarely"),
     ("Domain ownership", "Always yours", "Varies", "Varies"),
    ]
    trs = "".join(f"<tr><td>{a}</td><td class='us'>{b}</td><td>{c}</td><td>{d}</td></tr>" for a, b, c, d in rows)
    inc = "".join(f"<li>{t}</li>" for _, t, _ in INCLUDED) + "<li>Enquiry form and Google Maps on your site</li>"
    body = f'''
<section class="phero phero--center phero--dark" data-hero style="padding-bottom:40px">
  <div class="wrap">
    <span class="eyebrow" data-hero-fade>Pricing</span>
    <h1 class="mt-s" data-hero-split>One plan. Everything included.</h1>
    <p class="lead" data-hero-fade>No packages to compare, no hidden extras. Pick monthly or save with yearly.</p>
  </div>
</section>
<section class="section price" style="padding-top:20px"><div class="wrap">
  <div class="plans" style="margin-top:20px">
    <div class="plan">
      <h3>Monthly</h3><div class="plan__p">₹999<small> /month</small></div>
      <p class="plan__sub">+ ₹1,499 one-time setup</p>
      <ul>{inc}<li>No lock-in</li></ul>
      {btn_wa("Start monthly", "Hi Zora Growth, I want the monthly plan. Please build my free preview.", "btn btn--ghost btn--lg")}
    </div>
    <div class="plan plan--hot"><span class="plan__tag">Best value · Save ₹3,488</span>
      <h3>Yearly</h3><div class="plan__p">₹9,999<small> /year</small></div>
      <p class="plan__sub">Setup fee waived · about ₹833 a month</p>
      <ul>{inc}<li>Setup fee waived</li></ul>
      {btn_wa("Start yearly", "Hi Zora Growth, I want the yearly plan. Please build my free preview.", "btn btn--wa btn--lg")}
    </div>
  </div>
  <p class="center mt-m" style="font-size:15px">No GST added · Price locked while your plan is active · Free preview before you pay</p>
</div></section>

<section class="section"><div class="wrap">
  <div class="center"><span class="eyebrow">Compare</span><h2 class="h-lg mt-s" data-split>Why local businesses pick Zora Growth</h2></div>
  <div class="tablewrap" data-reveal><table class="compare"><thead><tr><th></th><th class="us">Zora Growth</th><th>Typical agency</th><th>Cheap one-off site</th></tr></thead><tbody>{trs}</tbody></table></div>
</div></section>

<section class="section white"><div class="wrap">
  <div><span class="eyebrow">Good to know</span><h2 class="h-md mt-s" data-split>What's included, and what isn't.</h2>
    <p class="lead mt-m" data-reveal>This plan is built for local businesses that want calls, WhatsApp messages and walk-ins.</p></div>
  <div class="cards cards--2">
    <div class="card" data-reveal><h3>Included</h3><ul class="ticks">{inc}</ul></div>
    <div class="card" data-reveal><h3>Not included</h3><ul class="ticks ticks--x"><li>Online store and payments</li><li>Logo design</li><li>Business email (paid add-on)</li><li>Photography and video</li></ul></div>
  </div>
</div></section>
{faq_block(faqs, "Pricing questions")}
{cta()}'''
    ld = [faq_ld(faqs), {"@type": "Product", "name": "Zora Growth website plan", "brand": {"@id": SITE + "/#org"}, "description": "Custom website, Google Business Profile, SEO and 4 blogs a month.",
          "offers": [{"@type": "Offer", "price": "999", "priceCurrency": "INR", "name": "Monthly", "availability": "https://schema.org/InStock", "url": SITE + "/pricing"}, {"@type": "Offer", "price": "9999", "priceCurrency": "INR", "name": "Yearly", "availability": "https://schema.org/InStock", "url": SITE + "/pricing"}]}]
    page("/pricing", "Pricing | ₹999 a month website, Google and SEO | Zora Growth", "One simple plan: ₹999 a month plus ₹1,499 setup, or ₹9,999 a year with setup waived. Website, domain, hosting, Google Business Profile, SEO and 4 blogs a month.", body, active="pricing", dark=True, ld=ld)

# --------------------------------------------------------------- HOW IT WORKS
def how():
    faqs = [
     ("How long does the preview take?", "We start as soon as we have your details. Send your logo and photos early and things move faster."),
     ("What do I need to send?", "Business name, what you sell, your area and timings, your phone number, plus your logo and a few photos if you have them."),
     ("Who writes the website text?", "We do. You just check it and tell us what to change."),
     ("What happens with Google verification?", "Google sends the verification to the owner, so we'll guide you through that one step. Everything else is on us."),
     ("How do edits work after launch?", "Send the change on WhatsApp. You get 2 text or image edits every month."),
    ]
    need = [("form", "Your basics", "Business name, what you do, area, timings and phone number."), ("eye", "Logo and photos", "Your logo and a few photos of your shop, team or work. No logo? Your name in a clean font works too."), ("pin", "Google access", "Help us with Google's verification, which only the owner can complete.")]
    cards = "".join(f'<div class="card"><div class="card__ic">{ic(a)}</div><h3>{b}</h3><p>{c}</p></div>' for a, b, c in need)
    body = f'''
{phero([("Home", "/"), ("How it works", None)], "How it works", "From WhatsApp message to website, without the headache.", "No meetings, no forms, no tech talk. You send a message, we do the rest, and you see everything before you pay.", "shopkeeper", "Free preview first", "You pay only if you like it")}
<section class="section lilac"><div class="wrap" style="max-width:980px">
  <span class="eyebrow">The 4 steps</span><h2 class="h-lg mt-s" data-split>Simple, start to finish.</h2>
  {timeline()}
</div></section>
<section class="section"><div class="wrap">
  <span class="eyebrow">What we need from you</span><h2 class="h-lg mt-s" data-split>Three things. That's it.</h2>
  <div class="cards" data-stagger>{cards}</div>
</div></section>
<section class="section dark"><div class="wrap split">
  <div class="media" data-clip><img src="/img/vendor.webp" alt="Shop owner writing in his ledger" data-parallax="10" loading="lazy"></div>
  <div><span class="eyebrow">After launch</span><h2 class="h-md mt-s" data-split>We don't disappear after the site goes live.</h2>
  <ul class="ticks" data-stagger><li>4 SEO blogs written and posted every month</li><li>2 text or image edits every month</li><li>Hosting, SSL and renewals handled</li><li>Your Google Business Profile kept accurate</li><li>Reach us on WhatsApp, the way you already work</li></ul></div>
</div></section>
{faq_block(faqs)}
{cta()}'''
    ld = [faq_ld(faqs), {"@type": "HowTo", "name": "How to get your business website with Zora Growth", "step": [{"@type": "HowToStep", "position": i + 1, "name": t, "text": d} for i, (t, d, _) in enumerate(STEPS)]}]
    page("/how-it-works", "How it works | Free preview, then go live | Zora Growth", "Message us on WhatsApp, get a free website preview, go live when you like it, and we keep growing you with SEO every month.", body, active="how", ld=ld, img="shopkeeper")

# --------------------------------------------------------------- SERVICES
SVC = {
 "website": dict(img="hero", h1="A custom website that gets you calls.", lead="Not a template with your name pasted in. A fast, mobile-first site designed for your business, with every page you need.",
   badge=("All the pages you need", "Home, services, gallery, contact and more"),
   ticks=["Custom design in your brand colours", "All the pages you need", "Mobile-first and fast loading", "Call, WhatsApp and enquiry buttons on every page", "Google Maps and directions", "Domain in your name, hosting and SSL included", "We write the text for you"],
   cards=[("phone", "Built to make the phone ring", "Big tap-to-call and WhatsApp buttons, clear prices and timings. Visitors know exactly what to do."), ("spark", "Looks like a big brand", "Clean, modern design that makes customers trust you before they even walk in."), ("chart", "Ready for Google", "Proper titles, structure and speed from day one, so search engines understand your business.")],
   faqs=[("How many pages do I get?", "All the pages you need for your business: home, services, about, gallery, contact and more."), ("Can I see the design before paying?", "Yes. We build a free preview first."), ("Can I change things later?", "Yes, you get 2 text or image edits every month.")],
   title="Custom website design for local businesses", desc="A custom, mobile-first business website with call and WhatsApp buttons, domain, hosting and SSL. Part of the ₹999 a month Zora Growth plan."),
 "google-business-profile": dict(img="market", h1="Show up on Google Maps when people search nearby.", lead="Your Google Business Profile is often the first thing customers see. We set it up properly and make it work for you.",
   badge=("Google Maps ready", "Photos, hours, services and more"),
   ticks=["Profile created or claimed", "Right categories and services", "Photos, timings and description added", "Linked to your new website", "Review link you can share with customers", "Kept accurate when things change"],
   cards=[("pin", "Get on the map", "Show up for searches like \"near me\" in your area, with your location, hours and photos."), ("star", "Collect reviews", "A simple review link to share on WhatsApp, so happy customers can vouch for you."), ("phone", "Calls and directions", "Customers can call, message or get directions straight from Google.")],
   faqs=[("I already have a Google listing. Can you fix it?", "Yes. We'll improve what's there: categories, photos, description and links."), ("Do you need my Google password?", "No. You add us as a manager, and the profile stays in your name."), ("Can you guarantee the top spot on Maps?", "No one can guarantee rankings. We set up everything Google looks for to give you the best chance.")],
   title="Google Business Profile setup and optimisation", desc="We set up and optimise your Google Business Profile so you show on Google Maps for nearby searches. Included in the Zora Growth ₹999 plan."),
 "seo": dict(img="vendor", h1="SEO done properly, without the jargon.", lead="We set up everything Google needs to find, read and trust your website, then keep it fresh every month.",
   badge=("Indexed on Google", "Search Console set up for you"),
   ticks=["Page titles and descriptions written for local searches", "Fast loading and mobile-friendly", "Structured data so Google understands your business", "Sitemap submitted and pages indexed", "Google Search Console set up", "Local keywords for your area and services"],
   cards=[("seo", "Found for the right searches", "We target what your customers actually type, like your service plus your area."), ("clock", "Fast everywhere", "Light pages that load quickly even on slow mobile data."), ("blog", "Fresh every month", "Your 4 monthly blogs keep adding helpful pages Google can show.")],
   faqs=[("How long does SEO take?", "SEO builds over months, not days. Fresh content each month helps it keep building."), ("Do you guarantee rankings?", "No. Anyone who guarantees rankings is guessing. We follow good practice and keep your site active."), ("Do I need to do anything?", "No. Just tell us if your services or prices change.")],
   title="Local SEO and Google indexing for small businesses", desc="Local SEO setup, Google indexing, Search Console and structured data for your business website. Part of the Zora Growth ₹999 plan."),
 "blogs": dict(img="coaching", h1="4 SEO blogs a month, written and posted for you.", lead="Helpful articles on the questions your customers search for. More pages, more chances to be found.",
   badge=("4 posts every month", "Topics picked for your customers"),
   ticks=["4 new articles every month", "Topics based on what your customers search", "You can suggest topics anytime", "Written in simple, clear English", "Posted automatically on your site", "Linked to your services and contact"],
   cards=[("blog", "Answers your customers want", "Like \"How often should I get a dental check-up?\" for a clinic, or \"Best time to book a bridal package\" for a salon."), ("chart", "More ways to be found", "Every article is a new page Google can show for a new search."), ("users", "Builds trust", "Shows customers you know your work before they ever call.")],
   faqs=[("Who chooses the topics?", "We do, based on what your customers search. You can suggest topics anytime."), ("Can I edit a blog after it's posted?", "Yes. A change to a published post counts as one of your monthly edits."), ("Do unused blogs carry over?", "Blogs are posted on schedule every month, so there's nothing to carry over.")],
   title="SEO blog writing for local businesses, 4 posts a month", desc="Four SEO blog posts written and published on your website every month, on topics your customers search. Included in the Zora Growth ₹999 plan."),
}

def service(slug, name, icn):
    s = SVC[slug]
    others = "".join(f'<a class="card" href="/services/{o}"><div class="card__ic">{ic(oi)}</div><h3>{on}</h3><span class="link-arrow">Learn more <span>→</span></span></a>' for o, on, oi in SERVICES if o != slug)
    cards = "".join(f'<div class="card"><div class="card__ic">{ic(a)}</div><h3>{b}</h3><p>{c}</p></div>' for a, b, c in s["cards"])
    ticks = "".join(f"<li>{t}</li>" for t in s["ticks"])
    body = f'''
{phero([("Home", "/"), ("Services", "/services"), (name, None)], name, s["h1"], s["lead"], s["img"], *s["badge"])}
<section class="section"><div class="wrap">
  <span class="eyebrow">Why it matters</span><h2 class="h-lg mt-s" data-split>What it does for your business</h2>
  <div class="cards" data-stagger>{cards}</div>
</div></section>
<section class="section dark"><div class="wrap split">
  <div><span class="eyebrow">What you get</span><h2 class="h-md mt-s" data-split>Included in your ₹999 plan</h2><ul class="ticks" data-stagger>{ticks}</ul>
    <div class="btns mt-m">{btn_wa()}</div></div>
  <div class="media media--tall" data-clip><img src="/img/{s["img"]}.webp" alt="" data-parallax="10" loading="lazy"></div>
</div></section>
<section class="section"><div class="wrap">
  <span class="eyebrow">Also in the plan</span><h2 class="h-md mt-s" data-split>Everything works better together</h2>
  <div class="cards" data-stagger>{others}</div>
</div></section>
{faq_block(s["faqs"])}
{cta()}'''
    ld = [faq_ld(s["faqs"]), {"@type": "Service", "name": s["title"], "serviceType": name, "provider": {"@id": SITE + "/#org"}, "areaServed": "IN", "offers": {"@type": "Offer", "price": "999", "priceCurrency": "INR"}}]
    page(f"/services/{slug}", f"{s['title']} | Zora Growth", s["desc"], body, ld=ld, img=s["img"])

def services_index():
    cards = "".join(f'<a class="card" href="/services/{s}"><div class="card__ic">{ic(i)}</div><h3>{n}</h3><p>{SVC[s]["lead"]}</p><span class="link-arrow">Learn more <span>→</span></span></a>' for s, n, i in SERVICES)
    extras = "".join(f'<div class="card"><div class="card__ic">{ic(a)}</div><h3>{b}</h3><p>{c}</p></div>' for a, b, c in INCLUDED[4:])
    body = f'''
{phero([("Home", "/"), ("Services", None)], "Services", "Everything you need online. One plan.", "Website, Google, SEO and fresh content, all handled for you for ₹999 a month.", "market", "₹999 a month", "Everything below is included")}
<section class="section"><div class="wrap"><span class="eyebrow">Core services</span><h2 class="h-lg mt-s" data-split>The four things that get you found</h2><div class="cards cards--2" data-stagger>{cards}</div></div></section>
<section class="section lilac"><div class="wrap"><span class="eyebrow">Also included</span><h2 class="h-md mt-s" data-split>The boring stuff, handled</h2><div class="cards cards--4" data-stagger>{extras}</div></div></section>
{cta()}'''
    page("/services", "Services | Website, Google Business Profile, SEO and blogs | Zora Growth", "Custom website, Google Business Profile, local SEO and 4 blogs a month, plus domain, hosting, SSL and edits. One plan at ₹999 a month.", body, img="market")

# --------------------------------------------------------------- INDUSTRIES
IND = {
 "clinics": dict(short="Patients search for doctors near them. Be the one they trust.", h1="More patients for your clinic, from Google.", lead="When someone needs a doctor or dentist, they search on their phone and pick the clinic that looks trusted. Let that be you.",
   searches=["dentist near me", "skin clinic in [your area]", "child specialist open now", "physiotherapy near me"],
   pains=[("No timings online", "Patients don't know when you're open, so they call someone else."), ("No trust signals", "Without photos, doctor profiles and reviews, new patients hesitate."), ("Calls go to big chains", "Hospital chains show up everywhere. A good site and listing level the field.")],
   ticks=["Doctor profiles and qualifications", "Treatments and services pages", "Clinic timings and holidays", "Appointment requests by call or WhatsApp", "Directions and parking info", "Health blogs that answer patient questions"]),
 "salons": dict(short="Show your work, your prices and get booked on WhatsApp.", h1="Fill your salon chairs with customers from Google.", lead="People choose salons by photos, reviews and prices. Show your best work and make booking a single tap.",
   searches=["salon near me", "bridal makeup in [your area]", "hair spa price", "unisex salon open now"],
   pains=[("Work hidden on Instagram", "Not everyone finds your Instagram. A website shows your work to everyone who searches."), ("Price questions all day", "A clear services and price page saves you hours on the phone."), ("Losing bridal bookings", "Brides compare carefully. A proper site makes you look premium.")],
   ticks=["Services and price list", "Gallery of your best looks", "Bridal and party packages page", "Booking on WhatsApp", "Team and stylist profiles", "Beauty blogs your customers search for"]),
 "restaurants": dict(short="Hungry people search nearby. Show your menu and get the order.", h1="More orders and walk-ins for your restaurant or sweet shop.", lead="Your menu, timings and location, right where hungry customers look. With a tap to call or WhatsApp for orders.",
   searches=["sweet shop near me", "best thali in [your area]", "cake shop open now", "catering for wedding near me"],
   pains=[("Menu only on apps", "Delivery apps take a cut. Your own site brings direct orders and bulk enquiries."), ("Festival orders missed", "Diwali boxes, wedding sweets, party orders. A site captures them all year."), ("Wrong info on Google", "Old timings and missing photos cost you walk-ins every day.")],
   ticks=["Menu with photos and prices", "Bulk, party and festival order page", "Order or reserve on WhatsApp", "Timings, location and directions", "Google reviews shown on your site", "Food blogs for festivals and occasions"]),
 "shops": dict(short="Kirana, boutiques, showrooms. Turn searches into walk-ins.", h1="Bring more customers into your shop.", lead="Whether you run a kirana, a boutique, a mobile store or a furniture showroom, customers check online before they visit.",
   searches=["mobile shop near me", "saree shop in [your area]", "furniture showroom near me", "hardware store open now"],
   pains=[("Customers can't see your range", "Show your best products and brands so people know you have what they need."), ("Lost to big stores", "Big chains are online. A strong local presence helps you compete on your own street."), ("Same questions daily", "Timings, brands, delivery. Answer them once on your site.")],
   ticks=["Product and brand showcase", "Offers and festival sale page", "WhatsApp enquiry for stock and prices", "Timings, location and directions", "Home delivery info", "Blogs on buying guides for your products"]),
 "gyms": dict(short="Show your space, trainers and plans. Get more sign-ups.", h1="More members for your gym or fitness studio.", lead="People join the gym that looks good, is close by and has clear plans. Show all three and make joining easy.",
   searches=["gym near me", "yoga classes in [your area]", "gym fees monthly", "personal trainer near me"],
   pains=[("Fees are a mystery", "People skip gyms that hide their prices. Clear plans bring more enquiries."), ("Space not shown well", "Good photos of your equipment and space sell memberships."), ("Trial requests lost", "A simple free-trial button on WhatsApp turns visitors into members.")],
   ticks=["Membership plans and pricing", "Trainers and classes", "Photos of your space and equipment", "Free trial request on WhatsApp", "Timings and location", "Fitness blogs that attract local searches"]),
 "coaching": dict(short="Parents and students search first. Look like the best choice.", h1="More admissions for your coaching or tuition classes.", lead="Parents research before they choose. Show your results, faculty and batches so they pick you with confidence.",
   searches=["maths tuition near me", "NEET coaching in [your area]", "spoken English classes", "class 10 tuition fees"],
   pains=[("Results not visible", "Your toppers and results are your best ad. Put them where parents look."), ("Batch details by phone only", "List batches, timings and fees online and get better-informed enquiries."), ("Admission season rush", "A site works all year, so you're ready when parents start searching.")],
   ticks=["Courses and batch timings", "Results and toppers", "Faculty profiles", "Admission enquiry on WhatsApp", "Fees and demo class info", "Study blogs students and parents search for"]),
}

def industry(slug, name, img):
    d = IND[slug]
    pains = "".join(f'<div class="card"><div class="card__ic">{ic("eye")}</div><h3>{a}</h3><p>{b}</p></div>' for a, b in d["pains"])
    ticks = "".join(f"<li>{t}</li>" for t in d["ticks"])
    srch = "".join(f'<div class="res"><i>{pin(fill="#fff")}</i><span><b>"{q}"</b><small>We help you show up for searches like this</small></span></div>' for q in d["searches"])
    others = "".join(f'<a class="ind" href="/industries/{s}"><img src="/img/{im}.webp" alt="" loading="lazy"><span class="ind__go">{ic("arrow")}</span><div class="ind__c"><h3>{n.split(" and ")[0]}</h3><p>{IND[s]["short"]}</p></div></a>' for s, n, im in INDUSTRIES if s != slug)[:3 * 400]
    other_list = [x for x in INDUSTRIES if x[0] != slug][:3]
    others = "".join(f'<a class="ind" href="/industries/{s}"><img src="/img/{im}.webp" alt="" loading="lazy"><span class="ind__go">{ic("arrow")}</span><div class="ind__c"><h3>{n.split(" and ")[0]}</h3><p>{IND[s]["short"]}</p></div></a>' for s, n, im in other_list)
    faqs = [(f"Do you work with {name.lower()} outside Surat?", "Yes. We work with local businesses across India, all over WhatsApp."), ("What does it cost?", "₹999 a month plus a ₹1,499 one-time setup, or ₹9,999 a year with setup waived. No GST added."), ("Can I see a preview first?", "Yes. We build a free preview of your website before you pay anything.")]
    body = f'''
{phero([("Home", "/"), ("Industries", "/industries"), (name, None)], f"For {name.lower()}", d["h1"], d["lead"], img, "₹999 a month", "Website, Google and SEO included")}
<section class="section"><div class="wrap">
  <span class="eyebrow">Sound familiar?</span><h2 class="h-lg mt-s" data-split>What's costing you customers right now</h2>
  <div class="cards" data-stagger>{pains}</div>
</div></section>
<section class="section dark"><div class="wrap split">
  <div><span class="eyebrow">Your website includes</span><h2 class="h-md mt-s" data-split>Built for {name.lower()}</h2><ul class="ticks" data-stagger>{ticks}</ul><div class="btns mt-m">{btn_wa()}</div></div>
  <div class="gsearch" style="position:relative;inset:auto" data-reveal><div class="gsearch__box">{ic("seo")}<span>What your customers search</span></div><div class="results" style="height:auto;display:grid;gap:8px">{srch.replace('class="res"', 'class="res res--you" style="position:relative"')}</div></div>
</div></section>
<section class="section"><div class="wrap">
  <div class="hscroll__head"><div><span class="eyebrow">More industries</span><h2 class="h-md mt-s" data-split>We also help</h2></div><a class="link-arrow" href="/industries">All industries <span>→</span></a></div>
  <div class="ind-grid">{others}</div>
</div></section>
{faq_block(faqs)}
{cta()}'''
    ld = [faq_ld(faqs), {"@type": "Service", "name": f"Website and Google growth for {name.lower()}", "provider": {"@id": SITE + "/#org"}, "areaServed": "IN", "audience": {"@type": "BusinessAudience", "name": name}, "offers": {"@type": "Offer", "price": "999", "priceCurrency": "INR"}}]
    page(f"/industries/{slug}", f"Websites for {name.lower()} | ₹999 a month | Zora Growth", f"{d['h1']} Custom website, Google Business Profile and SEO for {name.lower()} in India. ₹999 a month, free preview.", body, ld=ld, img=img)

def industries_index():
    grid = "".join(f'<a class="ind" href="/industries/{s}"><img src="/img/{im}.webp" alt="" loading="lazy"><span class="ind__go">{ic("arrow")}</span><div class="ind__c"><h3>{n.split(" and ")[0]}</h3><p>{IND[s]["short"]}</p></div></a>' for s, n, im in INDUSTRIES)
    body = f'''
{phero([("Home", "/"), ("Industries", None)], "Industries", "Made for the businesses that keep India running.", "If customers come to you, call you or message you, Zora Growth helps more of them find you first.", "shop", "Local businesses", "Across India")}
<section class="section"><div class="wrap"><span class="eyebrow">Pick your business</span><h2 class="h-lg mt-s" data-split>Who we help</h2><div class="ind-grid">{grid}</div>
<p class="lead mt-l" data-reveal>Don't see your business? Opticians, tailors, pet shops, CA firms, interior designers and more all fit. <a class="link-arrow" href="{wa("Hi Zora Growth, I run a different kind of business. Can you help?")}" target="_blank" rel="noopener">Ask us on WhatsApp <span>→</span></a></p></div></section>
{cta()}'''
    page("/industries", "Industries we serve | Clinics, salons, shops, restaurants, gyms, coaching | Zora Growth", "Websites, Google Business Profile and SEO for clinics, salons, restaurants, shops, gyms and coaching classes across India. ₹999 a month.", body, img="shop")

# --------------------------------------------------------------- ABOUT
def about():
    vals = [("Clear", "Simple English, no jargon. You always know what you're paying for and what you get."), ("Confident", "We know what works for local businesses online, and we do it properly."), ("Warm", "We're on WhatsApp, the way you already talk to customers and suppliers."), ("Practical", "Only what brings customers. No fancy extras you'll never use.")]
    cards = "".join(f'<div class="card"><h3>{a}</h3><p>{b}</p></div>' for a, b in vals)
    body = f'''
{phero([("Home", "/"), ("About", None)], "About Zora Growth", "Big-brand online presence. Local-business price.", "Zora Growth exists so every local business in India can look as good online as the big chains, without the big bills.", "streetfood", "Built in Surat", "For local businesses everywhere")}
<section class="section"><div class="wrap split">
  <div class="media media--tall" data-clip><img src="/img/shop.webp" alt="Colourful bangle and fashion stall in an Indian market" data-parallax="10" loading="lazy"></div>
  <div class="stack"><span class="eyebrow">Why we started</span>
    <h2 class="h-md" data-split>Great businesses were losing customers to worse ones with better websites.</h2>
    <p class="lead" data-reveal>We kept seeing it. A sweet shop with the best kaju katli in the city, a dentist with gentle hands, a tailor with perfect fittings. All invisible online, while others with average service and a good website took the calls.</p>
    <p class="lead" data-reveal>Agencies charge too much upfront. Cheap freelancers build a site and vanish. So we built one simple plan that covers everything and keeps working every month.</p>
  </div>
</div></section>
<section class="section lilac"><div class="wrap"><span class="eyebrow">How we work</span><h2 class="h-lg mt-s" data-split>What you can expect from us</h2><div class="cards cards--4" data-stagger>{cards}</div></div></section>
<section class="section"><div class="wrap center"><span class="eyebrow">Our promise</span><h2 class="h-lg mt-s" data-split>You see it before you pay. Always.</h2><p class="lead mt-m" data-reveal>And we'll never promise you a Google ranking. Anyone who does is guessing. We promise good work, done properly, every month.</p></div></section>
{cta()}'''
    page("/about", "About | Zora Growth", "Zora Growth gives local businesses in India a big-brand online presence: website, Google and SEO for ₹999 a month.", body, active="about", img="streetfood")

# --------------------------------------------------------------- CONTACT
def contact():
    types = "".join(f"<option>{n}</option>" for _, n, _ in INDUSTRIES) + "<option>Other</option>"
    body = f'''
<section class="phero" data-hero style="padding-bottom:20px"><div class="wrap">
  <nav class="crumbs" aria-label="Breadcrumb" data-hero-fade><a href="/">Home</a> / <span>Contact</span></nav>
  <span class="eyebrow" data-hero-fade>Contact</span>
  <h1 class="mt-s" data-hero-split>Let's get you found.</h1>
  <p class="lead" data-hero-fade>WhatsApp is the fastest. Tell us about your business and we'll start your free preview.</p>
</div></section>
<section class="section" style="padding-top:40px"><div class="wrap contact">
  <div class="cbox" data-stagger>
    <a href="{wa()}" target="_blank" rel="noopener"><i style="background:var(--wa)">{WA_SVG}</i><span><b>WhatsApp</b><small>{PHONE_TXT} · fastest reply</small></span></a>
    <a href="tel:+{WA_NUM}"><i style="background:var(--violet)">{ic("phone")}</i><span><b>Call us</b><small>{PHONE_TXT}</small></span></a>
    <a href="mailto:{EMAIL}"><i style="background:var(--orange)">{ic("mail")}</i><span><b>Email</b><small>{EMAIL}</small></span></a>
  </div>
  <form class="form" id="enquiry" data-reveal>
    <h2>Get your free preview</h2>
    <div class="row2"><div class="field"><label for="f-name">Your name</label><input id="f-name" name="name" required autocomplete="name"></div>
    <div class="field"><label for="f-phone">Phone</label><input id="f-phone" name="phone" type="tel" required autocomplete="tel" inputmode="tel"></div></div>
    <div class="field"><label for="f-biz">Business name</label><input id="f-biz" name="business" required autocomplete="organization"></div>
    <div class="row2"><div class="field"><label for="f-type">Type of business</label><select id="f-type" name="type">{types}</select></div>
    <div class="field"><label for="f-city">City and area</label><input id="f-city" name="city" autocomplete="address-level2"></div></div>
    <div class="field"><label for="f-note">Anything else? (optional)</label><textarea id="f-note" name="note"></textarea></div>
    <button class="btn btn--wa btn--lg" type="submit">{WA_SVG}Send on WhatsApp</button>
    <small>This opens WhatsApp with your details filled in. Nothing is stored on this website.</small>
  </form>
</div></section>
{cta()}'''
    page("/contact", "Contact | WhatsApp +91 96645 80272 | Zora Growth", "Contact Zora Growth on WhatsApp or call +91 96645 80272 for a free website preview for your business.", body, img="hero")

# --------------------------------------------------------------- GUIDES
GUIDES = [
 dict(slug="get-your-business-on-google-maps", img="market", cat="Google Maps", mins=5,
   title="How to get your business on Google Maps", excerpt="A simple, step by step guide to creating and verifying your Google Business Profile, and the details that help you show up nearby.",
   body='''<p>When someone nearby searches "near me", Google shows a map with a few businesses on it. Those businesses get most of the calls. Getting on that map starts with a free <strong>Google Business Profile</strong>.</p>
<h2>1. Check if you already have a profile</h2><p>Search your business name on Google Maps. Many businesses already have a listing that a customer or Google created. If you find yours, choose "Claim this business" instead of making a new one. Two listings for one business confuse Google and customers.</p>
<h2>2. Create or claim your profile</h2><p>Go to Google Business Profile and sign in with a Google account you will keep for the long term. Enter your exact business name, the main category that describes you best, and your address if customers visit you.</p>
<h2>3. Verify that you are the owner</h2><p>Google needs to confirm that you really run the business. Depending on your business, this can be a video of your shop, a phone call, a text or a postcard. Only the owner can do this step, so keep your phone handy.</p>
<h2>4. Fill in every detail</h2><ul><li><strong>Hours</strong>, including holiday timings.</li><li><strong>Phone number</strong> that you actually answer.</li><li><strong>Website</strong> link, so people can learn more before calling.</li><li><strong>Services or products</strong> with short descriptions.</li><li><strong>Photos</strong> of your shopfront, inside, team and work.</li></ul>
<h2>5. Keep it active</h2><p>Add new photos, reply to reviews and post offers now and then. An active profile looks trusted to customers. Ask happy customers for a review by sending them your review link on WhatsApp.</p>
<div class="note">With Zora Growth, we set up and optimise your Google Business Profile as part of your ₹999 plan, and link it to your new website.</div>'''),
 dict(slug="website-vs-instagram-for-local-business", img="hero", cat="Website", mins=4,
   title="Website vs Instagram: does a local business need both?", excerpt="Instagram is great for showing your work. Here is why it can't replace a website, and how the two work together.",
   body='''<p>Many local businesses run their whole online presence on Instagram. It's free, it's easy, and customers love photos. So why bother with a website?</p>
<h2>Instagram is for people who already follow you</h2><p>Instagram is great at keeping existing customers interested. But when a new customer searches Google for "salon near me" or "dentist in my area", Instagram posts rarely show up. A website does.</p>
<h2>A website answers questions fast</h2><p>Prices, timings, location, services. On Instagram, customers scroll and then message you to ask. On a website, the answers are right there, with a button to call or WhatsApp.</p>
<h2>You own your website</h2><p>Your Instagram account can be hacked, restricted or buried by a change in the app. Your website and your domain stay yours.</p>
<h2>Use both, together</h2><ul><li>Put your website link in your Instagram bio.</li><li>Show your best Instagram work on your website.</li><li>Link your website from your Google Business Profile.</li></ul><p>Instagram builds interest. Your website and Google listing turn searches into calls.</p>
<div class="note">Zora Growth builds your website, sets up your Google profile and adds fresh content every month for ₹999. You can keep posting on Instagram as usual.</div>'''),
 dict(slug="what-every-local-business-website-needs", img="vendor", cat="Website", mins=5,
   title="7 things every local business website needs to get calls", excerpt="A pretty website isn't enough. These seven things turn visitors into calls, WhatsApp messages and walk-ins.",
   body='''<p>A website only helps if it makes people contact you. Here are seven things every local business site should have.</p>
<h2>1. A clear headline</h2><p>Within a few seconds, visitors should know what you do and where. "Family dental clinic in Adajan, Surat" beats "Welcome to our website".</p>
<h2>2. Tap to call and WhatsApp</h2><p>Most visitors are on their phone. Big call and WhatsApp buttons on every page make contacting you one tap away.</p>
<h2>3. Timings and location</h2><p>Show your hours and a Google Map. Nothing loses a customer faster than not knowing if you're open.</p>
<h2>4. Real photos</h2><p>Photos of your shop, team and work build trust. Stock photos alone can feel empty.</p>
<h2>5. Services and prices</h2><p>Even a starting price helps. It saves you time on the phone and brings better enquiries.</p>
<h2>6. Reviews</h2><p>Show what happy customers say. Link to your Google reviews so people can see more.</p>
<h2>7. Speed</h2><p>A slow site loses visitors, especially on mobile data. Keep pages light and images optimised.</p>
<div class="note">Every Zora Growth website includes all seven, plus a domain in your name, hosting, SSL and 4 SEO blogs a month. ₹999 a month, free preview first.</div>'''),
]

def guides():
    cards = "".join(f'''<a class="guide" href="/guides/{g["slug"]}"><div class="guide__img"><img src="/img/{g["img"]}.webp" alt="" loading="lazy"></div><div class="guide__c"><div class="guide__meta"><b>{g["cat"]}</b><span>{g["mins"]} min read</span></div><h3>{g["title"]}</h3><p>{g["excerpt"]}</p><span class="link-arrow" style="margin-top:auto">Read guide <span>→</span></span></div></a>''' for g in GUIDES)
    body = f'''
<section class="phero" data-hero style="padding-bottom:20px"><div class="wrap">
  <nav class="crumbs" aria-label="Breadcrumb" data-hero-fade><a href="/">Home</a> / <span>Guides</span></nav>
  <span class="eyebrow" data-hero-fade>Guides</span>
  <h1 class="mt-s" data-hero-split>Simple guides to growing online.</h1>
  <p class="lead" data-hero-fade>Practical, no-jargon advice for local business owners. Google, websites and getting more customers.</p>
</div></section>
<section class="section" style="padding-top:30px"><div class="wrap"><div class="guides" data-stagger>{cards}</div></div></section>
{cta()}'''
    page("/guides", "Guides for local businesses | Google Maps, websites and SEO | Zora Growth", "Free, simple guides for Indian local business owners on Google Maps, websites, SEO and getting more customers online.", body, active="guides", img="market")
    for g in GUIDES:
        others = "".join(f'<a class="guide" href="/guides/{o["slug"]}"><div class="guide__img"><img src="/img/{o["img"]}.webp" alt="" loading="lazy"></div><div class="guide__c"><div class="guide__meta"><b>{o["cat"]}</b><span>{o["mins"]} min read</span></div><h3>{o["title"]}</h3></div></a>' for o in GUIDES if o is not g)
        body = f'''<div class="progress" aria-hidden="true"></div>
<section class="art-hero" data-hero><div class="wrap">
  <nav class="crumbs" aria-label="Breadcrumb" data-hero-fade><a href="/">Home</a> / <a href="/guides">Guides</a> / <span>{g["cat"]}</span></nav>
  <div class="guide__meta" data-hero-fade><b>{g["cat"]}</b><span>{g["mins"]} min read · Zora Growth</span></div>
  <h1 class="mt-s" data-hero-split>{g["title"]}</h1>
  <div class="art-cover" data-hero-fade><img src="/img/{g["img"]}.webp" alt="" data-parallax="8"></div>
</div></section>
<section class="section" style="padding-top:40px"><div class="wrap"><article class="prose" data-reveal>{g["body"]}</article></div></section>
<section class="section white"><div class="wrap"><h2 class="h-md" data-split>More guides</h2><div class="guides" style="grid-template-columns:repeat(2,1fr)" data-stagger>{others}</div></div></section>
{cta()}'''
        ld = [{"@type": "Article", "headline": g["title"], "description": g["excerpt"], "image": f"{SITE}/img/{g['img']}.webp", "author": {"@id": SITE + "/#org"}, "publisher": {"@id": SITE + "/#org"}, "datePublished": "2026-11-30", "mainEntityOfPage": f"{SITE}/guides/{g['slug']}"}]
        page(f"/guides/{g['slug']}", f"{g['title']} | Zora Growth", g["excerpt"], body, active="guides", ld=ld, img=g["img"])

# --------------------------------------------------------------- LEGAL
def legal(path, title, h1, updated, content, desc):
    heads = re.findall(r"<h2>(.*?)</h2>", content)
    ids = []
    def addid(m):
        t = m.group(1); i = re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-"); ids.append((i, t)); return f'<h2 id="{i}">{t}</h2>'
    content = re.sub(r"<h2>(.*?)</h2>", addid, content)
    toc = "".join(f'<a href="#{i}">{t}</a>' for i, t in ids)
    body = f'''
<section class="phero" data-hero style="padding-bottom:20px"><div class="wrap">
  <nav class="crumbs" aria-label="Breadcrumb" data-hero-fade><a href="/">Home</a> / <span>{h1}</span></nav>
  <h1 data-hero-split>{h1}</h1>
  <p class="lead" data-hero-fade>Last updated: {updated}</p>
</div></section>
<section class="section" style="padding-top:30px"><div class="wrap legal"><aside><nav class="toc" aria-label="On this page">{toc}</nav></aside><div class="prose">{content}</div></div></section>'''
    page(path, title, desc, body, img="hero", loader=False)

def terms():
    raw = open(os.path.join(ROOT, "scripts", "terms_body.html"), encoding="utf-8").read()
    raw = re.sub(r"</?section>", "", raw).replace('<div class="table-wrap">', '<div class="tablewrap">')
    intro = '<p>These terms apply to every website plan sold by Zora Growth ("we", "us"). By paying for a plan, you ("the client") agree to them.</p>'
    legal("/terms", "Terms and conditions | Zora Growth", "Terms and conditions", "30 November 2026", intro + raw, "Terms and conditions for Zora Growth website plans: pricing, what's included, payments, ownership and limits.")

def privacy():
    c = f'''<p>This policy explains what information Zora Growth ("we", "us") collects through zoragrowth.com and how we use it. We keep it simple and collect as little as we can.</p>
<h2>1. What we collect</h2><p>This website has no login and does not store form submissions. When you use our enquiry form, it opens WhatsApp on your device with your details filled in. Nothing is saved on our website.</p><p>When you contact us on WhatsApp, by phone or by email, we receive the details you choose to share, such as your name, phone number, business name and messages.</p>
<h2>2. How we use it</h2><ul><li>To reply to you and build your free website preview.</li><li>To provide and support your plan if you become a client.</li><li>To send you payment reminders and service updates.</li></ul><p>We do not sell your information, and we do not use it for unrelated marketing.</p>
<h2>3. Client business information</h2><p>For clients, we use your business details, logo and photos to build your website and Google Business Profile. That content belongs to you, as set out in our <a href="/terms">terms</a>.</p>
<h2>4. Cookies and third parties</h2><p>We do not use advertising or tracking cookies. This site loads fonts from Google Fonts and is hosted by a third-party hosting provider, which may log basic technical data such as your IP address for security and performance. WhatsApp, phone and email are handled by their own providers under their own policies.</p>
<h2>5. How long we keep it</h2><p>We keep enquiry messages for as long as needed to respond and follow up. Client information is kept while your plan is active and for a reasonable period after, for records and legal reasons.</p>
<h2>6. Your choices</h2><p>You can ask us to show, correct or delete the information we hold about you at any time. Just message us.</p>
<h2>7. Contact</h2><p>WhatsApp or call <a href="https://wa.me/{WA_NUM}">{PHONE_TXT}</a>, or email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>'''
    legal("/privacy", "Privacy policy | Zora Growth", "Privacy policy", "30 November 2026", c, "How Zora Growth collects and uses information when you visit zoragrowth.com or contact us.")

def notfound():
    body = f'''<section class="nf"><div><h1>4{pin()}4</h1><p class="lead" style="color:rgba(255,255,255,.7);margin:24px auto 0">This page went off the map. Let's get you back.</p><div class="btns mt-m" style="justify-content:center"><a class="btn btn--lg" href="/">Back to home</a>{btn_wa("WhatsApp us")}</div></div></section>'''
    page("/404", "Page not found | Zora Growth", "This page could not be found.", body, dark=True, loader=False)
    PAGES.remove("/404")

def sitemap():
    urls = "".join(f"<url><loc>{SITE}{p if p != '/' else '/'}</loc><lastmod>2026-11-30</lastmod></url>" for p in PAGES)
    open(os.path.join(ROOT, "sitemap.xml"), "w").write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')

if __name__ == "__main__":
    home(); pricing(); how(); services_index()
    for s, n, i in SERVICES: service(s, n, i)
    industries_index()
    for s, n, im in INDUSTRIES: industry(s, n, im)
    about(); contact(); guides(); terms(); privacy(); notfound(); sitemap()
    print(len(PAGES), "pages built")
