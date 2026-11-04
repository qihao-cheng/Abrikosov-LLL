"""Audit downloaded/conversion artifacts and rebuild the local reading index.

This does not download papers, perform OCR, or modify ingest.json/BibTeX.
"""
from pathlib import Path
import hashlib
import json
import re
from zipfile import ZipFile, is_zipfile

ROOT = Path(__file__).resolve().parent
entries = json.loads((ROOT / 'collection.json').read_text(encoding='utf-8-sig'))
pdf_records = {r['filename']: r for r in json.loads((ROOT / 'pdf_audit.json').read_text(encoding='utf-8-sig'))}
results = []

def link(label, path):
    return f'[{label}](<{Path(path).relative_to(ROOT).as_posix()}>)'

for entry in entries:
    work = Path(entry['work_dir'])
    pdf = work / 'source.pdf'
    md = work / 'paper.md'
    archive = work / 'paper.tex.zip'
    latex = work / 'latex'
    tex_files = sorted(latex.rglob('*.tex')) if latex.exists() else []
    issues = []
    record = pdf_records[entry['filename']]
    if hashlib.sha256(pdf.read_bytes()).hexdigest().upper() != record['sha256']:
        issues.append('PDF checksum changed')
    alias = ROOT / entry['group'] / entry['filename']
    if alias.read_bytes() != pdf.read_bytes():
        issues.append('Named PDF copy differs')
    md_ok = md.is_file() and md.stat().st_size > 100
    tex_ok = bool(tex_files) and is_zipfile(archive)
    part_count = 1
    if tex_ok:
        with ZipFile(archive) as z:
            if z.testzip() is not None:
                issues.append('Corrupt TeX archive')
    parts_path = latex / 'export_parts.json'
    if parts_path.is_file():
        parts_manifest = json.loads(parts_path.read_text(encoding='utf-8'))
        parts = parts_manifest.get('parts', [])
        part_count = len(parts)
        if parts_manifest.get('status') != 'complete':
            issues.append('Incomplete part manifest')
        reconstructed = b''.join((latex / part['markdown']).read_bytes() for part in parts)
        if not md_ok or reconstructed != md.read_bytes():
            issues.append('Markdown parts do not reconstruct complete Markdown')
        for part in parts:
            if not is_zipfile(latex / part['archive']):
                issues.append('Invalid part archive')
    if tex_ok and any(b'\\begin{document}' not in p.read_bytes() or b'\\end{document}' not in p.read_bytes() for p in tex_files):
        issues.append('Incomplete TeX document delimiters')
    status = 'complete' if md_ok and tex_ok and not issues else 'incomplete'
    conversion_log = ROOT / entry['group'] / '_logs' / (entry['filename'] + '.convert.json')
    if conversion_log.is_file():
        conversion = json.loads(conversion_log.read_text(encoding='utf-8-sig'))
        if conversion.get('status') not in ('converted', 'converted_parts'):
            issues.append('Converter status: ' + str(conversion.get('status')))
            status = 'incomplete'
    metadata = json.loads((work / 'ingest.json').read_text(encoding='utf-8-sig'))
    tail_path = work / 'last-page-check.txt'
    tail_overlap = None
    if md_ok and tail_path.is_file():
        def words(text):
            return re.findall(r'[a-z]{3,}', text.lower())
        tail_words = words(tail_path.read_text(encoding='utf-8-sig'))
        md_words = words(md.read_text(encoding='utf-8'))
        tail_grams = set(zip(tail_words, tail_words[1:], tail_words[2:]))
        md_grams = set(zip(md_words, md_words[1:], md_words[2:]))
        tail_overlap = round(len(tail_grams & md_grams) / len(tail_grams), 3) if tail_grams else None
    results.append(dict(filename=entry['filename'], title=entry['expected_title'],
                        pages=record['pages'], status=status, markdown=md_ok,
                        markdown_bytes=md.stat().st_size if md_ok else 0,
                        latex=tex_ok, tex_files=len(tex_files), tex_parts=part_count if tex_ok else 0,
                        bibtex=(work / 'paper.bib').is_file(), doi=metadata.get('doi'),
                        last_page_word_trigram_overlap=tail_overlap, issues=issues))

(ROOT / 'conversion_audit.json').write_text(json.dumps(results, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
complete = sum(r['status'] == 'complete' for r in results)
lines = ['# Problem 090 文献库', '',
         f'依据 `../reading_list.md` 收集：22 篇（包含 3 篇可选文献），共 {sum(r["pages"] for r in results)} 页。', '',
         f'PDF：22/22；Markdown：{sum(r["markdown"] for r in results)}/22；LaTeX：{sum(r["latex"] for r in results)}/22；通过文件完整性检查：{complete}/22。', '',
         '## 文件说明', '',
         '- 各分类目录的 PDF 文件名与阅读清单一致；对应子目录保存 `source.pdf`、`paper.md`、`paper.tex.zip`、`latex/`、`ingest.json` 和可取得的 `paper.bib`。',
         '- 长文的 Mathpix LaTeX 按顺序分段导出，见 `latex/export_parts.json`；各段 Markdown 拼接已逐字节比对原始 `paper.md`。分段 TeX 不代表已经合并或编译。',
         '- OpenAI 四篇手稿固定到 commit `4eaee87548250b2682affda7d05d947c05554bae`。`build/` 是仓库原始 TeX，`latex/` 是 Mathpix 转换结果；建议编辑原始 TeX。',
         '- 已逐篇核对 PDF 首页题名，记录页数与校验值。机器转换未进行逐公式人工校订，也未将论文证明视为已验证。',
         '- 来源见 [source_inventory.json](source_inventory.json)，PDF 核查见 [pdf_audit.json](pdf_audit.json)，转换检查见 [conversion_audit.json](conversion_audit.json)。', '',
         '- 已取得的书目条目汇总在 [references.bib](references.bib)。末页连续三词重合比例仅用于发现可能的截断，不是 OCR 数学准确率。', '',
         '## 清单补全', '',
         '- 清单中的待核 arXiv ID 均与下载 PDF 题名相符。',
         '- Aftalion–Serfaty：采用作者官网 `https://math.nyu.edu/~serfaty/glas9.pdf`；DOI `10.1007/s00029-007-0043-7`，书目信息由摄入技能查询。',
         '- Cohn 的入门综述：arXiv `1611.01685`。',
         '- Faulhuber–Shafkulovska–Zlotnikov：*A note on energy minimization in dimension 2*，arXiv `2306.16266`。',
         '- Leblé：*The hexagonal lattice is universally locally optimal*，arXiv `2511.03353`。',
         '- Lennard–Jones 条目 arXiv `2104.09795` 的作者是 Laurent Bétermin 一人。', '',
         '- BHS 的 arXiv 元数据给出了整卷 DOI；已用[作者所在大学记录](https://tugraz.elsevierpure.com/en/publications/the-next-order-term-for-optimal-riesz-and-logarithmic-energy-asym/)核实并改用章节 DOI `10.1090/conm/578/11483`，由摄入技能重新取得书目。',
         '- Serfaty 讲义补全[正式出版信息](https://ems.press/books/zlam/208/contents)：DOI `10.4171/152`。这两项的原 arXiv 记录另存为 `ingest.arxiv-original.json`。', '',
         '## 阅读顺序', '',
         'Cohn 综述 → Sandier–Serfaty 引言 → Petrache–Serfaty 引言 → OpenAI 原子证书第 1–2 节 → Cohn–Kumar §9、CKMRV 引言 → OpenAI Coulomb 手稿。', '']
last_group = None
for entry, result in zip(entries, results):
    if entry['group'] != last_group:
        last_group = entry['group']
        lines += [f'## {last_group}', '', '| 文献 | 页数 | 文件 | 状态 |', '|---|---:|---|---|']
    work = Path(entry['work_dir'])
    links = [link('PDF', ROOT / entry['group'] / entry['filename'])]
    if result['markdown']:
        links.append(link('Markdown', work / 'paper.md'))
    if result['latex']:
        links.append(link('LaTeX ZIP', work / 'paper.tex.zip'))
        tex_files = sorted((work / 'latex').rglob('*.tex'))
        links.append(link('TeX' if result['tex_parts'] == 1 else 'TeX 第 1 段', tex_files[0]))
    if (work / 'build' / 'main.tex').is_file():
        links.append(link('原始 TeX', work / 'build' / 'main.tex'))
    if result['bibtex']:
        links.append(link('BibTeX', work / 'paper.bib'))
    label = ('完成；TeX ' + str(result['tex_parts']) + ' 段') if result['status'] == 'complete' and result['tex_parts'] > 1 else ('完成' if result['status'] == 'complete' else '转换中或待处理')
    lines.append(f'| {entry["expected_title"]} | {result["pages"]} | {" · ".join(links)} | {label} |')
    if entry is entries[-1] or entries[entries.index(entry) + 1]['group'] != last_group:
        lines.append('')
(ROOT / 'README.md').write_text('\n'.join(lines) + '\n', encoding='utf-8')
print(json.dumps({'papers': len(results), 'pages': sum(r['pages'] for r in results),
                  'complete': complete, 'markdown': sum(r['markdown'] for r in results),
                  'latex': sum(r['latex'] for r in results),
                  'issues': [{'file': r['filename'], 'issues': r['issues']} for r in results if r['issues']]}, ensure_ascii=False))
