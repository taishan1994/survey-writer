"""Exchange each upstream model request with the invoking Codex session."""
import base64
import hashlib
import json
from pathlib import Path
from types import SimpleNamespace

types = SimpleNamespace(GenerateContentConfig=SimpleNamespace)
session = None


class AwaitingResponse(Exception):
    pass


def digest(data):
    return hashlib.sha256(data).hexdigest()


def save(path, data):
    if path.exists():
        if path.read_bytes() != data:
            raise ValueError(f"Different existing artifact {path}. Use a new output folder for changed inputs.")
    else:
        with path.open("xb") as out:
            out.write(data)


def exchange(text, attached, suffix="md"):
    root, stage, _ = session
    stem = root / stage
    names = []
    for i, raw in enumerate(attached):
        name = root / f"{stage}-{i+1}-{digest(raw)[:12]}.jpg"
        save(name, raw)
        names.append(name.name)
    if names:
        text += "\n\nOpen these local images in order before answering:\n" + "\n".join(names)
    prompt = stem.with_suffix(".request.md")
    save(prompt, (text.strip() + "\n").encode())
    reply = stem.with_suffix(".reply." + suffix)
    if not reply.is_file():
        raise AwaitingResponse(f"Read {prompt} and provide {reply}")
    if suffix == "png":
        from PIL import Image
        with Image.open(reply) as im:
            if im.format != "PNG":
                raise ValueError("Use a genuine PNG image")
            im.verify()
        return base64.b64encode(reply.read_bytes()).decode()
    answer = reply.read_text(encoding="utf-8-sig").strip()
    if not answer:
        raise ValueError(f"Empty response: {reply}")
    if suffix == "json":
        obj = json.loads(answer)
        if not isinstance(obj, dict):
            raise ValueError("Expected a JSON object")
        if "critic" in stage:
            for k in ("critic_suggestions", "revised_description"):
                if not isinstance(obj.get(k), str) or not obj[k].strip():
                    raise ValueError(f"Missing {k} in {reply}")
            if (obj["critic_suggestions"] == "No changes needed.") != (obj["revised_description"] == "No changes needed."):
                raise ValueError("Return both critique and revision, or both exact no-change strings.")
        else:
            targets = obj.get("top10_diagrams")
            if not isinstance(targets, list) or not targets or len(targets) > 10 or any(
                    not isinstance(x, str) or x not in session[2] for x in targets) or len(set(targets)) != len(targets):
                raise ValueError("Return distinct known top10_diagrams IDs")
    return answer


async def call_model_with_retry_async(model_name, contents, config, **kwargs):
    stage = session[1]
    if "render" in stage:
        return [json.dumps(session[2], ensure_ascii=False, allow_nan=False)]
    texts = [config.system_instruction]
    images = []
    for item in contents:
        if item["type"] == "text":
            texts.append(item["text"])
        else:
            images.append(base64.b64decode(item.get("image_base64") or item["source"]["data"]))
    json_stage = "critic" in stage or "retrieve" in stage
    if json_stage:
        texts.append("Write a strict JSON object only, with no Markdown fences or trailing commas.")
    return [exchange("\n\n".join(texts), images, "json" if json_stage else "md")]


def assert_not_local_openai_image_model(model, **kwargs):
    if model != "codex-image":
        raise ValueError("Expected the local image handoff")


async def dispatch_image_generation(model, prompt, system_prompt, aspect_ratio, image_size, **kwargs):
    return [exchange(f"{system_prompt}\n\n{prompt}\n\nAspect ratio {aspect_ratio}. Target {image_size}.", [], "png")]
