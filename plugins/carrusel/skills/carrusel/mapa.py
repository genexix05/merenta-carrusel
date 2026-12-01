"""Resume la salida de `read-design` (JSON guardado en archivo) en un mapa compacto por página.

Uso: python3 -I .claude/skills/carrusel/mapa.py <archivo.json>
Imprime el transaction_id y, por página, cada elemento ordenado por `top`:
locator, tipo, tamaño, posición, tamaño de fuente y texto (o media).
"""

import json
import sys


def describe(el: dict) -> str:
    kind = el.get("type", "?")
    box = f"{el['width']:.0f}x{el['height']:.0f} @({el['left']:.0f},{el['top']:.0f})"
    if kind == "text":
        regions = el.get("textRegions", [])
        text = "".join(r["characters"] for r in regions).replace("\n", " / ")
        size = regions[0]["formatting"].get("fontSize", 0) if regions else 0
        return f"text {box} f{size:.0f} «{text[:70]}»"
    if kind == "rect" and "fill" in el:
        return f"image {box} media={el['fill'].get('media', {}).get('mediaId')}"
    if kind == "shape":
        path = el["paths"][0]
        shape = "circle" if path["d"].startswith("M 50") else "rect"
        color = path["fill"]["color"].get("color")
        return f"{shape} {box} {color}"
    return f"{kind} {box}"


def main() -> None:
    data = json.load(open(sys.argv[1], encoding="utf-8"))
    print("transaction_id:", data.get("transaction", {}).get("transaction_id"))
    for index, page in enumerate(data["design_content"]["pages"], start=1):
        print(f"\n## página {index} · {page['id']} · {page.get('notes', '')[:40]}")
        for el in sorted(page["elements"], key=lambda e: (round(e["top"]), e["left"])):
            print(f"  {el['locator_id'].split('-')[-1]}  {describe(el)}")


if __name__ == "__main__":
    main()
