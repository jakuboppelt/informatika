r"""Školní diář: vlastní MCP server s vymyšlenými daty.

Server nabízí nástroje (tools), přes které si AI agent zjistí rozvrh,
domácí úkoly, testy v kalendáři a známky. Data jsou v souboru data.json.

Instalace (Windows, ve složce se server.py):
    python -m venv .venv
    .venv\Scripts\python -m pip install -r requirements.txt
Vyzkoušení:
    .venv\Scripts\mcp dev server.py      (otevře MCP Inspector v prohlížeči)

Pozor: server mluví s agentem přes standardní vstup a výstup (stdio).
Nepoužívej proto print(), rozbil by komunikaci. Ladicí výpisy posílej
do sys.stderr.
"""

import json
from datetime import date, timedelta
from pathlib import Path

from mcp.server import MCPServer

DATA = Path(__file__).parent / "data.json"
DNY = ["pondělí", "úterý", "středa", "čtvrtek", "pátek", "sobota", "neděle"]

mcp = MCPServer(
    "Školní diář",
    instructions="Školní diář jedné studentky: rozvrh, domácí úkoly, testy a známky.",
)


def nacti():
    """Načte data ze souboru data.json."""
    return json.loads(DATA.read_text(encoding="utf-8"))


def uloz(data):
    """Uloží data zpět do souboru data.json."""
    DATA.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")


def datum(za_dni):
    """Převede počet dní od dneška na text, např. 'středa 2. 12.'."""
    d = date.today() + timedelta(days=za_dni)
    return f"{DNY[d.weekday()]} {d.day}. {d.month}."


@mcp.tool()
def dnes() -> str:
    """Vrátí dnešní datum a den v týdnu. Použij jako první, když plánuješ dopředu."""
    d = date.today()
    return f"Dnes je {DNY[d.weekday()]} {d.day}. {d.month}. {d.year}."


@mcp.tool()
def rozvrh(den: str = "") -> str:
    """Vrátí rozvrh hodin. Parametr den je například 'pondělí'. Prázdný den = celý týden."""
    data = nacti()["rozvrh"]
    if den:
        hodiny = data.get(den.lower())
        if hodiny is None:
            return f"Den '{den}' v rozvrhu není. Vyučuje se pondělí až pátek."
        return f"{den}: " + ", ".join(f"{i}. {p}" for i, p in enumerate(hodiny, 1))
    return "\n".join(f"{d}: " + ", ".join(h) for d, h in data.items())


@mcp.tool()
def domaci_ukoly(jen_nesplnene: bool = True) -> str:
    """Vrátí domácí úkoly s termínem odevzdání. Standardně jen ty, které ještě nejsou hotové."""
    ukoly = sorted(nacti()["ukoly"], key=lambda u: u["za_dni"])
    if jen_nesplnene:
        ukoly = [u for u in ukoly if not u["hotovo"]]
    if not ukoly:
        return "Žádné domácí úkoly."
    radky = []
    for u in ukoly:
        stav = "hotovo" if u["hotovo"] else "nesplněno"
        radky.append(f"[{u['id']}] {u['predmet']}: {u['zadani']} (odevzdat {datum(u['za_dni'])}, {stav})")
    return "\n".join(radky)


@mcp.tool()
def kalendar(dni: int = 7) -> str:
    """Vrátí písemky, testy, zkoušení a akce v příštích N dnech (výchozí 7)."""
    akce = [a for a in nacti()["kalendar"] if 0 <= a["za_dni"] <= dni]
    if not akce:
        return f"V příštích {dni} dnech nic není."
    akce.sort(key=lambda a: a["za_dni"])
    return "\n".join(
        f"{datum(a['za_dni'])}: {a['typ']} {a['predmet']} – {a['popis']}".replace("  ", " ")
        for a in akce
    )


@mcp.tool()
def znamky(predmet: str = "") -> str:
    """Vrátí známky (1 nejlepší, 5 nejhorší) a vážený průměr. Prázdný předmět = všechny předměty."""
    vse = nacti()["znamky"]
    if predmet:
        vse = [z for z in vse if z["predmet"].lower() == predmet.lower()]
        if not vse:
            return f"Z předmětu '{predmet}' zatím žádné známky nejsou."
    predmety = {}
    for z in vse:
        predmety.setdefault(z["predmet"], []).append(z)
    radky = []
    for p, seznam in predmety.items():
        prumer = sum(z["znamka"] * z["vaha"] for z in seznam) / sum(z["vaha"] for z in seznam)
        detail = ", ".join(f"{z['znamka']} ({z['tema']}, váha {z['vaha']})" for z in seznam)
        radky.append(f"{p}: průměr {prumer:.2f} – {detail}")
    return "\n".join(radky)


@mcp.tool()
def splnit_ukol(id: int) -> str:
    """Označí domácí úkol s daným id jako hotový. Tento nástroj mění data."""
    data = nacti()
    for u in data["ukoly"]:
        if u["id"] == id:
            u["hotovo"] = True
            uloz(data)
            return f"Úkol {id} ({u['predmet']}) je označený jako hotový."
    return f"Úkol s id {id} neexistuje."


if __name__ == "__main__":
    mcp.run()
