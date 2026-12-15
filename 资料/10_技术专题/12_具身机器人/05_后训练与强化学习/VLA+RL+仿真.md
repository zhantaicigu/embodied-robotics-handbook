
# **1. 两个核心难点**

|难点|图片中的描述|技术含义|
|---|---|---|
|难点一：大|几十亿参数，更新一次就贵；在线 RL 要试成千上万局；在云上训、在机器人上跑，一轮实验来回很久|模型训练成本高、环境交互成本高、真实机器人实验周期长|
|难点二：只会模仿|没有现成的价值网络；Flow、扩散动作头算不出概率，去噪还是确定的；一次出一整块动作|模仿学习模型缺少直接用于策略优化的价值评价与标准策略概率接口|

### **2. 图片中列举的四种技术路线**

| 方法                 | 解决的问题               | 图片中的技术方案                  | 关键思想              |
| ------------------ | ------------------- | ------------------------- | ----------------- |
| nRL                | 大模型训练成本高            | 几百个环境一起跑，一次开 320 个环境      | 利用大规模并行仿真提高数据采集效率 |
| SimpleVLA-RL（GRPO） | 大规模在线 RL 成本高        | 一批 64 个起点，每个跑 8 局，共 512 局 | 利用批量起点和多次试验组织训练   |
| RL4VLA             | 全参数更新成本高            | 只训练 LoRA，外加一个小价值头         | 冻结主体模型，降低策略更新成本   |
| nRL                | 全模型更新成本高            | 冻结 VLM，只训练约 3 亿参数的动作专家    | 将训练集中在动作生成模块      |
| DSRL               | 需要探索，但不能破坏 VLA 原有能力 | VLA 当黑盒，只训练一个挑起点噪声的小策略    | 尽量保留预训练策略，仅学习探索行为 |

### **3. 三种关键技术问题**

|问题|图片中的方案|技术解释|
|---|---|---|
|没有价值网络|SimpleVLA-RL：干脆不要，同一个起点跑一组，组里比|使用组内相对奖励评价，不一定需要 Critic|
|没有价值网络|RL4VLA、nRL：现练一个小价值头，接在 VLA 特征上|使用额外的 Value Head 估计状态价值|
|算不出概率、没法试|SimpleVLA-RL：动作头改回 Token|把动作转成离散 Token，利用自回归策略的概率计算能力|
|算不出概率、没法试|nRL：去噪里加噪声，能算概率|对生成过程引入随机性，建立可用于策略优化的概率机制|
|算不出概率、没法试|DSRL：只挑起点的噪声|不直接改变 VLA 动作生成器，而是学习如何扰动初始条件|

### **4. 训练成本优化**

|方法|图片中的描述|技术意义|
|---|---|---|
|nRL|几百个环境一起跑，一次开 320 个环境|并行仿真|
|SimpleVLA-RL|64 个起点，每个跑 8 局，共 512 局|批量采样和组内比较|
|RL4VLA|只训 LoRA，增加小价值头|参数高效微调|
|nRL|冻结 VLM，只训练约 3 亿参数动作专家|减少反向传播计算|
|DSRL|VLA 当黑盒|减少对基础模型的干预|

说明：以上是对图片可辨识文字的整理。320 个环境、64 个起点、8 局、约 3 亿参数和显存数字均为图片中的案例参数，不应直接视为所有方法的通用配置。

## **二、深入理解：为什么 VLA 做强化学习比较困难？**

要理解图片中的技术路线，首先需要理解传统强化学习和 VLA 的差异。

### **1. 传统强化学习的基本结构**

传统强化学习通常有一个策略网络（Actor）和一个价值网络（Critic）。

**机器人状态** \(s_t\)

关节位置、速度、目标位置、环境状态

**Actor**

输出动作策略

\(\pi_\theta(a|s)\)

**Critic**

估计价值

\(V_\phi(s)\)

**机器人执行动作**

获得新状态和奖励

**更新 Actor 和 Critic**

让未来获得更高累计奖励

例如 SO-101 执行抓取任务：

- 抓取成功：奖励 +1。
    
- 抓取失败：奖励 0 或 -1。
    
- 物体掉落：额外惩罚。
    
- 动作时间过长：时间惩罚。
    
- 机械臂碰撞：安全惩罚。
    

策略网络逐渐学会哪些动作能够带来更高的累计奖励。

### **2. VLA 与传统 RL 的区别**

VLA 不仅输入机器人状态，还需要理解图像和语言。

\[ (o_t,l,s_t)\longrightarrow \pi_\theta(a_{t:t+H}) \]

其中：

- \(o_t\)：相机图像。
    
- \(l\)：语言任务指令。
    
- \(s_t\)：机器人本体状态。
    
- \(a_{t:t+H}\)：未来一段时间的动作序列。
    

这里的关键是：VLA 往往不是每次只输出一个动作，而是一次生成一个动作块（Action Chunk）。

这有两个好处：

- 减少推理频率。
    
- 让连续动作更加协调。
    

但也引入一个问题：传统 RL 需要知道策略生成某个动作的概率，才能计算策略梯度，而一些连续动作生成模型没有直接提供这样的概率接口。

这就是图片中第二个难点的核心。

## **三、四种方法的核心原理与区别**

这里需要先纠正一个图片识别细节：图片中的 `nRL` 实际上更可能是 **πRL（Pi-RL）**，即针对 Flow-based VLA 的在线强化学习方法。它和 SimpleVLA-RL 是两条不同的技术路线。

### **1. πRL：让 Flow Matching 动作头也能做强化学习**

适合 Flow-based VLA

论文：πRL: Online RL Fine-tuning for Flow-based Vision-Language-Action Models

论文：[arXiv:2510.25889](https://arxiv.org/abs/2510.25889?utm_source=chatgpt.com)。

这是图片中非常值得关注的一种方案。
![Pasted image 20261119150814](../../../%E5%9B%BE%E7%89%87/Pasted%20image%2020261119150814.png)
**它解决的问题：**

π0、π0.5 等 Flow-based VLA 使用迭代去噪生成动作。模型从噪声开始，逐渐生成连续动作：

\[ x_T\rightarrow x_{T-1}\rightarrow \cdots \rightarrow x_0 \]

最终得到一段动作序列。

问题在于，传统的确定性 Flow Matching 生成过程并不直接提供 PPO 所需要的动作概率。

πRL 提出了两种方案。

**Flow-Noise**

[VLA 的强化学习后训练框架π_RL详解 - 技术栈](https://images.openai.com/static-rsc-4/kK7bkgAraU4N7ZCsau720KUDoIS8ugOO637YNs7r9p_aGXvVmYzBvJeb5OBkSd3PFPK5SPR7vomvhHnGn4IFDMSQstK1LXXxHxZfMEOg2bfKwoQWLkNIJTRQukgRk0lRIs62ppgYLFiCfkm8x1YgoyHAUHbWchcDy-qAaI5_DWk?purpose=inline)

[jishuzhan.net](https://jishuzhan.net/article/1998975900726132737?utm_source=chatgpt.com)

- 将去噪过程建模为离散时间 MDP。
    
- 引入可学习的噪声网络。
    
- 通过随机转移计算对数概率。
    
- 可以进一步使用策略梯度优化动作专家。
    

**Flow-SDE**

- 将原本的确定性 ODE 生成过程转化为随机微分方程 SDE。
    
- 在动作生成过程中引入随机探索。
    
- 将去噪和机器人环境交互联系起来。
    
- 为在线 RL 提供可优化的随机策略。
    

**为什么重要？**

它没有要求放弃 Flow Matching，而是改造动作生成过程，使原本擅长连续动作生成的模型能够接受 RL 优化。

论文还展示了 320 个并行环境的训练实验，涉及 ManiSkill 中大量抓取任务。

alphaXiv+1

这也是图片中：

- 320 个环境同时运行。
    
- 冻结 VLM。
    
- 只训练约 3 亿参数的动作专家。
    

这些信息的技术背景。

### **2. SimpleVLA-RL：不需要 Critic 的组内相对奖励**

值得重点学习

论文：SimpleVLA-RL: Scaling VLA Training via Reinforcement Learning

论文：[arXiv:2509.09674](https://arxiv.org/abs/2509.09674?utm_source=chatgpt.com)。

它采用的思路与传统 Actor-Critic 不一样。

传统 PPO：

- Actor 产生动作。
    
- Critic 估计状态价值。
    
- 利用优势函数更新 Actor。
    

SimpleVLA-RL **采用 GRPO 思路**，可以不额外训练一个 Critic。

它的核心方法是：

**同一个任务初始条件下，让模型尝试多次，然后比较不同轨迹的结果。**





**组内相对评价**

成功轨迹获得较高优势，失败轨迹获得较低优势，进而更新模型策略。

图片中的 64 × 8 = 512 就是这种采样组织方式：

$64\text{ 个初始场景}\times8\text{ 条轨迹} =512\text{ 次 Rollout}$

注意：这不是说每次训练只需要 512 个动作，而是一次采样批次中生成 512 条完整任务轨迹。

另一个重要改进是把动作输出改为离散 Token。

这样就能够利用自回归模型的概率分布：

$\log \pi_\theta(a|s) = \sum_{i=1}^{N} \log \pi_\theta(a_i|s,a_{<i})$

因此可以使用 PPO/GRPO 一类方法优化策略。

该论文使用 OpenVLA-OFT 进行实验，并报告了 LIBERO、RoboTwin 等基准上的提升。



### **3. RL4VLA：增加一个小价值头**

Actor-Critic 路线![Pasted image 20261119150253](../../../%E5%9B%BE%E7%89%87/Pasted%20image%2020261119150253.png)

相关论文：What Can RL Bring to VLA Generalization? An Empirical Study，NeurIPS 2025

论文：[项目主页](https://rlvla.github.io/?utm_source=chatgpt.com)。

这一类方法的核心是保留原始 VLA 的大部分网络结构，只增加一个轻量级价值估计模块。

结构可以理解为：

**预训练 VLA Backbone**

视觉、语言与任务特征提取

**共享 Transformer 特征**

**Actor**

动作 Token 概率

**Value Head**

状态价值 V(s)

它的优点：

- 不需要从零训练 VLA。
    
- Backbone 可以共享。
    
- 价值头参数量较小。
    
- 可以结合 LoRA 降低训练开销。
    

值得注意的是，相关 NeurIPS 2025 研究发现，PPO 在其测试条件下比 GRPO、DPO 更适合改善 VLA 的语义和执行泛化能力。研究还通过共享 Actor-Critic Backbone 减少了显存开销。

proceedings.neurips.cc+2

### **4. DSRL：不修改基础模型，只优化噪声**

很有启发性

论文：Steering Your Diffusion Policy with Latent Space Reinforcement Learning

论文：[CoRL 2025 论文](https://proceedings.mlr.press/v305/wagenmaker25a.html?utm_source=chatgpt.com)。

这是四种方案中思路比较特别的一种。
![Pasted image 20261119151313](../../../%E5%9B%BE%E7%89%87/Pasted%20image%2020261119151313.png)
传统方法：

- 直接更新 VLA 参数。
    
- 或者增加一个价值网络。
    
- 或者改变动作生成策略。
    

DSRL 则把预训练扩散策略看成一个黑盒。

它不改变原始模型权重，而是研究：

**怎样改变生成动作时输入的初始噪声，让模型更容易生成成功的动作？**

[[Paper Introduction] Steering Your Diffusion Policy with Latent Space Reinforcement Learning - Speaker Deck](https://images.openai.com/static-rsc-4/prqXd4Qwt6AW1QNqe1i8iPj0buFGCU6oneH1Ela5-I4hdLWjltx0n6wlVmqVWpfzWA2GiIwHZd2MCLYuzm73EKZqyHeSxJcUkn3mpUUA6zX_NZmglZ6GV2UBdII1mQ3bMOilkFJnPrAhE0McaEfmLX7TmjCXi9xdIBTNXjmdGXo?purpose=inline)

[speakerdeck.com](https://speakerdeck.com/reichan1859/paper-introduction-steering-your-diffusion-policy-with-latent-space-reinforcement-learning?utm_source=chatgpt.com)

假设模型生成动作的过程为：

\[ a=f_\theta(s,z) \]

其中：

- \(s\)：机器人状态和视觉信息。
    
- \(z\)：初始噪声。
    
- \(f_\theta\)：冻结的预训练模型。
    
- \(a\)：生成的动作。
    

DSRL 不优化 \(\theta\)，而是学习噪声的选择策略：

\[ z\sim q_\phi(z|s) \]

最终通过环境奖励改善动作生成效果。

例如 SO-101 抓取一个杯子：

- 初始噪声 A：生成的动作偏左。
    
- 初始噪声 B：生成的动作偏右。
    
- 初始噪声 C：生成的动作更接近杯子。
    

强化学习逐渐学会选择更有利的噪声。

这类方法的优势是：

- 不需要重新训练大型模型。
    
- 可以保留原始模型的行为能力。
    
- 只需要黑盒访问预训练策略。
    
- 对扩散策略的在线适应比较有吸引力。
    

但需要注意，它不是完全不需要训练：需要训练噪声空间中的策略，而且基础动作生成器本身必须有足够好的能力。

Proceedings of Machine Learning Research

## **四、四种方法横向对比**

这是最值得保存的一张技术对照表。

|对比维度|πRL|SimpleVLA-RL|RL4VLA|DSRL|
|---|---|---|---|---|
|核心对象|Flow-based VLA|Token-based VLA|自回归 VLA|Diffusion Policy|
|基础模型|π0、π0.5|OpenVLA-OFT|OpenVLA|预训练扩散策略|
|是否更新主模型|可冻结 VLM、训练动作专家|更新策略参数|LoRA 等参数高效更新|不更新基础策略|
|价值网络|可结合 Actor-Critic|不需要 Critic|需要 Value Head|不需要传统 VLA Critic|
|探索方法|Flow-Noise、Flow-SDE|多轨迹采样|PPO 随机策略|初始噪声空间探索|
|动作概率|建模去噪转移概率|Token 概率|Token 概率|不要求直接访问基础策略概率|
|环境需求|大规模并行仿真|并行 Rollout|并行交互|可在真实机器人上探索|
|主要优势|适合连续动作生成模型|不需要 Critic，扩展性较好|有成熟的 PPO 优化框架|不破坏基础模型权重|
|主要限制|去噪过程和 RL 计算复杂|离散动作表达与采样成本|仍需策略概率和价值估计|依赖基础策略已有能力|

注意：这张表比较的是方法的典型实现，不代表每篇论文都只允许使用表中所列的训练配置。

## **五、从科研角度进一步扩展：VLA 强化学习还有哪些方向？**

图片主要讨论了四种方法，但我认为还可以增加三个值得研究的方向。

### **1. Offline RL：利用已有数据进行强化学习**

传统在线 RL 必须让机器人不断尝试。

但是你现在已经拥有公开数据集：

- 1,550 Episodes 的七组已核实数据。
    
- 其他已确认的数据集。
    
- 后续可以通过 SO-101 Leader 采集自己的示教数据。
    

那么能否先利用这些数据进行离线强化学习？

可以考虑：

- IQL（Implicit Q-Learning）。
    
- CQL（Conservative Q-Learning）。
    
- AWAC（Advantage Weighted Actor Critic）。
    

基本流程：

\[ D_{\text{demo}} \rightarrow Q(s,a) \rightarrow \pi(a|s) \rightarrow \text{Policy Improvement} \]

优点是不需要一开始就让真机大量试错。

但要注意，传统 Offline RL 方法并不能直接套到大型 VLA 上，需要设计合适的视觉特征、动作表示、价值函数和训练接口。

### **2. HIL-SERL：人机协作强化学习**

[机器人也能心灵手巧？揭秘人机协作的强化学习新范式——HIL-SERL_hil serl-CSDN博客](https://images.openai.com/static-rsc-4/fCi4WtL-CuK7apVV_8Wktou21_VfTF7fq-xBkgYDQ4geIWkfZkf0etJ7-PdAYRCMdQmawT-Lu5JPG7G9UIpGzlMJCMRwJo6Ew1hd84_1GsDFWmeLmbanG_QZq8gaCWMZuaV3VrvPR0D1y01CxNMPhNqc2qt785jq5Tnc-aj0B_Y?purpose=inline)

[blog.csdn.net](https://blog.csdn.net/jiaquan3011/article/details/148738324?utm_source=chatgpt.com)

这是我认为 SO-101 很值得尝试的一条路线。

HIL-SERL 的核心思想是：

- 机器人自主执行。
    
- 成功时获得奖励。
    
- 失败时由人类介入。
    
- 人类纠正机器人动作。
    
- 将成功轨迹和失败经验用于后续策略改善。
    

例如：

SO-101 自主抓取杯子失败。

人类可以：

1. 接管机械臂。
    
2. 修正接近角度。
    
3. 调整夹爪位置。
    
4. 完成抓取。
    
5. 把纠正后的轨迹加入训练。
    

这样就不需要完全依赖机器人自己探索。

相关项目：[HIL-SERL GitHub](https://github.com/rail-berkeley/hil-serl?utm_source=chatgpt.com)。

### **3. 奖励模型与任务分解**

VLA 的另一个问题是复杂任务的奖励设计。

例如：

语言指令：

> 把桌面上的红色积木拿起来，放到蓝色积木上面。

如果只用最终成功或失败作为奖励，模型可能需要大量尝试。

可以设计分阶段奖励：

|阶段|奖励|
|---|---|
|找到红色积木|感知奖励|
|接近积木|距离奖励|
|夹爪对准|姿态奖励|
|成功抓取|抓取奖励|
|移动到蓝色积木上方|位置奖励|
|成功放置|任务完成奖励|

可以进一步构建：

\[ R = w_1R_{\text{perception}}+ w_2R_{\text{approach}}+ w_3R_{\text{grasp}}+ w_4R_{\text{placement}} \]

不过奖励权重必须经过实验验证，不能简单认为奖励项越多越好。

## **六、结合你的 LingBot-VLA 2.0 + SO-101，应该怎么做？**

这里是我认为最重要的部分。

你现在已经完成了 LingBot-VLA 2.0 的部署，准备了公开数据集，并正在进行 20,000 轮正式后训练。

**我不建议你现在中断正式后训练，直接转入 RL。**

因为当前首先需要建立一个可靠的后训练模型基线。

### **第一阶段：完成当前 20,000 轮后训练**

当前优先级最高

需要获得：

- Base Model。
    
- 20,000 轮后训练模型。
    
- 不同阶段 Checkpoint。
    
- Loss 曲线。
    
- 动作预测结果。
    
- 测试任务成功率。
    

这一步解决的是：公开数据能否让 LingBot-VLA 更好地掌握 SO-101 的动作分布。

### **第二阶段：建立 SO-101 仿真强化学习环境**

[15分で作るSO-ARMシミュレーション環境（MuJoCo)　 - ABEJA Tech Blog](https://images.openai.com/static-rsc-4/qF7x_ImqTuI5yHL1MPQq36PyCi8bD3Ni9IzPimNFrjtn7tF40oHOKFdMrAyqrHSUJNwwtHLCij9wZmf_hQqIhDMgJgeQB8yb3KMPYSlV-RFtCoOvmzAzorJcz4CstvWelCo_-Uf9TI6Z63KA6AzDXUzr-vEtZfX5R9fUhuI3iao?purpose=inline)

[tech-blog.abeja.asia](https://tech-blog.abeja.asia/entry/mujoco-soarm-202506?utm_source=chatgpt.com)

建议使用 MuJoCo，建立以下环境：

|环境|任务|
|---|---|
|ENV-01|抓取方块|
|ENV-02|抓取杯子|
|ENV-03|移动物体|
|ENV-04|将物体放入容器|
|ENV-05|多物体区分与抓取|

然后实现：

- 环境自动复位。
    
- 相机图像渲染。
    
- 机械臂状态同步。
    
- 任务成功判断。
    
- 奖励函数。
    
- 失败原因记录。
    

这里最重要的是让每次 Rollout 可以自动执行、自动判定、自动记录。

### **第三阶段：选择 RL 方法**

我建议按照以下优先顺序研究：

**第一优先：DSRL 思路**

建议先研究

不修改原始模型权重，先研究动作生成噪声空间的探索。

原因：能够尽量保留当前 20,000 轮模型的能力，适合先建立低风险 RL 实验。

**第二优先：πRL / Flow-SDE**

如果确认当前 LingBot-VLA 2.0 的动作专家和采样过程可以适配对应的随机化概率建模，可以进一步尝试。

这是与你的 Flow Matching 动作生成路线更接近的方向。

**第三优先：Actor-Critic / PPO**

增加价值网络，使用环境反馈优化策略。

适合在已有可靠仿真环境和奖励函数之后进行。

**第四优先：HIL-SERL**

在仿真和真机基础能力稳定后，引入人类接管和纠正。

这里有一个重要限制：DSRL 不能因为不改模型权重就直接认定能够用于 LingBot。需要先验证其动作生成器是否具有可探索的噪声输入，以及动作块噪声是否能够有效影响最终动作。

SimpleVLA-RL 的 Token 化方案也不能直接套用到 LingBot 的连续 Flow Matching 动作头上。它更适合作为另一种架构路线进行研究。

### **第四阶段：从仿真迁移到真机**

建议逐步推进：

1. 仿真完成 100 次测试。
    
2. 测试成功率达到预设标准。
    
3. 检查动作速度、位置边界和异常停止。
    
4. 真机先进行小范围低速测试。
    
5. 再进行连续自主抓取。
    
6. 最后尝试真机在线 RL。
    

真机 RL 必须有独立的安全监控、人工急停、工作空间限制和失败恢复机制。不能直接将仿真中的探索噪声无约束地施加到真实机械臂。



## **九、推荐重点阅读的论文与代码**

|研究方向|论文 / 项目|推荐程度|
|---|---|---|
|Flow VLA 强化学习|[πRL](https://arxiv.org/abs/2510.25889?utm_source=chatgpt.com)|很高|
|Token VLA 强化学习|[SimpleVLA-RL](https://arxiv.org/abs/2509.09674?utm_source=chatgpt.com)|很高|
|PPO 与 VLA 泛化|[RL4VLA 相关研究](https://rlvla.github.io/?utm_source=chatgpt.com)|很高|
|扩散策略噪声探索|[DSRL](https://proceedings.mlr.press/v305/wagenmaker25a.html?utm_source=chatgpt.com)|很高|
|人机协作 RL|[HIL-SERL](https://github.com/rail-berkeley/hil-serl?utm_source=chatgpt.com)|高|
|Flow Matching RL 工程|[ReinFlow](https://github.com/ReinFlow/ReinFlow?utm_source=chatgpt.com)|高|

**我的最终判断：**

你现在的研究可以分为三个层次：

- 第一层：通过公开数据和后训练，让 VLA 学会 SO-101 的操作。
    
- 第二层：通过强化学习，让模型利用环境反馈改善动作，而不只是模仿数据。
    
- 第三层：将这些方法进一步迁移到 G1，解决双臂、灵巧手、全身协调和多接触任务。
    

我尤其建议你把一个问题作为后续研究重点：

**如何在不破坏 VLA 预训练知识的前提下，通过少量机器人交互，让模型自主改善操作能力？**

这正好连接了 DSRL、πRL、HIL-SERL 和你目前的 LingBot-VLA 后训练工作。

而且这比单纯追求更低的训练 Loss 更有研究价值。
