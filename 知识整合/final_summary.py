"""Match the bilingual final review transcription to the original PDFs."""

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
    body_positions = []
    markers = []
    footer = 809 if kind == "statements" else 817
    with fitz.open(pdf_path) as pdf:
        for page in pdf:
            positions = []
            for block in page.get_text("dict")["blocks"]:
                for line in block.get("lines", []):
                    spans = line["spans"]
                    title = "".join(span["text"] for span in spans).strip()
                    _, top, _, bottom = line["bbox"]
                    if not title or top < 30 or bottom > footer:
                        continue
                    positions.append(top)
                    if not spans[0]["font"].endswith("-Bold"):
                        continue
                    heading = CHAPTER.fullmatch(title)
                    numbered = NUMBERED.match(title)
                    other_result = title.startswith(OTHER_RESULTS)
                    examples = title == "Exemples et contre-exemples classiques"
                    if heading or numbered or other_result or examples:
                        markers.append((page.number, top, title))
                    if heading:
                        chapter = int(heading[1])
                        grouped[chapter] = []
                        numbered_and_other[chapter] = 0
                        if heading[2]:
                            expected[chapter] = int(heading[2])
                        continue
                    if examples:
                        chapter = None
                        continue
                    if title.startswith("Démonstration."):
                        demonstrations += 1
                    if chapter is None or not (numbered or other_result):
                        continue
                    numbered_and_other[chapter] += 1
                    if not numbered or numbered[1] != "Définition":
                        grouped[chapter].append({"title": title, "page": page.number + 1})
            body_positions.append(positions)
    if kind == "statements" and (not expected or expected != numbered_and_other):
        raise ValueError(f"Heading counts disagree with {pdf_path.name}: {numbered_and_other}, expected {expected}")
    if kind == "proofs" and (not demonstrations or demonstrations != sum(map(len, grouped.values()))):
        raise ValueError(f"Proof headings disagree with the demonstration count in {pdf_path.name}")
    markers.sort()
    indices = {(page, title): index for index, (page, _, title) in enumerate(markers)}
    markers.append((len(body_positions) - 1, footer, ""))
    for entries in grouped.values():
        for entry in entries:
            first = entry["page"] - 1
            last, boundary, _ = markers[indices[(first, entry["title"])] + 1]
            if last > first and not any(top < boundary for top in body_positions[last]):
                last -= 1
            if last > first:
                entry["end_page"] = last + 1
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


def render_transcripts(base, scope):
    titles, prose = {}, {}
    for kind, data in scope.items():
        original = [card_key(item["title"]) for chapter in data["chapters"] for item in chapter["entries"]]
        for language, suffix in (("zh", ""), ("fr", "-fr")):
            path = base / "content" / f"final-{kind}{suffix}.md"
            records = re.split(r"^## ([\d.A-Za-z-]+)(?: (.+))?\n", path.read_text(encoding="utf-8"), flags=re.M)
            if records[0].strip() or (len(records) - 1) % 3:
                raise ValueError(f"Unexpected transcript format: {path.name}")
            actual = records[1::3]
            if actual != original:
                raise ValueError(f"{path.name}: missing={set(original) - set(actual)}, extra={set(actual) - set(original)}, or out of source order")
            for key, title, body in zip(actual, records[2::3], records[3::3], strict=True):
                if not body.strip() or (language == "zh" and not title):
                    raise ValueError(f"Incomplete transcript in {path.name}: {key}")
                qualified = f"{kind}/{key}"
                if language == "zh":
                    titles[qualified] = title.strip()
                if language == "fr" and kind == "proofs":
                    body, marker, proof = body.partition("**Démonstration.**")
                    if not body.strip() or not marker or not proof.strip():
                        raise ValueError(f"Missing statement or proof boundary in {path.name}: {key}")
                    prose[f"{qualified}/fr-proof"] = marker + proof
                prose[f"{qualified}/{language}"] = body

    markup = typeset_prose(base, prose)
    return {key: {"zh_title": title, "zh": markup[key + "/zh"], "fr": markup[key + "/fr"],
                  "fr_proof": markup.get(key + "/fr-proof")}
            for key, title in titles.items()}


def typeset_prose(base, prose):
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
    return json.loads(result.stdout)


def prepare_cards(base, config):
    scope = json.loads((base / "final-summary.json").read_text(encoding="utf-8"))
    transcripts = render_transcripts(base, scope)
    for kind, data in scope.items():
        source = config["sources"][SOURCE_KEYS[kind]]
        relative = Path(source["path"].removeprefix("../origin/").removeprefix("origin/"))
        pdf = base.parent / relative
        if not pdf.is_file():
            pdf = base.parent / "origin" / relative
        if hashlib.sha256(pdf.read_bytes()).hexdigest() != data["sha256"]:
            raise ValueError(f"Source PDF changed: refresh final-summary.json for {pdf.name}")
        for chapter in data["chapters"]:
            for entry in chapter["entries"]:
                entry["key"] = card_key(entry["title"])
                entry.update(transcripts[f"{kind}/{entry['key']}"])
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
