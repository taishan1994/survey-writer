"""Deterministic plotting backend for reviewed data. No eval or generated Python."""
import base64
import io
import json
import math
import textwrap


def validate(spec):
    if not isinstance(spec, dict) or set(spec) != {"kind", "categories", "series", "unit"}:
        raise ValueError("Expected kind, categories, series, unit")
    kind, x, series = spec["kind"], spec["categories"], spec["series"]
    if kind not in ("bars", "lines") or not isinstance(x, list) or not 1 <= len(x) <= 24:
        raise ValueError("Expected bars or lines and 1 to 24 categories")
    if not isinstance(series, dict) or not 1 <= len(series) <= 6:
        raise ValueError("Expected 1 to 6 series")
    if any(not isinstance(v, str) or not v.strip() or len(v) > 100 for v in [*x, *series, spec["unit"]]):
        raise ValueError("Use nonempty labels of at most 100 characters")
    if len(set(x)) != len(x):
        raise ValueError("Duplicate category")
    for values in series.values():
        if not isinstance(values, list) or len(values) != len(x) or not all(
                type(v) in (int, float) and math.isfinite(v) for v in values):
            raise ValueError("Each series must supply one finite number per category")


def render_spec(raw):
    import matplotlib as mpl
    mpl.use("Agg")
    from matplotlib import pyplot as plt, font_manager
    from . import bridge
    s = json.loads(raw)
    validate(s)
    cats, series = s["categories"], s["series"]
    fonts = {f.name for f in font_manager.fontManager.ttflist}
    fallback = [f for f in ("Microsoft YaHei", "Noto Sans CJK SC", "SimHei", "PingFang SC") if f in fonts]
    if any("\u3400" <= c <= "\u9fff" for c in raw) and not fallback:
        raise ValueError("Install a CJK font such as Noto Sans CJK SC")
    with mpl.rc_context({"text.usetex": False, "text.parse_math": False, "pdf.fonttype": 42,
                         "font.family": ["DejaVu Sans"] + fallback, "axes.spines.top": False,
                         "axes.spines.right": False, "font.size": 10}):
        fig, ax = plt.subplots(figsize=(max(6.2, 0.8*len(cats)), 3.65))
        colors = ["#205E95", "#BD520E", "#008576", "#7A5195", "#A63751", "#45586B"]
        width = .72/len(series)
        ax.set_axisbelow(True)
        ax.yaxis.grid(color="#E3E9ED", linewidth=.65)
        for i, (name, vals) in enumerate(series.items()):
            if s["kind"] == "bars":
                bars = ax.bar([j+(i-(len(series)-1)/2)*width for j in range(len(cats))], vals,
                              width*.94, label=name, color=colors[i])
                if len(cats)*len(series) <= 14:
                    ax.bar_label(bars, padding=3, fontsize=9)
            else:
                ax.plot(range(len(cats)), vals, marker="osD^vP"[i], label=name, color=colors[i])
        ax.axhline(0, linewidth=.7, color="#475564")
        ax.set_xticks(range(len(cats)), ["\n".join(textwrap.wrap(c, 18)) for c in cats],
                      rotation=35 if len(cats) > 6 else 0)
        ax.set_ylabel(s["unit"])
        ax.margins(y=.18)
        ax.legend(frameon=False, ncol=min(3, len(series)), loc="lower center", bbox_to_anchor=(.5, 1.0))
        fig.tight_layout()
        root, stage, _ = bridge.session
        try:
            for ext in ("pdf", "png", "jpg"):
                out = io.BytesIO()
                opts = {"metadata": {"CreationDate": None}} if ext == "pdf" else {}
                fig.savefig(out, format=ext, dpi=300, bbox_inches="tight", **opts)
                if ext != "jpg":
                    bridge.save(root / (stage + "." + ext), out.getvalue())
            return base64.b64encode(out.getvalue()).decode()
        finally:
            plt.close(fig)
