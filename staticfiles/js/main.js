// Scroll reveal animation
const io = new IntersectionObserver(
  (es) =>
    es.forEach((e) => {
      if (e.isIntersecting) {
        e.target.classList.add("in");
        io.unobserve(e.target);
      }
    }),
  { threshold: 0.12 },
);

document.querySelectorAll(".reveal").forEach((el) => io.observe(el));

// Counter animation
const co = new IntersectionObserver((es) =>
  es.forEach((e) => {
    if (!e.isIntersecting) return;

    const el = e.target;
    const n = +el.dataset.count;
    let i = 0;

    const t = setInterval(() => {
      el.textContent = ++i;
      if (i >= n) clearInterval(t);
    }, 700 / n);

    co.unobserve(el);
  }),
);

document.querySelectorAll("[data-count]").forEach((el) => co.observe(el));

// Navbar scroll effect
addEventListener(
  "scroll",
  () => {
    document.getElementById("nav").classList.toggle("solid", scrollY > 40);
  },
  { passive: true },
);

// Mobile dropdown menus
document.querySelectorAll(".dd-toggle").forEach((toggle) => {
  toggle.addEventListener("click", function (e) {
    if (window.innerWidth <= 860) {
      e.preventDefault();

      const dropdown = this.closest(".dd");

      document.querySelectorAll(".dd.active").forEach((item) => {
        if (item !== dropdown) {
          item.classList.remove("active");
        }
      });

      dropdown.classList.toggle("active");
    }
  });
});

// Close mobile dropdowns when clicking outside
document.addEventListener("click", function (e) {
  if (!e.target.closest(".dd")) {
    document.querySelectorAll(".dd.active").forEach((item) => {
      item.classList.remove("active");
    });
  }
});

// Reset dropdowns when resizing to desktop
window.addEventListener("resize", function () {
  if (window.innerWidth > 860) {
    document.querySelectorAll(".dd.active").forEach((item) => {
      item.classList.remove("active");
    });
  }
});
