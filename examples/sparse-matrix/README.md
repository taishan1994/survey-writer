# Sparse Matrix Computation for LLM Inference

**稀疏矩阵运算在大语言模型推理中的使用综述**

本项目是一篇双语学术综述，系统讨论稀疏矩阵运算从数据表示、并行内核、硬件稀疏指令、编译器与自动调优到大语言模型推理系统的完整执行路径。综述采用 NeurIPS 风格的长篇预印本排版，提供中文和英文 LaTeX 源文件、编译后的 PDF、BibTeX 文献库，以及可复核的分类图、技术发展图和证据边界图。

> 本项目是研究综述与资料整理项目，不提供一个独立的稀疏矩阵运行时或模型实现。论文中报告的加速比保留原始论文的硬件、数据集、精度、矩阵形状和基线条件，不能直接跨论文排序。

## 研究范围

本文将“稀疏矩阵运算”按实际执行路径定义。满足以下任一条件的工作纳入内核与系统分析范围：

- 使用 Sparse Tensor Core、Sparse MMA、MMA 或其他硬件矩阵乘加单元执行结构化稀疏计算
- 使用 2:4、4:8、V:N:M 等硬件可执行的稀疏元数据
- 使用 bitmap、压缩索引或其他稀疏表示，直接在稀疏表示上执行 SpMV、SpMM、SpGEMM、SDDMM 或稀疏注意力
- 将低比特量化、激活稀疏、权重稀疏或 KV Cache 稀疏共同映射到稀疏矩阵内核

仅报告参数量下降、剪枝比例或模型精度，而没有说明稀疏执行路径的工作，被作为上游模型压缩背景，不作为内核加速证据。综述重点关注 LLM 的 Prefill、Decode、稀疏线性层、低比特稀疏 GEMM、稀疏注意力和 KV Cache 压缩，同时以科学计算、图学习和通用稀疏线性代数作为对照。

## 主要问题

1. 不同格式编码了哪些结构假设，格式转换和预处理成本何时能够摊销。
2. SpMV、SpMM、SpGEMM、SDDMM 和 SpTRSV 的瓶颈如何从乘加转向索引访问、部分和合并、同步与输出局部性。
3. 2:4、4:8、V:N:M、激活稀疏和低比特量化怎样通过硬件稀疏指令进入真实的 LLM 推理路径。
4. 如何区分 kernel speedup、转换后 kernel speedup、端到端延迟、吞吐和服务级指标。

## 综述内容

- **基础运算与硬件映射**：SpMV、SpMM、SpGEMM、SDDMM、SpTRSV，以及 CPU SIMD、GPU CUDA Core、Tensor Core、异步搬运和专用稀疏单元。
- **存储格式与内核映射**：CSR、COO、ELL、SELL-C-$\sigma$、CSR5、块稀疏格式、压缩索引、行/warp/merge/tile/hash 映射。
- **编译器与硬件协同**：TACO、MLIR Sparse Tensor Dialect、SparseTIR，以及 SpArch、SIGMA、GAMMA、Flexagon 等稀疏加速器。
- **LLM 稀疏推理**：Flash-LLM、SpInfer、GeneralSparse、EC-SpMV、MACKO、SPDP、Celty、UnionSparse、Context Sparsity、RIS-Kernel、Fused3S、SSpMM、Moderate Sparse LLM、FlashQuant 等。
- **硬件稀疏指令与低比特路径**：2:4 激活稀疏、V:N:M、Sparse Llama FP8、AWSLQ、VR-SparseQuant、N:M 量化协同设计，以及压缩 KV Cache 注意力。
- **证据与评测**：把格式转换、预处理、索引解码、同步、通信、质量约束和重复次数纳入统一评测协议。

## 论文与图表

| 文件 | 说明 |
|---|---|
| [`zh.pdf`](zh.pdf) | 中文综述，当前编译版本 |
| [`en.pdf`](en.pdf) | English survey, current compiled version |
| [`zh.tex`](zh.tex) | 中文 LaTeX 源文件 |
| [`en.tex`](en.tex) | English LaTeX source |
| [`library.bib`](library.bib) | 参考文献库，73 条 BibTeX 条目 |
| [`figures/taxonomy_paperbanana.png`](figures/taxonomy_paperbanana.png) | 稀疏矩阵系统分类图 |
| [`figures/timeline_llm_paperbanana.png`](figures/timeline_llm_paperbanana.png) | 含 LLM 与硬件稀疏指令分支的技术发展图 |
| [`figures/evidence.png`](figures/evidence.png) | 加速比与证据边界图 |
| [`figures/pb_timeline/`](figures/pb_timeline/) | 技术发展图的规划与审图记录 |
| [`plan.md`](plan.md) | 研究问题、术语与复算计划 |

分类图和技术发展图采用 PaperBanana 风格的学术图示流程生成，并在放入正文后检查字号、布局和可读性。图内使用短标签，论文名称、年份和证据边界以正文及 BibTeX 为准。

## 代表性原始来源

- [NVIDIA Ampere 稀疏 Tensor Core 与 TensorRT](https://developer.nvidia.com/blog/accelerating-inference-with-sparsity-using-ampere-and-tensorrt)
- [VR-SparseQuant](https://arxiv.org/abs/2611.25717)
- [AWSLQ](https://acceptodds.com/papers/iclr2027-41106)（公开的 ICLR 2027 投稿材料）
- [2:4 Activation Sparsity](https://arxiv.org/abs/2503.16672)
- [MUSTAFAR](https://proceedings.neurips.cc/paper_files/paper/2025/hash/6ea69f8116b7c01e3c3e43b62e6868fc-Abstract-Conference.html)
- [Is 2:4 Sparsity Still Worth It?](https://arxiv.org/abs/2610.28947)

## 代表性硬件路径

| 路径 | 典型执行单元 | 主要稀疏对象 |
|---|---|---|
| CPU SIMD | AVX2、AVX-512、RISC-V Vector | 行片段、块稀疏和掩码向量 |
| GPU 通用核心 | CUDA Core、load、gather、FMA、shuffle、reduction | SpMV 行映射、merge 和索引归约 |
| GPU 稀疏矩阵单元 | Sparse Tensor Core、MMA、WMMA、WGMMA | 2:4、4:8、V:N:M 和块稀疏 tile |
| 异步 GPU 路径 | TMA、warp specialization、WGMMA | 稀疏数据搬运与矩阵乘加流水线 |
| 专用稀疏单元 | index compare、addrgen、decode、merge | 压缩流解码、索引交集和部分和合并 |

硬件指令只负责局部矩阵操作。格式、元数据、调度、重排和归约策略决定不规则结构能否以高利用率送入这些指令。

## 关键判断

- 稀疏格式不是脱离调度的静态选择。矩阵结构、算子形状、硬件和重复次数共同决定格式是否有效。
- LLM Prefill 更接近可复用的 SpMM，Batch-one Decode 更接近间接访问受限的 SpMV 或 SpMSpV，不能用同一个 kernel 结论覆盖两种阶段。
- 2:4 或更低比特格式只有在元数据、索引解码、量化和加载开销受控时才会转化为端到端收益。
- 稀疏化并不保证更快。近期对 2:4 与低比特量化的比较显示，在硬件精度尚未成为瓶颈时，额外稀疏性可能同时损害质量和速度，因此本文保留这一反例作为评测边界。

## 构建与检查

### 环境

需要 Python 3.10 以上版本，以及 XeLaTeX 和 BibTeX。Windows PowerShell、Linux 和 macOS 均可使用相同的 LaTeX 命令。

### 编译双语 PDF

在仓库根目录执行：

```sh
bibtex zh
xelatex -interaction=nonstopmode zh.tex
xelatex -interaction=nonstopmode zh.tex

bibtex en
xelatex -interaction=nonstopmode en.tex
xelatex -interaction=nonstopmode en.tex
```

### 运行综述检查

```sh
python C:/Users/admin/.codex/skills/survey-writer/scripts/survey.py check .
```

最近一次 `survey.py check` 结果为：中文和英文各 67 条正文引用，73 条 BibTeX 条目，3 张图，5 张表，8 个交叉引用标签。XeLaTeX 和 BibTeX 已重新运行，未发现未定义引用或表格对齐错误。部分表格仍可能有 underfull hbox 提示，这属于可接受的换行提示，正文 PDF 已做版面抽查。

## 项目结构

```text
.
├── zh.tex                         # 中文综述
├── en.tex                         # English survey
├── library.bib                    # 参考文献
├── figures/                       # 分类图、发展图、证据图及生成记录
├── archive-v1/                    # 历史版本（如存在）
├── plan.md                        # 研究与复算计划
├── claims.csv                    # 主张记录
├── edges.csv                     # 技术继承关系记录
├── nodes.csv                     # 时间图节点记录
├── search.csv                    # 检索记录
└── works.csv                     # 候选工作记录
```

## 证据边界

项目区分以下四类证据：

1. 同一硬件、矩阵集合、精度和基线上的端到端比较
2. 包含格式转换或预处理的系统比较
3. 稳态 kernel 吞吐或延迟比较
4. 理论分析、摘要汇总或跨数据集归一化

不同论文之间的加速比属于第四类证据，只用于说明技术趋势，不能替代统一硬件与统一工作负载下的复测。AWSLQ 目前按公开的 ICLR 2027 投稿材料标注，VR-SparseQuant 和部分 2026 工作按 arXiv 预印本标注，技术报告与正式会议论文在参考文献中分别注明。

## 复现与引用

本项目保留 LaTeX、BibTeX、图像和检查记录，便于复核正文中的分类、引用和图表。若引用本项目，请以仓库中最新版本的标题、日期和作者信息为准。项目当前未指定正式作者署名和 DOI，建议在正式发布前补充 `CITATION.cff` 或 BibTeX 引用信息。

## 许可与责任

本仓库中的综述文字、整理表格和生成图的许可范围以仓库实际声明为准。第三方论文、商标、硬件名称和论文配图仍归其原作者或权利人所有。论文结果的准确性应回到原始论文、官方项目页和可复现实验代码核验。
