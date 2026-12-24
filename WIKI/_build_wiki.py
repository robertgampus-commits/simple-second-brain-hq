#!/usr/bin/env python3
"""
Generischer, abhängigkeitsfreier HQ-Baum- & Wiki-Browser-Generator
(PROJEKT_HQ / PROJEKT_HQ_0815).

Erzeugt eine offline-fähige Single-File WIKI/index.html mit klassischer
Baum-/Filebrowser-Struktur:
  - HQ-Zentrale (Start.md, FOKUS.md, INBOX.md)
  - WIKI/ (projektübergreifendes Wissen)
  - PROJEKTE/ (alle Projekte als aufklappbare Äste, inkl. Doku & optionale JSON-Artikel)

Sicherheit: Ignoriert strikt Secrets_Vault.md, Sicherheit/, .env, node_modules, .git, Archiv/ usw.
"""

from __future__ import annotations
import json
import re
from datetime import datetime
from pathlib import Path

WIKI_DIR = Path(__file__).resolve().parent
HQ_ROOT = WIKI_DIR.parent
CONFIG_FILE = WIKI_DIR / "_wiki_config.json"
OUTPUT_FILE = WIKI_DIR / "index.html"

IGNORE_DIRS = {
    ".git", ".vscode", ".idea", ".gradle", ".kotlin", ".artifacts",
    "node_modules", "dist", "build", "__pycache__", "wp-admin", "wp-includes",
    "wp-content", "android", "gradle", "Sicherheit", "Archiv", "Arichiv",
    "scratch", "asset_library", "Webseite-archiv", "USB", "Vorschau", "mp3",
    "0815", "_PROJEKT_TEMPLATE",
}
IGNORE_FILES = {
    "secrets_vault.md", "secrets_vault_template.md", ".env", "license.txt",
}
MAX_FILE_BYTES = 350_000


def parse_frontmatter(text: str) -> tuple[dict, str]:
    meta: dict = {}
    body = text
    m = re.match(r"^---\s*\r?\n(.*?)\r?\n---\s*\r?\n(.*)$", text, re.DOTALL)
    if m:
        raw_meta, body = m.group(1), m.group(2)
        for line in raw_meta.splitlines():
            if ":" in line:
                k, v = line.split(":", 1)
                k, v = k.strip().lower(), v.strip()
                if v.startswith("[") and v.endswith("]"):
                    meta[k] = [x.strip().strip("'\"") for x in v[1:-1].split(",") if x.strip()]
                else:
                    meta[k] = v.strip("'\"")
    return meta, body


def extract_heading(body: str, fallback: str) -> str:
    for line in body.splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return fallback


def read_md_doc(path: Path, doc_id: str, breadcrumb: str) -> dict | None:
    if path.name.lower() in IGNORE_FILES:
        return None
    try:
        if path.stat().st_size > MAX_FILE_BYTES:
            return None
        raw = path.read_text(encoding="utf-8", errors="replace")
    except Exception:
        return None
    meta, body = parse_frontmatter(raw)
    title = meta.get("title") or extract_heading(body, path.stem.replace("_", " "))
    tags = meta.get("tags", [])
    if isinstance(tags, str):
        tags = [t.strip() for t in tags.split(",") if t.strip()]
    return {
        "id": doc_id,
        "name": path.name,
        "title": title,
        "breadcrumb": breadcrumb,
        "tags": tags,
        "content": body.strip(),
        "url": "",
    }


def read_json_article(path: Path, doc_id: str, breadcrumb: str) -> dict | None:
    try:
        if path.stat().st_size > MAX_FILE_BYTES:
            return None
        data = json.loads(path.read_text(encoding="utf-8", errors="replace"))
    except Exception:
        return None
    if not isinstance(data, dict) or not data.get("title") or "paragraphs" not in data:
        return None
    parts = []
    if data.get("catcher"):
        parts.append(f"> {data['catcher']}")
    for p in data.get("paragraphs", []):
        if isinstance(p, str) and p.strip():
            parts.append(p.strip())
    return {
        "id": doc_id,
        "name": path.name,
        "title": str(data["title"]),
        "breadcrumb": breadcrumb,
        "tags": [],
        "content": "\n\n".join(parts),
        "url": str(data.get("url", "")),
    }


def scan_folder(folder: Path, rel_prefix: str, docs: dict[str, dict], depth: int = 0, max_depth: int = 4, include_json: bool = False) -> list[dict]:
    if depth > max_depth or not folder.exists():
        return []
    children: list[dict] = []

    # 1. Dateien zuerst (Start.md / README.md bevorzugt oben)
    files = sorted(
        [p for p in folder.iterdir() if p.is_file()],
        key=lambda p: (
            0 if p.name.lower() == "start.md" else (1 if p.name.lower() == "readme.md" else 2),
            p.name.lower(),
        ),
    )
    for f in files:
        if f.name.startswith("_") or f.name.lower() in IGNORE_FILES:
            continue
        rel = f"{rel_prefix}/{f.name}"
        doc = None
        if f.suffix.lower() == ".md":
            doc = read_md_doc(f, rel, rel)
        elif include_json and f.suffix.lower() == ".json":
            doc = read_json_article(f, rel, rel)
        if doc:
            docs[rel] = doc
            children.append({
                "type": "file",
                "id": rel,
                "label": f.name if f.suffix.lower() == ".md" else doc["title"],
                "title": doc["title"],
            })

    # 2. Unterordner
    subdirs = sorted([p for p in folder.iterdir() if p.is_dir()], key=lambda p: p.name.lower())
    for d in subdirs:
        if d.name in IGNORE_DIRS or d.name.startswith("."):
            continue
        sub_include_json = include_json or ("pool" in d.name.lower() or "beitrag" in d.name.lower())
        sub_children = scan_folder(d, f"{rel_prefix}/{d.name}", docs, depth + 1, max_depth, sub_include_json)
        if sub_children:
            children.append({
                "type": "folder",
                "id": f"dir::{rel_prefix}/{d.name}",
                "label": d.name,
                "open": False,
                "children": sub_children,
            })

    return children


def build_tree() -> tuple[dict, list[dict], dict[str, dict]]:
    config = {
        "title": "PROJEKT_HQ – Explorer & Wiki",
        "subtitle": "Baumstruktur für Übersicht, Projekte & Wissen",
    }
    if CONFIG_FILE.exists():
        try:
            loaded = json.loads(CONFIG_FILE.read_text(encoding="utf-8"))
            if loaded.get("title"):
                config["title"] = loaded["title"]
            if loaded.get("subtitle"):
                config["subtitle"] = loaded["subtitle"]
        except Exception:
            pass

    docs: dict[str, dict] = {}
    tree: list[dict] = []

    # 1. HQ-Zentrale (Root-Dateien)
    hq_files = []
    for fname in ["Start.md", "FOKUS.md", "INBOX.md", "TODO.md", "USER.md", "SOUL.md", "AGENTS.md"]:
        fp = HQ_ROOT / fname
        if fp.exists():
            rel = f"HQ/{fname}"
            doc = read_md_doc(fp, rel, f"HQ / {fname}")
            if doc:
                docs[rel] = doc
                hq_files.append({"type": "file", "id": rel, "label": fname, "title": doc["title"]})
    if hq_files:
        tree.append({
            "type": "folder",
            "id": "dir::HQ",
            "label": "🧭 HQ-Zentrale",
            "open": True,
            "children": hq_files,
        })

    # 2. WIKI/
    wiki_children = scan_folder(WIKI_DIR, "WIKI", docs, depth=0, max_depth=2, include_json=False)
    tree.append({
        "type": "folder",
        "id": "dir::WIKI",
        "label": "📚 WIKI (Wissen)",
        "open": True,
        "children": wiki_children,
    })

    # 3. PROJEKTE/
    projekte_dir = HQ_ROOT / "PROJEKTE"
    if projekte_dir.exists() and projekte_dir.is_dir():
        proj_nodes = []
        for pdir in sorted([p for p in projekte_dir.iterdir() if p.is_dir()], key=lambda p: p.name.lower()):
            if pdir.name in IGNORE_DIRS or pdir.name.startswith("."):
                continue
            p_children = scan_folder(pdir, f"PROJEKTE/{pdir.name}", docs, depth=0, max_depth=4, include_json=False)
            studio_file = pdir / "STUDIO" / "index.html"
            if studio_file.exists():
                studio_href = f"../PROJEKTE/{pdir.name}/STUDIO/index.html"
                for d_id, d_obj in docs.items():
                    if d_id.startswith(f"PROJEKTE/{pdir.name}/"):
                        d_obj["studio_url"] = studio_href
                p_children.insert(0, {
                    "type": "extlink",
                    "id": f"studio::{pdir.name}",
                    "label": "🖥️ Autoren-Studio öffnen",
                    "title": f"Autoren-Studio von {pdir.name} im neuen Tab öffnen",
                    "href": studio_href,
                })
            if not p_children:
                # Leerer/reiner Code-Ordner ohne .md -> Info-Knoten anlegen, damit Projekt trotzdem im Baum erscheint
                pid = f"PROJEKTE/{pdir.name}/_info"
                docs[pid] = {
                    "id": pid,
                    "name": pdir.name,
                    "title": pdir.name,
                    "breadcrumb": f"PROJEKTE / {pdir.name}",
                    "tags": [],
                    "content": f"# {pdir.name}\n\nIn diesem Projektordner liegen aktuell noch keine Markdown-Dokumente (`Start.md` / `README.md`).\n\nSage im HQ einfach **`weiter mit {pdir.name}`**, um bei Bedarf die schlanke `0815`-Dokumentationshülle anzulegen.",
                    "url": "",
                }
                p_children = [{"type": "file", "id": pid, "label": "Übersicht", "title": pdir.name}]
            proj_nodes.append({
                "type": "folder",
                "id": f"dir::PROJEKTE/{pdir.name}",
                "label": pdir.name,
                "open": False,
                "children": p_children,
            })
        if proj_nodes:
            tree.append({
                "type": "folder",
                "id": "dir::PROJEKTE",
                "label": "📁 PROJEKTE",
                "open": True,
                "children": proj_nodes,
            })

    return config, tree, docs


HTML_TEMPLATE = r"""<!DOCTYPE html>
<html lang="de" data-theme="dark">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>__TITLE__</title>
<style>
  :root[data-theme="dark"] {
    --bg: #141413; --card: #1f1e1c; --sidebar: #191816;
    --text: #faf9f6; --muted: #a5a39d; --border: #2e2c29;
    --accent: #ec9d81; --accent-soft: rgba(236, 157, 129, 0.14);
    --code-bg: #262522;
  }
  :root[data-theme="light"] {
    --bg: #f8f7f4; --card: #ffffff; --sidebar: #f1efe9;
    --text: #1c1b18; --muted: #66635b; --border: #e2dfd7;
    --accent: #c45e3d; --accent-soft: rgba(196, 94, 61, 0.10);
    --code-bg: #f2f0ea;
  }
  * { box-sizing: border-box; }
  body {
    margin: 0; font-family: system-ui, -apple-system, Segoe UI, Roboto, sans-serif;
    background: var(--bg); color: var(--text); display: flex; min-height: 100vh;
    line-height: 1.65;
  }
  aside {
    width: 330px; min-width: 270px; background: var(--sidebar);
    border-right: 1px solid var(--border); display: flex; flex-direction: column;
    height: 100vh; position: sticky; top: 0;
  }
  .brand { padding: 16px 16px 10px; border-bottom: 1px solid var(--border); }
  .brand-top { display: flex; justify-content: space-between; align-items: center; gap: 8px; }
  .brand h1 { font-size: 1.02rem; margin: 0; color: var(--accent); }
  .brand p { font-size: 0.77rem; margin: 4px 0 0; color: var(--muted); }
  .icon-btn {
    background: var(--card); color: var(--text); border: 1px solid var(--border);
    border-radius: 7px; padding: 4px 8px; cursor: pointer; font-size: 0.78rem;
  }
  .icon-btn:hover { border-color: var(--accent); color: var(--accent); }
  .controls { padding: 10px 12px; border-bottom: 1px solid var(--border); display: flex; flex-direction: column; gap: 8px; }
  input[type="search"] {
    width: 100%; padding: 7px 10px; border-radius: 8px; border: 1px solid var(--border);
    background: var(--card); color: var(--text); font-size: 0.88rem; outline: none;
  }
  input[type="search"]:focus { border-color: var(--accent); }
  .tree-actions { display: flex; gap: 6px; }
  .tree-wrap { flex: 1; overflow-y: auto; padding: 8px 8px 24px; }
  .tree-node { user-select: none; }
  .tree-row {
    display: flex; align-items: center; gap: 6px; width: 100%;
    background: transparent; border: none; color: var(--text);
    padding: 5px 8px; border-radius: 7px; cursor: pointer;
    font-size: 0.86rem; text-align: left; line-height: 1.35;
  }
  .tree-row:hover { background: var(--card); }
  .tree-row.active { background: var(--accent-soft); color: var(--accent); font-weight: 600; }
  .tree-row.folder-row { font-weight: 600; color: var(--text); }
  .chevron { width: 14px; display: inline-block; color: var(--muted); font-size: 0.75rem; flex-shrink: 0; }
  .node-label { flex: 1; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
  .count-badge { font-size: 0.72rem; color: var(--muted); background: var(--card); padding: 1px 6px; border-radius: 999px; }
  .tree-children { padding-left: 14px; border-left: 1px dashed var(--border); margin-left: 13px; }
  main { flex: 1; padding: 32px clamp(20px, 5vw, 60px); max-width: 940px; margin: 0 auto; width: 100%; }
  .breadcrumb { display: flex; flex-wrap: wrap; gap: 6px; align-items: center; margin-bottom: 16px; font-size: 0.8rem; color: var(--muted); }
  .pill { background: var(--accent-soft); color: var(--accent); padding: 2px 9px; border-radius: 999px; font-size: 0.74rem; }
  article h1 { font-size: 1.85rem; line-height: 1.25; margin: 0 0 18px; }
  article h2 { font-size: 1.28rem; margin: 26px 0 10px; padding-bottom: 5px; border-bottom: 1px solid var(--border); color: var(--accent); }
  article h3 { font-size: 1.05rem; margin: 18px 0 8px; }
  article p { margin: 0 0 13px; }
  article ul, article ol { padding-left: 22px; margin: 0 0 13px; }
  article li { margin-bottom: 4px; }
  article blockquote {
    margin: 14px 0; padding: 11px 15px; border-left: 3px solid var(--accent);
    background: var(--card); border-radius: 0 8px 8px 0; color: var(--muted);
  }
  article code {
    background: var(--code-bg); padding: 2px 5px; border-radius: 5px;
    font-family: Consolas, ui-monospace, monospace; font-size: 0.88em;
  }
  article pre {
    background: var(--code-bg); padding: 13px 15px; border-radius: 10px;
    overflow-x: auto; border: 1px solid var(--border);
  }
  article pre code { background: none; padding: 0; }
  article table { width: 100%; border-collapse: collapse; margin: 15px 0; font-size: 0.88rem; }
  article th, article td { border: 1px solid var(--border); padding: 7px 9px; text-align: left; }
  article th { background: var(--card); color: var(--accent); }
  article a { color: var(--accent); }
  .footer-note { margin-top: 38px; padding-top: 12px; border-top: 1px solid var(--border); font-size: 0.77rem; color: var(--muted); }
  @media (max-width: 800px) {
    body { flex-direction: column; }
    aside { width: 100%; height: auto; position: static; }
    .tree-wrap { max-height: 300px; }
  }
</style>
</head>
<body>
<aside>
  <div class="brand">
    <div class="brand-top">
      <h1 id="wikiTitle"></h1>
      <button class="icon-btn" id="themeBtn" title="Design wechseln">☀️ / 🌙</button>
    </div>
    <p id="wikiSubtitle"></p>
  </div>
  <div class="controls">
    <input type="search" id="searchInput" placeholder="Im gesamten Baum suchen..." />
    <div class="tree-actions">
      <button class="icon-btn" id="expandAllBtn">▾ Alle auf</button>
      <button class="icon-btn" id="collapseAllBtn">▸ Alle zu</button>
      <button class="icon-btn" id="homeBtn">🧭 Start</button>
    </div>
  </div>
  <div class="tree-wrap" id="treeWrap"></div>
</aside>
<main>
  <div class="breadcrumb" id="breadcrumbBar"></div>
  <article id="articleView"></article>
  <div class="footer-note" id="footerNote"></div>
</main>

<script>
const DATA = __DATA_JSON__;
const openState = {};
let activeId = DATA.docs["HQ/Start.md"] ? "HQ/Start.md" : Object.keys(DATA.docs)[0] || null;
let query = "";

function initOpenState(nodes) {
  nodes.forEach(n => {
    if (n.type === "folder") {
      openState[n.id] = !!n.open;
      initOpenState(n.children || []);
    }
  });
}
initOpenState(DATA.tree);

document.getElementById("wikiTitle").textContent = DATA.title;
document.getElementById("wikiSubtitle").textContent = DATA.subtitle;
document.getElementById("footerNote").textContent =
  `Generiert am ${DATA.generated_at} · ${Object.keys(DATA.docs).length} Dokumente im Baum · Lokal & offline`;

function esc(s) {
  return String(s).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;");
}

function inlineMd(s) {
  let out = esc(s);
  out = out.replace(/`([^`]+)`/g, "<code>$1</code>");
  out = out.replace(/\*\*([^*]+)\*\*/g, "<strong>$1</strong>");
  out = out.replace(/\*([^*]+)\*/g, "<em>$1</em>");
  out = out.replace(/\[([^\]]+)\]\((https?:\/\/[^\s)]+)\)/g, '<a href="$2" target="_blank" rel="noopener">$1</a>');
  out = out.replace(/\[([^\]]+)\]\(([^)\s]+)\)/g, '<strong>$1</strong>');
  return out;
}

function renderMarkdown(md) {
  const lines = md.split(/\r?\n/);
  let html = [], inCode = false, inUl = false, inOl = false, inTable = false;
  const closeLists = () => {
    if (inUl) { html.push("</ul>"); inUl = false; }
    if (inOl) { html.push("</ol>"); inOl = false; }
    if (inTable) { html.push("</tbody></table>"); inTable = false; }
  };
  for (let i = 0; i < lines.length; i++) {
    const line = lines[i];
    if (line.trim().startsWith("```")) {
      closeLists();
      if (!inCode) { html.push("<pre><code>"); inCode = true; }
      else { html.push("</code></pre>"); inCode = false; }
      continue;
    }
    if (inCode) { html.push(esc(line) + "\n"); continue; }
    if (!line.trim()) { closeLists(); continue; }
    if (/^---+$/.test(line.trim())) { closeLists(); html.push("<hr style='border:none;border-top:1px solid var(--border);margin:20px 0;' />"); continue; }
    if (line.startsWith("### ")) { closeLists(); html.push(`<h3>${inlineMd(line.slice(4))}</h3>`); continue; }
    if (line.startsWith("## ")) { closeLists(); html.push(`<h2>${inlineMd(line.slice(3))}</h2>`); continue; }
    if (line.startsWith("# ")) { closeLists(); html.push(`<h1>${inlineMd(line.slice(2))}</h1>`); continue; }
    if (line.startsWith("> ")) { closeLists(); html.push(`<blockquote>${inlineMd(line.slice(2))}</blockquote>`); continue; }
    if (/^\s*[-*]\s+/.test(line)) {
      if (inOl) { html.push("</ol>"); inOl = false; }
      if (!inUl) { html.push("<ul>"); inUl = true; }
      html.push(`<li>${inlineMd(line.replace(/^\s*[-*]\s+/, ""))}</li>`);
      continue;
    }
    if (/^\s*\d+\.\s+/.test(line)) {
      if (inUl) { html.push("</ul>"); inUl = false; }
      if (!inOl) { html.push("<ol>"); inOl = true; }
      html.push(`<li>${inlineMd(line.replace(/^\s*\d+\.\s+/, ""))}</li>`);
      continue;
    }
    if (line.trim().startsWith("|") && line.trim().endsWith("|")) {
      const cells = line.trim().slice(1, -1).split("|").map(c => c.trim());
      if (cells.every(c => /^:?-{2,}:?$/.test(c))) continue;
      if (!inTable) {
        closeLists();
        html.push("<table><thead><tr>" + cells.map(c => `<th>${inlineMd(c)}</th>`).join("") + "</tr></thead><tbody>");
        inTable = true;
      } else {
        html.push("<tr>" + cells.map(c => `<td>${inlineMd(c)}</td>`).join("") + "</tr>");
      }
      continue;
    }
    closeLists();
    html.push(`<p>${inlineMd(line)}</p>`);
  }
  closeLists();
  if (inCode) html.push("</code></pre>");
  return html.join("\n");
}

function countFiles(node) {
  if (node.type === "file") return 1;
  if (node.type === "extlink") return 0;
  return (node.children || []).reduce((acc, c) => acc + countFiles(c), 0);
}

function filterNodes(nodes, q) {
  if (!q) return nodes;
  const out = [];
  for (const n of nodes) {
    if (n.type === "extlink") {
      if ((n.label + " " + (n.title || "")).toLowerCase().includes(q)) out.push(n);
    } else if (n.type === "file") {
      const doc = DATA.docs[n.id];
      const hay = (n.label + " " + (doc ? doc.title + " " + doc.breadcrumb + " " + doc.content : "")).toLowerCase();
      if (hay.includes(q)) out.push(n);
    } else {
      const kids = filterNodes(n.children || [], q);
      if (kids.length) out.push({ ...n, children: kids });
    }
  }
  return out;
}

function renderNodes(nodes, container) {
  nodes.forEach(n => {
    const wrap = document.createElement("div");
    wrap.className = "tree-node";
    if (n.type === "extlink") {
      const a = document.createElement("a");
      a.className = "tree-row";
      a.href = n.href;
      a.target = "_blank";
      a.rel = "noopener";
      a.style.textDecoration = "none";
      a.style.color = "var(--accent)";
      a.style.fontWeight = "600";
      a.title = n.title || n.label;
      a.innerHTML = `<span class="chevron">↗</span><span class="node-label">${esc(n.label)}</span>`;
      wrap.appendChild(a);
    } else if (n.type === "folder") {
      const isOpen = query ? true : !!openState[n.id];
      const btn = document.createElement("button");
      btn.className = "tree-row folder-row";
      btn.innerHTML = `<span class="chevron">${isOpen ? "▾" : "▸"}</span><span class="node-label">${esc(n.label)}</span><span class="count-badge">${countFiles(n)}</span>`;
      btn.onclick = () => {
        openState[n.id] = !openState[n.id];
        renderTree();
      };
      wrap.appendChild(btn);
      if (isOpen && n.children && n.children.length) {
        const sub = document.createElement("div");
        sub.className = "tree-children";
        renderNodes(n.children, sub);
        wrap.appendChild(sub);
      }
    } else {
      const btn = document.createElement("button");
      btn.className = "tree-row" + (n.id === activeId ? " active" : "");
      btn.title = n.title || n.label;
      btn.innerHTML = `<span class="chevron">📄</span><span class="node-label">${esc(n.label)}</span>`;
      btn.onclick = () => {
        activeId = n.id;
        renderTree();
        renderDoc();
      };
      wrap.appendChild(btn);
    }
    container.appendChild(wrap);
  });
}

function renderTree() {
  const wrap = document.getElementById("treeWrap");
  wrap.innerHTML = "";
  const nodes = filterNodes(DATA.tree, query.trim().toLowerCase());
  if (!nodes.length) {
    wrap.innerHTML = '<div style="padding:14px;color:var(--muted);font-size:0.85rem;">Keine Treffer im Baum.</div>';
    return;
  }
  renderNodes(nodes, wrap);
}

function renderDoc() {
  const doc = DATA.docs[activeId];
  const bar = document.getElementById("breadcrumbBar");
  const view = document.getElementById("articleView");
  if (!doc) {
    bar.innerHTML = "";
    view.innerHTML = "<p>Wähle links im Baum ein Dokument aus.</p>";
    return;
  }
  const tagsHtml = (doc.tags || []).map(t => `<span class="pill">#${esc(t)}</span>`).join("");
  const ext = doc.url ? ` · <a href="${esc(doc.url)}" target="_blank" rel="noopener">Original ↗</a>` : "";
  const studioBtn = doc.studio_url ? ` <a href="${esc(doc.studio_url)}" target="_blank" rel="noopener" class="icon-btn" style="text-decoration:none;margin-left:auto;color:var(--accent);border-color:var(--accent);">🖥️ Autoren-Studio öffnen ↗</a>` : "";
  bar.innerHTML = `<span>📍 ${esc(doc.breadcrumb)}${ext}</span>${tagsHtml}${studioBtn}`;
  const hasH1 = /^#\s+/m.test(doc.content);
  view.innerHTML = (hasH1 ? "" : `<h1>${esc(doc.title)}</h1>`) + renderMarkdown(doc.content);
}

document.getElementById("searchInput").addEventListener("input", e => {
  query = e.target.value;
  renderTree();
});
document.getElementById("expandAllBtn").addEventListener("click", () => {
  Object.keys(openState).forEach(k => openState[k] = true);
  renderTree();
});
document.getElementById("collapseAllBtn").addEventListener("click", () => {
  Object.keys(openState).forEach(k => openState[k] = false);
  openState["dir::HQ"] = true;
  renderTree();
});
document.getElementById("homeBtn").addEventListener("click", () => {
  if (DATA.docs["HQ/Start.md"]) {
    activeId = "HQ/Start.md";
    openState["dir::HQ"] = true;
    renderTree();
    renderDoc();
  }
});
document.getElementById("themeBtn").addEventListener("click", () => {
  const root = document.documentElement;
  root.dataset.theme = root.dataset.theme === "dark" ? "light" : "dark";
});

renderTree();
renderDoc();
</script>
</body>
</html>
"""


def main() -> None:
    config, tree, docs = build_tree()
    payload = {
        "title": config["title"],
        "subtitle": config["subtitle"],
        "generated_at": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "tree": tree,
        "docs": docs,
    }
    data_json = json.dumps(payload, ensure_ascii=False).replace("</script>", "<\\/script>")
    html = (
        HTML_TEMPLATE
        .replace("__TITLE__", config["title"])
        .replace("__DATA_JSON__", data_json)
    )
    OUTPUT_FILE.write_text(html, encoding="utf-8")
    print(f"OK: {OUTPUT_FILE} erstellt ({len(docs)} Dokumente im Baum).")


if __name__ == "__main__":
    main()
