# Survey Writer

一个写学术综述的 Codex Skill。从已有综述尚未回答的问题出发，组织选文、技术分类、方法比较、证据复算、中英文稿和独立复审。工作流提炼自一篇 GPU Kernel 生成综述，也适用于其他技术方向。

[写作入口](skills/survey-writer/SKILL.md) · [研究方法](skills/survey-writer/references/research.md) · [图表](skills/survey-writer/references/figures.md) · [Kernel 案例](skills/survey-writer/references/kernel.md) · [复审](skills/survey-writer/references/delivery.md)

## 安装

需要 Python 3.10 或以上版本。安装器只复制技能目录。默认位置是 CODEX_HOME 下的 skills/survey-writer，未设置时为 ~/.codex/skills/survey-writer。

```sh
git clone https://github.com/taishan1994/survey-writer.git
cd survey-writer
python install.py
```

重新打开 Codex 会话后可用 `$survey-writer`。更新时运行 `git pull --ff-only` 和 `python install.py --update`，有差异的旧版保存在技能目录外的 skill-backups 下。也可直接使用仓库内的 [SKILL.md](skills/survey-writer/SKILL.md)。

## 给 Codex 的任务示例

> 使用 $survey-writer 写一篇推理服务 KV Cache 复用综述。先查同题综述还没有回答的问题。重点比较跨请求、跨实例和跨层复用在什么负载下有效。采用 NeurIPS 长篇预印本格式，交付中英文、方法表、分类图和带原文依据的技术演进图。

> 使用 $survey-writer 更新当前综述。补查最近三个月的工作，按首次公开时间融入原图，保留有依据的技术继承关系。检查新增论文是否改变原结论，给出变更和复算记录。

> 使用 $survey-writer 对现有综述做独立预审和修订。一个全新审稿人只看匿名稿件与学术附件，另一人负责修改。对照最相近的综述找出重复贡献，重算核心结论，再核对双语定稿。

## 一篇综述如何形成

|要回答的问题|建议留下的材料|
|---|---|
|已有综述覆盖了什么|同题综述、原文位置、可重查的实例和本文增量|
|哪些研究属于同一类|问题定义、分类准则、跨类实例、方法专表|
|技术怎样演进|首发日期、署名机构、官方标识出处和每条技术继承边的后作证据|
|结论为何改变|原文报告、复算、推断和拟议实验各自的证据与边界|
|修改是否解决问题|匿名冻结稿、逐项回复、重新核算与编译检查|

[论证方法](skills/survey-writer/references/synthesis.md)详述如何用对照、反例和敏感性分析组织段落。当前案例的篇幅和文献量不构成其他课题的最低要求。

## 命令行工具

```sh
python skills/survey-writer/scripts/survey.py new ../cache-survey --topic "推理缓存复用综述" --title-en "Cache Reuse for Inference" --lang both
python skills/survey-writer/scripts/survey.py check ../cache-survey
```

填写研究问题、检索记录、选文、判断、节点和连线，改写 TeX 骨架。完成后运行以下命令。冻结前人工检查匿名性，输出目录必须尚不存在。

```sh
python skills/survey-writer/scripts/survey.py check ../cache-survey --strict
python skills/survey-writer/scripts/survey.py tex ../cache-survey
python skills/survey-writer/scripts/survey.py freeze ../review-v1 ../cache-survey/zh.pdf ../cache-survey/en.pdf
```

工具只负责建目录和检查材料。实际文献检索和写作由 Codex 在任务中完成。详见[表格字段、编译和检查边界](skills/survey-writer/references/workspace.md)。需要 XeLaTeX 和 BibTeX 才能生成 PDF。未附带会议模板、PaperBanana、Best Paper Skills 或审稿服务。工具可用性与实际调用情况应在项目中据实说明。

## 运行案例和测试

```sh
python examples/kernel/replay.py
python -m unittest discover -s tests -b
python tests/compile_demo.py
```

[Kernel 示例](examples/kernel/README.md)展示同一批候选程序在三种交付方式下的排名变化。单元测试只用标准库。最后一条是可选的中文和英文编译测试，需要 TeX 环境。已安装 PyMuPDF 时还会检查 PDF 中的实际标题。传入 `--style path/to/neurips_2026.sty` 可测试已有会议模板。仅使用可信的本地样式文件。
