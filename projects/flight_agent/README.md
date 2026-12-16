# 航班改期助手 · 离线练习

对话中出现一个日期时，程序要先判断能否执行改期。遇到费用问题时，先查对应票种的条款。两个入口分开运行，查票规不会修改行程。

## 运行

从仓库根目录执行以下命令。仅使用 Python 3.10+ 标准库，无需账号、联网或付费接口。

```bash
python -m projects.flight_agent.assistant
python -m projects.flight_agent.fares
python -m unittest discover -s tests -p "test_flight_agent.py" -v
```

| 输入 | 观察到的动作 | 已确认日期 |
| --- | --- | --- |
| 帮我改期 | 追问日期 | 1 月 20 日 |
| 改到1月25日 | 调用一次模拟工具，返回 DEMO-042 | 1 月 25 日 |
| 不要把航班改到1月30日。 | 回复保留日期，未发起新调用 | 1 月 25 日 |

## 状态和边界

- [assistant.py](assistant.py) 的 `decide` 只看本轮文本，支持几种固定句式。`chat_turn` 保存用户和助手消息，只有收到 `ChangeDate` 才会调用传入的模拟工具。历史记录可供回看，当前版本尚未用它消解“那一天”之类的指代。
- 课堂练习把日期保存在一个字段中。整理版用 `requested_date` 表示最近一次提交给工具的日期，用 `confirmed_date` 表示已确认的日期。模拟工具返回订单号时更新后者，售罄时保留原值。
- [fares.py](fares.py) 用票种精确匹配两条虚构条款。没有票种先追问，未知票种返回未找到。它不判断条款之外的费用。
- [测试](../../tests/test_flight_agent.py) 检查回复、历史、调用次数、实参和行程状态。复合指令会触发确认。月日检查允许 2 月 29 日，实际年份和余票系统均未接入。

本例改编自[订票对话练习](../../knowledge-base/sources.md)，没有真实订单和真实票价。参见[首次复盘](../../progress/daily/2026-12-16.md)中的否定指令反例。
