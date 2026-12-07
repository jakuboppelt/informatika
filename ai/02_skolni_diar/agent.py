r"""Jednoduchý AI agent: lokální model v Ollamě + MCP server Školní diář.

Instalace:
    1. Nainstaluj Ollamu z https://ollama.com
    2. ollama pull qwen3:4b
    3. python -m venv .venv
       .venv\Scripts\python -m pip install -r requirements.txt

Spuštění (ve složce se server.py):
    .venv\Scripts\python agent.py
    .venv\Scripts\python agent.py "Jaký mám průměr z matematiky?"

Agent spustí server.py jako MCP server, zjistí, jaké nástroje nabízí,
a předá je modelu. Model sám nic nespouští: jen požádá o nástroj.
Nástroj zavolá tento program a výsledek pošle modelu zpátky.
"""

import asyncio
import sys
from pathlib import Path

import ollama
from mcp import Client, StdioServerParameters

MODEL = "qwen3:4b"     # menší a rychlejší: qwen3:1.7b, spolehlivější: qwen3:8b
MAX_KROKU = 10         # pojistka, aby se agent nezacyklil

SYSTEM = (
    "Jsi pomocník studentky gymnázia. Odpovídej česky. "
    "Než odpovíš, zjisti si potřebné údaje pomocí nástrojů Školního diáře. "
    "Nic si nevymýšlej: co nevíš z nástrojů, to neuváděj."
)


def na_nastroj_pro_ollamu(tool):
    """Převede popis nástroje z MCP do tvaru, kterému rozumí Ollama."""
    return {
        "type": "function",
        "function": {
            "name": tool.name,
            "description": tool.description or "",
            "parameters": tool.input_schema,
        },
    }


async def main(dotaz):
    server = StdioServerParameters(
        command=sys.executable,
        args=[str(Path(__file__).parent / "server.py")],
    )
    async with Client(server) as diar:
        nastroje = (await diar.list_tools()).tools
        print("Nástroje serveru:", ", ".join(t.name for t in nastroje))
        nastroje_ollama = [na_nastroj_pro_ollamu(t) for t in nastroje]

        zpravy = [
            {"role": "system", "content": SYSTEM},
            {"role": "user", "content": dotaz},
        ]

        for krok in range(1, MAX_KROKU + 1):
            odpoved = ollama.chat(model=MODEL, messages=zpravy, tools=nastroje_ollama)
            zprava = odpoved.message
            zpravy.append(zprava)

            if not zprava.tool_calls:          # model už nic nechce, má hotovo
                print("\n" + (zprava.content or ""))
                return

            for volani in zprava.tool_calls:   # model chce zavolat nástroje
                jmeno = volani.function.name
                argumenty = volani.function.arguments or {}
                print(f"[krok {krok}] model volá {jmeno}({argumenty})")
                vysledek = await diar.call_tool(jmeno, argumenty)
                text = "\n".join(c.text for c in vysledek.content if hasattr(c, "text"))
                zpravy.append({"role": "tool", "tool_name": jmeno, "content": text})

        print("Agent nedokončil úkol ani po", MAX_KROKU, "krocích.")


if __name__ == "__main__":
    dotaz = " ".join(sys.argv[1:]) or "Připrav mi plán, co se mám naučit přes víkend."
    print("Dotaz:", dotaz)
    asyncio.run(main(dotaz))
