# 🧠 Simple 2nd Brain & Projekt-HQ

**🌐 Language:** [English](#-english) · [Deutsch](#-deutsch)

> **The lightweight antagonist to over-engineered 2nd-brain systems.**  
> 100% plain Markdown, local folders, a **2-tier token diet** for AI agents — and a **readable offline HTML wiki** for humans. No database, no plugins, no subscription, no lock-in.

---

## 🇬🇧 English

### 💡 Why another 2nd Brain?

Most 2nd-brain and AI setups drown in their own complexity: nested databases, dozens of plugins, brittle automations — and AI agents burning thousands of tokens on every startup because they scan half your filesystem.

**Simple 2nd Brain & Projekt-HQ** flips that around:
- **Built for humans:** Everything is plain Markdown in a clean folder structure. One click (or `python WIKI/_build_wiki.py`) builds a **single-file offline HTML tree browser (`WIKI/index.html`)** with live search, breadcrumbs, and Dark/Light mode.
- **Optimized for AI agents:** Clear router rules in [`AGENTS.md`](AGENTS.md) enforce **2-tier lazy loading (token diet)**. Your agent reads only ~80 lines at HQ level, or just **3 files** when jumping into a specific project.
- **Scripts instead of tokens:** Recurring tasks (HTML wiki build, chat transcript archiving, cross-linked contact index) run as tiny zero-dependency Python standard-library scripts (**0 tokens, no `pip install`**).
- **Future-proof:** Your files stay on your disk. Works with any AI coding agent (Antigravity, Cursor, Claude Code, Codex, VS Code Copilot, etc.) and any Markdown editor (or Obsidian).

### ✨ What's Inside

| Module | What it does |
| :--- | :--- |
| **🎯 2-Tier Router (`AGENTS.md`)** | **Tier 1 (HQ):** Bird's-eye view (`Start.md`, `FOKUS.md`, `INBOX.md`, `TODO.md`). **Tier 2 (Project):** Tunnel vision using only **3 files** (`Start.md`, `Aktueller_Status.md`, latest log). |
| **👋 Hello & Goodbye Ritual** | **Start with `"hallo"`** → instant compact briefing (last state, focus, inbox, TODOs). **End with `"feierabend"` / `"good night"` / `"pause"`** → automatic clean wrap-up (status, log, focus, chat archive, HTML wiki), so you can start a **brand-new, frictionless chat** next time with a fresh context window and zero memory loss. |
| **📚 Offline HTML Tree Wiki** | `WIKI/_build_wiki.py` (or `WIKI_Aktualisieren.bat`) generates a clean browser-readable tree of your HQ, Wiki, and Projects — including an automatic **“Open Author Studio” bridge** for any `simple-author-hq` book project. Secrets are automatically excluded. |
| **⚡ Simple Chat Shortcuts** | `hallo` (overview), `weiter` (resume last project), `neu <Name>` (new project in 10s), `idee:` (inbox), `todo:` (backlog), `wiki <Topic>`, `review` (2-min weekly check), `feierabend` (full save). |
| **🛡️ 2-Gear Save Discipline** | No meta-file spam while working — status, logs, chat archive, and HTML wiki update only at real checkpoints (`feierabend`, project switch, major milestone). |
| **💬 0-Token Chat Archive (`CHATS/`)** | Full dialogues stored chronologically in `CHATS/YYYY-MM/` with speaker separation & optional project tags — cleanly separated from your curated `WIKI/`. |
| **✉️ Plaintext CRM (`KOMMUNIKATION/`)** | Personal emails, threads, and contacts outside the wiki, with 0-token automatic cross-linking. |
| **👤 `USER.md` & ✨ `SOUL.md`** | Max ~30 lines each for your working style, no-gos, and your AI partner's tone (pragmatic sparring partner instead of a yes-man). |
| **🧬 `_PROJEKT_TEMPLATE/`** | Built-in project template with a 5-question onboarding flow, decision log, and `.gitignore`-protected `Sicherheit/` folder. |

### 🧩 Official Add-on Modules
- **Writing a Novel, Series, Non-Fiction Book, Screenplay, or Stage Play?**  
  Plug in our dedicated sister blueprint **[`simple-author-hq`](https://github.com/robertgampus-commits/simple-author-hq)** directly into `PROJEKTE/<BookTitle>/` — 100% compatible with this HQ (zero-ballast 5-track onboarding, Series Bible & Canon Sync, 0-token Style Loupe, `.fountain` & publisher `.docx` export).

### 🚀 Quick Start (3 Steps)

> **Language note:** The internal template files and shortcuts are currently in **German** — your AI agent can localize them into **English (or any other language)** automatically during step 3.

1. **Get the template:** Click **“Use this template”** above (or `git clone` this repo) and name the local folder e.g. `MY_HQ`.
2. **Open with your AI agent:** Open the folder in your preferred AI IDE / agent (Antigravity, Cursor, Claude Code, VS Code, etc.).
3. **Start Onboarding:** Paste this into the chat:
   - **In English (auto-localize):**
     > **`Read HQ_ONBOARDING.md, set up my HQ, and translate the template files and shortcuts into English.`**
   - **In German (native):**
     > **`Lies HQ_ONBOARDING.md und richte mein HQ ein.`**

Your agent will ask **4 quick questions** (about you, your preferred AI style, your first focus project, and initial ideas) and configure your entire HQ including your first offline HTML wiki.

> **Requirement for helper scripts:** Python 3 (standard library only, zero external packages).

---

## 🇩🇪 Deutsch

> **Der schlanke Gegenspieler zu überzüchteten 2nd-Brain-Systemen.**  
> 100 % Klartext-Markdown, lokale Ordner, **2-Ebenen-Token-Diät** für KI-Agenten – und ein **lesbares Offline-HTML-Wiki** für Menschen. Keine Datenbank, kein Abo, kein Tool-Lock-in.

### 💡 Warum noch ein 2nd Brain?

Viele 2nd-Brain- und KI-Workflows ersticken an ihrem eigenen Overhead: verschachtelte Datenbanken, dutzende Plugins, undurchsichtige Automatisierungen – und KI-Agenten, die bei jedem Start tausende Tokens verbrennen, weil sie das halbe Dateisystem einlesen.

**Simple 2nd Brain & Projekt-HQ** dreht das um:
- **Für Menschen gebaut:** Alles liegt als normales Markdown in einer logischen Ordnerstruktur. Mit einem Doppelklick baut ein abhängigkeitsfreies Python-Skript eine **offline-fähige HTML-Baum-Ansicht (`WIKI/index.html`)** zum entspannten Stöbern, Suchen und Lesen im Browser.
- **Für KI-Agenten optimiert:** Klare Router-Regeln in [`AGENTS.md`](AGENTS.md) erzwingen **Lazy Loading (Token-Diät)**. Die KI liest beim Start nur ~80 Zeilen statt all deiner Projekte.
- **Skript statt Token:** Wiederkehrende Arbeiten (Indizes, HTML-Wiki, Chat-Export, Kreuzverlinkung) erledigen kleine lokale Python-Skripte aus der Standardbibliothek – **0 Tokens, 0 externe Dependencies**.
- **Zukunftssicher:** Deine Dateien gehören dir. Funktioniert mit jedem KI-Agenten (Antigravity, Cursor, Claude Code, Codex, VS Code Copilot …) und jedem Editor (oder optional Obsidian).

### ✨ Was drin steckt

| Baustein | Nutzen im Alltag |
| :--- | :--- |
| **🎯 2-Ebenen-Prinzip** | **Ebene 1 (HQ):** Vogelperspektive (`Start.md`, `FOKUS.md`, `INBOX.md`, `TODO.md`). **Ebene 2 (Projekt):** Tunnelblick über genau **3 Dateien** (`Start.md`, `Aktueller_Status.md`, letztes Log). |
| **👋 Begrüßungs- & Verabschiedungs-Regel** | **Mit `"hallo"` starten** → sofortiger, kompakter Überblick (letzter Stand, Fokus, Inbox & TODO). **Mit `"feierabend"` / `"gute nacht"` / `"pause"` beenden** → die KI loggt automatisch alles sauber weg (Status, Session-Log, `FOKUS.md`, Chat-Archiv, HTML-Wiki), sodass du beim nächsten Mal **friktionslos einen frischen Chat** starten kannst – sauberer Kontext-Reset ohne Gedächtnisverlust. |
| **📚 Lesbares Offline-HTML-Wiki** | `WIKI/_build_wiki.py` (oder Doppelklick auf `WIKI_Aktualisieren.bat`) erzeugt eine Single-File-HTML mit aufklappbarem Datei-Baum, Live-Suche, Breadcrumbs, Dark/Light-Mode und automatischer **„Autoren-Studio öffnen“-Brücke** für `simple-author-hq`-Buchprojekte. Secrets werden automatisch ausgeschlossen. |
| **⚡ Einfache Chat-Shortcuts** | `hallo` (Überblick), `weiter` (sofort ins letzte Projekt), `neu <Name>` (neues Projekt in 10 Sek.), `idee:` (Inbox), `todo:` (Lange Bank), `wiki <Thema>`, `review` (2-Min-Wochencheck), `feierabend` (Komplett-Save). |
| **🛡️ 2-Gänge-Speicherregel** | Kein Meta-Spam während der Arbeit – Status, Logs, Chat-Archiv und HTML-Wiki werden erst an echten Haltestellen (`feierabend`, Projektwechsel, großer Meilenstein) gesichert. |
| **💬 0-Token-Chat-Archiv (`CHATS/`)** | Vollständige Dialoge landen chronologisch in `CHATS/YYYY-MM/` (inkl. Sprecher-Trennung & optionalem Projekt-Verweis) – sauber getrennt vom kuratierten `WIKI/`. |
| **✉️ Klartext-CRM (`KOMMUNIKATION/`)** | Persönliche Mails, Vorgänge und Kontakte leben außerhalb des Wikis, mit automatischer 0-Token-Kreuzverlinkung. |
| **👤 `USER.md` & ✨ `SOUL.md`** | Je max. 25–30 Zeilen für deinen Arbeitsstil, No-Gos und die Haltung deines KI-Partners (pragmatisches Korrektiv statt Jasager). |
| **🧬 `_PROJEKT_TEMPLATE/`** | Eingebaute Vorlage für jedes neue Projekt inkl. 5-Fragen-Onboarding, Entscheidungslog und geschütztem `Sicherheit/`-Ordner. |

### 🧩 Offizielle Erweiterungs-Module
- **Du schreibst einen Roman, eine Serie, ein Sachbuch, ein Bühnenstück oder Drehbuch?**  
  Hol dir das passende Schwester-Modul **[`simple-author-hq`](https://github.com/robertgampus-commits/simple-author-hq)** direkt als Projekt nach `PROJEKTE/<Buchtitel>/` – 100 % kompatibel mit diesem HQ (ballastfreie 5er-Format-Weiche, Bibel & Kanon-Sync, 0-Token-Stil-Lupe, `.fountain` & Verlags-`.docx`-Export).

### 🚀 In 3 Schritten starten

1. **Vorlage holen:** Klicke oben auf **„Use this template“** (oder klone das Repo per `git clone`) und nenne den Ordner lokal z. B. `MEIN_HQ`.
2. **Mit KI-Agenten öffnen:** Öffne den Ordner in deiner bevorzugten KI-IDE / deinem Agenten (z. B. Antigravity, Cursor, VS Code).
3. **Onboarding starten:** Schreib einfach in den Chat:
   > **`Lies HQ_ONBOARDING.md und richte mein HQ ein.`**

Die KI stellt dir genau **4 kurze Fragen** (über dich, deinen gewünschten KI-Stil, dein erstes Projekt, erste Ideen) – danach steht dein komplettes HQ inklusive erstem HTML-Wiki.

> **Voraussetzung für die optionalen Hilfsskripte:** Nur Python 3 (Standardbibliothek, kein `pip install` nötig).

---

## 🗂️ Ordnerstruktur / Folder Structure

```text
MEIN_HQ/
├── Start.md                  # Gesamtüberblick: Projekt-Registry & Schnellbefehle
├── AGENTS.md                 # KI-Router & Token-Diät-Regeln
├── HQ_ONBOARDING.md          # 4-Fragen-Ersteinrichtung / 4-question onboarding
├── FOKUS.md                  # Maximal 3 aktive Fokus-Projekte (+ Zuletzt aktiv)
├── INBOX.md                  # Posteingang (frisch rein, zeitnah wegsortieren)
├── TODO.md                   # Lange Bank / Backlog (bewusst geparkte Vorhaben)
├── USER.md & SOUL.md         # Kompaktes Profil & KI-Charakter (je max. ~30 Zeilen)
├── WIKI_Aktualisieren.bat    # Windows-Klick-Helfer: baut WIKI/index.html still neu
├── WIKI/                     # Kuratiertes, projektübergreifendes Wissen + HTML-Baum
├── CHATS/                    # Dialog-Protokolle (Monatsordner + 0-Token-Index)
├── KOMMUNIKATION/            # Persönliche Korrespondenz & Klartext-Kontakte
├── PROJEKTE/                 # Hier leben deine einzelnen Projekte
└── _PROJEKT_TEMPLATE/        # Vorlage für `neu <Projektname>`
```

---

## 🛡️ 5 goldene Regeln / 5 Golden Rules

1. **Ein HQ von Tag 1 / One HQ from Day 1:** Alle Projekte liegen gesammelt unter `PROJEKTE/` – nie wieder verstreute Ordner.
2. **Immer relative Pfade / Relative Paths Only:** Keine absoluten Pfade (`C:\...`) in Markdown – beim Umziehen oder Teilen bricht kein einziger Link.
3. **Maximal 3 Fokus-Projekte / Max 3 Focus Projects:** Alles andere parkt entspannt in `Start.md` oder `TODO.md`.
4. **Wissen, Chats & Mails trennen / Clean Separation:** Kuratiertes Wissen → `WIKI/`, vollständige Dialoge → `CHATS/`, persönliche Korrespondenz → `KOMMUNIKATION/`.
5. **Keine Klartext-Secrets / No Plaintext Secrets:** Passwörter & API-Keys gehören ausschließlich in `Sicherheit/Secrets_Vault.md` oder `.env` (beide per `.gitignore` und HTML-Wiki-Filter geschützt).

---

## 📜 Changelog & License

- **Changelog:** [CHANGELOG.md](CHANGELOG.md) (current: v2.12)
- **License:** [MIT License](LICENSE) – free to use, adapt, and share.
