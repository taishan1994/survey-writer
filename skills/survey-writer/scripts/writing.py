"""Select the bundled Best Paper Skills modules appropriate to a survey stage."""
import argparse
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BEST = ROOT / "references/best-paper"
WRITER = "ccf-paper-writer/references/"
COMMON = "ccf-common/references/"
REVIEW = "ccf-paper-reviewer/references/"
ROUTES = {
    "search": [COMMON + "task-modes", "ccf-literature-searcher/module", "ccf-literature-searcher/references/search-and-scoring",
               COMMON + "privacy-and-evidence"],
    "outline": ["ccf-paper-writer/module", COMMON + "task-modes", WRITER + "storyline-blueprint"],
    "draft": ["ccf-paper-writer/module", WRITER + "section-modules", WRITER + "research-writing-patterns"],
    "neurips": [WRITER + "venue-guides/index", WRITER + "venue-guides/neurips", WRITER + "length-budget-policy"],
    "tables": [WRITER + "table-style-guide"],
    "polish": [WRITER + "output-style-policy", WRITER + "writing-checklists"],
    "compress": [WRITER + "compression-rules"],
    "audit": ["ccf-integrity-auditor/module", WRITER + "citation-workflow", COMMON + "privacy-and-evidence"],
    "review": [REVIEW + "universal-review-rubric", REVIEW + "writing-review/review-checklists",
               COMMON + "review-output-standards"],
    "revise": [REVIEW + "writing-review/revision-actions", REVIEW + "writing-review/paragraph-review-protocol"],
}


def verify():
    lock = json.loads((ROOT / "upstreams.json").read_text(encoding="utf8"))
    for rel, meta in lock["files"].items():
        data = (ROOT / rel).read_bytes().replace(b"\r\n", b"\n")
        if hashlib.sha256(data).hexdigest() != meta["sha256"]:
            raise ValueError(f"Upstream snapshot mismatch: {rel}")
    print("Verified", len(lock["files"]), "files", lock["commits"])


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("stage", choices=["verify", *ROUTES])
    p.add_argument("--list", action="store_true")
    a = p.parse_args()
    if a.stage == "verify":
        return verify()
    for path in ROUTES[a.stage]:
        doc = BEST / (path + ".md")
        print(doc)
        if not a.list:
            print(doc.read_text(encoding="utf8"))


if __name__ == "__main__":
    main()
