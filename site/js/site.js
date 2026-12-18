/* On The Lake RV and Cabin Resort - site script
   ------------------------------------------------------------
   SITE SETTINGS: fill these in before launch (see README.md).
   Leave a value as "" until you have it; the site falls back
   to "call the office" wherever a link is missing.            */
var SITE = {
  // Campspot park booking page, e.g. "https://www.campspot.com/book/your-park-name"
  campspotUrl: "",
  // Branch Out Glamping booking page for the tents on our property
  branchOutUrl: "https://booking.branchoutglamping.com/on-the-lake-574025616",
  // Newsletter sign-up form action (Brevo or another service). Empty = show "coming soon".
  newsletterAction: "",
  phone: "(936) 646-3824",
  phoneHref: "tel:+19366463824"
};

(function () {
  "use strict";

  // Mobile menu
  var menuBtn = document.querySelector(".menu-btn");
  var nav = document.getElementById("nav");
  if (menuBtn && nav) {
    menuBtn.addEventListener("click", function () {
      var open = nav.classList.toggle("open");
      menuBtn.setAttribute("aria-expanded", open ? "true" : "false");
    });
  }

  // Hero video: respect reduced motion, offer pause
  var video = document.getElementById("hero-video");
  var vbtn = document.querySelector(".video-toggle");
  if (video) {
    var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)");
    var setBtn = function () { if (vbtn) vbtn.textContent = video.paused ? "Play video" : "Pause video"; };
    if (reduce && reduce.matches) { video.removeAttribute("autoplay"); video.pause(); }
    else { video.muted = true; var p = video.play(); if (p && p.catch) p.catch(function () {}); }
    video.addEventListener("play", setBtn); video.addEventListener("pause", setBtn); setBtn();
    if (vbtn) vbtn.addEventListener("click", function () { if (video.paused) video.play(); else video.pause(); });
  }

  // Booking form
  var book = document.getElementById("book-form");
  if (book) {
    var arr = book.querySelector("[name=arrival]"), dep = book.querySelector("[name=departure]");
    var iso = function (d) { return d.toISOString().slice(0, 10); };
    var today = new Date(); today.setMinutes(today.getMinutes() - today.getTimezoneOffset());
    arr.min = iso(today); dep.min = iso(today);
    arr.addEventListener("change", function () {
      if (!arr.value) return;
      var next = new Date(arr.value); next.setDate(next.getDate() + 1);
      dep.min = iso(next);
      if (!dep.value || dep.value <= arr.value) dep.value = iso(next);
    });
    book.addEventListener("submit", function (e) {
      e.preventDefault();
      var msg = book.querySelector(".msg");
      var type = book.querySelector("[name=type]").value;
      if (type === "glamping") {
        if (SITE.branchOutUrl) { window.location.href = SITE.branchOutUrl; return; }
      } else if (SITE.campspotUrl) {
        var q = new URLSearchParams({
          checkin: arr.value, checkout: dep.value,
          adults: book.querySelector("[name=adults]").value,
          children: book.querySelector("[name=children]").value
        });
        window.location.href = SITE.campspotUrl + (SITE.campspotUrl.indexOf("?") < 0 ? "?" : "&") + q.toString();
        return;
      }
      msg.hidden = false;
      msg.innerHTML = "";
      msg.appendChild(document.createTextNode("Online booking is opening soon. Until then, call us at "));
      var a = document.createElement("a"); a.href = SITE.phoneHref; a.textContent = SITE.phone;
      msg.appendChild(a); msg.appendChild(document.createTextNode(" and we'll get you set up."));
    });
  }

  // "Stay with us" glamping links
  document.querySelectorAll("[data-branchout]").forEach(function (a) {
    if (SITE.branchOutUrl) { a.href = SITE.branchOutUrl; a.target = "_blank"; a.rel = "noopener"; }
  });

  // Newsletter
  var news = document.getElementById("news-form");
  if (news) {
    if (SITE.newsletterAction) { news.action = SITE.newsletterAction; news.method = "post"; }
    else news.addEventListener("submit", function (e) {
      e.preventDefault();
      var m = news.querySelector(".msg"); m.hidden = false;
      m.textContent = "Thanks! Email sign-up is opening soon. Follow us on Facebook in the meantime.";
    });
  }

  // Things to do filters
  var filters = document.getElementById("filters");
  if (filters) {
    filters.addEventListener("click", function (e) {
      var b = e.target.closest("button"); if (!b) return;
      var c = b.getAttribute("data-c");
      filters.querySelectorAll("button").forEach(function (x) { x.setAttribute("aria-pressed", x === b ? "true" : "false"); });
      document.querySelectorAll(".cat").forEach(function (s) { s.hidden = !(c === "all" || s.getAttribute("data-c") === c); });
    });
  }

  // Gallery lightbox
  var dlg = document.getElementById("lightbox");
  if (dlg && dlg.showModal) {
    var big = dlg.querySelector("img"), cap = dlg.querySelector("p");
    document.querySelectorAll(".gallery button").forEach(function (b) {
      b.addEventListener("click", function () {
        var img = b.querySelector("img");
        big.src = img.src; big.alt = img.alt; cap.textContent = img.alt;
        dlg.showModal();
      });
    });
    dlg.querySelector(".close").addEventListener("click", function () { dlg.close(); });
    dlg.addEventListener("click", function (e) { if (e.target === dlg) dlg.close(); });
  }

  // Restaurant: highlight today's hours
  var hours = document.getElementById("hours");
  if (hours) {
    var rows = hours.querySelectorAll("tr"), t = (new Date().getDay() + 6) % 7;
    if (rows[t]) rows[t].className = "today";
  }

  // Footer year
  var y = document.getElementById("year"); if (y) y.textContent = new Date().getFullYear();
})();
