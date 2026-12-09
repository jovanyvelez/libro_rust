#!/usr/bin/env python3
"""Genera PROGRESS.md a partir de data/status.json.

Uso:
    python3 scripts/progress.py
    python3 scripts/set_status.py ch04-01-what-is-ownership.md translated \
        --translator "Equipo de traducción" --note "Revisión"
"""

from __future__ import annotations

import json
from collections import Counter
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STATUS = ROOT / "data" / "status.json"
TARGET = ROOT / "PROGRESS.md"

LABELS = {
    "pending": "Pendiente",
    "in_progress": "En curso",
    "translated": "Traducido",
    "reviewed": "Revisado",
    "verified": "Verificado",
    "blocked": "Bloqueado",
}
DONE = {"translated", "reviewed", "verified"}


def load() -> dict:
    return json.loads(STATUS.read_text(encoding="utf-8"))


def save(data: dict) -> None:
    STATUS.write_text(
        json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )


def render(data: dict) -> str:
    units = data["units"]
    counts = Counter(unit["status"] for unit in units.values())
    total_words = sum(unit.get("words", 0) for unit in units.values())
    done_words = sum(
        unit.get("words", 0) for unit in units.values() if unit["status"] in DONE
    )
    pct = (100 * done_words / total_words) if total_words else 0

    lines: list[str] = []
    lines.append("# Seguimiento del proyecto")
    lines.append("")
    lines.append(
        "Este archivo se genera con `python3 scripts/progress.py` a partir de "
        "`data/status.json`. No lo edites a mano; usa `scripts/set_status.py`."
    )
    lines.append("")
    lines.append(f"**Última actualización:** {data.get('updated', date.today().isoformat())}")
    lines.append("")
    lines.append("## Resumen")
    lines.append("")
    lines.append(f"- Unidades inventariadas: **{len(units)}**")
    total_words_fmt = f"{total_words:,}".replace(",", " ")
    done_words_fmt = f"{done_words:,}".replace(",", " ")
    lines.append(f"- Palabras originales: **{total_words_fmt}**")
    lines.append(
        f"- Palabras traducidas (traducido, revisado o verificado): "
        f"**{done_words_fmt}** ({pct:.1f} %)"
    )
    for status in ("pending", "in_progress", "translated", "reviewed", "verified", "blocked"):
        if counts.get(status):
            lines.append(f"- {LABELS[status]}: **{counts[status]}**")
    lines.append("")
    lines.append("## Hitos")
    lines.append("")
    lines.append("- [x] Fase 1: auditoría, clonación y compilación del original.")
    lines.append("- [x] Fase 2: infraestructura, glosario, guía de estilo y controles.")
    lines.append("- [x] Fase 3: traducción piloto y refinamiento.")
    lines.append("- [x] Fase 4: traducción integral.")
    lines.append("- [x] Fase 5: auditoría global y revisión cruzada.")
    lines.append("- [x] Fase 6: publicación preparada y flujo de integración continua (despliegue automatizado desde `interactive`).")
    lines.append("- [x] Capa interactiva: capítulo 3, propiedad, préstamos, slices y tiempos de vida.")
    lines.append("- [ ] Validación del piloto con estudiantes reales y revisión editorial independiente.")
    lines.append("")
    lines.append("## Unidades")
    lines.append("")
    lines.append("| Unidad | Palabras | Estado | Traductor | Revisor | Notas |")
    lines.append("|---|---:|---|---|---|---|")
    for name, unit in units.items():
        status = LABELS.get(unit["status"], unit["status"])
        words = unit.get("words", 0)
        translator = unit.get("translator") or "—"
        reviewer = unit.get("reviewer") or "—"
        notes = (unit.get("notes") or "—").replace("|", "\\|")
        lines.append(
            f"| `{name}` | {words} | {status} | {translator} | {reviewer} | {notes} |"
        )
    lines.append("")
    lines.append("## Verificaciones")
    lines.append("")
    checks = data.get("checks", [])
    if checks:
        for check in checks:
            lines.append(f"- {check}")
    else:
        lines.append("- Sin verificaciones registradas todavía.")
    lines.append("")
    lines.append("## Notas de la edición en español")
    lines.append("")
    notes = data.get("edition_notes", [])
    if notes:
        for note in notes:
            lines.append(f"- {note}")
    else:
        lines.append("- Ninguna nota adicional registrada.")
    lines.append("")
    return "\n".join(lines)


def main() -> int:
    data = load()
    TARGET.write_text(render(data), encoding="utf-8")
    print(f"Generado {TARGET}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
