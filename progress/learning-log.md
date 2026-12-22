# Learning Log

## 2026-12-21

[标签没变，怎样证明模型真的读到了新权重](daily/2026-12-21.md)

- 深度学习 · 用步长与精度对照区分截断误差、舍入误差；从实际权重变化、原地写回和输入灵敏度验证预测函数是否读到新权重。

## 2026-12-20

[梯度平均值相同，为什么每个分量仍可能都错](daily/2026-12-20.md)

- 深度学习 · 用正负误差抵消的反例否定“均值相同即可通过”，再从失败列表位置追溯到原展平索引和二维权重坐标。

## 2026-12-17

[梯度检查怎样不污染参数，票规 Agent 何时该追问](daily/2026-12-17.md)

- 深度学习 · 逐分量对应数值梯度和反向梯度；用副本、`finally` 与整组断言保证检查过程不污染参数。
- AI Agent 开发实战 · 是否追问缺失的改期次数取决于条款覆盖范围；离线整理带回答约束、问题和检索证据的消息结构。

## 2026-12-16

[一次更新是否走对，一次改期是否该执行](daily/2026-12-16.md)

- 深度学习 · 合并不等长小批的平均梯度。用带符号的权重改变量和二次损失分别检查更新公式与学习率。
- AI Agent 开发实战 · 跟踪两轮改期对话，检查否定指令下的工具调用次数，按票种检索教学条款。
- 晚间增量 · 用中心差分与绝对/相对容差核对梯度；把票种和改期次数一起纳入票规回答边界。
- 夜间补记 · 容差不能按本次误差倒推；用固定状态键合并跨轮的票种与改期次数。

## 2026-09-27

- Selected the Hugging Face Agents Course as the primary curriculum.
- Narrowed the framework path to LangGraph before broader comparison.
- Defined a 50% foundations and 50% projects daily workflow.
- Prepared a public, evidence-based GitHub portfolio structure.
