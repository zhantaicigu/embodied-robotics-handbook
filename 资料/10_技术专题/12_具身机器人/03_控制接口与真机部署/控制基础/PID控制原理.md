
## 1. 总体结构

PID 的发展并不是简单的“旧方法被新方法淘汰”，而是围绕几个核心问题不断扩展：

1. 稳态误差；
2. 超调与振荡；
3. 执行器饱和；
4. 参数时变；
5. 非线性；
6. 外部扰动；
7. 多变量耦合；
8. 约束；
9. 模型不确定性；
10. 高维决策与学习。
    

可以把整个演化关系概括为：

```
经典反馈控制
│
├── P
│
├── PI
│
├── PD
│
└── PID
     │
     ├── 工程增强型 PID
     │    ├── Anti-Windup
     │    ├── 微分滤波
     │    ├── 2-DOF PID
     │    ├── Feedforward + PID
     │    └── 增量式 PID
     │
     ├── 参数调节型
     │    ├── Gain Scheduling
     │    ├── Self-Tuning PID
     │    └── Adaptive PID
     │
     ├── 智能调参型
     │    ├── Fuzzy PID
     │    ├── Neural PID
     │    ├── PSO-PID
     │    ├── GA-PID
     │    └── RL-PID
     │
     └── 抗扰型
          ├── DOB + PID
          ├── ESO + PID
          └── ADRC
```

再往后就不能简单称为“PID 的升级版”，而是进入其他控制框架：

```
PID / Classical Control
        │
        ├── State-Space Control
        │     ├── Pole Placement
        │     └── LQR
        │
        ├── Model-Based Control
        │     ├── Inverse Dynamics
        │     ├── Computed Torque
        │     └── Operational Space Control
        │
        ├── Optimization-Based Control
        │     ├── MPC
        │     ├── QP Control
        │     └── Whole-Body Control
        │
        └── Learning-Based Control
              ├── Neural Control
              ├── Imitation Learning
              ├── Reinforcement Learning
              └── VLA / WLA
```

---

# 2. P、PI、PD、PID

## 2.1 P 控制

基本形式：$u(t)=K_p e(t)$

其中：$e(t)=r(t)-y(t)$（自身的误差）

从闭环角度看，P 控制本质上是通过提高环路增益减小误差。

优点：
- 结构简单；
- 响应快；
- 实现成本低。

问题：
- 一般无法完全消除稳态误差；
- 过高的 $K_p$ 会降低稳定裕度；
- 容易引入振荡。
---
## 2.2 PI 控制

加入积分项：$u(t)=K_p e(t)+K_i\int_0^t e(\tau)d\tau$

对应传递函数：$C(s)=K_p+\frac{K_i}{s}$

积分引入原点极点，使系统对阶跃输入具有更强的稳态跟踪能力。

其核心作用是：

$e_{ss}\rightarrow 0$

但代价是：

- 相位裕度降低；
- 超调可能增加；
- 存在积分饱和问题。
---
# 3. PD 控制

PD：$u(t)=K_p e(t)+K_d\dot e(t)$

对应：$C(s)=K_p+K_d s$

D 项主要提高系统阻尼。

在机械系统中，常写成：$\tau=K_p(q_d-q)+K_d(\dot q_d-\dot q)$

这就是机器人中非常常见的：$\boxed{\text{Joint-Space PD Control}}$

对于机器人而言，$K_p$ 更接近“虚拟刚度”，$K_d$ 更接近“虚拟阻尼”。

因此：

$K_p \leftrightarrow stiffness$

$K_d \leftrightarrow damping$

这也是阻抗控制思想的基础之一。
---
# 4. 完整 PID

完整形式：$u(t)=K_p e(t)+K_i\int_0^t e(\tau)d\tau+K_d\dot e(t)$

其传递函数为：$C(s)=K_p+\frac{K_i}{s}+K_d s$

三个部分分别承担：

|项|主要功能|
|---|---|
|$P$|提高响应速度、减小当前误差|
|$I$|消除稳态误差|
|$D$|增加阻尼、预测趋势|

可以近似理解为：

$\boxed{PID = 当前误差 + 历史误差 + 误差趋势}$

---

# 5. 工程 PID

理论 PID 在实际系统中通常不会直接使用，而会加入大量工程改进。

## 5.1 微分滤波

理想微分：

$K_d s$

会显著放大高频噪声。

因此工程上通常采用：

$D(s)=K_d\frac{Ns}{1+Ns}$

或者：

$D(s)=K_d\frac{s}{\tau_f s+1}$

即：

$\boxed{\text{微分 + 低通滤波}}$

---

# 6. Anti-Windup

对于存在执行器约束的系统：$u_{\min}\leq u\leq u_{\max}$

如果输出已经饱和，但积分器继续累积：$I(t)=\int e(t)dt$

就会产生 Integral Windup。

典型解决方法包括：

### Clamping

当执行器饱和时停止积分。

### Back Calculation

通过饱和前后控制量差值修正积分器：

$\dot I=e+K_{aw}(u_{sat}-u)$

现代实际 PID 几乎都应考虑 Anti-Windup。

---

# 7. 2-DOF PID

传统 PID：$e=r-y$

设定值变化和扰动都会进入同一控制通道。

两自由度 PID 将设定值跟踪和扰动抑制分开。

例如：

$u=K_p(\beta r-y)+K_i\int(r-y)dt-K_d\dot y$

其中：$\beta$

用于控制设定值响应。

因此可以分别优化：

- Setpoint Tracking；
    
- Disturbance Rejection。
    

---

# 8. Feedforward + PID

反馈控制：$u_{fb}=PID(e)$

只能在误差产生后纠正。

如果系统模型部分已知，则可以加入前馈：$u=u_{ff}+u_{fb}$

即：$\boxed{u=u_{ff}+PID(e)}$

---

## 8.1 机器人中的典型形式

机械臂动力学：$M(q)\ddot q+C(q,\dot q)\dot q+g(q)=\tau$

最简单的**重力前馈**：

$\tau=g(q)+K_p(q_d-q)+K_d(\dot q_d-\dot q)$

这就是：$\boxed{Gravity\ Compensation + PD}$

相比纯 PD：$\tau=K_p(q_d-q)+K_d(\dot q_d-\dot q)$

其稳态误差通常会明显降低。

---

# 9. 从 PID 到 Computed Torque Control

如果进一步使用完整机器人动力学：

$\tau=M(q)v+C(q,\dot q)\dot q+g(q)$

定义：$v=\ddot q_d+K_d(\dot q_d-\dot q)+K_p(q_d-q)$

得到：$\tau=M(q)\left[\ddot q_d+K_d\dot e+K_p e\right]+C(q,\dot q)\dot q+g(q)$

这就是：$\boxed{Computed\ Torque\ Control}$

或者：$\boxed{Inverse\ Dynamics\ Control}$

其思想发生了变化：

```
PID：
误差 → 控制量

Computed Torque：
机器人模型 + 误差 → 控制量
```

控制器开始显式利用：$M(q),C(q,\dot q),g(q)$

---

# 10. Gain Scheduling

传统 PID：

$K_p,K_i,K_d=\text{constant}$

对于强非线性系统并不合理。

例如机器人不同姿态下：$M(q)$

发生明显变化。

于是可以定义：

$K_p=f(x)$

$K_d=g(x)$

例如：

$K_p=K_p(q)$

这就是 Gain Scheduling。

典型结构：

```
状态 x
  │
  ↓
Gain Scheduler
  │
  ├── Kp
  ├── Ki
  └── Kd
       │
       ↓
      PID
```

---

# 11. Adaptive PID

Gain Scheduling 通常依赖预先设计的参数表。

Adaptive PID 则在线更新：

$K_p(t),K_i(t),K_d(t)$

例如：

$K_p(k+1)=K_p(k)+\Delta K_p(k)$

整个系统可以写为：

$u_k=PID(e_k,\theta_k)$

其中：

$\theta_k=[K_p,K_i,K_d]$

参数更新律：

$\theta_{k+1}=\theta_k+f(e_k,x_k)$

因此本质是：

$\boxed{Controller + Online\ Parameter\ Adaptation}$

---

# 12. Fuzzy PID

Fuzzy PID 通常并不是用模糊控制直接替代 PID，而是：

$(e,\dot e)\rightarrow\text{Fuzzy Rule}\rightarrow(\Delta K_p,\Delta K_i,\Delta K_d)$

再更新：

$K_p'=K_p+\Delta K_p$

$K_i'=K_i+\Delta K_i$

$K_d'=K_d+\Delta K_d$

结构：

```
e, de
  │
  ↓
Fuzzy Controller
  │
  ↓
ΔKp, ΔKi, ΔKd
  │
  ↓
PID
  │
  ↓
Plant
```

可以视为一种：

$\boxed{Nonlinear\ Gain\ Scheduling}$

---

# 13. Neural PID

继续将 Fuzzy 调参器换成神经网络：

$x_t\rightarrow NN_\theta\rightarrow[K_p,K_i,K_d]$

于是：

$u_t=PID(e_t;K_p,K_i,K_d)$

优点是神经网络只负责调参，而底层 PID 仍然提供稳定控制结构。

这属于：

$\boxed{Learning-Augmented\ Control}$

而不是完全端到端神经控制。

---

# 14. PSO / GA 优化 PID

另一条路线不是在线调节，而是离线优化。

例如定义性能指标：

$J=w_1\int |e(t)|dt+w_2\int e^2(t)dt+w_3t_s+w_4M_p+w_5\int u^2(t)dt$

求：

$K_p^*,K_i^*,K_d^*= \arg \min J$

优化器可以是：

```
GA
PSO
CMA-ES
Bayesian Optimization
Gradient-based Optimization
```

因此：

$\boxed{\text{优化算法负责调参数，PID负责控制}}$

---

# 15. DOB + PID

PID 对扰动的处理是：

```
扰动出现
    ↓
系统偏离
    ↓
形成误差
    ↓
PID纠正
```

这是一种间接抗扰。

Disturbance Observer 则尝试直接估计：

$d(t)$

设：

$y=G(s)(u+d)$

通过名义模型：

$G_n(s)$

估计扰动：

$\hat d$

控制量改为：

$u=u_{PID}-\hat d$

于是：

```
PID：
error → correction

DOB：
disturbance → estimate → compensation
```

---

# 16. ESO 与 ADRC

ADRC 的核心思想是把所有未知项统一看成“总扰动”。

例如：

$\ddot y=f(y,\dot y,t)+bu+d(t)$

定义总扰动：

$F=f(y,\dot y,t)+d(t)$

得到：

$\ddot y=F+bu$

利用 Extended State Observer：

$\hat F$

估计总扰动。

控制器：

$u=\frac{u_0-\hat F}{b}$

因此 ADRC 的思想可以概括为：

$\boxed{\text{未知动力学 + 外扰}\rightarrow\text{统一估计}\rightarrow\text{实时补偿}}$

---

# 17. PID 到 LQR

当控制系统从 SISO 扩展到 MIMO：

$\dot x=Ax+Bu$

传统多个独立 PID 往往无法处理变量耦合。

LQR 定义性能指标：

$J=\int_0^\infty(x^TQx+u^TRu)dt$

得到控制律：

$u=-Kx$

其中：

$K=R^{-1}B^TP$

而 $P$ 来自 Riccati 方程。

PID 与 LQR 的一个本质区别：

```
PID：
基于输入输出误差

LQR：
基于整个状态空间
```

---

# 18. PID 到 MPC

MPC 进一步加入预测模型和显式约束。

系统：

$x_{k+1}=Ax_k+Bu_k$

在预测窗口 $N$ 内求解：

$\min\sum_{k=0}^{N-1}\left(|x_k-x_k^d|_Q^2+|u_k|_R^2\right)$

约束：

$x_{\min}\leq x_k\leq x_{\max}$

$u_{\min}\leq u_k\leq u_{\max}$

因此 MPC 的核心优势不是简单“控制更准”，而是：

$\boxed{Prediction + Optimization + Constraints}$

这对机器人尤其重要，因为机器人天然存在：

- 关节限位；
    
- 速度限制；
    
- 力矩限制；
    
- 碰撞限制；
    
- 平衡约束；
    
- 接触约束。
    

---

# 19. 从 PID 到阻抗控制

机器人不一定只要求：

$q\rightarrow q_d$

还可能要求机器人与环境发生柔顺交互。

阻抗控制定义期望关系：

$M_d\ddot e+D_d\dot e+K_d e=F_{ext}$

其中：

$e=x_d-x$

机器人表现得像一个：

```
Mass
+
Spring
+
Damper
```

因此阻抗控制可以看成：

$\boxed{\text{从“控制位置”升级为“控制机械关系”}}$

---

# 20. Operational Space Control

普通关节 PD：

$q_d-q$

是在关节空间控制。

但机器人任务通常定义在末端空间：

$x=\begin{bmatrix}p\R\end{bmatrix}$

于是考虑：

$e_x=x_d-x$

Operational Space Control：

$F=K_p e_x+K_d\dot e_x$

通过 Jacobian：

$\tau=J^TF$

更完整的形式还包括任务空间惯量：

$\Lambda=(JM^{-1}J^T)^{-1}$

最终：

$\tau=J^T\left[\Lambda\ddot x_d+K_d\dot e+K_p e\right]+\text{dynamic compensation}$

---

# 21. Whole-Body Control

对于 G1 这类 humanoid：

$n\approx29+$

同时存在多个任务：

```
双脚接触
身体平衡
CoM
Torso
左手
右手
Head
Joint Limit
Self Collision
```

已经无法用简单 PID 独立处理。

WBC 通常写成优化问题：

$\min_{\ddot q,\tau,\lambda}\sum_i w_i|J_i\ddot q+\dot J_i\dot q-\ddot x_i^d|^2$

subject to：

$M(q)\ddot q+h(q,\dot q)=S^T\tau+J_c^T\lambda$

以及：

$q_{\min}\leq q\leq q_{\max}$

$\dot q_{\min}\leq\dot q\leq\dot q_{\max}$

$\tau_{\min}\leq\tau\leq\tau_{\max}$

$\lambda\in\text{friction cone}$

这已经属于：

$\boxed{Optimization-Based\ Whole-Body\ Control}$

---

# 22. RL 与 PID 的关系

强化学习并不一定取代 PID。

存在多种架构。

## 架构一：RL 直接输出力矩

$s_t\rightarrow\pi_\theta\rightarrow\tau_t$

即：

$\boxed{RL\rightarrow Torque}$

这是最直接的端到端控制。

---

## 架构二：RL 输出 Joint Target

更常见：

$s_t\rightarrow\pi_\theta\rightarrow q_d$

底层：

$\tau=K_p(q_d-q)-K_d\dot q$

即：

$\boxed{RL\rightarrow q_d\rightarrow PD\rightarrow Motor}$

---

## 架构三：RL 调 PID

$s_t\rightarrow\pi_\theta\rightarrow(K_p,K_d)$

再：

$\tau=K_p(q_d-q)+K_d(\dot q_d-\dot q)$

这就是：

$\boxed{RL\text{-}tuned\ PD/PID}$

---

# 23. VLA / WLA 与 PID 的关系

VLA/WLA 并不是传统意义上的底层控制器。

VLA 更接近：

$\text{Observation}+\text{Language}\rightarrow\text{Action Representation}$

例如：

$A_t=[\Delta x_L,R_L,g_L,\Delta x_R,R_R,g_R,\dots]$

然后需要经过机器人控制链：

```
VLA / WLA
    │
    ↓
Action
    │
    ↓
Action Adapter
    │
    ↓
EE / TCP Target
    │
    ↓
IK / WBC
    │
    ↓
Joint Target
    │
    ↓
PD / Impedance
    │
    ↓
Torque
    │
    ↓
Motor
```

因此：

$\boxed{VLA\text{不会让}PID\text{消失}}$

相反，很多情况下：

$\boxed{VLA\text{处于控制系统上层，}PID/PD\text{处于最底层}}$

---

# 24. 现代人形机器人的典型控制层级

一个比较典型的人形机器人系统：

```
────────────────────────────────────
Task Level
────────────────────────────────────

Language
Vision
Task Instruction

        ↓

VLA / WLA / Planner

        ↓

Task Space Action

        ↓

────────────────────────────────────
Motion Level
────────────────────────────────────

Action Adapter

        ↓

EE / TCP Target

        ↓

IK
Trajectory Optimization
MPC
WBC

        ↓

Joint Target

        ↓

────────────────────────────────────
Control Level
────────────────────────────────────

PD
Impedance
Torque Control
Gravity Compensation

        ↓

Motor Driver

        ↓

────────────────────────────────────
Physical Robot
────────────────────────────────────
```

---

# 25. 对 G1 + WLA 最重要的控制链

对于 G1 + Dex1 + WLA，可以重点理解：

$\boxed{WLA\rightarrow Action\rightarrow EE/TCP\rightarrow IK/WBC\rightarrow q_d\rightarrow PD+GravityCompensation\rightarrow G1}$

展开：

```
UnifoLM-WLA
        │
        ↓
54-D Action
        │
        ↓
Action-to-Robot Adapter
        │
        ↓
Frame / TCP Conversion
        │
        ↓
Desired Left / Right EE Pose
        │
        ↓
IK / WBC
        │
        ↓
q_des
        │
        ↓
PD + Gravity Compensation
        │
        ↓
τ
        │
        ↓
G1 Motor
```

---

# 26. PID 在整个机器人控制体系中的位置

可以把整个发展过程理解成四个阶段。

## 第一阶段：误差反馈

$e\rightarrow PID\rightarrow u$

核心问题：

$\boxed{\text{如何把误差压下去}}$

---

## 第二阶段：模型控制

$x_d+Model\rightarrow Controller\rightarrow u$

包括：

```
Computed Torque
LQR
Impedance
Operational Space Control
```

核心问题：

$\boxed{\text{如何利用机器人动力学}}$

---

## 第三阶段：约束优化

$State+Model+Constraint+Task\rightarrow Optimization\rightarrow u$

包括：

```
MPC
QP
WBC
Trajectory Optimization
```

核心问题：

$\boxed{\text{如何同时满足多个任务和约束}}$

---

## 第四阶段：学习控制

$Observation\rightarrow Policy\rightarrow Action$

包括：

```
Imitation Learning
RL
VLA
WLA
```

核心问题变为：

$\boxed{\text{动作本身应该是什么}}$

而不是单纯：

$\boxed{\text{如何把目标跟踪好}}$

---

# 27. 最值得掌握的一条“进化主线”

对于自动化背景、准备转机器人/VLA，建议重点掌握：

```
PID
 ↓
PD Joint Control
 ↓
Feedforward + PD
 ↓
Gravity Compensation
 ↓
Robot Dynamics
 ↓
Computed Torque
 ↓
Impedance Control
 ↓
Jacobian
 ↓
IK
 ↓
Operational Space Control
 ↓
LQR
 ↓
QP
 ↓
MPC
 ↓
Whole-Body Control
 ↓
Reinforcement Learning
 ↓
VLA / WLA
```

但需要特别注意：

这并不是严格的替代关系。

真正的人形机器人通常是：

```
VLA
 ↓
Planner
 ↓
WBC / MPC
 ↓
PD / Impedance
 ↓
Motor
```

多个时代的控制方法会同时存在。

---

# 28. 一句话总结

PID 的“进化”本质上经历了：

$\boxed{\text{反馈误差控制}\rightarrow\text{参数自适应}\rightarrow\text{扰动估计}\rightarrow\text{模型控制}\rightarrow\text{约束优化}\rightarrow\text{学习决策}}$

对于现代人形机器人：

$\boxed{PID\text{没有消失，而是从“整个控制器”逐渐变成了“底层执行控制器”}}$

而：

$\boxed{WBC/MPC\text{负责约束与全身协调}}$

$\boxed{RL/VLA/WLA\text{负责更高层的动作决策}}$

最终形成：

$\boxed{VLA/WLA\rightarrow WBC/MPC/IK\rightarrow PD/Impedance\rightarrow Motor}$

这就是从传统自动控制到现代具身智能控制的一条非常典型的技术演化路线。