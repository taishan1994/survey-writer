"""PaperBanana with resumable Codex handoffs and an offline quantitative renderer."""
import argparse
import asyncio
import base64
import json
import shutil
import tempfile
from pathlib import Path
from types import SimpleNamespace

from paperbanana import bridge
from paperbanana.critic_agent import CriticAgent
from paperbanana.planner_agent import PlannerAgent
from paperbanana.plot import validate
from paperbanana.retriever_agent import RetrieverAgent
from paperbanana.stylist_agent import StylistAgent
from paperbanana.visualizer_agent import VisualizerAgent

PB = Path(__file__).resolve().parent / "paperbanana"


def save_json(path, obj):
    bridge.save(path, (json.dumps(obj, ensure_ascii=False, indent=2, allow_nan=False) + "\n").encode())


def references(folder, work):
    from PIL import Image
    rows = json.loads((folder / "references.json").read_text(encoding="utf-8-sig"))
    if not isinstance(rows, list) or not 1 <= len(rows) <= 200:
        raise ValueError("Provide 1 to 200 local diagram examples")
    pool = work / "data/PaperBananaBench/diagram"
    pool.mkdir(parents=True)
    ids = []
    for i, row in enumerate(rows):
        if not isinstance(row, dict) or set(row) != {"id", "content", "visual_intent", "image"}:
            raise ValueError("Expected id, content, visual_intent and image")
        if not all(isinstance(v, str) and v.strip() for v in row.values()) or row["id"] in ids:
            raise ValueError("Provide nonempty strings and unique IDs")
        ids.append(row["id"])
        path = (folder / row.pop("image")).resolve()
        if not path.is_relative_to(folder.resolve()):
            raise ValueError("Reference must stay inside its directory")
        name = f"ref-{i}.jpg"
        with Image.open(path) as im:
            im.thumbnail((1600, 1600))
            im.convert("RGB").save(pool / name, quality=92)
        row["path_to_gt_image"] = name
    save_json(pool / "ref.json", rows)
    return ids


async def run(args, work):
    root = args.out.resolve()
    source = args.source.read_text(encoding="utf-8-sig").strip()
    if not source or not args.intent.strip():
        raise ValueError("Nonempty source and intent required")
    task = args.task
    if task == "plot":
        source = json.loads(source)
        validate(source)
    elif not args.assisted:
        raise ValueError("Diagrams require the assisted workflow")
    if args.refs and task != "diagram":
        raise ValueError("Local reference retrieval is for diagrams")
    root.mkdir(parents=True, exist_ok=True)
    ids = references(args.refs, work) if args.refs else []
    save_json(root / "input.json", dict(content=source, visual_intent=args.intent, task=task,
              assisted=args.assisted, refs=ids, ratio=args.ratio))
    cfg = SimpleNamespace(task_name=task, temperature=0.3, main_model_name="codex",
                          image_gen_model_name="codex-image", planner_metaphor=False,
                          max_critic_rounds=1, work_dir=work)
    data = {"content": source, "visual_intent": args.intent}
    key = f"target_{task}"
    desc = args.intent
    if args.assisted:
        bridge.session = root, "01-retrieve", ids
        await RetrieverAgent(exp_config=cfg).process(data, retrieval_setting="auto" if ids else "none")
        if ids and not data["top10_references"]:
            raise ValueError("No valid references selected")
        bridge.session = root, "02-plan", None
        cfg.work_dir = work
        await PlannerAgent(exp_config=cfg).process(data)
        cfg.work_dir = PB
        bridge.session = root, "03-style", None
        await StylistAgent(exp_config=cfg).process(data)
        desc = data[key + "_stylist_desc0"]
    base = key + "_stylist_desc0"
    for i in range(1 + (args.rounds if args.assisted else 0)):
        stage = f"04-render-{i}"
        bridge.session = root, stage, source
        render = {base: desc, "additional_info": {"rounded_ratio": args.ratio, "image_size": "2k"}}
        await VisualizerAgent(exp_config=cfg).process(render)
        jpg = render.get(base + "_base64_jpg")
        if not jpg:
            raise ValueError("Visualizer produced no image")
        file = stage + (".reply.png" if task == "diagram" else ".pdf")
        status = "rendered"
        if args.assisted:
            bridge.session = root, f"05-critic-{i}", None
            review = await CriticAgent(exp_config=cfg).process(dict(data, **render))
            changes = review[key + "_critic_suggestions0"]
            if changes == "No changes needed.":
                status = "reviewed"
            elif task == "diagram" and i < args.rounds:
                desc = review[key + "_critic_desc0"]
                if desc == render[base]:
                    raise ValueError("Revised description must change when critique requires edits")
                continue
            else:
                status = "revision-needed"
        report = dict(status=status, artifact=file, renderer="Codex image handoff" if task == "diagram"
                      else "declarative Matplotlib", sha256=bridge.digest((root/file).read_bytes()),
                      retrieved=data.get("top10_references", []), revisions=i)
        save_json(root / ("result-" + str(i) + ".json"), report)
        print(json.dumps(report, ensure_ascii=False))
        return


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("task", choices=["plot", "diagram"])
    ap.add_argument("source", type=Path)
    ap.add_argument("out", type=Path)
    ap.add_argument("--intent", required=True)
    ap.add_argument("--refs", type=Path, help="Folder containing references.json and reference images")
    ap.add_argument("--ratio", choices=("16:9", "3:2", "21:9", "4:3"), default="16:9")
    ap.add_argument("--rounds", type=int, choices=range(4), default=1, help="Maximum additional diagram revisions")
    ap.add_argument("--assisted", action="store_true", help="Add planning, style and critique to a fixed chart")
    args = ap.parse_args()
    args.assisted = args.assisted or args.task == "diagram"
    try:
        with tempfile.TemporaryDirectory() as tmp:
            asyncio.run(run(args, Path(tmp)))
    except bridge.AwaitingResponse as e:
        print("AWAITING CODEX:", e)
        return 10
    except (ValueError, OSError, ImportError, KeyError, TypeError) as e:
        ap.error(str(e))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
