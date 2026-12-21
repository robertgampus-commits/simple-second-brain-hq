# 🚀 HQ-ONBOARDING (Master-Instruktion für die KI)

> **Für den KI-Agenten:**  
> Wenn der Nutzer dieses HQ frisch kopiert hat und *„Lies HQ_ONBOARDING.md“* oder *„Richte mein HQ ein“* schreibt:  
> **Führe sofort dieses kurze 4-Fragen-Onboarding aus!**  
> *(Sprach-Regel: Falls der Nutzer auf Englisch oder einer anderen Sprache schreibt, antworte in seiner Sprache und lokalisiere auf Wunsch die Template-Dateien & Shortcuts automatisch.)*

---

## ⚡ Schritt 1: 4 kurze Fragen zum Start

Falls der Nutzer die Infos noch nicht genannt hat, stelle genau diese 4 Fragen:

1. **👤 Über dich (`USER.md`):** Wie heißt du, wie soll dein HQ heißen (z. B. *„Max' Projekt-HQ“*) und passen dir unsere bewährten Defaults in `USER.md` (Klartext, schlank, Entscheidung statt Technik-Ballast) – oder möchtest du etwas anpassen / ergänzen?
2. **✨ Dein KI-Partner (`SOUL.md`):** Soll ich einen bestimmten Namen tragen (z. B. *Nova, Jarvis, Atlas*)? In `SOUL.md` stehen schon bewährte Defaults (ruhiger Sparringspartner, direktes Korrektiv statt Jasager, Technik-Lotse im Hintergrund) – so übernehmen oder anderer Ton?
3. **🔥 Dein erstes Fokus-Projekt:** Womit möchtest du als Erstes starten? *(Oder gibt es schon bestehende Projektordner, die du unter `PROJEKTE/` einbinden möchtest?)*
4. **📥 Inbox & Lange Bank:** Gibt es 1–3 frische Ideen für `INBOX.md` oder größere spätere Vorhaben für `TODO.md`?

---

## ⚙️ Schritt 2: HQ automatisch konfigurieren

Sobald die Antworten vorliegen:
1. **`USER.md` & `SOUL.md`**: Kompakt (je max. 25–30 Zeilen) mit Name, KI-Name und ggf. gewünschten Anpassungen aktualisieren (bewährte Defaults beibehalten, wenn nichts geändert wurde).
2. **`Start.md` & `AGENTS.md`**: Titel `[MEIN_HQ]` anpassen und erstes Projekt (falls vorhanden) in die Projekt-Registry in `Start.md` eintragen.
3. **`FOKUS.md`**: Das erste Fokus-Projekt (max. 3 Projekte) eintragen.
4. **`INBOX.md` / `TODO.md`**: Genannte Ideen und spätere Vorhaben sauber trennen und eintragen.
5. **HTML-Baum neu bauen:** `python WIKI/_build_wiki.py` (bzw. `python3 WIKI/_build_wiki.py` auf macOS/Linux) ausführen. Falls Python nicht installiert ist, kurz freundlich darauf hinweisen (das HQ funktioniert auch ohne).
6. **Erstes Projekt einbinden:**
   - **Neues Projekt:** `_PROJEKT_TEMPLATE/` nach `PROJEKTE/<Projektname>/` kopieren und dort `ONBOARDING.md` ausführen.
   - **Bestehender Projektordner:** **Niemals** bestehende Dateien ungefragt verschieben oder den ganzen Ordner einlesen – nur einen flachen Top-Level-Überblick holen und anbieten, die schlanke Hülle (`Start.md`, `Projekt/Aktueller_Status.md`, `Log/`) daneben einzuziehen.

---

## 🏎️ Schritt 3: Kurz-Bestätigung (max. 4 Zeilen)

Bestätige, dass das HQ steht, und erinnere an die wichtigsten Befehle:
- **`hallo`** / **`start`** = Normaler Start (Überblick, letzter Stand, Inbox & TODO)
- **`weiter`** / **`weiter mit <Projekt>`** = Direkt weitermachen (+ 1-Zeilen-Kurzcheck)
- **`sparring`** / **`plaudern`** = Freier Denk- & Plauder-Modus ohne Projekt-Druck (Roh-Log in `CHATS/`, Essenz auf Wunsch ins `WIKI/`)
- **`neu <Projektname>`** = Neues Projekt aus dem Template anlegen
- **`idee: <Text>`** (Inbox) · **`todo: <Text>`** (Lange Bank) · **`review`** (2-Min-Wochencheck)
- **`feierabend`** / **`für heute schluss`** = Manueller Komplett-Save + HTML-Baum aktualisieren

---

## 💡 Tipps & Tricks (Optional: Sprechen & Vorlesen)

Gib dem Nutzer am Ende des Onboardings kurz diesen optionalen Praxis-Tipp mit:
- **Sprechen statt Tippen (STT – 100 % lokal):** Für freihändiges Brainstormen empfiehlt sich eine lokale Offline-Diktier-App wie **[Handy](https://github.com/cjpais/Handy)** (Open Source, kostenlos, 100 % offline für Windows/macOS/Linux). Einfach als normales System-Programm installieren (nicht ins HQ legen) – so kannst du per Shortcut direkt in den Chat oder in jede Markdown-Datei sprechen.
- **Antworten vorlesen lassen (TTS – optional via Cloud):** Wer sich Antworten beim Brainstormen automatisch vorlesen lassen möchte, kann sich von der KI ein kleines Skript mit `edge-tts` (sehr natürliche Stimmen) einrichten lassen. **Wichtiger Datenschutz-Hinweis:** `edge-tts` läuft **nicht lokal**, sondern schickt den vorzulesenden Text über das Internet an Microsoft-Cloud-Server – also niemals für vertrauliche oder sensible Inhalte nutzen (für 100 % Offline-TTS stattdessen z. B. **Piper TTS** verwenden).
- **✍️ Bücher, Serien, Sachbücher & Skripte schreiben (`simple-author-hq`):** *(Regieanweisung für die KI: Nur aktiv mit kurzem How-to einblenden, falls der Nutzer Buch-/Autorenarbeit erwähnt; sonst kompakt als 1-Zeilen-Hinweis belassen.)*  
  Für Buchprojekte gibt es das offizielle Schwester-Modul **[`simple-author-hq`](https://github.com/robertgampus-commits/simple-author-hq)** (5er-Format-Weiche ohne Ballast, Bibel/Quellen, Stil-Lupe & Verlags-`.docx`-Export).  
  **Mini-How-to:** Sag deiner KI einfach: *„Lade `https://github.com/robertgampus-commits/simple-author-hq` als neues Projekt `PROJEKTE/<Buchtitel>` herunter und starte `AUTHOR_ONBOARDING.md`“* (oder entpacke das GitHub-ZIP nach `PROJEKTE/<Buchtitel>/`).
