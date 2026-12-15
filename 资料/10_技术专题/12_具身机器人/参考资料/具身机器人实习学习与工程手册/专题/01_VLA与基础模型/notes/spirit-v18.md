# Spirit v1.8（千寻智能）

Spirit v1.8

[官方发布](https://www.spirit-ai.com/en/research/spirit-v1-8)

## 研究问题

如何改进数据覆盖与混合策略，让同等数据量带来更低动作预测损失和更好的新任务适配？

## 模型结构

模型卡给 Qwen3-VL-4B-Instruct 与 MoT action expert，公开 SpiritExecutor 推理。更细的预训练设置以技术网页和实现可核对的项目为限。

## 输出与动作表示

由视觉语言与机器人状态条件生成连续动作块。技术网页另报告离线预测误差随数据小时变化。

## 输入与控制接口

Moz1 base 与 DROID 适配 Franka 有独立 processor。对接桌面臂前应按该 checkpoint 的状态/动作坐标、夹爪与 normalization 读取。官方仓提供 Franka 示例。

## 训练目标与后训练

Qwen3‑VL-4B 骨干与 MoT flow-matching 动作专家。混合多模态理解、具身推理、uDAS 和机器人操作数据，按覆盖、冗余、互补程度初始化配比并据小训练反馈调整。

## 训练数据与适配

uDAS 采集的 UMI 类轨迹、Moz1 遥操作和其他本体。报告基于标签与轨迹衡量组合覆盖。Moz1 对照中它是预训练重要组成，开源 Franka 数据占其预训练不到 1%。

## 推理与执行

在目标本体上执行连续动作块；公开 Franka 权重是 DROID fine-tune，Moz1 是面向 Moz1 的 base。真实家庭任务展示与系统测试使用不同适配记录。

## 结果与评估协议

官方 Moz1 “zero-shot” 三模型先用等量目标本体遥操作数据适配，66 留出场景、194 指令各 5 次。Spirit/XR‑1/π0.5 成功率 40.4/16.0/12.0%。另集 31 场景、94 案例，以每类 20 演示微调后为 62.2/39.2/27.5%。v1.8 500h 离线动作误差低于 v1.5 的 5000h；拟合的指数绝对值约增 25%。

## 计算、频率与延迟

作者按相近模型规模画数据小时–误差曲线。本文引用该曲线作训练效率证据，推理延迟与完整重建成本需依目标配置另测。

## 证据范围

同团队采用自有本体、不同模型最优训练配置；性能受在 Moz1 上的本体覆盖和适配影响。未见任务结果与 few-shot 组任务集不同，不能把组间差值视作多 20 条数据的单因子效应。

## 代码、权重与许可

12-07 公开 MIT 代码与 Moz1、Franka 权重，两个模型卡标 Apache-2.0。可读模型实现和 Franka 示例，也提供微调代码。

## 与相邻模型的关系

与 XR-1 扩大 UMI 总量、LingBot-VLA 2.0 几何/动态监督相比，Spirit 的可检验贡献偏数据混配与分布覆盖。Franka checkpoint 与 MolmoAct2-DROID、π0.5-DROID 更适合限定条件对比。

## 对照实验设计

在同模型大小、相同演示小时下，对比逐任务均匀采样、按原数据频率和按覆盖反馈选配比。用独立实验者和目标本体、多随机种子追查失效动作与留出组合。

## 原文定位

官方技术文章 §1 缩放、§2.2 未见/少样本、§2.3 Franka、§3 数据策略；代码仓 License 与两张模型卡。

## 版本和来源

团队技术网页 2026-12-02、代码与权重发布 2026-12-07，公开情况核查至 2026-12-10。

[来源 1](https://www.spirit-ai.com/en/research/spirit-v1-8) · [来源 2](https://github.com/Spirit-AI-Tech/spirit-v1.8) · [来源 3](https://huggingface.co/Spirit-AI-robotics/Spirit-v1.8-Moz1) · [来源 4](https://huggingface.co/Spirit-AI-robotics/Spirit-v1.8-Franka)