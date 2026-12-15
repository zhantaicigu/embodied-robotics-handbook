# 可修改的采集与验收模板

这些文件是本报告设计的项目参考，不是任何企业内规或标准官方表单。example均为合成示例，null表示未确定；不得当成已标定、已采集或已验收的实测值。

1. 填task_card和collection_plan，冻结目标、起点分布、用途和角色。
2. 按真实台架完成schema/动作/钟域/校准映射，设置quality_policy的项目阈值。
3. 为每条episode生成manifest和来源谱系，维护split_registry。
4. 用acceptance_protocol记录数据、训练、独立任务与工艺验证；failure_taxonomy支持明确返工。
5. dataset_card保留实际检查范围、未知项与版本限制。

## 运行有限的清单检查

安装依赖后，从templates目录运行：

```powershell
python -m pip install -r requirements.txt
python validate_episode_manifest.py episode_manifest.example.json --base-dir . --split-registry split_registry.example.json
```

该合成例子应通过有限结构/哈希/时间范围检查，但release_ready为false；这正是预期结果。加--require-release-ready时应因示例/待审/阈值未冻结而返回不通过。真实项目须替换示例值和真实工件，不能删除检查来获得“放行”。

范围：JSON Schema、清单时间区间、引用文件路径/字节/SHA-256和显式split组冲突。它不解析LeRobot/RLDS/媒体、不查内容近重复、不验证真实动作/标定/时钟、不代替人审/任务测试或权利审阅；不是官方数据集validator。