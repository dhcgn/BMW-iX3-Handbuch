# Korrigiert Kilns Ausgabe für GitHub Pages:
# 1. Kiln schreibt den Repo-Pfad in Anker-Links klein – Pages unterscheidet Groß/klein.
# 2. Kilns Überschriften-IDs enthalten nur a-z 0-9 _ -, die Link-Anker aber Umlaute und Satzzeichen.
# Aufruf: python3 kiln_fix_html.py <public-ordner> <base_path, z. B. /BMW-iX3-Handbuch>
import pathlib
import re
import sys

root, base = pathlib.Path(sys.argv[1]), sys.argv[2].rstrip("/")
lower = base.lower()
INTERNAL_ANCHOR = re.compile(rf'(href="(?:{re.escape(base)}/[^"#]*)?)#([^"]+)"')

changed = 0
for p in root.rglob("*"):
    if p.suffix not in (".html", ".js", ".json", ".xml"):
        continue
    text = p.read_text(encoding="utf-8")
    new = text.replace(lower, base) if base and base != lower else text
    if p.suffix == ".html":
        new = INTERNAL_ANCHOR.sub(lambda m: f'{m.group(1)}#{re.sub(r"[^a-z0-9_-]", "", m.group(2))}"', new)
    if new != text:
        p.write_text(new, encoding="utf-8")
        changed += 1

print(f"kiln_fix_html: {changed} Dateien angepasst")
