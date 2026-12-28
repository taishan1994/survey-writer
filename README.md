# Survey Writer

**A reproducible Codex Skill for evidence-driven academic surveys**

`survey-writer` is a local Codex skill for planning, researching, writing, illustrating, reviewing, and revising academic survey papers. It turns a research topic into a traceable project that keeps the literature set, claims, evidence, figures, bilingual manuscripts, and build artifacts together.

The repository is designed for long-form technical surveys. It includes bundled writing modules from Best Paper Skills, an adapted PaperBanana figure workflow, a structured survey workspace, and a complete GPU kernel generation survey as a reference project.

[中文使用说明](#中文简介) · [English workflow](#workflow) · [Kernel example](examples/kernel/README.md) · [Sparse matrix example](examples/sparse-matrix/README.md) · [Third-party notices](skills/survey-writer/THIRD_PARTY.md)

## 中文简介

`survey-writer` 是用于学术综述写作的 Codex Skill。它把综述工作拆成可检查的研究任务，而不是只生成一篇孤立的长文。项目记录选文依据、研究问题、分类规则、技术继承关系、跨论文比较条件、图表来源、复算结果和最终版本。

适合以下任务：

- 新写一篇中文、英文或中英文双语综述
- 在已有综述中补充近期论文并同步更新分类图和时间发展图
- 复核方法表中的硬件、数据集、指标、基线和加速比
- 按 NeurIPS 等会议风格整理长篇预印本
- 对综述进行独立预审、修订和交付前检查

普通的单篇论文解读、公众号文章和只要求列出论文的调研不需要使用本 Skill。

## What the project provides

### Research and evidence management

- Research questions, scope, cutoff date, inclusion and exclusion rules
- Search records and structured candidate-work records
- Claim, evidence, source, and technical-inheritance records
- Separation of reported results, local reproduction, interpretation, and proposed experiments
- Checks for missing citations, bibliography drift, label drift, and invalid evidence links

### Writing and revision

- Best Paper Skills modules for literature search, outlining, drafting, tables, venue formatting, polishing, compression, auditing, reviewing, and revision
- Long-form NeurIPS-style preprint support
- Chinese, English, and bilingual LaTeX projects
- Method comparison tables with explicit experimental boundaries
- Delivery checks for figures, references, PDF output, and review packets

### Academic figures

- PaperBanana-style planning, layout, styling, visual generation, and critique workflow
- Taxonomy, mechanism, technology timeline, and technical-inheritance diagrams
- Controlled quantitative plots rendered locally from verified data
- Resumable handoff files for diagram stages that require Codex image generation

## Workflow

```text
Define scope
    -> Search and screen literature
    -> Build claims and evidence records
    -> Design taxonomy and comparison tables
    -> Write and revise the manuscript
    -> Generate and inspect figures
    -> Compile, audit, review, and freeze delivery files
```

The workflow keeps two distinctions explicit. A paper may be relevant to the topic without providing comparable experimental evidence. A figure may explain a trend without proving a technical inheritance relationship.

## Installation

Requirements are Python 3.10 or later. XeLaTeX and BibTeX are required only when compiling LaTeX manuscripts.

```sh
git clone https://github.com/taishan1994/survey-writer.git
cd survey-writer
python install.py
```

The installer copies `skills/survey-writer` to `CODEX_HOME/skills/survey-writer`. When `CODEX_HOME` is not set, the default location is `~/.codex/skills/survey-writer`.

To update an existing installation, use the following command. A differing local copy is moved to `skill-backups` before replacement.

```sh
python install.py --update
```

Restart Codex after installation and invoke the skill with `$survey-writer`.

## Quick start

Create a bilingual survey workspace:

```sh
python skills/survey-writer/scripts/survey.py new ../cache-survey \
  --topic "推理缓存复用综述" \
  --title-en "Cache Reuse for LLM Inference" \
  --lang both
```

Run the structural check:

```sh
python skills/survey-writer/scripts/survey.py check ../cache-survey
python skills/survey-writer/scripts/survey.py check ../cache-survey --strict
```

Inspect available writing modules:

```sh
python -X utf8 skills/survey-writer/scripts/writing.py --list
python skills/survey-writer/scripts/writing.py verify
```

The `survey.py` utility creates and validates the project workspace. It does not perform literature retrieval or invent research results. Research and manuscript editing are performed by Codex with the selected writing modules.

## Writing stages

| Stage | Purpose | Entry command |
|---|---|---|
| Search | Identify related surveys, representative papers, and unresolved questions | `writing.py search` |
| Outline | Set the research questions, taxonomy, evidence plan, and section structure | `writing.py outline` |
| Draft | Write the main narrative and connect claims to sources | `writing.py draft` |
| NeurIPS | Apply the bundled NeurIPS-oriented format guidance | `writing.py neurips` |
| Tables | Build method comparison tables with explicit denominators and conditions | `writing.py tables` |
| Polish | Improve clarity, transitions, and paragraph-level argumentation | `writing.py polish` |
| Compress | Reduce repetition while preserving evidence and caveats | `writing.py compress` |
| Audit | Check citations, claims, numbers, limitations, and delivery artifacts | `writing.py audit` |
| Review | Produce a structured peer-review pass | `writing.py review` |
| Revise | Apply review findings and record the changes | `writing.py revise` |

The modules are selected per task. A project does not need to run every stage in every revision.

## Figure workflow

Use `diagram` for taxonomies, mechanisms, and technology timelines. Use `plot` for quantitative charts whose data are already in a verified table.

```sh
python skills/survey-writer/scripts/illustrate.py diagram \
  path/to/figure.json work/figure \
  --intent "taxonomy of methods and hardware paths" \
  --ratio 16:9 --rounds 2

python skills/survey-writer/scripts/illustrate.py plot \
  path/to/plot.json work/plot \
  --intent "throughput by delivery rule"
```

The diagram workflow writes planning, style, generation, and critique artifacts to the output directory. When Codex image generation is required, the script records a resumable handoff instead of silently substituting an unverified image. The quantitative plot renderer is local and declarative. It does not execute arbitrary model-generated Python.

## Workspace layout

A survey project normally contains the following files:

```text
survey-project/
├── zh.tex or en.tex          # Manuscript source
├── library.bib               # Bibliography
├── search.csv                # Search and screening records
├── works.csv                 # Candidate papers and inclusion decisions
├── claims.csv                # Claims and evidence links
├── nodes.csv                 # Timeline nodes
├── edges.csv                 # Technical inheritance edges
├── figures/                  # Figures and generation records
├── plan.md                   # Research questions and synthesis plan
└── zh.pdf or en.pdf          # Compiled delivery files
```

The exact columns and validation rules are documented in [workspace.md](skills/survey-writer/references/workspace.md).

## Reference project

[`examples/kernel/`](examples/kernel/) is a complete survey project on GPU kernel generation. It contains:

- Chinese and English survey PDFs
- A 268-reference BibTeX library
- A reading list organized by surveys, LLMs, multi-agent systems, search, compilers, verification, benchmarks, deployment, and measurement
- Taxonomy and technology-evolution figures
- Institution and affiliation records for figure nodes
- Evidence notes for technical-inheritance arrows
- A replay script that demonstrates how delivery rules can change aggregate rankings

[`examples/sparse-matrix/`](examples/sparse-matrix/) is a bilingual survey project on sparse matrix computation in LLM inference. It contains a 73-entry BibTeX library, PaperBanana-style taxonomy and timeline figures, recent LLM sparsity papers, and compiled Chinese and English PDFs.

Start with the [kernel example README](examples/kernel/README.md) or the [sparse matrix example README](examples/sparse-matrix/README.md). Run the deterministic replay and the test suite with:

```sh
python examples/kernel/replay.py
python -m unittest discover -s tests -b
python tests/compile_demo.py
```

## Bundled integrations

The repository includes selected and adapted components. It does not claim endorsement by the upstream projects.

| Integration | Role in this repository | Upstream notice |
|---|---|---|
| [Best Paper Skills](https://github.com/RLCL-EIT/Best_Paper_skills) | Writing, research, auditing, review, and revision modules | [Bundled license and revision](skills/survey-writer/THIRD_PARTY.md) |
| [PaperBanana](https://github.com/dwzhu-pku/PaperBanana) | Figure retrieval, planning, styling, visualization, and critique components | [Bundled license and adaptation](skills/survey-writer/THIRD_PARTY.md) |

The local CLI, Codex handoff bridge, fixed quantitative renderer, and survey workspace checks are additions maintained in this repository. The original provider SDKs, remote datasets, and model weights are not bundled.

## Validation and delivery

Before sharing a survey, run the following checks:

```sh
python skills/survey-writer/scripts/writing.py verify
python skills/survey-writer/scripts/survey.py check path/to/survey --strict
python -m unittest discover -s tests -b
```

For a LaTeX project, also run BibTeX and XeLaTeX, inspect the logs for undefined citations and references, and review the rendered PDF at the final size. A successful structural check does not establish that the literature interpretation or reported performance numbers are correct. Those still require source-level verification.

To prepare a review packet, select the files explicitly and freeze them into a new directory:

```sh
python skills/survey-writer/scripts/survey.py freeze ../review-v1 \
  path/to/survey/zh.pdf path/to/survey/en.pdf
```

The freeze command stores SHA-256 hashes beside the selected files. Reviewers should receive the frozen packet and the evidence materials required by the review protocol.

## Scope and limitations

- The skill orchestrates research and writing. It does not replace expert judgment or guarantee publication acceptance.
- Performance numbers remain tied to the hardware, software, workload, precision, baseline, and repetition count reported by each source.
- Technical inheritance is recorded only when the later work provides an explicit basis. Similar names, dates, or shared authors are insufficient on their own.
- Figure generation may require an external image-generation capability in the active Codex session. Existing figures can still be checked and packaged without that capability.
- The repository does not submit papers, send external messages, or publish artifacts automatically.

## Contributing

Please open an issue or pull request with a source URL, version or publication date, proposed category, and the exact reason for the change. For a technical-inheritance edge, include the later paper's page, section, quotation, figure, or code location that supports the relationship. Keep corrections reproducible and avoid replacing a source with a less specific link.

## License and attribution

The repository's own license should be consulted before redistribution. Bundled Best Paper Skills and PaperBanana components retain their respective licenses and notices. Third-party papers, logos, trademarks, and figures remain the property of their original rights holders.

## 中文引用

如果在论文、报告或项目中使用本 Skill，建议引用仓库中的具体版本，并同时注明集成的上游组件。仓库目前没有指定 DOI 或正式作者列表，正式发布前应补充 `CITATION.cff`。
