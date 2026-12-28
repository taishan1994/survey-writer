# 工作区与检查边界

运行 `python scripts/survey.py new ../my-survey --topic "中文题目" --title-en "English title" --lang both`。目标目录必须尚不存在。先填 plan.md，改写两份 TeX 骨架并删除已完成的 DRAFT 注释。默认以 XeLaTeX 编译，中文需要 xeCJK 和 Fandol。若要使用 NeurIPS 2026 预印本，在项目根放入经核验的官方 neurips_2026.sty，并确认 TeX 环境具备 environ、trimspaces 等模板依赖。缺少时模板回退为 article，不可称已使用会议样式。其他年份按官方模板调整。中英文共享 library.bib，每条 BibTeX 记录另起一行。勿用 nocite 全引。

在项目目录分别运行 `xelatex -no-shell-escape -halt-on-error zh.tex`、`bibtex zh`、再两次 XeLaTeX，英文换成 en。检查 .log 和 .blg，特别是字体、Unicode、长 URL、引用和越界。仅在自己控制的源码中编译。

## UTF-8 CSV

使用 CSV 库或表格工具写入，字段内含逗号时引用整格。首行及顺序由 new 生成。

- search.csv 逐次检索，date 用 YYYY-MM-DD，database、query 和 screening 记来源、查询和真实筛选过程。没有完整日志时如实记录。
- works.csv 的 key 是区分大小写的 BibTeX 键。title、url、version、status、reason 记录题名、来源、所读版本、include/exclude/pending 与原因。纳入的记录才进书目。
- claims.csv 每条主要判断取稳定 id。kind 取 reported、recomputed、inference、proposal。keys 用竖线分隔支持或促成该判断的文献键，locator 指向具体章节、表或脚本输入，unit 写单位和分母，claim 与 limit 分开。定性判断可写比较对象。
- nodes.csv 仅记录已核实月份的时间图节点，key 取已纳入文献，branch、month（YYYY-MM）、date_source、affiliation、affiliation_source 分开，logo_source 可空。不确定月份的作品保留在文献表中，图上另注。复杂多机构或非论文节点用项目扩展表。
- edges.csv 的 source、target 为节点键，kind 取 method、data、verification、idea，component 写短标签，locator 和 url 指向后作证明复用的原文。检查拒绝自环和逆月。同月先后、是否循环与证据强度还要人工核查。

`check PATH` 支持尚未填表的草稿。`check PATH --strict` 要求检索、选文和判断有记录、必填字段齐全、纳入键与所有语种引用及书目集合一致、标签集合一致。无时间图可将 nodes 和 edges 保持空表。`tex PATH` 只查平铺的 zh.tex 和/或 en.tex 与 library.bib，不要求上述记录。识别常见 cite、citep、citet、textcite、parencite 与 ref 类命令，不展开宏、子文件和条件编译。图表计数是提示。脚本不证明论文真实、数字正确、语义一致或满足投稿规范。复杂稿件保留原构建器与项目校验。

`freeze NEW_DIR zh.pdf en.pdf data.csv` 只复制明确列出的文件，以文件名平铺，生成 sha256.json，拒绝覆盖旧目录和同名输入。仅做版本固定，不删除 PDF 元数据，也不实施访问控制。匿名化和审稿上下文隔离需另行完成。
