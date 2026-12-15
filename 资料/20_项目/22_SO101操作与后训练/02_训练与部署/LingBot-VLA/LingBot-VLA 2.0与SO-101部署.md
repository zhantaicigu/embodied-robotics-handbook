# LingBot-VLA 2.0 与 SO-101 部署

[SO-101 项目](../../00_%E9%A1%B9%E7%9B%AE%E9%A6%96%E9%A1%B5.md) · [SO-101 实践附录](../14_SO101%E5%AE%9E%E8%B7%B5%E9%99%84%E5%BD%95.md) · [部署与排错](../../../../10_%E6%8A%80%E6%9C%AF%E4%B8%93%E9%A2%98/12_%E5%85%B7%E8%BA%AB%E6%9C%BA%E5%99%A8%E4%BA%BA/03_%E6%8E%A7%E5%88%B6%E6%8E%A5%E5%8F%A3%E4%B8%8E%E7%9C%9F%E6%9C%BA%E9%83%A8%E7%BD%B2/%E6%8E%A7%E5%88%B6%E6%8E%A5%E5%8F%A3%E4%B8%8E%E7%9C%9F%E6%9C%BA%E9%83%A8%E7%BD%B2%E7%B4%A2%E5%BC%95.md)

此页用于登记实际 v2 配置。开始前核对官方仓库、权重、本体映射和相机布局，再记录数据版本、动作尺度与归一化、推理入口及运行证据。

| 项目 | 来源或待记录项 |
|---|---|
| v2 仓库与原文 | [Robbyant/lingbot-vla-v2](https://github.com/Robbyant/lingbot-vla-v2) · [v2 原论文](https://arxiv.org/abs/2607.06403) |
| 权重与配置 | 记录实际 checkpoint、代码 commit、Robot Config 和选择依据 |
| 数据与输入输出 | 对照 [数据计划](../../01_%E4%BB%BB%E5%8A%A1%E4%B8%8E%E6%95%B0%E6%8D%AE/SO101_%E5%8D%95%E8%87%82%E5%85%AC%E5%BC%80%E6%95%B0%E6%8D%AE%E9%9B%86%E4%B8%8B%E8%BD%BD%E4%B8%8E%E8%AE%AD%E7%BB%83%E8%AE%A1%E5%88%92%E4%B9%A6.md)，保存相机、本体状态、动作与夹爪的映射 |
| 验证进度 | 实际运行后填写 [实验记录](../../../../../%E8%AF%B4%E6%98%8E.html#privacy) |

[LingBot-VLA 1.x 历史部署配方](../../../../../%E8%AF%B4%E6%98%8E.html#privacy)包含旧仓、4B 权重与特定双臂案例，适用于追溯那套配方。
