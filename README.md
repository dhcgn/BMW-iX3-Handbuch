# BMW iX3 – Betriebsanleitung als Obsidian-Vault

> Hinweis: Dieses Vault ist nur für den privaten Gebrauch gedacht, idealerweise für die persönliche Nutzung in Obsidian oder KI-Agenten.
> DIES IST KEINE OFFIZIELLE BMW-DOKUMENTATION.
> Privates Projekt ohne Verbindung zur BMW AG. Ziel ist, die Betriebsanleitung für KI lesbar zu machen.

Die Betriebsanleitung des BMW iX3 (Online-Version, Sach-Nr. 01405B73D18, Stand VI/25) als verlinktes Obsidian-Vault

## Öffnen

Obsidian → *Ordner als Vault öffnen* → diesen Ordner wählen. Einstieg ist [`00 Start.md`](00%20Start.md).
Für [`Kapitel.base`](Kapitel.base) wird Obsidian 1.9 oder neuer benötigt (Core-Plugin *Bases*).

## Aufbau

| Pfad | Inhalt |
| --- | --- |
| [`00 Start.md`](00%20Start.md) | Titelbild, Begrüßung, Inhaltsverzeichnis |
| `01 Hinweise/` … `06 Nachschlagen/` | 43 Kapitel als Notizen, je Teil eine Übersichtsnotiz (z. B. `03 Bedienung/03 Bedienung.md`) |
| [`06 Nachschlagen/Alles von A bis Z.md`](06%20Nachschlagen/Alles%20von%20A%20bis%20Z.md) | Stichwortverzeichnis, jeder Eintrag verlinkt |
| [`Sammlungen/Warn- und Sicherheitshinweise.md`](Sammlungen/Warn-%20und%20Sicherheitshinweise.md) | Alle 309 Warn- und Hinweiskästen, eingebettet aus den Kapiteln |
| [`Übersicht.canvas`](%C3%9Cbersicht.canvas) | Teile und Kapitel als Canvas |
| [`Kapitel.base`](Kapitel.base) | Tabelle aller Kapitel (alle, nach Teil, nach Anzahl Warnhinweise) |
| `Bilder/`, `Bilder/Symbole/` | 616 Abbildungen und Bedien-Symbole (`S042-1.jpg` = Seite 42, Bild 1) |

## Was wie umgesetzt ist

| Im PDF | Im Vault |
| --- | --- |
| „siehe Seite 163“ | Link auf die passende Überschrift: `[[Fahren#Durchfahren von Wasser\|Seite 163]]` (464 Verweise) |
| Gleichnamige Unterüberschriften | Verschachtelter Anker: `[[Note#Abschnitt#Unterabschnitt]]` |
| GEFAHR / WARNUNG / HINWEIS | Callouts `[!danger]` / `[!warning]` / `[!info]` mit Block-ID (`^warnung-3`) |
| Seitenzahlen | Property `seite_von`/`seite_bis`, `pdf`-Link auf die Originalseite (die PDF ist nicht im Repo enthalten), unsichtbare Kommentare `%% S. 275 %%` |
| Abbildung mit nummerierter Legende | Bild-Embed mit Breite (`![[S042-1.jpg\|800]]`) + Liste `- **1** …` |
| Symbole im Text | Kleine Inline-Embeds (`![[Symbol-648.png\|36]]`) |
| Tabellen | Markdown-Tabellen |
| Kapitelnavigation | Einklappbares Inhalts-Callout oben, Navigationszeile unten, Properties `vorher`/`nachher` |

Properties je Kapitel: `teil`, `kapitel`, `seite_von`, `seite_bis`, `pdf`, `warnhinweise`, `hinweise`, `tags` (`bmw-ix3/kapitel`, `bmw-ix3/<teil>`).

Nicht übernommen: das vorangestellte Inhaltsverzeichnis von manualslib, die Rückseite mit Barcode und die Werbeseite zur Driver's Guide App.

## Website

Bei jedem Push auf `main` baut [`.github/workflows/deploy.yml`](.github/workflows/deploy.yml) mit [Kiln](https://github.com/otaleghani/kiln) eine statische Website und veröffentlicht sie unter https://dhcgn.github.io/BMW-iX3-Handbuch/.

## Hinweis

Dieses Vault ist nur für den privaten Gebrauch gedacht. Nach Software-Updates des Fahrzeugs ist die Integrierte Betriebsanleitung im Fahrzeug aktueller.
