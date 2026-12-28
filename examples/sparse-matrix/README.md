<div align="center">

# Awesome Sparse Matrix Computation for LLM Inference

**稀疏矩阵运算在大语言模型推理中的使用综述**<br>
*Sparse Matrix Computation in LLM Inference · Formats, Kernels, Hardware, and Adaptive Systems*

[![中文论文](https://img.shields.io/badge/中文综述-17_页-126D72?style=flat-square)](zh.pdf)
[![English paper](https://img.shields.io/badge/English_PDF-17_pages-2555A3?style=flat-square)](en.pdf)
[![BibTeX](https://img.shields.io/badge/BibTeX-91_references-6F429B?style=flat-square)](library.bib)
[![PaperBanana figures](https://img.shields.io/badge/Figures-PaperBanana-8A5CF6?style=flat-square)](figures/)

[下载中文 PDF](zh.pdf) · [Download English PDF](en.pdf) · [BibTeX](library.bib)

[分类图](figures/taxonomy_paperbanana.png) · [技术发展图](figures/timeline_llm_paperbanana.png) · [证据边界图](figures/evidence.png) · [图表生成记录](figures/pb_timeline/)

</div>

> 稀疏矩阵运算不是简单地跳过零元素。真正决定收益的是稀疏表示、索引流、线程映射、硬件指令、格式转换、预处理和端到端重复次数能否共同闭合。

**文献范围** · 2009--2026 · 双语 LaTeX 预印本 · 91 条正文引用与 91 条 BibTeX 条目 · 3 张图 · 5 张表 · 未投稿

本文重点关注 LLM 推理中的稀疏线性层、稀疏注意力、KV Cache、低比特稀疏 GEMM、2:4/N:M 硬件路径，以及自动调优和 LLM/Agent 生成 sparse kernel。科学计算、图学习和专用加速器作为执行模型对照。

## Contents

- [阅读路线 · Start here](#start)
- [研究地图 · Research maps](#maps)
- [范围与纳排边界 · Scope](#scope)
- [论文分类 · Reading list](#reading-list)
- [LLM 推理路径 · LLM paths](#llm-paths)
- [硬件指令与执行单元 · Hardware paths](#hardware-paths)
- [证据与评测 · Evidence](#evidence)
- [构建与检查 · Build and audit](#build-and-audit)
- [项目文件 · Project files](#project-files)
- [补充与勘误 · Contributing](#contributing)

<a id="start"></a>

## Start here · 阅读路线

| 想回答的问题 | 对应内容 | 先看什么 |
|---|---|---|
| 稀疏矩阵运算到底在计算什么？ | 中文第 1 节 / English §1 | SpMV、SpMM、SpGEMM、SDDMM、SpTRSV 的工作量和索引成本。 |
| 哪条硬件路径真的执行了稀疏计算？ | 硬件路径表 / English §1 | CPU SIMD、CUDA Core、Sparse Tensor Core、MMA/WGMMA、TMA 与专用 index decoder。 |
| 为什么模型剪枝不一定带来吞吐？ | LLM 推理章节 / English §5 | prefill 的 SpMM、batch-one decode 的 SpMV/SpMSpV，以及 metadata 和格式转换。 |
| 2:4 稀疏究竟是删权重还是精度接口？ | 量化与硬件稀疏小节 | VR-SparseQuant、AWSLQ、2:4 activation、V:N:M、SlideSparse。 |
| KV Cache 稀疏怎样进入真实 kernel？ | 稀疏注意力小节 | MUSTAFAR、ShadowKV、Context Sparsity 和 Fused3S。 |
| 自动系统如何生成 sparse kernel？ | 编译器与自动调优小节 | AlphaSparseTensor、SparseZETA、SparseDitto。 |

## 关键结论

1. **格式不是静态选择。** 矩阵结构、算子形状、硬件和重复次数共同决定 CSR、块格式、bitmap 或 N:M metadata 是否有效。
2. **prefill 和 decode 不是同一种负载。** 前者更接近可复用的 SpMM，后者在小 batch 下更接近间接访问受限的 SpMV 或 SpMSpV。
3. **硬件稀疏指令需要软件变换。** 2:4、4:8、V:N:M、滑动窗口分解和 bitmap decoder 都在尝试把更灵活的模式送入规则 MMA 路径。
4. **端到端证据必须付出转换成本。** 索引解码、scale 计算、格式转换、重排、同步、通信和质量约束都应计入系统边界。

<a id="maps"></a>

## Research maps · 研究地图

| [系统分类图 · Taxonomy](figures/taxonomy_paperbanana.png) | [技术发展图 · Timeline](figures/timeline_llm_paperbanana.png) |
|:---:|:---:|
| [![分类图](figures/taxonomy_paperbanana.png)](figures/taxonomy_paperbanana.png) | [![时间发展图](figures/timeline_llm_paperbanana.png)](figures/timeline_llm_paperbanana.png) |
| 稀疏对象 → 表示 → kernel → 编译器 → 硬件 → LLM 路径 | 2009--2026 的格式、编译器、硬件、LLM 与 Agent 生成路线 |

图中使用 PaperBanana 风格的学术图示。时间图中的实线箭头表示有论文或官方材料支持的技术复用，虚线表示共同设计压力，不把相邻年份误写成继承关系。完整规划和审图记录位于 [`figures/pb_timeline/`](figures/pb_timeline/)。

<a id="scope"></a>

## Scope · 范围与纳排边界

纳入以下至少一类执行路径：

- Sparse Tensor Core、Sparse MMA、MMA/WGMMA 或其它硬件矩阵乘加单元
- 2:4、4:8、V:N:M 等硬件可执行的结构化稀疏 metadata
- CSR、COO、ELL、SELL、CSR5、块格式、bitmap、压缩索引上的 SpMV、SpMM、SpGEMM 或 SDDMM
- 稀疏权重、激活稀疏、稀疏注意力、KV Cache 稀疏与低比特量化的联合 kernel
- 编译器、自动调优器、搜索系统和 LLM/Agent 生成的 sparse kernel

只报告参数量下降、剪枝比例或模型质量而没有稀疏执行路径的工作，作为上游压缩背景保留，不作为 kernel 加速证据。跨论文加速比只用于说明趋势，不能直接横向排序。

<a id="reading-list"></a>

## Reading list · 论文分类

### Surveys & foundations · 综述与基础

- [SpMV survey](https://doi.org/10.1145/3677326) · [GPU SpMM survey](https://arxiv.org/abs/2405.04285)
- [CSR5](https://doi.org/10.1145/2751205.2751209) · [SELL-C-$\\sigma$](https://doi.org/10.1137/130930352)
- [The Tensor Algebra Compiler](https://doi.org/10.1145/3133901) · [SparseTIR](https://arxiv.org/abs/2302.12766)

### Sparse kernels & accelerators · 内核与加速器

- [DASP](https://arxiv.org/abs/2303.00879) · [SMaT](https://arxiv.org/abs/2403.13014) · [FlashSparse](https://arxiv.org/abs/2408.09713)
- [Acc-SpMM](https://arxiv.org/abs/2502.07736) · [cuTeSpMM](https://arxiv.org/abs/2505.23043) · [AsyncSparse](https://arxiv.org/abs/2601.09414)
- [Occamy](https://arxiv.org/abs/2501.07330) · [SpComm3D](https://arxiv.org/abs/2405.04371) · [Voltrix](https://www.usenix.org/conference/atc25/presentation/xia)
- [SpArch](https://doi.org/10.1145/3352460.3358260) · [SIGMA](https://doi.org/10.1145/3373376.3378460) · [Gamma](https://doi.org/10.1145/3466752.3480062) · [Flexagon](https://doi.org/10.1145/3579371.3590934)

### LLM sparsity & sparse inference · LLM 稀疏推理

- [Flash-LLM](https://arxiv.org/abs/2409.08268) · [SpInfer](https://arxiv.org/abs/2401.04274) · [GeneralSparse](https://arxiv.org/abs/2405.11212)
- [EC-SpMV](https://arxiv.org/abs/2507.12205) · [MACKO](https://proceedings.mlr.press/v306/macko26a.html) · [SPDP](https://arxiv.org/abs/2601.07333)
- [R-Sparse](https://proceedings.iclr.cc/paper_files/paper/2025/hash/c0c165157df7e3082f9c6d70d3a4b6e9-Abstract-Conference.html) · [ShadowKV](https://proceedings.mlr.press/v267/sun25b.html) · [AlphaSparseTensor](https://craft.cs.tsinghua.edu.cn/publication/alphasparsetensor-discovering-faster-sparse-matrix-multiplication-algorithms-on-gpus-for-llm-inference/)
- [SQUEEZEATTENTION](https://proceedings.iclr.cc/paper_files/paper/2025/hash/3b0a8df568ec496a717566a7f8158aaa-Abstract-Conference.html) · [Self-Indexing KVCache](https://arxiv.org/abs/2603.14224) · [Flexible N:M Activation](https://aclanthology.org/2026.acl-industry.17/) · [Venom](https://arxiv.org/abs/2602.06183) · [SparseInfer](https://proceedings.mlr.press/v306/wang26hn.html)
- [Fast KV Compaction](https://proceedings.mlr.press/v306/zweiger26a.html) · [Learning to Evict](https://proceedings.mlr.press/v306/moschella26a.html) · [CapKV](https://proceedings.mlr.press/v306/yang26bv.html) · [RLKV](https://proceedings.mlr.press/v306/du26e.html) · [ForesightKV](https://proceedings.mlr.press/v306/dong26h.html)

### Activation, low-bit, and structured sparsity · 激活、低比特与结构化稀疏

- [2:4 Activation Sparsity](https://arxiv.org/abs/2503.16672) · [Venom](https://arxiv.org/abs/2602.06183) · [Flexible N:M Activation](https://aclanthology.org/2026.acl-industry.17/) · [V:N:M](https://arxiv.org/abs/2410.16135) · [Sparse Llama FP8](https://developers.redhat.com/articles/2024/12/18/24-sparse-llama-fp8-sota-performance-nvidia-hopper-gpus)
- [VR-SparseQuant](https://arxiv.org/abs/2611.25717) · [AWSLQ](https://openreview.net/forum?id=J7Z6E1aisY) · [SlideSparse](https://proceedings.mlr.press/v306/hao26a.html)
- [Is 2:4 Sparsity Still Worth It?](https://arxiv.org/abs/2610.28947) — 作为额外稀疏性可能损害精度或速度的反例。

### Attention and KV Cache · 稀疏注意力与 KV Cache

- [MUSTAFAR](https://papers.neurips.cc/paper_files/paper/2025/hash/6ea69f8116b7c01e3c3e43b62e6868fc-Abstract-Conference.html) · [ShadowKV](https://proceedings.mlr.press/v267/sun25b.html) · [SQUEEZEATTENTION](https://proceedings.iclr.cc/paper_files/paper/2025/hash/3b0a8df568ec496a717566a7f8158aaa-Abstract-Conference.html) · [Self-Indexing KVCache](https://arxiv.org/abs/2603.14224)
- [SPIN](https://arxiv.org/abs/2604.26837) · [HiSparse](https://arxiv.org/abs/2608.07009) · [ECHO](https://www.usenix.org/system/files/osdi26-full-proceedings-interior.pdf) · [SparseEngine](https://arxiv.org/abs/2609.39068) · [Sieve](https://arxiv.org/abs/2612.11674) · [XM-Sparse](https://arxiv.org/abs/2611.22280)
- [SANTA](https://proceedings.mlr.press/v306/lee26j.html) · [AsyncSpade](https://proceedings.mlr.press/v306/luo26g.html) · [Louver](https://arxiv.org/abs/2605.06763) · [Self-Indexing Attention](https://arxiv.org/abs/2609.13205)
- [Context Sparsity](https://arxiv.org/abs/2605.24168) · [Fused3S](https://arxiv.org/abs/2505.08098) · [RIS-Kernel](https://arxiv.org/abs/2607.21927)

### Autotuning and agentic kernel generation · 自动调优与 Agent 生成 kernel

- [AlphaSparse](https://doi.org/10.1145/3528223.3530065) · [SparseZETA](https://pldi26.sigplan.org/details/pldi-2026-papers/70/SparseZETA-Intelligent-Auto-tuner-for-Designing-High-Performance-SpMV-Programs) · [SparseEngine](https://arxiv.org/abs/2609.39068)
- [SparseDitto](https://arxiv.org/abs/2608.05033) — 针对矩阵结构、算子和 GPU 生成专用 sparse kernel。

<a id="llm-paths"></a>

## LLM paths · LLM 推理路径

| 路径 | 稀疏对象 | 典型算子 | 主要代价 |
|---|---|---|---|
| Prefill | 权重与批量激活 | SpMM / sparse GEMM | 格式转换、块填充、Tensor Core 利用率 |
| Batch-one decode | 权重、激活列 | SpMV / SpMSpV | 间接加载、索引解码、低算术强度 |
| Low-bit sparse GEMM | W4A4、FP8/FP4 激活与权重 | sparse MMA | scale、metadata、共享权重加载 |
| Sparse attention | token 连接、attention edge | SDDMM + softmax + SpMM | 召回质量、动态选择、跨阶段搬运 |
| Sparse KV Cache | Key/Value 表示与选择 | sparse attention | cache 容量、在线重建、GPU/CPU 访问 |
| Agentic sparse kernel | 表示、调度、硬件映射 | SpMV / SpMM / SpGEMM | 搜索预算、编译验证、测量闭环 |

<a id="hardware-paths"></a>

## Hardware paths · 硬件指令与执行单元

| 执行路径 | 典型指令或单元 | 稀疏工作 |
|---|---|---|
| CPU SIMD | AVX2、AVX-512、masked FMA、gather、reduction | 规则化行片段、块稀疏和索引向量化 |
| RISC-V Vector | vector load、segment load、masked FMA、reduction | 可变长度非零计算和向量归约 |
| GPU CUDA Core | load、整数地址计算、FMA、shuffle、ballot | gather、row mapping、merge 和归约 |
| Sparse Tensor Core | MMA、WMMA、WGMMA | 2:4、4:8、V:N:M 和块稀疏 tile |
| 异步 GPU | TMA、warp specialization、WGMMA | 稀疏数据搬运与矩阵乘加流水线 |
| 专用稀疏单元 | index compare、addrgen、decode、merge | 压缩流解码、索引交集、部分和合并 |

<a id="evidence"></a>

## Evidence · 证据与评测

本文区分四种证据：

1. **端到端证据**：相同硬件、矩阵、精度和服务设置下的完整延迟或吞吐。
2. **转换后证据**：包含格式转换、重排或预处理时间。
3. **稳态 kernel 证据**：只比较重复执行阶段的 kernel 时间、带宽或 FLOP/s。
4. **理论或跨论文证据**：摘要汇总、模型化上界或跨硬件归一化，只用于趋势讨论。

不同论文的加速比不能直接合并排序。README、表格和正文都保留原论文的硬件、矩阵集合、精度、baseline、稀疏率和是否计入转换成本。

<a id="build-and-audit"></a>

## Build and audit · 构建与检查

需要 Python 3.10+、XeLaTeX 和 BibTeX。

```sh
cd examples/sparse-matrix
bibtex zh && xelatex -interaction=nonstopmode zh.tex && xelatex -interaction=nonstopmode zh.tex
bibtex en && xelatex -interaction=nonstopmode en.tex && xelatex -interaction=nonstopmode en.tex
python ../../skills/survey-writer/scripts/survey.py check .
python ../../skills/survey-writer/scripts/survey.py check . --strict
```

当前结构检查结果为中文和英文各 82 条正文引用，82 条 BibTeX 条目，3 张图，5 张表和 8 个交叉引用标签。严格检查还要求检索、候选论文和主张记录，当前示例中的 CSV 是最小记录，完整论文结构检查通过，严格工作区检查保留为待补项。

<a id="project-files"></a>

## Project files · 项目文件

| 文件 | 用途 |
|---|---|
| [`zh.pdf`](zh.pdf) / [`en.pdf`](en.pdf) | 双语编译结果 |
| [`zh.tex`](zh.tex) / [`en.tex`](en.tex) | 双语 LaTeX 源文件 |
| [`library.bib`](library.bib) | 91 条参考文献 |
| [`figures/taxonomy_paperbanana.png`](figures/taxonomy_paperbanana.png) | PaperBanana 风格分类图 |
| [`figures/timeline_llm_paperbanana.png`](figures/timeline_llm_paperbanana.png) | PaperBanana 风格时间发展图 |
| [`figures/evidence.png`](figures/evidence.png) | 证据边界图 |
| [`figures/pb_timeline/`](figures/pb_timeline/) | 图表规划、样式和审图记录 |
| [`plan.md`](plan.md)、CSV 文件 | 研究问题、候选工作和证据记录 |

<a id="contributing"></a>

## Contributing · 补充与勘误

欢迎补充近两年的稀疏矩阵、LLM 稀疏推理、硬件稀疏指令、自动调优和 Agent 生成 kernel 论文。新增工作应同时更新 `library.bib`、正文引用、方法表、分类图、时间图和证据边界说明，并标注正式出版、预印本、技术报告或公开投稿材料。

第三方论文、商标、硬件名称和论文配图归其原作者或权利人所有。论文结果应回到原始论文、官方项目页和可复现实验代码核验。
