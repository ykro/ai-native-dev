"""Juez de pets.json para PawsMatch: determinista, sin red, solo biblioteca estándar.

Uso:
    python3 .claude/skills/agregar-mascota/scripts/validar_mascotas.py app/src/data/pets.json

Imprime «OK: N mascotas válidas en pets.json» y sale con 0, o imprime «FALLA: ...» seguido de una
línea por error (qué mascota y qué regla) y sale con 1.
"""
import json
import re
import sys
from pathlib import Path

MIN_LARGO = 20
MAX_LARGO = 110
RELLENO_EXACTO = re.compile(r"\bLorem\b|\bTODO\b")
EMOJI = re.compile(
    "["
    "\U0001F000-\U0001FAFF"  # pictogramas, caras, animales, banderas
    "\u2600-\u27BF"          # símbolos varios y dingbats
    "\u2B00-\u2BFF"          # flechas y estrellas
    "\uFE0F\u200D"           # selector de variación y unión de emojis
    "]"
)


def etiqueta(i: int, mascota: dict) -> str:
    nombre = mascota.get("name") if isinstance(mascota, dict) else None
    if isinstance(nombre, str) and nombre.strip():
        return f"mascota {i + 1} ({nombre.strip()})"
    return f"mascota {i + 1}"


def revisar_ids(mascotas: list) -> list[str]:
    errores = []
    vistos: set[int] = set()
    for i, m in enumerate(mascotas):
        quien = etiqueta(i, m)
        valor = m.get("id")
        if not isinstance(valor, int) or isinstance(valor, bool):
            errores.append(f"{quien}: el id {valor!r} no es un entero")
            continue
        if valor in vistos:
            errores.append(f"{quien}: el id {valor} está repetido")
        elif valor != i + 1:
            errores.append(f"{quien}: el id {valor} no es consecutivo; se esperaba {i + 1}")
        vistos.add(valor)
    return errores


def revisar_nombres(mascotas: list) -> list[str]:
    errores = []
    vistos: dict[str, int] = {}
    for i, m in enumerate(mascotas):
        nombre = m.get("name")
        if not isinstance(nombre, str) or not nombre.strip():
            errores.append(f"mascota {i + 1}: el nombre está vacío")
            continue
        clave = nombre.strip().casefold()
        if clave in vistos:
            errores.append(f"{etiqueta(i, m)}: el nombre está repetido (ya lo usa la mascota {vistos[clave]})")
        else:
            vistos[clave] = i + 1
    return errores


def revisar_bio(i: int, m: dict) -> list[str]:
    quien = etiqueta(i, m)
    bio = m.get("bio")
    if not isinstance(bio, str):
        return [f"{quien}: la bio no es texto"]
    errores = []
    lineas = bio.split("\n")
    if len(lineas) != 3:
        errores.append(f"{quien}: la bio tiene {len(lineas)} líneas y debe tener exactamente 3 líneas")
    for n, linea in enumerate(lineas, start=1):
        largo = len(linea.strip())
        if not MIN_LARGO <= largo <= MAX_LARGO:
            errores.append(f"{quien}: la línea {n} de la bio mide {largo} caracteres; debe medir de 20 a 110")
    if EMOJI.search(bio):
        errores.append(f"{quien}: la bio tiene un emoji")
    encontrado = RELLENO_EXACTO.search(bio)
    if encontrado:
        errores.append(f"{quien}: la bio tiene texto de relleno ({encontrado.group(0)})")
    return errores


def validar(ruta: Path) -> list[str]:
    try:
        datos = json.loads(ruta.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return [f"no existe el archivo {ruta}"]
    except json.JSONDecodeError as e:
        return [f"el archivo no es JSON válido (línea {e.lineno}, columna {e.colno}): {e.msg}"]
    if not isinstance(datos, list):
        return ["el JSON debe ser una lista de mascotas"]
    no_objetos = [f"mascota {i + 1}: no es un objeto con id, name y bio" for i, m in enumerate(datos) if not isinstance(m, dict)]
    if no_objetos:
        return no_objetos
    errores = revisar_ids(datos) + revisar_nombres(datos)
    for i, m in enumerate(datos):
        errores += revisar_bio(i, m)
    return errores


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print("Uso: python3 validar_mascotas.py app/src/data/pets.json")
        return 1
    ruta = Path(argv[1])
    errores = validar(ruta)
    if errores:
        print(f"FALLA: {len(errores)} error(es) en {ruta.name}")
        for e in errores:
            print(f"- {e}")
        return 1
    total = len(json.loads(ruta.read_text(encoding="utf-8")))
    print(f"OK: {total} mascotas válidas en {ruta.name}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
