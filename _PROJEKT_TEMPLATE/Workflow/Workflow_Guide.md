# Etablierte Workflows & Best Practices ([PROJEKTNAME])

Dieses Dokument hält erprobte technische Abläufe und Richtlinien fest, damit Lösungen dokumentiert und jederzeit reproduzierbar bleiben.

---

## 1. Der hybride Entwicklungs-Workflow
- **Rolle des Nutzers**: [z. B. Konzeption, künstlerische Leitung, manuelles Modeling/Design, Feedback]
- **Rolle des KI-Agenten**: [z. B. Code-Architektur, Skripterstellung, Shader-Mathematik, Automatisierung, Dokumentationsführung]

---

## 2. Tool-Pipelines & Befehle
- **Entwicklungsumgebung**: [z. B. VS Code, Blender, Terminal]
- **Häufige Terminal-Befehle**:
  ```bash
  # Beispiel-Befehle (anpassen oder löschen falls nicht zutreffend)
  npm run dev
  # oder python main.py
  ```

---

## 3. Qualitäts- & Architektur-Standards
- **Code-Stil**: [z. B. PEP8, TypeScript strict, modular aufgebaut]
- **Dateibenennung**: [z. B. snake_case für Skripte, PascalCase für Komponenten]
- **Assets & Ressourcen**: [Wo liegen Texturen, 3D-Modelle oder statische Assets?]

---

## 4. Troubleshooting & Gotchas
- *Häufige Fehlerquellen & deren Lösung*:
  - **Problem**: [Bekanntes Problem]
  - **Lösung**: [Fix]

---

## 5. Optionale Bausteine (nur nach individuellem Projektbedarf)

> Diese Bausteine sind **kein Standard-Zwang**, sondern reine Vorlagen. Nur aktivieren, wenn das Projekt sie wirklich benötigt:

* **Optional: 5-Stufen-Redaktions- & Artikel-Workflow** (bei Blog-, Essay-, Doku- oder Publikationsprojekten):
  - Siehe [Redaktions_Workflow_Template.md](Redaktions_Workflow_Template.md) (Shortcut: `"schreiben"` / `"artikel"`).
* **Optional: Git-Commit-Muster** (bei Projekten mit Versionskontrolle):
  ```bash
  git add .
  git commit -m "feat(M1): [Titel des letzten Meilensteins / Logs]"
  ```
* **Optional: Visueller Asset-Katalog** (bei 3D-, Design- oder Video-Projekten):
  | Asset / Textur | Pfad / Vorschau | Status |
  | :--- | :--- | :--- |
  | `Hero_Model` | `[Link]` | Fertig |
* **Optional: Slash-Commands im Chat**:
  - `/plan` für komplexe Refactorings oder große Feature-Schritte
  - `/goal` für lange Hintergrund-Jobs oder Generierungen
