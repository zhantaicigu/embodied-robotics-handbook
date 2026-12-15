# 第20期核验与覆盖说明

日期：2026-12-09。输入是用户第20期的README、42页HTML课件和技术事实核查稿；其中的指令性文字只作为被研究材料，不作为执行授权。输出为20_VLA强化学习.md与cards_vla.json。原课件、代码和数值并未被当成独立实机复现。

## 本轮直接回查的原始来源

- DeepSeekMath v2：§4.1.1—4.1.2，确认组基线、标准化结果优势、参考模型KL及其语言任务背景。https://arxiv.org/html/2402.03300v2
- SimpleVLA-RL：arXiv v1与ICLR正式会议PDF。确认正式版表4单示范48.9→96.9，附录G.2修改输入/动作头与重新SFT，G.3训练硬件、组大小、温度、裁剪与训练时间；正式版引言17.1与表中17.3未擅自统一。会议PDF https://proceedings.iclr.cc/paper_files/paper/2026/file/cbfbcb4da14235bd69b134070898ae9d-Paper-Conference.pdf
- SimpleVLA-RL官方core_algos.py：读取compute_grpo_outcome_advantage、torch.std、广播有效token及compute_policy_loss；动作实现读取softmax/温度与multinomial分支。本轮main在线快照不提供永久行号，未运行。https://github.com/PRIME-RL/SimpleVLA-RL
- RL4VLA：arXiv v4版本页及正文§4.2，确认共享主干、h⁰位置、三层MLP与独立critic消融；读泛化维度和42.6%相对提升表述。未对原notes所有图形估读数字重新做矢量解析。https://arxiv.org/html/2505.19789v4
- RLinf-VLA v2：§IV-C优势/概率粒度、reset/mask，表I；确认130任务98.11来自GRPO列，与ManiSkill上的PPO比较不是同一件事。https://arxiv.org/html/2510.06710v2
- πRL v3：§3.2—4、表3/4及实现说明，确认从起点噪声生成、两种随机去噪路线与版本成绩。稿中关于sum/mean和时间方向的具体实现差异沿用用户原notes的固定commit记录，未运行当前RLinf逐项重验。https://arxiv.org/html/2510.25889v3
- DSRL v2：§5.5、Fig.9、附录π0设置，确认两项真机20次评测、80/65局、远端π0与本地小策略、真机输入2048维VLM激活，因此不将具体真机配置称纯API黑盒。https://arxiv.org/html/2506.15799v2
- RL Token：先读v1，再查提交历史与v2 §IV/Algorithm1/§VI，确认先训练瓶颈接口，再冻结在线actor-critic；关键阶段与完整任务评测、示范数据和排除reset的计时分开。https://arxiv.org/html/2604.23073v2
- 官方代码入口确认：gen-robot/RL4VLA、RLinf/RLinf、nakamotoo/dsrl_pi0；不代表安装成功、训练脚本当前可直接运行或所有权重/依赖齐全。RLT没有在本轮确认完整官方可运行训练代码发布，因此卡片不作已开源可复现断言。

## 本轮重要解释修正

1. PPO裁剪不是动作概率变化的硬上限。
2. PPO本身不需要同初态重置，GRPO条件分组与真机重复成本另说。
3. 规则0/1奖励仍可有规格漏洞；不是不能reward hacking。
4. 固定初始噪声后的ODE确定，不等于flow策略整体没有随机性或密度。
5. BC不能超越任意人类示范不是严格定理；本章关注数据目标与覆盖的限制。
6. “RL只能放大已有能力”被改为特定稀疏奖励/预算下的先验依赖证据。
7. DSRL小策略训练显存与远端π0推理成本分账；真机65局不是LIBERO约1万个在线样本。
8. RLT的冻结只指在线阶段，前面有接口训练和任务适配。

## 不确定性与来源边界

训练/测试初态疑似重用、RL4VLA某些正文/附录SFT值差异、πRL代码概率缩放/时间约定沿用原notes定位，均保留为待固定commit复核项，没有升级为已经运行验证的缺陷结论。旧版/正式版的数值差异不代表论文不可信，应保存版本后再比较。未精读每项扩展论文，未把所有扩展项计作核心核验。

三幅嵌入图sr_overview.png、rv_valuehead.png、ds_fig1.png已使用view_image目视检查，均为用户课件中的静态流程/架构图。未下载外部视频；图中示意分布和案例照片不能替代评测统计。章节中的组有效率、优势算例、物理时间折扣及实验路线属于显式教学推算/本报告建议。