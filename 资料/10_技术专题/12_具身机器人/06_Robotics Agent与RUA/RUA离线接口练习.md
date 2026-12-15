# 离线接口练习

本练习只用Python标准库，演示请求身份、状态版本、任务验证与取消确认。没有机器人SDK、VLA、LLM、网络请求或真实运动；不用于比较Agent与VLA性能。

在同级的「离线练习材料」目录运行：

```powershell
python interface_demo.py
```

程序输出六个场景的检查结果，并保存`demo_results.json`。场景中的移动是一个整数变量变化，不是物理仿真。断言只检验教学接口约定，没有证明真机可用性。

| 场景 | 应看到什么 |
|---|---|
| 重复请求 | 同一ID和相同参数只更新一次状态 |
| ID冲突 | 同ID不同参数被拒绝，而非当新动作 |
| 过期观察 | 旧版本观察不能生成下一次执行 |
| 命令完成 | completed仍不能证明物体已夹住 |
| 取消确认 | cancel_requested时仍不允许发下一个动作 |
| 坐标算术 | 在示意同轴平移下转换点，不代表真实标定 |

练习：先猜输出，再读代码；然后考虑进程重启后内存中的去重表丢失、多个客户端同时写状态、传感器时钟不同的情况。这些能力没有在这个最小示例实现，真实系统需要相应协议。

实验模板：

- [experiment_config.example.json](%E7%A6%BB%E7%BA%BF%E7%BB%83%E4%B9%A0%E6%9D%90%E6%96%99/experiment_config.example.json)：三基线共享条件与冻结记录，字段为空时需按设备填写。
- [episode_record.example.json](%E7%A6%BB%E7%BA%BF%E7%BB%83%E4%B9%A0%E6%9D%90%E6%96%99/episode_record.example.json)：事件与独立评估格式，示意episode不含真实结果。

返回[系统基础](RUA%E7%B3%BB%E7%BB%9F%E5%9F%BA%E7%A1%80%E4%B8%8ERL%E8%A1%94%E6%8E%A5.md)与[最小实验方案](RUA%E6%9C%80%E5%B0%8F%E5%AE%9E%E9%AA%8C%E6%96%B9%E6%A1%88.md)。

练习程序：[interface_demo.py](%E7%A6%BB%E7%BA%BF%E7%BB%83%E4%B9%A0%E6%9D%90%E6%96%99/interface_demo.py)。