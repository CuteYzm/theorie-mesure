"""Prepare the final exam's French PDF extracts and Chinese reading cards."""

import hashlib
import json
import os
from pathlib import Path
import re
import subprocess


BASE = Path(__file__).resolve().parent
SOURCE_KEYS = {"statements": "final-programme", "proofs": "final-proofs"}
CHAPTER = re.compile(r"^Chapitre (\d+) – .+?(?: \((\d+) énoncés\))?$")
NUMBERED = re.compile(r"^(Définition|Propriété|Théorèmes?|Corollaire) \d+\.\d+(?: et \d+\.\d+)?(?: \(II?\))? – ")
OTHER_RESULTS = ("Corollaire classique – ", "Compléments à la propriété ")


def extract(pdf_path, kind):
    import fitz

    grouped = {}
    expected = {}
    numbered_and_other = {}
    demonstrations = 0
    chapter = None
    with fitz.open(pdf_path) as pdf:
        for page in pdf:
            for block in page.get_text("dict")["blocks"]:
                for line in block.get("lines", []):
                    spans = line["spans"]
                    if not spans[0]["font"].endswith("-Bold"):
                        continue
                    title = "".join(span["text"] for span in spans).strip()
                    heading = CHAPTER.fullmatch(title)
                    if heading:
                        chapter = int(heading[1])
                        grouped[chapter] = []
                        numbered_and_other[chapter] = 0
                        if heading[2]:
                            expected[chapter] = int(heading[2])
                        continue
                    if title == "Exemples et contre-exemples classiques":
                        chapter = None
                        continue
                    if title.startswith("Démonstration."):
                        demonstrations += 1
                    numbered = NUMBERED.match(title)
                    if chapter is None or not (numbered or title.startswith(OTHER_RESULTS)):
                        continue
                    numbered_and_other[chapter] += 1
                    if not numbered or numbered[1] != "Définition":
                        grouped[chapter].append({"title": title, "page": page.number + 1})
    if kind == "statements" and (not expected or expected != numbered_and_other):
        raise ValueError(f"Heading counts disagree with {pdf_path.name}: {numbered_and_other}, expected {expected}")
    if kind == "proofs" and (not demonstrations or demonstrations != sum(map(len, grouped.values()))):
        raise ValueError(f"Proof headings disagree with the demonstration count in {pdf_path.name}")
    return {
        "sha256": hashlib.sha256(pdf_path.read_bytes()).hexdigest(),
        "chapters": [{"number": number, "entries": entries} for number, entries in grouped.items() if entries],
    }


def card_key(title):
    numbered = NUMBERED.match(title)
    if numbered:
        number = re.search(r"\d+\.\d+", numbered[0])[0]
        part = re.search(r"\((II?)\)(?:\s+[–—]|$)", title)
        return number + ("-" + part[1] if part else "")
    if title.startswith(OTHER_RESULTS[0]):
        return "13.constant"
    if title.startswith(OTHER_RESULTS[1]):
        return "13.27-extra"
    raise ValueError(f"Unrecognized result: {title}")


def load_translations(base, scope):
    titles, prose = {}, {}
    for kind, data in scope.items():
        original = [card_key(item["title"]) for chapter in data["chapters"] for item in chapter["entries"]]
        path = base / "content" / f"final-{kind}.md"
        records = re.split(r"^## ([\d.A-Za-z-]+) (.+)\n", path.read_text(encoding="utf-8"), flags=re.M)
        if records[0].strip() or (len(records) - 1) % 3:
            raise ValueError(f"Unexpected translation format: {path.name}")
        actual = records[1::3]
        if actual != original:
            raise ValueError(f"{path.name}: missing={set(original) - set(actual)}, extra={set(actual) - set(original)}, or out of source order")
        for key, title, body in zip(actual, records[2::3], records[3::3], strict=True):
            if not body.strip():
                raise ValueError(f"Empty translation in {path.name}: {key}")
            qualified = f"{kind}/{key}"
            titles[qualified] = title.strip()
            prose[qualified] = body

    command = ["node", str(base / "final_math.cjs")]
    module = os.environ.get("FINAL_KATEX_MODULE")
    workspace_module = base.parent / "tmp/github/theorie-mesure/node_modules/katex"
    if module:
        command.append(str(Path(module).resolve()))
    elif workspace_module.is_dir():
        command.append(str(workspace_module))
    result = subprocess.run(command, input=json.dumps(prose, ensure_ascii=False), capture_output=True,
                            text=True, encoding="utf-8", check=False)
    if result.returncode:
        raise RuntimeError(f"Cannot typeset final review formulas:\n{result.stderr}")
    markup = json.loads(result.stdout)
    return {key: {"title": title, "html": markup[key]} for key, title in titles.items()}


def source_fragments(pdf_path, kind, entries, output):
    import fitz
    from web_export import write_resource

    x0, x1, bottom, heading_padding = (43, 552, 809, 3.5) if kind == "statements" else (39, 557, 817, 6)
    with fitz.open(pdf_path) as pdf:
        text = []
        markers = []
        for page in pdf:
            lines = []
            for block in page.get_text("dict")["blocks"]:
                for line in block.get("lines", []):
                    spans = line["spans"]
                    title = "".join(span["text"] for span in spans).strip()
                    box = fitz.Rect(line["bbox"])
                    if not title or box.y0 < 30 or box.y1 > bottom:
                        continue
                    lines.append((title, box))
                    if spans[0]["font"].endswith("-Bold") and (
                        CHAPTER.fullmatch(title) or NUMBERED.match(title)
                        or title.startswith(OTHER_RESULTS) or title == "Exemples et contre-exemples classiques"
                    ):
                        markers.append((page.number, box.y0, title))
            text.append(lines)

        markers.sort()
        indices = {(page, title): index for index, (page, _, title) in enumerate(markers)}
        markers.append((len(pdf) - 1, bottom, ""))
        page_assets = {}
        crops = {}
        for entry in entries:
            start_index = indices[(entry["page"] - 1, entry["title"])]
            first_page, first_y, _ = markers[start_index]
            last_page, last_y, _ = markers[start_index + 1]
            fragments = []
            for number in range(first_page, last_page + 1):
                low = first_y if number == first_page else 30
                high = last_y if number == last_page else bottom
                lines = [box for _, box in text[number] if low <= box.y0 < high]
                if not lines:
                    continue
                text_top, text_bottom = min(box.y0 for box in lines), max(box.y1 for box in lines)
                if max(box.x1 for box in lines) > x1 or min(box.x0 for box in lines) < x0:
                    raise ValueError(f"Source text outside horizontal crop: {entry['title']}, page {number + 1}")
                y0 = max(28, text_top - heading_padding)
                next_padding = heading_padding if number == last_page and last_y < bottom else 0
                y1 = min(bottom, text_bottom + 3, high - next_padding)
                if y1 < text_bottom - 0.05:
                    raise ValueError(f"Adjacent source fragments overlap: {entry['title']}, page {number + 1}")
                page = pdf[number]
                if number not in page_assets:
                    page_assets[number] = write_resource(output, "final-pages", page.get_svg_image(text_as_path=True), "svg")["url"]
                width, height = x1 - x0, y1 - y0
                fragments.append({
                    "page": number + 1, "url": page_assets[number],
                    "width": width, "height": round(height, 4),
                    "image_width": 100 * page.rect.width / width,
                    "left": -100 * x0 / width, "top": -100 * y0 / height,
                })
            if not fragments or fragments[0]["page"] != entry["page"]:
                raise ValueError(f"No source fragment for {entry['title']}")
            crops[entry["title"]] = fragments
        return crops


def prepare_cards(base, config, output):
    scope = json.loads((base / "final-summary.json").read_text(encoding="utf-8"))
    translations = load_translations(base, scope)
    for kind, data in scope.items():
        source = config["sources"][SOURCE_KEYS[kind]]
        relative = Path(source["path"].removeprefix("../origin/").removeprefix("origin/"))
        pdf = base.parent / relative
        if not pdf.is_file():
            pdf = base.parent / "origin" / relative
        if hashlib.sha256(pdf.read_bytes()).hexdigest() != data["sha256"]:
            raise ValueError(f"Source PDF changed: refresh final-summary.json for {pdf.name}")
        entries = [entry for chapter in data["chapters"] for entry in chapter["entries"]]
        fragments = source_fragments(pdf, kind, entries, output)
        for entry in entries:
            entry["key"] = card_key(entry["title"])
            entry["chinese"] = translations[f"{kind}/{entry['key']}"]
            entry["french"] = fragments[entry["title"]]
    return scope


if __name__ == "__main__":
    config = json.loads((BASE / "course.json").read_text(encoding="utf-8"))
    result = {
        kind: extract(BASE.parent / config["sources"][source]["path"], kind)
        for kind, source in SOURCE_KEYS.items()
    }
    output = BASE / "final-summary.json"
    output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    for kind, data in result.items():
        print(f"{kind}: {sum(len(chapter['entries']) for chapter in data['chapters'])} entries")
