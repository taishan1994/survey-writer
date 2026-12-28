"""Generate the Awesome list from the survey's frozen paper inventory."""
from pathlib import Path
import argparse
import csv
import re

ROOT = Path(__file__).resolve().parent
PAPER = ROOT / "paper"
GROUPS = [
    ("surveys", "Surveys & Perspectives", "综述与研究视角", "相关综述",
     "哪些问题已有综述讨论过？先读同题综述，再按研究对象扩展到编译器、代码生成和推理系统。", {
         185: "从学习、搜索与执行反馈认识自动生成内核的主要路线。",
         251: "比较不同硬件平台上的生成方法与评测口径。",
         250: "从高性能算子的生成和优化两端梳理 LLM 方法。"}),
    ("llms", "LLMs & Training", "大模型训练与代码生成", "训练与代码生成 训练与反馈 语言模型训练与代码生成",
     "训练时奖励什么，模型才能在下一次提交中利用反馈？对应综述第 5 节。", {
         206: "将高层优化提案与底层代码实现分开，适合与下节的 QiMeng-KernelAgent 对读。",
         7: "用多轮强化学习研究 CUDA 内核从首次生成到迭代修正的过程。",
         28: "考察规模化智能体强化学习如何使用可执行任务与性能奖励。",
         172: "提供 CUDA 训练轨迹，可追踪工具请求是否真正带回新信息。"}),
    ("agents", "Multi-Agent Systems", "多智能体与协作机制", "智能体协作与记忆 智能体与工具 智能体与性能诊断",
     "谁提出计划，谁能看到性能反馈，谁确认最终代码遵循计划？对应综述第 7 节。", {
         99: "上层用 PlanDSL 与 FPA 修改计划，下层检查 CUDA 实现是否按计划执行。见第 7.8 节。",
         36: "区分规划、编码与调试的职责，结合搜索消融分析团队收益。",
         11: "让团队组织随任务演化。公开记录可定位消息、补丁与最终验收。",
         184: "把生成系统拆成可替换组件，便于比较组件组合与整体效果。",
         207: "通过工作区保存跨会话的状态，检验重启上下文是否影响优化。"}),
    ("search", "Search & Profiling", "推理时搜索与硬件反馈", "推理时搜索与反馈 搜索与测量",
     "预算相同时，如何选择下一个候选，何时回退到历史版本？对应综述第 6 节。", {
         12: "考察生成时如何共同更新内核与指导搜索的内部模型。",
         132: "用硬件反馈引导多臂老虎机分配搜索机会。",
         229: "分析推测式内核搜索如何在预算约束下评估分支价值。",
         183: "将二进制级追踪接入内核优化，提供定位性能瓶颈的证据。"}),
    ("compilers", "Compilers & DSLs", "编译器、表示与自动调优", "编译表示与张量变换 编译器与并行编程 编译与程序搜索 编程模型与访存分析",
     "表示决定生成器能够改写哪些决策，也决定编译器还能检查什么。对应综述第 3–4 节。", {
         21: "从深度学习编译栈理解计算图、算子与后端之间的分工。",
         199: "研究如何在较大的张量程序空间中搜索高性能调度。",
         152: "以分块计算的中间表示理解生成代码与硬件映射的边界。"}),
    ("verification", "Correctness & Verification", "正确性与验证", "等价与并发验证 形式化验证",
     "通过测试能否排除未写回、数据竞争或利用判定器漏洞的实现？对应综述第 8 节。", {
         222: "审计生成内核的验证器，检查其是否真正覆盖算子契约。",
         52: "结合测试、归约与证明研究跨语言的 GPU 内核验证。",
         176: "检查现代 GPU 内核中并发读写可能引入的数据竞争。"}),
    ("benchmarks", "Benchmarks & Portability", "评测基准与跨平台迁移", "验证与基准 评测基准 评测与跨平台",
     "任务粒度、参照实现和可计时集合如何改变结果？对应综述第 8–9 节。", {
         123: "以 PyTorch 任务测试生成代码的正确性和速度。下方提供十轮记录复算。",
         157: "从多设备评估切入，比较全量达标数与共同任务的配对结果。",
         174: "用真实推理系统的任务定义与测量连接内核开发和部署。"}),
    ("deployment", "Kernels & Deployment", "专用内核与系统部署", "部署与专用算子 分派与部署 模型加速",
     "局部加速能否转化为吞吐提升？还需考虑融合、分派、显存与服务负载。对应综述第 10 节。", {
         29: "从存储层次与 I/O 成本理解专用注意力内核的设计。",
         198: "通过融合丢失与 KV 容量变化解释局部提速和吞吐下降为何能同时发生。",
         257: "把多智能体自改进从单算子扩展到生产推理服务。"}),
    ("statistics", "Measurement & Bounds", "统计方法与可识别范围", "列联表与统计界限",
     "只有边际计数时，能否判断两组在共同有效任务上的差异？本组提供第 9 节与附录 D 的方法背景。", {
         258: "由边际总数推导列联表单元格的范围。",
         259: "用性能剖面比较多种优化方法，观察结论对容忍门槛的敏感性。"})
]

# Each source gets one primary reading path. Keep the original research labels in papers.csv.
MOVE = {
    "verification": {14, 139, 170, 176, 213, 222, 226, 227, 237},
    "deployment": {29, 179},
    "statistics": {259},
    "agents": {89, 228},
    "search": {165, 183, 238, 65, 137},
    "benchmarks": {189},
    "llms": {216},
}


def table(name):
    with (PAPER / name).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.reader(f))[1:]


def title(row):
    return row[3].replace(r"$\mu$", "μ").replace("\x60", "‘").replace("'", "’")


def bullet(row, note=""):
    link = row[9]
    suffix = ""
    if link.startswith("https://arxiv.org/abs/"):
        suffix = " · [PDF](" + link.replace("/abs/", "/pdf/") + ")"
    if note:
        suffix += " — " + note
    return f"- \x60{row[6][:7]}\x60 [{title(row)}]({link}){suffix}"


def generate():
    rows = table("papers.csv")
    bib = (PAPER / "library.bib").read_text(encoding="utf-8-sig")
    assert len(rows) == len(set(r[9] for r in rows)) == 268
    assert [r[9] for r in rows] == re.findall(r"  url=\{([^}]+)\}", bib)
    paths = {tag: slug for slug, _, _, tags, *_ in GROUPS for tag in tags.split()}
    overrides = {n: slug for slug, numbers in MOVE.items() for n in numbers}
    assert len(overrides) == sum(map(len, MOVE.values()))
    records = {int(r[0]): r for r in rows}
    assert set(records) == set(range(1, len(rows)+1))
    groups = {g[0]: [] for g in GROUPS}
    for n, row in records.items():
        groups[overrides.get(n, paths[row[2]])].append(n)
    nav = []
    sections = []
    for slug, en, zh, _, intro, picks in GROUPS:
        ids = groups[slug]
        assert set(picks) <= set(ids), (slug, set(picks)-set(ids))
        nav.append(f"- [{en} · {zh}](#{slug}) ({len(ids)})")
        lines = [f'<a id="{slug}"></a>', "", f"## {en} · {zh}", "", intro, ""]
        lines.extend(bullet(records[n], note) for n, note in picks.items())
        rest = [n for n in sorted(ids, key=lambda i: records[i][6], reverse=True) if n not in picks]
        lines += ["", "<details>", f"<summary>展开其余 {len(rest)} 项文献 · More papers</summary>", ""]
        lines.extend(bullet(records[n]) for n in rest)
        lines += ["", "</details>", "", "[↑ Contents](#contents)", ""]
        sections += lines
    template = (ROOT / "index.md.in").read_text(encoding="utf8")
    return template.replace("{{CONTENTS}}", "\n".join(nav)).replace("{{PAPERS}}", "\n".join(sections))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    target = ROOT / "README.md"
    result = generate()
    if parser.parse_args().check:
        if target.read_text(encoding="utf8") != result:
            raise SystemExit("Regenerate the catalog with build_index.py")
    else:
        target.write_text(result, encoding="utf8", newline="\n")
