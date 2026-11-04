"""Check the compiled notes and render every page for human visual review."""
from pathlib import Path
import collections
import json
import re
import subprocess

from PIL import Image, ImageDraw
from pypdf import PdfReader

root = Path(__file__).resolve().parents[1]
qa = root / 'qa'
pdf = root / 'gl_lattice_notes_en.pdf'
sources = [root / 'main.tex', *sorted((root / 'sections').glob('*.tex'))]
body = '\n'.join(p.read_text(encoding='utf-8') for p in sources)
labels = re.findall(r'\\label\{([^{}]+)\}', body)
duplicates = [key for key, n in collections.Counter(labels).items() if n > 1]
refs = re.findall(r'\\(?:eqref|ref)\{([^{}]+)\}', body)
undefined_refs = sorted(set(refs) - set(labels))
bib = set(re.findall(r'\\bibitem\{([^{}]+)\}', body))
cited = []
for group in re.findall(r'\\cite(?:\[[^\]]*\])?\{([^{}]+)\}', body):
    cited.extend(group.split(','))
undefined_cites = sorted(set(cited) - bib)
log = (root / 'build' / 'compile-pass-3.txt').read_text(encoding='utf-8', errors='replace')
bad_log = [line for line in log.splitlines() if any(s in line for s in (
    'Overfull', 'undefined', 'Missing character', 'multiply defined', 'Rerun to get',
    'Label(s) may have changed', 'LaTeX Error', 'Fatal error',
))]
reader = PdfReader(pdf)
texts = [page.extract_text() or '' for page in reader.pages]
(qa / 'extracted_text.txt').write_text('\n\n'.join(
    f'=== PAGE {i+1} ===\n{txt}' for i, txt in enumerate(texts)
), encoding='utf-8')
report = {
    'pages': len(reader.pages),
    'pdf_bytes': pdf.stat().st_size,
    'source_files': len(sources),
    'labels': len(labels),
    'duplicate_labels': duplicates,
    'undefined_references': undefined_refs,
    'undefined_citations': undefined_cites,
    'compile_issues': bad_log,
    'page_text_characters': [len(t) for t in texts],
    'visual_review': 'Pending inspection of the rendered pages by the authoring agent.',
}
(qa / 'verification.json').write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding='utf-8')
print(json.dumps({k: v for k, v in report.items() if k not in ('page_text_characters',)}, ensure_ascii=False))
if duplicates or undefined_refs or undefined_cites or bad_log or any(len(t) < 30 for t in texts):
    raise SystemExit('Structural checks failed; inspect verification.json and the XeLaTeX log.')

for previous in [*qa.glob('page-*.png'), *qa.glob('contact-*.png')]:
    previous.unlink()
subprocess.run(['pdftoppm', '-r', '82', '-png', str(pdf), str(qa / 'page')], check=True)
pages = sorted(qa.glob('page-*.png'))
width = 420
for start in range(0, len(pages), 6):
    selected = pages[start:start+6]
    thumbs = []
    for p in selected:
        with Image.open(p) as im:
            height = round(im.height * width / im.width)
            thumbs.append(im.convert('RGB').resize((width, height)))
    slot_h = max(im.height for im in thumbs) + 30
    sheet = Image.new('RGB', (3 * (width + 12) + 12, 2 * slot_h + 12), '#d4d4d4')
    draw = ImageDraw.Draw(sheet)
    for offset, im in enumerate(thumbs):
        x = 12 + (offset % 3) * (width + 12)
        y = 8 + (offset // 3) * slot_h
        draw.text((x, y), f'Page {start + offset + 1}', fill='black')
        sheet.paste(im, (x, y + 20))
    sheet.save(qa / f'contact-{start//6+1:02d}.png')
print(f'Rendered {len(pages)} pages and {(len(pages)+5)//6} contact sheets.')
