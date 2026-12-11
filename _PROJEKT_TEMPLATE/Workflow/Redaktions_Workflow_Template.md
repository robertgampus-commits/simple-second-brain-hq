# 📰 Optionales Modul: 5-Stufen-Redaktions- & Artikel-Workflow

> **Wann aktivieren?** Immer dann, wenn ein Projekt regelmäßig **Artikel, Blogposts, Essays, Dokumentationen oder Social-Beiträge** produziert.  
> **Trigger-Shortcut in `Start.md` / `AGENTS.md`:** **`"schreiben"`** oder **`"artikel"`**

---

## 🔄 Die 5 Stufen im Dateisystem (`Redaktion/`)

```text
Redaktion/
├── 00_Uebersicht/    # Pipeline-Tabelle (Nr, Titel, Status, Sprache, Datum)
├── 01_Planung/       # These, Hook/Catcher, Stil-Register & Gliederung
├── 02_Entwurf/       # Schreibwerkstatt (Rohentwurf + ggf. Fremdsprache/Transkreation)
├── 03_Beitrag/       # Finalisierte Master-Dateien (MD/JSON + 16:9-Coverbild)
└── 04_Publizierung/  # Checkliste vor Live-Gang, SEO/llms.txt & Social-Teaser
```

---

## ⚡ Ablauf (Mensch + KI)

### 1. Idee & Planung (`01_Planung/`)
- **Kompromisslose 1-Satz-These** formulieren (Worum geht es im Kern?).
- **Stil-Register wählen** (z. B. *A: Essay/Feuilleton* vs. *B: Technik/Praxis*).
- **Catcher / Hook** (2–3 Sätze) + Gliederung in **4–6 klare Abschnitte**.

### 2. Rohentwurf (`02_Entwurf/`)
- Nutzer liefert Stichpunkte, Erfahrungen, Zitate oder Beispiele.
- KI erstellt den Entwurf in **klarer, bodenständiger Sprache** (strenges **Anti-Fluff-Verbot**: kein leeres Marketing- oder Berater-Geschwurbel).
- Feedback-Runde & Feinschliff.

### 3. *(Optional)* Transkreation / Zweitsprache (`02_Entwurf/`)
- Keine holprige 1:1-Übersetzung, sondern idiomatische Neuschöpfung im gewählten Register inkl. sauberem URL-Slug.

### 4. Visual & Finalisierung (`03_Beitrag/`)
- Konsistentes **Cover-Bild** (z. B. 16:9 nach fester Bild-Prompt-Formel).
- Export als finale Master-Datei (Markdown / JSON).
- **Vollständigkeits-Check:** Alle Überschriften, Unterabsätze, Quellen/Links und Abschluss-Boxen enthalten?

### 5. Vorschau & Live-Schaltung (`04_Publizierung/`)
- **Vorschau-Pflicht:** Niemals blind live schalten! Zuerst lokale Vorschau prüfen und freigeben.
- **Checkliste abhaken:** HTML-Integrität (z. B. keine kaputten Zeilenumbrüche), Sprachverknüpfung, `llms.txt` / Index aktualisieren, Social-Teaser bereitstellen.

