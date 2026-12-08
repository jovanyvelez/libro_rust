#!/usr/bin/env python3
"""Auditoría global de la edición española.

Uso:
    python3 scripts/audit_book.py
"""

from __future__ import annotations

import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import verify_unit as vu  # noqa: E402

SRC = ROOT / "src"
REF = ROOT / "reference" / "src"
STATUS = json.loads((ROOT / "data" / "status.json").read_text(encoding="utf-8"))


def check_summary() -> list[str]:
    errors: list[str] = []
    summary = (SRC / "SUMMARY.md").read_text(encoding="utf-8")
    targets = re.findall(r"\]\(([^)]+\.md)\)", summary)
    for target in targets:
        if not (SRC / target).exists():
            errors.append(f"SUMMARY.md enlaza a un archivo inexistente: {target}")
    listed = set(targets)
    for path in SRC.glob("*.md"):
        if path.name in {"SUMMARY.md", "404.md"}:
            continue
        if path.name not in listed:
            errors.append(f"{path.name} no aparece en SUMMARY.md")
    return errors


def check_unit(name: str) -> list[str]:
    en = REF / name
    es = SRC / name
    if not en.exists() or not es.exists():
        return []
    en_text = en.read_text(encoding="utf-8")
    es_text = es.read_text(encoding="utf-8")
    errors: list[str] = []

    if vu.extract_code_blocks(en_text) != vu.extract_code_blocks(es_text):
        errors.append("los bloques de código no son idénticos")
    if vu.DIRECTIVE_RE.findall(en_text) != vu.DIRECTIVE_RE.findall(es_text):
        errors.append("las directivas de inclusión no son idénticas")
    en_listings = vu.listing_attrs(en_text)
    es_listings = vu.listing_attrs(es_text)
    if len(en_listings) != len(es_listings):
        errors.append("el número de listados no coincide")
    for index, (a, b) in enumerate(zip(en_listings, es_listings), start=1):
        if a.get("number") != b.get("number") or a.get("file-name") != b.get("file-name"):
            errors.append(f"el listado #{index} cambia number o file-name")
    if len(vu.headings(en_text)) != len(vu.headings(es_text)):
        errors.append("el número de encabezados no coincide")
    if Counter(vu.link_targets(en_text)) != Counter(vu.link_targets(es_text)):
        errors.append("los destinos de los enlaces no coinciden")
    if Counter(vu.image_targets(en_text)) != Counter(vu.image_targets(es_text)):
        errors.append("los destinos de las imágenes no coinciden")
    missing_inline = Counter(vu.inline_code(en_text)) - Counter(vu.inline_code(es_text))
    if missing_inline:
        errors.append(f"faltan fragmentos de código en línea: {list(missing_inline)[:5]}")
    en_notes = len(re.findall(r"^>\s*Note:\s", en_text, re.MULTILINE))
    es_notes = len(re.findall(r"^>\s*Nota:\s", es_text, re.MULTILINE))
    if en_notes != es_notes:
        errors.append(f"notas: {en_notes} inglesas frente a {es_notes} españolas")
    if re.search(r"^>\s*Note:\s", es_text, re.MULTILINE):
        errors.append("quedan notas «> Note:»")
    if re.search(r"(?<![`\w])Listing\s+\d", vu.strip_code(es_text)):
        errors.append("quedan referencias «Listing N»")
    return errors


def untranslated_ratio(name: str) -> float:
    es = SRC / name
    if not es.exists():
        return 0.0
    text = es.read_text(encoding="utf-8")
    blocks = vu.prose_blocks(text)
    leaks = vu.english_leaks(text)
    return len(leaks) / max(1, len(blocks))


def main() -> int:
    errors = check_summary()
    pending: list[str] = []
    untranslated: list[tuple[float, str]] = []
    captions_same: list[str] = []

    for name, unit in STATUS["units"].items():
        if name in {"SUMMARY.md", "appendix-08-glosario.md"}:
            continue
        if unit["status"] == "pending":
            pending.append(name)
            continue
        if not (REF / name).exists():
            continue
        unit_errors = check_unit(name)
        errors.extend(f"{name}: {error}" for error in unit_errors)
        en_text = (REF / name).read_text(encoding="utf-8")
        es_text = (SRC / name).read_text(encoding="utf-8")
        en_words = len(en_text.split())
        es_words = len(es_text.split())
        if en_words:
            length_ratio = es_words / en_words
            if length_ratio < 0.72 or length_ratio > 1.65:
                print(f"AVISO: {name} tiene una proporción de longitud atípica ({length_ratio:.2f}).")
        en_blocks = len(vu.prose_blocks(en_text))
        es_blocks = len(vu.prose_blocks(es_text))
        if en_blocks and abs(en_blocks - es_blocks) > max(4, en_blocks * 0.12):
            print(f"AVISO: {name} cambia el número de bloques de prosa ({en_blocks} -> {es_blocks}).")
        ratio = untranslated_ratio(name)
        if ratio > 0.02:
            untranslated.append((ratio, name))
        en = REF / name
        es = SRC / name
        if en.exists() and es.exists():
            for a, b in zip(vu.listing_attrs(en.read_text(encoding="utf-8")),
                            vu.listing_attrs(es.read_text(encoding="utf-8"))):
                if a.get("caption") and a.get("caption") == b.get("caption"):
                    captions_same.append(f"{name}: listado {a.get('number', '?')}")

    for ratio, name in sorted(untranslated, reverse=True)[:15]:
        print(f"AVISO: {name} parece tener un {ratio:.0%} de párrafos en inglés.")
    if captions_same:
        print(f"AVISO: {len(captions_same)} leyenda(s) de listado sin traducir.")

    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        print(f"\n{len(errors)} error(es) estructural(es).")
        return 1

    print(
        f"Auditoría estructural: OK en {len(STATUS['units']) - len(pending)} unidades. "
        f"Pendientes: {len(pending)}."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
