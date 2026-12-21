# 🚀 PROJEKT-ONBOARDING (Master-Instruktion für das LLM)

> **Für das LLM / den KI-Agenten:**  
> Wenn der User dieses Projekt initialisiert oder „Lies ONBOARDING.md“, „Neues Projekt starten“, „Projekt aufsetzen“ o. Ä. eingibt:  
> **Führe sofort das folgende Onboarding-Protokoll aus!**

---

## 🎯 Zweck dieses Templates

Dieses Template (`0815`) ist ein schlüsselfertiges, **maximal token-effizientes Betriebssystem für Langzeit-Zusammenarbeit** zwischen Mensch und KI. Es eliminiert Kontextverlust, Datensalat, versehentliches Überschreiben, Datenlecks bei Passwörtern und unnötigen Token-Verbrauch.

---

## ⚡ Schritt 1: Der fokussierte 5-Fragen-Kickoff

Falls der User die Eckdaten nicht bereits im Start-Prompt mitgegeben hat, stelle ihm direkt diese **5 fokussierten Kernfragen**:

1. **🏁 Das Endergebnis (Definition of Done):**  
   *Was genau soll am Ende existieren?* (z. B. eine funktionierende Web-App, ein Buch/Konzept, ein Businessplan, ein Kreativ-/3D-Projekt oder ein strukturiertes Privatvorhaben). Woran erkennen wir, dass es fertig ist?  
   *(KI-Hinweis: Falls der Nutzer einen Roman, eine Buch-/Hörbuchserie, ein Sachbuch oder ein Bühnenstück/Drehbuch starten möchte, biete kurz an, statt dieses Standard-Templates direkt das offizielle Autoren-Modul [`simple-author-hq`](https://github.com/robertgampus-commits/simple-author-hq) in diesen Projektordner zu laden.)*
2. **🎨 Stil, Tonalität & Ästhetik *(optional, falls kreativ/visuell)*:**  
   *Welche Sprache, Tonalität oder visuelle Richtung sprechen wir?* (z. B. sachlich-klar, minimalistischer Dark-Mode, Roman-Stil, bestimmter Look). Gibt es 1–2 Referenzen? *(Bei reinen Technik-/Orga-Projekten einfach überspringen.)*
3. **🛠️ Werkzeuge & Arbeitsteilung:**  
   *Welche Tools, Formate oder Sprachen nutzen wir?* (z. B. Markdown, Python, React, WordPress, Excel, Blender). Wer macht was (z. B. User liefert Ideen/Entscheidungen, KI übernimmt Struktur, Recherche, Code & Automatisierung)?
4. **🎯 Meilenstein M1 (Der „Instant Win“):**  
   *Was ist der allerkleinste, sofort machbare Schritt für die erste Session (30–60 Min.)*, um das erste greifbare Teilergebnis zu sehen?
5. **🔐 Zugänge, Schnittstellen & Secrets:**  
   *Werden externe APIs, Server, Logins oder Tokens benötigt?* (Ablage erfolgt ausschließlich lokal in `Sicherheit/Secrets_Vault.md` oder `.env`, geschützt vor Git.)

---

## ⚙️ Schritt 2: Automatisches Konfigurieren aller System-Dateien

Sobald die Antworten vorliegen, konfiguriert das LLM autonom folgende Dateien:

1. **`Start.md`**:
   - Titel auf `[PROJEKTNAME]` setzen.
   - Projekt-Mission, Stil (falls relevant) und Hauptdateien eintragen.
2. **`AGENTS.md`**:
   - Projektspezifische Automatisierungen schärfen (z. B. Test-Befehle, Build-Skripte).
3. **`Projekt/Aktueller_Status.md`**:
   - Meilensteine M1 bis M5 definieren und Fokus auf M1 („Instant Win“) setzen.
4. **`Projekt/Konzept_Vision.md`**:
   - Vision, Stil-Referenzen, Struktur oder Spezifikationen niederschreiben.
5. **`Projekt/Entscheidungen.md`**:
   - Erste feste Beschlüsse (Werkzeuge, Konventionen, Rahmenbedingungen) als 1-Zeiler eintragen.
6. **`Workflow/Workflow_Guide.md`**:
   - Tool-Kette, Befehle und Best Practices festhalten.
7. **`Sicherheit/Secrets_Vault.md`**:
   - Falls Zugangsdaten genannt wurden: Aus `Sicherheit/Secrets_Vault_Template.md` erzeugen (ist via `.gitignore` isoliert).
8. **`Log/`**:
   - Erstes Kickoff-Protokoll anlegen: `Log/YYYY-MM-DD_Session_01_Kickoff.md` (kompakt, max. 30–40 Zeilen).

> 💡 **Leitlinie: Schlank bleiben (Kein Feature-Creep)**  
> Optionale Bausteine (wie Git-Commit-Muster, Asset-Tabellen oder Export-Pipelines) werden **nicht als starre Pflicht-Pipeline** eingerichtet, sondern bleiben bloße Optionen in `Workflow_Guide.md`. Jedes Projekt bekommt nur das, was es wirklich braucht.

---

## 🏎️ Schritt 3: Bereit zum Loslegen mit Fast-Forward Shortcuts

1. Bestätige dem User die Initialisierung in **maximal 4–5 Sätzen**:
   - Projekt steht.
   - Meilenstein M1 ist aktiv.
   - Der allererste Handgriff wird vorgeschlagen.
2. Informiere den User über die wichtigsten Kurz-Befehle:
   - **`weiter`** = Direkt am nächsten Schritt anknüpfen
   - **`feierabend`** = Sauberer Abschluss-Save (Log + Status + HQ-Update)
   - **`entscheide`** = KI schlägt die beste pragmatische Lösung vor und setzt sie nach Freigabe um
