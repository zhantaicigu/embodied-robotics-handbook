# RoboJEPA 额外核查记录

核验对象为 [RoboJEPA arXiv v1](https://arxiv.org/html/2610.10515v1)，提交于2026-10-07。本地PDF为73页。核验记录日期2026-12-10；下文是来源审查，不是实验复现。独立阅读卡在 `cards_robojepa.json`，未混入Dreamer经典六卡。

## 1. scaling law证明到哪里

§3.1、表2用22M—2B模型的计算最优下包络拟合，再预测4B/8B；不是仅把所有规模点一起拟合后声称外推。拟合式为 `L(C)=E+A·C^(α−γ ln C)`，C是跨阶段累计训练计算，L是在固定冻结V-JEPA 2.1表示上的多步特征L1误差。DROID留出场景与RoboCasa目标场景均按双视图、9步未来预测计量。二阶式对4B/8B的外推误差分别为0.6、1.4×10^-3，一阶式为2.0、3.7×10^-3（表2已通过PDF图像核对）。

这支持该数据、编码器、配方和测试集范围内的计算预测，不是所有具身任务的定律。作者在§3.2—3.3研究预测误差和下游规划的关联，但K=2长时任务存在规模反例；K=10 cooldown同时改变分辨率混合，不能说只多预测几步就因果证明一切。低特征误差不普遍保证关键接触、动作排序和成功率。

## 2. 目标图像规划与Dreamer不同

§2、附录F以冻结编码器把当前图像与目标图像变成特征，再由动作条件Transformer递归预测。CEM在模型内搜索，并执行最优序列前缀后重新观察；没有训练Dreamer的reward/continue/actor/critic。扩散解码器是可视化工具，不参与搜索；20FPS解码视频不能解释为20Hz物理控制。真实表13为5步预测、2步上下文、2步执行前缀，4096候选，15/10轮CEM，输入双视图而目标代价仅侧视图非零。

## 3. 真机指标必须保留协议

附录G的Franka/DROID采用阻塞末端目标移动，3维平移与夹爪、朝向固定，无恒定控制频率。π0-FAST/π0.5参考采用文本目标、非阻塞15Hz关节速度，预训练和DROID微调也不同；作者将其作为上下文参考。这里不能报成同条件击败VLA。8B在Grasp/Lift/Pick and Place的成功率为67/50/27%，π0.5为5/0/53%（表3/12，已核对PDF表图）。挑选任务会改变结论。

任务定义同样重要：Lift要求最终仍保持抬起；Pick and Place按最终物体位置评价，即使中间掉落也可能成功，三者并非必然嵌套。目标图像来自预设运动或人工放置。各尺寸真实模型使用高计算预训练检查点、未按任务微调，但训练混合含DROID，zero-shot不能解释为没有平台相关数据。

**未解歧义一：**附录G.2称RoboJEPA每模型每任务30个episode，VLA为50；表12若干二值成功率如2%、8%、18%、24%不对应30次的3.33个百分点粒度。本报告照录百分数，不编造计数、种子、置信区间，也不自行修补协议。

**未解歧义二：**附录F.4给出DROID/RoboCasa平移范数0.05/0.10m，表13为0.15；尚未通过锁定配置与实验日志解决。不能把表13直接当作真机操作建议。

## 4. 延迟与代码复现边界

§2.2坦言当前多GPU8B规划仍需数秒，尚非实时。附录I表15的单H200、1B、batch16、双视图AOT 96.7ms，对照eager217.1ms，是一次预测步骤；完整CEM需要多个horizon步骤、多轮和大量候选。该数值不能充当8B机器人闭环决策时延。训练5Hz特征、通用频率桥接和G.1阻塞实机协议也是不同计量。

[官方planning文档](https://raw.githubusercontent.com/facebookresearch/robo_jepa/main/docs/planning.md)明确列出当前复现脚本与论文的区别：ObstacleReach从18步改为5步；ObjectReach不搜索夹爪；Reach/ObjectReach使用预训练厨房而非目标留出厨房；起终点距离范围不同。文档中eager 50M/H100的慢速成本例子描述其指定串行批次配置，不能据此推翻论文编译多GPU实现，也不能把二者混报。[官方training文档](https://raw.githubusercontent.com/facebookresearch/robo_jepa/main/docs/training.md)公开多节点配置与分阶段训练；模型参数小不自动代表完整复现计算便宜。

## 5. 来源和实际读取范围

| 来源 | 类型与归属 | 实际覆盖 |
|---|---|---|
| [arXiv v1 HTML/PDF](https://arxiv.org/html/2610.10515v1) | FAIR at Meta及合作者，原始论文 | §2—3及附录A/B/C/F/G/I/J；PDF表2、3、12、13视觉核对；未逐图量化生成质量 |
| [官方项目页](https://robojepa.github.io/) | 作者项目 | 摘要和发布入口；未下载视频，页面视频不能视作独立统计 |
| [官方仓库](https://github.com/facebookresearch/robo_jepa) | facebookresearch | README、代码/权重可用性与发布入口；未执行代码或下载模型 |
| [planning.md](https://raw.githubusercontent.com/facebookresearch/robo_jepa/main/docs/planning.md) | 官方工程文档 | CEM接口、checkpoint布局、复现差异、分配置成本与真机多节点启动方式 |
| [training.md](https://raw.githubusercontent.com/facebookresearch/robo_jepa/main/docs/training.md) | 官方工程文档 | 冻结编码器、预测器架构、K=2/K=10、尺寸与默认分布式配置、视图/分辨率组 |

仓库按读取日main记录，未锁定commit；正式复现需另建版本清单，不能将此处来源核查描述为已验证部署。