---
title: Willkommen im HQ-Wiki
category: Einstieg
tags: [Wiki, Anleitung, Markdown, HTML]
---

# Willkommen im HQ-Wiki

Dieses Wiki folgt dem Prinzip **Single Source of Truth**:

- **Du & die KI schreiben reines Markdown** (`.md`-Dateien in `WIKI/`).
- **Zum gemütlichen Lesen im Browser** erzeugt `python WIKI/_build_wiki.py` automatisch diese offline-fähige `WIKI/index.html` (mit Suche, Kategorien & Dark/Light-Mode).
- **Token-Schutz:** Die KI liest bei Bedarf zuerst nur `WIKI/_INDEX.md` und öffnet Artikel gezielt.

## Was gehört hier rein?
- Wiederverwendbare Checklisten, Code-Snippets, Tool-Tricks und Lernnotizen, die für **mehrere Projekte** nützlich sind.
- Projektspezifische Dinge bleiben immer im jeweiligen Projektordner unter `PROJEKTE/`.

## Bonus: Projekt-Ordner read-only mitlesen
In `WIKI/_wiki_config.json` kannst du unter `extra_sources` beliebige Ordner aus `PROJEKTE/` (Markdown oder Artikel-JSONs) als eigene Reiter einbinden – ganz ohne Dateien doppelt zu kopieren.

