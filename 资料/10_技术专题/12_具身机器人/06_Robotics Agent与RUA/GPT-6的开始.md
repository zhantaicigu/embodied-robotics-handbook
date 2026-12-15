强化了空间理解，工具调用，写代码，结果查看与反馈
大模型输出的是文字 

openal GPT-6  直接接上真机 9.6日
 

使用大模型思考，使用action 进行控制机器人
1.直接控制（强烈依赖与大模型，但是大模型此部分能力还很弱）
![Pasted image 20261208012141](../../../%E5%9B%BE%E7%89%87/Pasted%20image%2020261208012141.png)
![Pasted image 20261208012305](../../../%E5%9B%BE%E7%89%87/Pasted%20image%2020261208012305.png)
SOLVE 直接使用输出多个点（多个步 8个）
show harness 
![Pasted image 20261208013057](../../../%E5%9B%BE%E7%89%87/Pasted%20image%2020261208013057.png)

与上面很像的模型是ZAP的：在仿真中训练具体的动作（复杂动作，去进行拼接），并在千问27B（开源）
![Pasted image 20261208013407](../../../%E5%9B%BE%E7%89%87/Pasted%20image%2020261208013407.png)

PEAR  使用千问27，通过GRPO的方式进行强化学习训练



AURIGA 证明了原始大模型的想法是正确的，但是action能力拉低了最终的成功率
![Pasted image 20261208013907](../../../%E5%9B%BE%E7%89%87/Pasted%20image%2020261208013907.png)



2.调用技能（）
不需要自己算坐标或者处理图片（使用vla作为技能或者编写脚本）
![Pasted image 20261208014009](../../../%E5%9B%BE%E7%89%87/Pasted%20image%2020261208014009.png)
Harness VLA  大模型大脑 pai0.5 skill（2026-7）
![Pasted image 20261208014622](../../../%E5%9B%BE%E7%89%87/Pasted%20image%2020261208014622.png)

ForceHarness 设计了几种力的表达方式

![Pasted image 20261208014816](../../../%E5%9B%BE%E7%89%87/Pasted%20image%2020261208014816.png)

银河通用Hybrid 将大模型作为上层大脑+vla  （做长时序任务）（大模型作为上层+审计）

![Pasted image 20261208015042](../../../%E5%9B%BE%E7%89%87/Pasted%20image%2020261208015042.png)
![Pasted image 20261208015147](../../../%E5%9B%BE%E7%89%87/Pasted%20image%2020261208015147.png)



3写程序


![Pasted image 20261208015315](../../../%E5%9B%BE%E7%89%87/Pasted%20image%2020261208015315.png)

OPenRUA
![Pasted image 20261208015623](../../../%E5%9B%BE%E7%89%87/Pasted%20image%2020261208015623.png)


COAP 提前写好代码 冻结文件，（因为大模型每次写的代码都有所不同）
![Pasted image 20261208015900](../../../%E5%9B%BE%E7%89%87/Pasted%20image%2020261208015900.png)
![Pasted image 20261208020104](../../../%E5%9B%BE%E7%89%87/Pasted%20image%2020261208020104.png)



![Pasted image 20261208020150](../../../%E5%9B%BE%E7%89%87/Pasted%20image%2020261208020150.png)

![Pasted image 20261208020321](../../../%E5%9B%BE%E7%89%87/Pasted%20image%2020261208020321.png)


![Pasted image 20261208020605](../../../%E5%9B%BE%E7%89%87/Pasted%20image%2020261208020605.png)

## 相关入口

[具身机器人地图](../00_%E5%85%B7%E8%BA%AB%E6%9C%BA%E5%99%A8%E4%BA%BA%E5%9C%B0%E5%9B%BE.md) · [RUA 技能编排与失败恢复](RUA%E6%8A%80%E8%83%BD%E7%BC%96%E6%8E%92%E4%B8%8E%E5%A4%B1%E8%B4%A5%E6%81%A2%E5%A4%8D.md)。