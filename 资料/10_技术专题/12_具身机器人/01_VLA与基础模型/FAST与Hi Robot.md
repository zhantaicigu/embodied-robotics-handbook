# FAST: Efficient Action Tokenization for Vision-Language-Action Models（Action Tokens）
 
- 一句话: **用 DCT + BPE 把高频 action chunk 压缩成少量高信息量的离散 token**，让自回归 VLA 也能学 50 Hz 灵巧任务，训练比 flow matching 版 π0 快 5 倍，并首次训出能零样本部署到新环境的 DROID 策略。
![Pasted image 20260916170539](../../../%E5%9B%BE%E7%89%87/Pasted%20image%2020260916170539.png)

## 1. 要解决的问题

RT-2 / OpenVLA 的 action tokenization 是逐维、逐时间步的 256-bin 均匀分箱。作者用一个玩具实验（Sec. III，Fig. 3：预测插值 4 个随机点的三次样条）说明：采样率从 25 提到 800 步时数据本身没变，但 naive 分箱训出的自回归模型误差陡增，最后退化成"复制上一个 token"。原因是 next-token prediction 的学习信号正比于 token 的边际信息量，高频平滑信号的相邻 token 几乎冗余，信息量趋近于零。**此外 1 秒的 50 Hz 双臂 chunk 要 700 个 token，训练慢、推理慢**。OpenVLA 在低频的 Bridge/RT-1 上能训、在 15 Hz 的 DROID 上难以拟合，正是这个问题。π0 用 flow matching 绕开了它，但代价是训练收敛慢、语言跟随弱（Sec. VI-E 的观察）。

## 2. 方法

**FAST 流程（Sec. IV-B，Alg. 1）：**

1. **归一化：每个动作维度按训练集的 1%/99% 分位数映射到 [−1, 1]（对离群动作鲁棒，也方便跨 embodiment）。**
2. **对每个动作维度单独做 DCT（离散余弦变换）：低频系数描述整体形状，高频描述突变。**
3. **量化：系数乘 scale γ 再取整；γ 越小压缩越狠、越有损；矩阵变得稀疏。**
4. **展平：按"列优先"——先把所有维度的最低频系数排在前面——因为自回归先预测决定整体形状的低频分量，rollout 更稳定。**
5. **BPE：在展平后的整数序列上训一个 BPE 词表，把大量的 0 和常见系数组合"压扁"成稠密 token。选 BPE 是因为词表大小固定、能直接覆盖到 VLM 词表里。**

只有两个超参：γ = 10、BPE 词表 1024，作者称不敏感。所有操作可逆，解码快。BPE 是唯一需要"训练"的部件（几分钟）。

**FAST+ 通用 tokenizer（Sec. IV-C）：** 在约 100 万条 1 秒 action chunk 上训 BPE，数据覆盖单臂/双臂/移动机器人、joint / 末端世界系 / 末端相机系三种动作参数化、5–50 Hz（Appendix A 的表列了 30 个子集及权重），动作维度 pad 到 32。可当黑盒直接用于任何机器人的 1 秒 chunk。

**接入 VLA（Sec. V-A，Appendix C）：** 与 RT-2/OpenVLA 一样，用最少用的 VLM 文本 token 覆盖为动作 token；本体状态用 256 bin 分箱后当文本输入（输入侧用 naive 分箱没问题）。backbone 用 π0 的 PaliGemma-3B（去掉 action expert，纯自回归）或 OpenVLA（Prismatic 7B）。训练：1k 步 warmup 后恒定 LR 5e-5，AdamW(0.9, 0.95)，无 weight decay，梯度裁剪 1，EMA 0.999。推理贪心解码，双臂任务用温度 0.7（避免停在初始位）。

**推理成本：** π0-FAST 每个 chunk 要解码 30–60 个 token，且全部经过 2B 语言模型，4090 上约 750 ms；扩散版 π0 只需 300M expert 跑 10 步，约 100 ms（Sec. VI-E）。

## 3. 实验

**压缩率（Table I）：** 1 秒 chunk 的 token 数，naive → FAST：Bridge v2（7 维 5 Hz）35 → 20（1.75×）；DROID（7 维 15 Hz）105 → 29（3.6×）；Bussing（7 维 20 Hz）140 → 28（5.0×）；Shirt fold（14 维 50 Hz）700 → 53（13.2×）。规律：FAST 每条臂稳定在约 30 token/秒，与控制频率基本无关。

**Tokenizer 对比（Fig. 6，柱状图估读）：** 任务为 LIBERO 仿真、DROID（15 Hz）、table bussing（20 Hz UR5）、T-shirt folding（50 Hz ARX）。naive 分箱在 bussing 和 T-shirt 上接近 0；FSQ（学习式向量量化）约 22%；FAST 约 85% / 65%；FAST+ 约 80% / 67%。四任务平均：naive ≈18、FSQ ≈45、FAST ≈68、FAST+ ≈65（%）。结论：压缩类 tokenizer 都远好于 naive；FAST 不需要训练网络却不输甚至好于 FSQ；通用 FAST+ 与逐数据集训的 FAST 持平。

**FAST+ 泛化（Fig. 8）：** 在 13 个训练时没见过的数据集（含灵巧手、UMI、人形、Waymo 驾驶，Table III）上压缩率均 ≥2×，人形/灵巧臂上可达约 10–14×（估读）。

**消融（Sec. VI-D）：** OpenVLA + FAST+ 在 T-shirt folding 上从接近 0 提到约 58%（估读），说明方法与 backbone 无关；去掉 BPE 仍好于 naive 但明显变差，因为大量 0-token 稀释了学习信号并拖慢解码。

**vs 扩散 π0（Fig. 9）：** 小数据（LIBERO、T-shirt，<50 h）两者相当；大数据 table bussing 上 FAST 用 1/3 的训练步数达到高性能；DROID 零样本上 FAST ≈58% vs π0 ≈20%（估读），作者归因为扩散版 π0 经常忽略语言指令。

**Generalist（Fig. 11、Fig. 15）：** 在 π0 的全部混合数据（903M 步 + 9.1% 开源）上训 π0-FAST，5 个任务平均与扩散 π0 持平（估读均 ≈68%），含最难的 laundry folding；但 GPU 时数少 5 倍；compute-matched 的 π0 明显更差。

**DROID 零样本：** 16 类任务 44 次试验的定量评测（Table II），并在三所大学的真实场景做定性测试（Fig. 7），能做 pick-place、开关抽屉、开水龙头；失败案例也"行为合理"。这是首个不做 co-training / fine-tuning 就零样本部署的 DROID 策略。

## 4. 局限

作者承认：**推理慢（750 ms/chunk）**；只在静态机械臂上做了策略实验，移动/灵巧手/人形只验证了压缩率；语言跟随为何自回归优于扩散留待研究；低保真区间 FSQ 的压缩效率更高（Fig. 12）。我读出来的：
(1) DCT 假设动作在 chunk 内平滑，抓握开合这类阶跃信号需要更多高频系数；
(2) 离散化损失由 γ 控制，不是无损；
(3) 750 ms 的延迟意味着 π0-FAST 不适合动态任务——这直接推动了 π0.5 "离散 token 预训练 + flow expert 后训练"的混合方案。

## 5. 复现要点

- FAST+ tokenizer 开源（HF `physical-intelligence/fast`，`tokenizer.fit()` 可在自有数据上重训）；π0-FAST base 与 DROID checkpoint 在 openpi。
- 3B 模型；论文给出的参考成本：DROID 上 75k 成功 episode（21M 样本）、240k 步、batch 256，约 4 天 / 8×H100（Appendix D）。8×H100 上 fine-tune 和推理均可行。
- 坑：(1) 输入必须先按 1%/99% 分位归一化再喂 FAST+；(2) 一次只 tokenize 1 秒 chunk；(3) DROID 训练要过滤全零动作的 idle 步、只用 success episode；(4) 自回归解码要处理非法 token 序列的兜底；(5) 双臂任务需温度采样才会离开初始位。

## 6. 关键引用链

**建立在：** π0（backbone 与数据）；RT-2 / OpenVLA（naive 分箱与词表覆盖法）；BPE（Gage 1994；Sennrich et al. 2015）；DCT / JPEG；VQ-VAE、FSQ（学习式压缩对照）；DROID、Bridge v2、OXE、LIBERO。
**后续：** π0.5 预训练全用 FAST token；Knowledge Insulation（Driess et al. 2025）用 FAST token 监督 backbone、flow expert 停梯度，成为 π0.6 / MEM / π0.7 的标准配方。


# Hi Robot: Open-Ended Instruction Following with Hierarchical Vision-Language-Action Models

> 对应「可lip」VLA 入门第 22 期（二）视频。论文：[arXiv:2502.19417](https://arxiv.org/abs/2502.19417)。
> 这是我读论文时的整理笔记：数字都来自论文正文或图表，标了「估读」的是从没有数值的柱状图上估的；看图请对照 arXiv 上的原文。

- arXiv: 2502.19417（v1 2025-02-26，本地 PDF 为 v2 2025-07-15；ICML 2025）· 机构: Physical Intelligence / Stanford / UC Berkeley（一作 Lucy Xiaoyang Shi）· 代码/权重: 未开源 · 项目页: https://www.pi.website/research/hirobot
- 一句话: 用两个 PaliGemma-3B——一个微调成"高层 VLM"把开放式 prompt 和用户插话翻译成原子指令，另一个是 π0——组成 System 2 / System 1 层级系统，并用大 VLM 合成"假想的用户对话"来训练高层；真机上高层 VLM 的指令准确率比零样本 GPT-4o 高 40 个百分点以上。
- ![Pasted image 20260917125405](../../../%E5%9B%BE%E7%89%87/Pasted%20image%2020260917125405.png)
- 
![Pasted image 20260917120340](../../../%E5%9B%BE%E7%89%87/Pasted%20image%2020260917120340.png)

## 1. 要解决的问题

π0 这类 VLA 只能跟随"拿起可乐罐"式的原子指令。真实 prompt 是"给我做个素三明治，不要番茄，如果有火腿再给朋友做一个"，中途还会插话"那个不是垃圾"。这需要：(1) 把复杂语言情境化到当前观测；(2) 组合已有技能解决新任务；(3) 实时接受纠正。前作：SayCan 等用 LLM 规划但看不到图像；VoxPoser/MOKA 等用 VLM 输出技能参数但灵巧性差、不支持实时语言交互；YAY Robot 能实时纠正但只支持一个 prompt、纠正语句限于人工数据；RACER 依赖仿真生成恢复行为。

用户总体指令/插话 + 当前多视角图像 + 历史上下文
                         ↓
               高层 VLM（System 2）
          推理意图、约束、当前任务状态
                         ↓
       原子语言命令 + 可选的机器人口头回复
                         ↓
                低层 π0（System 1）
        图像 + 状态 + 原子命令 → 连续动作块
                         ↓
            执行动作、重新观察、再规划

## 2. 方法

**分解。** p(A_t | o_t) 拆成高层 p^hi(ℓ̂_t | I¹…ⁿ_t, ℓ_t) 与低层 p^lo(A_t | I¹…ⁿ_t, ℓ̂_t, q_t)。高层输入多路相机图像 + 开放式 prompt ℓ_t（含用户插话），输出原子指令 ℓ̂_t，可附带一段说给用户听的话 u_t（TTS 播出后从 ℓ̂_t 里去掉）。低层就是 π0（flow matching，50 步 chunk）。

**调度。** 高层每 1 秒重跑一次，或者一有新的用户输入就立刻重跑（Sec. 4.1）；用户说"leave it alone"被满足后可以示意机器人切回原任务。语音链路：领夹麦克风 → Whisper large-v2 本地转写；回复用 Cartesia TTS（Appendix B）。

**数据（Sec. 4.3，Appendix A）。** (1) 遥操作示范 D_demo 只有粗任务标签；(2) 切成 1–3 秒的技能片段 ℓ̂_t（"pick up one piece of lettuce"），并从原始动作里启发式抽取"move the right arm to the left"这类运动原语，得到 D_labeled；(3) 用一个大 VLM p^gen 看着图像 + 当前技能标签 + 本 episode 之前的技能序列，"想象"一个会导致这条指令的用户 prompt/插话 ℓ_t 和机器人回复 u_t，得到合成集 D_syn。prompt 里显式枚举场景类型（negative task、situated correction、specific constraint）和回复类型（confirmation、clarification、error handling），并要求 p^gen 用世界知识（乳糖不耐 → 不放奶酪）。

**训练。** 高层在 D_syn ∪ D_labeled 上做 next-token 交叉熵；低层在 D_labeled ∪ D_demo 上做 flow matching。两者都从 PaliGemma-3B 全参数微调；AdamW(0.9, 0.95)、LR 1e-5（1k 步 warmup 后恒定）、batch 512、EMA 0.999；高层训练约 2 小时 / 8×H100（Appendix C）。每个任务域训一个独立的高层。

**延迟（RTX 4090，Appendix B）。** 低层 73 ms（on-board）/86 ms（Wi-Fi）；高层 prefill 47 ms + 每 token 13.2 ms（H100 上 17.3 + 5.7 ms）。

## 3. 实验

**平台/任务。** UR5e 单臂：table bussing（"只收垃圾不收餐具""收所有黄色的东西"，插话"这不是垃圾"）；双臂 ARX：sandwich making（"素三明治，我对腌黄瓜过敏"，"够了别加了"）；移动双臂 ARX：grocery shopping（"给我拿点吃的准备电影之夜""来点甜的"，插话"我还想要 KitKat"）。每任务每方法 20 次试验，盲评。指标：Instruction Accuracy（IA，高层输出与"用户意图 + 当前观测"一致的比例）和 Task Progress（TP，放对位置的物体比例）。

**Baseline。** 人类专家做高层（oracle）；GPT-4o 做高层（同一低层，prompt 里给出按频率排序的技能标签列表，Appendix C 附完整 prompt）；flat VLA（π0 直接吃复杂 prompt）；flat VLA + 合成数据；Hi Robot 无合成数据（≈VLM 版 YAY Robot）。

**主结果（Fig. 5，柱状图估读）。** 三任务平均 IA：flat ≈33%、GPT-4o ≈27%、Hi Robot ≈73%（caption：比 GPT-4o 高 40% 以上）；平均 TP：≈42% / ≈60% / ≈77%，oracle 约 85%。GPT-4o 的典型失败：物体识别错（"pick up bermuda triangle"）、跳步、忽略用户约束、夹爪还拿着东西就发下一条抓取指令、不能维持一致的内部状态（Fig. 6 定性对比）。

**消融。** (A) 去掉合成数据：平均 IA 差 46 个百分点、TP 差 39（Fig. 7 标注），无合成数据的模型会无视"这不是垃圾"或放入过敏成分。(B) 同样用合成数据但改成 flat 策略：IA 差 19、TP 差 34（Fig. 8 标注），flat 模型倾向回退到"清空所有物品"的默认行为。

**人类 oracle 的信息。** 有人给指令时低层几乎不出错，说明失败主要来自推理而非执行。

## 4. 局限

作者承认（Sec. 6，Appendix C.4）：高层没有记忆，长上下文推理弱；合成数据依赖 prompt 工程；高层和低层各自训练，高层不知道低层的能力边界，也不知道指令是否执行成功；低层会因"就近抓取"的数据偏差暂时无视指令（乳糖不耐者的三明治仍去抓奶酪）；掉落物体后的 OOD 恢复差。我读出来的：每个任务域训一个高层，不是通用高层；20 次试验、估读差异有噪声；"每秒重规划"没有完成检测，容易在子任务完成前后切换指令。

## 5. 复现要点

- 未开源。但组件都可得：低层用 openpi 的 π0；高层是 PaliGemma-3B 的 VQA 式微调（输入图像 + prompt，输出指令字符串），2 小时 / 8×H100，batch 512 需多卡；合成数据用任意大 VLM API。
- 需要自己准备：1–3 秒粒度的技能标注（成本最高）、运动原语的启发式抽取、语音链路。
- 坑：合成 prompt 要条件在历史技能序列上，否则多步任务不连贯；GPT-4o baseline 必须给技能列表，否则输出低层听不懂的指令；高层输出里要把"说话"和"指令"分开。

## 6. 关键引用链

**建立在：** π0（低层）；PaliGemma；SayCan（LLM 高层规划的原型）；YAY Robot（Shi et al. 2024，语言纠正的层级系统）；RT-H（语言动作层级）；OLAF、RACER（语言纠正的对照）；RLVF（Stephan et al. 2024，合成数据的场景分类思路）；Kahneman 的 System 1/2 隐喻。
**后续：** π0.5 把高层和低层合成同一个模型（subtask prediction 作为 chain-of-thought）并加入 verbal instruction 数据；π0.7 的"语言 coaching → 训练高层策略"直接延续了这里的高层/低层接口；MEM 给高层加上语言记忆，正是针对本文承认的"高层无记忆"。