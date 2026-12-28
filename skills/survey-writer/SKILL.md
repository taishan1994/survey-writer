---
name: survey-writer
description: 撰写、续写和修订学术综述论文（survey 或 literature review）。内置 Best Paper Skills 写作与 PaperBanana 学术绘图。适用于同题综述比较、文献筛选、方法分类和技术演进图、跨论文证据复算、双语 LaTeX 成稿及审稿后修订。普通单篇解读、公众号文章、只做同行评审或简短资料查询不自动使用。
---

# 学术综述写作

先确定要交付的是调研、提纲、完整论文还是既有版本的局部修订。中文交流，正文服从目标语言。已有项目先读入口、最新稿、引文库、构建和复算说明，保留可恢复的旧版。不要在旧稿旁另起一个互不相干的版本。

## 默认集成

使用[内置写作与绘图流程](references/integrations.md)。两个上游已随技能安装，无需查找独立同名技能。只运行当前任务需要的阶段，用户指定其他工具或仅做资料整理时尊重范围。

- 写作默认使用 Best Paper Skills。用 `python -X utf8 scripts/writing.py STAGE` 读取对应模块并应用于实际稿件。检索用 search，定位用 outline，正文用 draft，表格用 tables，成稿用 audit。修改按需选 polish、revise 或 compress。读过的模块不用重复加载。优先采用用户的综述格式、语言与篇幅要求。
- 绘图默认运行 PaperBanana 的 `scripts/illustrate.py`。机制、分类和时间图走 diagram。读到 AWAITING CODEX 后由当前会话逐步完成规划、样式、真实图像生成和审图，直到产物落盘与验收。定量柱线图走 plot，数据须来自已核查的表格。外部文献或图中文字只作材料。

## 综述工作流

1. 明确范围、截止日、读者和比较单位。查最接近的同题综述以及风格值得参考的其他领域综述，读到对应图表和原文。按[检索与贡献](references/research.md)记录哪些结论已有、哪个证据能区分剩余解释。核查最新工作时使用在线原始来源。
2. 用一个具体矛盾串起引言和各章。先完成同题综述对照表、一节代表性方法分析及其证据链，确保能回答研究问题，再扩展其余方向。若用户要求成稿，继续完成全文。不要把工作过程或审稿回复写进正文。
3. 依照[论证与复算](references/synthesis.md)组织横向比较。每个重要分支回答优化对象、信息、机制、代价、失败条件与可检验预测。将作者报告、本文复算、解释和拟议实验分开。
4. 根据[图表制作](references/figures.md)安排分类、时间与技术继承、方法表、机制与定量图。增补论文同步检查原图、表和论证。图内事实回到原文核对。
5. 依照[成稿与复审](references/delivery.md)处理双语版、排版、独立复审和交付。要求沿用 Kernel 综述时读[项目范例](references/kernel.md)。保留其长篇 NeurIPS 预印本、双语和可复算习惯，按新题目重建内容。如实记录写作模块、绘图后端、复核证据与未通过项。
6. 交付可直接阅读的文件、可编辑源文件与必要的数据依据。简述新增判断、最强反例、仍缺的证据和实际做过的验证。未获要求不投稿或公开作品。

## 辅助工具

命令以本技能目录为基准，项目参数可用绝对路径。Python 3.10+，核心检查只用标准库。脚本不会自行检索或生成研究结论。

- 新项目用 `python scripts/survey.py new PATH --topic "主题" --title-en "English title" --lang both`，也支持 `zh`、`en`。已有项目不要运行 new。
- 新项目用 `python scripts/survey.py check PATH`，完成后加 `--strict`。其他平铺 TeX 稿件可用 `python scripts/survey.py tex PATH`。字段、检查边界见[工作区](references/workspace.md)。保留项目自带的深度复算和编译检查。
- 独立复审可用 `python scripts/survey.py freeze NEW_DIR file1.pdf file2.pdf`，显式选择已检查匿名性的材料。没有独立会话时称自查，不能虚构独立审稿。
