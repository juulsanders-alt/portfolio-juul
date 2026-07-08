// ============================================================
// JUUL SANDERS — PORTFOLIO · scroll-animaties
// ============================================================

// ---------- Reveal bij scrollen (IntersectionObserver) ----------
const revealEls = document.querySelectorAll(".reveal");
const revealObserver = new IntersectionObserver(
  (entries) => {
    entries.forEach((entry) => {
      if (entry.isIntersecting) {
        entry.target.classList.add("visible");
        revealObserver.unobserve(entry.target);
      }
    });
  },
  { threshold: 0.15, rootMargin: "0px 0px -40px 0px" }
);
revealEls.forEach((el) => revealObserver.observe(el));

// ---------- Voortgangsbalk + nav-achtergrond ----------
const progressBar = document.getElementById("progressBar");
const nav = document.getElementById("nav");

function onScroll() {
  const scrollTop = window.scrollY;
  const docHeight = document.documentElement.scrollHeight - window.innerHeight;
  progressBar.style.width = (docHeight > 0 ? (scrollTop / docHeight) * 100 : 0) + "%";
  nav.classList.toggle("scrolled", scrollTop > 60);
}
window.addEventListener("scroll", onScroll, { passive: true });
onScroll();

// ---------- Zachte parallax in de hero ----------
const parallaxEls = document.querySelectorAll("[data-parallax]");
let ticking = false;
window.addEventListener(
  "scroll",
  () => {
    if (!ticking) {
      requestAnimationFrame(() => {
        const y = window.scrollY;
        parallaxEls.forEach((el) => {
          const speed = parseFloat(el.dataset.parallax);
          el.style.transform = `translateY(${y * speed}px)`;
        });
        ticking = false;
      });
      ticking = true;
    }
  },
  { passive: true }
);

// ---------- Tellers die oplopen zodra je ze ziet ----------
const counters = document.querySelectorAll(".stat-num");
const counterObserver = new IntersectionObserver(
  (entries) => {
    entries.forEach((entry) => {
      if (!entry.isIntersecting) return;
      const el = entry.target;
      const target = parseInt(el.dataset.count, 10);
      const duur = 1400;
      const start = performance.now();
      function tel(nu) {
        const t = Math.min((nu - start) / duur, 1);
        const eased = 1 - Math.pow(1 - t, 3); // ease-out
        el.textContent = Math.round(eased * target);
        if (t < 1) requestAnimationFrame(tel);
      }
      requestAnimationFrame(tel);
      counterObserver.unobserve(el);
    });
  },
  { threshold: 0.6 }
);
counters.forEach((el) => counterObserver.observe(el));
