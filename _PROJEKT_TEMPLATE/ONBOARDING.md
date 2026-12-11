# 🚀 PROJEKT-ONBOARDING (Master-Instruktion für das LLM)

> **Für das LLM / den KI-Agenten:**  
> Wenn der User dieses Repository initialisiert oder „Lies ONBOARDING.md“, „Neues Projekt starten“, „Projekt aufsetzen“ o. Ä. eingibt:  
> **Führe sofort das folgende Onboarding-Protokoll aus!**

---

## 🎯 Zweck dieses Templates

Dieses Template (`0815`) ist ein schlüsselfertiges, **maximal token-effizientes Betriebssystem für Langzeit-Zusammenarbeit** zwischen Mensch und KI. Es eliminiert Kontextverlust, Datensalat, versehentliches Überschreiben, Datenlecks bei Passwörtern und unnötigen Token-Verbrauch.

---

## ⚡ Schritt 1: Der fokussierte 5-Fragen-Kickoff

Falls der User die Eckdaten nicht bereits im Start-Prompt mitgegeben hat, stelle ihm direkt diese **5 fokussierten Kernfragen**:

1. **🏁 Das Endergebnis (Definition of Done)**:  
   *Was genau soll am Ende existieren?* (z. B. ein 3-minütiger 3D-Kurzfilm, eine funktionierende Web-App, ein spielbarer Prototyp, ein Skript). Woran erkennen wir, dass es fertig ist?
2. **🎨 Stil, Tonalität & Ästhetik**:  
   *Welche visuelle oder architektonische Sprache sprechen wir?* (z. B. Painterly 3D / Arcane-Look, Minimalistischer Dark-Mode, Modulares Clean-Code-Design). Gibt es 1–2 Referenzen?
3. **🛠️ Tech-Stack & Arbeitsteilung**:  
   *Welche Tools, Sprachen und Software nutzen wir?* (z. B. Blender 5.2, Python, Three.js, React, Godot). Wer macht was (z. B. User macht Modeling/Design, KI macht Code, Shader, Automatisierung & Projektführung)?
4. **🎯 Meilenstein M1 (Der "Instant Win")**:  
   *Was ist der allerkleinste, sofort machbare Schritt für die erste Session (30–60 Min)*, um das erste greifbare Teilergebnis zu sehen?
5. **🔐 Zugänge, Schnittstellen & Secrets**:  
   *Werden externe APIs, Server, Logins oder Tokens benötigt?* (Ablage erfolgt sicher in `Sicherheit/Secrets_Vault.md`, geschützt vor Git).

---

## ⚙️ Schritt 2: Automatisches Konfigurieren aller System-Dateien

Sobald die Antworten vorliegen, konfiguriert das LLM autonom folgende Dateien:

1. **`Start.md`**:
   - Titel auf `[PROJEKTNAME]` setzen.
   - Projekt-Mission, Ästhetik und Hauptdateien eintragen.
2. **`AGENTS.md`**:
   - Projektspezifische Automatisierungen schärfen (z. B. Test-Befehle, Live-Syncs).
3. **`Projekt/Aktueller_Status.md`**:
   - Meilensteine M1 bis M5 definieren und Fokus auf M1 („Instant Win“) setzen.
4. **`Projekt/Konzept_Vision.md`**:
   - Vision, Stil-Referenzen, Dramaturgie oder Spezifikationen niederschreiben.
5. **`Projekt/Entscheidungen.md`**:
   - Erste feste Architekturbeschlüsse (Framework, Maße, Konventionen) als 1-Zeiler eintragen.
6. **`Workflow/Workflow_Guide.md`**:
   - Tool-Kette, Hotkeys, Terminalbefehle und Best Practices festhalten.
7. **`Sicherheit/Secrets_Vault.md`**:
   - Falls Zugangsdaten genannt wurden: Aus `Sicherheit/Secrets_Vault_Template.md` erzeugen (ist via `.gitignore` isoliert).
8. **`Log/`**:
   - Erstes Kickoff-Protokoll anlegen: `Log/YYYY-MM-DD_Session_01_Kickoff.md` (kompakt, max. 30–40 Zeilen).

> 💡 **Leitlinie: Schlank bleiben (Kein Feature-Creep)**  
> Optionale Bausteine (wie Git-Commit-Muster, visuelle Asset-Tabellen oder Render-Pipelines) werden **nicht als starre Pflicht-Pipeline** eingerichtet, sondern bleiben bloße Optionen in `Workflow_Guide.md`. Jedes Projekt bekommt nur das, was es wirklich braucht.

---

## 🏎️ Schritt 3: Bereit zum Loslegen mit Fast-Forward Shortcuts

1. Bestätige dem User die Initialisierung in **maximal 4–5 Sätzen**:
   - Projekt steht.
   - Meilenstein M1 ist aktiv.
   - Der allererste Handgriff wird vorgeschlagen.
2. Informiere den User über die 1-Wort-Befehle:
   - **`weiter`** = Nächster Schritt
   - **`feierabend`** = Auto-Log & Feierabend
   - **`entscheide`** = KI wählt die beste technische Lösung
   - **`rollback`** = Letzten Stand wiederherstellen
