"""RECAP 中 advantage conditioning 的数据准备教学示例。

本例演示 reward、return、value 与 advantage 的关系。它不实现论文中的分布式
价值函数、flow likelihood、CFG、离线 RL 预训练或机器人数据采集。
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class Transition:
    """轨迹中的一个时间步。"""

    observation: str  # 当前观察；教学版用文字表示。
    action: str  # 实际采取的动作。
    reward: float  # 环境/评分器在该步给出的奖励。
    value: float  # 当前价值模型对未来累计回报的预测。


def discounted_returns(rewards: list[float], gamma: float = 0.99) -> list[float]:
    """从后向前计算折扣累计回报 G_t。

    gamma 接近 1 时更重视长远奖励；较小时更重视立即奖励。机器人长任务中，
    最终成功奖励要传回早期动作，因此 credit assignment 是核心难点。
    """
    returns = [0.0] * len(rewards)
    running_return = 0.0
    for index in range(len(rewards) - 1, -1, -1):
        running_return = rewards[index] + gamma * running_return
        returns[index] = running_return
    return returns


def annotate_advantage(trajectory: list[Transition]) -> list[dict[str, object]]:
    """给每个动作附加 advantage 条件。

    教学近似采用 A_t = G_t - V(s_t)。A>0 表示结果比价值模型原先预期更好，
    A<0 表示更差。RECAP 的思想是保留两种数据，但明确告诉策略其质量。
    """
    returns = discounted_returns([step.reward for step in trajectory])
    annotated_rows: list[dict[str, object]] = []

    for step, target_return in zip(trajectory, returns):
        advantage = target_return - step.value
        annotated_rows.append(
            {
                "observation": step.observation,
                "action": step.action,
                "advantage": advantage,
                # 真实模型可使用更细的连续/分布条件，这里只分成高低两类。
                "condition": (
                    "high_advantage" if advantage > 0.0 else "low_advantage"
                ),
            }
        )
    return annotated_rows


if __name__ == "__main__":
    # 一条最终成功的叠衣轨迹：中间奖励少，主要奖励在最后出现。
    episode = [
        Transition("shirt flat", "fold left", 0.0, 0.20),
        Transition("left folded", "fold right", 0.1, 0.35),
        Transition("shirt folded collar-up", "stack", 1.0, 0.60),
    ]

    # 输出可视为策略训练数据中额外增加的质量/优势标签。
    for row in annotate_advantage(episode):
        print(row)