/* Links direkte til selskaber uden provisionsaftale er ikke reklamelinks. */
function tmRel(href) {
  return /^https?:\/\/(www\.|shop\.)?(callme|unotel|telenor|3|norlys|altibox|nettalk)\.dk(\/|$|\?)/i.test(String(href || ""))
    ? "noopener" : "sponsored nofollow noopener";
}
/* telemobil.dk, interaktion. Ingen afhængigheder. */
(function () {
  "use strict";
  var roligt = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* ---- Dropdown-menuer ---- */
  var grupper = Array.prototype.slice.call(document.querySelectorAll(".nav-gruppe"));
  grupper.forEach(function (g) {
    var knap = g.querySelector(".nav-knap");
    var menu = g.querySelector(".nav-menu");
    if (!knap || !menu) return;

    knap.addEventListener("click", function (e) {
      e.stopPropagation();
      var aaben = menu.classList.contains("aaben");
      grupper.forEach(function (anden) {
        anden.querySelector(".nav-menu").classList.remove("aaben");
        anden.querySelector(".nav-knap").setAttribute("aria-expanded", "false");
      });
      if (!aaben) {
        menu.classList.add("aaben");
        knap.setAttribute("aria-expanded", "true");
      }
    });

    menu.addEventListener("click", function (e) {
      if (e.target.closest("a")) {
        menu.classList.remove("aaben");
        knap.setAttribute("aria-expanded", "false");
      }
    });
  });

  document.addEventListener("click", function () {
    grupper.forEach(function (g) {
      g.querySelector(".nav-menu").classList.remove("aaben");
      g.querySelector(".nav-knap").setAttribute("aria-expanded", "false");
    });
  });

  document.addEventListener("keydown", function (e) {
    if (e.key !== "Escape") return;
    grupper.forEach(function (g) {
      if (g.querySelector(".nav-menu").classList.contains("aaben")) {
        g.querySelector(".nav-menu").classList.remove("aaben");
        g.querySelector(".nav-knap").setAttribute("aria-expanded", "false");
        g.querySelector(".nav-knap").focus();
      }
    });
  });

  /* ---- Mobilmenu ---- */
  var burger = document.querySelector(".burger");
  var nav = document.querySelector(".nav");
  if (burger && nav) {
    var saetMenu = function (aaben) {
      nav.classList.toggle("aaben", aaben);
      burger.setAttribute("aria-expanded", aaben ? "true" : "false");
      burger.setAttribute("aria-label", aaben ? "Luk menu" : "Åbn menu");
    };
    burger.addEventListener("click", function () {
      saetMenu(!nav.classList.contains("aaben"));
    });
    nav.addEventListener("click", function (e) {
      if (e.target.tagName === "A") saetMenu(false);
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && nav.classList.contains("aaben")) {
        saetMenu(false);
        burger.focus();
      }
    });
  }

  /* ---- Skygge under sticky header ---- */
  var hoved = document.querySelector(".hoved");
  if (hoved) {
    var skygget = false;
    var venter = false;
    var opdaterSkygge = function () {
      venter = false;
      var skalHave = window.scrollY > 8;
      if (skalHave !== skygget) {
        skygget = skalHave;
        hoved.classList.toggle("skygget", skalHave);
      }
    };
    opdaterSkygge();
    window.addEventListener("scroll", function () {
      if (!venter) { venter = true; requestAnimationFrame(opdaterSkygge); }
    }, { passive: true });
  }

  /* ---- Scroll-afsløring ---- */
  var maal = document.querySelectorAll(".afslør");
  if (maal.length) {
    if (roligt || !("IntersectionObserver" in window)) {
      maal.forEach(function (el) { el.classList.add("vist"); });
    } else {
      // threshold skal være 0: elementer højere end skærmen kan aldrig nå en
      // procentdel, og ville så aldrig blive vist. rootMargin styrer timingen.
      var obs = new IntersectionObserver(function (poster) {
        poster.forEach(function (post) {
          if (post.isIntersecting) {
            post.target.classList.add("vist");
            obs.unobserve(post.target);
          }
        });
      }, { threshold: 0, rootMargin: "0px 0px -60px 0px" });
      maal.forEach(function (el) { obs.observe(el); });

      // Sikkerhedsnet: uanset hvad må intet indhold stå usynligt
      setTimeout(function () {
        maal.forEach(function (el) { el.classList.add("vist"); });
      }, 2500);
    }
  }

  /* ---- Tælleeffekt på tal ---- */
  var taellere = document.querySelectorAll("[data-tael]");
  if (taellere.length && !roligt && "IntersectionObserver" in window) {
    var tObs = new IntersectionObserver(function (poster) {
      poster.forEach(function (post) {
        if (!post.isIntersecting) return;
        var el = post.target;
        tObs.unobserve(el);
        var slut = parseFloat(el.getAttribute("data-tael"));
        var suffiks = el.getAttribute("data-suffiks") || "";
        var start = null, varighed = 1100;
        function trin(tid) {
          if (!start) start = tid;
          var p = Math.min((tid - start) / varighed, 1);
          var lettet = 1 - Math.pow(1 - p, 3);
          el.textContent = Math.round(slut * lettet).toLocaleString("da-DK") + suffiks;
          if (p < 1) requestAnimationFrame(trin);
        }
        requestAnimationFrame(trin);
      });
    }, { threshold: 0.5 });
    taellere.forEach(function (el) { tObs.observe(el); });
  }

  /* ---- Abonnementsliste: filtre, sortering, detaljer ---- */
  (function () {
    // Bredbåndslisten har sin egen motor. Kører mobilmodulet også på den,
    // rammer to klikhåndteringer samme knap, og detaljepanelet åbner og lukker
    // i samme klik.
    var krop = document.querySelector(".planliste");
    if (krop && krop.closest("[data-bb-liste]")) return;
    if (!krop) return;

    var planer = Array.prototype.slice.call(krop.querySelectorAll(".plan"));
    // Bredbåndslisten har sin egen filterbar med andre grupper. Uden den her
    // afgrænsning binder mobilfiltret sig til den og fejler på ukendte grupper.
    var bar = document.querySelector(".filterbar");
    var visFlereBoks = document.querySelector(".vis-flere");
    var visFlereKnap = document.querySelector("[data-vis-flere]");
    var resterendeTekst = document.querySelector("[data-resterende]");
    var antalVist = document.querySelector("[data-antal-vist]");
    var tomBesked = document.querySelector("[data-tom]");
    var PORTION = 10;

    var valgt = { data: [], pris: [], binding: [], slug: [], net: [], ekstra: [] };
    var kunTilbud = false;
    var grænse = PORTION;

    function tal(el, navn) { return parseFloat(el.getAttribute("data-" + navn)); }

    /* Hver gruppe er et ELLER internt, og et OG på tværs af grupper:
       det er sådan folk forventer at filtre opfører sig. */
    function iData(p, v) {
      var gb = tal(p, "gb");
      if (v === "lille") return gb > 0 && gb <= 15;
      if (v === "mellem") return gb > 15 && gb <= 50;
      if (v === "stor") return gb > 50 && gb <= 100;
      if (v === "xl") return gb > 100 && gb < 900;
      if (v === "fri") return gb >= 900;
      return true;
    }
    function iPris(p, v) {
      var k = tal(p, "pris");
      if (v === "u50") return k > 0 && k < 50;
      if (v === "50-99") return k >= 50 && k <= 99;
      if (v === "100-149") return k >= 100 && k <= 149;
      if (v === "150-199") return k >= 150 && k <= 199;
      if (v === "o200") return k >= 200;
      return true;
    }
    function iBinding(p, v) {
      var b = tal(p, "binding");
      if (v === "0") return b === 0;
      if (v === "1-6") return b > 0 && b <= 6;
      if (v === "o6") return b > 6;
      return true;
    }

    function passer(p) {
      if (kunTilbud && p.getAttribute("data-tilbud") !== "1") return false;
      if (valgt.data.length && !valgt.data.some(function (v) { return iData(p, v); })) return false;
      if (valgt.pris.length && !valgt.pris.some(function (v) { return iPris(p, v); })) return false;
      if (valgt.binding.length && !valgt.binding.some(function (v) { return iBinding(p, v); })) return false;
      if (valgt.slug.length && valgt.slug.indexOf(p.getAttribute("data-slug")) === -1) return false;
      if (valgt.net.length && valgt.net.indexOf(p.getAttribute("data-net")) === -1) return false;
      if (valgt.ekstra.length) {
        var flag = (p.getAttribute("data-ekstra") || "").split(" ");
        for (var i = 0; i < valgt.ekstra.length; i++) {
          if (flag.indexOf(valgt.ekstra[i]) === -1) return false;
        }
      }
      return true;
    }

    function opdaterKnapper() {
      var noget = kunTilbud;
      Object.keys(valgt).forEach(function (n) {
        var grp = bar && bar.querySelector('.fb-grp[data-gruppe="' + n + '"]');
        if (!grp) return;
        var knap = grp.querySelector(".fb-knap");
        var antal = valgt[n].length;
        if (antal) noget = true;
        var maerke = knap.querySelector(".fb-tal");
        if (antal) {
          knap.setAttribute("data-aktiv", "1");
          if (!maerke) {
            maerke = document.createElement("span");
            maerke.className = "fb-tal";
            knap.insertBefore(maerke, knap.querySelector(".fb-pil"));
          }
          maerke.textContent = antal;
        } else {
          knap.removeAttribute("data-aktiv");
          if (maerke) maerke.remove();
        }
      });
      Array.prototype.forEach.call(document.querySelectorAll("[data-nulstil]"), function (k) {
        if (k.closest(".filterbar")) k.hidden = !noget;
      });
    }

    function opdater() {
      var matchende = 0;
      planer.forEach(function (p) {
        if (!passer(p)) { p.hidden = true; return; }
        matchende++;
        p.hidden = matchende > grænse;
      });
      if (antalVist) antalVist.textContent = matchende;
      if (tomBesked) tomBesked.hidden = matchende !== 0;
      var tilbage = Math.max(0, matchende - grænse);
      if (visFlereBoks) {
        visFlereBoks.hidden = tilbage === 0;
        if (resterendeTekst) {
          resterendeTekst.textContent = tilbage + " abonnement" +
            (tilbage === 1 ? "" : "er") + " tilbage";
        }
      }
      opdaterKnapper();
    }

    function sorter(noegle) {
      if (noegle === "std") noegle = "i";
      var faldende = noegle === "gb" || noegle === "tp" || noegle === "score";
      planer.sort(function (a, b) {
        var va = tal(a, noegle), vb = tal(b, noegle);
        if (isNaN(va)) va = faldende ? -Infinity : Infinity;
        if (isNaN(vb)) vb = faldende ? -Infinity : Infinity;
        // Abonnementer uden data hører nederst ved pris pr. GB
        if (noegle === "prgb") {
          if (va === 0) va = Infinity;
          if (vb === 0) vb = Infinity;
        }
        // Udbydere uden anmeldelsesscore hører nederst, ikke øverst
        if (noegle === "tp") {
          if (va === 0) va = -Infinity;
          if (vb === 0) vb = -Infinity;
        }
        return faldende ? vb - va : va - vb;
      });
      planer.forEach(function (p) { krop.appendChild(p); });
    }

    /* ---- Foldemenuer ---- */
    function lukAlle(undtagen) {
      Array.prototype.forEach.call(document.querySelectorAll(".fb-grp"), function (g) {
        if (g === undtagen) return;
        var k = g.querySelector(".fb-knap"), m = g.querySelector(".fb-menu");
        if (k) k.setAttribute("aria-expanded", "false");
        if (m) m.hidden = true;
      });
    }

    if (bar) {
      Array.prototype.forEach.call(bar.querySelectorAll(".fb-grp[data-gruppe]"), function (grp) {
        var knap = grp.querySelector(".fb-knap");
        var menu = grp.querySelector(".fb-menu");
        knap.addEventListener("click", function (ev) {
          ev.stopPropagation();
          var aaben = knap.getAttribute("aria-expanded") === "true";
          lukAlle(grp);
          knap.setAttribute("aria-expanded", aaben ? "false" : "true");
          menu.hidden = aaben;
        });
        menu.addEventListener("click", function (ev) { ev.stopPropagation(); });
      });

      Array.prototype.forEach.call(bar.querySelectorAll(".fb-menu input[data-f]"), function (inp) {
        inp.addEventListener("change", function () {
          var n = inp.getAttribute("data-f"), v = inp.value;
          if (!valgt[n]) return;
          var i = valgt[n].indexOf(v);
          if (inp.checked && i === -1) valgt[n].push(v);
          if (!inp.checked && i > -1) valgt[n].splice(i, 1);
          grænse = PORTION;
          opdater();
        });
      });

      Array.prototype.forEach.call(bar.querySelectorAll("[data-ryd]"), function (k) {
        k.addEventListener("click", function () {
          var n = k.getAttribute("data-ryd");
          valgt[n] = [];
          Array.prototype.forEach.call(
            bar.querySelectorAll('input[data-f="' + n + '"]'),
            function (i) { i.checked = false; });
          grænse = PORTION;
          opdater();
        });
      });

      var tilbudKnap = bar.querySelector("[data-kun-tilbud]");
      if (tilbudKnap) {
        tilbudKnap.addEventListener("click", function () {
          kunTilbud = !kunTilbud;
          tilbudKnap.setAttribute("aria-pressed", kunTilbud ? "true" : "false");
          grænse = PORTION;
          opdater();
        });
      }

      var sortVaelger = bar.querySelector("[data-sorter]");
      if (sortVaelger) {
        sortVaelger.addEventListener("change", function () {
          sorter(sortVaelger.value);
          grænse = PORTION;
          opdater();
        });
      }

      document.addEventListener("click", function () { lukAlle(null); });
      document.addEventListener("keydown", function (ev) {
        if (ev.key === "Escape") lukAlle(null);
      });
    }

    Array.prototype.forEach.call(document.querySelectorAll("[data-nulstil]"), function (k) {
      k.addEventListener("click", function () {
        Object.keys(valgt).forEach(function (n) { valgt[n] = []; });
        kunTilbud = false;
        if (bar) {
          Array.prototype.forEach.call(bar.querySelectorAll("input[data-f]"),
            function (i) { i.checked = false; });
          var t = bar.querySelector("[data-kun-tilbud]");
          if (t) t.setAttribute("aria-pressed", "false");
        }
        grænse = PORTION;
        opdater();
      });
    });

    if (visFlereKnap) {
      visFlereKnap.addEventListener("click", function () {
        grænse += PORTION;
        opdater();
      });
    }

    /* ---- Se detaljer ---- */
    krop.addEventListener("click", function (ev) {
      var k = ev.target.closest && ev.target.closest(".pk-detaljer");
      if (!k) return;
      var panel = document.getElementById(k.getAttribute("aria-controls"));
      if (!panel) return;
      var aaben = k.getAttribute("aria-expanded") === "true";
      k.setAttribute("aria-expanded", aaben ? "false" : "true");
      k.textContent = aaben ? "Se detaljer" : "Skjul detaljer";
      panel.hidden = aaben;
    });

    // Sider som "uden binding" eller "fri data" åbner med det filter valgt,
    // så filterlinjen viser, hvad man faktisk kigger på.
    if (bar && bar.getAttribute("data-forvalg")) {
      try {
        var fv = JSON.parse(bar.getAttribute("data-forvalg"));
        Object.keys(fv).forEach(function (n) {
          if (!valgt[n]) return;
          fv[n].forEach(function (v) {
            var inp = bar.querySelector('input[data-f="' + n + '"][value="' + v + '"]');
            if (inp) { inp.checked = true; valgt[n].push(v); }
          });
        });
      } catch (e) { /* et ugyldigt forvalg må ikke vælte listen */ }
    }

    // Listen skal altid stå i den rækkefølge, sorteringsfeltet viser
    if (bar) {
      var sv0 = bar.querySelector("[data-sorter]");
      if (sv0) sorter(sv0.value);
    }
    opdater();
  })();

  /* ---- Sporing af udgående affiliate-klik (klar til GA4) ---- */
  document.addEventListener("click", function (e) {
    var a = e.target.closest("a[data-udgaaende]");
    if (!a) return;
    if (typeof window.gtag === "function") {
      window.gtag("event", "klik_udbyder", {
        udbyder: a.getAttribute("data-udgaaende"),
        abonnement: a.getAttribute("data-abonnement") || ""
      });
    }
  });
})();

/* ---- Abonnementsfinder ---- */
(function () {
  "use strict";
  var boks = document.querySelector("[data-quiz]");
  var raa = document.querySelector("[data-quizdata]");
  if (!boks || !raa) return;

  var planer;
  try { planer = JSON.parse(raa.textContent); } catch (e) { return; }

  var trin = Array.prototype.slice.call(boks.querySelectorAll(".quiz-trin"));
  var svarboks = boks.querySelector("[data-svar]");
  var svar = {};

  function visTrin(i) {
    trin.forEach(function (t, n) { t.hidden = n !== i; });
    svarboks.hidden = true;
  }

  function gbBehov() {
    return { lav: 5, mellem: 20, hoej: 60, ekstrem: 999 }[svar.forbrug] || 20;
  }

  function beregn() {
    var maal = gbBehov();
    var kandidater = planer.filter(function (p) {
      if (svar.tale === "fri" && p.tale !== "fri") return false;
      if (svar.stream === "ja" && p.stream === 0) return false;
      if (svar.stream === "nej" && p.stream > 0) return false;
      if (svar.sted === "land" && p.net !== "TDC NET") return false;
      if (maal >= 999) return p.gb >= 900;
      return p.gb >= maal && p.gb < 900;
    });

    // Falder et filter helt ud, løsnes kravet om net frem for at vise ingenting
    if (!kandidater.length) {
      kandidater = planer.filter(function (p) {
        if (svar.tale === "fri" && p.tale !== "fri") return false;
        if (maal >= 999) return p.gb >= 900;
        return p.gb >= maal;
      });
    }
    kandidater.sort(function (a, b) { return a.gns - b.gns; });
    return kandidater.slice(0, 3);
  }

  function visSvar() {
    var top = beregn();
    trin.forEach(function (t) { t.hidden = true; });
    svarboks.hidden = false;

    if (!top.length) {
      svarboks.innerHTML = '<p>Jeg fandt ingen match. <button type="button" class="knap knap-linje knap-lille" data-igen>Prøv igen</button></p>';
    } else {
      var maal = gbBehov();
      var html = '<div class="quiz-tael">Dit match</div><h3>' +
        (maal >= 999 ? "Fri data" : maal + " GB eller mere") +
        (svar.tale === "fri" ? " med fri tale" : "") +
        (svar.sted === "land" ? " på TDC NET" : "") + "</h3>" +
        '<p class="quiz-note">Sorteret efter gennemsnitspris over 12 måneder, ikke intropris.</p><div class="quiz-kort">';
      top.forEach(function (p, i) {
        html += '<a class="quiz-plan' + (i === 0 ? " bedst" : "") + '" href="/udbydere/' + p.slug + '/">' +
          (i === 0 ? '<span class="maerke maerke-puls">Bedste match</span>' : "") +
          '<img src="/assets/img/logoer/' + p.logo + '" alt="" width="' + (p.lw || 50) + '" height="22" loading="lazy">' +
          "<b>" + p.navn + "</b>" +
          "<small>" + (p.gb >= 900 ? "Fri data" : p.gb + " GB") + " · " + p.net + "</small>" +
          '<span class="quiz-pris">' + p.gns + " kr.<em>/md. i snit</em></span></a>";
      });
      html += '</div><button type="button" class="knap knap-linje knap-lille" data-igen>Start forfra</button>';
      svarboks.innerHTML = html;
    }
  }

  boks.addEventListener("click", function (e) {
    var knap = e.target.closest("button");
    if (!knap) return;

    if (knap.hasAttribute("data-igen")) {
      svar = {};
      visTrin(0);
      return;
    }
    if (!knap.hasAttribute("data-vaerdi")) return;

    var t = knap.closest(".quiz-trin");
    svar[t.getAttribute("data-noegle")] = knap.getAttribute("data-vaerdi");
    var i = parseInt(t.getAttribute("data-trin"), 10);
    if (i + 1 < trin.length) visTrin(i + 1); else visSvar();
  });
})();

/* ---- Landekodesøgning ---- */
(function () {
  "use strict";
  var soeg = document.querySelector("[data-landesoeg]");
  var tabel = document.querySelector(".landetabel");
  if (!soeg || !tabel) return;
  var raekker = Array.prototype.slice.call(tabel.querySelectorAll("tbody tr"));
  var tael = document.querySelector("[data-landeantal]");
  var tom = document.querySelector("[data-landetom]");
  var region = "alle";

  function anvend() {
    var q = soeg.value.trim().toLowerCase().replace(/^\+/, "");
    var vist = 0;
    raekker.forEach(function (r) {
      var okRegion = region === "alle" || r.getAttribute("data-region") === region;
      var okSoeg = !q ||
        r.getAttribute("data-land").indexOf(q) > -1 ||
        r.getAttribute("data-kode").indexOf(q) === 0;
      var ok = okRegion && okSoeg;
      r.hidden = !ok;
      if (ok) vist++;
    });
    if (tael) tael.textContent = vist;
    if (tom) tom.hidden = vist > 0;
  }

  soeg.addEventListener("input", anvend);
  document.querySelectorAll("[data-region]").forEach(function (k) {
    if (k.tagName !== "BUTTON") return;
    k.addEventListener("click", function () {
      document.querySelectorAll("button[data-region]").forEach(function (x) {
        x.setAttribute("aria-pressed", "false");
      });
      k.setAttribute("aria-pressed", "true");
      region = k.getAttribute("data-region");
      anvend();
    });
  });
})();

/* ---- Nummeropslag ---- */
(function () {
  "use strict";
  var felt = document.querySelector("[data-nummer]");
  var knap = document.querySelector("[data-slaa-op]");
  var svar = document.querySelector("[data-opslagsvar]");
  if (!felt || !knap || !svar) return;

  var lande = [];
  var kilde = document.querySelector("[data-landedata]");
  if (kilde) {
    try { lande = JSON.parse(kilde.textContent); } catch (e) { lande = []; }
  }
  if (!lande.length) {
    document.querySelectorAll(".landetabel tbody tr").forEach(function (r) {
      lande.push({ navn: r.cells[0].textContent.trim(), kode: r.getAttribute("data-kode"),
                   risiko: r.hasAttribute("data-risiko"), flag: "" });
    });
  }
  if (!lande.length) return;

  function slaaOp() {
    var raa = felt.value.replace(/[^\d+]/g, "");
    svar.hidden = false;

    if (!raa) {
      svar.className = "opslag-svar";
      svar.innerHTML = "<p>Indtast et nummer med landekode, fx +49 30 123456.</p>";
      return;
    }
    if (raa.indexOf("+") !== 0 && raa.indexOf("00") !== 0) {
      svar.className = "opslag-svar neutral";
      svar.innerHTML = "<h3>Ser ud til at være et dansk nummer</h3><p>Nummeret starter ikke " +
        "med + eller 00, så det er sandsynligvis nationalt. Danske numre er otte cifre uden " +
        "landekode. Er du i tvivl, så søg på nummeret, før du ringer tilbage.</p>";
      return;
    }
    var cifre = raa.replace(/^\+/, "").replace(/^00/, "");
    // Længste kode først, så +298 ikke forveksles med +29
    var fund = null;
    lande.slice().sort(function (a, b) { return b.kode.length - a.kode.length; })
      .some(function (l) {
        if (cifre.indexOf(l.kode) === 0) { fund = l; return true; }
        return false;
      });

    if (!fund) {
      svar.className = "opslag-svar advar";
      svar.innerHTML = "<h3>Landekoden er ikke i min oversigt</h3><p>Jeg dækker de mest " +
        "brugte landekoder. Kender du ingen i udlandet, så ring ikke tilbage, det koster " +
        "ikke noget at modtage opkaldet, kun at besvare det.</p>";
      return;
    }
    if (fund.risiko) {
      svar.className = "opslag-svar advar";
      svar.innerHTML = "<h3>" + (fund.flag || "") + " " + fund.navn + ": vær opmærksom</h3>" +
        "<p>Nummeret kommer fra <strong>" + fund.navn + "</strong> (+" + fund.kode + "). " +
        "Denne landekode optræder ofte i wangiri-svindel, hvor telefonen ringer én gang for " +
        "at lokke dig til at ringe tilbage til et dyrt nummer.</p>" +
        "<p><strong>Ring ikke tilbage</strong>, medmindre du forventede opkaldet. Bloker " +
        "nummeret, og overvej at bede din udbyder spærre for udgående udlandsopkald.</p>";
    } else {
      svar.className = "opslag-svar neutral";
      svar.innerHTML = "<h3>" + (fund.flag || "") + " " + fund.navn + "</h3>" +
        "<p>Nummeret kommer fra <strong>" + fund.navn + "</strong> (+" + fund.kode + "). " +
        "Jeg har ikke markeret denne landekode som hyppig i svindelopkald.</p>" +
        "<p>Husk at det er gratis at modtage opkaldet. Ringer du tilbage til et udenlandsk " +
        "nummer, betaler du selv taksten, og nummervisning kan forfalskes.</p>";
    }
  }

  knap.addEventListener("click", slaaOp);
  felt.addEventListener("keydown", function (e) { if (e.key === "Enter") slaaOp(); });
})();

/* ---- Hastighedstest ----
   Måler download med fire parallelle strømme i op til 8 sekunder (eller 200 MB),
   upload med fire strømme via upload-fremskridt, og svartid som medianen af ti
   små forespørgsler. Opvarmningen (første sekund) tæller ikke med, så TCP-
   opstarten ikke trækker gigabit-forbindelser ned. */
(function () {
  "use strict";
  var knap = document.querySelector("[data-speedtest]");
  if (!knap) return;
  var boks = document.querySelector("[data-st-resultat]");
  var fNed = document.querySelector("[data-st-ned]");
  var fOp = document.querySelector("[data-st-op]");
  var fPing = document.querySelector("[data-st-ping]");
  var status = document.querySelector("[data-st-status]");
  var vurdering = document.querySelector("[data-st-vurdering]");
  var FIL = "/assets/hastighedstest-8m.bin";
  var STROEMME = 4, MAKS_SEK = 8, MAKS_BYTES = 120e6, MAKS_OP = 50e6, OPVARM = 1000;
  var let_ = document.querySelector("[data-st-let]");

  function fmt(mbit) {
    if (mbit == null || !isFinite(mbit)) return "–";
    return mbit < 10 ? mbit.toFixed(1).replace(".", ",") : String(Math.round(mbit)).replace(/\B(?=(\d{3})+(?!\d))/g, ".");
  }
  function median(v) { v = v.slice().sort(function (a, b) { return a - b; }); return v[Math.floor(v.length / 2)]; }

  function maalPing() {
    var tider = [], i = 0;
    return new Promise(function (ok) {
      function en() {
        if (i++ >= 10) return ok(tider.length ? median(tider) : null);
        var t0 = performance.now();
        fetch("/favicon.svg?p=" + Math.random(), { cache: "no-store" })
          .then(function (r) { return r.text(); })
          .then(function () { tider.push(performance.now() - t0); en(); })
          .catch(function () { en(); });
      }
      en();
    });
  }

  function maalNed(vis) {
    return new Promise(function (ok) {
      var start = performance.now(), bytes = 0, maaltBytes = 0, maaltStart = null, aktive = 0, stop = false;
      function faerdig() {
        if (stop) return; stop = true;
        var sek = (performance.now() - (maaltStart || start)) / 1000;
        ok(sek > 0 ? (maaltStart ? maaltBytes : bytes) * 8 / sek / 1e6 : null);
      }
      function stroem() {
        if (stop) return;
        aktive++;
        fetch(FIL + "?n=" + Math.random(), { cache: "no-store" }).then(function (r) {
          var laeser = r.body && r.body.getReader ? r.body.getReader() : null;
          if (!laeser) return r.arrayBuffer().then(function (b) { tael(b.byteLength); });
          function laes() {
            return laeser.read().then(function (x) {
              if (x.done || stop) { if (stop) try { laeser.cancel(); } catch (e) {} return; }
              tael(x.value.byteLength); return laes();
            });
          }
          return laes();
        }).catch(function () {}).then(function () {
          aktive--;
          if (!stop && performance.now() - start < MAKS_SEK * 1000 && bytes < MAKS_BYTES) stroem();
          else if (aktive === 0) faerdig();
        });
      }
      function tael(n) {
        bytes += n;
        var t = performance.now() - start;
        if (t > OPVARM) { if (maaltStart === null) maaltStart = performance.now(); else maaltBytes += n; }
        if (maaltStart && vis) vis(maaltBytes * 8 / ((performance.now() - maaltStart) / 1000 || 1) / 1e6);
        if (t > MAKS_SEK * 1000 || bytes > MAKS_BYTES) faerdig();
      }
      for (var i = 0; i < STROEMME; i++) stroem();
      setTimeout(faerdig, (MAKS_SEK + 2) * 1000);
    });
  }

  function maalOp(vis) {
    // Upload måles på hvor mange bytes browseren har sendt (upload-fremskridt),
    // ikke på svaret, så det virker, selvom serveren afviser selve forespørgslen.
    return new Promise(function (ok) {
      var data = new Uint8Array(2e6);
      for (var i = 0; i < data.length; i += 4096) data[i] = (Math.random() * 255) | 0;
      var blob = new Blob([data]);
      var start = performance.now(), sendt = {}, stop = false, aktive = 0;
      function sum() { var s = 0; for (var k in sendt) s += sendt[k]; return s; }
      function faerdig() {
        if (stop) return; stop = true;
        var sek = (performance.now() - start) / 1000, b = sum();
        ok(sek > 0.5 && b > 0 ? b * 8 / sek / 1e6 : null);
      }
      var nr = 0;
      function stroem() {
        if (stop) return;
        var id = nr++, x = new XMLHttpRequest(), basis = sum();
        aktive++;
        x.open("POST", FIL + "?op=" + Math.random(), true);
        x.upload.onprogress = function (e) {
          sendt[id] = e.loaded;
          if (vis) vis(sum() * 8 / ((performance.now() - start) / 1000 || 1) / 1e6);
          if (performance.now() - start > 6000) { try { x.abort(); } catch (er) {} }
        };
        x.onloadend = function () {
          aktive--;
          if (!stop && performance.now() - start < 6000 && sum() < MAKS_OP) stroem();
          else if (aktive === 0) faerdig();
        };
        try { x.send(blob); } catch (e) { aktive--; }
      }
      for (var j = 0; j < STROEMME; j++) stroem();
      setTimeout(faerdig, 8000);
    });
  }

  function beskriv(ned, op, ping) {
    var t = [];
    if (ned == null) return "Testen kunne ikke gennemføres. Tjek din forbindelse og prøv igen.";
    if (ned < 10) t.push("Lav hastighed: nok til beskeder og musik, men video kan hakke.");
    else if (ned < 50) t.push("Nok til HD-video og videomøder for en eller to personer.");
    else if (ned < 300) t.push("God hastighed til en familie med flere samtidige skærme.");
    else t.push("Meget hurtig forbindelse, over det, de fleste husstande har brug for.");
    if (op != null && op < 5) t.push("Uploaden er lav, og det kan mærkes ved videomøder og backup.");
    if (ping != null && ping > 60) t.push("Svartiden er høj, hvilket mærkes i onlinespil.");
    t.push("Mål gerne igen med kabel direkte i routeren, wi-fi er ofte flaskehalsen.");
    return t.join(" ");
  }

  knap.addEventListener("click", function () {
    if (let_ && let_.checked) { MAKS_BYTES = 15e6; MAKS_OP = 5e6; } else { MAKS_BYTES = 120e6; MAKS_OP = 50e6; }
    knap.disabled = true; knap.textContent = "Måler …";
    boks.hidden = false; vurdering.textContent = "";
    fNed.textContent = fOp.textContent = fPing.textContent = "–";
    var res = {};
    status.textContent = "Måler svartid …";
    maalPing().then(function (p) {
      res.ping = p; fPing.textContent = p == null ? "–" : Math.round(p);
      status.textContent = "Måler download …";
      return maalNed(function (v) { fNed.textContent = fmt(v); });
    }).then(function (d) {
      res.ned = d; fNed.textContent = fmt(d);
      status.textContent = "Måler upload …";
      return maalOp(function (v) { fOp.textContent = fmt(v); });
    }).then(function (u) {
      res.op = u; fOp.textContent = fmt(u);
      status.textContent = "Færdig.";
      vurdering.textContent = beskriv(res.ned, res.op, res.ping);
      knap.disabled = false; knap.textContent = "Test igen";
      document.dispatchEvent(new CustomEvent("tm-speedtest", { detail: res }));
      if (typeof window.gtag === "function") window.gtag("event", "speedtest", { ned: Math.round(res.ned || 0) });
    });
  });
})();

/* ---- Cookiesamtykke ---- */
(function () {
  "use strict";
  var NOEGLE = "telemobil-samtykke";
  var GYLDIG_DAGE = 180;

  function laes() {
    try {
      var raa = document.cookie.split("; ").find(function (c) {
        return c.indexOf(NOEGLE + "=") === 0;
      });
      return raa ? JSON.parse(decodeURIComponent(raa.split("=")[1])) : null;
    } catch (e) { return null; }
  }

  function gem(valg) {
    var udloeb = new Date(Date.now() + GYLDIG_DAGE * 864e5).toUTCString();
    document.cookie = NOEGLE + "=" + encodeURIComponent(JSON.stringify(valg)) +
      ";expires=" + udloeb + ";path=/;SameSite=Lax";
    anvend(valg);
  }

  // Statistik aktiveres kun ved samtykke. Uden samtykke sættes intet.
  function anvend(valg) {
    if (valg && valg.statistik && typeof window.gtag === "function") {
      window.gtag("consent", "update", { analytics_storage: "granted" });
    }
    window.telemobilSamtykke = valg;
    document.dispatchEvent(new CustomEvent("samtykke", { detail: valg }));
  }

  function byg() {
    var b = document.createElement("div");
    b.className = "cookiebanner";
    b.setAttribute("role", "dialog");
    b.setAttribute("aria-label", "Samtykke til cookies");
    b.innerHTML =
      '<div class="cb-indhold">' +
        '<div class="cb-tekst">' +
          '<strong>Vi bruger cookies</strong>' +
          '<p>Nødvendige cookies får siden til at fungere. Statistikcookies hjælper os med ' +
          'at se, hvilke sider der bliver brugt, de sættes kun, hvis du siger ja. ' +
          '<a href="/cookiepolitik/">Læs cookiepolitikken</a>.</p>' +
        '</div>' +
        '<div class="cb-knapper">' +
          '<button type="button" class="knap knap-linje" data-cb="noedvendige">Kun nødvendige</button>' +
          '<button type="button" class="knap knap-linje" data-cb="alle">Tillad alle</button>' +
        '</div>' +
      '</div>';
    document.body.appendChild(b);
    requestAnimationFrame(function () { b.classList.add("vist"); });

    b.querySelectorAll("[data-cb]").forEach(function (k) {
      k.addEventListener("click", function () {
        gem({ noedvendige: true, statistik: k.getAttribute("data-cb") === "alle",
              dato: new Date().toISOString() });
        b.classList.remove("vist");
        setTimeout(function () { b.remove(); }, 300);
      });
    });
  }

  var valg = laes();
  if (valg) {
    anvend(valg);
  } else {
    byg();
  }

  // Link i footeren så valget kan ændres bagefter
  document.addEventListener("click", function (e) {
    var a = e.target.closest("[data-cookievalg]");
    if (!a) return;
    e.preventDefault();
    document.cookie = NOEGLE + "=;expires=Thu, 01 Jan 1970 00:00:00 GMT;path=/";
    byg();
  });
})();

/* ---- Regningstjek i heroen ---- */
(function () {
  "use strict";
  var boks = document.querySelector("[data-regningstjek]");
  if (!boks) return;

  var data;
  try {
    data = JSON.parse(boks.querySelector("[data-rt-data]").textContent);
  } catch (e) { return; }

  var felt = boks.querySelector("#rt-belob");
  var knap = boks.querySelector("[data-rt-beregn]");
  var overlay = document.querySelector("[data-rt-overlay]");
  // Flyt overlayet ud af heroen. Ellers fanger heroens stakkontekst det under
  // den faste header, og krydset kan ikke klikkes.
  if (overlay && overlay.parentElement !== document.body) {
    document.body.appendChild(overlay);
  }
  var svar = overlay ? overlay.querySelector("[data-rt-svar]") : null;
  var sidstFokus = null;

  function aabn() {
    sidstFokus = document.activeElement;
    overlay.hidden = false;
    document.body.style.overflow = "hidden";
    requestAnimationFrame(function () {
      overlay.classList.add("vist");
      var f = overlay.querySelector("[data-rt-luk]");
      if (f) f.focus();
    });
  }

  function luk() {
    overlay.classList.remove("vist");
    document.body.style.overflow = "";
    setTimeout(function () { overlay.hidden = true; }, 240);
    if (sidstFokus) sidstFokus.focus();
  }

  function kr(n) { return Math.round(n).toLocaleString("da-DK"); }

  function esc(s) {
    return String(s).replace(/[&<>"]/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c];
    });
  }

  // Ét forslagskort med rigtig pris, besparelse og direkte link
  function kort(f, belob) {
    var spar = belob - f.gns12;
    var sparlinje = spar > 0
      ? '<span class="rf-spar">Spar ' + kr(spar * 12) + ' kr./år</span>'
      : '';
    var intro = f.intro_mdr
      ? '<span class="rf-intro">' + f.intro_mdr + ' mdr. tilbud · derefter ' +
        kr(f.normalpris) + ' kr.</span>'
      : '<span class="rf-intro">Fast pris</span>';

    return '<div class="rf-kort">' +
      '<div class="rf-hoved">' +
        '<img src="' + f.logo + '" alt="' + esc(f.udbyder) + '" width="' + f.logo_w +
          '" height="22" loading="lazy">' +
        '<span class="rf-hvorfor">' + esc(f.hvorfor) + '</span>' +
      '</div>' +
      '<div class="rf-navn">' + esc(f.navn) + '</div>' +
      '<div class="rf-fakta">' + esc(f.data) + ' · ' + esc(f.net) + '</div>' +
      '<div class="rf-pris"><b>' + kr(f.pris) + '</b><span>kr./md.</span>' + sparlinje + '</div>' +
      intro +
      '<div class="rf-knapper">' +
        '<a class="knap knap-primaer rf-cta" href="' + f.link +
          '" rel="' + tmRel(f.link) + '" target="_blank" data-udgaaende="hero">' +
          'Se tilbud →</a>' +
        '<a class="rf-laes" href="' + f.side + '">Læs om ' + esc(f.udbyder) + '</a>' +
      '</div>' +
    '</div>';
  }

  function beregn() {
    var belob = parseInt(felt.value, 10);
    if (!belob || belob < 1) {
      felt.focus();
      felt.classList.add("rt-fejl");
      setTimeout(function () { felt.classList.remove("rt-fejl"); }, 1200);
      return;
    }

    // Kun forslag der faktisk er billigere end det, brugeren betaler
    var relevante = data.forslag.filter(function (f) { return f.gns12 < belob; });
    var bedste = data.forslag.reduce(function (a, b) {
      return b.gns12 < a.gns12 ? b : a;
    });
    var spar = belob - bedste.gns12;
    var overMedian = belob - data.median;

    var html;
    if (spar <= 0) {
      html =
        '<p class="rt-overskrift" id="rt-dialog-titel">Du betaler allerede skarpt</p>' +
        '<p class="rt-brod">Din pris på <strong>' + kr(belob) + ' kr.</strong> ligger på ' +
        'niveau med markedets billigste. Der er ikke meget at hente, men tjek at du får ' +
        'den datamængde, du faktisk bruger.</p>' +
        '<div class="rf-gitter">' + data.forslag.map(function (f) {
          return kort(f, belob);
        }).join("") + '</div>';
    } else {
      html =
        '<p class="rt-overskrift" id="rt-dialog-titel">Du kan spare op til <span class="rt-tal">' +
        kr(spar * 12) + ' kr.</span> om året</p>' +
        '<p class="rt-brod">Du betaler <strong>' + kr(belob) + ' kr./md.</strong>' +
        (overMedian > 0
          ? ', <strong>' + kr(overMedian) + ' kr. mere</strong> end medianen på det ' +
            'danske marked (' + kr(data.median) + ' kr.).'
          : '. Du ligger allerede under medianen, men der er stadig billigere valg.') +
        ' Her er tre, der passer til forskellige behov:</p>' +
        '<div class="rf-gitter">' +
          (relevante.length ? relevante : data.forslag).map(function (f) {
            return kort(f, belob);
          }).join("") +
        '</div>' +
        '<p class="rf-note">Priserne er den pris, du starter på. Tallet i parentes er ' +
        'gennemsnittet over 12 måneder. De fleste knapper er annoncelinks: jeg kan modtage provision.</p>';
    }

    html += '<div class="rf-bund">' +
      '<a class="rf-alle" href="/billigste-mobilabonnement/">Se alle ' + data.antal +
      ' abonnementer →</a>' +
      '<button type="button" class="rt-igen" data-rt-luk>Prøv et andet beløb</button>' +
      '</div>';

    svar.innerHTML = html;
    aabn();
  }

  knap.addEventListener("click", beregn);
  felt.addEventListener("keydown", function (e) {
    if (e.key === "Enter") beregn();
  });

  boks.querySelectorAll("[data-belob]").forEach(function (k) {
    k.addEventListener("click", function () {
      felt.value = k.getAttribute("data-belob");
      beregn();
    });
  });

  // Luk: kryds, knap, klik på baggrund eller Esc
  overlay.addEventListener("click", function (e) {
    if (e.target.closest("[data-rt-luk]") || !e.target.closest(".rt-dialog")) luk();
  });
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape" && !overlay.hidden) luk();
  });
})();

  /* ---- "Se priser" i menuen: lag over siden frem for et sideskift ---- */
  (function () {
    var overlay = document.querySelector("[data-hp-overlay]");
    var knap = document.querySelector("[data-hurtigpris]");
    if (!overlay || !knap) return;
    var dialog = overlay.querySelector(".hp-dialog");
    var raekker = Array.prototype.slice.call(overlay.querySelectorAll(".hp-raekke"));
    var tom = overlay.querySelector("[data-hp-tom]");
    var sidstFokus = null;

    var hentet = false;
    function hentRaekker() {
      var kilde = overlay.getAttribute("data-hp-kilde");
      var liste = overlay.querySelector(".hp-liste");
      if (hentet || !kilde || !liste) return;
      hentet = true;
      fetch(kilde).then(function (r) { return r.json(); }).then(function (d) {
        liste.innerHTML = d.html;
        raekker = Array.prototype.slice.call(overlay.querySelectorAll(".hp-raekke"));
        filtrer();
      }).catch(function () {
        hentet = false;
        window.location.href = "/billigste-mobilabonnement/";
      });
    }

    function aaben(ev) {
      // Ctrl/cmd-klik og midterklik skal stadig kunne åbne siden i ny fane
      if (ev.metaKey || ev.ctrlKey || ev.shiftKey || ev.button > 0) return;
      ev.preventDefault();
      sidstFokus = document.activeElement;
      hentRaekker();
      overlay.hidden = false;
      document.body.style.overflow = "hidden";
      var f = overlay.querySelector(".hp-luk");
      if (f) f.focus();
    }
    function luk() {
      overlay.hidden = true;
      document.body.style.overflow = "";
      if (sidstFokus) sidstFokus.focus();
    }

    knap.addEventListener("click", aaben);
    overlay.addEventListener("click", function (ev) {
      if (ev.target === overlay || ev.target.closest("[data-hp-luk]")) luk();
    });
    document.addEventListener("keydown", function (ev) {
      if (ev.key === "Escape" && !overlay.hidden) luk();
      // Hold tabulator inde i dialogen, så skærmlæsere ikke falder ud bagved
      if (ev.key === "Tab" && !overlay.hidden) {
        var kan = dialog.querySelectorAll("button, a[href], select");
        if (!kan.length) return;
        var f = kan[0], l = kan[kan.length - 1];
        if (ev.shiftKey && document.activeElement === f) { ev.preventDefault(); l.focus(); }
        else if (!ev.shiftKey && document.activeElement === l) { ev.preventDefault(); f.focus(); }
      }
    });

    var valgtGruppe = "alle";
    var vaelger = overlay.querySelector("[data-hp-selskab]");

    function filtrer() {
      var selskab = vaelger ? vaelger.value : "alle";
      var vist = 0;
      raekker.forEach(function (r) {
        var med = (valgtGruppe === "alle" || r.getAttribute("data-gruppe") === valgtGruppe)
               && (selskab === "alle" || r.getAttribute("data-slug") === selskab);
        r.hidden = !med;
        if (med) vist++;
      });
      if (tom) tom.hidden = vist !== 0;
    }

    Array.prototype.forEach.call(overlay.querySelectorAll("[data-hp-filter]"), function (c) {
      c.addEventListener("click", function () {
        valgtGruppe = c.getAttribute("data-hp-filter");
        Array.prototype.forEach.call(overlay.querySelectorAll("[data-hp-filter]"), function (x) {
          x.setAttribute("aria-pressed", x === c ? "true" : "false");
        });
        filtrer();
      });
    });
    if (vaelger) vaelger.addEventListener("change", filtrer);
  })();

  /* ---- Filtrering af bredbånd ----------------------------------------
     Egen motor frem for at presse bredbånd ind i mobilfiltrene: kriterierne
     er andre (hastighed og teknologi frem for datamængde), og en fejl her
     må ikke kunne vælte prislisten på mobilsiderne. */
  (function () {
    var sektion = document.querySelector("[data-bb-liste]");
    if (!sektion) return;
    var bar = sektion.querySelector(".filterbar");
    var krop = sektion.querySelector(".planliste");
    var planer = Array.prototype.slice.call(sektion.querySelectorAll("[data-bb-plan]"));
    var antalVist = sektion.querySelector("[data-bb-antal]");
    var tom = sektion.querySelector("[data-bb-tom]");
    var flereBoks = sektion.querySelector("[data-bb-flere]");
    var restTekst = sektion.querySelector("[data-bb-rest]");
    var graense = 10;
    var kunTilbud = false;
    var valgt = { fart: [], tek: [], pris: [], binding: [], slug: [], ekstra: [] };

    /* Foldemenuerne skal åbnes her, mobilmotoren springer bredbåndslisten over */
    function lukBB(undtagen) {
      if (!bar) return;
      Array.prototype.forEach.call(bar.querySelectorAll(".fb-grp"), function (g) {
        if (g === undtagen) return;
        var k = g.querySelector(".fb-knap"), m = g.querySelector(".fb-menu");
        if (k) k.setAttribute("aria-expanded", "false");
        if (m) m.hidden = true;
      });
    }
    if (bar) {
      Array.prototype.forEach.call(bar.querySelectorAll(".fb-grp[data-gruppe]"), function (grp) {
        var knap = grp.querySelector(".fb-knap"), menu = grp.querySelector(".fb-menu");
        if (!knap || !menu) return;
        knap.addEventListener("click", function (ev) {
          ev.stopPropagation();
          var aaben = knap.getAttribute("aria-expanded") === "true";
          lukBB(grp);
          knap.setAttribute("aria-expanded", aaben ? "false" : "true");
          menu.hidden = aaben;
        });
        menu.addEventListener("click", function (ev) { ev.stopPropagation(); });
      });
      document.addEventListener("click", function () { lukBB(null); });
      document.addEventListener("keydown", function (ev) { if (ev.key === "Escape") lukBB(null); });
    }

    function tal(p, n) { return parseFloat(p.getAttribute("data-" + n)) || 0; }

    function iPris(p, v) {
      var k = tal(p, "pris");
      if (v === "u200") return k < 200;
      if (v === "200-299") return k >= 200 && k < 300;
      if (v === "300-399") return k >= 300 && k < 400;
      if (v === "o400") return k >= 400;
      return true;
    }

    function passer(p) {
      if (window.tmAdrFilter && !window.tmAdrFilter(p)) return false;
      if (kunTilbud && p.getAttribute("data-tilbud") !== "1") return false;
      if (valgt.fart.length && valgt.fart.indexOf(p.getAttribute("data-fart")) === -1) return false;
      if (valgt.tek.length && valgt.tek.indexOf(p.getAttribute("data-tek")) === -1) return false;
      if (valgt.slug.length && valgt.slug.indexOf(p.getAttribute("data-slug")) === -1) return false;
      if (valgt.pris.length && !valgt.pris.some(function (v) { return iPris(p, v); })) return false;
      if (valgt.binding.length &&
          valgt.binding.indexOf(p.getAttribute("data-binding")) === -1) return false;
      if (valgt.ekstra.length) {
        var flag = (p.getAttribute("data-ekstra") || "").split(" ");
        for (var i = 0; i < valgt.ekstra.length; i++) {
          if (flag.indexOf(valgt.ekstra[i]) === -1) return false;
        }
      }
      return true;
    }

    function maerker() {
      var noget = kunTilbud;
      Object.keys(valgt).forEach(function (n) {
        var grp = bar && bar.querySelector('.fb-grp[data-gruppe="' + n + '"]');
        if (!grp) return;
        var knap = grp.querySelector(".fb-knap");
        var antal = valgt[n].length;
        if (antal) noget = true;
        var m = knap.querySelector(".fb-tal");
        if (antal) {
          knap.setAttribute("data-aktiv", "1");
          if (!m) {
            m = document.createElement("span");
            m.className = "fb-tal";
            knap.insertBefore(m, knap.querySelector(".fb-pil"));
          }
          m.textContent = antal;
        } else {
          knap.removeAttribute("data-aktiv");
          if (m) m.remove();
        }
      });
      var nul = sektion.querySelector("[data-bb-nulstil]");
      if (nul) nul.hidden = !noget;
    }

    function opdater() {
      var n = 0;
      planer.forEach(function (p) {
        if (!passer(p)) { p.hidden = true; return; }
        n++;
        p.hidden = n > graense;
      });
      if (antalVist) antalVist.textContent = n;
      if (tom) tom.hidden = n !== 0;
      var rest = Math.max(0, n - graense);
      if (flereBoks) {
        flereBoks.hidden = rest === 0;
        if (restTekst) {
          restTekst.textContent = rest + " abonnement" + (rest === 1 ? "" : "er") + " tilbage";
        }
      }
      maerker();
    }

    document.addEventListener("tm-adresse", function () { graense = 999; opdater(); });

    function sorter(n) {
      var faldende = n === "ned" || n === "op";
      planer.sort(function (a, b) {
        var va = tal(a, n === "normal" ? "normal" : n), vb = tal(b, n === "normal" ? "normal" : n);
        return faldende ? vb - va : va - vb;
      });
      planer.forEach(function (p) { krop.appendChild(p); });
      opdater();
    }

    Array.prototype.forEach.call(sektion.querySelectorAll('input[data-f]'), function (inp) {
      inp.addEventListener("change", function () {
        var g = inp.getAttribute("data-f");
        if (!valgt[g]) return;
        var i = valgt[g].indexOf(inp.value);
        if (inp.checked && i === -1) valgt[g].push(inp.value);
        if (!inp.checked && i > -1) valgt[g].splice(i, 1);
        graense = 10;
        opdater();
      });
    });

    var tilbudKnap = sektion.querySelector("[data-bb-tilbud]");
    if (tilbudKnap) {
      tilbudKnap.addEventListener("click", function () {
        kunTilbud = !kunTilbud;
        tilbudKnap.setAttribute("aria-pressed", kunTilbud ? "true" : "false");
        graense = 10;
        opdater();
      });
    }

    var nulstil = sektion.querySelector("[data-bb-nulstil]");
    if (nulstil) {
      nulstil.addEventListener("click", function () {
        Object.keys(valgt).forEach(function (k) { valgt[k] = []; });
        kunTilbud = false;
        if (tilbudKnap) tilbudKnap.setAttribute("aria-pressed", "false");
        Array.prototype.forEach.call(sektion.querySelectorAll('input[data-f]'), function (i) {
          i.checked = false;
        });
        graense = 12;
        opdater();
      });
    }

    var sortVaelger = sektion.querySelector("[data-bb-sorter]");
    if (sortVaelger) {
      sortVaelger.addEventListener("change", function () { sorter(sortVaelger.value); });
    }

    var visFlere = sektion.querySelector("[data-bb-visflere]");
    if (visFlere) {
      visFlere.addEventListener("click", function () { graense = 999; opdater(); });
    }


    /* ---- Se detaljer på bredbåndskortene ---- */
    if (krop) {
      krop.addEventListener("click", function (ev) {
        var k = ev.target.closest && ev.target.closest(".pk-detaljer");
        if (!k) return;
        var panel = document.getElementById(k.getAttribute("aria-controls"));
        if (!panel) return;
        var aaben = k.getAttribute("aria-expanded") === "true";
        k.setAttribute("aria-expanded", aaben ? "false" : "true");
        k.textContent = aaben ? "Se detaljer" : "Skjul detaljer";
        panel.hidden = aaben;
      });
    }

    if (sortVaelger) sorter(sortVaelger.value);
    opdater();
  })();

/* Forsidens vælger: skift gruppe uden at forlade siden. Uden JS er knapperne
   almindelige links til kategorisiderne. */
(function () {
  var seg = document.querySelector(".seg");
  if (!seg) return;
  seg.addEventListener("click", function (e) {
    var k = e.target.closest("[data-vaelg]");
    if (!k) return;
    e.preventDefault();
    var n = k.getAttribute("data-vaelg");
    seg.querySelectorAll("[data-vaelg]").forEach(function (x) {
      var on = x === k;
      x.classList.toggle("on", on);
      x.setAttribute("aria-selected", on ? "true" : "false");
    });
    document.querySelectorAll(".seg-res").forEach(function (r) {
      r.classList.toggle("on", r.getAttribute("data-gruppe") === n);
    });
    if (typeof window.gtag === "function") {
      window.gtag("event", "vaelger", { gruppe: n });
    }
  });
})();

/* Sammenlign op til tre abonnementer side om side. Alt læses fra kortene, så
   der er ingen ekstra data at holde opdateret. */
(function () {
  var bokse = document.querySelectorAll(".sml-boks");
  if (!bokse.length) return;
  var MAKS = 3;
  var bar = document.createElement("div");
  bar.className = "sml-bar";
  bar.hidden = true;
  bar.innerHTML = '<span class="sml-tal"></span>' +
    '<button type="button" class="sml-ryd">Ryd</button>' +
    '<button type="button" class="knap knap-primaer sml-vis">Sammenlign</button>';
  document.body.appendChild(bar);
  var dlg = document.createElement("dialog");
  dlg.className = "sml-dlg";
  dlg.setAttribute("aria-label", "Sammenligning af valgte abonnementer");
  document.body.appendChild(dlg);

  function valgte() {
    return Array.prototype.filter.call(bokse, function (b) { return b.checked; });
  }
  function opdater() {
    var v = valgte();
    bar.hidden = v.length === 0;
    bar.querySelector(".sml-tal").textContent = v.length === 1
      ? "1 valgt, vælg mindst ét mere" : v.length + " valgt";
    bar.querySelector(".sml-vis").disabled = v.length < 2;
    bokse.forEach(function (b) { b.disabled = !b.checked && v.length >= MAKS; });
  }
  function tekst(el) { return el ? el.textContent.replace(/\s+/g, " ").trim() : ""; }
  function kort(b) {
    var p = b.closest(".plan");
    var stats = {};
    p.querySelectorAll(".pk-stat").forEach(function (s) {
      stats[tekst(s.querySelector("span"))] = tekst(s.querySelector("b"));
    });
    var img = p.querySelector(".pk-ident img");
    var cta = p.querySelector(".pk-cta");
    return {
      logo: img ? img.outerHTML : "", navn: tekst(p.querySelector(".pk-navn")),
      pris: tekst(p.querySelector(".pk-tal b")), under: tekst(p.querySelector(".pk-under")),
      stats: stats, href: cta ? cta.getAttribute("href") : "#", knap: tekst(cta),
      udbyder: cta ? cta.getAttribute("data-udgaaende") : ""
    };
  }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) {
    return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  function vis() {
    var k = valgte().map(kort);
    var noegler = [];
    k.forEach(function (x) { Object.keys(x.stats).forEach(function (n) {
      if (noegler.indexOf(n) < 0) noegler.push(n); }); });
    var r = function (lab, f) {
      return "<tr><th scope=\"row\">" + lab + "</th>" + k.map(function (x) {
        return "<td>" + f(x) + "</td>"; }).join("") + "</tr>";
    };
    dlg.innerHTML = '<div class="sml-hoved"><h2>Sammenlign abonnementer</h2>' +
      '<button type="button" class="sml-luk" aria-label="Luk">Luk</button></div>' +
      '<div class="sml-rul"><table class="sml-tabel"><thead><tr><th></th>' +
      k.map(function (x) { return "<th>" + x.logo + "<b>" + esc(x.navn) + "</b></th>"; }).join("") +
      "</tr></thead><tbody>" +
      r("Startpris pr. md.", function (x) { return "<strong class=\"sml-pris\">" + esc(x.pris) + " kr.</strong>"; }) +
      r("Herefter / snit år 1", function (x) { return esc(x.under); }) +
      noegler.map(function (n) {
        return r(esc(n.charAt(0).toUpperCase() + n.slice(1)), function (x) { return esc(x.stats[n] || "–"); });
      }).join("") +
      r("", function (x) {
        return '<a class="knap knap-primaer" href="' + esc(x.href) + '" rel="' + tmRel(x.href) + '" target="_blank" data-udgaaende="' + esc(x.udbyder) + '">' + esc(x.knap) + "</a>";
      }) +
      "</tbody></table></div>";
    dlg.querySelector(".sml-luk").addEventListener("click", function () { dlg.close(); });
    if (dlg.showModal) dlg.showModal(); else dlg.setAttribute("open", "");
    if (typeof window.gtag === "function") window.gtag("event", "sammenlign", { antal: k.length });
  }
  bokse.forEach(function (b) { b.addEventListener("change", opdater); });
  bar.querySelector(".sml-ryd").addEventListener("click", function () {
    bokse.forEach(function (b) { b.checked = false; }); opdater();
  });
  bar.querySelector(".sml-vis").addEventListener("click", vis);
  dlg.addEventListener("click", function (e) { if (e.target === dlg) dlg.close(); });
})();

/* ---- Prisberegner: totalpris for et tilbud og overbetalingstjek ---- */
(function () {
  var kilde = document.getElementById("pb-data");
  if (!kilde) return;
  var planer;
  try { planer = JSON.parse(kilde.textContent); } catch (e) { return; }
  function kr(v) { return Math.round(v).toLocaleString("da-DK"); }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  function tal(el) { var v = parseFloat(String(el.value).replace(",", ".")); return isFinite(v) && v >= 0 ? v : null; }
  function forslag(a) {
    return '<li><span><strong>' + esc(a.n) + "</strong> " + esc(a.k) + '<small>' + esc(a.t) + " · normalpris " + kr(a.p) +
      " kr./md.</small></span><span class=\"pb-pris\"><strong>" + kr(a.y) + ' kr.</strong><small>første år</small></span>' +
      '<a class="knap knap-primaer" href="' + esc(a.l) + '" rel="' + tmRel(a.l) + '" target="_blank" data-udgaaende="' +
      esc(a.u) + '" data-abonnement="' + esc(a.i) + '">Gå til ' + esc(a.n) + "</a></li>";
  }

  var b1 = document.querySelector("[data-prisberegner]");
  if (b1) {
    var f = {}; b1.querySelectorAll("[data-pb]").forEach(function (el) { f[el.getAttribute("data-pb")] = el; });
    var svar = b1.querySelector("[data-pb-svar]");
    var regn = function () {
      var pris = tal(f.pris);
      if (pris === null || pris === 0) { svar.hidden = true; return; }
      var mdr = Math.min(12, tal(f.mdr) || 0), intro = tal(f.intro), opr = tal(f.opr) || 0, gb = tal(f.gb);
      if (intro === null) mdr = 0;
      var ialt = (intro || 0) * mdr + pris * (12 - mdr) + opr, snit = ialt / 12;
      var pulje = planer.filter(function (a) { return gb === null || gb === 0 || a.g >= gb; });
      var billigere = pulje.filter(function (a) { return a.s < snit; }).sort(function (x, y) { return x.s - y.s; });
      var h = '<div class="pb-tal"><div><b>' + kr(ialt) + ' kr.</b><span>første år i alt</span></div><div><b>' + kr(snit) +
        ' kr.</b><span>pr. md. i snit</span></div><div><b>' + kr(pris * 12) + " kr.</b><span>pr. år fra år to</span></div></div>";
      if (!pulje.length) {
        h += "<p>Jeg har ingen abonnementer med så meget data at sammenligne med.</p>";
      } else if (!billigere.length) {
        h += "<p><strong>Tilbuddet er billigere det første år end alle " + pulje.length + " abonnementer</strong> i min sammenligning" +
          (gb ? " med mindst " + kr(gb) + " GB" : "") + ".</p>";
      } else {
        h += "<p><strong>" + billigere.length + " af " + pulje.length + " abonnementer</strong> i min sammenligning" +
          (gb ? " med mindst " + kr(gb) + " GB" : "") + " er billigere det første år. De tre billigste:</p><ul class=\"pb-liste\">" +
          billigere.slice(0, 3).map(forslag).join("") + "</ul>";
      }
      svar.innerHTML = h; svar.hidden = false;
    };
    b1.addEventListener("input", regn);
  }

  var b2 = document.querySelector("[data-overbetaling]");
  if (b2) {
    var antal = parseInt(b2.getAttribute("data-ob-antal"), 10) || 3;
    var g = {}; b2.querySelectorAll("[data-ob]").forEach(function (el) { g[el.getAttribute("data-ob")] = el; });
    var svar2 = b2.querySelector("[data-ob-svar]");
    var tjek = function () {
      var pris = tal(g.pris);
      if (pris === null || pris === 0) { svar2.hidden = true; return; }
      var gb = parseFloat(g.gb.value), net = g.net ? g.net.value : "";
      var pulje = planer.filter(function (a) { return a.g >= gb && (!net || a.t === net); })
        .sort(function (x, y) { return x.s - y.s; });
      var h;
      if (!pulje.length) {
        h = "<p>Jeg har ingen abonnementer med den datamængde på det net i sammenligningen.</p>";
      } else {
        var bedst = pulje[0], spar = pris * 12 - bedst.y;
        if (spar > 0) {
          h = '<div class="pb-tal"><div class="pb-groen"><b>' + kr(spar) + ' kr.</b><span>kan du spare det første år</span></div><div><b>' +
            kr(pris * 12) + ' kr.</b><span>betaler du på et år i dag</span></div><div><b>' + kr(bedst.y) +
            " kr.</b><span>koster det billigste det første år</span></div></div>" +
            (bedst.p >= pris ? "<p>Bemærk: normalprisen fra år to er " + kr(bedst.p) + " kr./md., altså ikke lavere end din pris i dag.</p>" : "") +
            "<p>" + (antal === 1 ? "Det billigste" : "De billigste") + " med mindst samme datamængde:</p>";
        } else {
          h = "<p><strong>Du betaler ikke for meget.</strong> Ingen af de " + pulje.length +
            " abonnementer med mindst samme datamængde er billigere det første år. De nærmeste:</p>";
        }
        h += '<ul class="pb-liste">' + pulje.slice(0, antal).map(forslag).join("") + "</ul>";
      }
      svar2.innerHTML = h; svar2.hidden = false;
    };
    b2.addEventListener("input", tjek); b2.addEventListener("change", tjek);
  }
})();
