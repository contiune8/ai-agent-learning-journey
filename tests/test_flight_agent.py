import unittest
from unittest.mock import Mock

from projects.flight_agent.assistant import Trip, chat_turn
from projects.flight_agent.fares import lookup_rule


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
        self.assertEqual(lookup_rule("特价票"), "特价票每次改期收 100 元。")
        self.assertEqual(lookup_rule("灵活票"), "灵活票首次改期免费。")

    def test_unknown_ticket_type_has_no_default_price(self):
        self.assertEqual(lookup_rule("学生票"), "没有找到该票种的改期条款。")
