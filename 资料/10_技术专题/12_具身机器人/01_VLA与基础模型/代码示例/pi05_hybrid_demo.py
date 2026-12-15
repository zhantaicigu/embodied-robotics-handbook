"""π0.5“先说子任务、再生成连续动作”的最小教学示例。

论文模型把离散文本生成和 flow-matching action expert 放在统一模型中。本例把它们
拆成两个函数，便于初学者看清接口；它没有神经网络、图像处理或真实机器人能力。
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class Observation:
    """被极度简化的机器人观察。"""

    scene: str  # 用文字代替相机图像中的场景信息。
    robot_state: tuple[float, ...]  # 用少量数值代替真实关节/夹爪状态。


def predict_subtask(task: str, observation: Observation) -> str:
    """第一阶段：模拟自回归高层文本解码。

    输入是宽泛目标和当前观察，输出更容易执行的原子命令。真实 π0.5 会由
    VLM 根据图像 token 和文本 token 生成子任务，而不是使用字符串判断。
    """
    if "bedroom" in task and "pillow" in observation.scene:
        return "pick up the pillow"
    return "inspect the scene"


def sample_action_chunk(
    subtask: str,
    observation: Observation,
    horizon: int = 50,
) -> list[tuple[float, ...]]:
    """第二阶段：模拟 action expert 输出连续动作块。

    horizon=50 对应论文中 50 步、约 1 秒动作块的概念。真实模型从噪声经
    flow 积分得到动作；这里仅构造一条线性轨迹，不能代表机器人运动学。
    """
    direction = 0.02 if subtask.startswith("pick up") else 0.0
    return [
        tuple(
            state_value + direction * step
            for state_value in observation.robot_state
        )
        for step in range(horizon)
    ]


def infer(
    task: str,
    observation: Observation,
) -> tuple[str, list[tuple[float, ...]]]:
    """完整推理：先得到可读子任务，再以它为条件生成连续动作。"""
    subtask = predict_subtask(task, observation)
    action_chunk = sample_action_chunk(subtask, observation)
    return subtask, action_chunk


if __name__ == "__main__":
    observation = Observation(
        scene="a pillow is on the floor",
        robot_state=(0.0, 0.2),
    )
    command, actions = infer("clean the bedroom", observation)
    print("模型先生成的子任务:", command)
    print("动作块长度:", len(actions))
    print("第一个/最后一个动作:", actions[0], actions[-1])