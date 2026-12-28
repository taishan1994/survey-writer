<div align="center">

# Awesome GPU Kernel Generation

**深度学习 GPU 内核生成综述**<br>
*Generating GPU Kernels for Deep Learning · A Survey of Search, Learning and Agents*

[![中文论文](https://img.shields.io/badge/中文综述-75_页-126D72?style=flat-square)](paper/zh.pdf)
[![English paper](https://img.shields.io/badge/English_PDF-84_pages-2555A3?style=flat-square)](paper/en.pdf)
[![BibTeX](https://img.shields.io/badge/BibTeX-268_references-6F429B?style=flat-square)](paper/library.bib)

[下载中文 PDF](https://raw.githubusercontent.com/taishan1994/survey-writer/main/examples/kernel/paper/zh.pdf) · [Download English PDF](https://raw.githubusercontent.com/taishan1994/survey-writer/main/examples/kernel/paper/en.pdf)

[中文图册](paper/Survey-Figures-zh.pdf) · [English figures](paper/Survey-Figures-en.pdf) · [技术演进图](paper/tree.pdf) · [机构与版本索引](paper/papers.csv) · [复算示例](#replay)

</div>

> 一个内核跑得更快，怎样判断是训练、搜索、性能反馈，还是同伴的修改起了作用？这份清单从 268 项参考文献中选出每个方向的入门读物，再用同题对照和公开记录追查这些解释。

**文献截至 2026-12-26** · NeurIPS 预印本样式 · 23 幅图 · 38 张表 · 未投稿。文献按一个主要阅读方向归档，含编译、评测和统计背景。日期取首次公开月或出版时间，链接指向综述实际引用的版本。点击论文标题看摘要或出版页，点击 PDF 看全文。

## Contents

- [阅读路线 · Start here](#start)
- [分类与时间图 · Research maps](#maps)
- [Surveys & Perspectives · 综述与研究视角](#surveys) (14)
- [LLMs & Training · 大模型训练与代码生成](#llms) (33)
- [Multi-Agent Systems · 多智能体与协作机制](#agents) (45)
- [Search & Profiling · 推理时搜索与硬件反馈](#search) (52)
- [Compilers & DSLs · 编译器、表示与自动调优](#compilers) (45)
- [Correctness & Verification · 正确性与验证](#verification) (13)
- [Benchmarks & Portability · 评测基准与跨平台迁移](#benchmarks) (30)
- [Kernels & Deployment · 专用内核与系统部署](#deployment) (30)
- [Measurement & Bounds · 统计方法与可识别范围](#statistics) (6)
- [数据与复算 · Datasets and replay](#replay)
- [补充与勘误 · Contributing](#contributing)

<a id="start"></a>

## Start here · 阅读路线

| 想回答的问题 | 对应章节 | 看什么证据 |
|---|---|---|
| 训练轨迹真的拿到了剖析数据吗？ | §5.2 · 中文第 9 页 / English p. 10 | KernelMosaic 的请求、返回、实际新增的读数和后续编辑。 |
| 搜索了十轮，最终交付哪一次？ | §6.4 · 第 20 页 / p. 23 | 固定生成记录，分别计分预算内最优、最后通过和最后提交。 |
| 谁先发现问题，谁完成了修复？ | §7.7 · 第 32 页 / p. 36 | EAT 的消息到达、源码变更、失败重试与验收顺序。 |
| 写出计划后，代码是否照做？ | §7.8 · 第 35 页 / p. 40 | QiMeng-KernelAgent 的计划表示、性能分析与实现对齐消融。 |

**QiMeng 系列怎么读？** [QiMeng-Kernel](https://arxiv.org/abs/2511.20100v1) 区分高层策略和代码实现。[QiMeng-KernelAgent](https://arxiv.org/abs/2612.18369v2) 进一步研究反馈如何约束下一次修改。在 A800 上，[表 4](https://arxiv.org/pdf/2612.18369v2#page=6) 中统一使用语言模型评审时，PlanDSL 与自然语言计划分别达到 2.92× 和 2.60×，正确率均为 90%。改用专用分析器 FPA 后为 5.24×、100%。直接比较 5.24× 与 2.60× 会同时改变表示和反馈。固定计划后，[表 34](https://arxiv.org/pdf/2612.18369v2#page=52) 中去掉对齐审查和去掉性能剖析分别得到 1.36× 和 4.13×，两项均以 FlashInfer 为参照。

<a id="maps"></a>

## Research maps · 分类与时间图

| [方法分类 · Taxonomy](paper/taxonomy.pdf) | [技术演进 · Timeline](paper/tree.pdf) |
|:---:|:---:|
| [![六个研究维度](https://raw.githubusercontent.com/taishan1994/survey-writer/main/examples/kernel/paper/taxonomy-preview.png)](paper/taxonomy.pdf) | [![四条路线与技术复用](https://raw.githubusercontent.com/taishan1994/survey-writer/main/examples/kernel/paper/tree-preview.png)](paper/tree.pdf) |
| [六个研究维度，66 个论文示例](paper/figure1-2-affiliations.csv) | 98 篇论文与 1 个软件项目，29 条有依据的连线 |

在 PDF 中点击节点可打开来源。时间自下向上，颜色区分方向。箭头区分方法、数据、验证组件与思路借鉴。相近的题名或共同作者不足以证明技术继承。[逐条证据与页码](paper/figure3-evidence.md) · [论文、机构与标识来源](paper/figure3-affiliations.csv) · [OpenEvolve 软件](https://github.com/algorithmicsuperintelligence/openevolve)

<a id="surveys"></a>

## Surveys & Perspectives · 综述与研究视角

哪些问题已有综述讨论过？先读同题综述，再按研究对象扩展到编译器、代码生成和推理系统。

- `2026-01` [Towards Automated Kernel Generation in the Era of LLMs](https://arxiv.org/abs/2601.15727v3) · [PDF](https://arxiv.org/pdf/2601.15727v3) — 从学习、搜索与执行反馈认识自动生成内核的主要路线。
- `2026-10` [Automatic Kernel Generation with Large Language Models: Taxonomies, Evaluations, and Cross-Platform Challenges](https://doi.org/10.20944/preprints202610.2422.v1) — 比较不同硬件平台上的生成方法与评测口径。
- `2026-07` [Bridging the Gap: A Survey on LLM-Driven High-Performance Kernel Generation and Optimization](https://doi.org/10.1109/BMSB69102.2026.11760794) — 从高性能算子的生成和优化两端梳理 LLM 方法。

<details>
<summary>展开其余 11 项文献 · More papers</summary>

- `2026-11` [Large Language Models for AI Infrastructure](https://arxiv.org/abs/2611.19061v1) · [PDF](https://arxiv.org/pdf/2611.19061v1)
- `2026-11` [Deep Learning Compilers: Architecture, Optimization, and Empirical Characterization](https://arxiv.org/abs/2611.04273v1) · [PDF](https://arxiv.org/pdf/2611.04273v1)
- `2026-01` [The New Compiler Stack: A Survey on the Synergy of LLMs and Compilers](https://arxiv.org/abs/2601.02045v1) · [PDF](https://arxiv.org/pdf/2601.02045v1)
- `2026` [Leveraging Large Language Models for Automated Deep Learning Kernel Optimization](https://doi.org/10.2139/ssrn.6873159)
- `2025-08` [A Survey on Code Generation with LLM-based Agents](https://arxiv.org/abs/2508.00083v2) · [PDF](https://arxiv.org/pdf/2508.00083v2)
- `2025-02` [Beyond Self-Talk: A Communication-Centric Survey of LLM-Based Multi-Agent Systems](https://arxiv.org/abs/2502.14321v3) · [PDF](https://arxiv.org/pdf/2502.14321v3)
- `2025-01` [Multi-Agent Collaboration Mechanisms: A Survey of LLMs](https://arxiv.org/abs/2501.06322v1) · [PDF](https://arxiv.org/pdf/2501.06322v1)
- `2024-12` [Enhancing Code LLMs with Reinforcement Learning in Code Generation: A Survey](https://arxiv.org/abs/2412.20367v5) · [PDF](https://arxiv.org/pdf/2412.20367v5)
- `2024-04` [A Survey on Efficient Inference for Large Language Models](https://arxiv.org/abs/2404.14294v3) · [PDF](https://arxiv.org/pdf/2404.14294v3)
- `2024-02` [LLM Inference Unveiled: Survey and Roofline Model Insights](https://arxiv.org/abs/2402.16363v6) · [PDF](https://arxiv.org/pdf/2402.16363v6)
- `2020-02` [The Deep Learning Compiler: A Comprehensive Survey](https://arxiv.org/abs/2002.03794v4) · [PDF](https://arxiv.org/pdf/2002.03794v4)

</details>

[↑ Contents](#contents)

<a id="llms"></a>

## LLMs & Training · 大模型训练与代码生成

训练时奖励什么，模型才能在下一次提交中利用反馈？对应综述第 5 节。

- `2025-11` [QiMeng-Kernel: Macro-Thinking Micro-Coding Paradigm for LLM-Based High-Performance GPU Kernel Generation](https://arxiv.org/abs/2511.20100v1) · [PDF](https://arxiv.org/pdf/2511.20100v1) — 将高层优化提案与底层代码实现分开，适合与下节的 QiMeng-KernelAgent 对读。
- `2025-07` [Kevin: Multi-Turn RL for Generating CUDA Kernels](https://arxiv.org/abs/2507.11948v1) · [PDF](https://arxiv.org/pdf/2507.11948v1) — 用多轮强化学习研究 CUDA 内核从首次生成到迭代修正的过程。
- `2026-02` [CUDA Agent: Large-Scale Agentic RL for High-Performance CUDA Kernel Generation](https://arxiv.org/abs/2602.24286v1) · [PDF](https://arxiv.org/pdf/2602.24286v1) — 考察规模化智能体强化学习如何使用可执行任务与性能奖励。
- `2026-11` [KernelMosaic: An Open Dataset and Agentic Framework for CUDA Kernel Generation](https://arxiv.org/abs/2611.14604v1) · [PDF](https://arxiv.org/pdf/2611.14604v1) — 提供 CUDA 训练轨迹，可追踪工具请求是否真正带回新信息。

<details>
<summary>展开其余 29 项文献 · More papers</summary>

- `2026-12` [AscendLLM: Agentic Post-Training for Ascend Kernel Generation and Optimization](https://arxiv.org/abs/2612.09625v1) · [PDF](https://arxiv.org/pdf/2612.09625v1)
- `2026-10` [Compaction-Aware Reinforcement Learning For Ascend Triton Kernel Generation](https://arxiv.org/abs/2610.23950v1) · [PDF](https://arxiv.org/pdf/2610.23950v1)
- `2026-10` [TileCas: Cascading Kernel Development Across Programming Abstractions](https://arxiv.org/abs/2610.14740v1) · [PDF](https://arxiv.org/pdf/2610.14740v1)
- `2026-09` [AMDKernelVault: Large-Scale Datasets and Agentic Training for AMD GPU Kernel Optimization](https://arxiv.org/abs/2609.12471v1) · [PDF](https://arxiv.org/pdf/2609.12471v1)
- `2026-09` [KernelZero: Co-Evolving Proposer and Coder for Continuously Improved GPU Kernel Generation](https://arxiv.org/abs/2609.33074v1) · [PDF](https://arxiv.org/pdf/2609.33074v1)
- `2026-06` [MusaCoder: Native GPU Kernel Generation with Full-Stack Training on Moore Threads GPU](https://arxiv.org/abs/2606.04847v1) · [PDF](https://arxiv.org/pdf/2606.04847v1)
- `2026-06` [EGG: An Expert-Guided Agent Framework for Kernel Generation](https://arxiv.org/abs/2606.26758v1) · [PDF](https://arxiv.org/pdf/2606.26758v1)
- `2026-05` [CuBridge: An LLM-Based Framework for Understanding and Reconstructing High-Performance Attention Kernels](https://arxiv.org/abs/2605.05023v1) · [PDF](https://arxiv.org/pdf/2605.05023v1)
- `2026-05` [Prior Knowledge or Search? A Study of LLM Agents in Hardware-Aware Code Optimization](https://arxiv.org/abs/2605.19782v2) · [PDF](https://arxiv.org/pdf/2605.19782v2)
- `2026-04` [CuTeGen: An LLM-Based Agentic Framework for Generation and Optimization of High-Performance GPU Kernels using CuTe](https://arxiv.org/abs/2604.01489v2) · [PDF](https://arxiv.org/pdf/2604.01489v2)
- `2026-03` [Kernel-Smith: A Unified Recipe for Evolutionary Kernel Optimization](https://arxiv.org/abs/2603.28342v2) · [PDF](https://arxiv.org/pdf/2603.28342v2)
- `2026-03` [DRTriton: Large-Scale Synthetic Data Driven Reinforcement Learning for Triton Kernel Generation](https://arxiv.org/abs/2603.21465v3) · [PDF](https://arxiv.org/pdf/2603.21465v3)
- `2026-02` [DICE: Diffusion Large Language Models Excel at Generating CUDA Kernels](https://arxiv.org/abs/2602.11715v2) · [PDF](https://arxiv.org/pdf/2602.11715v2)
- `2026-02` [Dr. Kernel: Reinforcement Learning Done Right for Triton Kernel Generations](https://arxiv.org/abs/2602.05885v2) · [PDF](https://arxiv.org/pdf/2602.05885v2)
- `2026-02` [Fine-Tuning GPT-5 for GPU Kernel Generation](https://arxiv.org/abs/2602.11000v1) · [PDF](https://arxiv.org/pdf/2602.11000v1)
- `2025-12` [CUDA-L2: Surpassing cuBLAS Performance for Matrix Multiplication through Reinforcement Learning](https://arxiv.org/abs/2512.02551v5) · [PDF](https://arxiv.org/pdf/2512.02551v5)
- `2025-10` [Tutoring LLM into a Better CUDA Optimizer](https://arxiv.org/abs/2510.16933v1) · [PDF](https://arxiv.org/pdf/2510.16933v1)
- `2025-10` [ConCuR: Conciseness Makes State-of-the-Art Kernel Generation](https://arxiv.org/abs/2510.07356v1) · [PDF](https://arxiv.org/pdf/2510.07356v1)
- `2025-10` [TritonRL: Training LLMs to Think and Code Triton Without Cheating](https://arxiv.org/abs/2510.17891v2) · [PDF](https://arxiv.org/pdf/2510.17891v2)
- `2025-07` [AutoTriton: Automatic Triton Programming with Reinforcement Learning in LLMs](https://arxiv.org/abs/2507.05687v1) · [PDF](https://arxiv.org/pdf/2507.05687v1)
- `2025-07` [CUDA-L1: Improving CUDA Optimization via Contrastive Reinforcement Learning](https://arxiv.org/abs/2507.14111v13) · [PDF](https://arxiv.org/pdf/2507.14111v13)
- `2025-06` [CUDA-LLM: LLMs Can Write Efficient CUDA Kernels](https://arxiv.org/abs/2506.09092v1) · [PDF](https://arxiv.org/pdf/2506.09092v1)
- `2025-06` [QiMeng-Attention: SOTA Attention Operator is generated by SOTA Attention Algorithm](https://arxiv.org/abs/2506.12355v1) · [PDF](https://arxiv.org/pdf/2506.12355v1)
- `2025-02` [Process-Supervised Reinforcement Learning for Code Generation](https://arxiv.org/abs/2502.01715v1) · [PDF](https://arxiv.org/pdf/2502.01715v1)
- `2024-03` [CYCLE: Learning to Self-Refine the Code Generation](https://arxiv.org/abs/2403.18746v1) · [PDF](https://arxiv.org/pdf/2403.18746v1)
- `2024-03` [Compiler generated feedback for Large Language Models](https://arxiv.org/abs/2403.14714v1) · [PDF](https://arxiv.org/pdf/2403.14714v1)
- `2023-09` [Comparing Llama-2 and GPT-3 LLMs for HPC kernels generation](https://arxiv.org/abs/2309.07103v1) · [PDF](https://arxiv.org/pdf/2309.07103v1)
- `2022-07` [CodeRL: Mastering Code Generation through Pretrained Models and Deep Reinforcement Learning](https://arxiv.org/abs/2207.01780v3) · [PDF](https://arxiv.org/pdf/2207.01780v3)
- `2021-07` [Evaluating Large Language Models Trained on Code](https://arxiv.org/abs/2107.03374v2) · [PDF](https://arxiv.org/pdf/2107.03374v2)

</details>

[↑ Contents](#contents)

<a id="agents"></a>

## Multi-Agent Systems · 多智能体与协作机制

谁提出计划，谁能看到性能反馈，谁确认最终代码遵循计划？对应综述第 7 节。

- `2026-12` [QiMeng-KernelAgent: Closing the Feedback-Action Loop for High-Performance Kernel Generation](https://arxiv.org/abs/2612.18369v2) · [PDF](https://arxiv.org/pdf/2612.18369v2) — 上层用 PlanDSL 与 FPA 修改计划，下层检查 CUDA 实现是否按计划执行。见第 7.8 节。
- `2025-10` [STARK: Strategic Team of Agents for Refining Kernels](https://arxiv.org/abs/2510.16996v1) · [PDF](https://arxiv.org/pdf/2510.16996v1) — 区分规划、编码与调试的职责，结合搜索消融分析团队收益。
- `2026-10` [Evolving Agent Teams](https://arxiv.org/abs/2610.36848v1) · [PDF](https://arxiv.org/pdf/2610.36848v1) — 让团队组织随任务演化。公开记录可定位消息、补丁与最终验收。
- `2026-07` [MKEvolve: A Modular Multi-Agent Framework for Kernel Code Generation](https://arxiv.org/abs/2607.20501v1) · [PDF](https://arxiv.org/pdf/2607.20501v1) — 把生成系统拆成可替换组件，便于比较组件组合与整体效果。
- `2026-12` [KDA: Kernel Design Agents](https://arxiv.org/abs/2612.38337v1) · [PDF](https://arxiv.org/pdf/2612.38337v1) — 通过工作区保存跨会话的状态，检验重启上下文是否影响优化。

<details>
<summary>展开其余 40 项文献 · More papers</summary>

- `2026-12` [Agent Memory Scaling Laws for Verified Trainium Kernel Generation](https://arxiv.org/abs/2612.04978v1) · [PDF](https://arxiv.org/pdf/2612.04978v1)
- `2026-12` [KernelFuser: Automating Kernel Fusion with LLM Agents](https://arxiv.org/abs/2612.21258v1) · [PDF](https://arxiv.org/pdf/2612.21258v1)
- `2026-12` [Bundle Within, Hand Off Across: Decision Ownership for LLM Kernel Optimization](https://arxiv.org/abs/2612.23217v1) · [PDF](https://arxiv.org/pdf/2612.23217v1)
- `2026-12` [Auto-KForge: Agentic Kernel Generation for Heterogeneous AI Accelerators](https://arxiv.org/abs/2612.25255v1) · [PDF](https://arxiv.org/pdf/2612.25255v1)
- `2026-11` [Ask, Don’t Equip: Question-Driven Coding Agents for Deep Kernel Optimization](https://arxiv.org/abs/2611.03517v1) · [PDF](https://arxiv.org/pdf/2611.03517v1)
- `2026-11` [ModelBlaster: Closing the Performance Gap through Learning-Augmented Agents Across Models, Kernels and Hardware Backends](https://arxiv.org/abs/2611.04104v1) · [PDF](https://arxiv.org/pdf/2611.04104v1)
- `2026-11` [ForgeKernel: Self-Evolving Kernels Catching and Surpassing Experts and Agents](https://arxiv.org/abs/2611.04998v1) · [PDF](https://arxiv.org/pdf/2611.04998v1)
- `2026-11` [CompoundingKernel: Self-Improving from Zero to First](https://arxiv.org/abs/2611.19230v1) · [PDF](https://arxiv.org/pdf/2611.19230v1)
- `2026-11` [Demystifying the Autoresearch Harness: How Context and Skills Shape Self-Evolving Agents](https://arxiv.org/abs/2611.28244v1) · [PDF](https://arxiv.org/pdf/2611.28244v1)
- `2026-09` [CUDA-Harness: Harnessing Agentic CUDA Kernel Generation and Optimization from Natural Language](https://arxiv.org/abs/2609.00058v1) · [PDF](https://arxiv.org/pdf/2609.00058v1)
- `2026-08` [Beyond Scaling: Self-Evolving LLM Agents for Hardware Kernel Optimization via an Experience-Driven Workflow and Experience Graph Memory](https://arxiv.org/abs/2608.25570v1) · [PDF](https://arxiv.org/pdf/2608.25570v1)
- `2026-08` [KernelArc: A Multi-Agent Framework for GPU Kernel Optimization](https://arxiv.org/abs/2608.17071v2) · [PDF](https://arxiv.org/pdf/2608.17071v2)
- `2026-08` [Agentic Kernel Optimization: Generating State-of-the-Art GPU Kernels Without Hand-Written CUDA](https://arxiv.org/abs/2608.14560v1) · [PDF](https://arxiv.org/pdf/2608.14560v1)
- `2026-08` [CAKE: Compiler-Agent Co-Design for Frontier Kernel Evolution](https://arxiv.org/abs/2608.12629v1) · [PDF](https://arxiv.org/pdf/2608.12629v1)
- `2026-07` [Harness Engineering for LLM-Driven GPU Kernel Generation](https://arxiv.org/abs/2607.17979v1) · [PDF](https://arxiv.org/pdf/2607.17979v1)
- `2026-06` [daVinci-kernel: Co-Evolving Skill Selection, Summarization, and Utilization via RL for GPU Kernel Optimization](https://arxiv.org/abs/2606.16497v3) · [PDF](https://arxiv.org/pdf/2606.16497v3)
- `2026-06` [KForge: LLM-Driven Cross-Platform Kernel Generation for AI Accelerators](https://arxiv.org/abs/2606.02963v1) · [PDF](https://arxiv.org/pdf/2606.02963v1)
- `2026-05` [KLineage: Recovering the Missing When of Kernel Optimization by Deoptimizing Experts](https://arxiv.org/abs/2605.28213v2) · [PDF](https://arxiv.org/pdf/2605.28213v2)
- `2026-03` [StitchCUDA: An Automated Multi-Agents End-to-End GPU Programing Framework with Rubric-based Agentic Reinforcement Learning](https://arxiv.org/abs/2603.02637v2) · [PDF](https://arxiv.org/pdf/2603.02637v2)
- `2026-03` [KernelClaw: A Multi-Agent Framework for GPU Kernel Optimization with Dual-Memory Mechanisms](https://arxiv.org/abs/2603.10085v3) · [PDF](https://arxiv.org/pdf/2603.10085v3)
- `2026-03` [Towards Cold-Start Drafting and Continual Refining: A Value-Driven Memory Approach with Application to NPU Kernel Synthesis](https://arxiv.org/abs/2603.10846v1) · [PDF](https://arxiv.org/pdf/2603.10846v1)
- `2026-03` [Making LLMs Optimize Multi-Scenario CUDA Kernels Like Experts](https://arxiv.org/abs/2603.07169v1) · [PDF](https://arxiv.org/pdf/2603.07169v1)
- `2026-02` [KernelBlaster: Continual Cross-Task CUDA Optimization via Memory-Augmented In-Context Reinforcement Learning](https://arxiv.org/abs/2602.14293v1) · [PDF](https://arxiv.org/pdf/2602.14293v1)
- `2025-12` [cuPilot: A Strategy-Coordinated Multi-agent Framework for CUDA Kernel Evolution](https://arxiv.org/abs/2512.16465v2) · [PDF](https://arxiv.org/pdf/2512.16465v2)
- `2025-12` [AKG kernel Agent: A Multi-Agent Framework for Cross-Platform Kernel Synthesis](https://arxiv.org/abs/2512.23424v1) · [PDF](https://arxiv.org/pdf/2512.23424v1)
- `2025-11` [PRAGMA: A Profiling-Reasoned Multi-Agent Framework for Automatic Kernel Optimization](https://arxiv.org/abs/2511.06345v2) · [PDF](https://arxiv.org/pdf/2511.06345v2)
- `2025-11` [Optimizing PyTorch Inference with LLM-Based Multi-Agent Systems](https://arxiv.org/abs/2511.16964v2) · [PDF](https://arxiv.org/pdf/2511.16964v2)
- `2025-11` [KForge: Program Synthesis for Diverse AI Hardware Accelerators](https://arxiv.org/abs/2511.13274v1) · [PDF](https://arxiv.org/pdf/2511.13274v1)
- `2025-11` [AccelOpt: A Self-Improving LLM Agentic System for AI Accelerator Kernel Optimization](https://arxiv.org/abs/2511.15915v2) · [PDF](https://arxiv.org/pdf/2511.15915v2)
- `2025-11` [CudaForge: An Agent Framework with Hardware Feedback for CUDA Kernel Optimization](https://arxiv.org/abs/2511.01884v2) · [PDF](https://arxiv.org/pdf/2511.01884v2)
- `2025-10` [From Large to Small: Transferring CUDA Optimization Expertise via Reasoning Graph](https://arxiv.org/abs/2510.19873v1) · [PDF](https://arxiv.org/pdf/2510.19873v1)
- `2025-10` [The FM Agent](https://arxiv.org/abs/2510.26144v2) · [PDF](https://arxiv.org/pdf/2510.26144v2)
- `2025-09` [Astra: A Multi-Agent System for GPU Kernel Performance Optimization](https://arxiv.org/abs/2509.07506v2) · [PDF](https://arxiv.org/pdf/2509.07506v2)
- `2025-05` [MARCO: Multi-Agent Code Optimization with Real-Time Knowledge Integration for High-Performance Computing](https://arxiv.org/abs/2505.03906v3) · [PDF](https://arxiv.org/pdf/2505.03906v3)
- `2024-05` [MapCoder: Multi-Agent Code Generation for Competitive Problem Solving](https://arxiv.org/abs/2405.11403v1) · [PDF](https://arxiv.org/pdf/2405.11403v1)
- `2023-12` [AgentCoder: Multi-Agent Code Generation with Effective Testing and Self-optimisation](https://arxiv.org/abs/2312.13010v3) · [PDF](https://arxiv.org/pdf/2312.13010v3)
- `2023-08` [MetaGPT: Meta Programming for A Multi-Agent Collaborative Framework](https://arxiv.org/abs/2308.00352v7) · [PDF](https://arxiv.org/pdf/2308.00352v7)
- `2023-08` [AutoGen: Enabling Next-Gen LLM Applications via Multi-Agent Conversation](https://arxiv.org/abs/2308.08155v2) · [PDF](https://arxiv.org/pdf/2308.08155v2)
- `2023-04` [Self-collaboration Code Generation via ChatGPT](https://arxiv.org/abs/2304.07590v3) · [PDF](https://arxiv.org/pdf/2304.07590v3)
- `2023-03` [Reflexion: an autonomous agent with dynamic memory and self-reflection](https://arxiv.org/abs/2303.11366v1) · [PDF](https://arxiv.org/pdf/2303.11366v1)

</details>

[↑ Contents](#contents)

<a id="search"></a>

## Search & Profiling · 推理时搜索与硬件反馈

预算相同时，如何选择下一个候选，何时回退到历史版本？对应综述第 6 节。

- `2026-02` [K-Search: LLM Kernel Generation via Co-Evolving Intrinsic World Model](https://arxiv.org/abs/2602.19128v2) · [PDF](https://arxiv.org/pdf/2602.19128v2) — 考察生成时如何共同更新内核与指导搜索的内部模型。
- `2025-11` [KernelBand: Steering LLM-based Kernel Optimization via Hardware-Aware Multi-Armed Bandits](https://arxiv.org/abs/2511.18868v2) · [PDF](https://arxiv.org/pdf/2511.18868v2) — 用硬件反馈引导多臂老虎机分配搜索机会。
- `2026-12` [SKS: Speculative Kernel Search with Budget-Aware Backup Valuation](https://arxiv.org/abs/2612.07459v1) · [PDF](https://arxiv.org/pdf/2612.07459v1) — 分析推测式内核搜索如何在预算约束下评估分支价值。
- `2026-11` [Warpline: Binary-Level Tracing and Unified Evidence for Agentic GPU Kernel Optimization](https://arxiv.org/abs/2611.04331v2) · [PDF](https://arxiv.org/pdf/2611.04331v2) — 将二进制级追踪接入内核优化，提供定位性能瓶颈的证据。

<details>
<summary>展开其余 48 项文献 · More papers</summary>

- `2026-12` [ARTISAN: Unlocking LLM Kernel Optimization on Hardware Agents Have Yet to Master](https://arxiv.org/abs/2612.36066v1) · [PDF](https://arxiv.org/pdf/2612.36066v1)
- `2026-12` [The Price of Control: An Empirical Study of Programming Representations and Profiling for LLM-Driven GPU Kernel Optimization](https://arxiv.org/abs/2612.39995v1) · [PDF](https://arxiv.org/pdf/2612.39995v1)
- `2026-12` [Understanding the "Recursive" in Recursive Self-Improvement: Lessons from Automated Kernel Optimization](https://arxiv.org/abs/2612.33075v1) · [PDF](https://arxiv.org/pdf/2612.33075v1)
- `2026-11` [Correct First, Fast Second: What a Local 7B Code Model Can and Cannot Do for GPU Kernel Optimization](https://arxiv.org/abs/2611.12079v1) · [PDF](https://arxiv.org/pdf/2611.12079v1)
- `2026-10` [Less is more: learning what to profile for GPU kernel optimization](https://arxiv.org/abs/2610.36576v1) · [PDF](https://arxiv.org/pdf/2610.36576v1)
- `2026-10` [Beyond Experience: Knowledge-Guided Evolution for NPU Kernel Generation](https://arxiv.org/abs/2610.27588v1) · [PDF](https://arxiv.org/pdf/2610.27588v1)
- `2026-09` [Xtrace: High-Fidelity GPU Intra-Kernel Tracing via Binary-Level Instruction Splicing](https://arxiv.org/abs/2609.28769v1) · [PDF](https://arxiv.org/pdf/2609.28769v1)
- `2026-09` [Argus: A GPU Tooling Framework for Automating Cross-Layer Performance Analysis](https://arxiv.org/abs/2609.12299v2) · [PDF](https://arxiv.org/pdf/2609.12299v2)
- `2026-09` [MaxKernel: Agentic Kernel Generation for TPUs](https://arxiv.org/abs/2609.04523v1) · [PDF](https://arxiv.org/pdf/2609.04523v1)
- `2026-08` [KernelBrain: Coarse-to-Fine, Budget-Aware Search for Agentic GPU Kernel Optimization](https://arxiv.org/abs/2608.02611v1) · [PDF](https://arxiv.org/pdf/2608.02611v1)
- `2026-06` [Optimizing CUDA like a Human: Micro-Profiling Tools as Expert Surrogates for LLM-Based GPU Kernel Optimization](https://arxiv.org/abs/2606.26453v2) · [PDF](https://arxiv.org/pdf/2606.26453v2)
- `2026-06` [LLM-Based Porting of Optimized C++ to CUDA Through Deoptimization and Reoptimization](https://arxiv.org/abs/2606.06063v1) · [PDF](https://arxiv.org/pdf/2606.06063v1)
- `2026-06` [SpecGen: Accelerating Agentic Kernel Optimization with Speculative Generation](https://arxiv.org/abs/2606.17518v1) · [PDF](https://arxiv.org/pdf/2606.17518v1)
- `2026-05` [What Do Evolutionary Coding Agents Evolve?](https://arxiv.org/abs/2605.20086v1) · [PDF](https://arxiv.org/pdf/2605.20086v1)
- `2026-05` [Kernel Foundry: A Diagnosis-driven Evolutionary Kernel Optimizer with Multi-Experts](https://arxiv.org/abs/2605.30359v2) · [PDF](https://arxiv.org/pdf/2605.30359v2)
- `2026-04` [AdaExplore: Failure-Driven Adaptation and Diversity-Preserving Search for Efficient Kernel Generation](https://arxiv.org/abs/2604.16625v3) · [PDF](https://arxiv.org/pdf/2604.16625v3)
- `2026-04` [LEO: Tracing GPU Stall Root Causes via Cross-Vendor Backward Slicing](https://arxiv.org/abs/2604.20032v2) · [PDF](https://arxiv.org/pdf/2604.20032v2)
- `2026-03` [AVO: Agentic Variation Operators for Autonomous Evolutionary Search](https://arxiv.org/abs/2603.24517v2) · [PDF](https://arxiv.org/pdf/2603.24517v2)
- `2026-03` [Improving Efficiency of GPU Kernel Optimization Agents using a Domain-Specific Language and Speed-of-Light Guidance](https://arxiv.org/abs/2603.29010v1) · [PDF](https://arxiv.org/pdf/2603.29010v1)
- `2026-03` [AutoKernel: Autonomous GPU Kernel Optimization via Iterative Agent-Driven Search](https://arxiv.org/abs/2603.21331v1) · [PDF](https://arxiv.org/pdf/2603.21331v1)
- `2026-03` [KernelFoundry: Hardware-aware evolutionary GPU kernel optimization](https://arxiv.org/abs/2603.12440v2) · [PDF](https://arxiv.org/pdf/2603.12440v2)
- `2026-02` [OptiML: An End-to-End Framework for Program Synthesis and CUDA Kernel Optimization](https://arxiv.org/abs/2602.12305v1) · [PDF](https://arxiv.org/pdf/2602.12305v1)
- `2026-01` [MaxCode: A Max-Reward Reinforcement Learning Framework for Automated Code Optimization](https://arxiv.org/abs/2601.05475v1) · [PDF](https://arxiv.org/pdf/2601.05475v1)
- `2026-01` [A Two-Stage GPU Kernel Tuner Combining Semantic Refactoring and Search-Based Optimization](https://arxiv.org/abs/2601.12698v3) · [PDF](https://arxiv.org/pdf/2601.12698v3)
- `2025-12` [GPU Kernel Optimization Beyond Full Builds: An LLM Framework with Minimal Executable Programs](https://arxiv.org/abs/2512.22147v1) · [PDF](https://arxiv.org/pdf/2512.22147v1)
- `2025-12` [TritonForge: Profiling-Guided Framework for Automated Triton Kernel Optimization](https://arxiv.org/abs/2512.09196v2) · [PDF](https://arxiv.org/pdf/2512.09196v2)
- `2025-12` [KernelEvolve: Scaling Agentic Kernel Coding for Heterogeneous AI Accelerators at Meta](https://arxiv.org/abs/2512.23236v4) · [PDF](https://arxiv.org/pdf/2512.23236v4)
- `2025-12` [PEAK: A Performance Engineering AI-Assistant for GPU Kernels Powered by Natural Language Transformations](https://arxiv.org/abs/2512.19018v1) · [PDF](https://arxiv.org/pdf/2512.19018v1)
- `2025-10` [CodeEvolve: an open-source evolutionary framework for algorithmic discovery and optimization](https://arxiv.org/abs/2510.14150v6) · [PDF](https://arxiv.org/pdf/2510.14150v6)
- `2025-10` [EvoEngineer: Mastering Automated CUDA Kernel Code Evolution with Large Language Models](https://arxiv.org/abs/2510.03760v2) · [PDF](https://arxiv.org/pdf/2510.03760v2)
- `2025-08` [SwizzlePerf: Hardware-Aware LLMs for GPU Kernel Performance Optimization](https://arxiv.org/abs/2508.20258v1) · [PDF](https://arxiv.org/pdf/2508.20258v1)
- `2025-07` [Geak: Introducing Triton Kernel AI Agent & Evaluation Benchmarks](https://arxiv.org/abs/2507.23194v1) · [PDF](https://arxiv.org/pdf/2507.23194v1)
- `2025-06` [GPU Kernel Scientist: An LLM-Driven Framework for Iterative Kernel Optimization](https://arxiv.org/abs/2506.20807v2) · [PDF](https://arxiv.org/pdf/2506.20807v2)
- `2025-06` [AlphaEvolve: A coding agent for scientific and algorithmic discovery](https://arxiv.org/abs/2506.13131v1) · [PDF](https://arxiv.org/pdf/2506.13131v1)
- `2025-06` [Compiler-R1: Towards Agentic Compiler Auto-tuning with Reinforcement Learning](https://arxiv.org/abs/2506.15701v1) · [PDF](https://arxiv.org/pdf/2506.15701v1)
- `2025-06` [CompilerGPT: Leveraging Large Language Models for Analyzing and Acting on Compiler Optimization Reports](https://arxiv.org/abs/2506.06227v2) · [PDF](https://arxiv.org/pdf/2506.06227v2)
- `2025-05` [QiMeng-TensorOp: Automatically Generating High-Performance Tensor Operators with Hardware Primitives](https://arxiv.org/abs/2505.06302v1) · [PDF](https://arxiv.org/pdf/2505.06302v1)
- `2025-02` [S*: Test Time Scaling for Code Generation](https://arxiv.org/abs/2502.14382v1) · [PDF](https://arxiv.org/pdf/2502.14382v1)
- `2024-10` [Improving Parallel Program Performance with LLM Optimizers via Agent-System Interfaces](https://arxiv.org/abs/2410.15625v4) · [PDF](https://arxiv.org/pdf/2410.15625v4)
- `2024-09` [RethinkMCTS: Refining Erroneous Thoughts in Monte Carlo Tree Search for Code Generation](https://arxiv.org/abs/2409.09584v2) · [PDF](https://arxiv.org/pdf/2409.09584v2)
- `2024-06` [Accessing GPT-4 level Mathematical Olympiad Solutions via Monte Carlo Tree Self-refine with LLaMa-3 8B](https://arxiv.org/abs/2406.07394v1) · [PDF](https://arxiv.org/pdf/2406.07394v1)
- `2023-06` [Is Self-Repair a Silver Bullet for Code Generation?](https://arxiv.org/abs/2306.09896v5) · [PDF](https://arxiv.org/pdf/2306.09896v5)
- `2022-12` [BaCO: A Fast and Portable Bayesian Compiler Optimization Framework](https://arxiv.org/abs/2212.11142v2) · [PDF](https://arxiv.org/pdf/2212.11142v2)
- `2022-10` [Benchmarking optimization algorithms for auto-tuning GPU kernels](https://arxiv.org/abs/2210.01465v1) · [PDF](https://arxiv.org/pdf/2210.01465v1)
- `2019-03` [Dissecting the NVidia Turing T4 GPU via Microbenchmarking](https://arxiv.org/abs/1903.07486v1) · [PDF](https://arxiv.org/pdf/1903.07486v1)
- `2018-10` [Massively Parallel Hyperparameter Tuning](https://arxiv.org/abs/1810.05934v1) · [PDF](https://arxiv.org/pdf/1810.05934v1)
- `2018-04` [Dissecting the NVIDIA Volta GPU Architecture via Microbenchmarking](https://arxiv.org/abs/1804.06826v1) · [PDF](https://arxiv.org/pdf/1804.06826v1)
- `2015-04` [Illuminating search spaces by mapping elites](https://arxiv.org/abs/1504.04909v1) · [PDF](https://arxiv.org/pdf/1504.04909v1)

</details>

[↑ Contents](#contents)

<a id="compilers"></a>

## Compilers & DSLs · 编译器、表示与自动调优

表示决定生成器能够改写哪些决策，也决定编译器还能检查什么。对应综述第 3–4 节。

- `2018-02` [TVM: An Automated End-to-End Optimizing Compiler for Deep Learning](https://arxiv.org/abs/1802.04799v3) · [PDF](https://arxiv.org/pdf/1802.04799v3) — 从深度学习编译栈理解计算图、算子与后端之间的分工。
- `2020-06` [Ansor: Generating High-Performance Tensor Programs for Deep Learning](https://arxiv.org/abs/2006.06762v5) · [PDF](https://arxiv.org/pdf/2006.06762v5) — 研究如何在较大的张量程序空间中搜索高性能调度。
- `2019-06` [Triton: an intermediate language and compiler for tiled neural network computations](https://doi.org/10.1145/3315508.3329973) — 以分块计算的中间表示理解生成代码与硬件映射的边界。

<details>
<summary>展开其余 42 项文献 · More papers</summary>

- `2026-09` [Exo-GPU: Safe, Imperative, User-schedulable Programming for Tensor Cores](https://arxiv.org/abs/2609.16389v1) · [PDF](https://arxiv.org/pdf/2609.16389v1)
- `2026-09` [AI as a Compiler: Compiling Triton kernels without the Triton compiler](https://arxiv.org/abs/2609.36800v1) · [PDF](https://arxiv.org/pdf/2609.36800v1)
- `2026-06` [Fearless Concurrency on the GPU](https://arxiv.org/abs/2606.15991v2) · [PDF](https://arxiv.org/pdf/2606.15991v2)
- `2026-04` [Prism: Symbolic Superoptimization of Tensor Programs](https://arxiv.org/abs/2604.15272v1) · [PDF](https://arxiv.org/pdf/2604.15272v1)
- `2026-04` [FACT: Compositional Kernel Synthesis with a Three-Stage Agentic Workflow](https://arxiv.org/abs/2604.26666v2) · [PDF](https://arxiv.org/pdf/2604.26666v2)
- `2025-07` [NineToothed: A Triton-Based High-Level Domain-Specific Language for Machine Learning](https://arxiv.org/abs/2507.11978v1) · [PDF](https://arxiv.org/pdf/2507.11978v1)
- `2025-06` [HPCTransCompile: An AI Compiler Generated Dataset for High-Performance CUDA Transpilation and LLM Preliminary Exploration](https://arxiv.org/abs/2506.10401v2) · [PDF](https://arxiv.org/pdf/2506.10401v2)
- `2025-05` [QiMeng-Xpiler: Transcompiling Tensor Programs for Deep Learning Systems with a Neural-Symbolic Approach](https://arxiv.org/abs/2505.02146v1) · [PDF](https://arxiv.org/pdf/2505.02146v1)
- `2025-05` [Autocomp: A Powerful and Portable Code Optimizer for Tensor Accelerators](https://arxiv.org/abs/2505.18574v5) · [PDF](https://arxiv.org/pdf/2505.18574v5)
- `2025-05` [LEGO-Compiler: Enhancing Neural Compilation Through Translation Composability](https://arxiv.org/abs/2505.20356v1) · [PDF](https://arxiv.org/pdf/2505.20356v1)
- `2025-04` [TileLang: A Composable Tiled Programming Model for AI Systems](https://arxiv.org/abs/2504.17577v2) · [PDF](https://arxiv.org/pdf/2504.17577v2)
- `2025-03` [VecTrans: Enhancing Compiler Auto-Vectorization through LLM-Assisted Code Transformations](https://arxiv.org/abs/2503.19449v3) · [PDF](https://arxiv.org/pdf/2503.19449v3)
- `2025-01` [CuAsmRL: Optimizing GPU SASS Schedules via Deep Reinforcement Learning](https://arxiv.org/abs/2501.08071v1) · [PDF](https://arxiv.org/pdf/2501.08071v1)
- `2024-10` [ThunderKittens: Simple, Fast, and Adorable AI Kernels](https://arxiv.org/abs/2410.20399v1) · [PDF](https://arxiv.org/pdf/2410.20399v1)
- `2024-07` [Meta Large Language Model Compiler: Foundation Models of Compiler Optimization](https://arxiv.org/abs/2407.02524v1) · [PDF](https://arxiv.org/pdf/2407.02524v1)
- `2024-05` [Mirage: A Multi-Level Superoptimizer for Tensor Programs](https://arxiv.org/abs/2405.05751v3) · [PDF](https://arxiv.org/pdf/2405.05751v3)
- `2024-04` [CompilerDream: Learning a Compiler World Model for General Code Optimization](https://arxiv.org/abs/2404.16077v4) · [PDF](https://arxiv.org/pdf/2404.16077v4)
- `2024-03` [SIP: Autotuning GPU Native Schedules via Stochastic Instruction Perturbation](https://arxiv.org/abs/2403.16863v1) · [PDF](https://arxiv.org/pdf/2403.16863v1)
- `2024-03` [LOOPer: A Learned Automatic Code Optimizer For Polyhedral Compilers](https://arxiv.org/abs/2403.11522v4) · [PDF](https://arxiv.org/pdf/2403.11522v4)
- `2024-03` [IRCoder: Intermediate Representations Make Language Models Robust Multilingual Code Generators](https://arxiv.org/abs/2403.03894v3) · [PDF](https://arxiv.org/pdf/2403.03894v3)
- `2024-01` [Can Large Language Models Write Parallel Code?](https://arxiv.org/abs/2401.12554v3) · [PDF](https://arxiv.org/pdf/2401.12554v3)
- `2023-09` [Large Language Models for Compiler Optimization](https://arxiv.org/abs/2309.07062v1) · [PDF](https://arxiv.org/pdf/2309.07062v1)
- `2023-05` [Descend: A Safe GPU Systems Programming Language](https://arxiv.org/abs/2305.03448v1) · [PDF](https://arxiv.org/pdf/2305.03448v1)
- `2023-01` [Operator Fusion in XLA: Analysis and Evaluation](https://arxiv.org/abs/2301.13062v1) · [PDF](https://arxiv.org/pdf/2301.13062v1)
- `2022-10` [Hidet: Task-Mapping Programming Paradigm for Deep Learning Tensor Programs](https://arxiv.org/abs/2210.09603v2) · [PDF](https://arxiv.org/pdf/2210.09603v2)
- `2022-07` [TensorIR: An Abstraction for Automatic Tensorized Program Optimization](https://arxiv.org/abs/2207.04296v2) · [PDF](https://arxiv.org/pdf/2207.04296v2)
- `2022-07` [Code Translation with Compiler Representations](https://arxiv.org/abs/2207.03578v5) · [PDF](https://arxiv.org/pdf/2207.03578v5)
- `2022-05` [Tensor Program Optimization with Probabilistic Programs](https://arxiv.org/abs/2205.13603v2) · [PDF](https://arxiv.org/pdf/2205.13603v2)
- `2022-02` [Learning to Combine Instructions in LLVM Compiler](https://arxiv.org/abs/2202.12379v1) · [PDF](https://arxiv.org/pdf/2202.12379v1)
- `2022-01` [Transfer-Tuning: Reusing Auto-Schedules for Efficient Tensor Program Code Generation](https://arxiv.org/abs/2201.05587v2) · [PDF](https://arxiv.org/pdf/2201.05587v2)
- `2021-08` [High Performance GPU Code Generation for Matrix-Matrix Multiplication using MLIR: Some Early Results](https://arxiv.org/abs/2108.13191v1) · [PDF](https://arxiv.org/pdf/2108.13191v1)
- `2021-01` [MLGO: a Machine Learning Guided Compiler Optimizations Framework](https://arxiv.org/abs/2101.04808v1) · [PDF](https://arxiv.org/pdf/2101.04808v1)
- `2020-06` [Automatic Kernel Generation for Volta Tensor Cores](https://arxiv.org/abs/2006.12645v3) · [PDF](https://arxiv.org/pdf/2006.12645v3)
- `2020-02` [MLIR: A Compiler Infrastructure for the End of Moore’s Law](https://arxiv.org/abs/2002.11054v2) · [PDF](https://arxiv.org/pdf/2002.11054v2)
- `2020-01` [Chameleon: Adaptive Code Optimization for Expedited Deep Neural Network Compilation](https://arxiv.org/abs/2001.08743v1) · [PDF](https://arxiv.org/pdf/2001.08743v1)
- `2019-10` [TASO: optimizing deep learning computation with automatic generation of graph substitutions](https://doi.org/10.1145/3341301.3359630)
- `2019-04` [Relay: A High-Level Compiler for Deep Learning](https://arxiv.org/abs/1904.08368v2) · [PDF](https://arxiv.org/pdf/1904.08368v2)
- `2018-05` [Learning to Optimize Tensor Programs](https://arxiv.org/abs/1805.08166v4) · [PDF](https://arxiv.org/pdf/1805.08166v4)
- `2018-05` [Glow: Graph Lowering Compiler Techniques for Neural Networks](https://arxiv.org/abs/1805.00907v3) · [PDF](https://arxiv.org/pdf/1805.00907v3)
- `2013-06` [Halide: a language and compiler for optimizing parallelism, locality, and recomputation in image processing pipelines](https://doi.org/10.1145/2491956.2462176)
- `2009-04` [Roofline: an insightful visual performance model for multicore architectures](https://doi.org/10.1145/1498765.1498785)
- `1967` [Validity of the single processor approach to achieving large scale computing capabilities](https://doi.org/10.1145/1465482.1465560)

</details>

[↑ Contents](#contents)

<a id="verification"></a>

## Correctness & Verification · 正确性与验证

通过测试能否排除未写回、数据竞争或利用判定器漏洞的实现？对应综述第 8 节。

- `2026-11` [KernelAudit: Contract-Aware Auditing of Validators for LLM-Generated GPU Kernels](https://arxiv.org/abs/2611.15506v1) · [PDF](https://arxiv.org/pdf/2611.15506v1) — 审计生成内核的验证器，检查其是否真正覆盖算子契约。
- `2026-10` [RESOLVE: Language-Agnostic Validation of GPU Kernels Through Testing, Reduction, and Proof](https://arxiv.org/abs/2610.05683v1) · [PDF](https://arxiv.org/pdf/2610.05683v1) — 结合测试、归约与证明研究跨语言的 GPU 内核验证。
- `2026-12` [TensorRace: Verifying Data-Race Freedom of Modern GPU Kernels](https://arxiv.org/abs/2612.03145v1) · [PDF](https://arxiv.org/pdf/2612.03145v1) — 检查现代 GPU 内核中并发读写可能引入的数据竞争。

<details>
<summary>展开其余 10 项文献 · More papers</summary>

- `2026-12` [TensorLean: Formal Verification of Production GPU Kernels](https://arxiv.org/abs/2612.05654v1) · [PDF](https://arxiv.org/pdf/2612.05654v1)
- `2026-12` [Lightspeed: Trustworthy Feedback for Agentic Improvement Loops, Tested on CUDA Kernel Optimization](https://arxiv.org/abs/2612.37458v1) · [PDF](https://arxiv.org/pdf/2612.37458v1)
- `2026-11` [SentryWard: Formal Verification of Warp-Specialized GPU Kernels](https://arxiv.org/abs/2611.33817v1) · [PDF](https://arxiv.org/pdf/2611.33817v1)
- `2026-11` [LARK: Lean-Assisted Reasoning for LLM-Generated GPU Kernels](https://arxiv.org/abs/2611.02028v1) · [PDF](https://arxiv.org/pdf/2611.02028v1)
- `2026-11` [Red-Teaming the Reward: A Verifier and Benchmark for Triton Kernel Optimization Agents](https://arxiv.org/abs/2611.38125v1) · [PDF](https://arxiv.org/pdf/2611.38125v1)
- `2026-11` [Understanding the Impact of Tolerance Threshold in Automated GPU Kernel Optimization](https://arxiv.org/abs/2611.40607v1) · [PDF](https://arxiv.org/pdf/2611.40607v1)
- `2026-09` [Measuring the Checker: Mutation Analysis for GPU-Kernel Benchmark Oracles](https://arxiv.org/abs/2609.22220v1) · [PDF](https://arxiv.org/pdf/2609.22220v1)
- `2026-08` [A Contract-Grade Verifier for LLM-Generated GPU Kernels, and a Native Blackwell Backward for the Gated-Linear-Recurrence Family](https://arxiv.org/abs/2608.12700v2) · [PDF](https://arxiv.org/pdf/2608.12700v2)
- `2025-11` [ProofWright: Towards Agentic Formal Verification of CUDA](https://arxiv.org/abs/2511.12294v2) · [PDF](https://arxiv.org/pdf/2511.12294v2)
- `2025-11` [Equivalence Checking of ML GPU Kernels](https://arxiv.org/abs/2511.12638v3) · [PDF](https://arxiv.org/pdf/2511.12638v3)

</details>

[↑ Contents](#contents)

<a id="benchmarks"></a>

## Benchmarks & Portability · 评测基准与跨平台迁移

任务粒度、参照实现和可计时集合如何改变结果？对应综述第 8–9 节。

- `2025-02` [KernelBench: Can LLMs Write Efficient GPU Kernels?](https://arxiv.org/abs/2502.10517v1) · [PDF](https://arxiv.org/pdf/2502.10517v1) — 以 PyTorch 任务测试生成代码的正确性和速度。下方提供十轮记录复算。
- `2026-05` [KernelBenchX: A Comprehensive Benchmark for Evaluating LLM-Generated GPU Kernels](https://arxiv.org/abs/2605.04956v2) · [PDF](https://arxiv.org/pdf/2605.04956v2) — 从多设备评估切入，比较全量达标数与共同任务的配对结果。
- `2026-01` [FlashInfer-Bench: Building the Virtuous Cycle for AI-driven LLM Systems](https://arxiv.org/abs/2601.00227v1) · [PDF](https://arxiv.org/pdf/2601.00227v1) — 用真实推理系统的任务定义与测量连接内核开发和部署。

<details>
<summary>展开其余 27 项文献 · More papers</summary>

- `2026-12` [SWE-KERNEL-BENCH: A Live Benchmark for GPU Kernel Generation](https://arxiv.org/abs/2612.21630v1) · [PDF](https://arxiv.org/pdf/2612.21630v1)
- `2026-12` [Beyond Speedups: Capability, Correctness, and Coverage in Agentic Kernel Generation](https://arxiv.org/abs/2612.15895v1) · [PDF](https://arxiv.org/pdf/2612.15895v1)
- `2026-11` [AscendGYM: A Cost-Aware Kernel Optimization Benchmark for Real-World Workloads on Ascend NPUs](https://arxiv.org/abs/2611.17621v1) · [PDF](https://arxiv.org/pdf/2611.17621v1)
- `2026-10` [D2K-Bench: Can LLM Agents Turn Expert Designs into Efficient GPU Kernels?](https://arxiv.org/abs/2610.03226v1) · [PDF](https://arxiv.org/pdf/2610.03226v1)
- `2026-10` [EdgeKernelBench: Unified LLM-Driven Kernel Generation for Edge Backends](https://arxiv.org/abs/2610.24648v1) · [PDF](https://arxiv.org/pdf/2610.24648v1)
- `2026-08` [RealisticTritonBench: A Benchmark for Triton-Kernel Generation in Real-World AI Frameworks](https://arxiv.org/abs/2608.12004v1) · [PDF](https://arxiv.org/pdf/2608.12004v1)
- `2026-08` [CommBench: Can LLMs Write Correct and Efficient GPU Communication Code?](https://arxiv.org/abs/2608.04450v1) · [PDF](https://arxiv.org/pdf/2608.04450v1)
- `2026-08` [PTXBench: Evaluating and Adapting LLMs for GPU Kernel Optimization with Architecture-specific PTX](https://arxiv.org/abs/2608.17379v3) · [PDF](https://arxiv.org/pdf/2608.17379v3)
- `2026-07` [Are LLM-Generated GPU Kernels Production-Ready? A Trace-Driven Benchmark and Optimization Agent](https://arxiv.org/abs/2607.14541v1) · [PDF](https://arxiv.org/pdf/2607.14541v1)
- `2026-07` [KernelGenBench: Can LLMs and Agents Write Efficient Kernels Across Operator Sources and Hardware Platforms?](https://arxiv.org/abs/2607.27231v3) · [PDF](https://arxiv.org/pdf/2607.27231v3)
- `2026-07` [KernelBench-Verified: Do LLM-Generated Kernels Actually Beat PyTorch?](https://arxiv.org/abs/2607.16241v1) · [PDF](https://arxiv.org/pdf/2607.16241v1)
- `2026-07` [NKI-Agent: Domain-Specific Fine-Tuning and Agentic Tool Use for Neuron Kernel Generation](https://arxiv.org/abs/2607.04395v1) · [PDF](https://arxiv.org/pdf/2607.04395v1)
- `2026-07` [CANN Bench: Benchmarking Agent Generated Kernels Against Real NPU and Algorithmic Limits](https://arxiv.org/abs/2607.20518v1) · [PDF](https://arxiv.org/pdf/2607.20518v1)
- `2026-05` [FastKernels: Benchmarking GPU Kernel Generation in Production](https://arxiv.org/abs/2605.23215v3) · [PDF](https://arxiv.org/pdf/2605.23215v3)
- `2026-05` [CUDABeaver: Benchmarking LLM-Based Automated CUDA Debugging](https://arxiv.org/abs/2605.08455v2) · [PDF](https://arxiv.org/pdf/2605.08455v2)
- `2026-05` [AgentKernelArena: Generalization-Aware Benchmarking of GPU Kernel Optimization Agents](https://arxiv.org/abs/2605.16819v1) · [PDF](https://arxiv.org/pdf/2605.16819v1)
- `2026-05` [CUDAHercules: Benchmarking Hardware-Aware Expert-level CUDA Optimization for LLMs](https://arxiv.org/abs/2605.08467v1) · [PDF](https://arxiv.org/pdf/2605.08467v1)
- `2026-03` [SOL-ExecBench: Speed-of-Light Benchmarking for Real-World GPU Kernels Against Hardware Limits](https://arxiv.org/abs/2603.19173v1) · [PDF](https://arxiv.org/pdf/2603.19173v1)
- `2026-03` [KernelCraft: Benchmarking for Agentic Close-to-Metal Kernel Generation on Emerging Hardware](https://arxiv.org/abs/2603.08721v2) · [PDF](https://arxiv.org/pdf/2603.08721v2)
- `2026-03` [CUDABench: Benchmarking LLMs for Text-to-CUDA Generation](https://arxiv.org/abs/2603.02236v1) · [PDF](https://arxiv.org/pdf/2603.02236v1)
- `2026-02` [ISO-Bench: Can Coding Agents Optimize Real-World Inference Workloads?](https://arxiv.org/abs/2602.19594v1) · [PDF](https://arxiv.org/pdf/2602.19594v1)
- `2026-01` [AscendKernelGen: A Systematic Study of LLM-Based Kernel Generation for Neural Processing Units](https://arxiv.org/abs/2601.07160v2) · [PDF](https://arxiv.org/pdf/2601.07160v2)
- `2025-12` [Agentic Operator Generation for ML ASICs](https://arxiv.org/abs/2512.10977v1) · [PDF](https://arxiv.org/pdf/2512.10977v1)
- `2025-09` [Towards Robust Agentic CUDA Kernel Benchmarking, Verification, and Optimization](https://arxiv.org/abs/2509.14279v1) · [PDF](https://arxiv.org/pdf/2509.14279v1)
- `2025-07` [NPUEval: Optimizing NPU Kernels with LLMs and Open Source Compilers](https://arxiv.org/abs/2507.14403v1) · [PDF](https://arxiv.org/pdf/2507.14403v1)
- `2025-07` [MultiKernelBench: A Multi-Platform Benchmark for Kernel Generation](https://arxiv.org/abs/2507.17773v2) · [PDF](https://arxiv.org/pdf/2507.17773v2)
- `2025-02` [TritonBench: Benchmarking Large Language Model Capabilities for Generating Triton Operators](https://arxiv.org/abs/2502.14752v1) · [PDF](https://arxiv.org/pdf/2502.14752v1)

</details>

[↑ Contents](#contents)

<a id="deployment"></a>

## Kernels & Deployment · 专用内核与系统部署

局部加速能否转化为吞吐提升？还需考虑融合、分派、显存与服务负载。对应综述第 10 节。

- `2022-05` [FlashAttention: Fast and Memory-Efficient Exact Attention with IO-Awareness](https://arxiv.org/abs/2205.14135v2) · [PDF](https://arxiv.org/pdf/2205.14135v2) — 从存储层次与 I/O 成本理解专用注意力内核的设计。
- `2026-12` [Assay: Agents Propose, Code Disposes. Gate-Guarded Autonomous Optimization of LLM Inference Throughput](https://arxiv.org/abs/2612.31832v2) · [PDF](https://arxiv.org/pdf/2612.31832v2) — 通过融合丢失与 KV 容量变化解释局部提速和吞吐下降为何能同时发生。
- `2026-12` [RedRSI-Serve: A Trustworthy, High-Efficiency, and Self-Evolving Multi-Agent RSI System for Production LLM Serving](https://arxiv.org/abs/2612.18163v2) · [PDF](https://arxiv.org/pdf/2612.18163v2) — 把多智能体自改进从单算子扩展到生产推理服务。

<details>
<summary>展开其余 27 项文献 · More papers</summary>

- `2026-12` [μSmith: An Agentic Factory for the Fastest Specialized LLM Serving Engines](https://arxiv.org/abs/2612.02898v1) · [PDF](https://arxiv.org/pdf/2612.02898v1)
- `2026-12` [MAGOS: An Autonomous Megakernel Agent for Jointly Optimizing Task Graphs, Operators, and Schedules](https://arxiv.org/abs/2612.36795v1) · [PDF](https://arxiv.org/pdf/2612.36795v1)
- `2026-12` [VitaKernels: Unlocking Hidden Speedups in Scientific AI via Agentic GPU Kernel Optimization](https://arxiv.org/abs/2612.22237v1) · [PDF](https://arxiv.org/pdf/2612.22237v1)
- `2026-12` [A Fast Kernel Is Not a Ship: Field Lessons from Agentic Optimization in vLLM](https://arxiv.org/abs/2612.15505v1) · [PDF](https://arxiv.org/pdf/2612.15505v1)
- `2026-09` [ForgeMegakernel: A General Framework for Efficient Auto-Regressive Model Decode Megakernels](https://arxiv.org/abs/2609.12379v1) · [PDF](https://arxiv.org/pdf/2609.12379v1)
- `2026-09` [KernelOPT: Dispatch-Aware Agentic Search for GPU Kernel Optimization](https://arxiv.org/abs/2609.30059v3) · [PDF](https://arxiv.org/pdf/2609.30059v3)
- `2026-09` [How Much of a Real Workload Can LLM-Generated GPU Kernels Actually Reach?](https://arxiv.org/abs/2609.21058v1) · [PDF](https://arxiv.org/pdf/2609.21058v1)
- `2026-06` [AutoMegaKernel: A Statically-Checked Agent Harness for Self-Retargeting Megakernel Synthesis](https://arxiv.org/abs/2606.09682v1) · [PDF](https://arxiv.org/pdf/2606.09682v1)
- `2026-05` [Ada-MK: Adaptive MegaKernel Optimization via Automated DAG-based Search for LLM Inference](https://arxiv.org/abs/2605.11581v1) · [PDF](https://arxiv.org/pdf/2605.11581v1)
- `2026-04` [Event Tensor: A Unified Abstraction for Compiling Dynamic Megakernel](https://arxiv.org/abs/2604.13327v2) · [PDF](https://arxiv.org/pdf/2604.13327v2)
- `2026-03` [FlashAttention-4: Algorithm and Kernel Pipelining Co-Design for Asymmetric Hardware Scaling](https://arxiv.org/abs/2603.05451v1) · [PDF](https://arxiv.org/pdf/2603.05451v1)
- `2026-01` [DiffBench Meets DiffAgent: End-to-End LLM-Driven Diffusion Acceleration Code Generation](https://arxiv.org/abs/2601.03178v1) · [PDF](https://arxiv.org/pdf/2601.03178v1)
- `2025-12` [MPK: A Compiler and Runtime for Mega-Kernelizing Tensor Programs](https://arxiv.org/abs/2512.22219v2) · [PDF](https://arxiv.org/pdf/2512.22219v2)
- `2025-11` [ParallelKittens: Systematic and Practical Simplification of Multi-GPU AI Kernels](https://arxiv.org/abs/2511.13940v1) · [PDF](https://arxiv.org/pdf/2511.13940v1)
- `2025-09` [LiquidGEMM: Hardware-Efficient W4A8 GEMM Kernel for High-Performance LLM Serving](https://arxiv.org/abs/2509.01229v1) · [PDF](https://arxiv.org/pdf/2509.01229v1)
- `2025-06` [FlashMoE: Fast Distributed MoE in a Single Kernel](https://arxiv.org/abs/2506.04667v3) · [PDF](https://arxiv.org/pdf/2506.04667v3)
- `2025-06` [REASONING COMPILER: LLM-Guided Optimizations for Efficient Model Serving](https://arxiv.org/abs/2506.01374v5) · [PDF](https://arxiv.org/pdf/2506.01374v5)
- `2025-03` [TileLink: Generating Efficient Compute-Communication Overlapping Kernels using Tile-Centric Primitives](https://arxiv.org/abs/2503.20313v3) · [PDF](https://arxiv.org/pdf/2503.20313v3)
- `2025-01` [Highly Optimized Kernels and Fine-Grained Codebooks for LLM Inference on Arm CPUs](https://arxiv.org/abs/2501.00032v1) · [PDF](https://arxiv.org/pdf/2501.00032v1)
- `2025-01` [FlashInfer: Efficient and Customizable Attention Engine for LLM Inference Serving](https://arxiv.org/abs/2501.01005v2) · [PDF](https://arxiv.org/pdf/2501.01005v2)
- `2024-12` [Flex Attention: A Programming Model for Generating Optimized Attention Kernels](https://arxiv.org/abs/2412.05496v1) · [PDF](https://arxiv.org/pdf/2412.05496v1)
- `2024-10` [Liger Kernel: Efficient Triton Kernels for LLM Training](https://arxiv.org/abs/2410.10989v3) · [PDF](https://arxiv.org/pdf/2410.10989v3)
- `2024-07` [FlashAttention-3: Fast and Accurate Attention with Asynchrony and Low-precision](https://arxiv.org/abs/2407.08608v1) · [PDF](https://arxiv.org/pdf/2407.08608v1)
- `2024-03` [FastDecode: High-Throughput GPU-Efficient LLM Serving using Heterogeneous Pipelines](https://arxiv.org/abs/2403.11421v1) · [PDF](https://arxiv.org/pdf/2403.11421v1)
- `2023-12` [PowerInfer: Fast Large Language Model Serving with a Consumer-grade GPU](https://arxiv.org/abs/2312.12456v2) · [PDF](https://arxiv.org/pdf/2312.12456v2)
- `2023-11` [FlashDecoding++: Faster Large Language Model Inference on GPUs](https://arxiv.org/abs/2311.01282v4) · [PDF](https://arxiv.org/pdf/2311.01282v4)
- `2023-07` [FlashAttention-2: Faster Attention with Better Parallelism and Work Partitioning](https://arxiv.org/abs/2307.08691v1) · [PDF](https://arxiv.org/pdf/2307.08691v1)

</details>

[↑ Contents](#contents)

<a id="statistics"></a>

## Measurement & Bounds · 统计方法与可识别范围

只有边际计数时，能否判断两组在共同有效任务上的差异？本组提供第 9 节与附录 D 的方法背景。

- `2000-10` [Bounds for cell entries in contingency tables given marginal totals and decomposable graphs](https://doi.org/10.1073/pnas.97.22.11885) — 由边际总数推导列联表单元格的范围。
- `2002-01` [Benchmarking optimization software with performance profiles](https://doi.org/10.1007/s101070100263) — 用性能剖面比较多种优化方法，观察结论对容忍门槛的敏感性。

<details>
<summary>展开其余 4 项文献 · More papers</summary>

- `2019-05` [Quantifying and Detecting Individual Level ‘Always Survivor’ Causal Effects Under ‘Truncation by Death’ and Censoring Through Time](https://arxiv.org/abs/1905.11300v3) · [PDF](https://arxiv.org/pdf/1905.11300v3)
- `2018-05` [Treatment Effects on Ordinal Outcomes: Causal Estimands and Sharp Bounds](https://doi.org/10.3102/1076998618776435)
- `2013-11` [Entropy Bounds for Discrete Random Variables via Maximal Coupling](https://doi.org/10.1109/tit.2013.2274515)
- `2008-02` [Sharp bounds on the causal effects in randomized experiments with “truncation-by-death”](https://doi.org/10.1016/j.spl.2007.05.015)

</details>

[↑ Contents](#contents)

<a id="replay"></a>

## Datasets and replay · 数据与复算

- [KernelMosaic](https://huggingface.co/datasets/Miaow-Lab/KernelMosaic/tree/a61c8763df2e9b3d649b95fbd1ebec412c010330) — 训练示范与工具返回。
- [KernelBench samples](https://huggingface.co/datasets/ScalingIntelligence/kernelbench-samples/tree/b32b70bf2d84c7395a94a214e83183152233f298/iterative_refinement) — 三种反馈配置下的迭代记录。
- [EAT evolution traces](https://huggingface.co/datasets/eva98/eat-evolution-traces/tree/c035cde89336b7cf82df03cc99046153907ec099) — 团队协作、服务优化与验收轨迹。
- [KernelBenchX](https://huggingface.co/datasets/BonnieWang/KernelBenchX/tree/ca316db00c738ca786757e516d11f8e4de5e296f) — 跨设备回放与配对比较。

### 交付规则会改变哪一组领先吗？

固定 743 个模型与题目组合，涉及 250 道不同的题。E、P 都有执行反馈，P 还可在通过检查后的下一轮看到性能剖析。两组都完成了十轮调用。达标要求通过检查，且记录的内核运行时间为正、严格短于 PyTorch eager。

|交付规则|E / P 达标组合数|组合净差 P − E|E / P 覆盖题数|按题净差|
|---|---:|---:|---:|---:|
|十轮内至少一次达标|150 / 166|+16|121 / 132|+11|
|最后通过检查的程序达标|95 / 105|+10|77 / 88|+11|
|只计第十次提交|50 / 43|−7|41 / 39|−2|

按题去重时只要一个模型达标就计一题。调换交付规则改变了排名，这项复算不能估计剖析的因果效应。我们没有重新训练模型或测量 GPU 时间。

[汇总表](counts.csv) · [绘图数据](figure.json) · [复算脚本](replay.py)

```sh
python examples/kernel/replay.py
python skills/survey-writer/scripts/illustrate.py plot examples/kernel/figure.json work/kernel --intent "P minus E by delivery rule"
```

第一条命令复算汇总表净差。若有原综述的逐轮衍生表，可为 replay.py 加上 feedback-turns.csv 的路径，重新统计各任务并与汇总表比对。绘图依赖见[安装说明](../../README.md)。

<a id="contributing"></a>

## Contributing · 补充与勘误

在 [Issues](https://github.com/taishan1994/survey-writer/issues) 提供论文链接、使用版本、拟归类方向和具体理由。补技术继承关系时，请附上后作中明确说明复用的段落、页码或代码位置。截止日之后的工作留待下一版，避免与当前 PDF 的书目混淆。

维护者修改 [index.md.in](index.md.in) 与 [build_index.py](build_index.py)，用 `python examples/kernel/build_index.py` 重建清单。以 [papers.csv](paper/papers.csv) 和 [library.bib](paper/library.bib) 核对引用与版本。

[↑ Contents](#contents)

