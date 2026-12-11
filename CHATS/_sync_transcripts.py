#!/usr/bin/env python3
"""
0-Token Chat-Auto-Sync (PROJEKT_HQ / PROJEKT_HQ_0815).

Sicherheitsnetz ohne LLM-Kosten:
  - Scannt den lokalen Antigravity-Brain-Ordner (~/.gemini/antigravity/brain)
    nach neuen oder weitergeführten transcript_full.jsonl / transcript.jsonl.
  - Filtert standardmäßig auf Chats dieses HQ-Workspaces (erkennt HQ-Ordnernamen
    im Transkript; abschaltbar via --all).
  - Dedupliziert strikt über `conversation_id` im Frontmatter.
  - Bewahrt kuratierte Kopfblöcke (`modus: hybrid-verbatim` aus `feierabend` /
    `chat speichern`) und aktualisiert bei weitergeführten Chats nur das
    Dialog-Protokoll + die Zeilennummern-Sprungmarken.
  - Ruft bei Änderungen automatisch CHATS/_rebuild_index.py auf.
"""

from __future__ import annotations
import argparse
import os
import re
import subprocess
import sys
from pathlib import Path

CHATS_DIR = Path(__file__).resolve().parent
HQ_ROOT = CHATS_DIR.parent
PROJEKTE_DIR = HQ_ROOT / "PROJEKTE"

sys.path.insert(0, str(CHATS_DIR))
from _export_transcript import (  # noqa: E402
    export_chat,
    find_existing_by_conv_id,
    first_line_preview,
    parse_frontmatter,
    parse_transcript,
)


def default_brain_dir() -> Path:
    env = os.environ.get("ANTIGRAVITY_BRAIN_DIR", "").strip()
    if env:
        return Path(env)
    return Path.home() / ".gemini" / "antigravity" / "brain"


def list_known_projects() -> list[str]:
    if not PROJEKTE_DIR.exists():
        return []
    return sorted(
        [p.name for p in PROJEKTE_DIR.iterdir() if p.is_dir() and not p.name.startswith(".")],
        key=len,
        reverse=True,
    )


def detect_projects_in_turns(turns: list[dict], known_projects: list[str]) -> str:
    if not known_projects:
        return "-"
    corpus = "\n".join(t["user"] + "\n" + "\n".join(t["assistant"]) for t in turns)
    found: list[str] = []
    for proj in known_projects:
        if len(proj) < 3:
            continue
        if re.search(rf"(?<![A-Za-z0-9_]){re.escape(proj)}(?![A-Za-z0-9_])", corpus, re.IGNORECASE):
            found.append(proj)
    return ", ".join(found[:3]) if found else "-"


def extract_existing_summary(md_path: Path) -> list[str]:
    try:
        text = md_path.read_text(encoding="utf-8", errors="replace")
    except Exception:
        return []
    m = re.search(
        r"##\s*⚡\s*Kurzfassung.*?\r?\n(.*?)\r?\n##\s*🧭",
        text,
        re.DOTALL,
    )
    if not m:
        return []
    points: list[str] = []
    for line in m.group(1).splitlines():
        s = line.strip()
        if s.startswith("- "):
            val = s[2:].strip()
            if val and not val.startswith("*(Automatischer 0-Token-Export") and not val.startswith("*(Keine Kurzfassung"):
                points.append(val)
    return points


def find_transcript_file(conv_dir: Path) -> Path | None:
    logs_dir = conv_dir / ".system_generated" / "logs"
    for name in ("transcript_full.jsonl", "transcript.jsonl"):
        p = logs_dir / name
        if p.exists() and p.stat().st_size > 0:
            return p
    return None


def main() -> None:
    ap = argparse.ArgumentParser(description="0-Token-Auto-Sync aller HQ-Chat-Transkripte nach CHATS/.")
    ap.add_argument("--brain-dir", default="", help="Pfad zum Antigravity-Brain-Ordner (Default: ~/.gemini/antigravity/brain)")
    ap.add_argument("--all", action="store_true", help="Alle Workspaces syncen (nicht nur dieses HQ)")
    ap.add_argument("--min-turns", type=int, default=1, help="Mindestanzahl User-Turns (Default: 1)")
    ap.add_argument("--exclude-conv", default="", help="Optionale conversation_id, die übersprungen wird (z. B. laufender Chat)")
    ap.add_argument("--force-index", action="store_true", help="CHATS/_rebuild_index.py immer ausführen")
    args = ap.parse_args()

    brain_dir = Path(args.brain_dir) if args.brain_dir else default_brain_dir()
    if not brain_dir.exists():
        print(f"HINWEIS: Brain-Ordner nicht gefunden ({brain_dir}) – nichts zu synchronisieren.")
        return

    hq_marker = HQ_ROOT.name
    known_projects = list_known_projects()
    created = 0
    updated = 0
    skipped = 0

    for conv_dir in sorted(brain_dir.iterdir(), key=lambda p: p.stat().st_mtime):
        if not conv_dir.is_dir():
            continue
        conv_id = conv_dir.name
        if args.exclude_conv and conv_id == args.exclude_conv.strip():
            skipped += 1
            continue

        tpath = find_transcript_file(conv_dir)
        if tpath is None:
            continue

        if not args.all:
            raw_head = tpath.read_text(encoding="utf-8", errors="replace")
            if hq_marker not in raw_head:
                continue

        turns = parse_transcript(tpath)
        if len(turns) < args.min_turns:
            continue

        existing = find_existing_by_conv_id(conv_id)
        if existing is not None:
            meta = parse_frontmatter(existing)
            try:
                saved_turns = int(str(meta.get("turns", "0")).strip() or "0")
            except ValueError:
                saved_turns = 0
            modus = str(meta.get("modus", "auto-sync")).strip()

            # Bei kuratierten Hybrid-Dateien: +1 Toleranz wegen --exclude-last
            if modus == "hybrid-verbatim" and len(turns) <= saved_turns + 1:
                skipped += 1
                continue
            if modus != "hybrid-verbatim" and len(turns) <= saved_turns:
                skipped += 1
                continue

            # Bestehende Datei sauber updaten (Kopfblock bei hybrid-verbatim erhalten!)
            tags = meta.get("stichworte", [])
            if isinstance(tags, str):
                tags = [x.strip() for x in tags.split(",") if x.strip()]
            summary_points = extract_existing_summary(existing)
            project_val = str(meta.get("projekt", "-")).strip() or "-"
            if project_val == "-":
                project_val = detect_projects_in_turns(turns, known_projects)

            export_chat(
                tpath,
                slug=existing.stem,
                title=str(meta.get("titel", existing.stem)),
                topic=str(meta.get("themenkreis", "Allgemein")),
                project=project_val,
                tags=tags,
                summary_points=summary_points,
                date_str=str(meta.get("datum", "")),
                conv_id=conv_id,
                modus=modus,
                exclude_last=False,
                out_file_override=existing,
                rebuild_index=False,
            )
            updated += 1
        else:
            title_preview = first_line_preview(turns[0]["user"], max_len=65).replace(":", " –")
            proj = detect_projects_in_turns(turns, known_projects)
            short_id = conv_id[:8]
            export_chat(
                tpath,
                slug=f"auto-{short_id}",
                title=title_preview or f"Chat {short_id}",
                topic="Auto-Sync",
                project=proj,
                tags=["auto-sync"],
                summary_points=[],
                conv_id=conv_id,
                modus="auto-sync",
                exclude_last=False,
                rebuild_index=False,
            )
            created += 1

    if created or updated or args.force_index:
        rebuild_script = CHATS_DIR / "_rebuild_index.py"
        if rebuild_script.exists():
            subprocess.run([sys.executable, str(rebuild_script)], check=False)

    print(f"OK: Chat-Auto-Sync fertig (neu: {created}, aktualisiert: {updated}, unverändert: {skipped}).")


if __name__ == "__main__":
    main()

