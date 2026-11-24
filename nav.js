/* nav.js — navigace mezi stránkami v rámci jedné sekce (složky).
   Přidá k tlačítku domů druhé tlačítko, které otevře malé menu:
   předchozí stránka / aktuální stránka / další stránka.

   Přidání nové stránky: vlož ji do seznamu PAGES níže (pořadí = pořadí v menu)
   a do <head> stránky dej <script src="../nav.js" defer></script>. */
(function () {
  "use strict";

  var SECTIONS = {"algoritmy": "Algoritmy", "bezpecnost": "Bezpečnost", "hardware": "Hardware", "informace": "Informace", "python": "Python", "seminar": "Seminář", "site": "Sítě"};

  /* [soubor, název, druh] — pořadí = pořadí v menu */
  var PAGES = {
  "algoritmy": [
    [
      "01_stavovy_prostor.html",
      "Stavový prostor",
      "Prezentace"
    ],
    [
      "01_stavovy_prostor_studijni_text.html",
      "Stavový prostor",
      "Studijní text"
    ],
    [
      "01_stavovy_prostor_python.html",
      "Džbány v Pythonu",
      "Ukázka v Pythonu"
    ],
    [
      "02_sudoku.html",
      "Sudoku a backtracking",
      "Prezentace"
    ],
    [
      "02_sudoku_studijni_text.html",
      "Sudoku a backtracking",
      "Studijní text"
    ],
    [
      "02_sudoku_metodicky_list.html",
      "Sudoku a návrat",
      "Metodický list"
    ],
    [
      "02_sudoku_prakticky.html",
      "Sudoku krok za krokem",
      "Praktická ukázka"
    ],
    [
      "03_nejkratsi_cesta.html",
      "Nejkratší cesta",
      "Prezentace"
    ],
    [
      "03_nejkratsi_cesta_studijni_text.html",
      "Nejkratší cesta",
      "Studijní text"
    ],
    [
      "04_tezke_ulohy.html",
      "Když je možností příliš",
      "Prezentace"
    ],
    [
      "04_tezke_ulohy_studijni_text.html",
      "Když je možností příliš",
      "Studijní text"
    ]
  ],
  "bezpecnost": [
    [
      "01_phishing.html",
      "Phishing",
      "Prezentace"
    ],
    [
      "01_phishing_studijni_text.html",
      "Phishing",
      "Studijní text"
    ],
    [
      "02_socialni_site.html",
      "Sociální sítě",
      "Prezentace"
    ],
    [
      "03_uniky_a_utoky.html",
      "Úniky a útoky",
      "Prezentace"
    ],
    [
      "04_hesla_a_ucty.html",
      "Hesla a zabezpečení účtů",
      "Prezentace"
    ],
    [
      "05_hash_funkce.html",
      "Hash funkce",
      "Prezentace"
    ],
    [
      "05_hash_funkce_studijni_text.html",
      "Hash funkce",
      "Studijní text"
    ],
    [
      "06_soukromi_a_sledovani.html",
      "Soukromí a sledování",
      "Prezentace"
    ],
    [
      "06_soukromi_a_sledovani_studijni_text.html",
      "Soukromí a sledování",
      "Studijní text"
    ],
    [
      "07_historie_sifrovani.html",
      "Historie šifrování",
      "Prezentace"
    ],
    [
      "07_rsa.html",
      "RSA",
      "Prezentace"
    ],
    [
      "07_historie_sifrovani_studijni_text.html",
      "Historie šifrování",
      "Studijní text"
    ],
    [
      "07_historie_sifrovani_metodicky_list.html",
      "Historie šifrování",
      "Metodický list"
    ],
    [
      "07_historie_sifrovani_aplikace.html",
      "Substituční šifra – aplikace",
      "Aplikace"
    ]
  ],
  "hardware": [
    [
      "01_historie.html",
      "Od sálu do kapsy",
      "Prezentace"
    ],
    [
      "02_osobnosti.html",
      "Lidé za stroji",
      "Prezentace"
    ],
    [
      "03_architektura.html",
      "Architektura počítače",
      "Prezentace"
    ],
    [
      "04_hardware_cpu_a_pameti.html",
      "Procesor a paměti",
      "Prezentace"
    ],
    [
      "04_hardware_cpu_a_pameti_studijni_text.html",
      "Procesor a paměti",
      "Studijní text"
    ],
    [
      "04_takt_studijni_text.html",
      "Takt procesoru",
      "Studijní text"
    ],
    [
      "05_hardware_deska_a_sbernice.html",
      "Základní deska a sběrnice",
      "Prezentace"
    ],
    [
      "05_hardware_deska_a_sbernice_studijni_text.html",
      "Základní deska a sběrnice",
      "Studijní text"
    ],
    [
      "06_hardware_graficka_karta.html",
      "Grafická karta",
      "Prezentace"
    ],
    [
      "06_hardware_graficka_karta_studijni_text.html",
      "Grafická karta",
      "Studijní text"
    ]
  ],
  "informace": [
    [
      "03_bit_byte.html",
      "Bit po bitu",
      "Prezentace"
    ],
    [
      "03_bit_byte_studijni_text.html",
      "Bit po bitu",
      "Studijní text"
    ],
    [
      "04_Znak_po_znaku.html",
      "Znak po znaku",
      "Prezentace"
    ],
    [
      "04_znak_po_znaku_studijni_text.html",
      "Znak po znaku",
      "Studijní text"
    ],
    [
      "05_pixel_po_pixelu.html",
      "Pixel po pixelu",
      "Prezentace"
    ],
    [
      "05_pixel_po_pixelu_studijni_text.html",
      "Pixel po pixelu",
      "Studijní text"
    ],
    [
      "06_priklad_jablko.html",
      "Jablko ve vektoru",
      "Materiál"
    ],
    [
      "07_barva_po_barve.html",
      "Barva po barvě",
      "Prezentace"
    ],
    [
      "07_barva_po_barve_studijni_text.html",
      "Barva po barvě",
      "Studijní text"
    ],
    [
      "08_komprese.html",
      "Ztrátová a bezztrátová komprese",
      "Prezentace"
    ],
    [
      "08_komprese_studijni_text.html",
      "Komprese",
      "Studijní text"
    ],
    [
      "09_snimek_po_snimku.html",
      "Snímek po snímku",
      "Prezentace"
    ],
    [
      "09_snimek_po_snimku_studijni_text.html",
      "Snímek po snímku",
      "Studijní text"
    ],
    [
      "10_vzorek_po_vzorku.html",
      "Vzorek po vzorku",
      "Prezentace"
    ],
    [
      "10_vzorek_po_vzorku_studijni_text.html",
      "Digitální zvuk",
      "Studijní text"
    ],
    [
      "10_vzorek_po_vzorku_metodicky_list.html",
      "Digitální zvuk",
      "Metodický list"
    ]
  ],
  "python": [
    [
      "01_python_prvni_kroky.html",
      "Python: první kroky",
      "Lekce"
    ],
    [
      "02_promenne.html",
      "Python: proměnné a typy",
      "Lekce"
    ],
    [
      "02_vetveni.html",
      "Python: větvení a cykly",
      "Lekce"
    ],
    [
      "03_funkce.html",
      "Python: funkce",
      "Lekce"
    ],
    [
      "04_vetveni.html",
      "Python: větvení a cykly",
      "Lekce"
    ],
    [
      "05_seznamy.html",
      "Python: seznamy",
      "Lekce"
    ]
  ],
  "seminar": [
    [
      "01_python.html",
      "Programování v Pythonu",
      "Prezentace"
    ],
    [
      "01_python_studijni_text.html",
      "Programování v Pythonu",
      "Studijní text"
    ],
    [
      "01_python_metodicky_list.html",
      "Programování v Pythonu",
      "Metodický list"
    ],
    [
      "02_oop_datove_struktury.html",
      "Objektově orientované programování a datové struktury",
      "Prezentace"
    ],
    [
      "02_oop_datove_struktury_studijni_text.html",
      "Objektově orientované programování a datové struktury",
      "Studijní text"
    ],
    [
      "02_oop_datove_struktury_metodicky_list.html",
      "Objektově orientované programování a datové struktury",
      "Metodický list"
    ],
    [
      "03_HTML_a_CSS.html",
      "HTML a CSS",
      "Prezentace"
    ],
    [
      "03_HTML_a_CSS_studijni_text.html",
      "HTML a CSS",
      "Studijní text"
    ],
    [
      "03_cviceni.html",
      "Cvičení HTML a CSS",
      "Cvičení"
    ],
    [
      "03_ukol.html",
      "Zadání: Moje první webová stránka",
      "Zadání"
    ],
    [
      "04_algoritmizace.html",
      "Algoritmizace",
      "Prezentace"
    ],
    [
      "04_algoritmizace_studijni_text.html",
      "Algoritmizace",
      "Studijní text"
    ],
    [
      "04_algoritmizace_metodicky_list.html",
      "Algoritmizace",
      "Metodický list"
    ],
    [
      "05_operacni_systemy_prezentace.html",
      "Operační systémy",
      "Prezentace"
    ],
    [
      "05_operacni_systemy.html",
      "Operační systémy",
      "Studijní text"
    ],
    [
      "05_operacni_systemy_metodicky_list.html",
      "Operační systémy",
      "Metodický list"
    ],
    [
      "06_hardware_pc.html",
      "Hardware: komponenty PC",
      "Prezentace"
    ],
    [
      "06_hardware_pc_studijni_text.html",
      "Hardware: komponenty PC",
      "Studijní text"
    ],
    [
      "06_hardware_pc_metodicky_list.html",
      "Hardware: komponenty PC",
      "Metodický list"
    ],
    [
      "07_periferie_pc.html",
      "Periferie PC",
      "Prezentace"
    ],
    [
      "07_periferie_pc_studijni_text.html",
      "Periferie PC",
      "Studijní text"
    ],
    [
      "07_periferie_pc_metodicky_list.html",
      "Periferie PC",
      "Metodický list"
    ],
    [
      "08_iot.html",
      "Internet of Things",
      "Prezentace"
    ],
    [
      "08_iot_studijni_text.html",
      "Internet of Things",
      "Studijní text"
    ],
    [
      "08_iot_metodicky_list.html",
      "Internet of Things",
      "Metodický list"
    ],
    [
      "09_pocitacova_grafika.html",
      "Počítačová grafika",
      "Prezentace"
    ],
    [
      "09_pocitacova_grafika_studijni_text.html",
      "Počítačová grafika",
      "Studijní text"
    ],
    [
      "09_pocitacova_grafika_cviceni.html",
      "Počítačová grafika",
      "Cvičení"
    ],
    [
      "09_pocitacova_grafika_metodicky_list.html",
      "Počítačová grafika",
      "Metodický list"
    ],
    [
      "10_pocitacove_site.html",
      "Počítačové sítě",
      "Prezentace"
    ],
    [
      "10_pocitacove_site_studijni_text.html",
      "Počítačové sítě",
      "Studijní text"
    ],
    [
      "10_pocitacove_site_metodicky_list.html",
      "Počítačové sítě",
      "Metodický list"
    ],
    [
      "11_databaze.html",
      "Databáze a SQL",
      "Prezentace"
    ],
    [
      "11_databaze_studijni_text.html",
      "Databáze a základy SQL",
      "Studijní text"
    ],
    [
      "11_databaze_metodicky_list.html",
      "Databáze a základy SQL",
      "Metodický list"
    ],
    [
      "11_databaze_prakticky.html",
      "Školní databáze v SQLite",
      "Praktická ukázka"
    ],
    [
      "12_umela_inteligence_1.html",
      "Umělá inteligence 1: jak funguje",
      "Prezentace"
    ],
    [
      "12_umela_inteligence_1_studijni_text.html",
      "Umělá inteligence 1: jak funguje",
      "Studijní text"
    ],
    [
      "12_umela_inteligence_1_metodicky_list.html",
      "Umělá inteligence 1: jak funguje",
      "Metodický list"
    ],
    [
      "13_bezpecnost_uzivatel.html",
      "Bezpečnost v IT 1: uživatel",
      "Prezentace"
    ],
    [
      "13_bezpecnost_uzivatel_studijni_text.html",
      "Bezpečnost v IT 1: uživatel",
      "Studijní text"
    ],
    [
      "13_bezpecnost_uzivatel_metodicky_list.html",
      "Bezpečnost v IT 1: uživatel",
      "Metodický list"
    ],
    [
      "14_historie_pocitacu.html",
      "Historie počítačů",
      "Prezentace"
    ],
    [
      "14_historie_pocitacu_studijni_text.html",
      "Historie počítačů",
      "Studijní text"
    ],
    [
      "14_historie_pocitacu_metodicky_list.html",
      "Historie počítačů",
      "Metodický list"
    ],
    [
      "15_historie_webu.html",
      "Historie a funkce webu",
      "Prezentace"
    ],
    [
      "15_historie_webu_studijni_text.html",
      "Historie a funkce webu",
      "Studijní text"
    ],
    [
      "15_historie_webu_metodicky_list.html",
      "Historie a funkce webu",
      "Metodický list"
    ],
    [
      "16_internet_a_socialni_site.html",
      "Internet a sociální sítě",
      "Prezentace"
    ],
    [
      "16_internet_a_socialni_site_studijni_text.html",
      "Internet a sociální sítě",
      "Studijní text"
    ],
    [
      "16_internet_a_socialni_site_metodicky_list.html",
      "Internet a sociální sítě",
      "Metodický list"
    ],
    [
      "17_umela_inteligence_2.html",
      "Umělá inteligence 2: využití",
      "Prezentace"
    ],
    [
      "17_umela_inteligence_2_studijni_text.html",
      "Umělá inteligence 2: využití",
      "Studijní text"
    ],
    [
      "17_umela_inteligence_2_metodicky_list.html",
      "Umělá inteligence 2: využití",
      "Metodický list"
    ],
    [
      "18_bezpecnost_utocnik.html",
      "Bezpečnost v IT 2: útočník",
      "Prezentace"
    ],
    [
      "18_bezpecnost_utocnik_studijni_text.html",
      "Bezpečnost v IT 2: útočník",
      "Studijní text"
    ],
    [
      "18_bezpecnost_utocnik_metodicky_list.html",
      "Bezpečnost v IT 2: útočník",
      "Metodický list"
    ],
    [
      "19_moderni_trendy.html",
      "Moderní trendy v IT",
      "Prezentace"
    ],
    [
      "19_moderni_trendy_studijni_text.html",
      "Moderní trendy v IT",
      "Studijní text"
    ],
    [
      "19_moderni_trendy_metodicky_list.html",
      "Moderní trendy v IT",
      "Metodický list"
    ],
    [
      "20_hygiena_v_it.html",
      "Tělesná a mentální hygiena v IT",
      "Prezentace"
    ],
    [
      "20_hygiena_v_it_studijni_text.html",
      "Tělesná a mentální hygiena v IT",
      "Studijní text"
    ],
    [
      "20_hygiena_v_it_metodicky_list.html",
      "Tělesná a mentální hygiena v IT",
      "Metodický list"
    ],
    [
      "best_practices.html",
      "Best practices",
      "Prezentace"
    ],
    [
      "shell_a_git.html",
      "Příkazová řádka a git",
      "Studijní text"
    ]
  ],
  "site": [
    [
      "01_internet.html",
      "Jak funguje internet",
      "Prezentace"
    ],
    [
      "01_internet_studijni_text.html",
      "Internet a počítačové sítě",
      "Studijní text"
    ]
  ]
};

  var parts = decodeURIComponent(location.pathname).split("/").filter(Boolean);
  var file = parts[parts.length - 1];
  var folder = parts[parts.length - 2];
  var list = PAGES[folder];
  if (!list) return;
  var idx = -1;
  for (var i = 0; i < list.length; i++) if (list[i][0] === file) { idx = i; break; }
  if (idx < 0) return;

  var anchors = document.querySelectorAll(".home-fab, .home-btn, .home-link");
  if (!anchors.length) return;

  var ICON_DOWN = '<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path d="m6 9 6 6 6-6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>';
  var ICON_UP = '<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path d="m6 15 6-6 6 6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>';

  /* ke každému tlačítku domů (plovoucí / v liště) přibude vlastní tlačítko menu */
  var buttons = [];
  Array.prototype.forEach.call(anchors, function (anchor) {
    var isFab = anchor.classList.contains("home-fab");
    var b = document.createElement("button");
    b.type = "button";
    b.className = isFab ? "pages-fab" : (anchor.classList.contains("home-link") ? "pages-link" : "nav-btn pages-btn");
    b.setAttribute("aria-label", "Stránky v sekci");
    b.setAttribute("title", "Stránky v sekci");
    b.setAttribute("aria-haspopup", "true");
    b.setAttribute("aria-expanded", "false");
    b.setAttribute("aria-controls", "pagesPop");
    b.innerHTML = isFab ? ICON_DOWN : ICON_UP;
    anchor.insertAdjacentElement("afterend", b);
    buttons.push({ el: b, bar: !isFab });
  });
  var active = buttons[0];

  var pop = document.createElement("nav");
  pop.className = "pages-pop";
  pop.id = "pagesPop";
  pop.hidden = true;
  pop.setAttribute("aria-label", "Stránky v sekci " + (SECTIONS[folder] || ""));

  function row(i, rel) {
    var p = list[i];
    var inner = '<span class="pp-rel">' + rel + '</span><span class="pp-title"></span><span class="pp-kind"></span>';
    var el;
    if (rel === "Teď") {
      el = document.createElement("div");
      el.className = "pp-row pp-cur";
      el.setAttribute("aria-current", "page");
    } else {
      el = document.createElement("a");
      el.className = "pp-row";
      el.href = encodeURI(p[0]);
    }
    el.innerHTML = inner;
    el.querySelector(".pp-title").textContent = p[1];
    el.querySelector(".pp-kind").textContent = p[2];
    return el;
  }
  function empty(rel, msg) {
    var el = document.createElement("div");
    el.className = "pp-row pp-empty";
    el.innerHTML = '<span class="pp-rel">' + rel + '</span><span class="pp-title"></span>';
    el.querySelector(".pp-title").textContent = msg;
    return el;
  }

  var head = document.createElement("div");
  head.className = "pp-head";
  head.textContent = (SECTIONS[folder] || folder) + " · " + (idx + 1) + " / " + list.length;
  pop.appendChild(head);
  pop.appendChild(idx > 0 ? row(idx - 1, "← Předchozí") : empty("← Předchozí", "začátek sekce"));
  pop.appendChild(row(idx, "Teď"));
  pop.appendChild(idx < list.length - 1 ? row(idx + 1, "Další →") : empty("Další →", "konec sekce"));
  document.body.appendChild(pop);

  function place() {
    var r = active.el.getBoundingClientRect();
    var w = Math.min(pop.offsetWidth || 340, window.innerWidth - 16);
    pop.style.maxWidth = (window.innerWidth - 16) + "px";
    if (active.bar) {
      var left = Math.max(8, Math.min(r.left, window.innerWidth - w - 8));
      pop.style.left = left + "px";
      pop.style.right = "auto";
      pop.style.top = "auto";
      pop.style.bottom = (window.innerHeight - r.top + 8) + "px";
    } else {
      pop.style.left = "auto";
      pop.style.right = Math.max(8, window.innerWidth - r.right) + "px";
      pop.style.bottom = "auto";
      pop.style.top = (r.bottom + 8) + "px";
    }
  }
  function setExpanded(v) {
    buttons.forEach(function (b) { b.el.setAttribute("aria-expanded", v ? "true" : "false"); });
  }
  function open(b) {
    active = b;
    pop.hidden = false;
    setExpanded(true);
    place();
    var first = pop.querySelector("a.pp-row");
    if (first) first.focus({ preventScroll: true });
  }
  function close(refocus) {
    pop.hidden = true;
    setExpanded(false);
    if (refocus) active.el.focus({ preventScroll: true });
  }
  function isBtn(t) { return buttons.some(function (b) { return b.el === t || b.el.contains(t); }); }
  buttons.forEach(function (b) {
    b.el.addEventListener("click", function (e) {
      e.stopPropagation();
      if (pop.hidden) open(b); else close(false);
    });
  });
  document.addEventListener("click", function (e) {
    if (!pop.hidden && !pop.contains(e.target) && !isBtn(e.target)) close(false);
  });
  document.addEventListener("keydown", function (e) {
    if (!pop.hidden && e.key === "Escape") { e.stopPropagation(); close(true); }
  }, true);
  /* šipky uvnitř menu nesmí přepínat slajdy prezentace */
  pop.addEventListener("keydown", function (e) { e.stopPropagation(); });
  window.addEventListener("resize", function () { if (!pop.hidden) { if (!active.el.offsetParent && active.el.getBoundingClientRect().width === 0) close(false); else place(); } });
})();
