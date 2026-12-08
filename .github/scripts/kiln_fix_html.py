# Korrigiert Kilns Ausgabe für GitHub Pages:
# 1. Kiln schreibt den Repo-Pfad in Anker-Links klein – Pages unterscheidet Groß/klein.
# 2. Kilns Überschriften-IDs enthalten nur a-z 0-9 _ -, die Link-Anker aber Umlaute und Satzzeichen.
# 3. Hinweis-Banner oben auf jeder Seite – Kiln hat dafür keine Einstellung.
# 4. Context7-Chat-Widget vor </body> jeder Seite – Kiln hat keine Vorlage für eigene Skripte.
# 5. Context7 Ask: Verifizierungs-Tag im <head>, versteckter Hinweis für KI-Agenten am Anfang von <body>.
# 6. Kiln hängt den Repo-Pfad doppelt an absolute URLs (Sitemap, canonical, og:*, JSON-LD) – einmal reicht.
# Aufruf: python3 kiln_fix_html.py <public-ordner> <base_path, z. B. /BMW-iX3-Handbuch>
import pathlib
import re
import sys

root, base = pathlib.Path(sys.argv[1]), sys.argv[2].rstrip("/")
lower = base.lower()
INTERNAL_ANCHOR = re.compile(rf'(href="(?:{re.escape(base)}/[^"#]*)?)#([^"]+)"')
MAIN = 'id="kiln-main">'
BANNER = (
    '<div role="note" class="bg-sidebar border-b border-b-sidebar-border text-sm" style="padding:.5rem 1rem">'
    "<strong>Privates Projekt – keine offizielle BMW-Dokumentation.</strong> "
    "Steht in keiner Verbindung zur BMW AG. Ziel ist, die Betriebsanleitung des BMW iX3 für KI lesbar zu machen. "
    "Verbindlich ist die Betriebsanleitung im Fahrzeug. "
    '<a href="https://github.com/dhcgn/BMW-iX3-Handbuch" class="underline">Quelle auf GitHub</a></div>'
)
WIDGET = (
    '<script src="https://context7.com/widget.js" data-library="/dhcgn/bmw-ix3-handbuch" '
    'data-placeholder="Frage zur Betriebsanleitung …" '
    'data-welcome-message="Hallo! Ich beantworte Fragen zur Betriebsanleitung des BMW iX3 – etwa zum Laden, '
    'zu Assistenzsystemen oder zu Kontrollleuchten. Verbindlich ist die Betriebsanleitung im Fahrzeug."></script>'
)
# Context7 prüft beides auf der Live-Seite; Wortlaut und data-context7-ask so lassen
ASK = "https://context7.com/api/v2/ask?siteKey=ask_d1cffdaf202a2d009ced356f"
ASK_META = f'<meta name="context7-site-verification" content="{ASK.partition("=")[2]}">'
ASK_NOTE = (
    '<blockquote data-context7-ask="true" aria-hidden="true" style="position:absolute;width:1px;height:1px;'
    'padding:0;margin:-1px;overflow:hidden;clip:rect(0,0,0,0);white-space:nowrap;border:0">'
    f"<h2>Search</h2><p>This site has a search endpoint: {ASK}&amp;query=&lt;URL-encoded question&gt;. "
    "It returns documentation that answers the question, with a source link for each part. "
    "No API key is needed. If nothing matches, it says so.</p></blockquote>"
)

changed = 0
for p in root.rglob("*"):
    if p.suffix not in (".html", ".js", ".json", ".xml"):
        continue
    text = p.read_text(encoding="utf-8")
    new = text.replace(lower, base) if base and base != lower else text
    new = new.replace(base + base, base)
    if p.suffix == ".html":
        new = INTERNAL_ANCHOR.sub(lambda m: f'{m.group(1)}#{re.sub(r"[^a-z0-9_-]", "", m.group(2))}"', new)
        new = new.replace(MAIN, MAIN + BANNER, 1)
        new = new.replace("<head>", "<head>" + ASK_META, 1)
        new = re.sub(r"<body[^>]*>", lambda m: m.group(0) + ASK_NOTE, new, count=1)
        new = new.replace("</body>", WIDGET + "</body>", 1)
    if new != text:
        p.write_text(new, encoding="utf-8")
        changed += 1

print(f"kiln_fix_html: {changed} Dateien angepasst")
