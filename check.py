import pathlib, re, sys
root = pathlib.Path(__file__).parent
bad = []
for f in root.rglob("*.md"):
    for link in re.findall(r"\]\((?!http)([^)#]+)\)", f.read_text(encoding="utf-8")):
        if not (f.parent / link).exists():
            bad.append(f"{f.name}: broken link {link}")
head = (root / "SKILL.md").read_text(encoding="utf-8").split("---")[1]
desc = re.search(r'^description: "(.*)"$', head, re.M)
if not desc or len(desc.group(1)) > 1024:
    bad.append("description missing or longer than 1024")
print("\n".join(bad) or "ok")
sys.exit(bool(bad))
