#!/usr/bin/env python3
"""
Generischer, abhängigkeitsfreier Chat-Index-Generator (PROJEKT_HQ / PROJEKT_HQ_0815).
Scannt alle Chat-Protokolle in CHATS/YYYY-MM/*.md (nur YAML-Frontmatter), erzeugt:
  1. CHATS/_INDEX.md (chronologisch + gruppiert nach Themenkreisen, inkl. Projekt-Spalte)
  2. Für jedes in PROJEKTE/<Projekt>/ existierende, getaggte Projekt automatisch
     PROJEKTE/<Projekt>/Log/_CHAT_INDEX.md mit relativen Links ins zentrale CHATS/-Archiv.
"""

from __future__ import annotations
import re
from collections import defaultdict
from datetime import datetime
from pathlib import Path
from urllib.parse import quote

CHATS_DIR = Path(__file__).resolve().parent
HQ_ROOT = CHATS_DIR.parent
PROJEKTE_DIR = HQ_ROOT / "PROJEKTE"
INDEX_FILE = CHATS_DIR / "_INDEX.md"


def parse_frontmatter(path: Path) -> dict | None:
    try:
        with path.open("r", encoding="utf-8", errors="replace") as f:
            head = f.read(2048)
    except Exception:
        return None
    m = re.match(r"^---\s*\r?\n(.*?)\r?\n---", head, re.DOTALL)
    if not m:
        return None
    meta: dict = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            k = k.strip().lower()
            v = re.sub(r"\s+#.*$", "", v).strip()
            if v.startswith("[") and v.endswith("]"):
                meta[k] = [x.strip().strip("'\"") for x in v[1:-1].split(",") if x.strip()]
            else:
                meta[k] = v.strip("'\"")
    return meta


def parse_projects(val: object) -> list[str]:
    if not val or str(val).strip() in ("-", "none", "keins", ""):
        return []
    if isinstance(val, list):
        return [str(x).strip() for x in val if str(x).strip() and str(x).strip() != "-"]
    return [x.strip() for x in str(val).split(",") if x.strip() and x.strip() != "-"]


def write_project_chat_indices(by_project: dict[str, list[dict]], now_str: str) -> int:
    if not PROJEKTE_DIR.exists():
        return 0
    written = 0
    active_projects = set(by_project.keys())

    # Verwaiste _CHAT_INDEX.md aufräumen, falls alle Tags für ein Projekt entfernt wurden
    for pdir in PROJEKTE_DIR.iterdir():
        if pdir.is_dir() and pdir.name not in active_projects:
            orphan = pdir / "Log" / "_CHAT_INDEX.md"
            if orphan.exists():
                orphan.unlink()

    for proj_name, items in by_project.items():
        proj_dir = PROJEKTE_DIR / proj_name
        if not proj_dir.exists() or not proj_dir.is_dir():
            continue
        log_dir = proj_dir / "Log"
        log_dir.mkdir(parents=True, exist_ok=True)
        out_file = log_dir / "_CHAT_INDEX.md"
        lines = [
            f"# 💬 Verknüpfte HQ-Chats – {proj_name}",
            "",
            "> Automatisch generiert durch `CHATS/_rebuild_index.py` (0 Tokens).  ",
            "> Die vollständigen 100-%-Dialog-Protokolle liegen zentral im HQ unter `CHATS/`.",
            f"> *Aktualisiert: {now_str} ({len(items)} Chats)*",
            "",
            "| Datum | Themenkreis | Titel | Stichworte | Protokoll |",
            "| :--- | :--- | :--- | :--- | :--- |",
        ]
        for e in items:
            rel_link = f"../../../CHATS/{quote(e['rel'])}"
            lines.append(
                f"| {e['datum']} | {e['themenkreis']} | {e['titel']} | {e['stichworte']} | [{e['rel']}]({rel_link}) |"
            )
        out_file.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")
        written += 1
    return written


def main() -> None:
    entries: list[dict] = []
    by_project: dict[str, list[dict]] = defaultdict(list)

    for md in sorted(CHATS_DIR.rglob("*.md")):
        if md.name.startswith("_") or md.name.lower() == "readme.md":
            continue
        meta = parse_frontmatter(md) or {}
        rel = md.relative_to(CHATS_DIR).as_posix()
        datum = meta.get("datum") or md.name[:10]
        themenkreis = meta.get("themenkreis") or "Allgemein"
        projects = parse_projects(meta.get("projekt"))
        titel = meta.get("titel") or md.stem
        stichworte = meta.get("stichworte", [])
        stichworte_str = ", ".join(stichworte) if isinstance(stichworte, list) else str(stichworte)

        entry = {
            "datum": str(datum),
            "themenkreis": str(themenkreis),
            "projects": projects,
            "projekt_str": ", ".join(projects) if projects else "–",
            "titel": str(titel),
            "stichworte": stichworte_str,
            "rel": rel,
        }
        entries.append(entry)
        for p in projects:
            by_project[p].append(entry)

    entries.sort(key=lambda e: (e["datum"], e["rel"]), reverse=True)
    for p in by_project:
        by_project[p].sort(key=lambda e: (e["datum"], e["rel"]), reverse=True)

    now_str = datetime.now().strftime("%Y-%m-%d %H:%M")

    lines = [
        "# 💬 CHATS – Index & Themenkreise (`_INDEX.md`)",
        "",
        "> **Token-Schutz-Regel (3-Stufen-Zugriff):**",
        "> 1. Im normalen Alltag bleibt `CHATS/` geschlossen (**0 Tokens**).",
        "> 2. Bei Rückfragen liest die KI **zuerst nur diese Index-Datei**.",
        "> 3. Bei Treffern liest die KI erst den **Kopfblock** der Chat-Datei (exakte Zeilennummern!) und danach gezielt die relevanten Turns.",
        f"> *Automatisch aktualisiert am {now_str} via `python CHATS/_rebuild_index.py` ({len(entries)} Chats).*",
        "",
        "---",
        "",
        "## 📅 Chronologische Übersicht (neueste zuerst)",
        "",
        "| Datum | Themenkreis | Projekt | Titel | Stichworte | Datei |",
        "| :--- | :--- | :--- | :--- | :--- | :--- |",
    ]

    if not entries:
        lines.append("| *(Noch keine Chats gespeichert – nutze `chat speichern`)* | – | – | – | – | – |")
    else:
        for e in entries:
            lines.append(
                f"| {e['datum']} | {e['themenkreis']} | {e['projekt_str']} | {e['titel']} | {e['stichworte']} | [{e['rel']}]({e['rel']}) |"
            )

    if entries:
        by_topic: dict[str, list[dict]] = defaultdict(list)
        for e in entries:
            by_topic[e["themenkreis"]].append(e)
        lines.extend(["", "---", "", "## 🗂️ Gruppierung nach Themenkreisen", ""])
        for topic in sorted(by_topic.keys(), key=str.lower):
            lines.append(f"### {topic}")
            for e in by_topic[topic]:
                proj_badge = f" · *Projekt: {e['projekt_str']}*" if e["projects"] else ""
                lines.append(f"- `{e['datum']}` – [{e['titel']}]({e['rel']}){proj_badge} *({e['stichworte']})*")
            lines.append("")

    INDEX_FILE.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")
    proj_count = write_project_chat_indices(by_project, now_str)
    print(f"OK: {INDEX_FILE} aktualisiert ({len(entries)} Chats, {proj_count} Projekt-Indizes).")


if __name__ == "__main__":
    main()
