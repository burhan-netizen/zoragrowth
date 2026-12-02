/* Zora Growth v2: calm motion + travelling pin */
(function () {
  "use strict";
  var doc = document.documentElement;
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var hasGsap = typeof window.gsap !== "undefined" && typeof window.ScrollTrigger !== "undefined";
  var $ = function (s, c) { return (c || document).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); };

  /* Header */
  var hdr = $(".hdr"), lastY = 0;
  function onScroll() {
    var y = window.scrollY || 0;
    if (!hdr) return;
    hdr.classList.toggle("is-scrolled", y > 20);
    if (!doc.classList.contains("menu-open")) hdr.classList.toggle("is-hidden", y > lastY && y > 600);
    lastY = y;
  }
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();
  var burger = $(".burger");
  if (burger) burger.addEventListener("click", function () {
    var open = doc.classList.toggle("menu-open");
    burger.setAttribute("aria-expanded", open ? "true" : "false");
    if (window.__lenis) open ? window.__lenis.stop() : window.__lenis.start();
  });
  $$(".mnav a").forEach(function (a) { a.addEventListener("click", function () { doc.classList.remove("menu-open"); }); });

  /* Claim offer: modal + form to WhatsApp (+ optional Google Sheet) */
  var cm = $(".cmodal");
  var openClaim = function () {
    if (!cm) return;
    cm.hidden = false; doc.classList.add("cmodal-open"); if (window.__lenis) window.__lenis.stop();
    setTimeout(function () { var f = $("input[name=name]", cm); if (f) f.focus(); }, 60);
  };
  var closeClaim = function () { if (!cm) return; cm.hidden = true; doc.classList.remove("cmodal-open"); if (window.__lenis) window.__lenis.start(); };
  $$("[data-claim]").forEach(function (a) { a.addEventListener("click", function (e) {
    var inline = $("#claim");
    if (inline) { e.preventDefault(); inline.scrollIntoView({ behavior: "smooth", block: "start" }); setTimeout(function () { var f = $("input[name=name]", inline); if (f) f.focus({ preventScroll: true }); }, 500); return; }
    if (cm) { e.preventDefault(); openClaim(); }
  }); });
  $$("[data-cclose]").forEach(function (b) { b.addEventListener("click", closeClaim); });
  document.addEventListener("keydown", function (e) { if (e.key === "Escape" && cm && !cm.hidden) closeClaim(); });
  if (location.hash === "#claim" && !$("#claim") && cm) openClaim();

  $$("[data-claim-form]").forEach(function (form) {
    var err = $(".form__err", form), steps = $$(".q-step", form), cur = 0;
    var bar = $(".q-prog i", form), count = $(".q-count", form), back = $("[data-q-back]", form), next = $("[data-q-next]", form);
    var show = function (n) {
      cur = Math.max(0, Math.min(steps.length - 1, n));
      steps.forEach(function (st, k) { st.classList.toggle("is-on", k === cur); st.classList.toggle("is-past", k < cur); });
      if (bar) bar.style.transform = "scaleX(" + ((cur + 1) / steps.length) + ")";
      if (count) count.textContent = (cur + 1) + " of " + steps.length;
      if (back) back.hidden = cur === 0;
      var sc = form.closest(".cmodal__in"); if (sc) sc.scrollTop = 0;
      if (cur === steps.length - 1) setTimeout(function () { var f = $("input[name=name]", form); if (f && matchMedia("(min-width: 681px)").matches) f.focus(); }, 380);
    };
    if (back) back.addEventListener("click", function () { show(cur - 1); });
    if (next) next.addEventListener("click", function () { show(cur + 1); });
    form.addEventListener("change", function (e) {
      var t = e.target;
      if (t.name === "type") {
        var echo = $("[data-echo]", form), sh = t.getAttribute("data-short") || "business";
        if (echo) echo.textContent = "Great, a " + sh + ".";
        if (/^[aeiou]/i.test(sh) && echo) echo.textContent = "Great, an " + sh + ".";
      }
      if (t.type === "checkbox" && next) next.disabled = !$$("input[name=" + t.name + "]:checked", form).length;
      if (t.type === "radio" && t.closest(".q-step") === steps[cur]) setTimeout(function () { show(cur + 1); }, 280);
    });
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      if (cur !== steps.length - 1) return;
      var d = new FormData(form), g = function (k) { return (d.get(k) || "").toString().trim(); };
      var phone = g("phone").replace(/[^\d]/g, "").replace(/^(91|0)(?=\d{10}$)/, "");
      var bad = [];
      $$(".bad", form).forEach(function (el) { el.classList.remove("bad"); });
      [["name", g("name").length > 1], ["phone", /^[6-9]\d{9}$/.test(phone)], ["city", g("city").length > 1]].forEach(function (c) {
        if (!c[1]) { bad.push(c[0]); form.elements[c[0]].classList.add("bad"); }
      });
      if (bad.length) {
        err.hidden = false;
        err.textContent = bad.length === 1 && bad[0] === "phone" ? "Please enter a valid 10-digit mobile number." : "Please fill in the highlighted fields.";
        $(".bad", form).focus();
        return;
      }
      err.hidden = true;
      var data = { name: g("name"), phone: phone, type: g("type") || "Not answered", city: g("city"), goals: d.getAll("goal").join(", ") || "Not answered", website: g("site") || "Not answered", start: g("when") || "Not answered", page: location.pathname };
      var msg = "Hi Zora Growth, I want to claim the ₹999 offer.\n\nName: " + data.name + "\nMobile: " + data.phone + "\nBusiness: " + data.type + "\nCity: " + data.city + "\nLooking for: " + data.goals + "\nWebsite now: " + data.website + "\nStart: " + data.start;
      var url = "https://wa.me/919664580272?text=" + encodeURIComponent(msg);
      var sheet = form.getAttribute("data-sheet");
      if (sheet) { try { fetch(sheet, { method: "POST", mode: "no-cors", keepalive: true, body: new URLSearchParams(data) }); } catch (x) {} }
      // Lead event for Google Tag Manager / GA4. No name or phone number is sent.
      window.dataLayer = window.dataLayer || [];
      window.dataLayer.push({ event: "claim_submit", business_type: data.type, start_when: data.start, form_page: data.page });
      window.open(url, "_blank", "noopener");
      var okWa = $("[data-ok-wa]", form); if (okWa) okWa.href = url;
      form.classList.add("sent"); $(".form__ok", form).hidden = false;
      var h = $("h2", form); if (h) { h.textContent = "Thanks, " + data.name.split(" ")[0] + "!"; h.classList.remove("sr-only"); }
      if (cm && cm.contains(form)) setTimeout(function () { if (!cm.hidden) closeClaim(); }, 8000);
    });
  });

  /* Founder story: swipe dots (mobile) */
  var fsw = $(".fs-swipe");
  if (fsw) {
    var fdots = $$(".fs-dots i");
    fsw.addEventListener("scroll", function () {
      var cards = fsw.children, best = 0, bd = 1e9, mid = fsw.scrollLeft + fsw.clientWidth / 2;
      for (var k = 0; k < cards.length; k++) { var c = cards[k], d = Math.abs(c.offsetLeft + c.offsetWidth / 2 - mid); if (d < bd) { bd = d; best = k; } }
      fdots.forEach(function (dt, k) { dt.classList.toggle("is-on", k === best); });
    }, { passive: true });
  }

  /* Bento spotlight */
  $$(".bx").forEach(function (b) { b.addEventListener("pointermove", function (e) { var r = b.getBoundingClientRect(); b.style.setProperty("--mx", (e.clientX - r.left) + "px"); b.style.setProperty("--my", (e.clientY - r.top) + "px"); }); });

  /* Video modal */
  var vm = $(".vmodal");
  if (vm) {
    var vv = $("video", vm), vt = $(".vmodal__t", vm);
    var closeV = function () { vv.pause(); vv.removeAttribute("src"); vv.load(); vm.hidden = true; vm.classList.remove("vmodal--p"); if (window.__lenis) window.__lenis.start(); };
    document.addEventListener("click", function (e) {
      var b = e.target.closest && e.target.closest("[data-video]");
      if (b) {
        e.preventDefault();
        var k = b.getAttribute("data-video"), por = window.innerHeight > window.innerWidth;
        vm.classList.toggle("vmodal--p", por);
        vv.src = "/videos/" + k + (por ? "-9x16" : "-16x9") + ".mp4";
        vv.poster = "/videos/" + k + ".jpg";
        vt.textContent = b.getAttribute("data-title") || "";
        vm.hidden = false;
        if (window.__lenis) window.__lenis.stop();
        var pr = vv.play(); if (pr && pr.catch) pr.catch(function () {});
        return;
      }
      if (e.target.closest && e.target.closest("[data-vclose]")) closeV();
    });
    document.addEventListener("keydown", function (e) { if (e.key === "Escape" && !vm.hidden) closeV(); });
  }

  /* Footer sections start closed on phones */
  if (matchMedia("(max-width: 700px)").matches) $$(".ftr__col").forEach(function (d) { d.removeAttribute("open"); });

  /* Rotating industry demo (every [data-rotate]) */
  $$("[data-rotate]").forEach(function (rot) {
    try {
      var sets = JSON.parse(rot.getAttribute("data-rotate")), ri = 0;
      var nms = $$(".rot-nm", rot), hhs = $$(".rot-h", rot), pps = $$(".rot-p", rot), arts = $$(".rot-art", rot);
      var wq = rot.querySelector(".wa-toast small") || rot.parentNode.querySelector(".wa-toast small");
      nms.concat(hhs, pps, arts).forEach(function (el) { el.classList.add("rot-fade"); });
      var svg = function (d) { return '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round">' + d.i + "</svg>"; };
      var apply = function (d) {
        rot.style.setProperty("--rc", d.c); rot.style.setProperty("--rbg", d.bg); rot.style.setProperty("--rg", d.g);
        nms.forEach(function (el) { el.textContent = d.nm; }); hhs.forEach(function (el) { el.textContent = d.h; }); pps.forEach(function (el) { el.textContent = d.p; });
        arts.forEach(function (el) { el.innerHTML = svg(d); });
        if (wq && d.q) wq.textContent = d.q;
      };
      apply(sets[0]);
      if (!reduce) setInterval(function () {
        rot.classList.add("rot-out");
        setTimeout(function () { ri = (ri + 1) % sets.length; apply(sets[ri]); rot.classList.remove("rot-out"); }, 380);
      }, 3200);
    } catch (err) {}
  });

  var loader = $(".loader");
  var prog = $(".progress");
  var items = $$(".gitem");
  var place = function (attr) { items.forEach(function (g) { g.style.transform = "translateY(" + (parseFloat(g.getAttribute(attr)) * 86) + "px)"; }); };

  /* Static fallback */
  if (!hasGsap || reduce) {
    if (loader) loader.remove();
    doc.classList.add("no-motion");
    $$("[data-scene]").forEach(function (s) { s.classList.add("arrived"); });
    place("data-to");
    if (prog) window.addEventListener("scroll", function () { var h = document.body.scrollHeight - innerHeight; prog.style.transform = "scaleX(" + (h > 0 ? scrollY / h : 0) + ")"; }, { passive: true });
    return;
  }

  var gsap = window.gsap, ST = window.ScrollTrigger;
  gsap.registerPlugin(ST);
  gsap.defaults({ ease: "power3.out", duration: 1 });
  var mm = gsap.matchMedia();
  if ($(".fs-pin")) mm.add("(min-width: 901px) and (prefers-reduced-motion: no-preference)", function () {
    doc.classList.add("fs-pinned");
    var cards = $$(".fs-card"), texts = $$(".fs-t"), btns = $$(".fs-nav__b"), n = cards.length, cur = 0;
    var cnt = $(".fs-count b"), bar = $(".fs-nav__bar");
    var rots = cards.map(function (c) { return parseFloat(c.style.getPropertyValue("--r")) || 0; });
    cards.forEach(function (c, k) { gsap.set(c, { rotate: rots[k], zIndex: k + 1 }); if (k) gsap.set(c, { yPercent: 70, rotate: rots[k] + 10, opacity: 0 }); });
    texts.forEach(function (t, k) { t.classList.remove("is-on"); gsap.set(t, { autoAlpha: k ? 0 : 1, y: k ? 40 : 0 }); });
    var tl = gsap.timeline({ defaults: { ease: "power2.inOut", duration: 1 } });
    for (var k = 1; k < n; k++) {
      var at = k - 1;
      tl.to(cards[k - 1], { xPercent: -14, yPercent: -3, rotate: rots[k - 1] - 9, scale: 0.9, opacity: 0.55 }, at)
        .to(cards[k], { yPercent: 0, rotate: rots[k] }, at)
        .to(cards[k], { opacity: 1, duration: 0.25, ease: "none" }, at)
        .to(texts[k - 1], { autoAlpha: 0, y: -40, duration: 0.45 }, at)
        .to(texts[k], { autoAlpha: 1, y: 0, duration: 0.55 }, at + 0.45);
      if (k > 1) tl.to(cards[k - 2], { opacity: 0, scale: 0.84, xPercent: -22 }, at);
    }
    var st = ST.create({
      trigger: ".fs-pin", start: "top top", end: "+=" + (n - 1) * 85 + "%", pin: true, scrub: 0.7, animation: tl,
      onUpdate: function (self) {
        var i = Math.round(self.progress * (n - 1));
        if (bar) bar.style.setProperty("--fs-p", (0.12 + self.progress * 0.88).toFixed(3));
        if (i !== cur) { cur = i; if (cnt) cnt.textContent = ("0" + (i + 1)).slice(-2); btns.forEach(function (b, k) { b.classList.toggle("is-on", k === i); }); }
      }
    });
    btns.forEach(function (b, k) { b.addEventListener("click", function () {
      var y = st.start + (st.end - st.start) * k / (n - 1);
      if (window.__lenis) window.__lenis.scrollTo(y, { duration: 1.2 }); else window.scrollTo({ top: y, behavior: "smooth" });
    }); });
    return function () { doc.classList.remove("fs-pinned"); };
  });

  if (typeof window.Lenis !== "undefined" && window.matchMedia("(pointer: fine)").matches) {
    var lenis = new window.Lenis({ lerp: 0.09 });
    window.__lenis = lenis;
    lenis.on("scroll", ST.update);
    gsap.ticker.add(function (t) { lenis.raf(t * 1000); });
    gsap.ticker.lagSmoothing(0);
  }

  function split(el) {
    if (el.__split) return el.__split;
    var out = [];
    (function walk(node) {
      Array.prototype.slice.call(node.childNodes).forEach(function (n) {
        if (n.nodeType === 3) {
          var frag = document.createDocumentFragment();
          n.textContent.split(/(\s+)/).forEach(function (p) {
            if (!p) return;
            if (/^\s+$/.test(p)) { frag.appendChild(document.createTextNode(p)); return; }
            var w = document.createElement("span"); w.className = "w";
            var i = document.createElement("span"); i.textContent = p;
            w.appendChild(i); frag.appendChild(w); out.push(i);
          });
          n.parentNode.replaceChild(frag, n);
        } else if (n.nodeType === 1 && !n.classList.contains("slot") && !n.classList.contains("sr-only") && n.tagName.toLowerCase() !== "svg" && n.tagName !== "BR") {
          walk(n);
        }
      });
    })(el);
    el.__split = out;
    return out;
  }

  /* Phone results: type the search, then reorder */
  place("data-from");
  var gl = $(".glist");
  if (gl) {
    var q = $(".gbar .q"), full = q ? q.getAttribute("data-q") : "";
    if (q) q.textContent = "";
    ST.create({ trigger: gl, start: "top 90%", once: true, onEnter: function () {
      var o = { n: 0 };
      gsap.to(o, { n: full.length, duration: 1.1, ease: "none", onUpdate: function () { if (q) q.textContent = full.slice(0, Math.round(o.n)); }, onComplete: function () { place("data-to"); } });
    } });
  }

  /* Travelling pin */
  var stops = $$(".slot[data-stop]").sort(function (a, b) { return a.getAttribute("data-stop") - b.getAttribute("data-stop"); });
  var tpin = $(".tpin");
  var drop = { y: 0 };
  var started = false;
  if (tpin && stops.length > 1) {
    doc.classList.add("has-tpin");
    var svg = $("svg", tpin);
    var lastSeg = -1, lastT = 1, landedAt = {};
    var land = function (i) {
      var sc = stops[i].closest("[data-scene]");
      if (sc) sc.classList.add("arrived");
      if (landedAt[i] && Date.now() - landedAt[i] < 800) return;
      landedAt[i] = Date.now();
      gsap.fromTo(svg, { scaleY: 0.78, scaleX: 1.14, transformOrigin: "50% 100%" }, { scaleY: 1, scaleX: 1, duration: 0.8, ease: "elastic.out(1, 0.45)" });
    };
    var render = function () {
      var sy = window.scrollY, vh = window.innerHeight, maxS = document.documentElement.scrollHeight - vh;
      var P = stops.map(function (el) {
        var r = el.getBoundingClientRect(), top = r.top + sy;
        return { x: r.left, y: top, w: r.width, s: Math.min(Math.max(top + r.width * 0.6 - vh * 0.5, 0), maxS) };
      });
      for (var k = 1; k < P.length; k++) if (P[k].s < P[k - 1].s) P[k].s = P[k - 1].s;
      var i = 0, t = 1;
      for (var j = 1; j < P.length; j++) {
        var F = Math.min(vh * 0.85, P[j].s - P[j - 1].s);
        var start = P[j].s - F;
        if (sy >= start) { i = j; t = F > 0 ? Math.min(1, (sy - start) / F) : 1; }
      }
      var b = P[i], a = i === 0 ? b : P[i - 1];
      var e = t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2;
      var x = a.x + (b.x - a.x) * e, w = a.w + (b.w - a.w) * e;
      var arc = Math.sin(Math.PI * e);
      var y = (a.y + (b.y - a.y) * e) - sy - arc * Math.min(140, vh * 0.15) + drop.y;
      var scale = (w / 100) * (1 + arc * 0.35);
      var rot = arc * (b.x > a.x ? 10 : -10);
      tpin.style.transform = "translate(" + x + "px," + y + "px) rotate(" + rot + "deg) scale(" + scale + ")";
      if (started && t >= 1 && (i !== lastSeg || lastT < 1)) land(i);
      lastSeg = i; lastT = t;
    };
    gsap.ticker.add(render);
    drop.y = -window.innerHeight;
    window.__startPin = function () {
      gsap.fromTo(drop, { y: -window.innerHeight * 0.9 }, { y: 0, duration: 1.1, ease: "bounce.out", onComplete: function () { started = true; land(0); } });
    };
  } else {
    $$("[data-scene]").forEach(function (sc) {
      ST.create({ trigger: sc, start: "top 65%", once: true, onEnter: function () { sc.classList.add("arrived"); } });
    });
  }

  /* Intro */
  var intro = gsap.timeline({ paused: true });
  var hero = $("[data-hero]");
  if (hero) {
    var words = $$("[data-hero-split]", hero).reduce(function (acc, el) { return acc.concat(split(el)); }, []);
    intro.from(words, { yPercent: 110, duration: 1.2, stagger: 0.05, ease: "power4.out", onComplete: function () { words.forEach(function (w) { w.parentNode.classList.add("done"); }); } }, 0)
      .from($$("[data-hero-fade]", hero), { y: 20, opacity: 0, duration: 1, stagger: 0.08, clearProps: "transform,opacity" }, 0.5);
    if (window.__startPin) intro.add(window.__startPin, 0.45);
    $$(".scene", hero).forEach(function (sc) { intro.from(sc, { y: 40, opacity: 0, duration: 1.4 }, 0.3); });
  } else if (window.__startPin) intro.add(window.__startPin, 0);

  if (loader && !doc.classList.contains("no-loader")) {
    try { sessionStorage.setItem("zg-seen", "1"); } catch (err) {}
    var lw = $$(".logo__word > span, .logo__tag span", loader), lp = $(".logo__word svg", loader);
    gsap.timeline({ onComplete: function () { loader.remove(); } })
      .from(lw, { yPercent: 100, opacity: 0, duration: 0.7, stagger: 0.04, ease: "power4.out" })
      .from(lp, { y: -200, opacity: 0, duration: 0.8, ease: "bounce.out" }, 0.15)
      .to(loader, { opacity: 0, duration: 0.6, ease: "power2.inOut" }, 1.3)
      .add(function () { intro.play(); }, 1.35);
  } else {
    if (loader) loader.remove();
    intro.play();
  }

  /* Reveals */
  $$("[data-split]").forEach(function (el) {
    var ws = split(el); gsap.from(ws, { yPercent: 110, duration: 1.2, stagger: 0.04, ease: "power4.out", scrollTrigger: { trigger: el, start: "top 92%", once: true }, onComplete: function () { ws.forEach(function (w) { w.parentNode.classList.add("done"); }); } });
  });
  $$("[data-reveal]").forEach(function (el) {
    gsap.from(el, { y: 40, opacity: 0, duration: 1.2, scrollTrigger: { trigger: el, start: "top 90%" } });
  });
  $$("[data-stagger]").forEach(function (el) {
    gsap.fromTo(el.children, { y: 40, opacity: 0 }, { y: 0, opacity: 1, duration: 1.1, stagger: 0.08, clearProps: "transform,opacity", scrollTrigger: { trigger: el, start: "top 88%", once: true }, onComplete: function () { el.classList.add("ready"); } });
  });
  $$(".chapter__vis").forEach(function (v) {
    gsap.from(v, { y: 80, opacity: 0, duration: 1.4, scrollTrigger: { trigger: v, start: "top 92%" } });
  });
  $$(".steps .step").forEach(function (s, i) {
    ST.create({ trigger: s, start: "top 88%", once: true, onEnter: function () { setTimeout(function () { s.classList.add("in"); }, i * 150); } });
  });
  $$(".scene .slot, .cover .p").forEach(function (p) {
    gsap.to(p, { y: -10, duration: 1.8, ease: "sine.inOut", yoyo: true, repeat: -1 });
  });
  if (prog) gsap.to(prog, { scaleX: 1, ease: "none", scrollTrigger: { trigger: document.body, start: "top top", end: "bottom bottom", scrub: 0.2 } });


  /* How it works: pinned story (desktop) */
  $$("[data-hs]").forEach(function (hs) {
    var steps = $$(".hs__step", hs), scr = $$(".hscr", hs), bar = $(".hs__bar i", hs), cur = -1;
    var set = function (n) {
      if (n === cur) return; cur = n;
      steps.forEach(function (s, i) { s.classList.toggle("on", i === n); });
      scr.forEach(function (s, i) { s.classList.toggle("on", i === n); });
      if (bar) bar.style.transform = "scaleX(" + ((n + 1) / steps.length) + ")";
    };
    set(0);
    mm.add("(min-width: 1061px)", function () {
      ST.create({ trigger: hs, start: "top top", end: "+=" + (steps.length * 70) + "%", pin: true, scrub: true,
        onUpdate: function (self) { set(Math.min(steps.length - 1, Math.floor(self.progress * steps.length * 0.999))); } });
      return function () { set(0); };
    });
    mm.add("(max-width: 1060px)", function () { steps.forEach(function (s) { s.classList.add("on"); }); });
  });

  /* Subtle tilt on 3D objects (desktop) */
  if (window.matchMedia("(pointer: fine)").matches) {
    $$(".chapter__vis, .phero__vis").forEach(function (v) {
      var o = $(".obj, .phone3d, .scene__tile", v);
      if (!o) return;
      var b = gsap.getProperty(o, "rotationY"), c = gsap.getProperty(o, "rotationX");
      var rx = gsap.quickTo(o, "rotationY", { duration: 1, ease: "power3" }), ry = gsap.quickTo(o, "rotationX", { duration: 1, ease: "power3" });
      v.addEventListener("mousemove", function (e) {
        var r = v.getBoundingClientRect();
        rx(b + ((e.clientX - r.left) / r.width - 0.5) * 10);
        ry(c - ((e.clientY - r.top) / r.height - 0.5) * 8);
      });
      v.addEventListener("mouseleave", function () { rx(b); ry(c); });
    });
  }

  window.addEventListener("load", function () { ST.refresh(); });
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(function () { ST.refresh(); });
})();
