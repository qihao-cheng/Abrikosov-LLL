"""Normalize the project guides' titles, math and local navigation for Quartz."""
import importlib.util
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("format_markdown", ROOT / "tools/format-markdown.py")
formatter = importlib.util.module_from_spec(spec)
spec.loader.exec_module(formatter)

for file in ROOT.rglob("*.md"):
    if set(file.relative_to(ROOT).parts) & {".quartz", "latex", "build", "verification", "tools", "node_modules"} or file.name == "paper.md":
        continue
    original = file.read_text(encoding="utf-8")
    text = original
    title = re.match(r"\A# (.+)\n", text)
    if title:
        text = "---\ntitle: " + json.dumps(title[1], ensure_ascii=False) + "\n---\n" + text[title.end():]

    # A local filename is also a usable navigation link when the file exists.
    def local_link(match):
        value = match[1]
        if "\\" in value or not re.fullmatch(r"[^`\n]+(?:\.md|/)", value):
            return match[0]
        target = file.parent / value
        if target.is_dir():
            target = target / "README.md"
        if target.is_file() and target.is_relative_to(ROOT) and target != file:
            relative = target.relative_to(file.parent).as_posix() if target.is_relative_to(file.parent) else value
            return f"[{value}](<{relative}>)"
        return match[0]
    blocks = re.split(r"(?ms)(^```.*?^```[^\n]*$)", text)
    for index in range(0, len(blocks), 2):
        blocks[index] = re.sub(r"(?<!`)`([^`\n]+)`(?!`)", local_link, blocks[index])
    text = "".join(blocks)
    formatter.write(file, original, text)
    print(file.relative_to(ROOT))
