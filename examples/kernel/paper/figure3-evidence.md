# 图 3 技术复用证据
29 条连线按来源到后作的方向记录。页码按链接版本的 PDF 顺序计。M 表示方法或提示（12 条），D 表示训练数据或环境（5 条），V 表示测试或验证组件（11 条）。I 只表示思路借鉴（1 条），原文没有声称沿用整个调度器。公开月份按首版，采用证据按所引版本。图中没有连线不表示不存在技术联系。

|来源|后作|类别|复用对象|原文检索词|证据页|
|---|---|---|---|---|---|
|CUDA-L1|CUDA-L2|M|继续预训练与分阶段强化学习，面向半精度矩阵乘法|extends CUDA-L1|[p. 5](https://arxiv.org/pdf/2512.02551v5#page=5)|
|CUDA Agent|NKI-Agent|M|将编译、验证和修复循环迁移到 Neuron|adapt the existing CUDA-Agent|[p. 1](https://arxiv.org/pdf/2607.04395v1#page=1)|
|Dr. Kernel|daVinci-kernel|M|沿用 TRLOO 策略训练和冷启动数据|follows DR. KERNEL|[p. 3](https://arxiv.org/pdf/2606.16497v3#page=3) [p. 5](https://arxiv.org/pdf/2606.16497v3#page=5)|
|ForgeKernel|CompoundingKernel|M|搜索停滞时以新设计重新开枝|From ForgeKernel we adapted|[p. 17](https://arxiv.org/pdf/2611.19230v1#page=17)|
|KernelBench|STARK|M|复用系统提示与上下文示例|we reuse the system message|[p. 12](https://arxiv.org/pdf/2510.16996v1#page=12)|
|KernelBench|CudaForge|M|复用首轮代码生成的单样本提示|One-shot Baseline Prompt|[p. 21](https://arxiv.org/pdf/2511.01884v2#page=21)|
|KernelBench|Kevin|D|使用 180 个任务进行多轮强化学习|180 KernelBench tasks|[p. 2](https://arxiv.org/pdf/2507.11948v1#page=2)|
|Kevin|ConCuR|D|用 Kevin-32B 生成推理轨迹|synthesized by Kevin-32B|[p. 2](https://arxiv.org/pdf/2510.07356v1#page=2)|
|ConCuR|DICE|D|扩充 ConCuR 数据，构造 CuKe|on top of the ConCuR dataset|[p. 3](https://arxiv.org/pdf/2602.11715v2#page=3)|
|CUDA Agent|AMDKernelVault|D|将 Ops-6K 任务改写为 HIP 生成任务|Built from CUDA-Agent-Ops-6K|[p. 5](https://arxiv.org/pdf/2609.12471v1#page=5)|
|KernelBench|StitchCUDA|D|修改训练环境，按 8 比 2 划分训练与测试任务|as our training environment|[p. 12](https://arxiv.org/pdf/2603.02637v2#page=12)|
|TritonRL|MKEvolve|V|评测管线引入作弊检测器|TritonRL-based|[p. 5](https://arxiv.org/pdf/2607.20501v1#page=5)|
|TritonBench|GEAK|V|修订 184 个 TritonBench-G 算子的测试|adapted from TritonBench-G|[p. 2](https://arxiv.org/pdf/2507.23194v1#page=2)|
|GEAK|KernelBand|V|复用修订后的基准，未据此推断搜索策略继承|corrected benchmark version provided by GEAK|[p. 15](https://arxiv.org/pdf/2511.18868v2#page=15)|
|AccelOpt|KernelOPT|M|借鉴角色分工和有界先进先出经验队列|KernelOPT adapts AccelOpt|[p. 3](https://arxiv.org/pdf/2609.30059v3#page=3) [p. 7](https://arxiv.org/pdf/2609.30059v3#page=7)|
|KernelBench|MaxKernel|V|将 33 个融合算子改编为 JaxBench 任务|33 fused operators adapted from the KernelBench|[p. 7](https://arxiv.org/pdf/2609.04523v1#page=7)|
|KernelBench|EvoEngineer|V|以 91 个算子构建评测集|derived from the KernelBench benchmark|[p. 6](https://arxiv.org/pdf/2510.03760v2#page=6)|
|CudaForge|KernelClaw|V|按固定形状预热，再用 CUDA 事件计时|warming up with fixed input shapes|[p. 14](https://arxiv.org/pdf/2603.10085v3#page=14) [p. 25](https://arxiv.org/pdf/2603.10085v3#page=25)|
|CudaForge|StitchCUDA|V|报告 15 轮改写中的最优耗时|best result obtained over 15|[p. 6](https://arxiv.org/pdf/2603.02637v2#page=6) [p. 11](https://arxiv.org/pdf/2603.02637v2#page=11)|
|SOL-ExecBench|KernelSeek|V|测试网格加入生产形状，包括 GQA|add production shapes|[p. 6](https://arxiv.org/pdf/2611.03517v1#page=6) [p. 21](https://arxiv.org/pdf/2611.03517v1#page=21)|
|AutoKernel|KernelArc|M|将优化手册改写为 Hopper 专用指导|Following AutoKernel|[p. 5](https://arxiv.org/pdf/2608.17071v2#page=5)|
|OpenEvolve|PIKE|M|PIKE-O 复用演化引擎及示例配置|builds on OpenEvolve|[p. 4](https://arxiv.org/pdf/2511.16964v2#page=4) [p. 5](https://arxiv.org/pdf/2511.16964v2#page=5)|
|MCTSr|KernelPro|M|重新扩展根节点以引入新种子|ROOT re-expansion|[p. 4](https://arxiv.org/pdf/2606.26453v2#page=4) [p. 10](https://arxiv.org/pdf/2606.26453v2#page=10)|
|ASHA|KernelBrain|I|借鉴逐级增加测量预算的思路，未认定复用调度器|Inspired by similar concept|[p. 3](https://arxiv.org/pdf/2608.02611v1#page=3) [p. 11](https://arxiv.org/pdf/2608.02611v1#page=11)|
|Reflexion|GEAK|M|反思式调试循环|introspective debugging|[p. 3](https://arxiv.org/pdf/2507.23194v1#page=3) [p. 5](https://arxiv.org/pdf/2507.23194v1#page=5)|
|CANN-Bench|AscendEvolve|V|沿用分阶段评测，重新校准性能参照|staged evaluation logic|[p. 6](https://arxiv.org/pdf/2610.27588v1#page=6) [p. 7](https://arxiv.org/pdf/2610.27588v1#page=7)|
|TritonBench|KernelBand|V|先查调用错误，再验证数值一致性|hier- archical evaluation structure|[p. 5](https://arxiv.org/pdf/2511.18868v2#page=5)|
|Volta|TAIC|V|扩展 PTX 验证器，支持新张量指令与异步复制|we extend Volta|[p. 2](https://arxiv.org/pdf/2609.36800v1#page=2) [p. 9](https://arxiv.org/pdf/2609.36800v1#page=9)|
|AutoTriton|Kernel Foundry|M|用 AutoTriton 内核初始化演化搜索|AutoTriton Init.|[p. 7](https://arxiv.org/pdf/2605.30359v2#page=7) [p. 9](https://arxiv.org/pdf/2605.30359v2#page=9)|

## 跨分支引用的前序工作

图中共 99 个节点，包括 98 篇已计入参考文献的论文和独立编号为 SW1 的软件项目。下表列出六项前序工作。全部节点的编号、首版提交、首次公开月、代表机构、署名和官方素材链接见 [figure3-affiliations.csv](figure3-affiliations.csv)。其中 RedRSI-Serve 的北京大学为合作单位，见所引论文第 16 页。DLRM-Bench 的首页没有列出单位，保留作者姓名。

|来源|时间|署名及维护信息|标识来源|
|---|---|---|---|
|[AutoKernel](https://arxiv.org/pdf/2603.21331v1#page=1)|[2026-03](https://api.datacite.org/dois/10.48550/arxiv.2603.21331)|RightNow AI|[RightNow AI](https://www.rightnowai.co/brand/rightnow-logo-black.svg)|
|[MCTSr](https://arxiv.org/pdf/2406.07394v1#page=1)|[2024-06](https://api.datacite.org/dois/10.48550/arxiv.2406.07394)|Fudan University · The Hong Kong Polytechnic University · Shanghai Artificial Intelligence Laboratory|[Shanghai AI Lab](https://www.shlab.org.cn/static/asset/2025/imgs/logo.svg)|
|[ASHA](https://arxiv.org/pdf/1810.05934v1#page=1)|[2018-10](https://api.datacite.org/dois/10.48550/arxiv.1810.05934)|Carnegie Mellon University · University of Washington · Google · UC Berkeley|[CMU](https://www.cmu.edu/)|
|[Reflexion](https://arxiv.org/pdf/2303.11366v1#page=1)|[2023-03](https://api.datacite.org/dois/10.48550/arxiv.2303.11366)|Northeastern University · MIT|[MIT](https://www.mit.edu/)|
|[CANN-Bench](https://arxiv.org/pdf/2607.20518v1#page=1)|[2026-07](https://api.datacite.org/dois/10.48550/arxiv.2607.20518)|Huawei|[Huawei](https://www.huawei.com/-/media/htemplate-home/1.0.1.20251205144752/components/assets/img/favicon-logo.svg)|
|[OpenEvolve](https://github.com/algorithmicsuperintelligence/openevolve)|[2025-05](https://github.com/algorithmicsuperintelligence/openevolve/commit/884ad1210f7ab2af13d121a7c177c718998a6694)|Asankhaya Sharma (author) · Algorithmic SuperIntelligence Labs (current maintainer)|[ASI Labs](https://algorithmicsuperintelligence.ai/static/fonts/jetbrains-mono-logo.woff2)|

OpenEvolve 的时间采用作者 Asankhaya Sharma 首个实现提交，不能据此认定仓库首次可见日期。[PyPI](https://pypi.org/project/openevolve/0.0.1/) 在 2025 年 6 月发布首个包。图中采用[当前维护组织官网](https://algorithmicsuperintelligence.ai/blog/openevolve-overview/index.html)的 AFGI Research 字标，按[官方 CSS](https://algorithmicsuperintelligence.ai/static/css/styles.css) 的 house-logo 专用字体转为矢量轮廓。该标识表示维护方上级品牌，与项目 PNG 图标及作者首发时的雇主无关。

## 未连线的例子

- [MEAKO，第 18 页](https://arxiv.org/pdf/2612.23217v1#page=18) 把 STARK 改成 Triton 对照组，不能把该实现归为 MEAKO 主方法。
- [SpecGen，第 9 页](https://arxiv.org/pdf/2606.17518v1#page=9) 将 CudaForge 列为比较系统。
- [SKS，第 3 页](https://arxiv.org/pdf/2612.07459v1#page=3) 在相关工作中讨论 SpecGen。二者分叉点不同，未据此推断方法继承。

## QiMeng-KernelAgent 的归属与连线

[论文首页](https://arxiv.org/pdf/2612.18369v2#page=1)列出中国科学院软件研究所、中国科学院大学和中国科学院计算技术研究所。图中采用两位通信作者彭少辉、李玲在[同系列工作首页](https://arxiv.org/pdf/2511.20100v1#page=1)列明的智能软件研究中心的[官方标识](https://isrc.iscas.ac.cn/images/logo-2.svg)，本篇署名按研究所层级记录。第 3 页将 QiMeng-Kernel 列入相关工作，未据此推断技术继承。
