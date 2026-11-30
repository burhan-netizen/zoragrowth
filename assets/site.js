/* Zora Growth: interactions and scroll storytelling */
(function () {
  "use strict";
  var doc = document.documentElement;
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var hasGsap = typeof window.gsap !== "undefined" && typeof window.ScrollTrigger !== "undefined";
  var $ = function (s, c) { return (c || document).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); };

  /* ---------- Header, menu ---------- */
  var hdr = $(".hdr");
  var lastY = 0;
  function onScroll() {
    var y = window.scrollY || 0;
    if (!hdr) return;
    hdr.classList.toggle("is-scrolled", y > 30);
    if (!doc.classList.contains("menu-open")) hdr.classList.toggle("is-hidden", y > lastY && y > 500);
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

  /* ---------- Contact form to WhatsApp ---------- */
  var form = $("#enquiry");
  if (form) form.addEventListener("submit", function (e) {
    e.preventDefault();
    var d = new FormData(form);
    var msg = "Hi Zora Growth, I'd like a free website preview.%0A%0A" +
      "Name: " + encodeURIComponent(d.get("name") || "") + "%0A" +
      "Business: " + encodeURIComponent(d.get("business") || "") + "%0A" +
      "Type: " + encodeURIComponent(d.get("type") || "") + "%0A" +
      "City: " + encodeURIComponent(d.get("city") || "") + "%0A" +
      "Phone: " + encodeURIComponent(d.get("phone") || "") + "%0A" +
      "Note: " + encodeURIComponent(d.get("note") || "");
    window.open("https://wa.me/919664580272?text=" + msg, "_blank", "noopener");
  });

  /* ---------- Reading progress (guides) ---------- */
  var prog = $(".progress");

  /* ---------- No GSAP or reduced motion: show everything ---------- */
  var loader = $(".loader");
  function killLoader() { if (loader) loader.remove(); }
  if (!hasGsap || reduce) {
    killLoader();
    doc.classList.remove("arrive");
    $$(".skel").forEach(function (s) { s.style.display = "none"; });
    if (prog) window.addEventListener("scroll", function () {
      var h = document.body.scrollHeight - innerHeight;
      prog.style.transform = "scaleX(" + (h > 0 ? scrollY / h : 0) + ")";
    }, { passive: true });
    $$("[data-count]").forEach(function (el) { el.textContent = el.getAttribute("data-count-to") || el.textContent; });
    return;
  }

  var gsap = window.gsap, ST = window.ScrollTrigger;
  gsap.registerPlugin(ST);
  gsap.defaults({ ease: "power3.out", duration: 1 });

  /* ---------- Smooth scroll ---------- */
  if (typeof window.Lenis !== "undefined" && window.matchMedia("(pointer: fine)").matches) {
    var lenis = new window.Lenis({ lerp: 0.1, wheelMultiplier: 1 });
    window.__lenis = lenis;
    lenis.on("scroll", ST.update);
    gsap.ticker.add(function (t) { lenis.raf(t * 1000); });
    gsap.ticker.lagSmoothing(0);
    $$('a[href^="#"]').forEach(function (a) {
      a.addEventListener("click", function (e) {
        var id = a.getAttribute("href");
        if (id.length > 1 && $(id)) { e.preventDefault(); lenis.scrollTo(id, { offset: -80 }); }
      });
    });
  }

  /* ---------- Split words ---------- */
  function split(el) {
    if (el.__split) return el.__split;
    var out = [];
    (function walk(node) {
      Array.prototype.slice.call(node.childNodes).forEach(function (n) {
        if (n.nodeType === 3) {
          var parts = n.textContent.split(/(\s+)/);
          var frag = document.createDocumentFragment();
          parts.forEach(function (p) {
            if (!p) return;
            if (/^\s+$/.test(p)) { frag.appendChild(document.createTextNode(p)); return; }
            var w = document.createElement("span"); w.className = "w";
            var i = document.createElement("span"); i.textContent = p;
            w.appendChild(i); frag.appendChild(w); out.push(i);
          });
          n.parentNode.replaceChild(frag, n);
        } else if (n.nodeType === 1 && n.tagName !== "BR" && n.tagName !== "svg" && n.tagName !== "SVG") {
          walk(n);
        }
      });
    })(el);
    el.__split = out;
    return out;
  }

  /* ---------- Page intro (loader once per session, then reveal) ---------- */
  var intro = gsap.timeline({ paused: true });
  function heroIn() {
    var h = $("[data-hero]");
    if (!h) return;
    var words = $$("[data-hero-split]", h).reduce(function (a, el) { return a.concat(split(el)); }, []);
    intro.from(words, { yPercent: 110, duration: 1.1, stagger: 0.04, ease: "power4.out" }, 0.05);
    intro.from($$("[data-hero-fade]", h), { y: 24, opacity: 0, duration: 0.9, stagger: 0.08 }, 0.45);
  }
  heroIn();

  var curtain = $(".curtain");
  function start() {
    if (curtain && doc.classList.contains("arrive")) {
      try { sessionStorage.removeItem("zg-trans"); } catch (e) {}
      gsap.fromTo(curtain, { yPercent: 0 }, { yPercent: -101, duration: 0.8, ease: "power4.inOut", onComplete: function () { doc.classList.remove("arrive"); } });
      intro.play(0.15);
    } else {
      intro.play();
    }
  }

  if (loader && !doc.classList.contains("no-loader")) {
    try { sessionStorage.setItem("zg-seen", "1"); } catch (e) {}
    var lw = $$(".loader .logo__word > span", loader);
    var lpin = $(".loader .logo__word svg", loader);
    var tag = $$(".loader .logo__tag span", loader);
    var tl = gsap.timeline({ onComplete: function () { killLoader(); } });
    tl.from(lw, { yPercent: 120, opacity: 0, duration: 0.7, stagger: 0.07, ease: "power4.out" })
      .fromTo(lpin, { y: -260, opacity: 0 }, { y: 0, opacity: 1, duration: 0.75, ease: "bounce.out" }, 0.2)
      .from(tag, { opacity: 0, y: 8, stagger: 0.03, duration: 0.4 }, 0.6)
      .to(loader, { yPercent: -101, duration: 0.9, ease: "power4.inOut" }, 1.35)
      .add(function () { intro.play(); }, 1.55);
  } else {
    killLoader();
    start();
  }

  /* ---------- Page transitions ---------- */
  if (curtain) {
    document.addEventListener("click", function (e) {
      var a = e.target.closest && e.target.closest("a");
      if (!a || e.defaultPrevented || e.metaKey || e.ctrlKey || e.shiftKey || a.target === "_blank") return;
      var href = a.getAttribute("href");
      if (!href || href.charAt(0) === "#" || /^(mailto|tel|https?:|\/\/)/.test(href) && a.host !== location.host) return;
      if (a.hasAttribute("download")) return;
      var url = new URL(a.href, location.href);
      if (url.origin !== location.origin || (url.pathname === location.pathname && url.hash)) return;
      e.preventDefault();
      try { sessionStorage.setItem("zg-trans", "1"); } catch (err) {}
      gsap.fromTo(curtain, { yPercent: 101 }, { yPercent: 0, duration: 0.6, ease: "power4.inOut", onComplete: function () { location.href = url.href; } });
    });
    window.addEventListener("pageshow", function (ev) { if (ev.persisted) { gsap.set(curtain, { yPercent: -101 }); } });
  }

  /* ---------- Generic reveals ---------- */
  $$("[data-split]").forEach(function (el) {
    var w = split(el);
    gsap.from(w, { yPercent: 110, duration: 1.1, stagger: 0.035, ease: "power4.out", scrollTrigger: { trigger: el, start: "top 88%" } });
  });
  $$("[data-reveal]").forEach(function (el) {
    gsap.from(el, { y: 50, opacity: 0, duration: 1.1, scrollTrigger: { trigger: el, start: "top 90%" } });
  });
  $$("[data-stagger]").forEach(function (el) {
    gsap.from(el.children, { y: 60, opacity: 0, duration: 1, stagger: 0.09, scrollTrigger: { trigger: el, start: "top 88%" } });
  });
  $$("[data-clip]").forEach(function (el) {
    gsap.fromTo(el, { clipPath: "inset(12% 12% 12% 12% round 40px)" }, { clipPath: "inset(0% 0% 0% 0% round 32px)", ease: "none", scrollTrigger: { trigger: el, start: "top 95%", end: "top 35%", scrub: true } });
  });
  $$("[data-parallax]").forEach(function (img) {
    var amt = parseFloat(img.getAttribute("data-parallax")) || 12;
    gsap.fromTo(img, { yPercent: -amt }, { yPercent: amt * 0.4, ease: "none", scrollTrigger: { trigger: img.parentElement, start: "top bottom", end: "bottom top", scrub: true } });
  });
  $$("[data-count]").forEach(function (el) {
    var to = parseFloat(el.getAttribute("data-count-to"));
    var pre = el.getAttribute("data-pre") || "", suf = el.getAttribute("data-suf") || "";
    var o = { v: 0 };
    gsap.to(o, { v: to, duration: 2, ease: "power2.out", scrollTrigger: { trigger: el, start: "top 90%" }, onUpdate: function () { el.textContent = pre + Math.round(o.v).toLocaleString("en-IN") + suf; } });
  });
  $$(".ind").forEach(function (card) {
    var img = $("img", card);
    if (img) gsap.fromTo(img, { yPercent: -6 }, { yPercent: 6, ease: "none", scrollTrigger: { trigger: card, start: "top bottom", end: "bottom top", scrub: true } });
  });
  $$(".cta__pin").forEach(function (p) {
    gsap.from(p, { y: -200, opacity: 0, duration: 1.1, ease: "bounce.out", scrollTrigger: { trigger: p, start: "top 85%" } });
  });
  if (prog) gsap.to(prog, { scaleX: 1, ease: "none", scrollTrigger: { trigger: document.body, start: "top top", end: "bottom bottom", scrub: 0.2 } });

  /* Magnetic buttons */
  if (window.matchMedia("(pointer: fine)").matches) {
    $$(".btn--lg, .fab").forEach(function (b) {
      b.addEventListener("mousemove", function (e) {
        var r = b.getBoundingClientRect();
        gsap.to(b, { x: (e.clientX - r.left - r.width / 2) * 0.2, y: (e.clientY - r.top - r.height / 2) * 0.3, duration: 0.4 });
      });
      b.addEventListener("mouseleave", function () { gsap.to(b, { x: 0, y: 0, duration: 0.7, ease: "elastic.out(1, 0.4)" }); });
    });
  }

  var mm = gsap.matchMedia();

  /* ---------- HOME: hero builds a website ---------- */
  var stage = $(".stage");
  if (stage) {
    var skel = $(".skel", stage), photo = $(".site__photo", stage), h4 = $(".site__copy h4", stage);
    var copyBits = $$(".site__copy p, .site__btns span", stage), stars = $(".site__stars", stage);
    var phone = $(".phone", stage), chips = $$(".chip", stage), ind = $$(".steps-ind span");
    var url = $(".browser__url span", stage);
    var setStep = function (n) { ind.forEach(function (s, i) { s.classList.toggle("on", i <= n); }); };

    gsap.set([phone].concat(chips), { autoAlpha: 0 });
    gsap.set(stars, { autoAlpha: 0, y: 10 });
    gsap.set(".browser", { y: 60, rotateX: 8, opacity: 0, transformPerspective: 1400 });

    var build = gsap.timeline({ paused: true });
    build.to(".browser", { y: 0, rotateX: 0, opacity: 1, duration: 1.2, ease: "power4.out" })
      .add(function () { setStep(0); }, 0.3)
      .to(skel, { opacity: 0, duration: 0.5, ease: "power1.out" }, 1.25)
      .from(photo, { clipPath: "inset(0 0 100% 0 round 14px)", duration: 1, ease: "power4.inOut" }, 1.3)
      .from($("img", photo), { scale: 1.3, duration: 1.4 }, 1.3)
      .from(split(h4), { yPercent: 110, stagger: 0.05, duration: 0.8 }, 1.45)
      .from(copyBits, { y: 14, opacity: 0, stagger: 0.07, duration: 0.6 }, 1.7)
      .add(function () { if (url) url.textContent = "kesarsweets.in"; }, 1.3);
    intro.add(function () { build.play(); }, 0.2);

    mm.add("(min-width: 1061px)", function () {
      var tl = gsap.timeline({
        scrollTrigger: {
          trigger: ".hero", start: "top top", end: "+=1600", scrub: 0.8, pin: ".hero__pin",
          onUpdate: function (self) { var p = self.progress; setStep(p < 0.22 ? 0 : p < 0.48 ? 1 : p < 0.74 ? 2 : 3); }
        }
      });
      tl.fromTo(phone, { autoAlpha: 0, y: 180, rotate: 8 }, { autoAlpha: 1, y: 0, rotate: 0, duration: 1 })
        .to(".browser", { scale: 0.96, x: -10, duration: 1 }, "<")
        .fromTo(stars, { autoAlpha: 0, y: 10 }, { autoAlpha: 1, y: 0, duration: 0.5 })
        .fromTo(chips[2], { autoAlpha: 0, y: -120, scale: 0.8 }, { autoAlpha: 1, y: 0, scale: 1, ease: "bounce.out", duration: 1 })
        .fromTo(chips[1], { autoAlpha: 0, x: -60 }, { autoAlpha: 1, x: 0, duration: 0.8 })
        .fromTo(chips[0], { autoAlpha: 0, x: 60, y: -20 }, { autoAlpha: 1, x: 0, y: 0, duration: 0.8 })
        .to(".hero__glow", { scale: 1.25, opacity: 0.8, duration: 2 }, 0)
        .to({}, { duration: 0.6 });
      return function () { setStep(0); };
    });
    mm.add("(max-width: 1060px)", function () {
      var tl = gsap.timeline({ scrollTrigger: { trigger: stage, start: "top 75%" }, delay: 2.2 });
      tl.fromTo(phone, { autoAlpha: 0, y: 120 }, { autoAlpha: 1, y: 0, duration: 0.9, onStart: function () { setStep(1); } })
        .fromTo(stars, { autoAlpha: 0 }, { autoAlpha: 1, duration: 0.4 })
        .fromTo(chips[2], { autoAlpha: 0, y: -80 }, { autoAlpha: 1, y: 0, ease: "bounce.out", duration: 0.9, onStart: function () { setStep(2); } })
        .fromTo([chips[1], chips[0]], { autoAlpha: 0, y: 20 }, { autoAlpha: 1, y: 0, stagger: 0.25, duration: 0.6, onStart: function () { setStep(3); } });
    });
  }

  /* ---------- HOME: search story ---------- */
  var gs = $(".search .gsearch");
  if (gs) {
    var q = $(".gsearch__q", gs), full = q.getAttribute("data-q") || q.textContent;
    var rows = $$(".res", gs), you = $(".res--you", gs), H = 70;
    q.textContent = "";
    rows.forEach(function (r, i) { gsap.set(r, { y: i * H }); });
    var st = gsap.timeline({ scrollTrigger: { trigger: gs, start: "top 85%", end: "top 30%", scrub: 0.6 } });
    var o = { n: 0 };
    st.to(o, { n: full.length, duration: 1, ease: "none", onUpdate: function () { q.textContent = full.slice(0, Math.round(o.n)); } })
      .from(rows, { opacity: 0, y: "+=20", stagger: 0.1, duration: 0.5 })
      .to(you, { y: 0, duration: 1, ease: "power2.inOut" })
      .to(rows.filter(function (r) { return r !== you; }), { y: "+=" + H, duration: 1, ease: "power2.inOut" }, "<")
      .from($("em", you), { scale: 0, duration: 0.4, ease: "back.out(3)" });
  }

  /* ---------- HOME: pin drop on map ---------- */
  var mw = $(".mapwrap");
  if (mw) {
    var small = $$(".mpin:not(.mpin--you)", mw), big = $(".mpin--you", mw), rip = $$(".ripple", mw), label = $(".maplabel", mw);
    var roads = $$(".map .road", mw);
    roads.forEach(function (p) { var l = p.getTotalLength ? p.getTotalLength() : 600; gsap.set(p, { strokeDasharray: l, strokeDashoffset: l }); });
    var mt = gsap.timeline({ scrollTrigger: { trigger: mw, start: "top 70%" } });
    mt.to(roads, { strokeDashoffset: 0, duration: 1.6, stagger: 0.02, ease: "power2.inOut" })
      .from(small, { y: -30, opacity: 0, stagger: 0.03, duration: 0.5, ease: "back.out(2)" }, 0.6)
      .fromTo(big, { y: -420, opacity: 0 }, { y: 0, opacity: 1, duration: 1.1, ease: "bounce.out" }, 1.3)
      .to(small, { opacity: 0.25, duration: 0.6 }, 1.9)
      .from(label, { y: 20, opacity: 0, duration: 0.6 }, 2.1)
      .add(function () {
        rip.forEach(function (r, i) { gsap.fromTo(r, { scale: 0.2, opacity: 0.9 }, { scale: 2.4, opacity: 0, duration: 2.4, ease: "power2.out", repeat: -1, delay: i * 0.8 }); });
      }, 2);
  }

  /* ---------- HOME: horizontal feature scroll ---------- */
  var hs = $(".hscroll");
  if (hs) {
    var track = $(".hscroll__track", hs);
    mm.add("(min-width: 761px)", function () {
      var dist = function () { return track.scrollWidth - window.innerWidth + 24; };
      gsap.to(track, { x: function () { return -dist(); }, ease: "none",
        scrollTrigger: { trigger: hs, start: "top top", end: function () { return "+=" + dist(); }, scrub: 0.8, pin: true, invalidateOnRefresh: true } });
      gsap.from($$(".fcard", track), { rotate: 3, y: 60, opacity: 0, stagger: 0.08, duration: 1, scrollTrigger: { trigger: hs, start: "top 70%" } });
    });
  }

  /* ---------- HOME: price drop ---------- */
  var pn = $(".price__num b");
  if (pn) {
    var from = 30000, to = 999, po = { v: from };
    var la = $(".price__label .a"), lb = $(".price__label .b");
    var pm = $(".price__num .pm");
    gsap.set(lb, { yPercent: 100, opacity: 0 });
    var pt = gsap.timeline({ scrollTrigger: { trigger: ".price__big", start: "top 80%", end: "top 15%", scrub: 0.6 } });
    pt.to(po, { v: to, duration: 1, ease: "power2.in", onUpdate: function () { pn.textContent = Math.round(po.v).toLocaleString("en-IN"); } })
      .to(la, { yPercent: -100, opacity: 0, duration: 0.3 }, 0.6)
      .to(lb, { yPercent: 0, opacity: 1, duration: 0.3 }, 0.65)
      .from(pm, { opacity: 0, width: 0, duration: 0.25 }, 0.75)
      .from(".price__strike", { opacity: 0, y: 20, duration: 0.3 }, 0.75);
    gsap.from(".plan", { y: 80, opacity: 0, stagger: 0.15, scrollTrigger: { trigger: ".plans", start: "top 85%" } });
  }

  /* ---------- Timeline ---------- */
  $$(".tl").forEach(function (tl) {
    var fill = $(".tl__fill", tl), stepsEl = $$(".tl__step", tl);
    gsap.to(fill, { scaleY: 1, ease: "none", scrollTrigger: { trigger: tl, start: "top 60%", end: "bottom 60%", scrub: true } });
    stepsEl.forEach(function (s) {
      ST.create({ trigger: s, start: "top 62%", onEnter: function () { s.classList.add("on"); }, onLeaveBack: function () { s.classList.remove("on"); } });
      gsap.from(s.children[1], { x: 40, opacity: 0, duration: 1, scrollTrigger: { trigger: s, start: "top 80%" } });
    });
  });

  /* ---------- Footer wordmark ---------- */
  var fb = $(".ftr__big");
  if (fb) gsap.from(fb, { yPercent: 40, opacity: 0, duration: 1.4, scrollTrigger: { trigger: fb, start: "top 98%" } });

  window.addEventListener("load", function () { ST.refresh(); });
})();
