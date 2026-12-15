---
aliases:
  - G1关节与WLA动作映射
---

# WLA 与 G1 动作映射

## 部署速查

以下以 **UnifoLM-WLA-1.0 与 29 DoF G1** 为例。54 维是统一动作布局，60 维是统一状态布局。对 G1 + Dex1，应以该版本的数据配置和客户端的有效槽位为准。通用槽位包含其他末端执行器或全身控制配置可用的字段。[宇树动作与状态规范](https://github.com/unitreerobotics/unifolm-wla/blob/main/docs/robot_action_state_processing.md) · [动作专家与客户端说明](https://github.com/unitreerobotics/unifolm-wla/blob/main/docs/train_action_expert_en.md)

| 统一动作槽位，左闭右开 | 含义与参考量 | 接到哪一层 |
| --- | --- | --- |
| `[0:6]` 左末端、`[13:19]` 右末端 | 当前末端坐标系下的相对 xyz 和旋转向量。核对长度单位、TCP 和旋转弧度约定 | 通过 Action Adapter 解释位姿，再进入 IK 或全身控制 |
| `[6:7]`、`[19:20]` 夹爪；`[7:13]`、`[20:26]` 灵巧手 | 两套独立控制语义。按末端执行器型号和有效掩码选用 | 对应夹爪或灵巧手控制接口 |
| `[26:29]` 腰；`[29:32]` 躯干 | 三个动作分量各自按原始关节语义、单位和顺序核对 | 对应身体控制分支 |
| `[32:35]` 底盘速度；`[35:41]` 相对位姿；`[41:42]` 高度 | 速度、相对变换和高度命令对应不同接口，需核对使用的坐标系及是否启用 | 底盘或全身控制器 |
| `[42:48]` 左腿、`[48:54]` 右腿 | 每侧顺序为髋 pitch/roll/yaw、膝、踝 pitch/roll。状态槽位另查，状态的 `[48:54]` 对应左腿 | 腿部动作适配器，再对照实际关节顺序 |

相同长度或相同下标可能代表不同物理量。数据集/策略索引、URDF 序号、USD 运行时编号和 SDK 电机编号分别读取，再用语义关节名关联。软件版本、机器人配置、TCP、正方向、上下限与单位一并留在记录中。

## 关节映射记录模板

原关节练习中的表格整理如下。索引在对应配置上读取，离线核对每个字段的含义。

| 语义名称 | 模型数据槽位或转换 | URDF 名称与序号 | USD 运行时 | SDK 索引 | 正方向及限位 | 单位 |
| --- | --- | --- | --- | --- | --- | --- |
| left_hip_pitch | 查左腿动作字段 | 待读取 | 待读取 | 待核对 | 待核对 | 核对角度单位 |
| left_hip_roll | 查左腿动作字段 | 待读取 | 待读取 | 待核对 | 待核对 | 核对角度单位 |
| waist_yaw | 查腰部动作字段 | 待读取 | 待读取 | 待核对 | 待核对 | 核对角度单位 |
| right_shoulder_pitch | 末端目标由 IK/WBC 转成关节目标 | 待读取 | 待读取 | 待核对 | 待核对 | 核对角度单位 |
| right_wrist_yaw | 末端目标由 IK/WBC 转成关节目标 | 待读取 | 待读取 | 待核对 | 待核对 | 核对角度单位 |

在仿真加载实际资产后，枚举 `robot.joint_names` 核对运行时名称和索引。对模型动作先建立槽位到控制语义的映射，关节目标生成后再按名称映射到仿真和 SDK。具体伪代码见同页「22. 四套索引系统必须分开」。

## 原动作映射详解

首先必须区分两个完全不同的概念：

> **G1 的 29 DoF 描述的是机器人的机械自由度，而 WLA 的 54维描述的是模型统一动作空间。**

因此：  $A_{\text{WLA}} \in \mathbb{R}^{54}$

并不等于：$q_{\text{G1}} \in \mathbb{R}^{29}$



更不能简单认为：

```
q_target = action[:29]
```

WLA 的 54维动作需要经过：

```
WLA 54D Action
      ↓
动作语义解析
      ↓
EE / 腰 / 腿 / Base / Gripper
      ↓
IK / WBC / Action Adapter
      ↓
G1 29DoF Joint Target
      +
Dex1 Gripper Command
```

因此真正的关系是：

$$  
A_{\text{WLA}}  
\rightarrow  
\text{Action Adapter}  
\rightarrow  
q_{\text{G1}}  
$$

---

# 2. G1 的 29自由度是什么

G1 29DoF 身体结构可以表示为：

| 身体部分     | 左侧  | 右侧  | 合计     |
| -------- | --- | --- | ------ |
| 腿        | 6   | 6   | 12     |
| 腰        | -   | -   | 3      |
| 手臂       | 7   | 7   | 14     |
| **身体总计** | -   | -   | **29** |

因此：

$$ 12_{\text{legs}} +  3_{\text{waist}}  +  14_{\text{arms}}$$
$$

也就是说：

[  
q_{\text{legs}},  
q_{\text{waist}},  
q_{\text{arms}}  
]  
$$

其中：

$$  
q_{\text{G1}}\in\mathbb{R}^{29}  
$$

注意：

> **这29个自由度不包含 Dex1 双夹爪。**

如果机器人安装了 Dex1，则完整机器人系统应该理解为：

```
G1身体29DoF
      +
左Dex1
      +
右Dex1
```

WLA 本质上使用的是：

> **Hybrid Action Space，混合动作空间。**

可以概念性表示为：$A_{\text{EE}},  A_{\text{hand}},  A_{\text{waist}},  A_{\text{base}},  A_{\text{leg}}$

$$

而不是：

[  
q_1,q_2,\ldots,q_{54}  
]  
$$

---

# 4. WLA 54维动作空间组成

WLA 的统一动作空间可以分成下面这些部分：

| WLA槽位         | 维数    | 动作语义         |
| ------------- | ----- | ------------ |
| `[0:6]`       | 6     | 左末端执行器 EE 动作 |
| `[6:7]`       | 1     | 左夹爪          |
| `[7:13]`      | 6     | 左灵巧手动作       |
| `[13:19]`     | 6     | 右末端执行器 EE 动作 |
| `[19:20]`     | 1     | 右夹爪          |
| `[20:26]`     | 6     | 右灵巧手动作       |
| `[26:29]`     | 3     | 腰部动作         |
| `[29:32]`     | 3     | 躯干动作         |
| `[32:34]`     | 2     | Base 平移速度    |
| `[34:35]`     | 1     | Base 旋转速度    |
| `[35:41]`     | 6     | Base 相对位姿    |
| `[41:42]`     | 1     | 身体高度         |
| **`[42:48]`** | **6** | **左腿**       |
| **`[48:54]`** | **6** | **右腿**       |

维数总计：
$$6+1+6  
+6+1+6  
+3+3  
+2+1+6+1  
+6+6  $$
因此：$\dim(A_{\text{WLA}})=54$ 


---

# 5. 最重要的区别：WLA没有直接输出14个手臂关节

G1 双臂实际一共有：

$$  
7+7=14  
$$

个身体关节。

也就是说：

  
$q_{\text{arms}}\in\mathbb{R}^{14}$ 


但是 WLA 并没有使用14维：

```
left_shoulder_pitch
left_shoulder_roll
left_shoulder_yaw
left_elbow
left_wrist_roll
left_wrist_pitch
left_wrist_yaw

right_shoulder_pitch
...
```

这种方式直接输出手臂关节角。

WLA 使用的是：

```
左末端 EE：6维

右末端 EE：6维
```

所以：

$$  
A_{\text{arms}}  
\in  
\mathbb{R}^{12}  
$$

其中：
$A_L^{EE}\in\mathbb{R}^{6}A_R^{EE}\in\mathbb{R}^{6}$

这12维描述的是：

> **左右手臂应该怎么运动。**

而不是：

> **左右肩、肘、腕分别应该转多少角度。**

---

# 6. 单手6维 EE 动作是什么

一个完整刚体末端位姿有：

- 3维位置；
- 3维姿态。

因此单个末端执行器的任务空间可以写为：

$$[  
\Delta x,  
\Delta y,  
\Delta z,  
r_x,  
r_y,  
r_z  
] $$ 
$$

其中：

- $\Delta x$：X方向位移；
    
- $\Delta y$：Y方向位移；
    
- $\Delta z$：Z方向位移；
    
- $r_x,r_y,r_z$：旋转表示。
    

因此：

$$  
\dim(A_{EE})=6  
$$

左右双手：

$$  
6+6=12  


所以 WLA 用12维描述双手任务空间运动。

---

# 7. 为什么6维 EE 可以控制7个手臂关节

这是 G1 手臂具有冗余自由度造成的。

单条 G1 手臂：

$$  
$q_{\text{arm}}\in\mathbb{R}^{7}$  
$$

但是手的空间位姿只有6维：

$T_{EE}\in SE(3)$ 


 

因此：$7_{\text{joint DoF}}$
$6_{\text{task DoF}}$ 


这意味着：

> 对于同一个手掌位置和姿态，可能存在多组不同的肩、肘、腕关节组合。

例如，手掌保持完全相同的位置：

```
手的位置不变
手的朝向不变
```

但是肘部可以：

```
稍微抬高
稍微降低
稍微向外
稍微向内
```

仍然可以保持相同 EE 位姿。

因此 WLA 只需要告诉机器人：

```
手到哪里
手朝哪里
```

具体：

```
肩怎么转
肘怎么转
腕怎么转
```

由 IK ( Inverse Kinematics 逆运动学)或 WBC ( Whole-Body Control 全身控制)决定。

---

# 8. WLA 双手12维如何变成 G1 双臂14维

WLA 输出左手动作：

$$
\Delta x_L,  
\Delta y_L,  
\Delta z_L,  
r_{x,L},  
r_{y,L},  
r_{z,L}   
$$
$$

右手：

[  
\Delta x_R,  
\Delta y_R,  
\Delta z_R,  
r_{x,R},  
r_{y,R},  
r_{z,R}  
]  
$$

假设当前左手末端位姿为：

$$  
T_{L,t}  
$$

根据 WLA 动作构造相对变换：

$f(A_L^{EE})$  
$$

目标 EE 位姿：

T_{L,t}  
\Delta T_L  
$$

然后送入 IK：

$IK(T_L^{*})$  
$$

得到：

$$  
$q_L^{*}\in\mathbb{R}^{7}$
$$

右手同理：

T_{R,t}  
\Delta T_R  
$$

$IK(T_R^{*})$
$$

其中：

$$  
$q_R^{*}\in\mathbb{R}^{7}$
$$

因此：

$$  
$12D_{\text{EE}}\rightarrow14D_{\text{arm joints}}$ 


实际过程是：

```
WLA双EE 12维
      ↓
恢复左右目标EE位姿
      ↓
IK / WBC
      ↓
左臂7关节
+
右臂7关节
      ↓
14维双臂关节目标
```

---

# 9. 这就是为什么 TCP（Tool Center Point，工具中心点） 和 EE Frame（ End-Effector Frame，末端执行器坐标系） 极其重要

WLA 输出的是末端执行器动作。

问题是：

> **“末端执行器”到底指机器人上的哪个坐标系？**

可能存在：

```
right_wrist_yaw_link

right_wrist_roll_link

hand_base_link

gripper_base

gripper_tip

grasp_center

virtual_EE

TCP
```

假设 WLA 的训练数据把：

```
gripper_base
```

当成 EE。

但是你在 Isaac Sim 中把：

```
right_wrist_yaw_link
```

当成 EE。

那么 WLA 即使预测完全正确：
  
$A_{\text{WLA}} = A_{\text{correct}}$  

执行仍然可能错误。

因为实际上执行的是：

  
$T_{\text{wrong EE}} \neq  T_{\text{training EE}}$  


执行链会变成：

```
正确WLA动作
      ↓
错误EE坐标系解释
      ↓
错误TCP Target
      ↓
IK成功
      ↓
机器人成功执行
      ↓
但夹爪到错位置
```

因此：

> **IK成功并不代表 VLA → Robot 映射正确。**

这也是 Action Adapter 必须解决的问题。

---

# 10. WLA腿部与手臂的表示方式不同

WLA 对手臂使用：

```
EE Task Space
```

而对腿部则提供了12维腿部动作槽位。

左腿：

```
A[42:48]
```

右腿：

```
A[48:54]
```

每条腿6维。

G1 单腿也是6DoF：

```
hip_pitch
hip_roll
hip_yaw
knee
ankle_pitch
ankle_roll
```

因此：

$$  
A_L^{leg}\in\mathbb{R}^{6}  
$$

$$  
A_R^{leg}\in\mathbb{R}^{6}  
$$

双腿：

$$  
A_{\text{legs}}  
\in  
\mathbb{R}^{12}  
$$

这里和 G1 的：

$$  
q_{\text{legs}}  
\in  
\mathbb{R}^{12}  
$$

在维数上恰好一致。

但是要注意：

> **维数一样，不代表索引顺序必然一样，也不代表控制语义一定是绝对关节角。**

仍然必须确认：

```
WLA数据槽位
      ↓
语义关节名称
      ↓
USD runtime index （USD 运行时索引）
      ↓
SDK motor index  （SDK 电机索引）
```

---

# 11. 腰部3维与 G1 腰部3DoF

WLA 中：

```
A[26:29]
```

对应腰部动作。

也就是：

$$  
A_{\text{waist}}\in\mathbb{R}^{3}  
$$

G1 29DoF 身体也有：

$$  
q_{\text{waist}}\in\mathbb{R}^{3}  
$$

通常对应：

```
waist_yaw
waist_roll
waist_pitch
```

因此在结构上：
$$  
3D_{\text{WLA waist}}  
\rightarrow  
3DoF_{\text{G1 waist}}  
$$

相对比较直接。

但是仍然要确认：

- 是绝对角度；
    
- 是增量角度；
    
- 是速度；
    
- 还是其他控制目标。
    

不能仅凭维数判断。

---

# 12. Base Command 并不是机器人额外的电机

WLA 中还存在：

```
A[32:34]
```

表示 Base 平移运动。

以及：

```
A[34:35]
```

表示 Base 旋转运动。

可以写为：

$$[  
v_x,  
v_y,  
\omega_z  
]  $$
$$

这3维不是3个机器人关节。

例如：

$$ 
$v_x=0.3$  

表示：

> 机器人整体向前运动。

而不是：

> 某个关节旋转0.3rad。

真正过程是：
```
WLA
 │
 │ vx = 0.3 m/s
 ▼
Locomotion / WBC
 │
 ▼
生成双腿运动
 │
 ▼
Hip / Knee / Ankle关节运动
 │
 ▼
机器人整体向前走
```

因此：

$$  
A_{\text{base}}  
\notin  
q_{\text{G1}}  
$$

它属于更高层运动命令。

---

# 13. Base Pose 6维也不是6个关节

WLA 中：

```
A[35:41]
```

可以表示 Base 的相对位姿目标。

即：

$$  
A_{\text{base pose}}  
\in  
\mathbb{R}^{6}  
$$

可能包含：

$$  
[  
\Delta x,  
\Delta y,  
\Delta z,  
r_x,  
r_y,  
r_z  
]  
$$

它表示：

> 整个机器人身体的位置与姿态应该如何变化。

而机器人并不存在：

```
base_x_motor
base_y_motor
base_z_motor
base_roll_motor
base_pitch_motor
base_yaw_motor
```

这些目标最终同样需要 WBC、平衡控制器和腿部控制器产生真实关节运动。

---

# 14. 身高1维也是高层控制目标

WLA：

```
A[41]
```

表示身体高度。

可以写：

$$  
A_{\text{height}}\in\mathbb{R}  
$$

例如：

$$  
A_{\text{height}}=-0.1  
$$

可能表示让机器人降低身体高度。

实际效果可能需要：

```
髋关节变化
+
膝关节弯曲
+
踝关节调整
```

因此：

$$  
A_{\text{height}}  
\rightarrow  
\text{WBC}  
\rightarrow  
q_{\text{legs}}  
$$

而不是：

$$  
A_{\text{height}}  
\rightarrow  
q_i  
$$

---

# 15. Dex1 为什么不属于29DoF

29DoF描述：

```
双腿12
+
腰3
+
双臂14
```

因此：

$$  
12+3+14=29  
$$

Dex1 是外接末端执行器。

WLA 中：

```
A[6]
```

可以控制左夹爪。

```
A[19]
```

可以控制右夹爪。

因此：$g_L,g_R$  

其中：$A_{\text{gripper}}\in\mathbb{R}^{2}$  

执行路径：

```
WLA Gripper Action
      ↓
Dex1 Adapter
      ↓
Dex1 Controller
      ↓
夹爪开 / 合
```

它不会进入 G1 身体29维数组。

---

# 16. 为什么 WLA 是54维，但 G1 + Dex1 实际不一定54维全部有效

WLA 的54维更像一个：

> **统一动作容器。**

不是所有机器人都会使用所有槽位。

可以定义一个动作 Mask：
$M_A\in{0,1}^{54}$  


模型动作：$$  
A_t\in\mathbb{R}^{54}  
$$

有效动作：$A_t\odot M_A$  

其中：

- $M_A[i]=1$：这个槽位有效；
    
- $M_A[i]=0$：这个 embodiment 不使用该槽位。
    

例如：

G1 + Dex1 没有使用某些灵巧手槽位，则：

```
A[7:13]   → mask = 0
A[20:26]  → mask = 0
```

注意：

> **Mask=0 不代表“把这些电机控制为0”。**

而是：

> **这些动作维度对此机器人根本不存在。**

---

# 17. G1 + Dex1 实际有效动作维数

对于典型 G1 + Dex1 配置，可以主要使用：

| 模块            | WLA维度  |
| ------------- | ------ |
| 左EE           | 6      |
| 右EE           | 6      |
| 左夹爪           | 1      |
| 右夹爪           | 1      |
| 腰             | 3      |
| Base velocity | 3      |
| Height        | 1      |
| 左腿            | 6      |
| 右腿            | 6      |
| **有效动作合计**    | **33** |

所以：

$$  
A_{\text{G1+Dex1}}  
\in  
\mathbb{R}^{33}  
$$

这里指的是：

> 54维统一容器中约33个有效动作槽位。

不是说模型网络输出变成33维。

网络仍然可以输出：

$$  
A_{\text{WLA}}\in\mathbb{R}^{54}  
$$

然后通过 Mask 选择有效部分。

---

# 18. 为什么33维又不等于29维

G1身体：

$12_{\text{legs}}$
+  
$3_{\text{waist}}$  
+  
$14_{\text{arms}}$  
$$

WLA G1 + Dex1 有效动作：

12_{\text{legs}}  
+  
3_{\text{waist}}  
+  
12_{\text{EE}}  
+  
2_{\text{gripper}}  
+  
4_{\text{base}}  
$$

注意这里最大的区别：

G1身体里面：

$$  
14_{\text{arms}}  
$$

表示14个真实手臂关节。

而 WLA 里面：

$$  
12_{\text{EE}}  
$$

表示左右手两个6维末端任务。

同时 WLA 又加入：

$$  
2_{\text{gripper}}  
$$

和：

$$  
4_{\text{base}}  
$$

因此：

$$  
33\neq29  
$$

完全正常。

---

# 19. WLA与G1最重要的映射关系

可以用下面这张表总结：

|G1物理结构|G1 DoF|WLA动作表示|WLA维数|转换方式|
|---|---|---|---|---|
|左腿|6|Left Leg|6|控制语义解析|
|右腿|6|Right Leg|6|控制语义解析|
|腰|3|Waist|3|控制语义解析|
|左臂|7|Left EE|6|**IK / WBC**|
|右臂|7|Right EE|6|**IK / WBC**|
|左Dex1|不属于29|Left Gripper|1|Gripper Controller|
|右Dex1|不属于29|Right Gripper|1|Gripper Controller|
|身体移动|多关节共同产生|Base Command|3~4|Locomotion / WBC|

因此真正的映射关系不是：

$$  
54\rightarrow29  
$$

简单数组变换。

而是：

$$  
A_{\text{WLA}}  
\rightarrow  
\text{Semantic Parsing}  
\rightarrow  
\text{IK/WBC/Controller}  
\rightarrow  
q_{\text{G1}}  
$$

---

# 20. 为什么不能写 `q_target = action[:29]`

假设：

```
q_target = action[:29]
```

那么：

```
action[0]
```

实际上可能是：

```
Left EE Δx
```

而：

```
q_target[0]
```

可能是：

```
left_hip_pitch
```

于是模型原本表达：

```
左手向前移动3cm
```

假设：

$$  
A[0]=0.03  
$$

你却把它解释为：

$$  
q_{\text{left hip pitch}}=0.03\text{ rad}  
$$

这在语义上完全错误。

因此：

$$  
A[i]  
\neq  
q[i]  
$$

即使：

$$  
\dim(A)=\dim(q)  
$$

也不能证明：

$$  
A[i]\equiv q[i]  
$$

---

# 21. 即使都是29维，也可能完全不一样

假设某模型正好输出29维：

$$  
A\in\mathbb{R}^{29}  
$$

机器人也是：

$$  
q\in\mathbb{R}^{29}  
$$

仍然不能认为：

$$  
A=q  
$$

因为可能出现：

```
Policy:

0  right_shoulder_pitch
1  right_shoulder_roll
2  right_shoulder_yaw
...

USD Runtime:

0  left_hip_pitch
1  left_hip_roll
2  left_hip_yaw
...
```

所以必须通过：

```
模型槽位
   ↓
语义名称
   ↓
USD runtime index
   ↓
SDK motor index
```

完成映射。

---

# 22. 四套索引系统必须分开

实际 WLA 部署过程中至少存在：

```
① Dataset / Policy Index

② URDF Joint Order（以语义关节/末端名称关联）

③ USD Runtime Index

④ Unitree SDK Motor Index
```

 ① Dataset / Policy Index（数据集/策略索引）

这是最高层的索引，存在于你的训练数据（如 LeRobot 数据集、Isaac Lab 运动跟踪数据）或 VLA/RL 策略的输出空间中。

- 含义：策略网络输出的动作向量（Action Vector）的第几位，对应数据集里的第几个“动作槽位”。
    
- 特点：它的顺序完全由数据集制作方式或策略训练时的动作空间定义决定。例如，你在 Isaac Lab 里训练时只关心 13 个腿部关节，那么策略输出的就是 13 维向量，索引 0~12 对应这 13 个关节[](https://damodev.csdn.net/6a438fc310ee7a33f28516cf.html#1)[](https://blog.gitcode.com/40be67f6087be6aa3111bc0576cffb18.html)。这个顺序可能是为了便于训练而人为指定的，与物理机器人无关。
    
- 风险：如果直接把这个索引当作电机索引发给机器人，机器人会乱动。
    

 ② URDF Joint Order（URDF 关节顺序）与语义名称

这是人类可读且跨平台稳定的标识符，是连接所有层级的“通用语言”。

- 含义：就是关节的字符串名称，例如 `"left_hip_pitch_joint"`、`"waist_yaw_joint"`，或者末端执行器的名字（如 `"left_hand"`）[](https://github.com/NVIDIA/Isaac-GR00T/issues/438#issue-3657304326#1)[](https://5usu.github.io/page/brainrot.html)。
    
- 核心作用：它是唯一可靠的映射锚点。无论仿真器（Isaac Sim/Isaac Lab）内部怎么排序，还是宇树 SDK 怎么编号，只要你知道“我要控制的是 `left_hip_pitch` 这个语义关节”，就能通过查找名字找到它在各自环境里的具体索引[](https://5usu.github.io/page/brainrot.html)[](https://blog.gitcode.com/40be67f6087be6aa3111bc0576cffb18.html)。
    
- 为什么不用索引：因为索引会变，名字不会。仿真后端换一下（PhysX 换 Newton），或者 USD 资产重新解析一遍，关节的“座位号”就可能全变了，但名字依然稳定[](https://5usu.github.io/page/brainrot.html)。
    

 ③ USD Runtime Index（USD 运行时索引）

这是Isaac Sim 仿真环境内部的动态索引。

- 含义：Isaac Sim 解析你的机器人 USD 资产后，根据运动学树的遍历顺序（通常是深度优先或广度优先）给每个关节分配的从 0 开始的整数[](https://docs.isaacsim.omniverse.nvidia.com/6.0.0/py/api/classisaacsim_1_1physics_1_1newton_1_1tensors_1_1_articulation_metatype.html)[](https://5usu.github.io/page/brainrot.html)。
    
- 特点：它是动态且不可预测的。同一个机器人，如果 USD 层级结构稍微调整，或者从 Isaac Sim 的一个版本换到另一个版本，这个索引顺序就可能改变[](https://github.com/NVIDIA/Isaac-GR00T/issues/438#issue-3657304326#1)。
    
- 用途：在仿真代码里操作 `articulation` 对象时使用。你必须用 `find_joints(..., preserve_order=True)` 或类似的 API，通过关节名称来获取它当前对应的运行时索引，再用这个索引去读写状态或发送指令[](https://5usu.github.io/page/brainrot.html)[](https://blog.gitcode.com/40be67f6087be6aa3111bc0576cffb18.html)。
    

 ④ Unitree SDK Motor Index（宇树 SDK 电机索引）

这是真实物理机器人底层驱动的固定索引。

- 含义：宇树官方 SDK 文档中定义的电机编号。对于 G1 等机器人，它通常是一个固定不变的数组下标，对应着 `LowCmd.motor_cmd[joint].q` 中的 `joint` 值[](https://dev.classmethod.jp/articles/unitree-g1-inspire-hand-demo-deploy/#2)[](https://support.unitree.com/home/USER/G1_developer/joint_motor_sequence)。
    
- 特点：它是物理连接的定义，相对稳定。例如在宇树 G1 的 23DOF 版本中，索引 0 永远是 `L_LEG_HIP_PITCH`，索引 15 永远是 `L_SHOULDER_PITCH`[](https://support.unitree.com/home/USER/G1_developer/joint_motor_sequence)。但注意，SDK 的索引顺序绝不等于 Isaac Sim 里的顺序，两者经常打架[](https://github.com/NVIDIA/Isaac-GR00T/issues/438#issue-3657304326#1)[](https://github.com/yediong/IK-humanoid/blob/main/Project%20Note.pdf?_x_output_type_b6db407c4_=embedded_pdf#1#1)。
    
- 用途：向真机发送指令时，必须按照这个索引来填充 `LowCmd` 消息。

因此不应该写大量：

```
action[12]

joint_pos[7]

motor_cmd[15]
```

这样的 Magic Number。

应该建立显式映射：

```
policy_to_semantic = {
    0: "left_ee_dx",
    1: "left_ee_dy",
    2: "left_ee_dz",
}
```

机器人侧：

```
semantic_to_usd = {
    "left_hip_pitch": ...,
    "right_shoulder_pitch": ...,
}
```

以及：

```
semantic_to_sdk = {
    "left_hip_pitch": ...,
    "right_shoulder_pitch": ...,
}
```

最终形成：

```
Policy Slot
    ↓
Semantic Meaning
    ↓
Action Adapter
    ↓
USD Runtime
    ↓
SDK
```

---

# 23. WLA实际输出的不只是单个54维动作

WLA 更典型的做法是一次预测一段未来动作。

假设 Action Horizon 为：

$$  
H=30  
$$

那么模型实际输出可以表示成：

$$  
A_t  
\in  
\mathbb{R}^{30\times54}  
$$

其中：

```
A_t[0]
A_t[1]
A_t[2]
...
A_t[29]
```

分别对应未来连续动作。

所以：

```
WLA
 ↓
30 × 54
 ↓
Action Chunk
 ↓
逐帧 / 重规划执行
```

而不是：

```
WLA
 ↓
一个54维向量
 ↓
执行完毕
```

---

# 24. 从数学上完整描述 WLA → G1

模型输出：

$$  
A_t\in\mathbb{R}^{H\times54}  
$$

其中例如：

$$  
H=30  
$$

取第 $k$ 个待执行动作：

$$  
A_t^{(k)}  
\in  
\mathbb{R}^{54}  
$$

经过 Mask：

$A_t^{(k)}\odot M_A$  
$$

然后拆解：

[  
A_L^{EE},  
A_L^{gripper},  
A_R^{EE},  
A_R^{gripper},  
A^{waist},  
A^{base},  
A_L^{leg},  
A_R^{leg}  
]  
$$

对于双臂：$T_L \Delta T(A_L^{EE})$ 

通过 IK：$IK(T_R^{*})$ 
$$

腿部、腰部和 Base：

f_{\text{WBC}}  
(  
A_L^{leg},  
A_R^{leg},  
A^{waist},  
A^{base},  
s_t  
)  
$$

最终组合：

$$[  
q_{\text{legs}}^{.},  
q_{\text{waist}}^{.},  
q_L^{.},  
q_R^{.}  
] $$ 


其中：

  
$q_{\text{G1}}^{*} \in\mathbb{R}^{29}$ 
$$

Dex1则单独：

f_{\text{gripper}}  
(  
A_L^{gripper},  
A_R^{gripper}  
)  
$$

因此完整机器人命令应该理解成：

$$[  
q_{\text{G1}}^{*},  
u_{\text{Dex1}}  
] $$ 


而不是只有：

$$  
q_{\text{G1}}  
$$

---

# 25. WLA本质上是多个控制层级混合

这是理解54维最关键的一点。

WLA的动作可以同时存在：

|部位|控制空间|
|---|---|
|手臂|Task Space|
|EE|$SE(3)$|
|腰|Joint Space|
|腿|Joint Space|
|Base|Velocity / Pose Space|
|Height|Body-level Command|
|Gripper|Gripper Space|
|Dexterous Hand|Hand Control Space|

因此：

$$  
A_{\text{WLA}}  
$$

不是单纯的：

$$  
A_{\text{joint}}  
$$

而是：

$$A_{\text{task}}  
+  
A_{\text{joint}}  
+  
A_{\text{base}}  
+  
A_{\text{gripper}}  $$


这里的“+”表示动作空间组成关系，不表示普通数值相加。

因此更准确地说：

> **WLA 54维是统一的混合动作表达空间。**

---

# 26. WLA → G1 真正困难的地方在哪里

真正难的不是：

```
54维
↓
截取
↓
29维
```

而是：

```
54维
 ↓
每一维是什么
 ↓
属于哪个控制空间
 ↓
使用哪个参考坐标系
 ↓
是absolute还是relative
 ↓
单位是什么
 ↓
TCP在哪里
 ↓
旋转怎么表示
 ↓
IK如何求解
 ↓
关节顺序是什么
 ↓
速度限制是什么
 ↓
碰撞是否安全
 ↓
最后才成为29个Joint Target
```

所以真正的映射可以写为：

$$F(  
A_{\text{WLA}},  
q_t,  
T_{\text{robot}},  
C_{\text{embodiment}}  
) $$ 
其中：
- $A_{\text{WLA}}$：WLA动作；
- $q_t$：机器人当前状态；
- $T_{\text{robot}}$：机器人当前运动学状态；
- $C_{\text{embodiment}}$：具体G1 + Dex1 embodiment配置；
- $F$：Action Adapter + IK + WBC + Controller。

---

# 27. 这就是 Embodiment-Aware Action Adapter

可以把系统划分成三层。

## 第一层：WLA模型层

输出：

$$  
A_{\text{WLA}}\in\mathbb{R}^{54}  
$$

解决：

> 机器人“想怎么运动”。

---

## 第二层：Embodiment Adapter

负责：

```
54D Action
 ↓
Mask
 ↓
Action Schema
 ↓
EE Frame
 ↓
TCP
 ↓
Relative → Absolute
 ↓
IK
 ↓
WBC
 ↓
Joint Mapping
 ↓
Joint Limit
 ↓
Velocity Limit
 ↓
Collision Check
```

可以抽象为：

$$F_{\text{adapter}}  
(  
A_{\text{WLA}},  
s_t  
) $$ 


---

## 第三层：机器人执行层

最终：$q^{*}\in\mathbb{R}^{29}$ 


送给：

```
Isaac Sim

或

Unitree SDK

或

真实G1
```

Dex1则走独立末端控制链路。

---

# 28. 最简单的大白话理解

WLA不是直接告诉机器人：

```
左髋转多少
右髋转多少
左肩转多少
右肩转多少
...
```

而更像是在说：

```
左手：
向前一点

右手：
向右一点

左夹爪：
闭合

右夹爪：
打开

腰：
转一点

身体：
向前走

身体：
降低一些

左腿：
这样运动

右腿：
这样运动
```

然后底层 Action Adapter / IK / WBC 再把这些高级动作翻译成：

```
左髋多少rad
左膝多少rad
左踝多少rad

腰多少rad

左肩多少rad
左肘多少rad
左腕多少rad

右肩多少rad
右肘多少rad
右腕多少rad
```

最后形成：

  
$$q_{\text{target}}  
\in  
\mathbb{R}^{29}$$  


---

# 29. 最终关系图

```
               WLA
                │
                ▼
         30 × 54 Action Chunk
                │
                ▼
        Mask + Denormalization
                │
                ▼
       Semantic Action Parsing
                │
       ┌────────┼────────┐
       │        │        │
       ▼        ▼        ▼
      EE       Legs     Base
    12D        12D      Command
       │        │        │
       ▼        │        ▼
   IK / WBC     │   Locomotion/WBC
       │        │        │
       └────────┼────────┘
                │
                ▼
          Joint Targets
                │
                ▼
      $q_{\text{G1}}\in\mathbb{R}^{29}$
                │
                ▼
             G1 Body


与此同时：

       Gripper Action
              │
              ▼
        Dex1 Controller
              │
              ▼
        Left / Right Dex1
```

---

# 30. 最终必须记住的5条

### 第一条

$$  
54\neq29  
$$

54是模型动作空间。

29是机器人物理自由度。

---

### 第二条

$$  
A_{\text{WLA}}\neq q_{\text{G1}}  
$$

WLA动作不能直接当作机器人关节数组。

---

### 第三条

WLA双臂使用：

$$  
12D_{\text{EE}}  
$$

经过 IK/WBC 变成：

$$  
14D_{\text{arm joints}}  
$$

即：

$$  
12D_{\text{task space}}  
\rightarrow  
14D_{\text{joint space}}  
$$

---

### 第四条

Base、Height、EE等动作都不是机器人“额外的电机”。

它们属于更高层控制目标。

---

### 第五条

真正的 WLA → G1 关系是：

$$  
\boxed{  
A_{\text{WLA}}^{54D}  
\rightarrow  
\text{Action Adapter}  
\rightarrow  
\text{IK/WBC}  
\rightarrow  
q_{\text{G1}}^{29DoF}  
+  
u_{\text{Dex1}}  
}  
$$

所以，对于 WLA 本地部署来说，**最关键的并不是如何把54维“裁剪”成29维，而是如何正确解释54维中的每一个有效动作语义，并把这些任务空间、关节空间和身体运动命令可靠地转换成 G1 的29个身体关节以及 Dex1 控制命令。**