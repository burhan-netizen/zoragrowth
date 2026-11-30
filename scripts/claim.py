"""Limited time offer chip, Claim offer button, and the step-by-step claim form (modal + contact page)."""
from content import *  # noqa


def btn_claim(label="Claim ₹999 offer", cls="btn btn--claim btn--lg"):
    return f'<a class="{cls}" href="/contact#claim" data-claim>{label}<span class="btn__ar">{ic("arrow")}</span></a>'


def offer_chip():
    return (f'<a class="offer" href="/contact#claim" data-claim data-hero-fade><span class="offer__dot" aria-hidden="true"></span>'
            f'<b>Limited time offer</b><span class="offer__t">Only {OFFER_SPOTS} spots left this month</span>'
            f'<span class="offer__ar">{ic("arrow")}</span></a>')


def _card(name, kind, label, icon, short=""):
    sh = f' data-short="{short}"' if short else ""
    return (f'<label class="q-card"><input type="{kind}" name="{name}" value="{label}"{sh}>'
            f'<span class="q-ic">{ic(icon)}</span><span class="q-t">{label}</span><span class="q-tick">{ic("check")}</span></label>')


def claim_form(fid="claim"):
    types = "".join(_card("type", "radio", l, i, s) for l, s, i in CLAIM_TYPES)
    goals = "".join(_card("goal", "checkbox", l, i) for l, i in CLAIM_GOALS)
    site = "".join(_card("site", "radio", l, i) for l, i in CLAIM_SITE)
    when = "".join(_card("when", "radio", l, i) for l, i in CLAIM_WHEN)
    return f'''<form class="form qform" id="{fid}" data-claim-form data-sheet="{SHEET_URL}" novalidate aria-labelledby="{fid}-t">
  <div class="q-head">
    <span class="offer offer--s"><span class="offer__dot" aria-hidden="true"></span><b>Limited time offer</b><span class="offer__t">Only {OFFER_SPOTS} spots left</span></span>
    <h2 id="{fid}-t" class="sr-only">Claim your ₹999 offer</h2>
    <div class="q-top"><button class="q-back" type="button" data-q-back aria-label="Previous question" hidden>{ic("back")}</button><div class="q-prog" aria-hidden="true"><i></i></div><span class="q-count" aria-live="polite">1 of 5</span></div>
  </div>
  <div class="q-steps">
    <fieldset class="q-step is-on"><legend class="q-h">What kind of business do you run?</legend><div class="q-grid q-grid--3">{types}</div></fieldset>
    <fieldset class="q-step" data-multi><legend class="q-h"><span data-echo>Nice.</span> What do you want most? <small>Pick as many as you like</small></legend><div class="q-grid q-grid--2">{goals}</div>
      <button class="btn btn--dark btn--lg q-next" type="button" data-q-next disabled>Next<span class="btn__ar">{ic("arrow")}</span></button></fieldset>
    <fieldset class="q-step"><legend class="q-h">Do you have a website right now?</legend><div class="q-grid q-grid--3">{site}</div></fieldset>
    <fieldset class="q-step"><legend class="q-h">When would you like to start?</legend><div class="q-grid q-grid--3">{when}</div></fieldset>
    <fieldset class="q-step q-step--last"><legend class="q-h">Last step. Where should we send your free preview?</legend>
      <div class="field"><label for="{fid}-name">Your name</label><input id="{fid}-name" name="name" autocomplete="name"></div>
      <div class="row2"><div class="field"><label for="{fid}-phone">WhatsApp number</label><input id="{fid}-phone" name="phone" type="tel" autocomplete="tel" inputmode="tel" placeholder="10-digit mobile"></div>
      <div class="field"><label for="{fid}-city">City and area</label><input id="{fid}-city" name="city" autocomplete="address-level2" placeholder="e.g. Adajan, Surat"></div></div>
      <p class="form__err" role="alert" hidden></p>
      <button class="btn btn--wa btn--lg" type="submit">{WA_SVG}Claim my offer on WhatsApp</button>
      <p class="note-s">Free preview, no advance payment. Opens WhatsApp with your answers filled in.</p>
    </fieldset>
  </div>
  <div class="form__ok" hidden><b>We've got your details.</b><p>We'll reply on WhatsApp shortly with your free preview plan.</p><small>Didn't send the message? <a href="#" target="_blank" rel="noopener" data-ok-wa>Open WhatsApp again</a></small></div>
</form>'''


def claim_modal():
    return (f'<div class="cmodal" hidden><div class="cmodal__bg" data-cclose></div>'
            f'<div class="cmodal__in" role="dialog" aria-modal="true" aria-labelledby="claim-m-t">'
            f'<button class="cmodal__x" type="button" data-cclose aria-label="Close">×</button>{claim_form("claim-m")}</div></div>')
