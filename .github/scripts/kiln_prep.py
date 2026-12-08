# Bereitet eine Kopie des Vaults für Kiln vor (läuft nur im CI, das Repo bleibt Obsidian-Syntax):
# 1. Block-IDs auf eigener Zeile nach Callouts entfernen – Kiln zeigt sie sonst als Text.
# 2. ![[Notiz#^id]] durch den Callout selbst ersetzen – Kiln kann Callouts nicht einbetten.
# 3. Verschachtelte Anker [[N#A#B]] auf [[N#B]] kürzen – Kiln kennt nur eine Ebene.
# 4. Kapitel.base: Kiln setzt Frontmatter roh in Zellen – teil-Link zu Text, PDF-Spalte raus (PDF nicht im Repo).
# Aufruf: python3 kiln_prep.py <vault-ordner>
import pathlib
import re
import sys

root = pathlib.Path(sys.argv[1])
notes = {p: p.read_text(encoding="utf-8") for p in root.rglob("*.md")}

CALLOUT_ID = re.compile(r"((?:^>.*\n)+)\n\^([A-Za-z0-9-]+)\n", re.M)
blocks = {}
for p, t in notes.items():
    for m in CALLOUT_ID.finditer(t):
        # Links auf Überschriften der eigenen Notiz ([[#X]]) müssen in der Sammlung auf die Quelle zeigen
        blocks[(p.stem, m.group(2))] = m.group(1).replace("[[#", f"[[{p.stem}#")
    notes[p] = CALLOUT_ID.sub(r"\1", t)


def embed(m):
    block = blocks.get((m.group(1), m.group(2)))
    return f"{block}>\n> → [[{m.group(1)}]]" if block else m.group(0)


for p, t in notes.items():
    t = re.sub(r"!\[\[([^\]#|]+)#\^([A-Za-z0-9-]+)\]\]", embed, t)
    t = re.sub(r"\[\[([^\]|#]*)#(?:[^\]|^#]*#)+([^\]|#^]+)", r"[[\1#\2", t)
    t = re.sub(r'^teil: "\[\[(.+)\]\]"$', r'teil: "\1"', t, count=1, flags=re.M)
    p.write_text(t, encoding="utf-8")

base = root / "Kapitel.base"
base.write_text(base.read_text(encoding="utf-8").replace("      - pdf\n", ""), encoding="utf-8")

print(f"kiln_prep: {len(notes)} Notizen, {len(blocks)} Callouts")
