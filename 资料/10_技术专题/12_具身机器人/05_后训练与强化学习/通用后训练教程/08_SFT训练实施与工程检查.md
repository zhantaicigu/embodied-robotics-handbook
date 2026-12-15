# 08｜SFT 训练实施与工程检查

## 1. 训练前准备

训练开始前固定：

- 仓库 commit；
- Python、PyTorch、CUDA 和依赖版本；
- 模型 Checkpoint；
- 数据集版本；
- Robot Config；
- Camera Config；
- Normalization Stats；
- 训练配置；
- 评估集与评估脚本。

建议把每次实验放在独立输出目录，不覆盖历史 Checkpoint 和日志。

## 2. 推荐执行顺序

``` text
环境与依赖核验
      ↓
数据可读取性检查
      ↓
Robot Config / Camera Config 核验
      ↓
Normalization Stats 核验
      ↓
模型加载与输入输出 Shape 检查
      ↓
短程 Smoke Test
      ↓
正式训练
      ↓
Checkpoint 评估
      ↓
选定模型并进行闭环测试
```

## 3. Smoke Test 检查项

烟测的目的不是证明模型性能，而是证明训练链路正确。

- 数据集可以被加载；
- 图像、语言、State 和 Action 字段正确；
- 特征维度和顺序正确；
- Canonical 映射和 mask 正确；
- 前向计算成功；
- Loss 有限且符合预期；
- 反向传播成功；
- 梯度存在且有限；
- 预期可训练参数确实更新；
- 冻结参数没有意外更新；
- Optimizer 和 Scheduler 正常；
- Checkpoint 可以保存并重新加载；
- 训练恢复后状态与预期一致。

烟测步数按工程预算决定。200 步只是某个项目可能采用的检查预算，不是通用标准。

## 4. 正式训练监控

建议记录：

| 指标                      | 目的                     |
|---------------------------|--------------------------|
| Train Loss                | 训练拟合趋势             |
| Validation Loss           | 验证集表现               |
| Action / Flow Loss        | 动作生成目标变化         |
| Auxiliary Loss            | 深度、未来视频等辅助目标 |
| Learning Rate             | 优化过程                 |
| Gradient Norm             | 梯度稳定性               |
| 参数更新统计              | 检查可训练参数           |
| GPU 显存和利用率          | 资源使用                 |
| Step Time / Throughput    | 训练效率                 |
| Data Loading Time         | 数据瓶颈                 |
| MoE Router 指标（适用时） | 专家路由和负载情况       |

训练 Loss 下降而 Validation Loss 上升，可能表示过拟合或数据分布不一致。训练 Loss 不下降，也可能来自数据映射、数值稳定性或优化配置问题，不能只靠盲目增加步数解决。

## 5. Checkpoint 与断点恢复

完整恢复通常需要考虑：

- Model Weights；
- Optimizer State；
- Scheduler State；
- Global Step；
- AMP / Mixed Precision 状态（如适用）；
- RNG State；
- Sampler 或数据读取位置（若要求严格复现）。

仅恢复模型权重不等于完整恢复训练状态。

## 6. LingBot-VLA 2.0 工程入口

官方仓库当前公开的后训练示例使用 `tasks/vla/train_lingbotvla.py`，通过训练配置指定模型、数据、Robot Config、统计量和训练参数。典型调用形式如下，路径和参数需替换为当前环境中的真实值：

``` bash
bash train.sh tasks/vla/train_lingbotvla.py \
  ./configs/vla/real_robot/real_robot.yaml \
  --data.train_path /path/to/dataset_or_list \
  --data.data_name multi \
  --data.norm_stats_file /path/to/norm_stats.json \
  --train.output_dir /path/to/output
```

这只是命令结构示意，不是可直接运行的完整配置。单数据集和多数据集的 `data_name`、`train_path` 使用方式不同；具体以仓库当前 `Training_Config.md` 和数据构建 README 为准。

## 7. 正式训练结束后的交付物

- 最终配置文件；
- 代码 commit；
- 数据和统计量版本；
- 训练日志；
- Checkpoint；
- 训练曲线；
- Smoke Test 报告；
- 恢复训练记录；
- 离线评估结果；
- 闭环评估结果；
- 实验结论和限制。