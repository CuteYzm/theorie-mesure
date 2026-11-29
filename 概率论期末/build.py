"""Build the probability final review from the original PDFs. Requires PyMuPDF."""

import argparse
from dataclasses import dataclass
from html import escape
from pathlib import Path
import re
import shutil

import fitz


SOURCE = Path(__file__).resolve().parent
CHAPTER = re.compile(r"^Chapitre (\d+)\b")
RESULT = re.compile(r"^(?:Définition|Propriété|Théorèmes?|Corollaire) (\d+\.\d+)(?: et (\d+\.\d+))?(?: \((II?)\))? – ")
ADDITIONAL_RESULTS = {
    "Corollaire classique – Convergence en loi vers une constante": "13-corollaire-classique",
    "Compléments à la propriété 13.27 – Autres transformations continues": "13-27-complements",
}


@dataclass(frozen=True)
class Document:
    key: str
    filename: str
    title: str
    french_title: str
    description: str


DOCUMENTS = (
    Document("programme", "Programme_Proba_Tous_Enonces_FR.pdf", "考试范围", "Énoncés à connaître",
             "第 9–13 章的定义、命题、定理和推论，附原文例子与反例。"),
    Document("preuves", "Inventaire_Preuves_Completes_Proba_FR.pdf", "必掌握证明", "Démonstrations à connaître",
             "保留证明清单的原有顺序、条件与完整推导。"),
    Document("sujet", "DS_Blanc_Proba_4A_Selection_5_FR.pdf", "模拟卷", "Sujet blanc",
             "原卷标注为工作版（version de travail）。"),
)


@dataclass(frozen=True)
class Entry:
    anchor: str
    title: str
    top: float


def read_headings(key, page):
    for block in page.get_text("dict")["blocks"]:
        for line in block.get("lines", []):
            spans = line["spans"]
            if not spans[0]["font"].endswith("-Bold"):
                continue
            title = "".join(span["text"] for span in spans).strip()
            chapter = CHAPTER.match(title)
            result = RESULT.match(title)
            example = re.match(r"^(\d+)\. ", title)
            question = re.fullmatch(r"(\d+)/", title)
            if chapter:
                yield "group", f"ch{chapter[1]}", title, line["bbox"][1]
            elif key == "sujet":
                if re.match(r"^[A-D] — ", title):
                    yield "group", f"partie-{title[0].lower()}", title, line["bbox"][1]
                elif question:
                    yield "item", f"question-{question[1]}", f"Question {question[1]}", line["bbox"][1]
            elif result:
                code = result[1].replace(".", "-")
                if result[2]:
                    code += "-et-" + result[2].replace(".", "-")
                part = re.search(r"\((II?)\)(?: — |$)", title[result.end():])
                part_number = result[3] or (part[1] if part else None)
                if part_number:
                    code += "-" + part_number.lower()
                yield "item", code, title, line["bbox"][1]
            elif title in ADDITIONAL_RESULTS:
                yield "item", ADDITIONAL_RESULTS[title], title, line["bbox"][1]
            elif title == "Exemples et contre-exemples classiques":
                yield "group", "exemples", title, line["bbox"][1]
            elif example and key == "programme":
                yield "item", f"exemple-{example[1]}", title, line["bbox"][1]


def render_document(document, pdf_path, output):
    groups = []
    pages = []
    used_anchors = set()
    with fitz.open(pdf_path) as pdf:
        for number, page in enumerate(pdf, 1):
            width, height = page.rect.width, page.rect.height
            page_entries = []
            for kind, slug, title, y in read_headings(document.key, page):
                anchor = f"{document.key}-{slug}"
                entry = Entry(anchor, title, 100 * y / height)
                if anchor in used_anchors:
                    raise ValueError(f"Duplicate heading {anchor} in {pdf_path.name}, page {number}")
                used_anchors.add(anchor)
                page_entries.append(entry)
                if kind == "group":
                    groups.append((entry, []))
                else:
                    if not groups:
                        raise ValueError(f"No section for {title} in {pdf_path.name}, page {number}")
                    groups[-1][1].append(entry)
            svg = f"{document.key}-{number:02}.svg"
            # Glyph outlines preserve the original font, superscripts and spacing in any browser.
            markup = page.get_svg_image(text_as_path=True)
            (output / "pages" / svg).write_text(markup, encoding="utf-8")
            targets = "\n".join(
                f'<span class="page-target" id="{entry.anchor}" style="top:{entry.top:.4f}%" '
                f'tabindex="-1" lang="fr" aria-label="{escape(entry.title)}"></span>' for entry in page_entries
            )
            pages.append(f'''<figure class="pdf-page" id="{document.key}-page-{number}">
  <figcaption><span>第 {number} / {len(pdf)} 页</span><a href="pdf/{document.filename}#page={number}">原页 PDF</a></figcaption>
  <div class="page-scroll"><div class="page-sheet">
    {targets}
    <img src="pages/{svg}" loading="lazy" decoding="async" width="{round(width)}" height="{round(height)}" alt="{escape(document.french_title)} · page {number}" lang="fr">
  </div></div>
</figure>''')
    if not groups or any(not entries for _, entries in groups):
        raise ValueError(f"Incomplete heading index in {pdf_path.name}")
    return groups, pages


def render_index(document, groups):
    parts = []
    for group, entries in groups:
        links = "\n".join(f'<li><a href="#{item.anchor}">{escape(item.title)}</a></li>' for item in entries)
        parts.append(f'''<details class="index-group" lang="fr">
  <summary>{escape(group.title)}</summary>
  <p class="group-start"><a href="#{group.anchor}">Début de la section</a></p>
  <ul>{links}</ul>
</details>''')
    return f'''<section class="index-document" aria-labelledby="index-{document.key}">
<h3 id="index-{document.key}">{document.title}</h3>
{"\n".join(parts)}
</section>'''


def build(pdfs, output):
    (output / "pages").mkdir(parents=True, exist_ok=True)
    (output / "pdf").mkdir(exist_ok=True)
    cards, indexes, sections = [], [], []
    counts = {}
    expected_pages = set()
    for document in DOCUMENTS:
        pdf_path = pdfs / document.filename
        if pdf_path.resolve() != (output / "pdf" / document.filename).resolve():
            shutil.copyfile(pdf_path, output / "pdf" / document.filename)
        groups, pages = render_document(document, pdf_path, output)
        expected_pages.update(f"{document.key}-{number:02}.svg" for number in range(1, len(pages) + 1))
        counts[document.key] = len(pages), sum(len(items) for _, items in groups)
        cards.append(f'''<li class="document-card">
  <a class="document-title" href="#{document.key}"><strong>{document.title}</strong><span lang="fr">{document.french_title}</span></a>
  <p>{document.description}</p>
  <a class="pdf-link" href="pdf/{document.filename}">原文 PDF · {len(pages)} 页</a>
</li>''')
        indexes.append(render_index(document, groups))
        sections.append(f'''<section class="document" id="{document.key}" aria-labelledby="heading-{document.key}">
  <header class="document-heading"><div><h2 id="heading-{document.key}">{document.title}</h2><p lang="fr">{document.french_title}</p></div>
  <a href="pdf/{document.filename}">打开原文 PDF</a></header>
  {"\n  ".join(pages)}
  <a class="back-link" href="#top">返回顶部 ↑</a>
</section>''')

    for path in (output / "pages").glob("*.svg"):
        if re.fullmatch(r"(?:programme|preuves|sujet)-\d+\.svg", path.name) and path.name not in expected_pages:
            path.unlink()
    for filename in ("reader.css", "reader.js"):
        shutil.copyfile(SOURCE / filename, output / filename)

    (output / "index.html").write_text(f'''<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="description" content="概率论期末复习。法语原文考纲、完整证明、模拟卷，按章节和编号查阅。">
  <title>概率论期末复习 · Probabilités</title>
  <link rel="icon" href="data:,">
  <link rel="stylesheet" href="reader.css">
  <script src="reader.js" defer></script>
</head>
<body id="top">
<header class="site-header"><div class="wrap"><a href="../">← 课程首页</a><a href="../reader/">学期知识整合</a></div></header>
<main class="wrap">
  <header class="intro">
    <p class="course">MA 7003 · <span lang="fr">Probabilités</span></p>
    <h1>概率论期末复习</h1>
    <p>第 9–13 章 · 法语原文</p>
  </header>
  <nav aria-label="期末复习资料"><ul class="documents">{"\n".join(cards)}</ul></nav>
  <section class="index" aria-labelledby="index-heading">
    <div class="index-heading"><h2 id="index-heading">条目目录</h2>
      <label id="search-control" hidden>按编号或法语标题查找<input type="search" id="heading-search" placeholder="9.57 / Borel–Cantelli"></label>
    </div>
    <p id="empty-results" role="status" hidden>没有匹配的条目。</p>
    <div class="index-columns">{"\n".join(indexes)}</div>
  </section>
  <div class="view-controls" id="view-controls" hidden><button type="button" id="zoom-toggle" aria-pressed="false">放大原页</button></div>
  {"\n".join(sections)}
</main>
</body>
</html>
''', encoding="utf-8")
    for key, (pages, entries) in counts.items():
        print(f"{key}: {pages} pages, {entries} indexed entries")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pdfs", type=Path, default=SOURCE)
    parser.add_argument("--output", type=Path, default=SOURCE.parent / "site" / "final")
    args = parser.parse_args()
    build(args.pdfs, args.output)
