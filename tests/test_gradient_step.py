import unittest

from labs.deep_learning.gradient_step import mean_gradient, quadratic_step, update


class GradientStepTests(unittest.TestCase):
    def test_unequal_batches_weight_each_sample_equally(self):
        # 两批分别贡献 +0.6 和 -0.6。直接平均两个均值会误得 0.05。
        self.assertAlmostEqual(mean_gradient([(2, 0.3), (3, -0.2)]), 0.0)

    def test_batch_order_does_not_change_the_denominator(self):
        batches = [(2, 0.0), (3, 0.2)]
        for order in (batches, batches[::-1]):
            self.assertAlmostEqual(mean_gradient(order), 0.12)

    def test_empty_or_invalid_counts_are_rejected(self):
        for batches in ([], [(0, 0.5)], [(-1, 0.5)], [(1.5, 0.5)]):
            with self.subTest(batches=batches), self.assertRaises(ValueError):
                mean_gradient(batches)

    def test_duplicate_samples_preserve_one_step(self):
        batches = [(2, 0.4), (4, -0.05)]
        w6 = update(1.0, mean_gradient(batches), 0.1)
        w12 = update(1.0, mean_gradient(batches * 2), 0.1)
        self.assertAlmostEqual(w6, 0.99)
        self.assertAlmostEqual(w12, w6)

    def test_signed_delta_checks_direction_and_size(self):
        for before, expected in ((1.0, -0.2), (-1.0, 0.2), (0.0, 0.0)):
            with self.subTest(before=before):
                after, _ = quadratic_step(before, 0.1)
                self.assertAlmostEqual(after - before, expected)

    def test_loss_at_and_beyond_the_boundaries(self):
        for rate, expected in ((0, 1), (0.5, 0), (0.75, 0.25), (1, 1), (1.5, 4)):
            with self.subTest(rate=rate):
                _, loss = quadratic_step(1.0, rate)
                self.assertAlmostEqual(loss, expected)
