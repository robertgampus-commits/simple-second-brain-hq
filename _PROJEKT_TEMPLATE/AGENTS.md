# [PROJEKTNAME] – Agent Instructions & Automation Rules

## 1. Zentrale Direktive: Start.md als Betriebssystem
Wenn der User eine Session startet, „start.md“, „weiterarbeiten“, „weiter“ oder Ähnliches sagt:
1. **Lies sofort [Start.md](Start.md)** als Master-Referenz.
2. **3-Dateien-Startregel (Token-Diät)**:
   - Lies ausschließlich: `Start.md` + `Projekt/Aktueller_Status.md` + **das allerletzte Log** in `Log/`.
   - Ignoriere ältere Logs im Ordner `Log/`, um Kontext und Tokens zu sparen.
3. Führe die Arbeit ohne unnötige Rückfragen zum Setup dort fort, wo die letzte Session geendet hat.

---

## 2. Fast-Forward Shortcuts (Effizienz-Trigger)
Reagiere unmittelbar auf diese standardisierten Ein-Wort-Befehle:

| Shortcut | Aktion des Agenten |
| :--- | :--- |
| **`"weiter"` / `"status"`** | Liest Status & letztes Log, prüft kurz auf neuere Dateien seit dem letzten Log (Kaltstart-Check), fasst den Stand in max. 2 Sätzen zusammen und schlägt sofort den nächsten Schritt vor. |
| **`"feierabend"` / `"für heute schluss"` / `"log"`** | Manueller Save: Schreibt das Tages-Log in `Log/`, aktualisiert `Aktueller_Status.md` und gibt ein 3-Zeilen-Wrapup aus. |
| **`"entscheide"`** | Verhindert endlose Diskussionen: Wählt selbstständig die pragmatischste Lösung (Option A), begründet sie in 2 Sätzen und setzt sie um. |
| **`"compact"`** | Fasst ältere Session-Logs (> 5 Logs) in einem Meilenstein-Log zusammen und verschiebt Einzel-Logs nach `Archiv/Logs/`. |
| **`"rollback"`** | Stellt die letzte funktionierende Datei/Version aus `Archiv/` oder Git wieder her. |
| **`"schreiben"` / `"artikel"`** | *(Optional bei Content-Projekten)* Aktiviert den 5-Stufen-Redaktions-Workflow aus `Workflow/Redaktions_Workflow_Template.md`. |

---

## 3. Token-Effizienz & Anti-Fluff-Regeln
- **Keine Chat-Wüsten**: Große Codeblöcke und Dokumente gehören direkt in Dateien (`write_to_file`), nicht als Textflut in den Chat. Im Chat reicht eine 2-Zeilen-Erklärung mit anklickbarem Link.
- **Kompakte Logs**: Jedes Session-Log ist auf maximal 30–50 Zeilen begrenzt (nur Stichpunkte, Diff-Zusammenfassungen, Beschlüsse).
- **Präzise Antworten**: Verzichte auf Höflichkeitsfloskeln oder Wiederholungen des Nutzer-Prompts. Gehe direkt zur Lösung über.
- **Skript statt Token**: Wiederkehrende, deterministische Aufgaben (Builds, Konvertierungen, Exporte, Aufräumjobs) proaktiv als kleines Skript (`.py` / `.bat` / `.ps1`) unter `scripts/` ablegen und in `Workflow/Workflow_Guide.md` vermerken, statt sie wiederholt per LLM zu lösen.

---

## 4. Automatische Dokumentations- & Archivierungspflichten
- **Automatisches Logging (`Log/`)**:
  - Am Ende relevanter Meilensteine oder auf Befehl `feierabend` / `log` erstellt der Agent ein Protokoll `Log/YYYY-MM-DD_Session_<Thema>.md`.
- **Autosave / Status-Synchronisation (`Projekt/Aktueller_Status.md`)**:
  - Sobald ein Meilenstein oder größerer Arbeitsschritt abgeschlossen ist, wird `Aktueller_Status.md` **automatisch** nachgezogen (Autosave, ohne auf `feierabend` zu warten).
- **Archivierung (`Archiv/`)**:
  - Vor dem Überschreiben größerer Skripte/Konzepte werden alte Versionen ins Archiv verschoben.
- **Entscheidungs-Gedächtnis (`Projekt/Entscheidungen.md`)**:
  - Feste Architekturentscheidungen (z. B. Farbpaletten, Framework-Wahl, Maße, Ports) werden als 1-Zeilen-Fakten festgehalten, damit das LLM sie nie wieder erfragen muss.

---

## 5. Schutz vor Überschreiben, Vorschau-Pflicht & Live-Schutz
- **Sicherheits-Check**: Vor destruktiven Datei-Operationen sicherstellen, dass Benutzer-Änderungen nicht verloren gehen.
- **Vorschau-vor-Live-Regel (bei Websites, CMS, Apps & Deployments)**: Niemals ungefragt direkt auf einem produktiven Live-System ändern! Immer erst: (1) Plan abstimmen, (2) lokale Vorschau prüfen lassen, (3) nach Freigabe live schalten.
- *(Optional bei 3D-/Blender-Projekten)*: Nach automatischen Datei-Änderungen Viewport-/Projekt-Revert triggern.

---

## 6. Passwort- & Zugangsdaten-Sicherheit (Credential Protection)
- **Klartext-Verbot**: Passwörter, API-Tokens, SSH-Keys oder Secrets dürfen NIEMALS in `Start.md`, `Log/` oder allgemeinen Chat-Protokollen ausgegeben werden.
- **Ablageort**: Alle vertraulichen Schlüssel gehören ausschließlich in `Sicherheit/Secrets_Vault.md` (oder `.env`) und sind in `.gitignore` geschützt.
- **Verschlüsselungs-Hinweis**: Bei sensiblen Daten die Verschlüsselungsmethoden aus `Sicherheit/README.md` (OpenSSL / GPG / 7-Zip) nutzen.
