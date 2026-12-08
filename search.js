/* search.js — vyhledávání na rozcestníku (index.html).
   Data jsou v search-index.js, který vyrábí skript build_search_index.py.
   Index se načte až při prvním použití pole, aby nezdržoval otevření stránky. */
(function () {
  "use strict";

  var pole = document.getElementById("hledat");
  var vysledky = document.getElementById("vysledky");
  var hlavni = document.querySelector("main.index");
  if (!pole || !vysledky || !hlavni) return;

  var MAX_STRANEK = 40;       // kolik materiálů ukázat
  var MAX_CASTI = 3;          // kolik míst v jednom materiálu
  var OKNO = 170;             // délka úryvku

  var data = null, nacitani = null, casovac = null;

  /* ---------- pomocné ---------- */
  var norm = function (s) {
    return (s || "").toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "");
  };
  var esc = function (s) {
    return s.replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; });
  };
  var tvar = function (n) {
    return n === 1 ? "1 materiál" : (n >= 2 && n <= 4 ? n + " materiály" : n + " materiálů");
  };
  var naZacatkuSlova = function (text, i) {
    return i === 0 || !/[a-z0-9]/.test(text.charAt(i - 1));
  };

  /* ---------- načtení indexu ---------- */
  var nacti = function () {
    if (data) return Promise.resolve(data);
    if (nacitani) return nacitani;
    nacitani = new Promise(function (ok, chyba) {
      var s = document.createElement("script");
      s.src = "search-index.js";
      s.onload = function () {
        if (!window.SEARCH_INDEX) { chyba(); return; }
        data = window.SEARCH_INDEX.map(function (p) {
          return {
            u: p.u, k: p.k, b: p.b, t: p.t,
            nt: norm(p.t),
            meta: norm([p.k, p.d, p.b].join(" ")),
            casti: p.c.map(function (c) {
              return { h: c[0], a: c[1], x: c[2], s: c[3], nh: norm(c[0]), nx: norm(c[2]) };
            })
          };
        });
        ok(data);
      };
      s.onerror = function () { nacitani = null; chyba(); };
      document.head.appendChild(s);
    });
    return nacitani;
  };

  /* ---------- hledání ---------- */
  var skoreTextu = function (text, slovo, vaha) {
    var i = text.indexOf(slovo);
    if (i < 0) return 0;
    return vaha * (naZacatkuSlova(text, i) ? 2 : 1);
  };

  var hledej = function (dotaz) {
    var slova = norm(dotaz).split(/[\s,.;:!?()"„“]+/).filter(function (w) { return w.length >= 2; });
    if (!slova.length) return null;

    var nalez = [];
    data.forEach(function (p) {
      var skoreStranky = 0, nalezenaSlova = {};
      slova.forEach(function (w) {
        var sk = skoreTextu(p.nt, w, 15) || skoreTextu(p.meta, w, 5);
        if (sk) { skoreStranky += sk; nalezenaSlova[w] = 1; }
      });

      var casti = [];
      p.casti.forEach(function (c) {
        var sk = 0, pocet = 0;
        slova.forEach(function (w) {
          var s1 = skoreTextu(c.nh, w, 4) + skoreTextu(c.nx, w, 1);
          if (s1) { sk += s1; pocet++; nalezenaSlova[w] = 1; }
        });
        if (pocet) casti.push({ c: c, sk: sk + (pocet === slova.length ? 5 : 0), pocet: pocet });
      });

      // všechna slova dotazu musí být někde v materiálu
      if (Object.keys(nalezenaSlova).length < slova.length) return;

      casti.sort(function (a, b) { return b.sk - a.sk; });
      var nej = casti.slice(0, MAX_CASTI);
      var sk = skoreStranky + nej.reduce(function (s, x) { return s + x.sk; }, 0) + Math.min(casti.length, 10) * 0.3;
      nalez.push({ p: p, sk: sk, casti: nej });
    });

    nalez.sort(function (a, b) { return b.sk - a.sk; });
    return { slova: slova, nalez: nalez };
  };

  /* ---------- úryvek se zvýrazněním ---------- */
  var zvyrazni = function (orig, normal, slova) {
    // normal má stejnou délku jako orig (odstraňuje se jen diakritika)
    if (orig.length !== normal.length) return esc(orig);
    var znacky = [];
    slova.forEach(function (w) {
      var i = normal.indexOf(w);
      while (i >= 0) { znacky.push([i, i + w.length]); i = normal.indexOf(w, i + w.length); }
    });
    if (!znacky.length) return esc(orig);
    znacky.sort(function (a, b) { return a[0] - b[0]; });
    var out = "", pos = 0;
    znacky.forEach(function (z) {
      if (z[0] < pos) return;
      out += esc(orig.slice(pos, z[0])) + "<mark>" + esc(orig.slice(z[0], z[1])) + "</mark>";
      pos = z[1];
    });
    return out + esc(orig.slice(pos));
  };

  var uryvek = function (c, slova) {
    var text = c.x, normal = c.nx;
    if (text.length !== normal.length) return esc(text.slice(0, OKNO)) + (text.length > OKNO ? "…" : "");
    var prvni = -1;
    slova.forEach(function (w) {
      var i = normal.indexOf(w);
      if (i >= 0 && (prvni < 0 || i < prvni)) prvni = i;
    });
    var od = 0;
    if (prvni > 60) {
      od = prvni - 60;
      var mezera = text.indexOf(" ", od);
      if (mezera >= 0 && mezera < prvni) od = mezera + 1;
    }
    var po = Math.min(text.length, od + OKNO);
    if (po < text.length) { var m = text.lastIndexOf(" ", po); if (m > prvni) po = m; }
    return (od > 0 ? "…" : "") + zvyrazni(text.slice(od, po), normal.slice(od, po), slova) + (po < text.length ? "…" : "");
  };

  /* ---------- vykreslení ---------- */
  var vykresli = function (vysledek, dotaz) {
    if (!vysledek) { zavri(); return; }
    var n = vysledek.nalez.length;
    var html = '<p class="hits-count">' + (n ? "Nalezeno: " + tvar(n) : "") + "</p>";

    if (!n) {
      html = '<p class="hits-none">Pro „' + esc(dotaz) + '“ jsme nic nenašli. Zkus jiné slovo nebo jen jeho začátek (třeba „šifr“ místo „šifrování“).</p>';
    }

    vysledek.nalez.slice(0, MAX_STRANEK).forEach(function (r) {
      var p = r.p;
      html += '<article class="hit">' +
        '<p class="hit-meta">' + esc(p.b) + "</p>" +
        '<h3 class="hit-title"><a href="' + esc(p.u) + '"><span class="hit-kind">' + esc(p.k) + "</span>" +
        zvyrazni(p.t, norm(p.t), vysledek.slova) + "</a></h3>";
      if (r.casti.length) {
        html += '<ul class="hit-parts">';
        r.casti.forEach(function (x) {
          var c = x.c;
          var odkaz = p.u + (c.a ? "#" + encodeURIComponent(c.a) : "");
          var nadpis = (c.s ? "Snímek " + c.s + (c.h ? " · " : "") : "") + c.h;
          html += '<li><a href="' + esc(odkaz) + '">' +
            (nadpis ? '<span class="hit-sec">' + zvyrazni(nadpis, norm(nadpis), vysledek.slova) + "</span>" : "") +
            '<span class="hit-snip">' + uryvek(c, vysledek.slova) + "</span></a></li>";
        });
        html += "</ul>";
      }
      html += "</article>";
    });
    if (n > MAX_STRANEK) html += '<p class="hits-count">Zobrazeno prvních ' + MAX_STRANEK + ". Zkus dotaz upřesnit.</p>";

    vysledky.innerHTML = html;
    vysledky.hidden = false;
    hlavni.classList.add("searching");
  };

  var zavri = function () {
    vysledky.hidden = true;
    vysledky.innerHTML = "";
    hlavni.classList.remove("searching");
  };

  var ulozDotaz = function (q) {
    try {
      var url = new URL(location.href);
      if (q) url.searchParams.set("q", q); else url.searchParams.delete("q");
      history.replaceState(null, "", url.pathname + url.search + url.hash);
    } catch (e) {}
  };

  var spust = function () {
    var q = pole.value.trim();
    ulozDotaz(q);
    if (!q) { zavri(); return; }
    nacti().then(function () {
      if (pole.value.trim() !== q) return;        // mezitím se psalo dál
      vykresli(hledej(q), q);
    }, function () {
      vysledky.innerHTML = '<p class="hits-none">Vyhledávání teď není k dispozici (chybí soubor search-index.js).</p>';
      vysledky.hidden = false;
      hlavni.classList.add("searching");
    });
  };

  /* ---------- ovládání ---------- */
  pole.addEventListener("input", function () { clearTimeout(casovac); casovac = setTimeout(spust, 120); });
  pole.addEventListener("focus", function () { nacti().catch(function () {}); });
  pole.addEventListener("keydown", function (e) {
    if (e.key === "Escape") { pole.value = ""; spust(); }
    if (e.key === "Enter") {
      var prvni = vysledky.querySelector(".hit-title a");
      if (prvni) location.href = prvni.getAttribute("href");
    }
  });
  document.addEventListener("keydown", function (e) {
    if (e.key !== "/" || e.ctrlKey || e.metaKey || e.altKey) return;
    var t = e.target;
    if (t && (t.isContentEditable || /^(INPUT|TEXTAREA|SELECT)$/.test(t.tagName))) return;
    e.preventDefault();
    pole.focus();
    pole.select();
  });

  // dotaz z adresy (index.html?q=…), např. po návratu tlačítkem Zpět
  try {
    var q = new URL(location.href).searchParams.get("q");
    if (q) { pole.value = q; spust(); }
  } catch (e) {}
})();
