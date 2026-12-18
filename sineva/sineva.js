/* Синева — заглушка сайта: лёгкие интеракции, помощь с почтой и галерея (скрыта). */
(function () {
  "use strict";

  var header = document.getElementById("sSiteHeader");
  var reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)");

  document.querySelectorAll("#sYear").forEach(function (node) {
    node.textContent = String(new Date().getFullYear());
  });

  /* ------------------------------------------------------- header scroll */
  var scrollTicking = false;
  function updateHeader() {
    scrollTicking = false;
    var y = window.pageYOffset || document.documentElement.scrollTop || 0;
    if (header) header.classList.toggle("is-scrolled", y > 12);
  }
  window.addEventListener(
    "scroll",
    function () {
      if (scrollTicking) return;
      scrollTicking = true;
      window.requestAnimationFrame(updateHeader);
    },
    { passive: true }
  );
  updateHeader();

  /* -------------------------------------------------------------- reveal */
  var revealNodes = Array.prototype.slice.call(document.querySelectorAll(".s-reveal"));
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

  /* ------------------------------------------- «Написать разработчику» */
  // На компьютере копируем адрес и показываем подтверждение (если почтовая
  // программа не настроена, mailto молча ничего не делает). На телефоне
  // дополнительно оставляем обычное поведение ссылки — открываем почту.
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

  function copyText(value) {
    if (navigator.clipboard && window.isSecureContext) {
      return navigator.clipboard.writeText(value).then(
        function () {
          return true;
        },
        function () {
          return legacyCopy(value);
        }
      );
    }
    return Promise.resolve(legacyCopy(value));
  }

  var mailLink = document.querySelector("[data-mailto]");
  var mailStatus = document.getElementById("sMailStatus");
  if (mailLink && mailStatus) {
    var mailValue = mailLink.getAttribute("data-email") || "Z.Games0@yandex.ru";
    var isMobile =
      window.matchMedia("(pointer: coarse)").matches ||
      /Android|iPhone|iPad|iPod|Mobile/i.test(navigator.userAgent || "");

    mailLink.addEventListener("click", function (event) {
      // На компьютере не отдаём клик «пустому» mailto — просто копируем и
      // показываем статус. На телефоне ссылка открывает почтовое приложение.
      if (!isMobile) event.preventDefault();

      var done = function (ok) {
        mailStatus.classList.toggle("is-error", !ok);
        mailStatus.textContent = ok
          ? "Почта скопирована: " + mailValue + ". Адрес можно вставить в письмо."
          : "Не удалось скопировать автоматически. Адрес: " + mailValue;
        mailStatus.hidden = false;
      };

      copyText(mailValue).then(done, function () {
        done(false);
      });
    });
  }

  /* ------------------------------------------------------------- gallery */
  var dialog = document.getElementById("sLightbox");
  var shots = Array.prototype.slice.call(document.querySelectorAll("[data-shot]"));
  if (!dialog || !shots.length || typeof dialog.showModal !== "function") return;

  var dialogImage = document.getElementById("sLightboxImg");
  var dialogTitle = document.getElementById("sLightboxTitle");
  var dialogDesc = document.getElementById("sLightboxDesc");
  var dialogCount = document.getElementById("sLightboxCount");
  var closeButton = document.getElementById("sLightboxClose");
  var prevButton = document.getElementById("sLightboxPrev");
  var nextButton = document.getElementById("sLightboxNext");
  var currentIndex = 0;
  var lastFocus = null;

  var items = shots.map(function (button) {
    var image = button.querySelector("img");
    var titleNode = button.querySelector(".s-shot__text strong");
    var title = button.getAttribute("data-title") || (titleNode ? titleNode.textContent : "");
    return {
      src: image ? image.getAttribute("src") : "",
      alt: image ? image.getAttribute("alt") || "" : "",
      width: image ? image.getAttribute("width") || "" : "",
      height: image ? image.getAttribute("height") || "" : "",
      title: title,
      desc: button.getAttribute("data-desc") || ""
    };
  });

  function pad(number) {
    return number < 10 ? "0" + number : String(number);
  }

  function renderLightbox(index) {
    currentIndex = (index + items.length) % items.length;
    var item = items[currentIndex];
    dialogImage.src = item.src;
    dialogImage.alt = item.alt;
    if (item.width) dialogImage.setAttribute("width", item.width);
    if (item.height) dialogImage.setAttribute("height", item.height);
    dialogTitle.textContent = item.title;
    dialogDesc.textContent = item.desc;
    dialogCount.textContent = pad(currentIndex + 1) + " / " + pad(items.length);
  }

  function openLightbox(index) {
    lastFocus = document.activeElement;
    renderLightbox(index);
    document.body.classList.add("lightbox-open");
    dialog.showModal();
  }

  shots.forEach(function (button, index) {
    button.addEventListener("click", function () {
      openLightbox(index);
    });
  });

  closeButton.addEventListener("click", function () {
    dialog.close();
  });

  prevButton.addEventListener("click", function () {
    renderLightbox(currentIndex - 1);
  });

  nextButton.addEventListener("click", function () {
    renderLightbox(currentIndex + 1);
  });

  dialog.addEventListener("keydown", function (event) {
    if (event.key === "ArrowLeft") {
      event.preventDefault();
      renderLightbox(currentIndex - 1);
    } else if (event.key === "ArrowRight") {
      event.preventDefault();
      renderLightbox(currentIndex + 1);
    }
  });

  dialog.addEventListener("click", function (event) {
    if (event.target === dialog) dialog.close();
  });

  dialog.addEventListener("close", function () {
    document.body.classList.remove("lightbox-open");
    if (lastFocus && typeof lastFocus.focus === "function") {
      lastFocus.focus({ preventScroll: true });
    }
  });
})();
