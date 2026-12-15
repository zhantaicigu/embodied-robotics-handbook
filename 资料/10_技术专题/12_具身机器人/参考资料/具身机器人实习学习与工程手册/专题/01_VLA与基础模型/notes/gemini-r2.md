# Gemini Robotics 2｜全身 VLA 与 ER 2

Gemini Robotics 2

[官方发布](https://deepmind.google/blog/gemini-robotics-2-brings-whole-body-intelligence-to-robots/)

## 研究问题

让双臂和人形机器人把更长的语言任务转成全身协同动作。

## 模型结构

官方区分执行 VLA、具备视频理解与任务编排的 ER 2、On‑Device 2。实际能力应看对应入口和模型卡。

## 输出与动作表示

执行模型输出运动指令。ER 负责高层空间理解、任务安排与工具交互。

## 输入与控制接口

披露 Apollo 2 的全身动作与 Franka Duo 平行夹爪等平台。

## 训练目标与后训练

官方公开产品与模型卡描述。此卡以可公开核对的能力与评估为中心。

## 训练数据与适配

项目介绍展示多种机器人。完整数据配比和预训练超参数未在发布页列出。

## 推理与执行

根据任务使用 ER 规划低频工作流，VLA 闭环执行操作。On‑Device 2 有独立适配边界。

## 结果与评估协议

7 月官方页 Franka Duo 图给出 general pick and place 74.2%、diverse tool kitting 78.9%、precise insertion 89.6%。保持原定义。

## 计算、频率与延迟

发布材料以真机能力为主；设备端版本延迟不能替代完整 Gemini Robotics 2 VLA 时延。

## 证据范围

产品证据适于了解功能范围，跨平台统一成功率需完整任务定义、试验数和执行协议。

## 代码、权重与许可

ER 2 可经 AI Studio 等官方入口访问，VLA/On‑Device 版本依伙伴计划。

## 与相邻模型的关系

与 π0.7 一样可将高层任务条件纳入机器人执行，可从动作接口与决策频率比较具体系统。

## 对照实验设计

按高层选择错误、物体接触失败与恢复失败拆分工作流实验。

## 原文定位

官方 7 月公告含全身示例与 Franka Duo 图，模型卡索引。

## 版本和来源

2026‑07‑30 官方产品及模型卡证据

[来源 1](https://deepmind.google/blog/gemini-robotics-2-brings-whole-body-intelligence-to-robots/) · [来源 2](https://deepmind.google/models/model-cards/)