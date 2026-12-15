# GR00T 2 / Turbo · 联合预测未来视频与动作

GR00T 2: Scaling Robot Foundation Models for Generalization, Dexterity, and Adaptation

[官方发布](https://research.nvidia.com/labs/gear/gr00t-2/) · [本地 PDF](https://research.nvidia.com/labs/gear/gr00t-2/)

## 研究问题

统一处理人类、手持采集器和机器人轨迹，在本体切换中迁移技能，并通过更小样本适配与 RL 提升精密执行。

## 模型结构

Cosmos-Predict2.5-2B 初始化的单 transformer。冻结 Wan 2.1 视频 VAE 与 Cosmos-Reason1 文本编码。Turbo 保留约 2B 骨干，换 Wan 2.2 VAE，空间压缩从单轴 8× 至 16×，相同图像视频 token 网格面积约四分之一。

## 输出与动作表示

同一去噪过程生成未来多相机视频 latent 与动作块。动作 token 可访问生成中的未来视频 token。视频预测成为策略计算的一部分。

## 输入与控制接口

输入最多四视角各 224×320 像素、约 0.8 秒历史，5 fps，再加指令和机器人状态。本体专属 MLP 处理状态和动作。G1 的 Turbo 配置输出 80 步 whole-body latent motion tokens，经 SONIC 转成关节空间目标。

## 训练目标与后训练

单路视频先训、联合多视角视频动作训练、提高机器人数据权重。有效动作标签才计算 action flow matching loss，独立视频 loss。后训练加入 CPS 探索、带历史返回基线的 GRPO 风格更新、自模仿成功轨迹或 residual RL。

## 训练数据与适配

实际采用 402,730 人类视频小时，来自 Human-1M，约 1,375 万段。另有 10,184 小时 UMI-10K 与约 23.5k 小时遥操。第一阶段扩大互动视觉覆盖，第二阶段用人手/机器人动作标注，第三阶段重加权机器人数据。

## 推理与执行

反复从真相机历史生成下一块，通常 1–2 次视频去噪与 2–4 次动作去噪。动作承诺后可用 noisy-prefix RTC 接续。Agentic 模式上游给子任务和图像点，G1 模式由低层 SONIC 承接全身 latent。

## 结果与评估协议

G1 Factory 仿真 9 项×100 episode，同 100 demos/task，84.7% 对 N1.7 69.4%。Dexter-50 0/1/5-shot 40/71/95%，预训练含其它本体或人类示范对应技能，50 项按 5-shot≥80% 可学性筛选。四项真机接触操作收集 RL 成功轨迹自模仿，图 5 从 SFT 66/58/76/40% 到 88/98/94/96%，每柱 50 试验。

## 计算、频率与延迟

表 27 Turbo、G1 三路历史、80 步，RTX 5090 38.40 ms、120W Jetson Thor 123.97 ms p50。优化包含 TensorRT、CUDA graph、FP8 及 2v4a→1v2a。标准版 Dexter 5090 优化 152.78 ms，含 3 路与 48 步、VAE 预取；不同边界。五示教 LoRA 单 RTX 5090 约 30 分钟/任务。

## 证据范围

截点榜单含不同后训练及测试协议。目标新任务在其他来源可见。跨本体成功与动作合同、视觉对齐及目标场景有关。白皮书未给通用无样本任意机器适配保证。

## 代码、权重与许可

白皮书和项目页已公开，计划 12 月提供代码。2026-12-10 复核项目、官方 GitHub releases 与 HF 的 NVIDIA 名下模型，未核得 GR00T 2 / Turbo 官方权重入口。N1.7 和 Cosmos 基座各自的公开权重对应独立版本。

## 与相邻模型的关系

从 N1.7 的 VLM→动作级联转向联合视频与动作。与 π0.7 相比，π0.7 的可选目标图作为控制条件，GR00T 2 将生成未来的 token 直接与动作联合去噪。DreamDojo 在单独实验中作为 RL 环境，功能区分于 GR00T 2 策略。

## 对照实验设计

可复现后固定同视频动作数据和目标本体示教，比较动作-only、未来 latent 辅助与联合未来生成，并测同成功率下预测和控制延迟。对 0/1/5-shot 用未按 5-shot 表现筛选的预注册任务集复测。

## 原文定位

135 页官方报告 §2、图 2/A.3、§3.3/图 5、§4.1–4.2/图 10、§4.5–4.6、附录 I 表 27、附录 J 表 34。

## 版本和来源

2026-11 官方 GR00T 2 白皮书，含 Turbo。GTC 的 GR00T N2 为早期预告，榜单数字以对应版本及测试日期为准。

[来源 1](https://research.nvidia.com/labs/gear/gr00t-2/) · [来源 2](https://research.nvidia.com/labs/gear/gr00t-2/assets/gr00t2_whitepaper.pdf) · [来源 3](https://blogs.nvidia.com/blog/robotics-simulation-advancements-corl/) · [来源 4](https://github.com/NVIDIA/Isaac-GR00T/releases) · [来源 5](https://huggingface.co/models?search=GR00T&author=nvidia)