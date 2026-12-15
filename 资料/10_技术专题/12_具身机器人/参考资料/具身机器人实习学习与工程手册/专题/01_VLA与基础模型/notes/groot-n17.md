# GR00T N1.7 · Cosmos-Reason2 与连续动作级联

GR00T N1.7

[官方发布](https://huggingface.co/nvidia/GR00T-N1.7-3B)

## 研究问题

提高 VLA 的图文理解、任务/子任务控制及目标本体灵巧操作，同时提供端侧运行与适配接口。

## 模型结构

3B Action Cascade。Cosmos-Reason2-2B 为 Qwen3-VL 系图文底座。官方 base config.json 与 G1 Factory 卡均注明后级 DiT 32 层，当前代码变更说明还列出 16 层默认值，具体层数以所用 checkpoint 为准。

## 输出与动作表示

连续机器人动作块。公开 base action_horizon=40，max_action_dim=132 是内部填充能力。实际输出由 checkpoint 的本体配置决定。

## 输入与控制接口

图像、指令、本体状态、embodiment tag。训练使用相对 EEF 接通人类和机器人数据。G1 Factory 独立适配模型读头图像和双臂/双手/腰状态，输出 35 维，含高度及导航命令。DROID/LIBERO 的官方运行示例执行前缀 8。N1.7 另有 UNITREE_G1_SONIC 潜动作工作流。

## 训练目标与后训练

VLM 提供语义条件，连续动作头采用 flow matching。NVIDIA 的人类数据说明援引 EgoScale 的带动作标签人类视频学习。对目标本体使用专属后训练；精细的训练混采比例与各公开 checkpoint 对照以官方披露为限。

## 训练数据与适配

NVIDIA 发布文章援引 20,854 小时 EgoScale 第一视角人类视频研究与动作迁移。官方基础模型卡记录真实/仿真/人类混合。Bridge、Fractal、DROID 和 LIBERO 均有独立后训练权重。

## 推理与执行

策略服务器或端侧执行，产生条件动作块，按应用执行前缀后反馈。G1 Factory 调用低层执行器落实基座和关节组命令。

## 结果与评估协议

G1 Factory 卡 9 个仿真任务平均 69.4%，每任务评 100 episode，CPU physics、20 秒 episode。PushButton 42%，BoxLift 98%。白皮书表 34 用相同每任务 100 示教与 GR00T 2 对照。官方实际机器人验证本体列举 G1、YAM、Genie1。

## 计算、频率与延迟

单相机 4 去噪步，H100 Eager 85.8 ms、TensorRT 27.9 ms；AGX Thor 144.9 / 93.8 ms。模型卡时延包括数据处理、VLM、动作头。应用闭环还需考虑观测年龄、排队和控制。

## 证据范围

官方模型卡指向原始 N1 论文，不能从原论文推知 N1.7 全部训练细节。G1 Factory 的精确数值属于仿真适配配置。EgoScale 的数据缩放结论适用其对齐流程。

## 代码、权重与许可

4 月 17 日 EA 已公开代码与 N1.7 权重，12 月核查主仓已写 GA。权重采用 NVIDIA Open Model License，代码 Apache-2.0。运行某些配置需访问 gated Cosmos-Reason2-2B。基础和微调权重身份要分别保存。

## 与相邻模型的关系

与 LingBot-VLA 2.0 一样采用 VLM 加连续动作头，但 VLM、动作标注体系与本体数据覆盖不同。与 GR00T 2 的差别在于动作级联和训练时/推理时信息流，N1.7 输出动作，GR00T 2 联合生成视频与动作。

## 对照实验设计

优先以同预处理、相同动作定义及共同本体对照开放权重。比较 4-step、变化去噪步、RTC 和执行前缀，并记录 p50/p95 与成功率。

## 原文定位

NVIDIA Hugging Face 发布页 What is GR00T N1.7、Training on Human EgoCentric Video；base card System Requirements and Performance；config.json；G1 Factory 模型卡 Results。

## 版本和来源

2026-04-17 N1.7 Early Access，12 月 10 日核对官方主仓、基础与适配权重。One-Step Drifting 是独立第三方报告。

[来源 1](https://huggingface.co/blog/nvidia/gr00t-n1-7) · [来源 2](https://huggingface.co/nvidia/GR00T-N1.7-3B) · [来源 3](https://huggingface.co/nvidia/GR00T-N1.7-3B/blob/main/config.json) · [来源 4](https://github.com/NVIDIA/Isaac-GR00T) · [来源 5](https://arxiv.org/abs/2602.16710) · [来源 6](https://huggingface.co/nvidia/G1-Factory-GR00T-1.7)