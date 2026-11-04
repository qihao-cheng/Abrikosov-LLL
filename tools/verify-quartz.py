"""Audit generated Quartz pages for math errors and broken local navigation."""
import collections
import importlib.util
import json
import re
from html import unescape
from types import SimpleNamespace
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / ".quartz/public"


def scan(text):
    # Quartz/Preact emits quoted attributes. Scan only the relevant markers;
    # constructing millions of KaTeX span nodes is unnecessary for this audit.
    errors = []
    for tag in re.findall(r'<span\b[^>]*class="katex-error"[^>]*>', text):
        title = re.search(r'\btitle="([^"]*)"', tag)
        errors.append(unescape(title[1]) if title else "Unknown KaTeX error")
    return SimpleNamespace(
        links=[unescape(link) for link in re.findall(r'\b(?:href|src)="([^"]+)"', text)],
        errors=errors, math=text.count('class="katex"'),
        proofs=text.count('data-callout="proof"'), iframes=text.count('<iframe'),
    )


def target_exists(page, link):
    url = urlsplit(link)
    if url.scheme or url.netloc or not url.path:
        return True
    pathname = unquote(url.path)
    target = OUTPUT / pathname.lstrip("/") if pathname.startswith("/") else page.parent / pathname
    return target.is_file() or Path(str(target) + ".html").is_file() or (target / "index.html").is_file()


errors, broken, pages = [], [], []
for file in sorted(OUTPUT.rglob("*.html")):
    parser = scan(file.read_text(encoding="utf-8"))
    relative = file.relative_to(OUTPUT).as_posix()
    errors.extend({"page": relative, "error": error} for error in parser.errors)
    broken.extend({"page": relative, "link": link} for link in set(parser.links) if not target_exists(file, link))
    pages.append({"page": relative, "math": parser.math, "proofs": parser.proofs, "iframes": parser.iframes})

spec = importlib.util.spec_from_file_location("formatter", ROOT / "tools/format-markdown.py")
formatter = importlib.util.module_from_spec(spec)
spec.loader.exec_module(formatter)
conversion = json.loads((ROOT / ".quartz/markdown-backup/conversion-report.json").read_text(encoding="utf-8"))
dollar_math = re.compile(r"(?<![\\$])\$\$(.*?)\$\$|(?<![\\$])\$(?!\$)(.*?)(?<!\\)\$(?!\$)", re.S)
math_changes = []
for record in conversion:
    source = (ROOT / ".quartz/markdown-backup" / record["path"]).read_text(encoding="utf-8")
    current = (ROOT / record["path"]).read_text(encoding="utf-8")
    current = re.sub(r"\A---\n.*?\n---\n", "", current, flags=re.S)
    current = re.sub(r"(?m)^> ?", "", current)
    extract = lambda pattern, text: collections.Counter(next(x for x in m.groups() if x is not None).strip() for m in pattern.finditer(text))
    if extract(formatter.MATH, source) != extract(dollar_math, current):
        math_changes.append(record["path"])

report = {"pages": pages, "katex_errors": errors, "broken_local_links": broken,
          "source_math_changes": math_changes, "source_math_preserved": sum(r["math_spans_preserved"] for r in conversion),
          "entry_page": (OUTPUT / "index.html").is_file()}
(ROOT / ".quartz/render-audit.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(json.dumps({"pages": len(pages), "math": sum(p["math"] for p in pages),
                  "proofs": sum(p["proofs"] for p in pages), "katex_errors": len(errors),
                  "broken_local_links": len(broken), "source_math_changes": math_changes,
                  "source_math_preserved": report["source_math_preserved"], "entry_page": report["entry_page"]}, ensure_ascii=False))
print("Math error groups:", json.dumps(collections.Counter(e["error"] for e in errors), ensure_ascii=False))
print("Broken links:", json.dumps(broken[:12], ensure_ascii=False))
