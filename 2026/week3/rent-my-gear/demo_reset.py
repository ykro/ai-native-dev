"""Alterna Rent My Gear entre dos estados del demo.

- solved: estado resuelto del repo (61 de 61 tests, seguro 20 %/10 % integrado).
- broken: estado inicial del demo, con los 4 bugs de prompts/prompts.md
  (off-by-one en el precio, Zod que rechaza más de 7 días, botón «Confirmar»
  que se queda cargando con deportes acuáticos e hydration mismatch en el carrusel).
  Viene en el repo, en demo_states/broken/ (con extensión .broken para que
  tsc, ESLint y Vitest no lo lean).

`.demo_snapshots/` está en .gitignore, así que un clon nuevo no lo trae.
El script lo crea solo: la primera vez que corre, guarda los archivos actuales
(el estado resuelto que viene en el repo) como snapshot `solved`.
Si guardas tu propio estado con `--snapshot broken`, ese tiene prioridad.

Uso (sin dependencias; con uv o con un venv):
    uv run demo_reset.py --status
    uv run demo_reset.py --solved
    uv run demo_reset.py --broken            # pone los 4 bugs del demo
    uv run demo_reset.py --snapshot broken   # opcional: guarda tu propio estado "broken"
"""
from __future__ import annotations

import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SNAPSHOTS = ROOT / ".demo_snapshots"
BUILT_IN_BROKEN = ROOT / "demo_states" / "broken"
FILES = [
    "src/lib/date-utils.ts",
    "src/lib/date-utils.test.ts",
    "src/lib/validation.ts",
    "src/app/api/rental/route.ts",
    "src/components/features/RentalFlow/PriceSummary.tsx",
    "src/components/features/RentalFlow/DateSelection.tsx",
    "src/components/features/HeroCarousel.tsx",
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


def committed_version(rel: str) -> bytes | None:
    """Versión del archivo en el último commit (el estado resuelto del repo)."""
    out = subprocess.run(["git", "show", f"HEAD:./{rel}"], cwd=ROOT, capture_output=True)
    return out.stdout if out.returncode == 0 else None


def restore_solved() -> bool:
    src_dir = SNAPSHOTS / "solved"
    for rel in FILES:
        snap = src_dir / rel
        if snap.is_file():
            shutil.copy2(snap, ROOT / rel)
            continue
        # Snapshot viejo sin este archivo: usa la versión del commit
        data = committed_version(rel)
        if data is None:
            print(f"No encuentro la versión resuelta de {rel}.")
            return False
        (ROOT / rel).write_bytes(data)
    return True


def restore_broken() -> bool:
    user_dir = SNAPSHOTS / "broken"
    if all((user_dir / rel).is_file() for rel in FILES):
        for rel in FILES:
            shutil.copy2(user_dir / rel, ROOT / rel)
        return True
    # Estado incluido en el repo: resuelto + los archivos con bugs encima
    if not restore_solved():
        return False
    for rel in FILES:
        bug = BUILT_IN_BROKEN / f"{rel}.broken"
        if bug.is_file():
            shutil.copy2(bug, ROOT / rel)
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
        if not restore_broken():
            return 1
        print("Estado restaurado a INICIO DEL DEMO (--broken): 4 bugs, corre `npm test` para ver los tests que fallan.")
        return 0
    if mode == "--solved":
        if not restore_solved():
            return 1
        print("Estado restaurado a FINAL DEL DEMO (--solved): 61 de 61 tests pasando y seguro 20%/10% por categoria integrado.")
        return run_check()
    if mode in ("--status", "--verify"):
        return run_check()
    print("Uso: uv run demo_reset.py [--status | --broken | --solved | --snapshot broken]")
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
