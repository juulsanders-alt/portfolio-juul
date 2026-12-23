// ============================================================
// JUUL SANDERS — PORTFOLIO
// Scroll-animaties, taal (NL/EN/DE) en de afdelingskeuze.
// ============================================================
(() => {
  const RM = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const IO = "IntersectionObserver" in window;
  const store = {
    get(k) { try { return localStorage.getItem(k); } catch (e) { return null; } },
    set(k, v) { try { localStorage.setItem(k, v); } catch (e) {} }
  };

  /* ---------- foto in de hero zoomt rustig in ---------- */
  requestAnimationFrame(() => document.body.classList.add("is-loaded"));

  /* ---------- reveal bij scrollen ---------- */
  const reveals = [...document.querySelectorAll(".reveal")];
  const toon = (el) => el.classList.add("visible");
  let ro = null;
  if (IO && !RM) {
    ro = new IntersectionObserver((entries) => {
      entries.forEach((e) => {
        if (e.isIntersecting) { toon(e.target); ro.unobserve(e.target); }
      });
    }, { threshold: 0.01, rootMargin: "0px 0px -40px 0px" });
    reveals.forEach((el) => ro.observe(el));
    // vangnet: alles wat al in beeld is, en alles als de bezoeker onderaan is
    requestAnimationFrame(() => reveals.forEach((el) => {
      if (el.getBoundingClientRect().top < innerHeight) toon(el);
    }));
    setTimeout(() => reveals.forEach((el) => {
      if (el.getBoundingClientRect().top < innerHeight) toon(el);
    }), 1500);
  } else {
    reveals.forEach(toon);
  }
  function onderaan() {
    if (innerHeight + scrollY >= document.documentElement.scrollHeight - 120) reveals.forEach(toon);
  }

  /* ---------- voortgangsbalk, nav, parallax, tijdlijn ---------- */
  const bar = document.getElementById("progressBar");
  const nav = document.getElementById("nav");
  const parallax = [...document.querySelectorAll("[data-parallax]")];
  const timeline = document.querySelector(".timeline");
  let ticking = false;

  function frame() {
    const y = scrollY;
    const max = document.documentElement.scrollHeight - innerHeight;
    bar.style.transform = `scaleX(${max > 0 ? y / max : 0})`;
    nav.classList.toggle("scrolled", y > 60);
    onderaan();
    if (!RM) {
      parallax.forEach((el) => {
        const r = el.getBoundingClientRect();
        if (r.bottom < 0 || r.top > innerHeight) return;
        el.style.transform = `translateY(${y * parseFloat(el.dataset.parallax)}px)`;
      });
      if (timeline) {
        const r = timeline.getBoundingClientRect();
        const p = Math.min(1, Math.max(0, (innerHeight * 0.75 - r.top) / r.height));
        timeline.style.setProperty("--tl", p.toFixed(3));
      }
    }
    ticking = false;
  }
  addEventListener("scroll", () => {
    if (!ticking) { ticking = true; requestAnimationFrame(frame); }
  }, { passive: true });
  addEventListener("resize", frame);
  frame();

  /* ---------- tellers die oplopen ---------- */
  const counters = document.querySelectorAll(".stat-num[data-count]");
  if (IO && !RM) {
    counters.forEach((el) => { el.textContent = "0"; });
    const co = new IntersectionObserver((entries) => {
      entries.forEach((e) => {
        if (!e.isIntersecting) return;
        const el = e.target;
        const doel = parseInt(el.dataset.count, 10);
        const start = performance.now();
        const duur = 1400;
        (function tel(nu) {
          const t = Math.min((nu - start) / duur, 1);
          el.textContent = Math.round((1 - Math.pow(1 - t, 3)) * doel);
          if (t < 1) requestAnimationFrame(tel);
        })(start);
        co.unobserve(el);
      });
    }, { threshold: 0.6 });
    counters.forEach((el) => co.observe(el));
  }

  /* ---------- taal ---------- */
  const DICT = window.I18N || { meta: {}, en: {}, de: {} };
  const nodes = [...document.querySelectorAll("[data-i]")];
  DICT.nl = {};
  nodes.forEach((n) => { DICT.nl[n.dataset.i] = n.innerHTML; });
  let lang = "nl";
  // onderwerp blijft neutraal tot de bezoeker zelf een afdeling kiest
  let dept = store.get("dept") || "none";

  function applyLinks() {
    const m = DICT.meta[lang] || DICT.meta.nl;
    const s = encodeURIComponent((m && m.subject[dept]) || "Stage 2027");
    document.querySelectorAll("[data-mail]").forEach((a) => {
      a.href = "mailto:juulsanders@hotmail.com?subject=" + s;
    });
    document.querySelectorAll("[data-cv]").forEach((a) => {
      a.href = "cv/juul-sanders-cv-" + lang + ".pdf?v=20261223";
    });
  }
  function setLang(l, bewaar) {
    if (!DICT[l]) l = "nl";
    lang = l;
    const d = DICT[l];
    nodes.forEach((n) => { const k = n.dataset.i; if (d[k] != null) n.innerHTML = d[k]; });
    document.documentElement.lang = l;
    const m = DICT.meta[l];
    if (m) {
      document.title = m.title;
      const md = document.querySelector('meta[name="description"]');
      if (md) md.content = m.desc;
    }
    document.querySelectorAll("[data-lang]").forEach((b) => b.setAttribute("aria-pressed", String(b.dataset.lang === l)));
    applyLinks();
    if (bewaar) store.set("lang", l);
  }
  document.querySelectorAll("[data-lang]").forEach((b) => b.addEventListener("click", () => setLang(b.dataset.lang, true)));

  const param = new URLSearchParams(location.search).get("lang");
  const eerste = param || store.get("lang") || (navigator.language || "nl").slice(0, 2).toLowerCase();
  setLang(["nl", "en", "de"].includes(eerste) ? eerste : "nl", false);

  /* ---------- de afdelingskeuze ---------- */
  const panelen = document.querySelector(".afd-panelen");
  function setDept(d, bewaar) {
    const toon = document.querySelector(`[data-panel="${d}"]`) ? d : "keuken";
    dept = toon === d ? d : "none";
    document.querySelectorAll("[data-dept]").forEach((b) => b.setAttribute("aria-pressed", String(b.dataset.dept === toon)));
    document.querySelectorAll("[data-panel]").forEach((p) => p.classList.toggle("is-open", p.dataset.panel === toon));
    applyLinks();
    if (bewaar) store.set("dept", d);
  }
  if (panelen) {
    panelen.classList.add("is-actief");
    document.querySelectorAll("[data-dept]").forEach((b) => b.addEventListener("click", () => setDept(b.dataset.dept, true)));
    setDept(dept, false);
  }
})();
