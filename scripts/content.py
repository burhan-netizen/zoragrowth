"""Site content and shared helpers for zoragrowth.com. Edit copy here, then run python3 scripts/build.py"""
import json, os, random, re, html

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

SITE = "https://zoragrowth.com"

WA_NUM = "919664580272"

PHONE_TXT = "+91 96645 80272"

EMAIL = "burhan@zoragrowth.com"

TAGLINE = "Get found. Get customers. Grow."

V = "31"  # asset version for cache busting

# Limited time offer. Update OFFER_SPOTS by hand as spots fill up.
OFFER_SPOTS = 20
# Google Sheet web app URL (Apps Script). Leave empty to send to WhatsApp only.
SHEET_URL = "https://script.google.com/macros/s/AKfycbzTRFlhsVDYn5syukT8JkZNWDFwWOf7qjUlOTrqQRWjN3qd5YQ1J9MIK6muavseh2n4UQ/exec"

# (label, short name used in the next question, icon)
CLAIM_TYPES = [("Clinic or hospital", "clinic", "clinic"), ("Dental clinic", "dental clinic", "tooth"), ("Salon, spa or beauty", "salon", "scissors"), ("Restaurant, cafe or sweet shop", "restaurant", "food"), ("Retail shop or showroom", "shop", "bag"), ("Gym or fitness studio", "gym", "dumbbell"), ("Coaching or tuition classes", "classes", "book"), ("CA, lawyer or consultant", "practice", "calc"), ("Builder or developer", "building business", "building"), ("Real estate agent", "real estate business", "home"), ("Manufacturer or exporter", "business", "factory"), ("Something else", "business", "spark")]
CLAIM_GOALS = [("More walk-in customers", "users"), ("More calls and WhatsApp enquiries", "phone"), ("Show up on Google Maps", "pin"), ("A new or better website", "web"), ("Look more professional online", "star"), ("Social media creatives", "image")]
CLAIM_SITE = [("No website yet", "plus"), ("Yes, but it needs work", "edit"), ("Yes, and it works fine", "check")]
CLAIM_WHEN = [("This week", "clock"), ("This month", "cal"), ("Just exploring", "eye")]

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
 "tooth": '<path d="M7 3c-2.5 0-4 2-4 4.5 0 3 1.5 4.5 2 7.5.4 2.6 1 6 2.6 6 1.4 0 1.6-4.5 2.4-6.5.3-.8 1.7-.8 2 0 .8 2 1 6.5 2.4 6.5 1.6 0 2.2-3.4 2.6-6 .5-3 2-4.5 2-7.5C21 5 19.5 3 17 3c-2 0-3 1-5 1S9 3 7 3z"/>',
 "building": '<path d="M4 21V8l6-4v17M10 21h10V10l-6-2M14 12h2M14 16h2M6.5 11h1M6.5 15h1"/>',
 "home": '<path d="M3 11l9-7 9 7M5 9.5V20h14V9.5M10 20v-6h4v6"/>',
 "factory": '<path d="M3 21V10l6 4V10l6 4V5h4l2 16zM3 21h18M7 17h2M12 17h2"/>',
 "cal": '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4M8 14h3"/>',
 "plus": '<circle cx="12" cy="12" r="9"/><path d="M12 8v8M8 12h8"/>',
 "back": '<path d="M19 12H5M11 6l-6 6 6 6"/>',
 "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
 "check": '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
 "image": '<rect x="3" y="4" width="18" height="16" rx="2"/><circle cx="9" cy="10" r="2"/><path d="M21 16l-5-5-9 9"/>',
 "play": '<path d="M7 4.5v15l13-7.5z"/>',
 "calc": '<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M8 7h8M8 11h1M12 11h1M16 11h0M8 15h1M12 15h1M16 11v4"/>',
 "clinic": '<path d="M9 3h6v6h6v6h-6v6H9v-6H3V9h6z"/>',
 "scissors": '<circle cx="6" cy="6" r="3"/><circle cx="6" cy="18" r="3"/><path d="M8.1 8.1L20 20M8.1 15.9L20 4"/>',
 "food": '<path d="M7 3v8a2 2 0 0 0 2 2v8M11 3v8a2 2 0 0 1-2 2M9 3v6M17 3c-2 2-2 6 0 8v10"/>',
 "bag": '<path d="M5 8h14l-1 13H6L5 8z"/><path d="M9 8V6a3 3 0 0 1 6 0v2"/>',
 "dumbbell": '<path d="M6 7v10M3 9v6M18 7v10M21 9v6M6 12h12"/>',
 "book": '<path d="M4 5a2 2 0 0 1 2-2h13v16H6a2 2 0 0 0-2 2V5z"/><path d="M8 7h7M8 11h5"/>',
 "form": '<rect x="4" y="3" width="16" height="18" rx="2"/><path d="M8 8h8M8 12h8M8 16h5"/>',
}

def ic(name, w=None):
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{I[name]}</svg>'

WA_SVG = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12.04 2C6.58 2 2.13 6.45 2.13 11.91c0 1.75.46 3.45 1.32 4.95L2.05 22l5.25-1.38a9.9 9.9 0 0 0 4.74 1.21c5.46 0 9.91-4.45 9.91-9.91C21.95 6.45 17.5 2 12.04 2zm5.8 14.06c-.24.68-1.42 1.3-1.95 1.35-.5.05-.97.23-3.27-.68-2.77-1.09-4.52-3.93-4.66-4.11-.13-.18-1.1-1.47-1.1-2.8 0-1.33.7-1.99.95-2.26.24-.27.53-.34.71-.34l.51.01c.16.01.38-.06.6.46.23.54.77 1.87.84 2 .07.14.11.3.02.48-.09.18-.13.29-.27.45l-.4.47c-.13.13-.27.28-.12.55.16.27.7 1.15 1.5 1.86 1.03.92 1.9 1.2 2.17 1.34.27.13.43.11.59-.07.16-.18.68-.79.86-1.06.18-.27.36-.23.6-.14.25.09 1.57.74 1.84.88.27.13.45.2.52.31.07.11.07.65-.17 1.33z"/></svg>'

SERVICES = [
 ("website", "Custom website", "web"),
 ("google-business-profile", "Google Business Profile", "pin"),
 ("seo", "SEO and AI search", "seo"),
 ("blogs", "4 SEO blogs a month", "blog"),
]

INDUSTRIES = [
 ("clinics", "Doctors and clinics", "clinic"),
 ("builders", "Builders and developers", "building"),
 ("real-estate", "Real estate agents", "home"),
 ("professionals", "CAs and consultants", "calc"),
 ("manufacturers", "Manufacturers and exporters", "factory"),
 ("salons", "Salons and parlours", "scissors"),
 ("restaurants", "Restaurants and sweet shops", "food"),
 ("shops", "Shops and showrooms", "bag"),
 ("gyms", "Gyms and fitness studios", "dumbbell"),
 ("coaching", "Coaching and tuition classes", "book"),
]

INSTAGRAM = "https://www.instagram.com/zoragrowth/"
FACEBOOK = "https://www.facebook.com/profile.php?id=61597292332205"
THREADS = "https://www.threads.com/@zoragrowth"
PINTEREST = "https://www.pinterest.com/burhan0708/"
X_URL = "https://x.com/zoragrowth"
GBP_URL = "https://share.google/5jwiUyjfm6uh0smiv"
G_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="#4285F4" d="M21.6 12.2c0-.7-.1-1.4-.2-2H12v3.8h5.4a4.6 4.6 0 0 1-2 3v2.5h3.2c1.9-1.7 3-4.3 3-7.3z"/><path fill="#34A853" d="M12 22c2.7 0 5-.9 6.6-2.4l-3.2-2.5c-.9.6-2 1-3.4 1-2.6 0-4.8-1.8-5.6-4.1H3.1v2.6A10 10 0 0 0 12 22z"/><path fill="#FBBC05" d="M6.4 14c-.2-.6-.3-1.3-.3-2s.1-1.4.3-2V7.4H3.1A10 10 0 0 0 2 12c0 1.6.4 3.1 1.1 4.6L6.4 14z"/><path fill="#EA4335" d="M12 5.9c1.5 0 2.8.5 3.8 1.5l2.9-2.9A10 10 0 0 0 3.1 7.4L6.4 10c.8-2.3 3-4.1 5.6-4.1z"/></svg>'
X_SVG = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M17.8 3h3.1l-6.8 7.7L22 21h-6.2l-4.9-6.4L5.3 21H2.2l7.2-8.3L2 3h6.4l4.4 5.8L17.8 3zm-1.1 16.2h1.7L7.4 4.7H5.6l11.1 14.5z"/></svg>'
PN_SVG = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-3.6 19.3c-.1-.8-.2-2 0-2.9l1.2-5s-.3-.6-.3-1.5c0-1.4.8-2.5 1.8-2.5.9 0 1.3.7 1.3 1.4 0 .9-.6 2.2-.9 3.4-.2 1 .5 1.9 1.6 1.9 1.9 0 3.3-2 3.3-4.9 0-2.6-1.8-4.4-4.5-4.4-3 0-4.8 2.3-4.8 4.6 0 .9.4 1.9.8 2.4.1.1.1.2.1.3l-.3 1.2c0 .2-.2.3-.4.2-1.4-.6-2.2-2.6-2.2-4.2 0-3.4 2.5-6.6 7.2-6.6 3.8 0 6.7 2.7 6.7 6.3 0 3.7-2.4 6.8-5.6 6.8-1.1 0-2.2-.6-2.5-1.3l-.7 2.6c-.2.9-.9 2.1-1.4 2.8A10 10 0 1 0 12 2z"/></svg>'
TH_SVG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M16.8 11.2c-.3-2.6-1.9-4-4.4-4-1.9 0-3.3.9-4 2.3M16.8 11.2c-3.6-.6-6.6.2-6.6 2.6 0 1.3 1.1 2.2 2.6 2.2 2.4 0 4-1.6 4-4.8zM16.8 11.2c2.2.9 3.2 2.6 2.7 4.6-.7 2.8-3.5 4.7-7.3 4.7-5 0-8-3.3-8-8.5S7.2 3.5 12.2 3.5c3.6 0 6.2 1.6 7.3 4.6"/></svg>'
FB_SVG = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M13.5 21v-7.5h2.5l.4-3h-2.9V8.6c0-.9.3-1.5 1.5-1.5H16.5V4.4c-.3 0-1.2-.1-2.3-.1-2.3 0-3.8 1.4-3.8 3.9v2.3H8v3h2.4V21h3.1z"/></svg>'
IG_SVG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor" stroke="none"/></svg>'

ORG = {
  "@type": "Organization", "@id": SITE + "/#org", "name": "Zora Growth", "url": SITE,
  "logo": SITE + "/icon-512.png", "image": SITE + "/og.jpg", "founder": {"@id": SITE + "/about#burhan"}, "foundingLocation": "Surat, Gujarat, India", "email": EMAIL, "telephone": "+" + WA_NUM, "slogan": TAGLINE,
  "areaServed": "IN", "sameAs": [GBP_URL, INSTAGRAM, FACEBOOK, THREADS, PINTEREST, X_URL],
  "contactPoint": {"@type": "ContactPoint", "telephone": "+" + WA_NUM, "contactType": "sales", "areaServed": "IN", "availableLanguage": ["English", "Hindi", "Gujarati"]}
}

def faq_ld(items):
    return {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub("<[^>]+>", "", a)}} for q, a in items]}

INCLUDED = [
 ("web", "Custom website", "Designed for your business. All the pages you need. Looks sharp on every phone."),
 ("pin", "Google Business Profile", "Set up and optimised, so you show on Google Maps when people nearby search."),
 ("seo", "SEO and AI search", "Google SEO plus GEO, AEO and AIO, so you show up on Google, in ChatGPT and Gemini answers, Google AI Overviews and voice search."),
 ("blog", "4 SEO blogs a month", "Fresh articles every month on what your customers search for. Written and posted for you."),
 ("image", "4 marketing creatives a month", "Ready-to-post designs for Instagram, Facebook and WhatsApp status. Offers, festivals, reviews."),
 ("globe", "Domain in your name", "Your .com or .in is registered to you. It is yours, always."),
 ("shield", "Hosting and SSL", "Fast, secure hosting with the padlock. No server bills, no renewals to remember."),
 ("edit", "2 edits every month", "New prices, new photos, festival offers. Send it on WhatsApp, we update it."),
 ("phone", "Call and WhatsApp buttons", "One tap to call or message you. Plus an enquiry form and Google Maps on your site."),
]

STEPS = [
 ("Message us on WhatsApp", "Send your business name, what you do and your area. Add your logo and a few photos if you have them.", "2 minutes of your time"),
 ("We build a free preview", "We design your website and write the text for you. You get a private preview link to see it on your phone.", "Free, no payment"),
 ("Like it? Go live", "Ask for changes until it feels right. Then pay the setup and first month, or the yearly plan, and we launch on your own domain.", "Domain in your name"),
 ("We keep you growing", "We set up your Google Business Profile, post 4 SEO blogs every month and make your edits. You focus on customers.", "Every month"),
]

SVC = {
 "website": dict(h1="A custom business website that makes your phone ring.", lead="Not a template with your name pasted in. A fast, mobile-first site designed for your business, with every page you need.",
   badge=("All the pages you need", "Home, services, gallery, contact and more"),
   ticks=["Custom design in your brand colours", "All the pages you need", "Mobile-first and fast loading", "Call, WhatsApp and enquiry buttons on every page", "Google Maps and directions", "Domain in your name, hosting and SSL included", "We write the text for you"],
   cards=[("phone", "Built to make the phone ring", "Big tap-to-call and WhatsApp buttons, clear prices and timings. Visitors know exactly what to do."), ("spark", "Looks like a big brand", "Clean, modern design that makes customers trust you before they even walk in."), ("chart", "Ready for Google", "Proper titles, structure and speed from day one, so search engines understand your business.")],
   faqs=[("How many pages do I get?", "All the pages you need for your business: home, services, about, gallery, contact and more."), ("Can I see the design before paying?", "Yes. We build a free preview first."), ("Can I change things later?", "Yes, you get 2 text or image edits every month.")],
   title="Custom website design for businesses and professionals", desc="A custom, mobile-first business website with call and WhatsApp buttons, domain, hosting and SSL. Part of the ₹999 a month Zora Growth plan."),
 "google-business-profile": dict(h1="Show up on Google Maps when people search nearby.", lead="Your Google Business Profile is often the first thing customers see. We set it up properly and make it work for you.",
   badge=("Google Maps ready", "Photos, hours, services and more"),
   ticks=["Profile created or claimed", "Right categories and services", "Photos, timings and description added", "Linked to your new website", "Review link you can share with customers", "Kept accurate when things change"],
   cards=[("pin", "Get on the map", "Show up for searches like \"near me\" in your area, with your location, hours and photos."), ("star", "Collect reviews", "A simple review link to share on WhatsApp, so happy customers can vouch for you."), ("phone", "Calls and directions", "Customers can call, message or get directions straight from Google.")],
   faqs=[("I already have a Google listing. Can you fix it?", "Yes. We'll improve what's there: categories, photos, description and links."), ("Do you need my Google password?", "No. You add us as a manager, and the profile stays in your name."), ("Can you guarantee the top spot on Maps?", "No one can guarantee rankings. We set up everything Google looks for to give you the best chance.")],
   title="Google Business Profile setup and optimisation", desc="We set up and optimise your Google Business Profile so you show on Google Maps for nearby searches. Included in the Zora Growth ₹999 plan."),
 "seo": dict(h1="Found on Google. Recommended by AI.", lead="People now ask ChatGPT, Gemini and Google's AI answers as well as searching. We set up your website so Google and AI tools can find it, read it, trust it and recommend you, then keep it fresh every month.",
   badge=("Ready for AI search", "Google, ChatGPT, Gemini"),
   ticks=["Page titles and descriptions written for local searches", "Fast loading and mobile-friendly", "Sitemap submitted, pages indexed, Search Console set up", "Local keywords for your area and services", "GEO: clear business facts that ChatGPT, Gemini and Perplexity can read, trust and cite", "AEO: short question-and-answer sections for answer boxes and voice search", "AIO: pages structured to be picked up in Google AI Overviews", "Structured data (schema) so search engines and AI understand your business"],
   cards=[("seo", "Found for the right searches", "We target what your customers actually type, like your service plus your area."), ("spark", "Ready for AI answers", "When someone asks ChatGPT or Google AI for the best option nearby, your business has the clear facts and answers those tools look for."), ("blog", "Fresh every month", "Your 4 monthly blogs answer real customer questions, the kind of content Google and AI tools like to show.")],
   faqs=[("What are GEO, AEO and AIO?", "GEO (generative engine optimisation) helps AI tools like ChatGPT and Gemini understand and mention your business. AEO (answer engine optimisation) helps you appear in answer boxes and voice search. AIO (AI Overviews optimisation) helps your pages get picked up in Google's AI summaries. All three are included."), ("How long does SEO take?", "SEO builds over months, not days. Fresh content each month helps it keep building."), ("Do you guarantee rankings or AI mentions?", "No. Anyone who guarantees rankings or ChatGPT mentions is guessing. We follow good practice for Google and AI search and keep your site active."), ("Do I need to do anything?", "No. Just tell us if your services or prices change.")],
   title="SEO, local SEO and AI search (GEO, AEO, AIO) for businesses and professionals", desc="Local SEO plus GEO, AEO and AIO so your business shows up on Google, in ChatGPT and Gemini answers, Google AI Overviews and voice search. Part of the Zora Growth ₹999 plan."),
 "blogs": dict(h1="4 SEO blogs a month, written and posted for you.", lead="Helpful articles on the questions your customers search for. More pages, more chances to be found.",
   badge=("4 posts every month", "Topics picked for your customers"),
   ticks=["4 new articles every month", "Topics based on what your customers search", "You can suggest topics anytime", "Written in simple, clear English", "Posted automatically on your site", "Linked to your services and contact"],
   cards=[("blog", "Answers your customers want", "Like \"How often should I get a dental check-up?\" for a clinic, or \"Best time to book a bridal package\" for a salon."), ("chart", "More ways to be found", "Every article is a new page Google can show for a new search."), ("users", "Builds trust", "Shows customers you know your work before they ever call.")],
   faqs=[("Who chooses the topics?", "We do, based on what your customers search. You can suggest topics anytime."), ("Can I edit a blog after it's posted?", "Yes. A change to a published post counts as one of your monthly edits."), ("Do unused blogs carry over?", "Blogs are posted on schedule every month, so there's nothing to carry over.")],
   title="SEO blog writing for businesses and professionals, 4 posts a month", desc="Four SEO blog posts written and published on your website every month, on topics your customers search. Included in the Zora Growth ₹999 plan."),
}

IND = {
 "clinics": dict(short="Patients search for doctors before they visit. Be the one they trust.", h1="More patients for your practice, from Google.", lead="When someone needs a doctor or dentist, they search on their phone and pick the clinic that looks trusted. Let that be you.",
   searches=["dentist near me", "skin clinic in [your area]", "child specialist open now", "physiotherapy near me"],
   pains=[("No timings online", "Patients don't know when you're open, so they call someone else."), ("No trust signals", "Without photos, doctor profiles and reviews, new patients hesitate."), ("Calls go to big chains", "Hospital chains show up everywhere. A good site and listing level the field.")],
   ticks=["Doctor profiles and qualifications", "Treatments and services pages", "Clinic timings and holidays", "Appointment requests by call or WhatsApp", "Directions and parking info", "Health blogs that answer patient questions"]),
 "builders": dict(short="Buyers research projects for months. Make yours the one they trust.", h1="More site visits and bookings for your projects.", lead="Home buyers and investors compare builders online long before they call. Show your projects, approvals and track record so they choose you.",
   searches=["new projects in [your city]", "2 BHK flats near me", "best builders in [your city]", "RERA approved projects"],
   pains=[("Projects only on brochures", "Buyers want floor plans, amenities and progress photos online, not a PDF on WhatsApp."), ("Lost to portals", "Property portals sell your leads to others too. Your own site keeps enquiries yours."), ("Trust is everything", "Past projects, RERA details and happy owners decide who gets the booking.")],
   ticks=["Project pages with floor plans and amenities", "Completed and ongoing projects", "RERA and approval details", "Site visit booking on WhatsApp", "Location, map and nearby landmarks", "Blogs on buying, loans and locations"]),
 "real-estate": dict(short="Show your listings and expertise. Get calls from serious buyers.", h1="More serious buyers and sellers for your real estate business.", lead="People search for agents who know their area. Show your listings, your experience and the deals you have closed, and make the first call easy.",
   searches=["real estate agent in [your area]", "flats for sale near me", "commercial property for rent", "property dealer near me"],
   pains=[("Listings scattered everywhere", "Portals, WhatsApp groups, Instagram. One site brings all your listings together."), ("Looking like every other agent", "A professional site sets you apart from agents with only a visiting card."), ("Leads shared with rivals", "Portal leads go to many agents. Your site's leads come only to you.")],
   ticks=["Property listings with photos", "Buy, sell and rent enquiry forms", "Areas you specialise in", "Enquiry on call or WhatsApp", "Deals closed and client reviews", "Blogs on prices, areas and paperwork"]),
 "professionals": dict(short="Clients pick advisors they trust. Look like the expert you are.", h1="More clients for your CA, legal or consulting practice.", lead="Before anyone trusts you with their money, taxes or business, they look you up. A professional website and Google profile make that first impression count.",
   searches=["CA near me", "GST registration consultant", "income tax filing in [your city]", "business consultant for startups"],
   pains=[("Referrals only", "Word of mouth is great, but new clients also search online and find someone else."), ("No proof of expertise", "Services, credentials and helpful articles show clients you know your field."), ("Same questions every day", "Clear service pages and FAQs answer the basics before the first call.")],
   ticks=["Services pages for each practice area", "Partner and team profiles", "Credentials and memberships", "Consultation request on call or WhatsApp", "Client reviews", "Blogs on tax, compliance and deadlines"]),
 "manufacturers": dict(short="Buyers and distributors search before they call. Be the supplier they find.", h1="More enquiries from buyers, dealers and exporters.", lead="Purchase managers, distributors and overseas buyers search online for suppliers. Show your products, capacity and certifications so they contact you first.",
   searches=["[your product] manufacturer in India", "[your product] supplier in [your city]", "bulk [your product] exporter", "OEM manufacturer near me"],
   pains=[("Catalogue stuck in PDFs", "Buyers want to browse products and specs online, not wait for a PDF."), ("Invisible to new buyers", "Without a website, you rely on the same old contacts and trade fairs."), ("Looking small", "A professional site shows your plant, capacity and quality, and wins bigger orders.")],
   ticks=["Product catalogue with specifications", "Plant, machinery and capacity", "Certifications and quality process", "Bulk and export enquiry on WhatsApp", "Industries and countries you supply", "Blogs that answer buyer questions"]),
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

GUIDES = [
 dict(slug="get-your-business-on-google-maps", cat="Google Maps", mins=5,
   title="How to get your business on Google Maps", excerpt="A simple, step by step guide to creating and verifying your Google Business Profile, and the details that help you show up nearby.",
   body='''<p>When someone nearby searches "near me", Google shows a map with a few businesses on it. Those businesses get most of the calls. Getting on that map starts with a free <strong>Google Business Profile</strong>.</p>
<h2>1. Check if you already have a profile</h2><p>Search your business name on Google Maps. Many businesses already have a listing that a customer or Google created. If you find yours, choose "Claim this business" instead of making a new one. Two listings for one business confuse Google and customers.</p>
<h2>2. Create or claim your profile</h2><p>Go to Google Business Profile and sign in with a Google account you will keep for the long term. Enter your exact business name, the main category that describes you best, and your address if customers visit you.</p>
<h2>3. Verify that you are the owner</h2><p>Google needs to confirm that you really run the business. Depending on your business, this can be a video of your shop, a phone call, a text or a postcard. Only the owner can do this step, so keep your phone handy.</p>
<h2>4. Fill in every detail</h2><ul><li><strong>Hours</strong>, including holiday timings.</li><li><strong>Phone number</strong> that you actually answer.</li><li><strong>Website</strong> link, so people can learn more before calling.</li><li><strong>Services or products</strong> with short descriptions.</li><li><strong>Photos</strong> of your shopfront, inside, team and work.</li></ul>
<h2>5. Keep it active</h2><p>Add new photos, reply to reviews and post offers now and then. An active profile looks trusted to customers. Ask happy customers for a review by sending them your review link on WhatsApp.</p>
<div class="note">With Zora Growth, we set up and optimise your Google Business Profile as part of your ₹999 plan, and link it to your new website.</div>'''),
 dict(slug="website-vs-instagram-for-local-business", cat="Website", mins=4,
   title="Website vs Instagram: does a local business need both?", excerpt="Instagram is great for showing your work. Here is why it can't replace a website, and how the two work together.",
   body='''<p>Many local businesses run their whole online presence on Instagram. It's free, it's easy, and customers love photos. So why bother with a website?</p>
<h2>Instagram is for people who already follow you</h2><p>Instagram is great at keeping existing customers interested. But when a new customer searches Google for "salon near me" or "dentist in my area", Instagram posts rarely show up. A website does.</p>
<h2>A website answers questions fast</h2><p>Prices, timings, location, services. On Instagram, customers scroll and then message you to ask. On a website, the answers are right there, with a button to call or WhatsApp.</p>
<h2>You own your website</h2><p>Your Instagram account can be hacked, restricted or buried by a change in the app. Your website and your domain stay yours.</p>
<h2>Use both, together</h2><ul><li>Put your website link in your Instagram bio.</li><li>Show your best Instagram work on your website.</li><li>Link your website from your Google Business Profile.</li></ul><p>Instagram builds interest. Your website and Google listing turn searches into calls.</p>
<div class="note">Zora Growth builds your website, sets up your Google profile and adds fresh content every month for ₹999. You can keep posting on Instagram as usual.</div>'''),
 dict(slug="what-every-local-business-website-needs", cat="Website", mins=5,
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
