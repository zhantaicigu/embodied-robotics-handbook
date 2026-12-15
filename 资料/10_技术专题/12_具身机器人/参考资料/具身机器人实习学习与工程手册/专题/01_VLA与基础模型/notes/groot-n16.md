# GR00T N1.6 · 更大动作头与相对动作

GR00T N1.6

[官方发布](https://huggingface.co/nvidia/GR00T-N1.6-3B)

## 研究问题

利用更丰富的机器人数据和更强动作建模扩展双臂、半人形及全身操作能力。

## 模型结构

内部 NVIDIA Cosmos-2B VLM 变体，支持输入长宽比。取消 N1.5 的后置 4 层 VLM adapter，DiT 从 16 层加到 32 层。

## 输出与动作表示

给定观测与指令的连续动作块，多数本体为相对当前状态表示。

## 输入与控制接口

本体对应的相对动作空间与归一化。配置兼容性取决于训练坐标、状态分组、绝对/相对动作和执行器约定。恢复相对动作时按具体 embodiment processor 解码。

## 训练目标与后训练

延续流匹配动作生成。N1.6 预训练时解冻 VLM 顶部 4 层。官方对部分实机任务使用共训、数据增强、状态正则和 DAgger。RTC 处理前一块已承诺动作。

## 训练数据与适配

相对 N1.5 增加数千小时数据，涉及真实 YAM、AgiBot Genie1、G1 loco-manipulation 与仿真 Galaxea R1 Pro BEHAVIOR。预训练 300K 步、全局 batch 16,384。典型任务后训练 10K–30K 步、全局 batch ≤1K。

## 推理与执行

动作块经对应控制接口执行。官方 YAM、G1 某些异步设置同时使用训练或测试时 RTC 改善动作连续性。

## 结果与评估协议

NVIDIA 官方页报告对 N1.5 的模拟操作与实机 YAM、Genie1、G1 改进，并展示布局、任务与 rollout。页面给出的具体后训练设置按机器人读取。横向精确数字使用可查同协议公开评测。

## 计算、频率与延迟

32 层动作头与 VLM 共同占用推理预算。耗时依赖动作块、视角、runtime 与加速引擎。输入延迟和 RTC 不由参数量决定。

## 证据范围

官方说明相对动作在小数据时易累积误差，分布改变时预训练统计可能不合适。多任务语言遵循和 OOD 操作仍是挑战。

## 代码、权重与许可

发布 3B base 和多个任务 checkpoint、官方 N1.6/N1.6.1 release。绑定适合的微调数据、处理器和环境版本。

## 与相邻模型的关系

相对 N1.5 增动作头深度并调整 VLM 冻结方式。相对 N1.7，底座名称是内部 Cosmos-2B 变体；N1.7 明确公开 Cosmos-Reason2-2B。

## 对照实验设计

同一个任务、数据和设备扫绝对/相对动作、两种归一化统计与同步/RTC，记录闭环成功、速度和动作边界 jerk。

## 原文定位

NVIDIA GEAR N1.6 官方页 Model and Data Improvements、Experiments、Discussion。

## 版本和来源

2025-12-15 官方 N1.6 项目与 3B 模型卡。N1.6.1 软件发布与基础模型研究版本单独识别。

[来源 1](https://research.nvidia.com/labs/gear/gr00t-n1_6/) · [来源 2](https://huggingface.co/nvidia/GR00T-N1.6-3B) · [来源 3](https://github.com/NVIDIA/Isaac-GR00T/releases)