"""Extract the final exam's French result and proof headings from the source PDFs."""

import hashlib
import json
from pathlib import Path
import re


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
