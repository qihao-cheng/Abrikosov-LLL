"""Convert imported TeX-in-.md to Quartz Markdown, preserving every math span.

Original files and a conversion audit are kept under .quartz/markdown-backup.
The PDFs, LaTeX exports and ingestion metadata are never modified.
"""
from __future__ import annotations

import collections
import hashlib
import json
import os
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BACKUP = ROOT / ".quartz" / "markdown-backup"
MATH = re.compile(r"\\\[(.*?)\\\]|\\\((.*?)\\\)|(?<![\\$])\$\$(.*?)\$\$|(?<![\\$])\$(?!\$)(.*?)(?<!\\)\$(?!\$)", re.S)
REPORT = []


def pandoc(text: str, source: str = "latex", target: str = "json") -> str:
    result = subprocess.run(
        ["pandoc", "--sandbox", "-f", source, "-t", target, "--wrap=none"],
        input=text, capture_output=True, encoding="utf-8", check=True,
    )
    if result.stderr.strip():
        print(result.stderr.strip())
    return result.stdout


def argument(text: str, pos: int) -> tuple[str, int]:
    """Read a balanced TeX argument, respecting escaped braces."""
    assert text[pos] == "{"
    depth, start = 1, pos + 1
    pos += 1
    while pos < len(text):
        if text[pos] == "\\":
            pos += 2
            continue
        if text[pos] == "{":
            depth += 1
        elif text[pos] == "}":
            depth -= 1
            if depth == 0:
                return text[start:pos], pos + 1
        pos += 1
    raise ValueError("Unbalanced TeX argument")


def replace_command(text: str, command: str, callback) -> str:
    pattern = re.compile(r"\\" + command + r"\*?\s*\{")
    parts, end = [], 0
    for match in pattern.finditer(text):
        if match.start() < end:
            continue
        value, stop = argument(text, match.end() - 1)
        parts.extend([text[end:match.start()], callback(value)])
        end = stop
    return "".join(parts) + text[end:]


def backup(file: Path, original: str) -> None:
    target = BACKUP / file.relative_to(ROOT)
    if not target.exists():
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(original, encoding="utf-8", newline="\n")


def write(file: Path, original: str, text: str) -> None:
    text = text.rstrip() + "\n"
    if text != original:
        backup(file, original)
        file.write_text(text, encoding="utf-8", newline="\n")


def fold_proofs(text: str) -> tuple[str, int]:
    """Only fold proofs with an explicit end marker and no intervening heading."""
    start = re.compile(r"(?m)^(?:\*\*)?(Proof(?: of [^\n.]{1,150})?)[.:](?:\*\*)?\s*")
    end = re.compile(r"\$(?:\\square|\\Box|\\blacksquare|\\qed)\$|[□∎]")
    cursor, parts, count = 0, [], 0
    for match in start.finditer(text):
        if match.start() < cursor:
            continue
        stop = end.search(text, match.end())
        if not stop:
            continue
        content = text[match.end():stop.end()]
        if re.search(r"(?m)^#{1,6} |^\*\*(?:Theorem|Lemma|Proposition|Corollary)\b|^Proof[.:]", content):
            continue
        parts.extend([text[cursor:match.start()], "> [!proof]- " + match[1] + "\n",
                      "\n".join("> " + line if line else ">" for line in content.strip().splitlines()), "\n\n"])
        cursor = stop.end()
        count += 1
    return "".join(parts) + text[cursor:], count


def convert_paper(file: Path, source: str) -> str:
    saved: dict[str, str] = {}
    kinds: dict[str, str] = {}

    def protect(value: str, kind: str) -> str:
        token = f"QUARTZKEEP{len(saved):06d}TOKEN"
        saved[token], kinds[token] = value, kind
        return token

    def mask(match: re.Match) -> str:
        values = match.groups()
        display = values[0] is not None or values[2] is not None
        value = next(v for v in values if v is not None)
        formatted = "\n\n$$\n" + value.strip() + "\n$$\n\n" if display else "$" + value.strip() + "$"
        token = protect(formatted, "math")
        return "\n\n" + token + "\n\n" if display else token

    text = MATH.sub(mask, source)
    # Keep any hand-written Markdown additions intact during the TeX parse.
    text = re.sub(r"(?ms)^```[^\n]*\n.*?^```[^\n]*", lambda m: protect(m[0], "block"), text)
    text = re.sub(r"(?m)^#{1,6} .*$", lambda m: "\n\n" + protect(m[0], "block") + "\n\n", text)
    titles, authors = [], []
    text = replace_command(text, "title", lambda value: titles.append(value.strip()) or "")
    text = replace_command(text, "author", lambda value: authors.append(value.strip()) or "")

    # These page-bottom notes have no footnote anchor in Mathpix's exports.
    text = replace_command(text, "footnotetext", lambda value: "\n\n" + protect(
        "> [!note]- Source note\n" + "\n".join("> " + line if line else ">" for line in
        pandoc(value, target="gfm+tex_math_dollars").strip().splitlines()), "note") + "\n\n")

    # Pandoc deliberately omits abstracts from a non-standalone output.
    abstracts = re.findall(r"\\begin\{abstract\}([\s\S]*?)\\end\{abstract\}", text)
    text = re.sub(r"\\begin\{abstract\}([\s\S]*?)\\end\{abstract\}", "", text)

    # Retain the original page-number contents in a collapsed source note.
    def contents(match: re.Match) -> str:
        listing = "\n".join("> - " + line.strip() for line in match[1].strip().splitlines() if line.strip())
        return "\n\n" + protect("> [!note]- Original contents · PDF page numbers\n" + listing, "contents") + "\n\n"
    text = re.sub(r"\\section\*?\{(?:Contents|CONTENTS|Table of Contents)\}([\s\S]*?)(?=\\section\*?\{|\Z)", contents, text)

    # Mathpix occasionally leaves subsection titles as plain paragraphs.
    # Only promote a short numbered title ending before the first sentence.
    text = re.sub(r"(?m)^(\d+\.\d+(?:\.\d+)?\.?) +([^\n.]{3,170})\. +(?=[A-Z])",
                  lambda m: "\n\\subsection*{" + m[1] + " " + m[2] + "}\n\n", text)
    # Separate statements/proofs that the TeX reader would otherwise join.
    text = re.sub(r"(?m)^(?=(?:Theorem|Lemma|Proposition|Corollary|Definition|Conjecture|Remark|Example|Proof)\b)", "\n", text)
    # A bracketed bibliography key following \item[] is content, not a second
    # optional item label. Some TeX readers otherwise silently discard the key.
    text = re.sub(r"\\item\[\]\s*(\[[^\]\n]*\])", lambda m: r"\item " + protect(m[1], "reference"), text)
    text = re.sub(r"\\item\[([^\]\n]+)\]", lambda m: r"\item " + protect(m[1] + " ", "label"), text)
    # Preserve figures as ordinary Markdown images with their captions.
    def figure(match: re.Match) -> str:
        body = match[1]
        images = re.findall(r"\\includegraphics(?:\[[^\]]*\])?\{([^}]+)\}", body)
        captions = []
        replace_command(body, "caption", lambda value: captions.append(value) or "")
        caption = pandoc(" ".join(captions), target="gfm+tex_math_dollars").strip() if captions else "Figure"
        if not images:
            raise ValueError(f"Figure without an image: {file}")
        # Use HTML alt text only for a short label; retain the full caption below.
        blocks = "\n\n".join(f"![Figure {i + 1}](<{url}>)" for i, url in enumerate(images))
        return "\n\n" + protect(blocks + "\n\n" + caption, "figure") + "\n\n"
    text = re.sub(r"\\begin\{figure\}([\s\S]*?)\\end\{figure\}", figure, text)

    # Render tables through Pandoc, while math tokens prevent any equation rewrite.
    document = json.loads(pandoc(text))
    raw = []
    def inspect(value):
        if isinstance(value, dict):
            if value.get("t") in ("RawInline", "RawBlock") and value["c"][0] == "latex":
                raw.append(value["c"][1])
            if value.get("t") == "Header":
                value["c"][0] = min(6, value["c"][0] + 1)
                value["c"][1] = ["", [], []]
            for child in value.values():
                inspect(child)
        elif isinstance(value, list):
            for child in value:
                inspect(child)
    inspect(document["blocks"])
    if raw:
        raise ValueError(f"Unsupported TeX in {file.relative_to(ROOT)}: {raw[:5]}")
    body = pandoc(json.dumps(document), "json", "gfm+tex_math_dollars").strip()

    metadata_path = file.with_name("ingest.json")
    metadata = json.loads(metadata_path.read_text(encoding="utf-8")) if metadata_path.exists() else {}
    source_title = pandoc(" ".join(titles), target="gfm+tex_math_dollars").strip()
    plain_title = " ".join(titles)
    for token, value in saved.items():
        if token in plain_title:
            plain_title = plain_title.replace(token, pandoc(value, "markdown+tex_math_dollars", "plain").strip())
    title = metadata.get("title") or pandoc(plain_title, target="plain").strip()
    author = metadata.get("authors") or [pandoc(" ".join(authors), target="plain").strip()]
    if isinstance(author, str):
        author = [author]
    display_author = pandoc(" ".join(authors), target="gfm+tex_math_dollars").strip() if any("QUARTZKEEP" in a for a in authors) else " · ".join(author)
    library = Path(os.path.relpath(ROOT / "library.md", file.parent)).as_posix()
    header = ["---", "title: " + json.dumps(title, ensure_ascii=False),
              "author: " + json.dumps(author, ensure_ascii=False), "---", "",
              display_author, "", "[原版 PDF](source.pdf) · [全部论文](" + library + ")", ""]
    if "QUARTZKEEP" in source_title:
        header += [source_title, ""]
    if abstracts:
        abstract = "\n\n".join(pandoc(a, target="gfm+tex_math_dollars").strip() for a in abstracts)
        header += ["> [!abstract] Abstract", *("> " + line if line else ">" for line in abstract.splitlines()), ""]
    text = "\n".join(header) + "\n" + body

    # Each protected source fragment must survive once, including metadata/math.
    # Replacements may themselves contain math tokens; restore containers first.
    for token in reversed(saved):
        if text.count(token) != 1:
            raise ValueError(f"Lost or duplicated {kinds[token]} in {file.relative_to(ROOT)}: {token} occurs {text.count(token)} times")
        text = text.replace(token, saved[token])

    # Display delimiters stand on their own lines, as in the 03_rpax notes.
    text = re.sub(r"\n{3,}", "\n\n", text)
    text = re.sub(r"(?m)^(Theorem|Lemma|Proposition|Corollary|Definition|Conjecture|Remark|Example)( +\d+(?:\.\d+)*[A-Za-z]?)?(?=[\s.:;(]|$)",
                  lambda m: "**" + m[1] + (m[2] or "") + "**", text)
    text, proofs = fold_proofs(text)
    original_math = [next(x for x in m.groups() if x is not None).strip() for m in MATH.finditer(source)]
    dollar_math = re.compile(r"(?<![\\$])\$\$(.*?)\$\$|(?<![\\$])\$(?!\$)(.*?)(?<!\\)\$(?!\$)", re.S)
    audit_body = re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.S)
    converted_math = [next(x for x in m.groups() if x is not None).strip() for m in dollar_math.finditer(re.sub(r"(?m)^> ?", "", audit_body))]
    if collections.Counter(original_math) != collections.Counter(converted_math):
        (ROOT / ".quartz" / "format-debug.md").write_text(text, encoding="utf-8")
        print("Missing math:", list((collections.Counter(original_math) - collections.Counter(converted_math)).elements())[:3])
        print("Extra math:", list((collections.Counter(converted_math) - collections.Counter(original_math)).elements())[:3])
        raise ValueError(f"Math content changed in {file.relative_to(ROOT)}")
    REPORT.append({"path": file.relative_to(ROOT).as_posix(), "math_spans_preserved": len(original_math),
                   "collapsed_proofs": proofs, "source_sha256": hashlib.sha256(source.encode()).hexdigest()})
    return text


def main() -> None:
    papers = sorted(p for p in ROOT.rglob("paper.md") if ".quartz" not in p.parts and "latex" not in p.parts)
    pending = []
    # Complete validation of the whole batch before changing any source file.
    for file in papers:
        source = file.read_text(encoding="utf-8")
        if source.lstrip().startswith(r"\title{"):
            print("Converting", file.relative_to(ROOT), flush=True)
            pending.append((file, source, convert_paper(file, source)))
    for file, source, converted in pending:
        write(file, source, converted)
    BACKUP.mkdir(parents=True, exist_ok=True)
    if REPORT:
        (BACKUP / "conversion-report.json").write_text(json.dumps(REPORT, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Converted {len(pending)} papers; preserved {sum(r['math_spans_preserved'] for r in REPORT)} math spans.")


if __name__ == "__main__":
    main()
