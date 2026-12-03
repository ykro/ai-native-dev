"""Alterna Rent My Gear entre dos estados del demo.

- solved: estado resuelto del repo (61 de 61 tests, seguro 20 %/10 % integrado).
- broken: estado inicial del demo, con bugs. Solo existe si tú lo guardas.

`.demo_snapshots/` está en .gitignore, así que un clon nuevo no lo trae.
El script lo crea solo: la primera vez que corre, guarda los archivos actuales
(el estado resuelto que viene en el repo) como snapshot `solved`.

Uso (sin dependencias; con uv o con un venv):
    uv run demo_reset.py --status
    uv run demo_reset.py --solved
    uv run demo_reset.py --snapshot broken   # guarda el estado actual como "broken"
    uv run demo_reset.py --broken            # restaura "broken" (requiere el paso anterior)
"""
from __future__ import annotations

import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SNAPSHOTS = ROOT / ".demo_snapshots"
FILES = [
    "src/lib/date-utils.ts",
    "src/lib/date-utils.test.ts",
    "src/lib/validation.ts",
    "src/app/api/rental/route.ts",
    "src/components/features/RentalFlow/PriceSummary.tsx",
    "src/components/features/RentalFlow/DateSelection.tsx",
]


def save(state: str) -> None:
    """Guarda los archivos actuales como snapshot `state`."""
    dest = SNAPSHOTS / state
    for rel in FILES:
        target = dest / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(ROOT / rel, target)


def ensure_solved_snapshot() -> None:
    """En un clon nuevo no hay snapshots: el repo trae el estado resuelto, lo guardamos."""
    if not (SNAPSHOTS / "solved").is_dir():
        save("solved")
        print("Primera ejecución: guardé el estado actual como snapshot 'solved' en .demo_snapshots/solved.")


def restore(state: str) -> bool:
    src_dir = SNAPSHOTS / state
    missing = [rel for rel in FILES if not (src_dir / rel).is_file()]
    if missing:
        print(f"No existe el snapshot '{state}' en {src_dir.relative_to(ROOT)}.")
        if state == "broken":
            print("El estado 'broken' no viene en el repo. Para crearlo:")
            print("  1. Introduce los bugs del demo en los archivos (los prompts están en prompts/prompts.md).")
            print("  2. Corre: uv run demo_reset.py --snapshot broken")
            print("  3. Después puedes alternar con --broken y --solved.")
        return False
    for rel in FILES:
        shutil.copy2(src_dir / rel, ROOT / rel)
    return True


def run_check() -> int:
    return subprocess.run([sys.executable, str(ROOT / "hooks" / "pre_commit_check.py")], cwd=ROOT).returncode


def main() -> int:
    args = sys.argv[1:]
    mode = args[0] if args else "--status"
    if mode == "--snapshot":
        state = args[1] if len(args) > 1 else ""
        if state not in ("broken", "solved"):
            print("Uso: uv run demo_reset.py --snapshot [broken | solved]")
            return 2
        save(state)
        print(f"Guardé el estado actual como snapshot '{state}'.")
        return 0
    ensure_solved_snapshot()
    if mode == "--broken":
        if not restore("broken"):
            return 1
        print("Estado restaurado a INICIO DEL DEMO (--broken).")
        return 0
    if mode == "--solved":
        if not restore("solved"):
            return 1
        print("Estado restaurado a FINAL DEL DEMO (--solved): 61 de 61 tests pasando y seguro 20%/10% por categoria integrado.")
        return run_check()
    if mode in ("--status", "--verify"):
        return run_check()
    print("Uso: uv run demo_reset.py [--status | --solved | --broken | --snapshot broken]")
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
