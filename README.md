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

## 已内置的两个上游项目

安装一次即可使用写作模块和绘图流程。默认由当前 Codex 会话处理模型请求，无需额外配置 Google 或 OpenRouter 密钥。

|项目|在综述中的用法|
|---|---|
|[Best Paper Skills](https://github.com/RLCL-EIT/Best_Paper_skills)|按检索、提纲、正文、会议格式、表格、润色、压缩、核查、审稿、修订十个阶段选取模块，加载写作规则后由 Codex 对实际稿件执行|
|[PaperBanana](https://github.com/dwzhu-pku/PaperBanana)|接入参考图检索、规划、样式、渲染、审图五个角色。示意图用当前会话的图片生成工具。定量图由受限的本地 Matplotlib 后端生成 PDF 和 PNG|

[集成说明与操作步骤](skills/survey-writer/references/integrations.md) · [固定版本、许可与适配范围](skills/survey-writer/THIRD_PARTY.md)

绘图依赖可装在已有 Python 虚拟环境。以下命令验证随包文件、查看写作模块并绘制 Kernel 案例。

```sh
python -m pip install -r skills/survey-writer/requirements.txt
python skills/survey-writer/scripts/writing.py verify
python -X utf8 skills/survey-writer/scripts/writing.py draft --list
python skills/survey-writer/scripts/illustrate.py plot examples/kernel/figure.json work/kernel --intent "P minus E by delivery rule"
```

示意图流程按阶段保存。由 Codex 读取每一步请求并写入对应结果。命令行出现 `AWAITING CODEX` 时返回 10，表示等待当前会话完成下一步。脚本本身不会发送稿件或联网调用模型。没有可保存图片的生成工具时，可生成绘图说明并复核已有图。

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

实际文献检索和写作由 Codex 在任务中完成。详见[表格字段、编译和检查边界](skills/survey-writer/references/workspace.md)。双语正文编译需要 XeLaTeX 和 BibTeX。仓库未附带会议模板或外部审稿服务。工具可用性与实际调用情况应在项目中据实说明。

## 运行案例和测试

```sh
python examples/kernel/replay.py
python -m unittest discover -s tests -b
python tests/compile_demo.py
```

[Kernel 示例](examples/kernel/README.md)展示同一批候选程序在三种交付方式下的排名变化。未装绘图依赖时会跳过对应的集成测试。最后一条是可选的中文和英文编译测试，需要 TeX 环境。已安装 PyMuPDF 时还会检查 PDF 中的实际标题。传入 `--style path/to/neurips_2026.sty` 可测试已有会议模板。仅使用可信的本地样式文件。
