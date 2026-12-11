# 🚀 HQ-ONBOARDING (Master-Instruktion für die KI)

> **Für den KI-Agenten:**  
> Wenn der Nutzer dieses HQ frisch kopiert hat und *„Lies HQ_ONBOARDING.md“* oder *„Richte mein HQ ein“* schreibt:  
> **Führe sofort dieses kurze 4-Fragen-Onboarding aus!**

---

## ⚡ Schritt 1: 4 kurze Fragen zum Start

Falls der Nutzer die Infos noch nicht genannt hat, stelle genau diese 4 Fragen:

1. **👤 Über dich (`USER.md`):** Wie heißt du, wie soll dein HQ heißen (z. B. *„Max' Projekt-HQ“*) und wie arbeitest du am liebsten (z. B. direkt & knapp, welche No-Gos)?
2. **✨ Dein KI-Partner (`SOUL.md`):** Soll ich einen bestimmten Namen tragen und welchen Ton wünschst du dir (z. B. ruhiger Sparringspartner, direkt auf Augenhöhe, ein Hauch Humor – kein Rollenspiel-Kitsch)?
3. **🔥 Dein erstes Fokus-Projekt:** Womit möchtest du als Erstes starten? (Oder gibt es schon bestehende Projektordner, die nach `PROJEKTE/` sollen?)
4. **📥 Inbox & Lange Bank:** Gibt es 1–3 frische Ideen für `INBOX.md` oder größere spätere Vorhaben für `TODO.md`?

---

## ⚙️ Schritt 2: HQ automatisch konfigurieren

Sobald die Antworten vorliegen:
1. **`USER.md` & `SOUL.md`**: Kompakt (je max. 25–30 Zeilen) mit Name, Vorlieben, KI-Name und Haltung befüllen.
2. **`Start.md`**: Titel anpassen und erstes Projekt (falls vorhanden) in die Projekt-Registry eintragen.
3. **`FOKUS.md`**: Das erste Fokus-Projekt (max. 3 Projekte) eintragen.
4. **`INBOX.md` / `TODO.md`**: Genannte Ideen und spätere Vorhaben sauber trennen und eintragen.
5. **HTML-Baum neu bauen:** `python WIKI/_build_wiki.py` ausführen.
6. **Falls direkt ein neues Projekt starten soll:** `_PROJEKT_TEMPLATE/` nach `PROJEKTE/<Projektname>/` kopieren und dort `_PROJEKT_TEMPLATE/ONBOARDING.md` ausführen.

---

## 🏎️ Schritt 3: Kurz-Bestätigung (max. 4 Zeilen)

Bestätige, dass das HQ steht, und erinnere an die wichtigsten Befehle:
- **`hallo`** / **`start`** = Normaler Start (Überblick, letzter Stand, Inbox & TODO)
- **`weiter`** / **`weiter mit <Projekt>`** = Direkt weitermachen (+ 1-Zeilen-Kurzcheck)
- **`neu <Projektname>`** = Neues Projekt aus dem Template anlegen
- **`idee: <Text>`** (Inbox) · **`todo: <Text>`** (Lange Bank) · **`review`** (2-Min-Wochencheck)
- **`feierabend`** / **`für heute schluss`** = Manueller Komplett-Save + HTML-Baum aktualisieren

---

## 💡 Tipps & Tricks (Optional: Sprechen & Vorlesen)

Gib dem Nutzer am Ende des Onboardings kurz diesen optionalen Praxis-Tipp mit:
- **Sprechen statt Tippen (STT – 100 % lokal):** Für freihändiges Brainstormen empfiehlt sich eine lokale Offline-Diktier-App wie **[Handy](https://github.com/cjpais/Handy)** (Open Source, kostenlos, 100 % offline für Windows/macOS/Linux). Einfach als normales System-Programm installieren (nicht ins HQ legen) – so kannst du per Shortcut direkt in den Chat oder in jede Markdown-Datei sprechen.
- **Antworten vorlesen lassen (TTS – optional via Cloud):** Wer sich Antworten beim Brainstormen automatisch vorlesen lassen möchte, kann sich von der KI ein kleines Skript mit `edge-tts` (sehr natürliche Stimmen) einrichten lassen. **Wichtiger Datenschutz-Hinweis:** `edge-tts` läuft **nicht lokal**, sondern schickt den vorzulesenden Text über das Internet an Microsoft-Cloud-Server – also niemals für vertrauliche oder sensible Inhalte nutzen (für 100 % Offline-TTS stattdessen z. B. **Piper TTS** verwenden).
