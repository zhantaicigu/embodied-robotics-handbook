# Gemini Robotics 2.5｜场景与灵巧操作扩展

Gemini Robotics 2.5

[官方发布](https://deepmind.google/blog/gemini-robotics-2-5-accelerates-real-world-physical-intelligence/)

## 研究问题

评估更广泛的精细操作与伙伴厂线工作流。

## 模型结构

官方案例由 ER 跟踪工作流，2.5 VLA 控制手臂与手。硬件例有 Apollo 2 / SharpaWave 与 Franka Duo。

## 输出与动作表示

将视觉和任务指令转成机器人运动；高层 ER 提供步骤与状态判断。

## 输入与控制接口

具备五指灵巧手与平行夹爪的不同设置。

## 训练目标与后训练

官方发布页提供任务和能力披露，具体训练目标与超参数未列明。

## 训练数据与适配

披露评估覆盖 200 多项任务。训练轨迹组成和下游样本预算以合作披露为限。

## 推理与执行

示例中处理、整理和放置汽车支架，由双层模型协作。

## 结果与评估协议

官方报道 Mercedes‑Benz 产线概念验证拣放汽车件成功率 96%。这是所述工位与流程结果。

## 计算、频率与延迟

发布页提供任务完成速度相对改善；具体控制频率、硬件利用率和端到端时延需独立测量。

## 证据范围

公开案例不提供足够统一协议可直接对标 RoboColosseum 或 GR00T 2 的多任务实验。

## 代码、权重与许可

2026‑11‑10 公告称向机器人合作伙伴逐步部署。

## 与相邻模型的关系

与 Gemini Robotics 2 作产品层代际阅读；GR00T 2 同期公开白皮书可逐章核验结构与数据。

## 对照实验设计

应用测试记录真实生产批次、换型、失败恢复、每周期时长和人工接管率。

## 原文定位

官方发布的 dexterity / reliability 段落与模型总览。

## 版本和来源

2026‑11‑10 官方发布材料，访问核查 12‑10

[来源 1](https://deepmind.google/blog/gemini-robotics-2-5-accelerates-real-world-physical-intelligence/) · [来源 2](https://deepmind.google/models/gemini-robotics/)