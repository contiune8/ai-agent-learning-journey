import unittest
from unittest.mock import Mock

from projects.flight_agent.assistant import Trip, chat_turn
from projects.flight_agent.fares import answer_rule, build_grounded_messages, lookup_rule


class ChangeDateTests(unittest.TestCase):
    def setUp(self):
        self.trip = Trip("1月20日")
        self.history = []
        self.tool = Mock(return_value="DEMO-207")

    def send(self, text):
        return chat_turn(self.trip, self.history, text, self.tool)

    def test_two_turns_use_the_same_history(self):
        first = self.send("帮我改期")
        self.assertIn("哪一天", first)
        self.assertEqual(self.trip, Trip("1月20日"))
        self.tool.assert_not_called()

        second = self.send("改到1月25日")
        self.tool.assert_called_once_with("1月25日")
        self.assertEqual(self.trip.confirmed_date, "1月25日")
        self.assertIn("DEMO-207", second)
        self.assertEqual(self.history, [
            ("user", "帮我改期"), ("assistant", first),
            ("user", "改到1月25日"), ("assistant", second),
        ])

    def test_negation_preserves_date_and_skips_tool(self):
        self.send("请帮我把航班改到 1月28日")
        self.assertEqual(self.trip.confirmed_date, "1月28日")
        reply = self.send("不要把航班改到1月30日。")
        self.assertEqual(reply, "好的，保留原航班日期。")
        self.assertEqual(self.trip.confirmed_date, "1月28日")
        self.tool.assert_called_once_with("1月28日")

    def test_only_negation_changes_the_tool_decision(self):
        for prefix, expected_date, calls in (("", "1月30日", 1), ("不要", "1月20日", 0)):
            with self.subTest(prefix=prefix):
                trip = Trip("1月20日")
                tool = Mock(return_value="DEMO-105")
                chat_turn(trip, [], prefix + "改到1月30日", tool)
                self.assertEqual(trip.confirmed_date, expected_date)
                self.assertEqual(tool.call_count, calls)

    def test_mixed_intent_asks_for_confirmation(self):
        reply = self.send("不要改到1月30日，帮我改到2月1日。")
        self.assertIn("请确认", reply)
        self.tool.assert_not_called()
        self.assertEqual(self.trip, Trip("1月20日"))

    def test_invalid_date_never_reaches_tool(self):
        self.assertIn("日期无效", self.send("改到2月30日"))
        self.tool.assert_not_called()
        self.assertEqual(self.trip, Trip("1月20日"))

    def test_sold_out_preserves_confirmed_date(self):
        self.tool.return_value = None
        reply = self.send("改到1月25日")
        self.tool.assert_called_once_with("1月25日")
        self.assertIn("售罄", reply)
        self.assertEqual(self.trip.requested_date, "1月25日")
        self.assertEqual(self.trip.confirmed_date, "1月20日")


class FareRuleTests(unittest.TestCase):
    def test_missing_ticket_type_requires_clarification(self):
        self.assertEqual(lookup_rule(None), "请先确认票种。")

    def test_each_ticket_type_selects_its_own_clause(self):
        self.assertEqual(lookup_rule("特价票"), "特价票每次改期收 120 元。")
        self.assertEqual(lookup_rule("灵活票"), "灵活票首次改期免费。")

    def test_unknown_ticket_type_has_no_default_price(self):
        self.assertEqual(lookup_rule("学生票"), "没有找到该票种的改期条款。")

    def test_every_change_clause_covers_second_change(self):
        self.assertEqual(answer_rule("特价票", 2), "特价票每次改期收 120 元。")

    def test_first_change_clause_does_not_quote_second_change(self):
        self.assertEqual(answer_rule("灵活票", 1), "灵活票首次改期免费。")
        self.assertEqual(answer_rule("灵活票", 2), "第 2 次改期的费用需要查询。")

    def test_answer_requires_ticket_type(self):
        self.assertEqual(answer_rule(None, 2), "请先确认票种。")

    def test_answer_unknown_ticket_type_does_not_invent_clause(self):
        self.assertEqual(answer_rule("学生票", 2), "没有找到该票种的改期条款。")

    def test_missing_count_depends_on_clause_scope(self):
        self.assertEqual(answer_rule("特价票", None), "特价票每次改期收 120 元。")
        self.assertEqual(answer_rule("灵活票", None), "请问这是您第几次改期？")

    def test_grounded_messages_keep_instruction_before_question_and_evidence(self):
        messages = build_grounded_messages("我的灵活票第二次改期要多少钱？", "灵活票首次改期免费。")
        self.assertEqual([message["role"] for message in messages], ["system", "user"])
        self.assertIn("条款没有说明", messages[0]["content"])
        self.assertIn("第二次改期", messages[1]["content"])
        self.assertIn("首次改期免费", messages[1]["content"])
