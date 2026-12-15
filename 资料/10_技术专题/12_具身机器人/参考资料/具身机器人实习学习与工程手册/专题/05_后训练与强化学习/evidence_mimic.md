# 第19期整理的来源与核查边界

核查日：2026-12-09。本文件说明本轮实际阅读覆盖，不把课件原notes的“全文读过/已核”转写为本轮全文阅读或用户已读记录。仅阅读、整理，未训练、仿真执行或上真机。

## 输入材料

读取用户第19期README、56页deck的逐页正文，以及技术事实核查中DeepMimic、BeyondMimic、参考来源、SuperMimic训练/结果/局限等相关章节。原课件的教学算例和作者判断与论文结果分别处理。

## 本轮回到的原始来源

| 工作 | 原始来源与实际覆盖 | 结果边界 |
|---|---|---|
| DeepMimic | [v3论文](https://arxiv.org/pdf/1804.02717v3)及下载文本中§5.1、§5.3、§6.1/6.2、§7、Table1、§10.4/Table5相关段；[旧仓README](https://github.com/xbpeng/DeepMimic) | 论文197维与当前开源角色不直接等同；未重新执行代码解析状态维数 |
| ASAP | [v3 HTML](https://arxiv.org/html/2502.01143v3)，§II—III、Fig2与评估/消融结构；[官方代码入口](https://github.com/LeCAR-Lab/ASAP) | delta action用于对齐训练仿真，最终部署微调策略；未补造一个汇总真机成功率 |
| BeyondMimic | [v4 HTML](https://arxiv.org/html/2508.08241v4)，逐动作共享配方、观察/锚点/奖励、补充S1/S4与表S1—S5；[跟踪旧仓](https://github.com/HybridRobotics/whole_body_tracking) | 跟踪阶段一动作一模型；基本七项外有可选锚点项；三类物理随机化外仍有推扰 |
| GMT | [v2 HTML](https://arxiv.org/html/2506.14770v2)，§3.1—3.4、训练/消融与数据范围；[当前仓库](https://github.com/zixuan417/humanoid-general-motion-tracking) | 8,925段/33.12h是过滤结果；当前公开示例不等于全部训练与重定向流程 |
| TWIST | [v1 HTML](https://arxiv.org/html/2505.02833v1)，§3.1—3.3、Eq1、§4.3、§6 | 学生RL+BC；未来教师有信息优势；0.9s为粗测总链路，不以50Hz推出20ms总延迟 |
| SONIC | [v4 HTML](https://arxiv.org/html/2511.07820v4)，§2.1、§2.5、§3.1—3.6/Table2/3；[项目](https://nvlabs.github.io/GEAR-SONIC/)与[模型卡](https://github.com/NVlabs/GR00T-WholeBodyControl) | 700h源数据、611h训练数据可同时正确；模型v1.1与论文v4是不同版本轴；未复测各checkpoint |
| SuperMimic | [v1 PDF](https://arxiv.org/pdf/2610.28480v1)与下载文本中§3、§4.1—4.4、附录A/C/D/F、表A.1/A.4/A.5/A.8；[当前元数据](https://arxiv.org/abs/2610.28480)、[项目页](https://supermimic.github.io/) | 详细数字按课件对应v1；当前v3附录未逐项版本审计。只统计训练动作覆盖，不能称未见泛化或真机成功率 |

SuperMimic计算账重新计算：128×168=21,504GPU小时；除以3为7,168倍，墙钟168/3=56倍。数据、GPU型号、公开checkpoint与训练评测计时口径不同，报告没有将这个比值写成控制全部条件后的纯算法速度。

## 当前代码变化

DeepMimic旧仓README明确deprecated并推荐MimicKit。BeyondMimic的whole_body_tracking显示2026-10-16归档，README指向mjlab。GMT仓库当前公开MuJoCo预训练示例，其README仍列数据处理和重定向待发布。SONIC官方仓库已含训练与部署入口，不能沿用早期“只放推理”的描述。SuperMimic项目页本轮访问未列完整训练仓库，记为未确认，不作网络全域不存在断言。

## 视觉资料

四张课件本地图片已逐一view_image确认：hm_dm_strip.png（仿真角色，不是真Atlas）、hm_bm_arch.png（Actor/Critic训练架构）、hm_sonic_scale.png（不同数据/模型/计算量横轴及OOD/Repetition曲线）、sm_fig1.png（计算量与世界模型示意）。链接使用assets/mimic/；图片不作为新的实测或视频速度证据。

## 教学补充

区分BC、RL跟踪、蒸馏与姿态生成；旋转表示、动作锚与奖励锚的比较、可微模型梯度偏差、分阶段最小实验均为本报告解释/建议，没有声称来自论文的新结论或已完成的实验。