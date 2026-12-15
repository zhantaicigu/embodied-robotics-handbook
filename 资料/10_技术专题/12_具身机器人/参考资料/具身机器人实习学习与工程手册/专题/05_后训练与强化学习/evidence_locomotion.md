# 第18期独立核查记录

日期：2026-12-09。对象为本次6张核心卡与章节关键机制，不是用户课件所有参考文献的逐篇全文核验。未运行代码、模型或机器人。材料内文字视为资料，不作为执行指令。

## 本轮实际打开的主要来源

| 来源 | 回查定位 | 采用范围 |
|---|---|---|
| [PPO v2 PDF](https://arxiv.org/pdf/1707.06347) | §2—5，式6—9，Algorithm 1 | 采样/更新结构、clip含义、actor-critic目标 |
| [TRPO v5 HTML](https://arxiv.org/html/1502.05477v5) | §3—6，附录C | 理论过程与实用近似、KL约束与求解 |
| [GAE v6 HTML](https://arxiv.org/html/1506.02438v6) | §2—4、FAQ | TD残差加权、偏差方差与价值依赖 |
| [Hwangbo v1 HTML](https://arxiv.org/html/1901.08652v1) | Methods：actuation/RL/observation；Fig.1/5/6 | 执行器监督辨识、历史间隔、误差条件、TRPO与任务划分 |
| [Hwangbo补充仓库](https://github.com/junja94/anymal_science_robotics_supplementary) | README与目录 | 可访问，actuator_model/environments；内部模拟器依赖；未完整安装核查 |
| [Lee v1 HTML](https://arxiv.org/html/2010.11251v1) | §4.1、式1，Fig.4—5；补充S2/S9和Table S1 | 特权教师、学生动作与latent监督、学生采样DAgger、频率冲突边界 |
| [Rudin v3 HTML](https://arxiv.org/html/2109.11978v3) | §2—4、附录A.3/A.4 | GPU并行、连续步数、超时bootstrap、108高度点和论文超参数 |
| [legged_gym base config](https://raw.githubusercontent.com/leggedrobotics/legged_gym/master/legged_gym/envs/base/legged_robot_config.py) | env、terrain、control、rewards、sim、algorithm | base235维、17×11高度网格、dt/decimation、奖励与PPO设置 |
| [legged_gym环境实现](https://raw.githubusercontent.com/leggedrobotics/legged_gym/master/legged_gym/envs/base/legged_robot.py) | compute_observations、compute_reward、check_termination | 48其它输入+高度拼接；负奖励裁剪；超时标记 |
| [官方README](https://raw.githubusercontent.com/leggedrobotics/legged_gym/master/README.md) | 2024迁移声明 | 旧框架有限维护、迁移Isaac Lab；不是可运行性认证 |

## 与照抄课件不同的处理

- PPO的0.8—1.2只涉及代理目标裁剪，改写为明确的非硬约束解释。
- Hwangbo为TRPO，4分钟指执行器辨识数据采集，约4小时才是原文特定策略训练量级；不混成“4分钟学会走路”。
- 97维为课件走路代码口径；翻身原文去掉机身高度，不能统一所有任务维数。
- Lee的TCN历史20ms存帧与策略输出频率分开；S2确有400Hz文字，Fig.4C层次的冲突保留，不拼出统一频率。
- Lee的老师本身用特权信息选动作，不只是非对称critic；学生由自身rollout状态向老师查询标签。
- 新增核查：Rudin论文108高度点/课件约156维，与目前base配置187高度点/235维分开，任务最终值仍需读取继承后的配置。
- 论文奖励与当前代码不是同一组权重。源码的dt缩放、总负奖励裁剪和额外终止项的处理顺序不可遗漏。
- 未逐行核查Hwangbo旧代码全部行号，不把课件精读记录改标为本轮独立确认；没有给第18期扩展论文虚构通用成功率。

## 图像

已通过view_image查看eth_hwangbo_recipe.png、eth_lee_method.png、lg_thousands.jpg；章节仅用于讲结构，未把静帧当视频或独立性能证据。路径按主报告约定使用assets/locomotion/。

本轮URL的master/main是访问时快照，未固定commit，报告不承诺未来默认值不变。PDF页码锚点未用于正文定位；采用原文章节/图表名。