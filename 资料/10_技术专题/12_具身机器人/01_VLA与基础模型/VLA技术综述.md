
### 最新发展网址
[COSA 0.5 发布：人形 VLA V³-0](https://www.limxdynamics.com/cosa05v3/#zh)
[# UnifoLM-VLA-0](https://vnrobo.com/en/blog/research-unifolm-vla-g1?utm_source=chatgpt.com)
[# UnifoLM-VLA-0：Unitree 的 VLA 训练与部署开源实现 (UnifoLM-VLA-0: Unitree’s VLA Open-Source Stack)](https://github.com/sou350121/VLA-Handbook/blob/main/theory/vla-core/unifolm_vla_0_unitree_2026.md?utm_source=chatgpt.com)
[Github UnifoLM-WLA-1.0](https://github.com/unitreerobotics/unifolm-wla/blob/main/README_zh.md)



> **更新时间：2026 年 9 月**  
> **研究主题：VLA、具身智能、Robot Foundation Model、World Model、机器人学习**  
> **适用对象：机器人/控制/人工智能方向博士研究者**



目前可以将 VLA 大致分为以下几类：

| 技术路线                        | 代表模型            | 核心思想                                    | 重要程度  |
| --------------------------- | --------------- | --------------------------------------- | ----- |
| VLM + Discrete Action Token | RT-2、OpenVLA    | 将动作离散成 Token                            | ⭐⭐⭐⭐  |
| VLM + Flow Matching         | π0、π0.5、π0.7    | 使用 Flow Matching 生成连续动作                 | ⭐⭐⭐⭐⭐ |
| VLM + Diffusion / DiT       | GR00T N1.x      | VLM + Diffusion Transformer Action Head | ⭐⭐⭐⭐⭐ |
| VLA + World Model           | Cosmos Policy 等 | 预测未来状态，再决定动作                            | ⭐⭐⭐⭐⭐ |
| Unified Autoregressive VLA  | G0.5 等          | Reasoning + Action 统一建模                 | ⭐⭐⭐⭐⭐ |
| VLA + RL                    | 多种新型机器人基础模型     | 从模仿学习进一步自主优化                            | ⭐⭐⭐⭐⭐ |

| 模型                | 机构                    | 面向机器人           | 核心架构                             | Action生成方式                   | 参数规模  | 开源程度   | 主要优势                    | 主要不足             | 适合具身智能方向            |
| ----------------- | --------------------- | --------------- | -------------------------------- | ---------------------------- | ----- | ------ | ----------------------- | ---------------- | ------------------- |
| **GR00T N1**      | NVIDIA                | 人形机器人（Humanoid） | VLM + Diffusion Transformer      | 连续动作轨迹                       | ~2B   | 部分开源   | 面向通用人形机器人，生态强，Isaac仿真支持 | 训练和部署门槛高         | ⭐⭐⭐⭐⭐ 人形智能、全身控制     |
| **UnifoLM-VLA-0** | Unitree               | 人形机器人（G1等）      | VLM + Spatial reasoning + Policy | Action chunk生成               | 未完全公开 | 开源     | 针对真实 humanoid，空间理解增强    | 生态主要围绕Unitree    | ⭐⭐⭐⭐⭐ 人形机器人、真实部署    |
| **π0 / π0.5**     | Physical Intelligence | 多机器人            | VLM + Flow Matching              | Flow-based continuous action | ~3B   | 部分开放   | 当前最强泛化路线之一，长任务能力强       | 权重限制             | ⭐⭐⭐⭐⭐ 通用具身智能        |
| **OpenVLA**       | Stanford/TRI          | 机械臂、多机器人        | VLM(Llama)+Vision Encoder        | Action token                 | 7B    | ✅ 完全开源 | 开源生态最好，研究baseline最多     | token action限制精度 | ⭐⭐⭐⭐ VLA算法研究        |
| **OpenVLA-OFT**   | Stanford              | 机械臂             | OpenVLA改进                        | Continuous action chunk      | 7B    | ✅      | 推理速度大幅提升，适合真实机器人        | 仍偏机械臂            | ⭐⭐⭐⭐ 高效VLA          |
| **RDT-1B**        | 清华等                   | 机械臂/双臂          | Diffusion Transformer            | Diffusion trajectory         | 1.2B  | ✅      | 连续动作生成，控制性能强            | 语言推理能力弱于大VLM     | ⭐⭐⭐⭐ Robot learning |
| **Octo**          | Berkeley              | 多种机器人           | Transformer + Diffusion head     | Diffusion policy             | 93M   | ✅      | 小模型、高效率、易训练             | 复杂任务能力有限         | ⭐⭐⭐ 快速机器人学习         |
| **TinyVLA**       | 多团队                   | 小型机器人           | Compact VLA                      | Action prediction            | ~1B   | ✅      | 可部署到边缘设备                | 泛化能力弱            | ⭐⭐⭐⭐ 端侧具身智能         |
| **MiniVLA**       | 多团队                   | 小机器人            | Lightweight VLA                  | Action token/continuous      | <1B   | 部分     | 低成本部署                   | 能力受限             | ⭐⭐⭐ 边缘机器人           |
| **SpatialVLA**    | 学术团队                  | 操作机器人           | VLM + Spatial module             | Action generation            | -     | 部分     | 强化3D空间理解                | 生态较小             | ⭐⭐⭐⭐ 空间智能           |
| **CoT-VLA**       | 学术团队                  | 操作机器人           | VLM + Chain-of-Thought           | Reasoning + Action           | -     | 部分     | 增加任务推理能力                | 推理速度下降           | ⭐⭐⭐⭐ 任务规划           |

| 时间           | 模型            | 机构                                             | Backbone / 基础模型                         | Action建模                     | 开源                         | 主要贡献                                        |
| ------------ | ------------- | ---------------------------------------------- | --------------------------------------- | ---------------------------- | -------------------------- | ------------------------------------------- |
| **2022年12月** | RT-1          | Google Robotics                                | EfficientNet + Transformer              | Discrete action token        | 否                          | 首个大规模机器人 Transformer，通过 13 万+ 机器人轨迹学习通用操作策略 |
| 2023年3月      | PaLM-E        | Google Research                                | PaLM + ViT-22B                          | Multimodal LLM               | 否                          | 首次系统展示具身智能中「大语言模型作为机器人认知核心」的路线              |
| 2023年7月      | RT-2          | Google DeepMind                                | PaLI-X / PaLM-E                         | VLM token → action token     | 否                          | 首个真正意义上的 VLA 模型，将 VLM 知识迁移到机器人控制            |
| **2024年5月**  | Octo          | UC Berkeley / Stanford / CMU / Google DeepMind | Transformer + ViT                       | Diffusion policy head        | 是                          | 大规模开源通用机器人策略，支持多机器人 embodiment              |
| 2024年6月      | OpenVLA       | Stanford / UC Berkeley / Toyota Research       | Prismatic VLM (LLaMA-2 + DINOv2/SigLIP) | Discrete action token        | 是                          | 首个广泛使用的 7B 开源 VLA，基于 Open X-Embodiment 数据训练 |
| **2024年9月**  | TinyVLA       | **美的集团**                                       | 轻量 Prismatic VLM                        | Diffusion Action Head        | 是                          | 探索低成本、小参数 VLA，提高部署效率与数据效率                   |
| **2024年10月** | RDT-1B        | 清华大学等                                          | **SigLIP Vision Encoder + T5-XXL**      | Diffusion Transformer (DiT)  | 是                          | 首个 1B 级机器人扩散基础模型（1.2B），面向双臂机器人操作            |
| 2024年10月     | π0            | Physical Intelligence                          | PaliGemma + Action Expert               | Flow Matching                | **是**（2025年2月 openpi 开源权重） | 提出机器人基础模型路线，通过生成式策略学习连续动作                   |
| **2024年11月** | CogACT        | UC Berkeley / Stanford 等                       | **Prismatic VLM**（非 OpenVLA）            | Diffusion Action Transformer | 是                          | 将 VLA 认知能力与扩散动作策略结合                         |
| 2025年3月      | GR00T N1      | NVIDIA                                         | Eagle-2 VLM + Diffusion Transformer     | Diffusion-based action model | **是**（权重+代码开源，数据未开源）       | 面向人形机器人的通用基础模型                              |
| **2025年4月**  | π0.5          | Physical Intelligence                          | π0                                      | Hierarchical Flow Matching   | 是                          | 提升长时任务、多阶段任务执行能力（高层子任务 + 低层动作分层推理）          |
| 2026年1月      | UnifoLM-VLA-0 | Unitree（宇树）                                    | Qwen2.5-VL-7B                           | VLM + Action Head            | 是                          | 将强 VLM 能力迁移到人形机器人操作，强化空间理解和多任务泛化            |



|**ThinkAct类模型**|学术团队|通用机器人|VLM + Planning|Reasoning policy|-|部分|接近机器人Agent|实时性挑战|⭐⭐⭐⭐⭐ Embodied Agent|
---
---

# 1. VLA 技术概述

## 1.1 VLA 的基本定义

VLA（Vision-Language-Action）旨在建立：

$Vision + Language \rightarrow Action$

即根据视觉观测、自然语言指令以及机器人状态，生成机器人动作。

传统机器人系统通常采用：

```text
视觉感知
   ↓
状态估计
   ↓
任务规划
   ↓
轨迹规划
   ↓
运动控制
   ↓
机器人
```

VLA 则尝试将高层感知、语义理解、任务决策和动作生成统一到一个模型中：

```text
Camera
   +
Language
   +
Robot State
   ↓
VLA
   ↓
Action
   ↓
Robot
```

现代 VLA 已逐渐加入：

- Robot State
    
- Observation History
    
- Reasoning
    
- Action Chunking
    
- World Model
    
- Reinforcement Learning
    
- Cross-Embodiment Learning
    

因此可以将现代 VLA 抽象为：

$V + L + S + H \rightarrow R + P + A$

其中：

- $V$：Vision
    
- $L$：Language
    
- $S$：Robot State
    
- $H$：History
    
- $R$：Reasoning
    
- $P$：Planning
    
- $A$：Action
    

---

# 2. VLA 技术路线演化

VLA 的发展可以压缩为以下技术谱系：

```text
VLM
 │
 ├── Discrete Action Token
 │       │
 │       └── RT-2 / OpenVLA
 │
 ├── Continuous Action Generation
 │       │
 │       ├── Flow Matching
 │       │       └── π0 / π0.5 / π0.7
 │       │
 │       └── Diffusion / DiT
 │               └── GR00T N1.x
 │
 ├── Generalist VLA
 │       └── Multi-task / Cross-Embodiment
 │
 ├── Unified VLA
 │       └── Reasoning + Action
 │
 ├── VLA + RL
 │       └── Policy Improvement
 │
 └── VLA + World Model
         │
         └── Future Prediction + Planning
```

整体趋势可以概括为：

$Discrete\ Action$

$\downarrow$

$Continuous\ Action$

$\downarrow$

$Flow / Diffusion$

$\downarrow$

$Action\ Chunking$

$\downarrow$

$Generalist\ VLA$

$\downarrow$

$Reasoning + Action$

$\downarrow$

$World\ Model + VLA$

$\downarrow$

$Robot\ Foundation\ Model$

---

# 3. 主流 VLA 架构

## 3.1 VLM + Discrete Action Token

代表模型：

- RT-2
    
- OpenVLA
    

基本结构：

```text
Image
  +
Language
  ↓
Vision-Language Model
  ↓
Action Tokenizer
  ↓
Autoregressive Decoder
  ↓
Action Tokens
  ↓
Robot
```

机器人动作：

$a_t = [x,y,z,r,p,y,v_1,\ldots,v_n]$

通过 Tokenizer 转换为：

$a_t \rightarrow z_t$

模型预测：

$P(z_t|I,L,z_{<t})$

### 优点

- 结构简单；
    
- 容易利用成熟 LLM/VLM；
    
- 语言理解能力较强；
    
- OpenVLA 适合作为开源研究基线。
    

### 局限

机器人动作属于连续变量：

$a_t \in \mathbb{R}^{d}$

离散化可能造成：

- 动作精度损失；
    
- 连续性下降；
    
- 精细操作能力受限。
    

因此研究重点逐渐转向连续动作生成。

---

## 3.2 VLM + Flow Matching

代表：

- π0
    
- π0.5
    
- π0.7
    

基本结构：

```text
Camera ──────┐
             ↓
Language → VLM
             ↓
      Multimodal Features
             ↓
Robot State → Action Expert
             ↓
        Flow Matching
             ↓
        Action Chunk
             ↓
           Robot
```

动作表示：

$A_t = [a_t,a_{t+1},\ldots,a_{t+H}]$

与离散 Action Token 不同，该路线直接生成连续动作。

---

## 3.3 Action Chunking

传统策略：

```text
Observation
     ↓
   a(t)
     ↓
Observation
     ↓
   a(t+1)
```

Action Chunking：

```text
Observation
     ↓
     VLA
     ↓
[a(t),a(t+1),...,a(t+H)]
     ↓
   Robot
```

即一次预测未来一段动作：

$A_t = [a_t,a_{t+1},...,a_{t+H}]$

主要优势：

- 降低决策频率；
    
- 提高动作连续性；
    
- 改善长时序任务；
    
- 降低实时推理压力。
    

---

## 3.4 VLM + Diffusion / DiT

代表：

- NVIDIA GR00T N1.x
    

基本结构：

```text
Camera
   ↓
Vision Encoder
   ↓
Multimodal Backbone
   ↑
Language
   ↑
Robot State
   ↓
Multimodal Features
   ↓
Action Decoder
   ↓
DiT / Diffusion
   ↓
Action Chunk
   ↓
Robot
```

可以表示为：

$(I,L,S) \rightarrow F_{multi-modal} \rightarrow D_{action} \rightarrow A_{t:t+H}$

这一方向与：

- Isaac Sim
    
- Isaac Lab
    
- NVIDIA GPU
    
- Robot Learning
    
- Sim-to-Real
    

具有较强的生态关联。

---

# 4. 新一代 VLA 架构

## 4.1 Generalist VLA

现代 VLA 已不再局限于：

$Single\ Task + Single\ Robot$

而逐渐向：

$Multi-task + Multi-robot + Cross-Embodiment$

发展。

目标是让一个模型能够处理：

```text
不同任务
   +
不同机器人
   +
不同环境
   +
不同传感器
        ↓
Generalist VLA
```

核心问题：

$P(A|I,L,S,E)$

其中 $E$ 表示机器人 Embodiment。

---

## 4.2 Unified Autoregressive VLA

代表方向：

- G0.5 等新型 Unified VLA
    

传统架构：

```text
Vision + Language
        ↓
       VLM
        ↓
Representation
        ↓
Action Expert
        ↓
Action
```

Unified VLA：

```text
Vision
Language
History
   ↓
Single Transformer
   ├── Reasoning Tokens
   ├── Action Tokens
   └── Other Tokens
   ↓
Action
```

即：

$(I,L,H) \rightarrow (R,A)$

其中：

- $R$：Reasoning
    
- $A$：Action
    

其核心思想是：

> 将感知、推理和动作生成进一步统一。

---

# 5. VLA + World Model

## 5.1 为什么需要 World Model

传统 VLA：

```text
Observation
     ↓
VLA
     ↓
Action
```

模型主要回答：

> “现在应该做什么？”

World Model 则进一步回答：

> “如果执行这个动作，未来会发生什么？”

因此：

$p(o_{t+1:t+H}|o_t,a_{t:t+H})$

表示根据当前状态和动作预测未来状态。

---

## 5.2 World Model + VLA

```text
Current Observation
        ↓
    World Model
        ↓
 Future Prediction
        ↓
     Planning
        ↓
      Policy
        ↓
      Action
        ↓
      Robot
        ↓
 New Observation
        └──────────→ World Model
```

形成闭环：

$o_t \rightarrow World\ Model \rightarrow Planning \rightarrow a_t \rightarrow o_{t+1}$

因此未来 VLA 可能逐渐发展为：

$Vision + Language + World + Action$

即：

$VLWA$

---

# 6. VLA + Reinforcement Learning

目前 VLA 主要依赖：

```text
Human Demonstration
        ↓
Imitation Learning
        ↓
Behavior Cloning
        ↓
VLA
```

加入 RL 后：

```text
Human Demonstration
        ↓
Imitation Learning
        ↓
Pretrained VLA
        ↓
Reinforcement Learning
        ↓
Policy Improvement
        ↓
Robot
```

即：

$\pi_{\theta}^{BC} \rightarrow \pi_{\theta}^{RL}$

通过：

$R(s_t,a_t)$

优化：

$J(\theta)=E_{\pi_\theta}[\sum_t \gamma^tR_t]$

因此 VLA + RL 的核心目标是：

> 从“模仿人类”进一步发展为“自主优化策略”。

---

# 7. VLA 与传统机器人控制

VLA 并不意味着取代传统控制器。

更合理的系统架构是：

```text
                 VLA
                  ↓
           High-Level Task
                  ↓
            Task Planner
                  ↓
           Motion Planner
                  ↓
          Low-Level Controller
                  ↓
       ┌──────────┼──────────┐
       ↓          ↓          ↓
      MPC        WBC        PID
       └──────────┼──────────┘
                  ↓
                Robot
```

因此：

$VLA \neq Controller$

VLA 更适合：

> What to do

传统控制器更适合：

> How to do it safely and stably

这也是 VLA 与控制理论结合的重要切入点。

---

# 8. VLA 与无人机/多智能体系统

对于无人机，不建议直接采用：

```text
Camera → VLA → Motor
```

更合理的是：

```text
Camera
   +
Language
   +
IMU
   +
GPS
   +
Velocity
   +
Formation State
        ↓
Multimodal Model
        ↓
High-Level Policy
        ↓
Formation Planner
        ↓
Distributed Controller
        ↓
MPC / Geometric Control / PID
        ↓
Flight Controller
        ↓
UAV
```

其中：

$VLA$

负责：

> Task Understanding / High-Level Decision

而：

$Distributed\ Controller$

负责：

> Coordination / Stability / Tracking

因此可以形成：

$VLA + Multi-Agent\ Control$

例如：

```text
"让无人机编队飞向目标区域"
                ↓
              VLA
                ↓
          Task Planning
                ↓
       Multi-Agent Planner
                ↓
      Distributed Controller
                ↓
      Consensus / Containment
                ↓
             UAV Swarm
```

---

# 9. 主要 VLA 模型对比

| 模型 / 路线           | Action 表示      | 核心技术                       | 主要定位                          |     |
| ----------------- | -------------- | -------------------------- | ----------------------------- | --- |
| RT-2              | Discrete Token | VLM                        | 早期代表                          |     |
| OpenVLA           | Discrete Token | VLM + Tokenizer            | 开源研究基线                        |     |
| π0                | Continuous     | Flow Matching              | 通用机器人策略                       |     |
| π0.5              | Continuous     | Flow Matching              | Generalist VLA                |     |
| π0.7              | Continuous     | Flow-based Policy          | 更进一步的通用策略                     |     |
| GR00T N1.x        | Continuous     | VLM + DiT                  | NVIDIA Robot Foundation Model |     |
| SmolVLA           | Continuous     | Lightweight VLA            | 小型化、部署                        |     |
| G0.5              | Unified        | Autoregressive Transformer | Reasoning + Action            |     |
| VLA + RL          | Continuous     | RL                         | 策略自主优化                        |     |
| World Model + VLA | Continuous     | World Model + Policy       | 预测未来并规划                       |     |

---

# 10. 当前 VLA 的核心科学问题

## 10.1 Action Representation

核心问题：

$Discrete\ Token$

还是：

$Continuous\ Action$

当前重要方向：

> Continuous Action + Action Chunking

---

## 10.2 Long-Horizon Planning

机器人需要从：

> 下一步做什么？

发展到：

> 未来几十秒甚至几分钟应该做什么？

因此需要：

$Planning + Memory + World\ Model$

---

## 10.3 Cross-Embodiment

核心问题：

> 如何让一个模型控制不同结构、不同自由度和不同执行器的机器人？

例如：

```text
6-DoF Arm
7-DoF Arm
Dual Arm
Humanoid
Mobile Manipulator
UAV
```

需要建立统一的：

$State / Action / Embodiment\ Representation$

---

## 10.4 Sim-to-Real

仿真与现实满足：

$P_{sim}(s'|s,a) \neq P_{real}(s'|s,a)$

主要差异：

- Dynamics Gap
    
- Visual Gap
    
- Sensor Noise
    
- Actuator Error
    
- Contact Modeling Error
    

对应技术：

- Domain Randomization
    
- System Identification
    
- Simulation Data
    
- Real Demonstration
    
- RL Fine-tuning
    

---

# 11. Robot Foundation Model 的发展方向

未来完整机器人基础模型可以抽象为：

```text
                         Human Language
                               ↓
                     ┌──────────────────┐
Camera ─────────────►│ Multimodal Model │◄──── Robot State
                     └────────┬─────────┘
                              ↓
              ┌───────────────┼───────────────┐
              ↓               ↓               ↓
         Perception       Reasoning       World Model
              └───────────────┼───────────────┘
                              ↓
                           Planning
                              ↓
                         Robot Policy
                              ↓
                      Action Generation
                              ↓
                  Action Chunk / Trajectory
                              ↓
                    Low-Level Controller
                              ↓
                            Robot
                              ↓
                         Observation
                              └────────→ World Model
```

最终目标可以概括为：

$Perception + Language + Reasoning + World\ Model + Planning + Action + Control$

即：

$VLA \rightarrow Robot\ Foundation\ Model$

---

# 12. 面向博士研究者的技术决策

## 12.1 不建议的路线

如果博士阶段已经具有控制理论和多智能体研究基础，不建议直接进入：

```text
从头训练大型 VLM
        ↓
研究 Transformer Backbone
        ↓
与互联网大模型竞争
```

主要原因：

1. 算力需求高；
    
2. 数据规模巨大；
    
3. 工程成本高；
    
4. 与传统控制研究积累衔接弱；
    
5. 很难形成个人技术壁垒。
    

---

## 12.2 推荐路线一：VLA + Control

这是传统控制博士最自然的切入方式。

```text
VLA
 ↓
High-Level Policy
 ↓
Trajectory / Task
 ↓
Distributed Control
 ↓
Robot
```

可以研究：

- VLA-guided formation control；
    
- Language-conditioned multi-agent control；
    
- VLA + MPC；
    
- VLA + consensus control；
    
- VLA + containment control；
    
- VLA + safety control；
    
- VLA + constrained reinforcement learning。
    

这一方向最大的优势是：

> **保留原有控制理论积累，同时进入具身智能。**

---

## 12.3 推荐路线二：VLA + RL

适合希望进入机器人算法企业的博士。

重点学习：

```text
Imitation Learning
        ↓
VLA
        ↓
RL
        ↓
Policy Optimization
        ↓
Sim-to-Real
```

重点技术：

- PPO
    
- SAC
    
- Offline RL
    
- Imitation Learning
    
- Behavior Cloning
    
- Diffusion Policy
    
- Flow Matching
    
- Reward Design
    

---

## 12.4 推荐路线三：VLA + World Model

这是更偏前沿研究的路线。

基本框架：

```text
Observation
      ↓
World Model
      ↓
Future Prediction
      ↓
Planning
      ↓
VLA
      ↓
Action
```

适合博士论文和后续高校科研，但研究门槛明显高于普通 VLA Fine-tuning。

---

## 12.5 推荐路线四：VLA + Multi-Agent

对于具有多智能体系统研究基础的博士，这条路线具有较高的差异化潜力。

可以形成：

$Foundation\ Model + Multi-Agent\ System + Control$

例如：

```text
Language
   ↓
Task Decomposition
   ↓
Multi-Agent Planning
   ↓
Agent Allocation
   ↓
Distributed Control
   ↓
Formation / Consensus / Containment
   ↓
Robot Swarm
```

这一方向相比单纯做 VLA Fine-tuning，更容易形成自己的理论贡献。

---

# 13. 博士研究方向选择矩阵

|方向|理论深度|工程价值|算力需求|与控制结合|推荐度|
|---|--:|--:|--:|--:|--:|
|Transformer Backbone|⭐⭐⭐⭐⭐|⭐⭐⭐|⭐⭐⭐⭐⭐|⭐|★★|
|VLA Fine-tuning|⭐⭐⭐|⭐⭐⭐⭐⭐|⭐⭐⭐⭐|⭐⭐|★★★★|
|VLA + RL|⭐⭐⭐⭐|⭐⭐⭐⭐⭐|⭐⭐⭐⭐|⭐⭐⭐⭐|★★★★★|
|VLA + World Model|⭐⭐⭐⭐⭐|⭐⭐⭐⭐⭐|⭐⭐⭐⭐⭐|⭐⭐⭐|★★★★★|
|VLA + Control|⭐⭐⭐⭐⭐|⭐⭐⭐⭐⭐|⭐⭐⭐|⭐⭐⭐⭐⭐|★★★★★|
|VLA + Multi-Agent|⭐⭐⭐⭐⭐|⭐⭐⭐⭐⭐|⭐⭐⭐|⭐⭐⭐⭐⭐|★★★★★|
|VLA + Sim-to-Real|⭐⭐⭐⭐|⭐⭐⭐⭐⭐|⭐⭐⭐⭐|⭐⭐⭐⭐|★★★★★|

---

# 14. 博士阶段推荐技术栈

## 14.1 第一层：基础工程能力

```text
Linux
 ↓
Git
 ↓
Docker
 ↓
Python / C++
 ↓
CMake
 ↓
PyTorch
```

---

## 14.2 第二层：机器人仿真

```text
Isaac Sim
     ↓
Isaac Lab
     ↓
Physics Simulation
     ↓
RL / Imitation Learning
```

---

## 14.3 第三层：机器人学习

```text
Behavior Cloning
        ↓
Diffusion Policy
        ↓
Flow Matching
        ↓
VLA
        ↓
VLA Fine-tuning
```

---

## 14.4 第四层：前沿研究

```text
VLA
 ↓
VLA + RL
 ↓
World Model
 ↓
VLA + World Model
 ↓
Robot Foundation Model
```

---

# 15. 推荐学习与研究路线

对于具有控制、多智能体系统和 Isaac Lab 基础的博士，可以采用：

```text
阶段 1
Isaac Sim / Isaac Lab
        ↓
完成机器人仿真
```

```text
阶段 2
RL / Imitation Learning
        ↓
完成训练 → 评估 → 部署
```

```text
阶段 3
OpenVLA
        ↓
理解 VLA 基础架构
```

```text
阶段 4
π0 / GR00T
        ↓
理解 Flow Matching / DiT
```

```text
阶段 5
VLA Fine-tuning
        ↓
Robot Dataset
        ↓
Action Chunking
```

```text
阶段 6
VLA + RL
        ↓
Policy Improvement
```

```text
阶段 7
World Model
        ↓
Future Prediction
        ↓
Planning
```

```text
阶段 8
VLA + Multi-Agent Control
        ↓
形成个人研究方向
```

最终形成：

$Simulation \rightarrow Data \rightarrow Imitation \rightarrow VLA \rightarrow RL \rightarrow World\ Model \rightarrow Multi-Agent\ Control \rightarrow Real\ Robot$

---

# 16. 面向博士毕业与就业的最终决策建议

## 16.1 如果目标是机器人企业

优先级：

$Isaac\ Lab > RL > Imitation > VLA > Sim-to-Real > Deployment$

重点不是提出新的 Transformer，而是：

> **能够把一个机器人模型真正从仿真训练到真实机器人部署。**

---

## 16.2 如果目标是高校/科研院所

优先级：

$VLA + Control$

或：

$VLA + World\ Model$

或：

$VLA + Multi-Agent$

重点是建立：

> **VLA 的工程能力 + 自己已有的理论优势。**

---

## 16.3 如果目标是国央企机器人/无人系统

建议：

$Isaac\ Sim + Isaac\ Lab + C++ + Linux + Docker + RL + VLA + Control$

相比单纯掌握 VLA，具备：

```text
仿真
 ↓
算法
 ↓
控制
 ↓
系统
 ↓
部署
```

完整链条的价值更高。

---

# 17. 最值得形成的个人技术标签

对于控制/多智能体背景博士，不建议最终把自己的标签定义为：

> “会使用 OpenVLA。”

更好的定位是：

> **机器人基础模型 + 多智能体系统 + 控制**

进一步可以形成：

$Robot\ Foundation\ Model + Multi-Agent\ Control$

或者：

$VLA + World\ Model + Distributed\ Control$

甚至：

$VLA + Multi-Agent\ Reinforcement\ Learning + Control$

这种组合能够同时覆盖：

- 具身智能；
    
- 机器人学习；
    
- 多智能体系统；
    
- 强化学习；
    
- 控制理论；
    
- 无人机/机器人；
    
- Sim-to-Real。
    

---

# 18. 最终技术路线图

```text
                         Robot Foundation Model
                                  │
              ┌───────────────────┼───────────────────┐
              ↓                   ↓                   ↓
         Multimodal VLM       World Model          Robot Data
              │                   │                   │
              └───────────────────┼───────────────────┘
                                  ↓
                              Reasoning
                                  ↓
                               Planning
                                  ↓
                                VLA
                                  ↓
                         Action Generation
                                  ↓
                                 RL
                                  ↓
                         Multi-Agent Policy
                                  ↓
                       Distributed Controller
                                  ↓
                          MPC / WBC / PID
                                  ↓
                              Real Robot
                                  ↓
                             Sim-to-Real
                                  │
                                  └──────────→ Data
```

最终可以将博士阶段的研究路线浓缩为：

$Control \rightarrow Robot\ Learning \rightarrow VLA \rightarrow RL \rightarrow World\ Model \rightarrow Robot\ Foundation\ Model$

而对于具有多智能体控制背景的研究者，更推荐：

$\boxed{VLA + RL + World\ Model + Multi-Agent\ Control}$

这比单纯追逐某一个最新 VLA 模型具有更强的长期研究价值和个人技术壁垒。

## 相关入口

[具身机器人地图](../00_%E5%85%B7%E8%BA%AB%E6%9C%BA%E5%99%A8%E4%BA%BA%E5%9C%B0%E5%9B%BE.md) · [SO-101 项目首页](../../../20_%E9%A1%B9%E7%9B%AE/22_SO101%E6%93%8D%E4%BD%9C%E4%B8%8E%E5%90%8E%E8%AE%AD%E7%BB%83/00_%E9%A1%B9%E7%9B%AE%E9%A6%96%E9%A1%B5.md) · [VLA 论文与证据索引](../90_%E8%B5%84%E6%96%99%E4%B8%8E%E8%AF%81%E6%8D%AE%E7%B4%A2%E5%BC%95.md)。

## 报告与实习练习

[实习学习与工程手册](../%E5%85%B7%E8%BA%AB%E6%9C%BA%E5%99%A8%E4%BA%BA%E5%AE%9E%E4%B9%A0%E5%AD%A6%E4%B9%A0%E4%B8%8E%E5%B7%A5%E7%A8%8B%E6%89%8B%E5%86%8C.md) · [原专题对照与模型卡](../%E5%8F%82%E8%80%83%E8%B5%84%E6%96%99/%E5%85%B7%E8%BA%AB%E6%9C%BA%E5%99%A8%E4%BA%BA%E5%AE%9E%E4%B9%A0%E5%AD%A6%E4%B9%A0%E4%B8%8E%E5%B7%A5%E7%A8%8B%E6%89%8B%E5%86%8C/%E7%AB%A0%E8%8A%82%E5%85%A5%E5%8F%A3/VLA%20%E5%8F%8C%E7%AF%87%E5%AF%B9%E7%85%A7.html)