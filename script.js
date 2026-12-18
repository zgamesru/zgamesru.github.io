/* ZGames studio site — небольшие, но полезные интеракции. */
(function () {
  "use strict";

  var header = document.getElementById("siteHeader");
  var navToggle = document.getElementById("navToggle");
  var mobileNav = document.getElementById("mobileNav");
  var main = document.getElementById("main");
  var footer = document.querySelector(".site-footer");
  var toast = document.getElementById("toast");
  var reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)");
  var menuOpen = false;
  var toastTimer = 0;

  /* --------------------------------------------------------------- year */
  document.querySelectorAll("#year").forEach(function (node) {
    node.textContent = String(new Date().getFullYear());
  });

  /* ------------------------------------------------------------ toast */
  function showToast(message) {
    if (!toast) return;
    toast.textContent = message;
    toast.classList.add("is-visible");
    window.clearTimeout(toastTimer);
    toastTimer = window.setTimeout(function () {
      toast.classList.remove("is-visible");
    }, 2800);
  }

  /* ------------------------------------------------------- mobile menu */
  function setMenu(open, options) {
    options = options || {};
    if (!mobileNav || !navToggle) return;
    menuOpen = Boolean(open);
    mobileNav.hidden = !menuOpen;
    navToggle.setAttribute("aria-expanded", String(menuOpen));
    navToggle.setAttribute("aria-label", menuOpen ? "Закрыть меню" : "Открыть меню");
    document.body.classList.toggle("menu-open", menuOpen);
    if (header) header.classList.toggle("is-open", menuOpen);
    if (main) main.inert = menuOpen;
    if (footer) footer.inert = menuOpen;

    if (menuOpen) {
      var firstLink = mobileNav.querySelector("a");
      if (firstLink) {
        window.requestAnimationFrame(function () {
          firstLink.focus({ preventScroll: true });
        });
      }
    } else if (options.returnFocus && navToggle) {
      navToggle.focus({ preventScroll: true });
    }
  }

  if (navToggle && mobileNav) {
    navToggle.addEventListener("click", function () {
      setMenu(!menuOpen, { returnFocus: false });
    });

    mobileNav.querySelectorAll("a").forEach(function (link) {
      link.addEventListener("click", function () {
        if (menuOpen) setMenu(false, { returnFocus: false });
      });
    });

    document.addEventListener("keydown", function (event) {
      if (event.key === "Escape" && menuOpen) {
        event.preventDefault();
        setMenu(false, { returnFocus: true });
      }
    });

    var desktopQuery = window.matchMedia("(min-width: 981px)");
    var onDesktop = function (event) {
      if (event.matches && menuOpen) setMenu(false, { returnFocus: false });
    };
    if (typeof desktopQuery.addEventListener === "function") {
      desktopQuery.addEventListener("change", onDesktop);
    } else if (typeof desktopQuery.addListener === "function") {
      desktopQuery.addListener(onDesktop);
    }
  }

  /* --------------------------------------------------- header + scrollspy */
  var spyLinks = Array.prototype.slice.call(document.querySelectorAll(".nav [data-spy]"));
  var spySections = spyLinks.map(function (link) {
    return document.getElementById(link.getAttribute("data-spy"));
  });
  var scrollTicking = false;

  function updateScrollUI() {
    scrollTicking = false;
    var y = window.pageYOffset || document.documentElement.scrollTop || 0;
    if (header) header.classList.toggle("is-scrolled", y > 12);

    var current = "";
    for (var i = 0; i < spySections.length; i += 1) {
      var section = spySections[i];
      if (section && section.getBoundingClientRect().top <= 170) current = section.id;
    }
    spyLinks.forEach(function (link) {
      var isActive = link.getAttribute("data-spy") === current;
      link.classList.toggle("is-active", isActive);
      if (isActive) link.setAttribute("aria-current", "location");
      else link.removeAttribute("aria-current");
    });
  }

  function requestScrollUI() {
    if (scrollTicking) return;
    scrollTicking = true;
    window.requestAnimationFrame(updateScrollUI);
  }

  window.addEventListener("scroll", requestScrollUI, { passive: true });
  window.addEventListener("resize", requestScrollUI);
  updateScrollUI();

  /* -------------------------------------------------------------- reveal */
  var revealNodes = Array.prototype.slice.call(document.querySelectorAll(".reveal"));
  if (!("IntersectionObserver" in window) || reduceMotion.matches) {
    revealNodes.forEach(function (node) {
      node.classList.add("is-visible");
    });
  } else {
    var revealObserver = new IntersectionObserver(
      function (entries, observer) {
        entries.forEach(function (entry) {
          if (entry.isIntersecting) {
            entry.target.classList.add("is-visible");
            observer.unobserve(entry.target);
          }
        });
      },
      { rootMargin: "0px 0px -6% 0px", threshold: 0.08 }
    );
    revealNodes.forEach(function (node) {
      revealObserver.observe(node);
    });
  }

  /* ------------------------------------------------- hero cover parallax */
  var heroStage = document.querySelector(".hero-stage");
  var heroCovers = heroStage
    ? Array.prototype.slice.call(heroStage.querySelectorAll(".hero-cover"))
    : [];
  var finePointer = window.matchMedia("(hover: hover) and (pointer: fine)");

  function resetCovers() {
    heroCovers.forEach(function (cover) {
      cover.style.removeProperty("--px");
      cover.style.removeProperty("--py");
    });
  }

  if (heroStage && heroCovers.length && finePointer.matches && !reduceMotion.matches) {
    var pointerFrame = 0;
    var pointerPosition = null;

    var applyPointer = function () {
      pointerFrame = 0;
      if (!pointerPosition) return;
      if (window.innerWidth <= 980) {
        resetCovers();
        return;
      }
      var rect = heroStage.getBoundingClientRect();
      var nx = (pointerPosition.x - (rect.left + rect.width / 2)) / rect.width;
      var ny = (pointerPosition.y - (rect.top + rect.height / 2)) / rect.height;
      heroCovers.forEach(function (cover, index) {
        var direction = index === 0 ? 1 : -1;
        cover.style.setProperty("--px", (nx * 10 * direction).toFixed(2) + "px");
        cover.style.setProperty("--py", (ny * 8 * direction).toFixed(2) + "px");
      });
    };

    heroStage.addEventListener(
      "pointermove",
      function (event) {
        if (event.pointerType && event.pointerType !== "mouse") return;
        if (reduceMotion.matches) return;
        pointerPosition = { x: event.clientX, y: event.clientY };
        if (!pointerFrame) pointerFrame = window.requestAnimationFrame(applyPointer);
      },
      { passive: true }
    );

    heroStage.addEventListener("pointerleave", function () {
      pointerPosition = null;
      resetCovers();
    });

    window.addEventListener("resize", function () {
      if (window.innerWidth <= 980) resetCovers();
    });
  }

  /* ---------------------------------------------------------- copy email */
  function legacyCopy(value) {
    var area = document.createElement("textarea");
    area.value = value;
    area.setAttribute("readonly", "");
    area.style.position = "fixed";
    area.style.opacity = "0";
    document.body.appendChild(area);
    area.select();
    var ok = false;
    try {
      ok = document.execCommand("copy");
    } catch (error) {
      ok = false;
    }
    document.body.removeChild(area);
    return ok;
  }

  document.querySelectorAll("[data-copy-email]").forEach(function (button) {
    var originalIcon = button.innerHTML;
    var originalLabel = button.getAttribute("aria-label") || "Скопировать адрес почты";
    var resetTimer = 0;

    button.addEventListener("click", function () {
      var value = button.getAttribute("data-copy-email") || "";
      var done = function (ok) {
        if (ok) {
          button.classList.add("is-copied");
          button.innerHTML =
            '<svg width="16" height="16" aria-hidden="true"><use href="#i-check"></use></svg>';
          button.setAttribute("aria-label", "Адрес скопирован");
          showToast("Адрес скопирован: " + value);
        } else {
          showToast("Не удалось скопировать. Адрес: " + value);
        }
        window.clearTimeout(resetTimer);
        resetTimer = window.setTimeout(function () {
          button.classList.remove("is-copied");
          button.innerHTML = originalIcon;
          button.setAttribute("aria-label", originalLabel);
        }, 2400);
      };

      if (navigator.clipboard && window.isSecureContext) {
        navigator.clipboard.writeText(value).then(
          function () {
            done(true);
          },
          function () {
            done(legacyCopy(value));
          }
        );
      } else {
        done(legacyCopy(value));
      }
    });
  });
})();
