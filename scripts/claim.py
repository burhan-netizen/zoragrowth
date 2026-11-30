"""Limited time offer chip, Claim offer button, and the claim form (modal + contact page)."""
from content import *  # noqa


def btn_claim(label="Claim ₹999 offer", cls="btn btn--claim btn--lg"):
    return f'<a class="{cls}" href="/contact#claim" data-claim>{label}<span class="btn__ar">{ic("arrow")}</span></a>'


def offer_chip():
    return (f'<a class="offer" href="/contact#claim" data-claim data-hero-fade><span class="offer__dot" aria-hidden="true"></span>'
            f'<b>Limited time offer</b><span class="offer__t">Only {OFFER_SPOTS} spots left this month</span>'
            f'<span class="offer__ar">{ic("arrow")}</span></a>')


def _chips(name, opts, kind):
    return "".join(f'<label class="chip"><input type="{kind}" name="{name}" value="{o}"><span>{o}</span></label>' for o in opts)


def claim_form(fid="claim"):
    ty = "".join(f"<option>{t}</option>" for t in CLAIM_TYPES)
    return f'''<form class="form cform" id="{fid}" data-claim-form data-sheet="{SHEET_URL}" novalidate aria-labelledby="{fid}-t">
  <span class="offer offer--s"><span class="offer__dot" aria-hidden="true"></span><b>Limited time offer</b><span class="offer__t">Only {OFFER_SPOTS} spots left this month</span></span>
  <h2 id="{fid}-t">Claim your ₹999 offer</h2>
  <p class="form__sub">Six quick questions. We build your free preview and message you on WhatsApp.</p>
  <div class="row2"><div class="field"><label for="{fid}-name">Your name</label><input id="{fid}-name" name="name" required autocomplete="name"></div>
  <div class="field"><label for="{fid}-phone">Mobile number</label><input id="{fid}-phone" name="phone" type="tel" required autocomplete="tel" inputmode="tel" placeholder="10-digit mobile"></div></div>
  <div class="row2"><div class="field"><label for="{fid}-type">Type of business</label><select id="{fid}-type" name="type" required><option value="">Choose one</option>{ty}</select></div>
  <div class="field"><label for="{fid}-city">City and area</label><input id="{fid}-city" name="city" required autocomplete="address-level2" placeholder="e.g. Adajan, Surat"></div></div>
  <fieldset class="field"><legend>What do you want most? <small>Pick any</small></legend><div class="chips">{_chips("goal", CLAIM_GOALS, "checkbox")}</div></fieldset>
  <fieldset class="field"><legend>Do you have a website now?</legend><div class="chips">{_chips("site", CLAIM_SITE, "radio")}</div></fieldset>
  <fieldset class="field"><legend>When do you want to start?</legend><div class="chips">{_chips("when", CLAIM_WHEN, "radio")}</div></fieldset>
  <p class="form__err" role="alert" hidden></p>
  <button class="btn btn--wa btn--lg" type="submit">{WA_SVG}Claim my offer on WhatsApp</button>
  <p class="note-s">Opens WhatsApp with your answers filled in. Free preview, no advance payment.</p>
  <div class="form__ok" hidden><b>We've got your details.</b><p>We'll reply on WhatsApp shortly with your free preview plan.</p><small>Didn't send the message? <a href="#" target="_blank" rel="noopener" data-ok-wa>Open WhatsApp again</a></small></div>
</form>'''


def claim_modal():
    return (f'<div class="cmodal" hidden><div class="cmodal__bg" data-cclose></div>'
            f'<div class="cmodal__in" role="dialog" aria-modal="true" aria-labelledby="claim-m-t">'
            f'<button class="cmodal__x" type="button" data-cclose aria-label="Close">×</button>{claim_form("claim-m")}</div></div>')
