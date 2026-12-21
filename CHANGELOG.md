# 📜 CHANGELOG – Simple 2nd Brain & Projekt-HQ

## v2.12 – Offizielles Erweiterungs-Modul: `simple-author-hq`
- **Schwester-Modul für Autoren verlinkt:** Neue Sektion *„Official Add-on Modules / Offizielle Erweiterungs-Module“* in `README.md` (EN & DE) mit Direktlink zum eigenständigen, 100 % `0815`-kompatiblen Autoren-Blueprint [`simple-author-hq`](https://github.com/robertgampus-commits/simple-author-hq).
- **Kontext-Weiche im Onboarding:** `HQ_ONBOARDING.md` (`Tipps & Tricks`) und `_PROJEKT_TEMPLATE/ONBOARDING.md` (Frage 1) weisen Autoren gezielt auf das Modul inkl. 1-Satz-How-to hin, ohne Nicht-Autoren mit Ballast zu belasten.

## v2.11 – GitHub-Release & Rebrand (`simple-second-brain-hq`)
- **Neuer Name & klare Positionierung:** Umbenennung von `PROJEKT_HQ_0815` zu **`Simple 2nd Brain & Projekt-HQ`** (`simple-second-brain-hq`) als schlanker, klarschrift-basierter Gegenspieler zu überzüchteten 2nd-Brain-Systemen.
- **GitHub-fertige `README.md` & MIT-Lizenz:** Komplett überarbeitete Startseite (Warum-Intro, Feature-Tabelle, 3-Schritte-Schnellstart, Ordnerstruktur, 5 goldene Regeln, englisches TL;DR) sowie neue `LICENSE` (MIT).

## v2.10 – Bereich `KOMMUNIKATION/` (Persönliche Korrespondenz & Klartext-Kontakte)
- **Neuer HQ-Bereich `KOMMUNIKATION/` (strikt außerhalb von `WIKI/` & `WIKI/index.html`):** Trennt persönliche Korrespondenz (`Mails/`, `Nachrichten/`, `Kommentare/`, `Bewerbungen/`) sauber von Projekten und kuratiertem Wiki-Wissen – Zugriff durch den Agenten nur auf Zuruf (Lazy-Loading).
- **Schlankes Klartext-CRM (`Kontakte/` + `_Vorlagen/` + `_rebuild_index.py`):** Flacher Kontakt-Ordner (`Vorname_Nachname.md`, `Firma_Name.md`) mit **0-Token-Kreuzverlinkung** (`python KOMMUNIKATION/_rebuild_index.py`): Status & Kontakt-Links werden nur im Vorgang gepflegt, das Skript aktualisiert automatisch alle Kontakt-Verläufe und `KOMMUNIKATION/_INDEX.md`.

## v2.9 – Bulletproof Auto-Chat-Logging (Feierabend-Export + 0-Token-Sync)
- **Automatischer Chat-Export bei `feierabend` / `speichern`:** Der abschließende Meta-Save (Gang 2) exportiert den aktuellen Chat (projektfrei **und** projektbezogen via `--project`) automatisch im Hybrid-Modus nach `CHATS/YYYY-MM/` – 0 Output-Tokens für den Wortlaut.
- **Neues 0-Token-Sicherheitsnetz (`CHATS/_sync_transcripts.py`):** Scannt lokale Antigravity-Transkripte (automatisch gefiltert auf das eigene HQ-Workspace via `HQ_ROOT.name`, ohne fest verdrahtete User-Pfade) und sichert vergessene oder weitergeführte Chats ohne LLM-Kosten. Kuratierte `hybrid-verbatim`-Kopfblöcke bleiben bei Updates erhalten.
- **Duplikat-Schutz (`conversation_id`):** `_export_transcript.py` speichert ab sofort die `conversation_id` (plus `aktualisiert:` bei mehrtägigen Chats) im Frontmatter und ersetzt bestehende Auto-Sync-Dateien derselben Session sauber statt Duplikate anzulegen.

## v2.8 – Audit-Hardening (Git-Schutz, `Zuletzt aktiv`, Link- & Skript-Fixes)
- **Root-`.gitignore` ergänzt:** Schützt `Secrets_Vault.md`, `.env`, `WIKI/index.html`, `node_modules/` und Caches automatisch ab, sobald das HQ per Git gesichert wird.
- **`Zuletzt aktiv:` in `FOKUS.md`:** Der Shortcut `"weiter"` springt ab sofort garantiert ins zuletzt bearbeitete Projekt statt blind zum ersten Eintrag.
- **Skript-Härtung:** `WIKI_Aktualisieren.bat` nutzt jetzt automatisch `py` als Windows-Fallback; `CHATS/_rebuild_index.py` räumt verwaiste `_CHAT_INDEX.md`-Dateien sauber auf.
- **Link-Fix:** Letzte 2 `file:///`-Links in `_PROJEKT_TEMPLATE/` auf relative Pfade korrigiert (Audit: 0 Broken Links, 0 `file:///`-Links).

## v2.7 – Zentrales Chat-Gedächtnis mit Projekt-Tagging & Projekt-Chat-Index
- **Optionales `projekt:`-Tag (`--project` in `_export_transcript.py`):** Alle 100-%-Dialog-Protokolle laufen zentral im HQ (`CHATS/YYYY-MM/`), können aber gezielt einem oder mehreren Projekten zugeordnet werden.
- **Automatischer Projekt-Chat-Index (`PROJEKTE/<Projekt>/Log/_CHAT_INDEX.md`):** `CHATS/_rebuild_index.py` erzeugt bei getaggten Chats automatisch einen kompakten Verweis-Index direkt im jeweiligen Projektordner (0 Tokens), während `PROJEKTE/<Projekt>/Log/` weiter autark für kurze Meilenstein-Ergebnis-Logs bleibt.

## v2.6 – CHATS/-Archiv (Vollständige Recherche- & Alltags-Dialoge, 3-Stufen-Token-Schutz)
- **Neuer Ordner `CHATS/` (getrennt vom `WIKI/`):** Ablage für projektfreie Recherchen, Fragen und Alltags-Gespräche in chronologischen Monatsordnern (`CHATS/YYYY-MM/YYYY-MM-DD_<thema>.md`).
- **Kein Detailverlust + strikte Sprecher-Trennung:** `CHATS/_TEMPLATE.md` kombiniert einen kurzen LLM-Kopfblock (Frontmatter + Kurzfassung + Turn-Sprungmarken) mit dem vollständigen, unverfälschten Dialog (`👤 USER` vs. `✨ KI`).
- **Automatischer Index (`CHATS/_rebuild_index.py` → `CHATS/_INDEX.md`):** Chronologische Tabelle + automatische Gruppierung nach Themenkreisen – 0 Tokens im Alltag, 3-Stufen-Zugriff auf Zuruf (`chat <Suche>`).
- **Hybrid-Transkript-Export (`CHATS/_export_transcript.py`):** Exportiert lokale Antigravity-Transkripte zu 100 % wortgetreu für ~0 Output-Tokens inkl. Auto-Erkennung der Sprechernamen aus `USER.md`/`SOUL.md` und exakten Zeilennummern-Sprungmarken pro Turn (LLM liefert nur den ~15-Zeilen-Kopfblock).

## v2.5 – 2-teiliges Startvorgehen, Silent-Wiki-Rebuild & Wochencheck
- **2-teiliges Startvorgehen:**
  - *Normaler Start (`hallo` / `start` / `hq`):* Begrüßung, letzter Stand (`FOKUS.md`) + kompakter Überblick über `INBOX.md` & `TODO.md`.
  - *Direkt weitermachen (`weiter` / `weitermachen`):* Sofortiger Einstieg ins aktive Fokus-Projekt + nur 1-Zeilen-Kurzcheck zu `INBOX.md` & `TODO.md`.
- **Silent Wiki-Rebuild (`WIKI_Aktualisieren.bat`):** Baut `WIKI/index.html` still im Hintergrund neu (ohne Browser-Popup, auch für Windows-Autostart geeignet).
- **2-Minuten-Wochencheck (`review`):** Kompakter Shortcut zum Leeren der Inbox und Prüfen des Fokus.
- **Regel „Skript statt Token“:** Wiederkehrende, deterministische Aufgaben werden proaktiv als lokale `.py`/`.bat`-Skripte (HQ-weit oder projektintern unter `scripts/`) etabliert statt wiederholt per LLM gelöst.

## v2.4 – USER.md & SOUL.md (Profil & Persönlichkeit, kompakt)
- **`USER.md` & `SOUL.md` im HQ-Root:** Kompakte Dateien (je max. 25–30 Zeilen) für Name, Arbeitsvorlieben, No-Gos sowie Name & Haltung des KI-Partners (ein Hauch Persönlichkeit ohne Rollenspiel-Ballast).
- **Proaktive, tokeneffiziente Pflege:** Werden nur bei Bedarf im Zuge eines Speicherns (Autosave / `feierabend`) in 1 Zeile mitaktualisiert.
- **Im HQ-Onboarding verankert:** `HQ_ONBOARDING.md` fragt jetzt direkt Name/Vorlieben (`USER.md`) und KI-Name/Tonalität (`SOUL.md`) ab.

## v2.3 – TODO-Trennung, Autosave & Wiki-Zugriffsregel
- **Klare Trennung `INBOX.md` vs. `TODO.md`:** `INBOX.md` dient als Posteingang zum zeitnahen Abarbeiten (`idee:`), `TODO.md` auf oberster HQ-Ebene als „lange Bank“ für spätere Vorhaben (`todo:`). Beide sind im HTML-Baum sichtbar.
- **Autosave + Manueller Save:** Auto-Checkpoint aktualisiert `Aktueller_Status.md` automatisch nach Meilensteinen; `"feierabend"` / `"für heute schluss"` dient als manueller Komplett-Save (inkl. HTML-Wiki-Rebuild); Kaltstart-Check bei `"weiter"`.
- **Wiki-Zugriffsregel (Token-Schutz):** Standard-Einleseverbot für `WIKI/` im allgemeinen Kontext + generelles Lese-Verbot für `WIKI/index.html`; gezielte Recherche auf Zuruf über `WIKI/_INDEX.md` und `WIKI/*.md`.

## v2.2 – Baum- & Filebrowser-Ansicht fürs ganze HQ
- **Baum-/Filebrowser-Wiki (`WIKI/index.html`):** Statt flacher Liste zeigt `WIKI/_build_wiki.py` jetzt das gesamte HQ als aufklappbaren Baum: `🧭 HQ-Zentrale` (`Start.md`, `FOKUS.md`, `INBOX.md`), `📚 WIKI` und `📁 PROJEKTE` (jedes Projekt aufklappbar mit Unterordnern, Live-Suche, Breadcrumbs, Alle-auf/zu-Buttons).
- **Eingebauter Secrets-Schutz:** `Sicherheit/`, `Secrets_Vault.md`, `.env`, `node_modules/`, `.git/` und `Archiv/` werden beim HTML-Build strikt ausgeschlossen.

## v2.1 – HTML-Wiki & Redaktions-Modul
- **Umbenennung:** `PROJEKT_0815` → `PROJEKT_HQ_0815` (macht sofort klar, dass der Blueprint ein ganzes Projekt-HQ ist).
- **Offline HTML-Wiki (`WIKI/_build_wiki.py` → `WIKI/index.html`):** Abhängigkeitsfreier Markdown-zu-HTML-Generator zum bequemen Stöbern im Browser (Doppelklick, Live-Suche, Kategorien, Dark/Light-Mode, optionale read-only Projektquellen via `WIKI/_wiki_config.json`).
- **Optionales Redaktions- & Artikel-Modul:** Bewährtes 5-Stufen-Redaktionssystem (`_PROJEKT_TEMPLATE/Workflow/Redaktions_Workflow_Template.md`) mit Shortcut `"schreiben"` / `"artikel"`.
- **Live-Schutz & Vorschau-Pflicht:** Universelle Sicherheitsregel in `_PROJEKT_TEMPLATE/AGENTS.md` (niemals ungefragt auf Live-Systemen ändern – immer erst lokale Vorschau & Freigabe).

## v2.0 – HQ-Edition (Multi-Projekt-Kommandozentrale)
- **Upgrade von Einzelprojekt-Template auf vollständiges Projekt-HQ:**
  - Neue HQ-Ebene im Root: `Start.md` (Projekt-Registry), `AGENTS.md` (2-Ebenen-Router), `HQ_ONBOARDING.md`, `FOKUS.md`, `INBOX.md`, `WIKI/_INDEX.md`, `PROJEKTE/`.
  - Bisheriges Einzelprojekt-Betriebssystem sauber nach `_PROJEKT_TEMPLATE/` verschoben (dient jetzt als eingebaute Vorlage für `neu <Projektname>`).
- **Relative Pfade als Standard:** Alle internen Template-Links von `file:///...` auf echte relative Pfade umgestellt, damit verschobene Projekte nie wieder kaputte Links haben.
- **Weitergabe-freundlich:** Neue `README.md` mit 3-Schritte-Schnellstart ergänzt.

## v1.0 – Einzelprojekt-Blueprint
- 3-Dateien-Startregel (Token-Diät), Fast-Forward Shortcuts (`weiter`, `feierabend`, `entscheide`, `compact`, `rollback`), `ONBOARDING.md`, `Sicherheit/Secrets_Vault_Template.md`, `Archiv/`.

