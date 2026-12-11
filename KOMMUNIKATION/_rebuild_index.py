#!/usr/bin/env python3
"""
0-Token Index- & Kreuzverlinkungs-Generator für KOMMUNIKATION/.

Single Source of Truth:
  - Jeder Vorgang in Mails/, Nachrichten/, Kommentare/ oder Bewerbungen/
    trägt oben seinen 4-Zeilen-Kopf (Datum, Kontakt, Bereich, Status).
  - Dieses Skript aktualisiert automatisch (0 Tokens):
      1. Die Verlaufstabelle in jeder verlinkten Kontakt-Datei (Kontakte/*.md)
      2. Die Tabellen "Offene Vorgänge" & "Wichtige Kontakte" in KOMMUNIKATION/_INDEX.md

Alles außerhalb der <!-- AUTO:...:START/END --> Marker bleibt 100 % unberührt.
"""

from __future__ import annotations
import os
import re
from pathlib import Path

KOM_DIR = Path(__file__).resolve().parent
KONTAKTE_DIR = KOM_DIR / "Kontakte"
INDEX_FILE = KOM_DIR / "_INDEX.md"
BEREICH_DIRS = ["Mails", "Nachrichten", "Kommentare", "Bewerbungen"]

RE_FIELD = re.compile(r"^\s*-\s*\*\*([^*:]+):\*\*\s*(.+?)\s*$")
RE_LINK = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")


def rel_posix(target: Path, start_dir: Path) -> str:
    return Path(os.path.relpath(target, start_dir)).as_posix()


def extract_title(text: str, fallback: str) -> str:
    for line in text.splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return fallback


def parse_vorgang(path: Path, default_bereich: str) -> dict:
    text = path.read_text(encoding="utf-8", errors="replace")
    title = extract_title(text, path.stem.replace("_", " "))
    fields: dict[str, str] = {}
    for line in text.splitlines()[:25]:
        m = RE_FIELD.match(line)
        if m:
            fields[m.group(1).strip().lower()] = m.group(2).strip()

    datum = fields.get("datum", "")
    if not datum:
        dm = re.match(r"^(\d{4}-\d{2}-\d{2})", path.name)
        datum = dm.group(1) if dm else "—"

    bereich = fields.get("bereich", default_bereich)
    status = fields.get("status", "Offen")
    kontakt_raw = fields.get("kontakt", "")

    contact_paths: list[Path] = []
    contact_labels: list[tuple[str, Path]] = []
    for label, target in RE_LINK.findall(kontakt_raw):
        clean = target.split("#")[0].replace("%20", " ").strip()
        if clean.startswith(("http://", "https://", "mailto:")):
            continue
        resolved = (path.parent / clean).resolve()
        if resolved.exists() and KONTAKTE_DIR.resolve() in resolved.parents:
            contact_paths.append(resolved)
            contact_labels.append((label.strip(), resolved))

    return {
        "path": path.resolve(),
        "title": title,
        "datum": datum,
        "bereich": bereich,
        "status": status,
        "contact_paths": contact_paths,
        "contact_labels": contact_labels,
    }


def parse_kontakt(path: Path) -> dict:
    text = path.read_text(encoding="utf-8", errors="replace")
    title = extract_title(text, path.stem.replace("_", " "))
    typ = "—"
    for line in text.splitlines()[:20]:
        m = RE_FIELD.match(line)
        if m and m.group(1).strip().lower() == "typ":
            typ = m.group(2).strip()
            break

    notiz = "—"
    in_notiz = False
    for line in text.splitlines():
        if line.strip().startswith("## ") and "Kurznotiz" in line:
            in_notiz = True
            continue
        if in_notiz:
            s = line.strip()
            if s.startswith("## ") or s == "---":
                break
            if s and not (s.startswith("*(") and s.endswith(")*")):
                notiz = s
                break

    return {
        "path": path.resolve(),
        "title": title,
        "typ": typ,
        "notiz": notiz,
    }


def replace_auto_block(text: str, marker_name: str, new_body: str, fallback_heading: str | None = None) -> str:
    start_tag = f"<!-- AUTO:{marker_name}:START -->"
    end_tag = f"<!-- AUTO:{marker_name}:END -->"
    block = f"{start_tag}\n{new_body.strip()}\n{end_tag}"

    pattern = re.compile(
        re.escape(start_tag) + r".*?" + re.escape(end_tag),
        re.DOTALL,
    )
    if pattern.search(text):
        return pattern.sub(lambda _: block, text, count=1)

    if fallback_heading and fallback_heading in text:
        idx = text.index(fallback_heading) + len(fallback_heading)
        rest = text[idx:]
        next_sec = re.search(r"\r?\n---\r?\n|\r?\n## ", rest)
        if next_sec:
            tail = rest[next_sec.start():]
        else:
            tail = "\n"
        return text[:idx] + "\n\n" + block + tail

    return text.rstrip() + "\n\n" + block + "\n"


def build_verlauf_table(vorgaenge: list[dict], kontakt_dir: Path) -> str:
    lines = [
        "| Datum | Bereich | Thema | Status | Datei |",
        "| :--- | :--- | :--- | :--- | :--- |",
    ]
    if not vorgaenge:
        lines.append("| *(noch keine Vorgänge)* | | | | |")
    else:
        for v in vorgaenge:
            rel = rel_posix(v["path"], kontakt_dir)
            label = f"{v['datum']} {v['title']}" if v["datum"] != "—" else v["title"]
            if len(label) > 55:
                label = label[:52].rstrip() + "..."
            lines.append(
                f"| {v['datum']} | {v['bereich']} | {v['title']} | {v['status']} | [{label}]({rel}) |"
            )
    return "\n".join(lines)


def build_index_vorgaenge(vorgaenge: list[dict]) -> str:
    offen = [v for v in vorgaenge if not v["status"].lower().startswith("erledigt")]
    erledigt = [v for v in vorgaenge if v["status"].lower().startswith("erledigt")]

    def render_rows(items: list[dict]) -> list[str]:
        rows = [
            "| Datum | Bereich | Kontakt / Thema | Status | Datei |",
            "| :--- | :--- | :--- | :--- | :--- |",
        ]
        if not items:
            rows.append("| *(leer)* | | | | |")
            return rows
        for v in items:
            rel = rel_posix(v["path"], KOM_DIR)
            if v["contact_labels"]:
                c_links = " / ".join(
                    f"[{lbl}]({rel_posix(cp, KOM_DIR)})" for lbl, cp in v["contact_labels"]
                )
                thema_cell = f"{c_links} – {v['title']}"
            else:
                thema_cell = v["title"]
            rows.append(
                f"| {v['datum']} | {v['bereich']} | {thema_cell} | {v['status']} | [{v['datum']}]({rel}) |"
            )
        return rows

    out = render_rows(offen)
    if erledigt:
        out.append("")
        out.append(f"<details><summary>✅ Erledigte Vorgänge ({len(erledigt)})</summary>")
        out.append("")
        out.extend(render_rows(erledigt))
        out.append("")
        out.append("</details>")
    return "\n".join(out)


def build_index_kontakte(kontakte: list[dict]) -> str:
    lines = [
        "| Name / Firma | Typ | Kurznotiz | Datei |",
        "| :--- | :--- | :--- | :--- |",
    ]
    if not kontakte:
        lines.append("| *(leer)* | | | |")
    else:
        for k in kontakte:
            rel = rel_posix(k["path"], KOM_DIR)
            lines.append(f"| {k['title']} | {k['typ']} | {k['notiz']} | [{k['path'].name}]({rel}) |")
    return "\n".join(lines)


def main() -> None:
    vorgaenge: list[dict] = []
    for bdir_name in BEREICH_DIRS:
        bdir = KOM_DIR / bdir_name
        if not bdir.exists():
            continue
        for md in sorted(bdir.rglob("*.md")):
            if md.name.startswith("_"):
                continue
            vorgaenge.append(parse_vorgang(md, bdir_name.rstrip("en") if bdir_name == "Nachrichten" else bdir_name))

    vorgaenge.sort(key=lambda v: (v["datum"], v["path"].name), reverse=True)

    kontakte: list[dict] = []
    updated_contacts = 0
    if KONTAKTE_DIR.exists():
        for kmd in sorted(KONTAKTE_DIR.glob("*.md"), key=lambda p: p.name.lower()):
            if kmd.name.startswith("_"):
                continue
            k_info = parse_kontakt(kmd)
            kontakte.append(k_info)

            linked = [v for v in vorgaenge if k_info["path"] in v["contact_paths"]]
            orig = kmd.read_text(encoding="utf-8", errors="replace")
            table = build_verlauf_table(linked, KONTAKTE_DIR)
            new_txt = replace_auto_block(orig, "VERLAUF", table, fallback_heading="## 🗂️ Verlauf & Korrespondenz")
            if new_txt != orig:
                kmd.write_text(new_txt, encoding="utf-8")
                updated_contacts += 1

    if INDEX_FILE.exists():
        idx_orig = INDEX_FILE.read_text(encoding="utf-8", errors="replace")
        idx_new = replace_auto_block(
            idx_orig, "VORGAENGE", build_index_vorgaenge(vorgaenge), fallback_heading="## 📌 Offene Vorgänge"
        )
        idx_new = replace_auto_block(
            idx_new, "KONTAKTE", build_index_kontakte(kontakte), fallback_heading="## 👥 Wichtige Kontakte"
        )
        if idx_new != idx_orig:
            INDEX_FILE.write_text(idx_new, encoding="utf-8")

    print(
        f"OK: {INDEX_FILE} aktualisiert ({len(vorgaenge)} Vorgänge, {len(kontakte)} Kontakte, {updated_contacts} Kontakt-Verläufe angepasst)."
    )


if __name__ == "__main__":
    main()

