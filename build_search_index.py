"""Vytvoří search-index.js pro vyhledávání na rozcestníku (index.html).

Spuštění (z kořene repozitáře):
    python build_search_index.py

Co dělá:
  * projde odkazy v index.html: indexují se jen stránky, na které rozcestník odkazuje
    (metodické listy tam nejsou, a navíc se pro jistotu vyřazují i podle názvu),
  * z každé stránky vytáhne text rozdělený podle nadpisů / slajdů,
  * výsledek uloží do search-index.js (funguje i při otevření z disku, bez serveru).

Po přidání nebo úpravě materiálů skript spusť znovu a search-index.js commitni.
Potřebuje jen standardní Python 3, žádné knihovny navíc.
"""

import json
import os
import re
from html.parser import HTMLParser

ROOT = os.path.dirname(os.path.abspath(__file__))
INDEX = os.path.join(ROOT, "index.html")
OUT = os.path.join(ROOT, "search-index.js")

VYRADIT = re.compile(r"metodick", re.I)        # metodické listy nikdy do indexu
SKIP_TAGS = {"script", "style", "svg", "noscript", "template", "canvas", "nav", "button", "select"}
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta",
        "source", "track", "wbr", "param"}
HEADINGS = {"h1", "h2", "h3"}
BLOCK = {"p", "li", "div", "section", "article", "tr", "td", "th", "pre", "blockquote",
         "dt", "dd", "figcaption", "summary", "details", "table", "ul", "ol", "br",
         "h1", "h2", "h3", "h4", "h5", "h6", "header", "footer", "main", "aside"}
MAX_CHUNK = 4000                                # ochrana proti obřím blokům


def cisty(t):
    return re.sub(r"\s+", " ", t).strip()


# ---------------------------------------------------------------- rozcestník
class Rozcestnik(HTMLParser):
    """Z index.html vytáhne: blok (h2), téma (h3.tt), popis (.ds), id tématu, odkazy (a.act)."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.blok = ""
        self.tema = None
        self.odkazy = []          # [url, druh, blok, téma, popis, id tématu]
        self._sber = None         # co právě sbíráme: "blok" | "tt" | "ds" | "act"
        self._buf = []
        self._href = None
        self._skip = 0

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        cls = (a.get("class") or "").split()
        if tag in ("svg",):
            self._skip += 1
        if tag == "details" and "block" in cls:
            self.blok = ""
        if tag == "h2" and self.tema is None and not self.blok:
            self._start("blok")
        if tag == "li" and "topic" in cls:
            self.tema = {"id": a.get("id", ""), "tt": "", "ds": ""}
        if tag == "h3" and "tt" in cls:
            self._start("tt")
        if tag == "p" and "ds" in cls:
            self._start("ds")
        if tag == "a" and "act" in cls:
            self._href = a.get("href", "")
            self._start("act")

    def handle_endtag(self, tag):
        if tag == "svg" and self._skip:
            self._skip -= 1
        if self._sber == "blok" and tag == "h2":
            self.blok = self._stop()
        elif self._sber == "tt" and tag == "h3":
            self.tema["tt"] = self._stop()
        elif self._sber == "ds" and tag == "p":
            self.tema["ds"] = self._stop()
        elif self._sber == "act" and tag == "a":
            druh = self._stop()
            if self.tema is not None:
                self.odkazy.append([self._href, druh, self.blok, self.tema["tt"],
                                    self.tema["ds"], self.tema["id"]])
        if tag == "li" and self.tema is not None and self._sber is None:
            self.tema = None
        if tag == "details":
            self.blok = ""

    def handle_data(self, data):
        if self._sber and not self._skip:
            self._buf.append(data)

    def _start(self, co):
        self._sber, self._buf = co, []

    def _stop(self):
        t = cisty("".join(self._buf))
        self._sber, self._buf = None, []
        return t


# ---------------------------------------------------------------- stránka
class Stranka(HTMLParser):
    """Rozdělí stránku na kousky podle nadpisů h1–h3 a slajdů. U kousku si pamatuje kotvu (id)."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.title = ""
        self.kusy = []            # [nadpis, kotva, text, je_slajd]
        self.stack = []           # [(tag, id, je_slajd)]
        self.skip = 0
        self.n_slajdu = 0
        self._v_title = False
        self._v_nadpisu = None
        self._nadpis = []
        self._cur = {"h": "", "a": "", "t": [], "s": False}

    # -- pomocné
    def _kotva(self):
        for tag, ident, _ in reversed(self.stack):
            if ident and tag in ("section", "article", "div", "details"):
                return ident
        return ""

    def _ve_slajdu(self):
        for _, _, s in reversed(self.stack):
            if s:
                return s
        return 0

    def _uzavri(self):
        c = self._cur
        text = cisty("".join(c["t"]))
        if text or c["h"]:
            self.kusy.append([c["h"], c["a"], text[:MAX_CHUNK], c["s"]])
        self._cur = {"h": "", "a": self._kotva(), "t": [], "s": self._ve_slajdu()}

    # -- parser
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "title":
            self._v_title = True
        if tag in SKIP_TAGS:
            self.skip += 1
            if tag in VOID:
                self.skip -= 1
            else:
                self.stack.append((tag, "", False))
            return
        if tag in VOID:
            if tag == "br" and not self.skip:
                self._cur["t"].append(" ")
            return
        cls = (a.get("class") or "").split()
        slajd = tag == "section" and "slide" in cls
        if slajd:
            self.n_slajdu += 1
            slajd = self.n_slajdu                          # číslo snímku od 1
        self.stack.append((tag, a.get("id", ""), slajd))
        if self.skip:
            return
        if slajd:
            self._uzavri()
        if tag in HEADINGS:
            self._uzavri()
            if a.get("id"):
                self._cur["a"] = a["id"]
            self._v_nadpisu = tag
            self._nadpis = []
        elif tag in BLOCK:
            self._cur["t"].append(" ")

    def handle_endtag(self, tag):
        if tag == "title":
            self._v_title = False
        if tag in VOID:
            return
        # najdi odpovídající otevřený tag (tolerance k neuzavřeným tagům)
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][0] == tag:
                for t, _, _ in self.stack[i:]:
                    if t in SKIP_TAGS:
                        self.skip -= 1
                del self.stack[i:]
                break
        if self.skip:
            return
        if self._v_nadpisu == tag:
            self._cur["h"] = cisty("".join(self._nadpis))
            self._v_nadpisu = None
        elif tag in BLOCK:
            self._cur["t"].append(" ")

    def handle_data(self, data):
        if self._v_title:
            self.title += data
            return
        if self.skip:
            return
        if self._v_nadpisu:
            self._nadpis.append(data)
        else:
            self._cur["t"].append(data)

    def close(self):
        super().close()
        self._uzavri()


def zpracuj_stranku(cesta):
    p = Stranka()
    with open(cesta, encoding="utf-8", errors="replace") as f:
        p.feed(f.read())
    p.close()
    kusy, prenos = [], ""
    for h, a, t, s in p.kusy:
        if h.lower() in ("obsah", "osnova") or t.lower() in ("obsah", "osnova"):
            continue                                   # obsah stránky nemá smysl hledat
        if not h and len(t) < 60:                      # nadtitulek slajdu apod. -> přilep k dalšímu
            prenos = cisty(prenos + " " + t)
            continue
        if prenos:
            t, prenos = cisty(prenos + " " + t), ""
        kusy.append([h, "" if s else a, t, s or 0])
    return cisty(p.title), kusy


def main():
    r = Rozcestnik()
    with open(INDEX, encoding="utf-8") as f:
        r.feed(f.read())

    stranky, videno = [], set()
    for url, druh, blok, tema, popis, tid in r.odkazy:
        if not url.endswith(".html") or url.startswith(("http:", "https:", "#")):
            continue
        if VYRADIT.search(url) or url in videno:
            continue
        videno.add(url)
        cesta = os.path.join(ROOT, *url.split("/"))
        if not os.path.exists(cesta):
            print("  ! chybí:", url)
            continue
        title, kusy = zpracuj_stranku(cesta)
        stranky.append({"u": url, "k": druh, "b": blok, "t": tema, "d": popis,
                        "i": tid, "c": kusy})

    data = json.dumps(stranky, ensure_ascii=False, separators=(",", ":"))
    with open(OUT, "w", encoding="utf-8", newline="\n") as f:
        f.write("/* Vygenerováno skriptem build_search_index.py — needitovat ručně. */\n")
        f.write("window.SEARCH_INDEX = " + data + ";\n")
    print(f"Hotovo: {len(stranky)} stránek, {sum(len(s['c']) for s in stranky)} částí, "
          f"{os.path.getsize(OUT) // 1024} kB -> search-index.js")


if __name__ == "__main__":
    main()
