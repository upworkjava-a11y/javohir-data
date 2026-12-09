(() => {
  const lang = document.body.dataset.lang || "uz";
  try {
    localStorage.setItem("javohir_lang", lang);
  } catch (_) {}

  document.querySelectorAll(".lang__btn").forEach((btn) => {
    btn.addEventListener("click", () => {
      try {
        localStorage.setItem("javohir_lang", btn.dataset.lang || btn.textContent.trim().toLowerCase());
      } catch (_) {}
    });
  });

  const burger = document.querySelector("[data-menu-toggle]");
  const drawer = document.querySelector("[data-menu-drawer]");
  if (burger && drawer) {
    burger.addEventListener("click", () => {
      const open = drawer.hasAttribute("hidden");
      if (open) drawer.removeAttribute("hidden");
      else drawer.setAttribute("hidden", "");
      burger.setAttribute("aria-expanded", String(open));
    });
    drawer.querySelectorAll("a").forEach((link) => {
      link.addEventListener("click", () => {
        drawer.setAttribute("hidden", "");
        burger.setAttribute("aria-expanded", "false");
      });
    });
  }

  const reveals = document.querySelectorAll(".reveal");
  if ("IntersectionObserver" in window) {
    const io = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            entry.target.classList.add("is-in");
            io.unobserve(entry.target);
          }
        });
      },
      { threshold: 0.12 }
    );
    reveals.forEach((el) => {
      if (!el.closest(".hero")) io.observe(el);
      else el.classList.add("is-in");
    });
  } else {
    reveals.forEach((el) => el.classList.add("is-in"));
  }

  const welcome = document.querySelector("[data-welcome]");
  const KEY = "javohir_welcome_seen_v2";
  const closeWelcome = () => {
    if (!welcome) return;
    try {
      localStorage.setItem(KEY, "1");
    } catch (_) {}
    if (welcome.open) welcome.close();
  };
  if (welcome && typeof welcome.showModal === "function") {
    let seen = false;
    try {
      seen = localStorage.getItem(KEY) === "1";
    } catch (_) {}
    if (!seen) {
      setTimeout(() => {
        try {
          welcome.showModal();
        } catch (_) {}
      }, 350);
    }
    welcome.querySelectorAll("[data-welcome-close]").forEach((el) => {
      el.addEventListener("click", (e) => {
        const href = el.getAttribute("href") || "";
        if (!(el.tagName === "A" && href.startsWith("#"))) {
          e.preventDefault();
        }
        closeWelcome();
      });
    });
    welcome.addEventListener("cancel", (e) => {
      e.preventDefault();
      closeWelcome();
    });
    welcome.addEventListener("click", (e) => {
      if (e.target === welcome) closeWelcome();
    });
  }
})();
