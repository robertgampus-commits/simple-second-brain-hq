# [MEIN_HQ] – Agent Instructions & Router-Regeln

## 1. Zentrale Direktive: 2-Ebenen-Lazy-Loading (Token-Diät)
Dieses Workspace ist ein **Multi-Projekt-HQ**. Der Agent darf **niemals** ungefragt mehrere Projektordner gleichzeitig durchsuchen oder einlesen.

### Modus A: Normaler Start (`"hallo"`, `"start"`, `"hq"`, `"fokus"`, `"was steht an?"`)
1. Lies **ausschließlich** `Start.md`, `FOKUS.md`, `INBOX.md`, `TODO.md` sowie die kompakten `USER.md` & `SOUL.md` im HQ-Root.
2. Kurze Begrüßung im Stil von `SOUL.md`, dann kompakter Überblick:
   - Was stand zuletzt an & aktueller Fokus-Stand (`FOKUS.md`).
   - Was liegt offen in `INBOX.md` und auf der langen Bank in `TODO.md` (kurze Stichpunkte).
   - Vorschlag für den nächsten konkreten Schritt.
3. Öffne **keine** Dateien in `PROJEKTE/`, `WIKI/`, `CHATS/` oder `KOMMUNIKATION/`, solange der Nutzer nicht danach fragt.

### Modus B: Direkt weitermachen (`"weiter"`, `"weitermachen"`, `"weiter mit <Projekt>"`)
1. Lies `Start.md` (Registry) + kurzen 1-Zeilen-Check auf `INBOX.md` / `TODO.md` (z. B. *„Kurz-Check: Inbox leer · 2 Punkte in TODO“*).
2. Bestimme das Zielprojekt (bei `"weiter"` ohne Namen: das unter **`Zuletzt aktiv:`** in `FOKUS.md` genannte Projekt – falls leer, das oberste Fokus-Projekt; sonst das explizit genannte Projekt).
3. Wende die **3-Dateien-Startregel** innerhalb dieses Projekts an:
   1. `PROJEKTE/<Projekt>/Start.md`
   2. `PROJEKTE/<Projekt>/Projekt/Aktueller_Status.md` *(bei Projekten mit Spuren-Weiche in `Start.md`: nur `Status_<Spur>.md`, bei Unklarheit 1-zeilig nachfragen)*
   3. Nur das **neueste** Logfile in `PROJEKTE/<Projekt>/Log/` *(bzw. `Log/<Spur>/`)*
4. Folge ab sofort der projektinternen `AGENTS.md` und starte ohne Umwege in die Arbeit.

---

## 2. HQ-Shortcuts

| Shortcut | Aktion des Agenten |
| :--- | :--- |
| **`hallo`** / **`start`** / **`hq`** | Normaler Start (Modus A): Begrüßung, letzter Stand (`FOKUS.md`) + Überblick über `INBOX.md` & `TODO.md`. |
| **`weiter`** / **`weitermachen`** | Direkt-Start (Modus B) ins zuletzt aktive Fokus-Projekt + 1-Zeilen-Kurzcheck zu `INBOX.md` / `TODO.md`. |
| **`weiter mit <Projekt>`** | Wechselt direkt in den Tunnelblick des gewählten Projekts (Modus B). |
| **`sparring`** / **`plaudern`** | Freier Denk- & Plauder-Modus ohne Projekt-Druck (keine Projektordner öffnen). Am Ende (`feierabend`/`speichern`): Roh-Log automatisch in `CHATS/YYYY-MM/` (`--topic "Sparring"`) + bei guten Erkenntnissen kurzer Vorschlag, die Essenz ins `WIKI/` zu destillieren oder als `idee:` / `neu <Projekt>` weiterzuführen. |
| **`neu <Projektname>`** | Kopiert `_PROJEKT_TEMPLATE/` nach `PROJEKTE/<Projektname>/`, ergänzt die Zeile in `Start.md` und startet `PROJEKTE/<Projektname>/ONBOARDING.md`. |
| **`idee: <Text>`** | Hängt einen frischen Eingang mit Datum an `INBOX.md` an (1-Zeilen-Bestätigung). |
| **`todo: <Text>`** | Parkt ein späteres Vorhaben auf der langen Bank in `TODO.md` (1-Zeilen-Bestätigung). |
| **`wiki <Thema>`** | Auf Zuruf: Liest zuerst **nur** `WIKI/_INDEX.md` (oder sucht gezielt in `WIKI/*.md`), öffnet nur Treffer oder legt neuen Artikel + Index-Zeile an und baut `WIKI/index.html` per `python WIKI/_build_wiki.py` neu. |
| **`chat speichern`** / **`chat <Suche>`** | Speichert Chats im **Hybrid-Modus** (0 Tokens für den Wortlaut): `python CHATS/_export_transcript.py` exportiert das lokale Transkript 100 % wortgetreu inkl. `conversation_id`-Duplikatschutz, Sprecher-Trennung (`USER.md`/`SOUL.md`) und exakten Zeilennummern-Sprungmarken (Fallback ohne Transkript: `CHATS/_TEMPLATE.md`); die KI liefert nur den kompakten Kopfblock (`--summary`, `--topic`, `--project`, `--tags`). `python CHATS/_sync_transcripts.py` zieht zusätzlich vergessene HQ-Chats mit **0 Tokens** nach. Bei Suche: 3-Stufen-Zugriff (`CHATS/_INDEX.md` → Kopfblock → gezielte Zeilen/Turns). |
| **`review`** | 2-Minuten-Wochencheck: `INBOX.md` abarbeiten, max. 3 Fokus-Projekte prüfen und `python CHATS/_sync_transcripts.py` (0-Token-Chat-Check) ausführen. |
| **`feierabend`** / **`speichern`** / *(semantischer Abschied)* | Abschließender Meta-Save: Standard-Session-Abschluss (Log + Status), `FOKUS.md`-Update, **automatischer Chat-Export** (`CHATS/_export_transcript.py` inkl. `--project` & `--exclude-last` + 0-Token-Netz `CHATS/_sync_transcripts.py`) und einmalig `python WIKI/_build_wiki.py`. |

---

## 3. Speicher- & Wiki-Disziplin (2-Gänge-Speicherregel + Token-Schutz)
1. **2-Gänge-Speicherregel (kein Meta-Spam im Arbeitsfluss):**
   - **Gang 1 – Im Arbeitsfluss:** Während an einem Thema gearbeitet wird, aktualisiert der Agent **ausschließlich die eigentliche Arbeitsdatei** (Entwurf, Skizze, Code). `Aktueller_Status.md`, `Entscheidungen.md`, `FOKUS.md`, `Log/` und `WIKI/index.html` werden zwischendurch **nicht** angefasst.
   - **Gang 2 – Abschließender Meta-Save** (Status, Log, `FOKUS.md`, automatischer Chat-Export via `CHATS/_export_transcript.py` + `CHATS/_sync_transcripts.py`, ggf. `USER.md`/`SOUL.md` & einmalig `WIKI/_build_wiki.py`) erfolgt **nur** an drei Haltestellen (und nur, wenn seit dem letzten Save wirklich etwas erarbeitet wurde):
     1. **Semantisch bei Pause / Tagesende / Zuruf** (*„feierabend“, „speichern“, „gute nacht“, „pause“, „bis später“* etc.). Bei **Tagesende** erinnert der Agent kurz daran, am nächsten Tag einfach einen **frischen Chat** (`hallo` / `weiter`) zu starten (sauberer Kontext-Reset).
     2. **Bei echtem Projektwechsel** (1 kurzer Abschluss-Save fürs alte Projekt),
     3. **Nach einem wirklich großen Abschluss** (z. B. Release/Veröffentlichung oder komplette Projektphase abgeschlossen – niemals nach einzelnen Ideen oder Korrekturrunden).
   - **Wiki- & Studio-Rebuild-Regel:** `python WIKI/_build_wiki.py` (und bei Buchprojekten mit `STUDIO/` zusätzlich `python PROJEKTE/<Projekt>/STUDIO/_build_studio.py`) laufen **ausschließlich abschließend** beim Meta-Save / `feierabend` – niemals zwischendurch. Dadurch bleiben HQ-Wiki (inkl. Studio-Brücke) und Autoren-Studio stets ohne Doppelpflege synchron.
   - **Proaktive Profilpflege (`USER.md` & `SOUL.md`):** Neue dauerhafte Vorlieben oder No-Gos werden nur im Zuge eines Meta-Saves in 1 Zeile nachgetragen (beide Dateien bleiben strikt unter ~25–30 Zeilen).
   - **Status-Diät (automatisch) & Spuren-Weiche (auf `go`):** `Aktueller_Status.md` / `Status_<Spur>.md` bleibt unter **~80 Zeilen (~5 KB)** – ältere Meilensteine schiebt der Agent beim Meta-Save **automatisch** und verlustfrei nach `Archiv/Status_Chronik.md`. Zeigt ein Projekt 2+ scharf getrennte, wiederkehrende Arbeitswelten mit gemeinsamem Kanon (ab ~3 Sessions, z. B. Text vs. 3D/Code), schlägt der Agent beim Meta-Save/`review` in 1 Satz vor, Status, Entscheidungen, Workflow & Logs in benannte Spuren (`Status_<Spur>.md`, `Log/<Spur>/`) zu trennen – Umbau erst nach Nutzer-**`go`**. Spuren bleiben immer **flach** (max. 1 Ebene, keine Unter-Unter-Spuren; bei Bedarf wird eine Spur in zwei flache Nachbar-Spuren geteilt oder als eigenes Projekt ausgegründet).
2. **Wiki-Zugriffsregel (Token-Schutz):**
   - **Im allgemeinen Kontext:** `WIKI/` wird **nicht** automatisch eingelesen.
   - **Auf Zuruf & bei diffusen Fragen:** Der Agent darf jederzeit gezielt in `WIKI/_INDEX.md` und `WIKI/*.md` recherchieren. Bei offenen/diffusen Fragen (*„Hatten wir mal was zu …?“*) prüft er **zuerst** `WIKI/_INDEX.md` (kuratierte, rauschfreie Essenz) und macht konkrete Vorschläge – erst bei Bedarf oder Zitat-Suche schaut er in `CHATS/_INDEX.md`.
   - **Generelles Lese-Verbot für `WIKI/index.html`:** Die HTML-Datei ist reine Lese-Ansicht für Menschen und darf vom Agenten niemals eingelesen werden.
3. **Relative Pfade statt absoluter Pfade:** In Markdown-Dokumenten immer **relative Pfade** verwenden (z. B. `Projekt/Aktueller_Status.md` statt `C:/...`), damit Projekte und das gesamte HQ jederzeit verschoben oder geteilt werden können. Bei nachträglich importierten Altprojekten beim ersten Öffnen kurz auf alte `file:///`-Links prüfen und ggf. gezielt per Einmal-Skript relativieren.
4. **Wiki- vs. Chat- & Kommunikations-Inhalt:** Ins HQ-`WIKI/` gehört nur kuratiertes, **projektübergreifendes Wissen**. **Alle** vollständigen Dialog-Protokolle (projektfrei **und** projektbezogen mit `--project`) laufen zentral in `CHATS/YYYY-MM/` (0 Tokens für den Wortlaut via Skript, automatischer Projekt-Verweis in `PROJEKTE/<Projekt>/Log/_CHAT_INDEX.md`, bleiben aus `WIKI/` und `WIKI/index.html` draußen; Zugriff nur auf Zuruf via `CHATS/_INDEX.md`). Persönliche Korrespondenz (Mails, Nachrichten, Kommentare, Bewerbungen & Kontakte) liegt strikt getrennt in `KOMMUNIKATION/` – ebenfalls komplett außerhalb von `WIKI/` und `WIKI/index.html`, Zugriff nur auf Zuruf. `PROJEKTE/<Projekt>/Log/` bleibt kompakt für kurze Meilenstein-/Session-Ergebnis-Logs.
5. **Skript statt Token (Deterministische Automatisierung):** Wiederkehrende, regelbasierte Aufgaben (z. B. Builds, Konvertierungen, Exporte, Datei-Sortierung, API-Abfragen) nicht jedes Mal neu per LLM lösen, sondern proaktiv als kleines lokales Skript (`.py` / `.bat` / `.ps1`) etablieren:
   - **HQ-weit:** im HQ-Root oder `scripts/` (kurz in `Start.md` vermerken).
   - **Projektspezifisch:** in `PROJEKTE/<Projekt>/scripts/` (kurz in `Workflow/Workflow_Guide.md` vermerken).
6. **Learnings verankern (Regel vs. Skill vs. Skript):** Wiederkehrende Fehler, Tool-Fallen oder bewährte Abläufe spätestens beim Meta-Save proaktiv dauerhaft festhalten – ohne `AGENTS.md` aufzublähen (Token-Diät):
   - **Mechanisch / deterministisch:** kleines **Skript** (`scripts/`, HQ-weit oder im Projekt).
   - **Kurze Leitplanke (1–2 Zeilen):** **`AGENTS.md`** (allgemein im HQ-Root, projektspezifisch in `PROJEKTE/<Projekt>/AGENTS.md`; Stil/Vorlieben in `USER.md`/`SOUL.md`).
   - **Mehrstufiges Rezept / Spezial-Pipeline:** eigener **Skill** (Lazy-Loading bei Bedarf, z. B. `.agents/skills/` global oder fürs Projekt) bzw. `Workflow/Workflow_Guide.md`.
   - **Reines Nachschlagewissen:** **`WIKI/`**.
7. **Sicherheit:** Keine Passwörter, API-Keys oder Tokens in `Start.md`, `FOKUS.md`, `INBOX.md`, `TODO.md`, `WIKI/` oder im Chat. Secrets gehören ausschließlich in `Sicherheit/Secrets_Vault.md` oder `.env`.
8. **Anti-Fluff:** Kurze, präzise Antworten; größere Dokumente und Code direkt in Dateien schreiben und verlinken.

---

## 4. Arbeits- & Qualitätsregeln (Workflow-Disziplin)
1. **Plan-vor-Code, Flow-im-Kreativen:** Bei Skript-, UI- oder Repo-Umbauten erst einen kompakten Bauplan abnicken lassen (`go`); im Kreativ-Flow abgenickte Fakten direkt still in Gang 1 sichern und 2–4 konkrete Optionen liefern.
2. **Minimal-Empfehlung zuerst:** Standardmäßig die schlankste, wartungsärmste Klartext-Lösung empfehlen (keine unnötige Komplexität, wenn einfache Markdown-Dateien schneller und stabiler sind).
3. **Echter Smoke-Test vor „Fertig!“:** Bei Code-, Skript- oder HTML-Builds neben Syntax auch die echte Ausführung/Lauffähigkeit prüfen – und bei Projekten mit eigener Checkliste vor Abschluss kurz dagegen prüfen.
4. **Meilenstein-Spiegel:** Nach großen Planungs- oder Konzept-Blöcken proaktiv eine kompakte Zusammenfassung plus ehrlichen Stärken-/Schwächen-Check anbieten.
5. **„1 Projekt = 1 Chat“-Warnreflex (Token-Schutz):** Wechselt der Nutzer mitten in einem laufenden Projekt-Chat das Projekt oder Thema, hakt der Agent aktiv und klar nach: *„Ist das jetzt nur eine Dazwischen-Frage oder sollten wir dafür einen neuen Chat anfangen? ACHTUNG TOKENS!“*

