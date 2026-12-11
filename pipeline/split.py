"""Step 1: split documents into single requirements (one per sentence).

Reads data/<dataset>/docs/*.md and *.txt and keeps where each sentence came from (document, line), for the
citations in the report. Ids look like "security:1" (document name + sentence number).
Output: runs/<dataset>/requirements.json
Usage:  python pipeline/split.py small
"""
import re

from common import data_dir, dataset_arg, out_dir, save

BULLET = re.compile(r"^(?:[-*+•]|\d+[.)])\s+")      # "- ", "* ", "1. ", "2) " at the start of a line


def sentences(text: str) -> list[tuple[int, str]]:
    """(line number, sentence) for every sentence; blank lines and headings are skipped."""
    out = []
    for line_no, line in enumerate(text.splitlines(), start=1):
        line = BULLET.sub("", line.strip())
        if not line or line.startswith("#"):
            continue
        out += [(line_no, s.strip()) for s in re.split(r"(?<=[.!?])\s+(?=[A-Z])", line) if s.strip()]
    return out


def main():
    ds = dataset_arg()
    docs = sorted(p for p in (data_dir(ds) / "docs").glob("*") if p.suffix.lower() in (".md", ".txt"))
    reqs = [{"id": f"{doc.stem}:{i}", "project": ds, "doc": doc.name, "line": line_no, "text": s}
            for doc in docs
            for i, (line_no, s) in enumerate(sentences(doc.read_text(errors="replace")), start=1)]
    save(out_dir(ds) / "requirements.json", reqs)
    print(f"{len(reqs)} requirements from {len(docs)} documents")


if __name__ == "__main__":
    main()
