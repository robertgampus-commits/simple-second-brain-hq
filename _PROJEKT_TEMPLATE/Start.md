# 🧭 START: [PROJEKTNAME] – [SLOGAN / KURZBESCHREIBUNG]

> **Zentraler Projekt-Einstieg & System-Leitfaden**  
> Wenn eine neue Session beginnt oder etwas aus dem Kontext gefallen ist:  
> **"Lies Start.md und lass uns weiterarbeiten."** (Oder einfach: **`weiter`**)

---

## ⚡ Schnell-Befehle (Shortcuts)

| Befehl | Auswirkung |
| :--- | :--- |
| **`weiter`** | Sofortiger Status-Check (2 Sätze) + nächster Handlungsschritt. |
| **`feierabend`** / **`log`** | Automatischer Session-Abschluss (Log schreiben, Status aktualisieren). |
| **`entscheide`** | LLM wählt selbstständig die pragmatischste Lösung ohne lange Debatte. |
| **`rollback`** | Letzten Stand aus dem Archiv wiederherstellen. |
| **`compact`** | Ältere Logs archivieren & aufräumen. |

---

## 1. Projekt-Mission & Kernidee (System-Prompt)

- **Vision & Ziel**: [Präzise Beschreibung des Endprodukts, z. B. Spiel, Film, Web-App, Tool]
- **Der visuelle / technische Stil**: [Design-Sprache, Architekturmuster, Leitlinien]
- **Der hybride Workflow**: [Wer macht was? z. B. User macht UI/Modeling, KI macht Code, Shader, Automatisierung und Projektführung]

---

## 2. Betriebssystem des Projekts (Regeln für maximale Effizienz)

1. **3-Dateien-Startregel (Token-Diät)**:
   - Zum Session-Start liest das LLM ausschließlich `Start.md`, `Projekt/Aktueller_Status.md` und **nur das letzte Logfile**.
2. **Autonome Dokumentations-Pflege**:
   - Nach wichtigen Fortschritten oder per `feierabend` wird das Protokoll in [`Log/`](Log/) fortgeschrieben.
   - Der aktuelle Fortschritt wandert in [`Projekt/Aktueller_Status.md`](Projekt/Aktueller_Status.md).
3. **Entscheidungs-Gedächtnis**:
   - Feste Entscheidungen werden in [`Projekt/Entscheidungen.md`](Projekt/Entscheidungen.md) festgehalten, um Wiederholungsfragen zu vermeiden.
4. **Kein Datenverlust (Archiv-Prinzip)**:
   - Veraltete Versionen wandern vor dem Überschreiben in [`Archiv/`](Archiv/).
5. **Passwort- & Datensicherheit**:
   - Keine Klartext-Secrets im Chat/Log. Ablage ausschließlich in `Sicherheit/Secrets_Vault.md`.
6. **Relative Pfade (Umzugssicher)**:
   - In allen Markdown-Dokumenten nur relative Pfade verwenden (`Projekt/...` statt `C:/...`), damit das Projekt jederzeit verschoben werden kann.

---

## 3. Schnelleinstieg & Dokumenten-Verzeichnis

### 📁 Projekt-Zentrale (`Projekt/`)
- 📖 [Konzept & Vision](Projekt/Konzept_Vision.md) – Spezifikation, Dramaturgie oder Design.
- 🎯 [Aktueller Status & Meilensteine](Projekt/Aktueller_Status.md) – Was läuft gerade & was kommt als Nächstes.
- 🧠 [Entscheidungs-Gedächtnis](Projekt/Entscheidungen.md) – Unveränderliche Fakten & Architektur-Beschlüsse.

### 🛠️ Workflows & Best Practices (`Workflow/`)
- ⚙️ [Workflow-Guide](Workflow/Workflow_Guide.md) – Pipelines, Befehle, Konfigurationen und Best Practices.

### 🔐 Sicherheit & Zugangsdaten (`Sicherheit/`)
- 🛡️ [Secrets-Leitfaden](Sicherheit/README.md) – Sichere Ablage & Verschlüsselung von Keys.
- 🔑 [Secrets-Template](Sicherheit/Secrets_Vault_Template.md) – Vorlage für lokale Zugangsdaten (Git-geschützt).

### ⏳ Zeitreise-Log & Historie (`Log/`)
- 📜 [Session-Logs](Log/) – Chronologische Dokumentation aller Arbeitsschritte.

### 📦 Archiv (`Archiv/`)
- 🗄️ [Archiv-Übersicht](Archiv/README.md) – Sichere Ablage für überholte Stände.

---

## 4. Wichtigste Arbeitsdateien im Workspace

- 🚀 **Aktive Hauptdatei**: `[z. B. main.py / app.tsx / main_scene.blend]`
- ⚙️ **Konfigurationsdatei**: `[z. B. package.json / config.yaml / settings.py]`
- 📝 **Notizen / Assets**: `[Ordner oder Link]`
