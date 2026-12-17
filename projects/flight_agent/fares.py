"""两条虚构票规的精确匹配练习。只返回可引用的条款，不执行改期。"""

RULES = {
    "特价票": "特价票每次改期收 120 元。",
    "灵活票": "灵活票首次改期免费。",
}


def lookup_rule(ticket_type: str | None) -> str:
    if not ticket_type:
        return "请先确认票种。"
    return RULES.get(ticket_type, "没有找到该票种的改期条款。")


def answer_rule(ticket_type: str | None, change_count: int | None) -> str:
    """只在现有虚构条款足以覆盖本次改期时给出费用。"""
    if not ticket_type:
        return "请先确认票种。"
    found_rule = RULES.get(ticket_type)
    if found_rule is None:
        return "没有找到该票种的改期条款。"
    if ticket_type == "特价票":
        return found_rule
    if ticket_type == "灵活票" and change_count is None:
        return "请问这是您第几次改期？"
    if ticket_type == "灵活票" and change_count == 1:
        return found_rule
    return f"第 {change_count} 次改期的费用需要查询。"


def build_grounded_messages(question: str, evidence: str) -> list[dict[str, str]]:
    """把回答约束、用户问题和已检索条款分成两条模型消息。"""
    instruction = "请根据条款回答。如果条款没有说明用户所问情形的费用，就说明还需查询。"
    return [
        {"role": "system", "content": instruction},
        {"role": "user", "content": f"问题：{question}\n参考条款：{evidence}"},
    ]


if __name__ == "__main__":
    for ticket in (None, "特价票", "灵活票", "其他"):
        print(ticket or "票种未知", "|", lookup_rule(ticket))
    print("特价票第 2 次 |", answer_rule("特价票", 2))
    print("灵活票第 2 次 |", answer_rule("灵活票", 2))
