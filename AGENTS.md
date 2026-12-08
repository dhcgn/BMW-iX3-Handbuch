# AGENTS.md

Obsidian-Vault der BMW-iX3-Betriebsanleitung, generiert aus dem PDF. Privates Projekt ohne Verbindung zur BMW AG – Ziel ist, die Anleitung für KI lesbar zu machen. Aufbau und Markdown-Konventionen des Vaults: `README.md`.

## Tech Stack

- **Inhalt:** Obsidian Flavored Markdown – Wikilinks mit Überschriften-Ankern, Callouts mit Block-IDs, Properties, `.canvas`, `.base`.
- **Generator:** Python mit PyMuPDF, gestartet über `uv` (Windows, kein System-Python).
- **Website:** GitHub Actions → Kiln v0.9.5 → GitHub Pages, bei jedem Push auf `main`. Version und SHA-256 stehen fest in `.github/workflows/deploy.yml`.

## Lokal, nicht im Repo (`.gitignore`)

- `_internal/` – das Quell-PDF.
- `_skripte/convert.py` – erzeugt alle Notizen, `Kapitel.base`, `Übersicht.canvas` und `Bilder/` neu und überschreibt sie. Änderungen an generierten Dateien gehören deshalb in den Generator.
  `uv run --with pymupdf python -I _skripte/convert.py "_internal/BMW ix3 Handbuch 5af693.pdf" .`
- `_skripte/check_links.py` – prüft Wikilinks, Anker, Block-IDs und Dateien. Erwartet: 0 Fehler.
  `uv run python -I _skripte/check_links.py .`
- `_skripte/kopieren.ps1` – kopiert das Vault in die persönlichen Notizen; zuerst mit `-WhatIf` prüfen.

## Website (Kiln)

Das Repo bleibt reine Obsidian-Syntax. Kilns Lücken gleicht der Build nur in der CI-Kopie aus; neue Workarounds kommen in diese Skripte, deren Kopfkommentar jeden Schritt erklärt:

- `.github/scripts/kiln_prep.py` – vor Kiln: Callout-Embeds, Block-IDs, verschachtelte Anker, Base-Werte.
- `.github/scripts/kiln_fix_html.py` – nach Kiln: Groß/klein im Repo-Pfad, Umlaut-Anker, Hinweis-Banner.

## Stolperfallen

- `.base`: Eigenschaften in `order`, `sort` und `groupBy` ohne `note.`-Präfix schreiben, sonst findet Kiln keine Werte. Kiln zeigt nur die erste Ansicht und ignoriert `sort`.
- Kiln läuft nur im CI: Website-Änderungen nach dem Push mit `gh run watch` und an der Live-Seite prüfen. GitHub Pages unterscheidet Groß/klein in Pfaden.
- Git Bash macht aus `/BMW-iX3-Handbuch` einen Windows-Pfad – `MSYS_NO_PATHCONV=1` voranstellen.
- Das Repo ist öffentlich: versionierte Dateien enthalten nur Projektangaben, keine lokalen Pfade oder Benutzernamen.
