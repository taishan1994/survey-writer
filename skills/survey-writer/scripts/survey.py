"""Create a survey, check its evidence, or freeze selected review files."""
import argparse
import csv
import hashlib
import json
import re
import shutil
from collections import Counter
from datetime import date
from pathlib import Path

ASSETS = Path(__file__).resolve().parents[1] / "assets"
SCHEMA = {
    "search": "date database query screening",
    "works": "key title url version status reason",
    "claims": "id kind keys locator unit claim limit",
    "nodes": "key branch month date_source affiliation affiliation_source logo_source",
    "edges": "source target kind component locator url",
}
HEADINGS = {
    "zh": ["引言", "研究范围与已有综述", "问题定义与分类", "技术演进与方法比较",
           "评测与证据分析", "局限与开放问题", "结论"],
    "en": ["Introduction", "Scope and prior surveys", "Problem definition and taxonomy",
           "Technical evolution and method comparisons", "Evaluation and evidence",
           "Limitations and open questions", "Conclusion"]
}
CJK = r"""\usepackage{xeCJK,etoolbox}
\setCJKmainfont[BoldFont=FandolSong-Bold.otf]{FandolSong-Regular.otf}
\setCJKsansfont[BoldFont=FandolHei-Bold.otf]{FandolHei-Regular.otf}
\setCJKmonofont{FandolFang-Regular.otf}
\renewcommand{\abstractname}{摘要}
\patchcmd{\abstract}{Abstract}{摘\quad 要}{}{}
\renewcommand{\refname}{参考文献}
\renewcommand{\figurename}{图}
\renewcommand{\tablename}{表}"""


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read(path):
    return path.read_text(encoding="utf-8-sig")


def save(path, contents):
    with path.open("x", encoding="utf-8", newline="\n") as out:
        out.write(contents)


def escape(value):
    special = {"\\": r"\textbackslash{}", "~": r"\textasciitilde{}", "^": r"\textasciicircum{}"}
    return "".join(special.get(c, "\\" + c if c in "#$%&_{}" else c) for c in value)


def new(args):
    root = args.path
    langs = ["zh", "en"] if args.lang == "both" else [args.lang]
    topic = args.topic.strip()
    require(topic and "\n" not in topic, "Supply a one-line topic")
    if "en" in langs and not args.title_en and re.search(r"[\u3400-\u9fff]", topic):
        print("Set --title-en for an English title. Until edited, the English file uses the original title.")
    root.mkdir(parents=True, exist_ok=False)
    save(root / "plan.md", read(ASSETS / "plan.md").replace("@@TOPIC@@", topic))
    save(root / "library.bib", "")
    save(root / "survey.json", json.dumps({"topic": topic, "languages": langs}, ensure_ascii=False, indent=2) + "\n")
    for name, fields in SCHEMA.items():
        save(root / (name + ".csv"), ",".join(fields.split()) + "\n")
    for lang in langs:
        zh = lang == "zh"
        title = topic if zh else (args.title_en or topic)
        require("\n" not in title, "Title must be one line")
        values = {
            "CJK": CJK if zh else (CJK.split(r"\renewcommand", 1)[0] if re.search(r"[\u3400-\u9fff]", title) else ""),
            "TOPIC": escape(title),
            "AUTHOR": "综述草稿" if zh else "Survey draft",
            "ABSTRACT": "% DRAFT: write abstract",
            "SECTIONS": "\n\n".join("\\section{" + h + "}\n% DRAFT: develop argument" for h in HEADINGS[lang])
        }
        tex = re.sub(r"@@(\w+)@@", lambda m: values[m[1]], read(ASSETS / "paper.tex"))
        save(root / (lang + ".tex"), tex)
    print("Created", root)


def distinct(keys, context):
    counts = Counter(keys)
    dup = [k for k, n in counts.items() if n > 1]
    require(not dup, f"{context}: duplicate {dup}")
    return set(counts)


def clean(text):
    return re.sub(r"(?<!\\)%[^\n]*", "", text)


def tex(root, strict=True, languages=None):
    bib = read(root / "library.bib")
    keys = distinct(re.findall(r"(?im)^\s*@(?!comment\b|string\b|preamble\b)\w+\s*[\{(]\s*([^,\s]+)\s*,", bib), "library.bib")
    paths = [root / (lang + ".tex") for lang in ("zh", "en")
             if (lang in languages if languages is not None else (root / (lang + ".tex")).is_file())]
    require(paths, "Expected zh.tex or en.tex")
    baseline = None
    for p in paths:
        raw = read(p)
        body = clean(raw)
        cites = {k.strip() for group in re.findall(r"\\(?:cite[tp]?|textcite|parencite)\*?(?:\[[^\]]*\]){0,2}\s*\{([^{}]+)\}", body)
                 for k in group.split(",")}
        labels = distinct(re.findall(r"\\label\{([^{}]+)\}", body), p.name)
        refs = set(re.findall(r"\\(?:auto|eq|page)?ref\{([^{}]+)\}", body))
        require(not (cites - keys), f"{p.name}: missing bibliography {sorted(cites - keys)}")
        require(not (refs - labels), f"{p.name}: unknown labels {sorted(refs - labels)}")
        stats = {x: len(re.findall(r"\\begin\{" + x + r"\*?\}", body)) for x in ("figure", "table", "equation")}
        print(p.name, len(cites), "cited /", len(keys), "bibliography.", len(labels), "labels.", stats)
        if strict:
            require(cites and cites == keys, f"{p.name}: empty or uncited {sorted(keys - cites)}")
            require("% DRAFT:" not in raw, f"{p.name}: unfinished draft markers")
            if baseline is not None:
                require(baseline == labels, f"{p.name}: bilingual labels differ {sorted(baseline ^ labels)}")
            baseline = labels
    return keys


def table(root, name, strict):
    with (root / (name + ".csv")).open(encoding="utf-8-sig", newline="") as fp:
        reader = csv.DictReader(fp)
        require(reader.fieldnames == SCHEMA[name].split(), f"{name}: invalid header")
        data = []
        for row in reader:
            loc = f"{name}:{reader.line_num}"
            require(None not in row and None not in row.values(), f"{loc}: invalid field count")
            row = {k: v.strip() for k, v in row.items()}
            if strict:
                for k, val in row.items():
                    require(val or k == "logo_source", f"{loc}: missing {k}")
            data.append(row)
    return data


def check(root, strict):
    langs = json.loads(read(root / "survey.json"))["languages"]
    require(langs in (["zh"], ["en"], ["zh", "en"]), "Invalid languages")
    bib = tex(root, strict, langs)
    rows = {k: table(root, k, strict) for k in SCHEMA}
    for row in rows["search"]:
        date.fromisoformat(row["date"])
    distinct([r["key"] for r in rows["works"]], "works")
    for r in rows["works"]:
        require(r["status"] in ("include", "exclude", "pending"), f"Bad status {r['key']}")
    included = {r["key"] for r in rows["works"] if r["status"] == "include"}
    if strict:
        require(all(rows[k] for k in ("search", "works", "claims")), "Missing searches, works or claims")
        require(included == bib, f"Works vs bibliography {sorted(included ^ bib)}")
    distinct([r["id"] for r in rows["claims"]], "claims")
    for r in rows["claims"]:
        require(r["kind"] in ("reported", "recomputed", "inference", "proposal"), f"Bad kind {r['id']}")
        require({k.strip() for k in r["keys"].split("|")} <= included, f"Unknown evidence key in {r['id']}")
    nodes = rows["nodes"]
    months = {r["key"]: r["month"] for r in nodes}
    require(distinct([r["key"] for r in nodes], "nodes") <= included, "Unknown timeline node")
    for k, month in months.items():
        require(re.fullmatch(r"\d{4}-(0[1-9]|1[0-2])", month), f"Bad month {k}")
    distinct([(r["source"], r["target"], r["component"]) for r in rows["edges"]], "edges")
    for r in rows["edges"]:
        a, b = r["source"], r["target"]
        require(a != b and {a, b} <= months.keys(), f"Bad edge {a} -> {b}")
        require(months[a] <= months[b], f"Reverse chronology {a} -> {b}")
        require(r["kind"] in ("method", "data", "verification", "idea"), f"Bad edge kind {a} -> {b}")
    print("Strict" if strict else "Draft", {k: len(v) for k, v in rows.items()})


def freeze(dest, paths):
    distinct([p.name.casefold() for p in paths] + ["sha256.json"], "packet")
    require(all(p.is_file() and not p.is_symlink() for p in paths), "Use individual regular files")
    dest.mkdir(parents=True, exist_ok=False)
    hashes = {}
    for p in paths:
        out = dest / p.name
        shutil.copyfile(p, out)
        hashes[p.name] = hashlib.sha256(out.read_bytes()).hexdigest()
    save(dest / "sha256.json", json.dumps(hashes, indent=2, ensure_ascii=False) + "\n")
    print("Frozen", len(hashes), "files. Manually check anonymization.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="cmd", required=True)
    for name in ("new", "check", "tex", "freeze"):
        sub = commands.add_parser(name)
        sub.add_argument("path", type=Path)
        if name == "new":
            sub.add_argument("--lang", choices=["zh", "en", "both"], default="both")
            sub.add_argument("--topic", required=True)
            sub.add_argument("--title-en")
        elif name == "check":
            sub.add_argument("--strict", action="store_true")
        elif name == "freeze":
            sub.add_argument("files", nargs="+", type=Path)
    args = parser.parse_args()
    try:
        if args.cmd == "new":
            new(args)
        elif args.cmd == "check":
            check(args.path, args.strict)
        elif args.cmd == "tex":
            tex(args.path)
        else:
            freeze(args.path, args.files)
    except (OSError, ValueError, KeyError, csv.Error) as err:
        parser.error(str(err))


if __name__ == "__main__":
    main()
