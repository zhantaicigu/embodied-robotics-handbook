# **VLA 强化学习：真机成本、经验复用与人机协作**


### **1. 两个核心难点**

|难点|图片原文|技术问题|
|---|---|---|
|难点一：真机贵|一小时只有一小时，不能从同一个起点重来，没有仿真替你判成败|真机交互不可无限并行，实验结果难以复现，失败成本高|
|难点二：模型大|几十亿参数，在线改太慢；Flow 头算不出动作的概率；一改容易把本事改坏|大模型在线更新成本高，连续动作生成不方便直接进行策略梯度优化，容易出现灾难性遗忘|

### **2. 针对真机成本的解决方案**

|技术路线|图片中的描述|核心思想|主要解决的问题|
|---|---|---|---|
|GR-RL|在线边跑边练，数据进池子反复抽|在线采集机器人经验，放入经验池，重复用于训练|减少一次采集只能使用一次的问题|
|RECAP|采一批，离线练完，再采下一批|分批采集数据，离线训练后再开展下一批实验|降低持续在线训练的设备占用|
|HIL-SERL|人随时接管，纠正的数据也拿来练|人类介入机器人执行，纠正失败动作|减少无效试错|
|RECAP|专家的纠正进训练数据|将专家干预和修正后的轨迹作为训练样本|利用专家经验提高策略质量|
|RL Token|人按按钮判成败|人类直接提供成功或失败反馈|降低奖励函数设计难度|
|RECAP + GR-RL|学一个价值，估离成功还有多远|学习价值函数，评估当前策略与成功目标之间的距离|为策略优化提供更丰富的反馈|

### **3. 针对模型过大的解决方案**

|技术路线|图片中的描述|核心思想|优点|
|---|---|---|---|
|RECAP|把“好/坏”写成一句话喂给 VLA，整个模型照监督学习练|将机器人反馈转换成语言化监督信号|不需要直接计算动作概率|
|RECAP|不用在线改，不用算概率，跟平时微调一样稳|使用离线监督学习方式更新模型|避免在线策略梯度的复杂性|
|GR-RL|大模型不动，训一个小网络挑起点噪声|冻结大模型，学习如何选择或调整探索噪声|降低大模型更新成本|
|DSRL|第二期讲过这个思路|在冻结的扩散策略上学习潜空间探索|保留基础策略能力|
|RL Token|大模型不动，小网络在它给的动作旁边改一点|冻结大模型，由轻量级模块修正动作|减少对原始策略的干扰|

以上保留图片中的术语和原始表达。这里的 GR-RL、RL Token 是图片中的简称，具体论文实现需要结合出处确认，不能仅凭缩写认定为某一种固定算法。

## **二、这张图片背后的技术逻辑**

可以将其归纳为四个研究方向：

**方向一：经验复用**

机器人每次执行产生的数据，不再只用于一次训练，而是进入数据池，后续反复使用。

**方向二：人机协作**

人类可以接管机器人、纠正错误、提供成功与失败反馈。

**方向三：奖励与价值学习**

不只判断最终成功或失败，还学习当前动作距离成功还有多远。

**方向四：冻结大模型**

尽量不更新大型 VLA 主干，通过小网络、噪声策略或动作修正模块实现强化学习。

这四个方向可以组合使用，并不是互相排斥的算法。

## **三、四种核心方法深入解释**

### **1. GR-RL：通过经验池和潜空间噪声优化**

大模型冻结 + 小网络优化

这里的 GR-RL 指的是字节跳动 Seed 团队的 **GR-RL: Going Dexterous and Precise for Long-Horizon Robotic Manipulation**。
 
论文：[GR-RL](https://arxiv.org/abs/2512.01801?utm_source=chatgpt.com)。

它的目标是让一个通用 VLA 模型成为擅长精细操作的专业模型。

它采用三个阶段：

**第一阶段：离线经验筛选**

- 收集人类示范轨迹。
    
- 使用稀疏奖励训练 Q 函数。
    
- 判断哪些动作真正推动任务进展。
    
- 筛选有效动作片段。
    

**第二阶段：数据增强**

- 利用机器人形态对称性进行增强。
    
- 扩大训练数据的覆盖范围。
    
- 提高操作泛化能力。
    

**第三阶段：在线 Steering RL**

- 冻结大型 VLA 主体。
    
- 训练轻量级潜空间噪声预测器。
    
- 调整 Flow Matching 的输入噪声。
    
- 引导动作生成过程走向高价值区域。
    

这里的核心公式：

\[ a=f_{\theta}(s,z) \]

其中：

- \(s\)：当前视觉和机器人状态。
    
- \(z\)：动作生成的初始噪声。
    
- \(f_\theta\)：冻结的 Flow 模型。
    
- \(a\)：输出动作。
    

GR-RL 学习一个新的噪声预测器：

\[ z'=z+\Delta z_{\phi}(s,z) \]

然后：

\[ a=f_{\theta}(s,z') \]

也就是说，**不直接修改大模型，而是调整它生成动作时的潜空间输入。**

图片中提到的经验池反复抽取也很重要。GR-RL 使用双经验池：

- Off-policy Buffer：保存历史模型产生的交互数据。
    
- On-policy Buffer：保存近期模型产生的数据。
    

两类数据按 1:1 比例采样，兼顾经验复用和策略分布的新鲜度。

ByteDance Seed Team+1

### **2. RECAP：从经验和人类纠正中持续学习**

非常值得研究

论文：[π*0.6: A VLA That Learns From Experience](https://arxiv.org/abs/2511.14759?utm_source=chatgpt.com)。

RECAP 的全称：
![Pasted image 20261119204717](../../../%E5%9B%BE%E7%89%87/Pasted%20image%2020261119204717.png)
_RL with Experience and Corrections via Advantage-conditioned Policies_

即：利用经验与纠正，通过优势条件化策略进行强化学习。

它与传统模仿学习有一个重要区别。

传统模仿学习：

人类做什么，模型就学习什么。

RECAP：

- 人类示范。
    
- 机器人自主执行。
    
- 机器人失败。
    
- 人类接管纠正。
    
- 价值函数评价轨迹。
    
- 将不同类型的数据统一用于策略优化。
    

[真机RL！最强VLA模型π*0.6来了，机器人在办公室开起咖啡厅](https://images.openai.com/static-rsc-4/9TRGE-kamd5ChhKjt49zI7hfkdyOug8nChsTk4WwxaVNPZRwzcmC-BhKAYWyo0gcbcWtys1uZHcQXx87MWcA_fe6T3pu1vZ06i7heQKJ4n9EgHMwzIf8MDeQfIETx2PceZEWXZDuEYKZ6xmSzVYS8i3xQqVNaYh_yBBETPGQQdM?purpose=inline)

[aitntnews.com](https://www.aitntnews.com/newDetail.html?newId=19920&utm_source=chatgpt.com)

RECAP 的训练过程可以理解为：

**第一步：收集三种数据**

|数据类型|来源|作用|
|---|---|---|
|Demonstrations|人类示教|学会基本任务|
|Autonomous Rollouts|机器人自主执行|学习实际部署中的成功和失败|
|Expert Corrections|专家接管|学会修正错误和恢复动作|

**第二步：训练价值函数**

价值函数估计当前状态距离任务完成还有多少步。

例如：

- 状态 A：预计还需 20 步。
    
- 状态 B：预计还需 10 步。
    
- 状态 C：已经完成。
    

这样模型不仅知道最后有没有成功，还能够评价中间动作是否让任务取得进展。

**第三步：计算 Advantage**

\[ A(s_t)=V(s_t)-T_{\text{remaining}} \]

这里用简化形式表示，实际实现还涉及时间剩余量的定义、价值预测和任务阈值。

- Advantage 为正：当前进展优于预期。
    
- Advantage 为负：当前进展不如预期。
    

**第四步：优势条件化训练**

将好坏信息转换为模型能够理解的条件输入，例如：

- Advantage: Positive
    
- Advantage: Negative
    

训练时让模型学习不同质量的动作；推理时要求模型生成高优势行为。

这是一种很巧妙的地方：**它不必把所有优化都变成传统的在线策略梯度，而是把 RL 的评价结果转化为 VLA 可以学习的监督信号。**

RECAP 的实际价值是将示范、失败经验和专家纠正统一起来，而不是简单丢弃失败轨迹。论文报告了机器人在家庭洗衣、装箱、制作咖啡等任务上的持续学习成果。

arXiv+1

### **3. HIL-SERL：人类在旁边实时纠正**

SO-101 最容易借鉴的路线之一

论文：[HIL-SERL 官方项目](https://hil-serl.github.io/?utm_source=chatgpt.com)。

HIL-SERL 全称：

_Human-in-the-Loop Sample-Efficient Reinforcement Learning_

即人类参与的高样本效率强化学习。

它的核心不是让人类一直遥控，而是：

**机器人自己尝试，人类只在机器人做错或者遇到困难时介入。**

[HIL-SERL——结合“人类离线演示、在线策略数据、人工在线干预”的RL方法：直接真实环境中RL开训，可组装电脑主板和插拔USB-CSDN博客](https://images.openai.com/static-rsc-4/H0S_h1FV-PH5sQbNXH9HotQz9-EIPJY7fv2zvKyy42jMwj8j6FsOccSrw0jNWKeC5iE1Rf04aaVW9D6-3Wk3ZC_c3ev7sO6Q8HZlLAXyLg9rmAvu6VAMenSmgAN7OQ2rK-70hLTv4LnzD_n97b-b5pJmVoCKTJmfahrlalC01jE?purpose=inline)

[blog.csdn.net](https://blog.csdn.net/v_JULY_v/article/details/143388286?utm_source=chatgpt.com)

它主要由三个部分构成：

|组成|功能|
|---|---|
|Demonstration Buffer|存储人类示范|
|Reward Classifier|根据视觉判断任务成功或失败|
|SAC Actor-Critic|利用经验进行强化学习|

具体执行过程：

1. 人类先示范几次成功抓取。
    
2. 收集成功和失败样本，训练奖励分类器。
    
3. 机器人自主执行。
    
4. 如果动作出现偏差，人类接管。
    
5. 接管轨迹进入经验池。
    
6. SAC 根据经验更新策略。
    
7. 随着成功率提高，逐渐减少人工介入。
    

这与传统示教有本质区别：

- 示教：人类从头到尾控制机器人。
    
- HIL-SERL：机器人自主控制，人类只负责必要时纠正。
    

LeRobot 已经提供 HIL-SERL 的训练工作流，包括示教、奖励分类器、机器人接管和 SAC 学习。

Hugging Face+1

### **4. RL Token：冻结 VLA，训练一个小型 Actor-Critic**

值得重点关注

论文：[RL Token: Bootstrapping Online RL with Vision-Language-Action Models](https://arxiv.org/abs/2604.23073?utm_source=chatgpt.com)。

这项工作提出一个很有意思的设计：

**不直接对几十亿参数的 VLA 做在线 RL，而是从 VLA 中提取一个紧凑的 RL Token，交给一个小型强化学习网络进行优化。**

它的结构：

**冻结的 VLA**

视觉、语言和动作特征

**RL Token**

紧凑的任务相关特征表示

**Actor**

修正动作

**Critic**

评价动作价值

**最终动作**

保留 VLA 原始建议，并进行局部优化

它有两个重要设计：

- RL Token：提取 VLA 内部任务相关信息。
    
- Actor-Critic Head：根据 RL Token 学习如何改善动作。
    

同时使用锚定机制，让优化后的策略不要偏离 VLA 原始动作太远。

论文在螺丝安装、扎带固定、充电器插入、网线插入等真实机器人任务上进行了验证，展示了较高的在线学习效率。

arXiv+1

这里要纠正图片中的一个简化说法：RL Token 不只是一个在动作旁边随意加修正量的小网络，而是通过专门设计的紧凑表示，将冻结 VLA 与在线 Actor-Critic 连接起来。

## **四、四种方法真正的区别**

|维度|GR-RL|RECAP|HIL-SERL|RL Token|
|---|---|---|---|---|
|核心思想|潜空间噪声引导|经验与纠正的优势学习|人类实时介入|紧凑 Token + Actor-Critic|
|大模型|冻结主体|训练策略与价值模块|主要训练机器人策略|冻结 VLA 主体|
|人类是否介入|不作为核心机制|可以提供专家纠正|核心机制|可通过任务奖励等提供反馈|
|失败经验|经验池|纳入训练|进入 Replay Buffer|用于在线 RL|
|价值网络|有|有|有|有|
|策略更新|噪声预测器|优势条件化训练|SAC|小型 Actor-Critic|
|适合场景|精细动作生成|持续经验学习|真机低样本训练|大模型轻量在线适配|

这里最重要的区别是：

- GR-RL 改变的是动作生成的潜空间输入。
    
- RECAP 改变的是模型如何利用经验和评价信号学习。
    
- HIL-SERL 改变的是机器人与人类的交互训练方式。
    
- RL Token 改变的是大模型与强化学习网络之间的连接方式。
    

它们可以形成组合方案，而不必只选其中一种。

## **五、这四种方法如何解决真机训练成本问题？**

这是图片中最值得理解的地方。

假设 SO-101 要完成一个抓取任务，传统在线 RL 可能需要机器人反复执行：

- 尝试抓取。
    
- 抓取失败。
    
- 重置环境。
    
- 再次尝试。
    
- 最后根据成功率更新策略。
    

真机的时间成本非常高。

四种方法分别从不同角度解决这个问题。

|成本问题|对应方法|解决思路|
|---|---|---|
|一次采集的数据只能使用一次|GR-RL|经验进入 Replay Buffer，反复采样|
|每次训练都需要重新采集|RECAP|将示范、自主执行和人工纠正数据统一利用，分阶段迭代|
|机器人不断犯错|HIL-SERL|人类及时接管，减少无效探索|
|更新几十亿参数太慢|RL Token|冻结大模型，训练小型 Actor-Critic|

这里需要特别区分：

**经验复用、离线训练、人类纠正、冻结大模型是四种不同的降本手段。**

它们并不是同一个技术。

## **六、结合你的 LingBot-VLA 2.0 + SO-101，应该如何应用？**

我认为这张图片对你当前的研究比上一张更有实际指导价值。

因为你现在已经拥有：

- LingBot-VLA 2.0。
    
- 两台训练计算机（4090 24GB、RTX PRO 5000 36GB）。
    
- SO-101 Leader + Follower。
    
- 两路 1080p 相机。
    
- 已下载的八组公开后训练数据。
    
- 正在进行的 20,000 轮正式后训练。
    

我建议将未来工作分成四个阶段。

### **阶段一：先建立经验数据库**

建议最先实施

不要等到强化学习开始才考虑数据保存。

每一次 SO-101 执行都应当保存：

|数据|具体内容|
|---|---|
|Observation|顶部相机、腕部相机|
|State|机械臂关节位置、速度|
|Action|模型预测动作和实际执行动作|
|Task|任务指令|
|Reward|成功、失败、部分完成|
|Intervention|人类是否接管|
|Result|任务是否完成、失败原因|
|Model|使用哪个 Checkpoint|

建议数据结构：

```
SO101_RL/
│
├── replay_buffer/
│   ├── successful/
│   ├── failed/
│   ├── autonomous/
│   └── human_corrections/
│
├── evaluation/
│   ├── task_success_rate/
│   ├── action_error/
│   └── failure_analysis/
│
└── reward_model/
    ├── reward_classifier/
    └── value_model/
```

这套数据以后可以用于 RECAP、GR-RL、HIL-SERL 等多种方法。

### **阶段二：实现 HIL-SERL 人机协作**

我建议先做一个非常简单的任务：

**SO-101 抓取红色方块并放到指定位置。**

[SO-ARM101 に LeRobot の ACT で模倣学習させてみた | DevelopersIO](https://images.openai.com/static-rsc-4/8ZghkvE3nynLN2hVHaSKaCvEKdXbIL4ZiYmejtQDnMrezj2xPOSycOiJKLJMNJIMzxVD7BDi9Smjpwui344sVpTSpqp7zi4agG-GQRNzYB_t1JzN7I3MnLtnlkjHvr-xD12xdhNlc3KXJuvx0oaiOc2oGxBJn-RhncsqzZajKAg?purpose=inline)

[dev.classmethod.jp](https://dev.classmethod.jp/articles/lerobot-so-arm101-act-training-eval/?utm_source=chatgpt.com)

设计四种操作状态：

|状态|机器人行为|
|---|---|
|AUTO|模型自主执行|
|PAUSE|暂停执行|
|CORRECT|人工接管纠正|
|SUCCESS|人工确认或系统判断成功|

训练过程：

1. 使用当前 20,000 轮模型自主抓取。
    
2. 抓取失败时人工接管。
    
3. 保存人工纠正轨迹。
    
4. 根据任务完成情况生成奖励。
    
5. 利用 SAC 或其他适配的 RL 算法更新策略。
    
6. 逐渐降低人工介入频率。
    

这比让机器人完全自主探索更适合你目前的硬件条件。

LeRobot 已有 HIL-SERL 工作流，可以作为工程参考：[LeRobot HIL-SERL 教程](https://huggingface.co/docs/lerobot/main/en/hilserl?utm_source=chatgpt.com)。

### **阶段三：尝试冻结大模型的 RL**

这里我建议重点比较 GR-RL 和 RL Token。

[从 π0 到 πRL：清华团队打通“流式具身模型”的强化之路-CSDN博客](https://images.openai.com/static-rsc-4/XMxgfMuMsAsHruOd3ZuAdy33WWYXihK-pRE5xwShdmetDpKRtyg-LNQL-jPupGp1lmAsTdjyWVqf83DNFJtguCIeIpBJKGym7ggJtP8EcVAl0QbwSInWdWO6PrPWjEXMKZOX18j0rO8xWyeaFZvSqW7-X3VV_XYc3y4bnCOYu3U?purpose=inline)

**GR-RL 路线**

冻结 Flow 动作专家，训练噪声预测器，让动作生成更容易进入高奖励区域。

[Seed News - ByteDance Seed Team](https://images.openai.com/static-rsc-4/4zmc6UkNzZmYC2IK2iFw7xgha8dg-YzdFqpe4_ahP2xmVofyhLpOhH-An4sAqEwxMwIBXm3qRP_UXftonRJtZI10JZP4hwsaN-hQ-smS1zfM1Gtrv03evcAWiPv8yODgVH3qJV08H9zNMADEerF3dvNQQh1TkbrVqrE9Z_yThA4?purpose=inline)

**RL Token 路线**

冻结 VLA 主体，提取紧凑特征，训练小型 Actor-Critic 改善动作。

这两种方法的实验重点不同：

- GR-RL：研究 Flow Matching 的噪声空间能否有效探索。
    
- RL Token：研究能否从 LingBot 特征中提取一个适合 RL 优化的表示。
    

不过，这两种方法都需要针对 LingBot 的模型结构做适配，不能直接认为官方代码可以即插即用。

### **阶段四：进一步研究 RECAP**

等你已经积累了成功、失败、人工纠正三类数据，就可以研究 RECAP。

它特别适合一个问题：

**模型已经能完成任务，但执行速度慢、动作不稳定、成功率不够高，能否从过去的经验中继续提高？**

例如：

|模型|平均抓取时间|成功率|
|---|---|---|
|原始模型|待测|待测|
|20,000 轮后训练模型|待测|待测|
|加入自主执行经验|待测|待测|
|加入人工纠正|待测|待测|
|RECAP 优化模型|待测|待测|

这里的数据必须通过相同测试环境实际测量，不能预先假定 RL 一定会提升。


    

## **八、推荐保存的论文和工程资料**

|方法|资料|重点阅读内容|
|---|---|---|
|GR-RL|[论文](https://arxiv.org/abs/2512.01801?utm_source=chatgpt.com)|潜空间噪声、双经验池、离线与在线 RL|
|RECAP|[π*0.6 论文](https://arxiv.org/abs/2511.14759?utm_source=chatgpt.com)|价值函数、Advantage、人工纠正|
|HIL-SERL|[论文及项目](https://hil-serl.github.io/?utm_source=chatgpt.com)|人类介入、奖励分类器、SAC|
|RL Token|[论文](https://arxiv.org/abs/2604.23073?utm_source=chatgpt.com)|RL Token、冻结 VLA、Actor-Critic|
|HIL-SERL|[LeRobot 工程教程](https://huggingface.co/docs/lerobot/main/en/hilserl?utm_source=chatgpt.com)|实机训练工作流|

**一个术语提醒：** 这里的 RECAP 指 Physical Intelligence 的 _RL with Experience and Corrections via Advantage-conditioned Policies_，不是另一个名为 _Retrieval-Conditioned Action Policy_ 的同名 ReCAP 检索方法。

arXiv+1
