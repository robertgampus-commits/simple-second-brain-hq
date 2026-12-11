#!/usr/bin/env python3
"""
Hybrid Chat-Transcript-Exporter (PROJEKT_HQ / PROJEKT_HQ_0815).

Exportiert ein lokales Antigravity-Transkript (transcript_full.jsonl / transcript.jsonl)
zu 100 % wortgetreu und ohne Tool-/System-Rauschen in eine strukturierte Markdown-Datei:
  - YAML-Frontmatter inkl. conversation_id (Duplikat-Schutz) + kompakte LLM-Kurzfassung
  - Automatische Turn-Sprungmarken mit exakten Zeilennummern (für tokeneffizientes Nachlesen)
  - Vollständiges Dialog-Protokoll mit strikter Sprecher-Trennung (auto-erkannt aus USER.md & SOUL.md)
  - Ruft anschließend automatisch CHATS/_rebuild_index.py auf.
"""

from __future__ import annotations
import argparse
import json
import re
import subprocess
import sys
from datetime import datetime
from pathlib import Path

CHATS_DIR = Path(__file__).resolve().parent
HQ_ROOT = CHATS_DIR.parent


def detect_name(md_file: Path, fallback: str) -> str:
    if not md_file.exists():
        return fallback
    txt = md_file.read_text(encoding="utf-8", errors="replace")
    m = re.search(r"\*\*Name:\*\*\s*([^\r\n*(]+)", txt)
    if m:
        val = m.group(1).strip()
        if val and not val.startswith("["):
            return val
    return fallback


def detect_conv_id(tpath: Path) -> str:
    """Ermittelt die conversation_id aus .../<uuid>/.system_generated/logs/transcript*.jsonl."""
    parts = tpath.resolve().parts
    for i, part in enumerate(parts):
        if part == ".system_generated" and i > 0:
            return parts[i - 1]
    return ""


def clean_user_content(raw: str) -> str:
    m = re.search(r"<USER_REQUEST>\s*(.*?)\s*</USER_REQUEST>", raw, re.DOTALL)
    text = m.group(1) if m else raw
    text = re.sub(r"<ADDITIONAL_METADATA>.*?</ADDITIONAL_METADATA>", "", text, flags=re.DOTALL)
    return text.strip()


def parse_transcript(path: Path) -> list[dict]:
    """Gruppiert alle sichtbaren User-Inputs und finalen Assistenten-Antworten in Turns."""
    turns: list[dict] = []
    current: dict | None = None

    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        if not line.strip():
            continue
        try:
            obj = json.loads(line)
        except Exception:
            continue

        otype = obj.get("type")
        if otype == "USER_INPUT" and obj.get("source") == "USER_EXPLICIT":
            text = clean_user_content(str(obj.get("content", "")))
            if not text:
                continue
            if current is not None:
                turns.append(current)
            ts = str(obj.get("created_at", ""))[:16].replace("T", " ")
            current = {"timestamp": ts, "user": text, "assistant": []}
        elif otype == "PLANNER_RESPONSE" and obj.get("content"):
            text = str(obj.get("content", "")).strip()
            if text and current is not None:
                current["assistant"].append(text)

    if current is not None:
        turns.append(current)
    return turns


def first_line_preview(text: str, max_len: int = 80) -> str:
    line = next((l.strip() for l in text.splitlines() if l.strip()), "")
    line = re.sub(r"\s+", " ", line)
    return (line[: max_len - 1] + "…") if len(line) > max_len else line


def parse_frontmatter(path: Path) -> dict:
    try:
        head = path.read_text(encoding="utf-8", errors="replace")[:3000]
    except Exception:
        return {}
    m = re.match(r"^---\s*\r?\n(.*?)\r?\n---", head, re.DOTALL)
    if not m:
        return {}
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


def find_existing_by_conv_id(conv_id: str, chats_dir: Path = CHATS_DIR) -> Path | None:
    if not conv_id:
        return None
    for md in chats_dir.rglob("*.md"):
        if md.name.startswith("_") or md.name.lower() == "readme.md":
            continue
        meta = parse_frontmatter(md)
        if str(meta.get("conversation_id", "")).strip() == conv_id:
            return md
    return None


def build_markdown(
    turns: list[dict],
    *,
    date_str: str,
    updated_str: str,
    topic: str,
    project: str,
    title: str,
    tags_list: list[str],
    summary_points: list[str],
    conv_id: str,
    modus: str,
    user_name: str,
    ai_name: str,
) -> str:
    # Zwei-Pass-Aufbau für exakte Zeilennummern-Sprungmarken
    header_top = [
        "---",
        f"datum: {date_str}",
    ]
    if updated_str and updated_str != date_str:
        header_top.append(f"aktualisiert: {updated_str}")
    header_top.extend([
        f"themenkreis: {topic}",
        f"projekt: {project.strip() or '-'}",
        f"titel: {title}",
        f"stichworte: [{', '.join(tags_list)}]",
        f"turns: {len(turns)}",
        f"modus: {modus}",
    ])
    if conv_id:
        header_top.append(f"conversation_id: {conv_id}")
    header_top.extend([
        "---",
        "",
        f"# 💬 {title}",
        "",
        "## ⚡ Kurzfassung (LLM-Schnellscan)",
    ])
    if summary_points:
        header_top.extend([f"- {p}" for p in summary_points])
    else:
        header_top.append("- *(Automatischer 0-Token-Export – noch ohne LLM-Kurzfassung)*")

    header_top.extend(["", "## 🧭 Themen-Abschnitte (Sprungmarken mit Zeilennummern)"])

    toc_placeholder_count = len(turns)
    body_start_line = len(header_top) + toc_placeholder_count + 5 + 1  # 1-basiert

    toc_lines: list[str] = []
    body_lines: list[str] = ["", "---", "", "## 📜 Vollständiges Dialog-Protokoll (100 % Wortlaut)", ""]

    current_line = body_start_line
    for idx, t in enumerate(turns, start=1):
        preview = first_line_preview(t["user"])
        toc_lines.append(f"- **Turn {idx}** *(Zeile {current_line})*: {preview}")

        block = [
            f"### Turn {idx} ({t['timestamp']})",
            "",
            f"#### 👤 {user_name}",
            t["user"],
            "",
            f"#### ✨ {ai_name}",
            "\n\n".join(t["assistant"]) if t["assistant"] else "*(keine Textantwort)*",
            "",
            "---",
            "",
        ]
        body_lines.extend(block)
        current_line += sum(item.count("\n") + 1 for item in block)

    return "\n".join(header_top + toc_lines + body_lines).rstrip() + "\n"


def export_chat(
    transcript_path: Path,
    *,
    slug: str,
    title: str,
    topic: str = "Recherche",
    project: str = "-",
    tags: list[str] | None = None,
    summary_points: list[str] | None = None,
    date_str: str = "",
    conv_id: str = "",
    modus: str = "hybrid-verbatim",
    exclude_last: bool = False,
    out_file_override: Path | None = None,
    rebuild_index: bool = True,
) -> tuple[Path, int, int]:
    if not transcript_path.exists():
        raise FileNotFoundError(f"Transkript nicht gefunden: {transcript_path}")

    turns = parse_transcript(transcript_path)
    if exclude_last and turns:
        turns = turns[:-1]

    if not turns:
        raise ValueError(f"Keine auswertbaren Turns in {transcript_path}")

    conv_id = conv_id.strip() or detect_conv_id(transcript_path)
    first_ts = turns[0].get("timestamp", "")[:10]
    last_ts = turns[-1].get("timestamp", "")[:10]
    date_str = date_str.strip() or (first_ts if re.match(r"^\d{4}-\d{2}-\d{2}$", first_ts) else datetime.now().strftime("%Y-%m-%d"))
    updated_str = last_ts if re.match(r"^\d{4}-\d{2}-\d{2}$", last_ts) else date_str

    user_name = detect_name(HQ_ROOT / "USER.md", "USER")
    ai_name = detect_name(HQ_ROOT / "SOUL.md", "KI")

    if out_file_override is not None:
        out_file = out_file_override
        out_file.parent.mkdir(parents=True, exist_ok=True)
    else:
        month_dir = CHATS_DIR / date_str[:7]
        month_dir.mkdir(parents=True, exist_ok=True)
        safe_slug = re.sub(r"[^a-zA-Z0-9_-]+", "-", slug.strip().lower()).strip("-") or "chat"
        out_file = month_dir / f"{date_str}_{safe_slug}.md"

    # Duplikat-Schutz: bestehende Datei mit gleicher conversation_id sauber ersetzen
    existing = find_existing_by_conv_id(conv_id)
    if existing is not None and existing.resolve() != out_file.resolve():
        existing.unlink()

    full_text = build_markdown(
        turns,
        date_str=date_str,
        updated_str=updated_str,
        topic=topic,
        project=project,
        title=title,
        tags_list=tags or [],
        summary_points=summary_points or [],
        conv_id=conv_id,
        modus=modus,
        user_name=user_name,
        ai_name=ai_name,
    )
    out_file.write_text(full_text, encoding="utf-8")

    if rebuild_index:
        rebuild_script = CHATS_DIR / "_rebuild_index.py"
        if rebuild_script.exists():
            subprocess.run([sys.executable, str(rebuild_script)], check=False)

    return out_file, len(turns), full_text.count("\n") + 1


def main() -> None:
    ap = argparse.ArgumentParser(description="Exportiert ein Antigravity-Transkript als Hybrid-Chat-Protokoll.")
    ap.add_argument("--transcript", required=True, help="Pfad zu transcript_full.jsonl oder transcript.jsonl")
    ap.add_argument("--slug", required=True, help="Kurzer Dateiname-Slug (z. B. aufbau-projekt-hq)")
    ap.add_argument("--title", required=True, help="Titel des Chats")
    ap.add_argument("--topic", default="Recherche", help="Themenkreis (z. B. Technik, Recherche, Alltag)")
    ap.add_argument("--project", default="-", help="Optionaler Projektname aus PROJEKTE/ (oder kommagetrennt)")
    ap.add_argument("--tags", default="", help="Kommagetrennte Stichworte")
    ap.add_argument("--summary", default="", help="Kurzfassung (Punkte getrennt durch |)")
    ap.add_argument("--date", default="", help="Datum YYYY-MM-DD (leer = Datum des ersten Turns)")
    ap.add_argument("--conv-id", default="", help="Optionale conversation_id (sonst auto-erkannt)")
    ap.add_argument("--exclude-last", action="store_true", help="Letzten offenen Turn (Export-Befehl selbst) weglassen")
    ap.add_argument("--skip-index", action="store_true", help="Index-Rebuild überspringen")
    args = ap.parse_args()

    tags_list = [t.strip() for t in args.tags.split(",") if t.strip()]
    summary_points = [s.strip() for s in args.summary.split("|") if s.strip()]

    try:
        out_file, n_turns, n_lines = export_chat(
            Path(args.transcript),
            slug=args.slug,
            title=args.title,
            topic=args.topic,
            project=args.project,
            tags=tags_list,
            summary_points=summary_points,
            date_str=args.date,
            conv_id=args.conv_id,
            modus="hybrid-verbatim",
            exclude_last=args.exclude_last,
            rebuild_index=not args.skip_index,
        )
    except Exception as exc:
        print(f"FEHLER: {exc}", file=sys.stderr)
        sys.exit(1)

    print(f"OK: {out_file} erstellt ({n_turns} Turns, {n_lines} Zeilen).")


if __name__ == "__main__":
    main()
