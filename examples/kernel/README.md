# 交付规则会改变哪一组领先吗？

这是从 GPU Kernel 生成综述第 6.4 节提取的最小示例。[公开记录](https://huggingface.co/datasets/ScalingIntelligence/kernelbench-samples/tree/b32b70bf2d84c7395a94a214e83183152233f298/iterative_refinement)中只选 E、P 双方都有十轮编号调用的模型与题目组合。两组都能看到执行反馈，P 另可在通过检查后的下一轮看到性能剖析。反思组 G 不参加比较。达标要求检查通过，且记录时间为正、严格短于 eager 参照。

|规则|E / P 组合数，分母 743|E / P 题目数，分母 250|
|---|---|---|
|十轮内至少一次达标|150 / 166|121 / 132|
|最后一份通过检查的程序达标|95 / 105|77 / 88|
|第十次提交达标|50 / 43|41 / 39|

按题计分时只要一个模型达标就计一题，不能将该数值解释为单模型预期表现。只改变计分规则，按组合的净差依次为 +16、+10、−7。它没有识别性能剖析的因果效应，也无法预测重新部署控制器后产生的候选。

从仓库根目录运行 `python examples/kernel/replay.py` 读取随附汇总表。若有原综述的衍生表，可运行 `python examples/kernel/replay.py path/to/feedback-turns.csv` 按逐轮记录独立重算并核对。该表至少需要 level、model、task、arm、turn、correct、runtime、eager 字段。本仓库不包含衍生逐轮表、原始日志、候选代码或审稿记录。
