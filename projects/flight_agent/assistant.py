"""离线改期练习。规则只覆盖示例句式，所有订单均为模拟结果。"""

import re
from collections.abc import Callable
from dataclasses import dataclass
from datetime import date


@dataclass
class Trip:
    confirmed_date: str
    requested_date: str | None = None


@dataclass(frozen=True)
class ChangeDate:
    date: str


def decide(text: str) -> str | ChangeDate:
    """只允许明确、单一的指令产生工具请求。"""
    text = text.strip().rstrip("。")
    if text == "帮我改期":
        return "请问您想把航班改到哪一天？"
    if re.fullmatch(r"不要(?:把航班)?改到\s*\d+月\d+日", text):
        return "好的，保留原航班日期。"
    match = re.fullmatch(r"(?:请帮我把航班)?改到\s*([0-9]{1,2})月([0-9]{1,2})日", text)
    if not match:
        return "请确认最终日期，格式为改到几月几日。"
    month, day = map(int, match.groups())
    try:
        # 用闰年检查月日组合。示例行程没有年份，无法校验实际出行年份。
        date(2000, month, day)
    except ValueError:
        return "日期无效，请重新提供月日。"
    return ChangeDate(f"{month}月{day}日")


def chat_turn(
    trip: Trip,
    history: list[tuple[str, str]],
    text: str,
    change_date: Callable[[str], str | None],
) -> str:
    """工具返回模拟订单号或 None（售罄）。只有成功时才改写已确认日期。"""
    history.append(("user", text))
    action = decide(text)
    if isinstance(action, ChangeDate):
        trip.requested_date = action.date
        order_id = change_date(action.date)
        if order_id is None:
            reply = "这趟航班已售罄，原航班日期保留。"
        else:
            trip.confirmed_date = action.date
            reply = f"订票成功，你的订单号是 {order_id}。"
    else:
        reply = action
    history.append(("assistant", reply))
    return reply


if __name__ == "__main__":
    trip = Trip("1月20日")
    history = []

    def demo_tool(new_date: str) -> str:
        print(f"模拟调用 change_date({new_date})")
        return "DEMO-042"

    for message in ("帮我改期", "改到1月25日", "不要把航班改到1月30日。"):
        print("用户", message)
        print("助手", chat_turn(trip, history, message, demo_tool))
        print("已确认日期", trip.confirmed_date, "| 历史消息数", len(history))
