# GR00T N1.5 · 图文接地与未来表征辅助

GR00T N1.5

[官方发布](https://huggingface.co/nvidia/GR00T-N1.5-3B)

## 研究问题

在保留 N1 的动作生成框架下，提高语言遵循和少样本适配，并使无动作视频也能对策略学习提供训练信号。

## 模型结构

起自 Eagle 2.5，改善语言接地。简化视觉编码器连接层，对视觉/文本 embedding 增加 layer norm。动作 DiT 以跨注意力读取 VLM 特征。

## 输出与动作表示

部署预测连续控制。训练中的 FLARE 对齐未来视觉嵌入，把未来预测作用施加到表征学习。

## 输入与控制接口

本体状态、图文与加噪动作块进入 DiT，连续输出由本体处理器与执行器反归一化和映射。

## 训练目标与后训练

动作流匹配加 FLARE。官方写明预训练和后训练的 FLARE 系数均为 0.2。VLM 在两个阶段冻结。

## 训练数据与适配

内部 GR-1、Open-X、DexMG 仿真 GR-1、DreamGen 神经轨迹与 AgiBot-Beta。官方项目记录 250K steps，global batch 16,384，约 1,000 张 H100。

## 推理与执行

按当前图像与文本条件采样动作块。FLARE 提供训练目标；部署仍为条件动作生成。

## 结果与评估协议

从零训练架构对照 Language Table 52.8→93.2%、Sim GR-1 Language 36.4→54.4%。少数据后训练 RoboCasa 30 示教/任务 17.4→47.5%。真实 GR-1 双水果随机左右目标任务的 overall 43.3→83.0%，language-following 46.6→93.3%。

## 计算、频率与延迟

官方项目主要披露预训练规模。与 N1.7 独立 TensorRT 时延表对比前，须固定视角、硬件、去噪步与测量边界。

## 证据范围

发布记录比较的是若干架构和数据更新后的系统。真实语言跟随对照的物体、机器、任务范围明确。多种增益来源需要额外消融。

## 代码、权重与许可

官方仓库 N1.5 release 与 GR00T-N1.5-3B 模型卡。对照报告为网页技术记录。

## 与相邻模型的关系

N1.5 的未来表示监督和 GR00T 2 的联合视频与动作生成位置不同。N1.5 与后者之间还经过 N1.6 的动作头扩展和 N1.7 的 VLM 升级。

## 对照实验设计

固定 VLM 和数据，将 FLARE 权重设为 0 与原配方比较，再重复上下文对象反事实测试，区分任务词理解和动作执行。

## 原文定位

NVIDIA GEAR N1.5 官方页 Model and Data Updates、Joint Policy Learning and World Modeling Objective、Experimental Results。

## 版本和来源

2025-06-11 官方 N1.5 网页记录及 3B 模型卡。

[来源 1](https://research.nvidia.com/labs/gear/gr00t-n1_5/) · [来源 2](https://huggingface.co/nvidia/GR00T-N1.5-3B)