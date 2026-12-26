#!/usr/bin/env python3
"""Setzt oder prüft die Sprach-Kopfzeile in docs/de und docs/en.

Aufruf:
  python3 scripts/kopfzeilen.py set-de     # Kopfzeile in docs/de setzen (Original Deutsch)
  python3 scripts/kopfzeilen.py check      # Paare und Kopfzeilen prüfen, Exit 1 bei Fehlern
  python3 scripts/kopfzeilen.py stand      # docs/uebersetzungsstand.md neu schreiben
  python3 scripts/kopfzeilen.py stand --check  # prüfen, ob die Tabelle aktuell ist
"""
from __future__ import annotations

import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DE = ROOT / "docs" / "de"
EN = ROOT / "docs" / "en"
STAND = ROOT / "docs" / "uebersetzungsstand.md"
DATUM = "2026-12-26"

DE_RE = re.compile(
    r"^> \*\*Sprache:\*\* Deutsch · \*\*Andere Sprache:\*\* \[English\]\((?P<link>[^)]+)\)"
    r" · \*\*Quellsprache:\*\* (?P<quelle>Deutsch|Englisch)"
    r" · \*\*Übersetzungsstatus:\*\* (?P<status>Original|von Hand übersetzt|maschinell übersetzt, ungeprüft)"
    r" · \*\*Datum:\*\* (?P<datum>\d{4}-\d{2}-\d{2})$"
)
EN_RE = re.compile(
    r"^> \*\*Language:\*\* English · \*\*Other language:\*\* \[Deutsch\]\((?P<link>[^)]+)\)"
    r" · \*\*Source language:\*\* (?P<quelle>German|English)"
    r" · \*\*Translation status:\*\* (?P<status>Original|von Hand übersetzt|maschinell übersetzt, ungeprüft)"
    r" \((?:original|human translation|machine-translated, unreviewed)\)"
    r" · \*\*Date:\*\* (?P<datum>\d{4}-\d{2}-\d{2})$"
)


def files(base: Path) -> list[str]:
    return sorted(p.relative_to(base).as_posix() for p in base.rglob("*.md"))


def gegenstueck(rel: str, von: Path, nach: Path) -> str:
    quelle = von / rel
    return os.path.relpath(nach / rel, quelle.parent).replace(os.sep, "/")


def set_de() -> None:
    for rel in files(DE):
        p = DE / rel
        text = p.read_text(encoding="utf-8")
        if DE_RE.match(text.splitlines()[0] if text else ""):
            continue
        link = gegenstueck(rel, DE, EN)
        kopf = (
            f"> **Sprache:** Deutsch · **Andere Sprache:** [English]({link})"
            f" · **Quellsprache:** Deutsch · **Übersetzungsstatus:** Original · **Datum:** {DATUM}\n\n"
        )
        p.write_text(kopf + text, encoding="utf-8")


def lesen(base: Path, rel: str, muster: re.Pattern[str]) -> re.Match[str] | None:
    p = base / rel
    if not p.exists():
        return None
    erste = p.read_text(encoding="utf-8").splitlines()[:1]
    return muster.match(erste[0]) if erste else None


def check() -> int:
    fehler: list[str] = []
    de, en = set(files(DE)), set(files(EN))
    for rel in sorted(de - en):
        fehler.append(f"Englisches Gegenstück fehlt: docs/en/{rel}")
    for rel in sorted(en - de):
        fehler.append(f"Deutsches Gegenstück fehlt: docs/de/{rel}")
    for rel in sorted(de):
        if not lesen(DE, rel, DE_RE):
            fehler.append(f"Kopfzeile fehlt oder falsch: docs/de/{rel}")
    for rel in sorted(en):
        if not lesen(EN, rel, EN_RE):
            fehler.append(f"Kopfzeile fehlt oder falsch: docs/en/{rel}")
    for f in fehler:
        print(f"::error::{f}")
    print(f"{len(de)} deutsche, {len(en)} englische Dateien, {len(fehler)} Fehler")
    return 1 if fehler else 0


def stand_text() -> str:
    zeilen = [
        "# Übersetzungsstand / Translation status",
        "",
        "Automatisch erzeugt mit `python3 scripts/kopfzeilen.py stand`. Nicht von Hand bearbeiten.",
        "Generated with `python3 scripts/kopfzeilen.py stand`. Do not edit by hand.",
        "",
        "| Datei / File | Sprache / Language | Status | Datum / Date |",
        "|---|---|---|---|",
    ]
    for rel in sorted(set(files(DE)) | set(files(EN))):
        for base, sprache, muster in ((DE, "de", DE_RE), (EN, "en", EN_RE)):
            m = lesen(base, rel, muster)
            pfad = f"{sprache}/{rel}"
            if m:
                zeilen.append(f"| [{pfad}]({pfad}) | {sprache} | {m['status']} | {m['datum']} |")
            else:
                zeilen.append(f"| {pfad} | {sprache} | fehlt / missing | – |")
    return "\n".join(zeilen) + "\n"


def stand(nur_pruefen: bool) -> int:
    neu = stand_text()
    if nur_pruefen:
        alt = STAND.read_text(encoding="utf-8") if STAND.exists() else ""
        if alt != neu:
            print("::error::docs/uebersetzungsstand.md ist veraltet. Bitte `python3 scripts/kopfzeilen.py stand` ausführen.")
            return 1
        print("Übersetzungsstand aktuell")
        return 0
    STAND.write_text(neu, encoding="utf-8")
    return 0


def main(argv: list[str]) -> int:
    if not argv:
        print(__doc__)
        return 2
    if argv[0] == "set-de":
        set_de()
        return 0
    if argv[0] == "check":
        return check()
    if argv[0] == "stand":
        return stand("--check" in argv[1:])
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
