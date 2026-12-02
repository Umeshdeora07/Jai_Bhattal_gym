/* Jai Bhattal — motion layer: smooth scrolling, entrance and scroll animations.
   Uses GSAP (ScrollTrigger, SplitText) and Lenis from assets/vendor/.
   Runs only when <html> has the "motion" class (set in <head> unless the
   visitor's device asks for reduced motion). Without it, the site works as before. */
(function () {
  "use strict";
  var root = document.documentElement;
  var loader = document.querySelector(".loader");

  function giveUp() {
    root.classList.remove("motion", "intro");
    if (loader) loader.remove();
  }
  if (!root.classList.contains("motion") || !window.gsap || !window.ScrollTrigger || !window.SplitText || !window.Lenis) {
    giveUp();
    return;
  }

  gsap.registerPlugin(ScrollTrigger, SplitText);
  var EASE = "expo.out";
  var mm = gsap.matchMedia();

  /* ---------- Smooth scroll ---------- */
  var lenis = new Lenis({ lerp: 0.1 });
  lenis.on("scroll", ScrollTrigger.update);
  gsap.ticker.add(function (t) { lenis.raf(t * 1000); });
  gsap.ticker.lagSmoothing(0);

  /* In-page links (menu, "See plans", "Book yours"): glide instead of jump */
  document.addEventListener("click", function (e) {
    if (e.defaultPrevented || e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
    var a = e.target.closest && e.target.closest('a[href^="#"]');
    if (!a) return;
    var id = a.getAttribute("href");
    var target = id.length > 1 && document.getElementById(id.slice(1));
    if (!target) return;
    e.preventDefault();
    lenis.scrollTo(target, { offset: id === "#main" ? 0 : -24, duration: 1.4 });
    if (history.pushState) history.pushState(null, "", id);
    if (!target.hasAttribute("tabindex")) target.setAttribute("tabindex", "-1");
    target.focus({ preventScroll: true });
  });

  /* Pause page scrolling while the certificate viewer is open */
  document.querySelectorAll("dialog").forEach(function (d) {
    new MutationObserver(function () {
      if (d.open) lenis.stop(); else lenis.start();
    }).observe(d, { attributes: true, attributeFilter: ["open"] });
  });

  /* ---------- Header hides on the way down, returns on the way up ---------- */
  var header = document.querySelector(".site-header");
  var lastY = 0;
  if (header) {
    lenis.on("scroll", function (e) {
      var y = e.scroll;
      var hide = y > lastY && y > 240 && !header.classList.contains("menu-open") && !header.contains(document.activeElement);
      header.classList.toggle("is-hidden", hide);
      lastY = y;
    });
    header.addEventListener("focusin", function () { header.classList.remove("is-hidden"); });
  }

  /* ---------- The simple fade-in steps aside: GSAP handles entrances ---------- */
  var revealEls = Array.prototype.slice.call(document.querySelectorAll(".reveal"));
  revealEls.forEach(function (el) {
    el.classList.remove("reveal", "is-in");
    el.style.transitionDelay = ""; // set by main.js; would slow down hover effects
  });

  /* ---------- Intro screen (first visit in a session), then the hero ---------- */
  var heroCard = document.querySelector(".hero-card");
  var intro = gsap.timeline();
  if (loader && root.classList.contains("intro")) {
    try { sessionStorage.setItem("jb-intro", "1"); } catch (err) { /* private mode */ }
    lenis.stop();
    var name = new SplitText(".loader-name", { type: "chars", mask: "chars", charsClass: "ch" });
    gsap.set(".loader-inner", { visibility: "visible" });
    intro
      .from(name.chars, { yPercent: 110, duration: 0.9, ease: EASE, stagger: 0.035 })
      .from(".loader-sub", { opacity: 0, y: 12, duration: 0.6 }, "-=0.55")
      .to(".loader-bar span", { scaleX: 1, duration: 0.9, ease: "power2.inOut" }, "<")
      .to(name.chars, { yPercent: -110, duration: 0.55, ease: "expo.in", stagger: 0.02 }, "+=0.1")
      .to(".loader-sub, .loader-bar", { opacity: 0, duration: 0.3 }, "<")
      .to(loader, {
        clipPath: "inset(0 0 100% 0)", duration: 0.95, ease: "expo.inOut",
        onComplete: function () { loader.remove(); root.classList.remove("intro"); lenis.start(); }
      }, "-=0.2");
    if (heroCard) intro.add(heroIn(), "-=0.55");
  } else {
    if (loader) loader.remove();
    root.classList.remove("intro");
    if (heroCard) intro.add(heroIn(), 0.05);
  }

  function heroIn() {
    var heroBg = document.createElement("div");
    heroBg.className = "hero-bg";
    heroCard.insertBefore(heroBg, heroCard.firstChild);
    heroCard.classList.add("has-bg");

    var title = new SplitText(".hero-title", { type: "lines,words", mask: "lines", linesClass: "ln" });
    var sub = new SplitText(".hero-sub", { type: "lines", mask: "lines", linesClass: "ln" });
    var t = gsap.timeline({ onComplete: function () { title.revert(); sub.revert(); } });
    t.from(heroCard, { clipPath: "inset(10% 8% 10% 8% round 18px)", duration: 1.5, ease: "expo.inOut", clearProps: "clipPath" })
      .from(heroBg, { scale: 1.3, duration: 2.4, ease: EASE }, 0)
      .from(".hero-kicker", { opacity: 0, letterSpacing: "0.6em", duration: 1.4, ease: EASE, clearProps: "letterSpacing,opacity" }, 0.45)
      .from(title.words, { yPercent: 110, duration: 1.2, ease: EASE, stagger: 0.07 }, 0.55)
      .from(sub.lines, { yPercent: 110, duration: 1, ease: EASE, stagger: 0.08 }, 0.85)
      .from(".hero-actions .btn", { y: 24, opacity: 0, duration: 0.9, ease: EASE, stagger: 0.1, clearProps: "transform,opacity" }, 1.0)
      .from(".hero-trust li", { y: 14, opacity: 0, duration: 0.8, ease: EASE, stagger: 0.08, clearProps: "transform,opacity" }, 1.1)
      .from(".day-card", { x: 90, y: 30, rotate: 7, opacity: 0, duration: 1.5, ease: EASE, clearProps: "transform,opacity" }, 0.7)
      .from(".meals li", { x: 24, opacity: 0, duration: 0.8, ease: EASE, stagger: 0.09, clearProps: "transform,opacity" }, 1.15)
      .from(".float-chip", { scale: 0, opacity: 0, duration: 0.9, ease: "back.out(2.2)", stagger: 0.15, clearProps: "transform,opacity" }, 1.5)
      .from(".trust-strip > *", { y: 16, opacity: 0, duration: 0.9, ease: EASE, stagger: 0.1, clearProps: "transform,opacity" }, 1.3);
    gsap.set(".hero-card, .trust-strip", { visibility: "visible" });

    /* the hero drifts away as you scroll past it */
    var st = { trigger: ".hero", start: "top top", end: "bottom top", scrub: true };
    gsap.to(heroCard, { scale: 0.94, borderRadius: 36, ease: "none", scrollTrigger: st });
    gsap.to(heroBg, { yPercent: 10, ease: "none", scrollTrigger: st });
    gsap.fromTo(".hero-copy", { yPercent: 0, opacity: 1 }, { yPercent: 14, opacity: 0.4, ease: "none", immediateRender: false, scrollTrigger: st });
    gsap.fromTo(".hero-visual", { yPercent: 0 }, { yPercent: -8, ease: "none", immediateRender: false, scrollTrigger: st });
    return t;
  }

  /* ---------- Statement fills in word by word ---------- */
  var statement = document.querySelector(".statement-text");
  if (statement) {
    var words = new SplitText(statement, { type: "words" }).words;
    gsap.fromTo(words, { opacity: 0.14 }, {
      opacity: 1, ease: "none", stagger: 0.1,
      scrollTrigger: { trigger: statement, start: "top 82%", end: "bottom 42%", scrub: true }
    });
    gsap.from(".statement-kicker", { x: -30, opacity: 0, duration: 1, ease: EASE, scrollTrigger: { trigger: ".statement", start: "top 80%" } });
  }

  /* ---------- Headings rise line by line ---------- */
  gsap.utils.toArray(".section-head h2, .stories-head h3, .about-head h2, .contact h2").forEach(function (h) {
    SplitText.create(h, {
      type: "lines,words", mask: "lines", linesClass: "ln", autoSplit: true,
      onSplit: function (self) {
        return gsap.from(self.words, { yPercent: 110, duration: 1.1, ease: EASE, stagger: 0.05, scrollTrigger: { trigger: h, start: "top 88%" } });
      }
    });
  });
  gsap.utils.toArray(".kicker").forEach(function (k) {
    gsap.from(k, { x: -24, opacity: 0, duration: 1, ease: EASE, clearProps: "transform,opacity", scrollTrigger: { trigger: k, start: "top 90%" } });
  });

  /* ---------- Method cards: photos unmask from the bottom ---------- */
  gsap.utils.toArray(".rule").forEach(function (card, i) {
    var t = gsap.timeline({ scrollTrigger: { trigger: card, start: "top 86%" }, delay: i * 0.12 });
    t.from(card, { y: 70, opacity: 0, duration: 1.2, ease: EASE, clearProps: "transform,opacity" })
      .from(card.querySelector(".rule-img"), { clipPath: "inset(100% 0 0 0)", duration: 1.3, ease: "expo.inOut", clearProps: "clipPath" }, 0)
      .from(card.querySelector(".rule-img img"), { scale: 1.4, duration: 1.8, ease: EASE, clearProps: "transform" }, 0)
      .from(card.querySelectorAll(".pills li"), { y: 12, opacity: 0, stagger: 0.06, duration: 0.6, ease: EASE, clearProps: "transform,opacity" }, 0.7);
  });

  /* ---------- How it works: holds still while the steps light up ---------- */
  var steps = gsap.utils.toArray(".step");
  var stepsList = document.querySelector(".steps");
  if (stepsList && steps.length) {
    var bar = document.createElement("span");
    bar.className = "steps-progress";
    bar.setAttribute("aria-hidden", "true");
    stepsList.appendChild(bar);
    mm.add("(min-width: 1024px)", function () {
      gsap.set(steps, { opacity: 0.2 });
      var t = gsap.timeline({ scrollTrigger: { trigger: "#how", start: "top top", end: "+=160%", scrub: 0.6, pin: true } });
      steps.forEach(function (s, i) {
        t.to(bar, { scaleX: (i + 1) / steps.length, duration: 1, ease: "none" }, i)
          .to(s, { opacity: 1, duration: 0.5 }, i + 0.15)
          .to(s.querySelector(".step-num"), { backgroundColor: "#5f604f", borderColor: "#5f604f", color: "#f2f0ea", scale: 1.12, rotate: -8, duration: 0.5 }, i + 0.15)
          .from(s.querySelectorAll("h3, p"), { y: 34, duration: 0.5, stagger: 0.06 }, i + 0.15);
      });
      t.to({}, { duration: 0.4 });
    });
    mm.add("(max-width: 1023px)", function () {
      gsap.fromTo(bar, { scaleX: 0 }, { scaleX: 1, ease: "none", scrollTrigger: { trigger: stepsList, start: "top 80%", end: "bottom 60%", scrub: true } });
      gsap.from(steps, { y: 50, opacity: 0, duration: 1.1, ease: EASE, stagger: 0.12, clearProps: "transform,opacity", scrollTrigger: { trigger: stepsList, start: "top 85%" } });
    });
  }

  /* ---------- Plans: cards tilt up into place ---------- */
  gsap.from(".plan", {
    y: 90, rotateX: 14, opacity: 0, transformPerspective: 900, transformOrigin: "50% 100%",
    duration: 1.3, ease: EASE, stagger: 0.12, clearProps: "transform,opacity",
    scrollTrigger: { trigger: ".plans", start: "top 82%" }
  });

  /* ---------- Numbers count up ---------- */
  function countUp(el, to, opts) {
    var node = el.firstChild; // the text before any <span>
    if (!node || node.nodeType !== 3) return;
    var obj = { v: opts.from || 0 };
    function show() {
      var n = Math.round(obj.v);
      node.nodeValue = (opts.prefix || "") + (opts.comma ? n.toLocaleString("en-IN") : n) + (opts.suffix || "");
    }
    show();
    gsap.to(obj, { v: to, duration: opts.duration || 1.8, ease: "power3.out", onUpdate: show, scrollTrigger: { trigger: el, start: "top 92%" } });
  }
  gsap.utils.toArray(".result-big").forEach(function (el) {
    var m = /−(\d+)/.exec(el.textContent);
    if (m) countUp(el, +m[1], { prefix: "−", suffix: " " });
  });
  gsap.utils.toArray(".tl-when").forEach(function (el) {
    var txt = el.textContent.trim();
    if (txt === "5,000+") countUp(el, 5000, { comma: true, suffix: "+", duration: 2.4 });
    else if (/^\d{4}$/.test(txt)) countUp(el, +txt, { from: +txt - 15, duration: 1.6 });
  });

  /* ---------- Client videos swing in ---------- */
  gsap.utils.toArray("#results .story").forEach(function (s, i) {
    gsap.from(s, {
      y: 120, rotate: i === 0 ? -6 : i === 2 ? 6 : 0, opacity: 0, duration: 1.4, ease: EASE, delay: i * 0.1,
      clearProps: "transform,opacity", scrollTrigger: { trigger: ".story-grid", start: "top 85%" }
    });
  });

  /* ---------- About: Jai's video floats against the text ---------- */
  mm.add("(min-width: 961px)", function () {
    gsap.fromTo(".about-video", { y: 80 }, { y: -60, ease: "none", scrollTrigger: { trigger: "#about", start: "top bottom", end: "bottom top", scrub: true } });
  });

  /* ---------- Moving text band: speeds up with the scroll ---------- */
  var loops = gsap.utils.toArray(".band-row").map(function (row, i) {
    return gsap.fromTo(row, { xPercent: i % 2 ? -50 : 0 }, { xPercent: i % 2 ? 0 : -50, duration: 38, ease: "none", repeat: -1 });
  });
  if (loops.length) {
    lenis.on("scroll", function (e) {
      var dir = e.direction < 0 ? -1 : 1;
      var boost = 1 + Math.min(Math.abs(e.velocity) / 6, 6);
      loops.forEach(function (l) {
        gsap.to(l, { timeScale: boost * dir, duration: 0.2, overwrite: true });
        gsap.to(l, { timeScale: dir, duration: 1.2, delay: 0.25 });
      });
    });
  }

  /* ---------- Certificates ripple in ---------- */
  gsap.from(".cert", {
    y: 40, scale: 0.94, opacity: 0, duration: 1, ease: EASE, stagger: { each: 0.06, grid: "auto" },
    clearProps: "transform,opacity", scrollTrigger: { trigger: ".certs", start: "top 85%" }
  });

  /* ---------- Everything else rises in batches ---------- */
  var handled = ".rule, .plan, .story, .step, .cert, .section-head, .stories-head, .about-head";
  var rest = revealEls.filter(function (el) { return !el.matches(handled); })
    .concat(gsap.utils.toArray(".section-head .lead, .section-head > .link-arrow, .stories-head p"));
  var pending = rest.slice();
  function rise(batch) {
    batch.forEach(function (el) { var k = pending.indexOf(el); if (k > -1) pending.splice(k, 1); });
    gsap.to(batch, { y: 0, opacity: 1, duration: 1.2, ease: EASE, stagger: 0.1, clearProps: "transform,opacity" });
  }
  gsap.set(rest, { y: 50, opacity: 0 });
  ScrollTrigger.batch(rest, { start: "top 92%", once: true, onEnter: rise });
  /* at the very bottom of the page, show anything still waiting */
  lenis.on("scroll", function (e) {
    if (pending.length && e.progress > 0.985) rise(pending.slice());
  });

  /* ---------- Mouse only: cursor follower and magnetic buttons ---------- */
  mm.add("(hover: hover) and (pointer: fine)", function () {
    var cur = document.createElement("div");
    cur.className = "cursor";
    cur.setAttribute("aria-hidden", "true");
    cur.innerHTML = '<span class="cursor-label"></span>';
    document.body.appendChild(cur);
    var label = cur.firstChild;
    var xTo = gsap.quickTo(cur, "x", { duration: 0.45, ease: "power3" });
    var yTo = gsap.quickTo(cur, "y", { duration: 0.45, ease: "power3" });
    var mx = -100, my = -100;
    function setState(t) {
      var big = t && t.closest && t.closest(".story-frame, .cert");
      var link = t && t.closest && t.closest("a, button, summary, label, input, select, textarea");
      cur.classList.toggle("is-label", !!big);
      cur.classList.toggle("is-link", !big && !!link);
      if (big) label.textContent = big.classList.contains("cert") ? "View" : "Play";
    }
    function onMove(e) {
      mx = e.clientX; my = e.clientY;
      xTo(mx); yTo(my);
      cur.classList.add("is-on");
      setState(e.target);
    }
    function onScroll() { setState(document.elementFromPoint(mx, my)); }
    function onLeave() { cur.classList.remove("is-on"); }
    window.addEventListener("mousemove", onMove);
    document.documentElement.addEventListener("mouseleave", onLeave);
    lenis.on("scroll", onScroll);

    var magnets = [];
    document.querySelectorAll(".btn").forEach(function (b) {
      function move(e) {
        var r = b.getBoundingClientRect();
        gsap.to(b, { x: (e.clientX - r.left - r.width / 2) * 0.3, y: (e.clientY - r.top - r.height / 2) * 0.4, duration: 0.4, ease: "power3" });
      }
      function leave() { gsap.to(b, { x: 0, y: 0, duration: 0.9, ease: "elastic.out(1, 0.4)", clearProps: "transform" }); }
      b.addEventListener("mousemove", move);
      b.addEventListener("mouseleave", leave);
      magnets.push([b, move, leave]);
    });

    return function () {
      window.removeEventListener("mousemove", onMove);
      document.documentElement.removeEventListener("mouseleave", onLeave);
      lenis.off("scroll", onScroll);
      magnets.forEach(function (m) { m[0].removeEventListener("mousemove", m[1]); m[0].removeEventListener("mouseleave", m[2]); });
      cur.remove();
    };
  });

  /* ---------- Keep scroll positions right when content changes height ---------- */
  if ("ResizeObserver" in window) {
    var timer, lastH = document.body.scrollHeight;
    new ResizeObserver(function () {
      var h = document.body.scrollHeight;
      if (Math.abs(h - lastH) < 2) return;
      lastH = h;
      clearTimeout(timer);
      timer = setTimeout(function () { ScrollTrigger.refresh(); }, 200);
    }).observe(document.body);
  }
  window.addEventListener("load", function () { ScrollTrigger.refresh(); });
})();
