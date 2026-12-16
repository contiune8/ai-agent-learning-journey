"""两条虚构票规的精确匹配练习。只返回可引用的条款，不执行改期。"""

RULES = {
    "特价票": "特价票每次改期收 100 元。",
    "灵活票": "灵活票首次改期免费。",
}


def lookup_rule(ticket_type: str | None) -> str:
    if not ticket_type:
        return "请先确认票种。"
    return RULES.get(ticket_type, "没有找到该票种的改期条款。")


if __name__ == "__main__":
    for ticket in (None, "特价票", "灵活票", "其他"):
        print(ticket or "票种未知", "|", lookup_rule(ticket))
