# 深度学习与 AI Agent 开发实战

从训练时的一次权重更新，到对话里的一次工具调用，记录判断依据、能推翻判断的反例和可运行的测试。

[按日期查看学习记录](progress/learning-log.md) · [实验与项目来源](knowledge-base/sources.md)

| 学习方向 | 可以复现的问题 | 代码和测试 |
| --- | --- | --- |
| 深度学习 | 把 6 个样本复制成 12 个，同一起点更新一次，权重为什么都应为 0.99？ | [小批梯度与权重更新](labs/deep_learning/gradient_step.py) · [测试](tests/test_gradient_step.py) |
| AI Agent 开发实战 | “改到 1 月 30 日”前面加上“不要”，模拟工具还会执行吗？ | [航班改期助手](projects/flight_agent/README.md) · [测试](tests/test_flight_agent.py) |

## 本地复现

在仓库根目录使用 Python 3.10 或更高版本。以下练习只用标准库，使用合成数据、虚构票规和模拟订单，离线即可运行。

```bash
python -m labs.deep_learning.gradient_step
python -m projects.flight_agent.assistant
python -m projects.flight_agent.fares
python -m unittest discover -s tests -v
```

## 学习方法

- 每天计划用约 2 小时理解基础，另用约 2 小时做项目
- 每个概念都经过费曼复述、最小代码、单变量实验和结果验证
- 每天只提交经过检查、可以复现的学习成果

## 学习材料

当前研读 [深度学习课程笔记](https://github.com/AccumulateMore/CV) 和 [《AI Agent 开发实战》](https://github.com/AIGeniusInstitute/AI-Agent-In-Action)。[Hugging Face Agents Course](https://github.com/huggingface/agents-course) 用于补充 Agent 工程实践。

后续工程练习覆盖以下主题。

1. Agent 基础、消息、工具调用与 ReAct
2. LangGraph 状态与工作流
3. 可观测性与 Agent 评估
4. Agentic RAG
5. 可测试的综合项目

## 仓库目录

- [roadmap/](roadmap/) 长期路线与阶段目标
- [knowledge-base/](knowledge-base/) 概念笔记和资料来源
- [fundamentals/](fundamentals/) 基础练习
- [labs/](labs/) 可运行实验
- [projects/](projects/) 可展示项目
- [tests/](tests/) 回归测试与边界用例
- [progress/](progress/learning-log.md) 经过验证的学习记录

## 当前进度

在 Python、NumPy、经典机器学习、模型评估和 PyTorch 基础训练流程之上，练习检查梯度更新、管理对话状态和检索适用条款。每次复盘区分课堂作答、运行结果和整理时新增的测试。

## 验收标准

一个学习任务只有同时具备可运行代码、运行证据、自己的解释和至少一次单变量实验，才会进入本仓库。
