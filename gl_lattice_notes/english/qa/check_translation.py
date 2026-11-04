"""Check preservation of identifiers and labeled mathematics in the English edition."""
from pathlib import Path
import json
import re

root = Path(__file__).resolve().parents[1]
original = root.parent

def remove_text_arguments(s):
    pattern = re.compile(r'\\(?:text|hbox|textrm)\s*\{')
    while match := pattern.search(s):
        end = match.end()
        depth = 1
        while end < len(s) and depth:
            if s[end] == '{' and (end == 0 or s[end-1] != '\\'):
                depth += 1
            elif s[end] == '}' and (end == 0 or s[end-1] != '\\'):
                depth -= 1
            end += 1
        s = s[:match.start()] + 'TEXT' + s[end:]
    return s

def normalize_math(s):
    s = remove_text_arguments(s)
    s = re.sub(r'\\(?:begin|end)\{[^{}]+\}', '', s)
    s = re.sub(r'\\label\{[^{}]+\}', '', s)
    s = re.sub(r'\\(?:notag|nonumber|displaystyle|qquad|quad)\b', '', s)
    s = re.sub(r'\\(?:left|right|bigl|bigr|Bigl|Bigr|big|Big)\b', '', s)
    s = re.sub(r'\\[,!;: ]', '', s)
    s = s.replace('\\\\', '').replace('&', '')
    return re.sub(r'\s+', '', s)

def labeled_math(s):
    result = {}
    pattern = r'\\begin\{(equation\*?|align\*?|gather\*?|multline\*?)\}(.*?)\\end\{\1\}'
    for match in re.finditer(pattern, s, re.S):
        for label in re.findall(r'\\label\{([^{}]+)\}', match.group(2)):
            result[label] = normalize_math(match.group(2))
    return result

report = {}
failed = False
for target in sorted((root / 'sections').glob('*.tex')):
    source = original / 'sections' / target.name
    a = source.read_text(encoding='utf-8')
    b = target.read_text(encoding='utf-8')
    labels_a = re.findall(r'\\label\{([^{}]+)\}', a)
    labels_b = re.findall(r'\\label\{([^{}]+)\}', b)
    math_a, math_b = labeled_math(a), labeled_math(b)
    changes = [key for key in math_a if math_a[key] != math_b.get(key)]
    cjk = re.findall(r'[\u3400-\u9fff]', b)
    record = {
        'original_labels': len(labels_a),
        'english_labels': len(labels_b),
        'same_label_sequence': labels_a == labels_b,
        'remaining_cjk_characters': len(cjk),
        'labeled_math_blocks': len(math_a),
        'normalized_math_differences_to_inspect': changes,
    }
    report[target.name] = record
    failed |= labels_a != labels_b or bool(cjk)

paths = re.findall(r'`(\.\./[^`]+)`', (root / 'SOURCE_MAP.md').read_text(encoding='utf-8'))
missing = [p for p in paths if not (root / p).exists()]
report['source_map'] = {'paths': len(paths), 'missing': missing}
failed |= bool(missing)
for doc in ['main.tex', 'README.md', 'TODO.md', 'AGENT_HANDOFF.md', 'SOURCE_MAP.md']:
    count = len(re.findall(r'[\u3400-\u9fff]', (root / doc).read_text(encoding='utf-8')))
    report[doc] = {'remaining_cjk_characters': count}
    failed |= bool(count)

(root / 'qa' / 'translation_check.json').write_text(json.dumps(report, indent=2), encoding='utf-8')
print(json.dumps(report, indent=2))
if failed:
    raise SystemExit('Translation identifier, language, or source-path checks failed.')
